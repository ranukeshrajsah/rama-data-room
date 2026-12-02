---
id: rob-03
title: "Robot Dynamics and Control Theory"
domain: robotics
subdomain: dynamics_control
abstract: "Robot dynamics studies motion under forces — how joint torques produce motion, and how to control it precisely. This treatise covers rigid body dynamics (Newton-Euler, Lagrangian formulations), actuator dynamics, contact dynamics, feedback control (PID, computed torque, impedance control), trajectory tracking, force control, and the mathematical tools underlying robot motion control."
keywords: [robot dynamics, rigid body dynamics, Newton-Euler, Lagrangian, feedback control, PID, computed torque, impedance control, force control, trajectory tracking]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Siciliano & Khatib Handbook of Robotics, Spong Robot Modeling and Control, Craig Introduction to Robotics, Lewis Robot Manipulator Control]
evidence_class: mathematically_proven
related: [rob-02, rob-04, rob-05]
status: IN PROGRESS
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/03_dynamics_control.md
document_type: document
last_reviewed: 2026-11-24
---

# Robot Dynamics and Control Theory

## 1. From Kinematics to Dynamics

Kinematics describes motion geometry — joint angles to end-effector pose. Dynamics adds forces — how torques produce accelerations, how gravity and inertia affect motion. Understanding dynamics enables: accurate simulation, precise control, force estimation, and safe interaction.

Robot dynamics equation (general form):

```
M(q)q̈ + C(q,q̇)q̇ + g(q) + F(q̇) = τ
```

- **M(q)**: mass/inertia matrix — configuration-dependent inertia.
- **C(q,q̇)**: Coriolis/centrifugal forces — velocity-dependent.
- **g(q)**: gravity torque.
- **F(q̇)**: friction/damping.
- **q̈, q̇, q**: joint accelerations, velocities, positions.
- **τ**: applied joint torques.

## 2. Rigid Body Dynamics

### 2.1 Newton-Euler formulation

Recursive algorithm — compute forces/torques link-by-link from base to end-effector:

- **Forward recursion**: angular/linear velocities, accelerations propagate outward.
- **Backward recursion**: forces/torques propagate inward.

Efficient for serial chains — O(n) complexity. Standard for real-time control.

### 2.2 Lagrangian formulation

Energy-based approach — derive equations via Lagrange's equations:

L = T - V (kinetic - potential energy)

d/dt(∂L/∂q̇) - ∂L/∂q = τ

Conceptually elegant, handles complex constraints, but can be tedious for high-DOF systems. Used for theoretical analysis, constraint handling.

### 2.3 Comparison

| Method | Pros | Cons |
|--------|------|------|
| Newton-Euler | Fast, recursive | Less intuitive |
| Lagrangian | Elegant, constraints | Tedious, slow for complex |

## 3. Actuator Dynamics

Motors convert electrical signals to mechanical motion:

### 3.1 DC motor model

```
V = R·i + L·di/dt + k_e·ω
τ = k_t·i
J·ω̇ = τ - τ_load - b·ω
```

- **V**: applied voltage, **i**: current, **ω**: angular velocity.
- **R, L**: resistance, inductance.
- **k_e, k_t**: back-EMF and torque constants.
- **J**: inertia, **b**: viscous friction.

Gear reduction: motor → gearbox → joint. Gear ratio N amplifies torque, reduces speed — trades speed for force.

### 3.2 Actuator types

- **DC motors**: brushed (simple, wear), brushless (efficient, reliable) — most common.
- **Step motors**: discrete steps, open-loop position — cheap, low precision.
- **Servo motors**: closed-loop position/velocity — integrated encoder + controller.
- **Hydraulic actuators**: high force/weight ratio — industrial robots, exoskeletons.
- **Pneumatic actuators**: air-powered — simple, compliant, low precision.
- **Series elastic actuators (SEA)**: spring between motor and load — force sensing, compliant interaction.

## 4. Contact Dynamics

Robot-environment interaction involves contacts — grasping, pushing, walking:

### 4.1 Contact models

- **Rigid contact**: idealized — instantaneous force response, stiff dynamics.
- **Compliant contact**: spring-damper models — realistic force-displacement.
- **Friction**: Coulomb (constant), viscous (proportional), Stribeck (velocity-dependent) models.

