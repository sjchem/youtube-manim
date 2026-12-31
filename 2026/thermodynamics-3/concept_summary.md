# Thermodynamics, Part 3 — teaching guide

*Visual Chemistry* · Thermodynamics · Part 3 · Data Alchemist · 17:51, 16
scenes, 2,266 words. It covers spontaneity in NCERT Class 11 Chemistry
(Unit 5, §5.6) and first-year college general chemistry: entropy as counting,
S = k_B ln Ω, the second law, ΔS = q_rev/T, the third law and absolute
entropy, Gibbs energy and its sign cases, ΔrG° = −RT ln K, and the
difference between "favourable" and "fast". Sign convention, as in Parts 1
and 2: **ΔU = q + w**.

## The central question

> **Why does nature only run one way?**

A glass shatters and its film run backwards breaks no energy law. Coffee
cools and never reheats itself. Ice melts in a warm room even though melting
costs energy. The film builds the idea in this order, then answers:

- **02:04–05:54 (scenes 03–06).** Direction is a matter of counting. The
  macrostate with the most microstates wins, and with real numbers of
  molecules it wins overwhelmingly. S = k_B ln Ω.
- **06:50–08:01 (scene 08).** The second law: total entropy, system plus
  surroundings, never falls. Order here is paid for by more entropy out
  there.
- **08:01–09:21 (scene 09).** The same heat carries more entropy where it is
  colder, so heat flows hot → cold. *The coffee is answered.*
- **10:29–12:54 (scenes 11–12, ≈ 72 % of the film).** ΔG = ΔH − TΔS =
  −TΔS_total turns the rule into facts about the system alone. For ice,
  ΔG ≈ +220 J/mol at −10 °C and −220 J/mol at +10 °C; the switch is at
  6010/22 ≈ 273 K. **Above 0 °C the entropy melting gains wins, so the ice
  melts.**

Scenes 13–15 extend the idea (sign cases, equilibrium, kinetics), and scene
16 returns to the glass, the coffee, the ice and the gas: the arrow of time.

## The story students follow

1. **The film that runs backwards** (01). A 3D glass falls and shatters; the
   film runs backwards; both films conserve energy. A cup of coffee cools and
   the arrow "room → coffee" is struck out. The question appears.
2. **Energy alone can't decide** (02). The first law and ΔH recalled. Downhill
   examples (a rolling ball, a flame, atoms bonding) suggest "lower energy
   wins". Predict: will an ice cube in a warm room melt? It does, absorbing
   6.01 kJ/mol. An instant cold pack absorbs heat too. Something competes with
   energy: start counting particles.
3. **Counting arrangements** (03). A two-halved box and four named molecules:
   2 → 4 → 16 arrangements appear and sort themselves into splits 1, 4, 6, 4,
   1. Predict which split wins. No molecule prefers the middle; there are
   just more ways to make it.
4. **A hundred molecules** (04). The share bars narrow from 4 to 20 to 100
   molecules. 2¹⁰⁰ ≈ 1.27 × 10³⁰ arrangements; all on the left has odds about
   7.9 × 10⁻³¹. A mole is 6 × 10²³ molecules: the even split is practically
   certain.
5. **The gas spreads itself** (05). A 3D box: a hundred molecules behind a
   partition; it lifts and the left count settles near 50. Reverse every
   velocity and the gas gathers back (an exact simulation): the backward film
   is allowed, just never arranged by chance.
6. **Macrostates and microstates** (06). "Disorder" is replaced by two
   words. 3 left / 1 right is one macrostate with four microstates.
   Boltzmann's S = k_B ln Ω, each symbol named after its picture.
7. **Why a logarithm?** (07). Two systems with 10 and 20 microstates pair
   into 200: counts multiply. Entropy should add, and ln 200 = ln 10 + ln 20,
   shown as two bars end to end. Three boxes: a gas expands, a substance
   warms, ice melts — more microstates each time.
8. **The second law** (08). An isolated box: S never falls. System plus
   surroundings: ΔS_total = ΔS_sys + ΔS_surr ≥ 0. Predict: freezing water
   loses entropy; does that break the law? Bars: −22.0 + 22.8 = +0.8 J K⁻¹
   mol⁻¹. A fridge and a living cell: order here, paid for out there.
9. **Why heat flows hot to cold** (09). The coffee again: ΔS = q/T, with
   "gently" meaning reversibly, and a state function evaluated along any
   gentle path. 3D reservoirs at 400 K and 300 K pass 600 J: −1.5 + 2.0 =
   +0.5 J/K. Run backwards: −0.5, forbidden. A fridge pushes heat uphill only
   with work, and dumps more heat outside.
10. **The third law** (10). A 3D crystal cools from 298 K to 0 K; its
    jiggling calms and the "ways" meter drains. At 0 K, Ω = 1 and
    S = k_B ln 1 = 0. Zero-point motion remains. Warming water from 0 K builds
    its absolute entropy, with jumps at melting and boiling.
11. **Gibbs energy** (11). Two tendencies — releasing heat (surroundings gain
    entropy) and raising the system's own entropy — agree or fight. Ice in a
    +10 °C room: +22.0 and −21.2 → total +0.8. Multiply by −T: the bar flips
    and stretches into ΔG = −220 J/mol. ΔG = ΔH − TΔS = −TΔS_total. Criteria:
    < 0 favourable, > 0 reverse favoured, = 0 equilibrium.
12. **Temperature decides** (12). ΔH = 6.01 kJ/mol, ΔS ≈ 22 J K⁻¹ mol⁻¹.
    Predict at −10 °C. The race plot: the TΔS line rises past the flat ΔH
    line; the teal gap is ΔG, +220 at −10 °C, −220 at +10 °C, while the 3D
    cube melts only once the marker passes the crossing, T = 6010/22 ≈ 273 K.
    **The central question is answered.**
