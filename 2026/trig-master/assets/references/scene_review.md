# Scene and narration review — 7 December 2026

**Trigonometry — The Complete Master Class** joins the two published parts of the Visual Trigonometry series into one lesson:

- Part 1, https://youtu.be/YJ_o45Lllcc: published scenes 01–09.
- Part 2, https://youtu.be/9whC6gNXqlI: published scenes 10–17.

It is a Class 11–12 lesson (NCERT XI Ch. 3, XII Ch. 2). Its central question is **"how did a turning circle become a wave?"**. Scene 10 answers it on screen, and scene 25 answers it in words.

The 16 published lesson and closing animations are kept with layout fixes; scene 01 now has a new 3D opening. Nine new scenes add the syllabus topics the two parts skipped:

| Scene | Topic |
|---|---|
| 03 | Radian measure |
| 09 | Allied angles |
| 11 | Graphs of tan, cot, sec and cosec |
| 14 | Principal values |
| 15 | General solutions |
| 17 | Identities at work |
| 18 | Harmonic form |
| 20 | Solving a triangle |
| 22 | Beats |

The first merged version had 6,474 narration words over 46:36. The opening redesign below updates the current film to 6,357 words over 45:53.5. The two published narrations are kept for reference in `published_two_part_narration.md`. The Part 1 → Part 2 bridge text is in `published_split_bridges.md`; it was removed, so the film runs straight on.

## Follow-up layout review — 7 December 2026

The merged 26-scene project was reviewed again from its current source. Useful worked examples, formula derivations and summary tables were retained. No narration or chapter duration was changed.

| Scene | Follow-up change |
|---|---|
| 03 — Radian measure | Moved the minute-hand length below the clock face, so the moving hand cannot cross the text, including during the closing hold. |
| 11 — Other graphs | Fade out “tan 90° undefined” before the graph ticks appear. Put the secant no-solution example above the plot alongside its formula, clear of the −π tick and graph branches. |
| 13 — Inverse trig | Wrapped “horizontal position → angle” over two lines so the explanation stays inside the arccos card. |
| 14 — Principal values | Put the coordinate callout above the graph, clear of the −π/2 tick, reflected curve and mirror line. |
| 16 — Identities | Fixed shared matching-transform cleanup: old Pythagorean and addition formulas were left as detached glyph groups, overlapping every later section. Matching transforms now stay intact when the scene gathers animation objects. Shortened the half-angle arrow to clear the first fraction. |
| 19 — Non-right triangles | Moved the base label c above its side, leaving the projection braces below the side unobstructed. |
| 20 — Solving a triangle | Increased the clearance of b = 5 from the sloping side, keeping the complete label outside the triangle. |
| Shared labels | Axis ticks in scenes 11, 14, 15, 17 and 18, and clock numerals in scene 03, now participate in overlap checks. They were incorrectly marked decorative; only true decorative duplicates remain excluded. |

The strengthened audit exposed ten collision reports across repeated plays in scenes 11 and 14. These corresponded to three distinct placement/transition problems, rather than ten different mistakes. The card overflow and clock-hand crossing were found visually; text-to-text collision checks alone cannot find either.

Follow-up validation:

- Motion text/frame checks cover all 26 scenes in batches: **0 reported collisions or frame violations** after the fixes.
- Fresh storyboards cover all 26 scenes. Scene 16 was captured again after matching-transform cleanup; the earlier ghosted formulas were a real defect, not deliberate background information.
- `utils.transform_cleanup_audit`: **3 cases passed**, covering copied formulas, nested matching transforms and ordinary grouped fades. This check is included in `python main.py check`.
- Mathematical checks: **103 model checks**, **404 geometry contracts**, **71 spoken values and 18 narration claims** passed.
- Targeted timing checks: scenes 03 and 11 at 15/30 fps; scenes 13 and 14 at 15 fps; scene 16 at 15/30 fps. All passed. All 17 legacy scenes retain exactly the same authored block times; their source hashes were refreshed where needed.
- A normal Cairo **480p/15 fps transition excerpt** from scene 11 rendered successfully.

[Open the 26-scene gallery and seven before/after comparisons](../../output/layout-review-20261207/index.html). The gallery includes the rendered transition excerpt. No full-film render or recorded-voiceover sync was performed in this follow-up.

## Opening redesign — 7 December 2026

Scene 01 has been replaced with a new 3D laboratory exhibit, rather than the
published heartbeat/pendulum/Ferris-wheel sequence. A brass-rimmed metal rotor
on a shaded pedestal carries a gold marker. Its height is recorded on a framed
glass panel. One complete turn draws one sine period. The camera aligns with
the recording plane for an exact height comparison, then freezes a right
triangle before the Data Alchemist title and welcome. A final turning ray
connects directly to scene 02.

The new voiceover has **115 words over 55.7 seconds**. Scenes 02–26 retain their
spoken text and individual durations. The film is now **45:53.5**, with **6,357
words**; generated narration, beat files, cue sheets, animation plan and the
YouTube chapter list use the new opening length. Record a new scene-01 voiceover.

