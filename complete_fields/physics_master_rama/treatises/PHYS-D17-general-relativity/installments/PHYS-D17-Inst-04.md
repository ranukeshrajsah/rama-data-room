---
title: "PHYSICS DOMAIN 17 — GENERAL RELATIVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D17
department: "IV — Modern Physics and Relativity"
domain_number: 17
domain_title: General Relativity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,202 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Differentiable manifolds, tensors, affine connections, Riemann/Lorentzian geometry (Parts 2–4 through §4.8); Special relativity (PHYS-D16); classical mechanics and field theory"
primary_subjects: "Newtonian limit, exact-solution techniques, numerical methods, equivalence principle, geodesic motion, Einstein field equations, energy–momentum tensor, Bianchi identity"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D48"
mathematical_requirements: "Tensor calculus, variational principles, perturbation theory, ODE/BVP numerical methods"
experimental_requirements: None assumed
primary_sources: "Einstein 1907/1915/1916/1917; Schwarzschild 1916; Hilbert 1915; Weyl 1918; Bianchi (Ricci identity); Noether 1918"
secondary_sources: "MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Stephani et al.; Poisson–Will; Will"
known_limitations: "Installments 5–9 pending; Parts 5–15 incomplete; Part 4 complete through §4.8; Part 5 opened through §5.5"
next_installment: "PHYS-D17-Inst-05.md (Part 5 §5.6–5.8; Part 6 §6.1–6.x per TOC_AND_ALLOCATION.md)"
---
# PHYSICS DOMAIN 17 — GENERAL RELATIVITY

```
DOCUMENT ID:            PHYS-D17
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          17
DOMAIN TITLE:           General Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,202 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Differentiable manifolds, tensors, affine connections, Riemann/Lorentzian geometry (Parts 2–4 through §4.8); Special relativity (PHYS-D16); classical mechanics and field theory
PRIMARY SUBJECTS:       Newtonian limit, exact-solution techniques, numerical methods, equivalence principle, geodesic motion, Einstein field equations, energy–momentum tensor, Bianchi identity
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D48
MATHEMATICAL REQUIREMENTS: Tensor calculus, variational principles, perturbation theory, ODE/BVP numerical methods
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Einstein 1907/1915/1916/1917; Schwarzschild 1916; Hilbert 1915; Weyl 1918; Bianchi (Ricci identity); Noether 1918
SECONDARY SOURCES:      MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Stephani et al.; Poisson–Will; Will
KNOWN LIMITATIONS:      Installments 5–9 pending; Parts 5–15 incomplete; Part 4 complete through §4.8; Part 5 opened through §5.5
NEXT INSTALLMENT:       PHYS-D17-Inst-05.md (Part 5 §5.6–5.8; Part 6 §6.1–6.x per TOC_AND_ALLOCATION.md)
```

**Installment:** 04 · **Parts covered:** Part 4 §4.6–4.8 (completion of Part 4); Part 5 §5.1–5.5 · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7. Units: SI primary; geometric units $G = c = 1$ flagged where used.

---

# PART 4 (concluded) — MATHEMATICAL FOUNDATIONS (continued)

*(§§4.6–4.8 close Part 4. Part 4 has now covered the full toolkit: manifolds, tangent/cotangent spaces, tensor algebra, index conventions, connections, Christoffel symbols, covariant differentiation, geodesics, Killing vectors, curvature tensors and Bianchi identities, geodesic deviation, Lorentzian signature and global structure, differential forms, tetrads, spinors, ADM variables, and special functions. What remains in Part 4 is the *practice* layer: how the limit to Newtonian physics works mathematically, how exact solutions are actually found, and how the equations are integrated numerically.)*

## 4.6 Newtonian limit as a mathematical limit

The Newtonian limit of general relativity is the statement that GR reduces to Newtonian gravity — and to Newtonian mechanics — when velocities are small compared to $c$, fields are weak compared to $c^2$, and potentials vary slowly compared to light-crossing times. This is not a slogan; it is a precise asymptotic statement about solutions of the Einstein equations, and making it precise is the first mathematical task of the theory (Level A; [D17-B22, D17-B23, D17-B24]).

### 4.6.1 The weak-field metric ansatz

Introduce a one-parameter family of metrics by writing the spacetime metric as a perturbation of Minkowski space,

$$g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}, \qquad |h_{\mu\nu}| \ll 1,$$

where $|h_{\mu\nu}|$ is measured in a suitable (Cartesian) coordinate system and the perturbation is assumed to depend on space and time through a slow variable. The inverse metric is $g^{\mu\nu} = \eta^{\mu\nu} - h^{\mu\nu}$ to first order, with indices raised by $\eta$. The inverse metric satisfies $g^{\mu\alpha}g_{\alpha\nu} = \delta^\mu{}_{\nu}$ order by order; keeping only first-order terms, $h^{\mu\nu} = -\eta^{\mu\alpha}\eta^{\nu\beta}h_{\alpha\beta}$ — the minus sign is a frequent source of sign errors in hand calculations (Level A; [D17-B24]).

The Christoffel symbols to linear order become

$$\Gamma^\lambda{}_{\mu\nu} = \frac{1}{2}\eta^{\lambda\sigma}\left(\partial_\mu h_{\nu\sigma} + \partial_\nu h_{\mu\sigma} - \partial_\sigma h_{\mu\nu}\right),$$

all nonlinear terms in $h$ being dropped. The curvature tensors linearize accordingly: $R_{\mu\nu\alpha\beta}$ becomes a second-derivative linear operator on $h$, and the Einstein tensor becomes a linear operator acting on $h$.

### 4.6.2 Gauge freedom and the Newtonian gauge

The decomposition $g = \eta + h$ is not unique: an infinitesimal coordinate transformation $x^\mu \to x^\mu + \xi^\mu(x)$ changes $h_{\mu\nu}$ by $\delta h_{\mu\nu} = -\partial_\mu\xi_\nu - \partial_\nu\xi_\mu$ (with indices raised by $\eta$). This is the linearized analogue of diffeomorphism invariance — the *linearized gauge group*. In the weak-field, slow-motion limit one may always choose the **Newtonian gauge** (also called longitudinal or conformal-Newtonian gauge in cosmology):

$$h_{00} = -\frac{2\Phi}{c^2}, \qquad h_{0i} = 0, \qquad h_{ij} = -\frac{2\Phi}{c^2}\delta_{ij}$$

to leading order, where $\Phi$ is a single scalar potential and $c$ is retained explicitly to make the dimension counting transparent. Physically this gauge choice uses the four gauge functions $\xi^\mu$ to remove four components of $h_{\mu\nu}$'s ten degrees of freedom, leaving the two physical polarizations of gravitational waves plus the scalar Newtonian potential in the non-radiative sector.

### 4.6.3 Derivation of the Poisson equation

