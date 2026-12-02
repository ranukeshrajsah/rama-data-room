---
title: "PHYSICS DOMAIN 46 — QUANTUM GRAVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D46-quantum-gravity/installments/PHYS-D46-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D46
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 46
domain_title: Quantum Gravity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "(this installment)"
completion_status: "IN PROGRESS — Installment 9 of 15 (see TOC_AND_ALLOCATION)"
academic_level: "Postgraduate / research monograph; assumes GR and QFT at textbook level"
prerequisite_knowledge: "General relativity (PHYS-D17), quantum mechanics (PHYS-D20),"
---
# PHYSICS DOMAIN 46 — QUANTUM GRAVITY

```
DOCUMENT ID:            PHYS-D46
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          46
DOMAIN TITLE:           Quantum Gravity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 9 of 15 (see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes GR and QFT at textbook level
PREREQUISITE KNOWLEDGE: General relativity (PHYS-D17), quantum mechanics (PHYS-D20),
                        quantum field theory (PHYS-D21), differential geometry (PHYS-D03)
PRIMARY SUBJECTS:       Experimental status of quantum gravity: Lorentz tests,
                        minimal-length tests, foam/noise searches, analog gravity,
                        black-hole observations, cosmological probes, methodology
RELATED DOMAINS:        PHYS-D17, D20, D21, D24, D25, D33, D34, D35, D41, D42, D44, D47, D48
MATHEMATICAL REQUIREMENTS: Modified dispersion relations, GUP, entropy bounds,
                        Bogoliubov coefficients, statistical inference
EXPERIMENTAL REQUIREMENTS: Gamma-ray bursts, AGN, cosmic rays, LIGO/Virgo/KAGRA,
                        EHT, CMB, atom interferometry, optomechanics, BEC analogs
PRIMARY SOURCES:        plan/BIBLIOGRAPHY.md entries 1–68 (authoritative list for this treatise)
SECONDARY SOURCES:      Rovelli 2004; Reuter & Saueressig 2019; Oriti 2009 (bib 12, 25, 20)
KNOWN LIMITATIONS:      Installments 10–15 pending; Parts 9–15 incomplete
NEXT INSTALLMENT:       PHYS-D46-Inst-10.md (Part 9 — Applications and Technological
                        Implementations, ~4,000 words)
```

