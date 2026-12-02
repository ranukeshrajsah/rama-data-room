---
id: cg-008
title: "Textures, Materials, and Surface Detail"
domain: computer_graphics
subdomain: texturing
abstract: "Texture mapping theory and practice: UV parameterization, texture filtering (bilinear, trilinear, anisotropic), mipmapping and LOD chains, texture compression formats, procedural texturing, normal maps and surface detail techniques, physically based material pipelines, and virtual texturing."
keywords: [texture mapping, UV unwrapping, mipmapping, anisotropic filtering, normal maps, texture compression, virtual texturing, PBR materials]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Akenine-Möller RTR", "Wynn — texture compression surveys", "NVIDIA texture tools docs", "ARM ASTC spec", "xatlas paper (Young 2019)"]
evidence_class: widely_accepted_practice
related: [cg-003, cg-007, cg-011]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/08_textures_materials.md
document_type: document
last_reviewed: 2026-11-25
---

# Textures, Materials, and Surface Detail

Textures add surface detail that geometry alone can't afford — color variation, roughness, normal perturbation — at a fraction of the cost of extra polygons. This treatise covers the mapping machinery, filtering theory, compression, and modern material pipelines.

## 1. Texture Mapping Fundamentals

A texture is an image; **texture mapping** assigns each surface point a coordinate (u,v) into that image. The map from surface to UV is the **parameterization** — obtained by unwrapping (treatise 03 covers algorithms: LSCM, ABF, xatlas chart packing).

Standard maps:
- **Diffuse/albedo**: base color.
- **Normal map**: RGB encodes perturbed surface normal (tangent-space); cheap surface detail — bumps, scratches, pores.
- **Roughness/metallic/specular maps**: per-pixel PBR parameters.
- **Height/displacement**: scalar elevation; displacement maps move real geometry at tessellation; parallax occlusion mapping fakes it in fragment shaders.
- **AO (ambient occlusion)**: baked occlusion darkening.
- **Emissive**: self-illumination.
- **Lightmaps**: precomputed global illumination baked into UV space (architectural visualization standard).

## 2. UV Unwrapping Practice

Seams are inevitable — UV islands are cut along seams, packed into [0,1]². Quality metrics: minimal stretch (area preservation), minimal angular distortion, low seam visibility, adequate texel density. Overlapping UVs (for tiling detail) require shader logic to pick the right map.

## 3. Texture Filtering — The Alias Problem

When a texture is minified (many texels per pixel), naive sampling aliases badly — moiré patterns, sparkle. The solution is a precomputed **mipmap chain**: the texture plus successively halved versions (each level ¼ the texels).

- **Trilinear filtering**: sample the two mip levels bracketing the pixel footprint, blend — smooth but can still alias at grazing angles.
- **Anisotropic filtering**: samples along the major axis of the projected footprint — up to 16× quality at oblique angles; standard on modern GPUs.
- **Footprint estimation**: computed from texture-space derivatives of (u,v) — hardware computes these automatically.

## 4. Texture Compression

Uncompressed RGBA8 = 4 bytes/texel — prohibitive at scale. Block compression formats encode 4×4 or 6×6 blocks:

- **BC/DXT (S3TC)**: desktop standard — BC1 (RGB, 4bpp), BC3 (RGBA, 8bpp), BC5/BC6H (normals, HDR).
- **ASTC**: mobile standard — variable block sizes (4×4 to 12×12), superior quality/bitrate trade-off, hardware support on modern mobile.
- **ETC2/EAC**: older mobile fallback.
- **Basis Universal**: transcodes to any backend format — the distribution standard for web/game engines (KTX2/BasisU).

Compression artifacts: blockiness, color bleeding at UV seams — artists must respect padding (dilate textures beyond UV island borders to prevent seam bleeding).

## 5. Procedural Texturing

Textures generated algorithmically rather than stored:

