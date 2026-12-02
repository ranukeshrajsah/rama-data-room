---
id: rob-11
title: "Sensor Fusion and State Estimation for Robotics"
domain: robotics
subdomain: sensor_fusion
abstract: "Sensor fusion combines multiple sensor measurements to produce better estimates than any single sensor — improving accuracy, robustness, and reliability. This treatise covers fusion theory (Bayesian estimation, Kalman filters, particle filters), fusion architectures (centralized, decentralized, hybrid), sensor types and their characteristics, multi-modal fusion (camera + LiDAR + IMU), deep learning fusion approaches, uncertainty quantification, and applications in autonomous vehicles and robotics."
keywords: [sensor fusion, Kalman filter, particle filter, state estimation, multi-sensor fusion, EKF, UKF, factor graphs, uncertainty, Bayesian estimation]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Barfoot State Estimation for Robotics, Thrun Probabilistic Robotics, Maybeck Stochastic Models, Khaleghi et al. 2013 multi-sensor fusion survey]
evidence_class: widely_accepted_practice
related: [rob-05, rob-07, rob-08]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/11_sensor_fusion.md
document_type: document
last_reviewed: 2026-11-25
---

# Sensor Fusion and State Estimation for Robotics


## 1. Why Fuse Sensors?

Individual sensors have limitations: cameras fail in darkness, LiDAR is sparse, IMU drifts, GPS fails indoors, wheel odometry slips. Sensor fusion combines complementary sensors to overcome individual weaknesses — more accurate, robust, and reliable estimates.

Fusion benefits: improved accuracy (averaging noise), robustness (handle sensor failures), coverage (different sensing modalities), redundancy (safety-critical).

## 2. Fusion Theory

### 2.1 Bayesian estimation

Fuse measurements probabilistically — combine prior belief with likelihood of measurements:

```
p(x|z) ∝ p(z|x) · p(x)
```

Posterior ∝ likelihood × prior. Optimal fusion for Gaussian noise → Kalman filter.

### 2.2 Kalman filter family

- **KF** (Kalman Filter): linear Gaussian systems — optimal minimum variance estimate.
- **EKF** (Extended KF): linearize non-linear systems — standard for SLAM, navigation.
- **UKF** (Unscented KF): sigma points for non-linear — better than EKF for strong non-linearity.
- **CKF** (Cubature KF): spherical-radial cubature — efficient UKF variant.

Kalman filter: predict (motion model) → update (measurement) → iterate. Provides state estimate + covariance (uncertainty).

### 2.3 Particle filters

For non-linear, non-Gaussian, multi-modal distributions:

- **Sequential importance resampling**: sample → weight → resample.
- **Rao-Blackwellized PF**: sample some variables, analytic for others — efficient for SLAM.
- **Applications**: Monte Carlo Localization, SLAM, tracking.

### 2.4 Factor graphs

Probabilistic graphical models — variables + factors (constraints). Optimize via message passing or gradient descent. GTSAM, G2O libraries. Flexible, handles complex constraints, standard for SLAM.

## 3. Sensor Characteristics

### 3.1 Cameras

- **RGB**: rich semantic info, lighting-dependent, 2D (no direct depth).
- **Depth (stereo, ToF)**: metric depth, limited range, lighting-sensitive.
- **Strengths**: semantics, texture, object recognition.
- **Weaknesses**: lighting, occlusion, motion blur, no metric depth (monocular).

### 3.2 LiDAR

- **3D point cloud**: accurate geometry, works in darkness, long range.
- **Strengths**: precise 3D, all-weather, long-range.
- **Weaknesses**: expensive, sparse, no color/semantics (unless fused).

### 3.3 IMU

- **High-rate motion**: acceleration, angular velocity, orientation.
- **Strengths**: high frequency (100-1000Hz), works in darkness, no external references.
- **Weaknesses**: drift (integrates noise), needs fusion for absolute reference.

### 3.4 GPS/GNSS

- **Absolute position**: global coordinates.
- **Strengths**: absolute reference, no drift (with RTK).
- **Weaknesses**: outdoor only, urban canyons, jamming, low accuracy (consumer).

### 3.5 Wheel odometry

