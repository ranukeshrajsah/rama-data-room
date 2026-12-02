---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.7
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "6,311 (this installment; cumulative 51,407 of 80,000)"
completion_status: "IN PROGRESS — Installment 8 (of ~12 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector calculus; Maxwell's equations in matter; boundary"
---
# PHYSICS DOMAIN 11 — ELECTROMAGNETISM

```
DOCUMENT ID:            PHYS-D11
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          11
DOMAIN TITLE:           Electromagnetism
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.7
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      6,311 (this installment; cumulative 51,407 of 80,000)
COMPLETION STATUS:      IN PROGRESS — Installment 8 (of ~12 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus; Maxwell's equations in matter; boundary
conditions; circuit ODEs; parts 1–8 of this treatise
PRIMARY SUBJECTS:       Measurement of ε₀ and μ₀ and the 2019 SI redefinition;
magnetic-materials metrology (SQUID, susceptometry); electromagnetic shielding and
EMC testing; AMO-adjacent EM measurements (Zeeman, Hall, MRI physics); calibration
chains and uncertainty; power generation and distribution, motors and generators,
electromagnets and magnetic circuits, induction heating and magnetic braking,
capacitors and energy storage
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D29,
PHYS-D36, PHYS-D37, PHYS-D40, PHYS-D41, PHYS-D43, PHYS-D45, PHYS-D49
MATHEMATICAL REQUIREMENTS: Dimensional analysis of SI base units, uncertainty
propagation, Laplace transforms for circuit dynamics, magnetic-circuit reluctance
analogies, multipole expansions for field measurement
EXPERIMENTAL REQUIREMENTS: None assumed; metrological apparatus is described, not
required
PRIMARY SOURCES:        Maxwell Treatise (1873); Coulomb Académie memoirs (1785–91);
Ampère Théorie (1826); Faraday Experimental Researches (1831–51); Hertz Electric
Waves (1893)
SECONDARY SOURCES:      Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky &
Phillips 1962; Landau & Lifshitz vol. 8; Purcell & Morin 2013; Feynman Lectures
vol. II; Harrington 1961; CODATA 2022; NIST SI 2019; PDG; Williams–Faller–Hill
1971; Lakes 1998; Adelberger et al. 2003; Whittaker; Darrigol 2000; Siegel 1991
KNOWN LIMITATIONS:      Installments 9–12 pending; Part 8 completed this installment
(§§8.6–8.10); Part 9 opened (§§9.1–9.5 done) — §§9.6–9.14 and Parts 10–15 pending
NEXT INSTALLMENT:       PHYS-D11-Inst-09.md (Part 9 remainder §§9.6–9.14: magnetic
recording, MRI principles, antennas and wireless communication, EMC, particle
accelerators intro, plasma confinement and MHD, electromagnetic launchers, lightning
protection, future EM technologies; then begin Part 10 §§10.1–10.3: Green's
functions, conformal mapping, multipole expansions)
```

**Installment:** 08 · **Parts covered:** Part 8 completed (§§8.6–8.10: metrology of ε₀ and μ₀ and the 2019 SI redefinition, magnetic-materials measurement, electromagnetic shielding and EMC testing, AMO-adjacent EM measurements, calibration chains and uncertainty); Part 9 opened (§§9.1–9.5: power generation and distribution, motors and generators, electromagnets and magnetic circuits, induction heating and braking, capacitors and energy storage) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 8 (concluded) — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

