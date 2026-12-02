---
id: rob-07
title: "Robot Localization and Mapping"
domain: robotics
subdomain: localization_mapping
abstract: "Localization determines where a robot is in its environment; mapping builds representations of the environment. This treatise covers localization methods (GPS, WiFi, landmarks, particle filters), mapping types (metric, topological, semantic), SLAM algorithms, sensor fusion for localization, kidnapped robot problem, global localization, and applications in navigation, AR, and autonomous systems."
keywords: [robot localization, mapping, SLAM, particle filter, metric map, topological map, global localization, kidnapped robot, sensor fusion]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Thrun Probabilistic Robotics, Cadena et al. 2016 SLAM survey, Barfoot State Estimation for Robotics, Grisetti et al. 2007 tutorial]
evidence_class: widely_accepted_practice
related: [rob-05, rob-08, rob-09]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/07_localization.md
document_type: document
last_reviewed: 2026-11-25
---

# Robot Localization and Mapping

## 1. Localization: Where Am I?

Localization estimates robot's pose (position + orientation) in environment — prerequisite for navigation, mapping, and task execution. Challenges: sensor noise, dynamic environments, perceptual aliasing (similar-looking places), kidnapped robot (teleported without knowing).

Localization approaches:

- **Absolute localization**: determine pose from global reference (GPS, map matching).
- **Relative localization**: track motion from initial pose (odometry, visual odometry).
- **Global localization**: determine pose without prior — particle filter initialization.

## 2. Localization Methods

### 2.1 GPS/GNSS

Satellite-based positioning — outdoor, requires sky view:

- **GPS**: ~5-10m accuracy (consumer), ~1cm with RTK (Real-Time Kinematic).
- **Limitations**: indoor failure, urban canyons, jamming, drift.
- **Multi-constellation**: GPS + GLONASS + Galileo + BeiDou — improved coverage.

### 2.2 WiFi/Bluetooth fingerprinting

Location via wireless signal patterns:

- **WiFi RSSI**: signal strength from access points → location estimate.
- **Fingerprinting**: pre-survey signal patterns → match current measurements.
- **BLE beacons**: iBeacon, Eddystone — indoor positioning.
- **Accuracy**: 1-5m typical — good for indoor navigation.

### 2.3 Landmark-based localization

Detect known landmarks → triangulate position:

- **Visual landmarks**: QR codes, AprilTags, ArUco markers — precise pose estimation.
- **Natural landmarks**: distinctive features (buildings, signs) — feature matching.
- **UWB (Ultra-Wideband)**: precise ranging to anchors — 10-30cm accuracy.

### 2.4 Odometry

Estimate motion from wheel encoders, IMU:

- **Wheel odometry**: encoder counts → distance traveled — drifts over time (slippage, uneven surfaces).
- **Visual odometry**: camera-based motion estimation — more accurate, computationally expensive.
- **LiDAR odometry**: laser scan matching — accurate, expensive.

Odometry provides relative motion — drifts over time; must be corrected by absolute references (GPS, landmarks, loop closure).

## 3. Particle Filter Localization

Monte Carlo Localization (MCL) — represent belief as particle set:

### 3.1 Algorithm

1. **Initialize**: particles distributed over possible poses.
2. **Predict**: propagate particles by motion model (odometry).
3. **Update**: weight particles by measurement likelihood (sensor matches map).
4. **Resample**: focus particles on high-likelihood regions.

Handles: non-linear dynamics, non-Gaussian beliefs, multi-modal distributions (kidnapped robot recovery).

### 3.2 Applications

- **AMCL** (Adaptive Monte Carlo Localization): ROS standard — adaptive particle count.
- **Kidnapped robot**: reinitialize particles globally when lost — recover from teleportation.

## 4. Mapping

Build representation of environment:

### 4.1 Metric maps

Geometric representation — coordinates of obstacles/features:

- **Occupancy grid**: 2D grid — each cell occupied/free/unknown. Standard for navigation.
- **Point cloud map**: 3D points from LiDAR/SfM — dense geometry.
- **Feature map**: landmarks with positions — sparse, efficient.
- **TSDF (Truncated Signed Distance Function)**: implicit surface representation — KinectFusion.

