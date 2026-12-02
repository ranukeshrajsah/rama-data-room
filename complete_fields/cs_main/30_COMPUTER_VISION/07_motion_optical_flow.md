---
id: cv-07
title: "Motion Estimation and Optical Flow"
domain: computer_vision
subdomain: motion_optical_flow
abstract: "Optical flow estimates per-pixel motion between consecutive frames — the 2D projection of 3D scene motion. This treatise covers the aperture problem, classical methods (Lucas-Kanade, Horn-Schunck, coarse-to-fine pyramids), deep learning approaches (FlowNet, PWC-Net, RAFT), evaluation metrics (EPE, F1), applications in video compression, action recognition, autonomous driving, and video stabilization, and extensions to scene flow and event cameras."
keywords: [optical flow, motion estimation, Lucas-Kanade, Horn-Schunck, RAFT, FlowNet, aperture problem, scene flow, video compression, motion vectors]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Lucas & Kanade 1981, Horn & Schunck 1981, Dosovitskiy et al. 2015 FlowNet, Teed & Deng 2020 RAFT, Sun et al. 2018 PWC-Net, Barron et al. 1994 optical flow survey]
evidence_class: widely_accepted_practice
related: [cv-01, cv-08, cv-14]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/07_motion_optical_flow.md
document_type: document
last_reviewed: 2026-11-25
---

# Motion Estimation and Optical Flow







## 1. What Is Optical Flow?

Optical flow estimates the apparent motion of pixels between consecutive video frames — a dense 2D vector field (u,v) per pixel representing displacement. It is the 2D projection of 3D scene motion onto the image plane, conflating camera motion (egomotion) and object motion. Applications: video compression (motion compensation), action recognition, autonomous driving (moving object detection), video stabilization, frame interpolation, 3D reconstruction.

## 2. The Fundamental Problem: The Aperture Problem

A single image patch constrains motion only along the gradient direction — motion perpendicular to edges is unobservable (aperture problem). 'Aperture' metaphor: looking through a small window at a moving edge, you can only see motion along the edge normal; parallel motion is invisible. Resolving requires additional assumptions: smoothness (neighboring pixels move similarly), brightness constancy (pixel intensity preserved over time), and global consistency.

### 2.1 Brightness constancy assumption

I(x,y,t) = I(x+u, y+v, t+1) — a pixel's intensity stays constant as it moves. Leads to optical flow constraint equation:

Ix·u + Iy·v = -It

One equation, two unknowns (u,v) per pixel — underdetermined. Additional constraints needed.

### 2.2 Smoothness assumption

Neighboring pixels have similar motion — regularizes the underdetermined system. Global methods enforce smoothness across image; local methods assume constant flow in small windows.

## 3. Classical Methods

### 3.1 Lucas-Kanade (local method)

Lucas & Kanade (1981): assume constant flow in small window → solve least-squares system:

[A]ᵀ[A]·[u,v]ᵀ = -[A]ᵀ[b]

where A = image gradients, b = temporal derivatives. Fast, works well on textured regions, but fails on aperture regions (uniform areas — singular matrix). Extensions: pyramidal coarse-to-fine handles large displacements.

### 3.2 Horn-Schunck (global method)

Horn & Schunck (1981): minimize global energy:

E = Σ(Ix·u + Iy·v + It)² + λΣ(|∇u|² + |∇v|²)

Data term (brightness constancy) + smoothness term (penalize flow gradients). Solved iteratively via Euler-Lagrange equations. Handles aperture problem via smoothness but blurs motion boundaries, slow convergence.

### 3.3 Other classical methods

- **Block matching**: divide image into blocks, search for best match in next frame within search window — used in video compression (MPEG motion estimation).
- **Phase correlation**: Fourier-domain method — robust to illumination changes, efficient for global motion.
- **Bayesian methods**: probabilistic formulation with priors on motion.
- **Coarse-to-fine pyramids**: build image pyramid, estimate flow coarse→fine — handles large displacements.

Classical methods: interpretable, no training data needed, but struggle with large motion, occlusions, and complex scenes.

## 4. Deep Learning Approaches

### 4.1 FlowNet (Dosovitskiy et al. 2015)

First CNN for optical flow: encoder-decoder architecture, trained on synthetic data (FlyingChairs dataset — rendered chairs). Two variants: FlowNetS (simple, stacked features) and FlowNetC (correlation layer for matching). End-to-end learned flow — beat classical methods.

