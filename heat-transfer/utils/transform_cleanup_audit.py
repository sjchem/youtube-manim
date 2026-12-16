"""Catch detached formula glyphs left behind by matching transforms.

These glyph groups are no longer MathTex objects, so a text-box audit can
miss them even while they visibly overlap the next explanation.
"""
from manim import DOWN, UP, FadeIn, FadeOut, LaggedStart, MathTex, Scene, TransformMatchingTex, config

from manim_scenes.common import prepare_scene
from utils.timing_audit import TimingRenderer


def main() -> int:
    config.progress_bar = "none"
    passed = 0
    for grouped in (False, True):
        scene = Scene(renderer=TimingRenderer())
        prepare_scene(scene)
        first = MathTex("a+b").shift(UP)
        second = MathTex("b+a").shift(DOWN)
        third = MathTex("b-a").move_to(second)
        scene.add(first)
        copy = TransformMatchingTex(first.copy(), second)
        scene.play(LaggedStart(copy) if grouped else copy, run_time=0.2)
        scene.play(TransformMatchingTex(second, third), run_time=0.2)
        scene.play(FadeOut(first), FadeOut(third), run_time=0.2)
        assert not scene.mobjects, f"Detached matching-transform glyphs (grouped={grouped})"
        passed += 1

    scene = Scene(renderer=TimingRenderer())
    prepare_scene(scene)
    labels = [MathTex("a").shift(UP), MathTex("b").shift(DOWN)]
    scene.play(LaggedStart(*[FadeIn(mob) for mob in labels]), run_time=0.2)
    assert {id(mob) for mob in scene.mobjects} == {id(mob) for mob in labels}, "Ordinary group adoption changed"
    scene.play(*[FadeOut(mob) for mob in labels], run_time=0.2)
    assert not scene.mobjects, "Ordinary fade cleanup changed"
    passed += 1
    print(f"Transform cleanup: {passed} cases — OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
