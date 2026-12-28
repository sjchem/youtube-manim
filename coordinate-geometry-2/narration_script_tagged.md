# Narration with voice tags — Conic Sections

Coordinate Geometry · Part 2. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For ElevenLabs v3/v4: paste only the scene paragraph, or use `assets/narration/elevenlabs/scene_XX.txt`.
Square brackets guide vocal delivery; they are not spoken words. Keep a warm, clear documentary tone.
`[short pause]` marks an occasional thinking beat, not a timed silence. Other punctuation supplies the natural rhythm.
Tag response varies with the selected model and cloned voice. For models without audio-tag support, use [the clean script](narration_script.md).
Generate a scene clip with editorial pauses, or use `python -m utils.narration_export --beats` for cue-aligned beat recordings. Tags do not supply exact timing.
Audio-tag syntax: [ElevenLabs documentation](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices).

## Scene 01 — Four strangers — 00:00–01:01

[warm, conversational delivery] A planet circles its star. A dish catches a signal from space. A comet swings past, and never comes back. And a raindrop makes a ring on a pond. [pause] [playful] Now take away the planet, the dish, the comet and the water. Keep only the curves. An ellipse. A parabola. A hyperbola. And a circle. They look like strangers. Two of them close up. One opens wide. And one even comes in two pieces. [pause] [awed] But all four are hiding inside one simple object. A cone. [pause] [curious] So how can four such different curves belong to one family? That is our question today. [pause] [warmly] Welcome back to Data Alchemist. This is coordinate geometry, part two: one cone, four incredible curves.

## Scene 02 — Spin a line, get a cone — 01:01–01:52

[warm, conversational delivery] Take a straight line, and lean it against an upright axis. [playful] Now spin it. The line sweeps out a cone. And because a line runs both ways, we really get two cones, tip to tip. It is called a double cone. Now slide in a flat sheet of glass. Where the glass meets the cone, there is a curve. If the glass is level, every point of that curve is equally far from the axis. [emphasized] That is our circle, from part one. The cone will not change again. From here on, we change only one thing: the tilt of the glass.

## Scene 03 — Four ways to slice — 01:52–02:53

[warm, conversational delivery] Tilt the glass a little, and the circle stretches. This is an ellipse. Keep tilting. What will happen when the glass runs exactly parallel to the side of the cone? [pause] [curious] Take a guess. It never reaches the far side, so the curve never closes. [emphasized] That is a parabola. Tilt it even more, and the glass cuts the second cone too. Two separate pieces, but one curve: a hyperbola. Circle, ellipse, parabola, hyperbola. They are all sections of a cone, so we call them conic sections. [pause] [calm] There are special cuts too. If the glass passes exactly through the tip, you get a single point, one line, or two crossing lines.

## Scene 04 — Try it with a torch — 02:53–03:39

[warm, conversational delivery] [playful] You can try this tonight. A torch sends out a cone of light, and your wall is the sheet of glass. Point it straight at the wall, and you get a circle. Lean it back, and the light stretches into an ellipse. Lean it until the top edge of the beam runs parallel to the wall. [emphasized] Now the patch never closes. A parabola. Lean a little further, and the edge becomes one branch of a hyperbola. You may find the same curve on the wall beside a lampshade.

## Scene 05 — A fire and a river — 03:39–04:40

[warm, conversational delivery] Let's leave the cone for a moment, and go to a flat field. Here is a campfire. And here is a straight river. Stand anywhere you like. You have two distances: one to the fire, and one straight across to the river. Compare them. Now a rule. Stay exactly as far from the fire as you are from the river. [pause] [curious] Predict: what path will you walk? [pause] [emphasized] A parabola. The same curve that we cut from the cone. The fixed point is called the focus. The fixed line is the directrix. Divide the first distance by the second, and you get one number: the eccentricity, e. [calm] On this path, e is exactly one.

## Scene 06 — One knob, every curve — 04:40–05:46

[warm, conversational delivery] What if we choose a different number? [playful] Let's turn e into a knob. At zero point six, you must stay closer to the fire than to the river. So you can never wander far away, and the path closes up. An ellipse. Turn the knob up. The ellipse grows longer, and longer. And at exactly one, it opens. Past one, the path opens wider, and a second branch appears on the far side of the river. A hyperbola. [pause] [curious] And the circle? Keep the size fixed, and let e shrink towards zero. The fire slides to the centre, and the river runs away to infinity. So, zero for a circle. Below one, an ellipse. Exactly one, a parabola. Above one, a hyperbola. [pause] [emphasized] One number, four curves.

## Scene 07 — A ball in the cone — 05:46–06:50