With the metric in Newtonian gauge, consider the $00$ component of the Einstein tensor to leading order. A standard but tedious calculation (carried out in full in [D17-B22, D17-B24]) yields

$$G_{00} = \frac{2}{c^2}\nabla^2\Phi + O(c^{-4}),$$

where $\nabla^2$ is the flat-space Laplacian. On the matter side, for a nonrelativistic perfect fluid with mass density $\rho$, the dominant component of the energy–momentum tensor is $T_{00} = \rho c^2$, with all other components smaller by powers of $v/c$ or $p/(\rho c^2)$. The Einstein equation $G_{00} = (8\pi G/c^4)T_{00}$ (SI units; see §5.3.1) then reduces to

$$\frac{2}{c^2}\nabla^2\Phi = \frac{8\pi G}{c^4}\,\rho c^2 \quad\Longrightarrow\quad \nabla^2\Phi = 4\pi G\rho,$$

which is exactly **Poisson's equation** of Newtonian gravity (Level A; [D17-B22, D17-B24]). The spatial components give, at the same order, the statement that the spatial curvature $h_{ij} = -(2\Phi/c^2)\delta_{ij}$ is *slaved* to the same potential — space itself carries curvature of order $\Phi/c^2$, which is what produces the observable light bending (§5.3.6, Part 8).

### 4.6.4 The Newtonian geodesic equation

For a slowly moving particle, proper time $\tau$ and coordinate time $t$ are related by $dt/d\tau = 1 + O(v^2/c^2, \Phi/c^2)$. The spatial part of the geodesic equation $\ddot{x}^i + \Gamma^i{}_{00}\dot{x}^0\dot{x}^0 = 0$, using $\Gamma^i{}_{00} = \partial_i\Phi/c^2$, gives

$$\frac{d^2 x^i}{dt^2} = -\partial_i\Phi,$$

Newton's second law in a gravitational field (Level A; [D17-B22]). The $O(v^2/c^2)$ corrections to this equation generate the post-Newtonian series — perihelion precession at 1PN, frame dragging at 1.5PN, etc. — which is the systematic bridge to the parametrized post-Newtonian (PPN) formalism of §5.3.6 and D35.

### 4.6.5 The domain of validity — quantitative

The expansion parameter is $\epsilon \sim \Phi/c^2 \sim v^2/c^2$ evaluated locally. At Earth's surface, $\Phi/c^2 \sim 7\times10^{-10}$; in the solar system the largest value, at the solar surface, is $GM_\odot/(R_\odot c^2) \approx 2.1\times10^{-6}$; near a neutron star surface it reaches $\sim 0.1$–$0.2$ (Level A; [D17-B37, D17-B43]). Where $\epsilon \ll 1$ the Newtonian limit is quantitatively excellent — Mercury's orbit is Newtonian to better than one part in $10^4$ per orbit in the potential sense, with GR supplying the residual precession. Where $\epsilon \sim 1$ — neutron-star interiors, black-hole horizons, the early universe — the expansion fails entirely and the full nonlinear theory is required. The Newtonian limit is thus a controlled approximation, not a reduction: GR *contains* Newtonian gravity as its $\epsilon \to 0$ sector but is not logically dependent on it.

**Worked example 4.6 — Unit check on $g_{00}$ at Earth's surface.**

**Given:** Newtonian potential at Earth's surface $\Phi = -GM_\oplus/R_\oplus$.

**Constants (CODATA/BIPM):** $G = 6.67430\times10^{-11}$ m³ kg⁻¹ s⁻², $M_\oplus = 5.972\times10^{24}$ kg, $R_\oplus = 6.371\times10^6$ m, $c = 2.998\times10^8$ m/s.

**Calculation:**
$$\Phi = -\frac{(6.67430\times10^{-11})(5.972\times10^{24})}{6.371\times10^6} = -6.259\times10^7\ \text{J kg}^{-1}.$$

The metric component predicted by §4.6.2 is
$$g_{00} = -1 - \frac{2\Phi}{c^2} = -1 + \frac{2(6.259\times10^7)}{(2.998\times10^8)^2} = -1 + 1.391\times10^{-9},$$
i.e., $g_{00} + 1 = +1.391\times10^{-9}$ (dimensionless, as a metric component must be). Equivalently, clocks at Earth's surface run slower than at infinity by fractional rate $|\Phi|/c^2 = 6.96\times10^{-10}$ — the gravitational redshift measured by GPS and Pound–Rebka-type experiments (§5.2.2, Part 8). Unit check: $[\Phi] = \text{J}/\text{kg} = \text{m}^2\text{s}^{-2}$, $[\Phi/c^2]$ dimensionless. **Interpretation:** GR's correction to flat-space timekeeping at Earth is one part in $10^9$ — utterly negligible for navigation but absolutely measurable with atomic clocks (Level A; [D17-B43, D17-B49]).

## 4.7 Exact-solution techniques

Most of what GR *does* with its field equations happens through exact solutions — closed-form metrics solving $G_{\mu\nu} = 8\pi T_{\mu\nu}$ exactly, not perturbatively. Finding them is an art with a recognizable methodology (Level A; [D17-B29]).

### 4.7.1 The strategy hierarchy

Exact-solution finding proceeds through a hierarchy of simplifying assumptions, each of which is simultaneously a reduction and a potential idealization:

1. **Vacuum vs. sourced:** $T_{\mu\nu} = 0$ reduces the equations to $R_{\mu\nu} = 0$ (in four dimensions, $G_{\mu\nu}=0 \Leftrightarrow R_{\mu\nu}=0$), removing matter modeling entirely.
2. **Symmetry reduction:** impose isometries — Killing vectors — that reduce the number of independent coordinates. Spherical symmetry (3 Killing vectors), axial symmetry (1), stationarity (1 timelike Killing vector), and combinations thereof collapse a 4D PDE system into ODEs or simpler PDEs.
3. **Ansatz methods:** guess a functional form for $g_{\mu\nu}$ motivated by symmetry and physical intuition — the Schwarzschild ansatz $ds^2 = -e^{2\alpha(r)}dt^2 + e^{2\beta(r)}dr^2 + r^2 d\Omega^2$, the Kerr ansatz in Boyer–Lindquist coordinates, the Robinson–Trautman pp-wave ansatz. The ansatz converts the field equations into algebraic/ODE constraints on unknown functions.
4. **Algebraic classification:** the Petrov classification of the Weyl tensor (types I–III, D, N, O) organizes solutions by their algebraic structure; algebraically special metrics (types II, D, N) admit special integration methods — this is how Kerr was found [D17-B13].
5. **Generating techniques:** Bäcklund transformations, inverse-scattering methods, and soliton techniques (developed largely for the stationary-axisymmetric vacuum problem) generate new solutions from old ones.

### 4.7.2 Killing vectors and conserved quantities

