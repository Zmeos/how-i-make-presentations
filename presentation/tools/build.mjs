#!/usr/bin/env node
/**
 * Assemble presentation.html from template.html + slides/*.html.
 *
 * Slides are included in filename order, so the numeric prefix is the
 * running order. Renaming a file reorders the deck; there is no manifest
 * to keep in sync.
 *
 * A slide may contain `<!-- INCLUDE assets/charts/name.svg -->`; the file is
 * inlined at build time so SVG text uses the deck's fonts and CSS colours.
 * Regenerate the charts with `npm run charts`.
 */
import { readFile, writeFile, readdir } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const MARKER = '<!-- SLIDES -->';
const INDENT = '      ';

const names = (await readdir(path.join(ROOT, 'slides')))
  .filter((n) => n.endsWith('.html'))
  .sort();

if (names.length === 0) {
  console.error('No slides found in slides/ — nothing to build.');
  process.exit(1);
}

const sections = await Promise.all(
  names.map(async (name) => {
    let body = (await readFile(path.join(ROOT, 'slides', name), 'utf8')).trimEnd();
    const includes = [...body.matchAll(/<!-- INCLUDE (\S+) -->/g)];
    for (const [marker, file] of includes) {
      const svg = (await readFile(path.join(ROOT, file), 'utf8')).trimEnd();
      body = body.replace(marker, svg);
    }
    // Not re-indented: indentation would leak into <pre> blocks.
    return `${INDENT}<!-- ${name} -->\n${body}`;
  })
);

const template = await readFile(path.join(ROOT, 'template.html'), 'utf8');
if (!template.includes(MARKER)) {
  console.error(`template.html is missing its ${MARKER} placeholder.`);
  process.exit(1);
}

const html = template.replace(MARKER, sections.join('\n\n'));
await writeFile(path.join(ROOT, 'presentation.html'), html);

console.log(`Built presentation.html from ${names.length} slides.`);
