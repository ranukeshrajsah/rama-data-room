---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "4,246 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01 (Newtonian mechanics, kinematics, basic variational intuition); PHYS-D03 tools cited as needed (variational calculus, differential geometry, Lie theory)"
primary_subjects: "Lagrangian/Hamiltonian mechanics, variational principles, canonical transformations, Hamilton–Jacobi theory, action–angle variables, integrable and constrained systems"
related_domains: "PHYS-D01 (Classical Mechanics), PHYS-D03 (Mathematical Physics), PHYS-D04, PHYS-D05, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D42, PHYS-D49, PHYS-D31, PHYS-D35"
mathematical_requirements: "Multivariable calculus, ODEs, variational calculus, PDEs (Hamilton–Jacobi), differential geometry at bundle level, symplectic geometry (introductory)"
experimental_requirements: "None assumed; evidence is internal consistency + correspondence with PHYS-D01 and quantum/classical limits (Part 8 of the treatise)"
secondary_sources: "Goldstein/Poole/Safko; Landau–Lifshitz Mechanics; Arnold Mathematical Methods of Classical Mechanics; José & Saletan; Whittaker; Abraham & Marsden; Marsden & Ratiu; Fasano & Marmi"
known_limitations: "Installments 2–10 pending; Parts 3–15 incomplete; 20th-century history deferred to Installment 2"
next_installment: "PHYS-D02-Inst-02.md (Part 3 — Fundamental Concepts and Terminology)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      4,246 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01 (Newtonian mechanics, kinematics, basic variational intuition); PHYS-D03 tools cited as needed (variational calculus, differential geometry, Lie theory)
PRIMARY SUBJECTS:       Lagrangian/Hamiltonian mechanics, variational principles, canonical transformations, Hamilton–Jacobi theory, action–angle variables, integrable and constrained systems
RELATED DOMAINS:        PHYS-D01 (Classical Mechanics), PHYS-D03 (Mathematical Physics), PHYS-D04, PHYS-D05, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D42, PHYS-D49, PHYS-D31, PHYS-D35
MATHEMATICAL REQUIREMENTS: Multivariable calculus, ODEs, variational calculus, PDEs (Hamilton–Jacobi), differential geometry at bundle level, symplectic geometry (introductory)
EXPERIMENTAL REQUIREMENTS: None assumed; evidence is internal consistency + correspondence with PHYS-D01 and quantum/classical limits (Part 8 of the treatise)
PRIMARY SOURCES:        Lagrange Mécanique analytique (1788); Hamilton "On a General Method in Dynamics" (1833–34); Jacobi Vorlesungen über Dynamik (1866); Poisson Traité de Mécanique (1811); Ostrogradsky (1850); Noether (1918)
SECONDARY SOURCES:      Goldstein/Poole/Safko; Landau–Lifshitz Mechanics; Arnold Mathematical Methods of Classical Mechanics; José & Saletan; Whittaker; Abraham & Marsden; Marsden & Ratiu; Fasano & Marmi
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 3–15 incomplete; 20th-century history deferred to Installment 2
NEXT INSTALLMENT:       PHYS-D02-Inst-02.md (Part 3 — Fundamental Concepts and Terminology)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.7 (through the nineteenth-century synthesis; 20th-century developments begin in Installment 2) · **Evidence classification:** Levels A–E marked where relevant; most of this installment is definitional and historical (Level A for historical facts of publication; Level B for interpretive claims).

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D02 Analytical Mechanics: Pendulum phase portrait (nonlinear)](assets/plots/pendulum_phase.png) <!-- asset:PHYS-D02-pendulum_phase.png -->
## 1.1 Identity, etymology, and formal definition

**Analytical mechanics** is the formulation of classical dynamics on the basis of variational principles and a coordinate-free, phase-space geometry, in which the equations of motion are derived from a single scalar object — the *action*, or its density, the *Lagrangian* — rather than from vectorial force analysis. Its constitutive achievements are:

1. the **Lagrangian formulation**: equations of motion in arbitrary generalized coordinates $q^i$ obtained by extremizing the action $S=\int L\,dt$;
2. the **Hamiltonian formulation**: a first-order reformulation on the cotangent bundle (phase space) $(q^i,p_i)$, which exposes time evolution as a canonical flow preserving the symplectic structure $\omega=\sum_i dq^i\wedge dp_i$;
3. the **theory of canonical transformations** and generating functions, which classifies admissible reformulations of a dynamical problem;
4. **Hamilton–Jacobi theory**, which reduces integration of the equations of motion to quadratures whenever separation of variables is possible;
5. the **integrable-systems program** — action–angle variables, Liouville–Arnold theory, canonical perturbation theory, and adiabatic invariants — which supplies the analytic machinery for near-integrable systems.

