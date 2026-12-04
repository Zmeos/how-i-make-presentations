"""Drawing π with circles: a Fourier series as a chain of rotating arrows.

The idea 3Blue1Brown made famous in "But what is a Fourier series?": any closed
curve is a sum of rotating arrows, each spinning at a whole-number speed.
Add enough of them, tip to tail, and the last tip traces the shape.

Here the shape is the π glyph from Source Serif 4. Its three overlapping
outlines are merged into one closed curve (Union), sampled at N points, and
the coefficients come from a plain discrete Fourier transform.

Render (from this folder):
    MAMBA_ROOT_PREFIX=~/.local/share/mamba micromamba run -n manim \
        manim -r 1920,1080 --fps 30 fourier_pi.py FourierPi
Styled like a 3b1b video (dark ground, manim's default palette), not like
this deck: it is a demo, like the other demo slides.
"""
from pathlib import Path

import manimpango
import numpy as np
from manim import *

HERE = Path(__file__).parent
for ttf in sorted((HERE / "fonts").glob("*.ttf")):
    manimpango.register_font(str(ttf))

config.background_color = ManimColor("#0f0f0f")

N_SAMPLES = 2000     # points sampled along the outline
N_ARROWS = 101       # frequencies -50..50
DRAW_TIME = 14       # seconds for one full turn of the slowest arrow


def outline_points(n: int) -> np.ndarray:
    """n evenly spaced points (as complex numbers) along the π outline."""
    glyph = Text("π", font="Source Serif 4", font_size=400).submobjects[0]
    parts = []
    for sp in glyph.get_subpaths():
        v = VMobject()
        v.set_points(sp)
        parts.append(v)
    shape = Union(*parts)
    shape.set_height(5.6).move_to(DOWN * 0.15)
    pts = np.array([shape.point_from_proportion(a) for a in np.linspace(0, 1, n, endpoint=False)])
    return pts[:, 0] + 1j * pts[:, 1], shape


def fourier(z: np.ndarray, freqs: list[int]) -> np.ndarray:
    k = np.arange(len(z))
    return np.array([np.mean(z * np.exp(-2j * np.pi * f * k / len(z))) for f in freqs])


class FourierPi(Scene):
    def construct(self):
        z, shape = outline_points(N_SAMPLES)

        half = N_ARROWS // 2
        # 3b1b order: constant first, then by speed: 1, -1, 2, -2, ...
        freqs = [0] + [s * f for f in range(1, half + 1) for s in (1, -1)]
        coefs = fourier(z, freqs)

        caption = Text(f"{len(freqs) - 1} rotating arrows", font="Inter", font_size=26, color=GREY_B)
        caption.to_corner(UL, buff=0.5)

        ghost = shape.copy().set_fill(opacity=0).set_stroke(GREY_D, width=2, opacity=0.6)

        t = ValueTracker(0)

        def tips(time: float) -> np.ndarray:
            terms = coefs * np.exp(2j * np.pi * np.array(freqs) * time)
            chain = np.concatenate([[0], np.cumsum(terms)])
            return np.stack([chain.real, chain.imag, np.zeros(len(chain))], axis=1)

        # Skip the constant term (it is the offset to the shape's centre, not an arrow).
        start = tips(0)
        vectors = VGroup(*[
            Line(start[i], start[i + 1], stroke_width=max(0.6, 3.2 - 0.12 * i),
                 color=interpolate_color(BLUE_C, TEAL_B, min(1, i / 30)))
            for i in range(1, len(freqs))
        ])
        circles = VGroup(*[
            Circle(radius=abs(coefs[i]), stroke_width=1, color=BLUE_E, stroke_opacity=0.55).move_to(start[i])
            for i in range(1, len(freqs))
        ])

        def update(group):
            p = tips(t.get_value())
            for j, (vec, circ) in enumerate(zip(vectors, circles), start=1):
                a, b = p[j], p[j + 1]
                if np.allclose(a, b):
                    b = a + 1e-4 * RIGHT
                vec.put_start_and_end_on(a, b)
                circ.move_to(a)

        rig = VGroup(circles, vectors)
        rig.add_updater(update)

        trace = TracedPath(lambda: tips(t.get_value())[-1], stroke_color=YELLOW, stroke_width=4)

        self.play(FadeIn(caption), Create(ghost), run_time=1.5)
        self.play(FadeIn(rig), run_time=1.0)
        self.add(trace)
        self.play(t.animate.set_value(1), run_time=DRAW_TIME, rate_func=linear)
        rig.clear_updaters()
        self.play(FadeOut(rig), FadeOut(ghost), run_time=1.2)

        result = shape.copy().set_fill(YELLOW, opacity=0.18).set_stroke(width=0)
        self.play(FadeIn(result), run_time=1.0)
        self.wait(2)
