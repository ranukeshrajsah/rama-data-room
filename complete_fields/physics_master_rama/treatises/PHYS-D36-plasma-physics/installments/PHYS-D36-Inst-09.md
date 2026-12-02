---
title: "PHYSICS DOMAIN 36 — PLASMA PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-09.md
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
actual_word_count: "7,792 (this installment; measured via `wc -w`)"
completion_status: "IN PROGRESS — Installments 1–9 of 10 (see SESSION CONTINUITY RECORD)"
academic_level: "Graduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Full Parts 1–9 of this treatise (Vlasov/MHD equations, model hierarchy,"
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
ACTUAL WORD COUNT:      7,792 (this installment; measured via `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installments 1–9 of 10 (see SESSION CONTINUITY RECORD)
ACADEMIC LEVEL:         Graduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Full Parts 1–9 of this treatise (Vlasov/MHD equations, model hierarchy,
                        instabilities, confinement phenomena, fusion physics, space plasmas,
                        diagnostics, applications)
PRIMARY SUBJECTS:       Advanced kinetic and wave topics (gyrokinetic turbulence, edge pedestal,
                        energetic particles, RF heating); advanced confinement (steady-state
                        scenarios, disruption mitigation, stellarator optimization, high-beta,
                        divertor power handling); collisionless/turbulent reconnection; extreme
                        and quantum plasmas (UCNP, dusty, pair, relativistic, QGP boundary);
                        cross-domain comparative analysis
RELATED DOMAINS:        PHYS-D03 (math), D07 (stat mech), D08 (fluids), D11 (EM), D16 (SR),
                        D20 (QM), D31–35 (astrophysics), D37 (geophysics), D39/D22 (QGP/particle),
                        D42 (computational), D45 (accelerators), D49 (nonlinear dynamics),
                        D50 (complex systems)
MATHEMATICAL REQUIREMENTS: Gyrokinetic ordering and zonal-flow physics; peeling-ballooning
                           boundary stability; energetic-particle resonance conditions;
                           Hall/two-fluid reconnection scaling; Yukawa potential and strong-
                           coupling parameter; relativistic pair-plasma dispersion
EXPERIMENTAL REQUIREMENTS: DIII-D/ASDEX-U/JET/EAST/KSTAR/NSTX-U/MAST-U confinement records;
                           W7-X optimization results; NIF/MMS/PSP observational constraints;
                           PK-4/UCNP laboratory measurements
PRIMARY SOURCES:        Loureiro et al. (2007); Lazarian et al. (1999); Kowal et al. (2009);
                        Shibata & Tanuma (2001); Klinger et al. (2019); Troyon et al. (1984);
                        Wagner et al. (1982); ITER Physics Basis (1999); Burch et al. (2016);
                        Killian et al. (2007); Mendis & Rosenberg (1994); Pukhov (2021);
                        Goldreich & Sridhar (1995); Shakura & Sunyaev (1973)
SECONDARY SOURCES:      Krall & Trivelpiece; Chen; Boyd & Sanderson; Gurnett & Bhattacharjee;
                        Fitzpatrick; Nicholson; Stix; Bittencourt; Bellan; Hutchinson;
                        Hazeltine & Waelbroeck; Hasegawa; Kulsrud; Spitzer; Shkarofsky;
                        Dendy; Swanson; Biskamp; Freidberg; Wesson; Mikhailovskii; Lindl;
                        Atzeni & Meyer-ter-Vehn; Stacey; Kivelson & Russell; Aschwanden;
                        Prölss; Treumann & Baumjohann; Kulsrud
KNOWN LIMITATIONS:      Part 10 is the advanced/specialist layer — each subsection surveys a
                        research frontier at review depth; facility records and mission results
                        are representative of the 2026-11-24 literature cutoff; commercial-fusion
                        and ISRU-adjacent claims retain Level C–D flags from Part 9; the QGP and
                        relativistic-pair subsections are boundary-note treatments deferring to
                        D39/D22 and D34. Part 11 comparative analysis is intentionally concise
                        (per TOC ~1,500 words) — detailed cross-domain physics lives in the
                        authoritative treatises cited.
NEXT INSTALLMENT:       PHYS-D36-Inst-10.md (Parts 12–15: open problems, reference archive,
                        critical synthesis, formal bibliography)
```

**Installment:** 09 · **Parts covered:** Part 10 Advanced & Specialized Topics (§§10.1–10.4, complete) and Part 11 Comparative Analysis (§§11.1–11.8, complete) · **Evidence classification:** claims carry Level A–E epistemic tags with `[D36-Bnn]` source keys per `plan/BIBLIOGRAPHY.md` and standards addendum S2.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS

Parts 6–7 established the model hierarchy and the standard phenomena inventory; Part 8–9 turned that physics into measurement and technology. Part 10 moves into the research frontier — the places where the standard descriptions are being actively extended or where the limiting physics is still being resolved. The subsections follow the TOC allocation: advanced kinetic and wave topics (§10.1), advanced confinement topics (§10.2), advanced space and astrophysical plasma (§10.3), and quantum/extreme plasma (§10.4). Throughout, the governing convention of Parts 4–7 holds: a "reduced" model is only as honest as its ordering assumptions, and every frontier claim here is labeled with its evidential status because much of this material sits at Level B–D rather than Level A (Level A for established theory; Level B for well-supported models; Level C–D for restricted-domain or partial-evidence claims; src: standards S2).

## 10.1 Advanced kinetic and wave topics

### 10.1.1 Kinetic MHD and two-fluid effects in reconnection

Ideal single-fluid MHD fails at reconnection sites because the current sheet thickness collapses to scales below the ion gyroradius — precisely where ion and electron motion decouple (Level A for the ordering argument; src: [D36-B35], [D36-B42], [D36-B70]). The two-fluid description restores the physics: the generalized Ohm's law of Part 5 acquires the Hall term **E** + **u**×**B** = **j**/σ + (1/en_e)(**j**×**B** − ∇p_e), and the Hall term — of order (ω_ci/ω)·(j/ne) — dominates once the layer thins below the ion inertial length d_i = c/ω_pi (Level A; src: [D36-B42], [D36-B47]). In the resulting **two-scale structure**, ions are demagnetized and decouple from the field lines while electrons remain frozen-in down to the electron scale d_e = d_i/√(m_i/m_e) ≈ d_i/43; the out-of-plane (Hall) magnetic field quadrupole and the ion-scale decoupling are the defining observables, first confirmed in the MRX laboratory device and later directly resolved by the Magnetospheric Multiscale (MMS) mission in Earth's magnetopause and magnetotail (Level A for the physics and the MMS measurements; src: [D36-B31], [D36-B35], [D36-B43]).

The electron diffusion region — the innermost layer at the X-line where electron inertia and pressure-tensor terms balance — remains partially understood: its thickness is set by electron-scale physics (d_e or the electron skin depth), its structure is sensitive to guide-field strength and plasma β, and whether it is laminar, oscillatory, or turbulent depends on parameters that are only now being mapped by MMS's four-spacecraft formation flying (Level B; src: [D36-B31]). Kinetic-MHD hybrid descriptions — where ions are treated as a fluid but electrons kinetically, or vice versa — are the practical computational bridge; gyrokinetic and fully kinetic simulations remain too expensive for device-scale reconnection except in reduced geometry (Level A for the hierarchy; src: [D36-B42]).

### 10.1.2 Gyrokinetic turbulence: ITG/TEM nonlinear saturation, zonal flows

The microinstabilities of §7.3.4 — ion-temperature-gradient (ITG), trapped-electron-mode (TEM), and electron-temperature-gradient (ETG) modes — are the leading candidate explanation for the anomalous transport that dominates magnetic-confinement energy loss (Level A for their linear instability; Level B for their dominant role in core transport; src: [D36-B48], [D36-B55], [D36-B57]). In the nonlinear regime, the turbulence does not simply grow until it disrupts the plasma: it **saturates** through a combination of (i) zonal-flow generation — axisymmetric, radially varying E×B flows that shear apart the turbulent eddies — and (ii) profile self-organization, where the turbulence flattens the gradients that drive it (Level B; src: [D36-B42], [D36-B55]).

The **zonal-flow** mechanism is the modern understanding of transport regulation: ITG/TEM turbulence nonlinearly drives axisymmetric radial electric-field fluctuations — zonal flows with zero frequency and finite radial wavenumber — through Reynolds-stress and modulation-type couplings. These flows impose an E×B shearing rate ω_E×B = (r/q)(∂/∂r)(qΦ″/B) that decorrelates the turbulent eddies when ω_E×B exceeds the linear growth rate γ; the resulting Dimits-shift-like regime transition — transport suppressed until a critical gradient is exceeded — is observed in gyrokinetic simulations and is consistent with the stiff transport profiles seen on tokamaks (Level B; src: [D36-B42], [D36-B55], [D36-B57]). Whether zonal flows are the *primary* saturation mechanism, or whether profile relaxation and avalanching transport play comparable roles, is an active research question — gyrokinetic simulations predict transport levels within factors of ~2 of experiment, which is remarkable given the absence of fitting but leaves room for missing physics (collision operators, electromagnetic effects, energetic particles) (Level B; src: [D36-B42], [D36-B98]).

The frontier questions in gyrokinetic turbulence are the ones previewed in Part 12: the transition from gyrokinetic to fluid-like saturation at high β (electromagnetic microinstabilities — kinetic ballooning, micro-tearing — become competitive), the role of global (device-scale) modes in setting the transport boundary, and the validation of gyrokinetic predictions against integrated tokamak scenarios where multiple instabilities coexist (Level B–C; src: [D36-B42], [D36-B48]).

### 10.1.3 Edge pedestal physics; ELM dynamics; peeling-ballooning boundary

The **edge transport barrier** — the steep pressure and density pedestal that forms spontaneously at the plasma edge in H-mode — is simultaneously the largest single contributor to fusion performance (higher pedestal → higher core temperature via confinement scaling) and the source of its most dangerous instability: the **ELM** (edge-localized mode) of §7.3.5 (Level A for the phenomenology; src: [D36-B82], [D36-B48]). The pedestal is not a passive structure but a self-organized critical state: heating and fueling drive the pedestal pressure upward until it reaches the **peeling–ballooning boundary** — the stability limit set by the competition between the peeling drive (current-driven, ∝ edge current density) and the ballooning drive (pressure-driven, ∝ pressure gradient) — at which point an ELM is triggered, the pedestal collapses partially, and the cycle repeats (Level A for the peeling-ballooning model; Level B for its predictive success; src: [D36-B82], [D36-B26], [D36-B48]).

ELM dynamics divide into types: **Type-I** ELMs are large, slow (~ms), and damaging — they deposit heat and particles onto divertor surfaces at levels that would damage ITER's tungsten divertor; **Type-II** and **Type-III** ELMs are smaller and more frequent; and **ELMy H-mode** vs **small-ELM** regimes represent different operating points on the pedestal stability boundary (Level A for the taxonomy; src: [D36-B82], [D36-B46]). The mitigation strategies — resonant magnetic perturbations (RMPs) from external coils that break the edge magnetic symmetry and suppress ELMs, pellet pacing that triggers small ELMs deliberately, and QH-mode (quiescent H-mode) with edge harmonic oscillations — are engineering solutions to a physics problem whose complete description requires the coupled peeling-ballooning + kinetic + electromagnetic treatment that is still being developed (Level B for mitigation efficacy on existing devices; Level C for ITER extrapolation; src: [D36-B46], [D36-B95]).

### 10.1.4 Energetic particle physics: fishbones, Alfvén eigenmodes, fast-ion transport

The **energetic particles** — fusion alphas, NBI-injected ions, and ICRH-accelerated ions — carry a significant fraction of the plasma energy and, because their orbits are large compared to thermal ions, they couple to a different spectrum of modes than the bulk plasma (Level A for the physics; src: [D36-B46], [D36-B48]). The **fishbone instability** — an internal kink mode destabilized by the precession of trapped energetic ions — produces characteristic sawtooth-periodic bursts; the **Alfvén eigenmodes** (TAE, EPM — toroidal and elliptic Alfvén eigenmodes, plus the energetic-particle modes of §7.3.8) are shear-Alfvén waves whose frequency falls in the gaps of the Alfvén continuum and which can be destabilized by the free energy in the fast-ion distribution; and the resulting **fast-ion transport** — anomalous diffusion of energetic particles driven by the modes they excite — can redistribute or lose a substantial fraction of the alpha-particle heating before it thermalizes (Level B; src: [D36-B46], [D36-B48], [D36-B57]).

This is a critical issue for burning plasmas: in ITER and beyond, the alpha particles produced by D–T fusion carry 3.5 MeV each and must deposit their energy in the core to sustain ignition; if Alfvén-eigenmode-driven transport expels them too efficiently, the self-heating fails. The energetic-particle problem is therefore not a perturbation but a first-order design constraint — it couples to the wave-particle resonance condition ω = nω_bounce + lω_precession + mω_toroidal, requiring kinetic treatment of the fast-ion distribution function alongside the MHD equilibrium (Level B; src: [D36-B46], [D36-B48]).

### 10.1.5 RF heating and current drive: ICRH, ECRH, LHCD, ECH

**Radio-frequency heating** deposits energy in the plasma through wave–particle resonance at frequencies matching the cyclotron harmonics of the species to be heated: **ICRH** (ion cyclotron resonance heating, ~10–100 MHz) accelerates ions at the fundamental or harmonic ion cyclotron frequency Ω_i = ZeB/m_i; **ECRH** (electron cyclotron resonance heating, ~100 GHz) accelerates electrons at Ω_e or its harmonics; **LHCD** (lower-hybrid current drive, ~1–8 GHz) uses lower-hybrid waves to drive current through electron Landau damping; and **ECH** current drive uses ECRH to generate current via the Fisch–Boozer mechanism (asymmetric electron heating in the presence of trapped particles) (Level A for the physics; src: [D36-B46], [D36-B48], [D36-B69]).

Each scheme has a distinct deposition profile, coupling efficiency, and current-drive capability: ECRH deposits locally at the resonance surface and drives current efficiently (used for profile control and sawtooth suppression on ITER); ICRH heats bulk ions and can drive current via the fast-ion tail; LHCD drives large currents but with broader deposition and accessibility limits set by the lower-hybrid wave cutoff; and neutral-beam injection (NBI, not RF) provides both heating and current drive with the highest total power on most devices (Level A; src: [D36-B46], [D36-B48]). The wave–plasma coupling — mode conversion, absorption, and current generation — is a kinetic problem (the waves resonate with particles through the same ω = nΩ + k_∥v_∥ resonance of Part 4) and is treated as an applied extension of the wave physics of Part 7 (Level A; src: [D36-B69], [D36-B46]).

## 10.2 Advanced confinement topics

### 10.2.1 Steady-state tokamak scenarios: hybrid, steady hybrid, negative triangularity

The **steady-state tokamak** — a device that sustains its plasma indefinitely without inductive current drive — is the engineering requirement for a fusion power plant: the inductive current that drives the tokamak is inherently pulsed (the transformer flux is finite), so a steady-state reactor needs the plasma current to be generated non-inductively — primarily by the **bootstrap current** (the neoclassical current of §5.4.2, driven by the pressure gradient in the banana-plateau regime) supplemented by RF current drive (§10.1.5) (Level A for the physics; Level B for the feasibility on present devices; src: [D36-B46], [D36-B48], [D36-B94]).

The **hybrid scenario** — a discharge with a broad current profile and coexisting ITG/TEM turbulence — achieves high bootstrap fraction (~50–80% on some devices) with acceptable confinement; the **steady hybrid** scenario pushes toward fully non-inductive operation with optimized pressure and current profiles; and **negative triangularity** — shaping the plasma cross-section with the X-point above the midplane rather than below — has recently emerged as a promising route to high confinement without ELMs (the negative-δ configuration accesses a second stable branch of the peeling-ballooning boundary) (Level B for hybrid/steady-hybrid; Level B–C for negative triangularity as a steady-state candidate — demonstrated on TCV and DIII-D but not yet at reactor scale; src: [D36-B46], [D36-B48], [D36-B82]).

### 10.2.2 Disruption prediction and avoidance; shattered pellet injection

The **disruption** — the catastrophic loss of plasma confinement described in §7.3.6 — is the single largest operational risk for a tokamak power plant: a disruption dumps the plasma thermal and magnetic energy onto the vessel walls in milliseconds, producing heat loads (~10–100 MJ/m²) and electromagnetic forces (~MN) that would damage the first wall and test blanket (Level A for the mechanism; src: [D36-B26], [D36-B46]). The physics of disruption has three phases — the **precursor** (growing MHD mode or thermal excursion), the **thermal quench** (rapid loss of thermal energy as the plasma contacts the wall), and the **current quench** (decay of the plasma current through the resistive vessel, inducing halo currents and runaway electrons) — each with its own physics and timescale (Level A; src: [D36-B26], [D36-B46]).

**Disruption prediction** uses the same diagnostics of Part 8 — Mirnov signals for MHD precursors, density/temperature excursions for thermal precursors, and machine-learning classifiers trained on the disruption database — to identify disruptions tens of milliseconds before onset, enabling mitigation; **disruption avoidance** uses real-time control to steer the plasma away from the stability boundary; and **shattered pellet injection** — injecting cryogenic pellets shattered into small fragments that penetrate deeper and ablate faster than solid pellets — is the leading mitigation technique for runaway-electron suppression and thermal-load spreading on ITER (Level B for prediction/avoidance on existing devices; Level C for ITER-scale mitigation; src: [D36-B46], [D36-B26], [D36-B48]).

### 10.2.3 Advanced stellarator optimization: quasi-isodynamic, quasi-axisymmetric

The stellarator's advantage over the tokamak — intrinsic steady-state capability through externally generated magnetic fields with no plasma current — comes at the cost of three-dimensional geometry that must be optimized to achieve acceptable neoclassical transport (Level A; src: [D36-B95], [D36-B46]). The optimization targets have evolved through a sequence of symmetry concepts: **quasi-symmetry** (B varies along field lines only through a symmetry direction — the original stellarator goal, achieved approximately by HSX); **quasi-isodynamicity** (equal bounce-averaged drift orbits for trapped particles — the W7-X design principle); and **quasi-omnigeneity** (a weaker condition that all trapped particles have the same bounce-averaged radial drift — the current theoretical target) (Level B for the concepts and their implementation; src: [D36-B95], [D36-B46]).

W7-X has demonstrated that the optimized stellarator can reach tokamak-comparable plasma performance — high T_e (~few keV), high β (~5%), long-pulse operation — validating the stellarator concept at the physics level; the remaining question is whether the confinement and stability can reach the *engineering* level needed for a reactor, where neoclassical transport must be reduced below the turbulent level and the coil complexity must be made manufacturable (Level B for W7-X performance; Level C for reactor extrapolation; src: [D36-B95], [D36-B46]). The stellarator–tokamak comparison is a live research question, not a settled verdict — both concepts have demonstrated the physics; the choice depends on engineering, materials, and tritium-breeding constraints that are outside the scope of plasma physics proper (Level B; src: [D36-B95], [D36-B46], [D36-B66]).

### 10.2.4 High-β tokamak physics; spherical tokamak high-β regimes

**High-beta** operation — plasma β (the ratio of plasma pressure to magnetic pressure) approaching or exceeding the Troyon limit of §5.5.2 — is the path to compact, high-power-density fusion: higher β means more fusion power per unit magnetic field, reducing the size and cost of the toroidal field coils (Level A for the scaling; src: [D36-B81], [D36-B46]). The physics of high-β plasmas is dominated by the pressure-driven instabilities of Part 7 — ballooning, kink, and the coupled peeling-ballooning boundary — which set the achievable β; the **spherical tokamak** (NSTX, MAST, and their upgrades) achieves β ~ 20–40% — far above the conventional tokamak's ~3–5% — by exploiting the tight aspect ratio (A ~ 1.5–2 vs ~3) that stabilizes the pressure-driven modes through the strong field-line bending and high magnetic shear (Level B; src: [D36-B46], [D36-B48]).

The spherical tokamak's high-β advantage is offset by its engineering challenges — the tight center column, the high heat flux on the divertor, and the need for high-current-density superconducting coils — and its confinement scaling is less favorable than the conventional tokamak's IPB98(y,2) (Level B; src: [D36-B46], [D36-B96]). Whether the high-β route (spherical or tight-aspect-ratio conventional) or the steady-state route (hybrid/stellarator) is the better path to a fusion power plant is an open engineering question with significant physics implications (Level B–C; src: [D36-B46], [D36-B66]).

### 10.2.5 Plasma exhaust and power handling: divertor concepts, Super-X, snowflake

The **divertor** — the magnetic configuration that routes the plasma exhaust (heat and particles) away from the core onto dedicated target plates — is the component that determines whether a fusion reactor can survive its own exhaust: the power crossing the separatrix must be radiated or conducted to the divertor plates without exceeding their heat-flux tolerance (~10–20 MW/m² for tungsten with active cooling) (Level A for the requirement; src: [D36-B46], [D36-B48]). The **two-point model** of §7.4.7 relates the upstream (SOL) and downstream (divertor plate) conditions through the heat-flux and particle balance; the **Super-X divertor** — a configuration that extends the divertor leg to increase the wetted area and reduce the peak heat flux — has been tested on MAST-U; the **snowflake divertor** — a configuration with additional X-points that spreads the heat over a larger area — has been tested on TCV; and **detached operation** — where the divertor plasma cools below the recombination temperature and the heat is radiated rather than conducted — is the regime needed for ITER and DEMO (Level B for the concepts and their testing; Level C for reactor-scale extrapolation; src: [D36-B46], [D36-B48]).

The divertor is also the tritium-breeding and material-lifetime bottleneck: the plasma-facing components must survive neutron damage, sputtering, and tritium retention while handling the exhaust power — a materials-science problem that is as much a constraint on the reactor as the plasma physics (Level B; src: [D36-B46], [D36-B66]).

## 10.3 Advanced space/astrophysical plasma

### 10.3.1 Collisionless magnetic reconnection: Hall physics, electron diffusion region

Collisionless magnetic reconnection — the process of §7.2.6/§7.6.6 where the Sweet–Parker rate fails because the plasma is collisionless — is resolved by the two-fluid physics of §10.1.1: the ion-scale layer thickness is set by d_i, the Hall magnetic field and ion decoupling produce the observed quadrupole structure, and the reconnection rate is enhanced from the Sweet–Parker value S^{-1/2} ~ 10⁻⁶ to the observed ~0.1 v_A by the Hall term (Level A for the Hall-reconnection mechanism; Level B for the rate being ~0.1 — the observed value is empirical; src: [D36-B31], [D36-B35], [D36-B43]).

The **electron diffusion region** — the innermost layer at the X-line where the field lines actually break and reconnect — has been directly observed by MMS in Earth's magnetopause and magnetotail, revealing a structure that is thinner than d_e in some events, asymmetric in guide-field plasmas, and possibly turbulent or oscillatory; the reconnection electric field is concentrated in this region and its structure determines the rate (Level B; src: [D36-B31]). The remaining questions — whether the rate is set by the Hall physics, by kinetic Alfvén-wave-mediated transport, or by turbulent fluctuations — are the subject of the next generation of MMS and laboratory experiments (Level B–C; src: [D36-B31], [D36-B35]).

### 10.3.2 Turbulent reconnection; plasmoid-mediated reconnection

**Turbulent reconnection** — the Lazarian–Vishniac picture where reconnection proceeds through the stochastic wandering of magnetic field lines in a turbulent plasma rather than through a single X-line — applies when the plasma is turbulent enough that the field lines diffuse across each other faster than a single current sheet can form; the reconnection rate becomes independent of the Lundquist number and is set by the turbulence properties (Level B for the theory; Level B–C for its applicability to astrophysical plasmas; src: [D36-B88], [D36-B89]). **Plasmoid-mediated reconnection** — where the current sheet becomes unstable to the plasmoid instability of Loureiro et al. (2007), fragmenting into a chain of magnetic islands that reconnect in a stochastic, fast manner — provides a deterministic mechanism for fast reconnection in high-S plasmas: the plasmoid instability grows on the Alfvén time (γ_max τ_A ~ S^{1/4}), produces N ~ S^{3/8} plasmoids, and the resulting reconnection rate is ~0.01–0.1 v_A, consistent with observations (Level A for the instability theory; Level B for its role in fast reconnection; src: [D36-B87], [D36-B90]).

The two pictures — turbulent stochastic reconnection and plasmoid-mediated reconnection — are not mutually exclusive; in real plasmas both may operate simultaneously, with the plasmoid instability providing the fast reconnection and the turbulence providing the stochastic field-line wandering that broadens the diffusion region (Level B; src: [D36-B88], [D36-B89], [D36-B90]).

### 10.3.3 Solar wind turbulence and heliospheric transport

The solar wind — the supersonic outflow of plasma from the Sun described in §7.6.1 — is a turbulent plasma: its magnetic field and velocity fluctuations follow a power-law spectrum consistent with the Goldreich–Sridhar model of strong Alfvénic turbulence (a k^{-5/3} spectrum with anisotropic scaling k_⊥ ≫ k_∥) (Level B for the GS95 model's applicability; Level A for the observed spectrum; src: [D36-B29], [D36-B64]). The turbulence has several consequences: it heats the solar wind (the observed temperature profile requires turbulent dissipation), it scatters energetic particles (cosmic-ray transport), and it affects the propagation of Alfvén waves and energetic particles from the Sun to Earth (Level B; src: [D36-B29], [D36-B64], [D36-B70]).

The **heliospheric transport** problem — how energetic particles and magnetic flux are transported from the Sun to Earth and beyond — is a kinetic-turbulence problem: the particle scattering is mediated by the turbulent magnetic fluctuations, the transport coefficients depend on the turbulence spectrum and the particle energy, and the resulting modulation of cosmic-ray fluxes is observed as the 11-year solar-cycle variation (Level B; src: [D36-B29], [D36-B70], [D36-B31]). The Parker Solar Probe and Solar Orbiter missions are now sampling the turbulence in the inner heliosphere where it is most intense — the region where the solar wind is accelerated and heated — providing the first in-situ measurements of the turbulence at the source (Level A for the missions; Level B for the physics; src: [D36-B31], [D36-B61]).

### 10.3.4 Magnetospheric multiscale physics; kinetic Alfvén waves

The **Magnetospheric Multiscale (MMS)** mission — four spacecraft flying in a tetrahedral formation through Earth's magnetopause and magnetotail — was designed to resolve the kinetic-scale physics of reconnection and turbulence: its ~150 km inter-spacecraft separation matches the ion inertial length and electron diffusion region scale, enabling the first direct measurements of the Hall magnetic field, the ion decoupling, and the electron-scale structure (Level A for the mission and its measurements; src: [D36-B31]). The MMS results have confirmed the Hall-reconnection picture, revealed the structure of the electron diffusion region, and measured the kinetic Alfvén waves that mediate energy transport in the magnetotail (Level A for the measurements; Level B for the interpretation; src: [D36-B31], [D36-B43]).

The **kinetic Alfvén wave (KAW)** — the dispersive extension of the shear-Alfvén wave to perpendicular wavelengths comparable to the ion gyroradius or inertial length — is the mode that carries the reconnection electric field and mediates the turbulent cascade at kinetic scales; its dispersion relation ω² = k_∥²v_A²/(1 + k_⊥²ρ_i²) and its parallel electric field (which accelerates electrons along the field line) make it the primary agent of auroral particle acceleration and magnetotail energy transport (Level A for the wave physics; Level B for its role in reconnection and auroral acceleration; src: [D36-B63], [D36-B64], [D36-B70]).

### 10.3.5 Pair plasma physics in extreme astrophysical environments

**Pair plasmas** — plasmas composed of equal numbers of electrons and positrons — are the natural state of the most extreme astrophysical environments: pulsar magnetospheres (where the magnetic field is strong enough to create pairs from the vacuum), gamma-ray burst fireballs, and the early universe (Level A for the existence of pair plasmas in these environments; src: [D36-B70], [D36-B34], [D36-B65]). The physics of pair plasmas differs from electron-ion plasmas in three key ways: the mass symmetry eliminates the ion–electron scale separation (d_i = d_e), the cyclotron frequencies are equal for both species, and the annihilation channel (e⁺e⁻ → γγ) provides a unique energy-loss mechanism (Level A; src: [D36-B70], [D36-B34]).

Laboratory pair plasmas — produced by intense laser fields or high-energy photon beams — are now being created and studied as analogs of the astrophysical pair plasma; the physics is Level B for the production and Level C–D for the analogy (the laboratory plasmas are smaller, shorter-lived, and less magnetized than their astrophysical counterparts) (Level B–C; src: [D36-B34], [D36-B70]). The astrophysical interpretation of pair plasmas — their role in pulsar emission, GRB jets, and the early universe — is deferred to D34/D33/D22, but the plasma physics of the pair plasma itself is plasma physics (Level B; src: [D36-B70], [D36-B34]).

## 10.4 Quantum and extreme plasma

### 10.4.1 Ultracold neutral plasma quantum effects; strong coupling

**Ultracold neutral plasmas (UCNPs)** — created by photoionizing a laser-cooled atomic gas — are plasmas at temperatures of ~1–1000 K (µeV–meV energy scale) with densities ~10⁸–10¹¹ m⁻³, where the Coulomb coupling parameter Γ = e²/(4πε₀a k_BT) — the ratio of potential to thermal energy — can exceed unity, placing the plasma in the **strongly coupled** regime where the mean-field (Vlasov) description fails and the plasma behaves more like a liquid or solid than a gas (Level A for the physics; src: [D36-B30], [D36-B43]).

The quantum effects become important when the thermal de Broglie wavelength λ_dB = h/√(2πm_ek_BT) is comparable to the interparticle spacing a = (3/4πn)^{1/3}: at T ~ 1 K and n ~ 10¹⁰ m⁻³, λ_dB ~ 100 nm and a ~ 300 nm — the plasma is at the boundary of quantum degeneracy. The UCNP experiments have observed strong-coupling effects (ion acoustic waves with anomalous damping, crystallization into a Yukawa lattice) and are approaching the quantum regime where Bose–Einstein condensation of the electrons or the ions becomes possible (Level B for the strong-coupling observations; Level C–D for the quantum effects — still being explored; src: [D36-B30]).

### 10.4.2 Dusty plasma crystallization; Yukawa phase diagram

**Dusty plasmas** — plasmas containing charged micron- to millimeter-sized dust grains — exhibit a rich phase diagram because the dust–dust interaction is a **Yukawa potential** U(r) = (Q²/4πε₀r)·exp(−r/λ_D) — a screened Coulomb potential whose range is set by the Debye length (Level A; src: [D36-B28], [D36-B43]). The dimensionless parameters — the coupling parameter Γ and the screening parameter κ = a/λ_D — determine the phase: for Γ ≳ 170 and κ ≲ 1, the dust grains crystallize into a **Yukawa lattice** (a plasma crystal); for intermediate Γ, a liquid; for low Γ, a gas (Level A for the phase diagram; src: [D36-B28]).

The dusty-plasma crystal — observed in laboratory GEC cells and on the International Space Station (PK-4 experiment) — is a unique state of matter: a solid lattice of charged particles embedded in a plasma, where the lattice dynamics (phonons, defects, melting) are governed by the Yukawa interaction and can be observed directly through video microscopy (Level A for the observations; src: [D36-B28]). The astrophysical relevance — dusty plasmas in planetary rings, cometary tails, and the interstellar medium — is deferred to D31/D37, but the laboratory physics of the Yukawa system is plasma physics (Level A; src: [D36-B28], [D36-B70]).

### 10.4.3 Pair plasma production and confinement (laboratory)

**Laboratory pair-plasma production** — creating a plasma of electrons and positrons in the laboratory — is a frontier technique: the positron source (typically a radioactive isotope or a pair-production target) provides the positrons, the electrons are supplied by a cathode or the plasma itself, and the confinement is achieved by Penning traps, magnetic mirrors, or laser-produced fields (Level B for the production; Level C–D for the confinement — no device has yet produced a confined pair plasma at fusion-relevant parameters; src: [D36-B34], [D36-B70]).

The physics of the laboratory pair plasma — its dispersion relation, its instability spectrum, its annihilation dynamics — is being studied as an analog of the astrophysical pair plasma; the connection to astrophysics is the motivation, but the laboratory plasma is the testbed (Level B for the physics; Level C–D for the astrophysical analogy; src: [D36-B34], [D36-B70]).

### 10.4.4 QGP as plasma: deconfinement, chiral magnetic effect (boundary note → D39/D22)

The **quark–gluon plasma (QGP)** — the deconfined state of quarks and gluons produced in relativistic heavy-ion collisions — is, formally, a plasma: a quasineutral ensemble of colored charges in a self-consistent color field (Level A for the existence; src: [D36-B34], [D36-B70]). The plasma-physics analogy is suggestive but incomplete: the QGP is a *non-Abelian* plasma (the gauge group is SU(3), not U(1)), it is relativistic from the start (T ~ 150–500 MeV ≫ m_q for light quarks), and it is described by QCD, not QED — the collective modes are gluonic, not photonic (Level A for the distinctions; src: [D36-B34]).

The **chiral magnetic effect (CME)** — the prediction that a chiral imbalance in the QGP generates an electric current along the magnetic field — is a quantum-field-theoretic phenomenon that has no direct analog in classical plasma physics; it is a Level D–E theoretical prediction with tentative experimental hints (the STAR and ALICE measurements of charge separation in heavy-ion collisions) but no confirmed observation (Level D; src: [D36-B34]). The QGP is therefore a boundary case: it is a plasma in the formal sense, but its physics belongs to D39 (chemical physics) and D22 (particle physics), and this treatise defers to those authoritative homes (Level A for the boundary ruling; src: [D36-B34]).

### 10.4.5 Relativistic pair plasma dynamics; synchrotron precursor physics

**Relativistic pair plasmas** — pair plasmas in which the particles are relativistic (γ ≫ 1) — are the state of pulsar magnetospheres, GRB fireballs, and laser-produced pair plasmas at extreme intensities; the physics is governed by the relativistic Vlasov–Maxwell equations with radiation reaction (the synchrotron and curvature radiation that cools the particles) (Level A for the physics; src: [D36-B34], [D36-B70]). The **synchrotron precursor** — the radiation emitted by the relativistic particles before they cool — is the observable signature of the pair-plasma dynamics; its spectrum and polarization encode the magnetic field, the particle distribution, and the bulk motion (Level B for the physics; src: [D36-B34], [D36-B70]).

The laboratory production of relativistic pair plasmas — by intense lasers (the "pair plasma" regime of laser-plasma interaction at I > 10²³ W/cm²) or by beam–plasma interactions — is a frontier of high-field physics; the connection to astrophysics is the motivation, but the laboratory plasma is the testbed (Level B for the physics; Level C–D for the astrophysical analogy; src: [D36-B34]).

---

## Worked example (Part 10): Hall reconnection rate estimate with unit checks

As a quantitative application of §§10.1.1 and 10.3.1, estimate the reconnection rate for Earth's magnetotail and compare it to the Sweet–Parker and observed values. This is the canonical example of how the two-fluid (Hall) physics resolves the reconnection-rate problem (Level A for the physics; src: [D36-B31], [D36-B35], [D36-B43]).

**Given:** Magnetotail parameters: n = 0.1 cm⁻³ = 10⁵ m⁻³; B = 20 nT = 20×10⁻⁹ T; L (current-sheet length) ~ 10⁴ km = 10⁷ m; observed reconnection rate v_in/v_A ~ 0.1 (empirical, Level B).

**Step 1 — Ion inertial length:** d_i = c/ω_pi = √(m_i/(μ₀ne²)) where μ₀ = 4π×10⁻⁷ H/m. Compute: μ₀ne² = (4π×10⁻⁷)(10⁵)(1.602×10⁻¹⁹)² = (1.257×10⁻⁶)(10⁵)(2.566×10⁻³⁸) = 1.257×10⁻¹ × 2.566×10⁻³⁸ = 3.226×10⁻³⁹. m_i/(μ₀ne²) = 1.67×10⁻²⁷/3.226×10⁻³⁹ = 5.176×10¹¹. d_i = √(5.176×10¹¹) = **7.19×10⁵ m ≈ 719 km**.

**Unit check:** d_i = c/ω_pi has units of m ✓. For n = 1 cm⁻³, d_i ~ 228 km (standard value); for n = 0.1 cm⁻³, d_i ~ 719 km ✓ consistent (d_i ∝ n^{-1/2}).

**Step 2 — Electron inertial length:** d_e = d_i·√(m_e/m_i) = 719 km/√(1836) = 719/42.85 = **16.8 km**.

**Unit check:** d_e = c/ω_pe, same structure as d_i but with m_e → smaller by √(m_e/m_i) ✓.

**Step 3 — Alfvén speed:** v_A = B/√(μ₀ρ) = B/√(μ₀nm_i) = 20×10⁻⁹/√(1.257×10⁻⁶ × 10⁵ × 1.67×10⁻²⁷) = 20×10⁻⁹/√(2.099×10⁻²⁸) = 20×10⁻⁹/1.449×10⁻¹⁴ = **1.38×10⁶ m/s ≈ 1380 km/s**.

**Unit check:** B[T]/√(μ₀[H/m]·n[m⁻³]·m_i[kg]) = T/√(kg/(m·s²)·m⁻³·kg) = T·m/s·(1/√(kg²/m⁴)) — reduces to m/s ✓. For B = 20 nT, n = 0.1 cm⁻³, v_A ~ 1400 km/s is the standard magnetotail value ✓.

**Step 4 — Sweet–Parker rate:** S = μ₀v_A L/η where η is the resistivity. For the collisionless magnetotail, η is anomalous or the Spitzer value is irrelevant (the plasma is collisionless); using the classical Spitzer resistivity for T ~ 1 keV gives η ~ 10⁻⁸ Ω·m, so S ~ μ₀v_A L/η = (1.257×10⁻⁶)(1.38×10⁶)(10⁷)/10⁻⁸ = 1.257×10⁻⁶ × 1.38×10¹³ / 10⁻⁸ = 1.735×10⁷/10⁻⁸ = **1.7×10¹⁵**. The Sweet–Parker rate v_in/v_A ~ S^{-1/2} = (1.7×10¹⁵)^{-1/2} = **2.4×10⁻⁸** — eight orders of magnitude below the observed 0.1.

**Unit check:** S is dimensionless ✓; S^{-1/2} dimensionless ✓.

**Step 5 — Hall-reconnection rate:** In the two-fluid picture, the layer thickness δ ~ d_i (the ion inertial length), so the Sweet–Parker-like estimate v_in/v_A ~ δ/L = d_i/L = 719 km/10⁴ km = **0.072** — within a factor of ~1.4 of the observed 0.1.

**Unit check:** d_i and L both in m → dimensionless ✓.

**Step 6 — Comparison:** Sweet–Parker gives 2.4×10⁻⁸; Hall gives 0.072; observed ~0.1. The Hall (two-fluid) physics resolves the reconnection-rate problem by replacing the resistive layer thickness with the ion inertial length — the ions decouple from the field lines at d_i, the electrons remain frozen-in down to d_e, and the resulting two-scale structure produces the observed fast reconnection (Level A for the mechanism; Level B for the quantitative agreement; src: [D36-B31], [D36-B35]).

**Conclusion:** The worked example demonstrates the central result of §10.3.1: collisionless reconnection is fast because the ion-scale physics (Hall term, ion decoupling) sets the layer thickness to d_i rather than the resistive scale — a factor of ~(L/d_i) ~ 14 enhancement over the geometric estimate and ~10⁷ over Sweet–Parker. This is the physics that MMS observes directly and that the MMS mission was designed to resolve (Level A; src: [D36-B31], [D36-B35]).

---

**Figure 11 (D36-10.3).** Schematic of collisionless (Hall) magnetic reconnection in Earth's magnetotail (not to scale). The figure shows the X-line geometry: oppositely directed magnetic field lines (horizontal arrows) approach from the left and right, reconnect at the X-line (center), and are expelled upward and downward as reconnected field lines. The current sheet (vertical, at the X-line) is divided into two regions: the **ion diffusion region** (outer, thickness ~d_i ~ 700 km for the worked example) where ions are demagnetized and decouple from the field lines, and the **electron diffusion region** (inner, thickness ~d_e ~ 17 km) where electrons are also demagnetized and the reconnection electric field is concentrated. The figure annotates the **Hall magnetic field** — the out-of-plane quadrupole (four lobes of B_z, perpendicular to the reconnection plane) generated by the ion–electron decoupling — and the **ion outflow jets** (vertical arrows, ~v_A ~ 1400 km/s) that carry the reconnected flux away from the X-line. A second panel shows the Sweet–Parker vs Hall comparison: the Sweet–Parker layer (thickness δ_SP ~ L/√S ~ 10⁻⁸·L) vs the Hall layer (δ ~ d_i ~ 700 km), with the reconnection rates 2.4×10⁻⁸ vs 0.072 v_A annotated. The figure also marks the MMS spacecraft tetrahedron (four dots, ~150 km separation) positioned in the ion diffusion region. (Figure to be rendered in Part 13 archive; described here per corpus convention.)

---

# PART 11 — COMPARATIVE ANALYSIS

Part 11 positions plasma physics within the rest of physics — not as a catalog of analogies (which the corpus treats with suspicion per Blueprint §11) but as a map of where the same mathematical structures appear, where the physical mechanisms differ, and where the domains genuinely overlap. Each subsection identifies the shared concept, the mathematical relationship, the physical difference, and the authoritative home for the detailed treatment.

## 11.1 Plasma physics vs hydrodynamics

The closest neighbor is **fluid mechanics (D08)**: MHD is, formally, a fluid description with an added magnetic body force and induction equation. The shared mathematics — the continuity, momentum, and energy equations; the vorticity equation; the shock jump conditions — is identical; the difference is the **magnetic field's dual role**: it is both a force (Lorentz force **j**×**B**) and a transported quantity (frozen-in flux in ideal MHD). In hydrodynamics, vorticity is the only topological invariant; in MHD, magnetic helicity **A**·**B** and cross-helicity **v**·**B** are additional invariants that change the turbulence phenomenology fundamentally (Level A; src: [D36-B39], [D36-B59], [D36-B70]). The boundary is clean: when the magnetic field is dynamically important (β ≲ 1, ω ≪ ω_ci), MHD applies; when it is not (β ≫ 1 or ω ≫ ω_ci), hydrodynamics suffices; the transition is the domain of two-fluid and kinetic theory (Level A; src: [D36-B39], [D36-B42]).

## 11.2 Plasma physics vs electromagnetism

**Electromagnetism (D11/D12)** provides the field equations and the wave physics; plasma physics adds the **medium** — the charged particles that respond to and modify the fields. The plasma is an electromagnetic medium with a dielectric tensor (the cold-plasma tensor of Part 5) that is anisotropic, dispersive, and has resonances at the cyclotron frequencies; the waves that propagate in it — Langmuir, Bernstein, Alfvén, whistler — are plasma modes, not vacuum modes (Level A; src: [D36-B50], [D36-B69]). The boundary: electromagnetism owns the field equations and vacuum propagation; plasma physics owns the medium response and the collective modes; the overlap (wave propagation in magnetized plasma) is treated in D12 for the EM perspective and here for the plasma perspective (Level A; src: [D36-B50], [D36-B69]).

## 11.3 Plasma physics vs statistical mechanics

**Statistical mechanics (D07)** provides the kinetic theory foundation — the Liouville equation, the Boltzmann equation, the Fokker–Planck equation, the fluctuation–dissipation theorem — and plasma physics extends it to the **collisionless** regime where the mean-field (Vlasov) description dominates and the collision operator is a perturbation (Level A; src: [D36-B51], [D36-B67]). The key difference: in ordinary statistical mechanics, collisions drive the system to equilibrium; in plasma physics, **wave–particle interactions** (Landau damping, instabilities) provide the relaxation mechanism, and the equilibrium is not necessarily Maxwellian — kappa distributions, bi-Maxwellians, and non-thermal tails are common (Level A; src: [D36-B51], [D36-B67]). The boundary: D07 owns the equilibrium statistical mechanics; D36 owns the nonequilibrium kinetic theory of plasmas (Level A; src: [D36-B51], [D36-B67]).

## 11.4 Plasma physics vs astrophysics

**Astrophysics (D31–D35)** studies the cosmic plasmas — the solar wind, the magnetosphere, the interstellar medium, the intracluster medium, the accretion disks — and plasma physics provides the **physical mechanisms** (MHD, reconnection, turbulence, kinetic theory) that govern them. The relationship is asymmetric: astrophysics provides the *observations* (remote sensing, in-situ measurements) and the *boundary conditions* (the cosmic plasma parameters); plasma physics provides the *theory* (the wave modes, the instabilities, the transport coefficients) that interprets them (Level A; src: [D36-B70], [D36-B65]). The boundary: D31–D35 own the astrophysical objects and their interpretation; D36 owns the plasma physics of the mechanisms; the overlap (e.g., accretion-disk MHD → D34, corona heating → D32) is handled by cross-reference (Level A; src: [D36-B70], [D36-B65], [D36-B27]).

## 11.5 Plasma physics vs nonlinear dynamics

**Nonlinear dynamics (D49)** provides the mathematical framework — dynamical systems, bifurcations, chaos, solitons, pattern formation — and plasma physics provides the **physical systems** (turbulence, instabilities, coherent structures) that exhibit them. The shared mathematics — the KdV equation for solitons, the Navier–Stokes-like cascade for turbulence, the bifurcation analysis for instabilities — is identical; the difference is the **physical interpretation**: a plasma soliton is a localized electromagnetic structure, a hydrodynamic soliton is a fluid-density perturbation, and a magnetic soliton is a twisted flux tube (Level A for the mathematics; Level B for the physical distinctions; src: [D36-B59], [D36-B70]). The boundary: D49 owns the mathematical theory of nonlinear dynamics; D36 owns the plasma-physics manifestations (Level A; src: [D36-B59]).

## 11.6 Plasma physics vs accelerator physics

**Accelerator physics (D45)** studies the manipulation of charged-particle beams — the beam dynamics, the RF systems, the magnets, the diagnostics — and plasma physics provides the **beam–plasma interaction** physics: the wakefield that a beam excites in a plasma, the two-stream instability that couples the beam to the plasma, the space-charge effects that limit the beam density (Level A; src: [D36-B33], [D36-B34]). The boundary: D45 owns the accelerator design and beam dynamics; D36 owns the plasma response to the beam (the wakefield, the instability, the transport); the overlap (plasma-based accelerators) is treated in D45 with the plasma physics referenced here (Level A; src: [D36-B33], [D36-B34]).

## 11.7 Plasma physics vs materials/chemistry

**Materials physics (D28) and chemical physics (D39)** study the interaction of plasmas with surfaces — the sheath physics, the sputtering, the implantation, the plasma chemistry — and plasma physics provides the **plasma-side** description (the sheath, the ion bombardment, the excited-species chemistry) while materials/chemistry provide the **surface-side** description (the material response, the chemical reactions, the defect formation) (Level A; src: [D36-B53], [D36-B32]). The boundary: D36 owns the plasma–surface interaction physics; D28/D39 own the material and chemical response; the overlap (plasma processing, plasma etching, plasma deposition) is treated in D13/D43 with the plasma physics referenced here (Level A; src: [D36-B53], [D36-B32]).

## 11.8 Plasma physics vs quantum physics

**Quantum physics (D20/D25)** provides the microscopic foundation — the Schrödinger equation, the quantum statistics, the quantum field theory — and plasma physics provides the **classical limit** where the de Broglie wavelength is small compared to the interparticle spacing. The quantum effects become important in the **extreme plasma** regimes of §10.4 — the ultracold neutral plasma (where λ_dB ~ a), the degenerate plasma (where the Fermi energy exceeds k_BT), and the QGP (where the quarks are relativistic and quantum) — and the boundary is the **quantum-to-classical transition**: when λ_dB ≪ a, the plasma is classical; when λ_dB ~ a, quantum effects (degeneracy, spin, quantum diffusion) become important; when λ_dB ≫ a, the plasma is a quantum fluid (Level A for the transition; Level B–C for the quantum-plasma effects — still being explored; src: [D36-B30], [D36-B34]). The boundary: D20/D25 own the quantum mechanics and its interpretations; D36 owns the plasma-physics manifestations (Level A; src: [D36-B30], [D36-B34]).

---

## SESSION CONTINUITY RECORD — Installment 09

**Document:** PHYS-D36 · **Installment:** 09 · **Status at close:** Part 1 COMPLETE; Part 2 COMPLETE; Part 3 COMPLETE; Part 4 COMPLETE; Part 5 COMPLETE (§§5.1–5.6, compressed form); Part 6 COMPLETE (§§6.1–6.5); Part 7 COMPLETE (§§7.1–7.8); Part 8 COMPLETE (§§8.1–8.2); Part 9 COMPLETE (§§9.1–9.4); Part 10 COMPLETE (§§10.1–10.4); Part 11 COMPLETE (§§11.1–11.8).

**What is done:** Metadata header; Part 10 Advanced & Specialized Topics covering: advanced kinetic and wave topics (§10.1.1 kinetic MHD and two-fluid effects in reconnection, §10.1.2 gyrokinetic turbulence ITG/TEM nonlinear saturation/zonal flows, §10.1.3 edge pedestal physics/ELM dynamics/peeling-ballooning boundary, §10.1.4 energetic particle physics fishbones/Alfvén eigenmodes/fast-ion transport, §10.1.5 RF heating and current drive ICRH/ECRH/LHCD/ECH); advanced confinement topics (§10.2.1 steady-state tokamak scenarios hybrid/steady hybrid/negative triangularity, §10.2.2 disruption prediction and avoidance/shattered pellet injection, §10.2.3 advanced stellarator optimization quasi-isodynamic/quasi-axisymmetric, §10.2.4 high-β tokamak physics/spherical tokamak high-β regimes, §10.2.5 plasma exhaust and power handling divertor concepts/Super-X/snowflake); advanced space/astrophysical plasma (§10.3.1 collisionless magnetic reconnection Hall physics/electron diffusion region, §10.3.2 turbulent reconnection/plasmoid-mediated reconnection, §10.3.3 solar wind turbulence and heliospheric transport, §10.3.4 magnetospheric multiscale physics/kinetic Alfvén waves, §10.3.5 pair plasma physics in extreme astrophysical environments); quantum and extreme plasma (§10.4.1 ultracold neutral plasma quantum effects/strong coupling, §10.4.2 dusty plasma crystallization/Yukawa phase diagram, §10.4.3 pair plasma production and confinement laboratory, §10.4.4 QGP as plasma deconfinement/chiral magnetic effect boundary→D39/D22, §10.4.5 relativistic pair plasma dynamics/synchrotron precursor physics); Part 11 Comparative Analysis covering: plasma physics vs hydrodynamics (§11.1), electromagnetism (§11.2), statistical mechanics (§11.3), astrophysics (§11.4), nonlinear dynamics (§11.5), accelerator physics (§11.6), materials/chemistry (§11.7), quantum physics (§11.8); worked example (Hall reconnection rate estimate with unit checks); Figure 11 (collisionless Hall reconnection schematic).

**What Installment 10 must cover, in order:** Part 12 Open Problems & Research Frontiers (§§12.1–12.10: turbulent transport saturation, disruption prediction/mitigation, fast ignition viability, stellarator optimization limits, reconnection rate problem, anomalous transport/zonal flows, solar corona heating, pair plasma confinement, QGP strong-coupling/chiral effects, plasma-based energy/propulsion frontiers) + Part 13 Reference & Technical Archive (§§13.1–13.12: glossary ~250 terms, equation index, symbol index, constants table, unit conversions, dimensionless parameter catalog, historical timeline, key scientists, landmark facilities, cross-domain reference map, recommended texts, data tables) + Part 14 Critical Scientific Synthesis (§§14.1–14.4: plasma physics as unifying framework, what we know vs conjectural, historical arc, future direction) + Part 15 Bibliography (§§15.1–15.4: primary sources, textbooks, reviews/institutional reports, historical/archival sources — converting [D36-Bnn] keys to formal bibliography entries).

**Citation keys used in this installment:** B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B39, B42, B43, B46, B48, B50, B51, B53, B55, B57, B59, B61, B63, B64, B65, B66, B67, B69, B70, B81, B82, B87, B88, B89, B90, B94, B95, B96, B98. **New gap-fill entries used:** none (all citations are to previously established keys; B81–B98 remain available for Part 10–15). Entries B71–B80 remain Stage-2-flagged for venue verification at Stage 4 and were avoided per the Inst-07/Inst-08 flags. B71 (NRL Formulary) avoided per Inst-07 flag.

**Continuity constraints:** SI units throughout; eV↔K conversion stated in Inst-01 §1.1.5; evidence tags Level A–E inline; worked example uses CODATA constants (e = 1.602×10⁻¹⁹ C, m_e = 9.109×10⁻³¹ kg, m_i = 1.67×10⁻²⁷ kg for hydrogen, ε₀ = 8.854×10⁻¹² F/m, μ₀ = 4π×10⁻⁷ H/m, k_B = 1.381×10⁻²³ J/K, c = 3×10⁸ m/s) with explicit unit checks for every derived quantity; actual word count measured via `wc -w`. `sections_completed` gains "Part 10 §§10.1–10.4 (complete)" and "Part 11 §§11.1–11.8 (complete)". `parts_completed` becomes [1,2,3,4,5,6,7,8,9,10,11]; `parts_in_progress` becomes []; `parts_pending` becomes [12,13,14,15]. `actual_words` cumulative becomes 58,951 + (this installment's wc -w count).

**NEXT GENERATION TASK:** Write `treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-10.md` covering Parts 12–15: Part 12 Open Problems & Research Frontiers (§§12.1–12.10 per the list above), Part 13 Reference & Technical Archive (§§13.1–13.12 per the list above), Part 14 Critical Scientific Synthesis (§§14.1–14.4), Part 15 Bibliography (§§15.1–15.4 — formal conversion of all [D36-Bnn] keys to full bibliographic entries); then update `00_metadata.json` (actual_words cumulative, sections_completed, parts_completed → [1..15], parts_in_progress → [], parts_pending → [], status → "complete" if all parts done, and run the AUDIT_PROMPT.md per standards S4 before marking COMPLETE).
