---
title: "PHYSICS DOMAIN 14 — CLASSICAL OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/installments/PHYS-D14-Inst-04.md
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
actual_word_count: "8,963 (this installment; cumulative updated in metadata)"
completion_status: "IN PROGRESS — Installment 4 of 10 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Installments 1–3 assumed: Maxwell's equations as stated results"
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
ACTUAL WORD COUNT:      8,963 (this installment; cumulative updated in metadata)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 10 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 1–3 assumed: Maxwell's equations as stated results
                        (PHYS-D11), the Helmholtz/eikonal/ray/paraxial-wave equations
                        (Part 4), ABCD ray matrices, Jones/Mueller calculus, Fourier
                        optics at tool level, mutual coherence functions, radiometric
                        quantities. Nothing here exceeds that.
PRIMARY SUBJECTS:       The governing laws and equations of classical optics:
                        Fermat's principle, Snell's and reflection laws, Fresnel
                        equations and polarization laws, paraxial imaging equations,
                        mirror/cardinal-point formalism, interference and diffraction
                        laws, grating and resolution equations, radiometric laws,
                        Kirchhoff radiation laws, and the dispersive wave equation
RELATED DOMAINS:        PHYS-D02, PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D11, PHYS-D12,
                        PHYS-D15, PHYS-D20, PHYS-D24, PHYS-D31, PHYS-D35, PHYS-D37,
                        PHYS-D40, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Algebra and trigonometry of ray paths; variational
                        calculus at Euler–Lagrange level; complex amplitude arithmetic;
                        boundary-value problems of the scalar wave equation; paraxial
                        matrix algebra; Fourier/spatial-frequency reasoning;
                        statistical optics concepts already established in Part 4
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Euclid *Optics*; Hero; Ptolemy; Alhazen; Kepler 1604;
                        Descartes 1637; Snell ~1621; Fermat Oeuvres; Grimaldi 1665;
                        Newton 1704; Huygens 1690; Malus 1809; Brewster 1833;
                        Fresnel memoirs 1815–1827; Fraunhofer 1821–23; Airy 1835;
                        Rayleigh 1879; Sparrow 1916; Abbe 1873; Fabry–Pérot 1899;
                        Stokes 1852/1862; Michelson & Pease 1921
SECONDARY SOURCES:      Born & Wolf; Hecht; Pedrotti; Goodman; Saleh & Teich; Lipson;
                        Smith; Mahajan; Wyant & Creath; Hariharan; Snyder & Love;
                        Greivenkamp; Kidger; McCluney; Goldstein; Chipman; Jackson ch. 10
KNOWN LIMITATIONS:      Part 5 now complete; Parts 6–15 pending; Fresnel equations are
                        presented in the scalar, isotropic, nonmagnetic regime —
                        anisotropic and chiral media deferred to Parts 6/10;
                        Kirchhoff radiation laws and Biot optical activity cited via
                        textbooks/histories only (no Tier-1 key) — convention continued
                        per Inst-02/03 records
