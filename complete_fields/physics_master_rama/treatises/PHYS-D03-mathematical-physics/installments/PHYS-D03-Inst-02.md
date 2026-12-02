---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "6,060 (wc -w, this installment; cumulative ~11,026)"
completion_status: "IN PROGRESS — Installment 2 of ~30 (see continuity record)"
academic_level: Graduate
prerequisite_knowledge: "Advanced calculus, linear algebra, basic ODEs/PDEs, complex analysis"
primary_subjects: "PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems"
related_domains: "PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49"
mathematical_requirements: "Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, functional analysis"
experimental_requirements: "None (methods discipline)"
primary_sources: "Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934"
secondary_sources: "Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; Nakahara; DLMF"
known_limitations: "Installments 3–30 pending; Parts 2–15 incomplete; Part 3 vocabulary begins here in compressed form (full taxonomy continues in Inst-03+)"
next_installment: "PHYS-D03-Inst-03.md (Part 3 §§3.1–3.6 formal development + §3.12–3.13)"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      6,060 (wc -w, this installment; cumulative ~11,026)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate
PREREQUISITE KNOWLEDGE: Advanced calculus, linear algebra, basic ODEs/PDEs, complex analysis
PRIMARY SUBJECTS:       PDE theory, special functions, asymptotics, distributions, operator theory, Lie theory, differential geometry, calculus of variations, integrable systems, inverse problems
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Multivariable calculus, ODE/PDE theory, complex analysis, linear algebra, functional analysis
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES:        Green 1828; Fourier 1822; Riemann 1854; Lie 1888–93; Courant–Hilbert 1924–37; Sobolev 1936; Schwartz 1950–51; Hörmander 1983–85; Leray 1934
SECONDARY SOURCES:      Arfken–Weber–Harris; Bender–Orszag; Olver 1974; Evans; Reed–Simon; Varadarajan; Frankel; Nakahara; DLMF
KNOWN LIMITATIONS:      Installments 3–30 pending; Parts 2–15 incomplete; Part 3 vocabulary begins here in compressed form (full taxonomy continues in Inst-03+)
NEXT INSTALLMENT:       PHYS-D03-Inst-03.md (Part 3 §§3.1–3.6 formal development + §3.12–3.13)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.7–2.15 (complete — 20th century, modern developments, controversies, abandoned approaches); Part 3 commenced in compressed glossary form (§§3.A–3.D, core vocabulary) · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7.

**Editorial note on method.** Continuation of Installment 01's conventions. Historical dates and attributions are Level A unless marked; interpretive claims about motives or reception are Level B. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (concluded)


![PHYS-D03 Mathematical Physics: Nearly-free electron bands E(k) — 1D lattice](assets/plots/bands_e_k.png) <!-- asset:PHYS-D03-bands_e_k.png -->
## 2.7 Hilbert and the Göttingen school: functional analysis is born

The 20th century's first mathematical-physics revolution was the transformation of analysis into **functional analysis** — the study of infinite-dimensional spaces of functions and the operators acting on them.

**David Hilbert** (1862–1943) supplied the decisive tool. Between 1904 and 1910 he developed the theory of **integral equations**, published as *Grundzüge einer allgemeinen Theorie der linearen Integralgleichungen* (1912) [D03-B06]. His program solved the equation

λu(s) − ∫_a^b K(s,t) u(t) dt = f(s)

for arbitrary continuous kernels K — a formulation broad enough to encompass boundary-value problems (via Green's-function kernels), eigenvalue problems, and eventually quantum mechanics. The outcome was the **Fredholm alternative**: the integral operator is either invertible or has a nontrivial kernel; there is no middle case. This alternative, and the accompanying spectral theory for self-adjoint kernels, is the ancestor of every modern spectral theorem.

Hilbert's **23 problems** (addressed at the International Congress of Mathematicians, Paris, 1900) included several that shaped mathematical physics: the sixth problem asked for the axiomatization of physics; the twentieth asked whether boundary-value problems of calculus of variations always have solutions (resolved partially by Tonelli and, definitively for key cases, by modern direct methods [D03-B32]). Hilbert's own work on the calculus of variations — the **Hilbert invariant integral** — and on integral equations created what became the **Göttingen school**: Richard Courant (*Methods of Mathematical Physics* [D03-B06], 1924–37, written with Hilbert), Kurt Friedrichs (who gave rigorous meaning to quantum field operators and to weak solutions), and Franz Rellich (spectral theory of unbounded operators). The school made Göttingen the world center of mathematical physics through the 1920s–30s.

**Parallel developments.** Maurice Fréchet (1906) defined metric spaces; Stefan Banach (*Théorie des opérations linéaires*, 1932) systematized normed spaces and proved the **Banach fixed-point theorem** that underlies modern ODE existence proofs. John von Neumann, in *Mathematische Grundlagen der Quantenmechanik* (1932, English 1955), placed quantum mechanics on rigorous Hilbert-space foundations — self-adjoint operators, spectral theorem, the mathematical statement that observables correspond to self-adjoint operators with real spectra [D03-B30, B31; history in D03-B57]. Hilbert space — complete inner-product space — became the canonical state space of quantum mechanics (physics → PHYS-D20; the mathematics is ours).

## 2.8 The Russian and Soviet school: Sobolev spaces and distributions

The second foundational stream came from Russia. The **Chebyshev–Markov school** (Pafnuty Chebyshev, 1850s–80s; Andrei Markov) had already supplied extremal problems, orthogonal polynomials (Chebyshev polynomials), and probability inequalities that fed approximation theory. The decisive 20th-century contributions were:

- **Sergei Sobolev** (1908–1989): his 1936 paper *Méthode nouvelle à résoudre le problème de Cauchy pour les équations linéaires hyperboliques normales* [D03-B09] introduced **generalized solutions** — solutions defined not by pointwise differentiation but by integral identities — together with the function spaces (now **Sobolev spaces** H^s) on which they live. Sobolev's insight was that the natural regularity class for solutions of PDEs is not C^k but "k weak derivatives in L²," which is both weaker (more solutions exist) and stronger (enough structure for the theorems) than continuity.
- **The Gel'fand school**: Israel Gel'fand and his collaborators (Georgii Shilov, Minoru Naimark, Mark Krein) developed generalized functions, rigged Hilbert spaces, and the representation theory of noncompact groups (*Generalized Functions* [D03-B11], 1958–66). The **Gel'fand–Naimark theorem** (1943) and **Gel'fand triple** (rigged Hilbert space Φ ⊂ H ⊂ Φ′) became the mathematical backbone of quantum mechanics' generalized eigenvectors (Dirac's |x⟩ notation made rigorous).
- **Spectral theory at research depth**: E. C. Titchmarsh's *Eigenfunction Expansions* [D03-B13] (1937/1946) codified Sturm–Liouville theory for singular problems; Mark Krein's theory of self-adjoint extensions handled the boundary conditions of unbounded operators; the **Gelfand–Levitan** inverse spectral theory (1950s) solved the inverse problem of reconstructing a Sturm–Liouville operator from its spectral data — the ancestor of all inverse spectral theory (Ch. 19).

