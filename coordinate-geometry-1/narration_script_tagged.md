# Narration with voice tags — Coordinate Geometry

Visualized Mathematics · Part 1. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For ElevenLabs v3/v4: paste only the scene paragraph, or use `assets/narration/elevenlabs/scene_XX.txt`.
Square brackets guide vocal delivery; they are not spoken words. Keep a warm, clear documentary tone.
`[short pause]` marks an occasional thinking beat, not a timed silence. Other punctuation supplies the natural rhythm.
Tag response varies with the selected model and cloned voice. For models without audio-tag support, use [the clean script](narration_script.md).
Generate a scene clip with editorial pauses, or use `python -m utils.narration_export --beats` for cue-aligned beat recordings. Tags do not supply exact timing.
Audio-tag syntax: [ElevenLabs documentation](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices).

## Scene 01 — Every equation hides a shape — 00:00–01:03

[warm, conversational delivery] Here is an equation. y equals x. [pause] [playful] Don't solve it. This time, let's look at it. Think of it as a question, asked to every point on this page. Is your height the same as your distance across? Most points say no, and go dark. The ones that say yes line up, perfectly straight. [pause] [curious] Now change the question. x squared plus y squared equals nine. The points run to new places, and this time, they make a circle. Change one number, and the circle grows. Change another, and it moves. [pause] [curious] So how does an equation know which shape to draw? That is our question today. [pause] [warmly] Welcome to Data Alchemist. This is coordinate geometry, part one: how equations become shapes.

## Scene 02 — An address for every point — 01:03–02:04

[warm, conversational delivery] [warmly] There is an old story, probably just a legend, that the French thinker René Descartes lay in bed one morning, watching a fly on the ceiling. How could he tell someone exactly where that fly was? Over there is not good enough. So choose a starting point, the origin. Draw one number line across, the x axis, and one straight up, the y axis. [emphasized] Now the fly has an address. Three steps across, then two steps up. Three, two. Go left, or go down, and the numbers turn negative. Here is minus four, one. And here is minus two, minus two. In sixteen thirty-seven, Descartes published a book joining algebra to geometry, and Pierre de Fermat had the same idea. Two subjects began to speak one language.

## Scene 03 — A rule picks the points — 02:04–02:59

[warm, conversational delivery] One address gives one point. [pause] [curious] But what if we give a rule instead? Our first rule: x must equal three. y can be anything it likes. [pause] [curious] Predict: what shape will light up? [emphasized] A vertical line. Every point on it is exactly three steps across. New rule: y equals two. Now the height is fixed, and across is free. A horizontal line. Notice, nobody told the points to make a line. We only set a condition, and the shape appeared by itself. All the points that obey a rule are called a locus. And the rule, written in symbols, is an equation. [pause] [emphasized] Keep that idea. It unlocks everything that follows.

## Scene 04 — How far apart? — 02:59–03:58

[warm, conversational delivery] Here is a small city. A taxi must go from A, at one, one, to B, at five, four. It has to follow the streets. Four blocks across, and three blocks up. Seven blocks in all. But a drone can fly straight. [pause] [curious] Predict: how long is its path? The two streets and the flight path make a right-angled triangle. So build a square on each side. Sixteen small tiles, and nine small tiles. Together, they fill the big square exactly. [emphasized] Twenty-five. So its side is five. That is Pythagoras. And in symbols, it is the distance formula: the difference in x, squared, plus the difference in y, squared, all under a square root.

## Scene 05 — Slide it, then halve it — 03:58–04:42

[warm, conversational delivery] Slide both points together, anywhere you like. The addresses change, but the distance stays five. Only the differences matter. Even walk it backwards, from B to A. The differences turn negative, but their squares do not. [playful] Still five. Now two friends live at A and B. [curious] Where should they meet, to be fair to both? Halfway across, and halfway up. That is three, two and a half. It is simply the average of the two addresses. [emphasized] We call it the midpoint.

## Scene 06 — One number for steepness — 04:42–05:43

[warm, conversational delivery] A flat road. A gentle hill. A steep mountain trail. [curious] How could one number say how steep each one is? Compare how much you climb with how far you move across. Rise, divided by run. That is the slope, and we write it m. This line passes through two, two, and six, four. The run is four. The rise is two. So the slope is one half. But what if we pick two different points on the same line? [pause] [curious] Predict: does the slope change? Small triangle, large triangle, the ratio is always one half. They are similar triangles: the same shape, only zoomed. [warmly] Road signs use the same number. Ten percent means you climb ten metres for every hundred metres across.

## Scene 07 — The turning line — 05:43–06:47

[warm, conversational delivery] Let's turn a line, and watch its slope. Flat: there is no rise, so the slope is zero. At forty-five degrees, rise equals run, and the slope is one. At sixty degrees, it is the square root of three, about one point seven. [pause] [curious] Now predict. What is the slope when the line is exactly vertical? The number races away. And at vertical, there is no run at all, so we would be dividing by zero. The slope is not a huge number. [pause] [emphasized] It is undefined. Turn a little further, and the line falls from left to right. Its slope is negative. So the angle decides the slope. Rise over run is what trigonometry calls the tangent. m equals tan theta. [emphasized] Slope is direction, written as a number.

