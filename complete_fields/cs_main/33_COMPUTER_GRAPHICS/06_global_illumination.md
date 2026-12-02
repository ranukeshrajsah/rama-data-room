---
id: cg-006
title: "Global Illumination: Light Transport Beyond Direct Lighting"
domain: computer_graphics
subdomain: global_illumination
abstract: "The theory and practice of global illumination: the rendering equation's structure, direct vs. indirect light, BRDFs and the cosine term, and the algorithmic zoo — radiosity, photon mapping, bidirectional path tracing, metropolis light transport, irradiance fields, and neural radiance fields — with their bias/variance trade-offs."
keywords: [global illumination, rendering equation, BRDF, radiosity, photon mapping, bidirectional path tracing, MLT, neural radiance fields]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Kajiya 1986", "Goral et al. 1984 radiosity", "Jensen 1996 photon mapping", "Veach & Guibas 1997 MLT", "Mildenhall et al. 2020 NeRF", "Pharr et al. PBR"]
evidence_class: mathematically_proven
related: [cg-005, cg-007, cg-008]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/06_global_illumination.md
document_type: document
last_reviewed: 2026-11-25
---

# Global Illumination: Light Transport Beyond Direct Lighting

Direct illumination is what a surface receives from lights in one hop. **Global illumination** (GI) is everything else: light that bounced off other surfaces, passed through glass, scattered in fog. GI is what makes renders look "real" — the soft bounce light in a room, the color bleeding between walls, the glow inside a marble statue.







## 1. Formal Structure

The rendering equation decomposes into:

L_o = L_e + L_direct + L_indirect

where L_direct = emission toward camera + direct light contribution, and L_indirect = the integral term gathering bounced light. GI is precisely the recursive part: indirect light is itself the solution of the equation at other surface points — the equation is recursive in space.

Two sub-problems organize the field:

- **Diffuse interreflection**: light bouncing diffusely many times — fills shadows with soft color, dominates interior lighting.
- **Specular paths**: focused transport — mirrors, glass, caustics — concentrates light along specific paths.

## 2. The BRDF and the Cosine Term

The integrand f_r(ω_i, ω_o)·⟨n·ω_i⟩ decomposes light transport into:

- **f_r**: how the surface redirects incoming light — diffuse (Lambertian: constant), glossy (GGX microfacet), specular (delta), retroreflective.
- **⟨n·ω_i⟩**: cosine weighting — surfaces receive less light at grazing incidence.

BRDF models (see treatise 07 for details) determine which light transport paths are "easy" vs. "hard": diffuse surfaces integrate broadly (low variance); glossy/specular concentrate contribution (high variance — need MIS).

## 3. Algorithmic Zoo

### 3.1 Radiosity (1984)

Discretize surfaces into patches; solve a linear system for patch-to-patch energy exchange. Pro: exact for diffuse-only scenes, no noise. Con: ignores specular transport, requires fine meshes, O(n²) patch pairs — historically important (first practical GI) but largely superseded. Modern descendants: finite-element radiosity, wavelet radiosity — niche.

### 3.2 Photon mapping (Jensen 1996)

Forward light tracing: emit photons from lights, deposit energy where they hit surfaces (in a photon map — a spatial hash/kd-tree of position+flux). Then eye-pass rays gather nearby photons for caustics (small radius) and diffuse GI (large radius, progressive radius reduction). Handles SDS paths (specular-diffuse-specular) that path tracing misses — fireflies without photons. Cons: bias (radius choice), photon map memory, noisy caustics at low photon counts.

### 3.3 Bidirectional path tracing (Lafortune & Willems 1993)

Trace paths from both camera and lights; connect subpaths at vertices. Multiplying the techniques' strengths: handles SDS paths via connections that plain path tracing can't sample. Heuristic weighting needed to avoid double-counting; still used in offline renderers.

### 3.4 Metropolis light transport (Veach & Guibas 1997)