- **Noise functions**: Perlin, Simplex, Worley/cellular — layered octaves (fractional Brownian motion) produce clouds, marble, terrain.
- **Substance/Quixel**: node-based material authoring — bake to textures for runtime.
- **Shader-based**: compute color procedurally in the fragment shader (no texture memory); used for grids, patterns, triplanar mapping.
- **Triplanar mapping**: project textures along world-space X/Y/Z axes and blend by normal — eliminates UV seams for terrain/rocks/architecture.

## 6. Virtual Texturing

Textures too large for GPU memory are streamed in tiles on demand: the GPU maintains a page table of which tiles are resident; misses trigger async loads. Enabled by bindless texture arrays and sparse textures — used in open-world games (id Tech 5's MegaTexture pioneered it; modern engines use virtual texturing ubiquitously).

## 7. Material Pipelines

The PBR material model (treatise 07): base color, metallic, roughness, normal, AO, emissive — typically as texture sets. Standards: glTF's metallic-roughness workflow is the interchange format; USD MaterialX is the studio pipeline standard. Shaders combine these with lighting models; the shading graph (node-based) compiles to shader code.

## 8. Practical Issues

- **Texel density**: inconsistent UV scale causes blurry/pixelated patches — enforce uniform texel density.
- **Normal map encoding**: tangent vs. world/object space; OpenGL vs. DirectX green-channel convention (Y+ vs Y−) — a classic porting bug.
- **sRGB handling**: albedo textures are sRGB-encoded; shader math must linearize (hardware sRGB formats or manual conversion) — getting this wrong produces washed-out or too-dark results.
- **Streaming**: prioritize mip levels — always have low-res mips resident, stream high-res detail.

## 9. Filtering Mathematics

Texture filtering is a resampling problem: each pixel covers a footprint in texture space (a parallelogram, since the mapping surface→UV is locally affine). The correct filtered color is the average of texels over that footprint — computing it exactly is expensive, so GPUs approximate with mipmaps.

**Mipmap chain construction**: level k is level k−1 downsampled 2× in each dimension with a suitable filter — box filter for speed, Kaiser-windowed sinc (≈11-tap) for quality (used in `texconv`/`basisu`). Level count = ⌊log₂(max(w,h))⌋ + 1, plus a 1×1 "average" level. Memory overhead ≈ 4/3× the base level (geometric series).

**Trilinear filtering**: given footprint size ρ (max of the two axis derivatives), select mip level λ = log₂(ρ); sample the two bracketing integer levels bilinearly and blend by fraction. The hardware computes derivatives via `dFdx/dFdy` (quad derivatives) — which is why texture sampling inside non-uniform control flow (divergent branches) is undefined: derivatives are undefined where the quad is partial.

**Anisotropic filtering (up to 16×)**: at grazing angles the footprint is a long thin parallelogram — trilinear picks the mip for the *long* axis and blurs along the short one. Aniso filtering takes N samples along the major axis at the appropriate mip level, averaging them — restoring sharpness along the direction that matters. Cost: N× texture fetches; 16× is standard max.

**Footprint estimation failure modes**: displacement/normal mapping changes effective footprint; projected textures (triplanar) need per-axis derivatives; UI-scale texturing at extreme minification can pick too-low mips without `textureLod` bias control. `textureGrad`/`textureLod`/`textureBias` give explicit control.

## 10. Block Compression Formats in Detail

BC formats partition the image into 4×4 blocks, each storing endpoints + per-texel indices:

| Format | bpp | Content | Notes |
|---|---|---|---|
| BC1/DXT1 | 4 | RGB, 1-bit alpha | 16 colors/block via 2 endpoints + 4-bit indices... actually 2 endpoints (16-bit RGB565) + 2bpp indices |
| BC2/DXT3 | 8 | RGBA | explicit 4bpp alpha + BC1 color |
| BC3/DXT5 | 8 | RGBA | interpolated alpha (2×8-bit endpoints) + BC1 color — standard for normal/spec maps |
| BC4 | 4 | single channel | luminance/height |
| BC5 | 8 | two channels | tangent-space normals (XY in two channels) — preferred over BC3 for normals |
| BC6H | 8 | HDR RGB | half-float endpoints, for HDR environments |
| BC7 | 8 | RGBA high quality | 8 subsets, PCA-optimized endpoints — near-visually-lossless at 8bpp |

**ASTC** (mobile): variable block footprints 4×4 through 12×12 texels — same 128-bit block encodes different densities; 4×4 ≈ BC1 quality at higher bitrate, 8×8 ≈ BC7 territory at lower bitrate. Hardware decompression on all modern mobile GPUs.

**Artifact management**: block compression assumes spatial coherence — noise and sharp color transitions compress poorly. Art pipelines enforce rules: 4-pixel padding around UV islands (dilation), restrict hue shifts across blocks, author albedo in sRGB but compress roughness/metallic in linear (BC formats store raw values — encode appropriately). `texconv`/`compressonator` provide quality metrics (PSNR, SSIM) per texture.

## 11. Normal Mapping and Surface Detail

A normal map stores a perturbed normal per texel in **tangent space**: RGB → (x, y, z) where z is reconstructed as √(1−x²−y²) — only two channels strictly needed (BC5 exploits this). The tangent frame (T, B, N) per vertex or per-pixel (from UV derivatives via `ddx/ddy` of position and UV — the "bent normal"/cotangent frame) transforms tangent-space normals to world space:

```
n_world = T·n.x + B·n.y + N·n.z
```

**Limitations**: normal maps perturb shading but not the silhouette — a brick wall's bumpy surface still casts a flat outline. Techniques that address this:

- **Parallax occlusion mapping (POM)**: ray-march the height map in tangent space per pixel — fakes depth for steep angles; expensive, view-dependent artifacts.
- **Relief mapping / steep parallax with self-shadowing**: extends POM with shadowing.
- **Displacement tessellation**: move vertices along normals by height-map value — real silhouette change but needs tessellation factor near camera.
- **Signed distance field (SDF) texturing**: store distance instead of height — smoother silhouettes.
- **Nanite-style micro-geometry**: actual tiny triangles (treatise 04) — the current endpoint of this progression.

**Green channel convention**: OpenGL vs. DirectX disagree on whether +Y tangent points "up" in UV space — flipping the green channel is the classic porting fix; mismatched convention produces "inverted" bump lighting.

## 12. Virtual Texturing and Streaming

For open worlds, texture memory (8–16 GB) can't hold everything. **Virtual texturing** treats the texture as an addressable page table:

1. Each texture gets a page table mapping (u,v,mip) tiles → physical pages.
2. Fragment shader computes which page it needs; if not resident, a feedback buffer records the request (no stall — renders with fallback mip).
3. CPU/GPU async loads the tile from disk/streaming pool into a physical page; page table updated next frame.

Key design points: **feedback latency** (~1–3 frames) is hidden by always keeping a low-res mip resident as fallback; **tile size** balances granularity vs. table size (typically 128×128 or 256×256 texels); **eviction** is LRU-ish weighted by screen coverage. id Tech 5's MegaTexture (2010) pioneered it; modern implementations (Unreal's Virtual Texture, Unity's HDRP virtual texturing, Godot's) use sparse GPU textures (`VK_EXT_sparse_binding` / tiled resources) to commit pages on demand — the OS-level mechanism that makes "infinite" textures practical.

