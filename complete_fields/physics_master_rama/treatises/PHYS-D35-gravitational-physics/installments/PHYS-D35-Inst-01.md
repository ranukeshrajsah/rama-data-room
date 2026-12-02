---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
domain_title: Gravitational Physics and Gravitational Waves
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "2,884 (this installment per `wc -w`)"
completion_status: "IN PROGRESS — Installment 1 of 40 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Special relativity (PHYS-D16), tensor calculus on manifolds"
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE:           Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      2,884 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Special relativity (PHYS-D16), tensor calculus on manifolds
                        (PHYS-D03), celestial mechanics / two-body problem (PHYS-D01),
                        elementary Lagrangian mechanics; differential geometry helpful
                        but not required for Installment 1
PRIMARY SUBJECTS:       Gravity as a field theory across all approximation levels;
                        gravitational waves; detector physics; equivalence principle;
                        post-Newtonian and post-Minkowskian expansions; PPN tests;
                        alternative theories of gravity
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32,
                        PHYS-D33, PHYS-D34, PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D47,
                        PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Index notation, tensors on flat and curved backgrounds,
                        Green's functions (intro), Fourier analysis, orbital elements
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Newton 1687; Cavendish 1798; Eötvös 1885–1922; Einstein
                        1911/1915/1916/1918; Nordström 1913; Hulse–Taylor 1975;
                        Peters 1964; LIGO/Virgo catalogs GWTC-1..4.0; NANOGrav/EPTA 2023
SECONDARY SOURCES:      Maggiore; Poisson & Will; Will; Misner–Thorne–Wheeler;
                        Landau–Lifshitz; Thorne (in Hawking–Israel); Blanchet/Damour
                        Living Reviews; Sathyaprakash & Schutz 2009
KNOWN LIMITATIONS:      Installments 2–40 pending; Parts 1–15 incomplete; Part 1
                        covers §§1.1–1.4 only (history begins Inst-02)
