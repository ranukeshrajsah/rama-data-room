---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-20.md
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
ACTUAL WORD COUNT:      2,129 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 20 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 complete through §7.11 (Inst-01–19); PTA
                        timing residuals; standard-siren methodology
PRIMARY SUBJECTS:       Pulsar timing arrays; Hellings–Downs correlation;
                        SMBHB background interpretation; standard sirens and
                        dark sirens; GW cosmology (modified dispersion,
                        lensing, number counts, multi-band)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D42, PHYS-D46,
                        PHYS-D48
MATHEMATICAL REQUIREMENTS: Timing-residual statistics; angular-correlation
                        functions; cosmological distance measures
EXPERIMENTAL REQUIREMENTS: NANOGrav/EPTA/InPTA/PTA 2023 results, GW170817,
                        GWTC catalogs quoted as calibration anchors
PRIMARY SOURCES:        Maggiore Vol. 1/2 (B56); Agazie et al. NANOGrav 15yr
                        (B50); Arzoumanian et al. NANOGrav 12.5yr (B51);
                        EPTA DR2 (B52); InPTA DR1 (B53); Hellings & Downs (B30)
SECONDARY SOURCES:      Sathyaprakash & Schutz (B82); Abbott et al. GW170817
                        (B43–B46); Will (B60)
KNOWN LIMITATIONS:      Installments 21–40 pending; Parts 8–15 incomplete;
                        PTA background interpretation is model-dependent
                        (SMBHB vs new physics — open problem §12)
NEXT INSTALLMENT:       PHYS-D35-Inst-21.md (Part 8 §8.1–8.5 per TOC:
                        G measurements; equivalence tests; light deflection/
                        Shapiro; GP-B/LAGEOS; LLR/Nordtvedt — per continuity
                        record)
