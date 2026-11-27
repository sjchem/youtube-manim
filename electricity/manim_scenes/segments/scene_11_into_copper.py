"""Scene 11 — into the copper. A copper bar swells and dissolves into a
polished-section mosaic of crystal grains (computed Voronoi cells); one grain
swells into a neat array of ion cores. A schematic copper atom: nucleus 29+
and shells holding 2, 8, 18 and 1 electrons, all turning. Its configuration
[Ar] 3d10 4s1 with the lone 4s electron in gold, far out, wrapped in a soft
purple cloud. Then a row of atoms closes in: their outer clouds overlap and
merge into one glowing band that runs the whole length of the crystal.
"""

from manim_scenes.common import *

SHELLS = [(0.75, 2), (1.35, 8), (2.05, 18), (2.95, 1)]


class Scene11IntoCopper(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "11", "Into the copper")
    bar = RoundedRectangle(width=10.5, height=1.3, corner_radius=0.3, stroke_color=mu.mix(cfg.COPPER, cfg.WHITE, 0.4),
                           stroke_width=3, fill_color=cfg.COPPER, fill_opacity=1)
    sheen = Rectangle(width=10.2, height=0.22, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.25).move_to(bar).shift(UP * 0.32)
    wire = VGroup(bar, sheen).move_to(DOWN * 0.2)
    stage_tags = [chip("a copper wire", cfg.COPPER), chip("crystal grains", cfg.COPPER), chip("atoms in a lattice", cfg.COPPER)]
    for c in stage_tags:
        c.move_to(DOWN * 3.3)
    scene.play(FadeIn(wire, scale=0.9), FadeIn(stage_tags[0]), run_time=1.0)
    rng = np.random.default_rng(cfg.SEED + 11)
    box = (-6.8, 6.8, -2.8, 2.6)
    seeds = np.column_stack([rng.uniform(box[0], box[1], 26), rng.uniform(box[2], box[3], 26)])
    grains = VGroup()
    for cell in mu.voronoi_cells(seeds, box):
        shade = mu.mix(cfg.COPPER_DARK, cfg.COPPER, float(rng.uniform(0.35, 1.0)))
        grains.add(Polygon(*[np.array([x, y, 0.0]) for x, y in cell], stroke_color=cfg.BG, stroke_width=3,
                           fill_color=shade, fill_opacity=1))
    scene.play(wire.animate.scale(4.0).set_opacity(0.0), FadeIn(grains, scale=0.4), fade_through(stage_tags[0], stage_tags[1]),
               run_time=1.8)
    scene.remove(wire)
    target = grains[int(np.argmin(np.linalg.norm(seeds - [0.0, 0.0], axis=1)))]
    lattice = lattice_2d(13, 7, 0.82, at=DOWN * 0.15, radius=0.25)
    scene.play(grains.animate.scale(5.0, about_point=target.get_center()).set_opacity(0.0), FadeIn(lattice, scale=0.5),
               fade_through(stage_tags[1], stage_tags[2]), run_time=2.0)
    scene.remove(grains)
    scene.play(lattice.animate.scale(1.04), run_time=1.6)

    # --- 2. One copper atom ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    centre = LEFT * 2.6 + DOWN * 0.3
    spin = Knob(0.0)
    nucleus = VGroup(bead(centre, cfg.ION, 0.42, glow=0.8), txt("29+", cfg.FONT["small"], cfg.BG).move_to(centre))
    rings = VGroup(*[Circle(radius=r, stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.5).move_to(centre) for r, _ in SHELLS])
    shells = VGroup()
    for k, (r, n) in enumerate(SHELLS):
        color = cfg.GOLD if k == 3 else cfg.ELECTRON
        for j in range(n):
            shells.add(electron_dot(centre, 0.07 if k < 3 else 0.11, color))
    layout = [(r, j, n, k) for k, (r, n) in enumerate(SHELLS) for j in range(n)]

    def orbit(m):
        for d, (r, j, n, k) in zip(m, layout):
            a = 2 * PI * j / n + spin.value * (1.2 / (k + 1)) + k
            d.move_to(centre + r * np.array([np.cos(a), np.sin(a), 0.0]))

    orbit(shells)
    shells.add_updater(orbit)
    drive(shells, spin, 0.6)
    z = eq(r"Z = 29", cfg.FONT["section"], cfg.WHITE).move_to(RIGHT * 3.6 + UP * 1.6)
    counts = txt("29 protons · 29 electrons", cfg.FONT["body"], cfg.MUTED).move_to(RIGHT * 3.6 + UP * 0.6)
    schematic = chip("schematic shells", cfg.MUTED).move_to(RIGHT * 3.6 + DOWN * 2.0)
    scene.play(FadeIn(nucleus, scale=0.6), Create(rings), run_time=0.9)
    scene.play(FadeIn(shells), FadeIn(z), FadeIn(schematic), run_time=0.9)
    scene.play(FadeIn(counts), run_time=0.6)

    # --- 3. [Ar] 3d10 4s1 ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    config_eq = eq([r"\mathrm{Cu}:\ [\mathrm{Ar}]\,", r"3d^{10}", r"\,", r"4s^{1}"], cfg.FONT["title"], cfg.WHITE)
    config_eq[1].set_color(cfg.ELECTRON)
    config_eq[3].set_color(cfg.GOLD)
    config_eq.move_to(RIGHT * 3.4 + DOWN * 0.7)
    fit_width(config_eq, 7.0)
    scene.play(Write(config_eq), run_time=1.6)

    # --- 4. The lone outer electron -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    cloud = VGroup(*[Annulus(inner_radius=2.95 - w, outer_radius=2.95 + w, stroke_width=0, fill_color=cfg.QUANTUM,
                             fill_opacity=0.06).move_to(centre) for w in (0.2, 0.4, 0.6, 0.8)])
    scene.play(FadeIn(cloud), Circumscribe(config_eq[3], color=cfg.GOLD), run_time=1.2)
    far = txt("loosely held, far from the nucleus", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 3.35)
    scene.play(FadeIn(far), run_time=0.7)

    # --- 5. In a solid, everything changes ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    solid = chip("in a solid, the picture changes", cfg.QUANTUM, cfg.FONT["body"]).move_to(RIGHT * 3.6 + UP * 2.8)
    scene.play(FadeOut(counts), FadeIn(solid, shift=DOWN * 0.1), run_time=0.8)

    # --- 6. Clouds overlap into one extended state -----------------------------------------------------------------------------
    beat(scene, t, 5)
    shells.clear_updaters()
    clear(scene, run_time=0.6)
    gap = Knob(3.2)
    count = 7

    def row():
        xs = (np.arange(count) - (count - 1) / 2) * gap.value
        group = VGroup()
        for x in xs:
            group.add(halo(1.6, cfg.QUANTUM, layers=6, peak_opacity=0.16).move_to([x, 0, 0]))
        for x in xs:
            group.add(ion([x, 0, 0], 0.26))
        return group

    atoms = live(VGroup(), row)
    scene.play(FadeIn(atoms), run_time=0.8)
    scene.play(gap.to(atoms, 1.5, rate_func=smooth), run_time=2.4)
    band = RoundedRectangle(width=11.2, height=1.6, corner_radius=0.8, stroke_width=0, fill_color=cfg.QUANTUM, fill_opacity=0.22)
    band_edge = RoundedRectangle(width=11.2, height=1.6, corner_radius=0.8, stroke_color=cfg.QUANTUM, stroke_width=4, fill_opacity=0)
    scene.play(FadeIn(band), Create(band_edge), run_time=1.2)
    extend = caption("states that extend across the crystal", cfg.QUANTUM)
    scene.play(FadeIn(extend), run_time=0.7)
    finish(scene, t, fill=lambda s: [band_edge.animate.set_stroke(opacity=0.5)])
