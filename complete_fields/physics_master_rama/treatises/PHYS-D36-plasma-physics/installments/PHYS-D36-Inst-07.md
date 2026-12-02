---
title: "PHYSICS DOMAIN 36 — PLASMA PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-07.md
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
actual_word_count: "8,051 (this installment; measured via `wc -w`)"
completion_status: "IN PROGRESS — Installments 1–7 of 10 (see SESSION CONTINUITY RECORD)"
academic_level: "Graduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Vlasov/Maxwell/MHD equations; equilibrium and stability theory;"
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
ACTUAL WORD COUNT:      8,051 (this installment; measured via `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installments 1–7 of 10 (see SESSION CONTINUITY RECORD)
ACADEMIC LEVEL:         Graduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vlasov/Maxwell/MHD equations; equilibrium and stability theory;
                        fusion and space-plasma basics; kinetic theory of waves
PRIMARY SUBJECTS:       Compact toroid confinement; edge/divertor physics; plasma-material
                        interaction; neutral recycling; fusion phenomena (MCF/ICF/MIF/IEC);
                        solar wind, magnetosphere, space weather; astrophysical plasmas;
                        complex, dusty, ultracold, pair, relativistic, quantum plasmas
RELATED DOMAINS:        PHYS-D03 (math), D07 (stat mech), D08 (fluids), D11 (EM), D16 (SR),
                        D20 (QM), D31–35 (astrophysics), D39/D22 (QGP), D42 (computational),
                        D43 (applications), D45 (accelerators)
MATHEMATICAL REQUIREMENTS: Ordering arguments; sheath and two-point models; Lawson-criterion
                           and gain algebra; kinetic/Yukawa coupling parameters
EXPERIMENTAL REQUIREMENTS: None assumed; experimental numbers cited where established
PRIMARY SOURCES:        Lawson (1957); Nuckolls (1972); Bussard (2001); Haines (2007);
                        Parker (1957/1958); Dungey (1961); Mariner 2 (Neugebauer & Snyder
                        1962); Van Allen (1959); Hurricane et al. (2023); Killian et al. (2007)
SECONDARY SOURCES:      Krall & Trivelpiece; Chen; Boyd & Sanderson; Gurnett & Bhattacharjee;
                        Fitzpatrick; Nicholson; Treumann & Baumjohann; Stix; Bittencourt;
                        Bellan; Hutchinson; Hazeltine & Waelbroeck; Hasegawa; Kulsrud; Spitzer;
                        Shkarofsky; Dendy; Swanson; Biskamp; Freidberg; Wesson; Mikhailovskii;
                        Lindl; Atzeni & Meyer-ter-Vehn; Stacey; Kivelson & Russell;
                        Aschwanden; Prölss; Mendis & Rosenberg
KNOWN LIMITATIONS:      Part 7b compresses 35 leaf topics into one installment; space and
                        astrophysical chapters are phenomenological surveys with
                        cross-references to authoritative homes (D31–D34, D39/D22) rather
                        than derivations. Part 7 is now complete; see SESSION CONTINUITY RECORD.
NEXT INSTALLMENT:       PHYS-D36-Inst-08.md (Parts 8–9: plasma diagnostics and experimental
                        methods; industrial, fusion, space, and cross-disciplinary
                        applications)
```

**Installment:** 07 · **Parts covered:** Part 7b §§7.4.6–7.4.9 (completion of confinement phenomena) and §§7.5–7.8 (fusion phenomena; space and heliospheric phenomena; astrophysical plasma phenomena; complex, dusty, ultracold, quantum plasmas) — **PART 7 COMPLETE** · **Evidence classification:** claims carry Level A–E epistemic tags with `[D36-Bnn]` source keys per `plan/BIBLIOGRAPHY.md` and standards addendum S2.

---

# PART 7 (CONTINUED) — PHYSICAL PHENOMENA & MECHANISMS

Installment 06 treated the confinement concepts of §7.4 Part A — tokamak, stellarator, Z-pinch, and mirror — and the wave and instability phenomena that precede them. This installment completes Part 7: the compact toroids and edge physics that finish Ch. 7.4 (§§7.4.6–7.4.9), then the three broad phenomenological domains that plasma physics shares with energy, space, and astrophysics — fusion phenomena (§7.5), heliospheric and magnetospheric phenomena (§7.6), astrophysical plasma phenomena (§7.7), and the extreme plasma regimes of §7.8 (complex, dusty, ultracold, pair, relativistic, and quantum plasmas). The emphasis shifts from confinement theory to physical mechanism and phenomenology: what each phenomenon does, under what conditions, with what observable signature, and where its authoritative treatment lies in the corpus (Level A; src: [D36-B39], [D36-B64]).

## 7.4 Confinement and transport phenomena (Part B)

### 7.4.6 FRC/spheromak/RFP physics: relaxation, dynamo, and sustainment

The **compact toroids** — field-reversed configuration (FRC), spheromak, and reversed field pinch (RFP) — abandon the toroidal-field coil entirely: the plasma's own current produces all of the confining magnetic field. The **FRC** is an axisymmetric toroidal plasma with purely poloidal internal field and open field lines at its ends — field lines leave the plasma, enter the surrounding vacuum field, and return, so confinement relies on the plasma's own diamagnetic pressure pushing field lines outward at both ends. FRCs achieve the highest β of any confinement concept (β > 50%, routinely exceeding 90% in the core), which is attractive for aneutronic fuels, but suffer end losses that limit τ_E to tens of microseconds in simple geometries. The **spheromak** is a self-organized compact toroid: a relaxed Taylor state (below) with both poloidal and toroidal field, confined in a simply connected conducting vessel — the toroidal flux is supplied by plasma currents rather than coils. The **RFP** is a larger, toroidal compact configuration with a dominant poloidal field and a small reversed toroidal field at the edge.

The unifying physics is **Taylor relaxation**: in a low-β plasma the magnetic field relaxes to the minimum-energy state compatible with conserved global magnetic helicity K = ∫**A**·**B** dV — the **Taylor state**, which for a cylinder gives the RFP's field profile and for a simply connected plasma gives the spheromak. Relaxation proceeds through tearing-mode reconnection (§7.2.7) driven by the plasma's own dynamics: in the RFP this is a self-sustaining **dynamo** — the sawtooth oscillation, in which the plasma periodically reconnects its edge field, regenerating the poloidal flux that resistive decay destroys. The dynamo is a genuine nonlinear plasma process — magnetohydrodynamic turbulence and tearing modes mediate the flux regeneration — and its saturation sets the RFP's steady-state confinement. The **sustainment problem** common to all compact toroids is that without external field coils, every field component decays resistively unless a plasma dynamo or external helicity injection replaces it; RFPs sustain via their internal dynamo, spheromaks require helicity injection or translation confinement, and FRCs rely on merging and translation to extend confinement (Level A–B; src: [D36-B25], [D36-B46], [D36-B48], [D36-B57]).

### 7.4.7 Edge plasma and divertor physics: scrape-off layer and heat-flux handling

The **scrape-off layer (SOL)** — introduced in §7.4.1 — is where confined plasma becomes exhaust: field lines that intersect the divertor targets carry particles and heat from the confined edge to material surfaces. The SOL is not a passive channel but a plasma system in its own right: it is typically collisional along the field (high parallel conductivity), collisionless or weakly collisional across it, and dominated by cross-field transport — anomalous diffusion and turbulence — that sets its width. The **two-point model** relates upstream midplane conditions (density n_u, temperature T_u) to downstream divertor-target conditions (n_t, T_t) through the conservation of particle and power flux along the field line: n_u T_u^{7/2} scaling emerges from Spitzer conduction with a source term, and the model predicts the target temperature falls as power is spread over the wetted area.

The **heat-flux problem** is the central engineering constraint: the parallel heat flux q_∥ in the SOL can reach ~GW/m² upstream, but as the field lines spread onto the divertor target the flux maps down to the **target heat flux** q_t ~ MW/m² — of order 10 MW/m² for ITER-relevant transients (Level B–C; src: [D36-B46], [D36-B23]). ELMs (§7.3.5) deliver millisecond bursts far above the steady load, which is why divertor design includes transient-tolerant tungsten monoblocks and actively controlled ELM mitigation. **Detachment** is the regime that solves the heat-load problem: when the divertor target is cooled — by impurity radiation, gas puffing, or high recycling — a cold, dense, weakly ionized layer forms near the target; the plasma pressure drops upstream of it, the heat flux is radiated away as line emission before reaching the surface, and the target heat load falls by an order of magnitude. Detachment is achieved operationally through impurity seeding (N₂, Ne, or Ar injected at the edge) and is essential to ITER's power handling; the physics of the detachment front — where ionization, recombination, charge exchange, and radiation balance — is an active research area bridging edge plasma physics and atomic physics (Level A–B; src: [D36-B46], [D36-B48], [D36-B53], [D36-B98]).

### 7.4.8 Plasma-material interaction: sheath, sputtering, erosion, and redeposition

Where the SOL meets material, the **plasma sheath** forms: the thin (few Debye lengths) potential drop between the plasma edge and the wall — typically ~3 kT_e/e for a hydrogenic plasma (~30–50 V for a 10 eV edge, rising logarithmically with T_e) — that repels most electrons and accelerates ions to the wall. The **Bohm criterion** requires ions to enter the sheath at the sound speed c_s = √(k_B T_e/m_i) so that the sheath can carry the electron current; ions then gain ~0.5 kT_e of energy in transit and strike the wall at ~2 kT_e per unit charge. The sheath physics determines every material interaction: the ion impact energy (erosion, implantation), the electron-induced secondary emission, and the recycling of neutral atoms.

**Sputtering** is the erosion mechanism: energetic ions knock lattice atoms out of the surface — **physical sputtering** by momentum transfer (yield rising with impact energy, peaking around ~1 keV/nucleon and declining at higher energies as ions implant rather than eject) versus **chemical sputtering** by chemical bonding with hydrogenic species (dominant for carbon and some low-Z materials at high flux). Erosion is partially offset by **redeposition**: sputtered atoms are ionized in the plasma and, because their gyro-orbits carry them along field lines, return to nearby surfaces — net erosion is much less than gross erosion, but material still migrates: high-erosion zones (outer divertor strike points) feed deposition zones (inner targets, main-wall shadowed regions), producing co-deposited layers.

The **materials choice** is a consequence of these mechanisms: **carbon/graphite** was used in JET and Alcator C-Mod but is excluded from ITER because co-deposited hydrocarbon layers trap tritium — fuel inventory and safety concerns; **beryllium** is ITER's main-wall choice (low-Z, low sputtering, gettering of oxygen impurities); **tungsten** is the divertor choice (highest melting point, lowest sputtering yield for deuterium, but high-Z impurities radiate strongly if they reach the core — the reason tungsten is confined to the divertor region). The **tritium retention problem** — fuel implanted in surfaces and co-deposited layers, difficult to remove — remains an open materials-science constraint on fusion reactors, motivating low-activation and low-retention material development (Level A–B; src: [D36-B46], [D36-B48], [D36-B53], [D36-B66]).

### 7.4.9 Neutral gas and recycling in confined plasmas

**Neutral particles** — un-ionized atoms and molecules — are the connective tissue between the plasma and its walls: plasma ions strike the wall, recombine or reflect, and return as neutrals; the neutral population fuels the plasma, carries heat to the wall, and controls edge opacity. The **recycling coefficient** R ~ 0.9–1.0 for hydrogenic plasmas — the fraction of incident particles returned to the plasma as neutrals — sets the effective particle confinement time: most wall interactions are not losses but recycling loops, with the net loss controlled by the fraction R < 1 that sticks or pumps out.

**Neutrals penetrate the plasma edge** over a characteristic length λ_n ~ 1/(n⟨σv⟩) — of order centimeters at tokamak edge densities (n ~ 10¹⁹–10²⁰ m⁻³, σ ~ 10⁻¹⁹ m²) — and ionize where electron density is high enough, forming the **ionization front** separating the neutral gas region from the plasma. This makes neutrals the primary **fueling mechanism**: gas puffing at the edge or neutral beams penetrate as neutrals and deposit their particles where they ionize. They also dominate **edge opacity**: neutral-hydrogen Lyman-α is optically thick at edge densities, radiating much of the edge power and contributing to detachment (§7.4.7). Neutral-related diagnostics — charge-exchange spectroscopy (CXRS), Balmer-series emission, Lyman-α imaging — are the workhorse edge diagnostics of Part 8; neutrals also mediate the density limit indirectly, since the Greenwald limit correlates with edge radiation and neutral penetration (Level A–B; src: [D36-B48], [D36-B46], [D36-B53], [D36-B97]).

---

## 7.5 Fusion phenomena

Ch. 7.5 treats the phenomena of thermonuclear fusion itself — the energy-release physics that motivates magnetic confinement (§7.4) and inertial confinement, and the gain criteria that define whether a plasma produces net energy. The organizing concepts are the **Lawson criterion** and the distinction between **plasma gain Q** (fusion power / plasma heating power) and **engineering gain** (electric output / electric input).

### 7.5.1 Lawson criterion: D-T vs D-D vs advanced fuels; Q and engineering gain

The **Lawson criterion** (§5.5.1, B11) follows from equating fusion power production to losses: for a plasma with ion density n, temperature T, confinement time τ_E, fusion energy per reaction E_fus, and reactivity ⟨σv⟩(T), self-sustained burn requires

n²⟨σv⟩(T) E_fus V / 4 ≥ n k_B T V / τ_E  →  **n τ_E T ≥ (const)/⟨σv⟩(T)**,

the **triple product**. For D-T ignition (Q = ∞, alpha self-heating) the required triple product is ~3×10²¹ keV·s·m⁻³ (Level B; src: [D36-B46], [D36-B66]); for a given Q the required product scales as (Q+1)/Q, so Q = 10 needs roughly a third of the ignition value. The criterion's temperature dependence is subtle: ⟨σv⟩(T) rises steeply with T, so the triple product *required* falls with T, but the achievable τ_E·n product falls with T (transport worsens), producing an optimal burn temperature — **~15 keV for D-T**, where the fusion reactivity peaks near ~64 keV but losses have grown too large.

Fuel choice changes everything: **D-D** reactions have optimum T ~ 50 keV and ⟨σv⟩ ~ two orders of magnitude below D-T at their respective optima — the required triple product is roughly an order of magnitude higher, making D-D far harder to ignite. **Advanced fuels** (D-He³, p-B¹¹) are worse still: p-B¹¹ is aneutronic but needs T ~ 300 keV where ⟨σv⟩ is minuscule; the aneutronic advantage does not compensate. **Q vs gain**: plasma gain Q = P_fus/P_heat is what the Lawson criterion constrains; engineering gain G = η_e P_fus/(P_heat/η_heat + P_wall) includes all efficiency losses — typically η_e ~ 30–40%, heating efficiency ~50–80%, and recirculating power — so even Q = 10 plasmas may have G < 1. ITER's Q = 10 target is the first step toward a demonstrable G > 1; DEMO-scale plants need Q ~ 20–30+ for economic viability (Level A–B; src: [D36-B46], [D36-B66], [D36-B23], [D36-B62]).

### 7.5.2 Magnetic confinement ignition physics: the Q = 10 ITER target

**ITER** (B23) is the flagship magnetic-confinement experiment: a tokamak of major radius 6.2 m, minor radius 2.0 m, toroidal field 5.3 T, plasma current ~15 MA, designed to produce **P_fus ≈ 500 MW from P_aux ≈ 50 MW → Q = 10** in D-T pulses of ~400–500 s. The physics is self-heating ignition physics: the 3.5 MeV alpha particles from D-T fusion carry ~20% of the 17.6 MeV reaction energy; if the alpha energy is confined within the plasma (~the alpha slowing-down time), it heats the plasma and reduces the required auxiliary power — the feedback that makes Q = 10 achievable where Q = ∞ (ignition proper) remains the goal of subsequent machines.

The operational physics adds constraints beyond the core: the **H-mode pedestal** (§7.4.2) stores a significant fraction of stored energy; **ELMs** must be controlled to keep divertor loads acceptable (§7.4.7); **disruptions** must be rare and tolerable (§7.3.6); and the **density limit** (Greenwald, B97) bounds the operating density. ITER's mission is thus not merely to hit Q = 10 but to demonstrate the integrated physics — confinement, stability, heating, exhaust, materials — needed for a fusion power plant; its first plasma and first D-T operations are scheduled for the mid-2020s (Level A; src: [D36-B23], [D36-B96], [D36-B97], [D36-B82]).

### 7.5.3 Inertial confinement: hot-spot vs fast-ignition; gain amplification

**Inertial confinement fusion (ICF)** compresses a small fuel capsule to high density and temperature on a nanosecond timescale, using the fuel's own inertia to confine it — the confinement time is the implosion/stagnation time (~100 ps), so Lawson's criterion is met not by high τ_E but by extreme n·T. Two architectures:

The **hot-spot** scheme — the NIF/OMEGA approach — uses laser or X-ray drive to implode a capsule, forming a central hot spot (~4–5 keV, ρR ~ 0.3 g/cm²) surrounded by a dense cold fuel layer (~keV density·areal density ~1 g/cm²). The hot spot ignites first; its alpha particles heat the surrounding cold fuel, which then burns — **burn propagation** through the dense shell. **Fast ignition** decouples compression from ignition: a capsule is compressed to high density without ignition, then a separate short-pulse laser (or particle beam) deposits energy in a small ignitor region to trigger burn — potentially more efficient but with unsolved fast-electron transport problems (§7.5.7). The **gain** G = fusion yield / driver energy: NIF's December 2022 shot (B21) produced ~3.15 MJ of fusion yield from 2.05 MJ of laser energy — **target gain ~1.5 and fuel gain > 1**, the first laboratory demonstration of fusion gain exceeding unity. However, wall-plug efficiency (laser ~1–2% efficient) means the *engineering* gain remains far below 1 — the gap between target gain and plant gain is the central ICF challenge (Level A; src: [D36-B21], [D36-B22], [D36-B62], [D36-B63]).

### 7.5.4 Hohlraum physics: X-ray drive symmetry and laser–plasma coupling

In **indirect drive**, the capsule does not see the laser directly: the laser illuminates a **hohlraum** — a high-Z (gold) cavity ~mm in size — whose inner walls convert laser energy to thermal X-rays at T_r ~ 300 eV. The capsule, suspended inside, is driven by the X-ray bath — this smooths the drive and decouples implosion symmetry from laser beam structure. The hohlraum physics is rich: laser–plasma instabilities (SRS, SBS, filamentation, CBET) scatter and absorb laser energy before it reaches the wall; the X-ray conversion efficiency is ~10–15%; and **drive symmetry** — the uniformity of X-ray flux on the capsule — is controlled by laser pointing, power balance, and hohlraum geometry, and is the dominant determinant of implosion quality (§7.5.6). The hohlraum is simultaneously an energy converter, a symmetry controller, and a source of X-ray preheat — a central and still-evolving element of ICF design (Level A; src: [D36-B62], [D36-B63], [D36-B21]).

### 7.5.5 Implosion physics: ablation, adiabatic compression, hot-spot formation

The implosion is a **rocket**: laser or X-ray energy ablates the capsule's outer layer, and the ablation pressure (~hundreds of Mbar) drives the remaining shell inward at ~350–400 km/s, reaching convergence ratios ~30–40. The compression is **adiabatic** — parameterized by α ≈ 3–4 in the fuel adiabat P ∝ ρ^α — meaning the fuel heats less than it compresses; minimizing α while reaching sufficient density is the core implosion-design problem. Shock timing — the sequence of shocks that compress and ignite the fuel — must be controlled to ~10 ps to assemble the hot spot symmetrically.

**Hot-spot formation** occurs at stagnation: the imploding shell decelerates on the hot fuel it has compressed, kinetic energy converts to thermal energy, and a central hot spot forms at ~4–5 keV with ρR ~ 0.3 g/cm² — enough areal density that alpha particles deposit their energy locally (the alpha range in compressed DT is ~0.3–0.5 g/cm², so the hot spot must exceed this for self-heating; the dense shell has ρR ~ 1 g/cm²). The yield then depends exponentially on hot-spot temperature and areal density — the ignition cliff — which is why implosion symmetry and stability (§7.5.6) are so critical (Level A; src: [D36-B62], [D36-B63], [D36-B21], [D36-B22]).

### 7.5.6 Hydrodynamic instabilities in ICF: RT, RM, Richtmyer–Meshkov, feedthrough

ICF implosions are hydrodynamically violent and violently unstable. The dominant instability is **Rayleigh–Taylor (RT)**: the dense shell decelerating on the hot fuel, and the ablation front accelerating the shell, are RT-unstable — the effective gravity g_eff ~ v_imp²/R ~ 10¹⁵–10¹⁶ m/s² with wavenumbers k ~ 10⁵–10⁶ m⁻¹ give growth rates γ = √(k g_eff) ~ 10⁹–10¹⁰ s⁻¹ — e-folding in ~100 ps, i.e., during the implosion. RT grows from seeds: laser imprint (nonuniform ablation pressure), capsule surface roughness, and the **Richtmyer–Meshkov** instability (impulsive acceleration at shock passage through density interfaces) and **Rayleigh–Taylor** at the shell-fuel interface; **feedthrough** carries outer-surface perturbations through the shell to the fuel interface. The nonlinear result is shell breakup, mix of cold fuel into the hot spot (quenching ignition), and asymmetry.

Mitigation strategies: the **high-foot** design (B22) — higher adiabat, lower convergence, reduced RT growth at the cost of lower compressibility — demonstrated on NIF; doped layers and graded-density ablator designs; improved laser smoothing (SSD, plasma mirrors); and precision capsule fabrication. The instability physics is a direct application of classical hydrodynamic stability theory to extreme parameters — the same RT physics that governs supernovae and the atmosphere, scaled to ns and Gbar pressures (Level A; src: [D36-B62], [D36-B63], [D36-B22], [D36-B59]).

### 7.5.7 Fast ignition: relativistic electron transport and cone-guided vs cone-free

In the **fast-ignition** scheme, a petawatt-class short-pulse laser (or particle beam) generates a beam of relativistic electrons (~MeV) that must transport through the dense compressed fuel (~100–300 g/cm³) to deposit ~10–20 kJ in a small ignitor region — triggering burn in fuel compressed to high density but below ignition. The physics problem is **transport**: the relativistic electron beam diverges, loses energy to collisions and radiation, and couples inefficiently — measured **coupling efficiencies are ~10–30%** (Level B–C; src: [D36-B33], [D36-B34]). Two geometries: **cone-guided**, where a cone embedded in the capsule guides the ignitor pulse to the fuel (but the cone introduces asymmetry and preheat problems); **cone-free**, where the ignitor beam is focused through the compressed fuel directly (requires extraordinary pointing and transport). Fast ignition remains experimentally unproven at ignition scale — integrated experiments on OMEGA and NIF have demonstrated components (electron transport, heating of compressed fuel) but not ignition; it is an active but high-risk research direction (Level C; src: [D36-B62], [D36-B33], [D36-B63]).

### 7.5.8 Magneto-inertial fusion: liner implosion, Z-pinch drive, spheromak compression

**Magneto-inertial fusion (MIF)** combines magnetic confinement's high β with ICF's rapid compression: a magnetized plasma target (FRC, spheromak, or Z-pinch plasma) is compressed by an imploding liner or Z-pinch — the liner's kinetic energy and magnetic pressure do the work of ICF drivers, but the target retains magnetic confinement during compression. The **Z machine** (B25) at Sandia implodes wire arrays to produce intense X-ray and Z-pinch radiation that compresses ICF capsules — an intermediate between pure Z-pinch and ICF. Other concepts: **Helion's** FRC compression with direct energy conversion; **Zap Energy's** sheared-flow-stabilized Z-pinch (using velocity shear to suppress kink modes — a novel stability solution); **First Light Fusion's** projectile-driven compression. Most MIF concepts are at the conceptual/early-experimental stage with no published ignition-scale results — Level B–C for the physics, Level C–D for viability (src: [D36-B25], [D36-B46], [D36-B48]).

### 7.5.9 IEC/Fusor physics: electrostatic confinement, recirculation, and limits

**Inertial electrostatic confinement (IEC)** — the Farnsworth–Hirsch **fusor** and Bussard's **polywell** — confines plasma electrostatically: a grid (fusor) or magnetically confined electron cloud (polywell) creates a potential well confining ions to the center. The physics is elegant but limited: the **recirculation problem** (Bussard, B24) — ions must recirculate through the center many times to collide, but grid-intercept losses and electron-confinement requirements limit the achievable n–T product. Fusors reliably produce ~10⁹–10¹¹ neutrons/s — useful neutron sources but far below energy breakeven; polywells have never demonstrated the necessary electron confinement. IEC is a niche concept — scientifically interesting, practically limited — with no credible path to energy gain under current understanding (Level B–C; src: [D36-B24], [D36-B46]).

---

## 7.6 Space and heliospheric phenomena

Part 7b now leaves the laboratory for the heliosphere. §7.6 surveys the plasma phenomena of the Sun–Earth system — the natural plasma laboratory that provided most of plasma physics's early evidence and continues to provide the most extreme accessible plasmas. The treatments are phenomenological; the space-plasma texts of [D36-B43], [D36-B44], [D36-B60], [D36-B61], [D36-B64] carry the full physics.

### 7.6.1 Solar wind: Parker spiral, fast and slow wind, coronal holes

Eugene Parker's 1958 prediction (B14) — that the Sun's hot corona must expand supersonically into interplanetary space, carrying its magnetic field outward — was confirmed by **Mariner 2** in 1962 (B84): a continuous supersonic wind at ~400–800 km/s, temperature ~10⁵–10⁶ K, density ~5–10 cm⁻³ at 1 AU. Because the Sun rotates while the wind flows radially, the field lines wind into the **Parker spiral** — an Archimedean spiral with ~45° angle at Earth's orbit — and the wind is organized into **fast wind** (~700–800 km/s) from **coronal holes** (open-field regions) and **slow wind** (~350–450 km/s) from the streamer belt near the heliospheric current sheet. The wind carries the Sun's magnetic flux into the heliosphere, draping it around planetary magnetospheres and shaping the entire heliospheric plasma environment (Level A; src: [D36-B14], [D36-B84], [D36-B64], [D36-B43]).

### 7.6.2 Magnetosphere: bow shock, magnetopause, magnetotail, plasmasphere

Earth's magnetic field carves a cavity in the solar wind — the **magnetosphere**. The supersonic wind first encounters the **bow shock** (standoff ~15–20 Earth radii subsolar, Alfvén Mach number ~6–8) where it is decelerated and heated to ~10⁷ K; downstream, the **magnetosheath** separates the shocked plasma from the **magnetopause**, the boundary where solar-wind dynamic pressure ρv² balances magnetospheric magnetic pressure B²/2μ₀ — the pressure-balance surface that moves inward and outward with solar-wind gusts. On the nightside the field stretches into the **magnetotail**, extending hundreds of Earth radii, with a **neutral sheet** of oppositely directed field lines where reconnection occurs (§7.6.6); the **plasmasphere** is the cold, dense inner region corotating with Earth; the **cusps** are the open-field funnel regions over the poles where solar-wind plasma enters directly (Level A; src: [D36-B64], [D36-B43], [D36-B60]).

### 7.6.3 Van Allen belts: radiation belts and pitch-angle scattering

The **Van Allen radiation belts** — discovered by Explorer 1/3 in 1958 and characterized by Van Allen, Frank & Kennel (B85) — are toroidal regions of trapped energetic particles: the **inner belt** (~1.5–3 R_E) holds ~10–100 MeV protons; the **outer belt** (~3–10 R_E) holds ~100 keV–7 MeV electrons. Trapping is magnetic-mirror confinement (§7.4.5) in the dipole field: particles bounce between hemispheres, executing azimuthal drift around Earth. The belts are dynamic — **pitch-angle scattering** by plasma waves (whistlers, EMIC waves) scatters particles into the loss cone, producing microbursts, relativistic electron dropouts, and auroral precipitation; the **slot region** between the belts is formed by wave-driven scattering; and the **South Atlantic Anomaly** is where the inner belt dips closest to Earth's surface. The belts are both a scientific laboratory (wave-particle interactions) and a space-weather hazard (satellite damage, astronaut exposure) (Level A; src: [D36-B85], [D36-B64], [D36-B61]).

### 7.6.4 Auroras: particle precipitation, Alfvén waves, field-aligned currents

The **aurora** is the visible signature of magnetosphere–ionosphere coupling: energetic electrons (~1–10 keV) precipitate along magnetic field lines into the polar ionosphere, exciting atmospheric atoms. The precipitation is organized by **field-aligned currents** (Birkeland currents) — currents flowing along field lines between magnetosphere and ionosphere — and the acceleration mechanisms include quasi-static parallel potentials and **Alfvén-wave acceleration** (B93): shear Alfvén waves developing parallel electric fields that accelerate electrons — the kinetic Alfvén wave physics of §7.1.7 applied to the auroral problem. Auroras are conjugate — nearly identical in both hemispheres — confirming the field-line connection, and their dynamics trace substorm injections (§7.6.5); the related **auroral kilometric radiation** is the electron-cyclotron maser emission of §7.1.6 produced by the same loss-cone distributions (Level A; src: [D36-B93], [D36-B64], [D36-B61]).

### 7.6.5 Substorms: loading, onset, dipolarization, injections

The **magnetospheric substorm** is the explosive energy-release cycle of the magnetotail: solar-wind energy is stored in the stretched tail lobe field (**loading** or growth phase, ~30–60 min), then released explosively at **onset** — magnetic reconnection in the near-Earth neutral line produces earthward plasma flows (**dipolarization fronts**) and particle **injections** into the inner magnetosphere, brightening auroras and intensifying currents. The canonical model is the **NENL (near-Earth neutral line) model** (B92): reconnection onset at ~20–30 R_E loads magnetic flux downtail and produces the observed flow braking and dipolarization; Lui's synthesis (B91) and Baker's NENL review place onset near the transition between dipole-dominated and tail-dominated field. The substorm is the space-plasma analogue of a solar flare: stored magnetic energy released by reconnection — the same Sweet–Parker/Hall/plasmoid physics of §7.2.6 applied to Earth's tail (Level A; src: [D36-B91], [D36-B92], [D36-B64], [D36-B15]).

### 7.6.6 Magnetic reconnection in space: magnetopause, magnetotail, solar corona

**Dungey's 1961 model** (B15) — magnetopause reconnection on the dayside and magnetotail reconnection on the nightside forming an open–closed convection cycle — remains the organizing framework for space reconnection. The **magnetopause** reconnection (component merging) transfers solar-wind magnetic flux into the magnetosphere, driving convection; the **magnetotail** reconnection (near-Earth neutral line) powers substorms; **coronal** reconnection powers flares and CMEs (§7.6.7). The MMS mission (B31) has directly observed the electron-scale physics — the electron diffusion region, crescent distributions, the Hall quadrupole — confirming the kinetic reconnection physics of §7.2.6 in the collisionless regime, with observed inflow rates ~0.01–0.1 v_A consistent with Hall and plasmoid-mediated reconnection (B87–B90). Reconnection is thus the universal mechanism connecting solar-wind energy input to magnetospheric dynamics, ionospheric currents, and auroral precipitation (Level A; src: [D36-B15], [D36-B31], [D36-B91], [D36-B92], [D36-B87], [D36-B88], [D36-B89], [D36-B90]).

### 7.6.7 Solar flares and CMEs: energy release and particle acceleration

**Solar flares** are the most energetic events in the heliosphere after supernovae: magnetic free energy stored in active-region fields (~10²⁵ J for X-class events; Level B) is released in minutes by reconnection in the corona — the same physics as substorms but on solar scales, with coronal Alfvén speeds ~1000 km/s and Lundquist numbers ~10¹²–10¹⁴. The energy appears as thermal plasma heating (~10⁷ K), nonthermal electron beams (bremsstrahlung X-rays, gyrosynchrotron microwaves), and particle acceleration to GeV energies — the solar energetic particle (SEP) events that are a space-weather hazard. **Coronal mass ejections (CMEs)** are the bulk plasma expulsion: ~10¹²–10¹³ kg of magnetized plasma ejected at ~400–2500 km/s — the driver of the largest geomagnetic storms when directed at Earth. The flare–CME connection — reconnection both accelerates particles and ejects flux — is a central problem of heliospheric physics (Level A–B; src: [D36-B64], [D36-B65], [D36-B61], [D36-B60]).

### 7.6.8 Interplanetary shocks and Forbush decreases

**Interplanetary (IP) shocks** are the solar-wind analogues of planetary bow shocks: driven by fast CMEs and corotating interaction regions (CIRs — the compression of slow wind by following fast wind), they propagate outward through the Parker spiral, steepening as they sweep up slower wind ahead. IP shocks accelerate particles (diffusive shock acceleration — the mechanism of galactic cosmic rays, §7.7.3) and compress the heliospheric magnetic field, producing **solar energetic particle (SEP)** events and **geomagnetic storms** when they reach Earth. A characteristic signature is the **Forbush decrease** — a temporary ~5–30% drop in galactic cosmic-ray intensity as the shock's enhanced magnetic field excludes cosmic rays from the inner heliosphere — a direct demonstration of magnetic shielding in a plasma (Level A–B; src: [D36-B64], [D36-B61], [D36-B60]).

### 7.6.9 Ionosphere–magnetosphere coupling and space weather

The **ionosphere** — Earth's partially ionized upper atmosphere (~100–1000 km) — is the load that closes the magnetospheric current system: field-aligned (Birkeland) currents flow between the magnetosphere and ionosphere, closing through horizontal ionospheric currents (the auroral electrojet). **Joule heating** by these currents and particle precipitation modify radio propagation (GPS/GNSS accuracy), induce **geomagnetically induced currents (GICs)** in power grids and pipelines during storms, and drive the space-weather impacts that motivate heliophysics research. The coupling is mediated by Alfvén waves carrying field-aligned currents and by ionospheric conductivity — a boundary-layer problem where magnetospheric MHD meets atmospheric physics (Level A; src: [D36-B61], [D36-B64], [D36-B60]).

### 7.6.10 Dusty plasmas in space, pickup ions, and cometary plasma

Three additional space-plasma phenomena: **dusty plasmas** — charged dust grains in the solar system (lunar levitated dust, Saturn's rings, cometary comae) form Yukawa-coupled plasmas where the grain charge (~10³–10⁵ e) dominates dynamics — the space application of §7.8.1 (Mendis & Rosenberg B28); **pickup ions** — interstellar neutrals that penetrate the heliopause, ionize in the solar wind, and are picked up by the interplanetary magnetic field into a ring-beam distribution — the IBEX mission's discovery of the interstellar neutral flow; and **cometary plasma** — the ionized coma interacts with the solar wind to form a plasma tail that follows the IMF direction, visibly separated from the anti-sunward dust tail, with pickup, charge exchange, and IMF-sector-driven tail disconnections (Level A–B; src: [D36-B28], [D36-B64], [D36-B60]).

---

## 7.7 Astrophysical plasma phenomena (overview with cross-references)

§7.7 surveys the plasma phenomena of astrophysics — the cosmos as plasma laboratory. This is an overview: authoritative treatments live in the astrophysics domains (D31–D34), and the emphasis here is on plasma mechanisms and cross-domain boundaries (Level A; src: [D36-B70]).

### 7.7.1 Solar corona heating problem: Alfvén waves vs nanoflares vs MHD turbulence

The **coronal heating problem** is the most famous unsolved problem in plasma astrophysics: the solar corona is ~1–3 MK while the photosphere below is ~5800 K — temperature *increases* outward through the transition region, requiring an energy flux of ~100–300 W/m² deposited in the corona. Candidate mechanisms: **Alfvén-wave heating** — photospheric motions launch Alfvén waves that dissipate through turbulence and phase mixing; **nanoflares** (Parker's hypothesis) — countless tiny reconnection events heating the corona stochastically; **MHD turbulence** — the Goldreich–Sridhar cascade (§7.7.3); and **magnetic reconnection** — the same physics as §7.6.6–7.6.7. The problem remains open — the relative contributions of wave heating and reconnection are debated — and is a flagship open problem (§12.1.7) (Level A for the problem, B–C for candidate mechanisms; src: [D36-B65], [D36-B64], [D36-B29], [D36-B70]).

### 7.7.2 Stellar winds and coronal mass ejections

The **solar wind is the archetype of stellar winds**: Parker's hydrodynamic wind theory (1958) explains the supersonic expansion of a star's hot corona through the critical-point solution of the transonic flow equations — the same physics that drives winds from all cool stars (and, modified for radiation pressure, from hot massive stars). **Coronal mass ejections** are the stellar analogue of solar CMEs: magnetized plasma eruptions that carry mass and angular momentum away from the star, shaping circumstellar environments and (for the Sun) driving space weather. Stellar winds and CMEs are stellar astrophysics (D32) with plasma-physics mechanisms (B70); the plasma physics of wind acceleration — wave heating, radiation pressure, magnetic driving — is shared with the solar wind of §7.6.1 (Level A; src: [D36-B70], [D36-B65], [D36-B60]).

### 7.7.3 Interstellar medium: phases, turbulence, cosmic-ray confinement

The **interstellar medium (ISM)** is the galaxy's plasma: ~10⁴–10⁶ K gas in multiple phases — molecular clouds (~10–20 K, dense, self-gravitating), cold neutral medium (~100 K), warm neutral and ionized media (~8000 K), and hot ionized medium (~10⁶ K, supernova-heated) — threaded by magnetic fields (~µG) and turbulent at all scales. The ISM's turbulence is the Goldreich–Sridhar (GS95, B29) strong Alfvénic turbulence — anisotropic cascade with k_⊥ ≫ k_∥ — which is also the paradigm for magnetized turbulence generally (the same physics as solar-wind turbulence and tokamak microturbulence, §7.3.4). **Cosmic-ray confinement** — the scattering of relativistic particles by MHD turbulence and self-generated waves — keeps galactic cosmic rays confined for ~10⁷ years; the acceleration mechanism (diffusive shock acceleration at supernova remnants) is the same physics as IP shocks (§7.6.8). ISM structure and star formation belong to D31/D32; the plasma physics of its phases, turbulence, and confinement is the subject here (Level A–B; src: [D36-B29], [D36-B70], [D36-B64]).

### 7.7.4 Accretion disks, pulsar magnetospheres, and relativistic jets → D34

Three high-energy astrophysical plasmas are deferred to **D34 (Black Hole Physics and Relativistic Astrophysics)** as their authoritative home: **accretion disks** — the Shakura–Sunyaev (B27) thin-disk model and its magnetorotational-instability (MRI) turbulence, which is the plasma-physics mechanism of angular-momentum transport; **pulsar magnetospheres** — rotating-neutron-star magnetospheres with pair-plasma-filled magnetospheres accelerating particles to TeV energies (§7.8.4); and **relativistic jets** — the collimated, superluminal outflows powered by magnetic extraction from black holes and accretion disks (Blandford–Znajek/Znajek–Payne mechanisms). The plasma physics shared here: MHD in extreme gravity, pair plasmas, relativistic reconnection, and kinetic turbulence — the same equations as §§7.1–7.6 at relativistic energies (Level A for the physics, deferred to D34 for astrophysical detail; src: [D36-B27], [D36-B34], [D36-B70]).

### 7.7.5 Intracluster medium and cosmic rays → D31/D48

The **intracluster medium (ICM)** — the plasma filling galaxy clusters — is the largest plasma structure in the universe: T ~ 10⁷–10⁸ K, n ~ 10³ m⁻³, β ~ 100–1000 (gas-pressure dominated), emitting X-ray bremsstrahlung, turbulent, and magnetized at ~µG. The ICM's physics — hydrostatic equilibrium, conduction, viscosity, turbulence, and the AGN feedback that heats it — is cluster astrophysics (D31); the plasma physics is the same MHD and kinetic theory as §7.2–7.3 at astrophysical parameters. **Cosmic rays** — the relativistic particle component of the ISM and ICM — are confined and accelerated by MHD turbulence and shocks (§7.7.3); their energy density (~1 eV/cm³) is comparable to the thermal and magnetic energies of the ISM, making them a dynamically important plasma component — the subject of D31 (astrophysical) and D48 (dark-sector connections) (Level A–B; src: [D36-B70], [D36-B29], [D36-B64]).

### 7.7.6 Quark–gluon plasma as extreme plasma state → D39/D22

At the extreme of plasma physics, the **quark–gluon plasma (QGP)** — the deconfined state of quarks and gluons produced at T ~ 2×10¹² K (kT ~ 150–200 MeV) in relativistic heavy-ion collisions — is a plasma in the most literal sense: a charged-particle ensemble with collective electromagnetic and color interactions. Its physics — nearly perfect fluidity (η/s ~ ℏ/4π, the quantum lower bound), chiral magnetic effect (Level D — speculative, unconfirmed), jet quenching — is the subject of D39 (chemical physics) and D22 (particle physics); the plasma-physics connection is the formal analogy between QGP transport and ordinary plasma transport, and the shared methods of relativistic kinetic theory. This section marks the boundary — QGP is a nuclear/particle physics topic with plasma-physics methodology, not a plasma-physics phenomenon per se (Level A for QGP existence, D for chiral effects; src: [D36-B70]).

---

## 7.8 Complex, dusty, ultracold, quantum plasmas

§7.8 treats the plasma regimes where the assumptions of §§7.1–7.7 break down or extend: strong coupling, extreme fields, quantum effects, and non-Maxwellian distributions. These are the frontiers where plasma physics meets condensed-matter, atomic, and quantum physics.

### 7.8.1 Dusty plasmas: charging, waves, crystallization, and PK-4/ISS experiments

**Dusty plasmas** contain massive charged grains (10⁶–10¹² amu, charge ~10³–10⁵ e) in addition to electrons and ions — found in space (lunar dust, Saturn's rings), processing plasmas, and laboratory devices. The grains charge by collecting electron and ion currents (plus secondary emission and photoemission), reaching a floating potential ~2–3 T_e/e below the plasma potential. Because the grain mass is enormous, dust dynamics are slow — dust-acoustic waves and dust-lattice waves are directly observable. The inter-grain interaction is **Yukawa-screened**: φ(r) = Q²/(4πε₀r) e^{-r/λ_D}, characterized by the coupling parameter Γ = Q²/(4πε₀a k_B T) (a = Wigner-Seitz radius) and screening κ = a/λ_D — the dusty-plasma phase diagram spans gas, liquid, and crystal phases, with **hexagonal Coulomb crystallization** observed when Γ exceeds ~100–200 (depending on κ). The **PK-4/PKE-Nefedov** experiments on the ISS provide microgravity studies — the cleanest realization of Yukawa-system phase transitions — and dusty plasmas exhibit shock waves, voids, and nonlinear waves inaccessible in ordinary plasmas (Level A–B; src: [D36-B28], [D36-B46], [D36-B55]).

### 7.8.2 Complex plasmas: Yukawa systems, phase transitions, kinetic theory

**Complex plasmas** generalize the dusty-plasma problem: the Yukawa (screened-Coulomb) interaction defines a one-component plasma (OCP) with tunable coupling — the canonical strongly coupled system. The phase diagram in (Γ, κ) space contains fluid, crystalline (bcc/fcc/hexagonal), and possibly exotic phases; the kinetic theory of Yukawa systems — generalized hydrodynamics, mode-coupling theory, and molecular dynamics — is a bridge between plasma physics and condensed-matter statistical mechanics. Complex plasmas are the accessible laboratory realization of strongly coupled matter — the same physics that governs the interiors of white dwarfs and neutron-star crusts at Γ ~ 10²–10³ — making them a testbed for extreme-matter physics (Level A–B; src: [D36-B28], [D36-B55], [D36-B7]).

### 7.8.3 Ultracold neutral plasmas: photoionized Sr/Yb and strong coupling

**Ultracold neutral plasmas (UCNPs)** are created by photoionizing laser-cooled atoms (Sr, Yb) — the atoms are first cooled to ~µK in a magneto-optical trap, then a laser pulse ionizes a fraction, producing a plasma with electron temperature ~1–1000 K and ion temperature ~mK–K — the coldest plasmas ever made. The ions are strongly coupled (Γ up to ~100–200, approaching crystallization); the electrons are weakly coupled but degenerate at the lowest temperatures. UCNPs exhibit unique phenomena: **self-similar plasma expansion** (the plasma expands because electron pressure exceeds ion thermal pressure, cooling adiabatically), **Rydberg blockade** effects at high density, and the approach to **quantum degeneracy** at the lowest temperatures — the boundary between classical plasma physics and quantum plasma physics. UCNPs are a laboratory for strong-coupling and quantum-plasma physics impossible in hot plasmas (Level A; src: [D36-B30]).

### 7.8.4 Pair plasmas: e⁺e⁻ symmetry, pulsar magnetospheres, and laboratory pair plasmas

**Pair plasmas** — electron–positron plasmas — are the most symmetric plasma possible: equal masses and opposite charges eliminate the ion–electron asymmetry that underlies most plasma phenomena (no separate ion acoustic speed, symmetric cyclotron motion). Pair plasmas are invoked in **pulsar magnetospheres** and **gamma-ray bursts** — neutron-star magnetospheres are thought to be pair-dominated, filled by photon-photon pair-production cascades — and possibly in the early universe. Laboratory pair plasmas are produced by intense lasers or colliders but remain low-density and short-lived; **confinement of a pair plasma remains an unsolved problem** (§12.1.8), and the scale separation limits astrophysical analogies. Pair-plasma physics is a research frontier at the intersection of plasma physics, QED, and astrophysics (Level B–C; src: [D36-B34], [D36-B70], [D36-B46]).

### 7.8.5 Relativistic plasmas: beam-driven, laser-driven, and radiation-reaction effects

**Relativistic plasmas** — where particle energies exceed mc² or field strengths approach the Schwinger limit — arise in laser-plasma interactions (intensities >10¹⁸ W/cm²), astrophysical environments (pulsar magnetospheres, GRB jets), and beam-plasma systems. The physics extends MHD and Vlasov theory to relativistic energies: relativistic mass increase modifies the plasma frequency and Alfvén speed; **radiation reaction** (synchrotron and curvature radiation) becomes a dominant energy-loss channel; **quantum electrodynamics** enters through pair production and photon emission in strong fields; and **wakefield acceleration** (Esarey–Schroeder–Leemans B33) uses plasma waves to accelerate electrons to GeV energies in cm-scale distances — the basis of plasma-based accelerators (D45). The **strong-field electrodynamics** of Pukhov (B34) provides the theoretical framework; relativistic plasma physics is a frontier connecting plasma physics, laser science, and high-energy astrophysics (Level A for laser-plasma physics, B–C for astrophysical applications; src: [D36-B33], [D36-B34], [D36-B70]).

### 7.8.6 Quantum plasma effects: degeneracy, spin, and quantum diffusion

**Quantum plasma effects** become important when the thermal de Broglie wavelength is comparable to interparticle spacing (degeneracy, T < T_F), or when magnetic fields are strong enough that Landau-level spacing exceeds kT. In **degenerate plasmas** — white-dwarf and neutron-star interiors, laser-compressed matter — Fermi pressure replaces thermal pressure and the Vlasov equation gives way to quantum kinetic theory (Wigner–Moyal equation, quantum hydrodynamics); **spin polarization** in strong fields modifies transport; **quantum diffusion** — Landau quantization — changes the dielectric response. These effects are primarily astrophysical and inertial-confinement relevant; in laboratory plasmas they are accessible only at the UCNP frontier (§7.8.3) or in ultracold atomic systems — the boundary where plasma physics meets quantum statistical mechanics (Level B; src: [D36-B70], [D36-B30], [D36-B55]).

---

## Worked example (Part 7 closure): Lawson criterion and fusion power for ITER D–T operation

As a quantitative application of §§7.5.1–7.5.2, evaluate the Lawson criterion and fusion power for ITER's design point. Parameters: n = 1.0×10²⁰ m⁻³ (line-averaged, D-T), T = 10 keV, τ_E = 3.7 s (IPB98(y,2) prediction for ITER), V ≈ 840 m³, ⟨σv⟩(10 keV) ≈ 1.1×10⁻²² m³/s for D-T (standard evaluated nuclear data), E_fus = 17.6 MeV = 2.82×10⁻¹² J.

**Step 1 — Triple product:** n τ_E T = 1.0×10²⁰ m⁻³ × 3.7 s × 10 keV = **3.7×10²¹ keV·s·m⁻³** — comparable to the ~3×10²¹ ignition threshold (Level B; [D36-B46], [D36-B66]), consistent with ITER's design margin: Q = 10 requires roughly a third of the ignition triple product, and ITER operates near the ignition boundary but below it.

**Step 2 — Fusion power:** P_fus = n²⟨σv⟩E_fus V / 4 (the /4 accounts for n_D = n_T = n/2 for a 50–50 D-T mix). = (10²⁰)² × 1.1×10⁻²² × 2.82×10⁻¹² × 840 / 4 = (10⁴⁰ × 1.1×10⁻²²) × 2.82×10⁻¹² × 840 / 4 = 1.1×10¹⁸ × 2.82×10⁻¹² × 840 / 4 = 1.1×10¹⁸ × 2.37×10⁻⁹ / 4 = 2.6×10⁹ / 4 ≈ **6.5×10⁸ W ≈ 650 MW**.

This is ~30% above ITER's 500 MW design target — the discrepancy is expected because the line-averaged n and T are lower than peak values, ⟨σv⟩ is evaluated at a single T while the real plasma has a temperature profile, and the simple formula ignores profile effects and alpha heating feedback. The correct interpretation: ITER's design point sits at ~500 MW because the *effective* triple product (profile-averaged) is below the idealized flat-profile estimate — the Lawson criterion is satisfied in the core but not uniformly.

**Step 3 — Gain:** Q = P_fus/P_aux = 500 MW / 50 MW = **10** by design (B23). The alpha heating power P_α = (3.5/17.6) × P_fus ≈ 0.2 × 500 = **100 MW** — the self-heating that reduces auxiliary power requirements. For ignition (Q = ∞), P_α alone must balance losses; ITER is designed so P_α ~ P_loss, placing it at the threshold of alpha-heated operation.

**Step 4 — Engineering gain estimate:** if electric conversion efficiency η_e ~ 40% and recirculating power for heating is P_heat = P_aux/η_heat ~ 50/0.6 ≈ 83 MW, then G ≈ η_e P_fus/(P_heat + P_wall) ~ 0.4 × 500/(83 + ~100) ≈ 200/183 ≈ **1.1** — marginally above breakeven for ITER-class parameters, illustrating why DEMO needs Q ~ 20–30 for economic viability.

**Unit checks:** n²⟨σv⟩ has units m⁻⁶·m³/s = m⁻³s⁻¹ (reaction rate density) ✓; ×E_fus (J) ×V (m³) /4 = J/s = W ✓; triple product nτT: m⁻³·s·keV = keV·s·m⁻³ ✓; P_α fraction 3.5/17.6 dimensionless ✓; Q dimensionless ✓.

**Figure 9 (D36-7.2).** Schematic of Earth's magnetosphere and the solar-wind interaction (not to scale). The solar wind flows from the left; Earth's dipole field (center) creates a bow shock at ~15 R_E subsolar, a magnetosheath, a magnetopause where solar-wind pressure balances magnetic pressure, and an extended magnetotail on the nightside with a neutral sheet. Trapped radiation belts occupy the inner magnetosphere (~1.5–10 R_E); field-aligned currents connect the magnetosphere to the polar ionosphere where auroras form. Reconnection sites are marked: dayside magnetopause merging and nightside magnetotail X-line. The heliospheric current sheet and Parker spiral are indicated schematically. The diagram illustrates the coupled MHD/kinetic physics of §§7.6.1–7.6.9: frozen-in flux draping, pressure balance, reconnection, wave-particle acceleration, and ionospheric closure. (Figure to be rendered in Part 13 archive; described here per corpus convention.)

---

## SESSION CONTINUITY RECORD — Installment 07

**Document:** PHYS-D36 · **Installment:** 07 · **Status at close:** Part 1 COMPLETE; Part 2 COMPLETE; Part 3 COMPLETE; Part 4 COMPLETE; Part 5 COMPLETE (§§5.1–5.6, compressed form); Part 6 COMPLETE (§§6.1–6.5); Part 7 COMPLETE (§§7.1–7.8, all chapters and leaves delivered across Installments 6–7).

**What is done:** Metadata header; Part 7b covering: compact toroids (§7.4.6 FRC/spheromak/RFP, Taylor relaxation, RFP dynamo); edge and divertor physics (§7.4.7 SOL, two-point model, heat flux, detachment, impurity seeding); plasma-material interaction (§7.4.8 sheath/Bohm criterion, sputtering, erosion/redeposition, materials choice, tritium retention); neutral gas and recycling (§7.4.9 recycling coefficient, neutral penetration, fueling, edge opacity); fusion phenomena (§7.5.1–7.5.9 Lawson criterion/D-T/D-D/advanced fuels/Q vs gain, ITER Q=10, ICF hot-spot/fast-ignition/NIF 2022, hohlraum physics, implosion physics, hydrodynamic instabilities RT/RM/Richtmyer–Meshkov, fast ignition, magneto-inertial fusion, IEC/Fusor); space and heliospheric phenomena (§7.6.1–7.6.10 solar wind/Parker spiral/Mariner 2, magnetosphere/bow shock/magnetopause/magnetotail, Van Allen belts, auroras/Alfvén-wave acceleration, substorms/NENL, space reconnection, solar flares/CMEs, IP shocks/Forbush decreases, ionosphere-magnetosphere coupling/space weather, dusty plasmas/pickup ions/cometary plasma); astrophysical plasma phenomena (§7.7.1–7.7.6 corona heating problem, stellar winds/CMEs, ISM phases/turbulence/cosmic rays, accretion disks→D34, ICM→D31/D48, QGP→D39/D22); complex and extreme plasmas (§7.8.1–7.8.6 dusty/complex/Yukawa plasmas, UCNP, pair plasmas, relativistic plasmas, quantum plasma effects); worked example (ITER Lawson criterion and fusion power with unit checks); Figure 9 (magnetosphere schematic).

**What Installment 08 must cover, in order:** Part 8 Experimental Foundations & Measurement (§§8.1–8.2: Langmuir/emissive/Mach probes, Thomson scattering, Faraday rotation, spectroscopy, interferometry, reflectometry, fast imaging, neutron diagnostics, ECE, HIBP, FIDA; magnetic diagnostics, equilibrium reconstruction, uncertainty analysis, benchmark experiments, large facilities, ICF facilities, space missions) + Part 9 Applications & Technological Implementations (§§9.1–9.4: magnetic confinement fusion/ITER/DEMO/CFETR/STEP, ICF/LIFE, magneto-inertial/Helion/Zap/FLF, IEC/Fusor, fusion-fission hybrid/tritium breeding; industrial plasma etching/deposition/spraying/displays/sources/waste/medicine; electric propulsion/space weather/plasma astrophysics instrumentation/ISRU; plasma astrophysics as cosmic laboratory, laboratory astrophysics, plasma accelerators→D45, plasma antennas, materials processing). **Part 8 must introduce diagnostic techniques systematically — each diagnostic's physical principle, measured quantity, resolution limits, and calibration; Part 9 must distinguish authoritative-home boundaries (D13 electronics, D40 medical, D43 applied, D45 accelerators) from plasma-physics content.**

**Citation keys used in this installment:** B14, B15, B21, B22, B23, B24, B25, B27, B28, B29, B30, B31, B32, B33, B34, B39, B43, B44, B46, B48, B53, B55, B60, B61, B62, B63, B64, B65, B66, B70, B82, B84, B85, B87, B88, B89, B90, B91, B92, B93, B96, B97, B98. **New gap-fill entries used:** B84 (Mariner 2 solar wind confirmation), B85 (Van Allen belts primary report), B91 (Lui substorm synthesis), B92 (Baker NENL substorm model), B93 (Lysak–Song auroral Alfvén-wave acceleration) — all reserved from Inst-06 for Part 7b space phenomena as planned. B71 (NRL Formulary) still avoided; all formulas cited to textbooks. Entries B71–B80 remain Stage-2-flagged for venue verification at Stage 4.

**Continuity constraints:** SI units throughout; eV↔K conversion stated in Inst-01 §1.1.5; evidence tags Level A–E inline; worked example uses CODATA constants (e = 1.602×10⁻¹⁹ C, m_i = 1.67×10⁻²⁷ kg for hydrogen) with explicit unit checks for every derived quantity; actual word count measured via `wc -w`. `sections_completed` gains "Part 7 §7.1–7.8 (complete)". `parts_completed` becomes [1,2,3,4,5,6,7]; `parts_in_progress` becomes []; `parts_pending` becomes [8,9,10,11,12,13,14,15]. `actual_words` cumulative becomes 43,606 + 8,051 = 51,657.

**NEXT GENERATION TASK:** Write `treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-08.md` covering Parts 8–9: §8.1–8.2 (diagnostics and experimental methods) + §9.1–9.4 (applications: fusion energy, industrial plasma, space propulsion, cross-disciplinary) per the list above; then update `00_metadata.json` (actual_words cumulative, sections_completed, parts_completed → [1..8,9], parts_in_progress → [], parts_pending → [10..15]).
