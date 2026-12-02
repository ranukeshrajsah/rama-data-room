---
id: rob-02
title: "Robot Kinematics: Forward and Inverse Kinematics"
domain: robotics
subdomain: kinematics
abstract: "Kinematics studies robot motion without considering forces — the relationship between joint configurations and end-effector pose. This treatise covers forward kinematics (joint angles to end-effector position/orientation), inverse kinematics (desired pose to joint angles), Denavit-Hartenberg parameters, Jacobians and velocity relationships, singularities, redundancy resolution, numerical methods, and applications in motion planning and control."
keywords: [robot kinematics, forward kinematics, inverse kinematics, DH parameters, Jacobian, singularity, redundancy, robot arm, kinematic chain]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Craig Introduction to Robotics, Siciliano & Khatib Handbook of Robotics, Spong Robot Modeling and Control, Denavit & Hartenberg 1955]
evidence_class: mathematically_proven
related: [rob-01, rob-03, rob-04]
status: IN PROGRESS
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/02_kinematics.md
document_type: document
last_reviewed: 2026-11-24
---

# Robot Kinematics: Forward and Inverse Kinematics

## 1. Kinematic Chains and Frames

Robot kinematics describes how joint configurations determine end-effector pose (position + orientation). A serial manipulator is a chain of rigid links connected by joints — each joint allows motion (revolute/rotary or prismatic/sliding). Kinematic analysis assigns coordinate frames to links and computes transformations between them.

Degrees of freedom (DOF): number of independent motions. A rigid body in 3D has 6 DOF (3 position + 3 orientation). Most robot arms have 6-7 DOF — 6 for positioning/orienting end-effector, 7th for redundancy (elbow singularity avoidance, obstacle avoidance).

## 2. Forward Kinematics (FK)

Compute end-effector pose from joint angles — unique solution (for given joint configuration).

### 2.1 Homogeneous transformations

Pose of frame B relative to frame A represented by 4×4 homogeneous transformation matrix:

```
T = [R  p]
    [0  1]
```

where R = 3×3 rotation matrix, p = 3×1 translation vector. Composing transformations: T_AB · T_BC = T_AC.

### 2.2 Denavit-Hartenberg (DH) parameters

Standard method for serial chains — each joint gets 4 parameters:

- **a**: link length — distance along common normal between joint axes.
- **α**: link twist — angle between joint axes.
- **d**: link offset — distance along joint axis.
- **θ**: joint angle — rotation about joint axis (variable for revolute, fixed for prismatic).

DH convention: assign frames per rules → read parameters → compute transformation matrices → multiply along chain.

### 2.3 Modified DH and other conventions

- **Modified DH**: different frame assignment — sometimes cleaner for certain geometries.
- **Product of Exponentials (PoE)**: screw theory formulation — elegant for complex chains, used in modern robotics.
- **URDF**: standard robot description format — joint/link parameters for simulation and control.

### 2.4 Example: 2-link planar arm

Simple case: two revolute joints, links length L1, L2.

- Joint 1 angle θ₁, joint 2 angle θ₂.
- End-effector position: x = L1·cos(θ₁) + L2·cos(θ₁+θ₂), y = L1·sin(θ₁) + L2·sin(θ₁+θ₂).
- Orientation: φ = θ₁ + θ₂.

FK is straightforward — multiply transformation matrices or use analytical formulas.

## 3. Inverse Kinematics (IK)

Compute joint angles for desired end-effector pose — harder problem:

- **Multiple solutions**: elbow-up vs. elbow-down, wrist flip — discrete solution families.
- **No solution**: target outside workspace or singular configuration.
- **Infinite solutions**: redundant robots (7+ DOF) — null space of solutions.

### 3.1 Analytical IK

Closed-form solutions — derive equations, solve analytically:

- **Geometric methods**: trigonometry, law of cosines — works for simple arms.
- **Algebraic methods**: solve polynomial equations — Pieper's criterion: 6-DOF arms with three consecutive intersecting axes have closed-form solutions.
- **Examples**: PUMA, Stanford arm have analytical IK — fast, exact.

Advantages: fast, exact, reveals solution structure. Disadvantages: complex derivation, robot-specific, doesn't scale to arbitrary kinematics.

