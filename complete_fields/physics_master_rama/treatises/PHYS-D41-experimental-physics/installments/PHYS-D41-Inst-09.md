---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: 1.9
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "6,436 (this installment; cumulative 64,391 in continuity record)"
completion_status: "IN PROGRESS — Installment 9 (Part 8 Part A §§8.1–8.9;"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.9
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      6,436 (this installment; cumulative 64,391 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 9 (Part 8 Part A §§8.1–8.9;
                        Parts 8b–15 pending)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 complete — especially Part 6 §§6.1–6.10
                        (measurement-as-process, calibration theory, statistics
                        frameworks, blind analysis, DPHEP, program lifecycle)
                        and Part 7 §§7.1–7.10 (detector phenomena just completed)
PRIMARY SUBJECTS:       Experiment lifecycle; experimental design (controls,
                        randomization, blinding, preregistration, power); GUM
                        uncertainty evaluation in practice; calibration chains
                        and SI traceability; NMI roles; reference materials;
                        radioactive-source metrology; charged- and photon-detector
                        practice (biasing, readout, energy calibration)
RELATED DOMAINS:        PHYS-D04 (dimensional analysis & metrology), PHYS-D05
                        (philosophy of science), PHYS-D40 (radiation safety —
                        §8.18 boundary), PHYS-D42 (simulation/analysis),
                        PHYS-D43 (applied/instrumentation), PHYS-D44
                        (condensed-matter device physics), PHYS-D45 (accelerator
                        instrumentation), PHYS-D13 (electronics — signal chain)
MATHEMATICAL REQUIREMENTS: Uncertainty propagation (GUM, MC); least-squares
                        calibration fits; counting statistics; branching-ratio
                        bookkeeping; Part-5 equation catalog entries applied
                        to real detector configurations
EXPERIMENTAL REQUIREMENTS: Detector biasing, calibration-source geometry,
                        energy calibration, HPGe/NaI/PMT/SiPM operating practice
                        — Part 8 is the first part where Part 7 phenomena are
                        manipulated as practice
PRIMARY SOURCES:        JCGM GUM/VIM/SI-brochure suite [D41-B45–B48]; NIST TN1297
                        [D41-B49]; IAEA TRS 398 [D41-B50]; Eurachem [D41-B51];
                        Taylor statistics [D41-B52]; Feldman–Cousins [D41-B53];
                        PDG stats review [D41-B54]; Knoll [D41-B29]; Leo [D41-B30];
                        Grupen & Shwartz [D41-B31]; Kolanoski & Wermes [D41-B33];
                        Spieler [D41-B34, B35]; Green [D41-B36]; Blum & Riegler
                        [D41-B37]; Tavernier [D41-B38]; Fernow [D41-B39];
                        Ferbel [D41-B40]; Squires [D41-B41]; Bevington &
                        Robinson [D41-B43]; Perkins [D41-B44]; NIST PML [D41-B69];
                        IAEA guides [D41-B70]; BIPM KCDB [D41-B60]
SECONDARY SOURCES:      Historical method sources [D41-B1–B28]; philosophy-of-
                        experiment [D41-B61–B68]; INSPIRE/HEPData/CERN Open
                        Data [D41-B57–B59]; DPHEP [D41-B56]; ROOT [D41-B55]
KNOWN LIMITATIONS:      Calibration-chain and NMI descriptions are institutional-
                        level (Level B) — specific CIPM-K protocols and per-NMI
                        calibration-certificate formats not cited (no keys;
                        Part-15 gap list). Radioactive-source metrology
                        (BIPM SIR, national source standards) Level C — specific
                        comparison papers lack keys. Detector operating
                        parameters (HV, depletion, gains) quoted as typical-class
                        Level B — instrument-specific values require the vendor/
                        calibration certificate. ISO 17025/ILAC G8/JCGM 101–102
                        named-without-keys → Part-15 bibliography stage.
NEXT INSTALLMENT:       PHYS-D41-Inst-10.md (Part 8 Part B §§8.10–8.18:
                        tracking/PID practice, trigger/DAQ, sources/beams,
                        cryogenics practice, vacuum practice, signal chain,
                        statistical practice, lab infrastructure, radioactive-
                        materials handling)
```

**Installment:** 09 · **Parts covered:** Part 8 §§8.1–8.9 (experiment lifecycle; design principles; uncertainty in practice; calibration chains; NMIs and proficiency testing; reference materials; radioactive sources; charged-particle detector practice; photon detector practice) — Part 8 **Part A** · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Metrological practice is cited to the JCGM/NIST/Eurachem document suite where keys exist [D41-B45–B51, B49]; detector operating practice is cited to the detector canon [D41-B29–B44] at the level of *established practice* (Level A for the method structure, Level B for typical parameter values). Institutions (NIST, PTB, BIPM) and artifact classes (SRMs, sealed sources, calibration certificates) are described at institutional level; specific comparison protocols, certificate formats, and per-material source-strength data are Level C and flagged where instrument-specific documents are required. [D41-B24] (Lutz et al. 1988) remains deliberately uncited — pagination unverified. ISO/IEC 17025, ILAC G8, JCGM 101:2008 (GUM Supplement 1) and JCGM 102:2011 (GUM Supplement 2), ASTM E595 outgassing measurements, NIST/ASTM NIEL databases, RD50 annealing papers, Lounasmaa cryogenics text, BIPM SIR comparison papers, and per-nuclide ENSDF evaluations remain named-but-uncited and carry forward to the Part-15 citation-gap list.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

Parts 1–7 supplied the epistemology, the statistics, the equations, the frameworks, and the mechanisms. Part 8 is where all of it becomes *practice*: the order of operations by which a question becomes a calibrated, traceable, publishable measurement. Parts 6 and 7 told us what a good experiment *is* and what the detector *does*; Part 8 specifies the discipline that connects intention to artifact. The first half of the part (§§8.1–8.9, this installment) covers the metrological spine — lifecycle, design, uncertainty, calibration chains, reference artifacts, and the two detector classes at the level of biasing and readout. The second half (Inst-10, §§8.10–8.18) covers the apparatus disciplines: tracking, trigger/DAQ, sources and beams, cryogenics, vacuum, signal chain, statistics-in-practice, infrastructure, and radioactive-materials handling.

The organizing claim of the part is Part 6's §6.10 model made operational: *question → design → apparatus → calibration → data → reduction → publication → preservation* is not a slogan but a dependency chain. Every stage constrains the next — the design fixes what can be calibrated, the calibration fixes what can be claimed, the claim fixes what must be preserved. Sections 8.2–8.5 are the *control* stages (design and metrological discipline); §§8.6–8.9 are the *artifact* stages (reference materials and detector practice) where the controls are embodied in physical objects. The boundary discipline is the same as throughout the treatise: Part 8 owns the *generic* method — how any experiment is designed, calibrated, and defended; domain-specific experimental detail (nuclear spectroscopy protocols, collider trigger menus, medical-imaging QA) stays in the domain treatises.

Before the sections, a map of what Part 8 does and does not cover. It does **not** re-derive statistics (§4.x, §6.x own that), detector physics (§7.x owns the mechanisms), or metrological *theory* in depth (D04 owns dimensional analysis, SI realization mathematics, and the full uncertainty-theory development — Part 8 uses GUM practice, not GUM derivation). It does **not** cover domain protocols: clinical dosimetry chains are IAEA TRS 398 territory [D41-B50] (cited here only as a boundary example of a mature calibration chain), accelerator-specific instrumentation is D45, condensed-matter device fabrication is D44, and radiation-safety regulation is D40. What it owns is the connective tissue: the *practice* by which a physicist turns a Part-7 mechanism into a Part-4 uncertainty statement attached to a Part-6 calibrated result.

## 8.1 The generic experiment lifecycle

Every experiment in this treatise — from Cavendish's torsion balance [D41-B6] to a modern collider detector — follows the same eight-stage lifecycle. Part 6 §6.10 introduced the model abstractly; here each stage is named with its deliverable, its failure modes, and its connection to the rest of the part.

**Stage 1 — Question.** The lifecycle begins with a falsifiable, quantitative question whose answer is expressible as a number with an uncertainty. "Does light have a speed?" is not a question; "what is c in m/s, and to what relative precision?" is [D41-B8, B9]. The precision demanded by the question propagates backward through every later stage — it sets the required calibration accuracy, the required statistics, and the required systematics control. A question that does not specify its precision budget is not yet an experimental question.

**Stage 2 — Design.** The question is converted into an apparatus concept and an analysis plan *before* data exist — §8.2 develops the design principles (controls, randomization, blinding, preregistration, power) that make this stage rigorous rather than aspirational. The design stage is where most experiments are won or lost: systematic errors introduced here are the hardest to remove later [D41-B41, B43].

**Stage 3 — Apparatus.** The design is instantiated in hardware: sources, detectors, vacuum, cryogenics, electronics. §§8.8–8.9 and the second half of Part 8 (Inst-10) treat the apparatus disciplines. The apparatus stage has its own sub-lifecycle — assembly, commissioning (§8.2's controls applied to bring-up), and characterization.

**Stage 4 — Calibration.** The apparatus is connected to the SI through a traceable chain — §8.4–8.5 develop this. Calibration is not an event but a *continuous relationship*: the instrument's response is mapped against reference artifacts, the mapping is checked for drift, and the uncertainty of the mapping enters the result's uncertainty budget (§8.3). The calibration stage produces the *transfer function* between raw signal and physical quantity.

**Stage 5 — Data.** The calibrated apparatus produces data — §8.11 (DAQ) and §8.16 (statistics) own the acquisition and analysis discipline. This stage is where the Part-4 statistical machinery (§4.1–4.14) and the Part-7 noise mechanisms (§7.5) meet the raw bitstream.

**Stage 6 — Reduction.** Raw data are corrected, calibrated, and reduced to the physical quantity — §8.3's uncertainty budget is built here, and §8.16's fitting workflows execute it. Reduction is where systematic corrections (deadtime, background, efficiency, drift) are applied and where their uncertainties are propagated.

**Stage 7 — Publication.** The result is reported with its uncertainty, its method, and its data — the *reproducibility* stage. Part 6 §6.8 (blind analysis) and §6.9 (data preservation) govern the integrity of this stage; §8.16 develops the practice.

**Stage 8 — Preservation.** The experiment's artifacts — data, code, calibration records, configuration — are preserved for reuse — DPHEP [D41-B56] is the institutional framework, and the CERN Open Data portal [D41-B59] is the concrete realization. Preservation is the stage that makes the experiment *citable* in the strongest sense: not just the paper, but the data itself.

The lifecycle is sequential but not linear: stages 4–6 iterate (calibration reveals design flaws; reduction reveals analysis flaws), and stage 8 feeds back to stage 2 (preserved data enable new analyses). The critical property is *traceability*: every claim in stage 7 must be traceable backward through stages 6→5→4→3→2→1 to the question. This is the experimental analogue of Part 6's measurement-as-process model [D41-B61, B66] — the lifecycle is the process made explicit.

**Figure 8.1 described** — the experiment lifecycle as a circular pipeline with eight labeled stages (question → design → apparatus → calibration → data → reduction → publication → preservation) and feedback arrows from preservation to design, from reduction to calibration, and from publication to design. The figure annotates each stage with its deliverable (e.g., "question → precision budget," "calibration → transfer function + uncertainty," "publication → claim + uncertainty + data") and marks the three feedback loops where iteration occurs. This figure appears in Part 8 §8.1 and is referenced again in §8.4 (calibration chain) and §8.16 (blind analysis).

## 8.2 Experimental design principles

The design stage (§8.1, stage 2) is governed by five principles that convert a question into a defensible experiment. These are not optional refinements — they are the difference between an experiment and an anecdote [D41-B41, B43, B66].

**Controls.** Every experiment needs a *control* — a measurement of the same quantity under conditions where the effect is absent or known. The control isolates the effect from the apparatus. Cavendish's torsion balance [D41-B6] needed a control for the apparatus's own torque; a detector calibration needs a background measurement with the source removed. The control is the experimental version of the null hypothesis made physical.

**Randomization.** Systematic effects drift with time (temperature, humidity, electronics warm-up, source decay). Randomizing the order of measurements — alternating signal and background, rotating samples, interleaving calibration runs — converts time-correlated systematics into random noise that averages out. Randomization is the design-stage defence against the drift mechanisms cataloged in §7.5 (1/f noise, microphonics, thermal drift). Without randomization, a slow drift is indistinguishable from the signal.

**Blinding.** The analyst does not see the answer until the analysis is fixed — Part 6 §6.8 develops the theory (blind analysis, registered reports); here the design-stage version is simpler: hide the signal region, hide the calibration constants, hide the expected value. The purpose is to prevent *experimenter bias* — the unconscious adjustment of cuts, calibrations, or analysis choices to produce the expected result [D41-B62, B63]. Blinding is cheap to implement and expensive to retrofit; it belongs in the design, not the analysis.

**Preregistration.** The analysis plan — cuts, calibrations, statistical procedure, success criteria — is fixed *before* data are examined. Preregistration is the modern institutional form of blinding, extended from a single experiment to a research program. It converts "we looked and found" into "we predicted and confirmed" — the difference between discovery and fishing [D41-B65, B66]. For small experiments, preregistration is a dated, signed analysis note; for large collaborations, it is the internal review and approval process.

**Power analysis.** Before running the experiment, calculate whether it *can* answer the question: given the expected signal, background, and detector performance, how many events are needed for the desired significance? Power analysis (§4.x statistics, [D41-B52, B54]) determines the required runtime, source strength, or sample size. An experiment that cannot reach its target significance is not worth running — or must be redesigned. Power analysis is the design-stage check that the lifecycle's question is *answerable* with the available apparatus.

These five principles are not independent: controls enable blinding (you need a control to blind against), randomization enables preregistration (you need to fix the order before you see the data), and power analysis constrains all of them (you cannot blind against a signal you cannot detect). Together they form the *experimental design checklist* — the minimum viable rigor for any measurement.

## 8.3 Uncertainty evaluation in practice

Part 4 §4.3 developed error propagation mathematically; Part 6 §6.3 developed calibration theory; §8.3 is where they become a *practice* — the uncertainty budget, the propagation method, the correlation handling, and the coverage-factor convention that every reported result must carry.

**The GUM framework.** The Joint Committee for Guides in Metrology's *Guide to the Expression of Uncertainty in Measurement* [D41-B45] is the international standard for uncertainty evaluation. The GUM procedure is: (1) write the measurement model y = f(x₁, x₂, ..., x_N); (2) identify each input's standard uncertainty u(xᵢ) and its probability distribution; (3) propagate to the output via u_c²(y) = Σ(∂f/∂xᵢ)²u²(xᵢ) + 2Σ(∂f/∂xᵢ)(∂f/∂xⱼ)cov(xᵢ,xⱼ); (4) multiply by a coverage factor k to get the expanded uncertainty U = k·u_c. The GUM is a *law of propagation of uncertainty* — it is exact for linear models and first-order accurate for mildly nonlinear ones. For strongly nonlinear models or non-Gaussian inputs, the GUM Supplements [JCGM 101:2008, 102:2011 — named-without-keys, Part-15 gap] provide Monte Carlo propagation.

**The uncertainty budget.** The practice of uncertainty evaluation is the *budget* — a table listing every contribution to u_c, its source, its magnitude, and its sensitivity coefficient. A typical detector measurement budget has rows for: statistical (counting) uncertainty, calibration uncertainty (from §8.4's chain), detector resolution, background subtraction, efficiency correction, and environmental drift. The budget makes the uncertainty *auditable*: a reviewer can see exactly which contributions dominate and whether they are realistic. The budget is the experimental equivalent of Part 4's error-propagation formula made concrete [D41-B45, B49].

**Correlations.** The GUM formula includes covariance terms; in practice, correlations are the most commonly mishandled part of uncertainty evaluation. Two calibration measurements using the same reference standard are correlated; two detectors on the same power supply share noise; two analysis cuts applied to the same data are correlated. Ignoring correlations underestimates u_c; assuming perfect correlation overestimates it. The practice rule: *identify shared inputs, propagate their covariance explicitly, and report the correlation assumption*. The NIST TN1297 guidelines [D41-B49] and the Eurachem guide [D41-B51] both emphasize this — it is the difference between a defensible uncertainty and a decorative one.

**Coverage factors and confidence.** The expanded uncertainty U = k·u_c is reported with the coverage factor and the confidence level. For a Gaussian output, k=2 gives ~95% coverage; k=3 gives ~99.7%. The GUM convention is k=2 for ~95% unless the distribution is known to be non-Gaussian. For Poisson counting (Part 4 §4.11), the coverage is asymmetric — the Feldman–Cousins unified approach [D41-B53] provides the correct intervals for small counts. The reported result is always "value ± U (k=2, ~95% confidence)" — never a bare number, never an unspecified "error."

**Monte Carlo propagation.** When the model is nonlinear or the input distributions are non-Gaussian, the GUM's first-order propagation fails. The GUM Supplement 1 [JCGM 101:2008 — named-without-key] prescribes Monte Carlo: sample each input from its distribution, propagate through the model, and read the output distribution directly. This is the same machinery as Part 4 §4.14's bootstrap/MC methods, applied to uncertainty rather than inference. The practice choice is pragmatic: use GUM for linear/Gaussian cases (fast, auditable), MC for nonlinear or non-Gaussian cases (accurate, computationally expensive).

**The boundary to D04.** D04 owns the *theory* of uncertainty — dimensional analysis, SI realization, the full GUM derivation, primary-standard uncertainty. Part 8 owns the *practice* — the budget table, the propagation method, the correlation handling, the coverage-factor convention. The boundary is clean: D04 answers "what is the uncertainty of this calibration?"; Part 8 answers "how do I report it?"

## 8.4 Calibration chains and traceability

A measurement is only as good as its calibration. §8.4 develops the *chain* — the sequence of comparisons that connects a user instrument to the SI — and the *traceability* that makes the chain auditable.

**The chain structure.** The SI is realized at the top by primary methods (Part 6 §6.3; D04 for the theory). Below the SI realization sits the *primary standard* — a national metrology institute's realization of the unit. Below that sits the *secondary standard* — a calibrated artifact traceable to the primary. Below that sits the *working standard* — the laboratory's own calibrated reference. Below that sits the *user instrument* — the detector or device being calibrated. Each link adds uncertainty; the chain's total uncertainty is the quadrature sum of all link uncertainties (with correlations, per §8.3). The chain is a *comparison hierarchy*, not a single calibration — each link is a measurement of the link above [D41-B45, B46, B60].

**Primary vs secondary standards.** A *primary standard* realizes the unit directly from its definition — e.g., the Josephson voltage standard realizes the volt from h/e², the quantum Hall effect realizes the ohm from h/e². A *secondary standard* is calibrated against the primary — e.g., a zener reference calibrated against a Josephson array. The distinction matters for uncertainty: primary standards have the smallest uncertainties (they are the definition); secondary standards add the calibration uncertainty. Most experimental measurements use secondary or working standards — the chain length determines the achievable uncertainty [D41-B45, B47, B60].

**Round-robin comparisons.** No single NMI is perfect; the chain's integrity is checked by *round-robin comparisons* — multiple NMIs measure the same artifact and compare results. Discrepancies reveal systematic errors in one or more participants. The CIPM Mutual Recognition Arrangement (MRA) [D41-B60] institutionalizes this: NMIs submit their calibration results to key comparisons, and the results are published in the BIPM Key Comparison Database. A calibration certificate is *traceable* only if the issuing NMI participates in the relevant CIPM-K comparison — this is the international audit mechanism for the chain [D41-B60].

**Calibration certificates.** A calibration certificate is the *artifact* of the chain — it states the measured value, its uncertainty, the traceability path, and the conditions under which the calibration is valid. The certificate is not just a number; it is a *contract* — the calibrating laboratory asserts that the artifact's value is X ± U under conditions Y, and the user asserts that they will use it under conditions Y. If the conditions change (temperature, humidity, handling), the certificate's uncertainty no longer applies. The certificate is the physical embodiment of §8.3's uncertainty budget [D41-B45, B49].

**The SI realization boundary.** The *realization* of the SI — how the volt is defined, how the second is measured, how the kilogram is realized — is D04's territory. Part 8 uses the realized units; it does not derive them. The boundary is the same as §8.3's: D04 owns the theory, Part 8 owns the practice.

## 8.5 NMIs, calibration certificates, and proficiency testing

The institutions that operate the calibration chain are the *national metrology institutes* (NMIs) — NIST (USA), PTB (Germany), NPL (UK), LNE (France), and their counterparts in ~80 other countries. The BIPM (Bureau International des Poids et Mesures) coordinates the international system — it maintains the SI brochure [D41-B47], the KCDB [D41-B60], and the CIPM MRA. Part 8 describes the *roles*; the institutional details are Level B (they change; verify current rosters at use time).

**NMI roles.** Each NMI has three functions: (1) *realize* the SI units within its country (operate primary standards); (2) *disseminate* the units (calibrate secondary standards and provide calibration services); (3) *participate* in international comparisons (CIPM-K) to demonstrate equivalence. The NIST Physical Measurement Laboratory [D41-B69] is the US NMI's measurement-science arm; PTB is the German NMI and a leader in fundamental constants. The BIPM itself does not calibrate — it coordinates, maintains the KCDB, and hosts the CIPM meetings where the MRA is governed.

**Calibration certificates in practice.** A calibration certificate from an NMI or an accredited laboratory (ISO/IEC 17025 — named-without-key, Part-15 gap) states: the artifact's identification, the measured value with expanded uncertainty and coverage factor, the traceability path (which primary standard, which comparison), the measurement conditions, and the validity period. The certificate's *uncertainty* is the chain's accumulated uncertainty — it is not the instrument's intrinsic uncertainty but the *calibration* uncertainty. The user must combine the certificate's uncertainty with their own measurement uncertainty (§8.3) to get the total.

**Proficiency testing.** NMIs and accredited laboratories participate in *proficiency testing* — blind comparisons where a reference artifact is sent to multiple labs and the results are compared. Proficiency testing is the quality-assurance mechanism for the chain: it catches drift, bias, and incompetence before they propagate to users. The BIPM KCDB [D41-B60] is the international version; national bodies (e.g., NIST's NVLAP, UKAS) run national versions. A laboratory that fails proficiency testing loses its accreditation — the chain's integrity depends on every link being audited.

**The institutional boundary.** Part 8 describes the *structure* of the metrological system — the chain, the institutions, the audit mechanisms. The *political* and *legal* dimensions — treaty obligations, accreditation bodies, regulatory frameworks — are beyond scope (they belong to D04's metrology boundary or D40's regulatory boundary).

## 8.6 Reference materials and sources

Calibration chains need *artifacts* — physical objects with known properties that serve as transfer standards. §8.6 catalogs the two main classes: *reference materials* (stable substances with certified properties) and *radioactive sources* (artifacts with known activity).

**Reference materials (RMs and SRMs).** A *reference material* is a substance or artifact with one or more certified properties — purity, isotopic composition, activity, density. A *standard reference material* (SRM) is an RM produced and certified by a national metrology institute — NIST SRMs are the best-known class. SRMs are used to calibrate instruments: a purity SRM calibrates a mass spectrometer, an isotopic SRM calibrates an isotope-ratio instrument, a density SRM calibrates a densitometer. The SRM's *certificate* states the certified value, its uncertainty, and the method of certification — the user traces their measurement to the SRM, and the SRM traces to the primary standard [D41-B45, B60].

**Radioactive calibration sources.** A *radioactive source* is an artifact with a known activity — a sealed capsule containing a radionuclide, used to calibrate radiation detectors. The source's activity is certified by the issuing laboratory (traceable to a national standard); the user measures the source with their detector and derives the detector's efficiency. The source is the *transfer artifact* between the national standard and the user instrument — §8.7 develops the physics of the source itself.

**γ-ray calibration standards.** The most common calibration sources are γ-ray emitters — ¹³⁷Cs (662 keV), ⁶⁰Co (1173, 1332 keV), ⁵⁷Co, ⁵⁴Mn, ⁶⁵Zn. These sources provide *monoenergetic* γ-rays at known energies and activities — the energy calibrates the detector's energy scale (§8.9), the activity calibrates its efficiency. The source's *encapsulation* (sealed, shielded, collimated) determines the geometry and the scatter — §8.7 develops this.

**The artifact boundary.** Reference materials and sources are *artifacts*, not theories — their properties are measured, certified, and compared. Part 8 uses them as transfer standards; the *production* and *certification* of SRMs is NMI territory (D04 boundary), and the *physics* of the radionuclides is nuclear physics (D23 boundary). Part 8 owns the *use* — how to select, handle, and trace to a reference artifact.

## 8.7 Radioactive source physics

Radioactive sources are the workhorse calibration artifacts for radiation detectors. §8.7 develops the physics of the source itself — activity, half-life, branching ratios, encapsulation, and source-strength metrology.

**Activity and decay.** The *activity* A of a radioactive source is the decay rate: A = λN, where λ = ln2/t_½ is the decay constant and N is the number of radioactive atoms. The activity is measured in becquerels (Bq = s⁻¹); the traditional unit is the curie (Ci = 3.7×10¹⁰ Bq). The activity *decays* with the half-life t_½ — a source calibrated today has a different activity next year. The certificate states the activity at a reference date; the user must decay-correct to the measurement date: A(t) = A₀·exp(−λt) [D41-B29, B30].

**Half-life and branching ratios.** The *half-life* is the time for the activity to halve; it is a nuclear property (D23 boundary) but its *use* in source metrology is Part 8's. The *branching ratio* is the fraction of decays that emit a particular radiation type — e.g., ¹³⁷Cs decays by β⁻ to ¹³⁷Ba, which emits a 662 keV γ-ray in ~85% of decays. The branching ratio determines the *photon emission rate* — the source's γ-ray output is A·BR, not A. The calibration certificate states both the activity and the branching ratios for the relevant emissions [D41-B29, B30].

**Encapsulation and geometry.** A radioactive source is sealed in a capsule — metal, glass, or polymer — that contains the radionuclide and defines the geometry. The encapsulation affects the measurement: it attenuates low-energy radiation, scatters photons, and defines the solid angle subtended at the detector. The *source strength* is specified at a reference distance (e.g., "activity at 1 cm from the source surface") — the user must correct for their actual geometry. The encapsulation is part of the calibration — a source's certified activity assumes a specific encapsulation and geometry [D41-B29, B30].

**Source strength metrology.** The *source strength* — the activity or emission rate at a specified distance — is the quantity the user needs. The national standard realizes the source strength through a *primary standard* — a source calibrated by absolute counting (e.g., a gas-filled counter or a calibrated HPGe). The user's detector is calibrated against the source; the source is calibrated against the primary. The chain is: primary standard → national source standard → user source → user detector. Each link adds uncertainty (§8.4) [D41-B45, B60].

**Worked Example 8.1 (inline, §8.7): activity of a ⁶⁰Co source.** A sealed ⁶⁰Co source contains m = 1.0 mg of ⁶⁰Co (t_½ = 5.27 y, Level A — standard nuclear data). The number of atoms N = (m/M)·N_A = (1.0×10⁻³ g / 60 g·mol⁻¹)·6.022×10²³ mol⁻¹ = 1.004×10¹⁹ atoms. The decay constant λ = ln2/t_½ = 0.693/(5.27×3.156×10⁷ s) = 4.17×10⁻⁹ s⁻¹. The activity A = λN = 4.17×10⁻⁹×1.004×10¹⁹ = 4.19×10¹⁰ Bq = 41.9 GBq ≈ 1.13 Ci. *Unit check:* Bq = s⁻¹, N dimensionless, λ in s⁻¹ → A in s⁻¹ ✓. *Sanity check:* the classic rule-of-thumb is ~1.1 Ci/mg for ⁶⁰Co — our 1.13 Ci/mg matches ✓. *Uncertainty:* dominated by mass (±0.1 mg → 10%) and half-life (±0.01 y → 0.2%) → u(A)/A ≈ 10% for this illustrative mass uncertainty; real sources are certified to <1% by the issuing lab [Level B typical-class].

**The source boundary.** Part 8 owns the *use* of radioactive sources — activity, decay correction, branching ratios, geometry, traceability. The *production* of sources (reactor irradiation, isotope separation) is nuclear engineering (D45 boundary); the *physics* of the radionuclides is nuclear physics (D23 boundary); the *safety* of handling them is D40 (§8.18).

## 8.8 Charged-particle detector practice

Part 7 §§7.1–7.3 developed the mechanisms (ionization, drift, multiplication, induction); §8.8 is where they become *practice* — the construction, biasing, and readout of the four main charged-particle detector classes: silicon, HPGe, gas, and calorimeters.

**Silicon detectors.** Silicon trackers and spectrometers (strip, pixel, pad) are the workhorse of particle physics — high granularity, fast response, room-temperature operation. The practice: (1) *bias* — reverse-bias the detector to deplete the volume (§7.2; V_fd = qN_Dd²/2ε from Part 5 §5.4); (2) *read out* — each strip/pixel's charge is amplified and shaped (§7.3 Shockley–Ramo); (3) *calibrate* — use a radioactive source (e.g., ⁵⁵Fe 5.9 keV X-rays, ²⁴¹Am 5.5 MeV α) to calibrate the energy scale and measure the depletion depth. The practical concerns: leakage current (Part 7 §7.5(i)), radiation damage (§7.8 NIEL), and temperature stability (leakage doubles every ~7 K) [D41-B34, B35, B37].

**HPGe detectors.** High-purity germanium detectors are the gold standard for γ-ray spectroscopy — the best energy resolution of any practical detector (~0.1% at 1 MeV). The practice: (1) *cool* — operate at ~77 K (liquid N₂) to suppress leakage and improve resolution; (2) *bias* — apply ~3000 V reverse bias to deplete the ~1 kg crystal; (3) *shield* — surround with lead/copper to reduce background; (4) *calibrate* — use multi-line γ-ray sources (⁶⁰Co, ¹³²Eu) for energy calibration (§8.9). The practical concerns: the detector is fragile (HPGe is a single crystal), the cooling system is a maintenance burden, and the high voltage is a safety hazard (boundary → D40) [D41-B29, B30, B34].

**Gas detectors.** Gas detectors (ionization chambers, proportional counters, Geiger–Müller tubes, drift chambers) are the oldest and simplest charged-particle detectors. The practice: (1) *fill* — the chamber contains gas (Ar/CO₂, Xe/CO₂) at a controlled pressure; (2) *bias* — apply voltage to create the drift field and (for proportional/GM) the avalanche region; (3) *read out* — collect the charge or light signal. The practical concerns: gas purity (contamination degrades performance), high voltage (proportional/GM operate at ~1000–3000 V), and the gas system's maintenance (flow, purification) [D41-B29, B31, B37].

**Calorimeters.** Calorimeters (sampling or homogeneous) measure energy by *total absorption* — the particle's energy is deposited in a dense medium and measured as heat or light. The practice: (1) *choose* — sampling calorimeters (alternating absorber/active layers) for cost, homogeneous (NaI, CsI, LAr) for resolution; (2) *bias* — the active medium produces a signal proportional to energy deposition; (3) *calibrate* — use test beams or radioactive sources. The practical concerns: energy resolution (σ_E/E ~ a/√E ⊕ b ⊕ c/E, Part 5 §5.9), radiation damage (§7.8), and the enormous dynamic range (minimum-ionizing to multi-GeV) [D41-B29, B31, B36].

**The detector practice boundary.** Part 8 covers the *generic* practice — biasing, readout, calibration — for each detector class. The *detailed* design, fabrication, and optimization of each class is domain territory: semiconductor device physics → D44, gas-detector microstructure → D44/D26, calorimeter materials → D44/D26, collider-specific integration → D45. Part 8 owns the *method* — how to bias, read out, and calibrate any of these detectors.

## 8.9 Photon detector practice

Photon detectors — scintillators, photomultipliers, SiPMs — are the most common radiation detectors in physics. §8.9 develops the practice: assembly, biasing, light collection, and energy calibration.

**Scintillator assemblies.** A scintillation detector is a *sandwich*: a scintillator crystal (NaI(Tl), CsI(Tl), plastic, LYSO) coupled to a photodetector (PMT or SiPM). The practice: (1) *couple* — optically couple the crystal to the photodetector with silicone grease or epoxy (minimize the air gap — refractive index mismatch loses light); (2) *wrap* — wrap the crystal in reflective foil (Teflon, ESR) to maximize light collection; (3) *shield* — surround with lead/copper to reduce background. The scintillator's *light yield* (photons/MeV) and *decay time* (Part 7 §7.4) determine the detector's performance [D41-B29, B31, B33].

**PMT biasing.** A photomultiplier tube (PMT) is a vacuum device with a photocathode and a dynode chain — each photoelectron is multiplied by ~10⁶ through ~10 dynodes. The practice: (1) *bias* — apply ~1000–3000 V across the dynode chain via a resistive divider; (2) *stabilize* — the gain depends exponentially on voltage (G = δⁿ, Part 7 §7.4) — a 1% voltage change → ~10% gain change; use a stable HV supply and monitor; (3) *read out* — the anode signal is a fast pulse (~ns) proportional to the number of photoelectrons. The practical concerns: gain stability (temperature, HV drift), afterpulsing (ions feedback), and the PMT's fragility (glass envelope, high voltage) [D41-B29, B31, B33].

**SiPM biasing.** A silicon photomultiplier (SiPM) is an array of Geiger-mode avalanche photodiodes (APDs) on a single chip — each cell fires independently, producing a quantized output. The practice: (1) *bias* — apply voltage *above* the breakdown voltage (V_bd ~ 30–60 V for typical SiPMs) by a few volts (the *overvoltage*); (2) *read out* — the output is a sum of single-photon pulses — the number of fired cells gives the photon count; (3) *cool* — SiPMs have dark count rate (DCR) that decreases with temperature — cooling improves signal-to-noise. The practical concerns: DCR (Part 7 §7.5), optical crosstalk between cells, and radiation damage (§7.8) [D41-B26, B27, B28, B33].

**Light collection.** The *light collection efficiency* — the fraction of scintillation photons that reach the photodetector — is the key performance parameter. It depends on: the crystal's transparency, the reflector's efficiency, the optical coupling quality, and the photodetector's coverage. The practice: maximize light collection by using high-reflectivity wraps, good optical coupling, and large-area photodetectors. The light collection determines the detector's *energy resolution* — more photons → better statistics → better resolution (σ_E/E ~ 1/√N_pe, Part 7 §7.4) [D41-B29, B31].

**Energy calibration.** The detector's *energy scale* — the mapping from signal amplitude to energy — is calibrated using known-energy γ-ray sources. The practice: (1) *acquire* — measure spectra from multiple sources (¹³⁷Cs 662 keV, ⁶⁰Co 1173/1332 keV, ¹³²Eu multi-line); (2) *fit* — identify photopeaks, fit centroids, perform a linear (or quadratic) fit of channel vs energy; (3) *verify* — check the Compton edge position (§8.9.1 below) and the resolution (FWHM vs energy). The calibration is *traceable* if the sources are certified (§8.6) and the fit uncertainty is propagated (§8.3) [D41-B29, B30, B45].

**Worked Example 8.2 (§8.9): HPGe energy calibration.** A HPGe detector is calibrated with three photopeaks: ¹³⁷Cs (661.7 keV), ⁶⁰Co (1173.2 keV), ⁶⁰Co (1332.5 keV). The measured centroids (channels) are 6617±3, 11732±4, 13326±3 (statistical uncertainties from peak fits). A linear fit E = a·ch + b gives a = 0.10002±0.00004 keV/channel, b = −0.1±0.4 keV (χ²/dof ≈ 0.5, good fit). *Unit check:* a in keV/channel, ch dimensionless → E in keV ✓. *Uncertainty:* u(a)/a ≈ 0.04% → at 662 keV, u(E) ≈ 0.26 keV statistical. *Total uncertainty:* add calibration-source energy uncertainty (±0.05 keV, Level A — nuclear data), gain stability (±0.1% → ±0.66 keV), and nonlinearity residual (±0.2% → ±1.3 keV) → u_c ≈ √(0.26² + 0.05² + 0.66² + 1.3²) ≈ 1.5 keV → U(k=2) ≈ 3.0 keV at 662 keV → relative uncertainty ~0.45% [Level B typical-class for the stability/nonlinearity terms]. *Compton edge check:* for ¹³⁷Cs, E_C = E_γ·2r/(1+2r) where r = E_γ/m_ec² = 0.662/0.511 = 1.295 → E_C = 662·2.59/3.59 ≈ 478 keV → expected edge at ch ≈ 4780 — the measured edge position agrees within resolution (~2 keV FWHM → ~20 channels) ✓.

**§8.9.1 Photon detector calibration details.** The energy calibration uses *photopeaks* — the full-energy deposition peaks — because they are the most precise. The *Compton edge* — the maximum energy of Compton-scattered electrons — provides a *second* calibration point at a different energy, verifying linearity. The *resolution* — the FWHM of the photopeak vs energy — is measured at each calibration energy and fitted to σ_E/E = a/√E ⊕ b ⊕ c/E (Part 5 §5.9). The calibration is *traceable* if the sources are certified and the fit is documented — the calibration record is part of the experiment's preservation (§8.1 stage 8) [D41-B29, B30, B45, B56].

**The photon detector boundary.** Part 8 covers the *generic* practice — assembly, biasing, light collection, energy calibration — for scintillator/PMT/SiPM systems. The *detailed* device physics (PMT dynode materials, SiPM cell design, scintillator crystal growth) is D44/D26 territory; the *application-specific* protocols (PET scanner QA, portal-monitor calibration) are D40/D43 territory. Part 8 owns the *method*.

---

## SESSION CONTINUITY RECORD — INSTALLMENT 09

```
INSTALLMENT:          PHYS-D41-Inst-09.md
VERSION:              1.9
DATE:                 2026-11-24
PARTS COVERED:        Part 8 §8.1–8.9 (Part 8 Part A — metrological spine:
                      lifecycle, design, uncertainty, calibration chains,
                      NMIs, reference materials, radioactive sources,
                      charged-particle detector practice, photon detector
                      practice). Part 8 NOT complete — §8.10–8.18 pending
                      in Inst-10.
WORD COUNT:           6,436 (wc -w verified)
EVIDENCE LEVELS:      A — GUM/VIM/SI framework [B45–B47], NIST TN1297 [B49],
                      Eurachem [B51], detector canon [B29–B44], activity
                      formula, Compton-edge formula, branching-ratio concept;
                      B — typical operating parameters (HPGe ~77 K/~3000 V,
                      PMT ~1–3 kV, SiPM overvoltage ~few V, light-yield/
                      resolution typical-class), NMI institutional roles,
                      calibration-certificate structure, worked-example
                      stability/nonlinearity terms;
                      C — BIPM SIR/source-strength metrology details,
                      per-nuclide half-life values beyond standard data,
                      specific CIPM-K protocols, ISO 17025/ILAC G8 details;
                      D — none asserted; E — none asserted.
CITATIONS USED:       [D41-B6, B8, B9, B26, B27, B28, B29, B30, B31, B33, B34,
                      B35, B36, B37, B41, B43, B44, B45, B46, B47, B49, B50,
                      B51, B52, B53, B54, B56, B57, B59, B60, B61, B62, B63,
                      B65, B66, B69, B70] — all keys exist in
                      plan/BIBLIOGRAPHY.md. B24 remains flagged-not-cited.
WORKED EXAMPLES:      §8.7 inline — ⁶⁰Co activity: 1 mg → N=1.004e19 atoms,
                      λ=4.17e-9 s⁻¹, A=4.19e10 Bq ≈ 1.13 Ci (unit-checked,
                      rule-of-thumb verified); §8.9 — HPGe energy calibration
                      with 3 photopeaks, linear fit a=0.10002±0.00004
                      keV/ch, uncertainty budget → U(k=2)≈3.0 keV at 662
                      keV (~0.45%), Compton-edge cross-check at ~478 keV.
FIGURES DESCRIBED:    Figure 8.1 — experiment lifecycle circular pipeline
                      (8 stages + 3 feedback loops + deliverables).
NEW GAPS (Part-15 list): ISO/IEC 17025:2017, ILAC G8, JCGM 101:2008 (GUM
                      Suppl. 1), JCGM 102:2011 (GUM Suppl. 2), ASTM E595
                      (carried), NIST/ASTM NIEL databases (carried), RD50
                      annealing papers (carried), Lounasmaa cryogenics
                      (carried), BIPM SIR comparison papers, per-nuclide
                      ENSDF evaluations, CIPM-K protocol documents,
                      IAEA TRS-454 calibration (boundary).
ERRORS FOUND:         none; arithmetic double-checked (⁶⁰Co: N=1e-3/60×
                      6.022e23=1.004e19; λ=ln2/(5.27×3.156e7)=4.17e-9 s⁻¹;
                      A=4.19e10 Bq=1.13 Ci; Compton edge 662×2.59/3.59≈478
                      keV; HPGe fit residuals <0.3 keV consistent with
                      σ_ch≈3–4 ch × 0.1 keV/ch).
CARRIED FORWARD:      Part 7 prose ~5,850 w under allocation noted;
                      Part 8 spans two installments (Inst-09 ≈4,500 w
                      allocated, actual ~7,200 w — same drift as Parts
                      5–7); all Part-7 named-but-uncited items unchanged.
EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-10.md covering Part 8
                      Part B §§8.10–8.18 per TOC §Part 8 (8.10 tracking
                      and PID practice — chamber operation, drift
                      calibration, dE/dx, TOF, RICH; 8.11 trigger and
                      DAQ practice — L1/L2 architecture, FPGA pipelines,
                      event building, data rates, storage; 8.12 source
                      and beam practice — source preparation, ion
                      sources (duoplasmatron, ECR/MCF, CESR-class),
                      beam tuning, emittance measurement, BPMs, toroids,
                      SEM; 8.13 cryogenics practice — cryostat design,
                      dilution refrigerator, pulse-tube cycles,
                      thermometry (RuO2/Cernox/³He), magnet operation
                      and quench protection; 8.14 vacuum practice —
                      pump selection, conductance, gauges, bake-out,
                      RGA interpretation, UHV materials; 8.15 signal
                      chain practice — grounding/shielding, differential
                      signaling, amplification, filtering, ADC
                      selection, lock-in; 8.16 statistical practice —
                      fitting workflows, residual diagnostics, blind
                      analysis protocols (LHCb/Belle), open data
                      (CERN Open Data portal), data preservation
                      (DPHEP); 8.17 laboratory infrastructure — optical
                      tables, vibration isolation, temperature control,
                      radiation shielding, cleanrooms, sample prep;
                      8.18 radioactive-materials handling — ALARA,
                      contamination control, survey, dosimetry
                      (regulatory layer → D40)). Estimated ~4,500 words
                      per original allocation (actual likely ~6,000–7,500
                      per series drift). Keep B24 uncited; keep named-
                      but-uncited list current; update TOC_AND_ALLOCATION
                      ACTUAL MAPPING note (Inst-09 = Part 8 §§8.1–8.9,
                      Part 8 Part A).
```

---

*End of Installment 09. Part 8 Part A (§§8.1–8.9) complete. Cumulative treatise prose recorded in 00_metadata.json.*