The name is historical and somewhat misleading. *Analysis* (from Greek *análysis*, "a loosening") in the eighteenth century denoted the resolution of a problem into simpler, algebraic components — as opposed to *synthesis*, which built up from axioms. Lagrange's *Mécanique analytique* (1788) announced a mechanics conducted "without figures": the elimination of geometric intuition in favor of analytic reduction [D02-B1]. *Analytical mechanics* therefore means, in origin, "mechanics done by analysis rather than by diagram" — though its modern content is far more than a notational preference: it is the mechanics of symmetries, conservation laws, and phase space.

**Scope statement.** The discipline studies the dynamics of classical systems — finite-dimensional mechanical systems of particles, rigid bodies, and constrained assemblies — through the action principle and its Hamiltonian and canonical-transform descendants. It does *not* treat: relativistic mechanics (D16/D17), quantum mechanics (D20), field-theoretic Lagrangian mechanics in its full generality (D21), continuum/elastic media (D09), or chaos theory proper (D49, though foundations are here).

## 1.2 Objects of study

The principal objects are:

- **Lagrangian systems** $(Q,L)$: a configuration manifold $Q$ of dimension $n$ with local coordinates $q^i$ ($i=1,\dots,n$), generalized velocities $\dot q^i$, and a Lagrangian $L(q,\dot q,t)$ — a function on the tangent bundle $TQ\times\mathbb{R}$.
- **Phase space** $T^*Q$ with canonical coordinates $(q^i,p_i)$ and symplectic form $\omega=\sum_i dq^i\wedge dp_i$; Hamiltonian $H(q,p,t)=p_i\dot q^i-L$.
- **Constraints**: holonomic $f_\alpha(q,t)=0$ and nonholonomic $a_i(q,t)\dot q^i+b(q,t)=0$; their idealized reactions and the singular (degenerate-Hessian) Lagrangians they induce.
- **Symmetries and integrals of motion**: cyclic coordinates, conserved momenta, energy functions $h=\dot q^i\partial L/\partial\dot q^i-L$, Noether charges (statement here; group-theoretic depth → D03/D05).
- **Canonical transformations** $Q=Q(q,P,t)$, $P=P(q,P,t)$ preserving $\{Q,P\}$-structure, generated by $F_1,F_2,F_3,F_4$.
- **Hamilton–Jacobi theory**: the complete integral $S(q,\alpha,t)$ of $\partial S/\partial t+H(q,\partial S/\partial q,t)=0$.
- **Action–angle variables** $(I_i,\phi_i)$ on invariant tori; Liouville–Arnold integrability; adiabatic invariance of $I_i$.
- **Perturbations**: canonical perturbation theory, method of averaging, small divisors $\omega\cdot k\approx0$ (foundations here; KAM/chaos → D49).
- **Constrained/singular systems**: primary and secondary constraints, first- vs second-class constraints, gauge orbits, reduced phase space (Dirac–Bergmann, stated here).
- **Routhian reduction** and, at the boundary, **discrete variational mechanics** (conceptual foundation; numerical implementation → D42).

Units are SI throughout: $[L]=\mathrm{J}$, $[S]=\mathrm{J\cdot s}$, $[H]=\mathrm{J}$, momenta in $\mathrm{kg\,m\,s^{-1}}$ (or generalized units consistent with the chosen coordinates).

## 1.3 Boundary map: what D01 owns and what D02 owns

The boundary with **PHYS-D01 (Classical Mechanics)** is the single most important organizational ruling of this domain:

- **D01 owns the physics**: what systems exist, what forces act, what trajectories result, rigid-body kinematics, celestial mechanics as applied science, oscillation phenomenology. D01 *uses* Lagrange's and Hamilton's equations as calculational tools — it states the equations and applies them to concrete problems.
- **D02 owns the formalism**: the derivation and generalization of those equations, the symplectic geometry of phase space, the algebra of Poisson brackets, canonical transformations and generating functions, Hamilton–Jacobi theory, action–angle variables, integrability theory, constrained dynamics, and perturbation theory.

