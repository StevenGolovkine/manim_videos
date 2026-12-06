"""
Visual proof of the sums of odd integers IV.
Proofs without Words III. Roger B. Nelsen. p. 113.
"""
import numpy as np

from manim import ThreeDScene
from manim import Create, Uncreate, Write
from manim import Brace, VGroup, FadeIn, FadeOut, FunctionGraph
from manim import TransformFromCopy
from manim import Circle, MathTex, Text, Tex

from manim import ManimColor, config, interpolate_color
from manim import DEGREES, LEFT, RIGHT, DOWN, LIGHT, ORIGIN, OUT, UP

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


class OddIntegersSum(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE

        txt_copy = Text(
            r"@chill.maths", font_size=12,
            font="CMU Typewriter Text", weight=LIGHT, color=BLACK
        ).to_edge(RIGHT + DOWN, buff=0.1)
        self.add(txt_copy)
        self.add_fixed_in_frame_mobjects(txt_copy)

        # Introduction text
        txt_title = [
            Tex(r"La somme des", font_size=48, color=BLACK),
            Tex(r"entiers impairs", font_size=48, color=BLACK),
        ]
        txt_title = VGroup(*txt_title).arrange(DOWN).move_to([0, 2, 0])

        txt = [
            Tex(r"Démonstration", font_size=36, color=BLACK),
            Tex(r"Roger B. Nelsen", font_size=28, color=BLACK)
        ]
        txt = VGroup(*txt).arrange(DOWN)

        results = [
            Tex(r"$\displaystyle\sum_{k=1}^n (2k-1) = n^2$", font_size=24, color=BLACK),
        ]
        results = VGroup(*results).arrange(DOWN).move_to([0, -1, 0])

        self.add(
            txt_title,
            txt,
            results
        )
        self.wait(1)
        self.play(
            Uncreate(txt_title),
            Uncreate(txt),
            Uncreate(results),
            run_time=0.5
        )
        self.wait(0.5)

        n = 7
        spacing = 0.31
        radius = 0.105
        pyramid_top = 2.44
        square_top = -0.29

        def shaded_ball(rim, body, highlight):
            body, highlight = ManimColor(body), ManimColor(highlight)
            ball = VGroup(
                Circle(radius=radius, stroke_width=0, fill_color=rim, fill_opacity=1)
            )
            for progress in np.linspace(0, 1, 16):
                ball.add(
                    Circle(
                        radius=radius * (0.965 - 0.89 * progress),
                        stroke_width=0,
                        fill_color=interpolate_color(body, highlight, progress),
                        fill_opacity=1,
                    ).shift(radius * 0.43 * progress * (LEFT + DOWN))
                )
            return ball

        dark_ball = shaded_ball("#211E20", "#332F31", "#EEEEEE")
        light_ball = shaded_ball("#C6C8CA", "#92979A", "#F5F5F5")

        def point(column, row, top):
            return np.array([column * spacing, top - row * spacing, 0])

        odd_rows = VGroup()
        dark_half = VGroup()
        light_half = VGroup()
        square_dark = VGroup()
        square_light = VGroup()
        half_width = (n - 1) / 2

        for row in range(n):
            odd_row = VGroup()
            for column in range(-row, row + 1):
                if column >= 0:
                    ball = dark_ball.copy()
                    dark_half.add(ball)
                    square_dark.add(ball.copy().move_to(
                        point(column - half_width, row, square_top)
                    ))
                else:
                    ball = light_ball.copy()
                    light_half.add(ball)
                    # A light row becomes a column above the square's diagonal.
                    square_light.add(ball.copy().move_to(
                        point(row - half_width, -column - 1, square_top)
                    ))
                odd_row.add(ball.move_to(point(column, row, pyramid_top)))
            odd_rows.add(odd_row)

        formula = MathTex(
            r"1 + 3 + 5 + \cdots + (2n - 1) = n^2",
            font_size=24,
            color=BLACK,
        ).move_to([0, 3.27, 0])

        self.play(Write(formula))
        for row in odd_rows:
            self.play(FadeIn(row), run_time=0.25)
        self.wait(0.5)
        self.play(TransformFromCopy(dark_half, square_dark), run_time=1.4)
        self.play(
            TransformFromCopy(light_half, square_light, path_arc=-np.pi / 2),
            run_time=1.7,
        )

        # Finish
        self.wait(2)
        self.play(*[FadeOut(mob)for mob in self.mobjects])

        # Logo
        ref = [
            Tex(r"Math Made Visual,", font_size=30, color=BLACK),
            Tex(r"MAA, 2006, p.4.", font_size=30, color=BLACK),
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
