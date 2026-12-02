---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "6,835 (this installment, wc -w; cumulative ~11,077)"
completion_status: "IN PROGRESS — Installment 2 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01 (Newtonian mechanics, kinematics, basic variational intuition); PHYS-D03 tools cited as needed (variational calculus, differential geometry, Lie theory)"
primary_subjects: "Lagrangian/Hamiltonian mechanics, variational principles, canonical transformations, Hamilton–Jacobi theory, action–angle variables, integrable and constrained systems"
related_domains: "PHYS-D01 (Classical Mechanics), PHYS-D03 (Mathematical Physics), PHYS-D04, PHYS-D05, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D42, PHYS-D49, PHYS-D31, PHYS-D35"
mathematical_requirements: "Multivariable calculus, ODEs, variational calculus, PDEs (Hamilton–Jacobi), differential geometry at bundle level, symplectic geometry (introductory)"
experimental_requirements: "None assumed; evidence is internal consistency + correspondence with PHYS-D01 and quantum/classical limits (Part 8 of the treatise)"
primary_sources: "Noether \"Invariante Variationsprobleme\" (1918); Dirac \"Generalized Hamiltonian Dynamics\" (1950); Poincaré Les méthodes nouvelles (1892–99); Kolmogorov (1954); Arnold (1963); Moser (1962)"
secondary_sources: "Abraham & Marsden (1978); Marsden & Ratiu (1999); Arnold Mathematical Methods (1989); Cary & Brizard Phys. Rep. (1990); Brizard & Leonard (1990); Cushman & Bates (1997)"
known_limitations: "Installments 3–10 pending; Parts 3–15 incomplete; Part 3 here covers §§3.1–3.5 only (continuation in Installment 3)"
next_installment: "PHYS-D02-Inst-03.md (Part 3 continued — constrained dynamics, geometric concepts, terminology table, misconceptions)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      6,835 (this installment, wc -w; cumulative ~11,077)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01 (Newtonian mechanics, kinematics, basic variational intuition); PHYS-D03 tools cited as needed (variational calculus, differential geometry, Lie theory)
PRIMARY SUBJECTS:       Lagrangian/Hamiltonian mechanics, variational principles, canonical transformations, Hamilton–Jacobi theory, action–angle variables, integrable and constrained systems
RELATED DOMAINS:        PHYS-D01 (Classical Mechanics), PHYS-D03 (Mathematical Physics), PHYS-D04, PHYS-D05, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D42, PHYS-D49, PHYS-D31, PHYS-D35
MATHEMATICAL REQUIREMENTS: Multivariable calculus, ODEs, variational calculus, PDEs (Hamilton–Jacobi), differential geometry at bundle level, symplectic geometry (introductory)
EXPERIMENTAL REQUIREMENTS: None assumed; evidence is internal consistency + correspondence with PHYS-D01 and quantum/classical limits (Part 8 of the treatise)
PRIMARY SOURCES:        Noether "Invariante Variationsprobleme" (1918); Dirac "Generalized Hamiltonian Dynamics" (1950); Poincaré Les méthodes nouvelles (1892–99); Kolmogorov (1954); Arnold (1963); Moser (1962)
SECONDARY SOURCES:      Abraham & Marsden (1978); Marsden & Ratiu (1999); Arnold Mathematical Methods (1989); Cary & Brizard Phys. Rep. (1990); Brizard & Leonard (1990); Cushman & Bates (1997)
KNOWN LIMITATIONS:      Installments 3–10 pending; Parts 3–15 incomplete; Part 3 here covers §§3.1–3.5 only (continuation in Installment 3)
NEXT INSTALLMENT:       PHYS-D02-Inst-03.md (Part 3 continued — constrained dynamics, geometric concepts, terminology table, misconceptions)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.9–2.12 (twentieth-century transformation complete; historical controversies and abandoned approaches) and Part 3 §§3.1–3.5 (Fundamental Concepts: configuration/phase space, Lagrangian, Hamiltonian, canonical transformations, action–angle and perturbation — constraints and geometric concepts deferred to Installment 3) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)


![PHYS-D02 Analytical Mechanics: Pendulum phase portrait (nonlinear)](assets/plots/pendulum_phase.png) <!-- asset:PHYS-D02-pendulum_phase.png -->
## 2.9 The symmetry–conservation correspondence: Noether (1918), Weyl, and Cartan

The nineteenth century ended with conservation laws scattered through the theory: cyclic coordinates gave momenta, time-independence gave energy, but there was no general theorem, no systematic connection between *what a system's Lagrangian is invariant under* and *what is conserved*. Emmy Noether supplied it.

**Emmy Noether** (1882–1935), working under Klein and Hilbert at Göttingen, published "Invariante Variationsprobleme" in the *Nachrichten der Königlichen Gesellschaft der Wissenschaften zu Göttingen* in 1918 [D02-B9]. Two theorems:

1. **Global (finite) symmetries → conserved currents.** For every one-parameter group of transformations leaving the action invariant (up to boundary terms), there exists a conserved quantity — the *Noether charge*. In mechanics: invariance under time translation gives conservation of energy; under spatial translations, momentum; under rotations, angular momentum. The theorem is variational, not dynamical: it applies equally to mechanics, field theory, and general relativity.
2. **Local (gauge) symmetries → differential identities.** Invariance under transformations with *arbitrary* functions as parameters yields identities among the equations of motion rather than new conservation laws — the germ of gauge theory.

Noether's first theorem was not wholly unprecedented: Lagrange had noted cyclic-coordinate conservation (Part 1, §2.4), and earlier results (e.g., for the inverse problem of the calculus of variations) contained fragments. What was new was the *generality* and the *algorithm*: a single prescription converting symmetry into conservation for any Lagrangian system or field theory. The second theorem — local symmetries and identities — remained dormant for two decades and became central to the gauge-theoretic understanding of electromagnetism and Yang–Mills theory (D21 boundary).

The theorem's physics consequences were enormous but partly indirect in the 1920s–40s: quantum mechanics absorbed conservation laws as selection rules and degeneracy explanations before the mathematical statement became standard textbook fare (Goldstein's *Classical Mechanics* did not include a Noether theorem until the 1950 edition; this lag is a documented curiosity of the field's pedagogy).

**Hermann Weyl** (*Raum, Zeit, Materie*, first edition 1918, substantially revised through 1923 editions; *The Theory of Groups and Quantum Mechanics*, 1928/1931) supplied the group-theoretic lens. Weyl understood conservation laws through continuous groups acting on configuration space and phase space; his 1928 monograph framed quantum mechanics in terms of the representation theory of unitary groups — the decisive step connecting classical symmetries to quantum degeneracies. In mechanics proper, Weyl's contribution is the systematic insistence that conserved quantities and canonical coordinates be organized by the symmetry group of the problem: the rigid body is a problem on $SO(3)$, central-force motion on $SO(3)$ symmetry quotiented by radial motion, coupled oscillators on $U(n)$. This group-organized view is now standard (Sudarshan–Mukunda; Marsden–Ratiu).

