"""Scene 15 — Pictures and particles. A 64 × 64 grey picture (``PICTURE``: a
ringed planet and pin-point stars, illustrative) with a scan line; below it,
the brightness along that row is a wave with slow swells and fast spikes.
Then four panels, one at a time: the original, and the picture rebuilt from
¼, 1/16 and 1/64 of its wave ingredients (``PICTURE.keep``: the slowest
k × k cosine waves) — the planet barely changes, the stars soften, the
stars almost vanish, only broad shapes remain. JPEG's cousin: the picture
with its 8 × 8 tile grid, four of a tile's 64 cosine patterns from slow to
fast (``PICTURE.basis``), and the chips "discrete cosine transform" and
"fine waves kept only roughly". Then physics: a wave across one cycle stands
for a particle (``PACKET``). One pure wave is spread everywhere; 5 nearby
waves make bumps; 25 cancel almost everywhere except one small region — a
packet inside its dashed envelope (``PACKET.envelope``), with the bars of
speeds used beneath. "one cycle shown" stays labelled. The close: a narrow
packet needs a wide spread of waves — the heart of the uncertainty
principle.
"""

from manim_scenes.lesson_flow import *

P = pm.PICTURE
K = pm.PACKET
PG = Graph([-6.1, 0.15, 0], x_unit=11.6, y_unit=1.25, x_range=(0, 1.02), y_range=(-1.15, 1.15), x_label="", arrows=False)


class Scene15PicturesParticles(Scene):
    def construct(self) -> None:
        play_scene(self)


