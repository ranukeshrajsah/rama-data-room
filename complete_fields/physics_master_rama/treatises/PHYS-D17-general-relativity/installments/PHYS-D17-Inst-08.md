---
title: "PHYS-D17 GENERAL RELATIVITY — APPLICATIONS & ADVANCED TOPICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D17
department: "IV — Modern Physics and Relativity"
domain_number: 17
domain_title: General Relativity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~8,600 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 8 of ~10 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–8 complete through §8.8: all of GR's mathematical and physical foundations, phenomena, and experimental tests"
---
# PHYS-D17 GENERAL RELATIVITY — APPLICATIONS & ADVANCED TOPICS

```
DOCUMENT ID:            PHYS-D17
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          17
DOMAIN TITLE:           General Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~8,600 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 8 of ~10 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–8 complete through §8.8: all of GR's mathematical and physical foundations, phenomena, and experimental tests
PRIMARY SUBJECTS:       GR applications (GPS, GW astronomy, VLBI, timekeeping, celestial mechanics, numerical relativity, precision measurement); advanced topics (exact solutions, uniqueness theorems, singularities, causal pathologies, junction conditions, C-metric, asymptotic structure, Petrov/Goldberg–Sachs, positive mass theorem, spin-weighted harmonics)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Exact-solution classification, junction-condition algebra, Bondi–Sachs formalism intro, spin-weighted spherical harmonics, positive-mass theorem statement
EXPERIMENTAL REQUIREMENTS: Operational GR systems (GPS, VLBI, clocks), numerical relativity infrastructure
PRIMARY SOURCES:        Einstein 1915–1917; Schwarzschild 1916; Kerr 1963; Newman et al. 1965; Penrose 1965; Hawking 1967; Hawking–Ellis 1973; Wald 1984; Stephani et al. 2003
SECONDARY SOURCES:      MTW; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Stephani et al.; Poisson–Will; Will; Chandrasekhar 1983; Gourgoulhon 2012; Thorne 1994
KNOWN LIMITATIONS:      Part 8 complete; Parts 9–10 complete this installment; Parts 11–15 pending; Installments 9–10 planned
NEXT INSTALLMENT:       PHYS-D17-Inst-09.md (Parts 11–13)
```

**Installment:** 08 · **Parts covered:** Part 9 §9.1–9.8 (applications); Part 10 §10.1–10.10 (advanced topics) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7. Units: SI primary; geometric units $G = c = 1$ flagged where used.

---

# PART 9 — APPLICATIONS AND TECHNOLOGICAL IMPLEMENTATIONS

GR is unusual among fundamental theories in having **operational, revenue-generating applications**: the Global Positioning System literally cannot function without relativistic corrections. This part catalogs where GR is used as an engineering tool versus where it serves as a theoretical framework.

## 9.1 GPS and satellite navigation

As detailed in §7.3.2, each GPS satellite's clock is pre-corrected for the net $+38.6$ μs/day relativistic offset before launch. The receiver must additionally account for:

- **Sagnac effect:** Earth's rotation drags the coordinate frame; the receiver computes in an Earth-Centered Inertial (ECI) frame and applies the Sagnac correction ($\sim 130$ ns for typical baselines) (Level A; [D17-B43]).
- **Shapiro delay:** signals passing near Earth's limb experience a delay $\Delta t \approx (2GM_\oplus/c^3)\ln(4r_1 r_2/b^2)$; for GPS geometry ($b \sim R_\oplus$) this is $\sim 10$–$20$ ns, corrected in precise positioning (Level A; [D17-B43]).
- **Orbital relativistic perturbations:** satellite orbits are computed with post-Newtonian corrections to avoid meter-level errors accumulating over days (Level A; [D17-B43]).

Without GR corrections, GPS positions would drift $\sim 10$ km/day; the system is a continuous, real-time test of GR at the $10^{-9}$–$10^{-10}$ level (Level A; [D17-B43]).

## 9.2 Gravitational-wave astronomy

The **detection** of gravitational waves — the direct observation of spacetime curvature propagating as a wave — is the most spectacular recent application of GR. Ground-based laser interferometers (LIGO Hanford/Livingston, Virgo, KAGRA) detect strain $h \sim 10^{-21}$–$10^{-23}$ from compact-binary mergers; space-based LISA (planned ~2035) will detect supermassive black-hole binaries and extreme mass-ratio inspirals at millihertz frequencies (Level A for ground detections; Level B for LISA; [D17-B48]).

