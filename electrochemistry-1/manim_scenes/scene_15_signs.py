"""Scene 15 — Is the anode positive or negative?

A gold question, "Is the anode + or −?", with two big buttons and a countdown.
Two flat cell diagrams side by side, one at a time. Galvanic (left): zinc
anode and copper cathode in their beakers, a bulb on the wire, gold electrons
flowing anode → cathode; sign badges anode "−", cathode "+" (``pm.SIGNS``).
Electrolytic (right): a battery symbol on the wire, its long "+" plate wired to
the anode and its "−" plate to the cathode; badges anode "+", cathode "−",
electrons pulled out of the anode and pushed into the cathode. The signs flip
(the badges pulse rose) but a table underneath holds still: anode — oxidation,
cathode — reduction (``pm.REACTION``), "always". A phone (``PhoneMini``) runs
down while one electrode reads "anode (oxidation)", then charges while the
same electrode reads "cathode (reduction)": "the name follows the reaction".
Last: "① which reaction? ② which cell?" and the hook chip "An Ox · Red Cat:
Anode Oxidation · Reduction Cathode".
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import device_plate


class Scene15Signs(Scene):
    def construct(self) -> None:
        play_scene(self)


def sign_badge(sign: str) -> VGroup:
    color = cfg.PLUS if sign == "+" else cfg.MINUS
    ring = Circle(radius=0.32, stroke_color=color, stroke_width=5, fill_color=cfg.PANEL_2, fill_opacity=1)
    mark = charge_mark(sign, 44).move_to(ring)
    return VGroup(ring, mark)


def mini_cell(kind: str, at) -> Group:
    """A flat two-beaker cell; ``kind`` "galvanic" (bulb) or "electrolytic" (battery symbol)."""
    origin = np.asarray(at, dtype=float)
    parts = VGroup()
    xs = (-1.3, 1.3)
    liquids = (cfg.LIQUID_ZN, cfg.LIQUID_CU) if kind == "galvanic" else (cfg.LIQUID, cfg.LIQUID)
    metals = (cfg.ZINC, cfg.COPPER) if kind == "galvanic" else (cfg.STEEL, cfg.STEEL)
    for x, liq in zip(xs, liquids):
        glass = VGroup(Line([x - 0.85, 0.3, 0], [x - 0.85, -1.3, 0]), Line([x - 0.85, -1.3, 0], [x + 0.85, -1.3, 0]),
                       Line([x + 0.85, -1.3, 0], [x + 0.85, 0.3, 0])).set_stroke(cfg.GLASS, 4, 0.9)
        water = Rectangle(width=1.65, height=1.2, stroke_width=0, fill_color=liq, fill_opacity=0.45).move_to([x, -0.68, 0])
        parts.add(water, glass)
    rods = VGroup(*[Rectangle(width=0.3, height=1.7, stroke_width=0, fill_color=m, fill_opacity=1).move_to([x, -0.3, 0])
                    for x, m in zip(xs, metals)])
    bridge = VMobject(stroke_color=cfg.BRIDGE, stroke_width=14, stroke_opacity=0.5).set_points_smoothly(
        [[-0.65, -0.9, 0], [-0.6, 0.15, 0], [0.0, 0.4, 0], [0.6, 0.15, 0], [0.65, -0.9, 0]])
    top = 1.3
    wire = VMobject(stroke_color=cfg.WIRE, stroke_width=6).set_points_as_corners(
        [[xs[0], 0.55, 0], [xs[0], top, 0], [xs[1], top, 0], [xs[1], 0.55, 0]])
    if kind == "galvanic":
        device = device_plate("bulb", [0, top + 0.50, 0], 1.24, powered=True)
        arrow_start, arrow_end, arrow_y = -0.63, 0.89, top - 0.36
    else:
        gap = Rectangle(width=0.7, height=0.3, stroke_width=0, fill_color=cfg.BG, fill_opacity=1).move_to([0, top, 0])
        device = VGroup(gap, battery_symbol([0, top, 0]))
        arrow_start, arrow_end, arrow_y = -1.32, -0.48, top + 0.26
    arrow = Arrow([arrow_start, arrow_y, 0], [arrow_end, arrow_y, 0], buff=0, color=cfg.ELECTRON, stroke_width=6,
                  max_tip_length_to_length_ratio=0.2)
    e_t = eq(r"e^-", cfg.FONT["small"], cfg.ELECTRON).next_to(arrow, LEFT, buff=0.12)
    names = VGroup(txt("anode", cfg.FONT["small"], cfg.OXIDATION).move_to([xs[0], -1.75, 0]),
                   txt("cathode", cfg.FONT["small"], cfg.REDUCTION).move_to([xs[1], -1.75, 0]))
    badges = VGroup(sign_badge(pm.SIGNS[(kind, "anode")]).move_to([xs[0] - 1.25, 0.15, 0]),
                    sign_badge(pm.SIGNS[(kind, "cathode")]).move_to([xs[1] + 1.25, 0.15, 0]))
    title = txt(kind, cfg.FONT["body"], cfg.ELECTRON if kind == "galvanic" else cfg.GOLD).move_to([0, top + 1.45, 0])
    cell = Group(parts, bridge, rods, wire, device, arrow, e_t, names, badges, title).scale(1.15, about_point=ORIGIN)
    cell.shift(origin)
    cell.badges, cell.names, cell.arrow, cell.title, cell.device = badges, names, arrow, title, device
    cell.e_tag = e_t
    return cell


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15")

    # --- 0. guess -------------------------------------------------------------------------------------------------------------
    ask = lines("Is the anode", "positive or negative?", color=cfg.GOLD, size=cfg.FONT["title"]).move_to([0, 1.2, 0])
    buttons = VGroup(sign_badge("+").scale(1.8), sign_badge("-").scale(1.8)).arrange(RIGHT, buff=1.6).move_to([0, -1.4, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=1.4)
    scene.play(LaggedStart(*[FadeIn(b, scale=0.7) for b in buttons], lag_ratio=0.3), run_time=0.8)
    countdown(scene, [0.0, -3.0, 0], 3)
    beat(scene, t, 1)

    # --- 1. galvanic: anode −, cathode + ---------------------------------------------------------------------------------------
    scene.play(FadeOut(ask), FadeOut(buttons), run_time=0.5)
    gal = mini_cell("galvanic", [-3.95, 0.3, 0])
    scene.play(FadeIn(Group(*(m for m in gal if m not in (gal.badges, gal.arrow, gal.e_tag))), shift=UP * 0.1), run_time=0.9)
    scene.play(GrowArrow(gal.arrow), FadeIn(gal.e_tag), run_time=0.6)
    scene.play(FadeIn(gal.badges[0], scale=1.3), run_time=0.5)
    scene.wait(0.6)
    play_in(scene, t, 2, FadeIn(gal.badges[1], scale=1.3), run_time=0.5)

    # --- 2. electrolytic: anode +, cathode − -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    ely = mini_cell("electrolytic", [3.95, 0.3, 0])
    scene.play(FadeIn(Group(*(m for m in ely if m not in (ely.badges, ely.arrow, ely.e_tag))), shift=UP * 0.1), run_time=0.9)
    pulls = note("+ terminal pulls e⁻ out", cfg.PLUS).move_to([3.9, -2.75, 0])
    scene.play(GrowArrow(ely.arrow), FadeIn(ely.e_tag), FadeIn(ely.badges[0], scale=1.3), FadeIn(pulls), run_time=0.8)
    scene.wait(0.6)
    play_in(scene, t, 3, FadeIn(ely.badges[1], scale=1.3), run_time=0.5)

    # --- 3. signs flip; definitions never change -------------------------------------------------------------------------------
    beat(scene, t, 3)
    flip = chip("the signs flip", cfg.VOLTAGE, cfg.FONT["body"]).move_to([0, 3.15, 0])
    scene.play(FadeOut(pulls), FadeIn(flip, shift=DOWN * 0.1), *[Indicate(b, color=cfg.VOLTAGE, scale_factor=1.25)
                                                                 for b in (*gal.badges, *ely.badges)], run_time=1.0)
    always = VGroup(VGroup(txt("anode", cfg.FONT["body"], cfg.OXIDATION), txt("=", cfg.FONT["body"], cfg.WHITE),
                           txt(pm.REACTION["anode"], cfg.FONT["body"], cfg.OXIDATION)).arrange(RIGHT, buff=0.3),
                    VGroup(txt("cathode", cfg.FONT["body"], cfg.REDUCTION), txt("=", cfg.FONT["body"], cfg.WHITE),
                           txt(pm.REACTION["cathode"], cfg.FONT["body"], cfg.REDUCTION)).arrange(RIGHT, buff=0.3))
    always.arrange(DOWN, buff=0.25).move_to([0, -2.8, 0])
    frame = boxed(always, cfg.RESULT)
    tag = txt("always", cfg.FONT["small"], cfg.RESULT).next_to(frame, LEFT, buff=0.3)
    scene.play(FadeIn(always, shift=UP * 0.1), run_time=0.8)
    scene.play(Create(frame), FadeIn(tag), run_time=0.6)
    play_in(scene, t, 4, Indicate(always, color=cfg.RESULT, scale_factor=1.04), run_time=0.8)

    # --- 4. your phone: same electrode, two names ------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(Group(gal, ely, flip, always, frame, tag)), run_time=0.6)
    level = ValueTracker(0.9)
    phone = PhoneMini(level.get_value, at=[-3.2, -0.2, 0])
    elec = txt("one electrode:", cfg.FONT["body"], cfg.WHITE).move_to([2.6, 1.2, 0])
    use = txt("using → anode (oxidation)", cfg.FONT["body"], cfg.OXIDATION).move_to([2.6, 0.1, 0])
    charge = txt("charging → cathode (reduction)", cfg.FONT["body"], cfg.REDUCTION).move_to([2.6, 0.1, 0])
    scene.play(FadeIn(phone), FadeIn(elec), run_time=0.7)
    scene.play(FadeIn(use), level.animate(rate_func=linear).set_value(0.35), run_time=2.4)
    scene.play(FadeOut(use), run_time=0.3)
    scene.play(FadeIn(charge), level.animate(rate_func=linear).set_value(0.9), run_time=2.4)
    follows = chip("the name follows the reaction", cfg.GOLD, cfg.FONT["body"]).move_to([2.6, -1.4, 0])
    play_in(scene, t, 5, FadeIn(follows, shift=UP * 0.1), run_time=0.6)

    # --- 5. the recipe and the memory hook -------------------------------------------------------------------------------------
    beat(scene, t, 5)
    phone.fill.clear_updaters()
    scene.play(FadeOut(VGroup(phone, elec, charge, follows)), run_time=0.5)
    steps = VGroup(txt("① which reaction happens here?", cfg.FONT["body"], cfg.WHITE),
                   txt("② which kind of cell is it?", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.4,
                                                                                         aligned_edge=LEFT)
    steps.move_to([0, 1.5, 0])
    no_sign = note("not the sign first", cfg.MUTED).next_to(steps, UP, buff=0.35)
    scene.play(FadeIn(steps[0], shift=RIGHT * 0.1), FadeIn(no_sign), run_time=0.6)
    scene.play(FadeIn(steps[1], shift=RIGHT * 0.1), run_time=0.6)
    hook = VGroup(result_label("An Ox · Red Cat", cfg.GOLD, cfg.FONT["title"]),
                  txt("Anode Oxidation · Reduction Cathode", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3)
    hook.move_to([0, -1.5, 0])
    scene.play(FadeIn(hook, scale=1.04), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(hook[0], color=cfg.GOLD, scale_factor=1.05)])
