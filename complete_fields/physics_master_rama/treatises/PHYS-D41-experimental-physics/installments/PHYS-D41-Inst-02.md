---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,973 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 (of 11 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, calculus, elementary probability;"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,973 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of 11 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, calculus, elementary probability;
                        metrology fundamentals (D04); statistics literacy (developed in Part 4)
PRIMARY SUBJECTS:       Measurement theory, detectors, sources and beams, cryogenics,
                        vacuum, signal processing, statistics of experiments, metrology
RELATED DOMAINS:        PHYS-D04, PHYS-D05, PHYS-D06, PHYS-D07, PHYS-D09, PHYS-D11,
                        PHYS-D12, PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20,
                        PHYS-D21, PHYS-D22, PHYS-D23, PHYS-D24, PHYS-D25, PHYS-D26,
                        PHYS-D27, PHYS-D29, PHYS-D31, PHYS-D36, PHYS-D40, PHYS-D42,
                        PHYS-D43, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Probability theory, Fourier analysis, linear algebra,
                        error propagation (all developed in Part 4)
EXPERIMENTAL REQUIREMENTS: This is the experimental-methods treatise; domain
                        experiments are cited, not re-performed
PRIMARY SOURCES:        Bacon Novum Organum (1620); Boyle Sceptical Chymist (1661/1666);
                        Hooke Micrographia (1665); Galileo Discorsi (1638);
                        Newton Opticks (1704); Cavendish Phil. Trans. 88 (1798);
                        Joule Phil. Trans. 140 (1850); Michelson (1881);
                        Michelson & Morley Am. J. Sci. 34 (1887);
                        Becquerel CR 122 (1896); Rutherford Phil. Mag. 21 (1911);
                        Wilson Phil. Mag. 22 (1911); Geiger & Marsden Proc. Roy.
                        Soc. A 82 (1909); Geiger Ann. Phys. 24 (1908);
                        Millikan Phys. Rev. 2 (1913); Compton Phys. Rev. 21 (1923);
                        Cockcroft & Walton Proc. Roy. Soc. A 136 (1932);
                        Van de Graaff Phys. Rev. 38 (1931);
                        Lawrence & Livingston Phys. Rev. 40 (1932);
                        Frisch & Petry Nature 133 (1934);
                        Glaser Phys. Rev. 87/91 (1952/53);
                        Conversi et al. Phys. Rev. 95 (1954); Nygren LBL-11369 (1974);
                        Boyle & Smith BSTJ 49 (1970); Irwin Appl. Phys. Lett. 66 (1995);
                        Gol'tsman et al. Appl. Phys. Lett. 79 (2001);
                        Natarajan et al. Supercond. Sci. Technol. 25 (2012)
SECONDARY SOURCES:      Knoll Radiation Detection; Leo Techniques for Nuclear and
                        Particle Physics; Grupen & Shwartz Particle Detectors;
                        Taylor Error Analysis; Bevington & Robinson; JCGM GUM 100:2008;
                        JCGM VIM 200:2012; BIPM SI Brochure; NIST TN 1297;
                        Daston & Galison Objectivity; Galison Image and Logic;
                        Gooding/Pinch/Schaffer The Uses of Experiment
KNOWN LIMITATIONS:      Installments 3–11 pending; Parts 3b–15 incomplete;
                        silicon-microstrip primary source pagination unverified
                        (B24 flagged — not cited in this installment)
NEXT INSTALLMENT:       PHYS-D41-Inst-03.md (Part 3 Concepts Part B §§3.7–3.11 +
                        Part 4 Math Foundations)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.7–2.12 (early twentieth-century detection → controversies); Part 3 §§3.1–3.6 (Concepts Part A: measurement vocabulary, signal/noise, detector performance vocabulary, resolution, calibration, statistical concepts) · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Historical claims cite primary sources where available; interpretive claims are tagged by epistemic level. Numerical values are flagged (Level B/C/D) when they depend on data-reduction conventions or modern reinterpretation. The silicon-microstrip primary source [D41-B24] is deliberately not cited — its pagination is flagged in the bibliography and remains unverified.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)


![PHYS-D41 Experimental Physics: Photon counts per 50 ms bin (Poisson λ=8)](assets/plots/photon_stats.png) <!-- asset:PHYS-D41-photon_stats.png -->
## 2.7 Early twentieth-century detection: radioactivity, counting, and the visible track

The discovery of radioactivity in 1896 [D41-B10] created the experimental problem that would define the twentieth century's instrumentation: how to detect and count particles too small and too penetrating to be seen or weighed. Three families of instruments emerged, each exploiting a different physics mechanism, and together they constitute the birth of the modern detector.

**The ionization current and the electrometer.** Becquerel's discovery — uranium salts blackening photographic plates — was itself a detection problem: the "radiation" was inferred from its chemical effect, not observed directly. The first quantitative instrument for radioactivity was the *electrometer*, refined by Pierre and Marie Curie (1898–1902) into a device measuring the saturation current produced by ionization of air. The Curie electrometer — essentially a quartz-fiber or gold-leaf electroscope with calibrated sensitivity of order 10⁻¹² A (Level C; figures vary by design) — established the paradigm of *ionization as a measurable electrical current*: each α or β particle creates a trail of ion pairs, whose charge is collected on an electrode and integrated. This is the direct ancestor of the ionization chamber, the Geiger counter, and every gas detector to follow; the concept "detector current = charge × rate × collection efficiency" is already implicit in their work [D41-B29].

**The Geiger counter (1908–1913).** Hans Geiger's counter [D41-B14] — a gas-filled tube with a central wire at high voltage — made single-particle counting routine. The physics: a charged particle traversing the gas creates primary ionization; in a strong field near the wire the electrons undergo *Townsend avalanche multiplication*, producing a measurable current pulse per particle. The Geiger–Marsden scattering experiments of 1908–1913 [D41-B12] used the counter (in early versions, a scintillation screen plus microscope, later the counter itself) to count α particles scattered from thin metal foils through defined angles — the experiment that produced Rutherford's nuclear atom [D41-B11].