### 3.2 Numerical IK

Iterative optimization — minimize pose error:

- **Jacobian transpose/pseudoinverse**: Δq = J⁺·Δx — iterative updates until convergence.
- **Damped least squares**: (JᵀJ + λI)⁻¹Jᵀ — handles singularities better.
- **Gradient descent on pose error**: minimize ||T_current - T_desired||².
- **Optimization-based**: formulate as constrained optimization (joint limits, obstacle avoidance).

Advantages: general (any kinematics), handles constraints naturally. Disadvantages: iterative (slower), local minima, may not converge.

### 3.3 Redundancy resolution

For redundant robots (DOF > 6), infinite IK solutions — select best via null-space projection:

- **Joint limit avoidance**: stay away from limits.
- **Singularity avoidance**: maximize manipulability.
- **Obstacle avoidance**: keep joints away from collisions.
- **Energy minimization**: minimize joint torques/energy.
- **Secondary tasks**: maintain camera view, avoid joint limits.

Null-space projector: q̇ = J⁺·ẋ + (I - J⁺J)·q̇_null — primary task + secondary objectives.

## 4. The Jacobian

Relates joint velocities to end-effector velocity:

```
[ẋ]   [J] [q̇]
[ẏ] = [J] [q̇]
[ż]   [J] [q̇]
[ωx]  [J] [q̇]
[ωy]  [J] [q̇]
[ωz]  [J] [q̇]
```

6×n Jacobian matrix (n = number of joints). Computed analytically or via automatic differentiation.

### 4.1 Jacobian uses

- **Velocity kinematics**: q̇ = J⁻¹·ẋ (square, non-singular) or J⁺·ẋ (redundant/least-squares).
- **Singularity detection**: det(J) = 0 or small singular values → singular configuration (lost DOF).
- **Manipulability**: w = √(det(JJᵀ)) — measure of dexterity; maximize for good performance.
- **Force mapping**: τ = Jᵀ·F — joint torques for end-effector force.
- **IK**: iterative IK uses Jacobian for updates.

### 4.2 Singularities

Configurations where Jacobian loses rank — robot loses ability to move in certain directions:

- **Wrist singularity**: wrist joints align — can't rotate end-effector about certain axis.
- **Elbow singularity**: arm fully extended — can't move radially.
- **Shoulder singularity**: arm pointing straight up/down.

At singularities: infinite joint velocities for finite end-effector velocity, loss of control authority. Avoid via manipulability maximization, damping, redundancy resolution.

## 5. Forward vs. Inverse Kinematics Comparison

| Property | Forward Kinematics | Inverse Kinematics |
|----------|-------------------|-------------------|
| Input | Joint angles | Desired pose |
| Output | End-effector pose | Joint angles |
| Solution | Unique | Multiple/none/infinite |
| Difficulty | Easy (matrix multiplication) | Hard (optimization) |
| Uses | Simulation, control, Jacobian | Trajectory planning, control |

## 6. Kinematic Modeling Tools

- **URDF**: XML format describing robot links/joints — standard for ROS, simulation.
- **Pinocchio, RBDL**: rigid body dynamics libraries — fast FK/IK/Jacobian.
- **IKFast**: analytical IK code generator — creates fast closed-form IK solvers.
- **MoveIt**: motion planning framework — IK, planning, control integrated.
- **MATLAB Robotics Toolbox**: education/research prototyping.

## 7. Applications

- **Trajectory planning**: compute joint trajectories for desired end-effector paths.
- **Control**: Jacobian-based resolved-rate control, computed torque.
- **Calibration**: estimate kinematic parameters from measurements — improve accuracy.
- **Workspace analysis**: determine reachable space, dexterous workspace.
- **Singularity avoidance**: plan paths avoiding singular configurations.
- **Robot design**: optimize link lengths, joint placement for workspace/dexterity.

## 8. Open Problems

- **Soft robots**: continuum mechanics — infinite DOF, hard to model kinematically.
- **Calibration**: real robots deviate from nominal kinematics — parameter identification.
- **Real-time IK**: fast IK for high-frequency control — GPU acceleration, learned IK.
- **Constraint handling**: IK with obstacles, joint limits, torque limits — complex optimization.
- **Humanoid robots**: high DOF (30+) — complex kinematics, whole-body control.

