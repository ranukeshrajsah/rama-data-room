---
id: cg-009
title: "Animation: Keyframes, Skeletal Animation, and Motion"
domain: computer_graphics
subdomain: animation
abstract: "The theory and practice of computer animation: animation principles, keyframe interpolation and curves, skeletal animation and skinning, blend shapes, motion capture and retargeting, crowd simulation, and the mathematics of rotations and deformation over time."
keywords: [keyframe animation, skeletal animation, skinning, blend shapes, motion capture, retargeting, animation curves]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Parent — Computer Animation", "Lasseter SIGGRAPH 1987 principles", "Kavan et al. skinning survey", "Motion capture literature", "Games Engine Architecture (Gregory)"]
evidence_class: widely_accepted_practice
related: [cg-001, cg-010]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/33_COMPUTER_GRAPHICS/09_animation.md
document_type: document
last_reviewed: 2026-11-25
---

# Animation: Keyframes, Skeletal Animation, and Motion

Animation gives static geometry life. This treatise covers the mathematical machinery: interpolation curves, rotation handling over time, skeletal deformation, and the production pipelines of film and games.

## 1. Animation Principles

Disney's 12 principles (Lasseter's 1987 SIGGRAPH paper adapted them for computers): squash & stretch, anticipation, staging, straight-ahead vs. pose-to-pose, follow-through & overlapping action, slow in/out, arcs, secondary action, timing, exaggeration, solid drawing, appeal. In CG these translate to technical concerns — arc preservation in interpolation, overlapping action via layered animation curves, timing via curve spacing.

## 2. Keyframe Animation

Animators set poses at key times; the system interpolates between them:

- **Linear interpolation**: constant velocity — mechanical, rarely used alone.
- **Spline interpolation**: Catmull-Rom or Bézier curves through keys — smooth, but can overshoot (unwanted arcs) unless tension is controlled.
- **Animation curves**: each channel (position component, rotation component, morph weight) is a curve editor — animators shape velocity profiles directly; easing (slow-in/out) is standard.

**Rotation interpolation over time** requires care: interpolate quaternions via slerp (constant angular velocity) or nlerp (cheaper, slight speed variation); Euler angles suffer gimbal lock and non-uniqueness (see treatise 01).

## 3. Skeletal Animation

The dominant real-time character animation paradigm:

- **Skeleton**: hierarchy of joints (bones), each with local transform relative to parent — FK propagation composes world transforms down the chain.
- **Skinning**: each vertex has bone weights (usually ≤4 influences); vertex position = Σ w_i · M_bone_i · v in bind pose space. **Linear blend skinning (LBS)** is standard; causes candy-wrapper collapse at extreme bends (volume loss).
- **Improvements**: dual quaternion skinning (preserves volume under rotation), SSDR/candy-wrapper fixes, corrective blend shapes for extreme poses, **pose-space deformation** and **helper joints** for volume preservation.

## 4. Blend Shapes (Morph Targets)

Vertices displaced toward target positions; weights blend between shapes. Used for facial animation (FACS-based blendshape rigs — hundreds of shapes for film faces), corrective shapes, and simple object animation. Composes additively or multiplicatively with skeletal deformation. GPU implementation: per-vertex weighted sum of deltas — trivially parallel.

## 5. Procedural and Physics-Based Animation

- **Procedural**: rules generate motion — walk cycles via inverse kinematics + gait parameters, flocking (boids), procedural locomotion on terrain.
- **Physics-based**: rigid body dynamics, ragdolls (skeleton as constrained rigid bodies — falls, impacts), muscle systems, deep learning controllers (DeepMind's physics character, NVIDIA's adaptive character controllers).
- **Hybrid**: physics for secondary motion (cloth, hair, tails), keyframes for primary performance.

## 6. Motion Capture

Real human motion recorded via optical (marker-based), inertial (IMU suits), or markerless (computer vision) systems. Pipeline:

1. **Capture**: marker positions or IMU orientations at 120–240 Hz.
2. **Solve**: convert marker data to joint rotations — IK solving against skeleton.
3. **Clean**: foot sliding, pops, noise removal.
4. **Retarget**: transfer motion to different skeletons/proportions — rotation-space retargeting, scaling IK targets, or learned retargeting (deep neural nets now handle this).

