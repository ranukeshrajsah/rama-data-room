---
title: "PHYS-D41 EXPERIMENTAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D41-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (BLUEPRINT §13 standard tier; permitted range 50–100k)"
---
# PHYS-D41 EXPERIMENTAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D41-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (BLUEPRINT §13 standard tier; permitted range 50–100k)

## 1. Discipline identity

Experimental physics is the generic methodological discipline of *measuring* physical reality: the design, construction, operation, calibration, and statistical analysis of instruments and experiments through which physical quantities are observed, recorded, and inferred. D41 owns the **engineering/practical methodology layer** — how measurements are made, reduced, corrected, and given quantitative uncertainty — while domain treatises own the experiments that probe their own physics. The distinguishing question of D41 is not "what did this experiment discover?" but "how does the act of measurement itself work, and how is its reliability established?"

## 2. Scope

**In scope (generic method, per BLUEPRINT §4.1 and Stage-1 brief):**

- **Experimental philosophy and method** — Bacon's Novum Organum (1620), Boyle's experimental method, the controlled-variable ideal, falsifiability (Popper), controlled vs natural experiments, systematic vs statistical error thinking, blind and preregistered analysis.
- **Measurement theory** — measurement as a physical process; POVMs (engineering level, cross-ref D20/D25 for foundations); calibration; error propagation (GUM framework); covariance; weighted least squares; χ² fitting; maximum likelihood; Bayesian inference; nuisance parameters; profile likelihood; confidence intervals (frequentist vs Bayesian); look-elsewhere effect.
- **Detectors** — the generic device chain from particle/photon/ion interaction to digitized record: semiconductor detectors (p-n junction, depletion region, Si/Ge CCDs, HPGe), scintillators (NaI/CsI/LAr/BGO, wavelength shifters), photomultipliers, SiPMs, APDs, hybrid photodiodes, calorimeters, tracking detectors (wire chambers, drift chambers, TPCs, silicon trackers, RICH/DIRC, transition radiation detectors), time-of-flight, particle ID, trigger systems (L1/L2), DAQ architectures, FPGA pipelines, deadtime and pileup.
- **Sources and beams** — radioactive sources, neutron sources ((α,n), spallation, D–D), calibration sources, ion sources (duoplasmatron, ECR/MCF, electron cyclotron), accelerator *overview* (linac/FFAG/cyclotron/synchrotron intro → D45), beam dynamics concepts (emittance, acceptance, phase space, Twiss parameters), beam instrumentation (BPMs, toroids, SEM grids), polarized beams, rare-isotope facilities (→ D45 for internals).
- **Cryogenics and vacuum** — cryostat design, dilution refrigerators, adiabatic demagnetization, pulse-tube refrigerators, mK thermometry (RuO2/Cernox/³He), superconducting magnets (NbTi/Nb₃Sn, persistent switches, quench protection, HTS), vacuum systems (rotary, roots, turbomolecular, cryo, ion pumps), UHV gauges (ionization/Bayard–Alpert/Pirani/cold cathode), outgassing, residual gas analysis.
- **Signal processing and data acquisition** — analog electronics (amplifiers, instrumentation amps, differential signaling, shielding/grounding), filters (RC/active/Bessel/Chebyshev), ADC/DAC, Nyquist sampling and aliasing, oversampling, dynamic range (ENOB), noise (Johnson, shot, 1/f), SNR optimization, lock-in amplifiers, boxcar/PHAs, digital signal processing (FFT/DFT, windowing, wavelets, matched filters, Kalman filters, PID control), FPGA/ASIC design, DAQ throughput, data pipelines (ROOT, HDF5; computing grids → D42).
- **Statistics and analysis methods** — frequentist/Bayesian coverage, hypothesis testing (Neyman–Pearson, p-values, likelihood-ratio tests), goodness-of-fit (KS, Anderson–Darling), systematics profiling, MC simulation usage (methods → D42), blind analysis (LHCb/Belle protocols), data preservation (DPHEP), open data (CERN policies), reproducibility (containers/virtualenvs → D42 noted boundary), machine learning for physics (→ D42 boundary note).
- **Metrology** — SI realization (cross-ref D04 for definitions), calibration chains, uncertainty budgets (GUM/Monte Carlo), NIST/PTB/BIPM structure, round-robin comparisons and CIPM MRA key comparisons, traceability (cross-ref D04).
- **Laboratory techniques** — optical benches, vibration isolation (active/passive), temperature control (PID/cryostats), radiation shielding (lead/concrete/borated polyethylene), cleanroom physics (laminar flow, HEPA), sample preparation, radioactive-materials handling safety (→ D40 boundary).

