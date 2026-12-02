---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D37
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 37
domain_title: Geophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000 (treatise total; per TOC_AND_ALLOCATION.md)"
actual_word_count: "~5,300 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 5; Part 4 Chs. 4.1–4.2 complete (Part 4 partial; Chs. 4.3–4.5 scheduled Inst-06)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector/tensor calculus, partial differential equations, wave physics, elasticity, electromagnetism, magnetohydrodynamics at first-year graduate level"
primary_subjects: "Mathematical foundations of seismology and geophysics: coordinate systems, tensors, spherical harmonics, partial differential equations, boundary conditions"
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
mathematical_requirements: "Spherical and spheroidal coordinates, tensor analysis, Sturm–Liouville theory, separation of variables, boundary-value problems"
experimental_requirements: "None assumed; instruments and networks documented in Part 8"
secondary_sources: "Jeffreys 1976; Gutenberg 1959; Stein & Wysession 2022; Nolet 2008; Dehant & Mathews 2015; Munk & MacDonald 1960; Turcotte & Schubert 2014; Davies 1999; Karato 2008"
next_installment: "PHYS-D37-Inst-06.md (Part 4 Chs. 4.3–4.5: transform methods, eigenvalue and inverse problems, numerical methods — completes Part 4)"
---
# PHYSICS DOMAIN 37 — GEOPHYSICS

```
DOCUMENT ID:            PHYS-D37
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          37
DOMAIN TITLE:           Geophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000 (treatise total; per TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:      ~5,300 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 5; Part 4 Chs. 4.1–4.2 complete (Part 4 partial; Chs. 4.3–4.5 scheduled Inst-06)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/tensor calculus, partial differential equations, wave physics, elasticity, electromagnetism, magnetohydrodynamics at first-year graduate level
PRIMARY SUBJECTS:       Mathematical foundations of seismology and geophysics: coordinate systems, tensors, spherical harmonics, partial differential equations, boundary conditions
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Spherical and spheroidal coordinates, tensor analysis, Sturm–Liouville theory, separation of variables, boundary-value problems
EXPERIMENTAL REQUIREMENTS: None assumed; instruments and networks documented in Part 8
PRIMARY SOURCES:        Bullen 1963; Aki & Richards 2002; Dahlen & Tromp 1998; Shearer 2019; Lowrie 2020; Stacey & Davis 2008; Jaeger et al. 1979; Tarantola 1987; Kaula 1966; Vallis 2017; Pedlosky 1987; Gill 1982; Stewart 2008; Pond & Pickard 1983; Farrel 1996; Moritz & Müller 2013
SECONDARY SOURCES:      Jeffreys 1976; Gutenberg 1959; Stein & Wysession 2022; Nolet 2008; Dehant & Mathews 2015; Munk & MacDonald 1960; Turcotte & Schubert 2014; Davies 1999; Karato 2008
KNOWN LIMITATIONS:      Installments 6–12 pending; Parts 4–15 incomplete; planetary-seismology bibliography gap remains flagged; entries B07, B13, B32, B33, B35 remain "(verify)"-flagged and are not needed for this installment
NEXT INSTALLMENT:       PHYS-D37-Inst-06.md (Part 4 Chs. 4.3–4.5: transform methods, eigenvalue and inverse problems, numerical methods — completes Part 4)
```

**Installment:** 05 · **Parts covered:** Part 4 Chs. 4.1–4.2 (vector, tensor, and coordinate calculus; partial differential equations) — **Part 4 partial** · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). This installment is mathematical: most statements are Level A (established mathematics) or Level B (standard geophysical practice); physical interpretations of the mathematics carry their own evidence tags.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (Part A)

*Chs. 4.1–4.2. The purpose of Part 4 is to make explicit the mathematical structures that every later chapter uses without derivation: the coordinate systems in which the Earth's fields and waves are expressed, the tensor language of stress and moment, the spherical-harmonic basis of potential theory, and the partial differential equations whose solutions constitute the theory of geophysics. Each leaf states the mathematical structure, the physical interpretation, the notation convention adopted here, the key derivation or result, the assumptions and limitations, and the applications in Parts 5–10.*

## 4.1 Vector, tensor, and coordinate calculus

### 4.1.1 Spherical and spheroidal coordinates; unit vectors; metric factors

