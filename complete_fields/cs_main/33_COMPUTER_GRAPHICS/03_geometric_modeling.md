---
id: cg-003
title: "Geometric Modeling: Representation, Construction, and Analysis"
domain: computer_graphics
subdomain: geometric_modeling
abstract: "A survey of geometric representations used in computer graphics and CAD: polygon meshes, parametric and implicit surfaces, subdivision surfaces, NURBS, constructive solid geometry, point clouds, and the operations — Booleans, offsetting, simplification, repair — that connect modeling to rendering."
keywords: [polygon mesh, subdivision surface, NURBS, CSG, implicit surfaces, mesh processing, topology]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Botsch et al. — Polygon Mesh Processing", "Piegl & Tiller — The NURBS Book", "Wood — Introduction to Subdivision Surfaces", "Laidlaw — CSG survey"]
evidence_class: widely_accepted_practice
related: [cg-001, cg-007, cg-008]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/03_geometric_modeling.md
document_type: document
last_reviewed: 2026-11-25
---

# Geometric Modeling: Representation, Construction, and Analysis

Modeling is the art of giving a computer a description of shape. The choice of representation determines what operations are easy (editing, Booleans, physical simulation) and what are hard (inside/outside tests, ray intersection, smooth normals). No single representation dominates; real pipelines convert between them.

## 1. Boundary Representations

### 1.1 Polygon meshes

A mesh is a set of vertices, edges, and faces — overwhelmingly triangles (universal GPU primitive) or quads (preferred for subdivision and deformation). Quality is measured by:

- **Manifoldness**: each edge shared by at most two faces; non-manifold edges break many algorithms.
- **Orientation consistency**: all faces' normals point outward coherently.
- **Valence regularity**: vertices with ~6 neighbors produce better tessellation.
- **Uniformity of triangle quality**: avoids skinny triangles that degrade shading and simulation.

### 1.2 Subdivision surfaces

Control cage + refinement rules → smooth limit surface (Loop for triangles, Catmull-Clark for quads, Doo-Sabin for arbitrary polygons). Artists edit coarse topology; renderers tessellate adaptively. Pixar's OpenSubdiv is the industry implementation. Advantages: smooth by construction, intuitive control cages; disadvantages: limit-surface evaluation cost, harder UV/attribute transfer.

### 1.3 NURBS and tensor-product surfaces

Non-uniform rational B-spline surfaces — the CAD standard since the 1980s. Exact conic sections, intuitive control nets, local control. Disadvantages: tensor-product topology creates poles and seams; hard to model arbitrary genus (handles, ears); largely being displaced by subdivision + re-topology in film/VFX.

## 2. Implicit Representations

A surface is the zero level set of a scalar field f: R³→R. Sphere: x²+y²+z²−r²=0. Metaballs sum falloff functions — organic blobby shapes. Key operations:

- **Inside/outside**: sign of f (for oriented implicit functions).
- **Ray intersection**: sphere tracing — step along the ray by f(p)/‖∇f‖; robust for many organic fields.
- **Blending/CSG**: smooth min/max operators on fields produce seamless unions and fillets impossible with meshes.
- **Reconstruction**: marching cubes / marching tetrahedra extract a mesh from sampled fields.

Implicit modeling excels at smooth organic blends and procedural fields; mesh extraction loses the field's smoothness and can produce heavy polygons.

## 3. Parametric Representations

Surfaces defined by maps from 2D parameter space: bicubic Bézier patches, B-spline surfaces, and procedural parameterizations (e.g., surfaces of revolution). Provide natural UV coordinates for texturing and easy tessellation control; suffer from seam management and degenerate parameterizations.

## 4. Constructive Solid Geometry (CSG)

Models combine primitives (boxes, cylinders, spheres, cones) via Boolean operations: union, intersection, difference. Tree-structured representation is compact and exact for design intent; problems: resulting boundary representation becomes complex, curved surfaces need conversion, "exploded" geometry is hard to edit locally. Used in CAD kernels (OpenCASCADE) and architecture tools.

