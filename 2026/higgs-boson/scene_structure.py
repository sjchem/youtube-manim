"""Public render scenes and the 38 authored sequences.

Render and record by the 22 public keys. Private sequence IDs keep their own beat
choreography and the spoken-number checks. Summaries describe what each sequence
shows; they feed ``animation_plan.md`` through ``python -m utils.narration_export``.
A public scene never crosses a chapter boundary.
"""

_SEQ = "manim_scenes.segments.scene_"

SEGMENTS = {
    "01": (_SEQ + "01_empty_space", "Scene01EmptySpace", "Is empty space empty?"),
    "02": (_SEQ + "02_july_fourth", "Scene02JulyFourth", "July fourth, twenty twelve"),
    "03": (_SEQ + "03_fifty_years", "Scene03FiftyYears", "Forty-eight years of waiting"),
    "04": (_SEQ + "04_mass_not_weight", "Scene04MassNotWeight", "Mass is not weight"),
    "05": (_SEQ + "05_frozen_energy", "Scene05FrozenEnergy", "Mass and rest energy"),
    "06": (_SEQ + "06_four_forces", "Scene06FourForces", "Four forces and their messengers"),
    "07": (_SEQ + "07_heavy_messengers", "Scene07HeavyMessengers", "The heavy messengers"),
    "08": (_SEQ + "08_what_is_a_field", "Scene08WhatIsAField", "What is a field?"),
    "09": (_SEQ + "09_particles_are_ripples", "Scene09ParticlesAreRipples", "Particles are ripples"),
    "10": (_SEQ + "10_never_zero", "Scene10NeverZero", "The field that never switches off"),
    "11": (_SEQ + "11_party", "Scene11Party", "A celebrity at a party"),
    "12": (_SEQ + "12_not_friction", "Scene12NotFriction", "Not friction: coupling"),
    "13": (_SEQ + "13_mass_ladder", "Scene13MassLadder", "A ladder of masses"),
    "14": (_SEQ + "14_balanced_pencil", "Scene14BalancedPencil", "The balanced pencil"),
    "15": (_SEQ + "15_magnet", "Scene15Magnet", "Symmetric laws, lopsided worlds"),
    "16": (_SEQ + "16_energy_landscape", "Scene16EnergyLandscape", "An energy landscape"),
    "17": (_SEQ + "17_hump", "Scene17Hump", "A hump in the middle"),
    "18": (_SEQ + "18_mexican_hat", "Scene18MexicanHat", "The Mexican hat"),
    "19": (_SEQ + "19_universe_cools", "Scene19UniverseCools", "The universe cools"),
    "20": (_SEQ + "20_masses_switch_on", "Scene20MassesSwitchOn", "Masses switch on"),
    "21": (_SEQ + "21_ocean_and_ripple", "Scene21OceanAndRipple", "The ocean and the ripple"),
    "22": (_SEQ + "22_strange_particle", "Scene22StrangeParticle", "A strange particle"),
    "23": (_SEQ + "23_racing_protons", "Scene23RacingProtons", "Racing protons"),
    "24": (_SEQ + "24_energy_to_matter", "Scene24EnergyToMatter", "Turning energy into matter"),
    "25": (_SEQ + "25_detectors", "Scene25Detectors", "Catching the debris"),
    "26": (_SEQ + "26_the_bump", "Scene26TheBump", "The bump at 125"),
    "27": (_SEQ + "27_five_sigma", "Scene27FiveSigma", "Five sigma"),
    "28": (_SEQ + "28_seventy_kilograms", "Scene28SeventyKilograms", "Seventy kilograms"),
    "29": (_SEQ + "29_missing_percent", "Scene29MissingPercent", "The missing ninety-nine percent"),
    "30": (_SEQ + "30_real_origin", "Scene30RealOrigin", "Where your mass really comes from"),
    "31": (_SEQ + "31_switch_it_off", "Scene31SwitchItOff", "Switch the field off"),
    "32": (_SEQ + "32_why_it_matters", "Scene32WhyItMatters", "Why the Higgs matters"),
    "33": (_SEQ + "33_blank_spaces", "Scene33BlankSpaces", "A finished map with blank spaces"),
    "34": (_SEQ + "34_too_light", "Scene34TooLight", "Too light, and talking to itself"),
    "35": (_SEQ + "35_vacuum_stability", "Scene35VacuumStability", "Is our vacuum stable?"),
    "36": (_SEQ + "36_higgs_factories", "Scene36HiggsFactories", "Higgs factories"),
    "37": (_SEQ + "37_structure_of_nothing", "Scene37StructureOfNothing", "The structure of nothing"),
    "38": (_SEQ + "38_subscribe", "Scene38Subscribe", "Stay curious"),
}

