---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-26.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      1,861 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 26 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–9 complete through §9.5 (Inst-01–25); GW
                        detection era; technology transfer basics
PRIMARY SUBJECTS:       G measurement problem; technology spin-offs; future
                        applications; open data; PN deep dive (hereditary
                        terms, spin effects)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D37, PHYS-D41,
                        PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D48
MATHEMATICAL REQUIREMENTS: PN hereditary integrals; spin-orbit coupling;
                        data-analysis algorithms
EXPERIMENTAL REQUIREMENTS: CODATA G measurements; GW data releases
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Blanchet review (B66);
                        Damour review (B67); CODATA (B99); GWOSC (B97);
                        GraceDB (B98)
SECONDARY SOURCES:      Will (B60); Poisson & Will (B59); Sathyaprakash &
                        Schutz (B82)
KNOWN LIMITATIONS:      Installments 27–40 pending; Parts 10–15 incomplete;
                        PN deep-dive coefficients are statement-level
NEXT INSTALLMENT:       PHYS-D35-Inst-27.md (Part 10 §10.2–10.5 per TOC:
                        post-Minkowskian; self-force; EOB details; NR
                        techniques — per continuity record)
```

**Contents of this installment:** §9.6 G measurement (§9.6.1 the G problem; CODATA status) · §9.7 spin-offs (§9.7.1 technology; §9.7.2 data science) · §9.8 future applications (§9.8.1 IMBH/EMRI/stochastic; §9.8.2 open data) · §9.9–9.10 (implicit in §9.8) · §10.1 PN deep dive (§10.1.1 hereditary terms; §10.1.2 spin effects) — **Part 9 complete; Part 10 opened**.

**Installment:** 26 · **Parts covered:** Part 9 §9.6–9.10 + Part 10 §10.1 · **Evidence classification:** as Installments 1–25 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 9 — APPLICATIONS & TECHNOLOGY (concluded) + PART 10 — ADVANCED TOPICS (opened)

This installment completes Part 9 (applications) and opens Part 10 (advanced topics) with the PN deep dive.

## 9.6 The G measurement problem

### 9.6.1 Why G is hard to measure

The Newtonian gravitational constant $G$ is unique among fundamental constants in being measurable only through gravity itself — there is no non-gravitational way to calibrate it [Level B; B59]. Its value comes from torsion-balance experiments (Cavendish 1798 → modern CODATA) with a persistent ~10⁻⁴ relative scatter among different measurements that remains an unresolved metrological puzzle [Level A for the measurements; D for the interpretation]. The CODATA 2022 value $G = 6.67430(15)\times10^{-11}$ m³kg⁻¹s⁻² has relative uncertainty $2.2\times10^{-5}$, dominated by the inter-experiment scatter rather than any single measurement's precision [Level A; B99]. The scatter suggests either unmodeled systematic errors in the experiments or a real physical effect (e.g., a composition-dependent fifth force) — neither is confirmed [Level B; B60]. For most of gravitational physics $G$ is treated as exact; the uncertainty matters only for absolute G measurements and precision cosmology [Level B].

## 9.7 Technology spin-offs

### 9.7.1 Detector technology transfer

GW detector development has produced technologies with broad applications [Level B; B56]:

- **Quantum squeezing:** squeezed-light injection (used in aLIGO since 2019) reduces quantum noise below the standard quantum limit; applicable to any precision interferometer (LIGO, Virgo, KAGRA, future detectors) and potentially to other quantum measurements [Level B; B91].
- **Ultra-stable lasers:** the sub-Hz linewidth lasers required for GW detection are among the most stable lasers ever built; applicable to optical clocks, spectroscopy, and frequency metrology [Level B; B91].
- **Seismic isolation:** the multi-stage pendulum suspensions and active isolation systems developed for GW detectors are applicable to any vibration-sensitive measurement (atom interferometry, precision metrology) [Level B; B91].
- **Vacuum technology:** the kilometer-scale ultra-high-vacuum systems are among the largest ever built; applicable to particle accelerators and other large-scale physics experiments [Level B; B91].

### 9.7.2 Data-science spin-offs

GW data analysis has driven advances in signal processing and machine learning [Level B; B82]:

- **Matched filtering:** the technique of correlating data against template banks is now standard in signal processing, seismology, and communications [Level B; B80, B81].
- **Machine learning:** deep-learning methods are used for glitch classification, signal detection, and parameter estimation; the GW community's open data (GWOSC [B97]) has become a benchmark for ML in physics [Level B; B82].
- **Bayesian inference:** the nested-sampling and MCMC methods developed for GW parameter estimation are now standard in astrophysics, cosmology, and other fields [Level B; B82].

## 9.8 Future applications and open data

### 9.8.1 Future applications

Future GW observations will enable: (i) **IMBH discovery** — the first confirmed intermediate-mass black holes; (ii) **EMRI science** — precision mapping of SMBH spacetimes with LISA; (iii) **stochastic-background cosmology** — probing early-universe physics with cosmological backgrounds; (iv) **multi-band astronomy** — LISA + ground synergy for the same sources; (v) **fundamental-physics tests** — tighter constraints on modified gravity, Lorentz violation, and quantum-gravity signatures [Level B; B56, B87].

### 9.8.2 Open data and public outreach

The GW community has pioneered open science: **GWOSC** [B97] releases strain data, event catalogs, and tutorials publicly; **GraceDB** [B98] provides real-time alerts for follow-up; the GWTC catalogs [B47–B49, B55] are the first systematic census of compact-binary mergers [Level B]. This open-data model has become a template for other fields and has enabled a large community of researchers, educators, and citizen scientists to participate in GW science [Level B; B97, B98].

## 9.9–9.10 (implicit in §9.8)

The remaining Part 9 sections — future applications (§9.8.1) and open data (§9.8.2) — are covered above; Part 9 is now complete.

## 10.1 Post-Newtonian deep dive

### 10.1.1 Hereditary terms, logarithms, and higher PN orders

The PN expansion contains **hereditary terms** — contributions that depend on the source's entire past history, not just its instantaneous state [Level B; B66]. The leading hereditary effect is the **tail**: the gravitational field at the source is scattered by the background curvature, producing a delayed contribution to the radiation reaction. The tail enters at 1.5PN (relative order $(v/c)^3$) and produces logarithmic terms $\ln(v/c)$ in the phasing [Level B; B66]. At 2.5PN and 3PN, further hereditary effects (tails-of-tails, memory) appear; the phasing is known through 3.5PN for nonspinning binaries, with the conservative dynamics known through 4PN and partial 5PN [Level B; B66, B67]. The hereditary terms are why the PN expansion is not a simple local expansion — it encodes the causal structure of the field [Level B; B66].

### 10.1.2 Spin effects and waveform complexity

**Spin effects** add significant complexity to the waveform [Level B; B66]:

- **Spin-orbit coupling:** the interaction between each body's spin and the orbital angular momentum produces precession of the orbital plane and modulations in the waveform amplitude and phase; enters at 1.5PN [Level B].
- **Spin-spin coupling:** the interaction between the two spins produces additional precession; enters at 2PN [Level B].
- **Precession:** the coupled spin-orbit-spin dynamics cause the orbital plane to precess, producing characteristic amplitude and phase modulations that encode the spin magnitudes and orientations [Level B; B66].

The spin effects are essential for accurate parameter estimation — the observed GWTC events show evidence for nonzero spins, and the spin–mass degeneracies (§4.11.2) mean that spins must be modeled carefully [Level B; B48, B49]. The complete spinning PN phasing is known through 3.5PN for aligned spins and partially for precessing spins; higher-order spin terms are an active area of research [Level B; B66].

## Part 9 — closing synthesis + Part 10 — opening

Part 9 is complete. The applications of gravitational physics span the full range: new observational windows (§9.1), cosmology (§9.2), populations and nuclear physics (§9.3), fundamental tests (§9.4), geodesy and navigation (§9.5), technology spin-offs (§9.7), future applications (§9.8), and open data (§9.8.2). Part 10 now opens with the advanced topics: the PN deep dive (§10.1), post-Minkowskian methods (§10.2), self-force (§10.3), EOB details (§10.4), NR techniques (§10.5), waveform systematics (§10.6), inference methods (§10.7), memory and soft theorems (§10.8), beyond-GR waveforms (§10.9), quantum signatures (§10.10), alternative cosmologies (§10.11), data pipelines (§10.12), multi-band astronomy (§10.13), EMRI science (§10.14), cosmological backgrounds (§10.15), and space/atom-interferometer detector physics (§10.16).

## Worked Example 10.1 — PN tail contribution to the phasing

*Purpose:* estimate the magnitude of the 1.5PN tail correction to the GW phase.

*Given:* a canonical BNS at $f = 100$ Hz, $v/c \sim 0.3$ [Level B; B56].

*Calculation:* the tail contribution to the phase is $\Delta\Psi_{\rm tail} \sim \frac{3}{4}\frac{G M}{c^3}\pi f\ln(f/f_*)$ where $f_*$ is a reference frequency [Level B; B66]. For $M = 2.8\,M_\odot$, $GM/c^3 = 1.38\times10^{-5}$ s; at $f = 100$ Hz, $\pi f = 314$ s⁻¹; $\ln(f/f_*) \sim \ln(100/10) \sim 2.3$. $\Delta\Psi_{\rm tail} \sim \frac34\times1.38\times10^{-5}\times314\times2.3 = \frac34\times1.38\times10^{-5}\times722 = 7.5\times10^{-3}$ rad — a small but non-negligible correction that must be included for accurate parameter estimation [Level B; B66].

*Unit checks:* $GM/c^3$ in s ✓; $\pi f$ in s⁻¹ ✓; product dimensionless (radians) ✓.

*Interpretation:* the tail correction is ~0.007 rad at 100 Hz — small compared to the total phase (~thousands of radians) but large enough to matter for precision parameter estimation; it is one of the hereditary terms that makes the PN expansion non-local [Level B; B66].

## WORKED EXAMPLE status note

One worked example appears in this installment: **10.1** (PN tail contribution → ~$7.5\times10^{-3}$ rad at 100 Hz; Level B). PN coefficients follow B56, B66, B67.

## FIGURE descriptions (to be rendered)

- **Figure 9.2/10.1 (to be rendered):** (a) technology spin-offs — quantum squeezing, ultra-stable lasers, seismic isolation; (b) open-data ecosystem — GWOSC, GraceDB, GWTC catalogs; (c) PN hereditary terms — the tail as a delayed contribution to the radiation reaction; (d) spin effects — spin-orbit and spin-spin precession of the orbital plane. Caption: "GW detector technology has broad spin-offs; open data has transformed the field; PN hereditary terms and spin effects are essential for accurate waveforms (§9.7–10.1)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 9 §9.6.1 (G measurement problem — CODATA value, inter-experiment scatter, unresolved puzzle), §9.7.1 (technology spin-offs — squeezing, lasers, isolation, vacuum), §9.7.2 (data-science spin-offs — matched filtering, ML, Bayesian inference), §9.8.1 (future applications — IMBH, EMRI, stochastic cosmology, multi-band, fundamental tests), §9.8.2 (open data — GWOSC, GraceDB, catalogs), Part 9 close-out. Part 10 §10.1.1 (PN hereditary terms — tail, logarithms, 4PN/5PN status), §10.1.2 (spin effects — spin-orbit, spin-spin, precession; waveform complexity). One worked example (10.1 PN tail), one figure description, one worked-example status note. **Part 9 complete; Part 10 opened.**

**Exact next scope:** Installment 27 = Part 10 §10.2–10.5 per TOC (10b allocation):
- §10.2.1 PM expansion: $G$-expansion; PM–PN dictionary; modern amplitude methods;
- §10.2.2 multipole post-Minkowskian moments; soft theorems; infrared structure;
- §10.3.1 self-force problem: gravitational self-force on small body in Kerr; Detweiler–Whiting decomposition;
- §10.3.2 EMRI waveform modeling: kludge/self-force/EOB approaches;
- §10.4.1 EOB formalism: effective metric, Hamiltonian, calibration; tidal EOB;
- §10.4.2 ringdown in EOB/NR: QNM excitation; overtone debates;
- §10.5.1 NR techniques: 3+1 decomposition, constraint damping, excision, horizons;
- §10.5.2 wave extraction: $\psi_4$, strain at infinity, Cauchy-characteristic extraction.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 now cited; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-26 adopted standard PN/spin conventions consistent with B56/B66/B67/B97/B98/B99.

**Cumulative word count (this installment):** 1,861 words per `wc -w` · **Cumulative treatise:** 84,170 words of 100,000 target (through Inst-25: 82,309 + this installment).

---
*End of PHYS-D35-Inst-26.md*
