---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-23.md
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
ACTUAL WORD COUNT:      1,730 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 23 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–8 complete through §8.8 (Inst-01–22); detector
                        physics; data analysis basics
PRIMARY SUBJECTS:       Ground interferometer design and noise; GW150914
                        detection; GW170817 multi-messenger event
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D34, PHYS-D37, PHYS-D41, PHYS-D42,
                        PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Interferometry; noise spectral density;
                        signal detection; parameter estimation
EXPERIMENTAL REQUIREMENTS: LIGO/Virgo/KAGRA observatories; GW150914 and
                        GW170817 event analyses
PRIMARY SOURCES:        Abbott et al. GW150914 (B40, B41, B42); Abbott et
                        al. GW170817 (B43, B44, B45); LIGO design (B91);
                        Virgo (B92); KAGRA (B93); GWOSC (B97)
SECONDARY SOURCES:      Maggiore Vol. 1 (B56); Sathyaprakash & Schutz (B82);
                        CODATA (B99)
KNOWN LIMITATIONS:      Installments 24–40 pending; Parts 8–15 incomplete;
                        event parameters are the published values as of
                        research cutoff
NEXT INSTALLMENT:       PHYS-D35-Inst-24.md (Part 8 §8.12–8.14 per TOC:
                        GWTC catalogs; tests-of-GR analyses; LISA Pathfinder
                        and future R&D — per continuity record)
