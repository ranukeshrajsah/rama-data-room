---
id: cg-011
title: "Real-Time Rendering: Deferred Shading, Shadows, LOD, and GPU-Driven Pipelines"
domain: computer_graphics
subdomain: real_time_rendering
abstract: "The engineering of real-time graphics: forward vs. deferred rendering, shadow mapping algorithms, level-of-detail systems, occlusion culling, post-processing, HDR pipelines, anti-aliasing, and modern GPU-driven rendering techniques including bindless resources and mesh shaders."
keywords: [deferred shading, shadow mapping, LOD, occlusion culling, HDR, post-processing, GPU-driven rendering, bindless]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Akenine-Möller — Real-Time Rendering 4th ed.", "Engel et al. — ShaderX", "NVIDIA bindless/mesh shader docs", "CryEngine/Unreal rendering docs"]
evidence_class: widely_accepted_practice
related: [cg-004, cg-007, cg-008, cg-012]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/11_real_time_rendering.md
document_type: document
last_reviewed: 2026-11-25
---

# Real-Time Rendering

Real-time rendering must produce acceptable imagery at interactive frame rates — 30–120 fps, meaning 8–33 ms per frame. This constraint drives every architectural decision: forward vs. deferred, shadow algorithms, LOD strategies, and the emerging GPU-driven paradigm.

## 1. Forward vs. Deferred Rendering

**Forward rendering**: geometry drawn in one pass; each fragment shaded immediately with all lights affecting it. Simple, low memory, good for transparency and few lights — but per-fragment light count is bounded.

**Deferred rendering** (deferred shading): first pass writes surface attributes (position, normal, material params) to the **G-buffer** without lighting; second pass evaluates lighting per-pixel using G-buffer data. Lights become screen-space — many lights cost per-pixel not per-fragment-light. Dominant in games (Unreal, Frostbite). Costs: G-buffer memory bandwidth, MSAA complications (resolved depth tricks or per-sample shading), transparency still needs forward pass.

**Deferred+ / clustered shading**: hybrid — forward rasterization with per-tile/cluster light lists (compute shader culling) — better MSAA support, now standard in modern engines (Frostbite, Unreal 5).

## 2. Shadow Mapping

The dominant real-time shadow technique: render scene depth from the light's viewpoint into a shadow map; at shading time, compare fragment's light-space depth against the map.

- ** acne/bias**: self-shadowing artifacts — fixed via depth bias, normal offset bias, and slope-scaled bias.
- **Resolution**: texel density varies across the shadow frustum — **cascaded shadow maps (CSM)** split the view frustum into depth slices, each with its own map resolution.
- **PCF/PCSS/VSM**: percentage-closer filtering for soft shadows; contact-hardening shadows (PCSS) vary penumbra by occluder distance — expensive but pretty.
- **Alternatives**: shadow volumes (stencil-based — geometrically exact, poor for complex scenes), ray-traced shadows (RTX — accurate, used in modern titles).

## 3. Level of Detail (LOD)

Far objects don't need full detail:

- **Geometric LOD**: precomputed mesh chains (HLOD, mesh decimation); or **continuous LOD** via tessellation/displacement; or **GPU-driven LOD** via compute shader selection per instance.
- **Texture LOD**: mipmaps (treatise 08).
- **Shader LOD**: cheaper material models at distance.
- **Impostors/billboards**: distant objects rendered to sprites — extreme LOD.
- **LOD selection**: screen-space error metrics — choose detail level where projected error < threshold.

## 4. Occlusion Culling

Avoid processing invisible geometry:

- **Frustum culling**: cheap — objects outside view frustum skipped (every engine).
- **Backface culling**: triangles facing away skipped (hardware, treatise 04).
- **Portal culling**: indoor scenes — only render rooms visible through portals.
- **Hardware occlusion queries**: GPU reports if bounding box is occluded — latency issues limit usefulness.
- **Software occlusion culling (Hi-Z)**: compute shader tests bounding boxes against a hierarchical-Z buffer (depth pyramid) — GPU-driven culling standard (Frostbite's, Unreal's).
- **PVS (potentially visible sets)**: precomputed for static scenes (id Tech, Source) — expensive preprocessing, exact results.

## 5. Post-Processing

Fullscreen passes after scene render:

- **Bloom**: bright-pass + separable Gaussian blur + additive — glow around lights.
- **Tonemapping**: HDR→LDR — Reinhard, filmic curves (ACES), or learned operators.
- **Color grading**: LUTs or per-channel adjustments.
- **Anti-aliasing**: MSAA (raster), FXAA (post), TAA (temporal accumulation — standard now), DLSS/FSR (AI upscaling + AA).
- **Depth of field, motion blur, vignette**: screen-space effects with trade-offs (ghosting, artifacts).
- **SSR (screen-space reflections)**: ray-march the depth buffer — misses off-screen reflections; hybrid with RT reflections.

## 6. HDR Pipeline

Render in floating-point HDR throughout (RGBA16F typical); only tonemap at display. Prevents clipping at bright lights, enables physically plausible exposure. Hardware HDR displays (HDR10, Dolby Vision) extend the range to output.

## 7. GPU-Driven Rendering

The modern paradigm shift: move culling/draw submission to the GPU.

- **Bindless resources**: all textures/buffers accessible by index — no descriptor rebinding overhead (Vulkan descriptor indexing, D3D12 bindless, Metal argument buffers).
- **Indirect draw**: GPU writes draw commands (draw_indirect) — culling results feed rendering without CPU round-trip.
- **Compute-driven pipeline**: compute shader does frustum/occlusion/LOD culling, generates indirect draws, updates instance data — CPU only issues one big dispatch. Frostbite ("high-level programming of the GPU"), Unreal Nanite (virtualized geometry — continuous LOD clusters), id Tech exemplify this.
- **Nanite-style virtual geometry**: geometry streamed in clusters, LOD-selected on GPU — removes traditional LOD/streaming complexity.

## 8. Memory and Bandwidth

Real-time rendering is memory-bound: G-buffer writes, texture fetches, shadow maps, post-process ping-pong buffers all consume bandwidth. Optimizations: compressed formats, tile-based rendering (mobile GPUs — TBDR — huge power savings), bindless + bindless residency, depth prepass to reduce overdraw.

## 9. Shadow Mapping: The Math

Shadow mapping is a **depth texture rendered from the light's viewpoint**. At shading time, the fragment's position is transformed into light space; if its depth exceeds the stored shadow-map depth at that (u,v), it's in shadow.

**The acne problem**: the shadow map stores depth at texel resolution, but the shading samples at pixel resolution — a surface sloped relative to the light has texels "behind" the true surface, causing self-shadowing stripes. Fixes:

- **Depth bias**: subtract a constant from stored depth — pushes shadow surface closer to light, but too much causes peter-panning (shadows detached from objects).
- **Normal offset bias**: offset the lookup position along the surface normal — scales with slope, better for angled surfaces.
- **Slope-scaled bias**: bias = max(0, (1 − N·L))·constant — proportional to how grazing the light angle is; the standard fix.
- **PCF (percentage-closer filtering)**: sample the shadow map at N×N neighboring texels, average the pass/fail results — produces soft penumbra edges; the hardware standard (sampler compare mode).

**Cascaded shadow maps (CSM)**: a single shadow map can't give uniform texel density across a large view frustum — near objects need high res, far objects waste it. Split the view frustum into K depth slices (practical split scheme: logarithmic + practical mix); each slice gets its own shadow map tightly fitted to its sub-frustum. Cost: K shadow renders + K texture lookups per fragment; typical K = 3–4.

**Contact-hardening shadows (PCSS)**: estimate penumbra width from occluder distance — blocker search finds average occluder depth, penumbra = light_size·(receiver_depth − blocker_depth)/blocker_depth; then PCF with variable kernel. Pretty soft shadows with correct contact hardness, but 3 passes (blocker search, penumbra estimation, PCF) — expensive; RTX ray-traced shadows are replacing it.

