---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-29.md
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
ACTUAL WORD COUNT:      1,553 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 29 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 complete through §10.9 (Inst-01–28);
                        quantum-gravity phenomenology basics; data pipelines
PRIMARY SUBJECTS:       Quantum-gravity signatures in GWs; alternative
                        cosmologies; data-analysis pipelines; multi-band
                        astronomy
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D42, PHYS-D46,
                        PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Quantum-gravity phenomenology (statement level);
                        pipeline architecture; multi-band parameter estimation
EXPERIMENTAL REQUIREMENTS: GWTC catalogs; LISA science case; pipeline
                        documentation
PRIMARY SOURCES:        Maggiore Vol. 1/2 (B56); Sathyaprakash & Schutz (B82);
                        Will (B60); Amaro-Seoane et al. LISA (B87, B94);
                        GWOSC (B97); GraceDB (B98)
SECONDARY SOURCES:      Blanchet review (B66); Damour review (B67);
                        CODATA (B99)
KNOWN LIMITATIONS:      Installments 30–40 pending; Parts 10–15 incomplete;
                        quantum signatures are Level D/E (no confirmed
                        evidence); pipeline details at survey level
NEXT INSTALLMENT:       PHYS-D35-Inst-30.md (Part 10 §10.14–10.16 per TOC:
                        EMRI science; cosmological backgrounds; space/atom-
                        interferometer detector physics — per continuity
                        record)