Markerless mocap (e.g., MediaPipe, Rokoko Vision, DeepMotion) democratized the technology; quality still trails marker-based for film.

## 7. Crowd and Scalable Animation

Thousands of characters need cheap animation:

- **Animation textures/impostors**: bake skeletal animation frames into flipbook textures on billboards — orders of magnitude cheaper.
- **Vertex animation textures (VAT)**: bake vertex positions per frame into textures; GPU morphs mesh — used in games for crowds.
- **Level-of-detail animation**: reduce bones/samples at distance.
- **Procedural crowd variation**: per-instance phase offsets, animation blending randomization.

## 8. Facial Animation

Film faces use hundreds of blendshapes driven by FACS (Facial Action Coding System) or captured performance; games use ~50–150 shapes + bone-driven jaw/eyes. Real-time facial capture (ARKit-style blendshape inference from camera) is now consumer-available.

## 9. Skeletal Math: FK, Skinning, and the Candy-Wrapper Problem

**Forward kinematics** composes local joint transforms down the hierarchy. Joint j has local transform **M**_j (relative to parent); world transform **W**_j = **W**_parent · **M**_j. A vertex bound to bone j with weight w transforms as **v**' = Σ_j w_j · **W**_j · **B**_j⁻¹ · **v** where **B**_j is the bone's bind-pose world transform — the inverse-bind matrix maps the vertex into bone-local space, then **W**_j maps it back out in the posed position.

**Linear blend skinning (LBS)** computes this weighted sum directly. Its failure mode: when a joint rotates 180°, LBS collapses vertices toward the joint center — the "candy-wrapper" effect where a twisted limb loses volume. The math: LBS blends *matrices*, and matrix blending doesn't preserve the rotation's metric properties — blended rotation matrices aren't orthonormal, so lengths shrink. **Dual quaternion skinming** fixes this by blending dual quaternions (which represent rigid transforms) instead of matrices — preserves volume under rotation, standard fix in film and increasingly games. Alternatives: **corrective blend shapes** sculpted per extreme pose, **pose-space deformation** with helper bones, and **example-based** methods that interpolate from a pose library.

**Inverse kinematics** solves the inverse problem — given end-effector target (hand on doorknob), find joint angles. Analytic IK exists for 2-bone chains (law of cosines); general cases use:

- **CCD (cyclic coordinate descent)**: iterate joints from end to root, rotating each to minimize end-effector error — simple, can get stuck in local minima.
- **FABRIK**: forward-and-backward reach — place end effector, then walk the chain backward placing each joint at fixed bone length — fast, robust for chains, struggles with constraints.
- **Jacobian transpose / DLS (damped least squares)**: compute the Jacobian **J** (∂end-effector/∂joint angles), solve **J**Δθ = Δx with damping λ to avoid singularities — the standard for full-body IK and physics-based controllers. Damping is essential: near-stretched legs make **J** singular and undamped solutions explode.

## 10. Animation Curves and Easing

Every animated channel is a function of time; the art is in the curve shape. Common interpolants:

- **Linear**: constant velocity — used for mechanical motion, UI.
- **Smoothstep** s(t) = 3t²−2t³: zero-velocity endpoints, smooth middle — the default "ease in-out".
- **Cubic Bézier easing**: control points define velocity profile — CSS `cubic-bezier(0.25, 0.1, 0.25, 1)` (ease-out) etc.; the web standard.
- **Spring/dynamics**: second-order ODE (stiffness + damping) — overshoot and settle like real physics; used for UI and secondary motion.
- **Perlin noise / FBM**: organic variation — fire, water, idle motion; layered octaves at different frequencies.

**Curve editing**: animators work in dope sheets (key positions) and graph editors (curve shapes). Tangent handles control incoming/outgoing velocity independently — "flat tangents" hold poses, steep tangents snap. Overshoot in spline interpolation is a feature for arcs (jump trajectories) and a bug for mechanical motion — tension parameters control it.

## 11. Retargeting Motion Between Skeletons

Motion capture produces joint rotations for a specific skeleton; retargeting transfers it to another (different proportions, rig). Methods:

- **Rotation-space transfer**: copy local rotations directly — works when skeletons are similar; fails on proportion differences (long arms reach differently).
- **IK-based retargeting**: extract end-effector trajectories (hands, feet) from source, solve IK on target skeleton to match — robust to proportion differences, standard for film (e.g., MotionBuilder's characterization tools).
- **Scaling laws**: adjust joint angles by limb-length ratios — approximate, fast.
- **Learned retargeting**: neural networks map source motion to target skeleton preserving semantics (e.g., GAN-based motion retargeting, recent diffusion models) — handles style transfer and extreme proportion differences.

Foot sliding is the universal retargeting artifact: when target legs are shorter, feet that should plant slide — fixed by IK foot-locking constraints during contact phases.

## 12. Crowd and Scalable Animation: Implementation

At scale, skeletal animation's per-vertex bone-weight blending becomes the bottleneck. Production techniques:

- **Animation textures (VAT)**: bake each frame's deformed vertex positions into a texture; the mesh shader samples position per frame — converts skeletal animation into texture fetch, massively parallel and cache-friendly. Used in Unity's VAT packages, UE's animation budgets.
- **Impostors/billboards**: for distant crowds, render the animated character to a flipbook texture on a camera-facing quad — 1 draw call per character regardless of complexity. Octahedral impostors (two crossed quads) handle 3D rotation cheaply.
- **GPU instancing + LOD**: same animation data, different mesh resolution per distance; bone count reduced for distant LODs (finger bones removed at 50 m).
- **Procedural variation**: per-instance phase offsets and blend weights randomize a shared animation set — 1000 agents with 10 animations look like 10,000 unique crowds.
- **Vertex shader skinning vs. compute**: modern engines do skinning in compute shaders writing to buffers (enables frustum culling before skinning, better cache use) vs. traditional vertex-shader skinning.

## 13. Facial Animation: FACS, Blendshapes, and Capture

Facial animation is the highest-density animation problem — a human face has ~40+ muscles producing subtle, high-frequency motion that viewers read instantly. The production stack:

**FACS (Facial Action Coding System)**: anatomically-based action units (AU1 inner brow raise, AU12 lip corner pull, …) — the standard vocabulary for describing expressions. FACS underlies both manual animation and automated expression analysis.

**Blendshape rigs**: film faces use 500–1000+ corrective blendshapes capturing every muscle combination; game faces use 50–150 primary shapes + bone-driven jaw/eyes/tongue. Shapes are sculpted in wrap-transferred topology so they deform consistently across the mesh. Weights are driven by: keyframed animation, mocap (facial markers or image-based), or procedural muscle simulation ( anatomy-based face models like FACS-based physics).

**Real-time capture**: ARKit/ARCore infer ~50 blendshape weights from a single camera at 30–60 Hz using CNNs; professional systems (Vicon, Light Stage) use multi-camera photometric stereo for pore-level capture. The inference-to-rig mapping is the hard part — captured weights must drive the character's specific blendshape set via learned or artist-tuned mappings.

**Eyes and tongue**: eyeballs are separate rigid bodies with iris textures; gaze direction, blinking (procedural + mocap), and micro-saccades sell realism. Tongue/floor-of-mouth shapes handle speech visemes — viseme animation (mouth shapes for phonemes) is a separate track from emotional performance, layered via priorities.

**Why faces are hard**: the uncanny valley is sharpest here — viewers detect 100 ms errors in eye timing or asymmetric expressions. Secondary dynamics (jiggle, skin sliding) must be simulated or sculpted; pure keyframe faces look dead without them.

## 14. Exercises

1. **FK computation.** A two-joint arm: shoulder at origin, upper arm length 1 rotated 30° about z, forearm length 1 rotated additional 45°. Compute the hand position (assume planar).

2. **LBS failure.** Explain why linear blend skinning collapses volume at 180° joint rotation: show that blending two rotation matrices R₁ and R₂ with w=0.5 doesn't yield a rotation. What property does dual-quaternion blending preserve?

3. **CCD vs. FABRIK.** For a 3-bone chain reaching a target, describe one scenario where CCD gets stuck but FABRIK succeeds, and vice versa.

4. **Easing curve design.** A UI panel should "pop" open with slight overshoot then settle. Sketch the velocity profile and choose an easing function (spring vs. cubic-bezier) — justify.

5. **Retargeting foot slide.** A mocap clip has the actor's foot planted for frames 10–20. Retargeted to a character with 20% shorter legs, explain why the foot slides and how IK foot-locking fixes it.

6. **Crowd LOD.** Estimate the vertex-shader cost: 5000 characters × 20k vertices × 4 bone influences = how many matrix-vector multiplies per frame? How does VAT change this?

## 15. Summary

Animation mathematics reduces to: time-varying transforms, quaternion interpolation for rotations, hierarchical composition for skeletons, and weighted blending (skinning/morphs) for deformation. Production practice layers procedural and physics systems over keyframed performance; mocap provides the motion vocabulary that animators curate and retarget.

## 16. Quaternion Interpolation: Why Not Just Lerp

Rotations live on $SO(3)$, the group of 3D rotations, which is a curved 3-dimensional manifold — you cannot linearly interpolate between two rotations without leaving the manifold and producing non-unit quaternions that no longer represent valid rotations. The correct interpolation is **spherical linear interpolation (slerp)**: for unit quaternions $q_0, q_1$ with dot product $d = q_0 \cdot q_1$,

$$\mathrm{slerp}(q_0, q_1, t) = \frac{\sin((1-t)\theta)}{\sin\theta} q_0 + \frac{\sin(t\theta)}{\sin\theta} q_1, \quad \theta = \arccos(d)$$

This traces the great-circle arc on the unit 3-sphere $S^3$ (quaternions double-cover $SO(3)$: $q$ and $-q$ are the same rotation, so implementations flip the sign of $q_1$ when $d < 0$ to take the short path). When $\theta \to 0$ the formula is numerically unstable ($\sin\theta \to 0$); implementations fall back to normalized lerp, which is fine for small angles.

**Nlerp** (normalized lerp) is cheaper — just lerp and normalize — and nearly identical to slerp for small $\theta$, but its angular velocity is not constant: it speeds up in the middle of the interpolation. For animation curves where constant angular velocity matters (mechanical motion, camera orbits), slerp is required; for skeletal joints where the difference is sub-degree, nlerp's speed is acceptable. The deeper point: quaternion keys in animation curves are not arbitrary — they are points on a manifold, and curve editors must respect the geodesic distance ($\theta$) rather than Euclidean distance when computing tangents and auto-easing.

## 17. Skeletal Skinning: Linear Blend Skinning and Its Failure Modes

Linear blend skinning (LBS) computes each vertex position as a weighted sum of bone-transformed positions:

$$v' = \sum_{i=1}^{k} w_i \cdot M_i \cdot v, \quad \sum w_i = 1$$

where $M_i$ is the bone's world transform and $w_i$ are per-vertex weights (typically $k \le 4$). LBS is fast, GPU-friendly, and handles the vast majority of deformation — but it has a fundamental artifact: **candy-wrapper collapse**. When a joint rotates more than ~90°, the blend of two rotated positions produces a vertex that shrinks toward the joint center, collapsing the limb into a twisted tube. The mathematical reason: LBS interpolates in *position space*, not on the rotation manifold; the blended matrix $\sum w_i M_i$ is not itself a rigid transform, so it includes shear and scale that no bone actually performs.

Fixes fall into two families:

- **Dual quaternion skinning (DQS)**: represent each bone transform as a dual quaternion (rotation + translation in a unified algebra), blend in dual-quaternion space, and convert back. DQS preserves rigidity exactly — no candy-wrapper — at roughly 2× the LBS cost. It is the standard fix in production (used in most game engines and Maya's "dual quaternion" skinning option).
- **Corrective shapes**: model-specific blend shapes that fix known collapse poses (elbow bends, shoulder raises). These are artist-driven, not general, but they handle the cases DQS still misses (muscle bulge, contact deformation).

The practical rule: use LBS for performance-critical crowd animation (the collapse is rarely visible at LOD distance), DQS for hero characters and close-up cinematics, and corrective shapes for extreme poses that break even DQS.

## 18. Motion Retargeting: The Inertialization Problem

Retargeting transfers motion from a source skeleton (mocap actor) to a target skeleton (different proportions). The naive approach — copy joint rotations — fails because joint rotations are defined relative to bone-local frames that differ between skeletons. The correct approach operates in **world space**: compute each joint's world rotation from the source, then solve for the target joint's local rotation that reproduces the same world-space orientation, accounting for the target's different bone lengths and rest pose.

The harder problem is **foot sliding**: even with correct rotations, a target with shorter legs will have feet that penetrate the ground or float above it, because the source's hip height was calibrated for the source's leg length. The fix is **inverse kinematics (IK) foot-locking**: during the stance phase (foot planted), solve a 2-bone IK chain (hip → knee → ankle) to keep the ankle at the planted position while the hip moves; during swing phase, blend back to FK. This is why game animation systems (e.g., Unreal's IK Rig, Unity's Animation Rigging) treat mocap as a *starting point* that requires per-clip cleanup — the mocap provides the motion vocabulary, but IK and constraints enforce physical plausibility.

**Inertialization** is the modern solution to retargeting's temporal artifacts: instead of blending between animation clips with a crossfade (which produces foot sliding and popping), inertialize the *velocity* of each joint — compute the joint's angular velocity in the source clip, then apply that velocity to the target skeleton with a critically-damped spring. This produces seamless transitions without the pop of a hard cut, and it is the technique behind "animation blending" in modern engines (e.g., Motion Matching, which selects the best-matching frame from a database rather than blending clips).

## 19. Exercises (Additional)

7. **Slerp vs. nlerp error.** For a 180° rotation interpolated with nlerp, compute the maximum angular deviation from the true slerp path. At what angle does the deviation exceed 1°? Explain why nlerp is acceptable for joint rotations but not for camera orbits.

8. **LBS candy-wrapper quantification.** A limb segment of length $L$ is skinned 50/50 to two bones that rotate 180° relative to each other. Compute the vertex position after LBS and show it collapses toward the joint. Then compute the same vertex with DQS and show it remains at distance $L$ from the joint — what property of dual quaternions guarantees this?

## 20. Animation Curves: Tangents, Easing, and the Graph Editor

An animation curve maps time to value; its derivative (tangent) controls easing. In the graph editor, a keyframe stores value + in-tangent + out-tangent; the interpolant between keys is typically cubic Hermite:

$$p(t) = h_{00}(u)\,p_0 + h_{10}(u)\,m_0 + h_{01}(u)\,p_1 + h_{11}(u)\,m_1$$

where $u = (t - t_0)/(t_1 - t_0)$, $h_{00} = 2u^3 - 3u^2 + 1$, $h_{10} = u^3 - 2u^2 + u$, $h_{01} = -2u^3 + 3u^2$, $h_{11} = u^3 - u^2$, and $m_0, m_1$ are tangents scaled by the key interval. Hermite interpolation guarantees $C^1$ continuity (position and velocity match at keys) but not $C^2$ (acceleration can jump), which is why mechanical motion needs careful tangent placement — a car accelerating from rest needs an ease-in tangent near zero at the start key.

**Auto-tangents** compute tangents from neighbor keys to produce smooth curves without manual key editing; **weighted tangents** allow asymmetric handles for sharper control. The failure mode is **overshoot**: cubic Hermite can exceed the key values if tangents are too steep, producing a value beyond both endpoints — visible as a limb snapping past its target. Production systems clamp tangents or use monotone cubic interpolation (Fritsch–Carlson) when overshoot is unacceptable.

## 21. Crowd Animation: Level-of-Detail Strategies

A crowd of 10,000 characters cannot each run full skeletal animation — the vertex shader cost alone (10k × 20k vertices × 4 bone influences = 800M matrix-vector multiplies per frame) exceeds any GPU budget. The solution is a **LOD cascade**:

- **Hero characters** (near camera, few): full skeletal animation, DQS skinning, corrective shapes, facial animation.
- **Mid-ground** (dozens): skeletal animation but reduced bone count (fewer fingers, no facial bones), LBS instead of DQS, lower-poly meshes.
- **Background** (hundreds): **vertex animation textures (VAT)** — precompute skeletal animation into a texture where each texel stores a vertex's animated position; the vertex shader just looks up the texture instead of doing bone math. VAT reduces per-frame cost to a texture fetch but requires re-baking for each animation clip.
- **Distant** (thousands): **impostors** — billboards or low-poly proxies with baked animation frames, or GPU-instanced simple meshes with vertex-shader wind/idle motion.

The transition between LODs is the hard part: popping is visible when a character switches representation, so engines use **geomorphing** (blending vertex positions between LOD levels) or **screen-door dithering** (fade via stochastic discard) to hide the transition. The deeper principle: crowd animation is a *budget allocation* problem — spend computation where the player is looking, approximate elsewhere, and make the approximations invisible through distance and motion.
