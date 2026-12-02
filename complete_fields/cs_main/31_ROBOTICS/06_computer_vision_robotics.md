---
id: rob-06
title: "Computer Vision for Robotics"
domain: robotics
subdomain: computer_vision
abstract: "Computer vision enables robots to see and understand their environment — object detection, pose estimation, scene understanding, and visual servoing. This treatise covers how CV techniques are adapted for robotics (real-time requirements, robustness, domain shift), key applications (object detection, 6D pose estimation, semantic segmentation, visual servoing, visual odometry), integration with robot control, and the unique challenges of deploying CV in robotic systems."
keywords: [computer vision robotics, visual servoing, 6D pose estimation, object detection robotics, scene understanding, visual odometry, robot vision, real-time vision]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Siciliano & Khatib Handbook of Robotics, Corke Robotics Vision and Control, Chaumette & Hutchinson visual servoing, Tremblay et al. 2018 deep object pose estimation]
evidence_class: widely_accepted_practice
related: [rob-05, rob-07, rob-08, cv-04]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/06_computer_vision_robotics.md
document_type: document
last_reviewed: 2026-11-25
---

# Computer Vision for Robotics

## 1. Vision in Robotic Systems

Computer vision gives robots 'eyes' — cameras capture visual information, CV algorithms extract meaning. Unlike general CV (photos, videos), robotic vision must operate in real-time, handle dynamic environments, and integrate tightly with robot control. Applications: object detection, pose estimation, scene understanding, visual servoing, visual odometry, manipulation guidance.

Unique requirements: real-time (10-30Hz minimum), robustness (varying lighting, occlusion, motion blur), integration with control loops, embedded deployment (limited compute), safety-critical reliability.

## 2. Object Detection for Robotics

Detect objects robot needs to interact with:

- **2D detection**: bounding boxes in image — YOLO, SSD, RT-DETR variants optimized for real-time.
- **3D detection**: bounding boxes in 3D space — PointPillars, PV-RCNN for LiDAR; monocular 3D detectors.
- **Instance segmentation**: pixel-level object masks — Mask R-CNN, YOLO-seg, SAM for precise boundaries.
- **Domain adaptation**: synthetic training → real deployment — domain randomization, sim-to-real transfer.

Robotic-specific challenges: cluttered environments, occlusion, novel objects, lighting variations, real-time constraints.

## 3. 6D Pose Estimation

Estimate object position + orientation (6 degrees of freedom) — critical for manipulation:

### 3.1 Instance-level pose

Known object models — estimate pose for specific instances:

- **Feature matching**: SIFT/ORB features → PnP (Perspective-n-Point) — classical approach.
- **Template matching**: match image to rendered templates — works for textureless objects.
- **Deep learning**: PVN3D, DenseFusion, FoundationPose — predict keypoints + pose from RGB-D.
- **MegaPose**: render-and-compare — synthetic training, real-world generalization.

### 3.2 Category-level pose

Object category (e.g., 'mug', 'bottle') without specific model:

- **Canonical shape**: learn category-level shape prior → estimate pose + shape deformation.
- **NOCS** (Normalized Object Coordinate Space): map pixels to canonical object coordinates → solve pose.
- **FoundationPose, GDR-Net**: state-of-art category-level pose estimation.

### 3.3 Applications

Grasp planning (need object pose), bin picking, assembly, manipulation — pose estimation is prerequisite for most manipulation tasks.

## 4. Semantic Segmentation

Pixel-level scene understanding — classify each pixel:

- **Semantic segmentation**: 'road', 'obstacle', 'graspable', 'human' — FCN, U-Net, DeepLab, SegFormer.
- **Panoptic segmentation**: stuff + things — unified scene understanding.
- **Robotic applications**: obstacle detection (free space vs. obstacles), graspable region detection, terrain classification, human detection for safety.

Robotic segmentation must be real-time and robust — optimized architectures (BiSeNet, Fast-SCNN, PIDNet) for embedded deployment.

## 5. Visual Servoing

Control robot motion using visual feedback — closed-loop visual control:

### 5.1 Position-based visual servoing (PBVS)

