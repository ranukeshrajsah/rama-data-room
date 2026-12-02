---
id: cg-002
title: "2D Graphics: Rasterization, Vector Graphics, and Compositing"
domain: computer_graphics
subdomain: 2d_graphics
abstract: "The foundations of 2D rendering: scanline rasterization, anti-aliasing techniques, geometric primitives, vector graphics formats (SVG), the 2D rendering model shared by HTML Canvas and PDF, compositing and Porter-Duff operators, text rendering, and the relationship between 2D and 3D pipelines."
keywords: [rasterization, anti-aliasing, vector graphics, SVG, compositing, Porter-Duff, scanline, 2D canvas]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Porter & Duff 1984 compositing paper", "SVG 2.0 specification (W3C)", "PDF 32000 specification (ISO 32000)", "Hughes et al. CG:PP", "Cairo/Skia documentation"]
evidence_class: officially_specified
related: [cg-001, cg-004, cg-008]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/02_2d_graphics_rasterization.md
document_type: document
last_reviewed: 2026-11-25
---

# 2D Graphics: Rasterization, Vector Graphics, and Compositing

2D graphics is the oldest layer of computer graphics and remains the dominant mode of human-computer interface. It splits into two families: **raster** (pixel-based) rendering, where geometry is drawn into a frame buffer; and **vector** (resolution-independent) graphics, where shapes are stored as mathematical descriptions and rendered on demand.

## 1. The 2D Rasterization Pipeline

A 2D rasterizer takes paths (lines, curves, polygons) and a paint (color, gradient, image) and produces pixels. The classic pipeline:

1. **Path construction**: move/line/curve commands build a path.
2. **Fill/stroke determination**: nonzero winding rule or even-odd rule decides interior for self-intersecting paths. The even-odd rule counts crossings; nonzero counts signed crossings — they differ on paths like figure-eights.
3. **Scanline conversion**: intersect each path edge with each scanline, sort intersection x-coordinates, fill spans between pairs. This is the historical CPU algorithm; GPUs rasterize triangles instead (see 04).
4. **Anti-aliasing**: without it, edges produce jagged "staircase" pixels (aliasing). Techniques:
   - **Supersampling**: render at N× resolution, downsample — simple but memory/compute heavy.
   - **Analytic area coverage**: compute exact fractional coverage of each pixel by the primitive — what modern GPU AA approximates.
   - **Signed distance fields**: evaluate distance to edge per pixel for smooth coverage.
   - **MSAA** (multi-sample anti-aliasing): sample depth/stencil at multiple subpixel positions but shade once — the GPU standard for forward rendering.
   - **FXAA/TAA**: post-process edge smoothing / temporal accumulation — cheap but can blur detail or ghost on motion.

## 2. Geometric Primitives

- **Lines**: Bresenham's algorithm steps integer pixels along the dominant axis, error-term decides perpendicular step — the canonical example of incremental evaluation.
- **Polygons**: convex polygons scanline-fill trivially; concave polygons need the winding rules above or triangulation.
- **Curves**: Bézier and B-spline paths (see treatise 01) are the universal curve representation; stroked curves are typically converted to filled outlines ("stroking" produces a parallel-offset polygon, complicated by joins/miter limits and caps).
- **Arcs/ellipses**: conics — exact rational quadratic representation.

## 3. Vector Graphics

Vector formats describe geometry, not pixels:

- **SVG (Scalable Vector Graphics, W3C)**: XML-based scene graph — paths, shapes, text, gradients, filters, embedded raster images. Supports scripting and animation (SMIL, CSS). Rendering is resolution-independent until rasterized for display. Widely used for icons, logos, diagrams, maps.
- **PDF**: a superset of PostScript-like imaging — vector paths plus fonts, images, transparency, 3D (PDF 1.7+ supports some 3D). Printing pipeline standard.
- **Fonts**: glyphs are themselves vector outlines (TrueType quadratic Béziers; OpenType/CFF cubic). Text rendering = font rasterization with hinting (instructions that adjust outlines at small pixel sizes) and subpixel positioning.

