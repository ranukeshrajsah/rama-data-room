---
title: "PHYSICS DOMAIN 39 — CHEMICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D39-chemical-physics/installments/PHYS-D39-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D39
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 39
domain_title: Chemical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "7,009 (this installment; measured by wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 2 of 13 planned"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics (D20), molecular physics (D19), statistical mechanics (D07), classical and analytical mechanics (D01–D02), thermodynamics (D06)"
primary_subjects: "Reaction dynamics, spectroscopy, statistical mechanics of reactions, solvation dynamics, catalysis physics, atmospheric chemistry physics, combustion physics"
related_domains: "PHYS-D07, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26–D28, PHYS-D36–D38, PHYS-D40, PHYS-D42–D44, PHYS-D49–D50"
mathematical_requirements: "Quantum dynamics, scattering theory, Fokker–Planck/Langevin stochastic theory, partition functions, group theory, nonlinear dynamics"
experimental_requirements: "None assumed; instruments documented in Part 8"
primary_sources: "Lindemann 1922; Eyring 1935; Eyring–Polanyi–Wigner 1929; Wigner 1932; Kramers 1940; Born 1920; Onsager 1931–36; Levich–Dogonadze 1965; Marcus 1956/1965; Tully 1990; Ertl 2007 Nobel lecture"
secondary_sources: "Steinfeld/Francisco/Hase; Levine & Bernstein; Nitzan; Bagchi; Fowler & Guggenheim; Laidler; McQuarrie & Simon; Pollak–Talkner–Hänggi 1990"
known_limitations: "Installments 3–13 pending; Parts 2(partial)–15 incomplete"
next_installment: "PHYS-D39-Inst-03.md (Part 4: Mathematical Foundations, §§4.1–4.13)"
---
# PHYSICS DOMAIN 39 — CHEMICAL PHYSICS