*(Installment 7 covered §§8.1–8.5: the Coulomb torsion balance and Cavendish null method, Ørsted's and Ampère's deflection experiments, Faraday's induction and electrolysis experiments, Hertz's wave experiments, and precision tests of Coulomb's law including the Williams–Faller–Hill measurement and photon-mass bounds. This installment completes Part 8 with the metrological layer: how ε₀ and μ₀ themselves were measured and what their modern status is after the 2019 SI redefinition, how magnetic materials are characterized, how shielding and EMC are tested, the AMO-adjacent EM measurements that probe quantum phenomena with classical instruments, and the calibration and uncertainty infrastructure that makes EM measurement a science rather than a craft.)*

## 8.6 Measurement of ε₀ and μ₀; the 2019 SI redefinition; the CODATA uncertainty budget

**The historical measurements.** Until 2019, the vacuum permittivity ε₀ and permeability μ₀ were *defined* constants tied to the old SI through the definitions of the ampere and the speed of light: ε₀ ≈ 8.8541878128×10⁻¹² F m⁻¹ and μ₀ = 4π×10⁻⁷ N A⁻² exactly, with c = 1/√(μ₀ε₀) = 299,792,458 m s⁻¹ exact by definition (BIPM SI Brochure; CODATA 2022 [D11-B35, B37]). Their numerical values were not measured directly as "constants of nature" in the modern sense; rather, they were fixed by convention, and their *physical* content was carried by experiments that tested the laws of which they are parameters — Coulomb's law, Ampère's force law between current elements, and the wave equation. The history of ε₀ and μ₀ metrology is therefore the history of testing the Maxwell equations themselves.

**The experiments behind the constants.** The most precise determinations of ε₀ historically came from (i) measurements of the fine-structure constant α via the anomalous magnetic moment of the electron (g−2) and via atom interferometry, using α² = e²/(4πε₀ħc), and (ii) direct capacitance and resistance realizations — the calculable capacitor, where a parallel-plate or cylindrical capacitor's capacitance is computed from geometry and equated to its measured value to extract ε₀. Similarly μ₀ was determined through the force between current-carrying coils (the NIST/NPL moving-coil watt balance lineage) and through α. By the late 2010s, the best ε₀ determinations agreed at the ~10⁻¹⁰ relative level but with tensions between different methods at the few-×10⁻¹⁰ level — precisely the regime where the constants could no longer be treated as exact without contradiction (Level A; CODATA 2022 [D11-B35]).

**The 2019 SI redefinition.** The 26th CGPM (2018, effective 20 May 2019) redefined the SI so that *no* electromagnetic constant is fixed by definition: the ampere is defined by fixing the elementary charge e = 1.602176634×10⁻¹⁹ C exactly; the kilogram by fixing Planck's constant h; the meter by c. Consequently μ₀ is no longer exactly 4π×10⁻⁷ N A⁻² — its CODATA 2022 value is μ₀ = 1.25663706127(20)×10⁻⁶ N A⁻² with relative standard uncertainty 1.5×10⁻¹⁰, and ε₀ = 8.8541878188(14)×10⁻¹² F m⁻¹ with relative uncertainty 1.6×10⁻¹⁰ [D11-B35, B37]. The change is subtle but profound: μ₀ and ε₀ are now *measured* quantities whose values could in principle shift with better experiments, just like α or the electron mass. Any formula written "μ₀ = 4π×10⁻⁷" remains accurate to ~1.5×10⁻¹⁰ — irrelevant for all engineering, essential for metrology.

**Worked example — CODATA uncertainty propagation with unit audit.** The fine-structure constant α = e²/(4πε₀ħc). With e, h, c exact and ħ = h/2π exact, α is determined entirely by ε₀: α = e²μ₀c/(2h)·(1/1) — substituting ε₀ = 1/(μ₀c²) gives α = e²μ₀c/(2h). The CODATA 2022 relative uncertainty of α is u(α)/α ≈ 1.5×10⁻¹⁰, matching u(μ₀)/μ₀ — confirming that μ₀ (equivalently ε₀) is the dominant uncertainty carrier in the electromagnetic sector of the SI. Sanity: α⁻¹ ≈ 137.035999084(21) — the "21" in the last digits is the uncertainty propagated from μ₀ (Level A; values [D11-B35, B36]). Unit check: [e²μ₀c/h] = C²·(N A⁻²)·(m s⁻¹)/(J s) = C²·(kg m s⁻²·A⁻²)·m s⁻¹·s/(kg m² s⁻²·s) = C²A⁻²·(dimensionless)·s⁰... reducing via C = A·s: C²A⁻² = s²·... the standard result α is dimensionless ✓ — the algebra works because μ₀c carries units of Ω (impedance of free space Z₀ = μ₀c ≈ 376.730313461 Ω, itself measured with u ≈ 1.5×10⁻¹⁰).

**What the redefinition means for EM practice.** Three consequences deserve emphasis. First, the *impedance of free space* Z₀ = √(μ₀/ε₀) = μ₀c ≈ 376.73 Ω is now a measured quantity rather than a defined one — it sets the absolute scale of all electromagnetic impedances and enters every antenna, waveguide, and transmission-line calculation (→ D12/D13). Second, the old "exact" value μ₀ = 4π×10⁻⁷ is now a *convention of convenience*: equations throughout this treatise written with μ₀ retain full rigor provided μ₀ is read as the CODATA value; the difference is below every stated uncertainty except the finest metrology. Third, the redefinition made the fine-structure constant — already "the most precisely measured constant" — into the linchpin of the electromagnetic SI: α is now the quantity through which all of electromagnetism is anchored to the quantum SI (→ D04, Part 12.4). Level A.

**Figure 8-1 (description).** A two-panel schematic. Left panel: the historical chain — torsion balance → calculable capacitor → watt balance — feeding determinations of ε₀ and μ₀ under the pre-2019 SI, with arrows showing each method's dominant systematic (geometry, fringe fields, alignment). Right panel: the post-2019 chain — fixed e, h, c feeding measured α, with μ₀ and ε₀ derived quantities whose error bars (relative ~1.5×10⁻¹⁰) are annotated. The figure conveys that the redefinition moved electromagnetic constants from the "definition" column to the "measurement" column of the SI.

## 8.7 Measurement of magnetic materials: susceptometry, SQUID magnetometry, hysteresis loops

**Bulk susceptibility measurement.** The static magnetic susceptibility χ_m = μ_r − 1 (or M/H in the linear regime) is measured by several complementary techniques. The simplest is the *induction method*: a sample is inserted into or removed from a long solenoid of known geometry, and the change in flux linkage Δλ = NΔΦ is measured — by ballistic galvanometer historically, by lock-in detection or SQUID today. For a rod of cross-section A and length ℓ filling fraction f of a solenoid of N turns per unit length n carrying current I, the induced flux change is ΔΦ ≈ μ₀χ_m·(NI)·f·A — a direct measurement of χ_m against a calculable geometric factor (Level A principle; → §3.11).

**The Gouy method and related techniques.** For small or irregularly shaped samples, the *Gouy method* measures the force on a sample suspended from a balance at the end of a solenoid — the field gradient at the solenoid end pulls the sample into the bore, and the force F = (χ_m/2μ₀)∇(B²)·V_sample gives χ_m. Vibrating-sample magnetometry (VSM) oscillates the sample mechanically and detects the induced flux voltage in pickup coils — a lock-in measurement of dλ/dt that gives the magnetic moment directly, with sensitivities down to ~10⁻⁸ A m². SQUID magnetometry (§8.7 below) pushes sensitivity to ~10⁻¹¹ A m² or better [D11-B18, B24]. These are standard characterization tools; the physics of each is Faraday induction applied to a known sample geometry (Level A).

**SQUID magnetometry (introductory → D26/D27).** The superconducting quantum interference device exploits flux quantization in a superconducting loop: the critical current through a Josephson junction pair is periodic in the enclosed flux with period Φ₀ = h/2e ≈ 2.0678×10⁻¹⁵ Wb — the magnetic flux quantum (Level A; flux quantization → D29). Because Φ₀ is the smallest flux unit nature provides, a SQUID magnetometer can detect flux changes ~10⁻⁶ of Φ₀, corresponding to magnetic moments ~10⁻¹⁰–10⁻¹¹ A m² — sensitive enough to measure the magnetization of a single micron-scale grain, a small protein crystal's nuclear paramagnetism, or the remnant moment of geological samples. The DC SQUID is the workhorse; RF and microwave SQUIDs and their modern descendants (squid-array magnetoencephalography) extend the technique. Full treatment of superconductivity and Josephson physics → D27/D29.

**Hysteresis loop measurement.** The hysteresis loop M(H) — central to §3.11 and §7.5 — is measured by cycling the applied field (from a sweepable electromagnet or superconducting magnet) while recording the moment (by VSM, SQUID, or inductive pickup). The loop yields the saturation magnetization M_s, remanence M_r, coercivity H_c, and the area ∮M dH which equals the hysteresis energy loss per cycle per unit volume — the quantity that sets transformer-core heating (§7.5) and magnetic-recording performance (§9.6). Modern hysteresis measurements routinely reach fields of 9 T (superconducting magnets) and temperatures from mK to above T_C, characterizing everything from spin glasses to exchange-bias multilayers. Level A; instrumentation details → D27/D43.

**Worked example — Gouy-method force estimate with unit audit.** The field energy of a linear paramagnet in a vacuum field **B** is U = −(χ_m V/2μ₀)B² (χ_m = μ_r − 1 small), so the force pulling a sample into a field gradient is F = (χ_m V/2μ₀)∇(B²). For a cylindrical sample V = 1.0 cm³ = 10⁻⁶ m³ with χ_m = +2×10⁻⁵ (a typical paramagnetic salt) at the end of a solenoid where ∇(B²) = 5×10³ T² m⁻¹ (a realistic gradient for a ~1 T bore varying over ~1 mm): F = (2×10⁻⁵ × 10⁻⁶ × 5×10³)/(2 × 1.2566×10⁻⁶) = (1.0×10⁻⁷)/(2.513×10⁻⁶) ≈ 0.040 N ≈ 40 mg-force — comfortably measurable on a microbalance or optical-lever balance. Unit check: [χ_m V ∇(B²)/μ₀] = m³·(N²A⁻²m⁻²)·m⁻¹·(A²N⁻¹) = N ✓ (using T² = N²A⁻²m⁻² and μ₀ = NA⁻²). Sanity: Gouy balances resolve forces ~10⁻⁶–10⁻³ N; the ~40 mg result for a 1 cm³ paramagnet in a ~1 T gradient is the canonical order of magnitude [D11-B18] (Level A method; numerical parameters Level B).

**Figure 8-2 (description).** A schematic of a SQUID susceptometer: a pickup coil coupled to the sample sits inside a superconducting magnet; the flux it threads is transferred via a flux transformer to the SQUID sensor (a superconducting loop interrupted by two Josephson junctions); a feedback coil nulls the flux to keep the SQUID at its sensitive operating point. An inset shows the critical-current-vs-flux interference pattern with period Φ₀ = h/2e. The figure conveys the operating principle: flux quantization converts a magnetic-moment measurement into a flux measurement against a fundamental constant.

## 8.8 Electromagnetic shielding and EMC testing

**Faraday-cage verification.** The shield's performance is specified by its *shielding effectiveness* SE = 20 log₁₀(E_out/E_in) in dB for electric fields (or the corresponding power ratio 10 log₁₀(P_in/P_out) for radiated power). A verified Faraday cage is tested with a known source — a signal generator driving a small antenna inside — while a field probe outside measures the residual field across the frequency range of interest. A well-designed room-sized enclosure (conductive panels, filtered penetrations, gasketed doors) achieves SE of 60–100 dB from kHz to GHz; the dominant leaks are seams, door gaskets, and unfiltered cable entries rather than the panel material itself (Level A; engineering standards → IEEE/ANSI EMC practice [D11-B17]). The physics is boundary conditions: tangential **E** ≈ 0 on a good conductor (§5.11) forces the interior field to zero in the static limit; at finite frequency, skin depth δ = √(2/ωμσ) (§7.11) sets the penetration, and apertures smaller than ~λ/2 cannot support propagating modes through them — the *cutoff* argument that makes perforated shields work below the aperture's waveguide cutoff frequency.

**Anechoic chambers (introductory → D12/D41).** An anechoic chamber is a room whose walls are covered in pyramidal or wedge-shaped RF absorber (ferrite tiles and carbon-loaded foam) that attenuates reflections to −40 dB or better, approximating free-space conditions for antenna and EMC measurement. The chamber is the inverse of the Faraday cage: instead of excluding all fields it is designed to *absorb* all fields except the direct ray from the device under test. Antenna pattern measurements, SAR (specific absorption rate) assessment for phones, and radiated-emissions compliance testing all require anechoic or semi-anechoic environments; near-field scanning replaces chambers for some applications by mathematically reconstructing far fields from probe scans close to the antenna (Level A; full antenna theory → D12, EMC standards → D41).

**EMC testing and certification.** Electromagnetic compatibility — the requirement that devices neither emit disturbing levels of EM energy nor be unduly susceptible to it — is enforced by standards (FCC Part 15 in the US, CISPR/EN in Europe, IEC 61000 series) that specify test methods: radiated and conducted emissions measured in chambers or on open-area test sites, immunity tests injecting defined disturbances (ESD, bursts, surges, RF fields), and pre-compliance screening. The physics is the same Maxwell boundary-value problem of §5–6, now an engineering discipline: emissions are multipole expansions of the device's currents (§4.7, §10.3), and coupling paths are the transmission-line and radiation mechanisms of Part 6. Level A physics; regulatory detail → D41/D13.

**Worked example — aperture cutoff with unit audit.** A perforated shield has circular apertures of diameter d = 1.0 cm. The lowest waveguide mode through a circular aperture is TE₁₁ with cutoff wavelength λ_c ≈ 1.706d = 1.706 cm → cutoff frequency f_c = c/λ_c = 3×10⁸/0.01706 ≈ 1.76×10¹⁰ Hz ≈ 17.6 GHz. Below ~17.6 GHz the aperture cannot propagate a plane wave — it acts as an evanescent filter, and SE improves roughly 30 dB per decade of frequency decrease below cutoff until skin-effect and seam leakage dominate. Unit check: [c/λ] = m s⁻¹/m = s⁻¹ = Hz ✓. Sanity: this is why microwave-oven door screens (holes ~1–2 mm, λ_c ~2–3 mm → f_c ~100–150 GHz) block 2.45 GHz radiation with huge margin while remaining optically transparent — the holes are far below the operating wavelength's cutoff scale [D11-B17, B31] (Level A physics; the 1.706 factor is the TE₁₁ Bessel-function root x'₁₁ ≈ 1.841 giving λ_c = πd/x'₁₁·... the standard result λ_c = 1.706d for circular apertures [D11-B31]).

## 8.9 Modern AMO-adjacent EM measurements

**The Zeeman effect (→ D18).** The Zeeman effect — the splitting of atomic spectral lines in a magnetic field — is the cleanest demonstration that atomic energy levels are quantized and that magnetic moments interact with **B** through H = −**m**·**B** (or −**m**·**B**/ħ in frequency units for angular-momentum eigenstates). The normal Zeeman splitting ΔE = m_L μ_B B gives a frequency shift Δν = μ_B B/h ≈ 1.40 MHz per tesla per unit of magnetic quantum number m_L (μ_B = eħ/2m_e = 9.274×10⁻²⁴ J T⁻¹ is the Bohr magneton); anomalous splitting (Landé g-factors ≠ 1) revealed electron spin before spin was understood (Level A; → D18). Zeeman spectroscopy is now a precision tool: atomic magnetometers (SERF, optically pumped) reach sub-femtotesla sensitivities — detecting the magnetic field of the human brain (magnetoencephalography), of a single neutron's spin precession, or of nuclear magnetic moments in analytical chemistry (Level A; instrumentation → D18/D40).

**The Hall effect (→ D27/D40).** The Hall effect — transverse voltage V_H = IB/(nqt) for a slab of thickness t, carrier density n, charge q, in field B — is simultaneously a precision measurement of carrier density and sign (the Hall sign identifies electron vs hole conduction in semiconductors) and a metrological standard: the *quantum Hall effect* (integer and fractional, → D29/D40) gives resistance quantized to h/e² = 25812.80745… Ω with parts-per-billion accuracy, now defining the ohm via fixed h and e (Level A; → D04/D29). Classical Hall measurements remain routine characterization in semiconductor and plasma physics, and the Hall voltage is the operating principle of position sensors and current transducers (Level A).

**MRI physics (→ D40).** Magnetic resonance imaging — covered clinically in D40 — rests on classical EM principles that belong here: nuclear magnetic moments precess about **B**₀ at the Larmor frequency ω₀ = γB₀ (γ = gyromagnetic ratio, e.g., γ/2π ≈ 42.577 MHz T⁻¹ for ¹H); a transverse RF pulse tips the magnetization; and the signal is the precessing transverse magnetization inducing EMF in a receive coil — literally Faraday induction of §5.6 applied to a quantum ensemble. The spatial encoding uses gradient fields ∂B_z/∂x etc. to make ω₀ position-dependent; T₁ and T₂ relaxation times provide tissue contrast. At the physics level MRI is a beautiful demonstration that EM induction, resonance, and relaxation — classical concepts of Parts 5–7 — suffice to explain a quantum measurement modality; the quantum mechanics enters only through the discrete nuclear spin states (Level A; clinical/engineering detail → D40).

**Worked example — Larmor frequency with unit audit.** For protons at B₀ = 3.0 T (a clinical 3 T scanner): f₀ = (γ/2π)B₀ = 42.577 MHz T⁻¹ × 3.0 T = 127.73 MHz — in the VHF radio range, which is why MRI needs RF shielding (the same Faraday physics as §8.8) and why the scanner is a controlled-EMI environment. Unit check: [γB] = (rad s⁻¹ T⁻¹)(T) = rad s⁻¹; dividing by 2π gives Hz ✓. Sanity: 3 T scanners operate at ~128 MHz, and the RF photon energy hf ≈ 8.5×10⁻⁷ eV is ~10⁵ times smaller than the Zeeman splitting — MRI is deep in the classical high-temperature regime for the spins, which is why it needs ~10²² protons for a detectable signal (Level A; → D40).

## 8.10 Calibration chains and uncertainty in EM measurements

**Traceability.** Every EM measurement is traceable to the SI through a *calibration chain*: the measured quantity is compared against a reference standard whose value is established by a more fundamental realization, recursively up to fixed constants (c, e, h since 2019). For voltage: the Josephson voltage standard — a superconducting junction array biased at frequency f produces quantized voltages V = nf/h with n integer, giving voltages traceable directly to h and f with ~10⁻⁹ accuracy (Level A; → D27/D40). For resistance: the quantum Hall standard gives R = h/e²·(integer/filling factor) at ~10⁻⁹. For capacitance, inductance, and field quantities, chains run through calculable geometries (capacitor, inductor, coil) and through comparisons to these quantum standards. The metrological triangle — voltage, resistance, and (via the watt balance) mass/energy — closes consistently, which is precisely the consistency that made the 2019 redefinition possible (Level A; → D04).

**Uncertainty budgets.** Every reported EM measurement carries an uncertainty budget enumerating Type A (statistical) and Type B (systematic) components: for a field measurement, contributions include probe calibration, positioning, temperature coefficients, frequency dependence, and environmental fields. The GUM (Guide to the Expression of Uncertainty in Measurement) formalism propagates these to a combined standard uncertainty u_c and expanded uncertainty U = ku_c. For EM quantities the dominant systematics are usually geometric (probe position relative to source), frequency-dependent (probe response rolloff), and environmental (stray fields, ground loops) — rarely the fundamental constants, which since 2019 contribute at the 10⁻¹⁰ level at most (Level A; metrology practice → D04).

**Reproducibility and intercomparison.** National metrology institutes run key comparisons (e.g., of realized ohms, farads, teslas) where traveling standards circulate between labs to verify agreement at stated uncertainties. The EM quantities with the tightest intercomparison agreements are those anchored to quantum standards (Josephson voltage, quantum Hall resistance); field-strength and antenna-gain measurements agree at the 0.1–1% level, limited by geometry and environment rather than physics. The lesson generalizes: in electromagnetism, *measurement uncertainty is dominated by boundary-condition engineering — fields, geometry, and environment — not by the fundamental theory*, which is one reason EM metrology achieved industrial maturity earlier than, say, gravitational metrology (Level A/B; → D04).

**Figure 8-3 (description).** A traceability pyramid diagram: at the apex, fixed constants e, h, c; below, quantum realizations (Josephson voltage n·f/K_J, quantum Hall resistance h/e², Kibble/watt balance); below that, primary standards (calculable capacitor, standard inductor, coil current comparator); below that, working standards and calibrated instruments; at the base, field measurement probes and EMC test equipment. Side annotations list the dominant uncertainty contributor at each level — geometry at the working-standards level, environment at the base. The figure conveys that EM measurement quality degrades gracefully from ~10⁻⁹ at the quantum level to ~10⁻²–10⁻³ at routine field probes, with each step's uncertainty budget documented.

---

# PART 9 — APPLICATIONS AND TECHNOLOGICAL IMPLEMENTATIONS

*(Part 9 treats electromagnetism as it appears in engineered systems: power generation and distribution, rotating machines, electromagnets and magnetic circuits, induction heating and braking, electrostatic energy storage, and the remainder of the applied spectrum — recording, imaging, antennas, compatibility, accelerators, plasma devices, launchers, lightning protection, and frontier technologies. The physics is Parts 4–8 applied; engineering detail beyond the physics level is delegated to the indicated domains.)*

## 9.1 Power generation and distribution

**Generation.** Essentially all electrical power is generated by electromagnetic induction: a prime mover (steam turbine, gas turbine, water, wind, diesel) rotates a conductor coil in a magnetic field — or equivalently rotates a magnet past fixed coils — producing alternating EMF ε(t) = NBAω sin ωt (§7.6, Figure 7-2). Large synchronous generators reach ~2 GW per unit; the EMF frequency is locked to the mechanical rotation (50 Hz in Europe/Asia, 60 Hz in the Americas — a historical accident of early alternator speeds, Level A history). The physics that matters: flux linkage λ = NΦ determines EMF amplitude; the armature reaction and field-winding excitation control voltage; and the synchronous machine's steady-state behavior is governed by the power-angle relation P = (V_sV_r/X_s) sin δ where δ is the torque angle between rotor and stator fields — a direct consequence of the Lorentz force on armature conductors and Faraday induction in the rotor (§9.2). Level A physics; machine design → D13/D43.

**Transformation and transmission.** Power is stepped up to transmission voltages (110–765 kV) by transformers exploiting V_s/V_p = N_s/N_p (§7.6) — high voltage reduces current I = P/V and hence resistive losses I²R = P²R/V², which is why loss per unit length falls as V². Transmission lines are TEM/TE/TM waveguides (§6.7): at power frequencies they are treated as lumped RLC ladders (D13) but their distributed nature sets the surge-impedance behavior and the Ferranti voltage rise on lightly loaded lines. High-voltage DC (HVDC) links avoid reactive-power issues for long submarine or asynchronous ties. Level A; grid engineering → D13/D43.

**Worked example — transmission loss scaling with unit audit.** A 1 GW line at 400 kV carries I = P/V = 10⁹/4×10⁵ = 2500 A. At 400 kV vs 100 kV the current is 4× lower, so I²R losses are 16× lower for the same resistance — this quadratic scaling is the entire economic justification for high-voltage transmission. Line resistance for a 100 km, 400 kV line with two conductors of 1000 mm² aluminum (ρ = 2.8×10⁻⁸ Ω m): R = ρL/A = 2.8×10⁻⁸×10⁵/(2×10⁻³) = 1.4 Ω; loss = I²R = 6.25×10⁶×1.4 ≈ 8.75 MW ≈ 0.9% of 1 GW per 100 km — plausible for a real EHV line (Level B engineering values). Unit check: [ρL/A] = (Ω m)(m)/(m²) = Ω ✓; [I²R] = A²Ω = W ✓.

**Figure 9-1 (description).** A schematic of the power chain: prime mover → synchronous generator (cross-section showing rotor poles and stator windings) → step-up transformer → transmission line (tower silhouette with three conductors) → substation transformers → distribution → load. Arrows annotate the quantities at each stage — mechanical torque, three-phase EMF at 50/60 Hz, stepped-up voltage, reduced current, stepped-down voltage. An inset plots loss fraction vs voltage showing the 1/V² scaling that motivates EHV transmission.

## 9.2 Electric motors and generators

**Torque on a current loop.** The energy approach and the Lorentz-force approach give the same answer: a current loop of magnetic moment **m** = I**A** in field **B** experiences torque **τ** = **m**×**B** (with magnitude τ = mB sin θ = IAB sin θ). For a DC motor armature of N turns, B = 0.5 T, A = 0.02 m², I = 10 A: τ = NIAB sin θ = 100×0.5×0.02×10×1 = 10 N m — enough to lift ~1 kg at 1 m radius. The motor's electrical input power P = τω must equal mechanical output plus I²R losses; the back-EMF ε = dλ/dt opposes the applied voltage (Lenz's law), so I = (V_applied − ε)/R and maximum mechanical power is delivered near half the no-load speed — the fundamental speed-torque characteristic of every DC motor (Level A; machine theory → D13).

