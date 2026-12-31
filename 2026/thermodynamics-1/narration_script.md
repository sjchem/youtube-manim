# Narration — Thermodynamics

Thermodynamics · Part 1. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For expressive cloned-voice generation, use [the tagged script](narration_script_tagged.md) or `assets/narration/elevenlabs/scene_XX.txt` (ElevenLabs v3/v4).
The plain-text files directly inside `assets/narration/` contain clean prose. Timing targets are in `narration_cues.md`.

## Scene 01 — The pump that gets hot — 00:00–01:11

Take a bicycle pump. Block the outlet with your thumb, and push the handle down, fast. Feel the barrel. It's warmer. There's no flame, no heater, no chemical reaction. You only pushed a handle. Now run it the other way. Squeezed gas pushes a piston outward, and lifts a weight. It moves something in the outside world. And here's a stranger one. Let a gas rush into an empty box. It spreads out, yet it does no work at all. Same gas, but energy crossing in different ways, or not crossing at all. So where does the energy go, and how do we keep score? The warm pump, the lifting piston, and the empty box all follow one simple rule for keeping track of energy: the First Law of Thermodynamics. Welcome to Data Alchemist. This is thermodynamics, part one: how energy actually moves.

## Scene 02 — First, draw a boundary — 01:11–01:52

Before we follow energy, we must decide what we're watching. Let's choose the gas inside this cylinder. That gas is our system. The piston, the room, your hand, everything else, is the surroundings. Between them runs a boundary. It's imaginary, but it decides what counts as energy coming in or going out. A boundary can stay still, like the walls of a sealed metal can. Or it can move, like this piston. Draw the line, and the bookkeeping can begin.

## Scene 03 — Open, closed, isolated — 01:52–02:54

Systems are sorted by what can cross that boundary. An open system swaps both matter and energy. A pot boiling without a lid: heat goes in, and steam escapes. A closed system swaps energy, but not matter. A sealed cylinder with a piston, as long as no gas leaks out. An isolated system swaps neither. A good vacuum flask comes close, but a perfectly isolated system is an idealisation. Careful, though. Wrap our cylinder in insulation. Is it isolated now? Predict. No. Heat can't get through, but the moving piston still carries energy in. Insulation alone isn't enough. For most of our story, the gas is a closed system. The molecules stay in. Energy can still cross, in two ways.

## Scene 04 — What is hiding inside? — 02:54–03:37

Look at this cylinder on the table. From outside, it seems perfectly still. Inside, nothing is still. Molecules fly, collide, and drum on the walls. In many substances, molecules also spin, and their atoms vibrate. And particles pull and push on each other. All of this microscopic energy, added together, is called internal energy, written capital U. It does not include the motion of the whole cylinder. Slide it across the table, or lift it onto a shelf: U is unchanged.

## Scene 05 — Temperature is not internal energy — 03:37–04:37

So is internal energy just temperature? Here's a cup of hot water, and a large tank at exactly the same temperature. Which one holds more internal energy? Predict. The tank. It has a thousand times as much water, so a thousand times the internal energy. Same temperature, very different U. The amount of material matters. So do the substance and its state. But for a fixed amount of an ideal gas, there's a lovely simplification. U depends only on temperature. Warm it, and U rises. Bring it back to the same temperature, and U returns too. So think of U as the balance in an energy account. We rarely need the whole balance. We need how much it changes: delta U.

## Scene 06 — Heat and work: two doors — 04:37–05:31

How does energy get into the account? Stand the cylinder on something hotter. Energy flows in because of the temperature difference. That transfer is called heat, written q. Now insulate the cylinder, and push the piston in. Energy enters again, this time through a force moving the boundary. That transfer is called work, written w. Both can raise the internal energy. But here's the key idea. A system has internal energy. Heat and work only describe energy crossing the boundary, during a process. It's like a bank. After a transfer arrives, your account holds money, not a separate thing called transfer. After heating, the gas doesn't store heat. Its internal energy has changed.

## Scene 07 — Why the pump gets hot — 05:31–06:22

Now we can explain the pump. Push quickly, so almost no energy escapes through the walls. Watch one molecule hit the piston. If the piston stood still, it would bounce back at the same speed. But this piston is moving inward. Predict: does the molecule leave faster, or slower? Faster. The moving piston hands it extra speed. Collisions then share that energy through the gas. Countless collisions later, the whole gas is moving faster. The temperature rises. No energy entered as heat. It entered as work. No heat transfer does not mean no energy transfer.

## Scene 08 — The first law: keep the account — 06:22–07:45

Now we can write the rule that keeps the account. In chemistry, we write: delta U equals q plus w. The change in internal energy equals the heat added to the system, plus the work done on the system. The signs follow the energy. Energy entering the system is positive. Energy leaving is negative. So heat absorbed makes q positive, and heat lost makes it negative. Compressing the gas makes w positive. When the gas expands and pushes outward, w is negative. Try it. A gas absorbs one hundred joules as heat, and while expanding, it does forty joules of work. What happens to U? One hundred in, forty out, sixty stays. Delta U is plus sixty joules. Now compress an insulated gas, doing sixty joules of work on it. No heat enters, yet U still rises by sixty joules. Same change, different transfer. This is the first law of thermodynamics: energy conservation for a system. It doesn't say energy must stay inside. It says every change must be accounted for.

## Scene 09 — The destination, not the journey — 07:45–08:57