**Related: bindless texturing.** Instead of rebinding descriptors per draw, one giant descriptor array holds all textures; shaders index it by ID — eliminates per-draw state changes entirely, enabling millions of texture references without API overhead.

## 13. Exercises

1. **Mipmap math.** A 4096×4096 texture with a full mip chain: total memory? If only mip levels ≥ 4 (i.e., 256×256 and below) are resident, how much VRAM is saved and what visual artifact appears at close range?

2. **Anisotropic filtering.** A floor plane recedes to the horizon; at a grazing angle the texture footprint is 16:1. Explain why trilinear blurs and how 8× aniso restores sharpness — what does it sample?

3. **BC format choice.** You're compressing: (a) a character albedo, (b) a tangent-space normal map, (c) an HDR skybox. Pick the BC format for each and justify (hint: BC5 vs BC3 for normals; BC6H for HDR).

4. **UV padding.** A UV island occupies texels [10,20]×[10,20]. After BC1 compression, why must you dilate colors to [6,24]×[6,24]? What artifact appears without padding?

5. **Normal map reconstruction.** Given tangent-space normal (0.5, 0.5, z), compute z and the world-space normal assuming T=(1,0,0), B=(0,1,0), N=(0,0,1). Then flip the green channel and recompute — describe the visual difference.

