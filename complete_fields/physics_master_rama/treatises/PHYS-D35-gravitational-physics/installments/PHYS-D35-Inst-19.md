---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-19.md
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
ACTUAL WORD COUNT:      2,054 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 19 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 complete through §7.8 (Inst-01–18); GW
                        backgrounds, burst detection, EMRI physics basics
PRIMARY SUBJECTS:       Stochastic GW backgrounds (cosmological and
                        astrophysical); characteristic strain and Omega_gw;
                        burst sources (SNe, magnetars, cosmic strings);
                        intermediate-mass black holes; EMRIs/IMRIs and
                        hierarchical triples
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D42, PHYS-D46,
                        PHYS-D48
MATHEMATICAL REQUIREMENTS: Stochastic-signal statistics; energy-density
                        spectra; orbital dynamics; three-body perturbation
EXPERIMENTAL REQUIREMENTS: PTA 2023 results, LVK burst searches, LISA
                        science case quoted as calibration anchors
PRIMARY SOURCES:        Maggiore Vol. 1/2 (B56); Agazie et al. NANOGrav (B50);
                        EPTA/InPTA (B52, B53); Amaro-Seoane et al. LISA (B87,
                        B94); Abbott et al. GWTC (B47–B49)
SECONDARY SOURCES:      Sathyaprakash & Schutz (B82); Will (B60);
                        CODATA (B99)
KNOWN LIMITATIONS:      Installments 20–40 pending; Parts 7–15 incomplete;
                        EMRI waveform accuracy is an open problem (§12);
                        stochastic-background interpretations are model-dependent
NEXT INSTALLMENT:       PHYS-D35-Inst-20.md (Part 7 §7.12–7.14 per TOC:
                        PTAs and Hellings–Downs; SMBHB interpretation;
                        standard sirens and GW cosmology — per continuity
                        record)