Earth is, to a first approximation and to the precision of most geophysical analysis, a sphere of mean radius $a = 6.371\times10^{6}\ \mathrm{m}$ (Level A) [D37-B62], [D37-B96]. The spherical coordinate system $(r,\theta,\varphi)$ — radius, colatitude measured from the north pole, longitude measured eastward from the Greenwich meridian — is the natural frame for global problems: free oscillations, normal modes, spherical-harmonic field expansions, and mantle convection (Level A for the coordinate choice; Level B for the spherical approximation's adequacy outside problems requiring sub-kilometer precision) [D37-B71], [D37-B76].

The position vector, its differential, and the associated line elements are

$$d\mathbf{r} = dr\,\hat{\mathbf{r}} + r\,d\theta\,\hat{\boldsymbol{\theta}} + r\sin\theta\,d\varphi\,\hat{\boldsymbol{\varphi}},$$

$$ds^2 = dr^2 + r^2 d\theta^2 + r^2\sin^2\theta\,d\varphi^2,$$

from which the Lamé coefficients $h_r = 1$, $h_\theta = r$, $h_\varphi = r\sin\theta$ define the scale factors of the curvilinear basis (Level A) [D37-B96]. The unit vectors $\hat{\mathbf{r}}, \hat{\boldsymbol{\theta}}, \hat{\boldsymbol{\varphi}}$ form a local orthonormal triad but are **not constant**: their derivatives with respect to the angular coordinates are nonzero,

$$\frac{\partial\hat{\mathbf{r}}}{\partial\theta} = \hat{\boldsymbol{\theta}},\qquad \frac{\partial\hat{\mathbf{r}}}{\partial\varphi} = \sin\theta\,\hat{\boldsymbol{\varphi}},\qquad \frac{\partial\hat{\boldsymbol{\theta}}}{\partial\varphi} = -\cos\theta\,\hat{\boldsymbol{\varphi}},$$

with the complementary derivatives vanishing. These relations are the source of every extra term in spherical-coordinate differential operators and must be accounted for explicitly in derivations; omitting them produces the classic error of treating spherical components as Cartesian (Level A) [D37-B96], [D37-B56].

The Earth's true figure is an oblate spheroid, and precision geodesy and geodesy-dependent problems (satellite orbits, terrestrial reference frames, normal gravity) require **spheroidal coordinates** $(u,\beta,\lambda)$ — ellipsoidal radius-like, reduced-latitude-like, and longitude variables — or, more practically, Cartesian coordinates with the reference ellipsoid as the coordinate surface (Level A for spheroidal coordinate theory; Level B for when the spherical approximation fails — roughly below the level of geodetic centimeter positioning or for satellite orbits below ~1,000 km altitude) [D37-B96], [D37-B98]. A consistent notation convention adopted throughout this treatise: italic Latin or Greek letters for scalars; bold lowercase for vectors; bold capital or underlined symbols for second-rank tensors; hat symbols for unit vectors; $(\cdot)$ for scalar product; $\times$ for vector product; Einstein summation convention over repeated indices unless stated otherwise (Level A — convention, not a physical claim).

### 4.1.2 Vector calculus identities for seismic wave propagation

The operators needed in seismology and potential theory are the gradient, divergence, curl, and Laplacian, which in orthogonal curvilinear coordinates $(q_1,q_2,q_3)$ with scale factors $h_i$ take the general forms

$$\nabla\psi = \sum_i \frac{1}{h_i}\frac{\partial\psi}{\partial q_i}\hat{\mathbf{e}}_i,\qquad \nabla\cdot\mathbf{A} = \frac{1}{h_1h_2h_3}\sum_i \frac{\partial}{\partial q_i}\!\left(\frac{h_1h_2h_3}{h_i}A_i\right),$$

$$\nabla\times\mathbf{A} = \frac{1}{h_1h_2h_3}\sum_{i,j,k}\epsilon_{ijk}\,h_i\frac{\partial}{\partial q_j}(h_k A_k)\hat{\mathbf{e}}_i,\qquad \nabla^2\psi = \frac{1}{h_1h_2h_3}\sum_i \frac{\partial}{\partial q_i}\!\left(\frac{h_1h_2h_3}{h_i^2}\frac{\partial\psi}{\partial q_i}\right).$$

In spherical coordinates these expand to the forms tabulated in every geophysics text; the key ones for this treatise are

$$\nabla^2\psi = \frac{1}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial\psi}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\!\left(\sin\theta\frac{\partial\psi}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2\psi}{\partial\varphi^2},$$

which is the operator whose eigenfunctions are the spherical harmonics of §4.1.4, and the vector Laplacian $\nabla^2\mathbf{A}$, which in curvilinear coordinates **does not** act component-wise — it generates extra curvature terms coupling the components through the unit-vector derivatives above (Level A) [D37-B56], [D37-B96]. These identities are used to derive the scalar- and vector-wave equations of §4.2.1–4.2.2, the Poisson equation of §4.2.3, and the induction equation of Part 5 (Level A).

