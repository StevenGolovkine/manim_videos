"""
Visual proof of the Jordan inequality.
Proofs without Words II. Roger B. Nelsen. p. 79.
"""
import numpy as np

from manim import MovingCameraScene
from manim import Create, Uncreate, Write
from manim import Arc, Circle, Line, RightAngle, VGroup
from manim import FadeIn, FadeOut, FunctionGraph, MathTex, Text, Tex

from manim import config
from manim import LEFT, RIGHT, DOWN, LIGHT, UP

# COLORS
BLUE = "#B0E1FA"
VIOLET = "#E8C9FA"
RED = "#F79BC5"
GREEN = "#DBF9E7"
YELLOW = "#EFE9B7"
ORANGE = "#F6CCB0"
BLACK = "#000000"
WHITE = "#F4EDDE"

# Make it vertical
SCALE_FACTOR = 1
# Flip width => height, height => width
tmp_pixel_height = config.pixel_height
config.pixel_height = config.pixel_width
config.pixel_width = tmp_pixel_height
# Change coord system dimensions
config.frame_height = config.frame_height / SCALE_FACTOR
config.frame_width = config.frame_height * 9 / 16


class Jordan(MovingCameraScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.camera.frame.save_state()

        txt_copy = Text(
            r"@chill.maths", font_size=12,
            font="CMU Typewriter Text", weight=LIGHT, color=BLACK
        ).to_edge(RIGHT + DOWN, buff=0.1)
        self.add(txt_copy)

        # Introduction text
        txt_title = [
            Tex(r"Inégalité de Jordan", font_size=48, color=BLACK),
        ]
        txt_title = VGroup(*txt_title).arrange(DOWN).move_to([0, 2, 0])

        txt = [
            Tex(r"Démonstration", font_size=36, color=BLACK),
            Tex(r"Feng Yuefeng", font_size=28, color=BLACK)
        ]
        txt = VGroup(*txt).arrange(DOWN)

        self.add(
            txt_title,
            txt
        )
        self.wait(1)
        self.play(
            Uncreate(txt_title),
            Uncreate(txt)
        )
        statement = MathTex(
            r"0\le x\le\frac{\pi}{2}\ \Rightarrow\ "
            r"\frac{2x}{\pi}\le\sin x\le x",
            font_size=30,
            color=BLACK,
        ).move_to(3.28 * UP)

        # One unit of mathematical length is drawn as unit_radius on screen.
        x = 0.98
        unit_radius = 1.40
        O = np.array([-0.32, 1.23, 0])
        M = O + unit_radius * np.cos(x) * RIGHT
        height = unit_radius * np.sin(x)
        P = M + height * UP
        Q = M + height * DOWN
        A = O + unit_radius * RIGHT
        B = M + height * RIGHT

        stroke_width = 2.4
        axis = Line(
            [-2.03, O[1], 0], [2.03, O[1], 0],
            color=BLACK, stroke_width=stroke_width,
        )
        unit_circle = Circle(
            radius=unit_radius, color=BLACK, stroke_width=stroke_width
        ).move_to(O)
        chord_circle = Circle(
            radius=height, color=BLACK, stroke_width=stroke_width
        ).move_to(M)
        radius = Line(O, P, color=BLACK, stroke_width=stroke_width)
        chord = Line(P, Q, color=BLACK, stroke_width=stroke_width)
        right_angle = RightAngle(
            Line(M, B), Line(M, P), length=0.15,
            color=BLACK, stroke_width=1.8,
        )
        angle = Arc(
            radius=0.23, angle=x, arc_center=O,
            color=BLACK, stroke_width=1.8,
        )

        def label(tex, position):
            return MathTex(tex, font_size=25, color=BLACK).move_to(position)

        label_o = label("O", O + 0.055 * LEFT + 0.13 * DOWN)
        label_m = label("M", M + 0.12 * RIGHT + 0.13 * DOWN)
        label_a = label("A", A + 0.095 * RIGHT + 0.13 * DOWN)
        label_b = label("B", B + 0.095 * RIGHT + 0.13 * DOWN)
        label_p = label("P", P + 0.02 * RIGHT + 0.15 * UP)
        label_q = label("Q", Q + 0.02 * RIGHT + 0.15 * DOWN)
        label_one = label(
            "1", (O + P) / 2 + 0.13 * (np.sin(x) * LEFT + np.cos(x) * UP)
        )
        label_x = label("x", O + 0.32 * RIGHT + 0.13 * UP)
        label_sine = label(
            r"\sin x", M + 0.39 * height * UP + 0.115 * LEFT
        ).rotate(np.pi / 2)

        outer_color, inner_color, chord_color = "#23654D", "#254B91", "#9B4428"
        highlighted_lengths = VGroup(
            Arc(
                radius=height, start_angle=-np.pi / 2, angle=np.pi, arc_center=M,
                color=outer_color, stroke_width=3.4,
            ),
            Arc(
                radius=unit_radius, start_angle=-x, angle=2 * x, arc_center=O,
                color=inner_color, stroke_width=3.4,
            ),
            chord.copy().set_stroke(chord_color, width=3.4),
        )

        def comparison(first, second, third):
            formula = MathTex(
                first, r"\ge", second, r"\ge", third,
                font_size=25, color=BLACK,
            )
            for term, color in zip(
                formula[::2], (outer_color, inner_color, chord_color)
            ):
                term.set_color(color)
            return formula

        def caption(*parts, colors=()):
            line = Tex(*parts, font_size=19, color=BLACK)
            for part, color in zip(line, colors):
                part.set_color(color)
            return line

        def implication(formula, *captions):
            body = VGroup(formula, *captions).arrange(
                DOWN, aligned_edge=LEFT, buff=0.065
            )
            arrow = MathTex(r"\Rightarrow", font_size=25, color=BLACK)
            arrow.next_to(formula, LEFT, buff=0.15)
            return VGroup(arrow, body)

        premise = VGroup(
            MathTex(r"OB=OM+MP\ge OP=OA", font_size=24, color=BLACK),
        ).arrange(RIGHT, buff=0.16)
        compare_arcs = implication(
            comparison(r"\overset{\frown}{PBQ}", r"\overset{\frown}{PAQ}", r"\overline{PQ}"),
            caption(r"Les deux segments circulaires sont emboîtés."),
            caption(
                r"L'arc extérieur", r" n'est donc pas plus court.",
                colors=(outer_color,),
            ),
            caption(
                r"La corde", r" est le plus court chemin de $P$ à $Q$.",
                colors=(chord_color,),
            ),
        )
        substitute_lengths = implication(
            comparison(r"\pi\sin x", r"2x", r"2\sin x"),
            caption(r"Demi-cercle de rayon $\sin x$", colors=(outer_color,)),
            caption(r"Arc de rayon $1$ et d'angle $2x$", colors=(inner_color,)),
            caption(r"Corde de longueur $2\sin x$", colors=(chord_color,)),
        )
        conclusion = implication(MathTex(
            r"\frac{2x}{\pi}\le\sin x\le x", font_size=25, color=BLACK
        ))
        proof = VGroup(premise, compare_arcs, substitute_lengths, conclusion)
        proof.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        if proof.width > 4.05:
            proof.scale_to_fit_width(4.05)
        proof.next_to(VGroup(unit_circle, label_q), DOWN, buff=0.23).set_x(0)

        self.play(Write(statement))
        self.play(
            Create(axis),
            Create(unit_circle),
            Write(VGroup(label_o, label_a))
        )
        self.wait(1)
        self.play(
            Create(radius),
            Create(angle),
            Write(VGroup(label_p, label_one, label_x))
        )
        self.wait(1)
        self.play(
            Create(chord), Create(right_angle),
            Write(VGroup(label_m, label_q, label_sine)),
        )
        self.wait(1)
        self.play(Create(chord_circle), Write(label_b))
        self.play(Write(premise))
        self.play(Create(highlighted_lengths), Write(compare_arcs), run_time=2.2)
        self.wait(1)
        self.play(Write(substitute_lengths), run_time=1.8)
        self.wait(1)
        self.play(Write(conclusion))

        # Finish
        self.wait(4)
        self.play(*[FadeOut(mob)for mob in self.mobjects])

        # Logo
        ref = [
            Tex(r"Mathematics Magazine,", font_size=26, color=BLACK),
            Tex(r"vol. 69, no.2 (April 1996),", font_size=26, color=BLACK),
            Tex(r"p. 126.", font_size=26, color=BLACK),
        ]
        ref = VGroup(*ref)\
            .arrange(DOWN, aligned_edge=LEFT, center=False, buff=0.1)\
            .move_to([0, 2, 0])

        self.play(Write(ref))

        text = Text(
            "chill.maths", font="CMU Typewriter Text", weight=LIGHT, color=BLACK
        )
        # Ajouter un élément mathématique, par exemple une sinusoïde
        sine_wave = FunctionGraph(
            lambda x: 0.1 * np.sin(2 * np.pi * x),
            x_range=[-3, 3],
            color=BLACK
        )
        sine_wave.next_to(text, DOWN, buff=0.2)
        
        self.play(
            FadeIn(text, scale=0.5),
            Create(sine_wave),
            run_time=2
        )

        self.wait(1)