A **Killing vector** $\xi$ satisfies $\mathcal{L}_\xi g_{\mu\nu} = 0$, equivalently $\nabla_{(\mu}\xi_{\nu)} = 0$ — the metric is invariant under its flow. For every Killing vector and every geodesic with tangent $u^\mu$, the quantity $\xi_\mu u^\mu$ is conserved along the geodesic (the geometric statement underlying energy and angular-momentum conservation in §5.2.2). In the field equations themselves, Killing vectors reduce the number of independent metric components: if the isometry group has dimension $n$, the metric can be written in adapted coordinates in which it depends on at most $4 - n$ independent coordinates, and its functional form is restricted by the invariance condition — a spherical metric has 2 functions of $(t,r)$ rather than 10 functions of $(t,r,\theta,\phi)$, a reduction from a 4D PDE system to an effectively 1D ODE system after angular separation. This is the rigorous form of "symmetry makes the problem tractable" (Level A; [D17-B22, D17-B29]).

### 4.7.3 Birkhoff's theorem

**Birkhoff's theorem** states: *any spherically symmetric solution of the vacuum Einstein equations is locally isometric to the Schwarzschild solution* (with arbitrary mass parameter $M$, and with cosmological constant if present, locally de Sitter–Schwarzschild) [D17-B22, D17-B29]. The theorem is stronger than its Newtonian analogue in a crucial way: it does **not** require staticity. A pulsating, collapsing, or exploding spherically symmetric star produces *exactly* the same exterior vacuum geometry as a static star of the same mass — the exterior cannot tell whether the interior is static. The proof proceeds by writing the most general spherically symmetric metric,

$$ds^2 = -A(t,r)\,dt^2 + B(t,r)\,dr^2 + r^2 d\Omega^2,$$

imposing the vacuum field equations $R_{\mu\nu} = 0$ (which yields $\partial_t A = \partial_t B = 0$ after use of the equations — the time dependence is forced to be pure gauge), and integrating to obtain $A = 1/B = 1 - 2GM/(c^2 r)$. The theorem is a Level A result; its surprising content — that spherical symmetry alone forces staticity of the vacuum exterior — is one of GR's most elegant structural theorems (Level A; [D17-B22, D17-B29]).

### 4.7.4 The solution catalog at survey level

The asymptotically flat, stationary, vacuum solutions are completely classified: by the no-hair theorem (§3.9), the only asymptotically flat stationary vacuum black-hole solutions of Einstein's equations are the Kerr family (mass $M$, spin $a$, charge $Q$ if Einstein–Maxwell is allowed). Non-vacuum and non-asymptotically-flat solutions fill out the Stephani et al. catalog [D17-B29]: the Reissner–Nordström solution (charged spherical), the Kerr–Newman solution (charged rotating), the Taub–NUT solution (gravitomagnetic monopole), the Gödel universe (rotating cosmology with closed timelike curves), the Kasner solution (anisotropic vacuum cosmology), the Friedman–Lemaître–Robertson–Walker family (homogeneous isotropic cosmology → D33), and the plane-wave/pp-wave family (§5.3.6). Each solution is a laboratory for testing the field equations' internal consistency and for extracting physical predictions.

## 4.8 Numerical methods for GR (introductory)

The Einstein equations are a system of ten coupled, nonlinear partial differential equations in four variables. Outside of exact solutions and perturbation theory, they must be solved numerically — this is the domain of **numerical relativity** (full treatment → D42; here we fix the vocabulary and the basic method classes) (Level A; [D17-B40]).

### 4.8.1 Geodesic integration (the simplest problem)

Even before solving the field equations, one must integrate geodesics in a *given* metric — the equations of motion for test particles and photons. The geodesic equation is an ODE system in the affine parameter:

$$\frac{d^2 x^\mu}{d\lambda^2} + \Gamma^\mu{}_{\nu\sigma}\frac{dx^\nu}{d\lambda}\frac{dx^\sigma}{d\lambda} = 0,$$

with the constraint $g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu = -1$ (timelike) or $= 0$ (null). Integration is a standard initial-value problem solvable by Runge–Kutta or Adams methods with adaptive step size; the constraint is monitored as a numerical-accuracy diagnostic. For ray tracing in a fixed metric (e.g., computing black-hole shadow images, §3.9) and for computing orbital dynamics around compact objects, geodesic integrators are the workhorse. **Boundary-value variants** — e.g., finding the null geodesic connecting an emitter to an observer, or the innermost stable circular orbit by shooting for the separatrix — require root-finding on top of the ODE integrator (Level A; [D17-B40]).

### 4.8.2 Solving the field equations: 3+1 decomposition and constraint structure

To solve $G_{\mu\nu} = 8\pi T_{\mu\nu}$ as an evolution problem, one performs the **3+1 (ADM) decomposition** introduced in §4.4.4: foliate spacetime by spacelike hypersurfaces $\Sigma_t$ with induced metric $\gamma_{ij}$, lapse $N$, and shift $N^i$. The ten Einstein equations split into:

- **Four constraint equations** (Hamiltonian constraint $\mathcal{H} = 0$ and momentum constraints $\mathcal{M}^i = 0$) that must hold on every slice and are preserved by the evolution;
- **Six evolution equations** for $\gamma_{ij}$ and the extrinsic curvature $K_{ij}$, which is a first-order-in-time system for $(\gamma_{ij}, K_{ij})$.

The constraint equations are not evolution equations: they are conditions the initial data must satisfy, and in exact arithmetic they remain satisfied. Numerically they are *monitored* — constraint violation is the standard measure of integration error. This structure — constraints preserved by evolution — is generic to diffeomorphism-invariant theories and is the reason numerical GR requires constraint-damping formulations in practice (Level A; [D17-B40]).

### 4.8.3 Well-posedness: why GR is a solvable evolution problem at all

A subtle point deserves emphasis: the Einstein equations in their raw form are not manifestly a well-posed Cauchy problem. The equations contain second time derivatives of the metric in a way that does not obviously separate into "evolution" and "constraints" without gauge fixing — the diffeomorphism invariance means that four of the ten equations are not evolution equations at all but identities that constrain the choice of coordinates. Fixing a **gauge** (a coordinate condition, e.g., harmonic gauge $\Box x^\mu = 0$, or maximal slicing $K = 0$) converts the system into a strongly hyperbolic evolution system for the remaining six degrees of freedom of the metric — the two physical polarizations of gravitational waves plus the constrained matter couplings. Without gauge fixing, small numerical errors excite gauge modes that grow uncontrollably; with it, the problem is well-posed in the sense of Hadamard: solutions exist, are unique given initial data satisfying the constraints, and depend continuously on that data. This is the mathematical foundation that makes numerical relativity — and the binary-black-hole merger simulations whose waveforms matched LIGO observations — possible (Level A; [D17-B40, D17-B48]).

### 4.8.4 Method classes at survey level

The principal families of numerical methods in GR are (details → D42):

