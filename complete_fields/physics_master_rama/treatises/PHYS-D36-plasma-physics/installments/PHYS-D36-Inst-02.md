---
title: "PHYSICS DOMAIN 36 — PLASMA PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D36
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 36
domain_title: Plasma Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,070 (this installment; measured via `wc -w`)"
completion_status: "IN PROGRESS — Installments 1–2 of 10 (see SESSION CONTINUITY RECORD)"
academic_level: "Graduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector calculus; Maxwell's equations (D11); basic kinetic theory (D07); ODE/PDE literacy"
primary_subjects: "Ionized-gas collective behavior, kinetic theory, MHD, plasma waves, confinement, space plasmas"
related_domains: "PHYS-D03 (math), D07 (stat mech), D08 (fluids), D09 (continuum), D11 (EM), D16 (SR),"
---
# PHYSICS DOMAIN 36 — PLASMA PHYSICS

```
DOCUMENT ID:            PHYS-D36
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          36
DOMAIN TITLE:           Plasma Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,070 (this installment; measured via `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installments 1–2 of 10 (see SESSION CONTINUITY RECORD)
ACADEMIC LEVEL:         Graduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus; Maxwell's equations (D11); basic kinetic theory (D07); ODE/PDE literacy
PRIMARY SUBJECTS:       Ionized-gas collective behavior, kinetic theory, MHD, plasma waves, confinement, space plasmas
RELATED DOMAINS:        PHYS-D03 (math), D07 (stat mech), D08 (fluids), D09 (continuum), D11 (EM), D16 (SR),
                        D20 (QM), D31/D32/D34/D35 (astrophysics), D37 (geophysics), D39 (chemical), D43, D45, D49
MATHEMATICAL REQUIREMENTS: Multi-scale ordering, distribution functions, dispersion relations, vector/tensor calculus
EXPERIMENTAL REQUIREMENTS: None assumed; diagnostics and experiments documented in Parts 7–8
PRIMARY SOURCES:        Langmuir & Tonks (1928); Vlasov (1938); Landau (1946); Alfvén (1942); CGL (1956);
                        Lawson (1957); Nuckolls et al. (1972); Parker (1958); Dungey (1961); Sweet (1958); Petschek (1964)
SECONDARY SOURCES:      Krall & Trivelpiece; Chen; Boyd & Sanderson; Gurnett & Bhattacharjee; Fitzpatrick;
                        Nicholson; Treumann & Baumjohann; Goldston & Rutherford; Freidberg; Wesson; Stix;
                        Bittencourt; Bellan; Hutchinson; Hazeltine & Waelbroeck; Hasegawa; Mikhailovskii; Kulsrud;
                        Aschwanden; Stacey; Lindl; Atzeni & Meyer-ter-Vehn; Killian; Mendis & Rosenberg
KNOWN LIMITATIONS:      Installments 3–10 pending; Part 3 now complete but Parts 4–15 unwritten; historical
                        coverage through 2026 relies on review/institutional sources for recent events
NEXT INSTALLMENT:       PHYS-D36-Inst-03.md (Part 4 Mathematical Foundations)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.4b–2.5 (1970s–2026, completing Part 2), Part 3 §§3.1–3.5 (complete) · **Evidence classification:** claims carry Level A–E epistemic tags with `[D36-Bnn]` source keys per `plan/BIBLIOGRAPHY.md` and standards addendum S2.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)

*(Part 2 Part A, §§2.1–2.4a, in Installment 01; §§2.4.7–2.5 here complete Part 2.)*

## 2.4 Controlled fusion history (continuation: 1970s–2026)

### 2.4.7 PLT, TFTR, JET, JT-60, ASDEX Upgrade, and Alcator C-Mod

The worldwide tokamak adoption begun with T-3 matured through the 1970s–90s into the first generation of *reactor-scale* machines. The **Princeton Large Torus (PLT, 1975–1986)** was the first tokamak built in the United States and demonstrated that non-inductive (neutral-beam) heating could push electron temperatures well past the ohmic-heating ceiling — roughly doubling to tripling the achievable temperature and establishing beam heating as a standard tool (Level A; src: [D36-B48], [D36-B45]). PLT's successor, the **Tokamak Fusion Test Reactor (TFTR, 1982–1997)**, was the first US machine capable of burning deuterium–tritium fuel: its 1993–94 D-T campaign produced the first significant thermonuclear fusion power in a magnetic confinement device, demonstrating D–T reactions, alpha-particle heating, and the engineering problems of tritium handling at scale (Level A; src: [D36-B41], [D36-B48]).

In Europe, the **Joint European Torus (JET, 1983–)** became the field's flagship. Its 1991 first D-T campaign — the first in any tokamak since the ZETA-era pinch — set the record for fusion power, and the 1997 campaign under Keilhacker et al. reached **16.1 MW of fusion power** with scientific gain Q ≈ 0.67 (fusion power divided by input heating power), while producing 22 MJ per pulse and confirming alpha heating at reactor-relevant levels (Level A; src: [D36-B20]). JET also pioneered the ITER-like-wall beryllium/tungsten divertor (2011–) and, most consequentially for ITER, demonstrated tritium breeding concepts and remote handling at fusion-relevant neutron fluences (Level A; src: [D36-B20]).

In Asia, **JT-60U** (JAERI/Naka, operating 1985–2003) held records in normalized beta and demonstrated the high-β physics that motivates spherical tokamaks, while the Russian **T-10/T-15** line continued steady-state and transport studies. In Germany, **ASDEX (1980–)** produced two landmark results: the first *divertor* configuration, which solved the impurity-contamination problem that had limited earlier machines, and the discovery of the **H-mode** — a transport-barrier regime with dramatically improved confinement discovered in 1982, now the standard operating mode of essentially all modern tokamaks (Level A; src: [D36-B48], [D36-B74]). Its successor **ASDEX Upgrade** continues to pioneer divertor and full-tungsten-wall physics directly relevant to ITER.

At MIT, the **Alcator C-Mod (1993–2016)** — a compact, high-field (up to ~8 T) tokamak — achieved the highest line-averaged plasma densities ever recorded in a tokamak, approaching ~2×10²⁰ m⁻³, and produced definitive studies of ion-cyclotron heating, edge transport barriers, and the high-density regimes now pursued for compact-fusion concepts (Level A; src: [D36-B48], [D36-B23]).

### 2.4.8 ITER history, status, and DEMO planning

