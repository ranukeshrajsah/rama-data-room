---
id: cg-007
title: "Shading Models and BRDFs: From Phong to Microfacet Theory"
domain: computer_graphics
subdomain: shading
abstract: "A systematic treatment of reflectance models: empirical models (Lambert, Phong, Blinn-Phong), physically based microfacet models (Cook-Torrance, GGX/Trowbridge-Reitz, Disney principled), subsurface scattering, hair/fur, layered materials, the BRDF framework and energy conservation, and importance sampling of BRDFs."
keywords: [BRDF, microfacet, Cook-Torrance, GGX, Disney principled, subsurface scattering, shading, Fresnel]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Pharr et al. PBR 3rd ed.", "Walter et al. 2007 microfacet", "Burley 2012 Disney principled", "Hanrahan & Krueger 1993 bidirectional reflectance", "Jakob 2014 microfacet review"]
evidence_class: mathematically_proven
related: [cg-005, cg-006, cg-008]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/07_shading_models_brdf.md
document_type: document
last_reviewed: 2026-11-25
---

# Shading Models and BRDFs

A shading model maps geometry, material parameters, and lighting into color. The modern framework is the **bidirectional reflectance distribution function (BRDF)** — a function of incident direction ω_i, outgoing direction ω_o, and surface point, satisfying reciprocity (Helmholtz) and energy conservation.




## 1. Empirical Models (Pre-PBR)

- **Lambertian diffuse**: L_o = (ρ/π)·E — perfectly diffuse; the cosine-weighted integral of incident radiance. Still the diffuse backbone.
- **Phong specular**: adds (R·V)^n shininess term — view-dependent highlight, not energy-conserving, parameters hard to author.
- **Blinn-Phong**: halfway vector formulation — cheaper, better highlights; the standard for decades of real-time graphics (fixed-function GPU era). Both Phong variants are phenomenological, not physical: they don't conserve energy, can't represent metals vs. dielectrics correctly, and behave badly under image-based lighting.

## 2. Physically Based Rendering (PBR)