The methodological significance is twofold. First, *coincidence counting* — requiring simultaneous signals in two detectors to reject background — was developed in this program (Geiger and Bothe's coincidence method, 1924–1925) and remains the basis of all rare-event detection. Second, the Geiger counter introduced the *deadtime* problem: after each discharge the tube is insensitive for a recovery interval (~100–400 μs in Geiger mode), so at high rates the observed count rate saturates — the first systematic throughput limitation of a detector, treated formally in §3.3 below and in Part 4.

**The Wilson cloud chamber (1911–1913).** Charles Thomson Rees Wilson's chamber [D41-B13] — a volume of supersaturated water-vapor-laden air in which charged particles leave trails of micro-droplets — gave the experimenter something the counter could not: a *visible, permanent record of an individual particle's trajectory*. Wilson's 1911 paper describes condensation on ions produced by X-rays; by 1912 the chamber was being used with radioactive sources to photograph α and β tracks. The cloud chamber is the ancestor of every *tracking detector*: it converts the ionization trail into a macroscopic, photographable object. Its significance is not merely instrumental but epistemic — the photograph became *evidence*, an image that could be shown, archived, and argued over, a theme central to Galison's *Image and Logic* [D41-B62] and Daston & Galison's analysis of mechanical objectivity [D41-B61].

**The Millikan oil drop (1909–1913).** Robert Millikan's measurement of the elementary charge [D41-B15] is the paradigmatic example of *measurement as isolation*: rather than measuring a statistical aggregate, Millikan isolated a *single* oil droplet in a uniform electric field between capacitor plates, balanced gravity and electrostatic force, and measured the discrete steps by which its charge changed as it captured ions from the air. The result — e ≈ 1.602×10⁻¹⁹ C, constant to within the experimental precision of ~0.1% (Level B) — demonstrated the *quantization of charge* as a directly measured fact, not an inference. The experiment also displays the selection problem discussed in §2.12: Millikan discarded drops and readings he judged unreliable, a practice that, in modern hindsight, introduced a small bias (Level C/D; the quantitative assessment belongs to the historical literature).

**Compton's coincidence methods (1923 and after).** Arthur Compton's discovery of the wavelength shift in X-ray scattering [D41-B16] was followed by his use of *scattered-photon/ejected-electron coincidences* — requiring simultaneous detection of both products of the Compton process — to verify the two-body kinematics of the interaction. The coincidence method again proved decisive: the simultaneous occurrence of correlated signals is far stronger evidence for a causal process than either signal alone.

The common thread of §2.7: each instrument exploits a different *physical mechanism* to render a microscopic event macroscopic and countable — ionization current (electrometer), gas avalanche (counter), condensation trail (cloud chamber), force balance on an isolated droplet (oil drop), correlated dual signals (coincidence). The detector was becoming a *universal transducer*: one instrument class (ionization) could count α, β, γ (indirectly), and cosmic rays; one method (coincidence) could isolate specific processes from background. By 1925 the toolkit of radiation detection — current integration, counting, track imaging, charge quantization, coincidence — was essentially complete, and the accelerator era would supply the intense sources that made it indispensable.

## 2.8 The accelerator era begins: artificial sources of nuclear physics (1930–1934)

Before accelerators, nuclear physics depended on natural sources — radioactive decays with fixed energies and intensities. The accelerator changed the epistemic situation fundamentally: it let the experimenter *choose* the projectile energy, species, and intensity, converting the nucleus from an object of passive observation into one of controlled interrogation.

**The Van de Graaff generator (1931).** Robert Van de Graaff's electrostatic generator [D41-B18] — charge sprayed onto a moving insulating belt, deposited on a hollow electrode — achieved potentials of order 1–2 MV by 1931 and became the workhorse of low-energy nuclear physics for decades. Its significance is *simplicity and versatility*: any ion species could be accelerated to energies set by the terminal voltage, with excellent energy resolution. The tandem Van de Graaff (terminal in the middle, ions accelerated twice) extended the technique to heavier ions. Electrostatic machines remain in use for specialized applications (ion implantation, neutron generation, AMS).

**The Cockcroft–Walton generator (1932).** John Cockcroft and Ernest Walton's voltage multiplier [D41-B17] — a cascade of rectifier-capacitor stages multiplying an AC supply to hundreds of kilovolts — powered the first *artificial nuclear disintegration*: 0.7 MeV protons (later ~3.5 MeV) striking lithium produced α particles, observed with scintillation screens, demonstrating E = mc² mass-energy conversion in the laboratory (1932). The experiment is the canonical example of the *predict-then-verify* structure of modern experimental physics: the disintegration was predicted from Einstein's mass-energy relation before it was attempted, and the observed α energies confirmed it quantitatively.

**The cyclotron (1930–1932).** Ernest Lawrence's cyclotron [D41-B19] — ions spiraling in a uniform magnetic field while an oscillating electric field between two "dees" accelerates them on each crossing — achieved proton energies of several MeV by 1932, rising to ~100 MeV within a decade. The cyclotron's importance is not merely the energy record but the *principle*: resonance acceleration, in which the particle's orbital frequency is matched to the RF drive, decouples energy gain from the voltage of any single gap — the conceptual ancestor of every modern accelerator (synchrotrons, linacs, storage rings). The cyclotron also established the *collaboration model*: Lawrence's laboratory at Berkeley became a factory of radioisotopes and detectors, training a generation of experimental physicists.

**Frisch–Petry and the coincidence verification (1933–1934).** Otto Frisch and T. E. Petry's lithium disintegration experiment [D41-B20], reported in *Nature* in 1934, used *coincidence counting* — two detectors required to fire simultaneously — to verify the two-body kinematics of the ⁷Li(p,α)α reaction: the two α particles were emitted back-to-back and detected in coincidence. The experiment demonstrated that coincidence methods could *identify reaction products kinematically*, not just count them — the principle underlying every modern invariant-mass and missing-mass analysis.

The accelerator era marks a transition in the *source* side of the measurement chain: from passive observation of natural decays to engineered, variable, intense beams. Every subsequent detector development — cloud chamber, bubble chamber, spark chamber, silicon tracker, calorimeter — was driven by the need to handle the higher rates, more complex topologies, and greater energies that accelerators made available. The beam became an experimental variable, and the detector became its counterpoint: the accelerator supplies the question; the detector supplies the answer.

## 2.9 The detector revolution: from visible tracks to electronic images (1950–1980)

The postwar decades transformed the detector from a specialized radiation instrument into a *general-purpose imaging device* for subatomic physics. The sequence — bubble chamber, spark chamber, drift chamber, silicon microstrip, CCD — is a progression in spatial resolution, rate capability, and electronic readout, and it tracks the shift from *photographic* to *electronic* data.

**The bubble chamber (1952–1953).** Donald Glaser's bubble chamber [D41-B21] — a superheated liquid (liquid hydrogen or deuterium) in which charged particles leave trails of vapor bubbles, photographed as tracks — combined the cloud chamber's imaging with a *dense, pure hydrogen target*: the chamber medium was simultaneously the detector and the target. Bubble chambers dominated particle physics through the 1960s–70s (the big hydrogen bubble chambers at CERN, Brookhaven, Argonne, SLAC), producing the iconic track photographs analyzed in *Image and Logic* [D41-B62]. Their limitation — cycle times of seconds per event, requiring the beam to be pulsed and the chamber re-expanded between events — made them fundamentally *slow*: they recorded perhaps 10⁵–10⁶ events per year (Level C, order-of-magnitude), orders of magnitude below what colliders could deliver. The bubble chamber is the paradigm of a *high-information, low-rate* detector.

**The spark chamber (1954) and its descendants.** The spark chamber — a stack of parallel metal plates with high-voltage pulses applied after a trigger — produced discrete sparks along particle tracks, imaged photographically or electronically. The Conversi–Pancini–Piccioni experiment of 1954 [D41-B22] — using spark chambers to study negative-muon capture — marked the beginning of the *electronic* detector era in particle physics, and the spark chamber's logic evolved into the multiwire proportional chamber (Charpak, 1968) and the drift chamber. The spark chamber established the pattern that persists in all modern triggers: an *external trigger* decides when an event is interesting, and the detector records only triggered events — the origin of the trigger/DAQ architecture treated in Part 8.

**The drift chamber and time projection chamber (1974).** David Nygren's Time Projection Chamber [D41-B23] — a large gas volume with a uniform electric field drifting ionization electrons to an endcap of proportional wires/pads, with the arrival time encoding the longitudinal position — achieved *three-dimensional* track reconstruction in a single device, with ~200–300 μm spatial resolution (Level B; typical values). The TPC became the central tracker of major colliders (ALEPH, DELPHI at LEP; STAR at RHIC), demonstrating that electronic detectors could approach the spatial precision of photographic ones at vastly higher rates. The drift chamber family also enabled *particle identification* via specific ionization (dE/dx) measured from charge deposition along the track.

**Silicon microstrips and CCDs.** Two developments of the late 1970s–early 1980s completed the transition to *solid-state* detection. Semiconductor microstrip detectors — arrays of implanted p-n junction strips on silicon wafers, each strip read out as an independent charge-collecting electrode — provided position resolution of ~5–10 μm with fast electronic readout, radiation tolerance, and the ability to be tiled into large arrays; they became the inner trackers of collider experiments (Level B for the performance class; the seminal microstrip-detector literature of the early 1980s is cited here by topic only — its canonical citation carries an unresolved pagination flag in `plan/BIBLIOGRAPHY.md` and is deliberately not keyed). The CCD — the charge-coupled device invented by Boyle and Smith at Bell Labs [D41-B25] — brought *integrated-circuit* fabrication to imaging: an array of MOS capacitors stores and transfers photo-generated charge packets, producing a digital image directly. CCDs transformed astronomy and, later, vertex detection; their descendants (CMOS active-pixel sensors) dominate modern imaging.

**The collider detector era (1980s–present).** The large collider experiments — UA1/UA2 at CERN's SppS (1983, W/Z discovery), CDF/D0 at Fermilab's Tevatron, ALEPH/DELPHI/L3/OPAL at LEP, ATLAS/CMS/LHCb/ALICE at the LHC — integrated all detector classes into *hermetic, layered systems*: silicon vertex detectors closest to the beam (position resolution ~10 μm), gaseous or silicon trackers at intermediate radii (momentum via curvature in the magnetic field), electromagnetic and hadronic calorimeters at larger radii (energy measurement), and muon systems outermost. These systems measure *every* collision event — billions per second at the LHC — with trigger systems selecting ~1 in 10⁴ events for storage. The detector had become a *general-purpose microscope for the subatomic world*, and its development is inseparable from the collider that fed it.

**Figure 2.1 — The evolution of the event recorder.** A schematic comparison of five detector paradigms, not to scale: (a) *cloud chamber* (1911) — a supersaturated vapor volume; a charged particle leaves a trail of micro-droplets, photographed on a glass plate; spatial resolution ~mm, event rate ~1 per second, data = photograph. (b) *bubble chamber* (1952) — a superheated liquid; tracks are mm-scale bubble trails photographed from multiple stereo cameras; resolution ~100 μm, rate ~1 event/sec after expansion cycle, data = multi-view photographs. (c) *spark chamber / multiwire proportional chamber* (1954/1968) — parallel plates or wire planes pulsed after a trigger; discrete sparks or wire avalanches imaged; resolution ~mm, rate ~kHz–MHz, data = electronic hits. (d) *drift chamber / TPC* (1974) — ionization electrons drift in a uniform field to wire/pad readout; arrival time gives z-position; resolution ~200 μm, rate ~MHz per channel, data = digitized waveforms/hits. (e) *silicon microstrip + calorimeter* (1980s–present) — implanted junction strips (~5–10 μm) plus sampling calorimeters; data = fully electronic, trigger-selected event records at ~kHz–MHz. The progression is in *spatial resolution* (mm → μm), *rate capability* (Hz → MHz), and *data modality* (photograph → digitized signal) — each generation trades some information content (a photograph is richer than a digitized pulse) for orders of magnitude in rate and automation. Cross-references: detector physics in Part 5; tracking and PID in Part 8; DAQ/trigger architecture in Part 8 §8.11.

## 2.10 Cryogenic and quantum detectors: the single-quantum frontier

The late twentieth century opened a new regime: detectors sensitive enough to register *single quanta* — single photons, single phonons, single Cooper-pair breakings — by operating at cryogenic temperatures where thermal noise is suppressed below the quantum of interest.

**Bolometers.** A bolometer measures energy deposition as a *temperature rise*: a particle absorbed in a crystal lattice deposits energy E, raising the temperature of a thermally isolated absorber by ΔT = E/C, where C is the heat capacity. At millikelvin temperatures C is small enough that single-keV depositions produce measurable temperature changes. The principle — energy → heat → resistance change → electrical signal — makes the bolometer a *total-energy* detector with resolution ultimately limited by thermodynamic fluctuations. Bolometers became essential in neutrino physics (solar neutrino detection via neutral-current scattering) and dark-matter searches (cryogenic WIMP detectors), where the need to distinguish nuclear recoils from electron recoils by phonon/ionization ratio drove the technology.

**SQUIDs.** The Superconducting Quantum Interference Device — a superconducting loop with two Josephson junctions — measures magnetic flux with resolution approaching the flux quantum Φ₀ = h/2e ≈ 2.07×10⁻¹⁵ Wb (Level A). SQUIDs are the most sensitive magnetic-field sensors ever built, used in biomagnetism (MEG), geophysics, materials science, and — critically for physics — as the *readout* for cryogenic particle detectors, where the temperature-induced resistance change of a sensor is converted to flux via a coupled SQUID.

**Transition-edge sensors (1995).** The TES [D41-B26] — a superconducting thin film biased at its transition temperature, where resistance changes steeply with temperature — combined bolometer sensitivity with SQUID-speed readout and intrinsic electrothermal feedback (Irwin 1995): the sensor self-regulates its operating point, achieving energy resolution of order ~1 eV in X-ray applications and ~meV-scale in optimized devices. TES microcalorimeter arrays (hundreds to thousands of pixels) now serve in X-ray astronomy (Athena/XRISM-class missions), dark-matter searches (SuperCDMS), and neutrino mass experiments.

**SNSPDs (2001–present).** The superconducting nanowire single-photon detector [D41-B27] — a submicron superconducting wire biased just below its critical current, where a single absorbed photon creates a hotspot that triggers a resistive pulse — achieves >90% quantum efficiency at telecom wavelengths with timing jitter <100 ps and dark counts <1 Hz (Level B; typical modern values). SNSPD arrays are the detector of choice for quantum communications, quantum computing readout, and deep-space optical communications. The review by Natarajan, Tanner, and Hadfield [D41-B28] documents the development through the mid-2000s and beyond.

**QND and squeezed-light measurement.** Quantum nondemolition (QND) measurement — measuring an observable without disturbing it, possible when the measured quantity commutes with the interaction Hamiltonian — and squeezed states (noise redistributed between conjugate quadratures below the vacuum level) represent the quantum-optical frontier of measurement [Level B for the physics; engineering applications in D15/D25 boundary]. Applications include gravitational-wave interferometers (squeezed vacuum injection reduces quantum noise), quantum-limited amplifiers, and axion dark-matter searches (quantum-enhanced axion detection, ADMX-class). The conceptual significance for D41: the *quantum limit* is not an engineering failure but a fundamental bound set by the measurement interaction itself — the Heisenberg limit on noise — and beating it requires quantum resources (entanglement, squeezing), not better engineering.

## 2.11 Statistical and metrological institutionalization (1900–2019)

The twentieth century saw the statistical theory of measurement mature from craft practice to formal science, and the metrological infrastructure expand from national artifacts to a global system.

**The statistical foundations.** The mathematical theory of estimation was built in the early twentieth century: R.A. Fisher's maximum-likelihood method and Fisher information (1920s), Neyman and Pearson's hypothesis-testing framework (1933), and the Neyman confidence-interval construction (1937) — the trio that defines classical (frequentist) inference. These frameworks, developed in the context of agricultural and industrial statistics, were adopted by physics and became the basis of the χ² test, the likelihood ratio, and confidence intervals used throughout experimental physics. The modern synthesis — including the unified treatment of small signals by Feldman and Cousins [D41-B53] and the authoritative HEP statistics review by the Particle Data Group [D41-B54] — is treated in Part 4.

**CODATA and the fundamental constants.** The Committee on Data for Science and Technology (CODATA) began systematic adjustments of the fundamental constants in 1965, producing periodic least-squares adjustments that combine all precision measurements into recommended values with uncertainties. The CODATA 2018 adjustment [D41-B48] — and its 2022 update — provided the values (e, h, k_B, N_A, m_e, etc.) used in every calibration and theoretical prediction. The CODATA process is itself an exercise in *meta-measurement*: it combines heterogeneous experiments, each with its own uncertainty budget, into a coherent set of constants — a problem in weighted least squares at the frontier of metrology.

**The global metrology system.** The Metre Convention of 1875 created the BIPM; the 1999 Mutual Recognition Arrangement (CIPM MRA) extended this to a global system where national metrology institutes (NMIs — NIST, PTB, NPL, etc.) compare their realizations of standards through *key comparisons* (CIPM-K series), establishing equivalence of measurement results worldwide. The BIPM maintains the KCDB (key comparison database) [D41-B60] and the mise en pratique for the SI. The 2019 SI redefinition — fixing h, e, k_B, and N_A to exact values and defining the kilogram, ampere, kelvin, and mole through them — eliminated the last artifact-based standards, completing the transition from *physical prototypes* to *universal constants* as the foundation of metrology.

**The uncertainty framework.** The Guide to the Expression of Uncertainty in Measurement (GUM) [D41-B45] — first published 1993/1995, revised as JCGM 100:2008 — standardized the *uncertainty budget*: every measurement result is reported as an estimate y with a combined standard uncertainty u_c(y) obtained by propagating Type A (statistical) and Type B (non-statistical) evaluations through the measurement model. The GUM's Type A/B classification — statistical evaluation from repeated observations vs. non-statistical evaluation from certificates, specifications, and judgment — is the modern formalization of what Cavendish did by hand in 1798. NIST's TN 1297/SP 811 [D41-B49] provides the US implementation; the Eurachem guide [D41-B51] provides the analytical-chemistry variant. The GUM framework is treated in depth in Part 8 §8.3.

**Data preservation and reproducibility.** The Data Preservation in High Energy Physics (DPHEP) study [D41-B56] — initiated 2009, with reports in 2015 and 2020 — established the principle that *raw data from major experiments should be preserved and made accessible* for verification and reuse, leading to the CERN Open Data Portal [D41-B59] and the HEPData repository [D41-B58]. This institutionalization of *data as a scientific product* — with defined formats, metadata, and access policies — extends the experimental method's reproducibility norm from apparatus description to data archiving.

## 2.12 Historical controversies and corrections

The history of experimental physics is not a clean march of progress; it includes interpretive disputes, methodological critiques, and cases where the *social* dimensions of measurement shaped the *scientific* outcome. Five cases merit treatment.

**The ether-drift interpretations.** The Michelson–Morley null result (1887) is often presented as a straightforward refutation of the luminiferous ether — but the *interpretation* was contested for decades. Lorentz and FitzGerald proposed length contraction (1892/1895) to explain the null within an ether framework; Einstein's 1905 special relativity dissolved the ether entirely by making the null result a *postulate* (the constancy of c) rather than an anomaly. The experimental result was the same; the theoretical meaning evolved. The lesson for D41: a measurement's *content* depends on the theoretical framework used to interpret it, and null results are especially framework-sensitive — the Michelson–Morley result was "consistent with relativity" only after relativity existed to be consistent with. (Level A for the historical facts; Level B for the interpretive claim.)

**Millikan's selective data.** Millikan's oil-drop papers reported charge values clustered tightly around e, but his notebooks — examined by historians (Holton [D41-B64]; Franklin [D41-B63]) — reveal that he discarded ~49 of 107 drops and adjusted readings he considered unreliable. The modern assessment: the discarded data, if included, would have *increased* the scatter but the mean would have remained close to e; the bias was small but real (~1–2%, Level C). The case is the canonical example of *researcher degrees of freedom* — the unreported choices in data selection that can bias results — and it motivated modern practices of *preregistration* and *blind analysis* (Part 8 §8.2, §8.16). It also illustrates a deeper point: the *published* measurement is not the *raw* measurement; the gap between them is filled by judgment, and judgment is where systematic error hides.

**The Geiger counter credit.** The Geiger counter is universally attributed to Hans Geiger, but its development involved contributions from Rutherford, Thomson, and others; the "Geiger counter" name simplified a collaborative invention. More substantively, the counter's role in the Geiger–Marsden experiment has been historically overemphasized — the early scattering experiments used scintillation screens and microscopes, with the counter playing a supporting role (Level C; the primary papers [D41-B12, D41-B14] document the actual apparatus). The lesson: *attribution in experimental physics is itself a historical construction*, shaped by narrative convenience and institutional memory.

**The bubble-chamber photograph culture.** The bubble chamber's dominance (1950s–70s) created a distinctive *epistemic culture*: the photograph was the primary data, analyzed by human "scanners" who measured track positions on film. This culture prized *visualizability* — an event was real if it produced a photograph a human could interpret. The shift to electronic detectors (drift chambers, silicon) replaced the photograph with *digitized data analyzed by algorithms*, transferring interpretive authority from the human eye to the reconstruction software. Galison's *Image and Logic* [D41-B62] argues this was a genuine *epistemic rupture*: the "logic" of automated analysis enabled discoveries (e.g., the J/ψ at SLAC/Brookhaven, 1974) that the image culture could not have processed at the required rates. The lesson: *what counts as evidence is technology-dependent*, and the transition from analog to digital changed not just the instruments but the criteria for what an observation is.

**The reproducibility crisis discourse.** Since ~2010, physics has confronted cases where published results could not be replicated — most prominently in condensed-matter physics (e.g., the 2023 retraction of the room-temperature superconductor claim by Dias and Salamat) and in high-profile particle-physics anomalies that faded with more data (the 750 GeV diphoton excess at LHC Run 1, 2015, which disappeared in Run 2 — Level A for the events). The crisis discourse [D41-B56 context] has led to renewed emphasis on preregistration, data preservation, and open analysis — institutional reforms that extend the experimental method's norms into the digital era. The physics community's response — while less severe than in psychology or biomedicine — acknowledges that *even in a field with strong norms of precision and replication, the gap between raw data and published claim can harbor systematic error*.

**The meta-lesson.** These cases share a structure: the *measurement* was sound, but the *interpretation* — the mapping from data to claim — was contested, biased, or incomplete. Experimental physics's answer has been institutional: blinding, preregistration, data preservation, independent replication, and the uncertainty budget. The instruments of §2.7–2.10 made the measurements; the institutions of §2.11 made them *trustworthy*; and §2.12 reminds us that trustworthiness is a continuous achievement, not a one-time accomplishment.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (Part A)

*(§§3.1–3.6 in this installment; §§3.7–3.11 in Installment 3.)*

## 3.1 Observable, measurand, measurement result, measurement uncertainty

The vocabulary of measurement is precise in modern metrology, and using it loosely generates the most common errors in experimental physics. The VIM [D41-B46] definitions, specialized to physics:

- **Measurand.** "The quantity intended to be measured." A measurand is a *quantity* — a property of a phenomenon, body, or substance — expressed as a value of a unit. The measurand of a Geiger counter experiment is not "the number of clicks" but "the activity of the source" (in becquerels); the measurand of a silicon tracker is not "the number of strips fired" but "the momentum of the particle." The measurand is *defined by the measurement procedure*: changing the procedure can change the measurand (e.g., measuring "energy" with a calorimeter that saturates defines a different measurand than one that doesn't).
- **Observable.** The corresponding *theoretical construct* — the physical quantity the instrument is designed to respond to. The observable is what the physics predicts; the measurand is what the procedure defines; the measurement result is what the procedure produces. The discipline of experimental physics is largely the art of making observable, measurand, and result coincide within stated uncertainty.
- **Measurement result.** "The set of quantity values being attributed to a measurand together with any other available relevant information." In practice: an estimate x̂ with an uncertainty u(x̂) and a statement of how u was evaluated. A measurement result without an uncertainty statement is, in the GUM sense, not a complete measurement result.
- **Measurement uncertainty.** "A non-negative parameter characterizing the dispersion of the quantity values being attributed to a measurand, based on the information used." The key word is *dispersion* — uncertainty is not "error" (the unknown difference between estimate and true value) but a *quantified lack of knowledge* about that difference. The true value is unknowable; the uncertainty characterizes the range within which it plausibly lies.

The distinction between *error* and *uncertainty* is fundamental: error is the actual (unknowable) deviation; uncertainty is the quantified bound on plausible deviation. A measurement can have zero uncertainty only if the measurand is defined by the procedure itself (a tautology); all real measurements have nonzero uncertainty. The GUM [D41-B45] formalizes this: every measurement result is a probability distribution for the measurand, and the uncertainty is the standard deviation (or a stated coverage interval) of that distribution.

## 3.2 Signal and noise; information vs energy; sensitivity vs resolution vs accuracy vs precision

**Signal and noise.** A *signal* is the component of the instrument output that carries information about the measurand; *noise* is everything else — random fluctuations, systematic offsets, and interference that obscure the signal. The signal-to-noise ratio (SNR) is the fundamental figure of merit: SNR = signal amplitude / noise RMS. The goal of every stage in the measurement chain (§1.3) is to maximize SNR at the point of decision — the trigger, the fit, the inference.

**Information vs energy.** A detector can register a large *energy* deposit but carry little *information* about the measurand if the response is ambiguous. Example: a calorimeter measures total energy but cannot distinguish a 10 GeV electron from a 10 GeV hadronic jet (different shower shapes carry the information). Conversely, a tracker may register only ~keV of ionization but carry rich *directional* information. The distinction matters: the *information content* of a measurement is set by the number of distinguishable outcomes (the alphabet size), not the energy scale. This is why a tracking detector and a calorimeter are complementary, not redundant.

**Sensitivity, resolution, accuracy, precision.** These four terms are routinely confused; the distinctions are essential:

- **Sensitivity** — the minimum *change* in the measurand that produces a detectable change in the output, typically expressed as the slope of the calibration curve (output per unit input) or the minimum detectable signal (MDS). A highly sensitive instrument responds strongly to small changes.
- **Resolution** — the minimum *difference* between two measurands that the instrument can distinguish, typically expressed as FWHM of the response to a monoenergetic source, or σ of a Gaussian response. Resolution is about *distinguishability*, not sensitivity.
- **Accuracy** — closeness of the *mean* measurement result to the true value; quantified by *bias* (systematic offset). An accurate instrument is unbiased.
- **Precision** — closeness of *repeat measurements* to each other; quantified by *variance* or *standard deviation*. A precise instrument is reproducible.

The classic diagram: a precise instrument can be inaccurate (all shots clustered but off-target — high variance reduction, high bias); an accurate instrument can be imprecise (shots centered on target but scattered — low bias, high variance). The goal is both: *accuracy and precision together*. The GUM [D41-B45] formalizes this: accuracy ↔ bias (Type B evaluation); precision ↔ variance (Type A evaluation). The distinction between *statistical* (precision-related, averages down with N) and *systematic* (accuracy-related, does not average down) uncertainty is the central organizational principle of uncertainty budgets.

## 3.3 Detection efficiency, acceptance, fiducial volume, deadtime, pileup, occupancy

These terms describe the *operational characteristics* of a detector — how often it responds, to what fraction of events, and under what rate conditions.

- **Detection efficiency** ε — the probability that a particle (or interaction) occurring within the sensitive volume produces a detectable signal. ε = (detected events) / (events that occurred). Efficiency is energy-, angle-, and species-dependent; it is measured with calibration sources of known activity. A detector with ε = 0.9 misses 10% of events — a *loss* that must be corrected for in cross-section measurements (σ = N_detected / (ε · L · t · BR)).
- **Acceptance** A — the fraction of the *solid angle* (or phase space) over which the detector can observe an event, integrated over all efficiencies. Acceptance includes geometric coverage (the detector doesn't surround the interaction point), kinematic cuts (only particles within a momentum range are reconstructed), and trigger requirements. Acceptance is a property of the *detector geometry plus analysis cuts*, not just hardware.
- **Fiducial volume** — the sub-volume of the detector within which events are *defined* to have occurred, chosen to ensure uniform response and exclude edge effects. Cross-section measurements are normalized to the fiducial volume, not the total detector volume; the distinction matters at the few-percent level.
- **Deadtime** — the interval after each detected event during which the detector (or a channel) is insensitive to new events. Deadtime causes *count-rate saturation*: at high true rates, the observed rate underestimates the true rate. Two models: *non-paralyzable* (deadtime after each count, new events during deadtime are lost but don't extend it) and *paralyzable* (any event during deadtime resets it). The correction is r_true = r_obs / (1 − r_obs · τ) for non-paralyzable deadtime τ. Deadtime is the dominant throughput limitation of Geiger counters, scintillators at high rate, and any detector with a slow recovery.
- **Pileup** — the arrival of multiple particles (or interactions) within the detector's time resolution, producing overlapping signals that cannot be separated. Pileup causes *event misidentification* (two particles reconstructed as one) and *energy mismeasurement* (energies summed). At hadron colliders, pileup is the dominant systematic: the LHC's high luminosity produces ~50–200 simultaneous proton-proton interactions per bunch crossing at design luminosity (Level B; values vary by run period).
- **Occupancy** — the fraction of detector channels (strips, pixels, wires) hit per event, or the average number of hits per channel per unit time. High occupancy causes *channel saturation* (multiple hits in one channel merge into one) and *pattern-recognition ambiguity* (which hits belong to which track). Occupancy limits the maximum usable luminosity of a tracking detector; silicon pixel detectors are designed for high occupancy, while strip detectors saturate at lower rates.

**Worked Example 3.1 — Deadtime correction for a Geiger counter (with unit checks).** *Purpose:* recover the true event rate from an observed count rate given a measured deadtime.

*Given:* A Geiger counter in non-paralyzable mode has deadtime τ = 250 μs = 2.50×10⁻⁴ s (a typical value for a halogen-quenched tube — Level C; exact value depends on fill gas and geometry). The observed count rate over a 60 s run is r_obs = 2,000 counts/s = 2.00×10³ s⁻¹.

*Governing relation:* For a non-paralyzable detector, the observed rate is r_obs = r_true / (1 + r_true·τ), which inverts to r_true = r_obs / (1 − r_obs·τ).

*Calculation:* r_obs·τ = 2.00×10³ s⁻¹ × 2.50×10⁻⁴ s = 0.50 (dimensionless). r_true = 2.00×10³ / (1 − 0.50) = 2.00×10³ / 0.50 = 4.00×10³ s⁻¹.

*Unit check:* r_obs·τ is dimensionless (s⁻¹·s); r_true carries units s⁻¹. The correction factor 1/(1−0.50) = 2.0 means the detector misses half of all true events — a 100% correction, at the edge of what is acceptable practice (corrections above ~10% are usually flagged as systematic-dominated, Level C).

*Cross-check:* Dead fraction f = 1 − r_obs/r_true = 1 − 2,000/4,000 = 0.50, consistent. If the tube were *paralyzable* instead, the relation r_obs = r_true·exp(−r_true·τ) must be solved iteratively; for r_obs·τ = 0.5 the paralyzable solution gives r_true ≈ 3.4×10³ s⁻¹ (Level C, numerical root) — a different answer, illustrating why the deadtime *model* must be stated, not just the value.

*Interpretation:* At high rates the deadtime correction dominates the uncertainty budget; the experimenter must measure τ independently (e.g., two-source method) and verify which deadtime model applies. This example is the counting-statistics analogue of every throughput limit in the measurement chain (§1.3).

These concepts are the *operational vocabulary* of detector performance: a detector's quality is specified not just by its resolution (§3.4) but by its efficiency, acceptance, deadtime, and tolerance to pileup and occupancy.

## 3.4 Energy resolution, timing resolution, position resolution, momentum resolution

Resolution is measured differently for each observable, and the distinctions matter for detector design and data analysis.

- **Energy resolution** — typically expressed as FWHM of the response to a monoenergetic source, or as σ_E/E (relative resolution). For most detectors, σ_E/E improves with energy as 1/√E (stochastic term) plus a constant term (calibration non-uniformity) plus a noise term (electronics): σ_E/E = a/√E ⊕ b ⊕ c/E. A NaI(Tl) scintillator achieves ~6% at 662 keV (¹³⁷Cs); a HPGe achieves ~0.1% at the same energy; an LHC electromagnetic calorimeter achieves ~10%/√E ⊕ 1% (Level B; typical values). The √E scaling reflects Poisson statistics of the number of quanta (photoelectrons, electron-hole pairs) produced.
- **Timing resolution** — the precision with which the arrival time of a particle (or photon) can be determined, typically the σ of the time distribution for a known-time source. Timing resolution is limited by *jitter* (electronic noise on the threshold crossing) and *time walk* (signal amplitude dependence of the threshold time). Modern detectors achieve ~10 ps (LGADs), ~50 ps (scintillators with SiPM readout), <100 ps (SNSPDs). Timing resolution is crucial for time-of-flight particle identification and for triggering.
- **Position resolution** — the precision of spatial localization, expressed as σ_x, σ_y, or σ_z. Silicon microstrips achieve ~5–10 μm; silicon pixels ~10–20 μm; wire chambers ~200–300 μm; scintillating fibers ~1 mm. Position resolution determines the *vertex resolution* — how precisely the point of origin (primary vertex or decay vertex) can be reconstructed — which is critical for identifying short-lived particles (B mesons, τ leptons) whose decay lengths are ~100–500 μm.
- **Momentum resolution** — for charged particles in a magnetic field, momentum is determined from track curvature: p = 0.3 B r (in engineering units, p in GeV/c, B in tesla, r in meters). The momentum resolution σ_p/p depends on the track's *lever arm* (length in the field), the *number of measurement points*, and the *single-point resolution*: σ_p/p ∝ σ_x / (B L² √N). A 1 m lever arm in a 2 T field with 10 μm resolution achieves σ_p/p ~0.1% at 10 GeV/c; at 100 GeV/c the resolution degrades to ~1% due to multiple scattering (Level B; typical values). Momentum resolution is the key figure of merit for tracking detectors.

## 3.5 Calibration, standard, traceability, uncertainty budget, Type A/Type B

**Calibration** is the process of establishing the *relationship* between the instrument's output and the measurand — the transfer function that converts raw signals (ADC counts, timing values) into physical quantities (energy in keV, position in mm, time in ns). Calibration is *not* a one-time act but a continuous process: detector response drifts with temperature, radiation damage, aging, and high-voltage fluctuations, requiring periodic recalibration with sources of known properties.

- **Standard** — a reference against which measurements are compared. *Primary standards* are realized directly from physical constants (e.g., the Josephson voltage standard, the quantum Hall resistance standard); *secondary standards* are calibrated against primary standards (e.g., a radioactive source calibrated against a primary activity standard); *working standards* are calibrated against secondary standards. The *traceability chain* links every measurement back to a primary standard — the requirement that makes measurements comparable across laboratories and time.
- **Uncertainty budget** — the structured decomposition of the total uncertainty into contributions from each source: statistical (counting statistics, fit uncertainty), instrumental (calibration uncertainty, resolution, efficiency), environmental (temperature, magnetic field, humidity), and methodological (analysis cuts, background subtraction). The budget is expressed as a table: each component u_i with its value, units, evaluation type (Type A/B), and sensitivity coefficient c_i = ∂y/∂x_i. The combined standard uncertainty u_c = √(Σ c_i² u_i²) (independent components) or the full covariance form for correlated components.
- **Type A evaluation** — uncertainty evaluated by *statistical analysis of repeated observations*: the standard deviation of the mean s/√N, the χ² of a fit, the Poisson uncertainty √N of a count. Type A is *objective* (derived from data) but requires sufficient repetitions.
- **Type B evaluation** — uncertainty evaluated by *non-statistical means*: calibration certificates, manufacturer's specifications, theoretical models, expert judgment. Type B is *subjective* in the Bayesian sense (a degree of belief) but can be more accurate than Type A when data are scarce. The GUM [D41-B45] treats both on equal footing: the combined uncertainty is the standard deviation of the *probability distribution* assigned to the measurand, regardless of how that distribution was constructed.

The uncertainty budget is the *transparency mechanism* of measurement: it forces the experimenter to enumerate every source of uncertainty, quantify it, and propagate it to the result. A measurement without a budget is an assertion; a measurement with a budget is a *defensible claim*.

## 3.6 Statistical concepts: estimator, bias, variance, coverage, confidence level, credibility

The statistical treatment of measurement results uses a vocabulary that is precise in the literature but often blurred in practice.

- **Estimator** — a function of the data that produces an estimate of a parameter: θ̂ = f(data). The *sample mean* is an estimator of the population mean; the *maximum-likelihood estimate* is an estimator of the parameter maximizing the likelihood. Estimators have properties: *unbiasedness* (E[θ̂] = θ), *consistency* (θ̂ → θ as N → ∞), *efficiency* (minimum variance among unbiased estimators), *sufficiency* (uses all information in the data).
- **Bias** — the systematic difference between the expectation of an estimator and the true value: bias = E[θ̂] − θ. Bias is the *accuracy* problem of §3.2; it does not decrease with N. Sources: instrumental offsets, selection effects, analysis cuts, background subtraction errors.
- **Variance** — the spread of an estimator around its expectation: Var(θ̂) = E[(θ̂ − E[θ̂])²]. Variance is the *precision* problem; it decreases as 1/N for independent measurements. The *standard error* is √Var(θ̂); the *standard deviation* of a single measurement is √(N · Var(θ̂)) for the mean.
- **Coverage** — the probability that a confidence interval contains the true value. A 68% confidence interval (1σ) has 68% coverage *in the frequentist sense*: if the experiment were repeated infinitely, 68% of the intervals would contain the true value. Coverage is a property of the *procedure*, not the specific interval.
- **Confidence level** — the stated coverage probability of an interval: 68% (1σ), 95% (2σ), 99.7% (3σ). The confidence level is a *frequentist* concept — it describes the long-run performance of the method, not the probability that *this* interval contains the true value (which is the Bayesian *credible* interpretation).
- **Credibility** — the Bayesian counterpart: a 95% credible interval contains the true value with 95% *degree of belief*, given the data and the prior. Credibility is a property of the *posterior distribution*, not the procedure. The frequentist/Bayesian distinction is not merely philosophical — it affects how intervals are constructed (Neyman vs. Bayes), how nuisance parameters are handled (profile likelihood vs. marginalization), and how results are reported (confidence vs. credible).

The practical rule: *report the confidence level and the method used to construct the interval*. A "5σ discovery" in physics means a p-value < 2.87×10⁻⁷ (Level A), which under the frequentist interpretation means the background-only hypothesis is excluded at that confidence; under the Bayesian interpretation it means the posterior odds favor signal over background by a factor determined by the prior. The distinction matters when priors are subjective or when the likelihood is non-Gaussian (Part 4 develops both frameworks).

---

*Installment 2 ends at §3.6. Installment 3 continues Part 3 Concepts Part B (§§3.7–3.11: detector concepts, beam concepts, cryogenic/vacuum concepts, terminology distinction tables, misconceptions catalog) and begins Part 4 Mathematical Foundations (§§4.1–4.14).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        41 — Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D41
CURRENT PART:          3 (fundamental concepts and terminology, Part A through §3.6);
                       Part 2 now complete
CURRENT CHAPTER:       Ch. 2–3 (Parts 2 complete, 3a)
COMPLETED SECTIONS:    Blueprint; D41 reconnaissance; TOC/allocation; bibliography
                       (70 entries); Part 1 complete (§§1.1–1.8); Part 2 complete
                       (§§2.1–2.12); Part 3 §§3.1–3.6
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 §§3.7–3.11; Part 4 §§4.1–4.14; Parts 5–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~14,879 cumulative of 75,000 target (~19.8%);
                       this installment 7,973 words
SOURCES CONSULTED:     Becquerel 1896; Rutherford 1911; Wilson 1911/12;
                       Geiger & Marsden 1908–1913; Geiger 1908; Millikan 1913;
                       Compton 1923; Cockcroft & Walton 1932; Van de Graaff
                       1931; Lawrence & Livingston 1932; Frisch & Petry 1934;
                       Glaser 1952/53; Conversi et al. 1954; Nygren 1974;
                       Boyle & Smith 1970; Irwin 1995; Gol'tsman 2001;
                       Natarajan et al. 2012; JCGM GUM/VIM; BIPM SI;
                       CODATA 2018/2022; NIST TN 1297; DPHEP 2009/2015/2020;
                       Knoll; Leo; Grupen & Shwartz; Spieler; Green; Blum &
                       Riegler; Taylor; Bevington & Robinson; Cowan;
                       Feldman & Cousins; PDG Statistics review;
                       Daston & Galison; Galison; Holton; Franklin;
                       Gooding et al.; Baird
EQUATIONS DOCUMENTED:  No new formal equations; §3.3 deadtime correction
                       r_true = r_obs/(1 − r_obs·τ) (narrative); §3.5 GUM
                       u_c = √(Σ c_i²u_i²) (narrative); §3.6 p-value
                       correspondence for 5σ (narrative). Part-5 catalog
                       still pending.
IMPORTANT CONCEPTS ESTABLISHED: measurand/observable/result/uncertainty
                       (VIM-aligned); error vs uncertainty; signal vs noise;
                       information vs energy; sensitivity/resolution/accuracy/
                       precision distinctions; efficiency/acceptance/fiducial
                       volume/deadtime/pileup/occupancy; energy/timing/
                       position/momentum resolution; calibration/standard/
                       traceability/uncertainty budget/Type A vs Type B;
                       estimator/bias/variance/coverage/confidence vs
                       credibility; detector history 1896–present;
                       accelerator history 1930–1934; detector revolution
                       1950–1980; cryogenic/quantum detectors; statistical
                       institutionalization; five controversies
CROSS-REFERENCES CREATED: D04 (SI realization, CODATA); D05 (philosophy of
                       null results, reproducibility); D15/D25 (quantum limits,
                       QND); D20/D22/D23 (detector physics boundary);
                       D42 (digital reconstruction, ML triggering);
                       D44/D45 (domain-specific detectors)
UNRESOLVED RESEARCH QUESTIONS: Lutz et al. 1988 pagination unverified
                       (B24 — cited by topic only in §2.9); exact Geiger
                       counter role in Geiger–Marsden apparatus (Level C);
                       Millikan bias magnitude (Level C — ~1–2% per historical
                       literature); specific SNSPD/TES performance figures
                       are typical modern values (Level B), not single-source
                       citations; DIA/Dias-Salamat retraction details cited
                       at Level A for the event, not independently re-verified
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-03.md covering:
                       (a) Part 3 Concepts Part B (§§3.7–3.11): detector
                       concepts (charge collection, depletion, gain,
                       multiplication, quenching, afterpulsing, crosstalk);
                       beam concepts (emittance, acceptance, brightness,
                       phase space, dispersion, chromaticity); cryogenic/
                       vacuum concepts (mK, superfluid transition, outgassing,
                       mean free path, molecular flow); terminology
                       distinction tables (accuracy vs precision; resolution
                       vs sensitivity; statistical vs systematic; deadtime vs
                       throughput; emittance vs beam size; calibration vs
                       standardization); common misconceptions catalog;
                       (b) Part 4 Mathematical Foundations §§4.1–4.14 per
                       TOC (probability, estimation theory, error
                       propagation, least squares, maximum likelihood,
                       Bayesian inference, Fourier analysis, DSP math,
                       noise theory, matrix algebra for detectors, Poisson
                       statistics, stochastic processes for DAQ, rare-event
                       statistics, Monte Carlo/bootstrap). Target ~10,000
                       words per TOC (realized sizes run ~4–8k; treat word
                       total as binding, installment count as indicative).
                       If length forces splitting, Part 4 may begin in
                       Inst-04; update TOC_AND_ALLOCATION.md accordingly.
```
