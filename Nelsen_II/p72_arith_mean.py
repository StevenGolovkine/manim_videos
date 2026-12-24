"""
Visual proof of the arithmetic mean - geometric mean inequality V
Proofs without Words II. Roger B. Nelsen. p. 72.
"""
import numpy as np

from manim import MovingCameraScene
from manim import Create, Write, TransformFromCopy, UpdateFromAlphaFunc
from manim import VGroup, FadeIn, FadeOut, FunctionGraph
from manim import Circle, Dot, Line, RightAngle
from manim import MathTex, Text, Tex

from manim import config
from manim import LEFT, RIGHT, DOWN, LIGHT, UP

# COLORS
BLUE = "#B0E1FA"
VIOLET = "#E8C9FA"
RED = "#F79BC5"
PINK = "#FFC5CB"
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


class Mean(MovingCameraScene):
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
            Tex(r"L'inégalité", font_size=48, color=BLACK),
            Tex(r"arithmético-", font_size=48, color=BLACK),
            Tex(r"géométrique", font_size=48, color=BLACK),
        ]
        txt_title = VGroup(*txt_title).arrange(DOWN).move_to([0, 2, 0])

        txt = [
            Tex(r"Démonstration", font_size=36, color=BLACK),
            Tex(r"Sidney H. Kung", font_size=28, color=BLACK)
        ]
        txt = VGroup(*txt).arrange(DOWN).shift(1.55 * DOWN)
        statement = MathTex(
            r"\frac{x+y}{2}\geq\sqrt{xy}", font_size=40, color=BLACK
        ).move_to(0.1 * UP)

        self.add(txt_title, txt)
        self.play(Write(statement, stroke_color=BLACK), run_time=1.1)
        self.wait(1.4)
        self.play(FadeOut(txt_title), FadeOut(txt), FadeOut(statement))

        center = 1.23 * UP
        radius = 1.68
        distance = 0.60 * radius
        tilt = np.deg2rad(15)
        direction = np.cos(tilt) * RIGHT + np.sin(tilt) * UP
        normal = np.cos(tilt) * UP - np.sin(tilt) * RIGHT
        diagonal = (UP + RIGHT) / np.sqrt(2)
        xy_origin = radius * LEFT + 1.08 * DOWN
        z_origin = radius * LEFT + 1.58 * DOWN

        def chords(c):
            # The intersection bisects the second chord. Its projection
            # onto the first chord's normal gives the other midpoint.
            p = center + c * diagonal
            d = np.dot(p - center, normal)
            foot = center + d * normal
            half_xy = np.sqrt(radius**2 - d**2) * direction
            half_z = np.sqrt(radius**2 - c**2) * (UP + LEFT) / np.sqrt(2)
            return (foot - half_xy, p, foot + half_xy), (p + half_z, p, p - half_z)

        def label(tex, position=center, font_size=28):
            return MathTex(tex, color=BLACK, font_size=font_size).move_to(position)

        def heading(text):
            return Tex(
                r"\textbf{" + text + "}", font_size=32, color=BLACK
            ).move_to(3.45 * UP)

        def caption(text):
            return Tex(text, font_size=24, color=BLACK).move_to(3.13 * DOWN)

        def split_line():
            return VGroup(Line(color=BLACK, stroke_width=3), Dot(color=BLACK, radius=0.04))

        def measure():
            return VGroup(
                split_line(),
                Line(0.08 * DOWN, 0.08 * UP, color=BLACK, stroke_width=2.6),
                Line(0.08 * DOWN, 0.08 * UP, color=BLACK, stroke_width=2.6),
            )

        xy, zz = split_line(), split_line()
        xy_names = VGroup(label("x"), label("y"))
        z_names = VGroup(label("z"), label("z"))
        xy_bar, z_bar = measure(), measure()
        xy_values, z_values = xy_names.copy(), z_names.copy()

        def position_line(line, names, start, p, end, offset):
            line[0].put_start_and_end_on(start, end)
            line[1].move_to(p)
            names[0].move_to((start + p) / 2 + offset)
            names[1].move_to((p + end) / 2 + offset)

        def position_bar(bar, values, points, origin, side):
            # Align the chords on the left without changing either length.
            start, p, end = points
            split = origin + np.linalg.norm(p - start) * RIGHT
            tip = origin + np.linalg.norm(end - start) * RIGHT
            position_line(bar[0], values, origin, split, tip, 0.22 * side)
            bar[1].move_to(origin)
            bar[2].move_to(tip)

        def update_lengths(c):
            first, second = chords(c)
            position_line(xy, xy_names, *first, 0.17 * normal)
            position_line(zz, z_names, *second, -0.18 * diagonal)
            position_bar(xy_bar, xy_values, first, xy_origin, UP)
            position_bar(z_bar, z_values, second, z_origin, DOWN)

        update_lengths(distance)
        ring = Circle(radius=radius, color=BLACK, stroke_width=2.2).move_to(center)
        center_dot = Dot(center, radius=0.04, color=BLACK)
        center_name = label("O", center + 0.19 * DOWN + 0.07 * LEFT, 23)
        foot = xy[0].get_center()
        intersection = zz[0].get_center()
        ticks = VGroup(*(
            Line(-0.065 * diagonal, 0.065 * diagonal, color=BLACK, stroke_width=2.3)
            .move_to(zz[0].point_from_proportion(t))
            for t in (0.25, 0.75)
        ))
        distances = VGroup(
            Line(center, foot, color=BLACK, stroke_width=2.3),
            Line(center, intersection, color=BLACK, stroke_width=2.3),
            RightAngle(
                Line(foot, intersection), Line(foot, center),
                length=0.12, color=BLACK, stroke_width=1.8,
            ),
            RightAngle(
                Line(intersection, center), Line(intersection, zz[0].get_end()),
                length=0.12, color=BLACK, stroke_width=1.8,
            ),
        )
        distance_labels = VGroup(
            label("d", (center + foot) / 2 + 0.16 * LEFT, 25),
            label("c", (center + intersection) / 2 + 0.14 * (RIGHT + DOWN), 25),
        )

        title = heading("Théorème des cordes")
        product = label(r"xy=z^2\quad\Rightarrow\quad z=\sqrt{xy}", 2.46 * DOWN, 31)
        products_equal = caption(r"Sur chaque corde, le produit des\\deux longueurs est le même.")
        self.play(FadeIn(title), Create(ring), FadeIn(center_dot), FadeIn(center_name))
        self.play(Create(xy[0]), FadeIn(xy_names))
        self.play(Create(zz[0]), FadeIn(xy[1]), FadeIn(z_names))
        self.play(Create(ticks), FadeIn(products_equal), run_time=0.8)
        self.play(Write(product, stroke_color=BLACK), run_time=1.3)
        self.wait(1.4)

        def align_chord(line, bar, values, angle):
            self.play(TransformFromCopy(line, bar[0], path_arc=-angle))
            self.play(FadeIn(bar[1:]), FadeIn(values), run_time=0.45)

        align_chord(zz, z_bar, z_values, np.pi / 4)
        align_chord(xy, xy_bar, xy_values, -tilt)
        roots = VGroup(*(label(r"\sqrt{xy}", z.get_center(), 24) for z in z_values))
        self.play(FadeOut(z_values), run_time=0.25)
        z_values = roots
        self.play(FadeIn(z_values), run_time=0.45)
        self.wait(0.7)

        comparison = heading("Distances au centre")
        longer = caption(
            r"La corde la plus proche du centre\\est la plus longue."
        )
        strict = label(r"d<c\;\Rightarrow\; x+y>2\sqrt{xy}", 2.46 * DOWN, 30)
        self.play(
            FadeOut(title), FadeOut(ticks), FadeOut(products_equal), FadeOut(product),
            run_time=0.45,
        )
        self.play(
            FadeIn(comparison), Create(distances), FadeIn(distance_labels),
            run_time=1.3,
        )
        self.play(FadeIn(longer), run_time=0.6)
        self.play(Write(strict, stroke_color=BLACK), run_time=1.35)
        self.wait(2)

        equality = heading("Cas d'égalité")
        self.play(
            FadeOut(comparison), FadeOut(distances),
            FadeOut(distance_labels), FadeOut(strict), FadeOut(longer),
            run_time=0.5,
        )
        self.play(FadeIn(equality), run_time=0.5)
        moving = VGroup(xy, zz, xy_names, z_names, xy_bar, z_bar, xy_values, z_values)
        self.play(
            UpdateFromAlphaFunc(moving, lambda _, t: update_lengths((1 - t) * distance)),
            run_time=2.5,
        )
        equal = label(r"d=c=0\;\Rightarrow\; x+y=2\sqrt{xy}", 2.46 * DOWN, 28)
        diameters = caption(r"Deux diamètres de même longueur :\\$x=y=z$.")
        self.play(Write(equal, stroke_color=BLACK), FadeIn(diameters), run_time=1.4)
        self.wait(1.6)

        conclusion = caption(r"Égalité si et seulement si $x=y$.").shift(0.15 * DOWN)
        self.play(FadeOut(equal), FadeOut(diameters), FadeOut(equality), run_time=0.5)
        self.play(
            FadeIn(heading("Pour tous $x,y>0$")),
            Write(statement.move_to(2.52 * DOWN), stroke_color=BLACK),
            run_time=1.2,
        )
        self.play(FadeIn(conclusion), run_time=0.6)

        # Finish
        self.wait(3)
        self.play(*[FadeOut(mob)for mob in self.mobjects])

        # Logo
        ref = [
            Tex(r"College Mathematics Journal,", font_size=26, color=BLACK),
            Tex(r"vol. 26, no. 1,", font_size=26, color=BLACK),
            Tex(r"(Jan. 1995), p. 38.", font_size=26, color=BLACK)
        ]
        ref = VGroup(*ref)\
            .arrange(DOWN, aligned_edge=LEFT, center=False, buff=0.1)\
            .move_to([0, 2, 0])

        self.play(Write(ref, stroke_color=BLACK))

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
