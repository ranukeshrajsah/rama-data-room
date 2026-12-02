---
id: rob-10
title: "Autonomous Navigation: From Mobile Robots to Self-Driving Vehicles"
domain: robotics
subdomain: autonomous_navigation
abstract: "Autonomous navigation enables robots and vehicles to move through environments without human control — perceiving, localizing, planning, and executing motion safely. This treatise covers navigation architectures, localization and mapping for navigation, path planning and obstacle avoidance, control for different platforms (wheeled, legged, aerial), safety and reliability, sensor fusion, standards and regulations, and applications from warehouse robots to self-driving cars."
keywords: [autonomous navigation, mobile robot navigation, self-driving, path planning, obstacle avoidance, SLAM navigation, vehicle control, safety]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Thrun Probabilistic Robotics, Siciliano & Khatib Handbook of Robotics, Thrun et al. 2006 Stanley autonomous vehicle, Paden et al. 2016 survey autonomous vehicles]
evidence_class: widely_accepted_practice
related: [rob-07, rob-08, rob-09, rob-11]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/10_autonomous_navigation.md
document_type: document
last_reviewed: 2026-11-25
---

# Autonomous Navigation: From Mobile Robots to Self-Driving Vehicles

## 1. Autonomous Navigation Overview

Autonomous navigation enables machines to move through environments without continuous human control — robots, drones, self-driving vehicles, AGVs. Navigation requires: perception (understand environment), localization (know where you are), mapping (build/understand map), planning (decide where to go), control (execute motion safely).

Applications: warehouse robots, delivery drones, self-driving cars, agricultural robots, exploration robots, AR navigation.

## 2. Navigation Architecture

### 2.1 Sense-Plan-Act loop

Navigation follows the classic loop:

1. **Sense**: read sensors (LiDAR, cameras, GPS, IMU, wheel encoders).
2. **Localize**: estimate pose in map/environment.
3. **Map**: build/update environment representation (SLAM).
4. **Plan**: compute path/trajectory to goal.
5. **Control**: execute motion commands.
6. **Repeat**: continuous loop at sufficient frequency.

### 2.2 Navigation stack components

- **Perception**: object detection, semantic segmentation, obstacle detection.
- **Localization**: pose estimation (GPS, SLAM, particle filter).
- **Mapping**: occupancy grid, point cloud, semantic map.
- **Global planning**: path planning on map (A*, RRT on roadmap).
- **Local planning**: real-time obstacle avoidance, trajectory optimization.
- **Control**: low-level motion control (PID, MPC).

## 3. Localization for Navigation

Navigation requires accurate pose:

- **GPS/GNSS**: outdoor, absolute position — RTK for centimeter accuracy.
- **SLAM**: simultaneous localization + mapping — works indoors, GPS-denied.
- **Visual-inertial odometry**: camera + IMU — drift over time, needs loop closure.
- **LiDAR odometry**: laser scan matching — accurate, expensive.
- **Sensor fusion**: combine GPS + IMU + wheel odometry + visual — robust localization.

## 4. Mapping for Navigation

Environment representation for planning:

- **Occupancy grid**: 2D grid — free/occupied/unknown cells. Standard for 2D navigation.
- **Costmap**: occupancy grid + inflation (obstacle clearance) — for local planning.
- **Point cloud map**: 3D geometry — for manipulation, detailed navigation.
- **HD map**: high-definition map with lane markings, traffic signs — for autonomous vehicles.
- **Semantic map**: add labels (road, sidewalk, building) — for understanding.

## 5. Path Planning and Obstacle Avoidance

### 5.1 Global planning

Plan path from start to goal on map:

- **Grid-based**: A*, Dijkstra on occupancy grid — optimal but can be slow for large maps.
- **Sampling-based**: RRT, PRM on configuration space — handles high-dimensional.
- **Roadmap**: precomputed graph — fast queries, good for repeated navigation.

### 5.2 Local planning and obstacle avoidance

Real-time collision avoidance:

