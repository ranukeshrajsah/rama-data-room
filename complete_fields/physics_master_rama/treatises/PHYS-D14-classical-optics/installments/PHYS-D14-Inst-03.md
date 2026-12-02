---
title: "PHYSICS DOMAIN 14 — CLASSICAL OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/installments/PHYS-D14-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D14
department: "III — Electromagnetism and Optics"
domain_number: 14
domain_title: Classical Optics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,490 (this installment; cumulative updated in metadata)"
completion_status: "IN PROGRESS — Installment 3 of 10 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Installments 1–2 assumed: elementary calculus and vector calculus"
---
# PHYSICS DOMAIN 14 — CLASSICAL OPTICS

```
DOCUMENT ID:            PHYS-D14
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          14
DOMAIN TITLE:           Classical Optics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,490 (this installment; cumulative updated in metadata)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 10 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 1–2 assumed: elementary calculus and vector calculus
                        at tool level, introductory ODEs, Maxwell's equations as stated
                        results (PHYS-D11), Fourier series and transforms at tool level
                        (PHYS-D03), complex exponentials. Nothing here exceeds that.
PRIMARY SUBJECTS:       Mathematical foundations of classical optics: paraxial geometry,
                        ray matrices, phasors, wave equations, Fourier optics, special
                        functions, diffraction integrals, variational optics, partial
                        coherence statistics, and numerical propagation methods
RELATED DOMAINS:        PHYS-D02, PHYS-D03, PHYS-D04, PHYS-D11, PHYS-D12, PHYS-D15,
                        PHYS-D20, PHYS-D24, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: This installment IS the mathematical foundation: vector/matrix
                        algebra, complex analysis, ODEs and PDEs, Fourier analysis,
                        Bessel/airy functions, integral methods, variational calculus,
                        stochastic field theory — each at the level classical optics uses it
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Fermat Oeuvres (1679–); Huygens 1690; Fresnel memoirs 1816–1827;
                        Stokes 1852/1862; Airy 1835; Rayleigh 1879; Abbe 1873;
                        Duffieux 1935; Hopkins 1939; Jones 1941/48; Mueller 1943;
                        Condon 1946; Noll 1976; Hardy 1986
SECONDARY SOURCES:      Born & Wolf; Hecht; Pedrotti; Goodman; Saleh & Teich; Lipson;
                        Smith; Mahajan; Wyant & Creath; Hariharan; Snyder & Love;
                        Jackson ch. 10
KNOWN LIMITATIONS:      Part 4 now complete; Parts 5–15 pending; derivations are
                        presented at the level classical optics consumes them — the
                        underlying PDE existence theory is PHYS-D03 material
NEXT INSTALLMENT:       PHYS-D14-Inst-04.md (Part 5 — Laws, Principles & Equations)
```

**Installment:** 03 · **Parts covered:** Part 4 — Mathematical Foundations
(§§4.1–4.10) · **Evidence classification:** Level A–E tags applied inline per
STANDARDS_ADDENDUM S2; citations restricted to keys in `plan/BIBLIOGRAPHY.md`.

**Scope note.** Part 4 is the mathematical spine of the treatise. Every later part —
the laws of Part 5, the frameworks of Part 6, the phenomena of Part 7, the instruments
of Part 8 — is built on the objects defined here: the ray vector, the eikonal, the
phased field, the Fourier transfer function, the diffraction integral, the mutual
coherence function, and the numerical propagation operators. The guiding principle of
the presentation is *the mathematics classical optics actually uses*, at the depth a
research student needs: definitions precise, assumptions explicit, derivations shown
where they carry physical content, and every approximation labeled with its validity
condition. Where the rigorous PDE theory belongs to PHYS-D03, we state the result and
cite it rather than re-derive it.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

## 4.1 Geometry and trigonometry: paraxial approximations and sign conventions

Classical optics divides its mathematics into two registers: the *exact* register of
vector wave propagation (full Helmholtz solutions, vector diffraction — Part 10) and
the *paraxial* register of rays and Gaussian beams, which carries perhaps 90% of
everyday optical computation. This section fixes the geometric conventions used
throughout Parts 4–10.

### 4.1.1 Coordinates and the optical axis

We work in a right-handed Cartesian system with the optical axis as *z*, the meridional
plane as *xz*, and the sagittal plane as *yz*. Object space lies at *z* < 0 and image
space at *z* > 0 for a system centered near the origin; distances measured from a
reference surface are positive to the right (direction of light travel) and negative
to the left. Heights *y* (or *x*, *y* jointly) are measured from the axis, positive
upward. This is the **Cartesian sign convention** in its modern form: a real object
to the left of a lens has positive object distance *s*, a real image to the right has
positive image distance *s′*; a converging wavefront has positive vergence
*L* = *n*/*l* measured in diopters (m⁻¹) (Level A; src: [D14-B52] Greivenkamp,
[D14-B44] Pedrotti). The older "real-is-positive" convention flips some signs; the
convention chosen here is stated once and held fixed — sign errors, not sign
conventions, are the source of most paraxial mistakes.

### 4.1.2 The paraxial approximation

The paraxial (parabolic, Gaussian, or first-order) approximation replaces exact
trigonometry by its small-angle expansion:

sin θ ≈ tan θ ≈ θ,   cos θ ≈ 1 − θ²/2,   θ ≪ 1 rad.

It applies when all ray angles relative to the axis satisfy θ ≲ 0.1–0.2 rad
(≈6°–11°), depending on the tolerance required; a practical rule is that paraxial
formulas carry errors of order θ² ~ 1% at 8° and ~5% at 18°, which is why the
approximation is universally used for telescope objectives (f/# > 2) and fails for
wide-field eyepieces and microscope objectives (Level A; src: [D14-B52], [D14-B49]).
Under the approximation, Snell's law *n*₁ sin θ₁ = *n*₂ sin θ₂ linearizes to
*n*₁θ₁ = *n*₂θ₂, refraction at a spherical surface of radius *R* becomes a linear
relation in height and angle, and the imaging equations reduce to algebra rather
than root-finding. The approximation also underlies the *paraxial wave equation* of
§4.4.3 and the *paraxial ray matrices* of §4.2.

Two consequences deserve emphasis. First, paraxial optics is *linear*: the mapping
from object-plane coordinates to image-plane coordinates is affine, so magnification
is constant across the field to first order; all distortion and field curvature are
second- or higher-order effects — the Seidel aberrations of Part 10. Second, the
optical path length is computed to second order in the transverse coordinates: the
famous "paraxial optical path" *n*(*z* + *y*²/2*s*′) expressions that make the
point-to-point paths equal. This quadratic phase is not a detail — it is precisely
the term whose Fourier transform gives the defocus aberration in Fourier optics
(§4.5).

### 4.1.3 Vergence and dioptric power

The **vergence** of a spherical wavefront at a point is *L* = *n*/*l*, where *l* is
the signed distance from the point to the wavefront's center of curvature; it has
units of inverse length (diopters, m⁻¹). A converging wavefront (heading toward a
real focus) has *L* > 0; diverging, *L* < 0. The refraction of vergence at a surface
of power *F* = *n*₂/*l*′ − *n*₁/*l* is the most economical statement of paraxial
imaging: for a thin lens in air, *L*′ = *L* + *F* with *F* = 1/*f*. This linear
relation in vergence is the algebraic content of the thin-lens equation
1/*s* + 1/*s*′ = 1/*f*, and it extends unchanged to thick systems by replacing *F*
with the system vergence function derived from the ray matrix (§4.2) (Level A; src:
[D14-B52], [D14-B44]).

## 4.2 Vector and matrix algebra: ray vectors, ABCD matrices, and polarization
## matrices

### 4.2.1 The ray vector and reduced angle

A paraxial ray in a meridional plane is completely specified by its height *y* at a
reference plane and its angle *θ* to the axis. Because *n*θ is conserved in form
across refractions (the paraxial Snell law *n*₁θ₁ = *n*₂θ₂), the natural state vector
is

**r** = (*y*, *u*)ᵀ,   *u* ≡ *n*θ,

where *u* is the **reduced angle** (dimensionless), *y* is in meters, and the vector
is column-stacked. Every paraxial element acts on **r** by a 2×2 real matrix with
determinant 1 — a symplectic map preserving the phase-space area *dy du*. This
area preservation is the ray-optics form of Liouville's theorem and is the precise
reason étendue *G* = *A*Ω is conserved (§3.10, §4.9) (Level A; src: [D14-B45],
[D14-B53]).

The three elementary matrices, in reduced-angle coordinates, are:

- **Translation over distance *L* in a medium of index *n***: the ray keeps *u* and
  gains height *Δy* = (*L*/*n*)*u*:

  T(*L*, *n*) = [[1, L/n], [0, 1]].

