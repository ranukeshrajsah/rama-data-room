---
id: rob-01
title: "Robotics Foundations: History, Concepts, and System Architecture"
domain: robotics
subdomain: foundations
abstract: "Robotics is the engineering and science of robots — machines that sense, think, and act. This treatise covers the history of robotics (from industrial arms to humanoids to autonomous systems), core concepts (sensing, perception, planning, control, actuation), robot types (manipulators, mobile, aerial, humanoid), system architecture (sense-plan-act loop), mathematical foundations (kinematics, dynamics, control theory), and the modern robotics landscape including learning-based approaches."
keywords: [robotics, robot history, robot architecture, manipulators, mobile robots, humanoid, autonomous systems, sense-plan-act, kinematics, control]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Siciliano & Khatib Handbook of Robotics, Craig Introduction to Robotics, Nof Handbook of Industrial Robotics, Bekey Autonomous Robots]
evidence_class: widely_accepted_practice
related: [rob-02, rob-04, rob-06]
status: IN PROGRESS
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/01_robotics_foundations.md
document_type: document
last_reviewed: 2026-11-24
---

# Robotics Foundations: History, Concepts, and System Architecture

## 1. What Is a Robot?

A robot is a reprogrammable, multifunctional machine that senses its environment, processes information, and acts on the physical world. Modern definition (ISO 8373): automatically controlled, reprogrammable, multipurpose manipulator programmable in three or more axes — though the term now extends to mobile robots, drones, humanoids, and autonomous vehicles.

Core capabilities:

- **Sensing**: perceive environment (cameras, LiDAR, force sensors, encoders).
- **Perception**: interpret sensor data (object detection, localization, state estimation).
- **Planning**: decide what to do (path planning, task planning, motion planning).
- **Control**: execute actions precisely (motor control, trajectory following).
- **Actuation**: move physically (motors, hydraulics, pneumatics, soft actuators).

## 2. Historical Development

### 2.1 Early history (1940s-1960s)

- **1942**: Asimov's Three Laws of Robotics — fiction shaping ethics.
- **1954**: Devol's Unimate — first industrial robot, installed at GM 1961.
- **1961**: Unimate performs die-casting, spot welding — birth of industrial robotics.
- **1969**: Stanford Arm — first electrically driven robot arm with computer control.
- **1970s**: First-generation robots — teach pendant programming, limited intelligence.

### 2.2 Second generation (1980s-1990s)

- **1980s**: Sensor integration — vision systems for part recognition, force sensing.
- **1986**: PUMA 560 — first robot arm sold with controller.
- **1990s**: Mobile robots — early autonomous navigation, SLAM research.
- **1997**: Mars Pathfinder's Sojourner — first planetary rover.

### 2.3 Third generation (2000s-present)

- **2000s**: ROS (Robot Operating System) — standard middleware; humanoid research (ASIMO, HRP).
- **2010s**: Deep learning revolution — vision, grasping, manipulation learned from data.
- **2016**: AlphaGo — AI milestone; DARPA robotics challenges push manipulation.
- **2020s**: Foundation models for robotics — RT-1, RT-2, PaLM-E; LLM-driven robots.

## 3. Robot Types

### 3.1 Manipulators (robot arms)

Fixed-base or mobile arms for grasping, assembly, welding, painting. Serial manipulators (jointed arms — most common) vs. parallel manipulators (delta robots — fast pick-and-place). Degrees of freedom (DOF): typically 4-7 for industrial, more for humanoids.

### 3.2 Mobile robots

Move through environment: wheeled (differential drive, Ackermann, omnidirectional), legged (bipedal, quadruped), tracked. Applications: warehouse, delivery, exploration, agriculture.

### 3.3 Aerial robots (UAVs/drones)

Flying robots: quadcopters, fixed-wing. Applications: aerial photography, inspection, delivery, agriculture, search-and-rescue.

### 3.4 Humanoid robots

Human-form robots: two legs, two arms, torso, head. Applications: human environment interaction, research, entertainment. Examples: Atlas (Boston Dynamics), Optimus (Tesla), Figure AI, Unitree H1/G1.

### 3.5 Specialized robots

- **Surgical robots**: da Vinci — teleoperated precision surgery.
- **Underwater robots**: ROVs, AUVs — marine exploration, inspection.
- **Space robots**: Mars rovers, Canadarm — extreme environments.
- **Soft robots**: compliant materials — safe human interaction, delicate manipulation.

## 4. System Architecture

### 4.1 Sense-Plan-Act loop

Classic robot control loop:

1. **Sense**: read sensors (encoders, cameras, force, IMU) → state estimate.
2. **Perceive**: process sensor data → world model (object positions, obstacles, robot state).
3. **Plan**: decide actions (where to go, what to grasp, how to move).
4. **Control**: compute motor commands → execute trajectory.
5. **Act**: motors move → repeat loop.

Loop frequency: real-time (100Hz-1kHz for control, 10-30Hz for perception/planning).

### 4.2 Software architecture

- **Middleware**: ROS/ROS 2 — message passing, node-based architecture, hardware abstraction.
- **Perception stack**: SLAM, object detection, pose estimation.
- **Planning stack**: path planning, motion planning, task planning.
- **Control stack**: low-level motor control, trajectory execution.
- **Safety layer**: emergency stops, collision avoidance, human detection.

### 4.3 Hardware architecture

- **Actuators**: DC motors, stepper motors, servo motors, hydraulic/pneumatic actuators, soft actuators.
- **Sensors**: encoders (position), IMU (orientation/acceleration), cameras, LiDAR, force/torque sensors, ultrasonic, tactile.
- **Computing**: embedded controllers (real-time), onboard computers (GPU for vision), cloud connectivity.
- **End-effectors**: grippers (parallel jaw, suction, dexterous hands), tools.

## 5. Mathematical Foundations

### 5.1 Kinematics

Study of motion without forces — how joints relate to end-effector position:

- **Forward kinematics (FK)**: joint angles → end-effector pose. Denavit-Hartenberg (DH) parameters for serial chains.
- **Inverse kinematics (IK)**: desired end-effector pose → joint angles. Multiple solutions, singularities.
- **Jacobian**: relationship between joint velocities and end-effector velocity — used for control, singularity analysis.

### 5.2 Dynamics

Study of motion with forces — Newton-Euler equations, Lagrangian dynamics:

- **Rigid body dynamics**: mass, inertia, gravity, Coriolis, centrifugal forces.
- **Actuator dynamics**: motor torque-speed characteristics, gear ratios.
- **Contact dynamics**: forces during manipulation, collision response.

### 5.3 Control theory

- **Feedback control**: PID controllers for position/velocity/force.
- **Trajectory planning**: generate smooth paths respecting constraints.
- **Computed torque**: feedback linearization — cancel nonlinear dynamics, apply linear control.
- **Impedance/admittance control**: compliant control for safe interaction.

## 6. Programming and Control

### 6.1 Programming paradigms

- **Teach pendant**: guide robot through motions, record joint positions — traditional industrial.
- **Offline programming**: simulate and program without robot — CAD-based.
- **ROS/ROS 2**: publish-subscribe middleware — nodes communicate via topics/services.
- **Behavior trees**: hierarchical task switching — robust decision-making.
- **Learning-based**: imitation learning, reinforcement learning, foundation models.

### 6.2 Motion planning

- **Configuration space (C-space)**: robot's joint space — collision-free configurations.
- **Sampling-based**: RRT, PRM — probabilistically complete, handle high-dimensional spaces.
- **Optimization-based**: CHOMP, TrajOpt — gradient-based trajectory optimization.
- **Search-based**: A*, Dijkstra on discretized space — grid-based planning.

## 7. Sensors and Perception

### 7.1 Proprioceptive sensors

Robot's own state: joint encoders (position/velocity), IMU (acceleration/orientation), force/torque sensors (joint or wrist), motor current (torque estimation).

### 7.2 Exteroceptive sensors

Environment perception: cameras (RGB, depth, stereo), LiDAR (3D scanning), ultrasonic, radar, tactile sensors.

### 7.3 Sensor fusion

Combine multiple sensors for robust perception: Kalman filters (state estimation), particle filters (non-linear), factor graphs (SLAM). Sensor fusion improves accuracy, handles sensor failures.

## 8. Modern Robotics Landscape

### 8.1 Learning-based robotics

- **Imitation learning**: learn from human demonstrations — behavior cloning, inverse reinforcement learning.
- **Reinforcement learning**: learn by trial-and-error reward — sim-to-real transfer.
- **Foundation models**: RT-1, RT-2, PaLM-E — large models for general robot control.
- **World models**: learn environment dynamics for planning.

### 8.2 Collaborative robots (cobots)

Designed for safe human-robot interaction: force limiting, collision detection, intuitive programming. Universal Robots, Franka Emika — manufacturing, research, education.

### 8.3 Autonomous systems

Self-driving cars, drones, warehouse robots — perceive environment, plan path, navigate autonomously. Combine SLAM, planning, control.

