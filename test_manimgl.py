from manimlib import *


class TestScene(Scene):
    def construct(self):
        title = Text(
            "¿Fantasmas de cantidades difuntas?",
            font="Lato",
            font_size=42,
        )
        subtitle = Text(
            "George Berkeley — The Analyst (1734): áéíóúüñ",
            font="CMU Serif",
            font_size=28,
            color=YELLOW,
        ).next_to(title, DOWN, buff=0.4)
        formula = Tex(
            r"\frac{(x+o)^n - x^n}{o} \xrightarrow{o \to 0} n x^{n-1}"
        ).next_to(subtitle, DOWN, buff=0.6)

        self.play(Write(title))
        self.play(FadeIn(subtitle), Write(formula))
        self.wait(0.5)
