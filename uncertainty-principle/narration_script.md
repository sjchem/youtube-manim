# Narration — The Uncertainty Principle

Visualized Mathematics. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For expressive cloned-voice generation, use [the tagged script](narration_script_tagged.md) or `assets/narration/elevenlabs/scene_XX.txt` (ElevenLabs v3/v4).
The plain-text files directly inside `assets/narration/` contain clean prose. Timing targets are in `narration_cues.md`.

## Scene 01 — A secret inside waves — 00:00–01:20

Last time, simple waves, added together, built a sharp square wave out of smooth curves. Today, those same waves reveal something stranger: a limit on how precisely we can describe matter. Picture an electron flying through empty space. Two simple questions. Where exactly is it? And what exactly is its momentum, its mass times its velocity? For a cricket ball, we can answer both, as precisely as our instruments allow. Prepare an electron in a smaller region, and its possible momenta spread out. Give it a sharper momentum, and its possible positions spread out. This is Heisenberg's uncertainty principle. But why does nature behave like this? Pause and pick a suspect. Clumsy instruments? Looking at the electron disturbs it? Or is it built into nature itself? Hold on to your answer. To find out, we only need waves, and what happens when they come together. Welcome to Data Alchemist. This is the uncertainty principle: the hidden geometry of quantum waves.

## Scene 02 — A world built from waves — 01:20–02:19

Let's begin with something familiar: a piano note. What reaches your ear is a vibration in the air. It looks complicated, but underneath, it is a few simple waves added together. Each simple wave has three settings. How fast it wiggles: its frequency. How tall it is: its amplitude. And where it starts: its phase. Mix the settings, and you mix the sound. That is Fourier's great idea. Now a new question. Every one of these waves runs on forever. Can we add them to build something that lives in just one small place, big here and almost nothing everywhere else? We can. And how we do it is where quantum uncertainty begins. First, the simplest case: one perfect wave.

## Scene 03 — The problem with a perfect wave — 02:19–03:07

Here is one perfect wave, running on forever in both directions, like the hum of a tuning fork that never, ever stops. Its peaks are evenly spaced, so its wavelength, the distance from one peak to the next, is perfectly sharp. Now, where is this wave? Point to it. That peak? Why not this one? Or this one? Every peak is identical. No place is special. So a perfect wave has a sharp wavelength, but no position at all. Hold on to this picture. In a moment, it becomes an electron.

## Scene 04 — Matter waves — 03:07–04:26

In nineteen twenty-four, Louis de Broglie made a bold guess: matter, like light, behaves as a wave. An electron's wavelength depends on its momentum. Predict: speed it up. Does its wave get longer, or shorter? Shorter. Double the momentum, and the wavelength halves. Lambda equals h over p. Here h is Planck's constant, a tiny fixed number of nature. Physicists also count wiggles: the wavenumber k is two pi over the wavelength. Then momentum is simply h-bar times k. One wavenumber means one momentum. Wiggles in space are momentum. A textbook example: an electron accelerated through one hundred volts has a wavelength of about zero point one two three nanometres, about the width of an atom. That tiny wavelength is why electron microscopes can picture rows of single atoms. But a perfect electron wave stretches everywhere: one sharp momentum, and no place at all. It is an ideal. A real electron, sitting somewhere, needs a different kind of wave.

## Scene 05 — Two waves make beats — 04:26–05:26

Nature's tool for building that wave is interference. Start with just two waves, with slightly different wavelengths. Where peak meets peak, they reinforce: constructive interference. Where peak meets trough, they cancel: destructive interference. So the sum swells and shrinks. An outline appears around it, called the envelope. You can hear this. Two guitar strings slightly out of tune go wah, wah, wah. Musicians tune until the beats slow down and disappear. Predict: bring the two wavelengths closer together. Do the lumps get longer, or shorter? Longer. Twice as close, twice as long. Closer wavelengths make longer lumps. Remember that. But two waves only make a row of lumps, repeating forever. We want just one.

## Scene 06 — Building a wave packet — 05:26–06:17

So add a third wave. Then a fourth. Then ten. Watch the sum. The waves all agree in the middle, and fight everywhere else. Use a smooth spread of forty wavelengths, tallest in the middle, and the far lumps vanish. What is left is one small bundle of waves: a wave packet. The Fourier series used separate frequencies to build patterns that repeat. A packet that never repeats needs a continuous spread of wavenumbers. That is the Fourier transform. In quantum mechanics, this packet describes an electron whose likely positions cluster in one small region.

## Scene 07 — What the wave tells us — 06:17–07:17

But what is this wave? It is not the electron smeared out like a cloud of jelly. Square the size of the wave at each place. The result is a probability density: a map of where the electron is likely to be found. Watch the detections arrive, one electron at a time. Many land where the density is high, few where it is low. Each electron lands in one spot, but together they follow the wave. To build this packet, we used many wavenumbers. Each corresponds to a different possible momentum for the electron. So this electron has no single momentum. We gained position, and paid with momentum. That is our first glimpse of the uncertainty principle.

## Scene 08 — The trade-off machine — 07:17–08:21

