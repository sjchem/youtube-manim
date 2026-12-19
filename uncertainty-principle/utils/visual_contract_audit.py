"""Check that the drawn geometry obeys the physics it illustrates.

Without rendering anything, this builds the lesson's props from the scene
modules' own graphs and helpers and confirms:

* every module-level Graph maps model → screen and back exactly;
* the squeeze-pair brackets (scenes 01, 08, 10, 11, 13, 15) end at ±σ (Δx)
  and ±1/(2σ) (Δk) for every width the lesson uses, and the drawn packet's
  numerical spreads (FFT) are σ and 1/(2σ): the product is ½;
* de Broglie (04): doubling the momentum halves the drawn wavelength;
* beats (05): the drawn sum is the two drawn waves added, and halving the gap
  doubles the lump;
* the 40-wave bell (06) matches the Gaussian packet and leaves no far lumps;
* the detections (07) follow the density |ψ|² (histogram vs. expected counts);
* scene 08's trade table is Δx Δk = ½ for each width, and the readouts come
  from the same packets;
* sound (09): both spectra peak at the note, the click's is ≫ wider, and the
  Hz tick sits at the note; Wi-Fi pulses shorten by the channel ratio;
* the bars of scene 10 sit on or above the ½ floor, the bell exactly on it;
* the spiral (11) seen side-on is Re ψ, seen from above is Im ψ (a quarter
  turn behind), and its thickness is |ψ|;
* the slit (12): hits land on the screen, follow sinc², the narrow slit's
  spread is wider, and the brackets sit at the first dark bands;
* the piles (13): sample spreads match Δx = 1 and Δp = ½ (within sampling);
* everyday (14): the written-out ħ is the model's ħ, and Δv = ħ / 2mΔx for
  every worked case.

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import importlib
import math
import pkgutil
import sys

import numpy as np


def _helpers():
    failures: list[str] = []
    count = [0]

    def check(ok: bool, message: str) -> None:
        count[0] += 1
        if not ok:
            failures.append(message)

    return failures, count, check


# ---------------------------------------------------------------------------
# Reusable contracts (also run on broken props by --negative)
# ---------------------------------------------------------------------------


def bracket_ends(live, graph, lo: float, hi: float, y: float) -> bool:
    """A live bracket's span line runs from graph.p(lo, y) to graph.p(hi, y)."""
    live.refresh()
    line = live.submobjects[0][1]
    a, b = line.get_start(), line.get_end()
    return bool(np.allclose(a, graph.p(lo, y), atol=1e-9) and np.allclose(b, graph.p(hi, y), atol=1e-9))


def side_and_top(points: np.ndarray, P, xs, amp: float) -> bool:
    """Side view (yaw 0, pitch 0) shows Re ψ; top view (pitch π/2) shows Im ψ."""
    from utils import math_utils as mu
    side = points @ mu.view_rotation(0.0, 0.0).T
    top = points @ mu.view_rotation(0.0, math.pi / 2).T
    return bool(np.allclose(side[:, 1], amp * P.wave(xs), atol=1e-9) and np.allclose(top[:, 1], amp * P.partner(xs), atol=1e-9))


def follows(counts: np.ndarray, expected: np.ndarray, min_corr: float = 0.95) -> bool:
    c = np.corrcoef(np.asarray(counts, dtype=float), np.asarray(expected, dtype=float))[0, 1]
    return bool(c > min_corr)


def _graphs():
    import manim_scenes
    from manim_scenes.uncertainty_props import Graph
    found = []
    for info in pkgutil.iter_modules(manim_scenes.__path__):
        if not info.name.startswith("scene_"):
            continue
        mod = importlib.import_module(f"manim_scenes.{info.name}")
        for name, value in vars(mod).items():
            items = value if isinstance(value, (list, tuple)) else [value]
            for k, g in enumerate(items):
                if isinstance(g, Graph):
                    found.append((f"{info.name[6:8]}:{name}[{k}]", g))
    return found