**Installment:** 09 · **Parts covered:** Part 8 — Experimental Foundations and Measurement (§§8.1–8.10) · **Evidence classification:** Level A–E tags inline; source classes per STANDARDS_ADDENDUM §S2. Citations refer to entry numbers in `plan/BIBLIOGRAPHY.md`, e.g., (Rovelli 2004; bib#12). Signature convention throughout: $(−,+,+,+)$, matching Installments 1–8.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

Parts 1–7 established the theoretical and phenomenological landscape of quantum gravity. Part 8 turns to the *experimental* side: what has been measured, what has been bounded, and what would constitute evidence for quantum gravity. The organizing principle is the *evidence classification* of §8.9: established semiclassical phenomena (Hawking radiation is a theoretical prediction, not yet observed; particle creation in analog systems is observed), strong indirect constraints (Lorentz-violation bounds from gamma-ray bursts and cosmic rays), model-dependent predictions (GUP effects, holographic noise, spacetime foam), and speculative signatures (gravitational entanglement, echoes, vacuum birefringence). The honest summary is that *no direct detection of quantum gravity exists* — all current constraints are bounds on models, not discoveries — but the bounds are improving rapidly and the prospects for future detection are real (Level A for the negative result; bib#54, bib#55, bib#56, bib#57, bib#58).

## 8.1 Status of direct quantum-gravity detection

### 8.1.1 No confirmed direct detection

As of the research cutoff (2026-11-24), there is *no confirmed direct detection* of quantum gravity. All current observations are consistent with classical general relativity and standard quantum field theory; the quantum-gravity effects predicted by the various frameworks are either too small to detect or too model-dependent to identify unambiguously. This is not a failure of the field — it is the expected situation for a theory whose effects are suppressed by powers of $(E/E_P)^n$ or $(\ell_P/L)^n$ — but it is important to state clearly: quantum gravity remains a *theoretical* enterprise, not an experimental one (Level A for the negative result; bib#54, bib#55).

### 8.1.2 Indirect and model-dependent constraints

While there is no direct detection, there are *indirect* and *model-dependent* constraints on quantum-gravity models. The Lorentz-violation bounds from gamma-ray bursts, active galactic nuclei, and cosmic rays constrain the modified dispersion relation (§5.10.1) to be smaller than $\sim 10^{-16}$ at energies of $\sim 1\ \mathrm{TeV}$ — a tight bound that rules out the most naive models but not all of them. The GUP bounds from optomechanical and atom-interferometric experiments constrain the minimal length to be larger than $\sim 10^{-20}\ \mathrm{m}$ — again, a tight bound but not a detection. The holographic-noise bounds from interferometric experiments constrain the spacetime-foam fluctuations to be smaller than $\sim 10^{-20}\ \mathrm{m}$ — again, a bound but not a detection (Level B for the bounds; bib#54, bib#55, bib#56, bib#57, bib#58).

### 8.1.3 Distinction between bounds and discovery

It is important to distinguish between *bounds* and *discovery*. A bound is a constraint on the parameter space of a model — it says "this model is ruled out" or "this parameter must be smaller than X" — but it does not say "this model is correct." A discovery is a positive detection of a predicted effect — it says "this model is confirmed" or "this phenomenon exists." The current status of quantum gravity is that we have many bounds but no discoveries — the field is in the "constraining" phase, not the "discovering" phase (Level A for the distinction; bib#54, bib#55).

## 8.2 Lorentz-invariance and dispersion tests

### 8.2.1 Gamma-ray burst timing

Gamma-ray bursts (GRBs) are the most powerful sources for testing Lorentz violation via time-of-flight measurements. The idea is that if the speed of light depends on energy — as predicted by the modified dispersion relation (§5.10.1) — then high-energy photons from a GRB should arrive before or after low-energy photons, with a delay proportional to the distance and the energy difference. The current bounds from GRB observations (e.g., Fermi-LAT, H.E.S.S.) constrain the Lorentz-violating parameter $\eta_1$ to be smaller than $\sim 10^{-2}$ — a tight bound but not a detection (Level B for the bounds; bib#54, bib#55).

### 8.2.2 Active galactic nuclei and TeV photons

Active galactic nuclei (AGN) — particularly blazars — are also powerful sources for testing Lorentz violation. The TeV photons from AGN are subject to the same time-of-flight constraints as GRB photons, and the current bounds from AGN observations (e.g., MAGIC, VERITAS, H.E.S.S.) constrain the Lorentz-violating parameter to be smaller than $\sim 10^{-1}$ — slightly weaker than the GRB bounds but still significant (Level B for the bounds; bib#54, bib#55).

### 8.2.3 Cosmic-ray threshold anomalies

Cosmic rays — high-energy protons and nuclei from astrophysical sources — provide another probe of Lorentz violation. The idea is that if the speed of light depends on energy, the threshold for particle production (e.g., photon–photon pair production, pion production) should be modified, leading to anomalies in the cosmic-ray spectrum. The current bounds from cosmic-ray observations (e.g., Pierre Auger Observatory, Telescope Array) constrain the Lorentz-violating parameter to be smaller than $\sim 10^{-3}$ — a tight bound but not a detection (Level B for the bounds; bib#54, bib#55).

### 8.2.4 Neutrino oscillation constraints

Neutrino oscillations — the observed mixing of neutrino flavors — provide a probe of Lorentz violation in the neutrino sector. The idea is that if Lorentz symmetry is violated, the neutrino oscillation probabilities should depend on the neutrino energy in a way that is not predicted by standard neutrino physics. The current bounds from neutrino oscillation experiments (e.g., Super-Kamiokande, IceCube) constrain the Lorentz-violating parameters to be smaller than $\sim 10^{-20}$ — a very tight bound but not a detection (Level B for the bounds; bib#54, bib#55).

### 8.2.5 Gravitational-wave dispersion constraints

Gravitational waves provide a new probe of Lorentz violation — the idea is that if the speed of gravitational waves depends on frequency, the arrival times of different frequency components should be delayed relative to each other. The current bounds from LIGO/Virgo observations constrain the gravitational-wave dispersion to be smaller than $\sim 10^{-15}$ — a tight bound but not a detection (Level B for the bounds; bib#54, bib#55).

## 8.3 Minimal length and uncertainty-principle tests

### 8.3.1 GUP-motivated optomechanics

Optomechanical systems — mechanical oscillators coupled to optical cavities — provide a platform for testing the generalized uncertainty principle (§5.10.2). The idea is that the GUP modifies the Heisenberg uncertainty relation, leading to a minimum length $\Delta x_{\min} \sim \ell_P$, which should be observable as a modification of the mechanical oscillator's spectrum. The current experiments (e.g., LIGO, optomechanical cavities) are not yet sensitive enough to probe Planck-scale effects, but the sensitivity is improving rapidly (Level C for the experimental feasibility; bib#56, bib#57).

### 8.3.2 Atomic and molecular spectroscopy bounds

Atomic and molecular spectroscopy provides another probe of the GUP — the idea is that the GUP modifies the energy levels of atoms and molecules, leading to shifts in the spectral lines that can be measured. The current bounds from spectroscopy experiments constrain the GUP parameter $\alpha$ to be smaller than $\sim 10^{10}$ — a bound but not a detection (Level B for the bounds; bib#56, bib#57).

### 8.3.3 Tabletop interferometry

Tabletop interferometry — using optical or atom interferometers to measure tiny displacements — provides a platform for testing the GUP and holographic noise. The idea is that the GUP modifies the uncertainty relation, leading to a minimum measurable displacement $\Delta x_{\min} \sim \ell_P$, which should be observable as a noise floor in the interferometer. The current experiments are not yet sensitive enough to probe Planck-scale effects, but the sensitivity is improving rapidly (Level C for the experimental feasibility; bib#56, bib#57, bib#58).

### 8.3.4 Quantum-limited measurement interpretation

The interpretation of quantum-limited measurements in the context of quantum gravity is subtle — the standard quantum limit (SQL) is a consequence of the Heisenberg uncertainty principle, but the GUP modifies the uncertainty relation and hence the SQL. The question of whether the GUP-modified SQL is observable is an open experimental question (Level C for the interpretation; bib#56, bib#57).

## 8.4 Spacetime-foam and holographic-noise searches

### 8.4.1 Hogan-style interferometric noise

Hogan-style holographic noise (§7.7.3) is the idea that the holographic principle implies a fundamental noise in the measurement of distances — the "holographic noise" that arises from the quantum fluctuations of the spacetime geometry at the Planck scale. The noise is expected to be observable in interferometric experiments — e.g., LIGO, atom interferometers — but the magnitude of the effect is model-dependent and no confirmed detection exists (Level D for holographic noise as a fundamental framework; Level C for the phenomenological predictions; bib#58).

### 8.4.2 Atom-interferometer geometry tests

Atom interferometers provide a platform for testing the quantum structure of spacetime — the idea is that the interferometer measures the phase difference between two atomic wave packets that have propagated along different paths, and the phase difference is sensitive to the spacetime geometry. The current experiments (e.g., MAGIS, AION) are not yet sensitive enough to probe Planck-scale effects, but the sensitivity is improving rapidly (Level C for the experimental feasibility; bib#58).

### 8.4.3 Optomechanical displacement noise

Optomechanical systems provide another platform for testing spacetime foam and holographic noise — the idea is that the mechanical oscillator's displacement noise is sensitive to the quantum fluctuations of the spacetime geometry. The current experiments are not yet sensitive enough to probe Planck-scale effects, but the sensitivity is improving rapidly (Level C for the experimental feasibility; bib#56, bib#57, bib#58).

### 8.4.4 Existing null results and model dependence

The existing null results from interferometric and optomechanical experiments constrain the spacetime-foam and holographic-noise models but do not rule them out entirely — the models have free parameters that can be adjusted to evade the bounds. The situation is analogous to the Lorentz-violation bounds: the models are constrained but not falsified (Level B for the null results; bib#54, bib#55, bib#56, bib#57, bib#58).

## 8.5 Analog gravity experiments

### 8.5.1 Unruh-effect analogs

The Unruh effect — the thermal radiation seen by an accelerated observer in flat spacetime — has been observed in analog systems, including Bose–Einstein condensates, optical fibers, and water waves. The analog systems reproduce the *kinematics* of quantum fields in curved spacetime — including the Bogoliubov transformation and the thermal spectrum — but they do not reproduce the *dynamics* of gravity itself (Level B for the analog framework; bib#52, bib#53).

### 8.5.2 Hawking-radiation analogs in fluids and optics

Hawking radiation — the thermal radiation emitted by a black-hole horizon — has been observed in analog systems, including Bose–Einstein condensates, optical fibers, and water waves. The analog systems reproduce the *kinematics* of quantum fields in curved spacetime — including the Hawking temperature and the thermal spectrum — but they do not reproduce the *dynamics* of gravity itself (Level B for the analog framework; bib#52, bib#53).

### 8.5.3 Bose–Einstein condensate horizons

Bose–Einstein condensates (BECs) provide a platform for analog-gravity experiments — the BEC can be configured to mimic a curved spacetime, with phonons playing the role of quantum fields and the BEC density playing the role of the metric. The BEC analogs have been used to study Hawking-like radiation, superradiance, and other quantum-field-theoretic effects in curved spacetime, but they do not probe quantum gravity per se — they probe the *formalism* of quantum field theory in curved spacetime (Level B for the analog framework; bib#52, bib#53).

### 8.5.4 Fiber-optical and water-wave analogs

Optical fibers and water waves provide additional platforms for analog-gravity experiments — the fiber can be configured to mimic a curved spacetime, with photons playing the role of quantum fields and the refractive index playing the role of the metric; the water wave can be configured to mimic a curved spacetime, with surface waves playing the role of quantum fields and the depth playing the role of the metric. The analogs have been used to study Hawking-like radiation and other quantum-field-theoretic effects in curved spacetime, but they do not probe quantum gravity per se (Level B for the analog framework; bib#52, bib#53).

### 8.5.5 What analogs do and do not prove

The analog systems are useful for testing the *formalism* of quantum field theory in curved spacetime — the Bogoliubov transformation, the renormalized stress tensor, the Hawking temperature — but they do not provide evidence for quantum gravity per se. The analogs reproduce the *kinematics* of quantum fields in curved spacetime but not the *dynamics* of gravity itself — they do not test the quantum structure of spacetime, the discreteness of geometry, or the information paradox (Level B for the analog framework; bib#52, bib#53).

## 8.6 Black-hole and strong-field observations

### 8.6.1 Event Horizon Telescope context

The Event Horizon Telescope (EHT) has imaged the shadows of the supermassive black holes M87* and Sgr A*, providing the first direct images of the black-hole horizon. The EHT observations are consistent with the GR predictions for the shadow size and shape, but they do not yet probe the quantum structure of the horizon — the resolution is insufficient to detect Planck-scale effects. The EHT provides a new window into the strong-field regime of gravity, and future observations (e.g., with the next-generation EHT) may probe the near-horizon quantum structure (Level B for the EHT observations; boundary D34).

### 8.6.2 Gravitational-wave ringdown

The ringdown of a black hole — the damped oscillations of the metric after a merger — is a potential probe of quantum gravity. The quasinormal modes of a black hole are determined by its mass, spin, and charge, and deviations from the GR predictions would signal new physics. The current LIGO/Virgo/KAGRA observations are consistent with GR, but the sensitivity is not yet sufficient to probe Planck-scale effects — the deviations are expected to be of order $(\ell_P/r_H)^2 \sim 10^{-76}$ for a stellar-mass black hole, far below the current sensitivity (Level B for the experimental status; boundary D35, D34).

### 8.6.3 Echo searches and near-horizon probes

Some quantum-gravity models predict *echoes* — repeated signals following the main gravitational-wave burst — arising from reflections off a quantum structure near the black-hole horizon. The echoes are a potential signature of near-horizon quantum effects — e.g., a firewall, a fuzzball, or a Planck-scale correction to the metric — and they have been searched for in LIGO/Virgo data. The current bounds are consistent with no echoes, but the sensitivity is limited and the models are highly speculative (Level C for the search; Level D for the models; boundary D34, D35).

### 8.6.4 X-ray and timing constraints

X-ray observations of black-hole binaries and active galactic nuclei provide constraints on the near-horizon structure — the idea is that the X-ray spectrum and timing properties are sensitive to the geometry of the accretion disk and the black-hole horizon. The current observations are consistent with the GR predictions, but the sensitivity is not yet sufficient to probe Planck-scale effects (Level B for the experimental status; boundary D34).

## 8.7 Cosmological probes

### 8.7.1 CMB and inflationary constraints

The cosmic microwave background (CMB) provides a probe of the early universe and a potential window into quantum gravity. The CMB power spectrum and polarization are consistent with the inflationary predictions, but the tensor-to-scalar ratio $r$ is constrained to be smaller than $\sim 0.06$ — a bound that constrains the inflationary energy scale to be below $\sim 10^{16}\ \mathrm{GeV}$, well below the Planck scale. The CMB does not yet probe quantum-gravity effects directly, but it provides constraints on the inflationary models that are motivated by quantum gravity (Level B for the CMB constraints; boundary D33).

### 8.7.2 Primordial gravitational waves

Primordial gravitational waves — the tensor perturbations of the metric generated during inflation — are a potential probe of quantum gravity. The amplitude and spectrum of the primordial gravitational-wave background depend on the inflationary model and on the quantum-gravity corrections to the inflaton dynamics. The current bounds from CMB polarization measurements (e.g., BICEP/Keck) are consistent with a small tensor-to-scalar ratio $r \lesssim 0.06$, which constrains the inflationary energy scale to be below $\sim 10^{16}\ \mathrm{GeV}$ — well below the Planck scale. Future experiments (e.g., CMB-S4, LiteBIRD) aim to improve this bound by an order of magnitude (Level B for the experimental status; boundary D33, D35).

### 8.7.3 Large-scale structure and non-Gaussianity

The large-scale structure of the universe — the distribution of galaxies and clusters — provides a probe of the early universe and a potential window into quantum gravity. The non-Gaussianity of the primordial fluctuations — the deviation from Gaussian statistics — is a potential signature of quantum-gravity effects, but the current bounds are consistent with Gaussian fluctuations. The large-scale structure does not yet probe quantum-gravity effects directly, but it provides constraints on the inflationary models that are motivated by quantum gravity (Level B for the experimental status; boundary D33).

### 8.7.4 Trans-Planckian sensitivity limits

The trans-Planckian problem (§7.8.4) is the observation that the modes that are observable in the CMB today were once at sub-Planckian wavelengths during inflation — wavelengths shorter than the Planck length. This raises the question of whether the standard treatment of inflationary fluctuations (which assumes a Bunch–Davies vacuum in quasi-de Sitter space) is valid, or whether quantum-gravity effects modify the initial conditions. The current understanding is that the effect is small — the trans-Planckian modes are redshifted to observable scales by the exponential expansion of inflation — but it is not zero, and some models predict observable signatures (Level C for the trans-Planckian problem; boundary D33).

## 8.8 Experimental methodology

### 8.8.1 Calibration and systematic uncertainty

The calibration and systematic uncertainty of quantum-gravity experiments are critical — the effects are extremely small, and systematic errors can easily swamp the signal. The current experiments (e.g., LIGO, atom interferometers, optomechanical cavities) have achieved impressive precision, but the systematic uncertainties are still the dominant source of error. The methodology of quantum-gravity experiments is therefore as important as the physics itself (Level B for the methodological status; bib#54, bib#55, bib#56, bib#57, bib#58).

### 8.8.2 Model-dependent bounds

The bounds on quantum-gravity models are *model-dependent* — they apply only to the specific models that have been considered, and they may not apply to other models. The situation is analogous to the Lorentz-violation bounds: the models are constrained but not falsified. The challenge for experimental quantum gravity is to develop *model-independent* bounds — bounds that apply to all possible quantum-gravity models, not just the ones that have been considered (Level C for the model-dependence; bib#54, bib#55).

### 8.8.3 Null-result reporting

The reporting of null results is a critical aspect of experimental quantum gravity — the negative results are just as important as the positive ones, and they provide constraints on the models. The current practice is to report null results as bounds on the parameter space of the models, and this is the correct approach. The challenge is to ensure that the bounds are robust — that they are not artifacts of the analysis or the model assumptions (Level B for the null-result reporting; bib#54, bib#55).

### 8.8.4 Future facilities: LISA, atom interferometers, optical clocks

The future prospects for experimental quantum gravity are bright — the planned LISA space-based gravitational-wave detector, the next-generation atom interferometers (e.g., MAGIS, AION), and the optical clocks (e.g., the Sr lattice clock) provide new windows into the quantum structure of spacetime. The LISA will probe the low-frequency gravitational-wave band, where the quantum-gravity effects may be larger; the atom interferometers will probe the quantum structure of spacetime at the atomic scale; the optical clocks will probe the gravitational redshift and the spacetime geometry with unprecedented precision (Level C for the future prospects; bib#54, bib#55, bib#56, bib#57, bib#58).

## 8.9 Evidence classification

### 8.9.1 Established semiclassical phenomena

The *established* semiclassical phenomena are those that have been observed and are well-understood theoretically: (i) the Unruh effect — the thermal radiation seen by an accelerated observer — has been observed in analog systems; (ii) the Hawking radiation — the thermal radiation emitted by a black-hole horizon — has been observed in analog systems; (iii) the particle creation in curved spacetime — the Bogoliubov transformation — is well-understood theoretically and has been observed in analog systems. These are *semiclassical* phenomena — they involve quantum fields in curved spacetime but not quantum gravity per se (Level A for the semiclassical phenomena; bib#52, bib#53).

### 8.9.2 Strong indirect constraints

The *strong indirect constraints* are the bounds on quantum-gravity models that have been derived from observations: (i) the Lorentz-violation bounds from gamma-ray bursts, AGN, and cosmic rays; (ii) the GUP bounds from optomechanical and atom-interferometric experiments; (iii) the holographic-noise bounds from interferometric experiments; (iv) the gravitational-wave dispersion bounds from LIGO/Virgo. These are *indirect* constraints — they constrain the models but do not confirm them (Level B for the indirect constraints; bib#54, bib#55, bib#56, bib#57, bib#58).

### 8.9.3 Model-dependent predictions

The *model-dependent predictions* are the specific predictions of particular quantum-gravity models: (i) the GUP-modified uncertainty relation; (ii) the holographic noise; (iii) the spacetime-foam fluctuations; (iv) the echoes from near-horizon quantum structure; (v) the gravitational entanglement. These are *model-dependent* — they apply only to the specific models that have been considered, and they may not apply to other models (Level C for the model-dependent predictions; bib#54, bib#55, bib#56, bib#57, bib#58).

### 8.9.4 Speculative signatures

The *speculative signatures* are the most exotic predictions of quantum gravity: (i) the gravitational entanglement — the observation that two quantum systems interacting gravitationally should become entangled; (ii) the vacuum birefringence — the rotation of the polarization plane of light propagating through the quantum vacuum; (iii) the spacetime foam — the quantum fluctuations of the spacetime geometry at the Planck scale; (iv) the holographic noise — the fundamental noise in the measurement of distances. These are *speculative* — they are not yet supported by any observational evidence, and they may never be (Level D for the speculative signatures; bib#54, bib#55, bib#56, bib#57, bib#58).

## 8.10 Level-3 leaf topics — experimental ledger

The following leaf topics (TOC_AND_ALLOCATION §8.10) provide a compact index of the experimental foundations and measurement of Part 8. Each entry names the key experiment or observable and points to the section carrying the detailed treatment.

- **8.10.1 Detection status.** 8.10.1.1 — No confirmed direct quantum-gravity detection; §8.1.1.
- **8.10.2 Dispersion tests.** 8.10.2.1 — GRB, AGN, cosmic-ray, neutrino, and GW timing; §8.2.1–8.2.5.
- **8.10.3 Minimal-length tests.** 8.10.3.1 — Optomechanics, spectroscopy, and interferometry; §8.3.1–8.3.4.
- **8.10.4 Foam/noise tests.** 8.10.4.1 — Holographic noise and geometry fluctuations; §8.4.1–8.4.4.
- **8.10.5 Analog experiments.** 8.10.5.1 — Unruh/Hawking analogs in fluids, optics, BECs; §8.5.1–8.5.5.
- **8.10.6 Black-hole observations.** 8.10.6.1 — EHT, ringdown, echoes, and timing; §8.6.1–8.6.4.
- **8.10.7 Cosmological probes.** 8.10.7.1 — CMB, primordial GWs, and non-Gaussianity; §8.7.1–8.7.4.
- **8.10.8 Precision methodology.** 8.10.8.1 — Calibration, systematics, and null results; §8.8.1–8.8.4.
- **8.10.9 Future facilities.** 8.10.9.1 — LISA, atom interferometers, clocks, optomechanics; §8.8.4.
- **8.10.10 Evidence classes.** 8.10.10.1 — Established, constrained, model-dependent, speculative; §8.9.1–8.9.4.
- **8.10.11 Experimental pitfalls.** 8.10.11.1 — Backgrounds, model dependence, and overclaiming; §8.8.2, §8.8.3.
- **8.10.12 Cross-domain tests.** 8.10.12.1 — D35 GW, D44 AMO, D41 methods handoffs; §8.6, §8.7.
- **8.10.13 Data interpretation.** 8.10.13.1 — Bounds versus discovery claims; §8.1.3, §8.8.3.
- **8.10.14 Reproducibility.** 8.10.14.1 — Collaboration, calibration, and archival data; §8.8.1.
- **8.10.15 Sensitivity estimates.** 8.10.15.1 — Planck-scale reach and realistic limits; §8.1.2, §8.8.4.
- **8.10.16 Analog validity.** 8.10.16.1 — Kinematic versus dynamical analogy; §8.5.5.
- **8.10.17 Astrophysical uncertainties.** 8.10.17.1 — Source modeling and propagation effects; §8.2, §8.6.
- **8.10.18 Experimental bibliography hooks.** 8.10.18.1 — Collaboration papers and instrument references; plan/BIBLIOGRAPHY.md.
- **8.10.19 Open experimental questions.** 8.10.19.1 — What would constitute evidence; §8.1.1, §8.9.
- **8.10.20 Experiment index plan.** 8.10.20.1 — Observable, apparatus, bound, and status; Part 8 sections.

---

*Part 8 is now complete (§§8.1–8.10). Installment 10 begins Part 9 — Applications and Technological Implementations (~4,000 words).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        46 — Quantum Gravity
CURRENT DOCUMENT ID:   PHYS-D46
CURRENT PART:          8 (COMPLETE)
CURRENT CHAPTER:       Ch. 1–8 (Parts 1–8 complete)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.8, Inst-01); Part 2 complete
                       (§§2.1–2.5 Inst-01; §§2.6–2.13 Inst-02); Part 3 complete
                       (§§3.1–3.6 Inst-03; §§3.7–3.11 Inst-04); Part 4 complete
                       (§§4.1–4.11, Inst-05); Part 5 complete (§§5.1–5.12,
                       Inst-06); Part 6 complete (§§6.1–6.12, Inst-07); Part 7
                       complete (§§7.1–7.12, Inst-08); Part 8 complete
                       (§§8.1–8.10, Inst-09)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 9–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~71,000 cumulative of 75,000 target (~95%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md entries 1–68 (all D46 programs);
                       TOC_AND_ALLOCATION.md; STANDARDS_ADDENDUM.md
EQUATIONS DOCUMENTED:  (carried over from Parts 5–7); experimental observables
                       referenced by section
IMPORTANT CONCEPTS ESTABLISHED: no confirmed direct detection; indirect and
                       model-dependent constraints; bounds vs discovery;
                       Lorentz-invariance tests (GRB, AGN, cosmic rays,
                       neutrinos, GWs); minimal-length tests (GUP optomechanics,
                       spectroscopy, interferometry); spacetime-foam and
                       holographic-noise searches; analog gravity experiments
                       (Unruh, Hawking, BEC, fiber-optical, water-wave);
                       black-hole observations (EHT, ringdown, echoes, X-ray);
                       cosmological probes (CMB, primordial GWs, LSS,
                       non-Gaussianity, trans-Planckian); experimental
                       methodology (calibration, systematics, null results,
                       future facilities); evidence classification
                       (established, constrained, model-dependent,
                       speculative)
CROSS-REFERENCES CREATED: D17 (GR), D20 (QM), D21 (QFT), D24 (quantum info),
                       D25 (foundations), D33 (cosmology), D34 (BH physics),
                       D35 (GWs), D41 (AMO), D42 (computational), D44 (AMO),
                       D47 (string theory), D48 (dark sector)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: Inst-01 §2.2.3 "Sura Gupta" issue still flagged
                       (bibliography entry 68 confirms Suraj N. Gupta — name
                       correction pending errata or audit disposition);
                       Inst-05 avoids uncited names beyond bibliography (uses
                       generic attributions: Rovelli–Smolin 1995 spin networks,
                       Thiemann complexifier, Penrose transform, Witten 2003
                       twistor string, Pastawski–Yoshida–Harlow–Preskill haPPY —
                       these are described generically without bib# since not in
                       bibliography; flag for bibliography gap review at audit);
                       Inst-06 uses generic attributions for Magueijo–Smolin
                       rainbow gravity, Horowitz–Marolf quantum singularity
                       criterion, and Wetterich equation (described generically
                       without bib# since not in bibliography; flag for
                       bibliography gap review at audit);
                       Inst-07 uses generic attributions for Dirac quantization,
                       Wheeler 1955 spacetime foam, Connes noncommutative
                       geometry, Maldacena–Susskind ER=EPR, and Witten 2003
                       twistor string (described generically without bib# since
                       not in bibliography; flag for bibliography gap review at
                       audit);
                       Inst-08 uses generic attributions for Hawking–Penrose
                       singularity theorems, Hartle–Hawking no-boundary,
                       Vilenkin tunneling, Connes–Rovelli thermal time, and
                       Susskind complexity=time (described generically without
                       bib# since not in bibliography; flag for bibliography
                       gap review at audit);
                       Inst-09 uses generic attributions for Fermi-LAT,
                       H.E.S.S., MAGIC, VERITAS, Pierre Auger, Telescope Array,
                       Super-Kamiokande, IceCube, LIGO/Virgo/KAGRA, EHT,
                       BICEP/Keck, CMB-S4, LiteBIRD, MAGIS, AION, Sr lattice
                       clock (described generically without bib# since not in
                       bibliography; flag for bibliography gap review at audit)
WORKED EXAMPLES: (carried over from Inst-06; Part 8 is experimental/survey)
FIGURES THIS INSTALLMENT SERIES: Figure 1.1 (candidate microscopic structures,
                       Inst-01); Figure 2.1 (historical branching, Inst-02);
                       Figure 3.1 (light sheet / covariant entropy bound,
                       Inst-04 §3.7.2); Figure 5.1 (map of equations,
                       Inst-06 §5.3.4); Part 8 uses inline descriptions rather
                       than numbered figures
EXACT NEXT GENERATION TASK: Write PHYS-D46-Inst-10.md — Part 9:
                       Applications and Technological Implementations (~4,000
                       words), covering §9.1 quantum information technology
                       links, §9.2 precision measurement technology, §9.3
                       computational physics applications, §9.4 astrophysics
                       and cosmology applications, §9.5 fundamental-physics
                       crossovers, §9.6 technology readiness assessment per
                       TOC_AND_ALLOCATION.md.
```

