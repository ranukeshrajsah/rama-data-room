---
id: rob-04
title: "Robot Manipulation and Grasping"
domain: robotics
subdomain: manipulation
abstract: "Manipulation is the ability to grasp and manipulate objects — the core challenge distinguishing robots from vehicles. This treatise covers grasp planning (form/force closure, grasp quality), dexterous manipulation, pick-and-place, tool use, contact-rich manipulation, tactile sensing, learning-based manipulation (imitation, reinforcement learning), and applications in manufacturing, logistics, healthcare, and service robotics."
keywords: [robot manipulation, grasping, grasp planning, dexterous manipulation, pick-and-place, tool use, tactile sensing, imitation learning, reinforcement learning]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Salisbury et al. 1988 grasping, Bicchi & Kumar 2000 robotic grasping, Levine et al. 2018 learning hand-eye coordination, Florence et al. 2022 implicit behavioral cloning, Khandate et al. 2024 dexterous manipulation survey]
evidence_class: widely_accepted_practice
related: [rob-02, rob-03, rob-06]
status: IN PROGRESS
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/04_manipulation.md
document_type: document
last_reviewed: 2026-11-24
---

# Robot Manipulation and Grasping

## 1. The Manipulation Challenge

Manipulation — grasping and moving objects — is what makes robots useful. Unlike locomotion (moving through space), manipulation requires: understanding object properties, planning contact, controlling forces, handling uncertainty. Human hands are extraordinarily dexterous — 27 DOF per hand, tactile sensing, compliant control. Robots lag far behind, though progress is rapid.

Challenges: object diversity (shape, size, weight, material, fragility), occlusion, uncertainty, contact dynamics, real-time control.

## 2. Grasp Planning

### 2.1 Grasp types

- **Power grasp**: wrap hand/fingers around object — stable, secure, for heavy objects.
- **Precision grasp**: fingertips only — delicate objects, tool use.
- **Pinch grasp**: thumb + finger(s) — small objects.
- **Lateral grasp**: fingers oppose thumb from side.
- **Encompassing grasp**: hand cups object.

### 2.2 Grasp quality metrics

- **Force closure**: grasp can resist arbitrary external wrenches — theoretically stable.
- **Form closure**: geometry alone prevents motion — no friction needed (e.g., peg in hole).
- **Grasp wrench space (GWS)**: set of wrenches grasp can resist — quality metrics (epsilon metric, volume).
- **Stability**: grasp maintains contact under disturbances.

### 2.3 Grasp planning approaches

- **Analytical**: compute force closure, optimize grasp quality — requires object model.
- **Sampling-based**: sample grasp candidates, evaluate quality — RRT, PRM variants.
- **Learning-based**: train on grasp data — predict grasp pose from object point cloud/image.
- **Dex-Net**: Berkeley's deep learning grasp planner — trained on 6.7M synthetic grasps, real-world success ~93%.

## 3. Gripper and Hand Design

### 3.1 Parallel jaw grippers

Most common — two fingers oppose each other. Simple, robust, but limited dexterity. Examples: Robotiq 2F-85, OnRobot RG6.

### 3.2 Dexterous hands

Multi-fingered hands with multiple DOF:

- **Shadow Hand**: 24 DOF — highly dexterous, research platform.
- **Allegro Hand**: 16 DOF — commercial, manipulation research.
- **Leap Hand**: low-cost, 16 DOF — accessible research.
- **Humanoid hands**: integrated with humanoid robots — Figure, Tesla Optimus.

Dexterous manipulation requires: finger coordination, tactile feedback, compliance, precise force control.

### 3.3 Specialized grippers

- **Suction grippers**: vacuum — flat/porous objects, pick-and-place.
- **Magnetic grippers**: ferrous objects.
- **Soft grippers**: compliant materials — delicate objects, irregular shapes.
- **Underactuated grippers**: fewer actuators than DOF — adaptive grasping (e.g., Yale T42).

## 4. Pick-and-Place

The most common manipulation task — pick object from location A, place at location B:

### 4.1 Pipeline

