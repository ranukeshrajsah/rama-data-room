---
id: cv-09
title: "Depth Estimation, Stereo Vision, and 3D Sensing"
domain: computer_vision
subdomain: depth_stereo
abstract: "Depth estimation recovers the distance to scene points — from stereo disparity to monocular prediction to active sensing. This treatise covers stereo vision fundamentals (epipolar geometry, disparity, triangulation), stereo matching algorithms (classical and deep learning), monocular depth estimation (supervised, self-supervised, foundation models), active depth sensing (LiDAR, structured light, ToF), RGB-D fusion, evaluation metrics, and applications in robotics, AR/VR, and autonomous systems."
keywords: [depth estimation, stereo vision, disparity, monocular depth, LiDAR, structured light, RGB-D, depth completion, 3D sensing]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Szeliski Computer Vision, Hartley & Zisserman, Godard et al. 2019 Monodepth2, Ranftl et al. 2022 Depth Anything, Khan et al. 2021 MVSNet survey]
evidence_class: widely_accepted_practice
related: [cv-08, cv-01, cv-11]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/09_depth_stereo.md
document_type: document
last_reviewed: 2026-11-25
---

# Depth Estimation, Stereo Vision, and 3D Sensing



## 1. Why Depth Matters

2D images lack depth — critical for spatial reasoning, manipulation, navigation, and 3D understanding. Depth estimation recovers per-pixel distance, enabling: obstacle avoidance, grasping, scene reconstruction, AR occlusion, bokeh effects, 3D printing. Methods span passive (stereo, monocular) and active (LiDAR, structured light, ToF) sensing.

## 2. Stereo Vision Fundamentals

### 2.1 Principle

Two cameras separated by baseline B observe same scene from slightly different viewpoints. Corresponding points appear at different horizontal positions — disparity d = x_left - x_right. Depth from triangulation:

Z = f·B / d

Larger disparity → closer object. Requires calibrated cameras (known intrinsics + extrinsics).

### 2.2 Epipolar constraint

Given point in left image, corresponding point in right image lies on epipolar line — reduces search from 2D to 1D. Fundamental/essential matrix encodes this relationship.

### 2.3 Rectification

Warp images so epipolar lines become horizontal — simplifies matching to row-wise search. Standard preprocessing for stereo.

## 3. Stereo Matching Algorithms

Find corresponding pixels → compute disparity → depth.

### 3.1 Classical methods

- **Block matching**: compare image patches across disparity range — SSD, SAD, NCC costs. Fast but struggles with textureless regions, occlusions.
- **Semi-Global Matching (SGM)**: dynamic programming along multiple directions — smoothness regularization. State-of-art classical, used in many systems.
- **Belief propagation**: probabilistic graphical model — accurate but slow.
- **Cost aggregation**: filter cost volumes (box, bilateral) before winner-take-all.

Classical stereo: interpretable, no training needed, but struggles with textureless areas, repetitive patterns, large disparities.

### 3.2 Deep learning stereo

- **GC-Net** (Kendall et al. 2017): build 4D cost volume (feature correlation) → 3D CNN regularization → disparity regression. End-to-end learned.
- **PSMNet** (Chang & Chen 2018): pyramid stereo matching — spatial pyramid pooling for context; state-of-art ~2018.
- **GANet**: guided aggregation — learned cost filtering.
- **RAFT-Stereo** (Lipson et al. 2021): adapt RAFT optical flow architecture to stereo — recurrent refinement, state-of-art accuracy + efficiency.
- **HITNet** (Tankovich et al. 2021): hierarchical tile-based — real-time, mobile deployment.
- **Foundation models**: FoundationStereo, DEFOM-Stereo — generalize across domains.

Deep stereo: handles textureless regions via learned priors, occlusions via confidence, but requires training data and compute.

## 4. Monocular Depth Estimation

Single image → depth — inherently ambiguous (scale unknown) but learnable:

### 4.1 Supervised methods

Train on RGB-D datasets (NYU Depth V2 indoor, KITTI outdoor driving):

- **Early CNNs**: Eigen et al. (2014) — first deep monocular depth.
- **MiDaS** (Ranftl et al. 2020): mixing datasets for robust zero-shot depth — relative depth (not metric).
- **DPT** (Ranftl et al. 2021): vision transformer backbone — state-of-art monocular depth.
- **Depth Anything** (Yang et al. 2024): large-scale self-supervised pretraining → fine-tune — state-of-art generalization.
- **Metric3D**: metric depth (absolute scale) — uses camera intrinsics.