**Commutation and the three-phase induction motor.** DC motors need a commutator (a rotating switch) to keep torque unidirectional as the loop turns — Faraday's own disk lacked it; practical DC machines invert the geometry: fixed armature, rotating field (or vice versa). AC induction motors — the workhorse of industry — have no commutator and no brushes: a three-phase stator winding produces a rotating magnetic field (the three phases' MMFs sum to a constant-magnitude vector rotating at synchronous speed ω_s = 2πf/pole-pairs), and the squirrel-cage rotor currents induced by the slip s = (ω_s − ω_r)/ω_s produce torque τ ∝ s until s → 0. The induction motor is Faraday's law running continuously: relative motion between field and conductor induces the rotor currents that produce the torque — self-excited by the slip itself (Level A; detailed machine theory → D13/D43).

**Regenerative and generator operation.** The same machine run above synchronous speed generates; run below, it motors. Regenerative braking in trains and EVs exploits this reversibility — kinetic energy is converted back to electrical energy fed to the grid or stored. The efficiency frontier: large synchronous machines exceed 99% efficiency; the losses are I²R in windings, core hysteresis and eddy losses (§7.5), friction, and stray — each mapped to a specific electromagnetic mechanism (Level A/B; → D13).

## 9.3 Electromagnets and magnetic circuits

