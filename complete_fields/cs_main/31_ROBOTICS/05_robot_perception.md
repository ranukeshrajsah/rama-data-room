---
id: rob-05
title: "Robot Perception: Sensing, State Estimation, and World Modeling"
domain: robotics
subdomain: perception
abstract: "Robot perception interprets sensor data to understand the environment — localization, mapping, object detection, pose estimation, and state estimation. This treatise covers sensor types (proprioceptive, exteroceptive), perception tasks (SLAM, object recognition, scene understanding), state estimation algorithms (Kalman filters, particle filters, factor graphs), sensor fusion, uncertainty quantification, and the perception stack architecture in modern robots."
keywords: [robot perception, state estimation, Kalman filter, particle filter, sensor fusion, SLAM, object detection, pose estimation, world model, uncertainty]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Thrun Probabilistic Robotics, Siciliano & Khatib Handbook of Robotics, Barfoot State Estimation for Robotics, Cadena et al. 2016 SLAM survey]
evidence_class: widely_accepted_practice
related: [rob-01, rob-06, rob-07, rob-08]
status: IN PROGRESS
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/05_robot_perception.md
document_type: document
last_reviewed: 2026-11-24
---

# Robot Perception: Sensing, State Estimation, and World Modeling

## 1. Perception in Robotics

