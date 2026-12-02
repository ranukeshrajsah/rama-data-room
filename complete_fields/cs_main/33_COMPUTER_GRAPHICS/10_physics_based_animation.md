---
id: cg-010
title: "Physics-Based Animation and Simulation"
domain: computer_graphics
subdomain: physics_simulation
abstract: "Computational physics for animation: rigid body dynamics, constraint solving (PBD/XPBD), soft bodies, cloth, fluids, hair, fracture, and the trade-offs between physical accuracy and visual plausibility in real-time and offline simulation."
keywords: [physics simulation, rigid body, PBD, XPBD, cloth simulation, fluid simulation, soft body, physics engine]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Muller et al. XPBD 2016", "Macklin et al. XPBD 2016", "Stam — stable fluids", "Bridson — fluid simulation", "Bullet/PhysX/Chaos documentation"]
evidence_class: experimentally_demonstrated
related: [cg-009, cg-011]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/10_physics_based_animation.md
document_type: document
last_reviewed: 2026-11-25
---

# Physics-Based Animation and Simulation

Physics simulation makes virtual objects obey the laws of mechanics — or at least look like they do. The field balances physical fidelity against computational cost and, crucially, **visual plausibility**: audiences forgive physics errors if motion reads as believable.

## 1. Rigid Body Dynamics

The foundation: bodies with mass, inertia tensor, linear/angular velocity, subject to forces (gravity, contacts, constraints).

- **Forward dynamics**: integrate Newton's equations — position += velocity·dt, velocity += (F/m)·dt, orientation via angular velocity (quaternion integration).
- **Integration schemes**: Euler (simple, energy-drifting), semi-implicit/symplectic Euler (stable, standard), Runge-Kutta (more accurate, costly).
- **Collision detection**: broadphase (spatial hashing, BVH, sweep-and-prune) → narrowphase (GJK/EPA for convex, SAT for boxes, mesh-triangle tests for concave). Penetration resolution: positional correction + impulse response with friction (Coulomb model).
- **Sleep/islanding**: inactive bodies skip simulation — essential for performance.

## 2. Constraint-Based Simulation: PBD/XPBD

Position-Based Dynamics (Müller 2007) and its extended variant XPBD (Macklin 2016) reformulate dynamics as constraint projection:

- Instead of force integration, define constraints (distance, bending, volume preservation) and iteratively project positions to satisfy them.
- **XPBD** adds compliance via constraint stiffness α and substeps — unconditionally stable for stiff materials (rope, stiff cloth) without the oscillation of force-based methods.
- Advantages: trivial to implement, stable at large timesteps, naturally handles arbitrary constraint types, embarrassingly parallel (Jacobi/Gauss-Seidel iterations).
- Disadvantages: can look "rubbery" without careful stiffness tuning; energy conservation is approximate.

This is the dominant paradigm in games (PhysX, Havok, Jolt) and increasingly in film.

## 3. Soft Bodies

Deformable solids: volumetric objects (jelly, flesh) and surfaces (skin). Methods:

- **Mass-spring systems**: vertices connected by springs — simple but unstable without PBD or implicit integration.
- **Finite element methods (FEM)**: continuum mechanics — accurate but complex; used in medical/engineering simulation.
- **Shape matching** (Müller): rigid-body-like simulation with deformation recovery — fast, plausible; used for muscles, facial soft tissue.
- **Position-based dynamics with volume constraints**: tetrahedral mesh + volume preservation constraints — standard for jelly-like materials.

## 4. Cloth Simulation

Clothing is the canonical soft-body problem: thin sheets with stretch, shear, and bend constraints.

- **PBD cloth**: particle grid + distance/bending constraints; XPBD stiffness controls fabric feel.
- **Strain limiting** (Provot): enforce max strain per edge — prevents overstretch.
- **Self-collision**: essential for realism (folds, layers); spatial hashing per-particle; historically the expensive part.
- **Production**: Marvelous Designer (pattern-based authoring), Vellum, Blender cloth; games use simplified mass-spring or neural cloth (recent research).

## 5. Hair and Fur

- **Hair as curves**: each strand is a chain of particles with distance/bend/twist constraints; self-collision via spatial hashing.
- **Level-of-detail**: near hair simulated per-strand; distant hair uses groom cards/implicits.
- **Fur shells**: layered alpha-carded shells approximate fur volume cheaply in games.