def speed_bars(count: int) -> VGroup:
    speeds, weights = K.speeds(count), K.weights(count)
    group = VGroup()
    for n, w in zip(speeds, weights):
        x = (n - K.centre) * 0.34
        h = 1.2 * w
        group.add(Rectangle(width=0.24, height=max(h, 0.02), stroke_width=0, fill_color=cfg.SKY, fill_opacity=0.9)
                  .move_to([x, -2.75 + h / 2, 0]))
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Pictures and particles")

    # --- 0. a picture is brightness across space ---------------------------------------------------------------------------
    original = image_from(P.image, 4.6, scale=6).move_to([-3.4, 0.35, 0])
    row = P.scan_row
    scan_y = original.get_top()[1] - (row + 0.5) / P.size * original.height
    scan = Line([original.get_left()[0], scan_y, 0], [original.get_right()[0], scan_y, 0], stroke_color=cfg.GOLD, stroke_width=4)
    BG = Graph([0.9, -1.1, 0], x_unit=5.4 / P.size, y_unit=2.6, x_range=(0, P.size), y_range=(0, 1.05), x_label="",
               arrows=False)
    profile = BG.curve(lambda c: P.image[row, np.clip(np.asarray(c).astype(int), 0, P.size - 1)], 0, P.size - 0.01,
                       cfg.GOLD, 4, samples=1200)
    title = txt("brightness along the line", cfg.FONT["small"], cfg.GOLD).next_to(BG.p(P.size / 2, 1.05), UP, buff=0.25)
    scene.play(FadeIn(original), run_time=0.9)
    scene.play(Create(scan), run_time=0.6)
    scene.play(FadeIn(BG.axes), FadeIn(title), Create(profile), run_time=1.6)
    both = VGroup(txt("slow swells", cfg.FONT["small"], cfg.LOW), txt("+ fast spikes", cfg.FONT["small"], cfg.FAST)) \
        .arrange(RIGHT, buff=0.3).next_to(BG.p(P.size / 2, 0), DOWN, buff=0.45)
    play_in(scene, t, 1, FadeIn(both, shift=UP * 0.1), run_time=0.6)

    # --- 1. keep 1/4, 1/16, 1/64 of the waves ---------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    xs = (-5.0, -1.65, 1.7, 5.05)
    panels = [(P.image, "original", cfg.WHITE)] + [(P.keep(k), None, cfg.GOLD) for k in P.keeps]
    words = ("", "stars soften", "tiny stars\nvanish", "broad shapes\nonly")
    for k, ((img, name, color), x, word) in enumerate(zip(panels, xs, words)):
        pic = image_from(img, 3.1, scale=6).move_to([x, 0.5, 0])
        if name is None:
            label = eq(rf"\text{{keep }}{frac_tex(P.fraction(P.keeps[k - 1]))}", cfg.FONT["body"], color)
        else:
            label = txt(name, cfg.FONT["body"], color)
        label.next_to(pic, UP, buff=0.3)
        verdict = txt(word, cfg.FONT["small"], cfg.MUTED).next_to(pic, DOWN, buff=0.3) if word else VMobject()
        scene.play(FadeIn(pic), FadeIn(label, shift=DOWN * 0.1), run_time=0.7)
        scene.play(FadeIn(verdict), run_time=0.4)
        scene.wait(2.0 if k else 0.6)
    illus = note("illustrative picture, 64 × 64").move_to([0, -3.1, 0])
    play_in(scene, t, 2, FadeIn(illus), run_time=0.4)

    # --- 2. JPEG's cousin: the DCT on 8 × 8 tiles -------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    big = image_from(P.image, 4.8, scale=6).move_to([-3.6, 0.2, 0])
    grid = VGroup()
    step = big.height / (P.size / P.tile)
    for k in range(1, P.size // P.tile):
        grid.add(Line(big.get_corner(UL) + RIGHT * step * k, big.get_corner(DL) + RIGHT * step * k,
                      stroke_color=cfg.GOLD, stroke_width=1.6, stroke_opacity=0.7))
        grid.add(Line(big.get_corner(UL) + DOWN * step * k, big.get_corner(UR) + DOWN * step * k,
                      stroke_color=cfg.GOLD, stroke_width=1.6, stroke_opacity=0.7))
    tiles_tag = txt(f"{P.tile} × {P.tile} tiles", cfg.FONT["body"], cfg.GOLD).next_to(big, UP, buff=0.3)
    scene.play(FadeIn(big), run_time=0.5)
    scene.play(Create(grid), FadeIn(tiles_tag), run_time=1.0)
    dct = chip("JPEG: the discrete cosine transform", cfg.GOLD, cfg.FONT["small"]).move_to([2.9, 2.55, 0])
    scene.play(FadeIn(dct, shift=DOWN * 0.1), run_time=0.5)
    basis = Group(*[image_from(P.basis(u, v), 1.35, tint=(1.0, 0.86, 0.5), scale=8) for u, v in P.basis_examples])
    basis.arrange(RIGHT, buff=0.3).move_to([2.9, 0.75, 0])
    ends = VGroup(txt("slow", cfg.FONT["small"], cfg.LOW).next_to(basis[0], DOWN, buff=0.2),
                  txt("fast", cfg.FONT["small"], cfg.FAST).next_to(basis[-1], DOWN, buff=0.2))
    scene.play(LaggedStart(*[FadeIn(b, scale=0.8) for b in basis], lag_ratio=0.25), FadeIn(ends), run_time=1.4)
    rough = VGroup(txt("fine waves kept only roughly:", cfg.FONT["small"], cfg.WHITE),
                   txt("your eye barely notices", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15).move_to([2.9, -1.5, 0])
    play_in(scene, t, 3, FadeIn(rough, shift=UP * 0.1), run_time=0.6)

    # --- 3. physics: a particle is described by a wave -----------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    quantum = txt("quantum mechanics: a particle is described by a wave", cfg.FONT["body"], cfg.SKY).move_to([0, 2.75, 0])
    cycle = note("one cycle shown").move_to([-5.0, -1.6, 0])
    wave = PG.curve(lambda s: K.wave(K.cases[0], s), 0, 1, cfg.SKY, 4, samples=1600)
    scene.play(FadeIn(quantum, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 4, Create(wave), FadeIn(cycle), run_time=1.6)

    # --- 4. 1, 5, 25 waves: a packet -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    floor = Line([-4.6, -2.75, 0], [4.6, -2.75, 0], stroke_color=cfg.MUTED, stroke_width=2.5)
    used = txt("waves used", cfg.FONT["small"], cfg.MUTED).move_to([-5.4, -2.45, 0])
    bars = speed_bars(K.cases[0])
    counter = VGroup(txt(fx(K.cases[0]), cfg.FONT["section"], cfg.SUM), txt("pure wave: everywhere", cfg.FONT["body"], cfg.MUTED)) \
        .arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to([0, 2.15, 0])
    scene.play(FadeOut(quantum), run_time=0.3)
    scene.play(FadeIn(floor), FadeIn(used), FadeIn(bars), FadeIn(counter), run_time=0.6)
    scene.wait(1.6)
    for count, word in zip(K.cases[1:], ("nearby waves: bumps form", "waves: one small region")):
        new_counter = VGroup(txt(fx(count), cfg.FONT["section"], cfg.SUM), txt(word, cfg.FONT["body"], cfg.MUTED)) \
            .arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to([0, 2.15, 0])
        scene.play(FadeOut(counter), run_time=0.25)
        scene.play(Transform(wave, PG.curve(lambda s, c=count: K.wave(c, s), 0, 1, cfg.SKY, 4, samples=1600)),
                   Transform(bars, speed_bars(count)), FadeIn(new_counter), run_time=1.5)
        counter = new_counter
        scene.wait(2.4)
    envelope = VGroup(PG.path(lambda s: K.envelope(K.cases[-1], s), 0, 1, 900).set_stroke(cfg.GOLD, 3, 0.9),
                      PG.path(lambda s: -K.envelope(K.cases[-1], s), 0, 1, 900).set_stroke(cfg.GOLD, 3, 0.9))
    packet = txt("a particle-like packet", cfg.FONT["body"], cfg.GOLD).move_to([4.3, -1.45, 0])
    play_in(scene, t, 5, Create(envelope), FadeIn(packet), run_time=1.0)

    # --- 5. a spread of waves to sit in one place -------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(counter), run_time=0.3)
    pair = VGroup(txt("one small place", cfg.FONT["body"], cfg.GOLD), txt("needs", cfg.FONT["body"], cfg.MUTED),
                  txt("many waves", cfg.FONT["body"], cfg.SKY)).arrange(RIGHT, buff=0.3).move_to([0, 2.15, 0])
    scene.play(FadeIn(pair, shift=DOWN * 0.1), run_time=0.7)
    heart = result_label("the heart of the uncertainty principle", cfg.SKY, cfg.FONT["section"]).move_to([0, 3.05, 0])
    scene.play(FadeIn(heart, shift=DOWN * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(envelope, color=cfg.GOLD, scale_factor=1.02)])