[warm, conversational delivery] [curious] But why should a sliced cone know anything about a fire and a river? In eighteen twenty-two, Germinal Dandelin found a beautiful answer. Drop a ball into the cone, like a scoop of ice cream. It touches the cone all the way round, along a ring. Now bring in the glass, until it just touches the ball. At a single point. [pause] [emphasized] That point is the focus. Pick any point P on the curve. From P, draw two lines that just touch the ball. One runs across the glass, to the focus. One runs down the side of the cone, to the ring. Two touching lines, from the same point, to the same ball. [emphasized] They are always equal. Move P anywhere you like, and they stay equal.

## Scene 08 — Why the number is fixed — 06:50–07:59

[warm, conversational delivery] [curious] Now where is the river? Spread the ring out into a flat, level sheet. Where it meets the glass, we get a straight line. That is the directrix. Look from the side. From P, two slides run down to the same level. One follows the cone. One follows the glass. Same drop, different slopes. So wherever P sits, their lengths keep the same ratio. [pause] [emphasized] And that ratio is e. It depends only on two angles: alpha, between the axis and the glass, and beta, between the axis and the side. So tilt the glass, and watch e. Level, zero. Tilted, below one. Parallel to the side, exactly one. Steeper still, above one. [pause] [awed] The tilt of a cut, and a walk beside a river, are the same story.

## Scene 09 — The equation of a parabola — 07:59–09:02

[warm, conversational delivery] Let's give the parabola its equation. Put the focus at p, zero, and the directrix at x equals minus p. Every point on the curve is in balance. Its distance to the focus equals its distance to the directrix. The distance formula from part one gives x minus p, squared, plus y squared. The way to the directrix is just x plus p. So we square that too. Both sides hide an x squared, and a p squared. [playful] They cancel. What is left is y squared equals four p x. Try p equals two, so y squared equals eight x. When x is two, y is four. How far is that point from the focus? Four. And from the directrix? [emphasized] Also four.

## Scene 10 — An old friend — 09:02–09:50

[warm, conversational delivery] The tip of the curve is called the vertex. Slide the focus away from it, and the parabola opens wider. Bring it closer, and it narrows. Now turn the whole picture by ninety degrees. x and y trade places, [warmly] and here is an old friend: y equals x squared, over four p. So every graph of y equals x squared has been quietly balancing a point and a line. [playful] Throw a ball, and if we ignore the air, gravity draws the same curve. Upside down, with its vertex moved to h, k.

## Scene 11 — How a dish listens — 09:50–10:48

[warm, conversational delivery] A satellite dish catches a faint signal from very far away. The waves arrive almost parallel. [pause] [curious] Predict: where will they go? Each ray bounces off the curve with equal angles, in and out. And every single one passes through the focus. There is something even better. [pause] [awed] They all arrive at the same moment. [pause] [curious] Why? Because on a parabola, the way to the focus is as long as the way to the directrix. So every path has the same total length. Spin the parabola around its axis, and you have a real dish. Satellite dishes, radio telescopes, even car headlights, with the light running backwards.

## Scene 12 — Two pins and a string — 10:48–11:44

[warm, conversational delivery] Now take our circle, and stretch it. The centre splits into two special points. An ellipse has two foci. [warmly] Remember the two pins and the loose string from part one? The pins are the foci. The two distances keep changing, but their sum never does. The long way across is the major axis, two a. It equals the string: ten. The short way across is the minor axis, two b. Now stop at the top. Each half of the string is five, and the pin is four from the centre. [emphasized] So b must be three. A three, four, five triangle. b squared plus c squared equals a squared.

## Scene 13 — Why the string works — 11:44–12:41

[warm, conversational delivery] Why should a sliced cone obey a rule about string? [playful] Drop in a second ball. One ball touches the glass from below, and one from above. Two balls, two touching points, two foci. From P, the way to the lower focus is as long as the way down to the lower ring. And the way to the upper focus is as long as the way up to the upper ring. Add them, and you get the distance from ring to ring, along the side of the cone. [pause] [emphasized] And that is the same all the way round. [pause] [warmly] No algebra at all. Just two balls in a cone.

## Scene 14 — The equation of an ellipse — 12:41–13:40

[warm, conversational delivery] For the equation, start with a circle that we know. Its radius is five, so we can write it as two fractions that add up to one. Now squash every height, from five down to three. Only the number under y changes. [emphasized] And that is the equation of an ellipse. How stretched is it? Compare c, the distance to a focus, with a. Four over five is zero point eight. And this is the same e as before. Keep a fixed, and turn e down to zero. A perfect circle. Now turn it up, towards one. The ellipse flattens into a line segment. [pause] [emphasized] Not a parabola. For that, the size must grow too.

## Scene 15 — The whispering room — 13:40–14:22

[warm, conversational delivery] Some old buildings have a curved wall shaped like an ellipse. Stand at one focus, and whisper. The sound spreads out in every direction. [pause] [curious] Predict: where will it gather again? [pause] [awed] At the other focus. Every path is one string long, so every part of the whisper arrives together. A friend standing there can hear you across a noisy room. Doctors use the same idea with shock waves, to break kidney stones without cutting.

