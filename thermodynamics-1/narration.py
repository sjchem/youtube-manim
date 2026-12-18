"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a piston moving, a prediction, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.thermo_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("delta U equals q plus w", "p external times delta V").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.72
MIN_HOLD = 0.6
_WORD = re.compile(r"[A-Za-z0-9']+")


def words(line: str) -> int:
    return len(_WORD.findall(line))


TITLES: dict[str, str] = {}
SCRIPT: dict[str, list[tuple[float, str]]] = {}
HOLDS: dict[str, list[float]] = {}
DURATIONS: dict[str, float] = {}


def _scene(key: str, title: str, beats: list[tuple[str, float]]) -> None:
    TITLES[key] = title
    t = 0.0
    out: list[tuple[float, str]] = []
    holds = []
    for text, weight in beats:
        hold = max(MIN_HOLD, round(weight * HOLD_SCALE, 2))
        holds.append(hold)
        out.append((round(t, 1), text))
        t = round(t, 1) + words(text) / PACE + hold
    SCRIPT[key] = out
    HOLDS[key] = holds
    DURATIONS[key] = round(t + TRANSITION, 1)


# ---------------------------------------------------------------------------
# Chapter 1 — The pump that gets hot
# ---------------------------------------------------------------------------

_scene("01", "The pump that gets hot", [
    ("Take a bicycle pump. Block the outlet with your thumb, and push the handle down, fast.", 3.4),
    ("Feel the barrel. It's warmer. There's no flame, no heater, no chemical reaction. You only pushed a handle.", 3.2),
    ("Now run it the other way. Squeezed gas pushes a piston outward, and lifts a weight. It moves something in the outside world.", 3.6),
    ("And here's a stranger one. Let a gas rush into an empty box. It spreads out, yet it does no work at all.", 3.6),
    ("Same gas, but energy crossing in different ways, or not crossing at all. So where does the energy go, and how do we keep score?", 3.4),
    ("The warm pump, the lifting piston, and the empty box all follow one simple rule for keeping track of energy: the First Law of Thermodynamics.", 2.4),
    ("Welcome to Data Alchemist. This is thermodynamics, part one: how energy actually moves.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 2 — First, draw a boundary
# ---------------------------------------------------------------------------

_scene("02", "First, draw a boundary", [
    ("Before we follow energy, we must decide what we're watching. Let's choose the gas inside this cylinder.", 2.6),
    ("That gas is our system. The piston, the room, your hand, everything else, is the surroundings.", 3.2),
    ("Between them runs a boundary. It's imaginary, but it decides what counts as energy coming in or going out.", 2.6),
    ("A boundary can stay still, like the walls of a sealed metal can. Or it can move, like this piston.", 3.8),
    ("Draw the line, and the bookkeeping can begin.", 2.0),
])

_scene("03", "Open, closed, isolated", [
    ("Systems are sorted by what can cross that boundary.", 1.6),
    ("An open system swaps both matter and energy. A pot boiling without a lid: heat goes in, and steam escapes.", 3.8),
    ("A closed system swaps energy, but not matter. A sealed cylinder with a piston, as long as no gas leaks out.", 3.6),
    ("An isolated system swaps neither. A good vacuum flask comes close, but a perfectly isolated system is an idealisation.", 3.4),
    ("Careful, though. Wrap our cylinder in insulation. Is it isolated now? Predict.", 4.2),
    ("No. Heat can't get through, but the moving piston still carries energy in. Insulation alone isn't enough.", 3.2),
    ("For most of our story, the gas is a closed system. The molecules stay in. Energy can still cross, in two ways.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 3 — What energy is hiding inside?
# ---------------------------------------------------------------------------

_scene("04", "What is hiding inside?", [
    ("Look at this cylinder on the table. From outside, it seems perfectly still.", 2.2),
    ("Inside, nothing is still. Molecules fly, collide, and drum on the walls.", 3.8),
    ("In many substances, molecules also spin, and their atoms vibrate. And particles pull and push on each other.", 4.0),
    ("All of this microscopic energy, added together, is called internal energy, written capital U.", 3.0),
    ("It does not include the motion of the whole cylinder. Slide it across the table, or lift it onto a shelf: U is unchanged.", 3.8),
])

_scene("05", "Temperature is not internal energy", [
    ("So is internal energy just temperature? Here's a cup of hot water, and a large tank at exactly the same temperature.", 2.4),
    ("Which one holds more internal energy? Predict.", 3.8),
    ("The tank. It has a thousand times as much water, so a thousand times the internal energy. Same temperature, very different U.", 3.6),
    ("The amount of material matters. So do the substance and its state.", 1.8),
    ("But for a fixed amount of an ideal gas, there's a lovely simplification. U depends only on temperature. Warm it, and U rises. Bring it back to the same temperature, and U returns too.", 4.0),
    ("So think of U as the balance in an energy account. We rarely need the whole balance. We need how much it changes: delta U.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Heat and work are ways of transferring energy
# ---------------------------------------------------------------------------

_scene("06", "Heat and work: two doors", [
    ("How does energy get into the account? Stand the cylinder on something hotter.", 2.0),
    ("Energy flows in because of the temperature difference. That transfer is called heat, written q.", 3.6),
    ("Now insulate the cylinder, and push the piston in. Energy enters again, this time through a force moving the boundary. That transfer is called work, written w.", 3.6),
    ("Both can raise the internal energy. But here's the key idea. A system has internal energy. Heat and work only describe energy crossing the boundary, during a process.", 3.0),
    ("It's like a bank. After a transfer arrives, your account holds money, not a separate thing called transfer. After heating, the gas doesn't store heat. Its internal energy has changed.", 3.2),
])

_scene("07", "Why the pump gets hot", [
    ("Now we can explain the pump. Push quickly, so almost no energy escapes through the walls.", 2.2),
    ("Watch one molecule hit the piston. If the piston stood still, it would bounce back at the same speed.", 3.4),
    ("But this piston is moving inward. Predict: does the molecule leave faster, or slower?", 4.2),
    ("Faster. The moving piston hands it extra speed. Collisions then share that energy through the gas.", 3.4),
    ("Countless collisions later, the whole gas is moving faster. The temperature rises.", 3.8),
    ("No energy entered as heat. It entered as work. No heat transfer does not mean no energy transfer.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The First Law: keep the account balanced
# ---------------------------------------------------------------------------

_scene("08", "The first law: keep the account", [
    ("Now we can write the rule that keeps the account. In chemistry, we write: delta U equals q plus w.", 3.0),
    ("The change in internal energy equals the heat added to the system, plus the work done on the system.", 2.4),
    ("The signs follow the energy. Energy entering the system is positive. Energy leaving is negative.", 3.0),
    ("So heat absorbed makes q positive, and heat lost makes it negative. Compressing the gas makes w positive. When the gas expands and pushes outward, w is negative.", 3.2),
    ("Try it. A gas absorbs one hundred joules as heat, and while expanding, it does forty joules of work. What happens to U?", 4.2),
    ("One hundred in, forty out, sixty stays. Delta U is plus sixty joules.", 3.0),
    ("Now compress an insulated gas, doing sixty joules of work on it. No heat enters, yet U still rises by sixty joules. Same change, different transfer.", 3.2),
    ("This is the first law of thermodynamics: energy conservation for a system. It doesn't say energy must stay inside. It says every change must be accounted for.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 6 — The destination does not tell you the journey
# ---------------------------------------------------------------------------

_scene("09", "The destination, not the journey", [
    ("Two hikers start in the same valley, and finish on the same summit.", 2.2),
    ("One takes the steep path. The other winds slowly around the mountain.", 4.4),
    ("The winding trail is about three times as long. But both hikers climb exactly eight hundred metres.", 3.2),
    ("Height depends only on where you start and finish. Distance depends on the route.", 2.4),
    ("Internal energy behaves like height. It's a state function: delta U depends only on the starting and final states.", 3.0),
    ("Heat and work behave like distance. They depend on the path.", 2.2),
    ("Take a gas between the same two states by two routes. On one, it absorbs one hundred joules and does forty joules of work. On the other, it absorbs eighty and does twenty.", 3.6),
    ("Different heat. Different work. The same sixty joule rise in U. The endpoints fix delta U. The route decides the heat and the work.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 7 — How a gas pushes the outside world
# ---------------------------------------------------------------------------

_scene("10", "How a gas pushes the world", [
    ("Let's make work concrete. Molecules strike the piston from below. Together, their hits make the gas pressure.", 3.2),
    ("Above the piston, the atmosphere and any weights push back. That push is the external pressure.", 2.6),
    ("When the gas expands against a steady external pressure, the work is: w equals minus p external times delta V.", 3.0),
    ("Expansion makes delta V positive, so w is negative: energy leaves. Compression makes delta V negative, so w is positive.", 2.6),
    ("Notice which pressure appears. Not the gas pressure, but the external pressure the boundary moves against.", 2.4),
    ("An example. A gas expands from one litre to three litres against a steady one bar. Delta V is two litres.", 3.6),
    ("One bar litre is one hundred joules, so the gas does two hundred joules of work. w equals minus two hundred joules.", 3.2),
    ("On a pressure volume graph, that work is an area: the external pressure, times how far the volume changes.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 8 — One heavy load or many grains of sand?
# ---------------------------------------------------------------------------

_scene("11", "One heavy load, or grains of sand?", [
    ("Here's a better question. Can the same gas, expanding to the same final volume, deliver different amounts of work?", 2.4),
    ("Keep the gas at constant temperature, touching a large reservoir. It starts at three bar, in one litre.", 2.8),
    ("First, hold it down with a heavy load, then remove most of it at once. The outside pressure drops to one bar, and the piston leaps up to three litres.", 3.8),
    ("The work is the area under one bar: two hundred joules. That sudden expansion is irreversible.", 3.0),
    ("Now start again, but use sand. Remove one grain at a time. Each time, the outside pressure drops a little, and the gas expands a little.", 3.8),
    ("Predict: will the gas deliver more work, or less?", 3.8),
    ("More. Two steps give two hundred and fifty joules. Four steps, two hundred and eighty-five. Finer and finer grains climb toward about three hundred and thirty joules.", 5.4),
    ("In the limit, the outside pressure is always just a hair below the gas pressure. That's a reversible expansion: a tiny change could send it back the other way.", 3.0),
    ("Slow isn't enough, though. A slow piston with friction still wastes energy, so it isn't reversible.", 2.4),
    ("For this ideal gas at constant temperature, the reversible path gives the most work out. In our signs, that's the most negative w.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Where does the work come from?
# ---------------------------------------------------------------------------

_scene("12", "Where does the work come from?", [
    ("Something seems odd. The temperature stayed constant, so the ideal gas kept the same internal energy. Yet it did work.", 2.4),
    ("So where did that energy come from? Think before we zoom out.", 3.8),
    ("From the reservoir. Delta U is zero, so q plus w is zero. Every joule that leaves as work enters as heat.", 3.4),
    ("The reversible route did about three hundred and thirty joules of work, so it absorbed about three hundred and thirty joules of heat. The sudden route: two hundred, and two hundred.", 3.4),
    ("Same start, same finish, the same zero change in U. Different heat, different work. Path dependence, in action.", 3.0),
    ("Now take the reservoir away, and insulate the cylinder. The gas still pushes the piston out, but no heat flows in to replace the energy.", 2.8),
    ("Molecules bounce off a retreating piston more slowly. U falls, so the temperature falls. Expansion doesn't automatically mean cooling. It depends on which transfers are allowed.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 10 — Expansion without work
# ---------------------------------------------------------------------------

_scene("13", "Expansion without work", [
    ("Now the strangest experiment. A rigid, insulated box with two compartments. One holds gas. The other is empty: a vacuum.", 2.8),
    ("Remove the partition.", 1.6),
    ("The gas rushes into the empty side, and its volume triples. Surely it did work. Predict: did it?", 4.4),
    ("It didn't. There's nothing in the vacuum to push against. The external pressure is zero, so the work is zero.", 3.0),
    ("The box is insulated, so q is zero too. No heat, no work: delta U is zero.", 2.8),
    ("For an ideal gas, that means the temperature doesn't change. It starts at three hundred kelvin, and ends at three hundred kelvin.", 3.6),
    ("Compare the insulated piston, from the same start. Pushing a load out, the gas cooled to two hundred and twenty kelvin. Into a vacuum, it doesn't cool at all.", 3.8),
    ("That's our answer. A volume change alone never tells you the work. Ask what the gas pushed against, and track heat and work separately.", 3.6),
    ("Real gases can change temperature slightly, because their molecules attract each other. But the lesson stands.", 2.2),
])

# ---------------------------------------------------------------------------
# Chapter 11 — What the First Law can, and cannot, tell us
# ---------------------------------------------------------------------------

_scene("14", "Your turn, and the endless machine", [
    ("Your turn. You compress a gas, doing one hundred and fifty joules of work on it, while it releases fifty joules of heat. What is delta U?", 2.4),
    ("Pause, and try it.", 6.2),
    ("Work in: plus one hundred and fifty. Heat out: minus fifty. Delta U is plus one hundred joules.", 3.2),
    ("Now, what about a machine that makes energy forever? Run any machine through a full cycle, back to its exact starting state. U is a state function, so its total change is zero.", 3.2),
    ("So any work it delivers must be paid for: by fuel, a battery, incoming heat, or a falling weight. Something in the account always pays.", 3.4),
    ("A machine that delivers work forever, with nothing paying for it, would break the first law.", 2.8),
])

_scene("15", "What the first law cannot tell us", [
    ("But the first law can't tell us everything. It balances the account, but it doesn't choose a direction.", 2.4),
    ("Heat flows from hot to cold, never the reverse by itself. And the spread out gas never gathers back on one side, even though energy would allow it.", 4.2),
    ("To explain direction, we'll need entropy. For now, here's what we built.", 1.8),
    ("Choose the system and its boundary. Heat moves energy because of a temperature difference. Work moves energy through a moving boundary. Internal energy records the change: delta U equals q plus w. Heat and work depend on the journey. Delta U depends only on the endpoints.", 5.2),
    ("The warm pump, the lifting piston, and the gas spreading into a vacuum all obey the same accounting rule.", 3.4),
    ("Next time: most reactions happen with the atmosphere pushing back, and some energy goes into making room. We'll build the quantity that accounts for it: enthalpy.", 3.2),
    ("Thanks for watching Data Alchemist. Subscribe, and stay curious.", 3.6),
])