### 4.2 Hybrid dynamics

Robot switches between free motion and contact — hybrid systems theory. Impact dynamics: impulsive forces during collision — restitution, friction.

### 4.3 Force control

Control contact forces rather than positions:

- **Impedance control**: robot behaves as spring-mass-damper — desired impedance (stiffness, damping, inertia). Safe for uncertain environments.
- **Admittance control**: robot responds to force with motion — inverse of impedance; used with force sensors.
- **Hybrid position/force control**: control position in some directions, force in others — e.g., polishing (position along surface, force into surface).

## 5. Feedback Control

### 5.1 PID control

Proportional-Integral-Derivative — most common controller:

```
u(t) = K_p·e(t) + K_i·∫e(t)dt + K_d·de(t)/dt
```

- **P**: proportional to error — responds to current deviation.
- **I**: integral of error — eliminates steady-state error.
- **D**: derivative of error — anticipates, damps oscillations.

Tune K_p, K_i, K_d for desired response — stability, speed, overshoot trade-offs.

### 5.2 Computed torque control

Feedback linearization — cancel nonlinear dynamics, apply linear control:

```
τ = M(q)·(K_p·e + K_d·ė + q̈_d) + C(q,q̇)q̇ + g(q) + F(q̇)
```

Result: closed-loop behaves as linear double-integrator — easy PID tuning. Requires accurate dynamics model.

### 5.3 Resolved-rate and operational space control

Control end-effector velocity/acceleration rather than joint space:

- **Resolved-rate**: ẋ = J·q̇ — control task-space velocity via joint velocities.
- **Operational space control**: control end-effector force/impedance directly.

### 5.4 Model predictive control (MPC)

Optimize control over prediction horizon — handles constraints (joint limits, torque limits, obstacles) explicitly. Used in legged robots, autonomous vehicles.

## 6. Trajectory Tracking

Follow desired trajectory q_d(t):

- **Joint space**: track joint trajectories — simple, but end-effector path may deviate.
- **Task space**: track end-effector trajectory — Cartesian paths, orientation profiles.
- **Online trajectory generation**: real-time trajectory adjustment for disturbances, obstacles.

Errors: position error, velocity error, acceleration error — feedback control minimizes these.

## 7. Stability and Performance

### 7.1 Stability analysis

- **Lyapunov stability**: equilibrium stability via energy-like functions.
- **Passivity**: energy-based stability — important for compliant control.
- **Robust control**: handle model uncertainty, disturbances — H-infinity, sliding mode.

### 7.2 Performance metrics

- **Rise time, settling time, overshoot**: step response characteristics.
- **Tracking error**: RMS, maximum error during trajectory following.
- **Bandwidth**: frequency response — how fast system responds.
- **Disturbance rejection**: recovery from external forces.

## 8. Advanced Control Topics

### 8.1 Adaptive control

Adjust controller parameters online for changing dynamics — payload changes, wear, temperature.

### 8.2 Learning-based control

- **Imitation learning**: learn control policies from demonstrations.
- **Reinforcement learning**: learn policies via reward — sim-to-real transfer.
- **Neural network control**: approximate dynamics, learn control laws.

### 8.3 Whole-body control

Humanoid robots: coordinate all joints for balance + task — hierarchical control (balance priority + task objectives).

## 9. Applications

- **Industrial robots**: precise trajectory tracking for welding, painting, assembly.
- **Mobile robots**: trajectory tracking for navigation, manipulation.
- **Humanoid robots**: dynamic walking, balance, whole-body control.
- **Surgical robots**: force control for delicate tissue manipulation.
- **Exoskeletons**: assist human movement — impedance/admittance control.
- **Autonomous vehicles**: vehicle dynamics control, trajectory tracking.

## 10. Open Problems

- **Model uncertainty**: real robots deviate from models — adaptive, robust control.
- **Contact-rich manipulation**: complex contact dynamics — hybrid control, learning.
- **Soft robots**: infinite-dimensional dynamics — hard to model/control.
- **Learning-based control**: safety guarantees for learned controllers.
- **Real-time MPC**: fast optimization for high-frequency control.
- **Multi-robot coordination**: coupled dynamics, decentralized control.

## 11. Worked Derivation: Lagrangian Dynamics of a 2-Link Planar Arm

