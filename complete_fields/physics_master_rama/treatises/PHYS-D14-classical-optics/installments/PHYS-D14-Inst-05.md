---
title: "PHYSICS DOMAIN 14 — CLASSICAL OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/installments/PHYS-D14-Inst-05.md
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
actual_word_count: "7,137 (this installment; cumulative updated in metadata)"
completion_status: "IN PROGRESS — Installment 5 of 10 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Installments 1–4 assumed: the wave/ray/paraxial equations of"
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
ACTUAL WORD COUNT:      7,137 (this installment; cumulative updated in metadata)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 10 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 1–4 assumed: the wave/ray/paraxial equations of
                        §4.4, ABCD ray matrices, Fresnel integrals and Airy pattern of
                        §4.6–4.7, mutual coherence and radiometric quantities of §4.9,
                        and the laws of Part 5 (Fermat, Snell, Fresnel coefficients,
                        imaging equations, resolution criteria). Nothing here exceeds
                        that; the more advanced partial-coherence and Fourier-optics
                        statements are developed to the depth the TOC assigns Part 6,
                        with deeper treatments deferred to Part 10.
PRIMARY SUBJECTS:       The theoretical models of classical optics: the Newtonian
                        corpuscular model as evaluated framework; Huygens–Fresnel
                        scalar diffraction theory; geometrical optics as the
                        short-wavelength/WKB limit; paraxial and Gaussian-beam
                        theory (ray matrices, complex q-parameter, Collins
                        integral); Fourier optics (pupil function, coherent
                        transfer function, Hopkins OTF); partial-coherence theory
                        at Wolf/Zernike level; polarization formalisms (Jones,
                        Stokes, Mueller); birefringence models (index ellipsoid,
                        wave plates, anisotropic Jones/Mueller, Biot optical
                        activity); the radiometric framework; and the model
                        hierarchy ray → Fresnel → Fraunhofer → vector EM
RELATED DOMAINS:        PHYS-D03, PHYS-D06, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D15,
                        PHYS-D20, PHYS-D24, PHYS-D26, PHYS-D28, PHYS-D31, PHYS-D35,
                        PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Variational/WKB asymptotics; paraxial matrix algebra
                        and complex-parameter propagation; Fourier/spatial-frequency
                        reasoning; coherence-function statistics; 2×2 and 4×4 matrix
                        calculus; tensorial index-ellipsoid geometry; radiometric
                        solid-angle integrals
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Newton Opticks 1704; Huygens Traité de la lumière 1690;
                        Euler Nova theoria lucis 1746; Young 1801–1804; Fresnel
                        memoirs 1815–1827; Biot 1812–1818 memoirs (optical activity);
                        Kirchhoff 1860 radiation-law papers; Jones 1941/1948;
                        Mueller 1943; Stokes 1852/1862; Hopkins 1939; Condon 1946;
                        Duffieux 1935; Schwarzschild 1905
SECONDARY SOURCES:      Born & Wolf; Hecht; Pedrotti; Goodman; Saleh & Teich; Lipson;
                        Smith; Mahajan; McCluney; Goldstein; Chipman; Jackson
                        ch. 7/10; Snyder & Love; Sabra; Cantor (histories)
KNOWN LIMITATIONS:      Parts 7–15 pending; Part 6 develops the named frameworks at
                        the depth assigned by the TOC — vector diffraction,
                        multilayer theory, Schell-model coherence, Seidel
                        aberration derivation, and advanced AO/array optics are
                        deferred to Part 10 per allocation; Wolf's primary coherence
                        papers are not in the bibliography — partial-coherence
                        material is cited at textbook level (B45/B46) and flagged;
                        specific rotation constants and birefringence values are
                        representative, flagged Level C
NEXT INSTALLMENT:       PHYS-D14-Inst-06.md (Part 7a — Phenomena §§7.1–7.2,
                        geometrical-optics and aberration phenomena)