## Scene 08 — Building y = mx + c — 06:47–07:52

[warm, conversational delivery] Direction alone is not enough. These roads all point the same way, but they are in different places. Start with a line through the origin. At every point on it, apart from the origin itself, y divided by x is the slope. So y equals m x. [calm] Now lift the whole line by c. Every height grows by the same amount. y equals m x, plus c. [playful] Two knobs. Turn m, and the line swings around the place where it crosses the y axis. Turn c, and it slides up and down, without tilting at all. [warmly] You meet this line in a taxi. The starting fee is c. The price per kilometre is m. Fifty rupees to start, and twenty for each kilometre. Five kilometres costs one hundred and fifty.

## Scene 09 — One line, three names — 07:52–08:51

[warm, conversational delivery] Suppose you know one point on a line, two, two, and its slope, one half. [curious] Is that enough to draw it? Yes. From that point, every other point must give the same rise over run. That is the point-slope form. The same line can be written y equals one half x, plus one. Or, with everything on one side, x minus two y, plus two, equals zero. That is the general form. Three equations, and the line has not moved. [emphasized] They are three names for one thing. So why keep the general form? Turn the line until it is vertical. Now it has no slope, and y equals m x plus c breaks. [emphasized] But the general form still works. x minus three equals zero.

## Scene 10 — When lines meet — 08:51–09:59

[warm, conversational delivery] Stand on a railway track, and the rails seem to meet, far away. [pause] [curious] Do they? [calm] Fly up, and look down. The gap never changes. Same slope, different places. These are parallel lines. Now take two lines with different slopes. One half x, plus one. And minus two x, plus six. They must cross, exactly once. The crossing point lies on both lines, so it must pass both tests. Try two, two. Half of two, plus one, is two. Yes. Minus four, plus six, is two. [playful] Yes again. So when you solve two equations together, you are really asking where two lines meet. [warmly] Remember our taxi? A second one charges one hundred to start, but only ten for each kilometre. Which one is cheaper? Look for the crossing. Below five kilometres, take the first. Beyond five, take the second.

## Scene 11 — The right-angle secret — 09:59–11:02

[warm, conversational delivery] Those two lines seem to cross at a perfect right angle. [curious] Can their slopes prove it? Take one step along the first line: two across, one up. Now turn that step by ninety degrees, and watch its two sides. [emphasized] They trade places. The two, that went across, now goes up. The one, that went up, now goes backwards. The slope was one half. Now it is minus two. Flipped over, with its sign changed. Multiply the two slopes, and you get minus one. [calm] Turn the pair as far as you like. Both slopes change, but their product stays at minus one. There is one exception. A flat line and a vertical line are perpendicular too, but the vertical one has no slope to multiply.

## Scene 12 — The shortest path — 11:02–12:14

[warm, conversational delivery] You are standing beside a straight road. You want the shortest way to reach it. [pause] [curious] Which way do you walk? Slide the target along the road, and watch the distance. It shrinks, and shrinks, and then it grows again. The shortest path meets the road at a right angle. Every other path is the long side of a right triangle. [pause] [awed] And the equation already knows this direction. In three x, plus four y, minus twelve, equals zero, read three and four as a step. Three across, four up. It points straight away from the road. So put our point, four, three, into the left side. We get twelve. Divide by the length of that step, which is five. [emphasized] The distance is two point four. This works for any point and any line. The two bars keep the distance positive, whichever side you stand on.

## Scene 13 — One simple rule: a circle — 12:14–13:23

[warm, conversational delivery] Every line we have met keeps one thing fixed: its direction. [pause] [curious] What if we fix something else? A distance. Push in a pin. Tie on a string. Pull it tight, and walk the pencil around. [emphasized] A circle. Every point on it is the same distance from the pin. That distance is the radius, r. Stop anywhere. The string is the long side of a right triangle: x across, and y up. So x squared, plus y squared, equals r squared. It is just the distance formula again. Now watch the two squares as the pencil moves. One grows while the other shrinks, but together, they always make nine. [pause] [curious] So, how does an equation know which shape to draw? [pause] [emphasized] It keeps something fixed. Fix the direction, and you get a line. Fix the distance, and you get a circle.

## Scene 14 — Inside, on, outside — 13:23–14:16

[warm, conversational delivery] Test a few points on this circle of radius three. Three, zero gives nine. Yes, it is on the circle. Two, two gives four plus four, which is eight. [pause] [curious] Predict: where is that point? Eight is less than nine, so it is just inside. And three, two gives thirteen. That is outside. [emphasized] So one equation sorts the whole page. This is how a game checks who is standing in a healing circle. It compares x squared plus y squared with r squared. [playful] And spin the circle. Nothing changes. A line that turns gets a new slope, but a circle has no favourite direction.

## Scene 15 — Moving the circle — 14:16–15:12

