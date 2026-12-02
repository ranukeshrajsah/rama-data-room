---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "4,966 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of ~30 (see continuity record)"
academic_level: Graduate
prerequisite_knowledge: "Advanced calculus, linear algebra, basic ODEs"
primary_subjects: "PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems"
related_domains: "PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49"
mathematical_requirements: "Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, basic functional analysis"
experimental_requirements: "None (methods discipline)"
primary_sources: "Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Schwartz 1950–51; Hörmander 1983–85"
secondary_sources: "Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; NIST DLMF"
known_limitations: "Installments 2–30 pending; Parts 1–15 incomplete; Part 2 history continues into Inst-02 (20th century)"
next_installment: "PHYS-D03-Inst-02.md (Part 2 continuation: 20th century → present + controversies, Part 3)"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      4,966 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate
PREREQUISITE KNOWLEDGE: Advanced calculus, linear algebra, basic ODEs
PRIMARY SUBJECTS:       PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, basic functional analysis
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES:        Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Schwartz 1950–51; Hörmander 1983–85
SECONDARY SOURCES:      Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; NIST DLMF
KNOWN LIMITATIONS:      Installments 2–30 pending; Parts 1–15 incomplete; Part 2 history continues into Inst-02 (20th century)
NEXT INSTALLMENT:       PHYS-D03-Inst-02.md (Part 2 continuation: 20th century → present + controversies, Part 3)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete); Part 2 §§2.1–2.6 (through the 19th century) · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7.

**Topic-hierarchy note.** This treatise follows the corpus topic tree established in the plan documents: Part 1 defines the discipline; Part 2 gives its history; Part 3 fixes terminology; Part 4 supplies mathematical foundations (Ch 4–13); Part 5 is the equation archive (Ch 14); Part 6 the frameworks (Ch 15); Part 7 the canonical problem archetypes (Ch 16); Part 8 the evidence base (Ch 17); Part 9 applications (Ch 18); Part 10 advanced topics (Ch 19); Parts 11–15 comparative analysis, open problems, reference archive, synthesis, bibliography. Installment numbering and word targets follow `plan/TOC_AND_ALLOCATION.md`; citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D03 Mathematical Physics: Nearly-free electron bands E(k) — 1D lattice](assets/plots/bands_e_k.png) <!-- asset:PHYS-D03-bands_e_k.png -->
## 1.1 Formal definition and etymology

**Mathematical physics** is the systematic development and application of the mathematical structures — differential equations, distributions, special functions, groups and algebras, variational principles, spectral theory, and geometry — that express, solve, and generate the laws of physics.

The name is compositional and largely self-describing. *Physics* (Greek *physis*, "nature") is the science of matter, motion, fields, and their interactions; *mathematical* marks the method. What distinguishes the discipline from physics proper is its object of study: mathematical physics investigates the *equations themselves* as mathematical objects — their existence, uniqueness, qualitative behavior, asymptotics, and computable approximations — and the *symmetry structures* that produce those equations, rather than the material phenomena the equations describe.

Three related activities must be distinguished:

- **Physics** (PHYS-D01, D08, D10, …) states a law and asks what it predicts about the world.
- **Mathematical physics** (this domain) takes the stated law — say the wave equation ∂²u/∂t² = c²∇²u — and asks whether it has solutions, whether they are unique, how they behave, and how to compute them to controlled accuracy. Its results are theorems, not measurements.
- **Pure mathematics** develops the same structures for their own sake; D03 retains only those parts of mathematics that physics actually consumes, and treats them at the depth needed to serve that consumption.

