---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-12.md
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
actual_word_count: "7,255 (this installment, wc -w; cumulative 86,971 in continuity record)"
completion_status: "IN PROGRESS — Installment 12 (Part 10 §§10.1–10.12;"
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
ACTUAL WORD COUNT:      7,255 (this installment, wc -w; cumulative 86,971 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 12 (Part 10 §§10.1–10.12;
                        PART 10 COMPLETE; Parts 11–15 pending)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–9 complete — detector physics (Part 5), phenomena
                        (Part 7), practice (Part 8), applications (Part 9): noise
                        theory, signal chain, DAQ, statistics, metrology
RELATED DOMAINS:        PHYS-D15/D25 (quantum foundations — §10.1–10.2 boundary),
                        PHYS-D42 (ML methods — §10.6 boundary), PHYS-D44
                        (semiconductor devices — §10.3/§10.8 boundary),
                        PHYS-D45 (accelerator physics — §10.9–10.10 boundary),
                        PHYS-D26 (materials — §10.7/§10.12 boundary)
PRIMARY SOURCES:        TES [D41-B26]; SNSPD [D41-B27, B28]; TPC [D41-B23];
                        detector texts [D41-B29–B36, B38–B41]; PDG [D41-B54];
                        HEP statistics [D41-B52]; ROOT [D41-B55]; DPHEP
                        [D41-B56]; HEP repositories [D41-B57–B59]
SECONDARY SOURCES:      Instrument history [D41-B62, B68]; philosophy of science
                        [D41-B61, B64–B67]; NIST PML [D41-B69]; IAEA guides
                        [D41-B70]; stopping/range [D41-B75]; Highland
                        multiple scattering [D41-B76]
KNOWN LIMITATIONS:      Quantum-measurement foundations (QND theory, squeezed-state
                        optics) stay boundary-level → D15/D25; ML trigger method
                        detail → D42; accelerator facility design → D45; all
                        large-detector operating parameters Level B/C typical-class;
                        underground-lab/rare-isotope-specific literature largely
                        named-without-keys → Part-15 gap list; B24 remains
                        flagged-not-cited.
NEXT INSTALLMENT:       PHYS-D41-Inst-13.md (Part 11 — Comparative &
                        Synthesis chapter per TOC §Part 11)
```

**Installment:** 12 · **Parts covered:** Part 10 §§10.1–10.12 (Part 10 **COMPLETE** — Advanced & Specialized Topics) · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Part 10 collects the frontier topics that Parts 1–9 built toward: the quantum limits of measurement, superconducting single-photon detectors, collider-scale data systems, radiation-damage engineering, picosecond timing, polarized beams, rare isotopes, neutrons, and low-background physics. Detector texts [D41-B29–B38] supply the detector layer; TES [D41-B26] and SNSPD [D41-B27, B28] papers are the primary sources for §10.3; the HEP infrastructure [D41-B55–B59] and statistics [D41-B52–B54] support the data-system sections. Quantum-foundation detail (QND theory proper, squeezing optics) is D15/D25 boundary; ML method detail is D42; accelerator facility design is D45. Standards without keys — IEC 62244-class portal monitors, ISO/IEC 17025, ISO 14644, ECSS/NASA-STD, IAEA safeguards documents, Kibble-balance papers, LGAD/3D-sensor literature, Lounasmaa, specific DAQ/trigger papers — are named-without-keys and carry forward to the Part-15 citation-gap list. [D41-B24] (Lutz et al. 1988) remains deliberately uncited — pagination unverified. Carried flags from Inst-01–11: NIST/ASTM NIEL, ASTM E595, RD50, ISO 17025/ILAC G8/JCGM/BIPM-SIR/ENSDF/CIPM-K, LHCb/Belle protocols, ISO 14644, 10 CFR 20/IAEA SSR, IEC 62244, IAEA safeguards, ECSS/NASA-STD, Kibble papers, LGAD/3D literature, metrology-GDP estimate Level C — all named-but-uncited → Part-15.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS

Parts 1–9 built the complete method: history, vocabulary, mathematics, detector phenomena, practice, applications. Part 10 collects the frontier topics that Parts 1–9 built toward — the places where the measurement machinery meets quantum limits, collider-scale engineering, and physics beyond the laboratory. Each section stays at the *engineering physics* level: the formalism belongs to D15/D25, D42, D44, or D45; the measurand, the error budget, and the experimental consequence are here.

## 10.1 Quantum-limited measurement at engineering level: SQL, squeezed states for detectors

Every detector in Parts 5–9 has an irreducible noise floor — and Part 10 begins where that floor stops being classical. The *standard quantum limit* (SQL) for a continuous position measurement is the point where the measurement back-action equals the imprecision noise: for a harmonic oscillator of mass m and frequency ω, the SQL on position uncertainty is x_SQL ≈ √(ℏ/mω) — the zero-point width itself (Level A physics; formalism → D15/D25). The engineering translation is simple: any measurement that resolves motion below the zero-point amplitude must pay for it in back-action, and the total noise budget acquires a term no classical amplifier can remove.

For *photon* measurement the quantum limit is shot noise — the Poisson floor on detected photon number, which Parts 5–8 already treat as a detector phenomenon. Quantum optics reframes it: vacuum fluctuations entering the unused port of a beamsplitter produce the shot-noise-equivalent power (NEP) floor that limits every optical interferometer and every optical readout chain. Squeezed states redistribute uncertainty between conjugate quadratures — amplitude squeezing reduces photon-number (shot) noise at the cost of phase noise; phase squeezing does the reverse (Level A physics; applications boundary → D15/D25). The *engineering* consequence is concrete and measurable: injecting amplitude-squeezed vacuum into the dark port of a Michelson interferometer reduces the shot-noise-limited strain noise below the vacuum level — the technique that underlies modern gravitational-wave detector sensitivity (Level A principle; facility detail → D45). For D41 the lesson is methodological: the SQL is not a barrier but a *budget line*. Once the quantum noise floor is expressed in the same units as Johnson noise, 1/f noise, and pileup (§8.15–8.17), the design question becomes the familiar Part-6 §6.3 one: *which noise term dominates, and can it be moved into a conjugate variable we don't measure?* Squeezing is one answer — trading unmeasured quadrature noise for measured-quadrature improvement — and it generalizes: any two conjugate observables in a detector (charge vs phase in a SQUID, photon number vs phase in an interferometer) offer the same trade (Level B conceptual extension).

The boundary discipline is sharp: the quantum-state formalism — density matrices, POVMs on optical states, the full squeezing algebra — is D15/D25 territory (§6.2 already gave the POVM at engineering level). What Part 10 owns is the *measurement-engineering consequence*: the quantum floor enters the noise budget, sets the ultimate sensitivity of the best instruments, and motivates the specific detector architectures of §10.2–10.3.

## 10.2 QND measurement schemes in cavity/QED systems (engineering; foundations → D25)

Quantum nondemolition (QND) measurement asks whether a detector can measure an observable *without* disturbing its own future measurement of the same observable — the back-action is evaded rather than merely minimized. The canonical engineering realization is the *cavity-QED QND scheme*: an atomic two-level system couples dispersively to a cavity mode; the atom's state shifts the cavity resonance frequency, so probing the cavity (with photons) reveals the atomic state while the probe photons — detuned from atomic resonance — leave the atom unexcited (Level A physics; formalism → D25). The engineering content is entirely in the couplings: the dispersive shift g²/Δ must exceed the cavity linewidth κ and the probe-induced decoherence must stay below the measurement rate. These are exactly the numbers a detector designer writes down: cooperativity C = g²/κγ, the bad-cavity vs strong-coupling regimes, and the measurement-induced dephasing rate Γ_meas — all standard cavity-QED parameters (Level B typical-class magnitudes; strong-coupling cavity QED is a mature literature, keys → Part-15).

The optomechanical variant is the gravitational-wave-detector architecture: a Fabry–Pérot cavity's end mirror is a mechanical oscillator, and the intracavity field measures its position. Standard interferometric readout hits the SQL of §10.1 because photon shot noise (imprecision) and radiation-pressure back-action (disturbance) are conjugate — the product is fixed. *Back-action-evading* (BAE) measurements — variational readout, speed-meter configurations, two-tone probing — are designed to measure one quadrature of the mechanical motion while dumping back-action into the other (Level A principle; design detail → D45/D25). The engineering summary for D41: QND schemes are the general form of the §10.1 trade — instead of accepting the SQL product, restructure the measurement so back-action lands in an unobserved quadrature. Every QND scheme is, at root, a *calibration of what is not measured* — the same epistemic move as Parts 6–8's controls and blind analyses, pushed to the quantum limit.

The boundary is explicit: the foundations — what QND implies about wavefunction collapse, contextuality, and the interpretation of measurement — belong to D25 and the philosophy literature [D41-B66, B67]. D41 owns only the engineering: coupling strengths, noise budgets, and the demonstration that a measurement can be nondemolition in practice (Level A demonstrations exist in cavity QED and optomechanics).

## 10.3 SNSPD and TES detector physics: superconducting gap detection, energy resolution, array multiplexing

Two superconducting detector families sit at the quantum/cryogenic frontier — the transition-edge sensor (TES) [D41-B26] and the superconducting nanowire single-photon detector (SNSPD) [D41-B27, B28]. Both operate far below their materials' critical temperatures and exploit the sharp superconducting-to-normal transition as a gain mechanism — the same "exploit a phase transition" logic as the gas detector's avalanche (§5.5) or the semiconductor's depletion region (§5.4), pushed to millikelvin temperatures.

**TES physics.** A TES is a superconducting thin film biased in its superconducting transition — a steep resistance-vs-temperature curve where a tiny temperature rise produces a large resistance change (Level A physics). A photon (or particle) deposits energy E in the film plus its substrate; the resulting temperature rise ΔT = E/C (C = heat capacity) is measured via the resistance change through a SQUID-readout circuit. The defining design choice is *electrothermal feedback* (ETF): the voltage bias makes Joule heating decrease as resistance rises, creating a strong negative feedback that holds the film at a fixed operating point and speeds the response — Irwin's 1995 paper [D41-B26] established this as the enabling principle (Level A). The energy resolution follows from the thermodynamics: the fundamental limit is ΔE ≈ 2.355·√(4k_BT²C/α) where α is the transition steepness — in practice, optimized TES microcalorimeters reach ΔE ~ 2–5 eV at optical/UV photon energies and ~0.1–1 keV at X-ray energies depending on C and T (Level B typical-class; per-device variation large). The *physics* content: the TES is a precision thermometer first and a particle detector second — its energy resolution is the thermometer's temperature resolution divided by the signal-to-noise of the thermal pulse.

**SNSPD physics.** An SNSPD is a sub-micron superconducting nanowire (NbN, NbTiN, or WSi — Level B typical materials) biased just below its critical current I_c. An absorbed photon (or particle) creates a hotspot that locally exceeds the critical current density, nucleating a resistive region that grows and produces a detectable voltage pulse across the wire (Level A physics; first demonstration Gol'tsman et al. 2001 [D41-B27]; comprehensive review Natarajan et al. 2012 [D41-B28]). The performance figures that matter: system detection efficiency >90% at telecom wavelengths for state-of-the-art devices, timing jitter ~30–100 ps, and dark-count rates below ~1 Hz for good devices — all Level B typical-class figures that improve yearly (the field is fast-moving; verify against [D41-B28] and current literature at Part-15 stage). The physics is *threshold-like*: the nanowire either detects (hotspot nucleates) or doesn't — there is no proportional energy measurement, only detection efficiency vs wavelength and timing. This is a fundamentally different detector class from the TES: SNSPD is a *click* detector (digital, fast, low-noise), TES is an *energy* detector (analog, slower, spectroscopic) — the two are complementary rather than competitive.

**Array multiplexing — the engineering that makes them scale.** Both technologies face the same problem: you cannot run 100,000 cryogenic detectors each with its own coaxial cable into a millikelvin stage. The solution is *multiplexing* — combining many detector channels onto few readout lines. Two dominant schemes: (1) *microwave SQUID multiplexing* (μMUX) — each TES is coupled to a unique RF SQUID tuned to a distinct resonant frequency in the 4–8 GHz band; a single microwave feedline carries all channels, each addressable by its frequency (Level A architecture; used in current-generation CMB and X-ray instruments). (2) *Kinetic inductance detectors* (KIDs) — a related technology where the superconducting film's kinetic inductance is the sensing element itself; photon absorption changes the Cooper-pair density, shifting the resonator frequency — inherently multiplexable since each pixel is a distinct LC resonator on a shared feedline (Level B typical-class; KIDs are a distinct but related detector class). The engineering summary: cryogenic detectors scale not by adding cables but by adding *frequency channels* — the same frequency-division-multiplexing principle as §5.1's analog multiplexing, pushed to GHz and millikelvin. This is why §10.3 is in Part 10 rather than Part 5: the single-device physics was covered in Part 7 §7.8 (superconducting detectors), but the *array-scale* engineering — multiplexing, yield, crosstalk, readout bandwidth — is an advanced topic requiring Part 5–8 knowledge as prerequisite.

**Worked Example 10.1 (§10.3): TES baseline energy resolution.** A TES microcalorimeter with heat capacity C = 1 pJ/K (typical for a sub-mm² TES + substrate; Level B typical-class) operated at T = 50 mK with transition steepness α = 100 and electrothermal feedback (ETF) — the fundamental resolution is ΔE ≈ 2.355·√(4k_BT²C) (the α factor improves bandwidth more than the ultimate noise floor in the strong-feedback limit; Level B typical-class approximation). Compute: k_B T² C = (1.38×10⁻²³ J/K)(0.05 K)²(1×10⁻¹² J/K) = 3.45×10⁻³⁸ J²; ×4 = 1.38×10⁻³⁷ J²; √ = 3.72×10⁻¹⁹ J; ×2.355 = 8.76×10⁻¹⁹ J = 5.5 eV (divide by 1.602×10⁻¹⁹ J/eV). *Unit check:* J → eV ✓. This ~5.5 eV figure is the *ideal* photon-noise-limited floor for this C and T — real TES devices at this scale measure ~2–10 eV depending on design (Level B typical-class), confirming the order of magnitude. The lesson mirrors Part 5's photostatistics (§5.6): the resolution is set by the *smallest energy quantum the thermometer can resolve* — here k_BT²C rather than photon statistics — and improving it requires lower T or smaller C, both bounded by the cryogenic and fabrication realities of §8.13.

**Figure 10.1 described** — the TES pulse shape and noise budget: a TES current pulse (through the SQUID readout) shows the characteristic fast-riser/slow-decay thermal pulse from a photon absorption; the figure annotates the three noise contributions — thermal fluctuation noise (∝√(k_BT²C)), SQUID amplifier noise, and readout bandwidth noise — and marks the energy-resolution floor where they sum in quadrature. This figure appears in §10.3; it is the cryogenic analog of the §8.15 signal-chain noise budget, with Johnson noise replaced by thermal-fluctuation noise.

## 10.4 Large-scale DAQ systems: ATLAS/CMS/LHCb/ALICE architectures, High-Luminosity LHC upgrades, data rates to exabyte scale

The data-acquisition systems of the four LHC general-purpose experiments are the largest measurement instruments ever built — and Part 10 must describe them because they represent the *scaling limit* of everything Parts 5–8 taught. Each experiment faces the same problem at different scales: ~40 MHz bunch-crossing rate, ~10⁹–10¹⁰ collisions per second, and only ~10⁻⁴ of events can be recorded. The DAQ must therefore be a *real-time selection machine* — the trigger hierarchy of §8.10 pushed to an industrial scale.

**The architecture pattern.** All four experiments share a layered DAQ structure: (1) *front-end electronics* at the detector — custom ASICs that amplify, shape, and digitize signals at the front-end (the Part-8 §8.15–8.16 signal chain compressed into radiation-hardened silicon); (2) *readout drivers* that buffer and format data; (3) the *trigger system* — a multi-level hierarchy where Level-0/Level-1 triggers run on FPGA/ASIC hardware with fixed latency (~2.5 μs for ATLAS/CMS L1), progressively selecting ~1 kHz of interesting events; (4) the *high-level trigger* (HLT) farm — thousands of CPU cores running full reconstruction on selected events, reducing to ~1 kHz stored rate; (5) the *event-building and storage* system that assembles data fragments into complete events and writes petabytes per year to tape (Level A architecture; per-experiment details Level B typical-class). The ATLAS and CMS DAQs process ~40 TB/s of raw detector data in real time — the most demanding real-time data-reduction problem in physics (Level B typical-class aggregate figure; verify against experiment TDRs → Part-15).

**The HL-LHC upgrade — the next scaling step.** The High-Luminosity LHC (HL-LHC, ~2029–2030) will increase instantaneous luminosity by ~5× to ~5×10³⁴ cm⁻²s⁻¹, with ~200 pileup events per crossing (vs ~50–60 at Run 2; Level B typical-class). The DAQ implications are severe: the trigger must become *smarter* — higher-bandwidth front-ends, more FPGA resources, and a shift toward real-time reconstruction at the trigger level (§10.5–10.6). The upgrade replaces many detector subsystems with higher-granularity, faster versions (new trackers, new calorimeters) — a full-scale detector replacement driven by the data-rate requirement, not physics motivation alone. This is the engineering lesson: *the DAQ architecture constrains the detector design*, not the other way around — you cannot build a detector whose data the DAQ cannot handle.

**The data-volume scale.** The LHC experiments record ~petabytes per year each (Level B typical-class; cumulative archives reach tens of PB). The "exabyte scale" in the TOC refers to the *raw* data rate before trigger rejection — ~40 TB/s × ~10⁷ s/yr ≈ 10⁷ TB ≈ 10 EB/yr raw, of which ~0.01% survives trigger+HLT selection. This is the §6.5 rare-event statistics pushed to an extreme: the trigger is a *massively parallel hypothesis test*, and its efficiency must itself be measured and corrected — the same calibration problem as §8.10's trigger efficiency measurement, at 10⁹ events/s.

**The common lesson.** Large-scale DAQ is Part 8's signal chain and trigger hierarchy at industrial scale: same ASICs, same FPGA pipelines, same HLT farm — but with the constraints of radiation hardness (§10.7), fixed latency, and 10⁴× higher rates. The experiment-specific TDRs and upgrade documents are named-without-keys → Part-15; the detector texts [D41-B29–B38] supply the component physics.

## 10.5 Triggerless/streaming DAQ architectures and real-time analysis

The trigger hierarchy of §10.4 is a *lossy* architecture: the Level-0/1 trigger makes irreversible decisions in ~microseconds, discarding 99.99% of data before anyone can inspect it. The *triggerless* alternative — pioneered by the ALICE O² system and the LHCb Upgrade — abandons the hardware trigger entirely and streams *all* detector data to a compute farm, where reconstruction happens in software on the full event rate (Level A architecture; specific implementations Level B). The trade is stark: triggerless DAQ needs ~10–100× more bandwidth and compute but eliminates trigger bias — every event is reconstructed, so there is no trigger-efficiency correction to measure (§8.10's systematic disappears).

The physics motivation is real: the LHCb Upgrade (Run 3, ~2022) processes ~30–40 Tb/s of raw data through its Allen framework — a GPU-accelerated reconstruction pipeline that achieves ~1 MHz event throughput in software, replacing the hardware trigger with a *software-only* trigger running full event reconstruction (Level A architecture; specific throughput figures Level B typical-class). The ALICE O² system similarly streams continuous TPC data (~3.5 TB/s for central Pb–Pb) to a farm of ~2000 EPN nodes. The enabling technologies are the same ones Parts 5–8 covered — fast ADCs, FPGA preprocessing, GPU/CPU compute — pushed to their limits.

The *real-time analysis* extension goes further: instead of recording all data and analyzing later, the DAQ performs the physics analysis *in the data stream* — filtering, calibrating, and even publishing results in near-real-time. The CERN neutrino and dark-matter experiments use this for monitoring; some triggerless systems support *online physics* — the analysis runs during data taking, not after. This is Part 6's blind-analysis protocol (§6.7) inverted: in a streaming system, the analysis is *always* running, so blinding must be implemented as a *software flag* rather than a physical barrier — a subtle methodological point worth noting.

The boundary: specific DAQ implementations (Allen framework, O², ATLAS Phase-II DAQ) are named-without-keys → Part-15; the method is here: triggerless DAQ trades bandwidth for bias-freedom, and real-time analysis trades latency for immediacy — both are engineering responses to the same §6.5 statistics problem (too much data, too little signal).

## 10.6 Machine-learning-augmented triggering and real-time reconstruction (methods → D42)

The trigger systems of §10.4–10.5 are, at their core, *classification machines*: given a detector response pattern, decide "interesting" vs "background" in fixed latency. This is precisely the structure machine learning excels at — and Part 10's treatment is methodological rather than algorithmic, because the ML methods themselves are D42 territory.

**The physics framing.** A trigger is a *hypothesis test*: H₀ = background process, H₁ = signal process. The classical approach (Part 6 §6.4) uses hand-crafted features — track multiplicity, calorimeter energy sums, muon counts — and cuts tuned on simulation. ML replaces the hand-crafted features with *learned representations*: neural networks trained on simulated or calibration data learn the discriminating patterns directly from raw detector inputs (Level A method; specific architectures Level B). The advantage is twofold: (1) *sensitivity* — ML triggers can achieve better signal/background separation than cut-based triggers at the same efficiency, because they exploit correlations across detector subsystems that manual cuts miss; (2) *flexibility* — retraining a network is faster than redesigning a cut-based trigger, critical for the evolving HL-LHC environment.

**The engineering constraints.** ML at the trigger level must satisfy the same constraints as any trigger: fixed latency (~μs for Level-0, ~10 ms for HLT), radiation-hard hardware, and — critically — *interpretability*. A neural network that says "this event is interesting" without explanation is a black box; the trigger's efficiency must be measurable and correctable (§8.10), which requires understanding *why* events pass. Current solutions use *explainable AI* techniques — attention maps, feature importance, surrogate models — to audit trigger decisions (Level B current practice; the audit methodology → D42). The deeper issue is *domain shift*: a network trained on simulation must generalize to real data, and the difference between simulation and reality is exactly the systematic-error problem of Part 6 — the trigger's "simulation-to-data" correction is a calibration problem in disguise.

**The boundary discipline.** The ML algorithms — architectures, training procedures, optimization — are D42. What Part 10 owns is the *measurement consequence*: how ML changes the trigger's error budget (a learned trigger has different efficiency-vs-background trade-offs than a cut-based one), the new systematics it introduces (simulation dependence, adversarial vulnerabilities), and the verification protocols needed to trust it. The key insight is that ML-augmented triggering is not a new physics technique but a *new implementation of the same hypothesis test* — the measurand (signal significance) and the statistics (Part 6) are unchanged; only the decision boundary moves from hand-tuned cuts to learned boundaries.

## 10.7 Radiation damage and detector lifetime engineering: NIEL scaling, annealing schedules, replacement strategies

Part 7 §7.9 introduced radiation damage at the physics level — displacement damage, ionization dose, and their effects on detector performance. §10.7 is the *engineering* level: how to predict, mitigate, and manage detector degradation over a 10–20 year experimental lifetime.

**The damage model.** Hadron-induced displacement damage is quantified by *non-ionizing energy loss* (NIEL) — the energy deposited into lattice displacements rather than ionization. The NIEL scaling hypothesis states that damage effects scale with NIEL regardless of particle type or energy — a silicon sensor's leakage current increase, for example, is proportional to the NIEL fluence, not the raw particle fluence (Level A physics framework; specific NIEL values Level B/C typical-class — NIST/ASTM compilations named-without-keys → Part-15). This is the *damage-equivalent* concept: a 1 MeV neutron and a 100 MeV pion produce the same damage per unit NIEL, so the radiation environment can be characterized by a single NIEL fluence number. The practical consequence: detector lifetime is predicted by integrating the expected NIEL fluence over the experiment's running schedule and comparing to the damage tolerance of each component.

**The degradation mechanisms.** Different detector types degrade differently: (1) *silicon sensors* — displacement damage increases leakage current (∝ fluence), changes the effective doping concentration (type inversion after ~10¹³–10¹⁴ n_eq/cm² for typical silicon; Level B typical-class), and reduces charge collection efficiency; (2) *scintillators* — radiation creates color centers that absorb scintillation light, reducing light yield (Level B typical-class; dose-dependent); (3) *optical components* — fibers, connectors, and PMTs degrade under radiation (Level B); (4) *electronics* — ASICs and FPGAs suffer both TID (threshold shifts) and displacement damage (Level B). The engineering response is *component-specific*: each detector subsystem has a different damage tolerance and a different mitigation strategy.

**Mitigation strategies.** The toolkit includes: (1) *annealing* — warming irradiated silicon to ~60–80°C for hours can partially reverse displacement damage (the RD50 collaboration's work; named-without-keys → Part-15); (2) *operational optimization* — running at lower temperature reduces leakage current noise, higher bias voltage compensates for trapping; (3) *replacement planning* — innermost detector layers (highest fluence) are designed for periodic replacement during technical stops; (4) *rad-hard design* — using radiation-tolerant materials, redundant circuits, and error-correcting codes from the start. The HL-LHC upgrades are the canonical example: the entire inner tracker is being replaced because the existing detectors cannot survive the increased fluence — a planned, budgeted replacement driven by §10.7's damage model (Level A program; details Level B).

**The lifetime equation.** Detector lifetime is not a single number but a *performance-degradation curve*: each component has a damage tolerance (fluence at which performance drops below spec), the environment provides a damage rate (NIEL fluence/year), and the component is replaced or the experiment ends when cumulative damage reaches tolerance. The engineering skill is *predicting the curve accurately enough* to schedule replacements and budget spares — a problem that combines §10.7's physics with Part 6's uncertainty propagation (the damage-tolerance uncertainty dominates the replacement-timing uncertainty).

## 10.8 Precision timing: picosecond timing detectors, LGADs, 4D tracking

The timing resolution of a detector has become a physics measurand in its own right — not just for triggering (§8.10) but for *vertex separation*, *time-of-flight particle ID*, and *pileup mitigation*. §10.8 covers the detector technologies that push timing into the picosecond regime.

**The physics of timing resolution.** The intrinsic timing resolution of any detector is set by the *time walk* and *jitter* mechanisms of §7.6, but the ultimate limit is the *signal rise time* and *noise*: σ_t ≈ σ_V/(dV/dt) where σ_V is the voltage noise and dV/dt is the signal slew rate (Level A physics). To improve timing, you need faster signals (shorter rise times) and/or lower noise — both bounded by the detector physics. Conventional silicon sensors have ~10–20 ns rise times; the breakthrough technologies of §10.8 are designed specifically to beat this limit.

**LGADs — Low-Gain Avalanche Detectors.** LGADs are silicon sensors with a thin (~1–2 μm) gain layer that provides moderate internal amplification (~10–50×) with fast response — the gain layer creates a localized high-field region where charge carriers multiply, producing a fast, large signal before the slower bulk charge collection (Level A physics; Level B typical-class parameters). The result: timing resolution ~30–50 ps for minimum-ionizing particles — an order of magnitude better than conventional silicon (~300–500 ps) and fast enough for 4D tracking (Level B typical-class). The physics trade-off: the gain layer adds noise and radiation sensitivity, and the gain must be stable over the detector lifetime (§10.7 interaction). LGADs are the technology of choice for the HL-LHC inner trackers and for precision-TOF systems — the literature is named-without-keys → Part-15.

**4D tracking — space + time.** Traditional tracking measures position (x, y, z) at each detector layer; *4D tracking* adds the time coordinate, using the picosecond timing to separate pileup vertices that are spatially overlapping but temporally distinct (Level A concept). At the HL-LHC's ~200 pileup events per crossing, spatial separation alone is insufficient — the 4D tracker uses LGAD timing to assign each track to a specific vertex in time, dramatically improving track-to-vertex association (Level B typical-class performance). This is a *new measurand*: time becomes a track parameter, not just a trigger input.

**Other picosecond technologies.** Beyond LGADs: (1) *thin silicon sensors* — reducing sensor thickness to ~50 μm shortens charge collection time (~1 ns vs ~10 ns), improving timing at the cost of signal size; (2) *3D silicon sensors* — electrodes penetrating the bulk reduce drift distance, improving both timing and radiation tolerance; (3) *micromegas and resistive Micromegas* — gaseous detectors with ~100 ps timing for specific applications; (4) *scintillator+SiPM timing* — fast scintillators (LYSO, plastic) with SiPM readout achieve ~100–300 ps for photons (Level B typical-class). Each technology trades timing against other performance metrics — energy resolution, radiation tolerance, cost — in the usual detector-design optimization.

**The boundary.** The detailed device physics of LGADs, 3D sensors, and picosecond ASICs is D44 (semiconductor devices) territory; Part 10 owns the *measurement consequence*: how timing resolution affects vertex resolution, TOF particle ID (§8.10), and pileup mitigation — the measurand-level impact of the detector technology.

## 10.9 Polarized beams and spin manipulation for experiments

Particle beams can carry *spin polarization* — an alignment of particle spins that makes the beam a *quantum-state probe* rather than just a particle source. §10.9 covers the experimental methods for producing, manipulating, and measuring polarized beams — the accelerator-physics detail is D45, but the *polarimetry* and *spin physics* of the measurement are here.

**Why polarization matters.** Many fundamental physics measurements require polarized beams: parity-violation experiments (measuring weak-interaction asymmetries), spin structure studies (how quark/gluon spin contributes to nucleon spin), and searches for electric dipole moments (EDMs — where a nonzero EDM would signal new physics beyond the Standard Model). A polarized beam converts the experiment from measuring *rates* to measuring *asymmetries* — the cross section depends on the spin state, and the spin-dependent asymmetry is the signal (Level A physics; specific experiments → D45).

**Polarimetry — measuring the polarization.** The beam polarization must itself be measured — a calibration problem. Techniques include: (1) *Møller scattering* — polarized electrons scatter off polarized atomic electrons; the scattering asymmetry is a known function of beam polarization, so measuring the asymmetry measures the polarization (Level A technique; analyzing power calibration → D45); (2) *Compton polarimetry* — polarized photons scatter off the beam; the Compton asymmetry measures polarization (Level A); (3) *elastic scattering* — polarized protons scatter off polarized targets; the analyzing power is calibrated on known reactions (Level A). The polarimeter is itself a detector (§10.4 DAQ, §10.8 timing) measuring an asymmetry — the same statistical machinery as Part 6, applied to spin-dependent cross sections.

**Spin manipulation.** Beams can be polarized at the source (photoemission guns for electrons, atomic beam sources for protons) or polarized in-flight (Stern–Gerlach-type separators, spin rotators). The spin precesses in magnetic fields (the *spin tune* — the number of spin precessions per orbit — is a key accelerator parameter; D45 detail). Siberian snakes — special magnet configurations that preserve polarization through depolarizing resonances — are the engineering solution for high-energy polarized beams (Level A concept; design → D45). The experimental consequence for D41: a polarized-beam experiment measures an *asymmetry* A = (N↑ − N↓)/(N↑ + N↓) — a ratio of counts that cancels many systematic errors (luminosity, detector efficiency) — the same "control variate" logic as §8.1's controls, applied to spin.

## 10.10 Rare-isotope beam facilities: ISOL vs in-flight, charge breeding, stopping

Rare-isotope beams — unstable nuclei far from stability — are produced at specialized facilities for nuclear-structure and astrophysics studies. §10.10 covers the production and manipulation methods at the conceptual level; facility design is D45.

**The two production methods.** (1) *ISOL* (Isotope Separation On-Line): a high-power proton beam hits a thick target, producing a wide variety of isotopes; the desired isotopes are *ionized, extracted, and mass-separated* — the ISOLDE facility at CERN is the canonical example. ISOL produces high-intensity beams of specific isotopes but is limited by the target's chemistry (some elements are hard to extract efficiently) and by the decay losses during extraction (Level A method; facility detail → D45). (2) *In-flight* (fragmentation): a high-energy heavy-ion beam hits a thin target, fragmenting into a broad spectrum of rare isotopes that are separated *in flight* by their magnetic rigidity — the NSCL/FRIB approach. In-flight produces shorter-lived isotopes (no time for chemistry) but lower intensity per isotope (Level A method; facility detail → D45).

**Charge breeding.** Rare isotopes are often produced in low charge states (1+ or 2+) that are inefficient for acceleration. *Charge breeding* uses an Electron Beam Ion Trap (EBIT) or Electron Cyclotron Resonance (ECR) ion source to strip electrons, producing higher charge states (e.g., 1+ → 10+) that can be efficiently accelerated (Level A method; facility detail → D45). This is a *charge-state manipulation* problem — the same ion-source physics as §8.7's ion sources, applied to rare isotopes.

**Stopping and reacceleration.** For experiments requiring low-energy beams (nuclear spectroscopy, decay studies), the rare isotopes must be *stopped* — slowed to rest in a gas cell or catcher — then reaccelerated or studied in-situ. Stopping efficiency depends on the ion's energy, charge state, and the stopper material — a range/energy-loss problem (§5.3, B75 SRIM). The stopped ions can then be *re-accelerated* as a low-energy beam or studied via decay spectroscopy — a two-step production that trades intensity for beam quality (Level A method; facility detail → D45).

## 10.11 Neutron detection: ³He alternatives (B-10, Li-6, scintillators), neutron imaging, time-of-flight spectroscopy

Neutrons are neutral, massive, and weakly interacting — the hardest particle to detect directly. §10.11 covers the detection methods, with special emphasis on the ³He shortage and its alternatives.

**The ³He problem.** The workhorse neutron detector is the ³He proportional counter: ³He(n,p)³H has a huge thermal-neutron cross section (~5333 barns at 0.025 eV — Level A nuclear data), and the reaction products are easily detected. But ³He is rare — a byproduct of tritium decay in nuclear weapons stockpiles — and the supply has collapsed since the Cold War ended. This is a *materials-science-driven detector crisis*: the physics is fine, the feedstock is gone (Level A problem; alternatives → this section).

**Alternative neutron detectors.** The replacements exploit other neutron-capture reactions: (1) *¹⁰B-based* — ¹⁰B(n,α)⁷Li has a large thermal cross section (~3840 barns; Level A nuclear data); boron-lined proportional counters or boron-doped scintillators detect the α particle. The challenge: the α has short range, so the boron must be in intimate contact with the sensitive volume — typically a ¹⁰B₄C coating on the proportional-counter wall or boron-loaded plastic scintillator (Level B typical-class); (2) *⁶Li-based* — ⁶Li(n,α)³H has a smaller cross section (~940 barns) but produces two detectable particles; Li-6-loaded glass scintillators and LiF/ZnS(Ag) phosphors are used (Level A cross section; Level B implementations); (3) *scintillator-based* — organic scintillators (stilbene, p-terphenyl) detect fast neutrons via proton recoil; the recoil-proton light output is quenched relative to electrons (Birks' law, B79), requiring pulse-shape discrimination to separate neutron events from γ background (§10.12 PSD) (Level A physics); (4) *fission detectors* — ²³⁵U or ²³⁹Pu fission fragments are detected in ionization chambers or solid-state detectors for high-flux environments (Level B typical-class).

**Neutron imaging.** Neutron imaging (radiography) uses the neutron's penetration and scattering properties to image objects — the same principle as X-ray imaging but with different contrast mechanisms (Level A concept). Applications include fuel-cell inspection, cultural heritage, and materials science — the detector is typically a position-sensitive scintillator or proportional counter behind the object (Level B typical-class).

**Time-of-flight spectroscopy.** Neutron TOF spectroscopy measures neutron energy by timing the flight over a known distance: E_n = ½m_n(L/t)² (Level A physics). The energy resolution is σ_E/E ≈ 2σ_t/t — timing resolution translates directly to energy resolution. For MeV-scale neutrons over ~1 m flight paths, ~1 ns timing gives ~2–5% energy resolution (Level B typical-class). This is the same TOF principle as §8.10, applied to neutrons — and it connects to the rare-isotope facilities of §10.10, where neutron TOF is used for nuclear-structure studies.

**Worked Example 10.2 (§10.11): ³He tube detection efficiency.** A ³He proportional counter at 4 atm pressure, 10 cm diameter, 50 cm length. Thermal-neutron (0.025 eV) capture cross section σ = 5333 barns = 5.333×10⁻²⁵ m² (Level A nuclear data). Gas number density at 4 atm, 300 K: n = P/(k_BT) = (4×101325 Pa)/(1.38×10⁻²³ J/K × 300 K) = 9.79×10²⁵ m⁻³. For a neutron crossing the tube diameter (10 cm path length), the interaction probability ε = 1 − exp(−nσL) = 1 − exp(−9.79×10²⁵ × 5.333×10⁻²⁵ × 0.10) = 1 − exp(−5.22) = 1 − 0.0054 = **99.5%**. *Unit check:* n [m⁻³] × σ [m²] × L [m] = dimensionless → probability ✓. This near-unity efficiency is why ³He tubes dominated — and why their shortage is a crisis: no alternative matches this combination of efficiency, cost, and simplicity. The ¹⁰B alternative achieves ~similar efficiency only with much thicker coatings or higher pressure, and at higher cost per unit area (Level B typical-class).

## 10.12 Low-background techniques: material screening, underground labs, pulse-shape discrimination, active vetoes

The final frontier of experimental physics is the *search for rare events* — dark matter, neutrinoless double-beta decay, rare nuclear decays — where the signal rate is so low that *background* is the dominant challenge. §10.12 covers the techniques that push background rates to their absolute minimum.

**The background problem.** A rare-event search might look for ~1 event per ton-year — meaning the detector must have a background rate below ~10⁻⁵ events/kg/day. Every source of background must be identified and suppressed: cosmic rays, natural radioactivity (U, Th, K in detector materials), environmental γ rays, neutrons, and even the detector's own electronics noise (Level A problem; specific experiments → D40/D45 boundary). The techniques below are the standard toolkit.

**Material screening.** The first line of defense is *material purity*: every component must be assayed for radioactive contamination before use. Techniques include: (1) *low-background HPGe counting* — the same HPGe detectors of §9.1 used underground to count U/Th/K in materials with sensitivities ~μBq/kg (Level B typical-class); (2) *ICP-MS* (inductively coupled plasma mass spectrometry) for bulk elemental analysis; (3) *radon emanation measurements* — materials that emanate ²²²Rn are rejected or coated (Level B). The screening is itself a measurement problem — the assay's sensitivity determines the achievable background floor, and the assay chain is a calibration problem (§8.4) applied to materials rather than instruments.

**Underground laboratories.** Cosmic-ray muons are the dominant background for surface experiments — ~1 muon/cm²/min at sea level (Level A). Going underground reduces this by orders of magnitude: each ~1000 m of rock overburden (≈3600 m water equivalent) reduces muon flux by ~10× (Level B typical-class; the exact attenuation depends on rock composition). The world's deepest facilities — SNOLAB (~2 km, ~6.7 km.w.e.), Jinping (~2.4 km), and the planned DUSEL — achieve muon fluxes ~10⁻⁸–10⁻⁹ of surface (Level B typical-class; facility specifics named-without-keys → Part-15). The underground lab is itself an instrument: its rock overburden, ventilation (to control radon), and water shielding are all part of the measurement system.

**Pulse-shape discrimination (PSD).** Different particles produce different pulse shapes in the same detector: nuclear recoils (WIMPs, neutrons) vs electron recoils (γ, β) have different scintillation or ionization time profiles (Level A physics). PSD exploits this: by analyzing the pulse shape — typically the ratio of prompt to delayed light, or the rise-time vs amplitude — events can be classified as signal-like or background-like with high efficiency (Level B typical-class rejection factors ~10²–10⁶ depending on detector). This is a *pattern-recognition* problem — the same hypothesis-testing structure as §10.6's ML triggers, but for pulse shapes rather than event topologies. The method detail (specific PSD algorithms) is D42; the physics (why pulses differ) is Part 7 §7.6 timing + §5.6 scintillation.

**Active vetoes.** The most powerful background suppression is *active rejection*: surround the target detector with an outer "veto" detector that tags incoming background particles before they reach the target. A muon veto — plastic scintillator panels or water Cherenkov detectors — detects cosmic-ray muons and rejects any target event coincident with a veto hit (Level A technique). This is the same *coincidence* logic as §7.5's timing, inverted: instead of requiring coincidence for signal, *reject* events with veto coincidence. The veto efficiency must itself be measured — a veto that misses 1% of muons leaves 1% of muon-induced background — a calibration problem in the §8.10 sense.

**The combined technique.** A modern rare-event experiment combines all four: underground location (reduce muons), pure materials (reduce internal radioactivity), PSD (reject remaining γ/electron backgrounds), and active vetoes (tag residual cosmic rays). The result is a *background budget* — every residual background source is quantified, and the total must be below the expected signal rate. This is Part 6's error budget pushed to its extreme: the "systematic uncertainty" is the *irreducible background*, and the experiment's sensitivity is set by √N_background — the same statistics, applied to the rarest events in physics.

**Figure 10.2 described** — the layered low-background detector: a cross-section showing the onion-like structure — innermost target detector (e.g., liquid xenon TPC or HPGe crystal), surrounded by passive shielding (lead, copper), then active veto detectors (scintillator panels, water Cherenkov), then the cavern rock. The figure annotates each layer's background-reduction mechanism: rock (muon attenuation ~10×/km.w.e.), lead (γ attenuation), scintillator veto (muon tagging), and the target's own PSD (internal discrimination). This figure appears in §10.12.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D41
INSTALLMENT:            12
DATE:                   2026-11-24
PARTS COVERED:          Part 10 §§10.1–10.12 — PART 10 COMPLETE (Advanced &
                        Specialized Topics: quantum-limited measurement,
                        QND schemes, SNSPD/TES physics + multiplexing,
                        large-scale DAQ ATLAS/CMS/LHCb/ALICE + HL-LHC,
                        triggerless/streaming DAQ, ML-augmented triggering,
                        radiation-damage engineering, precision timing/
                        LGADs/4D tracking, polarized beams/spin, rare-isotope
                        facilities, neutron detection + ³He alternatives +
                        imaging + ToF, low-background techniques)
VERSION:                2.0 (continuing series)
ACTUAL WORDS (this file, wc -w): 7,255
EVIDENCE LEVELS:        A — SQL/zero-point position uncertainty, QND
                        dispersive-coupling structure, TES ETF principle +
                        ΔE≈2.355√(4k_BT²C) relation, SNSPD hotspot mechanism +
                        first demonstration [B27], LHC DAQ layered architecture,
                        triggerless/streaming architecture (LHCb Run-3, ALICE
                        O²), NIEL scaling framework, LGAD gain-layer concept,
                        polarimetry asymmetry techniques, ISOL/in-flight
                        production methods, ³He(n,p) cross section 5333 b +
                        ¹⁰B(n,α) ~3840 b + ⁶Li(n,α) ~940 b, neutron TOF
                        E=½mv², muon attenuation ~10×/km.w.e., PSD principle,
                        active-veto coincidence logic; B — typical parameters
                        (TES ΔE 2–10 eV, SNSPD efficiency >90%/jitter 30–100
                        ps/DCR <1 Hz, LHC ~40 TB/s raw, HL-LHC ~200 pileup,
                        LGAD ~30–50 ps, 4D tracking, μMUX 4–8 GHz, KID
                        multiplexing, rad-hard ASICs, SNOLAB/Jinping depths,
                        PSD rejection 10²–10⁶, muon flux ~1/cm²/min sea level);
                        C — metrology-GDP (carried, contested), specific
                        facility parameters, KID/μMUX detailed performance;
                        D — none asserted; E — none asserted.
CITATIONS USED:         [D41-B23–B28, B29–B38, B41, B52–B59, B62, B66–B68,
                        B69, B70, B75, B76, B79] — all keys exist in
                        plan/BIBLIOGRAPHY.md. B24 remains flagged-not-cited.
                        Standards without keys named-uncited: IEC 62244-class
                        portal monitors, ISO/IEC 17025, ISO 14644, IAEA
                        safeguards agreements/protocols, ECSS/NASA-STD space
                        qualification, Kibble-balance papers (NIST-4/BIPM),
                        LGAD/3D-sensor papers (target — now flagged),
                        Lounasmaa cryogenics, NIST/ASTM NIEL compilations,
                        ASTM E595 outgassing, RD50 annealing papers,
                        LHCb/Belle blind-analysis protocols, accelerator
                        beam-dynamics texts (D45), cavity-QED/optomechanics
                        literature (D25), ML-trigger papers (D42),
                        underground-lab specific documents, rare-isotope
                        facility TDRs (FRIB/ISOLDE/NSCL), neutron-detector
                        ³He-alternative papers (B-10/Li-6/scintillator),
                        dark-matter experiment TDRs (D40 boundary).
WORKED EXAMPLES:        §10.3 — TES baseline energy resolution: C=1 pJ/K,
                        T=50 mK, α=100 → ΔE≈5.5 eV (unit-checked J→eV,
                        Level B typical-class); §10.11 — ³He tube efficiency:
                        4 atm, 10 cm path, σ=5333 b → ε≈99.5% (unit-checked
                        nσL dimensionless, Level A cross section + Level B
                        geometry).
FIGURES DESCRIBED:      Figure 10.1 — TES pulse shape + noise budget
                        (thermal fluctuation, SQUID, readout) with ΔE floor;
                        Figure 10.2 — layered low-background detector
                        (target/lead/scintillator-veto/rock) with per-layer
                        background-reduction annotations.
NEW GAPS (Part-15 list): cavity-QED/optomechanics/QND literature (D25
                        boundary); LGAD/3D-sensor papers (carried, now
                        explicitly needed); ML-trigger/ML-DAQ papers (D42
                        boundary); accelerator facility TDRs FRIB/ISOLDE/
                        NSCL + polarized-beam facility docs (D45); LHC/HL-LHC
                        experiment TDRs + DAQ upgrade documents (ATLAS/CMS/
                        LHCb/ALICE Phase-II); Allen framework + O2 DAQ papers;
                        NIST/ASTM NIEL compilations (carried); RD50 annealing
                        papers (carried); ³He-alternative neutron detector
                        papers (B-10/Li-6/scintillator/fission); underground
                        lab facility documents (SNOLAB/Jinping/DUSEL);
                        dark-matter experiment TDRs (D40 boundary); IEC 62244
                        (carried); ISO/IEC 17025 (carried); ISO 14644
                        (carried); IAEA safeguards (carried); ECSS/NASA-STD
                        (carried); Kibble papers (carried); Lounasmaa
                        (carried); medical-physics protocols (carried);
                        metrology-GDP literature (carried).
ERRORS FOUND:           none; arithmetic double-checked (TES: k_BT²C =
                        1.38e-23×0.0025×1e-12 = 3.45e-38 J²; ×4=1.38e-37;
                        √=3.72e-19 J; ×2.355=8.76e-19 J; /1.602e-19=5.47 eV;
                        ³He: n=4×101325/(1.38e-23×300)=9.79e25 m⁻³;
                        nσL=9.79e25×5.333e-25×0.10=5.22; 1-e^-5.22=0.995).
CARRIED FORWARD:        Part 7 prose ~5,850 w under allocation (unchanged);
                        Part 8 spanned two installments; Part 9 allocated
                        ~5,000 w actual ~7,500 w; Part 10 allocated ~5,500 w
                        actual ~7,250 w — same drift pattern as Parts 5–9;
                        all named-but-uncited items from Inst-01–11 unchanged
                        plus new Part-10 gaps; B24 still uncited.
EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-13.md covering Part 11
                        (per TOC §Part 11 — Comparative & Synthesis chapter).
                        Estimated small (~1,500 w allocated). Then Parts
                        12–15 remain: Part 12 Open Problems, Part 13 Reference
                        Archive, Part 14 (per TOC), Part 15 Bibliography/
                        citation-gap closure (must address ALL carried
                        named-without-keys from Inst-01–12 + verify B24
                        pagination or permanently flag). Keep B24 uncited
                        unless pagination verified; keep named-but-uncited
                        list current; update TOC_AND_ALLOCATION ACTUAL
                        MAPPING note (Inst-12 = Part 10 §§10.1–10.12, PART 10
                        COMPLETE).
```

---

*End of Installment 12. Part 10 (§§10.1–10.12) COMPLETE. Cumulative treatise prose recorded in 00_metadata.json.*