- **Relative motion**: distance, heading from encoders.
- **Strengths**: cheap, reliable on good surfaces.
- **Weaknesses**: slips on slippery surfaces, drift over time.

### 3.6 Radar

- **Range + velocity**: Doppler for moving objects.
- **Strengths**: all-weather, long-range, velocity.
- **Weaknesses**: low resolution, sparse, poor for static objects.

## 4. Fusion Architectures

### 4.1 Centralized fusion

All raw sensor data → central estimator → fused state. Most accurate, requires all data at one place — bandwidth, latency.

### 4.2 Decentralized fusion

Each sensor → local estimator → fuse estimates. Less bandwidth, but loses information (covariance inflation).

### 4.3 Hybrid fusion

Mix centralized + decentralized — balance accuracy and efficiency. Standard for multi-sensor systems.

### 4.4 Tightly vs. loosely coupled

- **Tightly coupled**: raw measurements → joint optimization — most accurate, complex.
- **Loosely coupled**: separate estimators → fuse outputs — simpler, less accurate.

## 5. Multi-Modal Fusion Examples

### 5.1 Camera + LiDAR

Camera provides semantics (object recognition), LiDAR provides geometry (precise 3D). Fusion: project LiDAR points to image → associate with detected objects → 3D object detection.

### 5.2 Camera + IMU

Visual-inertial odometry: camera provides drift-free but low-rate pose; IMU provides high-rate motion, drifts. Fusion: tightly-coupled optimization — VINS, ORB-SLAM3.

### 5.3 LiDAR + IMU

LiDAR-inertial odometry: LiDAR scan matching + IMU motion prediction. LIO-SAM, FAST-LIO — state-of-art for autonomous vehicles.

### 5.4 GPS + IMU + Wheel odometry

Outdoor localization: GPS absolute + IMU continuous + wheel odometry precise short-term. EKF fusion — standard for autonomous vehicles.

## 6. Deep Learning Fusion

Learn fusion end-to-end:

- **Learned sensor fusion**: neural networks combine sensor data — MV3D, PointPillars for 3D detection.
- **Multi-modal transformers**: attention across sensor modalities — TransFuser, BEVFusion.
- **Foundation models**: learned fusion in large models — RT-2, PaLM-E.

Advantages: learn complex fusion patterns, end-to-end optimization. Disadvantages: less interpretable, requires lots of data.

## 7. Uncertainty Quantification

Fusion should quantify uncertainty:

- **Covariance**: Kalman filter provides state covariance — uncertainty estimate.
- **Multi-modal**: particle filters represent multiple hypotheses.
- **Learned**: neural networks can output uncertainty (Bayesian NN, ensembles, MC dropout).
- **Applications**: safety-critical decisions need confidence — 'am I sure this is safe?'

## 8. Applications

- **Autonomous vehicles**: sensor fusion for perception — camera + LiDAR + radar + IMU.
- **Robots**: manipulation, navigation — multi-sensor perception.
- **Drones**: GPS-denied navigation — visual-inertial fusion.
- **AR/VR**: visual-inertial tracking — device localization.
- **Augmented reality**: align virtual objects — precise pose estimation.

## 9. Open Problems

- **Asynchronous sensors**: different rates — temporal alignment, interpolation.
- **Sensor failure**: graceful degradation — detect and handle failures.
- **Calibration**: extrinsic calibration (sensor-to-sensor, sensor-to-robot) — critical, drifts over time.
- **Computational cost**: real-time fusion on embedded devices — efficient algorithms.
- **Learned vs. model-based**: when to use learned fusion vs. probabilistic — trade-offs.
- **Long-term drift**: accumulated errors — loop closure, absolute references.

## 10. Worked Example: GPS-IMU-Wheel EKF for Outdoor Navigation

The canonical sensor-fusion problem: localize a ground vehicle using GPS (absolute, noisy), IMU (high-rate, drifting), and wheel odometry (relative, slips). The state vector is typically x = [p_x, p_y, v_x, v_y, ψ, b_g, b_a] — position, velocity, heading, and IMU biases. The EKF operates at IMU rate (100-200 Hz):

**Predict:** propagate state with IMU measurements (acceleration rotated into world frame, angular velocity integrated for heading), and propagate covariance with the Jacobian of the motion model plus process noise Q tuned to IMU noise characteristics.

