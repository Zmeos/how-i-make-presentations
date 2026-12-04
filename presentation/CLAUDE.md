# How I make presentations deck

Same structure and house rules as `../template/CLAUDE.md`:
one `<section>` per file in `slides/` (filename order = slide order),
`presentation.html` is generated, no inline `style=` (add a class to
`css/components.css`), everything vendored, run `npm run shots` and look at
the PNGs after any layout change.

## Prompt log (closed)

`making-of/prompts.md` holds every prompt verbatim, 1-10. **Logging has
stopped** (the user ended it after prompt 10, not including the prompt that
ended it); don't append new prompts. Slide 16 shows all of them as a wall,
deliberately too small to read: `tools/prompts-wall.py` generates
`making-of/prompts-wall.html` from the log and the slide inlines it
(`npm run prompts`).

## Theme: "quiet page"

Off-white paper, near-black ink, one ink-blue accent (`--accent`). Source
Serif 4 headings, Inter body, JetBrains Mono for prompts/code. Keep it plain:
the embedded example decks bring their own colour.

## Example slides (`section.embed`)

- `examples/tmux/`, `examples/rule-the-world/` and `examples/strux/` are **frozen copies** of my
  other decks, with all CDN files vendored. Never edit the copies except to
  fix offline loading.
- An embed slide is `<section class="embed" data-background-iframe="examples/…#/N">`.
  The script at the end of `template.html` offers arrow keys to the embedded
  deck first (reveal postMessage `availableFragments`), so its fragments play
  before this deck advances.
- Picks: tmux title (`#/0`) and "The Claude Code workflow" (`#/7`); Rule the
  World "Final form / STAGE 05" (`#/7`); strux "Transcription Quality" (`#/0`; the public strux copy holds only the two slides shown)
  and the disputation scene (`#/scene`).

## Structure

Three parts:
1. **Demos**: example slides from earlier decks (embeds), then the manim
   Fourier-π animation (3b1b style, dark, deliberately not the deck theme).
2. **How the presentations are made**: reveal.js (one slide, very little text:
   what it is, what it does, "it's all text so Claude can write all of it"),
   the rules in CLAUDE.md (one line mentions "one deck is one folder"; no
   separate folder slide; rule 5 "screenshot and look" is highlighted and
   carries the "overflow is silent" line, no separate overflow slide), the
   loop animation.
3. **How this one was made**: one slide, every prompt as a wall (slide 16).
   The user tried five one-prompt-per-slide close-ups and dropped them: the
   wall alone works.

**Don't cover the April one-big-file setup.** Keep text on slides short; the
user cut the reveal.js slide down hard. The interesting part is what the repo
does and which rules govern making a presentation.

## Animations (manim)

`animations/*.py` are manim Community scenes (`the_loop.py`, `fourier_pi.py`), run in the micromamba env
`manim` (see `animations/environment.yml`; `MAMBA_ROOT_PREFIX=~/.local/share/mamba`).
They use the theme colours and the TTFs in `animations/fonts/` (Pango can't read
woff2). Check a still first (`manim -ql -s`), then `npm run anim`. Gotcha: a
`rate_func` passed to `self.play()` overrides every animation in it, including
`Indicate`'s there-and-back; put it on the individual animation instead.

## Facts

- "Success in life… speak, write, quality of your ideas, in that order":
  Patrick Winston, *How to Speak*, MIT (youtube.com/watch?v=Unzc731iCUY).
- Audience: technical people and academics. Target 15 min, can run longer.
