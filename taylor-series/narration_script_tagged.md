# Narration with voice tags — Taylor Series

Visualized Mathematics — Master Class. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For ElevenLabs v3/v4: paste only the scene paragraph, or use `assets/narration/elevenlabs/scene_XX.txt`.
Square brackets guide vocal delivery; they are not spoken words. Keep a warm, clear documentary tone.
`[short pause]` marks an occasional thinking beat, not a timed silence. Other punctuation supplies the natural rhythm.
Tag response varies with the selected model and cloned voice. For models without audio-tag support, use [the clean script](narration_script.md).
Generate a scene clip with editorial pauses, or use `python -m utils.narration_export --beats` for cue-aligned beat recordings. Tags do not supply exact timing.
Audio-tag syntax: [ElevenLabs documentation](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices).

## Scene 01 — A spaceship in the dark — 00:00–01:00

[warm, conversational delivery] Imagine you are flying a spaceship around a planet. [short pause] [tense] Suddenly, every sensor goes dark. You can no longer see where you are going. But in the last instant before the blackout, you recorded four things: where you were, how fast you were moving, how your velocity was changing, and even how that change was changing. [pause] So here is our question. [curious] How much of the future is hidden inside a single instant? In the complex numbers master class, an arrow turned in a plane. Today that plane comes back, to explain something strange. [pause] [warmly] Welcome to Data Alchemist. Our tool is one of the most useful ideas in mathematics, the Taylor series. We will meet it in motion, in curves, inside your calculator, in a hot steel bridge, and in the way AI learns.

## Scene 02 — What one instant knows — 01:00–02:00

[warm, conversational delivery] [calm] Freeze the ship at that last instant. Its position is a single point. Its velocity is an arrow along the path. For this steady circular orbit, acceleration points toward the planet. Jerk, the change in acceleration, points backwards along the path. These predictions assume the same motion continues; an unexpected force would change the future. A derivative measures how something changes. Velocity is the change in position; acceleration is the change in velocity; jerk is the change in acceleration. Each gives another reading at the same instant. The first layers make a simple motion recipe: start where you are, add how far your speed takes you, then correct for acceleration. With constant acceleration, this familiar physics equation is exact. [short pause] [curious] That familiar equation is secretly the start of a Taylor series. Let's see what it can predict.

## Scene 03 — Predictions, layer by layer — 02:00–03:13

[warm, conversational delivery] Let's predict the ship's path, one layer at a time. [pause] [curious] Before it moves, guess: how many layers do we need to stay on the orbit? [short pause] Position only: the ship just stays put. That prediction fails at once. Add velocity: the ship flies off along a straight line, the tangent. Good for a moment, then it drifts away. Add acceleration, with its one half: the path curves toward the planet and hugs the orbit for longer. Add jerk, with a one sixth: the prediction bends back and stays close for longer still. Now measure the miss after about a sixth of an orbit. Position only misses by ninety-six percent of the radius. With velocity, forty-nine percent. With acceleration, sixteen percent. [emphasized] With jerk, just four percent. Here each extra layer improves the nearby prediction. [pause] [curious] But two questions remain. Where do the one half and the one sixth come from? And how far ahead can a prediction possibly reach?

## Scene 04 — Copy a curve with knobs — 03:13–04:16

[warm, conversational delivery] Leave the ship for a moment. Here is a famous curve, y equals e to the x, the curve that grows in proportion to itself. Our job: copy it near zero using only simple powers of x. Think of a polynomial as a machine with knobs: a constant, a number times x, a number times x squared, and so on. We turn the knobs one at a time. [short pause] Knob one: match the height. At x equals zero every power of x vanishes, so the constant alone must equal e to the zero, which is one. A flat line at height one. Right height, wrong direction. [short pause] Knob two: match the slope. The slope of e to the x at zero is also one, so we tilt the line. One plus x. Now it touches the curve and points the same way. [emphasized] That's the tangent line.

## Scene 05 — Where one half comes from — 04:16–05:16