**Élie Cartan** (1869–1951), in his *Leçons sur les invariants intégraux* (1922) and related work, provided the differential-geometric substrate: invariant integrals, Pfaffian systems, and the theory of exterior differential systems that underlie symplectic and Poisson geometry. Cartan's moving-frame and structure-equation methods (his "method of exterior differential forms") became the working language of geometric mechanics; the exterior derivative and invariant forms he systematized are precisely the objects in which the symplectic form $\omega=dq\wedge dp$ lives. Cartan also clarified the *inverse problem* of the calculus of variations — when a given second-order system of ODEs can be derived from a Lagrangian — a question with modern resonance in discrete mechanics (D42).

## 2.10 Poincaré's rupture: perturbation theory meets chaos

Henri Poincaré (1854–1912) belongs to Part 2's history twice: his *Méthodes nouvelles de la mécanique céleste* (3 vols., 1892–99) [D02-B13] is simultaneously the high point of nineteenth-century canonical perturbation theory and the moment the classical dream of universal integrability died.

The celestial-mechanics problem forced the issue. The two-body problem is integrable (action–angle variables exist; Kepler orbits are tori in phase space). The three-body problem is not. Poincaré's perturbation series — expansions in the mass ratio $\mu$ — contained terms with denominators $\omega_1 k_1+\omega_2 k_2+\cdots\approx0$ (*small divisors*) whose coefficients grew factorially; he proved the series diverge in general and, more devastatingly, discovered **homoclinic tangles**: the stable and unstable manifolds of a periodic orbit intersect transversally, producing an intricate, unpredictable web. Sensitive dependence on initial conditions — chaos in modern language — was born here, though its systematic study waited half a century.

Poincaré's work reframed analytical mechanics' deepest question: not "how do we solve the equations?" but "when are the equations solvable at all?" The answer, sharpened by Kolmogorov–Arnold–Moser theory and KAM breakdown, is that *most* near-integrable systems are neither fully integrable nor fully chaotic: invariant tori survive for most initial conditions while resonance zones dissolve into chaos — a picture now quantified in celestial mechanics, plasma physics, and molecular dynamics (KAM development → D49; foundations here in Part 10).

## 2.11 KAM theory and Smale's structural stability

The rigorous resolution of Poincaré's conjecture took most of the twentieth century.

**Kolmogorov** (1954) announced the surviving-tori theorem for nearly integrable Hamiltonian systems [D02-B14]; **Arnold** gave a detailed proof in 1963 [D02-B15] and **Moser** an independent proof for area-preserving maps in 1962 [D02-B16]; **Benettin–Galgani–Giorgilli** (1985) provided a proof via canonical transformations with computer assistance [D02-B17]. The theorem: for a nondegenerate integrable Hamiltonian $H_0(I)$ perturbed by $\varepsilon H_1$, most invariant tori — those whose frequency vectors satisfy Diophantine nonresonance conditions — persist for sufficiently small $\varepsilon$. Canonical perturbation theory is the analytic engine of the proof: near-identity canonical transformations successively remove nonresonant perturbation terms, leaving only resonant harmonics that cannot be averaged away [D02-B43, B44].

**Stephen Smale** (1967 "Differentiable dynamical systems", 1970 horseshoe; with Bowen on Axiom A) supplied the complementary picture: structural stability, hyperbolic sets, symbolic dynamics — the framework in which the *destroyed* tori and chaotic seas of Poincaré's tangles are understood. Smale's work is boundary to D49; the mechanical content for D02 is that Hamiltonian systems possess three regimes — integrable (tori), KAM (mostly tori with thin chaotic layers), and globally chaotic — and that the transition between them is governed by resonance overlap, small divisors, and Arnold diffusion.

## 2.12 Dirac–Bergmann constrained dynamics (1950–1964)

Ostrogradsky's 1850 theorem (§2.7) left a dangling problem: many physically important Lagrangians — those arising from gauge theories, relativistic constraints, and systems with redundant coordinates — are *singular*: the Hessian $\det(\partial^2L/\partial\dot q^i\partial\dot q^j)=0$, the Legendre transform is non-invertible, and naive Hamiltonian mechanics breaks down. Between 1950 and 1964 **Paul Dirac** built the systematic theory.

- **"Generalized Hamiltonian dynamics"** (1950) [D02-B10]: for singular Lagrangians, the Legendre transform produces *constraints* among phase-space variables; consistency requires iterating the Hamilton equations, generating *secondary* constraints. Constraints divide into **first-class** (generating gauge transformations — arbitrary functions of phase space that leave physical states unchanged) and **second-class** (removing redundant variables outright).
- **Dirac's lectures** (Yeshiva, 1964; published 1967) [D02-B11] and **Peter Bergmann**'s parallel work on gauge theories (notably Bergmann & Brunings 1949, and the Bergmann–Komar program on observables) extended the algorithm into a general recipe for identifying the *physical* degrees of freedom: quotient phase space by gauge orbits to obtain the reduced phase space.

The historical significance is out of proportion to its size: this is the classical machinery that, upon quantization, produces gauge theories — electromagnetism, Yang–Mills, and general relativity in canonical form. Dirac's own motivation was quantizing constrained systems; the algorithm he built to serve quantum mechanics became the classical foundation of modern gauge theory (D21 boundary). The Dirac–Bergmann formalism also clarified why singular Lagrangians are not merely defective models: the constraints encode genuine redundancies (choice of gauge), not errors.

## 2.13 Integrable systems: Lax, solitons, and the inverse scattering transform

A separate but converging thread in twentieth-century analytical mechanics concerns *integrable* systems beyond the classical textbook cases.

In the 1960s–70s, **Peter Lax** introduced the *Lax pair* formalism: a nonlinear evolution equation $\dot L=[B,L]$ for an operator (or matrix) $L$ whose isospectral property — eigenvalues of $L$ are conserved — makes it integrable; **Martin Kruskal**, **Norman Zabusky**, **Martin Gardner**, and others discovered that the Korteweg–de Vries equation (1895, for shallow-water waves) admits *solitons* — stable, particle-like nonlinear waves whose interactions are elastic. **Clifford Gardner, Lax, and Robert Miura** (1968) solved KdV by the **inverse scattering transform (IST)**: a nonlinear analogue of Fourier analysis in which scattering data of an associated linear problem linearize the dynamics. IST revealed that integrable PDEs (KdV, nonlinear Schrödinger, sine-Gordon, Toda lattice) share a hidden linear structure — the same involution/integrability logic as finite-dimensional Liouville–Arnold theory, lifted to infinite dimensions.

