---
id: dm-008
title: "Physics Engines and Simulation for Games and Media"
domain: digital_media_and_games
subdomain: physics_simulation
abstract: "Physics engines simulate the physical world for games, films, and interactive media. This treatise covers rigid body dynamics (collision detection, impulse-based response), constraint solving, soft body and fluid simulation, cloth and hair, destruction, and the integration of physics into game engines and VFX pipelines."
keywords: [physics engine, rigid body dynamics, collision detection, constraint solving, soft body, fluid simulation, cloth, destruction, PhysX, Havok, Bullet]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Eberly, 'Game Physics' (2010)", "PhysX documentation", "Havok documentation", "Müller et al., 'Position Based Dynamics' (2007)", "Bridson, 'Fluid Simulation for Computer Graphics' (2015)"]
evidence_class: mathematically_proven
related: [dm-005, dm-007, dm-009]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/44_DIGITAL_MEDIA_AND_GAMES/dm-008_physics_engines.md
document_type: document
last_reviewed: 2026-11-25
---

# Physics Engines and Simulation for Games and Media

Physics engines simulate the physical world to create realistic motion and interaction in games, films, and interactive media. From a ball bouncing to a building collapsing, physics simulation provides the foundation for believable digital worlds. This treatise covers the algorithms, architectures, and applications of physics simulation.

## Rigid body dynamics

### The rigid body model

A rigid body is an object that doesn't deform—only translates and rotates. Its state is defined by:

- **Position and orientation**: where it is and how it's rotated.
- **Linear velocity and angular velocity**: how fast it's moving and rotating.
- **Mass and inertia tensor**: resistance to motion.

Rigid body dynamics follows Newton's laws: F = ma, τ = Iα.

### Collision detection

Collision detection determines when and where objects intersect:

- **Broadphase**: quickly find potential collision pairs using spatial partitioning (AABB trees, spatial hashing, sweep and prune).
- **Narrowphase**: compute exact collision details (contact points, penetration depth, contact normals).
- **Collision shapes**: spheres, boxes, capsules, convex hulls, triangle meshes, heightfields.

### Collision response

When objects collide, the physics engine computes the response:

- **Impulse-based**: apply instantaneous forces at contact points.
- **Constraint-based**: solve constraints (non-penetration, friction) iteratively.
- **Restitution**: bounciness (0 = inelastic, 1 = perfectly elastic).
- **Friction**: resistance to sliding (Coulomb friction model).

### Constraint solving

Constraints limit object motion: joints (hinges, balls, sliders), contacts, motors, springs. Solvers iteratively adjust velocities to satisfy constraints. Common solvers:

- **Sequential Impulse**: processes constraints one at a time.
- **Projected Gauss-Seidel (PGS)**: iterative solver used in most engines.
- **Position-Based Dynamics (PBD)**: solves positions directly, more stable for large timesteps.

## Soft body simulation

Soft bodies deform under stress: cloth, flesh, rubber, jelly.

### Mass-spring systems

Vertices connected by springs; forces computed from spring deformation. Simple but can be unstable and doesn't preserve volume well.

### Finite Element Method (FEM)

Discretize the object into elements; solve continuum mechanics equations. Accurate but computationally expensive.

### Position-Based Dynamics (PBD)

Solve constraints directly on positions rather than forces. More stable, easier to implement, handles large deformations. Used in cloth, soft bodies, and fluids.

## Fluid simulation

Fluids (water, smoke, fire) are among the most challenging simulations.

### Grid-based methods

- **Stable Fluids** (Jos Stam, 1999): solve Navier-Stokes equations on a grid; semi-Lagrangian advection for stability.
- **FLIP (Fluid-Implicit Particle)**: particles carry velocity, grid solves pressure.
- **PIC (Particle-In-Cell)**: hybrid particle-grid method.

### Particle-based methods

- **SPH (Smoothed Particle Hydrodynamics)**: particles interact via smoothing kernels; good for splashes and free surfaces.
- **MPM (Material Point Method)**: hybrid particle-grid for snow, sand, fluids.

## Cloth and hair simulation

### Cloth

- **Mass-spring**: grid of particles connected by springs.
- **PBD cloth**: position-based constraints for stability.
- **Continuum models**: shell theory for accurate cloth behavior.

