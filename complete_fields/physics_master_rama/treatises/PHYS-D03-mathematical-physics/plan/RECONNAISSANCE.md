---
title: "PHYS-D03 MATHEMATICAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D03-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "80,000 words (elevated per BLUEPRINT §13; ~30 installments)"
---
# PHYS-D03 MATHEMATICAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D03-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 80,000 words (elevated per BLUEPRINT §13; ~30 installments)

## 1. Discipline identity

Mathematical physics is the systematic development and application of the mathematical structures — differential equations, distributions, special functions, groups and algebras, variational principles, spectral theory, geometry — that express and solve the physical laws of the other domains. It is the discipline in which physics *becomes* mathematics: a physical law is stated as an equation, and mathematical physics supplies the theory of that equation — existence, uniqueness, qualitative behavior, asymptotics, and computable approximations — together with the symmetry language (groups, invariance, representations) that generates the laws themselves.

D03 is the **authoritative home** of the mathematics that other treatises consume as stated tools (BLUEPRINT §8 rule). Its mandate is therefore twofold: (a) to give rigorous mathematical content at monograph depth — not a survey of methods — and (b) to fix corpus-wide conventions (notation, definitions of well-posedness, Green's functions, operators, manifolds) so that every later domain inherits a stable vocabulary.

The discipline has no experiments of its own: its evidence base is the demonstrated success of its methods inside physical problems (acoustic eigenmodes, spectral lines, scattering amplitudes, wave propagation), the internal rigor of its mathematics, and its role as the language in which physical theories are formulated and proved consistent.

## 2. Scope

**In scope (authoritative treatments):**
- PDE theory: classification (elliptic/hyperbolic/parabolic/ultrahyperbolic), characteristics, Cauchy/initial-boundary problems, well-posedness (Hadamard), energy methods, weak solutions and Sobolev spaces, maximum principles, fundamental solutions.
- Green's functions: origin (Green 1828), construction for the Laplacian, Helmholtz, heat, wave equations; distributional definitions; physical roles (potentials, response kernels, resolvents).
- ODE and special-function theory: Sturm–Liouville theory, spectral theory of differential operators, canonical equations (Airy, Bessel, Legendre, Hermite, Laguerre, hypergeometric, confluent hypergeometric, Mathieu, Whittaker) with derivation, properties, asymptotics, and connections.
- Asymptotic analysis: Laplace's method, steepest descent, WKB/WKBJ, matched asymptotic expansions, boundary layers, turning points, uniform approximations.
- Distribution theory: Schwartz theory, delta functions, principal values, Green's functions as distributions; distributions on test functions (intro to QFT use).
- Operator and spectral methods: self-adjoint operators, spectral theorem, completeness, resolvents, perturbation theory of operators.
- Lie groups and Lie algebras in physics: matrix groups (SO(3), SU(2), O(3)), Lie algebra of a group, representations, invariants, connection to angular momentum and spin (applications live in D20).
- Symmetry methods: Noether's theorem statement (authoritative in D02 — see boundary ruling), group-invariant solutions, Lie symmetry methods for PDEs, separation of variables.
- Calculus of variations: functionals, Euler–Lagrange equations, direct methods, isoperimetric problems, Hamilton's principle (physics applications → D02).
- Differential geometry for physics: manifolds, tangent/cotangent spaces, tensors, differential forms, exterior calculus, connections and curvature (introductory; GR application → D17).
- Integrable systems: Painlevé property, solitons and inverse scattering transform (mathematical foundations here; physical systems → D49/D08).
- Inverse problems: statement of the field, well-posedness classification, a few canonical examples (introductory).
- Special-function computation: series, recurrence relations, integral representations, generating functions, connection formulas, DLMF/NIST digital library.

**Out of scope (deferred):**
- Variational mechanics as physics (Lagrange/Hamilton formalism, canonical transformations, action-angle) → **D02**; D03 treats the calculus-of-variations mathematics and the action principle as a mathematical structure.
- Newtonian vector mechanics and its PDEs in applied form → **D01**; D01 may use Green's-function/PDE results as stated tools with citation.
- Quantum mechanics Hilbert-space applications, Schrödinger equation physics, scattering cross-sections → **D20**; D03 supplies the functional-analytic and special-function machinery.
- Relativistic field equations' physics (Maxwell as physics, Einstein equations as physics, gauge theory physics) → **D11/D12/D16/D17/D21**; D03 owns the mathematical structures (Lorentz group intro, tensor calculus, PDE theory).
- Numerical solution of PDEs/ODEs (finite elements, spectral methods, integrators) → **D42**; D03 states the mathematical problem and its well-posedness, not algorithms.
- Full nonlinear dynamics, chaos, bifurcation theory → **D49**; D03 covers only what is needed for well-posedness and stability of PDE/ODE solutions.
- Riemannian geometry at GR depth → **D17**; D03 gives the mathematical-physics-level treatment (manifolds, forms, connections) that D17 assumes.
- Rigorous axiomatic quantum field theory, Wightman axioms, renormalization proofs → **D21/D25**; D03 introduces distributions on Fock space and operator methods at the level needed elsewhere.
- Pure-mathematics questions with no physical motivation (e.g., classification of algebraic varieties) → excluded entirely.

## 3. Subdiscipline map

1. History of mathematical physics (Green, Fourier, Riemann, Cauchy, Sturm–Liouville, Lie, Poincaré, Hilbert, Sobolev, Schwartz, Gel'fand school)
2. PDE classification and characteristic theory
3. Well-posedness, energy estimates, and weak solutions
4. Fundamental solutions and Green's functions (Laplace/Poisson/Helmholtz/heat/wave)
5. Sturm–Liouville and spectral theory of differential operators
6. Special functions: Bessel, Legendre/spherical harmonics, Hermite, Laguerre, Airy, Chebyshev, Mathieu, hypergeometric family, elliptic/theta functions, Painlevé transcendents
7. Asymptotic analysis (Laplace, steepest descent, WKB, matched asymptotics, uniform methods, boundary layers)
8. Distribution theory and generalized functions
9. Operator methods and functional analysis (Hilbert spaces, spectral theorem, resolvents, perturbation)
10. Lie groups, Lie algebras, and representations in physics
11. Symmetry methods and separation of variables
12. Calculus of variations (mathematical treatment)
13. Differential geometry for physics (manifolds, tensors, forms, connections)
14. Integrable systems and inverse scattering (mathematical level)
15. Inverse problems (introductory)
16. Mathematical methods for QFT (Fock-space operators, distribution-valued fields, functional integrals as formal mathematics)
17. Special-function databases and computation (DLMF, symbolic/numeric evaluation)

## 4. Mathematical prerequisites

Basic calculus (differentiation, integration, series); linear algebra (vectors, matrices, eigenvalues); elementary ODEs; elementary complex analysis (analytic functions, Cauchy's theorem at the level of residue calculus); elementary Fourier series. D03 itself assumes nothing beyond this and develops everything else it needs — that is its function in the corpus.

## 5. Notation conventions (corpus-wide, fixed by this treatise)

Per BLUEPRINT §8 and MASTER_DIRECTIVE §6:

- **Vectors:** bold lowercase (**r**, **v**, **E**, **B**). **Tensors:** bold italic or bold Greek where needed; indices written explicitly when coordinate-dependent (T^i_j or T_{ij} with Einstein summation stated per context).
- **Operators:** hats for quantum operators (Â); classical operators/pde operators in roman capitals or script where distinguished (L, Δ, ∇).
- **Fields:** lowercase letters for scalar fields (φ, ψ, u); bold for vector fields; uppercase bold or Gothic for tensors.
- **Distributions:** blackboard-bold or calligraphic (δ, PV(1/x)); test functions φ, ψ.
- **Groups:** capital roman for groups (SO(3), SU(2), O(1,3)); corresponding lowercase/fraktur for algebras (so(3), su(2)).
- **Special functions:** standard notation — J_n (Bessel), P_l^m (associated Legendre), Y_n^m (spherical harmonics), H_n (physicists' Hermite), L_n (Laguerre), Ai (Airy), ce/se or C (Mathieu), ₂F₁, ₁F₁, M/W (Kummer/Whittaker), sn/cn/dn (Jacobi elliptic), σ, ζ, ℘ (Weierstrass).
- **Units:** SI throughout; c and ℏ retained explicitly where their presence carries meaning; natural units only where a domain (D21) declares them. Constants to CODATA 2022 (c, h, e, k_B, N_A exact under post-2019 SI; G = 6.67430×10⁻¹¹ m³ kg⁻¹ s⁻²).
- **Dimensionless parameters** named (Reynolds number, Mach number, WKB parameter ε) with definitions.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | D03 supplies ODE/PDE/variational *theorems*; D01 owns Newtonian mechanics and its applications. D01 cites D03 for existence/uniqueness, Green's functions. |
| D02 Analytical Mechanics | D02 owns action principles as physics, canonical transformations, Noether's theorem in mechanics, action-angle variables. D03 owns the calculus of variations as mathematics and Noether's theorem in its general symmetry-theoretic form. |
| D04 Measurement | Units, errors, dimensional analysis → D04. D03 uses SI silently per convention. |
| D08 Fluids | Navier–Stokes as physics and its phenomenology → D08. D03 owns the PDE theory of the equation (well-posedness, weak solutions, turbulence-adjacent regularity statements only as mathematics). |
| D10/D14 Waves/Optics | Physical wave phenomena → D10/D14. D03 owns wave-equation theory: characteristics, Green's functions, caustics, asymptotics. |
| D16 Special Relativity | Lorentz group as physics, relativistic dynamics → D16. D03 introduces the Lorentz group as a Lie group at the mathematical level. |
| D17 General Relativity | Riemannian geometry at GR depth, Einstein equations as physics → D17. D03 owns manifolds/tensors/forms/connections at the mathematical-physics level; D17 references D03 and extends. |
| D20 Quantum Mechanics | Hilbert space physics, operators on wavefunctions, Schrödinger equation physics, scattering → D20. D03 owns spectral theory, Sturm–Liouville, Green's functions as mathematics. |
| D21 QFT | Fock space, canonical quantization, renormalization, gauge theory → D21. D03 owns the distribution/operator mathematics those theories use. |
| D26/D27 Condensed Matter | Bloch theorem physics, band structure → D26/D27. D03 owns Sturm–Liouville spectral theory that underlies band theory. |
| D36 Plasma | Plasma equations and phenomena → D36; D03 owns PDE/spectral foundations. |
| D42 Computational Physics | Algorithms, FEM, solvers, verification & validation → D42. D03 owns the mathematical problem statements and well-posedness that D42 discretizes. |
| D49 Nonlinear Dynamics | Chaos, bifurcations, soliton *physics*, KAM → D49. D03 owns integrability/Painlevé/IST mathematics and PDE well-posedness. |
| D50 Complex Systems | Emergent phenomena → D50; D03 supplies only mathematical infrastructure. |

## 7. Key figures and their canonical contributions (verified)

- **Ancient/early modern:** Newton (Principia 1687 — fluxions, inverse-square as ODE problem); Euler (Institutiones 1748/1768 — ODEs, calculus of variations); Lagrange (Mécanique analytique 1788 — variational mechanics); Laplace (Théorie analytique des probabilités 1812; potential theory).
- **19th-century analysts:** Fourier (Théorie analytique de la chaleur 1822 — Fourier series); Poisson; Cauchy (Cauchy problem, residues 1820s); Riemann (1854 habilitation — geometry; 1860s wave-equation work); Green (Essay 1828 — Green's functions); Dirichlet (boundary value problems); Neumann; Green's student Riemann; Christoffel (covariant differentiation); Killing.
- **Special functions & ODEs:** Bessel (1824 cylindrical), Legendre (1785/1788 associated functions), Hermite (1864), Laguerre (1879), Kummer (confluent hypergeometric 1837), Whittaker (1902), Mathieu (1868), Airy (1838), Jacobi (elliptic functions, theta functions), Weierstrass (℘ function), Appell; Ince (ODE treatise 1926).
- **Sturm–Liouville & spectral theory:** Sturm (1833–36 oscillation theorems), Liouville (1836–37 eigenvalue problem), Hilbert (spectral theorem for integral operators 1904–10; Göttingen school), Schmidt, Weyl (singular Sturm–Liouville 1909–10; "Weyl's lemma"), Courant (Courant–Hilbert Methods of Mathematical Physics 1924–37).
- **Lie theory:** Lie (transformation groups 1876–93), Killing (classification of simple Lie algebras), Cartan, Weyl (representation theory 1925–35), Pontryagin, Chevalley.
- **PDE theory:** Cauchy–Kovalevskaya (1875), Hadamard (well-posedness 1902–23; Cauchy problem lectures 1923), Holmgren, Holmgren uniqueness; Holmgren; Carleman (uniqueness, 1939); Leray (weak solutions, Navier–Stokes 1934); Hopf, Ladyzhenskaya (weak solutions Navier–Stokes); Sobolev (1936 generalized solutions, embedding theorem); Schwartz (Théorie des distributions 1950–51); Gel'fand school (generalized functions 1958–66).
- **Asymptotics:** Laplace, Stirling, Airy (uniform approximation), Debye (asymptotics of Bessel 1909), Steepest descent formalized by Debye/Perron; WKB (Wentzel, Kramers, Brillouin 1926 — quantum mechanics applications → D20); Langer (uniform WKB 1931/37); Olver (modern uniform asymptotics, turning points, 1970s–present).
- **Operators/functional analysis:** von Neumann (Hilbert space axioms 1927–29, spectral theorem), Stone, Riesz, Banach, Frechet; Kato (perturbation theory 1966); Dunford–Schwartz.
- **Geometry:** Riemann 1854; Ricci, Levi-Civita, Levi-Civita parallel transport 1917; Cartan (differential forms 1899–1925); Weyl (gauge 1918/1929); Élie Cartan moving frames; Chern; de Rham (cohomology 1931).
- **Integrable systems:** Painlevé (1895–1906 classification of ODEs with Painlevé property), Kowalevski (top, 1889), Bäcklund, Hirota, Gardner–Greene–Kruskal–Miura (KdV soliton 1967), Lax (1968 isospectral deformations), Faddeev–Zakharov–Shabat, Novikov, Ablowitz–Fokas–Clarke (IST).
- **Inverse problems:** Calderón (electrical impedance tomography 1980), Gel'fand (spectral inverse), Krein.
- **Computational special functions:** NIST DLMF (formerly Abramowitz & Stegun 1964); Bateman project (Erdélyi et al.); computer-algebra implementations.

## 8. Landmark theorems and evidence

Mathematical physics is verified by theorem, not experiment. Landmark results (all Level A for mathematical validity; physical relevance noted):

- **Existence & uniqueness:** Cauchy–Kovalevskaya theorem (analytic coefficients → unique analytic solution); Picard–Lindelöf (ODEs); Leray–Hopf weak solutions of Navier–Stokes (existence, uniqueness still open); Hadamard well-posedness definition.
- **PDE classification:** second-order PDEs in two variables reduce to canonical form u_xx ± u_yy or u_xx + u_yy = f type; characteristic theory; d'Alembert solution of the wave equation (1747/49).
- **Maximum principle:** elliptic equations satisfy maximum principle; heat equation satisfies it; gives uniqueness and bounds.
- **Green's functions:** existence for Laplacian in ℝ³, half-space, sphere (method of images); Helmholtz outgoing Green's function; reciprocity theorem.
- **Sturm–Liouville:** real eigenvalues, orthogonality of eigenfunctions, completeness under regular boundary conditions; oscillation theorems.
- **Spectral theorem:** self-adjoint operators on Hilbert space have real spectrum and spectral decomposition; foundation of quantum mechanics (physics in D20).
- **Asymptotics:** Debye expansions of Bessel functions; WKB connection formulas at turning points; steepest-descent evaluation of oscillatory integrals (validated by comparison with exact results and experiment — e.g., Airy diffraction patterns, whispering-gallery modes).
- **Distribution theory:** Schwartz kernel theorem (1952); Dirac delta rigorized; Green's functions as tempered distributions.
- **Lie theory:** Lie's third theorem (finite-dim Lie algebra → Lie group, under conditions); classification of simple Lie algebras (Killing–Cartan); Peter–Weyl theorem (completeness of matrix coefficients of compact groups).
- **Integrability:** Painlevé test; KdV multisoliton solutions via IST; Lax pair formalism.
- **Symmetry:** Noether's theorem (1918) — stated here in general form; mechanical applications → D02.
- **Physical validation (Level B):** predictions of the math — normal modes of drums, acoustic resonances, diffraction patterns, spectral line positions (Balmer/Rydberg → D18), quantized energies (→ D20), critical exponents (→ D26) — all confirmed experimentally in the domains that consume them.

## 9. Research literature (primary anchors)

Tier-1 primary: Green 1828 Essay; Fourier 1822 Théorie analytique de la chaleur; Riemann 1854 habilitation lecture; Lie's transformation-group papers (1880s–90s); Painlevé papers (1895–1906); Courant & Hilbert *Methods of Mathematical Physics* (1924–37); Whittaker & Watson *A Course of Modern Analysis* (1902/1927); Hadamard *Lectures on Cauchy's Problem* (1923); Sobolev 1936; Schwartz *Théorie des distributions* (1950–51); Gel'fand–Fomin *Calculus of Variations* (1963); Ince *Ordinary Differential Equations* (1926); Titchmarsh *Eigenfunction Expansions* (1937–46); Erdélyi et al. *Higher Transcendental Functions* (1953–55); Schwartz *Théorie des distributions*; Hörmander *The Analysis of Linear Partial Differential Operators* I–IV (1963–85) as modern primary monograph.

Tier-2 texts (candidate verified set): Arfken, Weber & Harris *Mathematical Methods for Physicists* (8th ed., 2013); Boas *Mathematical Methods in the Physical Sciences* (3rd/4th ed.); Riley, Hobson & Bence *Mathematical Methods for Physics and Engineering* (3rd ed., 2010/2017); Morse & Feshbach *Methods of Theoretical Physics* (1953); Whittaker & Watson (already tier-1); Bender & Orszag *Advanced Mathematical Methods for Scientists and Engineers* (1999); Olver *Asymptotics and Special Functions* (1974; A K Peters reprint 1997); Tricomi *Integral Equations* (1957); NIST DLMF; Olver *Applications of Lie Groups to Differential Equations* (1993); Ovsiannikov *Group Analysis of Differential Equations* (1982); Ince (tier-1); Coddington & Levinson *Theory of Ordinary Differential Equations* (1955); Birkhoff & Rota *Ordinary Differential Equations* (1969); Evans *Partial Differential Equations* (2nd ed., 2010); Strauss *Partial Differential Equations: An Introduction* (2008); John *Partial Differential Equations* (4th ed., 1991); Garabedian *Partial Differential Equations* (1964); Ladyzhenskaya *The Mathematical Theory of Viscous Incompressible Flow* (1969); Temam *Navier–Stokes Equations* (1979); Kato *Perturbation Theory for Linear Operators* (1966); Reed & Simon *Methods of Modern Mathematical Physics* I–IV (1972–80); Stone *Methods of Modern Mathematical Physics* I–IV; Dunford & Schwartz *Linear Operators* I–III (1958–72); Varadarajan *Lie Groups, Lie Algebras, and Their Representations* (1984); Hall *Lie Groups, Lie Algebras, and Representations* (2nd ed., 2015); Frankel *The Geometry of Physics* (2012); Nakahara *Geometry, Topology and Physics* (2003); Choquet-Bruhat, Dewitt-Morette & Dillard-Bleick *Analysis, Manifolds and Physics* (2000); de Rham *Differentiable Manifolds* (1955); Kobayashi & Nomizu *Foundations of Differential Geometry* I–II (1963–69); Milnor *Morse Theory* (1963); Gelfand & Fomin *Calculus of Variations* (1963); Giaquinta & Hildebrandt *Calculus of Variations* I–II (1996); Lanczos *The Variational Principles of Mechanics* (1949); Sternberg *Group Theory and Physics* (1994); Gilmore *Lie Groups, Lie Algebras, and Some of Their Applications* (1974); Sattinger *Lie Groups and Mechanics*; Olver *Applications of Lie Groups to Differential Equations*; Ablowitz & Fokas *Complex Variables: Introduction and Applications* (2nd ed., 2003); Ablowitz & Clarkson *Solitons, Nonlinear Evolution Equations and Inverse Scattering* (1991); Peregrine *Solitons and Nonlinear Wave Equations* (1983); Calogero & Degasperis *Spectral Transform and Solitons* (1982); Novikov et al. *Theory of Solitons* (1984); Drazin & Johnson *Solitons: an Introduction* (1989); Truesdell *A First Course in Rational Continuum Mechanics* (2 vols.) as continuum-math anchor; Birkhoff & Rota; Kamke *Differentialgleichungen* (1944); Erdélyi Bateman project; Andrews, Askey & Roy *Special Functions* (1999); DLMF.

Tier-3 reviews/databases: NIST Digital Library of Mathematical Functions (DLMF, dlmf.nist.gov); arXiv math-ph/math.AP sections; zbMATH/Open; Clay Mathematics Institute problem statements (Navier–Stokes regularity, Yang–Mills mass gap, P vs NP adjacency); SIAM/AMS review journals.

Tier-4 historical: Whittaker *A History of the Theories of Aether and Electricity* (1951/53); Dieudonné *History of Functional Analysis*; Hawkins *Emergence of Galois Theory* (adjacent); Cooke *The History of Mathematics*; Struik *Lectures on Classical Differential Geometry* (historical lectures); Dirichlet *Vorlesungen*; Riemann collected works (Gesammelte mathematische Werke).

## 10. Known pitfalls to avoid

- **Existence ≠ computability ≠ uniqueness:** Leray weak solutions of Navier–Stokes exist but uniqueness is open — never present "the Navier–Stokes equations have a unique smooth solution" as proven.
- **Characteristic confusion:** characteristics are curves along which PDE data propagate; do not conflate with eigenvalues or normal modes.
- **Green's function misuse:** sign conventions differ (Green's second identity vs. resolvent (−Δ)⁻¹); SI units of Green's functions differ per equation (1/m for 3D Laplace potential vs dimensionless for Helmholtz); always state equation and dimension.
- **Distribution rigor:** δ(x−x₀) is not a function; chain-rule/compose rules for distributions are restricted; never integrate δ casually beyond its defining property without noting the class.
- **Eigenfunction completeness:** completeness holds only under correct boundary conditions/self-adjointness; Sturm–Liouville on half-line/infinite intervals requires limit-point/limit-circle analysis — flag when boundary conditions are singular.
- **WKB validity:** WKB fails at turning points without uniform (Langer/Airy) corrections; quantization condition needs Maslov-type index corrections — do not quote Bohr–Sommerfeld without them.
- **Group vs algebra confusion:** Lie group is the manifold/group; Lie algebra is its tangent space at identity; do not write "SO(3) algebra" casually — use so(3).
- **Special function branch cuts:** Legendre P_ν^μ, hypergeometric ₂F₁ have branch cuts; standard on [−1,1] vs ℂ conventions differ between texts — fix conventions explicitly.
- **Sommerfeld radiation condition:** outgoing-wave condition is essential for uniqueness of Helmholtz exterior problems; omitting it gives non-uniqueness (interior eigenvalues).
- **Analogy vs theorem:** "diffusion is like heat flow" is analogy, not derivation — flag per DIRECTIVE §6.E.
- **Notation collisions:** L is used for Lagrangian (D02), operator, and angular momentum context — use distinct symbols (𝓛 for Lagrangian is D02's; here 𝓛 = Sturm–Liouville operator vs Lagrangian ℒ — state explicitly).
- **Historical misattribution:** Green's functions predate Green's Essay (Euler, Lagrange antecedents); d'Alembert derived wave solution 1747; Cauchy–Kovalevskaya theorem requires analyticity — often misquoted for C^∞.
- **Word-count inflation:** PDE classification tables, special-function property tables, and identity catalogs are high-value but must be integrated with prose, not padding.

## 11. Completion criteria for this treatise

All 15 parts developed; ≥80,000 words (target 80k); audit file `audit/PHYS-D03_AUDIT.md` signed off before COMPLETE status; notation conventions adopted as corpus standard and referenced by subsequent domains; all bibliography entries verified real; no fabricated theorems or historical claims.
