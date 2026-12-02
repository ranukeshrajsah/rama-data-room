---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-33.md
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
ACTUAL WORD COUNT:      2,045 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 33 of 40 (see continuity record)
ACADEMIC LEVEL:         Reference archive — alphabetical indices and tables
PREREQUISITE KNOWLEDGE: Parts 1–12 complete (Inst-01–32)
PRIMARY SUBJECTS:       Glossary; equation index; symbol index; physical
                        constants; unit conversions; detector table
RELATED DOMAINS:        All treatise domains (cross-reference archive)
MATHEMATICAL REQUIREMENTS: None — reference material
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Treatise content (Inst-01–32); CODATA (B99)
SECONDARY SOURCES:      All cited bibliography keys
KNOWN LIMITATIONS:      Installments 34–40 pending; Parts 13–15 incomplete;
                        indices are representative, not exhaustive
NEXT INSTALLMENT:       PHYS-D35-Inst-34.md (Part 13 §13.7–13.12 per TOC:
                        experiment tables, event catalog, timeline,
                        scientists, datasets — per continuity record)
```

**Contents of this installment:** Part 13 §13.1–13.6 (glossary, equation index, symbol index, constants, conversions, detector table).

**Installment:** 33 · **Parts covered:** Part 13 §13.1–13.6 · **Evidence classification:** reference material — no new claims.

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE (part 1)

Part 13 is the treatise's reference archive — the indices, tables, and catalogs that make the technical content navigable. This installment covers the glossary (§13.1), equation index (§13.2), symbol index (§13.3), constants (§13.4), unit conversions (§13.5), and detector table (§13.6).

## 13.1 Glossary

The following glossary defines the key terms used throughout the treatise. Terms are alphabetical; cross-references are in parentheses.

- **Antenna pattern** — the detector's directional response $F_+, F_\times$ to GW polarizations; depends on sky position and polarization angle (§4.10.1).
- **Binary pulsar** — a pulsar in a binary system; nature's most precise gravity laboratory (§8.6).
- **Chirp mass** — $\mathcal{M} = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$; the mass combination measured from the GW frequency evolution (§4.7.2).
- **Christodoulou memory** — nonlinear GW memory sourced by the energy carried by the waves themselves (§10.8.1).
- **Einstein field equations** — $G_{\mu\nu} = 8\pi GT_{\mu\nu}/c^4$; the fundamental equation of GR (§5.4.1).
- **EOB (effective one body)** — a framework mapping the two-body problem onto an effective one-body in a deformed metric (§6.4.1, §10.4).
- **Equivalence principle** — the statement that gravitational and inertial mass are equal; WEP/EEP/SEP hierarchy (§3.2).
- **Fisher matrix** — the inverse of the parameter-covariance matrix; gives Cramér–Rao error bounds (§4.11.2).
- **Geodesic** — the straightest path through curved spacetime; free-particle trajectories (§5.4.2).
- **GW strain** — $h = \Delta L/L$; the dimensionless measure of GW amplitude (§3.7.1).
- **Hellings–Downs correlation** — the angular correlation pattern of a stochastic GW background in PTA data (§7.12.2).
- **IMR (inspiral-merger-ringdown)** — the three phases of a compact-binary coalescence (§7.6.1).
- **Kerr metric** — the exact solution for a rotating black hole; the no-hair theorem's spacetime (§7.6.2).
- **Lense–Thirring effect** — frame dragging by a rotating mass; gravitomagnetic precession (§7.2.2).
- **LIGO/Virgo/KAGRA** — the ground-based laser interferometer GW detectors (§8.9).
- **LISA** — Laser Interferometer Space Antenna; the ESA mHz GW mission (§8.14.1).
- **Matched filtering** — the optimal detection technique correlating data against template banks (§4.10.3).
- **MOND** — Modified Newtonian Dynamics; a galactic-scale alternative to dark matter (§6.7.5).
- **NR (numerical relativity)** — the numerical solution of Einstein's equations for strong-field dynamics (§4.13, §10.5).
- **PN (post-Newtonian)** — the expansion of GR in powers of $\varepsilon = GM/c^2r$ (§4.6, §5.5).
- **PPN (parameterized post-Newtonian)** — the framework parameterizing deviations from GR (§5.8, §6.6.1).
- **ppE (parametrized post-Einsteinian)** — the framework parameterizing waveform deviations from GR (§6.6.2, §10.9.2).
- **Pulsar timing array (PTA)** — an ensemble of millisecond pulsars used as a galaxy-scale GW detector (§7.12).
- **QNM (quasinormal mode)** — the damped oscillations of a perturbed black hole; the ringdown spectrum (§7.6.2).
- **Shapiro delay** — the gravitational time delay of light passing a massive body (§7.3).
- **Standard siren** — a GW source with absolute distance measurement; used for cosmology (§4.12.2).
- **STF (symmetric trace-free)** — the tensor decomposition used for multipole expansions (§4.1).
- **Tidal tensor** — $T_{ij} = \partial_i\partial_j\Phi$; the differential gravitational acceleration (§5.2.2).
- **TT gauge** — the transverse-traceless gauge; the physical GW polarizations (§4.3.2).
- **WEP/EEP/SEP** — the weak/Einstein/strong equivalence principles (§3.2).

## 13.2 Equation index

The following table lists the principal equations of the treatise with their section references. The full derivation references are in the cited sections.

| Equation | Section | Description |
|----------|---------|-------------|
| $\mathbf{F} = -Gm_1m_2\hat{\mathbf{r}}/r^2$ | §5.1.1 | Newton's law |
| $\nabla^2\Phi = 4\pi G\rho$ | §5.2.1 | Poisson equation |
| $\Phi = -G\int\rho/|\mathbf{x}-\mathbf{x}'|d^3x'$ | §5.2.1 | Potential integral |
| $T_{ij} = \partial_i\partial_j\Phi$ | §5.2.2 | Tidal tensor |
| $\ddot\xi^i = T^i{}_j\xi^j$ | §5.3.1 | Newtonian Jacobi equation |
| $G_{\mu\nu} = 8\pi GT_{\mu\nu}/c^4$ | §5.4.1 | Einstein field equations |
| $d^2x^\mu/d\tau^2 + \Gamma^\mu{}_{\nu\rho}\dot x^\nu\dot x^\rho = 0$ | §5.4.2 | Geodesic equation |
| $\Delta\varpi = 6\pi GM/[c^2a(1-e^2)]$ | §5.5.1 | Periastron advance |
| $L_{GW} = (G/5c^5)\langle\dddot Q_{ij}\dddot Q^{ij}\rangle$ | §5.6.1 | Quadrupole luminosity |
| $\dot f = (96/5)\pi^{8/3}(G\mathcal{M}/c^3)^{5/3}f^{11/3}$ | §5.6.2 | Chirp equation |
| $t_c = (5/256)(G\mathcal{M}/c^3)^{-5/3}(\pi f)^{-8/3}$ | §5.6.2 | Time to coalescence |
| $F = c^3\langle\dot h^{TT}_{ij}\dot h_{TT}^{ij}\rangle/16\pi G$ | §5.6.3 | Isaacson flux |
| $\Psi(f) = 2\pi ft_c - \phi_c - \pi/4 + (3/128\nu)(\pi GMf/c^3)^{-5/3}[1+\text{PN}]$ | §5.7.1 | TaylorF2 phase |
| $g_{00} = -1 + 2U/c^2 - 2\beta U^2/c^4$ | §5.8.1 | PPN metric |
| $h = F_+h_+ + F_\times h_\times$ | §5.9.1 | Detector response |
| $\rho^2 = 4\int|\tilde h|^2/S_n df$ | §5.9.2 | Matched-filter SNR |
| $\Box\bar h_{\mu\nu} = -16\pi GT_{\mu\nu}/c^4$ | §4.2.1 | Linearized wave equation |
| $h_{ij}^{TT} = (2G/c^4r)\ddot Q_{ij}^{TT}(t-r/c)$ | §4.4.2 | Quadrupole waveform |
| $\langle da/dt\rangle, \langle de/dt\rangle$ | §4.7.1 | Peters formulas |
| $\Delta t = (2GM/c^3)\ln(4r_1r_2/b^2)$ | §7.3.1 | Shapiro delay |
| $\Delta\nu/\nu = gH/c^2$ | §7.4.1 | Gravitational redshift |
| $\Gamma(\theta) = \frac32 x\ln x - \frac{x}{4} + \frac12 + \frac12\delta(x)$ | §7.12.2 | Hellings–Downs |

## 13.3 Symbol index

Key symbols used throughout the treatise:

| Symbol | Meaning | First defined |
|--------|---------|---------------|
| $G$ | Newtonian gravitational constant | §5.1.1 |
| $c$ | Speed of light | §3.5.1 |
| $\varepsilon$ | PN expansion parameter $GM/c^2r \sim v^2/c^2$ | §3.5.1 |
| $\Phi$ | Gravitational potential | §5.2.1 |
| $h_{\mu\nu}$ | Metric perturbation | §3.6.1 |
| $\bar h_{\mu\nu}$ | Trace-reversed metric perturbation | §3.6.1 |
| $h_+, h_\times$ | GW polarizations | §3.6.2 |
| $Q_{ij}$ | STF mass quadrupole moment | §4.4.2 |
| $M_L, J_L$ | STF mass/current multipole moments | §4.4.1 |
| $\mathcal{M}$ | Chirp mass | §4.7.2 |
| $\nu$ | Symmetric mass ratio $m_1m_2/M^2$ | §4.6.1 |
| $D_L$ | Luminosity distance | §4.12.2 |
| $S_n(f)$ | Noise power spectral density | §4.10.2 |
| $F_+, F_\times$ | Antenna pattern functions | §4.10.1 |
| $\rho$ | Signal-to-noise ratio | §4.10.3 |
| $\gamma, \beta$ | PPN parameters | §5.8.1 |
| $\Lambda$ | Tidal deformability | §7.7.2 |
| $\eta$ | Eötvös parameter (equivalence violation) | §8.2.1 |
| $\eta_N$ | Nordtvedt parameter (SEP violation) | §8.2.2 |
| $a_0$ | MOND critical acceleration | §6.7.5 |
| $\omega_{BD}$ | Brans–Dicke parameter | §6.7.1 |
| $m_g$ | Graviton mass | §6.7.3 |
| $\mu$ | Reduced mass / scalar field | §4.6.1 / §6.7.1 |
| $\chi$ | Dimensionless spin | §7.6.2 |
| $f_{GW}$ | GW frequency | §4.7.2 |
| $h_c(f)$ | Characteristic strain | §7.6.1 |
| $\Omega_{gw}(f)$ | GW energy-density spectrum | §7.9.2 |
| $H_0$ | Hubble constant | §4.12.2 |

## 13.4 Physical constants

CODATA 2022 recommended values [B99]:

| Constant | Value | Units |
|----------|-------|-------|
| $G$ | $6.67430(15)\times10^{-11}$ | m³kg⁻¹s⁻² |
| $c$ | $299792458$ | m/s (exact) |
| $\hbar$ | $1.054571817\times10^{-34}$ | J·s |
| $M_\odot$ | $1.98847\times10^{30}$ | kg |
| $R_\odot$ | $6.957\times10^8$ | m |
| $M_\oplus$ | $5.9722\times10^{24}$ | kg |
| $R_\oplus$ | $6.371\times10^6$ | m |
| $1\,\mathrm{Mpc}$ | $3.085677581\times10^{22}$ | m |
| $1\,\mathrm{pc}$ | $3.085677581\times10^{16}$ | m |
| $H_0$ | $67.4$–$73.0$ | km/s/Mpc (tension) |
| $\rho_c$ | $8.6\times10^{-27}$ | kg/m³ |
| $t_H$ | $13.8$ | Gyr |
| $a_0$ | $1.2\times10^{-10}$ | m/s² (MOND) |

## 13.5 Unit conversions

Useful conversions for gravitational physics:

- **Strain:** dimensionless; $h = \Delta L/L$; typical values $10^{-21}$–$10^{-23}$.
- **PSD:** $S_n(f)$ in Hz$^{-1}$ (strain²/Hz); $\sqrt{S_n}$ in Hz$^{-1/2}$; aLIGO ~$10^{-23}$ Hz$^{-1/2}$.
- **Flux:** $F$ in W/m²; $L_{GW}$ in W; quadrupole luminosity ~$10^{44}$ W for BNS.
- **Distance:** Mpc = $3.086\times10^{22}$ m; 1 AU = $1.496\times10^{11}$ m.
- **Mass:** $M_\odot = 1.989\times10^{30}$ kg; chirp mass in $M_\odot$ or kg.
- **Frequency:** Hz = s⁻¹; GW frequency $f_{GW}$; PTA band nHz–$\mu$Hz; ground band 10–1000 Hz; LISA band 0.1–100 mHz.
- **Angle:** rad = $206265''$ = $57.3°$; arcsec for astrometry; mas for pulsar timing.
- **Time:** yr = $3.156\times10^7$ s; Myr, Gyr for cosmology.
- **Energy:** $M_\odot c^2 = 1.787\times10^{47}$ J; GW150914 ~$5.4\times10^{47}$ J.

## 13.6 Detector table

| Detector | Type | Location | Arm length / Baseline | Band | Status | First run |
|----------|------|----------|----------------------|------|--------|-----------|
| aLIGO Hanford | Laser interferometer | Hanford, WA | 4 km | 10–1000 Hz | Operating (O4) | 2015 |
| aLIGO Livingston | Laser interferometer | Livingston, LA | 4 km | 10–1000 Hz | Operating (O4) | 2015 |
| Virgo | Laser interferometer | Cascina, Italy | 3 km | 10–1000 Hz | Operating (O4) | 2017 |
| KAGRA | Laser interferometer | Kamioka, Japan | 3 km | 10–1000 Hz | Operating (O4) | 2020 |
| LIGO-India | Laser interferometer | India | 4 km | 10–1000 Hz | Approved | ~2030 |
| LISA | Space interferometer | Heliocentric | 2.5M km | 0.1–100 mHz | Approved (2035) | — |
| Taiji | Space interferometer | Heliocentric | ~3M km | 0.1–100 mHz | In development | ~2035 |
| TianQin | Space interferometer | Geocentric | ~170k km | 0.1–100 mHz | In development | ~2030s |
| DECIGO | Space interferometer | Heliocentric | ~1000 km | 0.1–10 Hz | Proposed | — |
| ET | Ground interferometer | Europe (underground) | 10 km (triangular) | 1–10000 Hz | Proposed | — |
| CE | Ground interferometer | USA | 40 km | 5–5000 Hz | Proposed | — |
| AION/MAGIS-100 | Atom interferometer | Ground | ~100 m | 0.1–10 Hz | R&D | — |
| ZAIGA/ELGAR/MIGA/AEDGE | Atom interferometer | Ground/space | various | various | R&D | — |
| NANOGrav/EPTA/InPTA/PPTA | Pulsar timing array | Global | Galaxy-scale | nHz–$\mu$Hz | Operating | 2000s |
| AURIGA/NAUTILUS/EXPLORER | Resonant bar | Italy/USA | ~3 m | kHz | Completed | 1990s |

## Part 13 — interim synthesis

Part 13's first installment provides the reference archive: glossary, equation index, symbol index, constants, unit conversions, and detector table. These are the navigational tools for the treatise's technical content. The next installment completes Part 13 with the experiment/event/timeline/scientist/dataset tables.

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 13 §13.1.1 (glossary ~30 key terms), §13.2.1 (equation index ~20 principal equations), §13.3.1 (symbol index ~25 key symbols), §13.4.1 (physical constants CODATA 2022), §13.5.1 (unit conversions), §13.6.1 (detector table ~15 detectors). Reference material — no worked examples or new claims. **Part 13 half complete.**

**Exact next scope:** Installment 34 = Part 13 §13.7–13.12 per TOC (13b allocation):
- §13.7.1 GW event catalog table (selected events: GW150914, GW170817, GW190814, GW200105/200115, GW230529, O4a highlights);
- §13.8.1 binary-pulsar table (B1913+16, B1534+12, J0737−3039, J1738+0333, J1909−3744);
- §13.9.1 historical timeline (1687→2025);
- §13.10.1 key scientists table;
- §13.11.1 experiment/dataset pointers (GWOSC, GraceDB, NANOGrav, LISA docs);
- §13.12.1 classification systems (PN orders, PPN parameters, waveform families, detector bands).

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 cited; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit.

**Cumulative word count (this installment):** 2,045 words per `wc -w` · **Cumulative treatise:** 96,274 words of 100,000 target (through Inst-32: 94,229 + this installment).

---
*End of PHYS-D35-Inst-33.md*