Key insight: synthetic data (rendered scenes with ground truth flow) enables training; correlation layers capture feature matching.

### 4.2 Subsequent architectures

- **SPyNet**: spatial pyramid network — coarse-to-fine with learned warping.
- **PWC-Net** (Sun et al. 2018): pyramid + warping + cost volume — efficient, accurate.
- **LiteFlowNet**: lightweight variant for real-time.
- **IRR-PWC**: iterative refinement.

### 4.3 RAFT (Recurrent All-Pairs Field Transforms)

Teed & Deng (2020): state-of-art ~2020-2023.

Architecture: extract features → build 4D correlation volume (all-pairs) → GRU-based recurrent refinement. Key innovations:

- **All-pairs correlation**: compute similarity between all pixel pairs — captures long-range correspondences.
- **Recurrent refinement**: iterative GRU updates flow estimate — coarse-to-fine without explicit pyramid.
- **Lookup operator**: sample correlation volume at current flow estimate — differentiable.

RAFT: simple, accurate, generalizes well. Variants: RAFT-Stereo (depth), RAFT-3D (scene flow), robust to real-world data.

### 4.4 Transformer-based flow

- **FlowFormer, GMA** (Global Motion Aggregation): attention captures global motion patterns.
- **GMFlow, FlowFormer++**: transformer architectures for optical flow.
- **CRAFT**: cascade architecture.

### 4.5 Self-supervised flow

- **UnFlow, ARFlow, SMURF**: train without ground truth — photometric loss (reconstruction), smoothness, occlusion handling. Enables training on real videos.
- **RIFE, IFRNet**: frame interpolation methods that implicitly learn flow.

## 5. Evaluation

- **Endpoint Error (EPE)**: average Euclidean distance between predicted and ground truth flow vectors — standard metric (pixels).
- **F1 score**: percentage of pixels with EPE < threshold (e.g., 3px) — used for KITTI benchmark.
- **KITTI**: standard benchmark — real-world driving scenes, sparse ground truth (LiDAR).
- **Sintel**: synthetic benchmark — animated scenes with ground truth.
- **Middlebury**: classic benchmark — small set, high quality.

State-of-art: EPE ~1-2px on Sintel, ~5% F1 outliers on KITTI.

## 6. Extensions and Variants

### 6.1 Scene flow

3D motion field — combine optical flow (2D) + depth to estimate 3D motion. Used in autonomous driving, robotics. Methods: FlowNet3D, PointPWC-Net (point clouds), RAFT-3D.

### 6.2 Event camera flow

Event cameras output asynchronous brightness changes — high temporal resolution, low latency. Event-based optical flow methods exploit this for fast motion.

### 6.3 Multi-frame flow

Estimate flow over multiple frames (not just consecutive) — handles occlusions, larger displacements. Video interpolation methods implicitly do this.

## 7. Applications

- **Video compression**: motion compensation — predict current frame from previous using flow; encode residual only. MPEG standards use block-based flow.
- **Video stabilization**: estimate camera motion → smooth trajectory → warp frames to stabilize.
- **Action recognition**: motion patterns distinguish actions — flow as input feature.
- **Autonomous driving**: detect moving objects (pedestrians, vehicles), estimate their motion for prediction.
- **Frame interpolation**: generate intermediate frames for slow-motion, 24→60fps conversion.
- **3D reconstruction**: flow + structure-from-motion for dynamic scenes.
- **Augmented reality**: motion tracking for overlay alignment.

## 8. Open Problems

- **Occlusions**: pixels disappearing/reappearing — flow undefined; need occlusion reasoning.
- **Large displacements**: fast motion exceeds search range — pyramid/coarse-to-fine helps but limits remain.
- **Real-time**: high-resolution flow on edge devices — efficient architectures (PWC-Net, LiteFlowNet).
- **Generalization**: synthetic training → real world gap; domain adaptation needed.
- **Fine structures**: thin objects, motion boundaries — blur artifacts.
- **Uncertainty**: confidence estimation for flow — critical for downstream tasks.

## 10. Formal Problem Statement

### 10.1 The brightness constancy assumption

Optical flow seeks a dense displacement field **u**(x) = (u, v) such that a pixel's intensity is preserved under motion:

I(x, t) = I(x + **u**(x), t + 1)