Markov chain Monte Carlo over path space: propose path mutations (lens perturbation, manifold exploration — specular manifold sampling handles mirror/glass chains exactly). The most general unbiased algorithm — handles every transport phenomenon including SDS — but produces correlated samples and requires long chains to decorrelate. Used in high-end offline rendering.

### 3.5 Instant radiosity / particle tracing

Trace particles from lights once, connect camera paths to their vertices — "instant" because one particle pass serves all viewpoints. Used in real-time GI approximations (e.g., CryEngine's voxel-based GI, Lumen in Unreal 5 uses a variant with software ray tracing + radiance caching).

### 3.6 Precomputed Radiance Transfer (PRT)

Offline: precompute light transport operators per object (in spherical harmonics / wavelets); runtime: apply to dynamic lighting cheaply. Basis of character relighting (e.g., image-based lighting for faces in games).

## 4. Approximate and Neural GI

- **Screen-space GI (SSAO/SSGI)**: compute indirect light only from what's visible on screen — cheap, but misses off-screen occluders and requires depth+normal buffers; temporal accumulation (TAA) stabilizes it. Used pervasively in games.
- **Probe-based GI**: place light probes (irradiance volumes, reflection probes) throughout the scene; objects sample nearest probes — Unity/Unreal default.
- **Neural radiance fields (NeRF)**: represent a scene as a learned function mapping position+direction → density+color; volume rendering produces photorealistic novel views. Extensions: instant-NGP (hash grids — real-time), 3D Gaussian splatting (explicit primitives — fastest, now dominant for real-time NeRF). Limitations: per-scene optimization (minutes-hours), no relighting without specialized models, struggles with unbounded scenes.

## 5. Participating Media as GI

Volumetric scattering couples surface and volume transport; production treatments (Veach's volume rendering equation) integrate extinction + scattering along rays — null-collision delta tracking handles heterogeneous media.

## 6. Choosing an Algorithm

| Algorithm | Bias | Handles SDS | Speed | Use case |
|---|---|---|---|---|
| Path tracing + NEE | Unbiased | Poor | Medium | General offline/real-time |
| Photon mapping | Biased | Yes | Medium | Caustics, SDS |
| Bidirectional PT | Unbiased | Yes | Slow | Offline quality |
| MLT | Unbiased | Yes | Very slow | Extreme fidelity |
| Radiosity | Biased | No | Fast (diffuse) | Legacy/architectural |
| Screen-space GI | Biased | No | Very fast | Games real-time |
| Neural fields | Approx | Limited | Variable | Novel view synthesis |

## 7. Radiance, Irradiance, and the Cosine Term — Worked

GI algorithms manipulate two quantities that are easy to confuse:

- **Radiance** L(x, ω): power per unit area *perpendicular to ω*, per unit solid angle, per unit time — the quantity conserved along rays in free space (no attenuation with distance except 1/r² for point sources, which falls out of the solid-angle definition). Cameras measure radiance; the rendering equation is written in radiance because it composes cleanly.
- **Irradiance** E(x): total incident power per unit *surface* area — E = ∫_hemisphere L(x,ωᵢ)·cosθ dωᵢ. Irradiance is what a diffuse surface "sees"; it's why the cosine term appears — a surface tilted 60° to a light receives half the irradiance of one facing it.

**Diffuse reflection**: a Lambertian surface reflects incoming light uniformly in all directions — its outgoing radiance L_o = (ρ/π)·E where ρ is albedo. This is why diffuse GI is "easy": the integral over the hemisphere of L_i·cosθ is exactly irradiance, which many algorithms approximate directly (lightmaps store irradiance, not radiance).

**Specular reflection**: a perfect mirror's BRDF is a delta function f_r = δ(ω_r − reflect(ω_i)) — the integral collapses to a single evaluation: L_o = L_i(reflected direction). No integration needed; mirrors are "easy" in a different way — you just trace one ray. **Glossy** surfaces (GGX microfacet) are the hard middle: the BRDF is a sharp lobe, so the integral concentrates near the reflection direction but still needs many samples or good importance sampling.

**Color bleeding** is diffuse GI's signature: a red wall near a white floor tints the floor's indirect light red because the wall's reflected radiance carries its albedo. Path tracing reproduces this automatically — the wall's bounce ray carries L = ρ_wall·E_wall/π which is reddish. Baked lightmaps capture it too if the bake resolution is high enough; screen-space approximations miss it entirely (SSAO only darkens, doesn't tint).

## 8. Radiosity in Detail: The Formulation

Radiosity discretizes the scene into N diffuse patches and solves for each patch's outgoing radiosity Bᵢ (power per unit area leaving the patch). The system:

```
Bᵢ = Eᵢ + ρᵢ·Σⱼ Fᵢⱼ·Bⱼ
```

where Eᵢ is emitted power, ρᵢ albedo, and Fᵢⱼ is the **view factor** — the fraction of patch j's outgoing energy that arrives at patch i, computed via the double area integral:

```
Fᵢⱼ = (1/Aᵢ) ∫∫_{Aᵢ×Aⱼ} (cosθᵢ cosθⱼ)/(π·r²) · visibility dAᵢ dAⱼ
```

The visibility term makes Fᵢⱼ expensive — O(N²) pairs each needing visibility tests; hierarchical methods (shooting patches from each emitter) reduce this. The resulting linear system is solved directly (Gaussian elimination for small N) or iteratively (Gauss–Seidel converges fast because radiosity is a contraction — each iteration propagates one more "bounce").

**Why it died**: patches must be fine enough to resolve shadows and textures (millions of patches → intractable); specular transport is ignored entirely (a mirror contributes nothing — radiosity only models diffuse interreflection); and the view factors assume Lambertian surfaces. Its spiritual descendants live on in **lightmapping** — the same math baked offline into textures, which is how most games get their diffuse GI today.

## 9. Photon Mapping Worked Example

Consider a scene: a laser pointer (point light) hitting a glass of water onto a diffuse table — the classic caustic. Path tracing from the camera almost never samples light→glass→table→camera because the glass focuses light onto a tiny region; the probability a random camera path hits that exact spot is ~0.

Photon mapping instead traces **forward** from the light:

1. Emit P photons from the light source with power proportional to intensity.
2. At each surface interaction, deposit the photon's remaining power into a spatial structure (k-d tree or hash grid) keyed by position — a "photon map" storing (position, incident direction, power).
3. For caustics: during the eye pass, at each diffuse surface point, gather photons within radius r_caustic that arrived via specular paths — their concentrated power estimates the caustic brightness.
4. For diffuse GI: gather photons within a larger radius r_gi that arrived via diffuse paths — estimates the soft indirect illumination.

The radius trade-off: small radius = sharp caustics but noisy (few photons per lookup); large radius = smooth but blurred and biased (photons from outside the true influence region bleed in). Progressive photon mapping shrinks r as 1/√iteration, converging to unbiased. The photon map is built once per scene (or per frame for dynamics) — cost is photon count × bounce depth; typical production uses 1–10 million photons for a hero shot.

## 10. Neural Radiance Fields: A Different Representation

NeRF (Mildenhall et al. 2020) sidesteps the rendering equation entirely: instead of simulating light transport, it *learns* the scene's plenoptic function — a neural net F_θ(x, d) → (density σ, color c) mapping position x and viewing direction d to volumetric density and emitted radiance. Rendering a pixel means integrating along the camera ray:

```
C(r) = ∫ T(t)·σ(r(t))·c(r(t), d) dt,  T(t) = exp(−∫₀ᵗ σ(r(s)) ds)
```

— the volume rendering equation, evaluated by quadrature. Training minimizes photometric error between rendered and observed images across many viewpoints. The result reproduces view-dependent effects (specularities) *without* explicitly modeling light transport — the network memorizes the light field.

**Why it matters for GI**: NeRF-like representations handle complex transport (subsurface scattering, caustics baked into the volume) that path tracing struggles with, at the cost of per-scene optimization (minutes–hours) and no relighting — the lighting is baked into c. Extensions attempt to decompose geometry/reflectance/lighting (NeRFactor, TensoIR, NeRDiffuse) for relightable avatars and product viz. **3D Gaussian splatting** (Kerbl et al. 2023) replaced the MLP with millions of anisotropic Gaussians — trains in minutes, renders in real time, and has become the dominant real-time novel-view method; it inherits NeRF's baked-lighting limitation.

## 11. Exercises

1. **Cosine term.** A surface patch of area 1 m² faces a light of intensity I at distance d. Compute irradiance when the patch faces the light vs. tilted 60°. At what angle does irradiance drop to half?

2. **Radiosity iteration.** Two patches, A (emissive E=10, ρ=0.5) and B (E=0, ρ=0.8), with F_AB = F_BA = 0.3. Write the 2×2 system and solve for B_A, B_B.

3. **Photon map bias.** Explain why photon mapping is biased even as photon count → ∞ unless the gather radius also → 0, and why shrinking the radius too fast reintroduces noise. How does progressive photon mapping resolve this?

4. **NeRF vs. path tracing.** A scene has a moving light. Which method handles it better and why? What information does each representation store?

5. **Algorithm selection.** You're building GI for a mobile game with a dynamic character in a static room. Compare probe-based GI, screen-space GI, and baked lightmaps on: dynamic-object correctness, memory cost, artist workflow, and relighting flexibility.

6. **SDS path trace.** Draw the path for a caustic under a wine glass on a table. Label each vertex L/S/D and explain why BDPT's connection strategy finds it where path tracing fails.

## 12. Summary

Global illumination is the recursion at the heart of realistic rendering. The algorithm zoo reflects a bias–variance–generality triangle: unbiased methods (path tracing, BDPT, MLT) converge slowly on hard paths; biased methods (photon mapping, radiosity, probes, neural fields) trade correctness for speed. Modern pipelines combine them — rasterized primary visibility, ray-traced GI, denoised accumulation — achieving interactive photorealism.

## 13. The Rendering Equation as Path Integral

The deepest formalism for GI is Veach's path-integral formulation. Instead of viewing the rendering equation as a recursive integral, write outgoing radiance as an integral over *all path space*:

$$I = \int_{\Omega} f(\bar{x})\, d\mu(\bar{x})$$

where a path $\bar{x} = (x_0, x_1, \ldots, x_k)$ is a sequence of surface points, $d\mu$ is the product measure over vertex positions and directions, and the contribution function $f$ decomposes into three factors per vertex: a **geometry term** $G(x_{i-1}, x_i) = \frac{\cos\theta_{i-1}\cos\theta_i}{\|x_i - x_{i-1}\|^2}$ (visibility × foreshortening / distance falloff), a **scattering term** $f_s$ (the BRDF/BTF/phase function at each vertex), and endpoint terms for emission and sensor response. This decomposition is what makes algorithm design tractable: **every GI algorithm is a different sampling strategy over path space combined with a different estimator**.

Path tracing samples paths by forward generation from the camera (importance-sampling the BSDF at each vertex). BDPT additionally samples from the light and connects subpaths. Photon mapping estimates the same integral by density estimation — photons deposited on surfaces form a point cloud whose density approximates incoming radiance. Radiosity, in the limit of infinitely fine patches, is a finite-element discretization of the same operator. Recognizing this unity explains the empirical observations: methods that generate paths in the "hard" regions of path space (SDS connections, specular-diffuse-specular chains) converge faster; methods that approximate the integral smoothly (density estimation, basis expansion) introduce bias but converge faster still.

## 14. Metropolis Light Transport: Sampling Path Space Directly

MLT abandons independent sampling entirely. It treats path space as a state space for a Markov chain: propose a mutation (add/remove a vertex, perturb a direction, replace a subpath), accept with probability $\min(1, f(\bar{x}')/f(\bar{x}))$, and let the chain's stationary distribution — proportional to the contribution function $f$ — do the importance sampling automatically. The payoff is that mutations can be designed to preserve difficult path features: a "lens" mutation that perturbs only the camera-visible endpoint concentrates samples where they matter for the image, while a "caustic" mutation preserves SDS connectivity that forward tracing would destroy.

The cost is correlation: consecutive samples are not independent, so variance estimates are unreliable and the chain can get stuck in high-contribution regions (low-frequency "blotches" in the output that only long runs resolve). MLT also complicates parallelization — chains must be long to decorrelate. These are why MLT remains a research-grade tool rather than a production renderer, though its mutation-design ideas (especially path-space mutations for SDS) have influenced practical bidirectional methods.

## 15. Irradiance Caching and the Bias Budget

Between unbiased path tracing and fully baked solutions sits a family of **cache-based** approximations. Irradiance caching (Ward et al.) observes that diffuse indirect lighting varies slowly over surfaces: compute full GI at sparse "cache points," then interpolate (with a directional gradient to preserve shading detail) at dense shading points. The bias is controlled by cache density — more points, less interpolation error, more computation. The technique generalizes to **radiance caching**, **irradiance volumes** (3D grids of spherical-harmonic lighting for fully dynamic scenes), and **probe volumes** (irradiance probes on a grid, interpolated trilinearly, optionally with visibility weighting).

The engineering discipline these share is a **bias budget**: decide how much approximation error is acceptable, spend computation where the error is visible, and validate against a converged reference. This is the same trade-off that drives LOD systems, texture mip selection, and neural compression — GI is where the bias/variance/performance triangle is most explicit because the reference (unbiased, converged) is computable, just expensive.

## 16. Exercises (Additional)

7. **Path contribution decomposition.** For a 3-bounce path $x_0 \to x_1 \to x_2 \to x_3$ where $x_0$ is the camera and $x_3$ is an emitter, write the full contribution function $f(\bar{x})$ as a product of geometry, scattering, and endpoint terms. Identify which factor is responsible for the $1/r^2$ falloff and which enforces the cosine foreshortening at each vertex.

8. **MLT acceptance.** A proposed mutation changes a path's contribution from $f = 0.3$ to $f' = 0.45$. Compute the acceptance probability under Metropolis-Hastings with symmetric proposal. If the proposal is asymmetric with $q(\bar{x}'|\bar{x})/q(\bar{x}|\bar{x}') = 2$, recompute — which formula is correct and why?

## 17. Practical GI in Production: A Case Study

Consider a typical game level: static architecture, dynamic characters, one directional sun plus a few point lights. The production GI stack almost never uses a single algorithm — it layers approximations by timescale:

1. **Offline bake (minutes to hours)**: lightmap UVs are auto-generated for static geometry; a path tracer bakes diffuse indirect lighting into lightmap textures at high sample counts. Dynamic objects receive baked GI via light probes. This is the dominant cost center — artists wait hours for bakes, so the bake quality directly trades against iteration speed.

2. **Probe volume (runtime)**: a 3D grid of irradiance probes captures dynamic-object bounce light and fills areas lightmaps miss (under furniture, inside closets). Probes are updated when major light/object changes occur, not per-frame.

3. **Screen-space GI (per-frame)**: the rasterized frame buffer is ray-marched to approximate one-bounce indirect lighting for dynamic objects. It fails on off-screen information (the edge of the screen has no data) and on thin geometry, which is why it is composited *over* the baked solution rather than replacing it.

4. **Ray-traced GI (per-frame, optional)**: on RTX-class hardware, a small number of GI rays per pixel (often 1–4, denoised) adds dynamic bounce for hero areas. This is the highest-quality dynamic GI but the most expensive — typically reserved for reflections and hero lighting, not full-scene indirect.

The layering is deliberate: each technique covers the others' failure modes. Baked GI is static but cheap; probes add dynamism at coarse resolution; screen-space adds per-pixel detail but only for visible geometry; ray tracing adds accuracy where the budget allows. The "correct" answer is never one algorithm — it is the composition that spends the frame budget where the player is looking.
