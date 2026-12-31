# Narration with voice tags — The Photoelectric Effect

Dual Nature of Light and Matter. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For ElevenLabs v3/v4: paste only the scene paragraph, or use `assets/narration/elevenlabs/scene_XX.txt`.
Square brackets guide vocal delivery; they are not spoken words. Keep a warm, clear documentary tone.
`[short pause]` marks an occasional thinking beat, not a timed silence. Other punctuation supplies the natural rhythm.
Tag response varies with the selected model and cloned voice. For models without audio-tag support, use [the clean script](narration_script.md).
Generate a scene clip with editorial pauses, or use `python -m utils.narration_export --beats` for cue-aligned beat recordings. Tags do not supply exact timing.
Audio-tag syntax: [ElevenLabs documentation](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices).

## Scene 01 — Too early — 00:00–01:00

[warm, conversational delivery] [curious] Which light would free an electron from this metal? A bright red beam, or a very faint violet one? [pause] [calm] First, the bright red beam. Watch the meter. [pause] [surprised] Nothing. Same metal. Much less light, now violet. [pause] [awed] There. An electron leaves, and the meter moves. Zoom in on the metal. In light this faint, a simple wave estimate gives the electron about half a year to collect enough energy. The beam hits, and the electron lifts off. That is the same faint violet light. [pause] [emphasized] Half a year too early. [pause] [curious] Why didn't it have to wait? What did violet light bring that even brighter red light couldn't? [pause] [warmly] Welcome back to Data Alchemist. This is the photoelectric effect.

## Scene 02 — The price of leaving — 01:00–01:59

[warm, conversational delivery] Let's go inside. A metal is a neat crowd of atoms, and between them runs a sea of loose electrons. They can move anywhere they like. [pause] [playful] Except out. Watch one that tries. The moment it leaves, the metal pulls it back. To get away for good, it must pay a fixed price in energy. [emphasized] That price is called the work function. We measure it in electron volts, a tiny unit made for single electrons. For caesium, the price is only two point one four. So caesium will be our metal today. Other metals hold on more tightly. Sodium asks for two point seven five. Copper, four point six five. Platinum, five point six five.

## Scene 03 — A spark in the dark — 01:59–03:00

[warm, conversational delivery] The first clue came by accident. In eighteen eighty-seven, Heinrich Hertz was making sparks, to show that light is a wave. And he did show it. [pause] [curious] But he noticed something strange. His small receiver sparked more easily when the light of the big spark fell on it. When he put glass in between, its spark grew weaker. Glass lets ordinary light through, but it stops most ultraviolet. So it was invisible light that helped the spark to jump. A year later, Wilhelm Hallwachs made it simpler. He gave a zinc plate a negative charge, and shone ultraviolet light on it. [awed] The charge leaked away. Light was knocking electrons out of the metal. [pause] [emphasized] That is the photoelectric effect.

## Scene 04 — Three promises of a wave — 03:00–03:58

[warm, conversational delivery] In those days, everyone was sure that light is a wave. [curious] So what should a wave do to our metal? A wave spreads its energy smoothly. Every atom gets the same small share. Here, each column shows the energy one atom has collected. The glass sheet is the price of leaving. So the wave makes us three promises. One: brighter light pushes harder, so the electrons should fly out faster. Two: any colour should work, if it is bright enough. Three: in faint light, the electrons must wait, while the columns slowly fill. That is our half a year. [pause] [emphasized] Three clear promises. Let's test them, one by one.

## Scene 05 — The machine — 03:58–04:32

[warm, conversational delivery] Here is our machine. A glass tube with the air pumped out, and two metal plates inside. Light falls on the first plate. Electrons fly out, and cross to the second plate. Then they return through a wire, and a meter counts them. We call that flow the photocurrent. [pause] [playful] And we have three knobs. Brightness. Colour. And the voltage between the plates.

## Scene 06 — Knob one: brightness — 04:32–05:21

[warm, conversational delivery] Knob one, brightness. We shine violet light on caesium, and then we double the brightness. [pause] [curious] What will change? The number of electrons, or their speed? Take a guess. The number. [emphasized] Twice the light, twice as many electrons. So the photocurrent grows in step with the brightness. A straight line. [pause] [curious] But now compare the fastest electrons. Same speed. In bright light, or in faint light, the top speed is the same. [pause] [emphasized] The first promise is broken. Brighter light gives more electrons, not faster ones.

## Scene 07 — Knob two: colour — 05:21–06:21

[warm, conversational delivery] Knob two, colour. We start with red light, and nothing comes out. So let's make it a hundred times brighter. [pause] [curious] What do you expect? [pause] [calm] Still nothing. Not one electron. Now keep the light faint, and change its colour instead. Orange, nothing. [awed] And then, at yellow, the first electrons appear. Green. Blue. Violet. They come out faster and faster. There is a sharp border. For caesium it lies at a wavelength of five hundred and seventy-nine nanometres. Its frequency is called the threshold frequency. [pause] [emphasized] So the second promise is broken too. A blinding red lamp loses to a faint violet one.

## Scene 08 — Knob three: a hill for electrons — 06:21–07:27

[warm, conversational delivery] But how do you measure the speed of an electron? [playful] You build it a hill. Make the second plate a little negative. It pushes the electrons back, just like a slope. The slow ones roll back down. Only the fast ones reach the top. [pause] [curious] Now raise the hill. Fewer and fewer get over. Until, at one exact height, even the fastest electron stops right at the top. [emphasized] That height is the stopping voltage. For violet light on caesium, it is zero point nine six volts. So the fastest electrons carried zero point nine six electron volts. Here is the graph from your textbook. Brighter light lifts the whole curve. But both curves begin at the same point: the stopping voltage.

