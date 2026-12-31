"""All 39 authored sequences occur once, in order, in 24 public render scenes."""

GROUPS = {'01': {'title': 'Reality and quantum fields', 'segments': ['01', '02']},
 '02': {'title': 'From maps to physical fields', 'segments': ['03', '04']},
 '03': {'title': 'Light without a material medium', 'segments': ['05', '06']},
 '04': {'title': 'Quantum energy and changing particle number', 'segments': ['07', '08']},
 '05': {'title': 'Dirac and antimatter', 'segments': ['09']},
 '06': {'title': 'From oscillators to field modes', 'segments': ['10', '11']},
 '07': {'title': 'Counting and creating field quanta', 'segments': ['12', '13']},
 '08': {'title': 'One field, identical particles', 'segments': ['14', '15']},
 '09': {'title': 'Quantum statistics and local detections', 'segments': ['16', '17']},
 '10': {'title': 'The Standard Model and its symmetries', 'segments': ['18', '19']},
 '11': {'title': 'The Higgs field and its discovery', 'segments': ['20', '21']},
 '12': {'title': 'Understanding the quantum vacuum', 'segments': ['22', '23']},
 '13': {'title': 'The vacuum changes measurable physics', 'segments': ['24', '25']},
 '14': {'title': 'Sampling vacuum fluctuations', 'segments': ['26']},
 '15': {'title': 'Entanglement across space', 'segments': ['27']},
 '16': {'title': 'Correlation without faster-than-light signals', 'segments': ['28']},
 '17': {'title': 'The Unruh effect', 'segments': ['29']},
 '18': {'title': 'Horizons and Hawking radiation', 'segments': ['30']},
 '19': {'title': 'How quantum fields interact', 'segments': ['31']},
 '20': {'title': 'Matter into light, light into matter', 'segments': ['32']},
 '21': {'title': 'Renormalization and precision tests', 'segments': ['33', '34']},
 '22': {'title': 'The proton: mass from interacting fields', 'segments': ['35', '36']},
 '23': {'title': 'Beyond our present theories', 'segments': ['37']},
 '24': {'title': 'What it means to exist', 'segments': ['38', '39']}}

