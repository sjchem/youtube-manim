# Science notes — What Is the Higgs Boson Really?

Every value below is computed in `utils/physics_models.py`; `python -m utils.physics_models`
re-checks the textbook ones and `python -m utils.higgs_data` checks that the narration says
the same thing (58 spoken numbers, 19 claims). Masses, widths and branching ratios: PDG 2024
(Phys. Rev. D 110, 030001) and the LHC Higgs Cross Section Working Group (CERN Yellow Report 4).
Constants: CODATA 2018.

## Numbers the film states

| Claim on screen / in narration | Model value | Basis |
|---|---|---|
| Higgs boson ≈ 125 GeV | 125.20 GeV | PDG 2024 |
| Field's vacuum value ≈ 246 GeV | v = (√2 G_F)^(−1/2) = 246.22 GeV | Fermi constant |
| Self-coupling λ ≈ 0.13 | m_H² / 2v² = 0.129 | tree level |
| Top quark has an order-one Yukawa coupling | y_t = √2 m_t / v = 0.991 | |
| Top vs electron "hundreds of thousands of times" | m_t / m_e ≈ 337 700 | |
| Neutrino "at least a million times lighter" | m_e / 0.45 eV ≈ 1.14 × 10⁶ | KATRIN 2025 upper limit |
| Hierarchy "one hundred thousand trillion" | log₁₀(E_Planck / m_H) = 17 | E_Planck = 1.22 × 10¹⁹ GeV |
| Crossover ≈ 10⁻¹¹ s, ≈ 2 × 10¹⁵ K | 9.2 × 10⁻¹² s, 1.85 × 10¹⁵ K at T ≈ 159.5 GeV | D'Onofrio & Rummukainen 2016, g* = 106.75 |
| Higgs lifetime ≈ 1.6 × 10⁻²² s; light goes ≈ 50 fm | ħ/Γ with Γ = 4.1 MeV; cτ = 48 fm | SM width |
| ≈ 2 in 1 000 decays to two photons | BR(γγ) = 2.27 × 10⁻³ | YR4 |
| Four leptons ≈ 1 in 8 000 | 1 / (BR(ZZ) · BR(Z→ee,μμ)²) ≈ 1 in 8 400 | YR4, PDG |
| LHC 2012: 4 TeV per beam; ≈ 8 m/s slower than light | c(1 − β) = 8.2 m/s | γ = E / m_p |
| ≈ 11 245 laps every second | c / 26 659 m | |
| ≈ 5 × 10⁸ collisions per second in 2012 | L σ_inel = 7.7 × 10³³ cm⁻² s⁻¹ × 74.7 mb | TOTEM |
| ≈ 3 billion collisions per Higgs | σ_inel / σ_H = 74.7 mb / 22.1 pb | YR4, 8 TeV |
| Local five sigma ≈ 1 in 3.5 million | one-sided p = 2.87 × 10⁻⁷ | |
| Your electrons ≈ 20 g of 70 kg | Z/A of a typical body × m_e / u | illustrative composition |
| Directly from the Higgs field < 1 kg | electrons + valence-quark rest masses ≈ 0.78 kg | illustrative |
| Quarks ≈ 1 % of a proton | (2m_u + m_d) / m_p = 0.96 % | MS-bar masses at 2 GeV |
| Electron 10× lighter → atom 10× wider | a₀ ∝ 1/m_e | Bohr radius |
| FCC "more than three times longer" | 90.7 km / 26.659 km = 3.40 | FCC feasibility study 2025 |
| Universe 13.8 billion years | | Planck 2018 |

## Simplifications to keep in mind

- **"Quarks are 1 % of the proton"** compares current-quark masses with the proton mass. In QCD the
  proton's mass comes from the quark and gluon energy and the trace anomaly; the quark-mass term
  contributes roughly 1–10 % depending on how it is defined (the σ-terms). The film flags "a simplified
  picture: mass is not neat slices" on screen.
- **The electroweak "transition"** is drawn as a hat that forms as the universe cools. For a 125 GeV
  Higgs the Standard Model has a smooth crossover, not a phase transition, and the scene says so.
- **Mass from the Higgs field** applies to the elementary particles (W, Z, quarks, charged leptons).
  Neutrino masses may need something beyond the minimal Higgs mechanism; the film poses that as an open
  question.
- **Vacuum stability.** With the measured top and Higgs masses, the running self-coupling turns negative
  near 10¹⁰–10¹¹ GeV, making our vacuum most likely metastable with a lifetime vastly longer than the age
  of the universe (Degrassi et al. 2012; Buttazzo et al. 2013). The conclusion is sensitive to the top
  mass and to new physics below the Planck scale. The film's curve is a schematic on a squeezed axis.
- **The hierarchy problem** is stated as naturalness: quantum corrections would push the Higgs mass
  toward the highest scale in the theory unless something cancels them. That is a puzzle about
  expectations, not a contradiction with data.
- **Double Higgs production** is roughly a thousand times rarer than single production at the LHC; the
  film only says "far rarer still".


## Review clarifications (6 December 2026)

- A zero vacuum expectation value does not remove a quantum field or its fluctuations.
- The photon gets no rest mass from the Higgs background. Higgs decay to photons
  nevertheless occurs through quantum loops involving charged particles:
  [CMS explanation](https://cms.cern/news/higgs-not-yet-flipping/).
- The hat is a two-component illustration of field values, not curved physical space.
  Equivalent resting points have the same potential energy; motion has kinetic energy.
  The Higgs field's internal symmetry is not a compass direction in the room.
- The early-universe sequence shows masses emerging without velocity being reduced
  by the field meter. The Standard Model predicts a smooth crossover:
  [lattice calculation](https://arxiv.org/abs/1508.07161).
- Reconstructed mass peaks have detector broadening. The plotted events are simulated;
  the removed S/√B counter was not a reproduction of ATLAS or CMS statistics.
- Five sigma tests a background hypothesis; it is not the posterior probability that
  the Higgs exists. The local tail probability needs a correction when scanning masses:
  [ATLAS sigma glossary](https://www.atlas.cern/glossary/standard-deviation).
- The 2012 announcement established a new particle consistent with the Higgs;
  [subsequent measurements](https://home.cern/new-results-indicate-that-particle-discovered-at-cern-is-a-higgs-boson/)
  established further Higgs properties.
- The no-Higgs comparison holds other ingredients fixed as a teaching sketch.
  It is not a complete calculation of an alternative universe.
- HL-LHC operation is expected around 2030, while the FCC remains a proposal:
  [CERN strategy](https://director-general.cern/strategy/).

The supplied creative brief guided the five-act story and approximate length.
Public storyboard samples from the reference video were inspected at several
points; its simple reveals and recurring metaphors informed the review. No footage,
illustrations or narration from that video were added to the project.
