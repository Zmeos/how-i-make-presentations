# Presentation starter

How I make presentations: a reveal.js deck in a folder, written entirely by
Claude Code, with a `CLAUDE.md` that holds the rules. This folder is a working
starting point: five example slides, the build and screenshot tools, a plain
theme, and the rules.

## What you need

- [Claude Code](https://claude.com/claude-code)
- Node.js 18+ (the tools use no npm packages, so there's no `npm install`)
- Google Chrome (for screenshots; set `CHROME=/path/to/chrome` if it isn't
  found)
- Optional: Python 3 (single-file bundle, refetching fonts), micromamba +
  manim (animations)

## Try it

```
npm run build                 # makes presentation.html
open presentation.html        # or double-click it; works offline
npm run shots                 # screenshots of every slide in shots/
```

In the browser: arrow keys to move, `S` for speaker notes and a timer, `F` for
fullscreen, `Esc` for an overview of all slides.

## Making a new deck

1. **Copy this folder** and name it after the talk. One deck, one folder.
2. **Open Claude Code in it** and describe the talk: topic, audience, length,
   the parts you want, what the audience should leave with. Point it at any
   material (papers, notes, images in `assets/`). Something like:

   > Make a 15-minute talk on X for an audience of Y. Three parts: ... .
   > Start with an outline in slides/, short text on every slide. Fill in the
   > header of CLAUDE.md.

3. **Iterate in plain language.** "Slide 4 has too much text", "split this into
   two slides", "make the theme dark with an orange accent", "add a diagram of
   ...". Claude edits the slide files, rebuilds, takes screenshots and looks at
   them before reporting back.
4. **Keep `CLAUDE.md` alive.** When you decide something (a theme, a rule, a
   fact, a thing that went wrong), ask Claude to add it. It reads the file at
   the start of every session, so decisions stick without repeating them.
5. **Before the talk:** open `presentation.html` on the machine you'll present
   from. `npm run bundle` makes one self-contained HTML file in `dist/` if you
   need to send or copy it; `npm run pdf` makes a PDF as a backup.

## Why it works

- **It's all text.** A slide is a `<section>` in an HTML file. There is no
  binary format and no GUI, so Claude can write and change every part of it.
- **The rules live in `CLAUDE.md`,** not in your prompts: one slide per file,
  never edit the generated file, no inline styles, everything vendored,
  screenshot and look after every layout change, write down every gotcha,
  keep the facts straight.
- **Screenshots close the loop.** Text that runs past the slide edge just
  disappears without an error. `npm run shots` screenshots every slide and
  flags overflow, and Claude looks at the images, so it catches what reading
  the HTML would miss.