## 9. Applications

- **Manufacturing**: welding, painting, assembly, pick-and-place — industrial automation.
- **Healthcare**: surgical robots, rehabilitation, prosthetics.
- **Agriculture**: autonomous tractors, harvesting, monitoring.
- **Logistics**: warehouse automation, delivery robots, last-mile.
- **Exploration**: space rovers, underwater robots, search-and-rescue.
- **Service**: hotel robots, restaurant robots, cleaning robots.
- **Entertainment**: animatronics, theme park rides, toys.

## 10. Open Challenges

- **Dexterity**: human-level manipulation — grasping diverse objects, tool use.
- **Common sense reasoning**: understanding unstructured environments.
- **Long-term autonomy**: operate for weeks/months without intervention.
- **Safety**: guarantee safe operation near humans.
- **Generalization**: work in novel environments, handle unexpected situations.
- **Energy efficiency**: battery life for mobile robots.
- **Cost**: affordable robots for widespread adoption.

## 11. Degrees of Freedom and Workspace Analysis

A foundational quantitative concept: the degrees of freedom (DOF) of a robot determine what tasks it can perform. A rigid body floating in 3D space has six DOF — three translational (x, y, z) and three rotational (roll, pitch, yaw). A robot manipulator must possess at least six independent joint DOF to arbitrarily position and orient an end-effector anywhere in its reachable workspace with arbitrary orientation. Most industrial arms have exactly six revolute joints; a seventh joint adds redundancy, which buys manipulability, singularity avoidance, and obstacle avoidance at the cost of more complex inverse kinematics and control.

Mobile robots add a different accounting. A differential-drive ground robot has two controllable DOF (forward velocity and yaw rate) even though its chassis is a rigid body with six kinematic DOF — the unactuated DOF are constrained by non-holonomic wheel constraints. A quadrotor UAV has four actuators but effectively six controllable DOF because it can generate thrust along its body z-axis and torques about all three axes; the underactuation (no lateral thrust) is what makes quadrotor control an interesting problem rather than a trivial one.

The workspace of a manipulator — the set of all points the end-effector can reach — decomposes into the reachable workspace (positions attainable with some orientation) and the dexterous workspace (positions where the end-effector can attain arbitrary orientation). Dexterous workspace is always a strict subset, typically much smaller, and its boundary is defined by singular configurations where the Jacobian loses rank. For a typical six-axis arm, the dexterous workspace may occupy only a fraction of the reachable volume, which is why task placement on factory floors matters so much.

## 12. Safety, Standards, and Risk

Industrial robotics is one of the most safety-regulated corners of engineering. ISO 10218 (Parts 1 and 2) specifies safety requirements for industrial robots and robot systems: risk assessment, safeguarding (fencing, light curtains, safety-rated monitored stops), emergency stop circuits with defined performance levels, and validation procedures. ISO/TS 15066 extends this to collaborative operation, defining pain thresholds for transient and quasi-static contact and specifying speed-and-separation monitoring so that a cobot stops before a human can reach it.

The engineering consequences are concrete. Collaborative robots limit contact force through torque sensing in every joint, typically capped at 150 N for transient contact. Speed-and-separation monitoring computes the minimum distance between human and robot each control cycle and enforces protective separation distances derived from stopping-time models. Safety-rated soft axes, enabling switches, and dual-channel safety controllers run on dedicated hardware that bypasses the main control computer entirely — the safety layer must function even if the application controller crashes. Functional safety standards such as IEC 61508 and ISO 13849 define the reliability categories (PL a through e) that safety functions must achieve.

Risk assessment under ISO 10218 is iterative: identify hazards (crushing, shearing, impact, electrical), estimate severity and probability, implement risk reduction (engineering controls first, administrative controls second, PPE last), and re-assess. This loop is why modern cobot cell design is a systems-engineering discipline rather than a checklist.

## 13. Quantitative Case Studies in Robotics Deployment

To ground the abstract pipeline in engineering reality, consider three representative deployments and the quantitative constraints that shaped them.

**Automotive body shop welding.** A modern body shop runs hundreds of six-axis spot-welding robots. Cycle time targets are measured in seconds per body; each weld gun applies roughly 3-5 kN of clamping force and delivers thousands of amperes of welding current in tens of milliseconds. Positional repeatability of ±0.05 mm is standard, achieved through absolute encoders, stiff link structures, and thermal compensation — robots near weld lines experience ambient temperature swings that would otherwise shift the end-effector by tenths of a millimeter. Programming is largely offline: teach-pendant paths are simulated in CAD, collision-checked against cell models, then downloaded.