[warm, conversational delivery] Knob three: match the bend. The curve bends upward, and its second derivative at zero is one. [pause] [curious] How much x squared do we need? Make a guess. Watch x squared. Differentiate it once and you get two x. Differentiate again and you get two. So x squared bends twice as fast as we need. [emphasized] We need only one half of it. That's where the one half comes from: one plus x plus x squared over two. Now x cubed. Watch the power fall down every time we differentiate: three, then two, then one. [short pause] Three times two times one is six. So the next knob is one sixth. The numbers piling up are factorials. Three factorial is six, four factorial is twenty-four, and five factorial is one hundred and twenty.

## Scene 06 — The recipe and the number e — 05:16–06:19

[warm, conversational delivery] So the recipe is simple. Measure a change, divide by the matching factorial, and add a correction. That is what this compact formula says. [warmly] Nobody needs to memorize it; the pictures explain why it works. For e to the x, every derivative at zero is one. Watch each new term hug the curve a little further from zero. Check at x equals one. One plus one is two. Add one half: two point five. Add one sixth: about two point six seven. [pause] [warmly] Your turn. What is the next term? Pause and guess. [short pause] It's one over twenty-four, giving about two point seven zero eight. The terms shrink fast, and the sum closes in on e, about two point seven one eight. [pause] [curious] But why factorials? There is a second, beautiful answer, and it is geometry.

## Scene 07 — The one half is a triangle — 06:19–07:09

[warm, conversational delivery] Back to motion. On a velocity time graph, the distance travelled is the area under the graph. Constant velocity: four metres per second for three seconds. The area is a rectangle, twelve metres. One layer, one stretch of time. Now start from rest with a constant acceleration of two metres per second squared. The velocity climbs in a straight line, up to six metres per second. [pause] [curious] Predict: what shape is the area now? A triangle, exactly half of the rectangle around it. Half of three times six is nine metres. And one half a t squared gives the same nine metres. [emphasized] The one half is a triangle.

## Scene 08 — Two moments, two orders — 07:09–07:47

[warm, conversational delivery] [curious] Why exactly half? Pick two moments inside those three seconds, and call them s and u. Every pair is one point in a square. The triangle holds the pairs where u comes before s. The other half holds the opposite order. [short pause] A numerical experiment: drop four hundred random pairs. Two hundred and two land in our triangle, about half. Two moments can be ordered in two ways, and by symmetry each order gets an equal share. [emphasized] That two is two factorial.

## Scene 09 — Six pieces of a cube — 07:47–08:48

[warm, conversational delivery] Now add jerk, so the acceleration itself grows. Three layers of accumulation means three moments to order, and the square becomes a cube. Three moments can be ordered in three times two times one, six ways. Each ordering fills a pointed solid inside the cube, a tetrahedron. [pause] [awed] Watch the cube come apart. Six tetrahedra, all the same size, each one sixth of the cube. Random points agree: of six hundred, ninety-nine land in one piece, close to one in six. That is the one sixth in jerk times t cubed over six. Four moments give twenty-four orderings, so one over twenty-four. In general, one over n factorial. [pause] [emphasized] The factorial is not just algebra. It is the geometry of putting moments in order.

## Scene 10 — Anchor anywhere — 08:48–09:45

[warm, conversational delivery] So far we have always expanded around zero. But the instant we know can be anywhere. [short pause] Call that anchor point a. Watch a matching parabola slide along a sine wave. Wherever we anchor it, it copies the height, the slope and the bend at that point. Measure distance from the anchor and use the same recipe: start at its height, follow its slope, correct for its bend, and keep building. A finite version is a Taylor polynomial. Anchored at zero, it is called a Maclaurin polynomial. Keep adding terms forever and you get the Taylor series. Does it really equal the function? That question will matter soon. The input could be time, temperature, a sound wave, or a setting inside an AI model. [warmly] The language is universal.

## Scene 11 — A polynomial learns to wave — 09:45–11:04

