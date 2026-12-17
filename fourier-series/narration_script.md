# Narration — Fourier Series

Visualized Mathematics. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For expressive cloned-voice generation, use [the tagged script](narration_script_tagged.md) or `assets/narration/elevenlabs/scene_XX.txt` (ElevenLabs v3/v4).
The plain-text files directly inside `assets/narration/` contain clean prose. Timing targets are in `narration_cues.md`.

## Scene 01 — Three sounds, one wave — 00:00–01:06

Watch these circles. Nothing but circles, each turning at its own steady speed. Now listen to three simple sounds. The first hums two hundred and twenty times a second. The second is three times as fast. The third, five times as fast. Each one alone is simple. Almost boring. But play them together, and something new appears: one richer sound, and one tangled wave. Now imagine you never heard the three ingredients. All you have is this wave. Could you reverse the process, and find exactly what is hiding inside? That is our question today. Can we find the simple motions hiding inside a complicated pattern, and then use them to rebuild it? Welcome to Data Alchemist. This is Fourier series: how simple waves build a complex world.

## Scene 02 — Fourier's bold claim — 01:06–01:56

In eighteen oh seven, the French mathematician Joseph Fourier was studying how heat spreads through metal. He made a bold claim: almost any repeating pattern, however jagged, can be built by adding simple waves. Leading mathematicians doubted him. Smooth waves building a sharp corner? Surely not. We will test that claim ourselves. Last time, Taylor series built a curve from everything known at a single instant. Fourier works the other way: he uses one whole repeat of the pattern. Here is our plan. First, a simple wave and its hidden clock. Then a machine that unmixes waves. Then sharp corners, drawings, and the real world.

## Scene 03 — A clock and its shadow — 01:56–03:08

Start with the simplest motion there is: an arrow turning at a steady speed, like the hand of a clock. Follow only its height. Let time slide past, and the height draws a wave: a sine wave. Seen in three dimensions, the turning arrow traces a spring through time. Look at the spring from the side, and there is our wave. You may have ridden one. The London Eye is a wheel sixty metres in radius that turns once in about thirty minutes. A capsule's height rises and falls as this same wave. Every clock has three settings. Its size sets how tall the wave is: the amplitude. Its speed sets how often the wave repeats: the frequency. For sound, that is the pitch. And its starting angle sets where the wave begins: the phase. A quarter turn head start slides the whole wave along.

## Scene 04 — Clocks on clocks — 03:08–04:16

Now the trick. Put a second clock on the tip of the first, and a third on the tip of the second. The first turns once. The second turns three times, and is a third as long. The third turns five times, and is a fifth as long. Follow the height of the last tip. The three waves add, point by point, into one shape. It is our tangled sound from the start. Adding waves like this is called superposition. It is why a flute and a clarinet can play the same note and still sound different. Both repeat two hundred and twenty times a second. But each mixes in its own set of faster waves, called harmonics. Listen. So adding waves is easy. The hard question is the reverse: given only the final wave, how do we find the clocks?

## Scene 05 — Freezing a fan — 04:16–05:12

Here is a clue from everyday life. A fan turns ten times a second, far too fast to follow. Now light it with a strobe, a lamp that flashes ten times a second. Every flash catches the blades in the same place. The fan seems frozen. Flash a little slower, nine and a half times a second, and the fan seems to creep forward, half a turn each second. There is another way to freeze it. Instead of flashing, turn the camera with the fan, at exactly its speed. In the turning camera's view, the fan stands still. Mathematicians call this a rotating frame. Keep that turning camera in mind: it is the key to unmixing waves.

## Scene 06 — The frequency lock — 05:12–06:13

Back to our three clocks. Their tip traces this looping path: the hidden motion behind our sound. Now add a camera that turns at a speed we choose, and watch everything through it. Set the camera to one turn per cycle. The first clock freezes. The others keep spinning. Before we turn the dial to two, predict: which clock will freeze? None of them. No clock turns twice per cycle, so nothing locks. At three, the gold clock freezes. At five, the coral one. Each hidden clock freezes when the camera matches its speed. That is the frequency lock. To find a hidden motion, we don't chase it. We move with it.

## Scene 07 — Average away the rest — 06:13–07:18

But the clocks are tangled together in one moving tip. How do we read off just the frozen one? Lock the camera at three. Now take snapshots of the tip at twenty-four evenly spaced moments in one full cycle. Look at one spinning clock alone. Its snapshots spread evenly around a circle, so their average sits exactly at the centre. The same happens to every clock that spins in the camera's view. Over a whole cycle, they average to zero. Only the frozen clock looks the same in every snapshot, so it survives. The average lands right on its tip: size one third, starting angle zero. With the camera at two, the average lands on the centre: no clock there. Lock, then average. That is how we take a pattern apart.

## Scene 08 — Waves are arrows — 07:18–08:38

Why does this work so cleanly? It helps to think of a wave as an arrow. Take an ordinary arrow, three across and two up. To find how far across it goes, drop it onto the across direction. You get three. That works because across and up are perpendicular: moving up never changes how far across you are. Waves have their own version: multiply two waves point by point, then average. Try a one-times wave against a three-times wave. Above zero and below zero, in equal amounts. The average is exactly zero. These two waves are perpendicular. But a wave times itself is never negative, so its average is positive: one half. Now test our sound. Against a two-times wave, the average is zero: no such ingredient. Against a three-times wave, it is one sixth, half of the hidden size, one third. So each harmonic is its own perpendicular direction, and finding an ingredient is just reading off a coordinate.

## Scene 09 — The two Fourier equations — 08:38–10:01