SEGMENTS = {'01': ('manim_scenes.segments.scene_01_look_at_your_hand',
        'Scene01LookAtYourHand',
        'Zoom ladder: a hand → Voronoi cells → 3D DNA helix → 3D atom → nucleus → proton with quarks '
        'and gluons'),
 '02': ('manim_scenes.segments.scene_02_ripples_not_marbles',
        'Scene02RipplesNotMarbles',
        'A solid electron ball dissolves into a ripple on a 3D field sheet; five stacked field sheets; '
        'three questions; title card'),
 '03': ('manim_scenes.segments.scene_03_a_number_at_every_point',
        'Scene03ANumberAtEveryPoint',
        '3D temperature landscape over a room (18/22/26 °C), T = T(x,y,z,t); live wind vector field '
        'v(x,y,z,t)'),
 '04': ('manim_scenes.segments.scene_04_faradays_lines_of_force',
        'Scene04FaradaysLinesOfForce',
        'Bar magnet: computed iron filings align; Faraday 1830s; field lines; test charge feels E = F/q '
        'locally'),
 '05': ('manim_scenes.segments.scene_05_light_is_a_wave_of_fields',
        'Scene05LightIsAWaveOfFields',
        'Maxwell; vacuum wave equation; c = 1/√(μ0ε0) computed to 3×10⁸ m/s; 3D E (gold) and B (teal) '
        'wave'),
 '06': ('manim_scenes.segments.scene_06_no_ether_required',
        'Scene06NoEtherRequired',
        'Michelson–Morley 1887 interferometer: no fringe shift; Einstein 1905; Sun→Earth 150 million '
        'km; u = ε0E²/2 + B²/2μ0'),
 '07': ('manim_scenes.segments.scene_07_energy_comes_in_lumps',
        'Scene07EnergyComesInLumps',
        'Planck 1900, E = hf; photoelectric effect on potassium: blue ejects, bright red does not; '
        'Schrödinger 1926 equation'),
 '08': ('manim_scenes.segments.scene_08_energy_becomes_matter',
        'Scene08EnergyBecomesMatter',
        'E² = p²c² + m²c⁴ as a right triangle; E = mc²; 3D γγ → e⁻e⁺ and e⁻e⁺ → γγ; a fixed particle '
        'count fails'),
 '09': ('manim_scenes.segments.scene_09_dirac_and_antimatter',
        'Scene09DiracAndAntimatter',
        "Dirac 1928 equation; ± energy branches; Anderson 1932 cloud chamber track curving the 'wrong' "
        'way; quantize the fields'),
 '10': ('manim_scenes.segments.scene_10_a_mass_on_a_spring',
        'Scene10AMassOnASpring',
        '3D mass on a spring; E = p²/2m + ½mω²x²; continuous energy slider → quantum ladder E_n = '
        'ħω(n+½); zero-point ψ0'),
 '11': ('manim_scenes.segments.scene_11_a_field_is_many_oscillators',
        'Scene11AFieldIsManyOscillators',
        '3D chain of coupled masses (computed normal modes); continuum limit φ(x,t); guitar-string '
        'modes; each mode an oscillator'),
 '12': ('manim_scenes.segments.scene_12_counting_photons',
        'Scene12CountingPhotons',
        '3D cavity with standing modes; Ĥ = Σ ħω_k(N̂+½); occupation ladders fill photon by photon'),
 '13': ('manim_scenes.segments.scene_13_creation_and_annihilation',
        'Scene13CreationAndAnnihilation',
        'a† climbs and a descends a ladder with √(n+1), √n; N̂ = a†a; |0⟩ → |1⟩ → |2⟩; φ(x) number vs '
        'φ̂(x) operator, smearing'),
 '14': ('manim_scenes.segments.scene_14_one_field_countless_particles',
        'Scene14OneFieldCountlessParticles',
        'Four 3D field sheets — electron, photon, gluon, Higgs — each carrying its own travelling '
        'quanta'),
 '15': ('manim_scenes.segments.scene_15_why_every_electron_is_identical',
        'Scene15WhyEveryElectronIsIdentical',
        'Electron from a hand and from a galaxy: identical mass, charge, spin cards; both ripples of '
        'one sheet; a label swap'),
 '16': ('manim_scenes.segments.scene_16_fermions_and_bosons',
        'Scene16FermionsAndBosons',
        'Fermion vs boson columns; [a,a†] = 1, {b,b†} = 1; (b†)² = 0 refuses a second fermion; photons '
        'pile into a laser mode'),
 '17': ('manim_scenes.segments.scene_17_why_particles_look_like_dots',
        'Scene17WhyParticlesLookLikeDots',
        'Double slit: a spreading wave, then seeded single dots building the computed interference '
        'pattern'),
 '18': ('manim_scenes.segments.scene_18_the_standard_model',
        'Scene18TheStandardModel',
        'Three interactions (gravity struck); 12 matter tiles in 3 generations; 3D proton uud and '
        'neutron udd with gluon tubes'),
 '19': ('manim_scenes.segments.scene_19_symmetry_writes_the_rules',
        'Scene19SymmetryWritesTheRules',
        'Gauge bosons (photon, 8 gluons, W±, Z⁰); SU(3)×SU(2)×U(1); Noether 1918: three symmetries → '
        'three conservation laws'),
 '20': ('manim_scenes.segments.scene_20_the_higgs_field',
        'Scene20TheHiggsField',
        '3D wine-bottle potential with a ball settling in the trough; v ≈ 246 GeV; computed Yukawa '
        'couplings; W, Z massive, photon not'),
 '21': ('manim_scenes.segments.scene_21_july_4_2012',
        'Scene21July42012',
        'ATLAS and CMS; an illustrative diphoton spectrum with a bump at 125 GeV; the Higgs value fills '
        'empty space'),
 '22': ('manim_scenes.segments.scene_22_the_quantum_vacuum',
        'Scene22TheQuantumVacuum',
        '3D sealed chamber emptied and cooled; the field sheet remains; Ĥ|0⟩ = E_vac|0⟩; zero-point sum '
        'climbs without bound'),
 '23': ('manim_scenes.segments.scene_23_fluctuations_carefully',
        'Scene23FluctuationsCarefully',
        'ΔxΔp ≥ ħ/2; ⟨φ⟩ = 0 but variance > 0: computed vacuum histogram; sampled vacuum configurations '
        'of a lattice field'),
 '24': ('manim_scenes.segments.scene_24_the_lamb_shift',
        'Scene24TheLambShift',
        'Lamb & Retherford 1947: hydrogen 2S½ and 2P½ split by 1058 MHz → 4.37×10⁻⁶ eV; QED radiative '
        'corrections'),
 '25': ('manim_scenes.segments.scene_25_the_casimir_effect',
        'Scene25TheCasimirEffect',
        '3D plates: few modes inside, all outside; F/A = −π²ħc/240a⁴; halve the gap → ×16 (computed); '
        'Lamoreaux 1997'),
 '26': ('manim_scenes.segments.scene_26_sampling_the_vacuum',
        'Scene26SamplingTheVacuum',
        'Konstanz 2015 electro-optic sampling: probe pulse, crystal, broadened histogram; virtual '
        'particles as a cartoon'),
 '27': ('manim_scenes.segments.scene_27_entanglement',
        'Scene27Entanglement',
        'Singlet spins always opposite; vacuum correlation G(x,y) computed on a lattice field, decaying '
        'with distance'),
 '28': ('manim_scenes.segments.scene_28_correlation_is_not_a_signal',
        'Scene28CorrelationIsNotASignal',
        '3D light cones; spacelike events; microcausality [φ(x),φ(y)] = 0; 2022 experiment 195 fs / 470 '
        'fs; Reeh–Schlieder 1961'),
 '29': ('manim_scenes.segments.scene_29_the_unruh_effect',
        'Scene29TheUnruhEffect',
        'Spacetime diagram: inertial vs hyperbolic worldline; detector clicks; T_U = ħa/2πck_B; '
        'computed temperature table'),
 '30': ('manim_scenes.segments.scene_30_horizons_and_hawking',
        'Scene30HorizonsAndHawking',
        'Mode splitting; b̂ = αâ + βâ†; Rindler horizon; 3D black hole emitting; T_H = ħc³/8πGMk_B; not '
        'yet measured'),
 '31': ('manim_scenes.segments.scene_31_quantum_electrodynamics',
        'Scene31QuantumElectrodynamics',
        'Non-interacting sheets slide past; QED Lagrangian, three coloured terms; the vertex; four '
        'processes as Feynman diagrams'),
 '32': ('manim_scenes.segments.scene_32_matter_into_light',
        'Scene32MatterIntoLight',
        '3D annihilation into back-to-back 511 keV photons; PET detector ring; γγ → e⁻e⁺ threshold '
        '1.022 MeV; real vs virtual'),
 '33': ('manim_scenes.segments.scene_33_renormalization',
        'Scene33Renormalization',
        'Loop integral climbing to ∞; Feynman, Schwinger, Tomonaga, Dyson; m0 = mR + δm; Nobel 1965; '
        "Wilson's water: zoom to molecules"),
 '34': ('manim_scenes.segments.scene_34_the_most_precise_prediction',
        'Scene34TheMostPrecisePrediction',
        'α 1/137 → 1/128; computed one-loop α_s running; g = 2, a_e = α/2π; spinning electron; g/2 to '
        '0.13 ppt'),
 '35': ('manim_scenes.segments.scene_35_where_your_mass_comes_from',
        'Scene35WhereYourMassComesFrom',
        'Proton 938 MeV vs quark masses 9.1 MeV (≈1%); 3D proton with a seething gluon sea; QCD gluons '
        'self-interact'),
 '36': ('manim_scenes.segments.scene_36_computing_the_proton',
        'Scene36ComputingTheProton',
        '3D lattice: sites and links, spacing shrinking to the continuum; 2008 hadron masses; 2016 '
        'trapped-ion Schwinger model'),
 '37': ('manim_scenes.segments.scene_37_open_questions',
        'Scene37OpenQuestions',
        'False vacuum tunnelling; 10⁻⁹ J/m³ vs Planck estimate on a log axis; Planck length; Yang–Mills '
        'mass gap; research directions'),
 '38': ('manim_scenes.segments.scene_38_what_it_means_to_exist',
        'Scene38WhatItMeansToExist',
        'Zoom ladder replayed in reverse; stacked field sheets in 3D; the closing line'),
 '39': ('manim_scenes.segments.scene_39_subscribe', 'Scene39Subscribe', 'Subscribe card')}

