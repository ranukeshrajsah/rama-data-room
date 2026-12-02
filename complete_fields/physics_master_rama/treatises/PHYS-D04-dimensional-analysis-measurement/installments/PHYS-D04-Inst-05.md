---
title: "PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D04-dimensional-analysis-measurement/installments/PHYS-D04-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D04
department: "I — Foundations of Physics"
domain_number: 04
domain_title: Dimensional Analysis and Physical Measurement
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "60,000"
actual_word_count: "7,160 (wc -w); cumulative 26,318 of 60,000 (~44%)"
completion_status: "IN PROGRESS — Installment 5 of 8 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, vectors, elementary calculus, probability and statistics,"
---
# PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT

```
DOCUMENT ID:            PHYS-D04
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          04
DOMAIN TITLE:           Dimensional Analysis and Physical Measurement
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      60,000
ACTUAL WORD COUNT:      7,160 (wc -w); cumulative 26,318 of 60,000 (~44%)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 8 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, vectors, elementary calculus, probability and statistics,
                        basic quantum and statistical mechanics vocabulary
PRIMARY SUBJECTS:       Metrology, dimensional analysis, SI units, measurement uncertainty, physical standards
RELATED DOMAINS:        PHYS-D01..D03 (mechanics, analytical mechanics, mathematical physics), PHYS-D05,
                        PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D12, PHYS-D16, PHYS-D20, PHYS-D24, PHYS-D26,
                        PHYS-D30, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D50
MATHEMATICAL REQUIREMENTS: Measurement models f(x₁..x_N); Monte Carlo propagation (introductory);
                        dimensionless groups; Allan deviation (introductory)
EXPERIMENTAL REQUIREMENTS: Conceptual instrument chains and noise phenomenology; no laboratory
                        work assumed
PRIMARY SOURCES:        SI Brochure 9th ed. (BIPM 2019) [D04-B19]; JCGM 200:2012 (VIM) [D04-B21];
                        JCGM 100:2008 (GUM) [D04-B22]; JCGM 101:2008 (GUM-S1) [D04-B23];
                        JCGM 106:2012 [D04-B24]; NIST TN 1297 [D04-B25]; ISO 80000-1 [D04-B27];
                        Josephson (1962) [D04-B43]; von Klitzing (1986) [D04-B44];
                        Ludlow et al. (2015) [D04-B41]; Steiner (2017) [D04-B42]
SECONDARY SOURCES:      Hunt (1999) [D04-B14]; Freeman (2007) [D04-B15]; Taylor (1997) [D04-B29];
                        Hughes & Hase (2010) [D04-B31]; Kirkup & Frenkel (2018) [D04-B32];
                        Robinson & Schlamminger (2017) [D04-B35]; Stock (2017) [D04-B39];
                        Quinn (2019) [D04-B40]; QUAM:2012 [D04-B46]
KNOWN LIMITATIONS:      Installments 6–8 pending; Parts 8–15 incomplete; CIPM committee
                        roster and Quinn page details carried as audit flags
NEXT INSTALLMENT:       PHYS-D04-Inst-06.md (Parts 8–9: Experimental Foundations + Applications)
```

**Installment:** 05 · **Parts covered:** Part 6 (complete, §§6.1–6.8) + Part 7 (complete, §§7.1–7.10) · **Evidence classification:** Level A claims (defining equations, standard noise formulas, published uncertainties) marked where relevant; Level B–C for representative instrument data and phenomenological coefficients; Level D flagged explicitly.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

*Parts 1–5 established what is measured, how it is counted, and the laws that govern the counting. Part 6 asks a different question: **through what structures does metrological knowledge actually flow?** A framework here is not a law but an organized way of packaging measurement — a model of the measurand, a scheme for propagating doubt, an institutional architecture for distributing standards, or a physical mechanism that makes a unit realizable. The eight frameworks of this part are the load-bearing structures between the abstract laws of Part 5 and the concrete instruments of Part 8.*

## 6.1 The quantity–unit–dimension triad and the SI as a conventional system

Every measurement result is a triple: **a numerical value, attached to a unit, expressing a physical quantity of stated dimension**. The triad is the atomic unit of metrological discourse, and its stability is what makes the corpus's cross-domain comparisons possible. Level A as a definitional structure [D04-B19, D04-B21, D04-B27].

The post-2019 SI makes the triad *explicitly conventional*. The defining constants (h, e, k_B, N_A, c, Δν_Cs) are exact **by convention** — 26th CGPM Resolution 1 stipulated their values rather than measuring them [D04-B19]. Units are therefore *defined*, not discovered; what physics contributes is the **realization**: the physical process through which the defined unit is instantiated with an uncertainty. This definition–realization split is the deepest structural feature of modern metrology: the unit lives in a document, the realization lives in a laboratory, and the uncertainty budget (Part 5) is the accounting of the gap between them. The mise en pratique documents [D04-B20] are the official bridges — for each base unit they specify acceptable realization routes, so that "traceable to the SI" is an operational, checkable claim rather than a slogan. Level A for the framework; Level B for any particular realization's achieved uncertainty.

The practical consequence is that metrology has **two ontologies at once**: a conventional ontology (units and definitions, fixed by vote) and an empirical ontology (realizations and comparisons, fixed by experiment). Frameworks below operate in one or both.

It is worth stating explicitly what the triad *is not*. The SI is not the only possible coherent system: cgs variants, engineering unit systems (lbf·ft·s), and natural units (ℏ = c = k_B = 1, as used throughout quantum field theory and general relativity) are all internally consistent frameworks with their own coherence properties [D04-B27, D04-B28; natural-unit details → PHYS-D16/D21]. What distinguishes the SI is not logical necessity but **institutional uptake**: it is the system to which the world's calibration infrastructure, legal metrology, and scientific literature are traceable. This is a framework claim, not a physics claim — and it is precisely why the institutional layer of §6.6 is load-bearing rather than decorative. The triad also disciplines language: writing "5 kg" is incomplete without context; writing "5 kg ± 0.1 mg (k=2, traceable to IPK-70 via certificate C-1234)" is a metrological statement. The difference between those two strings is the entire subject of this treatise.

## 6.2 The GUM measurement model: y = f(x₁, …, x_N)

The central theoretical object of applied metrology is the **measurement model**: an explicit mathematical relation expressing the measurand estimate y as a function of input estimates x₁,…,x_N, each carrying a standard uncertainty u(xᵢ) and possibly covariances u(xᵢ,xⱼ) [D04-B22, clause 5; D04-B21]. Level A as the framework's canonical form.