**Update (asynchronous):** measurements arrive at different rates — wheel odometry at 50 Hz, GPS at 1-10 Hz, zero-velocity updates (ZUPT) when stationary. Each measurement type has its own update step with its own H matrix and R covariance. GPS updates correct absolute position (but with σ ≈ 1-3 m for consumer GPS, 2 cm for RTK); wheel updates constrain velocity along the heading direction; ZUPT zeroes velocity and dramatically reduces drift when the vehicle stops.

**Key design decisions:** the process noise Q must reflect actual IMU noise (over-optimistic Q → filter trusts dead reckoning too long; over-pessimistic → ignores IMU and relies on GPS alone); the measurement noise R for GPS must inflate when the vehicle enters urban canyons (GPS accuracy degrades — detect via innovation statistics); and heading is often better estimated from magnetometer+gyro fusion than GPS velocity (which is noisy at low speed).

**Failure modes:** GPS outages (tunnels, parking garages) — the filter coasts on IMU+odometry with growing covariance; the system must detect degraded accuracy and either slow down or switch to map-based localization. Multipath GPS in urban environments produces position jumps of 10-50 m — robust filtering (innovation gating, median-of-recent-fixes) is essential.

## 11. Time Synchronization and Asynchronous Fusion

Real sensor suites are asynchronous: cameras at 30 Hz, LiDAR at 10-20 Hz, IMU at 100-1000 Hz, GPS at 1-10 Hz. Correct fusion requires either hardware synchronization (trigger all sensors from a common clock — the gold standard, achieving <1 ms alignment) or software timestamping with careful interpolation.

The failure mode of poor synchronization is subtle: a LiDAR scan takes 100 ms to acquire (spinning lidar), during which the robot moves 10 cm at 1 m/s — the points in a single scan were captured at different poses. **Deskewing** corrects this: use high-rate IMU/odometry to estimate the pose at each point's capture time, then transform all points to a common reference pose. Without deskewing, scan matching and mapping degrade noticeably at speed.

For camera-IMU fusion, the time offset between camera exposure and IMU samples must be estimated — typically as an additional state in the EKF (VINS-Mono estimates it online). A 10 ms offset at 30 Hz frame rate causes measurable pose error during rotation; the offset must be calibrated or estimated, not assumed zero.

## 12. Calibration as an Estimation Problem

Extrinsic calibration (sensor-to-sensor, sensor-to-robot transforms) is often treated as a one-time procedure, but it is fundamentally an estimation problem that belongs in the filter:

- **Camera-LiDAR calibration:** estimate the 6-DOF transform by minimizing reprojection/depth consistency — point cloud projected into the image should align with image edges.
- **Camera-IMU calibration:** estimate spatial transform + time offset jointly with the trajectory — the camera observes features, the IMU provides motion; their consistency determines the calibration.
- **LiDAR-IMU calibration:** estimate transform by aligning IMU-predicted motion with scan-matching results — FAST-LIO and LIO-SAM do this online.

Online calibration (estimating extrinsics as part of the state) is increasingly standard because calibration drifts: thermal expansion changes sensor mounting by millimeters, vibration loosens brackets, and impacts shift alignment. A system that calibrates once at factory and never again accumulates error proportional to operating hours.

## 13. Exercises

1. **EKF design.** For the GPS-IMU-Wheel system, write the state transition matrix F for a constant-velocity model with heading. Identify which states are directly observable from each measurement type.
2. **Innovation gating.** A GPS fix reports position 25 m from the predicted state with innovation covariance S = 9 m². Compute the Mahalanobis distance and decide whether to accept or reject the measurement (threshold χ² = 9.21 for 2 DOF at 99%).
3. **Deskewing.** A spinning LiDAR at 10 Hz captures a 360° scan over 100 ms. The robot rotates at 30°/s. Compute the maximum angular distortion within a single scan and explain how deskewing corrects it.
4. **Time offset.** A camera-IMU system has an unknown time offset of 15 ms. Estimate the resulting position error for a robot rotating at 1 rad/s with a feature at 2 m distance. Is this acceptable for manipulation?
5. **Calibration drift.** A camera-LiDAR system is calibrated at factory with 2 mm translational error. After 6 months of thermal cycling, the error grows to 8 mm. Estimate the impact on 6D pose estimation for an object at 1 m distance.
6. **Sensor failure.** Design a fallback strategy: the LiDAR fails mid-mission in a warehouse robot. Specify which sensors can compensate, what accuracy is achievable, and what operational limits should be imposed.