- **Refraction at a spherical surface** of radius *R* separating indices *n*₁ → *n*₂:
  the surface power is Φ = (*n*₂ − *n*₁)/*R*, and *u* jumps by −Φ*y*:

  R = [[1, 0], [−Φ, 1]] = [[1, 0], [−(n₂−n₁)/R, 1]].

- **Thin lens** of power *F* = 1/*f* (in air): a lens is two refracting surfaces
  collapsed to a plane; R = [[1, 0], [−1/f, 1]].

A system of *N* elements is the ordered product M = M_N ⋯ M₂ M₁ acting on the
object-plane ray vector. The **system matrix elements** (*A*, *B*, *C*, *D*) —
traditionally called the ABCD entries — satisfy *AD* − *BC* = 1 and encode all
first-order imaging properties: imaging occurs when *B* = 0, magnification is
*m* = *A* (object-space) or 1/*D* (image-space), and effective focal length is
−1/*C* in air. Matrix optics was systematized in the twentieth century (Kplatz,
Goubau, Burch) but rests entirely on the paraxial linearity of §4.1.2; every entry
is exact only to first order in angle (Level A; src: [D14-B49] Smith, [D14-B51]
Kidger; historical systematization in [D14-B45] Born & Wolf ch. 4).

**WORKED EXAMPLE 4.2-1 — Imaging condition and magnification from the system
matrix.** Consider a single thin lens of focal length *f* = 100 mm with an object
at distance *s* = 250 mm to its left. Find the image position and lateral
magnification using ABCD matrices.

Setup. Work in meters, reduced-angle coordinates. Object plane → lens is a
translation T(*s*, *n* = 1) = [[1, 0.250], [0, 1]] (entries: meters and m⁻¹ mixed —
a standard feature of ray matrices; the reduced angle *u* = *n*θ is dimensionless).
Lens L = [[1, 0], [−10, 1]] m⁻¹ (since 1/*f* = 1/0.100 m = 10 m⁻¹). Image-side
propagation T(*s*′) = [[1, *s*′], [0, 1]].

Image condition. A point object maps to a point image iff *B* of the total matrix
M = T(*s*′) · L · T(*s*) vanishes. Compute L · T(*s*):

L·T = [[1·1 + 0·0, 1·0.250 + 0·1], [−10·1 + 1·0, −10·0.250 + 1·1]]
    = [[1, 0.250], [−10, −1.5]].

Then M = T(*s*′)·(L·T) has *B*-element *B* = 1·0.250 + *s*′·(−1.5) = 0.250 − 1.5
*s*′. Setting *B* = 0: *s*′ = 0.250/1.5 = 0.1667 m = 167 mm.

Magnification. The *A*-element of M: *A* = 1·1 + *s*′·(−10) = 1 − 10(0.1667) =
−0.667. So *m* = *A* = −0.667 (inverted image, object-space magnification), and the
reciprocal check *D* = −1.5 gives 1/*D* = −0.667 ✓.

Cross-check with the thin-lens equation: 1/*s* + 1/*s*′ = 1/*f* → 1/0.250 +
1/*s*′ = 10 → 1/*s*′ = 10 − 4 = 6 → *s*′ = 0.1667 m ✓; *m* = −*s*′/*s* =
−0.1667/0.250 = −0.667 ✓. Unit check: *s*, *s*′ in m; 1/*f* in m⁻¹; matrix elements
mix m and m⁻¹ as expected for (y [m], u [dimensionless]) coordinates; *B* = 0 is
dimensionally the condition that height in the image plane is independent of input
angle (Level A; src: [D14-B52], [D14-B49]).

### 4.2.2 Jones calculus: 2×2 complex matrices for pure polarization

The transverse electric field of a fully polarized paraxial wave is a two-component
complex vector — the **Jones vector** **E** = (*E*_x, *E*_y)ᵀ in a basis (say *x* and
*y* transverse to propagation). Optical elements act as 2×2 complex matrices:
a linear polarizer at angle θ is an outer product of the transmitted polarization
unit vector; a retarder with phase δ is diag(1, e^{iδ}); a rotation is the
corresponding orthogonal matrix; mirrors and interfaces contribute Fresnel
coefficients and phase shifts. Cascaded elements multiply in order. Lossless
elements are unitary (determinant modulus 1 in the appropriate normalization), which
encodes energy conservation for pure states (Level A; src: [D14-B63] Goldstein,
[D14-B64] Chipman; Jones calculus origin [D14-B33] Jones 1941, [D14-B34] Jones
1948).

### 4.2.3 Mueller calculus: 4×4 real matrices for general polarization

Partial polarization — mixtures of polarized and unpolarized light — cannot be
represented by a Jones vector; it requires the **Stokes vector** **S** = (*S*₀,
*S*₁, *S*₂, *S*₃)ᵀ with *S*₀ = total intensity and (*S*₁, *S*₂, *S*₃) the
polarization components (degree of polarization DoP = √(*S*₁² + *S*₂² + *S*₃²)/*S*₀).
Optical elements act as 4×4 real **Mueller matrices** M with *S*′ = M*S*; the first
row encodes intensity transmission, and depolarizing elements have nonzero lower-right
structure that reduces DoP. The Mueller formalism is the complete algebra of
classical polarization optics; its modern matrix form is due to Mueller's 1943 MIT
memorandum, built on Stokes's 1852/1862 parameters (Level A; src: [D14-B35] Mueller
1943, [D14-B28] Stokes 1852, [D14-B29] Stokes 1862; [D14-B63], [D14-B64]). The
relation between the Jones and Mueller descriptions — a Jones matrix J induces a
Mueller matrix via quadratic forms in the field components — is the standard bridge
when one needs both pure-state phase and partial polarization (Level B; src:
[D14-B64]).

The boundary of matrix methods should be stated now: ABCD matrices are exact only in
the paraxial regime (§4.1.2); wide-angle systems require exact ray tracing (§4.10)
or vector diffraction (Part 10). Jones/Mueller calculus assumes plane waves or
paraxial beams; it describes polarization perfectly but says nothing about spatial
structure. These are the classical limits, not errors.

## 4.3 Complex analysis and phasors: harmonic fields, the analytic signal, and
## coherence functions

### 4.3.1 Phasor representation

A monochromatic field **E**(**r**, *t*) = Re{**Ẽ**(**r**) e^{−iωt}} is represented
by its complex **phasor amplitude** **Ẽ**(**r**), which absorbs both magnitude and
phase. The convention e^{−iωt} for time dependence and e^{+ikz} for spatial
propagation is adopted throughout; the opposite convention (engineering texts use
e^{+iωt}) appears in the literature, and mixing conventions silently flips the sign
of every phase — a notorious source of error in polarization and interferometry
calculus (Level B; src: [D14-B45], [D14-B63]). The phasor form converts real
wave equations into complex ones at the cost of doubling the algebra: the physical
field is the real part, and products of fields must be handled by explicit
complex conjugation rather than ordinary multiplication.

For a field that is not strictly monochromatic, the phasor generalizes to the
**analytic signal** and then to the real field itself; the analytic signal
*s*ₐ(*t*) = *s*(*t*) + i *H*[*s*(*t*)], where *H* denotes the Hilbert transform,
has a Fourier spectrum supported only on positive frequencies — the rigorous way to
define "the complex amplitude of a real signal" (Level B; src: [D14-B46] Saleh &
Teich, ch. on coherence). Its optical use: it makes the slowly varying envelope
approximation of §4.4.3 unambiguous.

### 4.3.2 Complex solutions of the wave equation

The Helmholtz equation (§4.4.2) admits complex exponential solutions e^{i**k**·**r**}
— plane waves — and, by superposition, arbitrary fields. The complex representation
is not merely convenient; it is forced: the wave equation is real, so its
independent solutions come in complex-conjugate pairs, and interference phenomena
require tracking *relative phase*, which is an inherently complex quantity. Two
fields **Ẽ**₁, **Ẽ**₂ in phase produce intensity ∝ |**Ẽ**₁ + **Ẽ**₂|² with
cross-term 2Re(**Ẽ**₁·**Ẽ**₂*); the phase of **Ẽ**₂ relative to **Ẽ**₁ determines
whether the cross-term is constructive or destructive. This single expression is
the mathematical content of all interference (§7.3) (Level A; src: [D14-B45]).

### 4.3.3 Coherence functions as correlation functions

The mutual coherence function Γ₁₂(τ) = ⟨**E***₁(*t*) **E**₂(*t* + τ)⟩ (angular
brackets = ensemble or long-time average) is the central statistical object of
partial-coherence theory (§3.8, §4.9). In the frequency domain, the **Wiener–Khinchin
theorem** states that the power spectral density is the Fourier transform of the
autocorrelation function — the mathematical reason a source's temporal coherence
length is set by its spectral bandwidth, L_c ≈ λ²/Δλ (§3.8), and the reason
interferometric spectrometers recover spectra from fringe patterns (Level A; src:
[D14-B45], [D14-B46]; [D14-B59] Hariharan for the interferometric application).
The degree of coherence γ₁₂ = |Γ₁₂|/√(I₁I₂) ∈ [0,1] is the visibility of the
fringes the two fields would produce; it is a complex number carrying both
fringe-contrast and fringe-position information (Level A; src: [D14-B45]).

## 4.4 Differential equations: the equations of classical optics

### 4.4.1 The wave equation in a medium

The electromagnetic field in a linear, isotropic, nonmagnetic medium of refractive
index *n*(**r**, ω) obeys, for each Cartesian component of **E** in a region free of
sources,

∇²**E** − (n²/c²) ∂²**E**/∂t² = 0   (Level A; src: [D14-B45], [D14-B67]
Jackson ch. 10 — boundary: Maxwell derivation lives in PHYS-D11/D12).