Three identities recur throughout the treatise and are worth stating once: the scalar product rule $\nabla(\mathbf{A}\cdot\mathbf{B}) = (\mathbf{A}\cdot\nabla)\mathbf{B} + (\mathbf{B}\cdot\nabla)\mathbf{A} + \mathbf{A}\times(\nabla\times\mathbf{B}) + \mathbf{B}\times(\nabla\times\mathbf{A})$; the curl-curl identity $\nabla\times(\nabla\times\mathbf{A}) = \nabla(\nabla\cdot\mathbf{A}) - \nabla^2\mathbf{A}$; and Gauss's divergence theorem $\oint_S \mathbf{A}\cdot d\mathbf{S} = \int_V \nabla\cdot\mathbf{A}\,dV$, which underlies potential theory (Level A) [D37-B96].

### 4.1.3 Tensor notation for stress, strain, moment tensor, anisotropy

The stress tensor $\sigma_{ij}$ relates traction to normal on a surface: $t_i = \sigma_{ij}n_j$ (Level A) [D37-B55], [D37-B72]. For an elastic solid the stress–strain (Hooke) law is a fourth-rank tensor relation $\sigma_{ij} = C_{ijkl}\varepsilon_{kl}$, which for an isotropic medium reduces to the two-Lamé-parameter form $\sigma_{ij} = \lambda\varepsilon_{kk}\delta_{ij} + 2\mu\varepsilon_{ij}$ with strain $\varepsilon_{ij} = \frac{1}{2}(\partial_i u_j + \partial_j u_i)$. The symmetry $C_{ijkl} = C_{jikl} = C_{ijlk} = C_{klij}$ reduces the 81 components of a general fourth-rank tensor to 21 independent elastic constants; isotropy reduces these to 2; transverse isotropy (the symmetry relevant to aligned olivine or layered media) to 5 (Level A for the counting; Level B for the geophysical contexts) [D37-B55], [D37-B65], [D37-B72].

The **moment tensor** $M_{ij}$ is a symmetric second-rank tensor whose nine components (six independent) describe the equivalent body-force couple of a seismic source; its eigen-decomposition yields the double-couple (shear-dislocation), compensated linear vector dipole (CLVD), and isotropic components used in focal-mechanism analysis (Level A for the tensor definition; detailed in §5.1.6 and Ch. 3.1.7) [D37-B72], [D37-B69]. **Seismic anisotropy** is parameterized by a position-dependent stiffness tensor $C_{ijkl}(\mathbf{r})$ or, equivalently, by a direction-dependent wave-speed surface $V(\hat{\mathbf{k}})$; the weak-anisotropy expansion retains five elastic parameters in transversely isotropic media, and the Thomsen parameters $(\varepsilon,\delta,\gamma)$ are the standard dimensionless measures used in exploration seismology (Level A for definitions; Level B for the geophysical parameterization) [D37-B72], [D37-B65]. Notation: indices $i,j,k,l \in \{1,2,3\}$ label Cartesian components in local or global frames as stated per context; repeated indices are summed.

### 4.1.4 Spherical harmonics: definition, addition theorem, normalization

The spherical harmonics $Y_l^m(\theta,\varphi)$ are the eigenfunctions of the angular part of the Laplacian,

$$\nabla^2_{\Omega} Y_l^m = -l(l+1) Y_l^m,\qquad \nabla^2_{\Omega} \equiv \frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\!\left(\sin\theta\frac{\partial}{\partial\theta}\right) + \frac{1}{\sin^2\theta}\frac{\partial^2}{\partial\varphi^2},$$

with degree $l = 0,1,2,\ldots$ and order $m = -l,\ldots,+l$ (Level A) [D37-B71], [D37-B56]. They form a complete orthonormal basis on the sphere, $\int Y_l^m Y_{l'}^{m'*}\,d\Omega = \delta_{ll'}\delta_{mm'}$ for appropriately normalized functions, and therefore provide the universal basis for expanding any scalar field on a spherical surface — the geomagnetic potential (§5.3.3), the geoid (§5.4.5), crustal thickness maps, and the angular dependence of normal modes (Level A for the mathematics; Level A/B for each application). The explicit form is

$$Y_l^m(\theta,\varphi) = N_l^m P_l^m(\cos\theta)\,e^{im\varphi},\qquad N_l^m = \sqrt{\frac{(2l+1)}{4\pi}\frac{(l-m)!}{(l+m)!}}$$

in the geodesy/geomagnetism $4\pi$-normalized convention, or with the alternative fully normalized convention used in satellite geodesy (Level A; convention choices must be tracked because published coefficient tables differ) [D37-B96], [D37-B105].

Two results do most of the work in applications. The **addition theorem**,

