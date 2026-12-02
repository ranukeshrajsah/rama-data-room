---
id: rob-14
title: "Autonomous Vehicles and Self-Driving Systems"
domain: robotics
subdomain: autonomous_vehicles
abstract: "Autonomous vehicles (AVs) perceive, decide, and act on roads without continuous human control — the most complex robotic application. This treatise covers AV architecture (perception, prediction, planning, control), sensor suites (camera, LiDAR, radar), SAE automation levels, decision-making (behavior planning, motion planning), safety and validation, regulatory landscape, and the path to widespread deployment."
keywords: [autonomous vehicles, self-driving, AV, perception, prediction, planning, control, SAE levels, LiDAR, sensor fusion]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Paden et al. 2016 survey autonomous vehicles, Thrun et al. 2006 Stanley, Montemerlo et al. 2008 Junior, Waymo/Tesla technical reports, SAE J3016]
evidence_class: widely_accepted_practice
related: [rob-09, rob-10, rob-11]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/14_autonomous_vehicles.md
document_type: document
last_reviewed: 2026-11-25
---

# Autonomous Vehicles and Self-Driving Systems

## 1. The AV Vision

Autonomous vehicles perceive the environment, predict other agents' behavior, plan safe trajectories, and execute driving maneuvers without continuous human control. Promises: reduced accidents (human error causes ~94% of crashes), increased mobility (elderly, disabled), reduced congestion, parking efficiency. Reality: complex, safety-critical, heavily regulated — deployment slower than predicted.

## 2. AV System Architecture

### 2.1 Perception stack

Understand the environment:

- **Object detection**: vehicles, pedestrians, cyclists, traffic signs — 3D bounding boxes.
- **Lane detection**: lane markings, road boundaries — drivable area.
- **Semantic segmentation**: road, sidewalk, buildings — scene understanding.
- **Depth estimation**: distance to objects — stereo, LiDAR.
- **Scene understanding**: traffic light state, construction zones, unusual situations.

Sensor fusion: camera (semantics) + LiDAR (geometry) + radar (velocity) + HD map (prior knowledge).

### 2.2 Localization and mapping

Know where vehicle is:

- **HD maps**: high-definition maps with lane geometry, traffic signs, road features — pre-mapped.
- **Localization**: GPS + IMU + LiDAR + camera — centimeter accuracy via map matching + SLAM.
- **Real-time mapping**: update map for changes — construction, accidents.

### 2.3 Prediction

Predict other agents' behavior:

- **Trajectory prediction**: where will vehicles/pedestrians go? — motion models, learned models (LSTM, transformer).
- **Intention prediction**: will car change lanes? — behavior models.
- **Interaction modeling**: how agents influence each other — game theory, social models.

### 2.4 Planning

Decide what to do:

- **Route planning**: which roads to take — global route on map.
- **Behavior planning**: high-level decisions — lane change, turn, stop, yield. Finite state machines or learned policies.
- **Motion planning**: trajectory generation — smooth, collision-free, comfortable. Optimization-based (MPC), sampling-based.
- **Contingency planning**: backup plans for failures — safe fallback.

### 2.5 Control

Execute trajectory:

- **Vehicle dynamics**: bicycle model, Ackermann steering — non-holonomic constraints.
- **Control**: steering, throttle, brake — PID, MPC, LQR.
- **Actuation**: drive-by-wire — electronic control of steering, braking, throttle.

## 3. Sensor Suite

### 3.1 Cameras

- **Surround-view**: 360° coverage — object detection, lane detection, traffic signs.
- **Advantages**: rich semantics, color, texture, low cost.
- **Limitations**: lighting (night, glare), weather (rain, fog), no direct depth.

### 3.2 LiDAR

- **3D point cloud**: accurate geometry, works in darkness, long range (100-200m).
- **Advantages**: precise 3D, all-weather, reliable.
- **Limitations**: expensive, sparse, mechanical (moving parts fail), no color.

### 3.3 Radar

