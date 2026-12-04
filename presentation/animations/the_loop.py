"""The loop: how every slide in this deck gets made.

    prompt -> slides/*.html -> presentation.html -> shots/*.png -> (look) -> prompt

Render (from this folder):
    MAMBA_ROOT_PREFIX=~/.local/share/mamba micromamba run -n manim \
        manim -r 1920,1080 --fps 30 the_loop.py TheLoop
The video lands in media/videos/the_loop/1080p30/TheLoop.mp4; copy it to
../assets/video/ (npm run anim does both).

Colours and fonts match css/theme.css ("quiet page").
"""
from pathlib import Path

import manimpango
from manim import *

HERE = Path(__file__).parent
for ttf in sorted((HERE / "fonts").glob("*.ttf")):
    manimpango.register_font(str(ttf))

PAPER = ManimColor("#f6f4ef")
PAPER_2 = ManimColor("#ece9e1")
RULE = ManimColor("#d9d5cb")
INK = ManimColor("#1f1f1d")
INK_2 = ManimColor("#4a4945")
MUTED = ManimColor("#8a877f")
ACCENT = ManimColor("#2f5b86")
ACCENT_TINT = ManimColor("#dce5ee")   # light ink blue; text stays readable on it

SERIF = "Source Serif 4"
SANS = "Inter"
MONO = "JetBrains Mono"

config.background_color = PAPER


def node(label: str, sub: str, mono: bool = True) -> VGroup:
    """A rounded card: label on top, small caption inside it underneath."""
    text = Text(label, font=MONO if mono else SANS, color=INK, font_size=30)
    cap = Text(sub, font=SANS, color=MUTED, font_size=19)
    inner = VGroup(text, cap).arrange(DOWN, buff=0.16)
    box = RoundedRectangle(
        corner_radius=0.14,
        width=max(inner.width + 0.8, 3.2),
        height=inner.height + 0.5,
        stroke_color=RULE,
        stroke_width=2,
        fill_color=PAPER_2,
        fill_opacity=1,
    )
    inner.move_to(box)
    card = VGroup(box, inner)
    card.set_z_index(2)          # cards sit above the dot, so it passes behind them
    return card


class TheLoop(Scene):
    def construct(self):
        title = Text("The loop", font=SERIF, weight=SEMIBOLD, color=INK, font_size=52)
        title.to_corner(UL, buff=0.7)
        rule = Line(ORIGIN, RIGHT * 0.8, color=ACCENT, stroke_width=5)
        rule.next_to(title, DOWN, buff=0.22, aligned_edge=LEFT)

        nodes = [
            node("prompt", "I say what I want", mono=False),
            node("slides/*.html", "Claude Code edits"),
            node("presentation.html", "npm run build"),
            node("shots/*.png", "npm run shots"),
        ]
        # Diamond: top, right, bottom, left.
        centre = DOWN * 0.45
        for n, p in zip(nodes, [UP * 2.0, RIGHT * 4.3, DOWN * 2.0, LEFT * 4.3]):
            n.move_to(centre + p)
        boxes = [n[0] for n in nodes]

        # Every arrow leaves the middle of one side and enters the middle of the
        # next card's facing side, all with the same clockwise bend.
        exits = [boxes[0].get_right(), boxes[1].get_bottom(), boxes[2].get_left(), boxes[3].get_top()]
        entries = [boxes[1].get_top(), boxes[2].get_right(), boxes[3].get_bottom(), boxes[0].get_left()]
        arrows = VGroup(*[
            CurvedArrow(exits[i], entries[i], angle=-PI / 2.6, color=MUTED,
                        stroke_width=3, tip_length=0.2)
            for i in range(4)
        ])
        # Inside each card, the dot runs from where it entered to where it leaves.
        insides = [Line(entries[i], exits[(i + 1) % 4]) for i in range(4)]

        self.play(Write(title), Create(rule), run_time=1.0)
        for i, n in enumerate(nodes):
            self.play(FadeIn(n, shift=UP * 0.15), run_time=0.45)
            if i < 3:
                self.play(Create(arrows[i]), run_time=0.35)
        look = Text("look", font=SANS, color=ACCENT, font_size=24, slant=ITALIC)
        look.next_to(arrows[3].point_from_proportion(0.5), UL, buff=0.12)
        self.play(Create(arrows[3]), FadeIn(look), run_time=0.5)

        # A dot runs the loop, faster each lap: iteration gets cheap. Each card
        # outlines in the accent colour while the dot is inside it.
        dot = Dot(radius=0.11, color=ACCENT).move_to(exits[0]).set_z_index(1)
        self.play(FadeIn(dot, scale=0.5), run_time=0.3)
        for per_edge in [0.9, 0.5, 0.3, 0.18]:
            for i in range(4):
                self.play(MoveAlongPath(dot, arrows[i]), run_time=per_edge, rate_func=linear)
                self.play(
                    MoveAlongPath(dot, insides[i], rate_func=linear),
                    boxes[(i + 1) % 4].animate(rate_func=there_and_back)
                        .set_stroke(ACCENT, width=6).set_fill(ACCENT_TINT),
                    run_time=per_edge * 0.8,
                )

        verdict = Paragraph("repeat until", "it looks right", font=SERIF, color=INK_2,
                            font_size=30, alignment="center", line_spacing=0.8)
        verdict.move_to(centre)
        self.play(FadeOut(dot), FadeIn(verdict, shift=UP * 0.1), run_time=0.8)
        self.wait(2.5)