- **DWA** (Dynamic Window Approach): sample velocity commands, evaluate trajectories — ROS standard.
- **TEB** (Timed Elastic Band): optimize trajectory in space-time — smooth, avoids moving obstacles.
- **MPC** (Model Predictive Control): optimize over horizon — handles constraints, disturbances.
- **Vector Field Histogram (VFH)**: steering direction based on obstacle density.
- **Potential fields**: attractive (goal) + repulsive (obstacles) forces — simple but local minima issues.

### 5.3 Dynamic obstacle avoidance

Moving obstacles (pedestrians, vehicles):

- **Prediction**: predict obstacle trajectories — linear, learned models.
- **Time-parameterized planning**: plan in space-time — avoid predicted positions.
- **Reactive methods**: velocity obstacles, ORCA — real-time avoidance.

## 6. Control for Different Platforms

### 6.1 Wheeled robots

- **Differential drive**: two wheels, rotate in place — simple, common.
- **Ackermann steering**: car-like — front steering, can't rotate in place.
- **Omnidirectional**: mecanum wheels, holonomic — move any direction.

Control: velocity commands → motor control. Non-holonomic constraints (can't move sideways) complicate planning.

### 6.2 Legged robots

- **Quadrupeds**: four legs — stable, traverse rough terrain (Spot, ANYmal).
- **Bipeds**: two legs — humanoid locomotion, dynamic walking.

Control: balance + trajectory tracking — whole-body control, ZMP (Zero Moment Point), capture point. More complex than wheeled.

### 6.3 Aerial robots (drones)

- **Multirotor**: quadcopter, hexacopter — hover, agile, limited endurance.
- **Fixed-wing**: efficient long-range — needs forward motion.

Control: attitude + position control — cascaded PID, MPC. Wind disturbance significant.

## 7. Safety and Reliability

Autonomous navigation must be safe:

- **Collision avoidance**: guaranteed obstacle avoidance — safety-certified planning.
- **Fail-safe**: emergency stop, fallback behavior — safe state on failure.
- **Redundancy**: sensor redundancy, compute redundancy — handle failures.
- **Certifiable systems**: formal verification for safety-critical — autonomous vehicles.
- **Standards**: ISO 26262 (automotive functional safety), UL 4600 (autonomous products).

### Safety layers

- **Perception safety**: detect humans, obstacles reliably — safety-rated perception.
- **Planning safety**: conservative planning, safety margins.
- **Control safety**: emergency braking, collision avoidance maneuvers.

## 8. Sensor Fusion for Navigation

Combine multiple sensors for robust perception:

- **Camera + LiDAR**: semantic understanding + accurate geometry.
- **IMU + wheel odometry**: high-rate motion + drift correction.
- **GPS + IMU**: absolute position + continuous orientation.
- **Radar + camera**: all-weather perception + semantics.

Fusion via: Kalman filters, particle filters, factor graphs, learned fusion.

## 9. Autonomous Vehicles

Self-driving cars represent the most complex navigation challenge:

### 9.1 Levels of automation (SAE)

- **Level 0-2**: driver assistance — adaptive cruise, lane keeping.
- **Level 3**: conditional automation — driver must be ready to take over.
- **Level 4-5**: high/full automation — no driver needed.

### 9.2 Autonomous vehicle stack

- **Perception**: detect objects (vehicles, pedestrians, cyclists), lane detection, road understanding.
- **Localization**: GPS + HD map + SLAM — centimeter accuracy.
- **Prediction**: predict other agents' trajectories.
- **Planning**: route planning, behavior planning (lane change, turn), motion planning.
- **Control**: vehicle dynamics control — steering, throttle, brake.

### 9.3 Challenges

- **Edge cases**: rare scenarios — construction, debris, unusual drivers.
- **Sensor limitations**: weather (rain, snow, fog), lighting (night, glare).
- **Regulation**: legal frameworks, liability, certification — evolving.
- **Public acceptance**: trust, safety perception — psychological barrier.

## 10. Applications

- **Warehouse/AGV**: autonomous guided vehicles — logistics automation.
- **Delivery robots**: sidewalk delivery, last-mile — Starship, Serve.
- **Drones**: delivery, inspection, agriculture, search-and-rescue.
- **Self-driving cars**: ride-hailing, personal transport — Waymo, Tesla.
- **Agricultural robots**: autonomous tractors, harvesting — precision agriculture.
- **Mining**: autonomous haul trucks — underground, hazardous.
- **Service robots**: hotel, restaurant, cleaning robots.

## 11. Open Problems

- **Long-tail scenarios**: rare edge cases — robust generalization.
- **Adversarial conditions**: weather, lighting, sensor degradation.
- **Scalability**: city-scale deployment — fleet management, infrastructure.
- **Human interaction**: navigate among pedestrians, unpredictable humans.
- **Regulation and liability**: legal frameworks, insurance, responsibility.
- **Energy efficiency**: battery life, charging infrastructure.
- **Security**: prevent hacking, ensure system integrity.

## 12. The Costmap and Local Planning Mathematics

The workhorse of mobile navigation is the **costmap**: a 2D grid where each cell holds a traversal cost from 0 (free) to 254 (lethal/occupied), with inflation around obstacles. The inflation layer implements a critical safety concept — **clearance**: cells within the robot's inscribed radius are lethal, cells within its circumscribed radius have costs rising toward the obstacle, and beyond that, costs decay to free space. This encodes "don't just avoid collision, keep distance proportional to speed" into the planning representation itself.

Local planners consume the costmap at 10-30 Hz. The **Dynamic Window Approach (DWA)** samples velocity commands (v, ω) within the dynamically reachable window — velocities achievable given current velocity and acceleration limits — simulates each forward for a short horizon (~1-2 s), scores trajectories on goal heading, clearance, and velocity, and executes the best. DWA is simple, fast, and robust but produces jerky motion and can deadlock in narrow passages.

**Timed Elastic Band (TEB)** is the smoother alternative: represent the trajectory as a sequence of timed poses connected by elastic bands, and minimize a cost combining path length, obstacle clearance, and kinodynamic feasibility (velocity and acceleration limits) via gradient descent. TEB produces smooth, kinodynamically feasible trajectories and handles dynamic obstacles via time-parameterized costs — the standard in ROS `move_base` for differential-drive robots.

**Model Predictive Control (MPC)** for navigation solves a receding-horizon optimization: minimize tracking error to a reference path plus control effort, subject to dynamics, input limits, and obstacle constraints. Modern MPC handles the full vehicle dynamics (including tire slip for cars) and produces the smoothest, safest trajectories — at the cost of requiring an accurate dynamics model and significant compute (typically 10-50 Hz on automotive-grade hardware).

## 13. Vehicle Dynamics for Autonomous Driving

Self-driving cars require accurate vehicle dynamics models for control. The **bicycle model** (a.k.a. kinematic bicycle model) is the standard simplified model:

```
ẋ = v·cos(θ + β)
ẏ = v·sin(θ + β)
θ̇ = (v/L)·tan(δ)
β  = arctan((l_r/L)·tan(δ))    # sideslip angle
```

where v is speed, δ is steering angle, L is wheelbase, and l_r is distance from rear axle to CG. This model captures the essential non-holonomic constraint (no lateral motion) and is accurate below ~0.3g lateral acceleration. For aggressive driving or low-friction surfaces, the **dynamic bicycle model** adds tire slip angles and lateral force saturation — necessary for emergency maneuvers.

The **Stanley controller** (used in early self-driving cars) combines cross-track error and heading error: steer toward the path with a correction proportional to cross-track error divided by speed — simple, robust, and the controller that won the 2005 DARPA Grand Challenge. Modern systems use MPC with the full dynamics model and explicit friction constraints.

**Localization for autonomous vehicles** is uniquely demanding: centimeter-level accuracy is required for lane keeping, achieved by fusing RTK-GPS (when available), wheel odometry, IMU, and LiDAR/camera localization against HD maps. The HD map provides lane geometry, traffic signs, and road boundaries — the vehicle localizes *against the map* rather than building one, which is why HD maps must be maintained and why they remain a bottleneck for scaling.

## 14. Safety Validation and the SOTIF Problem

Autonomous vehicle safety operates on two distinct problems:

- **Functional safety (ISO 26262):** the system behaves as specified — hardware faults, software bugs, sensor failures are detected and handled safely. ASIL-D (the highest automotive safety integrity level) requires quantitative failure metrics: random hardware failure rates <10⁻⁸/hour, diagnostic coverage >99%.
- **Safety of the Intended Functionality (SOTIF, ISO 21448):** the system behaves as designed but the *design itself* is insufficient — the "long tail" of rare scenarios (a child chasing a ball into the street, a truck shedding its load, police tape across a lane) that no amount of testing covers exhaustively.

SOTIF is the harder problem because it cannot be solved by redundancy — it requires scenario-based verification: enumerate the operational design domain (ODD), identify triggering conditions, and demonstrate safety for each. Waymo's approach — millions of miles of real-world driving plus simulation of billions of scenarios — illustrates the scale required. UL 4600 provides the evaluation framework for autonomous products; regulators increasingly require disclosed safety cases before deployment.

## 15. Exercises

1. **Costmap design.** For a robot 0.5 m in diameter navigating a 1.2 m wide corridor, compute the inflation radius and cost gradient needed to guarantee collision-free passage at 1 m/s. What happens at 2 m/s?
2. **DWA simulation.** Implement DWA for a differential-drive robot: sample (v, ω) commands, simulate trajectories, score by goal heading + clearance + velocity. Test in a cluttered environment and measure deadlock frequency.
3. **Bicycle model.** For a car with wheelbase L = 2.7 m, simulate a lane change at 20 m/s with steering angle δ = 0.05 rad. Compute the path curvature and sideslip angle. At what speed does the kinematic model become invalid?
4. **Safety case.** Draft a safety case for a delivery robot operating on sidewalks: identify the ODD, list 10 triggering conditions for SOTIF analysis, and specify the safety mechanisms for each.
5. **Localization fusion.** Design an EKF fusing RTK-GPS (σ = 2 cm when available), wheel odometry (drift 1%/100 m), and IMU (bias random walk). Specify the state vector, process model, and measurement models.
6. **MPC vs. DWA.** Compare MPC and DWA for a warehouse AMR: compute budget, trajectory quality, obstacle avoidance guarantees, and failure modes. Which would you choose for a fleet of 500 robots and why?

## 16. Summary

Autonomous navigation enables machines to move safely through environments: perception detects obstacles and objects, localization determines pose, mapping builds environment representation, planning computes collision-free paths, and control executes motion. Different platforms (wheeled, legged, aerial) require different control strategies. Safety and reliability are paramount — sensor redundancy, fail-safe mechanisms, and certified systems. Applications span warehouse robots, delivery drones, self-driving vehicles, agricultural robots, and service robots. The field continues advancing toward higher levels of autonomy and broader deployment.

## Appendix A. Behavior Planning and the ODD Framework

Between route planning ("which roads to take") and motion planning ("how to steer through this intersection") sits **behavior planning** — the layer that decides *what* the vehicle should do semantically: change lanes, yield, merge, overtake, stop for a pedestrian. Behavior planning operates on the predicted scene rather than raw geometry, using rules, cost functions, and learned policies to select among discrete maneuvers.

The **Operational Design Domain (ODD)** formalizes where a system is allowed to operate: the combination of environmental conditions (weather, lighting, road type), operational constraints (speed limits, geographic boundaries), and scenario categories it has been validated for. Every safety claim is ODD-relative — "the system is safe" always means "safe within ODD X." Regulatory frameworks (UL 4600, ISO 21448) require explicit ODD documentation; deployment outside the ODD requires re-validation. This is why "geo-fenced" robotaxis are the realistic near-term deployment model — the ODD is a mapped region with known characteristics, not "anywhere."

**Scene prediction** feeds behavior planning: each detected agent (vehicle, pedestrian, cyclist) gets a trajectory prediction with uncertainty — typically a mixture model over possible futures (continue straight, turn, brake) rather than a single forecast. The behavior planner evaluates candidate maneuvers against predicted trajectories: a lane change is safe if all predicted futures of the target-lane vehicle leave adequate gap; an unprotected left turn requires gap acceptance analysis against oncoming traffic distributions. The cost of a maneuver combines progress toward goal, risk (collision probability × severity), comfort (jerk, acceleration limits), and rule compliance (traffic laws as hard constraints or high-cost soft constraints).

## Appendix B. Multi-Level Planning Architecture in Production Systems

Production autonomous systems decompose planning into four timescale-separated layers, each with its own update rate and optimization horizon:

- **Route planning (minutes, global):** computes the sequence of roads/waypoints from origin to destination on an HD map or road network — Dijkstra/A* over a sparse graph. Updates only when the route is invalidated (road closure, user reroute).
- **Behavior planning (seconds, tactical):** selects maneuvers — lane keep/change, turn, stop, yield — by evaluating discrete options against predicted agent trajectories over a 5-10 s horizon.
- **Motion planning (0.1-1 s, trajectory):** generates a smooth, dynamically feasible trajectory to the behavior-selected target — polynomial or clothoid paths for cars, lattice search or optimization for robots.
- **Control (10-1000 Hz, execution):** tracks the trajectory with MPC or PID, handling disturbances and model errors in real time.

The separation is essential because each layer optimizes a different objective at a different timescale: route planning optimizes global efficiency (ETA), behavior planning optimizes tactical safety and progress, motion planning optimizes smoothness and feasibility, control optimizes tracking accuracy. A failure at one layer propagates predictably — a missed pedestrian detection corrupts prediction, which corrupts behavior selection, which the control layer cannot recover if the trajectory is already committed. This is why **fallback behavior** is designed at every layer: if prediction confidence drops, behavior planning defaults to conservative (slow down, increase following distance); if localization degrades, the vehicle pulls over — the "minimal risk maneuver" defined in the safety case.

## Appendix C. Localization Modalities for Ground Vehicles

Ground vehicle localization has evolved through three generations:

1. **GNSS-centric:** RTK-GPS provides 2-5 cm absolute position at 5-20 Hz — the foundation of early robotaxis and precision agriculture. Limitation: urban canyons and tunnels cause outages; the vehicle must coast on dead reckoning and re-converge.
2. **Map-relative:** localize against prior HD maps using LiDAR/camera — scan matching or feature registration against the map's point cloud. Provides centimeter accuracy *relative to the map* but drifts over time without absolute references; requires periodic GNSS or landmark corrections.
3. **SLAM-centric:** build the map online (LiDAR SLAM, visual-inertial) — works anywhere but accumulates drift and is computationally expensive; now primarily used for mapping vehicles and validating HD maps rather than production localization.

Production systems fuse all three: GNSS for absolute anchoring (when available), map-relative for precision lane-level position, and odometry/IMU for high-rate continuity. The fusion is typically a factor-graph optimization (GTSAM-style) rather than a simple EKF because the constraints are heterogeneous — GNSS position factors, map-matching factors, IMU preintegration factors, and zero-velocity updates — and batch optimization handles their different noise characteristics better than sequential filtering.

## Appendix D. Exercises (Additional)

7. **ODD definition.** Draft an ODD specification for a campus delivery robot: enumerate environmental conditions (indoor/outdoor, lighting, weather), operational constraints (speed, hours, zones), and interaction scenarios (pedestrians, vehicles, cyclists). What is the minimal set of conditions that defines a deployable ODD?
8. **Behavior selection.** At a four-way stop with a pedestrian crossing, enumerate the behavior options (proceed, yield, stop) and the prediction inputs needed to select safely. What happens if the pedestrian's trajectory prediction has high variance?
9. **Fallback design.** A robotaxi loses localization confidence (covariance exceeds threshold) while traveling 40 km/h on a highway. Design the minimal-risk maneuver: what should the vehicle do, how does it communicate to passengers and other road users, and what are the safety constraints?
10. **Map-relative vs. GNSS.** Compare localization accuracy requirements for (a) highway driving (lane keeping at 30 m/s), (b) parking (10 cm precision), and (c) intersection navigation (yield decisions). Which localization modality dominates each?
11. **Timescale separation.** Explain why running behavior planning at 100 Hz is wasteful and why running control at 1 Hz is dangerous. What determines the appropriate rate for each layer?
