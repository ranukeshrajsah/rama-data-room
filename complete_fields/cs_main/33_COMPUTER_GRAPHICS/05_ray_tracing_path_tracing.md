---
id: cg-005
title: "Ray Tracing and Path Tracing: From Whitted to Monte Carlo Light Transport"
domain: computer_graphics
subdomain: ray_tracing
abstract: "A comprehensive treatment of ray-based rendering: ray casting history, Whitted ray tracing, acceleration structures (BVH, kd-tree), Monte Carlo path tracing, sampling and variance reduction (importance sampling, Russian roulette, next-event estimation), bidirectional and photon methods, denoising, and real-time ray tracing hardware."
keywords: [ray tracing, path tracing, Monte Carlo, BVH, importance sampling, global illumination, denoising, RTX]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Pharr et al. — Physically Based Rendering 3rd ed.", "Kajiya 1986 rendering equation", "Akenine-Möller RTRt", "Wald 2007 ray tracing survey", "NVIDIA RTX documentation"]
evidence_class: mathematically_proven
related: [cg-006, cg-007, cg-011]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/05_ray_tracing_path_tracing.md
document_type: document
last_reviewed: 2026-11-25
---

# Ray Tracing and Path Tracing

Ray tracing simulates light transport by tracing rays through a scene — from camera into the scene for primary rays, and by spawning secondary rays for reflection, refraction, and illumination. It is the conceptual foundation of physically based rendering; path tracing is its Monte Carlo instantiation capable in principle of solving the full rendering equation.

## 1. Historical Line: Ray Casting to Whitted

- **Ray casting** (1968, Appel; 1980, Whitted): cast one ray per pixel, intersect nearest surface, shade. Appel's "visible surface" algorithm was recursive — visibility queries resolved by re-casting rays.
- **Whitted ray tracing** (1980): adds shadow rays (is point lit?), reflection rays (mirror bounce), and refraction rays (transmission). Produces glass, mirrors, soft-ish shadows — but each ray type needs hand-tuned weights; it cannot produce diffuse interreflection or caustics correctly.
- **Distributed ray tracing** (Cook, Porter, Carpenter 1984): jittered rays for antialiasing, motion blur, depth of field — stochastic sampling enters the picture.

## 2. Acceleration Structures

Naive ray–triangle intersection is O(n) per ray; acceleration structures reduce it to ~O(log n):

- **Bounding volume hierarchies (BVH)**: recursively partition triangles into axis-aligned bounding boxes (or tighter bounds — SBVH, LBVH for fast GPU build). The dominant structure: fast to build, cache-friendly traversal, handles dynamic scenes via refitting.
- **Kd-trees**: binary space partitions on empty space — historically faster for static scenes, slower to build/update; still used in some offline renderers.
- **Uniform grids / hierarchical grids**: simple, good for uniform density; poor for varied geometry.
- **Embree/Intel**: highly optimized CPU ray tracing library; basis of many renderers and film pipelines.

Traversal uses SIMD (packet traversal — 4/8 rays at once), stackless traversal, and front-to-back ordering for early termination. GPU ray tracing (RT cores in NVIDIA RTX, AMD RDNA RT units) hardware-accelerates BVH traversal and triangle/axis intersection.

## 3. The Rendering Equation and Path Tracing

Kajiya's rendering equation (1986):

L_o(x,ω) = L_e(x,ω) + ∫_Ω f_r(x,ω_i,ω) L_i(x,ω_i) ⟨n·ω_i⟩ dω_i

Outgoing radiance = emitted + reflected, where the integral accumulates incoming light weighted by the BRDF f_r and cosine term. Path tracing estimates this by Monte Carlo integration:

1. Cast camera ray, find nearest hit.
2. At each surface, sample a direction from the BRDF's importance distribution, trace the next ray.
3. Accumulate throughput × radiance; repeat until absorption or Russian roulette termination.

Properties:
- **Unbiased**: converges to the true solution as samples → ∞ — no matter how wrong individual paths are.
- **Consistent**: converges for any scene.
- **Handles everything**: glossy, diffuse, caustics (in expectation), participating media — one algorithm for all light transport.
- **Slow convergence**: variance ∝ 1/N; noise decreases as √N. Difficult paths (caustics through glass, SDS paths — specular-diffuse-specular) contribute rarely but heavily — the classic path tracing failure modes.

## 4. Variance Reduction