For a monochromatic field **E**(**r**)e^{−iωt}, this reduces to the
**Helmholtz equation**

∇²**E** + k²**E** = 0,   k = nω/c = 2πn/λ₀,

with k the wavenumber in the medium. The Helmholtz equation is the single
equation from which geometrical optics, Fresnel diffraction, and Fraunhofer
diffraction are all obtained as successive approximations (§4.7) — this is the
deep reason the regimes taxonomy of §3.3 is a hierarchy of solutions to one PDE,
not three unrelated theories (Level A; src: [D14-B45]).

The dispersion relation implicit in the wave equation is *k*² = *n*²ω²/*c*², i.e.,
ω = *ck*/*n*(ω). Phase velocity v_p = ω/*k* = *c*/*n*; the **group velocity**
v_g = dω/dk = *c*/[*n* + ω dn/dω] = *c*/*n*_g with group index
*n*_g = *n* − λ dn/dλ (§3.4). The difference between v_p and v_g is the entire
content of dispersion: a pulse is a superposition of frequency components, each
traveling at its own phase velocity, and the envelope — which carries energy and
information — travels at the group velocity. In anomalous dispersion regions
(dn/dλ > 0) v_g can exceed *c* or become negative in extreme cases; this does not
violate relativity because v_g is not a signal velocity when absorption is strong
(Level B; src: [D14-B45], [D14-B67]).

### 4.4.2 The eikonal equation

In media where *n* varies slowly on the scale of λ, seek solutions of the form
**E**(**r**) = *A*(**r**) e^{ik₀S(**r**)} with k₀ = ω/*c* and *S* the **eikonal**
(optical path length). Substituting into Helmholtz and taking the leading order in
1/*k*₀ gives the **eikonal equation**

|∇S|² = n²(**r**),

i.e., |∇S| = *n* — the optical gradient equals the index, and rays are the
characteristics **k** = ∇S, |**k**| = *n*k*₀ (Level A; src: [D14-B45], [D14-B52]).
The eikonal equation is Hamilton–Jacobi theory for optics: *S* plays the role of
the action, rays the role of particle trajectories, and ∇*S*/*n* the direction of
propagation. This is the rigorous bridge between wave optics and geometrical
optics — geometrical optics is not an independent theory but the short-wavelength
(WKB) limit of the wave equation, valid when |∇n|/n ≪ k and every curvature radius
≪ λ does not occur (Level A; src: [D14-B45]; Hamilton–Jacobi correspondence →
PHYS-D02/D03).

