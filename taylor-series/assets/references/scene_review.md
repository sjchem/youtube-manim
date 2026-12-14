# Taylor Series — scene review, 13 December 2026

Reviewed the supplied nine-page blueprint, all 22 scene compositions and the
complete narration. The existing geometric demonstrations were worth keeping.
The changes focus on a general audience, shorter on-screen explanations and
accurate limits on what a local model can tell us.

The revised plan is **22 scenes, 2,728 words, 1,258.6 seconds (about 20:59)**.
No scenes were merged. The original source and script are backed up under
`output/review/2026-12-13/originals/` when this revision is installed.

## Changes and decisions

| Scene | Review outcome |
|---|---|
| 01 | Kept the sensor-blackout hook, clear central question and short roadmap. |
| 02 | Introduced derivatives as readings of change; replaced prime notation in the side panel with words. Named the constant-speed circular-orbit assumption and the possibility of an unexpected force. Kept the motion formula with its plain term labels. |
| 03 | Kept the four ghost paths and measured misses. Scoped the improvement claim to this nearby orbit example. |
| 04 | Kept the height/slope knobs; one adjustment is shown at a time. |
| 05 | Kept the short falling-power demonstration, separated from the graph; no extra derivation added. |
| 06 | Put the recipe in words above a smaller coefficient formula. Moved its lower caption to give the box breathing room. |
| 07 | Kept the rectangle-to-triangle distance picture and its short prediction pause. |
| 08 | Kept the two orders and seeded random-pair comparison. |
| 09 | Kept the rotating cube, six-piece explosion and reconstruction. Checked a native rendered motion sample for depth and spacing. |
| 10 | Kept the sliding matching parabola. Replaced the large general summation with three visual instructions; named a finite polynomial and an infinite series separately. |
| 11 | Kept the derivative dial and wave approximation. Reworded claims about nonconstant polynomials and the growing matching region. |
| 12 | Kept the digit-lock calculation and historical timeline. Labelled the calculation as illustrative; removed the claim that every calculator uses this particular Taylor series. |
| 13 | Clarified that the curve is smooth along the real line. Kept the inside/outside comparison and boundary flip. |
| 14 | Made the real/imaginary map self-contained in narration. Scoped the convergence claim to this curve's series. Centred and raised the final 3D view so the concluding caption has its own space. |
| 15 | Kept the moved-anchor challenge and distance picture. |
| 16 | Kept the zoom and zero series. Replaced the claim that the instant knows nothing about the future with the precise observation that its readings miss the rise away from zero. |
| 17 | Kept the bridge and symmetric-spring demonstration. |
| 18 | Kept the lopsided bond and moving average; preserved the simple-model caveat. |
| 19 | Replaced the optimizer update equation with “take a small step downhill”; retained the 3D motion, loss bar and learning-rate comparison. Highlighted the full rule rather than an individual equation symbol. |
| 20 | Replaced the Newton equation with “fit a local bowl / try its bottom”. Specified that a single exact jump applies to the upward-opening parabola shown; more complicated landscapes require care. |
| 21 | Split the six-row recap into two pages of three ideas and simplified its wording. Kept the returning orbit and closing message. |
| 22 | Kept the uncluttered closing card. |

## Validation and evidence

- Syntax checked for all 46 Python files.
- 94 mathematical model checks; 65 spoken numbers and 19 model claims.
- 138 visual contracts and three transform-cleanup cases passed.
- Narration pace and all clean/delivery-tagged exports passed validation.
- All 22 scenes passed sampled mid-animation layout and safe-area checks.
  The initial pass found the scene 06 caption crowding; the corrected layout
  was rerun, along with the final scene 02, 12, 14 and 19 adjustments.
- All 22 scene durations passed at 15 and 30 fps, with no beat overruns or
  excessive closing padding. Final caption edits were also checked separately.
- FullVideo constructed all 22 scenes at 30 fps: 1258.60 seconds,
  zero stray objects. This checks sequence construction, not every raster frame.
