# How I make presentations

I make my talks as [reveal.js](https://revealjs.com) decks written entirely by
[Claude Code](https://claude.com/claude-code). A deck is a folder of plain
text files: one HTML file per slide, a little CSS, a build script, and a
`CLAUDE.md` with the rules Claude follows. Because it's all text, Claude can
write every part of it. Because a script screenshots every slide, Claude can
check its own layout.

## View the presentation

**▶ [zmeos.github.io/how-i-make-presentations](https://zmeos.github.io/how-i-make-presentations/)**

It runs in the browser: arrow keys to move, `S` for the speaker view, `Esc`
for an overview of all slides. The last slide shows every prompt used to
make it; they're readable in [`presentation/making-of/prompts.md`](presentation/making-of/prompts.md).

## Get started with your own

You need [Claude Code](https://claude.com/claude-code), Node.js 18+ and
Google Chrome (for the screenshots). There's no `npm install`.

```sh
git clone https://github.com/Zmeos/how-i-make-presentations.git
cp -r how-i-make-presentations/template my-talk
cd my-talk
npm run build && open presentation.html   # the five example slides
claude
```

Then describe your talk to Claude, for example:

> Make a 15-minute talk on X for an audience of Y, in three parts: ... .
> Short text on every slide. Fill in the header of CLAUDE.md.

From there, iterate in plain language ("slide 4 has too much text", "make the
theme dark with an orange accent"). Claude edits the slide files, rebuilds,
screenshots every slide and looks at the screenshots before it reports back.
When you decide something worth keeping, ask Claude to add it to `CLAUDE.md`.

The template is also [viewable online](https://zmeos.github.io/how-i-make-presentations/template/presentation.html).
[`template/README.md`](template/README.md) has the details, and
[`template/CLAUDE.md`](template/CLAUDE.md) holds the rules Claude works by.

## What's in this repo

- [`presentation/`](presentation/): the talk *How I Make Presentations*:
  demos from earlier decks, how the setup works, and how this deck was made.
- [`template/`](template/): a starter for your own deck: the build and
  screenshot tools, a plain theme, five example slides, and a general `CLAUDE.md`.

## The rules, in short

1. One slide per file; filename order is slide order.
2. Never edit the generated `presentation.html`.
3. No inline `style=`; add a class to `components.css`.
4. Everything vendored: no CDNs, works offline.
5. **After any layout change, screenshot and look.** Overflow is silent: text
   past the slide edge just disappears. `npm run shots` screenshots every
   slide and flags it.
6. Write down every gotcha, once.
7. Keep the facts (names, numbers, sources) in `CLAUDE.md`.

## Notes

- The demo slides embed frozen copies of earlier decks in
  `presentation/examples/`; the strux one is cut down to the two slides shown.
- The animations are [manim](https://www.manim.community) scenes in
  `presentation/animations/`; the rendered videos are in `presentation/assets/video/`.
- Licence: [MIT](LICENSE). Third-party code and fonts in `vendor/` folders
  keep their own licences (reveal.js: MIT; Source Serif 4, Inter, JetBrains
  Mono: SIL OFL).