### 4.4.3 The ray equation and the paraxial wave equation

The ray equation follows from Fermat's principle (§4.8) or, equivalently, from the
eikonal equation by differentiating along the ray:

d/ds (n d**r**/ds) = ∇n,

where *s* is arc length. In a homogeneous medium (∇n = 0) rays are straight lines;
in a graded-index medium they curve toward higher index — the principle behind
gradient-index fibers and mirage formation (Level A; src: [D14-B45]). For a
spherically symmetric index profile the ray equation reduces to a one-dimensional
orbit problem with an effective potential — the same mathematics as central-force
mechanics, which is why "optical mechanics" analogies are structurally exact, not
merely suggestive (Level B; src: [D14-B45]).

The **paraxial wave equation** is obtained by writing the field as a carrier times a
envelope, **E** = *u*(x,y,z) e^{ikz}, and neglecting ∂²*u*/∂z² compared with
k ∂u/∂z — the **slowly varying envelope approximation** (SVEA), valid when the
envelope changes over distances ≫ λ:

∂²u/∂x² + ∂²u/∂y² + 2ik ∂u/∂z = 0   (Level A; src: [D14-B45], [D14-B53]).

This is a Schrödinger-type equation with *z* playing the role of time; its solutions
include Gaussian beams (the classical paraxial modes — their quantum extension is
PHYS-D15/D20 territory) and, crucially for imaging, the propagation kernels of §4.5.
The Fresnel number F = *a*²/(λz) — aperture size squared over wavelength times
propagation distance — emerges naturally as the dimensionless parameter controlling
whether propagation is near-field (F ≳ 1, Fresnel regime) or far-field
(F ≪ 1, Fraunhofer regime) (Level A; src: [D14-B45]).

### 4.4.4 Separation of variables: the canonical solutions

In separable coordinates the Helmholtz equation yields the building blocks of
diffraction theory: plane waves e^{ik·r} in Cartesian coordinates; Bessel-function
solutions J_n(κρ)e^{ik_z z} in cylindrical coordinates (the circular-aperture
problem of §4.6); and spherical Hankel functions h_l^{(1,2)}(kr)Y_l^m(θ,φ) in
spherical coordinates (the point-source and multipole problems). Choosing the
outgoing solution h_l^{(1)} ~ e^{ikr}/r implements the **radiation condition** —
energy flows outward — which is the boundary condition that makes diffraction a
well-posed problem rather than a formal exercise (Level A; src: [D14-B45],
[D14-B66] Sommerfeld).

## 4.5 Fourier analysis: series, transforms, and convolution in imaging

### 4.5.1 Fourier series and the grating