[warm, conversational delivery] Now move the centre to a new place, h, k. The rule is the same: every point is r away from the centre. But we measure from the centre now. So across becomes x minus h, and up becomes y minus k. [playful] Three knobs. h slides the circle sideways. k slides it up and down. And r changes its size. [pause] [curious] Your turn. x minus two, squared, plus y plus one, squared, equals nine. Where is the centre, and what is the radius? The centre is two, minus one. Watch the signs: y plus one means y minus minus one. [emphasized] And the radius is three, not nine.

## Scene 16 — A circle in disguise — 15:12–16:12

[warm, conversational delivery] [playful] Some equations hide their shape. This one is a circle too, but it is wearing a disguise. Let's use tiles. y squared is a square. Two y is two thin strips, each one unit wide. Put the strips on two sides. It is almost a bigger square. One small corner is missing. [emphasized] Add that one tile, and it is complete: y plus one, squared. For the x part, the missing corner is four tiles. Whatever we add on the left, we add on the right. Four, plus four, plus one, is nine. And there is our circle: centre two, minus one, and radius three. [warmly] This trick is called completing the square. It turns a messy equation back into a picture.

## Scene 17 — When a circle vanishes — 16:12–17:04

[warm, conversational delivery] Here is a way to see many circles at once. Above every point, build a height of x squared plus y squared. We get a bowl. Fill it with water up to height nine. The shoreline is a circle of radius three. [calm] Let the water drop. At height four, the radius is two. At height one, it is one. At zero, only a single point is left. [pause] [curious] And below zero? [emphasized] Nothing. Two squares can never add up to a negative number. So before you draw anything, the equation tells you what is there: a circle, a single point, or nothing at all.

## Scene 18 — When a line meets a circle — 17:04–18:13

[warm, conversational delivery] [calm] Watch the sun go down over the sea. It touches the horizon at one point. Then it crosses at two. Then one again, and it is gone. A sunset is a circle meeting a line. Let's hold the circle still, and move the line instead. At height two, x squared plus four equals nine. So x squared is five, and there are two answers: plus and minus root five. Two crossing points. Raise the line. The two points slide together, and at height three, they merge. x squared is zero. The line just touches the circle. [emphasized] We call it a tangent. Go up to height four, and x squared would have to be minus seven. No real number can do that. [playful] The line has missed. Two answers, one answer, no answer. The algebra counts the meeting points for you.

## Scene 19 — Tangents — 18:13–19:21

[warm, conversational delivery] There is a faster test, and you already have it: d, the shortest distance from the centre to the line. If d is less than r, there are two crossings. If they are equal, one touch. If d is greater, no meeting at all. [pause] [curious] Your turn. Does our circle of radius three meet the road from before, three x plus four y minus twelve equals zero? Its distance from the centre is twelve over five, two point four. That is less than three. [emphasized] So it crosses twice. Now roll a tangent around the circle. At every point of contact, the radius meets it at a right angle. [warmly] Let go of a stone on a string, and this is the way it flies: along the tangent. That idea is also the beginning of calculus.

## Scene 20 — Will the robot hit the pillar? — 19:21–20:04

[warm, conversational delivery] Here is a delivery robot in a warehouse. It wants to drive in a straight line, past a round pillar. [pause] [curious] Will it hit? The robot doesn't need to try. Its path is a line. The danger zone is a circle. So it only compares d with r. Here d is one, and r is two. [emphasized] Too close. So it slides its path sideways, until d is bigger than r. [warmly] Now the way is clear. Same slope, new intercept. One small change in an equation, and nobody gets hurt.

## Scene 21 — Three circles find an earthquake — 20:04–20:42

[warm, conversational delivery] [serious] The ground shakes. One station can work out how far away the earthquake was, but not in which direction. So it could be anywhere on a circle. A second station draws a second circle, and now only two places are left. A third circle, and all three meet at a single point. [emphasized] That is the epicentre. [warmly] Your phone finds you in a similar way, with satellites, and with spheres instead of circles.

## Scene 22 — One cone, four curves — 20:42–21:35

[warm, conversational delivery] One last question. A circle uses one pin. [curious] What if we use two pins, and one loose string? The two distances change, but their total stays fixed. The pencil draws an ellipse. [pause] [awed] And here is the real surprise. The circle and the ellipse are both hiding inside one object: a cone. Slice it level, and you get a circle. Tilt the slice, an ellipse. Tilt it until it runs along the side, a parabola. Tilt it further, and you cut both halves: a hyperbola. [pause] [emphasized] One cone. Four curves. One family. That is part two.

## Scene 23 — An equation is a rule — 21:35–22:14

[warm, conversational delivery] [warmly] So let's put it all together. A line keeps its direction. A circle keeps its distance. Where they meet, both rules are true at once. And now we can return to where we began: a page full of points, and one question. [pause] [emphasized] The equation never draws anything. It is a rule, and the shape is every point that obeys it. [pause] [warmly] Thank you for watching. Stay curious, and see you in part two.