## 9. Worked Example: Complete DH Analysis of a 3-DOF Arm

To make the DH procedure concrete, consider a planar 3R arm — three revolute joints with parallel axes, links of length L1, L2, L3, all joint offsets zero. Using the standard DH convention (frame i attached to link i, z_i along joint axis i+1):

| Joint i | a_i | α_i | d_i | θ_i |
|---------|-----|-----|-----|-----|
| 1 | L1  | 0   | 0   | θ1  |
| 2 | L2  | 0   | 0   | θ2  |
| 3 | L3  | 0   | 0   | θ3  |

With α = 0, each link transform reduces to a 2D rotation-plus-translation:

```
T_i = [cosθ_i  -sinθ_i   a_i·cosθ_i]
      [sinθ_i   cosθ_i   a_i·sinθ_i]
      [0        0        1          ]
```

Multiplying T1·T2·T3 gives the end-effector position:

```
x = L1·cosθ1 + L2·cos(θ1+θ2) + L3·cos(θ1+θ2+θ3)
y = L1·sinθ1 + L2·sin(θ1+θ2) + L3·sin(θ1+θ2+θ3)
```

This is exactly the position of a planar arm — each successive link's contribution is rotated by the cumulative joint angles. The same table structure extends to spatial arms: an elbow manipulator like the PUMA 560 requires 6 rows where α values of ±90° encode the orthogonal joint axes, and the end-effector frame is attached after the wrist. A common pitfall is frame assignment: the DH rules require z_i coincident with joint axis i+1 (or i, depending on convention) and x_i along the common normal between consecutive axes. Violating these produces matrices that compose correctly but encode a different physical robot — always validate FK against a known configuration (e.g., all-zeros joint angles should give a known end-effector pose).

## 10. Jacobian Derivation and Damped Least Squares

For the 2R planar arm, derive J explicitly. Position p = (x, y) as functions of θ1, θ2. Differentiate with respect to time:

```
ẋ = ∂x/∂θ1·θ̇1 + ∂x/∂θ2·θ̇2
```

Working through the partial derivatives yields the classic result:

```
J = [-L1·sinθ1 - L2·sin(θ1+θ2)   -L2·sin(θ1+θ2)]
    [ L1·cosθ1 + L2·cos(θ1+θ2)    L2·cos(θ1+θ2) ]
```

So [ẋ; ẏ] = J·[θ̇1; θ̇2]. For resolved-rate control, given a desired end-effector velocity v_d, the joint velocities are θ̇ = J⁻¹v_d — provided J is nonsingular. At full extension (θ2 = 0), J becomes rank-deficient: the arm cannot move radially outward, only tangentially.

**Damped least squares (DLS)** replaces the exact inverse with

```
θ̇ = Jᵀ(JJᵀ + λ²I)⁻¹ v_d
```

where λ is a damping factor. As λ → 0, DLS approaches the pseudoinverse; as λ grows, joint velocities shrink near singularities instead of exploding. The trade-off: DLS introduces steady-state error — the damped solution does not exactly achieve v_d — which is why λ is often scheduled (small normally, large near singularities, computed from the smallest singular value of J). A practical rule: λ² = λ0² · (1 - w) where w is a manipulability-weighted blend; or use the dynamically consistent inverse Jᵀ(JJᵀ + λ²I)⁻¹ with λ chosen by Levenberg-Marquardt-style adaptation based on the residual error.

**Numerical IK pseudocode** (Jacobian transpose with step-size control):

```
repeat
    T_cur = FK(q)
    e = pose_error(T_cur, T_desired)   # 6-vector
    if ||e|| < tol: break
    J = geometric_jacobian(q)
    dq = J⁺ · e                          # damped pseudoinverse
    q = q + α·dq                         # α ∈ (0,1] line search
    q = clamp_to_joint_limits(q)
until max_iter
```

Failure modes to engineer around: local minima (add random restarts or use multiple seeds), joint-limit violations (project onto feasible set each iteration), and orientation singularities (weight position vs. orientation error terms in e).

## 11. Product of Exponentials Formulation