Concretely: D01 may write down $\frac{d}{dt}(\partial L/\partial\dot q)-\partial L/\partial q=0$ and solve the pendulum with it; D02 derives that equation from Hamilton's principle, proves its coordinate covariance, develops the Legendre transform to $H$, constructs generating functions that map the pendulum problem to a solvable one, and analyzes the perturbed pendulum's separatrix structure. Cross-references run both directions; no result is derived twice — D01 states, D02 proves and extends.

Other boundaries (full table in the reconnaissance record, plan/RECONNAISSANCE.md §6):

| Neighbor | Boundary |
|---|---|
| D03 Mathematical Physics | Variational calculus, PDE theory, Lie groups, differential geometry used as *stated tools* with citations; proofs of existence theorems, Green's functions → D03. |
| D04 Dimensional Analysis | SI conventions and dimensional consistency only; metrology → D04. |
| D05 Foundations | Interpretive questions (determinism, ontology of phase space, reductionism) → D05. |
| D16/D17 | Relativistic Lagrangian/Hamiltonian mechanics, ADM formalism → D16/D17. D02 is strictly nonrelativistic finite-dimensional classical mechanics. |
| D20 Quantum Mechanics | Canonical quantization (Poisson bracket → commutator, action–angle quantization, WKB) → D20; D02 supplies the classical structures. |
| D21 QFT | Field-theoretic Lagrangian/Hamiltonian mechanics, functional derivatives → D21. |
| D42 Computational Physics | Variational integrators: concept → D02; implementation and error analysis → D42. |
| D49 Nonlinear Dynamics & Chaos | Canonical perturbation, averaging, adiabatic invariants, small divisors *foundations* → D02; KAM proofs, chaos, bifurcations → D49. |
| D31/D35 Astrophysics | Applications of perturbation methods to celestial mechanics → D31/D35; D02 owns the methods. |

## 1.4 What analytical mechanics cannot do

Honest scope limits, stated at the outset to prevent overclaim:

- **Dissipative systems**: friction, viscosity, and radiation reaction violate Hamiltonian structure (phase-space volume contracts; Liouville's theorem fails). They require either phenomenological Lagrangians with explicit time dependence and gauge freedom, or doubling of degrees of freedom (Caldirola–Kanai-type models — stated as Level C effective models; rigorous treatment of open systems → D05/D07).
- **Quantum phenomena**: quantization is a separate postulate set (D20); the classical formalism only supplies the structures that quantize.
- **Field theory**: the generalization from $n$ degrees of freedom to fields is formally straightforward but physically deep (renormalization, gauge anomalies); introduced only as motivation → D21.
- **Global topology of phase space**: local canonical coordinates always exist (Darboux), but global action–angle variables fail when level sets are not tori (monodromy → Part 10).

## 1.5 Why analytical mechanics matters

Four reasons justify the discipline's centrality:

1. **It is the classical limit of quantum mechanics.** The Dirac correspondence $\{f,g\}\to(i\hbar)^{-1}[\hat f,\hat g]$, the Bohr–Sommerfeld quantization $\oint p\,dq=nh$, and the WKB method all presuppose the classical Hamiltonian structure developed here. Understanding quantum mechanics without classical analytical mechanics is like understanding calculus without geometry (Level B; elaborated in Part 5, cross-ref D20).
2. **Universality of the formalism.** The same equations govern a bead on a wire, a rigid body, a molecule, and a planetary system; only $L$ changes. Coordinate freedom makes analytical mechanics the natural language for systems where the "right" coordinates are not obvious — rotating tops, coupled oscillators, celestial mechanics.
3. **Symmetry as organizing principle.** Conservation laws cease to be isolated miracles and become theorems: time-translation symmetry gives energy conservation, spatial translations give momentum, rotations give angular momentum (Noether's theorem, Part 5). This symmetry→conservation logic reappears verbatim in quantum field theory and general relativity.
4. **Contemporary relevance.** Geometric mechanics underlies structure-preserving numerical integration (symplectic integrators, D42); action–angle variables and canonical perturbation theory remain the working tools of celestial mechanics and accelerator physics; constrained dynamics is the classical root of gauge theory (D21); adiabatic invariants explain the stability of planetary orbits and the quantum numbers of molecular spectra. Molecular dynamics, control theory, and plasma physics all speak this formalism daily.

## 1.6 Major branches and subdisciplines

Per the plan's branch map: variational foundations (d'Alembert–Lagrange, Hamilton's principle, Maupertuis); Lagrangian mechanics (configuration manifolds, constraints, symmetries); Hamiltonian mechanics (phase space, Poisson brackets, Liouville theorem); canonical transformations and generating functions; Hamilton–Jacobi theory and separation of variables; integrable systems (action–angle, Liouville–Arnold, monodromy); perturbation and averaging (canonical perturbation, adiabatic invariants, small divisors); constrained dynamics (singular Lagrangians, Dirac–Bergmann); Routhian and discrete mechanics; geometric/symplectic formulation; and the historical thread (Euler → Lagrange → Hamilton → Jacobi → Poisson → Noether → Dirac → geometric era).

## 1.7 Contemporary relevance

In current research practice, analytical mechanics is not a museum subject but a working toolkit: long-term solar-system integrations use symplectic integrators designed from the variational principle; accelerator design uses canonical perturbation theory and Lie-algebraic methods; celestial-mechanics perturbation theories descend directly from the methods of Lagrange, Delaunay, and Poincaré; molecular dynamics relies on action–angle and adiabatic-invariant analyses for energy transfer; and the entire edifice of gauge theory in quantum field theory is the constrained-dynamics formalism quantized. The discipline's deepest modern fruit — symplectic geometry — is an active mathematical field (McDuff–Salamon; D03 cross-ref) whose contact with physics runs through exactly these equations.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Sections 2.1–2.7 in this installment, ending at the nineteenth-century synthesis. The twentieth-century transformation — Noether, quantization, geometric mechanics, canonical perturbation theory — begins in Installment 2.)*

## 2.1 Variational precursors: Fermat, Bernoulli, Euler, d'Alembert

The mathematical genealogy of analytical mechanics begins outside mechanics, in optics.

**Fermat's principle** (Pierre de Fermat, letter to Cusa, 1662; published posthumously) states that light travels between two points along the path of *least time*: $\delta\int n\,ds/c=0$, where $n$ is the refractive index and $c$ the vacuum speed of light. The word "least" was already imprecise — the true condition is *stationary* time — but the variational formulation of a physical law was revolutionary: a law stated not as a force equation but as an extremal property of a scalar functional.

**The brachistochrone problem** (Johann Bernoulli, posed 1696) asked for the curve along which a bead slides from rest to a lower point in least time. Solved independently by Johann Bernoulli, his brother Jakob, Newton (anonymously), Leibniz, and l'Hôpital, it produced the cycloid and, more importantly, the first systematic use of what we now call the calculus of variations. The method was *synthesis*: guess the answer class, impose the extremal condition, solve. Lagrange would later invert this to *analysis*.

**Leonhard Euler** (1707–1783) supplied the general method. His 1744 *Methodus inveniendi* treated isoperimetric problems and derived what we now call the Euler–Lagrange equation in the form
$$\frac{d}{dx}\frac{\partial f}{\partial y'}-\frac{\partial f}{\partial y}=0,$$
for functionals $\int f(x,y,y')\,dx$ [D02-B20, Lanczos]. Euler also proved that the brachistochrone and its relatives were geodesics of a variational metric — the germ of the Maupertuis principle.

**Jean le Rond d'Alembert** (*Traité de dynamique*, 1743) introduced the principle that bears his name: for a system of particles, the applied forces minus the "forces of constraint" are equal and opposite to the mass times acceleration, summed over particles with virtual displacements $\delta\mathbf r_i$:
$$\sum_i (\mathbf F_i^{(a)}-m_i\mathbf a_i)\cdot\delta\mathbf r_i=0.$$
This recasts Newton's second law as a *statics-like* equilibrium statement in the space of virtual displacements — the direct ancestor of Lagrange's equations of motion. The d'Alembert–Lagrange principle (constraints doing no virtual work) is the dynamical core from which everything else follows.

## 2.2 Maupertuis and the principle of least action

**Pierre-Louis Moreau de Maupertuis** (1698–1759) proposed in 1744 (read to the Académie) and 1746 (*Les lois du mouvement*) the **principle of least action**: among all paths between two configurations in a given time, the one actually followed extremizes
$$S=\int_{t_1}^{t_2} p\,dq=\int_{t_1}^{t_2}\sqrt{2(E-V)}\;dq$$
(in one dimension; the multi-dimensional form uses the abbreviated action). Maupertuis's principle is subtly different from Hamilton's later principle: it holds endpoints *and energy* fixed, and extremizes $\int p\,dq$ rather than $\int L\,dt$. The two are related by a Legendre-type transformation; confusing them is a classic error (see misconceptions, Part 3).

A bitter priority dispute followed: Euler, d'Alembert, and König accused Maupertuis of having learned the principle from Leibniz's unpublished manuscripts — a charge partly true in substance (Leibniz had the idea) and unfair in form. The episode illustrates that variational principles were "in the air"; the achievement was not the idea alone but its mathematical implementation.

## 2.3 Euler's analytic mechanics and the Lagrange–d'Alembert equation

Between 1744 and 1760 Euler transformed d'Alembert's principle into an algorithm. His *Mechanica* (1736) had treated dynamics by Newtonian means, but his later work — especially the 1751 papers on isoperimetric problems and his 1765 memoirs — developed what is now called the **Lagrange–d'Alembert equations**:
$$\frac{d}{dt}\frac{\partial L}{\partial\dot q^i}-\frac{\partial L}{\partial q^i}=Q_i^{(nc)},$$
where $Q_i^{(nc)}$ are generalized forces from non-ideal (dissipative) sources. Euler understood the equivalence with d'Alembert's principle but did not achieve the full generality — nor the famous coordinate invariance — that Lagrange would.

**Joseph-Louis Lagrange** (1736–1813) completed the program. At age nineteen he wrote to Euler describing a method of "varying the variations" that reduced dynamics to pure analysis; Euler became his patron, secured him the Berlin Academy (1756–1787), and the correspondence over two decades produced the modern theory.

## 2.4 Lagrange: the *Mécanique analytique* (1788)

Lagrange's *Mécanique analytique* [D02-B1] is the founding document of the discipline. Its program, stated in the famous preface, was to "reduce the theory of the motion of bodies to a general formula, independent of the particular shape of the bodies" — mechanics conducted *sans figures*, by analysis alone. Its achievements:

1. **Generalized coordinates** $q^i$: arbitrary independent parameters describing configuration, chosen for convenience (angles for a pendulum, normal modes for coupled oscillators). The equations take the same form in *any* coordinate system — the first expression of the theory's covariance.
2. **The Lagrange equations** in the form above, derived — not from d'Alembert's virtual-work statement but from a single variational principle applied to $L=T-V$. Lagrange's derivation used what is now called integration by parts in the calculus of variations.
3. **Implicit function theorem**: Lagrange's 1797 *Théorie des fonctions analytiques* supplied the analytic machinery (implicit functions, series) on which the multiplier method rests; his 1808/1810 multiplier method for constraints — now *Lagrange multipliers* — handled holonomic constraints without eliminating variables.
4. **Cyclic coordinates**: Lagrange proved that if $\partial L/\partial q^i=0$, the generalized momentum $p_i=\partial L/\partial\dot q^i$ is conserved — the first systematic link between symmetry of the Lagrangian and conservation.
5. **Energy conservation**: he identified the conserved "energy function" $h=\dot q^i\partial L/\partial\dot q^i-L$ when $L$ has no explicit time dependence.

The book treats the pendulum, the spherical pendulum, rigid bodies, and central forces in the new language, and its notation ($T$, $V$, $S$, $L$) is essentially still ours. Reception was mixed: Laplace and the *Mécanique céleste* tradition absorbed it; critics complained it replaced geometry with unilluminating formulas — a tension that persists whenever a field trades pictures for abstraction.

## 2.5 Hamilton: the reformulation of 1833–1834

**William Rowan Hamilton** (1805–1865), child prodigy, astronomer royal for Ireland, and co-discoverer of quaternions, produced in three memoirs — "On a General Method in Dynamics" parts I–III, *Philosophical Transactions of the Royal Society* 124 (1834–35) and *Transactions of the Royal Irish Academy* 16 (1834–35) — a reformulation that made phase space canonical [D02-B3, B4]:

1. **Hamilton's equations**: introducing momenta $p_i=\partial L/\partial\dot q^i$ and forming $H=p_i\dot q^i-L$, the second-order Lagrange equations become $2n$ first-order equations
$$\dot q^i=\frac{\partial H}{\partial p_i},\qquad \dot p_i=-\frac{\partial H}{\partial q^i},$$
which Hamilton called "a new and more simple form" — though the priority for first-order canonical form is shared with Poisson (below).
2. **Hamilton's principal function** $S(q,\alpha,t)$: Hamilton sought a single scalar whose level surfaces generate the motion; the generating function of what we now call a canonical transformation to constant coordinates.
3. **The Hamilton–Jacobi equation** $\partial S/\partial t+H(q,\partial S/\partial q,t)=0$: a first-order PDE whose complete integral solves the dynamics — Hamilton's most powerful legacy, developed by Jacobi immediately after his death.
4. **The optical–mechanical analogy**: Hamilton discovered that his principal function obeys the same equation as the eikonal of optics, and that particle trajectories are "rays" of an optical medium — the analogy that later fed de Broglie's wave mechanics (D20).

Hamilton also introduced the **characteristic function** $W$ for autonomous systems and the variational principle $\delta\int(p\,dq-H\,dt)=0$. His notation ($p$, $q$, $H$, $S$) is universal today. What he did *not* do — and Jacobi did — was exploit the full freedom of canonical transformations and the PDE structure of $S$.

## 2.6 Poisson, Jacobi, Liouville, and the nineteenth-century synthesis

**Siméon-Denis Poisson** (*Traité de Mécanique*, 1811) introduced the **Poisson bracket**
$$\{f,g\}=\sum_i\left(\frac{\partial f}{\partial q^i}\frac{\partial g}{\partial p_i}-\frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q^i}\right)$$
[defined fully in Part 5], under which time evolution is $df/dt=\{f,H\}+\partial f/\partial t$, and proved **Poisson's theorem**: the bracket of two constants of motion is again a constant. His *Traité* became the standard advanced text for a century.

**Carl Gustav Jacob Jacobi** (1804–1851) completed Hamilton's program in his *Vorlesungen über Dynamik* (lectures delivered 1842–43, published posthumously 1866, ed. Clebsch) [D02-B5]. His contributions:

- the **Hamilton–Jacobi equation** in modern form, and the method of **separation of variables** for integrable systems;
- the **Jacobi integral / last multiplier** methods for reduction;
- the **Jacobi–Poisson theorem** (constants in involution, $\{I_i,I_j\}=0$, generate independent symmetries);
- the theory of **canonical transformations** as the general class preserving Hamilton's equations — Jacobi showed Hamilton's principal function *is* a generating function of the fourth kind.

**Joseph Liouville** proved the theorem that bears his name in stages (1849–1858): for a Hamiltonian system with $n$ independent constants of motion in involution, the equations reduce to quadratures — the structural foundation of integrable-systems theory (Liouville–Arnold completes it in the 1960s).

**Edward John Routh** (*A Treatise on the Dynamics of a System of Rigid Bodies*, parts 1860–1877) systematized **Routhian reduction**: when coordinates $q^i$ are cyclic, partially Legendre-transforming gives a *Routh function* $R$ that is Hamiltonian in the cyclic momenta and Lagrangian in the rest — the ancestor of modern symmetry reduction (Marsden–Weinstein, D03/D02 Part 10). His stability criterion (Routh–Hurwitz) belongs to D49's domain but originates here.

## 2.7 Ostrogradsky, constraints, and the singular-system problem

**Mikhail Ostrogradsky** (1823–1901), in an 1850 memoir on isoperimetric problems [D02-B7], proved the theorem now bearing his name: a nondegenerate Lagrangian depending on derivatives of order $\geq2$ in time leads, under the Legendre transform, to a Hamiltonian *linear* in some momenta — hence unbounded below, hence dynamically unstable. This explains why fundamental physics uses at most first time derivatives in its Lagrangians, and why Ostrogradsky instability is the standard objection to naive higher-derivative theories (its modern role in effective field theory and ghost instabilities is noted in Part 10).

The same analysis exposed the **singular Lagrangian** problem: when the Hessian $\det(\partial^2L/\partial\dot q^i\partial\dot q^j)=0$, velocities cannot all be solved for momenta — constraints appear, the Hamiltonian may not exist in the naive sense, and the Dirac–Bergmann machinery (twentieth century, Part 2 continuation in Installment 2) is required.

**Nonholonomic constraints** — restrictions on velocities, $\sum_i a_i\dot q^i+b=0$, not integrable to $f(q,t)=0$ — were studied by Chaplygin and Voronets in the 1890s–1900s; their correct variational treatment (the Chetaev vs. vakonomic distinction) is deferred to Part 6/10.

## 2.8 The nineteenth-century endpoint: a natural boundary

By 1900 the classical architecture was essentially complete: Lagrange's equations (1788), Hamilton's canonical form (1834), Poisson brackets (1811), Jacobi's Hamilton–Jacobi theory and separation of variables (1866), Liouville's involution theorem (1855–58), Routhian reduction (1860–77), and Ostrogradsky's instability theorem (1850). What remained absent was precisely what makes the twentieth century decisive:

- **Noether's theorem** (1918) — the symmetry↔conservation correspondence stated for field theories but applicable here;
- **Quantum mechanics** (1925–28) — which consumed action–angle variables and Poisson brackets as its classical skeleton;
- **Poincaré's new methods** (1892–99) — the three-body problem, homoclinic tangles, and the discovery that integrable perturbation series diverge — the opening of chaos theory;
- **The geometric formulation** — symplectic manifolds, momentum maps, reduction theory (Abraham–Marsden 1978, Marsden–Ratiu 1999);
- **Dirac–Bergmann constrained dynamics** (1950–64) — the quantization-ready treatment of singular systems.

This installment stops at the 1900 boundary as planned; Installment 2 continues Part 2 from Noether through the geometric era and the modern perturbation-theory synthesis.

---

## Worked Example 2.4 — Derivation of the Euler–Lagrange equations for the simple pendulum

We derive the equation of motion of a pendulum of mass $m$ and length $\ell$ from Hamilton's principle, to display in miniature the logic that generates *all* of Lagrangian mechanics.

**Setup.** Let $\theta$ be the angle from the downward vertical; the configuration space is $Q=S^1$ with coordinate $\theta\in(-\pi,\pi)$. Kinetic energy $T=\tfrac12 m\ell^2\dot\theta^2$, potential $V=-mg\ell\cos\theta$ (taking zero of potential at the pivot height). Lagrangian:
$$L(\theta,\dot\theta)=T-V=\tfrac12 m\ell^2\dot\theta^2+mg\ell\cos\theta\quad[\mathrm{J}].$$

**Hamilton's principle.** The physical path extremizes the action
$$S[\theta]=\int_{t_1}^{t_2}L(\theta,\dot\theta)\,dt,$$
over all smooth paths with fixed endpoints $\theta(t_1),\theta(t_2)$. Write $\theta\to\theta+\varepsilon\eta$ with $\eta(t_1)=\eta(t_2)=0$; then
$$\delta S=\int_{t_1}^{t_2}\left(\frac{\partial L}{\partial\theta}\eta+\frac{\partial L}{\partial\dot\theta}\dot\eta\right)dt=0.$$
Integrating the second term by parts,
$$\int_{t_1}^{t_2}\frac{\partial L}{\partial\dot\theta}\dot\eta\,dt=\left[\frac{\partial L}{\partial\dot\theta}\eta\right]_{t_1}^{t_2}-\int_{t_1}^{t_2}\frac{d}{dt}\frac{\partial L}{\partial\dot\theta}\,\eta\,dt=-\int_{t_1}^{t_2}\frac{d}{dt}\frac{\partial L}{\partial\dot\theta}\,\eta\,dt,$$
since $\eta$ vanishes at the endpoints. Hence
$$\delta S=\int_{t_1}^{t_2}\left(\frac{\partial L}{\partial\theta}-\frac{d}{dt}\frac{\partial L}{\partial\dot\theta}\right)\eta\,dt=0$$
for arbitrary $\eta$, which forces the integrand to vanish identically:
$$\boxed{\frac{d}{dt}\frac{\partial L}{\partial\dot\theta}-\frac{\partial L}{\partial\theta}=0.}$$

**Evaluation.** Compute the derivatives:
$$\frac{\partial L}{\partial\dot\theta}=m\ell^2\dot\theta,\qquad \frac{d}{dt}\frac{\partial L}{\partial\dot\theta}=m\ell^2\ddot\theta,\qquad \frac{\partial L}{\partial\theta}=-mg\ell\sin\theta.$$
Thus
$$m\ell^2\ddot\theta+mg\ell\sin\theta=0\quad\Longrightarrow\quad \ddot\theta+\frac{g}{\ell}\sin\theta=0,$$
the exact pendulum equation — valid for all amplitudes (the small-angle limit $\sin\theta\approx\theta$ giving the harmonic oscillator with $\omega=\sqrt{g/\ell}$ is a separate approximation). The derivation used only $L$ and Hamilton's principle; no vector diagram, no constraint force, no free-body analysis appeared. This is the "analysis without figures" Lagrange advertised in 1788.

**Remark (gauge freedom).** The Lagrangian is not unique: $L'=L+\frac{d}{dt}F(\theta,t)$ yields identical equations for any $F$, since $\delta\int\dot F\,dt=0$ on fixed-endpoint variations. E.g. $F=mg\ell\sin\theta$ shifts $V$'s zero point. Part 3 catalogs this freedom.

## Figure 2.1 — Schematic: the hierarchy of variational principles (conceptual diagram)

**Description for the plate/figure file.** A two-panel figure. *Left panel:* the braid of historical dependence — Fermat (1662, optics) → Bernoulli brachistochrone (1696) → Euler's variational calculus (1744) feeding into d'Alembert's principle (1743) and Maupertuis's least action (1744–46); these converge on Lagrange (1788) → Hamilton (1834) → Jacobi/Poisson (1811–66) → Liouville (1855–58). *Right panel:* the logical hierarchy of the modern theory — Hamilton's principle $\delta\int L\,dt=0$ at top, branching to Euler–Lagrange equations (Lagrangian picture on $TQ$), Legendre transform to canonical equations on $T^*Q$, canonical transformations $F_{1..4}$, Hamilton–Jacobi equation $\partial_t S+H(q,\partial_q S,t)=0$, and action–angle variables $(I_i,\phi_i)$ at the base for integrable systems. Arrows indicate derivation/implication, not chronology. Intended to make visible that Hamilton–Jacobi and action–angle are *consequences* of the single variational postulate, not independent principles.

---

*Installment 1 ends at §2.8. Installment 2 continues Part 2 (§§2.9–2.11: twentieth-century developments — Noether, quantization, geometric mechanics, canonical perturbation theory — and historical controversies) and begins Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        02 — Analytical Mechanics
CURRENT DOCUMENT ID:   PHYS-D02
CURRENT PART:          2 (through §2.8, the 1900 boundary)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2 partial)
COMPLETED SECTIONS:    PHYS-D02 reconnaissance; TOC/allocation; bibliography (55 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 §§2.1–2.8 (18th–19th c. history)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.9–2.11 (20th c.: Noether→quantization→geometry→
                       perturbation theory, controversies); Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~4,250 of 75,000 target (~5.7%)
SOURCES CONSULTED:     Lagrange 1788; Hamilton 1833–35; Jacobi 1866; Poisson 1811;
                       Ostrogradsky 1850; plan/BIBLIOGRAPHY.md [D02-B1–B55];
                       Lanczos, Whittaker as secondary anchors
EQUATIONS DOCUMENTED:  Euler–Lagrange (worked example, pendulum); Hamilton's equations;
                       Poisson bracket (definitional); Hamilton–Jacobi equation;
                       Maupertuis action ∫p dq; d'Alembert principle; Ostrogradsky
                       instability stated (no proof); Lagrangian gauge freedom L→L+dF/dt
IMPORTANT CONCEPTS ESTABLISHED: action principle vs least action; generalized
                       coordinates; phase space T*Q and ω=dq∧dp; Legendre transform;
                       canonical transformations; generating functions F1–F4;
                       action–angle variables; adiabatic invariants; Liouville–Arnold;
                       singular Lagrangians; Ostrogradsky instability; boundary map
                       D01↔D02 (tools vs formalism)
CROSS-REFERENCES CREATED: D01 (Newtonian baseline), D03 (math tools), D04 (units),
                       D05 (interpretation), D16/D17 (relativity), D20 (quantization),
                       D21 (fields), D42 (integrators), D49 (KAM/chaos), D31/D35 (celestial)
UNRESOLVED RESEARCH QUESTIONS: none blocking; TOC installment sizes (~11k words for
                       Inst-01) exceed the ~4.2k actually written — reconcile in plan update
                       (either expand installments or revise allocation; precedent: D01 used
                       ~2k installments vs planned larger sizes)
KNOWN ERRORS REQUIRING REVIEW: ACTUAL WORD COUNT in metadata header (4,246, from
                       wc -w) should be re-verified if the file is edited further
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-02.md — finish Part 2
                       (§§2.9–2.11: Noether 1918, Bohr–Sommerfeld, Liouville–Arnold,
                       Dirac–Bergmann, geometric mechanics, canonical perturbation theory;
                       priority controversies) then Part 3 complete (8,000 words per TOC).
```