On the finite-dimensional side, **Vladimir Arnold**'s school in Moscow (Arnold's *Mathematical Methods of Classical Mechanics*, Russian 1967, English 1974/1989 [D02-B23]) and the Soviet school of **Mishchenko–Fomenko** (*A General Theory of Integration of Hamiltonian Systems*, 1978; Fomenko 1988 [D02-B41, B42]) developed the modern theory of integrable Hamiltonian systems: the Liouville–Arnold theorem's geometric form, action–angle variables, *noncommutative* integrability (systems integrable by non-involutive integrals — Mishchenko–Fomenko's generalization), and the discovery in the late 1970s–80s of **monodromy**: global obstructions preventing action–angle variables from being defined on all of phase space, discovered independently by Duistermaat (1980) and Cushman (1981–84) [D02-B40, B46]. Monodromy showed that Liouville–Arnold theory is essentially local: its global version involves torus bundles with nontrivial topology — a result with direct consequences for quantum spectral theory (D20) and molecular spectroscopy.

## 2.14 Geometric mechanics: Arnold, Abraham–Marsden, Marsden–Ratiu

The twentieth century's deepest transformation of analytical mechanics was its *geometrization*. The classical texts presented Lagrange's equations as formulas; the modern school revealed them as statements about manifolds.

**Arnold** (same book above) recast classical mechanics on manifolds: configuration space as a differentiable manifold $Q$, velocities as tangent vectors in $TQ$, forces as vector fields, Lagrange's equations as the Euler–Lagrange equations of a vector field on $TQ$, and Hamilton's equations as the flow of a Hamiltonian vector field on the symplectic manifold $(T^*Q,\omega)$. Conservation laws became statements about invariant functions and commuting flows; integrable systems became systems whose phase space foliates into invariant Lagrangian tori. Arnold's formulation made clear that the formulas of Part 1 are coordinate shadows of coordinate-free objects — exactly the point Lagrange's "analysis without figures" had obscured by banishing figures entirely.

**Ralph Abraham and Jerrold Marsden**, *Foundations of Mechanics* (1978) [D02-B31], and **Marsden and Tudor Ratiu**, *Introduction to Mechanics and Symmetry* (1999) [D02-B32], consolidated this into a school: symplectic geometry (symplectic forms, Darboux's theorem, Lagrangian submanifolds — Weinstein 1971 [D02-B50]), momentum maps associating conserved quantities to Lie group symmetries, and **symplectic reduction** (Marsden–Weinstein 1974): quotiented phase spaces for systems with symmetry — the rigorous form of what Routh and Lagrange had done by hand. Geometric mechanics also supplied the natural language for singular systems (Dirac's constraints became presymplectic/symplectic reduction problems) and for the *variational* foundations of numerical methods.

## 2.15 Canonical perturbation theory: Hori, Deprit, Littlejohn, Cary–Brizard

The classical perturbation machinery — expansions in a small parameter $\varepsilon$ — was systematized in the twentieth century into **canonical perturbation theory**: perturbations implemented by *near-identity canonical transformations*, so that each order of the expansion preserves Hamiltonian structure exactly rather than approximately. This distinction matters: a naive power-series perturbation of the equations of motion violates energy conservation at each truncated order; a canonical perturbation preserves it by construction.

- **Giichi Hori** (1966) [D02-B18] and **André Deprit** (1969) [D02-B19] developed the Lie-transform formulation: a generating function expanded in powers of $\varepsilon$, with the transformed Hamiltonian computed order by order; Deprit's "canonical perturbation theory using Lie transforms" made the algorithm purely recursive.
- **Robert Littlejohn** (working with John Cary, Anthony Brizard, and others, 1980s–2000s) developed the **mixed-variable generating function** approach for systems not globally action–angle: successive canonical transformations that simplify the Hamiltonian while keeping variables as close to physical as possible [D02-B43, B45]. Littlejohn's formulation is the standard tool for wave-particle interactions in plasma physics and for molecular rovibrational problems.
- **Cary and Brizard**'s review (1990) [D02-B43] and Brizard–Leonard's historical note (1990) [D02-B44] consolidated the field; Brizard extended it to noncanonical Hamiltonian systems and wave–wave interactions [D02-B47].

The practical payload: canonical perturbation theory is how celestial ephemerides are computed to arcsecond accuracy over millennia, how accelerator lattices are corrected, and how molecular spectra are assigned — the direct descendants of Poincaré's divergent series, now made convergent in the Diophantine regime by KAM and effective (if asymptotic) in the resonant regime.

## 2.16 Adiabatic invariants: Kruskal, Landau–Lifshitz, Littlejohn

The **adiabatic invariant** — a quantity approximately conserved when a system's parameters change slowly compared to its dynamical timescale — is one of analytical mechanics' most useful and subtle concepts. For a periodic orbit, the action variable $I=\oint p\,dq$ is an adiabatic invariant: a pendulum whose length is slowly varied returns (on average) to its original amplitude-energy relation because $I$, not $E$, is preserved (the worked example in Part 3 computes this). Martin Kruskal proved the general theorem for systems with one degree of freedom (1962); Landau–Lifshitz's *Mechanics* (§49 of Vol. 1) gave the standard textbook treatment including the magnetic-moment invariant of charged particles; Littlejohn extended the theory to multidimensional, nonintegrable, and resonant cases [D02-B22, B46]. Adiabatic invariance explains the stability of planetary orbits under slow tidal evolution, the quantization of molecular rotational states, and the mirror confinement of plasma.

## 2.17 Historical controversies and abandoned approaches

**Priority disputes.** (a) *Variational principles*: Maupertuis vs. Euler vs. the Bernoullis — the brachistochrone priority was contested in 1696–97, and the Maupertuis–Leibniz priority question (§2.2) remained bitter into the nineteenth century. (b) *Lagrange vs. Hamilton*: both are "the" reformulation; historically accurate account — Lagrange supplied generalized coordinates and the equations; Hamilton supplied the canonical first-order form and the principal function; Jacobi supplied the HJ equation and separation theory. (c) *Noether's theorem antecedents*: conservation laws for cyclic coordinates and energy were known to Lagrange, Jacobi, and others; Noether's contribution is the universal variational theorem including local symmetries — crediting her with "discovering conservation laws" is a common oversimplification. (d) *Hamilton's optical–mechanical analogy*: Hamilton himself saw particle trajectories as optical rays governed by the same equation as the eikonal; whether this was "mere analogy" or a deep structural identity (it is the latter — both are Lagrangian systems on different bundles) was debated until the geometric formulation dissolved the question.

