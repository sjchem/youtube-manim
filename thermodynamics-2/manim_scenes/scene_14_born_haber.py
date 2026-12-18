"""Scene 14 — Salt's extraordinary energy story. Right: a projected 3D block
of the rock-salt lattice (``SaltCrystal``: gold Na⁺, green Cl⁻; each ion's
nearest neighbours carry the opposite charge), turning slowly. The target:
Na(s) + ½Cl₂(g) → NaCl(s), Δ_f H = −411.2 kJ/mol. The crystal flies apart
into gaseous ions while, on the left, the Born–Haber ladder (``BORN_HABER``,
heights ∝ kJ) climbs step by step: purple arrows +108.4 (atomise Na), +121
(split Cl₂), +496 (ionise Na, "a big bill"), then an orange −348.6
(electron gain) — still above the start. A caption names each step. The
ions rush together and the crystal assembles. The lattice arrow "?" runs
from the gaseous ions down to NaCl(s), 411.2 below the start: −788 kJ.
"Born–Haber cycle = Hess's law for an ionic solid; a measurable route
between the same endpoints." Last, two sign chips: lattice formation (ions
→ crystal) −788; lattice dissociation (crystal → ions) +788.
"""

from manim_scenes.lesson_flow import *

B = pm.BORN_HABER
L = B.levels
NAMES = ("atomise Na", "split Cl₂", "ionise Na", "Cl gains an electron")


class Scene14BornHaber(Scene):
    def construct(self) -> None:
        play_scene(self)