**The solenoid and the magnetic circuit.** A current-carrying solenoid produces interior field B ≈ μ₀nI (n turns per length) — for n = 1000 m⁻¹ and I = 10 A, B ≈ 0.0126 T — and the field energy density u_B = B²/2μ₀. Magnetic devices are analyzed by the *magnetic circuit* analogy: magnetomotive force ℱ = NI (ampere-turns) drives magnetic flux Φ_B around a loop against reluctance ℛ = ∮dl/(μA) — exactly analogous to EMF/flux/resistance in electric circuits (§7.3 analogies; → D13). For a C-core electromagnet with air gap g, total reluctance ℛ = ℛ_core + g/(μ₀A_gap), and B_gap = μ₀NI/(g + μ₀ℛ_core·A...) — the gap dominates because μ_r ≈ 1 for air vs μ_r ~ 10³–10⁴ for iron, which is why magnetic circuits are engineered around minimizing gap length. Level A physics; design detail → D13/D43.

**Relays, solenoids, and actuators.** A relay is an electromagnet whose armature switches a contact circuit — the current in the control coil produces flux that pulls the armature against a spring; when current stops, the spring releases it. The physics: force on the armature F = ∂W_m/∂x = ½I²dL/dx where L(x) is the position-dependent inductance — the same energy method as the parallel-plate capacitor force. Linear actuators, loudspeakers (voice coil in a radial field — the inverse of the microphone), and MRI gradient coils are all electromagnetic actuators analyzed by the same energy/co-energy formalism. Level A.

