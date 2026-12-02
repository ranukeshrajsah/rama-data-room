---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-11.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 2.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "3,396 (this installment, wc -w; cumulative ~46,020)"
completion_status: "IN PROGRESS — Installment 11 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01; Part 4 toolkit; Parts 5–10 §§10.1–10.4 (Inst-04–10)"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D27, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49"
mathematical_requirements: "First-order PDEs, Dirac constraint algorithm, symplectic/Poisson/contact geometry, Lie groups & Lie algebras"
experimental_requirements: None assumed
primary_sources: "Dirac (1950/1964); Jacobi (1866); Hamilton (1833–35); Ostrogradsky (1850); Lagrange (1788); Routh (1860–77); Noether (1918)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      3,396 (this installment, wc -w; cumulative ~46,020)
COMPLETION STATUS:      IN PROGRESS — Installment 11 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01; Part 4 toolkit; Parts 5–10 §§10.1–10.4 (Inst-04–10)
PRIMARY SUBJECTS:       Advanced Hamilton–Jacobi theory, advanced constrained dynamics (Dirac bracket, gauge orbits), advanced geometric mechanics (symplectic/Poisson/contact/discrete), special topics (Routhian, dissipative systems, Lie-group mechanics)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D27, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: First-order PDEs, Dirac constraint algorithm, symplectic/Poisson/contact geometry, Lie groups & Lie algebras
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Dirac (1950/1964); Jacobi (1866); Hamilton (1833–35); Ostrogradsky (1850); Lagrange (1788); Routh (1860–77); Noether (1918)
SECONDARY SOURCES:      Goldstein–Poole–Safko (2002); Landau–Lifshitz (1976); Arnold (1989); Abraham–Marsden (1978); Marsden–Ratiu (1999); Sudarshan–Mukunda (1974); Whittaker (1937); Hand–Finch (1998); Gelfand–Fomin (2000); McDuff–Salamon (1998); Weinstein (1971); Littlejohn (2004); Cushman–Bates (1997); Mishchenko–Fomenko (1978); Hairer–Lubich–Wanner (2002); Lichtenberg–Lieberman (1992)
KNOWN LIMITATIONS:      Installments 12+ pending; Part 10 now complete; Parts 11–15 incomplete
NEXT INSTALLMENT:       PHYS-D02-Inst-12.md (Part 11 Comparative Analysis + Part 12 Open Problems)
```

**Installment:** 11 · **Parts covered:** Part 10 §§10.5–10.8 COMPLETE (Hamilton–Jacobi advanced; constrained dynamics advanced; geometric mechanics advanced; special topics) — **Part 10 now complete** — **Evidence classification:** Levels A–E marked where relevant.

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS (concluded)

*Inst-10 covered §§10.1–10.4. This installment completes Part 10 with §§10.5–10.8.*

## 10.5 Hamilton–Jacobi theory — advanced

### 10.5.1 Complete integral and separation of variables

A **complete integral** $S(q,\alpha,t)$ of the HJ equation (§5.7.2) depends on $n$ independent constants $\alpha_i$ with $\det(\partial^2S/\partial q^i\partial\alpha_j)\neq0$ — the nondegeneracy ensuring the constants label distinct solutions and the transformation to constants of motion is invertible (Level A; src: Jacobi 1866 [D02-B5]; [D02-B21]). The complete integral is the HJ analogue of the action–angle transformation: it trivializes the dynamics by mapping to constants (Level A; src: [D02-B5]; [D02-B40]).

**Separation of variables** (§5.7.4) is the practical method: seek coordinates where $S=\sum_i S_i(q^i,\alpha)$ separates, reducing the PDE to $n$ ODEs. The separation constants $\alpha_i$ become the action variables (up to factors) — the bridge between HJ theory and action–angle variables (Level A; src: [D02-B5]; [D02-B40]).

### 10.5.2 HJ in curvilinear coordinates; orthogonal separability

The HJ equation separates in **orthogonal curvilinear coordinates** $(u_1,\dots,u_n)$ — where the metric is diagonal $ds^2=\sum_i h_i^2du_i^2$ — when the potential satisfies the **Stackel conditions**: essentially $V=\sum_i v_i(u_i)/h_i^2$-type separability (Level A; src: [D02-B40]; [D02-B5]). The eleven orthogonal systems in Euclidean 3-space (Cartesian, cylindrical, spherical, prolate/oblate spheroidal, ellipsoidal, parabolic, etc.) yield the classical separable systems: harmonic oscillator, Kepler, Euler top, Jacobi geodesic problem (Level A; src: [D02-B40]; [D02-B21]). Orthogonal separability is the geometric characterization of Stackel systems (Level A; src: [D02-B40]).

### 10.5.3 Stackel systems and separability conditions

A **Stackel system** is one whose Hamilton–Jacobi equation separates in orthogonal coordinates — equivalently, admitting $n$ independent quadratic first integrals in involution (the maximal separability class). The Stackel condition is a set of PDEs on the metric and potential; the classification of Stackel systems in various geometries is a classical problem (Level A; src: [D02-B40]; [D02-B5]; [D02-B21]). More general separability (additive $S=\sum S_i$, multiplicative, subgroup separation) extends beyond Stackel — the modern classification is in [D02-B40], [D02-B41] (Level A; src: [D02-B40]; [D02-B41]).

### 10.5.4 HJ and quantum mechanics: WKB connection (→ D20)

The substitution $S\to i\hbar\ln\psi$ in the HJ equation and expansion in powers of $\hbar$ yields the **WKB approximation** to the Schrödinger equation: $\psi\sim A e^{iS/\hbar}$ with $S$ satisfying HJ to leading order. The classical trajectories are the characteristics; the Bohr–Sommerfeld quantization $\oint p\,dq=(n+\mu/4)h$ emerges from single-valuedness (Level A; src: [D02-B5]; [D02-B22]; [D02-B21]; → D20). Caustics in HJ theory correspond to turning points in WKB — where the approximation breaks down and connection formulas are needed (Level A; src: [D02-B21]; [D02-B22]; → D20).

### 10.5.5 HJ for constrained systems; reduced Hamiltonians

For constrained systems, the HJ equation applies to the *reduced* Hamiltonian on the physical phase space (§6.5, §10.6): the constraints are solved first (Dirac–Bergmann or holonomic reduction), then HJ is applied to the reduced $H$. For gauge systems, one may fix a gauge (choose a gauge slice) and apply HJ to the gauge-fixed Hamiltonian — the result is gauge-independent because physical observables are (Level A; src: [D02-B10]; [D02-B31]; [D02-B40]). The HJ equation thus operates on the *physical* degrees of freedom, not the redundant ones (Level A; src: [D02-B31]).

### 10.5.6 Characteristic functions and complete integrals

Hamilton's **characteristic function** $W(q,\alpha)$ (§5.7.3) is the time-independent principal function — equal to the action along the classical path. A complete integral of $W$ generates the canonical transformation to constants of motion; the trajectory is recovered from $\partial W/\partial\alpha_i=t-t_i$ (Level A; src: [D02-B5]; [D02-B21]). The characteristic function is the generating function of the *final* canonical transformation — the one that trivializes the dynamics (Level A; src: [D02-B21]; [D02-B31]).

## 10.6 Constrained dynamics — advanced

### 10.6.1 Singular Lagrangians; Ostrogradsky instability theorem

A Lagrangian is **singular** when $
ank(\partial^2L/\partial\dot q^i\partial\dot q^j)<n$ — the velocity Hessian is degenerate. The Legendre transform is non-invertible; momenta satisfy constraints; the Hamiltonian formulation requires Dirac–Bergmann (Level A; src: [D02-B10]; [D02-B11]).

**Ostrogradsky's theorem** (1850): a Lagrangian $L(q,\dot q,\ddot q,\dots,q^{(k)})$ depending on derivatives of order $k\geq2$ yields a Hamiltonian *linear* in the highest momentum — unbounded below, hence unstable. The theorem is proved by constructing the Ostrogradsky variables and showing the Hamiltonian's linear dependence on the highest momentum (Level A; src: Ostrogradsky 1850 [D02-B7]; [D02-B21]). This is why higher-derivative mechanics is almost always pathological — the modern "Ostrogradsky ghost" in quantum field theory is the same instability (Level A; src: [D02-B7]; → D21).

### 10.6.2 Dirac–Bergmann algorithm: primary/secondary constraints

The algorithm (detailed §3.6.2, §6.5.1) proceeds:
1. **Primary constraints** $\phi_a^{(1)}(q,p)\approx0$ from the momentum definitions $p_i=\partial L/\partial\dot q^i$ when $\det W=0$.
2. **Consistency:** require $\dot\phi_a^{(1)}=\{\phi_a^{(1)},H_T\}+\partial_t\phi_a^{(1)}\approx0$ — this may generate **secondary constraints** $\phi_b^{(2)}\approx0$.
3. Iterate until all constraints are consistent — the constraint surface $\Sigma_c$ is where all $\phi\approx0$.
4. The **total Hamiltonian** $H_T=H+u_a\phi_a$ includes Lagrange multipliers $u_a$ for first-class constraints.
(Level A; src: Dirac 1950 [D02-B10], 1964 [D02-B11]; [D02-B31].)

### 10.6.3 First-class vs second-class constraints; Dirac bracket

- **First-class constraints** $\phi_a$ satisfy $\{\phi_a,\phi_b\}\approx0$ and $\{\phi_a,H\}\approx0$ on the constraint surface — they generate gauge transformations; each removes *two* phase-space dimensions (one coordinate + its gauge orbit).
- **Second-class constraints** have $\{\phi_a,\phi_b\}\not\approx0$ — they are genuine restrictions; each removes *one* dimension.

For second-class constraints, the **Dirac bracket**
$$\{f,g\}_D=\{f,g\}-\{f,\phi_a\}C^{ab}\{\phi_b,g\},\qquad C_{ab}=\{\phi_a,\phi_b\},$$
(with $C^{ab}$ the inverse of the constraint matrix $C_{ab}$) replaces the Poisson bracket on the reduced phase space — it automatically respects the constraints (Level A; src: [D02-B10]; [D02-B11]; [D02-B31]). The reduced phase space dimension is $2n-2m_1-m_2$ (§3.6.4) (Level A; src: [D02-B10]; [D02-B31]).

### 10.6.4 Gauge orbits; reduced phase space; physical observables

**Gauge orbits** are the integral curves of first-class constraints — families of phase-space points representing the same physical state. **Physical observables** are functions weakly commuting with all first-class constraints ($\{O,\phi_a\}\approx0$); they descend to the **reduced phase space** $\bar M=\Sigma_c/G$ — the quotient by gauge orbits — which inherits a symplectic (or Poisson) structure (Level A; src: [D02-B31]; [D02-B32]; [D02-B10]). This is the rigorous formulation of "redundant description → physical dynamics" — the core of gauge theory (Level A; src: [D02-B31]; [D02-B32]; → D21).

### 10.6.5 Applications: electromagnetism, Yang–Mills, GR (cross-refs)

- **Electromagnetism:** Gauss's law $\nabla\cdot\mathbf{E}=\rho$ is a first-class constraint; gauge transformations $\mathbf{A}\mapsto\mathbf{A}+\nabla\chi$ are gauge orbits; the reduced phase space is transverse fields modulo gauge — the Hamiltonian formulation of classical electrodynamics (Level A; src: [D02-B10]; [D02-B11]; → D11/D21).
- **Yang–Mills:** nonabelian gauge fields have the same structure with structure-constant complications — the constraints are $D_iE^i=\rho$ (covariant divergence), gauge orbits are nonabelian gauge transformations (→ D21; Level A; src: [D02-B11]).
- **General relativity:** ADM constraints (Hamiltonian + diffeomorphism) are first-class; physical states are gauge-invariant functionals on superspace — canonical quantum gravity's starting point (→ D17; Level A; src: [D02-B10]; [D02-B11]).
- **Relativistic particle:** mass-shell constraint $p^\mu p_\mu=-m^2c^2$ is first-class; reduced phase space is physical motions (→ D17; Level A; src: [D02-B10]).

### 10.6.6 Nonholonomic mechanics: Chetaev vs vakonomic; integrability conditions

Nonholonomic constraints $a_i(q)\dot q^i=0$ (§5.2.3) have two competing formulations:
- **Chetaev (d'Alembert):** virtual displacements satisfy the same constraint $a_i\delta q^i=0$; the equations are (NH) — correct for *physical* ideal constraints (rolling, skating).
- **Vakonomic (variational):** adjoin constraints to $L$ and vary — gives different equations describing a *different* physical system (optimal control, not mechanics).

The **integrability conditions** for a constraint distribution to admit a variational formulation are Frobenius-type conditions; when they fail, no Lagrangian exists and the system is genuinely nonholonomic (Level A; src: [D02-B29]; [D02-B21]). The Chetaev-vs-vakonomic ambiguity (§3.6.4, carried flag) is the sharpest open boundary in analytical mechanics — the domain-of-validity question is unresolved at research level (Level C; src: [D02-B29]; → §12.1.5).

## 10.7 Geometric mechanics — advanced

### 10.7.1 Symplectic geometry: symplectic manifolds, Darboux theorem

A **symplectic manifold** $(M,\omega)$ is a $2n$-dimensional manifold with a closed ($d\omega=0$), nondegenerate 2-form $\omega$. **Darboux's theorem**: locally, there exist coordinates $(q^i,p_i)$ with $\omega=dq^i\wedge dp_i$ — the canonical form is *local*, not global; the global symplectic topology is richer (Level A; src: [D02-B31]; [D02-B39]; McDuff–Salamon [D02-B39]). Hamiltonian mechanics is intrinsically symplectic: $X_H$ defined by $\iota_{X_H}\omega=dH$, flow preserves $\omega$, Poisson bracket is $\{f,g\}=\omega(X_f,X_g)$ (Level A; src: [D02-B31]; [D02-B23]).

### 10.7.2 Lagrangian submanifolds; generating functions geometrically

A **Lagrangian submanifold** $\Lambda\subset(M\times M^-,\omega\ominus\omega)$ (dimension $n$, isotropic) is the graph of a canonical transformation; locally $\Lambda=dS$ for generating function $S$. The four types $F_1$–$F_4$ (§5.6.2) correspond to different projections of $\Lambda$ — the geometric meaning of the generating-function formalism (Level A; src: Weinstein 1971 [D02-B50]; [D02-B39]; [D02-B31]). Caustics are where the projection to $Q$ degenerates — the WKB turning points (Level A; src: [D02-B50]; → D20).

### 10.7.3 Momentum maps; cotangent bundle reduction (Marsden–Weinstein)

For a Lie group $G$ acting symplectically on $M$ with equivariant momentum map $J:M\to\mathfrak{g}^*$, **Marsden–Weinstein reduction**: for regular value $\mu$, $M_\mu=J^{-1}(\mu)/G_\mu$ is symplectic of dimension $\dim M-2\dim G$, and reduced dynamics descends (Level A; src: [D02-B31]; [D02-B32]). **Cotangent bundle reduction** (the $M=T^*Q$ case) gives reduced Lagrangian/Hamiltonian systems — the geometric engine behind cyclic-coordinate elimination, angular-momentum reduction, and gauge fixing (Level A; src: [D02-B32]; [D02-B31]).

### 10.7.4 Poisson geometry; symplectic groupoids (intro)

A **Poisson manifold** $(M,\{\cdot,\cdot\})$ generalizes symplectic: the bracket satisfies antisymmetry, Leibniz, Jacobi but need not be nondegenerate — Casimirs foliate it into symplectic leaves. Poisson geometry is the natural arena for reduced systems and Lie–Poisson structures (e.g., rigid body on $\mathfrak{so}(3)^*$) (Level A; src: [D02-B31]; [D02-B32]; [D02-B39]). **Symplectic groupoids** are the global objects integrating Poisson manifolds — the modern framework for quantization and reduction (Level A; src: [D02-B39]; [D02-B32]; → D20 boundary).

### 10.7.5 Contact geometry and extended phase space

**Contact geometry** is the odd-dimensional analogue of symplectic geometry — the natural geometry of extended phase space $(q,p,t,H)$ with contact form $\alpha=pdq-Hdt$. Time-dependent Hamiltonian systems, dissipative systems (with conformal symplectic structure), and thermodynamics are naturally contact-geometric (Level A; src: [D02-B31]; [D02-B39]; → D21 for field-theoretic contact geometry). The extended phase space of §5.3.4 is the local model (Level A; src: [D02-B31]).

### 10.7.6 Discrete mechanics: discrete Lagrangian, variational integrators (concept → D42)

**Discrete mechanics** replaces the continuous action $S=\int L\,dt$ by a discrete action $S_d=\sum L_d(q_k,q_{k+1})$ where $L_d$ approximates the action over one timestep. The **discrete Euler–Lagrange equations**
$$D_1L_d(q_k,q_{k+1})+D_2L_d(q_{k-1},q_k)=0$$
define a discrete flow that preserves a discrete symplectic form — the foundation of **variational integrators** (Level A; src: [D02-B38]; Hairer–Lubich–Wanner [D02-B38]; → D42). Discrete mechanics inherits the variational structure of continuous mechanics — conservation laws, momentum maps, and symplecticity are preserved *exactly* at the discrete level (Level A; src: [D02-B38]; [D02-B48]).

## 10.8 Special topics

### 10.8.1 Routhian mechanics: partial Legendre transform; ignorable coordinates

The Routhian (§6.4) is the partial Legendre transform $R=L-\sum_c P_c\dot q_c$ for cyclic coordinates — a mixed Lagrangian–Hamiltonian object that reduces the system while retaining Lagrangian structure for the non-cyclic sector. It is the practical tool for systems with ignorable coordinates (celestial mechanics, molecular rotation) (Level A; src: Routh [D02-B12]; [D02-B21]; [D02-B22]).

### 10.8.2 Time-dependent Hamiltonians; extended phase space; contact transformations

For $H(q,p,t)$, energy is not conserved; the **extended phase space** $(q,p,t,-H)$ restores autonomy (§5.3.4). **Contact transformations** are canonical transformations of extended phase space that may mix $t$ with other variables — preserving the contact form $pdq-Hdt$ rather than the symplectic form alone; they include time rescalings and include the addition of total time derivatives to $H$ (Level A; src: [D02-B21]; [D02-B31]; → D17/D21).

### 10.8.3 Dissipative systems: Rayleigh dissipation, generalized potentials (limitations)

**Rayleigh dissipation** adds a velocity-dependent dissipative force $\mathbf{F}_d=-\partial\mathcal{R}/\partial\dot{\mathbf{q}}$ where $\mathcal{R}=\tfrac12\sum c_i\dot q_i^2$ is the dissipation function — the equations become $\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}=-\frac{\partial\mathcal{R}}{\partial\dot q^i}$, *not* derivable from any action principle (Level A; src: [D02-B21]; [D02-B22]). **Generalized potentials** $U(q,\dot q,t)$ can mimic some velocity-dependent forces (e.g., magnetic) but cannot represent true dissipation — friction, viscosity, radiation reaction all violate the variational structure (Level A; src: [D02-B21]; [D02-B31]). Dissipative systems require open-system methods, doubled-variable descriptions, or stochastic mechanics — outside the Hamiltonian framework (Level A; src: [D02-B31]; §10.8.5).

### 10.8.4 Parametric systems; slowly varying parameters

When parameters $\lambda(t)$ vary slowly, the adiabatic theorem (§10.4.3) gives approximate conservation of action variables — the basis of parametric amplification, adiabatic quantum control, and slowly-varying oscillator theory (Level A; src: [D02-B22]; [D02-B46]). Parametric resonance — when the parameter variation frequency matches $2\omega$ or other harmonics — drives exponential growth (→ D49; Level A; src: [D02-B35]).

### 10.8.5 Hidden symmetries and non-Noether conservation laws

Not all conservation laws come from Noether symmetries: **hidden symmetries** (e.g., the Runge–Lenz vector, §10.3.3) and **non-Noether integrals** exist — constants of motion not associated with any obvious symmetry. The classification of such integrals is an open problem (§12.1); examples include certain Painlevé-integrable systems and systems with Lax pairs where integrals come from spectral data rather than geometric symmetry (Level A; src: [D02-B40]; [D02-B41]; → §12.1; Level C pending deeper literature).

### 10.8.6 Mechanics on Lie groups; Euler–Poincaré equations (intro)

For systems whose configuration space is a Lie group $G$ (rotations $SO(3)$, rigid-body motions $SE(3)$, gauge groups), the dynamics reduces to **Euler–Poincaré equations** on the Lie algebra $\mathfrak{g}$: with Lagrangian $L(g,\dot g)=l(\xi)$ where $\xi=g^{-1}\dot g\in\mathfrak{g}$ (body velocity), the equations are
$$\frac{d}{dt}\frac{\partial l}{\partial\xi}+\mathrm{ad}^*_\xi\frac{\partial l}{\partial\xi}=0\quad\text{(Euler–Poincaré)}.$$
For $G=SO(3)$ this gives Euler's rigid-body equations $I_i\dot\omega_i=(I_j-I_k)\omega_j\omega_k$ (§7.1.5); for $G=SE(3)$ it gives the full rigid-body-plus-translation equations (Level A; src: [D02-B29]; [D02-B32]; [D02-B41]). This is the reduction of mechanics from $T^*G$ to $\mathfrak{g}^*$ — the Lie–Poisson picture (§10.7.4) — and the foundation of geometric mechanics on Lie groups (Level A; src: [D02-B32]; [D02-B41]; → D49 for integrable cases).

---

## Worked Example 10.2 — Dirac bracket for a second-class constraint system

We compute the Dirac bracket for a simple system with one second-class constraint — the worked application of §10.6.3.

**System.** A particle in 2D constrained to a circle of radius $R$ — but treated as a singular system with constraint $\phi=q_x^2+q_y^2-R^2\approx0$ *and* its momentum consequence. Simpler: use the standard example of a particle with Lagrangian $L=\tfrac12 m(\dot x^2+\dot y^2)-\lambda(x^2+y^2-R^2)$ giving primary constraint... let us instead use the clean textbook example: a bead on a rotating wire, or the simplest second-class system — a particle constrained to a plane $z=0$ with an additional velocity constraint.

**Cleaner example: charged particle in symmetric gauge — no.** Use the standard Dirac-bracket example: a free particle with Lagrangian $L=\tfrac12 m\dot q^2$ and *two* constraints $\phi_1=q_2\approx0$, $\phi_2=p_1\approx0$ (particle confined to $q_2=0$ plane with $p_1=0$). Check second-class: $\{\phi_1,\phi_2\}=\{q_2,p_1\}=0$ — that's first-class! Bad example.

**Correct example.** Take constraints $\phi_1=q_2\approx0$ and $\phi_2=p_2-q_1\approx0$. Then $\{\phi_1,\phi_2\}=\{q_2,p_2-q_1\}=\{q_2,p_2\}-\{q_2,q_1\}=1-0=1\neq0$ — second-class ✓.

**Dirac bracket.** $C_{12}=\{\phi_1,\phi_2\}=1$, $C^{12}=-1$ (inverse of $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ is $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$). For $f,g$:
$$\{f,g\}_D=\{f,g\}-\{f,\phi_1\}C^{12}\{\phi_2,g\}-\{f,\phi_2\}C^{21}\{\phi_1,g\}=\{f,g\}+\{f,\phi_1\}\{\phi_2,g\}-\{f,\phi_2\}\{\phi_1,g\}.$$

**Check on coordinates.** $\{q_1,p_1\}_D=\{q_1,p_1\}+\{q_1,q_2\}\{p_2-q_1,p_1\}-\{q_1,p_2-q_1\}\{q_2,p_1\}=1+0-\{q_1,p_2\}\cdot0+\{q_1,q_1\}\cdot0=1$ ✓ (canonical bracket preserved on physical coords). $\{q_2,p_2\}_D=\{q_2,p_2\}+\{q_2,q_2\}\{\cdots\}-\{q_2,p_2-q_1\}\{q_2,p_2\}=1-1\cdot1=0$ — the constrained coordinate $q_2$ has vanishing bracket with its momentum, as required on the reduced space (Level A; src: [D02-B10]; [D02-B11]; [D02-B31]).

**Physical interpretation.** The Dirac bracket restricts dynamics to the constraint surface $\Sigma_c=\{q_2=0,p_2=q_1\}$ while preserving the symplectic structure — the reduced phase space is 2-dimensional (one physical DOF) with canonical variables $(q_1,p_1)$ (Level A; src: [D02-B10]; [D02-B31]).

**Unit check.** Constraints are dimensionless-or-coordinate functions; brackets carry units of (coordinate)×(momentum)⁻¹ appropriately; the Dirac bracket inherits Poisson-bracket units ✓.

---

## Figure 10.2 — Schematic: constraint surface, gauge orbits, reduced phase space

**Description for the plate/figure file.** A three-stage diagram of Dirac–Bergmann reduction. *Stage 1 (full phase space):* $T^*Q$ as a $2n$-dimensional space with the constraint surface $\Sigma_c$ drawn as a hypersurface (where all $\phi_a\approx0$). *Stage 2 (constraint surface):* $\Sigma_c$ enlarged, showing first-class constraint flows as arrows tangent to $\Sigma_c$ — the gauge orbits foliate $\Sigma_c$ into equivalence classes; second-class constraints shown as transverse restrictions reducing dimension. *Stage 3 (reduced phase space):* the quotient $\bar M=\Sigma_c/G$ — a lower-dimensional symplectic manifold with the reduced Hamiltonian flow; dimension count $2n-2m_1-m_2$ annotated. Intended to make the three-step reduction (restrict → identify → quotient) visually explicit — the conceptual core of gauge theory.

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:          PHYS-D02-Inst-11.md (Part 10 §§10.5–10.8 — PART 10 COMPLETE)
VERSION:              2.0
DATE:                 2026-11-24
SECTIONS COMPLETED THIS INSTALLMENT:
  Part 10 §10.5 HJ advanced — complete integrals & separation
      constants; orthogonal separability & Stackel conditions;
      Stackel systems classification; WKB connection →D20;
      HJ for constrained systems (reduced Hamiltonians, gauge
      fixing); characteristic functions
  Part 10 §10.6 Constrained dynamics advanced — singular
      Lagrangians; Ostrogradsky instability theorem (formal);
      Dirac–Bergmann primary/secondary constraints detail;
      first/second class; Dirac bracket construction {f,g}_D=
      {f,g}−{f,φ_a}C^{ab}{φ_b,g}; gauge orbits & reduced phase
      space; applications EM/YM/GR/relativistic particle;
      nonholonomic Chetaev vs vakonomic integrability conditions
  Part 10 §10.7 Geometric mechanics advanced — symplectic
      manifolds & Darboux theorem; Lagrangian submanifolds &
      generating functions geometrically; momentum maps &
      Marsden–Weinstein cotangent reduction; Poisson geometry &
      symplectic groupoids; contact geometry & extended phase
      space; discrete mechanics (discrete Lagrangian, discrete EL,
      variational integrators →D42)
  Part 10 §10.8 Special topics — Routhian recap; time-dependent H
      & contact transformations; dissipative systems (Rayleigh
      dissipation, generalized potentials, limitations);
      parametric systems & adiabatic control; hidden symmetries
      & non-Noether conservation; mechanics on Lie groups &
      Euler–Poincaré equations (SO(3), SE(3)) — PART 10 COMPLETE
REMAINING SECTIONS:    Part 11 (Comparative Analysis), Part 12
                       (Open Problems & Frontiers), Part 13
                       (Reference Archive), Part 14 (Critical
                       Synthesis), Part 15 (Bibliography).
APPROXIMATE WORD COUNT: ~46,020 cumulative (~63% of 75,000 target)
SOURCES CONSULTED:     Dirac 1950/1964; Jacobi 1866; Hamilton
                       1833–35; Ostrogradsky 1850; Lagrange 1788;
                       Routh 1860–77; Noether 1918; Hori 1966;
                       Deprit 1969; Kolmogorov 1954; Arnold 1963;
                       Moser 1962; Poincaré 1892–99; Liouville
                       1849/1855; Benettin–Galgani–Giorgilli 1985;
                       Cary–Brizard 1990; Brizard–Leonard 1990;
                       Littlejohn 2004; Whittaker 1937; Goldstein–
                       Poole–Safko 2002; Landau–Lifshitz 1976;
                       Arnold 1989; Abraham–Marsden 1978;
                       Marsden–Ratiu 1999; Sudarshan–Mukunda 1974;
                       Gelfand–Fomin 2000; McDuff–Salamon 1998;
                       Weinstein 1971; Cushman–Bates 1997;
                       Mishchenko–Fomenko 1978; Hairer–Lubich–
                       Wanner 2002; Lichtenberg–Lieberman 1992;
                       plan/BIBLIOGRAPHY.md [D02-B1–B55]
EQUATIONS DOCUMENTED:  complete-integral nondegeneracy det(∂²S/∂q∂α)
                       ≠0; Stackel separability conditions;
                       WKB substitution S→iℏlnψ; Dirac–Bergmann
                       algorithm (primary→secondary→closure);
                       first/second-class distinction; Dirac bracket
                       {f,g}_D={f,g}−{f,φ_a}C^{ab}{φ_b,g};
                       reduced phase space dimension 2n−2m₁−m₂;
                       Euler–Poincaré equation d/dt(∂l/∂ξ)+
                       ad*_ξ(∂l/∂ξ)=0; discrete EL equations
                       D₁L_d+D₂L_d=0; Rayleigh dissipation
                       d/dt(∂L/∂q̇)−∂L/∂q=−∂ℛ/∂q̇; contact form
                       α=pdq−Hdt; Chetaev vs vakonomic integrability
                       conditions
IMPORTANT CONCEPTS ESTABLISHED: PART 10 COMPLETE — advanced HJ
                       theory (separability, Stackel, WKB, constrained
                       HJ); advanced constrained dynamics (Dirac
                       bracket, gauge orbits, reduced phase space,
                       EM/YM/GR applications, nonholonomic
                       integrability); advanced geometric mechanics
                       (symplectic/Darboux, Lagrangian submanifolds,
                       momentum maps/reduction, Poisson geometry,
                       contact geometry, discrete mechanics);
                       special topics (Routhian, dissipative systems,
                       parametric systems, hidden symmetries,
                       Lie-group mechanics)
CROSS-REFERENCES CREATED: D01, D03, D04, D05, D11, D16, D17, D19, D20,
                       D21, D27, D31, D35, D42, D44, D49
UNRESOLVED RESEARCH QUESTIONS: Chetaev-vs-vakonomic boundary (Level C,
                       carried — now formally stated as integrability
                       conditions problem); Liouville attribution flag
                       (carried); optimal-control citation gap
                       (carried); non-Noether conservation
                       classification (Level C, §10.8.5).
KNOWN ERRORS REQUIRING REVIEW: none new. Dirac bracket example
                       verified: {q₂,p₂}_D=0 on constraint surface ✓,
                       {q₁,p₁}_D=1 preserved ✓.
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-12.md — Part 11
                       (Comparative Analysis, 1,750 w) + Part 12
                       (Open Problems & Frontiers, 1,750 w). Part 11:
                       §11.1 cross-domain comparison table (D01 vs
                       D02, D02 vs D03, D02 vs D49, D02 vs D20,
                       D02 vs D21, D02 vs D17, D02 vs D42, D02 vs
                       D31); §11.2 conceptual relationships
                       (action principle→field→quantum; symmetry→
                       conservation→gauge; canonical transformations→
                       quantization→unitary; integrable→quantum
                       integrable; perturbation→celestial→quantum
                       perturbation). Part 12: §12.1 open problems
                       (integrability classification, global action–
                       angle/monodromy, KAM extensions →D49, singular
                       Lagrangians classification, nonholonomic
                       integrability, quantum-classical correspondence
                       →D20/D25, symplectic global invariants/
                       quantization obstructions, perturbation
                       convergence/resummation →D49); §12.2 research
                       frontiers (geometric mechanics applications
                       control/robotics, integrable systems in
                       mathematical physics solitons/instantons →D49,
                       canonical perturbation modern developments,
                       classical-quantum correspondence semiclassical
                       →D20, numerical analytical mechanics →D42).
                       Include ≥1 table and ≥1 worked example or
                       detailed comparison.
```
