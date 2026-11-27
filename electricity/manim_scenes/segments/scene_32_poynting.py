"""Scene 32 — Poynting's discovery. John Henry Poynting (1884) and his
vector, S = (1/μ0) E × B, boxed. A 3D triad turns on a stage: gold E, teal B
and the coral S perpendicular to both, with its units, W/m². Then a 3D
coaxial cable: copper inner wire, translucent insulation, translucent outer
sleeve. Gold E arrows point radially out from the inner wire, teal B rings
circle it, and coral S arrows point along the cable — in the gap. Coral
energy streams through the insulation, not the copper. Integrating S over
the ring-shaped cross-section (done numerically in ``physics_models``) gives
exactly V I: 12 V × 2 A = 24 W.
"""

from manim_scenes.common import *

X = pm.COAX
L = 5.0           # half-length of the drawn cable
RA, RB = 0.42, 1.55


class Scene32Poynting(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "32", "Poynting's discovery")
    poynting = portrait("poynting", "John Henry Poynting", pm.HISTORY["poynting"], height=3.8).move_to(LEFT * 4.3 + UP * 0.1)
    follow = txt("following energy through space", cfg.FONT["body"], cfg.ENERGY).move_to(RIGHT * 2.6 + UP * 0.2)
    scene.play(FadeIn(poynting, shift=RIGHT * 0.2), FadeIn(follow), run_time=1.0)

    # --- 2. S = E x B / mu0 ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    law = eq([r"\vec S", "=", r"\frac{1}{\mu_0}", r"\vec E", r"\times", r"\vec B"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.ENERGY, 3: cfg.E_FIELD, 5: cfg.B_FIELD})
    law_box = boxed(law, cfg.ENERGY).move_to(RIGHT * 2.6 + DOWN * 1.2)
    scene.play(follow.animate.shift(UP * 1.4), run_time=0.5)
    scene.play(Write(law), run_time=1.2)
    scene.play(Create(law_box.frame), run_time=0.6)
    vector = txt("the Poynting vector", cfg.FONT["body"], cfg.ENERGY).next_to(law_box, DOWN, buff=0.35)
    scene.play(FadeIn(vector), run_time=0.6)

    # --- 3. Direction and size: a 3D triad -------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    triad = Stage((-3.6, -0.4, 0.0), zoom=1.1, yaw=-0.6, pitch=0.35, sway=0.03, spin=0.25)
    e = Vector(ORIGIN, np.array([0, 2.0, 0]), cfg.E_FIELD, width=0.12, tip=0.35)
    b = Vector(ORIGIN, np.array([0, 0, 2.0]), cfg.B_FIELD, width=0.12, tip=0.35)
    s = Vector(ORIGIN, np.array([2.4, 0, 0]), cfg.ENERGY, width=0.16, tip=0.42)
    labs = [Tag(eq(r"\vec E", cfg.FONT["section"], cfg.E_FIELD), np.array([0, 2.45, 0])),
            Tag(eq(r"\vec B", cfg.FONT["section"], cfg.B_FIELD), np.array([0, 0, 2.5])),
            Tag(eq(r"\vec S", cfg.FONT["section"], cfg.ENERGY), np.array([2.9, 0, 0]))]
    triad.add_overlay(e, b, s, *labs)
    show(scene, triad, 0.8)
    meaning = VGroup(txt("direction: where energy flows", cfg.FONT["small"], cfg.ENERGY),
                     txt("size: power per area", cfg.FONT["small"], cfg.ENERGY),
                     eq(r"\text{W/m}^2", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.3)
    scene.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.1) for m in meaning], lag_ratio=0.35), run_time=1.6)

    # --- 4. Even through empty space --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    space = caption("wherever both fields exist, energy can flow", cfg.ENERGY)
    scene.play(FadeIn(space), run_time=0.7)

    # --- 5. A coaxial cable --------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, triad, 0.5, FadeOut(meaning), FadeOut(space))
    flow = Knob(0.0)
    coax = Stage((0.0, -0.2, 0.0), zoom=1.15, yaw=-0.55, pitch=0.3, sway=0.02)
    inner = Drum(ORIGIN, RA, L, cfg.COPPER, axis=(1, 0, 0), sectors=2, stripe=mu.mix(cfg.COPPER, cfg.WHITE, 0.3), rim=cfg.GOLD)
    insulation = Drum(ORIGIN, RB * 0.98, L * 0.98, cfg.INSULATOR, axis=(1, 0, 0), opacity=0.13, sectors=2, stripe=cfg.INSULATOR,
                      rim=cfg.INSULATOR)
    sleeve = Drum(ORIGIN, RB, L * 0.93, cfg.COPPER, axis=(1, 0, 0), opacity=0.14, sectors=2, stripe=cfg.COPPER, rim=cfg.COPPER)
    insulation.bias, sleeve.bias = -40, -60
    coax.add_body(sleeve, insulation, inner)
    names = [Tag(txt(n, cfg.FONT["small"], c), np.array(p)) for n, c, p in
             (("inner wire", cfg.COPPER, (-L - 0.9, 0.0, 0.0)), ("insulation", cfg.INSULATOR, (-2.0, RB + 0.6, 0.0)),
              ("outer sleeve", cfg.COPPER, (2.6, -RB - 0.6, 0.0)))]
    coax.add_overlay(*names)
    show(scene, coax, 0.8)
    scene.play(*coax.turn(yaw=-0.75), run_time=1.6)

    # --- 6. E out, B round, S along ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    ring_x = [-2.6, 0.0, 2.6]
    e_arrows, b_rings, s_arrows = [], [], []
    for x in ring_x:
        for a in np.linspace(0, 2 * PI, 8, endpoint=False):
            d = np.array([0.0, np.cos(a), np.sin(a)])
            e_arrows.append(Vector(np.array([x, 0, 0]) + d * (RA + 0.05), np.array([x, 0, 0]) + d * (RB - 0.12), cfg.E_FIELD,
                                   width=0.04, tip=0.16))
        ang = np.linspace(0, 2 * PI, 60)
        b_rings.append(Curve(np.column_stack([np.full(60, x + 0.6), 0.95 * np.cos(ang), 0.95 * np.sin(ang)]), cfg.B_FIELD, width=3.5))
    for a in np.linspace(0, 2 * PI, 6, endpoint=False):
        p = np.array([-1.2, 1.0 * np.cos(a), 1.0 * np.sin(a)])
        s_arrows.append(Vector(p, p + np.array([2.2, 0, 0]), cfg.ENERGY, width=0.07, tip=0.24))
    hidden(*e_arrows, *b_rings, *s_arrows)
    for v in e_arrows + s_arrows:
        v.keep_in_frame = False
    coax.add_overlay(*e_arrows, *s_arrows)
    coax.add_body(*b_rings)
    coax.drop(*names)
    scene.play(*[coax.fade(v, 1.0) for v in e_arrows], run_time=0.8)
    scene.play(*[coax.fade(r, 1.0) for r in b_rings], run_time=0.8)
    scene.play(*[coax.fade(v, 1.0) for v in s_arrows], run_time=0.8)
    key = VGroup(eq(r"\vec E\ \text{out}", cfg.FONT["body"], cfg.E_FIELD), eq(r"\vec B\ \text{around}", cfg.FONT["body"], cfg.B_FIELD),
                 eq(r"\vec S\ \text{along}", cfg.FONT["body"], cfg.ENERGY)).arrange(RIGHT, buff=0.8).move_to(UP * 3.2)
    scene.play(FadeIn(key), run_time=0.6)

    # --- 7. Energy in the gap ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    rng = np.random.default_rng(cfg.SEED + 32)
    r = rng.uniform(RA + 0.15, RB - 0.12, 120)
    phi = rng.uniform(0, 2 * PI, 120)
    x0 = rng.uniform(-L, L, 120)
    stream = GlowDots(lambda: np.column_stack([(x0 + flow.value + L) % (2 * L) - L, r * np.cos(phi), r * np.sin(phi)]), cfg.ENERGY,
                      radius=0.045)
    stream.presence = 0.0
    coax.add_body(stream)
    drive(coax, flow, 1.6)
    scene.play(coax.fade(stream, 1.0), *[coax.fade(v, 0.25) for v in e_arrows], run_time=0.8)
    gap = caption("energy in the insulating gap", cfg.ENERGY)
    scene.play(FadeIn(gap), run_time=0.6)

    # --- 8. Integrate S: exactly V I ------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    hide(scene, coax, 0.5, FadeOut(key), FadeOut(gap))
    integral = eq(r"P = \int_{\text{ring}} \vec S\cdot d\vec A = V\,I", cfg.FONT["title"], cfg.WHITE).move_to(UP * 1.6)
    ring = VGroup(Annulus(inner_radius=0.5, outer_radius=1.6, stroke_width=0, fill_color=cfg.ENERGY, fill_opacity=0.35),
                  Circle(radius=0.5, stroke_width=0, fill_color=cfg.COPPER, fill_opacity=1),
                  Circle(radius=1.6, stroke_color=cfg.COPPER, stroke_width=6)).move_to(LEFT * 4.8 + DOWN * 1.6)
    scene.play(Write(integral), FadeIn(ring), run_time=1.6)
    nums = eq(rf"{fx(X.voltage)}\ \text{{V}} \times {fx(X.current)}\ \text{{A}} = {fx(X.integrated_power())}\ \text{{W}}",
              cfg.FONT["title"], cfg.ENERGY)
    nums_box = boxed(nums, cfg.ENERGY).move_to(RIGHT * 1.6 + DOWN * 1.6)
    scene.play(Write(nums), run_time=1.2)
    scene.play(Create(nums_box.frame), run_time=0.5)

    # --- 9. Two consistent descriptions ---------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    agree = VGroup(chip("circuit: P = V I", cfg.CURRENT), eq(r"=", cfg.FONT["section"], cfg.VALID),
                   chip("fields: ∫ S · dA", cfg.ENERGY)).arrange(RIGHT, buff=0.4).move_to(DOWN * 3.5)
    scene.play(FadeIn(agree), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(agree[1], color=cfg.WHITE, scale_factor=1.3)])
