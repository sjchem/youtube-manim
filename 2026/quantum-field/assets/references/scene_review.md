# QFT documentary review — 29 November 2026

The source brief is the 33-page **Electricity Quantum Explanation.pdf**, whose actual documentary is *What Is a Quantum Field Really? The Hidden Foundation of Reality*. A copy is preserved as [creative_brief.pdf](creative_brief.pdf); the animation source is the `quantum-field` project.

## Editorial structure

The 39 original sequences are assembled into **24 public render scenes**. All 13 chapter boundaries and all 241 beat slots are retained. The [merge map](scene_merge_map.md) identifies every original sequence. Public scenes begin directly on their animation, without recurring top headings, and use one narration track. Internal sequences keep their own visual transitions and cue offsets.

The clean and tagged narration, beat recordings, cue JSON, animation plan, README commands and YouTube chapters use the 24-scene numbering. Each cue also records its original sequence and beat number. Chapter times are regenerated on narration export. Fewer render jobs simplify editing; they do not make the same 40-minute film substantially cheaper to render.

## Scientific and visual corrections

- **Quantum mechanics and relativity (scene 4):** describe the Schrödinger equation shown as a nonrelativistic approximation. The limitation is a fixed-particle description, not a failure of quantum mechanics itself.
- **Antimatter (scene 5):** distinguish the historical negative-energy solutions from positive physical energies of antiparticles. The explanatory label uses two short lines in the right column. The energy-gap annotation clears the horizontal axis, and the equation has a gutter beside the plotted branch.
- **Double slit (scene 9):** wave fronts now propagate continuously. Their arc endpoints stay inside the diagram instead of passing beyond the top and bottom of the frame. Detections remain discrete samples of the computed interference pattern; no definite particle path through one slit is drawn.
- **Vacuum energy (scene 12):** scale all computed cutoff bars to a common visible range. They remain proportional to the computed values and no longer flatten at a height cap or extend beyond the picture.
- **Casimir effect (scene 13):** explain changed electromagnetic boundary conditions and separation-dependent energy. Replace the overly absolute “outside: every mode” wording with short mode labels.
- **Vacuum sampling (scene 14):** shorten the histogram labels and explicitly call the generated comparison schematic; it is not raw experimental data.
- **Entanglement and causality (scenes 15–16):** retain the singlet example while making clear that opposite same-axis outcomes alone do not establish entanglement. Local operations cannot be used to send a faster-than-light signal. The 2022 vacuum-correlation experiment remains distinguished from a Bell test.
- **QCD mass (scene 22):** describe strong-interaction energy, and the absence of a direct photon self-coupling, without implying that photon–photon scattering is impossible.
- **Open questions (scene 23):** the lack of an experimentally established quantum-gravity theory does not imply that quantum information itself lacks experimental support.
- **Packaging:** avoid calling every quoted measurement a calculated prediction. Use a question about fields for the thumbnail rather than suggesting particles are not physical things.

## Visual review

Sampled compositions cover every public scene, including all 39 source sequences. Existing three-dimensional props, warm field packets, mode ladders, detector clicks, spacetime diagrams, Higgs potential, lattice models and the returning hand are retained. The palette consistently separates matter/electrons, photons, gluons and quantum abstractions. Text remains concise and the narration supplies the explanation.

The layout audit samples intermediate animation states and live stage motion as well as completed compositions. The double-slit arcs and vacuum-energy bars are marked as essential geometry for frame-boundary checks. Native previews check the actual moving double-slit source and the projected field renderer. Timing checks cover 15 and 30 fps, with separate merged-film boundary checks. Results and original-file backups are saved in `output/review/2026-11-29/`; this review does not claim a new full 1440p episode render or recorded voice synchronization.

## Source checks

