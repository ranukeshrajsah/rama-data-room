---
id: cg-013
title: "Procedural Generation, Scientific Visualization, and Image Synthesis"
domain: computer_graphics
subdomain: procedural_visualization
abstract: "Procedural content generation (noise, L-systems, grammars, wavefunction collapse), scientific and information visualization techniques, image synthesis and computational photography (HDR, light fields, neural rendering), and the convergence of graphics with simulation and ML."
keywords: [procedural generation, Perlin noise, L-systems, scientific visualization, information visualization, HDR imaging, light field, computational photography]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Perlin 1985 noise paper", "Lindenmayer 1968 L-systems", "Ware — Information Visualization", "Debevec HDR photography", "Levoy light field"]
evidence_class: widely_accepted_practice
related: [cg-003, cg-006, cg-012]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/13_procedural_viz_image_synthesis.md
document_type: document
last_reviewed: 2026-11-25
---

# Procedural Generation, Scientific Visualization, and Image Synthesis

This treatise covers the generative and analytic edges of graphics: creating content algorithmically, visualizing data, and synthesizing images through computational photography.

## 1. Procedural Generation

Content created by algorithms rather than stored assets — infinite variety, tiny storage, parametric control.

### 1.1 Noise functions

- **Perlin noise** (1985): gradient noise — smooth pseudo-random field via interpolated gradients on a lattice. Foundation of procedural terrain, clouds, textures.
- **Simplex noise**: Perlin's improvement — lower computational cost, fewer directional artifacts, better isotropy.
- **Worley/cellular noise**: distance to nearest feature point — cell patterns, veins, textures.
- **fBm (fractional Brownian motion)**: sum octaves of noise at decreasing amplitude/frequency — natural-looking complexity (terrain, clouds).
- **Domain warping**: distort noise coordinates with another noise field — breaks up repetitive patterns.

### 1.2 Grammar-based generation

