# Science notes

Every number below is computed or stored in `utils/physics_models.py`; `utils/wave_data.py` checks the narration against it.

| Scene | Claim | Basis | Status |
|---|---|---|---|
| 01 | More than 15 million degrees in the core | 15.7 million K, standard solar model ([overview](https://en.wikipedia.org/wiki/Solar_core)) | established |
| 01, 03 | Protons turn back far from touching; about 20 m on a hill as tall as Everest | average energy 1.5 kT = 2.0 keV; hill 856 keV for two protons side by side (radius 0.84 fm); 8,849 m × 2.0 / 856 = 21 m | computed. "The height" depends on where "touching" is put |
| 03 | Not even one proton in the whole Sun could go over the top | share of pairs above 856 keV ≈ 10⁻²⁷³; protons in the Sun ≈ 10⁵⁷ | computed from Maxwell's tail |
| 03 | Eddington's "hotter place" | *The Internal Constitution of the Stars* (1926) ([quotation](https://en.wikiquote.org/wiki/Arthur_Eddington)) | quotation, paraphrased in the voice |
| 04 | Collapse in about 16 trillionths of a second | r³ / (4 rₑ² c) from the Bohr radius = 15.6 ps | classical estimate. The number of turns on screen is an illustration |
| 05 | The colleague (Peter Debye) who called such talk childish | Felix Bloch's recollection, decades later ([text](https://arxiv.org/pdf/1512.04361), [background](https://galileo-unbound.blog/tag/wave-mechanics/)) | recollection; the film says "as a student in the room remembered it" |
| 05, 08 | Papers received 27 January to 21 June 1926 | *Annalen der Physik* 79–81 | history |
| 06 | The wave curls slower over high land | local wavenumber ∝ √(E − V) | picture of a slowly changing landscape |
| 07 | An ordinary wave held between walls goes flat for an instant; a turning one does not | sin(kx)·cos(ωt) against sin(kx)·e^(−iωt) | exact |
| 07 | A quarter turn in the corkscrew | Multiplying by *i* rotates the complex value by 90 degrees. The plot uses one axis for position and two for the real and imaginary parts ([OpenStax](https://openstax.org/books/university-physics-volume-3/pages/7-1-wave-functions)) | visual representation |
| 08 | Descartes, 1637 | *La Géométrie* | history |
| 08 | "What is unpleasant here… is the use of complex numbers" | Schrödinger to Lorentz, 6 June 1926 ([translation](https://erenow.org/common/letters-on-wave-mechanics/21.php), [discussion](https://arxiv.org/pdf/2602.09397)) | quotation, shortened at the dots |
| 08 | Energy is how fast the wave turns | E = ħω | established. The zero of energy, and so the absolute rate, is a convention; differences are what count |
| 09 | The atom's size is a balance | energy of a 1s-shaped wave of size *a*: 13.6 (1/a² − 2/a) eV, least at one Bohr radius | exact for this family of shapes |
| 09 | 656 nm | 3 → 2 line of hydrogen | established (simple Bohr value) |
| 10 | Over a thousand kilometres after one second | a Gaussian packet with a spread of 0.05 nm grows to 2,300 km (twice the spread) | computed |
| 11 | One electron at a time, Italy and later Japan | [Merli, Missiroli and Pozzi](https://en.wikipedia.org/wiki/Merli%E2%80%93Missiroli%E2%80%93Pozzi_experiment) 1974/76; [Tonomura et al., 1989](https://www.famaf.unc.edu.ar/~gcas/cuantica1/tonomura89-young_e-.pdf) | established. Both used a charged wire (a biprism) that splits the beam, not two slits; the picture shows the two-slit version |
| 12 | The footnote | M. Born, *Z. Phys.* 37, 863 (received 25 June 1926), footnote added in proof ([translation](https://www.neo-classical-physics.info/uploads/3/0/6/5/3065888/born_-_qm_for_collisions_i.pdf)) | history |
| 12 | Einstein: God does not play dice | letter to Born, 4 December 1926 | paraphrase |
| 13 | About 11 % gets through | split-step solution of the time-dependent equation: 0.55 eV packet, 1 eV wall, 0.5 nm; checked against the exact formula | computed |
| 13 | Memory-chip walls under 10 nm | tunnel oxide of flash memory, about 7–9 nm | established for flash memory |
| 14 | Atkinson and Houtermans, 1929 | *Z. Phys.* 54, 656 | history |
| 14 | About one in six million | Gamow factor e^(−√(E_G/E)) for E = 1.5 kT | the leak alone; nuclear effects left out. The pairs that do react mostly have about three times that energy (near 6 keV) |
| 14 | A proton waits for billions of years | mean waiting time in the core, about 9 billion years (textbook value) | order of magnitude |
| 14 | About 600 million tonnes a second | luminosity / (0.0071 c²) | computed |
| 14 | The walk under the stars | Houtermans's own story ([biography](https://en.wikipedia.org/wiki/Fritz_Houtermans)) | anecdote; labelled on screen as his telling |
| 14 | The core makes less heat per litre than a body | 0.28 W against about 1.4 W (100 W in 70 litres) | computed; the model value at the very centre |
| 15 | 2021: one real-number formulation fails a proposed test | [Renou et al., *Nature* 600, 625 (2021)](https://www.nature.com/articles/s41586-021-04160-4) | the result assumes particular rules for combining separate systems |
| 15 | Since then: theories with real numbers only | [Hoffreumon and Woods, 2025](https://arxiv.org/abs/2504.02808); [Hita et al., *PRL* 2026](https://journals.aps.org/prl/abstract/10.1103/4k13-sdjh); [Quanta's report](https://www.quantamagazine.org/physicists-take-the-imaginary-numbers-out-of-quantum-mechanics-20251107/) | these formulations use different rules for combining systems |
| 16 | Many thousands of years to get out, about eight minutes to us | random walk of light in the Sun (estimates vary, commonly 10⁴–10⁵ years); 1 au / c | order of magnitude; computed |

**Not confirmed from a primary source:** the exact village Schrödinger stayed in (the film says only "the Swiss Alps"), and the wording of
Houtermans's story, which exists in several versions.