## 5. Point-Based and Volumetric Representations

- **Point clouds**: raw samples from LiDAR/scanners/photogrammetry; processed via reconstruction (Poisson surface reconstruction — Kazhdan et al.) into meshes.
- **Voxel grids / signed distance fields (SDFs)**: volumetric sampling enables GPU ray marching (see treatise 11) and physics (fluid sims). NVIDIA's GVDB and sparse voxel DAGs manage memory.
- **Neural implicits**: recent research represents shapes as learned coordinate→occupancy/SDF networks — enables generative modeling but at higher evaluation cost.

## 6. Mesh Operations

- **Boolean operations on meshes**: exact arrangements via arrangement-of-triangles or BSP trees; robust implementations (CGAL, libigl, OpenVDB-based) handle degeneracies; historically a source of fragile code.
- **Offsetting**: parallel surfaces at distance d — via SDF fields (robust) or normal displacement (fragile at high curvature).
- **Simplification (decimation)**: quadric error metrics (Garland & Heckbert) greedily collapse edges minimizing geometric deviation; produces LOD hierarchies for real-time rendering.
- **Remeshing / isotropic remeshing**: Botsch & Kobbelt's centroidal Voronoi / local operations produce uniform triangulations — prerequisite for good simulation and deformation.
- **Repair**: hole filling, duplicate removal, normal orientation, self-intersection resolution — essential preprocessing since real-world meshes are often broken.
- **Parameterization / UV unwrapping**: flattening a surface to 2D for texturing. Angle-based flattening (ABF), least-squares conformal maps (LSCM), and xatlas-style charts minimize distortion; seams are the price.

## 7. Analysis: Curvature and Differential Properties

Discrete differential geometry operators — discrete Laplacian, curvature estimation (cotangent weights for mean curvature), geodesic distances — underpin smoothing, parameterization, physical simulation, and shape analysis. The Gauss-Bonnet theorem and Euler characteristic (χ = V−E+F = 2−2g for genus g) constrain topology.

## 8. Choosing a Representation

| Need | Best fit |
|---|---|
| Real-time rendering | Triangle mesh + LOD |
| CAD/precision design | NURBS or B-rep |
| Organic sculpting | Subdivision surface |
| Procedural/implicit blends | SDF / metaballs |
| Physical simulation | Manifold triangle mesh |
| Scan data | Point cloud → Poisson reconstruction |

Production pipelines convert freely: subdivision → polygons for render, meshes → SDF for simulation/Boolean, scans → meshes for editing.

## 9. Subdivision Surfaces: Rules and Limit Behavior

Subdivision surfaces are best understood as the composition of two operations: a **split** step that refines the control mesh, and an **average** step that smooths vertex positions. The limit surface is what you get after infinitely many iterations; in practice renderers evaluate it after 2–5 levels or use exact evaluation schemes.

**Loop subdivision** (triangular meshes) is the canonical example. Each step:

1. For every edge, compute an edge point as a weighted average of its two endpoints and the two opposite vertices: for an interior edge, `P_edge = 3/8·(v₁+v₂) + 1/8·(v₃+v₄)` where v₃,v₄ are the vertices opposite the edge in the adjacent triangles. Boundary edges use 1/2–1/2 averaging.
2. For every vertex, update its position with a valence-dependent rule. For a vertex of valence n with neighbors vᵢ, the new position is `(1 − n·β)·v + β·Σvᵢ` where β = (1/n)·(5/8 − (3/8 + 1/4·cos(2π/n))²). For n = 6 this gives the familiar β = 1/16; extraordinary vertices (n ≠ 6) produce the only non-smooth points.

**Catmull–Clark** (quad meshes) is the production standard — the same rules that define bicubic B-spline surfaces on regular regions. Face points are face centroids; edge points average the edge endpoints with adjacent face points; vertex points blend the old vertex with adjacent face/edge points. The limit surface is C² almost everywhere and only C¹ at extraordinary vertices (valence ≠ 4), which is why production meshes keep valence near 4.