Estimate target pose in 3D → compute camera/robot motion to align. Requires 3D pose estimation — accurate but complex.

### 5.2 Image-based visual servoing (IBVS)

Directly regulate image features (2D points, lines) to desired positions — no 3D reconstruction needed. Feature errors → camera velocity via interaction matrix.

### 5.3 Hybrid and advanced

- **Hybrid visual servoing**: combine position + image based.
- **Deep visual servoing**: learn visual servoing policies — end-to-end from images to actions.
- **Applications**: grasping (align gripper to object), docking, inspection, tracking moving targets.

Visual servoing enables: precise manipulation, target tracking, inspection tasks — feedback control using vision.

## 6. Visual Odometry and SLAM

Estimate camera/robot motion from visual data:

- **Visual odometry**: estimate camera motion frame-to-frame — feature tracking (ORB-SLAM), direct methods (DSO), deep learning (DROID-SLAM, DPVO).
- **SLAM**: simultaneous localization + mapping — build map while tracking pose. ORB-SLAM3 (visual-inertial), LIO-SAM (LiDAR-inertial).
- **Applications**: robot navigation, autonomous vehicles, drone flight, AR.

## 7. Scene Understanding for Robotics

Beyond objects — understand scene context:

- **Scene classification**: 'kitchen', 'office', 'warehouse' — context for task planning.
- **Scene graphs**: object relationships — 'cup on table', 'person holding box'.
- **Activity recognition**: understand human activities — 'person is cooking' → anticipate needs.
- **Affordance detection**: what actions are possible — 'graspable', 'sittable', 'openable'.

Scene understanding enables: context-aware planning, human-robot interaction, task generalization.

## 8. Integration with Robot Control

Vision outputs feed into robot control pipeline:

```
Camera → CV Perception → State Estimate → Planning → Control → Actuation
```

- **Perception frequency**: vision runs at 10-30Hz; control at 100Hz-1kHz — need asynchronous architecture.
- **Latency**: vision processing takes time — predict ahead, use predictive control.
- **Uncertainty**: vision outputs have confidence — incorporate into planning (probabilistic planning).
- **Safety**: vision-based safety (human detection, collision prediction) — real-time requirements.

## 9. Deep Learning for Robotic Vision

### 9.1 End-to-end approaches

Learn perception + control jointly — vision-based RL, imitation learning:

- **Behavior cloning**: map images → actions directly — no explicit perception.
- **Deep RL**: learn policies from visual observations — sim-to-real challenges.
- **Foundation models**: RT-2, OpenVLA — large models for vision-based robot control.

### 9.2 Sim-to-real transfer

Train in simulation → deploy on real robot:

- **Domain randomization**: vary lighting, textures, camera parameters in sim — improve robustness.
- **Domain adaptation**: align sim and real distributions — image translation, feature alignment.
- **Challenges**: reality gap, sensor differences, dynamics mismatch.

## 10. Challenges Specific to Robotic Vision

- **Real-time**: process images fast enough for control loop — efficient architectures, edge deployment.
- **Robustness**: handle lighting changes, motion blur, occlusion, sensor noise.
- **Domain shift**: train in lab → deploy in wild — adaptation needed.
- **Calibration**: camera-robot calibration critical — extrinsic calibration errors cause pose errors.
- **Safety**: vision failures can cause accidents — need redundancy, uncertainty awareness.
- **Power/compute**: embedded robots have limited compute — efficient models, edge AI.

## 11. Applications

- **Manipulation**: object detection, pose estimation, grasp planning — bin picking, assembly.
- **Navigation**: visual odometry, obstacle detection, path planning — autonomous mobile robots.
- **Inspection**: defect detection, quality control — industrial robots.
- **Agriculture**: crop/weed detection, fruit picking — agricultural robots.
- **Healthcare**: surgical assistance, endoscopy — surgical robots.
- **Service**: object recognition, human detection — service robots.

## 12. Visual Servoing: The Mathematics

Visual servoing is the canonical example of vision closed tightly around control. In **image-based visual servoing (IBVS)**, the controller regulates 2D image features directly. For a point feature at pixel coordinates (u, v), the relationship between camera velocity ν = (v_x, v_y, v_z, ω_x, ω_y, ω_z) and feature velocity is the **interaction matrix** L:

```
[ů]   [ -fx/Z   0    u/Z   uv/fx  -(fx + u²/fx)  v ]
[v̇] = [  0   -fy/Z  v/Z  -(fy + v²/fy)  uv/fy   -u ] · ν
[ṡ]   [  0      0     0      -v        u        0 ]
```

where (fx, fy) are focal lengths and Z is the feature's depth. The control law is ν = −λ·L⁺·e, where e = s − s* is the feature error and L⁺ is the damped pseudoinverse. The striking property: IBVS controls image error directly without ever computing 3D position — it converges even when depth is unknown, though convergence to the desired *pose* (not just image appearance) is not guaranteed for large displacements (the "aperture problem" of IBVS).

**Position-based visual servoing (PBVS)** instead estimates the full 3D pose (position p, rotation R) of the target relative to the camera and commands camera velocity toward the desired pose: ν = −λ·(position error, rotation error via log map). PBVS has a well-defined task-space error and predictable trajectories but requires accurate 3D estimation and can fail when the target leaves the field of view or pose estimation degrades.

**Hybrid and deep approaches** combine both: switch between IBVS (large errors, robust) and PBVS (fine positioning, precise), or learn the visual servoing policy end-to-end (e.g., predicting joint velocities directly from image pairs). Deep visual servoing shows strong results for specific tasks but requires substantial training data per task class.

## 13. Camera Pose Estimation: PnP and Beyond

Recovering camera pose from 2D-3D correspondences is the Perspective-n-Point (PnP) problem — the workhorse of visual odometry, AR, and structure-from-motion. Given n ≥ 3 (usually 4-6) 2D image points with known 3D coordinates, solve for rotation R and translation t such that the projection equations hold. Classical solvers: P3P (3 points, up to 4 solutions), EPnP (efficient, any n), and UPnP. In practice, RANSAC wraps the solver: sample minimal subsets, solve, count inliers under reprojection-error threshold — robust to outlier feature matches, which are common under occlusion and repetitive texture.

Modern deep pose estimation goes further: **absolute pose regression** networks predict camera pose directly from images (trained on large datasets, but less accurate than geometric methods); **scene coordinate regression** (DSAC*) predicts 3D coordinates for each pixel then solves PnP in a differentiable way; **neural implicit representations** (NeRF-based localization) optimize pose against a learned scene model. For robotics, the dominant paradigm remains feature-based: ORB features → match → PnP/RANSAC → local bundle adjustment for refinement.

## 14. Real-Time Vision Architecture for Robots

Robotic vision pipelines are engineered around strict latency budgets. A typical manipulation cell runs: camera capture at 30 Hz (33 ms period) → preprocessing (rectification, undistortion) ~2 ms → detection/segmentation ~10-20 ms on GPU → pose estimation ~5 ms → publish to control at 20-30 Hz. The control loop runs at 100-1000 Hz and consumes the latest vision estimate asynchronously — a classic producer-consumer pattern where stale estimates are preferable to blocking.

Latency reduction techniques: **ROI-limited inference** (crop to region of interest before running the network — 4-10× speedup), **temporal tracking** (detect sparsely at 5-10 Hz, track features densely at 100+ Hz via KLT optical flow), **model quantization and TensorRT compilation** (2-4× speedup), and **multi-camera pipelining** (stereo pairs processed in parallel on separate GPU streams). For safety-critical perception (human detection for cobots), redundancy is mandatory: two independent detectors on different camera views must agree before motion resumes.

## 15. Exercises