The opening uses the existing projected-3D Stage, so it works inside FullVideo
without changing camera type. Model checks cover the recorder's world height,
front-plane depth, level screen projection and perpendicular triangle legs.
The earlier layout gallery is a record of the preceding review;
[the new opening preview](../../output/new-opening/index.html) shows this version.

Opening validation completed:

- Motion layout audit: **0 text collisions or clipped essential objects**.
- Visual geometry audit: **457 contracts passed**, including the new 3D rotor/recorder checks.
- Narration checks: **71 spoken values and 18 claims passed**; delivery anchors and all eight new beat exports validated.
- Opening timing: passed at **15 and 30 fps**. The complete visual preview rendered at **854 × 480, 15 fps, 836 frames (55.73 seconds)**.
- FullVideo integration through the first two chapters: **136.933 seconds versus 136.900 planned**, with **no stray objects** after the transition.
- Scenes 02–26 retain their exact narration, individual durations and legacy block measurements. Their film timestamps were regenerated for the shorter opening.

## Opening examples added — 8 December 2026

The approved rotor, recorder and triangle sequence remains first. Two new
3D exhibits now sit between that sequence and the Data Alchemist welcome:

- A brass pendulum on a steel frame swings beside a recessed glass monitor.
  The plotted quantity is its angle. The small-angle model is sinusoidal;
  the 0.20-radian amplitude keeps sin θ ≈ θ within 0.7%.
- A lit, faceted heart model pulses beside a thick 3D ECG monitor. The
  illustrative repeating P–QRS–T trace is visibly different from a sine
  wave. Narration connects these richer signals to sine waves without
  claiming the heartbeat itself has a sinusoidal waveform.

Each exhibit occupies its own shot. The camera moves through perspective,
models have depth and shaded materials, and captions sit clear of the props.
The welcome now starts at **54.6 seconds**. Scene 01 has **153 words, ten
beats and a 74.2-second duration**; the film totals **46:12 (6,395 words)**.
All narration exports, cue sheets and YouTube chapter timestamps were
regenerated. Scenes 02–26 retain their exact narration and durations.

[Watch the updated opening and see its key frames](../../output/new-opening-examples/index.html).
The earlier opening preview remains available as a record of the first design.
Record the revised [scene-01 voiceover](../narration/scene_01.txt).

Validation:

- Motion layout audit: **0 text collisions or clipped essential objects**.
- Visual geometry audit: **565 contracts passed**, including fixed pendulum
  length, agreement between the swing and angle plot, small-angle validity,
  ECG periodicity, seam continuity, non-sinusoidal signal content and
  monitor paint order throughout the camera movement.
- Narration checks: **71 spoken values and 18 claims passed**; delivery anchors
  and all ten opening beat exports validated.
- Opening timing: passed at **15 and 30 fps** after reserving the closing
  fade's frame boundary in the final cue.
- FullVideo integration through scene 02: passed, with **no stray objects**.
- All sixteen legacy scene measurements remain valid.
- Complete visual preview: **854 × 480, 15 fps, 1,113 frames (74.2 seconds)**.
  Actual video inspection caught the opaque monitor glass covering portions
  of a growing trace; explicit screen-ink paint order fixes this, and 54
  additional camera/trace combinations now guard against recurrence.

## How the review was done

Each scene was checked as follows:

- **Timing:** `utils.timing_audit` at 15 fps; the scene must land on its narration-derived length.
- **Static layout:** `utils.layout_audit`, with 0 issues required.
- **Motion layout:** `utils.layout_audit --motion`, with 0 issues required. In-flight morphs are skipped, but fades and `.animate` moves are checked.
- **Storyboards and contact sheets:** looked at by hand, frame by frame.
- **New scenes:** every number comes from `utils.trig_models`. `utils.trig_data` checks all 71 spoken numbers and 18 claims against the narration. `utils.visual_contract_audit` checks the drawn geometry (565 checks after the opening examples were added).

The published scenes keep their literal values. They are paced by `manim_scenes/legacy.py`, which stretches each block's plays and holds to the new beat lengths. Plays are capped at 2.2× their published speed. The rest of the time goes to holds.

## All 26 scenes

