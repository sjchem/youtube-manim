"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a piston moving, a prediction, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.echem_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("Z n two plus", "delta G equals minus n F E", "one point one zero volts").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.64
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
# Chapter 1 — The electricity hidden inside matter
# ---------------------------------------------------------------------------

_scene("01", "The electricity hidden inside matter", [
    ("Unlock your phone. Start an electric car. Click on a flashlight. Each time, something remarkable happens inside a battery.", 3.0),
    ("No spinning turbine. No flame. No generator. Just atoms trading electrons and making a current.", 3.2),
    ("Here's the strange part. Drop a strip of zinc into blue copper sulfate solution. A reaction starts at once: electrons move, energy is released, new substances form.", 3.4),
    ("But nothing lights up. The beaker just gets warm.", 3.0),
    ("Now run the same reaction in separate containers. Give the electrons a wire and the ions a bridge. Suddenly, the bulb glows.", 4.0),
    ("Same chemistry. Same electrons. So how can a chemical reaction power a circuit?", 3.4),
    ("Today we build a battery from the atoms up. Welcome to Data Alchemist. Electrochemistry, part one.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Chemistry is about electrons
# ---------------------------------------------------------------------------

_scene("02", "Chemistry is about electrons", [
    ("To see how chemistry makes electricity, follow the electrons. An atom is a positive nucleus surrounded by negative electrons.", 2.6),
    ("In many reactions, electrons simply move from one atom to another. These are oxidation reduction reactions: redox, for short.", 2.4),
    ("Watch a zinc atom. It gives up two electrons. Predict: what charge is left behind?", 4.0),
    ("Plus two. The zinc atom becomes a zinc ion, and it shrinks. Z n gives Z n two plus, plus two electrons. Losing electrons is called oxidation.", 3.2),
    ("Now a copper ion, with a charge of plus two. It catches those two electrons and becomes a neutral copper atom. C u two plus, plus two electrons, gives C u. Gaining electrons is called reduction.", 3.2),
    ("Notice: zinc gives exactly the two electrons copper needs. Electrons are never created or destroyed, only handed over. Oxidation and reduction always happen together.", 3.0),
    ("Zinc is the reducing agent: it supplies the electrons. Copper ions are the oxidizing agent: they accept them. A handy memory: oil rig. Oxidation is loss, reduction is gain.", 3.2),
    ("Zinc gives up electrons so readily that we coat steel roofs and buckets with it. The zinc oxidizes first, and the steel underneath stays safe.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — A reaction with wasted potential
# ---------------------------------------------------------------------------

_scene("03", "Zinc meets copper ions", [
    ("Now let's run this reaction for real. A strip of zinc goes into blue copper sulfate solution. The blue comes from copper ions, each wrapped in water molecules.", 3.0),
    ("Watch the zinc. A reddish brown coat of copper creeps over it, and the blue slowly fades.", 4.4),
    ("Zoom in to the atoms. A zinc atom leaves the metal and drifts off as a zinc ion, surrounded by water.", 3.8),
    ("Right beside it, a copper ion lands on the surface, picks up the two electrons, and becomes solid copper.", 3.8),
    ("Add the two half reactions. The electrons cancel, and we get the overall reaction: zinc plus copper ion gives zinc ion plus copper.", 3.4),
    ("Once the zinc touches the solution, it runs by itself. In thermodynamic language, it's spontaneous: its Gibbs energy goes down.", 2.8),
])

_scene("04", "Where does the energy go?", [
    ("So where does the energy go? Under standard conditions, each reaction mole has at most about two hundred and twelve kilojoules available for useful work.", 3.0),
    ("But in the beaker, electrons hop straight across at the zinc surface, over the width of an atom or two. They never pass through anything we could use.", 3.0),
    ("The solution warms. The beaker delivers no electrical work to a circuit.", 3.6),
    ("Spontaneous tells us which way a reaction runs. It doesn't tell us how fast, or whether we capture any useful work.", 2.8),
    ("So here's the big idea. What if we pull the two halves apart: oxidation in one place, reduction in another?", 3.8),
    ("Then the electrons could reach the copper ions only by travelling through a wire. Same reaction, a completely different way to harvest its energy.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Forcing electrons to take a detour
# ---------------------------------------------------------------------------

_scene("05", "Building the Daniell cell", [
    ("Let's build it, one piece at a time. First container: a zinc strip in a solution of zinc ions.", 2.8),
    ("Second container: a copper strip in a solution of copper ions. Each of these is called a half cell.", 2.8),
    ("The metal strip is the electrode, a surface where electrons can enter or leave the reaction. The solution around it is the electrolyte, full of mobile ions.", 2.8),
    ("Now connect the two electrodes with a wire, and put a small bulb in the path. Finally, join the two solutions with a U shaped tube of salt solution: a salt bridge.", 3.2),
    ("Predict. When we close the switch, which way will electrons flow through the wire?", 4.0),
    ("From zinc to copper. Zinc keeps losing electrons, copper ions keep gaining them, and the bulb lights up.", 3.8),
    ("This is the Daniell cell, built by John Frederic Daniell in eighteen thirty-six. It powered the early telegraph. It's a galvanic cell, also called a voltaic cell: it turns a spontaneous reaction into electricity.", 3.0),
])

_scene("06", "Same reaction, new path", [
    ("Put the two side by side. In the beaker and in the cell, the reaction is identical: zinc plus copper ion gives zinc ion plus copper.", 2.8),
    ("Only the path of the electrons has changed. In the beaker, a short hop. In the cell, a long detour through the wire.", 3.6),
    ("Follow the energy. The beaker warms the solution. In the cell, charge moves through a device and can do electrical work: lighting a bulb, running a motor, or charging a phone.", 3.6),
    ("Separate oxidation from reduction, give the electrons a route, and a spontaneous reaction becomes a source of electrical work. That's the principle behind every galvanic cell.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Where atoms become electricity
# ---------------------------------------------------------------------------

_scene("07", "Where atoms become electricity", [
    ("Zoom into the zinc electrode. A zinc atom leaves the metal crystal and enters the solution as a zinc ion. Its two electrons stay behind in the metal, free to flow into the wire.", 3.2),
    ("The electrode where oxidation happens is called the anode. In our cell, zinc is the anode.", 2.6),
    ("Follow the electrons through the wire to the copper. A copper ion arrives at the surface, takes two electrons, and joins the copper crystal as a neutral atom.", 3.4),
    ("The electrode where reduction happens is called the cathode. Here, copper is the cathode.", 2.6),
    ("Now count as the cell runs. Two electrons through the wire for every zinc atom that leaves, and for every copper atom that lands.", 3.8),
    ("Put each electrode on a scale. Predict: if the zinc loses a tenth of a mole of atoms, does the copper gain the same mass?", 4.0),
    ("Not quite. The zinc loses about six point five grams, and the copper gains about six point four. The same number of atoms, but a copper atom is slightly lighter than a zinc atom.", 3.6),
    ("So the current isn't a side effect. It is the reaction. A faster reaction means a bigger current, and when the zinc or the copper ions run out, the battery is flat.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 6 — The mysterious salt bridge
# ---------------------------------------------------------------------------

_scene("08", "Pull out the salt bridge", [
    ("But there's a hidden problem. Let's pull out the salt bridge and watch.", 2.6),
    ("For a moment, current flows. Zinc ions pour into the left solution, adding positive charge. On the right, copper ions leave, so the sulfate ions left behind make that side negative.", 3.4),
    ("Predict. What does that growing imbalance do to the flow of electrons?", 4.0),
    ("It pushes back. Even a tiny imbalance builds a voltage that opposes the cell. The current falls to zero, and the bulb goes dark.", 3.6),
    ("Yet there's still plenty of zinc, and plenty of copper ions. The reaction hasn't run out. It's stuck.", 3.0),
])

_scene("09", "Ions cross the bridge", [
    ("Now put the bridge back. Inside it is a salt such as potassium nitrate, which splits into potassium ions and nitrate ions. K N O three gives K plus, plus N O three minus.", 3.0),
    ("Watch the ions. Negative nitrate ions drift toward the zinc side, balancing the new zinc ions.", 3.8),
    ("Positive potassium ions drift toward the copper side, balancing the negative charge left as copper ions leave.", 3.8),
    ("Two ions cancel each change. Both solutions stay almost exactly neutral, so current keeps flowing.", 3.0),
    ("Notice what the bridge does not do. Not a single electron crosses it. The bridge carries ions, and it limits mixing between the two solutions.", 3.0),
    ("So a battery needs two paths: one for electrons, through the wire, and one for ions, through the inside. In your phone's battery, a thin porous separator soaked in electrolyte does the bridge's job. Cut either path, and the current stops.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Two different kinds of current
# ---------------------------------------------------------------------------

_scene("10", "Two kinds of current", [
    ("So electric charge travels through a cell in two different ways. In a metal, some electrons are free to roam. They zigzag at random, but an electric field gives them a slow, steady drift. That's electronic conduction.", 3.6),
    ("In a solution, there are no free electrons. The ions move instead: positive ions one way, negative ions the other, and both carry current. That's ionic conduction. Your own nerves signal this way, with sodium and potassium ions.", 3.6),
    ("At each electrode surface, a chemical reaction hands the current from one kind to the other. Oxidation at the anode feeds electrons into the metal. Reduction at the cathode takes them out again. One continuous circuit.", 3.0),
    ("One more trap. Predict: which way does conventional current flow in the wire?", 4.0),
    ("Opposite to the electrons. Conventional current is defined as the direction positive charge would move. So in the wire it flows from copper to zinc, even though the electrons go from zinc to copper.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Why do electrons start moving?
# ---------------------------------------------------------------------------

_scene("11", "Why do electrons move?", [
    ("We know where the electrons go. But why do they leave the zinc at all?", 2.4),
    ("Swap the bulb for a voltmeter. Almost no current flows. Under standard conditions, it already reads one point one zero volts.", 3.8),
    ("Each electrode, in its own solution, settles at its own electrical potential. Copper's is higher, zinc's is lower. Picture them as two levels.", 3.0),
    ("On the standard scale, copper sits at plus zero point three four volts, and zinc at minus zero point seven six. The gap is the cell potential. E cell equals E cathode minus E anode: one point one zero volts.", 3.4),
    ("A volt is energy per charge: one joule for every coulomb. Ideally, each coulomb through this cell can deliver one point one zero joules.", 3.0),
    ("Stack cells, and their voltages add. In eighteen hundred, Alessandro Volta piled up zinc and copper discs to make the first battery. Three Daniell cells in a row give three point three zero volts.", 3.6),
])

_scene("12", "Voltage meets Gibbs energy", [
    ("How much electrical work can the cell deliver? The voltage sets the maximum work per charge. Now count how much charge is moving through the wire.", 3.0),
    ("Let one glowing packet stand for a mole of electrons. It carries a fixed charge: the Faraday constant, about ninety-six thousand four hundred and eighty-five coulombs.", 3.0),
    ("One packet, at one point one zero volts, can deliver up to about one hundred and six kilojoules. Our reaction moves two moles of electrons per mole of reaction. Two times one hundred and six: about two hundred and twelve kilojoules.", 3.8),
    ("That's the rule. Delta G equals minus n F E. The minus sign tells us the chemistry loses Gibbs energy as the cell does electrical work. A positive cell voltage means a negative delta G.", 3.2),
    ("And there's our answer. Separate the two halves, give the electrons a wire and the ions a bridge. Now the reaction can send charge through a device. The device uses that electrical energy to do a job. Our light came from chemistry, the same reaction that warmed the beaker.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 9 — What if we run chemistry backward?
# ---------------------------------------------------------------------------

_scene("13", "Run it backward", [
    ("Until now, chemistry has made electricity. Can electricity drive chemistry instead?", 2.6),
    ("Swap the bulb for a power supply, connected to push against the cell. Predict: what's the smallest voltage that can win?", 4.0),
    ("In this ideal cell, the supply must exceed one point one zero volts. Real cells need extra voltage to drive a useful current backward.", 3.4),
    ("Now zinc ions gain electrons and plate out as zinc metal, while copper atoms give up electrons and dissolve as copper ions. Each half reaction runs backward.", 3.8),
    ("We're pushing the reaction uphill, against its Gibbs energy. That's an electrolytic cell: electrical energy forces a non spontaneous reaction to happen.", 3.0),
    ("A galvanic cell turns chemical energy into electrical work. An electrolytic cell uses electrical work to drive chemical change. In real solutions, other reactions can compete, but the idea is the same.", 3.0),
])

_scene("14", "Electrolysis at work", [
    ("This one idea runs whole industries. Electroplating: a steel key in copper ion solution is made the cathode, and a thin, shining coat of copper grows on it.", 3.4),
    ("Refining: impure copper is made the anode. It dissolves, pure copper builds up on the cathode, and the impurities drop out as a sludge.", 3.4),
    ("Splitting water: hydrogen bubbles up at the cathode, oxygen at the anode. Predict which tube fills faster.", 4.0),
    ("The hydrogen tube, twice as fast: two molecules of hydrogen for every one of oxygen.", 3.0),
    ("And charging your phone: the charger forces the battery's reactions backward, restoring its chemical energy. Electrochemistry runs both ways: chemistry into electricity, and electricity into chemistry.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 10 — The biggest electrochemistry confusion
# ---------------------------------------------------------------------------

_scene("15", "Is the anode positive or negative?", [
    ("Now the most confusing question in electrochemistry. Is the anode positive or negative? Make your guess.", 3.8),
    ("In a galvanic cell, the anode is negative. Its oxidation pours electrons into the wire. The cathode is positive.", 3.0),
    ("In an electrolytic cell, the anode is wired to the positive terminal of the supply, which pulls electrons out of it. The cathode is wired to the negative terminal, which pushes electrons in.", 3.2),
    ("So the signs flip. But two definitions never change. The anode is always where oxidation happens. The cathode is always where reduction happens.", 3.6),
    ("Your phone proves it. While you use it, one electrode is the anode. While it charges, that same electrode becomes the cathode. Its name follows the reaction, not the material.", 3.2),
    ("So don't start from the sign. First ask which reaction happens at the electrode, then which kind of cell it is. A memory hook: an ox, red cat. Anode oxidation, reduction cathode.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 11 — An entire battery in one line
# ---------------------------------------------------------------------------

_scene("16", "A battery in one line", [
    ("Drawing two beakers, a wire and a bridge every time is slow. Chemists write the whole cell in one line.", 2.6),
    ("Start at the anode, on the left: zinc metal, then a single line, then zinc ions in solution. A single line marks a boundary between phases.", 3.4),
    ("The double line stands for the salt bridge that joins the two half cells.", 3.0),
    ("Then copper ions, a single line, and copper metal: the cathode, on the right. Read it left to right, and you're following the electrons.", 3.4),
    ("Your turn. Magnesium, magnesium ion, double line, silver ion, silver. Which metal is the anode, and which way do electrons flow? Pause, and try it.", 6.4),
    ("Magnesium is on the left, so it's the anode. It's oxidized, and electrons flow from magnesium to silver. With silver at plus zero point eight zero volts and magnesium at minus two point three seven, the cell gives three point one seven volts.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 12 — Putting everything together
# ---------------------------------------------------------------------------

_scene("17", "Putting it all together", [
    ("Let's put the whole story together.", 1.2),
    ("Electrons change hands: that's redox. Oxidation loses them, reduction gains them.", 2.6),
    ("Separate the halves, and the electrons must take the wire: a galvanic cell. The salt bridge lets ions close the loop.", 2.8),
    ("The voltage measures the push, one point one zero volts here, and delta G equals minus n F E ties it to the chemistry. Push harder from outside, and the reaction runs backward: electrolysis.", 3.0),
    ("Now look again at our opening. The same reaction warms a beaker, or lights a bulb. The difference is the path.", 3.8),
    ("But one mystery remains. Why does zinc sit lower than copper at all? Where do those one point one zero volts come from? And why does the reading change when we change how concentrated the solutions are?", 3.6),
    ("That's the electrode interface, electrode potentials and the Nernst equation: part two, where does voltage come from? Thanks for watching Data Alchemist. Subscribe, and keep following the electrons.", 3.8),
])