## Scene 16 — Swap the sum for a difference — 14:22–15:11

[warm, conversational delivery] Keep two fixed points. [curious] But now, instead of the sum, let's keep the difference the same. Here, one distance is always six more than the other. Both of them grow as you walk, but the difference stays six. You can walk forever, and the curve never closes. Swap the two points, and you get its mirror image. [emphasized] Two branches, one hyperbola. The two turning points are the vertices. They are three from the centre, and the foci are five. So e is five over three. Bigger than one, just as we expected.

## Scene 17 — One sign changes everything — 15:11–15:56

[warm, conversational delivery] Look at the equation of our ellipse once more. Two squares, that add up to one. If one grows, the other must shrink. So the point is trapped, and the curve has to close. Now change one sign. Plus becomes minus. [pause] [curious] What do you think will happen? Both parts can grow forever, as long as their difference stays one. [emphasized] The curve breaks open. [pause] [calm] One small sign. One curve always comes home. The other never does.

## Scene 18 — The straight lines inside — 15:56–16:46

[warm, conversational delivery] Go back to the hyperbola with a equals three, and b equals four. Build a box around the centre, and draw its diagonals. Now send a point out along the curve, and watch the gap between the curve and the line. It keeps shrinking, but it never becomes zero. These two lines are called the asymptotes. [pause] [calm] Now zoom out. And out. The curve has almost turned into two straight lines, crossing at a point. [pause] [playful] Look familiar? It is like our double cone, lying on its side.

## Scene 19 — A tower of straight sticks — 16:46–17:18

[warm, conversational delivery] [playful] Here is a trick. Take two rings, joined by straight, upright sticks. It looks like a plain cylinder. Now twist the rings. Every stick stays perfectly straight. [curious] But watch the outline. [emphasized] A waist appears, and the outline is a hyperbola. Many cooling towers have this shape, and it can be built from straight beams.

## Scene 20 — One equation for all of them — 17:18–18:18

[warm, conversational delivery] We now have three equations, for three curves. [pause] [curious] Can one equation hold them all? Go back to the fire and the river. The distance to the fire is e times the distance to the river. That is the whole rule. Square it, and collect the x squared terms. In front of them, we find one minus e squared. [pause] [emphasized] Now everything depends on its sign. Below one, it is positive: an ellipse. At exactly one, it is zero, and x squared disappears: a parabola. Above one, it is negative: a hyperbola. So, how can four such different curves be one family? [pause] [emphasized] They all obey one rule. Only one number changes.

## Scene 21 — Name it without drawing it — 18:18–19:13

[warm, conversational delivery] In fact, every conic fits one long equation. And when the curve is turned, a new part appears: x times y. To name the curve, you need only three of its numbers: A, B and C. Work out B squared, minus four A C. Negative means an ellipse, or a circle. Zero means a parabola. Positive means a hyperbola. [pause] [curious] Your turn. x times y equals one. Which curve is it? A is zero, C is zero, and B is one. So the answer is one. [emphasized] It is positive, so this is a hyperbola, turned by forty-five degrees.

## Scene 22 — Throw something at the sky — 19:13–20:11

[warm, conversational delivery] [awed] Gravity knows these curves too. Isaac Newton imagined a cannon on top of a very high mountain. Fire it at just the right speed, and the ball falls around the planet in a circle. Fire it faster, and the orbit stretches into an ellipse, with the planet at one focus. Faster still, with just enough speed to escape: a parabola. And any faster, a hyperbola. [pause] [calm] It never comes back. For the Earth's own orbit, e is about zero point zero two. Almost a circle. For Halley's comet, about zero point nine seven. And in twenty seventeen, [awed] a visitor from another star came past, with an e of about one point two.

## Scene 23 — Who clapped? — 20:11–21:06

[warm, conversational delivery] Close your eyes. [playful] Someone claps. Two microphones hear it, but one of them hears it a moment earlier. That small delay tells us how much further the sound had to travel. A fixed difference. So the clap must be somewhere on a hyperbola. [pause] [curious] On which branch? The one that bends around the microphone that heard it first. Add a third microphone, and we get a second hyperbola. The two curves cross where the clap happened. [warmly] Before satellites, ships crossed the ocean this way. They compared the arrival times of radio signals, and read their position from a map of hyperbolas.

## Scene 24 — One family — 21:06–22:01

[warm, conversational delivery] [warmly] So let's bring the whole family home. One cone, and one sheet of glass, turning. Slice it, and you get four curves. Walk it, and you get one rule. Write it down, and you get one equation. Now look at our four strangers again. The ring on the pond: e is zero. The planet: below one. The dish: exactly one. And the comet: above one. [pause] [emphasized] Different shapes, one geometry. You don't have to memorise four separate facts. You can see where each one comes from. [pause] [warmly] Thank you for watching. Stay curious.
