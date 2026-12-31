"""Four compact vector illustrations of inputs, with short demonstration motions."""

from manim_scenes.common import *


def _clock():
    color = cfg.LAYER[0]
    dial = VGroup(halo(.95, color, peak_opacity=.08),
                  Circle(.74, color="#718B9F", stroke_width=5, fill_color="#102E41", fill_opacity=1),
                  Circle(.68, color=color, stroke_width=1.5, stroke_opacity=.6))
    for i in range(12):
        v = np.array([np.sin(i * TAU / 12), np.cos(i * TAU / 12), 0])
        dial.add(Line(v * .58, v * .64, color=cfg.WHITE, stroke_width=2))
    hour = Line(ORIGIN, [-.27, .16, 0], color=cfg.WHITE, stroke_width=6)
    minute = Line(ORIGIN, [0, .51, 0], color=color, stroke_width=4)
    pivot = bead(ORIGIN, cfg.WHITE, .06)
    graphic = VGroup(dial, hour, minute, pivot)

    def motion():
        return [Rotate(minute, -PI / 2, about_point=pivot.get_center(), rate_func=smooth),
                Rotate(hour, -PI / 24, about_point=pivot.get_center(), rate_func=smooth)]
    return graphic, motion


def _temperature():
    color = cfg.ENERGY
    tube = RoundedRectangle(width=.34, height=1.35, corner_radius=.16, stroke_color="#B9D7E5",
                            stroke_width=2.5, fill_color="#193C50", fill_opacity=.8).move_to([-.14, .15, 0])
    liquid = Line([-.14, -.48, 0], [-.14, .25, 0], color=color, stroke_width=8)
    bulb = bead([-.14, -.61, 0], color, .25, glow=.2)
    shine = Line([-.23, -.3, 0], [-.23, .62, 0], color=cfg.WHITE, stroke_width=1.3, stroke_opacity=.55)
    ticks = VGroup(*[Line([.14, y, 0], [.32 if i % 2 == 0 else .25, y, 0], color=cfg.MUTED,
                         stroke_width=2) for i, y in enumerate(np.linspace(-.4, .65, 8))])
    graphic = VGroup(tube, liquid, bulb, shine, ticks)
    high = False

    def motion():
        nonlocal high
        high = not high
        base = bulb.get_center()
        end = base + UP * (1.24 if high else .73)
        target = Line(base + UP * .13, end, color=color, stroke_width=8)
        return [Transform(liquid, target, rate_func=smooth)]
    return graphic, motion


def _sound():
    color = cfg.LAYER[1]
    cabinet = RoundedRectangle(width=.64, height=1.25, corner_radius=.09, stroke_color="#8AA2B5",
                               stroke_width=2, fill_color="#18374B", fill_opacity=1).move_to([-.85, 0, 0])
    side = Polygon([-.53, -.625, 0], [-.38, -.48, 0], [-.38, .77, 0], [-.53, .625, 0],
                   stroke_width=0, fill_color="#36556B", fill_opacity=1)
    cone = VGroup(Circle(.23, color="#7897AF", stroke_width=2, fill_color="#061C2B", fill_opacity=1),
                  Circle(.14, color=color, stroke_width=2), bead(ORIGIN, "#7994AC", .07)).move_to([-.85, -.19, 0])
    tweeter = Circle(.10, color="#A8C6D9", stroke_width=2, fill_color="#061C2B", fill_opacity=1).move_to([-.85, .32, 0])
    origin = VectorizedPoint(ORIGIN)

    def waveform(phase):
        xs = np.linspace(-.15, 1.17, 100)
        ys = .29 * np.sin(3 * TAU * (xs + .15) / 1.32 + phase) * np.sin(PI * (xs + .15) / 1.32) ** .65
        points = np.column_stack([xs, ys, np.zeros_like(xs)]) + origin.get_center()
        wave = VMobject(stroke_color=color, stroke_width=3.5).set_points_as_corners(points)
        return wave

    wave = waveform(0)
    baseline = Line([-.16, 0, 0], [1.18, 0, 0], color=color, stroke_width=1, stroke_opacity=.2)
    graphic = VGroup(origin, side, cabinet, cone, tweeter, baseline, wave)
    phase = 0.0

    def motion():
        nonlocal phase
        phase += PI
        return [Transform(wave, waveform(phase), rate_func=smooth)]
    return graphic, motion


def _ai_setting():
    color = cfg.LOSS
    nodes = [[np.array([x, y, 0]) for y in ys] for x, ys in
             [(-.83, (-.1, .34, .78)), (0, (.05, .63)), (.83, (.34,))]]
    edges = VGroup(*[Line(a, b, color=color, stroke_width=1.5, stroke_opacity=.4)
                     for left, right in zip(nodes, nodes[1:]) for a in left for b in right])
    neurons = VGroup(*[bead(p, color, .085, glow=.15) for layer in nodes for p in layer])
    rail = Line([-.86, -.63, 0], [.86, -.63, 0], color="#6A879C", stroke_width=4)
    for x in (-.86, 0, .86):
        rail.add(Line([x, -.71, 0], [x, -.55, 0], color="#6A879C", stroke_width=1.5))
    knob = bead([-.36, -.63, 0], color, .125, glow=.25)
    graphic = VGroup(edges, neurons, rail, knob)
    right = False

    def motion():
        nonlocal right
        right = not right
        target = rail.get_center() + RIGHT * (.4 if right else -.36)
        return [knob.animate(rate_func=smooth).move_to(target),
                Indicate(neurons, color=color, scale_factor=1.08)]
    return graphic, motion


def input_examples():
    """Four equally spaced illustrations; motion callbacks use their placed geometry."""
    examples = []
    specs = [(_clock, "time", cfg.LAYER[0]), (_temperature, "temperature", cfg.ENERGY),
             (_sound, "sound", cfg.LAYER[1]), (_ai_setting, "AI setting", cfg.LOSS)]
    for x, (factory, caption, color) in zip((-5.4, -1.8, 1.8, 5.4), specs):
        graphic, motion = factory()
        graphic.move_to([x, -1.65, 0])
        graphic.keep_in_frame = True
        label = txt(caption, cfg.FONT["tiny"], color).move_to([x, -2.95, 0])
        examples.append((VGroup(graphic, label), motion))
    return examples
