---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-28.md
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
ACTUAL WORD COUNT:      1,913 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 28 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 complete through §10.5 (Inst-01–27);
                        waveform models; inference methods; noise analysis
PRIMARY SUBJECTS:       Waveform systematics and surrogates; Fisher vs
                        Bayesian inference; glitches and non-Gaussian noise;
                        GW memory and soft theorems; beyond-GR waveforms
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D34, PHYS-D42, PHYS-D46, PHYS-D48
MATHEMATICAL REQUIREMENTS: Error propagation; hierarchical modeling;
                        non-Gaussian statistics; amplitude methods (statement)
EXPERIMENTAL REQUIREMENTS: GWTC catalogs; glitch classifications; memory
                        searches; ppE bounds
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Cutler & Flanagan (B80); Finn
                        (B81); Sathyaprakash & Schutz (B82); Blanchet review
                        (B66); Will (B60)
SECONDARY SOURCES:      Poisson & Will (B59); Damour review (B67);
                        GWOSC (B97); GraceDB (B98)
KNOWN LIMITATIONS:      Installments 29–40 pending; Parts 10–15 incomplete;
                        memory and soft theorems are Level C/D (theory
                        strong, detection prospects weak)
NEXT INSTALLMENT:       PHYS-D35-Inst-29.md (Part 10 §10.10–10.13 per TOC:
                        quantum signatures; alternative cosmologies; data
                        pipelines; multi-band astronomy — per continuity
                        record)