- **Finite-difference methods:** discretize the evolution equations on a grid; the workhorse of early numerical relativity and still dominant in production codes (BSSN/CCZ4 formulations).
- **Spectral methods:** expand fields in global basis functions (Chebyshev, Fourier); exponentially convergent for smooth problems — used for perturbation theory, critical collapse, and high-precision waveform computation.
- **Finite-element and discontinuous-Galerkin methods:** handle complex geometries and adaptive refinement; increasingly used for relativistic hydrodynamics and multi-physics.
- **Characteristic formulations:** evolve along null cones rather than spacelike slices; natural for radiation extraction at null infinity ($\mathscr{I}^+$).
- **Perturbative-numerical hybrids:** solve the nonlinear problem numerically only where needed (near sources) and match to analytic far-zone solutions — the basis of post-Newtonian–numerical-relativity waveform models (→ D35).

The key point for this treatise: the *mathematics* of numerical GR — well-posedness of the Cauchy problem, constraint propagation, gauge choice, boundary conditions — is a subject in itself, deferred to D42. What matters here is that the field equations of §5.3 are not merely formal: they are a computable, well-posed (given suitable gauge and boundary conditions) system whose solutions can be obtained to arbitrary accuracy. The constraint-monitoring discipline of §4.8.2 and the gauge-fixing requirement of §4.8.3 are not technicalities but reflections of the theory's diffeomorphism invariance: they are the numerical shadow of the fourfold gauge freedom that also underlies the Bianchi identity of §5.5.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*(§§5.1–5.5 establish the axiomatic core: the equivalence principle as the founding postulate, the geodesic equation of motion, the Einstein field equations themselves, the energy–momentum tensor as source, and the Bianchi identity that makes conservation automatic. This is the center of gravity of the entire treatise.)*

## 5.1 The equivalence principle as a founding axiom

General relativity is founded on a single physical postulate about gravity — the **equivalence principle** — from which the geometric structure of spacetime follows. It must be stated with precision, because the principle has been formulated in several inequivalent strengths, and the theory requires a specific one (Level A; [D17-B06, D17-B22, D17-B24]).

### 5.1.1 The three formulations

- **Weak equivalence principle (WEP):** the trajectory of a test body in a gravitational field is independent of its internal structure and composition — all test bodies fall with the same acceleration. This is the statement verified to ~$10^{-13}$ precision by Eötvös-type experiments [D17-B43].
- **Einstein equivalence principle (EEP):** the WEP holds, *and* the outcome of any local non-gravitational experiment is independent of the velocity of the freely-falling frame in which it is performed (local Lorentz invariance), *and* independent of where and when it is performed (local position invariance). EEP is the formulation GR actually requires (Level A; [D17-B22, D17-B24]).
- **Strong equivalence principle (SEP):** EEP plus the statement that gravitational self-energy falls the same way — i.e., gravitational energy itself gravitates in the same way as other forms of energy. SEP is stronger than GR requires: in GR, bodies with significant self-gravitational binding do *not* exactly follow geodesics (they fall with tiny deviations, e.g., Earth-Moon system vs. test particles), and alternative theories can violate SEP while preserving EEP (Level A; [D17-B36, D17-B43]).

GR is built on **EEP**, not SEP — a distinction with real experimental content (Nordtvedt effect, strong-field tests → D35) (Level A; [D17-B36]).

### 5.1.2 The axiom's content

EEP asserts that in a sufficiently small region of spacetime, the effects of gravity can be transformed away by a choice of freely-falling coordinates — a local inertial frame exists at every event. "Sufficiently small" means small compared to the scale over which the gravitational field varies (the **tolerance scale** $\ell \ll |R|^{-1/2}$ where $R$ is the curvature scale). Within this region, physics is described by special relativity; deviations from special relativity measure spacetime curvature. This is Einstein's "happiest thought" of 1907 [D17-B06] made into a precise postulate.

### 5.1.3 From axiom to geometry

EEP has two immediate consequences that *define* GR's kinematics:

1. **Spacetime is a Lorentzian manifold** (§4.1): the existence of local inertial frames at every point, with Minkowski metric in those frames and smooth transition between them, is precisely the statement that $\mathcal{M}$ is a 4-dimensional differentiable manifold equipped with a metric $g$ of signature $(-,+,+,+)$.
2. **Free particles follow geodesics** (§5.2): the statement that a freely-falling particle is locally indistinguishable from one at rest in an inertial frame means its worldline is the curve that is "straight" in the local inertial frame — i.e., a geodesic of $g$.

What EEP does *not* fix is the dynamics — how the metric is determined by matter and energy. That requires the field equations of §5.3, which are an independent postulate (or derived from an action principle, §5.3.3) that reduces to Poisson's equation in the Newtonian limit (§4.6). GR is thus **EEP (kinematics) + field equations (dynamics)** — two pillars, not one (Level A; [D17-B22, D17-B24]).

## 5.2 The geodesic equation of motion

The equation of motion for test particles and light in GR is the geodesic equation — the statement that free particles move along the "straightest possible" curves of spacetime (Level A; [D17-B22]).

### 5.2.1 The equation and its affine parameter

The geodesic equation, derived in §4.2.4 by extremizing proper time (or equivalently from $\nabla_u u = 0$), is

$$\frac{d^2 x^\mu}{d\lambda^2} + \Gamma^\mu{}_{\nu\sigma}\frac{dx^\nu}{d\lambda}\frac{dx^\sigma}{d\lambda} = 0,$$

where $\lambda$ is an **affine parameter** — a parameter proportional to proper time for timelike geodesics ($\lambda = \tau/m$ for a particle of mass $m$, or $\lambda = \tau$ per unit mass) and proportional to an arbitrary linear function of affine parameter for null geodesics (photons, which have no proper time). The normalization condition $g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu = -1$ (timelike, with $c=1$) or $= 0$ (null) is preserved along solutions and serves as a check on numerical integration (§4.8.1) (Level A; [D17-B22, D17-B24]).

**Physical content:** the Christoffel symbols $\Gamma^\mu{}_{\nu\sigma}$ encode the gravitational "force" — they are the coordinate-dependent representation of the connection. In a local inertial frame along the geodesic, $\Gamma = 0$ at the point and the equation reduces to $d^2x^\mu/d\lambda^2 = 0$: straight-line motion, consistent with EEP. The *tidal* effects that cannot be transformed away are encoded in the curvature, which is what geodesic deviation (§4.3.3) measures (Level A; [D17-B22]).

### 5.2.2 Timelike and null geodesics

- **Timelike geodesics** describe massive test particles: planets, stars, spacecraft, infalling matter. Proper time $\tau$ is the physically meaningful parameter — it is what an onboard clock reads. The geodesic equation predicts perihelion precession, orbital decay in binary pulsars, and all celestial-mechanics corrections beyond Newtonian gravity.
- **Null geodesics** describe light and massless particles: they obey the same equation but with affine parameter $\lambda$ not directly measurable as time. Null geodesics determine light bending, Shapiro delay, black-hole shadows, and the causal structure of horizons (§3.7). The bending angle for a ray passing a mass $M$ at impact parameter $b$ is $\Delta\theta = 4GM/(c^2 b)$ (Level A; [D17-B11, D17-B43]).