| Scene | Origin | Review and resulting change |
|---|---|---|
| 01 — Hook | new 3D opening | A shaded laboratory rotor records one sine period on a glass panel, then freezes a triangle. 3D pendulum and heartbeat exhibits precede the welcome. New narration, title and transition into angles. Recorder, triangle, pendulum and ECG geometry are contract-checked. |
| 02 — Angles | P1 02 | Moved the degree readout below the turning arm. Moved the radian label clear of the arc. The narration now defines one radian as arc = radius before naming 57.3°. |
| 03 — Radian measure | **new** | π rad = 180°. 40°20′ → 121π/540 ≈ 0.704 rad. 6 rad ≈ 343.8°. l = rθ on an arc of radius 1.5 cm. Degree trap: plugging 240 into l = rθ gives 360 cm. Re-laid out example 3 so the question leaves before the turn arrives. |
| 04 — Coordinates and Pythagoras | P1 03 | The heading now fades before the axes arrive. The "x · horizontal" label moved to the middle of the axis, so the travelling (3, 2) tag never crosses it. |
| 05 — Ratios | P1 04 | The ratio column fades out before the formula triangle comes in (they used to crossfade). |
| 06 — Six functions | P1 05 | Smaller triangle, (−5.6, −2.0). The reciprocal expansions moved up and are right-aligned inside the safe area; no text overlaps. |
| 07 — Special angles | P1 06 | The Pythagoras lines leave before the 1 : √3 : 2 pattern arrives. The label was shortened to "SIDES OPPOSITE 30° : 60° : 90°" because the old label ran off the right edge. |
| 08 — Unit circle | P1 07 | No change to the picture; retimed. |
| 09 — Allied angles | **new** | ASTC signs. Reflections of 30° in the y axis, the origin, the x axis and y = x land at 150°, 210°, −30° and 60°; each is contract-checked against the model. Worked examples: cos 210° = −√3/2 and sin 765° = √2/2. The angle tag is nudged off the ray. The mirror plays are split into fade-then-move. |
| 10 — Unrolling the circle | P1 08 | The graph's vertical unit now equals the circle radius, so the projector is level (contract-checked). The phase equation moved below the graph. This is where the central question is answered visually. |
| 11 — Other graphs | **new** | Tangent-line construction: the extended radius meets x = 1 at height tan θ (contract-checked). Graphs of tan, cosec and sec, with asymptotes where the denominators vanish. Domain and range table. |
| 12 — Wave controls | P1 09 | The heading fades before the formula is written. Each explanation now sits directly under its control name. |
| 13 — Inverse trig | P2 10 | The "many angles" row fades before the principal branch and range label arrive. |
| 14 — Principal values | **new** | The sin⁻¹ graph is drawn as the reflection of the principal sine piece in y = x (every point checked: sin y = x). Worked values: sin⁻¹(−½) = −π/6 and cos⁻¹(−½) = 2π/3. The rule cos⁻¹(−x) = π − cos⁻¹x. The trap sin⁻¹(sin 3π/5) = 2π/5, not 3π/5. Fades always come before moves. |
| 15 — General solutions | **new** | Crossings of y = ½ on [−2π, 3π]. The drawn crossings equal the graph's crossings (contract-checked). From +2π hops and mirror pairs to nπ + (−1)ⁿπ/6. The three general forms. Worked example: 2cos²x + 3 sin x = 0 → sin x = −½ (sin x = 2 rejected on a range bar), checked on the graph. |
| 16 — Identities | P2 11 | Four crossfades are split, so the old content leaves before the new arrives. The storm rows fit the safe width. The definitions grid moved down. |
| 17 — Identities at work | **new** | The trap sin(A+B) ≠ sin A + sin B is shown as bars. Worked values: sin 15° = (√6 − √2)/4 ≈ 0.2588, checked against the zoomed unit circle, and tan 15° = 2 − √3. sin 3x = 3 sin x − 4 sin³x is derived and tested at 30°. |
| 18 — Harmonic form | **new** | Max of 3 sin x + 4 cos x: the "7" trap, then the arrows 3 ⊥ 4 laid head to tail give 5. Arrow lengths, perpendicularity, height and the shared graph scale are contract-checked at 17 angles. α ≈ 53.13°; the maximum is at x ≈ 36.87°. General bound √(a² + b²). |
| 19 — Non-right triangles | P2 12 | No change to the picture; retimed. |
| 20 — Solving a triangle | **new** | b = 5, c = 8, A = 60° gives a = 7, B ≈ 38.2°, C ≈ 81.8°, area 10√3 ≈ 17.3. The triangle is drawn to scale (sides and angles contract-checked). The ambiguous twin 141.8° is rejected because b < a. A prediction panel opens the scene. |
| 21 — Real sound | P2 13 | The card content is fitted inside its box. |
| 22 — Beats | **new** | Two close tones and their sum, with an outline that bounds the sum and touches it once per beat (contract-checked). The sum-to-product identity with its two factors named. 440 Hz and 442 Hz give 2 beats per second; live tuning. |
| 23 — Fourier | P2 14 | The heading fades before the axes and title arrive. `frequency_name` sits below the bar labels. |
| 24 — Euler | P2 15 | The θ = 2π label fades before θ = π arrives. |
| 25 — Synthesis | P2 16 | No change to the picture. The narration now walks the course map in order and answers the central question in words. |
| 26 — Subscribe | P2 17 | Retimed; closing line updated. |

## Engine fixes found during review

- `common.cue` and `legacy._allocate` never wait less than one frame. This removed the "duration too short" warnings at 15 fps.
- `utils.timing_audit` wraps the legacy `end_scene` as well as the shared one. Scene 26 failed without this.
- `utils.layout_audit` skips text that is mid-morph inside a true `Transform`. Fades and `.animate` moves are still audited.

## Not done

- No full-film render.
- No recorded audio or audio sync.
- No commit.

Chapter times are computed from the narration. Re-measure them once the voice is recorded.