**Abandoned or superseded approaches.** (a) *Quaternion-based dynamics* (Hamilton's own later project): quaternionic mechanics never displaced vector/canonical formulations — an instructive case of a mathematically elegant formalism losing to one with better problem-solving reach. (b) *The "energetics" school* of Wilhelm Ostwald, Ernst Mach, and Heinrich Hertz (~1890s): attempted to found mechanics on energy conservation alone, rejecting force and atom concepts; energetics failed because it could not account for the vectorial, directional character of dynamics — its failure clarified why Lagrangian mechanics needs more than energy. (c) *Poincaré's own perturbative program as a universal method*: abandoned in favor of KAM + numerical methods after the divergence proofs — canonical perturbation survives, but only asymptotically and only away from resonances. (d) *The search for a "theory of everything" integrable model*: the Toda lattice and Calogero–Moser systems showed integrable many-body systems are rare and special; the generic expectation that "most" systems might secretly be integrable was definitively refuted.

**Myths to avoid** (to be catalogued in Part 3 §3.9): "action = energy × time" (it is a functional, not a product); "canonical transformation = any coordinate change" (only symplectic ones qualify); "action–angle variables always exist" (only on Liouville–Arnold tori, and only locally); "constraints merely reduce degrees of freedom" (they also generate gauge structure); "the Hamiltonian always exists" (singular Lagrangians have none); "perturbation series converge" (they are asymptotic at best).

This completes Part 2. Part 3 now begins the systematic development of concepts.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Sections 3.1–3.5 in this installment; §§3.6–3.9 — constrained-system, geometric concepts, terminology table, misconceptions — begin in Installment 3.)*

For each concept: **Definition · Physical meaning · Conditions · Mathematical representation · Example · Common misunderstanding.**

## 3.1 Configuration and phase space

### 3.1.1 Generalized coordinate

- **Definition.** A set of independent parameters $q^1,\dots,q^n$ that uniquely specifies the configuration of a mechanical system up to equivalence — any independent coordinates on the configuration manifold $Q$, not necessarily Cartesian positions.
- **Physical meaning.** Generalized coordinates encode *what we choose to describe the system by*: an angle for a pendulum, Euler angles for a rigid body, normal-mode amplitudes for coupled oscillators. The point is not the coordinate itself but its independence and completeness.
- **Conditions.** The map $q\mapsto$ configuration must be a local diffeomorphism onto an open set of $Q$; the number $n$ equals the number of degrees of freedom (minus constraints). Coordinates may be singular at special configurations (e.g., spherical coordinates at the poles).
- **Mathematical representation.** A chart $(U,q)$ on the $n$-dimensional manifold $Q$; generalized velocities are $\dot q^i=dq^i/dt$.
- **Example.** A bead sliding on a wire shaped as a curve in space needs only one coordinate $s$ (arc length) instead of three Cartesian coordinates; a double pendulum uses two angles $\theta_1,\theta_2$.
- **Common misunderstanding.** "Generalized coordinates are just any variables you like" — they must be *independent* and *complete*; choosing dependent coordinates (e.g., $x,y,z$ for a bead on a fixed wire) reintroduces constraint forces unnecessarily. Also, generalized coordinates are not merely a computational convenience: Lagrange's equations take the *same form* in any of them, which is the theory's covariance theorem (Part 5).

### 3.1.2 Configuration space

- **Definition.** The set of all possible configurations of the system, endowed with the structure of a smooth $n$-dimensional manifold $Q$.
- **Physical meaning.** $Q$ is the arena on which mechanics happens *before* dynamics: every point of $Q$ is a possible arrangement of the system; paths in $Q$ are possible histories; the tangent space at a point is the space of possible velocities there.
- **Conditions.** For holonomic systems $Q$ is a genuine manifold; for systems with nonholonomic constraints the accessible set is a submanifold of $TQ$ rather than of $Q$ (constraints restrict velocities, not positions).
- **Mathematical representation.** A smooth manifold locally modeled on $\mathbb{R}^n$; examples: $Q=\mathbb{R}^{3N}$ for $N$ free particles, $Q=SO(3)$ or $SO(3)\times SO(3)$ for rigid bodies, $Q=S^1$ for a pendulum, $Q=S^2$ for a spherical pendulum, $Q=\mathbb{R}^2\setminus\{0\}$ for central-force motion (the origin removed because the polar angle is undefined there).
- **Example.** The configuration space of a rigid body with one point fixed is $SO(3)$ — a three-dimensional compact manifold; this is why the rigid body has three degrees of freedom.
- **Common misunderstanding.** "$Q$ is just the space the particles occupy in $\mathbb{R}^3$" — $Q$ is an *abstract* manifold whose points are configurations, not positions; its topology (compactness, connectivity, fundamental group) constrains the possible motions. A particle on a ring has $Q=S^1$, and its momentum is quantized *because* $S^1$ is compact (D20 link).

### 3.1.3 Tangent bundle (velocity phase space)

- **Definition.** $TQ=\{(q,v):q\in Q,\ v\in T_qQ\}$, the disjoint union of all tangent spaces — the natural home of the Lagrangian.
- **Physical meaning.** A point of $TQ$ is a *state in the Lagrangian sense*: a configuration plus a velocity. Lagrangian mechanics is mechanics on $TQ$; the Lagrangian $L:TQ\times\mathbb{R}\to\mathbb{R}$ is a scalar function there.
- **Conditions.** Requires $Q$ to be a smooth manifold; velocities transform as tangent vectors under coordinate changes, so $TQ$ has a natural manifold structure of dimension $2n$.
- **Mathematical representation.** In coordinates, $TQ\ni(q^i,v^i)$ with $v^i=\dot q^i$ on physical paths; the tangent bundle projection $\pi:TQ\to Q$ forgets velocity.
- **Example.** For the pendulum $Q=S^1$, $TQ$ is the cylinder $S^1\times\mathbb{R}$ coordinatized by $(\theta,\dot\theta)$.
- **Common misunderstanding.** Confusing $TQ$ with phase space $T^*Q$: velocities and momenta are *different* coordinates related by the Legendre transform, which may fail (singular Lagrangians, §3.3.1). The velocity phase space is the natural arena of Lagrange's equations; the momentum phase space is the natural arena of Hamilton's.

### 3.1.4 Cotangent bundle and symplectic form