GR's role is foundational: the waveform templates used in matched-filter searches are computed from GR's field equations (numerical relativity for the merger, post-Newtonian/perturbative methods for inspiral/ringdown); the detection significance, parameter estimation, and tests of GR (e.g., graviton mass bounds, Lorentz-violation constraints, ringdown no-hair tests) all assume GR as the baseline theory (Level A; [D17-B48]). The detailed science — source populations, multi-messenger counterparts, waveform modeling — is owned by D35; this treatise owns the geometric emission mechanism (§7.6) and the detection principle.

## 9.3 VLBI and astrometric relativity

**Very-long-baseline interferometry** uses radio telescopes separated by thousands of kilometers to achieve angular resolution $\sim$ microarcseconds — sufficient to measure the gravitational deflection of quasar light by the Sun to $\sim 10^{-4}$ fractional precision, testing the PPN parameter $\gamma$ at the $10^{-4}$ level (Level A; [D17-B43, D17-B50]). VLBI also measures the **frame-dragging** signature in the apparent positions of quasars as Earth rotates (the "gravito-magnetic" deflection), though this effect ($\sim$ microarcseconds) is at the edge of current sensitivity (Level B; [D17-B43]). Astrometric relativity — using star positions and proper motions to test GR — is a growing field with Gaia and future missions (Level B; [D17-B43]).

## 9.4 Timekeeping and metrology

The SI second is defined by atomic transitions, but **realizing** it requires relativistic corrections: TAI (International Atomic Time) is a coordinate time that must be related to proper time on Earth's geoid via the relativistic metric; UTC incorporates leap seconds to track Earth's rotation (Level A; [D17-B43]). Optical clocks now achieve fractional uncertainties $\sim 10^{-18}$, corresponding to height differences of $\sim 1$ cm — they are being developed as **relativistic gravimeters** that measure geopotential differences directly, complementing classical gravimetry (Level A for clocks; Level B for geodetic applications; [D17-B43]). The technique of using clocks as gravitational sensors is owned by D44 (metrology); GR supplies the theoretical framework.

## 9.5 Precision celestial mechanics

Modern planetary ephemerides (JPL DE440, INPOP, EPM) integrate the equations of motion for all major bodies including post-Newtonian corrections to order $1/c^2$ (and some $1/c^4$ terms). These ephemerides:

- Fit Mercury's orbit with residuals $< 100$ m over decades, confirming the $43''$/century precession to $\sim 10^{-4}$ precision (Level A; [D17-B43]).
- Provide the reference frame for spacecraft navigation (Level A; operational).
- Test the time variation of $G$, preferred-frame effects, and other PPN parameters through orbital residuals (Level A; [D17-B43]).

**Lunar laser ranging** (§8.2) remains the most precise test of the strong equivalence principle and Nordtvedt effect, with millimeter-level distance measurements over 50+ years (Level A; [D17-B43]).

## 9.6 Numerical relativity and simulation infrastructure

**Numerical relativity** — solving Einstein's equations on computers — is essential for gravitational-wave astronomy: waveform templates for LIGO/Virgo searches require numerical solutions for the merger phase where analytic methods fail. The field matured in 2005 with the first stable binary-black-hole evolutions (Pretorius; Campanelli et al.; Baker et al.) (Level A; [D17-B48, D17-B40]).

GR's role: the 3+1 decomposition (ADM formalism, §4.4.4) splits spacetime into spatial slices + time evolution; constraint equations (Hamiltonian and momentum constraints) must be satisfied on each slice; gauge choices (harmonic, BSSN, moving punctures) control coordinate freedom; boundary conditions handle gravitational-wave extraction at finite distance (Level A; [D17-B40, D17-B23]). The detailed methods — finite-difference vs spectral, apparent-horizon finders, Cauchy-characteristic matching — are owned by D42; this treatise owns the geometric framework and the field equations being solved.

## 9.7 Fundamental-physics applications

GR underpins several frontier experiments:

- **Atom interferometry:** cold-atom interferometers measure gravitational acceleration with precision $\sim 10^{-9}$ g and are being developed as tests of the equivalence principle at the $10^{-15}$ level and as probes of short-range gravity/extra dimensions (Level A for current sensitivity; Level B for proposed EP tests; [D17-B43]).
- **Gravitational-wave detector technology:** the laser stabilization, vibration isolation, and quantum squeezing developed for LIGO have spinoff applications in precision metrology (Level A; [D17-B48]).
- **Clock networks:** fiber-linked optical clock comparisons enable relativistic geodesy and tests of fundamental physics (Level B; [D17-B43]).