- **Importance sampling**: sample BRDF ∝ f_r·cosθ rather than uniformly — concentrates rays where contribution is high. Cosine-weighted hemisphere sampling, GGX sampling for microfacet BRDFs.
- **Multiple importance sampling (MIS)**: combine samples from different distributions (e.g., light sampling + BRDF sampling) with balance heuristic weights — prevents double-counting, dramatically reduces fireflies.
- **Next-event estimation (direct light sampling)**: at each bounce, explicitly sample a light source and connect with a shadow ray — turns the diffuse term into a low-variance estimate. Essential for practical render times.
- **Russian roulette**: probabilistically terminate paths with survival probability proportional to throughput — unbiased variance reduction.
- **Stratified / low-discrepancy sampling**: Sobol, Halton sequences reduce clustering vs. pure random.
- **Irradiance caching / radiance caching**: store and reuse indirect illumination estimates — approximations trading bias for speed.
- **Photon mapping / bidirectional path tracing / metropolis light transport**: specialized algorithms for SDS paths that plain path tracing handles poorly (see treatise 06).

## 5. Participating Media

Volumetric scattering (fog, smoke, flames, clouds): the rendering equation gains an integral over the ray's path length. Null-collision / delta-tracking methods sample free-flight distances; heterogeneous media use majorant extinction. Production: OpenVDB for volumes, or neural representations in newer pipelines.

## 6. Real-Time Ray Tracing

- **Hybrid pipelines**: rasterize primary visibility (GPU raster is faster for coherent primary rays), ray trace only reflections/refractions/shadows/GI. Used in games (Cyberpunk 2077, Alan Wake 2, Control) and real-time DCC (Unreal 5, Omniverse).
- **RT cores**: dedicated BVH traversal hardware; shader invocations handle any-hit/closest-hit programs.
- **Reconstruction/demodulation**: render fewer rays than pixels, reconstruct via temporal accumulation, learned denoisers (OIDN, OptiX denoiser, DLSS RR). Real-time path tracing at interactive rates relies on aggressive spatiotemporal reuse — biased but fast.
- **Path tracing vs. rasterization+RT**: rasterization still wins for primary visibility and simple materials; RT excels at reflections, shadows, GI, and any-lights complexity.

## 7. Implementation Notes

- **Ray–primitive intersection**: triangle (Möller–Trumbore, watertight edge handling), sphere/quadric (analytic), BVH nodes (slab test).
- **Numerical robustness**: self-intersection (offset ray origins along normal), grazing angles, degenerate triangles — production renderers handle these carefully.
- **GPU vs. CPU**: CPU path tracers (Cycles CPU, Arnold CPU) use SIMD + many cores; GPU path tracers (Cycles GPU, Octane, Redshift RT) exploit RT cores and massive parallelism.
- **Denoising**: modern pipelines always denoise — OptiX/DLSS, Intel OIDN (open-source), or custom learned filters. Denoisers trade bias for variance; temporal stability matters.

## 8. Intersection Mathematics

The innermost loop of any ray tracer is the ray–primitive intersection test; its cost dominates everything.

**Ray**: **p**(t) = **o** + t**d**, t ≥ 0, **d** normalized (or not — implementations differ; normalized simplifies distance comparisons but costs a sqrt per ray).

**Triangle (Möller–Trumbore)**: solve **o** + t**d** = **v**₀ + u**e**₁ + v**e**₂. Using edge vectors **e**₁ = **v**₁−**v**₀, **e**₂ = **v**₂−**v**₀ and **p** = **d**×**e**₂:

```
det = e₁·p
if |det| < ε: miss (parallel)
u = ( (o−v₀) × d )·e₂ / det... 
```

Standard formulation: compute **T** = **o** − **v**₀; u = (**T** × **d**)·**e**₂ / det; v = (**T** × **e**₁)·**d** / det; t = **e**₂·(**T** × **e**₁) / det. Accept if u ≥ 0, v ≥ 0, u+v ≤ 1, t > t_min. The algorithm is branch-light and SIMD-friendly — 8 triangles tested in parallel with AVX2 masks. Watertight variants (e.g., Watertight Möller–Trumbore, Kensler & Shirley) fix edge-crack bugs where a ray exactly on a shared edge hits neither triangle due to inconsistent rounding.

**Sphere/quadric**: solve quadratic |**o**+t**d**−**c**|² = r² → at²+bt+c=0; take smallest positive root. For general quadrics, intersect the ray with the quadric matrix **Q**: t²(**d**ᵀ**Q****d**) + 2t(**d**ᵀ**Q****o**) + (**o**ᵀ**Q****o**) = 0.

