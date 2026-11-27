"""Scene 18 — the Fermi sea. A turning 3D momentum space: k_x, k_y, k_z axes
and a faint lattice of allowed states. A wireframe sphere marks states of
equal energy. The occupied states fill from the centre outward, two
electrons per point, until a glowing ball (the Fermi sphere) is bounded by a
gold Fermi surface. E_F = ħ²(3π²n)^{2/3}/2m builds term by term and evaluates
to about 7.0 eV for copper; v_F = √(2E_F/m) → 1.57×10^6 m/s ≈ 1570 km/s.
Velocity arrows on the surface keep pointing fast in every direction near
absolute zero: quantum statistics, not heat.
"""

from manim_scenes.common import *

R = 3.0          # Fermi radius on screen
STEP = 0.65       # spacing of allowed k-points


class Scene18FermiSea(Scene):
    def construct(self) -> None:
        play_scene(self)


def wire_sphere(radius: float, color: str, rings: int = 3, opacity: float = 0.8) -> list[Curve]:
    angles = np.linspace(0, 2 * PI, 72)
    curves = []
    for k in range(rings):
        tilt = mu.rotation_y(k * PI / rings)
        pts = np.array([tilt @ np.array([radius * np.cos(a), radius * np.sin(a), 0.0]) for a in angles])
        curves.append(Curve(pts, color, width=3, opacity=opacity, glow=False))
    eq_pts = np.array([[radius * np.cos(a), 0.0, radius * np.sin(a)] for a in angles])
    curves.append(Curve(eq_pts, color, width=3, opacity=opacity, glow=False))
    return curves