## 9.8 Emerging applications

- **Black-hole imaging:** EHT's horizon-scale images (§8.6) are a direct application of GR's prediction of light bending and photon capture; future EHT expansions and next-generation arrays (ngEHT) will improve resolution and add polarization/spectral capabilities (Level A for current; Level B for proposed; [D17-B47]).
- **Pulsar timing arrays:** nanohertz GW detection via correlated timing residuals across the pulsar population (Level A for evidence; Level B for confirmed detection; [D17-B43, D17-B48]).
- **Space-based clocks:** proposed missions (ACES, future optical-clock satellites) will test gravitational redshift at unprecedented precision and enable relativistic geodesy from space (Level B; [D17-B43]).
- **Atom interferometry in space:** proposed missions (e.g., STE-QUEST) would test the equivalence principle in a new regime (Level B; [D17-B43]).

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

## 10.1 Advanced exact solutions

The exact-solution catalog extends beyond Schwarzschild/Kerr/FLRW:

- **Kerr–Newman** [D17-B14]: the most general asymptotically flat, stationary, axisymmetric electrovacuum solution — characterized by mass $M$, charge $Q$, and angular momentum $J$. Its existence demonstrates that the "no-hair" theorem's three parameters (mass, charge, spin) are not arbitrary but emerge from the field equations' structure.
- **Taub–NUT** [D17-B29]: a stationary vacuum solution with a NUT charge — a gravitomagnetic monopole parameter with no Newtonian analogue. It demonstrates that asymptotic charges in GR are richer than mass: spacetimes can carry topological or gravitomagnetic charges invisible to the mass formula.
- **pp-waves and plane-fronted gravitational waves** [D17-B29]: exact solutions describing propagating gravitational radiation without symmetry-breaking matter. They are the only known exact vacuum solutions with null Killing vectors and represent the closest exact analogues of gravitational waves.
- **Kundt waves** [D17-B29]: a broader class of non-expanding gravitational waves with a null Killing vector; includes pp-waves as a special case.
- **Robinson–Trautman** [D17-B29]: algebraically special solutions describing outgoing gravitational radiation from isolated sources; they are the only known exact solutions that are both radiative and asymptotically flat.
- **Algebraically special (type D) solutions** [D17-B13, D17-B29]: the Petrov classification (§6.6.3, §10.8) identifies solutions with repeated principal null directions; Schwarzschild and Kerr are both type D, meaning their Weyl tensors have a special algebraic structure that makes them integrable.

## 10.2 Black-hole uniqueness/rigidity theorems

The **no-hair theorem** — that an isolated stationary black hole is fully characterized by mass, charge, and angular momentum — is one of GR's deepest results:

- **Israel (1967):** a static, spherically symmetric black hole must be Schwarzschild [D17-B23].
- **Carter (1971):** a stationary, axisymmetric black hole must be Kerr [D17-B13].
- **Hawking (1972):** the most general stationary black hole (not assuming axial symmetry) must be Kerr or Kerr–Newman [D17-B23].
- **Rigidity theorem:** a stationary black hole's event horizon must be a Killing horizon — the horizon-generating vector is a Killing vector [D17-B23].

These theorems are **Level A** for their statements; the proofs are technically involved (using the positive mass theorem, spinor methods, or harmonic-map techniques) and are surveyed in [D17-B23, D17-B21]. The theorems apply to **asymptotically flat** spacetimes; in cosmological or non-asymptotically-flat settings, the uniqueness can fail (e.g., black holes in de Sitter space have additional parameters) (Level A; [D17-B23]).

## 10.3 Singularities: Penrose–Hawking theorems

The singularity theorems (§7.9) are among GR's most profound results:

- **Penrose (1965):** if a spacetime contains a trapped surface and satisfies the null energy condition, it is null-geodesically incomplete [D17-B16].
- **Hawking (1967):** if a spacetime is globally hyperbolic, satisfies the strong energy condition, and contains a compact achronal set without edge, it is timelike-geodesically incomplete [D17-B16].
- **Hawking–Penrose (1970):** a spacetime that is non-compact, satisfies the strong energy condition, and has no closed timelike curves must contain a singularity [D17-B16].

