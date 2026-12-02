---
id: rob-08
title: "SLAM: Simultaneous Localization and Mapping Algorithms"
domain: robotics
subdomain: slam
abstract: "SLAM is the foundational problem of robotics — building a map while localizing within it. This treatise covers SLAM formulations (probabilistic, graph-based, direct), major algorithm families (EKF-SLAM, FastSLAM, ORB-SLAM, LSD-SLAM, Cartographer), visual-inertial and LiDAR-inertial fusion, loop closure and global optimization, multi-session and lifelong SLAM, evaluation metrics, and modern approaches including learning-based SLAM."
keywords: [SLAM, ORB-SLAM, visual SLAM, LiDAR SLAM, pose graph optimization, loop closure, visual-inertial odometry, graph SLAM, EKF-SLAM]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Thrun Probabilistic Robotics, Cadena et al. 2016 SLAM survey, Mur-Artal et al. 2015 ORB-SLAM, Zhang & Singh 2014 LOAM, Forster et al. 2016 SVO]
evidence_class: widely_accepted_practice
related: [rob-05, rob-07, rob-09]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/08_slam.md
document_type: document
last_reviewed: 2026-11-25
---

# SLAM: Simultaneous Localization and Mapping Algorithms

## 1. The SLAM Problem

SLAM = Simultaneous Localization And Mapping — robot must build map of unknown environment while determining its own location within it. Chicken-and-egg problem: accurate localization requires map; accurate mapping requires localization. Solved by joint estimation — treat poses and landmarks as variables, optimize jointly.

SLAM is foundational: without it, robots can't navigate unknown environments, build maps, or operate autonomously. Applications: autonomous vehicles, drones, warehouse robots, AR, exploration.

## 2. SLAM Formulations

### 2.1 Probabilistic SLAM

Model as Bayesian estimation — estimate posterior over poses + landmarks:

```
p(x₀:ₜ, m₀:ₜ | z₀:ₜ, u₀:ₜ₋₁) ∝ p(x₀) ∏ p(xₜ|xₜ₋₁, uₜ₋₁) ∏ p(zₜ|xₜ, m)
```

- **x**: robot poses, **m**: landmarks, **z**: measurements, **u**: controls.
- Optimize via filtering (online) or smoothing (offline).

### 2.2 Graph-based SLAM

Represent as pose graph — nodes (poses) + edges (constraints):

- **Nodes**: robot poses at each timestep.
- **Edges**: odometry constraints (consecutive poses), loop closure constraints (revisited places), landmark constraints.
- **Optimization**: minimize error over all constraints — nonlinear least squares (Levenberg-Marquardt, Gauss-Newton).

Graph SLAM: efficient, handles large maps, easy loop closure integration. State-of-art for accuracy.

### 2.3 Direct (photometric) SLAM

Minimize photometric error — pixel intensity differences:

- **No feature extraction**: use raw pixel intensities.
- **Dense reconstruction**: estimate depth for all pixels.
- **Examples**: LSD-SLAM, DSO (Direct Sparse Odometry), SVO.

Direct methods: accurate, handle low-texture, but sensitive to lighting changes.

## 3. Major SLAM Systems

### 3.1 ORB-SLAM family

Mur-Artal et al. (2015): feature-based visual SLAM using ORB features.

- **ORB-SLAM**: monocular, stereo, RGB-D variants — tracking, mapping, loop closure, relocalization, map reuse.
- **ORB-SLAM2**: improved — better accuracy, multi-map.
- **ORB-SLAM3**: visual-inertial — camera + IMU fusion, ATLAS map system (multiple maps), state-of-art ~2021.

ORB-SLAM3: widely used, robust, real-time — standard for research and many applications.

### 3.2 LSD-SLAM and DSO

Direct methods:

- **LSD-SLAM** (Engel et al. 2014): large-scale direct monocular SLAM — semi-dense reconstruction.
- **DSO** (Engel et al. 2017): direct sparse odometry — highly accurate, efficient, no loop closure (odometry only).
- **SVO** (Forster et al. 2016): semi-direct visual odometry — feature + direct hybrid, real-time.

### 3.3 LiDAR SLAM

Laser-based mapping — accurate geometry:

- **LOAM** (Zhang & Singh 2014): LiDAR odometry and mapping — edge/plane features, real-time.
- **LeGO-LOAM**: ground-optimized — segment ground, map ground + features separately.
- **Cartographer** (Google): 2D/3D LiDAR SLAM — real-time, robust, used in robotics competitions.
- **LIO-SAM**: LiDAR-inertial odometry + mapping — tight sensor fusion.
- **FAST-LIO**: fast LiDAR-inertial odometry — efficient, accurate.

LiDAR SLAM: accurate in all lighting, works in darkness, but expensive sensors.

### 3.4 Visual-inertial SLAM

Camera + IMU fusion — complementary strengths:

- **Tightly-coupled**: joint optimization — VINS-Mono, OKVIS, Basalt.
- **Loosely-coupled**: separate estimation + fusion — simpler, less accurate.
- **Benefits**: IMU provides high-rate motion, works in low texture; camera provides drift correction, loop closure.

### 3.5 Multi-sensor SLAM

Fuse multiple sensors — camera + LiDAR + IMU + wheel odometry:

- **LIO-SAM**: LiDAR + IMU.
- **LVI-SAM**: LiDAR + visual + inertial — comprehensive fusion.
- **FAST-LIVO**: LiDAR + visual + inertial — state-of-art.

## 4. Loop Closure and Global Consistency

### 4.1 Loop detection

Detect when robot revisits location:

- **Visual**: DBoW (bag of words), NetVLAD, CosPlace — image retrieval.
- **LiDAR**: scan context, overlap-based methods.
- **Verification**: geometric verification (RANSAC) to avoid false positives.

### 4.2 Pose graph optimization

Add loop closure constraint → optimize entire trajectory:

- **G2O, GTSAM, Ceres**: pose graph optimization libraries.
- **iSAM**: incremental smoothing — real-time updates.
- **Correction**: loop closure eliminates accumulated drift — map becomes globally consistent.

## 5. SLAM Variants and Extensions

### 5.1 Semantic SLAM

Integrate object/scene understanding:

- **SemanticFusion**: dense semantic labels on map.
- **Kimera**: metric-semantic SLAM — objects, humans, scenes.
- **Applications**: task-level planning, human-robot interaction.

### 5.2 Dynamic SLAM

Handle moving objects:

- **Dynamic object filtering**: segment dynamic points, exclude from map.
- **DS-SLAM, DynaSLAM**: detect and handle dynamics.
- **Challenges**: moving objects corrupt map if not handled.

### 5.3 Multi-session and lifelong SLAM

Map changes over time:

- **Multi-session**: merge maps from different sessions — experience-based mapping.
- **Lifelong SLAM**: continuously update map as environment changes — lifelong mapping.
- **Applications**: long-term autonomy, changing environments.

### 5.4 Multi-robot SLAM

Multiple robots share map:

- **Collaborative SLAM**: share observations → joint map.
- **Map merging**: combine individual maps — alignment challenges.
- **Distributed SLAM**: decentralized estimation.

## 6. Evaluation

### 6.1 Metrics

- **Absolute Trajectory Error (ATE)**: RMSE of position error vs. ground truth.
- **Relative Pose Error (RPE)**: local drift over short segments.
- **Map accuracy**: geometric error of reconstructed map.
- **Runtime**: processing speed — real-time requirement.

### 6.2 Benchmarks

- **KITTI**: autonomous driving dataset — odometry benchmark.
- **EuRoC**: MAV dataset — visual-inertial SLAM.
- **TUM RGB-D**: RGB-D SLAM benchmark.
- **ETH3D**: large-scale reconstruction benchmark.
- **ScanNet**: indoor RGB-D sequences.

## 7. Applications

- **Autonomous vehicles**: localization + mapping for navigation — HD maps, SLAM for unknown areas.
- **Drones**: GPS-denied navigation, indoor flight, inspection, search-and-rescue.
- **Robots**: warehouse navigation, service robots, exploration, vacuum cleaners.
- **AR/VR**: visual positioning for overlay — device localization in environment.
- **Augmented reality**: align virtual objects with real world.

## 8. Open Problems

- **Robustness**: SLAM fails under challenging conditions — dynamic environments, low texture, extreme lighting.
- **Scalability**: city-scale, lifelong mapping — memory, computation.
- **Dynamic environments**: moving objects, changing scenes — dynamic SLAM.
- **Sensor fusion**: optimal multi-sensor fusion — learned fusion.
- **Semantic understanding**: beyond geometry — scene understanding, object-level mapping.
- **Learning-based SLAM**: end-to-end learned SLAM — emerging research.
- **Multi-robot**: coordination, communication, decentralized SLAM.