Metric maps: precise geometry, but require localization (SLAM problem).

### 4.2 Topological maps

Graph representation — nodes (places) + edges (connections):

- **Nodes**: key locations (rooms, intersections).
- **Edges**: traversable paths between nodes.
- **Advantages**: compact, handles large environments, natural for planning.
- **Disadvantages**: less precise, need geometric info for execution.

### 4.3 Semantic maps

Add semantic labels to geometric/topological maps:

- **Object-level**: 'kitchen at (x,y)', 'door at (x,y)' — semantic landmarks.
- **Room-level**: 'bedroom', 'office' — room segmentation + classification.
- **Affordance**: 'graspable region', 'sittable surface' — actionable information.

Semantic maps enable: task-level planning ('go to kitchen'), human-robot interaction ('the cup is on the table').

## 5. SLAM: Simultaneous Localization and Mapping

Chicken-and-egg: need map for localization, need localization for mapping.

### 5.1 SLAM approaches

- **EKF-SLAM**: Extended Kalman Filter — state = robot pose + landmarks. Doesn't scale well (covariance grows).
- **Particle Filter SLAM**: RBPF (Rao-Blackwellized) — particles for trajectory, EKF for landmarks. FastSLAM.
- **Graph-based SLAM**: pose graph optimization — nodes (poses) + edges (constraints). G2O, GTSAM, Ceres. State-of-art for accuracy.
- **Direct methods**: minimize photometric error — DSO, LSD-SLAM.
- **Feature-based**: ORB-SLAM, SIFT-SLAM — feature matching + pose graph.

### 5.2 Visual-inertial SLAM

Fuse camera + IMU — complementary strengths:

- **Camera**: accurate but drifts, fails in low texture.
- **IMU**: high-rate, works in darkness, but drifts.
- **Fusion**: tightly-coupled (joint optimization) or loosely-coupled (separate + fuse).
- **Systems**: ORB-SLAM3 (visual-inertial), VINS-Mono, OKVIS, Basalt.

### 5.3 LiDAR SLAM

Laser-based mapping — accurate geometry:

- **LOAM**: LiDAR odometry and mapping — feature-based (edge, plane).
- **LeGO-LOAM**: ground-optimized — better for ground vehicles.
- **Cartographer**: Google — 2D/3D LiDAR SLAM, real-time.
- **LIO-SAM**: LiDAR-inertial odometry + mapping — tight fusion.

## 6. Loop Closure and Global Optimization

### 6.1 Loop closure

Detect when robot revisits location → correct accumulated drift:

- **Place recognition**: identify previously visited place — visual (DBoW, NetVLAD), LiDAR (scan context).
- **Pose graph optimization**: add loop closure constraint → optimize entire trajectory.

### 6.2 Global bundle adjustment

Jointly optimize all poses + landmarks — minimize reprojection error. Computationally expensive for large maps — incremental/approximate methods.

## 7. Multi-Robot Localization and Mapping

Multiple robots share map/localization:

- **Collaborative SLAM**: robots share observations → joint map.
- **Map merging**: combine individual maps — alignment challenges.
- **Distributed SLAM**: decentralized estimation — communication constraints.

## 8. Applications

- **Autonomous vehicles**: localization + mapping for navigation — HD maps, SLAM.
- **Robots**: warehouse navigation, service robots, exploration.
- **Drones**: GPS-denied navigation, indoor flight, inspection.
- **AR/VR**: visual positioning for overlay — device localization in environment.
- **Augmented reality**: align virtual objects with real world — need accurate pose.

## 9. Challenges and Open Problems

- **Kidnapped robot**: global re-localization — particle filter recovery.
- **Dynamic environments**: moving objects corrupt maps — dynamic SLAM.
- **Large-scale**: city-scale mapping — memory, computation.
- **GPS-denied**: indoor, underground, dense urban — need alternative localization.
- **Multi-robot**: coordination, communication, map sharing.
- **Semantic SLAM**: integrate object/scene understanding — beyond geometry.
- **Long-term autonomy**: maps change over time — lifelong mapping.

## 10. Particle Filter Mechanics in Detail