The shift to PBR (Disney's 2012 "principled" model crystallized it): parameters chosen for intuitiveness, not physical constants — but the underlying math respects physics.

### 2.1 Microfacet theory

A rough surface is modeled as countless tiny mirror facets with statistical orientation distribution D(h) and height distribution. The specular BRDF:

f_s = F(θ) · D(h) · G(θ_i, θ_o) / (4·cosθ_i·cosθ_o)

- **Fresnel F**: reflectance rises at grazing angles; Schlick's approximation F = F₀ + (1−F₀)(1−cosθ)⁵ with F₀ = ((n−1)/(n+1))² for dielectrics, or albedo for conductors.
- **Normal distribution D**: GGX/Trowbridge-Reitz — the current standard (used in Unreal, Unity, Blender); Beckmann and Phong-aniso are alternatives.
- **Geometry term G**: Smith masking-shadowing — accounts for facet occlusion between microfacets; height-correlated Smith is standard.
- **Height distribution**: affects grazing behavior; most implementations use the simpler "implicit" height model.

### 2.2 Energy conservation

Diffuse and specular split incident energy by Fresnel: f_diffuse = (1−F)·ρ/π. This is what makes metals (F₀ = albedo, no diffuse) vs. dielectrics (F₀ ≈ 0.04, colored diffuse) emerge naturally from one parameter set.

### 2.3 Disney principled BRDF

Parametric model combining: base color, metallic, specular (IOR→F₀ mapping), roughness (perceptual, remapped to α = roughness²), anisotropy, sheen, clearcoat, transmission. Not strictly physical everywhere but artist-friendly and adopted industry-wide (USD MaterialX standardizes the ecosystem).

### 2.4 Importance sampling microfacet BRDFs

GGX has closed-form importance sampling: sample visible microfacet normals via the height-correlated Smith visibility term (Heitz 2014) — critical for low-noise path tracing; naive uniform sampling produces fireflies on glossy surfaces.

## 3. Beyond the Basic BRDF

### 3.1 Subsurface scattering (SSS)

Light enters the surface, scatters internally, exits elsewhere — skin, wax, marble, leaves. Models:
- **Dipole/dipole diffusion** (Jensen): analytic approximation of the diffusion profile — fast but approximate.
- **Path-traced SSS**: treat the surface as a volumetric scattering medium (random walk inside) — accurate, expensive.
- **Precomputed diffusion profiles** (Separable SSS, d'Eon): separable convolution approximations for real-time.
- **Directional dipole / quantized diffusion**: improved accuracy for thin regions (ears, noses).

### 3.2 Hair and fur

Hair is a cylinder, not a surface: the Marschner hair model — dual-lobe specular (R/T/T2T transmission) + longitudinal roughness. Implemented in production via dual scattering approximations for real-time (see treatise on hair in film pipelines). Fur rendering uses shell texturing or per-strand ray tracing.

### 3.3 Layered materials

Clearcoat (car paint), dust, smudge layers stack: evaluate top layer, attenuate/reflection-mix with substrate. Disney's model and the layered BRDF framework (Guillermo Jimenez's work) handle this systematically.

### 3.4 Translucency and thin surfaces

Two-sided/translucent materials (leaves, paper, cloth): wrap diffuse (light wraps past terminator), back-light transmission, and diffusion through thin volumes — requires the BSSRDF or specialized thin-lobe models.

### 3.5 Participating media

Volumes use the volume rendering equation — different formalism (extinction + scattering coefficient, phase function) — treated in treatise 05/06.

## 4. Measurement and Validation

Real BRDFs are measured with gonioreflectometers (e.g., MERL database — 100 isotropic materials). Validation compares rendered spheres under environment maps against photographs — the "Disney sphere" / "Stanford bunny" test scenes are industry benchmarks.

## 5. Practical Implementation Notes

- **Energy conservation**: numerically enforce — never let outgoing energy exceed incoming; clamping can introduce bias.
- **Parameter mapping**: artists think perceptually (roughness 0..1), math uses α (GGX slope); remapping (α = r²) matches perceptual linearity.
- **Texture-driven parameters**: roughness/normal/metallic maps multiply scalar params; IBL requires BRDFs to behave correctly under arbitrary environment lighting — this is why PBR adoption was transformative.
- **Normal mapping vs. real geometry**: perturbing normals is cheap but wrong at silhouettes and under grazing light; techniques like parallax occlusion mapping, relief mapping, and displacement tessellation bridge the gap.

## 6. The Microfacet BRDF in Detail

The Cook–Torrance model is worth deriving carefully because it explains *why* the terms exist. Model the surface as V-shaped microfacets (mirrors) whose normals are distributed by D(h). Three conditions must hold for a facet to contribute to reflection from ω_i to ω_o:

1. **Orientation**: the facet normal must bisect ω_i and ω_o — i.e., equal the half-vector **h** = normalize(ω_i + ω_o).
2. **Visibility**: the facet must not be occluded by neighboring facets — probability G(ω_i, ω_o).
3. **Fresnel**: reflection at the facet obeys F(θ_h) — even a perfect mirror doesn't reflect 100% at grazing angles.

Combining these with the projected-area Jacobian (dω_h = 4(ω_o·h) dω_o for the half-vector parameterization) gives:

```
f_r = F(θ_h) · D(h) · G(ω_i, ω_o) / (4·(n·ω_i)·(n·ω_o))
```

The denominator's 4·cosθ_i·cosθ_o is the Jacobian — it makes the BRDF blow up at grazing angles, which is *correct*: grazing reflection concentrates outgoing light into a narrow cone, so radiance per unit solid angle rises even though total reflected power stays bounded. This is also why grazing surfaces look mirror-like regardless of roughness — a brushed metal at 89° incidence reflects like chrome.

**GGX (Trowbridge–Reitz) normal distribution**:

```
D(h) = α² / [ π · ((n·h)²·(α²−1) + 1)² ]
```

where α = roughness². The heavy tails (∝ 1/(n·h)⁴ at grazing) produce the long, realistic highlights of real surfaces — measured BRDFs have these tails; Phong's exponential lobe doesn't, which is why Phong highlights look "CG".

**Smith geometry term** (height-correlated, the standard):

```
G = 1 / (1 + Λ(ω_i) + Λ(ω_o)),  Λ(ω) = (−1 + √(1 + α²·tan²θ))/2
```

G accounts for microfacets shadowing each other — at grazing angles G → 0, extinguishing the highlight where the surface curves away faster than facets can reflect. Omitting G (the original Cook–Torrance used a simpler form) produces overly bright grazing highlights.

**Fresnel — Schlick's approximation**:

```
F(θ) = F₀ + (1 − F₀)·(1 − cosθ)⁵
```

F₀ = ((n−1)/(n+1))² for dielectrics (n ≈ 1.5 → F₀ ≈ 0.04 — why non-metals look ~4% reflective face-on), or the material's albedo for conductors (gold F₀ ≈ (1.0, 0.71, 0.29) — the colored reflections of metal). Schlick's fit is accurate to ~1% vs. the full dielectric Fresnel equations and costs one pow().

## 7. The Disney Principled Model: Parameterization

Disney's 2012 model is not one equation but a *parameter interface* implemented over microfacet + diffuse + sheen + clearcoat layers:

| Parameter | Range | Effect |
|---|---|---|
| baseColor | RGB | diffuse albedo (dielectric) or F₀ (metal) |
| metallic | 0–1 | lerp dielectric→conductor |
| specular | 0–1 | scales dielectric F₀ (default 0.5 → IOR ≈ 1.5) |
| roughness | 0–1 | perceptual; α = roughness² in GGX |
| anisotropy | −1..1 | stretches highlight along tangent (brushed metal, hair) |
| sheen | 0–1 | retroreflective fabric lobe (velvet) |
| clearcoat | 0–1 | second specular lobe (car paint) |
| transmission | 0–1 | dielectric transparency (glass, plastic) |

The perceptual remapping (roughness² for α, specular → IOR via F₀ = 0.08·specular) was the key insight: artists iterate in 0–1 sliders and the squared mapping makes the slider's perceptual steps roughly uniform. MaterialX adopted this as the interchange standard, so Substance, USD, and most DCC tools converge on the same parameter set — a rare case of cross-vendor shading standardization.

## 8. Importance Sampling the GGX BRDF

For path tracing, sampling direction ω_o proportional to f_r·cosθ is essential. For GGX, Heitz (2014) derived closed-form sampling of the *visible* microfacet normals — sample a facet normal h from the distribution of normals that are actually visible (weighted by G), then reflect ω_i about h to get ω_o:

```
ω_o = 2·(ω_i·h)·h − ω_i
```

The PDF includes the Jacobian for the half-vector transform. Sampling *invisible* facets (the naive approach — sample h ∝ D(h) ignoring visibility) produces samples that contribute zero after the G term — wasted work and fireflies. The visible-normal sampling is why modern path tracers handle GGX cleanly where 2010-era implementations struggled.

## 9. Subsurface Scattering and the BSSRDF

SSS violates the local BRDF assumption: light exits the surface at a *different* point than it entered. The correct model is the **BSSRDF** — a 7-dimensional function R(x_in, ω_in, x_out, ω_out) replacing the 4-D BRDF. Direct evaluation is intractable; practical models approximate the spatial spreading:

- **Dipole approximation** (Jensen et al. 2001): the diffusion profile for a point light inside a semi-infinite medium has an analytic form — two dipoles (positive + negative source) placed along the normal. Fast convolution; good for thick regions (body, wax).
- **Better dipole / directional dipole** (d'Eon): fixes energy conservation errors at boundaries and thin regions — standard for skin rendering in production (e.g., OpenPBR's SSS implementation, Arnold's random-walk SSS).
- **Random walk / volumetric**: trace photons inside the medium with Henyey–Greenstein phase function — most accurate, handles thin features (ears, nose) and wavelength-dependent scattering (skin's red glow); used in offline renderers, too costly for real-time except via precomputed profiles.
- **Precomputed diffusion profiles** (Jimenez's separable SSS): approximate the diffusion as two 1-D convolutions — real-time skin/cloth in games.

Key parameter: **mean free path** — average distance a photon travels before scattering. Skin has layered structure (epidermis/dermis) with different scattering coefficients; production skin shaders use 2–3 layers or texture-driven profiles.

## 10. Hair, Fur, and Fiber Models

Hair is a dielectric cylinder — its shading differs fundamentally from surfaces:

- **Marschner model**: decomposes reflection into R (primary reflection), TT (transmission through the cortex, exiting the far side), and T2T (double internal reflection) lobes, each with longitudinal roughness (along the strand) and azimuthal scattering. The TT lobe creates the characteristic "highlight that moves through the hair" as you orbit.
- **Dual scattering approximation**: real-time hair (Unreal's hair shading, film pipelines' groom rendering) approximates multiple internal scatters with a second lobe — 90% of the look at 10% of the cost.
- **Fur**: millions of strands are intractable; shell texturing renders concentric offset layers (alpha-tested shells), strand-based ray tracing handles hero shots, and **fur cards** (camera-facing textured quads) are the game standard — each with characteristic artifacts (shell banding, card visibility).

## 11. Exercises

1. **Cook–Torrance term identification.** For a mirror at normal incidence (ω_i = ω_o = n), compute h, and evaluate which terms dominate: F ≈ F₀, D → very large, G ≈ 1. Show the BRDF approximates a delta function concentrated at the mirror direction.

2. **Fresnel check.** Compute Schlick F at θ = 0° and θ = 90° for F₀ = 0.04. What fraction of light does a dielectric reflect at normal incidence? Why do windows look transparent face-on but reflective at grazing angles?

3. **GGX sampling intuition.** For α = 0.1 (glossy) vs. α = 1.0 (rough), sketch D(h) — where does the peak sit and how wide are the tails? Which is harder to importance-sample and why?

4. **Energy conservation test.** A "shading model" outputs L_o = 2·E for all directions. Why is this physically impossible? What does the cosine-weighted integral ∫f_r·cosθ dω ≤ 1 enforce?

5. **SSS parameter effect.** For skin with mean free path 1 mm vs. 5 mm, describe the visual difference (edge glow, color, sharpness of shadow boundaries).

6. **MaterialX parameter mapping.** Given specular = 0.5 in the Disney model, compute the implied IOR via the F₀ mapping and compare to water (n = 1.33) and glass (n = 1.5).

## 12. Summary

Shading evolved from empirical highlights (Phong) to physically-based microfacet models (GGX + Disney principled + MaterialX ecosystem) that conserve energy and behave correctly under image-based lighting. Specialized models handle SSS, hair, layered materials, and translucency. The BRDF framework — f_r with reciprocity and energy conservation — remains the unifying formalism, with importance sampling connecting it to the Monte Carlo renderers of treatises 05–06.

## 13. Worked Example: Evaluating Cook–Torrance by Hand

The Cook–Torrance microfacet BRDF is

$$f_r(\omega_i, \omega_o) = \frac{D(h)\,F(\omega_o, h)\,G(\omega_i, \omega_o, h)}{4\,(\omega_i\cdot n)(\omega_o\cdot n)}$$

where $h = \mathrm{normalize}(\omega_i + \omega_o)$ is the half-vector, $D$ is the normal distribution function, $F$ the Fresnel term, and $G$ the geometric (shadowing-masking) term. Let's evaluate for a GGX material with roughness $\alpha = 0.3$, viewed and lit at normal incidence ($\omega_i \cdot n = \omega_o \cdot n = 1$, $h = n$):

- **$D(h)$** for GGX/Trowbridge–Reitz: $D = \frac{\alpha^2}{\pi\,[(\alpha^2 - 1)(n\cdot h)^2 + 1]^2}$. At $h = n$: $D = \alpha^2/\pi \approx 0.0286$.
- **$F$** at normal incidence: $F_0 = \left(\frac{n_{ior}-1}{n_{ior}+1}\right)^2$; for $n_{ior} = 1.5$, $F_0 \approx 0.04$.
- **$G$** (Smith height-correlated): at normal incidence both masking terms equal 1, so $G \approx 1$.
- **Result**: $f_r \approx \frac{0.0286 \times 0.04 \times 1}{4} \approx 2.9 \times 10^{-4}$ — a small value, as expected: a glossy surface reflects a small fraction of light per unit solid angle, and the *total* reflection is recovered by integrating $f_r$ over the hemisphere, which for a smooth-ish lobe concentrates near the mirror direction.

The same calculation at grazing incidence ($\omega_o \cdot n \to 0$) shows why metals look bright at edges: $F \to 1$ (Fresnel), $G$ drops but $D$ evaluated at the grazing half-vector rises sharply for low roughness — the product concentrates energy into a tight lobe. Energy conservation is what forces this concentration: you cannot have high reflectance everywhere *and* a bounded integral.

## 14. Layered Materials and the BSDF Stack

Real materials are stacks: a car paint is clearcoat over metallic flake over dielectric base; skin is oil/sebum over epidermis over dermis; fabric is fiber over weave over backing. The **layered BRDF** composes single-layer BRDFs by tracking energy attenuation through the stack. For two layers with BRDFs $f_1$ (top) and $f_2$ (bottom) and layer-1 transmittance $T_1$ (which itself depends on angle via Fresnel), the combined BRDF is

$$f_{12} = f_1 + T_1(\omega_i)\, T_1(\omega_o)\, f_2 \;+\; \text{(higher-order inter-reflections)}$$

where the product $T_1(\omega_i)T_1(\omega_o)$ accounts for light entering through the top layer twice — once on the way in, once on the way out. Higher-order terms (light bouncing between layers) are often neglected or approximated; the Disney principled model and MaterialX's layer system implement this composition with artist-facing parameters (coat weight, coat roughness) rather than exposing the raw transport math.

The practical consequence: **layer order matters and energy is conserved only if each layer's BRDF is itself conservative**. A stack of two non-conservative BRDFs compounds the error multiplicatively — which is why validation of material libraries checks each layer independently before composing.

## 15. Energy Conservation as a Numerical Constraint

A BRDF must satisfy $\int_\Omega f_r(\omega_i, \omega_o)(\omega_o \cdot n)\,d\omega_o \le 1$ for every $\omega_i$ — the diffuse reflectance (hemispherical-directional reflectance) cannot exceed 1. Empirical models violate this routinely: Phong's specular term is unbounded as the exponent grows, and even Cook–Torrance with certain $D$/$G$ combinations can exceed 1 at grazing angles because the analytic forms are only approximate. Production pipelines handle this three ways:

1. **Normalization**: compute the hemispherical integral numerically at material-authoring time and scale $f_r$ — expensive but exact.
2. **Constrained parameterization**: the Disney principled model derives specular from a single parameter and clamps internally so that conservation holds by construction over its parameter range.
3. **Runtime check**: in Monte Carlo rendering, a BRDF sample whose contribution exceeds the geometric throughput budget is a signal of a non-conservative material — debug builds assert on it.

This constraint is also why **measured BRDFs** (the MERL database of 100 isotropic materials, acquired with a gonioreflectometer) remain valuable: they are guaranteed energy-conserving because they were measured, not modeled, and they expose the failure modes of analytic models — real materials show retroreflection (brightening when view and light coincide), which no standard microfacet model produces.

## 16. Exercises (Additional)

7. **Fresnel computation.** For a dielectric with $n = 1.5$, compute $F_0 = \left(\frac{n-1}{n+1}\right)^2$. Then use Schlick's approximation $F(\theta) = F_0 + (1-F_0)(1-\cos\theta)^5$ to estimate reflectance at $\theta = 60°$. Compare with the exact Fresnel equations for unpolarized light and quantify the error.

8. **Layered stack energy.** A clearcoat layer has reflectance 0.04 at normal incidence and the base layer is diffuse with albedo 0.8. Compute the total normal-incidence reflectance of the stack assuming no inter-reflection. Then estimate the error if inter-reflections between coat and base are ignored — is it first-order or second-order in $F_0$?

## 17. Glossary of Shading Terms

For reference, the core vocabulary of BRDF-based shading:

- **BRDF** $f_r(\omega_i, \omega_o)$: ratio of outgoing radiance to incident irradiance per unit solid angle; units sr⁻¹.
- **BTDF**: same for transmission (light passing through the surface); needed for glass, leaves, paper.
- **BSSRDF**: generalization integrating over a surface *area*, not just a point — required for subsurface scattering where light enters and exits at different locations.
- **Fresnel $F(\theta)$**: fraction of light reflected at angle $\theta$; rises from $F_0$ at normal incidence to 1 at grazing.
- **NDF $D(h)$**: distribution of microfacet normals around the half-vector; GGX is the industry standard.
- **Geometry $G$**: shadowing/masking between microfacets; Smith's height-correlated model is standard.
- **Reciprocity (Helmholtz)**: $f_r(\omega_i, \omega_o) = f_r(\omega_o, \omega_i)$ — light transport is symmetric; all physical BRDFs satisfy it.
- **Energy conservation**: $\int f_r(\omega_o \cdot n)\,d\omega_o \le 1$ — the hemispherical reflectance cannot exceed 1.

## 18. When BRDFs Break: Known Failure Modes

Even the best models have documented blind spots. **Retroreflection** (surfaces brightening when view and light directions coincide, as in velvet or some fabrics) is invisible to standard microfacet models because they assume random microfacet orientation. **Glints** (the sparkly appearance of glitter, snow, or wet asphalt) require modeling individual flakes or sparkles, not a smooth NDF — recent work uses discrete flake distributions or normal-variance models. **Thin-film interference** (soap bubbles, oil slicks, anti-reflective coatings) modulates reflectance by wavelength via the film thickness — a wave-optics effect that geometric BRDFs cannot express and that requires a separate spectral term. **Fluorescence and phosphorescence** (materials that emit at different wavelengths than they absorb) violate the assumption that reflected light has the same spectrum as incident light — they require a fluorescence BRDF that maps incident spectrum to emitted spectrum. Each of these is an active research area; none is fully solved in production renderers, which is why specialized materials still require artist workarounds.