Now we can write the machine in symbols. The pattern is f of t, repeating every T seconds. Multiply it by the backwards-turning camera, e to the minus i n omega naught t. Then average over one full period. The result, c n, is the n-th hidden clock: its length is the size, and its angle is the starting angle. Rebuilding is the reverse: set every clock spinning at its own speed and add them all. Under mild conditions, the sum is the pattern. A real sound only moves up and down, so its clocks come in mirror pairs, turning opposite ways. Their sideways motions cancel, leaving a sine or a cosine. That gives the textbook form, with a n and b n. To find b n, multiply by the matching sine, average, and double. Feed in our mystery sound. The machine reads one, zero, one third, zero, one fifth. Exactly the clocks we hid. A radio does something related: it locks onto one station's frequency, and the other stations average away.

## Scene 10 — Building a square wave — 10:01–11:20

Those sizes, one, one third, one fifth, follow a pattern. What if we keep going, one seventh, one ninth, forever? Each new wave is smooth. So predict: can smooth waves ever build a sharp jump? Watch. With five waves, the tops flatten. With twenty, the sides get steep. With one hundred, it is almost a perfect square. Only odd harmonics, sizes one over n. That is the recipe for a square wave whose top step sits at pi over four. What happens right at the jump? Every sine is zero there, so the series lands on the midpoint, halfway between top and bottom. Your turn. At the middle of the top step, every sine is plus one or minus one. What does the recipe add up to? One, minus a third, plus a fifth, minus a seventh, and so on, closes in on pi over four. The square wave hands us a famous series for pi.

## Scene 11 — The stubborn overshoot — 11:20–12:27

But look closely at the edge of the jump. The sum overshoots, then ripples. More waves should fix that. Five waves: the overshoot is about nine percent of the jump. Twenty waves: still about nine percent, just narrower. One hundred waves: narrower again, and still about nine percent. This is the Gibbs phenomenon. Every finite sum overshoots. The ripple squeezes toward the jump, so at any point away from it, the series still settles on the square. You may have seen its cousin: faint ripples beside sharp edges in heavily compressed pictures. Here is how Fourier differs from Taylor. Taylor, at the middle of a step, sees a perfectly flat line. Every derivative there is zero, so it never learns about the jump. Fourier looks at the whole cycle at once. Local knowledge, against global knowledge.

## Scene 12 — Drawing with clocks — 12:27–13:24

If clocks can rebuild a wave, could they rebuild a drawing? Trace this music symbol with a pen, round and round. Its across position repeats, and so does its up position. Combine the two into one complex number, x plus i y, just like in our complex numbers lesson. Now the pen is one repeating pattern in the plane. Run the lock machine on it. This time the clocks can turn both ways, counterclockwise and clockwise. One clock draws a circle. Five clocks, a lumpy blob. Twenty-five clocks, and the notes appear. One hundred clocks, and even the sharp corners snap into place.

## Scene 13 — Frequency layers — 13:24–14:35

Let's sort the clocks into layers: the slow ones, the middle ones, and the fast ones. The slow layer alone draws the broad shape: where the notes sit, and how big they are. Add the middle layer: the stems, the beam, the rounded heads. Add the fast layer: crisp corners and fine edges. Now flip the switch the other way. Turn off the slow clocks, and the drawing collapses into a small tangle. Fine detail has nothing to sit on without the broad shape. Here is the payoff. Out of one thousand and twenty-four clocks, just the biggest twenty already carry ninety-nine percent of the motion. Keeping the few big clocks is the heart of compression. So, our question. Yes: lock and average to find the hidden clocks, then add them back to rebuild the pattern. A sound, a square, even a drawing.

## Scene 14 — Heat in a ring — 14:35–15:37

Now the problem where it all began. Take a metal ring, one half at one hundred degrees, the other half at zero. Around the ring, the temperature is a square wave. So it is made of the same odd harmonics we just built. Fourier found that heat treats each harmonic separately. Each one simply fades, keeping its shape. Predict: which fades fastest, the slow wave or the fast ones? The fast ones. The three-times harmonic fades nine times faster than the first. The five-times harmonic, twenty-five times faster. So the sharp edges melt first, leaving one gentle wave, which slowly flattens to fifty degrees everywhere. That is why Fourier invented his series: one hard problem became many easy ones.

## Scene 15 — Pictures and particles — 15:37–16:51

The same idea lives in your phone's photos. A picture is a pattern of brightness across space, so it has slow waves and fast waves too. Keep a quarter of the wave ingredients: the planet barely changes, and the stars soften. Keep one in sixteen: the tiny stars almost vanish. Keep one in sixty-four: only the broad shapes remain. JPEG uses a close cousin, the discrete cosine transform, on small eight by eight tiles. It keeps the fine waves only roughly, because your eye barely notices them. Physics uses it too. In quantum mechanics, a particle is described by a wave. One pure wave is spread out everywhere. Add five nearby waves, and bumps form. Add twenty-five, and they cancel almost everywhere, except in one small region: a particle-like packet. To make something sit in one place, you need a spread of many waves. That idea sits at the heart of the uncertainty principle.

## Scene 16 — The hidden clocks revealed — 16:51–18:11

Let's return to where we began: the tangled wave from the start. Scan it with a frequency X-ray. Turn it sideways, and three layers appear, one behind the other. One times, size one. Three times, size one third. Five times, size one fifth. Listen to each again. Put them back together, and the original sound returns. In one picture: a clock makes a sine wave. Lock and average finds each clock. Adding the clocks rebuilds the pattern. Odd sizes build a square. Slow clocks give shape, fast clocks give detail. So what did Fourier really discover? Not just a way to separate waves, but another way of looking at patterns. In one view, we see complexity. In the other, simple clocks working together. The pattern hasn't changed. Only our perspective has. Next time: what if the pattern never repeats? That leads to the Fourier transform. Thanks for watching Data Alchemist. Subscribe, and stay curious.