Let's experiment. On the left, the packet in space. On the right, its spread of wavenumbers. Start wide: a position spread of two units. Its wavenumber spread is only a quarter. Its waves are almost identical. Predict: squeeze the packet to half its width. What happens on the right? It doubles. Half as wide in space, twice as wide in wavenumber. Squeeze again. A quarter of the width, four times the spread. Multiply the spreads. Two times a quarter. One times a half. A half times one. For this bell-shaped packet, always one half. This is a property of all waves. A wave cannot be squeezed into a small place and into a narrow band of wavenumbers at the same time.

## Scene 09 — The same trade-off in sound — 08:21–09:15

You already know this trade-off. You have heard it. Listen to a long, steady note. Its pitch is clear: one narrow spike in its spectrum. Now a very short click. Sharp in time, but no clear pitch. A short sound is made of a broad range of frequencies. Your phone's radio lives by this rule. Shorter pulses carry data faster, but they need a wider band of frequencies. That is why fast Wi-Fi needs wide channels. For sound, the trade is time against frequency. For an electron, it is position against momentum. The electron is not hiding anything. The limit is built into its wave.

## Scene 10 — Heisenberg's equation — 09:15–10:43

Now let's turn the picture into the famous equation. First, measure the spreads. Delta x is the spread of positions: how wide the probability hill is. Delta p is the spread of momenta. Precisely, each is a standard deviation. The bell hits the minimum. The general rule is that delta x times delta k is at least one half. De Broglie says p equals h-bar k. So the momentum spread is h-bar times the wavenumber spread. Multiply both sides by h-bar, and out comes Heisenberg's uncertainty principle: delta x times delta p is at least h-bar over two. Your textbook may write h over four pi. It is the same number. So, our question: why can't an electron have a sharp position and a sharp momentum at once? Because localizing a wave needs a spread of wavenumbers, which means a spread of momenta. Notice the words at least. A smooth bell-shaped packet sits exactly on the floor. A tent-shaped packet scores zero point five five. Two separate bumps, about one point five. Nothing goes below one half.

## Scene 11 — One state, two views — 10:43–11:30

Here is the electron's wave in full. At each place it is a little turning arrow, so along the line it draws a spiral. From the side, the spiral is the wave we have been drawing. From above, its partner, a quarter turn behind. The spiral's thickness gives the probability hill. That is the position view. The momentum view lists the waves needed to build this spiral, and how much of each. Two descriptions of one electron, linked by the Fourier transform. Squeeze one, and the other spreads.

## Scene 12 — Seeing it: the single slit — 11:30–12:36

Is this just beautiful mathematics? Let's test it. Fire electrons, one at a time, at a wall with a narrow slit. Behind it waits a detector screen. If electrons were tiny marbles, they would fly straight through and make one narrow stripe. Instead, they spread out into a diffraction pattern. Now make the slit narrower. Predict: does the pattern shrink, or grow? It grows. The narrower the slit, the wider the spread. Why? The slit pins down the electron's sideways position. A tighter pin needs more sideways wavenumbers, so more sideways momentum, so more directions. The gap sets the scale of the position spread. Real electrons showed this trade-off in nineteen sixty-one. A laser through a thin gap shows it with light.

## Scene 13 — Is it caused by looking? — 12:36–13:38

A popular explanation says: to see an electron, you must hit it with light, and the light kicks it. That disturbance is real. But it is not the root of the principle. Remember the packet. Before any light, before any instrument, its two spreads were already there. So prepare thousands of electrons in exactly the same state. Measure the positions of half of them, and the momenta of the other half. Each pile has a spread. Delta x from one, delta p from the other. Their product never drops below h-bar over two. So, our suspects. Clumsy instruments: no. Disturbance: real, but not the reason. Nature itself: yes. The limit belongs to the state, and no better microscope will remove it.

## Scene 14 — Why we never notice it — 13:38–15:18

If this is a law of nature, why can we track a cricket ball perfectly well? Because h-bar is incredibly small: about one point zero five five times ten to the minus thirty-four joule seconds. Momentum is mass times velocity, so the rule gives a smallest velocity spread: h-bar over two m delta x. A cricket ball of one hundred and sixty grams, with a position spread of one micrometre, has a minimum velocity spread of about three times ten to the minus twenty-eight metres per second. A drift that slow would take about ten billion years to cross a single atom. Now take an electron with a position spread of zero point one nanometres. Its minimum velocity spread is about five hundred and eighty thousand metres per second. That spread is about three times the Parker Solar Probe's record speed. A tiny position spread matters at the scale of an atom. Your turn. Put a proton, one thousand eight hundred and thirty-six times heavier, at the same position spread. What is its minimum velocity spread? About three hundred and fifteen metres per second. At the same position spread, more mass means a smaller minimum velocity spread. The same law applies to the cricket ball.

## Scene 15 — One wave, two realities — 15:18–16:31

Let's return to Fourier one last time. One wavenumber gives a sharp momentum, but no place. A spread of wavenumbers builds a place, but costs momentum. The tighter the place, the bigger the cost. Put it together. A perfect wave has sharp momentum and no preferred place. Adding waves builds a packet. Its square gives the chances. Narrow in space means wide in wavenumber. And with p equals h-bar k, that becomes Heisenberg's principle. Fourier built his mathematics to study heat. A century later, it became the language of the quantum world. The same mathematics runs music, photos and radio. So the uncertainty principle is not a flaw in our instruments. It is the geometry of waves, built into reality. Next time: if an electron is a spread of possibilities, what happens when we catch it in one single place? Thanks for watching Data Alchemist. Subscribe, and stay curious.