Vector graphics enable infinite zoom without quality loss, tiny file sizes for line art, and easy editing; they lose on photographic content and on scenes with millions of primitives (no level-of-detail equivalent exists natively).

## 4. The 2D Rendering Model

HTML Canvas, PDF, PostScript, Cairo, and Skia share a stateful immediate-mode model:

- A **state stack** holds transform, clip region, fill/stroke style, line width, font.
- Drawing commands append geometry in current user space, transformed to device space.
- **Clipping** restricts output to a path or rectangle — fundamental for UI.
- **Transforms** compose affine matrices (translate/scale/rotate/skew) — same math as 3D but 2D.
- **Compositing** (below) determines how new paint merges with existing pixels.

## 5. Compositing and Alpha

Every pixel may carry an alpha channel α∈[0,1]. Porter and Duff (1984) formalized compositing as operations on the premultiplied color and alpha of source (S) over destination (D):

- **Source-over**: the default; α_out = α_s + α_d(1−α_s); result is the intuitive "layer on top" behavior.
- **Destination-over, source-in, destination-in, source-out, destination-out, source-atop, destination-atop, xor, plus (additive), multiply** — the full operator algebra. "Multiply" and "screen" implement the classic Photoshop blend modes (W3C Compositing spec defines the extended set).

Correct handling requires **premultiplied alpha** internally to avoid color bleeding at semi-transparent edges — a classic source of dark halos in rendered output.

## 6. Gradients, Patterns, and Effects

- **Linear/radial/conic gradients**: interpolate colors along a parameter; stops define the ramp.
- **Tiling patterns**: repeat an image or vector tile.
- **Filters**: Gaussian blur, drop shadows, color matrices — SVG filter primitives and CSS `filter` effects map onto convolution/point operations on the raster.
- **Blend modes**: per-pixel color formulas (multiply, screen, overlay, soft-light…) applied in compositing.

## 7. Text Rendering

Text rendering is a 2D subfield of its own: font shaping (ligatures, kerning, bidirectional text, complex scripts via HarfBuzz), rasterization with hinting, subpixel (LCD) antialiasing that exploits RGB stripe geometry for effective 3× horizontal resolution, and GPU-accelerated paths (signed distance field fonts for scalable UI text).

## 8. Relationship to 3D

2D is the projection of 3D: every 2D canvas operation has an analog in the 3D pipeline (quads → triangles, affine transforms → homogeneous transforms, source-over → alpha blending in the fragment shader). Modern UI toolkits increasingly render via GPU-accelerated 2D (Skia Graphite, Direct2D/DirectWrite on Windows), blurring the boundary — but the mathematical foundations are identical.

## 9. Practical Notes

- **HiDPI/DPR**: device pixel ratio scaling — render at integer multiples of CSS pixels to avoid blurry text.
- **Color management**: sRGB vs. display P3 vs. linear-light working space; colors must be converted correctly through the pipeline or gradients look wrong (see treatise 12 on image synthesis).
- **Security**: SVG can carry scripts; sanitization is required before embedding untrusted vector content (relevant to treatise 34/08 on application security).

## 10. Worked Example: The Porter–Duff Algebra

Porter and Duff's 1984 paper "Compositing Digital Images" treated each pixel as a pair (C, α) and derived the full set of binary operators from four conceptual "shape" and "color" components. Understanding source-over concretely makes the rest of the algebra transparent.

**Setup.** Represent a semi-transparent source pixel as premultiplied color C_s with coverage α_s, and destination as (C_d, α_d). "Premultiplied" means C already includes the α factor: a 50%-transparent pure red has C_s = (0.5, 0, 0), α_s = 0.5. This convention is what makes compositing formulas linear and cheap.

