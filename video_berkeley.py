from manimlib import *
import numpy as np

# Palette (3b1b-inspired dark academic theme matching custom_config.yml #1a1a2e)
BG_CARD = "#22243d"
BG_CARD_ALT = "#262947"
BORDER_SUBTLE = "#3d4270"
ACCENT_BLUE = "#4FC3F7"
ACCENT_AMBER = "#FFB74D"
ACCENT_GREEN = "#81C784"
ACCENT_RED = "#EF5350"
ACCENT_PURPLE = "#B39DDB"
TEXT_MUTED = "#B0B5D6"
TEXT_WHITE = "#F5F7FA"

SPEAKER_COLORS = {
    "Héctor": ACCENT_BLUE,
    "David": ACCENT_AMBER,
    "Álvaro": ACCENT_GREEN,
}


class BerkeleyBaseScene(Scene):
    """Base scene providing consistent header, progress bar, speaker badge, and exact timing."""

    section_label = "Parte 1/5 · Contexto histórico"
    progress_fraction = 0.1
    initial_speaker = "Héctor"
    initial_ts = "00:00"

    def setup(self):
        self.elapsed = 0.0
        self.header_group = self._build_header(
            self.section_label,
            self.progress_fraction,
            self.initial_speaker,
            self.initial_ts,
        )
        self.add(self.header_group)

    def _build_speaker_badge(self, speaker: str, ts_label: str) -> VGroup:
        color = SPEAKER_COLORS.get(speaker, ACCENT_BLUE)
        label = Text(
            f"{speaker}  ·  {ts_label}",
            font="Lato",
            font_size=20,
            color=TEXT_WHITE,
        )
        dot = Dot(radius=0.07, color=color)
        content = VGroup(dot, label).arrange(RIGHT, buff=0.14)
        box = RoundedRectangle(
            width=content.get_width() + 0.44,
            height=0.46,
            corner_radius=0.12,
            fill_color=BG_CARD,
            fill_opacity=0.95,
            stroke_color=color,
            stroke_width=2.0,
        )
        content.move_to(box.get_center())
        badge = VGroup(box, content)
        badge.to_corner(UR, buff=0.32)
        return badge

    def _build_header(
        self, section_label: str, progress: float, speaker: str, ts_label: str
    ) -> VGroup:
        sec_text = Text(
            section_label,
            font="Lato",
            font_size=20,
            color=TEXT_MUTED,
        )
        sec_text.to_corner(UL, buff=0.36)

        bar_w = 4.6
        bar_bg = Rectangle(
            width=bar_w,
            height=0.07,
            fill_color=BORDER_SUBTLE,
            fill_opacity=0.6,
            stroke_width=0,
        )
        bar_bg.next_to(sec_text, DOWN, buff=0.12, aligned_edge=LEFT)

        fill_w = max(0.08, bar_w * min(max(progress, 0.0), 1.0))
        bar_fill = Rectangle(
            width=fill_w,
            height=0.07,
            fill_color=ACCENT_BLUE,
            fill_opacity=1.0,
            stroke_width=0,
        )
        bar_fill.align_to(bar_bg, LEFT).align_to(bar_bg, UP)

        divider = Line(
            LEFT * 6.8,
            RIGHT * 6.8,
            stroke_color=BORDER_SUBTLE,
            stroke_width=1.2,
            stroke_opacity=0.55,
        )
        divider.move_to(UP * 3.15)

        self.speaker_badge = self._build_speaker_badge(speaker, ts_label)
        return VGroup(sec_text, bar_bg, bar_fill, divider, self.speaker_badge)

    def play_timed(self, *anims, run_time: float = 1.0):
        self.play(*anims, run_time=run_time)
        self.elapsed += run_time

    def wait_until(self, target_sec: float):
        dt = target_sec - self.elapsed
        if dt > 0.01:
            self.wait(dt)
            self.elapsed += dt

    def set_speaker(self, speaker: str, ts_label: str, run_time: float = 0.45):
        new_badge = self._build_speaker_badge(speaker, ts_label)
        self.play_timed(
            Transform(self.speaker_badge, new_badge),
            run_time=run_time,
        )

    def make_card(
        self,
        width: float,
        height: float,
        stroke_color=BORDER_SUBTLE,
        fill_color=BG_CARD,
    ) -> RoundedRectangle:
        return RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.16,
            fill_color=fill_color,
            fill_opacity=0.92,
            stroke_color=stroke_color,
            stroke_width=1.8,
        )