A periodic structure of period *d* — a diffraction grating — has an aperture
function that is periodic, so its far-field amplitude is a sum over discrete spatial
frequencies *m*/*d*, *m* ∈ ℤ. The **grating equation** *d*(sin θ_m − sin θ_i) = mλ
is exactly the statement that the *m*-th diffraction order appears at the angle
where the aperture's *m*-th Fourier component phase-matches the incident wave —
Fourier analysis is not an analogy for gratings but their literal mathematical
content (Level A; src: [D14-B16] Fraunhofer 1821–23, [D14-B73] Loewen & Popov;
formal treatment Part 5). The number of illuminated orders, their relative
intensities, and the resolving power R = mN (order × number of rulings) all follow
from the Fourier coefficients of one period.

### 4.5.2 The Fourier transform and diffraction

The Fraunhofer diffraction amplitude at angle θ is, up to phase factors, the
one-dimensional Fourier transform of the aperture field distribution:

U(θ) ∝ ∫_{aperture} u(x) e^{−ikx sin θ} dx.

This single statement — Fraunhofer diffraction = Fourier transform of the
aperture — is the foundation of Fourier optics (§2.9.3). The transform pair
used throughout is

F(f) = ∫ f(x) e^{−2πi fx} dx,   f(x) = ∫ F(f) e^{2πi fx} df,

with spatial frequency *f* measured in cycles per unit length; the angular
variable sin θ/λ is the spatial frequency conjugate to aperture coordinate *x*
(Level A; src: [D14-B53] Goodman, [D14-B31] Duffieux). A rectangular aperture of
width *a* transforms to a sinc function; a circular aperture transforms to the
Airy pattern of §4.6; an aberrated pupil multiplies the transform by the pupil
phase — which is why aberrations appear as convolutions (blurring) in the image
(§4.5.4).

### 4.5.3 The convolution theorem and image formation

The **convolution theorem** — FT{f * g} = F·G, where * denotes convolution —
gives the working equation of linear imaging: if an optical system has coherent
transfer function H(**f**) (the pupil function itself, §4.5.4), the image amplitude
spectrum is the object spectrum times H, and the image intensity is the squared
modulus — equivalently, the image is the object convolved with the system's
point-spread function (Level A; src: [D14-B53], [D14-B32] Hopkins). For
incoherent illumination the object and image intensities are related by the
**optical transfer function** OTF = autocorrelation of the pupil — a real-positive
at low frequencies, with modulus MTF the standard image-quality metric (§3.7,
§2.9.2) (Level A; src: [D14-B32], [D14-B53]). Convolution is also the propagation
law of §4.4.3: the Fresnel propagation integral is a convolution with a quadratic-
phase kernel, which is why FFT algorithms make propagation a two-FFT operation in
numerical practice (§4.10) (Level A; src: [D14-B53]).

### 4.5.4 The pupil function and transfer functions

The **pupil function** P(x, y) = A(x,y) e^{iφ(x,y)} encodes the aperture (A = 0 or 1
outside, amplitude transmission inside) and all aberrations (φ = wavefront phase
error). The **coherent transfer function** H_CTF = P (for a focal-plane-to-image-
plane system, with appropriate scaling); the **incoherent transfer function**
H_OTF = P ⋆ P* (autocorrelation). This is the complete linear description of a
shift-invariant imaging system in the paraxial, isoplanatic regime — the regime
where Fourier optics applies at all. Outside it (wide field, strong aberrations,
partial coherence coupling space and frequency), the system is not shift-invariant
and no single transfer function exists; one must return to the diffraction integral
(§4.7) or to full vector propagation (Part 10) (Level A; src: [D14-B53], [D14-B32],
[D14-B36] Condon 1946 — Condon's "immersion of the Fourier transform" made the
Fourier plane a physical, measurable plane inside the instrument).

### 4.5.5 Sampling and the FFT

The discrete Fourier transform (DFT) and its fast implementation (FFT) are the
computational backbone of numerical optics. The Nyquist criterion — sample spacing
Δx ≤ 1/(2 f_max) for bandwidth f_max — sets the grid requirements; aliasing (spatial
frequencies folding into the passband) is the failure mode. In propagation, the
angular-spectrum method samples the plane-wave spectrum; the Fresnel convolution
method samples the quadratic kernel; both require careful choice of grid size and
zero-padding to suppress wrap-around artifacts (Level B; src: [D14-B53] ch. on
numerical methods; [D14-B42] Computational Physics for general numerical practice).

## 4.6 Special functions: Bessel functions, the Airy pattern, sinc, Fresnel
## integrals, and Zernike polynomials

Diffraction integrals reduce to named functions whose zeros and asymptotics carry
the physics. We catalog those actually used in classical optics.

### 4.6.1 Bessel functions and the Airy pattern

The circular-aperture Fraunhofer diffraction integral in polar coordinates involves
the Bessel function of the first kind J_n(ρ): the on-axis amplitude is
2J₁(ρ)/ρ with ρ = π D sin θ/λ for aperture diameter D. The first zero of J₁ occurs
at ρ = 3.8317 (j_{1,1}), giving the first dark ring at

sin θ₁ = 1.22 λ/D,   θ ≁ 1.22 λ/D,

the coefficient behind the Rayleigh criterion (§2.8.5, §2.11.4). The Airy pattern
intensity I(θ) = I₀ [2J₁(ρ)/ρ]² has rings at successive zeros of J₁ — a function
theory fact that becomes an experimental observable: the ring radii are the
fingerprint of a circular aperture, used to diagnose aberrations, apodization, and
central obstruction (Level A; src: [D14-B45], [D14-B17] Airy 1835; [D14-B24]
Rayleigh 1879 for the resolution application). The asymptotic forms of J_n —
oscillatory ~ √(2/πρ) cos(ρ − nπ/2 − π/4) at large ρ — explain why the Airy rings
fade slowly and why apodized apertures trade ring suppression for resolution loss
(Level B; src: [D14-B45]).

### 4.6.2 The sinc function and slit diffraction

The one-dimensional rectangular aperture of width *a* transforms to
sinc(π a sin θ/λ) = sin(π a sin θ/λ)/(π a sin θ/λ), with zeros at sin θ = mλ/a —
the single-slit pattern, and the envelope of the double-slit fringes of §2.7.1.
The sinc function is the Fourier transform of a rectangle; its slow 1/f decay is
why hard apertures produce ringing (Gibbs-like) in images, and its square the
single-slit intensity envelope. Apodization — multiplying the aperture by a smooth
taper — trades resolution for sidelobe suppression, a design choice expressible
purely in Fourier language (Level A; src: [D14-B53], [D14-B45]).

### 4.6.3 Fresnel integrals and knife-edge diffraction

The Fresnel (near-field) diffraction integral with a straight edge reduces to the
Fresnel integrals

C(w) = ∫₀^w cos(πt²/2) dt,   S(w) = ∫₀^w sin(πt²/2) dt,

whose Cornu-spiral representation gives the classic knife-edge diffraction
profile: intensity rising smoothly from ~1/4 of the unobstructed value in the
geometric shadow to full illumination outside, with characteristic oscillations
near the geometric edge. The Fresnel integrals are the canonical "exact" solution
of a Fresnel-regime problem — no further approximation beyond the paraxial wave
equation itself (Level A; src: [D14-B45], [D14-B47] Lipson).

### 4.6.4 Gaussian functions and error functions

Gaussian beams (§4.4.3) and Gaussian-apodized apertures bring in the error function
erf and the Gaussian integral ∫ e^{−x²} dx = √π — itself the simplest Fresnel-type
integral. The Gaussian is special because it is its own Fourier transform (up to
scaling): a Gaussian aperture produces a Gaussian far field, which is why Gaussian
beams diffract self-similarly and why Gaussian illumination minimizes edge
artifacts in imaging and laser systems (Level B; src: [D14-B53], [D14-B46]).

### 4.6.5 Zernike polynomials (preview)

For wavefront analysis over a circular pupil, the complete orthonormal basis is the
Zernike polynomials Z_j^m(ρ, φ) — products of radial polynomials and azimuthal
harmonics, orthogonal on the unit disk. Noll's 1976 ordering convention assigns
the low-order modes (piston, tip/tilt, defocus, astigmatism, coma, spherical) their
standard indices used in every modern wavefront sensor and AO system (§2.9.5, §3.7;
full development in Parts 6 and 10) (Level A; src: [D14-B30] Zernike 1934,
[D14-B37] Noll 1976; [D14-B55] Mahajan, [D14-B58] Wyant & Creath).

## 4.7 Integral methods: the Huygens–Fresnel and Kirchhoff integrals, and
## stationary phase

### 4.7.1 The Huygens–Fresnel principle as an integral

Huygens' geometric construction (§2.5.1) becomes quantitative in the
**Huygens–Fresnel integral**: the field at observation point P is the coherent
superposition over a wavefront Σ of secondary wavelets,

U(P) = (1/iλ) ∫∫_Σ U(Q) [e^{ikr}/r] cos χ dS,

where *r* = |**r**_P − **r**_Q| is the distance from source point Q to P, χ is the
angle between the wavefront normal and the direction QP (the **obliquity factor**
cos χ suppresses backward wavelets — the formal fix for why Huygens' construction
predicts only forward propagation), and the 1/i supplies the π/2 phase advance
that makes the superposition reproduce propagation rather than standing-wave
formation. This formula, in Fresnel's hands (§2.7.2), unified interference and
diffraction: every diffraction pattern is an interference pattern of wavelets
(Level A; src: [D14-B15] Fresnel memoirs, [D14-B45] Born & Wolf ch. 3).

**FIGURE 4.7-1 — The Huygens–Fresnel integral.** Geometry of the diffraction
integral: a wavefront Σ (here a plane wave of amplitude U₀) illuminates an aperture;
each point Q of the aperture acts as a secondary source emitting a spherical
wavelet e^{ikr}/r toward the observation point P. The field at P is the phased
sum over all Q; the obliquity factor cos χ weights each contribution by the angle
between the wavefront normal at Q and the ray direction QP. In the Fraunhofer
limit (P effectively at infinity) the sum becomes a Fourier transform of the
aperture distribution (§4.5.2); in the Fresnel limit the quadratic phase terms
must be retained and the Cornu-spiral/Fresnel-integral solutions of §4.6.3
result (Level B; src: [D14-B45]).

### 4.7.2 The Kirchhoff diffraction integral

A more rigorous formulation is the **Kirchhoff integral**, obtained by applying
Green's theorem to the Helmholtz equation in the half-space beyond the aperture:

U(P) = (1/4π) ∫∫_Σ [ U ∂G/∂n − G ∂U/∂n ] dS,

with G = e^{ikr}/r the free-space Green's function. Kirchhoff's version implicitly
imposes boundary conditions (U and ∂U/∂n vanish on the opaque screen) that are
slightly inconsistent with the wave equation — the famous *Kirchhoff boundary
inconsistency* — and predicts a small backward-propagating wave. The
**Rayleigh–Sommerfeld** formulation resolves this by using only the first or
second term of the integrand, giving two complementary integrals (the "first" and
"second" Rayleigh–Sommerfeld solutions) that together satisfy the radiation
condition exactly; for most optical purposes the difference from Kirchhoff is
negligible except near grazing angles and at the aperture edge (Level A; src:
[D14-B45], [D14-B66]).

### 4.7.3 Stationary phase and the geometrical-optics limit

The diffraction integral is dominated by points where the phase *kr* is stationary
with respect to Q — the **method of stationary phase**. At a stationary point,
dφ/dQ = 0; geometrically this is precisely Fermat's condition that the optical
path be stationary along the ray. Evaluating the integral by Gaussian
approximation about stationary points yields the geometrical-optics field
amplitude with the correct 1/√(ray-tube area) spreading — and diverges at
**caustics**, where neighboring rays focus and the stationary-phase approximation
breaks down (Airy-pattern-scale oscillations replace the geometric singularity).
This is the rigorous statement of the claim that geometrical optics is the
λ → 0 limit of wave optics: rays are the stationary-phase trajectories, and the
eikonal equation of §4.4.2 is their Hamilton–Jacobi equation (Level A; src:
[D14-B45], [D14-B66]).

### 4.7.4 Fresnel versus Fraunhofer asymptotics

Expanding *r* = |**r**_P − **r**_Q| for distant P gives *r* ≈ *z* + (x_Q −
x_P)²/2z + … — the quadratic (Fresnel) term and the linear (Fraunhofer) term.
When the quadratic term's phase across the aperture is ≪ π — the far-field
condition z ≫ *a*²/λ, equivalently Fresnel number F ≪ 1 — the pattern is the
Fourier transform of §4.5.2. When it is comparable, the Fresnel integral must be
evaluated with the quadratic kernel — numerically a single FFT convolution
(§4.10). The boundary between regimes is gradual, quantified by F; there is no
sharp "Fraunhofer distance," only an asymptotic criterion whose error is order
F (Level A; src: [D14-B45], [D14-B53]).

## 4.8 Variational calculus: Fermat's principle derived

### 4.8.1 The principle stated precisely

Fermat's principle — light follows the path of stationary optical path length —
is often misquoted as "least time." The correct statement is **stationary**, not
minimal: the optical path ∫*n* ds is stationary (first variation zero) along the
true ray, but it need not be a minimum — there are configurations (e.g., certain
multipath and resonator geometries) where the physical path is a saddle of the
action. This distinction is not pedantry: it is the difference between
Fermat's principle and a minimization algorithm, and confusing them leads to
wrong predictions in graded-index and resonator problems (Level A; src:
[D14-B45], [D14-B7] Fermat Oeuvres; the "least time" phrasing is the historical
shorthand that survives in textbooks).

### 4.8.2 Euler–Lagrange derivation

Parameterize the ray by arc length *s* with position **r**(*s*); the optical path
is the functional *T* = ∫ *n*(**r**) ds = ∫ *n*(**r**) √(**ṙ**·**ṙ**) dλ for
parameter λ. The Lagrangian is *L* = *n*(**r**) |**ṙ**|. The Euler–Lagrange
equations ∂*L*/∂**r** − d/dλ(∂*L*/∂**ṙ**) = 0 give, after choosing λ = *s* and
using |d**r**/ds| = 1,