```

**Contents of this installment:** §8.9 ground interferometers (§8.9.1 aLIGO/Virgo/KAGRA design; §8.9.2 noise budget) · §8.10 GW150914 (§8.10.1 detection narrative and parameters) · §8.11 GW170817 (§8.11.1 multi-messenger event).

**Installment:** 23 · **Parts covered:** Part 8 §8.9–8.11 · **Evidence classification:** as Installments 1–22 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT (continued)

This installment covers the ground-based laser interferometers and the two landmark detections: GW150914 (first direct GW detection) and GW170817 (first multi-messenger event).

## 8.9 Ground-based laser interferometers

### 8.9.1 Design: arms, cavities, and power recycling

The ground-based GW detectors are kilometer-scale Michelson interferometers with Fabry–Pérot cavities in the arms [Level B; B91, B92, B93]. The design: two perpendicular arms of length $L$ (4 km for aLIGO [B91], 3 km for Virgo [B92] and KAGRA [B93]); laser light is split at a beam splitter, travels down both arms, reflects off end mirrors, and recombines at a photodetector; a GW strain $h$ produces a differential arm-length change $\Delta L = hL/2$ that shifts the interference fringe [Level B; B56]. The Fabry–Pérot cavities store the light for ~hundreds of round trips, effectively multiplying the arm length by the cavity finesse (~450 for aLIGO) and increasing the phase sensitivity [Level B; B91]. Power recycling mirrors return the light to the interferometer, increasing the stored power to ~hundreds of kW at the beam splitter [Level B; B91].

The detectors are ultra-high-vacuum systems (aLIGO's arms are 1.2 m diameter, 4 km long) with seismic isolation (multi-stage pendulum suspensions and active isolation), thermal shielding, and quantum-limited readout [Level B; B91, B92, B93]. KAGRA adds cryogenic cooling of the mirrors to ~20 K to reduce thermal noise [Level B; B93].

### 8.9.2 The noise budget

The detector noise is the sum of several contributions, each dominant in a different band [Level B; B56, B91]:

- **Seismic noise** below ~10 Hz: ground motion couples through the suspension; mitigated by multi-stage isolation but sets the low-frequency wall.
- **Thermal noise** ~10–100 Hz: Brownian motion of mirror coatings and suspension fibers; reduced by low-mechanical-loss materials and cryogenics (KAGRA).
- **Quantum noise** above ~100 Hz: radiation-pressure noise (low-frequency) and shot noise (high-frequency); the standard quantum limit can be beaten by squeezed-light injection (aLIGO since 2019) [Level B; B91].
- **Gravity-gradient noise** at low frequencies: fluctuations in the local gravitational field from seismic and atmospheric density variations; a fundamental limit for ground detectors [Level B; B56].

The design sensitivity curves of aLIGO, Virgo, and KAGRA reach $\sqrt{S_n} \sim 10^{-23}$ Hz$^{-1/2}$ near 100–300 Hz — the "sweet spot" where compact-binary mergers are loudest [Level A; B91–B93]. The detectors operate with duty cycles of ~70–80% and have been upgraded through several generations (Initial LIGO → Advanced LIGO O1–O4) [Level A; B91].

## 8.10 GW150914: the first detection

### 8.10.1 Detection narrative and parameters

**GW150914** was detected on 2015-09-14 by the two LIGO detectors (Hanford and Livingston) during the first observing run (O1) [Level A; B40]. The signal was a $
ho \approx 24$ matched-filter detection — a binary black hole merger with component masses $m_1 \approx 36\,M_\odot$, $m_2 \approx 29\,M_\odot$, chirp mass $\mathcal{M} \approx 28\,M_\odot$, total mass $M \approx 65\,M_\odot$, final remnant $M_f \approx 62\,M_\odot$ with spin $\chi_f \approx 0.67$, at luminosity distance $D_L \approx 410$ Mpc [Level A; B40, B41]. The peak strain was $h \sim 10^{-21}$, and the signal swept from ~35 Hz to ~250 Hz over ~0.2 s [Level A; B40].

The detection was confirmed by: (i) matched-filter searches in both detectors independently; (ii) the time-of-arrival delay consistent with the 7 ms light-travel time between Hanford and Livingston; (iii) the waveform matching NR-calibrated templates; (iv) the statistical significance exceeding $5.1\sigma$ [Level A; B40, B41]. The event released $\sim 3\,M_\odot c^2 \approx 5.4\times10^{47}$ J in gravitational waves — more energy than all the stars in the observable universe radiate electromagnetically in the same time [Level A; B40]. GW150914 was the first direct detection of GWs and the first observation of a binary black hole merger [Level A; B40].

The tests-of-GR analysis [B42] verified: (i) the waveform is consistent with GR's predictions; (ii) the ringdown is consistent with a Kerr remnant; (iii) no evidence for extra polarizations or modified dispersion; (iv) the speed of gravity is consistent with $c$ [Level A; B42].

## 8.11 GW170817: the multi-messenger event

### 8.11.1 Binary neutron star merger with electromagnetic counterpart

**GW170817** was detected on 2017-08-17 by LIGO and Virgo as a binary neutron star inspiral ($m_1 \approx m_2 \approx 1.4\,M_\odot$, $\mathcal{M} \approx 1.2\,M_\odot$) at $D_L \approx 40$ Mpc, $z = 0.0098$ [Level A; B43]. Two seconds later, the Fermi Gamma-ray Burst Monitor detected GRB 170817A — a short gamma-ray burst consistent with a NS–NS merger [Level A; B44]. Over the following days and weeks, a kilonova (AT2017gfo) was observed across the electromagnetic spectrum from radio to X-rays, powered by the radioactive decay of r-process elements synthesized in the ejecta [Level A; B44, B45].

The event provided: (i) the first multi-messenger GW+EM detection; (ii) a standard-siren $H_0$ measurement ($H_0 = 70^{+12}_{-8}$ km/s/Mpc); (iii) a bound on the GW speed ($|v_g - c|/c < 10^{-15}$); (iv) constraints on the NS equation of state (tidal deformability $\Lambda \lesssim 800$, radius $\lesssim 13.6$ km); (v) evidence for r-process nucleosynthesis in NS mergers [Level A; B43–B45]. GW170817 transformed GW astronomy into a multi-messenger discipline and opened the era of GW cosmology [Level A; B46].

## Part 8 — interim synthesis

Part 8's third installment has covered the ground interferometers and the two landmark events: GW150914 (first direct GW detection, binary black hole) and GW170817 (first multi-messenger event, binary neutron star). These events transformed gravitational physics from a theoretical enterprise into an observational science — GWs are now detected routinely, their sources are characterized, and they are used to test GR and measure cosmology. The next installments cover the catalogs and population studies (§8.12–8.13), future detectors (§8.14), and the transition to Part 9's applications.

## Worked Example 8.4 — GW150914 energy release

*Purpose:* verify the energy released in GWs and its comparison to electromagnetic output.

*Given:* GW150914: initial masses $m_1 \approx 36\,M_\odot$, $m_2 \approx 29\,M_\odot$, final mass $M_f \approx 62\,M_\odot$ [Level A; B40, B41].

*Calculation:* the mass-energy radiated is $\Delta M c^2 = (m_1 + m_2 - M_f)c^2 = (65 - 62)\,M_\odot c^2 = 3\,M_\odot c^2$. $M_\odot c^2 = 1.989\times10^{30}\times(2.998\times10^8)^2 = 1.989\times10^{30}\times8.988\times10^{16} = 1.787\times10^{47}$ J. $E_{GW} = 3\times1.787\times10^{47} = 5.36\times10^{47}$ J $= 5.36\times10^{54}$ erg — the energy radiated in GWs during the ~0.2 s merger [Level A; B40]. For comparison, the Sun's total electromagnetic luminosity is $3.8\times10^{26}$ W; the GW150914 event released $5.36\times10^{47}/0.2 = 2.7\times10^{48}$ W equivalent — about $7\times10^{21}$ times the Sun's luminosity, but only for 0.2 seconds [Level A; B40].

*Unit checks:* $M_\odot c^2$ in J ✓; $E_{GW}$ in J ✓; power in W ✓.

*Interpretation:* GW150914 released ~$3\,M_\odot c^2$ in gravitational waves — the most energetic event ever observed, confirming that binary black hole mergers are among the most powerful phenomena in the universe [Level A; B40]. The energy is consistent with NR predictions for the merger of these masses [Level B; B41].

## WORKED EXAMPLE status note

One worked example appears in this installment: **8.4** (GW150914 energy release → $E_{GW} \approx 3\,M_\odot c^2 \approx 5.4\times10^{47}$ J; Level A). Event parameters follow B40, B41; constants follow B99.

## FIGURE descriptions (to be rendered)

- **Figure 8.3 (to be rendered):** (a) aLIGO/Virgo/KAGRA detector schematics showing the 4-km arms, Fabry–Pérot cavities, and power recycling; (b) the noise budget $S_n(f)$ with seismic/thermal/quantum regimes; (c) the GW150914 strain time series showing the chirp from 35–250 Hz; (d) the GW170817 multi-messenger timeline — GW detection, GRB 170817A, kilonova AT2017gfo across the EM spectrum. Caption: "Ground interferometers detected GW150914 (binary BH) and GW170817 (binary NS + EM counterpart), transforming GW astronomy into a multi-messenger science (§8.9–8.11)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 8 §8.9.1 (ground interferometer design — Michelson + Fabry–Pérot cavities + power recycling; 4-km aLIGO, 3-km Virgo/KAGRA; vacuum, isolation, squeezing), §8.9.2 (noise budget — seismic/thermal/quantum/gravity-gradient; sensitivity ~$10^{-23}$ Hz$^{-1/2}$), §8.10.1 (GW150914 — detection narrative, masses 36+29→62 $M_\odot$, $D_L \approx 410$ Mpc, $\rho \approx 24$, tests-of-GR), §8.11.1 (GW170817 — BNS merger, GRB 170817A, kilonova AT2017gfo, standard siren $H_0$, speed-of-gravity bound, tidal constraints). One worked example (8.4 GW150914 energy), one figure description, one worked-example status note.

**Exact next scope:** Installment 24 = Part 8 §8.12–8.14 per TOC (8d allocation):
- §8.12.1 GWTC-1 (11 events), GWTC-2 (50), GWTC-3 (90), O4/GWTC-4.0; selection functions; rates;
- §8.13.1 tests-of-GR catalog analyses: dispersion relations, ppE deviations, polarization tests, ringdown consistency;
- §8.14.1 LISA Pathfinder 2015–17 results; LISA architecture (2.5M km, 2035); Taiji/TianQin status;
- §8.14.2 Einstein Telescope & Cosmic Explorer designs; DECIGO/B-DECIGO; atom-interferometer detectors; lunar concepts.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-23 adopted standard detector/event conventions consistent with B40–B45/B91–B93.

**Cumulative word count (this installment):** 1,730 words per `wc -w` · **Cumulative treatise:** 78,473 words of 100,000 target (through Inst-22: 76,743 + this installment).

---
*End of PHYS-D35-Inst-23.md*