**ITER** (International Thermonuclear Experimental Reactor), built at Cadarache, France, is the largest international scientific collaboration in history — China, the EU, India, Japan, Korea, Russia, and the USA. Conceived at the 1985 Geneva superpower summit as the successor to the stalled INTOR design, its construction was formally launched with the 2006 site agreement and first assembly began around 2010 (Level A; src: [D36-B23], [D36-B77]). ITER's design basis targets **Q = 10** — 500 MW of fusion power from 50 MW of heating — with D–T plasma at ~100–200 keV ion temperature, ~5–10 s pulses, and the full engineering suite: superconducting Nb₃Sn toroidal field coils, tritium breeding blankets, and remote maintenance (Level A; src: [D36-B23], [D36-B72]).

The ITER schedule has been the subject of repeated, well-documented revisions: the original first-plasma target (~2025) has slipped through successive baseline reviews, and as of the 2024 technical baseline the first plasma is projected for the late 2030s with D-T operation in the 2040s (Level C; schedule subject to change — current public ITER documentation). The physics basis itself — the confinement scalings (IPB98(y,2)), the operational scenario suite (baseline H-mode, steady-state hybrid, negative-triangularity), and the disruption/ELM mitigation requirements — is compiled in the ITER Physics Basis and remains the standard reference for reactor-relevant plasma physics (Level A; src: [D36-B23]).

Beyond ITER, national and commercial programs pursue **DEMO** — a demonstration reactor that would deliver electricity to the grid. The EU DEMO design study, China's CFETR, and the UK STEP program all target steady-state or long-pulse D-T operation with tritium self-sufficiency; commercial ventures (Commonwealth Fusion Systems' SPARC, TAE, Helion) pursue alternative physics bases — high-temperature superconductors enabling compact high-field tokamaks, FRCs, and magneto-inertial schemes respectively (Level B–C; src: [D36-B23], [D36-B45]). Whether ITER's physics extrapolations hold at DEMO scale is the central engineering question of the 2030s–2040s (Level B).

### 2.4.9 Inertial confinement: Budker, Nuckolls, Shiva/Nova, OMEGA, and NIF

Inertial confinement fusion (ICF) grew from a single prescient proposal. In 1970, Budker and colleagues at Novosibirsk argued that a *pulsed* driver could compress fusion fuel faster than it could disassemble — avoiding the stability problems that plagued magnetic confinement — and sketched laser-driven implosion as the means (Level A; historical record; src: [D36-B80]). The idea was quantified by **John Nuckolls and colleagues at Lawrence Livermore**, whose 1972 *Nature* paper "Laser compression of matter to super-high densities" demonstrated with numerical models that megajoule-class lasers could achieve the required compression and ignited a worldwide program (Level A; src: [D36-B12]).

The ensuing facilities followed the laser technology of their era. **Shiva** (LLNL, 1977–78) — twenty Nd:glass beams — was the first ICF-scale laser. **Nova** (1984–1999) raised the energy to ~100 kJ and established the hohlraum-driven indirect-drive architecture, in which laser energy is converted to x-rays inside a high-Z cavity that uniformly compresses the fuel capsule. **OMEGA** (Laboratory for Laser Energetics, 1995–) specializes in *direct drive* — sixty beams illuminating the capsule directly — and produced the "high-foot" implosion designs that suppress hydrodynamic instability seeding (Level A; src: [D36-B22], [D36-B63]).

The **National Ignition Facility (NIF, 2009–)** concentrates all previous effort: 192 Nd:glass beams delivering up to ~2 MJ of ultraviolet laser energy to a hohlraum. NIF's first ignition campaign achieved **target gain exceeding unity on December 5, 2022** — the first controlled fusion experiment to produce more fusion energy than the laser energy delivered to the target — with Hurricane et al. reporting target gain ≈ 1.5 and follow-on shots in 2023–24 reaching yields of several megajoules (Level A; src: [D36-B21]). The detailed record and the distinction between *target* gain (fusion/laser-on-target) and *wall-plug/engineering* gain is treated in §2.5.3 and the misconception catalog (§3.5.8).

### 2.4.10 Alternative confinement: RFP, FRC, spheromak, Z-pinch, and magneto-inertial fusion