### 4.2 Self-supervised methods

Train on monocular video without depth labels:

- **Monodepth** (Godard et al. 2017): train via photometric consistency — warp left image using predicted depth + estimated pose → reconstruct right image. Pose network estimates camera motion.
- **Monodepth2** (Godard et al. 2019): improvements — auto-masking, minimum reprojection loss.
- **ManyDepth**: multi-frame input for better accuracy.

Self-supervised: no depth labels needed, learns from video, but scale ambiguity (relative depth only), struggles with dynamic objects.

### 4.3 Zero-shot depth

Modern foundation models (Depth Anything V2, Marigold) generalize across domains without fine-tuning — relative or metric depth depending on variant.

## 5. Active Depth Sensing

Active methods emit light, measure return:

### 5.1 LiDAR (Light Detection and Ranging)

Laser pulses → time-of-flight → 3D point cloud. Types: mechanical (spinning, long-range automotive), solid-state (MEMS, flash, short-range). Advantages: accurate metric depth, long range, works in darkness. Disadvantages: sparse (vs. dense camera), expensive, weather-sensitive.

Automotive LiDAR: 64/128-beam, 200m range — standard for autonomous vehicles. Solid-state LiDAR emerging for cost reduction.

### 5.2 Structured light

Project known pattern (infrared stripes/dots) → camera captures deformation → depth via triangulation. Kinect-style. Advantages: dense depth, cheap. Disadvantages: indoor only (sunlight interferes), limited range (~5m), fails on reflective/absorptive surfaces.

### 5.3 Time-of-Flight (ToF)

Measure light round-trip time — direct (measure time) or indirect (measure phase shift of modulated light). Advantages: dense depth, compact. Disadvantages: multipath interference, range limitations.

### 5.4 Radar

Radio waves → range + velocity (Doppler). Advantages: works in all weather, long range. Disadvantages: low resolution, sparse.

## 6. RGB-D and Multi-Modal Fusion

Combine RGB camera + depth sensor:

- **RGB-D cameras**: Kinect, RealSense — aligned color + depth streams.
- **Fusion benefits**: depth disambiguates scale, color provides semantics — complementary.
- **Applications**: robotics manipulation, 3D scanning, AR.

## 7. Depth Completion and Refinement

Sparse depth (LiDAR, ToF) → dense depth map:

- **Classical**: interpolation, joint bilateral upsampling — guide by RGB edges.
- **Deep learning**: learn to densify sparse depth — PENet, NLSPN, CompletionFormer. Fuse sparse depth + RGB for accurate dense depth.

## 8. Evaluation

- **Abs Rel** (absolute relative error): mean |d_pred - d_gt| / d_gt — standard metric.
- **Sq Rel**: squared relative error — penalizes large errors.
- **RMSE**: root mean squared error — absolute error.
- **δ < threshold**: percentage of pixels within factor of ground truth (e.g., δ<1.25).
- **KITTI, NYU Depth, ETH3D**: standard benchmarks.

## 9. Applications

- **Autonomous driving**: obstacle detection, path planning — stereo + LiDAR standard.
- **Robotics**: manipulation (grasping requires depth), navigation, SLAM.
- **AR/VR**: occlusion handling, scene understanding — depth enables realistic rendering.
- **Photography**: portrait mode bokeh, 3D photos, refocusing.
- **Medical**: endoscopy 3D reconstruction, surgical navigation.
- **E-commerce**: 3D product visualization.
- **Agriculture**: crop height estimation, 3D field mapping.

## 10. Open Problems

- **Scale ambiguity**: monocular depth lacks absolute scale — need priors or sensor fusion.
- **Textureless/reflective surfaces**: stereo fails — need learning-based priors.
- **Real-time**: high-resolution dense depth on edge devices — efficiency.
- **Dynamic scenes**: moving objects violate static assumptions.
- **Sensor fusion**: combining RGB, stereo, LiDAR, radar optimally — learned fusion emerging.
- **Long-range**: accurate depth at 100m+ — challenging for all methods.

## 11. Summary