**BVH node (AABB slab test)**: slab method computes t_enter/t_exit per axis; miss if intervals don't overlap or t_exit < max(t_enter, t_min). SIMD across 4 nodes. Traversal is a stack (or stackless rope/skip pointers); front-to-back ordering via child-distance comparison finds closest hits early, enabling early termination when the current best t is less than the next node's t_enter.

**Self-intersection**: secondary rays spawned at a hit point must offset origin by ε·**n** (or use ray differentials); too-small ε causes acne (self-hits), too-large causes light leaking — production renderers pick ε adaptively relative to scene scale.

## 9. BVH Construction and Traversal

**Build**: top-down median split on longest axis is O(n log n) and produces decent trees; SAH (surface area heuristic) binned builds produce better trees — cost ≈ probability of hitting child × child surface area. Modern GPU builders (e.g., NVIDIA's `OptiXAccelBuffer`, Embree's two-level builders) build in milliseconds for millions of triangles using LBVH (linear BVH via Morton codes + Karras algorithm) then refine with treelet restructuring. Quality matters more than build speed for static scenes: a bad BVH doubles traversal cost.

**Traversal optimizations**: packet/stream traversal (4–8 rays coherently), ray reordering for coherence, `any-hit` early exit for shadow rays (opaque occluders terminate traversal immediately — shadow rays don't need closest hit), and **instance transforms** handled by a separate transform stack (BLAS/TLAS in Vulkan/D3D12 ray tracing — bottom-level per-mesh, top-level per-instance — so instancing costs a matrix multiply, not a rebuild).

**Dynamic scenes**: refitting (adjust AABBs bottom-up) is cheap for small deformations but degrades over time; periodic rebuilds or two-level update strategies (H-PLOC, PLOC++) maintain quality. Nanite-style approaches bypass this by treating all geometry as a cluster hierarchy refit per frame.

## 10. Monte Carlo Estimator: Worked Example

Path tracing estimates the rendering equation via Monte Carlo integration. Consider estimating outgoing radiance L_o at a diffuse surface point x with normal n:

```
L_o ≈ (1/N) Σᵢ [ f_r(x, ωᵢ, ω_o) · L_i(x, ωᵢ) · cos θᵢ / p(ωᵢ) ]
```

where ωᵢ are sampled directions with PDF p(ωᵢ). Suppose we sample uniformly over the hemisphere: p(ωᵢ) = 1/(2π). For a Lambertian surface f_r = ρ/π constant. Then the estimator per sample is (ρ/π)·L_i·cosθ·2π = 2ρ·L_i·cosθ — variance is high when L_i varies wildly (a bright light in a small solid angle is rarely hit). Now switch to **cosine-weighted hemisphere sampling**: p(ω) = cosθ/π. The estimator becomes (ρ/π)·L_i·cosθ·(π/cosθ) = ρ·L_i — the cosine cancels exactly, and for constant L_i the estimator has **zero variance** — every sample returns the same value. This is why importance sampling matters: it doesn't just reduce variance, it can make the estimator exact for simple cases.

**Next-event estimation** adds a second estimator: at each bounce, sample a point on an emitter, trace a shadow ray; if unoccluded, add f_r·L_e·cosθ_s·cosθ_l/(π·p_light) — direct lighting becomes a single-sample estimate with dramatically lower variance than waiting for a random path to hit the light. Combined with BRDF sampling via **MIS** (balance heuristic: weight each sample by p₁²/(p₁²+p₂²)), both strategies coexist without double-counting.

**Russian roulette**: after each bounce, continue with probability p = min(1, throughput/threshold); surviving paths get weight 1/p — unbiased, and expected cost stays bounded on paths that would otherwise bounce forever (e.g., inside mirrors).

## 11. Denoising and Reconstruction

Raw path tracing needs thousands of samples/pixel for convergence; real-time budgets are ~1–8 samples/pixel/frame. The gap is closed by:

- **Temporal accumulation**: jitter the camera sub-pixel each frame, blend history with current via exponential moving average — converges over frames for static scenes, ghosts on motion without disocclusion handling (motion vectors + neighborhood clamp, as in TAA).
- **Spatial denoisers**: OptiX denoiser, Intel OIDN (open-source, used in Blender), SVGF (spatiotemporal variance-guided filtering — kernel weights by variance and normal/depth similarity). These are biased but preserve features when guided by albedo/normal/depth buffers.
- **Learned reconstruction**: DLSS Ray Reconstruction, XeSS, OptiX DLR — neural nets trained on path-traced ground truth; best quality-per-sample but vendor-locked and occasionally hallucinate detail.
- **Reconstruction radiance fields / neural caching**: newer research caches indirect lighting in learned volumes — promising for real-time GI but not yet production-standard.

## 12. Advanced Light Transport: When Plain PT Fails

Path tracing's weakness is paths that require "guessing" a rare sequence — light → specular → diffuse → specular → eye (SDS) or vice versa. Each intermediate specular bounce has near-zero probability under BRDF sampling because the BRDF at a mirror is a delta function: you can't *sample* a mirror reflection, you can only aim precisely. The specialized algorithms:

**Bidirectional path tracing (BDPT)**: trace one subpath from the camera and one from a light, then connect every prefix–suffix pair with a connecting segment. This turns SDS estimation into a deterministic connection rather than a random hit — BDPT handles caustics well. Costs: visibility tests for O(b²) vertex pairs per path pair, complex MIS weighting across all connection strategies (Veach & Guibas derived the correct weighting; getting it wrong biases the result subtly).

**Photon mapping**: particles emitted from lights deposit "photons" on surfaces; the eye pass gathers nearby photons to estimate indirect illumination. Naturally handles SDS (caustic photons concentrate exactly where light focuses), but introduces bias (photon radius) and noise from density estimation — the classic "blotchy caustics" look without enough photons. Progressive photon mapping and stochastic progressive variants reduce bias over time.

**Metropolis light transport (MLT)**: instead of independent paths, mutate a single path through path space via small perturbations, accepting/rejecting by contribution — the Markov chain concentrates samples on high-contribution paths. Handles SDS and complex media; very high variance per sample, needs careful mutation strategies (Kelemen-style mutations on primary sample space make it practical).

**Vertex connection and merging (VCM)**: unifies BDPT and photon mapping — connects path vertices *and* merges photon density estimates — currently the most robust general-purpose algorithm for difficult transport, used in production renderers (e.g., pbrt-v4 implements it) at significant implementation complexity.

For real-time use, none of these run at interactive rates except heavily approximated: rasterized caustics approximations, precomputed radiance transfer for static scenes, or neural caching of indirect lighting.

### 12.1 Choosing an Algorithm

The practical decision tree: if the scene is mostly diffuse/glossy with direct lighting dominant → path tracing + next-event estimation suffices. If caustics through glass/mirrors matter → add photon mapping or VCM (offline) or a dedicated caustics pass (real-time). If paths through fog/fire/smoke matter → null-collision tracking in participating media (treated in §5). If render time is fixed → all algorithms degrade gracefully to "more noise" under path tracing, but photon/BDPT variants degrade differently — photon mapping gets blotchy, BDPT stays correct but slow. Production renderers (pbrt-v4, Arnold, RenderMan) implement multiple algorithms behind one integrator interface precisely because no single estimator wins everywhere.

## 13. Exercises

1. **Möller–Trumbore by hand.** Ray o = (0,0,5), d = (0,0,−1). Triangle v₀=(−1,−1,0), v₁=(1,−1,0), v₂=(0,1,0). Compute det, u, v, t and determine hit/miss.

2. **Importance sampling variance.** A hemisphere has a light covering solid angle Ω = 0.01 sr with radiance L = 1000, rest 0. Uniform sampling needs ~1/Ω = 100 samples to hit it once on average. With next-event estimation, how many samples to estimate direct lighting? Explain why MIS still samples the light via BRDF paths.

3. **Russian roulette correctness.** Path throughput after 5 bounces is 0.1; continue probability q = 0.25. Show the estimator remains unbiased: E[weight·indicator] = throughput.

4. **BVH SAH.** A node contains 1000 triangles; splitting into two children of 500 each with surface areas 2 and 8 (parent area 10) — compute the SAH cost vs. not splitting (leaf cost = 1000·C_isect). When is the split profitable?

5. **SDS path failure.** Explain why a caustic (light → mirror → diffuse floor → camera) converges extremely slowly in path tracing, and which algorithm (bidirectional PT, photon mapping, MLT) addresses it and why.

6. **Denoiser trade-off.** A static scene rendered with 1 spp + OIDN vs. 256 spp raw. Compare noise, bias, and temporal stability; when does the denoised version look *better* than converged ground truth is even meaningful?

## 14. Summary

Ray tracing provides the geometric framework (ray, intersection, acceleration); path tracing provides the stochastic estimator for the full rendering equation. Its unbiasedness makes it the gold standard for correctness; its convergence cost makes it a variance-reduction engineering problem in practice — importance sampling, MIS, next-event estimation, and denoising are the tools that make it tractable in real time.

## 15. The Rendering Equation as an Integral Equation

Path tracing's estimator is only as good as its understanding of *what* is being estimated. Kajiya's rendering equation is

$$L_o(x, \omega_o) = L_e(x, \omega_o) + \int_{\Omega} f_r(x, \omega_i, \omega_o)\, L_i(x, \omega_i)\, \langle \omega_i, n \rangle\, d\omega_i$$

where $L_i$ itself is defined by the same equation at the next surface point — making this a **Fredholm integral equation of the second kind**. Two consequences follow. First, it cannot be solved directly; it must be *sampled*, which is why Monte Carlo is not a convenience but a necessity — the integral over the hemisphere is 2-dimensional, and $L_i$ is only available by recursive evaluation. Second, the equation has a Neumann-series structure: expanding it yields a sum over path lengths, $L_o = L_e + T L_e + T^2 L_e + \cdots$, where $T$ is the light-transport operator. Each term corresponds to paths with a fixed number of bounces. Path tracing samples this series stochastically; Russian roulette is the practical truncation that keeps the estimator unbiased while bounding cost — a path of throughput $\beta$ survives with probability $p$ and is weighted by $\beta/p$, preserving expectation exactly.

## 16. Multiple Importance Sampling: The Balance Heuristic

When two sampling strategies $p_1$ and $p_2$ can both generate a sample $x$, naive combination wastes effort — samples from the worse strategy get equal weight. MIS weights each sample by its relative contribution:

$$w_i(x) = \frac{p_i(x)}{\sum_j p_j(x)}$$

so the combined estimator $\sum_i w_i(x) f(x)/p_i(x)$ remains unbiased while variance drops because each technique covers the other's blind spots. The canonical application: direct lighting combines BSDF sampling (good for glossy reflections off the light) with light sampling (good for diffuse surfaces facing the light). For a GGX BRDF evaluated against a distant area light, BSDF samples land mostly off the light's small solid angle — wasted — while light samples hit the BRDF's narrow lobe poorly. MIS with the balance heuristic yields near-optimal variance in both regimes; the *power heuristic* $w_i \propto p_i^2$ is slightly better when one strategy dominates but costs an extra evaluation per sample.

A worked sanity check: for a perfectly smooth mirror ($f_r$ a delta function), BSDF sampling is the *only* strategy that produces nonzero contributions — light sampling always yields $f_r = 0$ for the specular direction. MIS correctly assigns all weight to BSDF samples there ($w_{BSDF} \to 1$ since $p_{light}(x) \approx 0$ at the mirror direction), which is why delta components are handled analytically rather than sampled.

## 17. Path-Space vs. Image-Space: Why Denoisers Are Necessary

The rendering equation lives in path space: an integral over all paths of all lengths. A finite sample count produces an image with variance concentrated where the integrand is hard — caustics, SDS paths, sharp shadow boundaries. Denoisers (OIDN, OptiX, SVGF) operate in image space, exploiting the fact that neighboring pixels share similar radiance and that the noisy image plus auxiliary features (albedo, normals, depth) constrain the solution. They are biased estimators — they can hallucinate detail or smear genuine high-frequency variation — which is why production pipelines treat them as variance-reduction tools whose output is validated against higher-spp references, not as replacements for sampling.

The practical convergence law worth memorizing: variance falls as $1/N$ for plain Monte Carlo (so 4× samples halves noise standard deviation). Structured sampling (stratification, low-discrepancy sequences like Sobol or Halton) improves the constant factor — often equivalent to 2–8× more samples — but does not change the asymptotic rate. Quasi-Monte Carlo's advantage degrades with dimension: path-space integrals are effectively high-dimensional (each bounce adds 2+ dimensions), which is why QMC helps most in low-bounce scenarios.

## 18. Exercises (Additional)

7. **Russian roulette math.** A path has throughput $\beta = 0.1$ after 5 bounces and the scene allows up to 20. With survival probability $p = 0.5$, compute the expected contribution weight and show the estimator remains unbiased. What happens to variance if $p$ is set to 0.9 instead?

8. **MIS weights.** Two strategies sample a hemisphere uniformly ($p_1 = p_2 = 1/\pi$). Compute the balance-heuristic weight for a sample drawn from $p_1$. Now suppose $p_2$ is cosine-weighted. Recompute and explain which regions of the hemisphere each strategy dominates.