```

**Contents of this installment:** §10.6 systematics (§10.6.1 waveform systematics; §10.6.2 surrogates) · §10.7 inference (§10.7.1 Fisher vs Bayesian; §10.7.2 glitches) · §10.8 memory (§10.8.1 linear/nonlinear memory; §10.8.2 soft theorems) · §10.9 beyond-GR waveforms (§10.9.1 scalar/extra polarizations/dispersion; §10.9.2 ppE).

**Installment:** 28 · **Parts covered:** Part 10 §10.6–10.9 · **Evidence classification:** as Installments 1–27 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS (continued)

This installment covers the practical and theoretical challenges of waveform modeling and inference: systematics (§10.6), inference methods (§10.7), memory and soft theorems (§10.8), and beyond-GR waveforms (§10.9).

## 10.6 Waveform systematics and surrogates

### 10.6.1 Waveform systematics

**Waveform systematics** are the errors introduced by the approximations in the waveform models — PN truncation, NR resolution, calibration uncertainties, and hybridization errors [Level B; B56, B82]. These are distinct from statistical noise: they are *systematic* — they bias parameter estimates in a way that does not decrease with SNR [Level B]. The systematic error budget has three components: (i) **PN truncation** — the error from using a finite PN order (e.g., 3.5PN phase vs the exact answer); (ii) **NR resolution** — the error from finite numerical resolution in the calibration simulations; (iii) **calibration uncertainty** — the error from fitting NR waveforms with phenomenological or EOB models [Level B; B56, B82]. For loud events (high SNR), systematics can dominate over statistical errors — the "systematics wall" that limits how precisely source parameters can be measured [Level B; B82].

### 10.6.2 Surrogate and emulator models

**Surrogate models** are fast interpolants/emulators of expensive waveform evaluations — NR simulations, EOB integrations, or Bayesian inference runs [Level B; B56]. The **NRSurrogate** family (e.g., NRHybSur3dq8) uses Gaussian processes or singular-value decompositions to interpolate NR waveforms across parameter space, achieving ~ms evaluation times with NR-level accuracy [Level B]. Other surrogates include **Gaussian-process fits** to PN/EOB waveforms and **neural-network emulators** that learn the waveform manifold directly from data [Level B; B56]. The surrogates are essential for matched filtering (which requires millions of template evaluations) and for Bayesian inference (which requires thousands of likelihood evaluations per event) [Level B; B80, B82].

## 10.7 Inference methods

### 10.7.1 Fisher vs Bayesian inference

**Fisher-matrix inference** (§4.11.2) gives the Cramér–Rao lower bound on parameter uncertainties — fast, analytic, and reliable for high-SNR events with approximately Gaussian posteriors [Level B; B80]. **Bayesian inference** (§4.11.1) gives the full posterior — slower (MCMC or nested sampling) but exact within the model, handling multimodal posteriors, strong priors, and non-Gaussian noise [Level B; B82]. The choice depends on: (i) SNR (high → Fisher adequate; low → Bayesian needed); (ii) posterior shape (Gaussian → Fisher; multimodal/skewed → Bayesian); (iii) prior importance (weak → Fisher; strong → Bayesian); (iv) computational cost (Fisher is ~1000× faster) [Level B; B80, B82]. In practice, Fisher is used for quick error estimates and survey forecasts; Bayesian is the production standard for event analysis [Level B].

### 10.7.2 Glitches and non-Gaussian noise

**Glitches** are non-Gaussian transient noise artifacts in the detector data — instrumental transients (scattering, blips, whistles) and environmental disturbances (seismic, magnetic, acoustic) that can mimic GW signals [Level B; B82]. Glitch classes are cataloged (e.g., the Gravity Spy project) and mitigation strategies include: (i) data-quality vetoes (removing times with known glitches); (ii) glitch-subtraction algorithms (modeling and removing the glitch); (iii) robust statistics (using statistics less sensitive to outliers); (iv) multi-detector coincidence (requiring signals in multiple detectors) [Level B; B82]. Glitches are the dominant source of false alarms in single-detector searches and a major systematic in catalog analyses [Level B].

## 10.8 Gravitational-wave memory and soft theorems

### 10.8.1 Linear and nonlinear memory

**GW memory** is a permanent displacement of test particles after a GW passes — a DC offset in the strain [Level B; B56]. Two types: **linear (Zel'dovich–Polnarev) memory** — sourced by the time-integral of the news function, present for any asymmetric mass ejection; **nonlinear (Christodoulou) memory** — sourced by the energy carried away by the GWs themselves, a genuinely nonlinear GR effect [Level B]. Memory is a real prediction of GR but is extremely difficult to detect: the displacement is small (~$10^{-22}$–$10^{-21}$ strain) and at zero frequency where detector noise is high [Level B; B56]. Current searches place upper limits but no detection; memory is a target for third-generation detectors and LISA [Level B; B82]. The detectability status is Level C/D — theoretically well-motivated but observationally unconfirmed [Level B for the theory; D for the prospects].

### 10.8.2 Soft graviton theorems and infrared structure

The **soft theorems** relate the amplitude for emitting a soft (low-energy) graviton to the amplitude without it — a universal result that connects to the GW memory effect [Level B; B56]. The soft graviton theorem states that the soft factor is determined by the source's total energy and angular momentum — the same quantities that determine the memory displacement [Level B]. The **infrared structure** of gravity — the fact that the S-matrix is not well-defined without accounting for soft gravitons — is a deep feature connecting classical GR to quantum field theory [Level B; B56]. These topics are statement-level here; the detailed amplitude methods belong to the quantum-gravity literature (D46/D47) [Level B].

## 10.9 Beyond-GR waveforms

### 10.9.1 Scalar dipole radiation, extra polarizations, modified dispersion

Alternative theories predict waveform deviations beyond GR [Level B; B60, B66]:

- **Scalar dipole radiation:** scalar–tensor theories allow dipole radiation (absent in GR's quadrupole-only leading term), sourced by the difference in scalar charges — strongly constrained by PSR J1738+0333 (§8.6.2) and GWTC events [Level A; B29].
- **Extra polarizations:** scalar breathing, vector, and longitudinal modes (§7.5.2) — constrained by polarization tests [Level A; B42].
- **Modified dispersion:** frequency-dependent GW speed (graviton mass, Lorentz violation) — constrained by GW170817 and catalog analyses [Level A; B42, B46].

### 10.9.2 The ppE framework

The **parametrized post-Einsteinian (ppE) framework** (§6.6.2) modifies the waveform phase and amplitude with phenomenological correction terms:

$$\Psi(f) = \Psi_{\rm GR}(f)\left[1 + \sum_i \alpha_i (\pi f)^{a_i}\right], \quad \mathcal{A}(f) = \mathcal{A}_{\rm GR}(f)\left[1 + \sum_i \beta_i (\pi f)^{b_i}\right],$$

where $\alpha_i, \beta_i$ are deformation parameters and $a_i, b_i$ are theory-dependent exponents [Level B; B66]. The ppE framework is theory-agnostic — it parameterizes *any* deviation from GR without committing to a specific alternative — and has been used to place bounds on deviations using GWTC events [Level A for the measurements; B for the framework]. Current bounds are consistent with GR [Level A].

## Part 10 — interim synthesis

Part 10's third installment has covered the practical and theoretical challenges: waveform systematics and surrogates (§10.6), inference methods (§10.7), memory and soft theorems (§10.8), and beyond-GR waveforms (§10.9). These are the issues that determine how precisely GW observations can test GR and measure source parameters. The next installments cover quantum signatures (§10.10), alternative cosmologies (§10.11), data pipelines (§10.12), multi-band astronomy (§10.13), EMRI science (§10.14), cosmological backgrounds (§10.15), and space/atom-interferometer detector physics (§10.16).

## Worked Example 10.3 — Waveform systematic vs statistical error for a loud event

*Purpose:* estimate when waveform systematics dominate statistical errors.

*Given:* a loud BBH event with network SNR $\rho \sim 30$ [Level B; B40].

*Analysis:* the statistical parameter uncertainty scales as $\sigma_\theta \sim 1/\rho$; the systematic uncertainty is roughly independent of SNR (it is a property of the waveform model, not the noise). For a loud event, the statistical error is small ($\sim 1/30 \sim 3\%$) and the systematic error (from PN truncation, NR resolution, calibration) can be comparable or larger — the "systematics wall" [Level B; B82]. For example, the chirp-mass uncertainty from a 3.5PN template might be ~$10^{-4}$ statistically but ~$10^{-3}$ systematically — a factor ~10 degradation [Level B; B56]. This is why waveform accuracy is a limiting factor for precision tests of GR and for standard-siren cosmology [Level B].

*Unit checks:* $\sigma_\theta$ dimensionless or in parameter units ✓; SNR dimensionless ✓.

*Interpretation:* waveform systematics are the dominant error budget for loud events — the reason why improving waveform models (higher PN order, better NR calibration, more accurate surrogates) is a top priority for the field [Level B; B56, B82].

## WORKED EXAMPLE status note

One worked example appears in this installment: **10.3** (waveform systematic vs statistical error — systematics wall for loud events; Level B). Systematics estimates follow B56, B80, B82.

## FIGURE descriptions (to be rendered)

- **Figure 10.3 (to be rendered):** (a) waveform systematic error budget — statistical vs systematic contributions vs SNR; (b) surrogate model architecture — NR waveforms → Gaussian-process interpolation → fast evaluation; (c) glitch classification — time-frequency spectrograms of different glitch classes; (d) beyond-GR waveform — GR vs scalar-tensor dipole radiation phase difference. Caption: "Waveform systematics limit precision for loud events; surrogates enable fast inference; glitches are the dominant non-Gaussian noise; beyond-GR waveforms predict specific deviations (§10.6–10.9)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 10 §10.6.1 (waveform systematics — PN truncation, NR resolution, calibration; systematic vs statistical error; systematics wall), §10.6.2 (surrogate/emulator models — NRSurrogate, Gaussian processes, neural networks; speed vs accuracy), §10.7.1 (Fisher vs Bayesian — when each applies; error budget), §10.7.2 (glitches — classes, mitigation, catalog impact), §10.8.1 (GW memory — linear/nonlinear; detectability Level C/D), §10.8.2 (soft theorems — graviton soft factor, infrared structure, memory connection), §10.9.1 (beyond-GR — scalar dipole, extra polarizations, modified dispersion), §10.9.2 (ppE framework — parameterized deviations, current bounds). One worked example (10.3 systematics wall), one figure description, one worked-example status note.

**Exact next scope:** Installment 29 = Part 10 §10.10–10.13 per TOC (10d allocation):
- §10.10.1 quantum signatures in GW: echoes, ringdown deviations, discreteness — Level D/E;
- §10.10.2 quantum gravity phenomenology bridges → D46/D47; what GW can/cannot test;
- §10.11.1 GW in alternative cosmologies: modified gravity cosmology → D33/D48;
- §10.12.1 data-analysis pipelines: GstLAL, PyCBC, MBTA, Bilby/RIFT; open data;
- §10.13.1 multi-band astronomy: LISA + ground synergy; joint parameter estimation.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 cited; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-28 adopted standard inference/beyond-GR conventions consistent with B42/B56/B60/B66/B80–B82.

**Cumulative word count (this installment):** 1,913 words per `wc -w` · **Cumulative treatise:** 88,167 words of 100,000 target (through Inst-27: 86,254 + this installment).

---
*End of PHYS-D35-Inst-28.md*