**Out of scope (boundary rulings):**

| Neighbor | Boundary ruling |
|---|---|
| D04 Dimensional Analysis & Measurement | D04 owns dimensional homogeneity, SI *definitions*, basic error propagation, significant figures. D41 owns *applied* metrology: calibration chains, uncertainty budgets in practice, detector-level metrology. |
| D20/D25 Quantum Theory / Foundations | Weak measurements, POVM foundations, quantum measurement theory → D20/D25. D41 treats detectors and measurement *as engineering objects*. |
| D42 Computational Physics | Monte Carlo methods, statistical computing, ML algorithms, ROOT-class frameworks internals → D42. D41 owns *when and why* to simulate/ML and data-pipeline requirements. |
| D44 AMO Experimental | AMO-specific instruments (lasers, optical clocks, atom traps, frequency combs) → D44. D41 owns generic instrumentation methods they use. |
| D45 Accelerator Physics | Accelerator internals: RF, magnet design, beam cooling, collider design → D45. D41 owns beam *diagnostics* and accelerator overview. |
| D13 Electronics | Circuit-level electronics, semiconductor device physics → D13. D41 owns instrument-level analog/digital signal chains and noise budgets. |
| D11 Electromagnetism | EM field theory → D11. D41 cites field effects as detector mechanisms only. |
| D22/D23 Particle/Nuclear | Domain physics of particles/nuclei → those treatises; D41 owns the detectors that observe them. |
| D40 Medical Physics | Radiation protection/health physics regulatory layer → D40; D41 owns the experimental safety physics of handling radioactivity. |

## 3. Subdiscipline map (12 branches)

1. History of experimental method (1620–present)
2. Measurement theory & statistics of experiments
3. Charged-particle detectors (semiconductor, gas, calorimeter, tracker)
4. Photon and neutral detectors (scintillator, photomultiplier family, HPGe)
5. Particle ID, trigger, and DAQ systems
6. Sources, beams, and beam instrumentation
7. Cryogenics and vacuum technology
8. Analog and digital signal processing
9. Statistical inference and data analysis practice (frequentist, Bayesian, systematics, blind analysis)
10. Metrology and calibration (SI traceability, key comparisons)
11. Laboratory infrastructure and techniques (benches, isolation, shielding, cleanrooms)
12. Reproducibility, data preservation, and open-science policy

## 4. Mathematical prerequisites

