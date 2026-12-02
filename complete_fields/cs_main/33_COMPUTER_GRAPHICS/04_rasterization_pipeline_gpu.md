---
id: cg-004
title: "The Rasterization Pipeline and the Modern GPU"
domain: computer_graphics
subdomain: rasterization_pipeline
abstract: "A detailed account of the GPU rasterization pipeline: vertex processing, tessellation, geometry shaders, clipping, rasterization rules, fragment shading, depth/stencil tests, blending, and how APIs (OpenGL/Vulkan/D3D12/Metal) expose these stages. Includes fixed-function history and programmable-shader evolution."
keywords: [GPU pipeline, vertex shader, fragment shader, rasterizer, depth test, blending, tessellation, compute shader]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Vulkan specification", "OpenGL 4.6 specification", "Direct3D 12 functional spec", "Akenine-Möller — Real-Time Rendering", "W3C/ANGLE documentation"]
evidence_class: officially_specified
related: [cg-001, cg-005, cg-011, cg-012]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/04_rasterization_pipeline_gpu.md
document_type: document
last_reviewed: 2026-11-25
---

# The Rasterization Pipeline and the Modern GPU

The rasterization pipeline is the dominant rendering architecture of interactive graphics. Understanding it explains why GPUs are shaped as they are, where work is parallelized, and what each shader stage can and cannot do.




## 1. Pipeline Stages (Vulkan/OpenGL model)

```
Vertex input → Vertex shader → Tessellation → Geometry shader →
Clip/cull → Rasterization → Fragment shader → Depth/stencil → Blending → Framebuffer
```

With **compute shaders** as a fully programmable side-entrance that bypasses the pipeline entirely.

### 1.1 Vertex input and vertex shader

Vertex buffers (position, normal, UV, skin weights…) are fetched and the **vertex shader** runs once per vertex, outputting clip-space position plus arbitrary varyings (normals, colors, texture coordinates). Instancing allows one draw call to render many copies with per-instance attributes. The vertex stage is embarrassingly parallel — thousands of threads.

### 1.2 Tessellation (optional)

Hardware subdivision: a patch of control points → tessellation factors → tessellated triangles (or quads). Enables dynamic LOD: distant patches tessellate coarsely. Mostly superseded by software subdivision or displacement maps in modern engines, but still used in terrain rendering.

### 1.3 Geometry shader (optional, deprecated in Vulkan)

Per-primitive amplification/discard — could emit multiple primitives per input. Rarely used due to poor performance characteristics and inability to reuse vertices; largely replaced by mesh shaders (see below).

### 1.4 Mesh/task shaders (D3D12/Metal/Vulkan)

Modern replacement: task shaders generate work groups, mesh shaders emit triangles with full control over vertex reuse — enables software GPU-driven pipelines and amplification.

### 1.5 Clip, cull, perspective divide

Fixed function: primitives outside the clip volume are clipped; backfaces are culled (winding test); w-division produces NDC; viewport transform to screen.

### 1.6 Rasterization

Triangles are converted to fragments (potential pixels). Key rules:

- **Top-left fill rule**: ensures watertight tiling — pixels on shared edges rasterize exactly once.
- Each fragment carries interpolated varyings — **perspective-correct interpolation** via the w-carrying trick from treatise 01.
- Optionally early depth/stencil rejection before shading (hierarchical depth testing).

### 1.7 Fragment shader

Per-pixel programmable stage: texture sampling, lighting computation, material evaluation. This is where most visual complexity lives. Fragment shaders can discard fragments (alpha-test) and write multiple render targets (MRT) for deferred shading.

### 1.8 Depth and stencil tests

- **Depth test** (LESS/EQUAL/GREATER…): fragment kept only if its interpolated depth passes vs. the depth buffer — occlusion resolution.
- **Stencil test**: per-pixel mask buffer for effects (portals, shadows via shadow volumes historically, outlines, decals).
- Combined with **early-z** optimization: depth test before fragment shading when shader doesn't modify depth.

### 1.9 Blending

Fixed-function blend of fragment output with framebuffer content using Porter-Duff-style operators (see treatise 02). Alpha blending requires sorting transparency back-to-front or order-independent techniques.

### 1.10 Compute shaders

General-purpose GPU compute: arbitrary parallel programs over buffers — particle systems, physics, culling, post-processing, ML inference. The compute API (Vulkan compute, CUDA, Metal compute) unified graphics and general compute on the same silicon.