Linearizing via Taylor expansion (valid for small motion) gives the **optical flow constraint**:

I_x u + I_y v + I_t = 0

One equation, two unknowns per pixel — the algebraic source of the **aperture problem**: along an edge, only the motion component perpendicular to the edge is observable; the tangential component is unconstrained by local data. A straight road edge moving diagonally appears to slide only perpendicular to itself.

### 10.2 Variational formulation

Horn & Schunck (1981) resolve the aperture problem with a global smoothness prior. Minimize the energy

E(**u**) = Σ_x [(I_x u + I_y v + I_t)² + α(||∇u||² + ||∇v||²)]

The data term enforces brightness constancy; the smoothness term propagates constraints from textured regions into ambiguous ones. The Euler–Lagrange equations yield a linear system solvable by iterative relaxation (or in closed form via Fourier methods). α controls the smoothness–data trade-off: large α gives fluid-like over-smoothing (flow bleeds across motion boundaries); small α preserves boundaries but leaves aperture ambiguity unresolved.

### 10.3 Coarse-to-fine warping

Large motions violate the small-motion Taylor assumption. The standard fix is a **Gaussian pyramid**: build L levels by blur+decimate, estimate flow at the coarsest level (motion appears small relative to pixels), upsample and warp the finer level, refine. This handles displacements of hundreds of pixels while keeping each linearization valid. Total complexity is O(N) per level; typical pyramids use 4–7 levels.

## 11. Lucas–Kanade in Detail

Lucas & Kanade (1981) make flow estimation **local** rather than global: assume **u** is constant over a window W around pixel p. Then

[Σ I_x², Σ I_x I_y; Σ I_x I_y, Σ I_y²] [u; v] = −[Σ I_x I_t; Σ I_y I_t]

The 2×2 system is solvable iff the structure tensor is invertible — i.e., the window contains texture in two directions (again the corner criterion). LK tracks corners/texture patches, not dense flow. Extensions: pyramidal LK for large motion, iterative reweighting (robust kernels) for occlusion, and the inverse-compositional formulation (Baker & Matthews) for efficient template tracking — the basis of many real-time trackers.

## 12. Deep Optical Flow Architectures

### 12.1 FlowNet and the correlation layer

FlowNet (Dosovitskiy et al. 2015) was the first end-to-end CNN flow estimator: two-stream encoder for image pair I₁, I₂, a **correlation layer** computing a cost volume over displacement hypotheses, and a decoder producing dense flow. Trained on synthetic FlyingChairs data. FlowNet 2.0 stacked networks and added fine-tuning on real data (Sintel, KITTI).

### 12.2 PWC-Net: pyramid + warping + cost volume

PWC-Net (Sun et al. 2018) introduced the modern template: feature pyramid at multiple scales; at each level, warp features of I₂ by current flow estimate, build a local cost volume over a small displacement range, refine flow with a small CNN; upsample to next finer level. Efficient (real-time on GPU), accurate, and the ancestor of most subsequent designs.

### 12.3 RAFT: recurrent all-pairs field transforms

RAFT (Teed & Deng 2020) is the current paradigm: extract features once, build a **4D all-pairs correlation volume** between every pixel pair (coarse stride for memory), then a GRU-based recurrent unit iteratively refines the flow field — each iteration looks up correlations at the current estimate's neighborhood. No cost-volume pyramid, no warping; 12–32 iterations trade compute for accuracy. RAFT-Stereo adapts the same machinery to depth. Subsequent work (GMFlow, FlowFormer, SEA-RAFT) improves accuracy/efficiency; foundation models like SEA-RAFT and learned matchers (DKM, RoMa) push toward general correspondence.

## 13. Evaluation Metrics

- **EPE (End-Point Error)**: mean Euclidean distance between predicted and GT flow vectors, in pixels. Standard on MPI-Sintel, KITTI.
- **F1/all-pixel accuracy**: fraction of pixels with EPE < threshold (3 px KITTI, 1 px Sintel) and outlier rate (>3 px or >5% of GT magnitude).
- **Sintel final pass** includes motion blur, atmospheric effects, and large displacements — much harder than clean pass.
- **KITTI** is driving data with sparse LiDAR GT — evaluation on valid pixels only.

## 14. Worked Example: Horn–Schunck Update

The discrete HS iteration for pixel (i,j):

