"""Scene 37 — layers of electricity. The question, large. Three ingredient
cards: the electron field, the electromagnetic field, atomic nuclei.
Electricity is a family of phenomena, not a thing: chips for current, static
charge, sparks and light, with "an electric current" singled out. Then a
tower builds from the bottom, one glowing slab per narrated layer: atom,
bands, filled states, current, energy flow, heat — on a purple foundation,
QED. The closing statement: quantum physics at the scale of everyday life.
"""

from manim_scenes.common import *

LAYERS = [
    ("atomic quantum states", cfg.QUANTUM),
    ("energy bands", cfg.STATE),
    ("state occupations", cfg.ELECTRON),
    ("electric current", cfg.CURRENT),
    ("electromagnetic energy flow", cfg.ENERGY),
    ("scattering and heat", cfg.HEAT),
]


class Scene37Layers(Scene):
    def construct(self) -> None:
        play_scene(self)


def slab(label: str, color: str, width: float = 9.6, height: float = 0.66) -> VGroup:
    box = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=color, stroke_width=3, fill_color=color,
                           fill_opacity=0.18)
    text = txt(label, cfg.FONT["small"], color)
    fit_width(text, width - 0.6)
    return VGroup(box, text.move_to(box))


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "37", "Layers of electricity")
    q = result_label("So what is electricity made of?", cfg.WHITE, cfg.FONT["title"]).move_to(UP * 0.2)
    scene.play(FadeIn(q, scale=1.05), run_time=0.9)

    # --- 2. Three ingredients -----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(q.animate.scale(0.7).move_to(UP * 3.0), run_time=0.6)
    cards = VGroup()
    specs = ((("the electron", "field"), cfg.ELECTRON, "e", ("its excitations", "carry charge")),
             (("the electromagnetic", "field"), cfg.GOLD, "em", ("couples to", "charged matter")),
             (("atomic", "nuclei"), cfg.ION, "n", ("give the material", "its structure")))
    for title, color, icon, role in specs:
        back = panel(4.5, 4.4, color, 0.85)
        if icon == "e":
            pic = wave_curve(lambda x: 0.3 * np.cos(4 * x) * np.exp(-x * x), -1.4, 1.4, cfg.ELECTRON, width=5)
        elif icon == "em":
            pic = wave_curve(lambda x: 0.35 * np.sin(5 * x), -1.4, 1.4, cfg.GOLD, width=5)
        else:
            pic = VGroup(*[ion([dx, dy, 0], 0.2) for dx in (-0.6, 0, 0.6) for dy in (-0.3, 0.3)])
        label = VGroup(*[txt(line, cfg.FONT["body"], color) for line in title]).arrange(DOWN, buff=0.1)
        role_t = VGroup(*[txt(line, cfg.FONT["small"], cfg.WHITE) for line in role]).arrange(DOWN, buff=0.08)
        for g in (label, role_t):
            fit_width(g, 4.1)
        content = VGroup(pic, label, role_t).arrange(DOWN, buff=0.32)
        cards.add(VGroup(back, content.move_to(back)))
    cards.arrange(RIGHT, buff=0.35).move_to(DOWN * 0.6)
    fit_width(cards, 14.6)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards], lag_ratio=0.5), run_time=3.0)

    # --- 3. A family of phenomena ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    none = txt("charge + electromagnetic interaction", cfg.FONT["body"], cfg.WHITE).move_to(UP * 2.9)
    fit_width(none, 13.6)
    family = VGroup(chip("static charge", cfg.POSITIVE, cfg.FONT["body"]), chip("sparks and lightning", cfg.GOLD, cfg.FONT["body"]),
                    chip("an electric current", cfg.VALID, cfg.FONT["section"]), chip("electromagnetic waves", cfg.ENERGY, cfg.FONT["body"]))
    family.arrange_in_grid(2, 2, buff=(0.7, 0.6)).move_to(DOWN * 0.3)
    word = txt("a family of phenomena", cfg.FONT["section"], cfg.QUANTUM).move_to(DOWN * 2.8)
    scene.play(FadeIn(none), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(f, scale=0.95) for f in family], lag_ratio=0.25), FadeIn(word), run_time=1.6)
    scene.play(Indicate(family[2], color=cfg.WHITE, scale_factor=1.06), run_time=0.9)

    # --- 4. Stack the layers -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    base = slab("QED: matter and electromagnetic fields", cfg.QUANTUM, width=11.0, height=0.8)
    base[0].set_fill(opacity=0.38)
    base.move_to(DOWN * 3.3)
    stack_title = txt("inside a simple circuit", cfg.FONT["body"], cfg.MUTED).move_to(UP * 3.55)
    scene.play(FadeIn(stack_title), run_time=0.6)

    # --- 5. The six layers ----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    slabs = VGroup(*[slab(text, color) for text, color in LAYERS])
    for k, s in enumerate(slabs):
        s.move_to(DOWN * 2.35 + UP * k * 0.84)
    for s in slabs:
        scene.play(FadeIn(s, shift=DOWN * 0.35), run_time=0.75)
        scene.wait(0.85)

    # --- 6. The foundation --------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeIn(base, shift=UP * 0.2), slabs.animate.shift(UP * 0.12), run_time=0.9)
    glow = glow_frame(base, cfg.QUANTUM, buff=0.12)
    scene.play(Create(glow), run_time=0.7)

    # --- 7. Quantum physics, everyday scale -----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    final = VGroup(txt("Electricity is quantum physics,", cfg.FONT["title"], cfg.WHITE),
                   txt("emerging at the scale of everyday life.", cfg.FONT["section"], cfg.QUANTUM)).arrange(DOWN, buff=0.35)
    fit_width(final, 13.6)
    scene.play(FadeIn(final[0], shift=UP * 0.1), run_time=0.9)
    scene.play(FadeIn(final[1], shift=UP * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s: [final.animate.scale(1.03)])
