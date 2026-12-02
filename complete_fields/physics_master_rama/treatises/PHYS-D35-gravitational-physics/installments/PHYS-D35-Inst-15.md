---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-15.md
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
ACTUAL WORD COUNT:      2,802 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 15 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–5 complete (Inst-01–14); GR weak-field limit;
                        PN expansion; numerical methods at survey level
PRIMARY SUBJECTS:       Theoretical frameworks for gravitational physics:
                        Newtonian, linearized GR, gravitoelectromagnetism,
                        post-Newtonian, post-Minkowskian, effective one body,
                        numerical relativity
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Field theory; perturbation expansions; Hamiltonian
                        mechanics; numerical PDEs at survey level
EXPERIMENTAL REQUIREMENTS: None directly — framework survey
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Poisson & Will (B59); Damour
                        review (B67); Buonanno–Damour (B36); Damour–Nagar
                        (B37); Pretorius (B38); Campanelli/Baker (B39)
SECONDARY SOURCES:      MTW (B58); Will (B60); Blanchet review (B66);
                        Weinberg (B61)
KNOWN LIMITATIONS:      Installments 16–40 pending; Parts 6–15 incomplete;
                        frameworks presented at architecture level; detailed
                        coefficients deferred to cited reviews
NEXT INSTALLMENT:       PHYS-D35-Inst-16.md (Part 6 §6.5–6.9 per TOC:
                        phenomenological models; PPN framework; beyond-PN;
                        scalar–tensor, f(R), massive gravity, Lorentz-violating,
                        MOND; screening; model hierarchy — per continuity
                        record)