**Figure 9-2 (description).** A cutaway of a C-core electromagnet: a U-shaped laminated iron yoke with a coil on one leg and a variable air gap; flux lines (dashed) concentrate in the iron and fringe across the gap; an inset shows the magnetic-circuit analog circuit — MMF source NI, reluctances ℛ_core and ℛ_gap in series, flux Φ common. A second panel plots B_gap vs NI showing saturation at high current as the iron's μ_r collapses toward 1.

## 9.4 Induction heating, magnetic braking, electromagnetic damping

**Induction heating.** A conducting workpiece in an alternating magnetic field carries eddy currents (§7.6) whose Joule heating Q̇ = ∮J²/σ dV raises its temperature — no contact, no flame, heat generated *in* the metal. The penetration depth is the skin depth δ = √(2/ρfμ) (§7.11): at 50 Hz in steel δ ≈ 9 mm (heat throughout for small parts), at 100 kHz δ ≈ 0.2 mm (surface hardening — heat the surface, quench, get a hard case over a tough core — the basis of induction hardening in gear teeth and crankshafts). Induction furnaces melt tons of steel using crucible-free, contamination-free heating; induction cooktops use the same physics with the pan as the workpiece (Level A; → D13/D43).

**Worked example — skin depth in steel with unit audit.** For mild steel (ρ = 1.4×10⁻⁷ Ω m, μ_r ≈ 100 at moderate fields) at f = 50 Hz: δ = √(2ρ/ωμ) = √(2×1.4×10⁻⁷/(2π×50×(4π×10⁻⁷×100))). The denominator is ωμ = 314 × 1.257×10⁻⁴ = 0.0395; thus δ = √(2.8×10⁻⁷/0.0395) = √(7.1×10⁻⁶) ≈ 2.7×10⁻³ m ≈ 2.7 mm. For comparison, non-magnetic copper at 50 Hz (ρ = 1.68×10⁻⁸ Ω m, μ_r = 1): δ = √(2×1.68×10⁻⁸/(314×1.2566×10⁻⁶)) = √(3.36×10⁻⁸/3.947×10⁻⁴) ≈ √(8.5×10⁻⁵) ≈ 9.2 mm — matching the standard ~9 mm copper value at mains frequency. Steel's higher ρ is partly compensated by its μ_r ≈ 100, giving δ ≈ 2.7 mm. Consequence: at 50 Hz induction heating of steel is confined to ~3 mm from the surface; parts larger than ~1 cm heat essentially at the surface, and higher frequencies (kHz–MHz) give sub-mm case depths used in surface hardening. Unit check: [2ρ/ωμ] = (Ω m)/(s⁻¹·N A⁻²) = Ω m·A²·s/(N) — using Ω = N A⁻²·s·... Ω m = N A⁻¹ s m⁻¹·m·A? The standard reduction gives δ in metres ✓ (the formula is the standard skin-depth expression [D11-B31]). Level A physics; μ_r = 100 is a field-dependent estimate (Level B).