A well-formed model has four properties. **(i) Explicitness** — every influence quantity that can shift y enters as an input, including correction terms (temperature, pressure, alignment) written as additive or multiplicative adjustments rather than buried in prose. **(ii) Functional completeness** — the model must capture the dominant physics of the measurement; an omitted influence is a model-form error that no amount of Type A statistics can repair. **(iii) Independence or stated dependence** — inputs assumed uncorrelated must genuinely be so; shared references, common calibrations, and environmental couplings generate covariances that the LPU's second sum (§5.3) exists to capture. **(iv) Adequacy** — the first-order propagation of §5.3 must hold, quantified by GUM-S1's nonlinearity criterion [D04-B23].

Worked example — a worked model in miniature. Consider estimating the resistance of a wire from a four-terminal measurement model y = V/I with u(V)=10 µV (k=1) on V=0.500 000 V and u(I)=1 µA on I=100.000 mA, inputs uncorrelated. Sensitivities: c_V = 1/I = 10 Ω/V·10⁻³... computing directly: y = 5.00000 Ω; ∂y/∂V = 1/I = 10 Ω·V⁻¹ (10 Ω per volt), ∂y/∂I = −V/I² = −500 Ω/A. Contributions: c_V·u(V) = 10 × 10 µV = 100 µΩ... in consistent units: c_V u(V) = (1/0.1 A)(10×10⁻⁶ V) = 10 × 10⁻⁵ = 1.0×10⁻³ Ω; c_I u(I) = (0.5/0.01)(10⁻⁶ A)·... = 50 Ω/A × 1×10⁻⁶ A = 5.0×10⁻⁵ Ω. Then u_c² = (1.0×10⁻³)² + (5.0×10⁻⁵)² = 1.0025×10⁻⁶ Ω² → u_c ≈ 1.001×10⁻³ Ω. Unit check: each cᵢu(xᵢ) carries Ω; their quadrature sum carries Ω² under the root — coherent. Level A (formula), B (numbers illustrative).

## 6.3 Uncertainty frameworks compared: GUM, GUM-S1, Bayesian

Three frameworks now coexist for turning input knowledge into output uncertainty, and their differences are structural, not cosmetic [D04-B22, D04-B23].

- **GUM (JCGM 100:2008)** [D04-B22]: first-order Taylor propagation, law of propagation of uncertainty, Welch–Satterthwaite effective degrees of freedom, U = k·u_c. Conceptually *frequentist-leaning* — uncertainty is a dispersion of plausible values under repeated realization — but operationally agnostic: it consumes whatever standard uncertainties the laboratory assigns. Its known failure modes are documented: strong nonlinearity, non-Gaussian input distributions with asymmetric effects, and dominant model-form doubt.
- **GUM Supplement 1 (JCGM 101:2008)** [D04-B23]: replaces the Taylor step with **Monte Carlo propagation of full input probability distributions** through the model — draw samples from each input PDF (with correlations via copulas or joint sampling), evaluate f, and read the output distribution's mean and standard deviation directly. It is the framework of choice for nonlinear models, asymmetric distributions, and cases where the LPU's linearization fails; computational cost is its only real drawback. QUAM:2012 adopts an analogous Monte Carlo stance for analytical chemistry [D04-B46]. Level A as framework.
- **Bayesian uncertainty quantification**: treats input quantities as random variables with prior distributions updated by measurement data, yielding posterior distributions for the measurand. It is the natural language for *small data, informative priors, and hierarchical models* — and the boundary of this treatise: the philosophical foundations of probability assignments are PHYS-D05's territory, and the statistical machinery (priors, posteriors, MCMC) is PHYS-D07's. Here we note only that Bayesian methods are increasingly used in metrology for key comparisons and complex calibration networks; the GUM itself acknowledges that its Type B evaluations are, in effect, subjective probability assignments in disguise [D04-B22; interpretation flagged Level C — a literature characterization, not a JCGM clause]. Level C for the comparative claim.

**Selection rule (normative, Level A/B):** use GUM first-order when models are mildly nonlinear and inputs near-Gaussian; escalate to GUM-S1 when nonlinearity or non-Gaussianity matters; consider Bayesian machinery when priors carry real information or the model hierarchy is deep. All three must produce the same answer in the linear-Gaussian limit — a built-in cross-check.

One further structural remark belongs here because it is the deepest difference among the three: **what counts as "the result."** The GUM reports a single best estimate y plus an uncertainty u(y) — a point with a radius. GUM-S1 reports the output distribution's mean and standard deviation — the same compression, but obtained by propagation rather than differentiation. The Bayesian framework can report the full posterior — quantiles, credible intervals at any level, probabilities that y exceeds a threshold — without committing to a single coverage convention. This is not merely a reporting difference; it changes what downstream decisions are possible. A conformity assessment asking "what is the probability this part is within tolerance?" is trivial under a posterior and awkward under U = k·u_c (which requires assuming a distribution shape to interpret). The GUM's pragmatic choice — standard uncertainty as a transferable, distribution-free currency — is what made it adoptable worldwide; its cost is that richer probabilistic information is discarded at the point of reporting. Both facts are Level A as descriptions of the frameworks' stated scopes.

## 6.4 Dimensional-analysis frameworks

The π-theorem framework of §5.7 is one member of a family of dimensional structures, each suited to a different problem class:

- **Buckingham π scaling** [D04-B8, D04-B14, D04-B15]: reduces a governing relation among n dimensional variables with rank r to n−r dimensionless groups; the residual function must be determined experimentally or by other means. Framework status: *the* general-purpose reduction tool for scale problems lacking a solved model.
- **Dimensional ODE similarity** [D04-B9]: Darwin's treatment of when a system of homogeneous ODEs admits scaling-invariant solutions — supplies the group structure before one even writes the equations, and underlies classical similarity solutions (boundary layers, blast waves, porous-media flow).
- **Self-similar and asymptotic frameworks** [D04-B11, D04-B12, D04-B14]: intermediate asymptotics and self-similar ansätze where the solution depends on a similarity variable ξ = x/t^α rather than on x and t separately. Tolman's treatment of dimensionless constants and Sedov's engineering applications are the canonical texts [D04-B11, D04-B12].
- **Nondimensionalization** [D04-B15, D04-B32]: choosing characteristic scales to strip dimensions from a *known* model — the computational counterpart of π-analysis, used throughout CFD and FEA (boundary at PHYS-D42).

