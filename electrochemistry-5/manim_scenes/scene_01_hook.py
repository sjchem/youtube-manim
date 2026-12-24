"""Scene 01 — Power and destruction (the hook).

A phone on charge (the user's rendered phone plate) with a live charge readout
climbing 20 % → 100 % (``bm.HOOK``), beside the projected 3D lithium-ion cell
(``liion_stage``): while it charges, the green lithium ions slide from the
orange positive host back between the grey graphite sheets, and the gold
electrons run the outside wire the other way, one per ion.

Then a turning 3D steel truss bridge with rust forming on its joints, and the zoom into its surface
(``CorrosionView``, "schematic · slowed down"): iron atoms leave as amber Fe²⁺,
their electrons run *through the metal* to where oxygen takes them, and a rust
flake settles.

Split screen: the cell discharging (left) and the rusting surface (right), each
with a coral "gives up e⁻" chip and a cyan "takes e⁻" chip on the matching
parts. Then a green "useful work ✓" under the cell and a red "no useful work ·
metal lost" under the iron, while flakes keep piling up.

The question, in three short lines; then the title card "Electrochemistry · From
Batteries to Rust", the subtitle "The science of controlling electron transfer",
the series line and the channel name.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import device_plate


class Scene01Hook(Scene):
    def construct(self) -> None:
        play_scene(self)


def steel_bridge(at, *, zoom: float = 1.0, rust=lambda: 1.0) -> Stage:
    """A pair of steel trusses with rust developing on exposed joints."""
    stage = Stage(at=at, zoom=zoom, yaw=0.37, pitch=0.24, distance=27)
    steel, edge = "#748696", "#A4B5C4"
    bodies = []

    def beam(a, b, height, depth, color=steel):
        start, end = np.array(a), np.array(b)
        dx, dy, _ = end - start
        length = np.hypot(dx, dy)
        c, s = dx / length, dy / length
        pose = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        bodies.append(Block((start + end) / 2, (length, height, depth), color, edge=edge, pose=lambda: pose))

    water = Face([[-6.0, -1.32, -2.0], [6.0, -1.32, -2.0], [6.0, -1.32, 2.0], [-6.0, -1.32, 2.0]],
                 "#17506D", opacity=0.42, edge_opacity=0.12)
    water.bias = -12
    bodies.append(water)
    for x in (-3.82, 3.82):
        bodies.append(Block([x, -0.75, 0], (0.66, 1.28, 1.65), "#697782", edge="#8D9CA6"))
        bodies.append(Block([x, -0.18, 0], (0.86, 0.21, 1.8), "#8995A0", edge="#9FADB8"))
    bodies.append(Block([0, 0, 0], (9.0, 0.2, 1.64), "#444F58", edge="#7C8B99"))
    xs = np.linspace(-3.45, 3.45, 6)
    joints = []
    for z in (-0.89, 0.89):
        beam((-4.55, 0, z), (4.55, 0, z), 0.23, 0.18)
        beam((xs[0], 1.49, z), (xs[-1], 1.49, z), 0.19, 0.17)
        beam((-4.49, 0, z), (xs[0], 1.49, z), 0.17, 0.16)
        beam((xs[-1], 1.49, z), (4.49, 0, z), 0.17, 0.16)
        for x in xs:
            beam((x, 0, z), (x, 1.49, z), 0.13, 0.13)
        for left, right in zip(xs[:-1], xs[1:]):
            beam((left, 1.49, z), (right, 0, z), 0.11, 0.12)
        for x in xs:
            for y in (0.08, 1.46):
                bodies.append(Block([x, y, z + 0.104], (0.32, 0.22, 0.04), "#596A77", edge="#9AABB7"))
                if z > 0:
                    joints.append((x, y, z + 0.127))
    for x in xs:
        bodies.append(Block([x, 1.49, 0], (0.13, 0.12, 1.8), "#637789", edge=edge))

    rng = np.random.default_rng(cfg.SEED + 1)
    patches = []
    for x, y, z in joints:
        theta = np.linspace(0, TAU, 9, endpoint=False)
        radius = rng.uniform(0.55, 1.0, len(theta))
        corners = np.column_stack([x + 0.16 * radius * np.cos(theta), y + 0.10 * radius * np.sin(theta),
                                   np.full(len(theta), z)])
        patch = Face(corners, rng.choice(["#A85129", "#B86535", "#8D4328"]), opacity=0.91, edge_opacity=0)
        patches.append(patch)
        for dx in (-0.105, 0.105):
            bodies.append(Ball([x + dx, y + 0.053, z + 0.013], 0.025, "#9FA9AF", layers=5))

    def develop(_mob):
        for i, patch in enumerate(patches):
            patch.presence = ease(2.1 * rust() - i / len(patches))

    develop(stage)
    stage.add_body(*bodies, *patches)
    stage.add_updater(develop, index=0)
    return stage


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01", None)
    H = bm.HOOK

    # --- 0. a phone on charge; inside, lithium slides into graphite --------------------------------------------------
    phone = device_plate("charging-phone", [-4.7, -0.2, 0], 5.6, powered=True)
    pct = ValueTracker(H.phone_percent_start)
    level = text_readout("charge", pct.get_value, "%", cfg.GREEN, size=56)
    level.move_to([-4.7, -3.35, 0])
    scene.play(FadeIn(phone, shift=UP * 0.15), FadeIn(level), run_time=0.9)
    soc = Knob(0.0)
    cell, ns = liion_stage([2.6, -0.35, 0], soc=soc, zoom=0.86, yaw=0.42, pitch=0.26)
    show(scene, cell, 0.9)
    g_t = ns.label(txt("graphite", cfg.FONT["small"], cfg.GRAPHITE), ns.graphite_point, DOWN * 0.5)
    h_t = ns.label(txt("positive host", cfg.FONT["small"], cfg.HOST), ns.host_point, DOWN * 0.5)
    c_t = ns.label(chip_of("charger", cfg.GOLD), ns.load_point, UP * 0.45)
    scene.play(cell.fade(g_t, 1.0), cell.fade(h_t, 1.0), cell.fade(c_t, 1.0), run_time=0.6)
    zoom_n = note("inside the battery · schematic, slowed down").move_to([2.6, 3.0, 0])
    scene.play(FadeIn(zoom_n), run_time=0.4)
    play_in(scene, t, 1, soc.to(cell, 1.0), pct.animate.set_value(H.phone_percent_end), run_time=6.2,
            rate_func=linear)

    # --- 1. meanwhile, a bridge rusts ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, cell, 0.6, FadeOut(phone), FadeOut(level), FadeOut(zoom_n))
    level.clear_updaters()
    rust = Knob(0.0)
    bridge = steel_bridge([0, 0.25, 0], rust=rust)
    show(scene, bridge, 0.7)
    scene.play(rust.to(bridge, 1.0), bridge.turn(yaw=0.22, pitch=0.18), run_time=2.4, rate_func=smooth)
    scene.play(bridge.zoom_to(1.19), bridge.glide([-0.65, 0.15, 0]), run_time=0.4)
    hide(scene, bridge, 0.2)
    tau = ValueTracker(0.0)
    view = CorrosionView(tau, at=[0, -0.7, 0], width=12.4, events=8)
    zoom2 = note("the iron surface · schematic, slowed down").move_to([0, 2.55, 0])
    scene.play(FadeIn(view), FadeIn(zoom2), run_time=0.7)
    fe_t = txt("iron", cfg.FONT["small"], cfg.IRON_METAL).move_to([-5.6, -2.55, 0])
    w_t = txt("water film", cfg.FONT["small"], cfg.WATER_O).move_to([5.3, 1.25, 0])
    scene.play(FadeIn(fe_t), FadeIn(w_t), run_time=0.4)
    play_in(scene, t, 2, tau.animate.set_value(2.6), run_time=4.0, rate_func=linear)

    # --- 2. the same two characters: split screen ------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    soc2 = Knob(1.0)
    left, ln = liion_stage([-3.75, -0.45, 0], soc=soc2, zoom=0.6, yaw=0.42, pitch=0.26)
    show(scene, left, 0.7)
    tau2 = ValueTracker(0.0)
    right = CorrosionView(tau2, at=[3.75, -0.5, 0], width=6.6, events=8, film=1.1, r=0.17)
    scene.play(FadeIn(right), run_time=0.6)
    divider = DashedLine([0, -3.0, 0], [0, 2.9, 0], color=cfg.MUTED, dash_length=0.12).set_opacity(0.5)
    battery_t = txt("battery", cfg.FONT["body"], cfg.WHITE).move_to([-3.75, 2.75, 0])
    rust_t = txt("rusting iron", cfg.FONT["body"], cfg.WHITE).move_to([3.75, 2.75, 0])
    scene.play(Create(divider), FadeIn(battery_t), FadeIn(rust_t), run_time=0.6)
    give_l = chip_of("gives up e⁻", cfg.OXIDATION).move_to([-5.45, -2.45, 0])
    take_l = chip_of("takes e⁻", cfg.REDUCTION).move_to([-2.05, -2.45, 0])
    give_r = chip_of("gives up e⁻", cfg.OXIDATION).move_to([right.anode_point()[0], -2.45, 0])
    take_r = chip_of("takes e⁻", cfg.REDUCTION).move_to([right.cathode_point()[0], -2.45, 0])
    scene.play(FadeIn(give_l), FadeIn(give_r), soc2.to(left, 0.78), tau2.animate.set_value(0.8), run_time=1.6,
               rate_func=linear)
    play_in(scene, t, 3, FadeIn(take_l), FadeIn(take_r), soc2.to(left, 0.6), tau2.animate.set_value(1.7),
            run_time=2.6, rate_func=linear)

    # --- 3. useful work vs loss ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    load = ln.label(chip_of("useful work", cfg.GREEN), ln.load_point, UP * 0.42)
    scene.play(left.fade(load, 1.0), soc2.to(left, 0.42), tau2.animate.set_value(2.6), run_time=4.0,
               rate_func=linear)
    tick = check_mark(0.22).next_to(battery_t, RIGHT, buff=0.3)
    lost = chip_of("no useful work · metal lost", cfg.RED).move_to([3.75, 1.95, 0])
    scene.play(FadeIn(lost), Create(tick), soc2.to(left, 0.26), tau2.animate.set_value(3.6), run_time=4.0,
               rate_func=linear)
    play_in(scene, t, 4, soc2.to(left, 0.08), tau2.animate.set_value(4.6), run_time=4.6, rate_func=linear)

    # --- 4. the question -------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, left, 0.5)
    clear(scene, run_time=0.5)
    q = lines("How can the same electron transfer", "power our phones, store energy,", "and eat away our steel?",
              color=cfg.WHITE, size=cfg.FONT["title"], buff=0.3)
    q[2].set_color(cfg.RUST)
    q.move_to([0, 0.4, 0])
    spark = VGroup(*[bead([x, -2.1, 0], cfg.ELECTRON, 0.1, glow=0.8) for x in np.linspace(-3.0, 3.0, 9)])
    scene.play(LaggedStart(*[FadeIn(line, shift=UP * 0.1) for line in q], lag_ratio=0.45), run_time=2.6)
    play_in(scene, t, 5, LaggedStart(*[FadeIn(s, scale=0.5) for s in spark], lag_ratio=0.12), run_time=1.2)

    # --- 5. title --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.95, 0])
    fit_width(card, 13.0)
    sub = txt("The science of controlling electron transfer", cfg.FONT["body"], cfg.ELECTRON).move_to([0, -0.75, 0])
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.PROJECT_PART}", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.75, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -2.6, 0])
    scene.play(FadeIn(card, scale=1.04), run_time=1.0)
    scene.play(FadeIn(sub, shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(brand), run_time=0.7)
    finish(scene, t, fill=lambda left: [card.animate(rate_func=there_and_back).scale(1.02)])
