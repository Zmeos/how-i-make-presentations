# Presentation deck

A reveal.js deck. Everything is plain text (HTML, CSS, a little JS), so Claude
writes and edits all of it. This file holds the rules; read it before touching
the deck, and keep it up to date as the deck grows (rules 6 and 7).

<!-- Fill in when starting a new deck: -->
**Talk:** TODO title. **Audience:** TODO. **Length:** TODO minutes.

## Commands

```
npm run build     # slides/*.html + template.html -> presentation.html
npm run shots     # build, screenshot every slide to shots/, report overflow
npm run check     # same overflow check, no screenshots (fast; exits non-zero on overflow)
npm run serve     # build and serve on :8000 (opening the file directly also works)
npm run pdf       # build and export slides.pdf via decktape
npm run bundle    # build one self-contained HTML file in dist/ (to email or copy)
```

No `npm install` needed: the tools use only Node built-ins. `shots` needs
Google Chrome (set `CHROME=/path/to/chrome` if it isn't found).

## Layout

```
slides/NN-name.html   one <section> per file; filename order IS the slide order
template.html         page shell; slides are injected at <!-- SLIDES -->
presentation.html     GENERATED, never edit by hand
css/theme.css         design tokens (colours, fonts, sizes) and base typography
css/components.css    every repeating layout, as a class
assets/               images, videos
vendor/               reveal.js and the fonts, all local
tools/                build, screenshot, bundle and font scripts
shots/                generated screenshots (gitignored)
animations/           optional manim scenes (see below)
```

One deck is one folder. For a new talk, copy the whole folder.

## House rules

1. **One slide per file.** `slides/NN-name.html`, one `<section>` each. To
   reorder, rename the files; to drop a slide, delete its file. Leave gaps in
   the numbers if it helps. There is no manifest to keep in sync.
2. **Never edit `presentation.html`.** It's generated. Edit `slides/` or
   `template.html`, then `npm run build`.
3. **No inline `style=` attributes.** If a slide needs something the
   components don't cover, add a class or a modifier to `css/components.css`.
   That keeps every slide consistent and the look changeable in one place.
4. **Everything vendored.** No CDN links, no Google Fonts URLs, no
   `<script src="https://...">`. New dependencies go in `vendor/`. A deck that
   loads from the internet can break between rehearsal and talk, and dies on
   conference wifi. To change fonts, edit the URL in `tools/vendor-fonts.py` and
   run `npm run vendor:fonts`.
5. **After any layout change, run `npm run shots` and look at the PNGs.**
   Overflow is silent: slides are a fixed 1280x720 frame and content past the
   edge is clipped with no error. You cannot catch it by reading the HTML. The
   script flags overflow, but also open the screenshots (Read the PNGs) and
   check that the slide actually looks right.
6. **Write down every gotcha, once.** When something costs time, add it to
   "Gotchas" below so it never costs time again.
7. **Facts to keep straight** go in "Facts" below: names, numbers, quotes and
   their sources. Don't invent any; ask if unsure.

Keep text on slides short. A slide supports what is said; it isn't the script.
Longer explanations go in `<aside class="notes">` (speaker view: press `S`).

## Components

Reach for these first (all in `css/components.css`):

| Need | Class |
|---|---|
| Title slide | `section.title-slide` > `div.center` > `h1`, `.subtitle`, `.byline`, `.affiliation` |
| Part divider | `section.divider` > `div.center` > `.divider__num`, `h2`, `.divider__sub` |
| Vertically centred content | `div.center` directly inside the `<section>` |
| Small label above a title | `.kicker` (`<b>` inside is accented) |
| Two columns | `.cols`, plus `--l40` / `--l55` for ratio, `--even-top` to top-align |
| Vertical rhythm | `.stack`, `.stack--loose` |
| Big numbered points | `ol.big-list` |
| Tinted panel with accent spine | `.callout` |
| Image + caption | `figure.figure` > `img.figure__img` + `.caption` |
| Code, file tree, terminal | `pre.code`, `pre.tree`, `pre.term` (spans: `code__hl`, `code__c`, `tree__hl`, `term__prompt`) |
| Text tweaks | `.lede`, `.dim`, `.muted`, `.hl`, `.small` |
| Small print at the bottom | `.footnote` |
| Appear on click | add `fragment` to any element |

See `slides/03-points.html` and `slides/04-two-columns.html` for examples.
Replace the example slides when starting a real deck.

## Theme

Change the look by editing the variables in `:root` in `css/theme.css`
(colours, fonts, sizes) before touching anything else. Describe the theme here
in a line or two once it's decided, so it stays consistent.

## Gotchas

- **Overflow is silent** (rule 5). With `center: false`, a `<section>` grows to
  fit its content and reveal clips whatever runs past 1280x720.
- **Grid children need `min-width: 0`**, or a long word or wide image pushes a
  column past the grid. `theme.css` sets it for `.cols`; a new grid needs it too.
- **`box-sizing: border-box` where an element has `width: 100%` plus a border**,
  or the border overflows the column.
- **reveal sets `display: block` on every `<section>`,** so `display: flex` on
  a section class does nothing. To centre content vertically, wrap it in
  `div.center` (a full-height flex column).
- **Decorative full-bleed layers** should carry `aria-hidden="true"`, so the
  overflow check ignores them. Things in `.footnote` may use the bottom margin.

## Animations (optional, manim)

For animated diagrams, write a manim Community scene in `animations/*.py`,
render it to MP4, and put it on a slide with
`<section data-background-video="assets/video/name.mp4">`.
manim needs cairo/pango, which are easiest from conda-forge:

```
micromamba create -f animations/environment.yml        # once
micromamba run -n manim manim -ql -s scene.py Name     # check a still first
micromamba run -n manim manim -r 1920,1080 --fps 30 scene.py Name
```

Pango can't read woff2: use TTF fonts in `animations/fonts/` to match the deck.
A `rate_func` passed to `self.play()` overrides every animation in it; put it
on the individual animation instead.

## Facts

<!-- Names, numbers, quotes and sources the deck must get right. -->
- TODO