- **L-systems** (Lindenmayer 1968): parallel string rewriting — plants, trees, fractals; production rules grow geometry.
- **Shape grammars**: recursive rules generate architecture, facades — Stiny's work.
- **WaveFunction Collapse**: constraint-solving tile placement — generates coherent dungeons, textures from examples (mxgmn's algorithm).

### 1.3 Procedural in games/film

- **World generation**: Minecraft terrain (Perlin-based), No Man's Sky (procedural planets), WaveFunction Collapse levels.
- **Texture/material synthesis**: Substance Designer — node-based procedural materials baked to textures.
- **Animation**: procedural locomotion, gait synthesis.

## 2. Scientific Visualization

Visual representation of scientific data — the oldest graphics application (NASA wind tunnels, weather maps).

### 2.1 Scalar fields

- **Contour lines/surfaces**: marching squares (2D) / marching cubes (3D) extract iso-surfaces.
- **Volume rendering**: ray casting through 3D data (CT scans, simulations) — transfer functions map scalar values to color/opacity.
- **Streamlines/streamsurfaces**: vector field visualization — particles advected through flow fields.
- **Glyphs**: arrows, tensors visualized as oriented glyphs.

### 2.2 Flow and time-varying data

- **LIC (line integral convolution)**: streaklines along flow — texture reveals flow direction.
- **Feature extraction**: critical points, vortices, shock waves — topology-based analysis.
- **Animation**: time-varying visualization — animation reveals dynamics static images can't.

### 2.3 Tools

ParaView, VisIt, VTK, Mayavi, Blender (grew into scientific viz); in-situ visualization processes data on supercomputers without writing to disk.

## 3. Information Visualization

Visual representation of abstract data (not spatial):

- **Charts**: scatter plots, heatmaps, treemaps, parallel coordinates — Bertin's visual variables (position, size, color, shape).
- **Networks**: force-directed layouts, graph drawing — node-link diagrams, adjacency matrices.
- **Hierarchies**: trees, radial layouts, icicle plots.
- **Interactive**: brushing, linking, zooming — direct manipulation.
- **Perception**: preattentive processing (color, size pop out); Cleveland & McGill's ranking of encodings — position most accurate.

## 4. Image Synthesis and Computational Photography

### 4.1 HDR imaging

Standard cameras capture limited dynamic range; HDR combines multiple exposures (Debevec's method) or uses sensor-level techniques. Tone mapping (treatise 11) displays HDR on LDR screens; HDR displays extend output range.

### 4.2 Light fields and computational photography

- **Light fields** (Levoy): 4D function of light rays — plenoptic cameras capture angular + spatial info; enables refocusing, synthetic aperture post-capture.
- **Computational photography**: software replaces optics — HDR+, portrait mode (depth from dual pixels/ML), night mode (multi-frame denoising), super-resolution — smartphone cameras are computational imaging devices.

### 4.3 Neural rendering

- **NeRF**: learned radiance field — photorealistic novel views (treatise 06).
- **Gaussian splatting**: explicit 3D Gaussians — real-time neural rendering, now dominant for capture→display.
- **Diffusion-based**: text-to-3D (DreamFusion, Score Distillation Sampling), image→3D generation — research frontier.
- **Image synthesis**: GANs/diffusion models generate images directly — Stable Diffusion, DALL-E; integrated into graphics pipelines for texture generation, concept art.

## 5. Convergence

Modern graphics pipelines blur boundaries: physics simulation feeds rendering; ML denoises path tracing; procedural generation uses learned models; scientific visualization uses GPU ray tracing. The field is converging on unified frameworks where simulation, rendering, and learning share the same computational substrate.

## 6. Procedural Noise: The Mathematics

Noise functions are the workhorse of procedural generation; understanding their construction explains their properties.

**Perlin noise** (1985) improved on value noise (which interpolates random lattice *values*) by interpolating random lattice *gradients*. For a point **p**, find the enclosing lattice cell, compute gradient vectors gᵢ at the 8 corners (from a permutation table), take dot products gᵢ·(p−cornerᵢ), then interpolate with a smoothstep fade function 6t⁵−15t⁴+10t³. Properties: C¹ continuous (no visible grid lines), but not C² — second derivatives are discontinuous at cell boundaries, causing visible "creases" in fBm sums at high octaves. Computational cost: 8 gradient lookups + trilinear interpolation per octave.

**Simplex noise** (Perlin 2001) addresses Perlin's weaknesses: uses a simplex (tetrahedron in 3D, triangle in 2D) lattice instead of cubic — only n+1 corners to evaluate instead of 2ⁿ (4 vs. 8 in 3D), ~30% faster, more isotropic (no axis-aligned bias). Still C¹, same crease issue.

**Cellular/Worley noise**: distance to nearest feature point in a jittered lattice — produces cell-like patterns (cracks, stones, scales). F1 (distance to nearest), F2 (second nearest), F2−F1 (edge detection — veins, cracks). No smoothness — piecewise linear distance, so it has sharp creases by design.

**fBm (fractional Brownian motion)**: sum octaves — noise(p) + 0.5·noise(2p) + 0.25·noise(4p) + … with lacunarity (frequency multiplier ~2) and persistence (amplitude multiplier ~0.5). Produces natural-looking multi-scale detail; the spectral slope controls roughness. Domain warping (distort p by another noise field before sampling) breaks up the characteristic "swirl" artifacts of pure fBm — essential for realistic clouds, marble, terrain.

**Hash-based noise**: modern implementations use integer hashing (xxHash, PCG) to generate gradients procedurally — no permutation table needed, GPU-friendly (each thread computes its own noise independently). This is how modern game engines implement Perlin/Simplex in shaders — pure ALU, no texture lookups.

## 7. WaveFunction Collapse and Constraint-Based Generation

**WaveFunction Collapse (WFC)** (Gumin 2016, popularized by mxgmn's implementation) generates coherent content by constraint propagation: each cell starts in superposition (all possible tiles), observations collapse cells to specific tiles, and adjacency rules propagate constraints — a cellular-automaton-like solver that produces dungeons, levels, textures that "look designed" from local rules alone. Complexity: NP-hard in general, but practical instances solve in milliseconds for typical sizes.

**Grammar-based methods** complement this: L-systems grow plants via parallel string rewriting (each symbol → production rule applied simultaneously per generation); shape grammars generate architecture recursively; both produce infinite variety from compact rules but require artist-tuned grammars — the "procedural look" is hard to hide for organic content, easier for geometric/architectural.

## 8. Scientific Visualization: Techniques in Depth

**Marching cubes** extracts iso-surfaces from scalar fields: each voxel cell's 8 corner values determine a case index (256 possibilities → 15 unique up to symmetry); a lookup table provides the triangle topology per case. Ambiguity cases (saddle configurations) require consistent resolution to avoid cracks. Marching tetrahedra decomposes each cube into 6 tets — simpler tables, more triangles.

**Volume rendering** casts rays through 3D scalar fields (CT/MRI/CFD data); each sample maps scalar value → color+opacity via a **transfer function** — the artist's tool for revealing structures (bone vs. soft tissue in CT). Front-to-back compositing with early termination; GPU implementations use 3D textures + ray casting in fragment shaders, now standard.

**Streamlines/LIC**: advection of particles through vector fields reveals flow structure; LIC convolves noise along streamlines — produces directional streak textures showing flow direction without cluttering with individual lines. Critical-point analysis (vortices, saddles, sources) extracts the topology of the flow — where interesting things happen.

**Glyphs**: tensor fields (stress, diffusion tensors in medical imaging) visualized as oriented ellipsoids/glyphs — superquadrics scaled by eigenvalues, oriented by eigenvectors — reveals anisotropy that scalar fields miss.

## 9. Information Visualization: Perception-Driven Design

Effective infovis exploits preattentive visual processing — features detected in <250 ms without focused attention: color hue, size, orientation, motion. Cleveland & McGill's empirical ranking of encoding accuracy: position on common scale > position on diverging scale > length > angle > area > volume > color saturation. This is why bar charts beat pie charts (angle is hard to judge) and scatter plots beat tables for correlation.

**Techniques**: treemaps (hierarchical part-of-whole via nested rectangles — area = value), parallel coordinates (multivariate data as polylines across axes — reveals clusters/correlations), force-directed graphs (spring-electrical layout — reveals community structure), Sankey diagrams (flow quantities between nodes — width = magnitude). Interaction (brushing, linking, zooming) is essential — static infovis is often unreadable without it.

**Color theory**: diverging colormaps (blue-white-red) for data with a meaningful center; sequential for ordered data; avoid rainbow colormaps (perceptually non-uniform — equal data steps don't produce equal perceived steps; viridis/cividis were designed to fix this).

## 10. Procedural Modeling and Geometry Synthesis

Procedural methods also generate *geometry*, not just textures — the goal is plausible structure from rules rather than scanned assets.

- **Space colonization** (Reyes-Ayala): grow a tree/graph by attracting nodes toward a point cloud — skeletons emerge from attraction/repulsion dynamics. Used for roads, rivers, vascular systems, and branching structures where L-systems' rigid grammar is too brittle.
- **Particle aggregation / physarum**: particles deposit trails; trails attract more particles — produces vein-like, root-like, slime-mold networks. Reaction-diffusion (Gray-Scott model: two chemicals reacting and diffusing on a grid) generates spots, stripes, coral, and animal coat patterns — Turing's 1952 morphogenesis equations made visual.
- **Constructive solid geometry (CSG)**: combine primitives via union/intersection/difference — the classical parametric modeling approach; still used for man-made objects (architecture, machines) where parts have crisp manufactured edges.
- **Dual contouring / feature-preserving reconstruction**: extract surfaces that preserve sharp features (edges, corners) where marching cubes smooths them — important for CAD-like procedural content.
- **Medial axis / skeleton-based growth**: compute the medial axis of a shape and grow geometry along it — tubes, muscles, and organic appendages.
- **Wavelet/turbulence-based terrain**: fractal Brownian motion heightfields with domain warping and thermal erosion simulation — the standard for mountains, islands, and alien terrain.

The recurring design problem is **art-directability**: pure procedural output has statistical regularity humans notice ("it looks generated"). Production pipelines therefore mix procedural generation with artist control — seeds, masks, break-up noise, and post-pass sculpting — rather than trusting the algorithm end-to-end.

**Evaluation of procedural systems** uses the same metrics as any generative model: coverage (does it span the intended space?), coherence (do outputs respect constraints?), diversity (are outputs meaningfully different?), and controllability (can a parameter predictably steer output?). For terrain specifically, hydrological realism (water flows downhill, rivers don't cross divides) is a common constraint check; for architecture, structural plausibility (load paths, wall connectivity) matters more than visual statistics.

## 11. Computational Photography: Capture and Reconstruction

Smartphone photography is largely a computational reconstruction problem: the sensor captures less than the final image contains, and software hallucinates the rest.

- **Multi-frame fusion**: burst capture aligns and merges 10–30 frames — averaging reduces read noise by √N, median rejects moving objects, and per-frame exposure bracketing extends dynamic range. This is how night mode and HDR+ work.
- **Super-resolution**: sub-pixel motion between burst frames provides effectively higher sampling density; reconstruction (back-projection or learned) recovers detail beyond the sensor's Nyquist limit.
- **Coded apertures / masks**: a patterned mask or phase mask encodes depth/defocus information into a single exposure; deconvolution recovers focus post-capture — the principle behind light-field and plenoptic cameras.
- **Light-field mathematics**: the plenoptic function L(x, y, θ, φ, λ, t) parameterizes rays by position, angle, wavelength, and time. A 4D slice (x, y, θ, φ) at fixed λ,t — the light field — permits synthetic refocus, viewpoint shift, and aperture control after capture; Levoy & Hanrahan's 1996 light-field camera and Ng's plenoptic camera made this practical.
- **Event cameras**: asynchronous per-pixel brightness-change sensors with microsecond latency and no motion blur — used for high-speed robotics and HDR scenes; still niche but growing in vision research.
- **Polarization imaging**: sensors with pixel-level polarizers recover surface normals and remove specular reflections — used in computational photography and machine vision.

**Neural reconstruction** has subsumed much of this: learned multi-frame merging (e.g., learned burst denoising and HDR reconstruction in shipping phones) outperforms classical pipelines — the camera pipeline is now an ML system with classical optics at the front end.

## 12. Generative Models for Image and Scene Synthesis

**GANs** (generative adversarial networks): a generator network produces images from noise; a discriminator learns to distinguish real from generated — the minimax game `min_G max_D E[log D(x)] + E[log(1 − D(G(z)))]`. GANs enabled early image synthesis (faces, artwork style transfer) but suffer mode collapse and training instability.

**Diffusion models** displaced GANs for image synthesis: learn to reverse a gradual noising process — train a network to predict the noise added at each step, then generate by denoising random noise over ~20–50 steps (DDPM, and faster samplers like DDIM/DPM-Solver that skip steps). Conditioning on text (CLIP embeddings, cross-attention) produces text-to-image systems (Stable Diffusion, DALL·E 2). In graphics pipelines they generate textures, concept art, and sprite variations — and serve as priors inside 3D generation.

**Score Distillation Sampling (SDS)** bridges 2D diffusion priors and 3D: optimize a 3D representation (NeRF or Gaussian splats) so its rendered views "look like" samples from a text-conditioned diffusion model — DreamFusion (2022) demonstrated text-to-3D without 3D training data. Follow-ups (Magic3D, ProlificDreamer) improve fidelity and resolution. The artifacts (over-saturation, baked-in lighting) trace to the mismatch between SDS's distribution-matching objective and true multi-view consistency.

**Feed-forward 3D generation** is the current direction: models like TRELLIS and Direct3D-style architectures generate 3D assets (meshes, Gaussian splats, or structured latents) in a single forward pass rather than per-scene optimization — seconds instead of hours, enabling interactive content creation.

## 13. Visualization Evaluation, Uncertainty, and Ethics

**Evaluation methodology.** Visualization research evaluates designs through controlled user studies (task accuracy, time, preference), heuristic evaluation (expert review against established principles), and case studies of deployed systems. The visualization pipeline model — data → filter → map (visual encoding) → render — makes each stage a separate design decision with its own failure modes: filtering can hide outliers, mapping can exploit or abuse preattentive channels, rendering can mislead through aggregation or sampling.

**Uncertainty visualization.** Scientific data is almost always uncertain — measurement error, model spread, missing values. Techniques: error bars/hedgehogs for scalar uncertainty, spaghetti plots and ensemble contours for ensemble forecasts (weather prediction being the canonical case), opacity and texture for probability fields, and hypothetical outcome plots for decision-making under uncertainty. The design tension: showing uncertainty honestly can overwhelm viewers; hiding it implies false confidence.

**Ethical pitfalls.** Infovis can mislead through: truncated axes, dual-axis charts implying correlation, cherry-picked time windows, rainbow colormaps distorting magnitudes, and map projections (Mercator exaggerates polar regions ~40,000× area at poles vs. equator). Ethical visualization requires showing baselines, stating sources and methods, avoiding decorative distortion, and labeling uncertainty — the same honesty standards as data journalism.

**Accessibility.** Color vision deficiency affects ~8% of males — diverging blue-red maps are relatively safe, red-green is not; provide redundant encodings (shape, texture, direct labels). Screen readers need tabular alternatives to charts; interactive visualizations need keyboard navigation. These are now baseline requirements in many jurisdictions and venues.

**Reproducibility.** A visualization is only as trustworthy as its data lineage — scripts that generate figures should be versioned alongside the data, with seeds, parameters, and colormap choices recorded. Tools like Vega-Lite, ggplot2, and Observable treat the figure as code precisely for this reason; a static PNG without its generating script is an unverifiable claim that cannot be audited or corrected later.

## 14. Further Reading

- Perlin — *An Image Synthesizer* (SIGGRAPH 1985) and *Noise Hardware* — the foundational noise papers; Perlin's course notes cover fBm and turbulence thoroughly.
- Prusinkiewicz & Lindenmayer — *The Algorithmic Beauty of Plants* — the definitive L-system text.
- Gumin — WaveFunction Collapse (mxgmn.github.io) — original algorithm description and interactive demos.
- Hansen & Johnson — *The Visualization Handbook* and IEEE VIS/VAST proceedings — scientific and information visualization research.
- Ware — *Information Visualization: Perception for Design* — perception-driven infovis design.
- Levoy & Hanrahan — *Light Field Rendering* (SIGGRAPH 1996); Ng — plenoptic camera papers — light-field foundations.
- Debevec & Malik — *Recovering High Dynamic Range Radiance Maps* (SIGGRAPH 1997) — HDR imaging.
- Mildenhall et al. — *NeRF* (ECCV 2020); Kerbl et al. — *3D Gaussian Splatting* (SIGGRAPH 2023) — neural rendering.
- Turing — *The Chemical Basis of Morphogenesis* (1952) — reaction-diffusion origins.
- Card, Mackinlay, Shneiderman — *Readings in Information Visualization* — infovis classics.

## 15. Exercises

1. **Perlin noise continuity.** Why does Perlin noise look smooth while value noise shows grid artifacts? What property of gradient interpolation causes this?

2. **fBm parameters.** For terrain generation, what happens if persistence (amplitude decay) is too high (0.9 vs. 0.5)? What visual difference results?

3. **WFC constraint.** A dungeon generator uses WFC with wall/floor/door tiles. Explain why the output has coherent rooms rather than random noise — what does the constraint propagation enforce?

4. **Transfer function design.** A CT scan has bone (high density), soft tissue (medium), air (low). Design a transfer function (color+opacity vs. density) that makes bones white-opaque, tissue semi-transparent red, air invisible.

5. **Infovis encoding.** You're visualizing 10,000 data points with 4 variables (x, y, category, value). Compare scatter plot colored by category vs. parallel coordinates — which reveals what better?

6. **Colormap choice.** A scientist plots temperature anomaly (−5 to +5 °C). Why is a diverging colormap better than sequential here? What goes wrong with rainbow?

## 16. Summary

Procedural generation creates infinite content from compact rules (noise, grammars, constraint solvers). Scientific visualization renders physical data; information visualization renders abstract data — both exploit human perceptual systems. Image synthesis — HDR, light fields, computational photography, neural rendering — pushes beyond traditional capture. The convergence of these areas with simulation and ML defines the current frontier of computer graphics.