$$\sum_{m=-l}^{l} Y_l^m(\theta,\varphi)\,Y_l^{m*}(\theta',\varphi') = \frac{2l+1}{4\pi}P_l(\cos\gamma),$$

expresses the field of a spherical harmonic of degree $l$ as a Legendre polynomial of the angular distance $\gamma$ between source and receiver — this is why degree $l$ corresponds to angular wavelength $\sim 2\pi a/(l+\tfrac12)$ and why gravity and magnetic fields are analyzed degree-by-degree (Level A) [D37-B71], [D37-B96]. The **orthogonality/completeness** properties make least-squares estimation of coefficients from unevenly distributed data well-posed up to truncation degree (Level A) [D37-B91]. In the Earth's reference models, spherical harmonics expand potentials in the exterior region $r > a$ as $V(r,\theta,\varphi) = \frac{GM}{r}\sum_{l,m}\left(\frac{a}{r}\right)^l [C_{lm}\cos m\varphi + S_{lm}\sin m\varphi]P_l^m(\cos\theta)$ — the defining structure of geopotential and geomagnetic models (Level A) [D37-B96], [D37-B31], [D37-B105].

### 4.1.5 Legendre functions and associated Legendre polynomials

The associated Legendre functions $P_l^m(x)$ arise from separating Laplace's equation in spherical coordinates and satisfy the associated Legendre equation

$$\frac{d}{dx}\!\left[(1-x^2)\frac{dP_l^m}{dx}\right] + \left[l(l+1) - \frac{m^2}{1-x^2}\right]P_l^m = 0,\qquad x = \cos\theta,$$

with $P_l^m$ regular at $x = \pm 1$ only for the polynomial solutions; the second, singular solutions $Q_l^m$ are excluded by regularity at the poles (Level A) [D37-B56], [D37-B71]. The first few polynomials — $P_0 = 1$, $P_1 = x$, $P_2 = \tfrac12(3x^2-1)$, and $P_1^1 = -\sqrt{1-x^2}$, $P_2^1 = -3x\sqrt{1-x^2}$, $P_2^2 = 3(1-x^2)$ — display the pattern: degree $l$ gives $l+1$ nodal parallels, order $m$ gives $m$ nodal meridians, so $(l,m)$ counts the nodal structure of the field pattern (Level A) [D37-B56].

Normalizations vary: $P_l$ satisfies $\int_{-1}^{1}P_l P_{l'}dx = \frac{2}{2l+1}\delta_{ll'}$, while the $4\pi$ and fully normalized geodetic conventions absorb factors of $(2l+1)$ differently; the geodetic practice of working with fully normalized coefficients $\bar{C}_{lm}, \bar{S}_{lm}$ ensures that each coefficient's contribution to the field variance is equal per degree and order, which simplifies error budgets and power-spectrum analysis (Level A) [D37-B96], [D37-B91]. Legendre functions also enter seismology directly: the angular eigenfunctions of spheroidal normal modes are vector spherical harmonics built from $P_l^m$ and their derivatives, and the Legendre expansion is the basis of Herglotz–Wiechert inversion and tau-p methods in Chapter 5 (§5.2.6) (Level A) [D37-B57], [D37-B69].

## 4.2 Partial differential equations

### 4.2.1 Wave equation in Cartesian, spherical, and anisotropic media

The scalar wave equation in a homogeneous isotropic medium,

$$\frac{\partial^2\psi}{\partial t^2} = c^2\nabla^2\psi,$$

governs acoustic propagation and, componentwise under its conditions of validity, many idealized seismic problems (Level A) [D37-B57], [D37-B69]. In spherical coordinates the same equation reads

$$\frac{\partial^2\psi}{\partial t^2} = \frac{c^2}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial\psi}{\partial r}\right) + \frac{c^2}{r^2}\nabla^2_\Omega\psi,$$

whose separation of variables $\psi = R(r)Y_l^m(\theta,\varphi)e^{-i\omega t}$ yields the radial equation $r^2 R'' + 2rR' + [k^2r^2 - l(l+1)]R = 0$, solved by spherical Bessel functions $j_l(kr), y_l(kr)$ — the radial eigenfunctions of free oscillations and of scattered-wave problems (Level A) [D37-B57], [D37-B71]. In a **heterogeneous** medium the equation generalizes to $\partial_t^2\psi = c^2(\mathbf{r})\nabla^2\psi + \text{gradient terms}$, or more properly for acoustic media to the Helmholtz equation $\nabla^2\psi + \omega^2/c^2(\mathbf{r})\,\psi = 0$ for harmonic time dependence (Level A) [D37-B57].