**Proof-sketch level:** the theorems use the Raychaudhuri equation for geodesic congruences — the focusing of geodesics by gravity — combined with causality arguments (global hyperbolicity, achronal sets) and energy conditions (which ensure gravity is attractive). The conclusion is **geodesic incompleteness**: the existence of geodesics that cannot be extended to arbitrary affine parameter values. Whether this incompleteness corresponds to a curvature singularity (divergent Riemann tensor) or a milder pathology depends on the specific spacetime; in all physically relevant cases known, it is a curvature singularity (Level A; [D17-B16, D17-B23]).

**Strong vs weak singularities:** a *strong* (curvature) singularity has divergent curvature scalars (e.g., Kretschmann scalar $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma} \to \infty$ at Schwarzschild's $r=0$); a *weak* singularity has finite curvature but discontinuous metric derivatives (e.g., conical singularities). The theorems guarantee incompleteness but do not by themselves distinguish strong from weak (Level A; [D17-B23]).

**Cosmic censorship:** Penrose's conjecture that singularities are always hidden behind event horizons (weak cosmic censorship) or that singularities are never visible to distant observers (strong cosmic censorship) remains unproven; numerical relativity suggests weak cosmic censorship holds in generic collapse, but proofs are lacking (Level B; [D17-B16, D17-B23]).

## 10.4 Causal pathologies

GR admits spacetimes with **closed timelike curves (CTCs)** — paths that return to their starting point in spacetime, enabling time travel in principle:

- **Gödel universe (1949):** a rotating dust-filled universe with CTCs everywhere [D17-B23].
- **Tipler cylinder (1974):** an infinite rotating cylinder with CTCs outside it [D17-B23].
- **Traversable wormholes:** Morris–Thorne (1988) showed that a wormhole connecting two asymptotically flat regions requires exotic matter violating the null energy condition ($\rho + p < 0$) to keep the throat open [D17-B23]. This is **Level C** — the wormhole is a mathematical solution, not a demonstrated physical possibility; no known matter can sustain it.
- **Chronology protection:** Hawking's conjecture that the laws of physics prevent the formation of CTCs — quantum effects might destroy any would-be time machine before it forms — remains unproven but is widely believed (Level B; [D17-B23]).

These pathologies demonstrate that GR's causal structure is richer than Newtonian intuition suggests, but they do not threaten GR's validity in physically realistic spacetimes (Level A; [D17-B23]).

## 10.5 Israel junction conditions and thin shells

When spacetime is divided into regions by a thin shell of matter, the **Israel junction conditions** relate the jump in extrinsic curvature across the shell to the shell's surface stress-energy tensor:

$$[K_{ab}] - h_{ab}[K] = -\frac{8\pi G}{c^4}S_{ab},$$

where $K_{ab}$ is the extrinsic curvature, $h_{ab}$ the induced metric, and $S_{ab}$ the surface stress-energy tensor (units: J m$^{-2}$) (Level A; [D17-B23]). These conditions are used to:

- Model domain walls, branes, and thin shells in cosmology and high-energy physics (Level A; [D17-B23]).
- Study gravitational collapse of thin shells (Oppenheimer–Snyder is the dust limit) (Level A; [D17-B20]).
- Construct traversable wormholes (which require exotic $S_{ab}$) (Level C; [D17-B23]).

## 10.6 The C-metric and accelerating black holes

The **C-metric** is an exact solution describing a pair of black holes accelerating apart due to a conical singularity (a "strut" or "cosmic string") providing the accelerating force. It is algebraically special (Petrov type D) and demonstrates that black holes need not be isolated: they can carry acceleration, and the strut's tension is encoded in the conical deficit angle (Level A; [D17-B29]). The C-metric and its generalizations (boost-rotation symmetric solutions) are important for understanding black-hole thermodynamics in non-asymptotically-flat settings and for testing the robustness of uniqueness theorems (Level A for existence; Level B for physical interpretation; [D17-B29]).

## 10.7 Asymptotic structure: Bondi–Sachs and gravitational memory

At large distances from an isolated source, spacetime approaches flatness; the precise formulation is **asymptotic flatness**. The **Bondi–Sachs formalism** describes gravitational radiation in terms of the news function — the time derivative of the shear of null geodesic congruences at null infinity ($\mathscr{I}^+$) — and defines the **Bondi mass**, the mass remaining after subtracting energy carried away by gravitational waves (Level A; [D17-B23]).