# =============================================================================
# ESCENA 1: Contexto histórico (00:00 – 01:55 -> 115s)
# =============================================================================
class Scene01_Contexto(BerkeleyBaseScene):
    section_label = "Parte 1/5 · Contexto histórico"
    progress_fraction = 0.12
    initial_speaker = "Héctor"
    initial_ts = "00:00"

    def construct(self):
        # [00:00] Héctor (0 -> 18s): Portada animada
        title = Text(
            "Berkeley contra los infinitesimales (1734)",
            font="Lato",
            font_size=42,
            color=TEXT_WHITE,
        ).move_to(UP * 1.45)
        subtitle = Text(
            "Historia de las Matemáticas · Tema 11",
            font="Lato",
            font_size=24,
            color=ACCENT_BLUE,
        ).next_to(title, DOWN, buff=0.25)

        pamphlet = Text(
            "The Analyst: Un discurso dirigido a un matemático infiel",
            font="CMU Serif",
            font_size=24,
            color=ACCENT_AMBER,
        ).next_to(subtitle, DOWN, buff=0.35)

        # Timeline 1687 - 1704 - 1734 - 1735 - 1821
        tl_line = Line(LEFT * 5.6, RIGHT * 5.6, stroke_color=BORDER_SUBTLE, stroke_width=3)
        tl_line.move_to(DOWN * 1.35)
        milestones = [
            ("1687", "Principia", ACCENT_BLUE),
            ("1704", "De quadratura", ACCENT_BLUE),
            ("1734", "The Analyst", ACCENT_AMBER),
            ("1735", "Robins", ACCENT_GREEN),
            ("1821", "Cauchy", ACCENT_PURPLE),
        ]
        tl_nodes = VGroup()
        xs = np.linspace(-5.0, 5.0, len(milestones))
        for x, (yr, desc, col) in zip(xs, milestones):
            dot = Dot(np.array([x, -1.35, 0]), radius=0.11, color=col)
            y_txt = Text(yr, font="Lato", font_size=20, color=col).next_to(dot, UP, buff=0.18)
            d_txt = Text(desc, font="Lato", font_size=16, color=TEXT_MUTED).next_to(
                dot, DOWN, buff=0.18
            )
            tl_nodes.add(VGroup(dot, y_txt, d_txt))

        self.play_timed(Write(title), FadeIn(subtitle, shift=UP * 0.2), run_time=2.2)
        self.play_timed(FadeIn(pamphlet, shift=UP * 0.15), run_time=1.5)
        self.play_timed(ShowCreation(tl_line), LaggedStartMap(FadeIn, tl_nodes, lag_ratio=0.18), run_time=2.5)
        self.wait_until(18.0)

        # [00:18] David (18 -> 48s): 3 problemas fundamentales y Newton/Leibniz
        self.set_speaker("David", "00:18")
        self.play_timed(
            FadeOut(title),
            FadeOut(subtitle),
            FadeOut(pamphlet),
            FadeOut(tl_line),
            FadeOut(tl_nodes),
            run_time=0.9,
        )

        ctx_title = Text(
            "Principios del siglo XVIII: el éxito del nuevo cálculo",
            font="Lato",
            font_size=30,
            color=TEXT_WHITE,
        ).move_to(UP * 2.35)
        self.play_timed(FadeIn(ctx_title), run_time=0.9)

        probs = [
            ("1. Tangentes", "Rectas tangentes a curvas", ACCENT_BLUE),
            ("2. Velocidades", "Velocidades instantáneas", ACCENT_AMBER),
            ("3. Cuadraturas", "Áreas bajo curvas", ACCENT_GREEN),
        ]
        prob_cards = VGroup()
        for heading, desc, col in probs:
            card = self.make_card(4.0, 1.85, stroke_color=col)
            h = Text(heading, font="Lato", font_size=24, color=col).move_to(
                card.get_top() + DOWN * 0.45
            )
            d = Text(desc, font="Lato", font_size=19, color=TEXT_WHITE).move_to(
                card.get_center() + DOWN * 0.25
            )
            prob_cards.add(VGroup(card, h, d))
        prob_cards.arrange(RIGHT, buff=0.4).move_to(UP * 0.65)
        self.play_timed(LaggedStartMap(FadeIn, prob_cards, lag_ratio=0.25), run_time=2.5)

        authors_note = Text(
            "Newton (Principia 1687, De quadratura 1704)  ·  Leibniz (diferenciales)",
            font="CMU Serif",
            font_size=22,
            color=TEXT_MUTED,
        ).move_to(DOWN * 1.15)
        self.play_timed(FadeIn(authors_note), run_time=1.2)
        self.wait_until(48.0)

        # [00:48] Álvaro (48 -> 72s): Leibniz dx vs Newton fluentes/fluxiones
        self.set_speaker("Álvaro", "00:48")
        self.play_timed(FadeOut(prob_cards), FadeOut(authors_note), FadeOut(ctx_title), run_time=0.8)

        leibniz_box = self.make_card(5.6, 3.3, stroke_color=ACCENT_PURPLE).move_to(LEFT * 3.15 + UP * 0.2)
        newton_box = self.make_card(5.6, 3.3, stroke_color=ACCENT_BLUE).move_to(RIGHT * 3.15 + UP * 0.2)

        l_title = Text("Escuela de Leibniz", font="Lato", font_size=26, color=ACCENT_PURPLE).move_to(
            leibniz_box.get_top() + DOWN * 0.45
        )
        l_math = Tex(r"dx, \; dy \quad (\text{infinitesimales})", font_size=30).move_to(
            leibniz_box.get_center() + UP * 0.15
        )
        l_desc = Text(
            "Cantidades infinitamente pequeñas",
            font="Lato",
            font_size=19,
            color=TEXT_MUTED,
        ).move_to(leibniz_box.get_bottom() + UP * 0.65)

        n_title = Text("Isaac Newton", font="Lato", font_size=26, color=ACCENT_BLUE).move_to(
            newton_box.get_top() + DOWN * 0.45
        )
        n_math = Tex(r"{\dot x}, \, {\dot y} \quad (\text{fluxiones})", font_size=30).move_to(
            newton_box.get_center() + UP * 0.15
        )
        n_desc = Text(
            "Cantidades fluentes y razones últimas",
            font="Lato",
            font_size=19,
            color=TEXT_MUTED,
        ).move_to(newton_box.get_bottom() + UP * 0.65)

        self.play_timed(
            FadeIn(leibniz_box),
            FadeIn(newton_box),
            Write(l_title),
            Write(n_title),
            run_time=1.5,
        )
        self.play_timed(Write(l_math), FadeIn(l_desc), Write(n_math), FadeIn(n_desc), run_time=2.2)
        self.wait_until(72.0)

        # [01:12] Héctor (72 -> 92s): Mapa conceptual de protagonistas y doble filo
        self.set_speaker("Héctor", "01:12")
        self.play_timed(
            FadeOut(leibniz_box),
            FadeOut(newton_box),
            FadeOut(l_title),
            FadeOut(l_math),
            FadeOut(l_desc),
            FadeOut(n_title),
            FadeOut(n_math),
            FadeOut(n_desc),
            run_time=0.8,
        )

        # Concept map of 4 protagonists
        def make_person(name, role, col, pos):
            c = self.make_card(3.4, 1.35, stroke_color=col).move_to(pos)
            t1 = Text(name, font="Lato", font_size=22, color=col).move_to(c.get_center() + UP * 0.22)
            t2 = Text(role, font="Lato", font_size=17, color=TEXT_MUTED).move_to(
                c.get_center() + DOWN * 0.24
            )
            return VGroup(c, t1, t2)

        p_newton = make_person("Isaac Newton", "Fluxiones (1704)", ACCENT_BLUE, LEFT * 3.6 + UP * 1.45)
        p_berkeley = make_person("George Berkeley", "The Analyst (1734)", ACCENT_AMBER, RIGHT * 3.6 + UP * 1.45)
        p_jurin = make_person("James Jurin", "Defensa (1734)", ACCENT_PURPLE, LEFT * 3.6 + DOWN * 1.45)
        p_robins = make_person("Benjamin Robins", "Razón última (1735)", ACCENT_GREEN, RIGHT * 3.6 + DOWN * 1.45)

        a1 = Arrow(p_berkeley.get_left(), p_newton.get_right(), color=ACCENT_RED, buff=0.18)
        a1_lbl = Text("¿Crítica teológica o matemática?", font="Lato", font_size=18, color=ACCENT_RED).next_to(
            a1, UP, buff=0.12
        )

        self.play_timed(FadeIn(p_newton), FadeIn(p_berkeley), run_time=1.5)
        self.play_timed(GrowArrow(a1), FadeIn(a1_lbl), run_time=1.4)
        self.wait_until(92.0)

        # [01:32] David (92 -> 115s): Ambas cosas + Jurin & Robins
        self.set_speaker("David", "01:32")
        ans_badge = self.make_card(6.6, 1.15, stroke_color=ACCENT_AMBER).move_to(ORIGIN)
        ans_txt = Text(
            "Ambas: motivación apologética + crítica lógica impecable",
            font="Lato",
            font_size=20,
            color=TEXT_WHITE,
        ).move_to(ans_badge.get_center())

        a2 = Arrow(p_jurin.get_top(), p_berkeley.get_bottom() + LEFT * 1.2, color=ACCENT_PURPLE, buff=0.15)
        a3 = Arrow(p_robins.get_top(), p_berkeley.get_bottom() + RIGHT * 0.4, color=ACCENT_GREEN, buff=0.15)

        self.play_timed(FadeIn(ans_badge), Write(ans_txt), run_time=1.6)
        self.play_timed(FadeIn(p_jurin), FadeIn(p_robins), GrowArrow(a2), GrowArrow(a3), run_time=2.0)
        self.wait_until(115.0)