Perception is the bridge between sensors and action — robots must understand their environment to operate safely and effectively. Perception tasks: localization (where am I?), mapping (what does environment look like?), object detection (what objects are present?), state estimation (what is robot's state?).

Challenges: sensor noise, uncertainty, dynamic environments, real-time requirements, computational constraints.

## 2. Sensor Types

### 2.1 Proprioceptive sensors (internal state)

- **Joint encoders**: measure joint positions/velocities — rotary (optical, magnetic), linear.
- **IMU (Inertial Measurement Unit)**: accelerometer + gyroscope + magnetometer — acceleration, angular velocity, orientation. Drift over time — must fuse with other sensors.
- **Force/torque sensors**: measure contact forces — joint-mounted, wrist-mounted, joint torque sensors.
- **Motor current**: estimate torque from current — cheap but noisy.

### 2.2 Exteroceptive sensors (environment)

- **Cameras**: RGB, depth (stereo, ToF, structured light) — rich information, lighting-dependent.
- **LiDAR**: laser ranging — accurate 3D geometry, works in darkness, expensive, sparse.
- **Radar**: radio waves — long range, all-weather, low resolution.
- **Ultrasonic**: sound waves — cheap, short range, used for obstacle avoidance.
- **Tactile sensors**: contact detection, pressure distribution — manipulation.
- **Event cameras**: asynchronous brightness changes — high temporal resolution, low latency.

### 2.3 Sensor characteristics

Each sensor has trade-offs: accuracy, range, resolution, update rate, cost, power, robustness. Sensor fusion combines complementary sensors — camera (semantics) + LiDAR (geometry) + IMU (motion) for robust perception.

## 3. State Estimation

Estimate robot state (pose, velocity, orientation) from noisy sensor measurements:

### 3.1 Kalman filter (KF)

Optimal for linear Gaussian systems:

- **Predict**: propagate state estimate using motion model.
- **Update**: correct with measurement, weighted by uncertainty (Kalman gain).

Assumes: linear dynamics, Gaussian noise — optimal minimum variance estimate. Extended Kalman Filter (EKF) linearizes non-linear systems — standard for SLAM, navigation.

### 3.2 Particle filter (PF)

For non-linear, non-Gaussian systems — represent belief as particle set:

- **Sample**: particles distributed according to prior.
- **Weight**: weight by measurement likelihood.
- **Resample**: focus particles on high-likelihood regions.

Handles multi-modal distributions, non-linear dynamics — used for localization (Monte Carlo Localization), SLAM.

### 3.3 Factor graphs

Probabilistic graphical models — represent estimation as factor graph (variables + constraints). Optimize via message passing or gradient descent. GTSAM, G2O libraries. Used for SLAM, bundle adjustment, multi-sensor fusion.

### 3.4 Smoothing vs. filtering

- **Filtering**: estimate current state from past measurements — real-time.
- **Smoothing**: estimate past states using all measurements — offline, more accurate.

## 4. SLAM (Simultaneous Localization and Mapping)

Build map while localizing — chicken-and-egg problem: need map for localization, need localization for mapping.

### 4.1 SLAM approaches

- **Feature-based**: extract features (ORB, SIFT) → match → estimate pose → triangulate landmarks → bundle adjustment. ORB-SLAM, SIFT-SLAM.
- **Direct methods**: use pixel intensities directly — no feature extraction. DSO, LSD-SLAM.
- **Dense methods**: reconstruct dense geometry — KinectFusion, ElasticFusion.
- **Semantic SLAM**: incorporate object-level understanding — SemanticFusion, Kimera.

### 4.2 SLAM variants

- **Visual SLAM**: camera-based — monoc/stereo/RGB-D.
- **LiDAR SLAM**: laser-based — LOAM, LeGO-LOAM, Cartographer.
- **Multi-sensor SLAM**: fuse camera + LiDAR + IMU — LIO-SAM, FAST-LIO.
- **Dynamic SLAM**: handle moving objects — filter dynamic points.

### 4.3 Loop closure

Detect when robot revisits location → correct accumulated drift. Place recognition (visual, LiDAR) + pose graph optimization.

## 5. Object Perception

### 5.1 Object detection and recognition

Detect objects in sensor data: 2D (camera), 3D (LiDAR point cloud), or both. Methods: CNNs for images, PointNet/PointNet++ for point clouds, transformer-based detectors.

### 5.2 6D pose estimation

Estimate object position + orientation in 3D:

- **Instance-level**: known object models — template matching, feature matching.
- **Category-level**: object category (e.g., 'mug') — learn canonical shape, estimate pose.
- **Methods**: PVN3D, DenseFusion, FoundationPose — state-of-art.

### 5.3 Scene understanding

Beyond objects: scene classification, semantic segmentation, scene graphs — understand context and relationships. Essential for manipulation planning and human-robot interaction.

## 6. Uncertainty Quantification

Perception is inherently uncertain — quantify confidence:

- **Sensor noise models**: characterize measurement uncertainty.
- **State covariance**: Kalman filter provides covariance estimates.
- **Detection confidence**: object detector scores.
- **Ambiguity**: multiple hypotheses — particle filters represent multi-modal beliefs.

Uncertainty-aware perception: don't just estimate state, know confidence — critical for safe decision-making.

## 7. Perception Pipeline Architecture

```
Sensors → Preprocessing → Feature Extraction → State Estimation → World Model
```

- **Preprocessing**: denoising, calibration, synchronization.
- **Feature extraction**: keypoints, descriptors, or raw data for learning.
- **State estimation**: filter/smoother → pose, velocity, orientation.
- **World model**: map, objects, scene graph — persistent representation.

Real-time constraints: perception must run at sufficient frequency (10-30Hz for navigation, higher for manipulation).

## 8. Applications

- **Autonomous vehicles**: perception stack — detect objects, localize, map, predict motion.
- **Robotics**: manipulation perception — object pose, grasp planning, scene understanding.
- **AR/VR**: visual tracking, scene understanding, occlusion.
- **Drones**: navigation, obstacle avoidance, target tracking.
- **Industrial inspection**: defect detection, quality control.

## 9. Open Problems

- **Robustness**: perception fails under challenging conditions (weather, lighting, occlusion).
- **Dynamic environments**: moving objects, changing scenes — need dynamic world models.
- **Efficiency**: real-time perception on embedded/edge devices — model compression.
- **Uncertainty**: better uncertainty quantification for safe decisions.
- **Semantic understanding**: go beyond geometry — understand scene meaning, intent.
- **Multi-modal fusion**: optimal sensor fusion — learned fusion vs. probabilistic.

## 11. Camera Geometry and Calibration

Every camera-based perception pipeline rests on the pinhole model. A 3D point P = (X, Y, Z) in camera coordinates projects to pixel (u, v) via

```
[u]   [fx  0  cx] [X/Z]
[v] = [0  fy  cy] [Y/Z]
[1]   [0   0   1] [ 1 ]
```

where fx, fy are focal lengths in pixels and (cx, cy) is the principal point. Real lenses add radial distortion (typically 1-3% at image edges for wide-angle lenses) and tangential distortion; these must be estimated and removed before any metric reasoning. Intrinsic calibration uses a checkerboard or AprilTag target viewed from 20-40 poses; OpenCV's `calibrateCamera` solves for K and distortion coefficients by minimizing reprojection error, typically achieving sub-pixel accuracy (<0.5 px RMS).

**Extrinsic calibration** — the camera-to-robot or camera-to-LiDAR transform — is the harder problem because it cannot be solved from images alone. Standard approaches: hand-eye calibration (AX = XB solvers using robot end-effector poses and simultaneous target observations), target-based calibration (a checkerboard or sphere observed by both sensors), or targetless methods (calibrate LiDAR-to-camera via edge alignment — the "Calibcam" approach minimizes distance between LiDAR depth edges and image gradients).

Calibration errors compound: a 1° error in camera-to-base rotation at 2 m distance produces 35 mm of end-effector error — enough to miss a grasp. This is why production manipulation cells recalibrate daily or continuously using online calibration refinement.

## 12. EKF Mathematics in Detail

The Extended Kalman Filter is the workhorse of robot state estimation. For a state x with dynamics x_{k+1} = f(x_k, u_k) + w and measurement z_k = h(x_k) + v:

**Predict:**
```
x̂⁻ = f(x̂, u)
P⁻ = F·P·Fᵀ + Q          # F = ∂f/∂x, Q = process noise covariance
```

**Update:**
```
y = z − h(x̂⁻)                    # innovation
S = H·P⁻·Hᵀ + R                  # innovation covariance, H = ∂h/∂x
K = P⁻·Hᵀ·S⁻¹                    # Kalman gain
x̂ = x̂⁻ + K·y
P = (I − K·H)·P⁻
```

The Kalman gain K is the optimal weighting: when measurement noise R is large relative to predicted uncertainty P⁻, K shrinks and the filter trusts its motion model; when P⁻ grows (e.g., after fast motion or wheel slip), K grows and measurements dominate. For a differential-drive robot fusing wheel odometry (accurate short-term, drifts) with GPS (noisy, absolute), the filter automatically weights odometry between GPS fixes.

**Practical EKF issues:** linearization error in highly nonlinear measurement models (e.g., bearing-only measurements), divergence when initialized far from truth (use a particle filter bootstrap or multi-hypothesis tracking), and inconsistent covariance estimates (P becoming overconfident — "covariance collapse" — fixed by adding process noise inflation or using square-root/information filters). The UKF (unscented Kalman filter) avoids Jacobian computation by propagating sigma points through the nonlinear functions — often more stable for strong nonlinearities at modest compute cost.

## 13. Sensor Noise Models

Perception quality is bounded by sensor noise models, which every serious system characterizes:

- **LiDAR range noise:** typically σ ≈ 1-2 cm at 10 m for solid surfaces, degrading to 5+ cm on edges, glass, and dark surfaces; angular resolution determines point spacing (0.1-0.4° for 32-128 channel units). Multi-return handling matters for vegetation and glass.
- **Camera photometric noise:** shot noise + read noise, σ ≈ 1-3 gray levels; worse in low light where gain amplifies noise. Rolling-shutter cameras add motion distortion — a spinning LiDAR or fast-moving platform produces skewed scans that must be deskewed using IMU data.
- **IMU noise:** gyroscope bias random-walks at ~0.01-0.1°/s/√hr for MEMS units; accelerometer noise ~100-400 µg/√Hz. These biases are why pure inertial navigation drifts meters per minute — always fuse with exteroceptive sensors.
- **Encoder quantization:** 17-23 bit absolute encoders give angular resolution ~1.5-0.003 arcsec — usually negligible, but velocity estimation by differencing position amplifies quantization noise; use observer-based velocity estimation instead.

## 14. Perception Compute Architectures

Perception pipelines are compute-bound; architecture choices determine what runs onboard vs. offboard:

- **Edge SoCs** (NVIDIA Jetson Orin, Qualcomm RB-series): 50-275 TOPS, 15-60 W — sufficient for detection at 10-30 Hz plus SLAM on solid-state drives; the default for mobile robots.
- **Discrete GPUs** (desktop-class): run dense reconstruction, learned 6D pose, and large vision transformers at 10+ Hz; used in manipulation cells where power and cooling are unconstrained.
- **FPGA/ASIC accelerators:** fixed-function pipelines (e.g., stereo matching, point-cloud preprocessing) at microsecond latency; common in automotive ADAS.
- **Cloud offload:** perception tasks streamed over 5G/Wi-Fi for remote processing — introduces 20-100 ms latency, acceptable for planning-level tasks (scene understanding, task planning) but not for reactive control (collision avoidance, visual servoing).

Latency budgeting is the discipline that makes these choices: a control loop at 100 Hz has a 10 ms period; if perception takes 30 ms, you must either run it asynchronously (use the latest estimate) or restructure the pipeline (ROI-limited inference, lower resolution, quantization). Modern systems increasingly use **temporal** tricks — tracking-by-detection (detect at 10 Hz, track features at 100 Hz) — to decouple expensive perception from fast control.

## 15. Perception Failure Modes and Robustness Engineering

Perception systems fail in characteristic, diagnosable ways — understanding them is prerequisite to building robust autonomy:

- **Degenerate geometry:** visual odometry fails in textureless corridors, over flat floors, and in low light — the aperture problem means motion along featureless direction is unobservable. Mitigation: fuse with IMU and LiDAR, use direct methods that exploit all pixel intensities, or add artificial texture (projected patterns).
- **Dynamic scene contamination:** moving objects (people, vehicles, doors) corrupt both mapping and pose estimation. Mitigations: semantic segmentation masks dynamic classes before geometry estimation, RANSAC-based outlier rejection in feature matching, and dynamic-object tracking that removes consistently-moving clusters.
- **Sensor degradation:** lens fogging, LiDAR contamination by rain/snow/dust, camera glare. Mitigations: health monitoring (track innovation statistics — a sudden rise in EKF innovation indicates sensor trouble), multi-sensor redundancy, and automatic fallback modes.
- **Adversarial conditions:** deliberate attacks on perception — spoofed GPS, projected patterns that blind cameras, LiDAR spoofing with lasers. Relevant for security-critical deployments; mitigations include multi-sensor cross-checks and anomaly detection.

**Robustness engineering practice:** every production perception stack ships with an extensive "failure log" — every field failure is categorized, reproduced, and either fixed or added to the known-limitations list. The discipline of logging *why* perception failed (not just that it did) is what separates research demos from deployable systems. Confidence-aware downstream planning is the second line of defense: when perception reports high uncertainty, the planner slows down, increases sensor scrutiny, or requests human help rather than acting on a bad estimate.

## 16. Multi-Sensor Fusion Architectures

Fusing heterogeneous sensors is an architecture decision, not just an algorithm:

- **Tight coupling:** raw measurements (LiDAR points, image features) enter a single estimator — most accurate, most compute, hardest to modularize. LIO-SAM and FAST-LIO exemplify this for LiDAR-inertial systems.
- **Loose coupling:** each sensor produces an independent estimate (visual odometry pose, LiDAR odometry pose, wheel odometry), then a filter fuses the estimates. Simpler, modular, slightly less accurate — the standard for production multi-sensor robots.
- **Factor-graph fusion:** all measurements become constraints in one optimization problem — the modern approach for mapping and calibration, handling asynchronous timestamps naturally.

The practical guidance: use loose coupling for pose estimation at high rate, factor graphs for mapping and calibration at low rate, and always maintain a "degraded mode" where the system continues operating on whichever sensor subset remains healthy.

## 17. Exercises

1. **Calibration.** Given a camera with fx = fy = 800 px, cx = cy = 320 px, estimate the depth of a feature whose disparity between stereo pair is 40 px with baseline 12 cm.
2. **EKF by hand.** For a 1-D constant-velocity model x = [p, v] with Q = diag(0.1, 0.5) and a position measurement R = 4, compute one predict-update cycle starting from x̂ = [0, 1], P = I. Show the Kalman gain and updated covariance.
3. **Noise budgeting.** A robot fuses wheel odometry (σ_pos = 2% of distance traveled) and GPS (σ = 3 m). After 100 m of travel with no GPS updates, what is the position uncertainty? After one GPS update?
4. **6D pose pipeline.** Compare instance-level (FoundationPose) vs. category-level (NOCS + SGPA) pose estimation on: (a) bin-picking known SKUs, (b) a household robot encountering novel mugs. Which failure modes dominate each?
5. **UKF motivation.** Construct a measurement model h(x) = atan2(y, x) (bearing only) and explain why EKF linearization fails at x = y = 0 while UKF handles it better.
6. **System design.** Specify the sensor suite and fusion architecture for an underground mine inspection robot: darkness, dust, no GPS, metal interference. Justify each sensor choice.

## 18. Summary

Robot perception interprets sensor data: proprioceptive sensors (encoders, IMU) track robot state; exteroceptive sensors (cameras, LiDAR) perceive environment. State estimation (Kalman filters, particle filters, factor graphs) fuses noisy measurements into robust estimates. SLAM builds maps while localizing; object perception detects and estimates pose; uncertainty quantification enables safe decisions. The perception stack — sense → estimate → model — is the foundation of autonomous robot operation.

## Appendix A. Metrics for Perception Systems

Perception quality is measured with task-specific metrics, and choosing the wrong one is a common engineering error:

- **Localization:** absolute trajectory error (ATE) and relative pose error (RPE) on benchmark datasets (KITTI, EuRoC, TUM) — but these measure trajectory accuracy, not downstream task success. A system with 1% drift may navigate perfectly; one with 0.5% drift may fail at docking.
- **Object detection:** mAP (mean average precision) at IoU thresholds — standard for 2D detection, but says nothing about pose accuracy or graspability.
- **6D pose:** ADD (average distance of model vertices) and ADD-S (symmetric variant) — thresholds like ADD < 10% of object diameter define "correct."
- **SLAM:** absolute trajectory error on loop-closed sequences, map accuracy (landmark position error), and relocalization success rate after kidnapping.
- **End-to-end:** the only metric that truly matters — task success rate in the target environment under the target conditions. Benchmarks correlate imperfectly with deployment performance; domain-specific evaluation is essential.

The meta-lesson: optimize for the downstream task metric, use standard benchmarks for development velocity, and always validate on data collected in the actual deployment environment — perception models trained on public datasets routinely fail on the specific lighting, viewpoints, and object instances of a real site.

## Appendix B. Calibration Drift and Continuous Self-Calibration

A subtle failure mode in long-running perception systems is **calibration drift**: cameras and LiDAR physically move (vibration, thermal cycling, accidental bumps), extrinsic parameters slowly change, and the system's world model silently degrades. The symptoms are insidious — SLAM drift increases, loop closures fail, and pose estimates develop systematic bias that no amount of filtering fixes.

Production systems address this with **online calibration**: continuously estimate the extrinsic transform between sensors by minimizing cross-sensor consistency (e.g., aligning LiDAR depth edges with image gradients, or matching visual landmarks to LiDAR points). Some systems use dedicated calibration targets observed opportunistically during operation; others use the SLAM estimate itself as a reference and detect when the implied calibration diverges from the nominal. The deeper principle: treat calibration as a *state variable* in the estimator, not a fixed parameter — modern factor-graph SLAM systems (e.g., Kimera, LIO-SAM with online extrinsic estimation) do exactly this, estimating camera-LiDAR or camera-IMU transforms jointly with the trajectory.

## Appendix C. Bandwidth and the Perception-Action Interface

A final practical consideration is the interface between perception and action. Perception systems produce estimates at 10-30 Hz while controllers consume state at 100-1000 Hz. The standard solution is a **state publisher** pattern: the estimator publishes pose+covariance on a topic; the controller maintains its own dead-reckoning model (integrating encoder/IMU data at high rate) and corrects it with the latest published estimate — an observer-corrector structure. Covariance-aware consumers scale their trust: when the estimator reports high uncertainty (large P), the controller increases caution (slower speed, larger safety margins). This decoupling is what allows a 10 Hz GPU perception pipeline to safely drive a 500 Hz motor control loop — a separation of timescales that is fundamental to real-time robotics architecture.