## 9. Frontend-Backend SLAM Architecture

Production SLAM systems separate into a high-rate **frontend** (odometry) and a lower-rate **backend** (global optimization), a distinction that structures nearly every deployed system:

- **Frontend (10-100 Hz):** processes every sensor frame — feature extraction and matching (ORB-SLAM), or scan-to-scan registration (LOAM) or direct image alignment (DSO) — producing relative pose estimates and local map updates. The frontend must be real-time and locally consistent; it cannot afford loop closures or global optimization.
- **Backend (0.5-5 Hz):** receives keyframes and constraints from the frontend, detects loop closures via place recognition (visual bag-of-words, Scan Context for LiDAR), and runs pose-graph or bundle-adjustment optimization to produce a globally consistent trajectory and map. The backend can be slow because it runs asynchronously.

This separation is what makes SLAM tractable in real time: the robot navigates on frontend odometry (locally accurate over short horizons) while the backend quietly corrects drift. When a loop closure is found, the corrected trajectory is published and the control stack smoothly transitions — a well-engineered system makes this correction invisible to the robot's motion.

**Tightly-coupled vs. loosely-coupled fusion** is the second architectural axis. Tightly-coupled systems feed raw measurements (image features, IMU samples, LiDAR points) into one estimator — maximum accuracy, maximum complexity (LIO-SAM, ORB-SLAM3's visual-inertial mode). Loosely-coupled systems run independent odometry pipelines and fuse their outputs — simpler, modular, slightly less accurate. The trend in modern systems is tight coupling for the primary exteroceptive-inertial pair with loose coupling for secondary sensors.

## 10. Keyframes, Marginalization, and Sliding Window Estimation

Running a full SLAM optimization over all history is infeasible — memory and compute grow without bound. The solution is the **sliding-window filter**: optimize only the most recent K poses (typically 5-20) plus a compact summary of older history.

**Keyframe selection** determines which poses enter the window. Criteria: sufficient parallax/baseline from the last keyframe (translation and rotation thresholds, e.g., 0.1 m or 10°), tracking quality above threshold, and periodic time-based insertion. Keyframes are the nodes of the pose graph; intermediate frames only contribute constraints.

**Marginalization** (also called the Schur complement) compresses the oldest keyframe's information into a prior on the remaining state — the landmark observations and motion constraints involving the marginalized pose are algebraically eliminated, leaving a dense prior term. This preserves information (the map "remembers" what was seen) without retaining the full history. VINS-Mono and ORB-SLAM3 both implement marginalization; getting it right is one of the subtle correctness issues in visual-inertial SLAM — incorrect marginalization causes inconsistency where the filter becomes overconfident or biased.

**Fixed-lag smoothing** is the alternative: keep all poses within a time window (e.g., last 10 seconds) and marginalize everything older. The window slides forward, bounding compute while retaining recent loop-closure correction ability.

## 11. SLAM Evaluation Methodology

Evaluating SLAM is more nuanced than a single accuracy number:

- **ATE/RPE computation** requires ground-truth trajectories — motion-capture systems (sub-mm accuracy) for indoor benchmarks, high-precision GNSS/INS for outdoor. The standard tool is `evo` (Python package) implementing the Umeyama alignment and SE(3) error metrics from Sturm et al.
- **Dataset selection matters enormously.** EuRoC (drone, good lighting, motion capture ground truth) is easy; TUM VI (dark rooms, aggressive motion) is hard; KITTI (driving, long trajectories) tests scale. A system scoring well on EuRoC may fail on TUM VI — report per-dataset results.
- **Failure analysis is mandatory.** Track not just mean error but failure rate (trajectories where ATE exceeds threshold or tracking is lost). A system that works 95% of the time with excellent accuracy on the rest is very different from one that works 100% of the time with mediocre accuracy.
- **Runtime profiling** on target hardware — SLAM that runs at 30 Hz on a desktop GPU may run at 5 Hz on a Jetson Orin, which changes which algorithms are viable.
- **Map quality** is often evaluated separately: landmark position error, map completeness, and consistency with the trajectory estimate.

## 12. Exercises

1. **Frontend/backend timing.** A visual-inertial SLAM system runs frontend at 30 Hz and backend optimization every 2 s. If a loop closure is detected at t = 100.3 s, estimate when the corrected map becomes available and how the robot's pose estimate transitions.
2. **Marginalization.** Explain in words why marginalizing the oldest keyframe preserves more information than simply dropping it. What information is lost?
3. **Keyframe selection.** For a robot moving at 1 m/s in a feature-rich corridor, compute the expected keyframe insertion rate with thresholds of 0.1 m translation / 10° rotation. What happens if thresholds are set too low (every frame becomes a keyframe)?
4. **Benchmark analysis.** Download EuRoC MH_01 and run ORB-SLAM3. Compare ATE with and without loop closures enabled. Report the drift rate (m/s) before closure.
5. **System design.** Select a SLAM stack for: (a) a warehouse AMR with known floor plan, (b) a drone inspecting a GPS-denied building interior, (c) a self-driving car in urban canyons. Justify sensor and algorithm choices for each.
6. **Failure diagnosis.** A SLAM system drifts badly in a long corridor but works in rooms. Diagnose the cause and propose two fixes (one algorithmic, one operational).

## 13. Summary

SLAM solves the coupled problem of localization and mapping: probabilistic formulations (EKF, particle filters), graph-based optimization (pose graphs), and direct methods (photometric) are the main approaches. ORB-SLAM3 (visual-inertial), LOAM/LIO-SAM (LiDAR-inertial), and multi-sensor systems dominate. Loop closure corrects drift via place recognition + pose graph optimization. SLAM enables autonomous navigation in unknown environments — foundational for robots, drones, vehicles, and AR.

## Appendix A. Visual-Inertial Odometry in Detail

The most widely deployed SLAM modality is visual-inertial odometry (VIO), fusing a camera with an IMU in a tightly-coupled estimator. The mathematical structure: the IMU provides high-rate (100-1000 Hz) angular velocity and linear acceleration measurements that propagate the state between camera frames; camera frames (10-30 Hz) provide absolute orientation constraints (via feature observations) that correct IMU drift.

The key insight is **observability**: pure IMU integration drifts unboundedly (position error grows quadratically with time); pure vision drifts in scale (monocular) or fails in low texture; but the *combination* is observable — the IMU provides metric scale and high-frequency motion, the camera provides absolute orientation and position corrections. This is why VIO achieves drift rates of 0.5-2% of distance traveled over hundreds of meters — good enough for most navigation tasks without loop closures.

Implementation detail matters: IMU-camera time synchronization must be within ~1 ms (achieved via hardware triggering or online time-offset estimation); IMU biases (gyroscope drift, accelerometer offset) must be estimated online as additional state variables; and the estimator must handle camera-IMU extrinsic calibration (often estimated jointly with the trajectory). ORB-SLAM3, VINS-Mono, and Basalt are the reference implementations; each makes different trade-offs between accuracy, robustness, and computational cost.

## Appendix B. Learning-Based SLAM and the End-to-End Question

A research frontier is **end-to-end learned SLAM**: neural networks that predict pose directly from sensor streams, or that learn feature representations optimized for the SLAM task rather than generic computer vision. Approaches include deep visual odometry (CNNs regressing frame-to-frame motion), learned local mapping (neural implicit maps), and differentiable SLAM (backpropagating through the estimator to learn sensor models). The promise is better robustness to degenerate conditions (learned features work where hand-crafted ones fail) and the ability to fuse arbitrary sensor modalities through learned representations. The challenge is that learned systems lack the geometric guarantees of classical SLAM — no convergence proofs, no uncertainty quantification, and brittleness under distribution shift. The likely near-term outcome is hybrid: learned components (feature extraction, place recognition, dynamic object filtering) inside classical estimation frameworks, preserving the geometric backbone while gaining learned robustness.

## Appendix C. Information Filters and the Matrix Inversion Lemma

The information filter is the algebraic dual of the Kalman filter: instead of tracking the state mean μ and covariance Σ, it tracks the **information vector** η = Σ⁻¹μ and **information matrix** Λ = Σ⁻¹. The predict and update steps swap roles — prediction becomes a matrix inversion (covariance form), update becomes a simple addition:

```
Prediction:   Λ⁻ = (F Λ⁻¹ Fᵀ + Q)⁻¹     η⁻ = Λ⁻ (F Λ⁻¹ η + ...)
Update:       Λ⁺ = Λ⁻ + Hᵀ R⁻¹ H          η⁺ = η⁻ + Hᵀ R⁻¹ z
```

The update is just accumulation of information — measurements add rank-one (or low-rank) contributions to Λ. This makes the information form natural for **multi-sensor fusion**: asynchronous measurements from any sensor simply add their information terms without touching other sensors' contributions. It is also the natural representation for **pose-graph SLAM**: each edge contributes an information (precision) matrix block, and the whole graph optimization is sparse linear algebra on Λ.

The cost: prediction requires inverting the information matrix back to covariance — expensive for high-dimensional states, though the matrix inversion lemma and sparse structure mitigate this. iSAM and iSAM2 (Kaess et al.) exploit the information form with incremental Cholesky factorization, enabling real-time smoothing over thousand-pose graphs — the mathematical core of modern graph SLAM backends.

## Appendix D. Gauge Freedom and Anchor Constraints

A pose graph built purely from relative measurements has a **gauge freedom**: the entire solution can be globally translated and rotated without changing any edge residuals — seven degrees of freedom (3 translation, 3 rotation, and in some formulations scale for monocular SLAM) are unobservable. The optimizer handles this by either (a) anchoring one pose at the origin with a prior, or (b) adding a gauge-fixing constraint. Failure to fix the gauge produces a singular system matrix — solvers detect this as a "singular Hessian" and either fail or return arbitrary gauge drift between runs, which manifests as the map "jumping" between sessions even when locally consistent.

Related subtlety: **scale observability**. Monocular visual SLAM cannot observe absolute scale — the trajectory and map can be uniformly scaled. Stereo, RGB-D, IMU, or known-size objects inject scale. In monocular systems, scale drifts slowly (a few percent per trajectory segment) until a loop closure with a known-distance constraint or an IMU segment corrects it. This is why pure monocular SLAM is rarely used for metrically demanding tasks without scale initialization.

## Appendix E. Robust Kernels and Outlier Rejection

Real SLAM data contains outliers: false loop closures (a visually similar but different location), dynamic objects mistaken for static structure, and degenerate scan matches. Least-squares objectives treat all residuals equally — a single 10-sigma outlier can drag the entire trajectory. The standard defense is the **robust kernel**: replace the quadratic cost ρ(r) = r² with a function that saturates for large residuals:

- **Huber**: quadratic near zero, linear beyond threshold δ — smooth, widely used.
- **Cauchy/Geman-McClure**: redescending — outliers contribute almost nothing, but the cost becomes non-convex (requires good initialization).
- **Dynamic covariance scaling**: adapt each edge's covariance based on residual magnitude — automatic down-weighting.

Robust kernels make optimization resistant but do not eliminate the need for **outlier rejection at detection time**: visual place recognition returns candidate loop closures ranked by similarity score; geometric verification (PnP + RANSAC against the current map) must confirm the candidate produces a consistent relative pose before it enters the graph. A false loop closure admitted into the graph is the most damaging failure in SLAM — it can globally distort a previously correct map. Production systems add conservatism: require multiple confirmations (the same place revisited at different times), check residual consistency after optimization, and maintain a "recently rejected" blacklist.

## Appendix F. Exercises (Additional)

7. **Gauge fixing.** Explain why anchoring the first pose removes gauge freedom but anchoring an intermediate pose does not. What happens to the information matrix when no gauge is fixed?
8. **Robust kernel choice.** A pose graph contains 500 edges, of which an estimated 2% are outliers with residuals 5-50× the inlier noise. Compare Huber vs. Cauchy kernels for this case: which converges more reliably from a noisy initialization?
9. **Monocular scale.** A monocular SLAM system estimates a trajectory of length 100 m. If scale is unobserved and drifts at 2% per 100 m, compute the expected map scale error after a 1 km trajectory and explain why loop closure partially corrects it.
10. **iSAM complexity.** iSAM2 performs incremental updates on a pose graph with 10,000 poses. Explain why the incremental Cholesky update is O(1)-ish per new pose while batch re-factorization is O(n) or worse, and identify the conditions under which the incremental advantage degrades (loop closures far back in the graph).