def salt(at, zoom: float = 0.62):
    stage = Stage(at=at, zoom=zoom, yaw=0.6, pitch=0.42, distance=18, spin=0.16)
    crystal = SaltCrystal(stage, spread=1.5)
    return stage, crystal


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Salt's extraordinary energy story")

    # --- 0. salt from sodium and chlorine -----------------------------------------------------------------------------------
    stage, crystal = salt([4.3, -0.6, 0], zoom=0.75)
    show(scene, stage, 1.0)
    eqn = chem(r"Na(s) + \tfrac12 Cl_2(g) -> NaCl(s)", cfg.FONT["section"]).move_to([-2.4, 1.4, 0])
    fit_width(eqn, 8.4)
    form = eq(dh_tex(B.formation, 1, "f"), cfg.FONT["title"], cfg.DOWNHILL).move_to([-2.4, -0.2, 0])
    scene.play(FadeIn(eqn, shift=UP * 0.1), run_time=0.8)
    scene.play(FadeIn(form, shift=UP * 0.1), run_time=0.7)
    scene.wait(2.2)
    rebuild = txt("rebuild it from steps", cfg.FONT["body"], cfg.GOLD).move_to([-2.4, -1.7, 0])
    play_in(scene, t, 1, FadeIn(rebuild, shift=UP * 0.1), run_time=0.6)

    # --- 1. the ladder: atomise sodium, split chlorine ---------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(eqn), FadeOut(form), FadeOut(rebuild), stage.zoom_to(0.62), stage.glide([4.6, -1.3, 0]),
               crystal.assemble.to(stage, 0.0, rate_func=smooth), run_time=1.4)
    lv = Levels(y0=3.1 - B.bill * 6.4 / (B.bill - B.formation), scale=6.4 / (B.bill - B.formation))
    xs = [-6.5 + 1.5 * k for k in range(6)]
    start_bar = lv.bar(L[0], xs[0] - 0.4, xs[1] + 0.4, cfg.WHITE)
    start_tag = chem(r"Na(s) + \tfrac12 Cl_2", cfg.FONT["small"]).next_to(start_bar, DOWN, buff=0.12).align_to(start_bar, LEFT)
    scene.play(Create(start_bar), FadeIn(start_tag), run_time=0.6)
    caption = None
    bars, arrows, values = [start_bar], [], VGroup()

    def step(k: int, run: float = 1.0):
        nonlocal caption
        a, b = L[k], L[k + 1]
        v = B.steps[k][1]
        arrow = lv.arrow(a, b, xs[k] + 0.1, step_color(v))
        bar = lv.bar(b, xs[k] - 0.3, xs[k + 1] + 0.5, cfg.MUTED, width=4)
        value = eq(rd.kj_tex(v, 0 if abs(v - round(v)) < 1e-9 else 1, unit=False), cfg.FONT["label"], step_color(v))
        value.next_to(arrow.body, RIGHT, buff=0.12)
        new_cap = txt(NAMES[k], cfg.FONT["section"], step_color(v)).move_to([4.3, 2.8, 0])
        fit_width(new_cap, 5.8)
        anims = [arrow.grow_in(run_time=run), FadeIn(value), Create(bar)]
        if caption is not None:
            scene.play(FadeOut(caption), run_time=0.3)
        scene.play(*anims, FadeIn(new_cap), run_time=run)
        caption = new_cap
        arrows.append(arrow)
        bars.append(bar)
        values.add(value)

    step(0)
    scene.wait(2.0)
    step(1)
    play_in(scene, t, 2, Wait(), run_time=0.3)

    # --- 2. ionise sodium: a big bill -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    step(2, 1.6)
    scene.wait(2.2)
    far = txt("far above the start", cfg.FONT["body"], cfg.WHITE).move_to([4.3, 1.9, 0])
    play_in(scene, t, 3, FadeIn(far, shift=UP * 0.1), run_time=0.6)

    # --- 3. chlorine takes the electrons --------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(far), run_time=0.3)
    step(3, 1.2)
    play_in(scene, t, 4, Wait(), run_time=0.3)

    # --- 4. still uphill; the ions rush together ----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(caption), run_time=0.3)
    still = txt("still uphill", cfg.FONT["section"], cfg.UPHILL).move_to([4.3, 2.8, 0])
    scene.play(FadeIn(still, shift=UP * 0.1), run_time=0.5)
    scene.wait(1.2)
    snap = txt("opposite charges attract", cfg.FONT["body"], cfg.WHITE).move_to([4.3, 1.9, 0])
    scene.play(FadeIn(snap, shift=UP * 0.1), crystal.assemble.to(stage, 1.0, rate_func=rush_into), run_time=2.6)
    play_in(scene, t, 5, Wait(), run_time=0.3)

    # --- 5. the lattice step from the cycle --------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(still), FadeOut(snap), run_time=0.35)
    end_bar = lv.bar(L[5], xs[4] - 0.4, xs[5] + 0.6, cfg.GREEN)
    end_tag = chem("NaCl(s)", cfg.FONT["body"], cfg.GREEN).next_to(end_bar, LEFT, buff=0.25)
    ground = DashedLine([xs[1] + 0.4, lv.y(L[0]), 0], [xs[5] + 0.55, lv.y(L[0]), 0], color=cfg.WHITE, stroke_width=2.5,
                        stroke_opacity=0.5, dash_length=0.12)
    total = lv.arrow(L[0], L[5], xs[5] + 0.35, cfg.DOWNHILL)
    total_val = eq(rd.kj_tex(B.formation, 1, unit=False), cfg.FONT["label"], cfg.DOWNHILL).next_to(total.body, RIGHT, buff=0.12)
    scene.play(Create(end_bar), FadeIn(end_tag), Create(ground), total.grow_in(run_time=1.0), FadeIn(total_val))
    lattice = lv.arrow(L[4], L[5], xs[4] + 0.2, cfg.DOWNHILL)
    q = eq("?", cfg.FONT["title"], cfg.GOLD).next_to(lattice.body, RIGHT, buff=0.2)
    scene.play(lattice.grow_in(run_time=1.2), FadeIn(q))
    countdown(scene, [4.3, 2.6, 0], 2)
    big = eq(rd.kj_tex(B.lattice_formation, 0), cfg.FONT["hero"], cfg.DOWNHILL).move_to([4.3, 2.6, 0])
    scene.play(FadeOut(q), FadeIn(big, scale=1.06), run_time=0.7)
    play_in(scene, t, 6, Wait(), run_time=0.3)

    # --- 6. a Born–Haber cycle = Hess's law ----------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage, 0.4, FadeOut(big))
    name = VGroup(result_label("Born–Haber cycle", cfg.GOLD, cfg.FONT["section"]),
                  txt("Hess's law for", cfg.FONT["body"], cfg.WHITE),
                  txt("an ionic solid", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.22).move_to([4.9, 1.7, 0])
    fit_width(name, 4.6)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.7)
    scene.wait(2.0)
    route = VGroup(txt("not how salt forms", cfg.FONT["body"], cfg.MUTED), txt("a measurable route", cfg.FONT["body"], cfg.WHITE),
                   txt("same endpoints", cfg.FONT["body"], cfg.GREEN)).arrange(DOWN, buff=0.22).move_to([4.9, -0.75, 0])
    fit_width(route, 4.6)
    scene.play(FadeIn(route, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 7, Wait(), run_time=0.3)

    # --- 7. mind the sign -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    for a in (*arrows, total, lattice):
        a.clear_updaters()
    clear(scene, run_time=0.5)
    sign = result_label("mind the sign", cfg.GOLD, cfg.FONT["section"]).move_to([0, 2.8, 0])
    scene.play(FadeIn(sign), run_time=0.5)
    rows = VGroup(
        VGroup(txt("lattice formation", cfg.FONT["section"], cfg.WHITE), txt("ions → crystal", cfg.FONT["body"], cfg.MUTED),
               eq(rd.kj_tex(B.lattice_formation, 0), cfg.FONT["title"], cfg.DOWNHILL)),
        VGroup(txt("lattice dissociation", cfg.FONT["section"], cfg.WHITE), txt("crystal → ions", cfg.FONT["body"], cfg.MUTED),
               eq(rd.kj_tex(B.lattice_dissociation, 0), cfg.FONT["title"], cfg.UPHILL)))
    for k, row in enumerate(rows):
        row.arrange(DOWN, buff=0.22).move_to([-3.6 + 7.2 * k, 0.0, 0])
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.7)
        scene.wait(2.6)
    opp = txt("opposite directions, opposite signs", cfg.FONT["body"], cfg.GOLD).move_to([0, -2.5, 0])
    scene.play(FadeIn(opp, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(rows, color=cfg.WHITE, scale_factor=1.02)])
