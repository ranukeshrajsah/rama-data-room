---
id: cg-001
title: "Foundations of Computer Graphics: Mathematics, Geometry, and the Transformation Pipeline"
domain: computer_graphics
subdomain: foundations
abstract: "A comprehensive treatment of the mathematical foundations of computer graphics: vectors, matrices, coordinate systems, homogeneous coordinates, affine/projective/perspective transformations, interpolation, curves and surfaces, quaternion rotations, and the end-to-end transformation pipeline from model space to screen space."
keywords: [linear algebra, homogeneous coordinates, transformation pipeline, perspective projection, quaternion, interpolation, barycentric coordinates]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-24
version: 0.1
sources: ["Pharr, Jakob, Humphreys — Physically Based Rendering (3rd ed.)", "Angel & Shreiner — Interactive Computer Graphics", "Hughes et al. — Computer Graphics: Principles and Practice", "Shoemake 1985 quaternion paper", "DeRose et al. 1998 rational curves"]
evidence_class: officially_specified
related: [cg-002, cg-004, cg-007]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/01_foundations_mathematics_pipeline.md
document_type: document
last_reviewed: 2026-11-24
---

# Foundations of Computer Graphics: Mathematics, Geometry, and the Transformation Pipeline

Computer graphics is, at its core, applied linear algebra plus a carefully engineered pipeline that maps abstract geometry into pixels on a display. This treatise develops the mathematical machinery every graphics system — from a 2D canvas API to a modern GPU renderer — rests upon.

## 1. Vectors, Matrices, and Coordinate Spaces

A point in 3D Euclidean space is denoted **p** = (x, y, z); a vector **v** represents direction and magnitude. The distinction matters: points are fixed positions, vectors are displacements. Algebraically they share representation but behave differently under transformation.

The dot product **a·b** = a_x b_x + a_y b_y + a_z b_z gives projection magnitude and is the workhorse for lighting (cosine of incidence angle), normals tests, and orthogonality checks. The cross product **a×b** produces a vector perpendicular to both, with magnitude equal to the parallelogram area; it defines surface normals, triangle winding order, and view-space "right/up/forward" axes. A normalized cross product gives a unit normal.

A 4×4 matrix generalizes 2D/3D transformations to include translation. Column-vector convention stores **M** **p** where points are column vectors; row-major vs. column-major storage affects memory layout but not mathematics. Graphics APIs (OpenGL, Direct3D, Vulkan) conventionally use column vectors with translation in the fourth column.

## 2. Homogeneous Coordinates

The fundamental trick enabling a single matrix type for all affine transforms: append a fourth coordinate w. A 3D point becomes (x, y, z, 1); a direction becomes (x, y, z, 0), so translation does not affect directions.

Perspective projection cannot be expressed as a 3×3 affine transform, but in homogeneous coordinates it is a simple 4×4 matrix. After multiplication, points have w ≠ 1; the perspective divide (x/w, y/w, z/w) recovers screen coordinates. This divide is what produces foreshortening: distant objects shrink because w encodes depth.

Homogeneous coordinates also represent points at infinity (w = 0), which matters for ray directions and projective geometry.

## 3. The Core Transformations

**Translation** T(t): shifts origin. **Scaling** S(s): multiplies components (non-uniform scaling allowed; negative scale mirrors). **Rotation** R(θ): preserves length and orientation; in 3D it acts about an axis.

Composition is matrix multiplication; order matters because matrix multiplication is non-commutative. The standard convention applies transformations right-to-left: **M** = T·R·S means scale first, then rotate, then translate — the usual "object → world" order in a model matrix.

**Shear** skews coordinates; rarely used directly but appears in oblique projections and some animation rigs.

### 3.1 Rotation representations