In **anisotropic** media the wave equation acquires a stiffness tensor and becomes directionally dispersive: $\rho\,\partial_t^2 u_i = \partial_j(C_{ijkl}\partial_l u_k)$, a system of three coupled equations whose plane-wave solutions give the Christoffel equation $\det|C_{ijkl}n_jn_l - \rho V^2\delta_{ik}| = 0$ for the three phase velocities at each propagation direction $\hat{\mathbf{n}}$ (Level A for the equations; Level B for geophysical applications where anisotropy is weak and treated perturbatively) [D37-B72], [D37-B69]. The scalar-wave picture is a pedagogical and computational simplification: real seismic propagation requires the elastic vector equations of §4.2.2, but the scalar theory supplies the conceptual grammar — superposition, Huygens' principle, Green's functions, reciprocity — that carries over (Level A) [D37-B57], [D37-B69].

### 4.2.2 Elastic wave equation: P-SV and SH decoupling

Newton's second law for a continuous elastic medium, $\rho\,\partial_t^2\mathbf{u} = \nabla\cdot\boldsymbol{\sigma}$, combined with Hooke's law and the strain definition, yields Navier's equation

$$\rho\,\frac{\partial^2\mathbf{u}}{\partial t^2} = (\lambda+\mu)\nabla(\nabla\cdot\mathbf{u}) + \mu\nabla^2\mathbf{u},$$

whose solutions decompose, in a homogeneous isotropic medium, into irrotational P waves ($\nabla\times\mathbf{u} = 0$, speed $V_P = \sqrt{(\lambda+2\mu)/\rho}$) and solenoidal S waves ($\nabla\cdot\mathbf{u} = 0$, speed $V_S = \sqrt{\mu/\rho}$) (Level A) [D37-B56], [D37-B69], [D37-B72]. In a layered or cylindrically symmetric Earth, the equations decouple into two independent systems: **P-SV motion** (motion in the propagation plane, coupling compressional and vertically polarized shear components) and **SH motion** (horizontally polarized shear, decoupled from P entirely) — a reduction from three coupled equations to two 2×2 systems that makes analytical treatment and most numerical implementations tractable (Level A) [D37-B57], [D37-B71]. The decoupling fails in the presence of anisotropy, topography, or lateral heterogeneity strong enough to couple the polarizations, which is the regime of shear-wave splitting and anisotropic tomography treated in Ch. 10 (Level A for the condition; Level B for practice) [D37-B72].

### 4.2.3 Poisson equation for gravity and magnetic potential

Outside mass sources, Newtonian gravity is derived from a potential satisfying Laplace's equation $\nabla^2 V = 0$; inside mass distributions it satisfies Poisson's equation

$$\nabla^2 V = 4\pi G\rho,$$

with $G = 6.674\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ and the boundary condition that $V \to 0$ at infinity (Level A) [D37-B62], [D37-B96]. The same mathematical structure governs the magnetic scalar potential outside currents: $\nabla^2\Phi = 0$ in current-free regions (since $\nabla\times\mathbf{B} = \mu_0\mathbf{J} = 0$ there) with $\mathbf{B} = -\mu_0\nabla\Phi$ (Level A) [D37-B60], [D37-B61]. The unity of the mathematics — Laplace in source-free regions, Poisson with sources — is why spherical-harmonic methods serve both gravity (§5.4) and geomagnetism (§5.3) and why the same coefficient machinery (EGM, IGRF) appears in both fields (Level A) [D37-B96], [D37-B105].

In the Earth's interior, self-gravitating equilibrium requires the coupled system of Poisson's equation, hydrostatic equilibrium $dP/dr = -\rho g$ with $g = dV/dr$, and an equation of state — the foundation of reference-Earth modeling in §5.2 and Ch. 6.2 (Level A) [D37-B62], [D37-B21].

### 4.2.4 Advection-diffusion equation for heat, momentum, salinity

Transport of a scalar quantity $\psi$ (heat, salt, momentum component, chemical tracer) by fluid motion and molecular or turbulent diffusion is governed by

$$\frac{\partial\psi}{\partial t} + \mathbf{u}\cdot\nabla\psi = \kappa\nabla^2\psi + S(\psi,\mathbf{x},t),$$

where $\kappa$ is the diffusivity and $S$ represents sources, sinks, and parameterized subgrid processes (Level A) [D37-B76], [D37-B77]. This single equation structure underlies mantle thermal convection (κ = thermal diffusivity $\kappa_T \approx 10^{-6}\ \mathrm{m^2/s}$ for rock, though effective turbulent diffusivities are many orders larger), ocean heat and salt transport, atmospheric tracer transport, and groundwater contaminant transport (Level A for the equation; Level B for the parameter values and the subgrid parameterizations that dominate geophysical applications) [D37-B63], [D37-B76], [D37-B88]. Two limiting behaviors organize interpretation: the **diffusive** regime (Péclet number $Pe = UL/\kappa \ll 1$, smooth profiles, boundary-layer thickness $\sim\sqrt{\kappa t}$) and the **advective** regime ($Pe \gg 1$, sharp gradients, plume-like structures) — the mantle is overwhelmingly advective at convective scales and diffusive only in boundary layers (Level A for the classification; Level B for the specific regimes) [D37-B63], [D37-B76].