**Practical consequences:**

- **Tessellation is adaptive**: curvature of the limit surface can be bounded per-face, so flat regions get few triangles and creased regions get many — OpenSubdiv exposes per-face tessellation factors and GPU tessellation shaders (DirectX hull/domain, Vulkan tessellation) evaluate the limit surface directly.
- **Attributes don't subdivide for free**: UVs, normals, colors need their own rules (typically interpolated linearly through the same topology refinement), and seams in UVs can tear the subdivided surface unless the parameterization is subdivision-aware.
- **Sharp features**: naive subdivision rounds everything; production systems add **creases** (semi-sharp creasing rules of DeRose et al.) or **boundaries** so artists can keep hard edges — the limit surface is only guaranteed smooth where the mesh is regular.

## 10. Mesh Processing: Decimation, Parameterization, and Repair

The operations that turn raw geometry into renderable/simulatable assets are themselves a research field.

**Quadric error decimation** (Garland–Heckbert, 1997) remains the standard for LOD generation. Each vertex carries a quadric **Q** = Σ **K**ᵢ over incident planes, where **K**ᵢ = **p**ᵢ**p**ᵢᵀ is the plane's outer product; the quadric measures squared distance to the tangent planes. Collapsing an edge merges quadrics (**Q** = **Q**₁ + **Q**₂) and the optimal new position minimizes vᵀ**Q**v. A priority queue of edge costs drives greedy collapse. The method preserves sharp features poorly unless boundary/feature quadrics are weighted up — a common LOD artifact is rounded corners.

**Parameterization** is the inverse problem of flattening. Requirements conflict: isometry (preserve lengths) is impossible for most surfaces (Gauss's *Theorema Egregium* — a sphere can't flatten without distortion), so practical UV unwrappers minimize angular or area distortion. LSCM (Lévy et al.) solves a sparse linear system for a conformal map per chart; ABF++ iterates angle constraints; xatlas and similar tools automate chart segmentation + packing. The output is a set of charts with seams — every UV seam is a place where textures, normals, or displacement can visibly split unless padding and mip-aware sampling are handled.

**Repair** is unglamorous but mandatory: real scans contain holes, non-manifold edges, inverted faces, and self-intersections. A standard repair pipeline welds duplicate vertices within an epsilon, orients faces by propagation (BFS over dual graph flipping inconsistent normals), fills small holes with triangulated caps, and removes self-intersections via exact predicates or voxel-based cleanup.

**Geodesic distance** matters for texturing (distance along surface, not through space) and for geometry processing operators like the heat method for correspondence. Exact geodesics are expensive; the heat method (Crane et al.) solves two Poisson problems with the cotangent Laplacian and recovers distance from the gradient of a smooth heat kernel — O(n) sparse solves.

## 11. SDFs and Ray Marching: From Field to Image

Signed distance fields deserve a worked treatment because they collapse several modeling operations into field arithmetic. Given f(**p**) with |f(**p**)| = distance to the surface (negative inside), the rendering algorithm is:

```
t = t₀
while t < t_max:
    p = ro + rd·t
    d = f(p)
    if |d| < ε: return shade(p)
    t += d          # sphere tracing — never overshoots the surface
```

The step size d is safe because an SDF guarantees no surface exists within distance d of p — the sphere of radius d around p is empty. This is why SDF ray marching needs no BVH: each step provably advances. Cost is the field evaluation per step; on GPU this is a fragment-shader loop over procedural fields (infinite detail, no memory) or a trilinear lookup into a voxel texture (fast, memory-bound, resolution-limited). Hybrid approaches store sparse voxel octrees (e.g., NVIDIA OpenVDB) so empty space costs nothing.

