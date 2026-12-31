# Fourier Series — scene review, 17 December 2026

First edition. I reviewed both briefs (*Details idea with narration* and
*Fourier Series — The Hidden Clocks*), all 16 scene compositions and the full
narration, as a viewer who dislikes maths (sound off: is one thing moving that
tells the story?) and as a student (readable on a phone, formula after its
picture, old panels gone before new ones arrive, arrows and turns going the
way the maths says).

The plan is **16 scenes, 2,193 words, 1,091 seconds (18:11)**, about 121
words per finished minute. The pace is slower than the channel's usual
130–140 on purpose, to leave time to watch the hero motion.

## What changed during the review

- **The brief's lock example now uses the sound's own clocks.** The brief used
  1×, 2×, 3×. The film uses the opening sound's 1×, 3×, 5×. The camera at 2
  then finds nothing, which sets up "odd harmonics only" for the square wave,
  and the mystery sound and the square wave become one story.
- **The heat ring now finishes at 50 °C.** The last snapshot moved from
  s = 2.5 to 4.0. At 2.5 the ring still read 5.2 °C away from the mean, which
  contradicted "flattens to fifty degrees everywhere".
- **The scan row of the picture now crosses a star** (row 30 → 25), so the
  brightness profile shows the fine spike that later disappears.
- **The fan's slow motion is labelled** ("slow motion: 10× slower than life").
  Strobe run times were shortened so the beat no longer overran by 3.6 s.
- **Fixed in scene 16: 3D tags overlapped once the layers turned.** They were
  replaced by one caption per layer. The X-ray became a waterfall view (yaw
  0.25, pitch 0.9), so all three layers are visible at once.
- **Crossfades are now sequential.** Labels at the same spot used to fade in
  and out at the same time (scenes 10, 11, 12, 13), and the layout audit
  caught them overlapping mid-motion.
- **Text in the wrong font was replaced.** Words that LaTeX set in its own
  font ("creeps half a turn each second", "0°", the zero averages) now use
  the lesson's text font.
- **`world_compass` reach is in model units.** In scene 06 it was given in
  screen units, and its lines ran past the camera ring.
- **The chain fades before it freezes.** `freeze()` clears updaters, so a
  later `fade_to` never redrew. Scene 07 fades first, then freezes.
- **A CE 0.22 overflow is now fixed.** `bezier_remap` passes int32 split
  factors, and n³ overflows above about 1290 pieces. A live 1400-sample curve
  primed from an empty group did this in scenes 02 and 11, and the bad matrix
  was cached. `common.py` now passes Python ints. The frames were already
  right, but the cache can no longer be poisoned.
- **Model-side numbers.** The radio stations, the example clock and the
  mirror pair moved into `fourier_models.py`, so the scenes type no numbers.

## Scene by scene

| Scene | Length | Hero visual | Real example | Review outcome |
|---|---|---|---|---|
| 01 Three sounds, one wave | 1:06 | ♫ drawn by 60 clocks; three tones merging into one wave | Musical tones at 220, 660, 1100 Hz (played) | Kept the brief's hook. The question is in plain words on screen before the title. |
| 02 Fourier's bold claim | 0:50 | A sawtooth built from 1 → 14 smooth waves | Heat spreading in a metal bar (schematic) | The doubt is stated, and "we will test that claim ourselves" turns it into a promise. Taylor vs Fourier is one sentence. |
| 03 A clock and its shadow | 1:11 | 3D spring through time, sine seen side-on | London Eye, radius about 60 m, one turn in about 30 min | Amplitude, frequency and phase are shown as three knobs before they are named. |
| 04 Clocks on clocks | 1:08 | 1×, 3×, 5× chain drawing the opening sound | Flute vs clarinet on 220 Hz (illustrative recipes) | Superposition named after the chain draws. The instrument recipes are labelled illustrative. |
| 05 Freezing a fan | 0:56 | Strobed fan, then the split view: room vs turning camera | A ceiling fan under a strobe | Labelled slow motion; the creep chip is in words; the rotating frame named last. |
| 06 The frequency lock | 1:00 | Camera dial with continuously changing speed | (The fan idea carried over) | The prediction at 2 has a countdown; "none of them" lands with no clock frozen. |
| 07 Lock, then average | 1:05 | 24 snapshots merging to the centre or to the ⅓ tip | — | **Partial answer at 06:52.** Box frame replaced by `glow_frame`; chain fade fixed. |
| 08 Waves are arrows | 1:20 | Multiply-then-average lobes; oblique 3-axis corner | Arrow (3, 2) on a grid | One confirming value per case (0, ½, 0, ⅙); the integrals are cut. The 5× axis label moved back inside the frame. |
| 09 The two equations | 1:24 | c_n labelled piece by piece; mirror pairs moving vertically | Radio tuning to one station (illustrative) | Braces kept clear of the formula. At most two lines of algebra. "Under mild conditions" is spoken. |
| 10 Building a square wave | 1:18 | 1, 5, 20, 100 odd harmonics morphing into a square | Madhava–Leibniz series for π | Two countdown predictions. The number-line hops were redrawn above the line. The boxed answer is π/4. |
| 11 The stubborn overshoot | 1:07 | Zoom panel on the jump, overshoot ≈ 9 % for 5, 20, 100 | Ringing beside sharp edges in compressed pictures | The probe shows "it settles" away from the jump. Taylor (flat) vs Fourier (amber sweep). The CE overflow is fixed. |
| 12 Drawing with clocks | 0:57 | ♫ drawn by 1, 5, 25, 100 clocks turning both ways | A music symbol traced by a pen | Readouts fade one after another; stage run times were shortened to fit the beat. |
| 13 Frequency layers | 1:11 | Slow, middle and fast switches; the tangle with slow off | Compression: 20 of 1024 clocks carry 99 % | **Boxed answer at 14:21**, shown over the sound, the square and the drawing. |
| 14 Heat in a ring | 1:02 | 180-arc ring recoloured live as harmonics fade | Fourier's own problem: a hot/cold metal ring | Countdown prediction. The ring ends at 50 °C, and times are labelled illustrative. |
| 15 Pictures and particles | 1:13 | A picture keeping ¼, 1/16 and 1/64 of its waves; a wave packet forming | Phone photos, JPEG 8 × 8 tiles; a quantum particle | Two-line verdicts; the packet is labelled "one cycle shown". The uncertainty principle is named as "the heart of", not derived. |
| 16 The hidden clocks revealed | 1:20 | 3D frequency X-ray waterfall, each layer played | The opening sound itself | The synthesis table is capped in height. There are two views (time and frequency), then the transform teaser. |

