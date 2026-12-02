---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-30.md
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
ACTUAL WORD COUNT:      1,677 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 30 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 complete through §10.13 (Inst-01–29);
                        EMRI physics; space-detector design; atom
                        interferometry basics
PRIMARY SUBJECTS:       EMRI science case; cosmological GW backgrounds;
                        space detector physics (LISA/Taiji/TianQin); atom-
                        interferometer detectors
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D48
MATHEMATICAL REQUIREMENTS: Kerr geodesics; stochastic-signal statistics;
                        space-interferometer response; atom-optics basics
EXPERIMENTAL REQUIREMENTS: LISA science case; atom-interferometer R&D
PRIMARY SOURCES:        Maggiore Vol. 1/2 (B56); Amaro-Seoane et al. LISA
                        (B87, B94); Dimopoulos et al. (B83); Hogan & Kasevich
                        (B84); Badurina et al. ELGAR (B85); Kawamura et al.
                        DECIGO (B90); Taiji (B103); TianQin (B104)
SECONDARY SOURCES:      Sathyaprakash & Schutz (B82); Will (B60);
                        CODATA (B99)
KNOWN LIMITATIONS:      Installments 31–40 pending; Parts 11–15 incomplete;
                        EMRI waveform accuracy is an open problem; atom-
                        interferometer GW detection is not yet demonstrated
NEXT INSTALLMENT:       PHYS-D35-Inst-31.md (Part 11 per TOC: comparative
                        analysis vs D01/D16/D17/D31–D34/D42/D44/D46–D49 —
                        per continuity record)