### 5.2.3 Conserved quantities from symmetries

For every Killing vector $\xi$ of the metric, the quantity

$$Q_\xi = \xi_\mu \frac{dx^\mu}{d\lambda}$$

is conserved along any geodesic (Level A; [D17-B22]). This is Noether's theorem in geometric form. The physically important cases:

- **Stationary spacetime** (timelike Killing vector $\partial_t$): $E = -\xi_\mu u^\mu = -(u_t)$ per unit mass is conserved — the conserved energy-at-infinity. For Schwarzschild, $E = (1 - r_s/r)\,dt/d\tau$.
- **Axial symmetry** (Killing vector $\partial_\phi$): $L_z = u_\phi$ is conserved — the conserved axial angular momentum. For Kerr, this is the Carter constant's companion.
- **Spherical symmetry** (three Killing vectors): conservation of the full angular momentum vector.

These conserved quantities reduce the geodesic equations from four second-order ODEs to quadratures — often reducing orbital problems to one-dimensional effective potentials. The effective potential for Schwarzschild radial motion is $V_{\rm eff}(r) = (1 - r_s/r)(1 + L^2/r^2)$, whose extrema give circular orbits and whose inflection structure gives the ISCO at $r = 6GM/c^2$ (§3.9) (Level A; [D17-B21, D17-B22]).

**Worked example 5.2 — Conserved energy for a Schwarzschild circular orbit.**

**Given:** Schwarzschild metric in standard coordinates, $ds^2 = -(1-r_s/r)c^2 dt^2 + (1-r_s/r)^{-1}dr^2 + r^2 d\Omega^2$, $r_s = 2GM/c^2$.

**Setup:** A particle in a circular equatorial orbit at radius $r$ has $u^r = u^\theta = 0$ and conserved specific energy-at-infinity $\mathcal{E} = E/\mu = (1 - r_s/r)\,dt/d\tau$ (energy per unit rest mass, units of $c^2$ in geometric terms). The normalization $u_\mu u^\mu = -c^2$ gives, after substituting the conserved quantities $\mathcal{E}$ and $L = r^2 d\phi/d\tau$, an effective one-dimensional radial equation. Extremizing the resulting effective potential for circular orbits yields the standard result

$$\frac{E}{\mu c^2} = \frac{1 - 2GM/(rc^2)}{\sqrt{1 - 3GM/(rc^2)}}.$$

**Numerical check at $r = 6GM/c^2$ (the ISCO):** with $GM/(rc^2) = 1/6$,

$$E/\mu c^2 = \frac{1 - 1/3}{\sqrt{1 - 1/2}} = \frac{2/3}{\sqrt{1/2}} = \frac{2}{3}\times\sqrt{2} = 0.9428.$$

So a particle at the ISCO of a Schwarzschild black hole has conserved energy-at-infinity $E = 0.9428\,\mu c^2$ — it is *bound* with binding energy $1 - 0.9428 = 5.7\%$ of its rest mass. This is the energy radiated as gravitational waves as the particle spirals from rest at infinity down to the innermost stable circular orbit — the characteristic "last stable orbit" energy that sets the cutoff frequency and total energy budget of extreme-mass-ratio inspiral (EMRI) waveforms (→ D35). Unit check: $[E/\mu c^2]$ is dimensionless; $E$ itself has units of energy per unit mass (J/kg), and $\mu c^2$ is rest energy per unit mass. **Interpretation:** a Level A result connecting the exact orbit geometry of §4.7 to observable gravitational-wave energetics (Level A; [D17-B21, D17-B43]).

## 5.3 The Einstein field equations

The dynamical heart of GR is the Einstein field equation — the equation that determines the metric from the matter distribution (Level A; [D17-B01, D17-B02]).

### 5.3.1 Statement and units

In SI units with all constants explicit, the Einstein field equations are

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu},$$

where $G_{\mu\nu} = R_{\mu\nu} - \frac{1}{2}Rg_{\mu\nu}$ is the Einstein tensor (§4.3.2), $\Lambda$ is the cosmological constant (§5.3.4), $g_{\mu\nu}$ is the metric, and $T_{\mu\nu}$ is the energy–momentum tensor (§5.4). In **geometric units** $G = c = 1$ (the convention used throughout most of the literature and this treatise unless stated otherwise), this becomes the famous compact form

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi T_{\mu\nu}.$$

The factor $8\pi G/c^4$ has dimensions $[G][c]^{-4} = \text{m}^3\text{kg}^{-1}\text{s}^{-2} \cdot \text{s}^4\text{m}^{-4} = \text{s}^2/(\text{kg}\,\text{m})$ — precisely converting energy–momentum density (J/m³ = kg/(m·s²)) into curvature (1/m²). This is the dimensional statement that "mass curves spacetime" (Level A; [D17-B22, D17-B24]).

### 5.3.2 Symbol-by-symbol definition and assumptions

- **$G_{\mu\nu}$** — the Einstein tensor, a symmetric rank-2 tensor built from the metric and its first two derivatives. It is the unique (up to a constant) symmetric, divergence-free tensor constructed locally from the metric and its derivatives that is linear in second derivatives — the content of the **Lovelock theorem** in four dimensions (Level A; [D17-B27]).
- **$T_{\mu\nu}$** — the energy–momentum tensor of all non-gravitational fields (matter, radiation, fields). Gravitational energy does not appear on the right-hand side; it is encoded in the left-hand geometry (this is the source of the "no local gravitational energy" problem, §5.4.4).
- **$\Lambda$** — the cosmological constant, with dimensions of inverse length squared. Its interpretation is deferred to §5.3.4.
- **Assumptions:** the equation assumes (i) spacetime is a 4-dimensional Lorentzian manifold, (ii) the gravitational field is described by a single symmetric rank-2 tensor (the metric), (iii) matter couples minimally to the metric (no direct curvature-matter couplings beyond $T_{\mu\nu}$), (iv) the theory is local — the field at a point depends only on fields and derivatives at that point. These are the classical, metric-theory assumptions; quantum corrections and non-metric couplings are beyond the classical domain (§5.3.5) (Level A; [D17-B22, D17-B24]).

### 5.3.3 Derivation via the Einstein–Hilbert action

The field equations can be derived from an action principle — this is not merely aesthetic; it is the route by which the equations couple consistently to matter, define conserved quantities via Noether's theorem, and generalize to quantum field theory (Level A; [D17-B01, D17-B26]).

The **Einstein–Hilbert action** with cosmological constant and matter is

$$S = \frac{c^3}{16\pi G}\int \left(R - 2\Lambda\right)\sqrt{-g}\,d^4x + S_{\rm matter}[g_{\mu\nu}, \psi],$$

