"""Scene 04 — Honey versus water. A 3D laboratory view shows matching tilted
trays with a blue pool of water and an amber pool of honey behind their gates.
After a prediction and countdown, both gates lift. Water spreads into a
thin sheet and reaches the foot while honey retains a thicker, rounded front.
A caption says that honey is sped up for visibility. Green arrows show gravity
pulling on both. The screen clears for a stack of seven thin
liquid layers; the top is pushed and the stack shears into a slanted deck,
each layer's gold arrow longer than the one below: "shear". Side by side, a
water deck and a honey deck get the same push for the same time: the water
shears far, the honey hardly at all. Chips name viscosity μ and "honey ≈
7000 × water". Finally two neighbouring layers, enlarged: the fast one on
top, the slow one below, orange arrows carrying momentum down between them,
a green arrow pulling the slow layer forward and another holding the fast
one back: "drag = momentum transfer".
"""

from manim_scenes.lesson_flow import *

SL = pm.SLOPE
ANGLE = SL.angle_deg * DEGREES
DOWN_SLOPE = np.array([np.cos(ANGLE), -np.sin(ANGLE), 0])
SURFACE_NORMAL = np.array([np.sin(ANGLE), np.cos(ANGLE), 0])
TOPS = {"water": np.array([-6.45, 1.43, 0]), "honey": np.array([0.53, 1.43, 0])}
RUN = 5.85
GATE_AT = 1.14
HONEY_SHOWN = 0.08            # the honey's share of the slope in the picture (really far less)


class Scene04Honey(Scene):
    def construct(self) -> None:
        play_scene(self)


def along(top, d: float) -> np.ndarray:
    return top + d * DOWN_SLOPE


def tray(top: np.ndarray, lift: Knob, accent: str):
    """A metal chute with raised side rails, a support wedge and a shared release cue."""
    pose = mu.rotation_z(-ANGLE)
    middle = along(top, RUN / 2)
    high, low = (along(top, d) - SURFACE_NORMAL * 0.20 for d in (-0.08, RUN + 0.02))
    verts, faces = prism([high[:2], low[:2], (low[0], -1.34), (high[0], -1.34)], 0.84)
    support = Solid(verts, faces, "#274961", edge="#37576C")
    base = Block([middle[0], -1.42, 0], (RUN * np.cos(ANGLE) + 0.55, 0.16, 2.66), "#355269")
    surface = Block(middle - SURFACE_NORMAL * 0.105, (RUN + 0.20, 0.21, 2.09),
                    "#66899E", pose=lambda: pose)
    rails = [Block(middle + [0, 0.09, z], (RUN + 0.20, 0.19, 0.14), "#64899E", pose=lambda: pose)
             for z in (-1.02, 1.02)]
    rails[1].bias = 1.6
    gate = Block(lambda: along(top, GATE_AT) + UP * (0.18 + lift()),
                 (0.11, 0.40, 1.95), accent, edge=cfg.WHITE)
    gate.bias = 2.5
    return [base, support, surface, *rails], gate


def liquid_surface(top: np.ndarray, front: Knob, color: str, thickness: float) -> list[Curve]:
    """Layered contours follow the liquid as it spreads and thins down the slope."""
    angles = np.linspace(0, TAU, 65)
    along_outline, side_outline = np.cos(angles), np.sin(angles)

    def contour(inset: float, height: float):
        lead = front()
        travel = (lead - GATE_AT) / (RUN - GATE_AT)
        tail = 0.08 + 2.05 * travel ** 1.7
        half = (lead - tail) / 2
        distance = tail + half + half * inset * along_outline
        width = 0.95 - 0.31 * travel
        edge_ripple = 1.0 + 0.09 * travel * np.sin(3 * angles + 1.4 * travel)
        z = width * inset * side_outline * (1.0 - 0.20 * travel * along_outline) * edge_ripple
        rise = height * (0.044 + thickness / (1 + 3.6 * travel))
        return (top + np.outer(distance, DOWN_SLOPE) + np.outer(z, OUT)
                + rise * (0.35 + 0.65 * np.abs(side_outline))[:, None] * SURFACE_NORMAL)

    surfaces = []
    for k, (inset, height, paint_color, alpha) in enumerate((
        (1.00, 0.30, mu.shade(color, 0.66), 0.96),
        (0.93, 0.70, color, 0.92),
        (0.71, 0.96, mu.mix(color, cfg.WHITE, 0.25), 0.72),
    )):
        surfaces.append(Curve(lambda i=inset, h=height: contour(i, h), paint_color,
                              fill=paint_color, fill_opacity=alpha, width=1.5, glow=False,
                              opacity=0.78, bias=1.2 + k * 0.1))
    reflection = Curve(lambda: contour(0.65, 1.14)[34:55], mu.mix(color, cfg.WHITE, 0.76),
                       width=2.8, opacity=0.9, glow=False, bias=1.54)
    return [*surfaces, reflection]


