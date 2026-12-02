---
title: "PHYSICS DOMAIN 14 — CLASSICAL OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/installments/PHYS-D14-Inst-06.md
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
actual_word_count: "7,295 (this installment; cumulative updated in metadata)"
completion_status: "IN PROGRESS — Installment 6 of 10 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Installments 1–5 assumed: the laws of Part 5 (Fermat, Snell,"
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
ACTUAL WORD COUNT:      7,295 (this installment; cumulative updated in metadata)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 10 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 1–5 assumed: the laws of Part 5 (Fermat, Snell,
                        Fresnel coefficients, imaging equations, resolution criteria,
                        radiometric laws), the paraxial/Fourier/partial-coherence/
                        polarization/radiometric frameworks of Part 6, the wave and
                        ray equations of Part 4, and the terminological distinctions
                        of Part 3. Nothing here exceeds that; aberration *derivation*
                        (Seidel theory, Zernike expansion mechanics) is developed to
                        the TOC's Part-7 depth, with the formal theory deferred to
                        Part 10.4.
PRIMARY SUBJECTS:       Part 7a — geometrical-optics phenomena (reflection and
                        specular/diffuse surfaces; refraction and deviation;
                        dispersion and prism phenomena; total internal reflection;
                        mirages and atmospheric refraction; lens and mirror imaging
                        phenomena; the camera obscura) and aberration phenomena
                        (spherical, coma, astigmatism, field curvature, distortion,
                        chromatic aberrations; wavefront-aberration description,
                        OPD and Strehl introduction)
RELATED DOMAINS:        PHYS-D03, PHYS-D06, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D15,
                        PHYS-D28, PHYS-D31, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D40,
                        PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Ray optics in inhomogeneous media (ray equation);
                        Snell-law geometry; prism deviation and dispersion
                        derivatives; gradient-index ray curvature; thin-lens power
                        and LCA scaling; Seidel aberration functional forms
                        (W ∝ pupil powers × field powers); OPD-to-transverse-error
                        relations; Strehl-ratio approximation
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Alhazen *Kitāb al-Manāẓir* (~1021); Descartes *Dioptrique*
                        (1637); Fermat posthumous papers (~1660s); Newton *Opticks*
                        (1704); Huygens *Traité* (1690); Euler 1746; Young 1801–1804;
                        Malus 1809; Brewster 1833; Fresnel memoirs 1816–1827;
                        Fraunhofer 1821–1823; Airy 1835; Schwarzschild 1905
SECONDARY SOURCES:      Born & Wolf; Hecht; Pedrotti; Smith; Geary; Kidger;
                        Greivenkamp; Goodman; Mahajan; Malacara; Wyant & Creath;
                        Minnaert; Lipson; Sommerfeld; Sabra; Cantor
KNOWN LIMITATIONS:      Parts 7b–15 pending; Part 7a develops phenomena at the TOC's
                        geometrical depth — wave-optical interference phenomena
                        (§§7.3–7.5), scattering (§7.6), fibers (§7.7), radiometric
                        phenomena (§7.8), and instrument phenomena (§7.9) deferred
                        to Inst-07; Seidel/Zernike aberration *derivation* and
                        aberration balancing are flagged to Part 10.4 (§10.4);
                        atmospheric-refractivity constants and glass dispersion
                        values are representative, flagged Level C; Schwarzschild's
                        aberration theory is cited at monograph level (B20) with
                        textbook exposition (B49/B55/B58)
NEXT INSTALLMENT:       PHYS-D14-Inst-07.md (Part 7b — wave phenomena §§7.3–7.9 +
                        Part 8 — Experiments §§8.1–8.7)