Monte Carlo Localization deserves a precise treatment because it is the most deployed localization algorithm in mobile robotics (as ROS's AMCL). The belief over pose is represented by N weighted particles {(x_i, w_i)} approximating the posterior p(x_t | z_{1:t}, u_{1:t}).

**Predict step:** each particle propagates through the motion model p(x_t | x_{t-1}, u_t) — typically a Gaussian-corrupted odometry model with separate noise for rotation and translation (the standard "odometry motion model" has five parameters α1..α5 scaling noise by rotation magnitude and translation distance). Particles that slip or collide get dispersed — the filter's spread honestly represents odometry uncertainty.

**Update step:** each particle's weight is the measurement likelihood p(z_t | x_t) — for a laser scan, the fraction of beam endpoints landing near occupied cells in the map (a "beam model" likelihood), often combined with a "likelihood field" precomputed distance transform for speed. Particles in perceptually aliased locations (a corridor looks like any corridor) retain moderate weight — this is why MCL maintains multi-modal hypotheses where EKF-based methods collapse.

**Resampling:** when the effective sample size N_eff = 1/Σw_i² drops below N/2, resample — systematic resampling draws N new particles from the weighted set, concentrating particles in high-likelihood regions. Without resampling, weight degeneracy concentrates all mass on one particle ("sample impoverishment"); without enough particles, the true pose falls between particles ("track loss"). AMCL adapts N between ~100 and ~5000 based on uncertainty — cheap when confident, thorough when lost.

**Kidnapped robot recovery:** when the robot is teleported or tracking diverges, likelihoods collapse for all particles; AMCL detects this (average weight below threshold) and reinitializes particles uniformly over the map — global relocalization. Convergence takes seconds to minutes depending on map size and perceptual distinctiveness.

## 11. Occupancy Grid Mapping Mathematics

The dominant metric map representation is the **occupancy grid**: a 2D lattice where each cell c holds the log-odds probability that it is occupied, L(c) = log[p/(1−p)]. Each LiDAR scan updates cells along each beam: the endpoint cell gains positive evidence (occupied), traversed cells gain negative evidence (free), using the log-odds inverse sensor model:

```
L(c) ← L(c) + log[p(z|occ)/p(z|free)]  for endpoints
L(c) ← L(c) + log[p(z|free)/p(z|occ)]  for traversed cells
```

This formulation is elegant because evidence accumulates additively — repeated observations reinforce confidence, and the clamp L ∈ [−L_max, +L_max] prevents overconfidence. A cell is occupied if L > 0 (p > 0.5); typical navigation thresholds use L > log(0.9/0.1) ≈ 2.2 for "definitely occupied."

Grid resolution is a trade-off: 5 cm cells suit corridor navigation, 2 cm for manipulation-adjacent tasks, 10+ cm for large-scale exploration. Memory scales as (area/resolution²) — a 100×100 m warehouse at 5 cm is 4M cells ≈ 4 MB as int8 — manageable, but city-scale mapping demands multi-resolution or sparse representations. Dynamic occupancy (doors opening/closing) requires the map to forget — achieved via log-odds decay or temporal windowing.

## 12. Scan Matching and Pose Graph Optimization

**ICP (Iterative Closest Point)** is the classical scan matcher: given a new LiDAR scan and a map, iterate (1) find nearest-neighbor correspondences between scan points and map points, (2) solve for the rigid transform minimizing point-to-point distances, (3) apply and repeat until convergence. ICP converges fast for small displacements (<1 m, <30°) but fails with large motion or repetitive geometry — LOAM and its descendants instead match on edge/plane features extracted from the scan, which is far more robust.

**Pose graph optimization** is the mathematical backbone of graph SLAM. The state is a set of poses {x_i} (robot positions/orientations at keyframes) and landmark positions. Constraints are edges: odometry edges between consecutive poses (from scan matching or visual odometry, with covariance from the matcher), and loop-closure edges detected when revisiting a place. The objective:

```
minimize Σ_edges ||z_ij − h(x_i, x_j)||²_{Σ_ij}
```

where z_ij is the measured relative transform, h is the predicted relative transform, and Σ_ij is the measurement covariance. Solved iteratively via Gauss-Newton or Levenberg-Marquardt over sparse linear systems — g2o, GTSAM, and Ceres are the standard libraries. A 10,000-pose graph optimizes in seconds; the sparsity structure (each pose connects to few neighbors) is what makes large-scale SLAM tractable. Modern systems add robust kernels (Huber, Cauchy) so that incorrect loop closures don't corrupt the map.

## 13. Exercises

1. **AMCL tuning.** A warehouse robot uses AMCL with 500 particles. After a GPS-denied corridor traversal, particle spread grows to cover 8 m². Estimate the resampling frequency needed and explain why systematic resampling beats multinomial.
2. **Occupancy grid.** Implement log-odds mapping for a 2D lidar: given a pose and scan, update a 10×10 m grid at 10 cm resolution. Plot the map after a square trajectory and verify loop closure sharpens walls.
3. **ICP failure.** Construct a scenario where ICP diverges (e.g., 180° rotation ambiguity in a symmetric corridor) and propose a feature-based alternative.
4. **Pose graph.** For a 4-pose trajectory with one loop closure, write the least-squares objective explicitly and explain why adding the loop-closure edge reduces trajectory error even though it adds a constraint.
5. **Kidnapped robot.** Design a recovery protocol: the robot detects tracking failure (avg. particle weight < threshold for 5 s). Specify the reinitialization strategy for a 50×50 m map and estimate expected recovery time.
6. **Multi-sensor.** Compare GPS+IMU EKF vs. AMCL+LiDAR for a delivery robot operating in a GPS-denied warehouse. Which is more robust to perceptual aliasing? Why?

## 14. Summary

Localization estimates robot pose via GPS, WiFi, landmarks, odometry, or particle filters; mapping builds metric (occupancy grids, point clouds), topological (graphs), or semantic (object-level) representations. SLAM solves the coupled problem of simultaneous localization and mapping — via EKF, particle filters, or graph optimization. Visual-inertial and LiDAR-inertial fusion improve robustness. Loop closure corrects drift. Applications span autonomous vehicles, robots, drones, and AR — enabling navigation in GPS-denied and dynamic environments.

## Appendix A. UWB and Infrastructure-Based Localization

Ultra-wideband (UWB) positioning is the emerging standard for high-precision indoor localization. UWB radios transmit nanosecond pulses; time-of-flight measurement between tag and anchors yields range estimates accurate to 10-30 cm, with multilateration from 4+ anchors giving 3D position. Unlike WiFi fingerprinting (which requires laborious site surveys and degrades with environmental changes), UWB provides absolute positioning in known infrastructure — used in warehouse asset tracking (where thousands of tags must localize simultaneously), autonomous mobile robots in structured facilities, and sports analytics.

The engineering trade-offs: infrastructure cost (anchors every 20-50 m), NLOS (non-line-of-sight) degradation (UWB signals penetrate walls poorly but reflect off metal — metallic shelving causes multipath), and update rate (typically 1-10 Hz per tag). Hybrid systems fuse UWB absolute position with odometry relative motion in an EKF — UWB corrects drift, odometry smooths UWB noise. For GPS-denied outdoor (urban canyons, tunnels), UWB is being extended with vehicle-to-everything (V2X) roadside anchors.

## Appendix B. Map Representations: A Deeper Comparison

The choice of map representation determines what the robot can do with its map:

- **Occupancy grids** are the default for navigation — simple, queryable ("is this cell free?"), and compatible with standard planners (A*, D*, lattice planners). Limitation: 2D grids ignore overhangs (a table above a floor is invisible); 3D voxel grids or ESDF (Euclidean Signed Distance Fields) fix this at higher memory cost.
- **Point clouds** preserve full 3D geometry — essential for manipulation and inspection — but are expensive to query and require nearest-neighbor structures (k-d trees, octrees) for real-time use.
- **Feature/landmark maps** are compact and efficient for localization — the EKF-SLAM approach — but lose geometric detail needed for obstacle avoidance.
- **Topological maps** excel at large-scale planning — a building's room-and-corridor graph compresses megabytes of geometry into kilobytes — but require a geometric layer for execution.
- **Semantic maps** add the labels that enable task-level reasoning ("the kitchen is north of the hallway") and human-robot interaction ("bring me the cup on the table").

Modern systems use **hybrid representations**: a topological layer for global planning, a metric occupancy layer for local navigation, and a semantic layer for task reasoning — the three-layer architecture of Kimera and similar semantic SLAM systems.

## Appendix C. Error Budgets and Covariance Propagation

Localization quality is fundamentally a covariance question. Dead reckoning error grows in a predictable way: for wheel odometry with per-meter distance error ε_d and per-radian heading error ε_θ, the position error after distance L grows approximately as σ_pos ≈ ε_d·√L + ε_θ·L — the heading error term dominates because a small constant heading bias produces lateral error that grows *linearly* with distance traveled, while distance noise grows only as √L. This is why heading estimation is the highest-value fusion target: a 0.5° heading bias produces ~8.7 m lateral error after 1 km even with perfect distance measurement.

**GNSS error budgeting** follows the same additive logic: the total position error is the root-sum-square of independent error sources — satellite geometry (GDOP, geometric dilution of precision: poor satellite geometry multiplies range errors), atmospheric delay (ionosphere + troposphere, ~2-5 m for single-frequency receivers, largely removable with dual-frequency), multipath (reflected signals adding tens of meters in urban canyons), receiver noise, and clock errors. RTK positioning works by differencing against a base station whose position is known: common-mode errors (atmosphere, satellite clocks, orbit) cancel, leaving only differential noise — hence centimeter accuracy — provided the baseline is short (<10-20 km) and at least one ambiguity is resolved.

**Filter consistency** is the deep property that distinguishes good estimators: a consistent filter's reported covariance must match actual error statistics. Over-confident filters (covariance too small) reject good measurements and diverge; under-confident filters (covariance too large) respond sluggishly. The standard diagnostic is the **normalized innovation squared (NIS)**: the Mahalanobis distance of each measurement innovation should follow a χ² distribution with the measurement dimension as degrees of freedom. Consistent tuning is verified empirically — collect innovations over a trajectory and check the empirical χ² statistics against theory.

## Appendix D. Observability and Degenerate Motion

A subtle failure mode of localization is **unobservable motion**: some state components cannot be determined from the available measurements, and the filter's covariance in those directions grows without bound regardless of how much data is collected. Classic examples:

- **Constant-velocity EKF with only position measurements** cannot distinguish position from velocity bias — observability requires acceleration or heading changes.
- **Visual-inertial systems** have four unobservable directions in the ideal case: global position (3) and global yaw (1) — gravity direction and scale *are* observable through the IMU, which is exactly why VIO works.
- **Monocular visual odometry** cannot observe absolute scale — the world could be uniformly scaled and produce identical images; this is resolved by IMU, stereo, or known object sizes.
- **A robot driving straight down a featureless corridor** has unobservable lateral position and heading relative to the corridor — the corridor looks identical at every lateral offset.

Recognizing degeneracy is an engineering skill: monitor the smallest eigenvalues of the information matrix (or the covariance determinant in the unobservable subspace); when they collapse, inject artificial constraints (zero-velocity updates, known map landmarks) or switch to a more informative sensing mode. Production systems log degeneracy metrics and degrade gracefully — slowing down or requesting human assistance — rather than silently producing confident wrong answers.

## Appendix E. Exercises (Additional)

7. **Heading error budget.** A delivery robot travels 2 km daily with a heading bias of 0.3° (from magnetometer interference). Compute expected lateral error at the end of each day if no absolute correction is applied, and determine how often GPS fixes (σ = 1.5 m) are needed to keep error under 0.5 m.
8. **Innovation statistics.** In an EKF localization system, the position innovation has dimension 2 and NIS values {3.1, 8.7, 2.4, 15.2, 4.0} over 5 updates. The χ²(2) 95% threshold is 5.99. What fraction of updates would be gated out, and what does the pattern suggest about filter tuning?
9. **Corridor degeneracy.** Design an experiment to detect unobservable lateral position in corridor navigation: what sensor inputs, what statistic, and what fallback behavior should trigger?
10. **RTK availability.** An agricultural robot operates in a field with a local RTK base station 3 km away. After a rainstorm, fix quality degrades to float (σ ≈ 10-30 cm). Compare mission performance with and without RTK for a spraying task requiring 10 cm accuracy.