The cleanest way to see where the manipulator equation M(q)q̈ + C(q,q̇)q̇ + g(q) = τ actually comes from is to derive it once, slowly, for the canonical 2-link planar arm — two point masses m1, m2 at distances l1, l2 from the joints.

**Kinetic energy.** The velocity of mass 1 is v1² = l1²θ̇1². Mass 2's position depends on both joints; its squared velocity expands to v2² = l1²θ̇1² + l2²(θ̇1+θ̇2)² + 2l1l2θ̇1(θ̇1+θ̇2)cosθ2. Summing T = ½m1v1² + ½m2v2² and collecting terms in θ̇1², θ̇1θ̇2, θ̇2² gives the mass matrix:

```
M11 = m1·l1² + m2·(l1² + l2² + 2·l1·l2·cosθ2)
M12 = m2·(l2² + l1·l2·cosθ2)
M22 = m2·l2²
M21 = M12
```

M is symmetric positive definite — a fact that guarantees invertibility and underlies every control law that computes τ = M·a + ... The off-diagonal coupling terms contain cosθ2: the effective inertia the shoulder motor feels depends on the elbow angle. This is why a fixed-gain PID tuned at one configuration oscillates at another, and why computed-torque control exists.

**Potential energy.** Taking θ measured from horizontal with gravity acting downward: V = m1·g·l1·sinθ1·(−1) + m2·g·(l1·sinθ1 + l2·sin(θ1+θ2)) with appropriate sign conventions. The generalized gravity vector g(q) = ∂V/∂q then contains terms like m2·g·l2·cos(θ1+θ2) appearing in both g1 and g2 — gravity at the elbow loads the shoulder.

**Coriolis/centrifugal terms.** Differentiating M(q) produces the C(q,q̇) matrix. For the 2R arm the nonzero entries reduce to h = −m2·l1·l2·sinθ2·θ̇2 multiplying θ̇ terms — physically, centrifugal force appears when θ̇2 ≠ 0 (elbow spinning flings mass 2 outward), Coriolis force appears when both joints move. The classic "Coriolis" demonstration is a robot arm swinging fast: without compensation, tracking error grows with the square of speed.

The final equation τ = M(q)q̈ + C(q,q̇)q̇ + g(q) is called the **manipulator equation** — linear in the accelerations, nonlinear in positions and velocities. Every modern controller exploits this structure: it is linear in q̈, so feedback linearization is exact, and the mass matrix's positive-definiteness gives passivity properties used in stability proofs.

## 12. Motor Electrical Dynamics and Drive Sizing

Following the DC motor model in Section 3.1, eliminate current to get a single mechanical equation. With τ = k_t·i and steady-state current i ≈ (V − k_e·ω)/R (neglecting inductance at control frequencies below ~1 kHz), the torque-speed relationship becomes

```
τ = (k_t/R)·V − (k_t·k_e/R)·ω = k_m·V − b_e·ω
```

This is a linear torque-speed curve: stall torque k_m·V_max at ω = 0, no-load speed k_m·V_max/b_e at τ = 0. Continuous operating torque must stay below the motor's thermal rating — the winding dissipates I²R losses, so sustained torque near stall overheats the motor even though peak torque may be 3-5× higher. This is the distinction between **peak torque** (seconds, for acceleration) and **continuous torque** (thermal limit, for sustained motion), and it drives drive sizing in practice.

Gearboxes trade speed for torque by the ratio N: output torque ≈ N·η·τ_motor (η ≈ 0.9-0.97 per stage for gear meshes), output speed ≈ ω_motor/N. Harmonic drives (strain-wave gears) achieve ratios of 50-160:1 in a single compact stage with near-zero backlash — the standard choice for precision cobot joints. Planetary gearboxes offer higher efficiency and torque density at lower ratios. Direct-drive (gearless) actuators eliminate backlash and compliance entirely but require large-diameter motors with high torque constants — used in some cobots and in exoskeletons where transparency matters.

## 13. PID Tuning and Control Performance Quantification

PID remains the workhorse because it is model-free and robust. The standard tuning methods:

- **Ziegler-Nichols (step response / reaction curve):** apply a small step input, fit a first-order-plus-dead-time model K·e^(−Ls)/(Ts+1) to the S-curve (dead time L, time constant T, DC gain K), then choose gains proportional to T/(K·L) with integral time ≈ 2L and derivative time ≈ L/2 per the classical reaction-curve rules. The resulting gains are aggressive — typically detuned 20-50% in practice.
- **Ziegler-Nichols (ultimate gain):** increase K_p with K_i=K_d=0 until sustained oscillation at gain K_u and period P_u; set K_p = 0.6K_u, K_i = 1.2K_u/P_u, K_d = 0.075K_u·P_u.
- **Manual/relay tuning:** modern approach — use relay auto-tuning or model-based design (place closed-loop poles).

Derivative action amplifies encoder noise: at 1 kHz control rates with 17-bit encoders, quantization noise on q̇ estimates can make K_d·ė dominate the command. Practical fixes: filter the derivative (Kd·s/(τ_f·s+1)), differentiate position rather than differentiate-then-filter velocity, or use velocity feedforward instead of derivative feedback.

**Performance quantification:** for a second-order closed loop, settling time ≈ 4/(ζω_n), overshoot ≈ e^(−πζ/√(1−ζ²)). A well-tuned robot joint loop targets ζ ≈ 0.7-1.0, bandwidth 10-50 Hz for position loops — the outer trajectory loop then runs at 100-1000 Hz. These numbers matter for the cascade structure: inner current loop ~10 kHz, velocity loop ~1 kHz, position loop ~100-500 Hz.

## 14. Impedance Control Law Detail

Impedance control regulates the dynamic relationship between end-effector motion and external force rather than position directly. The target behavior is a mass-spring-damper:

```
M_d·(ẍ − ẍ_d) + B_d·(ẋ − ẋ_d) + K_d·(x − x_d) = F_ext
```

where M_d, B_d, K_d are the desired inertia, damping, and stiffness (diagonal matrices, chosen per task — stiff for machining, soft for human interaction). The control torque is computed by inverting the robot dynamics and substituting the impedance model's acceleration:

```
τ = M(q)·[q̈_d + J⁻¹·(ẍ_d + M_d⁻¹·(F_ext − B_d·ė − K_d·e)) − J̇q̇] + C + g
```

Simplified: τ = M·J⁻¹·Λ·(...) + ... where Λ = (J·M⁻¹·Jᵀ)⁻¹ is the operational-space inertia. Key properties: passivity is preserved if K_d, B_d ≥ 0 (stability guaranteed for any passive environment), the robot is compliant to unexpected contact, and force estimation can replace direct F/T sensing — estimate F_ext from the residual between commanded and measured acceleration (disturbance observer).

Admittance control is the dual: measure F_ext with a wrist F/T sensor and command motion proportional to it — preferred when the robot has accurate force sensing but position-controlled actuators. The choice between impedance and admittance depends on which quantity (force or motion) is measured more accurately.

## 15. Model Predictive Control for Robots

Model predictive control solves, at each time step, an optimization over a finite horizon:

```
minimize   Σ_{k=0}^{N-1} (x_k − x_ref)ᵀQ(x_k − x_ref) + u_kᵀRu_k
subject to x_{k+1} = f(x_k, u_k)
           u_min ≤ u_k ≤ u_max
           x_min ≤ x_k ≤ x_max
           collision constraints on end-effector
```

then applies only the first control u_0 and re-solves at the next step (receding horizon). MPC's strength is explicit constraint handling: joint limits, torque limits, obstacle avoidance, and even contact forces enter as constraints or penalties directly, rather than being patched onto an unconstrained controller afterward.

For manipulators, the dynamics f is the manipulator equation from Section 11 — the optimizer linearizes or uses the exact nonlinear model. For legged robots, hybrid dynamics (contact switches) make the problem a mixed-integer program; practical solvers like acados, OCS2, and Crocoddyl use multiple-shooting transcription and solve at 50-500 Hz on embedded GPUs. The cost: optimization latency and local minima — warm-starting from the previous solution is essential for real-time rates.

## 16. Robust and Adaptive Control: Quantitative Detail

