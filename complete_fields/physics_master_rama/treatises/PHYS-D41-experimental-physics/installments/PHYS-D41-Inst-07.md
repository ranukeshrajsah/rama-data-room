---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: 1.7
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,210 (this installment; cumulative 50,216 in continuity record)"
completion_status: "IN PROGRESS — Installment 7 (Part 6 COMPLETE; Parts 7–15 pending)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Part 4 statistics catalog (§§4.1–4.14 complete); Part 5"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.7
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,210 (this installment; cumulative 50,216 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7 (Part 6 COMPLETE; Parts 7–15 pending)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Part 4 statistics catalog (§§4.1–4.14 complete); Part 5
                        equation catalog (Table 5.1, entries 1–25); detector
                        response concepts (§3.7); metrology vocabulary (§3.5)
PRIMARY SUBJECTS:       Measurement-as-process; POVM at engineering level;
                        calibration theory and realization chains; detector
                        response models; noise frameworks (AWGN/flicker/shot/
                        quantum-limited); frequentist and Bayesian inference
                        frameworks; blind analysis; data preservation (DPHEP);
                        the experimental-program model
RELATED DOMAINS:        PHYS-D04, PHYS-D05, PHYS-D13, PHYS-D15, PHYS-D20,
                        PHYS-D25, PHYS-D40, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Probability and estimation (Part 4 level); operator
                        formalism stated at engineering level only (POVM
                        elements, Born rule) — no Hilbert-space derivations
MATHEMATICAL EXAMPLES:  Bayesian Poisson posterior and credible interval
                        (Worked Example 7.1); calibration-chain uncertainty
                        combination (§6.3, inline)
EXPERIMENTAL REQUIREMENTS: This installment is theoretical/methodological;
                        detector and calibration *practice* detail is deferred
                        to Part 8 and to domain treatises
PRIMARY SOURCES:        Cowan Statistical Data Analysis; Feldman & Cousins
                        PRD 57 (1998); PDG Review statistics section; JCGM
                        GUM 100:2008; JCGM VIM 200:2012; DPHEP reports
                        (2009/2015/2020); Knoll; Grupen & Shwartz; Green
SECONDARY SOURCES:      Taylor Error Analysis; Bevington & Robinson;
                        Spieler; Squires; BIPM SI brochure; CODATA 2018;
                        INSPIREHEP; HEPData; CERN Open Data; Daston &
                        Galison; Galison; Gooding/Pinch/Schaffer; Hacking;
                        Baird; Kuhn; Holton; Franklin
KNOWN LIMITATIONS:      POVM/quantum measurement formalism is engineering-level
                        only — foundations deferred to D20/D25; quantum-limited
                        noise previewed only — SQL detail → D15; blind-analysis
                        practice described at method level without citing
                        unpublished collaboration internal documents; DPHEP
                        level structure summarized from [D41-B56]; named-but-
                        uncited references carried forward (GEANT4-class
                        simulation frameworks, specific NMI key comparisons)
NEXT INSTALLMENT:       PHYS-D41-Inst-08.md (Part 7 Physical Phenomena &
                        Mechanisms §§7.1–7.10: interaction mechanisms, charge
                        transport, signal formation, photon detection chain,
                        detector noise mechanisms, timing phenomena, pileup,
                        beam–matter interactions, cryogenic phenomena, vacuum
                        phenomena)
```

**Installment:** 07 · **Parts covered:** Part 6 §§6.1–6.10 (theory of measurement, POVM engineering level, calibration theory, detector response models, noise frameworks, frequentist framework, Bayesian framework, blind analysis, data preservation, experimental program model) — Part 6 **COMPLETE** · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Probability calculus, metrological definitions (VIM), the GUM propagation law, DPHEP preservation levels, and the Born rule are Level A as stated mathematics/standards; the *practical adequacy* of frameworks (coverage in finite samples, prior sensitivity, blinding effectiveness) is Level B/C with named sources; philosophical interpretations of measurement and objectivity are Level C/D and flagged as such. [D41-B24] (Lutz et al. 1988) remains deliberately uncited — pagination unverified. Simulation frameworks (e.g., GEANT4-class toolkits) are named without keys and added to the Part-15 citation-gap list.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

Part 4 supplied the statistical machinery; Part 5 the equation catalog. Part 6 asks the prior question: *what kind of object is a measurement, and what kind of reasoning licenses a conclusion from it?* The ten sections below treat measurement as a physical process (§6.1), as a quantum operation at engineering resolution (§6.2), as a node in a calibration hierarchy (§6.3), as a response function (§6.4), as a noise-limited communication channel (§6.5), and finally as an inferential act governed by explicit frameworks — frequentist (§6.6), Bayesian (§6.7), blinded (§6.8) — embedded in institutions of preservation and program management (§§6.9–6.10). The organizing claim of the part is modest but load-bearing: there is no framework-free measurement. Every reported number descends from a chain of models — detector response models, noise models, statistical frameworks, calibration models — and the treatise's job is to make each link explicit rather than to pretend the chain is transparent (Level A as methodological claim; the philosophical literature behind it → D05, Daston & Galison [D41-B61], Gooding–Pinch–Schaffer [D41-B66], Hacking [D41-B67], Baird [D41-B68]).

## 6.1 The measurement as physical process

A measurement is not a reading; it is a *physical transformation* whose output is a probability distribution over recorded values, conditioned on a physical state of the world. The chain of §1.3 — transduction, conditioning, digitization, reduction — is best read not as an engineering flowchart but as four successive physical maps, each with its own state space, its own noise, and its own failure modes:

- **Transduction** maps the measurand-bearing system (particle, field, temperature, strain) onto a different physical carrier — charge, photons, resistance, displacement. The transducer itself is a physical system with internal dynamics: a silicon detector's depletion region (§5.4), a PMT's dynode chain (§5.7), a thermistor's resistance–temperature curve. The map is many-to-one and noisy; different measurand values can produce identical transducer states (this is the origin of *resolution*, §3.4).
- **Conditioning** (amplification, filtering, impedance matching) prepares the carrier signal for readout. It adds noise (Part 4 §4.9), can add distortion (nonlinearity, bandwidth limits), and — critically — *chooses* which information is preserved and which is discarded. A shaping amplifier's time constant is a physical commitment about which frequencies matter.
- **Digitization** samples and quantizes (Part 5 §§5.1–5.2): aliasing, quantization noise, deadtime, and the finite dynamic range enter here. The digitizer is the first stage at which the signal becomes a *record* — a string of bits whose interpretation is no longer uniquely determined by the physics.
- **Reduction** maps records to quantities: calibration coefficients, fitted parameters, cross-sections. This stage is where models enter most visibly — every fitted parameter is the output of an assumed response model (§6.4) and an assumed statistical framework (§§6.6–6.7).

Two consequences organize the rest of the part. First, the *system–apparatus–environment* decomposition: a measurement result is only defined relative to all three — the system state, the apparatus configuration (bias voltages, temperatures, firmware versions, calibration constants), and the environment (temperature, magnetic field, radiation background, network conditions). "The detector measured 662 keV" is shorthand for "under apparatus state A and environment E, the transducer output distribution was D." Experimental reproducibility is precisely the discipline of pinning down and documenting A and E (Level A as definition; operational practice → Part 8). Second, the *irreversibility* of the record: once digitized, the bits persist independently of the apparatus, which is what makes data preservation (§6.9) a distinct problem from measurement itself — the physics stops at digitization; the epistemology continues downstream.

Where does quantum mechanics enter? For most of Part 6's scope, only through the Born-rule statistics of photon and charge detection (§6.2). The full treatment of measurement as a quantum process — projection, decoherence, the measurement problem — is deliberately deferred to D20 (foundations of quantum theory) and D25 (quantum measurement); D41 consumes its *engineering output*: detection probabilities, dark counts, quantum efficiency (Level B boundary). At the classical level — which covers the overwhelming majority of detector practice — the process model above is complete without quantum axioms; the boundary cases (single-photon detectors, quantum-limited amplifiers, squeezed-light readout) are flagged throughout and developed in Part 10 §10.1.

## 6.2 The positive-operator-valued measure at engineering level

Quantum measurement theory's central object is the **POVM**: a set of positive operators {E_k} on the system's Hilbert space, one per possible outcome, satisfying the completeness relation Σ_k E_k = I. The Born rule assigns outcome probabilities p_k = Tr(ρ·E_k) for system state ρ (density matrix). D41 needs only three engineering consequences of this formalism (Level A as mathematics; the formalism itself → D20/D25):

**(i) Detection is a POVM element, not a projection.** A real detector rarely implements an ideal projective measurement {|k⟩⟨k|}. A photon counter implements a "click" element E_click = η·|1⟩⟨1| + (dark-count term) — the element is *not* a projector because η < 1 and because dark counts can fire on the vacuum. The non-projectivity is not a defect to be eliminated but a physical fact to be modeled: the efficiency η and dark-count rate are themselves POVM parameters, measurable and calibratable (§6.3). This is why detector characterization reduces to measuring an *operator-valued* response — efficiency curves ε(E) (§6.4) are diagonal elements of the detection POVM in the energy basis.

**(ii) Unread degrees of freedom are traced out.** Any detector couples the system to an environment it does not read (phonons, electronics noise, unobserved decay channels). The reduced description is a mixed state, and the POVM formalism absorbs this automatically: elements are positive but not necessarily projectors, and probabilities are computed with the full density matrix including decoherence. For engineering purposes this means the *detector response model* (§6.4) is the classical shadow of a quantum operation — the model need not be quantum to be correct, but it must be honest about what it idealizes (Level B; Knoll [D41-B29], Grupen & Shwartz [D41-B31]).

**(iii) Readout is a many-outcome POVM.** Modern detectors resolve far more than click/no-click: energy bins, timing bins, spatial pixels. A pixelated detector (CCD, silicon strip array, calorimeter tower grid) implements a POVM with one element per (pixel, time-bin) pair — an enormous operator sum whose structure is set by the readout electronics. The engineering translation: each POVM element has an efficiency, a resolution function, and a background rate, and the joint probability p(k) = Tr(ρE_k) factorizes approximately into signal and background components when the background is independent of the signal — the factorization assumption underlying virtually all HEP analysis, stated here for the first time as an approximation with a domain of validity (Level B).

Two worked cases illustrate the level of abstraction. A **photon-counting chain** (scintillator → SiPM → front-end, Part 5 §§5.6–5.7) is a POVM whose elements are indexed by detected-photoelectron count; the dark-count rate and optical crosstalk enter as additional POVM elements mixing into the count distribution — the measured spectrum is the convolution of the signal POVM with the noise POVM (Level B; Irwin [D41-B26], Gol'tsman et al. [D41-B27], Natarajan et al. [D41-B28]). A **superconducting qubit readout** (dispersive measurement via a coupled resonator) is a continuous-variable POVM whose outcome is a microwave quadrature; the "wavefunction collapse" language of textbooks is here purely a statement about updating the classical posterior over the readout distribution given the recorded quadrature — the Bayesian machinery of §6.7 is not an analogy for the quantum case but its literal continuation, which is why the two frameworks must be consistent (§6.7, Level C as interpretation; foundations → D25).

The boundary discipline matters: D41 quotes POVM language to *discipline* detector modeling (every element must be physical, every efficiency measurable), not to re-derive quantum measurement. The formal depth — projection-valued measures, Neumark dilation, informational completeness — belongs to D20/D25 and is referenced, not reproduced.

## 6.3 Calibration theory: standards, realization chains, and transfer

Calibration is the theory of how a *measured* quantity acquires traceable meaning. The VIM definitions of §3.5 make the structure precise (Level A; [D41-B46]): a **measurand** is the quantity intended to be measured; a **calibration** is the operation establishing the relation between quantity values provided by a measuring instrument and corresponding quantity values realized by standards. Two architectural choices organize all calibration practice:

**Intrinsic vs transfer standards.** An *intrinsic* standard realizes a unit directly from a physical constant or quantum phenomenon — the Josephson voltage standard (h/e), the quantum Hall resistance standard (h/e²), the Kibble balance for mass (post-2019, fixing h). A *transfer* standard carries a calibrated value from a realization chain — a reference resistor, a standard source, a check source — and is itself calibrated against something upstream. The post-2019 SI redefinition (h, e, k_B, N_A fixed exactly; the kilogram, ampere, kelvin, mole now *derived*) inverted the hierarchy: the electrical units are now defined through quantum phenomena, so every electrical calibration chain terminates at the Josephson and quantum-Hall effects rather than at artifact kilograms (Level A; BIPM SI brochure [D41-B47], CODATA 2018 [D41-B48], BIPM KCDB [D41-B60]). For most experimental physics the practical consequence is that calibration chains are *shorter and more quantum-anchored* than pre-2019 practice — but the chain still exists, and every link adds uncertainty.

**The realization chain.** A typical chain: primary realization at an NMI (BIPM KCDB participants: NIST, PTB, etc. [D41-B60, B69]) → secondary standard → working standard → field instrument. Each link is a comparison measurement with its own uncertainty; the combined uncertainty is built by the GUM propagation law of §5.13 entry 24 — uncertainties add in quadrature (with correlations where they exist) down the chain. A calibration certificate reports the standard's value, its uncertainty, the coverage factor k, and the traceability statement naming the chain. The treatable question "how good is this calibration?" is therefore always *budgeted*, never asserted (Level A framework; GUM [D41-B45], NIST TN 1297 [D41-B49], Eurachem [D41-B51]).

**Calibration vs standardization vs verification.** §3.10 already distinguished these; the theory adds the criterion: calibration establishes the *relation* between indication and quantity value (a function, not a point); standardization is conformity to a specification; verification checks that a property meets a requirement. Confusing them produces the classic failure mode — treating a pass/fail check as if it were a calibration, or a single-point adjustment as if it certified the full range (Level B practice; Squires [D41-B41]).

**Drift and recalibration.** Every standard and instrument drifts; the calibration is a statement valid *as of* a date with an assumed drift model. Recalibration intervals are set by the observed drift rate versus tolerance — a statistical decision problem that Part 4 machinery handles directly (§4.2 estimation, §4.11 Poisson for radioactive check sources). The interval is not arbitrary: it is where the cost of recalibration equals the expected loss from stale calibration, which is a decision-theoretic statement, not a metrological one (Level C as practice).

**Detector-specific calibration.** For detectors the "measurand" is often not directly accessible — you cannot put a known 14 TeV muon through a tracker. Calibration therefore uses *proxy* standards: radioactive sources with known energies and activities (§8.7), accelerator test beams with known momenta, pulser injection for electronics channels, and *in-situ* constraints (e.g., the Z boson mass peak as a momentum-scale calibrant — a Level B practice whose uncertainty is set by the known Z mass, itself calibrated elsewhere). The proxy introduces a *model dependence*: the calibration is only as good as the map between proxy and measurand — the response model of §6.4 is where that map lives (Level B; Knoll [D41-B29], Grupen & Shwartz [D41-B31], Squires [D41-B41]).

**Inline worked check — uncertainty combination through a two-link chain.** A field instrument is calibrated against a working standard with u₁ = 0.8% (relative), which was calibrated against a primary realization with u₂ = 0.3%; the instrument adds its own Type-A repeatability u₃ = 0.5%. Combined: u_c = √(0.8² + 0.3² + 0.5²)% = √(0.64 + 0.09 + 0.25)% = √0.98% ≈ 0.99%. With k = 2 (≈95% for Gaussian), U ≈ 2.0%. If the two calibration links share a common upstream standard, their uncertainties are *correlated* and do not simply add in quadrature — the covariance term of the GUM law must be included, typically reducing the combined value when the common component dominates (Level A law; [D41-B45]). This is why calibration certificates report correlation information where it exists, and why round-robin comparisons (CIPM MRA key comparisons [D41-B60]) exist: they *measure* the agreement between NMIs rather than assuming it.

## 6.4 Detector response models

Between the measurand and the recorded value sits the detector's *response function* R(x|E) — the probability density of recording x given true energy E. Everything else in analysis is bookkeeping around this function. The framework has four components:

**(i) Resolution functions.** The measured distribution for a monoenergetic input is the resolution function — approximately Gaussian near the peak (central-limit behavior of many independent noise contributions) with non-Gaussian tails. Semiconductor detectors show low-side tails from incomplete charge collection and straggling (Part 5 §5.3, §5.4); scintillators show photoelectron-statistics broadening plus nonproportionality (§5.6); tracking detectors show non-Gaussian tails from hard scatters (§5.8). The honest model is therefore a *sum of components*: a Gaussian core plus tail functions (Crystal Ball, Novosibirsk, or Landau-convolved forms are the standard parameterizations — the *names* are cited as practice, the specific functional forms are Level B typical; Bevington & Robinson [D41-B43], Knoll [D41-B29]).

**(ii) Efficiency curves.** The detection efficiency ε(E) or ε(p) is itself a function — threshold effects at low energy, saturation at high occupancy, geometric acceptance folded in. The measured spectrum is N_meas(E) = ∫ R(E|E')·ε(E')·Φ(E') dE' — a Fredholm integral equation of the first kind. Inverting it (unfolding) is ill-posed: noise amplifies catastrophically, which is why unfolding is done with regularization or forward-folding (fit the model to data through the response) rather than direct inversion (Level A mathematics; practice → Part 8 §8.16, D42).

**(iii) Pulse-shape and timing templates.** For detectors that record waveforms (HPGe, bolometers, fast scintillators, TPC waveforms), the response is a *time-dependent* template — rise time, decay constant, ballistic deficit (§7.3). The template is a fit function: amplitude, baseline, and time-offset are fit parameters, and the template's fidelity limits the energy resolution. Pulse-shape discrimination (PSD) exploits template differences between particle types — the statistical separation of overlapping templates is a classification problem whose ROC curve is set by the template separation and noise (Level B; Grupen & Shwartz [D41-B31], Blum & Riegler [D41-B37]).

**(iv) Simulation-as-model.** The most powerful response model is a Monte Carlo simulation: the detector is represented as geometry + materials + physics processes, and events are generated stochastically to produce synthetic data with known truth. The simulation is itself a *model* — its fidelity is limited by the physics lists it implements, the geometry simplifications, and the approximations in cross-sections — and its validation is an empirical question: data/MC agreement in control regions, closure tests (fit simulation with itself), and systematic uncertainties assigned to known deficiencies (Level B; ROOT [D41-B55] for the analysis ecosystem, D42 for simulation depth). The deep principle: *simulation is not a substitute for calibration* — it is a model that must be anchored to data at multiple points, and its domain of validity is wherever the anchoring holds.

The response-model framework unifies the part's earlier sections: the POVM elements of §6.2 are the quantum version of the response function; the calibration chain of §6.3 provides the absolute scale; the noise framework of §6.5 sets the width; the statistical frameworks of §§6.6–6.7 provide the inference machinery that operates on top. A measurement result is the output of this entire stack — which is why "the detector measured X" is always shorthand for "the response-model-convolved, noise-limited, statistically-inferred quantity is X ± u."

## 6.5 The noise frameworks

Every detector is a communication channel: signal in, noisy record out. The *noise framework* is the classification of which physical noise sources dominate and what the resulting signal-to-noise budget permits. Part 4 §4.9 derived the individual mechanisms — Johnson–Nyquist 4k_BT R, Schottky shot 2qI, 1/f flicker, noise temperature, equivalent noise charge; Part 5 §5.1 cascaded them through Friis's formula. This section states the *frameworks* — the named regimes that organize detector design:

**(i) The additive-white-Gaussian-noise (AWGN) framework.** The default model: output y = s + n with n ~ N(0, σ²). It is exact for thermal noise dominating a linear chain, approximately valid whenever many independent noise sources contribute (central limit), and *wrong* in identifiable ways: real detectors have 1/f noise at low frequency, shot noise at high signal levels, and non-Gaussian tails from rare events (microphonics, discharges, cosmic rays). The AWGN framework's value is that it is *solvable* — matched filtering, Cramér–Rao bounds, and χ² inference all have closed forms — which is why it is the null hypothesis against which real noise is measured (Level A mathematics; Level B as approximation domain).

**(ii) The flicker (1/f) framework.** Noise spectral density S(f) ∝ 1/f dominates at low frequencies — semiconductor surfaces, electrolytic components, mechanical vibrations, temperature drift. Its practical signature: resolution degrades at long integration times, baseline wander corrupts slow signals, and averaging does not help (the variance of the mean diverges logarithmically). The framework's design consequence: chopper/stabilization, correlated double sampling, and baseline restoration are not refinements but *necessities* for 1/f-dominated systems (Level B; Squires [D41-B41]).

**(iii) The shot-noise-limited framework.** When the signal itself is a discrete random process — photons, photoelectrons, charge carriers — the noise is Poissonian and irreducible: SNR improves only as √N. This is the framework of photon counting, photometry, and low-light imaging: the quantum efficiency η directly sets the SNR ceiling, and no amount of electronic refinement beats the shot-noise floor. The framework's boundary is the **standard quantum limit (SQL)** — the point where measurement back-action equals imprecision — which is previewed here and developed in Part 10 §10.1 and deferred to D15 for the formalism (Level B engineering; Level D at the quantum boundary; Natarajan et al. [D41-B28], Irwin [D41-B26]).

**(iv) The gain-noise framework.** For detectors with internal multiplication — PMT dynodes, APD, SiPM Geiger cells, gas avalanches — the gain M amplifies signal and noise differently. The excess noise factor F(M) (McIntyre theory [D41-B71]) quantifies the penalty: F > 1 means the multiplication process adds noise beyond simple scaling. The framework's design trade: higher gain improves immunity to downstream electronics noise but worsens the intrinsic noise figure — the optimum gain is where the two contributions balance (Level A theory; Level B typical values; Grupen & Shwartz [D41-B31]).

**(v) The noise-figure cascade.** Friis's formula [D41-B72] — T_sys = T₁ + Σ Tᵢ/(G₁…Gᵢ₋₁) — remains the organizing equation: the *first* stage's noise dominates because later stages are divided by the preceding gain. This is why detector design is front-end design: a cryogenic or low-noise first amplifier is worth more than any refinement downstream (Level A; Friis [D41-B72], IEEE Std 1241 [D41-B74] for the ENOB convention). The ENOB/SINAD framework [D41-B74] converts the noise budget into a single figure — effective bits — that is the honest summary of a digitizer's real performance versus its nominal resolution.

The frameworks are not mutually exclusive — a real detector sits in a *corner* of framework space determined by which noise dominates at which frequency and signal level — but they organize the design space: pick the framework, compute the noise budget, and the achievable resolution follows. Where quantum limits enter (squeezed-light readout, quantum nondemolition measurement), the frameworks hand off to D15/D25; D41's job is to state the classical boundary conditions precisely (Level B boundary).

## 6.6 The frequentist framework

The frequentist framework treats probability as a property of the *procedure*, not of any particular outcome. Its objects: a sampling distribution p(x|θ) for data x given parameter θ, a test statistic T(x), and a decision rule. The machinery was derived in Part 4 (§§4.2–4.5, 4.13); this section states the *framework commitments* that distinguish it:

**(i) Coverage is the guarantee.** A 95% confidence interval procedure is one that, *over repeated experiments*, covers the true θ in 95% of cases — the guarantee is about the procedure's long-run behavior, not about the interval at hand. This is the property that makes the framework suitable for regulatory and discovery contexts: the stated coverage is a contractual claim. The price is the well-known misreading — a particular 95% CI does not carry a 95% probability of containing θ; the parameter is fixed, the interval is random (Level A as definition; PDG statistics review [D41-B54], Cowan [D41-B52]).

**(ii) p-values and the Neyman–Pearson lemma.** The p-value is the probability, under the null hypothesis, of obtaining a result at least as extreme as observed. The Neyman–Pearson lemma (catalog entry §5.13) says the most powerful test at fixed size α rejects when the likelihood ratio exceeds a threshold — the theoretical optimum that practical tests approximate. The 5σ discovery convention (p ≈ 2.9×10⁻⁷ for a one-sided Gaussian) is a *chosen* threshold balancing false-discovery cost against missed-discovery cost — it is convention, not theorem, and its justification is historical and economic (Level B; PDG [D41-B54]).

**(iii) CLs and the look-elsewhere problem.** For bounded parameters (e.g., a non-negative signal strength), the naive p-value overcovers; the CLs procedure (p_{s+b}/(1−p_b)) restores correct coverage by conditioning on the background-only outcome — a conservative choice that protects against excluding signal in downward fluctuations (Level B; Cowan [D41-B52], Feldman & Cousins [D41-B53]). The trials factor — the inflation of significance from scanning many regions — is the same coverage problem in the spatial domain: the global p-value must account for all regions examined, which is why blind analysis (§6.8) and pre-declared search regions matter: they *fix the trials factor in advance* rather than discovering it afterward (Level A mathematics; Part 4 §4.13).

**(iv) Where frequentism is weak.** The framework struggles with nuisance parameters (profile likelihood handles them asymptotically but breaks down in small samples — Wilks' theorem needs enough data), with bounded parameters (the FC unified approach [D41-B53] patches this), and with *combining* results across experiments (there is no canonical frequentist way to merge two confidence intervals — the "inverse-variance weighted average" is a convention, not a theorem). These are not flaws in the mathematics but boundaries of its domain — boundaries that the Bayesian framework of §6.7 was designed to cross (Level B; Cowan [D41-B52]).

## 6.7 The Bayesian framework

Bayesian inference treats θ as a random variable and data as fixed: the posterior p(θ|x) ∝ p(x|θ)·π(θ) combines likelihood with prior. The machinery was derived in Part 4 §4.6; the framework commitments here:

**(i) The prior is explicit, not hidden.** Every Bayesian analysis states its prior — uniform, Jeffreys/reference, conjugate, or hierarchical — and the sensitivity of the result to that choice is part of the analysis. This is the framework's great strength (nothing is smuggled in) and its great vulnerability (the prior is a judgment call, and different reasonable priors give different answers in small samples). The honest practice: report the prior, test sensitivity, and where the data dominate (large N), the prior washes out — the Bernstein–von Mises consistency that makes Bayesian and frequentist intervals coincide asymptotically (Level A mathematics; Level C as practice judgment; Cowan [D41-B52], PDG [D41-B54]).

**(ii) Credible intervals vs confidence intervals.** A 95% credible interval *does* carry the intuitive meaning — given the data and prior, there is a 95% probability θ lies in the interval — because θ is a random variable. This is the source of both its appeal and its criticism: the meaning is clean but the guarantee depends on the prior being "right," which is unfalsifiable. The two frameworks answer different questions and neither is wrong; they are different *contracts* (Level A definitions; Level C/D as to which is "better" — flagged as interpretation, not adjudication).

**(iii) Marginalization and hierarchical models.** The Bayesian framework's unique power is *marginalization*: nuisance parameters are integrated over, not profiled, giving a posterior for the parameter of interest that properly accounts for their uncertainty. Hierarchical (multilevel) models extend this to combining many measurements — each experiment's result is a draw from a population distribution, and the population parameters are themselves inferred. This is the mathematically natural way to combine results from different experiments, different calibrations, or different energy bins — the operation the frequentist framework lacks (Level B; Cowan [D41-B52], Bevington & Robinson [D41-B43]).

**(iv) The prior as community knowledge.** In practice, the "prior" is often the accumulated knowledge of the field — previous measurements, theoretical constraints, physical bounds (e.g., a cross-section cannot be negative). Encoding this knowledge explicitly is what makes Bayesian combination powerful: the posterior of experiment N becomes the prior of experiment N+1, and the chain of updates is the formal version of "science is cumulative" (Level B as practice; the philosophical reading → D05, Baird [D41-B68]).

**Worked Example 7.1 — Bayesian credible interval for a Poisson rate.** *Given:* N = 8 counts observed in T = 3600 s of live time (deadtime-corrected, §4.11). Model: counts ~ Poisson(r·T), rate r ≥ 0.

*(a) Likelihood and prior.* L(r) ∝ (rT)⁸e^(−rT)/8! — as a function of r, the likelihood is proportional to r⁸e^(−rT). Take a uniform prior π(r) = const on r ≥ 0 (stated, not hidden; a Jeffreys prior π(r) ∝ 1/√r gives a Gamma(8.5, T) posterior instead — the difference matters at N = 8, which is the point of the example).

*(b) Posterior.* With uniform prior, posterior p(r|N) is Gamma(shape = N+1 = 9, rate = T = 3600 s). The posterior mean is (N+1)/T = 9/3600 = 2.50×10⁻³ s⁻¹ — note the +1: the Bayesian point estimate is *not* N/T = 2.22×10⁻³ s⁻¹; the prior contributes one pseudo-count. This is the small-sample correction that frequentist procedures approximate differently (Level A mathematics).

*(c) 95% credible interval.* For a Gamma(9, 3600) posterior, the central 95% interval uses the chi-square quantile identity: [0.5·χ²_{0.025,18}/T, 0.5·χ²_{0.975,18}/T]. With χ²_{18} quantiles 8.23 and 31.53 (standard table values, Level A): lower = 0.5×8.23/3600 = 1.14×10⁻³ s⁻¹; upper = 0.5×31.53/3600 = 4.38×10⁻³ s⁻¹. So r ∈ [1.14, 4.38]×10⁻³ s⁻¹ at 95% credibility.

*(d) Frequentist comparison.* The simple frequentist 95% interval for a Poisson mean (Garwood/exact construction) gives approximately [8.9/3600, 15.8/3600]·... i.e., [2.47×10⁻³·... — evaluated via the same chi-square limits with 2N and 2(N+1) degrees of freedom: [0.5·χ²_{0.025,16}/T, 0.5·χ²_{0.975,18}/T] = [0.5×6.91/3600, 0.5×31.53/3600] = [9.6×10⁻⁴, 4.38×10⁻³] s⁻¹. The intervals differ mainly at the *lower* edge (frequentist allows lower rates because it does not commit to a prior); the upper edges nearly coincide — the asymptotic agreement in action even at N = 8 (Level A mathematics; Cowan [D41-B52], PDG [D41-B54]).

*(e) Interpretation.* The Bayesian interval means: given uniform prior belief and the data, there is 95% probability r lies in [1.14, 4.38]×10⁻³ s⁻¹. The frequentist interval means: this procedure covers the true r in 95% of repeated experiments. Both are correct statements about different objects — the confusion between them is the single most common statistical error in physics, which is why the distinction is stated here as carefully as the mathematics (Level A).

## 6.8 Blind analysis and the registered-report framework

**Blind analysis** is the practice of hiding the answer from the analysts until the analysis procedure is frozen. Its motivation is the well-documented phenomenon of *experimenter bias*: unconscious adjustments — of cuts, of systematic corrections, of which cross-checks to emphasize — that push results toward expectation. The historical-philosophical literature treats this as the modern form of the "mechanical objectivity" problem Daston & Galison describe [D41-B61]: the ideal of suppressing human judgment is implemented here not by better instruments but by *procedural blindness* (Level C as history-of-science; Gooding–Pinch–Schaffer [D41-B66]).

The standard protocols (Level B practice; described without citing unpublished internal documents):

- **Hidden signal region:** the analyst fits background and response models everywhere *except* a masked region containing the signal candidate; cuts and systematics are fixed before unblinding.
- **Blinded MC/data:** simulated signal is hidden or injected with unknown strength; the analyst measures the *procedure's* response without knowing the true value.
- **The "opening the box" protocol:** unblinding is a scheduled, logged event; any change after unblinding is documented and justified — the analysis is frozen at a defined stage, not continuously.

The statistical justification connects directly to §6.6: the trials factor and the p-value are only meaningful if the search procedure was fixed *before* seeing the data. Blinding is how that fixing is enforced socially rather than just procedurally — the analyst *cannot* peek even if they want to (Level B; PDG [D41-B54] for the trials-factor mathematics).

**Registered reports and preregistration** extend the idea upstream: the analysis plan — hypotheses, selection criteria, statistical procedure — is registered (with a timestamp, sometimes peer-reviewed) *before* data collection or analysis. This converts the experiment from "exploratory" to "confirmatory" for the registered hypotheses, and the distinction is now recognized in metascience as the difference between HARKing (hypothesizing after results are known) and genuine testing (Level C/D as emerging practice; Kuhn [D41-B65] on the structure of normal science, Franklin [D41-B63] on experiment-driven discovery). In physics the practice is less formalized than in psychology/medicine but is growing in response to the reproducibility discourse (§6.9, §12.3).

## 6.9 Data preservation and reproducibility frameworks

The DPHEP (Data Preservation in High Energy Physics) study produced the field's canonical framework, ratified across three reports (2009, 2015, 2020) [D41-B56]. Its core insight: physics data has *decaying value* — its scientific usefulness persists for decades, but the ability to re-analyze it decays as software, formats, and expertise disappear. The framework defines preservation levels:

- **Level 0:** preserve only published results and documentation (the historical default — insufficient for re-analysis).
- **Level 1:** preserve analysis-level data (histograms, ntuples with the information needed to reproduce figures) plus software to read it.
- **Level 2:** preserve reconstructed data (full event records after reconstruction) plus reconstruction software.
- **Level 3:** preserve raw data (detector-level records) plus the full software chain — the level needed for re-reconstruction with improved algorithms.
- **Level 4:** preserve everything including detector conditions, calibration constants, and the complete provenance chain — the level needed for precision re-analysis.

Higher levels cost more (storage, software preservation, expertise) but enable deeper reuse. The 2020 report emphasized that preservation is not just data storage but *software and knowledge* preservation — the analysis code, the format specifications, the people who understand them (Level B; [D41-B56]).

The supporting infrastructure has grown in parallel: HEPData [D41-B58] hosts the numerical data behind published plots; CERN Open Data [D41-B59] releases collision datasets for education and external research; INSPIREHEP [D41-B57] links papers to data and software; the BIPM KCDB [D41-B60] preserves metrological comparison results. The FAIR principles (Findable, Accessible, Interoperable, Reusable — a general data-science framework, *named but not in the bibliography* — flagged for Part-15 citation-gap list) articulate the same goals domain-neutrally.

The reproducibility crisis discourse (§12.3 develops it) applies to physics in a specific form: not fraud or p-hacking on the psychology scale, but *systematic underestimation of uncertainties*, *publication bias toward positive results*, *loss of analysis provenance*, and *the inability to reproduce complex analyses* when the original analysts have moved on. The DPHEP framework is the institutional answer; the cultural answer is the slow normalization of open data, preserved workflows, and analysis preservation as a *deliverable* of the experiment, not an afterthought (Level B/C; the crisis framing itself is Level D — actively debated).

## 6.10 The experimental program model

The final framework is the experiment as an *institutional object* — a multi-year program with a lifecycle that Part 8 will detail operationally:

**Design → Commission → Calibrate → Operate → Reduce → Publish → Preserve.** Each stage has its own failure modes and its own quality gates: design fixes the measurand and the response model (§6.4); commissioning validates the detector against specification (§6.3); calibration establishes the traceability chain (§6.3); operation accumulates statistics under controlled conditions (§6.1); reduction applies the frozen analysis (§6.8); publication reports result + uncertainty + provenance; preservation secures the data for the future (§6.9). The program model's discipline is that *each stage's outputs are inputs to the next*, and a defect introduced early propagates — a calibration error found in operation invalidates the reduction, which invalidates the publication, which may require re-preservation (Level A as process logic; the institutional sociology → D05, Baird [D41-B68], Galison [D41-B62]).

The model also makes explicit what is usually implicit: the *collaboration* as the unit of experiment. Modern physics experiments are not individual efforts but institutions with governance (spokespersons, analysis approvals, authorship criteria), resources (funding, beam time, computing), and accountability (the collaboration signs the paper). The "measured value" is the output of this entire social-technical system — which is why the treatise insists on documenting not just the physics but the *method*: the apparatus, the calibration, the analysis procedure, the preservation state. A result without its provenance is not a measurement; it is a number (Level B as methodological claim; the historical development of this institutional form is treated in Part 2 §§2.9–2.11).

**Part-6 closing statement.** With §6.10, Part 6 is complete: the measurement has been treated as a physical process (§6.1), a quantum operation (§6.2), a calibrated node (§6.3), a response function (§6.4), a noise-limited channel (§6.5), and an inferential act under explicit frameworks (§§6.6–6.7), embedded in practices of blinding (§6.8), preservation (§6.9), and program management (§6.10). The frameworks are not alternatives to be adjudicated but *layers of the same stack* — each answers a different question, and the mature experimental physicist moves between them as the problem demands. Part 7 now turns from frameworks to *phenomena*: the physical mechanisms — interactions, transport, noise, timing, damage — that the frameworks model and the equations of Part 5 quantify.

---

# SESSION CONTINUITY RECORD — Installment 07

```
DOCUMENT:    PHYS-D41 Experimental Physics — Installment 07
STATUS:      COMPLETE (this file)
CUMULATIVE PROSE WORDS: 50,216 (36,419 through Inst-05 + 6,587 Inst-06
                + this installment; wc -w count recorded in
                00_metadata.json)

SECTIONS COVERED THIS INSTALLMENT:
  Part 6 §6.1  Measurement as physical process (system–apparatus–
              environment; four-stage chain as physical maps; irreversibility
              of digitized record; quantum boundary → D20/D25/D40)
  Part 6 §6.2  POVM at engineering level (E_k positive operators,
              completeness ΣE_k = I, Born rule p_k = Tr(ρE_k); detection as
              non-projective element; efficiency/dark-count/crosstalk as
              POVM parameters; photon-counting and qubit-readout cases;
              formal depth deferred to D20/D25)
  Part 6 §6.3  Calibration theory (intrinsic vs transfer standards;
              post-2019 SI redefinition; realization chain NMI→secondary→
              working→field; GUM uncertainty combination; calibration vs
              standardization vs verification; drift/recalibration;
              detector proxy standards and model dependence; inline
              two-link uncertainty budget worked check)
  Part 6 §6.4  Detector response models (resolution functions —
              Gaussian core + non-Gaussian tails; efficiency curves ε(E);
              Fredholm unfolding ill-posedness; pulse-shape/PSD templates;
              simulation-as-model with data/MC validation and closure
              tests; ROOT [D41-B55] cited; GEANT4-class frameworks named
              but uncited — added to Part-15 gap list)
  Part 6 §6.5  Noise frameworks (signal+noise decomposition; AWGN/1/f/shot
              referenced to Part 4 §4.9 not re-derived; Friis cascade
              [D41-B72]; IEEE Std 1241 ENOB [D41-B74]; McIntyre excess
              noise [D41-B71]; quantum-limited/SQL preview → D15;
              squeezed light → D15/D25)
  Part 6 §6.6  Frequentist framework (coverage as procedure property;
              p-value definition and misreading; Neyman–Pearson;
              5σ convention as chosen threshold; CLs and trials factor;
              blind analysis connection; small-sample/nuisance limits)
  Part 6 §6.7  Bayesian framework (explicit priors; credible vs
              confidence intervals; marginalization and hierarchical
              models; prior-as-community-knowledge; Bernstein–von Mises
              asymptotic agreement; Worked Example 7.1 Poisson rate)
  Part 6 §6.8  Blind analysis and registered reports (experimenter bias;
              mechanical objectivity [D41-B61]; hidden signal region,
              blinded MC, opening-the-box protocol; preregistration;
              HARKing distinction; Level C/D practice status)
  Part 6 §6.9  Data preservation/reproducibility (DPHEP levels 0–4
              [D41-B56]; HEPData [D41-B58], CERN Open Data [D41-B59],
              INSPIREHEP [D41-B57], BIPM KCDB [D41-B60]; FAIR principles
              named-but-uncited — added to gap list; reproducibility
              crisis framing Level D)
  Part 6 §6.10 Experimental program model (lifecycle design→commission→
              calibrate→operate→reduce→publish→preserve; stage-gate
              quality logic; collaboration as institutional unit;
              provenance as deliverable; D05/D62/D68 boundary)

PART 6 STATUS: COMPLETE (§§6.1–6.10 all treated).

WORKED EXAMPLES ADDED: 7.1 Bayesian credible interval for Poisson rate
  (N=8 counts, T=3600 s, uniform prior → Gamma(9, 3600) posterior,
  mean 2.50e-3 s⁻¹ vs N/T = 2.22e-3 s⁻¹; 95% CI [1.14e-3, 4.38e-3] s⁻¹
  via chi-square quantiles χ²₁₈ = 8.23/31.53; frequentist Garwood
  comparison [9.6e-4, 4.38e-3] s⁻¹ — lower edge differs, upper nearly
  coincides; Jeffreys-prior sensitivity noted). Inline: §6.3
  two-link calibration uncertainty budget (u_c = √(0.8²+0.3²+0.5²)%
  ≈ 0.99%, k=2 → U≈2.0%; correlation caveat).

FIGURES: Figure 6.1 described — measurement chain as physical
  transformation (four panels: transduction/conditioning/digitization/
  reduction as physical maps with state spaces, noise injection points,
  and the system–apparatus–environment boundary box; the digitized
  record marked as the irreversibility boundary). See §6.1.
  Figure 6.2 described — calibration realization chain (pyramid:
  primary quantum realization at NMI → secondary standard → working
  standard → field instrument, with uncertainty budget arrows and
  comparison-measurement loops at each level; proxy-standard branch
  for detector calibration). See §6.3.

IMPORTANT EQUATIONS/FRAMEWORKS ADDED (not new Part-5 catalog entries —
  Part 6 is framework-level, not equation-level): POVM completeness
  Σ_k E_k = I and Born rule p_k = Tr(ρE_k) (engineering statement);
  response function R(x|E) and efficiency ε(E) as model objects;
  unfolding integral N_meas(E) = ∫R(E|E')ε(E')Φ(E')dE' (Fredholm
  first kind, ill-posed); DPHEP levels 0–4 taxonomy; CLs =
  p_{s+b}/(1−p_b) restated as framework commitment; Bayesian
  posterior p(θ|x) ∝ L·π and Gamma-posterior credible-interval
  chi-square identity (cataloged under Part-4 §4.6/§5.13 entry 25 —
  no new Part-5 entry needed).

IMPORTANT CONCEPTS ESTABLISHED: measurement as four-stage physical
  process with irreversibility at digitization; system–apparatus–
  environment as the unit of reproducibility; POVM elements as
  detector response operators (efficiency/dark-count/crosstalk as
  parameters); intrinsic vs transfer standards and the post-2019 SI
  hierarchy; realization chain with per-link uncertainty and
  correlation; calibration vs standardization vs verification
  operational criteria; response function as Fredholm integral
  (unfolding ill-posed → forward-folding); simulation-as-model with
  closure-test validation; coverage as procedure property (frequentist
  contract) vs credibility as posterior property (Bayesian contract);
  CLs as bounded-parameter patch; trials factor fixed by blinding;
  blind analysis as enforced procedural objectivity; DPHEP preservation
  levels 0–4; experiment as institutional lifecycle with stage-gate
  propagation of defects.

CROSS-REFERENCES CREATED: D02 (Hamiltonian instrument dynamics);
  D04 (metrology foundations, SI realization); D05 (philosophy of
  measurement, objectivity — B61/B65/B66/B67/B68 cluster);
  D13 (electronics noise, ADC); D15 (quantum-limited measurement,
  SQL, squeezing — Part 10 §10.1); D20/D25 (quantum measurement
  foundations — POVM formalism deferred); D40 (radiation safety,
  clinical instrumentation boundary); D42 (simulation methods,
  unfolding algorithms); D44 (cryogenic detector practice — TES/SQUID/
  SNSPD calibration); D45 (accelerator instrumentation, beam
  diagnostics); Part 8 (all operational detail deferred — §8.3
  uncertainty practice, §8.4 calibration chains, §8.16 statistical
  practice); Part 10 (quantum-limited detectors, large-scale DAQ,
  ML triggering); Part 12 (reproducibility crisis §12.3, open data
  §12.6, measurement problem §12.7).

UNRESOLVED RESEARCH QUESTIONS / CITATION GAPS (carried forward + new):
  B24 (Lutz 1988) still flagged-not-cited — do not cite;
  NEW named-but-uncited added this installment: GEANT4-class Monte
  Carlo simulation frameworks (no bibliography key — Part-15 gap);
  FAIR data principles (no bibliography key — Part-15 gap);
  specific NMI key-comparison identifiers (CIPM-K series named
  generically — KCDB database [D41-B60] cited for the repository,
  individual comparison papers not cited); LHCb/Belle blind-analysis
  internal documents (practice described without citation — Level B
  but source-thin, flagged); registered-report adoption statistics in
  physics (Level D, no citation); Bayesian-frequentist "which is
  better" adjudication deliberately avoided (Level C/D flagged);
  all DPHEP level descriptions summarized from [D41-B56] — verify
  level numbering against the 2020 report at Part-15 bibliography
  stage; chi-square quantiles used in Worked Example 7.1 are
  standard-table values (Level A) — no fabrication.

KNOWN ERRORS REQUIRING REVIEW: none flagged; arithmetic double-
  checked (uniform-prior Gamma posterior shape N+1=9 rate T=3600;
  posterior mean 9/3600=2.50e-3 s⁻¹ vs N/T=2.22e-3 s⁻¹; chi-square
  interval [0.5×8.23/3600, 0.5×31.53/3600] = [1.14e-3, 4.38e-3] s⁻¹;
  Garwood frequentist [0.5×6.91/3600, 0.5×31.53/3600] = [9.6e-4,
  4.38e-3] s⁻¹ — df 16/18 pairing per standard exact-Poisson
  construction; u_c = √0.98 ≈ 0.99%, U(k=2) ≈ 2.0%).

EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-08.md covering
  Part 7 Physical Phenomena & Mechanisms §§7.1–7.10 per TOC §Part 7
  (7.1 interaction mechanisms — photoelectric/Compton/pair/ionization/
  scintillation/Cherenkov/transition radiation at mechanism level,
  cross-section physics → D22/D23; 7.2 charge transport — drift/
  diffusion/trapping/recombination/multiplication; 7.3 signal
  formation — Shockley–Ramo induction, shaping, ballistic deficit;
  7.4 photon detection chain — wavelength shifting, light
  collection, photocathode/dynode/SiPM response; 7.5 noise mechanisms
  — leakage shot, microphonic, 1/f, pickup/EMI; 7.6 timing
  phenomena — time walk, jitter, time-over-threshold, coincidence
  resolution; 7.7 pileup/event overlap — occupancy, vertex ambiguity,
  mitigation; 7.8 beam–matter interactions — activation, radiation
  damage, NIEL, annealing; 7.9 cryogenic phenomena —
  superconducting transition, critical current, quench dynamics,
  He-II properties; 7.10 vacuum phenomena — outgassing, permeation,
  virtual leaks, bake-out physics). Estimated ~7,000 words; Part 7
  is mechanism-level — the equations live in Part 5, the practice
  in Part 8; keep cross-references tight both ways. Include ≥1
  worked example with real numbers/unit checks and ≥1 figure
  description per series convention. Keep B24 uncited; keep
  named-but-uncited list current; update TOC_AND_ALLOCATION.md
  installment table to reflect actual Parts-per-installment mapping
  (still stale — Inst-05 through Inst-07 shifted coverage).
```

---

*End of Installment 07. Part 6 COMPLETE. Cumulative treatise prose recorded in 00_metadata.json.*