## 2.9 Distributions: legitimizing the delta function

The delta function δ(x − x₀) — introduced heuristically by Dirac in *The Principles of Quantum Mechanics* (1930) to formalize position eigenstates — was a scandal to analysts: it is not a function in any classical sense. Sobolev's generalized solutions (1936) contained the germ, but the definitive theory came from **Laurent Schwartz**: *Théorie des distributions* (1950–51) [D03-B10] defined **distributions** (now also called generalized functions) rigorously as continuous linear functionals on spaces of smooth compactly supported test functions, proved the fundamental theorem (every distribution has derivatives of all orders), and legitimized δ and its derivatives as bona fide objects. The parallel development by Gel'fand–Shilov [D03-B11] and Ehrenpreis gave equivalent formulations. **Lars Hörmander's** *The Analysis of Linear Partial Differential Operators* (1983–85) [D03-B15] remains the definitive modern treatment.

Distribution theory changed what "solution" means. A PDE need not have classical solutions; Green's functions are distributions; Fourier transforms extend to tempered distributions — the machinery that makes quantum field theory's operator-valued distributions and Feynman propagators mathematically expressible (§3.7; Part 6). It is perhaps the clearest example in mathematical physics of a tool invented for one problem (rigorizing Dirac's δ) becoming the universal language of the field.

## 2.10 PDE theory: well-posedness, weak solutions, and the Navier–Stokes problem

The 20th century made Hadamard's trichotomy into a theorem-bearing discipline.

**Well-posedness.** Jacques Hadamard's *Lectures on Cauchy's Problem* (1923) [D03-B08] named the three conditions — existence, uniqueness, continuous dependence on data — and classified problems by whether they satisfy them. Cauchy's 1842 counterexample (§2.6) and Holmgren's uniqueness theorem (1901, for analytic coefficients) bracketed the theory: analyticity of data is sufficient (Cauchy–Kovalevskaya, 1875) but far from necessary, and Hadamard showed that even existence can fail.

**Weak solutions.** The decisive move was Sobolev's: define a solution by its integral identity rather than pointwise. **Jean Leray's** 1934 paper *Sur le mouvement d'un liquide visqueux emplissant l'espace* [D03-B16] constructed **weak (Leray–Hopf) solutions** of the Navier–Stokes equations — solutions in the energy class with finite dissipation — proving global existence but not uniqueness or regularity. This began the modern program: **O. A. Ladyzhenskaya** and collaborators (summarized in [D03-B46]) developed the energy-method and regularity theory; **Roger Temam**'s monograph [D03-B47] and Evans's PDE text [D03-B27] made weak-solution theory standard; Hörmander [D03-B15] supplied the microlocal machinery. The **Navier–Stokes regularity problem** — whether Leray–Hopf solutions are smooth — is a Clay Millennium Prize problem (open; Level A as an open problem). This is the paradigmatic mathematical-physics problem: a physical law (Newtonian fluid mechanics) whose mathematical status is unresolved after a century.

**Related threads.** Energy methods and maximum principles (proving qualitative properties without solving); the theory of characteristics and propagation of singularities (which evolved into **microlocal analysis** — Hörmander's wavefront sets and propagation-of-singularities theorems); the theory of hyperbolic conservation laws (Rankine–Hugoniot conditions, entropy solutions — Lax 1957; Kruzhkov 1970); and the modern regularity theory of elliptic and parabolic equations (De Giorgi–Nash–Moser estimates, 1957–60).

## 2.11 Asymptotic analysis: from Stokes to WKB to uniform methods

Asymptotic methods — approximations valid in a limit, with controlled (or estimable) error — became a discipline of their own.

- **George Gabriel Stokes** (1849) [D03-B18] derived the first asymptotic expansion for Bessel-type integrals — the seed of the **method of steepest descent**, later developed by Debye (1909) and made rigorous in the 20th century.
- **The WKB method** (Wentzel 1926, Kramers 1926, Brillouin 1926, independently) approximates solutions of equations with a small parameter ε by u ~ exp(iS/ε) times an amplitude — the mathematical foundation of semiclassical quantum mechanics and of geometric optics. **Langer's** uniform approximation (1931) handled the turning-point breakdown that plagues naive WKB.
- **The Olver school**: Frank Olver's *Asymptotics and Special Functions* (1974) [D03-B24] and the *DLMF* [D03-B51] codified uniform asymptotic theory; **Bender–Orszag** (1978) [D03-B23] made asymptotics the standard graduate toolkit.
- Modern developments include **hyperasymptotics** and **resurgence** (the study of how divergent asymptotic series encode exact information via exponentially small terms — Écalle, 1980s; Dorigoni and collaborators), which have revealed deep structure in both integrable systems and quantum mechanics.

Asymptotic analysis is where mathematical physics most directly meets computation: most "solutions" used in physics are asymptotic approximations whose errors are understood but rarely bounded rigorously.

## 2.12 Groups, geometry, and the relativity era

**Lie theory completed.** Sophus Lie's program (§2.6) was finished by **Élie Cartan** and **Wilhelm Killing** (classification of simple Lie algebras, 1888–1900), **Hermann Weyl** (representation theory, the unitary trick, Peter–Weyl theorem 1927), and **Claude Chevalley** (algebraic groups, 1930s–50s). Weyl's work made representation theory the language of quantum mechanics and particle physics: irreducible representations of compact groups are the classification scheme for angular momentum, spin, and internal symmetries. **Cartan's moving frames** and the theory of connections supplied the language of modern differential geometry.

**Geometry becomes physics.** Riemann's 1854 lecture (§2.6) found its physical realization in **Einstein's** general relativity (1915): spacetime is a Lorentzian manifold, gravity is curvature, and the field equation G_{μν} = 8πG T_{μν}/c⁴ is a geometric PDE. Mathematical physicists supplied the machinery: Levi-Civita's parallel transport, Weyl's gauge principle (1918, originally for electromagnetism — later the template for Yang–Mills theory), and **Shiing-Shen Chern**'s work on characteristic classes and Chern–Weil theory, which connected curvature to topology (the mathematical foundation of gauge theory's topological invariants). The physics of these theories belongs to D16/D17/D21; the geometry belongs here (Ch. 13).

## 2.13 Integrable systems: from Kowalevski to solitons

The 19th-century seeds — Sofia Kovalevskaya's 1889 analysis of the rigid body (her top is one of only three integrable cases), **Painlevé's** classification of second-order ODEs with the Painlevé property (no movable critical points; 1895–1900) [D03-B05], and Liouville's theorem on integrable Hamiltonian systems — bore fruit in 1967 when **Gardner, Greene, Kruskal, and Miura** discovered that the Korteweg–de Vries equation supports soliton solutions, and **Lax** (1968) reformulated integrability as an isospectral flow u_t = [L, A] preserving the spectrum of an operator L. The **inverse scattering transform** (IST) then emerged as a nonlinear analogue of Fourier analysis: solve a nonlinear PDE by spectral methods on an associated linear problem. The mathematical theory was codified by Ablowitz–Clarkson [D03-B42], Calogero–Degasperis [D03-B48], and Drazin–Johnson [D03-B45]. The physical systems (water waves, optical fibers, plasmas) belong to PHYS-D49; the Painlevé transcendents themselves are special functions of Ch. 8.

## 2.14 Modern developments (1970–present)

- **Microlocal analysis** (Hörmander and successors): wavefront sets, propagation of singularities, pseudodifferential operators — the refined tool for "where" singularities travel in phase space.
- **Spectral geometry**: Mark Kac's 1966 question "Can one hear the shape of a drum?" launched the field of inverse spectral theory — reconstructing geometry from spectra (developments through the 1990s–2000s; many inverse spectral problems remain open).
- **Inverse problems**: Calderón's 1980 electrical impedance tomography problem (recover conductivity from boundary voltage/current measurements) founded modern inverse problem theory; uniqueness was proven in key cases by Sylvester–Uhlmann (1987) and successors; stability is generally logarithmic or worse — a reminder that well-posedness fails in important applications.
- **Quantum chaos and wave physics**: the mathematical theory of quantum ergodicity, scarred eigenfunctions, and topological wave phenomena continues to generate new spectral and PDE questions (Level A–B as active fields).
- **Resurgence and transseries** (1980s–present): divergent asymptotic series carry exact nonperturbative information; the theory is now a bridge between integrable systems, quantum mechanics, and resurgent mathematics.

## 2.15 Historical controversies, corrected attributions, and abandoned approaches

**Rigor vs. intuition.** The central tension of mathematical physics is the gap between formal manipulation and theorem. Fourier's 1807 memoir was rejected for insufficient rigor; Green's 1828 essay was ignored for a quarter-century; Cauchy–Kovalevskaya (1875) gives existence only for *analytic* data — a result mathematicians of the time found unsatisfying because it excludes most physically relevant data. Sobolev and Schwartz resolved this by changing the definition of "solution" — a philosophical move disguised as technical progress. The modern consensus (Level A as history): rigor is not the enemy of intuition but its guarantor; the price was that "solution" became a technical term with precise meaning.

**Corrected attributions.** (i) **Gauss vs. Legendre on non-Euclidean geometry**: Gauss privately developed hyperbolic geometry by 1824–31 (famously reluctant to publish, calling it "the fear of the Boeotians"); Legendre published results on spherical geometry in 1824 and attempted non-Euclidean geometry independently. Gauss's unpublished notebooks show priority for the intrinsic concept; Legendre's published work was the first public treatment. (ii) **Riemann vs. Weierstrass**: Riemann's 1851 dissertation and 1857 Abel-prize essay introduced Riemann surfaces via the Dirichlet principle — which Weierstrass attacked in 1870 as unproven; the principle was eventually justified by Hilbert (1900) and uniformization theory, but the episode shows rigor's cost: Riemann's intuition outran available proof technology by half a century. (iii) **Sturm–Liouville**: Sturm proved the oscillation theorems; Liouville formulated the eigenvalue problem; the joint name obscures that the completeness theorem was only fully proved by Hilbert (1904–10) and Weyl (1910). (iv) **Euler–Lagrange equations**: the equation was derived by Euler in 1734 for the simplest variational problems; Lagrange's *Mécanique analytique* (1788) gave the general form in generalized coordinates — the naming credits the popularizer over the originator, a common pattern in physics nomenclature. (v) **The d'Alembert wave equation**: d'Alembert (1747) gave the general solution; earlier string analyses by Taylor (1713) and the Bernoullis contained the wave equation implicitly — d'Alembert's priority is for the *general solution structure*, not the equation.

**Abandoned approaches.** (i) **Luminiferous ether**: the mechanical medium for light waves was abandoned after Michelson–Morley (1887) and Einstein's relativity (1905/1915); Poincaré and Lorentz's "contraction" interpretations preserved the mathematics while abandoning the medium — a case where the equations survived the ontology's death. (ii) **Action at a distance**: Newton's instantaneous gravitation and the Laplacian potential were superseded by field theory (Maxwell 1865; Einstein 1915), but the *mathematics* — Green's functions, potentials — survived as the working language. (iii) **Hilbert's program** in quantum mechanics: von Neumann's 1932 work showed that hidden-variable theories compatible with quantum statistics cannot reproduce quantum mechanics — a mathematical result that ended a research program. (iv) **Dirac's large-number hypothesis** (1937): coincidences among dimensionless ratios of physical constants — speculative, never confirmed, but historically important as an early attempt at a "theory of everything" numerology. (v) **Classical electron theory** (Lorentz, Abraham): the electron as a charged sphere had divergent self-energy; it was replaced by quantum electrodynamics, whose renormalized version inherits the same divergences as a calculational tool — an instructive case where the abandoned theory's pathology became the mature theory's technical apparatus.

**Part 2 complete.**

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (begun)

*Note: this installment introduces the core analytic vocabulary in compressed glossary form. The formal problem-type taxonomy (§3.1), boundary-condition taxonomy (§3.4), eigenfunction-expansion concepts (§3.6), and the full terminology distinction tables and misconceptions catalog (§§3.12–3.13) continue in Installment 03.*

For each term: formal definition; physical meaning; conditions; mathematical representation; canonical example; common misunderstanding.

## 3.A Problem and solution concepts

**3.A.1 Well-posedness.** *Definition:* A problem is **well-posed in the sense of Hadamard** [D03-B08] if (i) a solution exists, (ii) the solution is unique, and (iii) the solution depends continuously on the data. *Physical meaning:* physical laws should predict uniquely and stably; an ill-posed problem means the theory fails to determine the future from the present. *Conditions:* depends on the function class; e.g., the Cauchy problem for Laplace's equation is ill-posed (existence fails for generic smooth data, uniqueness fails for analytic data on a curve in 2D, continuous dependence fails catastrophically). *Representation:* Hadamard's 1923 trichotomy; energy estimates typically prove conditions (ii)–(iii). *Example:* heat equation forward in time is well-posed; backward in time is ill-posed. *Misunderstanding:* "a solution exists" is not enough — stability is the physically crucial condition; numerical noise exploits instability.

**3.A.2 Elliptic/hyperbolic/parabolic classification.** *Definition:* For a second-order linear PDE a u_xx + 2b u_xy + c u_yy + … = 0, the **discriminant** Δ = b² − ac classifies: Δ < 0 elliptic (no real characteristics, boundary-value problems, maximum principle), Δ > 0 hyperbolic (two characteristic families, initial-value problems, finite propagation speed), Δ = 0 parabolic (one characteristic family, initial-value problems, infinite propagation speed, smoothing). *Physical meaning:* elliptic ↔ equilibrium/steady-state; hyperbolic ↔ wave propagation; parabolic ↔ diffusion. *Conditions:* the classification is local and extends to higher dimensions via the principal symbol's signature. *Representation:* normal forms ∇²u = f (elliptic), u_tt − c²∇²u = 0 (hyperbolic), u_t − κ∇²u = 0 (parabolic). *Example:* Poisson equation (elliptic), wave equation (hyperbolic), heat equation (parabolic). *Misunderstanding:* classification is about the *operator*, not the solution; a hyperbolic equation can have smooth solutions, an elliptic one can have singular ones.

**3.A.3 Green's function and fundamental solution.** *Definition:* A **fundamental solution** E(**x**) of a linear differential operator L satisfies LE = δ(**x**) — the response to a point source. A **Green's function** G(**x**, **x'**) satisfies LG = δ(**x** − **x'**) *with specified boundary conditions on a domain*; the solution of Lu = f is u(**x**) = ∫ G(**x**, **x'**) f(**x'**) d**x'**. *Physical meaning:* the Green's function is the response kernel — the potential at **x** due to a unit source at **x'**. *Conditions:* boundary conditions determine the Green's function; the free-space (fundamental) solution corresponds to no boundary or radiation conditions. *Representation:* distributions (both are generally distributions, not functions); reciprocity G(**x**,**x'**) = G(**x'**,**x**) for self-adjoint L. *Example:* G = 1/(4πr) for −∇² in ℝ³; outgoing e^{ikr}/(4πr) for Helmholtz. *Misunderstanding:* "Green's function" often used loosely for both; also, Green's function is not unique without boundary conditions — a common source of confusion in physics texts.

**3.A.4 Distribution.** *Definition:* A **distribution** (generalized function) [D03-B10] is a continuous linear functional on a space of test functions (C^∞_c for distributions, Schwartz space 𝒮 for tempered distributions); written ⟨T, φ⟩. *Physical meaning:* objects like δ and its derivatives — point sources, point charges, instantaneous impulses — that classical functions cannot represent. *Conditions:* every distribution has derivatives of all orders (in the weak sense); products of distributions are generally undefined. *Representation:* δ(x) defined by ⟨δ, φ⟩ = φ(0); the derivative δ' by ⟨δ', φ⟩ = −φ'(0). *Example:* the potential of a point charge is a distribution; Feynman propagators in QFT are distributions. *Misunderstanding:* "δ is an infinitely tall narrow function" is a mnemonic, not a definition; δ is a functional, and expressions like δ² or δ·δ are meaningless.

**3.A.5 Weak solution.** *Definition:* A **weak solution** of Lu = f is a function u in a Sobolev space H^s satisfying the equation when tested against smooth compactly supported functions: ∫ u L*φ = ∫ f φ for all test φ, where L* is the formal adjoint. *Physical meaning:* the solution concept broad enough to include discontinuous and singular solutions — shocks, vortices, turbulence. *Conditions:* requires the coefficients to be regular enough for integration by parts; the test-function space determines the solution class. *Representation:* variational (Galerkin) formulation; energy methods prove existence/uniqueness for elliptic and parabolic problems (Lax–Milgram theorem for coercive forms). *Example:* Leray–Hopf weak solutions of Navier–Stokes [D03-B16, B46, B47]. *Misunderstanding:* weak solutions are not "approximate" — they are exact solutions in a generalized sense; whether they coincide with classical solutions is the regularity question.

**3.A.6 Sobolev space.** *Definition:* The **Sobolev space** H^s(Ω) [D03-B09, B27] consists of functions whose weak derivatives up to order s are in L²(Ω), with norm ‖u‖²_{H^s} = Σ_{|α|≤s} ∫ |D^α u|² dx. *Physical meaning:* the natural regularity class for solutions of PDEs — weak enough to include the solutions that exist, strong enough for the theorems. *Conditions:* s controls smoothness; H^s ↪ C^k when s > k + n/2 (Sobolev embedding); traces on boundaries require s > 1/2. *Representation:* Hilbert space; H^1_0 for Dirichlet boundary conditions. *Example:* energy solutions of elliptic PDEs live in H^1; Navier–Stokes Leray–Hopf solutions live in L^∞_t L²_x ∩ L²_t H^1_x. *Misunderstanding:* H^s functions need not be differentiable classically; "weak derivative" is defined by integration by parts against test functions.

## 3.B Spectral and operator concepts

**3.B.1 Self-adjointness.** *Definition:* An operator A on a Hilbert space is **self-adjoint** if A = A* (its adjoint equals itself, including domain); **symmetric** if ⟨Au,v⟩ = ⟨u,Av⟩ on a dense domain. *Physical meaning:* self-adjointness is the mathematical condition for real eigenvalues and unitary time evolution — the reason quantum observables are self-adjoint operators. *Conditions:* for unbounded operators, domain specification is essential (a symmetric operator may have many self-adjoint extensions — the boundary conditions). *Representation:* ⟨Au,v⟩ = ∫ (Au) v̄ dx for differential operators; Lagrange identity relates to Green's formula. *Example:* −d²/dx² on [0,π] with Dirichlet or Neumann boundary conditions is self-adjoint; without boundary conditions it is merely symmetric. *Misunderstanding:* symmetric ≠ self-adjoint for unbounded operators; this distinction generates the entire theory of self-adjoint extensions (Krein, von Neumann).

**3.B.2 Spectral theorem.** *Definition:* For a self-adjoint operator A on a Hilbert space, there exists a projection-valued measure E such that A = ∫ λ dE(λ); every vector has a spectral decomposition. For compact self-adjoint operators, this reduces to an orthonormal eigenbasis with real eigenvalues accumulating only at 0. *Physical meaning:* the rigorous statement that observables have definite values and that states decompose into eigenstates — the foundation of quantum mechanics. *Conditions:* self-adjointness is essential; for non-self-adjoint operators the spectrum can be complex and eigenvectors incomplete. *Representation:* spectral theorem for bounded self-adjoint operators (elementary), for unbounded self-adjoint operators (via resolvents and Stone's theorem), for compact operators (Hilbert–Schmidt theory). *Example:* the Laplacian on a bounded domain has discrete spectrum {λ_n} with eigenfunctions forming a complete orthonormal basis. *Misunderstanding:* the spectrum need not consist only of eigenvalues — continuous spectrum (scattering states) is generic for unbounded domains.

**3.B.3 Completeness.** *Definition:* A set of vectors {e_n} is **complete** if their finite linear combinations are dense — equivalently, the only vector orthogonal to all of them is zero. For eigenfunctions of a self-adjoint operator, completeness means every state expands as a (possibly infinite) series Σ c_n e_n. *Physical meaning:* completeness is what makes eigenfunction expansions work — any initial condition can be decomposed into normal modes. *Conditions:* completeness is not automatic; it fails for non-self-adjoint operators and for some singular Sturm–Liouville problems (limit-circle case needs boundary conditions at infinity). *Representation:* Parseval's identity ‖f‖² = Σ |⟨f,e_n⟩|²; Sturm–Liouville completeness theorems. *Example:* Fourier basis {e^{inx}} on [−π,π] is complete; spherical harmonics {Y_l^m} on S² is complete. *Misunderstanding:* completeness is about density, not about every function having a convergent expansion in a pointwise sense — L² convergence is weaker than uniform convergence.

## 3.C Symmetry and geometry

**3.C.1 Lie group and Lie algebra.** *Definition:* A **Lie group** G is a smooth manifold that is also a group with smooth multiplication/inversion; its **Lie algebra** 𝔤 = T_eG is the tangent space at the identity, a vector space with bracket [X,Y] = XY − YX for matrix groups. *Physical meaning:* Lie groups encode continuous symmetries (rotations SO(3), Lorentz O(1,3), gauge groups SU(n)); Lie algebras encode infinitesimal symmetries and generate the group via the exponential map. *Conditions:* every finite-dimensional Lie algebra integrates to a Lie group (Lie's third theorem); not every Lie group is determined by its algebra globally (π₁ matters). *Representation:* matrix groups GL(n,ℝ), O(n), SO(n), U(n), SU(n), Sp(n); the exponential map exp: 𝔤 → G. *Example:* so(3) ≅ ℝ³ with cross product generates SO(3) rotations; su(2) generates SU(2). *Misunderstanding:* Lie algebra is not a "small" version of the group — it is the tangent space, and many groups share the same algebra locally (SO(3) and SU(2) have the same algebra but different topology).

**3.C.2 Covariant derivative and connection.** *Definition:* A **connection** (covariant derivative) ∇ on a vector bundle or manifold assigns to each vector field X a derivative ∇_X that is tensorial in X and satisfies Leibniz in the differentiated argument; in coordinates ∇_μ V^ν = ∂_μ V^ν + Γ^ν_{μλ} V^λ. *Physical meaning:* the covariant derivative is the derivative that respects the geometry — it distinguishes "change due to the field" from "change due to the coordinate system." *Conditions:* a connection is not unique; the Levi-Civita connection is the unique torsion-free metric-compatible one on a Riemannian manifold. *Representation:* Christoffel symbols Γ^λ_{μν} for Levi-Civita; gauge fields A_μ for principal-bundle connections. *Example:* parallel transport of a vector around a closed loop measures curvature; the covariant derivative of a scalar is just the partial derivative. *Misunderstanding:* covariant derivative ≠ partial derivative + correction "because tensors are hard" — it is the intrinsic derivative on the manifold; in flat space with Cartesian coordinates it reduces to the partial derivative.

**3.C.3 Curvature.** *Definition:* The **curvature tensor** R(X,Y)Z = ∇_X∇_Y Z − ∇_Y∇_X Z − ∇_[X,Y] Z measures the failure of covariant derivatives to commute; in coordinates R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} − ∂_ν Γ^ρ_{μσ} + Γ^ρ_{μλ}Γ^λ_{νσ} − Γ^ρ_{νλ}Γ^λ_{μσ}. *Physical meaning:* curvature is the geometric content of gravity (Einstein) and of gauge fields (Yang–Mills); it measures the holonomy — the rotation of a vector parallel-transported around a loop. *Conditions:* curvature vanishes iff the manifold is locally flat; for connections on bundles, curvature is the field strength F_{μν} = ∂_μ A_ν − ∂_ν A_μ + [A_μ, A_ν]. *Representation:* Riemann tensor (16 components in 4D, reduced by symmetries); Ricci tensor R_{μν} = R^λ_{μλν}; scalar curvature R. *Example:* Schwarzschild spacetime has nonzero Riemann curvature; a flat torus has zero Riemann but nonzero topology. *Misunderstanding:* curvature is not the same as "bending" in the extrinsic sense — a intrinsically curved manifold need not be embedded in higher dimensions; and zero curvature does not mean trivial topology.

## 3.D Asymptotics and integrable systems

**3.D.1 Asymptotic vs. convergent series.** *Definition:* A series Σ a_n(x) is **convergent** if partial sums approach a limit; it is an **asymptotic expansion** [D03-B23, B24] if for each N, f(x) − Σ_{n=0}^N a_n(x) = O(a_{N+1}(x)) as x → x₀ (usually ∞ or 0). *Physical meaning:* convergent series give exact answers; asymptotic series give arbitrarily accurate approximations in a limit — the generic situation in physics. *Conditions:* asymptotic series typically diverge for any fixed x (factorially growing coefficients); optimal truncation gives exponential accuracy. *Representation:* Stirling's series, WKB expansions, Debye expansions. *Example:* e^x ~ Σ x^n/n! converges for all x; the asymptotic series for e^{1/x} as x → 0⁺ diverges but is useful. *Misunderstanding:* "divergent" does not mean "useless" — asymptotic series are often more accurate than any convergent series at the same order; the error is controlled by the first omitted term.

**3.D.2 WKB approximation.** *Definition:* The **WKB (Wentzel–Kramers–Brillouin) approximation** solves equations with a small parameter ε by the ansatz u(x) ~ A(x) exp(iS(x)/ε), yielding the eikonal equation (∇S)² = k² and transport equations for A. *Physical meaning:* the semiclassical approximation — quantum mechanics reduces to classical mechanics plus corrections as ℏ → 0; optics reduces to ray theory plus diffraction corrections. *Conditions:* valid when the wavelength is short compared to the scale of variation of the medium (ε = λ/L ≪ 1); breaks down at turning points and caustics where ∇S = 0. *Representation:* u ~ exp(i/ε ∫ p dx) with p from the eikonal equation; Langer uniform approximation handles turning points. *Example:* quantum tunneling through a barrier, wave propagation in inhomogeneous media, WKB quantization of bound states. *Misunderstanding:* WKB is not "perturbation theory" in the usual sense — it is a singular perturbation expansion in a small parameter that multiplies the highest derivative; it fails precisely where the classical approximation breaks down.

**3.D.3 Stokes phenomenon.** *Definition:* The **Stokes phenomenon** is the appearance/disappearance of exponentially small terms in asymptotic expansions as the argument of a special function crosses certain curves (Stokes lines) in the complex plane — even though the function is analytic and the expansion parameter is constant. *Physical meaning:* exponentially small effects (tunneling, nonperturbative contributions) switch on/off across Stokes lines; this is how asymptotic series "know" about global analytic structure. *Conditions:* occurs for solutions of ODEs with irregular singular points; the Stokes multipliers are determined by connection formulas. *Representation:* Airy function Ai(z) has different asymptotic expansions in different sectors of the complex z-plane; the Stokes lines are where subdominant exponentials switch on. *Example:* the connection formulas for parabolic cylinder functions relate solutions across turning points. *Misunderstanding:* Stokes lines are not singularities of the function — they are artifacts of the asymptotic representation; the function is smooth, but its asymptotic description changes discontinuously.

**3.D.4 Monodromy.** *Definition:* **Monodromy** is the transformation a solution undergoes when analytically continued around a singular point in the complex plane; the monodromy group encodes the global analytic structure. *Physical meaning:* monodromy determines connection formulas, quantization conditions (single-valuedness requires monodromy = identity), and the Riemann–Hilbert structure of integrable systems. *Conditions:* for Fuchsian equations (regular singular points), monodromy is fully determined by local exponents; for irregular singular points, Stokes phenomena enter. *Representation:* fundamental solution matrix Y(z) → Y(z)M around a loop; M ∈ GL(n,ℂ) is the monodromy matrix. *Example:* the hypergeometric equation's monodromy group is generated by loops around 0, 1, ∞; Painlevé transcendents are isomonodromic deformations. *Misunderstanding:* monodromy is not the same as multivaluedness — a function can be single-valued with nontrivial monodromy of its solutions (e.g., Bessel functions).

**3.D.5 Riemann surface and branch cut.** *Definition:* A **Riemann surface** is a one-dimensional complex manifold on which a multi-valued function becomes single-valued; sheets are connected along **branch cuts** (curves where the function jumps between sheets). *Physical meaning:* multi-valued functions (logarithms, square roots, hypergeometric functions) are naturally single-valued on their Riemann surfaces; the branch cut is a choice of where to place the discontinuity. *Conditions:* the surface is determined by the singularities and monodromy; different branch cuts give the same function on different domains. *Representation:* z^{1/2} has a two-sheeted Riemann surface; the hypergeometric function ₂F₁ has a surface determined by its singular points 0, 1, ∞. *Example:* scattering amplitudes in quantum field theory are boundary values of functions on Riemann surfaces; the KdV equation's solutions involve hyperelliptic Riemann surfaces. *Misunderstanding:* the branch cut is not a physical singularity — it is a bookkeeping device; moving the cut changes the representation but not the function.

**3.D.6 Uniform asymptotics.** *Definition:* **Uniform asymptotic expansions** [D03-B24] provide approximations that remain valid across transition regions (turning points, caustics, coalescing saddles) where standard WKB or steepest-descent expansions fail. *Physical meaning:* uniform approximations capture the smooth transition between different asymptotic regimes — e.g., from oscillatory to evanescent behavior at a turning point. *Conditions:* requires identifying the canonical equation governing the transition (Airy for a simple turning point, parabolic cylinder for two coalescing saddles, Pearcey for a cusp caustic). *Representation:* Langer's uniform approximation for Bessel functions near the turning point; Olver's uniform expansions for special functions. *Example:* the Airy function Ai(x) is the uniform approximation for Bessel functions near their turning point. *Misunderstanding:* uniform asymptotics is not "patching together" WKB solutions — it is a single expansion derived from the canonical equation that governs the transition region.

**3.D.7 Matched asymptotic expansions.** *Definition:* **Matched asymptotic expansions** solve singular perturbation problems by constructing separate expansions in different regions (outer and inner) and matching them in an overlap region. *Physical meaning:* boundary layers — thin regions where the solution changes rapidly (Prandtl's boundary layer in fluid mechanics, WKB turning points) — are handled by inner expansions; the outer solution holds elsewhere. *Conditions:* requires a small parameter ε and a clear separation of scales; the matching must be done in an overlap region where both expansions are valid. *Representation:* outer expansion in powers of ε; inner expansion in stretched coordinate ξ = x/ε; matching via asymptotic equivalence. *Example:* Prandtl boundary layer in viscous flow (physics → PHYS-D08); WKB connection formulas as a form of matching. *Misunderstanding:* matched asymptotics is not the same as WKB — WKB is a single expansion with turning-point corrections; matched asymptotics is a systematic two-scale method for boundary layers.

**3.D.8 Integrable system and Painlevé property.** *Definition:* An **integrable system** is a Hamiltonian system (or PDE) with enough conserved quantities to be solvable by quadratures or spectral methods; the **Painlevé property** is the requirement that solutions have no movable critical points (singularities whose location depends on initial conditions) as a function of the independent variable. *Physical meaning:* integrability is the mathematical signature of soliton equations — KdV, NLS, sine-Gordon are integrable; most nonlinear PDEs are not. *Conditions:* for ODEs, Painlevé classified all second-order equations with the property (the six Painlevé transcendents); for PDEs, the Painlevé test (Kruskal et al.) is a necessary but not sufficient condition. *Representation:* Lax pair formulation u_t = [L, A]; isospectral flow preserves the spectrum of L; IST solves the Cauchy problem. *Example:* KdV u_t + 6uu_x + u_xxx = 0 has soliton solutions u = (c/2)sech²(√c(x−ct)/2); the six Painlevé transcendents generalize elliptic functions. *Misunderstanding:* "integrable" does not mean "easy" — it means solvable by specific methods (quadratures, spectral methods); many integrable systems have extremely complicated solutions (Painlevé transcendents are not expressible in elementary functions).

**Figure 3.1 (described).** A schematic of the Stokes phenomenon for the Airy function Ai(z): the complex z-plane divided into sectors by three Stokes lines emanating from the origin at angles 2π/3, 4π/3, and 0; in each sector the asymptotic expansion of Ai(z) takes a different form, with exponentially small subdominant terms switching on across the Stokes lines; the function itself is entire and smooth, illustrating that Stokes lines are properties of the asymptotic representation, not of the function.

---

## SESSION CONTINUITY RECORD (Installment 02)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          3 (begun — compressed glossary §3.A–3.D)
CURRENT CHAPTER:       Ch. 2–3 (Part 2 complete; Part 3 partial)
COMPLETED SECTIONS:    Part 2 §§2.7–2.15 (Hilbert/Göttingen, Russian school,
                       distributions, PDE theory, asymptotics, Lie theory/
                       geometry, integrable systems, modern developments,
                       controversies/abandoned approaches — Part 2 COMPLETE);
                       Part 3 glossary: well-posedness, PDE classification,
                       Green's function/fundamental solution, distribution,
                       weak solution, Sobolev space, self-adjointness,
                       spectral theorem, completeness, Lie group/algebra,
                       covariant derivative/connection/curvature, asymptotic
                       vs convergent, WKB, Stokes phenomenon, monodromy,
                       Riemann surface/branch cut, uniform asymptotics,
                       matched asymptotics, integrable system/Painlevé
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 §§3.1–3.13 formal development (problem types,
                       boundary conditions, eigenfunction expansions, special
                       functions, symmetry/variational/geometry concepts,
                       distinction tables, misconceptions catalog);
                       Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 6,060 of 80,000 target (~7.6%); cumulative ~11,026
SOURCES CONSULTED:     Courant–Hilbert 1924–37 [B06]; Hadamard 1923 [B08];
                       Sobolev 1936 [B09]; Schwartz 1950–51 [B10];
                       Gel'fand–Shilov [B11]; Titchmarsh [B13]; Hörmander
                       [B15]; Leray 1934 [B16]; Stokes 1849 [B18];
                       Painlevé 1900 [B05]; Lie 1888–93 [B04];
                       Bender–Orszag [B23]; Olver 1974 [B24]; Evans [B27];
                       Reed–Simon [B30]; Varadarajan [B33]; Nakahara [B36];
                       Ablowitz–Clarkson [B42]; Ladyzhenskaya [B46];
                       Temam [B47]; Whittaker history [B56]; Dieudonné [B57]
EQUATIONS DOCUMENTED:  integral equation (Fredholm); Sturm–Liouville form;
                       WKB ansatz; curvature tensor definition; Lax pair u_t=[L,A];
                       KdV soliton profile; Airy Stokes-line figure description
IMPORTANT CONCEPTS ESTABLISHED: well-posedness (Hadamard three conditions);
                       elliptic/hyperbolic/parabolic trichotomy; Green's function
                       vs fundamental solution; distribution; weak solution;
                       Sobolev space; self-adjointness; spectral theorem;
                       completeness; Lie group/algebra; connection/curvature;
                       asymptotic vs convergent series; WKB; Stokes phenomenon;
                       monodromy; Riemann surface/branch cut; uniform vs
                       matched asymptotics; integrable system/Painlevé property
CROSS-REFERENCES CREATED: PHYS-D02 (Noether/Lagrangian mechanics), D08
                       (Navier–Stokes/Prandtl layers), D16/D17/D21 (relativity/
                       gauge theory geometry), D20 (Hilbert-space QM), D49
                       (solitons/IST physics), D42 (computational PDEs)
UNRESOLVED RESEARCH QUESTIONS: Navier–Stokes regularity (open, Millennium
                       Prize); Calderón problem stability (logarithmic);
                       inverse spectral problems (partially open)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-03.md — Part 3 formal
                       development: §3.1 problem types (IVP/BVP, eigenvalue,
                       scattering, singular perturbation), §3.2 well-posedness
                       formal statement, §3.3 characteristics/domain of
                       dependence, §3.4 boundary conditions taxonomy
                       (Dirichlet/Neumann/Robin/periodic/radiation/matching),
                       §3.5 Green's functions formal definitions, §3.6
                       eigenvalues/eigenfunctions/continuous vs discrete
                       spectrum, then §3.12 terminology distinction tables
                       and §3.13 misconceptions catalog; reconcile with the
                       compressed glossary already delivered in Inst-02
                       (§§3.A–3.D) to avoid duplication.
```