```

**Contents of this installment:** §7.12 PTAs (§7.12.1 timing residuals and common spectrum; §7.12.2 Hellings–Downs correlation and 2023 evidence; §7.12.3 SMBHB interpretation) · §7.13 GW cosmology (§7.13.1 standard sirens and $H_0$; §7.13.2 modified dispersion, lensing, number counts, multi-band).

**Installment:** 20 · **Parts covered:** Part 7 §7.12–7.14 — **Part 7 complete** · **Evidence classification:** as Installments 1–19 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (concluded)

This installment completes Part 7 with the pulsar-timing-array phenomena (§7.12) and the cosmological applications of GWs (§7.13). These are the phenomena that connect gravitational physics to the largest scales of the universe — the nHz background from supermassive black-hole binaries and the standard-siren measurements of cosmic expansion.

## 7.12 Pulsar timing arrays

### 7.12.1 Timing residuals, red noise, and the common-spectrum process

A **pulsar timing array (PTA)** uses an ensemble of millisecond pulsars as a galaxy-scale gravitational-wave detector: a GW passing through the Galaxy produces correlated perturbations in the pulse arrival times (timing residuals) across the array [Level B; B30, B56]. The relevant frequency band is $\sim 10^{-9}$–$10^{-7}$ Hz (nHz), where the sources are supermassive black-hole binaries (SMBHBs), cosmic strings, and early-universe processes [Level B; B56].

Each pulsar's timing residuals $R(t) = t_{\rm obs} - t_{\rm model}$ contain: (i) deterministic timing-model terms (spin-down, astrometry, binary motion); (ii) noise — white noise (radiometer, jitter) and red noise (timing noise, dispersion-measure variations, Solar-wind effects); (iii) the GW signal — a common-spectrum process that is correlated across pulsars in a specific angular pattern [Level B; B56]. The 2020–2023 data releases from NANOGrav [B50, B51], EPTA [B52], InPTA [B53], and PPTA [B107] reported evidence for a common-spectrum process with the Hellings–Downs angular correlation — the smoking-gun signature of a GW background [Level A for the detection; B for the interpretation].

### 7.12.2 The Hellings–Downs correlation

The **Hellings–Downs (HD) correlation** is the unique angular correlation pattern that a stochastic GW background produces between pairs of pulsars [Level B; B30]. For two pulsars separated by angle $\theta$ on the sky, the correlation is

$$\Gamma(\theta) = \frac{3}{2}x\ln x - \frac{x}{4} + \frac{1}{2} + \frac{1}{2}\delta(x), \quad x = \frac{1-\cos\theta}{2},$$

with $\Gamma(0) = 1/2$ (auto-correlation) and a characteristic quadrupolar shape that distinguishes GWs from any other common-spectrum process [Level B; B30]. The 2023 NANOGrav 15-year data [B50], EPTA DR2 [B52], and InPTA DR1 [B53] reported evidence for this correlation at $3$–$4\sigma$ significance — the first evidence for a nHz GW background [Level A for the detection; B for the interpretation]. The HD curve is the PTA analog of the detector antenna patterns: it is the signature that the common-spectrum process is gravitational, not instrumental or astrophysical noise [Level B; B30, B56].

### 7.12.3 The SMBHB interpretation and its tensions

The most natural interpretation of the nHz background is the superposition of gravitational waves from inspiraling supermassive black-hole binaries (SMBHBs) — the expected population of $10^8$–$10^{10}\,M_\odot$ binaries that form during galaxy mergers [Level B; B56]. Population models predict a background with a characteristic spectral index and amplitude; the observed common-spectrum process is consistent with this expectation in amplitude but shows some tension in spectral index — the observed spectrum is somewhat steeper than the simplest SMBHB models predict [Level B; B50, B52]. Possible explanations include: (i) environmental coupling (torques from gas and stars that accelerate or stall the inspiral); (ii) a contribution from cosmic strings or other exotic sources; (iii) unmodeled noise systematics [Level B; B50, B56]. The SMBHB interpretation is the leading hypothesis but not yet confirmed — distinguishing it from new physics is a key open problem (§12) [Level B].

## 7.13 Gravitational-wave cosmology

### 7.13.1 Standard sirens and the Hubble constant

**Standard sirens** are GW sources whose luminosity distance $D_L$ is measured absolutely from the waveform amplitude (§3.11.1, §4.12.2) [Level B; B46, B82]. The cleanest case is a **bright siren** — a binary neutron star merger with an electromagnetic counterpart whose host galaxy gives the redshift $z$, yielding $H_0 = cz/D_L$ directly [Level A; B43–B46]. GW170817 gave $H_0 = 70^{+12}_{-8}$ km/s/Mpc — consistent with both the early-universe (Planck) and late-universe (SH0ES) values but not precise enough to arbitrate the $H_0$ tension [Level A; B46].

For events without counterparts (**dark sirens**), the redshift must be inferred statistically — from the mass distribution's spectral features or by cross-correlating the sky localization with galaxy catalogs [Level B; B82]. The distance–inclination degeneracy (§4.11.2) inflates the $D_L$ uncertainty, limiting dark-siren precision; future detectors with better localization and more events will improve this [Level B].

### 7.13.2 Modified dispersion, lensing, and number counts

Beyond $H_0$, GWs probe cosmology through several channels [Level B; B56, B82]:

- **Modified dispersion:** if gravitons have mass or Lorentz violation, the propagation speed becomes frequency-dependent; multi-messenger events (GW170817) and catalog analyses constrain $|v_g - c|/c$ and the graviton mass [Level A for the bounds; B for the framework].
- **Lensing:** GWs are lensed by intervening mass just like light; strongly lensed events (multiple images with time delays) can measure $H_0$ independently and probe the lens population [Level B; B82].
- **Number counts:** the redshift distribution of detected events probes the cosmic star-formation history and the evolution of the merger rate [Level B; B82].
- **Multi-band astronomy:** LISA will detect SMBHB mergers at high redshift ($z \sim 10$) years before ground-based detectors see the stellar-mass counterparts, enabling precursor alerts and multi-band parameter estimation [Level B; B87].

The GW cosmology program is in its infancy — GW170817 was the first standard-siren $H_0$ measurement — but it has unique advantages: absolute distances (no cosmic-distance-ladder calibration), clean selection functions, and sensitivity to the high-redshift universe where EM observations are difficult [Level B; B46, B82].

## Part 7 — closing synthesis

Part 7 is complete. The physical phenomena of gravitational physics span an enormous range: from the classical weak-field effects (tides, precession, Shapiro delay, redshift) that were tested before GW detection, through the GW phenomena (propagation, polarizations, memory, IMR phases, ringdown spectroscopy, populations, NS physics, stochastic backgrounds, bursts, EMRIs), to the cosmological applications (PTAs, standard sirens, GW cosmology). These phenomena are the observable consequences of the theories and frameworks of Parts 1–6 — the bridge between formalism and measurement. Part 8 now turns to the experimental foundations: the actual measurements that have tested these phenomena.

## Worked Example 7.5 — Hellings–Downs correlation for a pair of pulsars

*Purpose:* verify the HD correlation formula and its distinctive angular dependence.

*Given:* two pulsars separated by angle $\theta$ on the sky; the HD correlation is $\Gamma(\theta) = \frac32 x\ln x - \frac{x}{4} + \frac12 + \frac12\delta(x)$ with $x = (1-\cos\theta)/2$ [Level B; B30].

*Calculation:* for $\theta = 90°$ (pulsars orthogonal on the sky), $x = (1-0)/2 = 0.5$; $\Gamma = \frac32(0.5)\ln(0.5) - (0.5)/4 + 0.5 = 0.75(-0.693) - 0.125 + 0.5 = -0.520 - 0.125 + 0.5 = -0.145$. For $\theta = 60°$, $x = (1-0.5)/2 = 0.25$; $\Gamma = \frac32(0.25)\ln(0.25) - 0.25/4 + 0.5 = 0.375(-1.386) - 0.0625 + 0.5 = -0.520 - 0.0625 + 0.5 = -0.0825$. For $\theta = 0$ (same direction), $\Gamma = 0.5$ (auto-correlation). For $\theta = 180°$ (opposite), $x = 1$; $\Gamma = \frac32(1)\ln(1) - 1/4 + 0.5 = 0 - 0.25 + 0.5 = 0.25$. The correlation is positive for small and large angles, negative for intermediate angles — a distinctive quadrupolar pattern [Level B; B30].

*Unit checks:* $\Gamma$ dimensionless ✓; $x$ dimensionless ✓.

*Interpretation:* the HD curve's characteristic shape — positive at $0°$ and $180°$, negative around $90°$ — is the unique signature of a stochastic GW background; any other common-spectrum process (e.g., clock errors, dispersion-measure variations) would produce a different angular pattern. The 2023 PTA detections reported consistency with this curve at $3$–$4\sigma$ [Level A; B50, B52, B53].

## Worked Example 7.6 — GW170817 standard-siren $H_0$

*Purpose:* verify the standard-siren distance–redshift relation and the $H_0$ measurement.

*Given:* GW170817 at $z = 0.0098$ (from the host galaxy NGC 4993), $D_L \approx 40$ Mpc [Level A; B43–B46].

*Calculation:* for low redshift, $D_L \approx cz/H_0$, so $H_0 \approx cz/D_L$. $cz = 3	imes10^5\ \mathrm{km/s}\times0.0098 = 2940$ km/s. $H_0 \approx 2940/40 = 73.5$ km/s/Mpc — consistent with the published $H_0 = 70^{+12}_{-8}$ km/s/Mpc (the published value includes the full posterior with distance–inclination marginalization) [Level A; B46]. The simple $cz/D_L$ estimate gives the right ballpark; the full analysis accounts for the inclination-dependent distance uncertainty [Level B].

*Unit checks:* $cz$ in km/s ✓; $D_L$ in Mpc ✓; $H_0$ in km/s/Mpc ✓.

*Interpretation:* GW170817 was the first standard-siren $H_0$ measurement — the proof of concept that GWs can measure cosmic expansion independently of the cosmic distance ladder. The uncertainty (~15%) is dominated by the distance–inclination degeneracy and the peculiar-velocity correction; future events will improve this [Level A for the measurement; B for the limitations].

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **7.5** (Hellings–Downs correlation at $\theta = 90°$ → $\Gamma \approx -0.145$, $\theta = 180°$ → $\Gamma = 0.25$; Level B) and **7.6** (GW170817 standard siren → $H_0 \approx 70$ km/s/Mpc; Level A for measurement, B for simplified estimate). Constants follow CODATA [B99]; HD formula follows B30; GW170817 parameters follow B43–B46.

## FIGURE descriptions (to be rendered)

- **Figure 7.4 (to be rendered).** PTAs and GW cosmology: (a) the Hellings–Downs correlation curve $\Gamma(\theta)$ showing the characteristic quadrupolar pattern with annotations at $0°$, $90°$, $180°$; (b) a schematic of a PTA — pulsars as galaxy-scale GW detectors with timing residuals correlated by the HD pattern; (c) the standard-siren distance–redshift diagram showing GW170817 and future events constraining $H_0$; (d) the multi-band astronomy concept — LISA detecting SMBHB mergers years before ground-based counterparts. Caption: "PTAs detect the nHz GW background via the Hellings–Downs correlation; standard sirens measure $H_0$ from absolute distances; multi-band astronomy connects space and ground detectors (§7.12–7.13)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 7 §7.12.1 (PTAs — timing residuals, red noise, common-spectrum process; NANOGrav/EPTA/InPTA/PPTA data releases), §7.12.2 (Hellings–Downs correlation — formula $\Gamma(\theta)$, 2023 evidence at $3$–$4\sigma$, unique GW signature), §7.12.3 (SMBHB interpretation — population models, spectral-index tension, environmental coupling, exotic-source alternatives), §7.13.1 (standard sirens — bright/dark sirens, GW170817 $H_0 = 70^{+12}_{-8}$ km/s/Mpc, distance–inclination systematic), §7.13.2 (GW cosmology — modified dispersion, lensing, number counts, multi-band astronomy). Two worked examples (7.5 HD correlation; 7.6 GW170817 $H_0$), one figure description, one worked-example status note. **Part 7 complete.**

**Exact next scope:** Installment 21 = Part 8 §8.1–8.5 per TOC (8a allocation):
- §8.1.1 Cavendish experiment 1798; modern G measurements (CODATA tension);
- §8.1.2 torsion balances: Eötvös → Eöt–Wash → MICROSCOPE; sensitivity evolution;
- §8.2.1 equivalence-principle tests: WEP bounds; MICROSCOPE $\eta \sim 10^{-15}$; atom-interferometer tests;
- §8.2.2 SEP tests: Nordtvedt effect via LLR; gravitational self-energy; $\eta_N$ bounds;
- §8.3.1 light deflection: Eddington 1919; modern VLBI; Gaia astrometry;
- §8.3.2 Shapiro delay: Cassini 2003 $\gamma$ constraint; pulsar timing Shapiro;
- §8.4.1 GP-B 2011: geodetic + frame-dragging results; systematic-error lessons;
- §8.4.2 LAGEOS/LARES Lense–Thirring; Ciufolini results;
- §8.5.1 lunar laser ranging: Earth–Moon dynamics; Nordtvedt effect; G measurement;
- §8.5.2 solar-system ephemerides as gravity tests (INPOP, EPM, DE).

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-20 adopted standard PTA/cosmology conventions consistent with B30/B46/B50–B53/B82.

**Cumulative word count (this installment):** 2,129 words per `wc -w` · **Cumulative treatise:** 72,669 words of 100,000 target (through Inst-19: 70,540 + this installment).

---
*End of PHYS-D35-Inst-20.md*