## 6. Fluids

- **Grid-based (Eulerian)**: Stam's "stable fluids" — semi-Lagrangian advection + pressure projection (incompressibility via Poisson solve). Production standard for smoke/fluids (FLIP/PIC variants — FLIP preserves vorticity better).
- **Particle-based (Lagrangian)**: Smoothed Particle Hydrodynamics (SPH) and its successor **Position Based Fluids (PBF)** — particles with density constraints; simpler, handles free surfaces naturally. PBF is the modern choice for real-time (DualSPHysics, SPlisHSPlasH).
- **Hybrid**: FLIP for large-scale, SPH/PBF for splashes and free surfaces.

## 7. Fracture and Destruction

- **Pre-fractured**: mesh pre-cut along predetermined planes; pieces become rigid bodies on fracture — standard in games.
- **Procedural**: Voronoi shatter, texture-guided fracture; online remeshing for arbitrary breaks.
- **Continuum damage**: stress-based failure models — expensive, used in engineering sim.

## 8. Real-Time vs. Offline

- **Offline (film)**: substeps, high iteration counts, FEM accuracy — hours per frame acceptable.
- **Real-time (games)**: PBD/XPBD with ~10-20 substeps, reduced self-collision, simplified solvers — 60fps requires everything in the physics budget.
- **Neural/hybrid**: learned simulators (Graph Network-based Simulators — DeepMind; NVIDIA Warp) approximate physics at interactive rates; still research-stage for production reliability.

## 9. PBD/XPBD: The Constraint Math

Position-Based Dynamics inverts the usual pipeline: instead of computing forces then integrating, it directly manipulates positions to satisfy geometric constraints, iterated to convergence.

**Distance constraint**: two particles p₁, p₂ should be distance d apart. The constraint function C = ‖p₁−p₂‖ − d; the correction moves particles along their connecting line:

```
Δp = −C · ∇C / (‖∇C‖² · (w₁⁻¹ + w₂⁻¹))
p₁ += w₁⁻¹·Δp·... 
```

More precisely, with inverse masses wᵢ = 1/mᵢ: the Lagrange-multiplier solution gives each particle a share of the correction proportional to its mobility (lighter particles move more). One Jacobi iteration updates all constraints in parallel; Gauss-Seidel updates sequentially (faster convergence, harder to parallelize).

**Volume constraint** (for soft bodies): tetrahedron volume V should stay V₀; gradient ∇V points along the direction that changes volume fastest — project positions along it. Similar constraints preserve shape (dihedral angles for bending stiffness).

**XPBD's key addition**: XPBD replaces the hard projection with a compliance-aware update:

```
λ = −C / (α̃ + Σ‖∇C‖²·w)
p += λ·w·∇C
```

where α̃ = α/Δt² combines constraint compliance α with timestep — larger α = softer constraint. This makes stiffness *physically meaningful and timestep-independent* (unlike PBD where stiffness depends on iteration count and dt), enabling stable simulation of stiff materials (rope, skin) at game timesteps. Substeps (splitting dt into n smaller steps) further improve stiffness and collision fidelity at linear cost.

**Why it dominates games**: unconditional stability (no blow-up at large dt), trivial constraint types (any geometric relation works), embarrassingly parallel Jacobi iterations on GPU, and visual plausibility doesn't require physical accuracy — a slightly-too-bouncy cloth reads fine, a NaN explodes the frame.

## 10. Cloth Simulation: The Engineering Details

Cloth is the hardest common soft body because of **self-collision** and **contact with the body**:

**Constraint structure**: particle grid with structural (horizontal/vertical neighbors), shear (diagonal), and bending (skip-one) distance constraints. Bending constraints are weaker (lower stiffness) — cloth bends easily but stretches less. Strain limiting caps per-edge deformation to prevent overstretch during fast motion.

**Self-collision**: each particle checks against nearby particles via spatial hash grid (uniform grid or BVH); pairs closer than ~2× particle spacing generate repulsion constraints. Cost scales with particle density — 50k-particle garments need careful broadphase. Production optimizations: simulate only "collision particles" (subset), use distance fields for body collision, and reduce self-collision frequency (every k frames with persistence).