- **Axis-angle**: a unit axis **k** and angle θ → Rodrigues' formula: **v'** = **v**cosθ + (**k**×**v**)sinθ + **k**(**k**·**v**)(1−cosθ).
- **Euler angles**: three successive rotations about axes. Intuitive but suffers **gimbal lock** (two axes align, losing a degree of freedom) and non-uniqueness. Still common in artist-facing tools.
- **Rotation matrices**: 3×3 orthonormal matrices; 9 numbers for 3 degrees of freedom, drift under repeated multiplication.
- **Quaternions** q = w + xi + yj + zk (unit quaternions for rotations): compact (4 numbers), interpolate smoothly via slerp, compose cheaply, avoid gimbal lock. The standard choice for animation systems and physics engines. Conversion formulas between quaternion, matrix, and axis-angle are standard and provided in Shoemake's 1985 paper and every graphics text.

## 4. The Transformation Pipeline (Model → World → View → Clip → Screen)

Every vertex traverses a fixed chain of coordinate spaces:

1. **Model (object) space**: coordinates as authored, e.g., a mesh centered at origin.
2. **World space**: after the model matrix places the object in the scene.
3. **View (camera/eye) space**: after the view matrix; camera looks down −z (OpenGL convention) or +z (DirectX/Vulkan). In view space, the visible frustum is axis-aligned in x/y and bounded in z.
4. **Clip space**: after the projection matrix. The projection matrix maps the view frustum to a canonical cube (−1..1 in NDC). Anything outside is clipped.
5. **NDC → screen**: viewport transform maps NDC to pixel coordinates; z maps to depth buffer range.

The GPU executes this pipeline in hardware: vertex shader runs per-vertex through stages 1–4; fixed-function stages clip, perform perspective divide, and rasterize; fragment shaders run per-pixel in screen space.

### 4.1 Projection matrices

**Perspective (pinhole)**: f = n/tan(fov/2) scaling, with terms mapping near plane to z_NDC = −1 (OpenGL) and far plane to +1. The key property: x_clip = f·x_view, w_clip = −z_view, so after divide, screen x ∝ x_view/(−z_view) — the pinhole camera model.

**Orthographic**: no w dependence; objects don't shrink with distance. Used for 2D UI, CAD, isometric games, and depth pre-passes.

**Oblique/axono projections**: generalized projection matrices skew the view volume; used for cabinet/cavalier drawings and some stylized rendering.

**Infinite/far-plane projections**: modify the projection matrix so depth precision concentrates near the near plane — critical for large open worlds where z-fighting appears with standard matrices.

## 5. Interpolation

**Linear interpolation** lerp(a,b,t) = a + t(b−a), t∈[0,1]. Under perspective projection, naive lerp of screen-space attributes is wrong; correct interpolation is **perspective-correct**: interpolate a/w and 1/w linearly, then divide — the GPU does this in hardware during rasterization (the w term carried through the pipeline exists precisely for this).

**Barycentric coordinates**: within a triangle, weights λ₁,λ₂,λ₃ summing to 1 express any interior point as λ₁v₁+λ₂v₂+λ₃v₃. Used for texture mapping, shading gradients, and point-in-triangle tests.

**Bezier curves**: control points define polynomial curves via Bernstein basis; degree elevation and de Casteljau subdivision give exact evaluation and splitting. **B-splines** generalize with local support (moving one control point affects only a window) — the foundation of NURBS used in CAD.

**Catmull-Rom splines**: interpolate control points (pass through them) with C¹ continuity; standard for camera paths and animation curves. **Hermite splines** specify positions plus tangent vectors at endpoints, giving artists direct control of velocity/curvature at keys.

**NURBS**: rational B-splines — weights per control point enable exact representation of conics (circles, ellipses) as rational quadratics. The backbone of industrial CAD and some character modeling.

## 6. Curves and Surfaces Beyond Splines