[warm, conversational delivery] Let's build the series for sine. Differentiate sine and you get cosine; then minus sine, then minus cosine, then sine again. The derivatives go round in a cycle of four. At zero, that cycle reads zero, one, zero, minus one. So only odd powers survive, with alternating signs: x minus x cubed over six, plus x to the fifth over one hundred and twenty, and so on. [pause] [curious] Predict: these nonconstant polynomials eventually shoot away. Can adding more terms help them follow a wave that wiggles forever? [awed] Watch. Adding terms brings a wider stretch of the wave into view. The green curve follows more of the white wave. For any fixed input, enough terms bring the sum as close to sine as we like. The sine series works for every real number in radians, and so do the series for cosine and for e to the x. [pause] [warmly] And remember the spaceship? Its predictions across were the cosine series, and its predictions upward were the sine series. [emphasized] The orbit was a Taylor series all along.

## Scene 12 — The secret inside your calculator — 11:04–12:08

[warm, conversational delivery] How can we find the sine of zero point five without drawing a triangle? Let us build a simple demonstration using ordinary arithmetic. Use four terms of the series. Start with zero point five. Subtract zero point five cubed over six. Add the fifth power over one hundred and twenty. Subtract the seventh power over five thousand and forty. [short pause] Watch the digits lock in, one term at a time. [emphasized] Four terms give seven correct decimal places. The error is about five billionths. Real calculators may use tuned polynomials or other algorithms. This is a demonstration of the idea: turn a hard function into simpler arithmetic. [pause] [warmly] And the idea is older than Taylor. Around fourteen hundred, Madhava of Sangamagrama in Kerala found infinite series for sine and cosine, about three centuries before Brook Taylor published his general method in seventeen fifteen.

## Scene 13 — An innocent curve — 12:08–13:05

[warm, conversational delivery] More terms helped our first examples. Will they always help? Meet an innocent curve: one over one plus x squared. Along the real number line, it is smooth everywhere. No corners, no cliffs. Its series is simple: one minus x squared plus x to the fourth minus x to the sixth, and so on. Watch the partial sums. Between minus one and one, they settle onto the curve. [short pause] Outside, they fly away wildly, and more terms only make it worse. At x equals one, the sums just flip: one, zero, one, zero, forever. [pause] [curious] But look at the curve at one. Nothing happens there. So why does the prediction hit an invisible wall at a distance of one?

## Scene 14 — Towers in the complex plane — 13:05–14:23

[warm, conversational delivery] The clue hides in a bigger map: the complex plane. The horizontal direction holds real numbers; the other holds imaginary numbers. Let our input move across this map. Above every point of the plane, plot the size of the function. Over the real line, we see our gentle bell. [pause] [awed] But off the line, two towers shoot up to infinity, at i and at minus i. There, one plus z squared is zero. Both towers stand exactly one unit from zero. Draw the largest circle around zero that avoids them. Its radius is one. That circle is the disc of convergence, and its radius is the radius of convergence. Inside it the series works; beyond it, the series must fail. The wall on the real line is the shadow of towers we couldn't see. [pause] So here is our answer. [emphasized] For this curve, the nearest hidden singularities set how far this one series can reach. That is a limit of the series, not a promise of perfect forecasts from a few readings.

## Scene 15 — Move the anchor — 14:23–15:06

[warm, conversational delivery] [warmly] Your turn. Expand the same function around x equals one instead of zero. How far will the series reach now? [short pause] Think about distances in the plane. [pause] The towers are at i and minus i. From one, each is root two away, about one point four one. So the series around one works from about minus zero point four one to two point four one. And e to the x, sine and cosine? Their landscapes have no towers at all. Their radius of convergence is infinite, so their series work everywhere.

## Scene 16 — Smooth is not enough — 15:06–16:00

[warm, conversational delivery] [serious] One last warning. Smooth is not enough. Meet e to the minus one over x squared, with the value zero at x equals zero. Zoom in near zero. Flatter, and flatter, and flatter. At x equals one tenth, its value has forty-three zeros after the decimal point. Every derivative at zero is exactly zero. So its Taylor series is zero, term after term: a flat line. [pause] Yet the function is positive everywhere except at zero. All those readings at zero miss the rise away from zero. Functions that really equal their Taylor series near every point are called analytic. Sine, cosine and e to the x are analytic. [emphasized] This one is smooth, but not analytic.