**Body collision**: capsule/sphere colliders approximate the character; distance constraints keep cloth particles outside. The hard part is *folding* — cloth wrapping around limbs needs tight collision + enough substeps to prevent tunneling (particles passing through the body between frames). XPBD substeps (2–4×) are standard; position-based collision (project particles out of colliders after constraint solve) is unconditionally stable.

**Pattern-based authoring**: Marvelous Designer simulates real sewing patterns — panels with seam constraints — producing realistic drape that flat grids can't match. The output is baked or exported as sim-ready meshes for runtime engines (which then use simplified real-time cloth).

## 11. Fluid Simulation: FLIP, PBF, and the Pressure Solve

**Stam's stable fluids** (1999) established the Eulerian grid approach: velocity field on a staggered MAC grid, semi-Lagrangian advection (unconditionally stable but diffusive), then **pressure projection** to enforce incompressibility:

```
∇²p = ∇·u / Δt    →    u' = u − Δt·∇p
```

The Poisson solve (conjugate gradient, ~20–50 iterations) is the expensive core — this is why fluid sim is GPU-bound. **FLIP** (particle-in-cell) stores velocity on particles and transfers to grid for the pressure solve, preserving vorticity better than pure grid methods — the modern standard for liquids (and smoke via hybrid FLIP).

**Position Based Fluids (PBF)** (Macklin & Müller 2013): Lagrangian particles with density constraint — each particle should have neighbor count/density within radius h; project positions to satisfy density constraints via the same XPBD machinery as cloth. Advantages: handles free surfaces and splashes naturally (no grid), trivially parallel, unified with soft-body code. Disadvantages: particle clustering needs artificial pressure/viscosity terms; less accurate than grid methods for large-scale smoke.

**Real-time budgets**: games use PBF or grid methods at ~30–60k particles with 1–3 solver iterations; film uses millions of particles/billions of cells with FLIP + narrow-band level sets. The pressure solve is always the bottleneck — multigrid preconditioners are the current research direction for faster convergence.

## 12. Fracture: Pre-Cut vs. Procedural

**Pre-fractured meshes** (game standard): artists or tools pre-cut the mesh along planes/shards; on fracture trigger, pieces become independent rigid bodies with precomputed convex hulls. Fast, predictable, but breaks are predetermined — can't fracture along arbitrary impact paths.

**Procedural/Voronoi fracture**: compute Voronoi cells around impact points or pre-seeded sites; each cell becomes a rigid chunk. Handles arbitrary break patterns; cost is runtime mesh cutting + hull generation (expensive for high-poly).

**Texture-guided fracture**: fracture follows authored "breakability" maps (wood grain, glass stress lines) — pre-fractured shards whose activation depends on impact location and direction.

**Continuum damage mechanics**: simulate stress accumulation in a FEM mesh; elements fail when stress exceeds threshold — physically accurate crack propagation but far too expensive for real-time (engineering/film only).

## 13. Rigid Body Dynamics: Integration and Impulse Response

**State and equations of motion.** A rigid body has position **x**, orientation as a quaternion *q* (or rotation matrix *R*), linear velocity **v**, angular velocity **ω**, mass *m*, and a 3×3 inertia tensor **I** (diagonal in body frame). Newton–Euler equations:

```
d**x**/dt = **v**,        d**v**/dt = **F**/m
d*q*/dt  = ½·*q* ⊗ (0, **ω**),   d**ω**/dt = **I**⁻¹(**τ** − **ω** × **I****ω**)
```

The quaternion derivative avoids gimbal lock and keeps the rotation normalized; the gyroscopic term **ω × Iω** matters for asymmetric bodies (a thrown book tumbles differently from a sphere).

**Symplectic Euler** is the workhorse: update velocity first, then position using the *new* velocity:

```
v ← v + (F/m)·dt;   x ← x + v·dt
```

Unlike explicit Euler (position uses the *old* velocity), symplectic Euler conserves energy on average — orbits stay closed instead of spiraling — which is why every physics engine uses it for rigid bodies despite its first-order accuracy.

**Impulse-based collision response.** When two bodies collide, compute the contact normal **n** and penetration depth; generate an impulse **J** that instantaneously changes velocities rather than applying a force over time:

```
J = −(1+e)·v_rel·**n** / (1/m₁ + 1/m₂)        (normal impulse, restitution e)
**v**₁ ← **v**₁ − J·**n**/m₁,   **v**₂ ← **v**₂ + J·**n**/m₂
```