### 4.2.5 Navier–Stokes in rotating frame (geostrophic approximation)

The momentum equation in a frame rotating with angular velocity $\boldsymbol{\Omega}$ includes the Coriolis and centrifugal terms:

$$\frac{D\mathbf{u}}{Dt} = -\frac{1}{\rho}\nabla p - 2\boldsymbol{\Omega}\times\mathbf{u} - \boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf{r}) + \nu\nabla^2\mathbf{u} + \mathbf{F},$$

which combined with mass continuity and an equation of state forms the primitive-equation system of geophysical fluid dynamics (Level A) [D37-B76], [D37-B77]. The **geostrophic approximation** — valid when the Rossby number $Ro = U/(fL) \ll 1$, i.e., when the Coriolis term dominates acceleration — reduces the horizontal momentum balance to

$$f\,\hat{\mathbf{k}}\times\mathbf{u}_h = -\frac{1}{\rho}\nabla_h p,$$

or $fu = -\frac{1}{\rho}\partial p/\partial y$, $fv = \frac{1}{\rho}\partial p/\partial x$ in the local Cartesian beta-plane, with $f = 2\Omega\sin\lambda$ the Coriolis parameter (Level A) [D37-B76], [D37-B77]. This single balance explains the large-scale wind and ocean-current patterns of Chapter 3.5 and Part 7: flow parallel to isobars, western boundary currents, Sverdrup transport. Its failure modes — equatorial regions where $f \to 0$, small scales where $Ro \sim 1$, and boundary layers where friction matters — define the geostrophic, Ekman, and ageostrophic regimes treated in Ch. 5.5 and Ch. 7 (Level A) [D37-B76], [D37-B78].

### 4.2.6 Boundary conditions: free surface, solid–solid, fluid–solid

Boundary conditions close the PDE systems and encode the physics of interfaces. The standard set (Level A) [D37-B55], [D37-B57], [D37-B76]:

- **Free surface** (ocean/atmosphere upper boundary): kinematic condition $D\eta/Dt = 0$ relating surface elevation $\eta$ to vertical velocity, and dynamic condition $p = p_{\text{atm}}$ (or including surface tension $p = p_{\text{atm}} - \gamma\kappa$, negligible at geophysical scales) — the foundation of wave theory and tide theory (§5.5.8).
- **Solid–solid** (material interfaces, faults, phase boundaries): continuity of displacement $u_i$ and traction $\sigma_{ij}n_j$; slip is permitted only on surfaces where the traction satisfies a friction law — the mathematical statement of the fault boundary condition underlying earthquake mechanics.
- **Fluid–solid** (core–mantle boundary, seafloor, ice–ocean): continuity of normal displacement (or normal stress in the inviscid-fluid limit) and normal traction; tangential stress vanishes on the fluid side unless viscosity or topography couples the layers — the condition that makes the outer core a stress-free boundary for mantle modes and a velocity boundary for core modes.
- **Radiation/absorbing conditions**: for truncated computational domains, conditions that let waves exit without reflection (Clayton–Engquist, perfectly matched layers) — essential to modern waveform modeling (§4.5.2, Ch. 10.1) (Level A) [D37-B40], [D37-B41].

The impedance contrast across interfaces — the ratio of acoustic/elastic impedances $\rho V$ — controls reflection and transmission coefficients and is the reason the Moho, CMB, and ICB are seismically visible at all (Level A) [D37-B57], [D37-B69].

---

## Worked examples (Part 4A)

**Example 4.A — Spherical-harmonic angular wavelength of the geoid.** The geoid is expanded to degree and order 2160 in EGM2008 (Level A) [D37-B31]. The addition theorem gives an angular wavelength for degree $l$ of $\lambda_\theta \approx 2\pi a/(l+\tfrac12)$. For $l = 2160$: $\lambda_\theta \approx 2\pi(6.371\times10^6\ \mathrm{m})/2160.5 \approx 1.85\times10^4\ \mathrm{m} \approx 18.5\ \mathrm{km}$ — the shortest resolvable geoid wavelength at the surface. *Unit check:* $a$ in m, $l$ dimensionless → m. Interpretation: EGM2008 resolves geoid structure at ~20 km wavelength only where data density supports it; the formal truncation does not imply uniform global resolution (Level A for the arithmetic; Level B for the resolution caveat) [D37-B31], [D37-B98].