1. **IBVS derivation.** For a point feature at (u, v) = (400, 300) in a 640×480 image with fx = fy = 600, Z = 0.8 m, compute the interaction matrix row for u. If the desired feature position is (320, 240), compute the camera velocity command ν = −λL⁺e for λ = 0.5.
2. **PnP practice.** Implement EPnP or use OpenCV's `solvePnP` with RANSAC on 6 synthetic 2D-3D correspondences. Add 30% outliers and measure pose error vs. outlier rate.
3. **Latency budget.** A manipulation pipeline has 33 ms per frame. Allocate time across capture, preprocessing, detection, pose estimation, and control. If detection takes 25 ms, propose two optimizations that bring total latency under 30 ms.
4. **Visual servoing comparison.** For a grasping task with a 30 cm approach distance, compare IBVS and PBVS: which converges faster, which is more robust to calibration error, which handles feature loss better?
5. **Domain gap.** A detector trained on synthetic warehouse images achieves 95% mAP in sim but 60% on real images. Propose a domain-randomization scheme and an evaluation protocol to close the gap.

## 16. Summary

Computer vision is essential for robotics: object detection localizes targets, 6D pose estimation enables manipulation, semantic segmentation provides scene understanding, visual servoing enables closed-loop control, and visual odometry/SLAM support navigation. Robotic vision faces unique challenges — real-time requirements, robustness, domain shift, calibration — requiring specialized architectures and integration with robot control. Deep learning and foundation models are transforming robotic vision, enabling more capable and general-purpose robots.

## Appendix A. Foundation Models and Vision-Language-Action Systems

The frontier of robotic vision is the **vision-language-action (VLA) model**: a single neural network that takes camera images and a language instruction ("pick up the red cup") and outputs robot actions directly. Systems like RT-2 (Google DeepMind), OpenVLA (open-source), π0 (Physical Intelligence), and Gemini Robotics represent this paradigm. They are built by fine-tuning large vision-language models (trained on internet-scale image-text data) on robot trajectory datasets, with actions discretized into tokens so the same transformer architecture handles both modalities.

The significance is generalization: a VLA trained on thousands of tasks across hundreds of objects can execute novel instructions on novel objects without task-specific programming — the first step toward general-purpose manipulation. The limitations are equally instructive: inference runs at 1-10 Hz (too slow for reactive control), precision is insufficient for tight-tolerance assembly, and reliability on out-of-distribution scenarios remains below industrial thresholds. The emerging architecture is **hierarchical**: a slow VLA handles task-level decisions ("which object, which grasp strategy") while fast classical or learned low-level controllers handle reactive execution (visual servoing, force control). This mirrors how humans operate — deliberate planning at seconds scale, reflexive control at milliseconds.

## Appendix B. Dataset and Benchmark Landscape

Robotic vision progress is gated by data. Key datasets: **YCB-Video** (92 objects, 133k frames with 6D pose — the bin-picking benchmark), **HOPE** (28 household objects), **T-LESS** (textureless industrial parts — the hard case for feature-based methods), **LineMOD** (the original pose benchmark), and **RoboNet/BridgeData/Open X-Embodiment** (large-scale multi-robot trajectory datasets for learning). Synthetic data from NVIDIA Isaac Sim, Google RoboSuite, and Toyota's ALOHA simulations supplements real data at scale.

The benchmark lesson: public benchmarks measure narrow slices of capability. A model scoring 95% ADD-S on YCB-Video may still fail on transparent objects, specular surfaces, or heavy occlusion — the "long tail" that dominates real deployments. The field's response is domain-specific evaluation: every serious robotics lab maintains private test sets collected in conditions matching the target deployment. This mirrors the broader ML lesson that benchmark saturation does not equal capability — it marks the boundary where domain adaptation and robustness engineering begin.

## Appendix C. Vision System Design Case Study: Bin Picking

A production bin-picking cell is the canonical robotic vision application. The engineering specification reveals the full pipeline: overhead stereo or structured-light cameras capture the bin at 10-20 Hz; a segmentation network isolates individual items (trained on thousands of synthetic renders with domain randomization); a pose network estimates 6D pose for each item (FoundationPose or a custom RGB-D network); a grasp planner scores candidate grasps for stability and reachability; the robot executes top-down or side grasps with force-limited compliance.

The hard problems are not the headline metrics but the edges: transparent objects (no depth return — handled by RGB-only pose estimation or polarization cameras), reflective surfaces (specular highlights corrupt depth — handled by multi-view fusion), deformable bags (no rigid pose — handled by learned deformation-aware grasping or singulation first), and piled clutter (occluded items — handled by iterative "pick the accessible one first" strategies that reshuffle the bin over multiple cycles).