Coulomb friction adds a tangential impulse clamped to μ·|J_normal| — static friction when the required tangential impulse stays under the clamp, kinetic friction otherwise. Angular response uses the contact point's lever arm **r**: Δ**ω** = **I**⁻¹(**r** × **J**), which is why hitting a door near the hinge spins it less than hitting near the handle.

**Worked example.** A 2 kg ball at **v** = (3, −4, 0) m/s hits a static wall (m₂ → ∞, e = 0.8) with normal **n** = (1, 0, 0). v_rel·**n** = −3, so J = −(1.8)(−3)/(0.5 + 0) = 10.8 N·s. Post-collision **v**₁ = (3, −4, 0) − 10.8·(1,0,0)/2 = (−2.4, −4, 0). Kinetic energy before = ½·2·25 = 25 J; after = ½·2·(5.76 + 16) = 21.76 J — the 3.24 J loss matches (1 − e²)·KE_normal = 0.36·9 = 3.24 J. Friction would additionally damp the tangential component if the contact had roughness.

**Contact manifolds.** Real contacts are patches, not points — a box on a floor touches along a face. Solvers compute up to four contact points per manifold (box-box via SAT + clipping) to prevent jitter and torque artifacts; single-point contacts on flat surfaces cause visible rocking.

## 14. Solver Architectures: Jacobi vs. Gauss-Seidel, Substepping, and Islands

**Iteration order.** For a system of *n* constraints, Jacobi updates all positions simultaneously using values from the previous iteration — perfectly parallel but converges linearly and can oscillate on stiff systems. Gauss-Seidel updates in place — each constraint sees the latest positions — converges roughly twice as fast per sweep but serializes. Modern GPU solvers use **colored Jacobi**: constraints are graph-colored so same-color constraints don't share particles and can run in parallel safely; typically 4–8 colors suffice for cloth, more for irregular meshes.

**Substepping** splits each frame's dt into *s* smaller steps, solving constraints at each. Cost scales linearly in *s*, but collision tunneling drops sharply — a particle moving 0.5 m/frame passes through a 0.1 m-thick wall at s=1 yet is caught at s=5. XPBD's timestep-independent stiffness means substeps improve *accuracy* without changing material feel — a key advantage over PBD, where more substeps = effectively stiffer material.

**Sleeping and islands.** Rigid-body engines partition the contact graph into **islands** — connected components that move together. An island whose kinetic energy and contact impulses stay below thresholds for several frames is put to sleep: skipped entirely until a neighbor wakes it. In a typical game scene, >90% of bodies sleep — this is the single largest performance win in physics engines, often worth more than solver micro-optimization.

**Solver comparison table:**

| Method | Stability | Accuracy | Parallelism | Best for |
|---|---|---|---|---|
| Explicit Euler | Poor (energy drift, blow-up) | Low | High | Prototyping only |
| Semi-implicit Euler | Good | Low | High | Rigid bodies, games |
| Impulse + PG solver | Good | Medium | Medium | Rigid body contacts |
| PBD | Excellent | Approximate | High | Cloth, soft bodies |
| XPBD | Excellent | Tunable | High | Everything deformable |
| Implicit FEM | Excellent | High | Low | Medical, engineering |
| FLIP/PBF | Good–Excellent | High | High | Liquids |

**Hybrid pipelines** combine paradigms: rigid bodies handled by impulse dynamics, attached deformables (cloth on a character, flesh on a ragdoll) by XPBD constraints, fluids by FLIP — coupled through shared colliders. Character controllers typically use a kinematic capsule (animation-driven) while secondary motion (hair, cloth, fat jiggle) runs PBD — the "ragdoll on demand" pattern switches the same skeleton between animated and simulated control.

## 15. Worked Example: One XPBD Iteration, Step by Step

Consider two particles p₁ = (0, 0), p₂ = (1.1, 0) connected by a distance constraint with rest length d = 1.0, compliance α = 0.01, masses m₁ = m₂ = 1 (inverse masses w₁ = w₂ = 1), timestep Δt = 1/60.