Depth estimation spans passive (stereo matching, monocular prediction) and active (LiDAR, structured light, ToF) methods. Stereo provides accurate metric depth with calibrated cameras; monocular depth estimation has advanced dramatically with deep learning and foundation models; active sensors provide reliable metric depth. RGB-D fusion combines complementary modalities. Applications span autonomous vehicles, robotics, AR/VR, and photography — depth is essential for spatial reasoning and 3D understanding.

## 12. Formal Derivation: Triangulation and Depth Error

### 12.1 Pinhole geometry

Let the left camera be at the origin of the world frame and the right camera displaced along the x-axis by baseline B. Both share intrinsics f (focal length in pixels) and principal point (c_x, c_y). For a 3D point P = (X, Y, Z) in the left camera frame, the left image projection is:

x_L = f·X/Z + c_x,   y_L = f·Y/Z + c_y

In the right camera frame, P' = (X - B, Y, Z), so:

x_R = f·(X - B)/Z + c_x

Disparity is d = x_L - x_R = f·B/Z, hence the canonical depth equation:

**Z = f·B / d**

This assumes rectified images, zero skew, identical focal lengths, and a purely horizontal baseline. Any violation (tilted baseline, non-frontal camera axes) introduces residual disparity offsets that must be corrected by the rectification homographies or a full fundamental-matrix formulation.

### 12.2 Depth sensitivity to disparity error

Differentiating Z = fB/d with respect to d:

|ΔZ| = (f·B / d²)·|Δd| = (Z² / (f·B))·|Δd|

Depth error grows **quadratically** with distance: at Z = 50 m with f = 700 px, B = 0.12 m, one pixel of disparity error produces ΔZ ≈ 50²/(84)·1 ≈ 30 m. This is why automotive stereo needs wide baselines and sub-pixel disparity accuracy — a quarter-pixel error still yields ~7 m uncertainty at 50 m. Conversely, at Z = 3 m the same setup gives ΔZ ≈ 0.11 m, explaining why consumer stereo phones target close-range portrait effects.

### 12.3 Disparity range and quantization

With minimum depth Z_min (near plane) and maximum Z_max (far plane), the disparity range is:

d_max = f·B / Z_min   (largest disparity, nearest object)
d_min = f·B / Z_max   (smallest disparity, farthest object)

A typical setup (f = 800 px, B = 0.1 m, Z_min = 0.4 m, Z_max = 40 m) requires disparities from 20 px down to 0.2 px — a 100:1 dynamic range. Most stereo pipelines compute integer disparities then refine sub-pixel via parabolic fitting of the cost curve around the minimum, or via learned soft-argmin regression over a cost volume.

## 13. Cost Volumes: Construction and Regularization

### 13.1 Building the cost volume

For each candidate disparity d ∈ [d_min, d_max], compute a per-pixel matching cost c(x, y, d). Common costs:

- **SAD** (sum of absolute differences): c = Σ|I_L(x+i, y+j) - I_R(x+i-d, y+j)| over a window (i,j) ∈ W.
- **SSD** (sum of squared differences): c = Σ(I_L - I_R)² — penalizes outliers more.
- **NCC** (normalized cross-correlation): c = 1 - NCC, invariant to local brightness/contrast changes — most robust classical cost.

After aggregation (box/bilateral/Gaussian filtering of the volume), the initial disparity is the argmin: d*(x,y) = argmin_d c(x,y,d). Left-right consistency checks and uniqueness constraints remove ~5–15% of ambiguous matches.

### 13.2 Semi-Global Matching details

SGM minimizes, along each of P = 8–16 scan directions r:

E(d) = Σ_p [ C(p, d_p) + Σ_{q∈N(p)} P₁·T(|d_p - d_q| ≤ 1) + P₂·T(|d_p - d_q| > 1) ]

where P₁ penalizes small disparity jumps (slanted surfaces) and P₂ large jumps (object boundaries), typically P₂ ≈ 2–5×P₁. Dynamic programming per direction is O(D·W·H); paths are summed and the minimum selects disparity. Pseudocode per direction:

```
for y in 0..H-1:
  for x in 0..W-1:            # scan order depends on direction r
    for d in 0..D-1:
      L(p,d) = C(p,d) + min(
        L(p-r, d),
        L(p-r, d-1) + P1,
        L(p-r, d+1) + P1,
        min_k L(p-r, k) + P2 )
```

### 13.3 Deep cost volumes