### Hair and fur

- **Strand-based**: simulate individual hair strands.
- **Guide hairs**: simulate a subset, interpolate the rest.
- **Shell texturing**: render fur without simulating every strand.

## Destruction and fracture

Destruction simulation breaks objects into fragments:

- **Pre-fractured**: pre-compute fracture patterns; swap intact mesh for fragments.
- **Procedural fracture**: compute fracture at runtime using Voronoi or noise.
- **Physically-based fracture**: stress analysis to determine where objects break.

Games like Red Faction and Battlefield use destruction for environmental interaction.

## Physics engines

### PhysX (NVIDIA)

PhysX is the dominant physics engine, used in Unreal Engine, Unity (optional), and many AAA games. It provides rigid body dynamics, collision detection, soft bodies, cloth, and GPU-accelerated simulation.

### Havok

Havok is a commercial physics middleware used in many AAA games (Assassin's Creed, Halo, Gears of War). It provides robust rigid body dynamics, destruction, and vehicle physics.

### Bullet

Bullet is an open-source physics engine used in many games and simulations. It provides rigid body dynamics, soft bodies, and vehicles.

### Jolt

Jolt is a high-performance physics engine used in Horizon Forbidden West and other modern games. It emphasizes determinism and performance.

### Box2D

Box2D is a 2D physics engine used in many 2D games. It provides rigid body dynamics, joints, and collision detection.

## Integration with game engines

Physics engines integrate with game engines through:

- **Scene integration**: physics objects linked to renderable objects.
- **Fixed timestep**: physics runs at fixed timestep (e.g., 60 Hz) independent of rendering.
- **Collision events**: physics engine reports collisions; game logic responds.
- **Query interface**: raycasts, overlap tests, shape casts for gameplay.

## Physics in film and VFX

Film physics simulation is more complex than games:

- **Higher fidelity**: film requires photorealistic results.
- **Offline simulation**: no real-time constraints; can use expensive algorithms.
- **Artistic control**: simulations are often guided or overridden by artists.
- **Destruction**: elaborate destruction sequences (buildings, vehicles).

VFX physics includes rigid body dynamics, fluids, smoke, fire, debris, and destruction. Tools like Houdini and Maya nCloth provide sophisticated simulation capabilities.

## Emerging trends

- **ML-based physics**: neural networks predicting physical outcomes.
- **Differentiable physics**: physics simulation that can be differentiated for optimization.
- **Real-time ray tracing + physics**: combining visual and physical realism.
- **Quantum computing**: potential for complex simulations (speculative).

## Assessment

Physics engines are the foundation of believable digital worlds. Rigid body dynamics is well-solved; soft bodies, fluids, and destruction remain challenging. The field has evolved from simple collision detection to sophisticated multi-physics simulation. Modern physics engines balance realism, performance, and artistic control. The future lies in ML-accelerated simulation, higher fidelity, and tighter integration with rendering.

## Rigid body dynamics: the mathematics

### State and integration

A rigid body's state is $(\mathbf{x}, \mathbf{q}, \mathbf{v}, \boldsymbol{\omega})$ — position, orientation quaternion, linear velocity, angular velocity. The equations of motion are $\mathbf{F} = m\mathbf{a}$ and $\boldsymbol{\tau} = \mathbf{I}\boldsymbol{\alpha}$, where $\mathbf{I}$ is the inertia tensor. Semi-implicit Euler integration is standard:

$$\mathbf{v}_{n+1} = \mathbf{v}_n + \mathbf{a}_n \Delta t, \qquad \mathbf{x}_{n+1} = \mathbf{x}_n + \mathbf{v}_{n+1} \Delta t$$

The quaternion orientation integrates angular velocity: $\dot{\mathbf{q}} = \tfrac{1}{2}\boldsymbol{\omega} \otimes \mathbf{q}$, then renormalizes to stay on the unit sphere.

### Worked example: bouncing ball

A ball of mass $m$ dropped from height $h$ with restitution $e$: impact velocity $v = \sqrt{2gh}$, rebound velocity $ev$. Energy after bounce is $e^2$ times energy before — at $e = 0.8$, each bounce retains 64% of the energy, so the ball visibly loses height each time. At $e = 0$ the ball sticks (inelastic); at $e = 1$ it rebounds to the same height forever (elastic). Real engines blend restitution per-material: a rubber ball on concrete has high $e$; a lead ball on wood has low $e$; the pair's effective restitution combines both surfaces.

### Inertia tensor and rotational dynamics

The inertia tensor $\mathbf{I}$ is a $3 \times 3$ matrix describing mass distribution. For a sphere it's $\frac{2}{5}mr^2$ times identity; for a box it's diagonal with entries $\frac{1}{12}m(h^2 + d^2)$ etc. Rotational dynamics are richer than linear: torque produces angular acceleration, but the inertia tensor couples axes — a thrown book wobbles because its inertia tensor is anisotropic. Engines approximate complex shapes with primitive or convex-decomposition inertia tensors for speed.

## Collision detection algorithms

### Narrowphase shape pairs

Common narrowphase tests:

| Shape pair | Algorithm | Cost |
|---|---|---|
| Sphere–sphere | distance check | trivial |
| Sphere–box | closest point | low |
| Box–box | SAT (15 axes) | medium |
| Convex–convex | GJK + EPA | medium-high |
| Mesh–mesh | triangle tests via BVH | high |
| Heightfield–mesh | column lookup + tri test | medium |

Convex objects dominate game physics because GJK/EPA handles them efficiently and stably. Concave meshes must be decomposed into convex pieces or approximated; triangle-mesh collision is reserved for static level geometry where the cost is amortized.

### Continuous collision detection (CCD)

At high speeds, a fast bullet can pass through a thin wall between two physics steps — tunneling. CCD solves this by testing the *swept* volume of motion rather than discrete positions: conservative advancement estimates time-of-impact along the trajectory; raycast-based CCD casts a ray along the motion. Games use CCD selectively (bullets, fast projectiles) because it's expensive; alternatives include smaller physics substeps or speculative contacts that create contact before actual penetration.

## Constraint solving in detail

### Sequential impulse method

The standard game physics solver processes constraints in velocity space:

1. Integrate velocities with external forces.
2. For each contact/constraint, compute the impulse needed to satisfy it (non-penetration, friction limits).
3. Apply impulses, warm-starting from the previous frame's impulses.
4. Iterate several times to propagate corrections through constraint chains.

Warm starting — reusing last frame's impulses as the initial guess — dramatically improves convergence for resting contact: stacks of boxes settle faster because the solver doesn't re-derive the supporting impulses each frame.

### Joint types

Physics joints constrain relative motion between bodies:

- **Revolute (hinge)**: rotation about one axis — doors, wheels.
- **Prismatic (slider)**: translation along one axis — pistons, drawers.
- **Spherical (ball-and-socket)**: rotation about a point — shoulders, hips.
- **Distance**: maintain fixed separation — ropes, chains.
- **Fixed**: weld bodies together — compound objects.
- **Gear/rack**: coupled rotation and translation — machinery.

Each joint is implemented as a set of scalar constraints solved by the same machinery as contacts, which is why a ragdoll is just a skeleton of joints plus collision shapes.

## Soft bodies, cloth, and fluids

### Position-Based Dynamics (PBD)

PBD (Müller et al., 2007) replaced force-based integration with direct position constraints:

1. Predict positions: $\mathbf{x}^* = \mathbf{x} + \mathbf{v}\Delta t + \mathbf{a}\Delta t^2$.
2. For each constraint, project positions to satisfy it (distance constraints, volume preservation, collision).
3. Update velocities from position changes: $\mathbf{v} = (\mathbf{x} - \mathbf{x}^*)/\Delta t$.

PBD is unconditionally stable — it cannot explode regardless of timestep — which is why it dominates cloth, soft body, and granular simulation in games. The cost is reduced physical accuracy for stiff materials, which rarely matters perceptually.

### Cloth simulation specifics

Cloth adds bending resistance (neighbors-of-neighbors constraints) and self-collision (cloth shouldn't pass through itself). Self-collision is the expensive part — BVH-accelerated tests between cloth triangles. Games typically limit self-collision to hero characters and use cheaper proxy simulations for crowds.

### Fluid simulation approaches

- **Grid-based (Stable Fluids, FLIP, PIC)**: solve Navier-Stokes on an Eulerian grid; FLIP/PIC add particles for surface detail. Good for large bodies of water and smoke; memory-heavy.
- **SPH**: Lagrangian particles with smoothing kernels; natural free surfaces and splashes; struggles with pressure accuracy.
- **MPM**: particles advect through a grid that solves momentum; handles snow, sand, and phase changes — the method behind "snow that compacts and melts."

Film VFX pushes these methods with massive particle counts and long simulation times; games simplify aggressively — most "water" in games is a shader effect on a flat surface, not a fluid sim.

## Destruction and fracture

### Pre-fractured vs. procedural

- **Pre-fractured**: artists or tools define fracture patterns offline (Voronoi cells, artist-guided chunks). At runtime, intact mesh swaps to pre-computed fragments with precomputed debris. Fast, controllable, but the fracture pattern is fixed.
- **Procedural/runtime fracture**: compute fracture on impact using Voronoi diagrams seeded at the impact point or stress analysis. More flexible — the building breaks differently each time — but expensive and harder to control.

Modern approaches combine both: pre-computed fracture libraries with runtime selection, plus physics-driven fragment simulation. Games like Red Faction (destructible environments) and Battlefield (building collapse) popularized the technique; film achieves it with Houdini's fracture tools at vastly higher fidelity.

## Determinism and reproducibility

Physics determinism — same inputs produce same outputs — matters for:

- **Lockstep netcode**: fighting games and RTS games simulate identically on all machines, sending only inputs.
- **Replay systems**: record inputs, replay simulation for highlights or bug reports.
- **Testing**: deterministic physics enables automated regression tests.

Determinism requires fixed-point or carefully ordered floating-point math, fixed timestep, and no platform-dependent behavior (thread scheduling, GPU variance). Jolt Physics was designed for determinism; most engines don't guarantee it because it constrains optimization.

## Physics in film vs. games

| Aspect | Games | Film/VFX |
|---|---|---|
| Constraint | 16 ms frame budget | hours per frame OK |
| Fidelity | perceptual plausibility | physical accuracy |
| Control | emergent, less controllable | artist-directed |
| Scale | thousands of bodies | millions of particles |
| Iteration | real-time preview | overnight renders |

Film simulation (Houdini, Maya nCloth, Blender) uses the same algorithms but without real-time constraints — FLIP fluids at 100M particles, fracture with stress analysis, cloth with self-collision everywhere. The results feed renderers that add the visual complexity (foam, spray, subsurface scattering) the simulation doesn't compute.

## Exercises

1. Compute the rebound velocity of a ball dropped from 2 m with restitution 0.7. What fraction of energy is lost per bounce?
2. Explain why semi-implicit Euler is stable for stiff springs where explicit Euler explodes. Write the update equations for a mass-spring system.
3. A game has bullets tunneling through walls. Compare three fixes: CCD, smaller substeps, and speculative contacts — cost and effectiveness of each.
4. Design a ragdoll using the joint types described. Which joints for shoulders, elbows, knees, and spine, and why?
5. A cloth sim looks fine but is too slow. List three optimizations, from cheapest to most complex, and their quality trade-offs.

## Further reading

- Eberly, *Game Physics* — the standard game physics textbook.
- Müller et al., "Position Based Dynamics," *J. Visual Communication and Image Representation* (2007).
- Bridson, *Fluid Simulation for Computer Graphics* — the definitive fluid reference.
- PhysX, Havok, Jolt, Box2D documentation — practical engine references.

## Related treatises

`dm-007` covers the engine architecture these physics systems plug into; `dm-005` covers the animation systems that drive and are driven by physics; `dm-009` covers the AI that uses physics queries for navigation and interaction.

## Numerical methods and stability

### Why physics simulation is hard

Physics simulation is numerical integration of coupled differential equations — inherently approximate, and stability is never guaranteed. Three failure modes dominate:

1. **Explosions**: energy added by the integrator causes objects to fly apart. Explicit Euler on stiff springs is the classic cause; semi-implicit Euler and PBD fix it by construction.
2. **Jitter**: contacts oscillate — objects vibrate instead of resting. Caused by insufficient solver iterations, too-large timesteps, or fighting constraints (a joint pulling one way, a contact the other).
3. **Tunneling**: fast objects pass through thin geometry between steps. Fixed by CCD or smaller substeps.

### Timestep selection

The physics timestep trades accuracy for cost:

- **60 Hz (16.7 ms)**: standard for games; stable for most gameplay.
- **120 Hz (8.3 ms)**: better for fast action, ragdolls, stacking; doubles solver cost.
- **240 Hz+**: used for competitive shooters and vehicle sims where precision matters.
- **Variable substeps**: fixed render rate but physics subdivides when needed (e.g., during explosions).

Higher timestep frequency improves stability but costs CPU; games tune it per-scene — a puzzle game stacking boxes needs 120 Hz, an RPG with simple collisions runs fine at 60 Hz.

### Sleeping and islands

Physics engines sleep inactive bodies: an object below a velocity threshold for N consecutive frames stops integrating until disturbed. This isn't just optimization — a pile of 500 boxes at rest would jitter forever without sleep; sleeping lets the solver converge to a stable configuration. Sleep/wake propagates through contact graphs: waking one box in a pile wakes its neighbors. "Islands" are connected components of the contact graph solved independently — a sleeping island costs nothing while an active one gets full solver attention.

## Character and ragdoll physics

### Ragdolls

A ragdoll replaces animated bones with physics bodies and joints: each bone becomes a rigid body with collision shapes, connected by the joint types from the solver section. When a character dies or is knocked out, animation hands off to physics — the body collapses realistically. Quality depends on:

- **Mass distribution**: limbs must have plausible masses or the ragdoll moves unnaturally.
- **Joint limits**: knees bend one way, elbows the other; limits prevent reverse bending.
- **Muscle forces**: motors on joints simulate residual muscle tension — a dead body goes limp, an unconscious one retains some tension.
- **Collision fidelity**: capsule approximations for limbs, convex hulls for torso — detailed enough to interact believably without excessive cost.

### Vehicle physics

Vehicles add complexity: wheels are raycast suspensions with spring forces, engines apply torque through gear ratios, tires model friction circles (combined longitudinal/lateral grip limits). Arcade handling exaggerates grip and response; simulation handles approach physical accuracy at the cost of requiring skill. Most games blend the two — arcade base with simulation assists (traction control, stability control) that players can disable.

## Physics queries and gameplay integration

Physics engines provide query interfaces that gameplay uses constantly:

- **Raycasts**: "is there a wall between me and the enemy?" — line-of-sight checks, shooting, interaction detection.
- **Shape casts**: swept volumes for "will this projectile hit anything?" — better than raycasts for thick projectiles.
- **Overlap tests**: "what's in this trigger volume?" — pickups, damage zones, aggro ranges.
- **Proximity checks**: spatial queries for AI awareness — "any enemies within 20 m?"

These queries run against the physics world state — the same data the solver uses — so gameplay and physics stay consistent. A common bug is querying physics before the step completes, getting stale positions; engines expose explicit "physics state" vs. "render state" to manage this.

## Performance optimization for physics

Physics cost scales with active body count, constraint count, and solver iterations. Optimization strategies:

- **Body sleeping**: the biggest win — static scenes cost ~zero once settled.
- **Shape simplification**: convex hulls and capsules instead of triangle meshes; fewer collision shapes per body.
- **Island solving**: independent contact graphs solve in parallel on multi-core CPUs.
- **Simulation LOD**: distant objects use simpler physics or none (kinematic approximation).
- **Constraint budgeting**: cap solver iterations; accept slightly less accurate stacking for speed.
- **GPU physics**: NVIDIA PhysX GPU mode offloads particle and cloth simulation to CUDA cores; useful for massive particle counts.

## Worked example: estimating physics cost

A scene with 1,000 rigid bodies, 60 Hz, 8 solver iterations. Broadphase with sweep-and-prune: ~O(n log n) per frame ≈ 10k comparisons. Narrowphase on ~50 candidate pairs: ~50 GJK tests ≈ negligible. Solver: 50 contacts × 8 iterations × ~20 constraints each ≈ 8k constraint solves per frame. On a modern CPU core at ~3 GHz, this is ~1–2 ms — well within budget. The same scene with 10,000 bodies and 500 active contacts pushes toward 10–15 ms — now a real cost requiring optimization (sleep, LOD, fewer iterations).