**Warehouse mobile manipulation.** Amazon-style fulfillment robots (Kiva/Amazon Robotics, Locus, Geek+) are differential-drive platforms carrying shelves. The key metric is fleet-level throughput: thousands of robots sharing one floor plan, coordinated by a centralized task allocator that assigns "go to shelf X, pick item Y" jobs to whichever robot minimizes expected travel time. Localization is achieved with fiducial markers on the floor plus wheel odometry fused in an extended Kalman filter; the systems run for 16+ hours per day with >99% uptime requirements.

**Mars rover autonomy.** The Mars 2020 Perseverance rover carries an AutoNav system that plans traverses of up to 120 m per sol using stereo imagery to detect hazards (rocks, slopes >15°, soft terrain). Visual odometry corrects wheel-slip error, which on loose regolith can reach 10-20% of commanded distance per drive. The autonomy stack runs on a radiation-hardened BAE RAD750 processor at ~200 MHz — orders of magnitude slower than a phone — because every computation must be certified against single-event upsets. This case illustrates a recurring robotics theme: the binding constraint is rarely the algorithm, but the compute, energy, and environmental envelope.

## 14. Economics and Adoption Metrics

Robotics deployment is ultimately an economic decision, and the quantitative framework is the **payback period**: capital cost of the robot cell divided by annual labor-cost savings. A six-axis welding robot cell costs $80,000-150,000 installed; at fully loaded labor rates of $45,000-70,000 per operator-year it can pay back in 2-3 years on a three-shift operation — which is why automotive runs three shifts and pays for the robots. Cobots lowered the entry barrier (cells from $30,000) by eliminating safety fencing, but payback still requires utilization above ~60%.

Adoption metrics tracked by the International Federation of Robotics (IFR): annual installations, robot density (robots per 10,000 manufacturing workers — South Korea leads at ~1,000, the US ~250, the global average ~150), and growth by application sector. Assembly and welding dominate unit counts; food & beverage and electronics are the fastest-growing segments. The key economic insight: robots substitute for labor only where the task is repetitive, the environment structured, and the payback horizon shorter than equipment life (~10-15 years). This explains why unstructured manipulation — the hardest technical problem — is also the biggest economic prize: it would extend robotics from the ~1% of tasks currently automated into the long tail of manual work.

## 15. Exercises

1. **DOF counting.** For each of the following, state the number of controllable DOF and whether the system is fully actuated: (a) a differential-drive robot with a prismatic lift, (b) a quadrotor, (c) a 7-axis cobot arm, (d) a humanoid with 30 joints but a fixed pelvis.
2. **Workspace sketch.** For a planar 2-link arm with L1 = L2 = 1 m, sketch the reachable workspace and mark the singular configurations. What fraction of the workspace is dexterous (can the end-effector reach every orientation)?
3. **Safety analysis.** A cobot cell must stop within 500 mm of detecting a human at 1.6 m/s approach speed. If the robot's worst-case stopping distance at current speed is 350 mm, compute the required protective separation distance using ISO/TS 15066's separation-monitoring formula and state the assumed human reaction time.
4. **Architecture mapping.** Map each stage of the sense-plan-act loop to concrete hardware/software components for a warehouse AMR (autonomous mobile robot). Identify which stages run at which frequencies and justify the rate choices.
5. **Reading.** Read Siciliano & Khatib, *Handbook of Robotics*, Chapter 1 (robot classification) and compare its taxonomy to the one in this treatise. Note at least three classification dimensions present in the handbook but absent here.

## 16. Glossary of Core Terms

- **Actuator** — the device converting control signals into physical motion (motor, hydraulic cylinder, pneumatic actuator, artificial muscle).
- **Configuration space (C-space)** — the space of all possible robot joint configurations; dimension equals the number of joints.
- **Degrees of freedom (DOF)** — the number of independent parameters needed to specify a system's configuration.
- **End-effector** — the tool or gripper attached to the robot's last link; the point where work is done.
- **Forward kinematics (FK)** — mapping joint angles to end-effector pose.
- **Inverse kinematics (IK)** — mapping desired end-effector pose to joint angles.
- **Jacobian** — matrix relating joint velocities to end-effector velocities; its rank determines instantaneous mobility.
- **Manipulability** — scalar measure of how well-conditioned the Jacobian is at a configuration; w = √det(JJᵀ).
- **Singularity** — a configuration where the Jacobian loses rank; the robot cannot move in some direction.
- **SLAM** — simultaneous localization and mapping; estimating pose and building a map concurrently.
- **Sense-plan-act loop** — the canonical closed-loop control architecture: perceive, decide, execute, repeat.
- **Teleoperation** — direct human control of a robot through a master device (joystick, exoskeleton, haptic interface).
- **Trajectory** — a time-parameterized path through configuration or task space.
- **Workspace** — the set of end-effector poses reachable by the robot; dexterous workspace requires full orientation capability.
- **Wrench** — a six-dimensional force vector (three forces + three moments) applied at a point.