- [David Tong, Free Fields](https://www.damtp.cam.ac.uk/user/tong/qft/qfthtml/S2.html): mode quantization, field operators and distributions.
- [David Tong, Quantizing the Dirac Field](https://www.damtp.cam.ac.uk/user/tong/qft/qfthtml/S5.html): particles, antiparticles and the interpretation of the negative-frequency solutions.
- [Settembrini et al., vacuum-field correlations](https://arxiv.org/abs/2111.02377): the spacelike-correlation experiment; its scope is not an operational faster-than-light signal.
- [Fan et al., Measurement of the Electron Magnetic Moment](https://arxiv.org/abs/2209.13084): the quoted precision measurement.
- [CERN on the Higgs and proton mass](https://cern-courier.web.cern.ch/a/the-higgs-adventure-five-years-in/): distinguish elementary-particle mass terms from most hadronic mass.
- [Clay Mathematics Institute, Yang–Mills and the mass gap](https://www.claymath.org/millennium/yang-mills-the-maths-gap/): the open mathematical problem.
- [2026 trapped-ion timelike-Unruh demonstration](https://journals.aps.org/prl/accepted/10.1103/fckc-3kbv): a simulator result remains distinct from directly carrying a detector on a uniformly accelerated trajectory through the Minkowski vacuum. The documentary retains that distinction.

## Minimal-text visual pass

The recurring scene headings are disabled in the shared scene lifecycle. The film retains its single centered identity card. Shortened 123 labels in 36 authored sequences, leaving equations, names, units and scientific qualifiers where needed. Removed four explanatory lines from the field-operator/state comparison, leaving the two symbols and concise identifiers. The narration, delivery tags, beat offsets and 24-scene structure are unchanged.

Opening questions and final recap prompts now appear one at a time over moving 3D field sheets. The closing paragraph is replaced by three short phrases, with the full conclusion spoken in narration. The electro-optic sampling crystal in scene 14 now uses shaded, perspective-projected 3D faces with internal optical guides and a gentle camera sway; the probe pulse reaches the detector, which flashes in response, while the polarization arrow shows the measured rotation. Its histogram remains explicitly schematic.

Validation and visual previews for this pass are stored in `output/review/2026-11-29-minimal/`. Earlier review artifacts and originals remain in `output/review/2026-11-29/`.

## Scene 1 edge clearance follow-up

Moved the five field names into an inset left column, wrapping “electromagnetic field” onto two lines. Shifted the stack right, reduced its size and vertical spacing, and kept a clear gutter between names and moving meshes. Raised the excitation/vacuum/observer prompts and the closing field surface.

Moved the cells, DNA, atom, nucleus and proton captions from the lower edge to a consistent higher baseline. Reduced and raised the cell patch, DNA model and atom cloud so they clear the caption strip. No narration, delivery tags or beat timings changed. Review frames and the focused production-animation preview are in `output/review/2026-11-29-scene01-safe/`.

## Whole-film safe-area review — 30 November 2026

The reported clipping in scenes 2, 3 and 5 prompted a review of all 24 public scenes. Every scene now reapplies its intended camera view at startup, including an 8% guard band around the authored 16×9 composition. Layout checks measure the actual camera rather than assuming it matches the logical design dimensions. The optional `--safe-area` check also protects text from the lower player controls; `python main.py check` includes it. Pills, panels and glowing equation borders are audited as geometry, so their borders cannot be ignored while their text passes.

The scalar/vector identifiers are raised and shortened to the essential terms. The wind example now uses a gently turning 3D slice with fewer arrows. Scene 3 uses three moving 3D models in compact panels, with short labels, and an inset Michelson–Morley date box. Scene 5's relativistic energy relation fits its right-hand column. The renormalization bars use a compact common scale and a raised baseline to keep labels and the caption separate. Lower captions and individual equations in the oscillator, photon, vacuum, Casimir, entanglement, proton-mass, simulation and concluding sequences were repositioned or resized where necessary.

Reviewed public storyboard frames from the supplied [Ben Ward Explains reference](https://www.youtube.com/watch?v=aaTM78VBZnM&t=804s), including the region near 13:24. The presentation uses isolated models, restrained labels and progressive graph reveals. No third-party video or artwork was added to this project. Narration, delivery tags, all 241 beats and the 24-scene structure are retained.

Final camera/profile probes, sampled safe-area checks, timing reports, contact sheets and focused production-animation previews are stored in `output/review/2026-11-30-safe-area/`. Earlier reviews and backups remain available.
