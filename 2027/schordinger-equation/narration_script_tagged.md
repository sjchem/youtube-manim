# Narration with voice tags — The Schrödinger Equation

Quantum Mechanics. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For ElevenLabs v3/v4: paste only the scene paragraph, or use `assets/narration/elevenlabs/scene_XX.txt`.
Square brackets guide vocal delivery; they are not spoken words. Keep a warm, clear documentary tone.
`[short pause]` marks an occasional thinking beat, not a timed silence. Other punctuation supplies the natural rhythm.
Tag response varies with the selected model and cloned voice. For models without audio-tag support, use [the clean script](narration_script.md).
Generate a scene clip with editorial pauses, or use `python -m utils.narration_export --beats` for cue-aligned beat recordings. Tags do not supply exact timing.
Audio-tag syntax: [ElevenLabs documentation](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices).

## Scene 01 — Same material, different colour — 00:00–01:05

[warm, conversational delivery] Five bottles. Inside each one is the same material, made of the same two elements. Now switch on an ultraviolet lamp. [pause] [awed] Blue. Green. Yellow. Orange. Red. The material is the same. Only the size of the tiny crystals changes. [warmly] I studied materials like these during my PhD in twenty thirteen. How can changing just their size change the colour? [pause] [playful] So take a guess. Which bottle holds the smallest crystals? The red one, or the blue one? [pause] [curious] Keep your guess. The answer is hidden in one line, written by Erwin Schrödinger in nineteen twenty-six. Today, we will learn to read it. [pause] [warmly] Welcome back to Data Alchemist. This is the Schrödinger equation.

## Scene 02 — Inside the bottle — 01:05–02:03

[warm, conversational delivery] Let's look inside the bottles. These crystals are called quantum dots. The big one is about six nanometres wide. The small one, only about two. A human hair is about forty thousand times wider than that. And yet the atoms are the same: cadmium and selenium. [pause] [curious] How does a dot glow? Ultraviolet light lifts an electron up. A moment later it falls back down, and the energy comes out as light. A small fall gives red light. A big fall gives blue light. [pause] [emphasized] So here is our real question. Why should the size of a crystal change the height of a fall?

## Scene 03 — An electron is a wave — 02:03–03:02

[warm, conversational delivery] To answer it, forget the picture of a tiny ball. In nineteen twenty-four, Louis de Broglie made a wild suggestion. [pause] [curious] What if every moving particle is also a wave? Three years later, physicists tested it. They sent electrons through a very thin metal film. Little balls would leave one soft spot. [pause] [awed] But the electrons drew rings. [pause] [emphasized] Only waves can do that. So an electron has a wavelength. And the rule is simple. The faster the electron, the shorter its wave. Electron microscopes are built on this. Their waves are so short that we can see the rows of atoms inside a single quantum dot.

## Scene 04 — Bending is energy — 03:02–04:03

[warm, conversational delivery] Here are two electron waves. One is long and lazy. The other is short and busy. [curious] Which electron has more energy of motion? [pause] [warmly] The busy one. Make the wave half as long, and the energy of motion becomes four times as big. Now look at what a short wave has to do. It must bend much more sharply. Watch the circle that fits into each curve. So here is the key to the whole lesson. [pause] [emphasized] More bending means more energy of motion. And mathematics already has a symbol for bending. It is called the second derivative. It tells you how quickly the slope is changing.

## Scene 05 — Building the equation — 04:03–05:08

[warm, conversational delivery] An electron can also have energy because of where it is, like a ball on a hill. That is potential energy. Think of it as the landscape. And you know the rule. Energy of motion, plus landscape, equals total energy. [pause] [curious] Now replace the ball with a wave. We call the wave psi. Energy of motion becomes bending. The landscape stays. And the total stays. [pause] [emphasized] That is Schrödinger's equation. The fraction in front only sets the scale, using Planck's constant and the mass of the electron. And the minus sign is there because the top of a wave bends down. [pause] [curious] Can we prove it? No. Schrödinger made an inspired guess. And nature has agreed with it ever since.

## Scene 06 — Reading the landscape — 05:08–06:01