## Scene 17 — Why bridges have gaps — 16:00–16:58

[warm, conversational delivery] [warmly] Now, two real payoffs. First: why do solids expand when heated? A one hundred metre steel bridge, warmed by thirty degrees, grows by about three point six centimetres. That's why bridges have expansion joints. Zoom in to two neighbouring atoms. Their energy depends on their separation. At the resting distance the force is zero, so the energy curve is flat at the bottom. Taylor-expand around that bottom. The constant doesn't matter, the slope term is zero, so the first term that counts is the square term: a parabola. A perfect spring. Heat the spring. The atoms swing wider. But a parabola is symmetric, so they spend as long stretched as squeezed. [pause] [curious] Predict: does the average separation change? [short pause] [emphasized] It doesn't. A perfect spring can't explain expansion.

## Scene 18 — The lopsided bond — 16:58–17:46

[warm, conversational delivery] [curious] A real bond is lopsided. Squeezing atoms together costs a lot of energy; pulling them apart is easier. The next Taylor term, the cubic, captures this tilt. Heat the lopsided well. The atoms swing further on the stretched side than on the squeezed side, so the average separation shifts outward. [short pause] Hotter still, and it shifts further. Add that tiny shift over billions of bonds, and the whole bridge grows. [pause] [emphasized] A term we might throw away as a tiny correction changes the behaviour of a whole solid. This is a simple model; real materials have other effects too, and a few even shrink when heated.

## Scene 19 — How AI takes a step — 17:46–18:35

[warm, conversational delivery] [warmly] Second payoff: how does an AI learn? Training means lowering a number called the loss, which measures how wrong the model is. The loss is a landscape over millions of settings. The optimizer can't see the whole landscape. Like our spaceship in the dark, it only knows where it is, and the derivatives there. First-order Taylor: near here, the landscape looks like its tangent. So take a step downhill, against the slope. [emphasized] That's gradient descent. Step, measure the slope again, and step again. The step size is called the learning rate. Too large, and you overshoot; too small, and learning crawls.

## Scene 20 — Newton jumps into the bowl — 18:35–19:38

[warm, conversational delivery] Second-order Taylor adds the bend. Now the local model is a parabola, a bowl. Instead of a small step, jump straight to the bottom of the bowl. [emphasized] That is Newton's method. For this exact upward-opening parabola, one jump lands exactly on the minimum. On a more complicated landscape the bowl is only a local guess. We repeat the fit, taking care with each step. Here it takes a few jumps; other landscapes can be harder. [pause] [curious] So why doesn't every AI do this? With a billion parameters, the bend becomes a table with a billion times a billion entries: ten to the eighteen. Far too many. Large networks mostly use clever first-order methods, such as Adam W. [pause] [warmly] A different machine, the same idea as our spaceship: learn from the present, build a simple local model, take the next step.

## Scene 21 — How far the present can take us — 19:38–20:48

[warm, conversational delivery] [warmly] Let's put it all together. One instant holds layers: value, slope, bend, and more. Each measured change gives a correction, scaled by the matching factorial. And the factorial is geometry: n moments can be ordered in n factorial ways. For sine, cosine and e to the x, these series can reach any fixed input. Complicated curves become arithmetic. Some series have limits, like the circle around our hidden towers. And a perfectly smooth curve can still escape its series. The lopsided motion of atoms helps explain expanding bridges. Small local models also guide learning machines. [pause] [reflective] Back to our spaceship in the dark. We start with what we know. We measure how it changes, then how that change changes. Layer by layer, we build an approximation of the unknown. [pause] [emphasized] The Taylor series does not give us unlimited knowledge of the future. It shows us how far our knowledge of the present can take us.

## Scene 22 — Stay curious — 20:48–20:59

[warm, conversational delivery] Thank you for watching. If Taylor series finally clicked, subscribe for the next master class. [warmly] Stay curious, and keep following the mathematics.