Two hikers start in the same valley, and finish on the same summit. One takes the steep path. The other winds slowly around the mountain. The winding trail is about three times as long. But both hikers climb exactly eight hundred metres. Height depends only on where you start and finish. Distance depends on the route. Internal energy behaves like height. It's a state function: delta U depends only on the starting and final states. Heat and work behave like distance. They depend on the path. Take a gas between the same two states by two routes. On one, it absorbs one hundred joules and does forty joules of work. On the other, it absorbs eighty and does twenty. Different heat. Different work. The same sixty joule rise in U. The endpoints fix delta U. The route decides the heat and the work.

## Scene 10 — How a gas pushes the world — 08:57–10:12

Let's make work concrete. Molecules strike the piston from below. Together, their hits make the gas pressure. Above the piston, the atmosphere and any weights push back. That push is the external pressure. When the gas expands against a steady external pressure, the work is: w equals minus p external times delta V. Expansion makes delta V positive, so w is negative: energy leaves. Compression makes delta V negative, so w is positive. Notice which pressure appears. Not the gas pressure, but the external pressure the boundary moves against. An example. A gas expands from one litre to three litres against a steady one bar. Delta V is two litres. One bar litre is one hundred joules, so the gas does two hundred joules of work. w equals minus two hundred joules. On a pressure volume graph, that work is an area: the external pressure, times how far the volume changes.

## Scene 11 — One heavy load, or grains of sand? — 10:12–11:57

Here's a better question. Can the same gas, expanding to the same final volume, deliver different amounts of work? Keep the gas at constant temperature, touching a large reservoir. It starts at three bar, in one litre. First, hold it down with a heavy load, then remove most of it at once. The outside pressure drops to one bar, and the piston leaps up to three litres. The work is the area under one bar: two hundred joules. That sudden expansion is irreversible. Now start again, but use sand. Remove one grain at a time. Each time, the outside pressure drops a little, and the gas expands a little. Predict: will the gas deliver more work, or less? More. Two steps give two hundred and fifty joules. Four steps, two hundred and eighty-five. Finer and finer grains climb toward about three hundred and thirty joules. In the limit, the outside pressure is always just a hair below the gas pressure. That's a reversible expansion: a tiny change could send it back the other way. Slow isn't enough, though. A slow piston with friction still wastes energy, so it isn't reversible. For this ideal gas at constant temperature, the reversible path gives the most work out. In our signs, that's the most negative w.

## Scene 12 — Where does the work come from? — 11:57–13:12

Something seems odd. The temperature stayed constant, so the ideal gas kept the same internal energy. Yet it did work. So where did that energy come from? Think before we zoom out. From the reservoir. Delta U is zero, so q plus w is zero. Every joule that leaves as work enters as heat. The reversible route did about three hundred and thirty joules of work, so it absorbed about three hundred and thirty joules of heat. The sudden route: two hundred, and two hundred. Same start, same finish, the same zero change in U. Different heat, different work. Path dependence, in action. Now take the reservoir away, and insulate the cylinder. The gas still pushes the piston out, but no heat flows in to replace the energy. Molecules bounce off a retreating piston more slowly. U falls, so the temperature falls. Expansion doesn't automatically mean cooling. It depends on which transfers are allowed.

## Scene 13 — Expansion without work — 13:12–14:37

Now the strangest experiment. A rigid, insulated box with two compartments. One holds gas. The other is empty: a vacuum. Remove the partition. The gas rushes into the empty side, and its volume triples. Surely it did work. Predict: did it? It didn't. There's nothing in the vacuum to push against. The external pressure is zero, so the work is zero. The box is insulated, so q is zero too. No heat, no work: delta U is zero. For an ideal gas, that means the temperature doesn't change. It starts at three hundred kelvin, and ends at three hundred kelvin. Compare the insulated piston, from the same start. Pushing a load out, the gas cooled to two hundred and twenty kelvin. Into a vacuum, it doesn't cool at all. That's our answer. A volume change alone never tells you the work. Ask what the gas pushed against, and track heat and work separately. Real gases can change temperature slightly, because their molecules attract each other. But the lesson stands.

## Scene 14 — Your turn, and the endless machine — 14:37–15:39

Your turn. You compress a gas, doing one hundred and fifty joules of work on it, while it releases fifty joules of heat. What is delta U? Pause, and try it. Work in: plus one hundred and fifty. Heat out: minus fifty. Delta U is plus one hundred joules. Now, what about a machine that makes energy forever? Run any machine through a full cycle, back to its exact starting state. U is a state function, so its total change is zero. So any work it delivers must be paid for: by fuel, a battery, incoming heat, or a falling weight. Something in the account always pays. A machine that delivers work forever, with nothing paying for it, would break the first law.

## Scene 15 — What the first law cannot tell us — 15:39–16:56

But the first law can't tell us everything. It balances the account, but it doesn't choose a direction. Heat flows from hot to cold, never the reverse by itself. And the spread out gas never gathers back on one side, even though energy would allow it. To explain direction, we'll need entropy. For now, here's what we built. Choose the system and its boundary. Heat moves energy because of a temperature difference. Work moves energy through a moving boundary. Internal energy records the change: delta U equals q plus w. Heat and work depend on the journey. Delta U depends only on the endpoints. The warm pump, the lifting piston, and the gas spreading into a vacuum all obey the same accounting rule. Next time: most reactions happen with the atmosphere pushing back, and some energy goes into making room. We'll build the quantity that accounts for it: enthalpy. Thanks for watching Data Alchemist. Subscribe, and stay curious.