SCENE_MAP = {'scene_01': ('manim_scenes.scene_01_reality_and_fields',
              'Scene01RealityAndFields',
              'Zoom ladder: a hand → Voronoi cells → 3D DNA helix → 3D atom → nucleus → proton with '
              'quarks and gluons; A solid electron ball dissolves into a ripple on a 3D field sheet; '
              'five stacked field sheets; three questions; title card'),
 'scene_02': ('manim_scenes.scene_02_maps_to_fields',
              'Scene02MapsToFields',
              '3D temperature landscape over a room (18/22/26 °C), T = T(x,y,z,t); live wind vector '
              'field v(x,y,z,t); Bar magnet: computed iron filings align; Faraday 1830s; field lines; '
              'test charge feels E = F/q locally'),
 'scene_03': ('manim_scenes.scene_03_light_without_ether',
              'Scene03LightWithoutEther',
              'Maxwell; vacuum wave equation; c = 1/√(μ0ε0) computed to 3×10⁸ m/s; 3D E (gold) and B '
              '(teal) wave; Michelson–Morley 1887 interferometer: no fringe shift; Einstein 1905; '
              'Sun→Earth 150 million km; u = ε0E²/2 + B²/2μ0'),
 'scene_04': ('manim_scenes.scene_04_energy_and_particles',
              'Scene04EnergyAndParticles',
              'Planck 1900, E = hf; photoelectric effect on potassium: blue ejects, bright red does '
              'not; Schrödinger 1926 equation; E² = p²c² + m²c⁴ as a right triangle; E = mc²; 3D γγ → '
              'e⁻e⁺ and e⁻e⁺ → γγ; a fixed particle count fails'),
 'scene_05': ('manim_scenes.scene_05_dirac_and_antimatter',
              'Scene05DiracAndAntimatter',
              'Dirac 1928 equation; ± energy branches; Anderson 1932 cloud chamber track curving the '
              "'wrong' way; quantize the fields"),
 'scene_06': ('manim_scenes.scene_06_oscillators_to_modes',
              'Scene06OscillatorsToModes',
              '3D mass on a spring; E = p²/2m + ½mω²x²; continuous energy slider → quantum ladder E_n = '
              'ħω(n+½); zero-point ψ0; 3D chain of coupled masses (computed normal modes); continuum '
              'limit φ(x,t); guitar-string modes; each mode an oscillator'),
 'scene_07': ('manim_scenes.scene_07_counting_quanta',
              'Scene07CountingQuanta',
              '3D cavity with standing modes; Ĥ = Σ ħω_k(N̂+½); occupation ladders fill photon by '
              'photon; a† climbs and a descends a ladder with √(n+1), √n; N̂ = a†a; |0⟩ → |1⟩ → |2⟩; '
              'φ(x) number vs φ̂(x) operator, smearing'),
 'scene_08': ('manim_scenes.scene_08_one_field_identical_particles',
              'Scene08OneFieldIdenticalParticles',
              'Four 3D field sheets — electron, photon, gluon, Higgs — each carrying its own travelling '
              'quanta; Electron from a hand and from a galaxy: identical mass, charge, spin cards; both '
              'ripples of one sheet; a label swap'),
 'scene_09': ('manim_scenes.scene_09_statistics_and_detections',
              'Scene09StatisticsAndDetections',
              'Fermion vs boson columns; [a,a†] = 1, {b,b†} = 1; (b†)² = 0 refuses a second fermion; '
              'photons pile into a laser mode; Double slit: a spreading wave, then seeded single dots '
              'building the computed interference pattern'),
 'scene_10': ('manim_scenes.scene_10_standard_model_and_symmetry',
              'Scene10StandardModelAndSymmetry',
              'Three interactions (gravity struck); 12 matter tiles in 3 generations; 3D proton uud and '
              'neutron udd with gluon tubes; Gauge bosons (photon, 8 gluons, W±, Z⁰); SU(3)×SU(2)×U(1); '
              'Noether 1918: three symmetries → three conservation laws'),
 'scene_11': ('manim_scenes.scene_11_higgs_field_and_discovery',
              'Scene11HiggsFieldAndDiscovery',
              '3D wine-bottle potential with a ball settling in the trough; v ≈ 246 GeV; computed '
              'Yukawa couplings; W, Z massive, photon not; ATLAS and CMS; an illustrative diphoton '
              'spectrum with a bump at 125 GeV; the Higgs value fills empty space'),
 'scene_12': ('manim_scenes.scene_12_understanding_the_vacuum',
              'Scene12UnderstandingTheVacuum',
              '3D sealed chamber emptied and cooled; the field sheet remains; Ĥ|0⟩ = E_vac|0⟩; '
              'zero-point sum climbs without bound; ΔxΔp ≥ ħ/2; ⟨φ⟩ = 0 but variance > 0: computed '
              'vacuum histogram; sampled vacuum configurations of a lattice field'),
 'scene_13': ('manim_scenes.scene_13_vacuum_evidence',
              'Scene13VacuumEvidence',
              'Lamb & Retherford 1947: hydrogen 2S½ and 2P½ split by 1058 MHz → 4.37×10⁻⁶ eV; QED '
              'radiative corrections; 3D plates: few modes inside, all outside; F/A = −π²ħc/240a⁴; '
              'halve the gap → ×16 (computed); Lamoreaux 1997'),
 'scene_14': ('manim_scenes.scene_14_sampling_the_vacuum',
              'Scene14SamplingTheVacuum',
              'Konstanz 2015 electro-optic sampling: probe pulse, crystal, broadened histogram; virtual '
              'particles as a cartoon'),
 'scene_15': ('manim_scenes.scene_15_entanglement',
              'Scene15Entanglement',
              'Singlet spins always opposite; vacuum correlation G(x,y) computed on a lattice field, '
              'decaying with distance'),
 'scene_16': ('manim_scenes.scene_16_correlations_and_causality',
              'Scene16CorrelationsAndCausality',
              '3D light cones; spacelike events; microcausality [φ(x),φ(y)] = 0; 2022 experiment 195 fs '
              '/ 470 fs; Reeh–Schlieder 1961'),
 'scene_17': ('manim_scenes.scene_17_unruh_effect',
              'Scene17UnruhEffect',
              'Spacetime diagram: inertial vs hyperbolic worldline; detector clicks; T_U = ħa/2πck_B; '
              'computed temperature table'),
 'scene_18': ('manim_scenes.scene_18_horizons_and_hawking',
              'Scene18HorizonsAndHawking',
              'Mode splitting; b̂ = αâ + βâ†; Rindler horizon; 3D black hole emitting; T_H = '
              'ħc³/8πGMk_B; not yet measured'),
 'scene_19': ('manim_scenes.scene_19_interacting_fields',
              'Scene19InteractingFields',
              'Non-interacting sheets slide past; QED Lagrangian, three coloured terms; the vertex; '
              'four processes as Feynman diagrams'),
 'scene_20': ('manim_scenes.scene_20_matter_and_light',
              'Scene20MatterAndLight',
              '3D annihilation into back-to-back 511 keV photons; PET detector ring; γγ → e⁻e⁺ '
              'threshold 1.022 MeV; real vs virtual'),
 'scene_21': ('manim_scenes.scene_21_renormalization_and_precision',
              'Scene21RenormalizationAndPrecision',
              'Loop integral climbing to ∞; Feynman, Schwinger, Tomonaga, Dyson; m0 = mR + δm; Nobel '
              "1965; Wilson's water: zoom to molecules; α 1/137 → 1/128; computed one-loop α_s running; "
              'g = 2, a_e = α/2π; spinning electron; g/2 to 0.13 ppt'),
 'scene_22': ('manim_scenes.scene_22_proton_mass_and_lattice',
              'Scene22ProtonMassAndLattice',
              'Proton 938 MeV vs quark masses 9.1 MeV (≈1%); 3D proton with a seething gluon sea; QCD '
              'gluons self-interact; 3D lattice: sites and links, spacing shrinking to the continuum; '
              '2008 hadron masses; 2016 trapped-ion Schwinger model'),
 'scene_23': ('manim_scenes.scene_23_open_questions',
              'Scene23OpenQuestions',
              'False vacuum tunnelling; 10⁻⁹ J/m³ vs Planck estimate on a log axis; Planck length; '
              'Yang–Mills mass gap; research directions'),
 'scene_24': ('manim_scenes.scene_24_what_it_means_to_exist',
              'Scene24WhatItMeansToExist',
              'Zoom ladder replayed in reverse; stacked field sheets in 3D; the closing line; Subscribe '
              'card')}
