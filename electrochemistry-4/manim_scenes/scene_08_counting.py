"""Scene 08 — Counting electrons.

A long copper wire, seen in cutaway: gold electrons stream left to right past
a dashed counting gate, and a counter beside it ticks up — "count the
electrons" (note: "slowed down, schematic").

One electron, enlarged: a gold bead tagged "−e", and the line
e = 1.602 × 10⁻¹⁹ C (``em.E_CHARGE``). Then counting by the mole: "a dozen: 12"
next to "a mole: 6.022 × 10²³" (``em.AVOGADRO``), a tray of electrons with the
label N_A.

Multiply: F = N_A × e ≈ 96 485 C per mole of electrons, boxed — "the Faraday
constant".

Back to the wire, now with a clock: "1 A = 1 coulomb each second" and
"≈ 6.24 × 10¹⁸ electrons each second" (``em.COUNT.per_second``).

An ammeter (needle at 1 A) and a clock face side by side become an "electron
counter": Q = I × t.

A rendered phone on charge: the clock's hand sweeps one full hour while
1 A × 3600 s = 3600 C appears, then ÷ F ≈ 0.037 mol e⁻ (``em.COUNT``); chip
"not much, in chemist's terms".
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import device_plate


class Scene08Counting(Scene):
    def construct(self) -> None:
        play_scene(self)


class ElectronWire(VGroup):
    """A copper wire in cutaway with electrons drifting right past a counting gate."""

    def __init__(self, *, at=ORIGIN, length: float = 11.0, n: int = 26, speed: float = 0.09) -> None:
        super().__init__()
        self.length, self.n, self.speed = length, n, speed
        self.flow = ValueTracker(1.0)
        self.phase = 0.0
        self.passed = 0.0
        body = RoundedRectangle(width=length, height=0.95, corner_radius=0.45, stroke_color="#D5A288",
                                stroke_width=4, fill_color=cfg.COPPER, fill_opacity=0.3)
        self.gate = DashedLine(UP * 0.75, DOWN * 0.75, stroke_color=cfg.WHITE, stroke_width=4, dash_length=0.12)
        rng = np.random.default_rng(cfg.SEED + 81)
        self.offsets = rng.uniform(-0.28, 0.28, n)
        self.dots = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.09, glow=0.8) for _ in range(n)])
        self.add(body, self.gate, self.dots)
        self.move_to(at)
        self.refresh(0.0)
        self.add_updater(lambda m, dt: m.refresh(dt))

    def refresh(self, dt: float) -> None:
        step = self.speed * self.flow.get_value() * dt
        self.phase += step
        self.passed += step * self.n
        c = self[0].get_center()
        L = self.length - 0.7
        for k, d in enumerate(self.dots):
            s = np.mod(k / self.n + self.phase, 1.0)
            d.move_to(c + np.array([(s - 0.5) * L, self.offsets[k], 0]))
            set_alpha(d, float(np.clip(min(s, 1 - s) / 0.05, 0, 1)))


def sci_tex(value: float, decimals: int) -> str:
    m, x = rd.sci(value)
    return rf"{rd.fixed(m, decimals)} \times 10^{{{x}}}"


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Counting electrons")
    C = em.COUNT

    # --- 0. a wire full of moving electrons; count them -------------------------------------------------------------------------
    wire = ElectronWire(at=[0, 0.2, 0])
    scene.play(FadeIn(wire), run_time=0.8)
    counter = Integer(0, font_size=cfg.FONT["section"] * MATH_SCALE, color=cfg.ELECTRON)
    counter.add_updater(lambda m: m.set_value(int(wire.passed)).next_to(wire.gate, UP, buff=0.35))
    ask = txt("count the electrons", cfg.FONT["section"], cfg.GOLD).move_to([0, 2.7, 0])
    slow = note("slowed down, schematic", cfg.MUTED, cfg.FONT["tiny"]).move_to([0, -1.2, 0])
    scene.add(counter)
    scene.wait(1.0)
    scene.play(FadeIn(ask, shift=DOWN * 0.1), FadeIn(slow), run_time=0.7)
    play_in(scene, t, 1, Indicate(wire.gate, color=cfg.GOLD), run_time=1.0)

    # --- 1. one electron: −e, e = 1.602 × 10⁻¹⁹ C -------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    big = bead([0, 1.2, 0], cfg.ELECTRON, 0.75, glow=1.0)
    tag = eq(r"-e", cfg.FONT["title"], cfg.BG).move_to(big)
    scene.play(GrowFromCenter(big), FadeIn(tag), run_time=0.9)
    e_line = eq([r"e", "=", sci_tex(em.E_CHARGE, 3) + r"\ \mathrm{C}"], cfg.FONT["section"], cfg.WHITE).move_to([0, -1.0, 0])
    e_line[0].set_color(cfg.ELECTRON)
    scene.wait(1.6)
    scene.play(FadeIn(e_line, shift=UP * 0.1), run_time=0.8)
    tiny = txt("tiny", cfg.FONT["body"], cfg.MUTED).next_to(e_line, DOWN, buff=0.5)
    play_in(scene, t, 2, FadeIn(tiny), run_time=0.6)

    # --- 2. count by the mole --------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    dozen = VGroup(txt("a dozen", cfg.FONT["body"], cfg.WHITE), eq("12", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.3)
    dozen.move_to([-4.2, 1.6, 0])
    eggs = VGroup(*[Circle(radius=0.17, stroke_color=cfg.WHITE, stroke_width=3, fill_color=cfg.WHITE, fill_opacity=0.2)
                    for _ in range(12)]).arrange_in_grid(2, 6, buff=0.12).next_to(dozen, DOWN, buff=0.4)
    scene.play(FadeIn(dozen), FadeIn(eggs, lag_ratio=0.05), run_time=1.0)
    scene.wait(2.4)
    mole = VGroup(txt("a mole", cfg.FONT["body"], cfg.MOLES),
                  eq([r"N_A", "=", sci_tex(em.AVOGADRO, 3)], cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.3)
    mole[1][0].set_color(cfg.MOLES)
    mole.move_to([2.6, 1.6, 0])
    tray = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.07) for _ in range(12 * 30)]).arrange_in_grid(12, 30, buff=0.05)
    tray.next_to(mole, DOWN, buff=0.45)
    frame = SurroundingRectangle(tray, color=cfg.MOLES, buff=0.15, corner_radius=0.12, stroke_width=4)
    scene.play(FadeIn(mole), run_time=0.8)
    scene.play(FadeIn(tray, lag_ratio=0.002), Create(frame), run_time=2.0)
    fine = note("(each dot stands for very many)", cfg.MUTED, cfg.FONT["tiny"]).next_to(frame, DOWN, buff=0.25)
    play_in(scene, t, 3, FadeIn(fine), run_time=0.6)

    # --- 3. F = N_A × e ≈ 96 485 C/mol -------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    f1 = eq([r"F", "=", r"N_A", r"\times", r"e"], cfg.FONT["title"], cfg.WHITE).move_to([0, 1.8, 0])
    f1[0].set_color(cfg.CHARGE)
    f1[2].set_color(cfg.MOLES)
    f1[4].set_color(cfg.ELECTRON)
    f2 = eq([r"=", sci_tex(em.AVOGADRO, 3), r"\times", sci_tex(em.E_CHARGE, 3) + r"\ \mathrm{C}"],
            cfg.FONT["section"], cfg.WHITE).move_to([0, 0.3, 0])
    res = eq(rf"\approx {rd.thousands(em.FARADAY, tex=True)}\ \mathrm{{C\ per\ mole\ of\ }} e^-", cfg.FONT["section"],
             cfg.WHITE)
    box = boxed(res, cfg.CHARGE).move_to([0, -1.4, 0])
    scene.play(FadeIn(f1), run_time=0.7)
    scene.play(FadeIn(f2, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.0)
    scene.play(FadeIn(box, scale=1.04), run_time=0.8)
    name = txt("the Faraday constant", cfg.FONT["body"], cfg.CHARGE).move_to([0, -2.9, 0])
    scene.wait(1.4)
    play_in(scene, t, 4, FadeIn(name, shift=UP * 0.1), run_time=0.6)

    # --- 4. one ampere: one coulomb each second -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    wire2 = ElectronWire(at=[0, 0.6, 0])
    scene.play(FadeIn(wire2), run_time=0.7)
    amp = eq([r"1\ \mathrm{A}", "=", r"1\ \mathrm{C}\ \text{each second}"], cfg.FONT["section"], cfg.WHITE)
    amp[0].set_color(cfg.CHARGE)
    amp.move_to([0, 2.6, 0])
    scene.play(FadeIn(amp, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(2.0)
    per = eq([r"\approx", sci_tex(C.per_second, 2), r"\ \text{electrons each second}"], cfg.FONT["body"], cfg.ELECTRON)
    per.move_to([0, -1.3, 0])
    play_in(scene, t, 5, FadeIn(per, shift=UP * 0.1), run_time=0.8)

    # --- 5. ammeter + clock = electron counter; Q = I t -----------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    minutes = ValueTracker(0.0)
    meter = Ammeter(lambda: C.phone_current, at=[-3.6, 0.9, 0], top=5.0, radius=1.5)
    clock = ClockFace(lambda: minutes.get_value(), at=[3.6, 0.9, 0], radius=1.5)
    plus = txt("+", cfg.FONT["hero"], cfg.WHITE).move_to([0, 0.9, 0])
    scene.play(FadeIn(meter), FadeIn(clock), FadeIn(plus), run_time=0.8)
    counter_t = chip("an electron counter", cfg.GOLD, cfg.FONT["body"]).move_to([0, -1.3, 0])
    scene.play(FadeIn(counter_t, shift=UP * 0.1), run_time=0.6)
    qit = eq([r"Q", "=", r"I", r"\times", r"t"], cfg.FONT["title"], cfg.WHITE)
    qit[0].set_color(cfg.CHARGE)
    qbox = boxed(qit, cfg.CHARGE).move_to([0, -2.9, 0])
    play_in(scene, t, 6, FadeIn(qbox, scale=1.04), run_time=0.8)

    # --- 6. a phone, one ampere for one hour ---------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(counter_t, qbox, plus)), meter.animate.move_to([-4.95, 1.6, 0]),
               clock.animate.move_to([-1.2, 1.6, 0]), run_time=0.6)
    phone = device_plate("charging-phone", [5.4, 1.40, 0], 2.7, powered=True)
    scene.play(FadeIn(phone), run_time=0.5)
    scene.play(minutes.animate.set_value(C.phone_seconds / em.SECONDS_PER_MINUTE), run_time=3.0, rate_func=linear)
    q_line = eq([rf"{rd.fixed(C.phone_current, 0)}\ \mathrm{{A}} \times {rd.thousands(C.phone_seconds, tex=True)}\ \mathrm{{s}}",
                 "=", rf"{rd.thousands(C.phone_charge, tex=True)}\ \mathrm{{C}}"], cfg.FONT["section"], cfg.WHITE)
    q_line[2].set_color(cfg.CHARGE)
    q_line.move_to([0, -0.85, 0])
    scene.play(FadeIn(q_line, shift=UP * 0.1), run_time=0.7)
    scene.wait(0.6)
    n_line = eq([r"\div F", r"\approx", rf"{rd.fixed(C.phone_moles, 3)}\ \mathrm{{mol}}\ e^-"], cfg.FONT["section"], cfg.WHITE)
    n_line[2].set_color(cfg.MOLES)
    n_line.move_to([0, -2.2, 0])
    scene.play(FadeIn(n_line, shift=UP * 0.1), run_time=0.7)
    small = chip("not much, in chemist's terms", cfg.MOLES, cfg.FONT["small"]).move_to([0, -3.4, 0])
    scene.wait(0.6)
    scene.play(FadeIn(small, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(n_line[2], color=cfg.GOLD, scale_factor=1.05)])
