---
id: cv-08
title: "3D Reconstruction and Multi-View Geometry"
domain: computer_vision
subdomain: 3d_reconstruction
abstract: "3D reconstruction recovers 3D structure from 2D images — camera poses, scene geometry, depth maps. This treatise covers projective geometry fundamentals (camera models, epipolar geometry, essential matrices), structure from motion (SfM), multi-view stereo (MVS), depth estimation (stereo, monocular, learned), point cloud processing, mesh reconstruction, neural radiance fields (NeRF) and Gaussian splatting, and applications in AR/VR, robotics, and digital twins."
keywords: [3D reconstruction, structure from motion, multi-view stereo, depth estimation, NeRF, Gaussian splatting, camera pose estimation, point cloud, epipolar geometry, bundle adjustment]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Hartley & Zisserman Multiple View Geometry, Szeliski Computer Vision, Schonberger & Frahm 2016 COLMAP, Mildenhall et al. 2020 NeRF, Kerbl et al. 2023 Gaussian splatting]
evidence_class: widely_accepted_practice
related: [cv-01, cv-06, cv-09]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/08_3d_reconstruction.md
document_type: document
last_reviewed: 2026-11-25
---

# 3D Reconstruction and Multi-View Geometry

## 1. From 2D to 3D

Images are 2D projections of 3D scenes — depth lost. 3D reconstruction recovers scene geometry: camera poses (where each image was taken) + 3D structure (points, surfaces). Applications: autonomous driving (environment mapping), robotics (navigation), AR/VR (scene understanding), cultural heritage (digital preservation), film/VFX, medical imaging (CT/MRI reconstruction).

Core problem: **correspondence** — matching points across images enables triangulation; **ambiguity** — multiple 3D configurations project to same 2D images (need multiple views + priors).

## 2. Projective Geometry Foundations

### 2.1 Camera model and projection

Pinhole camera: 3D point (X,Y,Z) → image (x,y) via projection matrix P = K[R|t]. K = intrinsic (focal length, principal point), [R|t] = extrinsic (rotation, translation — camera pose).

### 2.2 Epipolar geometry

For two views of same scene:

- **Epipolar constraint**: corresponding points x₁, x₂ satisfy x₂ᵀ·F·x₁ = 0 where F = fundamental matrix.
- **Essential matrix** E: relates calibrated cameras — E = [t]×·R.
- **Triangulation**: given correspondences + camera poses, recover 3D point via linear triangulation.
- **Essential matrix estimation**: from ≥5 point correspondences — 5-point algorithm (Nistér), 8-point algorithm (linear).

Epipolar geometry constrains search: given point in image 1, corresponding point in image 2 lies on epipolar line — reduces matching from 2D to 1D.

### 2.3 Homography and planar scenes

If scene is planar or camera rotates about its center, homography H relates images: x₂ = H·x₁. Enables panorama stitching, planar surface measurement.

### 2.4 Bundle adjustment

Jointly optimize camera poses + 3D points to minimize reprojection error:

min Σ ||xᵢⱼ - Pⱼ·Xᵢ||²

Non-linear least squares — Levenberg-Marquardt or sparse methods (Schur complement). Critical final step in SfM — refines initial estimates.

## 3. Structure from Motion (SfM)

Reconstruct 3D structure + camera poses from unordered image collections:

### 3.1 Pipeline

1. **Feature detection + matching**: extract local features (SIFT, SuperPoint), match across images (ratio test, geometric verification).
2. **Image retrieval**: identify overlapping image pairs (visual words, CNN embeddings) — avoid exhaustive matching.
3. **Incremental reconstruction**: start with image pair → estimate essential matrix → triangulate initial points → register new images one at a time (PnP — Perspective-n-Point) → triangulate new points → local bundle adjustment.
4. **Global refinement**: full bundle adjustment over all images + points.

### 3.2 Tools and systems

- **COLMAP** (Schönberger & Frahm 2016): open-source SfM/MVS — state-of-art, widely used.
- **OpenMVG**: open-source alternative.
- **RealityCapture, Metashape**: commercial photogrammetry software.
- **Pix4D, DroneDeploy**: aerial photogrammetry.