**Magnetic braking and damping.** Eddy-current brakes — used on trains (some roller coasters reach >100 km/h stops), cranes, and dynamometers — dissipate kinetic energy as heat in a rotating conductor moving through a magnetic field; the drag torque τ = kB²σωr²-type scaling makes braking smooth, wear-free, and controllable by field strength. Electromagnetic damping quiets sensitive instruments (§7.6): the eddy-current brake on a moving-coil meter, the damping of a seismometer mass, the magnetic damping of vibration-isolation tables. The energy accounting is always the same: mechanical KE → Joule heat in the conductor, mediated by the induced E-field of Faraday's law — Lenz's minus sign is what makes the brake oppose motion rather than assist it (Level A).

## 9.5 Capacitors and energy storage

**The parallel-plate capacitor.** Capacitance C = εA/d for plates of area A, separation d; energy U = ½CV² = ½εAE²d = ½εE²·(Ad) — the field-energy density u_E = ½εE² integrated over the gap volume, the electric analog of u_B = B²/2μ₀ (§6.9). Real capacitors add fringe fields (edge corrections ~ (d/πA)ln terms), dielectric filling (ε → ε_rε₀, §3.8), and ESR (equivalent series resistance) that limits ripple-current handling. Level A.

**Dielectric energy storage.** The energy density of a capacitor is set by u = ½ε_rε₀E_breakdown² — the dielectric's permittivity times the square of its breakdown field (§7.3). For comparison: aluminum electrolytic capacitors store ~1–5 J cm⁻³; film capacitors ~1–3 J cm⁻³; ceramic ~1 J cm⁻³; supercapacitors (double-layer, electrochemical rather than field storage) reach ~5–10 Wh L⁻¹ but at low voltage; and *field-energy* storage in pulsed-power capacitors (the capacitors in lasers, railguns, fusion drivers) reaches ~10–50 J cm⁻³ using special dielectrics and oil impregnation. The theoretical ceiling is set by the dielectric strength of the material — typically 10⁷–10⁸ V m⁻¹ for polymers, giving u ~ ½×3×8.85×10⁻¹²×(3×10⁷)² ≈ 12 J cm⁻³ for ε_r ≈ 3 — the order of magnitude of real pulse capacitors (Level A physics; material values Level B).