The production metric that matters is **throughput-adjusted yield**: picks per hour times success rate, minus exception-handling cost. A system that picks 400 items/hour at 97% success beats one at 500/hour at 90% because exceptions (dropped items, mispicks requiring manual clearing) dominate the economics. This is why production systems over-engineer the easy 80% of cases — the long tail determines whether the cell is profitable.

## Appendix D. Camera Models and Calibration Mathematics

Every geometric vision algorithm rests on the **pinhole camera model**: a 3D point P = (X, Y, Z) in camera coordinates projects to pixel (u, v) via

```
u = fx·X/Z + cx
v = fy·Y/Z + cy
```

where fx, fy are focal lengths in pixels and (cx, cy) is the principal point (typically near the image center). Real lenses deviate from this ideal model through **radial distortion** (pixels bend outward from center, dominant in wide-angle lenses) and **tangential distortion** (from lens-sensor misalignment); both are corrected by a polynomial model with coefficients k1, k2, k3 and p1, p2 estimated during calibration.

**Intrinsic calibration** (fx, fy, cx, cy, distortion coefficients) is estimated from images of a known calibration target — a checkerboard or AprilTag board observed at many poses. The standard procedure collects 15-30 views spanning the field of view, detects corner features, and solves a bundle-adjustment problem minimizing reprojection error. **Extrinsic calibration** determines the camera's pose relative to the robot base or another sensor — typically via hand-eye calibration (AX = XB formulation, solved by Tsai-Lenz or Park methods) or by observing calibration targets at known robot poses.

Calibration quality directly bounds downstream accuracy. A 0.5-pixel reprojection error at 640 px width translates to roughly 0.05° of angular error — acceptable for detection, marginal for precision grasping at 1 m. Reprojection errors above 1-2 pixels indicate either poor calibration, rolling-shutter artifacts (common in CMOS cameras moving during exposure), or lens heating drift — all of which corrupt pose estimates in ways that are hard to detect downstream.

## Appendix E. Depth Sensing Modalities Compared

Depth is the hardest visual quantity to estimate and the most valuable for robotics. The major modalities trade accuracy, range, robustness, and cost differently:

- **Stereo vision** computes depth by triangulating corresponding pixels between two cameras: disparity d = fx·B/Z where B is baseline. Sub-pixel disparity matching (via SGBM or learned matchers) gives depth accurate to ~1% of range within the usable baseline-limited range (typically 0.5-5 m for a 10 cm baseline). Fails on textureless surfaces, repetitive patterns, and beyond the disparity search range.
- **Structured light** (Kinect-style) projects a known pattern and observes deformation — extremely accurate at short range (millimeter at 1 m), immune to texture problems, but fails outdoors in bright light and on reflective/absorptive surfaces.
- **Time-of-flight (ToF)** cameras measure per-pixel phase delay of modulated light — fast (full-frame depth at 30+ Hz) and compact, but suffer multi-path interference (light bouncing off multiple surfaces corrupts phase) and ambient-light sensitivity.
- **LiDAR** provides sparse but precise 3D points at tens of meters — the gold standard for outdoor navigation, expensive and sparse for manipulation.

No single modality dominates; production systems fuse modalities — e.g., stereo for manipulation workspace, LiDAR for navigation, ToF for fast reactive obstacle avoidance.

## Appendix F. Exercises (Additional)

7. **Calibration sensitivity.** Given a camera with fx = 525 px calibrated to 0.3 px reprojection error, estimate the worst-case depth error for a stereo pair with 12 cm baseline measuring a target at 1.5 m. How does the error scale with distance?
8. **IBVS vs. PBVS revisited.** A camera must approach a flat wall squarely (keep optical axis perpendicular). IBVS regulates image moments of the wall's boundary; PBVS regulates the wall's estimated pose. For a 30° initial misalignment, which converges more reliably and why?
9. **Latency vs. freshness.** A detection pipeline produces results 40 ms after capture. A robot moving at 0.5 m/s acts on the latest estimate. Compute the spatial lag and propose a compensation strategy using constant-velocity prediction.