where $R$ is the Ricci scalar, $g = \det(g_{\mu\nu})$, $\sqrt{-g}\,d^4x$ is the invariant volume element, and $S_{\rm matter}$ is the action of all matter fields $\psi$ coupled to the metric. Varying with respect to the inverse metric $g^{\mu\nu}$:

$$\delta S = \frac{c^3}{16\pi G}\int \left(R_{\mu\nu} - \frac{1}{2}Rg_{\mu\nu} + \Lambda g_{\mu\nu}\right)\delta g^{\mu\nu}\sqrt{-g}\,d^4x + \delta S_{\rm matter} = 0.$$

The matter variation defines the energy–momentum tensor:

$$T_{\mu\nu} \equiv -\frac{2}{\sqrt{-g}}\frac{\delta S_{\rm matter}}{\delta g^{\mu\nu}}.$$

Since $\delta g^{\mu\nu}$ is arbitrary, the integrand must vanish, yielding

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}.$$

This is the **variational derivation** — it shows the field equations are the unique stationary points of the action under metric variations, and that $T_{\mu\nu}$ is *defined* by the matter action's response to metric changes. The factor $c^3/(16\pi G)$ is fixed by requiring the Newtonian limit (§4.6); it is not derivable from first principles — it is the empirical calibration of the theory (Level A; [D17-B01, D17-B26]).

Two technical points deserve comment. First, the variation of the Ricci scalar produces a total-divergence boundary term (the Palatini identity $\delta R = R_{\mu\nu}\delta g^{\mu\nu} + \nabla_\mu V^\mu$) which vanishes under the standard assumption that field variations decay at the boundary — this is why the derivation yields exactly $G_{\mu\nu}$ rather than an additional total-derivative ambiguity. Second, the matter action $S_{\rm matter}$ is not arbitrary: requiring it to be diffeomorphism-invariant (so that physics does not depend on coordinate choice) forces its energy–momentum tensor to be covariantly conserved, $\nabla_\mu T^{\mu\nu} = 0$ — the same conservation law that the Bianchi identity will independently impose on the geometric side (§5.5). The action principle thus *guarantees* the consistency between kinematics and dynamics before the field equations are even written down (Level A; [D17-B26]).

### 5.3.4 Vacuum equations, trace-reversed form, and the status of Λ

**Vacuum equations.** For $T_{\mu\nu} = 0$ and $\Lambda = 0$, the equations reduce to $R_{\mu\nu} = 0$ (since $G_{\mu\nu} = 0$ implies $R = 0$ by tracing, which then implies $R_{\mu\nu} = 0$). This is the form in which all the black-hole and gravitational-wave exact solutions of Parts 6–10 are found (Level A; [D17-B22]).

**Trace-reversed form.** Taking the trace of the field equations with $g^{\mu\nu}$ gives $R = -8\pi T$ (in geometric units, with $\Lambda = 0$), which allows the equations to be rewritten as

$$R_{\mu\nu} = 8\pi\left(T_{\mu\nu} - \frac{1}{2}g_{\mu\nu}T\right),$$

where $T = g^{\mu\nu}T_{\mu\nu}$ is the trace. This form is often more convenient for perturbation theory because the Ricci tensor — not the Einstein tensor — appears directly (Level A; [D17-B24]).

**The cosmological constant.** The $\Lambda g_{\mu\nu}$ term has three equivalent interpretations: (i) a universal constant of nature, present in the field equations by fiat; (ii) a perfect fluid with $p = -\rho = -\Lambda/(8\pi)$ (in geometric units) — "dark energy" (→ D33, D48); (iii) a boundary condition / integration constant, since $\Lambda$ can be absorbed into a redefinition of the vacuum energy and is not determined by the local field equations (Level A for the mathematics; Level D for the physical interpretation — the observed value is $\sim 10^{-52}$ m⁻², and its smallness is the cosmological-constant problem, §13) [D17-B27, D17-B33].

### 5.3.5 Domain of validity

The classical Einstein equations are valid within a precisely statable domain:

- **Classical:** the theory is a classical field theory; it assumes matter can be described by a classical energy–momentum tensor. Quantum effects (particle creation, vacuum fluctuations) are not included — this is the domain of QFT in curved spacetime (→ D21) and quantum gravity (→ D46).
- **Metric:** gravity is fully described by the spacetime metric; there are no additional gravitational fields (scalar-tensor, vector-tensor extensions are alternatives → D48).
- **Four dimensions:** the Lovelock theorem and the specific form $G_{\mu\nu}$ assume 4 spacetime dimensions; in higher dimensions additional curvature terms are allowed (→ D47).
- **No closed timelike curves assumed:** the equations themselves admit solutions with closed timelike curves (Gödel universe, Tipler cylinders); whether nature permits them is an open question tied to chronology protection (Level C) [D17-B28].

### 5.3.6 Limiting cases

The field equations contain three important limits, each recovered as a special case:

- **Newtonian limit** (§4.6): weak field, slow motion → Poisson's equation + Newtonian mechanics. Verified to high precision in the solar system (Level A; [D17-B43]).
- **Minkowski space**: $T_{\mu\nu} = 0$ and $R_{\mu\nu} = 0$ admits $g_{\mu\nu} = \eta_{\mu\nu}$ — flat spacetime is the unique vacuum solution with vanishing Riemann tensor. Special relativity is the tangent-space theory of GR at every point.
- **pp-waves** (§3.8, §5.3.4): plane-fronted gravitational waves with parallel rays are exact vacuum solutions; they represent the exact nonlinear version of the linearized gravitational waves of §3.8 and provide the closest thing to an exactly solvable gravitational-wave spacetime (Level A; [D17-B29]).

## 5.4 The energy–momentum tensor

The right-hand side of the field equations, $T_{\mu\nu}$, is where matter enters GR. Its construction and interpretation are subtle, and its conservation law is the source of GR's deepest interpretive problems (Level A; [D17-B22, D17-B24]).

### 5.4.1 Perfect fluid

The most important $T_{\mu\nu}$ is that of a **perfect fluid** — a continuous medium with energy density $\rho$ (in the fluid rest frame), isotropic pressure $p$, and four-velocity $u^\mu$ (normalized $u_\mu u^\mu = -1$):

$$T_{\mu\nu} = (\rho + p)u_\mu u_\nu + p\,g_{\mu\nu}.$$

This single expression covers, by specialization:

- **Dust** ($p = 0$): $T_{\mu\nu} = \rho u_\mu u_\nu$ — pressureless matter, the model for cold dark matter and for the matter content of simple cosmological models.
- **Radiation** ($p = \rho/3$): the relativistic limit of a gas of massless particles — photons, neutrinos, relativistic species in the early universe.
- **Vacuum energy / cosmological constant**: $p = -\rho$, giving $T_{\mu\nu} = -\rho g_{\mu\nu}$, which is exactly the form of the $\Lambda g_{\mu\nu}$ term when $\rho = \Lambda/(8\pi)$ in geometric units. The negative pressure is what makes $\Lambda$ drive accelerated expansion (§5.3.4, → D33).
- **Stiff matter** ($p = \rho$): the causal limit — pressure equals energy density; relevant at the highest densities.