## Validation and evidence

- `python -m utils.fourier_models`: OK.
  - Gibbs 9.12 %, 8.96 %, 8.95 % (limit 8.95 %).
  - Drawing errors 0.5576 → 0.0013.
  - The 20 biggest of 1024 clocks keep 99.91 %.
  - Packet widths 1.0 → 0.251 → 0.094.
- `python -m utils.fourier_data`: 61 spoken numbers and 15 claims, OK.
- `python -m utils.visual_contract_audit`: 113 contracts, OK.
  `--negative`: all 5 deliberately broken props were caught.
- The transform cleanup audit (3 cases) and the narration audit passed. The
  fastest beat is 2.26 words/s, under the 2.65 budget.
- Timing passed at 15 fps and at 30 fps: every scene lands within ±0.05 s of
  its derived length, for a total of 1091 s (18:11).
- Layout: every scene had 0 issues at its last individual pass
  (`--motion --safe-area`, sampled mid-animation).
- I reviewed a storyboard contact sheet for every scene
  (`output/storyboard/scene_NN_sheet.png`).
- `main.py check` passed end to end (exit 0). The full film (`FullVideo`)
  rendered 1091.00 s against 1091 s planned, with 0 stray mobjects.
- Native preview of scene 05 (854 × 480, 15 fps): 56.40 s against 56.4 s
  planned. I checked frames at 12 s, 30 s and 48 s.
- `compileall`, `main.py list`, `main.py chapters` and `export --beats` all ran clean.

## Not done in this pass

- **No full-film render.** It was not requested, and it takes hours.
- **No recorded narration.** Timings are editorial, derived from the script.
  Measure the real ElevenLabs audio with `python main.py audio-check` and
  adjust the holds before the final render.
- **Nothing committed.**

## Depth and motion pass

- Scene 01 opens from an oblique view of the drawing plane and eases to a head-on view as the clocks finish tracing the note. The clock tip and the trail use the same projection.
- Scene 02 gives the metal bar beveled faces and a slow perspective change. Each new harmonic blends into the sawtooth approximation, so the curve no longer jumps between counts.
- Scene 05 gives the fan shaded blade faces and a polished hub. The coral marker stays at the same model radius and angle in the room and camera views.
- Scene 08 projects three perpendicular axes from 3D space. A shaded floor and dashed guides connect the mix to its coloured coordinate components. The final caption has a separate space below the labels.
- Scene 14 uses a beveled metal ring and projects the scan marker onto its surface. The starting temperature labels fade before diffusion begins. The ring, plot, and bars continue to share the same temperature model.

Reviewed existing storyboards for all 16 scenes against both briefs. The selected changes retain the 18:11 scene plan and the narration cues. Sampled motion and safe-area checks cover all scenes. The changed scenes pass the timing audit at 15 and 30 fps, and the visual audit passes 114 contracts. The opening and ring scan were rendered as short previews in `output/review/2026-12-17-depth-and-motion/`.