An alternative to DH that is often cleaner for redundant and mobile robots: the Product of Exponentials (PoE) formula represents each joint as a screw axis. The forward kinematics becomes

```
T(q) = e^{[S1]q1} · e^{[S2]q2} · ... · e^{[Sn]qn} · M
```

where [Si] is the 4×4 matrix representation of the screw axis of joint i (a twist: angular velocity ω and linear velocity v = -ω×q_axis for revolute joints), qi is the joint variable, and M is the home configuration of the end-effector. The Jacobian columns are obtained directly: J_i = Ad_{e^{[S1]q1}...e^{[S_{i-1}]q_{i-1}}} · S_i, the screw axis S_i transformed into the current configuration by the adjoint of the preceding transforms. PoE handles arbitrary joint orderings, parallel axes, and mobile bases without frame-assignment conventions, and its space Jacobian feeds directly into operational-space control. Modern libraries (Pinocchio, RBDL) compute FK and Jacobians in microseconds via spatial algebra rather than 4×4 matrix chains.

## 12. Kinematic Calibration and Parameter Identification

Nominal kinematic models almost never match physical robots. Manufacturing tolerances, gearbox compliance, thermal expansion, and wear introduce errors that accumulate along the chain — an industrial arm with ±0.05 mm repeatability can still have ±1-2 mm absolute pose accuracy because of kinematic parameter errors. The fix is **kinematic calibration**: estimate the true DH (or PoE) parameters from measured end-effector poses.

The procedure: command the robot through N diverse configurations spanning the workspace (typically 50-200 poses, well-distributed to excite all parameters), measure end-effector position with an external system (laser tracker, coordinate measuring machine, or a calibrated camera), then solve the nonlinear least-squares problem min Σ||FK_measured(q_i) − FK_model(q_i; p)||² over the parameter vector p. Identifiable parameters are those that affect end-effector pose observably; some parameters are unobservable or correlated (e.g., a link twist α and the adjacent joint offset d can trade off) and must be fixed or regularized. Reported accuracy improvements are typically 3-10×: absolute accuracy improves from millimeters to sub-millimeter levels.

Calibration also extends to **joint-level** effects: encoder offsets (zero-position error), gear backlash (hysteresis in the joint angle vs. actual link angle), and compliance under load (joint deflection proportional to torque). Modern high-performance controllers model these as additional states — a deflection δ = C(q)·τ estimated online and added to the FK output.

## 13. Kinematics of Mobile and Floating Bases

Serial-arm kinematics generalizes to mobile robots by attaching a base transform. A mobile manipulator's end-effector pose is T_base→world · T_base→arm(q). When the base is non-holonomic (differential drive, car-like), the admissible base velocities lie in a constrained distribution — this couples kinematics to planning (the non-holonomic constraint is why car-like robots cannot turn in place). For aerial and legged robots the "base" itself is a floating body with six DOF estimated by the state estimator; kinematics then operates in a moving frame and the Jacobian picks up additional terms from base motion (the "spatial" vs. "body" Jacobian distinction in spacecraft and quadrotor control).

Redundant mobile manipulators add another layer: the null space now contains both arm redundancy and base mobility — the robot can reposition its base to extend reach rather than just reconfigure joints. Whole-body control resolves the coupled problem by prioritizing tasks (balance > end-effector pose > posture) through weighted pseudoinverse hierarchies.

## 14. Singularities and Manipulability Quantified

Singularity analysis deserves a quantitative treatment because it determines real task feasibility. The **manipulability ellipsoid**: for a given configuration, the set of end-effector velocities achievable with unit joint-velocity norm (||q̇|| = 1) is an ellipsoid whose principal axes are the right singular vectors of J, with semi-axis lengths equal to the singular values σ1 ≥ σ2 ≥ ... ≥ σ6. A spherical ellipsoid (all σ equal) means the robot moves equally well in all directions — the ideal "isotropic" configuration. Real arms are highly anisotropic: near full extension, σ_min → 0 and motion along the arm axis nearly stops.