13. **Four cases, and your turn** (13). ΔG(T) is a line that starts at ΔH and
    slopes with −ΔS. Always (H₂O₂ breaking down), never (oxygen → ozone),
    only when hot (melting), only when cold (freezing). Challenge: the lime
    kiln, ΔH = +178 kJ, ΔS = +160 J/K → T ≈ 1100 K ≈ 840 °C.
14. **Why reactions stop** (14). A 3D box of A molecules starts flipping to
    B; a gold ball on the Gibbs valley follows the real fraction of B to the
    bottom, where the slope (ΔrG) is zero. Slope = ΔrG° + RT ln Q; at the
    bottom Q = K, so ΔrG° = −RT ln K. −5.7 kJ/mol at 298 K gives K = 10, ten B
    for every A. Equilibrium is not stillness: flips continue both ways at
    equal rates.
15. **Possible is not fast** (15). Diamond → graphite: ΔG ≈ −3 kJ/mol. Why
    doesn't a ring crumble? A 3D landscape: the deeper valley is favourable,
    but the pass is enormous. Gibbs energy gives the direction; the barrier
    sets the speed (kinetics).
16. **The three laws and the arrow of time** (16). The synthesis table; the
    glass, coffee, ice and gas replayed; single particles run either way,
    countless particles run one way: the arrow of time.

## Presentation rules used in the film

- **Predict → watch → name.** Five countdown predictions (02, 03, 08, 09,
  12), one held question (15) and one "pause and try it" challenge (13). The
  textbook word or formula appears only after its picture.
- **Colour = quantity** throughout:
  - orange: heat q
  - gold: U and counts Ω
  - rose: H and ΔH
  - purple: S, ΔS of the system, TΔS
  - blue: ΔS of the surroundings
  - teal: G and ΔG
  - green: a result or an allowed total; red: forbidden, ΔG > 0
  - cyan / coral: gas molecules, species A and B
  - ice → hot: temperature
- **One hero visual per chapter:** the shattering glass; the ice cube; the
  sorted arrangements and the gas box; the log bars; the freezer; the
  reservoirs; the cooling crystal; the flipping ΔG bar; the race plot with the
  melting cube; the Gibbs valley driven by the flask; the landscape; the
  arrow of time.
- **Maths budget.**
  - At most three lines of algebra on screen (ΔG = ΔH − TΔS = −TΔS_total;
    the two equilibrium lines; T = ΔH/ΔS with numbers).
  - No symbolic derivations: ΔG = −TΔS_total is an action, the log rule is
    two bars, RT ln Q is a slope.
  - A calculation and its diagram get separate screens.
- **Honesty labels on screen:** "approximate: 0 °C values" (freezer);
  "ways (schematic)"; "water · approximate model" (S(T)); "schematic" (four
  cases, landscape); "T in kelvin"; "assumes ΔH and ΔS keep their signs".

## The checks behind the picture

- `python -m utils.entropy_models` runs 55 checks, including the binomial
  counts and 2¹⁰⁰, the exact reversal of the gas (error ≈ 4 × 10⁻¹⁶), the
  late split of the gas, ln 200 = ln 10 + ln 20, the fusion and freezer
  bookkeeping, ΔG(±10 °C) = ±220 J, the reservoirs' +0.5 and −0.5, the
  four cases' signs, the kiln's 1112.5 K, K = 10 ↔ −5.708 kJ, the flips, and
  the landscape's depths.
- `python -m utils.entropy_data` checks two things in the script:
  - 50 spoken numbers, each recomputed from the model and written in words
    (it refuses silent rounding);
  - 25 qualitative claims, for example "the total still rises", "the ice
    stays ice", "graphite is more stable than diamond".

  It also fails if any digit appears in the narration.
- `python -m utils.visual_contract_audit` checks 39 contracts (glass, gas,
  share bars, signed bars and verdict colours, reservoir packets, crystal,
  S(T), race plot, four-case lines, valley, flask, landscape, freezer).
  `--negative` catches seven deliberately broken props.

## Omitted on purpose

- **The integral S = ∫C_p/T dT**: shown as a computed staircase, never
  written.
- **The Clausius inequality** (dS ≥ δq/T) and its derivation.
- **Carnot engines, heat-engine efficiency and the Kelvin/Clausius
  statements**: the fridge appears only as "work in, more heat out".
- **Activities and non-ideal mixtures**: Q is "the mixture right now", and
  the A ⇌ B valley is ideal.
- **Non-pV work** and the maximum-useful-work meaning of ΔG.
- **The residual entropy of ice** and other imperfect crystals: the third
  law is stated for a perfect crystal only.
- **Temperature dependence of ΔH and ΔS**: assumed constant near 0 °C and
  over the four-case ranges, as said on screen.

## References

- NCERT Chemistry Part I, Class 11, Unit 5 *Thermodynamics*, §5.6:
  Δ_fus H of water, the entropy and Gibbs criteria, ΔrG° = −RT ln K.
- NIST Chemistry WebBook and CRC Handbook: formation enthalpies and standard
  entropies for H₂O₂, O₃, CaCO₃; Δ_f G° of diamond.
- P. Atkins & J. de Paula, *Physical Chemistry*, ch. 3–5 (entropy, Gibbs
  energy, equilibrium).
- OpenStax *Chemistry 2e*, ch. 16 (thermodynamics).
- The brief, [assets/references/idea.pdf](assets/references/idea.pdf).