### 3.3 Challenges

- **Scale ambiguity**: monocular SfM recovers structure up to scale — need known distance or sensor for metric scale.
- **Degenerate configurations**: planar scenes, forward motion — ambiguous.
- **Dynamic scenes**: moving objects violate static scene assumption.
- **Computational cost**: large image collections (thousands) — scalability challenges.

## 4. Multi-View Stereo (MVS)

Given camera poses + images, reconstruct dense 3D geometry:

### 4.1 Classical MVS

- **Plane sweep**: sweep virtual planes through scene, compute photo-consistency (variance of pixel colors across views) — depth where consistency maximized.
- **Patch match**: propagate depth estimates from neighboring pixels — efficient.
- **Cost volume**: build 3D cost volume (x,y,depth) from multi-view consistency — then optimize.

### 4.2 Deep learning MVS

- **MVSNet** (Yao et al. 2018): build cost volume → 3D CNN regularization → depth prediction. End-to-end learned MVS.
- **CasMVSNet, PatchmatchNet**: improvements — cascade cost volumes, learned patch match.
- **Learning-based stereo**: PSMNet, GANet for stereo depth.

## 5. Depth Estimation

Predict per-pixel depth from images:

### 5.1 Stereo depth

Two calibrated cameras (baseline known) → disparity (horizontal shift) → depth = f·B/d. Classical: block matching, semi-global matching (SGM). Learning: GC-Net, PSMNet, RAFT-Stereo, HITNet — state-of-art. Used in autonomous vehicles (stereo rigs).

### 5.2 Monocular depth

Single image → depth — ill-posed (scale ambiguity) but learnable via priors:

- **Supervised**: train on RGB-D datasets (NYU Depth, KITTI) — MiDaS, DPT, Depth Anything.
- **Self-supervised**: train on video sequences via photometric consistency — Monodepth, Monodepth2.
- **Foundation models**: Depth Anything V2, Metric3D — strong generalization, metric depth.

### 5.3 Active depth

- **LiDAR**: laser ranging — sparse but accurate depth; standard for autonomous vehicles.
- **Structured light**: project patterns, measure deformation — Kinect-style.
- **Time-of-flight**: measure light round-trip time — indirect ToF, solid-state LiDAR.

## 6. Point Cloud Processing

3D point clouds from LiDAR, SfM, RGB-D:

- **Representation**: unordered sets of 3D points — need permutation-invariant architectures (PointNet, PointNet++, DGCNN, Point Transformer).
- **Tasks**: classification, segmentation (semantic, instance), detection, registration (ICP — Iterative Closest Point).
- **Challenges**: sparsity, noise, occlusion, varying density.

## 7. Mesh and Surface Reconstruction

Convert point clouds/SfM points to surfaces:

- **Poisson reconstruction**: solve for indicator function → extract mesh via marching cubes — smooth surfaces.
- **Delaunay triangulation**: connect points into triangles — fast but noisy.
- **Neural surface reconstruction**: implicit representations (signed distance functions, occupancy networks).

## 8. Neural Radiance Fields and Gaussian Splatting

### 8.1 NeRF (Mildenhall et al. 2020)

Represent scene as neural network: input 3D position + viewing direction → output color + density. Train by differentiable volume rendering — minimize photometric error across views. Produces photorealistic novel view synthesis.

Advantages: high-quality rendering, handles complex geometry/appearance. Disadvantages: slow training (hours), slow rendering, per-scene optimization (no generalization).

### 8.2 3D Gaussian Splatting (Kerbl et al. 2023)

Represent scene as collection of 3D Gaussians (position, covariance, color, opacity). Rasterize via splatting — fast rendering (real-time), fast training (minutes). State-of-art for novel view synthesis ~2023-2024.

Applications: digital twins, AR/VR content, film VFX, virtual tourism.

## 9. Applications