- **Definition.** $T^*Q=\{(q,p):q\in Q,\ p\in T_q^*Q\}$, the bundle of covectors — the natural home of the Hamiltonian. Its canonical symplectic form is $\omega=\sum_i dq^i\wedge dp_i$, a closed nondegenerate 2-form.
- **Physical meaning.** A point of $T^*Q$ is a *state in the Hamiltonian sense*: configuration plus momentum. The symplectic form encodes the canonical Poisson structure; Hamiltonian flow preserves it (Liouville's theorem is its infinitesimal shadow).
- **Conditions.** $Q$ smooth; canonical coordinates exist locally by Darboux's theorem (any symplectic manifold locally looks like $(\mathbb{R}^{2n},\omega_0)$).
- **Mathematical representation.** In canonical coordinates $\omega=d(\sum_i p_i\,dq^i)=\sum_i dp_i\wedge dq^i$ up to sign convention; Hamilton's equations are $\iota_{X_H}\omega=dH$.
- **Example.** For $N$ particles, $T^*Q\cong\mathbb{R}^{6N}$ with $(\mathbf q_i,\mathbf p_i)$; the symplectic form is $\sum_i d\mathbf q_i\wedge d\mathbf p_i$.
- **Common misunderstanding.** "The symplectic form is just notation for the Poisson bracket" — it is the coordinate-free object; the Poisson bracket is its local coordinate shadow. Confusing $TQ$ and $T^*Q$ leads to the false belief that momenta are "just velocities with a name."

## 3.2 Lagrangian concepts

### 3.2.1 Lagrangian

- **Definition.** A smooth function $L:TQ\times\mathbb{R}\to\mathbb{R}$, $L=L(q^i,\dot q^i,t)$, whose stationary-action principle yields the equations of motion.
- **Physical meaning.** $L$ is not "kinetic minus potential energy" — that is one model (natural systems). The general meaning: $L$ is the scalar whose variation produces the correct dynamics. $L=T-V$ works because for conservative systems it generates Newton's equations; other $L$'s (velocity-dependent potentials, gauge terms, relativistic forms) describe charged particles, constrained systems, and effective models.
- **Conditions.** For the Euler–Lagrange equations to determine unique accelerations, the Hessian $W_{ij}=\partial^2L/\partial\dot q^i\partial\dot q^j$ must be nonsingular; otherwise the system is singular and requires Dirac–Bergmann treatment (§3.6, Installment 3).
- **Mathematical representation.** $L(q,\dot q,t)$; Euler–Lagrange: $\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}=0$.
- **Example.** Charged particle in electromagnetic field: $L=\tfrac12 m\dot{\mathbf r}^2+q\dot{\mathbf r}\cdot\mathbf A(\mathbf r)-q\phi(\mathbf r)$ — not of $T-V$ form because $V$ depends on velocity through the vector potential.
- **Common misunderstanding.** "$L=T-V$ is the definition" — it is a *model assumption* valid for time-independent conservative forces; the definition of a Lagrangian is functional (it must extremize the action correctly), and many physical systems have $L\neq T-V$.

### 3.2.2 Action

- **Definition.** The functional $S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,dt$ along a path; Hamilton's principle states the physical path extremizes $S$ at fixed endpoints.
- **Physical meaning.** The action is the *generating functional* of dynamics: it encodes the entire history, not just the instantaneous state. Extremizing it yields equations of motion; its value along classical paths has special significance (Hamilton's principal function; the quantum-mechanical phase $e^{iS/\hbar}$).
- **Conditions.** Fixed endpoints $q(t_1),q(t_2)$; $L$ sufficiently smooth; for second-order systems the extremum is a minimum only under Jacobi's condition (conjugate points absent) — but stationarity alone suffices for the equations.
- **Mathematical representation.** $\delta S=0$ with $\delta q(t_1)=\delta q(t_2)=0$; the variation yields Euler–Lagrange equations.
- **Example.** Free particle: $L=\tfrac12 m\dot x^2$, $S=\tfrac12 m\int\dot x^2dt$; extremal paths are straight lines $x(t)=x_0+vt$ with $S=\tfrac{m(x_2-x_1)^2}{2(t_2-t_1)}$.
- **Common misunderstanding.** "Action is energy times time" or "action is a number" — it is a *functional* on paths; only its stationary value is a number, and even then its value depends on endpoints and time interval. Also confused with Maupertuis's abbreviated action $\int p\,dq$ (§2.2) — a different variational principle with different fixed quantities.

### 3.2.3 Gauge freedom in mechanics

- **Definition.** Two Lagrangians differing by a total time derivative, $L'=L+\frac{dF(q,t)}{dt}$, produce identical equations of motion on fixed-endpoint variations.
- **Physical meaning.** The Lagrangian is not unique: adding a total derivative changes $S$ by a boundary term $F(q_2,t_2)-F(q_1,t_1)$, which vanishes under variation with fixed endpoints. This freedom is *gauge freedom*: the physics is in the equations, not in the representative $L$.
- **Conditions.** $F$ must be differentiable along paths; the freedom is larger for systems where boundary terms don't vanish (open systems, non-fixed endpoints).
- **Mathematical representation.** $L'=L+\dot F(q,t)$; equations unchanged since $\delta\int\dot Fdt=0$.
- **Example.** For the falling particle $L=\tfrac12 m\dot x^2-mgx$, choose $F(x)=mx$; then $L'=\tfrac12 m\dot x^2-mgx+m\dot x$ differs from $L$ by the total derivative $\dot F=m\dot x$, hence yields identical equations $m\ddot x=-mg$ and the same physical trajectory, while shifting the canonical momentum $p=m\dot x\to m\dot x+m$ — a constant offset reflecting the new choice of gauge.
- **Common misunderstanding.** "Lagrangians differing by constants are equivalent" — constants don't matter, but total *derivatives* do matter for boundary terms and for the canonical momenta they generate: $p_i\to p_i+\partial F/\partial q^i$ is precisely a canonical transformation generated by $F$ — the classical ancestor of gauge transformations in field theory.

### 3.2.4 Cyclic (ignorable) coordinate

- **Definition.** A coordinate $q^i$ is cyclic for $L$ if $\partial L/\partial q^i=0$.
- **Physical meaning.** A cyclic coordinate signals a symmetry: the Lagrangian doesn't depend on *where* along that direction the system is, only on how fast it moves. The conserved quantity is the conjugate momentum $p_i=\partial L/\partial\dot q^i$.
- **Conditions.** $L$ independent of $q^i$ explicitly (though it may depend on $\dot q^i$ and other coordinates); for time-dependent $L$, the conserved momentum is still conserved because the cyclicity is spatial, not temporal.
- **Mathematical representation.** Euler–Lagrange for cyclic $q^i$: $\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}=0\Rightarrow p_i=$ const.
- **Example.** Particle in central potential: angular coordinate $\phi$ is cyclic → angular momentum $p_\phi=mr^2\dot\phi=L$ conserved. Free particle: all three Cartesian coordinates cyclic → momentum conserved.
- **Common misunderstanding.** "Cyclic coordinate = coordinate we don't care about" — it is a coordinate *the Lagrangian doesn't care about*, which is a symmetry statement, not a convenience choice. Also, cyclicity is coordinate-dependent: a coordinate cyclic in one system may not be in another; the conserved quantity is what is physical.

## 3.3 Hamiltonian concepts

### 3.3.1 Hamiltonian

- **Definition.** $H(q,p,t)=p_i\dot q^i-L(q,\dot q,t)$ evaluated on the Legendre-transformed variables, where $p_i=\partial L/\partial\dot q^i$ and $\dot q^i$ is solved for in terms of $(q,p,t)$.
- **Physical meaning.** For natural systems ($L=T-V$, $T$ quadratic in velocities), $H=T+V$ equals the total energy. In general $H$ is the energy function conjugate to time translation — conserved when $\partial H/\partial t=0$. $H$ is the generator of time evolution in phase space.
- **Conditions.** Requires the Legendre transform to be invertible: $\det W\neq0$. If $\det W=0$, no Hamiltonian exists in the naive sense — the Dirac–Bergmann procedure (§3.6) is needed.
- **Mathematical representation.** $H=p_i\dot q^i(q,p,t)-L$; canonical equations $\dot q^i=\partial H/\partial p_i$, $\dot p_i=-\partial H/\partial q^i$.
- **Example.** Harmonic oscillator: $L=\tfrac12 m\dot x^2-\tfrac12 kx^2$, $p=m\dot x$, $H=\tfrac{p^2}{2m}+\tfrac12 kx^2=E$.
- **Common misunderstanding.** "Hamiltonian is always energy" — only for natural systems with time-independent $L$; for velocity-dependent potentials $H\neq T+V$, and for time-dependent systems $H$ is not conserved even though energy may be (energy conservation then requires extended phase space).

