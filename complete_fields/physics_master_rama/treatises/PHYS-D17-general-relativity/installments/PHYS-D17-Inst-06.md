---
title: "PHYS-D17 GENERAL RELATIVITY — THEORETICAL FRAMEWORKS & PHYSICAL PHENOMENA"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-Inst-06.md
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
actual_word_count: "7,057 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 6 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
primary_subjects: "Exact-solution framework (isometries, Petrov types), post-Newtonian/cosmological/alternative-gravity frameworks, quantum-gravity context; Mercury perihelion + light deflection/lensing/Shapiro delay"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Killing-vector algebra, Petrov classification, PPN expansion, FLRW reduction, null-geodesic deflection"
experimental_requirements: "Classical tests (perihelion, light deflection, Shapiro delay, lensing)"
primary_sources: "Einstein 1915–1917; Schwarzschild 1916; Kerr 1963; Newman et al. 1965; Friedmann 1922/1924; Penrose 1965; Hawking 1967"
secondary_sources: "MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Stephani et al.; Poisson–Will; Will; Chandrasekhar 1983"
known_limitations: "Installments 7–9 pending; Parts 7–15 incomplete; Part 6 now complete through §6.11; Part 7 open through §7.2"
next_installment: "PHYS-D17-Inst-07.md (Part 7 §7.3 onward; then Part 8)"
---
# PHYS-D17 GENERAL RELATIVITY — THEORETICAL FRAMEWORKS & PHYSICAL PHENOMENA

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
ACTUAL WORD COUNT:      7,057 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 through §6.5: manifolds, tensors, connections, curvature, geodesics, Killing vectors, field equations, T_μν, Bianchi identity, junction conditions, alternative formulations, linearized gravity/quadrupole formula
PRIMARY SUBJECTS:       Exact-solution framework (isometries, Petrov types), post-Newtonian/cosmological/alternative-gravity frameworks, quantum-gravity context; Mercury perihelion + light deflection/lensing/Shapiro delay
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Killing-vector algebra, Petrov classification, PPN expansion, FLRW reduction, null-geodesic deflection
EXPERIMENTAL REQUIREMENTS: Classical tests (perihelion, light deflection, Shapiro delay, lensing)
PRIMARY SOURCES:        Einstein 1915–1917; Schwarzschild 1916; Kerr 1963; Newman et al. 1965; Friedmann 1922/1924; Penrose 1965; Hawking 1967
SECONDARY SOURCES:      MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Stephani et al.; Poisson–Will; Will; Chandrasekhar 1983
KNOWN LIMITATIONS:      Installments 7–9 pending; Parts 7–15 incomplete; Part 6 now complete through §6.11; Part 7 open through §7.2
NEXT INSTALLMENT:       PHYS-D17-Inst-07.md (Part 7 §7.3 onward; then Part 8)
```

**Installment:** 06 · **Parts covered:** Part 6 §6.6–6.11 (completion of Part 6); Part 7 §7.1–7.2 (opened) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7. Units: SI primary; geometric units $G = c = 1$ flagged where used.

---

# PART 6 (concluded) — THEORETICAL FRAMEWORKS AND MODELS (continued)

§§6.1–6.5 mapped the nested frameworks — Newtonian gravity, special relativity, full GR, and linearized gravity — and the routes by which the theory is reached. This installment completes Part 6 with the remaining frameworks in which gravitational physics is actually practiced: the *exact-solution* framework (symmetry-organized exact metrics), the *post-Newtonian* framework (systematic weak-field expansion), the *cosmological* framework (GR restricted to homogeneous-isotropic matter), the *modified-gravity* framework (parametrized departures from GR), and the *quantum-gravity* framework (what GR demands of its successor). §6.10 closes the part with the consolidated comparison.

## 6.6 Exact-solution framework: isometries, symmetry classes, and Petrov types

### 6.6.1 Why exact solutions organize the field

The Einstein equations $G_{\mu\nu} + \Lambda g_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$ form a coupled system of ten nonlinear partial differential equations in ten metric components. Unlike linear field theories, there is no general solution and no superposition principle: two solutions cannot be added to make a third. Consequently, progress in GR has proceeded almost entirely through **exact solutions** — metrics that satisfy the field equations identically for a specified matter content — organized not by "solving" the equations in general but by imposing symmetry (Level A; [D17-B23, D17-B24, D17-B29]).

The organizing principle is the **isometry group**: the set of diffeomorphisms that leave the metric invariant, equivalently the set of **Killing vector fields** $\xi^\mu$ satisfying

$$\nabla_\mu \xi_\nu + \nabla_\nu \xi_\mu = 0,$$

introduced geometrically in §4.4 and used for conserved quantities in §5.2. Each independent Killing vector represents a continuous symmetry of spacetime — time-translation invariance, axial symmetry, spherical symmetry, boost symmetry — and each symmetry reduces the field equations from ten coupled PDEs to a tractable smaller system. The maximal number of independent Killing vectors in four dimensions is ten, attained only by the maximally symmetric spacetimes: Minkowski space, de Sitter space, and anti–de Sitter space (Level A; [D17-B23, D17-B30]).

### 6.6.2 The symmetry hierarchy of known solutions

The standard catalog of exact solutions, organized by isometry group (Level A; [D17-B29, D17-B21]):

- **Stationary, asymptotically flat, axisymmetric** — the family containing Schwarzschild (spherically symmetric, static) and Kerr (stationary, axisymmetric). Kerr has exactly two Killing vectors: $\partial_t$ (stationarity) and $\partial_\phi$ (axial symmetry); its third constant of motion, the Carter constant, is not generated by a Killing vector but by a hidden symmetry (a Killing *tensor*), a fact that makes Kerr integrable and underlies much of its special status (Level A; [D17-B13, D17-B29]).
- **Spherically symmetric** — Birkhoff's theorem (§4.7.3) forces the exterior to be Schwarzschild: spherical symmetry in vacuum is *more* restrictive than intuition suggests, since it also forbids gravitational radiation in the exterior.
- **Electrovacuum generalizations** — adding charge produces the Reissner–Nordström family (two horizons, inner Cauchy horizon), and adding both charge and rotation yields Kerr–Newman [D17-B14]; these solutions demonstrate that the two-parameter family (mass, angular momentum) plus charge exhausts the asymptotically flat black-hole solutions by the no-hair theorem (§4.7.4).
- **Homogeneous and isotropic** — the FLRW cosmologies of §6.8, with a six-dimensional isometry group (three spatial translations, three rotations) acting on each homogeneous slice.
- **Plane-wave and pp-wave spacetimes** — exact gravitational-wave solutions with null Killing vectors; the only known exact solutions describing propagating gravitational radiation without symmetry-breaking matter.
- **Algebraically special** — the Petrov classification (§6.6.3) cuts across the isometry hierarchy: Kerr and Schwarzschild are both Petrov type D, meaning their Weyl tensors have a repeated principal null direction — the algebraic signature of a "pure" gravitational field sourced by a single compact object.

Two further entries in the catalog deserve comment because they mark the framework's edges. **Taub–NUT space** [D17-B29] is stationary and carries a NUT charge — a gravitomagnetic-monopole parameter with no Newtonian analogue — and it demonstrates that "mass" in GR is not the only asymptotic charge: spacetimes can carry topological or gravitomagnetic charges invisible to the mass formula. **Bianchi-classified homogeneous but anisotropic cosmologies** show that the cosmological framework's isotropy assumption is a genuine restriction: GR admits homogeneous universes that are not isotropic, and whether our universe's isotropy is exact or approximate is an empirical question owned by D33 (Level A for existence; Level C for physical relevance; [D17-B29]).

### 6.6.3 The Petrov classification

Where isometry groups classify solutions by their *symmetries*, the **Petrov classification** classifies them by the algebraic structure of the Weyl tensor $C_{\mu\nu\rho\sigma}$ — the trace-free part of the Riemann tensor that carries the gravitational field in vacuum (§4.3). At each point the Weyl tensor defines a quartic equation for null directions (the **principal null directions**), and the number and multiplicity of its roots partition vacuum solutions into six algebraic types: **I** (general, four distinct roots), **II** (one repeated root), **D** (two repeated roots — the "Coulomb-like" type containing Schwarzschild and Kerr), **III** (one triple root), **N** (one quadruple root — pure gravitational radiation, exemplified by plane waves), and **O** (Weyl tensor vanishes — conformally flat, hence no gravitational field in vacuum) (Level A; [D17-B29, D17-B21]).

The classification is more than taxonomy. Type D solutions are precisely those admitting a repeated principal null direction aligned with the "Coulomb" part of the field — which is why the no-hair theorem (§4.7.4) can be phrased as "the exterior of a collapsed object is algebraically special"; type N solutions are the algebraic carriers of pure radiation; and the Goldberg–Sachs theorem links algebraic specialness to the existence of shear-free null geodesic congruences, connecting Petrov type to optical properties of the spacetime (Level A; [D17-B29]).

The integrability structure behind the classification is worth one paragraph because it explains why the catalog is finite and organized. The Killing equation is an overdetermined first-order system: a generic metric admits no Killing vectors at all, and the existence of even one imposes strong constraints propagated by the curvature tensor through the integrability conditions (the Killing vectors satisfy $\nabla_\mu\nabla_\nu\xi_\rho = R_{\rho}{}^{\sigma}{}_{\mu\nu}\xi_\sigma$-type relations). This is why exact solutions cluster into symmetry classes rather than forming a continuum: each symmetry assumption collapses the ten field equations to a small ODE/PDE system whose solution space can be classified exhaustively — the program carried out in Stephani et al.'s catalog [D17-B29] and, for the algebraically special vacuum case, by the Ehlers–Kundt and Goldberg–Sachs analyses (Level A; [D17-B29]).

### 6.6.4 What the exact-solution framework does and does not provide

The exact-solution framework is simultaneously the theory's greatest computational asset and its sharpest limitation. It provides: the test beds for every classical test (Mercury needs only the Schwarzschild effective potential, §7.1; lensing needs the null geodesics of §7.2); the arena for the singularity theorems (which are statements *about* broad classes of solutions, not about one metric); and the boundary conditions for numerical relativity (exact solutions are the code-validation targets, → D42). What it does not provide is a generic solution for a generic matter distribution — realistic stars, galaxies, and merger remnants require either symmetry approximations or numerical evolution. The framework is therefore a *library*, not a machine: it tells us what GR can do exactly, and by its gaps it tells us where approximation and computation must take over (Level A; [D17-B29]).

**Worked example 6.6 — Killing vectors and conserved quantities.** For the Schwarzschild metric in standard coordinates, the Killing vectors are $\partial_t$ (stationarity → conserved energy-at-infinity $E$) and the three generators of spherical symmetry ($\partial_\phi$ plus two more in non-coordinate form → conserved angular momentum $L$). A test particle therefore has exactly two conserved quantities along its geodesic — $E$ and $L$ — which reduce the radial equation to quadrature (§4.7.2). By contrast, a generic stationary axisymmetric metric (Kerr-like) has only two Killing vectors but a third conserved quantity (Carter's constant), which is why Kerr orbits are integrable while generic axisymmetric orbits can be chaotic — a qualitative difference invisible in the Newtonian two-body problem (Level A; [D17-B13, D17-B23]).

## 6.7 Post-Newtonian framework (survey only)

The post-Newtonian (PN) framework expands the field equations and equations of motion in powers of the small parameter $\epsilon \sim v/c \sim \sqrt{\Phi/c^2}$ — formally justified where gravity is weak and motions slow. Order-$n$PN retains terms through $O(\epsilon^{2n})$ beyond the Newtonian limit. The framework is the workhorse connecting GR to the precision astronomy of binary pulsars, planetary ephemerides, and eventually gravitational-wave templates; its full development is owned by D35, and only the GR-side structure is surveyed here (Level A; [D17-B36, D17-B43]).

Three structural features matter for this treatise. First, the expansion is *singular* at the radiation-reaction order: dissipative effects first appear at order $(v/c)^5$ beyond Newtonian dynamics (the 2.5PN radiation-reaction term, consistent with the $G/c^5$ suppression of the quadrupole formula §6.5.3), so the conservative and dissipative sectors must be treated separately. Second, the **parameterized post-Newtonian (PPN) formalism** [D17-B36] encodes possible deviations from GR as a small set of dimensionless parameters ($\gamma$, $\beta$, $\xi$, $\alpha_i$, $\zeta_i$); GR corresponds to $\gamma = \beta = 1$ and all others zero, and Solar-System measurements bound the alternatives to the $10^{-4}$–$10^{-5}$ level (Level A; [D17-B43]). Third, the framework is *not* an approximation to be trusted blindly: its convergence requires $v/c \ll 1$ everywhere, which fails for neutron-star and black-hole binaries — precisely the regime where numerical relativity and effective-one-body resummation take over (→ D35, D42) (Level C; [D17-B36]).

The historical development of the PN framework is itself instructive. The first systematic post-Newtonian equations of motion were derived by Einstein, Infeld, and Hoffmann in 1938–1949 [D17-B24] — the EIH Lagrangian — and the modern formulation matured through the 1980s–2000s into a precision machinery: the two-body conservative dynamics is now known through 4PN order (with partial 5PN results), and the gravitational-wave phasing of inspiraling binaries — the template that LIGO/Virgo match against data — requires terms through 3.5PN for the dominant harmonic and higher-order corrections for accuracy (Level A; [D17-B36]). The standing boundary flag applies: PPN parameter estimation, periastron-advance formulas, and binary-pulsar timing analyses belong to D35; this treatise uses the PN hierarchy only as a conceptual bridge between the exact-solution framework (§6.6) and the weak-field observables of Part 7.

## 6.8 Cosmological framework

The cosmological framework restricts GR by a **symmetry ansatz**: spacetime is spatially homogeneous and isotropic, so the metric must be the FLRW line element

$$ds^2 = -c^2dt^2 + a(t)^2\left[\frac{dr^2}{1-kr^2} + r^2d\Omega^2\right],$$

with scale factor $a(t)$ and spatial curvature $k \in \{-1, 0, +1\}$ (§3.7, §4.7.4). Inserting this ansatz plus a perfect-fluid $T_{\mu\nu}$ (§5.4.1) into the field equations reduces Einstein's ten PDEs to two ordinary differential equations — the Friedmann equations — governing $a(t)$, with the matter content entering through $\rho(t)$ and $p(t)$ (Level A; [D17-B15, D17-B27, D17-B23]).

The framework's historical arc is instructive: Einstein introduced $\Lambda$ in 1917 [D17-B07] precisely to make a *static* FLRW-like solution possible — the Einstein static universe, which is unstable (§5.3.4). Friedmann's 1922/1924 papers [D17-B15] showed the same equations admit expanding solutions, a possibility Einstein initially resisted; Lemaître connected the mathematics to the observed redshift-distance relation; and by the 1930s the expanding-universe framework was established (Level A; [D17-B15, D17-B27]).

For completeness, the reduced equations are worth displaying once. For a perfect fluid with $T^{\mu}{}_{\nu} = \mathrm{diag}(-\rho c^2, p, p, p)$ in the comoving frame, the $00$ and $ii$ components of the field equations give

$$H^2 \equiv \left(\frac{\dot a}{a}\right)^2 = \frac{8\pi G}{3}\rho - \frac{kc^2}{a^2} + \frac{\Lambda c^2}{3}, \qquad \frac{\ddot a}{a} = -\frac{4\pi G}{3}\left(\rho + \frac{3p}{c^2}\right) + \frac{\Lambda c^2}{3},$$

with overdot $= d/dt$ and $H$ the Hubble parameter. These are two ODEs for $a(t)$ once an equation of state $p = p(\rho)$ is specified; the conservation equation $\dot\rho + 3H(\rho + p/c^2) = 0$ follows from $\nabla_\mu T^{\mu\nu} = 0$ (§5.5) and closes the system (Level A; [D17-B23, D17-B27]). The geometric content of the framework — horizons as boundaries of causal contact, the meaning of $k$ as the sign of spatial curvature, the deceleration parameter $q = -\ddot a a/\dot a^2$ — is developed in §7.7 at the level needed for Part 7's phenomena; the dynamical content (which $\rho(t)$, $p(t)$, $\Lambda$ describe our universe) is D33's business.

What this treatise owns is the *reduction itself* — the demonstration that GR + symmetry + matter content uniquely determines the dynamics of the whole universe — and the geometric meaning of the resulting quantities: particle and event horizons, the deceleration parameter, the meaning of $k$ as the spatial curvature of homogeneous slices. Everything else — nucleosynthesis, CMB physics, inflation, the dark-sector interpretation of $\Lambda$, the current Hubble tension — belongs to D33, with observational constraints owned jointly with D48. The standing $\Lambda$ flag applies in full: in the cosmological framework $\Lambda$ appears as a term in the Friedmann equations indistinguishable from a vacuum-energy density $\rho_\Lambda = \Lambda c^2/(8\pi G)$; whether that identification is physical or merely formal is exactly the **Level A-math / Level D-physics** question carried since §5.7.5 (Level A-math; Level D-physics; [D17-B07, D17-B27]).

## 6.9 Alternative/modified gravity survey (intro level)

"Modified gravity" is the umbrella for theories that reproduce GR's weak-field successes but depart from it in some regime — strong fields, cosmological scales, or the dark-sector sector. The survey below is deliberately intro-level; the authoritative treatment of constraints, PPN parameters, and cosmological tests lives in D35 and D48, and this treatise's boundary rule (§5.7.6) applies throughout (Level C–D; [D17-B36, D17-B43]).

**Scalar-tensor theories** (§5.7.3) replace $G$ by a field $\phi$; Brans–Dicke is the one-parameter prototype, and its modern descendants (general scalar-tensor, $f(\phi)R$, chameleon and symmetron screening mechanisms) are designed to hide the scalar in the Solar System while letting it act on cosmological scales. The conformal-equivalence machinery of §5.7.3 means every such theory is secretly GR plus a scalar — the question is always which frame is physical and whether the scalar's dynamics are observable (Level C; [D17-B24]).

**$f(R)$ gravity** (§5.7.4) generalizes the Lagrangian; viable models must evade both Solar-System constraints (via the scalaron's mass or a chameleon mechanism) and the Ostrogradsky ghost problem, which restricts the allowed function space severely (Level C; [D17-B24, D17-B36]).

**Massive gravity** gives the graviton a mass $m_g$. The original Fierz–Pauli theory suffered from the van Dam–Veltman–Zakharov discontinuity — its weak-field predictions did not reduce to GR as $m_g \to 0$ — and from a Boulware–Deser ghost; the modern dRGT construction removes the ghost by a specific potential structure, and Vainshtein screening restores GR inside a radius set by $m_g$. Current observational bounds constrain the graviton mass to $m_g \lesssim 10^{-23}$ eV/$c^2$ from binary-pulsar orbital decay (Level C; [D17-B36, D17-B43]).

**MOND** (Modified Newtonian Dynamics) is conceptually different: it modifies the *dynamics* — positing a critical acceleration $a_0 \approx 1.2\times10^{-10}$ m s⁻² below which the effective force law changes — rather than adding a field. It was invented to explain flat galactic rotation curves without dark matter. MOND is highly successful at galaxy scales (Level C empirically) but is not a relativistic field theory in its original form; relativistic completions (TeVeS and successors) face stringent cluster and lensing constraints (Level D; [D17-B43]). Its inclusion here is mandated by completeness, not endorsement: the dark-matter question itself belongs to D48, and MOND-versus-dark-matter is an open empirical dispute, not a settled theoretical preference.

A unifying technical point deserves emphasis: most scalar-tensor and $f(R)$ proposals hide their extra degree of freedom through **screening mechanisms** — the chameleon mechanism (the scalar's effective mass grows in dense environments, suppressing its range), the symmetron mechanism (a symmetry-restoring phase transition in low-density regions), or the Vainshtein mechanism (nonlinear derivative self-couplings restore GR inside a screening radius). These mechanisms are what allow a theory to pass Solar-System tests while differing from GR on galactic or cosmological scales — but each adds parameters and fine-tuning, and each is itself constrained by the same laboratory, astrophysical, and cosmological data it was designed to evade (Level C–D; [D17-B36, D17-B43]).

The framework-level lesson is uniform: every modification must pass three gates — recover GR in the Solar System (PPN parameters), recover GR in binary pulsars and gravitational-wave propagation (speed $= c$, dispersion constraints), and explain the cosmological data without reintroducing the fine-tuning it was meant to avoid. No current proposal passes all three cleanly, which is why GR remains the unique fully consistent classical theory of gravity at present (Level A for GR's consistency; Level C–D for the challengers; [D17-B36, D17-B43]).

Two structural caveats apply to the entire survey. First, "modified gravity" is not a single framework but a *space* of frameworks: scalar-tensor, $f(R)$, massive gravity, and MOND differ not merely in parameters but in the field content and symmetry structure of the theory. The comparison table of §6.10 therefore cannot include them as one row; each is its own row in D35's detailed survey. Second, the boundary between "modification" and "extension" is porous: adding a scalar field to GR (as inflation does, → D33) is technically a modified-gravity theory that passes all current tests because the scalar is either heavy, screened, or only relevant in the early universe. The classification question — is a theory "GR plus a field" or "not GR" — is partly conventional; what matters operationally is the PPN/GW/cosmology constraint set, which is why D35 and D48 own the phenomenology (Level C; [D17-B36, D17-B43]).

## 6.10 Frameworks comparison table

| Framework | Gravitational field | Spacetime | Small parameter | Key observable | Boundary |
|---|---|---|---|---|---|
| Newtonian (§6.1) | Instantaneous potential $\Phi$ | Absolute $\mathbb{E}^3\times\mathbb{R}$ | none (exact within domain) | Orbits, tides, $\nabla^2\Phi=4\pi G\rho$ | $v/c$, $\Phi/c^2 \ll 1$ |
| Special-relativistic (§6.2) | None | Flat $\mathbb{R}^{1,3}$ | exact within domain | Kinematics, $E=mc^2$ | Exactly flat spacetime |
| Linearized GR (§6.5) | Spin-2 field $h_{\mu\nu}$ on Minkowski | Flat background + perturbation | $h \ll 1$ | GW quadrupole formula, 1PN corrections | Weak fields only |
| Post-Newtonian (§6.7) | Metric expanded in $v/c$ | Curved, slowly varying | $v/c$, $\Phi/c^2$ | Periastron advance, timing, GW phasing | $v/c \ll 1$; fails near compact objects |
| Exact solutions (§6.6) | Full $g_{\mu\nu}$, symmetric | Curved, symmetry-restricted | none (exact) | Horizons, ISCO, lensing, precession | Requires isometry group; generic systems need numerics |
| Cosmological (§6.8) | FLRW $a(t)$ + matter | Homogeneous, isotropic | none (exact within ansatz) | Expansion, horizons, nucleosynthesis | Homogeneity/isotropy ansatz |
| Modified gravity (§6.9) | Scalar/massive/modified field | Various | model-dependent | Deviations in PPN, GW speed, cosmology | Must pass Solar-System + pulsar gates |
| Full GR (§6.3) | $g_{\mu\nu}$ dynamical | General Lorentzian | none | All classical gravity | Classical only; singularities need quantum completion |

(Level A for the framework properties; [D17-B22, D17-B23, D17-B24, D17-B36].)

The table makes the treatise's architecture explicit: no single framework is "the" theory of gravity — they are nested or complementary descriptions, each exact within its domain, each connected to its neighbors by controlled expansions. Part 7 will now move from frameworks to phenomena, beginning with the perihelion precession that made GR famous.

## 6.11 Quantum-gravity context

Classical GR is internally consistent but structurally incomplete in three ways that force the question of quantization (Level A for the classical statements; Level D for the quantum programs):

1. **Singularities.** The singularity theorems (§4.7.5, [D17-B16]) prove geodesic incompleteness under broad energy conditions — matter reaches regions where the classical description itself breaks down. The theorems say nothing about what replaces the singularity; that is a quantum-gravity question by definition.
2. **Black-hole thermodynamics.** The Bekenstein–Hawking entropy $S = k_B c^3 A/(4G\hbar)$ and temperature $T = \hbar c^3/(8\pi G M k_B)$ [D17-B17] combine $G$, $\hbar$, $c$, and $k_B$ — a formula with no classical interpretation, strongly suggesting that horizons are quantum-statistical objects. The information paradox (what happens to the quantum state of infalling matter) is the sharpest formulation of the problem (Level B for the thermodynamic relations as semiclassical results; Level D for the resolution; → D34).
3. **Non-renormalizability.** Perturbative quantization of GR about flat space yields a non-renormalizable theory — loop divergences proliferate — which means GR cannot be the complete quantum theory of gravity, though it may be its low-energy effective description (Level A; [D17-B23]).

The candidate frameworks — each a research program rather than a finished theory — are all required to satisfy **correspondence demands**: reproduce GR in the classical limit, reproduce Newtonian gravity in the weak limit, and make contact with black-hole thermodynamics and cosmology. None yet satisfies all demands simultaneously; the problem is genuinely open (Level D; → D46, D47). What this treatise fixes is the *classical target*: whatever the quantum theory is, it must reduce to the field equations of §5.3 in the macroscopic limit — which is why the exact solutions of §6.6 serve as the classical benchmark for every quantum-gravity calculation, and why the framework hierarchy of §§6.1–6.9 is the classical skeleton inside which quantization must live.

For orientation, the main programs differ in *what they quantize*. **Canonical quantum gravity** attempts to quantize the metric itself, yielding the Wheeler–DeWitt equation — conceptually clean but technically intractable beyond symmetry-reduced models. **Loop quantum gravity** reformulates gravity in terms of Ashtekar-type variables and quantizes holonomies of the connection, predicting a discrete area and volume spectrum at the Planck scale — concrete but lacking a derivation of the classical limit and low-energy matter couplings. **Asymptotic safety** treats GR as a non-perturbatively renormalizable theory with a non-Gaussian ultraviolet fixed point — conservative but unproven. **String theory** quantizes not the metric but extended objects whose low-energy limit contains GR plus additional fields — the most developed but least unique (the landscape problem). **Causal dynamical triangulation** and other lattice approaches discretize spacetime itself. All share the same classical benchmark (§6.6 exact solutions, §5.3 field equations) and the same three correspondence demands; their differences are in which classical structure they deform first (Level D; [D17-B23]; full treatment → D46, D47).

---

## FIGURE DESCRIPTION 6 — The framework map of gravitational physics

**Figure 6.2 (framework map).** A two-dimensional diagram: horizontal axis = "field strength / compactness" ($\Phi/c^2$ from $10^{-8}$ at Earth's surface to $\sim 1$ at horizons); vertical axis = "velocity / dynamical regime" ($v/c$ from $10^{-4}$ to relativistic). Overlaid regions: Newtonian gravity occupies the lower-left corner; post-Newtonian corrections form a thin band just above it; linearized gravity occupies the upper-left (weak field, relativistic); exact solutions (Schwarzschild, Kerr, FLRW) occupy the strong-field region; full numerical relativity occupies the top-right corner (compact-object mergers). Boundary lines labeled with the controlling small parameter ($v/c$, $\Phi/c^2$, $h_{\mu\nu}$). A vertical arrow on the right labeled "quantum-gravity frontier" points beyond the classical diagram toward singularities and the Planck regime. Caption: "Every gravitational calculation begins by locating the system in this map; the frameworks of §6.1–6.11 are the regions, and Part 7's phenomena are the landmark points where the boundaries have been tested." Evidence level: schematic; region boundaries approximate.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (opened)

Part 7 asks the empirical question: what does GR *do* that Newtonian gravity does not? Each phenomenon is a specific, measurable deviation — a precession, a delay, a redshift, a decay — traceable in the mathematics to a specific geometric feature (nonlinearity of the field equations, spatial curvature, gravitomagnetism, radiation reaction). We begin with the phenomenon that made GR famous and continue into the second classical test: the bending of light.

## 7.1 Mercury's perihelion precession

### 7.1.1 The observation and its decomposition

Mercury's orbit is an ellipse whose perihelion — the point of closest approach to the Sun — slowly rotates in space. The observed secular rate of advance of the longitude of perihelion is approximately **5,600 arcseconds per century** ($\approx 1.56°$/century), one of the largest orbital anomalies in the Solar System and known since the nineteenth century (Level A; [D17-B03, D17-B22]). This total is a sum of physically distinct contributions that must be separated before any "anomaly" remains:

1. **Precession of the equinoxes** (a coordinate effect of Earth's axial precession on the reference frame): $oxed{5,029''}$/century — not a dynamical effect at all, but the rotation of the celestial coordinate system against which perihelion longitude is measured (Level A; [D17-B22]).
2. **Newtonian planetary perturbations** — the gravitational tugs of Venus, Earth, Jupiter, and the other planets on Mercury's orbit: $oxed{532''}$/century (modern value; historically estimated at $\sim 555''$ by Le Verrier) (Level A; [D17-B22]).
3. **GR contribution**: $oxed{43''}$/century — the residual that Newtonian mechanics cannot explain.

The historical anomaly was therefore $oxed{\sim 43''}$/century (Le Verrier's 1859 value was $38''$–$43''$ depending on planetary mass assumptions). Einstein's November 1915 calculation [D17-B03] reproduced it, and it remains today one of the classical tests of GR — now confirmed by radar ranging to a precision of roughly one part in a thousand or better on the coefficient (Level A; [D17-B03, D17-B43]).

### 7.1.2 The mechanism: a non-Newtonian effective potential

In Newtonian gravity the orbit of a planet is a closed ellipse: the effective potential

$$V_{\text{eff}}^{(N)}(r) = -\frac{GMm}{r} + \frac{L^2}{2mr^2}$$

produces exactly periodic motion — the orbit closes because the radial period equals the azimuthal period. In GR, the radial equation for a timelike geodesic in Schwarzschild geometry (§4.7.2) acquires an additional term. Writing the conserved quantities $E$ (energy at infinity) and $L$ (angular momentum per unit mass), the radial motion is governed by

$$\left(\frac{dr}{d\lambda}\right)^2 = E^2 - V_{\text{eff}}^{(GR)}(r), \qquad V_{\text{eff}}^{(GR)}(r) = \left(1 - \frac{2GM}{c^2 r}\right)\left(c^2 + \frac{L^2}{r^2}\right),$$

where $\lambda$ is an affine parameter (for massive particles proportional to proper time). Expanding for $GM/(c^2 r) \ll 1$:

$$V_{\text{eff}}^{(GR)}(r) \approx c^2 + \frac{L^2}{r^2} - \frac{2GML^2}{c^2 r^3} - \frac{2GMc^2}{r} + \frac{2GML^2}{c^2 r^3}\cdot\frac{GM}{c^2 r} + \cdots$$

The key term is the **$-2GML^2/(c^2 r^3)$ relativistic correction** — an inverse-cube term absent from Newtonian mechanics. It arises physically from two effects combined: the spatial curvature of the Schwarzschild geometry ($g_{rr}$ stretching radial distances) and the time-dilation/gravitational-redshift contribution encoded in $g_{00}$ (§6.4, worked example 6.1 showed these each contribute half of light deflection; for bound orbits they combine into this potential term) (Level A; [D17-B23, D17-B24]).

An inverse-cube perturbation to an inverse-square central force is the classic cause of perihelion precession: it makes the radial oscillation period slightly different from the azimuthal period, so successive periapses do not coincide. The orbit is no longer a closed ellipse but a precessing rosette — the perihelion advances by a fixed angle per revolution (Level A; [D17-B22, D17-B23]).

For completeness, the perturbative derivation is worth sketching because it is the template for every weak-field orbital calculation in GR. Write the orbit as $u = 1/r$ and expand the geodesic equation in powers of $GM/(c^2 p)$ where $p = a(1-e^2)$ is the semi-latus rectum. At zeroth order the Newtonian orbit is $u_0 = (1/p)[1 + e\cos\phi]$ — a closed ellipse. The $1/r^3$ term in the potential translates into a correction to the $u$-equation proportional to $GMu^3/(c^2 L^2)$; solving perturbatively, the correction contains a term linear in $\phi$ — $\delta u \propto \phi\sin\phi$ — which shifts each successive periapsis by a constant angle. Integrating the angular deficit over one orbit and restoring units gives exactly $\Delta\omega = 6\pi GM/[c^2 a(1-e^2)]$ per revolution (Level A; [D17-B23, D17-B24]; MTW §40.5 gives the full derivation).

### 7.1.3 The formula and the numbers

Solving the perturbed radial equation (standard technique, see MTW or Carroll) yields the advance per orbit:

$$\Delta\omega = \frac{6\pi GM}{c^2 a(1-e^2)} \quad \text{radians per orbit},$$

where $a$ is the semi-major axis and $e$ the eccentricity. For Mercury:

- $a = 5.7909\times10^{10}$ m (0.3871 AU)
- $e = 0.2056$
- Orbital period $T = 87.969$ days → orbits per century $= 36525/87.969 \approx 415.2$
- $GM_\odot = 1.3271244\times10^{20}$ m³ s⁻² (IAU 2015 nominal value [D17-B46])
- $c = 2.99792458\times10^8$ m s⁻¹ (exact, SI definition)

**Worked example 7.1 — Mercury's GR perihelion advance, with unit check.**

**Given:** the quantities above.

**Required:** the secular advance in arcseconds per century.

**Calculation:**

$$1 - e^2 = 1 - 0.2056^2 = 0.95772.$$

$$\Delta\omega_{\text{orbit}} = \frac{6\pi (1.3271244\times10^{20})}{(2.99792458\times10^8)^2 \times (5.7909\times10^{10}) \times 0.95772}.$$

Denominator: $c^2 = 8.98755\times10^{16}$ m² s⁻²; $c^2 a (1-e^2) = 8.98755\times10^{16} \times 5.7909\times10^{10} \times 0.95772 = 4.9857\times10^{27}$ m³ s⁻².

Numerator: $6\pi GM_\odot = 18.8496 \times 1.3271244\times10^{20} = 2.5012\times10^{21}$ m³ s⁻².

$$\Delta\omega_{\text{orbit}} = \frac{2.5012\times10^{21}}{4.9857\times10^{27}} = 5.016\times10^{-7}\ \text{rad/orbit}.$$

Per century: $\Delta\omega_{\text{cent}} = 5.016\times10^{-7} \times 415.2 = 2.0827\times10^{-4}$ rad/century.

Convert to arcseconds ($1\ \text{rad} = 206265''$):

$$\Delta\omega_{\text{cent}} = 2.0827\times10^{-4} \times 206265 = 42.97''\ \text{per century}.$$

**Unit check:** $GM/(c^2 a)$ is dimensionless ($\text{m}^3\text{s}^{-2} / [\text{m}^2\text{s}^{-2}\cdot\text{m}] = 1$); multiplied by $6\pi/(1-e^2)$ (dimensionless) gives radians per orbit — correct. The result $42.97''$/century matches the canonical GR prediction $43''$/century and the post-equinox/post-planetary residual $45''\pm1''$ historically; modern planetary ephemerides (DE440/INPOP) incorporate the GR term exactly and radar-ranging residuals constrain any deviation at the sub-percent level (Level A; [D17-B03, D17-B43, D17-B46]).

### 7.1.4 Why this phenomenon is foundational

Three features make the perihelion advance the archetypal GR phenomenon. First, it is a **purely geometric effect**: no new force, no new particle — just the fact that spacetime around the Sun is curved, and that the curvature correction to the orbital dynamics is precisely computable. Second, it demonstrates the **nonlinearity** of GR: the effect is second-order in $GM/(c^2 r)$ (it vanishes if you linearize naively without retaining the consistent second-order terms), making it a genuinely nonlinear phenomenon — not a small correction to Newton but a distinct prediction of the full theory (Level A; [D17-B22]). Third, it is the cleanest demonstration that **Mercury is a precision laboratory**: an effect of $43''$/century — about $10^{-7}$ radians per orbit — was measured with nineteenth-century meridian transits and is now confirmed with radar ranging to meters-level ranging precision; the same planet that tested Newton's theory now tests Einstein's at the $10^{-3}$ fractional level (Level A; [D17-B22, D17-B43]).

### 7.1.5 Confirmation history and modern status

The confirmation history is a model of how a theoretical prediction becomes an experimental fact. Le Verrier's 1859 analysis of Mercury's orbit — using the best planetary masses and Newtonian perturbation theory available — left a residual of $38''$–$43''$/century that no Newtonian mechanism (a new planet "Vulcan," a modified inverse-square law, solar oblateness) could explain; the Vulcan hypothesis survived until the early twentieth century and was eventually excluded by both non-detection and by Eddington's demonstration that the required mass was implausible (Level A; [D17-B22, D17-B44]). Einstein's November 18, 1915 calculation [D17-B03] produced $43''$/century from the field equations alone — the first successful quantitative prediction of GR — and the November 25 field-equations paper [D17-B02] presented it alongside the completed theory. Modern confirmation is far sharper than the nineteenth-century residual: radar ranging to Mercury (and to spacecraft in Mercury orbit, notably MESSENGER) measures the orbit to meter-level precision, and modern planetary ephemerides (DE440, INPOP) incorporate the full GR correction; the fitted coefficient of the $6\pi GM/c^2$ term agrees with GR at the sub-percent level, and any anomalous precession is bounded below roughly $10^{-3}$ of the GR value (Level A; [D17-B43]).

The phenomenon's status is therefore **Level A — established**: the mechanism (nonlinear orbit dynamics in Schwarzschild geometry), the magnitude ($42.98''$/century), and the observational confirmation (ephemeris residuals + radar ranging) are all settled. What remains open is not whether GR predicts it — it does, exactly — but whether *deviations* exist: any additional precession would signal new physics (a fifth force, modified gravity, solar-system-scale dark matter), and current bounds constrain such deviations to be smaller than the GR term by a factor of order $10^{-3}$–$10^{-4}$ (Level A for the bounds; Level D for any claimed deviation; [D17-B43]).

The remaining classical phenomena — gravitational redshift (§7.3), frame dragging (§7.4) — share this structure: each is a specific, computable deviation from the Newtonian/flat-spacetime expectation, each traces to a distinct geometric feature ($g_{00}$ gradients, gravitomagnetic sector), and each has been measured to precisions ranging from $10^{-3}$ to $10^{-5}$ fractional accuracy (Level A; [D17-B43]).

## 7.2 Light deflection and gravitational lensing

### 7.2.1 The mechanism: null geodesics in curved spacetime

Light follows **null geodesics** — the $ds^2 = 0$ curves of the spacetime metric (§4.1). In flat Minkowski space these are straight lines; in Schwarzschild geometry they bend. The deflection is computed by solving the null geodesic equation for a photon with impact parameter $b$ — the closest-approach distance in the absence of gravity — and comparing incoming and outgoing asymptotic directions (Level A; [D17-B23, D17-B24]).

The result, first computed correctly by Einstein in 1915 and confirmed by the 1919 eclipse [D17-B01, D17-B11], is

$$\Delta\theta = \frac{4GM}{c^2 b},$$

for a photon grazing a mass $M$ at impact parameter $b$. The derivation proceeds by writing the null geodesic equation in Schwarzschild geometry, using the conserved energy $E$ and angular momentum $L$ of the photon (§4.7), changing variables to $u = 1/r$, and solving perturbatively in $GM/(c^2 b) \ll 1$ — the same technique as the perihelion calculation of §7.1.3 but with the null constraint $ds^2 = 0$ replacing the timelike constraint; the factor of two relative to the Newtonian particle result emerges because the null condition makes the $g_{00}$ and $g_{rr}$ contributions *add* rather than partially cancel (Level A; [D17-B23, D17-B24]). Two features of this formula carry the physics. First, it is **exactly twice** the value obtained by treating light as a Newtonian particle with speed $c$ and applying the inverse-square law ($\Delta\theta_N = 2GM/c^2b$): GR contributes half the deflection through time curvature ($g_{00}$ slowing coordinate time, equivalent to an effective index of refraction) and half through space curvature ($g_{rr}$ stretching radial distances) — the cleanest demonstration that gravity curves *both* space and time (Level A; [D17-B22, D17-B23]). Second, the formula contains no adjustable parameter: given $M$ and $b$, the deflection is fixed — it is a parameter-free prediction, which is why it became the second classical test.

**Worked example 7.2 — Solar-limb deflection, computed from scratch.**

**Given:** photon grazing the Sun's limb, $b = R_\odot = 6.96\times10^8$ m, $M_\odot = 1.989\times10^{30}$ kg (GM☉ = 1.3271244×10²⁰ m³ s⁻² [D17-B46]), $c = 2.99792458\times10^8$ m s⁻¹.

**Required:** deflection angle in radians and arcseconds.

**Calculation:**

$$\Delta\theta = \frac{4GM_\odot}{c^2 R_\odot} = \frac{4 \times 1.3271244\times10^{20}}{(2.99792458\times10^8)^2 \times 6.96\times10^8}.$$

$c^2 R_\odot = 8.98755\times10^{16} \times 6.96\times10^8 = 6.2553\times10^{25}$ m³ s⁻².

$$\Delta\theta = \frac{5.3085\times10^{20}}{6.2553\times10^{25}} = 8.486\times10^{-6}\ \text{rad}.$$

Convert: $8.486\times10^{-6} \times 206265 = 1.750''$.

**Unit check:** $GM/(c^2 b)$ is dimensionless ($\text{m}^3\text{s}^{-2} / (\text{m}^2\text{s}^{-2}\cdot\text{m}) = 1$) — result is an angle in radians. ✓

**Interpretation:** $1.75''$ is tiny — about $8.5\times10^{-6}$ radians, or roughly the angular size of a coin seen from 4 km away — yet it was measurable in 1919 because stellar positions could be compared to arcsecond precision during totality. Modern very-long-baseline interferometry (VLBI) measures the solar deflection to parts in $10^5$ of the GR value, and the deflection's dependence on impact parameter $\propto 1/b$ has been verified from the solar limb outward (Level A; [D17-B11, D17-B43, D17-B50]).

### 7.2.2 Gravitational lensing: from deflection to astronomy

The same physics, applied to cosmological distances rather than the Solar System, produces **gravitational lensing**: a foreground mass bends the light from a background source, producing multiple images, arcs, or Einstein rings. The lens equation follows directly from the deflection geometry — the bending angle $\hat\alpha = 4GM/(c^2\xi)$ for a point mass, where $\xi$ is the impact parameter, maps source position to image position through a lensing potential (Level A; [D17-B23]; the full lensing formalism and its cosmological applications belong to D31/D34).

The observational phenomenology divides into regimes by the lens strength. **Weak lensing** produces small, coherent shears in background-galaxy shapes — now a primary probe of dark matter and dark energy (→ D48). **Strong lensing** produces multiple images and arcs when the source lies near the lens's Einstein radius $\theta_E = \sqrt{4GM/(c^2 D_{\rm eff})}$ — observed around galaxies, clusters, and (at the extreme) the black-hole shadows imaged by the Event Horizon Telescope (→ D34; [D17-B47]). **Microlensing** produces transient brightening when a compact object crosses the line of sight — the technique behind exoplanet detection by transit surveys and by dedicated microlensing campaigns (→ D31). Each regime is the same $4GM/c^2b$ physics at different mass and distance scales; the framework-level point is that lensing is *geometry made visible*: it is the most direct astronomical image of spacetime curvature (Level A; [D17-B23, D17-B47]).

### 7.2.3 Shapiro delay: the time-domain counterpart

Light deflection has a temporal sibling. A radar signal passing near a massive body is delayed relative to a signal traveling the same path in flat spacetime — the **Shapiro time delay**. The mechanism is the same $g_{00}$ time-dilation that contributes half the deflection: near the mass, coordinate time runs slower, so the photon takes longer to traverse the curved region. For a signal passing a mass $M$ at impact parameter $b$, the excess delay is approximately

$$\Delta t \approx \frac{2GM}{c^3}\ln\left(\frac{4r_1 r_2}{b^2}\right),$$

where $r_1, r_2$ are the distances from the mass to the transmitter and receiver (Level A; [D17-B23, D17-B43]). For a radar echo grazing the Sun ($b \approx R_\odot$, $r_1 \approx r_2 \approx 1$ AU $= 1.496\times10^{11}$ m):

$$\Delta t \approx \frac{2(1.3271244\times10^{20})}{(3\times10^8)^3}\ln\left(\frac{4(1.496\times10^{11})^2}{(6.96\times10^8)^2}\right) \approx 9.85\times10^{-6}\ \text{s} \times \ln(1.84\times10^8) \approx 9.85\times10^{-6} \times 19.03 \approx 1.87\times10^{-4}\ \text{s}.$$

So the round-trip excess is of order **$\sim 200$ microseconds** — a delay of two ten-thousandths of a second that was measured by Irwin Shapiro's radar ranging in the 1960s–70s to the Cassini spacecraft with precision of order $10^{-5}$ fractional, confirming GR to the $10^{-5}$ level (Level A; [D17-B43, D17-B50]).

**Unit check:** $GM/c^3$ has units of seconds ($\text{m}^3\text{s}^{-2} / (\text{m}^3\text{s}^{-3}) = \text{s}$); the logarithm is dimensionless; result is a time. ✓ (Note the $\sim 10^{-6}$ s coefficient times a logarithm $\sim 19$ gives the $\sim 10^{-4}$ s delay — the large logarithm reflects that the delay accumulates over the entire path, not just near the mass.)

### 7.2.4 Status and boundary flags

Light deflection, lensing, and Shapiro delay are **Level A — established**: the mechanism (null geodesics + $g_{00}$ time dilation in Schwarzschild geometry), the formulas (parameter-free), and the observations (eclipse, VLBI, lensing surveys, radar ranging) are all settled. The lensing *phenomenology* — using lensing to map dark matter, measure $H_0$, image black holes — is owned by D31/D34/D48; this treatise owns the geometric mechanism and the classical-test status only. Gravitational-wave lensing (wave-optics diffraction, wavefront distortion) is a distinct phenomenon belonging to D35.

---

## Boundary note and hand-off

Part 6 is now complete: §6.6 exact-solution framework (isometry groups, Petrov classification, symmetry-organized solution catalog), §6.7 post-Newtonian survey (→ D35), §6.8 cosmological framework (→ D33), §6.9 modified-gravity survey (→ D35/D48), §6.10 consolidated framework comparison, and §6.11 quantum-gravity context (→ D46/D47). Part 7 opens with §7.1: Mercury's perihelion precession — the observation decomposed into equinox precession, Newtonian perturbations, and the $43''$/century GR residual; the $-2GML^2/(c^2r^3)$ effective-potential mechanism; the per-orbit formula and full SI worked example yielding $42.97''$/century; confirmation history through radar ranging and modern ephemerides. §7.2 continues with light deflection ($\Delta\theta = 4GM/c^2b$, worked solar-limb example yielding $1.75''$), gravitational lensing as the cosmological-scale application (weak/strong/microlensing regimes → D31/D34/D48), and the Shapiro time delay (worked estimate $\sim 200\,\mu$s, Cassini confirmation at $10^{-5}$ level).

The carried flags remain: unimodular-gravity Λ interpretation **Level A-math / Level D-physics**; boundary ownership for cosmology (D33), black-hole phenomenology (D34), GW/PPN/modified gravity (D35), numerical relativity (D42), quantum gravity (D46), strings (D47), and dark sector (D48) — all honored in §§6.6–6.11.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        17 — General Relativity
CURRENT DOCUMENT ID:   PHYS-D17
CURRENT PART:          Part 6 COMPLETE; Part 7 open through §7.2
CURRENT CHAPTER:       Parts 6–7
COMPLETED SECTIONS:    Blueprint; D17 reconnaissance; TOC/allocation; bibliography (60 entries);
                       Part 1 (§§1.1–1.7); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.13);
                       Part 4 (§§4.1–4.8); Part 5 COMPLETE (§§5.1–5.8);
                       Part 6 COMPLETE (§§6.1–6.11: three nested frameworks + linearized +
                       exact-solution/Petrov + PN survey + cosmological + modified-gravity +
                       frameworks table + quantum-gravity context);
                       Part 7 opened (§§7.1–7.2: Mercury perihelion mechanism +
                       light deflection/lensing/Shapiro delay)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §7.3–7.10; Parts 8–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,057 this installment; cumulative 36,898 of 80,000 target (~46%)
SOURCES CONSULTED:     Hawking–Ellis 1973; Wald 1984; Carroll 2004; MTW 1973; Weinberg 1972;
                       Landau–Lifshitz 1975; Straumann 2013; Stephani et al. 2003;
                       Chandrasekhar 1983 (Kerr/Petrov); Poisson–Will 2014; Will 2018;
                       Kerr 1963; Newman et al. 1965; Friedmann 1922/1924;
                       Penrose 1965; Hawking 1967; Bekenstein 1973; Hawking 1975
EQUATIONS DOCUMENTED:  Killing equation ∇_μξ_ν+∇_νξ_μ=0; Schwarzschild effective potential
                       V_eff=(1−2GM/c²r)(c²+L²/r²); perihelion advance
                       Δω=6πGM/(c²a(1−e²)) per orbit; FLRW metric and Friedmann equations
                       H²=8πGρ/3−kc²/a²+Λc²/3, ä/a=−4πG(ρ+3p/c²)/3+Λc²/3;
                       light deflection Δθ=4GM/c²b; Shapiro delay
                       Δt≈(2GM/c³)ln(4r₁r₂/b²); PPN parameters (γ=β=1 in GR);
                       Bekenstein–Hawking S=k_Bc³A/(4Gℏ) quoted at semiclassical level
IMPORTANT CONCEPTS ESTABLISHED: isometry groups / maximal symmetry (10 Killing vectors);
                       Petrov types I/II/D/III/N/O; algebraically special = type D;
                       Carter constant as Killing tensor (not vector); PN expansion parameter
                       v/c~√(Φ/c²); 2.5PN radiation reaction; PPN parameterization;
                       cosmological framework = GR + FLRW ansatz + perfect fluid;
                       modified-gravity survey (scalar-tensor/f(R)/massive gravity/MOND)
                       with D35/D48 boundary flags; quantum-gravity correspondence demands
UNRESOLVED RESEARCH QUESTIONS: Λ interpretation (carried flag); quantum completion of
                       singularities; BH information paradox; MOND vs dark matter (D48)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D17-Inst-07.md — continue Part 7 §7.3–7.10
                       (gravitational redshift/time dilation §7.3 incl. GPS +
                       optical clocks; frame dragging/gravitomagnetism §7.4 incl.
                       Lense–Thirring + Gravity Probe B; strong-field orbital
                       dynamics/ISCO §7.5; gravitational radiation emission §7.6 incl.
                       quadrupole derivation at linearized level and Hulse–Taylor decay;
                       cosmological phenomena §7.7; BH geometry §7.8; singularities §7.9;
                       tidal forces/geodesic deviation §7.10), then Part 8 §8.1 onward
                       (experimental foundations: classical tests, EP tests, modern
                       constraints) if scope permits. NOTE: cumulative words tracked in
                       00_metadata.json; pacing remains ahead of nominal ceilings.
```