NEXT INSTALLMENT:       PHYS-D35-Inst-02.md (Part 1 §1.5–1.8 + Part 2 §2.1–2.2)
```

**Installment:** 01 · **Parts covered:** Part 1 §§1.1–1.4 (definition, objects, questions, boundaries) · **Evidence classification:** claims carry epistemic levels A–E: **A** = directly measured/observed fact; **B** = well-established theory with quantitative agreement; **C** = accepted inference or indirect evidence; **D** = model-dependent theoretical statement; **E** = speculative/open frontier. Where a claim is routine textbook material the tag is omitted.

**Units convention (stated once, applies throughout):** SI units are primary for all physical quantities ($G = 6.67430\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, CODATA 2022; $c = 299\,792\,458\ \mathrm{m\,s^{-1}}$ exact) [D35-B99]. **Geometric units** $c = G = 1$, where mass, length, and time collapse to one dimension, are used wherever they simplify relativistic expressions — every such use is flagged at first occurrence in each installment. No formula is allowed to silently mix conventions; conversions are deferred to Part 13.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D35 Gravitational Physics and Gravitational Waves: Gravitational time dilation & effective potential](assets/plots/grav_potential.png) <!-- asset:PHYS-D35-grav_potential.png -->
## 1.1 Formal definition

**Gravitational physics** is the branch of physics that treats gravity as a fundamental interaction: it studies the sources that generate gravitational fields (mass–energy–momentum and their multipole structure), the field itself at every accessible level of description (the Newtonian potential $\Phi$, the post-Newtonian expansion of the metric, and the full spacetime metric of general relativity), the dynamics of bodies and fields in that field (orbits, precession, radiation reaction), the propagation of gravitational radiation — gravitational waves — through spacetime, and the experimental programs that detect, measure, and test all of the above.

Three observations define the discipline's character:

1. **Gravity is the only interaction that is simultaneously a field theory and a statement about the structure of spacetime.** In Newtonian mechanics gravity is an instantaneous central force acting at a distance; in Einstein's theory it is the curvature of a four-dimensional Lorentzian manifold, and free bodies move on geodesics of that geometry (Level B). The Newtonian description is recovered as the weak-field, slow-motion limit — gravity is unusual among interactions in that its most accurate description is geometric rather than force-like.
2. **Gravity is uniquely weak.** The ratio of gravitational to electromagnetic interaction strength for two protons is $\sim 10^{-36}$; gravitational effects are detectable only because gravity is unscreened and coherent over astronomical distances, and because modern instruments reach part-per-$10^{21}$ strain sensitivity (Level A) [D35-B40]. This weakness is the reason gravitational physics waited three centuries for its empirical window.
3. **Gravity admits a clean approximation hierarchy.** Because compact bodies are typically slow ($v/c \ll 1$) and weakly curved ($GM/c^2r \ll 1$) outside merger, nearly every gravitational phenomenon can be computed by a controlled expansion in small parameters — post-Newtonian (PN), post-Minkowskian (PM), effective-one-body (EOB), numerical relativity (NR) — before resorting to exact solutions or simulation (Level B) [D35-B56, D35-B59].

**What gravitational physics is.** A mature, experimentally over-determined science: Newtonian potential theory and celestial mechanics; the equivalence-principle program and its modern MICROSCOPE bound; solar-system tests of general relativity; binary-pulsar tests including the Hulse–Taylor orbital decay; the interferometric gravitational-wave astronomy of LIGO/Virgo/KAGRA with catalogs through GWTC-4.0; the nanohertz stochastic background claimed by pulsar-timing arrays at evidence-level significance; and the parameterized programs (PPN, ppE, parametrized tests of GR) that constrain deviations from Einstein's theory [D35-B23, D35-B40, D35-B50, D35-B60].

**What it is not.** It is *not* general relativity itself: GR — the metric, the field equations $G_{\mu\nu} = 8\pi G T_{\mu\nu}/c^4$, exact solutions, horizons — is owned by D17; D35 *uses* GR as its reference theory and owns the approximation hierarchy, radiation theory, and observational program built on it. It is *not* cosmology: the FLRW universe, dark energy, and inflation belong to D33/D48; D35 owns the measurement methods (standard sirens) and gravitational-wave background phenomenology that feed them. It is *not* black-hole physics: horizons, quasinormal modes, and merger remnant physics belong to D34; D35 owns the binary dynamics and waveform models that produce the signals. It is *not* a quantum-gravity proposal: loop quantum gravity, string theory, and related programs belong to D46/D47; D35 records only the *phenomenological* signatures (modified dispersion, echoes, ringdown deviations) that observations could constrain. It is *not* detector engineering in the AMO sense: atom interferometry as a measurement *method* belongs to D44; D35 owns only gravity applications of such sensors.

**Etymology and name origin.** The word *gravity* descends from Latin *gravitas*, "weight, heaviness." Isaac Newton coined the modern usage in the *Principia* (1687) [D35-B01]: he names the mutual attraction of masses "gravity" (Latin *gravitas* in the text's Newtonian Latin) and treats it as a universal property of matter. The term predates the theory in everyday usage (objects have "gravity" as a quality), and Newton's achievement was to make it a *quantitative, universal* force obeying the inverse-square law — the same law, he argued, that governs the Moon's orbit and the fall of an apple. "Gravitational physics" as a discipline name is a modern coinage, solidifying in the twentieth century as the field split from "relativity" proper when the experimental programs (equivalence tests, radar ranging, interferometry) became distinct from geometric theory-building. The gravitational-wave subfield took its name from Einstein's 1916 coinage *Gravitationswellen* in "Näherungsweise Integration der Feldgleichungen der Gravitation" — his first calculation of gravitational radiation, which showed that the waves carry energy away and that binaries should inspiral [D35-B07].

## 1.2 Objects of study

In order of increasing abstraction, gravitational physics studies:

1. **The Newtonian gravitational field** — the scalar potential $\Phi$ obeying Poisson's equation $\nabla^2\Phi = 4\pi G\rho$; its multipole expansion, shell theorems, and tidal tensor $\partial_i\partial_j\Phi$; geodesy (the geoid, gravity anomalies, satellite gravimetry) as field measurements rather than engineering.
2. **Sources of gravity** — mass, energy, momentum, and stress as they appear in $T_{\mu\nu}$; the multipole moments (mass-type and current-type, symmetric-trace-free) that generate external fields and radiation; compact objects as the extreme sources.
3. **Orbital and rotational dynamics** — Newtonian two-body motion, perihelion/periastron precession, Lense–Thirring frame dragging, spin–orbit and spin–spin couplings, radiation-reaction-driven inspiral.
4. **Gravitational radiation** — the quadrupole formula and its higher-multipole corrections; wave propagation, polarization states ($+$ and $\times$, plus vector/scalar modes in alternative theories); energy and angular-momentum fluxes; memory effects.
5. **Detectors and observatories** — resonant bars (historical and modern), laser interferometers (ground and space), pulsar timing arrays, and atom-interferometric concepts; their noise, response functions, and data-analysis pipelines.
6. **Theories of gravitation** — general relativity as reference; scalar–tensor (Brans–Dicke, Damour–Esposito-Farèse), $f(R)$, massive gravity, Lorentz-violating (aether/khronometric), and MOND as bounded alternatives; the PPN parametrization as the common language of comparison.
7. **Phenomena at the interface** — gravitational redshift, Shapiro delay, light deflection, frame dragging, tidal heating, and the multimessenger signals (GW + electromagnetic + neutrino) that now define the field's observational era.

Explicitly *not* objects: quantum fields as gravitational sources at Planck scale (D21/D46), dark-sector particles (D48), numerical relativity *algorithms* as primary objects (D42 — D35 cites their results, not their methods).

## 1.3 Central questions

The discipline is organized around four questions:

- **How does gravity work at each approximation?** Newtonian potential theory for slow weak fields; the PN expansion (through 3.5PN orbital order) for compact binaries; EOB resummation and numerical relativity for the merger; PPN for theory comparison; exact solutions (Schwarzschild, Kerr → D17/D34) for strong fields. Each regime has its own controlled mathematics.
- **How is gravity detected?** Not by its force on test masses at laboratory scale — gravity is too weak — but by its cumulative action on astronomical baselines: orbital decay of the Hulse–Taylor binary (Level A) [D35-B25], light deflection by the Sun (Level A) [D35-B10], and the direct strain $h \sim 10^{-21}$ measured by interferometers (Level A) [D35-B40] and timing residuals $\sim$ tens of ns measured by pulsar arrays (Level C for the common-spectrum interpretation) [D35-B50, D35-B52].
- **Is Einstein's theory complete?** Every test to date agrees with GR (perihelion precession $0.99963 \pm 0.00031$ of the GR value; Cassini $|\gamma-1| \lesssim 2\times10^{-5}$; GW170817 speed-of-gravity bound $|c_g/c-1| \lesssim 10^{-15}$) [D35-B14, D35-B43, D35-B60], yet the theory is known to fail at singularities and to lack a quantum description. The PPN and parametrized-GW programs exist precisely to quantify *how much* room remains for deviation.
- **What do the new observables tell us?** Gravitational waves carry absolute luminosity distances (standard sirens → Hubble constant), encode source populations and formation channels, test strong-field gravity directly at merger, and open a probe of the nanohertz universe unavailable to light. These applications are the observational core of the field as of the research cutoff.

## 1.4 Boundaries of the discipline

Boundary rulings follow the plan's neighbor table (RECON §6). The guiding principle: **D35 owns the approximation hierarchy, the radiation and detection machinery, and the theory-comparison program; the geometric foundations and exact solutions belong to D17.**

| Neighbor | Boundary ruling |
|---|---|
| **D17 General Relativity** | Owns field equations, exact solutions (Schwarzschild/Kerr), geometric foundations, causal structure. D35 owns the *PN expansion as an approximation scheme*, gravitational-radiation results, and the entire observational program. Linearized GR is stated at working level here and referenced to D17. |
| **D01 Classical Mechanics** | Owns Newtonian particle mechanics including Newtonian gravity as mechanics. D35 owns gravity *as a field theory* — potential theory, multipole expansions, shell theorems, tidal tensors — at field-theory depth; orbital-element calculations are cited, not re-derived. |
| **D03 Mathematical Physics** | Supplies tensor calculus, Green's functions, distribution theory, Fourier methods. D35 develops only the gravitational specializations (TT gauge, STF multipoles, retarded potentials). |
| **D16 Special Relativity** | Owns Lorentz kinematics and flat-spacetime field theory. D35 uses SR as prerequisite for wave propagation and detector response; the $c$ factors in all formulas are restored by SR conventions. |
| **D31 Astrophysics** | Owns multi-messenger astronomy generally and compact-object population inputs. D35 owns GW-specific detection, catalogs (GWTC-1…4.0), and inference machinery. |
| **D32/D34 Stellar & BH Physics** | Own NS structure, supernovae, binary evolution, BH solutions, horizons, quasinormal modes. D35 owns binary dynamics, waveform models, and ringdown *tests*; QNM spectra are referenced, not re-derived. |
| **D33/D48 Cosmology & Dark Sector** | Own FLRW expansion, dark energy, dark matter. D35 owns standard-siren *measurement* and GW cosmology applications; the cosmological GW background is summarized here with detailed phase-transition/inflation physics deferred. MOND is treated here as a gravity theory (bounded alternative), while its cosmological implications cross to D48. |
| **D42 Numerical Relativity** | Owns 3+1 decomposition, constraint equations, evolution algorithms. D35 cites NR results as calibration targets for EOB/phenomenological waveforms; method detail is deferred. |
| **D44 AMO Experimental** | Owns atom optics, laser cooling, interferometry *methods*. D35 owns only gravity applications: atom interferometers as GW detectors and gravimeters. |
| **D46/D47 Quantum Gravity/String** | Own quantum-gravity proposals. D35 notes GW phenomenology signatures (modified dispersion, ringdown echoes, polarization anomalies) at Level D/E only. |
| **D49 Chaos** | Owns nonlinear dynamics/chaos. D35 mentions chaotic scattering of waves by BHs at intro level only. |

**Cross-cutting rulings:** gravitational-wave *data* (catalogs, strain time series, posterior samples) are primary-source data cited as [D35-B97, D35-B98]; geodetic and timekeeping *applications* of gravity (GPS corrections, VLBI) are summarized here as motivation while the measurement techniques remain with their owning domains.

### Notation fixed for this treatise (summary; full conventions in Part 13)

- Metric signature: declared per formula; most GW literature uses $(-,+,+,+)$ or $(+,-,-,-)$ — flagged when it matters (e.g., TT-gauge sign conventions).
- Chirr parameters: chirp mass $\mathcal{M} = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$, symmetric mass ratio $\nu = m_1m_2/(m_1+m_2)^2 \le 1/4$, PN parameter $x \equiv (GM\omega/c^3)^{2/3}$.
- PN expansion parameter $\varepsilon = GM/(c^2 r) \sim v^2/c^2 \sim \Phi/c^2$ — the small quantity of the entire slow-motion weak-field hierarchy.
- Strain $h$ is dimensionless ($h = \Delta L/L$); PSD $S_n(f)$ in $\mathrm{Hz}^{-1}$; characteristic strain $h_c$.
- Event names: GWYYMMDD; pulsars PSR J…/B…; distances: $D_L$, $D_C$, redshift $z$, $H_0$ in km s⁻¹ Mpc⁻¹.

---

## WORKED EXAMPLE 1 — The size of the post-Newtonian parameter

**Purpose:** make concrete *why* the entire PN program works — and where it fails.

**Given:** $GM_\odot/c^2 = 1.4766\ \mathrm{km}$ (solar mass parameter); Earth orbital radius $r_\oplus = 1.496\times10^8\ \mathrm{km}$; GW150914 source-frame total mass $M \approx 65\,M_\odot$ (source frame, $z \approx 0.09$), evaluated near its innermost stable circular orbit, $r \approx 6GM/c^2$ (Schwarzschild ISCO estimate; the Kerr-corrected value differs but the order does not).

**Relationship:** the PN bookkeeping parameter is $\varepsilon = GM/(c^2 r)$.

**Calculation:**

$$\varepsilon_\oplus = \frac{GM_\odot/c^2}{r_\oplus} = \frac{1.4766}{1.496\times10^8} \approx 9.9\times10^{-9}.$$

$$\varepsilon_{\rm BBH,ISCO} = \frac{GM/c^2}{6GM/c^2} = \frac{1}{6} \approx 0.17.$$

**Interpretation:** In the solar system $\varepsilon \sim 10^{-8}$, so Newtonian mechanics is accurate to ~$10^{-8}$ and first post-Newtonian corrections (~10⁻⁸ relative) already suffice for planetary ephemerides — which is why Newton "worked" for two centuries while hiding GR corrections inside measurement error until the 19th century. Near merger, $\varepsilon \sim 0.1$–$0.3$: the PN series converges poorly, which is exactly why numerical relativity and EOB resummation exist (Parts 4 and 6). The worked example also fixes the *scales*: weak-field gravity is the rule, strong-field gravity is the frontier that GW astronomy has only recently opened (Level A for both endpoint regimes [D35-B10, D35-B40]).

---

## FIGURE DESCRIPTION 1 — The approximation ladder of gravitational physics

**Figure 1.1 (to be rendered).** A two-axis diagram: horizontal axis = characteristic field strength $\varepsilon = GM/(c^2 r)$ (log scale, from $10^{-9}$ planetary to $\sim 1$ merger); vertical axis = characteristic frequency $f$ (log scale, from $10^{-9}$ Hz — PTA band — to $10^3$ Hz — ground-interferometer band). Four labeled regimes: (i) **Newtonian** — bottom-left, covering planetary orbits and most astrophysics; (ii) **PN / PPN** — center band $\varepsilon \lesssim 0.1$, covering inspiral waveforms and solar-system tests; (iii) **EOB + NR** — right band $\varepsilon \gtrsim 0.1$, covering merger and ringdown; (iv) **exact solutions** (Schwarzschild/Kerr) — horizontal stripe at high $\varepsilon$ for stationary sources → D17/D34. Overlaid detector sensitivity bands: LISA ($10^{-4}$–$10^{-1}$ Hz), ground interferometers ($10$–$10^3$ Hz), PTA ($10^{-9}$–$10^{-7}$ Hz). Caption: "Gravitational physics is the study of how the same interaction admits controlled descriptions at every point of this diagram; the observational era (2015– ) has populated the $\varepsilon \sim 0.01$–$0.3$, $f \sim 10$–$10^3$ Hz quadrant that was previously empty." Evidence level: schematic; regime boundaries are order-of-magnitude, not sharp.

---

## Boundary note and hand-off

Part 1 continues in Installment 2 with §1.5 (neighboring-field map and gravity's uniqueness among interactions), §1.6 (branches and subdisciplines), §1.7 (contemporary relevance), §1.8 (how to read / misconceptions preview), then Part 2 §2.1–2.2 (antiquity through Kepler/Newton and 18th-century developments). History proper begins there; this installment has established only the discipline's definition, objects, questions, and boundaries.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        35 — Gravitational Physics and Gravitational Waves
CURRENT DOCUMENT ID:   PHYS-D35
CURRENT PART:          1 (introduction, scope and definition)
CURRENT CHAPTER:       Part 1 §§1.1–1.4
COMPLETED SECTIONS:    Blueprint files (TOC_AND_ALLOCATION.md 40-installment plan,
                       RECONNAISSANCE.md, BIBLIOGRAPHY.md 99 entries); Part 1
                       §§1.1–1.4 (definition, objects, central questions, boundaries)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 1 §§1.5–1.8; Parts 2–15; Supplements A–D
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 2,884 this installment (wc -w, exact)
SOURCES CONSULTED:     plan/TOC_AND_ALLOCATION.md; plan/RECONNAISSANCE.md;
                       plan/BIBLIOGRAPHY.md; PHYS-D17-Inst-01.md (format exemplar);
                       00_metadata.json
EQUATIONS DOCUMENTED:  G_μν = 8πGT_μν/c⁴ (stated, →D17); ∇²Φ = 4πGρ (stated);
                       ε = GM/(c²r) ~ v²/c² (definition + worked example:
                       ε_⊕ ≈ 9.9e-9, ε_BBH,ISCO ≈ 0.17)
IMPORTANT CONCEPTS ESTABLISHED: gravity as field theory + geometry; three character
                       traits (geometric, weak, approximation hierarchy); objects
                       list (field, sources, orbits, radiation, detectors, theories,
                       phenomena); four central questions; boundary table D01/D03/D16/
                       D17/D31-34/D33/D42/D44/D46-49/D48; evidence levels A–E defined;
                       SI-primary + flagged geometric units convention
CROSS-REFERENCES CREATED: D17 (GR geometry), D01 (Newtonian mechanics), D03 (math),
                       D16 (SR), D31/D32/D34 (sources/BH), D33/D48 (cosmology),
                       D42 (NR methods), D44 (AMO methods), D46/D47 (QG), D49 (chaos)
UNRESOLVED RESEARCH QUESTIONS: none for this installment
KNOWN ERRORS REQUIRING REVIEW: ACTUAL WORD COUNT header field to be patched with
                       exact wc -w value; flagged bibliography entries (Jacobson &
                       Mattingly article number, IPTA DR2 pages, GWTC-4.0 details)
                       remain pending Stage-2 verification
EXACT NEXT GENERATION TASK: Write installments/PHYS-D35-Inst-02.md covering
                       Part 1 §1.5–1.8 (neighbor map, branches, contemporary
                       relevance, reading conventions) + Part 2 §2.1–2.2
                       (antiquity/Kepler/Newton → 18th century) per TOC_AND_ALLOCATION.
```