def k_stage(scene: Scene, at=(0.0, -0.2, 0.0), zoom: float = 1.0) -> tuple[Stage, np.ndarray]:
    stage = Stage(at, zoom=zoom, yaw=0.5, pitch=0.35, sway=0.02, spin=0.12)
    for axis, name in ((np.array([1.0, 0, 0]), "k_x"), (np.array([0, 1.0, 0]), "k_y"), (np.array([0, 0, 1.0]), "k_z")):
        stage.add_body(Segment(-axis * 3.6, axis * 3.6, cfg.MUTED, width=2.5, opacity=0.6))
        offset = np.array([0.45, -0.55, 0.0]) if name == "k_y" else ORIGIN
        stage.add_overlay(Tag(eq(name, cfg.FONT["small"], cfg.MUTED), axis * (3.6 if name == "k_y" else 3.95), offset))
    grid = pm.fermi_sphere_points(R + 1.0, STEP)
    return stage, grid


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "18", "The Fermi sea")
    stage, grid = k_stage(scene, at=(0.0, -0.15, 0.0), zoom=0.88)
    faint = Dots(grid, cfg.MUTED, radius=0.035, alpha=0.35)
    stage.add_body(faint)
    shell = wire_sphere(2.0, cfg.STATE, opacity=0.7)
    hidden(*shell)
    stage.add_body(*shell)
    show(scene, stage, 1.0)
    space = txt("momentum space: one point per allowed state", cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 3.35)
    scene.play(FadeIn(space), run_time=0.7)
    scene.play(*[stage.fade(c, 1.0) for c in shell], run_time=0.9)
    law = eq(r"E \propto k^2", cfg.FONT["section"], cfg.STATE).move_to(LEFT * 5.2 + UP * 2.8)
    scene.play(FadeIn(law), run_time=0.6)

    # --- 2. Fill from the bottom: the Fermi sphere ------------------------------------------------------------------
    beat(scene, t, 1)
    fill = Knob(0.0)
    norms = np.linalg.norm(grid, axis=1)
    sea = GlowDots(grid, cfg.ELECTRON, radius=0.05, reach=2.4, alpha=lambda: (norms <= fill.value + 1e-9).astype(float))
    sea.bias = 1.0
    stage.add_body(sea)
    surface = wire_sphere(R, cfg.GOLD, rings=4, opacity=0.9)
    hidden(*surface)
    stage.add_body(*surface)
    two = txt("two spin states per spatial state", cfg.FONT["small"], cfg.ELECTRON).move_to(DOWN * 3.35)
    scene.play(fade_through(space, two), *[stage.fade(c, 0.0) for c in shell], stage.fade(faint, 0.4), run_time=0.8)
    scene.play(fill.to(stage, R, rate_func=linear), run_time=3.6)
    scene.play(*[stage.fade(c, 1.0) for c in surface], run_time=0.8)
    names = VGroup(result_label("Fermi sphere", cfg.ELECTRON, cfg.FONT["body"]),
                   result_label("Fermi surface", cfg.GOLD, cfg.FONT["body"])).arrange(DOWN, buff=0.25).move_to(RIGHT * 5.0 + UP * 2.6)
    scene.play(FadeIn(names), FadeOut(two), run_time=0.8)

    # --- 3. E_F from the density -------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(stage.glide(LEFT * 4.0 + DOWN * 0.3), stage.zoom_to(0.72), FadeOut(names), FadeOut(law), run_time=0.9)
    ef = eq([r"E_F", "=", r"\frac{\hbar^2}{2m_e}", r"\left(3\pi^2", "n", r"\right)^{2/3}"], cfg.FONT["section"], cfg.WHITE)
    paint(ef, {0: cfg.GOLD, 4: cfg.ELECTRON})
    ef.move_to(RIGHT * 3.0 + UP * 2.0)
    scene.play(Write(ef), run_time=2.0)
    only = txt("depends only on the electron density n", cfg.FONT["small"], cfg.ELECTRON).next_to(ef, DOWN, buff=0.4)
    scene.play(FadeIn(only), run_time=0.7)

    # --- 4. ~7.0 eV ----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    value = eq(rf"E_F \approx {fx(pm.FERMI.E_F_eV, 1)}\ \text{{eV}}", cfg.FONT["title"], cfg.GOLD)
    value_box = boxed(value).move_to(RIGHT * 3.0 + DOWN * 0.4)
    scene.play(Write(value), run_time=1.0)
    scene.play(Create(value_box.frame), run_time=0.6)

    # --- 5. v_F ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    vf = eq(r"v_F = \sqrt{\frac{2E_F}{m_e}}", cfg.FONT["section"], cfg.STATE).move_to(RIGHT * 3.0 + DOWN * 2.6)
    scene.play(FadeOut(only), Write(vf), run_time=1.4)
    arrows = []
    rng = np.random.default_rng(cfg.SEED + 18)
    dirs = rng.normal(size=(14, 3))
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    for d in dirs:
        v = Vector(d * R, d * (R + 1.0), cfg.STATE, width=0.05, tip=0.2)
        v.keep_in_frame = False
        arrows.append(v)
    hidden(*arrows)
    stage.add_overlay(*arrows)
    scene.play(*[stage.fade(a, 1.0) for a in arrows], run_time=0.8)

    # --- 6. 1.57 million m/s -----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    speed = VGroup(eq(rf"v_F \approx {sci(pm.FERMI.v_F, 2)}\ \text{{m/s}}", cfg.FONT["section"], cfg.STATE),
                   eq(rf"\approx {int(round(pm.FERMI.v_F_km_s, -1))}\ \text{{km/s}}", cfg.FONT["section"], cfg.STATE))
    speed.arrange(DOWN, buff=0.3).move_to(RIGHT * 3.0 + DOWN * 0.9)
    scene.play(FadeOut(VGroup(ef, value, value_box)), run_time=0.35)
    scene.play(vf.animate.move_to(RIGHT * 3.0 + UP * 1.6), run_time=0.5)
    scene.play(Write(speed[0]), run_time=1.2)
    scene.play(FadeIn(speed[1], shift=UP * 0.1), run_time=0.8)
    cold = txt("even near absolute zero", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 3.0 + DOWN * 2.7)
    scene.play(FadeIn(cold), run_time=0.6)

    # --- 7. Not heat: quantum statistics -------------------------------------------------------------------------------------
    beat(scene, t, 6)
    not_heat = VGroup(txt("even at 0 K", cfg.FONT["body"], cfg.WHITE), eq(r"\Rightarrow", cfg.FONT["body"], cfg.WHITE),
                      txt("quantum statistics", cfg.FONT["body"], cfg.QUANTUM)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.0 + UP * 2.9)
    scene.play(FadeIn(not_heat), run_time=0.8)

    # --- 8. So why no current? ----------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    q = result_label("so why no current?", cfg.WHITE, cfg.FONT["section"]).move_to(RIGHT * 3.0 + DOWN * 2.7)
    scene.play(fade_through(cold, q), run_time=0.8)
    finish(scene, t, stage)
