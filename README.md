# How I make presentations

I make my talks as [reveal.js](https://revealjs.com) decks written entirely by
[Claude Code](https://claude.com/claude-code). A deck is a folder of plain
text files: one HTML file per slide, a little CSS, a build script, and a
`CLAUDE.md` with the rules Claude follows. Because it's all text, Claude can
write every part of it. Because a script screenshots every slide, Claude can
check its own layout.

This repo has two things:

| | What | View |
|---|---|---|
| [`presentation/`](presentation/) | The talk *How I Make Presentations*: demos from earlier decks, how the setup works, and every prompt used to make it ([`making-of/prompts.md`](presentation/making-of/prompts.md)). | [Open the slides](https://zmeos.github.io/how-i-make-presentations/) |
| [`template/`](template/) | A starter to make your own: the build and screenshot tools, a plain theme, five example slides, and a general `CLAUDE.md`. | [Open the template deck](https://zmeos.github.io/how-i-make-presentations/template/presentation.html) |

In the slides: arrow keys to move, `S` for speaker view, `Esc` for an overview.

## Make your own

1. Install [Claude Code](https://claude.com/claude-code), Node.js 18+ and
   Google Chrome.
2. Copy `template/` to a new folder named after your talk.
3. Open Claude Code in that folder and describe the talk: topic, audience,
   length, parts. Then iterate in plain language.

[`template/README.md`](template/README.md) has the details, and
[`template/CLAUDE.md`](template/CLAUDE.md) has the rules Claude works by.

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
