---
name: documentary-video
description: Plan, research, script, storyboard, build, or review PsiField Physics science documentaries for YouTube, especially high-energy and particle physics. Use for accessible episodes on accelerators, detectors, quantum fields, and related topics in relativity, astrophysics, or cosmology, including documentary narration, Manim scenes, and YouTube packaging.
---

# PsiField Physics documentaries

Make the viewer follow a question from the first clue to the best answer the evidence supports. Write for curious people with no physics training, with enough accurate detail for students and teachers. Use PsiField branding and the handle [@PsiFieldPhysics](https://www.youtube.com/@PsiFieldPhysics) for channel credits and upload materials. Reserve Data Alchemist branding for its own projects. Use the existing educational-video workflow for syllabus lessons and worked examples.

## Use the PsiField branch

Use the `psifield` branch for new documentaries and production edits about high-energy and particle physics, quantum physics, astrophysics, cosmology, and space in this repository. Check the branch before editing. If another branch contains local work, use a separate `psifield` worktree. When the user requests a push for documentary work, target `origin/psifield`.

## Find the story in the evidence

1. Read the brief and existing episode materials. Write one question the viewer could ask aloud and one sentence that answers it. Choose the experiment, observation, object, or simple model that makes the answer visible.
2. Open on something concrete the viewer can inspect, such as a detector display or a surprising result. Give the audience enough context to wonder what caused it. Carry a recognizable visual through the story and return to it after the explanation so the viewer can read it differently.
3. Build chapters around clues that change the answer. Show what an instrument records, what researchers reconstruct or infer, and how the evidence bears on the idea. Give each chapter one takeaway and let it motivate the next question.
4. Explain the main answer plainly before the close. If an open question matters to the story, say what future evidence could help settle it. Use the requested runtime. For an unspecified full episode, 15–20 minutes is a planning default. If a cut runs long, remove a side story or a repeated explanation so the viewer has time to absorb the central evidence.

For a detector episode, start with the marks on an event display. Explain what the sensing layers register, show how software connects those signals into tracks, then explain what the tracks tell researchers about the collision. Label a simulated event as such.

## Write for listening and watching

- Start from an observation or picture. Introduce a technical term when the viewer has something to attach it to. Explain each term in everyday language at first use, then use it consistently.
- The full argument should make sense without reading symbols. Use a simple one-line equation only when it clarifies a relationship the viewer has already seen. Explain the symbols in speech and show what changes when one quantity changes. Keep derivations, advanced notation, and lengthy calculations out of the script and frame.
- Use a few sourced numbers with units, sensible rounding, and comparisons that make the scale meaningful. State when numbers depend on the setup or model. Put background calculations and source details in production notes when needed.
- Give each narration beat a visible focus or a deliberate hold. Leave time to inspect a track, plot, or reveal. Tell the viewer where to look before asking them to interpret it. Keep labels short and explain unfamiliar axes or encodings in the narration.
- Mark analogies and their limits where the distinction affects the conclusion. Use scale, color, and motion consistently. Use depth and camera movement when they expose geometry or mechanism. Hold a stable view while the audience reads a graph or equation.

## Check the science and match the deliverable

- Research consequential claims and any current experimental status. Prefer the collaboration paper or public result for a measurement, experiment documentation for detector behavior, and reviews such as the Particle Data Group for established particle properties. Trace numbers, dates, and discovery wording to the relevant source. Record the version or date for limits and evolving results.
- Keep observations, reconstructions, model predictions, and hypotheses clear in the narration, captions, and visuals. Label measured data, simulations, schematics, and re-creations where viewers could confuse them. Check that the title and thumbnail make a claim the episode can support.
- For a script or storyboard, pair spoken lines with visual beats, approximate timing, and citations for consequential claims. For a build, keep a canonical narration source and verify the assembled timeline. For a review or revision, work from the existing episode and verify the affected shots and cues. For packaging, use the actual timeline for chapters and include source and asset credits as applicable.
- Include a current render section in the README when building a Manim episode. Refresh it when production changes affect the documented commands. If the skill is invoked in an existing Manim episode without a specific deliverable, check its README against the scene map and update missing or stale render instructions.
- Read [Manim production and review](references/manim-production.md) when building, revising, rendering, or assembling an episode in this repository. For a script-only request, deliver the requested writing directly.