_PUB = "manim_scenes.scene_"

GROUPS = {
    "01": {"title": "The mystery of the God particle", "segments": ("01",),
           "module": _PUB + "01_mystery", "class_name": "Scene01Mystery"},
    "02": {"title": "The day physics changed forever", "segments": ("02", "03"),
           "module": _PUB + "02_discovery_day", "class_name": "Scene02DiscoveryDay"},
    "03": {"title": "What actually is mass?", "segments": ("04", "05"),
           "module": _PUB + "03_what_is_mass", "class_name": "Scene03WhatIsMass"},
    "04": {"title": "The problem that puzzled physicists", "segments": ("06", "07"),
           "module": _PUB + "04_the_problem", "class_name": "Scene04TheProblem"},
    "05": {"title": "Fields and their ripples", "segments": ("08", "09"),
           "module": _PUB + "05_fields_and_ripples", "class_name": "Scene05FieldsAndRipples"},
    "06": {"title": "The field that never switches off", "segments": ("10",),
           "module": _PUB + "06_never_zero", "class_name": "Scene06NeverZero"},
    "07": {"title": "How particles acquire mass", "segments": ("11", "12"),
           "module": _PUB + "07_acquiring_mass", "class_name": "Scene07AcquiringMass"},
    "08": {"title": "A ladder of masses", "segments": ("13",),
           "module": _PUB + "08_mass_ladder", "class_name": "Scene08MassLadder"},
    "09": {"title": "Spontaneous symmetry breaking", "segments": ("14", "15"),
           "module": _PUB + "09_symmetry_breaking", "class_name": "Scene09SymmetryBreaking"},
    "10": {"title": "The energy landscape", "segments": ("16", "17"),
           "module": _PUB + "10_energy_landscape", "class_name": "Scene10EnergyLandscape"},
    "11": {"title": "The Mexican hat", "segments": ("18",),
           "module": _PUB + "11_mexican_hat", "class_name": "Scene11MexicanHat"},
    "12": {"title": "When the universe acquired masses", "segments": ("19", "20"),
           "module": _PUB + "12_early_universe", "class_name": "Scene12EarlyUniverse"},
    "13": {"title": "What is the Higgs boson really?", "segments": ("21", "22"),
           "module": _PUB + "13_the_boson", "class_name": "Scene13TheBoson"},
    "14": {"title": "Racing protons, making matter", "segments": ("23", "24"),
           "module": _PUB + "14_collider", "class_name": "Scene14Collider"},
    "15": {"title": "Catching the debris", "segments": ("25", "26"),
           "module": _PUB + "15_detection", "class_name": "Scene15Detection"},
    "16": {"title": "Five sigma", "segments": ("27",),
           "module": _PUB + "16_five_sigma", "class_name": "Scene16FiveSigma"},
    "17": {"title": "The greatest misconception", "segments": ("28", "29"),
           "module": _PUB + "17_misconception", "class_name": "Scene17Misconception"},
    "18": {"title": "Where your mass really comes from", "segments": ("30",),
           "module": _PUB + "18_real_origin", "class_name": "Scene18RealOrigin"},
    "19": {"title": "A universe without the Higgs", "segments": ("31", "32"),
           "module": _PUB + "19_without_higgs", "class_name": "Scene19WithoutHiggs"},
    "20": {"title": "The mysteries the Higgs left behind", "segments": ("33", "34"),
           "module": _PUB + "20_mysteries", "class_name": "Scene20Mysteries"},
    "21": {"title": "Vacuum stability and Higgs factories", "segments": ("35", "36"),
           "module": _PUB + "21_vacuum_and_future", "class_name": "Scene21VacuumAndFuture"},
    "22": {"title": "The structure of nothing", "segments": ("37", "38"),
           "module": _PUB + "22_conclusion", "class_name": "Scene22Conclusion"},
}

SCENE_MAP = {f"scene_{key}": (value["module"], value["class_name"],
                              "; ".join(SEGMENTS[s][2] for s in value["segments"]))
             for key, value in GROUPS.items()}