## 2. GPU Architecture Reality

GPUs are throughput machines: thousands of small cores grouped into streaming multiprocessors (NVIDIA) or execution units (AMD/Intel), with a hierarchy of registers, shared memory/L1, L2, and global DRAM. Design consequences:

- **SIMT execution**: threads in a warp/wavefront execute in lockstep; divergent branches serialize — branchless code is faster.
- **Memory-bound vs. compute-bound**: most rendering is memory-bound (texture fetches); the roofline model predicts performance.
- **Latency hiding**: many warps per core hide memory latency.
- **Coalesced access**: adjacent threads should access adjacent memory for full bandwidth.

## 3. API and Driver Layers

- **Vulkan/D3D12/Metal**: explicit low-level APIs — application manages memory, synchronization, pipeline state objects. Expose modern features (bindless, mesh shaders, ray tracing) but require expertise.
- **OpenGL**: older implicit API still widely used; ANGLE translates it to Vulkan/D3D/Metal on mobile.
- **WebGPU**: web-exposed modern API (Vulkan/D3D12/Metal backends) — the future of browser graphics.
- **Drivers**: translate API calls to GPU commands; shader compilation to vendor ISA (SPIR-V → NVIDIA/AMD/Intel machine code); state caching; present/swapchain management.

## 4. Fixed-Function History

First-generation GPUs (1990s–2000s) had fixed T&L (transform & lighting) units; programmability arrived with vertex/pixel shaders (GeForce 3, 2001), unifying graphics and compute. Every "new" feature eventually became fixed-function or a compute pattern (e.g., hardware ray tracing cores in RTX GPUs, mesh shading units).

## 5. Performance Characteristics

- **Fill-rate bound**: too many fragments — reduce overdraw (early-z, smaller quads).
- **Vertex-bound**: too much vertex work — LOD, instancing.
- **Bandwidth-bound**: texture streaming, compressed formats (BC/ASTC/ETC), mipmapping.
- **Draw-call bound**: CPU overhead per draw — instancing, batching, GPU-driven indirect draws.

## 6. Security and Correctness Notes

GPU drivers are a major attack surface (see treatise 34/11): shader compilers, command buffers, and memory management bugs have produced privilege-escalation CVEs. Robust applications validate indices, bound buffers, and avoid trusting GPU-generated data blindly.

## 7. Rasterization Rules in Detail

Rasterization converts triangles to fragments, and the exact rules determine correctness at shared edges — get them wrong and you get cracks or double-blending.

**The top-left rule.** A fragment center (sample point) is covered if it lies inside the triangle, with ties broken so that an edge which is a "top" or "left" edge (in screen space) includes its boundary while the opposite edges exclude it. Concretely: for an edge from (x₀,y₀) to (x₁,y₁), it's a "top" edge if y₀ == y₁ is false... more precisely, an edge is a top edge if it's horizontal and above... the standard formulation: an edge is a top edge if y₀ < y₁ or (y₀ == y₁ and it lies on the top of the triangle); a left edge has x₀ < x₁ when going downward. The rule guarantees that two adjacent triangles sharing an edge produce exactly one fragment per shared pixel — the union of fragments tiles the screen with no gaps or overlaps. This is *why* watertight meshes don't show seams between triangles.