def deck(center, color: str, shear: Callable[[], float], layers: int = 7, width: float = 3.4, height: float = 2.6,
         arrows: bool = True) -> VGroup:
    """A stack of thin liquid layers; ``shear()`` is the top layer's offset."""
    h = height / layers
    center = np.asarray(center, dtype=float)

    def build():
        g = VGroup()
        for k in range(layers):
            frac = (k + 0.5) / layers
            x = shear() * frac
            g.add(Rectangle(width=width, height=h * 0.86, stroke_color=mu.mix(color, cfg.WHITE, 0.3), stroke_width=1.5,
                            fill_color=color, fill_opacity=0.55).move_to(center + [x, -height / 2 + h * (k + 0.5), 0]))
            if arrows and shear() * frac > 0.12:
                y = center[1] - height / 2 + h * (k + 0.5)
                left = center[0] + width / 2 + 0.25
                g.add(Arrow([left, y, 0], [left + shear() * frac, y, 0], buff=0, color=cfg.VEL, stroke_width=6,
                            max_tip_length_to_length_ratio=0.4, tip_length=0.18))
        return g
    return live(VGroup(), build)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Honey versus water")

    # Two identical trays release the liquids together.
    stage = Stage(at=[0, 0.35, 0], yaw=0.20, pitch=0.45, distance=35)
    floor = Grid([0, -1.51, 0], RIGHT, OUT, (-7.15, 7.15), (-2.4, 2.4), step=0.8, opacity=0.31)
    stage.add_body(floor)
    fronts = (Knob(GATE_AT), Knob(GATE_AT))
    lift = Knob(0.0)
    gates, pulls = [], []
    names = VGroup()
    fluids = (("water", cfg.WATER_FILL, 0.20), ("honey", cfg.HONEY_FILL, 0.36))
    for x, front, (name, color, thickness) in zip((-3.55, 3.55), fronts, fluids):
        top = TOPS[name]
        ramp, gate = tray(top, lift, color)
        stage.add_body(*ramp, *liquid_surface(top, front, color, thickness), gate)
        gates.append(gate)
        anchor = along(top, 2.8) + IN * 0.64
        pull = Vector(anchor + UP * 1.06, anchor + UP * 0.19, cfg.BAL, width=0.11, tip=0.27)
        pull.presence = 0
        stage.add_overlay(pull)
        pulls.append(pull)
        names.add(txt(name.title(), cfg.FONT["section"], color).move_to([x, 2.43, 0]))

    show(scene, stage, 0.9, FadeIn(names, shift=UP * 0.12))
    ask = txt("Which reaches the bottom first?", cfg.FONT["body"], cfg.ANCHOR).move_to([-0.8, -2.9, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), *stage.turn(yaw=0.04, pitch=0.50), run_time=2.3)
    cue(scene, t, beat_time(scene, 1) - 3.08)
    countdown(scene, [5.6, -2.9, 0], 3)

    # Water spreads and reaches the end while the honey front only advances a little.
    beat(scene, t, 1)
    scene.play(lift.to(stage, 0.52), FadeOut(ask), run_time=0.4)
    scene.play(*[stage.fade(gate, 0.0) for gate in gates], run_time=0.22)
    fw, fh = fronts
    scene.play(fw.to(stage, RUN), fh.to(stage, GATE_AT + RUN * HONEY_SHOWN),
               *stage.turn(yaw=-0.08, pitch=0.43), run_time=2.7, rate_func=linear)
    note = txt("Honey sped up for visibility", cfg.FONT["tiny"], cfg.MUTED).move_to([3.55, -2.02, 0])
    scene.play(FadeIn(note), run_time=0.55)
    g_tag = txt("gravity pulls on both", cfg.FONT["body"], cfg.BAL).move_to([-0.8, -2.9, 0])
    scene.play(*[stage.fade(pull, 1.0) for pull in pulls], FadeIn(g_tag), run_time=0.8)
    inside = txt("the difference is inside the liquid", cfg.FONT["body"], cfg.WHITE).move_to([-0.8, -2.9, 0])
    play_in(scene, t, 2, fade_through(g_tag, inside), run_time=0.9)

    # --- 2. layers slide: shear ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, FadeOut(names), FadeOut(note), FadeOut(inside))
    holder = VMobject()
    push = Knob(0.0)
    stack = deck([-1.6, 0.2, 0], cfg.WATER_FILL, push, width=4.2, height=3.2)
    scene.add(holder, stack)
    scene.play(FadeIn(VGroup()), run_time=0.4)
    scene.wait(0.8)
    hand = VecArrow([-6.4, 2.0, 0], [-4.4, 2.0, 0], cfg.BAL, width=0.1, live=False)
    scene.play(FadeIn(hand, shift=RIGHT * 0.2), run_time=0.6)
    scene.play(push.to(holder, 2.4), run_time=2.6)
    shear_name = result_label("shear: layers sliding past each other", cfg.VEL, cfg.FONT["body"]).move_to([0, -2.8, 0])
    play_in(scene, t, 3, FadeIn(shear_name, shift=UP * 0.1), run_time=0.8)

    # --- 3. same push: water shears far, honey hardly --------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    stack.clear_updaters()
    scene.play(FadeOut(VGroup(stack, hand, shear_name)), run_time=0.6)
    pw, ph = Knob(0.0), Knob(0.0)
    left = deck([-4.6, 0.6, 0], cfg.WATER_FILL, pw, width=2.6, height=2.4)
    right = deck([2.0, 0.6, 0], cfg.HONEY_FILL, ph, width=2.6, height=2.4)
    tags = VGroup(txt("water", cfg.FONT["body"], cfg.WATER_FILL).move_to([-4.6, 2.3, 0]),
                  txt("honey", cfg.FONT["body"], cfg.HONEY_FILL).move_to([2.0, 2.3, 0]))
    scene.add(left, right)
    scene.play(FadeIn(tags), run_time=0.6)
    same = txt("same push, same time", cfg.FONT["small"], cfg.BAL).move_to([-1.3, -1.25, 0])
    scene.play(FadeIn(same), run_time=0.5)
    scene.play(pw.to(holder, 2.6), ph.to(holder, 2.6 / 8), run_time=2.4)
    mu_chip = chip("viscosity μ: resistance to shear", cfg.VISC, cfg.FONT["body"]).move_to([0, -2.3, 0])
    ratio_chip = eq(rf"\mu_{{\text{{honey}}}} \approx {grouped(pm.HONEY.mu / pm.WATER.mu)}\,\mu_{{\text{{water}}}}",
                    cfg.FONT["body"], cfg.VISC).move_to([0, -3.25, 0])
    scene.play(FadeIn(mu_chip, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 4, FadeIn(ratio_chip, shift=UP * 0.1), run_time=0.7)

    # --- 4. drag is momentum transfer -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (left, right):
        m.clear_updaters()
    clear(scene, run_time=0.6)
    fast = Rectangle(width=7.0, height=1.2, stroke_color=cfg.WHITE, stroke_width=1.5, fill_color=cfg.LIQUID_FILL,
                     fill_opacity=0.75).move_to([-1.5, 1.2, 0])
    slow = fast.copy().move_to([-1.5, -0.25, 0])
    v_fast = VecArrow(fast.get_left() + RIGHT * 0.5, fast.get_left() + RIGHT * 5.0, cfg.VEL, width=0.1, live=False)
    v_slow = VecArrow(slow.get_left() + RIGHT * 0.5, slow.get_left() + RIGHT * 2.0, cfg.VEL, width=0.1, live=False)
    tag_f = txt("fast layer", cfg.FONT["small"], cfg.WHITE).next_to(fast, UP, buff=0.18).align_to(fast, LEFT)
    tag_s = txt("slow layer", cfg.FONT["small"], cfg.WHITE).next_to(slow, DOWN, buff=0.18).align_to(slow, LEFT)
    scene.play(FadeIn(fast), FadeIn(slow), FadeIn(tag_f), FadeIn(tag_s), run_time=0.7)
    scene.play(FadeIn(v_fast, shift=RIGHT * 0.2), FadeIn(v_slow, shift=RIGHT * 0.2), run_time=0.7)
    flux = VGroup(*[VecArrow([x, 0.95, 0], [x, 0.05, 0], cfg.FLUX, width=0.1, tip_len=0.26, live=False)
                    for x in (-3.6, -1.5, 0.6)])
    scene.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.2) for f in flux], lag_ratio=0.3), run_time=1.2)
    forward = VecArrow([3.2, -0.25, 0], [4.8, -0.25, 0], cfg.BAL, width=0.1, live=False)
    back = VecArrow([4.8, 1.2, 0], [3.2, 1.2, 0], cfg.BAL, width=0.1, live=False)
    f_tag = txt("pulled forward", cfg.FONT["small"], cfg.BAL).next_to(forward, DOWN, buff=0.15)
    b_tag = txt("held back", cfg.FONT["small"], cfg.BAL).next_to(back, UP, buff=0.15)
    scene.play(FadeIn(forward, shift=RIGHT * 0.15), FadeIn(f_tag), run_time=0.7)
    scene.play(FadeIn(back, shift=LEFT * 0.15), FadeIn(b_tag), run_time=0.7)
    key = boxed(txt("drag = momentum transfer", cfg.FONT["section"], cfg.FLUX), cfg.FLUX).move_to([0, -2.6, 0])
    scene.play(FadeIn(key, scale=1.05), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(flux, color=cfg.FLUX, scale_factor=1.06)])