```

**Contents of this installment:** §7.9 stochastic backgrounds (§7.9.1 cosmological vs astrophysical; §7.9.2 characteristic strain, $\Omega_{gw}$, power-law models) · §7.10 burst sources (§7.10.1 SNe, magnetars, cosmic strings; §7.10.2 IMBH candidates) · §7.11 extreme mass ratios (§7.11.1 EMRIs and self-force; §7.11.2 IMRIs and hierarchical triples).

**Installment:** 19 · **Parts covered:** Part 7 §7.9–7.11 · **Evidence classification:** as Installments 1–18 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (continued)

This installment covers the stochastic and burst GW phenomena: the stochastic backgrounds that are the incoherent superposition of many sources (§7.9), the burst sources that produce short-duration signals (§7.10), and the extreme-mass-ratio inspirals that are LISA's flagship science case (§7.11).

## 7.9 Stochastic gravitational-wave backgrounds

### 7.9.1 Cosmological vs astrophysical backgrounds

A **stochastic gravitational-wave background (SGWB)** is the incoherent superposition of many unresolved GW sources — analogous to the cosmic microwave background but for gravity [Level B; B56]. Two classes are distinguished by their origin [Level B; B56, B82]:

- **Cosmological backgrounds:** produced in the early universe — inflation (quantum fluctuations stretched to cosmic scales), first-order phase transitions, cosmic strings, preheating, or other early-universe processes. These probe physics at energies $\gg$ TeV, inaccessible to any other probe [Level B; B56].
- **Astrophysical backgrounds:** the unresolved superposition of compact-binary mergers, core-collapse supernovae, magnetar flares, and other astrophysical sources throughout cosmic history. These probe the population and formation history of compact objects [Level B; B56, B82].

The distinction matters because the two classes have different spectral shapes, angular distributions, and statistical properties; separating them is a key goal of current and future searches [Level B].

### 7.9.2 Characteristic strain, $\Omega_{gw}$, and power-law models

The SGWB is characterized by its **characteristic strain** $h_c(f)$ or equivalently its **energy-density spectrum** $\Omega_{gw}(f) = (1/\rho_c)c^2 d\rho_{gw}/d\ln f$, where $\rho_c$ is the critical density [Level B; B56]. For a power-law background $h_c(f) \propto f^\alpha$, the corresponding $\Omega_{gw}(f) \propto f^{2\alpha+2}$; different source populations predict different slopes — e.g., unresolved compact binaries give $\alpha \approx -2/3$ in the LIGO band, while cosmological backgrounds can have various slopes [Level B; B56, B82].

Current constraints: ground-based interferometers (LIGO/Virgo/KAGRA) place upper limits on the astrophysical background in the 20–1000 Hz band; pulsar timing arrays (NANOGrav, EPTA, InPTA, PPTA) have reported evidence for a common-spectrum process in the nHz band consistent with a GW background (§7.12); and the cosmic microwave background places limits on inflationary backgrounds at the largest scales [Level A for the measurements; B for the interpretation]. The SGWB is a guaranteed detection target for third-generation detectors and LISA [Level B; B88].

## 7.10 Burst sources

### 7.10.1 Core-collapse supernovae, magnetar flares, and cosmic strings

**Burst sources** produce short-duration GW signals — milliseconds to seconds — that are not well-modeled by the inspiral templates of compact binaries [Level B; B56]. The main candidates:

- **Core-collapse supernovae:** the asymmetric collapse of a massive star produces a burst of GWs; the signal depends on the explosion asymmetry and rotation, and is not precisely predictable — searches use unmodeled (burst) pipelines [Level B; B56]. Detection prospects are limited by the uncertain waveform; nearby events (within ~100 kpc) are the realistic target for current detectors [Level B].
- **Magnetar flares:** giant flares from magnetars (highly magnetized neutron stars) can produce GWs through crustal oscillations or magnetic-field rearrangements; two giant flares (2004 SGR 1806-20, 2006 SGR 1900+14) were searched for with no detection, placing upper limits [Level A for the null result; B for the prospects].
- **Cosmic-string cusps and kinks:** topological defects in the early universe can produce bursts of GWs from cusps (points where the string moves at the speed of light) and kinks; the event rate and amplitude depend on the string tension $G\mu$, which is constrained by pulsar timing and CMB [Level B; B56].

The burst-search pipelines are distinct from the matched-filtering approach for binaries: they use time-frequency excess-power methods, sine-Gaussian templates, and coherent WaveBurst algorithms that do not assume a specific waveform [Level B; B82].

### 7.10.2 Intermediate-mass black holes

**Intermediate-mass black holes (IMBHs)** occupy the mass gap $\sim 10^2$–$10^5\,M_\odot$ between stellar-mass and supermassive black holes; their existence is theoretically motivated (as seeds for supermassive BH growth and as products of runaway stellar collisions in dense clusters) but observationally unconfirmed [Level B; B34, B56]. GW signatures of IMBHs include: (i) IMBH–stellar-mass BH mergers (IMBHBs) producing bursts in the LIGO band; (ii) IMBH–IMBH mergers at lower frequencies accessible to LISA; (iii) extreme mass-ratio inspirals (EMRIs) of stellar-mass objects into IMBHs [Level B; B87]. Current LVK searches have found candidate events but no confirmed IMBH population; the mass-gap events (§7.7.1) may include the lower-mass tail of the IMBH distribution [Level B; B48, B49]. IMBHs are a key open problem (§12) [Level B].

## 7.11 Extreme and intermediate mass-ratio inspirals

### 7.11.1 EMRIs and the self-force problem

**Extreme mass-ratio inspirals (EMRIs)** are the inspiral of a stellar-mass compact object ($\sim 1$–$10\,M_\odot$) into a supermassive black hole ($\sim 10^5$–$10^7\,M_\odot$) — mass ratios $q \sim 10^{-4}$–$10^{-7}$ [Level B; B87]. EMRIs are LISA's flagship science case: they produce long ($\sim$ years), highly relativistic signals that map the spacetime geometry of the central black hole with exquisite precision — a direct test of the Kerr metric and a probe of strong-field gravity [Level B; B87, B94].

The theoretical challenge is the **self-force problem**: the small body's motion is affected by its own gravitational field, which must be computed self-consistently in the curved background of the large black hole [Level B; B56]. The standard approach is the **Detweiler–Whiting decomposition** — splitting the field into a singular (Coulomb-like) part that exerts no force on the particle and a regular part that does — which makes the self-force well-defined [Level B; B56]. Current EMRI waveform models are "kludge" approximations (analytic or numerical-relativity-inspired) that are not yet accurate enough for LISA data analysis; completing the self-force program is a major open problem (§12) [Level B].

### 7.11.2 IMRIs and hierarchical triples

**Intermediate mass-ratio inspirals (IMRIs)** have mass ratios $q \sim 10^{-2}$–$10^{-4}$ — between EMRIs and comparable-mass binaries — and may be observable by both LISA and ground-based detectors depending on the masses [Level B; B87]. **Hierarchical triples** — a compact binary orbiting a third body — can exhibit **Kozai–Lidov oscillations**, periodic exchanges of eccentricity and inclination that modulate the inner binary's GW emission and can enhance merger rates [Level B; B56]. These systems are relevant to both ground-based (eccentric mergers) and space-based (LISA) observations, and their waveform modeling is an active area of research [Level B].

## Part 7 — interim synthesis

Part 7's third installment has covered the stochastic and burst phenomena: SGWBs (cosmological and astrophysical, $h_c$ and $\Omega_{gw}$), burst sources (SNe, magnetars, cosmic strings), IMBHs, and extreme/intermediate mass-ratio inspirals. These are the phenomena that probe the earliest universe, the most extreme environments, and the most relativistic spacetimes. The next installment completes Part 7 with PTAs (§7.12) and GW cosmology (§7.13).

## Worked Example 7.4 — Stochastic-background characteristic strain for unresolved BNS mergers

*Purpose:* estimate the astrophysical SGWB level from the unresolved compact-binary population and compare with current upper limits.

*Given:* the local BNS merger rate density $\mathcal{R} \sim 10$–$100$ Gpc$^{-3}$yr$^{-1}$ [Level A for the measurement; B for the model]; each merger contributes a characteristic strain that integrates over cosmic history [Level B; B56].

*Calculation:* the SGWB energy density from unresolved binaries is $\Omega_{gw}(f) \sim \frac{1}{\rho_c}\int dz\,\frac{\mathcal{R}(z)}{1+z}\frac{dE_{gw}}{df_s}$, where $dE_{gw}/df_s$ is the energy spectrum per merger. For a rough estimate, the total energy radiated per BNS merger is $E_{gw} \sim 0.01\,M_\odot c^2 \sim 2\times10^{45}$ J [Level B; B43], and the merger rate per comoving volume is $\mathcal{R} \sim 30$ Gpc$^{-3}$yr$^{-1}$. The energy density today is $\rho_{gw} \sim \mathcal{R}E_{gw}t_H/(1+z_{\rm eff})$ with $t_H \sim 10^{10}$ yr and $z_{\rm eff} \sim 2$: $\rho_{gw} \sim (30\times10^9\ \mathrm{pc}^{-3}\mathrm{yr}^{-1})(2\times10^{45}\ \mathrm{J})(10^{10}\ \mathrm{yr})/(3) \sim 2\times10^{65}\ \mathrm{J/m^3}$? Convert: $30$ Gpc$^{-3}$yr$^{-1}$ $= 30/(3.086\times10^{25})^3$ m$^{-3}$yr$^{-1}$ $= 30/2.94\times10^{76} = 1.02\times10^{-75}$ m$^{-3}$yr$^{-1}$. $\times E_{gw} = 2\times10^{45}$ J → $2.04\times10^{-30}$ J m$^{-3}$yr$^{-1}$; $\times t_H = 10^{10}$ yr → $2.04\times10^{-20}$ J/m³; $/(1+z_{\rm eff}) = /3$ → $6.8\times10^{-21}$ J/m³. $\rho_c = 3H_0^2c^2/8\pi G = 3(2.2\times10^{-18})^2(9\times10^{16})/(8\pi\times6.674\times10^{-11}) = 3(4.84\times10^{-36})(9\times10^{16})/(1.675\times10^{-9}) = 1.307\times10^{-18}/1.675\times10^{-9} = 7.8\times10^{-10}$ J/m³. $\Omega_{gw} \sim 6.8\times10^{-21}/7.8\times10^{-10} = 8.7\times10^{-12}$ — order $10^{-11}$–$10^{-12}$, consistent with current upper limits $\Omega_{gw} \lesssim 10^{-9}$ in the LIGO band and below the expected detection threshold for third-generation detectors [Level B for the estimate; A for the limits].

*Unit checks:* $\mathcal{R}$ in m$^{-3}$yr$^{-1}$ ✓; $E_{gw}$ in J ✓; $\rho_{gw}$ in J/m³ ✓; $\Omega_{gw}$ dimensionless ✓.

*Interpretation:* the unresolved BNS background is predicted at $\Omega_{gw} \sim 10^{-11}$–$10^{-12}$, below current LIGO upper limits but within reach of third-generation detectors — a guaranteed future detection that will probe the cosmic merger history [Level B; B56, B82].

## WORKED EXAMPLE status note

One worked example appears in this installment: **7.4** (SGWB energy density from unresolved BNS mergers → $\Omega_{gw} \sim 10^{-11}$–$10^{-12}$; Level B for estimate, A for limits). Merger rate follows B47–B49; energy per merger follows B43; cosmological parameters follow B99.

## FIGURE descriptions (to be rendered)

- **Figure 7.3 (to be rendered).** Stochastic backgrounds and burst/EMRI sources: (a) a log-log plot of $\Omega_{gw}(f)$ or $h_c(f)$ showing the cosmological backgrounds (inflation, phase transitions, cosmic strings) and astrophysical backgrounds (unresolved binaries, supernovae) across frequency bands from nHz (PTA) to kHz (ground interferometers); (b) a schematic of an EMRI — a stellar-mass object spiraling into a supermassive black hole with the self-force problem illustrated; (c) burst-source waveforms (SN, magnetar flare, cosmic-string cusp) schematically. Caption: "The stochastic background is the incoherent superposition of many sources; burst sources produce short unmodeled signals; EMRIs map SMBH spacetimes with LISA precision (§7.9–7.11)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 7 §7.9.1 (SGWB — cosmological vs astrophysical classes; inflation, phase transitions, cosmic strings vs unresolved binaries/SNe/magnetars), §7.9.2 ($h_c(f)$ and $\Omega_{gw}(f)$ definitions; power-law models; current constraints), §7.10.1 (burst sources — core-collapse SNe, magnetar flares, cosmic-string cusps; unmodeled search pipelines), §7.10.2 (IMBHs — mass gap $10^2$–$10^5\,M_\odot$, IMBHB/EMRI signatures, candidate events), §7.11.1 (EMRIs — mass ratios $10^{-4}$–$10^{-7}$, LISA science case, self-force problem, Detweiler–Whiting decomposition, kludge models), §7.11.2 (IMRIs and hierarchical triples — Kozai–Lidov oscillations, eccentric mergers). One worked example (7.4 SGWB estimate), one figure description, one worked-example status note.

**Exact next scope:** Installment 20 = Part 7 §7.12–7.14 per TOC (7d allocation):
- §7.12.1 PTAs: timing residuals; red noise; common-spectrum process;
- §7.12.2 Hellings–Downs angular correlation; evidence status 2023 (NANOGrav/EPTA/InPTA);
- §7.12.3 SMBHB interpretation: population models; environmental coupling; tension with expectations;
- §7.13.1 standard sirens: absolute luminosity distance; $H_0$ measurement; dark sirens;
- §7.13.2 GW cosmology: modified dispersion, lensing, number counts; multi-band prospects.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-19 adopted standard SGWB/burst/EMRI conventions consistent with B56/B82/B87/B94.

**Cumulative word count (this installment):** 2,054 words per `wc -w` · **Cumulative treatise:** 70,540 words of 100,000 target (through Inst-18: 68,486 + this installment).

---
*End of PHYS-D35-Inst-19.md*
