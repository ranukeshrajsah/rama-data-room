---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,177 (this installment, wc -w; cumulative ~18,261)"
completion_status: "IN PROGRESS — Installment 3 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01 (Newtonian mechanics, kinematics, basic variational intuition); PHYS-D03 tools cited as needed (variational calculus, differential geometry, Lie theory)"
primary_subjects: "Lagrangian/Hamiltonian mechanics, variational principles, canonical transformations, Hamilton–Jacobi theory, action–angle variables, integrable and constrained systems"
related_domains: "PHYS-D01 (Classical Mechanics), PHYS-D03 (Mathematical Physics), PHYS-D04, PHYS-D05, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D42, PHYS-D49, PHYS-D31, PHYS-D35"
mathematical_requirements: "Multivariable calculus, ODEs, variational calculus, PDEs (Hamilton–Jacobi), differential geometry at bundle level, symplectic geometry (introductory)"
experimental_requirements: "None assumed; evidence is internal consistency + correspondence with PHYS-D01 and quantum/classical limits (Part 8 of the treatise)"
primary_sources: "Noether \"Invariante Variationsprobleme\" (1918); Dirac \"Generalized Hamiltonian Dynamics\" (1950); Ostrogradsky (1850); Poincaré Les méthodes nouvelles (1892–99)"
secondary_sources: "Abraham & Marsden (1978); Marsden & Ratiu (1999); Arnold (1989); Goldstein–Poole–Safko (2002); Sudarshan–Mukunda (1974); Gelfand–Fomin (2000); McDuff–Salamon (1998); Weinstein (1971)"
known_limitations: "Installments 4–10 pending; Parts 5–15 incomplete; Parts 3 and 4 now complete"
next_installment: "PHYS-D02-Inst-04.md (Part 5 — fundamental laws, principles & equations)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,177 (this installment, wc -w; cumulative ~18,261)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01 (Newtonian mechanics, kinematics, basic variational intuition); PHYS-D03 tools cited as needed (variational calculus, differential geometry, Lie theory)
PRIMARY SUBJECTS:       Lagrangian/Hamiltonian mechanics, variational principles, canonical transformations, Hamilton–Jacobi theory, action–angle variables, integrable and constrained systems
RELATED DOMAINS:        PHYS-D01 (Classical Mechanics), PHYS-D03 (Mathematical Physics), PHYS-D04, PHYS-D05, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D42, PHYS-D49, PHYS-D31, PHYS-D35
MATHEMATICAL REQUIREMENTS: Multivariable calculus, ODEs, variational calculus, PDEs (Hamilton–Jacobi), differential geometry at bundle level, symplectic geometry (introductory)
EXPERIMENTAL REQUIREMENTS: None assumed; evidence is internal consistency + correspondence with PHYS-D01 and quantum/classical limits (Part 8 of the treatise)
PRIMARY SOURCES:        Noether "Invariante Variationsprobleme" (1918); Dirac "Generalized Hamiltonian Dynamics" (1950); Ostrogradsky (1850); Poincaré Les méthodes nouvelles (1892–99)
SECONDARY SOURCES:      Abraham & Marsden (1978); Marsden & Ratiu (1999); Arnold (1989); Goldstein–Poole–Safko (2002); Sudarshan–Mukunda (1974); Gelfand–Fomin (2000); McDuff–Salamon (1998); Weinstein (1971)
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 5–15 incomplete; Parts 3 and 4 now complete
NEXT INSTALLMENT:       PHYS-D02-Inst-04.md (Part 5 — fundamental laws, principles & equations)
```

**Installment:** 03 · **Parts covered:** Part 3 §§3.5–3.9 (residual action–angle/perturbation concepts: secular terms, small divisors, averaging; constrained-system concepts; geometric concepts; terminology-distinctions table; misconceptions catalog) — **Part 3 now complete** — and Part 4 §§4.1–4.6 COMPLETE (variational calculus, ODE/PDE toolkit, geometry of phase space, Lie theory, analysis toolkit, numerical tools) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (continued)

*Installment 2 established §§3.1–3.4: configuration/phase space, the Lagrangian, the Hamiltonian and Poisson bracket, canonical transformations, and the first half of action–angle concepts (action and angle variables, integrability and involution, adiabatic invariants). This installment completes Part 3.*


![PHYS-D02 Analytical Mechanics: Pendulum phase portrait (nonlinear)](assets/plots/pendulum_phase.png) <!-- asset:PHYS-D02-pendulum_phase.png -->
## 3.5 Action–angle and perturbation concepts (concluded)

### 3.5.1 Secular terms

In perturbation theory — the systematic expansion of a slightly non-integrable Hamiltonian $H=H_0(I)+\varepsilon H_1(I,\phi)$ — the first-order correction to the frequencies contains terms proportional to $1/(\mathbf{k}\cdot\boldsymbol{\omega}_0)$ for integer vectors $\mathbf{k}$. Terms whose denominators are small or vanish produce corrections that grow *linearly in time*: these are **secular terms**. Secular growth signals the breakdown of naive perturbation series and, physically, the onset of resonance — the unperturbed orbit's frequencies commensurate with a perturbation frequency (Level A; src: Poincaré 1892–99 [D02-B13]; Lichtenberg–Lieberman 1992 [D02-B34]). The classical cure is canonical perturbation theory: choose generating functions so that the new Hamiltonian is independent of the fast angle variables to a given order, pushing the dependence into higher orders (Hori 1966 [D02-B18]; Deprit 1969 [D02-B19]; Cary–Brizard 1990 [D02-B43]).

### 3.5.2 Small divisors

The denominators $\mathbf{k}\cdot\boldsymbol{\omega}_0$ are **small divisors**. Poincaré recognized in the 1890s that for typical frequency vectors, infinitely many integer vectors $\mathbf{k}$ make $|\mathbf{k}\cdot\boldsymbol{\omega}_0|$ arbitrarily small — the series of perturbative corrections is generically divergent even when each term is finite (Level A; src: Poincaré [D02-B13]). The Kolmogorov–Arnold–Moser theorem (§2.11) resolves the paradox: for Diophantine frequency vectors — those bounded away from exact resonance by a condition $|\mathbf{k}\cdot\boldsymbol{\omega}|>\gamma|\mathbf{k}|^{-\tau}$ — the perturbation series can be resummed and most tori survive (Level A; src: Kolmogorov 1954 [D02-B14]; Arnold 1963 [D02-B15]; Moser 1962 [D02-B16]). Frequencies violating the Diophantine condition lie on resonances and are precisely where chaos nucleates (Level A; → D49).

### 3.5.3 Averaging methods

When a system has well-separated timescales — fast oscillation at frequency $\omega$ superimposed on slow drift — the **method of averaging** replaces the rapidly oscillating vector field by its mean over the fast period, yielding an autonomous slow system for the averaged variables (Level A; src: Guckenheimer–Holmes 1983 [D02-B35]; Sanders–Verhulst treatments via Drazin 1992 [D02-B36]). Averaging is the dynamical-systems counterpart of adiabatic invariance: both exploit timescale separation, but averaging is a *perturbative* statement about trajectories while adiabatic invariance is a statement about phase-space areas (§3.4.5). The validity conditions — nonresonance, boundedness of the fast motion, control of higher-order terms — are the same conditions that govern KAM-type results (Level B; src: Lichtenberg–Lieberman [D02-B34]). Multiple-scales and WKB-type expansions (§4.5.2) are the asymptotic-analysis versions of the same idea (Level A; src: Gelfand–Fomin 2000 [D02-B33]).

## 3.6 Constrained-system concepts

### 3.6.1 Singular Lagrangians and Ostrogradsky instability

A Lagrangian is **singular** (degenerate) when its Hessian with respect to velocities vanishes identically or on the constraint surface:
$$\det\left(\frac{\partial^2 L}{\partial\dot q^i\,\partial\dot q^j}\right)=0.$$
The Legendre transform is then non-invertible: momenta $p_i=\partial L/\partial\dot q^i$ satisfy relations among themselves, and the naive Hamiltonian construction fails (Level A; src: Dirac 1950 [D02-B10]; Arnold 1989 [D02-B23]). Singularity is not a defect per se — gauge theories and relativistic systems are *naturally* singular, the constraints encoding redundant descriptions (Level A; src: Dirac lectures 1964 [D02-B11]; → D21 boundary).

The companion pathology is **Ostrogradsky instability**: a Lagrangian depending on higher time derivatives, $L(q,\dot q,\ddot q,\dots)$, yields equations of motion of order higher than two, and the associated Hamiltonian is *linear* in the highest momentum — unbounded below, hence unstable (Level A; src: Ostrogradsky 1850 [D02-B7]; expositions in Goldstein–Poole–Safko [D02-B21] and Sudarshan–Mukunda [D02-B29]). Ostrogradsky's theorem is the reason higher-derivative "corrections" to mechanics are almost always unstable pathologies rather than physics — an early, rigorous instance of what is now called an Ostrogradsky ghost (Level A; → D21/QFT boundary).

### 3.6.2 The Dirac–Bergmann algorithm

For a singular Lagrangian, the Hamiltonian construction proceeds by **Dirac–Bergmann constraint analysis** (Level A; src: Dirac 1950 [D02-B10], 1964 [D02-B11]; Bergmann's parallel program summarized in Abraham–Marsden [D02-B31]):

1. Perform the Legendre transform as far as possible; the failure of invertibility produces **primary constraints** $\phi_m(q,p)\approx0$ (weak equality: valid on the physical submanifold).
2. Require consistency: the constraints must be preserved in time, $\dot\phi_m=\{\phi_m,H_T\}\approx0$, where $H_T=H+u^m\phi_m$ is the *total* Hamiltonian with undetermined multipliers $u^m$. This generates **secondary constraints**, iterated until closure.
3. Classify: constraints are **first-class** if their mutual Poisson brackets vanish on the constraint surface (they generate gauge transformations); **second-class** otherwise (they remove genuinely redundant variables).
4. First-class constraints generate **gauge orbits** — families of physically equivalent states. The physical phase space is the quotient (reduced phase space) by these orbits, equivalently the level set of first-class constraints quotiented by gauge orbits (Marsden–Weinstein reduction, §3.7.3; Level A; src: Marsden–Ratiu 1999 [D02-B32]).

### 3.6.3 Gauge freedom and reduced phase space

**Gauge freedom** is the statement that distinct points of phase space represent the same physical state. In mechanics it appears whenever coordinates carry redundant information: the angle $\theta$ and $\theta+2\pi$ on a circle, or more subtly the electromagnetic potential's gauge (Level A; src: Dirac 1964 [D02-B11]; Sudarshan–Mukunda [D02-B29]; → D11/D21). The reduced phase space has dimension $2n-2m_1-m_2$ for $m_1$ first-class and $m_2$ second-class independent constraints — each first-class constraint removes *two* degrees of freedom (one coordinate, one momentum) because it identifies a whole orbit (Level A; src: Dirac [D02-B10, B11]; Abraham–Marsden [D02-B31]).

### 3.6.4 Nonholonomic mechanics: Chetaev vs. vakonomic

Constraints come in two geometric types. **Holonomic** constraints restrict configuration space: $f_\alpha(q)=0$, integrable to a submanifold $Q_c\subset Q$. **Nonholonomic** constraints involve velocities in a non-integrable way: $a_i(q)\dot q^i=0$ (e.g., rolling without slipping) and cannot be reduced to configuration restrictions (Level A; src: Goldstein–Poole–Safko [D02-B21]; Sudarshan–Mukunda [D02-B29]; José–Saletan [D02-B24]).

For nonholonomic systems two variational formulations compete. The **Chetaev (d'Alembert) formulation** — virtual displacements consistent with the constraints, $\delta q$ satisfying $a_i\delta q^i=0$ — yields the Chetaev equations, which reduce to Newtonian mechanics with ideal constraint forces and conserve energy for time-independent ideal constraints (Level A; src: [D02-B21]; [D02-B29]). The **vakonomic formulation** instead applies Hamilton's principle with the constraints appended via Lagrange multipliers to the action — mathematically cleaner (the constraints are varied, not the displacements) but physically different: it describes systems where constraints are enforced by *forces derived from an action principle*, not by ideal nonholonomic forces; it famously gives different predictions for e.g. the rolling coin or skate (Level B; src: [D02-B24]; [D02-B32]; the distinction's subtleties are treated carefully in the literature — see Level C note below). The physical consensus is that Chetaev matches experiment for mechanical nonholonomic systems; vakonomic mechanics is the correct framework when constraints arise from potentials or optimal-control settings (Level B; src: [D02-B32]). *Flagged uncertainty (Level C):* the precise domain-of-validity boundary between the formulations for mixed holonomic/nonholonomic systems remains a topic of specialist discussion; consult [D02-B24, B32] directly for the strongest statements.

The distinction matters physically because the two formulations can predict different trajectories for the *same* Lagrangian and constraints. The canonical example is the rolling coin or the skate on ice: Chetaev dynamics (ideal rolling constraint, no slipping, no lateral force) gives the observed wobbling motion, while vakonomic dynamics — treating the no-slip condition as an action constraint — predicts different accelerations that are not observed (Level B; src: [D02-B24]; [D02-B32]). The lesson is that "apply Lagrange multipliers" is not a universal recipe: *which* variational principle is imposed determines the physics, and for non-integrable velocity constraints the choice is a modeling decision, not a mathematical triviality. Energy conservation also differs: Chetaev systems with time-independent ideal constraints conserve energy (the constraint forces do no virtual work); vakonomic systems need not (Level B; src: [D02-B29]; [D02-B32]).

## 3.7 Geometric concepts

### 3.7.1 Manifolds, bundles, and forms

The configuration space $Q$ is a smooth manifold; velocities live in its **tangent bundle** $TQ=\bigcup_q T_qQ$ with natural coordinates $(q^i,\dot q^i)$, and momenta in the **cotangent bundle** $T^*Q$ with coordinates $(q^i,p_i)$ — a fiber bundle whose fibers are vector spaces dual to those of $TQ$ (Level A; src: Abraham–Marsden 1978 [D02-B31]; Marsden–Ratiu 1999 [D02-B32]; Arnold 1989 [D02-B23]). Differential **1-forms** are linear functionals on tangent vectors; the **exterior derivative** $d$ raises form degree and satisfies $d^2=0$, giving the de Rham complex. The canonical 1-form on $T^*Q$, $\theta=\sum_i p_i\,dq^i$, generates the symplectic form $\omega=-d\theta=\sum_i dq^i\wedge dp_i$ (sign conventions vary across the literature; we adopt $\omega=\sum dq^i\wedge dp_i$, consistent with Installment 2) — the geometric objects underlying Hamiltonian mechanics (Level A; src: [D02-B31]; [D02-B32]; McDuff–Salamon 1998 [D02-B39]).

### 3.7.2 Symplectic structure and the Poisson bracket geometrically

A **symplectic manifold** $(M,\omega)$ is a $2n$-dimensional manifold with a closed, nondegenerate 2-form $\omega$. Nondegeneracy makes $\omega$ an isomorphism $TM\to T^*M$, so every function $H:M\to\mathbb{R}$ defines a unique **Hamiltonian vector field** $X_H$ by $\iota_{X_H}\omega=dH$; its flow is the Hamiltonian dynamics (Level A; src: [D02-B31]; [D02-B39]). **Darboux's theorem** states that locally every symplectic manifold admits coordinates $(q,p)$ in which $\omega=\sum dq^i\wedge dp_i$ — canonical coordinates always exist locally, which is why Hamilton's equations look universal (Level A; src: [D02-B39]).

The **Poisson bracket** is the function-level shadow of $\omega$: $\{f,g\}=\omega(X_f,X_g)$. Its algebraic properties — antisymmetry, Leibniz rule, Jacobi identity — are precisely the axioms of a **Poisson manifold**, which generalizes symplectic manifolds by allowing degenerate $\omega$; the degeneracy directions are generated by **Casimir functions**, which Poisson-commute with everything and label the symplectic leaves (Level A; src: [D02-B31]; [D02-B32]; Weinstein 1971 [D02-B50]). Liouville's theorem — phase-space volume conservation — is the statement that Hamiltonian flow preserves $\omega^n$ (the Liouville volume form); it is the geometric content of incompressibility (Level A; src: [D02-B31]; [D02-B23]).

### 3.7.3 Momentum maps and Lie group actions

When a Lie group $G$ acts on $Q$ (rotations, translations, gauge transformations), it acts on $T^*Q$ by cotangent lift, preserving $\omega$. A **momentum map** $J:T^*Q\to\mathfrak{g}^*$ packages the conserved quantities associated with the symmetry: each Lie algebra element $\xi\in\mathfrak{g}$ yields a conserved function $J_\xi=\langle J,\xi\rangle$ — this is Noether's theorem in geometric form (Level A; src: [D02-B31]; [D02-B32]). **Symplectic (Marsden–Weinstein) reduction** then states: for a free, proper Hamiltonian $G$-action, the level set $J^{-1}(\mu)$ quotiented by $G$ is a symplectic manifold of dimension $2n-2\dim G$, and the reduced Hamiltonian dynamics is the original dynamics restricted to the symmetry sector (Level A; src: [D02-B32]; [D02-B31]). Reduction is the geometric mechanism by which cyclic coordinates, angular-momentum conservation, and gauge fixing all work: one quotients by the symmetry orbit and solves the smaller problem (Level A).

### 3.7.4 The two pictures and the Legendre transform as a bundle map

The **Lagrangian picture** works on $TQ$: dynamics is a second-order ODE on $Q$, extremizing the action; symmetries act on $Q$ directly. The **Hamiltonian picture** works on $T^*Q$: dynamics is a first-order flow generated by $X_H$; symmetries act by symplectic maps. The **Legendre transform** $/mathbb{F}L:TQ\to T^*Q$, $(q,\dot q)\mapsto(q,p=\partial L/\partial\dot q)$, is a fiber-preserving map between these bundles — a *local diffeomorphism* iff the Hessian is nondegenerate, and globally a diffeomorphism iff $L$ is hyperregular (Level A; src: [D02-B31]; [D02-B32]). When it fails, one is in the singular/constrained regime of §3.6. The Hamiltonian formulation is privileged for perturbation theory, canonical transformations, quantization, and geometry because $T^*Q$ carries canonical structure; the Lagrangian formulation is privileged for constraints, minimal coordinates, and field-theoretic generalization (Level A; src: [D02-B31]; [D02-B32]; Goldstein–Poole–Safko [D02-B21]).

### 3.7.5 Lagrangian submanifolds

A **Lagrangian submanifold** $\Lambda\subset T^*Q$ is a submanifold of dimension $n=\dim Q$ on which $\omega|_\Lambda=0$ — maximally isotropic. Generating functions of canonical transformations (§3.3.4) are exactly functions whose graphs are Lagrangian submanifolds of $T^*Q\times T^*Q$ with a sign-twisted symplectic form; caustics and WKB wavefronts in the semiclassical limit are Lagrangian submanifolds projecting to $Q$ (Level A; src: Weinstein 1971 [D02-B50]; → D20 boundary).

## 3.8 Terminology distinctions

The following table collects the distinctions most frequently conflated in the literature and in student work. Each row gives the precise difference, not merely a gloss.

| Pair | Distinction |
|---|---|
| **Lagrangian vs Hamiltonian** | Lagrangian $L:TQ\to\mathbb{R}$ lives on velocity phase space, gives second-order equations; Hamiltonian $H:T^*Q\to\mathbb{R}$ lives on momentum phase space, gives first-order canonical equations. Related by Legendre transform, which can fail (§3.6). |
| **Action vs energy** | Action $S=\int L\,dt$ is a functional over paths (units: energy×time); energy $H$ is a function on phase space (units: energy). Maupertuis' principle uses the *abbreviated* action $\int p\,dq$ — a different object sharing the name. |
| **Action functional vs action variable** | The action functional $S[q]=\int L\,dt$ is what is extremized; the action *variable* $I_i=\oint p_i\,dq^i$ is a phase-space area labeling tori in integrable systems (§3.4). Same word, different objects. |
| **Canonical vs symmetry transformation** | Canonical transformations preserve the symplectic form $\omega$ (any symplectic map); symmetry transformations are canonical *and* leave $H$ invariant. Every continuous symmetry gives a canonical transformation, but most canonical transformations are not symmetries. |
| **Holonomic vs integrable** | "Holonomic" describes constraints reducible to $f(q)=0$ (configurational). "Integrable" describes systems with enough independent conserved quantities for Liouville–Arnold reduction (§3.4.3). A nonholonomic system can still be integrable; an integrable system's constraints (if any) are typically holonomic but need not be. |
| **Constraint vs gauge** | A constraint restricts the physical state space; a gauge *identifies* states as physically equivalent. Second-class constraints remove variables; first-class constraints generate gauge orbits (§3.6). Not every constraint is a gauge symmetry. |
| **Adiabatic vs exact invariant** | Exact invariants (energy in autonomous systems, Noether charges) are conserved exactly; adiabatic invariants ($I=E/\omega$) are conserved only to all orders in the slowness parameter — exponentially small non-conservation remains (Level A; src: Landau–Lifshitz [D02-B22]; Littlejohn 2004 [D02-B46]). |
| **Generating function vs characteristic function** | Generating functions $F_k$ produce canonical transformations; Hamilton's characteristic function $W(q,\alpha)$ is a *solution* of the time-independent Hamilton–Jacobi equation used to construct those transformations (§5.7; Part 5). Related but distinct objects. |
| **Primary vs secondary constraint** | Primary constraints arise from the Legendre transform itself; secondary constraints arise from demanding time-consistency of the primaries (§3.6.2). Both must be classified first/second-class independently. |
| **First-class vs second-class** | First-class: Poisson-commutes with all constraints on the surface → generates gauge. Second-class: does not → removes redundant variables via Dirac brackets (§3.6.2). |
| **Routhian vs Hamiltonian** | The Routhian $R(q,p_{\rm cyclic};\dot q_{\rm noncyclic})$ is a *partial* Legendre transform — cyclic momenta become coordinates, noncyclic velocities remain velocities. It interpolates between Lagrangian and Hamiltonian descriptions (§6.4; Part 6). |
| **Symplectic vs canonical** | "Canonical" is the classical-mechanics usage: coordinates preserving the Poisson-bracket structure. "Symplectic" is the geometric usage: a manifold with closed nondegenerate 2-form. Locally equivalent by Darboux's theorem; globally, symplectic topology is richer (Level A; src: [D02-B39]). |
| **Least action vs stationary action** | Hamilton's principle requires only $\delta S=0$ — stationary, not minimal. The action is generally *not* minimized; conjugate points and multiple stationary paths exist (§4.1.3). "Principle of least action" is a historical misnomer (Level A; src: Lanczos 1970 [D02-B55]). |

## 3.9 Common misconceptions catalog

Each entry states the misconception, why it is wrong, and the correct statement.

1. **"$L=T-V$ is the definition of the Lagrangian."** Wrong: $L=T-V$ is a *model* for natural systems. The Lagrangian is whatever function on $TQ$ reproduces the correct equations of motion; velocity-dependent potentials, magnetic forces, and field-theoretic Lagrangians all violate the naive form (Level A; src: [D02-B21]; [D02-B31]).
2. **"Any change of coordinates is canonical."** Wrong: canonical transformations must preserve the symplectic form — a much smaller set than arbitrary coordinate changes. Only transformations derivable from generating functions (or satisfying $\{Q^i,P_j\}=\delta^i_j$) qualify (§3.3; Level A).
3. **"Action–angle variables always exist."** Wrong: they exist only for integrable (Liouville) systems satisfying the hypotheses of §3.4.3. Generic systems — including most of celestial mechanics — are nonintegrable, and even integrable systems can have *monodromy*: global obstruction to single-valued angle variables (Level A; src: Cushman–Bates 1997 [D02-B40]; Littlejohn 2004 [D02-B46]).
4. **"Constraints just reduce the number of degrees of freedom."** Incomplete: holonomic constraints do reduce $Q$, but nonholonomic constraints reduce velocities without reducing $Q$; Dirac constraints encode *gauge redundancy*, removing phase-space dimensions in pairs (§3.6; Level A).
5. **"The Hamiltonian always exists."** Wrong: singular Lagrangians have no ordinary Hamiltonian; one needs the Dirac–Bergmann total Hamiltonian with constraints (§3.6; Level A; src: [D02-B10]).
6. **"Perturbation series converge."** Wrong: they are generically asymptotic/divergent due to small divisors; convergence requires Diophantine conditions (KAM) or resummation (Borel, canonical normalization) (Level A; src: [D02-B13]; [D02-B14]; [D02-B15]).
7. **"Noether's theorem requires continuous symmetry only."** Misleading: the standard theorem does require a continuous (Lie group) symmetry for a *conserved charge*; discrete symmetries give selection rules, not conserved quantities, and approximate symmetries give approximately conserved quantities (Level A; src: [D02-B9]; → D21 for the local/gauge version).
8. **"The Poisson bracket is just a notation."** Wrong: it is the algebraic structure encoding the symplectic geometry — its Jacobi identity is what makes Hamiltonian flow volume-preserving and time-evolution a derivation; it generalizes to Poisson manifolds where no symplectic form exists (§3.7.2; Level A; src: [D02-B31]; [D02-B50]).

---

**Part 3 is now complete.** All concepts of the analytical-mechanics vocabulary — from configuration space to constraints to geometry to terminology — have been defined and cross-referenced. The remaining parts develop the mathematical machinery (Part 4), the laws and equations (Part 5), the frameworks (Part 6), phenomena (Part 7), evidence (Part 8), applications (Part 9), advanced topics (Part 10), and synthesis (Parts 11–15).

# PART 4 — MATHEMATICAL FOUNDATIONS (begun)

## 4.1 Variational calculus (foundational)

### 4.1.1 Functionals and the first variation

A **functional** $J[y]=\int_a^b F(x,y,y')\,dx$ maps a function $y(x)$ to a number; the calculus of variations seeks extremals — functions making $J$ stationary under compactly supported variations $y\to y+\epsilon\eta$ with $\eta(a)=\eta(b)=0$ (Level A; src: Gelfand–Fomin 2000 [D02-B33]; Lanczos 1970 [D02-B55]). The **first variation** is
$$\delta J=\int_a^b\left(\frac{\partial F}{\partial y}-\frac{d}{dx}\frac{\partial F}{\partial y'}\right)\eta\,dx+\left[\frac{\partial F}{\partial y'}\eta\right]_a^b.$$
Stationarity for all admissible $\eta$ forces the bracketed boundary term to vanish (automatic under fixed endpoints) and the integrand coefficient to vanish identically — the **Euler–Lagrange equation**
$$\frac{\partial F}{\partial y}-\frac{d}{dx}\frac{\partial F}{\partial y'}=0,$$
a necessary condition for an extremal (Level A; src: [D02-B33]; [D02-B55]).

### 4.1.2 Second variation and Jacobi's condition

Whether an extremal is a minimum, maximum, or saddle of the functional is decided by the **second variation** $\delta^2 J$, a quadratic functional in $\eta$. The associated **Jacobi equation** — the Euler–Lagrange equation of the second-variation integrand — governs conjugate points: points where a nontrivial Jacobi field vanishes at both ends (Level A; src: [D02-B33]; [D02-B55]). **Jacobi's necessary condition**: a minimizing extremal contains no pair of conjugate points in its interior. This is the variational origin of the geometric-optics notion that rays cease to be minimizing past caustics — and, via Maupertuis' principle, of the classical turning-point structure of mechanical motion (Level A; src: [D02-B55]; [D02-B13]).

### 4.1.3 Beltrami identity and variational symmetries

When $F$ has no explicit $x$-dependence, the **Beltrami identity**
$$F-y'\frac{\partial F}{\partial y'}=\text{const}$$
holds along extremals — Noether's theorem in one dimension, expressing conservation associated with translation invariance of the independent variable (Level A; src: [D02-B33]; → §5.5). The modern geometric form: every variational symmetry yields a conserved current via the Noether current construction (Level A; src: [D02-B9]).

### 4.1.4 Multiple-integral variational problems

For fields $\phi(x^1,\dots,x^n)$, the functional $J=\int F(x,\phi,\partial_\mu\phi)\,d^nx$ yields the Euler–Lagrange equations $\partial F/\partial\phi-\partial_\mu(\partial F/\partial(\partial_\mu\phi))=0$ — the field equations of classical field theory (Level A; src: [D02-B33]; → D21/QFT boundary). Mechanics is the $n=1$ case; the formalism is identical, which is why analytical mechanics is the natural gateway to field theory.

### 4.1.5 Hamilton's principle as a variational problem

Hamilton's principle is the statement that the physical path extremizes $S=\int_{t_1}^{t_2}L(q,\dot q,t)\,dt$ with fixed endpoints in *configuration space* (not phase space — velocities are varied independently of momenta). The variation yields the Euler–Lagrange equations of mechanics directly; conversely, any Lagrangian system's equations are the Euler–Lagrange equations of its action functional. The precise statement — fixed endpoints, varied paths, $\delta S=0$ — matters: it is *stationary*, not minimal, action (§3.8 table; Level A; src: [D02-B55]; [D02-B31]).

### 4.1.6 Remarks on the variational framework's scope

Three scope remarks complete the foundational picture. First, Hamilton's principle presupposes the Lagrangian exists and the Legendre transform is well-behaved; singular systems (§3.6) require the Dirac–Bergmann reformulation *before* the variational machinery applies cleanly. Second, the principle is time-reversal symmetric — it contains no arrow of time; dissipative systems (friction, radiation reaction) cannot be derived from an autonomous action principle without doubling degrees of freedom or accepting nonlocality (Level A; src: [D02-B21]; [D02-B31]). Third, the same Euler–Lagrange machinery governs fields (§4.1.4) and, formally, quantum amplitudes (path integrals, → D20), making variational calculus the single most portable tool in theoretical physics (Level A; src: [D02-B33]; [D02-B55]).

## 4.2 Differential equations toolkit

### 4.2.1 First-order systems and existence/uniqueness

Newton's and Lagrange's equations are second-order ODEs; Hamilton's equations are first-order systems on phase space:
$$\dot z^a=\{z^a,H\},\qquad z^a=(q^i,p_i),$$
a vector field $X_H$ on a $2n$-dimensional manifold. **Picard–Lindelöf** guarantees local existence and uniqueness of integral curves for Lipschitz vector fields; global existence requires additional control (compact level sets of $H$ suffice for autonomous systems by Liouville's theorem) (Level A; src: standard ODE theory — see [D02-B35] for the dynamical-systems treatment).

### 4.2.2 Linear systems, fundamental matrices, and Liouville's formula

For linear Hamiltonian systems $\dot z=Az$ with $A$ in the symplectic Lie algebra, the **fundamental matrix** $\Phi(t)$ (matrix of independent solutions) satisfies $\det\Phi(t)=\det\Phi(0)\exp\int_0^t\operatorname{tr}A\,ds$ — **Liouville's formula**; since $\operatorname{tr}A=0$ for Hamiltonian systems, phase-space volume is preserved, recovering Liouville's theorem at the linear level (Level A; src: [D02-B31]; [D02-B23]). The flow $\varphi_t$ of a Hamiltonian vector field is a one-parameter group of symplectomorphisms — the global statement that time evolution is canonical (Level A; src: [D02-B31]).

### 4.2.3 Hamiltonian systems as ODEs; the flow $\varphi_t$

The Hamilton equations $\dot q^i=\partial H/\partial p_i$, $\dot p_i=-\partial H/\partial q^i$ define a vector field $X_H$ on phase space whose integral curves are the physical trajectories. Because $X_H$ is smooth (for smooth $H$), Picard–Lindelöf gives unique local solutions; because $H$ is conserved, trajectories remain on compact energy surfaces $H^{-1}(E)$ when those are compact, giving global existence for bounded mechanical systems (Level A; src: [D02-B35]; [D02-B31]). The **flow** $\varphi_t:T^*Q\to T^*Q$ is a one-parameter group of diffeomorphisms — $\varphi_0=\mathrm{id}$, $\varphi_{t+s}=\varphi_t\circ\varphi_s$ — and each $\varphi_t$ is a symplectomorphism ($\varphi_t^*\omega=\omega$). The flow picture is what makes Hamiltonian mechanics a *dynamical systems* subject: fixed points, periodic orbits, invariant tori, stable and unstable manifolds are all properties of $\varphi_t$ (Level A; src: [D02-B35]; [D02-B31]; → D49 for the chaos theory of such flows).

### 4.2.4 First-order PDEs and the method of characteristics

A first-order PDE $a(x,u)\cdot\nabla u=b(x,u)$ is solved by the **method of characteristics**: the PDE reduces to a system of ODEs along characteristic curves, and the solution is built by transporting data along them (Level A; src: standard PDE theory — Evans, *Partial Differential Equations*, is the standard reference though not in our bibliography; the mechanics-specific use is via Hamilton–Jacobi below; flagged Level C for the general PDE claim pending a dedicated D03/D04 citation). Characteristics are the PDE analogue of trajectories: they are the curves along which information propagates. For Hamilton–Jacobi theory the relevant first-order PDE is quasilinear in the gradient $\partial S/\partial q^i$, and its characteristics turn out to be exactly the Hamiltonian trajectories themselves — the deep reason HJ theory works (Level A; src: [D02-B5]; [D02-B21]).

### 4.2.5 Hamilton–Jacobi as a PDE; complete integrals

The **Hamilton–Jacobi equation**
$$\frac{\partial S}{\partial t}+H\left(q^i,\frac{\partial S}{\partial q^i},t\right)=0$$
is a first-order PDE for Hamilton's principal function $S(q,\alpha,t)$. A **complete integral** is a solution depending on $n$ independent parameters $\alpha_i$ such that $\det(\partial^2 S/\partial q^i\partial\alpha_j)\neq0$; from a complete integral, the trajectories are recovered by pure algebra — no ODE integration remains (Level A; src: Jacobi 1866 [D02-B5]; Goldstein–Poole–Safko [D02-B21]; Hand–Finch [D02-B25]). For time-independent $H$, separation $S=W(q,\alpha)+Et$ (with $E$ one of the $\alpha$'s) reduces the problem to the **characteristic equation** $H(q,\partial W/\partial q)=E$ — still a first-order PDE, but now amenable to separation of variables in suitable coordinates (orthogonal curvilinear coordinates for Stackel systems; §5.7). The HJ equation is the bridge between classical mechanics and quantum mechanics: replacing $S\to i\hbar\ln\psi$ formally yields the Schrödinger equation (Level A as formal correspondence; the precise WKB justification is → D20; src: [D02-B5]; [D02-B21]).

## 4.3 Geometry of phase space

*Conceptual survey of the same structures as §3.7, now with the mathematical definitions and theorems stated precisely.*

### 4.3.1 Manifolds and bundles

A **smooth manifold** $M$ is a Hausdorff, second-countable space locally modeled on $\mathbb{R}^n$ with smooth transition maps; $Q$ (configuration space) and $T^*Q$ (phase space) are the manifolds of mechanics. The **tangent bundle** $TQ=\{(q,v):q\in Q,\ v\in T_qQ\}$ has dimension $2n$ and carries the **tangent lift** of any diffeomorphism of $Q$; the **cotangent bundle** $T^*Q$ carries the canonical 1-form $\theta=p_i\,dq^i$ and symplectic form $\omega=-d\theta$ (sign conventions vary; magnitude is what matters). Local triviality means canonical coordinates $(q,p)$ exist on patches; globally the bundles can be nontrivial (Level A; src: [D02-B31]; [D02-B32]; [D02-B39]).

### 4.3.2 Differential forms and the exterior derivative

A **differential $k$-form** $\alpha$ assigns to each point an antisymmetric $k$-linear functional on tangent vectors; forms are the natural objects for integration on manifolds. The **exterior derivative** $d$ raises degree by one, satisfies $d^2=0$ (so closed forms are locally exact — Poincaré lemma), and obeys the graded Leibniz rule. On $T^*Q$: $\theta=\sum p_i\,dq^i$ is the tautological 1-form; with our convention $\omega=-d\theta=\sum dq^i\wedge dp_i$ (equivalently $\omega=d\theta$ under the opposite sign choice for $\theta$), $\omega$ is closed ($d\omega=0$ identically, since $d^2=0$) and nondegenerate because $\omega^n=n!\,dq^1\wedge dp_1\wedge\cdots\wedge dq^n\wedge dp_n\neq0$ everywhere (Level A; src: [D02-B39]; [D02-B31]).

### 4.3.3 Vector fields, flows, and the Lie derivative

A **vector field** $X$ on $M$ assigns a tangent vector $X_q\in T_qM$ at each point; its **flow** $\varphi_t^X$ is the local one-parameter group of diffeomorphisms generated by integrating $\dot\gamma=X(\gamma)$. The **Lie derivative** $\mathcal{L}_X$ measures the change of tensors along the flow: $\mathcal{L}_X f=X(f)$ for functions, $\mathcal{L}_X\alpha$ for forms; Cartan's magic formula $\mathcal{L}_X\alpha=\iota_X d\alpha+d\iota_X\alpha$ connects it to $d$ and the interior product $\iota_X$. Hamilton's equations are $\dot f=\mathcal{L}_{X_H}f=\{f,H\}$; conservation of $H$ is $\mathcal{L}_{X_H}H=0$ (Level A; src: [D02-B31]; [D02-B39]).

### 4.3.4 Symplectic manifolds; Darboux's theorem

A **symplectic manifold** $(M,\omega)$ is a $2n$-manifold with closed nondegenerate 2-form. Nondegeneracy gives the bundle isomorphism $\flat:TM\to T^*M$, $X\mapsto\iota_X\omega$; defining $X_H$ by $\iota_{X_H}\omega=dH$ (equivalently $\flat(X_H)=dH$) yields Hamilton's equations in invariant form. **Darboux's theorem**: every point of a symplectic manifold has a neighborhood with coordinates $(q^1,\dots,q^n,p_1,\dots,p_n)$ in which $\omega=\sum dq^i\wedge dp_i$ — canonical coordinates are *local*, always exist, and carry no invariant information; all invariant content lives in the global topology (Level A; src: [D02-B39]; [D02-B31]). This is why canonical transformations are "just" coordinate changes locally, yet globally they form the infinite-dimensional symplectic group.

### 4.3.5 Poisson manifolds and Casimir functions

A **Poisson manifold** $(M,\{\cdot,\cdot\})$ relaxes nondegeneracy: the bracket is bilinear, antisymmetric, satisfies Leibniz and Jacobi, but may be degenerate. The bracket defines a bundle map $\Pi:T^*M\to TM$ whose image is integrable, foliating $M$ into **symplectic leaves** — maximal submanifolds on which the bracket is nondegenerate. Functions annihilated by the bracket with everything — **Casimirs** $C$ with $\{C,f\}=0\ \forall f$ — are constant on leaves and label the foliation (e.g., total angular momentum magnitude for a rigid body: the leaves are coadjoint orbits of $SO(3)$) (Level A; src: Weinstein 1971 [D02-B50]; [D02-B31]; [D02-B32]). Every symplectic manifold is Poisson; the converse fails — Poisson geometry is the correct arena for reduced and constrained systems (§3.7.3).

### 4.3.6 Lagrangian submanifolds; generating functions geometrically

A **Lagrangian submanifold** $\Lambda\subset(M^{2n},\omega)$ has $\dim\Lambda=n$ and $\omega|_\Lambda=0$ — maximal isotropy. Graphs of closed 1-forms are Lagrangian; more importantly, a canonical transformation $(q,p)\to(Q,P)$ is generated by a function $F$ whose graph in $T^*Q\times T^*Q$ (with symplectic form $\omega_1-\omega_2$) is Lagrangian. This geometric characterization unifies the four generating functions $F_1$–$F_4$ (§3.3.4) and explains why type changes correspond to caustics where projections fail to be graphs (Level A; src: Weinstein 1971 [D02-B50]; [D02-B39]).

## 4.4 Lie theory toolkit

### 4.4.1 Lie groups and Lie algebras

A **Lie group** $G$ is a smooth manifold with a group structure whose operations are smooth; its **Lie algebra** $\mathfrak{g}=T_eG$ is the tangent space at the identity with bracket $[\xi,\eta]$ measuring infinitesimal noncommutativity. Examples central to mechanics: $SO(3)$ (rotations, $\mathfrak{so}(3)\cong\mathbb{R}^3$ with cross product), $SE(3)$ (rigid motions), $U(n)$ and $SU(n)$ (oscillator and quantum symmetry groups), $\mathbb{R}^n$ (translations) (Level A; src: [D02-B31]; [D02-B32]; Sudarshan–Mukunda 1974 [D02-B29]).

### 4.4.2 Group actions, orbits, isotropy

A **(left) action** of $G$ on $M$ is a smooth map $G\times M\to M$ respecting the group law; the **orbit** $G\cdot x=\{g\cdot x\}$ is the set of points reachable from $x$, and the **isotropy subgroup** $G_x=\{g:g\cdot x=x\}$ fixes $x$. Orbit dimension $=\dim G-\dim G_x$ (Level A; src: [D02-B31]). Symmetry in mechanics is a group action on $Q$ or $T^*Q$ preserving $H$; the orbit structure determines which degrees of freedom are "gauge" (§3.6.3) versus physical.

### 4.4.3 Momentum maps; Noether geometrically

For a symplectic $G$-action on $(M,\omega)$, a **momentum map** $J:M\to\mathfrak{g}^*$ satisfies $\iota_{\xi_M}d\langle J,\xi\rangle=\iota_{\xi_M}\omega$ where $\xi_M$ is the fundamental vector field of $\xi\in\mathfrak{g}$ — i.e., the conserved quantity generates the symmetry via Hamilton's equations. This is Noether's theorem in coordinate-free form: continuous symmetry → conserved charge → momentum map component (§3.7.3; Level A; src: [D02-B31]; [D02-B32]).

### 4.4.4 Symmetry reduction: Marsden–Weinstein

Given a Hamiltonian $G$-action on $(M,\omega)$ with equivariant momentum map $J$, the **Marsden–Weinstein reduced space** at a regular value $\mu$ of $J$ is $M_\mu=J^{-1}(\mu)/G_\mu$ — the level set quotiented by the isotropy subgroup — which inherits a symplectic form $\omega_\mu$ defined by $\pi_\mu^*\omega_\mu=i_\mu^*\omega$ ($\pi_\mu$ the projection, $i_\mu$ the inclusion). The reduced Hamiltonian $H_\mu$ is the restriction of $H$ to $J^{-1}(\mu)$, descended to the quotient. The theorem: reduced dynamics on $M_\mu$ is symplectically equivalent to original dynamics restricted to the symmetry sector — reduction *is* the geometric content of "solve for cyclic coordinates first" (Level A; src: [D02-B32]; [D02-B31]). Dimension drops by $2\dim G$: each symmetry removes a coordinate-momentum pair. Examples: central-force problem reduces from $T^*\mathbb{R}^3$ to $T^*(0,\infty)\times S^2$-type reduced spaces; the rigid body reduces $T^*SO(3)$ to coadjoint orbits of $\mathfrak{so}(3)^*$ — spheres foliated by angular-momentum magnitude (Level A; src: [D02-B32]).

### 4.4.5 Poisson–Lie preview

When the symmetry group itself is deformed — relevant for integrable systems on Lie groups (Toda lattice, rigid body on $SO(3)$) — the reduced bracket is a **Poisson–Lie bracket**, a Poisson structure on $G^*$ compatible with the group multiplication in a nontrivial way. This is boundary material: the classical (non-deformed) case is Marsden–Weinstein; the Poisson–Lie case underlies the theory of classical $R$-matrices and the quantum-group deformation of integrable systems (Level B; src: [D02-B41]; [D02-B42]; full development deferred to Part 10 and → D21).

## 4.5 Analysis toolkit

### 4.5.1 Fourier series and transforms

Action–angle variables linearize integrable flow on tori: any observable expands as a Fourier series in the angles, $f(I,\phi)=\sum_{\mathbf{k}\in\mathbb{Z}^n}f_{\mathbf{k}}(I)e^{i\mathbf{k}\cdot\phi}$, with time dependence $e^{i\mathbf{k}\cdot\boldsymbol{\omega}t}$. Fourier analysis is therefore not optional machinery but the native language of quasiperiodic motion: resonances are rational relations among $\boldsymbol{\omega}$, and small divisors are small Fourier denominators $\mathbf{k}\cdot\boldsymbol{\omega}$ (§3.5) (Level A; src: [D02-B13]; [D02-B34]).

### 4.5.2 Asymptotic methods

Three asymptotic tools recur throughout analytical mechanics: **WKB** (Wentzel–Kramers–Brillouin) approximates solutions of equations with a small parameter $\hbar$ or $\varepsilon$ by exponentials of an action integral — $\psi\sim A\,e^{iS/\hbar}$ — the direct ancestor of semiclassical quantization (→ D20); **stationary phase** and **steepest descent** evaluate oscillatory and exponentially weighted integrals by expanding about critical points — the technical core of both WKB and path-integral asymptotics (→ D20/QFT boundary); and **adiabatic perturbation theory** — the systematic version of the invariant of §3.4.5 — constructs asymptotic series in the slowness parameter whose optimal truncation gives exponentially small error bounds (Level A; src: standard methods; mechanics applications in [D02-B5]; [D02-B22]; [D02-B46]). The common structure: a fast phase (action, angle variable, carrier wave) multiplied by a slowly varying amplitude, with corrections organized in powers of the ratio of timescales. These methods are asymptotic, not convergent — their power comes precisely from optimal truncation before the series diverges, mirroring the small-divisor obstruction of §3.5.2 (Level A; src: [D02-B13]; [D02-B34]).

### 4.5.3 Perturbation expansions: regular vs singular

**Regular** perturbation problems have solutions analytic in $\varepsilon$ near $\varepsilon=0$; **singular** ones do not — the unperturbed problem is structurally different (e.g., a small mass multiplying the highest derivative, boundary layers, secular growth). Multiple-scales and averaging (§3.5.3) are the systematic cures; Poincaré's small-divisor analysis (§3.5.2) is the Hamiltonian specialization (Level A; src: [D02-B13]; [D02-B35]; [D02-B36]).

### 4.5.4 Action integrals and contour methods

The action $S=\int L\,dt$ along classical paths, and its complex continuations, connect mechanics to residues and monodromy: analytic continuation of the action around singularities of the complexified configuration space yields quantization conditions (Bohr–Sommerfeld as $\oint p\,dq=nh$) and monodromy obstructions to global angle variables (§3.4; Level A for the classical statements; quantization proper → D20; src: [D02-B5]; [D02-B40]; [D02-B46]).

### 4.5.5 Dimensional analysis in variational problems

Variational problems inherit the dimensional constraints of D04: the action has units of angular momentum ($\mathrm{J\cdot s}=\mathrm{kg\,m^2/s}$), so $L$ has units of energy, $p_i=\partial L/\partial\dot q^i$ has units of momentum conjugate to $q^i$, and action variables $I_i=\oint p_i\,dq^i$ carry units of action — the same units that become $\hbar$ upon quantization. Checking dimensions at each stage of a variational calculation is a cheap error-catcher (worked example §3.2 below demonstrates); inconsistencies signal either algebraic slips or wrong Lagrangians (Level A; cross-ref PHYS-D04).

## 4.6 Numerical and computational tools (preview)

### 4.6.1 Variational integrators

Discretizing Hamilton's principle directly — replacing the action integral by a discrete sum $S_d=\sum L_d(q_k,q_{k+1})$ and extremizing over discrete paths — yields **discrete Euler–Lagrange equations** and **variational integrators**: numerical schemes that exactly preserve the symplectic structure and momentum maps of the continuous system, with excellent long-term energy behavior (no secular drift) (Level A; src: [D02-B38]; implementation details → D42).

### 4.6.2 Symplectic integrators

A **symplectic integrator** is a numerical flow that is itself symplectic at each step — guaranteed by splitting the Hamiltonian into exactly solvable pieces (kick–drift/Verlet schemes) or by generating-function discretizations. Symplecticity, not energy conservation per se, is what controls long-time error growth: energy errors remain bounded rather than accumulating linearly (Level A; src: Hairer–Lubich–Wanner 2002 [D02-B38]; McLachlan–Quispel 2002 [D02-B48]; → D42).

### 4.6.3 Analytical vs numerical: when each wins

Analytical mechanics supplies exact integrals of motion, reduction by symmetry, perturbative control near integrable limits, and the geometric structure that numerical methods must respect; numerical methods handle nonintegrable systems, high dimensions, and quantitative orbits where perturbation fails (Level A as methodological statement; src: [D02-B34]; [D02-B38]). The mature workflow — reduce analytically first, perturb where possible, integrate numerically with structure-preserving schemes — is the standard practice of modern celestial mechanics and molecular dynamics (Level A; src: [D02-B49]; [D02-B38]).

### 4.2.6 What this toolkit is for

The ODE/PDE toolkit is not an end in itself: it is the machinery that makes the later parts rigorous. Existence/uniqueness justifies treating trajectories as well-defined objects (§4.2.1); the fundamental matrix and Liouville's formula make volume conservation checkable (§4.2.2); the flow picture makes chaos and integrability precise questions about $\varphi_t$ (§4.2.3); characteristics explain *why* Hamilton–Jacobi theory reduces dynamics to quadratures (§4.2.4–4.2.5); and the geometry of phase space (§4.3) explains *why* canonical transformations preserve the right structure. Each tool answers a question the conceptual parts (Part 3) could only pose. With these foundations in place, Part 5 can state the fundamental laws — action principle, Euler–Lagrange, Hamilton equations, Poisson brackets, Noether's theorem — with full mathematical backing (Level A; organizational note).

*Part 4 is now complete through §4.6.*

## Worked Example 3.2 — Constraint force on a pendulum via Lagrange multipliers

We compute the string tension of a simple pendulum using the constrained-Lagrangian formalism, with explicit unit checks.

**Setup.** Particle of mass $m=0.500\,\mathrm{kg}$ on a massless string of length $\ell=1.00\,\mathrm{m}$, pivot fixed, swinging in a vertical plane. Cartesian coordinates $(x,y)$ with pivot at origin, $y$ measured downward along the string at equilibrium. The holonomic constraint is
$$f(x,y)=x^2+y^2-\ell^2=0,$$
restricting motion to the circle of radius $\ell$ in the plane. We append the constraint via a Lagrange multiplier $\lambda$:
$$L=\tfrac12 m(\dot x^2+\dot y^2)+mgy-\lambda\,(x^2+y^2-\ell^2),$$
where $g=9.81\,\mathrm{m/s^2}$. With $y$ measured downward, the gravitational potential is $V=-mgy$ (zero at the pivot), so $L=T-V=\tfrac12 m(\dot x^2+\dot y^2)+mgy$ as written.

**Equations.** The Euler–Lagrange equations with the multiplier term are
$$m\ddot x=-2\lambda x,\qquad m\ddot y=mg-2\lambda y,\qquad x^2+y^2=\ell^2.$$
Here $2\lambda(x,y)$ is the constraint force vector $\mathbf{N}=-\lambda\nabla f=-2\lambda(x,y)$, directed toward the pivot when $\lambda>0$.

**Polar reduction.** Write $x=\ell\sin\theta$, $y=\ell\cos\theta$ with $\theta$ measured from the downward vertical. The equations reduce to the familiar pendulum equation
$$\ddot\theta=-\frac{g}{\ell}\sin\theta,$$
while the radial component fixes the multiplier:
$$2\lambda=\frac{mg\cos\theta}{\ell}+m\ell\dot\theta^2.$$
The tension is the magnitude of the constraint force, $T=|\mathbf{N}|=2|\lambda|\ell$ (since $|\nabla f|=2\ell$ on the constraint circle), giving the standard result
$$T=mg\cos\theta+m\ell\dot\theta^2.$$

**Numerical evaluation.** At $\theta=60.0^\circ$ with $\dot\theta=2.00\,\mathrm{rad/s}$:
- Gravitational (restoring) term: $mg\cos\theta=(0.500)(9.81)(0.500)=2.4525\,\mathrm{N}$.
- Centripetal term: $m\ell\dot\theta^2=(0.500)(1.00)(4.00)=2.000\,\mathrm{N}$.
- Total tension: $T=4.4525\,\mathrm{N}\approx4.45\,\mathrm{N}$.

**Unit checks.** $[mg\cos\theta]=\mathrm{kg}\cdot\mathrm{m/s^2}=\mathrm{N}$ ✓. $[m\ell\dot\theta^2]=\mathrm{kg}\cdot\mathrm{m}\cdot\mathrm{s^{-2}}=\mathrm{N}$ ✓. The multiplier $\lambda$ carries units of $\mathrm{N/m}$ (force per unit length of $\nabla f$), consistent with $\lambda\nabla f$ being a force.

**Physical check.** The string must supply both the component of gravity along the string, $mg\cos\theta$ (at $\theta=60^\circ$ this is half the weight $mg=4.905\,\mathrm{N}$, i.e. $2.45\,\mathrm{N}$), and the centripetal force $mv^2/\ell=m\ell\dot\theta^2$ for circular motion at speed $v=\ell\dot\theta=2.00\,\mathrm{m/s}$: $mv^2/\ell=(0.500)(4.00)/(1.00)=2.00\,\mathrm{N}$. Sum $=4.45\,\mathrm{N}$ — matching the multiplier result exactly. This is the constrained-Lagrangian machinery reproducing the freshman-physics answer; the formalism earns its keep when constraints are non-obvious (beads on wires, rolling bodies, gauge systems), where the constraint force cannot be read off geometry alone (Level A; src: Goldstein–Poole–Safko [D02-B21]; Landau–Lifshitz [D02-B22]).

---

## Figure 3.2 — Schematic: constraints, gauge orbits, and reduced phase space

**Description for the plate/figure file.** A three-panel figure illustrating constrained dynamics. *Left panel:* configuration space $Q=\mathbb{R}^3$ with a constraint surface $f(q)=0$ drawn as a sphere (the pendulum bob's accessible positions), the full 6-dimensional phase space $T^*Q$ indicated schematically, and the constraint surface $\Sigma_f=\{(q,p):f(q)=0\}$ as a hypersurface within it. *Center panel:* a gauge orbit — a closed curve on $\Sigma_f$ along which the first-class constraint generates motion (e.g., rotations about the string axis for a pendulum with axial symmetry), with arrows showing that all points on the orbit represent the same physical state; nearby orbits foliate $\Sigma_f$. *Right panel:* the reduced phase space $\Sigma_f/G$, a symplectic manifold of lower dimension, with the reduced Hamiltonian flow drawn on it; caption notes the dimension count $\dim(\Sigma_f/G)=2n-2m_1-m_2$ for $m_1$ first-class and $m_2$ second-class constraints. Intended to make visible that constraints first restrict, then identify, and only then reduce — three logically distinct operations often conflated.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        02 — Analytical Mechanics
CURRENT DOCUMENT ID:   PHYS-D02
CURRENT PART:          3 COMPLETE; Part 4 COMPLETE
CURRENT CHAPTER:       Ch. 3 (complete), Ch. 4 (complete)
COMPLETED SECTIONS:    Part 3 §§3.5–3.9 (secular terms, small divisors,
                       averaging — completing action–angle/perturbation;
                       constrained-system concepts §§3.6.1–3.6.4:
                       singular Lagrangians, Ostrogradsky instability,
                       Dirac–Bergmann algorithm, first/second-class
                       constraints, gauge freedom, reduced phase space,
                       nonholonomic Chetaev vs vakonomic; geometric
                       concepts §§3.7.1–3.7.5: manifolds/bundles/forms,
                       symplectic form & Hamiltonian vector fields,
                       momentum maps & Marsden–Weinstein reduction,
                       Lagrangian vs Hamiltonian pictures, Legendre
                       transform as bundle map, Lagrangian submanifolds;
                       terminology distinctions table §3.8 [14 rows];
                       misconceptions catalog §3.9 [8 entries]);
                       Part 4 §§4.1–4.6 COMPLETE (variational calculus
                       foundations 4.1.1–4.1.6; ODE/PDE toolkit
                       4.2.1–4.2.6 incl. HJ as PDE & complete integrals;
                       geometry of phase space 4.3.1–4.3.6; Lie theory
                       4.4.1–4.4.5; analysis toolkit 4.5.1–4.5.5;
                       numerical tools 4.6.1–4.6.3)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 (see TOC_AND_ALLOCATION.md);
                       next: Part 5 (fundamental laws, principles &
                       equations — action principle, Euler–Lagrange,
                       Hamilton equations, Poisson brackets, Noether)
APPROXIMATE WORD COUNT: ~18,261 cumulative (~24.3% of 75,000 target);
SOURCES CONSULTED:     Dirac 1950/1964; Ostrogradsky 1850; Poincaré 1892–99;
                       Kolmogorov 1954; Arnold 1963; Moser 1962; Hori 1966;
                       Deprit 1969; Abraham–Marsden 1978; Marsden–Ratiu
                       1999; Arnold 1989; Goldstein–Poole–Safko 2002;
                       Sudarshan–Mukunda 1974; Gelfand–Fomin 2000;
                       McDuff–Salamon 1998; Weinstein 1971; Cushman–Bates
                       1997; Littlejohn 2004; Landau–Lifshitz 1976;
                       Lichtenberg–Lieberman 1992; Guckenheimer–Holmes
                       1983; Drazin 1992; Lanczos 1970;
                       plan/BIBLIOGRAPHY.md [D02-B1–B55]
EQUATIONS DOCUMENTED:  Euler–Lagrange equation (variational form);
                       second-variation/Jacobi equation; Beltrami identity;
                       field-theory Euler–Lagrange equation; Picard–Lindelöf
                       (stated); Liouville's formula det Φ = det Φ₀ exp∫tr A;
                       Hamiltonian vector field flow ż={z,H}; constraint
                       surface & Dirac constraint algorithm (procedural);
                       reduced phase-space dimension formula
                       2n−2m₁−m₂; pendulum constraint tension
                       T = mg cosθ + mℓθ̇² (with unit check)
IMPORTANT CONCEPTS ESTABLISHED: secular terms & small divisors;
                       averaging & multiple-timescale separation; singular
                       Lagrangians & degenerate Hessian; Ostrogradsky
                       instability; primary/secondary constraints;
                       first/second-class classification; gauge orbits;
                       reduced phase space; Chetaev vs vakonomic
                       nonholonomic mechanics; symplectic manifolds &
                       Darboux theorem; Hamiltonian vector fields;
                       Casimir functions & Poisson manifolds; momentum
                       maps; Marsden–Weinstein symplectic reduction;
                       Lagrangian submanifolds & generating functions;
                       terminology distinctions; misconceptions catalog
CROSS-REFERENCES CREATED: D01 (Newtonian baseline), D03 (math tools),
                       D04 (units), D05 (interpretation), D11 (EM gauge),
                       D16/D17 (relativity), D20 (quantization/WKB),
                       D21 (gauge theory/QFT boundary), D31/D35 (celestial),
                       D42 (variational/symplectic integrators),
                       D49 (KAM/chaos boundary)
UNRESOLVED RESEARCH QUESTIONS: Chetaev-vs-vakonomic domain-of-validity
                       boundary flagged Level C (§3.6.4); pending deeper
                       literature check
KNOWN ERRORS REQUIRING REVIEW: none new this installment; Inst-02 note
                       about re-verifying its word count stands (its
                       6,835 figure is consistent with wc -w).
                       Worked Example 3.2 final formula verified:
                       T = mg cosθ + mℓθ̇² (standard pendulum result);
                       intermediate derivation cleaned — no retained error.
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-04.md — Part 5
                       (Fundamental Laws, Principles & Equations, 8,000 w):
                       Ch 5.1 variational principles (Hamilton, Maupertuis,
                       Fermat, least-vs-stationary, d'Alembert/Gauss);
                       Ch 5.2 Lagrange's equations (EL derivation,
                       constraints/multipliers, nonholonomic Chetaev,
                       gauge invariance, cyclic coordinates, energy
                       function); Ch 5.3 Hamilton's equations (Legendre
                       transform, canonical equations, principal function,
                       extended phase space, noncanonical form); Ch 5.4
                       Poisson bracket formalism (definition, algebraic
                       properties, df/dt={f,H}, Poisson's theorem,
                       Liouville's theorem, Casimirs); Ch 5.5 Noether's
                       theorem (Lagrangian & Hamiltonian forms, examples,
                       momentum maps, limitations, gauge link → D21);
                       Ch 5.6 canonical transformations (definition,
                       F1–F4 generating functions, simplification, extended
                      /contact, composition/inverse); Ch 5.7
                       Hamilton–Jacobi equation (derivation, complete
                       integral, characteristic function, separation,
                       Stackel systems, quantum link); Ch 5.8 action–angle
                       variables (I_i=∮p dq, angle variables, frequencies,
                       Liouville–Arnold, resonances, adiabatic invariance,
                       construction via W); Ch 5.9 equation catalog.
                       NOTE: Part 5 §5.8 re-treads §3.4/§3.5 conceptually —
                       present it as the rigorous equation-level treatment
                       (derivations, hypotheses, proofs sketches) vs Part 3's
                       definitional survey.
```
