# How I make presentations

A reveal.js deck in three parts: demos (live slides from earlier decks and a
manim animation), how the presentations are made, and how this deck was made,
prompt by prompt (`making-of/prompts.md`). Aim: 15 minutes.

## Presenting

Open `presentation.html` in a browser. `S` opens the speaker view, `F`
fullscreens, `Esc` shows the overview. Everything is vendored, so it works offline.

## Editing

```
npm run build     # slides/*.html + template.html -> presentation.html
npm run shots     # build, screenshot every slide to shots/, report overflow (needs Chrome)
npm run check     # same overflow check, no screenshots
npm run pdf       # export via decktape
npm run bundle    # one self-contained file in dist/
npm run anim      # render animations/*.py (manim) -> assets/video/*.mp4
```

manim runs from a micromamba env (pycairo/pango have no macOS wheels on PyPI):

```
MAMBA_ROOT_PREFIX=~/.local/share/mamba micromamba create -f animations/environment.yml
```

## Open items

- Part 3: how to present the prompts.
- `bundle` does not inline the iframe'd example decks yet.
