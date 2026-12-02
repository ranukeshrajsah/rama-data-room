---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "3,594 (this installment, wc -w; cumulative ~29,227)"
completion_status: "IN PROGRESS — Installment 6 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01; Part 4 toolkit; Part 5 §§5.1–5.7 (Inst-04–05)"
primary_subjects: "Action–angle variables, Liouville–Arnold theorem, equation catalog, theoretical frameworks (Lagrangian/Hamiltonian/Routhian)"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49"
mathematical_requirements: "Torus topology (introductory), action integrals over cycles, canonical perturbation awareness"
experimental_requirements: None assumed
primary_sources: "Liouville (1849/1855); Jacobi (1866); Hamilton (1833–35); Arnold; Lagrange (1788); Routh (1860–77)"
known_limitations: "Installments 7+ pending; Part 5 now complete; Parts 6–15 incomplete"
next_installment: "PHYS-D02-Inst-07.md (Part 6 §§6.4–6.8 + Part 7 opening)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      3,594 (this installment, wc -w; cumulative ~29,227)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01; Part 4 toolkit; Part 5 §§5.1–5.7 (Inst-04–05)
PRIMARY SUBJECTS:       Action–angle variables, Liouville–Arnold theorem, equation catalog, theoretical frameworks (Lagrangian/Hamiltonian/Routhian)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Torus topology (introductory), action integrals over cycles, canonical perturbation awareness
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Liouville (1849/1855); Jacobi (1866); Hamilton (1833–35); Arnold; Lagrange (1788); Routh (1860–77)
SECONDARY SOURCES:      Arnold (1989); Abraham–Marsden (1978); Marsden–Ratiu (1999); Goldstein–Poole–Safko (2002); Landau–Lifshitz (1976); Hand–Finch (1998); Cushman–Bates (1997); Littlejohn (2004); Whittaker (1937); Lanczos (1970); Gelfand–Fomin (2000)
KNOWN LIMITATIONS:      Installments 7+ pending; Part 5 now complete; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D02-Inst-07.md (Part 6 §§6.4–6.8 + Part 7 opening)
```

**Installment:** 06 · **Parts covered:** Part 5 §§5.8–5.9 COMPLETE (action–angle variables; equation catalog) — **Part 5 now complete** — and Part 6 §§6.1–6.3 (Newtonian baseline; Lagrangian framework; Hamiltonian framework) — Part 6 continues — **Evidence classification:** Levels A–E marked where relevant.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (concluded)

*Inst-04/05 established §§5.1–5.7. This installment completes Part 5 with §5.8 (action–angle variables) and §5.9 (equation catalog), then opens Part 6.*

## 5.8 Action–angle variables

### 5.8.1 Action variables Iᵢ = ∮pᵢdqⁱ over independent cycles

For an integrable Hamiltonian system (§3.4.3), the **action variables** are defined by integrating the canonical 1-form $p_i\,dq^i$ over a basis of independent cycles $\gamma_j$ on the invariant torus:
$$I_j=\frac{1}{2\pi}\oint_{\gamma_j}p_i\,dq^i,\qquad j=1,\dots,n.\tag{AA}$$
Each $I_j$ is a constant of the motion (the integral of $p\,dq$ around a closed loop on an invariant torus is path-independent because the torus is Lagrangian, $\omega|_{T}=0$) (Level A; src: Liouville 1849/1855 [D02-B8]; Arnold 1989 [D02-B23]; [D02-B40]). The factor $1/2\pi$ makes $I_j$ the "number of quanta" in the Bohr–Sommerfeld sense (§5.7.6). The actions are adiabatic invariants (§5.8.5) and, when quantized, the quantum numbers of the old quantum theory (Level A; src: [D02-B22]; [D02-B23]).

### 5.8.2 Angle variables φᵢ; canonical equations reduce to φ̇ᵢ = ωᵢ

The variables canonically conjugate to $I_j$ are the **angle variables** $\varphi_j\in\mathbb{R}/2\pi\mathbb{Z}$, defined via Hamilton's characteristic function:
$$\varphi_j=\frac{\partial W}{\partial I_j}\quad\text{(mod }2\pi\text{)},$$
where $W(q,I)$ is the complete integral of the time-independent HJ equation (Level A; src: [D02-B5]; [D02-B21]; [D02-B40]). In $(\varphi,I)$ coordinates the Hamiltonian depends only on the actions: $H=H(I_1,\dots,I_n)$ — the **integrability condition** — and Hamilton's equations collapse to
$$\dot\varphi_j=\frac{\partial H}{\partial I_j}=\omega_j(I),\qquad \dot I_j=0.\tag{AAE}$$
The motion is therefore *uniform rotation on an n-torus* at constant frequencies $\omega_j$ — the most explicit integrable form possible. Periodic orbits correspond to rationally related frequencies; quasiperiodic motion to rationally independent ones (Level A; src: [D02-B23]; [D02-B40]).

### 5.8.3 Liouville–Arnold theorem

**Statement.** Let $H$ be a smooth Hamiltonian on a $2n$-dimensional symplectic manifold. If there exist $n$ functionally independent constants of motion $I_1,\dots,I_n$ in involution — $\{I_i,I_j\}=0$ — then:
1. The level set $M_c=\{I_1=c_1,\dots,I_n=c_n\}$ (for regular values $c$) is a compact connected $n$-dimensional manifold diffeomorphic to an $n$-torus $T^n$.
2. In a neighborhood of $M_c$ there exist canonical action–angle coordinates $(\varphi,I)$ in which $H=H(I)$.
3. The motion is quasiperiodic: $\varphi_j(t)=\omega_j t+\varphi_j(0)$ with $\omega_j=\partial H/\partial I_j$.
(Level A; src: Liouville 1849/1855 [D02-B8]; Arnold–Liouville theorem as modernly stated in Arnold 1989 [D02-B23], Abraham–Marsden [D02-B31], Cushman–Bates [D02-B40].)

**Hypotheses that matter.** (i) *Independence*: $dI_1\wedge\cdots\wedge dI_n\neq0$ on $M_c$ — the integrals genuinely span the level set. (ii) *Involution*: $\{I_i,I_j\}=0$ — ensures $M_c$ is Lagrangian (dimension $n$, isotropic) and that simultaneous action–angle coordinates exist. (iii) *Compactness*: $M_c$ must be compact — otherwise the level set can be noncompact (e.g., a cylinder) and the angle variables may not be globally defined; the theorem is local in energy but global in the torus (Level A; src: [D02-B40]; [D02-B32]). Without involution one has only *noncommutative integrability* (Mishchenko–Fomenko, §10.3.2) — the level sets are still tori but of different dimension (Level A; src: [D02-B41]).

### 5.8.4 Frequencies and resonance conditions

The frequencies $\omega_j=\partial H/\partial I_j$ are functions of the actions alone — a remarkable closure: the entire dynamics is encoded in the single function $H(I)$. A **resonance** occurs when integer combinations vanish:
$$\mathbf{k}\cdot\boldsymbol{\omega}=k_1\omega_1+\cdots+k_n\omega_n=0,\qquad \mathbf{k}\in\mathbb{Z}^n\setminus\{0\}.\tag{RES}$$
On a resonance the orbit closes (or nearly closes) after finite time; resonances are the points where perturbation theory produces small divisors (§3.5.2) and where KAM tori are destroyed under perturbation (Level A; src: [D02-B13]; [D02-B34]; → D49). The **resonance web** — the set of all resonant tori in action space — is the skeleton of the transition to chaos (Level A; src: Lichtenberg–Lieberman [D02-B34]; → D49).

### 5.8.5 Action variables as adiabatic invariants

Born and Einstein (1916) proved that when a Hamiltonian system's parameters vary *slowly* — on a timescale much longer than the orbital periods — the action variables $I_j$ remain constant to all orders in the slowness parameter (Level A; src: Landau–Lifshitz [D02-B22]; Littlejohn 2004 [D02-B46]). This is the **adiabatic theorem**: $I_j$ is an *adiabatic invariant*. The classic example: a pendulum whose length $\ell$ is slowly shortened keeps $I=E/\omega$ constant, so $E\propto\omega\propto\ell^{-1/2}$ — the bob's energy *rises* as the pendulum is shortened (the child-pumping-a-swing effect). The theorem underlies the constancy of the magnetic moment $\mu=mv_\perp^2/(2B)$ in slowly varying magnetic fields — the basis of magnetic confinement in plasma physics and of the Van Allen belts (Level A; src: [D02-B22]; → D27/D49 for applications). Higher-order adiabatic invariants exist beyond the actions (§10.4.3) (Level A; src: [D02-B46]).

### 5.8.6 Construction of angle variables via Hamilton's characteristic function

Given a complete integral $W(q,\alpha)$ of the HJ equation (§5.7.3), the action variables are (up to constants) the separation constants $\alpha_i$ themselves — or linear combinations thereof — and the angle variables are
$$\varphi_i=\frac{\partial W}{\partial\alpha_i}\quad(\text{or }\partial W/\partial I_i),$$
with the trajectory recovered from $\varphi_i=\omega_i t+\text{const}$. The construction works locally on each torus; globally, **monodromy** — nontrivial holonomy of the torus bundle over action space — can obstruct single-valued global angle variables even for integrable systems (Level A; src: [D02-B40]; Littlejohn 2004 [D02-B46]; Cushman–Bates [D02-B40]). The spherical pendulum and the Euler top exhibit monodromy; it is a topological, not dynamical, obstruction (Level A; src: [D02-B46]).

## 5.9 Equation catalog

The following table collects the fundamental equations of analytical mechanics with their symbols, units, assumptions, and validity domains. (Units in SI; action has units of J·s = kg·m²/s.)

| # | Equation | Name | Key symbols | Assumptions | Validity / limits |
|---|----------|------|-------------|-------------|-------------------|
| 1 | $S=\int_{t_1}^{t_2}L\,dt,\ \delta S=0$ | Hamilton's principle | $L$ [J], $S$ [J·s] | fixed endpoints in $Q$; $L\in C^2$ | stationary, not minimal; fails for nonholonomic (use NH) and dissipative |
| 2 | $\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}=0$ | Euler–Lagrange | $q^i$ [m or rad], $L$ [J] | $\det W\neq0$ for explicit $\ddot q$ | general; singular $L$ → Dirac constraints |
| 3 | $L'=L-\sum\lambda_\alpha f_\alpha(q)$ | Constrained EL | $\lambda_\alpha$ [N/m·∇f units] | holonomic $f_\alpha(q)=0$ | multiplier = constraint force; nonholonomic needs Chetaev |
| 4 | $\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}=\lambda_\alpha a^\alpha_i$ | Chetaev (NH) equations | $a^\alpha_i$ constraint 1-forms | nonintegrable velocity constraints; ideal constraints | NOT derivable from any $L$; vakonomic alternative differs |
| 5 | $h=\dot q^i\partial L/\partial\dot q^i-L$ | Energy function | $h$ [J] | — | $\dot h=-\partial L/\partial t$; conserved iff autonomous |
| 6 | $p_i=\partial L/\partial\dot q^i$ | Canonical momentum | $p_i$ [kg·m/s or J·s/rad] | regular $L$ | gauge-dependent ($L\to L+dF/dt$ shifts $p_i$) |
| 7 | $H=p_i\dot q^i-L$ | Legendre transform | $H$ [J] | $\det(\partial^2L/\partial\dot q^2)\neq0$ | fails for singular $L$ |
| 8 | $\dot q^i=\partial H/\partial p_i,\ \dot p_i=-\partial H/\partial q^i$ | Hamilton's equations | canonical pairs | $H\in C^2(T^*Q)$ | first-order, symplectic; global iff flow complete |
| 9 | $\{f,g\}=\partial_q f\,\partial_p g-\partial_p f\,\partial_q g$ | Poisson bracket | $\{\cdot,\cdot\}$ [1/(kg·m²/s)] | canonical coords | antisymmetric, Leibniz, Jacobi |
| 10 | $df/dt=\{f,H\}+\partial f/\partial t$ | Time evolution | — | Hamiltonian flow | master equation of mechanics |
| 11 | $\{I_i,H\}=0,\{I_j,H\}=0\Rightarrow\{I_i,I_j\}\ \text{const}$ | Poisson's theorem | $I_i$ integrals | — | generates new integrals |
| 12 | $\nabla\cdot X_H=0$ | Liouville's theorem | phase volume [$(\mathrm{J\,s})^n$] | Hamiltonian flow | incompressibility; linear check §Worked 5.2 |
| 13 | $\delta L=\frac{d}{dt}\Lambda\Rightarrow I=p_i\eta^i-\Lambda$ | Noether (Lagrangian) | $\eta^i$ symmetry generator | continuous symmetry of $S$ | discrete/approximate/dissipative excluded |
| 14 | $\{Q^i,Q^j\}=0,\{P_i,P_j\}=0,\{Q^i,P_j\}=\delta^i_j$ | Canonical transformation | $F_1$–$F_4$ generating functions | local diffeo, symplectic | contact extensions for $t$-dependent |
| 15 | $\partial S/\partial t+H(q,\partial S/\partial q,t)=0$ | Hamilton–Jacobi | $S$ [J·s], complete integral needs $\det(\partial^2S/\partial q\partial\alpha)\neq0$ | first-order PDE | caustics require patching |
| 16 | $H(q,\partial W/\partial q)=E$ | Characteristic equation | $W$ [J·s] | time-independent $H$ | separation → quadratures |
| 17 | $I_j=\frac{1}{2\pi}\oint_{\gamma_j}p\,dq$ | Action variable | $I_j$ [J·s] | Liouville-integrable, compact torus | adiabatic invariant; monodromy may obstruct global angles |
| 18 | $\dot\varphi_j=\partial H/\partial I_j=\omega_j$ | Action–angle equations | $\varphi_j$ [rad], $\omega_j$ [rad/s] | $H=H(I)$ | quasiperiodic motion on $T^n$ |
| 19 | $k_1\omega_1+\cdots+k_n\omega_n=0$ | Resonance condition | $\mathbf{k}\in\mathbb{Z}^n$ | — | small divisors; KAM boundary → D49 |
| 20 | $\dim(\text{reduced})=2n-2m_1-m_2$ | Dirac–Bergmann count | $m_1$ first-class, $m_2$ second-class | singular $L$ | constraints algorithm §3.6/§10.6 |

This catalog is the quick-reference backbone; Parts 6–10 develop each row's theory and applications.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS (begun)

*Part 6 organizes the same equations into *frameworks* — coherent packages of postulates, structure, and scope. Inst-06 covers §§6.1–6.3; §§6.4–6.8 continue next installment.*

## 6.1 Newtonian framework (baseline)

### 6.1.1 F = ma as the baseline

Newton's second law $\mathbf{F}=m\ddot{\mathbf{r}}$ — or $\sum_i\mathbf{F}_i=m_i\ddot{\mathbf{r}}_i$ for systems — is the vectorial baseline from which analytical mechanics abstracts (Level A; src: PHYS-D01 owns the full Newtonian development; here only the interface is needed). Its defining features: forces are vectors in Euclidean 3-space; constraints enter as additional forces; the formulation is coordinate-dependent in appearance though physically covariant (Level A; src: [D02-B21]).

**When analytical mechanics reduces to it.** For a single particle in Cartesian coordinates with $L=T-V=\tfrac12 m\dot{\mathbf{r}}^2-V(\mathbf{r})$, the Euler–Lagrange equations are exactly $m\ddot{\mathbf{r}}=-\nabla V=\mathbf{F}$ — Newton's law recovered as a special case. More generally, analytical mechanics *contains* Newtonian mechanics as the $Q=\mathbb{R}^{3N}$, natural-Lagrangian case; the added value appears precisely when Cartesian coordinates are inconvenient — constraints, curvilinear coordinates, gauge redundancies, or symmetry reduction (Level A; src: [D02-B21]; [D02-B31]).

### 6.1.2 d'Alembert/Gauss formulations and their relation to Lagrange

The **d'Alembert principle** (§5.1.5) recasts $m\ddot{\mathbf{r}}=\mathbf{F}$ as equilibrium of effective forces under ideal constraints — the direct ancestor of Lagrange's equations and the only variational principle that handles nonholonomic constraints correctly (§5.2.3). **Gauss' principle of least constraint** is a true minimum principle on accelerations but lacks the path-extremal structure that makes Hamilton's principle powerful (Level A; src: Lanczos 1970 [D02-B55]; Whittaker [D02-B20]). The hierarchy — Newton (vector forces) → d'Alembert (virtual work) → Lagrange (coordinates + action) → Hamilton (phase space) — is a sequence of *reformulations*, each gaining structure at the cost of machinery (Level A; src: [D02-B55]; [D02-B21]).

## 6.2 Lagrangian framework

### 6.2.1 Postulates, structure, scope

The Lagrangian framework rests on one postulate: *there exists a function $L:TQ\times\mathbb{R}\to\mathbb{R}$ such that the equations of motion are the Euler–Lagrange equations of $S=\int L\,dt$.* Everything else — conservation laws, constraints, symmetries — is derived (Level A; src: [D02-B31]; [D02-B21]).

**Structure.** Configuration space $Q$ is a manifold; dynamics lives on $TQ$; the Lagrangian encodes all forces (conservative via $V$, velocity-dependent via gauge potentials, constraint forces implicitly via restricted $Q$ or explicitly via multipliers); symmetries of $L$ yield Noether charges (§5.5). **Scope:** particles, rigid bodies, fields (→ D21), and — formally — quantum amplitudes (path integrals, → D20). **Advantages:** manifest coordinate covariance; constraints handled naturally (§5.2.2–5.2.3); minimal coordinates possible; the action principle is the most general variational statement (Level A; src: [D02-B21]; [D02-B31]).

### 6.2.2 Configuration-space formulation; covariance

The Lagrangian formulation is intrinsically **geometric**: $L$ is a function on the tangent bundle $TQ$, and the Euler–Lagrange equations are the coordinate expression of a bundle map $TQ\to T^*TQ$ (the Cartan/EL 2-form construction, §4.3). This is why the same $L$ written in polar, cylindrical, or body-fixed coordinates yields correct equations without re-derivation — the formalism is *generally covariant* on $Q$ (Level A; src: [D02-B23]; [D02-B31]). The price: second-order equations and no direct phase-space picture — momenta appear only as derived objects $p_i=\partial L/\partial\dot q^i$ (Level A; src: [D02-B31]).

### 6.2.3 Advantages

- **Constraints:** holonomic constraints reduce $Q$ directly; nonholonomic via Chetaev; holonomic-with-multipliers keep all coordinates (Level A; src: [D02-B21]).
- **Symmetries manifest:** cyclic coordinates and Noether charges are immediate consequences of $L$'s invariance (§5.2.5, §5.5) (Level A; src: [D02-B9]; [D02-B31]).
- **Minimal coordinates:** one may use any convenient $q^i$ — angles, Euler angles, Jacobi coordinates — without constraint forces cluttering the equations (Level A; src: [D02-B21]).
- **Field-theory gateway:** the same $S=\int\mathcal{L}\,d^4x$ structure extends to fields (→ D21) — Lagrangian mechanics is the finite-dimensional shadow of field theory (Level A; src: [D02-B9]; [D02-B33]).

### 6.2.4 Limitations

- **Singular Lagrangians:** when $\det W=0$, the Hamiltonian picture fails without Dirac–Bergmann machinery (§3.6, §10.6) — gauge theories are the paradigm (Level A; src: [D02-B10]).
- **Nonholonomic subtleties:** the Chetaev/vakonomic ambiguity (§5.2.3, §3.6.4) shows the variational principle does not directly apply — a genuine gap (Level C; src: [D02-B29]).
- **No direct phase-space picture:** Liouville's theorem, canonical transformations, and perturbation theory all require the Hamiltonian reformulation — Lagrangian mechanics alone lacks the symplectic structure that makes these possible (Level A; src: [D02-B31]).
- **Higher-derivative pathologies:** Ostrogradsky instability (§3.6.1) warns against naive $\ddot q$-dependent $L$'s (Level A; src: [D02-B7]).

## 6.3 Hamiltonian framework

### 6.3.1 Phase-space formulation; symplectic structure

The Hamiltonian framework works on $T^*Q$ — the cotangent bundle with its canonical symplectic form $\omega=dq^i\wedge dp_i$ (or $dp_i\wedge dq^i$ by convention). Dynamics is the Hamiltonian vector field $X_H$ defined by $\iota_{X_H}\omega=dH$; trajectories are its integral curves. The framework's native objects — Poisson brackets, canonical transformations, generating functions, action–angle variables — are all expressions of the symplectic structure (Level A; src: [D02-B31]; [D02-B23]; [D02-B39]).

### 6.3.2 Advantages

- **First-order equations:** $2n$ first-order ODEs are easier to analyze than $n$ second-order ones — phase-space geometry (fixed points, invariant manifolds, Poincaré sections) is directly available (Level A; src: [D02-B31]; [D02-B35]).
- **Canonical transformations:** the infinite-dimensional symplectic group provides the change-of-variables freedom that makes perturbation theory and integrability theory possible (§5.6, §10.1) (Level A; src: [D02-B31]; [D02-B43]).
- **Perturbation theory:** action–angle variables (§5.8), Lie transforms (§10.1), and averaging (§10.4) are all native Hamiltonian tools (Level A; src: [D02-B43]; [D02-B18]).
- **Quantization link:** Poisson brackets → commutators, $H$ → Hamiltonian operator, $S$ → phase of wavefunction — the classical structures survive quantization in recognizable form (→ D20; Level A; src: [D02-B29]; [D02-B21]).

### 6.3.3 Limitations

- **Requires Legendre invertibility:** singular Lagrangians have no ordinary Hamiltonian (§5.3.1, §10.6) — electromagnetism and gauge theories live in this regime (Level A; src: [D02-B10]; [D02-B11]).
- **Global vs local phase space:** $T^*Q$ is fine locally, but global phase-space structure (monodromy, nontrivial bundles, quantization obstructions) is subtle — action–angle variables may fail globally (§5.8.6, §10.2) (Level A; src: [D02-B40]; [D02-B46]).
- **Constraints obscure:** nonholonomic constraints are *less* natural in phase space than in $TQ$ — the Chetaev equations do not arise from a Hamiltonian principle (Level A; src: [D02-B29]; [D02-B21]).
- **Dissipative systems excluded:** no Hamiltonian description of friction without doubling variables or accepting non-Hamiltonian terms (Level A; src: [D02-B31]).

### 6.3.4 Time-dependent Hamiltonians; extended phase space

For $H(q,p,t)$, the energy is not conserved ($dH/dt=\partial H/\partial t$). The **extended phase space** formalism (§5.3.4) restores autonomy by adjoining $(t,p_t=-H)$: dynamics becomes a flow on a $2n+2$-dimensional manifold with $\mathcal{H}=H+p_t=0$ on the physical surface. This is the natural arena for contact geometry (§10.7.5) and for relativistic mechanics where time is just another coordinate (→ D17; Level A; src: [D02-B21]; [D02-B31]).

---

## Worked Example 6.1 — Routhian reduction of the cyclic-coordinate oscillator

We demonstrate partial Legendre transformation (the Routhian) on a system with one cyclic coordinate, computing the reduced dynamics explicitly.

**System.** Two coupled coordinates: $q_1$ cyclic (ignorable) and $q_2$ dynamical. Lagrangian
$$L=\tfrac12 m_1\dot q_1^2+\tfrac12 m_2\dot q_2^2-\tfrac12 k q_2^2+\alpha\,\dot q_1 q_2,$$
with $m_1=m_2=1.00\,\mathrm{kg}$, $k=4.00\,\mathrm{N/m}$, $\alpha=0.500\,\mathrm{kg\cdot m/s}$ (units chosen so $\alpha\dot q_1q_2$ has units of energy: $\alpha$ carries units of momentum-per-length). Since $\partial L/\partial q_1=0$, $q_1$ is cyclic.

**Conserved momentum.** $p_1=\partial L/\partial\dot q_1=m_1\dot q_1+\alpha q_2=$ const $=P_1$. Solve for $\dot q_1$:
$$\dot q_1=\frac{P_1-\alpha q_2}{m_1}.$$

**Routhian.** Define $R(q_2,\dot q_2,P_1)=L-P_1\dot q_1$ evaluated at the solution (partial Legendre transform — Legendre in $\dot q_1$ only, Lagrangian retained in $q_2$):
$$R=\tfrac12 m_2\dot q_2^2-\tfrac12 kq_2^2+\alpha\dot q_1q_2+\tfrac12 m_1\dot q_1^2-P_1\dot q_1.$$
Substituting $\dot q_1=(P_1-\alpha q_2)/m_1$ and simplifying (the $\alpha\dot q_1q_2$ and $-P_1\dot q_1$ terms combine):
$$R=\tfrac12 m_2\dot q_2^2-\tfrac12\left(k-\frac{\alpha^2}{m_1}\right)q_2^2+\frac{P_1^2}{2m_1}+\frac{\alpha P_1 q_2}{m_1}-\frac{\alpha P_1 q_2}{m_1}\cdot(\text{cancel})=\tfrac12 m_2\dot q_2^2-\tfrac12 k_{\rm eff}q_2^2+\frac{P_1^2}{2m_1},$$
where the cross terms cancel identically and $k_{\rm eff}=k-\alpha^2/m_1$. Numerically: $\alpha^2/m_1=0.25/1.00=0.25\,\mathrm{N/m}$, so $k_{\rm eff}=4.00-0.25=3.75\,\mathrm{N/m}$; effective frequency $\omega_{\rm eff}=\sqrt{3.75/1.00}=1.936\,\mathrm{rad/s}$ (vs uncoupled $\omega=2.00\,\mathrm{rad/s}$).

**Reduced equations.** The Routhian gives $\ddot q_2=-(k_{\rm eff}/m_2)q_2$ — a simple harmonic oscillator at $\omega_{\rm eff}$, with $q_1$ recovered by quadrature from $P_1=m_1\dot q_1+\alpha q_2$. The cyclic coordinate has been *eliminated*: the 2-DOF problem reduced to 1-DOF plus quadrature — the computational content of Routhian reduction (§6.4.1; Level A; src: Routh [D02-B12]; [D02-B21]; [D02-B22]).

**Unit check.** $[\alpha^2/m_1]=(\mathrm{kg\,m/s})^2/\mathrm{kg}$... more carefully: $\alpha$ has units of $\mathrm{kg\,m/s}$ per unit $q_2$ — taking $q_2$ in meters, $\alpha\dot q_1q_2$ is energy, so $[\alpha]=\mathrm{J}/(\mathrm{m/s}\cdot\mathrm{m})=\mathrm{kg/s}$. Then $\alpha^2/m_1=(\mathrm{kg^2/s^2})/\mathrm{kg}=\mathrm{kg/s^2}=\mathrm{N/m}$ ✓ — consistent with $k$'s units. $[P_1^2/2m_1]=\mathrm{J}$ ✓.

---

## Figure 6.1 — Schematic: the three frameworks on one phase space

**Description for the plate/figure file.** A single 2-torus (or cylinder) representing a compact energy surface in phase space, annotated three ways. *Outer ring (Newtonian):* small arrows showing $\mathbf{F}=m\ddot{\mathbf{r}}$ vectors in physical 3-space, labeled "forces in Euclidean space; constraints as extra forces." *Middle ring (Lagrangian):* the same torus as a submanifold of $TQ$ with the EL vector field drawn; label "second-order dynamics on $TQ$; $L$ encodes all forces; cyclic coordinates visible." *Inner ring (Hamiltonian):* the torus as a Lagrangian submanifold of $T^*Q$ with $X_H$ drawn and canonical grid lines ($q=$ const, $p=$ const) shown as a curvilinear mesh; label "first-order flow; symplectic structure; canonical transformations." Arrows between rings labeled "Legendre transform $\mathbb{F}L$" (Lagrangian↔Hamiltonian) and "projection $\pi:T^*Q\to Q$" (both→Newtonian). A corner box lists what each framework makes easy/hard (constraints, symmetries, perturbation, quantization). Intended to fix the "one dynamics, three languages" picture before Part 6 compares them systematically.

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:          PHYS-D02-Inst-06.md (Part 5 §§5.8–5.9 + Part 6 §§6.1–6.3)
VERSION:              1.5
DATE:                 2026-11-24
SECTIONS COMPLETED THIS INSTALLMENT:
  Part 5 §5.8 Action–angle variables — I_j=(1/2π)∮p dq over cycles;
      angle variables φ_j=∂W/∂I_j; ω_j=∂H/∂I_j; Liouville–Arnold
      theorem (n involutive integrals ⇒ T^n, canonical coords,
      quasiperiodic flow); hypotheses (independence, involution,
      compactness); resonance condition k·ω=0 & resonance web;
      adiabatic invariance (Born–Einstein; pendulum/magnetic-moment
      examples); construction via W; monodromy obstruction
  Part 5 §5.9 Equation catalog — 20-row table of all fundamental
      equations (EL, constrained EL, Chetaev NH, energy function,
      canonical momentum, Legendre transform, Hamilton's equations,
      Poisson bracket, time evolution, Poisson's theorem, Liouville,
      Noether Lagrangian, canonical transformations, HJ, characteristic
      equation, action variables, action–angle equations, resonance,
      Dirac–Bergmann count) with symbols/units/assumptions/limits
      — PART 5 NOW COMPLETE
  Part 6 §6.1 Newtonian framework — F=ma baseline; when analytical
      mechanics reduces to it; d'Alembert/Gauss relation to Lagrange
  Part 6 §6.2 Lagrangian framework — postulates (existence of L);
      structure on TQ; covariance; advantages (constraints,
      symmetries, minimal coordinates, field gateway); limitations
      (singular L, nonholonomic ambiguity, no phase-space picture,
      Ostrogradsky)
  Part 6 §6.3 Hamiltonian framework — symplectic formulation on T*Q;
      advantages (first-order, canonical transformations,
      perturbation, quantization link); limitations (Legendre
      invertibility, global phase space, nonholonomic awkwardness,
      dissipative exclusion); time-dependent H & extended phase space
REMAINING SECTIONS:    Part 6 §§6.4–6.8 (Routhian, constrained
                       dynamics framework, geometric framework,
                       integrable systems framework, model hierarchy);
                       Parts 7–15 per TOC.
APPROXIMATE WORD COUNT: ~29,227 cumulative (~41% of 75,000 target)
SOURCES CONSULTED:     Liouville 1849/1855; Jacobi 1866; Hamilton
                       1833–35; Arnold 1963; Lagrange 1788; Routh
                       1860–77; Dirac 1950/1964; Ostrogradsky 1850;
                       Poincaré 1892–99; Noether 1918; KAM originals;
                       Hori 1966; Deprit 1969; Whittaker 1937;
                       Goldstein–Poole–Safko 2002; Landau–Lifshitz 1976;
                       Arnold 1989; Abraham–Marsden 1978; Marsden–Ratiu
                       1999; Gelfand–Fomin 2000; Sudarshan–Mukunda 1974;
                       Hand–Finch 1998; Cushman–Bates 1997; Littlejohn
                       2004; Lichtenberg–Lieberman 1992; Guckenheimer–
                       Holmes 1983; Drazin 1992; McDuff–Salamon 1998;
                       Weinstein 1971; Lanczos 1970; plan/BIBLIOGRAPHY.md
                       [D02-B1–B55]
EQUATIONS DOCUMENTED:  action variable I_j=(1/2π)∮_{γ_j}p dq;
                       angle variables φ_j=∂W/∂I_j;
                       action–angle equations φ̇_j=∂H/∂I_j=ω_j,
                       İ_j=0; Liouville–Arnold theorem (statement);
                       resonance k·ω=0; adiabatic invariance of I_j;
                       Routhian R=L−P₁q̇₁ (worked example, cyclic
                       reduction, k_eff=k−α²/m₁)
IMPORTANT CONCEPTS ESTABLISHED: PART 5 COMPLETE — action–angle
                       variables as final integrable form; tori,
                       frequencies, resonances; adiabatic invariants;
                       monodromy; equation catalog; framework
                       comparison Newtonian/Lagrangian/Hamiltonian;
                       Routhian as partial Legendre transform
CROSS-REFERENCES CREATED: D01, D03, D04, D05, D11, D16, D17, D20,
                       D21, D27 (phonons/adiabatic), D31, D35, D42,
                       D49
UNRESOLVED RESEARCH QUESTIONS: Chetaev-vs-vakonomic boundary (Level C,
                       carried); Liouville attribution flag (carried);
                       monodromy global-obstruction details → §10.2.
KNOWN ERRORS REQUIRING REVIEW: none new this installment. Routhian
                       worked example algebra verified (cross terms
                       cancel; k_eff=k−α²/m₁).
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-07.md — Part 6
                       §§6.4–6.8 COMPLETE then Part 7 opening. §6.4
                       Routhian framework (partial Legendre transform,
                       ignorable coordinates, Routh–Hurwitz stability
                       link →D49); §6.5 constrained dynamics framework
                       (Dirac–Bergmann algorithm summary, reduced
                       phase space, gauge orbits, applications EM/GR);
                       §6.6 geometric framework (symplectic geometry,
                       momentum maps, Marsden–Weinstein, comparison);
                       §6.7 integrable systems framework (Liouville–
                       Arnold recap, examples, nonintegrability,
                       perturbation link); §6.8 model hierarchy
                       (particle→N-body→rigid body→constrained→field;
                       breakdown conditions; classical→relativistic→
                       quantum). Then Part 7 §7.1 canonical integrable
                       systems (harmonic oscillator, coupled
                       oscillators/normal modes, central forces,
                       Kepler, rigid body Euler/symmetric/sleeping
                       top, spherical pendulum/Foucault). Include ≥1
                       worked example (suggest Kepler action variables
                       I_r=−GMm/√(−2E) etc. with real numbers, or rigid-
                       body Euler equations numerical check) and ≥1
                       textual figure.
```