```

**Installment:** 06 · **Parts covered:** Part 7a — Physical Phenomena & Mechanisms,
§§7.1–7.2 (geometrical-optics phenomena; aberration phenomena) · **Evidence
classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM S2;
Citations restricted to keys in `plan/BIBLIOGRAPHY.md`. Bibliography-gap status
carried from Inst-05: B85–B92 Tier-1 primaries available; Wolf's coherence primary
papers remain absent — §7.8's coherence-dependent phenomena will be flagged when
reached; Kirchhoff/Biot items remain primary-sourced but are not needed here.

**Scope note.** Part 7 is the treatise's phenomenological core: Parts 4–6 built
the machinery (equations, frameworks, model hierarchy); Part 7 asks what that
machinery *does* — which observable phenomena each model level predicts, under
what conditions, and with what quantitative signatures. Part 7a covers the two
halves of that question that live entirely inside the geometrical-optics level
of the §6.10 hierarchy: the ray phenomena of §7.1, where light propagates,
bends, disperses, and images without interference or diffraction; and the
aberration phenomena of §7.2, where real optical systems fail to reproduce the
paraxial ideal — the failure modes that every instrument designer, optician,
and astronomer must recognize. Wave phenomena (interference, diffraction,
polarization, scattering, fiber guidance, radiometry, instruments) fill §7.3–
7.9 in the next installment. A methodological point governs the whole part:
every phenomenon below is stated first as an observation, then as a mechanism,
then as a quantitative law — the three-layer structure that Part 3's
terminology distinctions made necessary, since "refraction," "dispersion," and
"aberration" are words that are routinely confused with each other and with
"diffraction."

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

## 7.1 Geometrical optics phenomena

### 7.1.1 Reflection: specular and diffuse surfaces

The most elementary optical phenomenon — light returning from a surface —
splits immediately into two observational classes that share one law but
produce entirely different images. **Specular (regular) reflection** occurs
when surface irregularities are small compared with the wavelength; the
reflected rays preserve the angular relation θ_r = θ_i of §5.1 and form a
coherent mirror image. **Diffuse reflection** occurs when the surface
scatters incident light into many directions; the law of reflection still
holds *locally* at every surface element, but the normal directions vary
randomly across the surface, so the macroscopic result is an extended,
non-image-forming return of light (Level A; src: [D14-B43], [D14-B45]).

The distinction is quantitative, not categorical. A surface of RMS roughness
σ produces specular reflection while σ ≲ λ/(8 cos θ_i) in the Rayleigh
criterion sense — the same order-of-magnitude as the §5.6 diffraction
condition — and progressively loses specular intensity as roughness grows,
transferring energy into diffuse scatter (Level B; the precise BRDF-based
treatment is deferred to §10.10 and boundary D40 materials). Everyday
examples fix the scale: polished glass (σ ~ nm) is specular; ground glass
(σ ~ μm) is diffuse for visible light; a wall painted with matte pigment
(σ ~ tens of μm) is completely diffuse at all visible wavelengths. At
grazing incidence even rough surfaces recover partial specularity — the
familiar "glare path" on a wet road — because the effective roughness
projected along the ray direction shrinks as cos θ_i (Level B; src:
[D14-B45], [D14-B61]).

The *phenomenon* worth recording at this level is not the law itself but its
consequences: specular reflection conserves the angular structure of the
incident beam (hence images), while diffuse reflection destroys angular
structure while conserving total reflected flux. This is why mirrors and
calibrated diffuse reflectors (Spectralon-type, §5.9 Lambertian surfaces)
play opposite roles in photometry — the former transports radiance, the
latter destroys directionality while preserving hemispherical flux
(Level B; src: [D14-B60], [D14-B61]). Fresnel's coefficients of §5.2 refine
the picture: reflectance is polarization- and angle-dependent even for a
perfect specular surface, reaching unity at grazing incidence for both
polarizations — the reason reflections off water and glass become bright and
polarized at low angles (§7.5) (Level A; src: [D14-B15], [D14-B63]).

**FIGURE 7.1-1 — Reflection geometry and the specular/diffuse distinction.**
Schematic (not to scale). Panel (a): specular reflection from a smooth
surface — incident and reflected rays symmetric about the surface normal,
forming a virtual image behind the mirror; the reflected wavefront preserves
phase front planarity. Panel (b): diffuse reflection — the same incident
beam encountering a surface with random micro-normal orientations; each
facet obeys θ_r = θ_i locally, but the ensemble scatters light over a broad
angular distribution (Lambertian in the ideal limit). Panel (c): the
intermediate regime — partially specular (glossy) reflection showing both a
mirror component and a diffuse halo, with the specular fraction decreasing
as surface RMS roughness σ exceeds ~λ/8. The figure encodes the
roughness-vs-wavelength criterion that separates image-forming from
flux-averaged reflection (Level B; src: [D14-B43], [D14-B45], [D14-B61]).

### 7.1.2 Refraction and ray deviation

Refraction — the change in propagation direction at an interface between
media of different index — is the second great ray phenomenon, governed by
the same stationarity that produced Snell's law in §5.1: the conserved
quantity at a flat interface is the tangential component of the wavevector,
n₁ sin θ₁ = n₂ sin θ₂ (Level A; src: [D14-B9] Newton's corpuscular account,
[D14-B10] Huygens' construction, [D14-B15] Fresnel's derivation, [D14-B82]).
The *phenomenological* content of refraction, however, is richer than the
law itself:

- **Deviation.** A ray crossing a single interface deviates by
  δ = θ₁ − θ₂ (with sign conventions of §4.2). The deviation is zero at
  normal incidence, grows monotonically with incidence angle, and changes
  sign depending on whether n increases or decreases along the ray. For a
  ray entering a denser medium (n₂ > n₁) the ray bends toward the normal;
  exiting to a rarer medium it bends away (Level A; src: [D14-B43]).
- **Angle-dependent throughput.** Because δ depends on θ₁, a parallel beam
  through a flat interface remains parallel but displaced; through a
  prism (§7.1.3) the deviation becomes wavelength-dependent — dispersion.
- **Total internal reflection.** When n₁ > n₂ and θ₁ exceeds the critical
  angle, no transmitted ray exists (§7.1.4); the phenomenon is the single
  most exploited ray effect in optical technology (Level A; src: [D14-B15]).

Refraction is also the mechanism behind the everyday observation that a
straight stick appears bent at the water surface, that objects seen through
a glass slab are displaced (not magnified) along the line of sight, and that
a pool looks shallower than it is — the apparent depth of water is reduced
by the factor n_water/n_air ≈ 4/3 for near-normal viewing, because rays
exiting the surface bend away from the normal and the eye traces them back
to a virtual image closer to the surface (Level A; src: [D14-B43], [D14-B45]).
These are pure geometrical-optics phenomena: no interference, no
diffraction, no coherence requirement — only Snell's law applied to
extended objects.

### 7.1.3 Dispersion and prism phenomena

**Dispersion** is the phenomenon that the refractive index depends on
wavelength — n = n(λ) — so that a prism or any refracting element bends
different colors through different angles (Level A; src: [D14-B16]
Fraunhofer, [D14-B9] Newton's spectrum, §5.11 for the dispersion relation).
The observable consequences organize into three classes:

- **Angular dispersion** dθ/dλ: the fan of colors emerging from a prism or
  grating. For a prism at minimum deviation the result is worked below.
- **Lateral dispersion**: the spatial separation of colors at a screen,
  proportional to propagation distance times angular dispersion.
- **Temporal dispersion** (group-delay spread): the pulse-broadening
  consequence of n(λ) acting on a finite bandwidth — the group-index
  n_g = n − λ dn/dλ of §5.11; geometrically it is what limits prism-pair
  pulse compressors and fiber transmission (boundary to §7.7 and D15
  ultrafast optics; Level B; src: [D14-B46], [D14-B69]).

**The prism as a quantitative system.** A prism of apex angle A and index n
refracts a ray through a total deviation δ related to the refraction angles
r₁, r₂ at the two faces by r₁ + r₂ = A and δ = (θ₁ − r₁) + (θ₂ − r₂). At
**minimum deviation** the ray passes symmetrically (r₁ = r₂ = A/2,
θ₁ = θ₂), giving the compact result

sin((δ_min + A)/2) = n sin(A/2),   dδ/dn = 2 sin(A/2) / cos((δ_min + A)/2),

the second expression being the prism's *angular dispersion per unit index
change* at minimum deviation — the figure of merit that makes prisms
spectroscopic elements despite their modest resolving power compared with
gratings (§5.7) (Level A; src: [D14-B16], [D14-B52]).

**WORKED EXAMPLE 7.1-1 — Deviation and dispersion of a crown-glass prism.**
*Given:* a prism of apex angle A = 60.00°, operated at minimum deviation,
made of crown glass with representative indices n_d = 1.5200 (589 nm),
n_F = 1.5240 (486 nm), n_C = 1.5160 (656 nm) — representative values
flagged Level C pending catalog verification at Part 13. *Find:* the
minimum deviation for the d-line, the angular dispersion between the F and
C lines, and the consistency check on the glass's Abbe number.

*Step 1 — minimum deviation.* sin((δ_min + A)/2) = n_d sin(A/2) = 1.5200 ×
sin 30° = 0.7600. Hence (δ_min + A)/2 = arcsin(0.7600) = 49.462° and

δ_min = 2(49.462°) − 60.00° = 38.924°.

*Unit check:* arcsin of a dimensionless quantity gives an angle; degrees
throughout. *Step 2 — angular dispersion.* At minimum deviation

dδ/dn = 2 sin(A/2)/cos((δ_min+A)/2) = 2(0.5000)/cos(49.462°)
      = 1.0000/0.64987 = 1.5387   [dimensionless; rad of deviation per
        unit change of n — equivalently rad per unit n since δ and n are
        both dimensionless ratios].

Δδ(F→C) = 1.5387 × (n_F − n_C) = 1.5387 × 0.0080 = 0.012310 rad.
Converting: 0.012310 rad × (180°/π) = 0.012310 × 57.2958 = 0.7054°.
So the F-line (blue) deviates about 0.71° more than the C-line (red) —
the visible spectrum spread of a 60° crown prism at minimum deviation
(Level A for the formula; Level C for the glass constants).

*Step 3 — Abbe-number consistency check.* V_d = (n_d − 1)/(n_F − n_C) =
0.5200/0.0080 = 65.0 — consistent with a crown glass of Abbe number ~65
(e.g., BK7-class, V ≈ 64), confirming the representative constants are
mutually consistent (Level C; BK7 values to be verified at Part 13).

*Interpretation.* The 0.705° separation is angular; at a screen 1 m from
the emergent face the F–C lines are separated laterally by
L·tan(Δδ) ≈ 1.000 m × 0.01230 = 12.3 mm — a substantial visible spread,
which is why prisms were the spectroscopic instruments of the 19th century
([D14-B16] Fraunhofer) and why modern spectrometers reserve prisms for
pre-dispersion while gratings provide the resolving power (§5.7). The
same mechanism explains rainbows — refraction into and out of water
droplets with one internal reflection, dispersion separating colors — a
wave-interference-modified phenomenon deferred to §7.6's scattering
discussion (Level B; src: [D14-B68] Minnaert, [D14-B9]).

**Prism types and their ray phenomena.** Beyond the dispersing prism: the
**deviating prism** redirects beams without intended dispersion (used for
beam steering and in binoculars); the **Pellin–Broca** and constant-
deviation prisms hold δ fixed while scanning wavelength by rotating the
prism (Level B; src: [D14-B52]); and prism *pairs* arranged for zero net
dispersion at chosen wavelengths form the basis of achromatic beam
expanders — the ray-level ancestor of achromatic lens design (§7.2.6)
(Level B; src: [D14-B49], [D14-B50]).

### 7.1.4 Total internal reflection

When a ray in a denser medium strikes an interface to a rarer medium at
incidence θ₁ > θ_c = arcsin(n₂/n₁), Snell's law has no real solution: the
transmitted wave becomes evanescent (κ = k₀√(n₁²sin²θ₁ − n₂²), §5.2) and
*all* incident power is reflected (Level A; src: [D14-B15], [D14-B43]).
The phenomenological signatures:

- **Perfect mirror at high index contrast.** Unlike metallic reflection,
  TIR reflects 100% of power (in the lossless limit) and adds no wavefront
  error — the reason TIR prisms outperform silvered surfaces in binoculars,
  periscopes, and camera viewfinders (Level A; src: [D14-B49]).
- **Critical-angle magnitudes.** For crown glass (n ≈ 1.52) to air,
  θ_c = arcsin(1/1.52) = 41.1°; for water (n ≈ 1.333) to air,
  θ_c = arcsin(1/1.333) = 48.8°; for diamond (n ≈ 2.4, Level C
  representative) θ_c ≈ 24.6° — the geometric origin of diamond's
  "fire" and brilliance (Level B; src: [D14-B43], [D14-B68]).
- **Wave-optical corrections.** The ideal step at θ_c is rounded by
  diffraction and by the Goos–Hänchen lateral shift of the reflected beam
  — a wave phenomenon (§7.3) that reveals TIR is not literally a surface
  event (Level B; src: [D14-B45]; Goos–Hänchen detail deferred to §7.5/
  Part 10).
- **TIR as confinement.** The same inequality n₁ > n₂ that produces TIR at
a planar interface produces waveguide guidance when the denser region is
surrounded — the principle of every optical fiber (§7.7) and of
whispering-gallery resonators (§7.7/§10.6) (Level A; src: [D14-B69],
[D14-B70]).

TIR also produces characteristic *phenomena*: the bright line at the edge
of a swimming pool seen from below at grazing angles; the sparkle of
diamond; total internal reflection in prism binoculars; and, inverted, the
window through which divers see the "Snell's window" — a compressed
hemisphere of the outside world — because rays from air arrive within the
critical cone (Level B; src: [D14-B68]).

### 7.1.5 Mirages and atmospheric refraction

The atmosphere is a continuous gradient-index medium: refractive index
decreases with altitude as density falls (n − 1 ≈ 2.9 × 10⁻⁴ at sea level,
Level C representative), and temperature gradients modulate it strongly
near the ground (Level B; src: [D14-B68] Minnaert). The ray equation of
§4.4.2, d/ds(n dr/ds) = ∇n, then predicts curved rays — and curved rays
produce the most familiar atmospheric optical phenomena:

- **Inferior mirage (hot-road mirage).** Strong heating of the ground
  creates a steep negative temperature gradient — hot, less-dense air near
  the surface — so n increases with height. Rays from the sky traveling
  downward toward the road bend *upward* (toward higher n) and reach the
  eye as if reflected from a water surface. The "water" is a virtual image
  of the sky, not a reflection; the same mechanism produces the looming
  and towering of distant objects over hot terrain and the fata-morgana
  distortions of coastal mirages (Level B; src: [D14-B68], [D14-B66]).
- **Superior mirage and looming.** In temperature inversions (cold air
  below warm air, common over sea and in polar regions) n decreases with
  height more weakly or reverses sign locally; rays bend downward and
  distant objects can appear *above* their geometric position — the
  "looming" that made ships appear floating over the horizon, and the
  Novaya Zemlya effect that let Arctic explorers see around the Earth's
  curvature by several degrees (Level B; src: [D14-B68]).
- **Continuous refraction of celestial objects.** Even in a standard
  atmosphere, atmospheric refraction lifts every celestial object toward
  the zenith by an amount ≈ (n−1)·tan z for zenith distance z — about
  34 arcminutes at the horizon (where the simple formula diverges and
  detailed ray tracing is required) and ~1 arcminute at z = 45°
  (Level B; src: [D14-B68]). This is why the Sun and Moon appear as
  ellipses at rising/setting (differential refraction compresses the
  vertical diameter) and why astronomical refraction must be corrected in
  every positional measurement (boundary to D31; Level B; src: [D14-B68],
  [D14-B78]).

The quantitative framework is the ray equation in a spherically symmetric
atmosphere with n = n(h); because the atmosphere is horizontally
stratified, Bouguer's invariant r·n·sin ψ = const (ψ = zenith angle of the
ray) replaces Snell's law in integral form, exactly as it does for fiber
and graded-index problems (§7.7, §10.6) (Level A; src: [D14-B66],
[D14-B68]). The mirage is thus the two-dimensional (vertical) analogue of
the fiber's guided ray — same equation, different boundary conditions —
a pleasing instance of the model hierarchy's unity.

### 7.1.6 Lens and mirror imaging as phenomena

The imaging phenomena of §5.3–5.4, restated as *observables*: a converging
lens or concave mirror produces a **real image** (rays actually converge;
can be projected) on the opposite side for objects beyond the focal point,
and a **virtual image** (rays diverge as if from a point; cannot be
screened) for objects inside the focal length; a diverging lens or convex
mirror always produces an upright virtual image (Level A; src: [D14-B43]).
The measurable quantities:

- **Lateral magnification** m = −s′/s (negative = inverted); angular
  magnification of a telescope M = −f_o/f_e; microscope angular
  magnification governed by the Abbe construction (instrument details →
  §7.9 and Part 9).
- **Image brightness and étendue.** Radiance conservation (§5.9, §6.9)
  fixes what no lens can do: concentrating light onto a smaller image
  increases irradiance only at the cost of angular spread — the
  conservation of G = AΩ that makes "light-gathering power" of a telescope
  an aperture statement, not a magnification statement (Level A; src:
  [D14-B60]).
- **The parabolic ideal.** A spherical mirror suffers spherical aberration
  (§7.2.2); the paraboloid is the exact stigmatic figure for axial
  point-to-point imaging — the geometric reason all large reflecting
  telescopes are parabolic (Level A; src: [D14-B49], [D14-B26] Abbe's
  sine-condition context).

These phenomena are where geometrical optics earns its keep: every
statement above is exact in the λ/a → 0 limit and computationally trivial
— which is why lens-design software (§4.10, [D14-B50], [D14-B51]) still
begins every design with ray tracing before wave-optical refinement
(Level B; src: [D14-B52], [D14-B53]).

### 7.1.7 The camera obscura as imaging phenomenon

The pinhole image — the oldest quantitative imaging phenomenon, analyzed
experimentally by Alhazen (~1021, [D14-B3]) and given its retinal
interpretation by Kepler (1604, [D14-B4]) — deserves restatement as a
*mechanism*, because its physics is pure geometry plus diffraction:

Each point of an extended object sends rays through the aperture; the
image on the screen is the superposition of all pinhole images, inverted,
with blur determined by the aperture diameter d and the object–screen
geometry: geometric blur ≈ d·(s′/s) on the image side, while diffraction
spreads each point by ~λ s′/d (Level A; src: [D14-B3], [D14-B4], [D14-B53]).
The optimum aperture balances the two: minimizing d·s′/s + λs′/d gives
d_opt ~ √(λ s s′/(s+s′)) — a problem whose solution is the same trade-off
that defines the optimum pinhole camera and, in disguise, the depth of
field of every lens (§7.2 aberration context; Level B; src: [D14-B53]).
The camera obscura's historical role (artist's aid, Kepler's retinal
image, the basis of the photographic camera) is documented in §2; here the
phenomenological point is that even the simplest imaging device already
contains the full ray-optics content — projection, inversion,
finite-aperture blur, and the diffraction correction that ray theory
cannot supply (Level B; src: [D14-B3], [D14-B4]).

### 7.1.8 Summary: phenomena at the geometrical level

Table 7.1-1 collects the phenomena of §7.1 with their governing statements
and model level. The pattern is uniform: each is a *consequence* of the
eikonal/Snell framework of §6.3, exact in the λ/a → 0 limit, and already
documented as law in Part 5 — Part 7's contribution is the phenomenon-first
organization and the identification of where wave corrections enter
(diffraction blur, Goos–Hänchen, evanescent penetration, atmospheric
refraction fine structure).

**Table 7.1-1 — Geometrical-optics phenomena.**

| Phenomenon | Observable | Governing relation | Level |
|---|---|---|---|
| Specular reflection | Mirror image | θ_r = θ_i; Fresnel R(θ,pol) | A |
| Diffuse reflection | Non-image return | Local θ_r=θ_i + roughness σ≳λ | A/B |
| Refraction/deviation | Bent ray, displaced image | n₁sinθ₁ = n₂sinθ₂; δ=θ₁−θ₂ | A |
| Dispersion/prism | Fan of colors | δ_min relation; dδ/dn = 2sin(A/2)/cos((δ+A)/2) | A (glass consts C) |
| Total internal reflection | Bright mirror, Snell's window | θ_c = arcsin(n₂/n₁); evanescent κ | A |
| Mirages/atmospheric refraction | Inverted/looming images | Ray eq. in n(h); Bouguer invariant | B |
| Lens/mirror imaging | Real/virtual, inverted/upright | 1/s+1/s′=1/f; m=−s′/s | A |
| Camera obscura | Inverted dim image | Pinhole geometry + λs′/d blur | A/B |

---

## 7.2 Aberration phenomena

### 7.2.1 What an aberration is

**Aberration** is the umbrella term for every departure of a real optical
system from the idealized paraxial image of §5.3–5.4: the failure of all
rays from a single object point to converge to a single image point
(Level A; src: [D14-B20] Schwarzschild, [D14-B49], [D14-B55]). The concept
requires care because "aberration" is used at three distinct levels:

- **Ray-level aberration**: the actual ray misses its paraxial image point
  by a transverse distance (y′_actual − y′_paraxial) — a measurable spot
  displacement.
- **Wavefront-level aberration**: the emerging wavefront departs from the
  reference sphere centered on the ideal image point by an optical path
  difference W — a measurable phase error.
- **Image-quality aberration**: the observable consequence — blurred spot,
  asymmetric flare, color fringing — which is what the observer reports.

These are related, not identical: ray errors are (minus) the gradient of
W across the pupil, and image quality is the diffraction-limited
consequence of W (§7.2.7). The classification that organizes everything
below is the **Seidel classification** [D14-B20; textbook exposition
D14-B55, D14-B58]: aberrations are sorted by (i) whether they depend on
wavelength (chromatic vs monochromatic) and (ii) by their *field and pupil
powers* — the Seidel sum W = Σ W_{klm} H^k ρ^l cos^mθ structure, where H
is normalized field height and ρ,θ normalized pupil coordinates
(Level A for the classification; the derivation of the Seidel sums is
deferred to §10.4 per TOC).

### 7.2.2 Spherical aberration

**Spherical aberration** is the monochromatic aberration present even for
an *on-axis* object point — the failure of a spherical surface to focus
paraxial and marginal rays to the same point (Level A; src: [D14-B20],
[D14-B49]). Because it exists at zero field, it is the first aberration any
rotationally symmetric system exhibits, and it cannot be eliminated by
stopping down the field — only by aperture choice or surface aspherization
(the paraboloid's exactness, §7.1.6, being the limiting case).

Mechanism: a spherical refracting surface has constant curvature, but the
exact ray-surface intersection angles grow with ray height h, so the
effective power increases for marginal rays; the marginal focus lies
closer to the lens than the paraxial focus for a positive lens (negative
longitudinal spherical aberration), and the caustic of marginal rays forms
the characteristic spherical-aberration blur (Level B; src: [D14-B49],
[D14-B55]). The quantitative signatures:

- **Longitudinal spherical aberration** LA′ = s′_marginal − s′_paraxial —
  negative for an uncorrected positive singlet; scales roughly as the cube
  of the marginal ray height (transverse SA ∝ h³ for primary spherical,
  W₄₀ρ⁴ in wavefront form) — the reason stopping down the aperture reduces
  spherical blur faster than diffraction blur grows (Level B; src: [D14-B55],
  [D14-B58]).
- **Best-focus position.** The minimum spot does not occur at either the
  paraxial or marginal focus but roughly midway, where the defocus term
  balances the ρ⁴ aberration — the origin of the "circle of least
  confusion" concept shared with astigmatism (§7.2.4) (Level B; src:
  [D14-B55]).
- **Aplanatic surfaces.** A sphere can be made stigmatic for a *specific*
  object/image conjugate pair by choosing the center of curvature at the
  other conjugate point — the aplanatic points of a spherical surface, used
  in microscope objectives (Level B; src: [D14-B49], [D14-B50]).
- **Higher-order spherical.** Primary (Seidel) spherical is only the
  leading term; real lenses carry fifth- and higher-order spherical
  contributions that dominate at large aperture — the reason lens-design
  codes track several spherical coefficients rather than one, and the
  reason the "circle of least confusion" shifts with aperture in a way
  pure Seidel theory cannot predict (Level B; src: [D14-B50], [D14-B55]).
- **Obstruction and central obscuration.** In catadioptric and
  two-mirror systems a central obstruction removes the paraxial part of
  the pupil; the resulting diffraction pattern develops a bright central
  spike and enhanced rings — an aperture-diffraction phenomenon (§7.4)
  whose geometric-optics content is the missing rays, not an aberration
  in the Seidel sense (Level B; src: [D14-B53], [D14-B49]).

### 7.2.3 Coma

**Coma** is the first off-axis monochromatic aberration — the
asymmetric, comet-like flare of an off-axis point source (Level A; src:
[D14-B20], [D14-B55]). Its wavefront form is W ∝ H ρ³ cos θ (linear in field
height H, cubic in pupil radius ρ): rays from different pupil zones cross
the chief ray at different heights, producing a flare with a bright head
on the chief ray and a tail of increasing blur — hence the name. The
observable signatures:

- **Tangential vs sagittal coma.** Coma flares in the tangential (field)
  direction; sagittal rays focus at a different axial position, giving the
  classic tangential/sagittal coma pattern seen in star-test eyepieces
  and simple refractors (Level B; src: [D14-B55]).
- **Field dependence.** Primary coma grows linearly with field height H —
  unlike spherical (H⁰) and astigmatism (H²) — so in an uncorrected system
  coma often dominates the off-axis blur once spherical is controlled
  (Level B; src: [D14-B55], [D14-B58]).
- **Coma-free conditions.** The Abbe sine condition (§5.7) is precisely
  the requirement that coma vanish for aplanatic imaging: satisfying it
  makes the system stigmatic to first order in field — the design goal of
  every serious microscope objective and telescope objective (Level A;
  src: [D14-B26] Abbe, [D14-B49]).

### 7.2.4 Astigmatism and field curvature

**Astigmatism** (optical, not physiological) is the aberration in which an
off-axis pencil of rays focuses to two orthogonal line images at different
axial positions — the tangential focus (rays in the plane containing the
chief ray and the axis) and the sagittal focus (rays perpendicular to that
plane) (Level A; src: [D14-B20], [D14-B49]). Between them lies the circle
of least confusion, where the blur is most nearly symmetric. The wavefront
form is W ∝ H² ρ² cos 2θ — quadratic in field and quadratic in pupil — so
astigmatism grows as the *square* of field height and vanishes on axis
(Level B; src: [D14-B55], [D14-B58]).

**Field curvature** is the companion aberration: even with astigmatism
corrected, the best image surface is curved rather than flat, lying on the
**Petzval surface** whose curvature for a thin lens in air is

R_P = −n f   (thin lens, air; sign convention of §4.2),

so a positive singlet of index n and focal length f has a Petzval radius
of −nf — for n = 1.5, f = 100 mm, R_P = −150 mm, meaning the sharp image
surface curves toward the lens with radius ~1.5 focal lengths (Level B;
sign conventions vary — flagged for verification at Part 13; src: [D14-B55],
[D14-B58]). Field curvature is usually the least correctable aberration in
simple systems — it is why eyepieces need "field flatteners" and why wide-
field photographic objectives are hard (Level B; src: [D14-B49], [D14-B51]).

Astigmatism and field curvature are what make the edge of a simple camera
image soft and distorted in characteristic ways: stars at the edge of a
cheap refractor's field smear into radial (tangential) or tangential-sagittal
cross patterns, and the "best focus" walks along a curved surface that no
flat detector can follow (Level B; src: [D14-B49], [D14-B68]).

### 7.2.5 Distortion

**Distortion** is the aberration that displaces the image point without
blurring it — a change of magnification varying with field height (Level A;
src: [D14-B20], [D14-B49]). Because it is a pure mapping error W ∝ H³ρcosθ
(odd field power), it does not degrade resolution; it degrades *geometry*:
straight lines in the object image as curves. The two canonical forms:

- **Barrel distortion**: image scale decreases toward the field edge —
  straight lines bow outward; characteristic of wide-angle retrofocus
  wide-angle lenses and of the simple positive meniscus landscape lens.
- **Pincushion distortion**: image scale increases toward the edge —
  lines bow inward; characteristic of telephoto and many zoom lenses at
their tele end.

Distortion is measured as a fractional displacement Δy/y or as a
percentage of image height; it is corrected either by lens bending
(symmetric systems about a stop cancel distortion to leading order) or in
post-processing for digital cameras, where it is the most tractable
aberration because it is deterministic and achromatic to first order
(Level B; src: [D14-B49], [D14-B52]). The historical importance is real:
distortion limited the usefulness of early wide-angle lenses for mapping,
and its correction is a standard lens-design merit function alongside
spot size (Level B; src: [D14-B50], [D14-B51]).

### 7.2.6 Chromatic aberrations

Chromatic aberrations arise because n = n(λ) (§7.1.3) makes every refractive
power wavelength-dependent; reflective systems are free of them, which is
one practical argument for mirrors in broadband instruments (Level A; src:
[D14-B49], [D14-B26]). Two forms:

- **Longitudinal (axial) chromatic aberration**: different wavelengths
  focus at different axial positions — blue focuses shorter than red in a
  positive lens because n_F > n_C makes the blue power stronger
  (Level A; src: [D14-B49]).
- **Lateral (transverse) chromatic aberration**: at a fixed image plane,
  different wavelengths land at different lateral positions — the color
  fringing around high-contrast edges in uncorrected lenses; it arises
  because magnification depends on power, which depends on λ (Level B;
  src: [D14-B55], [D14-B58]).

**WORKED EXAMPLE 7.2-1 — Longitudinal chromatic aberration of a thin lens.**
*Given:* a thin positive lens of focal length f_d = 100.0 mm at the d-line,
made of glass with representative indices n_d = 1.5168, n_F = 1.5224,
n_C = 1.5143 (BK7-class values, Level C pending Part-13 catalog check).
*Find:* the focal-length difference between the F and C lines and the
corresponding longitudinal chromatic spread.

*Step 1 — power scaling.* For a thin lens, f(λ) ∝ 1/(n(λ) − 1), so

f_F/f_d = (n_d − 1)/(n_F − 1) = 0.5168/0.5224 = 0.98928,
f_C/f_d = (n_d − 1)/(n_C − 1) = 0.5168/0.5143 = 1.00486.

*Step 2 — focal lengths.*

f_F = 100.0 × 0.98928 = 98.928 mm,
f_C = 100.0 × 1.00486 = 100.486 mm.

*Step 3 — longitudinal chromatic aberration.*

Δf_{C−F} = f_C − f_F = 100.486 − 98.928 = 1.558 mm ≈ 1.56 mm.

*Unit check:* ratios of dimensionless (n−1) values are dimensionless;
multiplied by mm gives mm — the answer is a length, as longitudinal
aberration must be. *Sign:* f_C > f_F — red focuses ~1.6 mm farther from
the lens than blue; the "circle of least confusion" for polychromatic
light lies between, which is why an uncorrected singlet cannot be sharply
focused in white light (Level A for mechanism; Level C for glass values).

*Interpretation.* A 1.56 mm focal spread on a 100 mm lens corresponds to
a longitudinal chromatic blur of order the depth of focus (~±2λN² ≈
±0.1–0.2 mm for a fast lens) — chromatic aberration utterly dominates
diffraction for a simple lens, which is why achromatic doublets (two
glasses of different dispersion, cancelling Δf at two wavelengths while
leaving residual secondary spectrum) are the standard correction
(Level B; src: [D14-B49], [D14-B50]). The same Δn physics limits prism
spectrometers (§7.1.3) and fiber dispersion (§7.7): dispersion is a
single material property with three macroscopic consequences.

**Achromatic and apochromatic correction.** An achromatic doublet uses a
positive crown element cemented to a negative flint element so that
dn/dλ contributions cancel at two wavelengths — leaving secondary
spectrum; apochromatic designs add a third glass or aspheric element to
correct three wavelengths. The historical sequence (chromatic singlet →
acromat → apochromat → diffractive/refractive hybrids) is the central
narrative of optical design from the 18th century to the present
(Level B; src: [D14-B49], [D14-B50], [D14-B51]).

### 7.2.7 The wavefront description: OPD, transverse error, and Strehl

The ray picture of §§7.2.2–7.2.6 has an exact wave-optical restatement that
is often the more useful one for measurement and design (Level A; src:
[D14-B55], [D14-B58]). Let the reference sphere be centered on the ideal
Gaussian image point; the **optical path difference** W(y,u) is the actual
wavefront's departure from that sphere, expressed in length units (usually
waves or μm). Then:

- **Transverse ray aberration** is (minus) the pupil gradient of W:
  Δy′ = −(∂W/∂y_pupil)·(image-space lever arm) — geometric ray error is
  determined by wavefront slope, not wavefront height. A pure defocus W =
  W₂₀ρ² produces a uniform blur; spherical W₄₀ρ⁴ produces the zonal ray
  pattern of §7.2.2 (Level A; src: [D14-B58]).
- **Strehl ratio** S = peak intensity of the aberrated PSF relative to the
  diffraction-limited peak. For small aberrations the **Maréchal
  approximation** gives S ≈ exp(−(2πσ_W/λ)²) where σ_W is the RMS wavefront
  error — the rule of thumb that S ≥ 0.8 corresponds to σ_W ≲ λ/14 rms,
  the conventional "diffraction-limited" tolerance (Level B; the
  approximation's domain and the exact Strehl integral are treated at
  §10.4/§10.5; src: [D14-B55], [D14-B58]).
- **Zernike expansion.** W is expanded in Zernike polynomials
  (§4.6, [D14-B37]) over the unit pupil; each coefficient maps onto a
  physical aberration (defocus, astigmatism, coma, spherical, …), which is
  the language of wavefront sensors, adaptive optics (§9.6/§10.7), and
  optical-shop testing (§8.3). The Seidel sums of §7.2.1 are the
  low-order terms of this expansion (Level B; src: [D14-B37], [D14-B55],
  [D14-B58]).

**FIGURE 7.2-1 — Aberration wavefronts and their image signatures.**
Schematic (not to scale) of four primary aberrations in wavefront and spot
space. Panel (a): defocus W = W₂₀ρ² — a parabolic wavefront error giving a
symmetric blurred spot. Panel (b): primary spherical W = W₄₀ρ⁴ — marginal
rays crossing inside the paraxial focus, producing a zonal blur with a
bright central core and a diffuse halo; spot diagram shows concentric ray
rings. Panel (c): coma W = W₁₃₁Hρ³cosθ — asymmetric flare with bright head
on the chief ray and tail extending tangentially; the spot diagram shows
the characteristic comet shape. Panel (d): astigmatism W = W₂₂₂H²ρ²cos2θ —
two orthogonal line foci (tangential and sagittal) with the circle of
least confusion between; spot diagrams show the progression from line to
ellipse to line through focus. Each panel pairs the pupil-plane wavefront
error (left) with the image-plane ray spot (right); the Seidel
coefficients W₂₀, W₄₀, W₁₃₁, W₂₂₂ label the wavefront terms. The figure
encodes the ray↔wavefront correspondence of §7.2.7: image blur is the
Fourier consequence of wavefront error, and the Zernike/Seidel labels are
the coordinates used by every wavefront sensor (§8.2, §10.7)
(Level B; src: [D14-B20], [D14-B55], [D14-B58]).

### 7.2.8 Aberration summary and hierarchy position

Table 7.2-1 collects the aberrations with their Seidel functional forms and
dependences. The unifying statement: all five monochromatic aberrations
are consequences of the *same* failure — the real wavefront is not a
sphere centered on the Gaussian image point — and differ only in the
symmetry of that departure; the two chromatic aberrations are the same
failure made λ-dependent. In the §6.10 model hierarchy, aberrations are
where the *paraxial* level (§6.4) must be replaced by the full paraxial-
beyond / vector level (§10.4–10.5): the paraxial equations of Part 5 are
the zeroth-order terms, and aberration theory is the systematic
perturbation theory about them (Level B; src: [D14-B20], [D14-B55]).

**Aberration balancing and tolerancing.** Real optical systems are never
corrected aberration-by-aberration in isolation; they are *balanced* —
optical designers deliberately leave controlled amounts of one aberration
to cancel another, so that the net wavefront error stays small over the
working field and aperture. The classic example is the landscape lens
(Wollaston meniscus, c. 1812): a meniscus element used at roughly its
aplanatic conjugates to cancel coma and spherical while leaving field
curvature and distortion as the accepted residuals — a compromise that
made photography possible before achromatic doublets matured
(Level B; src: [D14-B49], [D14-B82]). Modern design replaces such
qualitative balancing with merit-function optimization over the full
Seidel and higher-order coefficient set — the transition from "aberration
catalog" to "aberration algebra" that is the subject of §10.4 and the
domain of the design texts [D14-B50], [D14-B51]. For the present purposes
the essential point is observational: an aberration measured on an
optical system is almost never a pure Seidel term but a weighted sum of
them, so the phenomenological recognition developed in §§7.2.2–7.2.6 is
the diagnostic skill — recognizing *which combination* of wavefront
errors produced a given blur, flare, or color fringe — that separates
aberration theory from aberration vocabulary.

**Table 7.2-1 — Primary aberrations (Seidel).**

| Aberration | Wavefront form W | Field power | Pupil power | Image signature | Level |
|---|---|---|---|---|---|
| Defocus | W₂₀ρ² | H⁰ | ρ² | Symmetric blur | A |
| Spherical | W₄₀ρ⁴ | H⁰ | ρ⁴ | Zonal blur, marginal focus short | A/B |
| Coma | W₁₃₁Hρ³cosθ | H¹ | ρ³ | Comet flare, tangential | A/B |
| Astigmatism | W₂₂₂H²ρ²cos2θ | H² | ρ² | Tangential/sagittal line foci | A/B |
| Field curvature | W₂₀₀H²ρ² (+Petzval) | H² | ρ² | Curved best-image surface | B |
| Distortion | W₃₁₁H³ρcosθ | H³ | ρ¹ | Barrel/pincushion mapping | A/B |
| Longitudinal chromatic | Δf ∝ Δn/(n−1) | — | — | Color focus spread | A |
| Lateral chromatic | Δm ∝ Δn/(n−1) | H¹ | ρ¹ | Color fringing | B |

---

## Equation catalog — Part 7a additions

| No. | Equation / statement | Symbols & units | Domain / level |
|-----|---------------------|-----------------|----------------|
| 7.1-1 | Specular criterion σ ≲ λ/(8 cosθ_i) | σ,λ m | Roughness vs wavelength (B) |
| 7.1-2 | Snell n₁sinθ₁ = n₂sinθ₂; deviation δ=θ₁−θ₂ | rad | Interface refraction (A) |
| 7.1-3 | Prism: sin((δ+A)/2)=n sin(A/2); dδ/dn=2sin(A/2)/cos((δ+A)/2) | rad; A rad | Minimum deviation (A) |
| 7.1-4 | θ_c = arcsin(n₂/n₁); κ = k₀√(n₁²sin²θ₁−n₂²) | rad; m⁻¹ | TIR / evanescent (A) |
| 7.1-5 | Ray eq. in n(h): d/ds(n dr/ds)=∇n; Bouguer r n sinψ=const | — | Atmospheric/GRIN rays (A) |
| 7.1-6 | Lens/mirror imaging: 1/s+1/s′=1/f; m=−s′/s; M=−f_o/f_e | mm | Paraxial imaging (A) |
| 7.1-7 | Pinhole blur ~ d·s′/s vs diffraction ~λs′/d; d_opt~√(λss′/(s+s′)) | m | Camera obscura (B) |
| 7.2-1 | Seidel W = Σ W_{klm} H^k ρ^l cos^mθ | m (OPD) | Aberration classification (A) |
| 7.2-2 | Spherical: W=W₄₀ρ⁴; LA′∝h³; best focus ~midway | m | On-axis blur (B) |
| 7.2-3 | Coma: W=W₁₃₁Hρ³cosθ; ∝H | m | Off-axis flare (B) |
| 7.2-4 | Astigmatism: W=W₂₂₂H²ρ²cos2θ; Petzval R_P=−nf (thin lens) | m | Field foci (B) |
| 7.2-5 | Distortion: W=W₃₁₁H³ρcosθ; barrel/pincushion | m | Mapping error (B) |
| 7.2-6 | Chromatic: f(λ)∝1/(n(λ)−1); Δf≈f·Δn/(n−1) | mm | LCA scaling (A) |
| 7.2-7 | Transverse error Δy′=−∂W/∂y_pupil·lever; Strehl S≈exp(−(2πσ_W/λ)²) | m | Wavefront↔ray↔image (B) |

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        14 — Classical Optics
CURRENT DOCUMENT ID:   PHYS-D14
CURRENT PART:          7a (just completed)
CURRENT CHAPTER:       Part 7a complete; Parts 1–6 complete; Part 7 half-complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.7; Part 2 §§2.1–2.11 (complete);
                       Part 3 §§3.1–3.12 (complete); Part 4 §§4.1–4.10 (complete);
                       Part 5 §§5.1–5.12 (complete); Part 6 §§6.1–6.10 (complete);
                       Part 7a §§7.1–7.2 (complete)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7b §§7.3–7.9 (interference, diffraction,
                       polarization, scattering, fiber, radiometric,
                       instrument phenomena); Part 8 §§8.1–8.7 (experiments);
                       Parts 9–15 per TOC_AND_ALLOCATION.md
APPROXIMATE WORD COUNT: see wc -w; cumulative tracked in 00_metadata.json
SOURCES CONSULTED:     BIBLIOGRAPHY keys used in this installment:
                       D14-B3 (Alhazen), B4 (Kepler), B9 (Newton), B10
                       (Huygens), B15 (Fresnel), B16 (Fraunhofer), B20
                       (Schwarzschild — aberration theory foundation), B26
                       (Abbe), B37 (Noll/Zernike), B43 (Hecht), B45 (Born &
                       Wolf), B46 (Saleh & Teich), B49 (Smith), B50 (Geary),
                       B51 (Kidger), B52 (Greivenkamp), B53 (Goodman), B55
                       (Mahajan), B58 (Wyant & Creath), B60 (McCluney), B61
                       (Nicodemus), B63 (Goldstein), B66 (Sommerfeld), B68
                       (Minnaert), B69/B70 (fiber texts — boundary), B78 (IAU
                       boundary), B82 (Sabra). Gap-fill keys B85–B92 not
                       needed for Part 7a; Wolf coherence primaries still
                       absent (relevant at §7.8/§8.6 — flag when reached).
EQUATIONS DOCUMENTED:  specular roughness criterion σ≲λ/(8cosθ_i); Snell
                       n₁sinθ₁=n₂sinθ₂ & deviation δ=θ₁−θ₂; prism minimum-
                       deviation sin((δ+A)/2)=n sin(A/2) and angular
                       dispersion dδ/dn=2sin(A/2)/cos((δ+A)/2) (worked 7.1-1);
                       TIR θ_c=arcsin(n₂/n₁), evanescent κ; ray equation
                       in n(h) & Bouguer invariant rn sinψ=const; imaging
                       1/s+1/s′=1/f, m=−s′/s, M=−f_o/f_e; pinhole blur
                       balance d·s′/s vs λs′/d; Seidel W=ΣW_{klm}H^kρ^l
                       cos^mθ; spherical W₄₀ρ⁴ (LA′∝h³); coma W₁₃₁Hρ³cosθ;
                       astigmatism W₂₂₂H²ρ²cos2θ; Petzval R_P=−nf (thin
                       lens); distortion W₃₁₁H³ρcosθ; chromatic f(λ)∝
                       1/(n−1), Δf≈fΔn/(n−1) (worked 7.2-1); transverse
                       error Δy′=−∂W/∂y_pupil·lever; Strehl S≈exp(−(2πσ_W/
                       λ)²), Maréchal σ_W≲λ/14
IMPORTANT CONCEPTS ESTABLISHED: phenomena organized observation→mechanism→
                       quantitative law; specular vs diffuse as roughness-
                       vs-wavelength criterion; prism deviation & dispersion
                       at minimum deviation; TIR critical angles and
                       confinement principle; atmospheric gradient-index
                       ray bending (inferior/superior mirages, astronomical
                       refraction, Bouguer invariant); imaging phenomena
                       (real/virtual, magnification, étendue limit,
                       parabolic ideal); camera obscura as pinhole geometry
                       + diffraction trade-off; aberration as wavefront
                       departure from reference sphere; Seidel classification
                       (field/pupil powers); five monochromatic + two
                       chromatic primary aberrations with wavefront forms;
                       wavefront↔ray↔image correspondence (OPD, transverse
                       error, Strehl, Zernike)
CROSS-REFERENCES CREATED: D11/D12 (vector EM, Goos–Hänchen detail);
                       D13 (display/LCD boundary); D15 (ultrafast pulse
                       dispersion, laser boundary); D28 (glass materials,
                       colorimetry boundary); D31 (astronomical refraction,
                       telescope science boundary); D36 (gradient-index
                       media); D37 (atmospheric radiative transfer
                       boundary); D40 (BRDF/roughness, X-ray optics);
                       D41/D44 (precision metrology boundary); D42
                       (computational ray tracing); D43 (fiber boundary)
UNRESOLVED RESEARCH QUESTIONS: precise Petzval-radius sign convention and
                       thin-lens formula verification at Part 13/10.4;
                       representative glass constants (n_d=1.5200/1.5168,
                       n_F, n_C, Abbe V=65) flagged Level C — verify against
                       catalog; atmospheric n−1≈2.9×10⁻⁴ and refraction
                       constants flagged Level C; Schwarzschild aberration
                       theory cited at monograph level (B20) — deeper
                       Seidel derivation deferred to §10.4 per TOC; Goos–
                       Hänchen shift magnitude deferred to §7.5/Part 10;
                       Wolf coherence primaries still absent (needed §7.8)
KNOWN ERRORS REQUIRING REVIEW: none flagged; all numerical values are
                       either exact consequences of stated formulas (worked
                       examples 7.1-1, 7.2-1 — dimensionally verified:
                       arcsin dimensionless→deg, Δδ rad→deg ×57.2958,
                       f ratios dimensionless→mm) or representative
                       constants flagged Level C (glass indices, Abbe V,
                       atmospheric n−1, critical angles for n=1.333/1.52/2.4)
EXACT NEXT GENERATION TASK: Write PHYS-D14-Inst-07.md — Part 7b wave
                       phenomena §§7.3–7.9 (interference: Young's fringes,
                       thin films, Newton's rings, wedges, coherence
                       effects; diffraction: single/double slit, circular
                       aperture, knife-edge, gratings, Babinet, Poisson/
                       Arago spot, zone plates; polarization phenomena:
                       Malus, Brewster windows, birefringence colors,
                       wave plates, optical activity, photoelasticity,
                       skylight & rainbow polarization; scattering: Rayleigh
                       intro, Mie intro, atmospheric optics; fiber phenomena:
                       TIR guidance, modes, dispersion, bend loss, sensors;
                       radiometric phenomena: inverse-square, diffuse
                       reflection, Lambertian, blackbody colors, photopic
                       response; instrument phenomena: telescope/microscope/
                       spectrometer/interferometer resolution & fringes)
                       PLUS Part 8 Experiments §§8.1–8.7 per TOC pairing
                       (~8,500 words combined per allocation)
```

---

*End of Installment 6. Cumulative status: Parts 1–6 complete + Part 7a
(geometrical & aberration phenomena); 47,385 words of 75,000 target
(~63%).*
