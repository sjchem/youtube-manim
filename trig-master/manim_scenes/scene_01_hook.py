"""Scene 01 — a new 3D laboratory opening: one turn writes a wave.
A brass-rimmed metal rotor stands on a shaded pedestal. The camera moves
from a close three-quarter view to a glass recording panel. A gold marker
turns at constant angular speed; its height is carried to the panel, where
one full turn traces one sine period. The camera aligns front-on for this
comparison, then the rotor stops at 60° and a right triangle lights up on
its face. A shaded pendulum records its small-angle oscillation, then a
pulsing 3D heart model accompanies a repeating, non-sinusoidal ECG trace.
A restrained Data Alchemist / Trigonometry title follows these examples. The
last shot isolates a turning ray, leading directly into the angle lesson.
True 3D coordinates, perspective, shaded materials and depth sorting use
the existing Stage renderer, so this also works inside the 2D FullVideo.
"""
from __future__ import annotations

import numpy as np
from manim import *

import config as cfg
from narration import SCRIPT
from manim_scenes.common import beat, beat_time, end_scene, finish, prepare_scene, start
from manim_scenes.opening_examples import HeartbeatRig, PendulumRig
from manim_scenes.stage3d import Ball, Block, Curve, Disc, Drum, Grid, Halo, Hoop, Rod, Segment, Stage, Tag

ROTOR_CENTER = np.array([-3.6, 0.15, 0.0])
ROTOR_RADIUS = 1.6
FRONT = 0.36
GRAPH_START = 0.2
GRAPH_WIDTH = 5.9


def marker_point(theta: float) -> np.ndarray:
    return ROTOR_CENTER + [ROTOR_RADIUS * np.cos(theta), ROTOR_RADIUS * np.sin(theta), FRONT]


def recording_point(theta: float) -> np.ndarray:
    return np.array([GRAPH_START + GRAPH_WIDTH * theta / TAU,
                     ROTOR_CENTER[1] + ROTOR_RADIUS * np.sin(theta), FRONT])