def main() -> int:
    from manim_scenes import scene_09_sound as s09
    from manim_scenes import scene_11_two_views as s11
    from manim_scenes import scene_12_single_slit as s12
    from manim_scenes import scene_14_everyday as s14
    from manim_scenes.uncertainty_props import SqueezePair
    from utils import uncertainty_models as pm

    failures, count, check = _helpers()

    # 1. Every Graph round-trips.
    graphs = _graphs()
    check(len(graphs) >= 15, f"graphs: found only {len(graphs)} module-level graphs")
    for name, g in graphs:
        for x, y in ((0.0, 0.0), (0.3, 0.7), (-1.1, -0.4)):
            gx, gy = g.xy(g.p(x, y))
            check(abs(gx - x) < 1e-9 and abs(gy - y) < 1e-9, f"graph {name}: round trip fails at ({x}, {y})")

    # 2. Squeeze-pair brackets and spreads.
    for sigma in (*pm.TRADE.sigmas, pm.HELIX.sigma, 1.4, 0.45, 0.4, 6.0):
        pair = SqueezePair(sigma=sigma)
        check(bracket_ends(pair.dx_bracket(-1.3), pair.top, -sigma, sigma, -1.3), f"squeeze pair σ={sigma}: Δx bracket ≠ ±σ")
        d = 1 / (2 * sigma)
        check(bracket_ends(pair.dk_bracket(-0.3), pair.bottom, -d, d, -0.3), f"squeeze pair σ={sigma}: Δk bracket ≠ ±1/(2σ)")
    for P in pm.TRADE.cases:
        sx, sk = P.numeric_spreads()
        check(abs(sx - P.dx) < 2e-3 and abs(sk - P.dk) < 2e-3, f"packet σ={P.sigma}: FFT spreads {sx:.4f}, {sk:.4f}")
        check(abs(P.product - 0.5) < 1e-12, f"packet σ={P.sigma}: Δx Δk ≠ ½")

    # 3. De Broglie: twice the momentum, half the wavelength.
    D = pm.DEBROGLIE
    check(abs(D.schematic_wavelength(D.momenta[1]) * 2 - D.schematic_wavelength(D.momenta[0])) < 1e-12,
          "scene 04: doubling p does not halve the drawn wavelength")

    # 4. Beats.
    B = pm.BEATS
    xs = np.linspace(-7, 7, 801)
    for gap in B.gaps:
        w1, w2 = B.waves(gap, xs)
        check(np.allclose(B.total(gap, xs), w1 + w2), f"scene 05: sum ≠ wave + wave at gap {gap}")
        check(np.all(np.abs(B.total(gap, xs)) <= B.envelope(gap, xs) + 1e-9), f"scene 05: sum escapes its envelope at {gap}")
    check(abs(B.lump(B.gaps[1]) - 2 * B.lump(B.gaps[0])) < 1e-12, "scene 05: halving the gap does not double the lump")

    # 5. The bell of forty is the packet.
    BU = pm.BUILD
    check(BU.packet_match() < 0.02, f"scene 06: the 40-wave sum misses the packet by {BU.packet_match():.3f}")
    check(BU.far_ratio(BU.bell) < 0.04, "scene 06: far lumps survive the bell")
    check(BU.repeat(BU.stages[0]) < BU.half_view, "scene 06: three waves do not repeat inside the view")

    # 6. Detections follow |ψ|².
    De = pm.DETECT
    counts, edges = De.histogram(20261218)
    mids = (edges[:-1] + edges[1:]) / 2
    expected = De.packet.density_pdf(mids) * (edges[1] - edges[0]) * De.count
    check(follows(counts, expected), "scene 07: detections do not follow the density")

    # 7. Sound and Wi-Fi.
    S = pm.SOUND
    for sigma in (S.long_sigma, S.click_sigma):
        f, a = S.spectrum(sigma)
        # The click's hill is pulled a few Hz low by its mirror image at −f; allow a tenth of its width.
        check(abs(f[int(np.argmax(a))] - S.f) < max(1.0, 0.1 * S.width(sigma)),
              f"scene 09: the spectrum at σ={sigma} does not peak at the note")
    check(S.width(S.click_sigma) > 100 * S.width(S.long_sigma), "scene 09: the click's spectrum is not far wider")
    tick = s09.FREQ_G.ticks[0].get_center()
    check(abs(tick[0] - s09.FREQ_G.p(S.f, 0)[0]) < 1e-9, "scene 09: the Hz tick is not at the note")
    check(abs(s09.sigma_at(0.0) - S.long_sigma) < 1e-12 and abs(s09.sigma_at(1.0) - S.click_sigma) < 1e-12,
          "scene 09: the knob's ends are not the note and the click")
    W = pm.WIFI
    check(abs(W.pulse_sigma(0) / W.pulse_sigma(1) - W.ratio) < 1e-12, "scene 09: pulses do not shorten by the channel ratio")

    # 8. The floor.
    SH = pm.SHAPES
    check(min(SH.products) >= SH.floor - 1e-9, "scene 10: a bar sits below the ½ floor")
    check(abs(SH.products[0] - SH.floor) < 1e-6, "scene 10: the bell is not on the floor")
    check(abs(pm.EVERYDAY.textbook_form - pm.HBAR / 2) < 1e-48, "scene 10: h/4π ≠ ħ/2")

    # 9. The spiral: side = Re, top = Im, thickness = |ψ|.
    for sigma in (pm.HELIX.sigma, pm.HELIX.squeezed):
        P = pm.HELIX.packet(sigma)
        hx = s11.XS
        pts = s11.helix_points(P, hx)
        check(side_and_top(pts, P, hx, s11.AMP), f"scene 11: σ={sigma} side/top views are not Re/Im ψ")
        radius = np.hypot(pts[:, 1], pts[:, 2])
        check(np.allclose(radius, s11.AMP * P.envelope(hx), atol=1e-9), f"scene 11: σ={sigma} thickness ≠ |ψ|")
    P = pm.HELIX.packet(pm.HELIX.sigma)
    q = np.linspace(-2, 2, 81)
    lag = P.wave(q - math.pi / (2 * P.k0)) / np.maximum(P.envelope(q - math.pi / (2 * P.k0)), 1e-12)
    check(np.allclose(P.partner(q) / np.maximum(P.envelope(q), 1e-12), lag, atol=1e-9),
          "scene 11: the partner is not a quarter turn behind")

    # 10. The slit.
    SL = pm.SLIT
    for a in SL.widths:
        h = s12.hits3d(a)
        check(np.allclose(h[:, 0], SL.distance - 0.06) and np.all(np.abs(h[:, 1]) <= SL.screen_half),
              f"scene 12: hits for a={a} leave the screen")
        edges = np.linspace(-SL.screen_half, SL.screen_half, 24)
        c, _ = np.histogram(h[:, 1], bins=edges)
        mids = (edges[:-1] + edges[1:]) / 2
        th = np.arctan(mids / SL.distance)
        dens = SL.intensity(a, th) * np.cos(th) ** 2      # dθ/dy = cos²θ / D
        check(follows(c, dens / dens.sum() * len(h), 0.9), f"scene 12: hits for a={a} do not follow sinc²")
        check(abs(SL.distance * math.tan(math.asin(SL.wavelength / a)) - SL.spot(a)) < 1e-12,
              f"scene 12: bracket for a={a} is not at the first dark band")
    check(SL.spread(SL.widths[1], 1) > SL.spread(SL.widths[0], 1), "scene 12: the narrow slit does not spread wider")

    # 11. The piles.
    PI_ = pm.PILES
    sx = float(np.std(PI_.positions(20261218)))
    sp = float(np.std(PI_.momenta(20261218)))
    check(abs(sx - PI_.dx) / PI_.dx < 0.1 and abs(sp - PI_.dp) / PI_.dp < 0.1,
          f"scene 13: pile spreads {sx:.3f}, {sp:.3f} miss Δx, Δp")
    check(abs(PI_.product - pm.SHAPES.floor) < 1e-12, "scene 13: the piles' Δx Δp is not ħ/2 (ħ = 1 units)")

    # 12. Everyday numbers.
    E = pm.EVERYDAY
    row, digits = s14.hbar_row()
    check(abs(float(row) - pm.HBAR) / pm.HBAR < 5e-4, f"scene 14: written-out ħ {row} ≠ model ħ")
    check(abs(E.ball_dv - pm.HBAR / (2 * E.ball_mass * E.ball_dx)) < 1e-40, "scene 14: ball Δv ≠ ħ/2mΔx")
    check(abs(E.electron_dv - pm.HBAR / (2 * pm.M_E * E.electron_dx)) < 1e-6, "scene 14: electron Δv ≠ ħ/2mΔx")
    check(abs(E.proton_dv * E.mass_ratio - E.electron_dv) < 1e-6, "scene 14: proton Δv is not electron Δv ÷ mass ratio")

    if failures:
        print("visual_contract_audit: FAILED")
        for message in failures:
            print("  -", message)
        return 1
    print(f"visual_contract_audit: {count[0]} contracts — OK")
    return 0