**Conservative rasterization.** Standard rules cover fragments whose *centers* are inside — fine for filled triangles, wrong for lines or thin geometry that can fall between sample points. Conservative rasterization (a rasterizer option in D3D12/Vulkan via `conservative` rasterization state) generates fragments for *any* pixel the primitive touches. This is essential for **occlusion culling via software rasterization** (GPU-driven engines like id Tech and Unreal's Nanite rasterize depth-only into a low-res buffer with conservative rules to determine visibility) and for screen-space line rendering.

**Sample positions.** With MSAA, coverage is evaluated at N subpixel sample positions per pixel instead of the single center; the fragment shader runs once per pixel (at pixel center or at a designated "centroid" when the center is uncovered) and the fixed-function blender averages samples. Centroid interpolation matters: a triangle covering only a corner of a pixel still shades correctly because varyings are evaluated at the covered sample centroid, not the pixel center.

**Early-z and depth prepass.** The depth test can run before fragment shading when the shader doesn't write depth — saving shading cost on occluded fragments. A **depth prepass** renders the scene depth-only first, then the color pass tests against it; this converts most overdraw into cheap depth-only work and is standard in deferred renderers and Nanite-style pipelines.

## 8. Deferred vs. Forward vs. Tiled Rendering

The stage model supports three dominant architectures:

- **Forward rendering**: one pass per object (or light-per-object); shading happens in the fragment shader with all lights evaluated per fragment — simple, but light count multiplies cost.
- **Deferred rendering**: geometry pass writes G-buffer (albedo, normal, material params) to multiple render targets; a lighting pass reads the G-buffer and evaluates lights per pixel — light cost scales with screen pixels, not objects; enables hundreds of lights. Costs: no hardware MSAA on the G-buffer (needs custom AA), material diversity limited to the G-buffer layout, transparency needs a forward pass.
- **Tiled/clustered deferred**: the modern standard — screen divided into tiles (e.g., 16×16 or 32×32), each tile's visible light set computed once on GPU (clustered shading assigns lights to depth-slices × screen tiles), then a single fullscreen pass shades each tile reading only relevant lights. This is how Unity HDRP, Unreal, and Frostbite handle thousands of lights at 4K.

**Mesh shaders and GPU-driven pipelines** represent the newest evolution: instead of CPU iterating draw calls, a **task shader** reads a global instance buffer, frustum-culls and LOD-selects on GPU, emits mesh shader work groups that generate triangles directly — vertex reuse happens in on-chip memory. Combined with **bindless** resource access (one big descriptor table, no per-draw rebinding) and **indirect draw** (`vkCmdDrawIndirect` / `ExecuteIndirect`), the CPU submits a handful of commands per frame while the GPU culls millions of instances. Nanite (Unreal) pushes this to per-cluster visibility using software rasterization of a cluster hierarchy — effectively a GPU BVH traversal that decides which micro-triangles to draw, replacing LOD chains with continuous level-of-detail.

## 9. Synchronization, Memory, and the Command Model

Explicit APIs moved synchronization to the application: command buffers are recorded on CPU then submitted; **semaphores/fences** order queue operations; **barriers** order memory access between pipeline stages. Common pitfalls:

- **Hazard tracking**: a fragment shader reading a texture while blending writes it — needs explicit barriers or subpass dependencies (Vulkan render passes formalize this).
- **Buffer orphaning**: streaming dynamic buffers (per-frame uniforms) requires either persistent-mapped ring buffers with fence-tracked frames-in-flight or `vkQueueSubmit` + `MAP_INVALIDATE`.
- **Bindless descriptors**: one giant descriptor set indexed by resource ID — removes per-draw binding cost entirely, but requires robust bounds checking and lifetime management (bindless + residency sets are how modern engines avoid descriptor churn).

**Memory hierarchy performance rules** remain the practical core: keep textures BC7/ASTC compressed, prefer `textureGrad`/`textureLod` to control mip selection, ensure vertex/index buffers are 16-byte aligned for coalesced fetches, and prefer structured buffers over images for compute reads when filtering isn't needed.

### 9.1 Tile-Based Deferred Rendering (TBDR) on Mobile

Mobile GPUs (Apple Silicon, ARM Mali, Qualcomm Adreno in TBDR mode) invert the desktop model: instead of streaming fragments to DRAM, the GPU renders into on-chip tile memory (typically 16×16 to 32×32 pixel tiles), running all fragment work for a tile while its data is still in fast SRAM, then writes the tile out once. Consequences:

- **Framebuffer fetch / programmable blending** is nearly free — the fragment shader can read the current tile pixel, enabling order-independent transparency tricks and custom blending without render-target round-trips.
- **Deferred rendering is cheap** on TBDR because G-buffer reads/writes stay on-chip — this is why tiled deferred is the default on mobile engines (Unity URP's deferred path, Unreal mobile).
- **Overdraw is less catastrophic** than on immediate-mode desktop GPUs, but vertex cost and texture bandwidth still dominate; hidden surface removal happens *after* vertex shading unless the GPU has TBDR vertex reuse optimizations.
- **Resolve passes**: MSAA on TBDR resolves per-tile in on-chip memory — cheaper than desktop's memory-bound resolve, which is why 4x MSAA is standard on mobile while 8x is rare.

The architectural lesson: "the GPU" is not one architecture. Desktop discrete GPUs are immediate-mode, bandwidth-fed raster machines; mobile SoCs are tile-based, on-chip-memory machines. Shader code that's optimal for one (e.g., heavy dependent texture reads) can be pathological for the other.

## 10. Shader Stage Capabilities: What Each Stage Can Express

The API spec defines hard boundaries on what each stage may do; knowing them prevents designs that can't be implemented.

**Vertex shader**: receives vertex attributes + per-instance/per-vertex IDs (`gl_VertexIndex`, `SV_VertexID`), outputs clip position (required) plus arbitrary user varyings (limited count — typically 32+ vec4 in modern APIs). Cannot know neighboring vertices (except via `gl_VertexIndex` fetches from SSBOs in "vertex pulling" setups), cannot discard. Its output is replicated per-primitive — a vertex shared by 6 triangles runs the shader once but its outputs are interpolated 6 ways.

**Tessellation control/evaluation**: control shader sets tessellation factors per patch; evaluation shader positions tessellated vertices — used for hardware LOD and displacement. Domain shaders in D3D12.

**Geometry shader**: per-primitive input, can emit 0..N primitives — the only stage that can amplify geometry post-vertex, but vertex reuse is lost (each emitted vertex is shaded independently). Deprecated in Vulkan in favor of mesh shaders; still present in OpenGL/D3D11.

**Mesh/task shaders** (D3D12 `AS`/`MS`, Metal object/mesh, Vulkan `VK_EXT_mesh_shader`): task shader = compute-like, reads instance data, emits threadgroup payloads; mesh shader = per-primitive control, emits vertices/indices into on-chip output, full vertex reuse within the mesh shader workgroup. This is the stage that makes GPU-driven pipelines possible — visibility and LOD decisions happen entirely on GPU.

**Fragment shader**: per-fragment (≈per-pixel-per-sample for shading), reads varyings + textures via samplers, writes color(s) to render targets (MRT up to 8 in D3D12/Vulkan), can `discard` (alpha-test; kills early-z benefits), can write depth (`SV_Depth`/`gl_FragDepth` — disables early-z), can read other fragments via programmable blending / raster order views / `demote` (fragment shading rate, shader framebuffer fetch on mobile TBDR GPUs).

**Compute shader**: arbitrary — reads/writes buffers and images, no fixed position in the graphics pipeline; synchronizes via barriers and events. Powers culling, particles, post-FX, deferred lighting, ML inference. On tile-based mobile GPUs (Apple/ARM/Mali), compute and fragment work share the same cores — memory locality determines performance more than raw ALU.

**Ray tracing shaders** (separate pipeline): raygen, closest-hit, any-hit, miss, intersection/callable — discussed in treatise 05; coexist with raster pipeline via the same command buffer with different bind points.

## 11. Worked Example: G-Buffer Layout for Clustered Deferred

A production deferred renderer allocates its G-buffer as several render targets rather than one fat buffer — each RT gets optimal format and compression:

| RT | Format | Contents |
|----|--------|----------|
| 0 | RGBA8 (or BC7) | Albedo (sRGB) + material ID/roughness in alpha |
| 1 | RGB10A2 | World-space normal (octahedral-encoded) + specular flag |
| 2 | RG16F | Metallic + roughness |
| 3 | R32F | Linear depth (view-space z) — for clustered light assignment |
| 4 | RGBA8 | Emissive / additional material params |

The lighting pass then: (1) reconstructs world position from depth + inverse view-projection; (2) determines the pixel's cluster (tile x,y + depth slice); (3) iterates only the lights assigned to that cluster — typically 10–100 vs. thousands globally; (4) evaluates BRDF per light accumulating into HDR buffer. This layout is why deferred supports diverse materials: the G-buffer is a *material descriptor*, not a fixed shading model — the lighting shader switches on material ID.

**Memory cost** at 4K: RT0–4 ≈ 67–134 MB/frame uncompressed — manageable on desktop, why mobile deferred renderers use fewer/smaller targets or forward+ (per-object light lists) instead.

## 12. Exercises

1. **Top-left rule application.** Two triangles share an edge from pixel (4,4) to (10,4) — one above, one below the edge. Which triangle covers fragment centers on the shared edge? Now tilt the edge slightly so it becomes non-horizontal — does the answer change? Explain using the top/left rule.

2. **Conservative rasterization use case.** Why does software occlusion culling require conservative rasterization rather than standard center-sampling? What artifact appears if you use center sampling for the occlusion buffer?

3. **Deferred shading trade-offs.** List three scene types where deferred shading underperforms forward rendering (hint: transparency, small object counts, MSAA requirement) and explain the mechanism for each.

4. **Early-z analysis.** A fragment shader computes a 40-instruction lighting loop and does not write depth. The triangle is fully occluded. With early-z enabled vs. disabled, how many fragment shader invocations execute? What breaks early-z? (Hint: `discard`, depth writes, alpha-test.)

5. **GPU-driven design.** Estimate CPU savings: a scene with 100k instanced objects currently issues 100k draw calls at ~5 µs CPU cost each. With GPU-driven indirect draws the CPU issues 3 commands. What's the theoretical CPU time saved per frame, and what new GPU costs appear?

6. **Depth prepass cost.** A deferred renderer does a depth-only prepass (vertex+depth) then a full G-buffer pass. When does the prepass *lose* performance? Consider a scene that is mostly skybox/clear color with few occluders.

## 13. Summary

The rasterization pipeline is a staged, mostly-fixed architecture with programmable islands (vertex/mesh/fragment/compute shaders). Its design reflects GPU hardware: massive parallelism, memory-bandwidth dominance, and a strict stage ordering that enables early optimizations like hierarchical depth testing. Every higher-level rendering technique — deferred shading, shadow maps, post-processing — is built as a configuration of these stages.

## 14. A Stage-by-Stage Trace: One Draw Call, End to End

Following a single triangle through Vulkan-style pipeline stages makes the fixed-function/programmable boundary concrete. Suppose the app records `vkCmdDraw(3)`:

1. **Vertex Input** (fixed): fetches 3 vertices' attributes — position, normal, UV, tangent — from bound vertex buffers. Format conversion (e.g., `VK_FORMAT_R32G32B32_SFLOAT` → float4) happens here; misaligned or wrong-format attributes are a top source of "garbage geometry" bugs.

2. **Vertex Shader** (programmable): one invocation per vertex. Computes `gl_Position` (clip space), passes varyings. The shader *cannot* know its neighbors — no adjacency, no triangle-level decisions. This constraint is why algorithms needing topology (silhouette detection, geometry amplification) must move to mesh shaders or compute.

3. **Tessellation** (optional, programmable control + evaluation): subdivides the triangle per-patch. Only worth enabling when the vertex density is insufficient — terrain displacement, smooth NURBS-like surfaces — because it multiplies downstream cost quadratically in subdivision factor.

4. **Geometry Shader** (programmable, deprecated in newer APIs): one invocation per *primitive*, can emit 0..N primitives. Powerful but serializes badly on wide GPUs; modern code prefers mesh shaders or compute-driven expansion.

5. **Clipping & Culling** (fixed): Sutherland–Hodgman against the 6 clip planes produces a convex polygon (convex because the intersection of half-spaces is convex); back-face culling then discards by winding order — cheap and done *before* rasterization to save fill work.

6. **Viewport Transform + Rasterization** (fixed): maps clip coords to window coords, then per-pixel coverage. The rasterizer applies the fill convention (top-left rule) deterministically so adjacent triangles share edges exactly — no double-drawn or missed pixels.

7. **Fragment Shader** (programmable): per covered sample/pixel. Where lighting, materials, and texture fetches live. Early-z may already have killed the fragment if a nearer depth exists — the shader must not have side effects (texture writes are the exception, handled via framebuffer fetch).

8. **Per-Sample Tests** (fixed): stencil, depth (with configured compare op), then blending against the framebuffer. Order matters: stencil can kill fragments before the depth read, saving bandwidth.

9. **Framebuffer Write**: color, depth, stencil outputs land in bound attachments. MSAA resolves (averaging samples → pixel) happen at resolve time or implicitly on read.

The key architectural insight: stages 5–6 and 8–9 are fixed-function *hardware blocks* running in parallel across thousands of pixels; stages 2, 4, 7 are shader cores running the same program across thousands of invocations. GPUs win by keeping both massively parallel — any stage that forces serialization (geometry shader amplification, dependent texture reads in fragment shaders) shows up immediately in frame time.

## 15. Exercises (Additional)

7. **Early-z interaction.** A fragment shader writes to a storage image (SSBO) unconditionally. Explain why this forces the implementation to disable early-z, and describe the visual symptom if the app also relies on depth-tested overdraw reduction.

8. **Pipeline barrier minimality.** Given a compute pass that writes a texture later sampled by a fragment shader, enumerate the minimal `vkCmdPipelineBarrier` stage/access masks needed, and explain why omitting the fragment-shader stage causes stale reads on tiled GPUs.