- **Subdivision surfaces**: start with a control mesh, iteratively refine via averaging rules (Loop for triangles, Catmull-Clark for quads). The limit surface is smooth (C² almost everywhere for Catmull-Clark) while artists edit a coarse cage — the dominant method for organic modeling (e.g., Pixar's OpenSubdiv).
- **Implicit surfaces**: defined by f(**p**) = 0 (e.g., sphere x²+y²+z²=r², metaballs via summing falloff fields). Advantages: easy CSG and inside/outside tests via sign; disadvantages: hard to parameterize and tessellate.
- **Parametric surfaces**: tensor-product patches; bicubic Bezier/B-spline patches tile into NURBS surfaces.

## 7. Practical Considerations

**Numerical precision**: single-precision floats suffice for most scenes but large worlds need origin rebasing (camera-relative rendering, e.g., "floating origin" in space games) or double-precision vertex paths. Depth buffer precision follows the same analysis — the distribution of near/far planes is a classic source of z-fighting bugs.

**Winding order and handedness**: front-face determination uses triangle vertex order (counterclockwise = front in OpenGL's default); a consistent convention is essential for backface culling and normal orientation.

**Degeneracies**: zero-area triangles (from collapsed transforms or duplicate vertices) break rasterizers and shadow maps; robust pipelines detect and discard or repair them.

## 8. Worked Example: Constructing a View–Projection Pair

The abstract pipeline becomes concrete when we derive the matrices a real renderer uses. Consider a pinhole camera at position **e** = (0, 0, 5) looking at the origin with up vector **u** = (0, 1, 0), vertical field of view 60°, aspect ratio 16:9, near plane n = 0.1, far plane f = 100.

**View matrix.** The view matrix is the inverse of the camera's world transform. Its rows are the camera basis vectors expressed in world space, with translation chosen so the camera sits at the origin looking down −z. Define:

- forward **f** = normalize(target − eye) = normalize((0,0,0) − (0,0,5)) = (0, 0, −1)
- right **r** = normalize(**f** × **u**) = normalize((0,0,−1) × (0,1,0)) = normalize((1, 0, 0)) = (1, 0, 0)
- true up **u'** = **r** × **f** = (1,0,0) × (0,0,−1) = (0, 1, 0)

The view matrix is:

```
V = | r.x  r.y  r.z  −r·e |
    | u'.x u'.y u'.z −u'·e|
    | f.x  f.y  f.z  −f·e |
    | 0    0    0     1   |
```

Substituting gives **V** = translation by −**e** composed with the basis change; for this symmetric case it reduces to a pure translation of (0, 0, −5) in z. Any world point **p** maps to view coordinates **p**_view = **V** **p**, and the camera at the origin sees the origin dead ahead.

**Perspective projection.** With fov_y = 60°, we have f = 1/tan(30°) ≈ 1.732. The OpenGL-style perspective matrix (mapping near to −1, far to +1 in NDC z) is:

```
P = | f/aspect  0    0                          0  |
    | 0         f    0                          0  |
    | 0         0    (f+n)/(n−f)                2fn/(n−f) |
    | 0         0   −1                          0  |
```

The crucial entry is P[3][2] = −1: it copies −z_view into w_clip. A vertex at view depth z = −10 produces w = 10, so after the perspective divide its NDC x = f·x_view/aspect / 10 — screen position shrinks linearly with distance, exactly the pinhole model. The z row is engineered so that z_view = −n maps to NDC z = −1 and z_view = −f maps to +1, with precision concentrated near the near plane. Note the asymmetry: a vertex *behind* the camera (z_view > 0) yields w < 0 and is clipped, which is why the w-sign test after the divide doubles as a front-of-camera test.

**Composition.** The combined matrix **M**_VP = **P**·**V** is what a shader typically receives; the GPU multiplies each vertex position by **M**_VP in one multiply. Because matrix multiplication is associative but not commutative, **P**·**V** ≠ **V**·**P** — the projection must be applied *after* the view transform, which the column-vector convention encodes by right-multiplication order.

## 9. Perspective-Correct Interpolation, Derived

Rasterization interpolates vertex attributes across a triangle, but screen-space linear interpolation of, say, texture coordinates is visibly wrong on surfaces receding into depth. The correct rule falls out of homogeneous coordinates.

Suppose two endpoints have view-space positions with depths z₁, z₂ and attribute values a₁, a₂. After projection, screen-space positions p₁', p₂' correspond to homogeneous points with w₁ = −z₁, w₂ = −z₂. The key observation: the quantity a/w is affine in screen space, as is 1/w. So if we linearly interpolate both a/w and 1/w across the screen and then divide, we recover the correct attribute:

```
a_screen = [ lerp(a₁/w₁, a₂/w₂, t) ] / [ lerp(1/w₁, 1/w₂, t) ]
```

This is precisely why the GPU carries a 1/w (or equivalently stores attribute/w) through the rasterizer: the "perspective-correct interpolation" done in hardware is two lerps plus a divide per attribute per pixel. Barycentric coordinates λᵢ computed in screen space are *not* the same as barycentric coordinates in 3D unless w is constant across the triangle — a flat wall facing the camera approximates this, a floor receding to the horizon does not.

**Consequence for shaders:** any attribute you want interpolated "naturally" (texture coordinates, normals pre-normalization, vertex colors) must be divided by w before interpolation and the result re-multiplied after; modern APIs expose this automatically via the `noperspective`/`centroid`/`sample` interpolation qualifiers in GLSL/HLSL. The `noperspective` qualifier exists precisely for cases like screen-space UI overlays where you *want* the naive (incorrect-for-3D) interpolation.

## 10. Quaternion Interpolation: Slerp and Its Pitfalls

Unit quaternions q and −q represent the *same* rotation, which creates a subtlety in interpolation. Naive `lerp` between quaternions traces a chord through the 4D unit hypersphere, producing non-constant angular velocity and, for antipodal inputs, a degenerate path through the origin (zero-length quaternion). The fix is **spherical linear interpolation**:

```
slerp(q₁, q₂, t) = [ sin((1−t)Ω)·q₁ + sin(tΩ)·q₂ ] / sin(Ω)
```

where Ω = arccos(q₁·q₂) is the angle between the quaternions on S³. Two practical details matter:

1. **Hemisphere fix**: if q₁·q₂ < 0, negate q₂ first so the shorter arc is taken — otherwise slerp sweeps the long way around.
2. **Near-parallel case**: when Ω → 0, sin(Ω) → 0 and the formula is numerically unstable; implementations fall back to normalized lerp for small Ω.

For sequences of keys (animation), **squad** (spherical and quadrangle) and **spline-based** quaternion interpolation (e.g., Squad by Shoemake) use intermediate control quaternions to get continuous angular velocity — plain slerp between keys produces velocity discontinuities at keyframes that are visible as "hitches" in camera motion. Physics engines typically use quaternions for orientation state and integrate ω (angular velocity) via q̇ = ½ωq.

## 12. Numerical Precision and Robustness in the Pipeline

Real pipelines rarely run in exact arithmetic, and the failure modes are worth understanding before they bite in production.

**Float precision.** Single-precision IEEE-754 has 24 bits of mantissa (~7 decimal digits). For vertex positions near origin this is plenty, but once coordinates reach ~10⁴ units, the ULP exceeds 1 mm — fine for a game level, catastrophic for orbital mechanics. Three standard mitigations: (a) **camera-relative rendering** — subtract the camera position on CPU, keep GPU coordinates small, add it back only in the vertex shader for world-space effects; (b) **origin rebasing** — periodically recenter the world when the camera drifts too far (common in space games); (c) **double-precision vertex paths** on APIs that allow it (OpenGL `GL_DOUBLE` attributes), accepting the bandwidth cost.

**Depth buffer precision.** The same nonlinearity that makes perspective projection work also concentrates depth precision near the near plane. The standard OpenGL mapping distributes NDC z as approximately z_ndc ≈ (f+n)/(f−n) + 2fn/((f−n)·z_view)... in practical terms, the ratio f/n dominates: with n = 0.1, f = 1000, most of the 24-bit depth range is spent between 0.1 and ~10 units. This is why "pull the far plane in" is the #1 fix for z-fighting, and why infinite-far-plane projections (which map far → 1 asymptotically) exist: they sacrifice far-plane exactness to buy precision across the entire visible range.

**Degenerate geometry.** Transforms with zero scale collapse triangles to lines or points; duplicate vertices produce zero-area triangles that rasterize to nothing but can still poison bounding volumes and shadow maps. Robust loaders compute a per-mesh epsilon and reject or weld degenerate triangles; renderers may also detect w ≤ 0 after projection and clip early — GPUs do this in hardware via the clipper stage, which is why a triangle crossing the near plane is *clipped and re-triangulated* (up to 7 output polygons in the worst case) rather than simply discarded.

**Backface culling and winding.** Whether a triangle faces the camera is determined by signed screen-space area after projection. Mirroring transforms (negative determinant) flip winding; pipelines must either negate the determinant-aware front-face flag or the model appears inside-out. This is the classic "my scaled model's normals are inverted" bug.

### 12.1 Key Formulas Reference

For quick lookup, the core results of this treatise:

- Dot product: **a·b** = Σ aᵢbᵢ; cross product magnitude = |**a**||**b**|sinθ.
- Rodrigues rotation: **v'** = **v**cosθ + (**k**×**v**)sinθ + **k**(**k**·**v**)(1−cosθ).
- Perspective divide: (x, y, z, w) → (x/w, y/w, z/w); w_clip = −z_view under the standard projection.
- Pinhole projection scale: f = 1/tan(fov_y/2); screen_x ∝ x_view / (−z_view).
- Perspective-correct attribute: a = lerp(a₁/w₁, a₂/w₂, t) / lerp(1/w₁, 1/w₂, t).
- Slerp: slerp(q₁,q₂,t) = [sin((1−t)Ω)q₁ + sin(tΩ)q₂]/sin Ω, Ω = arccos(q₁·q₂); negate q₂ if q₁·q₂ < 0.
- Quaternion composition: q = q₂ ⊗ q₁ applies q₁ first; unit quaternions satisfy ‖q‖ = 1.
- Barycentric: **p** = λ₁**v**₁ + λ₂**v**₂ + λ₃**v**₃, Σλᵢ = 1; λᵢ = area opposite edge i / total area.
- View matrix rows: [**r**, −**r**·**e**; **u'**, −**u'**·**e**; **f**, −**f**·**e**; 0 0 0 1] with **r** = normalize(**f**×**u**), **u'** = **r**×**f**.

## 13. Exercises

1. **View matrix by hand.** Given eye (1, 2, 3), target (0, 0, 0), up (0, 1, 0): compute **r**, **f**, **u'**, and write the 4×4 view matrix. Verify that **V**·**e** = (0,0,0,1)ᵀ.

2. **Projection sanity check.** Using the matrix in §8, compute the clip-space coordinates of the point (0, 0, −10, 1) in view space. Show that after the divide, NDC z lands exactly at −1 (the near plane) when z_view = −n, and identify where the point (0, 0, 10, 1) — behind the camera — ends up and why it is clipped.

3. **Perspective interpolation.** Two vertices at depths z₁ = −1 and z₂ = −10 carry attribute values 0 and 1. At the screen-space midpoint, compute the naive lerp result (0.5) and the perspective-correct result using the formula in §9. Explain which is correct and why the difference grows with depth ratio.

4. **Quaternion conversion.** Convert the axis-angle rotation of 90° about **k** = (0, 0, 1) to a unit quaternion, then to a 3×3 matrix. Apply it to **v** = (1, 0, 0) and confirm the result is (0, 1, 0).

5. **Degenerate cases.** A model matrix scales x by 0. What happens to triangle winding order, face normals, and the perspective divide? How do robust pipelines detect the problem?

## 14. Summary

Computer graphics mathematics reduces to: vector algebra for geometry, homogeneous coordinates to unify transforms, a five-stage pipeline to reach the screen, and interpolation rules that respect projective geometry. Mastery of this layer is prerequisite to understanding every subsequent topic in this directory — rasterization, ray tracing, shading, and animation all compose these primitives at different pipeline stages.