**Adaptive control** addresses parametric uncertainty — the manipulator equation's M, C, g matrices depend on link masses and inertias that are known only approximately (payload changes, wear). The standard approach is **computed-torque with adaptation**: estimate the dynamics parameters online via recursive least squares on the torque residual τ_measured − τ_model, then update M̂, Ĉ, ĝ. The parameter vector is linear in the inertial parameters (a property exploited by the Slotine-Li adaptive controller), which makes estimation convex. Convergence is guaranteed for persistently exciting trajectories; practical robots add forgetting factors because parameters drift with temperature and wear.

**Robust control** handles bounded uncertainty without adaptation: H-infinity control designs for worst-case disturbance rejection, sliding-mode control switches control laws to keep the system on a designed sliding surface (excellent disturbance rejection, but chattering requires boundary-layer smoothing). For robotics, the most deployed "robust" method is actually gain scheduling plus disturbance observers: estimate the lumped uncertainty (model error + external force) as a state and feed it forward — this rejects payload changes and contact forces without identifying them explicitly.

**Passivity-based control** deserves emphasis for safe interaction: if the controller renders the robot passive with respect to the port (F_ext, ẋ) — meaning it cannot generate energy — then interconnection with any passive environment (including humans, which are approximately passive at the mechanical port) is stable without any model of the environment. This is the theoretical foundation that makes impedance control safe for human-robot interaction, and it is why impedance control — not position control — is the default for collaborative and contact-rich tasks.

## 17. Exercises

1. **Mass matrix.** Extend the 2-link derivation to include link inertia (thin rods, not point masses). Show how I1, I2 enter M11, M22 but not M12.
2. **Motor sizing.** A joint must accelerate a 5 kg payload at the end of a 0.8 m link from rest to 90° in 0.5 s, then hold against gravity. Given a motor with k_t = 0.05 N·m/A, R = 1 Ω, gear ratio 100:1, η = 0.9: compute required peak current, continuous current for holding (gravity torque), and check whether the motor's I²R heating is acceptable at a 30% duty cycle.
3. **PID tuning.** A joint exhibits a step response with delay L = 8 ms and time constant T = 60 ms. Compute Ziegler-Nichols gains, then detune by 30% and justify which gain to reduce most for a robot that must be quiet.
4. **Impedance design.** For a polishing task requiring 20 N downforce with surface stiffness ~50 kN/m, choose K_d, B_d, M_d for critical damping (ζ = 1). What happens to the required position offset if the surface height varies ±2 mm?
5. **Passivity check.** Prove (sketch) that impedance control with K_d, B_d, M_d positive semidefinite is passive with respect to the port (F_ext, ẋ). Why does this matter when interacting with humans?
6. **Contact instability.** A stiff position-controlled arm (no compliance) taps a rigid table at 0.5 m/s. Estimate the impact force with a spring-damper contact model (k = 10⁶ N/m, b = 100 N·s/m) and explain why impedance control reduces it.

## 18. Summary

Robot dynamics describes motion under forces: rigid body dynamics via Newton-Euler or Lagrangian methods; actuator dynamics model motor behavior; contact dynamics handle interactions. Control theory provides tools: PID for basic control, computed torque for feedback linearization, impedance/admittance for compliant interaction, MPC for constrained optimization. Precise control enables trajectory tracking, force control, and safe human-robot interaction — the foundation of robot motion execution.

## Appendix A. Simulation and Hardware-in-the-Loop Validation

No control law should first run on hardware. The standard validation ladder: (1) **MATLAB/Simulink or Python simulation** with the full manipulator equation — verifies stability, tuning, and constraint satisfaction; (2) **hardware-in-the-loop (HIL)** — the real motor drives and encoders connected to a simulated load — verifies the electrical/mechanical interface without risking the mechanism; (3) **single-joint bench tests** — verify torque limits, encoder scaling, and safety interlocks on one axis; (4) **full-system guarded operation** — run with reduced speed limits, e-stop ready, and a human watching.

Each stage catches a different failure class: simulation catches tuning and stability errors; HIL catches commutation, encoder direction, and torque-saturation issues; bench tests catch mechanical surprises (backlash, stiction, cable drag); guarded runs catch integration issues (timing jitter, thermal effects). Skipping stages is the leading cause of robot damage during control bring-up — a surprising fraction of first-power-on incidents trace to untested emergency-stop paths or wrong encoder sign conventions, both of which are trivial to verify in simulation.