### 3.3.2 Canonical momentum

- **Definition.** $p_i=\partial L/\partial\dot q^i$, the momentum conjugate to $q^i$.
- **Physical meaning.** Canonical momentum generalizes linear momentum: for free particles $p_i=mv_i$; for central forces $p_\phi=L$ (angular momentum); for charged particles in a magnetic field $p_i=mv_i+qA_i$ — the *canonical* momentum includes the gauge field contribution, which is why it is conserved in directions where the mechanical momentum is not.
- **Conditions.** Defined wherever $L$ is differentiable in velocities; transforms as a covector under coordinate changes (unlike mechanical momentum $m\mathbf v$, which is a vector).
- **Mathematical representation.** $p_i=\partial L/\partial\dot q^i$; in Hamiltonian form $\dot q^i=\partial H/\partial p_i$ inverts this.
- **Example.** Particle in magnetic field: $L=\tfrac12 m\dot{\mathbf r}^2+q\dot{\mathbf r}\cdot\mathbf A$; canonical momentum $\mathbf p=m\dot{\mathbf r}+q\mathbf A$ differs from kinetic momentum $m\dot{\mathbf r}$ by $q\mathbf A$; canonical momentum is conserved along directions where $\mathbf A$ is symmetric, kinetic momentum is not.
- **Common misunderstanding.** "Canonical momentum = mass × velocity" — only in Cartesian coordinates for free particles; in general it is the fiber derivative of $L$, a covector with different transformation properties.

### 3.3.3 Poisson bracket

- **Definition.** For functions $f,g$ on phase space, $\{f,g\}=\sum_i\left(\frac{\partial f}{\partial q^i}\frac{\partial g}{\partial p_i}-\frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q^i}\right)$.
- **Physical meaning.** The Poisson bracket measures the *infinitesimal symplectic area* swept by the gradients of $f$ and $g$; it is the classical analogue of the commutator in quantum mechanics (Dirac correspondence $\{f,g\}\to(i\hbar)^{-1}[\\hat f,\\hat g]$).
- **Conditions.** Defined on any symplectic manifold; satisfies antisymmetry, Leibniz rule, and Jacobi identity — making the space of observables a Lie algebra.
- **Mathematical representation.** $\{f,g\}=\omega(X_f,X_g)$ where $X_f$ is the Hamiltonian vector field of $f$; time evolution $df/dt=\{f,H\}+\partial f/\partial t$.
- **Example.** $\{q^i,p_j\}=\delta^i_j$, $\{q^i,q^j\}=0$, $\{p_i,p_j\}=0$ — the fundamental brackets. $\{H,q^i\}=\partial H/\partial p_i=\dot q^i$, $\{H,p_i\}=-\partial H/\partial q^i=\dot p_i$.
- **Common misunderstanding.** "Poisson bracket is just a notation" — it is the algebraic structure of classical mechanics; quantization replaces it with commutators, and its Jacobi identity is what makes the quantum correspondence consistent.

### 3.3.4 Generating function