The framework's documented limits are as important as its reach: π-analysis cannot fix functional forms, cannot supply dimensionless constants, and fails silently when a governing dimension is omitted (§5.6 corollary). Hunt's and Freeman's modern assessments both stress that dimensional analysis is a *constraint-generating* framework, not a predictive one [D04-B14, D04-B15]. Level A for the framework's mathematical status; Level B for its empirical reliability per application.

## 6.5 Similitude frameworks: model testing

Dimensional analysis becomes an **experimental design framework** when applied to physical models: a scaled replica of a ship, aircraft, dam, or structure is tested so that dimensionless groups in the model match those of the prototype [D04-B13, D04-B14]. The governing principle is equality of the relevant dimensionless groups — Reynolds number for viscous-dominated flows, Froude number for free-surface/gravity flows, Mach number for compressibility, Weber number for surface-tension effects [D04-B7, D04-B8].

The framework's internal tension is the central design problem of model testing: **simultaneous group matching is generically impossible.** A Froude–Mach conflict (§7.7) is the standard example — gravity and compressibility effects scale differently with size, so no single model scale satisfies both; engineers resolve it with distorted models, pressurized tunnels, or semi-empirical extrapolation [D04-B13, Level B]. Structural models add elastic similarity (Cauchy number), thermal models add Prandtl/Nusselt numbers; each application inherits the same algebra with different group sets. Level A for the framework; Level B for specific practice details → detailed engineering treatments live in domain treatises (D08 fluids, D41 experimental).

## 6.6 The international metrological system as institutional framework

Metrology's deepest framework is institutional: the architecture that keeps 195+ national metrology systems mutually comparable. Its skeleton, established by the Metre Convention of 20 May 1875 [D04-B39, D04-B40], is:

- **CGPM** — the Conférence Générale des Poids et Mesures, the plenary of member states, meeting roughly quadrennially to adopt resolutions (including the 2019 SI redefinition, Resolution 1 of the 26th CGPM) [D04-B19].
- **CIPM** — the Comité International des Poids et Mesures, the executive committee, which oversees the BIPM and the consultative-committee system. The ten Consultative Committees cover acoustics/vibration, electromagnetism, length, mass, photometry/radiometry, ionizing radiation, thermometry, time and frequency, amount of substance, and related fields; **the exact current roster is carried as a verification flag** (audit item — see continuity record).
- **BIPM** — the Bureau International des Poids et Mesures at Sèvres, custodian of the prototype heritage (the IPK and the metre bar) and publisher of the mise en pratique and key-comparison infrastructure [D04-B20].
- **The Mutual Recognition Arrangement (MRA, 1999)** and its **Key Comparison Database (KCDB)** — the mechanism by which national realizations are shown quantitatively equivalent, analyzed under JCGM 106 [D04-B24, D04-B26].
- **Documentary frameworks** — VIM (terminology) [D04-B21], GUM/GUM-S1 (uncertainty) [D04-B22, D04-B23], ISO 80000 (quantity–unit nomenclature) [D04-B27], the IUPAC Green Book (physical-chemistry conventions) [D04-B28], ISO/IEC 17025 (laboratory competence) [D04-B26].

This framework is what converts private measurement into *public* knowledge: a result is metrologically real only when its traceability chain terminates in an SI realization that has been compared — through documented key comparisons — with the world's others. Level A for institutional facts; Level B for operational details (comparison schedules, KCDB status counts — volatile by design).

Two features of this architecture deserve emphasis because they shape every calibration certificate the corpus will encounter. First, **hierarchical delegation**: the CGPM does not realize units — it delegates realization to the NMIs (national metrology institutes), which in turn disseminate to calibration laboratories accredited under ISO/IEC 17025 [D04-B26]. Each hop adds uncertainty but preserves traceability, provided each link documents its uncertainty budget. Second, **equivalence, not identity**: the MRA does not claim all realizations are equal; it quantifies their *degrees of equivalence* — the pairwise differences with uncertainties — so that a measurement made in Paris and one made in Gaithersburg can be stated on a common footing even when their absolute realizations differ at the 10⁻⁹ level. JCGM 106 [D04-B24] supplies the statistical machinery for these comparisons, including the treatment of inconsistent or discrepant results. The institutional framework is thus not bureaucracy around the physics; it is the mechanism by which "the SI" becomes a single shared reference rather than 100 national approximations.

## 6.7 Quantum realization frameworks: the physics of the standards

Since 1990 (electrical units) and 2019 (all seven base units), the deepest framework in metrology is quantum mechanics itself. Each base unit now has a quantum realization route [D04-B19, D04-B20]:

- **Time/frequency** — the Cs hyperfine transition at 9 192 631 770 Hz, realized in cesium fountains at fractional uncertainties near 10⁻¹⁶ and surpassed by optical clocks approaching 10⁻¹⁸ [D04-B41, D04-B42]. The physics: laser-cooled atoms interrogated on ultra-narrow optical transitions; systematic shifts (blackbody radiation, lattice light, collisions) are themselves metrological problems → PHYS-D20/D24.
- **Voltage** — the Josephson effect: a superconducting junction array biased at frequency f develops steps at V = n·f/K_J with K_J = 2e/h = 483 597.8484… GHz·V⁻¹ exact; arrays of thousands of junctions synthesize voltages to ~10⁻¹⁰ relative [D04-B43, D04-B19]. Level A.
- **Resistance** — the quantum Hall effect: in a two-dimensional electron gas at low temperature and high field, R_H = R_K/i with R_K = h/e² = 25 812.80745… Ω exact and i an integer (typically 2 or 4 in GaAs heterostructures) [D04-B44, D04-B19]. Level A.
- **Mass** — the Kibble balance: a coil carrying current I in field B experiences force mg balanced against electromagnetic force; the electrical power UI is measured against quantum voltage and resistance standards, yielding m = n₁n₂f₁f₂h/(2gv) (§5.1, E10) [D04-B35, D04-B37]. The complementary XRCD route counts silicon atoms: N_A from lattice-parameter interferometry and density [D04-B37].
- **Temperature** — primary thermometry: acoustic gas thermometry (speed of sound → k_B/m), dielectric-constant gas thermometry, Doppler-broadening thermometry; all anchored to exactly defined k_B [D04-B20; realization details Level B].
- **Luminous intensity/radiometry** — cryogenic radiometry chains detector quantum efficiency to the blackbody spectrum; the candela's definition anchors to K_cd = 683 lm·W⁻¹ at 540 THz [D04-B19].

