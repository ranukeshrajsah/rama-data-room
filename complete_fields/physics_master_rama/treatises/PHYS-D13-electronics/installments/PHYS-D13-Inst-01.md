---
title: "PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/installments/PHYS-D13-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D13
department: "III — Electromagnetism and Optics"
domain_number: 13
domain_title: Electronics and Circuit Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~4,600 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 9 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, complex numbers, elementary"
---
# PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS

```
DOCUMENT ID:            PHYS-D13
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          13
DOMAIN TITLE:           Electronics and Circuit Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~4,600 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 9 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, complex numbers, elementary
                        differential equations, basic Fourier series; introductory
                        electrostatics and magnetostatics
PRIMARY SUBJECTS:       Lumped circuits, network theory, transmission lines, noise,
                        semiconductor device physics, analog/digital/power electronics,
                        signal processing, radio physics, display physics
RELATED DOMAINS:        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20,
                        PHYS-D26, PHYS-D27, PHYS-D28, PHYS-D29, PHYS-D30, PHYS-D36,
                        PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Complex analysis (phasors), ODEs, Laplace/Fourier analysis,
                        probability/statistics (noise), matrix methods, Bessel functions
                        (waveguides, statement level), Poisson equation (1-D)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Volta 1800; Ohm 1827; Kirchhoff 1845/1847; Maxwell 1873;
                        Hertz 1893; Fleming 1904/1905; de Forest 1907 patent;
                        Johnson & Nyquist 1928; Shannon 1948; Shockley 1950;
                        Bardeen & Brattain 1948; Sah 1964; Moore 1965
SECONDARY SOURCES:      Chua–Desoer–Kuh; Hayt; Dorf–Svoboda; Horowitz–Hill;
                        Sedra–Smith; Sze–Ng; Pozar; Collin; Oppenheim–Schafer;
                        Razavi; Rabaey; Mead–Conway (full list: BIBLIOGRAPHY.md)
KNOWN LIMITATIONS:      Installments 2–9 pending; Parts 3–15 incomplete;
                        Part 2 covers only through ~1907 in this installment
NEXT INSTALLMENT:       PHYS-D13-Inst-02.md (Part 2 continued, 1907 → present)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete); Part 2 §§2.1–2.5 (through ~1907) · **Evidence classification:** Levels A–E applied inline; Level A claims marked where relevant.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D13 Electronics and Circuit Physics: Series RLC |Z(ω)| — resonance at ω₀=1/√(LC)](assets/plots/rlc_resonance.png) <!-- asset:PHYS-D13-rlc_resonance.png -->
## 1.1 Formal definition

**Electronics and circuit physics** is the branch of physics that studies electrical charge, current, voltage, and electromagnetic energy **as manipulated inside engineered systems**: the physical laws governing lumped-circuit networks, guided electromagnetic structures, semiconductor devices, noise, and the mechanisms by which information and energy are converted, stored, and transmitted electronically. The discipline occupies the junction where electromagnetism (PHYS-D11), electrodynamics (PHYS-D12), quantum mechanics (PHYS-D20), and condensed-matter physics meet in the laboratory and in devices.

Two names are fused in the title, and the fusion is instructive:

- **Electronics** derives from the Greek *ēlektron* (ἤλεκτρον), the name Thales of Miletus (c. 600 BCE) gave to amber after observing that rubbed amber attracts light objects, and *logos* (λόγος), account or study. Coined in its modern sense around 1906–1910 to denote the study of electron motion in vacuum tubes, the word has since expanded to cover the entire technology of charge carriers — electrons in metals and vacuum, ions in electrolytes, holes and electrons in semiconductors — controlled by fields applied through electrodes. The word's etymology thus encodes its subject: *the study of the electron* (Level A, etymology is established philology).
- **Circuit physics** is the more precise scientific name: the physics of *circuits* — closed conducting paths through which charge flows under the influence of electromotive forces — treated either in the lumped approximation (where fields are replaced by terminal voltages and currents) or in the distributed regime (transmission lines and waveguides, where propagation delay is first-order).

The discipline differs from pure electromagnetism in a crucial way: Maxwell's equations describe fields in continuous space; circuit physics studies **idealized models** — two-terminal elements, ports, lumped parameters — and, more importantly, the **deviations from those models** (parasitics, noise, nonlinearity, quantum tunneling) that determine real system performance. It is, in one phrase, *the physics of the engineered interface between fields and components*.

**Figure D13-1.** The hierarchy of electrical description, from fields to circuits to devices. Maxwell's field theory (D11/D12) governs continuous space; the lumped-element approximation collapses fields into terminal variables (v, i) valid when ℓ ≪ λ/10; transmission lines and waveguides interpolate; semiconductor device physics re-opens the field description inside the device. This treatise owns the middle three layers and the device layer; D11/D12 own the top.

```
   Maxwell field theory (D11/D12)          ← continuous space, waves
            │  ℓ ≪ λ/10  ⇒  lumped limit
            ▼
   Transmission lines / waveguides          ← distributed parameters
            │
            ▼
   Lumped circuits: R, C, L, sources        ← Kirchhoff's laws
            │
            ▼
   Semiconductor devices                    ← drift-diffusion → quantum
            │
            ▼
   Systems: amplifiers, logic, converters   ← noise, power, information
