"""Two projected-3D exhibits for the opening, before the channel welcome.

The pendulum uses the small-angle model theta = A sin(phase). Its trace is
angle, not vertical bob height. The ECG is an illustrative periodic P–QRS–T
trace, deliberately distinct from a sinusoid; it is not patient data.
"""
from __future__ import annotations

import numpy as np
from manim import OUT, RIGHT, TAU, UP, ValueTracker

import config as cfg
from manim_scenes.stage3d import Ball, Block, Curve, Disc, Drum, Grid, Rod, Segment, Solid, Stage

PIVOT = np.array([-3.5, 1.65, 0.0])
LENGTH = 3.05
AMPLITUDE = 0.20  # radians: small-angle regime, about eleven degrees
TRACE_START = 0.15
TRACE_WIDTH = 5.65


def pendulum_angle(phase: float) -> float:
    return AMPLITUDE * np.sin(phase)


def pendulum_bob(phase: float) -> np.ndarray:
    angle = pendulum_angle(phase)
    return PIVOT + LENGTH * np.array([np.sin(angle), -np.cos(angle), 0.0])


def ecg_signal(cycle):
    """Smooth periodic schematic, with separate P, Q, R, S and T features."""
    u = np.asarray(cycle, dtype=float) % 1.0
    result = np.zeros_like(u)
    # Wrapped Gaussians avoid a seam between successive illustrative beats.
    for location, width, height in ((.17, .035, .12), (.35, .014, -.19),
                                    (.39, .012, 1.0), (.43, .018, -.30),
                                    (.66, .065, .27)):
        delta = (u - location + .5) % 1.0 - .5
        result += height * np.exp(-.5 * (delta / width) ** 2)
    return result


def pulse_scale(cycle: float) -> float:
    delta = (cycle - .39 + .5) % 1.0 - .5
    return 1.0 + .065 * np.exp(-.5 * (delta / .055) ** 2)


def floor_and_base(x: float):
    return [Grid([0, -2.45, 0], RIGHT, OUT, (-7, 7), (-2.5, 2.5), step=1,
                 major=2, color='#24506A', opacity=.15, width=.8),
            Disc([x, -2.43, 0], 1.9, '#000710', opacity=.5, soft=True, bias=-100),
            Block([x, -2.27, 0], [3.3, .24, 1.8], '#173D56', edge='#4C738A'),
            Block([x, -2.12, 0], [3.12, .06, 1.65], '#7192A3')]


def monitor(*, color: str, phase: ValueTracker, waveform):
    """Thick 3D housing, recessed glass and a growing, synchronized trace."""
    front = .42
    bodies = [Block([3.0, .0, -.05], [6.3, 3.75, .7], '#263F53', edge='#8296A6'),
              Block([3, -2.2, -.15], [2.4, .18, 1.25], '#415D70'),
              Block([3, -1.92, -.2], [.4, .6, .5], '#6D8C9C'),
              Grid([3, 0, front], RIGHT, UP, (-2.9, 2.9), (-1.6, 1.6),
                   step=.4, major=2, color='#356478', width=.65, opacity=.24,
                   fill='#04151E', fill_opacity=1, bias=.01),
              Segment([TRACE_START, -.45, front+.02], [5.85, -.45, front+.02], cfg.MUTED, 1.3, .5)]

    def trace_points():
        end = max(.001, phase.get_value())
        # Two complete cycles occupy the panel; dense sampling resolves QRS.
        ts = np.linspace(0, end, 420)
        return np.column_stack([TRACE_START + TRACE_WIDTH * ts / (2 * TAU),
                                -.45 + 1.2 * waveform(ts / TAU),
                                np.full_like(ts, front+.04)])

    # Stage sorts whole bodies, so a partially written curve's depth centroid
    # moves as it grows. Pin screen ink above its opaque glass plane; otherwise
    # a camera turn can make that plane paint over the entire trace.
    ink = Curve(trace_points, color, width=4.0, glow=True, bias=1.0)
    cursor = Ball(lambda: trace_points()[-1], .065, color, layers=10)
    cursor.bias = 1.0
    bodies[-1].bias = .8  # the horizontal guide also belongs on the glass
    bodies += [ink, cursor]
    return bodies


class PendulumRig:
    def __init__(self):
        self.phase = ValueTracker(0)
        self.stage = Stage(at=[0, -.05, 0], zoom=.95, yaw=-.16, pitch=.12, distance=30)
        bodies = floor_and_base(PIVOT[0])
        # The rear frame leaves the swinging rod and polished bob unobstructed.
        bodies += [Block([-3.5, 1.95, -.4], [2.8, .18, 1.0], '#839FAF'),
                   Block([-4.72, -.05, -.6], [.19, 3.95, .25], '#57798D'),
                   Block([-2.28, -.05, -.6], [.19, 3.95, .25], '#57798D'),
                   Drum(PIVOT, .16, .37, '#C7A261', axis=OUT, stripe='#C7A261')]
        pivot = Ball(PIVOT, .08, '#C6D9E1', layers=12)
        bob = Ball(lambda: pendulum_bob(self.phase.get_value()), .32, cfg.GOLD, layers=24)
        bodies += [Rod(pivot, bob, width=6, dark='#697E88', light='#E3EDF0'), pivot, bob,
                   Curve(np.array([PIVOT + LENGTH*np.array([np.sin(a), -np.cos(a), 0])
                                   for a in np.linspace(-AMPLITUDE, AMPLITUDE, 70)]),
                         cfg.GOLD, width=1.5, glow=False, opacity=.35),
                   Segment(PIVOT, PIVOT+[0, -LENGTH, 0], cfg.MUTED, 1.2, .4, dashed=True)]
        bodies += monitor(color=cfg.CYAN, phase=self.phase, waveform=lambda u: np.sin(TAU*u))
        self.stage.add_body(*bodies)


def heart_mesh():
    """An inflated teaching-model heart with real depth and lit surface facets."""
    nu, nv = 32, 12
    vertices = []
    for v in np.linspace(.001, np.pi-.001, nv+1):
        for u in np.linspace(0, TAU, nu, endpoint=False):
            x = 16 * np.sin(u)**3
            y = 13*np.cos(u)-5*np.cos(2*u)-2*np.cos(3*u)-np.cos(4*u)
            vertices.append([.085*x*np.sin(v), .085*y*np.sin(v), .57*np.cos(v)])
    faces = []
    for j in range(nv):
        for i in range(nu):
            k, nxt = j*nu+i, j*nu+(i+1)%nu
            faces.append([k, nxt, nxt+nu, k+nu])
    return np.array(vertices), faces


class HeartbeatRig:
    def __init__(self):
        self.phase = ValueTracker(0)
        self.stage = Stage(at=[0, -.05, 0], zoom=.95, yaw=-.22, pitch=.1, distance=30)
        vertices, faces = heart_mesh()
        center = np.array([-3.5, .15, .12])
        heart = Solid(lambda: center + vertices*pulse_scale(self.phase.get_value()/TAU),
                      faces, '#E65A75', edge='#C64662')
        for face in heart.faces:
            face.set_stroke(width=.25)
        bodies = floor_and_base(-3.5)
        bodies += [Block([-3.5, -1.85, -.12], [.18, .5, .18], '#64899B'), heart]
        bodies += monitor(color=cfg.GREEN, phase=self.phase, waveform=ecg_signal)
        self.stage.add_body(*bodies)