## 14. Summary

Sensor fusion combines complementary sensors for robust estimation: Bayesian methods (Kalman filters, particle filters) provide optimal probabilistic fusion; fusion architectures (centralized, decentralized, hybrid) balance accuracy and efficiency; multi-modal fusion (camera + LiDAR + IMU) leverages complementary strengths. Deep learning fusion learns complex patterns but sacrifices interpretability. Applications span autonomous vehicles, robots, drones, and AR — enabling robust perception in challenging environments.

## Appendix A. The Kalman Filter Derivation in Full

The Kalman filter is the optimal linear estimator under Gaussian assumptions, and understanding its derivation clarifies when and why it works. The model has two parts:

**Process model:** x_k = F·x_{k−1} + B·u_k + w_k, where w_k ~ N(0, Q) is process noise.
**Measurement model:** z_k = H·x_k + v_k, where v_k ~ N(0, R) is measurement noise.

The filter maintains a Gaussian belief N(μ, Σ) over the state and iterates:

**Predict:**
```
μ⁻ = F·μ
Σ⁻ = F·Σ·Fᵀ + Q
```

**Update:** compute the innovation (measurement residual) ν = z − H·μ⁻ and its covariance S = H·Σ⁻·Hᵀ + R. The Kalman gain K = Σ⁻·Hᵀ·S⁻¹ determines how much the measurement corrects the prediction:

```
μ⁺ = μ⁻ + K·ν
Σ⁺ = (I − K·H)·Σ⁻
```

The gain has an intuitive interpretation: K is large when the measurement is precise relative to the prediction (small R, large Σ⁻) — trust the measurement; K is small when the prediction is confident — trust the model. The covariance update (I − K·H)Σ⁻ is algebraically equivalent to the Joseph form (I−KH)Σ⁻(I−KH)ᵀ + KRKᵀ, which is numerically more stable and guaranteed positive-semidefinite.

**Optimality proof sketch:** for linear Gaussian systems, the posterior p(x|z) is exactly Gaussian, and the Kalman update computes its mean and covariance in closed form. The filter is the *minimum mean square error* (MMSE) estimator — no other estimator has lower expected squared error. This optimality is fragile: it requires linear dynamics, linear measurements, Gaussian noise, and known noise statistics. Violating any assumption degrades performance — the EKF linearizes (introducing approximation error), the UKF uses sigma points (better for strong nonlinearity), and particle filters handle arbitrary distributions at higher computational cost.

## Appendix B. Extended Kalman Filter: Linearization and Its Pitfalls

The EKF handles nonlinear systems by linearizing around the current estimate. For a nonlinear process x_k = f(x_{k−1}, u) + w and measurement z = h(x) + v, the EKF computes Jacobians F = ∂f/∂x and H = ∂h/∂x evaluated at the current estimate, then applies the standard Kalman update with these local linearizations.

The pitfalls are well-documented:

- **Linearization error:** for strongly nonlinear systems (e.g., quaternion-based attitude, range-bearing measurements), the Jacobian approximation introduces bias — the EKF can become inconsistent (covariance too small for actual error) and diverge.
- **Divergence:** when the linearization point is far from the true state (large uncertainty, poor initialization), the EKF may converge to a wrong solution or diverge entirely — the covariance collapses around an incorrect estimate and rejects correct measurements.
- **Tuning sensitivity:** process noise Q must be inflated to compensate for unmodeled nonlinear effects — practitioners often multiply Q by a fudge factor (2-10×) to maintain consistency, at the cost of slower convergence.

The **Unscented Kalman Filter (UKF)** addresses these issues by propagating a set of **sigma points** through the nonlinear functions directly — no Jacobians needed. The sigma points are deterministically chosen to capture the mean and covariance of the state distribution; after propagation, the mean and covariance are recovered by weighted averaging. For a state of dimension n, the UKF uses 2n+1 sigma points — computationally heavier than EKF but more accurate for nonlinear systems. In practice, UKF and EKF perform similarly for mildly nonlinear systems (most robotics applications); UKF wins for strongly nonlinear or discontinuous dynamics.