- **Range + velocity**: Doppler for moving objects — all-weather, long-range.
- **Advantages**: works in rain/fog, direct velocity, cheap.
- **Limitations**: low resolution, sparse, poor for static objects.

### 3.4 Ultrasonic/other

- **Ultrasonic**: short-range obstacle detection — parking, close-range.
- **HD map**: prior knowledge — lane geometry, traffic rules, road features.

### 3.5 Sensor fusion debate

Camera-only (Tesla) vs. LiDAR+camera (Waymo, Cruise) vs. radar+camera (Mobileye) — different philosophies:

- **Tesla**: pure vision + neural networks — no LiDAR/radar, relies on cameras + HD map-free approach.
- **Waymo**: LiDAR + camera + radar — redundant sensing, HD maps.
- **Mobileye**: camera + radar — vision-centric with radar backup.

## 4. SAE Automation Levels

SAE J3016 defines 6 levels:

- **Level 0**: No automation — human does everything.
- **Level 1**: Driver assistance — adaptive cruise, lane keeping (one function at a time).
- **Level 2**: Partial automation — combined functions (adaptive cruise + lane keeping), human monitors.
- **Level 3**: Conditional automation — vehicle handles most, human must be ready to take over.
- **Level 4**: High automation — vehicle handles all in defined conditions, no human needed.
- **Level 5**: Full automation — vehicle handles all conditions, no human needed.

Current deployment: Level 2 (consumer vehicles), Level 4 (robotaxis in limited areas — Waymo, Cruise).

## 5. Decision-Making and Planning

### 5.1 Behavior planning

High-level decisions:

- **Lane keeping/change**: maintain lane, change when needed.
- **Intersection handling**: turn, straight, yield — traffic rules.
- **Merging**: highway on-ramp merging — gap acceptance.
- **Obstacle avoidance**: detour around obstacles, construction.

Behavior planners: finite state machines, rule-based, or learned policies (reinforcement learning).

### 5.2 Motion planning

Trajectory generation:

- **Optimization-based**: minimize cost (comfort, efficiency, safety) subject to constraints — MPC, CHOMP.
- **Sampling-based**: RRT, PRM on trajectory space.
- **Learning-based**: end-to-end trajectory prediction — imitation learning, RL.

Constraints: vehicle dynamics, collision avoidance, comfort (jerk, acceleration limits), traffic rules.

### 5.3 Contingency and safety

- **Minimal risk maneuver**: safe fallback — pull over, stop.
- **Emergency braking**: automatic emergency braking (AEB) — collision avoidance.
- **Redundancy**: multiple systems for critical functions — fail-operational.

## 6. Safety and Validation

### 6.1 Safety challenges

- **Edge cases**: rare scenarios — construction, debris, unusual drivers, weather.
- **System failures**: sensor failures, compute failures, software bugs.
- **Adversarial conditions**: cyber attacks, sensor spoofing.
- **Human interaction**: unpredictable human drivers, pedestrians.

### 6.2 Validation approaches

- **Simulation**: millions of miles in simulation — scenario testing, adversarial testing.
- **Closed-track testing**: controlled environments — prove basic safety.
- **Public road testing**: limited deployment — Waymo, Cruise robotaxis.
- **Shadow mode**: system runs alongside human driver, logs decisions — collect data without risk.
- **Formal verification**: prove safety properties — hard for learning systems.

### 6.3 Safety standards

- **ISO 26262**: automotive functional safety — ASIL levels.
- **UL 4600**: autonomous product safety.
- **Regulatory**: NHTSA (US), UNECE (Europe), local regulations — evolving frameworks.

## 7. Regulatory Landscape

### 7.1 Deployment models

- **Geofenced robotaxis**: Waymo, Cruise — operate in defined areas (Phoenix, San Francisco).
- **Highway autonomy**: Aurora, Kodiak — freight on highways first.
- **Consumer vehicles**: Tesla Autopilot/FSD — Level 2/3, driver supervision.
- **Shuttles**: low-speed autonomous shuttles — campuses, airports.

### 7.2 Regulatory challenges