NEXT INSTALLMENT:       PHYS-D14-Inst-05.md (Part 6 — Theoretical Frameworks & Models)
```

**Installment:** 04 · **Parts covered:** Part 5 — Fundamental Laws, Principles &
Equations (§§5.1–5.12) · **Evidence classification:** Level A–E tags applied inline
per STANDARDS_ADDENDUM S2; citations restricted to keys in `plan/BIBLIOGRAPHY.md`.

**Scope note.** Part 4 supplied the mathematics; Part 5 supplies the *laws* — the
finite set of statements from which classical optics is actually computed. Each
section follows the directive template: statement, symbols and units, physical
meaning, assumptions, domain of validity, limiting cases, and at least one
application, with derivations shown where they carry content. Where a result was
already derived in Part 4 (§4.8.3 Fermat→Snell; §4.7 diffraction integrals), this
part records it as a *law* — with its assumptions made explicit — rather than
repeating the derivation. Kirchhoff's radiation laws and Biot's optical activity
remain cited via textbook and history keys only, per the convention recorded in the
Inst-03 continuity record; they are flagged Level B accordingly.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

## 5.1 Fermat's principle, the law of reflection, and Snell's law of refraction

### 5.1.1 Fermat's principle as a stationarity law

**Statement.** The path followed by light between two points in a medium of
refractive index *n*(**r**) is the path for which the optical path length

T = ∫ n(**r**) ds

is **stationary** under first-order variations of the path that keep the endpoints
fixed (Level A; src: [D14-B7] Fermat Oeuvres; derivation in §4.8). The word
"stationary" — not "minimum" — is essential: *T* is a saddle in general, and in
resonator or multipath geometries the physical path may be a maximum or saddle of
the action; Fermat's principle is therefore a variational law in the sense of
Hamilton's principle, not an optimization. The domain of validity is precisely the
eikonal regime of §4.4.2: *n* must vary slowly on the scale of λ and every
curvature radius of ray or wavefront must exceed λ by a wide margin (typically
R/λ ≳ 10²). Outside this regime the ray picture itself fails and the principle
has no referent — diffraction is not a violation of Fermat's principle but a
regime where rays do not exist (Level A; src: [D14-B45]).

The first variation δ*T* = ∫ δn ds + ∫ n δ(ds) vanishes identically for straight
segments in homogeneous media; the variational content appears only at
**interfaces** and in **graded-index regions**, where the Euler–Lagrange equation
of §4.8.2 yields the ray equation d/ds(n d**r**/ds) = ∇n. Fermat's principle is
therefore the single axiom from which *all* of geometrical optics — reflection,
refraction, imaging, fiber guidance — is derived. This is its status as a *law*:
it is not an empirical regularity but the short-wavelength limit of the wave
equation, proven by stationary phase in §4.7.3 (Level A; src: [D14-B45], [D14-B7]).

### 5.1.2 The law of reflection

**Statement.** At a reflecting interface, the angle of incidence equals the angle
of reflection, measured from the surface normal:

θ_i = θ_r,   with incident and reflected rays and the normal coplanar.

**Derivation sketch.** Apply Fermat's principle to a broken path with vertex *x*
on a plane mirror: *T* = *n*(*l*₁ + *l*₂) with both media the same index. Stationarity
∂(*l*₁ + *l*₂)/∂*x* = 0 gives sin θ_i = sin θ_r; the physical (forward-propagating)
root is θ_i = θ_r. The same calculation on a spherical mirror gives the mirror
equation of §5.4 (Level A; src: [D14-B7], [D14-B45]). The law is exact within
geometrical optics; wave-optically it is the boundary condition that the
tangential component of **k** is conserved at the interface (§4.7.2,
[PHYS-D11] boundary). A consequence worth stating as part of the law: the
**plane of incidence** (the plane containing incident ray, reflected ray, and
normal) is preserved — there is no out-of-plane component generated at a planar
interface; departures require anisotropy or roughness (Level A; src: [D14-B45]).

### 5.1.3 Snell's law of refraction

**Statement.** At a smooth interface between media of indices *n*₁ and *n*₂:

n₁ sin θ₁ = n₂ sin θ₂,

where θ₁, θ₂ are measured from the interface normal (Level A; src: [D14-B5]
Descartes 1637 for the Cartesian statement; [D14-B6] Snell ~1621 for the sine law
itself; variational derivation §4.8.3). Symbols: *n* dimensionless (ratio of phase
velocity in vacuum to medium, *n* = *c*/v_p); θ in radians or degrees — the law is
trigonometric and unit-independent. Assumptions: planar or locally smooth
interface (radius of curvature ≫ λ), isotropic linear media, scalar field. The law
is *local*: it applies pointwise on curved interfaces, which is why a single
Snell statement generates the entire refraction behavior of lenses and prisms
(Level A; src: [D14-B45]).

**Limiting cases.** (i) *n*₁ = *n*₂: θ₁ = θ₂ — no bending, the trivial check.
(ii) Normal incidence θ₁ = 0: θ₂ = 0 — no bending at any index contrast.
(iii) Grazing incidence θ₁ → 90°: sin θ₂ → *n*₁/*n*₂; if *n*₂ > *n*₁ the ray bends
toward the normal but cannot exceed arcsin(*n*₁/*n*₂). (iv) *n*₂ < *n*₁ and
sin θ₁ > *n*₂/*n*₁: no real solution — **total internal reflection**, whose
critical angle is derived in §5.2.4. The wave-optical origin of all four cases is
the conservation of tangential wavevector *k*_{t} = *k*₀*n* sin θ at the
interface — Snell's law is the ray form of phase matching (Level A; src:
[D14-B45], [D14-B67] Jackson ch. 10 boundary).

**Physical meaning.** Snell's law is the statement that the wave's phase fronts
must match along the interface: the tangential component of the wavevector is
continuous, so the *direction* changes but the *spatial frequency along the
surface* does not. The ray bends because the phase velocity changed; nothing else
happened. This is why dispersion (n depending on λ) refracts different colors
differently — the §7.1 phenomenon of prismatic dispersion is Snell's law applied
with *n*(λ) (§3.4) (Level A; src: [D14-B45], [D14-B5]).

### 5.1.4 Historical status and the corpuscular shadow

Newton's corpuscular theory ([D14-B9] Opticks 1704) derived an *incorrect*
refraction law — predicting the ray bends toward the *lower*-index medium on
entering it in some configurations — yet fit the available data because pre-1800
measurements could not discriminate the sine law from alternatives at the
precision available; Ptolemy's tables ([D14-B2]) record systematic deviations
from any simple law, correctly interpreted only after Snell. The wave derivation
of Snell's law — first by Huygens' wavelets ([D14-B10], §2.5.1) and later by
Fermat — is one of the cleanest cases in physics of a *qualitative* theory
settling a *quantitative* dispute that experiments alone could not (Level B;
src: [D14-B82] Sabra; [D14-B84] Cantor). We record this because it calibrates how
the laws of Part 5 are to be read: they are not curve-fits to data but necessary
consequences of a deeper principle, and their experimental confirmation is
redundant with the principle's.

## 5.2 The Fresnel equations: reflection and transmission at an interface

### 5.2.1 Statement and decomposition into polarizations

**Statement.** When a plane monochromatic wave of amplitude *E*₀ impinges on a
planar interface between isotropic media *n*₁ → *n*₂ at angle θ₁, the reflected
and transmitted amplitudes are

r_s = (n₁ cos θ₁ − n₂ cos θ₂)/(n₁ cos θ₁ + n₂ cos θ₂),

t_s = 2 n₁ cos θ₁/(n₁ cos θ₁ + n₂ cos θ₂),

r_p = (n₂ cos θ₁ − n₁ cos θ₂)/(n₂ cos θ₁ + n₁ cos θ₂),

t_p = 2 n₁ cos θ₁/(n₂ cos θ₁ + n₁ cos θ₂),

where the subscripts *s* (senkrecht, perpendicular) and *p* (parallel) denote the
two orthogonal polarization eigenstates — *s* polarized has **E** perpendicular
to the plane of incidence, *p* polarized parallel to it. These are the **amplitude
(Fresnel) coefficients**: the actual reflected/transmitted field amplitudes are
*r*_s,p *E*₀ and *t*_s,p *E*₀. Power coefficients are *R* = |*r*|², *T* =
(*n*₂ cos θ₂/*n*₁ cos θ₁)|*t*|², with *R* + *T* = 1 at every angle (energy
conservation; Level A; src: [D14-B15] Fresnel memoirs; [D14-B45] Born & Wolf
ch. 1; [D14-B67] Jackson ch. 7 for the EM derivation).

### 5.2.2 Sign conventions and phase changes

The signs of *r*_s and *r*_p encode π phase shifts and are the most error-prone
part of the formalism. With the convention that positive amplitude means the
field direction defined by a right-handed basis tied to propagation, *r*_s < 0
for reflection from lower to higher index at all angles below the critical angle
— a **π phase reversal** — while *r*_p changes sign at the Brewster angle
(§5.2.3), passing through zero. The transmitted coefficients are positive at
normal incidence in this convention. Because *p*-polarized reflection has no
phase reversal at normal incidence while *s* does, a linearly polarized beam at
45° reflected at near-normal incidence emerges with a phase difference between
its *s* and *p* components — the physical origin of the phase changes measured
in ellipsometry and exploited in Fresnel rhombs (§4.2.2, Part 10)
(Level B; src: [D14-B63], [D14-B64]). These signs are not arbitrary: they are
the boundary-condition output of Maxwell's equations, and their correctness is
verified by the requirement *R*_s + *T*_s = *R*_p + *T*_p = 1 and by interference
experiments that measure the relative phase directly (Level A; src: [D14-B45]).

**FIGURE 5.2-1 — Fresnel coefficients versus incidence angle.** Reflectance
*R*_s(θ₁) and *R*_p(θ₁) for reflection at an air–glass interface (*n*₁ = 1.00,
*n*₂ = 1.52) from θ₁ = 0 to 90°. Both curves start at *R* ≈ 0.043 at normal
incidence (equal there, as required by the boundary conditions); with increasing
angle *R*_s exceeds *R*_p, *R*_p falls to zero at the Brewster
angle θ_B = arctan(*n*₂/*n*₁) ≈ 56.7° (for this pair), then rises steeply to
unity at grazing incidence; *R*_s rises monotonically to unity. The asymmetry
between *s* and *p* curves is the entire physical content of polarization by
reflection (§5.8.3). Since incidence is from the low-index (air) side here, no
critical angle appears in this figure; for the reverse direction (glass→air)
both curves would terminate at θ_c = arcsin(1.00/1.52) ≈ 41.1° with *R* = 1
beyond it. Curves computed from the formulas of
§5.2.1; the *n*₂ = 1.52 value is a representative crown-glass index at 589 nm
(Level C for any specific glass; coefficients themselves Level A; src:
[D14-B45], [D14-B63]).

### 5.2.3 Brewster's angle

**Statement.** At the Brewster (polarizing) angle θ_B defined by

tan θ_B = n₂/n₁,

the *p*-polarized reflectance vanishes: *r*_p = 0, *R*_p = 0 (Level A; src:
[D14-B15] Fresnel; [D14-B14] Brewster 1833 for the empirical law; [D14-B13]
Malus 1809 for the polarization context). At this angle the reflected light is
purely *s*-polarized — the basis of Brewster windows, polarizing plates, and
ellipsometric null measurements. Setting the numerator of *r*_p to zero,
n₂ cos θ₁ = n₁ cos θ₂, and combining with Snell's law yields tan θ₁ = n₂/n₁
immediately — the Brewster condition is the angle at which the reflected and
transmitted rays would be at 90° to each other, a geometric restatement of the
same boundary condition (Level A; src: [D14-B45]).

At θ_B the transmitted wave is purely *p*-polarized and carries *all* the
incident *p* power; the reflected wave is purely *s*. For incidence from air
(*n*₁ ≈ 1) onto glass *n*₂ = 1.5, θ_B = arctan(1.5) ≈ 56.3° — the value quoted
throughout this treatise as the canonical example (Level C: depends on the
specific glass; the formula is Level A). Note the directional asymmetry:
reflection from glass back into air has tan θ_B = 1/1.5 → θ_B ≈ 33.7°, and
Brewster's angle is always measured in the incident medium (Level A;
src: [D14-B45]).

### 5.2.4 Total internal reflection and the critical angle

**Statement.** For propagation from higher to lower index (*n*₁ > *n*₂), when

sin θ₁ > n₂/n₁,

i.e., for θ₁ > θ_c = arcsin(n₂/n₁), no propagating transmitted wave exists:
the transmittance is zero and *all* incident power is reflected — **total
internal reflection** (TIR). At the critical angle θ₂ = 90°: the transmitted
wave grazes the interface (Level A; src: [D14-B45], [D14-B10] Huygens).

**The evanescent wave.** The Fresnel formulas do not end at θ_c; analytic
continuation gives complex transmission coefficients, since Snell's law now
yields sin θ₂ = (*n*₁/*n*₂) sin θ₁ > 1 and hence
cos θ₂ = *i*√((*n*₁/*n*₂)² sin²θ₁ − 1) — a transmitted field decaying
exponentially as e^{−κz} normal to the interface
with κ = k₀√(*n*₁² sin²θ₁ − *n*₂²). This **evanescent wave** carries no net power
normal to the interface but stores reactive energy; it is the physical basis of
 frustrated total internal reflection, surface plasmon excitation (boundary
→ D26/D36), and near-field optics (Level A; src: [D14-B45], [D14-B67]). The
phase of *r*_s,p under TIR is no longer restricted to 0 or π — both coefficients
acquire angle-dependent phases, which is why TIR phase shifts power the
total-internal-reflection prism retarders of laser cavities and the Fresnel
rhomb of §5.2.2 (Level B; src: [D14-B63], [D14-B64]).

**Applications.** TIR is the guiding mechanism of step-index optical fiber
(core *n*_core > cladding *n*_clad; acceptance half-angle set by
NA = √(*n*_core² − *n*_clad²)) and the light-pipe principle of §7.7; its
critical-angle formula also sets the field of view of underwater viewing and
the sparkle of diamond (high *n* ≈ 2.4 → θ_c ≈ 24.4°). Numerical example:
for *n*₁ = 1.46 silica core, *n*₂ = 1.44 cladding, θ_c = arcsin(1.44/1.46) ≈
80.5° measured from the normal inside the core — equivalently ~9.5° from the
tangent, the basis of fiber guidance (Level C: indices representative of
doped silica; formula Level A; src: [D14-B69] Keiser; [D14-B45]).

### 5.2.5 Domain of validity of the Fresnel equations

The Fresnel coefficients assume: scalar field (one polarization at a time),
isotropic nonmagnetic media (*μ* = *μ*₀), planar interface, specular (smooth on
the scale of λ) surface, and incoherent superposition of the two polarization
eigenstates. They fail — or require vectorial generalization — for anisotropic
crystals (birefringence, Part 6/10), chiral media (optical activity, §3.9),
magnetic media at optical frequencies, rough surfaces (scatter instead of
specular coefficients; → Rayleigh/Mie theory boundary), and absorbing media
(complex *n*; the formulas continue analytically with |*r*|² + *T* ≠ 1 because
energy is absorbed — the proper statement is *R* + *T* + *A* = 1 with *A* the
absorptance, Level A; src: [D14-B45], [D14-B67]).

## 5.3 Paraxial imaging: the thin-lens equation, lensmaker's formula, and
## vergence

### 5.3.1 The thin-lens equation

**Statement.** For a thin lens of focal length *f* in air, object distance *s*
and image distance *s*′ measured from the lens:

1/s + 1/s′ = 1/f,   m = −s′/s,

with the Cartesian sign convention of §4.1.1 (*s*, *s*′ > 0 for real object/image
to the left/right respectively; *f* > 0 for converging). Symbols: distances in
meters (or any consistent length unit); *m* dimensionless, negative for inverted
images (Level A; src: [D14-B44] Pedrotti; [D14-B52] Greivenkamp; derivation as
the *B* = 0 condition of §4.2.1 — worked example 4.2-1).

**Assumptions and limits.** The equation is exact only in the paraxial
approximation: all ray angles ≪ 1 rad, object and image near the axis, lens thin
compared with its focal length, and monochromatic light (chromatic aberration
means *f* is really *f*(λ); the equation is then applied per wavelength).
Violations are not errors but the Seidel aberrations of Part 10 — spherical
aberration is precisely the failure of 1/*s* + 1/*s*′ = 1/*f* for marginal rays
(Level A; src: [D14-B49], [D14-B55]).

### 5.3.2 The lensmaker's (thick-lens) equation

**Statement.** For a lens of index *n* (relative to surrounding medium *n*₀)
with surface radii *R*₁, *R*₂ and center thickness *d*, the effective focal
length is

1/f = (n/n₀ − 1)[1/R₁ − 1/R₂ + (n/n₀ − 1)d/(n R₁ R₂)]·(n₀/n) —

more transparently written in the standard form for a lens in air
(*n*₀ = 1):

1/f = (n − 1)[1/R₁ − 1/R₂ + (n − 1)d/(n R₁ R₂)],

where *R* > 0 for a surface convex toward the incident light (center of
curvature to the right of the vertex). The thin-lens limit d → 0 recovers
1/f = (n−1)(1/R₁ − 1/R₂) (Level A; src: [D14-B44], [D14-B52]). This equation is
the paraxial imaging law at the level of *element design*: every lens prescription
begins by choosing *R*₁, *R*₂, *n*, *d* to hit a target *f*, and its systematic
use is why optical glass catalogs specify radius pairs rather than focal lengths
(Level A; src: [D14-B49], [D14-B51]).

**Worked values.** A biconvex crown-glass lens (*n* = 1.52 at 589 nm —
representative value, Level C for specific glass) with *R*₁ = +100 mm,
*R*₂ = −100 mm, *d* = 5 mm: 1/f = 0.52[1/0.100 − 1/(−0.100) + 0.52·0.005/(1.52·0.1·(−0.1))]
= 0.52[10 + 10 − 0.171] ≈ 10.31 m⁻¹ → *f* ≈ 97.0 mm. The thickness term
corrects the thin-lens estimate (1/[*f*] = 0.52·20 = 10.4 → *f* = 96.2 mm) by
~0.9% — small for a fast lens but the correction grows as *d*/*f* and matters
in cemented doublets (Level B; arithmetic per §4.1–4.2 tools; src: [D14-B52]).

### 5.3.3 Vergence form and the Newtonian imaging equation

The vergence formulation of §4.1.3 packages imaging as linear addition of power:
for a thin element of power *F* = 1/f in air,

L′ = L + F,   L = n/s, L′ = n′/s′,

which extends verbatim to systems of separated elements by propagating vergence
through the ABCD matrix (the "*y-u*" vergence ray trace). The **Newtonian form**
of the imaging condition — with *x* the object distance measured from the front
focal point and *x*′ the image distance from the rear focal point — is

x x′ = f²,   m = −f/x = −x′/f,

which makes the focal points' conjugate symmetry manifest: an object at the front
focus images at infinity; an object at infinity images at the rear focus; the
Newtonian form is the natural language of telescope objective analysis because
it is centered on the pupils rather than the lens (Level A; src: [D14-B52],
[D14-B49]). Both forms are paraxial statements of the same matrix condition
*B* = 0 (§4.2.1); the choice between them is convenience, not physics.

### 5.3.4 Cardinal points and the stop/pupil formalism (statement)

Any centered optical system is completely specified, paraxially, by its six
**cardinal points**: two focal points (*F*, *F*′), two principal points (*H*,
*H*′), and two nodal points (*N*, *N*′ — coincident with principal points in
air). The front and rear **focal lengths** *f*, *f*′, the **effective focal
length**, and the positions of *H*, *H*′ encode all first-order imaging
properties; principal planes are the planes from which object/image distances
are measured in the thick-lens equations, which is why a thick lens's focal
length and its vertex-to-focus distance differ (Level A; src: [D14-B52],
[D14-B49]). The **aperture stop** is the element limiting the axial beam; its
image in object space is the **entrance pupil**, in image space the **exit
pupil**; the field stop defines the field of view. These definitions convert
the vague idea of "the lens opening" into measurable planes used for
vignetting, aberration budgets, and throughput calculations (étendue = pupil
area × image-space solid angle, §4.9.2) (Level A; src: [D14-B52], [D14-B60]).

## 5.4 Mirror equations and the cardinal points of reflecting systems

### 5.4.1 The mirror equation

**Statement.** For a spherical mirror of radius *R* (concave positive by the
convention of §4.1.1), object distance *s* and image distance *s*′:

1/s + 1/s′ = 2/R = 1/f_m,   f_m = R/2,

with the sign convention that real objects and real images are on the same side
of a concave mirror (the reflecting-side convention; the Cartesian convention
of §4.1.1 applied to reflection flips the image-space direction, so mirror
formulas are quoted in the "real-is-positive-on-the-reflecting-side" form —
recorded here to prevent sign confusion; Level A; src: [D14-B44], [D14-B52]).

The derivation is the §5.1.2 law of reflection applied to a spherical surface:
each surface element obeys θ_i = θ_r locally, and the envelope of reflected rays
converges to the image point; paraxially the mirror behaves as a lens of power
*F* = 2*n*/R (in air) — twice the refracting power of a single spherical surface
of the same radius, which is why telescope primaries are mirrors (Level A;
src: [D14-B45], [D14-B52]).

### 5.4.2 Cardinal points of mirrors and catoptric systems

A mirror's cardinal points coincide with its vertex region: the focal points lie
at *f_m* = *R*/2 in front of (concave) or behind (convex, *R* < 0) the mirror,
and the principal plane is the tangent plane at the vertex for a single mirror.
For multi-mirror systems — the Cassegrain, Ritchey–Chrétien, and Gregorian
topologies of §9.1 — the same six-cardinal-point formalism applies, computed
from the ABCD matrices of §4.2.1 with reflection matrices (sign flips on angle
after each reflection). The power of the formalism: a two-mirror telescope is
reduced to an equivalent thick lens, and its imaging, aberration reference
spheres, and pupil geometry all follow from the equivalent cardinal points
(Level A; src: [D14-B49], [D14-B51]; telescope applications → Part 9).

**Worked example 5.4-1 — Concave-mirror imaging.** A spherical concave mirror,
*R* = 2.00 m (*f_m* = 1.00 m), forms an image of an object at *s* = 3.00 m
(object distance measured from the vertex, positive). Then
1/*s*′ = 2/*R* − 1/*s* = 1/1.00 − 1/3.00 = 1 − 0.3333 = 0.6667 m⁻¹ →
*s*′ = 1.50 m — a real, inverted image 1.50 m in front of the mirror, with
magnification *m* = −*s*′/*s* = −0.500. Unit check: all distances in m; 2/*R*
and 1/*s* in m⁻¹; *s*′ in m ✓. Interpretation: object beyond the center of
curvature (2 m) images between *f* and *C*, demagnified — the standard
Newtonian-telescope geometry (§9.1) (Level A; src: [D14-B44]).

## 5.5 Huygens–Fresnel principle, superposition, and the interference condition

### 5.5.1 The principle as a law of wave propagation

**Statement.** Every point of a wavefront acts as a source of secondary
wavelets; the field at any subsequent point is the superposition of these
wavelets with appropriate phase and amplitude (the obliquity factor suppressing
backward propagation, §4.7.1). Huygens proposed the construction geometrically
in 1690 ([D14-B10]); Fresnel made it quantitative with the 1/(*iλ*) weighting
and the obliquity factor in 1816–1819 ([D14-B15]); Kirchhoff gave it integral
form in 1882 (boundary via §4.7.2). As a *law* its content is twofold: (i) a
propagating wave is completely determined by its values on any surface it
crosses — the **boundary-value** character of the wave equation; and (ii)
propagation is linear superposition of spherical wavelets — the statement that
makes interference possible at all (Level A; src: [D14-B10], [D14-B15],
[D14-B45]).

### 5.5.2 Superposition principle

**Statement.** In a linear medium, the total field of overlapping waves is the
vector sum of the individual fields: **E**_tot = Σ **E**_j, and the observable
intensity is *I* ∝ ⟨|**E**_tot|²⟩ — which contains cross-terms 2Re⟨**E**_i·**E**_j*⟩
that produce interference. Linearity holds for fields weak enough that the
medium response is field-independent; it fails at high intensities (nonlinear
optics → D15) and for partially coherent fields only in the ensemble-averaged
sense of §4.3.3 (Level A; src: [D14-B45], [D14-B46]). The superposition
principle is what converts "waves" into observable fringes: two beams of equal
intensity *I*₀ produce *I* = 2*I*₀(1 + cos δ) ranging from 0 to 4*I*₀ — the
factor-of-two excess over the sum of intensities is the interference term, and
its vanishing upon averaging over uncorrelated phases is the content of the
van Cittert–Zernike theorem (§4.9.1) (Level A; src: [D14-B45]).

### 5.5.3 The interference condition

**Statement.** Two coherent waves of the same frequency produce constructive
interference where their phase difference is an integer multiple of 2π —
equivalently where the **optical path difference** is

Δ = mλ₀,   m ∈ ℤ,

with λ₀ the vacuum wavelength; in a medium of index *n* the condition is
*n*·(geometric path difference) = *m*λ₀, i.e., *OPD* = *m*λ. Destructive
interference at Δ = (m + ½)λ. Symbols: Δ, OPD in meters or waves; λ₀ = *c*/*ν*
in meters; *m* dimensionless (Level A; src: [D14-B11] Young 1802/1804,
[D14-B15] Fresnel; [D14-B45]).

For Young's two-slit geometry (slit separation *d*, screen distance *L* ≫ *d*),
the path difference at screen position *y* is Δ ≈ *d* sin θ ≈ *d y*/*L*, giving
fringe spacing β = λ₀*L*/*d* and intensity *I*(*y*) = *I*_max cos²(π*y*/β).
Visibility (fringe contrast) *V* = (*I*_max − *I*_min)/(*I*_max + *I*_min) equals
the degree of coherence |γ₁₂| of §4.3.3 — the operational definition that links
the interference law to the coherence formalism (Level A; src: [D14-B45],
[D14-B11]). Worked check: for *d* = 0.10 mm, *L* = 1.0 m, λ₀ = 550 nm:
β = 550×10⁻⁹ × 1.0 / 1.0×10⁻⁴ = 5.5×10⁻³ m = 5.5 mm — the classic undergraduate
number, here recovered as a law-level consequence (units: m·m/m = m ✓; src:
[D14-B45]).

**Assumptions and limits.** The Δ = *m*λ condition requires mutual coherence
(|γ₁₂| ≈ 1) over the observation — temporal coherence length L_c ≈ λ²/Δλ
(§3.8) and spatial coherence across the aperture (§4.9.1). White light
interferes only near zero OPD (the "central fringe" achromaticity); broadband
sources produce colored fringes whose envelope width measures the coherence
length — the basis of Fourier-transform spectrometry (§9.4) (Level A; src:
[D14-B45], [D14-B46]).

## 5.6 The diffraction integral, the Fraunhofer/Fresnel regimes, and the Airy
## pattern

### 5.6.1 The diffraction integral as the master equation

**Statement.** The field diffracted by an aperture is the Huygens–Fresnel
integral of §4.7.1 — in the paraxial form

U(x,y) = (e^{ikz}/iλz) ∫∫ u(x′,y′) exp[ik((x−x′)² + (y−y′)²)/(2z)] dx′dy′,

with the Fraunhofer limit dropping the quadratic term to give the Fourier
transform of the aperture. This integral is the *law* of diffraction: it contains
interference (§5.5) as the mechanism and geometrical optics (§5.1) as its
stationary-phase limit (§4.7.3) (Level A; src: [D14-B15], [D14-B45]). The regime
is set by the Fresnel number F = *a*²/(λz): F ≫ 1 near-field (Fresnel, quadratic
phase retained); F ≪ 1 far-field (Fraunhofer, Fourier transform); F ~ 1 the
boundary zone where neither asymptotic is accurate and the integral must be
evaluated directly (Level A; src: [D14-B45], [D14-B53]).

### 5.6.2 The Airy pattern and the Rayleigh criterion

**Statement.** For a circular aperture of diameter *D*, the Fraunhofer
intensity is the Airy pattern of §4.6.1:

I(θ) = I₀ [2J₁(ρ)/ρ]²,   ρ = πD sin θ/λ₀,

with first zero at ρ = 3.8317 → sin θ₁ = 1.22 λ₀/D. The **Rayleigh criterion**
for resolving two incoherent point sources is that the center of one Airy pattern
falls on the first minimum of the other: angular separation θ_R ≈ 1.22 λ₀/D
(Level A; src: [D14-B17] Airy 1835; [D14-B24] Rayleigh 1879). Symbols: *D* in m;
λ₀ in m; θ in radians (small-angle form θ ≈ 1.22 λ₀/*D* valid for *D* ≫ λ₀).

**Physical meaning and status.** The Rayleigh criterion is a *convention*, not
a law of nature: it defines "resolved" as a 26.5% dip in the combined central
intensity (Rayleigh's own calculation), whereas Sparrow's criterion (§5.7.3)
defines the mathematically sharp limit where the dip vanishes, and modern
super-resolution (§12.1) shows that information-theoretic limits lie far below
both. The criterion is nonetheless the operational standard of telescope and
microscope specification because it is simple, conservative, and reproducible
(Level A for the Airy pattern and the 1.22 coefficient; Level B for the
criterion as convention; src: [D14-B17], [D14-B21] Sparrow 1916, [D14-B45]).

Worked check: a 200 mm telescope aperture at λ₀ = 550 nm gives
θ_R = 1.22 × 550×10⁻⁹/0.200 = 3.36×10⁻⁶ rad = 0.69 arcsec — the familiar
amateur-telescope number, recovered from the diffraction integral alone
(units: m/m = rad ✓; src: [D14-B24]).

### 5.6.3 Babinet's principle (statement)

Complementary apertures — an obstacle and a hole of the same shape — produce
the same diffraction pattern except at the forward direction: **Babinet's
principle** states that the diffracted fields are equal in magnitude and
opposite in sign away from θ = 0. It explains why the Poisson/Arago spot
(§7.4) — the bright point at the center of a circular shadow — must exist if
the circular-aperture pattern has a bright center, and it is the reason a
wire produces the same fringe spacing as a slit of equal width. The principle
is exact for scalar diffraction in the same regime as §5.6.1 (Level A; src:
[D14-B45], [D14-B47] Lipson).

## 5.7 The grating equation, the Abbe sine condition, and the resolution
## hierarchy

### 5.7.1 The grating equation

**Statement.** For a reflection or transmission grating of period *d* ( rulings
per unit length 1/*d*), incident angle θ_i and diffracted angle θ_m measured
from the grating normal:

mλ₀ = d(sin θ_i + sin θ_m)   (reflection; signs per convention)
mλ₀ = d(sin θ_i − sin θ_m)   (transmission),   m ∈ ℤ,

with λ₀ the vacuum wavelength. The integer *m* is the diffraction order. This
is the spatial-frequency matching condition of §4.5.1: the grating's periodic
aperture function has Fourier components at spatial frequencies *m*/*d*, and
diffraction occurs where one of these matches the incident wave's tangential
wavevector change (Level A; src: [D14-B16] Fraunhofer 1821–23; [D14-B73] Loewen
& Popov; [D14-B45]).

**Resolving power.** The smallest resolvable wavelength difference at order *m*
for *N* illuminated rulings is

λ₀/Δλ = mN = R,

since the *m*-th order maximum of one wavelength coincides with the first
minimum of a wavelength shifted by Δλ when the extra path across the grating
*N*d* equals λ₀/*m*. This is the **grating resolution criterion** — the
dispersion analog of Rayleigh's — and it is why spectrometers specify
"resolving power" in terms of groove count and order rather than angular
separation (Level A; src: [D14-B16], [D14-B73], [D14-B45]). Worked check:
a 50 mm grating with 1200 lines/mm at order *m* = 2 has N = 60,000 rulings and
R = 120,000 — at λ₀ = 500 nm, Δλ = 500 nm/120,000 ≈ 4.2 pm, resolving the fine
structure of spectral lines that no prism could touch (units: dimensionless
ratio; src: [D14-B73]).

### 5.7.2 The Abbe sine condition and the microscope resolution limit

**Statement.** For aplanatic (no-coma) imaging systems the Abbe **sine
condition** holds:

n sin u = n′ sin u′,

where *u*, *u′* are the marginal-ray angles in object and image space — the
invariant form of magnification for finite-aperture systems: *m* = sin *u*/sin
*u′* = *n*/*n′* (Level A; src: [D14-B26] Abbe 1873; [D14-B49]). For a dry
objective (*n* = 1) the half-angle is limited by the numerical aperture
NA = *n* sin *u* ≤ 1, and Abbe's theory of image formation — the object is a
superposition of spatial frequencies, and the objective must transmit them —
gives the lateral resolution limit

d_min ≈ λ₀/(2 NA)   (Abbe/ Rayleigh-equivalent form),

with the exact coefficient depending on illumination coherence (incoherent:
≈ 0.61 λ₀/NA for the Airy-equivalent; Abbe's original coherent-illumination
result λ₀/(2NA)). The historical significance: Abbe's 1873 paper was the first
*wave-theoretic* theory of the microscope — it predicted that resolution is a
property of diffraction, not of lens quality, and it remains the design law of
every objective lens (Level A for the sine condition and NA definition; Level B
for the precise resolution formula's illumination dependence; src: [D14-B26],
[D14-B45]).

### 5.7.3 The resolution hierarchy

Three criteria quantify "resolved," in decreasing order of mathematical sharpness
and increasing order of experimental convenience:

- **Sparrow criterion** ([D14-B21], 1916): the separation at which the second
  derivative of the combined intensity at the midpoint vanishes — the true
  threshold of a perceptible dip; ≈ 0.94 λ₀/*D* for a circular aperture
  (Level C: coefficient quoted from secondary sources; flag for re-verification
  at Part 13).
- **Rayleigh criterion**: 1.22 λ₀/*D*, a 26.5%-dip convention (Level A/B, §5.6.2).
- **Abbe/NA criterion** for microscopes: λ₀/(2NA), incorporating the *n*sin*u*
  aperture law (Level A/B, §5.7.2).

They differ by ~20–30% because they answer different questions — mathematical
threshold, perceptual convention, and instrument specification respectively —
and none is "the" resolution; they are three points on a continuum bounded below
by information-theoretic limits (§12.1) (Level B; src: [D14-B21], [D14-B24],
[D14-B26]).

## 5.8 Polarization laws: Malus's law, Brewster's law, and Fresnel coefficients
## as polarization transformers

### 5.8.1 Malus's law

**Statement.** For linearly polarized light of intensity *I*₀ incident on an
ideal linear polarizer whose transmission axis makes angle θ with the
polarization direction:

I = I₀ cos²θ,

with *I*₀ the intensity incident on the polarizer. More generally, for an
analyzer at angle θ relative to a polarizer, I = I₀ cos²θ regardless of the
intervening optics *if* the intervening system preserves linear polarization —
the law is a statement about projecting a polarization state onto an axis
(Level A; src: [D14-B13] Malus 1809; Jones-matrix form in §4.2.2). For
elliptical or partially polarized light the generalization is the Stokes/Mueller
form of §4.2.3: the transmitted intensity is a linear functional of the input
Stokes vector. Malus's law is exact for ideal polarizers; real polarizers have
dichroic leakage, angular dependence, and spectral dependence — the domain of
polarization optics in Parts 6 and 10 (Level A; src: [D14-B63], [D14-B64]).

### 5.8.2 Brewster's law

**Statement.** At the Brewster angle θ_B = arctan(*n*₂/*n*₁) the reflected light
is purely *s*-polarized (*r*_p = 0, §5.2.3); equivalently, at Brewster incidence
the reflected and refracted rays are perpendicular. Brewster's 1833 law was
empirical — the angle was measured, not derived — but it is exactly the
*p*-polarization null of the Fresnel coefficient, so it is a corollary of the
boundary conditions, not an independent law (Level A; src: [D14-B14] Brewster
1833; [D14-B15] Fresnel's derivation). Its applications: Brewster windows in
lasers (a window at θ_B transmits *p* with zero reflection loss — the standard
vacuum-window design), polarizing beam-splitter plates, and the polarimetric
measurement of refractive index (Level A/B; src: [D14-B45], [D14-B63]).

### 5.8.3 Fresnel coefficients as polarization transformers

The four coefficients of §5.2.1 act as a polarization-dependent scattering
matrix at every interface: an unpolarized beam splits into *s* and *p*
components with different reflectances, so a single reflection partially
polarizes the light (Malus's discovery, [D14-B13]); a stack of reflections at
angles near θ_B produces effectively complete polarization (the principle of
pile-of-plates polarizers). In Jones calculus the interface is a diagonal
matrix diag(*r*_s, *r*_p) — a **retarder** when the coefficients acquire
relative phase (below critical angle the phases are 0 or π → a half-wave-type
device at specific angles; under TIR both phases are continuous → the Fresnel
rhomb retarder). In Mueller calculus it is a partial polarizer plus retarder.
Thus the Fresnel equations are not merely reflection/transmission formulas —
they are the fundamental *polarization transformer* of classical optics, and
every polarization phenomenon of §7.5 (birefringence, optical activity, thin-
film colors) is either an interface effect built from these coefficients or a
bulk effect treated in Part 6 (Level A for the coefficients; Level B for the
transformer framing; src: [D14-B63], [D14-B64], [D14-B45]).

**Biot optical activity** — the rotation of the plane of polarization by
chiral media such as sugar solutions and quartz — is recorded here only as a
named phenomenon for completeness of the polarization-law list: its
quantitative law (rotation angle proportional to path length and
concentration, with rotary power dispersion) is presented in Part 7/6 at the
level of the constitutive theory, and is cited via textbooks and histories
only ([D14-B82] Sabra, [D14-B83] Ronchi; no Tier-1 primary key exists for Biot
in the bibliography) — flagged Level B per the standing convention.

## 5.9 Radiometric laws: inverse-square law, Lambert's cosine law, and
## conservation of radiance

### 5.9.1 The inverse-square law

**Statement.** For a point source radiating total power Φ into all directions,
the irradiance on a surface at distance *r* is

E = Φ/(4π r²),

provided the source is isotropic and *r* is large compared with the source
size (the far-field condition). Symbols: Φ in W (radiant flux); *E* in W/m²
(irradiance); *r* in m (Level A; src: [D14-B4] Kepler 1604 for the
photometric statement; [D14-B60] McCluney; [D14-B61] Nicodemus). The law is
the radiometric form of energy conservation through expanding spherical shells:
flux is conserved, area grows as *r*², so irradiance falls as 1/*r*². It fails
in the near field (extended sources, *r* ≲ source size), in absorbing media
(exponential attenuation), and for collimated beams (irradiance constant) —
its domain is thermal/point-like sources at large distance (Level A; src:
[D14-B60]). For an anisotropic point source the generalization replaces 4π
by the source's angular intensity distribution I(θ, φ): E = I cos β/r² where
β is the incidence angle on the receiver (Level A; src: [D14-B60]).

### 5.9.2 Lambert's cosine law

**Statement.** A perfectly diffuse (Lambertian) surface of radiance *L* emits
(or reflects) intensity in direction θ (from the surface normal) as

I(θ) = I₀ cos θ,   I₀ = L A,

where *A* is the emitting area. Equivalently, the radiant exitance is
M = πL, and the irradiance on a receiver from a Lambertian source follows the
same cosine dependence in the receiver's incidence angle (Level A; src:
[D14-B60], [D14-B61]). Lambert's law is the statement that radiance is
isotropic in angle for a diffuse surface: *L* is constant, and the projected
area *A* cos θ produces the cosine. It underlies all photometric calculations
for matte surfaces — paint, paper, the lunar regolith, integrating spheres —
and its violation defines "non-Lambertian" or "specular-plus-diffuse"
surfaces described by the BRDF of §10.10 (Level A; src: [D14-B60], [D14-B61]).

### 5.9.3 Conservation of radiance (the brightness theorem)

**Statement.** Through any lossless passive optical system, the **radiance**
*L* (W·m⁻²·sr⁻¹) is conserved along rays: *L*_out = *L*_in at corresponding
ray points. Equivalently, the étendue *G* = AΩ is invariant — the optical
analogue of Liouville's theorem for the ray phase space (§4.9.2). Symbols: *L*
in W/(m²·sr); *G* in m²·sr (Level A; src: [D14-B60], [D14-B53]).

**Consequences.** No passive system concentrates light to higher radiance —
this is the fundamental limit of solar concentrators (maximum concentration
*C*_max = *n*²/sin²θ_sun ≈ 46,000 for *n* = 1.5 and the Sun's 0.53° angular
radius — the etendue argument of §4.9.1 applied to concentration), of
projection systems, and of any "brightness enhancement" claim. The theorem
assumes lossless, non-scattering, reciprocal media; fluorescence, gain media
(lasers → D15), and scattering violate its premises, not its logic (Level A;
src: [D14-B60]).

## 5.10 Kirchhoff's radiation laws and the blackbody spectrum

### 5.10.1 Kirchhoff's laws (statement)

**Statement.** In thermal equilibrium at temperature *T*, the spectral
absorptivity equals the spectral emissivity for every wavelength and direction:

α(λ, θ, φ, T) = ε(λ, θ, φ, T),

and a body that absorbs all incident radiation (α = 1) is a **blackbody**
emitting the universal spectrum *B*(λ, *T*) independent of material. These are
the two **Kirchhoff radiation laws** (good absorbers are good emitters;
blackbody emission is universal). Symbols: α, ε dimensionless; *B* in
W·m⁻³·sr⁻¹ (spectral radiance per unit wavelength) (Level B; src: [D14-B40]
Planck 1901 boundary; [D14-B60] McCluney; Kirchhoff's original papers cited
via histories [D14-B82], [D14-B83] — no Tier-1 key in bibliography, per
standing convention).

The physical content: thermal radiation is a property of the *field* in
equilibrium with matter, not of the material — which is why the blackbody
spectrum depends only on *T* and is the calibration standard of all
radiometry and photometry (§8.4). Kirchhoff's laws are phenomenological in
this treatise: the spectrum's functional form was established empirically by
Lummer, Pringsheim, Rubens, and Kurlbaum (1890s–1900) and given theoretical
form by Planck's 1901 derivation ([D14-B40], boundary → D15/D06 for the
quantum derivation); the Wien displacement law λ_max *T* = 2.898 × 10⁻³ m·K
and the Stefan–Boltzmann law *j* = σ*T*⁴ with σ = 5.670 × 10⁻⁸ W·m⁻²·K⁻⁴
are the two integrated consequences used throughout radiometry (Level B for
the laws as stated; σ is a defined SI constant per [D14-B79] BIPM — 2019 SI
fixes *k*_B, *h*, *c* exactly and σ follows) (Level B; src: [D14-B40],
[D14-B60], [D14-B75] CODATA, [D14-B79]).

### 5.10.2 The blackbody spectrum (phenomenological statement)

The blackbody spectral radiance is

B_λ(λ, T) = (2hc²/λ⁵)·1/[exp(hc/λk_BT) − 1],

Planck's formula — cited here only to fix the functional form that classical
radiometry consumes; its derivation is quantum mechanics and belongs to
PHYS-D15/D06 ([D14-B40] boundary). The classical failure that motivated it —
the ultraviolet catastrophe of the Rayleigh–Jeans law B_λ ∝ *T*/λ⁴ — is
documented in Part 2 history and Part 14 synthesis; the point for Part 5 is
that Kirchhoff's laws plus the measured spectrum define the *radiometric
reference*, and every radiometric instrument is calibrated against a
blackbody realization (§8.4) (Level A for the formula's status as established;
Level B for its use here as phenomenological input; src: [D14-B40], [D14-B60]).

### 5.10.3 Domain of validity

Kirchhoff's laws assume thermal equilibrium (the body and radiation field at
the same *T*), opaque bodies (no transmission), and sufficiently large
systems that surface effects are negligible. They fail for: fluorescent or
phosphorescent materials (non-equilibrium emission), thin films (interference
modifies the effective emissivity — the colored emission of soap films is
Kirchhoff applied to a wavelength-dependent α(λ) from §5.5 thin-film
interference), lasers and other non-thermal sources, and the cosmic
microwave background's tiny anisotropies (which are equilibrium to 10⁻⁵ —
the most perfect blackbody known, Level B; src: [D14-B60]). For non-equilibrium
situations the generalization is the radiative transfer equation (boundary →
D06/D37; [D14-B74] Chandrasekhar).

## 5.11 The wave equation in media: dispersion relation, phase velocity,
## and group velocity

### 5.11.1 The wave equation and its dispersion relation

**Statement.** In a linear, isotropic, nonmagnetic medium of refractive index
*n*(**r**, ω), each Cartesian component of the electric field obeys

∇²**E** − (n²/c²)∂²**E**/∂t² = 0   (Level A; src: [D14-B45], [D14-B67]
boundary — Maxwell derivation in PHYS-D11/D12).

For a plane wave **E** = **E**₀ e^{i(**k**·**r**−ωt)} the equation reduces to
the **dispersion relation**

k² = n²(ω) ω²/c²,   or   ω = ck/n(ω),

which defines *n* implicitly as a function of frequency — the origin of all
dispersion phenomena. Symbols: *k* = |**k**| in m⁻¹; ω in rad/s; *c* =
299,792,458 m/s (exact, [D14-B75]/[D14-B79]); *n* dimensionless; λ₀ = 2π/*k*₀
in vacuum (Level A; src: [D14-B45], [D14-B79]).

### 5.11.2 Phase velocity and group velocity

**Statement.** Two velocities characterize propagation:

v_p = ω/k = c/n(ω)   (phase velocity — speed of constant-phase surfaces)
v_g = dω/dk = c/[n(ω) + ω dn/dω] = c/n_g,   n_g = n − λ₀ dn/dλ₀   (group velocity)

with the group index *n*_g. Symbols: velocities in m/s; *n*, *n*_g
dimensionless; λ₀ in m (Level A; src: [D14-B45], [D14-B46]). The group
velocity is the speed of the wave packet envelope — the speed at which
energy and information propagate in the transparent regime; the phase
velocity is the speed of individual crests and may exceed *c* (in X-ray
regions *n* < 1 gives v_p > *c*) without violating relativity, because no
information rides a single phase front (Level A; src: [D14-B45], [D14-B67]).

**Physical meaning.** Dispersion is the statement that *n* depends on ω:
prisms separate colors because n(λ) differs across the spectrum (§7.1);
pulses broaden because different frequency components travel at different
v_g; fibers have modal and material dispersion because n_g varies with λ
(§7.7); and the Sellmeier equation *n*²(λ) = 1 + Σ B_j λ²/(λ² − C_j) is the
empirical parametrization of n(λ) used in all lens design (Level A; src:
[D14-B45], [D14-B69]). The distinction between phase and group index is not
bookkeeping: interferometers measure phase (n), pulse propagation measures
group (n_g), and confusing them produces errors of order ω dn/dω — percent-level
in glasses, large in resonant media (Level A; src: [D14-B45]).

**Domain of validity.** The formulas assume a nondispersive-in-space medium
(n varies with ω but not **r** on the scale of the pulse) and negligible
absorption. In absorbing regions dn/dω is complex and v_g can become negative
or superluminal — a regime where the concept of signal velocity must be
replaced by the front velocity, and where the classical wave equation's
dissipative terms (omitted here) dominate (Level B; src: [D14-B45],
[D14-B67]).

## 5.12 The equation catalog: symbols, units, and validity flags

The following table collects the laws of Part 5 in computational form. Units
are SI unless noted; validity flags use the Level A–E scheme (A = established,
B = strongly supported with domain limits, C = restricted/approximate, D/E =
research/speculative). This table is the reference index for Parts 6–10.

| # | Law / Equation | Symbols (units) | Domain & validity |
|---|----------------|-----------------|-------------------|
| 5.1-1 | Fermat: δ∫n ds = 0 | n dim'less; s, T: m | Eikonal regime; n slow vs λ (A) |
| 5.1-2 | Reflection: θ_i = θ_r | θ rad | Geometrical optics; planar/locally smooth (A) |
| 5.1-3 | Snell: n₁ sinθ₁ = n₂ sinθ₂ | n dim'less; θ rad | Isotropic linear media; TIR when n₁>n₂ & sinθ₁>n₂/n₁ (A) |
| 5.2-1 | Fresnel r_s,t_s,r_p,t_p | amplitudes dim'less | Scalar, isotropic, nonmagnetic, specular (A) |
| 5.2-2 | Brewster: tan θ_B = n₂/n₁ | θ rad | p-polarization null; measured in incident medium (A) |
| 5.2-3 | Critical angle: θ_c = arcsin(n₂/n₁) | n dim'less; θ rad | n₁ > n₂; TIR below it evanescent (A) |
| 5.2-4 | R+T=1 (R+A=1 absorbing) | dim'less | Lossless: R+T=1; absorbing: R+T+A=1 (A) |
| 5.3-1 | Thin lens: 1/s+1/s′=1/f | m; f m | Paraxial; s,s′,f signed Cartesian (A) |
| 5.3-2 | Lensmaker: 1/f=(n−1)(1/R₁−1/R₂+(n−1)d/(nR₁R₂)) | R,d,f m; n dim'less | Paraxial thick lens; sign conv. §4.1.1 (A) |
| 5.3-3 | Vergence: L′=L+F | L,F m⁻¹ (diopters) | Paraxial; air or reduced-angle generalization (A) |
| 5.3-4 | Newtonian: x x′ = f² | x,x′,f m | Conjugate planes about foci; paraxial (A) |
| 5.4-1 | Mirror: 1/s+1/s′=2/R=1/f_m | m | Concave R>0; real-is-positive reflecting side (A) |
| 5.5-1 | Huygens–Fresnel integral U(P)=(1/iλ)∫U(Q)(e^{ikr}/r)cosχ dS | U V/m; r,λ,S: m,m² | Scalar paraxial; obliquity factor (A) |
| 5.5-2 | Superposition: E_tot = ΣE_j | E V/m | Linear media; incoherent only via ensemble avg (A) |
| 5.5-3 | Interference: Δ = mλ₀ (OPD) | m | Requires coherence; broadband → colored fringes (A) |
| 5.5-4 | Young: I = I_max cos²(πy/β), β=λL/d | y,β,L,d,λ m | Two-slit Fraunhofer; L≫d (A) |
| 5.6-1 | Fresnel number F=a²/(λz) | dim'less | Regime classifier; F≫1 Fresnel, ≪1 Fraunhofer (A) |
| 5.6-2 | Airy: I=I₀[2J₁(ρ)/ρ]², ρ=πD sinθ/λ | I W/m²; D,λ m | Circular aperture Fraunhofer (A) |
| 5.6-3 | Rayleigh: θ_R≈1.22λ₀/D | rad | Convention (26.5% dip), not a law of nature (B) |
| 5.6-4 | Babinet: complementary apertures, equal | — | Scalar diffraction, same regime as 5.6.1 (A) |
| 5.7-1 | Grating: mλ₀=d(sinθ_i±sinθ_m) | m | Periodic aperture; order m∈ℤ (A) |
| 5.7-2 | Grating R: λ/Δλ=mN | dim'less | N illuminated rulings; order m (A) |
| 5.7-3 | Abbe sine: n sin u = n′ sin u′ | dim'less | Aplanatic systems; m=sin u/sin u′ (A) |
| 5.7-4 | Abbe/NA: d_min≈λ₀/(2NA) | m | Microscope; illumination-dependent coefficient (B) |
| 5.7-5 | Sparrow ≈0.94λ/D (circular) | rad | Mathematical threshold; coefficient Level C pending check (C) |
| 5.8-1 | Malus: I=I₀cos²θ | I W/m²; θ rad | Ideal linear polarizer; generalizes via Stokes (A) |
| 5.9-1 | Inverse-square: E=Φ/(4πr²) | Φ W; E W/m²; r m | Point/isotropic source, far field (A) |
| 5.9-2 | Lambert: I(θ)=I₀cosθ, M=πL | I W/sr; M W/m²; L W/m²/sr | Perfectly diffuse surface (A) |
| 5.9-3 | Radiance conservation L′=L; G=AΩ const | L W/m²/sr; G m²·sr | Lossless passive systems; Liouville (A) |
| 5.10-1 | Kirchhoff: α=ε; blackbody universal | dim'less | Thermal equilibrium; opaque bodies (B) |
| 5.10-2 | Planck B_λ=(2hc²/λ⁵)/(e^{hc/λkT}−1) | W·m⁻³·sr⁻¹ | Phenomenological input; derivation → D15/D06 (B) |
| 5.10-3 | Wien: λ_max T=2.898×10⁻³ m·K | m·K | Blackbody; CODATA-consistent (B) |
| 5.10-4 | Stefan–Boltzmann: j=σT⁴ | j W/m²; σ=5.670×10⁻⁸ W/m²/K⁴ | Total hemispherical exitance (A/B) |
| 5.11-1 | Wave eq: ∇²E−(n²/c²)∂²E/∂t²=0 | E V/m; n dim'less | Linear isotropic nonmagnetic medium (A) |
| 5.11-2 | Dispersion: k²=n²(ω)ω²/c² | k,ω rad/m,s⁻¹ | Defines n(ω) implicitly (A) |
| 5.11-3 | v_p=c/n; v_g=c/n_g; n_g=n−λ dn/dλ | m/s; n dim'less | Transparent regime; anomalous dispersion caveats (A/B) |
| 5.11-4 | Sellmeier: n²(λ)=1+ΣB_jλ²/(λ²−C_j) | λ m; B,C fit params | Empirical n(λ) for glasses; fit range limited (B) |

---

*End of Part 5. Installment 4 complete: Part 5 (§§5.1–5.12) now finished.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        14 — Classical Optics
CURRENT DOCUMENT ID:   PHYS-D14
CURRENT PART:          5 (just completed)
CURRENT CHAPTER:       Part 5 complete; Parts 1–5 complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.7; Part 2 §§2.1–2.11 (complete);
                       Part 3 §§3.1–3.12 (complete); Part 4 §§4.1–4.10 (complete);
                       Part 5 §§5.1–5.12 (complete)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 §§6.1–6.10 (Theoretical Frameworks & Models);
                       Parts 7–15 per TOC_AND_ALLOCATION.md
APPROXIMATE WORD COUNT: see wc -w; cumulative tracked in 00_metadata.json
SOURCES CONSULTED:     BIBLIOGRAPHY keys used in this installment:
                       D14-B2, B4, B5, B6, B7, B9, B10, B11, B13, B14, B15, B16,
                       D14-B17, B21, B24, B26, D14-B40 (Planck boundary),
                       D14-B44, B45, B46, B47, B49, B51, B52, B53, B55, B60,
                       B61, B63, B64, B67, B69, B73, B74 (boundary), B75, B79,
                       D14-B82, B83, B84 (histories). Kirchhoff radiation laws and
                       Biot optical activity cited via textbooks/histories only —
                       convention continued; both flagged Level B. Specific glass
                       index values (n=1.52 crown, n=1.46/1.44 silica, n=2.4 diamond)
                       flagged Level C as representative, not catalog-verified.
EQUATIONS DOCUMENTED:  Fermat δ∫n ds=0 (stationary, not minimal); law of
                       reflection θ_i=θ_r; Snell n₁ sinθ₁=n₂ sinθ₂; Fresnel
                       amplitude coefficients r_s,t_s,r_p,t_p; Brewster
                       tan θ_B=n₂/n₁; critical angle θ_c=arcsin(n₂/n₁); TIR
                       evanescent decay κ=k₀√(n₁²sin²θ₁−n₂²); R+T=1 (R+T+A=1);
                       thin lens 1/s+1/s′=1/f, m=−s′/s; lensmaker thick-lens
                       formula; vergence L′=L+F; Newtonian x x′=f²; mirror
                       1/s+1/s′=2/R, f_m=R/2; cardinal points (focal, principal,
                       nodal); stops/pupils; Huygens–Fresnel integral with
                       obliquity factor; superposition E_tot=ΣE_j; interference
                       Δ=mλ₀; Young fringes β=λL/d, I=I_max cos²(πy/β);
                       visibility V=|γ₁₂|; Fresnel number F=a²/(λz); Airy
                       pattern [2J₁(ρ)/ρ]², first zero 3.8317; Rayleigh
                       θ_R≈1.22λ/D; Babinet's principle; grating
                       mλ₀=d(sinθ_i±sinθ_m); grating R=λ/Δλ=mN; Abbe sine
                       condition n sin u=n′ sin u′; Abbe/NA d_min≈λ/(2NA);
                       Sparrow ≈0.94λ/D (Level C coefficient); Malus I=I₀cos²θ;
                       Brewster's law as p-null corollary; inverse-square E=Φ/4πr²;
                       Lambert I(θ)=I₀cosθ, M=πL; radiance conservation L′=L,
                       G=AΩ const; Kirchhoff α=ε, blackbody universality;
                       Planck B_λ formula (phenomenological); Wien
                       λ_max T=2.898×10⁻³ m·K; Stefan–Boltzmann j=σT⁴
                       (σ=5.670×10⁻⁸ W/m²/K⁴); wave equation in medium;
                       dispersion relation k²=n²(ω)ω²/c²; v_p=c/n,
                       v_g=c/n_g, n_g=n−λ dn/dλ; Sellmeier n²(λ) form
IMPORTANT CONCEPTS ESTABLISHED: Fermat's principle as stationary (not minimal)
                       action and its eikonal-regime domain; Snell's law as
                       tangential-k conservation; Fresnel coefficients with
                       polarization-dependent phase; Brewster angle as r_p null;
                       TIR + evanescent wave; Brewster windows; lensmaker and
                       vergence forms of imaging; Newtonian conjugate form;
                       cardinal points and pupil formalism; mirror power 2n/R;
                       Huygens–Fresnel as boundary-value law; interference
                       condition Δ=mλ₀ and coherence requirement; visibility =
                       |γ₁₂|; diffraction regimes via Fresnel number; Airy
                       pattern and Rayleigh criterion as convention; resolution
                       hierarchy (Sparrow/Rayleigh/Abbe); Babinet's principle;
                       grating equation as spatial-frequency matching; grating
                       resolving power mN; Abbe sine condition and NA;
                       Malus/Brewster as polarization laws; Fresnel coefficients
                       as polarization transformers; radiometric laws
                       (inverse-square, Lambert cosine, radiance conservation =
                       Liouville); Kirchhoff α=ε and blackbody universality;
                       Planck/Wien/Stefan–Boltzmann as radiometric references;
                       phase vs group velocity and n_g=n−λdn/dλ; Sellmeier
                       dispersion parametrization
CROSS-REFERENCES CREATED: D11/D12 (boundary conditions behind Fresnel
                       coefficients, TIR evanescent fields); D15/D06 (Planck
                       derivation, quantum boundary); D26/D36 (surface plasmon
                       via evanescent wave); D28/D40/D43/D44 (materials,
                       medical, telecom, AMO boundaries); D31 (telescope science);
                       D35/D44 (interferometer noise limits); D37 (atmospheric
                       radiative transfer); D42 (numerical verification);
                       D45 (beam optics)
UNRESOLVED RESEARCH QUESTIONS: Sparrow criterion coefficient for circular
                       aperture (Level C — verify ~0.94λ/D at Part 13); precise
                       illumination-dependent Abbe resolution coefficient
                       (Level B — depends on partial coherence); evanescent-wave
                       penetration depth for real (absorbing) interfaces
                       (Level B — complex n corrections); Sellmeier fit accuracy
                       outside tabulated wavelength ranges (Level B — per-glass)
KNOWN ERRORS REQUIRING REVIEW: none flagged; all worked examples use
                       representative indices flagged Level C (air 1.0003,
                       crown glass 1.52, silica 1.46/1.44, diamond 2.4); the
                       lensmaker worked example assumes n=1.52 at 589 nm —
                       treat as illustrative, not catalog data; Brewster
                       angle for n=1.5 quoted ≈56.3° consistent with Inst-02
                       convention note
EXACT NEXT GENERATION TASK: Write PHYS-D14-Inst-05.md — Part 6 complete
                       (Theoretical Frameworks & Models §§6.1–6.10): corpuscular
                       model (Newtonian) as historical framework and its
                       explanatory successes/failures; Huygens wave model →
                       Fresnel scalar diffraction theory; geometrical optics as
                       WKB/short-wavelength limit of wave optics (eikonal
                       approximation); paraxial/Gaussian optics (ray matrices,
                       q-parameter, Collins integral); Fourier optics (pupil
                       function, CTF, OTF/MTF); partial coherence theory
                       (Wolf/Zernike level); polarization formalisms (Jones,
                       Stokes, Mueller); birefringence models (index ellipsoid,
                       wave plates, anisotropic Jones/Mueller); radiometry
                       framework (radiance conservation, throughput, blackbody);
                       model hierarchy ray → Fresnel → Fraunhofer → full vector
                       EM (boundary to D12)
```

---

*End of Installment 4. Cumulative status: Parts 1–5 complete (5 of 15 parts);*
*~31,000 words of 75,000 target (~41%).*