## Appendix C. Multi-Sensor Time Alignment and Latency Compensation

A subtle but critical fusion challenge is **temporal misalignment**: sensors operate at different rates and introduce different latencies. A camera frame captured at t=0 may be processed and arrive at t=33 ms; a LiDAR scan spanning t=0 to t=100 ms represents a moving scene; an IMU sample at 200 Hz arrives in real time. Fusing these naively — treating all measurements as simultaneous — introduces systematic errors proportional to robot velocity.

The standard solution is **state augmentation with timestamps**: the filter maintains the state at the *current* time, and each delayed measurement is either (a) retroactively applied to the state at its capture time via stored filter history (fixed-lag smoothing), or (b) forward-propagated to the current time using the motion model. For high-rate IMU, the state is propagated continuously; camera/LiDAR measurements are applied at their correct timestamps with appropriate interpolation.

**Latency compensation** extends this to processing delay: if a camera pipeline takes 50 ms from capture to detection output, the detected object position corresponds to where the object *was* 50 ms ago. For a robot moving at 1 m/s, this is a 5 cm position error — significant for manipulation. Compensation requires either (a) timestamping at capture (not processing) and back-propagating the state estimate, or (b) predicting the object's current position using its estimated velocity. Modern systems use **event-based timestamps** — the camera hardware timestamps at exposure start, and the filter maintains a pose history buffer for retroactive correction.

## Appendix D. Factor Graphs: The Modern Fusion Framework

Factor graphs have become the dominant framework for multi-sensor fusion because they elegantly handle heterogeneous, asynchronous, and non-sequential constraints. A factor graph represents the estimation problem as a bipartite graph: **variable nodes** (robot poses at keyframes, landmark positions, sensor biases, calibration parameters) connected by **factor nodes** (measurement constraints between variables).

Each factor encodes a probabilistic constraint: a GPS measurement is a unary factor on the position variable; an IMU preintegration is a binary factor between consecutive poses; a camera landmark observation is a binary factor between a camera pose and a landmark; a loop closure is a binary factor between two distant poses. The objective is to find the MAP (maximum a posteriori) estimate:

```
θ* = argmin Σ_factors ||r_i(θ)||²_{Σ_i}
```

where r_i is the residual (measurement minus prediction) and Σ_i is the measurement covariance. Solved via sparse nonlinear least squares (Gauss-Newton, Levenberg-Marquardt) — the sparsity structure (each variable connects to few factors) makes large problems tractable. GTSAM, G2O, and Ceres are the standard libraries.

The advantages over EKF are substantial: **out-of-sequence measurements** are handled naturally (just add the factor); **loop closures** are just additional factors (no filter divergence); **calibration parameters** are just additional variables (estimated jointly with the trajectory); and **robust kernels** can be applied per-factor for outlier rejection. The disadvantage is computational — batch optimization is slower than sequential filtering — mitigated by incremental solvers (iSAM2) that update the solution as new factors arrive.

## Appendix E. Exercises (Additional)

7. **EKF consistency check.** An EKF position estimate has reported σ = 0.5 m but actual RMSE over 1000 steps is 2.0 m. Diagnose the likely cause (Q too small, R too large, linearization error, or model mismatch) and propose three fixes.
8. **Sigma point design.** For a 6-DOF state (position + velocity), compute the 13 sigma points for a UKF with α = 0.5, β = 2, κ = 0. Explain how the weights are chosen to capture mean and covariance.
9. **Latency compensation.** A camera detects an obstacle at pixel coordinates corresponding to 3 m ahead. The robot is moving at 0.8 m/s and the detection pipeline has 60 ms latency. Compute the obstacle's actual current position and the required velocity correction.
10. **Factor graph design.** For a robot with IMU (200 Hz), wheel odometry (50 Hz), and GPS (5 Hz), sketch the factor graph: which variables, which factors, and how would you handle the GPS outages (tunnel) in the graph structure?
11. **Multi-modal fusion.** Compare EKF-based GPS-IMU fusion vs. factor-graph-based fusion for the same problem: which handles GPS outages better, which is easier to implement, and which scales to additional sensors (camera, LiDAR)?