GC-Net/PSMNet construct a 4D volume C ∈ R^{H×W×D×F} where feature correlation C(x,y,d,f) replaces raw intensity costs; a 3D CNN then regularizes this volume (hourglass modules with encoder-decoder structure and residual connections). The final disparity is either winner-take-all or soft-argmin: d̂ = Σ_d d·softmax(-C_d/τ), giving sub-pixel estimates end-to-end. Modern variants (RAFT-Stereo) abandon explicit volumes for iterative GRU-based refinement seeded by a coarse correlation lookup.

## 14. Worked Example: End-to-End Stereo Pipeline

Consider two 640×480 rectified images from a calibrated rig: f = 700 px, B = 0.15 m, baseline horizontal.

1. **Calibration check**: verify rectification — for a test point, corresponding rows should differ by <0.5 px. Compute fundamental matrix residuals; if rectification homographies were computed offline, apply them once.
2. **Cost computation**: build a 192-disparity cost volume using NCC with 11×11 windows; aggregate with a 5×5×9 (x,y,d) box filter.
3. **Winner-take-all**: d*(x,y) = argmin_d c. Apply left-right consistency: keep pixel only if |d_L(x,y) - d_R(x - d_L, y)| < 1 px and uniqueness holds.
4. **Sub-pixel refinement**: fit parabola to c(d-1), c(d), c(d+1) → offset δ = 0.5(c_{d-1} - c_{d+1})/(c_{d-1} - 2c_d + c_{d+1}); final disparity = d* + δ.
5. **Triangulation**: Z(x,y) = f·B/d = 105/d meters. For d = 35 px → Z = 3.0 m; d = 3.5 px → Z = 30 m.
6. **Hole filling**: invalid pixels (textureless walls) inherit depth via weighted median or JBU using the RGB image as guide.
7. **Validation**: project depth back into 3D, render a point cloud, and check wall planarity — residual RMS should be <2 cm at 3 m for a good rig.

## 15. Monocular Depth: Training Objectives in Detail

### 15.1 Photometric reconstruction loss

Self-supervised monocular depth (Monodepth2) trains a depth network D(I) and pose network T(I_t, I_s) jointly. Given target frame I_t and source frame I_s, synthesize Î_t by warping:

Î_t = I_s ⟨ K⁻¹ d̂_t · K · p_t ⟩

where the transform combines predicted relative pose and depth. The loss combines:

- **Photometric**: L_photo = α·(1 - SSIM(Î_t, I_t)) + (1-α)·|Î_t - I_t|_1 — structural similarity plus L1, α ≈ 0.85.
- **Minimum reprojection**: across multiple source frames, take per-pixel min over sources before aggregation — handles occlusions.
- **Auto-masking**: ignore pixels where the model explains the target better than the source (static-camera identity mapping) — prevents depth collapse on stationary scenes.
- **Smoothness**: edge-aware depth smoothness penalizing gradients in low-image-gradient regions, so depth discontinuities align with image edges.

### 15.2 Scale recovery

Monocular depth is defined up to scale. Ways to get metric scale: (a) assume a known camera height above ground for driving scenes, (b) fuse with IMU/odometry scale, (c) use object-size priors (a car is ~4.5 m long), (d) supervised training on metric datasets. Metric3D-style approaches predict scale-aware depth by feeding camera intrinsics to the network.

## 16. Active Sensing Comparison Table

| Sensor | Depth type | Range | Accuracy | Density | Failure modes | Cost |
|--------|-----------|-------|----------|---------|---------------|------|
| Stereo camera | Passive, metric | 0.5–100 m | ~1–3% Z | Dense | Textureless, reflective, occlusions | Low |
| Monocular CNN | Passive, relative | Scene-scale | Learned prior | Dense | Dynamic scenes, unseen domains | Low |
| LiDAR (mechanical) | Active ToF, metric | 5–250 m | ~2 cm | Sparse (64–128 beams) | Fog, rain, dark absorbers | High |
| Structured light | Active triangulation | 0.3–5 m | ~mm at 2 m | Dense | Sunlight, glossy/black surfaces | Low |
| iToF camera | Active phase ToF | 0.1–10 m | ~1% Z | Dense | Multipath, flying pixels | Medium |
| Radar | Active RF | 1–300 m | Range ±cm, angle poor | Very sparse | Low resolution | Medium |

## 17. Failure-Mode Catalog and Mitigations