**Modern alternatives**: ray-traced shadows via RT cores (exact, handles area lights and soft shadows naturally — now standard in UE5/RTX titles), virtual shadow maps (Nanite-style — page-table'd shadow atlas, only renders needed tiles).

## 10. Post-Processing: The Math Behind the Effects

**Bloom**: extract pixels above threshold, downsample + blur (separable Gaussian — two 1-D passes), add back. The separable property (2D Gaussian = row pass + column pass) makes it O(n) not O(n²). Modern bloom uses dual-kawase or mip-chain blur for fewer passes.

**Tonemapping**: HDR radiance → display-referred [0,1]. The problem: naive clamp destroys highlights; linear scale looks washed out. Filmic curves (ACES fitted, AgX, Narkowicz) compress highlights while preserving midtone contrast. Reinhard `L/(1+L)` is simple but desaturates brights; the "filmic" family adds a toe/shoulder. Auto-exposure (eye adaptation) modulates exposure over time — essential for interior/exterior transitions.

**TAA (temporal anti-aliasing)**: jitter the camera sub-pixel each frame, blend history via exponential moving average with neighborhood clamping (reject history when disoccluded or lighting changed). Converts aliasing into stable, converged images at 1× shading cost — the current standard. Failure modes: ghosting on disocclusion, shimmer on specular, requires motion vectors.

**SSR (screen-space reflections)**: march the depth buffer from the reflection vector; hit = screen-space reflection, miss = fallback (probe/RT). Cheap approximation that fails for off-screen reflectors — hybrid with RT reflections is the modern answer.

**Upscaling**: DLSS/FSR/XeSS reconstruct a high-res image from a low-res render + motion vectors + depth — AI-temporal (DLSS) or spatial-temporal (FSR 3) — effectively buying resolution for free at ~10–20% extra cost.

## 11. GPU-Driven Pipeline: End-to-End

The full modern pipeline (Frostbite/UE5/Nanite style):

1. **CPU**: coarse scene graph, uploads instance buffer (transform, mesh ID, material ID) once per frame — no per-object draw calls.
2. **GPU culling pass** (compute shader): for each instance/cluster — frustum test, occlusion test vs Hi-Z buffer, LOD selection, shadow-caster classification. Writes surviving instances to compacted buffer.
3. **Draw generation**: compute shader emits indirect draw commands (count + buffer offsets) — `ExecuteIndirect`/`vkCmdDrawIndirect`.
4. **Rasterization**: GPU executes indirect draws reading the compacted instance buffer via bindless resources — zero CPU involvement per draw.
5. **Nanite variant**: geometry is pre-clustered; software rasterization of cluster hierarchy produces visibility buffer → material resolution → deferred shading. Continuous LOD replaces discrete LOD chains.

The win: CPU submits ~3–10 commands/frame regardless of scene complexity (100k instances); the GPU does all per-object work in parallel. This is the architecture that made 100M-triangle scenes practical.

## 12. The Rasterization Pipeline and Memory Architecture

Every draw call traverses a fixed pipeline: **vertex processing** (per-vertex transforms, skinning) → **primitive assembly & tessellation** → **rasterization** (triangle → fragments via edge functions; hardware computes coverage and interpolates varyings) → **fragment shading** (per-pixel lighting/material) → **per-fragment operations** (depth test, stencil, blending) → **render target write**. Modern APIs expose each stage as a programmable shader (see treatise 12); fixed-function stages survive only in rasterization itself.

**Early vs. late depth testing.** GPUs test depth *before* fragment shading when possible — fragments failing the depth test never run the expensive shader. This makes the **depth prepass** valuable: render opaque geometry depth-only first, then shade with early-Z rejecting most overdraw. Overdraw — multiple fragments covering the same pixel — is the hidden cost of unsorted alpha and overlapping geometry; a depth prepass typically recovers 20–40% of fragment-shading time in dense scenes.

**Tile-Based Deferred Rendering (TBDR)** — the mobile architecture. Instead of streaming the whole framebuffer through DRAM, the GPU splits the screen into small tiles (e.g., 32×32), loads each tile's color/depth into on-chip SRAM, renders all geometry affecting that tile, then writes back once. Bandwidth — the scarcest resource on mobile — drops dramatically because intermediate data never touches DRAM. Apple A-series and most mobile GPUs are TBDR; discrete GPUs use **immediate-mode renderers** with large L2 caches and high DRAM bandwidth instead. The trade-off: TBDR is power-optimal but adds tile scheduling complexity; immediate mode is simpler and better for desktop-class bandwidth.

**Render passes and bandwidth.** Every fullscreen post-process pass reads and writes the entire framebuffer. At 4K RGBA16F that's 3840×2160×8 bytes ≈ 66 MB per pass — read + write ≈ 132 MB of DRAM traffic. Ten post passes ≈ 1.3 GB/frame; at 60 fps that's ~80 GB/s just for post-processing — a significant fraction of a console's memory bandwidth. This is why engines fuse passes (bloom threshold+downsample in one, tonemap+AA resolve in one) and why mobile avoids multi-pass post entirely.

**Comparison of pipeline architectures:**

| Architecture | Light model | MSAA | Memory cost | Best for |
|---|---|---|---|---|
| Forward | Per-light loops in shader | Native | Low | Mobile, few lights |
| Deferred | Screen-space, unlimited | Resolved depth tricks | High (G-buffer) | Many lights, no transparency |
| Clustered forward | Tiled light lists | Native | Medium | Modern default (UE5, Frostbite) |
| Tiled forward (TBDR) | Per-tile light lists | Native | Low | Mobile GPUs |

**Instancing and draw-call economics.** A naive engine issuing one draw call per object pays CPU cost per call — validation, state changes, driver translation — historically ~5–20 µs each on the CPU. Instancing collapses identical geometry into one draw with per-instance attributes (transform, material index) in a buffer; a forest of 10k identical trees becomes one call. The GPU-side equivalent is the indirect/execute-indirect path of section 11. State-change minimization — sorting draws by material/shader to avoid pipeline rebinding — remains a CPU-side discipline even in GPU-driven pipelines, since barrier and pipeline switches still cost.

**Visibility buffers and deferred+ materials.** The visibility-buffer approach (Wihlidal's SIGGRAPH 2013 work, later adopted by id Tech and Nanite-style systems) rasterizes only triangle IDs and barycentrics — no shading in the raster pass — then a compute pass resolves materials per pixel. This decouples geometric complexity from shading cost entirely: rasterization becomes pure visibility determination, and materials can be arbitrarily complex without inflating G-buffer bandwidth. The trade-off is an extra fullscreen pass and loss of hardware MSAA (needs compute-resolved AA), which is why it's dominant in forward-looking engines but not universal.

## 13. Worked Example: Frame Budget Allocation

Suppose a console target of 60 fps gives a **16.67 ms frame budget**, split across: culling + draw submission (1.5 ms CPU), shadow pass (2 ms GPU), base pass G-buffer/raster (4 ms), lighting + post (5 ms), present/sync (1 ms headroom), leaving ~3 ms GPU slack. Now suppose the scene adds deferred decal decals requiring an extra G-buffer read-modify-write pass costing 1.2 ms — the budget forces a trade: reduce shadow map resolution (−0.8 ms), merge two post passes (−0.6 ms), or cut LOD threshold earlier. This arithmetic — milliseconds are the currency — is why rendering features ship behind quality presets rather than on/off switches.

**LOD math.** Screen-space error for a geometric LOD: projected error ≈ (geometric deviation × screen height) / (distance × focal length). With a 60° vertical FOV on a 1080p target, an object 100 m away can tolerate ~10 cm of geometric deviation before the error exceeds ~1 pixel; the same object at 10 m tolerates ~1 cm. LOD selection therefore becomes a per-object distance lookup against precomputed thresholds — or, in GPU-driven pipelines, a compute-shader table lookup per cluster. Hysteresis (switch LOD only when error exceeds threshold by a margin) prevents popping at boundary distances.

**Occlusion culling numbers.** A Hi-Z buffer stores a mip pyramid of the depth buffer; testing a bounding box against it costs ~log₂(mip levels) fetches. A forest scene with 100k trees might cull to 8k visible — a 12× reduction in rasterization work. The catch: the Hi-Z buffer is one frame stale, so newly revealed geometry can pop in; engines compensate with conservative bounds or CPU-side prediction.

**Anti-aliasing trade-offs.** MSAA 4× costs ~2–4× rasterization bandwidth but is "free" in shading (per-sample depth, per-pixel shading via centroid). TAA costs ~1.3× total frame time but adds temporal stability and enables higher internal resolution via upscaling. On bandwidth-limited mobile, TAA + dynamic resolution almost always beats MSAA.

## 14. Hybrid Ray Tracing: RT Cores in a Raster Pipeline

Modern GPUs add **ray-tracing cores** — fixed-function BVH traversal units — alongside the traditional raster pipeline. The hybrid approach keeps rasterization for primary visibility (it's still faster for coherent primary rays) and uses rays for the effects where raster struggles: reflections, shadows, ambient occlusion, and global illumination.

**Mechanics.** The scene is bottom-level-accelerated into a BVH (BLAS per object, TLAS over instances). Shader entry points emit rays via `TraceRay`/`rayQuery` intrinsics; RT cores traverse the BVH in hardware at ~1–2 TFLOPS-equivalent throughput, returning hit distance + primitive ID + barycentrics. Any-hit shaders handle transparency/alpha-tested foliage; closest-hit shaders evaluate material and spawn continuation rays.

**Integration patterns.** One-bounce reflections: after deferred shading, trace a reflection ray per pixel (or per probe), gather radiance, blend. Shadow rays: for each light, trace sun→fragment; RT shadows handle area lights and soft penumbrae natively via ray cones — no more PCSS blocker search. Ambient occlusion: short rays in a hemisphere estimate local occlusion — far cheaper and more accurate than SSAO's depth-buffer heuristics.

**Performance reality.** Ray counts scale brutally: 4 rays/pixel at 4K = ~33M rays/frame. RT cores budget roughly 10–50 Mrays/s effective throughput depending on BVH quality and coherence — so full-screen RT effects cost several milliseconds. Production compromise: render RT effects at lower resolution and upsample, restrict to pixels likely to benefit (specular mask for reflections), or use **ReSTIR** (reservoir-based spatio-temporal reuse) to amortize noisy path-traced estimates across frames — the technique behind path-traced modes in recent titles.

**BVH quality is everything.** A poorly built BVH (unbalanced, huge leaf bounds) turns RT cores into memory-latency-bound wanderers; SAH-built, compressed BVHs with quantized node data (e.g., 4-byte nodes via compressed encodings) are standard. Rebuilding BLAS on dynamic objects every frame is expensive — engines use refit (update bounds only) for moving rigid objects and reserve rebuilds for deformable/skin meshes.

## 15. Further Reading

- Akenine-Möller, Haines, Hoffman — *Real-Time Rendering* (4th ed., AK Peters) — the canonical text; chapters on shadows, LOD, and post-processing are definitive.
- Engel, Szirmay-Kalos, Koller, Frey — *Real-Time Volumetric Rendering Course* and *GPU Pro* series — practitioner-level techniques.
- Wihlidal (Frostbite) — *Approaching Zero Driver Overhead* and related GDC talks — the GPU-driven rendering paradigm in production.
- Burns & Hunt — *The Visibility Buffer* (SIGGRAPH 2013) — Nanite's intellectual ancestor; decouples visibility from shading.
- Patney — *Rendering in the Continuum* and *NVIDIA RTX* documentation — ray-traced pipeline integration.
- Karis — *Real Shading in Unreal Engine 4* (SIGGRAPH 2013) — the standard reference for production shading architecture.

## 16. Exercises

1. **CSM split scheme.** For near=0.1, far=1000, compute practical split distances for 4 cascades using the practical split formula z_i = λ·(n·(f/n)^(i/K)) + (1−λ)·(n + (f−n)·i/K) with λ=0.5.

2. **Shadow bias tuning.** A floor receives acne at grazing light angle but peter-panning when bias is too high. Which bias type (constant/normal/slope-scaled) fixes each, and why?

3. **Deferred vs. clustered.** A scene has 200 point lights and needs MSAA. Compare deferred (G-buffer) vs. clustered forward: which wins and why?

4. **TAA disocclusion.** A fast-moving object reveals background previously occluded. What happens to the history buffer, and how does neighborhood clamping mitigate it? What's the residual artifact?

5. **GPU-driven culling.** A scene has 50k instances; CPU culling costs 3µs/instance. GPU culling processes 50k in ~0.5ms total. Compute the CPU time saved per frame at 60fps.

6. **Bloom separability.** Prove the 2D Gaussian blur can be done as two 1-D passes: G(x,y) = G_x(x)·G_y(y) implies the convolution separates. Why does this matter for performance?

## 17. Summary

Real-time rendering is a systems optimization problem: choose forward vs. deferred by light count and MSAA needs; shadow maps with cascades for coverage; LOD at every level (geometry/texture/shader/impostor); occlusion culling from frustum to Hi-Z; post-processing for the final image; HDR throughout. The GPU-driven paradigm — bindless, indirect, compute-driven — is the current frontier, pushing culling and draw submission onto the GPU to eliminate CPU bottlenecks.