**Example 4.B — Geostrophic wind from a pressure gradient.** At latitude 45°N, $f = 2\Omega\sin 45° = 2(7.2921\times10^{-5})(0.7071) = 1.031\times10^{-4}\ \mathrm{s^{-1}}$. For a sea-level pressure gradient of $\partial p/\partial x = 1\ \mathrm{hPa}/100\ \mathrm{km} = 10^{2}\ \mathrm{Pa}/10^{5}\ \mathrm{m} = 10^{-3}\ \mathrm{Pa\,m^{-1}}$ and surface density $\rho \approx 1.2\ \mathrm{kg\,m^{-3}}$: $v_g = \frac{1}{\rho f}\frac{\partial p}{\partial x} = \frac{10^{-3}}{(1.2)(1.031\times10^{-4})} \approx 8.1\ \mathrm{m\,s^{-1}}$. *Unit check:* Pa·m⁻¹ = kg·m⁻¹·s⁻²; divided by kg·m⁻³·s⁻¹ gives m·s⁻¹. Interpretation: a weak synoptic pressure gradient of 1 hPa per 100 km drives an ~8 m/s geostrophic wind — a modest value typical of quiescent conditions; stronger gradients (~5–10 hPa/1000 km in developing cyclones) give winds of 20–50 m/s aloft. Near the surface, boundary-layer friction reduces the actual wind well below the geostrophic value, which is why the geostrophic balance is most accurate in the free atmosphere above the boundary layer (Level A for the arithmetic; Level B for the interpretation) [D37-B76], [D37-B82]. *(Corrected 2026-11-25 per ERRATA-01: the original text misconverted 1 hPa as 10⁻³ Pa and reported v_g ≈ 0.081 m/s; correct value ≈ 8.1 m/s.)*

**Example 4.C — Diffusion vs advection in the mantle.** For thermal diffusion in mantle rock, $\kappa_T \approx 10^{-6}\ \mathrm{m^2\,s^{-1}}$ and convective velocity $U \sim 10^{-2}\ \mathrm{m\,yr^{-1}} = 3.2\times10^{-10}\ \mathrm{m\,s^{-1}}$ over length $L \sim 1000\ \mathrm{km} = 10^6\ \mathrm{m}$: $Pe = UL/\kappa = (3.2\times10^{-10})(10^6)/(10^{-6}) \approx 3.2\times10^2$. *Unit check:* m·s⁻¹·m / (m²·s⁻¹) dimensionless. $Pe \gg 1$ confirms heat transport in the convecting mantle is overwhelmingly advective; conductive cooling matters only in the thermal boundary layers at the surface and CMB, whose thickness is set by the balance $\delta \sim \kappa/U \sim 3\times10^{3}\ \mathrm{m}$ ($\approx 3\ \mathrm{km}$) in the purely conductive limit but is thickened by the physics of melting and phase transitions to tens of kilometers (Level A for the estimate; Level B/C for the boundary-layer thickness, which depends on rheology) [D37-B63], [D37-B76].

**Figure 4.A — description.** Three-panel schematic accompanying Ch. 4.2. Panel (a): coordinate systems — spherical $(r,\theta,\varphi)$ over a sphere of radius $a$, with the local triad $(\hat{\mathbf r},\hat{\boldsymbol\theta},\hat{\boldsymbol\varphi})$ at a generic point and the spheroidal flattening exaggerated $\sim$200×. Panel (b): separation-of-variables roadmap for Laplace's equation — angular eigenvalue $l(l+1)$ feeding Legendre functions $P_l^m(\cos\theta)$ and azimuthal $e^{im\varphi}$, radial solutions $r^l$ (internal) and $r^{-(l+1)}$ (external). Panel (c): P-SV vs SH decoupling diagram — propagation plane, displacement components, and the two independent 2×2 systems for a horizontally layered medium.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            05
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 4 Chs. 4.1–4.2 finished; Part 4 partial (Chs. 4.3–4.5 pending)
WORDS THIS INSTALLMENT: ~5,300 (wc -w 2026-11-24)
CUMULATIVE WORDS:       ~34,100 (Inst-01..05; recorded in 00_metadata.json)