# =============================================================================
# ESCENA 2: Fuente primaria Newton 1704 (01:55 – 03:18 -> 83s)
# =============================================================================
class Scene02_Newton1704(BerkeleyBaseScene):
    section_label = "Parte 2/5 · Fuente primaria: Newton (1704)"
    progress_fraction = 0.24
    initial_speaker = "Álvaro"
    initial_ts = "01:55"

    def construct(self):
        # [01:55] Álvaro (0 -> 26s): Texto original Newton 1704, pp. 165-167
        src_hdr = Text(
            "Isaac Newton — Introductio ad Quadraturam Curvarum (1704, pp. 165–167)",
            font="Lato",
            font_size=22,
            color=ACCENT_BLUE,
        ).move_to(UP * 2.55)
        src_sub = Text(
            "Traducción inglesa de John Harris (Lexicon Technicum, vol. II, 1710)",
            font="Lato",
            font_size=17,
            color=TEXT_MUTED,
        ).next_to(src_hdr, DOWN, buff=0.1)

        quote_card = self.make_card(11.6, 2.35, stroke_color=ACCENT_BLUE).move_to(UP * 0.85)
        q1 = Text(
            '"Let the Quantity x flow uniformly, and let the Fluxion of x^n be to be found."',
            font="CMU Serif",
            font_size=23,
            color=TEXT_WHITE,
        ).move_to(quote_card.get_center() + UP * 0.52)
        q1_es = Text(
            "«Fluya uniformemente la cantidad x, y búsquese la fluxión de x^n.»",
            font="Lato",
            font_size=19,
            color=TEXT_MUTED,
        ).next_to(q1, DOWN, buff=0.22)

        self.play_timed(FadeIn(src_hdr), FadeIn(src_sub), FadeIn(quote_card), run_time=1.4)
        self.play_timed(Write(q1), FadeIn(q1_es), run_time=2.2)
        hl1 = SurroundingRectangle(q1, color=ACCENT_AMBER, buff=0.08, stroke_width=2)
        self.play_timed(ShowCreation(hl1), run_time=0.8)
        self.wait_until(26.0)

        # [02:21] David (26 -> 54s): Incremento o, x -> x+o, x^n -> (x+o)^n y segunda cita
        self.set_speaker("David", "02:21")
        self.play_timed(FadeOut(hl1), run_time=0.4)

        f_left = Tex(r"x \;\longrightarrow\; x + o", font_size=36, color=ACCENT_BLUE).move_to(
            LEFT * 3.0 + DOWN * 1.05
        )
        f_right = Tex(r"x^n \;\longrightarrow\; (x + o)^n", font_size=36, color=ACCENT_AMBER).move_to(
            RIGHT * 3.0 + DOWN * 1.05
        )
        self.play_timed(Write(f_left), Write(f_right), run_time=1.8)

        q2 = Text(
            '"Now let those Augments vanish and their ultimate Ratio will be the Ratio of 1 to nx^{n-1}."',
            font="CMU Serif",
            font_size=21,
            color=ACCENT_AMBER,
        ).move_to(quote_card.get_center() + DOWN * 0.45)
        self.play_timed(
            q1.animate.shift(UP * 0.12),
            FadeOut(q1_es),
            Write(q2),
            run_time=2.0,
        )
        hl2 = SurroundingRectangle(q2, color=ACCENT_AMBER, buff=0.08, stroke_width=2)
        f_ratio = Tex(
            r"\text{Razón última: } 1 \text{ a } n x^{n-1}",
            font_size=32,
            color=ACCENT_GREEN,
        ).move_to(DOWN * 2.15)
        self.play_timed(ShowCreation(hl2), Write(f_ratio), run_time=1.6)
        self.wait_until(54.0)

        # [02:49] Héctor (54 -> 83s): Evitar anacronismos: qué dice vs qué atribuimos
        self.set_speaker("Héctor", "02:49")
        self.play_timed(
            FadeOut(quote_card),
            FadeOut(q1),
            FadeOut(q2),
            FadeOut(hl2),
            FadeOut(f_left),
            FadeOut(f_right),
            FadeOut(f_ratio),
            run_time=0.8,
        )

        c_left = self.make_card(5.8, 3.6, stroke_color=ACCENT_BLUE).move_to(LEFT * 3.15 + DOWN * 0.3)
        c_right = self.make_card(5.8, 3.6, stroke_color=ACCENT_RED).move_to(RIGHT * 3.15 + DOWN * 0.3)

        lt = Text("Lo que dice Newton (1704)", font="Lato", font_size=23, color=ACCENT_BLUE).move_to(
            c_left.get_top() + DOWN * 0.45
        )
        l_bullets = VGroup(
            Text("• Magnitudes geométricas fluentes", font="Lato", font_size=19, color=TEXT_WHITE),
            Text("• Proporción entre velocidades", font="Lato", font_size=19, color=TEXT_WHITE),
            Text("• Evita figuras infinitamente pequeñas", font="Lato", font_size=19, color=TEXT_WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(c_left.get_center() + DOWN * 0.25)

        rt = Text("Lo que NO dice (anacronismo)", font="Lato", font_size=23, color=ACCENT_RED).move_to(
            c_right.get_top() + DOWN * 0.45
        )
        r_bullets = VGroup(
            Text("• Límite funcional moderno ε-δ", font="Lato", font_size=19, color=TEXT_MUTED),
            Text("• Derivada como función f'(x)", font="Lato", font_size=19, color=TEXT_MUTED),
            Text("• Aritmética formal de ℝ", font="Lato", font_size=19, color=TEXT_MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(c_right.get_center() + DOWN * 0.25)

        self.play_timed(
            FadeIn(c_left),
            FadeIn(c_right),
            Write(lt),
            Write(rt),
            run_time=1.4,
        )
        self.play_timed(
            LaggedStartMap(FadeIn, l_bullets, lag_ratio=0.25),
            LaggedStartMap(FadeIn, r_bullets, lag_ratio=0.25),
            run_time=2.4,
        )
        self.wait_until(83.0)


# =============================================================================
# ESCENA 3: Fuente primaria Berkeley 1734 (03:18 – 04:25 -> 67s)
# =============================================================================
class Scene03_Berkeley1734(BerkeleyBaseScene):
    section_label = "Parte 2/5 · Fuente primaria: Berkeley (1734)"
    progress_fraction = 0.34
    initial_speaker = "Álvaro"
    initial_ts = "03:18"

    def construct(self):
        # [03:18] Álvaro (0 -> 36s): Secciones XIII-XIV
        hdr = Text(
            "George Berkeley — The Analyst (1734)",
            font="Lato",
            font_size=26,
            color=ACCENT_AMBER,
        ).move_to(UP * 2.55)
        self.play_timed(FadeIn(hdr), run_time=0.8)

        sec14_tag = Text("Secciones XIII–XIV", font="Lato", font_size=20, color=ACCENT_BLUE).move_to(
            LEFT * 4.5 + UP * 1.85
        )
        card14 = self.make_card(11.8, 2.75, stroke_color=ACCENT_AMBER).move_to(UP * 0.2)
        q14_lines = VGroup(
            Text(
                '"Hitherto I have supposed that x flows, that x hath a real Increment,',
                font="CMU Serif",
                font_size=22,
                color=TEXT_WHITE,
            ),
            Text(
                'that o is something... I now beg leave to make a new Supposition',
                font="CMU Serif",
                font_size=22,
                color=TEXT_WHITE,
            ),
            Text(
                'contrary to the first, i. e. I will suppose that there is no Increment of x,',
                font="CMU Serif",
                font_size=22,
                color=ACCENT_RED,
            ),
            Text(
                'or that o is nothing... I do nevertheless beg leave to retain nx^{n-1}."',
                font="CMU Serif",
                font_size=22,
                color=ACCENT_AMBER,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(card14.get_center())

        self.play_timed(FadeIn(sec14_tag), FadeIn(card14), run_time=1.0)
        self.play_timed(LaggedStartMap(Write, q14_lines, lag_ratio=0.35), run_time=4.0)

        badge_contra = Tex(
            r"o \neq 0 \quad \text{vs.} \quad o = 0",
            font_size=34,
            color=ACCENT_RED,
        ).move_to(DOWN * 1.85)
        self.play_timed(Write(badge_contra), run_time=1.2)
        self.wait_until(36.0)

        # [03:54] Héctor (36 -> 50s): Sección XV
        self.set_speaker("Héctor", "03:54")
        self.play_timed(FadeOut(card14), FadeOut(q14_lines), FadeOut(sec14_tag), FadeOut(badge_contra), run_time=0.7)

        sec15_tag = Text("Sección XV · Principio lógico", font="Lato", font_size=20, color=ACCENT_BLUE).move_to(
            LEFT * 4.0 + UP * 1.55
        )
        card15 = self.make_card(11.4, 2.0, stroke_color=ACCENT_BLUE).move_to(UP * 0.25)
        q15 = VGroup(
            Text(
                '"Nothing is plainer than that no just Conclusion can be directly',
                font="CMU Serif",
                font_size=24,
                color=TEXT_WHITE,
            ),
            Text(
                'drawn from two inconsistent Suppositions."',
                font="CMU Serif",
                font_size=24,
                color=ACCENT_AMBER,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(card15.get_center())
        self.play_timed(FadeIn(sec15_tag), FadeIn(card15), Write(q15), run_time=2.2)
        self.wait_until(50.0)

        # [04:08] David (50 -> 67s): Sección XXXV
        self.set_speaker("David", "04:08")
        sec35_tag = Text("Sección XXXV", font="Lato", font_size=20, color=ACCENT_RED).move_to(
            LEFT * 4.7 + DOWN * 1.1
        )
        card35 = self.make_card(11.4, 1.85, stroke_color=ACCENT_RED).move_to(DOWN * 2.15)
        q35 = VGroup(
            Text(
                '"They are neither finite Quantities nor Quantities infinitely small, nor yet nothing.',
                font="CMU Serif",
                font_size=20,
                color=TEXT_WHITE,
            ),
            Text(
                'May we not call them the Ghosts of departed Quantities?"',
                font="CMU Serif",
                font_size=23,
                color=ACCENT_RED,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(card35.get_center())
        self.play_timed(FadeIn(sec35_tag), FadeIn(card35), Write(q35), run_time=2.4)
        self.wait_until(67.0)


# =============================================================================
# ESCENA 4: Reconstrucción matemática de Newton y objeción (04:25 – 05:55 -> 90s)
# =============================================================================
class Scene04_ReconstruccionNewton(BerkeleyBaseScene):
    section_label = "Parte 3/5 · Reconstrucción matemática (Newton)"
    progress_fraction = 0.46
    initial_speaker = "David"
    initial_ts = "04:25"

    def construct(self):
        # Split screen: Left = Axes with y = x^2 and secant -> tangent; Right = algebraic steps
        axes = Axes(
            x_range=[0, 3.0, 1],
            y_range=[0, 9.0, 3],
            width=5.0,
            height=4.8,
            axis_config={"include_tip": True, "color": TEXT_MUTED},
        ).move_to(LEFT * 3.8 + DOWN * 0.35)
        curve = axes.get_graph(lambda t: t ** 2, x_range=[0, 2.85], color=ACCENT_BLUE)
        curve_lbl = Tex(r"y = x^n", font_size=26, color=ACCENT_BLUE).next_to(
            axes.c2p(2.5, 6.25), LEFT, buff=0.2
        )

        x0 = 1.2
        o_tracker = ValueTracker(1.1)

        p1 = Dot(axes.c2p(x0, x0 ** 2), color=ACCENT_AMBER, radius=0.08)
        p2 = always_redraw(
            lambda: Dot(
                axes.c2p(x0 + o_tracker.get_value(), (x0 + o_tracker.get_value()) ** 2),
                color=ACCENT_GREEN,
                radius=0.08,
            )
        )
        secant = always_redraw(
            lambda: Line(
                axes.c2p(
                    0.3,
                    x0 ** 2
                    + ((x0 + o_tracker.get_value()) ** 2 - x0 ** 2)
                    / max(o_tracker.get_value(), 0.02)
                    * (0.3 - x0),
                ),
                axes.c2p(
                    2.65,
                    x0 ** 2
                    + ((x0 + o_tracker.get_value()) ** 2 - x0 ** 2)
                    / max(o_tracker.get_value(), 0.02)
                    * (2.65 - x0),
                ),
                color=ACCENT_AMBER,
                stroke_width=2.5,
            )
        )

        # [04:25] David (0 -> 17s): x -> x + o
        self.play_timed(ShowCreation(axes), ShowCreation(curve), Write(curve_lbl), run_time=1.8)
        self.play_timed(FadeIn(p1), FadeIn(p2), ShowCreation(secant), run_time=1.4)

        step1 = VGroup(
            Text("1. Fluente e incremento:", font="Lato", font_size=21, color=ACCENT_BLUE),
            Tex(r"x \to x + o, \quad x^n \to (x+o)^n", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(RIGHT * 2.8 + UP * 2.15)
        self.play_timed(FadeIn(step1), run_time=1.2)
        self.wait_until(17.0)

        # [04:42] Héctor (17 -> 44s): Expansión binomial y brecha de convergencia
        self.set_speaker("Héctor", "04:42")
        step2 = VGroup(
            Text("2. Teorema del binomio:", font="Lato", font_size=21, color=ACCENT_AMBER),
            Tex(
                r"(x+o)^n = x^n + n o x^{n-1} + \frac{n(n-1)}{2}o^2 x^{n-2} + \cdots",
                font_size=25,
            ),
            Text(
                "Brecha: asume convergencia sin acotar el resto",
                font="Lato",
                font_size=17,
                color=ACCENT_RED,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(step1, DOWN, aligned_edge=LEFT, buff=0.35)
        self.play_timed(FadeIn(step2), run_time=2.0)
        self.wait_until(44.0)

        # [05:09] Álvaro (44 -> 73s): Resta y división por o (o != 0)
        self.set_speaker("Álvaro", "05:09")
        step3 = VGroup(
            Text("3. Dividir por o  (exige o ≠ 0):", font="Lato", font_size=21, color=ACCENT_GREEN),
            Tex(
                r"1 \text{ a } n x^{n-1} + \frac{n(n-1)}{2} o x^{n-2} + \cdots",
                font_size=27,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(step2, DOWN, aligned_edge=LEFT, buff=0.35)
        self.play_timed(FadeIn(step3), o_tracker.animate.set_value(0.35), run_time=2.5)
        self.wait_until(73.0)

        # [05:38] David (73 -> 90s): o = 0 y contradicción
        self.set_speaker("David", "05:38")
        step4 = VGroup(
            Text("4. Hacer o = 0 (desvanecerse):", font="Lato", font_size=21, color=ACCENT_RED),
            Tex(
                r"1 \text{ a } n x^{n-1} \quad (\text{contradicción: } o \neq 0 \text{ y } o = 0)",
                font_size=23,
                color=ACCENT_RED,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(step3, DOWN, aligned_edge=LEFT, buff=0.35)
        self.play_timed(FadeIn(step4), o_tracker.animate.set_value(0.03), run_time=2.2)
        self.wait_until(90.0)


# =============================================================================
# ESCENA 5: Jurin (1734) vs Robins (1735) (05:55 – 07:15 -> 80s)
# =============================================================================
class Scene05_JurinVsRobins(BerkeleyBaseScene):
    section_label = "Parte 3/5 · Jurin (1734) frente a Robins (1735)"
    progress_fraction = 0.56
    initial_speaker = "Álvaro"
    initial_ts = "05:55"

    def construct(self):
        # Two columns
        col_l = self.make_card(6.0, 5.2, stroke_color=ACCENT_PURPLE).move_to(LEFT * 3.25 + DOWN * 0.25)
        col_r = self.make_card(6.0, 5.2, stroke_color=ACCENT_GREEN).move_to(RIGHT * 3.25 + DOWN * 0.25)

        jl_title = Text("James Jurin (1734)", font="Lato", font_size=26, color=ACCENT_PURPLE).move_to(
            col_l.get_top() + DOWN * 0.45
        )
        jl_sub = Text(
            "Geometry No Friend to Infidelity (pp. 51–55)",
            font="CMU Serif",
            font_size=17,
            color=TEXT_MUTED,
        ).next_to(jl_title, DOWN, buff=0.12)

        rr_title = Text("Benjamin Robins (1735)", font="Lato", font_size=26, color=ACCENT_GREEN).move_to(
            col_r.get_top() + DOWN * 0.45
        )
        rr_sub = Text(
            "Discourse on Fluxions (§§ 124–125)",
            font="CMU Serif",
            font_size=17,
            color=TEXT_MUTED,
        ).next_to(rr_title, DOWN, buff=0.12)

        # [05:55] Álvaro (0 -> 26s): Jurin - alcanza su límite en t_0
        self.play_timed(FadeIn(col_l), Write(jl_title), FadeIn(jl_sub), run_time=1.4)

        j_line = Line(LEFT * 5.3, LEFT * 1.2, color=TEXT_MUTED).move_to(LEFT * 3.25 + DOWN * 0.2)
        j_target = Dot(LEFT * 1.5 + DOWN * 0.2, color=ACCENT_AMBER, radius=0.1)
        j_t0 = Tex("t_0", font_size=24, color=ACCENT_AMBER).next_to(j_target, DOWN, buff=0.18)
        j_mover = Dot(LEFT * 5.0 + DOWN * 0.2, color=ACCENT_PURPLE, radius=0.1)
        j_txt = Text(
            "La variable SÍ alcanza su límite en t₀",
            font="Lato",
            font_size=19,
            color=TEXT_WHITE,
        ).move_to(LEFT * 3.25 + UP * 0.75)

        self.play_timed(ShowCreation(j_line), FadeIn(j_target), FadeIn(j_t0), FadeIn(j_mover), Write(j_txt), run_time=1.5)
        self.play_timed(j_mover.animate.move_to(j_target.get_center()), run_time=2.0)
        self.wait_until(26.0)

        # [06:21] David (26 -> 45s): Crítica a Jurin
        self.set_speaker("David", "06:21")
        j_crit = Text(
            "✗ No responde a Berkeley:\nsi o = 0, ya no hay cociente (0/0).",
            font="Lato",
            font_size=19,
            color=ACCENT_RED,
        ).move_to(LEFT * 3.25 + DOWN * 1.75)
        self.play_timed(FadeIn(j_crit), run_time=1.2)
        self.wait_until(45.0)

        # [06:40] Héctor (45 -> 68s): Robins - banda estrecha sin alcanzar jamás L
        self.set_speaker("Héctor", "06:40")
        self.play_timed(FadeIn(col_r), Write(rr_title), FadeIn(rr_sub), run_time=1.4)

        r_ax_x = Line(RIGHT * 1.0, RIGHT * 5.4, color=TEXT_MUTED).move_to(RIGHT * 3.25 + DOWN * 0.9)
        r_L_line = DashedLine(RIGHT * 1.0, RIGHT * 5.4, color=ACCENT_GREEN).move_to(RIGHT * 3.25 + UP * 0.35)
        r_L_lbl = Tex("L", font_size=26, color=ACCENT_GREEN).next_to(r_L_line, LEFT, buff=0.15)
        r_band = Rectangle(
            width=4.4,
            height=0.5,
            fill_color=ACCENT_GREEN,
            fill_opacity=0.18,
            stroke_width=0,
        ).move_to(r_L_line.get_center())

        pts = [
            np.array([1.2 + 0.42 * k, 0.35 - 1.15 * np.exp(-0.55 * k), 0])
            for k in range(10)
        ]
        r_dots = VGroup(*[Dot(p, radius=0.06, color=ACCENT_AMBER) for p in pts])
        r_txt = Text(
            "Se aproxima a L sin alcanzarlo jamás",
            font="Lato",
            font_size=19,
            color=TEXT_WHITE,
        ).move_to(RIGHT * 3.25 + UP * 0.95)

        self.play_timed(
            ShowCreation(r_ax_x),
            ShowCreation(r_L_line),
            Write(r_L_lbl),
            FadeIn(r_band),
            Write(r_txt),
            run_time=1.6,
        )
        self.play_timed(LaggedStartMap(FadeIn, r_dots, lag_ratio=0.15), run_time=2.0)
        self.wait_until(68.0)

        # [07:03] Álvaro (68 -> 80s): Conclusión Robins
        self.set_speaker("Álvaro", "07:03")
        r_ok = Text(
            "✓ Esquiva la contradicción de Berkeley\n(falta aún aritmética formal de ℝ).",
            font="Lato",
            font_size=19,
            color=ACCENT_GREEN,
        ).move_to(RIGHT * 3.25 + DOWN * 1.75)
        self.play_timed(FadeIn(r_ok), run_time=1.2)
        self.wait_until(80.0)


# =============================================================================
# ESCENA 6: Traducción moderna ε-δ (07:15 – 08:41 -> 86s)
# =============================================================================
class Scene06_EpsilonDelta(BerkeleyBaseScene):
    section_label = "Parte 3/5 · Traducción moderna ε-δ"
    progress_fraction = 0.66
    initial_speaker = "Héctor"
    initial_ts = "07:15"

    def construct(self):
        # Left: graph of f(o) = ((x+o)^2 - x^2)/o = 2x + o around x=1 (L=2)
        axes = Axes(
            x_range=[-1.5, 1.5, 0.5],
            y_range=[0, 4.0, 1.0],
            width=5.4,
            height=4.8,
            axis_config={"include_tip": True, "color": TEXT_MUTED},
        ).move_to(LEFT * 3.6 + DOWN * 0.35)
        # f(o) = 2 + o
        line_left = axes.get_graph(lambda o: 2.0 + o, x_range=[-1.4, -0.06], color=ACCENT_BLUE)
        line_right = axes.get_graph(lambda o: 2.0 + o, x_range=[0.06, 1.4], color=ACCENT_BLUE)
        hole = Circle(radius=0.08, color=ACCENT_AMBER, fill_color="#1a1a2e", fill_opacity=1.0).move_to(
            axes.c2p(0, 2.0)
        )

        eps_tracker = ValueTracker(0.75)
        eps_band = always_redraw(
            lambda: Rectangle(
                width=5.2,
                height=abs(axes.c2p(0, 2.0 + eps_tracker.get_value())[1] - axes.c2p(0, 2.0 - eps_tracker.get_value())[1]),
                fill_color=ACCENT_GREEN,
                fill_opacity=0.18,
                stroke_color=ACCENT_GREEN,
                stroke_width=1.2,
            ).move_to(axes.c2p(0, 2.0))
        )
        delta_band = always_redraw(
            lambda: Rectangle(
                width=abs(axes.c2p(eps_tracker.get_value(), 0)[0] - axes.c2p(-eps_tracker.get_value(), 0)[0]),
                height=4.4,
                fill_color=ACCENT_AMBER,
                fill_opacity=0.15,
                stroke_color=ACCENT_AMBER,
                stroke_width=1.2,
            ).move_to(axes.c2p(0, 2.0))
        )

        # [07:15] Héctor (0 -> 32s): Definición ε-δ
        self.play_timed(
            ShowCreation(axes),
            ShowCreation(line_left),
            ShowCreation(line_right),
            FadeIn(hole),
            FadeIn(eps_band),
            FadeIn(delta_band),
            run_time=2.0,
        )

        f1 = Tex(
            r"\lim_{o \to 0} \frac{(x+o)^n - x^n}{o} = n x^{n-1}",
            font_size=30,
            color=ACCENT_BLUE,
        ).move_to(RIGHT * 3.1 + UP * 2.15)
        f2 = Tex(
            r"\forall \varepsilon > 0,\; \exists \delta > 0:\; 0 < |o| < \delta \Rightarrow",
            font_size=25,
        ).next_to(f1, DOWN, buff=0.35)
        f3 = Tex(
            r"\left| \frac{(x+o)^n - x^n}{o} - n x^{n-1} \right| < \varepsilon",
            font_size=26,
            color=ACCENT_GREEN,
        ).next_to(f2, DOWN, buff=0.25)

        self.play_timed(Write(f1), run_time=1.4)
        self.play_timed(Write(f2), Write(f3), run_time=2.0)
        self.wait_until(32.0)

        # [07:47] Álvaro (32 -> 61s): 0 < |o| < δ excluye o = 0
        self.set_speaker("Álvaro", "07:47")
        excl = Text(
            "0 < |o| < δ  excluye  o = 0  (¡nunca dividimos por cero!)",
            font="Lato",
            font_size=19,
            color=ACCENT_AMBER,
        ).next_to(f3, DOWN, buff=0.45)
        poly = Tex(
            r"o \neq 0 \Rightarrow \frac{(x+o)^n - x^n}{o} = n x^{n-1} + o \cdot P(x,o)",
            font_size=23,
        ).next_to(excl, DOWN, buff=0.3)
        delta_pick = Tex(
            r"\delta = \min\{1,\; \varepsilon / M\}",
            font_size=26,
            color=ACCENT_GREEN,
        ).next_to(poly, DOWN, buff=0.3)

        self.play_timed(
            FadeIn(excl),
            Write(poly),
            Write(delta_pick),
            eps_tracker.animate.set_value(0.35),
            run_time=2.6,
        )
        self.wait_until(61.0)

        # [08:16] David (61 -> 86s): Qué se gana y qué se pierde
        self.set_speaker("David", "08:16")
        self.play_timed(
            FadeOut(axes),
            FadeOut(line_left),
            FadeOut(line_right),
            FadeOut(hole),
            FadeOut(eps_band),
            FadeOut(delta_band),
            FadeOut(f1),
            FadeOut(f2),
            FadeOut(f3),
            FadeOut(excl),
            FadeOut(poly),
            FadeOut(delta_pick),
            run_time=0.8,
        )

        g_card = self.make_card(5.8, 3.6, stroke_color=ACCENT_GREEN).move_to(LEFT * 3.15 + DOWN * 0.15)
        p_card = self.make_card(5.8, 3.6, stroke_color=ACCENT_AMBER).move_to(RIGHT * 3.15 + DOWN * 0.15)

        gt = Text("Qué se GANA con ε-δ", font="Lato", font_size=24, color=ACCENT_GREEN).move_to(
            g_card.get_top() + DOWN * 0.45
        )
        gb = VGroup(
            Text("• Rigor deductivo absoluto", font="Lato", font_size=19, color=TEXT_WHITE),
            Text("• Sin «fantasmas» ni 0/0", font="Lato", font_size=19, color=TEXT_WHITE),
            Text("• Sin metáforas de tiempo/movimiento", font="Lato", font_size=19, color=TEXT_WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(g_card.get_center() + DOWN * 0.25)

        pt = Text("Qué se PIERDE", font="Lato", font_size=24, color=ACCENT_AMBER).move_to(
            p_card.get_top() + DOWN * 0.45
        )
        pb = VGroup(
            Text("• Intuición cinemática original", font="Lato", font_size=19, color=TEXT_MUTED),
            Text("• Agilidad heurística directa", font="Lato", font_size=19, color=TEXT_MUTED),
            Text("  con incrementos infinitesimales", font="Lato", font_size=19, color=TEXT_MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(p_card.get_center() + DOWN * 0.25)

        self.play_timed(FadeIn(g_card), FadeIn(p_card), Write(gt), Write(pt), run_time=1.4)
        self.play_timed(FadeIn(gb), FadeIn(pb), run_time=1.8)
        self.wait_until(86.0)


# =============================================================================
# ESCENA 7: Análisis no estándar (08:41 – 09:20 -> 39s)
# =============================================================================
class Scene07_AnalisisNoEstandar(BerkeleyBaseScene):
    section_label = "Parte 3/5 · Análisis no estándar (Robinson, 1966)"
    progress_fraction = 0.74
    initial_speaker = "Héctor"
    initial_ts = "08:41"

    def construct(self):
        # [08:41] Héctor (0 -> 27s): Hiperreales *R, zoom en 0, infinitesimal ε != 0, st(.)
        r_line = NumberLine(x_range=[-3, 3, 1], width=7.5).move_to(LEFT * 2.2 + UP * 1.45)
        r_lbl = Tex(r"{}^*\mathbb{R}", font_size=34, color=ACCENT_BLUE).next_to(r_line, LEFT, buff=0.25)
        zero_dot = Dot(r_line.n2p(0), color=ACCENT_AMBER, radius=0.09)

        # Magnifying glass zoom circle
        zoom_circle = Circle(radius=1.35, color=ACCENT_AMBER, stroke_width=2.5, fill_color=BG_CARD, fill_opacity=0.95)
        zoom_circle.move_to(LEFT * 3.2 + DOWN * 1.15)
        zoom_line = Line(LEFT * 4.3 + DOWN * 1.15, LEFT * 2.1 + DOWN * 1.15, color=TEXT_MUTED)
        z_0 = Dot(LEFT * 3.2 + DOWN * 1.15, color=TEXT_WHITE, radius=0.06)
        z_0_lbl = Tex("0", font_size=22).next_to(z_0, DOWN, buff=0.14)
        z_eps = Dot(LEFT * 2.6 + DOWN * 1.15, color=ACCENT_GREEN, radius=0.07)
        z_eps_lbl = Tex(r"\varepsilon \neq 0", font_size=22, color=ACCENT_GREEN).next_to(z_eps, UP, buff=0.14)
        zoom_arrow = DashedLine(zero_dot.get_center(), zoom_circle.get_top(), color=ACCENT_AMBER)

        self.play_timed(ShowCreation(r_line), Write(r_lbl), FadeIn(zero_dot), run_time=1.4)
        self.play_timed(
            ShowCreation(zoom_arrow),
            FadeIn(zoom_circle),
            ShowCreation(zoom_line),
            FadeIn(z_0),
            Write(z_0_lbl),
            FadeIn(z_eps),
            Write(z_eps_lbl),
            run_time=2.0,
        )

        alg1 = Tex(
            r"\frac{(x+\varepsilon)^n - x^n}{\varepsilon} = n x^{n-1} + \varepsilon(\dots)",
            font_size=28,
        ).move_to(RIGHT * 2.8 + UP * 0.5)
        alg2 = Tex(
            r"\mathrm{st}(n x^{n-1} + \varepsilon(\dots)) = n x^{n-1}",
            font_size=28,
            color=ACCENT_GREEN,
        ).next_to(alg1, DOWN, buff=0.45)

        self.play_timed(Write(alg1), run_time=1.6)
        self.play_timed(Write(alg2), run_time=1.6)
        self.wait_until(27.0)

        # [09:08] David (27 -> 39s): Rehabilita procedimiento algebraico, no literalmente a Newton
        self.set_speaker("David", "09:08")
        note = self.make_card(6.4, 1.45, stroke_color=ACCENT_AMBER).move_to(RIGHT * 2.8 + DOWN * 1.85)
        note_txt = Text(
            "Rehabilita el procedimiento algebraico,\npero no literalmente a Newton (lógica 1.er orden).",
            font="Lato",
            font_size=18,
            color=TEXT_WHITE,
        ).move_to(note.get_center())
        self.play_timed(FadeIn(note), Write(note_txt), run_time=1.4)
        self.wait_until(39.0)


# =============================================================================
# ESCENA 8: Qué vino después (09:20 – 11:25 -> 125s)
# =============================================================================
class Scene08_QueVinoDespues(BerkeleyBaseScene):
    section_label = "Parte 4/5 · Qué vino después (1742–1872)"
    progress_fraction = 0.85
    initial_speaker = "Álvaro"
    initial_ts = "09:20"

    def construct(self):
        # Horizontal timeline at y = 1.65
        tl = Line(LEFT * 5.8, RIGHT * 5.8, color=BORDER_SUBTLE, stroke_width=3).move_to(UP * 1.65)
        stops = [
            ("1734", "Berkeley", ACCENT_AMBER),
            ("1742", "Maclaurin", ACCENT_BLUE),
            ("s. XVIII", "Euler / Lagrange", ACCENT_PURPLE),
            ("1821", "Cauchy", ACCENT_GREEN),
            ("1860s–72", "Weierstrass / ℝ", ACCENT_BLUE),
        ]
        xs = np.linspace(-5.2, 5.2, len(stops))
        nodes = VGroup()
        for x, (yr, lbl, col) in zip(xs, stops):
            d = Dot(np.array([x, 1.65, 0]), radius=0.11, color=col)
            y_t = Text(yr, font="Lato", font_size=18, color=col).next_to(d, UP, buff=0.15)
            l_t = Text(lbl, font="Lato", font_size=16, color=TEXT_WHITE).next_to(d, DOWN, buff=0.15)
            nodes.add(VGroup(d, y_t, l_t))

        # [09:20] Álvaro (0 -> 29s): Maclaurin 1742
        self.play_timed(ShowCreation(tl), FadeIn(nodes[0]), FadeIn(nodes[1]), run_time=1.6)
        card = self.make_card(11.4, 3.1, stroke_color=ACCENT_BLUE).move_to(DOWN * 1.05)
        c_title = Text(
            "Colin Maclaurin — Treatise of Fluxions (1742, Libro I, Caps. I–II)",
            font="Lato",
            font_size=23,
            color=ACCENT_BLUE,
        ).move_to(card.get_top() + DOWN * 0.5)
        c_body = Text(
            "Defensa rigurosa mediante el método griego de exhausción\n(doble reducción al absurdo), pero geométricamente muy pesado.",
            font="Lato",
            font_size=20,
            color=TEXT_WHITE,
        ).move_to(card.get_center() + DOWN * 0.25)
        self.play_timed(FadeIn(card), Write(c_title), FadeIn(c_body), run_time=2.0)
        self.wait_until(29.0)

        # [09:49] Héctor (29 -> 45s): Grabiner 1983 - ¿Por qué tardó casi un siglo?
        self.set_speaker("Héctor", "09:49")
        g_title = Text(
            'Judith V. Grabiner (1983) — "Who gave you the epsilon?"',
            font="Lato",
            font_size=23,
            color=ACCENT_AMBER,
        ).move_to(card.get_top() + DOWN * 0.5)
        g_body = Text(
            "¿Por qué tardó casi un siglo la respuesta que hoy aceptamos?",
            font="Lato",
            font_size=21,
            color=TEXT_WHITE,
        ).move_to(card.get_center() + DOWN * 0.2)
        self.play_timed(Transform(c_title, g_title), Transform(c_body, g_body), run_time=1.4)
        self.wait_until(45.0)

        # [10:05] David (45 -> 70s): Éxito simbólico + álgebra de desigualdades
        self.set_speaker("David", "10:05")
        self.play_timed(FadeIn(nodes[2]), run_time=0.8)
        d_body = Text(
            "1. Éxito del cálculo simbólico en el continente (Euler, Lagrange, Laplace).\n"
            "2. Cambio de mentalidad: de la igualdad exacta al álgebra de desigualdades.",
            font="Lato",
            font_size=20,
            color=TEXT_WHITE,
        ).move_to(card.get_center() + DOWN * 0.2)
        self.play_timed(Transform(c_body, d_body), run_time=1.6)
        self.wait_until(70.0)

        # [10:30] Álvaro (70 -> 91s): Cauchy 1821
        self.set_speaker("Álvaro", "10:30")
        self.play_timed(FadeIn(nodes[3]), run_time=0.8)
        ca_title = Text(
            "Augustin-Louis Cauchy — Cours d'Analyse (1821)",
            font="Lato",
            font_size=23,
            color=ACCENT_GREEN,
        ).move_to(card.get_top() + DOWN * 0.5)
        ca_body = Text(
            "Define el límite mediante desigualdades y lo convierte en la base\n"
            "de la derivada y la integral (aún con lenguaje dinámico).",
            font="Lato",
            font_size=20,
            color=TEXT_WHITE,
        ).move_to(card.get_center() + DOWN * 0.2)
        self.play_timed(Transform(c_title, ca_title), Transform(c_body, ca_body), run_time=1.6)
        self.wait_until(91.0)

        # [10:51] Héctor (91 -> 111s): Weierstrass (1860s) + Dedekind/Cantor (1872)
        self.set_speaker("Héctor", "10:51")
        self.play_timed(FadeIn(nodes[4]), run_time=0.8)
        w_title = Text(
            "Karl Weierstrass (1860s) · Dedekind y Cantor (1872)",
            font="Lato",
            font_size=23,
            color=ACCENT_BLUE,
        ).move_to(card.get_top() + DOWN * 0.5)
        w_body = Text(
            "Definición estática ε-δ con cuantificadores lógicos puros\n"
            "sobre la construcción rigurosa de los números reales ℝ.",
            font="Lato",
            font_size=20,
            color=TEXT_WHITE,
        ).move_to(card.get_center() + DOWN * 0.2)
        self.play_timed(Transform(c_title, w_title), Transform(c_body, w_body), run_time=1.6)
        self.wait_until(111.0)

        # [11:11] David (111 -> 125s): Catalizador del rigor moderno
        self.set_speaker("David", "11:11")
        end_body = Text(
            "La provocación de Berkeley (1734) se convirtió en el mayor\n"
            "catalizador del rigor en el análisis matemático moderno.",
            font="Lato",
            font_size=21,
            color=ACCENT_AMBER,
        ).move_to(card.get_center() + DOWN * 0.2)
        self.play_timed(Transform(c_body, end_body), run_time=1.4)
        self.wait_until(125.0)


# =============================================================================
# ESCENA 9: Bibliografía — Fuentes primarias (11:25 – 12:09 -> 44s)
# =============================================================================
class Scene09_BibliografiaIntro(BerkeleyBaseScene):
    section_label = "Parte 5/5 · Bibliografía primaria"
    progress_fraction = 0.94
    initial_speaker = "Álvaro"
    initial_ts = "11:25"

    def construct(self):
        # [11:25] Álvaro (0 -> 8s)
        hdr = Text(
            "Fuentes primarias (libro, sección / proposición y página)",
            font="Lato",
            font_size=25,
            color=ACCENT_BLUE,
        ).move_to(UP * 2.45)
        self.play_timed(FadeIn(hdr), run_time=1.2)
        self.wait_until(8.0)

        # [11:33] Héctor (8 -> 28s): Berkeley & Newton
        self.set_speaker("Héctor", "11:33")
        p1 = VGroup(
            Text(
                "• Berkeley, G. (1734). The Analyst; or, a Discourse Addressed to an Infidel Mathematician.",
                font="CMU Serif",
                font_size=19,
                color=ACCENT_AMBER,
            ),
            Text(
                "   London: J. Tonson. Secciones I, XIII–XV, XXXV. (Ed. D. R. Wilkins, TCD).",
                font="Lato",
                font_size=17,
                color=TEXT_MUTED,
            ),
            Text(
                "• Newton, I. (1704). Tractatus de Quadratura Curvarum, Introductio.",
                font="CMU Serif",
                font_size=19,
                color=ACCENT_BLUE,
            ),
            Text(
                "   Apéndice de Opticks, London, pp. 165–167 (trad. J. Harris, 1710).",
                font="Lato",
                font_size=17,
                color=TEXT_MUTED,
            ),
            Text(
                "• Newton, I. (1687 / 1726). Philosophiae Naturalis Principia Mathematica.",
                font="CMU Serif",
                font_size=19,
                color=ACCENT_BLUE,
            ),
            Text(
                "   Libro I, Sección I (Lemas I–XI) y Libro II, Lema II.",
                font="Lato",
                font_size=17,
                color=TEXT_MUTED,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(UP * 0.55)
        self.play_timed(LaggedStartMap(FadeIn, p1, lag_ratio=0.18), run_time=2.5)
        self.wait_until(28.0)

        # [11:53] David (28 -> 44s): Jurin, Robins, Maclaurin
        self.set_speaker("David", "11:53")
        p2 = VGroup(
            Text(
                "• Jurin, J. [Philalethes Cantabrigiensis] (1734). Geometry No Friend to Infidelity.",
                font="CMU Serif",
                font_size=19,
                color=ACCENT_PURPLE,
            ),
            Text(
                "   London: T. Cooper, pp. 51–55.",
                font="Lato",
                font_size=17,
                color=TEXT_MUTED,
            ),
            Text(
                "• Robins, B. (1735). A Discourse Concerning the Nature and Certainty of Sir Isaac Newton's",
                font="CMU Serif",
                font_size=19,
                color=ACCENT_GREEN,
            ),
            Text(
                "   Methods of Fluxions, and of Prime and Ultimate Ratios. London, §§ 124–126.",
                font="Lato",
                font_size=17,
                color=TEXT_MUTED,
            ),
            Text(
                "• Maclaurin, C. (1742). A Treatise of Fluxions (2 vols.). Edinburgh, Libro I, Caps. I–II.",
                font="CMU Serif",
                font_size=19,
                color=TEXT_WHITE,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(p1, DOWN, aligned_edge=LEFT, buff=0.35)
        self.play_timed(LaggedStartMap(FadeIn, p2, lag_ratio=0.18), run_time=2.4)
        self.wait_until(44.0)


# =============================================================================
# ESCENA 10: Bibliografía secundaria y cierre (12:09 – 12:30 -> 21s)
# =============================================================================
class Scene10_BibliografiaCierre(BerkeleyBaseScene):
    section_label = "Parte 5/5 · Bibliografía secundaria y cierre"
    progress_fraction = 1.0
    initial_speaker = "Álvaro"
    initial_ts = "12:09"

    def construct(self):
        # [12:09] Álvaro (0 -> 21s)
        hdr = Text(
            "Bibliografía secundaria y créditos",
            font="Lato",
            font_size=26,
            color=ACCENT_GREEN,
        ).move_to(UP * 2.45)

        sec_card = self.make_card(11.6, 2.35, stroke_color=ACCENT_GREEN).move_to(UP * 0.75)
        sec_refs = VGroup(
            Text(
                '• Grabiner, J. V. (1983). «Who gave you the epsilon? Cauchy and the origins',
                font="CMU Serif",
                font_size=20,
                color=TEXT_WHITE,
            ),
            Text(
                "   of rigorous calculus». The American Mathematical Monthly, 90(3), 185–194.",
                font="Lato",
                font_size=18,
                color=TEXT_MUTED,
            ),
            Text(
                "• Robinson, A. (1966). Non-standard Analysis. Amsterdam: North-Holland, Cap. III.",
                font="CMU Serif",
                font_size=20,
                color=TEXT_WHITE,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(sec_card.get_center())

        thanks = Text(
            "Muchas gracias por vuestra atención",
            font="Lato",
            font_size=32,
            color=ACCENT_AMBER,
        ).move_to(DOWN * 1.25)
        credits = Text(
            "Héctor · David · Álvaro  |  Historia de las Matemáticas (Tema 11)",
            font="Lato",
            font_size=20,
            color=TEXT_MUTED,
        ).next_to(thanks, DOWN, buff=0.28)

        self.play_timed(FadeIn(hdr), FadeIn(sec_card), Write(sec_refs), run_time=2.5)
        self.play_timed(Write(thanks), FadeIn(credits), run_time=1.8)
        self.wait_until(21.0)
