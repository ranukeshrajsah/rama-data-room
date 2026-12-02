---
id: rob-13
title: "Industrial, Mobile, and Aerial Robotics"
domain: robotics
subdomain: robot_types_applications
abstract: "Robotics applications span industrial manipulators, mobile robots, and aerial systems — each with distinct challenges and capabilities. This treatise covers industrial robotics (manufacturing arms, welding, assembly), mobile robotics (AGVs, service robots, warehouse automation), aerial robotics (drones, UAVs, inspection), domain-specific robots (surgical, underwater, space), and the convergence of these platforms in modern applications."
keywords: [industrial robots, mobile robots, aerial robots, drones, AGV, warehouse robots, surgical robots, underwater robots, space robots]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Nof Handbook of Industrial Robotics, Siciliano & Khatib Handbook of Robotics, Floreano & Wood Introduction to Aerial Robotics, Fossen Handbook of Marine Craft Hydrodynamics]
evidence_class: widely_accepted_practice
related: [rob-01, rob-04, rob-10]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/13_industrial_mobile_aerial.md
document_type: document
last_reviewed: 2026-11-25
---

# Industrial, Mobile, and Aerial Robotics

## 1. Industrial Robotics

Industrial robots perform repetitive, precise, or hazardous tasks in manufacturing:

### 1.1 Manipulator types

- **Articulated arms**: jointed robot arms — 6-7 DOF, versatile. FANUC, ABB, KUKA, Yaskawa — dominant in automotive, electronics.
- **SCARA**: selective compliance arm — fast horizontal motion, vertical rigidity — assembly, pick-and-place.
- **Delta robots**: parallel kinematics — extremely fast (100+ picks/min) — packaging, sorting.
- **Cartesian robots**: gantry systems — X-Y-Z motion — CNC machining, 3D printing.

### 1.2 Applications

- **Welding**: spot welding (automotive), arc welding — precision, consistency.
- **Painting**: spray painting — uniform coverage, hazardous environment.
- **Assembly**: pick-and-place, screw driving, insertion — electronics, automotive.
- **Material handling**: palletizing, packaging, machine tending.
- **Inspection**: quality control, defect detection — vision-guided.
- **Dispensing**: glue, sealant application — precise, consistent.

### 1.3 Programming and deployment

- **Teach pendant**: guide robot through motions — traditional programming.
- **Offline programming**: CAD-based, simulation — faster deployment.
- **Vision-guided**: cameras for part recognition, pose estimation — flexible manufacturing.
- **Cobots**: collaborative robots — work alongside humans, easy programming.

## 2. Mobile Robotics

Mobile robots move through environments — wheeled, legged, tracked:

### 2.1 Wheeled robots

- **Differential drive**: two wheels, rotate in place — simple, common. Roomba, warehouse robots.
- **Ackermann**: car-like steering — can't rotate in place — autonomous vehicles.
- **Omnidirectional**: mecanum wheels — move any direction — industrial AGVs.
- **Tracked**: tank-like — traverse rough terrain — military, construction.

### 2.2 Legged robots

- **Quadrupeds**: four legs — stable, traverse rough terrain. Boston Dynamics Spot, ANYmal, Unitree Go1.
- **Bipeds**: two legs — humanoid locomotion. Atlas, Optimus, Figure.

Legged robots: complex control (balance, gait), but traverse stairs, uneven terrain — versatile.

### 2.3 Applications

- **Warehouse/AGV**: autonomous guided vehicles — logistics automation. Kiva/Amazon Robotics, Locus.
- **Service robots**: hotel delivery, restaurant serving, cleaning — Pudu, Keenon.
- **Delivery robots**: sidewalk delivery — Starship, Serve Robotics.
- **Agricultural robots**: autonomous tractors, weeding, harvesting — precision agriculture.
- **Exploration**: search-and-rescue, planetary rovers — Mars rovers, cave exploration.
- **Medical**: hospital delivery, disinfection robots.

## 3. Aerial Robotics (Drones/UAVs)

Unmanned aerial vehicles — flying robots:

### 3.1 Types

- **Multirotor**: quadcopter, hexacopter — hover, agile, limited endurance (20-60 min).
- **Fixed-wing**: efficient long-range — needs forward motion — surveillance, mapping.
- **Hybrid VTOL**: vertical takeoff + fixed-wing cruise — long-endurance, versatile.