```
DOCUMENT ID:            PHYS-D39
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          39
DOMAIN TITLE:           Chemical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      7,009 (this installment; measured by wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 13 planned
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (D20), molecular physics (D19), statistical mechanics (D07), classical and analytical mechanics (D01–D02), thermodynamics (D06)
PRIMARY SUBJECTS:       Reaction dynamics, spectroscopy, statistical mechanics of reactions, solvation dynamics, catalysis physics, atmospheric chemistry physics, combustion physics
RELATED DOMAINS:        PHYS-D07, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26–D28, PHYS-D36–D38, PHYS-D40, PHYS-D42–D44, PHYS-D49–D50
MATHEMATICAL REQUIREMENTS: Quantum dynamics, scattering theory, Fokker–Planck/Langevin stochastic theory, partition functions, group theory, nonlinear dynamics
EXPERIMENTAL REQUIREMENTS: None assumed; instruments documented in Part 8
PRIMARY SOURCES:        Lindemann 1922; Eyring 1935; Eyring–Polanyi–Wigner 1929; Wigner 1932; Kramers 1940; Born 1920; Onsager 1931–36; Levich–Dogonadze 1965; Marcus 1956/1965; Tully 1990; Ertl 2007 Nobel lecture
SECONDARY SOURCES:      Steinfeld/Francisco/Hase; Levine & Bernstein; Nitzan; Bagchi; Fowler & Guggenheim; Laidler; McQuarrie & Simon; Pollak–Talkner–Hänggi 1990
KNOWN LIMITATIONS:      Installments 3–13 pending; Parts 2(partial)–15 incomplete
NEXT INSTALLMENT:       PHYS-D39-Inst-03.md (Part 4: Mathematical Foundations, §§4.1–4.13)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.6–2.14 (completing Part 2); Part 3 §§3.1–3.12 (complete) · **Evidence classification:** Level A–E tags with source keys per standards addendum S2; citation keys refer to `plan/BIBLIOGRAPHY.md` entries by number. Bibliography entries #66 and #117 are cited only where clearly supported.

---

# PART 2 (continued) — COMPLETE HISTORICAL DEVELOPMENT

*(§§2.6–2.14; completes Part 2.)*


![PHYS-D39 Chemical Physics: Arrhenius rate constant vs temperature](assets/plots/arrhenius.png) <!-- asset:PHYS-D39-arrhenius.png -->
## 2.6 Rate-theory maturation: Lindemann → Eyring

The first quantitative theory of unimolecular gas-phase reaction was **Frederick Lindemann**'s 1922 mechanism (BIB #60, #61). Lindemann proposed that an energized molecule A* formed by collision either deactivates by collision or decomposes: A + M ⇌ A* + M followed by A* → products. At low pressure the rate is second-order in total concentration; at high pressure it saturates at first order — the famous Lindemann–Hinshelwood fall-off curve, which was later generalized by **Cyril Hinshelwood** (1933–1955) with more elaborate collisional energy-transfer models. The mechanism's physical content — that unimolecular decomposition is really a competition between activation and deactivation — introduced the *activated complex* concept into kinetics and remains the ancestor of the master-equation treatment of unimolecular reactions (Level A; BIB #60, #61, #98).

The decisive step toward a general rate theory was **Eyring–Polanyi–Wigner (1929)** (BIB #5–7): Eyring, Polanyi, and Wigner treated the simplest chemical reaction — the H + H₂ exchange — by combining London–Eyring–Polanyi potential energy surface concepts with a statistical treatment of the activated complex. This work established the three ideas that define transition-state theory: (i) reaction proceeds over a barrier on a potential energy surface; (ii) the dividing surface between reactants and products is crossed once in the activated complex; (iii) the rate is the equilibrium flux across that surface times a transmission factor. **Wigner's** 1932 paper (BIB #2) added the crucial quantum correction: tunneling through the barrier, introducing the imaginary-frequency parameter ν‡ that appears in his correction formula — a result that remains the standard first-order tunneling correction (Level A; BIB #2).

**Henry Eyring** (1901–1981) generalized the theory in his 1935 papers (BIB #3, #4): *k* = (k_BT/h) exp(−ΔG‡/RT) in thermodynamic form, or equivalently the partition-function form *k* = (k_BT/h)(Q‡/Q_A Q_B) exp(−E_0/RT) for a bimolecular reaction. The prefactor k_BT/h is purely statistical-mechanical — the universal frequency of passage through the transition state — independent of reaction specifics; all chemical specificity enters through the activation free energy ΔG‡ and the partition-function ratio. Eyring's 1965 Nobel Prize recognized this "absolute rate theory" (Level A; BIB #3, #4, #120). The theory's beauty is its economy: two or three measurable parameters determine rates over enormous dynamic ranges.

**Worked example — Eyring equation evaluation.** Consider a unimolecular decomposition with activation free energy ΔG‡ = 80.0 kJ mol⁻¹ at T = 298.15 K. The universal frequency is k_BT/h = (1.380649×10⁻²³ J K⁻¹)(298.15 K)/(6.62607015×10⁻³⁴ J s) = 6.212×10¹² s⁻¹. The exponential factor: RT = 8.3145×298.15 = 2478.96 J mol⁻¹, ΔG‡/RT = 80000/2478.96 = 32.27, exp(−32.27) = 9.72×10⁻¹⁵. Thus

k = 6.212×10¹² × 9.72×10⁻¹⁵ ≈ 6.0×10⁻² s⁻¹.

Unit check: k_BT/h has units of s⁻¹ (J / J·s); the exponential is dimensionless; k is a first-order rate constant in s⁻¹ — consistent. For comparison, a half-life t₁/₂ = ln2/k ≈ 11.6 s. Note that using ΔG‡ rather than E_a means k carries the full TST temperature dependence (the k_BT prefactor plus ΔG‡(T)); extracting ΔH‡ and ΔS‡ separately is treated in Part 5. (Level B for the equation itself; Level C for the illustrative ΔG‡ value.)

The historical nuance is that Eyring's theory was not a sudden invention but the culmination of a decade of work by Polanyi, Wigner, and Eyring in Germany and Princeton. The partition-function formulation was developed in parallel by **M. G. Evans and Michael Polanyi** and by **Henry Eyring's** students; the theory was also independently approached by **H. Pelzer and E. Wigner** (1932) in a formulation closer to modern TST. Priority questions are treated in §2.14.

Two further refinements completed the classical TST program. First, **variational TST** (Truhlar and Garrett 1984, BIB #98) recognized that the choice of dividing surface is not unique: one can move the dividing surface along the reaction coordinate to minimize the calculated rate, and the minimum gives the best TST estimate — a practical improvement that reduced the error from recrossing. Second, the connection to RRKM (Rice–Ramsperger–Kassel–Marcus) unimolecular theory (BIB #61, #98) generalized Lindemann's mechanism into a full statistical treatment of energy randomization in energized molecules, providing the microcanonical foundation for master-equation kinetics. These developments transformed TST from a qualitative framework into a quantitative predictive tool — though one that still requires tunneling corrections and careful treatment of anharmonicity for quantitative accuracy (Level B; BIB #61, #98, #99, #113).

## 2.7 Solution-phase kinetics: Born → Marcus → Grote–Hynes

Reactions in solution differ from gas-phase reactions because the solvent is a dynamical participant, not an inert background. The theory of solvation in chemical physics developed in five stages, each removing an approximation of its predecessor.

**Max Born's** 1920 model (BIB #49) treated ion solvation as the electrostatic energy of a charge in a dielectric continuum: ΔG_solv = −(z²e²/8πε₀a)(1 − 1/ε). This Born formula — simple, parameter-free given the ionic radius a and dielectric constant ε — remains the reference point for solvation energetics, though it neglects solvent structure, hydrogen bonding, and dielectric saturation near the ion (Level C; BIB #49, #74).

**Lars Onsager's** reaction-field theory (1931–1936, BIB #43, #44) introduced the solvent as a polarizable continuum responding to the solute's dipole. His 1931 reciprocal relations (BIB #43) — L_ij = L_ji for transport coefficients in irreversible processes — are among the deepest results in nonequilibrium thermodynamics; his 1936 reaction-field model (BIB #44) provided the electrostatic framework for solvent reorganization energy in electron-transfer theory (Level A; BIB #43, #44).

**Levich and Dogonadze** (1965, BIB #48) formulated electron-transfer kinetics as solvent-polarization dynamics: the solvent coordinate is the dielectric polarization, and the ET rate is limited by the solvent's ability to fluctuate to the transition-state configuration. Their formula predicted activationless ET in the inverted regime — a prediction that **Marcus** had reached independently and more elegantly.

**Marcus's** theory of electron transfer (1956, BIB #19; Nobel lecture BIB #20) is the most successful rate theory in chemical physics. Marcus expressed the ET activation free energy as

ΔG‡ = (ΔG° + λ)² / (4λ),

where ΔG° is the reaction free energy and λ is the solvent reorganization energy. This single formula produces three regimes: normal (−λ < ΔG° < 0, rate increases as reaction becomes more exergonic), activationless (ΔG° = −λ, ΔG‡ = 0), and inverted (ΔG° < −λ, rate *decreases* as driving force increases) — the famous Marcus inverted region, confirmed experimentally in the 1980s–90s (Level A for the formula in its validated regime; Level B for the inverted region, whose observation required rigid donor–acceptor systems). Marcus's Nobel Prize (1992) recognized this achievement (Level A; BIB #19, #20, #67).

**Worked example — Marcus activation free energy.** Take λ = 1.00 eV and ΔG° = −0.60 eV. Then ΔG‡ = (−0.60 + 1.00)²/(4×1.00) = (0.40)²/4 = 0.0400 eV = 3.86 kJ mol⁻¹. At 298 K this gives ΔG‡/RT ≈ 1.56, so the Boltzmann factor exp(−1.56) ≈ 0.21 — the barrier is nearly transparent. If instead ΔG° = −1.50 eV (deep inverted regime), ΔG‡ = (−1.50+1.00)²/4 = (−0.50)²/4 = 0.0625 eV — the barrier *increases* despite the larger driving force, the signature of the inverted region. Unit check: λ, ΔG° in eV; the ratio is dimensionless in energy units, and multiplying by 96.485 kJ mol⁻¹ eV⁻¹ (BIB #115) gives molar units. (Level A; BIB #19, #20.)

**Kramers's** 1940 treatment (BIB #8) of Brownian motion in a potential field provided the general framework for condensed-phase reaction rates: the reaction coordinate is a diffusing particle in a potential of mean force, subject to friction ζ and random force, crossing a barrier by activation. Kramers's turnover theory — interpolating between energy-diffusion-limited and spatial-diffusion-limited regimes — remains the foundation of modern rate theory (Level A; BIB #8, #45). The turnover problem is subtle: at low friction, energy diffusion limits the rate (the particle must gain enough energy to cross); at high friction, spatial diffusion across the barrier top limits the rate (the particle must diffuse through the transition region before losing energy). The maximum rate occurs at intermediate friction — a result that has been confirmed by molecular dynamics simulations and remains a central problem in rate theory (Level B; BIB #45).

**Grote and Hynes** (1980, BIB #47) generalized Kramers to frequency-dependent friction, yielding the Grote–Hynes formula that accounts for solvent relaxation on the timescale of barrier crossing; **Hynes's** 1984 review (BIB #46) and **Nitzan's** textbook (BIB #73) codify the modern theory. The Grote–Hynes formula replaces the static friction ζ with a frequency-dependent friction ζ(ω) evaluated at the barrier-crossing frequency — a physically motivated correction that has become the standard for ET and isomerization reactions in solution. **Bagchi's** treatment of liquid-phase reaction dynamics (BIB #74) extends these ideas to more complex solvents and to reactions where the solvent itself undergoes structural changes. The Pollak–Talkner–Hänggi review (1990, BIB #45) provides the definitive assessment of Kramers theory's successes and limitations — a Level B assessment that remains the standard reference for stochastic rate theory.

## 2.8 Reaction dynamics: beams and state-to-state chemistry

The third stage of rate theory replaced ensemble averages with state-to-state measurements. **Henry Eyring, Michael Polanyi, and Eugene Wigner** (1929, BIB #5–7) had already framed the H + H₂ reaction in terms of a potential energy surface with a preferred geometry — the "early barrier" insight that reaction probability depends on approach geometry, not just energy. **Dudley Herschbach** and **Yuan T. Lee** developed crossed molecular beam techniques in the 1960s–70s that resolved product angular and velocity distributions state-by-state (BIB #21, #23); **Richard Zare** added laser state preparation. The resulting "chemiluminescence" and "state-to-state" chemistry — measuring not just rates but *which* quantum states are populated in products — transformed reaction dynamics from an ensemble science into a molecular movie (Level A; BIB #21–23, #63).

The Nobel Prizes document the field's maturation: Herschbach and Lee shared the 1986 Nobel Prize (with John Polanyi for the "H + H₂" potential energy surface and infrared chemiluminescence); Zewail received the 1999 Nobel Prize for femtochemistry (§2.9); Ertl and Somorjai shared the 2007 Nobel Prize for surface chemistry (Level A; BIB #22, #23, #28, #29, #120). Herschbach's Nobel lecture (BIB #23) and Polanyi's (BIB #22) remain the definitive statements of what crossed-beam dynamics revealed: that reaction dynamics is governed by the topology of the potential energy surface and the kinematics of the collision, not merely by activation energy.

The experimental techniques developed for reaction dynamics are themselves chemical-physics instruments: crossed molecular beams with state-selective detection (REMPI, LIF), velocity-map imaging, and photoionization mass spectrometry. These instruments measure not just rates but differential cross sections — the probability of product formation as a function of scattering angle and velocity — providing the most detailed possible probe of the reaction mechanism. The resulting state-to-state data have revealed that many reactions proceed through multiple competing pathways with different angular distributions — direct rebound, stripping, insertion, and complex-forming mechanisms — each corresponding to a different region of the PES (Level B; BIB #21, #63, #64, #65).

## 2.9 The ultrafast era

The temporal resolution of chemical physics advanced by nine orders of magnitude between 1950 and 1990. **Ronald Norrish and George Porter** developed flash photolysis in the 1940s–50s — using a photolytic flash to generate reactive intermediates and a second flash to probe them microseconds later — work recognized by the 1967 Nobel Prize (Level A; BIB #120). **Ahmed Zewail** compressed this to femtoseconds: his pump–probe technique (1987 onward, BIB #24, #25) used femtosecond laser pulses to watch bonds break and form in real time — "femtochemistry" — capturing transition states directly (Level A; BIB #24, #25, #127). Zewail's Nobel lecture (BIB #127) and review (BIB #55) describe the transition from measuring rates to watching dynamics.

The spectroscopic side of ultrafast science is nonlinear spectroscopy: **Mukamel's** formalism (BIB #82), **Hamm and Zanni's** practical implementation of two-dimensional infrared spectroscopy (BIB #83), and **Fleming's** chemical applications (BIB #55) together provide the toolkit for measuring coupling, energy transfer, and coherent dynamics in condensed phases. **Dantus and Zewail's** coherent control review (BIB #56) documents the use of shaped pulses to steer reactions — the ultimate expression of quantum control, in which the phase and amplitude of the laser field are engineered to guide the wavepacket along a chosen path on the PES (Level B; BIB #55, #56, #82, #83). The femtochemistry program also established the pump–probe paradigm that now extends to attosecond science (electron dynamics, cross-ref D15) and to time-resolved X-ray and electron diffraction — techniques that image molecular structure directly rather than inferring it from spectra (Level B; BIB #24, #25, #55).

## 2.10 Nonadiabatic dynamics

The Born–Oppenheimer approximation — the separation of electronic and nuclear motion — breaks down where potential energy surfaces approach or cross. **Jahn and Teller** (1937, BIB #18) showed that degenerate electronic states are unstable to symmetry-breaking distortions, producing what are now called conical intersections — points where two or more PESs touch, enabling ultrafast nonradiative transitions. The Jahn–Teller theorem applies to any nonlinear molecule in a degenerate electronic state: the degeneracy is lifted by a symmetry-breaking nuclear distortion, and the two resulting states form a conical intersection at the high-symmetry geometry. This is not merely a theoretical curiosity — conical intersections are the dominant mechanism for ultrafast internal conversion in photochemistry, photobiology, and materials science. Many photochemical reactions occur on femtosecond timescales because the system funnels through a conical intersection rather than tunneling through a barrier; the branching at the intersection determines the product distribution (Level A; BIB #18, #88, #89).

**John Tully's** fewest-switches surface hopping (1990, BIB #40) provided the first practical algorithm for mixed quantum-classical dynamics: nuclei move classically on one electronic surface, with stochastic hops between surfaces weighted by nonadiabatic coupling. Tully's method — now standard in photochemistry and materials simulation — made nonadiabatic dynamics computationally tractable, and the Multiconfiguration Time-Dependent Hartree (MCTDH) method (developed by Meyer, Manthe, and Cederbaum in the 1990s) provided the fully quantum alternative for smaller systems (Level B; BIB #40; MCTDH details treated in Part 4 §4.12).

## 2.11 Surface science and catalysis

Surface chemistry became a precision science through the development of ultrahigh-vacuum surface probes. **Low-energy electron diffraction (LEED)**, **Auger electron spectroscopy**, **X-ray photoelectron spectroscopy (XPS)**, and later **scanning tunneling microscopy (STM)** (Binet, Quate, Gerber 1982) transformed surfaces from black boxes into atomic-scale objects: for the first time, surface structure could be imaged, adsorbate bonding could be measured, and reaction intermediates could be identified (Level A; BIB #78, #79, #80).

**Gábor Somorjai's** school (Berkeley, 1970s onward, BIB #29) established the modern surface-science approach to catalysis: clean single-crystal surfaces, well-defined adsorption geometries, and the correlation between surface structure and reactivity. Somorjai's work showed that catalytic activity depends on surface orientation — the (111), (100), and (110) faces of fcc metals have different activities — and that real catalysts are complex mixtures of terraces, steps, and kinks with different reactivities (Level A; BIB #29, #79). **Gerhard Ertl's** work on CO oxidation on Pt(110) (Nobel 2007, BIB #28) provided the first complete atomic-scale mechanism of a catalytic reaction: CO adsorption, O₂ dissociation, CO₂ formation, and the role of surface reconstruction — observed directly with LEED and STM. Ertl's Nobel lecture (BIB #28) is the definitive account (Level A; BIB #28, #78, #79).

**Bengt Hammer and Jens Nørskov's** d-band theory (1995, BIB #30) provided the electronic-structure explanation for Sabatier's rule: the d-band center of a transition-metal surface correlates with adsorption energies, and optimal catalysis occurs when the d-band center is positioned to bind reactants "not too strongly, not too weakly." The d-band model is a Newns–Anderson-type chemisorption theory: adsorbate states hybridize with metal d-states, and the resulting bonding/antibonding splitting depends on the d-band center position relative to the Fermi level — a single descriptor that organizes adsorption trends across the transition-metal series (Level B; BIB #30, #31).

**Nørskov's** scaling relations (BIB #31, #34) showed that adsorption energies of different intermediates are linearly correlated across materials — a constraint that produces volcano curves and limits the achievable activity of single-component catalysts. Nørskov's electrocatalysis work (BIB #32, #33) extended these concepts to oxygen reduction and ammonia synthesis, providing design principles for fuel cells and fertilizers (Level B; BIB #30–34). The practical consequence is that catalyst design is not a search over an infinite parameter space but a constrained optimization: scaling relations reduce the dimensionality of the design space, and the volcano curve identifies the optimal binding strength — a rare example of a predictive, quantitative theory of catalysis that guides industrial catalyst development (Level B; BIB #30–34, #78, #79).

## 2.12 Atmospheric and combustion chemistry

Chemical physics provided the mechanism for two of the most consequential environmental discoveries of the twentieth century. **Sydney Chapman** derived the photochemical ozone cycle in 1931 (BIB #37): O₂ + hν → 2O; O + O₂ + M → O₃ + M; O₃ + hν → O₂ + O; O + O₃ → 2O₂ — the first quantitative theory of stratospheric chemistry. **Paul Crutzen** (1970, BIB #38) added the nitrogen-oxide catalytic cycle that destroys ozone: NO + O₃ → NO₂ + O₂; NO₂ + O → NO + O₂, with NOx cycling catalytically — work recognized by the 1995 Nobel Prize (Level A; BIB #37, #38, #120).

**Mario Molina and F. Sherwood Rowland** (1974, BIB #36) showed that chlorofluorocarbons release Cl atoms in the stratosphere, which catalytically destroy ozone through the cycle Cl + O₃ → ClO + O₂; ClO + O → Cl + O₂. This mechanism — chlorine-catalyzed ozone destruction — explained the ozone hole later observed by **Farman, Gardiner, and Shanklin** (1985, BIB #39) over Antarctica, and led to the Montreal Protocol (1987). The 1995 Nobel Prize to Molina, Rowland, and Crutzen recognized this chemical-physics contribution to environmental science (Level A; BIB #36, #38, #39, #120).

Combustion physics developed in parallel. **Yakov Zeldovich** and collaborators built the mathematical theory of flames and detonations (BIB #54): the conservation equations for mass, momentum, and energy coupled to Arrhenius reaction rates; the ZND (Zeldovich–von Neumann–Döring) detonation structure; and the thermal theory of flame propagation. The ZND model describes a detonation wave as a thin reaction zone behind a leading shock: the shock compresses and heats the gas to ignition temperature, and the subsequent exothermic reaction sustains the wave — a coupling of gas dynamics and chemical kinetics that remains the foundation of detonation theory. **Warnatz**, **Williams**, and **Law** (BIB #100–104) codified the modern chemical-kinetics description of combustion: detailed reaction mechanisms with hundreds of elementary steps, validated against shock-tube and flame measurements (Level A; BIB #54, #100–105). Combustion remains the largest application of chemical-physics kinetics: nearly all of the world's primary energy comes from burning fuel, and the chemistry of soot formation, NOx production, and pollutant chemistry is governed by the same rate theories developed for gas-phase reactions. The atmospheric chemistry program and the combustion program share a common thread: both are applications of gas-phase reaction kinetics to large-scale, far-from-equilibrium systems where the rate laws of elementary steps must be integrated into continuum models — a program that spans the boundary between chemical physics and fluid mechanics (PHYS-D08).

## 2.13 Nonequilibrium chemistry

Chemical systems far from equilibrium exhibit phenomena — oscillations, waves, patterns, chaos — that equilibrium thermodynamics cannot describe. **Lars Onsager's** reciprocal relations (1931, BIB #43) provided the first framework: near equilibrium, fluxes are linear in thermodynamic forces, and the transport matrix is symmetric (L_ij = L_ji). **Ryogo Kubo's** linear-response theory (1957, BIB #42) generalized this to quantum systems, expressing transport coefficients as integrals over equilibrium correlation functions — the fluctuation–dissipation connection. **Ilya Prigogine's** *Introduction to Thermodynamics of Irreversible Processes* (1961, BIB #53) established the theory of dissipative structures: systems maintained far from equilibrium by fluxes can spontaneously organize into patterns — the chemical basis of life and of nonequilibrium phase transitions.

The experimental discovery that forced the theoretical development was the **Belousov–Zhabotinsky reaction**: **Anatol Zhabotinsky** discovered (1959–1964) the oscillatory oxidation of malonic acid by bromate catalyzed by ferroin; **Richard Field, Endre Körös, and Richard Noyes** (1972, BIB #51) provided the first detailed kinetic mechanism — the FKN model — showing that the oscillations arise from feedback between autocatalytic HBrO₂ production and inhibitory bromide removal. The BZ reaction demonstrated that chemical systems could act as chemical clocks, and its analysis launched the field of nonlinear chemical dynamics (Level A; BIB #51, #52). **Gray and Scott** developed the Gray–Scott model (BIB #52), a simple two-variable system that exhibits oscillations, waves, and Turing-like patterns — the canonical model for studying pattern formation in chemical systems (Level B; BIB #52, #53).

## 2.14 Historical controversies and misattributions

The history of chemical physics contains several genuine controversies that illuminate the discipline's development.

**Arrhenius activation energy interpretation.** Arrhenius's original 1889 interpretation of E_a was as the energy required to form an "activated complex" — but the statistical-mechanical meaning of the pre-exponential factor A was not clarified until Eyring's work. Modern interpretation: E_a is an ensemble-averaged quantity that includes contributions from the barrier height, tunneling, and the temperature dependence of the pre-exponential factor. For complex reactions, E_a need not equal the microscopic barrier height — the distinction between phenomenological E_a and microscopic ΔG‡ is treated in §3.3 (Level C; BIB #1, #3, #60, #123).

**Eyring absolute-rate claims.** Eyring's 1935 claim that the k_BT/h prefactor was universal — independent of the reaction — was initially controversial. Critics argued that the transmission coefficient κ (the probability of crossing the dividing surface without recrossing) could not be assumed to be unity. Modern TST (Truhlar and Garrett 1984, BIB #98; Truhlar 2001, BIB #113) treats κ as a correction factor that can be computed variationally or by multidimensional tunneling methods; the theory remains the standard framework, but "absolute" rate prediction requires the full machinery of variational TST and tunneling corrections (Level B; BIB #98, #113).

**Transition-state theory priority.** The activated-complex concept was developed in parallel by Eyring, Polanyi, Wigner, and others in the early 1930s. Eyring's 1935 formulation is the canonical statement, but Pelzer and Wigner (1932), Evans and Polanyi (1935–36), and others contributed essential elements. The priority question is genuinely complex and the historical record shows multiple independent developments converging on the same theory — a pattern common in theoretical physics (Level C; BIB #3, #5–7, #98).

**Catalytic mechanism debates.** The Langmuir–Hinshelwood vs Eley–Rideal distinction (§2.3) was not resolved for many reactions until surface-science techniques became available. Many industrially important reactions (e.g., CO oxidation on Pt) proceed by mechanisms more complex than either simple model — involving surface reconstruction, spillover, and coverage-dependent kinetics — as shown by Ertl's work (BIB #28, #78, #79). The debate continues in modern form: single-site vs dual-site mechanisms, the role of surface defects, and the interplay between adsorption thermodynamics and kinetic barriers remain active research areas (Level B; BIB #28, #78, #79, #30–34).

**Corrected myths.** Several popular misconceptions persist: (i) that Arrhenius E_a is a molecular property rather than an ensemble average; (ii) that TST is exact rather than a model requiring corrections; (iii) that catalysis "lowers the activation energy" rather than providing an alternative pathway; (iv) that the BZ reaction is a biological phenomenon rather than a model for nonequilibrium chemical dynamics; (v) that the ozone hole was predicted by a single paper rather than emerging from a decade of atmospheric chemistry research. These corrections are cataloged in §3.12 (Level A; BIB #60, #98, #113, #51, #36–39).

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

## 3.1 Reaction coordinate and potential energy surface

The **potential energy surface (PES)** is the central object of chemical physics: for a system of N nuclei, the Born–Oppenheimer PES is the electronic ground-state energy E(**R**) as a function of nuclear coordinates **R** — a (3N−6)-dimensional hypersurface for a non-linear molecule (Level A; BIB #59, #61, #63). The **reaction coordinate** is a one-dimensional projection of this hypersurface that connects reactants to products — typically the minimum-energy path through the transition state. The **transition state** (or activated complex) is the first-order saddle point on the PES: a maximum along the reaction coordinate but a minimum in all perpendicular directions. An **intermediate** is a local minimum on the PES between reactants and products — a species that can be observed or inferred but is not a transition state (Level A; BIB #59, #61).

The **intrinsic reaction coordinate (IRC)** is the steepest-descent path from the transition state in mass-weighted coordinates — the mathematically defined "reaction path" that connects the saddle point to reactants and products. The IRC is the standard way to define the reaction coordinate for TST calculations; the curvature of the PES along the IRC determines the effective mass and the transmission coefficient (Level B; BIB #98, #99). The dimensionality of the PES (3N−6 for nonlinear, 3N−5 for linear molecules) explains why exact quantum dynamics is intractable for all but the smallest systems, and why trajectory methods and reduced-dimensionality models dominate (Level A; BIB #61, #63). The Born–Oppenheimer approximation itself is the foundation of the PES concept: because electrons are ~2000 times lighter than nuclei, electronic motion adjusts instantaneously to nuclear positions, yielding a single electronic energy surface for each electronic state. When this separation fails — at conical intersections, avoided crossings, or strong nonadiabatic coupling — the PES picture breaks down and the system evolves on multiple coupled surfaces simultaneously (§2.10). The PES is thus both a computational object (constructed by electronic-structure methods) and a conceptual object (the energy landscape that determines reaction paths, barriers, and intermediates) — its topology determines mechanism, its curvature determines dynamics, and its topology of stationary points determines the kinetics (Level A; BIB #59, #61, #63).

## 3.2 Kinetics concepts

The **rate** of a reaction is the time derivative of concentration (or the extent of reaction): rate = −d[A]/dt for reactant A. The **rate law** expresses rate as a function of concentrations: rate = k[A]^a[B]^b. The **rate constant** k is the proportionality coefficient, with units depending on molecularity: s⁻¹ for unimolecular, dm³ mol⁻¹ s⁻¹ (M⁻¹ s⁻¹) for bimolecular, cm³ molecule⁻¹ s⁻¹ in gas-phase kinetics (Level A; BIB #60, #61).

**Molecularity** is the number of molecules participating in an elementary step (unimolecular = 1, bimolecular = 2, termolecular = 3); **order** is the sum of concentration exponents in the rate law. For elementary reactions molecularity equals order; for complex reactions (chains, consecutive steps) the observed order can differ from the molecularity of any single step — a distinction that causes frequent confusion (§3.11). The **Arrhenius parameters** are the pre-exponential factor A (units of the rate constant) and activation energy E_a (energy per mole); the **branching ratio** is the fraction of reactive events leading to a particular product channel; the **quantum yield** is the number of product molecules formed per photon absorbed. The **rate law** must be distinguished from the **mechanism**: the rate law is an empirical summary of concentration dependence, while the mechanism is the proposed sequence of elementary steps that generates it. Multiple mechanisms can produce the same rate law — a fundamental ambiguity resolved only by additional experiments (isotope effects, intermediates detection, pressure dependence) or by theory (Level A; BIB #60, #61). The units of k encode molecularity and must always accompany the value: a bimolecular rate constant in solution is typically reported in dm³ mol⁻¹ s⁻¹ (M⁻¹ s⁻¹), in gas phase as cm³ molecule⁻¹ s⁻¹, and on surfaces as cm² s⁻¹ or m² s⁻¹ — different unit systems for different environments that must never be mixed without conversion (Level A; BIB #60, #61).

## 3.3 Activation concepts

**Activation energy E_a** is the phenomenological Arrhenius parameter — the slope of ln k vs 1/T multiplied by −R. It is *not* identical to the microscopic barrier height ΔE‡ on the PES; E_a includes contributions from tunneling, recrossing, and the temperature dependence of the pre-exponential factor. For a simple barrier crossing, E_a ≈ ΔE‡ + RT/2 in TST, but for complex reactions the relationship is approximate (Level C; BIB #1, #60, #98).

**ΔG‡** is the molar Gibbs free energy of activation — the free-energy difference between the transition state and reactants at the standard state; **ΔH‡** and **ΔS‡** are the corresponding enthalpy and entropy of activation, related by ΔG‡ = ΔH‡ − TΔS‡. The **transmission coefficient κ** is the correction factor in TST accounting for recrossing and tunneling: k = κ(k_BT/h)exp(−ΔG‡/RT). In canonical TST κ = 1 by definition of the dividing surface; in practice κ can be less than 1 (recrossing) or greater than 1 (tunneling) (Level B; BIB #3, #45, #98).

## 3.4 Mechanism concepts

An **elementary reaction** is a single molecular event with no intermediates; a **complex reaction** proceeds through multiple elementary steps — chains, consecutive reactions, or parallel pathways. **Chain mechanisms** involve reactive intermediates (radicals, atoms) that regenerate through propagation cycles: initiation → propagation → termination. The **steady-state approximation** assumes intermediate concentrations are constant because formation and consumption rates balance; it simplifies rate-law derivation but can fail for short-lived or highly reactive intermediates (Level A; BIB #60, #61).

The **rate-determining step** is the slowest step in a mechanism — the bottleneck that controls the overall rate. In reality, multiple steps can be partially rate-determining, and the concept is most useful for sequential mechanisms with a clear timescale separation. **Detailed balance** is the principle that at equilibrium, every elementary process is balanced by its reverse at the microscopic level; **microscopic reversibility** is the stronger statement that the transition probabilities for forward and reverse paths are equal — the foundation of all equilibrium thermodynamics and of the detailed-balance condition in spectroscopy and kinetics. A **reaction mechanism** is a proposed sequence of elementary steps; the **rate-determining step** controls the overall rate; **intermediates** are species formed and consumed within the mechanism; **transition states** are the saddle points connecting elementary steps (Level A; BIB #43, #59, #69).

## 3.5 Spectroscopic concepts

The **transition dipole moment** μ_fi = ⟨ψ_f|μ̂|ψ_i⟩ determines the probability of a spectroscopic transition; **selection rules** are the symmetry-based restrictions on which transitions are allowed (ΔJ = 0, ±1 for rotational; Δv = ±1 for harmonic vibrational; parity and spin constraints). Selection rules arise from the requirement that the transition dipole integral be nonzero — group theory provides the systematic framework: only transitions transforming as the totally symmetric representation (or containing it in the direct product) are allowed. **Franck–Condon factors** |⟨χ_v'|χ_v''⟩|² give the vibrational overlap integrals that determine vibronic band intensities — the Franck–Condon principle (§2.5); they are the square of the overlap between initial and final vibrational wavefunctions and control the intensity distribution in electronic spectra (Level A; BIB #17, #71, #72).

The **oscillator strength** f is a dimensionless measure of transition intensity related to the integrated absorption coefficient; **Einstein A and B coefficients** relate spontaneous emission, stimulated emission, and absorption rates — the microscopic basis of all spectroscopic intensity theory. **Linewidths** have two contributions: **homogeneous broadening** (lifetime and dephasing, same for all molecules) and **inhomogeneous broadening** (distribution of environments, different for different molecules). **Dephasing** (loss of phase coherence, T₂) is distinct from **population relaxation** (energy dissipation, T₁) — a distinction crucial for ultrafast spectroscopy and quantum control (Level A; BIB #71, #72, #82, #83).

## 3.6 Molecular structure concepts

**Point groups** classify molecular symmetry (C_nv, D_nh, T_d, etc.) and determine which vibrational modes are IR/Raman active; the **symmetry number** σ accounts for indistinguishable orientations in rotational partition functions. **Rotational quantum numbers** J (and K for asymmetric tops), **vibrational quantum numbers** v_i, and **electronic term symbols** (e.g., ²Σ⁺, ¹Δ_g) specify molecular states. **Nuclear spin statistics** determine which rotational levels exist for molecules with identical nuclei (ortho/para hydrogen) — a quantum symmetry effect with macroscopic consequences (Level A; BIB #59, #69, #71, #72).

## 3.7 Solvation concepts

The **dielectric constant** ε(ω) measures a solvent's response to an oscillating electric field; its frequency dependence separates fast electronic polarization from slower orientational polarization. The **Debye/Langevin relaxation time** τ_D = 3ε₀ηV/(k_BT) (for a sphere of volume V in viscosity η) characterizes the solvent's orientational relaxation — the timescale that controls ET rates in the solvent-controlled regime (Level B; BIB #43, #73, #74).

The **potential of mean force (PMF)** W(**R**) is the free-energy surface obtained by averaging over solvent degrees of freedom: W(**R**) = −k_BT ln g(**R**), where g is the radial distribution function. It is the solution-phase analogue of the gas-phase PES — the effective energy landscape that governs reaction coordinates in solution. The **reorganization energy λ** is the free-energy cost of rearranging the solvent (and inner-sphere) degrees of freedom from reactant to product configuration without electron transfer — the key parameter in Marcus theory, typically 0.5–2.0 eV for ET in polar solvents. The **solvent coordinate** is the collective solvent polarization mode that couples to the reaction coordinate; **dielectric friction** is the dissipation arising from solvent polarization dynamics; **hydrodynamic memory** refers to the non-Markovian friction kernel in the generalized Langevin equation that retains the solvent's inertia (Level B; BIB #48, #73, #74).

## 3.8 Surface concepts

**Adsorption** is the binding of gas-phase species to a surface; **coverage θ** is the fraction of surface sites occupied. The **sticking coefficient** s is the probability that a gas-phase collision with the surface results in adsorption — distinct from the equilibrium coverage. **Adsorption isotherms** (Langmuir, BET, Temkin) relate coverage to pressure and temperature; the **Langmuir isotherm** θ = KP/(1+KP) is the reference model for monolayer adsorption on uniform sites (Level A; BIB #26, #78, #79).

**Surface sites** are the specific locations where adsorption and reaction occur; **active sites** are the subset of sites with enhanced reactivity (steps, kinks, defects). The **d-band center** is the average energy of the metal d-states relative to the Fermi level — a descriptor that correlates with adsorption energies across transition metals. **Scaling relations** are linear correlations between adsorption energies of different intermediates; the **Sabatier principle** states that optimal catalysis requires intermediate binding strength — neither too weak (no activation) nor too strong (poisoning); **volcano plots** are the empirical activity-vs-descriptor curves that result. **Langmuir–Hinshelwood** (both reactants adsorbed) and **Eley–Rideal** (one adsorbed, one from gas) are the two basic surface reaction mechanisms; **spillover** is the migration of adsorbed species from one surface site to another, and **bifunctional catalysis** is the cooperative action of two different site types (Level B; BIB #26–34, #78, #79).

## 3.9 Nonequilibrium concepts

**Entropy production** σ is the rate of entropy generation in an irreversible process; at equilibrium σ = 0, and the second law requires σ ≥ 0. **Detailed balance** (§3.4) is the equilibrium condition; its violation signals nonequilibrium. **Onsager reciprocal relations** L_ij = L_ji connect transport coefficients near equilibrium; **dissipative structures** are organized states maintained by continuous energy/matter fluxes — Prigogine's term for self-organized nonequilibrium order. **Chemical oscillations** are periodic concentration variations sustained by feedback (BZ-type); **excitability** is the ability of a system to respond to suprathreshold perturbations with large excursions before returning to a stable state; **Turing patterns** are stationary spatial patterns arising from diffusion-driven instability in reaction–diffusion systems (cross-ref D49, D50). The **entropy production** σ is related to fluxes and forces by σ = Σ J_i X_i; near equilibrium, linear response gives J_i = Σ L_ij X_j with symmetric L_ij — the Onsager relations. Far from equilibrium, nonlinear terms dominate and new phenomena (oscillations, patterns, chaos) emerge — the domain of Prigogine's dissipative structures and of modern nonlinear dynamics (Level A; BIB #42, #43, #51–53).

## 3.10 Intermolecular-force concepts

**Dispersion forces** (London forces, BIB #15–16) are universal attractive forces arising from correlated electron fluctuations — present even between nonpolar molecules and responsible for cohesion in molecular crystals; **induction** is the polarization of one molecule by another's permanent field; **electrostatic** forces are the direct Coulomb interactions between permanent charges/dipoles; **hydrogen bonding** is the directional interaction between H-bond donors and acceptors, with bond energies typically 10–40 kJ mol⁻¹ — strong enough to dominate aqueous structure but weak enough to be dynamically exchanged on picosecond timescales; the **hydrophobic effect** is the entropic penalty for ordering water around nonpolar solutes — the dominant driving force in aqueous chemistry and biology; **steric repulsion** is the Pauli-exclusion short-range repulsion; **van der Waals radii** are effective atomic radii for close contact; the **Hamaker constant** A_H characterizes the strength of van der Waals interactions between macroscopic bodies across a medium, entering the DLVO theory of colloidal stability (Level A; BIB #15–16, #75, #107).

## 3.11 Terminology distinctions table

Critical distinctions that must not be conflated:

- **Rate vs rate constant:** rate is concentration change per time (depends on amounts); rate constant k is the proportionality coefficient (independent of amounts).
- **Activation energy vs barrier height:** E_a is the phenomenological Arrhenius slope; ΔE‡ is the microscopic PES barrier; they differ by tunneling, recrossing, and prefactor temperature dependence.
- **Transition state vs intermediate:** transition state is a first-order saddle (maximum along reaction coordinate); intermediate is a local minimum.
- **Relaxation vs reaction:** relaxation is return to equilibrium without chemical change; reaction is chemical transformation.
- **Homogeneous vs inhomogeneous broadening:** lifetime/dephasing (all molecules) vs environmental distribution (different molecules).
- **Coverage θ vs concentration:** surface fraction occupied vs bulk concentration.
- **Dispersion vs hydrophobic:** London electron-correlation forces vs entropic water-ordering effect — often conflated but physically distinct.
- **k_BT vs RT:** k_BT is per molecule (Joules); RT is per mole (J mol⁻¹); RT = N_A k_BT; converting requires care (§1.7).
- **Order vs molecularity:** rate-law exponent sum vs number of molecules in elementary step.

## 3.12 Common misconceptions catalog

1. **"Activation energy is a molecular property."** False — E_a is an ensemble-averaged, temperature-dependent phenomenological parameter; the microscopic barrier is ΔG‡ or ΔE‡ on the PES.
2. **"TST is exact."** False — TST assumes no recrossing (κ = 1); real rates require transmission coefficients for tunneling and recrossing.
3. **"Catalysis lowers the activation energy."** Misleading — catalysis provides an alternative pathway with lower ΔG‡, often involving different intermediates; the original barrier is unchanged.
4. **"Rate = rate constant."** False — rate depends on concentrations; k is the coefficient.
5. **"Molecularity = order for all reactions."** False — only for elementary reactions; chain reactions have observed orders unrelated to elementary molecularity.
6. **"The Arrhenius pre-exponential factor is just a frequency."** In TST it is k_BT/h times a partition-function ratio — it encodes entropy of activation and molecular partition functions.
7. **"Solvent is a passive medium."** False — solvent reorganization can be rate-limiting; Marcus λ and dielectric friction dominate ET rates.
8. **"Adsorption is irreversible."** False — adsorption/desorption is a dynamic equilibrium; Langmuir's isotherm describes this balance.
9. **"Spectroscopic lines are infinitely sharp."** False — lifetime and environmental effects broaden lines; homogeneous and inhomogeneous contributions are distinct.
10. **"The ozone hole was predicted by one paper."** False — it emerged from decades of atmospheric chemistry: Chapman cycle, Crutzen NOx, Molina–Rowland ClOx, Farman's observation.
11. **"Electronic, vibrational, and rotational energies are comparable."** False — they differ by ~two orders of magnitude each, enabling the Born–Oppenheimer separation.
12. **"Femtochemistry watches atoms move."** Partially true — it watches nuclear wavepacket motion on femtosecond timescales; electron dynamics requires attosecond techniques (cross-ref D15).

---

*Installment 2 ends at §3.12, completing Part 2 and Part 3. Installment 3 begins Part 4 (Mathematical Foundations, §§4.1–4.13).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        39 — Chemical Physics
CURRENT DOCUMENT ID:   PHYS-D39
CURRENT PART:          3 (complete); Part 2 (complete)
CURRENT CHAPTER:       Ch. 1–3 (Parts 1–3)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.7); Part 2 (§§2.1–2.14 complete); Part 3 (§§3.1–3.12 complete)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 (§§4.1–4.13), Parts 5–15 (see TOC)
APPROXIMATE WORD COUNT: 7,009 (wc -w) cumulative ~14,000 of 85,000 target
SOURCES CONSULTED:     BIB #1–9 (Arrhenius→Kramers), #15–16 (London), #17–18 (FC/JT),
                       #19–20 (Marcus), #21–25 (Herschbach/Lee/Zare/Zewail), #26–34 (surface science),
                       #36–39 (atmospheric), #40 (Tully), #42–44 (Onsager/Kubo), #45–49 (rate theory),
                       #50–54 (colloids/BZ/Prigogine/Zeldovich), #55–56 (ultrafast), #59–65 (texts),
                       #67–69, #71–79 (spectroscopy/solvation/surface texts), #82–85 (nonlinear/spec reviews),
                       #88–99 (JT/selection rules/variational TST), #100–107 (combustion/DLVO),
                       #108–111 (solvation dynamics), #115 (CODATA), #120 (Nobel archive), #122 (IUPAC),
                       #123–127 (histories)
EQUATIONS DOCUMENTED:  Eyring k = (k_BT/h)exp(−ΔG‡/RT) [worked example];
                       Marcus ΔG‡ = (ΔG°+λ)²/4λ [worked example];
                       ΔG‡ = ΔH‡ − TΔS‡; transmission coefficient κ;
                       ε(ω), Debye relaxation τ_D, PMF, Hamaker constant (conceptual)
IMPORTANT CONCEPTS ESTABLISHED: PES dimensionality 3N−6; reaction coordinate/IRC;
                       rate vs rate constant; molecularity vs order; E_a vs ΔG‡ vs ΔE‡;
                       κ transmission coefficient; chain mechanisms/steady-state/RDS;
                       detailed balance/microscopic reversibility; selection rules;
                       Franck–Condon factors; oscillator strength/Einstein coefficients;
                       dephasing vs population relaxation; point groups/symmetry numbers;
                       ε(ω)/Debye time/PMF/λ/solvent coordinate/dielectric friction/GLE memory;
                       coverage/sticking coefficient/isotherms/d-band/scaling relations/
                       Sabatier/volcano/LH vs ER/spillover; entropy production/Onsager/
                       dissipative structures/oscillations/excitability/Turing patterns;
                       dispersion/induction/electrostatic/H-bond/hydrophobic/steric/vdW radii/Hamaker;
                       12 misconception catalog entries
CROSS-REFERENCES CREATED: D15 (attosecond), D36 (plasma chemistry), D37 (atmospheric science),
                       D38 (biophysics), D42 (computational), D49–D50 (nonlinear/complex systems),
                       D20 (QM foundations)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D39-Inst-03.md — Part 4 Mathematical Foundations
                       (§§4.1–4.13): molecular Hamiltonian & Born–Oppenheimer derivation;
                       normal-mode analysis & Duschinsky rotation; quantum scattering;
                       partition-function TST & RRKM; master equation/EE; Kramers/Fokker–Planck;
                       Langevin/GLE/memory kernel/fluctuation–dissipation; linear response/Kubo;
                       tunneling mathematics (Wigner/Eckart/WKB/instanton); beam kinematics;
                       group-theory selection rules; numerical methods survey; units.
```