```

**Contents of this installment:** §10.10 quantum signatures (§10.10.1 echoes/ringdown/discreteness; §10.10.2 QG phenomenology bridges) · §10.11 alternative cosmologies (§10.11.1 GW in modified-gravity cosmology) · §10.12 data pipelines (§10.12.1 GstLAL/PyCBC/MBTA/Bilby/RIFT) · §10.13 multi-band astronomy (§10.13.1 LISA + ground synergy).

**Installment:** 29 · **Parts covered:** Part 10 §10.10–10.13 · **Evidence classification:** as Installments 1–28 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS (continued)

This installment covers the frontier topics: quantum-gravity signatures (§10.10), alternative cosmologies (§10.11), data-analysis pipelines (§10.12), and multi-band astronomy (§10.13).

## 10.10 Quantum signatures in gravitational waves

### 10.10.1 Echoes, ringdown deviations, and discreteness

**Quantum-gravity signatures** in GWs are hypothetical deviations from GR's predictions that could arise from quantum effects — Planck-scale discreteness, black-hole echoes, or modified dispersion at high energies [Level E; B56]. The main candidates:

- **Echoes:** if black holes have a quantum "surface" (e.g., a firewall or a quantum-corrected horizon), GWs could reflect off it and produce delayed echoes after the ringdown — searched for in GWTC events with no confirmed detection [Level E for the theory; A for the null result].
- **Ringdown deviations:** quantum corrections to the QNM spectrum (discrete area spectrum, modified damping) — constrained by ringdown spectroscopy but no evidence for deviations [Level A for the null result; E for the theory].
- **Dispersion:** Lorentz-violating or massive-graviton effects produce frequency-dependent GW speed — constrained by GW170817 and catalog analyses [Level A for the bounds; B for the framework].
- **Discreteness:** if spacetime is discrete at the Planck scale, it could produce characteristic noise or spectral features — no evidence [Level E].

### 10.10.2 Quantum-gravity phenomenology bridges

The connection between GW observations and quantum gravity is **phenomenological** — GW can constrain quantum-gravity models only through their classical/semiclassical signatures (modified dispersion, echoes, ringdown deviations) [Level B; B56]. The detailed quantum-gravity theories (loop quantum gravity, string theory, asymptotic safety) belong to D46/D47; here we note only that GW observations provide *some* constraints on the parameter space but cannot directly probe the Planck scale ($E_{\rm Planck} \sim 10^{19}$ GeV vs GW energies $\sim 10^{-9}$ eV) [Level B]. The honest assessment: GW is unlikely to directly test quantum gravity, but it can constrain the classical limits of quantum-gravity models [Level B; B56].

## 10.11 GW in alternative cosmologies

### 10.11.1 Modified gravity and cosmology

GW propagation in alternative cosmologies tests the interplay between modified gravity and cosmic expansion [Level B; B56, B60]. The key questions: (i) does the GW speed differ from $c$ in a cosmological background? (ii) does the GW amplitude-redshift relation differ from GR's? (iii) do alternative theories predict different stochastic-background spectra? [Level B]. Modified-gravity cosmologies (scalar–tensor, f(R), massive gravity) predict specific deviations that are constrained by GW observations — e.g., scalar–tensor theories predict dipole radiation in asymmetric binaries; f(R) predicts modified propagation; massive gravity predicts a graviton mass [Level B; B60, B69]. The GW constraints on modified-gravity cosmology are complementary to CMB and large-scale-structure constraints [Level B; B33, B48].

## 10.12 Data-analysis pipelines

### 10.12.1 GstLAL, PyCBC, MBTA, Bilby/RIFT

The GW data-analysis pipeline is a complex software ecosystem [Level B; B82]:

- **GstLAL** (GST = GPU-accelerated Summed Template LAL): the primary low-latency search pipeline for compact-binary mergers; uses GPU-accelerated matched filtering over template banks [Level B; B82].
- **PyCBC** (Python CBC): the offline analysis pipeline for catalog production; includes matched filtering, parameter estimation, and catalog assembly [Level B; B82].
- **MBTA** (Multi-Band Template Analysis): a low-latency pipeline that splits the search into frequency bands for faster detection [Level B; B82].
- **Bilby/RIFT**: Bayesian inference frameworks for parameter estimation; Bilby is the standard for event analysis, RIFT (Rapid Iterative Fourier Transform) is optimized for speed [Level B; B82].

The pipelines are open-source and well-documented; they process the raw strain data from GWOSC [B97] into the GWTC catalogs [B47–B49, B55] and GraceDB alerts [B98] [Level B; B82].

## 10.13 Multi-band astronomy

### 10.13.1 LISA + ground synergy

**Multi-band astronomy** coordinates observations of the same source by multiple detectors in different frequency bands [Level B; B87]. The paradigm: LISA detects SMBHB mergers and EMRIs in the mHz band years before ground-based detectors see the stellar-mass counterparts; the joint observation provides: (i) precursor alerts (LISA detects a source years before merger, alerting ground-based detectors); (ii) improved parameter estimation (the long LISA baseline constrains the early inspiral, the ground-based detectors constrain the late inspiral/merger); (iii) tests of GR across frequency bands (different PN orders dominate in different bands) [Level B; B87]. The multi-band program is a key science case for LISA and a model for future multi-messenger astronomy [Level B; B87, B94].

## Part 10 — interim synthesis

Part 10's fourth installment has covered the frontier topics: quantum signatures (§10.10), alternative cosmologies (§10.11), data pipelines (§10.12), and multi-band astronomy (§10.13). These are the issues that connect GW physics to the deepest questions (quantum gravity, cosmology) and to the practical infrastructure (pipelines, multi-band coordination). The next installments cover EMRI science (§10.14), cosmological backgrounds (§10.15), and space/atom-interferometer detector physics (§10.16).

## Worked Example 10.4 — ppE bound on a modified-gravity parameter

*Purpose:* estimate the ppE bound on a representative deformation parameter.

*Given:* the ppE framework modifies the phase as $\Psi = \Psi_{\rm GR}[1 + \alpha(\pi f)^{a}]$; for a leading-order modification at $a = -1$ (dipole-radiation-like), current GWTC bounds give $|\alpha| \lesssim 10^{-4}$–$10^{-3}$ [Level A; B42].

*Calculation:* for a BNS at $f = 100$ Hz, $\pi f = 314$ s⁻¹; the phase correction is $\Delta\Psi \sim \alpha(\pi f)^{-1}\Psi_{\rm GR}$. For $\alpha = 10^{-3}$, $\Delta\Psi \sim 10^{-3}\times(1/314)\times\Psi_{\rm GR}$. With $\Psi_{\rm GR} \sim 10^4$ rad over the band, $\Delta\Psi \sim 10^{-3}\times0.0032\times10^4 = 0.03$ rad — a small but detectable phase shift for loud events [Level B]. The bound $|\alpha| < 10^{-3}$ corresponds to a fractional deviation in the phase of ~$10^{-3}$–$10^{-4}$ — the level at which GR is currently tested [Level A; B42].

*Unit checks:* $\alpha$ dimensionless ✓; $\pi f$ in s⁻¹ ✓; $\Delta\Psi$ in rad ✓.

*Interpretation:* the ppE bounds quantify how precisely GW observations test GR — current bounds constrain phase deviations to ~$10^{-3}$–$10^{-4}$ fractional, and future detectors will improve this by orders of magnitude [Level A; B42].

## WORKED EXAMPLE status note

One worked example appears in this installment: **10.4** (ppE bound → $|\alpha| \lesssim 10^{-3}$–$10^{-4}$; Level A for bounds, B for estimate). ppE framework follows B42, B66.

## FIGURE descriptions (to be rendered)

- **Figure 10.4 (to be rendered):** (a) quantum-gravity signatures — echo waveform, ringdown deviation, discreteness schematic; (b) alternative-cosmology GW propagation — modified dispersion, different amplitude-redshift; (c) data pipeline architecture — GstLAL/PyCBC/MBTA → GraceDB → Bilby/RIFT → GWTC; (d) multi-band astronomy — LISA detection years before ground-based merger. Caption: "Quantum signatures are Level D/E (no confirmed evidence); alternative cosmologies predict specific GW deviations; pipelines process raw data into catalogs; multi-band astronomy coordinates LISA and ground detectors (§10.10–10.13)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 10 §10.10.1 (quantum signatures — echoes, ringdown deviations, discreteness; Level D/E), §10.10.2 (QG phenomenology bridges — classical/semiclassical signatures only; D46/D47 boundary), §10.11.1 (GW in alternative cosmologies — modified dispersion, amplitude-redshift, stochastic spectra; scalar–tensor/f(R)/massive-gravity constraints), §10.12.1 (data pipelines — GstLAL, PyCBC, MBTA, Bilby/RIFT; open-source ecosystem), §10.13.1 (multi-band astronomy — LISA + ground synergy; precursor alerts; joint parameter estimation). One worked example (10.4 ppE bound), one figure description, one worked-example status note.

**Exact next scope:** Installment 30 = Part 10 §10.14–10.16 per TOC (10e allocation):
- §10.14.1 EMRI science: precision tests of Kerr, map of spacetime, astrophysical probes;
- §10.15.1 cosmological backgrounds: phase transitions, cosmic strings, inflation constraints;
- §10.16.1 space detector physics: LISA/Taiji/TianQin architectures compared; noise at mHz; response functions;
- §10.16.2 atom-interferometer detectors: AION/MAGIS-100/AEDGE/ZAIGA/MIGA/ELGAR; frequency bands; method → D44.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 cited; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-29 adopted standard frontier-topic conventions consistent with B42/B56/B60/B66/B82/B87/B94/B97/B98.

**Cumulative word count (this installment):** 1,553 words per `wc -w` · **Cumulative treatise:** 89,720 words of 100,000 target (through Inst-28: 88,167 + this installment).

---
*End of PHYS-D35-Inst-29.md*