The perfect-fluid form is universal because any isotropic medium in its rest frame has $T_{\mu\nu} = \mathrm{diag}(\rho, p, p, p)$, and the expression above is the unique Lorentz-covariant tensor reducing to that in the rest frame (Level A; [D17-B22]).

### 5.4.2 Maxwell field as source

The electromagnetic field contributes

$$T_{\mu\nu}^{\rm EM} = \frac{1}{4\pi}\left(F_{\mu\alpha}F_\nu{}^\alpha - \frac{1}{4}g_{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}\right),$$

where $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$ is the field-strength tensor (the covariant generalization of $\mathbf{E}$ and $\mathbf{B}$; → D11, D12). This is the source term in the **Einstein–Maxwell system** — the coupled equations governing charged black holes (Reissner–Nordström, Kerr–Newman), electromagnetic waves in curved spacetime, and the gravitational field of electromagnetic energy. The EM $T_{\mu\nu}$ is separately conserved ($\nabla_\mu T^{\mu\nu}_{\rm EM} = F^{\nu\lambda}J_\lambda$ in the presence of charge current $J^\mu$) and is the prototype for all field-theoretic sources (Level A; [D17-B22]).

### 5.4.3 Scalar and kinetic-theory sources

- **Scalar field** $\phi$ with potential $V(\phi)$: $T_{\mu\nu} = \nabla_\mu\phi\nabla_\nu\phi - \frac{1}{2}g_{\mu\nu}(\nabla\phi)^2 - g_{\mu\nu}V(\phi)$ — the source for inflationary cosmology (→ D33) and for scalar-field models of dark energy.
- **Kinetic theory**: for a gas of particles described by a distribution function $f(x^\mu, p^\mu)$ on phase space, $T^{\mu\nu} = \int p^\mu p^\nu f\,dP$ — the kinetic-theory derivation of the fluid form and the route to collisionless matter (dark matter, neutrinos) in cosmology.

### 5.4.4 Conservation $\nabla_\mu T^{\mu\nu} = 0$ and the no-go for global energy

The contracted Bianchi identity (§5.5) forces $\nabla_\mu G^{\mu\nu} = 0$, which by the field equations implies

$$\nabla_\mu T^{\mu\nu} = 0.$$

This is the relativistic conservation law: energy and momentum are conserved *locally* — in every sufficiently small region, in every local inertial frame. But it does **not** imply a global conservation law: there is no generally covariant way to define a total energy-momentum vector for the whole spacetime, because there is no generally covariant way to define a total energy-momentum *density* that transforms as a vector under general coordinate transformations. Energy can flow between matter and the gravitational field; only the *sum* is conserved, and the gravitational part has no local density (Level A; [D17-B22, D17-B24]).

This is the famous **no-go theorem for global energy conservation in GR** — not a failure of the theory but a structural feature: in curved spacetime, "energy" is quasi-local at best. Practical workarounds exist — the **Komar mass** for stationary spacetimes, the **ADM mass** at spatial infinity, the **Bondi mass** at null infinity — but each is defined only asymptotically or under symmetry assumptions, and none gives a local energy density (Level A; [D17-B22]). This problem is one of the deepest interpretive issues in GR and is revisited in Part 13.

It is worth stating the physical content precisely: the conservation law $\nabla_\mu T^{\mu\nu} = 0$ says that in any local inertial frame, energy-momentum flows in and out of a small volume only through its boundary flux — there is no local creation or annihilation. What fails is the *global* statement "the total energy of the universe is conserved," because "total energy" requires integrating a density over all space, and the integrand does not transform as a scalar under general coordinate transformations. In asymptotically flat spacetimes the asymptotic charges (ADM/Bondi mass, angular momentum) restore meaningful global conservation for isolated systems; in cosmology the issue is sharper still, since there is no asymptotic region at all (→ D33). The gravitational field's own energy — which in the Newtonian limit is $-GMm/r$ for a binary — has no covariant local density; only its *effect* on geometry is captured by $G_{\mu\nu}$ on the left-hand side. This asymmetry — matter energy is localizable, gravitational energy is not — is the root of every attempt to formulate a "stress-energy of gravity" and is revisited when we discuss pseudotensors in Part 13 (Level A; [D17-B22, D17-B24]).

## 5.5 The contracted Bianchi identity and automatic conservation

The field equations' consistency — the fact that they do not over-determine the metric — rests on a geometric identity that predates Einstein: the **contracted Bianchi identity** (Level A; [D17-B22, D17-B24]).

### 5.5.1 The Bianchi identities

The Riemann tensor satisfies the **second (differential) Bianchi identity**

$$\nabla_{[\lambda}R_{\mu\nu]\alpha\beta} = 0,$$

i.e., the totally antisymmetrized covariant derivative of the Riemann tensor vanishes. This is the integrability condition for the curvature — it says curvature is not arbitrary but satisfies a differential constraint, analogous to $\nabla\cdot(\nabla\times\mathbf{B}) = 0$ in electromagnetism.

### 5.5.2 The contracted form and its consequence

Contracting the second Bianchi identity on appropriate indices yields the **contracted Bianchi identity**

$$\nabla_\mu G^{\mu\nu} = 0,$$

for the Einstein tensor $G_{\mu\nu} = R_{\mu\nu} - \frac{1}{2}Rg_{\mu\nu}$. This is an identity — it holds for *any* metric, whether or not it solves the field equations. Its physical consequence is immediate: taking the covariant divergence of the field equations gives

$$\nabla_\mu\left(\frac{8\pi G}{c^4}T^{\mu\nu}\right) = \nabla_\mu G^{\mu\nu} + \nabla_\mu(\Lambda g^{\mu\nu}) = 0 + 0 = 0,$$

so $\nabla_\mu T^{\mu\nu} = 0$ — matter conservation is not a separate postulate but a *theorem* of the field equations. The Bianchi identity is what makes the Einstein equations self-consistent: it guarantees that the ten field equations are not independent — four combinations are automatically satisfied given the other six, reflecting the fourfold diffeomorphism gauge freedom of the theory (Level A; [D17-B22, D17-B24]).

### 5.5.3 The Λ subtlety

With the cosmological constant, $\nabla_\mu(\Lambda g^{\mu\nu}) = \Lambda\nabla_\mu g^{\mu\nu} = 0$ by metric compatibility — so $\Lambda$ does not affect the conservation law. This is why $\Lambda$ can be moved freely between the geometric and matter sides of the equation (it is both a curvature term and an effective fluid) without changing the physics (Level A; [D17-B27]).

---

## FIGURE DESCRIPTION 4 — The logical skeleton of general relativity

