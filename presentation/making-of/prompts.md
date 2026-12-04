# Making of: the prompts, verbatim

Every prompt given to Claude Code (Opus 5.5) while making this deck, unedited,
typos included. Each entry has a short note on what came out of it. How to
present these in Part 2 is still open.

---

## 1 · 2026-12-03

> hi, let's go grab my presentations github project and put it in ~/presentations then let's start a new presentation. I'll get you the notes for that one second. We'll probably need to install reveal js as well.

**What happened:** no `gh` CLI, so Claude found the GitHub account via `ssh -T git@github.com` (Zmeos) and cloned `Zmeos/presentations`. reveal.js turned out to be vendored per deck already. Node was missing (and no Homebrew), so it installed Node LTS v26.14.0 into `~/.local` after checking the SHA-256. Noted Chrome is missing (needed by `npm run shots`). Asked for folder name, length, and theme.

---

## 2 · 2026-12-04

> Mít video on how to speak. Let's just add a thumbnail on the right and bullet points on the left.
> Success in life
> 1. Speak
> 2. Write
> 3. Quality of your ideas
>
> Two part presentation.
> 1. How I make presentations
> 2. How I made this specific presentation in detail. Prompt for prompt (?)
>
> Part 1:
> Example slides from other presentations:
> 1. Synthwave presentation. Intro then random slide.
> 2. HTR, random slide. Then animation slide.
> (One full slide for each example. Essentially we just copy those slides so the viewer gets the full experience).
>
> How do I make this?
> Reveal js.
> Modified repo
> (Let's discuss this slide in detail, might be more than a slide.)
>
>
> Part 2:
>
>
>
> Other suggestons:
> Use 3blue1brown's repo for animations. (Grab a slide from a colleague's deck).
>
> Please ask questions on what you wonder. Look at how the other presentations are made to inform both the style and the content of this presentaiton.

**What happened:** Claude read all six decks, worked out "Mít" = MIT (Patrick Winston, *How to Speak*), "HTR" = the September strux deck and its animated disputation scene, and that the repo's history (CDN single file → per-slide build → bundles) is the "modified repo" story. Asked five questions: which synthwave deck, where a colleague's deck is, how to log prompts, theme, audience/length/title.

---

## 3 · 2026-12-04

> 1. can you show be both plz? 2. not in this repo at all. 3. yes. let's keep them verbatim for now. And consider how to present them best later. 4. let's make a new theme. quiet indeed. 5. how I make presentations is the right title. Let's aim for 15 min, but can be longer if needed. Audience is other techincal people and academics.

**What happened:** opened both synthwave decks in the browser. Scaffolded `how-i-make-presentations/` from the gdelt deck's tooling, new "quiet page" theme (off-white, ink blue, Source Serif 4 / Inter / JetBrains Mono), downloaded the How to Speak thumbnail, started this log.

---

## 4 · 2026-12-04 (sent mid-task)

> they're the same let's just use rule the world.

**What happened:** froze a copy of Rule the World into `examples/rule-the-world/` with its CDN reveal.js and Google fonts vendored, and a copy of the strux deck into `examples/strux/`. The example slides show those copies full-screen in an iframe; arrow keys are forwarded so the embedded slide's fragments still play.

---

## 5 · 2026-12-04

> let's setup manim and make an example animation, probably much easier than getting a colleague's presentation. Let's discuss 9.

**What happened:** manim wouldn't install with uv: pycairo has no macOS wheel and there's no Homebrew for Cairo. Switched to micromamba + conda-forge (Cairo, Pango, ffmpeg prebuilt, no sudo). Wrote `animations/the_loop.py`: the prompt → slides → build → shots → look loop, a dot running it faster each lap, in the deck's colours and fonts. First still had every card stuck blue (`rate_func=linear` on `play()` overrode `Indicate`'s there-and-back) and the closing line overlapping the cards; fixed both, rendered 1080p, added as slide 9b. Pulled repo stats for the slide 9 discussion.

---

## 6 · 2026-12-04

> Let's ignore the old April setup. Just explain the September setup. We can spend two slides or more on that. Let's move manim to the end of part 1. As it's more of a demo, similar to the other demo slides. Also for the synthwave demo, let's use tmux instead. And a tmux example slide. Let's also use the stage 5 intro slide as a demo. The main interesting thing is what this repo does and what rules are used for presentation making.

**What happened:** froze a copy of the tmux deck into `examples/tmux/` (CDN reveal.js, fonts and one Medium-hosted image vendored). Demos are now tmux title, tmux "The Claude Code workflow", Rule the World "STAGE 05", strux "Transcription Quality", strux scene. Replaced the slide 9 placeholder with three setup slides: "One deck is one folder" (file tree + build/shots/bundle), "The rules live in CLAUDE.md" (seven rules), "Why screenshots: overflow is silent" (with a terminal panel in the real `shots.mjs` output format). The manim loop moved to the end of Part 1, right after the screenshot slide it illustrates.

---

## 7 · 2026-12-04

> we need to introduce reveal js, let's spend a slide explaning that. Also include that it's entirely defined using text, thus well suited to being made by claude.

**What happened:** new slide 10 "reveal.js: a presentation is a web page" before the repo slides: four bullets (what it is, a slide is a `<section>`, built-ins, anything a web page can do), a callout "It's all text… so Claude can write every part of it, and git can diff it", and a minimal whole-deck code sample on the right. Renumbered the following slide files.

---

## 8 · 2026-12-04

> Let's say we have 3 parts. 1. Demos, 2. How the presentation is made, 3. Details on how it was made. Let's make the reveal.js slide much simpler, waaay less text. We don't need to know who made it. Just what it is, and what it does. We don't need the one deck one folder slide. That can just be one line in a slide. The loop slide is good. Also, let's make a manim slide demo, ideally something that shows some cool math concept just like 3blue1brown would do. We could just use a demo they already have.

**What happened:** three parts with their own dividers. reveal.js slide cut to "A presentation is a web page. A slide is a `<section>`. It's all text, so Claude can write all of it." plus a seven-line code sample. Folder slide deleted; "One deck is one folder: …" is now one line on the rules slide. New manim demo `animations/fourier_pi.py`: the π glyph drawn by 100 rotating arrows (a Fourier series, the 3b1b "But what is a Fourier series?" idea), dark 3b1b-style. 3b1b's own video code uses his manimgl fork and private assets, so it was written fresh for manim CE. The glyph is three overlapping outlines, merged with `Union` into one closed curve first. Checked preview frames, rendered 1080p, placed as the last demo of Part 1.

---

## 9 · 2026-12-04

> for the claude rules, let's highlight rule 5. Then have a look at the loop. Some of those arrows are a bit janky. Let's turn slide 14, with the overflow is slient to a line on another slide.

**What happened:** rule 5 now has a tinted band with an accent spine, and its reason became the overflow line ("Overflow is silent: text past the slide edge just disappears. A script screenshots every slide and flags it."); the overflow slide is gone and its explanation moved to rule slide's speaker notes. The loop, from extracted frames: arrows hit box corners and one ran through a caption, the dot jumped across each box, and the highlight flooded the card dark blue (text unreadable). Rebuilt it: captions inside the cards, every arrow from the middle of one side to the middle of the facing side with the same bend, the dot passes behind each card, and the card gets a light blue tint and accent outline while the dot is inside. A first check said the highlight wasn't there at all; sampling pixel colours showed it was, just a few frames later than the frame checked.

---

## 10 · 2026-12-04

> show me the presentation

**What happened:** rebuilt and opened `presentation.html` in the browser.
