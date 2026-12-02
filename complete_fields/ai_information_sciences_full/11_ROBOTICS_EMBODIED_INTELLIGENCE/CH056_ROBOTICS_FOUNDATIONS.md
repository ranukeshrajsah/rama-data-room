---
domain_id: AIIS-11-056
title: Robotics Foundations — Kinematics, Dynamics, Control, and Motion Planning
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div09-11
keywords: [robotics, kinematics, dynamics, actuation, sensors, control, motion planning, manipulation, localization, mapping, SLAM]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/11_ROBOTICS_EMBODIED_INTELLIGENCE/CH056_ROBOTICS_FOUNDATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Robotics Foundations — Kinematics, Dynamics, Control, and Motion Planning

## Abstract

Robotics is the engineering discipline concerned with designing, building, and operating robots — machines that sense, decide, and act in the physical world. This chapter covers the foundational technical stack that underlies all robotics: kinematics (the geometry of robot motion), dynamics (the physics of motion and forces), actuation and sensing (the hardware interface), control (feedback regulation of motion), and motion planning (finding collision-free paths). We formalize each layer — forward/inverse kinematics, Lagrangian dynamics, PID and model-predictive control, configuration space planning — and analyze how they compose into the robotics stack. We emphasize that robotics is fundamentally an *integration* discipline: perception feeds state estimation, state estimation feeds planning, planning feeds control, control drives actuation. The chapter identifies key limitations — the sim2real gap, contact-rich manipulation challenges, and the difficulty of robust autonomy — and sets up subsequent chapters on intelligent robotics (CH057), embodied intelligence (CH058), platforms (CH059), and simulation (CH060).

## Keywords

robotics, kinematics, dynamics, actuation, sensors, control, motion planning, manipulation, localization, mapping, SLAM, PID, model predictive control

## 1. Introduction

A robot is a machine that autonomously interacts with its environment through sensing, decision-making, and actuation [ESTABLISHED]. Unlike software agents (Division 10), robots operate in the *physical world* — subject to physics, noise, and irreversibility. This makes robotics fundamentally harder: actions have real consequences, sensors are noisy, and the environment is partially observable and dynamic.

The robotics stack has a canonical layered architecture [ESTABLISHED]:

1. **Perception**: sensors → state estimation (where am I, what's around me?).
2. **Planning**: state + goals → action sequences (what should I do?).
3. **Control**: action sequences → motor commands (how do I move?).
4. **Actuation**: motor commands → physical motion (what actually happens?).

This chapter covers layers 3–4 foundations (kinematics, dynamics, control, motion planning) plus the sensing/localization foundations (SLAM) that feed perception. CH057 covers intelligent robotics (learning, planning with AI); CH058 embodied intelligence; CH059 platforms; CH060 simulation.

## 2. Kinematics

### 2.1 Forward kinematics

Forward kinematics computes end-effector pose from joint angles [ESTABLISHED]. For a serial manipulator with $n$ joints, each joint $i$ contributes a transform $T_i(\theta_i)$ (rotation/translation), and the end-effector pose is:

$$T_{ee} = T_1(\theta_1) \cdot T_2(\theta_2) \cdots T_n(\theta_n)$$

Represented with homogeneous transformation matrices or Denavit-Hartenberg parameters. Forward kinematics is straightforward computation but essential — it's how joint commands map to spatial motion.

### 2.2 Inverse kinematics

Inverse kinematics (IK) computes joint angles for a desired end-effector pose [ESTABLISHED]:

$$\text{IK}: \text{pose}_{ee} \to \theta_1, \dots, \theta_n$$

Challenges: multiple solutions (elbow up/down), no solution (unreachable poses), redundancy (more joints than task dimensions — infinite solutions), and singularities (joint alignments causing loss of mobility). Methods: analytical (closed-form for simple arms), numerical (Jacobian-based iterative), and optimization-based (constrained nonlinear optimization) [ESTABLISHED].

### 2.3 Jacobian and velocity control

The Jacobian $J$ relates joint velocities to end-effector velocity: $\dot{x} = J(\theta)\dot{\theta}$ [ESTABLISHED]. Used for: resolved-rate control (compute joint velocities for desired end-effector velocity), redundancy resolution (null-space projection for secondary objectives like obstacle avoidance), and singularity detection (when $J$ loses rank). The Jacobian pseudoinverse $J^+$ provides least-squares solutions but amplifies errors near singularities.

### 2.4 Denavit-Hartenberg parameters

The Denavit-Hartenberg (DH) convention systematizes forward kinematics: each joint is described by four parameters ($a$ link length, $\alpha$ link twist, $d$ link offset, $\theta$ joint angle) defining a canonical transform between consecutive links [ESTABLISHED]. DH parameters enable compact kinematic modeling and are standard in robotics textbooks and simulation tools. Modified DH conventions improve numerical stability. For parallel mechanisms, closed-chain kinematics, or flexible links, extensions are needed — DH assumes serial rigid links [ESTABLISHED].

## 3. Dynamics

### 3.1 Rigid body dynamics

Robot dynamics describes how forces produce motion [ESTABLISHED]. For a rigid body:

$$M(q)\ddot{q} + C(q, \dot{q})\dot{q} + g(q) = \tau$$

where $M(q)$ is the mass matrix, $C(q,\dot{q})$ Coriolis/centrifugal terms, $g(q)$ gravity, $\tau$ joint torques, $q$ joint positions. This is the *equations of motion* — fundamental for control and simulation.

### 3.2 Lagrangian formulation

Lagrangian dynamics derives equations of motion from energy: $L = T - V$ (kinetic minus potential energy), then $\frac{d}{dt}\frac{\partial L}{\partial \dot{q}} - \frac{\partial L}{\partial q} = \tau$ [ESTABLISHED]. Systematic, handles complex mechanisms, and provides the basis for dynamics simulation and control design.

### 3.3 Actuation

Actuators convert electrical/other energy to mechanical motion [ESTABLISHED]:

- **Electric motors**: DC, stepper, BLDC, servo — dominant in industrial and consumer robots.
- **Hydraulic/pneumatic**: high force/precision — industrial, legacy systems.
- **Series elastic actuators**: spring between motor and load — force control, compliance.
- **Soft actuators**: pneumatic networks, dielectric elastomers — soft robotics (emerging).

Actuator dynamics (torque-speed curves, bandwidth, saturation) must be modeled for accurate control — ideal actuators are a common simplification that fails in practice [ESTABLISHED].

### 3.4 Contact dynamics

Physical interaction introduces contact dynamics — forces at contact points governed by complementarity conditions: either bodies separate (no contact force) or they touch (no penetration) [ESTABLISHED]. Contact is discontinuous (impact), nonlinear (friction), and mode-switching (stick/slip) — making it the hardest part of robot dynamics. Approaches: penalty methods (spring-damper approximation), complementarity formulations (LCP, MP), and learned contact models [EMERGING]. Contact-rich manipulation (insertion, assembly, tool use) remains a grand challenge precisely because contact dynamics are hard to model and control [ESTABLISHED].

## 4. Sensing and State Estimation

### 4.1 Sensor types

Robots sense through diverse modalities [ESTABLISHED]:

- **Proprioceptive**: joint encoders, IMUs, force/torque sensors — internal state.
- **Exteroceptive**: cameras, LiDAR, radar, sonar, tactile — external environment.
- **Contact**: force/torque, tactile arrays, proximity — physical interaction.

Sensor fusion combines modalities for robust estimation — a core robotics challenge [ESTABLISHED].

### 4.2 Sensor fusion

Individual sensors are noisy, biased, and limited; sensor fusion combines them for robust estimation [ESTABLISHED]. Approaches:

- **Kalman filters**: optimal linear fusion for Gaussian noise — EKF (extended) for nonlinear, UKF (unscented) for better approximation.
- **Particle filters**: non-parametric, handles non-Gaussian/multi-modal — SLAM, localization.
- **Factor graphs**: represent estimation as graph optimization — efficient for large problems (SLAM backends: GTSAM, g2o).
- **Deep fusion**: learned sensor fusion — end-to-end learning from raw sensors.

Sensor fusion is essential for robust autonomy — no single sensor suffices in real environments [ESTABLISHED].

### 4.3 Localization and mapping (SLAM)

Simultaneous Localization and Mapping (SLAM) estimates robot pose while building environment map [ESTABLISHED]:

- **Visual SLAM**: camera-based — ORB-SLAM, LSD-SLAM.
- **LiDAR SLAM**: laser-based — Cartographer, LOAM, Hector.
- **Visual-inertial**: camera + IMU fusion — most robust for drones, AR.
- **Multi-sensor**: camera + LiDAR + IMU + wheel odometry — industrial grade.

SLAM is essential for autonomous navigation — the robot must know where it is and what's around it [ESTABLISHED]. Modern SLAM uses factor graphs, particle filters, or learned features; dense neural SLAM is emerging [EMERGING].

## 5. Control

### 5.1 Control hierarchy

Robot control operates at multiple levels [ESTABLISHED]:

- **Joint-level**: motor torque/velocity control — fastest loop (kHz).
- **Task-level**: end-effector pose control — resolved via IK.
- **Trajectory-level**: smooth motion generation — path planning output → smooth trajectories.
- **Whole-body**: coordinated control of all joints — humanoids, mobile manipulators.

### 5.2 PID and classical control

PID control (proportional-integral-derivative) is the workhorse of industrial robotics [ESTABLISHED]: simple, robust, well-understood. Computed torque control uses dynamics model: $\tau = M(q)(\ddot{q}_{des} + K_p e + K_d \dot{e}) + C(q,\dot{q})\dot{q} + g(q)$ — feedback linearization for trajectory tracking. Computed torque assumes accurate dynamics model — model errors degrade performance.

### 5.3 Model Predictive Control (MPC)

MPC optimizes control over a receding horizon: predict future states, optimize control sequence, execute first action, repeat [ESTABLISHED]. Handles constraints (joint limits, obstacles, torque limits), anticipates future — superior to PID for complex tasks. Challenges: computational cost (real-time optimization), model accuracy, and tuning [ESTABLISHED].

### 5.4 Impedance and admittance control

For physical interaction (collaboration with humans, contact tasks), robots need compliant control [ESTABLISHED]:

- **Impedance control**: robot behaves as spring-mass-damper — position commands, force emerges from interaction. $\tau = M(\ddot{x}_{des} + D(\dot{x}_{des}-\dot{x}) + K(x_{des}-x))$.
- **Admittance control**: force commands, position emerges — robot moves in response to measured forces.
- **Hybrid position/force control**: control position in unconstrained directions, force in constrained directions — essential for surface following, assembly.

These enable safe human-robot collaboration (CH057) — robots yield to human force rather than resisting [ESTABLISHED].

### 5.5 Learning-based control

- **Imitation learning**: learn control policies from demonstrations — behavior cloning, DAGGER.
- **Reinforcement learning**: learn policies through trial-and-error — sim2real challenges (CH060).
- **Learning dynamics**: neural networks model dynamics — enable control without analytical models.
- **Residual learning**: learn corrections to model-based controllers — combine model and learning.

## 6. Motion Planning

### 6.1 Configuration space

Motion planning searches in *configuration space* (C-space): each point represents a robot configuration (joint angles) [ESTABLISHED]. Planning finds collision-free paths from start to goal configuration. C-space planning abstracts away kinematics — solve once, apply to any robot with same C-space structure.

### 6.2 Sampling-based planning

- **PRM (Probabilistic Roadmap)**: sample configurations, connect neighbors, search roadmap — good for repeated queries in static environments.
- **RRT (Rapidly-exploring Random Tree)**: grow tree from start toward goal — anytime, handles high dimensions, but suboptimal paths.
- **RRT***: asymptotically optimal variant — converges to optimal path.
- **BIT*, FMT***: improved sampling-based planners — faster convergence.

Sampling-based methods excel in high-dimensional spaces (arm manipulation, mobile robots) where grid methods fail [ESTABLISHED].

### 6.3 Graph search and optimization

- **A*, Dijkstra**: grid/graph search — optimal but suffer dimensionality.
- **Trajectory optimization**: optimize smooth trajectories directly — CHOMP, STOMP, trajectory optimization via direct collocation.
- **Potential fields**: attractive/repulsive fields guide motion — simple but local minima.
- **Learning-based**: neural planners, learned heuristics — emerging [EMERGING].

### 6.4 Manipulation planning

Manipulation adds complexity: grasp selection, contact dynamics, in-hand manipulation [ESTABLISHED]. Task and Motion Planning (TAMP) combines high-level task planning (what to do) with low-level motion planning (how to move) — a key research area (CH057).

### 6.5 Task and Motion Planning (TAMP)

TAMP addresses the gap between abstract task goals ("pick up the cup") and continuous motion (joint trajectories) [ESTABLISHED]. The challenge: task planning operates on discrete symbols (objects, predicates), motion planning on continuous configurations — integrating them requires:

- **Symbolic-geometric interface**: translate task-level actions into motion-level constraints (grasp poses, placement regions).
- **Interleaved search**: alternate task and motion planning when needed — task decisions affect feasibility, motion failures require task replanning.
- **Optimization**: jointly optimize task and motion — mixed-integer, sampling-based, or learning-based.

TAMP is essential for real manipulation — pick-and-place seems simple but requires coordinated reasoning about grasping, obstacles, and dynamics [ESTABLISHED]. Modern TAMP uses learned components (neural grasp synthesis, learned dynamics) combined with classical planning [EMERGING].

## 7. The Robotics Stack in Integration

The layers compose: sensors → state estimation → planning → control → actuation [ESTABLISHED]. Each layer has interfaces: state estimation outputs pose+velocity estimates; planning consumes state+goal, outputs trajectory; control tracks trajectory, outputs motor commands; actuation produces physical motion sensed by sensors — closing the loop. This *perception-action loop* is the essence of robotics autonomy [ESTABLISHED].

### 7.1 Timing and real-time constraints

Different layers operate at different frequencies [ESTABLISHED]: motor control at kHz (torque loops), trajectory tracking at 100s Hz, planning at Hz or slower, high-level task planning at seconds or minutes. This *real-time hierarchy* requires careful design: fast loops must be deterministic and simple; slow loops can be complex and deliberative. Violating timing constraints causes instability, collisions, or task failure — a key engineering challenge [ESTABLISHED].

### 7.2 Failure modes

The integrated stack fails in characteristic ways [ESTABLISHED]:

- **Perception failure**: sensor noise, occlusion, lighting changes → wrong state estimate → wrong plan.
- **Planning failure**: no valid plan found, plan too slow, or plan based on wrong model.
- **Control failure**: tracking error, instability, actuator saturation.
- **Actuation failure**: mechanical failure, unexpected contact, slip.
- **Integration failure**: timing violations, interface mismatches, state inconsistency.

Robust robotics requires fault detection and recovery at every layer — a systems engineering challenge [ESTABLISHED].

## 8. Limitations and Challenges

- **Contact-rich manipulation**: precise manipulation requiring contact (insertion, assembly) remains hard — contact dynamics are complex and hard to model.
- **Sim2real gap**: policies trained in simulation often fail in reality — domain gap, modeling errors (CH060).
- **Robustness**: real environments are adversarial — sensor failures, unexpected obstacles, dynamic agents.
- **Computational constraints**: real-time requirements limit algorithm complexity — embedded platforms have limited compute.
- **Safety**: robots operate near humans — safety constraints, fail-safe mechanisms essential.

## 9. Worked Example: A Pick-and-Place Cycle, Layer by Layer

Trace a 6-DOF arm picking a box from a table and placing it on a conveyor — each layer of §2–§7 instantiated concretely.

### 9.1 Kinematics and inverse kinematics

Forward kinematics composes six joint transforms (§2.1); for a typical industrial arm the DH parameter table yields the end-effector pose as a function of joint vector $q \in \mathbb{R}^6$. The grasp target specifies a desired end-effector pose $(p_{des}, R_{des})$ — position and orientation of the gripper. IK (§2.2) inverts this: for a 6-DOF arm the solution set is generically discrete (elbow-up vs elbow-down branches), and the planner selects among them using secondary criteria — joint-limit margins, manipulability $w = \sqrt{\det(JJ^T)}$, and clearance from known obstacles. A redundancy-resolution pass (§2.3) then projects a null-space objective — e.g., maximizing distance from joint limits — onto the IK solution without disturbing the end-effector pose [ESTABLISHED]. Near singularities (wrist fully extended), the pseudoinverse $J^+$ amplifies joint velocities; practical controllers clamp or damp the inverse (§2.3), trading tracking precision for stability — a trade-off documented since the resolved-rate literature [ESTABLISHED].

### 9.2 Dynamics and control

The dynamics equation $M(q)\ddot{q} + C\dot{q} + g = \tau$ (§3.1) evaluated at the current configuration yields the feedforward torque; computed-torque control (§5.2) adds feedback:

$$\tau = M(q)\left(\ddot{q}_{des} + K_p e + K_d \dot{e}\right) + C(q,\dot{q})\dot{q} + g(q)$$

with $e = q_{des} - q$. If the identified model is accurate, this linearizes the closed-loop dynamics to a decoupled second-order system per joint — gains tuned independently [ESTABLISHED]. Model error — payload mass uncertainty, friction stiction, joint backlash — appears as residual disturbance; integral action or disturbance observers compensate. For contact-rich phases (grasping, placing), the controller switches to impedance mode (§5.4): rather than commanding position, it commands a virtual spring-mass-damper $\tau = M(\ddot{x}_{des} + D(\dot{x}_{des} - \dot{x}) + K(x_{des} - x))$, so contact forces produce compliant yielding rather than position fighting — essential when the box rests on a slightly compliant conveyor [ESTABLISHED].

### 9.3 Motion planning

The pick trajectory is planned in C-space (§6.1): a 6-dimensional joint space where each point is a configuration. RRT (§6.2) grows a tree from the current configuration toward the pre-grasp pose, checking edge validity by forward kinematics + collision detection against the voxelized scene; an RRT-Connect variant connects from the goal simultaneously, roughly halving planning time in practice [ESTABLISHED]. Because pick-and-place repeats constantly, a PRM roadmap (§6.2) built once per workcell amortizes planning cost — the standard industrial pattern: spend minutes building the roadmap offline, query it in milliseconds online [ESTABLISHED]. The output path is then time-parameterized into a smooth trajectory (§5.1, trajectory-level) satisfying velocity and acceleration limits — typically via TOPP-RA or trapezoidal profiles — before the joint-level loops execute it.

### 9.4 Sensing and state estimation

During execution, joint encoders give configuration directly; the end-effector pose is fused from forward kinematics plus a wrist-mounted force/torque sensor and, for mobile bases, SLAM (§4.3). Visual servoing refines the final approach: camera feedback corrects the end-effector pose in closed loop when the box's exact location deviates from the model — the perception-action coupling of CH058 §3.2 instantiated in a classical control loop [ESTABLISHED].

### 9.5 Where it fails

This clean pipeline fails at its joints: the object model may be wrong (box is deformable, not rigid — contact dynamics of §3.4 dominate); the conveyor may have moved (state estimate stale — monitoring from CH052 applies); the grasp may slip mid-transport (tactile feedback absent on position-controlled arms). Each failure maps to a layer: perception → wrong target; planning → infeasible or colliding path; control → tracking error or instability; actuation → slip, saturation, mechanical fault (§7.2). Robust industrial cells mitigate by constraining the environment — structured lighting, fixtured parts, guarded zones — rather than by making any single layer perfect [ESTABLISHED]. This is the deep lesson of the robotics stack: reliability is a *systems* property, purchased through environmental design as much as algorithmic sophistication.

### 9.6 Singularity and redundancy resolution, numerically

Near a wrist singularity — elbow fully extended, arm near-straight — the Jacobian $J$ loses rank: $\det(JJ^T) \to 0$, and the pseudoinverse $J^+$ amplifies joint-velocity commands without bound (§2.3). Concretely, if the task requires end-effector velocity $\dot{x} = (0.1, 0, 0)$ m/s near singularity and the smallest singular value of $J$ is $\sigma_{min} = 0.01$, the required joint velocity along the weak direction scales as $\dot{\theta} \sim \dot{x}/\sigma_{min} = 10$ rad/s — likely exceeding actuator limits and exciting unmodeled dynamics [ESTABLISHED]. Damped least-squares IK replaces $J^+$ with $(J^TJ + \lambda^2 I)^{-1}J^T$: the damping factor $\lambda$ trades tracking accuracy for stability — small near well-conditioned configurations, large near singularities. This is the standard industrial solution; adaptive $\lambda$ (scaled by proximity to singularity) is an active refinement [ESTABLISHED].

Redundancy resolution (§2.3) adds a second layer: for a 7-DOF arm with a 6-DOF task, the null space of $J$ has dimension ≥1, allowing secondary objectives — obstacle avoidance, joint-centering, manipulability maximization — projected without affecting end-effector motion: $\dot{q} = J^+\dot{x} + (I - J^+J)\dot{q}_{null}$ [ESTABLISHED]. The null-space projector $(I - J^+J)$ is the mathematical expression of "do the secondary thing without disturbing the primary task" — elegant, but it fails near singularities where $J^+J \ne I$ [ESTABLISHED].

### 9.7 Impedance vs admittance: a worked contrast

The two compliant-control paradigms (§5.4) differ in what is commanded [ESTABLISHED]:

- **Impedance control** commands *position*, measures *force*: the robot behaves as a virtual mass-spring-damper; when a human pushes, position deviation generates restoring force. Good for stiff robots with accurate position control; the human feels the robot's virtual impedance.
- **Admittance control** commands *force*, measures *position*: the robot moves in response to measured force via an admittance model $M\ddot{x} + D\dot{x} + Kx = F_{ext}$. Good for force-controlled or series-elastic robots; the human feels a more natural interaction.

For a polishing task — maintaining consistent contact force on a curved surface — hybrid position/force control (§5.4) is required: position-controlled normal to the surface is impossible (surface geometry unknown a priori), so force is controlled in the normal direction while position is controlled tangentially. This mixed-mode control is the standard solution for contact-rich tasks and the reason §3.4 calls contact "the hardest part of robot dynamics" — the controller must simultaneously regulate motion and force in different subspaces [ESTABLISHED].

### 9.8 Timing budget example

A real-time control stack allocates loop rates by timescale (§7.1): current/torque loop at 10 kHz (100 µs period — must complete within the period on embedded hardware), velocity loop at 1 kHz, position/trajectory tracking at 200 Hz, SLAM at 10–30 Hz, task planning at 1 Hz or slower [ESTABLISHED]. The 10 kHz loop has ~50 µs of compute budget after I/O — enough for PID or computed-torque on a 6-DOF arm, *not* enough for MPC or learned policies. This is why the hierarchy exists: fast loops are simple and deterministic; intelligence lives in the slow loops where compute is affordable. Violating this — running a neural network at the torque loop — introduces jitter that destabilizes the system; the architecture enforces a separation of timescales that is as much about schedulability as about control theory [ESTABLISHED].

## 10. Conclusion / Synthesis

Robotics foundations provide the technical substrate for embodied intelligence: kinematics gives motion geometry, dynamics gives physics, control gives regulation, sensing gives perception, planning gives decision-making. These classical techniques remain essential even as learning-based methods emerge — modern robots combine model-based control (reliable, interpretable) with learned components (flexible, adaptive). The robotics stack is a *systems* discipline: success requires integrating perception, planning, control, and actuation robustly — the whole is harder than the sum of parts. This chapter sets up CH057 (intelligent robotics — AI methods), CH058 (embodied intelligence — cognition), CH059 (platforms — specific robots), and CH060 (simulation — testing in virtual worlds).

## Cross-References

- Chapter 57 (Intelligent Robotics; AIIS-11-057) — AI/learning methods for robotics
- Chapter 58 (Embodied Intelligence; AIIS-11-058) — cognition, affordances, developmental robotics
- Chapter 59 (Robotics Platforms; AIIS-11-059) — specific robot types and applications
- Chapter 60 (Simulation and Sim2Real; AIIS-11-060) — simulation, digital twins, sim2real
- Division 03 (Classical AI) — planning, search, control theory
- Division 04 (Machine Learning) — RL, imitation learning
- Division 05 (Deep Learning) — neural networks for perception/control
- Division 08 (Computer Vision) — visual perception for robots
- Division 10 (Agents) — agent architectures applied to robots

## References / Further Reading

- Craig, J. J. (2005). *Introduction to Robotics: Mechanics and Control* (3rd ed.). Pearson.
- Siciliano, B., & Khatib, O. (eds.) (2008). *Springer Handbook of Robotics*. Springer.
- Spong, M. W., Hutchinson, S., & Vidyasagar, M. (2006). *Robot Modeling and Control*. Wiley.
- LaValle, S. M. (2006). *Planning Algorithms*. Cambridge.
- Kavraki, L. E., et al. (1996). "Probabilistic Roadmaps for Path Planning." *IEEE Transactions on Robotics*.
- Karaman, S., & Frazzoli, E. (2011). "Sampling-based Algorithms for Optimal Motion Planning." *IJRR*.
- Rawlings, J. B., Mayne, D. Q., & Diehl, M. (2017). *Model Predictive Control: Theory, Computation, and Design*. Nob Hill.
- Thrun, S., Burgard, W., & Fox, D. (2005). *Probabilistic Robotics*. MIT Press.
- Cadena, C., et al. (2016). "Past, Present, and Future of Simultaneous Localization and Mapping." *IEEE Transactions on Robotics*.
- Kuffner, J. J., & LaValle, S. M. (2000). "RRT-Connect: An Efficient Approach to Single-Query Path Planning." *ICRA*.
- Tedrake, R. (2024). *Underactuated Robotics*. MIT Course Notes.
- Lynch, K. M., & Park, F. C. (2017). *Modern Robotics*. Cambridge.
