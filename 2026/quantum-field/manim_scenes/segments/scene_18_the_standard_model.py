"""Scene 18 — the Standard Model. A purple question mark over a scatter of
"particle zoo" dots; the dots snap into one framework labelled "the
Standard Model". Three interaction chips appear (electromagnetic, weak,
strong) and a fourth, gravity, is struck out in red. The twelve matter
tiles build generation by generation: quarks in apricot, leptons in blue
and cyan, with column heads I, II, III. Three tiles — up, down, electron —
glow as the stuff of ordinary matter. Then a 3D stage: a proton (u, u, d)
and a neutron (u, d, d), colour-charged quarks bound by live wriggling
gluon tubes inside a seething teal sea of seeded virtual activity, both
turning slowly: bound quantum systems of interacting fields.
"""

from manim_scenes.common import *

QUARK_ROWS = (("u", "up"), ("c", "charm"), ("t", "top")), (("d", "down"), ("s", "strange"), ("b", "bottom"))
LEPTON_ROWS = (("e", "electron"), (r"\mu", "muon"), (r"\tau", "tau")), \
    ((r"\nu_e", "e-neutrino"), (r"\nu_\mu", "μ-neutrino"), (r"\nu_\tau", "τ-neutrino"))


class Scene18TheStandardModel(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "18", "The Standard Model")
    rng = np.random.default_rng(cfg.SEED + 18)
    zoo = VGroup(*[glow_dot([rng.uniform(-6, 6), rng.uniform(-2.6, 2.2), 0],
                            [cfg.ELECTRON, cfg.QUARK, cfg.PHOTON, cfg.GLUON, cfg.HIGGS, cfg.CYAN][k % 6], 0.08) for k in range(60)])
    ask = txt("?", 150, cfg.FIELD).move_to(DOWN * 0.2)
    scene.play(LaggedStart(*[FadeIn(z, scale=0.3) for z in zoo], lag_ratio=0.02), FadeIn(ask), run_time=2.2)

    # --- 1. One framework -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    frame_box = RoundedRectangle(width=9.0, height=4.6, corner_radius=0.3, stroke_color=cfg.GOLD, stroke_width=4,
                                 fill_opacity=0).move_to(DOWN * 0.3)
    targets = [frame_box.get_center() + np.array([-3.8 + 0.66 * (k % 12), -1.6 + 0.66 * (k // 12), 0]) for k in range(60)]
    scene.play(FadeOut(ask), *[z.animate.move_to(p) for z, p in zip(zoo, targets)], Create(frame_box), run_time=2.0)
    sm = result_label("the Standard Model", cfg.GOLD, cfg.FONT["title"]).move_to(UP * 2.9)
    play_in(scene, t, 2, FadeIn(sm, shift=DOWN * 0.15), run_time=0.8)

    # --- 2. Three interactions; gravity is not included --------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(zoo), FadeOut(frame_box), run_time=0.5)
    forces = VGroup(chip("electromagnetic", cfg.PHOTON, cfg.FONT["body"]), chip("weak", cfg.CYAN, cfg.FONT["body"]),
                    chip("strong", cfg.GLUON, cfg.FONT["body"]), chip("gravity", cfg.MUTED, cfg.FONT["body"])).arrange(RIGHT, buff=0.45)
    fit_width(forces, 13.6)
    forces.move_to(UP * 0.4)
    scene.play(LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in forces[:3]], lag_ratio=0.4), run_time=1.6)
    scene.play(FadeIn(forces[3]), run_time=0.5)
    no_g = strike(forces[3])
    not_inc = txt("not included", cfg.FONT["small"], cfg.RED).next_to(forces[3], DOWN, buff=0.3)
    play_in(scene, t, 3, Create(no_g), FadeIn(not_inc), run_time=0.8)

    # --- 3. Twelve matter tiles ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(sm, forces, no_g, not_inc)), run_time=0.5)
    grid = VGroup()
    colours = (cfg.QUARK, cfg.QUARK, cfg.ELECTRON, cfg.MATTER)
    for r, row in enumerate(QUARK_ROWS + LEPTON_ROWS):
        line = VGroup(*[tile(sym, name, colours[r], size=1.55, symbol_size=56) for sym, name in row]).arrange(RIGHT, buff=0.25)
        grid.add(line)
    grid.arrange(DOWN, buff=0.22).move_to(DOWN * 0.45 + RIGHT * 0.9)
    heads = VGroup(*[txt(g, cfg.FONT["body"], cfg.MUTED).next_to(grid[0][k], UP, buff=0.22) for k, g in enumerate(("I", "II", "III"))])
    sides = VGroup(txt("quarks", cfg.FONT["body"], cfg.QUARK).next_to(VGroup(grid[0], grid[1]), LEFT, buff=0.5),
                   txt("leptons", cfg.FONT["body"], cfg.ELECTRON).next_to(VGroup(grid[2], grid[3]), LEFT, buff=0.5))
    scene.play(FadeIn(heads), FadeIn(sides), run_time=0.6)
    for k in range(3):
        scene.play(LaggedStart(*[FadeIn(grid[r][k], scale=0.85) for r in range(4)], lag_ratio=0.15), run_time=1.0)
        scene.wait(1.6)

    # --- 4. Ordinary matter: up, down, electron ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    keep = VGroup(grid[0][0], grid[1][0], grid[2][0])
    others = VGroup(*[tile_ for r in range(4) for k, tile_ in enumerate(grid[r]) if not (k == 0 and r < 3)])
    frames = VGroup(*[glow_frame(x, cfg.GOLD, buff=0.08) for x in keep])
    scene.play(others.animate.set_opacity(0.25), FadeIn(frames), run_time=1.0)
    recipes = VGroup(eq(r"p = uud", 80, cfg.WHITE), eq(r"n = udd", 80, cfg.WHITE)).arrange(DOWN, buff=0.5)
    recipes.move_to(RIGHT * 5.6 + UP * 0.2)
    scene.play(FadeOut(heads), grid.animate.shift(LEFT * 2.2), sides.animate.shift(LEFT * 2.2), frames.animate.shift(LEFT * 2.2),
               run_time=0.8)
    scene.play(Write(recipes[0]), run_time=0.9)
    scene.play(Write(recipes[1]), run_time=0.9)

    # --- 5. Inside: interacting fields -----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(grid, sides, frames, recipes)), run_time=0.6)
    clock = Knob(0.0)
    stage = Stage((0.0, -0.3, 0.0), zoom=1.0, yaw=0.0, pitch=0.2, sway=0.06)
    hadron(stage, (-3.2, 0, 0), ("u", "u", "d"), clock, cfg.SEED + 181)
    hadron(stage, (3.2, 0, 0), ("u", "d", "d"), clock, cfg.SEED + 182)
    drive(stage, clock, 1.0)
    show(scene, stage, 1.0)
    names = VGroup(txt("proton", cfg.FONT["body"], cfg.COPPER).move_to(LEFT * 3.2 + DOWN * 2.6),
                   txt("neutron", cfg.FONT["body"], cfg.STEEL).move_to(RIGHT * 3.2 + DOWN * 2.6))
    scene.play(FadeIn(names), run_time=0.6)
    scene.wait(3.0)
    bound = txt('bound state', cfg.FONT["body"], cfg.WHITE).move_to(UP * 3.0)
    fit_width(bound, 13.4)
    scene.play(FadeIn(bound), run_time=0.8)
    finish(scene, t, stage)