Field operations map directly to modeling: **union** = min(f₁, f₂), **intersection** = max, **difference** = max(f₁, −f₂), and smooth variants (polynomial or exponential smooth-min) produce fillets. The catch: min/max of SDFs is *not itself an SDF* — |∇f| can exceed 1 away from the surface, so sphere tracing still works (steps are conservative) but shading normals via finite differences need care, and repeated CSG degrades the distance property. Extracting a mesh from an SDF uses marching cubes on the sign change — or better, dual contouring, which preserves sharp features by placing vertices at feature intersections rather than edge crossings.

## 12. CSG Robustness: Why Booleans Are Hard

Mesh Booleans fail in predictable ways: coplanar faces, touching edges, and near-degenerate triangles produce ambiguous inside/outside classifications. The robust approaches:

- **Arrangement-based**: compute all triangle–triangle intersections, split triangles along intersection curves, classify each resulting fragment as in/out via winding or generalized winding numbers, then keep boundary fragments. CGAL's exact predicates (filtered arithmetic) make this reliable but slow.
- **BSP/tree-based**: recursively split one mesh by the other's planes — historically fragile with coplanar geometry.
- **Field-based**: convert both meshes to SDFs on a grid, evaluate the Boolean in field space, extract the result. Robust to most degeneracies but resolution-limited and can lose thin features below voxel size.

The lesson generalizes: **exact geometric predicates** (orientation tests that are provably correct via arbitrary-precision fallback) are the difference between a Boolean that works on test cases and one that works in production.

## 13. Point Cloud Reconstruction: Poisson Surface Reconstruction

Scans arrive as unordered points with normals; the goal is a watertight mesh. **Poisson reconstruction** (Kazhdan, Bolitho & Hoppe, 2006) reframes the problem as solving for an indicator function χ whose gradient matches the input normals. Given oriented points with normals **n**ᵢ, find χ minimizing:

```
∫_Ω ‖∇χ(**p**) − **V**(**p**)‖² d**p**
```

where **V** is a vector field interpolated from the samples (via an octree-based hierarchical basis). The Euler–Lagrange equation reduces this to a sparse Poisson system **L**χ = **b**, where **L** is a graph/Laplacian matrix and **b** encodes divergence of the normal field. Solving yields a smooth indicator whose zero level set is extracted by marching cubes — watertight by construction, resilient to noise and missing data, at the cost of smoothing sharp features (controlled by the octree depth and an optional data-dependent refinement term). Screened Poisson (Kazhdan & Hoppe 2013) adds a data-fitting term ‖χ − χ̃‖² so the surface stays close to samples where coverage exists — standard for high-quality scan cleanup.

**Alternatives worth knowing:** ball pivoting (simple, fails on sparse regions), advancing front (fast, fragile), voxel carving / space carving (photo-consistency based, needs calibrated images), and learned methods (PPSRNet, SAP) that regress occupancy directly from point sets — increasingly competitive on real scans.

### 13.1 Why Poisson Works Where Direct Triangulation Fails

Direct methods (Delaunay triangulation of projections, ball pivoting) connect neighboring samples — they break when sampling is non-uniform, have holes, or contain outliers, producing stretched triangles spanning gaps. Poisson instead solves a *global* variational problem: the indicator function is smooth by construction, so holes are bridged by the minimal-surface-like solution rather than by arbitrary triangulation. The octree discretization (typically depth 8–10, i.e., 256³–1024³ effective resolution near the surface) controls both accuracy and the linear system size — depth 10 yields millions of unknowns solved by preconditioned conjugate gradient in seconds on modern hardware. Outlier normals are handled by the screened term or by preprocessing (statistical outlier removal, normal orientation via MST propagation or dipole propagation). The extracted mesh is then decimated and remeshed for downstream use — Poisson gives topology and watertightness, not triangle quality.

## 14. Choosing Primitives: A Decision Walkthrough

Consider modeling a coffee mug for three different targets:

- **Architectural viz / product render**: subdivision surface — smooth body, sharp handle crease via semi-sharp crease rules, clean UVs for decals.
- **Game asset**: retopo to a ~5–20k triangle mesh with LOD chain via quadric decimation; bake normal/AO maps from the high-poly; the handle becomes part of the same mesh with careful edge loops at the joint.
- **Simulation/CFD**: the mesh must be manifold, oriented outward, and reasonably uniform — run isotropic remeshing, verify Euler characteristic χ = 2, then tetrahedralize the interior (e.g., TetGen) since most solvers want a volumetric mesh, not just the surface.

The same object demonstrates why "modeling" is really "choosing the right representation for the consumer" — the mug's design intent (lathe profile + handle sweep) is identical across all three, but the artifact differs completely.

## 15. Exercises

1. **Loop subdivision by hand.** Take a single triangle with vertices A(0,0), B(1,0), C(0,1) and compute the first Loop subdivision step: the three edge points and (for boundary edges, note the 1/2 rule applies since all edges are boundary) — then compute the updated vertex positions using the boundary rule (each boundary vertex averages itself with its two boundary neighbors with weight 1/8... derive it).

2. **Quadric decimation.** Two adjacent vertices v₁=(0,0,0), v₂=(1,0,0) share two incident planes with normals n₁=(0,1,0) through origin-ish offsets. Write the 4×4 quadric matrices **K**ᵢ = **p**ᵢ**p**ᵢᵀ (homogeneous plane **p**ᵢ = (nᵢ, dᵢ)) and compute **Q** = **Q**₁+**Q**₂. At what merged position is vᵀ**Q**v minimized?

3. **SDF sphere tracing.** For f(**p**) = ‖**p**‖ − 1 (unit sphere SDF), ray from (3,0,0) direction (−1,0,0): compute each sphere-tracing step until |d| < 0.01. How many iterations? Repeat for f(**p**) = ‖**p**‖ − 1 sampled *without* the exact SDF (say, a naive f = x²+y²+z²−1): explain why naive sphere tracing diverges or stalls.

4. **UV distortion.** A cylinder of radius r and height h is unwrapped to a rectangle. What parameterization minimizes angular distortion? Where must seams go and why can't a seam-free parameterization exist?

5. **Euler characteristic.** A mesh has V = 1000, E = 3000, F = 2002. Compute χ and the genus g. Is this mesh plausibly a single connected closed surface?

6. **Poisson intuition.** Given a point cloud of a cube with correct outward normals, explain why the Poisson indicator χ will be positive inside and negative outside, and what goes wrong if 30% of the normals are flipped.

7. **Decimation artifact prediction.** A low-poly LOD of a gear (many thin teeth) produced by quadric decimation shows rounded teeth. Which quadric weighting would preserve them, and what is the cost?

8. **Representation conversion chain.** A character artist delivers a subdivision cage. List the conversions needed to produce (a) a render mesh for a film frame, (b) a 20k-tri game LOD0, and (c) a collision mesh for physics. For each, name the operation and the property that must survive.

## 16. Summary

Geometric modeling is representation choice plus a toolbox of operations. The recurring theme: every representation trades exactness, editability, and computational convenience differently, and modern pipelines exploit that by converting between them at pipeline boundaries.

## 17. Mesh Topology: The Euler Characteristic and What It Buys You

A triangle mesh's global topology is captured by integers, not geometry. For a closed orientable mesh, the **Euler characteristic** is

$$\chi = V - E + F$$

and by the classification of surfaces, $\chi = 2 - 2g$ where $g$ is the genus: a sphere has $g = 0$ ($\chi = 2$), a torus $g = 1$ ($\chi = 0$), a genus-2 object $\chi = -2$. Practical consequence: a watertight mesh of a character must have $\chi = 2$ — if it doesn't, the mesh has holes, non-manifold edges, or inconsistent orientation, and operations like CSG, remeshing, and robust normal computation will fail or produce garbage. This is why mesh validation tools (e.g., MeshLab's "mesh quality" checks) report $\chi$ first: it is a cheap global invariant that detects the most common authoring errors before expensive per-vertex checks.