- **Textureless surfaces** (white walls, sky): matching ambiguity → deep priors or active sensing fallback; confidence maps flag unreliable regions.
- **Specular/reflective surfaces** (mirrors, glass, wet road): correspondence points at virtual image → detect via left-right inconsistency, polarisation or multi-view veto.
- **Repetitive patterns** (fences, tiles): periodic cost minima → uniqueness constraint + smoothness terms help; learned matchers disambiguate via context.
- **Occlusion boundaries**: disparity discontinuities violate smoothness → edge-aware terms, occlusion-aware losses.
- **Exposure differences** between cameras: brightness constancy violated → gain/bias compensation, NCC robustness, learned features.
- **Motion blur / rolling shutter**: scanline-time skew distorts epipolar geometry → global shutter preferred; learned models partially compensate.
- **Very large disparity** (objects closer than Z_min): out of search range → detect via optical flow magnitude or multi-scale matching.

## 18. Exercises

1. **Derivation**: Show that for a converging (non-parallel) stereo rig the disparity-depth relation becomes Z = f·B·cosθ / (d + corrections) and derive the effective baseline change with vergence angle. What happens to depth precision as cameras converge?
2. **Numerical**: A rig has f = 600 px, B = 0.2 m. Compute the disparity and depth error (1 px quantization) for objects at 1 m, 5 m, and 20 m. At what distance does depth error exceed 10% of Z?
3. **Design**: You must choose SGM parameters P1, P2 for an indoor robot navigating at 0.5–4 m with a 10 cm baseline and f = 500 px. Estimate the disparity range and propose P1/P2 values with justification.
4. **Conceptual**: Why does NCC outperform SAD on images with global illumination change? Under what conditions would SSD be preferable?
5. **Critical analysis**: A learned monocular depth model trained on KITTI is deployed on indoor scenes. List three specific failure modes you would expect and the mitigations (domain adaptation, scale priors, sensor fusion) for each.
6. **Implementation**: Write pseudocode for left-right consistency checking and sub-pixel parabolic refinement of a disparity map; specify the exact conditions under which a pixel is marked invalid.
7. **Compare**: Contrast the inductive biases of SGM (smoothness along scanlines) versus a 3D-CNN cost-volume regularizer (smoothness in 3D). When does each fail?

## 19. Further Reading

- Szeliski, *Computer Vision: Algorithms and Applications*, Ch. 11–12 (stereo, depth from focus/defocus).
- Hartley & Zisserman, *Multiple View Geometry in Computer Vision*, Ch. 9–12 (epipolar geometry, triangulation).
- Scharstein & Szeliski, "A Taxonomy and Evaluation of Dense Two-Frame Stereo Correspondence Algorithms" (CVIU 2002) — the canonical stereo benchmark paper.
- Godard et al., "Digging into Self-Supervised Monocular Depth Estimation" (ICCV 2019) — Monodepth2.
- Ranftl et al., "Towards Robust Monocular Depth Estimation" (TPAMI 2022) — MiDaS/DPT lineage.
- Lipson et al., "RAFT-Stereo" (3DV 2021); Yao et al., "FoundationStereo" (CVPR 2025).
- Khan et al., "A Survey on Deep Learning for Stereo Matching" and MVS literature for learned multi-view stereo.
- Hirschmüller, "Accurate and Efficient Stereo Processing by Semi-Global Matching and Mutual Information" (CVPR 2005).

## 20. Depth Sensor Fusion: A Practical Recipe

Production systems rarely rely on a single depth source. A common automotive stack fuses (a) dense stereo from cameras for close-range detail and texture-rich regions, (b) sparse LiDAR returns for long-range metric anchoring and all-weather robustness, (c) radar for velocity and fog penetration, and optionally (d) monocular depth priors for free-space estimation in LiDAR blind spots. Fusion is typically probabilistic: each sensor contributes a per-pixel depth hypothesis with a confidence/variance estimate, combined by weighted averaging in log-depth space or by a learned fusion network trained on multi-sensor ground truth. The key engineering insight is that sensor errors are highly structured — LiDAR is sparse but unbiased at long range, stereo is dense but quadratic in error growth, monocular is dense but scale-ambiguous — so optimal fusion weights depend on range, scene texture, and weather. Temporal filtering (e.g., exponential smoothing with motion compensation) further reduces noise but must be gated during ego-motion and dynamic-object boundaries to avoid ghosting artifacts in the fused depth stream.