[warm, conversational delivery] Let's read it. This electron has a fixed total energy. The floor is low, so a lot is left for motion. The wave bends sharply. [pause] [curious] Now raise the floor on one side. Less energy is left for motion there. So the wave relaxes, and becomes longer. And if we raise the floor above the total energy? Then nothing is left for motion. The wave cannot wiggle any more. It fades away. [pause] [curious] But look closely. It does not stop at the wall. It reaches a little way inside. Remember that. We will need it later.

## Scene 07 — What is waving? — 06:01–07:01

[warm, conversational delivery] But what is psi? [pause] [curious] What is actually waving? Schrödinger first hoped that it was the electron itself, spread out like a cloud. That did not work. Because whenever you look, you find one whole electron, in one place. [pause] [curious] Where will it be? Nobody can say. But repeat it thousands of times, and a pattern appears. Max Born understood it. [emphasized] Take the size of psi and square it. Where that number is larger, you are more likely to find the electron. That is the probability density. So psi is not the path of the electron. To predict where we will find it, use the probability density.

## Scene 08 — Trapped — 07:01–08:18

[warm, conversational delivery] Now let's trap the electron between two perfect walls. That is the simplest model of a quantum dot. Your textbook calls it a particle in a box. The electron is never outside. So the wave must be zero at both walls, like a guitar string that is held at both ends. Let's use the equation as a machine. Start at the left wall. Choose an energy. And follow the bending. [pause] [curious] Too little energy, and the wave misses the wall. Too much, and it overshoots. [pause] [awed] But here, it lands exactly. Go higher, and nothing fits until two half waves fit between the walls. Then three. Each half wave runs from one zero to the next. So a trapped electron cannot have just any energy. Only certain steps are allowed. [pause] [emphasized] That is what the word quantum means.

## Scene 09 — The ladder — 08:18–09:14

[warm, conversational delivery] Put each wave at the height of its energy, and you get a ladder. One half wave. Two half waves. Three half waves. But the steps are not even. Two half waves bend more, so the energy is four times as big. With three half waves, nine times. [pause] [curious] And the lowest step is not zero. A trapped wave has to bend at least once. So a trapped electron can never be completely still. Here is the whole ladder in one line. And the length of the box sits down here, squared. A smaller box means a higher ladder. [pause] [playful] Keep an eye on that.

## Scene 10 — Your turn: a tiny box — 09:14–10:04

[warm, conversational delivery] Let's put in real numbers. One electron, in a box one nanometre long. The first step comes out at zero point three eight electron volts. The second step is four times as high. One point five. So the jump between them is about one point one electron volts. That is infrared light. [pause] [playful] Now it's your turn. Make the box half as long. How high is the first step now? [pause] [emphasized] Half the length, four times the energy. One point five electron volts.

## Scene 11 — What about a cricket ball? — 10:04–11:02

[warm, conversational delivery] [curious] But wait. If every moving thing is a wave, why doesn't a cricket ball make rings, or jump from step to step? On paper, the ball has a wave too. But the ball is heavy, so its wave is about ten billion billion times smaller than a proton. [pause] [playful] Nobody will ever notice it. And a ball in a room has a ladder too. But the bigger the box, and the heavier the thing inside, the closer the steps. [pause] In the end, they look like a smooth ramp. So quantum steps only show when something very light is trapped in something very small. Like an electron, in a quantum dot.

## Scene 12 — Size makes colour — 11:02–12:09

[warm, conversational delivery] Now we can solve our puzzle. Here is a dot, and the electron that the lamp has lifted. It rests on its lowest step. When it falls, the dot glows red. [pause] [curious] Now squeeze the dot. The wave has less room, so it must bend more. More bending, more energy. The step climbs. And the fall gets bigger. [pause] [awed] Orange. Yellow. Green. Blue. The photon carries that energy. Divide h c by the energy and you get the wavelength. A bigger energy gap means a shorter wavelength. So the smallest crystals glow blue. [pause] [playful] Did you guess it? Same atoms. Same electrons. Only a smaller room, and a wave that has to bend more. [pause] [emphasized] That is how size becomes colour.

## Scene 13 — Real quantum dots — 12:09–12:58

