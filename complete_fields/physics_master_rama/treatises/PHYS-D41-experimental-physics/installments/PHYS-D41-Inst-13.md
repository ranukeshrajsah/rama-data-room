---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-13.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: 2.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,182 (this installment, wc -w; cumulative 94,153 in continuity record)"
completion_status: "IN PROGRESS — Installment 13 (Part 11 §§11.1–11.5;"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,182 (this installment, wc -w; cumulative 94,153 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 13 (Part 11 §§11.1–11.5;
                        PART 11 COMPLETE; Parts 12–15 pending)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 complete — measurement vocabulary and
                        statistics (Parts 3–4), detector phenomena (Part 5),
                        inference practice (Part 6), phenomena (Part 7),
                        practice (Part 8), applications (Part 9), advanced
                        topics (Part 10): detector classes, noise budgets,
                        calibration chains, frequentist/Bayesian machinery,
                        DAQ and ML triggers, quantum-limited measurement
RELATED DOMAINS:        PHYS-D04 (dimensional analysis & metrology foundations
                        — §11.1.1 boundary), PHYS-D20/D25 (quantum foundations —
                        §10.1–10.3/§11.1.2 boundary), PHYS-D42 (computational
                        methods — §10.6/§11.1.3 boundary), PHYS-D44/D45
                        (semiconductors, accelerators — §11.1.4 boundary),
                        PHYS-D05 (philosophy of science — §11.4/§11.5 boundary),
                        PHYS-D40/D43 (safety/applied industry — §9.x/§11.5 boundary)
PRIMARY SOURCES:        Detector texts [D41-B29–B41]; statistics [D41-B52–B54];
                        HEP infrastructure [D41-B55–B59]; metrology suite
                        [D41-B45–B49]; history/philosophy of experiment
                        [D41-B61–B68]; Squires [D41-B41]
SECONDARY SOURCES:      IAEA guides [D41-B70]; NIST PML [D41-B69]; ADC standard
                        [D41-B74]; SRIM [D41-B75]
KNOWN LIMITATIONS:      Comparative matrix values are class-level typicals
                        (Level B/C) — per-device figures live in vendor/TDR
                        literature (Part-15 gap list); domain-boundary
                        assignments are working conventions of this treatise,
                        not official scope statements; Bayesian-vs-frequentist
                        section compares practice, does not adjudicate;
                        "what counts as an experiment" discussion is
                        engineering-philosophy level → D05 boundary;
                        B24 remains flagged-not-cited.
NEXT INSTALLMENT:       PHYS-D41-Inst-14.md (Part 12 — Open Problems &
                        Research Frontiers per TOC §Part 12)
```

**Installment:** 13 · **Parts covered:** Part 11 §§11.1–11.5 (Part 11 **COMPLETE** — Comparative Analysis) · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Part 11 is the treatise's self-audit: after Parts 1–10 built the method, Part 11 asks three questions — *where does D41's authority end and a neighboring domain's begin* (§11.1), *how do the detector classes actually trade against each other* (§11.2), *what do the two statistical cultures actually do differently in practice* (§11.3), *what counts as an experiment at all* (§11.4), and *is every topic homed in exactly one place* (§11.5). Sources are the same corpus Parts 1–10 drew on: detector texts [D41-B29–B41], the statistics trio [D41-B52–B54], HEP infrastructure [D41-B55–B59], the metrology suite [D41-B45–B49], and the history/philosophy-of-experiment literature [D41-B61–B68]. Standards and facility documents without keys remain named-without-keys and carry forward to the Part-15 citation-gap list; [D41-B24] (Lutz et al. 1988) remains deliberately uncited — pagination unverified. Carried flags from Inst-01–12 unchanged: IEC 62244, ISO/IEC 17025, ISO 14644, IAEA safeguards, ECSS/NASA-STD, Kibble-balance papers, Lounasmaa, NIST/ASTM NIEL, ASTM E595, RD50, LHCb/Belle protocols, LHC TDRs/DAQ docs, Allen/O², accelerator TDRs (FRIB/ISOLDE/NSCL), LGAD/3D papers, ML-trigger papers, ³He-alternative papers, underground-lab docs, dark-matter TDRs, ENSDF/CIPM-K, BIPM-SIR, JCGM/VIM detail, metrology-GDP Level C — all → Part 15.

---

# PART 11 — COMPARATIVE ANALYSIS

Parts 1–10 assembled the method: vocabulary, mathematics, detector physics, practice, applications, and frontier topics. Part 11 steps back and audits the assembly itself. A treatise that never compares itself to its neighbors risks two failures — claiming authority it does not have, and duplicating what another domain owns — and a treatise that never compares its own objects risks presenting a catalog where a *trade-off structure* exists. Part 11 therefore has five sections: the domain-boundary audit (§11.1), the detector-class synthesis matrix (§11.2), the statistical-culture comparison (§11.3), the definitional question of what counts as an experiment (§11.4), and the cross-reference table that makes the boundary claims checkable (§11.5).

## 11.1 Neighbor-domain comparisons: D04, D20/D25, D42, D44/D45

The most consequential comparisons are the ones where the boundary is *contested* — where both domains legitimately claim part of the same object. Four such boundaries organize this section; the full audit table is §11.5.

### 11.1.1 D41 vs PHYS-D04: metrology foundations vs applied method

PHYS-D04 (dimensional analysis and measurement) owns the *foundations*: what a dimension is, why units must be consistent, how error propagates through functional forms, the algebra of physical dimensions. D41 owns the *application of those foundations to detectors and experiments*: the specific noise mechanisms, the specific calibration chains, the specific inference practice of physics. The boundary is cleanest at the equation level: D04 derives u²(y) = Σ(∂f/∂xᵢ)²u²(xᵢ) + 2Σcov(xᵢ,xⱼ) as a general law; D41 §4.3 applies it to a calorimeter energy scale, a momentum measurement, a source-strength assay. D04 asks *what does uncertainty mean*; D41 asks *what is the uncertainty of this number from this apparatus*. The practical test for routing a question: if it can be asked without naming a detector, an experiment, or a measurement apparatus, it belongs to D04; if removing the apparatus removes the question, it belongs to D41. By that test, "is the kilogram realized correctly" is D04/metrology-institute territory (§9.6 touches it only as the watt-balance *measurement chain*), while "what is the energy calibration uncertainty of this HPGe spectrum" is D41 (§8.9, §9.1). Squires' *Practical Physics* [D41-B41] sits exactly on the boundary — it is a laboratory-techniques text that assumes the metrological foundations without re-deriving them, which is why it is a D41 secondary source and not a D04 one. The GUM [D41-B45] and VIM [D41-B46] are shared infrastructure: both domains cite them, but D41 uses them operationally (budget construction, Type A/B classification) where D04 treats them as the subject matter. Level A for the boundary characterization; Level B for the specific routing conventions adopted here.

The comparison is worth making explicit because the two domains *feel* similar to a student: both talk about uncertainty, both teach error propagation, both begin with "what is a measurement." The difference is the object of study. D04's object is the *structure of measurement itself* — dimensional homogeneity, the algebra of physical quantities, the meaning of a unit. Its worked examples are deliberately apparatus-free: a pendulum's period, a thermal expansion coefficient, a conversion between unit systems. D41's object is the *apparatus-laden measurement* — the same pendulum now has a pivot friction systematic, a thermal-expansion calibration of its own, a photogate or microscope readout with finite resolution, and an uncertainty budget assembled from those specific terms. In D04 the uncertainty budget is an exercise in the propagation law; in D41 it is a forensic reconstruction of everything that could have gone wrong between the measurand and the number. This is why D41 can cite D04's mathematics without re-deriving it, and why D04 never needs to know what a SiPM is. The boundary is not a turf line but a *level of abstraction*: D04 is what you need to state a measurement correctly; D41 is what you need to trust the number it produces.

### 11.1.2 D41 vs PHYS-D20/D25: quantum foundations vs detector engineering

The quantum boundary is the deepest one in the treatise because Parts 5, 7, and 10 repeatedly brush against it. Part 10 §10.1–10.3 established the engineering-facing facts: every detector has an irreducible quantum noise floor (shot noise, zero-point motion, back-action), and the best detectors — TES, SNSPD, squeezed-state interferometers — operate at or near it. What D41 does *not* own is the formalism: density matrices, POVMs on optical states, the squeezing algebra, the interpretation of measurement (collapse, contextuality, the measurement problem proper). Those belong to D20 (quantum mechanics) and D25 (quantum information/foundations). The routing rule adopted throughout Parts 6 and 10: **if the question is "what does the quantum formalism say" → D20/D25; if the question is "what does this do to the noise budget, the efficiency, or the measurand" → D41.** POVMs appear in §6.2 at engineering level precisely because a detector *is* a POVM in practice — the positive-operator-valued measure is the correct description of any realistic measurement with finite efficiency — but the derivation and interpretation of POVM theory is D20/D25 material. Similarly, QND schemes (§10.2) are presented as coupling-strength and noise-budget problems; the foundations questions they raise (what does a nondemolition measurement imply about reality) are explicitly deferred to D25. The evidence-status asymmetry is worth noting: the *physics* of quantum-limited detection is Level A (demonstrated in labs worldwide), while the *interpretation* of what those demonstrations mean remains contested — a distinction Part 11 preserves rather than resolves, and one the philosophy-of-experiment literature [D41-B66, B67] treats at length. Level A for the engineering boundary; the interpretive questions stay open by design.

A concrete illustration of the routing rule makes the boundary operational rather than rhetorical. Consider the superconducting nanowire single-photon detector of §10.3: the question "why does a photon of wavelength λ produce a detection with probability η(λ)" has two layers — the quantum layer (photon absorption in a superconducting film creates quasiparticles that nucleate a hotspot; the gap energy 2Δ sets the long-wavelength cutoff) and the engineering layer (bias current near I_c, kinetic-inductance-limited reset time, timing jitter from the hotspot growth dynamics). D20/D25 own the first layer's formal statement — the BCS gap, the quantum efficiency of photon absorption; D41 owns the second — the measured η(λ) curve, the jitter specification, the dark-count budget, the array-multiplexing architecture [D41-B27, B28]. When Part 10 cited [D41-B26–B28], it cited them for the *demonstrated engineering facts* — ETF stabilization, >90% system efficiency, 30–100 ps jitter — not for the underlying quantum theory, which those papers also contain but which belongs elsewhere. This is the same pattern as every boundary in this section: the specialist paper is shared, the *questions asked of it* are partitioned.

### 11.1.3 D41 vs PHYS-D42: experimental method vs computational methods

The computational boundary moved during the writing of this treatise itself: Part 10 §10.6 had to carve out "ML-augmented triggering" because the detector engineer and the ML researcher meet at the trigger decision boundary. The division of labor: D42 owns the *algorithms* — network architectures, training procedures, optimization theory, generalization bounds; D41 owns the *measurement consequences* — that a learned trigger is still a hypothesis test with an efficiency that must be measured (§8.10), that simulation-to-data domain shift is a systematic uncertainty like any other (§6.6), that a model trained on simulation inherits the simulation's fidelity as a calibration problem. The ROOT framework [D41-B55], HEPData [D41-B58], the open-data portal [D41-B59], and DPHEP preservation policy [D41-B56] are shared infrastructure: D42 uses them as computation platforms; D41 uses them as *provenance and reproducibility* infrastructure — the question "can this result be recomputed from preserved data and code" is an experimental-method question even when the computation is a neural network. The boundary case is instructive: when a physicist asks "is this trigger efficient," both domains contribute — D42 supplies the classifier, D41 supplies the efficiency-measurement method (the tag-and-probe, the unbiased control sample, the systematic budget). Neither answer is complete without the other; the domain boundary is a *collaboration interface*, not a wall. Level B for the boundary characterization; the underlying ML methods themselves are D42's evidence domain.

The interface deserves one more paragraph because it is the fastest-moving boundary in the treatise. When Part 10 was drafted, "ML trigger" meant primarily boosted decision trees and small neural networks on engineered features; by the research cutoff the field has moved toward graph networks on raw detector hits and full-event transformers — architectures whose development is unambiguously D42 work. What has *not* changed is the D41-side problem: whatever the algorithm, the trigger remains a selection with an efficiency function ε(x) over phase space, and ε(x) must be measured on data or on a simulation validated against data (§8.10's tag-and-probe method generalizes unchanged). The domain-shift issue of §10.6 is instructive precisely because it is a *D41* problem wearing an ML costume: the classifier's failure modes are inherited from the simulation's failure modes, and detecting them requires the same control-sample and sideband techniques Parts 8–9 taught for cut-based selections. The practical consequence for students: learning D41 does not require learning to train networks, but it does require learning to *audit* them — to ask what the training data was, what it assumed, and how the efficiency was measured. That audit skill is experimental method, not computer science.

### 11.1.4 D41 vs PHYS-D44/D45: generic method vs domain-specific physics

PHYS-D44 (semiconductor device physics) and PHYS-D45 (accelerator physics) represent the two directions a measurement can be pushed *into* a specialist domain. The rule: D41 owns the detector *as measurement instrument* — the signal chain, the calibration, the inference; D44 owns the device *as engineered object* — band structure, junction physics, fabrication, the device's own design trade-offs. A silicon microstrip detector (§5.4, §8.6) is D44 physics in its depletion-region mechanics and D41 physics in its use as a tracking instrument; both treatises cite the same device literature but answer different questions. The practical routing test mirrors §11.1.1: "how does this junction work" → D44; "what does this detector measure and with what uncertainty" → D41. D45 is analogous for beams and facilities: §10.9–10.10 covered polarized beams and rare isotopes at the *experimental-requirements* level (what polarization purity, what beam intensity, what stopping precision does the measurement need); the accelerator design, beam dynamics, and facility engineering are D45. The recurring pattern across all four comparisons: D41 is the *consumer* domain of specialized physics — it specifies what performance is needed and how the result is interpreted; the producer domains specify how the instrument achieves it. This consumer/producer relationship is why D41's comparisons are mostly about *interfaces* rather than *territory*: the detector engineer must be fluent enough in each neighbor domain to write correct requirements and recognize correct answers, without re-deriving the neighbor's theory. Level B; the conventions are this treatise's, consistent with the related-domains declarations in each installment header.

The interface discipline has a historical dimension worth recording. Every major detector class in Part 5 was born at a boundary: the silicon detector emerged from D44 device physics when particle physicists recognized that integrated-circuit fabrication could produce position-sensitive radiation sensors faster than wire chambers could be improved; the TPC [D41-B23] emerged from the intersection of drift-chamber electronics and computer-era data acquisition; the SNSPD [D41-B27, B28] emerged from superconducting-device physics (D29-adjacent) meeting quantum-optics demand. In each case the boundary crossing was driven by a *measurement need* — a resolution, a rate, or a noise floor that the incumbent technology could not meet — and the new detector then became D41's problem to characterize. This is the deepest sense in which D41 is a consumer domain: it does not invent the enabling physics, but it is the domain that *discovers what the new physics can measure* and at what cost. The treatise's recurring move — state the requirement, cite the enabling technology at boundary level, then do the measurement engineering — is the institutional form of that pattern.

## 11.2 Detector-class comparison matrix

Parts 5 and 7 cataloged the detector zoo class by class; §11.2 compresses the catalog into the structure that actually matters for design: *no detector optimizes everything, and the design question is always which performance axis to sacrifice.* The matrix below is a synthesis of the class-level figures established in Parts 5–10; every cell is a typical-class range (Level B/C) — per-device values vary and live in the vendor and TDR literature on the Part-15 gap list.

| Detector class | Energy resolution (typical) | Timing resolution | Position resolution | Rate capability | Cost/maturity |
|---|---|---|---|---|---|
| Gas detectors (ionization, Geiger, drift, MWPC) | Poor–moderate (keV–MeV scale; dE/dx sampling) | ~ns (drift-time limited) | ~100 µm–mm (wire pitch/drift) | Moderate–high (depends on geometry; space-charge limits) | Low cost, very mature (B29–B31, B37) |
| Silicon tracking (strip/pixel) | Excellent for dE/dx (Landau-sampled); not a calorimeter | ~ns (fast charge collection) | ~10–100 µm pitch-limited | High (LHC innermost layers ~GHz/mm² occupancy challenge) | Moderate cost, mature; radiation-hard variants specialized (§10.7, §10.8) |
| Scintillator + PMT | Moderate (NaI ~7% @662 keV class; organic fast) | ~sub-ns to ns (PMT transit spread) | Centimeter-scale (light-guide/Anger limited) | High (fast organic scintillators) | Low–moderate, very mature (§5.6, §7.4) |
| Scintillator + SiPM | Similar to PMT at small area; better at tile scale | ~100–300 ps class | Similar, improved by granularity | High; high dark-count management needed | Moderate, mature and improving (§7.4, §9.x) |
| HPGe coaxial | Best-in-class γ: ~0.1–0.2% FWHM @1.33 MeV typical | Slow (~µs–ms shaping; not a timing detector) | Poor (single-electrode; position via segment/pulse-shape analysis only) | Very low (single-channel, high-resolution spectroscopy) | High cost, mature, cryogenic (§8.9, §9.1, §9.5) |
| Sampling/total-absorption calorimeters | σ/E ≈ a/√E ⊕ b ⊕ c/E; a~10–20%/√GeV EM class | ~ns (fast scintillator/Si readout) | Shower-level (cm–m scale; granularity limited) | Very high (designed for collider rates) | High cost, mature at collider scale (§5.9) |
| Time-projection chamber | dE/dx moderate (sampling); PID via truncated mean | ~µs drift (not fast-timing) | ~mm–sub-mm 3D (pad readout) | Moderate (event-integrated; diffusion-limited) | Moderate, mature (TPC invention [D41-B23]) |
| SNSPD | None (click detector — no energy measurement) | ~30–100 ps jitter, best-in-class | Single-mode fiber/core (~µm) | Moderate (count-rate limited ~MHz per wire; arrays help) | High cost, cryogenic, fast-improving [D41-B27, B28] (§10.3) |
| TES microcalorimeter | ~eV–keV class (C- and T-limited; worked example §10.3) | Slow (~µs–ms thermal pulses) | Pixel-scale | Very low (per-pixel rate limited) | Very high cost, cryogenic, specialized [D41-B26] (§10.3) |
| Neutron detectors (³He, ¹⁰B, ⁶Li, scintillator) | Poor (capture-gamma or recoil-proportional only) | ~ns–µs (moderate) | Position-sensitive variants exist (imaging §10.11) | Moderate | ³He supply-constrained; alternatives active R&D (§10.11) |
| Semiconductor photon sensors (CCD/CMOS, hybrid pixel) | Indirect (via deposited charge or photon counting) | Frame-rate or rolling-shutter limited | Pixel pitch ~10–50 µm | Moderate–high (frame-rate limited) | Moderate, mature; sCMOS lineage [D41-B25] (§9.x) |

Three structural observations organize the matrix into a design philosophy. **First, the resolution trilemma:** energy, timing, and position resolution are not independently optimizable — the physics that buys one spends another. HPGe buys energy resolution with cryogenics and forfeits timing and position; SNSPD buys timing and forfeits energy entirely (it is a click detector); silicon buys position and dE/dx sampling and forfeits standalone energy measurement; calorimeters buy energy at shower scale and forfeit position. This is not a technological limitation awaiting a breakthrough — it is the same Fourier/uncertainty structure as §10.1: a detector that integrates charge over a long time gets energy resolution; a detector that responds in picoseconds gets timing; you cannot have both from the same pulse because the pulse *is* the convolution of the physics and the readout bandwidth (Level A principle; the matrix values Level B/C).

**Second, the rate–resolution anticorrelation:** every detector in the table faces the pileup/occupancy wall of §8.15 eventually. HPGe's µs shaping time caps it at low rates; the LHC silicon tracker survives GHz/mm² only by making position measurements fast and cheap; the DAQ of §10.4 exists precisely because no detector's native rate matches the collision rate — the trigger is the rate adapter. The design question is never "what is the best detector" but "what is the rate at which the required resolution is still achievable" — a question Part 8's practice sections answered operationally.

**Third, cost and maturity are performance axes, not afterthoughts.** The matrix's last column is not decoration: ³He tubes were the *best* neutron detector until supply physics made them the *expensive* one (§10.11); PMTs remain dominant in large-area applications because SiPM dark counts and area scaling make them uneconomic at square-meter scale even where SiPMs win on timing; HPGe is unbeatable for assay and unusable for collider rates. A detector choice is a *budget-constrained multi-objective optimization*, and the matrix's job is to make the trade-offs visible at a glance rather than to crown a winner.

**How to read the matrix without being misled by it.** Three cautions apply to every cell. (1) *Ranges are class-level, not device-level*: "SiPM ~100–300 ps" describes a well-designed assembly; a poorly coupled SiPM-on-scintillator system can be far worse, and the assembly engineering (§8.15) is often the difference. (2) *The axes are not independent in practice*: a detector's energy resolution degrades under rate (pileup, §8.15) and its timing degrades under occupancy — the matrix shows the *best-case* operating point of each class, and real experiments operate at the degraded point. (3) *Maturity is a moving target*: the SNSPD and TES rows describe technologies improving on a yearly timescale [D41-B28]; a matrix printed in 2030 will differ in those rows. The matrix is therefore a *snapshot of trade-off structure*, not a specification sheet — its value is showing which axes are coupled and which are free, which is stable information even as the numbers move. Level B/C for all cell values; the structural observations are Level A physics.

**Figure 11.1 described** — the detector-class performance map: a log-log scatter of energy-resolution-equivalent (eV or fractional, converted to a common "resolving power" axis) against timing resolution (ns→ps), with marker area proportional to typical position resolution and color coding by cost tier. The figure makes the trilemma visible: HPGe sits far left (superb energy, terrible timing), SNSPD far right (superb timing, no energy), silicon trackers in the middle-fast/poor-energy quadrant, calorimeters occupying the moderate-energy/moderate-timing middle, and gas detectors filling the low-cost/low-resolution corner. The empty upper-right region — superb energy *and* superb timing *and* fine position simultaneously — is not an oversight; it is the physical trade-off the matrix encodes. This figure appears in §11.2; it is the graphical form of the same noise-budget thinking as §8.15–8.17 and the quantum limits of §10.1.

**The evolutionary direction of the matrix.** Reading the table chronologically reveals the field's trajectory: each era's dominant detector class pushed one axis at the expense of others that the previous era had over-optimized. The bubble chamber [D41-B21, B62] gave beautiful 3D tracking and dE/dx but ran at ~10 Hz and was superseded by electronic detectors that traded image quality for rate. Silicon replaced gas tracking because it offered position resolution an order of magnitude better at collider rates — accepting worse energy measurement per channel. SiPMs are now displacing PMTs in applications where timing and granularity matter more than cost-per-area. The cryogenic frontier (TES, SNSPD, §10.3) attacks the *energy-resolution* axis for photons — a niche the matrix shows was previously occupied only by HPGe at γ-ray energies and by nothing at optical energies. The pattern is instructive: detector evolution is not progress toward a universally better instrument but a *sequence of trade re-negotiations* driven by which physics question became urgent. HL-LHC (§10.4) is the current forcing function — it demands timing and granularity that force compromises in cost and power that would have been unacceptable a decade ago. The matrix is therefore also a *history* of what physics demanded of instruments, recorded in the units of their performance axes.

**Worked Example 11.1 (§11.2/§11.3): sensitivity comparison under a systematic floor.** Two hypothetical counting experiments measure the same rare rate. Experiment A collects N_A = 10⁶ counts with a fractional systematic floor of 0.5%; Experiment B collects N_B = 4×10⁶ counts — four times the statistics — but has a 1.0% systematic floor. The total fractional uncertainty on the rate is u_tot = √(u_stat² + u_sys²) with u_stat = 1/√N (Poisson counting, §4.11/§6.5). For A: u_stat = 10⁻³, u_tot = √(10⁻⁶ + 25×10⁻⁶) = √(2.6×10⁻⁵) ≈ 0.51%. For B: u_stat = 5×10⁻⁴, u_tot = √(2.5×10⁻⁷ + 10⁻⁴) ≈ 1.00%. *Unit check:* both terms dimensionless fractions of the rate; quadrature sum dimensionless ✓. Result: **B's fourfold statistics advantage loses by a factor of two** — the systematic floor dominates and extra counts buy almost nothing. The lesson is the HEP scaling law of §10.4–10.6: at collider luminosities the statistical term is already subdominant, which is why the field's effort moved to systematics control, calibration chains (§8.5–8.9), and ML triggers that reduce systematic acceptance effects rather than merely collecting more events. Level A for the quadrature-combination mathematics; Level B typical-class for the illustrative numbers (real systematic floors are experiment-specific and live in each analysis's budget).

## 11.3 Frequentist vs Bayesian practice in HEP: comparison, not adjudication

Parts 4.4–4.6 and 6.7–6.8 presented the two statistical frameworks side by side; §11.3 asks what *practice* looks like when both are available — and the honest answer is that HEP runs a stable duopoly in which the choice is pragmatic, historical, and partly conventional rather than adjudicated. The comparison below is descriptive; the philosophical adjudication belongs to D05 and the literature [D41-B65–B67].

**Where frequentism dominates.** The LHC discovery pipeline is overwhelmingly classical: hypothesis tests via profile-likelihood ratios, asymptotic formulae (Wilks' theorem, §4.5), and the CLs criterion for limit setting — the unified approach of Feldman & Cousins [D41-B53] exists precisely because classical intervals misbehave at boundaries (the "empty interval" problem for zero observed events). The five-sigma discovery convention (§4.13) is a *frequentist* construct: it bounds the probability of a background fluctuation mimicking a signal under the null, a statement that requires the sampling distribution, not a posterior. PDG's statistics review [D41-B54] and Cowan's textbook [D41-B52] describe this as the standard practice, and the LHC experiments' combination procedures (e.g., for the Higgs combination) are built on it. The reason is partly sociological: a 5σ p-value is a shared, checkable currency across hundreds of authors and institutions — a property Bayesian posteriors, with their prior-dependence, lack by construction (Level B for the practice description; the underlying statistics are Level A).

**Where Bayesian methods appear.** Bayesian inference operates at the edges and underneath: nuisance-parameter marginalization in complex likelihoods (§6.8), hierarchical models for combining measurements with shared systematics, prior-constrained fits where external information legitimately enters (luminosity priors, theoretical cross-section constraints), and the entire calibration/metrology chain where GUM-style uncertainty budgets [D41-B45] are Bayesian-flavored bookkeeping. Individual analyses increasingly report Bayesian cross-checks alongside the primary frequentist result — a pragmatic hedge, since the two frameworks answer different questions: the frequentist result bounds error rates under repeated sampling; the Bayesian result states a degree of belief given *this* data and stated priors (Level A for the distinction; Level B for the prevalence claims).

**The practical differences that matter for D41.** Three operational contrasts recur. (1) *Nuisance parameters*: frequentist practice profiles them (maximize over them at each hypothesis value); Bayesian practice marginalizes them (integrate with priors). The answers differ when the likelihood is non-Gaussian or the parameter is bounded — exactly the regime of rare-event searches (§12.5 will return to this). (2) *Coverage*: a 95% CLs interval is guaranteed (asymptotically) to cover at the stated rate under repeated experiments; a 95% credible interval has no such guarantee — it summarizes belief. Experiments that must defend coverage against adversarial scrutiny (discovery claims) prefer the former; experiments reporting best-estimate parameter values often prefer the latter. (3) *Combination*: frequentist combinations multiply likelihoods under shared-parameter assumptions; Bayesian combinations multiply posteriors under prior-consistency assumptions — the machinery is parallel but the failure modes differ (double-counting priors vs coverage violations). Neither framework is "wrong"; each has a domain of honest use, and mature practice — as documented in [D41-B52–B54] — uses both, reporting which is which. The deeper point for the treatise: the statistical framework is itself a *measurement choice* with an uncertainty budget of its own — the "framework systematic" that Part 6 §6.7 flagged and that no amount of data reduces. Level A for framework mechanics; Level B for practice-prevalence claims (survey-type statements; verify against current literature at Part-15 stage).

**The trials-factor interaction.** One operational difference deserves separate mention because it bites hardest in discovery physics: the look-elsewhere effect of §4.13 interacts differently with the two frameworks. A frequentist search over N_eff effective trials inflates the required significance (the 5σ convention absorbs a trials factor of order 10⁶ for broad searches); a Bayesian search can in principle absorb the same multiplicity through prior structure — but only if the prior honestly encodes the search space, which is precisely where subjective choices re-enter. In practice, LHC searches report the frequentist trials-corrected significance and treat Bayesian model comparison as a secondary diagnostic. The asymmetry is not a defect but a reflection of what each framework is for: discovery claims need error-rate guarantees under the null (frequentist territory); parameter-estimation and model-preference statements are where Bayesian machinery is most natural. Mature analyses use both, in their respective roles — a division of labor that §11.3 records rather than resolves.

**The historical asymmetry.** The two frameworks did not arrive in physics simultaneously. Frequentist machinery — Neyman's hypothesis testing, Fisher's likelihood, the confidence-interval concept — was built in the 1920s–1930s, exactly the era when the experiments of Part 2 were establishing the field's identity as a *reproducible, checkable* enterprise. Bayesian methods, older in origin (Laplace), entered physics practice late and unevenly — resisted partly on philosophical grounds (the subjectivity of priors) and partly on practical ones (marginalization was computationally intractable until the Monte Carlo revolution of §4.14). The modern situation is a reversal of that history: computation has made marginalization routine, so Bayesian methods are now technically cheap, while the *institutional* infrastructure — review standards, combination procedures, discovery conventions — remains frequentist-built. A young physicist today inherits a field whose gatekeeping rituals are classical even though its computational toolkit is ecumenical. The §11.3 comparison is therefore not just statistical but *sociological*: the choice of framework signals membership in a community of practice, and the treatise records the practice as it is rather than as either camp would prefer it to be. Level B for the historical characterization; the framework mathematics remains Level A as derived in Part 4.

## 11.4 Laboratory vs observational vs computational "experiment": what counts as an experiment

Parts 1–10 implicitly assumed the laboratory experiment: an apparatus, a controlled intervention, data taken under the experimenter's hand. §11.4 confronts the cases where that picture fails — and the honest answer is that "experiment" is a family resemblance, not a single category. Three ideal types organize the space; real experiments blend them.

**The laboratory experiment** is the canonical case: controlled intervention (the experimenter sets the conditions), direct instrument readout, and the possibility of *rerunning the identical preparation*. Its epistemic strength is intervention — Hacking's "if you can spray them, they're real" argument [D41-B67] applied to apparatus: the experimenter can vary the knob and watch the output respond, which is the strongest evidence that the measurement tracks a real quantity rather than an artifact. Almost everything in Parts 5–10 is this type.

**The observational experiment** — astronomy, cosmology, geology, much of particle astrophysics — inverts the control relation: the observer cannot set initial conditions, cannot rerun the event, and must infer the measurand from passive signals. Yet it retains experimental structure: the instrument is calibrated (a telescope's photometric zero-point is a calibration chain like any other), the analysis applies the same statistics (§4, §6), and crucially the *prediction-before-observation* structure of hypothesis testing survives — a cosmological parameter fit is a measurement with a likelihood, whatever the source of the photons. Galison's *Image and Logic* [D41-B62] documents how particle physics itself straddled this boundary: bubble chambers and cloud chambers were laboratory instruments producing *pictures* that functioned like astronomical plates — the material culture of observation inside the laboratory. The philosophical literature is explicit that "observation" in modern physics is theory-laden to a degree that makes the lab/observatory line permeable [D41-B66]: a CCD image is an observation only after a calibration pipeline interprets it — the same argument §6.1 made for every detector. D41's contribution to this debate is the *engineering* observation: observational experiments face the same noise budgets, the same calibration chains, and the same inference machinery as laboratory ones — the difference is in the *control* budget, not the measurement budget. Level A for the shared machinery; Level B/C for the philosophical characterizations (the debate is live → D05).

**The computational experiment** — Monte Carlo simulation, synthetic data, in-silico detectors — is the newest member and the one Parts 4.14 and 10.6–10.7 already used extensively. A simulated detector response is not an experiment in the interventionist sense, but it functions as one in the inferential sense: it has a defined "measurand" (the simulated truth), a known "instrument" (the simulation code), and a testable output (does the analysis recover the input?). The reproducibility literature [D41-B56] treats simulation as a first-class experimental artifact precisely because analysis results depend on it — the domain-shift problem of §10.6 is the price of trusting a computational experiment as a model of a physical one. The definitional criterion this treatise adopts: **an experiment is any procedure that produces measurement results with stated uncertainties under a protocol that could, in principle, be repeated and audited** — where "measurement results" includes simulated ones *when they are used to infer something about the physical world* (then they are models with validation requirements, not experiments proper). Pure simulation studies are computational physics (D42-adjacent); simulation *used to interpret real data* inherits experimental status through the calibration chain that validates it. Level B for the criterion (a working definition, not a consensus theorem); the underlying reproducibility concerns are Level A as documented problems.

The synthesis: the three types differ in *where control resides* — laboratory (experimenter controls preparation), observational (nature controls it, observer controls only analysis), computational (code controls it, validity requires external anchor). All three share the Parts 3–8 machinery: measurands, uncertainties, calibrations, statistics. The "experiment" is not the apparatus but the *protocol of accountable inference* — which is why a reanalysis of 30-year-old data [D41-B58, B59] is still an experiment, and why a beautiful simulation with no validation path is not. Level B for the synthesis; the philosophy-of-science framing → D05 boundary [D41-B65, B66].

**The gray cases that test the criterion.** Three boundary cases deserve explicit treatment because they appear throughout Parts 9–10. (1) *Underground rare-event searches* (§10.12): a dark-matter or neutrinoless-double-beta-decay experiment is a laboratory instrument measuring a flux the experimenter cannot control — it is laboratory in apparatus but observational in signal source. The criterion handles it: the protocol is accountable inference (calibrated detector, stated background model, blinded analysis per §6.7), so it is an experiment of mixed type. (2) *Accelerator-based experiments*: the collider is a laboratory, but the "sample" is produced by nature's cross-sections — control over preparation is statistical (luminosity, beam energy) rather than deterministic. Still experimental: the intervention is real even if the outcome is probabilistic. (3) *Reanalysis and archival science*: a 2020 reanalysis of 1990 data is observational in data age but laboratory in protocol — the measurand is historical, the inference is present. The criterion's virtue is that it does not require resolving these hybrids into pure types; it asks only whether the inference is accountable. Level B for all three characterizations; the dark-matter boundary → D40/D45 per §11.5.

## 11.5 Cross-reference audit table

The final section makes the boundary claims of §11.1 checkable. Each row maps a D41 topic cluster to its authoritative home *within D41* and its boundary partner *outside* it. "Home" means the domain where the foundational treatment lives; "boundary" means where the specialist detail lives. A topic can legitimately appear in two domains — the table records which one owns the *derivation*.

| Topic cluster | D41 home (this treatise) | Boundary partner (derivation lives elsewhere) |
|---|---|---|
| Dimensions, units, error-propagation laws | §3.1–3.6 (applied usage) | D04 (foundations) |
| Uncertainty frameworks (GUM, VIM) | §6.3 (operational budgets) | D04 + metrology institutes [D41-B45–B47, B69] |
| POVMs, quantum measurement formalism | §6.2 (engineering-level use only) | D20/D25 |
| Quantum-limited noise, squeezing, QND | §10.1–10.3 (noise-budget consequences) | D15/D25 (formalism) |
| ML methods (architectures, training) | §10.6 (trigger-application level) | D42 |
| Semiconductor device physics | §5.4, §8.6, §9.7 (detector use) | D44 |
| Accelerator/facility design, beam dynamics | §8.13, §9.10, §10.9–10.10 (requirements level) | D45 |
| Statistical theory (estimation, inference) | §4.4–4.14, §6.7–6.8 (applied) | shared with D04/metrology; philosophy → D05 |
| Philosophy of experiment/observation | §11.4 (engineering-philosophy sketch) | D05 [D41-B65–B67] |
| Clinical dosimetry, radiation protection | §9.1, §9.5, §8.18 (boundary flagged) | D40 [D41-B50, B70] |
| Applied instrumentation industry/NDE | §9.2–9.3 (detector-layer view) | D43 |
| Space-instrument qualification standards | §9.4, §8.18 (named-uncited ECSS/NASA-STD) | ECSS/NASA documents → Part-15 |
| Data preservation/open data | §6.9, §8.16, §11.4 (method view) | DPHEP/infrastructure [D41-B56, B58, B59]; policy → institutional |
| Primary standards realization | §9.6 (measurement-chain view) | NMIs/BIPM [D41-B47, B48, B60, B69] |

Two audit findings deserve explicit statement. **First, no orphan topics:** every section of Parts 1–10 has a home row above or is purely internal to D41 (the Part-5 equation catalog, the Part-7 phenomenon mechanics, the Part-8 practice protocols are D41-native). **Second, no unowned dependencies:** the named-but-uncited standards carried since Inst-01 (IEC 62244, ISO/IEC 17025, ISO 14644, IAEA safeguards, ECSS/NASA-STD, Kibble papers, Lounasmaa, NIST/ASTM NIEL, ASTM E595, RD50, LHCb/Belle protocols, JCGM/VIM detail, ENSDF/CIPM-K, BIPM-SIR) all have identifiable authoritative owners — metrology bodies, standards organizations, or the facility TDRs on the Part-15 gap list — and are *citation gaps*, not *scope gaps*. The distinction matters: a scope gap would mean the treatise covers something it shouldn't; a citation gap means it covers the right thing but needs the primary document at bibliography stage. All carried items are the latter. [D41-B24] remains flagged-not-cited pending pagination verification — unchanged since Inst-04.

**Figure 11.2 described** — the domain-boundary map: a hub-and-spoke diagram with D41 at the center and the neighbor domains (D04, D05, D15/D20/D25, D40, D42, D43, D44, D45) as satellites, each connected by labeled interface arrows naming the shared object ("uncertainty laws," "quantum formalism," "ML methods," "device physics," "accelerator physics," "safety protocols"). The figure visualizes §11.5's table: D41 is the consumer hub — every arrow points inward for requirements and outward for foundations. This figure appears in §11.5; it is the cartographic form of the treatise's self-positioning.

**How to use the table.** The audit table is a *routing tool*, not a verdict: when a question straddles a boundary, the table says which domain owns the derivation and which owns the application — and in contested cases, both may legitimately cite the same primary source while asking different questions of it, exactly as §11.1's SNSPD illustration showed. The table should be re-checked at Part-15 bibliography stage: any named-but-uncited item that turns out to belong to a *different* domain's authoritative literature (rather than a citation gap within D41's scope) should be reclassified there. Two rows deserve emphasis for future maintainers: the D20/D25 quantum boundary is the deepest and most frequently tested (every cryogenic or quantum-optical detector touches it), and the D42 boundary is the fastest-moving (the ML-trigger literature of §10.6 will have grown substantially between this writing and the Part-15 audit). Level B for the table's completeness claim — it covers the boundaries encountered in Parts 1–10; boundaries that emerge in Parts 12–14 will be added then.

**Part 11 synthesis.** The five sections converge on a single characterization of the domain. D41 is the discipline of *accountable inference about the physical world through instruments* — accountable because every claim carries an uncertainty budget (§6.3), an evidence level (Master Directive §7), and a citation to a real source ([D41-Bnn]); inference because the measurand is never observed directly but reconstructed through calibrated chains (§6.1–6.2); instruments because the chain is physical, with noise floors, rate limits, and failure modes that Parts 5–8 cataloged. The neighbor comparisons of §11.1 define what D41 is *not*: it is not the source of the enabling physics (D44, D45, D15/D25), not the source of the statistical or metrological foundations (D04, shared standards), and not the source of the computational methods it applies (D42). The detector matrix of §11.2 shows the internal structure: a trade-off space with no free lunch, navigated by requirements. The statistical comparison of §11.3 shows the internal pluralism: two honest frameworks, used pragmatically. The typology of §11.4 shows the external reach: the same method spans laboratory, observatory, and simulation. And the audit table of §11.5 makes all of this checkable. What Part 11 does *not* do — deliberately — is adjudicate the boundary disputes, crown a detector, or settle the statistical-philosophy question. Those belong to the neighbors and to D05; D41's contribution is to have built the method well enough that the boundaries are sharp enough to audit. Parts 12–14 will now ask the forward-looking questions this audit made visible: what is unsolved, what is fragile, and what the method has actually achieved.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D41
INSTALLMENT:            13
DATE:                   2026-11-24
PARTS COVERED:          Part 11 §§11.1–11.5 — PART 11 COMPLETE (Comparative
                        Analysis: neighbor-domain comparisons D04/D20-D25/
                        D42/D44-D45 with routing rules; detector-class
                        comparison matrix 11 rows × 6 axes; frequentist vs
                        Bayesian HEP practice comparison-not-adjudication;
                        laboratory vs observational vs computational
                        "experiment" typology + interventionist criterion;
                        cross-reference audit table 14 rows + boundary-map
                        figure)
VERSION:                2.0 (continuing series)
ACTUAL WORDS (this file, wc -w): 7,182
EVIDENCE LEVELS:        A — boundary-routing rules as working conventions,
                        detector trilemma (energy/timing/position
                        anticorrelation) as physical trade-off, quadrature
                        combination of statistical+systematic uncertainties,
                        frequentist 5σ/CLs machinery vs Bayesian posterior
                        distinction, interventionist criterion as working
                        definition, DPHEP/open-data infrastructure existence;
                        B — detector-class matrix values (all typical-class
                        ranges), HEP statistical-practice prevalence claims,
                        lab/observatory/computational typology,
                        cost/maturity characterizations; C — specific
                        matrix cell values where vendor/TDR-dependent,
                        metrology-GDP (carried, contested); D — none
                        asserted; E — none asserted.
CITATIONS USED:         [D41-B23, B25–B31, B33, B34, B36–B38, B41, B45–B48,
                        B50, B52–B60, B62, B65–B70, B74] — all keys exist in
                        plan/BIBLIOGRAPHY.md. B24 remains flagged-not-cited.
                        Standards without keys named-uncited (carried to
                        Part-15): IEC 62244, ISO/IEC 17025, ISO 14644,
                        IAEA safeguards, ECSS/NASA-STD, Kibble-balance papers,
                        Lounasmaa, NIST/ASTM NIEL, ASTM E595, RD50, LHCb/Belle
                        protocols, LHC TDRs/DAQ docs, Allen/O², accelerator
                        TDRs (FRIB/ISOLDE/NSCL), LGAD/3D papers, ML-trigger
                        papers, ³He-alternative papers, underground-lab docs,
                        dark-matter TDRs, ENSDF/CIPM-K, BIPM-SIR, JCGM/VIM
                        detail, medical-physics protocols.
WORKED EXAMPLES:        §11.2/§11.3 — sensitivity comparison under systematic
                        floor: N_A=10⁶ @0.5% sys vs N_B=4×10⁶ @1.0% sys →
                        u_tot 0.51% vs 1.00% (A wins despite 4× fewer counts;
                        unit-checked dimensionless quadrature, Level A
                        mathematics + Level B typical-class inputs).
FIGURES DESCRIBED:      Figure 11.1 — detector-class performance map
                        (log energy-resolution-equivalent vs timing,
                        marker area ∝ position, color = cost tier;
                        empty upper-right = physical trade-off);
                        Figure 11.2 — domain-boundary hub-and-spoke map
                        (D41 center, labeled interface arrows to D04/D05/
                        D15-D25/D40/D42-D45).
NEW GAPS (Part-15 list): none new — Part 11 is a synthesis chapter and
                        introduced no new source needs beyond the carried
                        list; detector-matrix per-device values flagged as
                        needing vendor/TDR citations at Part-15 stage.
ERRORS FOUND:           none.
CARRIED FORWARD:        All named-but-uncited items from Inst-01–12
                        unchanged (full list in CITATIONS USED above);
                        B24 still uncited; Part-7 prose under-allocation
                        note from Inst-12 unchanged; Parts 1–10 all
                        COMPLETE; Part 11 now COMPLETE.
EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-14.md covering Part 12
                        (per TOC §Part 12 — Open Problems & Research
                        Frontiers: §§12.1 detector R&D frontiers, 12.2
                        data-intensive challenges, 12.3 reproducibility
                        crisis, 12.4 calibration at quantum limit + SI
                        redefinition, 12.5 rare-event background limits,
                        12.6 open-data/AI readiness, 12.7 measurement
                        problem at engineering scale, 12.8 future
                        facilities' instrumentation demands). Then Parts
                        13–15 remain: Part 13 Reference Archive (§§13.1–
                        13.12), Part 14 Critical Synthesis (§§14.1–14.6),
                        Part 15 Bibliography + citation-gap closure (must
                        address ALL carried named-without-keys from
                        Inst-01–13 + verify B24 pagination or permanently
                        flag). Keep B24 uncited unless pagination verified;
                        keep named-but-uncited list current; update
                        TOC_AND_ALLOCATION ACTUAL MAPPING note (Inst-13 =
                        Part 11 §§11.1–11.5, PART 11 COMPLETE).
```

---

*End of Installment 13. Part 11 (§§11.1–11.5) COMPLETE. Cumulative treatise prose recorded in 00_metadata.json.*