The unifying framework: **quantization converts a continuous classical measurement problem into a counting problem.** Counting is exact; the uncertainty migrates to the *corrections* — leakage currents, contact resistances, blackbody shifts — which is why quantum-realization uncertainties remain finite. Level A for the physics; Level B–C for current state-of-the-art figures.

## 6.8 Framework comparison table

| Framework | Ontology | Strength | Weakness | Status in corpus |
|---|---|---|---|---|
| GUM first-order | frequentist-leaning | transparent, cheap, standardized | linearization, Gaussian assumption | canonical default |
| GUM-S1 Monte Carlo | distributional | exact for nonlinear/non-Gaussian | computational cost, input PDF construction | standard escalation path |
| Bayesian UQ | subjective/posterior | priors, hierarchies, small data | prior sensitivity, philosophical load | boundary → D05/D07 |
| Buckingham π | algebraic | generality, scale-invariance | no functional form, hidden dimensions | constraint generator |
| Dimensional ODE similarity | algebraic | pre-equation group structure | narrow ODE scope | specialized |
| Self-similar/asymptotic | analytical | closed-form regimes | requires matched asymptotics | advanced → D42-adjacent |
| Similitude/model testing | experimental | cheap prototypes | group-conflict, distortion | engineering practice |
| Institutional (BIPM/MRA/KCDB) | conventional | comparability at scale | bureaucracy, latency | the load-bearing layer |
| Quantum realizations | physical | exact constants, counting | correction-dominated uncertainty | the post-2019 core |

**Part 6 synthesis.** Part 6 mapped the structures through which metrological knowledge flows: the triad (6.1) packages results; the GUM model (6.2) formalizes them; three uncertainty frameworks (6.3) price the doubt; four dimensional frameworks (6.4) generate constraints; similitude (6.5) turns constraints into experiments; the institutional system (6.6) distributes the results; and quantum realizations (6.7) ground them in physics. Part 7 now turns to the **phenomena** — the physical mechanisms that make any of this measurable at all.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

*Every framework of Part 6 presupposes a physical chain: something transduces the measurand into a signal, something carries that signal to a detector, and something records it. Part 7 catalogs the phenomena that populate that chain — noise, quantum effects, thermal and mechanical drifts, interference, resonance — at the level needed to understand *why* uncertainty budgets look the way they do. Derivations are deferred: the quantum-mechanical theory of noise is PHYS-D20's, electrodynamics is PHYS-D12's, device physics is PHYS-D30's.*

## 7.1 The phenomenon of measurement: the generic instrument chain

Strip any instrument to essentials and the same five-stage chain appears (VIM-aligned [D04-B21]):

1. **Comparison/reference** — the measurand is set against a standard or reference condition. Weighing compares against calibrated masses; interferometry compares a length against a wavelength; a clock counts oscillations of a reference transition.
2. **Transduction** — the quantity is converted into a different, more tractable quantity: length → phase of light, force → electrical power, temperature → resistance or radiation.
3. **Detection** — the transduced signal is converted to a measurable current, voltage, count, or image at the sensor.
4. **Indication/readout** — the detected signal is displayed, digitized, or converted to a calibrated value.
5. **Recording/processing** — the value is logged, averaged, corrected, and reported with its uncertainty.

Every stage adds uncertainty; the budget of §5.4 is the sum over all of them. The chain is also where *systematic* effects live: transducer nonlinearity, detector spectral response, readout quantization — phenomena that repeat identically and therefore never average away (§3.7). Level A as framework; the taxonomy itself is a VIM-derived organizational claim, Level B.

**Figure 3 — the generic measurement chain (description).** A left-to-right block diagram: [Measurand X] → [Comparator/Reference] → [Transducer] → [Detector/Sensor] → [Readout/ADC] → [Recorded result ŷ ± u(y)]. Beneath each block, annotation slots list the dominant uncertainty contributions: reference realization (u_ref), transducer linearity (u_lin), detector noise (u_noise), quantization (u_q = δ/√12), and correction residuals (u_corr). A vertical dashed line marks the "comparison boundary" — everything to its left is the measurand's physics; everything to its right is instrument physics. This figure makes visible the audit rule of Part 5: the uncertainty of the *recorded* result includes both the measurand's realization uncertainty and the chain's instrumental uncertainty, and only the former is traceable to the SI directly.

## 7.2 Noise phenomenology: why every measurement has a floor

Noise is the irreducible stochastic component of the chain — the phenomenon that makes u(y) > 0 even for a perfect instrument. Three canonical forms organize almost all instrumental noise:

- **Johnson–Nyquist (thermal) noise**: a resistor R at temperature T has open-circuit voltage-noise spectral density S_V = 4k_BTR (V²/Hz) — equipartition applied to the resistor's electromagnetic modes [Level A physics; constants k_B exact per [D04-B19]; derivation → PHYS-D11/D20]. For a measurement bandwidth Δf, rms noise voltage is V_n = √(4k_BTRΔf).
- **Shot noise**: discrete charge carriers produce Poisson fluctuations; a DC current I has current-noise spectral density S_I = 2eI (A²/Hz), with e the exact elementary charge [Level A; → PHYS-D20/D11]. V_n,shot = √(2eIΔf)·R in voltage units across resistance R.
- **1/f (flicker) noise**: an empirical S ∝ 1/f spectrum dominating at low frequencies in semiconductors, contacts, and many sensors — no universal constant exists; its level is device-specific [Level C for universality; the functional form itself Level B].

**Worked example — a voltage-measurement noise floor.** Measure a voltage across R = 1.0 kΩ at T = 300 K with a voltmeter bandwidth Δf = 1.0 kHz, carrying DC current I = 10 µA.

Johnson–Nyquist: V_n,J = √(4k_BTRΔf) = √(4 × 1.380649×10⁻²³ J·K⁻¹ × 300 K × 1.0×10³ Ω × 1.0×10³ Hz). The product inside the root: 4×1.380649e-23×300 = 1.6568e-20 J; ×1e3 Ω × 1e3 Hz = 1.6568e-14 (units J·Ω·Hz = V², since J·Ω = V²·s and ×Hz = V²·s·s⁻¹·... verified: k_BTR has units V²·s; times Δf in Hz (s⁻¹) gives V²). So V_n,J = √(1.6568e-14 V²) = 1.29×10⁻⁷ V ≈ **0.129 µV rms**.