- **Definition.** A scalar function $F$ of mixed old/new canonical variables whose partial derivatives give the canonical transformation relating them.
- **Physical meaning.** Generating functions are the *complete specification* of a canonical transformation: specifying $F$ determines both the transformation and the new Hamiltonian $K=H+\partial F/\partial t$.
- **Conditions.** Four types depending on which variables are held fixed: $F_1(q,Q,t)$, $F_2(q,P,t)$, $F_3(p,Q,t)$, $F_4(p,P,t)$; each requires the relevant Hessian to be nonsingular.
- **Mathematical representation.** For $F_2(q,P,t)$: $p_i=\partial F_2/\partial q^i$, $Q^i=\partial F_2/\partial P_i$, $K=H+\partial F_2/\partial t$.
- **Example.** Free particle → harmonic oscillator: $F_2(q,P,t)=\frac{P}{\omega}\arctan\left(\frac{P}{mq\omega}\right)-\frac{mq\omega}{2}\cdot\frac{P^2}{P^2+m^2q^2\omega^2}$ generates the transformation between free-particle and oscillator coordinates (a classic example in Goldstein).
- **Common misunderstanding.** "Any function generates a canonical transformation" — only functions of the correct mixed variables with nonzero relevant Hessian do; and the generating function is not unique (different $F$'s can generate the same transformation).

### 3.3.5 Canonical transformation

- **Definition.** A transformation $(q,p)\to(Q,P)$ preserving the symplectic form: $\{Q^i,P_j\}=\delta^i_j$ and all fundamental brackets.
- **Physical meaning.** Canonical transformations are *changes of variables that respect Hamiltonian structure*: they preserve Poisson brackets, Liouville's theorem, and the form of Hamilton's equations ($K=H+\partial F/\partial t$).
- **Conditions.** Must be a diffeomorphism of phase space preserving $\omega$; locally always generated by some $F$; globally may fail (monodromy).
- **Mathematical representation.** $\omega=\sum dq^i\wedge dp_i=\sum dQ^i\wedge dP_i$; or equivalently the Jacobian matrix is symplectic.
- **Example.** Rotation in phase space: $Q=q\cos\alpha+p\sin\alpha$, $P=-q\sin\alpha+p\cos\alpha$ is canonical for any $\alpha$; scaling $Q=\lambda q$, $P=p/\lambda$ is canonical.
- **Common misunderstanding.** "Canonical transformation = any coordinate change" — only symplectic ones qualify; a general coordinate change on configuration space induces a canonical transformation on $T^*Q$ (the cotangent lift), but arbitrary phase-space transformations do not preserve the bracket structure.

## 3.4 Action–angle and perturbation concepts

### 3.4.1 Action variable

- **Definition.** For an integrable system, $I_i=\frac{1}{2\pi}\oint_{\gamma_i}p_i\,dq^i$, the integral of canonical momentum around the $i$-th independent cycle of the invariant torus.
- **Physical meaning.** Action variables are the *adiabatic invariants* of mechanics: they remain approximately constant when system parameters change slowly. They label the invariant tori — each set $(I_1,\dots,I_n)$ specifies one torus.
- **Conditions.** Requires Liouville–Arnold integrability: $n$ independent integrals of motion in involution. Action variables are defined only up to additive constants and may fail globally (monodromy).
- **Mathematical representation.** $I_i=\frac{1}{2\pi}\oint p_i\,dq^i$; canonical equations give $\dot I_i=0$, $\dot\phi_i=\omega_i=\partial H/\partial I_i$.
- **Example.** Harmonic oscillator: $I=E/\omega$ (up to constants); pendulum: $I$ is the area enclosed by the orbit in phase space divided by $2\pi$.
- **Common misunderstanding.** "Action variable = action functional $\int Ldt$" — completely different objects: the action variable is a phase-space integral labeling tori; the action functional is a path integral whose stationary value gives dynamics.

### 3.4.2 Angle variable

- **Definition.** The variable $\phi_i$ canonically conjugate to $I_i$, measuring position along the $i$-th cycle of the invariant torus.
- **Physical meaning.** Angle variables are *periodic coordinates on the torus*: each $\phi_i\in[0,2\pi)$; their time evolution is uniform rotation $\dot\phi_i=\omega_i$ at constant frequencies.
- **Conditions.** Exist globally only when the torus bundle is trivial; monodromy can prevent global definition.
- **Mathematical representation.** $\{I_i,\phi_j\}=\delta_{ij}$, $\{\phi_i,\phi_j\}=0$; $\phi_i$ increases by $2\pi$ around the $i$-th cycle.
- **Example.** Harmonic oscillator: $\phi=\omega t+\phi_0$; coupled oscillators: $\phi_i=\omega_i t+\phi_{i0}$ with incommensurate frequencies → quasiperiodic motion on $T^2$.
- **Common misunderstanding.** "Angle variables are just phases" — they are canonical coordinates on the torus with definite transformation properties; their conjugate momenta are the action variables, and the pair $(I_i,\phi_i)$ is canonical.

### 3.4.3 Integrability

- **Definition.** A Hamiltonian system with $n$ degrees of freedom is *Liouville integrable* if it has $n$ independent integrals of motion $I_1,\dots,I_n$ in involution: $\{I_i,I_j\}=0$ for all $i,j$.
- **Physical meaning.** Integrability means the motion is confined to an $n$-dimensional torus in the $2n$-dimensional phase space and is quasiperiodic — completely predictable, no chaos.
- **Conditions.** The integrals must be independent (their differentials are linearly independent almost everywhere) and in involution; they need not be single-valued globally.
- **Mathematical representation.** Liouville–Arnold theorem: in a neighborhood of a compact connected level set $M=\{I_1=c_1,\dots,I_n=c_n\}$ that is compact and connected, there exist action–angle variables putting the system in the form $\dot I_i=0$, $\dot\phi_i=\omega_i(I)$.
- **Example.** Harmonic oscillator ($n=1$, one integral $H$); Kepler problem ($n=3$, integrals $H$, $L_z$, and the Laplace–Runge–Lenz vector magnitude); rigid body ($n=3$, integrals $H$, $L^2$, $L_z$ in body frame).
- **Common misunderstanding.** "Integrable = solvable in closed form" — integrability means reducible to quadratures on tori, not necessarily elementary functions; and non-integrable systems can still be solved numerically or approximately.

### 3.4.4 Involution

- **Definition.** Two functions $f,g$ are *in involution* if $\{f,g\}=0$.
- **Physical meaning.** Involutive integrals generate *commuting flows*: the Hamiltonian vector fields of two involutive quantities commute, meaning their symmetries can be simultaneously imposed.
- **Conditions.** The Poisson bracket must vanish identically (not just on the level set); for Liouville integrability the integrals must be in involution everywhere, not merely on the torus.
- **Mathematical representation.** $\{I_i,I_j\}=0$; equivalently the Hamiltonian vector fields $X_{I_i}$ commute: $[X_{I_i},X_{I_j}]=0$.
- **Example.** For central forces, $H$, $\mathbf L^2$, and $L_z$ are in involution; for the Kepler problem the LRL vector components do *not* all mutually commute (they form an $SO(4)$ algebra) — only three independent commuting combinations can be chosen.
- **Common misunderstanding.** "Involution = functions that commute" — they are functions whose Hamiltonian vector fields commute, which is stronger than saying their values are independent; and involution is coordinate-independent (it's a Poisson-bracket statement).

### 3.4.5 Adiabatic invariant

- **Definition.** A quantity $J$ that remains approximately constant when a system's parameters vary slowly compared to its characteristic dynamical timescale, $|\dot\lambda/\lambda|\ll\omega$.
- **Physical meaning.** Adiabatic invariants explain why certain quantities "survive" slow changes: a pendulum's action $I$ is preserved when its length changes slowly, so its amplitude adjusts to keep $I$ constant even though energy changes.
- **Conditions.** Requires separation of timescales: the parameter variation timescale $\tau_{param}$ must be much longer than the orbital/oscillation period $T$; the system must remain in the same topological class of motion (no separatrix crossing).
- **Mathematical representation.** $J=\oint p\,dq$ for periodic orbits (action variable); more generally, adiabatic invariants are generated by averaging over the fast motion.
- **Example.** Charged particle in slowly varying magnetic field: magnetic moment $\mu=mv_\perp^2/(2B)$ is adiabatic invariant → mirror confinement in plasmas. Pendulum with slowly varying length: $I$ constant → amplitude changes as $\ell$ changes.
- **Common misunderstanding.** "Adiabatic invariant = exact invariant" — it is only *approximately* conserved, with errors of order $(T/\tau_{param})$ per cycle; it becomes exact only in the limit of infinitely slow variation.

---

## Worked Example 3.1 — Adiabatic invariance of the pendulum action

We verify that the action variable $I$ of a simple pendulum is an adiabatic invariant when the pendulum length changes slowly, and compute the amplitude change explicitly.

**Setup.** Pendulum: mass $m$, length $\ell(t)$ slowly varying, angular displacement $\theta$ from vertical. Lagrangian:
$$L=\tfrac12 m\ell^2(t)\dot\theta^2+mg\ell(t)\cos\theta.$$
For small oscillations ($\sin\theta\approx\theta$):
$$L\approx\tfrac12 m\ell^2\dot\theta^2-\tfrac12 mg\ell\theta^2.$$
This is a harmonic oscillator with time-dependent frequency $\omega(t)=\sqrt{g/\ell(t)}$ and time-dependent mass $m_{\rm eff}=m\ell^2(t)$.

**Action variable.** For a harmonic oscillator $H=\frac{p^2}{2m_{\rm eff}}+\tfrac12 m_{\rm eff}\omega^2\theta^2$, the action is
$$I=\frac{1}{2\pi}\oint p\,d\theta=\frac{E}{\omega},$$
where $E$ is the instantaneous energy. (Derivation: $p=m_{\rm eff}\dot\theta$, and the phase-space orbit is an ellipse of area $\pi E/\omega$; dividing by $2\pi$ gives $I=E/\omega$.)

**Adiabatic condition.** If $\ell$ changes slowly, $\omega$ changes slowly, and $I$ is approximately conserved:
$$\frac{dI}{dt}\approx0\quad\Rightarrow\quad \frac{E}{\omega}\approx\text{const}.$$
Since $E=\tfrac12 m_{\rm eff}\omega^2 A^2=\tfrac12 m\ell^2\omega^2 A^2$ for amplitude $A$, we have
$$I=\frac{E}{\omega}=\tfrac12 m\ell^2\omega A^2=\tfrac12 m\ell^2\sqrt{g/\ell}\,A^2=\tfrac12 m\sqrt{g\ell}\,A^2.$$
Setting $I$ constant:
$$\sqrt{\ell}\,A^2=\text{const}\quad\Rightarrow\quad A\propto\ell^{-1/4}.$$

**Numerical check.** Let $\ell$ increase from $1.00\,\mathrm{m}$ to $1.21\,\mathrm{m}$ (a 21% increase) slowly over many periods. Then
$$\frac{A_f}{A_i}=\left(\frac{\ell_i}{\ell_f}\right)^{1/4}=\left(\frac{1.00}{1.21}\right)^{1/4}=(0.8264)^{1/4}\approx0.953.$$
The amplitude decreases by about 4.7%, while the frequency decreases by $\omega_f/\omega_i=\sqrt{\ell_i/\ell_f}=\sqrt{0.8264}\approx0.909$ (a 9.1% decrease). The energy ratio:
$$\frac{E_f}{E_i}=\frac{I\omega_f}{I\omega_i}=\frac{\omega_f}{\omega_i}\approx0.909,$$
so energy decreases by ~9% even though amplitude only decreases by ~5% — because $E\propto\omega$ at fixed $I$, and $\omega$ decreased. This is the classic adiabatic result: energy is *not* conserved for time-dependent systems, but action is.

**Physical interpretation.** The pendulum's amplitude shrinks as it is lengthened because work is done *on* the pendulum by the external agent raising it; the action $I=E/\omega$ stays constant because the phase-space area enclosed by the orbit is preserved by the slow deformation. If $\ell$ were changed *quickly* (suddenly), $I$ would jump and the adiabatic invariant would fail — the distinction between slow and sudden parameter changes is the heart of adiabatic theory.

---

## Figure 3.1 — Schematic: the Legendre transform and phase-space hierarchy

**Description for the plate/figure file.** A three-panel figure showing the geometric hierarchy of analytical mechanics. *Left panel:* the tangent bundle $TQ$ with coordinates $(q^i,\dot q^i)$, a Lagrangian $L:TQ\to\mathbb{R}$, and the fiber derivative $\mathbb{F}L:q\mapsto(\partial L/\partial\dot q^i)$ mapping velocity phase space to momentum phase space. *Center panel:* the cotangent bundle $T^*Q$ with coordinates $(q^i,p_i)$, the symplectic form $\omega=\sum dq^i\wedge dp_i$ depicted as a grid of canonical cells, and the Hamiltonian $H:T^*Q\to\mathbb{R}$ generating the flow via $\iota_{X_H}\omega=dH$. *Right panel:* an invariant torus in a 2-degree-of-freedom system, foliated by quasiperiodic trajectories, with action variables $I_1,I_2$ labeling nested tori and angle variables $\phi_1,\phi_2$ parametrizing position on each torus. Arrows show the Legendre transform $TQ\to T^*Q$ (with note "fails if $\det\partial^2L/\partial\dot q^2=0$"), and the Hamiltonian flow on $T^*Q$. Intended to make visible that Lagrangian and Hamiltonian mechanics are two coordinate systems on the same geometric object, related by a fiber-preserving diffeomorphism.

---

*Installment 2 ends at §3.4.5 (adiabatic invariant). Installment 3 continues Part 3 with §§3.5–3.9: constrained systems (singular Lagrangians, Dirac–Bergmann, first/second class, gauge freedom, nonholonomic mechanics), geometric concepts (manifolds, symplectic form, momentum maps, Lagrangian submanifolds), the terminology-distinctions table, and the misconceptions catalog.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        02 — Analytical Mechanics
CURRENT DOCUMENT ID:   PHYS-D02
CURRENT PART:          2 complete; Part 3 through §3.4.5
CURRENT CHAPTER:       Ch. 2 (complete), Ch. 3 (§§3.1–3.4)
COMPLETED SECTIONS:    Part 2 §§2.9–2.17 (20th c.: Noether, Weyl, Cartan,
                       Poincaré, KAM/Smale, Dirac–Bergmann, integrable
                       systems/Lax/solitons/IST, geometric mechanics,
                       canonical perturbation theory, adiabatic invariants,
                       controversies/abandoned approaches); Part 3 §§3.1–3.4
                       (configuration/phase space, Lagrangian, Hamiltonian,
                       canonical transformation, action–angle/perturbation)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 §§3.5–3.9 (constraints, geometry, terminology
                       table, misconceptions); Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~11,077 cumulative (~14.8% of 75,000 target);
SOURCES CONSULTED:     Noether 1918; Dirac 1950/1964; Poincaré 1892–99;
                       Kolmogorov 1954; Arnold 1963; Moser 1962; Hori 1966;
                       Deprit 1969; Abraham–Marsden 1978; Marsden–Ratiu 1999;
                       Arnold 1989; Mishchenko–Fomenko 1978; Cary–Brizard 1990;
                       Brizard–Leonard 1990; Littlejohn 2004; Cushman–Bates 1997;
                       plan/BIBLIOGRAPHY.md [D02-B1–B55]
EQUATIONS DOCUMENTED:  Poisson bracket (definitional); action variable I=∮p dq;
                       adiabatic invariant I=E/ω; pendulum action example;
                       gauge freedom L→L+dF/dt; canonical momentum p=∂L/∂q̇;
                       generating functions F1–F4 (referenced); symplectic
                       form ω=dq∧dp (referenced)
IMPORTANT CONCEPTS ESTABLISHED: Noether's two theorems; local vs global
                       symmetries; Poincaré homoclinic tangles; KAM surviving
                       tori; Dirac constraints (primary/secondary, first/second
                       class); gauge orbits; Lax pairs; inverse scattering
                       transform; solitons; monodromy; symplectic reduction;
                       momentum maps; canonical perturbation via Lie transforms;
                       mixed-variable generating functions; adiabatic invariants
                       (action variable); geometric mechanics hierarchy
CROSS-REFERENCES CREATED: D01 (Newtonian baseline), D03 (math tools), D04
                       (units), D05 (interpretation), D16/D17 (relativity),
                       D20 (quantization/Bohr–Sommerfeld), D21 (gauge theory
                       link via Dirac–Bergmann), D42 (variational integrators),
                       D49 (KAM/chaos/Smale), D31/D35 (celestial mechanics)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: ACTUAL WORD COUNT in metadata (6,835, from
                       wc -w) should be re-verified if the file is edited further;
                       this installment ran ~14% over the ~6,000-word brief
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-03.md — complete Part 3
                       (§§3.5–3.9: constrained dynamics concepts, geometric
                       concepts, terminology table, misconceptions catalog),
                       then begin Part 4 (Mathematical Foundations: variational
                       calculus, ODE/PDE tools, geometry of phase space)
                       per TOC_AND_ALLOCATION.md.
```