def negative() -> int:
    """Break props on purpose; every broken prop must be caught by its contract."""
    from manim_scenes import scene_11_two_views as s11
    from manim_scenes.uncertainty_props import LiveDraw, SqueezePair, bracket
    from utils import uncertainty_models as pm
    import config as cfg

    caught = []
    # A Δx bracket drawn 10 % too wide.
    pair = SqueezePair(sigma=1.0)
    wrong = LiveDraw(lambda: bracket(pair.top.p(-1.1, -1.3), pair.top.p(1.1, -1.3), cfg.X_COLOR))
    caught.append(not bracket_ends(wrong, pair.top, -1.0, 1.0, -1.3))
    # A spiral with depth = +Im ψ: the top view shows −Im ψ.
    P = pm.HELIX.packet(pm.HELIX.sigma)
    xs = s11.XS
    flipped = np.column_stack([xs * s11.SX, s11.AMP * P.wave(xs), s11.AMP * P.partner(xs)])
    caught.append(not side_and_top(flipped, P, xs, s11.AMP))
    # A spiral whose height and depth are swapped.
    swapped = np.column_stack([xs * s11.SX, s11.AMP * P.partner(xs), -s11.AMP * P.wave(xs)])
    caught.append(not side_and_top(swapped, P, xs, s11.AMP))
    # Detections drawn uniformly, not from |ψ|².
    De = pm.DETECT
    edges = np.linspace(-De.half_range, De.half_range, De.bins + 1)
    flat = np.histogram(np.random.default_rng(3).uniform(-De.half_range, De.half_range, De.count), bins=edges)[0]
    mids = (edges[:-1] + edges[1:]) / 2
    caught.append(not follows(flat, De.packet.density_pdf(mids)))
    # Slit widths swapped: the "narrow" pattern would be the tighter one.
    SL = pm.SLIT
    caught.append(not (SL.spread(SL.widths[0], 1) > SL.spread(SL.widths[1], 1)))
    # A Δk bracket drawn at 1/σ instead of 1/(2σ).
    loose = LiveDraw(lambda: bracket(pair.bottom.p(-1.0, -0.3), pair.bottom.p(1.0, -0.3), cfg.K_COLOR))
    caught.append(not bracket_ends(loose, pair.bottom, -0.5, 0.5, -0.3))
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
