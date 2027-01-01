# Science notes

Constants: CODATA 2018 (h, e, mₑ, c). ħ²/2mₑ = 0.0381 eV nm²; h²/8mₑ = 0.376 eV nm².

| Scene | Model on screen | Source or basis |
|---|---|---|
| 01, 02, 12, 13, 14 | Diameter of a CdSe dot from its first absorption peak, a fourth-order fit | [Yu, Qu, Guo and Peng, *Chem. Mater.* **15**, 2854 (2003)](https://doi.org/10.1021/cm034081k) |
| 02, 12 | Round crystals cut from the zinc-blende lattice, a = 0.605 nm; Cd–Se bond 0.262 nm. Real dots may also be wurtzite, with facets and ligands | Standard lattice constant |
| 13 | Bulk gap of CdSe 1.74 eV at room temperature | Standard value |
| 13 | "Simple box": bulk gap + electron and hole in a sphere with perfect walls − 1.786 e²/(4πε₀εr); m = 0.13 and 0.45, ε = 10.6 | Brus, *J. Chem. Phys.* **80**, 4403 (1984) |
| 03 | λ = h/p; fcc ring radii √3 : √4 : √8 : √11 | de Broglie's thesis (1924); Davisson and Germer, *Phys. Rev.* **30**, 705 (1927); G. P. Thomson, *Proc. R. Soc. A* **117**, 600 (1928) |
| 05 | The equation is stated as a guess, not derived | Schrödinger, *Ann. Phys.* (1926) |
| 06 | Exact matched solution: hard walls, a floor step at 1.8 nm, total energy 4 eV | Solved in `sch_models.Step`, tested against the equation |
| 07 | 4,000 seeded positions drawn from \|ψ₃\|² | Born, *Z. Phys.* **37**, 863 (1926) |
| 08–09 | Numerical integration from the left wall; the nth state fits n half-wavelengths | `sch_models.shoot`, [OpenStax particle in a box](https://openstax.org/books/university-physics-volume-3/pages/7-4-the-quantum-particle-in-a-box) |
| 11 | 0.15 kg at 30 m/s: 1.5 × 10⁻³⁴ m; proton 1.7 × 10⁻¹⁵ m | Calculated |
| 14 | Growth curve is illustrative, between two real sizes | — |
| 14 | Ekimov: dots in glass; Brus: dots in a liquid; Bawendi: dots of exact size | [The Nobel Prize in Chemistry 2023](https://www.nobelprize.org/prizes/chemistry/2023/summary/) |
| 14 | QLED LCD cutaway. Blue LED light reaches the film; the dots supply red and green, and some blue continues on to the LCD and filters | [MIT News](https://news.mit.edu/2014/startup-quantum-dot-tv-displays-1119), [Hisense display guide](https://uk.hisense.com/news-and-blogs/hisense-explains-quantum-dot) |
| 15 | Hydrogen orbitals 1s, 2p, 3d seen through their whole depth; −13.6 eV/n² | Textbook solutions |
| 16 | −1.51 − (−3.40) ≈ 1.89 eV; 1240 ÷ 1.89 ≈ 656 nm. The cloud is an illustration in this colour | [OpenStax hydrogen spectrum](https://openstax.org/books/university-physics-volume-3/pages/6-4-bohrs-model-of-the-hydrogen-atom) |
| 17 | ψ₁, ψ₂ with e^(−iEt/ħ); equal mix rocks with period h/(E₂ − E₁) = 3.67 fs | Calculated |
| 18 | Packet: 0.55 eV, wall 1.0 eV, 0.45 nm thick, split-step Fourier method; 15 % passes, close to the exact plane-wave formula | `sch_models.Tunnel` |
| 18 | Needle: work function 4.5 eV, atoms 0.29 nm apart, each standing out 0.03 nm | Binnig, Rohrer, Gerber and Weibel, *Phys. Rev. Lett.* **49**, 57 (1982) |

## Simplifications

- Glow and absorption share one wavelength. The Stokes shift of real dots is ignored.
- The narration speaks of one electron. The hole it leaves is included only in the
  "simple box" curve of scene 13.
- ψ in the box is one-dimensional. Real dots are round, and the lowest wave is sin(πr/R)/r.
- Scene 12 cuts the lower part of the fall and marks the cut.