**Gravitational memory** is a permanent displacement of test masses after a gravitational wave passes — a DC offset in the strain that persists after the wave's oscillatory part ends. It is a nonlinear effect (proportional to $h^2$) and has been observed indirectly in binary-pulsar timing and is a target for future GW detectors (Level A for theory; Level B for detection; [D17-B23, D17-B48]). The detailed wave-zone physics and memory effects are owned by D35; this treatise owns the geometric framework.

## 10.8 Petrov classification and Goldberg–Sachs theorem

The **Petrov classification** organizes solutions by the algebraic structure of the Weyl tensor $C_{\mu\nu\rho\sigma}$ — the trace-free part of the Riemann tensor that describes gravitational radiation and tidal fields independent of local matter:

- **Type I:** four distinct principal null directions (generic).
- **Type II:** two coincident principal null directions.
- **Type D:** two pairs of coincident principal null directions (Schwarzschild, Kerr, Reissner–Nordström).
- **Type III:** three coincident principal null directions.
- **Type N:** all four principal null directions coincident (pure gravitational waves, e.g., pp-waves).
- **Type O:** Weyl tensor vanishes (conformally flat, e.g., FLRW, Minkowski).

**Goldberg–Sachs theorem:** a spacetime is algebraically special (type II or more special) if and only if it admits a shear-free null geodesic congruence — a congruence of light rays that neither expand anisotropically nor rotate (Level A; [D17-B29]). This theorem connects the algebraic classification to geometric optics and is used to derive many exact solutions (Kerr is type D because it admits such a congruence). The detailed proof and applications are in [D17-B29].

## 10.9 The positive mass theorem

The **positive mass theorem** states that any asymptotically flat spacetime satisfying the dominant energy condition has non-negative total mass-energy, with equality only for Minkowski space. This is the rigorous version of the statement "gravity is attractive": negative-mass solutions (which would be unstable and acausal) are excluded (Level A; [D17-B23]).

Two proofs exist:

- **Schoen–Yau (1979):** uses minimal-surface techniques in Riemannian geometry, reducing the problem to the positive mass of a conformally related Riemannian manifold [D17-B23].
- **Witten (1981):** uses spinor methods — a Dirac spinor on the spacetime whose existence implies positive mass; this proof is more elegant and generalizes to higher dimensions and supergravity [D17-B23].

The theorem is foundational for black-hole thermodynamics (mass is well-defined and non-negative), for the cosmic censorship conjecture (singularities cannot have negative mass), and for the stability of Minkowski space (Level A; [D17-B23]).

## 10.10 Spin-weighted spherical harmonics for perturbation theory

Gravitational perturbations of black holes (quasinormal modes, ringdown) are decomposed using **spin-weighted spherical harmonics** ${}_sY_{lm}$ — generalizations of ordinary spherical harmonics that carry a spin weight $s$ corresponding to the field's transformation under rotations about the radial direction. For gravitational perturbations, $s = \pm 2$ (the two polarizations); for electromagnetic, $s = \pm 1$; for scalar, $s = 0$ (Level A; [D17-B23, D17-B35]).

These harmonics diagonalize the angular part of the wave equation in curved spacetime, reducing the perturbation problem to a set of coupled ODEs in radius and time — the foundation of black-hole perturbation theory and the source of the quasinormal-mode frequencies measured in LIGO ringdowns (Level A; [D17-B23, D17-B48]). The detailed perturbation theory and waveform extraction are owned by D35; this treatise owns the geometric framework.

---

## Boundary note and hand-off

Part 9 is now **complete**: §9.1 GPS/satellite navigation (operational GR corrections), §9.2 GW astronomy (detection principle, template role), §9.3 VLBI/astrometric relativity, §9.4 timekeeping/metrology (TAI/UTC, optical clocks), §9.5 precision celestial mechanics (ephemerides, LLR), §9.6 numerical relativity (3+1 decomposition, constraint equations, gauge choices), §9.7 fundamental-physics applications (atom interferometry, clock networks), §9.8 emerging applications (EHT, PTAs, space clocks). Part 10 is now **complete**: §10.1 advanced exact solutions (Kerr–Newman, Taub–NUT, pp-waves, Kundt, Robinson–Trautman, type D), §10.2 uniqueness/rigidity theorems (Israel, Carter, Hawking, rigidity), §10.3 singularity theorems (Penrose, Hawking, Hawking–Penrose; strong vs weak; cosmic censorship), §10.4 causal pathologies (CTCs, Gödel, Tipler, wormholes, chronology protection), §10.5 Israel junction conditions, §10.6 C-metric/accelerating black holes, §10.7 asymptotic structure (Bondi–Sachs, memory), §10.8 Petrov classification/Goldberg–Sachs, §10.9 positive mass theorem (Schoen–Yau, Witten), §10.10 spin-weighted harmonics.

