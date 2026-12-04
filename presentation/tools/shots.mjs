#!/usr/bin/env node
/**
 * Screenshot every slide and report any that overflow the 1280x720 frame.
 *
 * Slides are `overflow: hidden`, so content that runs past the edge is
 * silently clipped rather than visibly broken. This walks the deck in a
 * headless Chrome, reveals every fragment, measures each slide, and writes
 * shots/NN-id.png so the whole deck can be eyeballed at once.
 *
 *   node tools/shots.mjs            screenshots + overflow report
 *   node tools/shots.mjs --no-shots overflow report only (fast)
 *
 * Exits non-zero if any slide overflows, so it works as a pre-commit gate.
 *
 * Talks to Chrome over the DevTools Protocol directly — no npm packages.
 */
import { spawn } from 'node:child_process';
import { existsSync } from 'node:fs';
import { mkdir, writeFile, rm } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, 'shots');
// DECK=path/to/file.html checks another build (e.g. the single-file bundle).
const DECK = pathToFileURL(process.env.DECK ? path.resolve(process.env.DECK) : path.join(ROOT, 'presentation.html')).href;

// Set CHROME=/path/to/chrome if it is somewhere else.
const CHROME = process.env.CHROME || [
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/Applications/Chromium.app/Contents/MacOS/Chromium',
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
].find((p) => existsSync(p)) || 'google-chrome';
const PORT = Number(process.env.CDP_PORT || 9333);
const WIDTH = 1280;
const HEIGHT = 720;
const TOLERANCE = 2; // px of slack; sub-pixel rounding is not an overflow
const WRITE_SHOTS = !process.argv.includes('--no-shots');

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/* ---------------------------------------------------------------- */
/* Minimal DevTools Protocol client                                   */
/* ---------------------------------------------------------------- */

class CDP {
  constructor(socket) {
    this.socket = socket;
    this.seq = 0;
    this.pending = new Map();
    socket.addEventListener('message', (event) => {
      const msg = JSON.parse(event.data);
      const waiter = this.pending.get(msg.id);
      if (!waiter) return;
      this.pending.delete(msg.id);
      if (msg.error) waiter.reject(new Error(msg.error.message));
      else waiter.resolve(msg.result);
    });
  }

  send(method, params = {}) {
    const id = ++this.seq;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.socket.send(JSON.stringify({ id, method, params }));
    });
  }

  async eval(expression) {
    const res = await this.send('Runtime.evaluate', {
      expression,
      awaitPromise: true,
      returnByValue: true,
    });
    if (res.exceptionDetails) {
      throw new Error(res.exceptionDetails.exception?.description || res.exceptionDetails.text);
    }
    return res.result.value;
  }
}

// The browser-level endpoint from /json/version has no Page domain, so we
// attach to the tab target instead.
async function debuggerUrl() {
  for (let attempt = 0; attempt < 60; attempt++) {
    try {
      const res = await fetch(`http://127.0.0.1:${PORT}/json/list`);
      const targets = await res.json();
      const page = targets.find((t) => t.type === 'page' && t.webSocketDebuggerUrl);
      if (page) return page.webSocketDebuggerUrl;
    } catch {
      /* not up yet */
    }
    await sleep(200);
  }
  throw new Error(`Chrome never opened a page target on port ${PORT}. Is "${CHROME}" installed?`);
}

function connect(url) {
  return new Promise((resolve, reject) => {
    const socket = new WebSocket(url);
    socket.addEventListener('open', () => resolve(socket));
    socket.addEventListener('error', () => reject(new Error('Could not connect to Chrome')));
  });
}

/* ---------------------------------------------------------------- */
/* In-page measurement                                                */
/* ---------------------------------------------------------------- */

// Runs inside the page. A <section> is not a fixed 1280x720 box — with
// `center: false` it grows to fit its content, and it is reveal's .slides
// frame that clips. So measure against the frame (inset by the slide's own
// padding), not against the section's own rect. Anything legitimately
// clipped by an inner `overflow: hidden` container — image crops, dust
// motes — is skipped.
const MEASURE = `(() => {
  const sec = Reveal.getCurrentSlide();
  const style = getComputedStyle(sec);
  const box = sec.getBoundingClientRect();
  const frame = document.querySelector('.reveal .slides').getBoundingClientRect();
  const limitBottomContent = frame.bottom - parseFloat(style.paddingBottom);
  const limitRightContent  = frame.right  - parseFloat(style.paddingRight);

  const clipped = (el) => {
    for (let p = el.parentElement; p && p !== sec; p = p.parentElement) {
      if (getComputedStyle(p).overflow !== 'visible') return true;
    }
    return false;
  };

  // Decorative full-bleed layers — the drifting dust motes, ambient washes —
  // are meant to span the whole slide and are marked aria-hidden. They are
  // not content, so measuring them against the text margin is meaningless.
  const decorative = (el) => el.closest('[aria-hidden="true"]') !== null;

  const describe = (el) => el.tagName.toLowerCase() +
    (el.id ? '#' + el.id : '') +
    (typeof el.className === 'string' && el.className.trim()
      ? '.' + el.className.trim().split(/\\s+/).join('.') : '');

  let overflowY = 0, overflowX = 0, worstY = null, worstX = null;
  for (const el of sec.querySelectorAll('*')) {
    if (!el.getClientRects().length || clipped(el) || decorative(el)) continue;
    const r = el.getBoundingClientRect();
    // Footnotes and the title ticker live in the bottom margin by design:
    // hold them to the frame edge instead of the padded content box.
    const edge = el.closest('.footnote, .ticker') !== null;
    const limitBottom = edge ? frame.bottom : limitBottomContent;
    const limitRight = edge ? frame.right : limitRightContent;
    if (r.bottom - limitBottom > overflowY) { overflowY = r.bottom - limitBottom; worstY = el; }
    if (r.right - limitRight > overflowX) { overflowX = r.right - limitRight; worstX = el; }
  }

  return {
    id: sec.id || '(unnamed)',
    overflowY: Math.round(overflowY),
    overflowX: Math.round(overflowX),
    culpritY: worstY ? describe(worstY) : null,
    culpritX: worstX ? describe(worstX) : null,
    // Capture the frame, not the section — that is what the audience sees.
    rect: { x: frame.x, y: frame.y, width: frame.width, height: frame.height },
    // How much of the frame this slide's card actually covers.
    fill: Math.round((box.height / frame.height) * 100),
  };
})()`;