```

## 1.2 Objects of study

The objects of investigation, at increasing scale and complexity, are:

1. **The elementary quantities**: charge *q* [C], current *i* = dq/dt [A], voltage (potential difference) *v* [V], power *p* = vi [W], energy stored in fields, flux linkage λ [Wb-turns]. These are defined through electromagnetism (D11) but here acquire engineering meaning through the passive sign convention and the distinction between sources and loads.
2. **Lumped elements**: idealized two-terminal components — resistor *R* [Ω], capacitor *C* [F], inductor *L* [H], mutual inductance *M*, controlled sources, and nonlinear devices (diode, transistor, memristor-class elements). Each is a constitutive relation *plus* an energy-storage or dissipation mechanism.
3. **Networks**: interconnections of elements obeying Kirchhoff's current and voltage laws; one-ports, two-ports, impedance/admittance matrices, and at high frequency scattering (S-)parameters.
4. **Signals**: time-varying voltages and currents — DC steady states, periodic waveforms, transients, noise — characterized in time domain (ODEs, Laplace transforms) and frequency domain (phasors, spectra, transfer functions).
5. **Distributed structures**: transmission lines (telegrapher's equations, characteristic impedance Z₀, reflection coefficient Γ), waveguides, and cavities, where the lumped approximation fails and field solutions are required as stated tools.
6. **Semiconductor devices**: the pn junction, bipolar junction transistor (BJT), MOSFET, heterojunction devices (HBT, HEMT), and quantum devices — studied at the level of carrier statistics, drift-diffusion transport, junction electrostatics, and terminal I–V/C–V characteristics.
7. **Systems and phenomena**: amplifier stages and feedback, oscillators, digital switching and its power/energy costs, noise processes (thermal, shot, 1/f), modulation and demodulation, and the physical limits — speed, density, efficiency, sensitivity — that bound all electronic technology.

Explicitly *not* objects of this treatise: the derivation of Maxwell's equations themselves (D11), free-space radiation and antenna array theory (D12), the Schrödinger-equation foundations of band theory (D20/D27), computational EM solvers (D42), and circuit-layout methodology (D43).

## 1.3 Central questions

The discipline is organized around a small set of recurring questions:

- **When can fields be replaced by voltages and currents?** The lumped-element approximation is valid only when the circuit's physical extent ℓ is small compared with the wavelength λ of the signals it carries — operationally ℓ ≪ λ/10, i.e., f·ℓ/c ≪ 1 (Level A; the criterion is derived in Part 6 and used throughout).
- **What limits device speed, density, efficiency, and sensitivity?** RC interconnect delay, carrier transit time, power dissipation (dynamic CV²f and leakage), quantum tunneling through gate dielectrics, and noise floors set the engineering frontier; Part 12 catalogs which of these are settled physics (Level A/B) and which remain open.
- **How much information or energy can a given structure process?** The sampling theorem, noise bandwidth, and energy-storage limits (e.g., the Johnson-noise-derived bounds on measurement) quantify the trade-offs between speed, precision, and power.
- **Where does classical device physics fail?** Drift-diffusion fails at mesoscopic scales (D30), square-law MOSFET models fail in short channels, and ideal exponential diode laws fail at high injection — knowing the boundaries of models is as important as the models.

## 1.4 Boundaries of the discipline

Circuit physics fails or must be supplemented in three regimes, paralleling classical mechanics' own boundaries:

- **High frequency / large size**: when ℓ ≳ λ/10, retardation and radiation matter; distributed (transmission-line) and field (waveguide) treatments replace lumped theory. The failure is quantitative, not philosophical — there is no sharp boundary, only a criterion.
- **Small scale / low temperature**: when device dimensions approach the electron mean free path or thermal energy kT becomes comparable with level spacings, quantum transport (D30), Coulomb blockade, and ballistic conduction replace drift-diffusion.
- **Strong fields / extreme conditions**: dielectric breakdown, avalanche multiplication, and hot-carrier effects mark where linear constitutive relations give way to strongly nonlinear physics.

Within its domain — macroscopic circuits through nanoscale devices at room temperature — the theory is Level A/B: grounded in Maxwell's equations and quantum/statistical mechanics, tested daily by billions of fabricated devices.

## 1.5 Relationship to neighboring fields

Electronics is the **consumer** of electromagnetism and the **supplier** of device physics to engineering. Its position in the corpus:

- **D11 Electromagnetism** owns field theory, Maxwell's equations, boundary conditions, induction, and the field energy/momentum bookkeeping. D13 *uses* Maxwell boundary conditions (normal D, tangential H on conductors) and plane-wave results as stated tools, and derives the lumped-element approximation from ∇×**E** ≈ 0 at low frequency.
- **D12 Electrodynamics** owns radiation, full antenna theory, scattering, and guided-wave field solutions (TE/TM derivation). D13 owns transmission-line phenomenology, the Smith chart, impedance matching, and the *use* of waveguides (mode propagation constants taken as given).
- **D14/D15 Optics** own ray and quantum optics, lasers as optical devices. D13 owns only electro-optic device physics at interface level: LED/OLED/LCD mechanisms, photodetector junctions, laser *electrical drive*.
- **D20 Quantum Mechanics** owns Hilbert-space QM; D13 uses band theory, Fermi–Dirac statistics, and tunneling at junctions at statement level.
- **D27 Solid-State Physics** owns band-structure derivation, phonons, defects, and transport foundations. D13 consumes band diagrams, effective mass, and mobility as given, and owns the device-level application: junction electrostatics, I–V characteristics, switching.
- **D28 Materials Physics** owns synthesis and structure–property relations; D13 owns device physics, not materials science.
- **D30 Nanophysics/Mesoscopic** owns quantum dots, Coulomb blockade, and Landauer transport. D13 stops at drift-diffusion and flags where those models fail.
- **D36 Plasma Physics** owns plasma kinetics; gas-discharge devices appear here only historically (the vacuum-tube era).
- **D41 Experimental Physics** owns generic measurement methods; D13 owns electronics-specific instrumentation (oscilloscope, spectrum analyzer, ADC/DAC physics).
- **D42 Computational Physics** owns numerical methods including SPICE-class solvers and FDTD/FEM; D13 presents analytical circuit techniques at conceptual level.
- **D43 Applied Physics** owns engineering implementation — RFIC design flow, power-system engineering, NDE. D13 owns the underlying physics.
- **D49** owns nonlinear circuit dynamics (Chua's circuit, chaos); D13 covers nonlinear device characteristics and oscillator physics only.

## 1.6 Major branches and subdisciplines

Per the plan's branch map: (1) history of electrical science; (2) lumped-element modeling; (3) network theorems; (4) Kirchhoff's laws and systematic analysis; (5) frequency-domain analysis; (6) transient analysis; (7) AC steady state and power; (8) transmission lines; (9) waveguides and resonators (introductory); (10) noise physics; (11–15) semiconductor foundations through heterojunction devices; (16) analog electronics; (17) digital electronics; (18) power electronics; (19) signal processing foundations; (20) radio and communications electronics; (21) displays and optoelectronic interfaces; (22) measurement instrumentation; (23) cross-cutting themes — scaling laws and physical limits.

A caution flagged here and enforced throughout: **Moore's law is an empirical observation and economic/technological roadmap, not a physical law** (Level A that it is *not* a law; Level B that it described industry trends 1965–~2015). No equation of physics predicts transistor density doubling; the physical limits are set by tunneling, thermal noise, and interconnect delay, treated in Parts 10 and 12.

## 1.7 Contemporary relevance

Electronics is the enabling physics of the information and energy economy: every computation, communication, sensing, and power-conversion function in modern civilization is implemented by circuits whose behavior is governed by the laws treated here. The discipline's contemporary frontier — transistor scaling limits, interconnect bottlenecks, power-density walls, quantum-limited sensing, mm-wave/THz electronics, cryogenic control for quantum computing, and beyond-CMOS devices — is mapped in Parts 9–12. Its historical continuity, from Volta's pile to the nanosheet transistor, is treated in Part 2 and Installment 2.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(§§2.1–2.5 in this installment, covering antiquity through ~1907. Installment 2 continues with the 20th century: semiconductor prehistory, transistor, integrated circuit, MOSFET era, noise and signal theory, and 21st-century developments, plus §§2.12–2.13 controversies.)*

## 2.1 Antiquity and the pre-modern record

Electrical phenomena were observed long before they were named. Thales of Miletus (c. 585–547 BCE) recorded that amber (*ēlektron*), when rubbed with wool, attracts light objects — the first documented static-electric effect. The lodestone's magnetism was known to Greek, Chinese, and Islamic scholars; **William Gilbert**'s *De Magnete* (1600) gave the first systematic, experimental treatment, distinguishing the electric (attractive, from friction) from the magnetic (attractive/repulsive, inherent) phenomena and coining the term *electricus* from the amber name. Gilbert's method — controlled experiment plus careful distinction of phenomena — is the template for all subsequent electrical science.

## 2.2 The 18th century: charge as a substance

The 18th century transformed electricity from a parlor curiosity into a quantitative science:

- **Charles-François de Cisternay du Fay** (1733) distinguished two "electricities" — vitreous (glass, positive) and resinous (amber, negative) — later unified as charge of one sign carried in two ways.
- **Benjamin Franklin** (1747–1752) proposed the single-fluid theory: electricity is one subtle fluid; what we call positive and negative are excess and deficit. His famous (and possibly apocryphal in detail) kite experiment (1752) demonstrated that lightning is electrical. Franklin also invented the Leyden jar (with others; Ewald Georg von Kleist described a similar device in 1745), the first device for storing charge in quantity — the ancestor of the capacitor.
- **Charles-Augustin de Coulomb** (1785–1789) established the inverse-square law for electrostatic force between charges — the quantitative foundation of electrostatics (treated in D11; consumed here as the origin of the volt and the farad through later unit definitions).
- **Luigi Galvani** (1780s–1790s) discovered that frog legs twitched when bridged between two dissimilar metals, and proposed *animal electricity* — a vital fluid in living tissue. Galvani's *De Viribus Electricitatis* (1791) is the founding document of bioelectromagnetism and of the controversy that produced the battery [D13-B01].

## 2.3 Volta's pile and the birth of continuous current (1800)

Alessandro Volta (1745–1827) rejected Galvani's animal-electricity interpretation, arguing correctly that the metals — not the frog — were the source: contact between dissimilar conductors produces an electromotive force. His decisive experiment was to eliminate the biological element entirely. In 1800 he announced the **voltaic pile**: alternating disks of zinc and copper (or silver) separated by brine-soaked cloth, producing a continuous, steady current — the first source of electromotive force that did not deplete like a Leyden jar's stored charge [D13-B02].

The pile's consequences were immediate and profound:

- It made possible **electrolysis** at scale: William Nicholson and Anthony Carlisle decomposed water into hydrogen and oxygen in 1800; Humphry Davy soon isolated potassium, sodium, calcium, magnesium, barium, and strontium (1807–1808) using large batteries he built himself.
- It converted electricity from an electrostatic phenomenon into a *dynamical* one — a sustained flow requiring a closed circuit, with its own laws waiting to be discovered.
- The unit of electromotive force, the **volt**, was named for Volta in 1881 (alongside the ampere, ohm, farad, henry, and coulomb in the first international electrical congress); the SI volt is today realized via the Josephson effect (Part 8).

The Galvani–Volta controversy itself is a canonical episode in philosophy of science: two coherent theories, one correct (Volta's contact electricity for the *source*), one also partially correct (Galvani's observation of genuine bioelectric potentials — the frog-leg contraction involves real cellular electrochemistry, though not the mechanism Galvani proposed). Both men were right about different aspects; the episode exemplifies how scientific controversies resolve not by victory but by separation of the phenomena each theory actually addressed.

## 2.4 Ohm and Kirchhoff: the quantitative laws of circuits (1827–1847)

With continuous current available, the quantitative laws of circuit behavior became the central problem. **Georg Simon Ohm** (*Die galvanische Kette*, mathematisch bearbeitet, 1827) established, through careful experiments on wires of varying length, cross-section, and material at controlled temperature, that the current through a conductor is proportional to the applied electromotive force and inversely proportional to a material-and-geometry property he called *Widerstand* (resistance) [D13-B03]. Ohm's formulation was remarkably modern: he treated the circuit as a mathematical object with linear relations among its variables, and his resistance is the ancestor of the present ohm — though Ohm's original law related current to *EMF divided by total resistance including the source's internal resistance*, a subtlety often lost in the popular statement "V = IR."

**Gustav Robert Kirchhoff** supplied the two laws that make circuit analysis systematic and complete:

- **Kirchhoff's current law (KCL, 1845)**: at any node, the sum of currents entering equals the sum leaving — a restatement of charge conservation in lumped form.
- **Kirchhoff's voltage law (KVL, 1847)**: around any closed loop, the sum of voltage drops equals the sum of electromotive forces — restating path-independence of the electrostatic-plus-induced potential in lumped form.

Kirchhoff's 1845 and 1847 papers gave these laws in the context of solving linear resistor networks — the first systematic reduction of circuit problems to systems of linear equations [D13-B04, D13-B05]. The historical context mattered: by the 1840s, the electric telegraph was emerging as the first large-scale electrical technology, and circuit theory was driven by the practical need to analyze long lines, relays, and batteries-in-series. Telegraphy did for circuit theory what planetary tables did for celestial mechanics: it supplied the data and the motivation for mathematization. (Kirchhoff himself also founded blackbody radiation theory — the boundary between this domain and D11 is noted in the plan.)

## 2.5 The 19th-century synthesis: Kelvin, Maxwell, Hertz

The mid-century saw three interlocking developments that transformed circuit physics from engineering craft into field theory:

**William Thomson (Lord Kelvin)** developed the **mirror galvanometer** (1850s) — a lightweight mirror attached to a current-carrying coil whose deflection, read by a reflected light beam, amplified tiny currents by optical leverage — enabling the 1866 successful transatlantic telegraph cable and founding cable theory, the first quantitative transmission-line analysis (developed fully in Part 7). Thomson also made foundational contributions to dimensional analysis (cross-ref D04) and thermodynamics (D17 boundary). The mirror galvanometer remains a canonical example of how instrumentation physics extends measurement sensitivity by orders of magnitude — the theme of Part 8.

**James Clerk Maxwell** achieved the unification. In "On Faraday's Lines of Force" (1855–56) and "On the Dynamical Theory of the Electromagnetic Field" (1864–65), Maxwell recast Faraday's and Ampère's laws as field equations, predicted electromagnetic waves propagating at the speed of light, and thereby identified light as an electromagnetic phenomenon [D13-B06]. His *A Treatise on Electricity and Magnetism* (1873) is the foundational text: it contains the field theory from which all circuit physics is ultimately derived. For this treatise's purposes, two features of the Treatise matter: Maxwell's own treatment of circuits and current flow (Chapters on conduction, displacement current), and his explicit discussion of when the field description reduces to circuit concepts — the germ of the lumped approximation treated rigorously in Part 6.

**Heinrich Hertz** (1887–1888 experiments; *Electric Waves*, 1893) confirmed Maxwell's prediction experimentally: spark-gap oscillators produced waves that could be detected at a distance, were reflected, refracted, and polarized exactly as electromagnetic theory required [D13-B07]. Hertz's work closed the loop between field theory and experiment — and opened radio: within a decade Marconi's spark-gap systems were crossing the Atlantic (1901). The vacuum-tube era that followed is the immediate subject of Installment 2.

**Worked example — the loaded voltage divider (a lesson in idealization).** A voltage divider is the simplest measurement circuit: two resistors R₁ (top) and R₂ (bottom) across a source of emf ε feed an output taken across R₂. With no load, KVL and Ohm's law give

  v_out = ε · R₂ / (R₁ + R₂).

Take a concrete, historically realistic case: a Daniell-cell-class source ε = 1.5 V with negligible internal resistance, R₁ = R₂ = 10 kΩ. Unloaded, v_out = 1.5 × 10/(10+10) = **0.750 V**. Now connect a load R_L = 10 kΩ (a modest galvanometer or early amplifier input) across R₂. The load appears in parallel with R₂:

  R₂ ∥ R_L = (10 kΩ · 10 kΩ)/(10 kΩ + 10 kΩ) = 5 kΩ,

  v_out = 1.5 × 5/(10+5) = 1.5 × 1/3 = **0.500 V**.

The loading error is (0.750 − 0.500)/0.750 ≈ **33 %** — the "divider" no longer divides by two. The physics is pure charge conservation: current that should have flowed only through R₂ now also flows through R_L, lowering the voltage across the parallel pair. The remedy is the Thévenin-equivalent insight (Part 3): any one-port network — here the divider — is indistinguishable, at its terminals, from a single source ε_th = 0.750 V behind an internal resistance R_th = R₁∥R₂ = 5 kΩ; loading matters only when R_L ≲ R_th, and the fractional error is ≈ R_th/(R_th + R_L) for R_L ≫ R_th. This one calculation contains the three foundational ideas of circuit physics: ideal elements are approximations, every measurement perturbs the measured system (the observer effect of electrical science, treated in Part 8), and equivalence theorems convert complexity into a single source-plus-resistance picture. Ohm could already do the arithmetic in 1827; the *interpretation* — loading, Thévenin equivalence — is the circuit-physics layer added by the network theorists of the later 19th century.

## 2.6 The vacuum-tube threshold (1904–1907)

The final years covered in this installment mark the transition from passive to *active* electronics — circuits that can amplify:

- **John Fleming** demonstrated in 1904 that a heated filament in an evacuated bulb emits electrons (the Edison effect, observed by Edison in 1883) and that a plate electrode collects them unidirectionally: a rectifying diode, which Fleming called a "valve" [D13-B08]. The diode made radio detection practical.
- **Lee de Forest** added a third electrode — the grid — between filament and plate in 1906–1907, patented as the "Audion" (U.S. Patent 879,532, granted 1907), producing the first device that could amplify a feeble signal [D13-B09]. Amplification is the pivotal capability of electronics: it converts physics (field equations, carrier transport) into *gain*, and with gain come feedback, oscillation, and all of modern signal processing. Armstrong's regenerative, superheterodyne, and FM systems (1912–1933) and the entire 20th-century electronics industry follow from de Forest's triode.

This installment stops at 1907 by design: the semiconductor era — Faraday's 1833 observation of photoconductivity and negative temperature coefficient, Braun's 1874 crystal rectifier, Pickard's 1906 silicon rectifier, the 1947 point-contact transistor, the integrated circuit, and everything since — is the subject of Installment 2, which also completes Part 2 (sections 2.6–2.13 in the plan's numbering).

---

*Installment 1 ends at §2.5/§2.6 boundary (~1907). Installment 2 continues Part 2: semiconductor prehistory, the transistor (1947–1951), the integrated circuit (1958–59), Moore's law as empirical observation, MOSFET physics era, noise and signal theory, 21st-century scaling, and historical controversies.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Applied & Engineering Physics
CURRENT DOMAIN:        13 — Electronics and Circuit Physics
CURRENT DOCUMENT ID:   PHYS-D13
CURRENT PART:          2 (historical development, through ~1907)
CURRENT CHAPTER:       Parts 1–2 (Part 1 complete; Part 2 §§2.1–2.5/2.6 boundary)
COMPLETED SECTIONS:    Blueprint read; D13 reconnaissance; TOC/allocation;
                       bibliography mapping (B01–B09 cited); Part 1 complete
                       (§§1.1–1.7); Part 2 through Fleming diode + de Forest triode
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 remainder (1907 → present: transistor, IC, MOSFET,
                       noise theory, signal theory, 21st c., controversies §2.12–2.13);
                       Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~4,600 of 75,000 target (~6%)
SOURCES CONSULTED:     RECONNAISSANCE.md; TOC_AND_ALLOCATION.md; BIBLIOGRAPHY.md;
                       MASTER_DIRECTIVE.md §§5–7; exemplar PHYS-D01-Inst-01.md;
                       primary anchors: Volta 1800 [B02], Ohm 1827 [B03],
                       Kirchhoff 1845/1847 [B04,B05], Maxwell 1873 [B06],
                       Hertz 1893 [B07], Fleming [B08], de Forest 1907 [B09],
                       Galvani 1791 [B01]
EQUATIONS DOCUMENTED:  none formally yet (i=dq/dt, p=vi stated verbally in §1.2;
                       lumped criterion f·ℓ/c≪1, ℓ≪λ/10 stated in §1.3/§1.4;
                       full equation archive is Part 5)
IMPORTANT CONCEPTS ESTABLISHED: lumped vs distributed criterion; passive sign
                       convention (noted); engineering j=+√−1 convention (per plan §5,
                       formalized Part 4); ports/two-terminal elements; noise
                       taxonomy (thermal/shot/1/f); drift-diffusion vs quantum
                       transport boundary; Moore's law flagged as empirical, not law
CROSS-REFERENCES CREATED: D11 (Maxwell owner), D12 (waveguides/antennas),
                       D14/D15 (optics boundary), D20 (QM), D27 (band theory),
                       D28 (materials), D29 (superconducting circuits),
                       D30 (mesoscopic/quantum transport), D36 (plasma),
                       D41 (generic measurement), D42 (computational EM/SPICE),
                       D43 (engineering implementation), D49 (nonlinear chaos),
                       D04 (dimensional analysis, via Kelvin), D17 (thermo, via Kelvin)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: TOC installment table estimates Inst-01 at ~8,000 w
                       for Parts 1+2a; realized ~4,600 w. Either subsequent
                       installments consolidate more content per file or TOC word
                       estimates are revised — flag to orchestrator at next
                       installment boundary.
EXACT NEXT GENERATION TASK: Write PHYS-D13-Inst-02.md — complete Part 2
                       (1907 → present): semiconductor prehistory (Faraday 1833,
                       Braun 1874, Pickard 1906), transistor era (Bardeen–Brattain
                       1947, Shockley 1949/1950, Shockley–Pearson–Hayes 1951),
                       IC era (Kilby 1958/1959, Noyce), Moore's law 1965 +
                       Dennard scaling, MOSFET (Kahng–Atalla 1960, Sah 1964),
                       noise theory (Johnson/Nyquist 1928, Schottky 1/f 1926,
                       Shannon 1948), 21st century (FinFET, GAA, 2D materials),
                       and §2.12–2.13 controversies/myths.
```