## Scene 09 — The stopwatch — 07:27–08:20

[warm, conversational delivery] And the third promise, the long wait? In nineteen twenty-eight, Ernest Lawrence and Jesse Beams timed it with very short flashes of light. The electrons came out in less than three billionths of a second. [pause] [curious] Let's put that on a ruler of time, where every step is ten times longer than the last. Here is the wave's half a year. And here is the stopwatch. Even in the faintest light, nobody has ever seen the wait that the wave promised. [pause] [emphasized] Three promises, and all three are broken. So light must do something that a smooth wave cannot do.

## Scene 10 — Light comes in lumps — 08:20–09:39

[warm, conversational delivery] In nineteen oh five, a young clerk in a patent office found the way out. His name was Albert Einstein. [pause] [curious] What if light does not arrive smoothly? What if it arrives in lumps? Today, we call each lump a photon. Every photon carries a fixed amount of energy, and only the colour decides how much. A red photon carries little. A violet one carries more. Its energy is h, times the frequency. Now go back to our metal. The wave shared its energy among all the atoms. [emphasized] But a photon gives everything to one electron, at once. The others get nothing. [pause] [warmly] And that is our answer. Faint light brings fewer photons. One hit can free an electron. [pause] [curious] And the red light? Every red photon brings too little. You can send billions of them. Each one falls short, and the energy drains away before the next one comes.

## Scene 11 — Einstein's equation — 09:39–10:54

[warm, conversational delivery] Let's do the accounts. Divide twelve hundred and forty by the wavelength in nanometres. That gives you the resulting photon energy in electron volts. For violet light, four hundred nanometres, that is three point one. Leaving caesium costs two point one four. [curious] What is left? Zero point nine six. That's the most it can carry. And that is exactly the hill it could just climb: zero point nine six volts. [pause] [emphasized] Now give each part its name, and you have Einstein's equation. Photon energy, minus work function, is the largest kinetic energy. [pause] [curious] Why the largest? Because some electrons start deeper inside, and lose a little on the way out. Those are slower. But none is faster. So every knob now makes sense. Brighter light means more photons, so more electrons. Bluer light brings more energetic photons, so faster electrons. And below the threshold, nothing at all.

## Scene 12 — The man who did not believe it — 10:54–12:00

[warm, conversational delivery] Not everyone was happy. Robert Millikan was sure that Einstein was wrong. He spent about ten years on experiments to test the idea. Einstein's equation makes a bold prediction. Measure the stopping voltage for many colours, and plot it against the frequency. The points must fall on a straight line. [pause] [awed] And they did. Now change the metal. The line moves sideways, because the price is different. But the slope stays exactly the same. For every metal, the slope is h, divided by the charge of the electron. So a simple straight line lets you measure Planck's constant. Millikan had tried to prove Einstein wrong. [pause] [warmly] Instead, he gave him his best evidence. And this work, not relativity, is what Einstein's Nobel Prize names.

## Scene 13 — Your turn — 12:00–12:54

[warm, conversational delivery] [playful] Your turn. The metal is now sodium, and its price is two point seven five. We shine a very bright green light on it, with a wavelength of five hundred nanometres. Do any electrons come out? Twelve hundred and forty, divided by five hundred, is two point four eight. That is less than two point seven five. So, no electrons. [pause] [playful] The brightness was a trap. [pause] [curious] Now try violet, four hundred nanometres. What is the stopping voltage? Three point one, minus two point seven five. That gives zero point three five volts.

## Scene 14 — Counting photons — 12:54–13:38

[warm, conversational delivery] Some detectors use exactly this effect. One photon frees one electron. That electron hits a plate, and knocks out several more. Then again, and again. [pause] [awed] From a single photon, an avalanche. [pause] [playful] A close cousin of the effect is in your pocket. In a camera chip, a photon sets an electron free inside the silicon. Count the electrons in every pixel, and you have a picture. In the dark, only a few photons arrive, so the photo looks grainy. Collect more, and it becomes clear.

## Scene 15 — Sunlight and Moon dust — 13:38–14:12

[warm, conversational delivery] Solar panels use the same cousin. Photons set electrons free inside the panel, and the electrons run through your wires. [pause] [awed] And on the Moon, there is no air to stop the ultraviolet. Sunlight knocks electrons off the dust, and the grains become charged. Scientists think this may even lift the finest dust off the ground. [curious] They are still studying it.

## Scene 16 — Wave or particle? — 14:12–15:15

[warm, conversational delivery] So, is light just a stream of particles? [pause] [calm] Careful. The photoelectric effect alone does not fully prove it. A cleaner test came in nineteen eighty-six. Send one photon at a time to a half-silvered mirror, with a detector on each side. A wave would split, and could set off both. [emphasized] But the detectors almost never clicked together. One photon, one click. A photon does not split. [pause] [curious] And yet, send single photons through two narrow slits. Each one lands as a single dot. But slowly, the dots draw the stripes of a wave. [pause] [emphasized] So light travels like a wave, and it arrives like a particle. We call this wave particle duality.

## Scene 17 — The last clock — 15:15–16:23

[warm, conversational delivery] One question is left. [curious] Is the electron really instant? In twenty eighteen, physicists timed it on a crystal of tungsten. Some took about forty attoseconds. An attosecond is a billionth of a billionth of a second. So look at our ruler again. Half a year, said the wave. Less than three billionths of a second, said the first stopwatch. [pause] [awed] And now, almost nothing at all. Here is our metal once more, in the same faint light. The energy comes in lumps. One lucky electron catches one. [pause] [warmly] It can leave without saving up. But now there is a new question. [pause] [curious] If a wave can act like a particle, could a particle act like a wave? [pause] [warmly] Thank you for watching. Stay curious.