**Figure 5.1 (conceptual flow diagram).** A single schematic with four tiers connected by arrows. *Top tier — postulate:* "Equivalence principle (EEP): local inertial frames exist; physics is locally SR." Arrow labeled "kinematics" descends to *second tier — geometry:* "4-D Lorentzian manifold $(\mathcal{M}, g)$; free particles follow geodesics; curvature measured by $R^\rho{}_{\sigma\mu\nu}$." Arrow labeled "dynamics" descends to *third tier — field equations:* "Einstein–Hilbert action → $G_{\mu\nu} + \Lambda g_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$" with two side-branches: "source: $T_{\mu\nu}$ from matter action" feeding in from the right, and "constraint: $\nabla_\mu G^{\mu\nu} = 0$ (Bianchi) ⇒ $\nabla_\mu T^{\mu\nu} = 0$" feeding back. *Bottom tier — consequences:* three boxes — "Newtonian limit (Poisson + $F = ma$)", "exact solutions (Schwarzschild, Kerr, FLRW)", "radiation (gravitational waves, quadrupole)" — each labeled with its evidence level. A dashed arrow returns from the bottom tier to the top, labeled "empirical input fixes $G/c^4$ and $\Lambda$." Caption: "GR is two pillars — the equivalence principle fixes the kinematics (geometry and motion), the field equations fix the dynamics (how matter determines geometry). Conservation is not assumed but derived from the Bianchi identity." Evidence level: schematic; not to scale.

---

## Boundary note and hand-off

Part 4 is now complete (§4.6–4.8: Newtonian limit, exact-solution techniques, numerical methods). Part 5 is opened through §5.5 (equivalence principle, geodesic equation, Einstein field equations, energy–momentum tensor, Bianchi identity). The conceptual foundation is now in place: we know what spacetime is (a Lorentzian manifold), how matter moves in it (geodesics), what determines the geometry (the field equations), what sources them (the energy–momentum tensor), and why conservation is automatic (the Bianchi identity).

Installment 5 continues with Part 5 §5.6–5.8 (junction conditions — Israel formalism; alternative formulations at survey level — Palatini, scalar-tensor, f(R); equation catalog) and then Part 6 §6.1 onward (theoretical frameworks and models).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        17 — General Relativity
CURRENT DOCUMENT ID:   PHYS-D17
CURRENT PART:          Part 4 complete; Part 5 open through §5.5
CURRENT CHAPTER:       Parts 4–5
COMPLETED SECTIONS:    Blueprint; D17 reconnaissance; TOC/allocation; bibliography (60 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.12); Part 3 complete
                       (§§3.1–3.13); Part 4 complete (§§4.1–4.8 through §4.8.3); Part 5 §§5.1–5.5
                       (equivalence principle → geodesic equation → field equations → T_μν →
                       Bianchi identity)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §5.6–5.8; Parts 6–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,202 this installment; cumulative ~22,800 of 80,000 target (~29%)
SOURCES CONSULTED:     Hawking–Ellis 1973; Wald 1984; Carroll 2004; MTW 1973; O'Neill 1983;
                       Chandrasekhar 1983; Stephani et al. 2003; Baez–Muniain 1994; Gourgoulhon
                       2012; Will 2014/2018; Penrose 1965; Hawking 1967; Bekenstein 1973;
                       Hawking 1975; Kerr 1963; Newman et al. 1965; Thorne 1994; Padmanabhan
                       2010; Schutz 2009; Hartle 2003; Einstein 1907/1915/1916/1917;
                       Schwarzschild 1916; Hilbert 1915; Landau–Lifshitz 1975; Straumann 2013
EQUATIONS DOCUMENTED:  weak-field metric g=η+h; linearized Christoffel; Newtonian gauge
                       h_00=−2Φ/c², h_ij=−2Φδ_ij/c²; linearized gauge transformation; G_00=2∇²Φ/c²;
                       Poisson equation ∇²Φ=4πGρ; Newtonian geodesic d²x/dt²=−∇Φ; general spherical
                       metric ansatz; Birkhoff theorem statement; geodesic equation (affine
                       parameter); conserved quantities Q_ξ=ξ_μu^μ; Schwarzschild E and
                       V_eff(r); ISCO energy E=0.9428μc²; Einstein field equations SI and
                       geometric units; Einstein–Hilbert action S=(c³/16πG)∫(R−2Λ)√−g d⁴x+S_m;
                       T_μν definition via variation; vacuum R_μν=0; trace-reversed form;
                       perfect-fluid T_μν=(ρ+p)u_μu_ν+pg_μν; Maxwell T_μν^EM; scalar-field T_μν;
                       ∇_μT^μν=0; contracted Bianchi ∇_μG^μν=0; second Bianchi identity
IMPORTANT CONCEPTS ESTABLISHED: Newtonian limit as controlled asymptotic expansion; linearized
                       gauge freedom; Newtonian gauge; post-Newtonian hierarchy; EEP vs SEP vs WEP;
                       Killing-vector conservation laws; Birkhoff's theorem; Petrov classification;
                       no-hair theorem (statement level); 3+1 decomposition; constraint equations;
                       numerical method classes; geodesic integration; affine parameter; conserved
                       energy-at-infinity; effective potential; ISCO energy; Einstein–Hilbert
                       action; variational derivation; Lovelock theorem; cosmological constant
                       interpretations; vacuum/trace-reversed equations; domain of validity;
                       perfect fluid and its specializations; Maxwell/scalar/kinetic sources;
                       no-go for global energy; Komar/ADM/Bondi masses; contracted Bianchi identity;
                       automatic conservation; diffeomorphism gauge freedom (4 constraints)
CROSS-REFERENCES CREATED: D01 (Newtonian mechanics), D16 (SR as tangent-space theory), D21 (QFT
                       in curved spacetime), D33 (cosmology/Λ/dark energy), D35 (PPN/EMRI),
                       D42 (numerical relativity full treatment), D46 (canonical QG), D47 (higher-D
                       Lovelock terms), D48 (alternative gravity/scalar-tensor/f(R))
UNRESOLVED RESEARCH QUESTIONS: none new
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D17-Inst-05.md — Part 5 §5.6–5.8 (junction conditions:
                       Israel thin-shell formalism intro; alternative formulations at survey level:
                       Palatini, tetrad/Cartan, Brans–Dicke/scalar-tensor, f(R) — each flagged with
                       domain ownership) then Part 5 §5.8 equation catalog table and Part 6
                       §6.1–6.x (theoretical frameworks/models — survey of GR's interpretive
                       frameworks: geometric, field-theoretic, thermodynamic).
                       NOTE: cumulative ~22,800/80,000 (~29%) after 4 installments; on track.
                       TOC_AND_ALLOCATION.md projects Inst-05 at ~11,000 words covering Part 5
                       remainder + Part 6 opening — next session should verify scope against
                       actual section boundaries.
```