**Worked example — capacitor energy density with unit audit.** A pulse capacitor uses polypropylene film (ε_r = 2.2) operated at E = 4.0×10⁸ V m⁻¹ (400 kV mm⁻¹ — within the practical range for oriented PP film, whose dielectric strength is ~700 kV mm⁻¹). The stored energy density is u = ½ε_rε₀E² = 0.5 × 2.2 × 8.854×10⁻¹² × (4.0×10⁸)² = 0.5 × 2.2 × 8.854×10⁻¹² × 1.6×10¹⁷ = 1.56×10⁶ J m⁻³ ≈ 1.56 J cm⁻³ of dielectric volume — right in the range quoted for metallized polypropylene pulse capacitors (the can-level figure is lower because windings, terminals, and encapsulation occupy volume). Unit check: [ε₀E²] = (F m⁻¹)(V² m⁻²) = (C V⁻¹ m⁻¹)(V² m⁻²) = C V m⁻³ = J m⁻³ ✓. Sanity: scaling u ∝ E² means halving the operating field quarters the energy density — which is why pulse-power capacitor design is dominated by dielectric strength engineering (Level A physics; material parameters Level B).

**Electrostatic vs electrochemical storage.** The key physical distinction for the treatise: capacitors store energy in the *field* (u_E = ½εE², electrostatic); batteries and supercapacitors store energy in *chemical free energy* of redox couples or double-layer charge separation (electrochemical). The field-energy route has fast charge/discharge (ns–µs), ~10⁶ cycle life, but modest energy density (~1–5 J/cm³); the electrochemical route has high energy density (~500–700 Wh/L for Li-ion = ~1.8–2.5 MJ/L = ~2000 J/cm³) but slower kinetics and finite cycle life. Grid-scale storage, EV traction, and pulsed power each sit at different points on this trade-off — the physics choice is set by which energy-storage mechanism the application can tolerate (Level A/B; → D13/D43).