d/ds (n d**r**/ds) = ∇n,

the ray equation of §4.4.3 — derived here from the variational principle rather
than postulated. The same equation follows from the eikonal equation, confirming
the consistency of the wave-optics and variational formulations (Level A; src:
[D14-B45]).

### 4.8.3 Snell's law from Fermat's principle

For a planar interface between *n*₁ and *n*₂, the path consists of two straight
segments meeting at point *x* on the interface. The optical path is
*n*₁√(x² + h₁²) + *n*₂√((D−x)² + h₂²); stationarity ∂(*n*₁*l*₁ + *n*₂*l*₂)/∂*x* = 0
gives *n*₁ sin θ₁ = *n*₂ sin θ₂ — Snell's law, derived as a variational
consequence, not postulated. The same calculation applied to a spherical
refracting surface yields the paraxial imaging equation in one line. The
variational derivation is the reason Snell's law holds at *every* point of a
curved interface locally — Fermat's principle is local, and the interface law is
its distributional consequence (Level A; src: [D14-B7], [D14-B45]).

**WORKED EXAMPLE 4.8-1 — Snell refraction at an air–glass interface (real numbers).**
A ray in air (n₁ = 1.0003 at 589 nm, standard dry-air value) strikes a plane glass
surface (n₂ = 1.52, crown glass at 589 nm) at incidence θ₁ = 30.0°. Find the
refraction angle.

Apply n₁ sin θ₁ = n₂ sin θ₂:

sin θ₂ = (1.0003/1.52) sin 30.0° = (1.0003/1.52)(0.5000) = 0.3291.

θ₂ = arcsin(0.3291) = 19.20°.

Unit check: sines are dimensionless; n's are dimensionless ratios; θ's in degrees —
consistent. Interpretation: the ray bends toward the normal by Δθ = 30.0° −
19.2° = 10.8°, exactly the kinematic consequence of the wave slowing from *c*/1.0003
to *c*/1.52; Huygens' wavelet geometry (§2.5.1) produces the same number. At θ₁ =
90° the limiting angle would be arcsin(1.0003/1.52) = 41.3° — the critical angle
for glass→air reversed (Level A; src: [D14-B7], [D14-B45]; indices are standard
values at 589 nm per [D14-B79] BIPM for c; glass index per [D14-B69] generic crown
glass — treat n₂ = 1.52 as a representative value, Level C for any specific glass).

### 4.8.4 Fermat, Maupertuis, and the Hamilton–Jacobi connection

The optical action ∫n ds is mathematically identical to the Maupertuis action of
mechanics with mass ↔ index and time ↔ path length — the deepest of the
"optical-mechanical analogies." The eikonal equation |∇S| = n is the
Hamilton–Jacobi equation of this mechanics with S the characteristic function;
ray tracing is Hamiltonian dynamics in disguise. This correspondence is exact in
the paraxial/wave-optics domain and is the foundation of "optical mechanics"
methods — phase-space ray methods, Lie-algebraic optics — used in modern lens
design and accelerator physics (boundary: PHYS-D02 for Hamiltonian mechanics,
PHYS-D45 for beam optics) (Level B; src: [D14-B45], [D14-B49]).