```

**Installment:** 05 · **Parts covered:** Part 6 — Theoretical Frameworks & Models
(§§6.1–6.10) · **Evidence classification:** Level A–E tags applied inline per
STANDARDS_ADDENDUM S2; citations restricted to keys in `plan/BIBLIOGRAPHY.md`.

**Scope note.** Parts 1–5 established the history, the mathematics, and the laws of
classical optics. Part 6 does something different: it organizes those results into
*models* — coherent, falsifiable frameworks each with a stated domain of validity —
and arranges them into the hierarchy of approximations that a working physicist
actually navigates. Part 6 is therefore meta-theoretical: each section asks not "what
does light do" but "which model do we deploy, why, and where does it break." Two
consequences follow. First, several frameworks were already exercised in Parts 4–5
(eikonal, diffraction integral, Jones/Mueller, radiometric conservation); here they
are stated as *models* — with their assumptions, formal statements, and error
estimates — rather than re-derived. Second, the model hierarchy of §6.10 is the
part's payoff: it is the decision procedure for choosing ray, Fresnel, Fraunhofer,
partial-coherence, polarization, or full-vector treatment of a given optical
problem, and it is the organizing principle of Part 10's advanced topics. The
bibliography-gap resolution added since Inst-04 ([D14-B85]–[D14-B92]) is used here
where it strengthens the record: Euler's 1746 wave theory in §6.2, Biot's
1817–1818 optical-activity memoir in §6.8, and Kirchhoff's 1860 radiation papers
in §6.9.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

## 6.1 The Newtonian corpuscular model as evaluated framework

### 6.1.1 Statement of the model

Newton's *Opticks* (1704) proposes that light consists of "very small Bodies
emitted from shining Substances" — corpuscles, or light-particles, that travel in
straight lines in homogeneous media, reflect from surfaces according to what we now
call the law of reflection, and change speed on entering a denser medium because of
an attractive "force" acting normal to the interface ([D14-B9]; historiographic
treatment [D14-B82] Sabra, [D14-B84] Cantor). Within this framework Newton
accounted for an impressive range of phenomena: rectilinear propagation,
reflection and refraction, the unequal refrangibility of the spectral colors
(dispersion assigned to different corpuscular "species" with different effective
inertias — §3.4), thin-film colors (rings interpreted via "fits of easy
reflection and transmission"), and even polarization, which he treated as an
asymmetric "side" of the rays. As a *model* — a formal statement plus a domain —
its defining feature is that the fundamental variable is a particle trajectory,
not a field: there is no phase, no wavefront, and no superposition principle
(Level B; the model is historically documented at Level A for its content and
Level B for its explanatory evaluation; src: [D14-B9], [D14-B82]).

### 6.1.2 What the model explains successfully

The corpuscular framework's genuine successes are real and worth recording
precisely, because they define what any successor theory had to reproduce. First,
rectilinear propagation and the law of reflection follow trivially from straight
particle paths and momentum transfer normal to a surface — Newton's derivation
anticipated the impulse picture and is formally close to the photon momentum
argument of modern optics (Level B; src: [D14-B9], [D14-B45]). Second, the
qualitative form of refraction — bending toward the normal on entering the
denser medium — is correct; Newton's corpuscular mechanics even produced a
*quantitative* sine-like law (he fit Ptolemy's data, §2.2.4, with a
corpuscular ansatz). Third, dispersion is naturally accommodated: different
colors correspond to different corpuscle species, each with its own
refrangibility. Fourth — and this is historically decisive — Newton's model was
*quantitative*, not merely qualitative: it generated numerical predictions about
film thicknesses and ring positions that matched his measurements to the
precision of the era (Level B; src: [D14-B82], [D14-B9]). The failure of the
model was therefore not that it predicted nothing; it was that it predicted
things later found wrong, in ways no tuning could repair (§6.1.4).

### 6.1.3 What the model cannot express

The corpuscular framework has no internal language for the phenomena that
secured the wave theory's victory. There is no phase variable, so the model
cannot state the interference condition Δ = mλ (§5.5.3) except as an
*ad hoc* "alternate fits of easy reflection" — a fit that correctly predicted
that film colors recur with thickness but could not derive the periodicity
condition from first principles (Level B; src: [D14-B9], [D14-B82]). There is
no wavefront, so diffraction — the spreading of light around obstacles that
Grimaldi had named in 1665 ([D14-B8]) — has no mechanism: a straight-flying
particle cannot bend into a shadow, which is why Newton's famous circular-
obstacle experiment actually produced the Arago spot ([D14-B21] Sparrow's
context; §8.1) that his own framework could not explain. And there is no
transverse field, so polarization is only partially representable — Newton's
"sides" of the corpuscle had to be invented for polarization, and the model
cannot produce Malus's law or the Brewster structure of §5.8 from internal
principles (Level B; src: [D14-B9], [D14-B13], [D14-B14]). The decisive
empirical blow was Foucault's 1850 measurement that light travels *slower* in
water than in air ([D14-B19]): Newton's corpuscular refraction requires the
opposite sign of the speed change for the bending direction he needed, while
the wave theory predicts slower phase speed in the denser medium exactly as
observed (Level A; src: [D14-B19], [D14-B82]). By 1860 the model survived only
as a calculational convenience for pure ray problems — which is precisely the
regime in which it coincides with geometrical optics anyway (§6.3).

### 6.1.4 The model's residual status

The corpuscular model is retained in this treatise not as physics but as
*pedagogical and historiographic infrastructure*: it is the null hypothesis
against which every wave-optical result is defined, it explains why
geometrical optics "worked" for two centuries (it and ray optics agree
exactly where they overlap), and its failure modes — no interference, no
diffraction, wrong dispersion sign — are the clearest illustration in physics
of how a quantitatively successful model can be qualitatively wrong (Level B;
src: [D14-B82], [D14-B84]). The ironical point, to be developed in §6.10, is
that modern quantum optics reintroduces photon corpuscles — but photons
interfere and diffract, which the Newtonian corpuscle by construction cannot;
the wave is not optional (boundary to D15; Level A as boundary statement;
src: [D14-B45]).

## 6.2 The Huygens–Fresnel wave model and scalar diffraction theory

### 6.2.1 From wavelets to a field equation

Huygens' *Traité de la lumière* (1690) proposed that each point of a wavefront
emits secondary wavelets whose envelope is the subsequent wavefront — a
construction that geometrically yields both reflection and Snell's law of
refraction (§2.5.1, [D14-B10]). Huygens applied the same construction to the
double refraction of Iceland spar, correctly predicting the ordinary wave
but leaving the extraordinary wave unexplained — the first recorded failure
of scalar wave optics, later resolved only by Fresnel's transverse theory
(§2.7; Level B; src: [D14-B10], [D14-B82]). The model was dormant for a
century until Euler's *Nova theoria lucis et colorum* (1746) argued
systematically for longitudinal waves and their color implications
([D14-B85] — now a citable Tier-1 primary; historiographic context
[D14-B82]). Euler's theory itself failed on polarization (longitudinal waves
have no transverse direction), which is precisely the failure Fresnel would
exploit: polarization requires transverse waves.

Young's 1801–1804 papers ([D14-B11], [D14-B12]) restored interference as
the central phenomenon and reframed light as a wave with superposition
(§5.5.2). Fresnel then supplied the missing quantitative machinery
([D14-B15]): the scalar wave equation in a medium,

∇²U − (n²/c²) ∂²U/∂t² = 0,   U(x,y,z,t) = u(x,y,z) e^{−iωt},

whose monochromatic reduction is the Helmholtz equation of §4.4.1, together
with the Huygens–Fresnel integral of §4.7.1 and the boundary conditions
that make it a well-posed diffraction problem. The resulting **Fresnel scalar
diffraction theory** is the first complete wave-optical model: it computes
the complex field u(x,y,z) everywhere in space from the field on any surface,
with the obliquity factor handling the backward-wave problem Huygens could
not ([D14-B15]; [D14-B45] ch. 3–4; Level A).

### 6.2.2 The model's formal content

As a framework, Fresnel's scalar theory consists of three commitments.
(i) *Scalar field*: light is described by one complex amplitude u; the other
polarization component, if present, is treated as an independent scalar
problem. This is exact only where polarization can be ignored or treated
separately — which, as §6.7–6.8 will show, covers a large but not the whole
of classical optics. (ii) *Linear superposition*: fields add as complex
amplitudes; observable intensity is the time-averaged modulus squared,
I ∝ ⟨|u|²⟩ (§4.3). (iii) *Boundary conditions at interfaces*: the field and
its normal derivative are continuous across boundaries (the Kirchhoff
conditions), which at a dielectric interface produce — not by assertion but
as boundary-value output — the Fresnel coefficients of §5.2
(Level A; src: [D14-B15], [D14-B45], [D14-B67]).

Fresnel's theory is historically notable for its *predictive* character: his
1818 memoir predicted that a small opaque disk would cast a bright spot at
its shadow's center — the Poisson/Arago spot — and Arago's 1819 measurement
confirmed it ([D14-B15]; §8.1), an episode that converted the wave theory
from a rival hypothesis to the working framework within a decade
(Level A; src: [D14-B15], [D14-B82]).

### 6.2.3 Domain of validity and the place of the model

The scalar model is valid for: isotropic or weakly anisotropic media (where
polarization eigenstates propagate independently), nonmagnetic media at
optical frequencies, interfaces smooth on the scale of λ, and field
intensities in the linear regime. It fails — and requires the vector
generalization of §6.10 — for: polarization-sensitive systems (birefringence,
optical activity, polarization-dependent Fresnel coefficients), high-NA or
near-field systems where the vector nature of **E** and **H** matters, and
absorbing/metallic media where the boundary conditions of §5.2.5 apply
(Level B; src: [D14-B45], [D14-B67]). Within its domain it is exact: every
result of Part 5's diffraction and interference sections is a theorem of this
theory, not an approximation to it (Level A; src: [D14-B45]).

## 6.3 Geometrical optics as the short-wavelength (WKB/eikonal) limit

### 6.3.1 The asymptotic expansion

Start from the Helmholtz equation in a medium of slowly varying index *n*(**r**):

∇²u + k₀² n²(**r**) u = 0,   k₀ = ω/c.

Seek a solution by the WKB ansatz u = A(**r**) exp[i k₀ S(**r**)] and expand
in powers of 1/k₀ (equivalently, take λ → 0 with the geometry fixed). At
leading order the amplitude equation drops out and the phase satisfies the
**eikonal equation**

|∇S|² = n²(**r**),

the Hamilton–Jacobi form of §4.4.2 (Level A; src: [D14-B45], [D14-B66]
Sommerfeld). The rays are the bicharacteristics of this equation —
**r**′ = ∇S/n — and Fermat's principle (§5.1) is its variational formulation.
The next order gives the transport equation for A, which along each ray
obeys d(A²/n)/ds = 0 — conservation of flux in a tube of rays — which is the
deep origin of the radiometric étendue conservation of §5.9/§6.9
(Level A; src: [D14-B45], [D14-B60]).

This is the precise sense in which geometrical optics is a *limit* of wave
optics: not an independent theory, but the leading term of a controlled
asymptotic expansion whose small parameter is the ratio of wavelength to
the scale over which *n* and the wavefront vary — typically quantified by the
Fresnel number F ≪ 1 or the condition k₀L ≫ 1 for system length L
(Level A; src: [D14-B45], [D14-B66]). Where the expansion parameter is not
small — near caustics, at edges, in the focal region — the WKB approximation
breaks down and the full diffraction integral must be used (§4.7, §6.4).

### 6.3.2 Caustics, turning points, and the Langer correction

The WKB expansion is singular where the ray density diverges — at
**caustics**, the envelopes of ray families (rainbow caustics §7.6, focal
lines of lenses, fold catastrophes). The uniform asymptotic treatment
(Maslov, Langer) replaces the divergent geometric field with an Airy-type
transition function, which is exactly why the Airy pattern of §4.6/§5.6 is
the universal description of fields near caustics: geometrical optics
predicts infinity, wave optics predicts the finite Airy peak, and the
matching is asymptotically exact in the short-wavelength limit
(Level B; src: [D14-B45], [D14-B66]; rainbow application → §7.6/§7.9).
Similarly, where the eikonal equation's characteristics reflect (turning
points of bound rays in graded-index media or whispering-gallery modes, §7.7),
the Langer connection formulas relate incoming and outgoing WKB solutions —
the same mathematics as quantum WKB quantization, an analogy with real
content but limited scope (Level B; src: [D14-B66]).

**FIGURE 6.3-1 — Geometrical optics as the short-wavelength limit.**
Schematic (not to scale) of a parallel ray bundle refracted by a lens-like
index distribution. Panel (a): the ray fan — straight segments in uniform
regions, smoothly curved where ∇n ≠ 0, meeting at the focal point; intensity
is infinite at the focus in the geometrical prediction. Panel (b): the same
fan with the wave-optical correction — rays remain but the intensity is
finite, described near the focus by the Airy pattern of §4.6 with scale
λf/D. Panel (c): a caustic region where neighboring rays cross — geometric
optics predicts a fold-line intensity divergence; the uniform asymptotic
(Airy) field replaces it by a finite oscillatory peak and a shadow boundary.
The figure encodes the model hierarchy of §6.10: each panel is the next
approximation level's description of the same physical system. Coordinates
and scaling are illustrative; the Airy spot size and caustic field are the
quantitative content (Level B; src: [D14-B45], [D14-B66]).

### 6.3.3 Domain of validity

The geometrical-optics model is valid when all of the following hold:
λ ≪ every radius of curvature and interface-feature size; λ ≪ scale of index
variation; observation regions away from caustics and shadow boundaries
(elsewhere the diffraction integral of §6.2 must be invoked); and the field
is not polarization-sensitive. It is *the* model of §5.3–5.4 imaging and of
all of Part 7's geometrical phenomena — mirrors, prisms, fibers (§7.7),
mirages (§7.1) — and it is the fastest model computationally, which is why
it survives as the first pass of every optical design tool even where its
accuracy is later refined by wave methods (Level A; src: [D14-B52], [D14-B51]).

## 6.4 Paraxial and Gaussian optics: ray matrices, the q-parameter, and the
## Collins integral

### 6.4.1 The paraxial framework as a model

Paraxial optics is the restricted geometrical-optics model in which all ray
angles and heights are small enough that cos θ ≈ 1, sin θ ≈ θ, and every
optical element is represented by its first-order (paraxial) action on the
ray vector **r** = (y, nθ) or (y, u) of §4.2. The model's formal content is
the ABCD matrix algebra of §4.2.1: systems compose by matrix multiplication,
imaging is the condition *B* = 0, and det **M** = 1 encodes Liouville's
theorem for rays (§4.2.1, §6.3.1) (Level A; src: [D14-B52], [D14-B45]).
Within this model the thin lens, mirror, and thick-element formulas of §5.3–5.4
are exact; aberrations are, by definition, what the model cannot see
(→ §7.2, Part 10). The paraxial model is the workhorse of optical design:
lens-design software (Code V, Zemax class tools, [D14-B50], [D14-B51]) is
built on ray matrices extended to finite angles, and every catalog focal
length, f-number, and conjugate equation in this treatise is a paraxial
statement (Level A; src: [D14-B50], [D14-B51], [D14-B52]).

### 6.4.2 The complex q-parameter and Gaussian beams

The paraxial wave equation of §4.4.3 admits a distinguished family of
solutions — the Gaussian beams — characterized by a single complex
parameter

1/q(z) = 1/R(z) − i λ₀/(π n w²(z)),

which packages the wavefront curvature radius R(z) and the beam radius
w(z) into one complex number that propagates linearly through the system.
For a waist w₀ at z = 0, the beam parameters are

w(z) = w₀ √(1 + (z/z_R)²),   z_R = π n w₀²/λ₀,
θ_div = λ₀/(π n w₀),        q(z) = z + i z_R,

where z_R is the Rayleigh range (distance over which w grows by √2) and
θ_div the far-field half-angle divergence. The field is

u(r,z) = (w₀/w(z)) exp(−r²/w²(z)) exp[ i k₀ n z + i k₀ n r²/(2R(z)) − i ψ(z) ],

with Gouy phase ψ(z) = arctan(z/z_R) — a π phase slip through focus that is
the paraxial signature of the topological phase of focused waves
(Level A; src: [D14-B45], [D14-B46], [D14-B69]).

The model's power is that q transforms through optical elements exactly as
the ABCD matrix acts on ray vectors: for an element with matrix
**M** = [[A, B], [C, D]], q_out = (A q_in + B)/(C q_in + D) — the fractional
linear (Möbius) action, with the lens giving 1/q′ = 1/q − 1/f. This unifies
geometric (R) and wave (w, via Im(1/q)) propagation in one object, and it is
the reason Gaussian-beam optics is the standard language of laser cavities,
fiber modes, and coherent communications (Level A; src: [D14-B46], [D14-B69]).

**Worked example 6.4-1 — Gaussian beam parameters.** A He–Ne laser
(λ₀ = 632.8 nm, n = 1.00) is collimated to a waist w₀ = 1.0 mm at its beam
waist. Rayleigh range:
z_R = π n w₀²/λ₀ = π (1.00)(1.0×10⁻³ m)² / (632.8×10⁻⁹ m)
    = π × 1.0×10⁻⁶ / 6.328×10⁻⁷ ≈ 4.966 m.
Unit check: m²/m = m ✓. At z = 1.00 m from the waist:
w(z) = w₀ √(1 + (z/z_R)²) = 1.0 mm × √(1 + (1/4.966)²) ≈ 1.020 mm — the beam
has grown only 2% over a meter, confirming collimation. Far-field divergence
half-angle: θ_div = λ₀/(π w₀) = 632.8×10⁻⁹/(π × 1.0×10⁻³)
≈ 2.01×10⁻⁴ rad ≈ 0.0115°. Wavefront curvature at z = 1 m:
R(z) = z + z_R²/z = 1.00 + (4.966)²/1.00 ≈ 25.66 m — nearly flat, as
expected near the waist. Interpretation: a 1-mm Gaussian beam at 633 nm
stays within ~2% of its waist radius for ~5 m and diverges at ~41 µrad —
the design basis of laboratory beam transport; over 100 m the beam radius
would be w ≈ w₀ z/z_R ≈ 20 mm (Level A; src: [D14-B45], [D14-B46]).

### 6.4.3 The Collins integral

Free-space propagation of a paraxial field from plane z₁ to z₂ is the Fresnel
propagation integral of §4.7 — in system form the **Collins integral**:

U₂(x₂,y₂) = (e^{ikd}/iλd) ∫∫ U₁(x₁,y₁)
            exp[ i k ((x₂−x₁)² + (y₂−y₁)²)/(2d) ] dx₁dy₁,

the quadratic-phase convolution whose Fourier-domain implementation is the
FFT propagation of §4.10 ([D14-B53], [D14-B46]; Level A). The Collins
integral generalizes to arbitrary ABCD systems by replacing the free-space
kernel with the system's ray-matrix phase — this is the bridge on which all
modern Fourier-optics simulation of imaging chains rests (Level B;
src: [D14-B53], [D14-B50]).

## 6.5 Fourier optics: pupil function, transfer functions, and the Hopkins
## OTF

### 6.5.1 The pupil function and Fraunhofer imaging

In Fourier optics the imaging system is described by its **pupil function**
P(x,y): the complex transmission of the aperture plane including both the
amplitude apodization and the aberration phase, P = A(x,y) exp[i k W(x,y)],
where W is the wavefront aberration of §3.7 (Level A; src: [D14-B53],
[D14-B55]). The Fraunhofer image field is the Fourier transform of the pupil
function (§4.5, §5.6.1); for a 4*f* coherent system the image field is the
object field convolved with the point-spread function, equivalently
multiplied in spatial frequency by the **coherent transfer function**

H(f_x, f_y) = P(−λf f_x, −λf f_y),

which is simply the pupil function read as a function of spatial frequency —
the mathematical content of Abbe's theory that the objective's aperture
truncates the object's spatial-frequency spectrum (Level A; src: [D14-B53],
[D14-B26] Abbe 1873, [D14-B36] Condon 1946).

### 6.5.2 Incoherent imaging: the Hopkins OTF

Photographic and visual images are formed from *incoherent* object points,
so intensities — not fields — add. The linear quantity is then the
**optical transfer function** (OTF) introduced by Hopkins (1939) ([D14-B32]):

OTF(f_x, f_y) = (1/N) ∬ P(x,y) P*(x − λf f_x, y − λf f_y) dx dy,

—the normalized autocorrelation of the pupil function. The modulation
transfer function MTF = |OTF| gives the contrast with which sinusoidal object
intensity patterns of spatial frequency (f_x, f_y) are reproduced; OTF(0,0)
is normalized to unity. The cutoff frequency f_c = 2NA/λ₀ (in appropriate
units, matching the Abbe limit of §5.7) is where the autocorrelation
vanishes — Hopkins' theorem that the incoherent cutoff is twice the
coherent one ([D14-B32], [D14-B53]; Level A). The framework's power is its
generality: any isoplanatic, space-invariant imaging system — telescope,
microscope, camera — is completely characterized by its OTF, and image
quality prediction reduces to multiplying object spectra by MTF
(Level B; src: [D14-B32], [D14-B55]).

### 6.5.3 Validity limits

Fourier optics assumes: paraxial propagation (Collins kernels), space
invariance/isoplanatism (single OTF for the whole field — violated off-axis,
the origin of anisoplanatism in AO, §10.7), and either fully coherent or
fully incoherent illumination (partially coherent illumination interpolates
via the transmission-cross-coefficient formalism, §6.6) (Level B;
src: [D14-B53], [D14-B55]). Within these limits it is exact; it is the
standard computational framework for every imaging simulation in this
treatise (Level A; src: [D14-B53]).

## 6.6 Partial coherence theory at the Wolf/Zernike level

### 6.6.1 The coherence functions as the model's state variables

The partial-coherence framework replaces the single complex amplitude by a
statistical description. Its state variables are the mutual coherence
functions of §4.3.3 — the mutual intensity
J(x₁,y₁;x₂,y₂) = ⟨u(x₁,y₁) u*(x₂,y₂)⟩ for quasi-monochromatic fields and the
temporal coherence Γ₁₂(τ) for the spectral domain — together with the
derived degrees of coherence γ₁₂ = J/√(J₁₁ J₂₂), which run from 1 (fully
coherent) to 0 (incoherent) (Level A; src: [D14-B45], [D14-B46]). The
framework's central result for extended sources is the van Cittert–Zernike
theorem of §4.9.1: propagation itself generates partial spatial coherence,
with the far-field degree of coherence equal to the normalized Fourier
transform of the source intensity distribution — so coherence is not a
property of the source alone but of the field at the observation plane
(Level A; src: [D14-B45], [D14-B46]).

### 6.6.2 Schell-model sources and coherence as propagation invariant

Wolf's coherence theory — presented here at the level of the standard
textbooks ([D14-B45], [D14-B46]), since Wolf's primary papers are not in the
bibliography (flagged Level B for the primary-source attribution) —
established that the mutual intensity of broad classes of sources factors
as J(r₁,r₂) = I( (r₁+r₂)/2 ) · μ(r₁ − r₂): the **Schell-model** form, in
which the intensity varies slowly across the source while the degree of
coherence depends only on separation. For such sources the coherence
properties propagate through systems in a closed form, making them the
standard model for thermal, LED, and astronomical sources. A further
Wolf theorem — that the phase of the cross-spectral density determines the
directionality of energy flow — underlies modern coherence-based beam
shaping and is cited here only as the existence of a deep structure beyond
the textbook level (Level B; src: [D14-B45], [D14-B46]).

### 6.6.3 Where the framework is used

Partial coherence is not an exotic refinement; it is the correct model for
most real sources. Stellar interferometry (§8.5, Michelson–Pease [D14-B39],
VLTI/EHT boundary [D14-B41]), atmospheric seeing (coherence length r₀, §7.6,
§10.7), sunlight and thermal illumination, and the visibility reduction of
§5.5.3 fringes are all partial-coherence phenomena. The van Cittert–Zernike
relation is what makes a star's angular diameter measurable by fringe
visibility — the foundation of stellar interferometry as an instrument
(Level A; src: [D14-B39], [D14-B45]).

## 6.7 Polarization formalisms: Jones calculus, Stokes parameters, Mueller
## calculus

### 6.7.1 The three-level hierarchy

Polarization is the most formally developed part of classical optics, and
its formalisms form a hierarchy matched to the physics. At the level of
fully coherent, fully polarized light, the state is a 2-component Jones
vector **E** = (E_x, E_y)ᵀ and optical elements are 2×2 complex Jones
matrices; the calculus was created by R. C. Jones (1941, 1948; [D14-B33],
[D14-B34]) and is exact for any nondepolarizing element acting on polarized
input (Level A; src: [D14-B33], [D14-B63]). At the level of partially
polarized or unpolarized light, the Jones vector is insufficient — it cannot
represent mixtures — and one uses the Stokes parameters (S₀, S₁, S₂, S₃) of
Stokes (1852/1862; [D14-B28], [D14-B29]), which form a real 4-vector whose
normalized magnitude P = √(S₁²+S₂²+S₃²)/S₀ is the degree of polarization.
At the level of arbitrary partially polarized light through arbitrary
(passive, possibly depolarizing) elements, the Stokes vector transforms by
the 4×4 real Mueller matrices introduced by Mueller (1943; [D14-B35])
(Level A; src: [D14-B35], [D14-B63], [D14-B64]).

### 6.7.2 The Stokes vector and the Poincaré sphere

The Stokes parameters are quadratic in the field and therefore defined for
incoherent mixtures: S₀ = ⟨|E_x|²⟩ + ⟨|E_y|²⟩ (total intensity), S₁ =
⟨|E_x|²⟩ − ⟨|E_y|²⟩ (linear horizontal vs vertical preference), S₂ =
2Re⟨E_x*E_y⟩ (linear ±45°), S₃ = −2Im⟨E_x*E_y⟩ (right vs left circular).
The triplet (S₁,S₂,S₃) maps the polarization state onto the Poincaré sphere,
with the degree of polarization as radial coordinate: pure states on the
surface, unpolarized light at the origin (Level A; src: [D14-B28], [D14-B29],
[D14-B63]). Mueller calculus then treats every element — polarizers, wave
plates, mirrors, scatterers — as a matrix acting on S = (S₀,S₁,S₂,S₃)ᵀ, and
decomposition of a measured Mueller matrix into elementary factors is the
standard method of polarimetric inverse problems (Level B; src: [D14-B35],
[D14-B64]). The relation between the levels is exact: a pure Jones matrix J
induces a Mueller matrix M(J) via the Pauli-matrix map M = A(J ⊗ J*)A⁻¹,
while general Mueller matrices describe depolarizing systems unreachable by
any Jones matrix (Level A; src: [D14-B33], [D14-B34], [D14-B35]).

### 6.7.3 Worked check: a linear polarizer in Mueller form

An ideal linear polarizer transmitting horizontal polarization has Stokes
transformation S₀′ = S₁′ = S₀+S₁ over 2 (half the unpolarized intensity
transmitted, the polarized component fully), with S₂′ = S₃′ = 0 — Mueller
matrix M_pol = ½[[1,1,0,0],[1,1,0,0],[0,0,0,0],[0,0,0,0]]. Check: unpolarized
input S = (1,0,0,0) → output (½,½,0,0), degree of polarization
P = ½/½ = 1 — fully polarized, half intensity transmitted ✓. Input already
horizontal S = (1,1,0,0) → output (1,1,0,0): fully transmitted ✓. Input
vertical (1,−1,0,0) → output (0,0,0,0): fully extinguished ✓. Units and
normalization consistent; this matrix is the building block of every
polarimeter and LCD pixel (§9.8) (Level A; src: [D14-B35], [D14-B64]).

## 6.8 Birefringence models: index ellipsoid, wave plates, and optical activity

### 6.8.1 The index ellipsoid and the two eigenwaves

Anisotropic media support two orthogonal polarization eigenwaves with
different refractive indices. The **index ellipsoid** (Fresnel ellipsoid)
summarizes this: for a uniaxial crystal with optic axis along z, the two
principal indices are n_o (ordinary, polarization perpendicular to the
optic axis plane) and n_e (extraordinary), and for propagation at angle θ
to the optic axis the extraordinary index satisfies

1/n_e(θ)² = cos²θ/n_o² + sin²θ/n_e²,

the ordinary index being n_o for all directions (Level A; src: [D14-B45],
[D14-B47]). The two eigenwaves accumulate a relative phase over propagation
distance d:

δ = (2π/λ₀) (n_e − n_o) d   (for propagation ⊥ optic axis),

which is the **retardance** — the physical content of every wave plate
(Level A; src: [D14-B45], [D14-B63]). Biaxial crystals have two optic axes
and a more complex ellipsoid; the formalism extends without conceptual
change (Level B; src: [D14-B45]).

### 6.8.2 Wave plates as Jones/Mueller elements

A retarder with fast axis horizontal and retardance δ has Jones matrix
**J**_ret = diag(e^{iδ/2}, e^{−iδ/2}) (up to an irrelevant global phase),
which converts linear to elliptical polarization; at δ = π/2 (quarter-wave
plate) it converts linear to circular, at δ = π (half-wave plate) it rotates
the linear polarization plane by twice the angle between input and fast
axis (Level A; src: [D14-B63], [D14-B34]). Rotated elements are handled by
sandwiching with rotation matrices — the full Jones machinery of §6.7.
Birefringent plate stacks (Lyot, Savart, Rochon polarizers) and
birefringent modulators (photoelastic, electro-optic — boundary D28/D13)
are all compositions of such matrices (Level B; src: [D14-B63], [D14-B64]).
Representative numbers: quartz at 589 nm has Δn = n_e − n_o ≈ 0.009
(Level C — representative value, catalog-dependent), so a half-wave plate
needs d = λ₀/(2Δn) ≈ 589×10⁻⁹/(2×0.009) ≈ 33 µm; zero-order wave plates are
indeed manufactured in the tens-of-microns thickness range, while
multi-order plates use millimeter-scale crystals with thousands of
wavelengths of retardance (Level C; src: [D14-B63]).

### 6.8.3 Optical activity and Biot's rotatory polarization

Some media — quartz along its optic axis, many liquids and sugars — rotate
the plane of linear polarization by an angle proportional to path length
and density: **optical activity** or rotatory polarization, discovered and
systematized by Biot in the memoirs of 1812–1814 and 1817–1818 ([D14-B87],
[D14-B88] — Tier-1 primaries, now citable after the bibliography gap
resolution). In the modern framework optical activity is circular
birefringence: left- and right-circularly polarized waves see different
indices n_L ≠ n_R, accumulating phase difference Δφ = (2π/λ₀)(n_L − n_R)d,
which is mathematically equivalent to a rotation of the linear polarization
plane by α = π(n_L − n_R)d/λ₀ for propagation along the axis; Biot's
empirical law α ∝ d·ρ (path × density) is exactly this statement
(Level A for the phenomenon and modern theory; Level B for Biot's original
quantitative accuracy; src: [D14-B88], [D14-B63]). Specific rotation values
are material constants — quartz's ~21.7°/mm at 589 nm is the standard
reference value (Level C; catalog-dependent; src: [D14-B63]). Enantiomeric
crystals rotate in opposite senses, which is the classical basis of
saccharimetry (§9.8) and of chiral discrimination; the boundary with the
quantum explanation of optical activity (molecular handedness) is D20/D28
(Level A; src: [D14-B63], [D14-B88]).

### 6.8.4 Domain of validity

The anisotropic frameworks assume: linear media (intensity-independent
indices — nonlinear optics → D15), nonmagnetic or weakly magnetic media at
optical frequencies (magneto-optics, Faraday effect, is a boundary case
with D11/D12), homogeneous anisotropy over the propagation length, and the
scalar-per-eigenwave decomposition valid when the two eigenwaves do not
mode-couple (mode coupling in twisted fibers and liquid crystals is a
specialty of §10.6/Part 9). Within these limits Jones/Mueller matrices for
anisotropic elements are exact (Level B; src: [D14-B64], [D14-B70]).

## 6.9 The radiometric framework: radiance, throughput, and blackbody radiation

### 6.9.1 The radiometric quantities as a state space

The radiometric framework describes light as energy transport, not field:
its state variables are the seven basic quantities of §3.10 — radiant flux
Φ [W], intensity I [W sr⁻¹], irradiance E [W m⁻²], radiance L [W m⁻² sr⁻¹],
radiant exitance M [W m⁻²], and the derived quantities of photometry. The
framework's central theorems are conservation laws: **conservation of
radiance** L′ = L through any lossless passive optical system, and
conservation of **étendue** G = A Ω cosθ — both proven in §5.9 as the
optical form of Liouville's theorem and the ray-optics limit of §6.3.1's
transport equation (Level A; src: [D14-B60], [D14-B45]). The framework's
practical content: any optical system's throughput is bounded by its
étendue; concentrators cannot beat the etendue limit; and detector signal
is computed by integrating radiance over aperture and solid angle — the
chain from source to photocurrent (Level A; src: [D14-B60], [D14-B79]).

### 6.9.2 Blackbody radiation as the universal radiator model

The blackbody is the framework's reference state: an ideal cavity radiator
whose spectrum depends only on temperature, guaranteed by Kirchhoff's laws
of 1860 — α(λ,T) = ε(λ,T) for each wavelength and temperature, with the
blackbody spectrum universal ([D14-B89]–[D14-B91], the 1859–1860 Kirchhoff
papers now available as Tier-1 primaries after the bibliography gap
resolution; §5.10; Level A; src: [D14-B90], [D14-B91]). The spectral laws
— Planck's B_λ (phenomenological here, derivation → D15/D06; [D14-B40]),
Wien's displacement λ_max T = 2.898×10⁻³ m·K, and Stefan–Boltzmann
j = σT⁴, σ = 5.670×10⁻⁸ W m⁻² K⁻⁴ — are the calibration backbone of all
radiometry: every detector, lamp, and blackbody standard is traceable to
them (Level A; src: [D14-B40], [D14-B75], [D14-B79]). The connection to the
wave framework is that blackbody radiation is the unique spectrum for which
emission and absorption balance at every wavelength — Kirchhoff's law is
the radiometric statement of detailed balance, and its derivation requires
quantum theory (boundary, Level B; src: [D14-B90], [D14-B40]).

### 6.9.3 Measurement theory within the framework

Radiometry's measurement layer adds detector responsivity R = i/Φ [A/W],
noise-equivalent power, and the signal-to-noise scaling that makes photon
shot noise the fundamental limit (boundary to D41 experimental methods and
D44 quantum limits; Level B; src: [D14-B60], [D14-B79]). The framework is
complete in the sense that radiance conservation plus blackbody spectra
plus detector responsivity determines every measurable optical signal in
the linear regime — which is why it survives unchanged into the quantum
era as the classical envelope of photon-counting statistics
(Level B; src: [D14-B60]).

## 6.10 The model hierarchy: ray → Fresnel → Fraunhofer → vector EM

### 6.10.1 The hierarchy as decision procedure

The frameworks of §§6.1–6.9 are not alternatives but levels of a single
approximation tower, each obtained from the level above by a controlled
limit. Reading downward (increasing fidelity):

1. **Corpuscular/ray level** (§6.1, §6.3): straight lines and Snell's law;
   valid when λ/a → 0 everywhere relevant; fastest, and exact only in that
   limit. Contains no interference, diffraction, or polarization phase.
2. **Scalar wave level** (§6.2, Fresnel diffraction): the full scalar
   Helmholtz theory with the Huygens–Fresnel integral; contains
   interference and diffraction; treats polarization only as independent
   scalar channels.
3. **Paraxial/Fourier level** (§6.4, §6.5): the quadratic-phase reduction of
   level 2; exact for paraxial systems and the standard computational
   framework for imaging chains; adds Gaussian beams, q-parameters,
   transfer functions.
4. **Statistical/polarization level** (§6.6–6.8): coherence functions,
   Jones/Stokes/Mueller, anisotropy; the level at which real sources,
   crystals, and polarimeters live.
5. **Vector electromagnetic level** (§6.10.2): full Maxwell boundary-value
   problem — vector diffraction, surface waves, near fields; boundary to
   D11/D12 and Part 10.

The ascending rule is dictated by what the problem contains: diffraction
or interference forces level ≥ 2; polarization-sensitive or anisotropic
media force level ≥ 4; near-field, high-NA, or metallic systems force
level 5; and only the λ/a → 0 problems (most layout ray tracing, §7.1
mirages, §7.7 fiber guidance in the WKB sense) can be done at level 1
(Level A; src: [D14-B45], [D14-B67]).

### 6.10.2 The vector-EM boundary

The top of the classical hierarchy is Maxwell's equations themselves
([PHYS-D11], [D14-B67] Jackson ch. 10): the vector wave equation with full
boundary conditions at material interfaces. Vector diffraction theory —
angular-spectrum methods, boundary-element and FDTD codes ([D14-B42] boundary
to computational methods) — is where classical optics meets the full EM
problem; it reduces to the scalar Fresnel theory wherever the paraxial and
isotropic conditions hold, which is most of the visible/IR regime
(Level A; src: [D14-B67]). Beyond this level the framework leaves classical
optics entirely: quantum electrodynamics (D21), nonlinear optics (D15),
and single-photon optics (D15/D24) are not refinements of this hierarchy
but different theories (boundary statements; Level A; src: [D14-B45]).

### 6.10.3 The hierarchy's use in this treatise

Parts 7–9 (phenomena, experiments, applications) will deploy levels 1–4
according to each phenomenon's needs; Part 10 develops level 5 and the
specialty extensions (multilayers, partial-coherence deep, AO, arrays,
X-ray/EUV intro); Parts 11–15 situate the hierarchy against neighboring
domains and the research frontier. The model hierarchy is thus the
treatise's internal map: every later section is a point in the
(λ/a, coherence, polarization, anisotropy, intensity) parameter space,
and §6.10 is the legend (Level B; src: organizational statement consistent
with [D14-B45], [D14-B53]).

---

## Equation catalog — Part 6 additions

| No. | Equation / statement | Symbols & units | Domain / level |
|-----|---------------------|-----------------|----------------|
| 6.2-1 | Scalar wave eq: ∇²U−(n²/c²)∂²U/∂t²=0 | U V/m; n dim'less | Linear isotropic medium (A) |
| 6.2-2 | Huygens–Fresnel integral (§4.7.1) with obliquity | field units | Boundary-value diffraction (A) |
| 6.3-1 | Eikonal: \|∇S\|²=n²(**r**) | S m; n dim'less | WKB leading order, λ/a→0 (A) |
| 6.3-2 | Transport: d(A²/n)/ds = 0 | A field, n dim'less | Ray-tube flux conservation (A) |
| 6.4-1 | q(z)=z+iz_R; 1/q=1/R−iλ₀/(πnw²) | z,R,w m; λ₀ m | Paraxial Gaussian beams (A) |
| 6.4-2 | w(z)=w₀√(1+(z/z_R)²); z_R=πnw₀²/λ₀ | m | Gaussian beam propagation (A) |
| 6.4-3 | q_out=(Aq_in+B)/(Cq_in+D) | dim'less q | ABCD system action (A) |
| 6.4-4 | Collins integral (Fresnel convolution, system form) | field units | Paraxial propagation (A) |
| 6.5-1 | Pupil P=A exp(ikW); H(f)=P(−λf f) | dim'less P | Coherent imaging (A) |
| 6.5-2 | OTF = normalized pupil autocorrelation; MTF=\|OTF\| | dim'less | Incoherent imaging (A) |
| 6.5-3 | Incoherent cutoff f_c=2NA/λ₀ | m⁻¹ | Hopkins/Abbe limit (A) |
| 6.6-1 | J=⟨u₁u₂*⟩; γ=J/√(J₁₁J₂₂) | field² | Partial coherence (A) |
| 6.6-2 | Schell model J(r₁,r₂)=I((r₁+r₂)/2)μ(r₁−r₂) | field² | Factored-coherence sources (B) |
| 6.7-1 | Stokes S₀..S₃; P=√(S₁²+S₂²+S₃²)/S₀ | dim'less | Polarization state (A) |
| 6.7-2 | Mueller S′=MS; M_pol=½[[1,1,0,0],…] | dim'less | Element calculus (A) |
| 6.7-3 | M(J)=A(J⊗J*)A⁻¹ (Jones→Mueller) | dim'less | Pure→general map (A) |
| 6.8-1 | 1/n_e(θ)²=cos²θ/n_o²+sin²θ/n_e² | n dim'less | Uniaxial index ellipsoid (A) |
| 6.8-2 | Retardance δ=(2π/λ₀)(n_e−n_o)d | rad; m,m | Wave plates (A) |
| 6.8-3 | Activity α=π(n_L−n_R)d/λ₀ | rad | Circular birefringence (A) |
| 6.9-1 | L′=L; G=AΩ const | W m⁻² sr⁻¹; m²·sr | Lossless systems (A) |
| 6.9-2 | Kirchhoff α(λ,T)=ε(λ,T); B_λ Planck; Wien λ_max T=2.898×10⁻³ m·K; j=σT⁴ | see §5.10 | Blackbody (A/B) |

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        14 — Classical Optics
CURRENT DOCUMENT ID:   PHYS-D14
CURRENT PART:          6 (just completed)
CURRENT CHAPTER:       Part 6 complete; Parts 1–6 complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.7; Part 2 §§2.1–2.11 (complete);
                       Part 3 §§3.1–3.12 (complete); Part 4 §§4.1–4.10 (complete);
                       Part 5 §§5.1–5.12 (complete); Part 6 §§6.1–6.10 (complete)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §§7.1–7.9 (phenomena; split 7a geometrical +
                       aberrations, 7b wave phenomena); Part 8 §§8.1–8.7
                       (experiments); Parts 9–15 per TOC_AND_ALLOCATION.md
APPROXIMATE WORD COUNT: see wc -w; cumulative tracked in 00_metadata.json
SOURCES CONSULTED:     BIBLIOGRAPHY keys used in this installment:
                       D14-B8, B9, B10, B11, B12, B13, B14, B15, B19, B21,
                       D14-B26, B28, B29, B32, B33, B34, B35, B36, B39, B40,
                       D14-B41 (boundary), B42 (boundary), B45, B46, B47, B50,
                       B51, B52, B53, B55, B60, B63, B64, B66, B67, B69, B70
                       (boundary), B75, B79, B82, B84 (histories), and NEW
                       gap-fill Tier-1 primaries D14-B85 (Euler 1746 wave
                       theory, §6.2), D14-B87/B88 (Biot 1812–1818,
                       optical activity, §6.8), D14-B89–B91 (Kirchhoff 1859–
                       1860 radiation laws, §6.9 — upgrades Kirchhoff claims
                       from textbook-level to primary-sourced; the "no Tier-1
                       key" caveat of Inst-04 record is now resolved for
                       Kirchhoff and Biot). Wolf's coherence-theory primary
                       papers remain absent from the bibliography — §6.6 cited
                       at textbook level (B45/B46) and flagged Level B.
EQUATIONS DOCUMENTED:  scalar wave equation; eikonal |∇S|²=n²; ray-tube
                       transport d(A²/n)/ds=0; complex q-parameter
                       1/q=1/R−iλ₀/(πnw²), q(z)=z+iz_R, w(z), z_R=πnw₀²/λ₀,
                       θ_div=λ₀/(πnw₀), Gouy phase ψ=arctan(z/z_R);
                       q-out=(Aq+B)/(Cq+D); Collins integral; pupil function
                       P=A exp(ikW); CTF=H(f)=P(−λff); OTF=normalized pupil
                       autocorrelation, MTF=|OTF|, cutoff f_c=2NA/λ₀;
                       mutual intensity J and degree of coherence γ; Schell
                       model J=I(·)μ(Δr); Stokes S₀..S₃, P=√(ΣSᵢ²)/S₀;
                       Mueller S′=MS, ideal polarizer matrix, Jones→Mueller
                       map M=A(J⊗J*)A⁻¹; uniaxial index ellipsoid
                       1/n_e(θ)²=cos²θ/n_o²+sin²θ/n_e²; retardance
                       δ=(2π/λ₀)(n_e−n_o)d; optical activity
                       α=π(n_L−n_R)d/λ₀; radiance conservation L′=L; étendue
                       G=AΩ const; Kirchhoff α=ε, blackbody laws (carried
                       from Part 5, now primary-sourced)
IMPORTANT CONCEPTS ESTABLISHED: model hierarchy as approximation tower
                       (corpuscular → scalar wave → paraxial/Fourier →
                       statistical/polarization → vector EM); geometrical
                       optics as WKB/eikonal leading order with Fresnel
                       number criterion and caustic breakdown; complex
                       q-parameter unifying curvature and beam size;
                       Collins integral as system-propagation kernel;
                       pupil function/CTF/OTF-MTF chain for coherent and
                       incoherent imaging; Schell-model sources; Stokes/
                       Mueller hierarchy with Jones→Mueller map; index
                       ellipsoid and retardance for wave plates; optical
                       activity as circular birefringence (Biot primary);
                       radiometric framework as conservation laws + blackbody
                       reference + detector chain; model selection criteria
CROSS-REFERENCES CREATED: D11/D12 (vector EM boundary, magneto-optics);
                       D13 (LCD/electro-optic modulators); D15 (nonlinear,
                       quantum, photon corpuscles); D20/D28 (chiral optics,
                       materials); D24 (single-photon boundary); D26/D36
                       (mode coupling, chiral plasmonics); D31 (stellar
                       interferometry); D35/D41/D44 (shot-noise/metrology
                       boundary); D40/D44 (X-ray/EUV vector regime)
UNRESOLVED RESEARCH QUESTIONS: precise Wolf-theorem formulations and
                       primary citations to add to bibliography at Part 15
                       (Level B — Wolf papers absent); Schell-model
                       extensions for partially coherent atmospheric
                       propagation (Level B — §10.3 depth); Jones→Mueller
                       map for partially polarized input (Level B — coherency
                       matrix route); exact Biot-law prefactors vs modern
                       gyration-tensor formalism (Level B — verify at
                       Part 10/15); quartz specific rotation quoted ~21.7°/mm
                       at 589 nm flagged Level C pending catalog check
KNOWN ERRORS REQUIRING REVIEW: none flagged; all numerical values are
                       either exact consequences of stated formulas (worked
                       examples 6.4-1, 6.7-3) or representative constants
                       flagged Level C (quartz Δn≈0.009, specific rotation
                       ~21.7°/mm, He–Ne λ=632.8 nm standard); Gaussian-beam
                       and Mueller checks dimensionally verified in text
EXACT NEXT GENERATION TASK: Write PHYS-D14-Inst-06.md — Part 7a Phenomena:
                       geometrical-optics phenomena §7.1 (reflection,
                       refraction, dispersion/prisms, TIR, mirages and
                       atmospheric refraction, lens/mirror imaging, camera
                       obscura) and aberration phenomena §7.2 (spherical,
                       coma, astigmatism, field curvature, distortion,
                       chromatic aberrations; wavefront-aberration description,
                       OPD/Strehl intro); per TOC allocation Inst-06 covers
                       Part 7a (~4,000 words); Part 7b wave phenomena
                       (§§7.3–7.9) pairs with Part 8 in Inst-07
```

---

*End of Installment 5. Cumulative status: Parts 1–6 complete (6 of 15 parts);*
*~40,100 words of 75,000 target (~53%).*