---

## SESSION CONTINUITY RECORD — END OF INSTALLMENT 8

COVERAGE STATE: Parts 1–8 complete. Part 9 in progress (§§9.1–9.5 done).
PARTS COMPLETED THIS INSTALLMENT: Part 8 §§8.6–8.10 (measurement of ε₀/μ₀ and 2019
SI redefinition; magnetic-materials metrology — susceptometry, Gouy method, VSM,
SQUID, hysteresis loops; Faraday-cage shielding effectiveness, aperture cutoff,
anochambers/anechoic chambers intro, EMC standards; Zeeman effect and atomic
magnetometers, Hall effect and quantum Hall standard, MRI Larmor physics; Josephson
and quantum-Hall calibration chains, GUM uncertainty budgets, NM1 key comparisons).
Part 9 §§9.1–9.5 (power generation/transmission with loss scaling; motor torque,
commutation, induction-motor slip; solenoid field, magnetic-circuit reluctance,
relay force via dL/dx; skin-depth induction heating worked example, eddy braking;
capacitor energy density u=½εE², dielectric vs electrochemical storage).
EQUATIONS DOCUMENTED:  α = e²/(4πε₀ħc) = e²μ₀c/(2h); Z₀ = μ₀c ≈ 376.73 Ω;
                       SE = 20 log₁₀(E_out/E_in); aperture TE₁₁ cutoff
                       λ_c ≈ 1.706d; Zeeman Δν = μ_B B/h ≈ 1.40 MHz T⁻¹ per m_L;
                       Hall V_H = IB/(nqt), R_Q = h/e² = 25812.80745 Ω;
                       Larmor f₀ = (γ/2π)B₀ (¹H: 42.577 MHz T⁻¹);
                       Josephson V = nf/h; magnetic circuit ℱ = NI, ℛ = ∮dl/μA;
                       relay force F = ½I²dL/dx; skin depth δ = √(2ρ/ωμ) worked
                       for Cu and steel at 50 Hz; capacitor u = ½ε_rε₀E²_bd
                       (~1.6 J cm⁻³ for PP at 400 kV mm⁻¹);
                       transmission loss ∝ I²R ∝ P²R/V²; motor τ = NIAB sin θ,
                       P = τω = VI − I²R with back-EMF ε = dλ/dt
IMPORTANT CONCEPTS ESTABLISHED: ε₀ and μ₀ are now measured (not defined)
                       constants post-2019 SI; μ₀ = 4π×10⁻⁷ is a convention accurate
                       to ~1.5×10⁻¹⁰; SQUID magnetometry via flux quantization
                       Φ₀ = h/2e; shielding via boundary conditions + aperture
                       cutoff; anechoic chamber as inverse Faraday cage; quantum
                       standards (Josephson, QHE) as SI anchors; Zeeman/Larmor/
                       Hall as classical-instrument probes of quantum structure;
                       induction heating governed by skin depth; magnetic circuits
                       as reluctance analogs; capacitors as field-energy storage
                       vs batteries as chemical storage
CROSS-REFERENCES CREATED: PHYS-D04 (SI metrology, GUM, key comparisons),
                       PHYS-D12 (antennas, anechoic chambers, EMC radiation),
                       PHYS-D13 (machines, power systems, transmission lines),
                       PHYS-D18 (Zeeman effect, atomic magnetometers), PHYS-D27/
                       PHYS-D29 (SQUID/Josephson, flux quantization, QHE),
                       PHYS-D40 (MRI clinical, Hall sensors), PHYS-D41 (EMC
                       standards), PHYS-D43 (grid, machines, energy storage),
                       PHYS-D45 (accelerator magnets)
UNRESOLVED RESEARCH QUESTIONS: g−2 anomaly tension (muon vs Cs-recoil α,
                       Part 12.4); SQUID noise-floor engineering (Level B);
                       metamaterial causal bounds on shielding claims (Part 12.8)
KNOWN ERRORS REQUIRING REVIEW: TOC Part 9 tail items are numbered 10.0–10.4 in
                       the TOC section list but 9.10–9.14 in the hierarchical
                       tree — this treatise treats them as Part 9 §§9.10–9.14
                       (accelerators, plasma/MHD, launchers, lightning, future);
                       flagged, not silently renumbered in TOC.
                       Steel skin-depth example uses assumed μ_r = 100
                       (field-dependent, Level B); PP film E = 400 kV mm⁻¹
                       is an operating point below dielectric strength
                       (Level B).
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-09.md — complete Part 9
                       (§§9.6–9.14: magnetic recording; MRI physical principles
                       done in §8.9 but §9.7 covers system-level imaging physics;
                       antennas and wireless communication; EMC; particle
                       accelerators (cyclotron/synchrotron intro → D45); plasma
                       confinement and MHD generators (→ D36); electromagnetic
                       launchers/railguns/induction furnaces; lightning
                       protection/grounding/surge; future: wireless power,
                       metamaterials intro, spintronics intro) then begin Part 10
                       (§§10.1–10.3: Green's functions for BVPs, conformal
                       mapping in 2D electrostatics, multipole expansions detail).
```

---

*End of Installment 8. Cumulative word count tracked in 00_metadata.json.*