Shot: i_n = √(2eIΔf) = √(2 × 1.602176634e-19 C × 1.0e-5 A × 1.0e3 Hz). Inside root: 2×1.602e-19×1e-5×1e3 = 3.204e-21 A² (C·A·s⁻¹ = A²·... C = A·s, so C·A·Hz = A²·s·s⁻¹ = A²·s⁰... precisely: C·A·(1/s)·... Hz = s⁻¹ → A·s·A·s⁻¹ = A²·s⁰? Recheck: e [C] × I [A] × Δf [s⁻¹] = A·s · A · s⁻¹ = A². ✓). i_n = √(3.204e-21) = 5.66×10⁻¹¹ A = 56.6 pA rms → as voltage across 1 kΩ: 5.66×10⁻⁸ V ≈ **0.0566 µV**.

Quadrature sum: V_n,total = √(0.129² + 0.0566²) ≈ 0.141 µV. The lesson is structural: thermal noise sets the floor *independent of signal*; shot noise scales with current — at I = 10 µA Johnson noise dominates, while at I = 1 mA shot noise would dominate by ~4× (5.66 µV vs 0.129 µV). This is why low-noise design means cryogenics (T ↓), narrow bandwidth (Δf ↓), and impedance engineering (R ↓ where possible). Level A for the formulas and constants; worked numbers computed exactly from exact constants.

## 7.3 Quantum phenomena underpinning standards

The phenomena of §6.7 are the deepest instruments in physics — macroscopic quantum effects that turn voltage and resistance into exact integer ratios:

- **Josephson effect**: Cooper pairs tunnel through a weak superconducting link; the AC Josephson relation f_J = 2eV/h makes voltage steps V_n = n·h·f/(2e) = n·f/K_J. Arrays of ~10⁴ junctions at ~10 GHz produce ~10 V with relative uncertainty ~10⁻¹⁰ [D04-B43, D04-B19]. Level A.
- **Quantum Hall effect**: in a 2DEG at ~1.5 K and ~10 T, the Hall resistance quantizes to R_K/i; contact-resistance and plateau-flatness corrections set the realized uncertainty (~10⁻⁹ achievable routinely, ~10⁻¹⁰ at national labs) [D04-B44]. Level A physics; Level B for current figures.
- **Hyperfine structure**: the Cs 133 ground-state hyperfine splitting (F=4,m_F=0 ↔ F=3,m_F=0) at 9 192 631 770 Hz — a nuclear-spin transition so isolated that it defines the second; fountain clocks realize it at u ~10⁻¹⁶, optical clocks at ~10⁻¹⁸ [D04-B19, D04-B41, D04-B42]. Level A.
- **Photoelectric effect and photometry**: the candela's definition anchors radiant power to luminous flux at 540 THz via K_cd = 683 lm·W⁻¹ exact; detector realizations use cryogenic radiometers calibrated against blackbody physics → PHYS-D14/D15 for the optics. Level A for definition; Level B for realization chains.

The common mechanism: **quantization makes the signal a count, and counts have no calibration curve** — the uncertainty migrates entirely to the corrections (junction leakage, plateau quantization error, clock systematic shifts). This is the framework inversion of classical metrology, where the instrument itself was the uncertain element. Level A as characterization.

## 7.4 Stability, drift, aging, and hysteresis

No artifact or instrument is static; Part 7's most pedestrian phenomena are the slow ones:

- **Drift and aging**: mass artifacts gained/losed mass over decades (the IPK's ~50 µg drift relative to national copies over a century — interpretation debated; flagged Level C as a single-source characterization [D04-B39]); gauge blocks creep under sustained load; electronic standards age through component drift.
- **Hysteresis**: ferromagnetic materials in mass comparators, load cells, and magnetic sensors retain memory of prior excitation; the effect is path-dependent and enters budgets as a Type B rectangular or empirical component [Level B — magnitude is device-specific].
- **Thermal and mechanical relaxation**: instruments equilibrate slowly; a "measurement" taken during transient is a measurement of the transient. Standard practice: soak times, temperature monitoring, and drift-rate modeling in Type A series [D04-B22, D04-B25].

The metrological consequence is that **stability is itself a measurand**: key comparisons and CIPM MRA schedules exist precisely because equivalence decays — a result is traceable to the SI *at a date*, and drift is why calibration certificates carry validity periods. Level A for the framework; Level B–C for specific drift rates.

The drift phenomenology has a useful taxonomy for budget construction. **Deterministic drift** (aging, creep, zero shift) is modeled as a correction with an uncertainty reflecting model adequacy; **stochastic drift** (flicker-frequency noise in clocks, random-walk components in resistance standards) appears in Allan-deviation plots as the flattening or rising right-hand side of σ_y(τ) (§7.9); **event-driven shifts** (thermal cycling, mechanical shock, humidity excursions) are handled by re-calibration triggers rather than modeling. The practical rule: if a drift rate can be measured and is stable, it becomes a correction term; if it is unstable, it sets a recalibration interval; if it cannot be characterized, it contributes a rectangular Type B component. This is the same decision tree that governs every systematic effect in the GUM — drift is not a separate problem, it is the time-dependent face of the systematic-error problem.

## 7.5 Thermal phenomena: expansion, triple points, blackbody radiation

Temperature is metrology's most pervasive nuisance parameter and one of its primary realizands:

- **Thermal expansion**: every length artifact and interferometer end-face expands with α·L·ΔT; for steel gauge blocks α ≈ 11.5×10⁻⁶ K⁻¹ (Level B representative value; material-specific, → Part 13 table). At ΔT = 0.1 K on a 1 m block this contributes ~1.2 µm — the dominant term in the gauge-block budget of §5.8 (Inst-04).
- **Phase-transition fixed points**: the triple point of water (273.16 K exactly — the pre-2019 kelvin definition, still the ITS-90 anchor) is realized in sealed cells whose isotopic composition must be controlled; metal freezing points and the Ga melting point (29.7646 °C) provide secondary fixed points [Level A for the defining values; Level B for cell realization uncertainties → D46/cryogenics].
- **Blackbody radiation**: a cavity at uniform temperature radiates with spectral radiance fixed by Planck's law; total emissive power follows Stefan–Boltzmann, j = σT⁴, with σ = 5.670 374 419×10⁻⁸ W·m⁻²·K⁻⁴ exact (2019 SI) [D04-B19, D04-B38]; spectral peak follows Wien's law λ_max·T = b = 2.897 771 955×10⁻³ m·K [D04-B38]. These relations are the physics of primary radiometry: a blackbody at known T is a * calculable* light source — cryogenic radiometers invert the chain to calibrate detectors against first principles. Level A for the constants; Level B for apparatus details → D14/D15/D20.

The temperature scale itself deserves a framework note: the **ITS-90** (International Temperature Scale of 1990) is a *conventional interpolation* between the defining fixed points — it is not a physical law but an agreed recipe for assigning numerical temperatures from measured quantities (resistance of platinum thermometers, spectral radiance ratios, vapor-pressure cells). Post-2019, the kelvin is defined by k_B exactly, and ITS-90 remains the practical dissemination scale — a beautiful example of the definition/realization split of §6.1 operating at the level of an entire scale. Its fixed points, interpolation formulas, and uncertainty estimates are maintained by the CCT (Consultative Committee for Thermometry); the scale's own uncertainty is typically ~0.1–1 mK depending on range and instrument [Level B for current figures → D06 thermodynamics for the physics].

## 7.6 Scaling, self-similarity, and critical phenomena (introductory)

Beyond engineering similitude (§6.5), dimensional analysis borders the physics of **scaling and universality**: near critical points, correlation length ξ diverges and physical quantities obey power laws with *universal* exponents — dimensionless ratios independent of microscopic details [Level A concept; depth → PHYS-D26 condensed matter, PHYS-D50 emergent]. The dimensional signature: critical exponents are pure numbers, and scaling relations among them (e.g., Rushbrooke, Widom) are homogeneity constraints on the singular part of the free energy — dimensional analysis in exponent space. For metrology this matters twice: (i) critical phenomena provide some of the most precisely tested scaling laws in physics (e.g., the superfluid helium specific-heat exponent measured to ~10⁻⁴); (ii) universality is the deepest example of dimensional reasoning transcending its own scope — exponents are dimensionless *and* material-independent, a combination no naive π-analysis predicts. Level B for the characterization; detailed physics deferred.

## 7.7 Dimensionless-group phenomena: where the groups become physics

The groups of §5.7/E21 are not bookkeeping conveniences; each marks a physical transition or regime:

- **Reynolds number** Re = ρUL/μ: below Re ≈ 2 300 pipe flow is laminar; above it transitions to turbulence — the most reproduced phase-boundary-like result in fluid mechanics [D04-B7; Level A]. For bluff bodies the drag crisis occurs near Re ~ 3–5×10⁵ (Level B — range flagged at Inst-03 as needing a stronger citation; remains an audit item).
- **Froude number** Fr = U/√(gL): governs free-surface flows and ship-wave patterns; the Kelvin wake angle ≈ 19.47° (= arcsin(1/3)) is a pure number emerging from the wave-dispersion geometry — dimensional analysis predicts *that* a wake exists, not its angle; the angle requires the physics [Level A for existence, B for the value → D08].
- **Mach number** Ma = U/c: compressibility effects become non-negligible around Ma ≈ 0.3; shock formation near Ma = 1 — the reason aircraft design cannot be Froude-scaled alone (§6.5's conflict) [Level B textbook].
- **Weber number** We = ρU²L/σ: relative importance of inertia vs surface tension — governs droplet oscillation, atomization, and capillary waves [Level A definition; Level B phenomenology].

The meta-lesson: dimensionless groups mark **regime boundaries** — values where the balance of physical mechanisms shifts. A measurement reported without its governing groups is incomplete in exactly the way an equation without its domain of validity is. Level A.

## 7.8 Interference and diffraction in length metrology

Length is measured against light, and light's wave nature supplies both the ruler and its corrections:

- **Interferometry**: a Michelson-type interferometer compares an end-face position to a fraction of an optical wavelength; fringe subdivision by phase quadrature reaches ~10⁻³–10⁻⁴ of a fringe, and multi-pass/jacking schemes extend baseline length. In vacuum with a stabilized laser (e.g., frequency-stabilized He–Ne at ~632.99 nm), the limiting physics is the refractive-index correction of the medium — which is why length metrology above table-top scale operates in vacuum or corrected air [Level A physics; → D14 for the optics, Level B for realized uncertainties].
- **Grating interferometry**: diffraction from a phase or amplitude grating produces interference orders; the grating period (~0.5–5 µm) is itself calibrated against optical frequencies, giving a "ruler" traceable to the second via c — the modern bridge between length and time standards [Level B].
- **Diffraction-limited resolution**: Abbe's limit d ≈ λ/(2NA) bounds what an optical instrument resolves; relevant when length metrology approaches microscopy scale [Level A → D14].

The unifying framework: **length is now measured in units of time** — via c (exact) and optical frequencies — which is why the 1983 redefinition of the metre (via c) and the 2019 SI are the same event seen from two sides. Level A.

Two further phenomenological subtleties complete the picture. First, **coherence length**: interference requires the optical path difference to stay within the laser's coherence length; stabilized lasers achieve km-scale coherence, which is what permits long-baseline interferometry (and, at the extreme, the space-based gravitational-wave detectors of LISA-class missions — physics → PHYS-D17, metrology role noted). Second, **the Abbe principle**: to measure a length accurately, the measuring scale must be aligned with the measured length — offset (Abbe) errors amplify with the square of the offset angle. This is not merely an instrumental virtue; it is a geometric error law that dimensional analysis alone cannot supply, which is why dimensional checks complement but never replace careful mechanical design. Level A for both statements; instrument-level details → Part 8.

## 7.9 Resonance phenomena in time/frequency metrology

Frequency is the most precisely measurable quantity in physics, and resonance is its instrument:

- **Atomic/molecular resonances**: the clock transition itself is a resonance — interrogation of an undamped two-level system gives a linewidth limited by the interrogation time (Δν ~ 1/T); optical clocks exploit Hz-wide transitions interrogated for seconds [D04-B41, D04-B42]. Level A.
- **Cavity resonances**: optical cavities store light for ~10⁵–10⁶ round trips, converting frequency differences into measurable phase shifts; cavity-stabilized lasers reach linewidths below 1 Hz, and the **optical frequency comb** — a mode-locked laser whose spectrum is an exact harmonic grid f_n = f_ceo + n·f_rep — lets a table-top device compare optical frequencies to microwave standards directly [Level A physics; comb physics → PHYS-D44/D15, Level B for specs].
- **Allan deviation**: frequency stability is characterized by σ_y(τ) = √[½⟨(ȳ_{k+1} − ȳ_k)²⟩], which separates white frequency noise (∝ τ^(−1/2)), flicker (∝ τ⁰ floor), and random walk (∝ τ^(+1/2)) regimes — the time-domain analog of a noise spectrum, and the standard reporting statistic of clock comparisons [Level A definition; → D20/D44 for depth].

The metrological point: resonance converts continuous frequency into a countable, narrow feature — the same quantization logic as §7.3, operating in the time domain. Level A.

## 7.10 Metrological phenomena at extremes

At the frontier, measurement approaches the quantum limits:

- **Single-photon detection**: photometry and radiometry at fluxes of ~10⁶ photons/s or less require photon-counting detectors (PMTs, APDs, SNSPDs) whose quantum efficiency, dark count rate, and timing jitter enter the uncertainty budget as first-class terms [Level B; device physics → D30/D15].
- **Single-electron transport**: electron pumps and single-electron transistors transfer charge one electron at a time at ~GHz rates, generating currents I = ef with relative uncertainty potentially ~10⁻⁸ — a candidate future primary realization of the ampere, still in research status [Level C–D; → PHYS-D30].
- **Quantum projection noise**: measuring N uncorrelated quantum systems gives projection noise ∝ 1/√N — the standard quantum limit that quantum metrology (squeezing, entanglement) aims to beat [Level A physics; depth → PHYS-D24/D44; flagged as active research, cutoff 2026-11].
- **Gravitational redshift in clocks**: optical clocks are now sensitive enough that a 1 cm height difference produces a measurable frequency shift (fractional ~10⁻¹⁸ per cm); "relativistic geodesy" uses clock networks as gravity sensors — a measurement phenomenon that forces time and length metrology to confront general relativity directly [Level A physics; → PHYS-D16/D17; current accuracy figures Level B–C].

**Part 7 synthesis.** The phenomena of Part 7 are the material substrate of every framework of Part 6: noise (7.2) sets the floor; quantum effects (7.3) make the floor calculable; drift and thermal effects (7.4–7.5) bound the long-timescale stability; scaling and dimensionless groups (7.6–7.7) mark where models must change regime; interference and resonance (7.8–7.9) supply the precision rulers; and extreme quantum phenomena (7.10) mark the frontier. Part 8 will now descend to the **experimental practice** — the actual realizations, instruments, calibration chains, and budgets.

## Extended equation catalog (Part 6–7 additions)

| # | Relation | Statement | Domain/level |
|---|----------|-----------|--------------|
| E24 | Measurement model | y = f(x₁,…,x_N) + corrections | GUM framework — A |
| E25 | Johnson–Nyquist | S_V = 4k_BTR (V²/Hz); V_n = √(4k_BTRΔf) | A |
| E26 | Shot noise | S_I = 2eI (A²/Hz); i_n = √(2eIΔf) | A |
| E27 | 1/f noise | S(f) ∝ 1/f, device-specific | C |
| E28 | Stefan–Boltzmann | j = σT⁴, σ = 5.670374419×10⁻⁸ W·m⁻²·K⁻⁴ | A |
| E29 | Wien displacement | λ_max·T = 2.897771955×10⁻³ m·K | A |
| E30 | Josephson voltage | V_n = n·f/K_J, K_J = 483597.8484… GHz·V⁻¹ | A |
| E31 | Quantum Hall | R_H = R_K/i, R_K = 25 812.80745… Ω | A |
| E32 | Allan deviation | σ_y(τ) = √[½⟨(ȳ_{k+1}−ȳ_k)²⟩] | A |
| E33 | Kelvin wake angle | θ = arcsin(1/3) ≈ 19.47° | A (geometry); B (measured) |

---

## SESSION CONTINUITY RECORD (Installment 05)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        04 — Dimensional Analysis and Physical Measurement
CURRENT DOCUMENT ID:   PHYS-D04
CURRENT PART:          6, 7 (both complete)
CURRENT CHAPTER:       Ch. 4 (Parts 1–7 complete)
COMPLETED SECTIONS:    Part 6 §§6.1–6.8 (quantity–unit–dimension triad + SI conventional
                       ontology; GUM measurement model y=f(x₁..x_N) w/ 4 properties +
                       worked V/I resistance example; GUM vs GUM-S1 vs Bayesian
                       selection rule; 4 dimensional frameworks + limits; similitude/
                       model-testing + Froude–Mach conflict; BIPM/CGPM/CIPM/CC/MRA/KCDB
                       institutional framework + JCGM/ISO doc layer; quantum
                       realization frameworks (Cs, Josephson, QHE, Kibble/XRCD,
                       primary thermometry, cryogenic radiometry); 9-row framework
                       comparison table). Part 7 §§7.1–7.10 (5-stage instrument chain
                       + Figure 3; Johnson–Nyquist 4kTR + shot 2eI + 1/f noise w/
                       worked 1kΩ/300K/1kHz/10µA budget → 0.141 µV rms; Josephson/QHE/
                       hyperfine/photoelectric as standards physics; drift/aging/
                       hysteresis + calibration validity; thermal expansion + triple
                       point + Stefan–Boltzmann/Wien constants; critical phenomena
                       intro →D26/D50; Re/Fr/Ma/We regime-boundary phenomena;
                       interferometry + grating + Abbe limit; cavity
                       resonance + optical comb + Allan deviation; single-photon/
                       single-electron SET/quantum projection noise/gravitational
                       redshift geodesy)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 8–15 (see TOC_AND_ALLOCATION.md): Part 8 Experimental
                       Foundations & Measurement (~5,400w) + Part 9 Applications &
                       Technology (~3,600w) share Inst-06; Parts 10–15 in Inst-07–08
APPROXIMATE WORD COUNT: 7,160 (wc -w); cumulative 26,318 of 60,000 (~44%)
SOURCES CONSULTED:     SI Brochure 9th ed. [B19]; mise en pratique [B20]; VIM [B21];
                       GUM [B22]; GUM-S1 [B23]; JCGM 106 [B24]; TN 1297 [B25];
                       ISO 17025 [B26]; ISO 80000-1 [B27]; Green Book [B28]; Taylor
                       [B29]; Bevington [B30]; Hughes & Hase [B31]; Kirkup & Frenkel
                       [B32]; SP 811 [B33]; Kibble–Robinson [B34]; Robinson &
                       Schlamminger [B35]; Newell et al. [B36]; Andreas et al. [B37];
                       CODATA 2018 [B38]; Stock [B39]; Quinn [B40]; Ludlow [B41];
                       Steiner [B42]; Josephson [B43]; von Klitzing [B44]; Alder [B45];
                       QUAM:2012 [B46]; Fourier [B1]; Gauss [B2]; Legendre [B3];
                       Maxwell [B4,B5]; Rayleigh [B6]; Reynolds [B7]; Buckingham
                       [B8]; Darwin [B9]; Bridgman [B10]; Tolman [B11]; Sedov [B12];
                       Langhaar [B13]; Hunt [B14]; Freeman [B15]; Brand [B16];
                       Chauvenet [B17]; Delambre & Méchain [B18]
EQUATIONS DOCUMENTED:  measurement model y=f(x₁..x_N); Johnson–Nyquist S_V=4k_BTR;
                       shot S_I=2eI; Stefan–Boltzmann j=σT⁴ (σ exact);
                       Wien λ_max T = b (b exact); Josephson V_n=nf/K_J;
                       QHE R_H=R_K/i; Allan deviation σ_y(τ); Kelvin wake
                       arcsin(1/3); catalog extended E24–E33
IMPORTANT CONCEPTS ESTABLISHED: definition-vs-realization ontological split;
                       framework-as-structure (not law) framing; GUM/GUM-S1/Bayesian
                       selection rule; quantization→counting mechanism (uncertainty
                       migrates to corrections); dimensionless groups as regime
                       boundaries; stability-as-measurand → calibration validity;
                       length measured in units of time (c + optical frequency);
                       Allan deviation noise taxonomy; optical-comb frequency bridge
CROSS-REFERENCES CREATED: D05/D07 (Bayesian UQ philosophy + statistics), D08 (Re/Fr/
                       Ma/We physics, ship waves, wind tunnels), D11/D12/D20 (noise
                       derivations, QHE/Josephson device physics, clock physics),
                       D14/D15 (interferometry, gratings, photometry optics), D16/D17
                       (relativistic geodesy, gravitational redshift), D24/D30/D44
                       (quantum metrology, SET/electron pumps, frequency combs),
                       D26/D50 (critical phenomena, universality), D41/D42 (model
                       testing practice, CFD/numerical), SUP-03 (legal metrology)
UNRESOLVED RESEARCH QUESTIONS: CIPM consultative-committee roster still unverified
                       against current CIPM list (carried flag, third installment);
                       Quinn Metrologia 56 (2019) 040001 page number still flagged;
                       MICROSCOPE η value flag is a D01-Inst-08 item — NOT used in
                       D04 (no Eötvös-parameter claim made); drag-crisis Re range
                       (~3–5e5) still lacks in-bibliography citation — audit item
                       carried from Inst-03; 1/f noise universality remains Level C
                       (no canonical source in bibliography)
KNOWN ERRORS REQUIRING REVIEW: Inst-03 metadata header ACTUAL WORD COUNT reads
                       "PENDING" — should be patched to its true wc -w at audit;
                       Inst-01 listed a "CCEMW" committee that likely does not exist
                       (roster flag); this installment names committee areas only
EXACT NEXT GENERATION TASK: Write PHYS-D04-Inst-06.md — Parts 8 AND 9 complete per
                       TOC (~9,000w est., likely 7,000–8,000 actual): Part 8
                       Experimental Foundations & Measurement — 8.1 unit realization
                       as experiment (Cs fountain, Kibble balance, XRCD sphere,
                       Josephson array, QHE bar, cryogenic radiometer — w/ real
                       published uncertainty figures Level B); 8.2 instrument
                       taxonomy (balances, comparators, interferometers, clocks,
                       transducers); 8.3 calibration chains + certificates; 8.4
                       traceability chains in practice (mass/length/time/
                       electrical/temperature w/ typical uncertainties); 8.5
                       uncertainty budgets (dominant contributions, sensitivity
                       coefficients — at least one full worked budget w/ real
                       numbers); 8.6 measurement assurance (PT, ILC, CIPM MRA key
                       comparisons, JCGM 106 equivalence); 8.7 instrument selection
                       (accuracy classes, resolution vs uncertainty, guard bands);
                       8.8 historical experiments revisited (Michelson, Kibble
                       lineage, silicon sphere campaigns); 8.9 ISO/IEC 17025
                       accreditation + ILAC; 8.10 digital metrology (DCC, SI-
                       traceable software, sensor fusion). Part 9 Applications —
                       9.1 manufacturing/tolerance metrology (CMM, gauge blocks,
                       surface metrology); 9.2 time/frequency (GNSS, optical clocks,
                       α-variation tests); 9.3 electrical metrology (grids, smart
                       meters, quantum standards dissemination); 9.4 health/medical
                       physics cross-ref D40; 9.5 aerospace dimensional control
                       (D31/D45); 9.6 energy/environment metrology; 9.7 scientific
                       instrumentation; 9.8 dimensional analysis in engineering
                       design (model testing programs); 9.9 unit conversion in
                       practice (Mars Climate Orbiter callback); 9.10 future
                       metrology (relativistic geodesy, quantum sensors, redefinition
                       under review, digital SI). REQUIRED: ≥1 worked example w/
                       real numbers, ≥1 figure description, evidence levels inline,
                       citations only to plan/BIBLIOGRAPHY.md keys.
NOTE: Installments running compact: Inst-01 4,299/9,600; Inst-02 4,597/7,200;
       Inst-03 ~5,200/5,400; Inst-04 4,749/5,400; Inst-05 7,160/9,000.
       Cumulative 26,318 of 60,000 (~44%). Parts 6–7 over-delivered vs compact
       trend — Part 8+9 can absorb a slightly larger share; Part 13 archive still
       flagged for the +3% boost. 00_metadata.json CREATED this session (was
       missing); corpus_index.json regeneration pending at next session.
```

---

*End of Installment 05. Installment 06 descends from frameworks and phenomena to practice — the realizations, instruments, calibration chains, and uncertainty budgets of Parts 8–9.*