[warm, conversational delivery] A real dot is a little richer than our box. Even a big piece of cadmium selenide has a fall of its own, in the deep red. [emphasized] Squeezing adds the rest. This curve comes from absorption measurements. About six nanometres lies at the red end. About two nanometres, at the blue end. The emitted light is usually a little redder than the absorption peak, but it follows the same trend. The simple box gets the direction right. [pause] [curious] But for the smallest dots, it exaggerates. One reason is that real walls are not perfect. The wave leaks out a little.

## Scene 14 — Growing a colour — 12:58–14:36

[warm, conversational delivery] So how do you make crystals of exactly the right size? You use time. In a hot flask, tiny seeds of cadmium selenide begin to grow. [pause] [awed] Now watch the glow. First blue. Then green. Yellow. Orange. And finally red, as the crystals get bigger. Cool the flask at the right moment, and the growth stops. [emphasized] The colour is locked in. For discovering quantum dots, and learning to make them, Moungi Bawendi, Louis Brus and Alexei Ekimov won the Nobel Prize in Chemistry in twenty twenty-three. You can see this idea in a quantum dot television. Here is a common design. Behind the picture, there is a blue backlight. [pause] [curious] Now look inside. Some blue light passes through the film. The dots absorb part of it and glow red and green. The liquid crystals control how much light gets through, and colour filters separate the three colours at each pixel. The same trick is useful in biology. Researchers can use dots that glow in different colours to tell parts of a cell apart.

## Scene 15 — The atom — 14:36–15:29

[warm, conversational delivery] Nature has its own trap. Take away the walls, and put a single proton in the middle. Its pull digs a deep, round pit. Now ask the same equation. Which waves fit in here? [pause] [awed] This is the lowest one. A round cloud. The next ones have new shapes. These are the orbitals from your chemistry book. [pause] [emphasized] Nobody invented these shapes. They come out of one line. The atom has a ladder too. But here, the steps crowd together near the top. The lowest one lies at minus thirteen point six electron volts.

## Scene 16 — Your turn: the red of hydrogen — 15:29–16:22

[warm, conversational delivery] [playful] Your turn again. In a hydrogen atom, an electron falls from step three to step two. The higher step is minus one point five one electron volts. The lower one is minus three point four zero. Subtract the lower energy from the higher energy. The photon gets one point eight nine electron volts. [pause] [curious] What colour is the light? Divide twelve hundred and forty by one point eight nine. The answer is six hundred and fifty-six nanometres. Red. [pause] [warmly] And you may have seen it already. It is the red glow of the great hydrogen clouds between the stars.

## Scene 17 — Why is there an i? — 16:22–17:34

[warm, conversational delivery] One thing is still missing. Time. [curious] What does the wave do while the electron waits on its step? [pause] [awed] It turns. Not just up and down, like a guitar string. It goes round and round, like a skipping rope. Mathematics has a perfect tool for turning. The number i. Multiply by i, and you make a quarter turn. [pause] [emphasized] That is why there is an i in the full equation. The higher the energy, the faster the rope turns. But its width never changes, so the chance never changes. That is why an atom can sit quietly for ever. [pause] [curious] Now mix two steps. They turn at different speeds, and the chance begins to rock from side to side. It rocks in exactly the same rhythm as the light that comes out.

## Scene 18 — Through the wall — 17:34–18:36

[warm, conversational delivery] Remember how the wave reached a little way into the wall? Now make that wall very thin, and send an electron towards it. Most of the wave bounces back. [pause] [awed] But a small part comes out on the other side. The electron did not have enough energy to climb over. And still, sometimes, we find it there. [pause] [emphasized] This is called tunnelling. And we can use it. Bring a sharp needle very close to a metal, without touching it. Electrons tunnel across the gap. Lift the needle by just a tenth of a nanometre, and the current becomes about nine times smaller. That is how a tunnelling microscope can feel single atoms.

## Scene 19 — Read the whole line — 18:36–19:35

[warm, conversational delivery] So let's read the whole line once more. Bending. Landscape. Total energy. Trap the wave, and only certain steps fit. Squeeze the trap, and the steps climb. Square the wave, and you know where the electron is likely to be. [pause] [warmly] Five bottles. The same material. And now you know what you are looking at. [pause] [awed] You can see the size of a wave, with your own eyes. [pause] [curious] But what happens if a second electron moves into the same box? That is a story for another day. [pause] [warmly] Thank you for watching. Stay curious.
