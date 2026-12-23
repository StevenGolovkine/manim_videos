"""
Visual proof of A Triangular Sum.
Proofs without Words III. Roger B. Nelsen. p. 147.
"""
import numpy as np

from manim import MovingCameraScene, Scene, ManimColor
from manim import Create, Uncreate, Write
from manim import Brace, VGroup, FadeIn, FadeOut, FunctionGraph, Rotate, Line
from manim import Text, Tex, Rectangle, RoundedRectangle, Transform, Dot
from manim import Circle, Polygon, LaggedStart

from manim import config
from manim import LEFT, RIGHT, DOWN, LIGHT, UP, PI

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



class Tri(MovingCameraScene):
    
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
            Tex(r"Une somme", font_size=48, color=BLACK),
            Tex(r"triangulaire", font_size=48, color=BLACK),
        ]
        txt_title = VGroup(*txt_title).arrange(DOWN).move_to([0, 2, 0])


        txt = [
            Tex(r"Démonstration", font_size=36, color=BLACK),
            Tex(r"Roger B. Nelsen", font_size=28, color=BLACK),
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

        def formula(expression, font_size=23):
            return Tex(
                r"$\displaystyle " + expression + "$",
                font_size=font_size, color=BLACK,
            )

        series = r"\sum_{k=0}^{n} t\!\left(2^k\right)"
        total = r"t\!\left(2^{n+1}+1\right)"
        statement = formula(
            r"t(n)=1+2+\cdots+n"
        ).scale_to_fit_width(4.08).move_to(3.10 * UP)
        conclusion = formula(
            "3" + series + "=" + total + "-3.", font_size=25
        ).move_to(2.90 * DOWN)

        sizes = (1, 2, 4, 8)
        spacing = 0.236
        radius = spacing / 4
        apex = 2.02 * UP + 0.08 * LEFT
        shade = "#DADBDD"
        excluded_color = "#A4A7AB"
        count_color = "#205883"

        def position(row, column):
            return apex + spacing * (row * DOWN + (column - row / 2) * RIGHT)

        rows = VGroup()
        for row in range(2 * sizes[-1] + 1):
            circles = VGroup()
            for column in range(row + 1):
                circles.add(Circle(
                    radius=radius, color=BLACK, stroke_width=2.4,
                    fill_color="#FFFFFF", fill_opacity=1,
                ).move_to(position(row, column)))
            rows.add(circles)
        rows.set_z_index(1)

        # Follow the first circle of each row along the left side.
        row_step = position(1, 0) - apex
        outward = (2 * LEFT + UP) / np.sqrt(5)

        def row_count(first, last, text):
            start = position(first, 0) - 0.4 * row_step + 0.15 * outward
            end = position(last, 0) + 0.4 * row_step + 0.15 * outward
            tick = 0.05 * outward
            bracket = VGroup(
                Line(start - tick, start), Line(start, end), Line(end, end - tick)
            ).set_stroke(count_color, width=1.8)
            count = formula(text, font_size=19).set_color(count_color)
            count.move_to((start + end) / 2 + (0.10 + count.width / 2) * outward)
            return VGroup(bracket, count)

        counts = VGroup(row_count(0, 1, "2"))
        row_sum = formula(
            r"2+\underbrace{1+2+4+\cdots+2^n}_{2^{n+1}-1}=2^{n+1}+1"
        ).set_color(count_color).move_to(2.78 * DOWN)
        if row_sum.width > 4.05:
            row_sum.scale_to_fit_width(4.05)

        total_brace = Brace(rows, direction=outward, buff=0.05, color=count_color)
        total_label = formula(r"2^{n+1}+1\ \text{lignes}", font_size=21)
        total_label.set_color(count_color).rotate(np.arctan(2))
        total_label.move_to(total_brace.get_tip() + 0.20 * outward)

        crosses = VGroup()
        for row in rows[:2]:
            for circle in row:
                center = circle.get_center()
                for diagonal in (UP + RIGHT, UP + LEFT):
                    crosses.add(Line(
                        center - radius * diagonal, center + radius * diagonal,
                        color=excluded_color, stroke_width=1.8,
                    ))
        crosses.set_z_index(2)

        def band(size):
            # Two upright triangles flank an inverted one in rows size+1 to 2*size.
            top, bottom = size + 1, 2 * size
            vertices = (
                (position(top, 0), position(bottom, 0), position(bottom, size - 1)),
                (position(top, 1), position(top, size), position(bottom, size)),
                (position(top, top), position(bottom, size + 1), position(bottom, bottom)),
            )
            return VGroup(*(
                Polygon(*points, color=BLACK, stroke_width=1.8,
                        fill_color=shade, fill_opacity=1)
                for points in vertices
            ))

        self.play(Write(statement))
        self.play(
            LaggedStart(*(FadeIn(row) for row in rows), lag_ratio=0.18),
            run_time=2.2,
        )
        self.play(
            rows[:2].animate.set_stroke(excluded_color),
            Create(crosses), FadeIn(counts[0]), run_time=0.8,
        )

        for size in sizes:
            term = r"2^n" if size == sizes[-1] else str(size)
            label = formula(r"3t(" + term + ")", font_size=19)
            edge = (position(size + 1, size + 1) + position(2 * size, 2 * size)) / 2
            label.next_to(edge, RIGHT, buff=0.15)
            if size == sizes[-1]:
                ellipsis = VGroup(*(
                    Dot(position(size + 1, size + 1) + 0.18 * RIGHT
                        + i * 0.06 * (DOWN + 0.5 * RIGHT), radius=0.012, color=BLACK)
                    for i in (-2, -1, 0)
                ))
                self.play(FadeIn(ellipsis), run_time=0.35)
            count = row_count(size + 1, 2 * size, term)
            counts.add(count)
            highlight = rows[2].animate.set_fill(shade) if size == 1 else FadeIn(band(size))
            self.play(highlight, Write(label), FadeIn(count))

        self.play(Write(row_sum), run_time=1.8)
        self.wait(1)
        self.play(FadeOut(counts), Create(total_brace), Write(total_label))
        self.wait(1.5)
        self.play(FadeOut(row_sum))
        self.play(Write(conclusion))

        # Finish
        self.wait(2)
        self.play(*[FadeOut(mob)for mob in self.mobjects])

        # Logo
        ref = [
            Tex(r"Proofs without words III,", font_size=30, color=BLACK),
            Tex(r"Roger B. Nelsen (2015)", font_size=30, color=BLACK),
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