The etymological history is instructive. The phrase "mathematical physics" was used sporadically in the 19th century (Courant and Hilbert's monumental *Methoden der mathematischen Physik* [D03-B06], 1924–1937, is the canonical title), but the *activity* is older than the name: it is coextensive with the mathematization of physics itself, beginning in earnest with Newton's *Principia* (1687), in which physical laws are stated as mathematical equations and solved by mathematical means. We therefore date the discipline's birth to the late 17th century, with the caveat that its institutional identity as a named specialty is a 20th-century development.

## 1.2 Objects of investigation

The objects of mathematical physics are the **mathematical structures underlying physical law**:

1. **Equations of physics as mathematical objects.** Ordinary and partial differential equations (ODEs, PDEs), integral equations, and integro-differential equations that encode conservation laws, field equations, and constitutive relations. The governing questions are Hadamard's: does a solution exist, is it unique, and does it depend continuously on the data? A problem satisfying all three is *well-posed*; its failure is *ill-posedness* — a phenomenon of deep physical interest (e.g., the backward heat equation, the Cauchy problem for elliptic equations).
2. **The functions that solve them.** Eigenfunctions, Green's functions, fundamental solutions, special functions (Bessel, Legendre, Hermite, Airy, hypergeometric family, Mathieu, elliptic functions). These are not arbitrary: each arises as the canonical solution of a canonical equation that recurs across physics.
3. **The spaces and operators in which solutions live.** Hilbert and Banach spaces, self-adjoint operators, spectral decompositions, distributions (generalized functions). This is the analytic infrastructure that makes statements like "the spectrum of the Hamiltonian is real" into theorems rather than hopes.
4. **The symmetry structures that generate the laws.** Lie groups and their representations, invariance groups of differential equations, variational principles, conservation laws via symmetry. A large fraction of "fundamental physics" is the statement that certain equations are the unique (or natural) equations invariant under certain groups.
5. **The asymptotic and singular structures** that govern approximation: boundary layers, turning points, caustics, resonances, and the uniform approximation schemes (WKB-type methods) that render singular limits computable.
6. **The inverse problem structures**: given partial data about a solution, reconstruct the equation, the domain, or the coefficients — Calderón-type problems, inverse spectral theory.

Explicitly *not* objects of this domain: the material systems themselves (they belong to the consuming domains), the philosophical interpretation of the mathematics (D05), and pure-mathematical questions with no physical consumer.

## 1.3 Central questions

The discipline is organized around a small set of recurring questions:

- **Existence and uniqueness.** Given a physical law and initial/boundary data, does a solution exist, and is it the only one? (Cauchy–Kovalevskaya for analytic data; Leray–Hopf weak solutions for Navier–Stokes; the millennium-prize question of Navier–Stokes regularity is a mathematical-physics problem, Level A as an open problem.)
- **Qualitative behavior.** Does the solution oscillate, decay, propagate at finite speed, conserve energy, develop singularities? Maximum principles, energy estimates, and spectral theory answer these.
- **Approximability.** In what limit (small parameter, large domain, long time) does a computable approximation exist, and what is its error? This is the province of asymptotic analysis.
- **Structure.** Why do separation of variables, eigenfunction expansions, and special functions appear so universally? The answer — symmetry and self-adjointness — is itself a mathematical-physics result.
- **Consistency.** Is a proposed equation well-posed at all? Several historically proposed physical theories were abandoned or modified because their equations were ill-posed (Level A; see Part 11).

## 1.4 Scope and boundaries

D03 is the **authoritative home** of the mathematics that physics uses. Per the corpus blueprint rule, when a consuming domain (D01, D20, D42, …) needs a theorem — say, existence of Green's functions for the Laplacian, or the spectral theorem for self-adjoint operators — the theorem is *stated and proved here*, and the consumer cites D03 rather than re-deriving it.

**In scope:** PDE theory (classification, characteristics, well-posedness, weak solutions); Green's functions and fundamental solutions; ODE theory and Sturm–Liouville spectral theory; special functions and their asymptotics; distribution theory; operator and spectral methods; Lie groups/algebras and representations *as mathematical structures*; symmetry methods for differential equations; calculus of variations *as mathematics*; differential geometry for physics (manifolds, tensors, forms, connections) at the level physics assumes; integrable systems and inverse scattering *as mathematics*; inverse problems at introductory depth; the mathematical infrastructure of quantum field theory (distributions on Fock space, propagators as distributions).

**Out of scope (deferred to consumers):**

- Newtonian mechanics and its equations in applied form → **PHYS-D01**; D01 cites D03 for the ODE/PDE theorems it uses.
- Variational mechanics as physics — Lagrangian/Hamiltonian formalism, canonical transformations, action-angle variables, Noether's theorem *in mechanics* → **PHYS-D02**; D03 owns the calculus of variations and Noether's theorem in general symmetry-theoretic form.
- Schrödinger equation physics, Hilbert-space quantum mechanics, scattering cross-sections → **PHYS-D20**; D03 supplies the functional-analytic machinery.
- Electromagnetism, relativity, gauge theory as physics → **PHYS-D11/D12/D16/D17/D21**; D03 owns the Lorentz group *as a Lie group* and the tensor/formalism mathematics.
- Fluid phenomenology (Navier–Stokes as physics) → **PHYS-D08**; D03 owns the PDE theory of the equation, including the Leray–Hopf existence theorem and the open regularity question.
- Numerical methods (finite elements, spectral solvers, integrators) → **PHYS-D42**; D03 states the well-posed mathematical problem that D42 discretizes.
- Pure mathematics with no physical motivation → excluded.

This boundary is a *division of labor*, not a judgment of importance: D03 exists so that every other domain can state "by (PHYS-D03, Ch. 6), the outgoing Green's function for the Helmholtz operator is …" and move on.

**Worked example 1.1 — PDE classification as a first taste of the discipline.** Consider the second-order linear PDE in two independent variables

a u_xx + 2b u_xy + c u_yy + (\text{lower-order terms}) = 0,

with constant coefficients a, b, c. Its *type* is determined by the discriminant Δ = b² − ac (Level A; full theory in Ch. 5):

- Δ < 0 (**elliptic**): no real characteristics; the equation governs steady-state or time-independent phenomena — Laplace's equation ∇²u = 0 (a = c = 1, b = 0) models electrostatic potential and steady heat conduction.
- Δ > 0 (**hyperbolic**): two families of real characteristics; the equation governs wave propagation — the wave equation u_tt = c²u_xx (after writing t as a second spatial variable) admits d'Alembert's solution u = f(x − ct) + g(x + ct), so information travels along the characteristics x ± ct = const at finite speed.
- Δ = 0 (**parabolic**): one family of characteristics; the equation governs diffusion — the heat equation u_t = κu_xx models irreversible smoothing, and (unlike the hyperbolic case) its backward-in-time problem is ill-posed: small errors in terminal data amplify without bound.

This trichotomy — elliptic (boundary-value, maximum principle), hyperbolic (initial-value, finite propagation speed), parabolic (initial-value, infinite propagation speed, smoothing) — is the single most important structural fact in PDE theory, and it is precisely the kind of result this treatise develops: a classification theorem about equations that simultaneously classifies the physical phenomena they describe. (Physical applications of each type belong to the consuming domains; D03 owns the mathematics.)

## 1.5 The role of symmetry

A distinctive feature of mathematical physics — one that separates it from applied mathematics — is that a substantial fraction of its content is the study of **symmetry as a generative principle**. The observation, matured across the 19th and 20th centuries, is that the fundamental equations of physics are distinguished by their invariance groups: the wave equation is invariant under the Lorentz group; the Schrödinger equation under Galilean transformations plus internal symmetries; Maxwell's equations under conformal transformations in vacuum. Lie's theory of continuous transformation groups [D03-B04] supplies the language — Lie groups, Lie algebras, orbits, invariants, representations — in which these statements become theorems. The practical consequence is the method of *group-invariant solutions* and *separation of variables*: symmetry reduces a PDE to quadratures or to lower-dimensional problems. The physics of what symmetry *means* (conservation laws, gauge redundancy) is treated in the consuming domains; D03 owns the group theory and the symmetry-analysis machinery itself.

## 1.6 Major branches and subdisciplines

Per the plan's subdiscipline map (RECONNAISSANCE §3), D03 comprises:

1. **PDE theory** — classification (elliptic, hyperbolic, parabolic, ultrahyperbolic), characteristics, Cauchy and boundary-value problems, well-posedness, energy methods, weak solutions and Sobolev spaces, maximum principles, fundamental solutions.
2. **Green's functions** — construction for Laplace, Helmholtz, heat, and wave operators; distributional definitions; the physical roles (potentials, response kernels, resolvents).
3. **ODE and spectral theory** — Sturm–Liouville theory, eigenvalue problems, completeness and oscillation theorems, Weyl's limit-point/limit-circle classification.
4. **Special functions** — the canonical equations (Airy, Bessel, Legendre, Hermite, Laguerre, Chebyshev, hypergeometric ₂F₁, confluent ₁F₁/Kummer/Whittaker, Mathieu, Jacobi elliptic, Weierstrass ℘, Painlevé transcendents) with derivations, properties, asymptotics, and interconnections.
5. **Asymptotic analysis** — Laplace's method, steepest descent, stationary phase, WKB/WKBJ, matched asymptotic expansions, boundary layers, turning-point theory, uniform approximations.
6. **Distribution theory** — Schwartz theory, the delta function and its derivatives, principal values, Green's functions as distributions; tempered distributions as the entry point to quantum field theory's mathematical language.
7. **Operator and spectral methods** — self-adjoint operators, the spectral theorem, resolvents, perturbation theory.
8. **Lie groups and Lie algebras** — matrix groups (SO(3), SU(2), O(1,3)), Lie algebra of a group, representations, invariants, Casimir operators.
9. **Symmetry methods and separation of variables** — group-invariant solutions, infinitesimal generators of PDE symmetry.
10. **Calculus of variations** — functionals, Euler–Lagrange equations, direct methods, isoperimetric problems, Noether's theorem in general form.
11. **Differential geometry for physics** — manifolds, tangent/cotangent spaces, tensors, differential forms, exterior calculus, connections and curvature at the mathematical-physics level.
12. **Integrable systems** — the Painlevé property, solitons, the inverse scattering transform, Lax pairs (as mathematics; the physical systems → PHYS-D49).
13. **Inverse problems** — statement of the field, well-posedness classification, canonical examples.
14. **Mathematical methods for field theory** — distributions on Fock space, propagators, formal functional integrals.
15. **Special-function computation** — series, recurrences, integral representations, connection formulas, the NIST Digital Library of Mathematical Functions (DLMF) as the corpus reference standard.

## 1.7 Contemporary relevance

Mathematical physics is not a finished subject but a living research area at the interface of analysis, geometry, and physics. The Navier–Stokes regularity problem (a Clay Millennium Prize problem) is a mathematical-physics problem; inverse problems (Calderón's electrical impedance tomography, 1980) drive medical and geophysical imaging; spectral geometry ("can one hear the shape of a drum?", Kac 1966) connects analysis to topology; and the mathematical theory of quantum chaos, topological wave physics, and metamaterials continues to generate new PDE and spectral questions. Every modern physics domain consumes D03's results daily: D20 uses spectral theory and special functions; D17 assumes the manifold/formalism of Ch. 13; D21 uses distribution theory; D42 discretizes the well-posed problems stated here. D03 is authored early in the corpus precisely because it is consumed everywhere (BLUEPRINT §§5–6).

## 1.8 Notation conventions adopted here

Consistent with RECONNAISSANCE §5: vectors are bold lowercase (**r**, **v**); scalar fields lowercase (u, φ, ψ); operators in roman capitals or script (L, Δ, ∇); distributions in blackboard/calligraphic font (δ, PV); groups in capitals (SO(3), SU(2), O(1,3)) with lowercase algebras (so(3), su(2)); special functions in standard notation (J_n, P_l^m, Y_l^m, H_n, Ai, ₂F₁, M, W, sn/cn/dn); SI units throughout with c and ℏ retained explicitly where their presence carries meaning; dimensionless parameters (Reynolds number, Mach number, WKB parameter ε) defined where introduced. All symbols are defined at first use.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(§§2.1–2.6 in this installment, covering the ancient world through the 19th century; §§2.7–2.12 — the 20th century, modern developments, and historical controversies — continue in Installment 02.)*

**Editorial note on method.** This history distinguishes *mathematical development* (new theorems, methods, rigor) from *physical application* (new laws, phenomena). Many results credited to "mathematical physicists" were discovered as tools for a specific physical problem and only later recognized as general mathematics — and vice versa. Dates are Level A where standard; interpretive claims are Level B.

## 2.1 Babylonian and Greek mathematics: the substrate

The mathematical tools available to early mathematical physics were built in Mesopotamia and the Greek world.

**Babylonian mathematics** (c. 2000–300 BCE) possessed sophisticated arithmetic, quadratic-equation solution, and — crucially for later astronomy — the ability to compute with what amounts to trigonometric interpolation (the "zigzag" and epicyclic schemes predicting planetary positions to arcminute accuracy). Their astronomy was kinematic: it predicted positions without causal theory. This separation of *description* from *explanation* is the first instance of the pattern mathematical physics later exploits — a predictive mathematical structure whose physical interpretation is secondary.

**Greek mathematics** supplied the deductive method and the required geometry:

- **Euclid's *Elements*** (c. 300 BCE): axiomatic geometry; the Eudoxean theory of proportion handling incommensurables.
- **Eudoxus of Cnidus** (c. 408–355 BCE) and **Archimedes** (c. 287–212 BCE): the *method of exhaustion* — the ancestor of integration — and Archimedes' computation of areas and volumes (parabola segment, sphere volume) by exhaustion arguments that anticipate the definite integral.
- **Apollonius of Perga** (c. 240–190 BCE): conic sections, later indispensable to orbital mechanics.
- **Archimedes' mechanics**: statics of the lever and floating bodies — equilibrium problems solved mathematically, the earliest sustained example of mathematical physics proper.

What Greek mathematics lacked was the *function concept* and the *infinite process* as a legitimate object: exhaustion was a proof technique, not a calculus. The conceptual gap between "area under a curve" and "integral as an operation" is the gap the 17th century closed.

## 2.2 The early modern calculus: Newton and Leibniz

The invention of calculus (1665–1684) is the founding event of mathematical physics. Two men invented it independently, in different notations, for different purposes.

**Isaac Newton** (1643–1727) developed "fluxions" in 1665–66 (during the plague years at Woolsthorpe) and published the method in *De analysi* (1669, circulated) and *De methodis seriem et fluxionum* (1671, published posthumously 1736). His notation — ẋ, ẍ for fluxions — survives in physics today (dots for time derivatives). Newton's calculus was a tool for physics: the *Principia Mathematica* (1687) states the laws of motion and gravitation as geometric propositions proved by limiting arguments that are, in substance, calculus. The inverse-square law appears as an ODE problem: the orbit problem reduces to solving a differential equation, and Newton solves it by geometric series and quadrature.

**Gottfried Wilhelm Leibniz** (1646–1716) invented the differential and integral calculus independently (1684, *Nova methodus pro maximis et minimis*) and — decisively for physics — supplied the notation still used: dx, dy, ∫, d/dx, and the elegant symmetric formulation of differentiation rules. Leibniz's notation is not cosmetic: it makes the chain rule, substitution, and integration by parts structurally transparent, which is why physics adopted it almost universally. The priority dispute between Newton and Leibniz (fueled by national rivalry and incomplete publication) is a famous episode in the history of science; the modern assessment is that both invented the calculus independently, and that Leibniz's notation was decisively superior for applications. (Level A as history; the dispute itself is treated further in Installment 02, §2.12.)

The Bernoulli family — Jakob (1654–1705), Johann (1667–1748), and Daniel (1700–1782) — turned the calculus into a working tool: Jakob's *Ars Conjectandi* (1713) founded probability theory; Johann and Daniel solved problems in mechanics, hydraulics, and the vibrating string that defined the agenda for the next century.

**Jean le Rond d'Alembert** (1717–1783) wrote the first PDE of physics: in 1747 he derived the **one-dimensional wave equation**

∂²u/∂t² = c² ∂²u/∂x²,   (c = wave speed, m s⁻¹)

for the vibrating string, and gave its general solution u(x,t) = f(x−ct) + g(x+ct) — a superposition of right- and left-moving waves. This is the founding document of PDE theory: the first equation whose *solution structure* (propagation along characteristics, finite propagation speed) was understood as a mathematical fact about the equation itself, not merely as a description of a particular string. (Level A.)

## 2.3 Euler: the consolidation

**Leonhard Euler** (1707–1783) is the central figure of 18th-century mathematical physics. His *Mechanica* (1736) recast Newtonian dynamics in analytic form; the *Introductio in analysin infinitorum* (1748) and *Institutiones calculi differentialis* (1755) / *Institutionum calculi integralis* (1768–1770) systematized the calculus. Euler's contributions to what is now mathematical physics include:

- **The concept of a function** as an analytic expression — the seed of the modern notion.
- **Euler's equations for fluid flow** (1757) — the first continuum field equations, still central to fluid mechanics (PHYS-D08).
- **The calculus of variations**: Euler's equation (1744) — the necessary condition δ∫L dt = 0 ⟹ d/dt(∂L/∂ẋ) − ∂L/∂x = 0 — which Lagrange later generalized and which underlies all of analytical mechanics (PHYS-D02).
- **Euler–Lagrange equations**, the **Euler angles**, **Euler's formula** e^{iθ} = cos θ + i sin θ (connecting trigonometry and complex exponentials — the mathematical basis of Fourier analysis and quantum mechanics), and **Euler's method** for ODEs.
- Work on the vibrating string that anticipated Fourier: Euler argued (incorrectly, as it turned out) that only sinusoidal solutions were admissible because "arbitrary" functions were not analytic — a controversy resolved only by Fourier's work (§2.4).

Euler's sheer range — he published on everything from lunar theory to graph theory — makes him the prototype of the mathematical physicist: a single mind holding analysis, geometry, mechanics, and number theory together.

## 2.4 Fourier, Poisson, and the birth of series methods

**Joseph Fourier** (1768–1830) submitted his memoir on heat conduction to the Paris Academy in 1807; it was rejected for insufficient rigor but published in revised form as *Théorie analytique de la chaleur* (1822) [D03-B02]. Its content is foundational on several levels:

- The **heat equation** ∂u/∂t = κ ∇²u (κ = thermal diffusivity, m² s⁻¹) — the first parabolic PDE and the prototype of all diffusion equations.
- The claim that *any* function can be represented as a trigonometric series — the **Fourier series** f(x) = a₀/2 + Σ[a_n cos(nx) + b_n sin(nx)] with coefficients given by orthogonality integrals. This was revolutionary and, at the time, scandalous: it asserted that discontinuous and "arbitrary" functions were legitimate objects of analysis.
- The **separation-of-variables method**: writing u(x,t) = X(x)T(t) reduces the PDE to ODEs — the technique that generates eigenfunction expansions throughout physics.
- The **Fourier transform** in embryo (the integral representation), later developed into the transform theory of Chapter 7.

The rigor gap Fourier left — under what conditions does the series converge to the function? — was closed by **Dirichlet** (1829, convergence theorem for piecewise-smooth functions), **Riemann** (1867, sharper criteria), and **Cantor** (1870s, pathological functions). The **Poisson kernel** and **Poisson integral formula** (Siméon-Denis Poisson, 1820s) gave the solution of the Dirichlet problem for the disk and remain the model for boundary-value methods. The **Dirichlet problem** itself — find a harmonic function with prescribed boundary values — was posed by Dirichlet in his lectures (1850s) and became the archetype of elliptic boundary-value theory. **Carl Neumann** (1832–1925) and others extended potential theory.

The **Laplace equation** ∇²φ = 0 and **Poisson equation** ∇²φ = −ρ/ε₀ had been studied by Laplace (Mécanique céleste, 1799–1825; Théorie analytique des probabilités, 1812) in celestial mechanics and probability; their potential-theoretic significance was developed through the 19th century into what is now potential theory.

## 2.5 Green's Essay: the origin of Green's functions

**George Green** (1793–1841), a Nottingham baker's son with no university education, published *An Essay on the Application of Mathematical Analysis to the Theories of Electricity and Magnetism* (1828) [D03-B01] — a work so far ahead of its time that it was ignored until Maxwell rediscovered and championed it in the 1850s. Its central object is what we now call a **Green's function**: Green sought a function G(**r**, **r'**) satisfying ∇²G = δ(**r** − **r'**) — though he did not have the delta function; he expressed the singularity through a limiting process — such that the potential at **r** due to a unit source at **r'** could be written as an integral. The **Green's identities** (integration by parts for the Laplacian) that convert volume integrals into boundary integrals are Green's second great legacy.

Green's essay is the founding document of three things: potential theory, the method of eigenfunction expansion (he expanded solutions in eigenfunctions of the Laplacian on a domain — the ancestor of Sturm–Liouville theory), and the entire apparatus of Green's functions that this treatise develops in Chapter 6. Its delayed recognition is a canonical case study in how mathematical physics advances: the mathematics was complete in 1828, but the physics that needed it (electromagnetism, potential theory) was not yet mature enough to demand it. Level A for content and dates.

## 2.6 The 19th century: rigor, geometry, groups, and functions

The second half of the 19th century transformed mathematical physics from a collection of techniques into a rigorous discipline.

**Cauchy and complex analysis.** Augustin-Louis Cauchy (1789–1857) founded complex analysis in the 1820s (Cauchy's theorem, residues, the Cauchy integral formula) and posed the **Cauchy problem**: given a PDE and data on a non-characteristic hypersurface, does a solution exist and is it unique? His 1842 counterexample — u_t = u_x with data u(x,0) = 0 for x ≤ 0 but u(x,0) = e^{−1/x²} for x > 0 — shows non-uniqueness for smooth (non-analytic) data, anticipating the Cauchy–Kovalevskaya theorem (1875, below) and the modern theory of characteristics.

**Sturm–Liouville theory.** Charles-François Sturm (1803–1855) proved oscillation theorems for second-order ODEs (1833–1836); Joseph Liouville (1809–1882) formulated the eigenvalue problem that bears both names (1836–37):

−(p u')' + q u = λ w u on [a,b], with self-adjoint boundary conditions.

Sturm–Liouville theory established that eigenvalues are real, eigenfunctions orthogonal and complete — the spectral foundation of quantum mechanics and of every eigenfunction expansion in physics. Liouville also worked on celestial mechanics (stability, the three-body problem) and on differential Galois theory.

**Special functions.** The 19th century generated the special-function canon: **Adrien-Marie Legendre**'s associated Legendre functions (1785, 1788); **Friedrich Bessel**'s cylinder functions (1824) for cylindrical problems; **George Airy's** equation (1838) for the rainbow and diffraction; **Carl Jacobi**'s elliptic functions and theta functions (1820s–40s); **Kummer**'s confluent hypergeometric function (1837); **Mathieu**'s equation for periodic potentials (1868); **Hermite** polynomials (1864); **Laguerre** polynomials (1879); the **Weierstrass ℘-function** (1880s) unifying elliptic-function theory. Each arose from a physical problem — vibrations, heat, celestial mechanics, quantum mechanics (the last three anticipating their physics by decades) — and each is now a chapter of pure analysis. Whittaker and Watson's *A Course of Modern Analysis* [D03-B07] (first edition 1902) codified the theory.

**Riemann and the geometric turn.** Bernhard Riemann's 1854 Göttingen habilitation lecture *Über die Hypothesen, welche der Geometrie zu Grunde liegen* [D03-B03] proposed that space is a manifold equipped with a metric — the founding document of Riemannian geometry, which Einstein would later use for general relativity (PHYS-D17). Riemann also made decisive contributions to complex analysis (Riemann surfaces, the Riemann mapping theorem), to the theory of the zeta function, and — in an 1860 paper — to the wave equation of acoustic and optical propagation. The geometric viewpoint — that physics might be geometry — became one of the deepest themes of 20th-century physics. Christoffel (covariant differentiation, 1869), Ricci, Levi-Civita (parallel transport, 1917), and Killing (symmetries of spaces) completed the tensor-calculus machinery through the end of the century.

**Weierstrass and rigor.** Karl Weierstrass (1815–1897) supplied the ε–δ foundations of analysis (his Berlin lectures, published posthumously), the theory of analytic functions (power-series representation, analytic continuation), and the classification of singularities. His insistence on rigor transformed analysis from a collection of formal manipulations into a deductive science — the precondition for the 20th-century functional-analytic revolution.

**Lie and transformation groups.** Sophus Lie (1842–1899) developed the theory of continuous transformation groups [D03-B04] — the objects now called Lie groups and Lie algebras — in a series of memoirs (1876–1893). Lie's program was explicitly physical: he sought to classify the symmetries of differential equations, with the goal of reducing them to quadratures. His "third theorem" (a finite-dimensional Lie algebra integrates to a Lie group, under conditions) and the classification of simple Lie algebras (completed by Killing and Cartan in the 1890s–1900s) became the mathematical language of particle physics and quantum mechanics. The distinction between *mathematical* development (the group theory) and *physical* application (symmetry of nature) is sharpest here: Lie's groups were invented to solve differential equations, and their physical significance emerged later.

**Function theory and the French school.** Cauchy, Liouville, Hermite, and Poincaré developed the theory of functions of a complex variable — analytic continuation, entire functions, the classification of singularities — which became the language of quantum mechanics (wavefunctions as analytic functions) and of dispersion relations in physics. Poincaré's *Les méthodes nouvelles de la mécanique céleste* (1892–99) introduced asymptotic series and brought rigor to perturbation theory in celestial mechanics.

**The 19th-century synthesis.** By 1900 mathematical physics had its modern skeleton: calculus and its rigor (Weierstrass), differential equations (Cauchy, Sturm–Liouville), series and transforms (Fourier, Poisson), potential theory (Green, Laplace, Neumann), geometry (Riemann), and groups (Lie). What it lacked was the 20th century's three revolutions: functional analysis (Hilbert, Banach, Sobolev, Schwartz), the geometric unification of physics (Einstein), and the quantum-mechanical reinterpretation of the wave equation (Schrödinger, Heisenberg). Those developments, and the 20th-century PDE theory (Hadamard, Leray, Sobolev, Schwartz), distributions, asymptotics (Debye, WKB), operator theory, and the modern theory of integrable systems and inverse problems, continue in Installment 02.

---

*Installment 1 ends at §2.6 (19th-century synthesis). Installment 2 continues Part 2 (§2.7 onward: functional analysis, distributions, 20th-century PDE theory, asymptotics, Lie theory completion, integrable systems, and §2.12 controversies) and begins Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          2 (historical development, through §2.6 / 19th c.)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2 partial)
COMPLETED SECTIONS:    Blueprint read (MASTER_DIRECTIVE); D03 reconnaissance;
                       TOC/allocation; bibliography (60 entries); Part 1 complete;
                       Part 2 §§2.1–2.6 (Babylonian→19th-century synthesis)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.7–2.12 (20th century + controversies); Parts 3–15 (see TOC)
APPROXIMATE WORD COUNT: ~4,960 of 80,000 target (~6%)
SOURCES CONSULTED:     Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93;
                       Courant–Hilbert 1924–37; Whittaker–Watson; Schwartz 1950–51;
                       Bender–Orszag; Olver 1974; Evans; Reed–Simon; DLMF
EQUATIONS DOCUMENTED:  wave equation (d'Alembert 1747); Euler–Lagrange eqn;
                       heat equation; Sturm–Liouville problem; Fourier series;
                       PDE classification example (Part 1 §1.4-adjacent worked example)
IMPORTANT CONCEPTS ESTABLISHED: mathematical physics as discipline; well-posedness
                       (Hadamard three conditions); Green's function origin; separation
                       of variables; Sturm–Liouville spectral theory; Lie groups;
                       distribution theory (preview); asymptotics (preview)
CROSS-REFERENCES CREATED: PHYS-D01 (mechanics), D02 (analytical mechanics/Noether),
                       D04 (units/dimensional analysis), D08 (fluids), D10/D14 (waves/optics),
                       D11/D12/D16/D17/D21 (EM/relativity/QFT), D20 (QM), D26/D27 (condensed
                       matter), D36 (plasma), D42 (computational), D49 (nonlinear/solitons)
UNRESOLVED RESEARCH QUESTIONS: none blocking; historical controversies deferred to Inst-02 §2.12
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-02.md — Part 2 §§2.7–2.12
                       (20th century: Hilbert school, Sobolev, Schwartz distributions,
                       Hadamard well-posedness, Leray weak solutions, Debye/WKB asymptotics,
                       Killing–Cartan/Weyl Lie theory, integrable systems/Painlevé/IST,
                       corrected attributions) then Part 3 Ch. 3A–3C.
```