const SHOW_FRAGMENTS = `(() => {
  for (const f of Reveal.getCurrentSlide().querySelectorAll('.fragment')) {
    f.classList.add('visible');
  }
  return true;
})()`;

/* ---------------------------------------------------------------- */

async function main() {
  const chrome = spawn(CHROME, [
    '--headless=new',
    '--disable-gpu',
    '--hide-scrollbars',
    '--no-first-run',
    '--no-default-browser-check',
    `--remote-debugging-port=${PORT}`,
    `--window-size=${WIDTH},${HEIGHT}`,
    'about:blank',
  ], { stdio: 'ignore' });

  let cdp;
  try {
    cdp = new CDP(await connect(await debuggerUrl()));

    await cdp.send('Page.enable');
    await cdp.send('Runtime.enable');
    await cdp.send('Emulation.setDeviceMetricsOverride', {
      width: WIDTH, height: HEIGHT, deviceScaleFactor: 1, mobile: false,
    });

    await cdp.send('Page.navigate', { url: DECK });
    for (let i = 0; i < 100; i++) {
      const ready = await cdp.eval(
        `(document.readyState === 'complete' && typeof Reveal !== 'undefined' && Reveal.isReady())`
      ).catch(() => false);
      if (ready) break;
      await sleep(100);
    }
    await cdp.eval('document.fonts.ready.then(() => true)');
    // Cross-fades leave the neighbouring slides half-visible in a capture.
    await cdp.eval("Reveal.configure({ transition: 'none' }) || true");
    await sleep(400); // let images settle

    const total = await cdp.eval('Reveal.getTotalSlides()');

    if (WRITE_SHOTS) {
      await rm(OUT, { recursive: true, force: true });
      await mkdir(OUT, { recursive: true });
    }

    const problems = [];

    for (let i = 0; i < total; i++) {
      await cdp.eval(`Reveal.slide(${i}, 0)`);
      await sleep(120);
      await cdp.eval(SHOW_FRAGMENTS);
      // Jump delayed one-shot animations to their end state. Infinite ones
      // (the looping title stamp, the dust motes) refuse finish(), so park
      // those a quarter-cycle in — for the stamp that is its at-rest hold.
      await cdp.eval(`document.getAnimations().forEach(a => {
        try { a.finish(); } catch {
          const t = a.effect.getTiming();
          a.currentTime = t.delay + t.duration / 4;
          a.pause();
        }
      }) || true`);
      await sleep(120);

      const report = await cdp.eval(MEASURE);
      const label = `${String(i + 1).padStart(2, '0')}-${report.id}`;

      if (WRITE_SHOTS) {
        const shot = await cdp.send('Page.captureScreenshot', {
          format: 'png',
          clip: { ...report.rect, scale: 1 },
        });
        await writeFile(path.join(OUT, `${label}.png`), Buffer.from(shot.data, 'base64'));
      }

      const bad = report.overflowY > TOLERANCE || report.overflowX > TOLERANCE;
      if (bad) problems.push({ label, ...report });

      const parts = [bad ? '✗' : '✓', label];
      if (report.overflowY > TOLERANCE) {
        parts.push(`${report.overflowY}px below the fold — ${report.culpritY}`);
      }
      if (report.overflowX > TOLERANCE) {
        parts.push(`${report.overflowX}px past the right edge — ${report.culpritX}`);
      }
      console.log(parts.join('  '));
    }

    console.log('');
    if (WRITE_SHOTS) console.log(`Screenshots: ${path.relative(process.cwd(), OUT)}/`);

    if (problems.length) {
      console.log(`${problems.length} of ${total} slides overflow the ${WIDTH}x${HEIGHT} frame.`);
      process.exitCode = 1;
    } else {
      console.log(`All ${total} slides fit the ${WIDTH}x${HEIGHT} frame.`);
    }
  } finally {
    chrome.kill();
  }
}

main().catch((err) => {
  console.error(err.message);
  process.exit(1);
});