## 4.9 Statistical and ensemble methods: partial coherence and radiometric
## throughput

### 4.9.1 Mutual coherence as an ensemble quantity

Real sources are extended and fluctuating; the field is a random process. The
mutual coherence Γ₁₂(**r**₁, **r**₂, τ) = ⟨**E***₁ **E**₂⟩ is an ensemble average
over source realizations (or equivalently a time average for ergodic fields).
The **van Cittert–Zernike theorem** states that for a quasi-monochromatic,
incoherent extended source, the mutual coherence across a distant wavefront is
the Fourier transform of the source intensity distribution:

γ₁₂(Δ**r**) ∝ ∫∫ I_source(**r**′) e^{ik(**r**′·Δ**r**)/z} d²**r**′.

This is the mathematical foundation of stellar interferometry: measuring fringe
visibility vs. baseline directly images the Fourier transform of the source —
Michelson's Betelgeuse measurement (§2.8.4) is its first triumph, and VLTI/EHT
aperture synthesis (§2.10.2) its modern industrial form (Level A; src:
[D14-B45], [D14-B39] Michelson & Pease 1921, [D14-B53]).

**WORKED EXAMPLE 4.9-1 — Coherence width of sunlight.** For a uniform circular
source of angular radius α, the van Cittert–Zernike theorem gives the degree of
spatial coherence γ(Δx) = 2J₁(π α Δx/λ)/(π α Δx/λ) — a jinc function (Airy form).
The first zero, π α Δx/λ = 3.8317, defines the transverse coherence width
Δx_c ≈ 1.22 λ/α. For sunlight: α_sun ≈ 0.53° = 9.25 × 10⁻³ rad (angular radius;
standard value), λ = 550 nm:

Δx_c = 1.22 (550 × 10⁻⁹ m)/(9.25 × 10⁻³) = 7.25 × 10⁻⁵ m ≈ 72 μm.

Unit check: [m]/[dimensionless rad] = m ✓. Interpretation: sunlight is spatially
coherent only over ~70 μm at 550 nm — which is why sunlight cannot produce clean
interference fringes unless first filtered through a pinhole of comparable size
or a narrow spectral band; this single number explains the entire experimental
apparatus of solar interferometry and why thermal sources need spatial filtering
before interferometry (Level A; src: [D14-B45], [D14-B46], [D14-B59]).

### 4.9.2 Radiometry as phase-space statistics

Radiometry (§3.10) is the statistical-mechanics counterpart of ray optics:
radiance L is conserved along rays because rays are Hamiltonian trajectories and
phase-space volume is conserved (Liouville). The ABCD matrices of §4.2.1 have
determinant 1 precisely because they preserve the symplectic area dy du — the
optical étendue G = AΩ is the phase-space volume, and its conservation is the
ray-optics statement of Liouville's theorem. This gives the fundamental theorem
of radiometry: *no passive optical system can increase the radiance of light* —
the brightness theorem that bounds concentrators, projection systems, and
solar collectors (Level A; src: [D14-B60] McCluney; [D14-B53]).