### 3.2 Applications

- **Aerial photography**: real estate, cinematography, surveying.
- **Inspection**: infrastructure (power lines, pipelines, bridges), wind turbines.
- **Agriculture**: crop monitoring, spraying, precision farming.
- **Delivery**: package delivery — Wing, Zipline, Amazon Prime Air.
- **Search and rescue**: disaster response, missing persons.
- **Surveillance**: security, monitoring — military, civilian.
- **Mapping**: photogrammetry, LiDAR mapping — construction, archaeology.

### 3.3 Challenges

- **Battery life**: limited flight time — energy density constraints.
- **GPS-denied**: indoor, urban canyon — need visual-inertial navigation.
- **Regulation**: airspace rules, licensing, privacy concerns.
- **Safety**: collision avoidance, failsafe mechanisms.
- **Wind/weather**: disturbance rejection — robust control.

## 4. Domain-Specific Robots

### 4.1 Surgical robots

- **da Vinci**: teleoperated surgical system — minimally invasive surgery, tremor filtering, 3D visualization.
- **Orthopedic robots**: MAKO, ROSA — joint replacement precision.
- **Neurosurgical robots**: stereotactic guidance — precise targeting.
- **Challenges**: sterility, precision, safety — regulatory approval critical.

### 4.2 Underwater robots

