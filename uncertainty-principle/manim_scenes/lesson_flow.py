"""Small, consistent panels for the visual-first explanations.

Only one explanation panel is shown at a time. Panels retire before their
replacement enters, and stay in the right-hand safe area beside a diagram.
"""
from manim_scenes.uncertainty_props import *

PANEL_X = 3.8


def words_panel(text: str, color=cfg.WHITE, size=None, at=(PANEL_X, 0.6, 0), width=6.0):
    body = txt(text, size or cfg.FONT['body'], color)
    fit_width(body, width)
    return body.move_to(at)


def math_panel(latex, color=cfg.RESULT, size=None, at=(PANEL_X, 0.6, 0), width=6.0):
    body = eq(latex, size or cfg.FONT['section'], color)
    fit_width(body, width)
    return body.move_to(at)


def replace_panel(scene, old, new):
    if old is not None:
        scene.play(FadeOut(old), run_time=0.35)
    scene.play(FadeIn(new, shift=UP * 0.1), run_time=0.65)
    return new


def freeze(*mobs):
    for mob in mobs:
        for member in mob.get_family():
            member.clear_updaters()