**Step 1 — constraint value and gradient.** C = ‖p₂ − p₁‖ − d = 1.1 − 1.0 = 0.1 (overstretched). ∇C w.r.t. p₁ is −(p₂−p₁)/‖p₂−p₁‖ = (−1, 0); w.r.t. p₂ is (+1, 0).

**Step 2 — XPBD multiplier.** α̃ = α/Δt² = 0.01·3600 = 36. The denominator Σ‖∇C‖²·w = 1·1 + 1·1 = 2. So λ = −C/(α̃ + 2) = −0.1/38 ≈ −0.00263. Note how compliance dominates: with α = 0 the correction would be the full projection (−0.05 each); here each particle moves only w·λ·∇C ≈ 0.00263 units — the constraint is deliberately soft.

**Step 3 — position update.** p₁ += w₁·λ·(−1, 0) → p₁ ≈ (0.00263, 0); p₂ += w₂·λ·(+1, 0) → p₂ ≈ (1.0974, 0). New distance ≈ 1.0947 — one iteration removes only ~5% of the error. This is why XPBD runs many iterations (or substeps): each pass makes a fraction of the correction, and convergence is geometric. With α = 0 (PBD), a single iteration would land exactly at distance 1.0 — PBD's "stiffness" is iteration count, XPBD's is α.

**Step 4 — velocities.** XPBD updates velocities from position changes: vᵢ = (xᵢ_new − xᵢ_old)/Δt blended with the pre-solve velocity — this is what gives XPBD its momentum-aware, non-jittery behavior compared to naive PBD.

**Reading the numbers.** If α were 0.0001 (α̃ = 0.36), λ ≈ −0.1/2.36 ≈ −0.0424 — nearly rigid. If α = 1.0 (α̃ = 3600), λ ≈ −0.000028 — the "constraint" barely acts, like a rubber band. This continuous stiffness knob is why one XPBD solver handles skin, cloth, and rope: only α changes.

## 16. Further Reading

- Müller, Chentanez, Macklin, Macklin — *Position Based Dynamics* course notes (ETH Zürich / NVIDIA) — the definitive XPBD reference; freely available.
- Bridson — *Fluid Simulation for Computer Graphics* (2nd ed., AK Peters) — the standard fluid text; Stam's stable-fluids paper is the foundation.
- Eberly — *Game Physics Engine Development* — impulse dynamics, collision detection (GJK/EPA, SAT), broadphase structures for practitioners.
- Witkin & Baraff — *An Introduction to Physically Based Modeling* (SIGGRAPH 1997 course notes) — the classical reference connecting mechanics to animation.
- Macklin, Müller, Chentanez — *XPBD: Position-Based Simulation of Compliant Constrained Dynamics* (MIG 2016) — the compliance formulation underlying modern engines.
- Kugelstadt & Cook — *Direct Physics* (SIGGRAPH courses) — practical real-time physics for games.

## 17. Exercises

1. **XPBD compliance.** Two particles connected by a distance constraint with α = 0.001 vs. α = 1.0 at dt = 1/60. Which is stiffer? How does halving dt affect each?

2. **Cloth constraint count.** A 100×100 particle cloth grid: count structural, shear, and bending constraints. If each constraint solve is ~20 flops, estimate per-iteration cost at 10 iterations × 60fps.

3. **PBF density constraint.** 1000 particles in a box; each should have ~30 neighbors within radius h. Explain why uniform initial placement violates this and how the density constraint corrects it — what artifact appears if stiffness is too high?

4. **Fluid pressure solve.** Why does the Poisson equation need iterative solution rather than direct inversion? What does the solution represent physically (hint: it's the Lagrange multiplier enforcing incompressibility)?

5. **Fracture design.** A glass pane must shatter realistically but the target is mobile (60fps, <2ms physics). Compare pre-fractured shards vs. procedural Voronoi — which fits and why?

6. **Stability analysis.** Explicit Euler integration of a stiff spring (k = 1000, m = 1) at dt = 0.016 diverges. Compute the stability limit and explain why XPBD is unconditionally stable.

## 18. Summary

Physics-based animation spans rigid bodies (Newtonian dynamics + impulse collision response), soft bodies (PBD/XPBD constraints), cloth (strain-limited sheets), fluids (FLIP/PBF), and fracture (pre-cut rigid pieces). The unifying theme is trading exactness for stability and speed — position-based methods dominate modern pipelines because they stay stable at game timesteps while looking plausible.