**Source-over derivation.** Imagine the source as a sheet of glass painted C_s held above the destination. The observed color is a convex combination weighted by coverage: where the source is opaque (α_s = 1) we see pure source; where it is fully transparent (α_s = 0) we see pure destination; in between we see a blend. The resulting coverage is the probability that *either* layer covers the pixel:

```
α_out = α_s + α_d·(1 − α_s)
C_out = C_s + C_d·(1 − α_s)
```

The second equation already assumes premultiplied colors — no division by α_out is needed, which is the entire reason engines store render targets in premultiplied form. Sanity checks: α_s = 1 gives α_out = 1, C_out = C_s (source wins); α_s = 0 gives the destination unchanged; α_s = α_d = 0.5 gives α_out = 0.75 — two half-transparent layers do not sum to opaque, which surprises many beginners.

**The full operator table** follows by choosing which of four quantities to keep: source color only where it is opaque ("source" semantics), destination only where destination is opaque, or the intersection/union of coverages. The commonly used operators and their α_out are:

| Operator      | α_out                          | Visual effect                          |
|---------------|--------------------------------|----------------------------------------|
| source-over   | α_s + α_d(1−α_s)               | layer on top (default)                 |
| destination-over | α_d + α_s(1−α_d)             | layer behind                          |
| source-in     | α_s·α_d                        | source clipped to destination shape    |
| destination-in| α_s·α_d                        | destination clipped to source shape    |
| source-out    | α_s·(1−α_d)                    | source minus destination overlap       |
| xor           | α_s(1−α_d) + α_d(1−α_s)         | non-overlapping union                  |
| plus          | min(1, α_s + α_d)              | additive glow (lighten)                |

The "in/out/atop" family implements masking: `source-in` is how a canvas `clip()` + draw behaves, and `destination-in` is how erasers and stencil buffers work in GPU pipelines — the same algebra reappears as stencil test + blend state in OpenGL/Vulkan.

## 11. Scanline Fill: A Concrete Walkthrough

Take the polygon with vertices (2,1), (8,1), (8,7), (4,9), (2,7) in pixel coordinates and fill it on an 8×10 grid using the even-odd rule. For each scanline y, compute intersections with non-horizontal edges:

- y = 2: edges (2,1)→(8,1) is horizontal (ignored); (2,1)→(2,7) at x=2; (8,1)→(8,7) at x=8; (8,7)→(4,9) not yet; (4,9)→(2,7) not yet. Intersections: {2, 8} → fill x = 2..7.
- y = 5: left edge x=2, right edge x=8 (the top vertex hasn't been reached). Fill x = 2..7.
- y = 8: left edge x=2 still (edge (4,9)→(2,7) gives x = 2 + (8−y)/(9−7)·(4−2)... solving param: at y=8, t = (8−7)/(9−7) = 0.5 → x = 4 − 0.5·2 = 3). Right edge (8,7)→(4,9): t = 0.5 → x = 6. Intersections {3, 6} → fill x = 3..5.

Two classic edge cases this exposes:

1. **Vertex-on-scanline rule**: a vertex shared by two edges must be counted once, not twice. Standard fix: count an edge only if it crosses the scanline with consistent half-open convention (e.g., include the lower endpoint, exclude the upper). Without it, fill leaks or pinches at vertices.
2. **Horizontal edges** are skipped entirely — they produce infinitely many intersections and are handled implicitly by the span fill.

Nonzero vs. even-odd diverge exactly here: for a figure-eight (two lobes wound in opposite directions), even-odd fills both lobes (two crossings → even → wait: crossings at lobe boundaries give parity toggles that *unfill* the overlap differently), while nonzero keeps the winding-sign information and fills according to net winding number. The nonzero rule is what PDF/SVG use by default (`fill-rule: nonzero`), which is why SVG paths with reversed subpaths can punch holes.

## 12. Anti-Aliasing: Why Edges Staircase, and the Coverage Solution

A mathematically ideal line has zero width; a pixel is a square sample. Point-sampling a binary "inside/outside" test at pixel centers produces the staircase: pixels whose centers fall inside are on, others off. The fix is to estimate **coverage** — the fraction of the pixel area inside the primitive — and blend `C_out = coverage·C_fg + (1−coverage)·C_bg`.

Exact analytic coverage is computable for triangles (clipped polygon area / pixel area) but expensive; GPUs instead use **MSAA**: rasterize depth/stencil at, say, 4× or 8× subpixel positions, shade once per pixel, then average the sub-sample coverage masks. This gives geometrically correct edge AA without shading cost, but does *not* help with alpha-tested textures (foliage edges still alias — hence alpha-to-coverage, which converts alpha into extra samples).

Post-process AA (FXAA, SMAA) detects edge contrast in the color buffer and blurs along it — cheap, resolution-independent, but cannot recover detail lost to aliasing and smears specular highlights. Temporal AA (TAA) accumulates jittered samples across frames with a history buffer and neighborhood clamping (à la *Killzone Shadow Fall*'s implementation) — the current console/PC standard, trading ghosting artifacts on disocclusion for near-supersampled quality at 1× shading cost.

## 13. Text and Font Rasterization Deep Dive

A font file stores glyph outlines in font units (em square, typically 1000 or 2048 units). Rendering at size s pixels means scaling by s/em, then:

- **Hinting**: TrueType embeds instructions (or uses auto-hinters like `ttfautohint`) that nudge control points onto pixel grid lines at small sizes — critical at ≤16 px where unhinted outlines look blurry. Modern pipelines increasingly drop hinting in favor of supersampling and subpixel positioning.
- **Subpixel (LCD) rendering**: RGB stripe displays offer ~3× horizontal resolution; rendering glyph edges at 1/3-pixel offsets and filtering through the stripe pattern (ClearType's approach) sharpens text dramatically. It assumes a specific subpixel order and breaks under rotation or non-standard panels.
- **SDF text**: glyphs rasterized once into a signed distance field texture; the fragment shader evaluates `smoothstep` on the distance for resolution-independent sharp text at any scale — used by ImGui/PlayCanvas-style UI and map labels.
- **Shaping**: before rasterization, HarfBuzz performs Unicode shaping — ligatures (fi), kerning pairs, complex-script reordering (Arabic, Indic), and emoji ZWJ sequences — producing positioned glyph IDs. Skipping shaping is the #1 cause of "text looks wrong" bugs in custom renderers.

## 14. Practical Performance Considerations

2D rendering is deceptively expensive at scale. A few engineering realities:

**Batching and state changes.** Every canvas `fillStyle`/`strokeStyle`/transform change can force the rasterizer to flush pending geometry. Real engines (Skia, Cairo, Direct2D) batch by recording display lists and sorting draws by paint to minimize state switches — the same reason UI frameworks virtualize long lists.

**Path complexity.** A path with 100,000 segments is expensive to flatten, clip, and fill. Renderers apply curve flattening tolerance adaptively: a quadratic Bézier is subdivided until the control polygon deviates from the curve by less than ~0.25 px; tighter tolerance buys smoothness at segment-count cost. Similarly, huge coordinates can overflow fixed-point rasterizers — implementations clip to a guard band before scan conversion.

**Clipping cost.** Clip regions in software renderers are typically restricted to rectangles or simple paths; complex clips get approximated or rendered to a mask. On GPU-accelerated 2D, clipping becomes a stencil or scissor operation — nearly free for rects, costly for arbitrary paths.

**Color spaces.** The single most common "colors look wrong" bug is mixing color spaces: an sRGB gradient interpolated in linear space produces different (usually more correct, sometimes surprising) midpoints than interpolation in sRGB-encoded space. W3C specs now default gradients to interpolate in sRGB unless `color-interpolation-filters: linearRGB` is set for filters — a subtle spec detail that changed rendering behavior across browsers.

**Glyph caching.** Text dominates many 2D workloads. Renderers cache rasterized glyphs in texture atlases keyed by (font, size, subpixel offset); cache misses trigger expensive rasterization. Atlas eviction policy (LRU vs. per-font quotas) measurably affects scroll performance in text-heavy UIs.

### 14.1 Design Trade-offs Summary

Choosing a 2D strategy reduces to matching representation to content: raster for photos and already-flattened UI; vector for icons, logos, and print-bound documents; immediate-mode canvas for dynamic dashboards; retained-mode scene graphs (SVG DOM, PDF content streams) for editable documents. The compositing algebra of §10 is universal across all of them — every 2D API ultimately reduces drawing to "coverage × source over destination," which is why a bug in alpha handling looks identical whether it appears in a browser, a PDF viewer, or a game UI.

### 14.2 SVG Security: Scripts, External References, and Decompression

Because SVG is XML with a scripting model, treating it as "just an image" is a vulnerability class. An SVG can contain `<script>` elements, event handlers (`onload`, `onclick`), CSS that references external URLs, `<image>` tags pointing at arbitrary `href`s (enabling tracking pixels and internal-network requests — SSRF via image fetch), and `<use>`/`<foreignObject>` indirection. Browsers mitigate this differently: `<img src="x.svg">` renders in secure static mode (scripts disabled, external resources often blocked), while inline `<svg>` in HTML is fully live DOM. Any pipeline that accepts user-supplied SVG must sanitize — strip scripts, event attributes, and external references — or serve it with `Content-Security-Policy: script-src 'none'` and as a separate origin. Relatedly, vector formats are vulnerable to **decompression bombs**: a tiny SVG of nested `<use>` elements or a PDF with extreme path counts can expand to gigabytes of geometry at render time, exhausting memory — renderers impose element-count and recursion-depth limits for exactly this reason.

## 15. Exercises

1. **Porter-Duff computation.** Source pixel: C_s = (0.8, 0.2, 0.0), α_s = 0.5 (premultiplied). Destination: C_d = (0.0, 0.4, 0.8), α_d = 1.0. Compute (C_out, α_out) for `source-over`, `source-in`, and `xor`.

2. **Winding rules.** Sketch a five-pointed star polygon (self-intersecting pentagram). Under even-odd fill, which regions are filled? Under nonzero with consistent CCW winding? Explain why SVG's default `nonzero` produces the "pentagram with filled center" look.

3. **Coverage blending.** A black triangle covers 30% of a white pixel. What gray value results? If instead the triangle is red with premultiplied color (0.3, 0, 0) and α = 0.3 over a white destination, compute the output color — and explain why storing *unpremultiplied* (0.3,0,0) with α=0.3 would give a different (wrong-looking) result.

4. **Scanline edge cases.** For the polygon in §11, recompute the fill at scanline y = 7 and y = 9, applying the half-open vertex rule. At which scanline does the "pinch" occur and how does the rule resolve it?

5. **Comparative AA.** A 1-pixel diagonal line is rendered three ways: point sampling, 4× MSAA, and FXAA post-process. Describe the pixel outputs qualitatively and identify which preserves sharpness under camera motion.

## 16. Summary

2D graphics combines simple geometry with a rich compositing algebra. Its concepts — coverage, anti-aliasing, alpha, transforms — recur throughout 3D rendering; its formats (SVG, PDF, fonts) dominate documents, icons, and interfaces.

## 17. Antialiasing as a Convolution Problem

The staircase artifacts of point sampling have a precise signal-processing characterization. The ideal operation is: take the continuous-coverage image (the shape's indicator function integrated over each pixel footprint) and sample it. For a pixel of width $w$ at position $x$, the coverage value is

$$C(x) = \int_{x}^{x+w} \mathbf{1}_{S}(t)\,dt$$

where $\mathbf{1}_{S}$ is 1 inside the shape and 0 outside. Point sampling approximates this integral by $\mathbf{1}_{S}(x)$ — a single sample. The general anti-aliasing strategy replaces the box integration kernel with a wider **reconstruction filter** $k$: the pixel value becomes

$$I(x) = \int k(x - t)\, f(t)\, dt$$

where $f$ is the (already rasterized) point-sampled image. The **box filter** (kernel width = 1 pixel) is what supersampling approximates: $n \times n$ sub-samples estimate the same integral with error $O(1/\sqrt{n})$ in variance for random sampling, or $O(1/n)$ deterministic convergence for jittered/grid sampling on smooth edges. The **tent filter** (triangle kernel, width 2 pixels) trades a slight blur for fewer ringing artifacts and is what most GPU "smooth" filters approximate. Wider filters (Gaussian, Lanczos) approach the **Nyquist** limit: they remove aliasing but attenuate genuine detail, which is why UI text is rendered with hinting that deliberately violates band-limiting to keep strokes aligned to the pixel grid.

A useful worked comparison: a 1-pixel-wide diagonal line rendered at 45°. Point sampling produces a staircase whose coverage error per pixel is up to 100%. 4× MSAA gives each covered sample equal weight, so a pixel crossed by the line gets values in {0, 0.25, 0.5, 0.75, 1} — the correct coverage up to quantization. Post-process FXAA instead blurs already-aliased edges, which preserves luminance contrast but cannot recover the sub-pixel geometry; it is cheap and works on any input but softens sharp features permanently.

## 18. Affine Transforms: Composition, Inversion, and Numeric Stability

Every 2D API — Canvas `setTransform`, SVG `transform`, PDF `cm` — implements the same $3 \times 3$ homogeneous affine matrix. Understanding composition order prevents a whole class of bugs: `translate(10, 0) rotate(90°)` applied to a point $p$ computes $T \cdot R \cdot p$ — the rotation happens *first* in object space, then the translation, because column-vector convention multiplies right-to-left. Switching to row-vector convention flips the reading order; APIs differ in which they document, which is why nested SVG `<g transform>` attributes compose *outermost-last* in document order.

Inversion is where subtlety lives. For matrix $M = \begin{pmatrix} a & c & e \\ b & d & f \\ 0 & 0 & 1 \end{pmatrix}$, the inverse is

$$M^{-1} = \frac{1}{ad-bc}\begin{pmatrix} d & -c & cf-de \\ -b & a & be-af \\ 0 & 0 & ad-bc \end{pmatrix}$$

The determinant $ad - bc$ is the signed area scale: when it approaches 0 the transform collapses the plane (a degenerate scale or shear), $M^{-1}$ blows up, and stroke widths and dash patterns become undefined. Production renderers clamp near-singular matrices rather than trusting the inverse. GPU implementations go further: transforms may be decomposed into translate/rotate/scale/shear components and re-composed to avoid accumulated floating-point error over deep nesting — a document with 200 nested `<g>` transforms can accumulate measurable drift in 32-bit float, which is why high-precision renderers (PDF consumers, CAD exports) prefer double precision for the *page* transform while keeping glyph coordinates in the font's own fixed-point space.

## 19. Glyph Rendering: Hinting, Subpixel Positioning, and Color Fonts

Vector outlines alone are insufficient for legible screen text, which is why font rasterizers maintain a second layer of instructions. **TrueType hinting** stores per-point movement instructions ("move this contour point to the pixel grid") executed by the rasterizer's bytecode interpreter; **FreeType's autohinter** derives equivalent instructions automatically when a font ships without them. Subpixel (ClearType-style) rendering samples coverage at 1/3-pixel horizontal offsets in LCD subpixels and uses the font's hinting to snap stems — effective on horizontal text but producing color fringes on rotated text, which is why browsers disable subpixel AA for transforms other than identity. **Color fonts** extend the model: OpenType-SVG embeds vector drawings, CBDT/CBLC and sbix embed bitmaps at fixed sizes, and COLRv0/COLRv1 store layered glyphs as compositing operations — COLRv1 gradients and transforms are evaluated by the same compositor as the rest of the document, which is why font rendering and 2D compositing are inseparable in modern engines.