- Inspected contact sheets for all 22 existing scenes and new sampled
  compositions for the nine visually revised scenes.
- Inspected three native 854 × 480, 15 fps excerpts: cube separation (09),
  tower/caption movement (14), and gradient descent (19).

Preview files and check logs are in `output/review/2026-12-13/`.
Contact sheets show sampled animation states; they are not full scene renders.
The native clips are silent excerpts used to inspect projection, draw order,
transitions and motion. The complete film has not been raster-rendered or
checked against newly recorded speech. Existing voice recordings, if any,
need replacing for changed lines, followed by `python main.py audio-check`.

All clean scripts, delivery-tagged scripts, per-beat recording text, cue
sheets, animation plans and YouTube chapter markers were regenerated.

## Accuracy references

The analytic-function condition matters: Taylor expansion on a complex disc
is described in [NIST DLMF §1.10(i)](https://dlmf.nist.gov/1.10.i).
This does not turn a finite collection of measurements into a guarantee of
physical prediction. Our particular rational curve's poles and radius are
also checked directly by the project's mathematical model.

The calculator is an illustration of approximation by arithmetic. A real
implementation can include input reduction and separate kernels, as the
[fdlibm sine implementation](https://netlib.org/fdlibm/s_sin.c) demonstrates.

## Scene 14 follow-up — input-plane depth

The green real-axis highlight was forced in front of the full height
landscape, making the convergence circle look raised. The plane, circle,
radii and highlighted interval now share a background layer beneath the
height field. The green fill and line are lighter, the raised field is
quieter during the convergence explanation, and dashed guides connect the
two tower peaks to their pole positions on the circle. Timing and narration
are unchanged. Preview evidence and checks are in
`output/review/2026-12-13-scene14-plane/`.

## Scene 19 follow-up — smooth descent

The original large moves lasted only 0.36 seconds. The first two moves now
unfold over three and two seconds during the introduction of the downhill
rule. The remaining updates use gentler timings and quintic easing, with
zero velocity and acceleration at each measured position. The trail keeps
its completed samples fixed as its tip advances. Ball, trail, surface and
loss meter still use the same gradient-descent positions. Narration, scene
length and the neighbouring scenes remain unchanged. Review evidence is in
`output/review/2026-12-13-scene19-smooth/`.

## Scene 01 follow-up — larger 3D spacecraft

The opening now uses a dedicated vector-mesh spacecraft with a shaded
silver fuselage, curved reflective canopy, swept wings, dorsal fin and
twin blue engines. It is visibly larger than the original flat marker.
A gentle bank reveals its volume while its projected nose follows the
orbit tangent. All faces share a depth sort, and the pose freezes at the
sensor blackout. The reading panels retain their space. The new craft is
specific to the opening; narration and scene timing are unchanged.
Review evidence is in `output/review/2026-12-13-scene01-ship/`.


### Consistent 3D spacecraft — 13 December 2026

Scenes 01, 02, 03, 11, 20, 21 and 22 now share the silver spacecraft mesh, glass canopy, swept wings and twin blue engines. Diagram variants retain compact footprints; the opening retains its larger model. Moving craft update their existing mesh in place, keep their noses tangent to the orbit, and freeze cleanly when motion ends. The closing craft preserves its faint opacity throughout the flight. Narration and scene durations are unchanged.


### Scene 08 label clearance — 13 December 2026

Raised “s before u” within the cyan triangle so the pair marker, its glow and horizontal guide stay below the text. Narration, timing and the diagram data are unchanged.


### Scene 10 graphical inputs — 13 December 2026

Replaced the four boxed input phrases with a clock, glass thermometer, speaker waveform and neural-network slider. Each graphic demonstrates its input as it enters, with a short caption below. The four examples share a spacious row below the Taylor-series explanation. Narration and scene durations are unchanged.


### Scene 17 label spacing — 13 December 2026

Raised the heat label and placed “perfect spring: no expansion” below it using their actual box boundaries and a 0.35-unit gap. The conclusion also clears the upper graph and its entrance animation. Narration and timing are unchanged.