```

**Contents of this installment:** §6.1 Newtonian framework (§6.1.1 complete domain of validity) · §6.2 weak-field frameworks (§6.2.1 linearized GR; §6.2.2 gravitoelectromagnetism flagged) · §6.3 perturbative frameworks (§6.3.1 post-Newtonian; §6.3.2 post-Minkowskian) · §6.4 strong-field frameworks (§6.4.1 effective one body; §6.4.2 numerical relativity).

**Installment:** 15 · **Parts covered:** Part 6 §6.1–6.4 · **Evidence classification:** as Installments 1–14 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

Part 6 examines the *frameworks* — the coherent approximation schemes and models — that organize gravitational physics. The equations of Part 5 are the raw material; the frameworks are the structures that make them predictive. This installment covers the first four frameworks — Newtonian, linearized GR, gravitoelectromagnetism (flagged), post-Newtonian, post-Minkowskian, EOB, and NR — the scaffolding on which the full GR edifice is approximated.

## 6.1 The Newtonian framework

### 6.1.1 Newtonian gravity: field, orbits, and tides

Newtonian gravity is the $\varepsilon \to 0$ limit of GR — the framework in which $c \to \infty$, gravity is a force, and spacetime is absolute and flat. Its domain of validity is precisely delimited: it works when $v^2/c^2 \ll 1$ and $GM/c^2r \ll 1$, i.e., for slow motion in weak fields [Level B; B59]. Within that domain it is *complete* — the Poisson equation plus Newton's laws predict orbits, tides, and the motions of planets, stars, and galaxies to extraordinary precision (Mercury's orbit is Newtonian to ~1 part in $10^7$; the Moon's orbit to ~1 part in $10^{11}$ in some respects) [Level A for the precision; B for the framework].

The Newtonian framework's content, collected in Part 5 §5.1–5.3, comprises: the Poisson equation for the potential, the shell theorems, the tidal tensor, the orbital constants, and the two-body problem's closed-form conic-section solution. Its *limitations* are equally precise: it cannot describe gravitational waves (no radiation reaction), light bending (no spacetime curvature), gravitational time delay, or the strong-field regime near compact objects [Level B; B56, B59]. The Newtonian framework is not "wrong" — it is the correct leading-order approximation of GR in its domain — but it is *incomplete* as a fundamental theory, and every departure from it (perihelion advance, binary-pulsar decay, GW emission) is a measurement of the relativistic corrections [Level B].

## 6.2 Weak-field frameworks

### 6.2.1 Linearized GR: the weak-field wave framework

The first step beyond Newtonian is **linearized general relativity**: write $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$ with $|h_{\mu\nu}| \ll 1$ on a flat Minkowski background, expand the Einstein equations to first order in $h$, and impose the harmonic gauge $\partial^\nu\bar h_{\mu\nu} = 0$. The result is the sourced wave equation

$$\Box \bar h_{\mu\nu} = -\frac{16\pi G}{c^4}T_{\mu\nu},$$

with $\bar h_{\mu\nu} = h_{\mu\nu} - \frac12\eta_{\mu\nu}h$ the trace-reversed perturbation, whose retarded solution gives the gravitational-wave field of §4.2 [Level B; B56, B59]. This framework is the workhorse of gravitational-wave physics: it describes the propagation of weak gravitational waves in flat spacetime, the multipole radiation formalism of §4.4, and the detector response of §4.10. Its domain is the *wave zone* — far from the source, where $r \gg \lambda_{GW}$ — and it fails in the near zone (where the field is quasi-static and PN dynamics applies) and in the strong-field regime (where $h \sim 1$ and linearization breaks down) [Level B; B56, B64].

### 6.2.2 Gravitoelectromagnetism: the flagged analogy

**Gravitoelectromagnetism (GEM)** rewrites the weak-field, slow-motion limit of GR in a form analogous to Maxwell's equations: a gravitoelectric field $\mathbf{g} = -\nabla\Phi - \frac1c\partial_t\mathbf{V}$ sourced by mass, and a gravitomagnetic field $\mathbf{B}_g = \nabla\times\mathbf{V}$ sourced by mass currents, with a Lorentz-like force $\mathbf{F} = m(\mathbf{g} + \mathbf{v}/c\times\mathbf{B}_g)$ [Level B for the analogy's formal content; C for its use as a calculational tool — flagged]. GEM is valuable pedagogically (it makes frame dragging and Lense–Thirring precession intuitive) and practically (it gives correct leading-order gravitomagnetic effects like the Lense–Thirring precession of GP-B [B15] and the LAGEOS nodal precession [B16]).

But GEM is *not* a fundamental theory — it is a rewriting of the weak-field limit that fails in several essential ways [Level B; B56, B59]: (i) it has no gravitational radiation degrees of freedom (the "gravitoelectromagnetic waves" are not the TT polarizations of §4.3); (ii) the gravitomagnetic field is gauge/frame-dependent, not a physical observable; (iii) it is a $(v/c)^2$-truncated approximation that breaks down for relativistic sources; (iv) it cannot describe the strong-field regime or the nonlinear self-interaction of gravity. GEM is a *map*, not the territory — useful for intuition and leading-order calculations, but the full GR formalism of Part 4 is required for quantitative work [Level B; B56, B59].

## 6.3 Perturbative frameworks

### 6.3.1 The post-Newtonian framework

The **post-Newtonian (PN) framework** is the systematic expansion of GR in powers of $\varepsilon = GM/c^2r \sim v^2/c^2$, developed in §4.6 and cataloged in Part 5 §5.5–5.7. Its structure: conservative dynamics at integer PN orders ($\varepsilon^0$ Newtonian, $\varepsilon^1$ 1PN, $\varepsilon^2$ 2PN, $\varepsilon^3$ 3PN, $\varepsilon^4$ 4PN), dissipative radiation-reaction at half-integer orders ($\varepsilon^{3/2}$ 1.5PN, $\varepsilon^{5/2}$ 2.5PN, $\varepsilon^{7/2}$ 3.5PN), with the conservative sector known through 4PN and the dissipative through 3.5PN for nonspinning binaries [Level B; B66, B67]. The PN framework is *controlled* — each order comes with an error estimate $O(\varepsilon^{n+1})$ — but it is *asymptotic*: the series does not converge for $\varepsilon \to 1$ (the merger), so it must be truncated or resummed [Level B; B56]. Its domain is the inspiral regime $f \lesssim 100$–$300$ Hz for stellar-mass binaries, and it provides the analytic backbone of all waveform models [Level B; B66].

### 6.3.2 The post-Minkowskian framework

The **post-Minkowskian (PM) framework** is a different expansion: instead of expanding in $v/c$ (slow motion), it expands in powers of $G$ (weak field) at *fixed* velocities. The PM expansion is the gravitational analog of the post-Coulomb expansion in electrodynamics — it treats the gravitational interaction as a series in the coupling constant $G$, with each order corresponding to an additional graviton exchange [Level B; B66]. The PM framework is more general than PN in one sense (it does not assume slow motion) but less complete in another (it does not naturally incorporate radiation reaction, which is a near-zone/far-zone matching effect). The two frameworks are related by a dictionary: PN order $n$ corresponds to PM order $n+1$ for the conservative dynamics (because PN counts both $G$ and $v^2/c^2$, while PM counts only $G$), and modern work uses PM methods (scattering amplitudes, effective field theory) to compute PN coefficients more efficiently [Level B; B66, B67]. The PM framework is the natural language for high-energy gravitational scattering and for connecting GR to quantum field theory methods (Part 10, D46) [Level B].

## 6.4 Strong-field frameworks

### 6.4.1 The effective one body (EOB) framework

The **effective one body (EOB)** formalism [B36, B37] maps the two-body problem onto an equivalent one-body problem: a test particle of mass $\mu = m_1m_2/M$ moving in an effective metric that is a resummation of the PN expansion. The effective metric is a deformed Schwarzschild (or Kerr, for spinning binaries) metric whose deformation parameters are calibrated to NR; the dynamics is governed by a Hamiltonian that resums many PN terms into a closed form [Level B; B36, B67]. The key advantage: EOB waveforms remain well-behaved through the plunge and into the merger, where raw PN diverges — the resummation effectively extrapolates the PN series into the strong-field regime [Level B; B67]. EOB is the backbone of the SEOBNR waveform family (§4.9.2) and is the most accurate analytic framework for the late inspiral and merger [Level B; B36, B37].

### 6.4.2 Numerical relativity: the exact strong-field framework

**Numerical relativity (NR)** solves the full Einstein equations without approximation — the "exact" framework within GR — by formulating the 4D spacetime evolution as a 3+1 Cauchy problem (§4.13). The 2005 breakthroughs [B38, B39] made stable binary-black-hole merger simulations possible; modern codes (Einstein Toolkit, Spectral Einstein Code, BAM) can evolve binaries through inspiral, merger, and ringdown with controlled accuracy [Level B; B38, B39]. NR's role is calibration and validation: it provides the "ground truth" against which PN, EOB, and phenomenological models are calibrated, and it quantifies the modeling systematics that enter parameter estimation (§10.6) [Level B; B56, B82]. NR is computationally expensive (days to weeks per simulation on supercomputers) and covers a sparse parameter-space grid, so it cannot replace analytic models for detection — but it is indispensable for the merger regime where no perturbative method works [Level B; B38, B39].

## Part 6 — interim synthesis

Part 6's first installment has surveyed the approximation frameworks: Newtonian (complete in its domain), linearized GR (the wave-zone workhorse), GEM (flagged analogy), PN (the controlled inspiral expansion), PM (the coupling-constant expansion), EOB (the resummed strong-field bridge), and NR (the exact numerical solution). These frameworks are not alternatives but a hierarchy — each valid in a specific regime, each feeding the next. The next installment completes Part 6 with the phenomenological models (§6.5), the PPN and beyond-PN frameworks (§6.6), the alternative theories (§6.7), screening mechanisms (§6.8), and the model hierarchy (§6.9) that maps the full landscape.

## Worked Example 6.1 — Framework selection for a binary neutron star inspiral

*Purpose:* demonstrate how the framework hierarchy maps to a real source, showing which approximation applies at which frequency.

*Given:* a $1.4+1.4\,M_\odot$ BNS inspiraling from $f = 10$ Hz to merger at $f \sim 1000$–$2000$ Hz [Level B; B43, B56].

*Analysis:* at $f = 10$ Hz, $v/c \sim (\pi GMf/c^3)^{1/3} \sim 0.1$ and $\varepsilon \sim 0.01$ — deep in the PN regime; the TaylorF2 phase through 3.5PN is accurate to ~$10^{-3}$ rad [Level B]. At $f = 100$ Hz, $v/c \sim 0.3$, $\varepsilon \sim 0.08$ — still PN but corrections are significant; EOB resummation becomes preferable [Level B]. At $f = 300$–$500$ Hz, $\varepsilon \to 0.2$–$0.3$ — the PN expansion is breaking down; only EOB calibrated to NR or full NR can follow the plunge and merger [Level B; B38, B39]. At merger ($f \sim 1000$ Hz+), the remnant rings down via quasinormal modes — black-hole perturbation theory, not PN [Level B]. The framework selection is thus frequency-dependent: PN for early inspiral, EOB for late inspiral/plunge, NR for merger validation, QNM for ringdown [Level B; B56, B67].

*Unit checks:* $v/c$ dimensionless ✓; $\varepsilon$ dimensionless ✓; frequency in Hz ✓.

*Interpretation:* no single framework covers the full signal; the waveform stack of §4.9 is the practical implementation of this frequency-dependent framework selection. The BNS case is particularly clean because the inspiral is long (minutes in band) and the merger is brief — the PN regime dominates the detectable signal [Level B].

## Worked Example 6.2 — PN vs PM order correspondence

*Purpose:* verify the PN–PM dictionary and show why PM methods are efficient for computing PN coefficients.

*Given:* the conservative two-body dynamics is known through 4PN [Level B; B66].

*Analysis:* PN order $n$ counts powers of $\varepsilon \sim GM/c^2r$; PM order $m$ counts powers of $G$ at fixed velocity. Since $\varepsilon$ contains one power of $G$ (and one of $1/c^2$), a term of PN order $n$ contains $G^{n+1}$ relative to the leading Newtonian $G^1$ — i.e., PN-$n$ corresponds to PM-$(n+1)$ for the conservative sector [Level B; B66]. For example, the 1PN correction ($\varepsilon^1$) is PM-2 (two graviton exchanges); the 3PN correction is PM-4. This correspondence is why modern amplitude methods (scattering amplitudes, effective field theory) can compute high-order PN coefficients: they work in the PM framework where the $G$-expansion is natural, then translate back to PN via the dictionary [Level B; B66, B67]. The dictionary fails for radiation reaction, which is intrinsically a PN (near-zone/far-zone matching) effect, not a PM (pure scattering) effect [Level B].

*Unit checks:* $G$ powers dimensionless counting ✓; $\varepsilon$ dimensionless ✓.

*Interpretation:* the PN–PM dictionary is the bridge between the two perturbative frameworks; it explains why the conservative PN coefficients through 4PN could be computed efficiently using PM/scattering-amplitude methods, and why the dissipative sector remains PN-specific [Level B; B66].

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **6.1** (framework selection for BNS inspiral across frequency bands — PN → EOB → NR → QNM; Level B) and **6.2** (PN–PM order correspondence $n_{\rm PN} \leftrightarrow n_{\rm PM} = n+1$ for conservative sector; Level B). No new measurements; framework assignments follow B56, B66, B67.

## FIGURE descriptions (to be rendered)

- **Figure 6.1 (to be rendered).** Framework hierarchy and domains of validity: a two-dimensional diagram with axes $v/c$ (horizontal) and $GM/c^2r$ (vertical, or equivalently $\varepsilon$), showing the regions where Newtonian, PN, EOB, NR, and full GR apply; contour lines of constant $\varepsilon$; a trajectory showing a BNS inspiral moving from lower-left (Newtonian/PN) to upper-right (merger/NR) as it evolves. Caption: "The approximation frameworks are organized by the small parameters $v/c$ and $\varepsilon$; a binary inspiral traverses the diagram from weak-field slow-motion to strong-field fast-motion (§6.1–6.4)."

- **Figure 6.2 (to be rendered).** PN vs PM expansion structure: a schematic showing the PN expansion as a 2D grid in $(G, v^2/c^2)$ with conservative terms on integer diagonals and dissipative terms on half-integer diagonals; the PM expansion as a 1D series in $G$ at fixed $v$; arrows showing the dictionary mapping PN-$n$ to PM-$(n+1)$. Caption: "PN expands in $\varepsilon \sim GM/c^2r$ (both $G$ and $v^2/c^2$); PM expands in $G$ alone at fixed velocity; the conservative sectors are related by the PN–PM dictionary (§6.3)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 6 §6.1.1 (Newtonian framework — complete domain of validity $v^2/c^2, GM/c^2r \ll 1$; content summary; limitations: no GWs, light bending, time delay, strong field), §6.2.1 (linearized GR — $g = \eta + h$, trace-reversed $\bar h_{\mu\nu}$, harmonic gauge, sourced wave equation $\Box\bar h_{\mu\nu} = -16\pi GT_{\mu\nu}/c^4$; wave-zone domain; near-zone/strong-field failures), §6.2.2 (GEM — gravitoelectric/gravitomagnetic fields, Lorentz-like force; flagged analogy with explicit failure modes: no radiation DOF, gauge-dependent $\mathbf{B}_g$, $(v/c)^2$ truncation, no strong field), §6.3.1 (PN framework — $\varepsilon$-expansion, conservative at integer orders through 4PN, dissipative at half-integer through 3.5PN; controlled but asymptotic; inspiral domain), §6.3.2 (PM framework — $G$-expansion at fixed $v$; graviton-exchange picture; PN–PM dictionary $n_{\rm PN} \leftrightarrow n_{\rm PM} = n+1$ conservative; modern amplitude-method connection), §6.4.1 (EOB — effective one-body mapping, deformed Schwarzschild/Kerr metric, resummed Hamiltonian, NR calibration; late-inspiral/merger accuracy), §6.4.2 (NR — 3+1 Cauchy problem, 2005 breakthroughs, calibration/validation role, computational cost, sparse parameter coverage). Two worked examples (6.1 BNS framework selection; 6.2 PN–PM dictionary), two figure descriptions, one worked-example status note. **Part 6 half complete.**

**Exact next scope:** Installment 16 = Part 6 §6.5–6.9 per TOC (6b allocation):
- §6.5.1 phenomenological waveform families: IMRPhenom, SEOBNR, NRSurrogate;
- §6.5.2 (implicit in 6.5.1 — model hierarchy);
- §6.6.1 PPN framework: parameterized metric; Will's program; bounds on each parameter;
- §6.6.2 beyond-PN frameworks: parametrized post-Einsteinian (ppE), modified dispersion relations;
- §6.7.1 scalar–tensor theories: Brans–Dicke, Damour–Esposito-Farèse; $\omega_{BD}$ bounds; dipole radiation;
- §6.7.2 f(R) gravity: metric vs Palatini; chameleon/symmetron screening; constraints;
- §6.7.3 massive gravity: Fierz–Pauli, dRGT; ghosts/Vainshtein; viability status;
- §6.7.4 Lorentz-violating gravity: Einstein-aether, khronometric/Hořava; SME gravity sector; bounds;
- §6.7.5 MOND: Milgrom's law; relativistic completions (TeVeS) and constraints;
- §6.8.1 screening mechanisms: chameleon, symmetron, Vainshtein, K-mouflage — comparative;
- §6.9.1 model hierarchy: Newtonian → 1PN → 3.5PN → EOB/NR → exact GR; alternative-theory hierarchy; validity map.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-15 adopted standard framework conventions consistent with B56/B59/B66/B67.

**Cumulative word count (this installment):** 2,802 words per `wc -w` · **Cumulative treatise:** 60,636 words of 100,000 target (through Inst-14: 57,834 + this installment).

---
*End of PHYS-D35-Inst-15.md*
