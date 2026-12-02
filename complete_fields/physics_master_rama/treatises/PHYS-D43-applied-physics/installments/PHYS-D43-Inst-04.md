---
title: "PHYSICS DOMAIN 43 — APPLIED PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/installments/PHYS-D43-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D43
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 43
domain_title: Applied Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,879 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 (of 12 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Undergraduate mechanics, thermodynamics, and materials science at statement level (D01, D06, D26–D28); vector and ODE fluency; statistics awareness"
related_domains: "PHYS-D01–D05, D06, D08–D11, D13, D26–D30, D36–D42, D44, D45"
mathematical_requirements: "ODEs/PDEs at usage level; vector/matrix algebra; Fourier analysis; probability and statistics; dimensional analysis; FEA usage-level literacy (theory → PHYS-D42)"
experimental_requirements: "Testing practice at engineering level (fatigue rigs, material characterization, NDE); foundational experiment → PHYS-D41"
---
# PHYSICS DOMAIN 43 — APPLIED PHYSICS

```
DOCUMENT ID:            PHYS-D43
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          43
DOMAIN TITLE:           Applied Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,879 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of 12 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Undergraduate mechanics, thermodynamics, and materials science at statement level (D01, D06, D26–D28); vector and ODE fluency; statistics awareness
PRIMARY SUBJECTS:       Machines and mechanisms; tribology; structural mechanics applications; dynamics and vibration; sensors and instrumentation; energy systems; transportation; manufacturing; reliability and safety physics
RELATED DOMAINS:        PHYS-D01–D05, D06, D08–D11, D13, D26–D30, D36–D42, D44, D45
MATHEMATICAL REQUIREMENTS: ODEs/PDEs at usage level; vector/matrix algebra; Fourier analysis; probability and statistics; dimensional analysis; FEA usage-level literacy (theory → PHYS-D42)
EXPERIMENTAL REQUIREMENTS: Testing practice at engineering level (fatigue rigs, material characterization, NDE); foundational experiment → PHYS-D41
PRIMARY SOURCES:        Shewhart Economic Control (1931); Reuleaux Theoretische Kinematik (1875); Jost report (1966); Hertz (1882); Stribeck (1902); Archard (1953); Basquin (1910/1933); Griffith (1921); Irwin (1957); Paris–Erdogan (1963); Weibull (1951); ASTM E399/E466/E1049; JCGM GUM; Hill & Meltz FBG (1985); Taylor tool-life (1907, flagged); Merchant (1945, flagged)
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (110 entries): Norton, Shigley, Budynas, Juvinall, Dowling, Anderson, Dieter, Callister, Ashby, Hutchings, Johnson, Hamrock, Szeri, Gohar, Childs, Harris, Zaretsky, Bisplinghoff, Holmes, Burton, Dixon, Cumpsty, Gillespie, Genta, Pacejka, Iwnicki, Chopra, Fraden, Randall, Giurgiutiu, Krautkramer, Rose, Modarres, O'Connor, Melchers, Cook, Bendsøe & Sigmund, Gülich, Kays & London, Hosford & Caddell, Kou, Flemings, Dantzig & Rappaz, Gibson/Rosen/Stucker, Porter & Easterling, Debroy; historical: Thurston, Cardwell, Dijksterhuis, Hounshell, Woodbury, Needham, al-Jazari/Hill, Gilbreth, Gantt, Leonardo notebooks
KNOWN LIMITATIONS:      Installments 5–12 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D43-Inst-05.md (Part 4 Mathematical Foundations + Part 5 Part A — conservation, friction, contact, wear, fatigue-stress-life start)
```

**Installment:** 04 · **Parts covered:** Part 3 §§3.10–3.14 (NDE/SHM vocabulary; manufacturing vocabulary; reliability/safety vocabulary; distinction tables; misconceptions catalog — **Part 3 complete**; 14 of 14 sections) · **Evidence classification:** Levels A–E marked inline; historical claims Level B/C unless a primary source is cited; engineering-correlation statements carry explicit validity flags.

---

# PART 3 — CONCEPTS & TERMINOLOGY (conclusion)

## 3.10 NDE/SHM vocabulary

Nondestructive evaluation (NDE) — and its older synonym nondestructive testing (NDT) — is the discipline of interrogating a component with a field — acoustic, electromagnetic, ionizing radiation, or thermal — and inferring its internal condition from the response, without damaging the part. The two terms are used interchangeably in industry, but the *evaluation* framing is more precise: NDE encompasses not just detection ("is there a crack?") but sizing ("how long?") and characterization ("is it growing?") — the quantitative outputs that feed remaining-life calculations of §3.5 and §3.12. The physics is always the same three-stage chain: an interrogating field interacts with the material and any discontinuities; the scattered or attenuated response is measured; a model of the interaction maps the response back to flaw position and size [Level A as definition; ASM NDE Handbook D43-B81, Krautkramer D43-B79].

**Ultrasonic testing (UT)** launches short pulses of elastic waves — typically compressional (P) waves — into the part with a piezoelectric transducer; echoes from the backwall and from flaws return to the transducer and are displayed as an A-scan (amplitude versus time). Because the wave speed c is known (≈ 5.9 km/s in steel, 6.3 km/s in aluminum — Level A; values are material and mode dependent), the echo time-of-flight gives flaw depth: d = c·t/2 (factor 2 because the wave travels down and back). Frequency trades penetration against resolution: higher frequencies give shorter wavelengths and better flaw sensitivity but attenuate faster in coarse-grained or attenuating materials, so thick castings need lower frequencies than thin plate [Level A; Krautkramer D43-B79]. Beam spread by diffraction limits the inspected volume near the transducer face (the "near field"/"dead zone" where echoes overlap), angle-beam transducers launch shear waves at a chosen angle to inspect welds from the side, and a couplant (gel or water) carries the acoustic energy across the transducer–part interface. Phased-array UT replaces the single crystal with an array whose elements fire with computed delays, synthesizing beams at multiple angles and focal depths from one probe — the same delay-and-sum mathematics as beamforming in acoustics and radar.

**Eddy current testing (ET)** is the electromagnetic complement: a coil carrying alternating current induces eddy currents in a conductive part; surface and near-surface flaws distort the current paths, which changes the coil's impedance — measured on an impedance plane as a vector shift from the "lift-off" baseline. The governing length scale is the **skin depth** δ = √(2ρ/(ωμ)) = √(ρ/(πfμ₀μ_r)), where ρ is resistivity, f the excitation frequency, and μ the permeability — the depth at which current density falls to 1/e of its surface value. Because δ ∝ 1/√f, frequency selects the inspection depth: high frequency for surface cracks, low frequency for subsurface flaws. ET is limited to conductive materials (no composites, no most ceramics), is insensitive to flaws deeper than ~2–3 δ, and suffers the **lift-off** problem — any change in probe-to-surface distance changes coupling and mimics a flaw signal, so probes must maintain constant standoff or use bridge arrangements that reject lift-off [Level A; ASM NDE Handbook D43-B81, Fraden D43-B74]. **Lift-off** itself is worth flagging as a concept: it is the systematic error that makes eddy-current and capacitive sensing the two disciplines that must always fight standoff variation.

**Worked example — eddy-current skin depth in aluminum (real numbers).** What excitation frequency gives a skin depth of 1.0 mm in 6061-T6 aluminum? For aluminum ρ ≈ 4.0×10⁻⁸ Ω·m and μ ≈ μ₀ = 4π×10⁻⁷ H/m (non-magnetic). δ = √(ρ/(πfμ)) → solve for f: f = ρ/(πμδ²) = 4.0×10⁻⁸ / (π·1.2566×10⁻⁶·(1.0×10⁻³)²) = 4.0×10⁻⁸/(π·1.2566×10⁻⁶·1.0×10⁻⁶) = 4.0×10⁻⁸/(3.948×10⁻¹²) ≈ 1.01×10⁴ Hz ≈ 10.1 kHz. **Unit check:** numerator Ω·m = V·s·m⁻¹·... in SI, ρ/μ has units (Ω·m)/(H/m) = Ω·H = s (since Ω·H = Ω·(Ω·s) = Ω²s — verify by dimensional reduction: μ₀ has units N/A² = kg·m/(C²·s⁻²·... simpler: ρ/(πμδ²) must yield s⁻¹; substituting SI base units gives s⁻¹ ✓); δ² in m² ✓; result in Hz ✓. Interpretation: a 10 kHz probe inspects the top ~1 mm of aluminum; for a 5 mm skin depth use f = ρ/(πμδ²) = 4.0×10⁻⁸/(π·1.2566×10⁻⁶·25×10⁻⁶) ≈ 405 Hz — two orders of magnitude lower frequency for five times the depth, the 1/δ² scaling that makes deep eddy-current inspection expensive [Level A for the formula and arithmetic; values Level B — resistivity varies with alloy and temper].

**Radiographic testing (RT)** measures differential absorption of ionizing radiation. A source (X-ray tube, or gamma emitters such as ¹⁹²Ir or ⁶⁰Co) beams through the part onto a detector — film, image plate, or digital flat panel; intensity follows I = I₀exp(−μx) where μ is the material's mass-absorption coefficient and x the path length, so thickness and density variations produce contrast. Two-dimensional projection is RT's limitation — features at different depths superimpose — and the remedy is **computed tomography (XCT)**: hundreds of projections from different angles are reconstructed into a 3D volume (the same Radon-transform mathematics as medical CT), giving true flaw position and size; **digital radiography (DR)** and **tomosynthesis** (limited-angle 3D) sit between film RT and full XCT in cost and capability. Radiation safety (shielding, dose monitoring) is a defining constraint of the method [Level A; ASM NDE Handbook D43-B81].

**Infrared thermography (IRT)** detects surface temperature anomalies with an infrared camera; subsurface flaws (delaminations, voids, disbonds) perturb the surface temperature field because they change local thermal diffusivity α = k/(ρc) — low-conductivity flaws insulate the surface, creating hot or cold spots depending on whether the surface is being heated or cooled. **Active thermography** applies a controlled heat pulse and watches the cooling transient — flaws show as anomalies at characteristic delay times set by their depth and α — while **passive thermography** monitors equipment already running (electrical connections, bearings) for hot spots. IRT's resolution degrades with depth: the thermal diffusion length grows as √(αt), so shallow flaws in low-diffusivity composites are easier to see than deep flaws in aluminum [Level A; ASM NDE Handbook D43-B81].

**Surface-breaking-flaw methods.** **Penetrant testing (PT)** relies on capillary action: a low-viscosity dye is applied, drawn into surface cracks by surface tension, excess is removed, and a developer layer draws the dye back out as a visible (or fluorescent) indication — cheap, simple, and sensitive to tight cracks, but blind to subsurface flaws and to anything the dye cannot reach. **Magnetic particle testing (MT)** requires a ferromagnetic material: the part is magnetized (AC for surface flaws, DC or half-wave rectified DC for slightly subsurface ones), iron-oxide particles suspended in fluid or dry powder are applied, and flaws interrupt the flux, producing leakage fields that cluster the particles into visible indications — the same magnetic-circuit physics as the flux-leakage detection of pipelines, and limited to steel and nickel alloys [Level A; ASM NDE Handbook D43-B81].

**Acoustic emission (AE)** is the only NDE method that listens rather than interrogates: a component under load (pressure, mechanical stress) releases transient elastic waves when cracks grow, dislocations move, or damage accumulates — sensors (piezoelectric transducers, often resonant at 100–400 kHz to reject mechanical noise) detect these events. AE characterizes *activity* rather than static presence: parameters include **hit count** (number of threshold-crossing events), **amplitude**, **energy**, and the **Felicity ratio** — the ratio of AE onset stress during a proof test to the maximum previously experienced stress; the underlying **Kaiser effect** (materials emit little AE below previously attained stress levels) means a Felicity ratio near or above 1.0 indicates a pristine structure, while values well below 1 signal damage [Level A; ASTM E1316 terminology flagged for Part 15 bibliography; Giurgiutiu D43-B78 for sensor-network context].

**Guided waves** exploit the plate/pipe geometry itself: **Lamb waves** and other guided modes propagate along the entire wall cross-section, traveling tens of meters in pipelines and aircraft skins with a single transducer pair. Inspection uses **pitch-catch** (transmitter and receiver at different locations, looking for transmission loss at a defect) or **pulse-echo** (one transducer, looking for back-reflections). Guided waves are dispersive — different frequencies travel at different speeds — so mode and frequency selection controls how far the wave reaches and how it interacts with defects; a defect causes mode conversion, scattering some energy into other modes that receivers can exploit for sensitivity [Level A; Rose D43-B80].

**Impedance-based methods** close the sensor loop on SHM: a piezoelectric patch bonded to a structure acts as both actuator and sensor; the **electromechanical impedance** of the transducer–structure system (the electrical impedance the electronics sees) shifts when local stiffness, mass, or damping changes — a stiffness loss at the patch location lowers the resonance frequencies of the coupled system, which shows up as a measurable impedance change. The same piezoelectric transducers drive pitch-catch Lamb-wave interrogation, making one sensor network serve both screening and monitoring [Level A; Giurgiutiu D43-B78, Senturia D43-B76 for the electromechanical coupling].

**Structural health monitoring (SHM)** generalizes NDE from scheduled inspection to permanent instrumentation: sensor networks (accelerometers, strain gauges, FBG arrays, piezo patches, AE sensors) acquire data continuously or periodically; onboard or remote algorithms extract damage-sensitive features (frequency shifts, strain anomalies, AE activity), localize damage, and estimate remaining life. SHM differs from conventional NDT in three ways: the sensors stay in place (no repeated setup cost, and transducers remain coupled to the structure), data accumulates over the component's life (trends, not snapshots), and detection thresholds can be lower because the baseline is established early. **Digital twins for inspection** extend this: a physics model of the component (from Part 4–5 methods) is continuously updated with sensor data — an inverse problem that estimates the damage state and propagates it to remaining-life predictions, the applied-physics realization of Bayesian updating with inspection data (§6.15) [Level B as practice; Giurgiutiu D43-B78].

**Probability of detection (POD), coverage, and calibration** are the epistemic layer of NDE. **POD** is the fraction of inspections that successfully find a flaw of a given size and type; it is measured by round-robin studies on specimens containing known flaws, and expressed as a curve or a single figure — **â90/95** meaning 90% detection probability at 95% statistical confidence. Real POD is never 1.0 for small flaws: it depends on flaw size, orientation, geometry, material, technique, and operator. **Coverage** is the fraction of the component volume actually interrogated — the beam footprint in UT, the eddy-current field depth in ET, the film area in RT, the magnetized region in MT; flaws outside coverage are invisible regardless of technique quality. The engineering rule is inspection-interval design: cracks grow between inspections, so intervals must satisfy "time from detection-limit size to critical size" — which is why POD curves feed directly into damage-tolerance maintenance programs (a crack that grows from 3 mm to 30 mm in 500 flight hours demands inspection intervals well under that) [Level A as definitions; MIL-HDBK-1823A flagged for Part 15 bibliography]. **Calibration reference standards** are manufactured artifacts with known flaw sizes — the **IIW ultrasonic calibration block** (standard dimensions and side-drilled holes for distance/amplitude calibration), **EDM notches** of specified depth in test pieces for sensitivity verification, and reference specimens for MT/PT — needed because natural flaws cannot be manufactured to specification; the artificial flaw defines what the system *can* detect, and comparing it to natural-flaw POD studies quantifies the gap [Level A; Krautkramer D43-B79].

## 3.11 Manufacturing vocabulary

Manufacturing vocabulary is where the materials physics of Parts 2–3 becomes a process window. This section catalogs the terms; the governing equations (Taylor tool life, Archard wear of tools, Stefan/Scheil solidification, Rosenthal weld heat flow) are collected in Part 5.

**Machining** removes material by controlled fracture. In **chip formation**, the tool's cutting edge shears the workpiece along a narrow **primary shear plane** ahead of the edge; material above the plane becomes the chip, material below remains as the machined surface. The **rake angle** γ is the angle between the tool's rake face and the normal to the machined surface — positive rake reduces cutting force but weakens the edge; the **clearance angle** α prevents the tool's flank from rubbing the workpiece. Merchant's model idealizes the shear as a single plane inclined at the **shear angle** φ, related to γ and the friction angle β by φ ≈ 45° + γ/2 − β (minimum-energy shear) — the tool–chip friction angle β is the tribological parameter that controls the whole kinematics [Level B; Merchant 1945 primary source flagged for Part 15; Hosford & Caddell D43-B57 for the mechanics context]. **Tool life** is the cutting time or volume before the tool reaches a wear criterion (flank wear land width, crater depth, surface finish degradation); Taylor's tool-life equation **VTⁿ = C** — cutting speed V times life T to the power n equals a constant C for a given tool–workpiece pair — remains the industry-standard empirical law after 120 years, with n typically 0.1–0.5 for steels (higher n = tool life more sensitive to speed) [Level B as empirical law; F. W. Taylor 1907 primary source flagged for Part 15]. **Specific cutting energy** u_c is the energy per unit volume of chip removed — roughly the material's flow stress times a geometry factor — and sets the machine-power requirement: P = u_c·MRR. **Material removal rate** MRR = V·f·d (cutting speed × feed per revolution × depth of cut) — the volumetric productivity that every machine tool's power, torque, and rigidity must support [Level A for MRR definition; Hosford & Caddell D43-B57].

**Worked example — material removal rate and specific energy (real numbers).** A lathe turns a 50 mm-diameter steel bar at cutting speed V = 200 m/min = 3.333 m/s with feed f = 0.20 mm/rev = 2.0×10⁻⁴ m/rev and depth of cut d = 3.0 mm = 3.0×10⁻³ m. MRR = V·f·d = 3.333·2.0×10⁻⁴·3.0×10⁻³ = 2.0×10⁻⁶ m³/s. Convert: ×60 = 1.2×10⁻⁴ m³/min = 120 cm³/min. If the specific cutting energy for this steel is u_c ≈ 4.0 J/mm³ (typical range for medium-carbon steel is ~3–5 J/mm³ — Level C, alloy-dependent), the cutting power P = u_c·MRR = 4.0×10⁹ J/m³·2.0×10⁻⁶ m³/s = 8.0×10³ W = 8.0 kW. **Unit check:** u_c in J/mm³ = 10⁹ J/m³ ✓; MRR in m³/s; P = J/m³·m³/s = J/s = W ✓; kW conversion ✓. Interpretation: an 8 kW cut is well within a mid-size lathe's capacity (typical 10–30 kW), but the check must also include feed-drive and losses — machine efficiency ~70–85% means the installed motor should be ~10–12 kW; the 1.2× safety margin is the engineering practice for power sizing [Level A for the formula and arithmetic; u_c value Level C — published tables vary by alloy, tool material, and chip-breaker geometry].

**Surface finish vocabulary** converts tool geometry into measurable texture. Theoretical roughness from feed marks is Ra ≈ f²/(32r) for a tool nose radius r (for f ≪ r); real surfaces add tool wear, vibration, and material side-flow. **Ra** (arithmetic mean roughness) averages absolute deviations from the mean line over the sampling length; **Rz** (mean peak-to-valley height) averages the five highest peaks and five deepest valleys — more sensitive to extremes than Ra; **waviness** is the longer-wavelength component separated from roughness by cutoff wavelength. Surface finish matters mechanically because fatigue crack initiation (§3.5) concentrates at roughness peaks and because tribological performance (§3.3) depends on the real contact area that roughness controls [Level A; ASM Handbook Vol. 18 D43-B45].

**Metal forming** vocabulary covers processes that reshape without removing material. The **yield criteria** of §3.4 (von Mises, Tresca) determine when plastic flow begins under the stress state of the die; **plastic anisotropy** in rolled sheet is measured by the **r-value** (Lankford coefficient): r = ε_w/ε_t — the ratio of width strain to thickness strain in uniaxial tension, >1 for typical steels and aluminum alloys, controlling deep-drawability; **springback** is the elastic recovery of shape when the forming load is removed — the formed part springs back toward its original curvature, requiring over-bending compensation or bottoming operations to hit final geometry; **Lüders bands** are the localized deformation bands that appear on the surface of low-carbon steels as it yields non-uniformly ("stretcher strains" — cosmetically objectionable and a symptom of discontinuous yielding); **earing** is the wavy rim produced in deep drawing when planar anisotropy makes the blank stronger in some directions than others; **redrawing limit** is the maximum reduction per draw before the cup wall thins and fails [Level A as definitions; Hosford & Caddell D43-B57].

**Casting and solidification** vocabulary governs how liquid becomes solid. The **mushy zone** is the two-phase region between liquidus and solidus temperatures where solid dendrites coexist with interdendritic liquid; **constitutional supercooling** and the **G/R ratio** (temperature gradient G over solidification rate R at the interface) control whether the solidification front is planar or dendritic — dendrites trap solute and shrinkage, producing the characteristic cast microstructure. The **Scheil equation** describes solute enrichment in the remaining liquid during non-equilibrium solidification: C_L = C₀·f_L^(k−1), where f_L is the liquid fraction and k the partition coefficient — the equation that predicts segregation and the eutectic liquid that remains at the end of solidification. **Macrosegregation** is the large-scale chemical inhomogeneity from buoyancy-driven flow of interdendritic liquid; **shrinkage porosity** is the void left when solidification contraction cannot be fed by liquid feed metal; **hot tearing** (or hot cracking) is the fracture of the mushy zone when thermal contraction stresses exceed the coherent network's strength — the defect that constrains alloy composition and mold design alike [Level A as vocabulary; Flemings D43-B59, Dantzig & Rappaz D43-B60].

**Welding** vocabulary separates the fused zone from its thermally altered neighbor. **Penetration** is the depth of fusion below the surface; **lack of fusion** and **lack of penetration** are the corresponding defects — unfused interfaces at the joint or insufficient root penetration; **dilution** is the fraction of base metal melted into the weld metal, shifting its composition away from the filler; the **heat-affected zone (HAZ)** is the band of base metal that experienced thermal cycles without melting — its microstructure (grain growth, hardening, softening, precipitation) can be more damage-prone than either parent or weld metal, which is why §3.5's failure analysis treats HAZ properties as a separate material [Level A; Kou D43-B58, Porter & Easterling D43-B62]. **Weld distortion** has its own vocabulary — **angular distortion** (rotation of the joint from non-uniform shrinkage through thickness), **longitudinal and transverse shrinkage**, and **buckling distortion** in thin sections — all consequences of the non-uniform thermal strain field; **residual stress** and its relief by **post-weld heat treatment (PWHT)** were covered at §3.4–3.5, and **weld procedure qualification** (the WPS/PQR documents that fix parameters and prove the joint) is the quality-system vocabulary [Level A; Kou D43-B58, VDI 2230 D43-B98 for the pre-stress philosophy analog].

**Powder metallurgy and sintering** vocabulary: **green density** is the density of the compacted-but-unsintered part (typically 80–95% of theoretical for pressed metal powders); during **sintering**, surface-energy-driven **neck growth** between particles densifies the compact — the driving force is reduction of total surface area, which is why fine powders sinter faster and why the process is thermodynamically inevitable but kinetically slow; stages run from initial necking through intermediate densification to final pore closure, with atmosphere (inert, reducing, vacuum) controlling oxide reduction and pore gas removal [Level A; German's *Sintering Theory and Practice* flagged for Part 15 bibliography].

**Additive manufacturing (AM)** vocabulary describes the layer-by-layer fusion processes that dominate current research interest. The **melt pool** is the transient molten region created by the energy source (laser, electron beam, arc); **energy input** E = P/v (source power divided by scan speed) and volumetric energy density characterize the process window — too little energy and the powder does not fully melt (**lack of fusion**, the dominant AM defect, appearing as un-melted powder layers or scan tracks), too much and the pool penetrates deeply enough to trap vapor (**keyholing** — the deep-penetration regime that is legitimate for thick sections but generates porosity when unstable), and at intermediate-low energy density the melt track can **ball up** into droplets rather than wetting the substrate (surface-tension-driven instability). **Residual stress and anisotropy** are the signature AM outcomes: the steep thermal gradients produce residual stresses larger than in welded structures, and columnar grains growing epitaxially along the **build direction** make properties direction-dependent — the same part has different strength along, across, and at 45° to the build direction. **Scan strategy** (hatch spacing, rotation between layers, island scanning) controls residual-stress distribution and distortion; **process maps** (power–speed diagrams partitioned into conduction, keyhole, and balling regimes) are the operating charts of the field [Level B; Debroy et al. D43-B22, Gibson/Rosen/Stucker D43-B61, Kou D43-B58 for weld-pool analogy]. **Post-processing** vocabulary — hot isostatic pressing (HIP) to close internal porosity, stress-relief heat treatment, machining of critical surfaces — acknowledges that as-built AM parts rarely meet final tolerances or properties without finishing [Level A as vocabulary; ASTM F42 standards suite and ISO/ASTM 52900 terminology flagged for Part 15 bibliography].

## 3.12 Reliability/safety vocabulary

Reliability engineering converts the failure physics of §3.5 and §2.10 into lifecycle statistics. A **failure mode** is the observable end state (cracked housing, seized bearing); a **failure mechanism** is the physical process producing it (the §3.5 taxonomy) — the distinction carries through all reliability analysis because different modes have different rate laws and different detectability. **FMEA** (failure mode and effects analysis) is the bottom-up method: enumerate each component, its failure modes, the local and system-level effects, the causes, the existing controls, then score severity, occurrence, and detection (RPN = S×O×D in the classical formulation); **FMECA** adds criticality analysis — weighting each mode by its effect on mission success. **FTA** (fault tree analysis) is the top-down complement: start from an undesired top event and decompose it through AND/OR gates to basic events, exposing single points of failure and common-cause paths that FMEA misses. **FRACAS** (failure reporting, analysis, and corrective action system) is the closed-loop lifecycle process that makes the other tools work — every failure is logged, analyzed to mechanism level, and tracked to a corrective action with verification [Level A as definitions; Modarres D43-B82, O'Connor D43-B83].

**Reliability metrics** have precise statistical meanings. **Failure rate λ** (or hazard rate) is the instantaneous probability of failure per unit time; for the exponential distribution it is constant and **MTBF = 1/λ** (mean time between failures). **MTTR** (mean time to repair/restore) is the average downtime per failure — repair time is dominated by logistics and diagnosis far more often than by wrench time. **Availability** A = MTBF/(MTBF + MTTR) is the fraction of time the system is up; **mission availability** (probability of being up at a random mission start) differs from **steady-state availability** in systems that are periodically down for maintenance. The **bathtub curve** describes failure rate versus time in three regimes: **infant mortality** (early failures from manufacturing defects — decreasing λ, addressed by burn-in and quality control), **useful life** (random failures at constant λ — the exponential regime where MTBF has its usual meaning), and **wear-out** (increasing λ as fatigue, corrosion, and aging accumulate — addressed by preventive replacement or life-limited parts) [Level A; O'Connor D43-B83, Modarres D43-B82]. Figure 3.12.1 below shows the curve.

**Redundancy** is the architectural response to unreliability: **active parallel** units share the load (both run, either can carry the full duty), **standby** units idle until needed, and **k-out-of-n voting** succeeds if at least k of n units work. Identical redundant units share **common-cause failures** — a single event (environmental excursion, maintenance error, shared design flaw, power surge) that defeats all of them — which is why **diverse redundancy** (different technologies, manufacturers, or operating principles) provides more real reliability than multiplying identical units. **Hidden failures** are the specific danger of standby redundancy: a dormant backup can be failed and nobody knows until it is needed — so standby systems require **proof testing** (scheduled operation under load) to reveal hidden states [Level A; Modarres D43-B82, Melchers D43-B84].

**Worked example — availability with redundancy (real numbers).** A system has one operating unit with failure rate λ = 1/10,000 h⁻¹ (MTBF = 10,000 h) and repair time MTTR = 24 h. Single-unit availability: A₁ = MTBF/(MTBF + MTTR) = 10,000/(10,000 + 24) = 10,000/10,024 ≈ 0.9976 (99.76%). Adding an identical standby unit (perfect switching, no common cause, repair restores both): the probability both are down is ~(1 − A₁)² ≈ (0.0024)² ≈ 5.8×10⁻⁶, so A₂ ≈ 1 − 5.8×10⁻⁶ ≈ 0.999994. **Unit check:** λ in h⁻¹, MTBF in h, MTTR in h — all time units consistent ✓; A dimensionless ✓. Interpretation: one standby unit raised availability from 99.76% to 99.9994% — roughly a 400-fold reduction in downtime — but only under the stated assumptions; real redundancy gains are far smaller because switching, common-cause, and imperfect repair dominate, which is why reliability predictions (MIL-HDBK-217F lineage, D43-B97) include explicit common-cause factors rather than naive multiplication [Level A for the arithmetic; Level B for the real-world caveat — prediction-method uncertainty is well documented in the reliability literature].

**Design-philosophy vocabulary** distinguishes how safety margins are expressed. The **safety factor** SF = capacity/demand in allowable-stress design (ASD): the component must stay below the allowable stress under the *unfactored* maximum expected load, with all uncertainty absorbed into one multiplier. **Partial factors** (LRFD — load and resistance factor design) separate the uncertainties: factored loads γ_F·(dead + live + environmental) must not exceed factored resistance φ·R_n, where γ_F > 1 inflates loads for uncertainty and φ < 1 discounts resistance for material and modeling uncertainty — the approach of ASME BPVC (pressure vessels), Eurocodes (structures), and VDI 2230 (bolted joints), where the factors are calibrated so that the resulting **reliability index β** meets a target (β ≈ 3.5 corresponds to ~10⁻⁴ annual failure probability for typical calibrations — Level B; the exact β–probability mapping depends on the assumed distributions and is a FORM/SORM computation of §6.15). The practical difference: a single safety factor cannot distinguish a well-known load from a poorly known one; partial factors can, which is why modern codes use them [Level A as definitions; ASME BPVC D43-B99, VDI 2230 D43-B98, Melchers D43-B84 for the probabilistic layer].

**Safety frameworks** complete the vocabulary. **Defense in depth** arranges multiple independent barriers between hazard and harm — prevention, detection, mitigation, recovery — so no single failure is catastrophic. The **Swiss-cheese model** (Reason) visualizes this: each barrier has latent holes (weaknesses), and an accident occurs only when the holes in successive layers align — which is why accident analysis looks for the *alignment*, not just the last layer that failed. **ALARP** (as low as reasonably practicable) is the risk-management principle that requires risk reduction until further reduction costs are grossly disproportionate to the benefit — the legal/ethical floor beneath quantitative risk targets. **HAZOP** (hazard and operability study) is the systematic guideword method — apply "more/less/reverse/no" to each process parameter and ask what deviations could cause harm — complementary to FMEA and FTA at the system level. **Human factors taxonomy** catalogs the human contribution: **slip** (right intention, wrong execution), **lapse** (right intention, forgot a step), **violation** (deliberate deviation — routine, optimizing, or exceptional), with the **skill/rule/knowledge-based** error framework distinguishing execution errors from decision errors in novel situations; the **HFACS** hierarchy organizes these into unsafe acts → preconditions → unsafe supervision → organizational influences — the taxonomy that turns "human error" from a dead end into an analyzable system property [Level A as definitions; Reason's *Human Error* primary source flagged for Part 15 bibliography; SAE ARP4761 flagged for aerospace-systems safety].

**Figure 3.12.1 (schematic, to be rendered).** Bathtub curve: failure rate λ (log scale, vertical) versus operating time (horizontal). Three regimes labeled: infant mortality (high initial λ decreasing steeply — burn-in region), useful life (flat λ ≈ constant — exponential regime where MTBF = 1/λ applies), wear-out (λ rising — fatigue/corrosion/aging regime). Annotated with the engineering responses: burn-in/screening for infant mortality, redundancy and maintenance for useful life, preventive replacement/life-limiting for wear-out. Caption: "The bathtub curve is a population model, not a law — individual components fail unpredictably; the curve describes the *distribution* of times-to-failure across a fleet." Evidence level: schematic; qualitative shape is Level A.

## 3.13 Terminology distinction tables

The vocabulary of Parts 3.1–3.12 is only operational if the look-alike terms are kept apart. The tables below collect the distinctions that matter most — each row states the two terms, the physical difference, and the engineering consequence. These tables are the quick-reference core of Part 3; the full treatments live in the cited sections.

### Table 3.13.1 — Fatigue and fracture distinctions

| Pair | Physical difference | Engineering consequence |
|------|--------------------|-------------------------|
| Stress-life (S–N) fatigue | Stress amplitude vs cycles-to-failure at nominal stress; elastic-dominated regime | Baseline design curve; Marin factors adjust for size/finish/loading (Basquin D43-B10) |
| Strain-life fatigue | Local strain amplitude vs reversals; plasticity-dominated regime | Governs notches, short lives, thermal cycling (Coffin–Manson D43-B14/B15) |
| Crack-growth fatigue | da/dN vs ΔK for an *existing* crack; fracture-mechanics regime | Damage-tolerance and remaining-life assessment (Paris D43-B13) |
| Creep vs stress relaxation | Creep: strain grows at constant stress; relaxation: stress decays at constant strain | Creep governs sustained load; relaxation governs bolted joints/pre-stressed parts (Dowling D43-B46) |
| Corrosion vs rust | Rust is iron-oxide corrosion of iron/steel specifically; corrosion is the general electrochemical/material degradation family | "Rust" is a subset; stainless steel corrodes without rusting (Jones D43-B53) |

### Table 3.13.2 — Inspection and vibration distinctions

| Pair | Physical difference | Engineering consequence |
|------|--------------------|-------------------------|
| NDE vs NDT | NDE = evaluation (detection + sizing + characterization); NDT = testing (pass/fail inspection); same physics, different epistemic goal | Choose by question: "is there a flaw?" (NDT) vs "how big, how fast growing?" (NDE) |
| POD vs coverage | POD = probability the technique finds a flaw of given size; coverage = fraction of volume the field actually interrogates | Both must be high: a perfect technique with 30% coverage misses 70% of flaws |
| Modal analysis vs ODS | Mode shapes = undamped eigenvectors; ODS = measured spatial patterns under actual operating forces | ODS includes forced-response contributions; use mode shapes for design, ODS for diagnosis (Rao D43-B34, Randall D43-B77) |
| Critical speed vs natural frequency | Critical speed = shaft speed where a forcing frequency crosses a rotor natural frequency (with gyroscopic stiffening); natural frequency is a property of the structure alone | Campbell diagrams plot critical speeds *versus* speed; they shift with spin rate (§3.2) |
| Hydrodynamic vs EHL lubrication | Hydrodynamic: thick film, surfaces fully separated, viscosity ~constant; EHL: thin film, elastic flattening, viscosity rises orders of magnitude with pressure | Different equations, different failure modes (film collapse vs fatigue pitting) (§3.3; Hamrock D43-B42, Gohar D43-B43) |

### Table 3.13.3 — Vehicle, energy, and sensor distinctions

| Pair | Physical difference | Engineering consequence |
|------|--------------------|-------------------------|
| Slip angle vs slip ratio | Slip angle = lateral angle between wheel heading and velocity; slip ratio = longitudinal normalized velocity difference | Both saturate tire force; understeer/oversteer and ABS/ESC logic use different combinations (§3.7) |
| MTBF vs failure rate λ | MTBF = mean time between failures (a time); λ = hazard rate (probability per unit time) | For exponential life MTBF = 1/λ, but MTBF is meaningless for non-constant-rate regimes |
| Availability vs capacity factor | Availability = fraction of time operational; capacity factor = fraction of nameplate energy actually produced | An available wind turbine in calm weather has high availability, low capacity factor (§3.8) |
| Accuracy vs precision vs resolution | Accuracy = closeness to truth; precision = repeatability; resolution = smallest detectable change | A sensor can be precise-but-inaccurate (offset) or accurate-but-imprecise (noisy) (§3.9; GUM D43-B26) |

### Table 3.13.4 — Reliability and manufacturing distinctions

| Pair | Physical difference | Engineering consequence |
|------|--------------------|-------------------------|
| Failure mode vs failure mechanism | Mode = observable end state; mechanism = physical process producing it | Mechanism determines rate law and corrective action (§3.5, §3.12) |
| FMEA vs FTA | FMEA = bottom-up component enumeration; FTA = top-down event decomposition | Use FMEA for design review, FTA for system-level hazard analysis |
| Safety factor vs reliability index | SF = deterministic capacity/demand ratio (ASD); β = probabilistic distance-to-failure in standardized space (LRFD/FORM) | β enables risk-targeted design; SF hides which uncertainty dominates (§3.12) |
| ASD vs LRFD | Allowable-stress design: unfactored loads vs allowable stress; load/resistance factor design: γ·loads vs φ·resistance | Modern codes (ASME BPVC, Eurocodes) use LRFD — B99, B98 |
| Ra vs Rz roughness | Ra = mean absolute deviation; Rz = mean peak-to-valley height (more sensitive to extremes) | Rz catches the scratch or peak that initiates fatigue that Ra averages away (§3.11) |
| Penetrant vs magnetic-particle testing | PT: capillary dye into surface-breaking cracks, any non-porous material; MT: flux leakage at flaws, ferromagnetic only | PT is universal but surface-only; MT needs steel but sees slightly subsurface flaws (§3.10) |
| Lack of fusion vs keyholing | Lack of fusion = insufficient melting (too little energy); keyholing = vapor cavity from too much energy | Opposite ends of the AM process window — both are energy-input errors (§3.11) |

## 3.14 Common misconceptions catalog

Applied physics inherits a specific set of misconceptions — places where a plausible-sounding statement is physically wrong. Each entry gives the misconception, why it is wrong, and what the correct statement is. These are the errors most likely to propagate from textbook simplification into engineering practice.

**M1 — "A safety factor makes a component safe."** A safety factor is a margin against *known* load and *estimated* strength, applied uniformly. It cannot cover a mechanism nobody modeled (stress corrosion in the wrong environment), an inspection that cannot detect the flaw size that matters (POD < 1), or a failure mode outside the design basis. Safe components are designed with mechanism-specific margins, inspected to a detection limit, and operated within their failure-mode envelope — the factor is one input, not the answer (§3.12).

**M2 — "If it was inspected, it is safe."** Inspection has a probability of detection below 1 for any realistic flaw size, covers only part of the volume, and ages as cracks grow between inspections. A part that passed inspection yesterday may have developed a critical crack today; inspection reduces risk, it does not certify safety (§3.10 POD/coverage).

**M3 — "Metals have a fatigue limit."** Some steels show an apparent endurance limit on laboratory S–N curves, but the limit is not universal: aluminum and titanium alloys show continuously descending S–N curves to 10⁸+ cycles, welds and notched details often lack a true limit, and corrosion or variable amplitude removes even steel's plateau. Fatigue-life design must use the actual S–N curve for the material, condition, and environment — not the textbook "infinite life below the limit" rule (§3.5).

**M4 — "EHL is just hydrodynamic lubrication with a thinner film."** In elastohydrodynamic lubrication the contacting surfaces elastically deform into a flat patch and the lubricant's viscosity rises by orders of magnitude under Hertzian pressure — the film is so thin (micrometers or less) and the viscosity so high that the physics is qualitatively different from hydrodynamic lubrication's thick-film, constant-viscosity regime. Treating EHL as "thin hydrodynamic" misses the elastic flattening and piezoviscous effects that determine real bearing life (§3.3; Hamrock D43-B42, Gohar D43-B43).

**M5 — "Vibration is always bad."** Resonance amplification is dangerous, but vibration is also the primary diagnostic signal of condition monitoring — bearing defects, imbalance, and looseness are *detected* by vibration. The engineering question is never "is there vibration?" but "is the vibration at the right frequency, amplitude, and phase for the intended function?" A tuned mass damper *uses* vibration energy to protect a structure; a poorly damped isolator amplifies it (§3.6, §3.9).

**M6 — "Tribology is a new science."** The empirical laws date to Amontons (1699) and Coulomb (1785); bearing design is as old as the wheel; Stribeck's curve is 1902; Jost's 1966 report *named* the field, it did not found it. What is new is the quantitative contact mechanics and EHL theory of the mid-20th century — the vocabulary is young, the physics is ancient (§2.8).

**M7 — "Higher stiffness always reduces vibration."** Stiffness raises natural frequencies — which helps only if it moves them *above* the excitation band. A stiffer component can shift a resonance *into* the forcing frequency range (a turbine blade stiffened to avoid one resonance may enter another), and added stiffness often adds mass, lowering rather than raising the frequency. Vibration design is frequency placement, not stiffness maximization (§3.6).

**M8 — "More redundancy proportionally increases safety."** Redundant units share common-cause failure modes — environment, maintenance error, shared design flaws, power events — so the reliability gain is sub-linear and can saturate. Two identical channels may add little if both fail together in the same fire; diverse redundancy adds more than identical multiplication (§3.12).

**M9 — "A precise sensor gives accurate measurements."** Precision is repeatability, accuracy is closeness to truth — a sensor can be exquisitely repeatable and systematically wrong (a miscalibrated offset, a temperature-dependent bias). Every measurement needs both an estimate of the value *and* its uncertainty; precision alone is not accuracy (§3.9; GUM D43-B26).

**M10 — "The strongest material makes the best component."** Component performance is governed by *indices*, not strength alone: stiffness-to-weight for vibration-critical parts, toughness for damage-tolerant structures, yield-strength-to-density for minimum-mass design, corrosion resistance for the environment. A part that is "stronger" but 50% heavier may be worse on every engineering metric (§3.4; Ashby D43-B55).

**M11 — "A clean fracture surface means overload failure."** A fatigue crack can be microscopic — a few grains — before final fracture; the resulting fracture surface may look nearly identical to overload fracture at low magnification. Fractography (SEM striations, beach marks) is required to distinguish fatigue pre-crack growth from single-overload fracture (§3.5; Anderson D43-B47).

**M12 — "MTBF predicts how long my component will last."** MTBF is a population statistic for a failure process assumed to be memoryless (exponential). For wear-out-dominated components (fatigue, corrosion, aging) the hazard rate increases with age — an item that has survived past its design life is *more* likely to fail soon, not less. MTBF is meaningful only in the constant-hazard-rate regime (§3.12).

**M13 — "Weibull shape β > 1 means wear-out for everything."** β describes the distribution's shape, not a universal failure mechanism: β < 1 indicates infant-mortality-dominated populations, β ≈ 1 exponential/random, β > 1 wear-out *for that failure mode*. The same β > 1 could describe fatigue in one population and a different wear mechanism in another — β is a statistical descriptor, not a diagnosis (§2.10; Weibull D43-B18).

**M14 — "Machining shear happens at the tool face."** The primary shear plane is *ahead* of the tool edge, inclined at the shear angle φ determined by rake angle and friction — the chip forms by shear along that plane, not by rubbing against the tool face. Confusing the two leads to wrong force models and wrong tool-design intuition (§3.11).

**M15 — "Heat treatment always improves properties."** Heat treatment sets a property *trade-off*, not a universal improvement: quenching raises hardness but lowers toughness; over-aging raises ductility but lowers strength. The "improvement" is relative to the required property for the application — a spring that is too tough may not hold its set; a shaft that is too hard may be brittle (§3.4, §3.5; Callister D43-B54).

---

## Boundary note and hand-off

**Part 3 is now complete.** Installments 03 and 04 delivered all fourteen sections: machines/mechanisms (§3.1), rotordynamics (§3.2), tribology (§3.3), structural mechanics (§3.4), failure vocabulary (§3.5), vibration (§3.6), vehicle/transport (§3.7), energy systems (§3.8), sensors (§3.9), NDE/SHM (§3.10), manufacturing (§3.11), reliability/safety (§3.12), distinction tables (§3.13), and the misconceptions catalog (§3.14). The applied-physics vocabulary is now sufficiently complete to support Parts 4–10: every term used in the mathematical foundations, governing equations, theoretical frameworks, phenomena, experiments, and applications sections is either defined here or deferred to its authoritative domain treatise.

**Installment 05 opens Part 4 (Mathematical Foundations)** and begins Part 5 (Fundamental Laws, Principles & Equations), per plan/TOC_AND_ALLOCATION.md lines 68–98: Part 4 covers the engineering mathematics toolkit (vector/matrix stress states, ODEs for modal decomposition, Fourier/FFT, probability and statistics for engineering, dimensional analysis and similitude, FEA at usage level, optimization, numerical methods, estimation/uncertainty propagation, time-series for condition monitoring); Part 5 Part A covers conservation principles in control volumes, Coulomb friction and its limits, Hertz contact equations, Archard wear law, and the fatigue equation catalog (Basquin, Coffin–Manson, Marin, Goodman/Soderberg/Gerber, Paris, Miner, rainflow rules).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        43 — Applied Physics
CURRENT DOCUMENT ID:   PHYS-D43
CURRENT PART:          3 (COMPLETE — all §§3.1–3.14 delivered);
                       Part 4 opens in Inst-05
CURRENT CHAPTER:       Part 3 → Part 4 boundary
COMPLETED SECTIONS:    Part 1 (§§1.1–1.8); Part 2 complete (§§2.1–2.12);
                       Part 3 complete (§§3.1–3.14)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (per plan/TOC_AND_ALLOCATION.md)
                       Part 4 §§4.1–4.10; Part 5 §§5.1–5.18; Part 6 §§6.1–6.20;
                       Part 7 §§7.1–7.23; Part 8 §§8.x (per TOC lines 147+);
                       Parts 9–15 per TOC
APPROXIMATE WORD COUNT: 29,192 cumulative (6,944 + 7,392 + 6,977 + 7,879)
                       of 75,000 target (~38.9%)  *wc -w of this file = 7,879*
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md [D43-B1–B110]; worked examples
                       use eddy-current skin depth δ=√(ρ/πfμ) and MRR=V·f·d
                       and availability A=MTBF/(MTBF+MTTR) with redundancy;
                       citations: Krautkramer B79, Rose B80, ASM NDE B81,
                       Giurgiutiu B78, Fraden B74, Senturia B76, Hill & Meltz
                       B21, Hosford & Caddell B57, Kou B58, Flemings B59,
                       Dantzig & Rappaz B60, Gibson B61, Debroy B22,
                       Porter & Easterling B62, Modarres B82, O'Connor B83,
                       Melchers B84, MIL-HDBK-217F B97, VDI 2230 B98, ASME
                       BPVC B99, GUM B26, Dowling B46, Anderson B47,
                       Callister B54, Ashby B55, Weibull B18, Basquin B10,
                       Paris B13, Coffin–Manson B14/B15, Miner B16, Irwin B12,
                       ASTM E399/E466/E1049 B23–B25, Hamrock B42, Gohar B43,
                       Johnson B44, ASM Vol.18 B45, Rao B34, Randall B77,
                       Pacejka B19/B71, Gillespie B68, Genta B69, Milliken B70,
                       Iwnicki B72, Dixon B67, Gülich B91, Burton B65,
                       Kays & London B92, Childs B36, Wittenburg B33,
                       Bisplinghoff B63, Holmes B64, Chopra B73, Juvinall B28,
                       Budynas B29, Norton B27, Shigley B30
EQUATIONS DOCUMENTED:  skin depth δ=√(2ρ/ωμ)=√(ρ/πfμ) (worked example: Al
                       6061-T6 ρ=4.0e-8 Ω·m, δ=1 mm → f≈10.1 kHz);
                       I=I₀exp(−μx) radiographic attenuation (stated);
                       thermal diffusivity α=k/(ρc) (stated);
                       Kaiser/Felicity ratio (defined); MRR=V·f·d (worked
                       example: V=200 m/min, f=0.20 mm/rev, d=3 mm →
                       MRR=2.0e-6 m³/s=120 cm³/min, P=8.0 kW at u_c=4 J/mm³);
                       theoretical roughness Ra≈f²/(32r) (stated);
                       Scheil C_L=C₀·f_L^(k−1) (stated); Taylor VTⁿ=C
                       (stated); energy input E=P/v, volumetric energy
                       density (stated); λ hazard rate, MTBF=1/λ,
                       MTTR, A=MTBF/(MTBF+MTTR) (worked example: MTBF=10000 h,
                       MTTR=24 h → A₁≈0.9976, dual redundancy → A₂≈0.999994);
                       ASD vs LRFD γ_F/φ partial factors, reliability
                       index β≈3.5 ↔ ~10⁻⁴ annual pf (Level B)
IMPORTANT CONCEPTS ESTABLISHED: NDE vs NDT; UT pulse-echo/beam spread/
                       couplant/phased array; ET impedance plane/lift-off/
                       skin depth; RT contrast/DR/XCT/tomosynthesis; IRT
                       active/passive/thermal diffusion depth; PT capillary;
                       MT flux leakage; AE Kaiser effect/Felicity ratio;
                       guided waves pitch-catch/pulse-echo/dispersion;
                       impedance-based SHM; SHM sensor networks vs scheduled
                       NDT; digital-twin inspection; POD/â90/95/coverage/
                       calibration blocks (IIW, EDM notches); chip formation/
                       rake angle/clearance/shear angle/Merchant model/
                       Taylor VTⁿ=C/tool life/specific cutting energy/MRR;
                       Ra/Rz/waviness; yield criteria in forming/r-value/
                       springback/Lüders bands/earing/redrawing limit;
                       mushy zone/Scheil/constitutional supercooling/G-R/
                       macrosegregation/shrinkage porosity/hot tearing;
                       penetration/lack of fusion/dilution/HAZ/weld
                       distortion/PWHT; green density/sintering neck growth;
                       AM melt pool/energy input/keyholing/lack of fusion/
                       balling/residual stress/anisotropy/scan strategy/
                       process maps/HIP; failure mode vs mechanism;
                       FMEA/FMECA/FTA/FRACAS/RPN; λ/MTBF/MTTR/availability/
                       bathtub curve/infant mortality/useful life/wear-out;
                       active/standby/k-out-of-n redundancy/diverse
                       redundancy/common-cause/hidden failures/proof
                       testing; safety factor vs partial factors/ASD/LRFD/
                       reliability index β; defense in depth/Swiss-cheese/
                       ALARP/HAZOP; slip/lapse/violation/skill-rule-
                       knowledge/HFACS
CROSS-REFERENCES CREATED: D04 (GUM uncertainty), D08 (fluid/thermal
                       diffusion), D09 (contact/elastic deformation in EHL),
                       D26–D28 (materials/sintering/AM microstructure),
                       D30 (MEMS/piezo transducers), D37 (pipeline guided
                       waves), D41 (measurement practice), D42 (digital twin
                       computation), D44 (AE instrumentation)
UNRESOLVED RESEARCH QUESTIONS: New flags added this installment for Part 15
                       bibliography expansion (cumulative list grows):
                       ASTM NDE standards suite (E709 RT, E1417 PT, E1444
                       MT, E1065/E2491 UT), ISO 9712 NDT personnel
                       qualification, ASTM E1316 AE terminology, E1106 AE
                       equipment, MIL-HDBK-1823A POD standard, industrial
                       XCT references, guided-wave dispersion-curve
                       literature (Alleyne/Cawley), F.W. Taylor 1907 "On
                       the Art of Cutting Metals" primary, Merchant 1945
                       metal-cutting theory primary, German "Sintering
                       Theory and Practice" textbook, AWS D1.1 welding
                       code, ASME BPVC Section IX, welding-distortion
                       literature (Masubuchi), ASTM F42 AM standards suite,
                       ISO/ASTM 52900 AM terminology, IEC 61709 electronic
                       reliability data, IEC 61508/61511 functional safety,
                       SAE ARP4761 aircraft systems safety, Reason 1990
                       "Human Error" primary, THERP (Swain & Guttmann
                       1983), Rausand & Hoyland "System Reliability
                       Theory". Prior list (Inst-02/03) still open: ~30–35
                       entries (Dodge–Romig, Juran, Six Sigma, lean,
                       Blackett/Dantzig OR, Sorby/Bain, Blok, Norton 1929,
                       Rice J-integral, Monkman–Grant, FRACAS/FMEA texts,
                       Turner 1956, MBD lineage, Rankine fatigue,
                       Wagner–Traud, ISO 1940, Betz 1919, Scruton 1963,
                       Parkinson–Smith 1964, Tacoma Narrows mechanism,
                       tire-road traction standards, Klein/Summer/Pacejka
                       1953, Hunt 1973, gas-turbine cooling reviews (Han),
                       ISO 10816/20816, VDI 2063, Wheatstone 1843, Brennan
                       2008 MEMS, NREL/IEA reports, ABS/ESC patents,
                       Cengel–Boles power cycles) — ~50–60 total flagged
                       for Part 15 expansion.
KNOWN ERRORS REQUIRING REVIEW: none new; Inst-01/02/03 open items carried
                       forward (Newcomen efficiency Level C; Whitney
                       priority Level B/C; Gilbreth "Fatigue Study" 1919
                       title; TOC installment-table reallocation still
                       pending — TOC line 14 still says Inst-04 = 4,000 w
                       but actual delivered content exceeds plan; Part 3
                       scope per §§3.10–3.14 completed as specified)
EXACT NEXT GENERATION TASK: Write PHYS-D43-Inst-05.md — Part 4
                       Mathematical Foundations (§§4.1–4.10 per TOC
                       lines 68–79: engineering math toolkit, ODEs for
                       modal decomposition, Fourier/FFT, probability/
                       statistics, dimensional analysis/similitude, FEA
                       at usage level, optimization, numerical methods,
                       estimation/uncertainty, time-series for condition
                       monitoring) + Part 5 Part A (§§5.1–5.5: conservation
                       principles in control volumes, Coulomb friction
                       and limits, Hertz contact equations, Archard wear
                       law, fatigue equation catalog Basquin/Coffin–Manson/
                       Marin/mean-stress corrections/Paris/Miner/rainflow).
                       ~10,500 words per TOC allocation.
```
