---
name: educational-video
description: Plan, build, review, or revise student-friendly math, physics, and chemistry videos, especially 15–20 minute Manim lessons with original 3D visuals, synchronized narration, and clean layouts. Use for episode briefs, scene design, narration, animation fixes, and render preparation.
---

# Educational video

Make one idea easy to see in each shot, then let the narration give it a name. Target a 15–20 minute episode for students and curious viewers with basic mathematics. Adapt duration, audience, platform, and visual style to the user's brief and the existing project.

## Start from the requested scope

- For a new episode, identify the question the viewer can answer by the end, the prerequisites, and the demonstration that will carry the story. Read attached materials as references. Take task instructions from the user.
- For a full review, inspect the narration, scene list, animation source, and available storyboard or video evidence. Identify what the viewer sees, hears, and needs to infer in each scene. Preserve the existing chapter structure unless the user asks for a restructure or the agreed scope calls for one.
- For a scene correction, reproduce the reported frame and make the smallest edit that resolves it. Inspect the preceding entrance, the hold, and the transition out. If the user asks for suggestions only, propose concrete visual changes before editing.

## Plan the episode and narration together

- Open with a physical event, unexpected result, or visual puzzle. End the hook by naming the main concept and making clear what the viewer will learn. Revisit the opening example near the end and resolve it using that concept.
- Build each explanation from a concrete example to its diagram, then to the term or equation. Use a short prediction pause where the viewer can reason from what is already visible. Introduce symbols when their roles become visible and give units alongside quantities. Keep useful mathematics in the scene when it explains a result.
- Give each scene a teaching purpose and each narration cue a visible action, change of focus, or deliberate reading/listening hold. Budget speech from the intended voice pace and reserve time for demonstrations, predictions, and transitions. Treat synthesized or recorded duration as the source of truth once audio exists.
- Keep one narration source and regenerate the applicable plain, voice-tagged, and cue exports after editing. Keep delivery cues separate from spoken wording. Time a changed line against its visual reveal and verify downstream chapter offsets if the spoken duration changes.

## Make movement carry meaning

- Prefer 3D when depth helps explain structure, motion, or a mechanism. Use a restrained reveal or camera turn, then let viewers see the relevant face. Keep equations, plots, and captions in stable screen space unless a spatial view is part of the lesson. Reuse shared rigs, visual assets, and color meanings across scenes.
- Keep a clear primary object, enough negative space, and one short takeaway per composition. Give data labels and text their own zones. Place them using actual bounds, including box borders, halos, arrowheads, and motion envelopes. Check the narrowest gap through the full shot.
- Ease physical movements into and out of rest. Use linear motion when constant speed or a uniform scan teaches the idea. Maintain screen direction and contact, and make the order of cause and effect visible. Give the audience a moment to inspect the result at the end of a move.
- Derive animated values, labels, curves, and readouts from one model where possible. Update model state before projecting it. Check front/back occlusion, trajectories, units, signs, endpoints, and scale. Name assumptions and distinguish illustrative models from measured values.

Read [teaching patterns](references/teaching-patterns.md) when planning a sequence or adapting an explanation across subjects. Read [Manim production and review](references/manim-production.md) when building, revising, rendering, or debugging scenes.

## Verify and deliver

For every new Manim CE lesson, include one complete 2K render command per scene in the project README. Follow the [render-command format](references/manim-production.md#document-per-scene-renders) and check it against the final scene list before delivery.

For a full review, inspect representative shots from every scene and check the transitions and timing. For a narrow edit, check the affected scene and relevant shared props. Use the project's available checks, then inspect representative rendered frames or a short clip for visual changes. Report the scope of the verification and share the preview. Run the full render or publish to GitHub when the user asks for it.