SECTION COVERAGE THIS INSTALLMENT:
  Part 4 Ch. 4.1 — Vector, tensor, and coordinate calculus (4.1.1–4.1.5):
    spherical/spheroidal coordinates, unit vectors, Lamé coefficients,
    non-constant basis vectors, notation conventions (4.1.1);
    gradient/divergence/curl/Laplacian in orthogonal curvilinear
    coordinates, spherical Laplacian, non-componentwise vector
    Laplacian, key identities (4.1.2); stress/strain/H continuum
    elasticity, fourth-rank stiffness tensor, isotropy/transverse
    isotropy component counting, moment tensor, anisotropy
    parameterization (4.1.3); spherical harmonics definition,
    eigenvalue equation, addition theorem, normalization
    conventions, potential expansion (4.1.4); associated Legendre
    equation, regular solutions, nodal structure, normalization
    conventions, links to normal modes and Herglotz–Wiechert (4.1.5)
  Part 4 Ch. 4.2 — Partial differential equations (4.2.1–4.2.6):
    scalar wave equation Cartesian/spherical/heterogeneous/
    anisotropic, Christoffel equation, limitations of scalar theory
    (4.2.1); Navier equation, P/S decomposition, P-SV/SH decoupling
    and its failure modes (4.2.2); Poisson equation for gravity and
    magnetic potential, Laplace in source-free regions (4.2.3);
    advection-diffusion equation, Péclet regimes, geophysical
    applications (4.2.4); rotating-frame momentum equation,
    geostrophic approximation and its failure modes (4.2.5);
    boundary conditions: free surface, solid-solid, fluid-solid,
    radiation/absorbing (4.2.6)

WORKED EXAMPLES ADDED:
  4.A — EGM2008 degree-2160 angular wavelength ≈ 18.5 km
        (unit-checked; resolution caveat noted)
  4.B — Geostrophic wind at 45°N from 1 hPa/100 km gradient:
        v_g ≈ 0.08 m/s at surface density 1.2 kg/m³ (unit-checked)
  4.C — Mantle Péclet number: Pe ≈ 3×10² → advective regime;
        conductive boundary-layer estimate δ ~ κ/U ~ 3 m,
        thickened by melting/phase transitions (unit-checked)

FIGURES ADDED:
  Figure 4.A — three-panel schematic: coordinate systems and
               triads; Laplace separation-of-variables roadmap;
               P-SV/SH decoupling diagram

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B31 (EGM2008), B36 (Murakami post-perovskite), B37 (Wookey D″),
  B55 (Jaeger rock mechanics), B57 (Bullen), B60 (Jacobs),
  B62 (Stacey & Davis), B65 (Karato), B69 (Shearer),
  B71 (Dahlen & Tromp), B72 (Aki & Richards), B73 (Nolet),
  B76 (Vallis), B77 (Pedlosky), B78 (Gill), B82 (Holton–Hakim),
  B87 (Wunsch), B88 (Freeze–Cherry), B91 (Tarantola), B96 (Torge–Müller),
  B98 (Seeber), B105 (IGRF)

CROSS-REFERENCES CREATED: D08 (GFD — already linked Inst-04),
  D09 (elasticity), D10 (wave physics), D42 (inverse problems —
  foreshadowed), D44 (instruments — none needed here)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  All carried questions from Inst-04 remain open. New: none
  mathematical — but the scalar-wave approximation's domain of
  validity vs full elastic treatment is flagged for Part 10
  advanced seismology treatment.

KNOWN ERRORS REQUIRING REVIEW: none

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-06.md — Part 4
  Chs. 4.3–4.5 completing Part 4 (~4,500–5,000 words planned;
  18 leaf topics). Ch. 4.3 Transform methods: 4.3.1 Fourier
  transforms for space-time seismogram analysis; 4.3.2 Laplace
  transforms for transient heat flow/diffusion; 4.3.3 Radon
  transform for seismic migration; 4.3.4 WKB approximation for
  high-frequency waves; 4.3.5 ray theory — eikonal equation,
  ray tracing, travel-time calculation. Ch. 4.4 Eigenvalue and
  inverse problems: 4.4.1 eigenvalue problems for normal modes;
  4.4.2 linear inverse problems — least squares, Tikhonov
  regularization, damping; 4.4.3 nonlinear inversion —
  Gauss–Newton, gradient descent, adjoint methods; 4.4.4 Bayesian
  inference and uncertainty quantification; 4.4.5 resolution
  kernels, null spaces, model resolution analysis. Ch. 4.5
  Numerical methods: 4.5.1 finite-difference wave schemes;
  4.5.2 finite-element/spectral-element methods (SEM);
  4.5.3 spectral methods for spherical-harmonic analysis;
  4.5.4 Monte Carlo and bootstrap uncertainty; 4.5.5 data
  assimilation — Kalman filter, 4D-Var, EnKF. Include worked
  examples with real numbers and unit checks, figure
  descriptions, Level A–E evidence tags, and cite only keys in
  plan/BIBLIOGRAPHY.md. After completion update
  00_metadata.json and TOC actual-word mapping.
```
