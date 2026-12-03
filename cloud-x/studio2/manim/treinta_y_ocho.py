"""Archivo Nexo · visualización de magnitud con Manim (Cairo, CPU).
38 minutos entre la alerta falsa (08:07 HST) y el aviso correctivo (08:45) del 13-ene-2018 en Hawái.
Fuente de las horas: informe de la FCC (DOC-350119A1, pp. 13-14). Sin fórmulas ni fondo escolar: solo la magnitud.
Render: manim --renderer cairo --resolution 1920,1080 --fps 30 -o nexo_38min.mp4 manim/treinta_y_ocho.py TreintaYOcho
"""
from manim import *

CARBON, CREAM, RED, DIM = "#14171a", "#f1e9d9", "#db6757", "#4a4b48"
SANS, MONO = "Manrope Nexo", "DejaVu Sans Mono"
START_MIN, SPAN = 7, 38                      # 08:07 → 08:45
CENTER = LEFT * 3.3 + UP * 0.35
R = 2.55


def ang(m):                                    # minuto del reloj → ángulo (0 arriba, sentido horario)
    return PI / 2 - m / 60 * TAU


class TreintaYOcho(Scene):
    def construct(self):
        self.camera.background_color = CARBON
        ring = Circle(radius=R, stroke_color=DIM, stroke_width=2).move_to(CENTER)
        ticks = VGroup(*[
            Line(CENTER + (R - (0.28 if i % 5 == 0 else 0.12)) * np.array([np.cos(ang(i)), np.sin(ang(i)), 0]),
                 CENTER + R * np.array([np.cos(ang(i)), np.sin(ang(i)), 0]),
                 stroke_color=CREAM if i % 5 == 0 else DIM, stroke_width=2.4 if i % 5 == 0 else 1.2)
            for i in range(60)])
        hour = Text("08:00", font=MONO, font_size=22, color=DIM).move_to(CENTER + (R + 0.42) * UP)

        t = ValueTracker(0)
        def point(m): return CENTER + R * np.array([np.cos(ang(m)), np.sin(ang(m)), 0])
        arc = always_redraw(lambda: Arc(radius=R, start_angle=ang(START_MIN), angle=-t.get_value() / 60 * TAU,
                                        arc_center=CENTER, stroke_color=RED, stroke_width=11) if t.get_value() > 0.05 else VMobject())
        head = always_redraw(lambda: Dot(point(START_MIN + t.get_value()), radius=0.11, color=CREAM))
        counter = always_redraw(lambda: Text(f"{int(round(t.get_value()))}", font=SANS, font_size=170, color=CREAM)
                                .move_to(RIGHT * 0.9 + UP * 0.75, aligned_edge=LEFT))
        unit = Text("minutos", font=SANS, font_size=54, color=RED).move_to(RIGHT * 0.9 + DOWN * 0.8, aligned_edge=LEFT)
        cap = Text("entre la alerta falsa\ny el aviso correctivo", font="Inter", font_size=34, color=CREAM, line_spacing=0.9).set_opacity(.85)
        cap.move_to(RIGHT * 0.9 + DOWN * 2.0, aligned_edge=LEFT)

        a = VGroup(Dot(point(START_MIN), radius=0.15, color=RED),
                   Text("08:07", font=MONO, font_size=30, color=RED).move_to(point(START_MIN) + (R + 0.62) * np.array([np.cos(ang(START_MIN)), np.sin(ang(START_MIN)), 0]) / R - (point(START_MIN) - CENTER) * 0 ))
        end_dir = np.array([np.cos(ang(45)), np.sin(ang(45)), 0])
        b_dot = Dot(point(45), radius=0.15, color=CREAM)
        b_txt = Text("08:45", font=MONO, font_size=30, color=CREAM).move_to(CENTER + (R - 0.5) * end_dir, aligned_edge=LEFT)
        a[1].move_to(CENTER + (R + 0.62) * np.array([np.cos(ang(START_MIN)), np.sin(ang(START_MIN)), 0]))

        self.play(Create(ring), LaggedStart(*[FadeIn(k) for k in ticks], lag_ratio=0.012), FadeIn(hour), run_time=0.6)   # 0.6
        self.play(FadeIn(a, scale=1.4), run_time=0.45)                                                                   # 1.05
        self.add(arc, head, counter)
        self.play(FadeIn(unit, shift=RIGHT * .2), FadeIn(cap, shift=RIGHT * .2), run_time=0.35)                          # 1.4
        self.play(t.animate.set_value(SPAN), run_time=3.4, rate_func=rate_functions.ease_in_out_sine)                     # 4.8
        self.play(FadeIn(b_dot, scale=1.4), FadeIn(b_txt), Flash(point(45), color=CREAM, flash_radius=0.4, line_length=0.12, num_lines=10, run_time=0.5), run_time=0.5)  # 5.3
        self.wait(1.2)                                                                                                     # 6.5