The **manipulability measure** w = √det(JJᵀ) = σ1·σ2·...·σ6 collapses this to a scalar, but it has known flaws — it can be large in configurations that are actually poor (it rewards volume, not isotropy). The **Yoshikawa measure** and **condition number** κ = σ1/σmin are alternatives; κ directly captures directional distortion. In practice, planners maximize a composite: w subject to κ < threshold, or maximize the minimum singular value σmin (maximin dexterity) which directly optimizes worst-case directional capability.

**Singularity escape strategies** in operational systems: (1) redundancy resolution — the null-space projector pushes joints away from singularities while tracking the primary task; (2) trajectory re-planning — detect approaching singularity via σmin monitoring and reroute through configuration space; (3) task decomposition — break a motion into segments that avoid the singular region; (4) hardware — choose arm geometries (offset wrists, elbow designs) that push singularities outside the workspace of interest. Note that some singularities are unavoidable: the classic example is a 6-DOF arm needing to reach directly overhead — no joint trajectory exists that keeps full orientation authority at that pose; the correct engineering response is to redesign the task (approach from the side) rather than fight the mathematics.

## 15. Exercises

1. **DH parameters.** Assign DH parameters for a SCARA robot (three parallel vertical revolute joints, one prismatic joint). Write the transform chain and give the closed-form FK for the end-effector.
2. **Jacobian by hand.** Derive the 3×2 position Jacobian for the 3R planar arm in Section 9. Determine at which joint configurations the arm loses the ability to produce end-effector velocity in some Cartesian direction (i.e., where the 2×3 position Jacobian drops to rank 1).
3. **DLS analysis.** For the 2R arm at θ = (0, 0) (full extension), compute J, its singular values, and the damped joint velocities for v_d = (1, 0) m/s with λ = 0.1. Repeat with λ = 0.5 and explain the difference.
4. **IK by optimization.** Implement numerical IK for the 3R arm targeting p_d = (1.5, 0.5, φ_d = 0.3 rad). Use damped least squares with 100 iterations. Report convergence, final error, and the joint solution found. Then add a joint-limit penalty and observe the trajectory.
5. **Singularity escape.** A 6-DOF arm reports det(J) ≈ 10⁻⁶ near a target pose. Propose three distinct strategies (algorithmic and hardware) to complete the task, and analyze the trade-offs of each.
6. **PoE conversion.** Express the 2R planar arm as a product of exponentials. Identify each screw axis S_i and the home configuration M. Verify that differentiating the PoE FK yields the same J as Section 10.

## 16. Summary

Robot kinematics describes motion without forces: forward kinematics uniquely maps joint angles to end-effector pose via transformation matrices and DH parameters; inverse kinematics solves the harder problem of finding joint angles for desired poses — via analytical methods (closed-form) or numerical optimization (Jacobian-based). The Jacobian relates joint and end-effector velocities, enabling control, singularity analysis, and redundancy resolution. Kinematics underpins trajectory planning, control, and robot design — the geometric foundation of robot motion.

## Appendix A. Common Pitfalls in Kinematic Modeling

Engineers implementing FK/IK from scratch encounter a consistent set of errors:

- **DH convention mixing.** Standard DH and modified DH differ in frame placement; mixing conventions silently produces wrong transforms. Always state the convention and validate FK at a known configuration before trusting IK.
- **Frame attachment errors.** Attaching the end-effector frame to the wrong link — or forgetting that the tool center point (TCP) is offset from the flange — introduces constant pose errors that no amount of joint accuracy fixes. Always express IK targets in the flange frame, then apply the tool transform.
- **Joint limit vs. soft limit.** Mechanical stops, encoder wrap-around (modulo 2π), and multi-turn joints create discontinuities; wrap handling must match the physical encoder type (absolute vs. incremental).
- **Singularity-blind IK.** Unconstrained numerical IK will happily converge to singular or joint-limit-violating solutions; production solvers must include joint-limit penalties and manipulability regularization in the objective.
- **Units and frames.** Mixing degrees and radians, or expressing positions in base frame vs. tool frame, produces errors that look like noise but are actually systematic — the most expensive debugging category.

The professional practice is to maintain a **kinematic test suite**: FK round-trip tests (IK(FK(q)) = q for reachable poses), Jacobian finite-difference checks (compare analytic J against numeric differentiation), and workspace-boundary probes. These catch modeling errors in minutes that otherwise take days of debugging downstream control code.