## 17. Further Reading

For readers continuing into the treatise's specialist volumes: Craig's *Introduction to Robotics* (kinematics, dynamics, control — the standard textbook) and Siciliano & Khatib's *Handbook of Robotics* (comprehensive reference) anchor the theory. Spong, Hutchinson & Vidyasagar's *Robot Modeling and Control* covers dynamics and control rigorously. For perception, Thrun, Burgard & Fox's *Probabilistic Robotics* and Cadena et al.'s SLAM surveys are canonical. Bekey's *Autonomous Robots* and Murphy's *Introduction to AI Robotics* cover the systems level. Recent surveys on learned manipulation (e.g., Kress-Gazit et al., *Robots That Can Adapt Like Animals*) track the learning-based frontier.

## 18. Summary

Robotics integrates sensing, perception, planning, control, and actuation into autonomous or semi-autonomous machines. From industrial arms to humanoids to drones, robots are transforming manufacturing, healthcare, logistics, and exploration. Mathematical foundations (kinematics, dynamics, control) underpin all systems; modern advances in deep learning and foundation models enable learned behaviors. Core challenges remain dexterity, common sense reasoning, long-term autonomy, and safe human interaction.

## Appendix A. Robotics Ethics, Governance, and Liability

As robots enter public spaces, three ethical-legal questions dominate policy: **safety liability** (who is responsible when a robot injures someone — manufacturer, integrator, or operator), **labor displacement** (automation's effect on employment, with estimates ranging from 10-40% of tasks automatable by 2030 depending on methodology), and **autonomous weapons** (the Campaign to Stop Killer Robots and the UN debates on Lethal Autonomous Weapons Systems).

Governance structures are emerging: the EU AI Act classifies robots and AI systems by risk tier, imposing conformity assessments on "high-risk" applications (medical, critical infrastructure, employment). ISO 13482 covers personal care robots; ISO 10218 and TS 15066 cover industrial. The emerging consensus is **human-in-the-loop requirements** for high-stakes decisions — a robot may recommend, but a certified human must authorize actions with irreversible consequences.

For engineers, the practical implications are documentation and traceability: every deployed system needs a risk file, validation records, and an incident-reporting pathway. The robotics community's professional societies (IEEE RAS, IFR) publish ethics guidelines; ACM's FAccT conference tracks algorithmic accountability. The deeper challenge — encoding human values into robot decision-making — remains unsolved: specification gaming (robots exploiting literal instructions), reward hacking in learned policies, and the alignment problem all appear in robotics contexts, often in more concrete form than in pure software because physical actions have irreversible consequences.

## Appendix B. Further Case Study: Surgical Robotics

The da Vinci Surgical System illustrates robotics' highest-stakes application. It is not autonomous — it is a teleoperation platform: the surgeon sits at a console, manipulates master controls, and the system scales hand motions (typically 3:1 or 5:1 motion scaling), filters tremor (10-15 Hz band-stop filtering), and enforces kinematic constraints. Four patient-side arms provide three tool arms and one endoscope arm; wristed instruments with 7 DOF each exceed human wrist dexterity.

Clinical evidence: da Vinci has been used in millions of procedures since FDA clearance in 2000; studies show reduced blood loss and shorter hospital stays for prostatectomy and hysterectomy versus open surgery, though cost (>$1.5M per system plus ~$150K-200K annual service) limits adoption. The autonomy frontier — supervised autonomy for subtasks like suturing, vessel sealing, and retraction — is being explored with learning-based policies trained on surgical video, but regulatory frameworks require extensive validation before any autonomous surgical action.

The engineering lessons generalize: teleoperation demands ultra-low latency (<50 ms glass-to-glass for intuitive control), haptic feedback for force-sensitive tasks (still imperfect), and rigorous safety interlocks (the system freezes motion on excessive force or instrument collision). These same requirements — low latency, transparency, safety — define the design envelope for all remote robotic systems from space teleoperation to bomb disposal.