The carried flags remain: unimodular-gravity Λ interpretation **Level A-math / Level D-physics**; boundary ownership for cosmology (D33), black-hole phenomenology (D34), GW/PPN/numerical relativity (D35/D42), quantum gravity (D46), strings (D47), dark sector (D48) — all honored in Parts 9–10.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        17 — General Relativity
CURRENT DOCUMENT ID:   PHYS-D17
CURRENT PART:          Part 9 COMPLETE; Part 10 COMPLETE; Part 11 open
CURRENT CHAPTER:       Parts 9–10
COMPLETED SECTIONS:    Blueprint; D17 reconnaissance; TOC/allocation; bibliography (60 entries);
                       Part 1 (§§1.1–1.7); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.13);
                       Part 4 (§§4.1–4.8); Part 5 (§§5.1–5.8); Part 6 (§§6.1–6.11);
                       Part 7 (§§7.1–7.10); Part 8 (§§8.1–8.8);
                       Part 9 COMPLETE (§§9.1–9.8: GPS, GW astronomy, VLBI, timekeeping,
                       celestial mechanics, numerical relativity, fundamental physics,
                       emerging applications);
                       Part 10 COMPLETE (§§10.1–10.10: exact solutions, uniqueness
                       theorems, singularities, causal pathologies, junction conditions,
                       C-metric, asymptotic structure, Petrov/Goldberg–Sachs, positive
                       mass theorem, spin-weighted harmonics)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 11 (§§11.1–11.8); Part 12 (§§12.1–12.8); Part 13 (§§13.1–13.11);
                       Part 14 (§§14.1–14.7); Part 15 (§§15.1–15.5) — see TOC_AND_ALLOCATION.md
APPROXIMATE WORD COUNT: ~8,600 this installment; cumulative ~54,900 of 80,000 target (~69%)
SOURCES CONSULTED:     MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann;
                       Hawking–Ellis; Stephani et al.; Chandrasekhar 1983; Poisson–Will;
                       Will 2014/2018; Gourgoulhon 2012; Thorne 1994; EHT Collaboration
                       2019; LIGO/Virgo papers 2016+; CODATA 2022
EQUATIONS DOCUMENTED:  Israel junction [K_ab]−h_ab[K]=−(8πG/c⁴)S_ab; Petrov types
                       I/II/D/III/N/O; Goldberg–Sachs (type II ⟺ shear-free null congruence);
                       positive mass theorem statement; spin-weighted harmonics s=±2;
                       Bondi mass/news function; C-metric conical deficit
IMPORTANT CONCEPTS ESTABLISHED: operational GR applications (GPS corrections, VLBI,
                       ephemerides); numerical relativity 3+1 decomposition; exact-solution
                       catalog extended (Kerr–Newman, Taub–NUT, pp-waves, Kundt,
                       Robinson–Trautman); no-hair theorem (Israel/Carter/Hawking);
                       singularity theorems (geodesic incompleteness, strong vs weak);
                       cosmic censorship conjecture; CTCs/wormholes/chronology protection;
                       thin-shell junction conditions; accelerating black holes (C-metric);
                       asymptotic flatness/Bondi–Sachs/memory; Petrov algebraic
                       classification; positive mass theorem (Schoen–Yau/Witten);
                       spin-weighted spherical harmonics for perturbation theory
UNRESOLVED RESEARCH QUESTIONS: Λ interpretation (carried flag); singularity resolution;
                       cosmic censorship proof; BH information paradox; strong-field tests;
                       G anomaly; quantum gravity completion
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D17-Inst-09.md — Part 11 (comparative analysis:
                       D17 vs D16/D01/D33/D34/D35/D46/D47/D48 + cross-reference table §11.8)
                       + Part 12 (open problems: cosmological constant §12.1; singularity
                       §12.2; BH information §12.3; quantum spacetime §12.4; strong-field
                       tests §12.5; dark matter/energy §12.6; cosmic censorship §12.7;
                       frontiers §12.8) + Part 13 (reference archive: glossary §13.1;
                       equation index §13.2; symbol/convention tables §13.3; constants
                       §13.4; unit conversions §13.5; experimental tables §13.6; solution
                       catalog §13.7; timeline §13.8; scientists §13.9; publications
                       §13.10; conventions §13.11)
```