6. **Virtual texturing latency.** A player turns a corner revealing a new building. Walk through the frames: what renders on frame 0, frame 1, frame 2? Why does the fallback mip prevent a hole?

## 14. Summary

Texture mapping decouples surface detail from geometry via UV parameterization; mipmapping + anisotropic filtering solve minification aliasing; block compression and virtual texturing manage memory; procedural generation and triplanar mapping handle unbounded/organic surfaces. Combined with PBR material models, this pipeline delivers photorealistic detail at real-time frame rates.

## 15. UV Parameterization: The Seam Problem in Depth

Every UV unwrap is a trade-off among three competing distortions: **stretch** (area scaling — a triangle covering 4× its texture area is magnified), **angle distortion** (texture-space angles ≠ surface angles, which skews normal maps and anisotropic highlights), and **seam placement** (where the parameterization cuts the surface). The mathematical tool is **conformal parameterization**: find a map $u: S \to \mathbb{R}^2$ that preserves angles (a generalized Cauchy–Riemann condition on the surface's conformal structure). Conformal maps preserve angles but not areas — circles become ellipses — which is exactly why normal-mapped detail looks correct (angles preserved) while texture density varies (areas distorted).

For production meshes, the practical approach is **chart-based atlasing**: partition the mesh into charts (coherent regions with low distortion), parameterize each chart, and pack them into the texture with minimal wasted space. The state of the art (xatlas, Blender's Smart UV Project) uses local parameterization + chart merging + a genetic/iterative packer. The seam cost is real: every chart boundary is a UV discontinuity, which means (a) the vertex must be duplicated for correct tangent computation, (b) mip filtering bleeds across the seam unless gutters are added, and (c) normal maps show a visible crease if the seam crosses a smooth region. This is why hard-surface artists hand-place seams along natural boundaries (panel lines, material changes) rather than accepting automatic cuts.

## 16. Worked Example: Mipmap Level Selection

Given a texture of size $1024 \times 1024$ mapped onto a triangle that projects to $64 \times 64$ pixels on screen, the mip level is $\log_2(1024/64) = 4$. The GPU selects level 4, which is $64 \times 64$ texels — approximately 1:1 texel:pixel ratio, minimizing both aliasing (magnification) and blur (minification). If the triangle is viewed at grazing angle, its screen-space footprint is anisotropic: $64$ pixels wide but only $8$ pixels tall. Isotropic mip selection uses the *minimum* footprint dimension (the $8$), picking level $\log_2(1024/8) = 7$ — a $8 \times 8$ texture stretched across $64 \times 8$ pixels, which is blurry. **Anisotropic filtering** instead samples the mip level appropriate for each axis and blends, recovering sharpness along the long axis at the cost of up to $N$ texture fetches (typically 2–16× the base cost).

The math: for a 2D footprint with principal axes $u$ and $v$ in texture space, the correct sampling is an integral over an ellipse. Anisotropic filtering approximates this by taking $\max(u, v)$ for mip selection and then sampling along the minor axis with $N$ taps. The $N$-tap cost is why anisotropy is a quality knob — 16× AF is visibly sharper on floors and walls viewed at grazing angles but costs real bandwidth.

## 17. Procedural Texturing: Evaluation vs. Lookup

Procedural textures generate texel values by evaluating a function $f(u, v)$ at sample time rather than storing them. The advantage is infinite resolution — zoom in forever, never blur. The cost is evaluation time per sample and the difficulty of matching a painted-art style. Three families dominate:

- **Noise-based**: Perlin/Simplex noise, fBm (fractal Brownian motion — octaves of noise at increasing frequency and decreasing amplitude), Worley/Voronoi for cellular patterns. These generate natural surfaces (clouds, terrain, marble) but struggle with sharp features.
- **Rule-based**: L-systems for plants, shape grammars for architecture, reaction-diffusion for organic patterns. These produce structured, recognizable outputs but require domain-specific authoring.
- **Neural**: GAN-generated textures, or neural fields evaluated per-texel. These match arbitrary styles but add inference cost and can produce inconsistent tiling.

The hybrid that dominates production: bake procedural textures to bitmaps at load time, then use the normal texture pipeline. This gets procedural flexibility with zero runtime cost — the "procedural" part happens once on the CPU or in a tool, not per-frame on the GPU.

## 18. Exercises (Additional)

7. **Seam cost analysis.** A character mesh is unwrapped into 8 charts. Count the UV seams (chart boundaries) and estimate the total seam length as a fraction of mesh edge length. For each seam, identify whether it crosses a region of high curvature (where normal-map artifacts are most visible) and propose a re-cut that minimizes visible seams.

8. **Anisotropic filtering cost.** A scene has 50 surfaces viewed at grazing angle, each sampling a $2048 \times 2048$ texture with 16× anisotropic filtering. Estimate the texture bandwidth: 50 surfaces × 16 taps × 4 bytes/texel × (pixels covered). Compare to 1× bilinear and explain when the quality difference justifies the cost.

## 19. Texture Streaming and Memory Management

Modern games stream textures rather than loading them all — a AAA title may reference terabytes of texture data but only a few GB fits in memory. The system is a **virtual texturing** pipeline (§12) plus a **streaming scheduler**: the GPU tracks which texture tiles are resident, the CPU prioritizes requests based on screen-space importance (visible tiles first, mip level by distance), and a background thread fetches from disk or network. The engineering challenges are latency (a tile needed *now* must arrive within a frame or two) and thrashing (too many simultaneous requests exceed bandwidth).

The standard solution is **mip-priority streaming**: always stream the coarsest mip first (small, fast, prevents holes), then refine to higher mips as bandwidth allows. This guarantees the texture is always *present* at some resolution, just blurry — the same trick mipmapping uses for minification, applied to memory management. Combined with texture compression (BC/ASTC), a $2048^2$ texture at mip 0 is ~5.6 MB compressed; mip 4 (128×128) is ~0.35 MB — small enough to stream in a single frame even on modest connections.

## 20. Material Authoring Workflow

A production PBR material is not a single texture but a *set* of maps sharing the same UV layout: base color (albedo), normal (tangent-space), roughness, metallic, ambient occlusion, height (optional), and emission (optional). The authoring tools (Substance Painter, Quixel Mixer, ArmorPaint) let artists paint these maps simultaneously, ensuring they stay aligned. The technical constraint is **channel packing**: GPUs prefer fewer texture fetches, so maps are often packed — e.g., roughness in R, metallic in G, AO in B of a single "ORM" texture — reducing 3 fetches to 1. This is why modern engines standardize on specific packing conventions (glTF's metallicRoughness, Unity's default ORM) rather than leaving it to each artist.

The validation loop closes the workflow: rendered previews are compared against reference photographs or artist-approved lookdev targets, and discrepancies are traced to either map content (wrong albedo, over-smooth normals) or pipeline settings (wrong color space, missing sRGB decode, incorrect normal-map tangent frame). The most common production bug is **color-space confusion**: base color maps are authored and sampled in sRGB (gamma-encoded), while data maps (normal, roughness, metallic) must be sampled as linear — treating a data map as sRGB washes out its contrast and subtly breaks shading.