The local analogue is **vertex valence** (number of incident edges) and **edge manifoldness**: a manifold edge has exactly two incident triangles. Non-manifold geometry — three triangles sharing an edge, or a vertex whose link is two disjoint loops — breaks parameterization (UV seams become ambiguous), breaks subdivision (limit surface is undefined at the pinch), and produces NaN normals when face winding disagrees. Detecting manifoldness is $O(F)$ with a hash map from directed edges to incident faces: each directed half-edge should appear exactly once as $(a,b)$ and once as $(b,a)$ in an orientable manifold.

## 18. Boolean Operations: A Robustness Case Study

CSG on triangle meshes is conceptually simple — classify each triangle against the other mesh, keep inside/outside fragments, stitch along intersection curves — but the devil is in degeneracies. Three failure classes dominate:

1. **Coincident surfaces.** When two operands share a planar region (two boxes flush against each other), classification is ambiguous: points exactly on the boundary may classify as inside, outside, or both depending on floating-point rounding. Robust implementations use exact predicates (Shewchuk-style arithmetic) or symbolic perturbation (Simulation of Simplicity) to break ties deterministically.

2. **Sliver triangles from intersections.** Cutting a mesh along another mesh's surface creates new triangles whose vertices lie on intersection curves. Near-tangent contacts produce arbitrarily thin slivers with near-degenerate normals, which then poison subsequent Booleans and shading. Mitigation: snap-to-grid after intersection, minimum-area triangle rejection, or re-meshing the result.

3. **Topology bookkeeping.** Intersection curves must be stitched into loops that bound new faces on both operands. A loop that isn't closed (due to a missed intersection) leaves a hole; a vertex visited twice creates a non-manifold pinch. Industrial kernels (CGAL's Nef polyhedra, OpenCASCADE's BRepAlgoAPI) solve this by representing results as arrangement-of-surfaces structures rather than raw triangle soups, at a significant implementation cost.

The lesson generalizes: **mesh Booleans are a worst-case-hard input problem**. Inputs from real artists routinely hit all three failure modes, which is why CAD kernels prefer B-rep (exact surface + topology graph) and why game engines either avoid runtime mesh Booleans entirely (prefab-level CSG, distance-field blending) or accept approximate results.

## 19. Worked Example: From CSG Primitive to Render Mesh

Consider modeling a flanged pipe: a cylinder of radius $r$ with a torus flange at one end, minus a smaller cylinder bore. The CSG tree is

$$M = (C_r \cup T) \setminus C_{r'}$$

where $C_r$ is the outer cylinder, $T$ the torus, $C_{r'}$ the bore ($r' < r$). A typical conversion chain:

1. **Evaluate the CSG tree** into a boundary representation — each primitive contributes trimmed surface patches; Boolean operations compute intersection curves and trim.
2. **Tessellate** each patch into triangles at a target chord-height tolerance (e.g., sagitta < 1% of radius). The bore's inner cylinder needs the same density as the outer surface or shading will show faceting.
3. **Weld and orient**: merge coincident vertices along patch seams, enforce consistent winding (outward normals), verify $\chi = 2$ and manifoldness.
4. **Attribute transfer**: smooth normals via angle-weighted pseudonormals, UVs via cylindrical unwrap for the barrel and polar unwrap for the flange face, material IDs per patch.

Each step can introduce defects the next step amplifies — tessellation slivers, unwelded seams producing visible cracks in displacement mapping, UV seams splitting smooth-shaded vertices into duplicates. This is why production pipelines keep the B-rep as the source of truth and regenerate render meshes deterministically rather than editing meshes directly.

## 20. Further Reading

For deeper treatment: Botsch et al., *Polygon Mesh Processing* (geometry processing algorithms); Desbrun & Schröder's course notes on discrete differential geometry (curvature estimation, Laplacians); CGAL documentation for exact-predicate Booleans; and the OpenSubdiv specification for production subdivision surfaces.
