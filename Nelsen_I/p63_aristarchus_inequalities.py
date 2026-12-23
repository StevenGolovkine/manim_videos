"""
Visual proof of Aristarchus' inequalities.
Proofs without Words I. Roger B. Nelsen. p. 63.
"""
import numpy as np

from manim import MovingCameraScene
from manim import Arrow, DashedLine, Dot, Line, ParametricFunction
from manim import Create, Uncreate, Write
from manim import VGroup, FadeIn, FadeOut, FunctionGraph
from manim import MathTex, Text, Tex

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

class Aristarchus(MovingCameraScene):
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
            Tex(r"Les inégalités", font_size=48, color=BLACK),
            Tex(r"d'Aristarque", font_size=48, color=BLACK)
        ]
        txt_title = VGroup(*txt_title).arrange(DOWN).move_to([0, 2, 0])

        txt = [
            Tex(r"Démonstration", font_size=36, color=BLACK),
            Tex(r"Roger B. Nelsen", font_size=28, color=BLACK)
        ]
        txt = VGroup(*txt).arrange(DOWN)

        self.add(
            txt_title,
            txt,
        )
        self.wait(1)
        self.play(
            Uncreate(txt_title),
            Uncreate(txt),
            run_time=0.5
        )
        self.wait(0.5)

        alpha, beta = 1.09, 0.92
        plot_end = alpha + 0.035
        origin = np.array([-1.75, -1.38, 0])

        def point(x, y):
            return origin + 2.37 * x * RIGHT + 1.80 * y * UP

        def math_label(tex, font_size=22):
            return MathTex(tex, font_size=font_size, color=BLACK)

        def horizontal_tick(x):
            return Line(
                point(x, 0) + 0.055 * DOWN, point(x, 0) + 0.055 * UP,
                color=BLACK, stroke_width=1.8,
            )

        ratio_chain = (
            r"\frac{\sin\alpha}{\sin\beta}<\frac{\alpha}{\beta}"
            r"<\frac{\tan\alpha}{\tan\beta}"
        )
        statement = math_label(
            r"0<\beta<\alpha<\frac{\pi}{2}\ \Rightarrow\ " + ratio_chain,
            font_size=26,
        ).move_to(3.28 * UP)
        if statement.width > 4.05:
            statement.scale_to_fit_width(4.05)

        x_axis = Arrow(
            point(-0.075, 0), point(1.64, 0), buff=0,
            color=BLACK, stroke_width=2, tip_length=0.14,
        )
        y_axis = Arrow(
            point(0, -0.08), point(0, 2.23), buff=0,
            color=BLACK, stroke_width=2, tip_length=0.14,
        )
        one_tick = Line(
            point(0, 1) + 0.07 * LEFT, point(0, 1) + 0.07 * RIGHT,
            color=BLACK, stroke_width=1.8,
        )
        pi_tick = horizontal_tick(np.pi / 2)
        axis_labels = VGroup(
            math_label("x").next_to(x_axis.get_end(), UP, buff=0.065).shift(0.06 * LEFT),
            math_label("y").next_to(y_axis.get_end(), UP, buff=0.075),
            math_label("0").move_to(origin + 0.10 * LEFT + 0.145 * DOWN),
            math_label("1").next_to(one_tick, LEFT, buff=0.045),
            math_label(r"\pi/2").next_to(pi_tick, DOWN, buff=0.055),
        )

        sin_slope = np.sin(beta) / beta
        tan_slope = np.tan(beta) / beta
        sine_color, tangent_color = "#254B91", "#9B4428"
        sine, tangent = (
            ParametricFunction(
                lambda x, function=function: point(x, function(x)),
                t_range=[0, plot_end], color=color, stroke_width=2.6,
            )
            for function, color in ((np.sin, sine_color), (np.tan, tangent_color))
        )
        sine_secant, tangent_secant = (
            Line(
                origin, point(plot_end, slope * plot_end),
                color=BLACK, stroke_width=2,
            )
            for slope in (sin_slope, tan_slope)
        )
        sine_label = math_label(r"y=\sin x").set_color(sine_color).next_to(
            sine.get_end(), RIGHT, buff=0.075
        ).shift(0.085 * DOWN)
        tangent_label = math_label(r"y=\tan x").set_color(tangent_color).next_to(
            tangent.get_end(), RIGHT, buff=0.075
        ).shift(0.055 * DOWN)
        sine_secant_label = math_label(r"y=\frac{\sin\beta}{\beta}x").next_to(
            sine_secant.get_end(), RIGHT, buff=0.075
        ).shift(0.18 * UP)
        tangent_secant_label = math_label(r"y=\frac{\tan\beta}{\beta}x").next_to(
            tangent_secant.get_end(), RIGHT, buff=0.075
        ).shift(0.08 * UP)

        def guide(x, tex, heights):
            dashed_line = DashedLine(
                point(x, 0), point(x, max(heights)),
                color=BLACK, stroke_width=1.6, dash_length=0.085,
            )
            tick = horizontal_tick(x)
            label = math_label(tex).next_to(tick, DOWN, buff=0.055)
            dots = VGroup(
                *(Dot(point(x, y), radius=0.033, color=BLACK) for y in heights)
            ).set_z_index(1)
            return VGroup(dashed_line, tick), label, dots

        alpha_guide, alpha_label, alpha_dots = guide(
            alpha, r"\alpha",
            (np.sin(alpha), np.tan(alpha), sin_slope * alpha, tan_slope * alpha),
        )
        beta_guide, beta_label, beta_dots = guide(
            beta, r"\beta", (np.sin(beta), np.tan(beta))
        )

        comparisons = math_label(
            r"\sin\alpha<\frac{\sin\beta}{\beta}\alpha"
            r"\ ;\quad \frac{\tan\beta}{\beta}\alpha<\tan\alpha",
            font_size=24,
        )
        conclusion = math_label(r"\therefore\quad " + ratio_chain, font_size=26)
        proof = VGroup(comparisons, conclusion).arrange(DOWN, buff=0.26)
        proof.next_to(VGroup(beta_label, alpha_label), DOWN, buff=0.34).set_x(0)

        self.play(Write(statement))
        self.play(
            Create(x_axis), Create(y_axis), Create(one_tick), Create(pi_tick),
            Write(axis_labels),
        )
        self.play(Create(sine), Write(sine_label))
        self.play(Create(tangent), Write(tangent_label))
        self.play(Create(alpha_guide), Write(alpha_label), FadeIn(alpha_dots[:2]))
        self.play(Create(beta_guide), Write(beta_label), FadeIn(beta_dots))
        self.play(Create(sine_secant), Write(sine_secant_label))
        self.play(Create(tangent_secant), Write(tangent_secant_label))
        self.play(FadeIn(alpha_dots[2:]), run_time=0.5)
        self.play(Write(comparisons))
        self.play(Write(conclusion))

        self.wait(2)
        self.play(*[FadeOut(mob)for mob in self.mobjects])

        # Logo
        ref = [
            Tex(r"Proofs without words:", font_size=30, color=BLACK),
            Tex(r"Exercises in visual thinking", font_size=30, color=BLACK),
            Tex(r"Roger B. Nelsen (1993), p. 71", font_size=30, color=BLACK)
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