1. **Perception**: detect object, estimate pose (6D pose estimation).
2. **Grasp planning**: compute grasp pose (position + orientation).
3. **Motion planning**: plan arm trajectory avoiding obstacles.
4. **Execution**: move to pre-grasp, close gripper, lift.
5. **Placement**: move to target, open gripper, retreat.

### 4.2 Challenges

- **6D pose estimation**: object position + orientation — depth ambiguity, symmetry.
- **Clutter**: objects stacked/occluded — need to reason about accessibility.
- **Precision**: tight tolerances — need accurate calibration, control.
- **Fragile objects**: don't crush — force control, compliance.

### 4.3 Learning-based pick-and-place

- **Behavior cloning**: learn from demonstrations — map observations to actions.
- **Reinforcement learning**: learn by trial-and-error — sparse rewards, sim-to-real.
- **Diffusion policies**: generative policies for manipulation — Chi et al. 2023, state-of-art.

## 5. Dexterous Manipulation

Complex object handling beyond simple grasping:

- **In-hand manipulation**: reorient object within hand — rolling, sliding, finger gaiting.
- **Tool use**: use tools (screwdriver, hammer) — requires understanding tool affordances.
- **Multi-object manipulation**: handle multiple objects simultaneously.
- **Deformable objects**: manipulate cloth, rope, bags — challenging dynamics.

Challenges: high DOF coordination, contact-rich interactions, tactile feedback requirements.

## 6. Contact-Rich Manipulation

Interactions involving sustained contact:

- **Insertion**: peg-in-hole, USB insertion — tight tolerances, contact forces.
- **Wiping, polishing**: maintain contact force while moving.
- **Assembly**: snap-fit, screw fastening — precise force/position control.
- **Push manipulation**: push objects to desired pose — sliding contact.

Approaches: impedance control, force control, learning-based (RL, imitation).

## 7. Tactile Sensing

Touch feedback for manipulation:

- **Force/torque sensors**: measure contact forces at wrist/joints.
- **Tactile sensors**: measure pressure distribution on fingertips — BioTac, GelSight, DIGIT.
- **Applications**: grasp force adjustment, slip detection, texture recognition, contact localization.