Probability and statistics (distributions, estimators, hypothesis tests — full development inside this treatise); error propagation and least squares; matrix algebra (covariance); Fourier analysis; ODEs at instrument level (RC circuits, control loops); basic electronics (Ohm's law, op-amp rules of thumb); undergraduate quantum mechanics (energy levels, semiconductor band gaps — statements only); undergraduate nuclear/particle physics vocabulary (cross-sections, decay modes — statements only, physics → D22/D23). D03 supplies distributions, Fourier machinery, and matrix methods; D04 supplies units and elementary uncertainty.

## 5. Notation conventions (fixed for this treatise)

- Signal chain convention: physical observable → transducer → analog signal → conditioning → ADC → digital processing → record. Named stages: transduction, amplification, filtering, digitization, reduction.
- Uncertainty notation: standard uncertainty u(x); expanded U = k·u with k = 2 (≈95%); combined u_c(y); covariance matrix **V**; χ² = Σ (resid/σ)².
- Detector figures: energy resolution ΔE/E (FWHM convention stated); efficiency ε; deadtime τ; signal-to-noise SNR; equivalent noise charge ENC; ENOB (effective number of bits).
- Statistical notation: p-value, L(θ) likelihood, posterior p(θ|x), prior π(θ), profile likelihood L_p(θ), coverage probability, CLs (for limits).
- Sources/beams: activity A in Bq; fluence Φ in cm⁻²; emittance ε_n (normalized, mm·mrad); Twiss parameters (α, β, γ); BPM positions in mm.
- SI units throughout; detector conventions (e.g., eV for energy deposit, keV FWHM) stated per case; CODATA 2022 constants cited to BIPM.

## 6. Key figures and canonical contributions (verified anchors)

- **Method founders:** Bacon (*Novum Organum*, 1620); Boyle (*Sceptical Chymist*, 1661/1666; air-pump experiments with Hooke, 1659–60); Hooke (*Micrographia*, 1665); Galileo (controlled variation, inclined plane); Newton (prism experiments, *Opticks* 1704); Cavendish (torsion-balance precision, 1797–98).
- **19th-century precision:** Joule (paddle-wheel mechanical equivalent of heat, 1840s); Fizeau/Foucault (light-speed interferometry); Michelson (interferometer 1881; 1887 ether-drift null result).
- **20th-century detection:** Curie electrometer; Geiger–Marsden scattering 1908/1913 (→ D22 link); Wilson cloud chamber 1911/12; Geiger counter 1908/13; Millikan oil drop 1909/13; Compton coincidence methods; Cockcroft–Walton 1932; Van de Graaff 1931; Lawrence cyclotron 1930/32.
- **Detector era:** Glaser bubble chamber 1952 (Nobel 1960); spark chamber Conversi, Pancini, Piccioni 1954; Nygren drift chamber 1974; Lutz silicon microstrip detectors 1980s; Boyle & Smith CCD 1969/70 (Nobel 2009); TES bolometers Irwin 1995; SNSPDs Gol'tsman 2001 / Natarajan 2008.
- **Standards/metrology:** BIPM, NIST, PTB; JCGM GUM (1995/2008); CIPM MRA (1999); CODATA adjustments.
- **Statistics:** Fisher, Neyman, Pearson (hypothesis testing); Rao, Lehmann, Casella; Feldman & Cousins 1998 (unified intervals); Cowan (HEP statistics); PDG Statistics review.

## 7. Landmark experiments/evidence anchors (generic-method level)

- Michelson–Morley 1887 — null result as a *measurement* statement (systematics controlled to ~10⁻⁹ fringe fraction).
- Millikan oil-drop 1913 — single-charge quantization via repetition + statistics.
- Geiger–Marsden 1913 — scattering statistics → model discrimination (Rutherford formula).
- Frisch–Petry 1933 — coincidence method; Cockcroft–Walton 1932 first artificial nuclear disintegration.
- Modern exemplars of method: LHC blind-analysis protocols; Belle II/BaBar open data; DPHEP data-preservation reports; CODATA least-squares adjustments as metrology's crown use of statistics.

## 8. Known pitfalls to avoid

- Conflating D41 (generic method) with domain experiments — every detector example must be introduced *as a method*, with the domain physics cited to D22/D23/D26/D44 etc.
- Treating "error bars" as decoration: GUM-style uncertainty budgets must be worked, not gestured at.
- Presenting Bayesian vs frequentist as winner-take-all — present coverage, calibration, and the actual HEP practice (hybrid: Bayesian priors + frequentist coverage checks).
- Fabricated detector specs — every numerical performance figure (energy resolution, timing, efficiency) must cite a datasheet-class source or be labeled illustrative.
- Overclaiming Nobel attributions; verify year and co-recipients.
- Confusing deadtime/pileup (detector) with data-acquisition throughput limits.
- "Quantum" detector claims (SNSPDs, TESs) must be handled at engineering level; quantum measurement foundations → D25.

## 9. Completion criteria

All 15 parts developed; ≥50k words (target 75k); audit file `audit/PHYS-D41_AUDIT.md` signed off before COMPLETE status; hierarchy ≥3 levels below part (S1); bibliography ≥50 verified entries; metadata `00_metadata.json` maintained per S3.