```
u_{ij}^{new} = ū_{ij} - Ix_ij * (Ix_ij*ū + Iy_ij*v̄ + It_ij) / (α² + Ix² + Iy²)
v_{ij}^{new} = v̄_{ij} - Iy_ij * (Ix_ij*ū + Iy_ij*v̄ + It_ij) / (α² + Ix² + Iy²)
```

where ū, v̄ are local averages of the current flow (the smoothness term), α is the regularization weight. Intuition: the data term pulls flow toward satisfying brightness constancy; the averaging term pulls it toward neighbors. Iterate ~100–500 times or until convergence. This is Jacobi-style relaxation of the Euler–Lagrange equations.

## 15. Applications Deep Dive

- **Video compression**: block-matching motion estimation (MPEG's 16×16 blocks) is a coarse, block-level optical flow; modern codecs (VVC) use fractional-pel, sub-block motion and optical-flow-based prediction modes.
- **Frame interpolation**: intermediate frame = warp I₁ forward by 0.5·flow and I₂ backward by 0.5·flow, blend — the basis of slow-motion and refresh-rate conversion.
- **Autonomous driving**: flow magnitude flags moving objects (ego-motion is smooth/global; independent motion is local) — used in motion segmentation and occupancy forecasting.
- **Action recognition**: stack flow fields as input channels to 3D CNNs or transformers — motion is often more discriminative than appearance (a "running" clip is defined by motion, not the runner's clothes).
- **Video stabilization**: estimate dominant (camera) motion via robust flow aggregation (e.g., median or RANSAC over flow vectors), smooth the camera path, warp frames to it.

## 16. Exercises and Further Reading

**Exercises.**

1. Derive the optical flow constraint from brightness constancy via first-order Taylor expansion. What happens at image locations where I_x = I_y = 0?
2. For a vertical edge (I_x large, I_y = 0) translating diagonally, what flow does HS recover vs. LK? Explain via the aperture problem.
3. Implement a 3-level Gaussian pyramid LK tracker for a small image patch and measure how many pixels of displacement it can handle per level.
4. Compare cost-volume sizes: PWC-Net's local volume (search range r at each level) vs. RAFT's all-pairs volume — memory implications at 1 MP resolution.
5. Design an experiment measuring flow accuracy degradation under motion blur — which Sintel pass isolates this?
6. Why does brightness constancy fail for specular surfaces and flickering lights? Propose a robustified constancy term.

**Further reading.**

- Horn & Schunck, "Determining optical flow" (Artificial Intelligence 1981).
- Lucas & Kanade, "An iterative image registration technique" (IJCAI 1981).
- Baker & Matthews, "Lucas–Kanade 20 years on" (IJCV 2004) — modern LK survey.
- Dosovitskiy et al., "FlowNet" (ICCV 2015); Sun et al., "PWC-Net" (CVPR 2018).
- Teed & Deng, "RAFT" (ECCV 2020); "RAFT-Stereo" (3DV 2021).
- Sun et al., "SoftFlow" / "SelFlow" — uncertainty-aware flow.
- Baker et al., "A database and evaluation methodology for optical flow" (IJCV 2011) — MPI-Sintel.
- Menze & Geiger, "Object scene flow" (CVPR 2015) — KITTI flow.
- Scharstein et al., "High-quality stereo vision" — related correspondence benchmarks.

## 17. Additional Depth: Scene Flow, Uncertainty, and Alternatives

### 17.1 Scene flow: flow in 3-D

Optical flow is the 2-D projection of 3-D motion. **Scene flow** estimates per-pixel 3-D motion (u, v, w) — combining optical flow with depth to recover full 3-D displacement. Given depth D and camera intrinsics K, the 3-D point at pixel (x, y) is X = D·K⁻¹[x, y, 1]; scene flow extends this to per-pixel 3-D vectors. Scene flow methods (Joint Fusion, HintonFlow, RGB-D scene flow networks) fuse RGB + depth; monocular scene flow (5D correlation approaches) is harder due to scale ambiguity. Applications: dynamic scene reconstruction, autonomous driving occupancy prediction.

### 17.2 Uncertainty estimation

Flow predictions without confidence are dangerous downstream: a confidently wrong flow vector corrupts frame interpolation, stabilization, and motion segmentation. Uncertainty-aware methods predict per-pixel variance alongside flow (probabilistic flow — FlowNetH, PWC-Net+conf, RAFT's implicit confidence via correlation magnitude). Evaluation: uncertainty should correlate with actual EPE — well-calibrated uncertainty enables downstream systems to weight or reject unreliable flow.

### 17.3 Alternatives to dense flow

- **Block matching**: the classical MPEG approach — match 16×16 blocks to a search window in the previous frame; fast but blocky and fails on non-rigid motion.
- **Feature-point tracking**: track sparse keypoints (LK, KLT) — fast, robust, but sparse.
- **Event cameras**: asynchronous brightness-change events enable microsecond-latency flow for very fast motion — EV-FlowNet, MultiCM methods.
- **Learned motion representations**: instead of per-pixel flow, predict object-level motion (center + velocity) — sufficient for many tracking/planning tasks and more robust to occlusion.

### 17.4 Flow for video generation and editing

Modern video diffusion models use optical flow for motion guidance and temporal consistency; flow-based frame interpolation (FILM, RIFE, IFRNet) synthesizes intermediate frames for slow-motion; flow-warped error feedback reduces flicker in video enhancement. Flow is also used to propagate segmentation masks across frames (video object segmentation) and to warp reference frames in video super-resolution.

### 17.5 Biological inspiration

The mammalian visual system computes motion via Reichardt detectors (fly) and MT/V5 area neurons (primates) — direction-selective cells responding to spatiotemporal edges. These are the biological analog of correlation-based flow estimation; understanding them informs neuromorphic and event-camera approaches to motion.

## 18. Additional Worked Examples and Pseudocode

### 18.1 Worked example: Lucas–Kanade window solve

Window with gradients (I_x, I_y) and temporal differences I_t at 4 pixels:

```
I_x = [1, 0.5, -0.2, 0.3],  I_y = [0.1, 0.8, 0.4, -0.1],  I_t = [-2, -1.5, -0.5, -1]
A = [[ΣIx², ΣIxIy],[ΣIxIy, ΣIy²]] = [[1.38, 0.47],[0.47, 0.82]]
b = -[ΣIxIt, ΣIyIt] = [2.15, 1.43]
u = A⁻¹ b ≈ (1.32, 1.11) px/frame
```

Determinant check: det(A) = 1.38×0.82 − 0.47² ≈ 0.90 > 0 → solvable (texture in both directions).

### 18.2 Pseudocode: coarse-to-fine pyramid flow

```
# Build Gaussian pyramid: I1_pyr[l], I2_pyr[l] for l = 0..L-1
flow = zeros(H_coarse, W_coarse, 2)
for level from coarsest to finest:
    # upsample flow to current level resolution
    flow = upsample(flow) * 2   # scale displacement
    # warp I2 by current flow estimate
    I2_warped = warp(I2_pyr[level], flow)
    # estimate residual flow at this level (HS or LK iterations)
    residual = estimate_flow(I1_pyr[level], I2_warped)
    flow = flow + residual
return flow
```

### 18.3 Worked example: EPE computation

GT flow at pixel = (3.2, −1.5), predicted = (2.8, −1.0):
EPE = √((3.2−2.8)² + (−1.5+1.0)²) = √(0.16 + 0.25) = √0.41 ≈ 0.64 px — below the 1 px Sintel threshold → counted correct.

### 18.4 Why occlusions break flow

A pixel visible in frame t may be occluded in t+1 — no correspondence exists, so brightness constancy has no solution. The data term produces garbage or the smoothness term fills in a plausible-but-wrong value. Occlusion handling: forward-backward consistency check (flow(x→y) then flow(y→x) should return to start — inconsistency flags occlusion), or learned occlusion masks (SelFlow, OccAwareFlow).

### 18.5 Motion boundary preservation

Standard HS smoothness blurs flow across object boundaries — a moving car and static background get averaged flow at the boundary. Edge-aware smoothness (weight smoothness term by image gradient — flow can change where intensity changes) preserves motion boundaries; learned methods (RAFT, PWC-Net) learn boundary-aware refinement implicitly.

## 19. Summary

Optical flow estimates per-pixel motion between frames — solving the aperture problem via brightness constancy and smoothness. Classical methods (Lucas-Kanade, Horn-Schunck) gave way to deep learning: FlowNet pioneered CNN-based flow, RAFT achieved state-of-art with recurrent refinement. Applications span video compression, stabilization, action recognition, and autonomous driving. Open challenges include occlusions, large motion, real-time efficiency, and robust generalization.