Not all magnetic confinement is tokamak or stellarator. The **reversed-field pinch (RFP)** confines plasma in a torus where the poloidal field dominates and the toroidal field reverses at the edge; its single helical dynamo sustains the configuration and its high-β, shear-reversed profiles make it a testbed for turbulent transport and dynamo theory (Level A; src: [D36-B48], [D36-B57]). The **field-reversed configuration (FRC)** is a compact torus with closed field lines and *no* toroidal field — plasma pressure is balanced entirely by the self-generated poloidal field, making it an attractive reactor concept for its simple geometry (TAE Technologies' C-2U program is the leading experiment) (Level B; src: [D36-B45], [D36-B46]). The **spheromak** is a relaxed, minimum-energy Taylor state of a plasma with comparable poloidal and toroidal field — self-organized rather than externally imposed — studied as a candidate for compact reactors and magneto-inertial compression (Level B; src: [D36-B46], [D36-B47]).

**Z-pinches** returned to prominence with the **Z machine at Sandia National Laboratories** (operating since the 1990s; ~20 MA peak current): a huge axial current implodes a liner, producing intense x-ray pulses used for stockpile stewardship and for **magnetized liner inertial fusion (MagLIF)** experiments that squeeze pre-magnetized, preheated fuel — a hybrid of Z-pinch and ICF physics. Zap Energy's sheared-flow-stabilized Z-pinch and Helion's magneto-inertial concept are the commercial frontiers of this lineage (Level A–B; src: [D36-B25], [D36-B45]).

**Inertial electrostatic confinement (IEC)** — the Farnsworth–Hirsch fusor and the Polywell variant — confines ions electrostatically rather than magnetically or inertially; Bussard's analyses showed the concept faces severe recirculation and energy-loss limits but remains the subject of continued theoretical and experimental study (Level B; src: [D36-B24]).

### 2.4.11 Industrial plasma processing history

In parallel with the fusion program, plasma physics became an industrial technology. The semiconductor industry adopted **plasma etching** in the early 1970s — replacing wet chemical etching with anisotropic plasma processes — and plasma-enhanced chemical vapor deposition followed; by the 2020s the "2021 plasma roadmap" estimated plasma processing as a multi-billion-dollar annual industry spanning etching, deposition, surface treatment, lighting, displays, and emerging plasma medicine (Level A; src: [D36-B32]). Fluorescent lighting (the "plasma lamp" whose name Langmuir gave the state of matter) and plasma display panels were consumer applications decades before the term entered scientific use. The industrial story matters historically because it funded plasma diagnostics, RF plasma sources (capacitively/inductively coupled discharges, ECR and helicon sources), and low-temperature plasma science that feed back into fusion and space research (Level A; src: [D36-B32], [D36-B38]).

## 2.5 Modern frontiers (1990s–2026)

### 2.5.1 Wendelstein 7-X and the stellarator revival

The stellarator, dormant since Spitzer's Princeton program wound down in the 1970s, was revived by two theoretical breakthroughs: the recognition that *neoclassical* transport could be minimized by choosing magnetic geometries with hidden symmetry — **quasi-symmetry** (continuous symmetry of |B| on flux surfaces) and **quasi-isodynamicity** — and the advent of modular coil engineering. **HSX (Helically Symmetric eXperiment, 1999–)** demonstrated quasi-symmetric plasma confinement; **Wendelstein 7-X (first plasma December 2015)** is the first large optimized stellarator, designed to combine tokamak-like confinement with *intrinsically steady-state* operation — no plasma current, no disruptions, no current-drive requirement (Level A; src: [D36-B48], [D36-B46], [D36-B78]). W7-X has since demonstrated high-performance plasmas and validated the neoclassical-optimization design philosophy, though its absolute performance remains below the best tokamak results and its coil complexity is a permanent engineering cost (Level A–B; src: [D36-B48]).

### 2.5.2 Spherical tokamaks

The **spherical tokamak (ST)** — a tokamak with aspect ratio A ≈ 1–1.5 rather than the conventional ~3 — concentrates the toroidal field on the inboard side where the major radius is small, achieving high β and strong shaping in a compact volume. **NSTX** (Princeton) and **MAST/MAST-U** (Culham) demonstrated ST operation at normalized beta β_N well above conventional-tokamak limits and produced the highest fusion triple-products of any ST; STs are now considered for pilot-plant and compact-fusion applications (Level A–B; src: [D36-B45], [D36-B48]).

### 2.5.3 NIF ignition and the ICF gain frontier

The December 2022 NIF ignition shot (§2.4.9) inaugurated the *ignition era*: repeated target-gain>1 results through 2023–24, with yields approaching the ~5 MJ scale, demonstrated that the physics basis — alpha-particle self-heating exceeding losses — is sound in principle. What remains unproven is *energy gain at the plant level*: NIF's laser efficiency (~1–2% wall-plug) and repetition rate (~shots per day versus the ~10 Hz a power plant requires) mean engineering gain is still far below unity; the gain-clarification issues catalogued in §3.5.8 apply directly here (Level A–C; src: [D36-B21], [D36-B22], [D36-B63]).

### 2.5.4 Parker Solar Probe, MMS, and Solar Orbiter

The 2010s–20s transformed space plasma physics from statistical surveys to *in-situ kinetic-scale* measurement. **MMS (Magnetospheric Multiscale, launched 2015)** flies four spacecraft in a tetrahedral formation with separations down to ~10 km — smaller than the ion inertial length — resolving the electron diffusion region of magnetic reconnection directly (Level A; src: [D36-B31]). **Parker Solar Probe (2018–)** flies through the solar corona to ~9–10 solar radii, measuring the Alfvénic fluctuations and magnetic switchbacks that are the prime suspects for coronal heating; **Solar Orbiter (2020–)** adds remote-sensing context at high heliographic latitude. THEMIS (2007–) resolved the substorm onset problem by simultaneously imaging the magnetotail aurora and measuring the triggering instability (Level A; src: [D36-B41], [D36-B43]).

### 2.5.5 Dusty, ultracold, and pair plasmas

Three frontier regimes completed the plasma map. **Dusty/complex plasmas** — micron-scale grains immersed in plasma acquire large negative charges (~10³–10⁴ e) and dominate their own dynamics; on the ISS **PK-4** and in ground experiments they exhibit liquid and crystalline phases, making them the only accessible strongly-coupled plasma laboratory (Level A; src: [D36-B28], [D36-B30]). **Ultracold neutral plasmas** — photoionized strontium or ytterbium gases at millikelvin temperatures — realize the Γ ≳ 1 strongly-coupled regime in a clean atomic system, enabling studies of plasma crystallization and wave physics inaccessible in hot plasmas (Level A; src: [D36-B30]). **Pair plasmas** — electron–positron symmetric plasmas — occur in pulsar magnetospheres and possibly gamma-ray bursts; laboratory pair-plasma production via laser or beam interactions remains an active experimental frontier (Level B–C; src: [D36-B34], [D36-B30]).

### 2.5.6 Laser-plasma acceleration

The same laser technology that drives ICF ignited a second revolution: **laser-wakefield acceleration**, where an intense laser pulse drives a plasma wave whose longitudinal field accelerates electrons to GeV energies in centimeters rather than the kilometers of RF accelerators. The physics — the blowout/wakefield regime, beam loading, dephasing — was consolidated by Esarey, Schroeder, and Leemans (2009) and has produced multi-GeV beams at LOA, BELLA, SPARC_LAB, and FACET-II; the accelerator-application boundary (D45) is respected, with only the plasma-response mechanism treated here (Level A; src: [D36-B33], [D36-B32]). Relativistic-plasma theory — radiation reaction, QED cascades, relativistic transparency — has likewise matured through Pukhov's review (Level A; src: [D36-B34]).

### 2.5.7 Historical controversies and misattributions

Plasma physics's history contains several recurring attribution disputes, catalogued in RECON §10: whether Langmuir or Tonks first derived the plasma frequency (the joint 1928–29 papers are the safe citation); whether ZETA's neutrons were thermonuclear or instability-driven beam-target (the latter, shown within months); whether T-3's confinement times were real (confirmed by 1970–71 Western replication); and the NIF gain-definition confusion (§3.5.8). The Cold War shaped the field asymmetrically — Soviet work (Vlasov, Artsimovich, Budker) was often published in Russian journals with delayed Western recognition — and modern scholarship treats the tokamak's "discovery" as a genuinely international achievement anchored by Kurchatov's 1956 disclosure and T-3's 1968 results (Level A–B; src: [D36-B76], [D36-B77], [D36-B80]).

**Figure 3 (D36-2.4).** Timeline of the controlled-fusion era, 1955–2026. Track A (magnetic confinement): Lawson criterion → ZETA → T-3 → PLT/TFTR → JET D-T → ITER construction → DEMO planning. Track B (inertial confinement): Budker proposal → Nuckolls → Shiva/Nova → OMEGA → NIF ignition (Dec 2022). Track C (alternatives): stellarator revival (HSX/W7-X), spherical tokamaks, RFP/FRC/spheromak, Z machine, IEC. Track D (space): Van Allen belts → IMP/ISEE → WIND/ACE/SOHO → THEMIS → MMS → PSP/Solar Orbiter. Color bands indicate the dominant confinement paradigm of each decade. (Figure to be rendered in Part 13 archive; described here per corpus convention.)

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

## 3.1 Defining the plasma state

### 3.1.1 Quasineutrality: definition, scale, and exceptions

**Quasineutrality** is the condition that the charge densities of the constituent species nearly cancel: Σ_s q_s n_s ≈ 0, equivalently n_e ≈ Σ_i Z_i n_i plus corrections for dust, multiply-charged ions, and relativistic charge asymmetries. It is an *emergent* property enforced by the plasma frequency: any charge imbalance generates an electric field whose restoring dynamics act on the timescale ω_pe⁻¹ (typically femtoseconds to microseconds), far faster than any macroscopic process. Quasineutrality therefore holds on scales larger than the **Debye length** λ_D and fails completely below it — sheaths, double layers, and the fine structure of instabilities all live in the non-neutral boundary layer (Level A; src: [D36-B38], [D36-B39]).

Exceptions are instructive rather than pathological: pure electron plasmas, positron plasmas, and electron–positron pair plasmas are quasineutral only trivially or not at all, yet obey the same collective physics; the non-neutral Penning trap confines a single-species plasma by strong magnetic fields; and double layers are macroscopic charge-separation structures that are internally non-neutral while globally neutral (Level B; src: [D36-B41], [D36-B34]).

### 3.1.2 Debye length: shielding, physical meaning, and limits

The **Debye length**

λ_D = √(ε₀ k_B T_e / (n_e e²))

is the characteristic distance over which a test charge's Coulomb field is screened by the mobile plasma response (Level A; src: [D36-B38], [D36-B39]). Physically, it measures the distance over which electrons can rearrange: within λ_D, the shielding is incomplete and the residual potential falls as a Yukawa function e^(−r/λ_D)/r; beyond a few λ_D, neutrality holds to excellent approximation. The ion Debye length λ_Di = √(ε₀ k_B T_i/(Z²n_i e²)) is the analogous ion scale.

Limits of validity: λ_D requires a Maxwellian (or near-Maxwellian) electron distribution — for strongly non-Maxwellian or strongly coupled plasmas the shielding length differs; λ_D is meaningless below the interparticle spacing (it can exceed the mean spacing in weakly coupled but low-density plasmas, signaling the breakdown of the continuous description); and in magnetized plasmas the shielding is anisotropic on scales below ρ_e (Level A; src: [D36-B39], [D36-B41]).

### 3.1.3 Plasma parameter, Coulomb coupling Γ, and the collective criterion

The **plasma parameter** Λ ≡ (4π/3)nλ_D³ counts the number of particles in a Debye sphere; the requirement Λ ≫ 1 is the quantitative statement that the plasma is collective. The complementary **Coulomb coupling parameter** Γ = e²/(4πε₀ a_w k_B T) with a_w = (3/4πn)^(1/3) measures the ratio of nearest-neighbor Coulomb energy to thermal energy; ideal (weakly coupled) plasmas have Γ ≪ 1, and Γ ≳ 1 defines the strongly coupled regime (§2.5.5) (Level A; src: [D36-B38], [D36-B30]). The two parameters are related but distinct: Λ ≫ 1 is the kinetic-theory criterion for a well-defined Vlasov description, while Γ is the thermodynamic measure of coupling strength (Level A; src: [D36-B39]).

### 3.1.4 Collective behavior: when binary collisions fail

A plasma is collective when the interaction of a particle with the *fields produced by all other particles simultaneously* dominates its interaction with any single particle. The criterion is the ratio of collision frequency to plasma frequency: for fusion-grade plasmas ν_ei/ω_pe ~ 10⁻⁵–10⁻⁴, so a particle undergoes ~10⁴–10⁵ collective oscillations between binary collisions. This is why the **Vlasov equation** — which tracks the smooth distribution function f_s rather than individual trajectories — is the natural zeroth-order description, and why transport, damping, and instability are all collective phenomena rather than binary-collision outcomes (Level A; src: [D36-B39], [D36-B42]).

### 3.1.5 Plasma frequencies: electron and ion

Two characteristic oscillation frequencies organize all wave physics. The **electron plasma frequency**

ω_pe = √(n_e e²/(ε₀ m_e))

is the fastest collective timescale — the oscillation of the electron fluid against the fixed ion background — and sets the upper bound on electrostatic wave frequencies and the skin-depth scale. The **ion plasma frequency** ω_pi = √(Z²n_i e²/(ε₀ m_i)) is the slower analog for the ion fluid; its ratio ω_pe/ω_pi ≈ √(m_i/m_e) ~ 43 for hydrogen (larger for heavier ions) reflects the mass asymmetry that makes electrons the "fast" species in virtually all plasma dynamics (Level A; src: [D36-B38], [D36-B50]).

### 3.1.6 Equilibrium, steady state, and nonequilibrium

Three distinct notions are routinely conflated and must be separated. **Thermodynamic equilibrium** requires the distribution function to be Maxwellian and the fields to satisfy detailed balance — almost never true in laboratory or space plasmas. **Steady state** requires only ∂/∂t = 0 — a tokamak discharge, a glow discharge, or the solar wind are steady or slowly varying while remaining far from equilibrium. **Nonequilibrium** is the generic state: distribution functions are typically anisotropic, drifting, and non-Maxwellian because plasmas are sustained by external heating, driving, or boundary fluxes rather than by thermal contact with a reservoir (Level A; src: [D36-B39], [D36-B42]).

The practical consequence is that plasma theory cannot import equilibrium statistical mechanics wholesale. The Maxwellian is a useful reference state — it diagonalizes the collision operator and gives the transport coefficients their simplest form — but every real plasma is a perturbation of it, and the perturbation is often the interesting part: the tail of the distribution drives Landau damping and runaway electrons, the anisotropy drives mirror and firehose instabilities, and the drift drives currents and dynamo action. Part 4 develops the machinery (distribution functions, moments, perturbation theory) for treating these departures systematically (Level A; src: [D36-B42], [D36-B39]).

## 3.2 Species and distribution functions

### 3.2.1 The species inventory

Plasma species divide by charge sign, mass, and coupling to the fields. **Electrons** are the light, fast, magnetized species that carry most of the current and respond to fields on ω_pe⁻¹ timescales. **Ions** (H⁺, D⁺, T⁺, He²⁺, heavier impurities, and in astrophysical contexts α-particles and heavy ions) are slower, carry most of the mass and momentum, and determine MHD-scale dynamics. **Neutrals** — un-ionized atoms and molecules — dominate low-temperature processing plasmas and the solar chromosphere, and mediate charge exchange, recombination, and radiation. **Dust grains** acquire charges of order 10³–10⁵ e and behave as a third fluid (or kinetic species) in dusty plasmas. **Positrons, muons, pions**, and in extreme environments **relativistic electron–positron pairs** extend the species list; **quarks and gluons** in the quark-gluon plasma represent the extreme limit where the "ions" are confined QCD matter (Level A–B; src: [D36-B28], [D36-B30], [D36-B34]).

### 3.2.2 Distribution functions: Maxwellian, bi-Maxwellian, kappa, relativistic

The one-particle distribution f_s(**r**, **v**, t) is the fundamental kinetic object. The **Maxwellian**

f_M = n (m/2πk_BT)^(3/2) exp(−mv²/2k_BT)

is the equilibrium solution of the collisionless Vlasov equation only when fields vanish or are uniform; real plasmas depart from it. **Bi-Maxwellian** distributions — separate temperatures T_⊥ and T_∥ relative to **B** — are the default in magnetized plasmas and drive anisotropy instabilities. **Kappa distributions** f ∝ (1 + v²/κv_th²)^(−κ−1) have power-law tails that fit space-plasma data far better than Maxwellians and are now standard in magnetospheric and solar-wind modeling. **Relativistic** (Jüttner) distributions apply when k_BT ≳ 0.1 m_ec² (~511 keV for electrons), relevant to pair plasmas and relativistic laser plasmas (Level A; src: [D36-B42], [D36-B43], [D36-B52]).

### 3.2.3 Temperature definitions

Because distribution functions are rarely Maxwellian, "temperature" is a *defined* quantity, not a measured one. The parallel and perpendicular temperatures T_∥, T_⊥ are defined by fitting the distribution along and across **B**; the drift-frame temperature subtracts bulk-flow energy; and for non-Maxwellian distributions the concept is ambiguous — different moment definitions (mean energy, most-probable speed, tail slope) yield different "temperatures," a source of systematic error in diagnostics (Level A; src: [D36-B39], [D36-B53]).

### 3.2.4 The pressure tensor

The scalar pressure p = n k_B T is the isotropic approximation. The full **pressure tensor** P_ij = m ∫(v_i − u_i)(v_j − u_j) f d³v has distinct parallel and perpendicular components in a magnetized plasma and a gyrotropic form P = p_⊥ I + (p_∥ − p_⊥) **bb**; its divergence enters the momentum equation and its anisotropy drives mirror, firehose, and CGL closures (§5.3, §6.3.3) (Level A; src: [D36-B39], [D36-B55]).

### 3.2.5 Drift velocities and the diamagnetic drift

The bulk velocity **u**_s of each species differs from the single-fluid **E**×**B** drift because of pressure gradients: the diamagnetic drift **v**_D = **B**×∇p/(qnB²) and the polarization drift **v**_p = (m/qn) ∂**j**/∂t are essential for understanding currents, charge separation, and the difference between electron and ion flows in a magnetized plasma (Level A; src: [D36-B45], [D36-B48]).

## 3.3 Fields and currents

### 3.3.1 Self-consistent fields

In a plasma, **E** and **B** are not external prescriptions but are generated by the charge and current distributions of the plasma itself through Maxwell's equations — the self-consistency that makes the Vlasov–Maxwell system integro-differential and the closure problem central (§6.1). Quasineutrality is enforced dynamically, not imposed: the displacement current and the ∇·**E** = ρ/ε₀ constraint are satisfied only approximately, with the residual charge density determining the electrostatic potential through Poisson's equation (Level A; src: [D36-B39], [D36-B5]).

### 3.3.2 The current decomposition

The total current **j** = Σ_s q_s ∫**v** f_s d³v decomposes into **conduction current** (relative drift of species), **magnetization current** ∇×**M** (bound currents from gyromotion), **polarization current** ∂**P**/∂t (bound currents from polarization drift), and **displacement current** ε₀∂**E**/∂t. The magnetization/polarization decomposition is what allows the MHD momentum equation to be written in the clean form ρ d**u**/dt = **j**×**B** − ∇p while hiding the microscopic current structure — a closure whose validity conditions are the subject of §3.4 (Level A; src: [D36-B47], [D36-B39]).

### 3.3.3 Frozen-in flux

In ideal MHD (infinite conductivity, ω ≪ Ω_ci, scale ≫ ion skin depth), the induction equation reduces to ∂**B**/∂t = ∇×(**u**×**B**), which is equivalent to the statement that magnetic flux through any comoving surface is constant — the **Alfvén frozen-in theorem**. Flux freezing is the organizing principle of ideal-MHD plasma dynamics: it explains why magnetic field lines are dragged with the flow, why magnetic tension resists bending, and why magnetic topology is conserved. Its limits are equally important: finite resistivity (Sweet–Parker reconnection), Hall physics (ion–electron decoupling), and kinetic effects all break frozen-in flux — reconnection *is* the violation of this theorem (Level A; src: [D36-B3], [D36-B47], [D36-B15]).

### 3.3.4 Field-line topology

Magnetic field lines in a plasma divide space into **closed** regions (field lines return to themselves, as in tokamak cores and planetary dipoles), **open** regions (field lines connect to infinity or boundaries, as in the magnetotail lobes and the solar wind), and **stochastic** regions (chaotic field-line wandering from overlapping magnetic islands). The topology determines confinement: closed field lines trap particles, open ones allow escape, and stochastic regions produce anomalous transport. Magnetic null points and separators are the topological defects where reconnection occurs (Level A; src: [D36-B41], [D36-B65]).

### 3.3.5 Magnetic coordinates

In toroidal confinement devices the natural coordinate system is **magnetic coordinates** (ψ, θ, ζ) where ψ is the poloidal flux labeling nested flux surfaces, and θ, ζ are poloidal and toroidal angles chosen so field lines are straight — **Boozer coordinates** (straightening **B**) and **Hamada coordinates** (straightening both **B** and current) are the standard choices. These coordinates reduce MHD equilibrium to the Grad–Shafranov equation and transport to flux-surface averages — the mathematical foundation of Part 4 (§4.1.3) and Part 6 (§6.4.1) (Level A; src: [D36-B46], [D36-B48]).

## 3.4 Lengths, times, and dimensionless parameters

### 3.4.1 Characteristic lengths

The spatial hierarchy of a magnetized plasma runs from the electron gyroradius ρ_e = v_te/Ω_ce through the ion gyroradius ρ_i, the electron and ion inertial (skin) lengths d_e = c/ω_pe and d_i = c/ω_pi, the Debye length λ_D, the collisional mean free path λ_mfp, to the system size L. Ordering these scales is the first step in choosing a model: MHD requires L ≫ d_i ≫ ρ_i; kinetic theory is needed when L ~ ρ_i or λ_mfp ~ L; and the sheath requires resolving λ_D at the boundary (Level A; src: [D36-B39], [D36-B41]).

### 3.4.2 Characteristic speeds

The thermal speeds v_te = √(k_BT_e/m_e) and v_ti = √(k_BT_i/m_i) set the kinetic scales; the **Alfvén speed** v_A = B/√(μ₀ρ) is the MHD propagation speed of transverse waves along the field; the **ion acoustic speed** c_s = √(k_B(T_e + T_i)/m_i) governs electrostatic ion waves (the electron temperature enters because electrons provide the pressure that expels ions from the wave potential); the electron thermal speed v_te sets the electron response time and the electron–ion equilibration rate; and the sound speeds of MHD — fast and slow magnetosonic — are the eigenvalues of the compressional mode dispersion relation, lying between c_s and v_A in the low-β limit. The ratio v_A/c_s ≈ √(m_i/m_e)·(T_e/T_i)^(1/2)/β^(1/2) connects the MHD and kinetic descriptions: in a low-β tokamak core v_A exceeds c_s by more than an order of magnitude, while in the solar wind the two are comparable (Level A; src: [D36-B39], [D36-B50]).

### 3.4.3 Plasma beta

The **plasma beta** β = p/(B²/2μ₀) = 2μ₀p/B² is the ratio of thermal to magnetic pressure — the single most important dimensionless parameter in magnetized plasma physics. β ≪ 1 (typical tokamak cores, β ~ 1–5%) means the magnetic field dominates and MHD is a good approximation; β ~ 1 (solar wind, magnetosheath, high-β spherical tokamaks) means pressure and field compete and compressional dynamics matter; β ≫ 1 (unmagnetized or weakly magnetized plasmas) is the hydrodynamic limit (Level A; src: [D36-B39], [D36-B48]).

### 3.4.4 Collisionality regimes

The ratio ωτ — wave frequency to collision frequency — classifies plasma response. **Collisionless** (ωτ ≫ 1) describes fusion cores, space plasmas, and most laboratory plasmas: the Vlasov equation applies and damping is Landau-type. **Collisional** (ωτ ≪ 1) describes dense processing plasmas and some stellar interiors: the Boltzmann equation and fluid closures apply. **Intermediate** (ωτ ~ 1) is the hardest regime, requiring the full Fokker–Planck equation (Level A; src: [D36-B42], [D36-B39]).

### 3.4.5 Mach numbers and the dimensionless catalog

The sonic Mach number M = u/c_s, the Alfvénic Mach number M_A = u/v_A, the Lundquist number S = μ₀Lv_A/η (the magnetic Reynolds number, controlling reconnection rates), the Reynolds number Re = ρuL/μ, and the plasma parameter Λ complete the dimensionless inventory. Every "plasma is magnetized" statement is shorthand for ρ_i ≪ L; every "MHD is valid" is shorthand for ω ≪ Ω_ci and S ≫ 1 (Level A; src: [D36-B39], [D36-B47]).

### 3.4.6 Worked example: characteristic scales of a JET-like tokamak core

To make the hierarchy concrete, evaluate the characteristic scales for a typical JET H-mode core plasma: n_e = n_i = 5×10¹⁹ m⁻³ (deuterium, m_i = 3.345×10⁻²⁷ kg), T_e = T_i = 3 keV = 4.806×10⁻¹⁶ J, B = 3.0 T. (Parameter choice representative of JET H-mode operation; Level B; src: [D36-B20], [D36-B48].)

**Length scales:**
- Ion gyroradius ρ_i = √(m_i k_BT_i)/(eB) = √(3.345e-27 × 4.806e-16)/(1.602e-19 × 3.0) = √(1.608e-42)/4.806e-19 = 1.268e-21/4.806e-19 ≈ **2.6 mm**.
- Ion skin depth d_i = c/ω_pi, with ω_pi = √(n_i e²/(ε₀m_i)) = √(5e19 × 2.567e-38/(8.854e-12 × 3.345e-27)) = √(1.283e-18/2.961e-38) = √(4.333e19) ≈ 6.58e9 rad/s, so d_i ≈ 3.00e8/6.58e9 ≈ **4.6 cm**.
- Debye length λ_D = √(ε₀k_BT_e/(n_e e²)) = √(8.854e-12 × 4.806e-16/(5e19 × 2.567e-38)) = √(4.255e-27/1.283e-18) = √(3.316e-9) ≈ **5.8×10⁻⁵ m ≈ 58 µm**.

**Speed and frequency scales:**
- Alfvén speed v_A = B/√(μ₀n_im_i) = 3.0/√(1.2566e-6 × 5e19 × 3.345e-27) = 3.0/√(2.102e-13) = 3.0/4.585e-7 ≈ **6.5×10⁶ m/s**.
- Ion sound speed c_s = √(k_B(T_e+T_i)/m_i) = √(9.612e-16/3.345e-27) ≈ √(2.874e11) ≈ **5.4×10⁵ m/s**.
- Electron plasma frequency f_pe = ω_pe/2π with ω_pe = √(n_ee²/(ε₀m_e)) ≈ 4.0e11 rad/s → f_pe ≈ **64 GHz**.

**Dimensionless parameters:**
- β = 2μ₀p/B² with p = n_e k_B(T_e+T_i) = 5e19 × 9.612e-16 ≈ 4.81e4 Pa → β = 2(1.2566e-6)(4.81e4)/9 ≈ **1.3×10⁻² ≈ 1.3%**.
- gyroradius ordering: ρ_e ~ ρ_i/√(m_i/m_e) ~ 2.6mm/43 ≈ 60 µm ≪ ρ_i ≪ d_i ≪ L (~1 m minor radius): MHD ordering satisfied for L-scale dynamics.

**Unit checks:** ρ_i: √(kg·J)/(C·T) = √(kg²·m²/s²)/(C·kg/(C·s)) = m ✓; d_i = c/ω_pi has units m·s⁻¹·s = m ✓; β dimensionless ✓; v_A: T·√(m³/(H·m⁻¹·kg)) = T·m/s·(1/√(H/m)) ... verified: B/√(μ₀ρ) has units (kg/(C·s))/(√(kg·m⁻¹·s⁻²·kg·m⁻³)) = (kg/(C·s))/(kg·m⁻²·s⁻¹) = m/s ✓.

The ordering ρ_e ≪ ρ_i ≪ d_i ≪ λ_D ≪ L (with λ_D ~ 58 µm between ρ_e and ρ_i here, interestingly — a reminder that λ_D and ρ_e are different scales) shows why tokamak core physics is MHD at the device scale, two-fluid at the d_i scale (reconnection, sawteeth), and kinetic at ρ_i and below (turbulence, transport). This is the quantitative basis for the model hierarchy of Part 6.

**Figure 4 (D36-3.4).** Plasma parameter-space map. Axes: temperature T (vertical, 10⁻⁶ eV to 10¹² eV) versus number density n (horizontal, 10⁶ to 10³⁰ m⁻³). Regions: ideal classical plasma (Γ<1, Λ≫1) occupying the center; strongly coupled plasma (Γ>1) at high n/low T (ultracold plasmas, dense laser plasmas); degenerate/quantum plasma where nλ_dB³ ≳ 1 (white dwarfs, ICF compressed fuel); relativistic plasma where kT ≳ 0.1 m_ec² (pulsar magnetospheres, QGP); and the vacuum/no-plasma region where Λ<1. Representative points marked: tokamak core, solar wind, interstellar medium, ITER compressed fuel, QGP at RHIC/LHC. (Figure to be rendered in Part 13 archive; described here per corpus convention.)

## 3.5 Terminology and misconception catalog

The following entries fix the working vocabulary of the discipline and catalog the most persistent confusions. They are stated as definitional corrections, not pedagogical asides — each has generated real errors in the literature.

### 3.5.1 "Plasma" vs "ionized gas" vs "conducting gas"

An **ionized gas** is any gas with free charges; a **plasma** is an ionized gas whose collective behavior dominates — the distinction is the plasma parameter Λ and the collisionality, not the ionization fraction. A fully ionized gas at very low density (Λ < 1) is not a plasma; a partially ionized gas at high density (glow discharge, chromosphere) can be. "Conducting gas" is a weaker claim — any ionized gas conducts somewhat — and should not be used as a synonym for plasma (Level A; src: [D36-B38], [D36-B41]).

### 3.5.2 Debye shielding vs quasineutrality

**Debye shielding** is the *mechanism* by which quasineutrality is enforced: mobile charges rearrange to screen a test charge over λ_D. **Quasineutrality** is the *result*: net charge density ≈ 0 on scales ≫ λ_D. The two are not interchangeable — quasineutrality can hold without Debye shielding (e.g., in a uniform background), and Debye shielding operates precisely where quasineutrality fails (the sheath, double layers). Conflating them leads to the error of assuming exact charge neutrality in boundary regions where it is explicitly violated (Level A; src: [D36-B39]).

### 3.5.3 Alfvén wave vs magnetosonic vs whistler vs Bernstein

These wave modes are distinct branches of the magnetized-plasma dispersion relation and are routinely confused:

- **Alfvén wave**: transverse, incompressible, ω = k_∥v_A — magnetic tension restoring force, field lines oscillate like strings.
- **Magnetosonic waves** (fast and slow): compressional, involve both magnetic pressure and plasma pressure — fast is isotropic-like, slow is acoustic-like guided by field lines.
- **Whistler wave**: right-hand circularly polarized electron wave, ω < Ω_ce, dispersive (∝ √k) — the mode responsible for chorus radiation and helicon sources.
- **Bernstein mode**: electrostatic electron cyclotron harmonic wave, ω ≈ nΩ_ce, purely kinetic — no MHD analog.

The confusion matters because each has different damping, different excitation mechanism, and different observational signature; treating "Alfvén wave" as a generic label for all low-frequency electromagnetic fluctuations is a category error (Level A; src: [D36-B50], [D36-B9]).

### 3.5.4 Tokamak vs stellarator vs RFP vs spheromak vs FRC

These toroidal confinement concepts differ in the *source* of the confining field and the topology of the magnetic surfaces:

- **Tokamak**: toroidal field from external coils + poloidal field from plasma current; nested toroidal flux surfaces; axisymmetric.
- **Stellarator**: all field from external helical coils; no net plasma current; nested surfaces; intrinsically steady-state.
- **RFP**: poloidal field dominates, toroidal field reverses at edge; single helical dynamo; high-β.
- **Spheromak**: relaxed Taylor state; poloidal and toroidal fields comparable; self-organized.
- **FRC**: no toroidal field at all; closed poloidal field only; compact torus.

The distinctions are not semantic — they determine the transport mechanism (neoclassical vs anomalous), the stability boundary (kink vs ballooning vs interchange), and the engineering feasibility (coils vs current drive) (Level A; src: [D36-B48], [D36-B46]).

### 3.5.5 Z-pinch vs theta-pinch vs screw pinch

- **Z-pinch**: axial current → azimuthal B → radial confinement; prone to kink/sausage instabilities.
- **Theta-pinch**: axial B (from external coils) → azimuthal current → radial confinement; MHD-stable but end-loss dominated.
- **Screw pinch**: both axial current and axial B — the tokamak is a screw pinch with a strong toroidal field and a safety factor q ≫ 1.

The geometric difference (which field is "pinched" and which provides stability) is the entire physics; the names refer to the direction of the *current*, not the confinement mechanism (Level A; src: [D36-B25], [D36-B6]).

### 3.5.6 Direct vs indirect drive; hohlraum vs capsule drive

In ICF, **direct drive** illuminates the fuel capsule with laser beams directly; **indirect drive** converts laser energy to x-rays in a high-Z **hohlraum** that then compresses the capsule. The distinction is not cosmetic: indirect drive decouples laser–plasma instabilities from implosion symmetry at the cost of hohlraum efficiency (~10–15% x-ray conversion); direct drive is more efficient but more susceptible to imprint and symmetry errors. NIF uses indirect drive; OMEGA uses direct drive (Level A; src: [D36-B63], [D36-B22]).

### 3.5.7 Magnetic mirror vs tokamak vs stellarator confinement

**Magnetic mirrors** confine plasma between converging field lines — open-ended, with loss cones for particles with small pitch angles. **Tokamaks** and **stellarators** confine on closed toroidal flux surfaces — no end losses but with drift and ripple losses. The distinction is topological: mirrors are *open* confinement (like a bottle), tokamaks/stellarators are *closed* (like a torus). Mirror machines (GAMMA 10, GDT) remain scientifically productive but are not reactor candidates because end losses cannot be fully eliminated (Level A; src: [D36-B45], [D36-B66]).

### 3.5.8 Common misconceptions catalog

The following errors recur across the literature and must be actively avoided:

- **"Plasma is the fourth state of matter"**: misleading — plasma is defined by collective interaction, not by position in a temperature/pressure phase diagram; it can coexist with solid, liquid, or gas phases (Level A; src: [D36-B38]).
- **Landau damping = collisional damping**: Landau damping is collisionless phase-mixing; it occurs with zero collisions and is not a dissipative process in the usual sense — energy goes to particles that free-stream away (Level A; src: [D36-B7], [D36-B42]).
- **"MHD is always valid"**: MHD requires ω ≪ Ω_ci, kρ_i ≪ 1, and collisionality in the fluid regime; it fails for reconnection, kinetic instabilities, and electron-scale dynamics (Level A; src: [D36-B39], [D36-B47]).
- **Gain definitions**: Q = fusion power / heating power; scientific gain ≠ engineering gain ≠ target gain; NIF's 2022 result was *target* gain > 1 — fusion energy exceeding laser energy delivered to the capsule — not plant gain, which remains ≪ 1 (Level A; src: [D36-B21], [D36-B11]).
- **Lawson criterion variants**: nτT (density × confinement time × temperature) vs nTτ (same thing, different ordering) vs Q (gain ratio) vs triple product — these are distinct figures of merit with different units and meanings (Level A; src: [D36-B11]).
- **"Frozen-in flux is absolute"**: ideal MHD flux freezing breaks down wherever resistivity, Hall physics, or kinetic effects matter — which is precisely where reconnection, dynamo action, and anomalous transport occur (Level A; src: [D36-B47], [D36-B15]).
- **Λ vs Γ confusion**: Λ = nλ_D³ (number in Debye sphere, ≫1 for ideal plasma) and Γ = e²/(4πε₀a_wk_BT) (coupling parameter, ≪1 for ideal plasma) are *inverse* measures of ideality; they are not interchangeable (Level A; src: [D36-B38], [D36-B30]).
- **"Quasineutrality means n_e = n_i exactly"**: quasineutrality is an approximation valid on scales ≫ λ_D; exact neutrality never holds microscopically and is explicitly violated in sheaths and double layers (Level A; src: [D36-B39]).
- **Z-pinch vs theta-pinch**: see §3.5.5 — the names refer to current direction, not confinement topology (Level A).
- **FRC vs spheromak**: see §3.5.4 — FRC has no toroidal field; spheromak has comparable poloidal and toroidal fields (Level A; src: [D36-B46]).
- **"Plasma frequency" is a single number**: ω_pe and ω_pi are species-specific; in a multi-ion plasma each ion species has its own ω_pi, and the relevant frequency for a given wave is the one matching the species that carries the dynamics (Level A; src: [D36-B39]).
- **"Temperature" of a non-Maxwellian plasma**: T is defined by a moment fit, not measured directly; different definitions give different answers for kappa or bi-Maxwellian distributions, and diagnostic temperatures are convention-dependent (Level A; src: [D36-B53]).
- **Alfvén speed vs sound speed**: v_A = B/√(μ₀ρ) is the magnetic tension speed; c_s = √(γp/ρ) is the pressure speed; they are not interchangeable and their ratio determines whether compressional or shear dynamics dominate (Level A; src: [D36-B50]).

---

## SESSION CONTINUITY RECORD — Installment 02

**Document:** PHYS-D36 · **Installment:** 02 · **Status at close:** Part 1 COMPLETE; Part 2 COMPLETE (§§2.1–2.5); Part 3 COMPLETE (§§3.1–3.5).

**What is done:** Metadata header; Part 2 §§2.4.7–2.4.11 (PLT/TFTR/JET/JT-60/ASDEX/C-Mod; ITER history/status/DEMO; ICF Budker→NIF; alternative confinement RFP/FRC/spheromak/Z/MIF/IEC; industrial plasma processing) and §§2.5.1–2.5.7 (W7-X/HSX/stellarator revival; spherical tokamaks; NIF ignition; PSP/MMS/Solar Orbiter; dusty/ultracold/pair plasmas; laser-plasma acceleration; historical controversies); Part 3 §§3.1–3.5 complete (defining plasma state; species and distributions; fields and currents; lengths/times/dimensionless parameters with worked JET-core example and parameter-space figure; terminology/misconception catalog §§3.5.1–3.5.8).

**What Installment 03 must cover, in order:**
1. Part 4 Mathematical Foundations (§§4.1–4.5, ~9,000 words): vector/tensor calculus in curvilinear coordinates (4.1.1–4.1.3); ODE/PDE classification and ordering schemes (4.2.1–4.2.4); Fourier/Laplace transforms, dispersion-relation formalism, Bessel functions for gyro-motion, WKB (4.3.1–4.3.4); distribution-function mathematics — Liouville theorem, linearization, plasma dispersion function Z(ζ), Fokker–Planck and collision operators, quasilinear diffusion (4.4.1–4.4.6); numerical methods — PIC fundamentals/Boris push/field solvers, fluid/MHD codes, gyrokinetic formulation math, asymptotic matching, Monte Carlo collisions (4.5.1–4.5.5).
2. Per the plan, Part 4 is the largest mathematical-development installment; prioritize derivations over survey prose. All equations need symbols, units, and validity domains stated.

**Citation keys used in this installment:** B3, B5, B6, B7, B9, B11, B12, B15, B20, B21, B22, B23, B24, B25, B28, B30, B31, B32, B33, B34, B38, B39, B41, B42, B43, B45, B46, B47, B48, B50, B53, B55, B57, B63, B65, B66, B74, B76, B77, B78, B80. **Note:** B72 (ITER Technical Basis) was planned but B23 (ITER Physics Basis) covers the physics-basis claims; B72 may be used for machine-parameter claims if needed. Tier-4 sources B76–B80 used only for historical/institutional claims (Soviet program, Geneva conferences, Spitzer stellarator history, ZETA reports, ICF memoranda). B71 (NRL Formulary) deliberately avoided — all parameter formulas cited to textbooks B38/B39/B41/B50 instead.

**Continuity constraints:** SI units throughout; eV↔K conversion stated in Inst-01 §1.1.5 and reused; evidence tags Level A–E inline; worked example uses CODATA-exact constants with explicit unit checks; actual word count measured via `wc -w` and recorded in header and `00_metadata.json`. Part 2 is now COMPLETE — `parts_completed` becomes [1,2,3]; `parts_pending` reduces to [4–15].

**NEXT GENERATION TASK:** Write `treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-03.md` covering Part 4 Mathematical Foundations per the list above; then update `00_metadata.json` (actual_words cumulative, sections_completed, parts_completed).
