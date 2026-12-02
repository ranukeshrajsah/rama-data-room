---
title: "PHYS-D02 ANALYTICAL MECHANICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D02-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (10 installments planned)"
---
# PHYS-D02 ANALYTICAL MECHANICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D02-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (10 installments planned)

---

## 1. Discipline identity

Analytical mechanics is the reconstruction of classical dynamics on the basis of variational and Hamiltonian principles rather than vectorial force analysis. It replaces the trinity of Newton's laws with a single scalar object — the action, or its infinitesimal avatar, the Lagrangian — and reformulates dynamics in coordinate systems adapted to the symmetries of the problem. Its central achievements are: (i) a formulation of mechanics in which the choice of coordinates is a matter of convenience rather than of correctness; (ii) the Hamiltonian formulation, which makes time evolution a canonical flow on phase space and exposes conservation laws as consequences of symmetry; (iii) the theory of canonical transformations and generating functions, which classifies the possible reformulations of a dynamical problem; (iv) Hamilton–Jacobi theory, which reduces solution of the equations of motion to quadratures when separation of variables is possible; and (v) the structural theory of integrable and near-integrable Hamiltonian systems (action–angle variables, Liouville–Arnold, canonical perturbation theory, adiabatic invariants).

Analytical mechanics is not "a set of advanced tricks for Newtonian mechanics." It is the classical mechanics of phase space, symmetries, and conservation laws — the direct ancestor of quantum mechanics (via the correspondence principle, Poisson brackets → commutators, action–angle quantization), of field theory (Hamilton's principle → Lagrangian field theory), and of symplectic geometry (a modern mathematical discipline in its own right).

## 2. Scope

**In scope:**

- Lagrangian mechanics: configuration manifolds, generalized coordinates, velocity phase space TQ, the Euler–Lagrange equations, the action principle and its equivalence classes, holonomic and nonholonomic constraints (idealized), Lagrange multipliers, cyclic coordinates and conserved momenta, dissipative and velocity-dependent forces, time-dependent Lagrangians and gauge freedom.
- Hamiltonian mechanics: Legendre transform, phase space T*Q and its symplectic structure, canonical equations, Hamilton's principal function, Poisson brackets and their algebraic properties, Liouville's theorem, integrability of flows, constants of motion, Noether's theorem in Hamiltonian form.
- Canonical transformations: generating functions of four types, point and contact transformations, symplectic maps, Hamilton–Jacobi generating functions, canonical perturbation theory (Lie transforms, Deprit–Lie series, mixed-variable methods).
- Hamilton–Jacobi theory: complete integral, separation of variables in orthogonal and ellipsoidal coordinates, the connection to quantum mechanics (WKB), characteristic functions.
- Action–angle variables and integrable systems: Liouville–Arnold theorem, tori, frequencies, action variables as adiabatic invariants, the construction of angle variables, monodromy.
- Perturbation and averaging: canonical perturbation theory (first and higher order), method of averaging, adiabatic invariants (action as adiabatic invariant), secular theory, resonance and small divisors (foundations; applications to celestial mechanics → D31; KAM theory and chaos → D49).
- Constrained dynamics: singular Lagrangians, Ostrogradsky instability, Dirac–Bergmann constraint algorithm, first/second class constraints, gauge freedom, reduced phase space.
- Routhian reduction and discrete mechanics: Routh's function, ignorable coordinates, discrete Lagrangian mechanics and variational integrators (introductory; numerical implementations → D42).
- Geometric formulation: cotangent bundles, symplectic manifolds, Hamiltonian vector fields, momentum maps, Lie group actions on phase space (introductory; full differential-geometry development → D17/D03 where needed).

**Out of scope (deferred):**

- Newtonian vectorial mechanics, free-body analysis, elementary use of Lagrange/Hamilton equations as calculational tools → **D01** (D01 uses these as tools; D02 develops the formalism).
- Vector/tensor calculus, ODE/PDE theory, variational calculus foundations, Green's functions, Lie group mathematics at proof level → **D03** (D02 cites results as tools).
- Measurement, units, dimensional analysis → **D04**.
- Interpretive/philosophical questions (determinism, reductionism, what conservation laws "mean") → **D05**.
- Relativistic Lagrangian/Hamiltonian mechanics (relativistic particle, field Lagrangians) → **D16/D17/D21** (D02 treats nonrelativistic classical systems; field-theoretic generalization → D21).
- Quantum mechanics (canonical quantization, Schrödinger equation, commutators) → **D20** (D02 gives the classical structures that quantize).
- KAM theorem proofs, chaos, strange attractors, bifurcations → **D49** (D02 covers canonical perturbation foundations, averaging, adiabatic invariants, small-divisor problems as stated results).
- Numerical integration of Hamiltonian systems → **D42** (D02 develops discrete variational principles; implementation → D42).
- Celestial mechanics applications (perturbed Kepler problem, lunar theory, spacecraft) → **D31/D35** (D02 owns the general methods).

## 3. Branch/subdiscipline map

1. Variational foundations: d'Alembert, Gauss, Hamilton's principle, Maupertuis principle, Fermat analogy.
2. Lagrangian mechanics: configuration space, constraints, nonholonomic systems, symmetries.
3. Hamiltonian mechanics: Legendre transform, phase space, Poisson brackets, Liouville theorem.
4. Canonical transformations and generating functions.
5. Hamilton–Jacobi theory and separation of variables.
6. Integrable systems: action–angle variables, Liouville–Arnold, monodromy.
7. Perturbation theory: canonical perturbation, averaging, adiabatic invariants.
8. Constrained systems: singular Lagrangians, Dirac–Bergmann algorithm, gauge theories.
9. Routhian and discrete mechanics.
10. Geometric/symplectic formulation.
11. Historical development (Euler → Lagrange → Hamilton → Jacobi → Poisson → Noether → Dirac → modern geometric formulation).
12. Applications across physics (particles, rigid bodies, fields, celestial mechanics, molecular dynamics).

## 4. Mathematical prerequisites

From D01: vectors, ODEs, basic variational intuition, Newtonian mechanics.
From D03 (assumed as tools, not re-proven): multivariable calculus; ODE existence/uniqueness; partial differential equations (Hamilton–Jacobi); Fourier/Laplace transforms; variational calculus (Euler–Lagrange equation, second variation); matrices and eigenvalue problems; differential geometry at the level of manifolds, tangent/cotangent bundles, differential forms (introductory); Lie groups and Lie algebras at the level of definitions and examples; symplectic geometry (definitions of symplectic form, Hamiltonian vector field).
From D04: dimensional analysis conventions.
D02 *adds* (per BLUEPRINT §8): canonical transformations, generating functions, Hamilton–Jacobi theory, symplectic geometry (introductory level), action–angle variables, canonical perturbation theory.

## 5. Notation conventions (fixed for this treatise)

- Configuration space Q, dim n; coordinates qⁱ, velocities q̇ⁱ = dqⁱ/dt, momenta pᵢ = ∂L/∂q̇ⁱ.
- Lagrangian L(q, q̇, t); action S = ∫L dt.
- Phase space = cotangent bundle T*Q with canonical coordinates (qⁱ, pᵢ); symplectic form ω = dqⁱ ∧ dpᵢ (sum convention).
- Hamiltonian H(q, p, t) = pᵢq̇ⁱ − L (natural systems: H = T + V).
- Poisson bracket {f, g} = (∂f/∂qⁱ)(∂g/∂pᵢ) − (∂f/∂pᵢ)(∂g/∂qⁱ) (Einstein sum convention; all indices lowered/raised trivially in canonical coordinates).
- Canonical equations: q̇ⁱ = ∂H/∂pᵢ, ṗᵢ = −∂H/∂qⁱ.
- Generating functions: F₁(q, Q, t), F₂(q, P, t), F₃(p, Q, t), F₄(p, P, t) with the standard Legendre-type relations.
- Hamilton–Jacobi: S(q, α, t) complete integral; ∂S/∂t + H(q, ∂S/∂q, t) = 0.
- Action variables Iᵢ = ∮pᵢdqⁱ (adiabatic invariants); angle variables φᵢ conjugate.
- SI units throughout; Hamiltonian in joules; action in joule·seconds (or units of ℏ where noted for quantization links).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | D01 derives/uses Lagrange & Hamilton equations as tools for particle/rigid-body problems; D01 does NOT develop canonical transformations, Poisson-bracket algebra, action–angle variables, Hamilton–Jacobi, constrained dynamics. D02 owns all of these. D01↔D02 cross-reference both ways; no duplicated derivations of the same results (D01 states results; D02 proves/extends). |
| D03 Mathematical Physics | D02 uses variational calculus, PDE theory, Lie groups, differential geometry as *stated tools* with citations; proofs of existence/uniqueness, Green's functions, general Lie theory → D03. |
| D04 Dimensional Analysis | D02 uses SI units and dimensional consistency; metrological detail → D04. |
| D05 Foundations | Interpretational questions (determinism, ontology of phase space, reduction) → D05; D02 presents physics as practiced. |
| D16 Special Relativity | Relativistic Lagrangian/Hamiltonian mechanics (relativistic particle, field Lagrangians) → D16/D17/D21; D02 treats nonrelativistic classical systems. |
| D17 General Relativity | Hamiltonian formulation of GR, ADM formalism → D17; D02 provides classical canonical machinery only. |
| D20 Quantum Mechanics | Canonical quantization (Poisson→commutator, action–angle quantization, WKB) → D20; D02 supplies classical structures and notes the correspondence. |
| D21 Quantum Field Theory | Field-theoretic Lagrangian/Hamiltonian mechanics, functional derivatives → D21; D02 finite-dimensional systems only. |
| D42 Computational Physics | Variational integrators concept → D02; implementation, error analysis → D42. |
| D49 Nonlinear Dynamics & Chaos | D02 owns canonical perturbation theory, averaging, adiabatic invariants, small-divisor problem *foundations*; KAM theorem, chaos, strange attractors, bifurcations → D49. |
| D31 Astrophysics | D02 owns general perturbation/averaging methods; applications to celestial mechanics (lunar theory, secular perturbations, KAM in celestial mechanics) → D31/D35. |

## 7. Key figures and their canonical contributions (verified)

- **Ancient/early modern:** Maupertuis (least action, 1744/1746), Euler (variational methods, 1744), d'Alembert (1743 principle), Bernoulli family (brachistochrone 1696 — variational problem origin).
- **Lagrange:** *Mécanique Analytique* (1788) — Lagrange equations, generalized coordinates; *Théorie des fonctions analytiques* (1797).
- **Hamilton:** three papers "On a General Method in Dynamics" (Phil. Trans. Roy. Soc. / Trans. Roy. Irish Acad. 1833–1835) — Hamilton's equations, Hamilton's principal function; "Second Essay on a General Method in Dynamics" (1835).
- **Jacobi:** *Vorlesungen über Dynamik* (1866, posthumous lectures) — Hamilton–Jacobi equation, Jacobi–Poisson theorem (constants in involution), canonical transformations.
- **Poisson:** *Traité de Mécanique* (1811) — Poisson brackets; Poisson theorem on involutive functions.
- **Routh:** *A Treatise on the Dynamics of a System of Rigid Bodies* (parts 1860–1877) — Routhian reduction, Routh's criterion (stability → also in D49 context).
- **Ostrogradsky:** 1850 memoir — instability of higher-derivative Lagrangians (Ostrogradsky's theorem).
- **Noether:** *Invariante Variationsprobleme* (1918) — symmetry/conservation correspondence (stated here; full group-theoretic development → D03/D05 context).
- **Dirac:** "Generalized Hamiltonian Dynamics" (Canad. J. Math. 1950) — constraint algorithm; *Lectures on Quantum Mechanics* (1964) for exposition.
- **20th century:** Liouville (1855) — integrability in involution; Arnold, Liouville–Arnold theorem development; Kolmogorov–Arnold–Moser (foundations referenced; KAM → D49); Littlejohn, Brizard, Cary (canonical perturbation reviews); Weinstein, Abraham–Marsden, Marsden–Ratiu (geometric/symplectic formulation); Misner–Thorne–Wheeler for applications in GR (cross-ref D17).

## 8. Landmark evidence / benchmarks

Analytical mechanics is a theoretical framework; its "evidence" is (a) internal mathematical consistency, (b) equivalence with Newtonian mechanics for systems where both apply (verified by thousands of textbook problems), (c) experimental confirmations of its predictions (conservation laws, orbital mechanics, molecular spectra via action–angle quantization → D20), (d) quantum correspondence (Bohr–Sommerfeld quantization → D20). Key benchmark systems developed in the treatise: harmonic oscillator, Kepler problem, rigid body (Euler top, symmetric top), central forces, coupled oscillators, constrained systems (pendulum on moving support, charged particle in magnetic field), integrable Toda lattice (intro).

## 9. Research literature (primary anchors)

Tier-1 primary: Lagrange 1788; Hamilton 1833–35; Jacobi Vorlesungen 1866; Poisson Traité 1811; Ostrogradsky 1850; Noether 1918; Dirac 1950; KAM originals (Kolmogorov 1954; Arnold 1963; Moser 1962) as boundary references; Poincaré Les méthodes nouvelles 1892–99.
Tier-2 texts: Goldstein/Poole/Safko; Landau–Lifshitz Mechanics; Arnold Mathematical Methods of Classical Mechanics; José & Saletan Classical Dynamics; Hand & Finch Analytical Mechanics; Greiner Classical Mechanics; Fasano & Marmi Analytical Mechanics; Whittaker Treatise (historical anchor); Synge & Griffith; Sudarshan & Mukunda; Kibble & Berkshire; Abraham & Marsden Foundations of Mechanics; Marsden & Ratiu Introduction to Mechanics and Symmetry; Gelfand & Fomin Calculus of Variations; Lichtenberg & Lieberman Regular and Chaotic Dynamics; Guckenheimer & Holmes; Drazin Nonlinear Systems; Strogatz Nonlinear Dynamics and Chaos; Hairer–Lubich–Wanner Geometric Numerical Integration; McDuff & Salamon Introduction to Symplectic Topology; Cushman & Bates Global Aspects of Classical Integrable Systems; Mishchenko & Fomenko General Theory of Integration of Hamiltonian Systems; Brizard & Leonard reviews; Cary & Brizard Phys. Rep. 1990 review; Benettin–Galgani–Giorgilli 1985 KAM proof.
Tier-3: NIST CODATA (constants), IAU resolutions, JPL ephemerides (celestial applications cross-ref).

## 10. Known pitfalls to avoid

- **Gauge freedom of Lagrangians:** L and L + dF/dt give same equations; "the Lagrangian" is not unique. Do not present a single "correct" Lagrangian.
- **Primary vs. secondary constraints (Dirac–Bergmann):** do not conflate; first-class vs second-class distinction is essential.
- **Ostrogradsky instability:** higher-derivative Lagrangians generically unstable — often misstated.
- **Legendre transform failures:** singular Lagrangians break naive Hamiltonian formulation; H may not exist.
- **Canonical ≠ any coordinate change:** canonical transformations preserve symplectic form; not all point transformations are canonical.
- **Action–angle variables require integrability:** Liouville–Arnold hypotheses (compact connected level sets, involutive integrals) must be stated.
- **Adiabatic invariants are approximate:** action conservation holds to all orders but not exactly; do not overstate.
- **Small divisors:** denominators ω·k → 0 cause perturbation series divergence; connect to KAM/chaos boundary without developing chaos theory.
- **Nonholonomic constraints:** d'Alembert vs vakonomic mechanics distinction; standard (Chetaev) vs alternative formulations.
- **Canonical perturbation order-of-limits subtleties:** secular vs periodic terms; averaging validity requires separation of timescales.
- **Quantization is not in scope:** do not derive quantum mechanics; note correspondence only.
- **Historical priority:** Lagrange's priority for variational mechanics; Hamilton's reformulation novelty; Jacobi's extensions; Noether's theorem anticipations by earlier workers.

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 75k); hierarchical topic tree per STANDARDS_ADDENDUM S1; audit file `audit/PHYS-D02_AUDIT.md` signed off before COMPLETE status; `00_metadata.json` updated at each installment.
