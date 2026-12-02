---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "4,307 (this installment, wc -w; cumulative ~22,568)"
completion_status: "IN PROGRESS — Installment 4 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01 (Newtonian mechanics); PHYS-D03 tools (variational calculus, ODE/PDE theory, differential geometry, Lie theory — Parts 4.1–4.6 already established)"
primary_subjects: "Variational principles, Lagrange's equations, Hamilton's equations, Poisson bracket formalism"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49"
mathematical_requirements: "Variational calculus (Euler–Lagrange equation, second variation), ODE theory, symplectic/Poisson geometry at bundle level"
experimental_requirements: "None assumed; evidence is internal consistency + correspondence with PHYS-D01"
primary_sources: "Lagrange 1788; Hamilton 1833–35; Poisson 1811; Jacobi 1866"
secondary_sources: "Goldstein–Poole–Safko (2002); Landau–Lifshitz (1976); Arnold (1989); Abraham–Marsden (1978); Marsden–Ratiu (1999); Gelfand–Fomin (2000); Lanczos (1970); Fasano–Marmi (2006); Hand–Finch (1998)"
known_limitations: "Installments 5+ pending; Parts 5 (partial), 6–15 incomplete"
next_installment: "PHYS-D02-Inst-05.md (Part 5 §§5.5–5.9 — Noether's theorem, canonical transformations, Hamilton–Jacobi, action–angle, equation catalog)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      4,307 (this installment, wc -w; cumulative ~22,568)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01 (Newtonian mechanics); PHYS-D03 tools (variational calculus, ODE/PDE theory, differential geometry, Lie theory — Parts 4.1–4.6 already established)
PRIMARY SUBJECTS:       Variational principles, Lagrange's equations, Hamilton's equations, Poisson bracket formalism
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Variational calculus (Euler–Lagrange equation, second variation), ODE theory, symplectic/Poisson geometry at bundle level
EXPERIMENTAL REQUIREMENTS: None assumed; evidence is internal consistency + correspondence with PHYS-D01
PRIMARY SOURCES:        Lagrange 1788; Hamilton 1833–35; Poisson 1811; Jacobi 1866
SECONDARY SOURCES:      Goldstein–Poole–Safko (2002); Landau–Lifshitz (1976); Arnold (1989); Abraham–Marsden (1978); Marsden–Ratiu (1999); Gelfand–Fomin (2000); Lanczos (1970); Fasano–Marmi (2006); Hand–Finch (1998)
KNOWN LIMITATIONS:      Installments 5+ pending; Parts 5 (partial), 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D02-Inst-05.md (Part 5 §§5.5–5.9 — Noether's theorem, canonical transformations, Hamilton–Jacobi, action–angle, equation catalog)
```

**Installment:** 04 · **Parts covered:** Part 5 §§5.1–5.4 (variational principles; Lagrange's equations; Hamilton's equations; Poisson bracket formalism) — Part 5 partially complete — **Evidence classification:** Levels A–E marked where relevant.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (begun)

*This part states the equations of analytical mechanics as precise mathematical objects — derivations, assumptions, hypotheses — building on Part 4's toolkit. Part 5 concludes in the next installment (§§5.5–5.9).*

## 5.1 Variational principles

### 5.1.1 Hamilton's principle: δS = 0 with S = ∫L dt

**Statement.** For a mechanical system with configuration manifold $Q$ and Lagrangian $L:TQ\times\mathbb{R}\to\mathbb{R}$, the physical trajectory $q(t)$, $t\in[t_1,t_2]$, is a stationary point of the **action functional**
$$S[q]=\int_{t_1}^{t_2}L\bigl(q(t),\dot q(t),t\bigr)\,dt,$$
among all $C^2$ paths with the same endpoints $q(t_1),q(t_2)$: $\delta S=0$ for all compactly supported variations $\delta q$ vanishing at the endpoints (Level A; src: Gelfand–Fomin 2000 [D02-B33]; Lanczos 1970 [D02-B55]; Abraham–Marsden [D02-B31]).

**Derivation.** Vary $q\to q+\epsilon\eta$ with $\eta(t_1)=\eta(t_2)=0$. Then
$$\delta S=\int_{t_1}^{t_2}\left(\frac{\partial L}{\partial q^i}\eta^i+\frac{\partial L}{\partial\dot q^i}\dot\eta^i\right)dt
=\int_{t_1}^{t_2}\left(\frac{\partial L}{\partial q^i}-\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}\right)\eta^i\,dt+\left[\frac{\partial L}{\partial\dot q^i}\eta^i\right]_{t_1}^{t_2}.$$
The boundary term vanishes by the endpoint condition, and since $\eta^i$ is arbitrary in the interior, the fundamental lemma of the calculus of variations yields the Euler–Lagrange equations
$$\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}=0,\qquad i=1,\dots,n\quad(\mathrm{EL}_i).$$
(We write $\mathrm{EL}_i$ for the $i$-th Euler–Lagrange equation.) (Level A; src: [D02-B33]; [D02-B21]; [D02-B31].)

**Assumptions.** (i) $L$ is $C^2$ on $TQ$ (so that the equations are defined and solutions exist locally); (ii) the varied paths share fixed endpoints — the principle constrains *configurations*, not momenta; (iii) the action is finite along all compared paths (automatic for mechanical $L$ on compact time intervals); (iv) no nonholonomic constraints — constrained systems require the d'Alembert modification of §5.2.2–5.2.3, not a naive application (Level A; src: [D02-B31]; [D02-B21]).

**Worked Example 5.1.1 — free particle from Hamilton's principle.** Take $Q=\mathbb{R}$, $L=\tfrac12 m\dot x^2$, $m=2.00\,\mathrm{kg}$. The action $S=\int_{t_1}^{t_2}\tfrac12 m\dot x^2dt$. The Euler–Lagrange equation is $\frac{d}{dt}(m\dot x)=0$, i.e., $\ddot x=0$, giving $x(t)=x_1+v(t-t_1)$ — uniform motion. Direct check of stationarity: for $x(t)=vt$ on $[0,T]$ with $T=1.00\,\mathrm{s}$, $S=\tfrac12(2.00)(1.00)^2(1.00)=1.00\,\mathrm{J\cdot s}$ (units: $\mathrm{kg\cdot m^2/s^2\cdot s=J\cdot s}$ ✓). A nearby path $x_\eta=x+\eta\sin(\pi t/T)$ with $\eta=0.010\,\mathrm{m}$ has $\dot x_\eta=v+\eta(\pi/T)\cos(\pi t/T)$; integrating $\int_0^T\tfrac12 m\dot x_\eta^2dt=\tfrac12 m v^2T+\tfrac12 m\eta^2(\pi/T)^2(T/2)=1.00+\tfrac12(2.00)(10^{-4})(\pi^2)(0.5)=1.00+4.93\times10^{-4}\,\mathrm{J\cdot s}$ — the straight path gives *lower* action than this particular variation, consistent with stationarity at a minimum *for this variation* but not a proof of minimization (see §5.1.4; Level A; src: [D02-B55]).

### 5.1.2 Maupertuis principle: δ∫p dq = 0

For a **time-independent** system with energy $E$, Hamilton's principle restricted to paths of fixed energy and fixed travel time can be recast. Define the **abbreviated action** (Maupertuis action)
$$W_E[q]=\int_{q_1}^{q_2}p_i\,dq^i,\qquad p_i=\frac{\partial L}{\partial\dot q^i},$$
where along the path $p$ is evaluated at the energy $E$. **Maupertuis' principle** states that the physical path of energy $E$ from $q_1$ to $q_2$ extremizes $W_E$ among all paths of the same energy and endpoints — with the travel time determined, not fixed (Level A; src: Lanczos 1970 [D02-B55]; Hand–Finch [D02-B25]; Gelfand–Fomin [D02-B33]).

In Jacobi's form the principle becomes a purely geometric statement: define the **Jacobi metric**
$$ds_J^2=2\bigl(E-V(q)\bigr)\,g_{ij}(q)\,dq^idq^j,$$
for a natural system $L=\tfrac12 g_{ij}\dot q^i\dot q^j-V(q)$ with $g_{ij}$ the mass metric. Physical trajectories of energy $E$ are **geodesics** of this metric, and the travel time is $t=\int ds_J/\sqrt{2(E-V)}$ (Level A; src: [D02-B55]; Arnold 1989 [D02-B23] for the geometric view). The turning points $V(q)=E$ are where the metric degenerates — the classical caustics. Maupertuis' principle is the ancestor of Fermat's principle and the direct bridge to geometrical optics (§5.1.3) and to the Riemannian formulation of mechanics (Level A; src: [D02-B55]).

### 5.1.3 Fermat's principle and the optical-mechanical analogy

Fermat's principle (1662): light travels between two points along the path of **stationary optical path length** $\int n\,ds$ — historically stated as "least time," though again only stationarity holds (Level A; src: history in Lanczos 1970 [D02-B55]; Dijksterhuis 1961 [D02-B51]). Hamilton's great observation (1830s) was that the eikonal equation of optics,
$$\bigl|\nabla S\bigr|^2=n^2(x),$$
is formally identical to the Hamilton–Jacobi equation of mechanics for a natural system at fixed energy, with $n\leftrightarrow\sqrt{2(E-V)}$ and $S$ the eikonal/principal function (Level A; src: Hamilton 1833–35 [D02-B3, B4]; Whittaker 1937 [D02-B20]). Rays in a medium of index $n(x)$ obey the same variational principle as particles in a potential $V(x)$ — the **optical-mechanical analogy**. It is an *analogy of equations*, not an identity of physics: photons and particles differ (dispersion, spin, quantum statistics), and the analogy holds only in the geometrical-optics/high-energy regime (Level A; src: [D02-B20]; [D02-B55]; the "analogy vs identity" debate is treated in §2.7.4).

### 5.1.4 Least-action vs stationary-action

Hamilton's principle requires only $\delta S=0$ — **stationary** action. The action is in general *not* minimized: for the free particle the straight path does minimize, but for systems with conjugate points (§4.1.3) or in sufficiently long time intervals, multiple stationary paths exist and the action is a saddle of the functional (Level A; src: Gelfand–Fomin [D02-B33]; Lanczos [D02-B55]). Jacobi's necessary condition (§4.1.3) says a *minimizing* extremal contains no interior pair of conjugate points; beyond the first conjugate point the extremal is no longer minimizing. The phrase "principle of least action" is thus a historical misnomer — what is fundamental is stationarity, and the second variation decides the nature of the extremum (Level A; src: [D02-B33]; [D02-B55]). This distinction is not pedantry: it is exactly what permits the action to be a Morse function with multiple classical paths — the origin of the multiple-path structure exploited by path integrals (→ D20; Level A; src: [D02-B33]).

### 5.1.5 d'Alembert and Gauss principles

Before Lagrange, d'Alembert (1743) recast Newton's second law as a *static* equilibrium of "effective forces" $\mathbf{F}_i-m_i\ddot{\mathbf{r}}_i$ under ideal constraints — the **d'Alembert principle**: the virtual work of these effective forces vanishes for all virtual displacements consistent with the constraints, $\sum_i(\mathbf{F}_i-m_i\ddot{\mathbf{r}}_i)\cdot\delta\mathbf{r}_i=0$ (Level A; src: Lanczos 1970 [D02-B55]; Dijksterhuis 1961 [D02-B51]). Gauss' principle of least constraint (1829) instead minimizes $\sum_i m_i(\ddot{\mathbf{r}}_i-\mathbf{F}_i/m_i)^2$ — a *true* minimum principle, unlike Hamilton's, but restricted to the instantaneous accelerations rather than the path (Level A; src: [D02-B55]). Hamilton's principle subsumes both: integrating d'Alembert's principle by parts in time and using ideal-constraint orthogonality yields $\delta S=0$; Gauss' principle can be derived from Hamilton's by a Legendre-type transformation in the accelerations (Level A; src: Lanczos [D02-B55]; Whittaker [D02-B20]). The variational hierarchy — Fermat (optics) → Maupertuis/Jacobi (fixed energy, geometry) → Hamilton (fixed endpoints, time) — is a single tower of stationary-action principles (Level A; src: [D02-B55]).

## 5.2 Lagrange's equations

### 5.2.1 Euler–Lagrange equations: derivation and assumptions

The equations
$$\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}=0,\qquad i=1,\dots,n\tag{EL}$$
are second-order ODEs for $q^i(t)$ — Lagrange's equations of motion in their general (possibly constrained-adapted) form. They follow from Hamilton's principle as in §5.1.1; conversely, given any $L\in C^2(TQ)$, (EL) defines a dynamical system — the Lagrangian *is* the dynamics (Level A; src: [D02-B21]; [D02-B31]; [D02-B33]).

**Structural properties.** (i) *Covariance*: (EL) has the same form in every coordinate system — this is the content of Lagrange's "mechanics without figures"; the equations are tensorial on $TQ$ (Level A; src: [D02-B21]; [D02-B23]). (ii) *Second-order character*: solutions are determined by $(q(0),\dot q(0))\in TQ$ — initial-value data live in velocity phase space (Level A; src: [D02-B31]). (iii) *Existence/uniqueness*: if the Hessian $W_{ij}=\partial^2 L/\partial\dot q^i\partial\dot q^j$ is nonsingular (the **regular** case), the equations solve for $\ddot q$ uniquely and Picard–Lindelöf applies (§4.2.1); if $W_{ij}$ is singular we enter the constrained/singular-Lagrangian regime of §10.6 (Level A; src: [D02-B10]; [D02-B31]).

### 5.2.2 With constraints: Lagrange multipliers

For holonomic constraints $f_\alpha(q)=0$, $\alpha=1,\dots,m$, the physical paths satisfy $f_\alpha(q(t))=0$ identically. Rather than eliminating coordinates, one adjoins the constraints to the Lagrangian:
$$L'=L(q,\dot q,t)-\sum_{\alpha=1}^m\lambda_\alpha f_\alpha(q),$$
and applies (EL) to $L'$, treating $\lambda_\alpha$ as additional unknowns fixed by the constraint equations $f_\alpha=0$ (Level A; src: [D02-B21]; [D02-B31]). The term $\lambda_\alpha\nabla f_\alpha$ is the **constraint force** — the force required to keep the system on the constraint manifold; ideal constraints do no virtual work, so they appear only through the multiplier (Level A; src: [D02-B21]; [D02-B22]).

The multiplier method is Lagrange's own 1797–1805 invention (his "method of multipliers"), predating his mechanics treatise and developed for constrained extrema problems (Level A; src: Lagrange 1797 [D02-B2]; Whittaker [D02-B20]). Worked Example 3.2 already computed the pendulum tension by exactly this method — here we note the general structure: $m$ holonomic constraints on $n$ coordinates leave $n-m$ independent degrees of freedom; equivalently the motion is (EL) restricted to the constraint submanifold $Q_c=\{f_\alpha=0\}$, and the multipliers are recovered post hoc from the equations (Level A; src: [D02-B21]).

### 5.2.3 Nonholonomic constraints: Chetaev equations

For **nonholonomic** constraints $a_i(q)\dot q^i=0$ that are not integrable to $f(q)=0$, the multiplier method *fails* — the constraints cannot be adjoined to $L$ because they restrict velocities, not configurations (Level A; src: [D02-B21]; [D02-B29]). The correct procedure (Chetaev's form of the d'Alembert principle) is: take virtual displacements $\delta q$ satisfying the *same linearized constraint* $a_i(q)\delta q^i=0$, require $\delta S=0$ only over such variations, and solve the resulting system
$$\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}=\sum_{\alpha=1}^m\lambda_\alpha\,a^\alpha_i(q),\qquad a^\alpha_i(q)\dot q^i=0,\tag{NH}$$
where the right-hand side is the constraint force, now necessarily along the covector $a^\alpha$ dual to the constraint (the "ideal constraint" assumption; Level A; src: [D02-B21]; [D02-B29]; Chetaev's formulation discussed in Sudarshan–Mukunda [D02-B29] and Landau–Lifshitz [D02-B22]).

A crucial warning: the equations of motion obtained from (NH) are *not* in general the Euler–Lagrange equations of any Lagrangian — nonholonomic systems are genuinely outside the variational framework of §5.1 (they satisfy a d'Alembert-type, not Hamilton-type, principle). The Chetaev-vs-vakonomic ambiguity noted in §3.6.4 is the sharpest form of this failure: the "variational" (vakonomic) equations obtained by adjoining nonintegrable constraints to $L$ describe a *different* physical system (Level C; src: [D02-B29]; flag carried in the continuity record). This is one of the deepest unresolved boundaries in analytical mechanics (§12.1.5).

### 5.2.4 Gauge invariance: L → L + dF/dt

If $F(q,t)$ is any function on $Q\times\mathbb{R}$, replacing
$$L\longmapsto L+\frac{dF}{dt}=L+\frac{\partial F}{\partial q^i}\dot q^i+\frac{\partial F}{\partial t}$$
changes the action by a boundary term: $S\mapsto S+F(q(t_2),t_2)-F(q(t_1),t_1)$, which vanishes under fixed-endpoint variations. Hence $\delta S$ — and therefore the equations of motion — are **unchanged** (Level A; src: [D02-B21]; [D02-B31]). This is the mechanical **gauge freedom** of the Lagrangian: infinitely many Lagrangians describe the same dynamics. The canonical momenta shift as $p_i\mapsto p_i+\partial F/\partial q^i$, and the Hamiltonian shifts by $-\partial F/\partial t$ — the seed of canonical transformations generated by $F$ (§5.6; Level A; src: [D02-B31]). Minimal coupling of electromagnetism ($L=T-q\phi+q\mathbf{A}\cdot\mathbf{v}/c$) is exactly such a gauge choice: different vector potentials related by $\mathbf{A}\mapsto\mathbf{A}+\nabla\chi$ give Lagrangians differing by $d(q\chi/c)/dt$ (Level A; src: [D02-B21]; → D11).

### 5.2.5 Cyclic coordinate theorem

If $L$ does not depend on a coordinate $q^i$ — **cyclic** (or **ignorable**) — then $\partial L/\partial q^i=0$, and (EL) reduces to
$$\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}=0\quad\Longrightarrow\quad p_i=\frac{\partial L}{\partial\dot q^i}=\text{const}.$$
**Cyclic coordinates carry conserved generalized momenta** (Level A; src: [D02-B21]; [D02-B22]). The theorem is the direct ancestor of Noether's theorem (§5.5): invariance of $L$ under translations in $q^i$ implies conservation of its conjugate momentum. The strategy it enables — solve for the cyclic velocity $\dot q^i$ from $p_i=\text{const}$ and substitute back — is the heart of the **Routhian reduction** of §6.4: cyclic coordinates decouple, lowering the effective dimension of the problem (Level A; src: [D02-B21]; Routh [D02-B12]).

### 5.2.6 The energy function and its conservation

Define the **energy function** (Hamiltonian function in Lagrangian guise)
$$h(q,\dot q,t)=\dot q^i\frac{\partial L}{\partial\dot q^i}-L.$$
Along solutions of (EL),
$$\frac{dh}{dt}=\dot q^i\left(\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}\right)-\frac{\partial L}{\partial t}=-\frac{\partial L}{\partial t},$$
so **$h$ is conserved whenever $L$ has no explicit time dependence** (Level A; src: [D02-B21]; [D02-B55]). For a natural system $L=T-V$ with $T$ quadratic in velocities and $V$ velocity-independent, $h=T+V=E$ — the total mechanical energy. In general $h$ need not equal $T+V$ (velocity-dependent potentials, magnetic terms give $h=T+V$ only after accounting for the field energy; Level A; src: [D02-B21]). The result is Noether's theorem for time-translation symmetry in Lagrangian clothing: $\partial_t$-invariance of the *action* is equivalent to $\partial L/\partial t=0$ up to a total derivative, which is exactly the condition for $h$ conservation (Level A; src: [D02-B9]; → §5.5).

## 5.3 Hamilton's equations

### 5.3.1 Legendre transform: H = pᵢq̇ⁱ − L; invertibility

The **Legendre transform** passes from velocity phase space $TQ$ to momentum phase space $T^*Q$: define momenta
$$p_i=\frac{\partial L}{\partial\dot q^i}(q,\dot q,t),$$
and the **Hamiltonian**
$$H(q,p,t)=p_i\dot q^i-L(q,\dot q,t),$$
where on the right-hand side $\dot q$ is understood as a function of $(q,p,t)$ obtained by inverting the momentum relations (Level A; src: [D02-B21]; [D02-B31]).

**Invertibility condition.** The map $\mathbb{F}L:TQ\to T^*Q$, $(q,\dot q)\mapsto(q,p)$, is a local diffeomorphism iff the velocity Hessian is nonsingular:
$$\det\left(\frac{\partial^2 L}{\partial\dot q^i\,\partial\dot q^j}\right)\neq0.\tag{REG}$$
This is the **regularity** condition; when it fails identically, $L$ is **singular** and the Hamiltonian formulation requires Dirac–Bergmann constraints (§3.6, §10.6) (Level A; src: [D02-B10]; [D02-B31]). Even when (REG) holds pointwise, the global invertibility requires the map to be proper — a subtlety that produces **monodromy-type** obstructions in global Hamiltonian mechanics (Level A; src: Cushman–Bates 1997 [D02-B40]).

The transform is involutive up to sign: $L=p_i\dot q^i-H$, and $\partial H/\partial p_i=\dot q^i$ when (REG) holds — velocities and momenta are Legendre-dual (Level A; src: [D02-B31]; [D02-B55]).

### 5.3.2 Canonical equations

Under the Legendre transform, (EL) is equivalent to the **Hamilton equations**
$$\dot q^i=\frac{\partial H}{\partial p_i},\qquad \dot p_i=-\frac{\partial H}{\partial q^i},\qquad i=1,\dots,n.\tag{HE}$$
*Derivation:* $\dot q^i=\partial H/\partial p_i$ holds by construction of the Legendre transform; differentiating $p_i=\partial L/\partial\dot q^i$ in time and using (EL) gives $\dot p_i=\partial L/\partial q^i=-\partial H/\partial q^i$ (Level A; src: [D02-B21]; [D02-B31]). Hamilton's equations are $2n$ first-order ODEs on phase space — the vector field $X_H$ of §4.2.3 — and exhibit the symplectic antisymmetry between coordinates and momenta that the Lagrangian form hides (Level A; src: [D02-B31]).

### 5.3.3 Hamilton's principal function S(q,α,t)

Hamilton sought a solution of (HE) generated by a single function: seek $S(q_1,\dots,q_n,\alpha_1,\dots,\alpha_n,t)$ such that
$$p_i=\frac{\partial S}{\partial q^i},\qquad \beta_i=-\frac{\partial S}{\partial\alpha^i}\ (\text{or }P_i),\qquad H+\frac{\partial S}{\partial t}=0,$$
the last being the **Hamilton–Jacobi equation** (full treatment §5.7). $S$ is Hamilton's **principal function** (action along the classical path); the constants $\alpha_i$ are integration constants playing the role of momenta, and the $\beta_i$ the conjugate coordinates — a canonical transformation to constants of motion generated by $S$ itself (Level A; src: Hamilton 1833–35 [D02-B3, B4]; Jacobi 1866 [D02-B5]; Whittaker [D02-B20]). The characteristic function $W$ for time-independent systems is $S=W(q,\alpha)+Et$ (§5.7.3).

### 5.3.4 Extended phase space; autonomous vs nonautonomous

For explicitly time-dependent $H(q,p,t)$, adjoin $t$ as a coordinate and $-H$ as its conjugate momentum: the extended phase space has coordinates $(q^i,p_i,t,p_t)$ with $p_t=-H$, and the extended Hamiltonian $\mathcal{H}=H(q,p,t)+p_t$ vanishes identically on the physical surface — dynamics becomes an autonomous flow on a $2n+2$-dimensional manifold (Level A; src: [D02-B21]; [D02-B31]). The energy $H$ is then not conserved but its non-conservation equals $\partial H/\partial t$ (equivalently, $p_t$ is conserved trivially). This is the classical ancestor of the contact-geometry formulation (§10.7.5) and of treating time as a dynamical variable in quantum mechanics (→ D20; Level A).

### 5.3.5 Hamilton's equations in arbitrary coordinates

In noncanonical coordinates $z^a$ on phase space (or on a general Poisson manifold), Hamilton's equations take the form
$$\dot z^a=\{z^a,H\}=J^{ab}\frac{\partial H}{\partial z^b},$$
where $J^{ab}=\{z^a,z^b\}$ is the **Poisson tensor** — antisymmetric, satisfying the Jacobi identity $J^{a[b}\partial_b J^{cd]}=0$ (summation with appropriate antisymmetrization). In canonical coordinates $J^{ab}=\begin{pmatrix}0&I\\-I&0\end{pmatrix}$, recovering (HE) (Level A; src: [D02-B31]; [D02-B32]). This tensorial form is the coordinate-free statement that dynamics is generated by the Poisson bracket — the bridge to §5.4 and to Poisson geometry (§3.7.2, §10.7.4).

## 5.4 Poisson bracket formalism

### 5.4.1 Definition

For $f,g\in C^\infty(T^*Q)$, the **Poisson bracket** is
$$\{f,g\}=\frac{\partial f}{\partial q^i}\frac{\partial g}{\partial p_i}-\frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q^i},\qquad\text{(sum over }i\text{)}.\tag{PB}$$
It is the coordinate expression of the symplectic form: $\{f,g\}=\omega(X_f,X_g)$ with signs per convention, or equivalently $X_f=\{\cdot,f\}$-generated Hamiltonian vector field (Level A; src: Poisson 1811 [D02-B6]; [D02-B31]; [D02-B23]). Fundamental brackets: $\{q^i,q^j\}=0$, $\{p_i,p_j\}=0$, $\{q^i,p_j\}=\delta^i_j$ — the canonical commutation relations of classical mechanics (Level A; src: [D02-B31]).

### 5.4.2 Algebraic properties

The bracket satisfies, for all smooth $f,g,h$ and constants $c$:
1. **Antisymmetry:** $\{f,g\}=-\{g,f\}$ (so $\{f,f\}=0$).
2. **Bilinearity:** $\{af+bg,h\}=a\{f,h\}+b\{g,h\}$.
3. **Leibniz rule:** $\{fg,h\}=f\{g,h\}+g\{f,h\}$ — the bracket is a derivation in each argument.
4. **Jacobi identity:** $\{f,\{g,h\}\}+\{g,\{h,f\}\}+\{h,\{f,g\}\}=0$.

These make $(C^\infty(T^*Q),\{\cdot,\cdot\})$ a **Poisson algebra** — a commutative algebra with a Lie bracket acting as derivation (Level A; src: [D02-B31]; [D02-B32]; [D02-B6]). The Jacobi identity is the deep one: it is equivalent to the closure $d\omega=0$ of the symplectic form, and it is what makes Hamiltonian flows symplectic (Level A; src: [D02-B31]; [D02-B39]).

### 5.4.3 Time evolution: df/dt = {f,H} + ∂f/∂t

For any observable $f(q,p,t)$,
$$\frac{df}{dt}=\frac{\partial f}{\partial t}+\{f,H\}.\tag{TE}$$
*Proof:* chain rule plus Hamilton's equations: $\dot f=\partial_t f+\partial_q f\cdot\dot q+\partial_p f\cdot\dot p=\partial_t f+\partial_{q^i}f\,\partial_{p_i}H-\partial_{p_i}f\,\partial_{q^i}H=\partial_t f+\{f,H\}$ (Level A; src: [D02-B21]; [D02-B31]). Equation (TE) is the master equation of Hamiltonian mechanics: *all* dynamics is the adjoint action of $H$ on observables, plus explicit time dependence. Quantities with $\{f,H\}=0$ and $\partial_t f=0$ are **constants of motion**; $H$ itself satisfies $dH/dt=\partial H/\partial t$, so $H$ is conserved iff autonomous (Level A; src: [D02-B31]).

### 5.4.4 Poisson's theorem

If $I_1,I_2$ are constants of motion, $\{I_1,H\}=0$ and $\{I_2,H\}=0$, then their bracket $\{I_1,I_2\}$ is also a constant of motion:
$$\frac{d}{dt}\{I_1,I_2\}=\{\{I_1,I_2\},H\}+\partial_t\{I_1,I_2\}=\{I_1,\{I_2,H\}\}-\{I_2,\{I_1,H\}\}=0,$$
using the Jacobi identity (Level A; src: Poisson 1811 [D02-B6]; [D02-B31]; [D02-B5]). **Poisson's theorem** generates new integrals from old ones — a mechanism exploited systematically in integrable-systems theory, where involutive families $\{I_i,I_j\}=0$ close under the bracket (§5.8, §10.3). Historically it is one of the first systematic uses of what became Lie-algebraic structure in mechanics (Level A; src: [D02-B6]; Sudarshan–Mukunda [D02-B29]).

### 5.4.5 Liouville's theorem: phase-space volume conservation

Hamiltonian flow preserves the symplectic form: $\mathcal{L}_{X_H}\omega=0$ (equivalently $\varphi_t^*\omega=\omega$). Since $\omega^n=n!\,dq^1\wedge dp_1\wedge\cdots\wedge dq^n\wedge dp_n$ is (up to constant) the phase-space volume form, the flow preserves phase-space volume:
$$\frac{d}{dt}\int_D dq\,dp=0\quad\text{for any region }D\text{ transported by the flow.}\tag{LV}$$
Equivalently, the divergence of $X_H$ vanishes: $\partial_{q^i}(\partial H/\partial p_i)+\partial_{p_i}(-\partial H/\partial q^i)=0$ — the flow is **incompressible** in phase space (Level A; src: Liouville 1838 (in Liouville's collected works; cited via [D02-B8] context and [D02-B31]; see bibliography note); [D02-B31]; [D02-B35]).

*Worked check (linear case):* for $\dot z=Az$ with $A=\begin{pmatrix}0&M^{-1}\\-K&0\end{pmatrix}$ (mass-spring), $\operatorname{tr}A=0$ identically, so Liouville's formula (§4.2.2) gives $\det\Phi(t)=1$: an initial phase-space area is conserved exactly — the ellipse of initial conditions rotates and shears but never changes area (Level A; src: [D02-B31]; [D02-B35]).

Liouville's theorem is the classical seed of *unitarity* in quantum mechanics: conservation of phase-space volume underlies conservation of probability under unitary evolution (→ D20; Level A; src: [D02-B31]; Sudarshan–Mukunda [D02-B29]).

### 5.4.6 Casimir invariants; involutive systems

On a general Poisson manifold (where $\omega$ may be degenerate), functions $C$ with $\{C,f\}=0$ for **all** $f$ are **Casimir invariants** — they commute with everything and are conserved by *every* Hamiltonian flow on the manifold (Level A; src: [D02-B31]; [D02-B32]). They foliate the manifold into symplectic leaves; on each leaf the bracket restricts nondegenerately. In canonical coordinates on $T^*Q$ there are no nontrivial Casimirs (the bracket is nondegenerate); Casimirs appear in reduced/quotient systems — e.g., total angular momentum components on the reduced rigid-body phase space (Level A; src: [D02-B32]; [D02-B40]). An **involutive** (or **Liouville-integrable**) system has $n$ independent constants of motion $I_1,\dots,I_n$ in involution: $\{I_i,I_j\}=0$ — the hypothesis of the Liouville–Arnold theorem (§5.8.3) (Level A; src: [D02-B40]; [D02-B32]).

---

## Worked Example 5.2 — Liouville's theorem for the anisotropic oscillator

We verify phase-space volume conservation explicitly for a two-dimensional anisotropic harmonic oscillator, a regular Hamiltonian system.

**System.** $H=\frac{p_x^2+p_y^2}{2m}+\frac12 k_x x^2+\frac12 k_y y^2$ with $m=1.00\,\mathrm{kg}$, $k_x=4.00\,\mathrm{N/m}$, $k_y=9.00\,\mathrm{N/m}$. Frequencies: $\omega_x=\sqrt{k_x/m}=2.00\,\mathrm{rad/s}$, $\omega_y=\sqrt{k_y/m}=3.00\,\mathrm{rad/s}$.

**Flow.** The solution is $x(t)=x_0\cos\omega_x t+(p_{x0}/m\omega_x)\sin\omega_x t$, similarly for $y$ — each mode an independent rotation in its $(q,p)$ plane at angular frequency $\omega_i$.

**Jacobian.** The time-$t$ map $(x_0,y_0,p_{x0},p_{y0})\mapsto(x,y,p_x,p_y)$ is block-diagonal with two $2\times2$ rotation-scaling blocks $R_i(t)=\begin{pmatrix}\cos\omega_i t & \sin\omega_i t/(m\omega_i)\\-m\omega_i\sin\omega_i t & \cos\omega_i t\end{pmatrix}$. Each block has determinant $\cos^2+\sin^2=1$ (the off-diagonal product is $(m\omega_i\sin)(\sin/(m\omega_i))=\sin^2$). Hence $\det D\varphi_t=1\cdot1=1$: phase-space volume is exactly preserved for all $t$ — Liouville's theorem verified by direct computation, not merely by the divergence argument (Level A; src: [D02-B31]; [D02-B35]).

**Unit check.** The Jacobian is dimensionless (canonical coordinates scale so that $dq\,dp$ has units of action, $\mathrm{J\cdot s}$); $\det=1$ is dimensionless ✓. Energy check: $E=\frac12 k_x A_x^2+\frac12 k_y A_y^2$ for amplitudes $A_i$; for $x_0=0.10\,\mathrm{m}$, $p_{x0}=0$: $E_x=\frac12(4.00)(0.01)=0.0200\,\mathrm{J}$; the motion stays on $H=E_x+E_y$ — consistent with $H$ conservation from §5.4.3 (Level A; src: [D02-B21]).

---

## Figure 5.1 — Schematic: the variational-principles hierarchy

**Description for the plate/figure file.** A single horizontal axis labeled "principle" with three nested/related panels. *Panel A (Fermat, 1662):* a ray crossing a stratified medium of index $n(z)$, bending toward the optically denser region; caption: stationary $\int n\,ds$, historically "least time." *Panel B (Maupertuis/Jacobi):* the same trajectory drawn in configuration space with the Jacobi metric shading — darker where $E-V$ is large; caption: geodesics of $ds_J^2=2(E-V)g_{ij}dq^idq^j$; turning points where the metric degenerates marked as caustics. *Panel B→C arrow:* labeled "add time as a variable; lift to TQ." *Panel C (Hamilton, 1834):* a tube of varied paths between fixed endpoints $q_1,q_2$ in $Q$, one distinguished extremal bold; caption: $\delta\int L\,dt=0$, endpoints fixed in configuration space, velocities varied independently. A side annotation lists the logical relations: Fermat ≡ HJ/eikonal analogy; Maupertuis = Jacobi form of Hamilton restricted to fixed energy; Hamilton = most general (time-dependent $L$ allowed); d'Alembert/Gauss shown as the constraint-compatible ancestors feeding into Hamilton via virtual work. Intended to fix in the reader's mind that these are one hierarchy of stationarity principles, not four unrelated laws.

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:          PHYS-D02-Inst-04.md (Part 5 §§5.1–5.4)
VERSION:              1.3
DATE:                 2026-11-24
SECTIONS COMPLETED THIS INSTALLMENT:
  Part 5 §5.1 Variational principles — Hamilton's principle δS=0
      (statement, derivation, assumptions, free-particle worked example);
      Maupertuis principle δ∫p dq=0 + Jacobi metric; Fermat's principle
      + optical-mechanical analogy; least-vs-stationary action;
      d'Alembert & Gauss principles + variational hierarchy
  Part 5 §5.2 Lagrange's equations — EL equations (derivation,
      covariance, second-order character, regularity condition);
      holonomic constraints via Lagrange multipliers λ_α;
      nonholonomic Chetaev equations (NH) + vakonomic failure warning;
      gauge freedom L→L+dF/dt; cyclic coordinate theorem;
      energy function h = q̇ⁱ∂L/∂q̇ⁱ − L and its conservation
  Part 5 §5.3 Hamilton's equations — Legendre transform
      H = pᵢq̇ⁱ − L, invertibility condition det(∂²L/∂q̇²)≠0;
      canonical equations q̇ⁱ=∂H/∂pᵢ, ṗᵢ=−∂H/∂qⁱ; principal
      function S(q,α,t); extended phase space (t,p_t=−H);
      noncanonical form ż={z,H}, Poisson tensor J^{ab}
  Part 5 §5.4 Poisson bracket formalism — definition {f,g};
      antisymmetry/bilinearity/Leibniz/Jacobi; df/dt={f,H}+∂f/∂t;
      Poisson's theorem {I₁,I₂} conserved; Liouville's theorem
      (volume preservation, divergence-free flow, linear-system check);
      Casimir invariants; involutive systems (Liouville-integrability
      hypothesis)
REMAINING SECTIONS:    Part 5 §§5.5–5.9 (Noether, canonical
                       transformations, Hamilton–Jacobi, action–angle,
                       equation catalog); Parts 6–15 per TOC.
APPROXIMATE WORD COUNT: ~22,568 cumulative (~34% of 75,000 target)
SOURCES CONSULTED:     Lagrange 1788/1797; Hamilton 1833–35; Poisson
                       1811; Jacobi 1866; Routh 1860–77; Liouville
                       (via 1849 memoir); Poincaré 1892–99; Dirac 1950;
                       Ostrogradsky 1850; Noether 1918; Kolmogorov 1954;
                       Arnold 1963; Moser 1962; Hori 1966; Deprit 1969;
                       Whittaker 1937; Goldstein–Poole–Safko 2002;
                       Landau–Lifshitz 1976; Arnold 1989; Abraham–Marsden
                       1978; Marsden–Ratiu 1999; Gelfand–Fomin 2000;
                       Lanczos 1970; Sudarshan–Mukunda 1974;
                       Cushman–Bates 1997; McDuff–Salamon 1998;
                       Lichtenberg–Lieberman 1992; Guckenheimer–Holmes
                       1983; Drazin 1992; Hand–Finch 1998; Fasano–Marmi
                       2006; Dijksterhuis 1961; plan/BIBLIOGRAPHY.md
                       [D02-B1–B55]
EQUATIONS DOCUMENTED:  Hamilton's principle δS=∫L dt stationary;
                       Euler–Lagrange d/dt(∂L/∂q̇ⁱ)−∂L/∂qⁱ=0;
                       constrained EL with multipliers λ_α f_α;
                       Chetaev nonholonomic equations (NH);
                       gauge transform L→L+dF/dt; cyclic-coordinate
                       conservation pᵢ=const; energy function
                       h=q̇ⁱ∂L/∂q̇ⁱ−L, ḣ=−∂L/∂t; Legendre transform
                       H=pᵢq̇ⁱ−L; regularity det W≠0; canonical
                       equations q̇ⁱ=∂H/∂pᵢ, ṗᵢ=−∂H/∂qⁱ; Hamilton–Jacobi
                       ∂S/∂t+H(q,∂S/∂q,t)=0 (stated, §5.3.3);
                       Poisson bracket {f,g}=∂_q f ∂_p g − ∂_p f ∂_q g;
                       df/dt={f,H}+∂f/∂t; Poisson's theorem;
                       Liouville volume conservation; Jacobi identity
                       ↔ dω=0; Casimir {C,f}=0 ∀f
IMPORTANT CONCEPTS ESTABLISHED: stationarity vs minimization of action;
                       variational hierarchy Fermat→Maupertuis→Hamilton;
                       Jacobi metric & optical-mechanical analogy;
                       regular vs singular Lagrangians; Chetaev vs
                       vakonomic nonholonomic equations; Lagrangian
                       gauge freedom; cyclic/ignorable coordinates;
                       energy function vs Hamiltonian distinction;
                       Legendre transform as bundle map ℱL:TQ→T*Q;
                       extended phase space & p_t=−H; Poisson algebra
                       structure; Liouville incompressibility;
                       Casimirs & symplectic leaves; involution
CROSS-REFERENCES CREATED: D01 (Newtonian baseline), D03 (math tools),
                       D04 (units), D11 (EM minimal coupling/gauge),
                       D16/D17 (relativity), D20 (path integrals,
                       quantization, unitarity), D21 (gauge theories,
                       field Lagrangians), D31/D35 (celestial mechanics),
                       D42 (symplectic integrators), D49 (KAM/chaos)
UNRESOLVED RESEARCH QUESTIONS: Chetaev-vs-vakonomic boundary (Level C,
                       carried from Inst-03); general PDE characteristics
                       citation flagged Level C in Inst-03 §4.2.4
                       (Evans not in bibliography — potential gap for
                       Part 13/15 bibliography).
KNOWN ERRORS REQUIRING REVIEW: none new this installment.
                       NOTE: Liouville's theorem historical attribution —
                       Joseph Liouville's volume theorem dates to his
                       1838 work on analytical mechanics; bibliography
                       has his 1849/1855 memoirs on involutive systems
                       [D02-B8] — flagged for bibliography audit.
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-05.md — Part 5
                       §§5.5–5.9 COMPLETE (Noether's theorem in
                       Lagrangian & Hamiltonian forms, examples
                       time/space/rotation→energy/momentum/angular
                       momentum, Noether charges & momentum maps,
                       limitations discrete/approximate/dissipative,
                       gauge-theory link →D21; canonical transformations
                       definition symplectic maps, generating functions
                       F1–F4 with Legendre-type relations, type-2 mixed
                       variables (q,P), extended phase space/contact
                       transformations, simplification strategy,
                       inverse/composition; Hamilton–Jacobi equation
                       derivation, complete integral S(q,α,t),
                       characteristic function W, separation of
                       variables conditions, orthogonal curvilinear
                       coordinates & Stackel systems, WKB/quantum link;
                       action–angle variables I_i=∮p dq over cycles,
                       angle variables φ_i, ω_i=∂H/∂I_i, Liouville–
                       Arnold theorem statement+hypotheses, resonance
                       ω·k=0, adiabatic invariance (Born–Einstein),
                       construction via W; Ch 5.9 equation catalog
                       table). Include ≥1 worked example with real
                       numbers+unit checks (suggest harmonic-oscillator
                       action I=E/ω or Kepler I_r computation) and ≥1
                       textual figure description.
```