- **ROVs** (Remotely Operated Vehicles): tethered — inspection, intervention.
- **AUVs** (Autonomous Underwater Vehicles): untethered — survey, exploration.
- **Applications**: offshore inspection, marine biology, archaeology, pipeline inspection.
- **Challenges**: pressure, communication (radio doesn't work underwater), navigation.

### 4.3 Space robots

- **Planetary rovers**: Mars rovers (Sojourner, Spirit, Opportunity, Curiosity, Perseverance) — autonomous exploration.
- **Orbital robots**: Canadarm — satellite servicing, space station maintenance.
- **Challenges**: extreme environments, communication delay, autonomy requirements.

### 4.4 Medical/rehabilitation robots

- **Exoskeletons**: wearable robots — assist walking, rehabilitation.
- **Prosthetics**: myoelectric, neural-controlled — replace lost limbs.
- **Rehabilitation robots**: Lokomat, Armeo — physical therapy assistance.

## 5. Convergence and Integration

Modern robotics converges across domains:

- **Humanoid robots**: combine manipulation + locomotion + social interaction — general-purpose platforms.
- **Multi-domain robots**: amphibious robots (land/water), flying cars (road/air).
- **Swarm robotics**: multiple simple robots cooperate — exploration, construction, agriculture.
- **Soft robotics**: compliant materials — safe interaction, delicate manipulation.

## 6. Challenges Across Domains

- **Autonomy**: operate without human intervention — perception, planning, decision-making.
- **Reliability**: operate for extended periods — maintenance, fault tolerance.
- **Safety**: operate safely near humans, in public spaces — certification, standards.
- **Cost**: affordable robots for widespread adoption.
- **Energy**: battery life, power efficiency — especially mobile/aerial.
- **Regulation**: legal frameworks, certification — varying by domain/country.

## 7. Future Directions

- **Foundation models for robotics**: large models for general robot control — RT-2, PaLM-E, OpenVLA.
- **General-purpose robots**: humanoids for diverse tasks — Figure, Tesla Optimus, Unitree.
- **Swarm intelligence**: coordinated multi-robot systems — construction, agriculture, search.
- **Soft robotics**: compliant, safe robots — human interaction, delicate tasks.
- **Space robotics**: lunar/Mars exploration, asteroid mining — extreme environments.

## 8. Industrial Robotics: Cell Design and Economics

An industrial robot "cell" is a system, not a robot: the manipulator plus end-effector, fixtures, safety guarding, part presentation, and integration. Cell design determines throughput more than the robot itself.

**Cycle time analysis:** a spot-welding cell targeting 60 jobs/hour has a 60-second takt time; each weld takes 2-3 s (approach, weld, retract), so the robot has ~50 s for part handling, waiting, and repositioning — the bottleneck is often part presentation (a conveyor or palletizer feeding parts), not robot speed. Offline programming and simulation (Delmia, Tecnomatix, RoboDK) verify reachability and cycle time before hardware commitment.

**Reachability and workspace:** the robot's position relative to the workpiece determines accessible orientations; a poorly placed fixture can make a reachable part unreachable. Cell layout is an optimization: minimize robot travel, maximize fixture accessibility, satisfy safety clearances (ISO 10218 requires safeguarding — fencing, light curtains, or safety-rated soft axes for collaborative cells).

**Economics:** a six-axis welding robot cell costs $100,000-200,000 installed; payback is typically 2-4 years at automotive volumes. The IFR reports ~4 million industrial robots installed globally, with welding and assembly comprising ~60% of installations. The growth frontier is cobots (force-limited, no fencing) in small-to-medium enterprises — cells from $30,000 that pay back in 12-18 months for high-mix, low-volume production.

## 9. Aerial Robotics: Flight Dynamics and Control

Multirotor flight is underactuated — four inputs (motor speeds) control six DOF. The standard control architecture is **cascaded PID**:

- **Inner loop (attitude, ~200-400 Hz):** desired roll/pitch/yaw rates → motor mixing. The quadrotor's rotational dynamics are approximately I·ω̇ = τ, where τ comes from differential motor thrust. The control allocation matrix maps desired body torques to motor commands.
- **Outer loop (position, ~50-100 Hz):** desired position/velocity → desired attitude. The position error is converted to a desired thrust vector (mostly vertical) and tilt angles — the quadrotor can only accelerate along its body z-axis, so horizontal motion requires tilting.

The equations of motion (neglecting drag): m·p̈ = R·[0,0,T]ᵀ − m·g, where T is total thrust and R is the rotation matrix. This underactuation is what makes quadrotor control interesting — you cannot command lateral force directly, only by tilting.

**State estimation** for drones is visual-inertial odometry (VIO) in GPS-denied environments: a downward or forward-facing camera + IMU, running VINS-Mono or OKVIS at 30-200 Hz. Wind disturbance is the dominant challenge — gusts of 5-10 m/s require robust control (disturbance observers, MPC with wind estimation) and sufficient thrust margin (typically 2× hover thrust).

**Battery energy density** (~250 Wh/kg for LiPo) is the fundamental constraint: a 1.5 kg quadrotor with a 200 Wh battery flies ~20-30 min — enough for inspection sorties but not persistent surveillance. Hydrogen fuel cells and tethered power are emerging alternatives.

## 10. Underwater and Space Robotics

**Underwater robotics** faces unique physics: no GPS (radio doesn't propagate), pressure increases ~1 atm per 10 m depth, and communication is acoustic (low bandwidth, ~kbps, high latency). ROVs (tethered) dominate intervention tasks — the tether provides power and high-bandwidth data but limits range and maneuverability. AUVs (untethered) use inertial navigation + Doppler velocity logs + sonar for localization — drift is corrected by surfacing for GPS or acoustic transponders. Manipulation underwater is especially hard: buoyancy, drag, and currents create constant disturbances; force control must compensate for the vehicle's own buoyancy and the arm's hydrodynamic forces.

**Space robotics** operates at the extreme: Mars rovers face 20-minute communication delays (Earth-Mars), requiring full autonomy for driving and science targeting; radiation requires hardened electronics (the RAD750 processor on Perseverance is radiation-hardened at ~200 MHz); and thermal cycling (-100°C to +20°C) stresses mechanisms. Canadarm and the newer Canadarm2/SSRMS demonstrate space manipulation at scale — capturing satellites, servicing the ISS — but every motion is teleoperated with careful collision avoidance because a mistake is unrepairable.

## 11. Exercises

1. **Cell design.** A welding cell must produce 80 bodies/hour. Each body requires 6 welds at 2.5 s each plus 8 s of part handling. Compute the minimum number of robots needed and the bottleneck if part handling is shared.
2. **Quadrotor control.** For a quadrotor with mass 1.5 kg and max thrust 30 N per motor (4 motors), compute max acceleration and the tilt angle needed for 3 m/s² horizontal acceleration.
3. **AUV localization.** An AUV dives to 500 m depth for 2 hours. Its INS drifts at 0.1% of distance traveled. Estimate position uncertainty at surfacing and design a correction strategy.
4. **Mars rover autonomy.** Perseverance's AutoNav plans 120 m traverses using stereo imagery. If wheel slip is 15% on loose regolith, compute the actual distance covered and the navigation error after 10 traverses without correction.
5. **Economic analysis.** Compare a $150K welding robot cell (2-year payback) with a $35K cobot cell (18-month payback) for a small manufacturer doing 200 welds/day. Which is more profitable over 5 years?
6. **Energy budget.** A delivery drone must fly 10 km round-trip carrying 2 kg payload. Compute required battery capacity given 150 Wh/kg energy density, 8 g/W hover efficiency, and 15% reserve. Is this feasible with current technology?

## 12. Summary

Robotics spans industrial manipulators (manufacturing automation), mobile robots (warehouse, service, delivery), aerial robots (drones for inspection, delivery, mapping), and domain-specific systems (surgical, underwater, space, medical). Each domain faces unique challenges — precision for industrial, navigation for mobile, endurance for aerial, safety for medical. Convergence toward general-purpose robots (humanoids) and foundation models promises transformative capabilities. As robots become more capable and affordable, applications will expand across society.

## Appendix A. Field Robotics: The Harshest Environments

Field robotics operates outside controlled environments — deserts, forests, disaster zones, polar regions — where the robot must be self-sufficient for days or weeks. The canonical example is the DARPA Robotics Challenge (2015), which tasked robots with navigating rough terrain, opening doors, cutting walls, climbing stairs, and driving vehicles — tasks requiring whole-body mobility, manipulation, and perception under severe constraints (no GPS, poor lighting, communication degradation).

Field robots share a common engineering pattern: **modularity and fault tolerance**. A field robot must survive individual component failures — redundant sensors, graceful degradation, remote monitoring with operator intervention when communication allows. The Mars rovers exemplify this: Perseverance has two computer systems (main + backup), radiation-hardened electronics, and autonomous driving that plans traverses of up to 120 m per sol using stereo vision — because Earth-Mars communication delay (4-24 minutes) makes real-time teleoperation impossible.

**Energy autonomy** is the second pillar: field robots must generate, store, and budget power for extended missions. Solar-powered rovers (Mars) balance energy collection against consumption — driving is energy-expensive, so the rover plans traverses to maximize science per watt-hour. Underwater AUVs use battery packs sized for mission duration; recharge requires surfacing (solar) or docking (wireless charging).

**Perception in unstructured environments** is the third challenge: field robots cannot rely on maps or GPS; they must build maps online (SLAM), detect traversable terrain (semantic segmentation of ground vs. obstacle vs. vegetation), and plan paths over 3D terrain with slope, roughness, and deformability constraints. The state of the art combines learned terrain classification (which surfaces are traversable) with geometric planning (which paths are collision-free) — a hybrid of the perception and planning chapters in this treatise.

## Appendix B. Swarm Robotics: Many Simple Robots, One Collective Behavior

Swarm robotics draws inspiration from ant colonies, bird flocks, and fish schools: many simple robots with local sensing and communication produce emergent collective behavior without centralized control. The canonical algorithms:

- **Boids / Reynolds flocking:** three rules — separation (avoid neighbors), alignment (match heading), cohesion (move toward group center) — produce realistic flocking from simple local rules. Used in drone light shows and search swarms.
- **Pheromone-based coordination:** robots deposit virtual or physical markers (like ants) that others sense and follow — used in exploration and foraging tasks where the environment itself is the communication medium.
- **Consensus and agreement:** robots exchange local estimates and converge on a shared value (average position, common heading, agreed-upon task allocation) via gossip protocols — provably convergent under connectivity assumptions.
- **Market-based task allocation:** robots bid on tasks based on local cost estimates; the auction mechanism allocates work without central planning — used in warehouse fleets and search-and-rescue.

Swarm advantages: **scalability** (adding robots doesn't require redesigning the controller — each robot runs the same local rules), **robustness** (no single point of failure — losing robots doesn't break the mission), and **coverage** (many small robots cover ground faster than one large robot). Disadvantages: limited individual capability (no robot can do complex manipulation), coordination overhead (communication bandwidth, interference), and difficulty handling tasks requiring tight synchronization (assembly, cooperative manipulation).

Production swarms remain niche — most deployed multi-robot systems (warehouse AMR fleets, agricultural drone swarms) use centralized or hierarchical coordination rather than true swarm intelligence, because the predictability and guarantees of centralized planning outweigh the elegance of emergence for commercial applications.

## Appendix C. Soft Robotics: Compliance as a Feature

Soft robotics replaces rigid links and joints with compliant materials — silicone elastomers, fluidic actuators, tendon-driven structures — enabling safe human interaction, conformal grasping, and movement through constrained spaces impossible for rigid robots.

**Applications:**

- **Grippers:** soft robotic grippers conform to object shape — grasping irregular objects (fruit, bottles, tools) without precise pose estimation or force control. The compliance is the control: squeeze gently and the gripper conforms; no need to model the object.
- **Medical:** soft endoscopic tools navigate tortuous anatomy; soft exoskeletons assist rehabilitation without rigid joints that could injure patients.
- **Exploration:** soft robots squeeze through gaps, navigate debris, and withstand impacts that would destroy rigid robots — search-and-rescue in collapsed buildings.
- **Locomotion:** soft robots walk, crawl, swim, and fly using compliant mechanisms — octopus-inspired arms, caterpillar-inspired crawlers, jellyfish-inspired swimmers.

The engineering challenge is **modeling and control**: soft robots deform continuously, making kinematics and dynamics infinite-dimensional and history-dependent (hysteresis, viscoelasticity). Current approaches use data-driven models (learned dynamics from interaction data), reduced-order models (piecewise constant curvature approximations), or model-free control (reinforcement learning on real hardware). The field is young — most soft robots are research prototypes, not products — but the safety and adaptability advantages guarantee continued investment.

## Appendix D. Comparative Analysis: Domain Requirements Matrix

| Domain | Precision | Autonomy | Endurance | Environment | Safety Criticality | Cost Sensitivity |
|---|---|---|---|---|---|---|
| Industrial arms | ±0.02-0.1 mm | Programmed | Continuous | Controlled | Medium (fencing) | High (ROI-driven) |
| Warehouse AMR | ±5 cm | High | 8-24 h shifts | Structured | Medium | Medium |
| Delivery drones | ±1-2 m landing | Medium | 20-60 min | Outdoor, variable | High (airspace) | High |
| Agricultural robots | ±10 cm | Medium | Hours-daylight | Unstructured outdoor | Medium | High |
| Surgical robots | ±0.1-1 mm | Teleoperated | Hours | Sterile, controlled | Extreme | Very high |
| Underwater ROV | ±10 cm | Low (tethered) | Days-weeks | Extreme pressure | Medium | Very high |
| Mars rovers | ±10 cm | High (delay) | Years | Extreme, no repair | High (mission) | Extreme |
| Cobots | ±0.1-0.5 mm | Programmed | Continuous | Human-adjacent | High (contact) | Medium |

The matrix reveals why no single robot architecture dominates: industrial arms optimize precision at the cost of autonomy; field robots optimize autonomy at the cost of precision; surgical robots optimize precision and safety at extreme cost. The convergence trend — humanoids combining manipulation + locomotion + social interaction — aims to break this trade-off, but current humanoids are expensive, fragile, and slow compared to task-specific robots. The likely near-term outcome is **domain-specific robots with general-purpose components**: a warehouse robot that uses a general-purpose arm for manipulation but a specialized chassis for navigation — modularity over monolithic generality.

## Appendix E. Exercises (Additional)

7. **Swarm vs. centralized.** For a 100-robot warehouse fleet, compare swarm-based task allocation (auction protocol) vs. centralized fleet management: communication overhead, scalability, fault tolerance, and predictability. Which would you choose and why?
8. **Soft gripper design.** Design a soft robotic gripper for picking irregular objects (fruit, tools) from a bin. Specify the actuator type (pneumatic, tendon, dielectric elastomer), sensing (pressure, curvature), and control strategy (open-loop compliance vs. closed-loop force).
9. **Field robot autonomy.** A Mars rover must traverse 500 m of unknown terrain in one sol. Given 20-minute communication delay, 100 Wh available energy, and stereo cameras + IMU + wheel odometry, design the autonomy stack: perception (terrain classification), planning (path over 3D terrain), and energy management (when to stop and recharge via RTG).
10. **Domain convergence.** Argue for or against the thesis that humanoid robots will replace task-specific robots (arms, AMRs, drones) within 20 years. What technical and economic barriers must fall?