def triangle_points(theta: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    origin = ROTOR_CENTER + [0, 0, FRONT + 0.04]
    tip = marker_point(theta) + [0, 0, 0.04]
    foot = np.array([tip[0], origin[1], tip[2]])
    return origin, foot, tip


def label(words: str, size: int = 34, color: str = cfg.WHITE) -> Text:
    return Text(words, font=cfg.FONT_FAMILY, font_size=size, color=color, weight=BOLD)


class RotorRig:
    """The physical exhibit and its recording geometry share one 3D coordinate system."""
    def __init__(self) -> None:
        self.phase = ValueTracker(0.0)
        self.recorded = ValueTracker(0.0)
        self.stage = Stage(at=[2.0, -0.25, 0], zoom=1.27, yaw=-0.42, pitch=0.18, distance=28)
        self.groups: dict[str, list] = {'screen': [], 'transfer': [], 'trace': [], 'triangle': []}
        self.amounts = {name: 0.0 for name in self.groups}
        bodies = []
        c, r = ROTOR_CENTER, ROTOR_RADIUS
        # A floor, soft contact shadow and machined base make the object sit in a space.
        bodies += [Grid([0, -2.45, 0], RIGHT, OUT, (-7, 7), (-3, 3), step=1, major=2,
                        color='#24506A', opacity=0.17, width=0.8),
                   Disc([c[0], -2.43, 0], 2.45, '#000710', opacity=0.55, soft=True, bias=-100),
                   Block([c[0], -2.23, 0], [4.1, 0.28, 2.2], '#173D56', edge='#4C738A'),
                   Block([c[0], -2.05, 0], [3.9, 0.07, 2.05], '#7192A3'),
                   Block([c[0], -1.02, -0.6], [0.72, 2.05, 0.7], '#7490A2', edge='#A9C3D0'),
                   Drum(c + [0, 0, -0.43], 0.28, 0.75, '#9CB7C6', axis=OUT, stripe='#9CB7C6'),
                   Drum(c, r, 0.14, '#24465C', axis=OUT, spin=self.phase.get_value,
                        stripe='#24465C', rim='#91A6AF'),
                   Hoop(c + [0, 0, 0.17], r, '#C7A261', axis=OUT, width=10, stripes=2, stripe='#F5D99A'),
                   Hoop(c + [0, 0, 0.19], r * 0.90, '#6F8C9C', axis=OUT, width=2.2, stripes=2, stripe='#6F8C9C'),
                   Drum(c + [0, 0, 0.23], 0.24, 0.1, '#B3C9D2', axis=OUT, stripe='#B3C9D2')]
        hub = Ball(c + [0, 0, FRONT], 0.08, cfg.WHITE, layers=12)
        pin = Ball(lambda: marker_point(self.phase.get_value()), 0.125, cfg.GOLD, layers=20)
        bodies += [Rod(hub, pin, width=9, dark='#526A79', light='#E6F0EE'), hub,
                   Drum(lambda: marker_point(self.phase.get_value()) - [0, 0, 0.04], 0.115, 0.08,
                        '#CAA356', axis=OUT, stripe='#CAA356'), pin, Halo(pin, cfg.GOLD, reach=2.1, peak=0.08)]
        # The panel is glass with a metal frame, rather than a floating flat graph.
        panel = Grid([3.15, c[1], FRONT], RIGHT, UP, (-3.05, 3.05), (-1.9, 1.9),
                     step=0.5, major=2, color='#3A7793', width=0.8, opacity=0.23,
                     fill='#0E3850', fill_opacity=0.32, bias=-0.02)
        screen = [panel,
                  Block([3.15, -2.33, 0.0], [6.65, 0.14, 1.2], '#1D4054', edge='#7896A5')]
        for x in (0.1, 6.2):
            screen += [Block([x, -2.05, 0], [0.13, 0.55, 0.25], '#7193A5'),
                       Block([x, c[1], FRONT - 0.08], [0.055, 3.95, 0.08], '#6B8898')]
        for y in (c[1] - 1.95, c[1] + 1.95):
            screen.append(Block([3.15, y, FRONT - 0.08], [6.15, 0.055, 0.08], '#6B8898'))
        screen += [Segment([GRAPH_START, c[1], FRONT + 0.015], [6.1, c[1], FRONT + 0.015], cfg.MUTED, 1.8, 0.8),
                   Segment([GRAPH_START, c[1] - 1.75, FRONT + 0.015],
                           [GRAPH_START, c[1] + 1.75, FRONT + 0.015], cfg.MUTED, 1.8, 0.8)]
        self.groups['screen'] = screen
        graph_pin = Ball(lambda: np.array([GRAPH_START + GRAPH_WIDTH * self.recorded.get_value() / TAU,
                                         marker_point(self.phase.get_value())[1], FRONT]),
                         0.08, cfg.CYAN, layers=12)
        self.groups['transfer'] = [graph_pin, Halo(graph_pin, cfg.CYAN, peak=0.07),
                                  Curve(lambda: np.linspace(marker_point(self.phase.get_value()), graph_pin.where(), 36),
                                        cfg.CYAN, width=1.8, glow=False, opacity=0.7, dashed=True)]
        self.groups['trace'] = [Curve(lambda: np.array([recording_point(t) for t in
                                   np.linspace(0, max(0.001, self.recorded.get_value()), 160)]),
                                     cfg.CYAN, width=4.5, glow=True)]
        self.groups['triangle'] = [
            Segment(lambda: triangle_points(self.phase.get_value())[0],
                    lambda: triangle_points(self.phase.get_value())[1], cfg.GREEN, 5, 1),
            Segment(lambda: triangle_points(self.phase.get_value())[1],
                    lambda: triangle_points(self.phase.get_value())[2], cfg.CYAN, 5, 1),
            Segment(lambda: triangle_points(self.phase.get_value())[0],
                    lambda: triangle_points(self.phase.get_value())[2], cfg.WHITE, 3.5, 0.9),
            Curve(lambda: np.array([triangle_points(self.phase.get_value())[0] +
                        [0.42 * np.cos(a), 0.42 * np.sin(a), 0.015] for a in np.linspace(0, PI / 3, 30)]),
                  cfg.GOLD, width=3, glow=False),
            Curve(lambda: np.array([triangle_points(self.phase.get_value())[1] + d for d in
                        ([0, 0.14, 0.015], [-0.14, 0.14, 0.015], [-0.14, 0, 0.015])]),
                  cfg.GOLD, width=2, glow=False)]
        for group in self.groups.values():
            for body in group:
                body.presence = 0.0
                bodies.append(body)
        self.stage.add_body(*bodies)
        self.screen_name = Tag(label('HEIGHT THROUGH TIME', 30, cfg.CYAN), [3.15, 2.6, FRONT])
        self.screen_name.presence = 0.0
        self.groups['screen'].append(self.screen_name)
        theta = Tag(label('θ', 32, cfg.GOLD), c + [0.56, 0.33, FRONT + 0.05])
        theta.presence = 0.0
        self.groups['triangle'].append(theta)
        self.stage.add_overlay(self.screen_name, theta)

    def reveal(self, name: str, target: float = 1.0):
        def set_value(value):
            self.amounts[name] = value
            for part in self.groups[name]:
                part.presence = value
        return self.stage.tween(lambda: self.amounts[name], set_value, target)


def run_to_cue(scene: Scene, started: float, index: int, *animations) -> None:
    """Use the remaining beat for actual motion, ending at least one frame before its cue."""
    fps = float(scene.camera.frame_rate)
    frames = int(np.floor((beat_time(scene, index) - (scene.time - started)) * fps)) - 1
    if frames > 0:
        scene.play(*animations, run_time=frames / fps, rate_func=linear)
    # finish() owns the final frame boundary. Waiting for an unquantized
    # closing cue here can round a subframe hold up to two frames at 15 fps.
    if index < len(SCRIPT[scene._project_scene_key]):
        beat(scene, started, index)


class Scene01Hook(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, '01')
    # The studio backdrop covers the course's bubbles only during this opening.
    studio = Rectangle(width=16.1, height=9.1, stroke_width=0, fill_color=cfg.BG, fill_opacity=1).set_z_index(-5)
    scene.add(studio)
    rig = RotorRig()
    stage, phase = rig.stage, rig.phase
    stage.presence = 0.0
    scene.add(stage)
    hook = VGroup(label('ONE TURN.', 56, cfg.GOLD), label('A WAVE?', 56)).arrange(DOWN, buff=0.22).move_to([3.45, 0.5, 0])
    scene.play(stage.fade(stage, 1.0), FadeIn(hook, shift=UP * 0.15), run_time=1.0)
    run_to_cue(scene, t, 1, phase.animate.set_value(PI / 2))

    # Pull back to reveal the recording panel, then follow height without a trace.
    scene.play(FadeOut(hook), stage.glide([0, -0.1, 0]), stage.zoom_to(0.95),
               *stage.turn(yaw=-0.22, pitch=0.12), run_time=1.2)
    scene.play(rig.reveal('screen'), rig.reveal('transfer'), run_time=0.5)
    run_to_cue(scene, t, 2, phase.animate.set_value(TAU))

    # Equal front-plane depth makes the carry line exactly level in the front view.
    phase.set_value(0.0)
    message = label('ONE TURN  →  ONE WAVE', 34, cfg.GOLD).move_to([0, -3.2, 0])
    scene.play(*stage.turn(yaw=0, pitch=0), rig.reveal('trace'), FadeIn(message), run_time=0.7)
    run_to_cue(scene, t, 3, phase.animate.set_value(TAU), rig.recorded.animate.set_value(TAU))

    scene.play(FadeOut(message), rig.reveal('transfer', 0), run_time=0.4)
    scene.play(phase.animate.set_value(TAU + PI / 3), run_time=0.9)
    scene.play(rig.reveal('triangle'), run_time=0.65)
    run_to_cue(scene, t, 4, stage.zoom_to(1.0))

    connection = label('ANGLE  →  TRIANGLE  →  WAVE', 34, cfg.GOLD).move_to([0, 3.35, 0])
    scene.play(FadeIn(connection), run_time=0.5)
    run_to_cue(scene, t, 5, *stage.turn(yaw=-0.24, pitch=0.15), stage.zoom_to(0.95))

    # Keep the rotor explanation intact. Each real-world example gets the
    # whole frame, with captions outside the models and monitor housing.
    scene.play(FadeOut(connection), stage.fade(stage, 0), run_time=0.45)
    scene.remove(stage)
    pendulum = PendulumRig()
    pendulum.stage.presence = 0
    scene.add(pendulum.stage)
    example_title = label('A PENDULUM', 40, cfg.GOLD).move_to([0, 3.35, 0])
    note = label('SMALL SWINGS', 30).move_to([-3.4, -3.1, 0])
    signal_name = label('ANGLE THROUGH TIME', 30, cfg.CYAN).move_to([2.9, 2.45, 0])
    scene.play(pendulum.stage.fade(pendulum.stage, 1),
               FadeIn(VGroup(example_title, note, signal_name)), run_time=.6)
    run_to_cue(scene, t, 6, pendulum.phase.animate.set_value(2*TAU),
               *pendulum.stage.turn(yaw=.1, pitch=.07))

    scene.play(pendulum.stage.fade(pendulum.stage, 0),
               FadeOut(VGroup(example_title, note, signal_name)), run_time=.4)
    scene.remove(pendulum.stage)
    heartbeat = HeartbeatRig()
    heartbeat.stage.presence = 0
    scene.add(heartbeat.stage)
    example_title = label('YOUR HEART HAS A RHYTHM', 40, cfg.GOLD).move_to([0, 3.35, 0])
    note = label('REPEATING, MORE COMPLEX', 30).move_to([0, -3.1, 0])
    signal_name = label('ELECTRICAL SIGNAL', 30, cfg.GREEN).move_to([2.9, 2.45, 0])
    scene.play(heartbeat.stage.fade(heartbeat.stage, 1),
               FadeIn(VGroup(example_title, note, signal_name)), run_time=.6)
    run_to_cue(scene, t, 7, heartbeat.phase.animate.set_value(2*TAU),
               *heartbeat.stage.turn(yaw=.12, pitch=.08))
    scene.play(heartbeat.stage.fade(heartbeat.stage, 0),
               FadeOut(VGroup(example_title, note, signal_name)), run_time=.4)
    scene.remove(heartbeat.stage)

    # Return to the original rotor as a quiet background for the welcome.
    scene.add(stage)
    brand = label('Data Alchemist', 32, cfg.GOLD)
    title = label('TRIGONOMETRY', 72)
    subtitle = label('THE COMPLETE MASTER CLASS', 32, cfg.CYAN)
    card = VGroup(brand, title, subtitle).arrange(DOWN, buff=0.35).move_to([0, 0.4, 0])
    scene.play(rig.reveal('triangle', 0), stage.fade(rig.screen_name, 0), run_time=0.35)
    scene.play(stage.fade(stage, 0.12), FadeIn(card), run_time=0.65)
    run_to_cue(scene, t, 8, phase.animate.set_value(2 * TAU))

    scope = label("From triangles to Euler’s formula", 34, cfg.CYAN).move_to(subtitle)
    scene.play(FadeOut(subtitle), run_time=0.3)
    scene.play(FadeIn(scope), run_time=0.4)
    run_to_cue(scene, t, 9, phase.animate.set_value(3 * TAU), *stage.turn(yaw=-0.40, pitch=0.18))

    scene.play(stage.fade(stage, 0), FadeOut(VGroup(brand, title, scope)), run_time=0.4)
    origin = np.array([-1.3, -0.8, 0])
    theta = ValueTracker(0.0)
    base = Line(origin, origin + RIGHT * 2.6, color=cfg.MUTED, stroke_width=4)
    ray = always_redraw(lambda: Line(origin, origin + 2.6 * np.array([np.cos(theta.get_value()), np.sin(theta.get_value()), 0]),
                                    color=cfg.GOLD, stroke_width=6))
    arc = always_redraw(lambda: Arc(radius=0.65, start_angle=0, angle=max(0.001, theta.get_value()), arc_center=origin,
                                   color=cfg.GOLD, stroke_width=4))
    begin = label('It begins with a turn.', 42).move_to([0, 2.1, 0])
    scene.play(Create(base), FadeIn(ray), FadeIn(arc), FadeIn(begin), run_time=0.5)
    run_to_cue(scene, t, 10, theta.animate.set_value(PI / 3))
    finish(scene, t)