- **Autonomous vehicles**: 3D environment mapping, obstacle detection — LiDAR + camera fusion.
- **Robotics**: navigation, manipulation — need real-time 3D understanding.
- **AR/VR**: scene understanding, occlusion, virtual object placement — needs accurate geometry.
- **Cultural heritage**: digitize artifacts, monuments — photogrammetry, laser scanning.
- **Medical imaging**: CT/MRI reconstruction — different modality but same geometric principles.
- **Film/VFX**: digital doubles, environment capture — NeRF/Gaussian splatting.
- **E-commerce**: 3D product models for AR try-on.

## 10. Open Problems

- **Dynamic scenes**: moving objects violate static assumption — dynamic NeRF, scene flow.
- **Scale**: city-scale reconstruction — scalability, memory.
- **Real-time**: SLAM needs real-time — efficient algorithms, learned components.
- **Uncertainty**: confidence in reconstruction — critical for safety-critical applications.
- **Generalization**: feed-forward models (DUSt3R, MASt3R) promising but less accurate than per-scene optimization.
- **Semantic understanding**: reconstruct not just geometry but meaning — 3D scene graphs, panoptic 3D.

## 11. Epipolar Geometry: The Constraint Between Views

### 11.1 The essential matrix

Given two calibrated cameras with relative pose (R, t), a 3D point X projects to x₁ in image 1 and x₂ in image 2. The points satisfy the **epipolar constraint**:

x₂ᵀ **E** x₁ = 0,   where **E** = [t]× **R**

**E** is the 3×3 essential matrix encoding the relative pose. Its seven degrees of freedom (5 for pose up to scale, since t is defined up to scale, plus nothing else — E has 5 effective DOF because of the scale ambiguity) can be recovered from ≥ 5 point correspondences via the five-point algorithm (Nistér) or eight correspondences via the eight-point algorithm (Hartley). The epipolar geometry reduces the correspondence search from 2-D to a 1-D line — the epipolar line in image 2 along which x₁'s match must lie. This is the foundation of efficient matching and outlier rejection.

### 11.2 Triangulation

Given calibrated cameras and a correspondence, the 3D point is recovered by intersecting the two rays. In homogeneous coordinates each camera gives two linear equations x × (P X) = 0; stacking four equations yields a 4×4 system solved via SVD (DLT triangulation). Noise means rays don't intersect exactly — the SVD solution finds the point minimizing algebraic error; optimal (MLE) triangulation minimizes reprojection error via nonlinear refinement.

### 11.3 The fundamental matrix (uncalibrated case)

When intrinsics are unknown, **F** = **K₂⁻ᵀ** **E** **K₁⁻¹** relates pixel coordinates directly: x₂ᵀ **F** x₁ = 0. F has rank 2 with equal singular values — constraints exploited in the seven/eight-point algorithms and in self-calibration (recovering K and poses jointly from F across many views, the classic "projective reconstruction then upgrade to metric" pipeline of Hartley).

## 12. Bundle Adjustment in Depth

Bundle adjustment (BA) is the joint nonlinear least-squares refinement at the heart of SfM:

minimize Σ_{i,j} ρ( || π(K_i, R_i, t_i, X_j) − x_{ij} ||² )

over all camera parameters {(K_i, R_i, t_i)} and all 3D points {X_j}, where ρ is a robust kernel (Huber) downweighting outliers. The name: it adjusts camera bundles and point bundles simultaneously. Problems are large (millions of residuals for city-scale reconstructions) and sparse — the normal equations have block-arrow structure exploited by Schur complement: eliminate points first (each point's 3×3 block is independent given cameras), solve the reduced camera system, back-substitute. Implementations (Ceres, g2o, GTSAM, Theia) achieve orders-of-magnitude speedups vs. dense solvers. BA is typically the most time-consuming stage of SfM — hours for large datasets — which is why incremental SfM (COLMAP) registers images progressively and global SfM (Theia, PixSfM's hybrid) trades some accuracy for speed.

## 13. Multi-View Stereo in Depth

MVS densifies the sparse SfM point cloud using known camera poses:

- **Patch-match MVS** (Barnes et al.; COLMAP's implementation): for each reference pixel, hypothesize a depth, project into neighbor views, photoconsistency-check (NCC over a window), propagate good depths to neighbors, iterate. GPU-parallel — processes millions of pixels in minutes.
- **Learning-based MVS** (MVSNet, CasMVSNet, PatchmatchNet): cost volumes over depth hypotheses + 3D CNNs regularize matches — better on textureless/reflective surfaces where photoconsistency alone fails.
- **Depth-map fusion**: per-view depth maps are fused into a global point cloud or TSDF volume (truncated signed distance function) — each voxel stores weighted average of signed distances to observed surfaces; marching cubes extracts the mesh. TSDF fusion (KinectFusion) is the standard real-time reconstruction pipeline.

## 14. Neural Rendering and Novel View Synthesis

### 14.1 NeRF formulation

A NeRF represents a scene as a continuous function f_θ: (x, d) → (c, σ) mapping 3D position and viewing direction to color and volume density, implemented as an MLP. Rendering = volume rendering: cast rays, sample points along each ray, accumulate color via alpha compositing:

C(r) = Σ_i T_i α_i c_i,  T_i = exp(−Σ_{j<i} σ_j δ_j),  α_i = 1 − exp(−σ_i δ_i)

Positional encoding (Fourier features of coordinates) enables the MLP to represent high-frequency detail. Per-scene optimization takes hours; novel views are photorealistic but rendering is slow (~seconds/frame).

### 14.2 Gaussian splatting

3D Gaussian Splatting represents the scene as ~1–5M anisotropic 3D Gaussians (position μ, covariance Σ, spherical-harmonic color, opacity). Rasterization projects Gaussians to screen space and alpha-blends sorted by depth — differentiable, enabling gradient-based optimization of all parameters from posed images. Training takes minutes (vs. NeRF's hours) and rendering is real-time (>100 fps). This made NeRF-quality novel view synthesis practical for AR/VR and real-time applications (2023–2024).

### 14.3 Feed-forward reconstruction

DUSt3R and MASt3R (Wang et al. 2023–2024) train transformers to predict dense pointmaps directly from image pairs — bypassing explicit feature matching, pose estimation, and BA entirely. Given two images, the network outputs per-pixel 3D coordinates in a shared frame. They achieve competitive reconstruction on unseen scenes without per-scene optimization, though still below carefully tuned COLMAP pipelines on metric accuracy. This represents a paradigm shift: learning-based SfM replacing the classical geometric pipeline.

## 15. SLAM: Reconstruction in Real Time

Simultaneous Localization and Mapping runs the reconstruction pipeline online: track features → estimate motion → update map → loop-close when revisiting places → optimize the whole trajectory. ORB-SLAM3 (Mur-Artal & Tardós 2021) is the reference monocular/stereo/RGB-D SLAM system, achieving state-of-art accuracy on EuRoC, TUM, KITTI. Direct methods (LSD-SLAM, DSO) skip features entirely, minimizing photometric error over all pixels — dense but sensitive to lighting. Learned SLAM (DROID-SLAM, DPV-SLAM, MASt3R-SLAM) uses learned correspondence networks inside the SLAM loop — better in textureless/low-light conditions but heavier compute.

## 16. Worked Example: DLT Triangulation

Given camera matrices P₁, P₂ and correspondences x₁ = (u₁, v₁, 1), x₂ = (u₂, v₂, 1), build the 4×4 system:

```
[u1*p13 - p11,  v1*p13 - p12,  1*p13 - p13]   # row from camera 1, eq for x-coord... 
```

More precisely each correspondence yields two rows:

```
u_i * P_i[2] - P_i[0]  and  v_i * P_i[2] - P_i[1]
```

Stacking both cameras' rows gives A (4×4); solve AX = 0 via SVD — the solution is the right singular vector with smallest singular value, giving X up to scale; dehomogenize by dividing by the last coordinate.

## 17. Exercises and Further Reading

**Exercises.**

1. Given E = [t]×R with t = (1, 0, 0)ᵀ and R = I, compute E explicitly and find the epipolar line in image 2 for x₁ = (100, 200, 1).
2. Explain why the essential matrix has 5 degrees of freedom despite having 9 entries.
3. Implement the eight-point algorithm: normalize correspondences (Hartley normalization), build the constraint matrix, solve via SVD, enforce rank-2 constraint on F.
4. For a TSDF volume of resolution 512³ storing float + weight, compute the memory footprint and explain why voxel hashing (only store near-surface voxels) is essential for large scenes.
5. Compare NeRF and Gaussian splatting on: training time, rendering speed, memory, editability, and view-dependent effects.
6. A DUSt3R pointmap prediction has scale ambiguity — how would you align two independently reconstructed scenes?

**Further reading.**

- Hartley & Zisserman, *Multiple View Geometry in Computer Vision* — the definitive reference.
- Szeliski, *Computer Vision: Algorithms and Applications* — ch. on reconstruction, SfM, SLAM.
- Schonberger & Frahm, "Structure-from-motion revisited" (CVPR 2016) — COLMAP.
- Mildenhall et al., "NeRF" (ECCV 2020); Kerbl et al., "3D Gaussian Splatting" (SIGGRAPH 2023).
- Wang et al., "DUSt3R" (CVPR 2024) and "MASt3R" (2024) — feed-forward reconstruction.
- Mur-Artal & Tardós, "ORB-SLAM3" (IEEE T-RO 2021); Teed & Deng, "DROID-SLAM" (NeurIPS 2021).
- Engel et al., "Direct sparse odometry" (IEEE T-RO 2018) — DSO.
- Barnes et al., "PatchMatch" (SIGGRAPH 2009) and its MVS adaptation.
- Snavely, Seitz & Szeliski, "Photo Tourism" (SIGGRAPH 2006) — large-scale SfM.

## 18. Additional Depth: Calibration, Dynamic Scenes, and Evaluation

### 18.1 Camera calibration pipeline

Full calibration recovers intrinsics (focal length, principal point, distortion) and extrinsics (pose per image):

1. **Checkerboard/calibration target**: detect corner correspondences between 3-D target points and 2-D image points.
2. **Intrinsics**: solve for K and distortion via nonlinear least squares (OpenCV `calibrateCamera`, Kalibr for multi-camera rigs).
3. **Extrinsics per image**: PnP (perspective-n-point) — given K and ≥ 4 2-D–3-D correspondences, solve for R, t via EPnP or iterative refinement.
4. **Multi-camera rigs**: hand-eye calibration (AX = XB) for camera-IMU or camera-camera extrinsics.

Modern self-calibration skips targets: SfM from unordered images recovers K up to focal-length ambiguity, refined by EXIF metadata and vanishing-point constraints.

### 18.2 Dynamic scene reconstruction

Static SfM assumes a rigid scene — moving objects violate it and corrupt camera estimates. Handling:

- **Detection + masking**: segment dynamic objects (people, cars) and exclude them from static reconstruction — standard in COLMAP pipelines for crowd scenes.
- **Dynamic NeRF**: time-conditioned radiance fields (D-NeRF, HyperNeRF, TiNeuVox) model deformable scenes; canonical-space deformation fields handle non-rigid motion.
- **4-D Gaussian splatting**: temporal Gaussians or deformation fields extend splatting to dynamic scenes — emerging 2024–2025 work.
- **Scene flow + reconstruction**: jointly estimate 3-D structure and motion — the hardest formulation, active research area.

### 18.3 Evaluation metrics for reconstruction

- **Pose accuracy**: ATE (absolute trajectory error) and RPE (relative pose error) on EuRoC/TUM/KITTI — standard for SLAM.
- **Depth accuracy**: Abs Rel, Sq Rel, RMSE, δ-thresholds on NYU/KITTI/ETH3D.
- **Reconstruction completeness**: accuracy (mean distance from reconstructed points to GT surface) and completeness (GT to reconstruction) — the standard pair for surface reconstruction evaluation.
- **Novel view synthesis**: PSNR, SSIM, LPIPS on held-out views for NeRF/Gaussian splatting.
- **Novel view consistency**: multi-view consistency metrics for feed-forward methods.

### 18.4 Scale and efficiency

- **Large-scale SfM**: millions of images (city-scale, internet photo-tours) require distributed SfM (Theia's global SfM, parallel incremental pipelines) — hours to days of compute.
- **Real-time constraints**: SLAM must run at camera frame rate (30–60 Hz) on embedded hardware — motivates sparse methods, learned correspondence, and GPU acceleration.
- **Memory**: dense point clouds and TSDF volumes scale cubically with resolution — voxel hashing, octrees, and surfel representations bound memory for large scenes.
- **Compression**: mesh simplification (quadric error metrics), point cloud compression ( Draco, Google's ML-based codecs), and neural compression of radiance fields reduce storage for AR/VR delivery.

### 18.5 Semantic 3-D: beyond geometry

Modern pipelines fuse geometry with semantics: panoptic 3-D segmentation (assign class+instance to points/voxels), 3-D scene graphs (objects + relationships in 3-D — "chair next to table"), and embodied AI (reconstruction for robot manipulation — grasping requires metric 3-D understanding). The convergence of reconstruction and understanding is the frontier: not just "what does the scene look like" but "what can I do in it."

## 19. Additional Worked Examples and Pseudocode

### 19.1 Worked example: essential matrix constraint

For calibrated cameras with relative rotation R = I (pure translation) and t = (1, 0, 0)ᵀ:

[t]× = [[0, 0, 0], [0, 0, −1], [0, 1, 0]]
E = [t]× R = [[0, 0, 0], [0, 0, −1], [0, 1, 0]]

Epipolar constraint for x₁ = (100, 200, 1): x₂ᵀ E x₁ = 0 gives the epipolar line in image 2 — all candidate matches lie on a specific line, reducing search from 2-D to 1-D.

### 19.2 Pseudocode: incremental SfM pipeline (COLMAP-style)

```
# 1. Feature detection + matching across image pairs
# 2. Verify matches with fundamental matrix (RANSAC)
# 3. Find initial image pair with many matches → estimate E → recover R,t
# 4. Triangulate initial points → initial reconstruction
# 5. Register next image: PnP for pose → triangulate new points
# 6. Repeat until all registered
# 7. Bundle adjustment over all cameras + points
# 8. Dense MVS for each image → fuse depth maps → mesh
```

### 19.3 Worked example: reprojection error

Camera P projects 3-D point X = (1, 2, 5) to pixel (640, 480). Observed pixel = (645, 478). Reprojection error = √((640−645)² + (480−478)²) = √29 ≈ 5.4 px — large for a calibrated camera, indicating either noisy observation, pose error, or dynamic scene. BA minimizes the sum of squared reprojection errors across all observations.

### 19.4 NeRF volume rendering walkthrough

For a ray with 8 sample points at depths t_i, densities σ_i, colors c_i:

```
T_1 = 1
for i = 1..8:
    α_i = 1 - exp(-σ_i * δ_i)       # δ_i = t_{i+1} - t_i
    C += T_i * α_i * c_i            # accumulate color
    T_{i+1} = T_i * (1 - α_i)       # transmittance *= survival prob
return C
```

Opaque surfaces (high σ) stop accumulation quickly — early samples dominate color; transparent regions let rays penetrate deeper.

### 19.5 Gaussian splatting rasterization intuition

Each 3-D Gaussian projects to a 2-D ellipse on screen; sorted back-to-front, alpha-blended: C = Σ_i T_i α_i c_i where T_i = Π_{j<i}(1−α_j). Fast because it's just splatting + blending — no ray marching. Differentiable w.r.t. all parameters → gradient descent optimizes positions, covariances, colors, opacities directly from images.

## 20. Summary

3D reconstruction recovers scene geometry from images: SfM estimates camera poses + sparse points, MVS adds dense geometry, depth estimation provides per-pixel depth, and neural methods (NeRF, Gaussian splatting) enable photorealistic novel view synthesis. Applications span autonomous vehicles, robotics, AR/VR, and digital preservation. Open challenges include dynamic scenes, scale, real-time performance, and bridging geometry with semantic understanding.