The statistical extension — partial coherence in imaging — couples the spatial
and spectral degrees of freedom: the generalized radiance (Wigner distribution of
the field) is conserved in the same sense, and the van Cittert–Zernike theorem is
its incoherent-source special case (Level B; src: [D14-B45], [D14-B60]). Blackbody
radiation — the universal spectrum of thermal equilibrium — is the boundary where
classical statistics meets quantum mechanics (§5.10, Level B pending Part 5;
Kirchhoff's laws cited via [D14-B40] Planck boundary and [D14-B60]).

## 4.10 Numerical methods: ray tracing, FFT propagation, and physical-optics
## codes

### 4.10.1 Sequential ray tracing

The workhorse of optical design is **sequential ray tracing**: trace a fan of
rays through the element sequence, refract/refract at each surface using exact
Snell (not the paraxial form), accumulate optical path length, and evaluate image
quality metrics (spot diagrams, wavefront error, MTF). The method is exact for
geometrical optics — no paraxial approximation — and is the basis of all modern
lens-design software (OSLO, Code V, Zemax class; Smith [D14-B49], Kidger
[D14-B51], Geary [D14-B50]). Its limits: rays are classical trajectories; it
cannot produce diffraction-limited spot sizes (gives geometric spots only),
cannot handle interference between coherent beams, and fails near caustics and
grazing incidence without special handling (Level A; src: [D14-B49]).

### 4.10.2 FFT-based wave propagation

For wave-optics simulation, the paraxial propagation of §4.4.3 is computed
exactly by the **angular spectrum method**: decompose the field into plane waves
via FFT, propagate each by its phase factor e^{ik_z z}, and inverse-transform.
Equivalently, the Fresnel convolution is computed as two FFTs with appropriate
zero-padding. Sampling requirements: the grid must resolve the finest spatial
frequency (aperture edges, aberration gradients) and the propagation distance
must satisfy the sampling theorem in both space and spatial frequency — the
classic aliasing/wrap-around pitfalls of FFT optics (Level B; src: [D14-B53]
ch. 4, [D14-B42]). Non-paraxial propagation requires the Rayleigh–Sommerfeld
integral evaluated directly or via the plane-wave spectrum without the paraxial
approximation — feasible but computationally heavier (boundary: high-NA vector
propagation → Part 10, [D14-B45]).

### 4.10.3 Physical-optics codes

For scattering and stray-light problems, **physical optics** (PO) codes model
surfaces as collections of Huygens sources radiating according to the incident
field — the Kirchhoff integral of §4.7.2 evaluated numerically — with physical
theory of diffraction (PTD) and uniform theory of diffraction (UTD) corrections
at edges and tips. PO is the standard tool for radar/antenna and stray-light
analysis; its accuracy is limited by the tangent-plane approximation and by
multiple-scattering neglect (Level B; src: [D14-B45], [D14-B66]; boundary:
scattering theory → PHYS-D12). Monte Carlo ray tracing extends radiometric
computation to nonimaging systems (light pipes, LED luminaires, daylighting) by
sampling rays from source to detector with statistical weighting — the
computational counterpart of the radiometric integrals of §4.9.2 (Level B; src:
[D14-B60]).

### 4.10.4 Verification and validation

All numerical optics rests on verification against analytical solutions (Airy
pattern, Gaussian beam propagation, grating efficiencies) and validation against
measurement — the general discipline of V&V belonging to PHYS-D42. The classical
optics-specific pitfall: a simulation can be numerically converged yet physically
wrong if the regime choice (paraxial vs exact, scalar vs vector, coherent vs
incoherent) is wrong — the mathematics is always correct; the model selection is
where errors enter (Level B; src: [D14-B42], [D14-B53]).

---

*End of Part 4. Installment 3 complete: Part 4 (§§4.1–4.10) now finished.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        14 — Classical Optics
CURRENT DOCUMENT ID:   PHYS-D14
CURRENT PART:          4 (just completed)
CURRENT CHAPTER:       Part 4 complete; Parts 1–4 complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.7; Part 2 §§2.1–2.11 (complete);
                       Part 3 §§3.1–3.12 (complete); Part 4 §§4.1–4.10 (complete)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.1–5.12 (Laws, Principles & Equations);
                       Parts 6–15 per TOC_AND_ALLOCATION.md
APPROXIMATE WORD COUNT: see wc -w; cumulative tracked in 00_metadata.json
SOURCES CONSULTED:     BIBLIOGRAPHY keys used in this installment:
                       D14-B7, B15–B17, B24, B28–B30, B32–B37, B39, B40, B42,
                       B44–B47, B49–B51, B52–B53, B55, B58–B60, B63–B64, B66–B67,
                       B69, B73, B79; Kirchhoff radiation laws and Biot optical
                       activity remain cited via textbooks/histories only (no
                       Tier-1 key) — convention continued per Inst-02 record
EQUATIONS DOCUMENTED:  paraxial approximations sin θ≈tan θ≈θ; vergence L=n/l;
                       ray vector (y,u=nθ); ABCD matrices T(L,n), refraction
                       Φ=(n₂−n₁)/R, thin lens F=1/f; det M = 1 (symplectic);
                       Jones 2×2 and Mueller 4×4 calculus; phasor convention
                       e^{−iωt}; mutual coherence Γ₁₂(τ), degree of coherence
                       γ; Wiener–Khinchin theorem; wave equation ∇²E−(n²/c²)∂²E/
                       ∂t²=0; Helmholtz ∇²E+k²E=0 with k=nω/c; dispersion
                       relation k²=n²ω²/c²; v_g=dω/dk=c/n_g;
                       n_g=n−λ dn/dλ; eikonal |∇S|²=n²; ray equation
                       d/ds(n dr/ds)=∇n; paraxial wave equation
                       ∂²u/∂x²+∂²u/∂y²+2ik∂u/∂z=0; SVEA; Fresnel number
                       F=a²/(λz); Fourier transform pair; grating equation
                       d(sin θ_m−sin θ_i)=mλ; convolution theorem; CTF=pupil,
                       OTF=pupil autocorrelation; Airy pattern 2J₁(ρ)/ρ,
                       first zero 3.8317 → θ₁=1.22λ/D; sinc and single-slit
                       zeros; Fresnel integrals C(w),S(w); Huygens–Fresnel
                       integral with obliquity factor; Kirchhoff integral and
                       Rayleigh–Sommerfeld refinement; stationary-phase
                       connection to geometrical optics; Fermat principle as
                       stationary (not minimal) action; Euler–Lagrange → ray
                       equation; Snell's law from Fermat (worked); van
                       Cittert–Zernike theorem γ(Δx)=2J₁(π α Δx/λ)/(πα Δx/λ);
                       étendue conservation = Liouville/ABCD det=1; angular
                       spectrum and Fresnel FFT propagation; PO/PTD/UTD codes
IMPORTANT CONCEPTS ESTABLISHED: paraxial regime and sign conventions;
                       Cartesian vs real-is-positive; reduced angle u=nθ;
                       symplectic ray matrices and imaging condition B=0;
                       vergence form of imaging; Jones/Mueller/Stokes algebra;
                       phasor convention and analytic signal; coherence as
                       correlation (Wiener–Khinchin); Helmholtz equation as
                       master PDE; eikonal as Hamilton–Jacobi; ray equation;
                       SVEA and paraxial wave equation; Fresnel number regimes;
                       separable solutions (plane/Bessel/spherical Hankel);
                       Fourier optics (grating as Fourier series, Fraunhofer as
                       FT, OTF/CTF, convolution imaging); special functions
                       (J_n/Airy, sinc, Fresnel integrals, Gaussian/Zernike);
                       Huygens–Fresnel integral + obliquity factor; Kirchhoff
                       integral and its boundary inconsistency;
                       Rayleigh–Sommerfeld; stationary phase → geometrical
                       optics and caustics; Fermat stationary (not minimal)
                       action; optical-mechanical analogy; partial coherence
                       statistics; radiometric throughput/Liouville; numerical
                       optics (sequential ray trace, angular spectrum, PO codes)
CROSS-REFERENCES CREATED: D02/D03 (Hamilton–Jacobi, PDE theory); D11/D12
                       (Maxwell boundary conditions, scattering/PO boundary);
                       D15/D20/D24 (Gaussian beams, quantum optics boundary);
                       D31 (stellar interferometry science); D42 (V&V,
                       numerical methods); D44 (photon counting boundary);
                       D45 (beam optics analogies)
UNRESOLVED RESEARCH QUESTIONS: precise limits of paraxial wave equation for
                       high-NA microscope objectives (Level B — vector
                       corrections in Part 10); van Cittert–Zernike validity
                       for nonuniform source spectra (Level B); accuracy of PO
                       codes near edges/grazing incidence (Level C — PTD/UTD
                       corrections mitigate but do not eliminate)
KNOWN ERRORS REQUIRING REVIEW: none flagged; Airy coefficient 1.22 and first
                       Bessel zero 3.8317 are standard values [D14-B17,B24];
                       worked examples use standard indices (air 1.0003, crown
                       glass 1.52 at 589 nm) flagged Level C for specific
                       materials; coherence-width example uses solar angular
                       radius 0.53° (standard)
EXACT NEXT GENERATION TASK: Write PHYS-D14-Inst-04.md — Part 5 complete
                       (Laws, Principles & Equations §§5.1–5.12): Fermat's
                       principle & Snell's law derivation; law of reflection;
                       Fresnel equations (s/p coefficients, Brewster angle,
                       TIR & critical angle, phase changes); paraxial imaging
                       (thin-lens, lensmaker's, vergence, Newtonian form);
                       mirror equations & cardinal points; Huygens–Fresnel
                       principle & interference condition; diffraction
                       integral, Fraunhofer/Fresnel regimes, Airy pattern &
                       Rayleigh criterion; grating equation, Abbe sine
                       condition, resolution limits; polarization laws (Malus,
                       Brewster, Fresnel as polarization transformers);
                       radiometric laws (inverse-square, Lambert cosine,
                       radiance conservation); Kirchhoff radiation laws &
                       blackbody spectrum (phenomenological; Planck boundary);
                       wave equation in media, dispersion relation, group
                       velocity; equation catalog table with symbols/units/
                       validity flags.
```

---

*End of Installment 3. Cumulative status: Parts 1–4 complete (4 of 15 parts);
~22,000 words of 75,000 target (~29%).*