- **Liability**: who is responsible for crashes? — manufacturer, operator, passenger.
- **Insurance**: how to insure autonomous vehicles? — new models needed.
- **Certification**: how to certify safety? — no established framework.
- **Standards**: interoperability, communication (V2X) standards.

## 8. Current State and Challenges

### 8.1 Progress

- **Robotaxis**: Waymo 100k+ paid rides/week in Phoenix, SF — real deployment.
- **Highway trucking**: Aurora, Kodiak testing autonomous freight.
- **Consumer ADAS**: adaptive cruise, lane keeping, AEB — widespread Level 2.

### 8.2 Persistent challenges

- **Long tail**: rare scenarios — 'last 10%' is hardest.
- **Cost**: sensor suite expensive — need cheaper solutions.
- **Public acceptance**: trust, safety perception — psychological barrier.
- **Regulation**: unclear frameworks — slow approval.
- **Cybersecurity**: prevent hacking — vehicle security.

## 9. Future Directions

- **End-to-end learning**: learn driving policies directly from data — Tesla approach, others exploring.
- **Foundation models**: large models for driving — generalization, reasoning.
- **V2X communication**: vehicle-to-vehicle, vehicle-to-infrastructure — cooperative driving.
- **Swarm coordination**: multiple AVs coordinate — platooning, traffic optimization.
- **Shared mobility**: robotaxi fleets, autonomous shuttles — reduce car ownership.

## 10. Summary

Autonomous vehicles integrate perception (sensor fusion for object detection, lane detection, scene understanding), localization (HD maps + SLAM), prediction (trajectory forecasting), planning (behavior + motion planning), and control (vehicle dynamics). SAE levels define automation; current deployment at Level 2-4. Safety validation, regulation, and public acceptance remain key challenges. The field continues advancing toward higher autonomy, broader deployment, and integration with smart city infrastructure.

## 11. Formal Problem Formulation

### 11.1 Autonomous driving as a POMDP

The driving problem is most precisely modeled as a **Partially Observable Markov Decision Process (POMDP)** — a tuple $(S, A, T, R, \Omega, O, \gamma)$ where:

- $S$: vehicle pose, velocity, other agents' states, road geometry, traffic light states — none fully observable.
- $A$: steering angle, acceleration/brake commands (low-level) or high-level maneuvers (change lane, turn).
- $T(s' \mid s, a)$: transition dynamics — vehicle physics plus other agents' responses.
- $R(s, a)$: reward combining safety (collision penalty), progress (route progress), comfort (jerk, acceleration limits), efficiency (energy, time).
- $\Omega$: raw sensor measurements (images, point clouds, radar returns).
- $O(o \mid s)$: observation model — sensor noise, occlusion, weather degradation.
- $\gamma \in (0,1)$: discount factor.

In practice the full POMDP is intractable, so the system is decomposed: a **belief state** $b(s) = P(s \mid \text{history})$ is approximated (e.g., a particle filter or learned latent state), and planning operates on a short-horizon approximation. The behavior planner picks a maneuver $m \in \{\text{keep lane}, \text{change left}, \text{change right}, \text{turn}, \text{stop}\}$; the motion planner then solves the trajectory-level optimization conditioned on $m$.

### 11.2 The receding-horizon loop

Every planning cycle (~10–100 Hz) executes:

1. **Perceive**: fuse sensors → object list with 3D boxes, tracks, lane geometry.
2. **Predict**: for each tracked agent, sample $K$ future trajectories over horizon $H$ (~4–8 s).
3. **Behavior plan**: select high-level maneuver via FSM/rules/policy.
4. **Motion plan**: optimize trajectory $\tau = \{(x_t, y_t, \theta_t, v_t)\}_{t=1}^{H}$ minimizing cost subject to constraints.
5. **Control**: track $\tau$ with MPC/PID at ~100 Hz.

This is a classic **sense–plan–act** loop, but with strict real-time deadlines: a 100 ms planning budget at 30 m/s means the vehicle travels 3 m before replanning, so safety margins must absorb latency and prediction error.

## 12. Vehicle Dynamics and Control

### 12.1 Kinematic bicycle model

The standard planning model treats the car as a bicycle with state $(x, y, \theta, v)$ (position, heading, speed) and wheelbase $L$. With steering angle $\delta$ and acceleration $a$:

$$\dot{x} = v \cos\theta, \quad \dot{y} = v \sin\theta, \quad \dot{\theta} = \frac{v}{L}\tan\delta, \quad \dot{v} = a$$

Derivation of the yaw-rate equation: the rear axle traces an arc of radius $R = L / \tan\delta$ (the instantaneous center of rotation lies on the line through the rear axle perpendicular to the rear wheel direction). The yaw rate is then $\dot\theta = v/R = (v/L)\tan\delta$. For small steering angles, $\tan\delta \approx \delta$ and the model is nearly linear in $\delta$ — this approximation underlies many LQR designs.

**Constraints**: $|\delta| \le \delta_{\max}$ (typically ~0.5 rad), $|a| \le a_{\max}$, and the non-holonomic constraint $\dot x \sin\theta - \dot y \cos\theta = 0$ (the vehicle cannot move sideways). The curvature of any trajectory is bounded by $\kappa_{\max} = \tan(\delta_{\max})/L$ — the minimum turning radius is $R_{\min} = L/\tan(\delta_{\max})$. For a sedan with $L = 2.7$ m and $\delta_{\max} = 0.5$ rad, $R_{\min} \approx 5.3$ m — this geometric fact explains why tight parking maneuvers require multi-point turns.

### 12.2 Dynamic bicycle model

At higher speeds the kinematic model ignores tire slip. The **dynamic bicycle model** adds lateral force $F_y = -C_\alpha \alpha$ (tire cornering stiffness $C_\alpha$ times slip angle $\alpha$), yielding states including sideslip angle $\beta$ and yaw rate $r = \dot\theta$:

$$\dot\beta = \frac{F_{yf} + F_{yr}}{m v} - r, \qquad \dot r = \frac{a F_{yf} - b F_{yr}}{I_z}$$

where $a, b$ are distances from CG to front/rear axles and $I_z$ is yaw inertia. This model is essential for stability control (ESC) and high-speed planning, where tires saturate and $C_\alpha$ becomes nonlinear.

### 12.3 Model predictive control

MPC solves, at each step, an optimization over horizon $N$:

$$\min_{u_{0:N-1}} \sum_{k=0}^{N-1} \ell(x_k, u_k) + \ell_f(x_N)$$
$$\text{s.t. } x_{k+1} = f(x_k, u_k), \quad x_k \in \mathcal{X}, \ u_k \in \mathcal{U}, \quad \text{collision constraints}$$

Typical stage cost $\ell$ weights lateral deviation from lane center, heading error, control effort, and jerk; constraints encode road boundaries, obstacle keep-out zones, and actuator limits. Because $f$ is nonlinear, the problem is a nonlinear program solved by SQP or interior-point methods in ~10–50 ms. MPC's receding-horizon nature makes it robust to disturbances: each cycle re-optimizes from the latest state estimate.

## 13. Perception and Sensor Fusion

### 13.1 Detection metrics

3D object detection is evaluated with **3D IoU** — intersection over union of predicted and ground-truth cuboids — and **mAP** (mean average precision) over the IoU threshold (commonly 0.7 for vehicles). Non-maximum suppression (NMS) deduplicates overlapping detections: sort candidates by score, greedily keep a box and discard any box with IoU above a threshold (e.g., 0.5–0.7). Learned variants (soft-NMS, learned NMS) reduce the failure mode where two nearby objects suppress each other.

### 13.2 Multi-object tracking

Detection alone is not enough — the system must maintain persistent identities. A standard pipeline is **detect → associate → track**:

- **Association**: Hungarian algorithm on a cost matrix of detection–track IoU/embedding distance.
- **Track state**: constant-velocity or constant-turn Kalman filter per object: state $(x, y, \dot x, \dot y)$, measurements from detections.
- **Track management**: birth after $M$ consecutive hits, death after $N$ misses.

### 13.3 Kalman filter update (recap)

For a linear-Gaussian track, the predict/update cycle is:

$$\hat{x}^-_{k} = F \hat{x}_{k-1}, \quad P^-_{k} = F P_{k-1} F^\top + Q$$
$$K_k = P^-_{k} H^\top (H P^-_{k} H^\top + R)^{-1}, \quad \hat{x}_k = \hat{x}^-_{k} + K_k (z_k - H \hat{x}^-_{k})$$

Sensor fusion generalizes this: camera gives bearing/range with pixel-level noise; LiDAR gives precise position; radar gives radial velocity via Doppler. Each sensor contributes its own measurement model $H_i$ and noise covariance $R_i$; the fused estimate weights measurements inversely by covariance — precise LiDAR geometry dominates position, radar dominates velocity. **Time synchronization** across sensors (hardware triggering or timestamp interpolation to a common clock) is a hard engineering requirement; even 50 ms of skew between camera and LiDAR at 30 m/s is a 1.5 m positional error.

## 14. Prediction

Trajectory prediction is fundamentally multimodal: at an intersection a car may turn left, go straight, or turn right. Modern approaches:

- **Marginal motion models**: constant velocity, constant turn rate — fast but ignore interactions.
- **Manoeuvre-based models**: classify intent first (turn/straight/stop), then regress trajectory conditioned on intent.
- **Interaction-aware models**: social pooling / graph attention (e.g., trajectory prediction with agent-agent interaction graphs), where each agent's prediction conditions on neighbors' predicted paths.
- **Generative models**: conditional VAEs, normalizing flows, and diffusion models producing a distribution over futures; evaluation via minimum average displacement error (minADE) over $K$ samples and miss rate.

A critical subtlety is the **prediction–planning coupling**: a planner that treats predictions as independent samples will be overly conservative; one that assumes rational agent response (game-theoretic / level-$k$ reasoning) can exploit cooperation but risks assuming away adversarial or erratic human behavior. Production systems typically bound agent rationality — assume others obey traffic rules and act approximately optimally, but never assume they will yield.

## 15. Planning Formalization

### 15.1 Motion planning cost

A typical trajectory cost:

$$J(\tau) = w_{\text{ref}} J_{\text{ref}} + w_{\text{comf}} J_{\text{comf}} + w_{\text{eff}} J_{\text{eff}} + \sum_{o \in \mathcal{O}} w_{\text{col}} J_{\text{col}}(\tau, o)$$

where $J_{\text{ref}}$ penalizes deviation from lane center/desired speed profile, $J_{\text{comf}}$ penalizes jerk and lateral acceleration, $J_{\text{eff}}$ rewards progress/energy, and $J_{\text{col}}$ is a collision cost computed against predicted agent trajectories (often a swept-volume or time-indexed distance check: penalize when $\|p_{\text{ego}}(t) - p_o(t)\| < d_{\text{safe}}$ for any predicted sample $t$).

### 15.2 Sampling vs. optimization

- **Optimization (MPC/CHOMP-style)**: converges to local optima; excellent for the final trajectory refinement once a corridor is chosen. Corridor selection (which lane sequence) is the combinatorial part handled by the behavior planner or a lattice planner.
- **Sampling (RRT*, PRM)**: globally explores trajectory space; useful for unstructured scenarios (parking, off-road) but too slow for 10 Hz urban driving without heavy engineering.
- **Lattice planning**: discretize state space into a graph of dynamically feasible motions (e.g., closed-form clothoid/LQR-tracked arcs); A* over the lattice gives near-optimal feasible trajectories fast — a workhorse in robotaxi stacks.

## 16. Worked Example: Unprotected Left Turn

Scenario: ego vehicle approaches an unprotected left turn at a two-lane-per-direction intersection; oncoming traffic; a pedestrian may be crossing.

1. **Perception**: camera+LiDAR detect 4 oncoming vehicles (tracks with velocity), 1 pedestrian near crosswalk (track with position), lane markings, traffic light state (red for cross street).
2. **Prediction**: oncoming vehicles predicted to continue straight at ~12 m/s with ±0.5 m lateral spread over 5 s; pedestrian predicted to cross in ~4 s.
3. **Behavior**: FSM selects "prepare left turn": decelerate to ~5 m/s, stop line before crosswalk, gap assessment.
4. **Gap acceptance**: compute time-to-arrival $t_{\text{gap}}$ for each oncoming vehicle to reach conflict zone; accept if minimum $t_{\text{gap}} > t_{\text{turn}} + t_{\text{safety}}$ where $t_{\text{turn}}$ is the turn execution time (~3.5 s for a 90° turn at intersection geometry) and $t_{\text{safety}}$ a buffer (~1–2 s). If no gap, wait — potentially indefinitely, since AVs cannot legally proceed on red and cannot assume oncoming drivers will stop.
5. **Motion plan**: once gap accepted, optimize a clothoid-like arc with max lateral accel ~2 m/s², tracking through the intersection while continuously re-checking that oncoming vehicles maintain predicted trajectories.
6. **Control**: MPC tracks the arc; if any oncoming vehicle deviates toward ego (new prediction violates the gap assumption), abort — re-plan to stop before the conflict zone.

This example shows why AV planning is **contingency-rich**: every committed maneuver carries abort conditions evaluated at 10+ Hz.

## 17. System Comparison

| Dimension | Camera-only (Tesla-style) | LiDAR+camera+map (Waymo-style) | Radar+camera (Mobileye-style) |
|---|---|---|---|
| Primary strength | Rich semantics, cheap sensors, end-to-end learning | Precise 3D geometry, redundancy, strong localization | Long-range velocity, all-weather, low cost |
| Weakness | Depth ambiguity, weather/light sensitivity | Sensor cost/complexity, mechanical LiDAR failure modes | Sparse returns, poor static-object detail |
| Mapping | Minimal or learned (vector space / occupancy) | High-definition prior maps | HD maps or vision-only lane models |
| Compute | Large onboard NN inference | Multi-sensor fusion pipelines | Efficient vision pipeline |
| Failure modes | Adversarial visual conditions, rare-object recognition | LiDAR degradation (fog, heavy rain), cost | Radar multipath, camera limits |

## 18. Exercises

1. Derive the minimum turning radius for a vehicle with wheelbase $L = 2.8$ m and max steering $\delta_{\max} = 35°$. At what speed does a 90° turn require lateral acceleration exceeding 3 m/s²?
2. In the Kalman predict step, if $F = \begin{bmatrix}1 & \Delta t\\ 0 & 1\end{bmatrix}$ for position–velocity tracking, write $P^-$ explicitly and explain why uncertainty grows even without measurement noise.
3. Design a cost function for a lane-change maneuver: specify weights and justify the trade-offs between comfort (jerk) and progress.
4. In the unprotected-left-turn example, suppose an oncoming vehicle's predicted trajectory distribution is bimodal (70% straight, 30% lane-change toward ego's path). How should gap acceptance change?
5. Explain why a POMDP formulation is more accurate than a fully-observed MDP for driving, and identify which hidden-state components dominate the belief uncertainty.

## 19. Further Reading

- Paden, Čáp, Yong, Yershov, Frazzoli, "A Survey of Motion Planning and Control Techniques for Self-Driving Urban Vehicles," *IEEE T-RO* 2016.
- Thrun et al., "Stanley: The Robot that Won the DARPA Grand Challenge," *J. Field Robotics* 2006; Montemerlo et al., "Junior: The Stanford Entry in the Urban Challenge," *JFR* 2008 — canonical end-to-end AV case studies.
- SAE J3016 ("Taxonomy and Definitions for Terms Related to Driving Automation Systems") — the authoritative level definitions.
- ISO 26262 (functional safety) and UL 4600 (autonomous product safety) for certification frameworks.
- Gonzalez-Garcia et al., "How Does Traffic Law Influence Driving?" — behavioral gap analysis between learned policies and legal driving norms.