```

**Contents of this installment:** §10.14 EMRI science (§10.14.1 precision Kerr tests, spacetime mapping) · §10.15 cosmological backgrounds (§10.15.1 phase transitions, cosmic strings, inflation) · §10.16 detector physics (§10.16.1 space detectors LISA/Taiji/TianQin; §10.16.2 atom interferometers) — **Part 10 complete**.

**Installment:** 30 · **Parts covered:** Part 10 §10.14–10.16 — **Part 10 complete** · **Evidence classification:** as Installments 1–29 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS (concluded)

This installment completes Part 10 with the EMRI science case (§10.14), cosmological backgrounds (§10.15), and detector physics for space and atom interferometers (§10.16).

## 10.14 EMRI science

### 10.14.1 Precision tests of Kerr and spacetime mapping

**Extreme mass-ratio inspirals (EMRIs)** — stellar-mass objects spiraling into supermassive black holes ($q \sim 10^{-4}$–$10^{-7}$) — are LISA's flagship science case [Level B; B87, B94]. An EMRI produces a long ($\sim$ years), highly relativistic signal that maps the spacetime geometry of the central black hole with exquisite precision [Level B]. The science case includes:

- **Precision Kerr tests:** the EMRI waveform encodes the central BH's mass, spin, and higher multipole moments; deviations from the Kerr prediction would signal new physics (scalar fields, modified gravity, or a non-BH central object) [Level B; B87].
- **Spacetime mapping:** the long inspiral samples the BH's spacetime over many orbits, providing a "map" of the strong-field geometry that is inaccessible to any other probe [Level B; B94].
- **Astrophysical probes:** EMRI rates constrain the population of stellar-mass objects near SMBHs, the dynamics of galactic nuclei, and the formation history of SMBHs [Level B; B87].
- **Cosmology:** EMRIs at high redshift ($z \sim 10$) probe the early universe and the growth of SMBHs [Level B; B87].

The challenge is waveform accuracy: the self-force problem (§10.3) must be solved to sufficient precision for LISA data analysis; current kludge models are not yet adequate [Level B; B56].

## 10.15 Cosmological backgrounds

### 10.15.1 Phase transitions, cosmic strings, and inflation

**Cosmological GW backgrounds** probe the early universe at energies $\gg$ TeV, inaccessible to any other probe [Level B; B56]. The main sources:

- **Inflation:** quantum fluctuations stretched to cosmic scales produce a nearly scale-invariant background; the amplitude and tilt constrain inflationary models [Level B; B56]. CMB observations (BICEP/Keck, Planck) constrain $r < 0.03$–$0.06$, which bounds the inflationary GW background [Level A for the CMB limits; B for the GW connection].
- **Phase transitions:** first-order phase transitions in the early universe produce a stochastic background peaked at a frequency determined by the transition temperature; the amplitude and spectrum constrain beyond-Standard-Model physics [Level B; B56].
- **Cosmic strings:** topological defects produce a background from string loops and cusps; the amplitude constrains the string tension $G\mu$ [Level B; B56]. Pulsar timing and CMB constrain $G\mu \lesssim 10^{-11}$–$10^{-7}$ depending on the model [Level A for the limits; B for the models].
- **Preheating and other early-universe processes:** particle production, tachyonic instability, and other non-equilibrium processes can produce backgrounds [Level B; B56].

The detection prospects: ground-based interferometers (LIGO/Virgo/KAGRA) constrain the high-frequency band; PTAs constrain the nHz band; LISA will probe the mHz band where cosmological backgrounds are expected to be strongest [Level B; B87, B88].

## 10.16 Detector physics

### 10.16.1 Space detectors: LISA, Taiji, TianQin

**Space-based GW detectors** avoid seismic and gravity-gradient noise by operating in space [Level B; B87, B94]. The three major missions:

- **LISA** (ESA, ~2035): three spacecraft in a triangular formation with 2.5 million km arms; sensitive to 0.1–100 mHz; the flagship mHz detector [Level B; B87, B94].
- **Taiji** (China, ~2035): similar architecture to LISA but in a different orbit (heliocentric, ~20° ahead of Earth); comparable sensitivity [Level B; B103].
- **TianQin** (China, ~2030s): geocentric orbit (Earth-Moon Lagrange point); different sensitivity profile, optimized for specific sources [Level B; B104].

The space-detector response is frequency-dependent (arms comparable to wavelength) and computed via **time-delay interferometry (TDI)** — a laser-ranging technique that cancels laser frequency noise by combining measurements with appropriate time delays [Level B; B87, B94]. The noise at mHz is dominated by acceleration noise (test-mass disturbances) and shot noise (photon counting) [Level B].

### 10.16.2 Atom-interferometer detectors

**Atom-interferometer GW detectors** use cold atoms as test masses, offering a complementary approach to laser interferometry [Level B; B83–B85]. The concept: atom interferometers measure the phase shift $\Delta\phi = k_{\rm eff}\cdot\Delta x$ caused by the GW strain; the atoms are in free fall (like the test masses in LIGO) but are manipulated by laser pulses [Level B; B83, B84]. The proposed detectors — **AION**, **MAGIS-100**, **AEDGE**, **ZAIGA**, **MIGA**, **ELGAR** [B83–B85] — cover different frequency bands (from ~0.1 Hz to ~10 Hz for ground-based, and ~mHz for space-based concepts) and offer different noise characteristics (atom shot noise vs optical shot noise) [Level B]. No atom-interferometer GW detection has been demonstrated as of the research cutoff — these are R&D-stage concepts [Level B; B83–B85]. The method is cross-referenced to D44 (AMO experimental physics) for the detailed atom-optics [Level B].

## Part 10 — closing synthesis

Part 10 is complete. The advanced topics of gravitational physics span the full depth of the field: PN deep dive (§10.1), PM methods (§10.2), self-force (§10.3), EOB details (§10.4), NR techniques (§10.5), waveform systematics and surrogates (§10.6), inference methods (§10.7), memory and soft theorems (§10.8), beyond-GR waveforms (§10.9), quantum signatures (§10.10), alternative cosmologies (§10.11), data pipelines (§10.12), multi-band astronomy (§10.13), EMRI science (§10.14), cosmological backgrounds (§10.15), and space/atom-interferometer detector physics (§10.16). These topics represent the current frontier of the field — the issues that will determine how precisely GW observations can test fundamental physics and how new detectors will extend the observational window. Part 11 now turns to comparative analysis — how gravitational physics relates to neighboring domains.

## Worked Example 10.5 — EMRI signal duration and cycles for LISA

*Purpose:* estimate the EMRI signal duration and number of cycles for a canonical source.

*Given:* a $10\,M_\odot$ stellar-mass BH inspiraling into a $10^6\,M_\odot$ SMBH; the EMRI spends ~$10^5$–$10^6$ years in the LISA band (0.1–100 mHz) [Level B; B87].

*Calculation:* the number of GW cycles in band is $N \sim f_{\rm high}T_{\rm obs}$ where $T_{\rm obs} \sim$ years and $f \sim$ mHz. For a 4-year LISA mission, $N \sim 10^{-3}\times4\times365\times86400 \sim 1.3\times10^8$ cycles — an enormous number of cycles that enables exquisite parameter estimation [Level B]. The signal-to-noise ratio for a canonical EMRI at $z \sim 1$ is $\rho \sim 10$–$100$ depending on the mass ratio and spin [Level B; B87]. The long duration and many cycles are what make EMRIs precision probes of the central BH's spacetime [Level B; B94].

*Unit checks:* $f$ in Hz ✓; $T$ in s ✓; $N$ dimensionless ✓; $\rho$ dimensionless ✓.

*Interpretation:* EMRIs are the most precise probes of strong-field gravity — the many cycles and long duration allow measurement of the central BH's multipole moments to unprecedented precision, testing the Kerr hypothesis [Level B; B87, B94].

## WORKED EXAMPLE status note

One worked example appears in this installment: **10.5** (EMRI signal duration and cycles → ~$10^8$ cycles for 4-year LISA; Level B). EMRI parameters follow B87, B94.

## FIGURE descriptions (to be rendered)

- **Figure 10.5 (to be rendered):** (a) EMRI waveform — long, slowly-evolving signal with many cycles; (b) cosmological background spectra — inflation, phase transitions, cosmic strings across frequency bands; (c) space-detector architectures — LISA/Taiji/TianQin triangular formations; (d) atom-interferometer concept — cold atoms in free fall with laser pulses. Caption: "EMRIs map SMBH spacetimes with LISA precision; cosmological backgrounds probe early-universe physics; space and atom-interferometer detectors extend the frequency coverage (§10.14–10.16)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 10 §10.14.1 (EMRI science — precision Kerr tests, spacetime mapping, astrophysical probes, cosmology; waveform accuracy challenge), §10.15.1 (cosmological backgrounds — inflation, phase transitions, cosmic strings, preheating; detection prospects), §10.16.1 (space detectors — LISA/Taiji/TianQin architectures, TDI, noise at mHz), §10.16.2 (atom-interferometer detectors — AION/MAGIS-100/AEDGE/ZAIGA/MIGA/ELGAR; frequency bands; R&D status; D44 cross-ref). One worked example (10.5 EMRI cycles), one figure description, one worked-example status note. **Part 10 complete.**

**Exact next scope:** Installment 31 = Part 11 per TOC (comparative analysis):
- §11.1.1 vs D01 Classical Mechanics;
- §11.1.2 vs D16 SR;
- §11.1.3 vs D17 GR;
- §11.1.4 vs D31–D34 (astrophysics/cosmology/BH boundaries);
- §11.1.5 vs D42 Computational Physics;
- §11.1.6 vs D44 AMO;
- §11.1.7 vs D46/D47 (quantum gravity/string theory);
- §11.1.8 vs D48 Dark Sector;
- §11.1.9 vs D49 Chaos.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 cited; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-30 adopted standard EMRI/detector conventions consistent with B56/B83–B85/B87/B90/B94/B103/B104.

**Cumulative word count (this installment):** 1,677 words per `wc -w` · **Cumulative treatise:** 91,397 words of 100,000 target (through Inst-29: 89,720 + this installment).

---
*End of PHYS-D35-Inst-30.md*