Tactile sensing enables: delicate grasping (don't crush), slip detection (re-grip), texture perception, contact-rich manipulation.

## 8. Learning-Based Manipulation

### 8.1 Imitation learning

Learn from human demonstrations:

- **Behavior cloning**: supervised learning on (observation, action) pairs — simple but covariate shift issues.
- **Inverse reinforcement learning (IRL)**: infer reward from demonstrations — learn reward, then RL.
- **Imitation learning advances**: DAgger (interactive), ACT (action chunking transformers), Diffusion Policy — state-of-art ~2023-2024.
- **RT-2, Open X-Embodiment**: large-scale robot learning datasets — foundation models for manipulation.

### 8.2 Reinforcement learning

Learn by trial-and-error reward:

- **Sim-to-real**: train in simulation, deploy on real robot — domain gap challenges.
- **Sample efficiency**: real-world RL expensive — need efficient algorithms.
- **Reward design**: sparse rewards hard to learn — shaped rewards, intrinsic motivation.

### 8.3 Foundation models for manipulation

- **RT-1, RT-2**: Google DeepMind — large models trained on robot data, generalize across tasks/objects.
- **PaLM-E**: embodied multimodal model — vision + language + robot actions.
- **Octo, OpenVLA**: open-source robot foundation models.
- **π0 (Physical Intelligence)**: generalist robot policy — state-of-art generalization.

## 9. Applications

- **Manufacturing**: pick-and-place, assembly, welding, packaging — industrial automation.
- **Logistics/warehouse**: order picking, palletizing, sorting — Amazon, DHL automation.
- **Healthcare**: surgical assistance, rehabilitation, prosthetics.
- **Agriculture**: harvesting, weeding, sorting produce.
- **Service**: hotel room service, restaurant serving, cleaning.
- **Home**: household chores — limited deployment due to cost/reliability.
- **Retail**: shelf stocking, checkout automation.

## 10. Open Problems

- **Dexterity gap**: human hands vastly more dexterous — robot hands/hands lack tactile feedback, compliance.
- **Generalization**: handle novel objects, environments, tasks — foundation models promising.
- **Uncertainty**: manipulation under uncertainty — need robust policies.
- **Data efficiency**: learning manipulation requires lots of data — sim-to-real, foundation models help.
- **Safety**: safe manipulation near humans — force limits, collision avoidance.
- **Cost**: dexterous hands expensive — affordable manipulation needed.
- **Long-horizon tasks**: complex multi-step manipulation — task planning, memory.

## 11. Grasp Mechanics: Wrench Spaces and Contact Models

Force-closure analysis is the mathematical core of grasp planning. Each contact between a finger and the object contributes a wrench (force + moment) that the contact can transmit. For a frictional point contact with Coulomb friction coefficient μ, the contact wrench set is a polyhedral cone: the contact force f must satisfy |f_t| ≤ μ·f_n (tangential force bounded by normal force times friction), and the moment about the contact is r × f for contact position r.

The **grasp wrench space (GWS)** is the Minkowski sum of all contact wrench cones. A grasp has **force closure** if the GWS contains a neighborhood of the origin — equivalently, the grasp can generate arbitrary wrenches to resist any disturbance. Two practical consequences:

- **Two-finger antipodal grasps** achieve force closure only if friction cones overlap appropriately; for μ < 0.5 the required finger spacing grows.
- **Three-finger grasps** with soft-finger contacts (which add a torsional friction moment about the contact normal) achieve force closure more robustly — this is why three-fingered hands dominate dexterous manipulation research.

Quality metrics quantify how "good" a force-closure grasp is. The **epsilon metric** ε is the radius of the largest ball centered at the origin contained in the GWS — the minimum wrench magnitude the grasp can resist in any direction. The **volume metric** measures the size of the GWS. Both require knowing friction coefficients, which vary wildly: rubber on glass μ ≈ 1.0+, polished metal on plastic μ ≈ 0.2-0.4. This is why real grasp planners add safety margins — plan for μ_eff = μ_measured/2.

**Contact models** bridge grasp geometry to control. The point-contact model (used above) ignores contact area. The **soft-finger model** adds a moment about the contact normal bounded by a torsional friction coefficient — enabling in-hand rotation via finger gaiting. The **planning uses of contact**: given a desired object motion (twist), the required contact wrenches follow from the grasp map G (a 6×3n matrix mapping contact forces to object wrench). Force-closure grasps let you solve f = G⁺·w_desired + null-space terms that optimize secondary objectives like minimizing squeezing force.

## 12. Underactuated and Adaptive Hands

Underactuation — fewer actuators than joints — is the dominant design paradigm for affordable dexterous hands. The Yale T42 hand has 4 actuated DOF driving 16 passive joints via tendon routing: when a finger contacts an object, the remaining joints continue closing through mechanical coupling, producing adaptive enveloping grasps. The celebrated design insight: form closure emerges from geometry and tendon routing rather than active control — the hand conforms to the object because the kinematics force it to.

Analysis of underactuated hands uses the **grasp map with passive joints**: contact forces distribute automatically along the tendon-driven kinematic chain. Practically, this means the control problem reduces to choosing actuator positions (or forces) rather than joint trajectories — a much lower-dimensional space. The trade-off: no independent finger control, so in-hand manipulation (reorientation without regrasping) is largely impossible; the hand grasps stably or not at all.

## 13. Learning-Based Manipulation: A Closer Look

**Behavior cloning** trains a policy π(a|o) on demonstration pairs (o_t, a_t). Its fatal flaw is covariate shift: the policy is trained only on states visited by the demonstrator; once it deviates slightly (sensor noise, object moved 1 cm), it enters states never seen in training and errors compound — the classic "cloning a driver who only ever drove on the highway" problem. DAgger fixes this by iteratively querying the expert on states the learner actually visits. **Action chunking** (predicting sequences of 8-16 future actions rather than single steps) dramatically improves temporal consistency — a single predicted action is noisy; a predicted chunk lets the low-level controller smooth the trajectory.

**Diffusion policies** (Chi et al., 2023) represent the action distribution as a denoising diffusion process: training adds Gaussian noise to demonstrated action sequences and learns to reverse it conditioned on observations. This captures multimodal action distributions naturally — "pick the cup" has many valid grasp poses — where regression-based cloning averages them into an infeasible middle. Diffusion Policy achieved state-of-art results on contact-rich tasks (e.g., deformable object manipulation, precision insertion) using only ~50-200 demonstrations, without any reward engineering.

**Foundation models** (RT-2, Open X-Embodiment, π0) scale this further: pretrain on millions of trajectories across hundreds of robot embodiments, then fine-tune on a handful of task demonstrations. The key architectural trick in RT-2: represent robot actions as text tokens, so the vision-language model's pretrained knowledge transfers directly to action prediction. Remaining gaps: these models are slow (several Hz at best), require cloud-scale inference, and still struggle with precise force control — contact-rich tasks remain harder than pick-and-place.

## 14. Evaluation Methodology for Manipulation Systems

Manipulation systems are evaluated along axes that rarely appear in vision benchmarks:

- **Task success rate** over N trials with randomized object poses — the headline metric, but must report variance (Wilson confidence intervals) and conditions (clutter level, object novelty).
- **Cycle time** — seconds per pick-place cycle, amortized including perception and planning latency.
- **Grasp robustness** — fraction of grasps surviving a standardized disturbance test (shake the object, apply 5 N lateral force, lift 30 cm).
- **Generalization gap** — success on training objects vs. held-out objects vs. held-out categories; a system that only works on seen SKUs is a lookup table, not manipulation.
- **Failure taxonomy** — categorize failures (perception miss, bad grasp pose, slip during transport, placement error, planning timeout) to target engineering effort. Published systems typically find perception errors dominate in cluttered scenes while control errors dominate in precision tasks.

A rigorous evaluation also reports **simulation-to-real delta**: performance in sim vs. reality, since many pipelines train in simulation and the gap is itself a metric of system quality.

## 15. Deformable and Granular Manipulation

Rigid-object manipulation is comparatively well understood; deformable objects (cloth, rope, bags, cables) and granular media (rice, sand, powder) break most of the assumptions above. A deformable object's state is infinite-dimensional — you cannot estimate a single 6-D pose. Practical approaches:

- **Keypoint/graph representations:** track a sparse set of material points (cloth corners, rope endpoints) with learned dynamics models, or use differentiable physics simulators (DiffTaichi, NVIDIA Warp) to train policies entirely in simulation and transfer.
- **Learned latent dynamics:** encode the deformable state into a low-dimensional latent (e.g., via an autoencoder on depth images) and plan in latent space — the approach behind several recent cloth-folding and cable-routing systems.
- **Quasi-static assumption:** many deformable tasks (folding, stuffing) are slow enough that dynamics are negligible; treat the object as a sequence of static equilibrium states and plan contact-by-contact.

Granular manipulation is harder still — the "object" is a continuum with jamming transitions. Scoop-and-pour strategies dominate industrial practice; research systems learn sweeping, pinching, and fluidized-bed techniques via RL in simulation with calibrated granular models (e.g., NVIDIA Isaac's granular physics).

## 16. The Sim-to-Real Pipeline in Practice

Most learned manipulation systems train in simulation because real-world data collection is slow and expensive. The sim-to-real gap has several distinct sources, each with a known mitigation:

- **Visual gap:** rendered images differ from real photos (textures, lighting, sensor noise). Mitigations: domain randomization (randomize textures, lighting, camera parameters during training so the policy becomes invariant), photorealistic rendering (NVIDIA Isaac Sim, MuJoCo Menagerie with real scans), and real-to-sim adaptation.
- **Dynamics gap:** simulated contact physics differs from reality — friction coefficients, compliance, and contact solvers are approximations. Mitigations: system identification (fit simulation parameters to real robot data), domain randomization over physical parameters, and tactile/force feedback policies that are less sensitive to exact dynamics.
- **Latency gap:** simulated policies act instantly; real systems have 20-100 ms perception-to-actuation delay. Mitigations: train with action delay in the loop, use action chunking to amortize latency, or predict future states.

The practical recipe that works: train with aggressive domain randomization in a fast simulator (Isaac Sim, ManiSkill, robosuite), validate on 10-50 real-world trials, then fine-tune with real demonstrations or DAgger-style corrections. Reported sim-to-real success rates for pick-and-place now reach 70-90% for trained object categories — far below the >99% needed for lights-out factory deployment, which is why most production manipulation remains scripted rather than learned.

## 17. Exercises

1. **Force closure.** Two point contacts with friction coefficient μ = 0.4 grasp a sphere of radius r. Determine the maximum angular separation between contacts for which force closure is achievable, and sketch the friction cones.
2. **GWS computation.** For a 3-finger grasp on a box, write the grasp map G mapping 9 contact-force components to the 6-D object wrench. Compute the epsilon metric for a symmetric grasp with f_n = 10 N per finger.
3. **Underactuation.** A tendon-driven finger has joints θ1..θ4 coupled by routing ratios 1:1:1:1. Derive the relationship between actuator displacement and joint angles during (a) free motion, (b) contact at joint 2 only. Why does the finger keep closing after contact?
4. **Covariate shift.** Construct a concrete example where a behavior-cloned policy enters an out-of-distribution state after a 2 cm grasp-position error. Propose two fixes beyond DAgger.
5. **Evaluation design.** Design an evaluation protocol for a warehouse pick-place system: specify the number of trials, randomization scheme, metrics, and failure taxonomy. What sample size gives ±5% accuracy on a 90% success rate at 95% confidence?
6. **Diffusion intuition.** Explain why diffusion policies handle multimodal demonstrations better than behavior cloning, using the example of two equally-valid ways to grasp a mug (handle-left vs. handle-right).

## 18. Summary

Manipulation is robotics' core challenge: grasp planning (force/form closure, grasp quality), gripper design (parallel jaw to dexterous hands), pick-and-place pipelines (perception → grasp → motion → execution), dexterous manipulation (in-hand, tool use, deformable objects), contact-rich manipulation (insertion, wiping), tactile sensing, and learning-based approaches (imitation, RL, foundation models). Applications span manufacturing, logistics, healthcare, agriculture. The dexterity gap between human hands and robot grippers remains the key barrier to general-purpose manipulation.

## Appendix A. Case Study: Warehouse Manipulation at Scale

Modern fulfillment centers are manipulation's largest deployment. A typical Amazon fulfillment cell contains hundreds of mobile robots carrying shelves to human pick stations — "goods-to-person" — while fixed robotic arms handle entire totes to sorters. The manipulation itself remains deliberately simple: parallel-jaw grippers, vacuum cups for polybags, and suction for cartons. The engineering challenge is not dexterity but **throughput and reliability**: a cell must process tens of thousands of items per hour with <0.1% error rates, because a mis-sorted item costs more in downstream handling than the robot saved.

The perception stack is correspondingly specialized: overhead cameras localize each tote and item within millimeters; learned detectors classify items into grasp-type categories (rigid box, soft bag, cylindrical, irregular); grasp pose prediction runs on GPU at cell-frame rates. Failure handling is procedural: if confidence is low, the system photographs the item, flags it for human review, and continues — a "human-in-the-loop exception queue" that keeps overall throughput high while bounding error rates. This architecture — high automation with human exception handling — is the dominant pattern in production manipulation today, and it is likely to remain so until learned policies achieve the reliability and generalization to eliminate the exception path.

The economic analysis explains why: a human picker costs roughly $18-25/hour fully loaded and sustains ~100-150 picks/hour; a robotic cell amortized over five years costs a fraction of that per pick but requires 99.9%+ uptime. The break-even favors robots only when exception rates stay below ~1% — every percentage point of human intervention erodes the savings. This is why manipulation research increasingly focuses on the "long tail" of hard cases (deformable bags, irregular items, occluded picks) rather than the easy 80% already automated: the economic value concentrates exactly where the technical difficulty is highest.
