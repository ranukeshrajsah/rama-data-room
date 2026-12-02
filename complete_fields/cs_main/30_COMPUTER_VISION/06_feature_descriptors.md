---
id: cv-06
title: "Feature Descriptors and Local Features in Computer Vision"
domain: computer_vision
subdomain: features
abstract: "Local feature descriptors capture distinctive image regions for matching, recognition, and reconstruction — corners, blobs, and learned features. This treatise covers classical descriptors (SIFT, SURF, ORB, HOG), their properties (scale/rotation invariance), feature detection (Harris corners, FAST, blob detection), matching strategies, the transition to learned features (SuperPoint, HardNet, LoFTR), and applications in image stitching, SLAM, object recognition, and 3D reconstruction."
keywords: [feature descriptors, SIFT, ORB, Harris corners, feature matching, SuperPoint, LoFTR, local features, keypoint detection, image matching]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Lowe 2004 SIFT, Rublee et al. 2011 ORB, Bay et al. 2006 SURF, Harris & Stephens 1988, DeTone et al. 2018 SuperPoint, Sun et al. 2021 LoFTR, Lowe 1987]
evidence_class: widely_accepted_practice
related: [cv-01, cv-08, cv-11]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/06_feature_descriptors.md
document_type: document
last_reviewed: 2026-11-25
---

# Feature Descriptors and Local Features in Computer Vision

## 1. Why Local Features?

Global features (color histograms, CNN embeddings) capture overall appearance but fail under occlusion, viewpoint changes, and clutter. Local features describe distinctive regions — corners, blobs, textured patches — enabling robust matching across images. Applications: image stitching, object recognition, SLAM, 3D reconstruction, image retrieval, visual odometry.

Key properties: **repeatability** (same physical point detected across views), **distinctiveness** (unique description enabling correct matching), **invariance** (robust to scale, rotation, illumination, viewpoint changes).

## 2. Feature Detection: Finding Points of Interest

Detect locations likely to be repeatable across views:

### 2.1 Corner detectors

Corners are points where intensity changes in two directions — highly distinctive, stable under viewpoint.

- **Harris corner detector** (Harris & Stephens 1988): compute structure tensor (gradient autocorrelation) — corners have two large eigenvalues. Classic, still used.
- **Shi-Tomasi**: minimum eigenvalue criterion — better for tracking.
- **FAST**: fast corner detection using circle intensity tests — very fast, used in ORB/SLAM.
- **GFTT** (Good Features to Track): Shi-Tomasi variant optimized for tracking.

### 2.2 Blob detectors

Detect regions of uniform intensity/texture at specific scales:

- **LoG** (Laplacian of Gaussian): blob response at multiple scales.
- **DoG** (Difference of Gaussians): approximates LoG efficiently — used in SIFT.
- **MSER** (Maximally Stable Extremal Regions): detect stable regions across thresholds — robust to illumination.

### 2.3 Learned detectors

- **SuperPoint** (DeTone et al. 2018): self-supervised CNN detects keypoints + descriptors jointly — state-of-art learned detector.
- **D2-Net**: detect features as local maxima in descriptor space.
- **R2D2**: reliability + repeatability explicitly optimized.

## 3. Classical Descriptors

### 3.1 SIFT (Scale-Invariant Feature Transform)

Lowe (2004): gold standard for ~15 years.

**Detection**: DoG across scales — detect blobs stable across scale space. Keypoints at characteristic scales.

**Description**: 128-dimensional histogram of gradient orientations in 4×4 spatial cells × 8 orientation bins. Weighted by gradient magnitude and Gaussian window. Properties:

- **Scale invariance**: detect at characteristic scale, normalize descriptor.
- **Rotation invariance**: align descriptor to dominant orientation.
- **Illumination invariance**: normalize to unit length.
- **Distinctiveness**: 128-D vector captures local shape.

SIFT: accurate, robust, but patented (expired 2020), computationally expensive.

### 3.2 SURF (Speeded-Up Robust Features)

Bay et al. (2006): faster SIFT approximation — integral images for fast box filters, Haar wavelets for descriptors. ~3× faster than SIFT, slightly less accurate.

### 3.3 ORB (Oriented FAST and Rotated BRIEF)

Rublee et al. (2011): free alternative to SIFT/SURF — FAST keypoints + rotated BRIEF binary descriptors. Extremely fast (real-time SLAM standard), binary descriptors enable fast matching (Hamming distance). Less accurate than SIFT but fast enough for real-time.

### 3.4 Other classical descriptors

- **BRIEF**: binary descriptor from intensity comparisons — fast but not rotation invariant.
- **FREAK**: bio-inspired binary descriptor — retina-inspired sampling pattern.
- **DAISY**: dense descriptor for wide-baseline matching.
- **HOG**: histogram of oriented gradients — dense descriptor for detection (not sparse matching).

## 4. Matching Strategies

Given descriptors from two images, find correspondences:

### 4.1 Nearest neighbor matching

For each descriptor in image A, find closest in image B:

- **Brute force**: compare all pairs — O(n²) but exact.
- **Approximate NN**: KD-trees, ball trees, LSH, FLANN — fast approximate matching for large descriptor sets.
- **Ratio test** (Lowe's ratio): match only if best match significantly better than second-best — filters ambiguous matches.

### 4.2 Geometric verification

Raw matches contain outliers — verify with geometric models:

- **RANSAC** (Random Sample Consensus): iteratively sample minimal subsets, fit model (homography, essential matrix), count inliers. Robust to high outlier rates. Standard for verifying matches.
- **LMedS**: least median of squares — robust alternative.

### 4.3 Learned matching

- **SuperGlue** (Sarlin et al. 2020): graph neural network + attention learns to match features — state-of-art for challenging conditions (large viewpoint changes, repetitive structures).
- **LightGlue**: efficient variant — faster, adaptive depth.
- **LoFTR** (Sun et al. 2021): detector-free — match dense features globally via transformer; handles textureless regions where detectors fail.

## 5. Applications

### 5.1 Image stitching and panoramas

Match features across overlapping images → estimate homographies → warp and blend. Feature matching critical for aligning images with different viewpoints. AutoStitch, OpenCV stitching pipeline.

### 5.2 SLAM and visual odometry

Match features across video frames → estimate camera motion → build map. ORB-SLAM uses ORB features; SIFT-SLAM, DSO (direct methods) alternatives. Feature-based SLAM standard for robotics.

### 5.3 3D reconstruction

Match features across multiple views → triangulate 3D points → Structure from Motion (SfM). Feature matching is the correspondence problem — critical for photogrammetry, digital twins.

### 5.4 Object recognition

Match object template features to scene — classical object recognition. BoVW extends this to category-level.

### 5.5 Image retrieval

Find similar images via feature matching or learned embeddings — visual search engines.

## 6. Learned Features and Modern Paradigms

### 6.1 Self-supervised feature learning

Contrastive learning (SimCLR, MoCo) learns features without labels — DINO, DINOv2 produce dense features useful for matching. Pretrained features transfer to matching tasks.

### 6.2 Dense matching networks

- **NCNet**: 4D correlation volume for dense matching.
- **LoFTR**: transformer-based global matching — handles wide baselines, textureless areas.
- **MatchFormer, ASpanFormer**: improved transformer matching.

### 6.3 Foundation models

- **DINOv2**: self-supervised ViT produces dense patch features — state-of-art for correspondence, depth estimation, segmentation without fine-tuning.
- **MASt3R, DUSt3R**: feed-forward 3D reconstruction from image pairs — end-to-end learned SfM, bypassing explicit feature matching.

## 7. Evaluation

- **Matching accuracy**: percentage correct correspondences on benchmarks (HPatches).
- **Homography estimation**: accuracy of estimated transformations.
- **Pose estimation**: camera pose error given matches.
- **Runtime**: real-time requirements for SLAM/tracking.

## 8. Open Problems

- **Extreme conditions**: large viewpoint changes, extreme illumination, seasonal changes — learned methods improving but gaps remain.
- **Textureless/low-texture regions**: detectors fail on blank walls, skies — dense matching helps.
- **Efficiency**: real-time matching on mobile/edge — binary descriptors, efficient transformers.
- **Calibration**: learned features may not preserve metric properties needed for precise geometry.
- **Robustness**: adversarial perturbations, repeated structures (windows, tiles) causing mismatches.

## 10. Keypoint Detection: Formal Criteria

### 10.1 What makes a good keypoint

A keypoint must be (a) **repeatable** — detected at the same physical location under viewpoint/illumination change, (b) **distinctive** — its descriptor differs from descriptors of other locations, (c) **stable** — well-localized to sub-pixel accuracy. The classic corner detectors formalize "distinctiveness" through second-moment structure:

Harris & Stephens' **structure tensor** M = Σ_w [I_x², I_x I_y; I_x I_y, I_y²] has eigenvalues λ₁ ≥ λ₂. Both large → corner (texture in two directions); one large → edge; both small → flat region. Harris score R = det(M) − k·tr(M)² with k ≈ 0.04–0.06. **Shi–Tomasi** improves on this by using min(λ₁, λ₂) — a corner only if both eigenvalues exceed a threshold — which is provably the optimal corner measure for tracking (it directly measures the minimum eigen-direction response).

### 10.2 Blobs and scale-space

Corners are not the only stable points: blob detectors find extrema of the Laplacian-of-Gaussian (LoG) or Difference-of-Gaussians (DoG) across scale space — SIFT's approach. A blob is a local extremum in both space and scale: the scale at which the response peaks gives characteristic scale, enabling scale invariance. Harris corners lack scale selection; modern learned detectors (SuperPoint, DISK) predict keypoint heatmaps + descriptors jointly, trained with homographic adaptation.

### 10.3 FAST and binary keypoints

FAST (Features from Accelerated Segment Test) classifies a pixel as a corner by comparing 16 circle pixels to the center: if ≥ n contiguous pixels are all brighter or all darker by threshold t, it's a corner — computable in ~9 comparisons via a decision tree. ORB (Oriented FAST + Rotated BRIEF) wraps FAST corners with orientation from intensity centroid and binary descriptors — orders of magnitude faster than SIFT, at some accuracy cost. Used heavily in real-time SLAM (ORB-SLAM).

## 11. Descriptor Properties and Matching

### 11.1 Invariance requirements

A good descriptor must be invariant to the transformations between matching views: rotation (orientation normalization), scale (scale-space selection), illumination (gradient-based descriptors like SIFT/ORB are inherently contrast-invariant since they use normalized gradients), and partially viewpoint (learned descriptors handle moderate viewpoint change; extreme changes remain hard).

### 11.2 SIFT in detail

SIFT (Lowe 1999/2004) remains the reference classical descriptor:

1. Detect extrema in DoG scale-space (typically ~5000 keypoints/image).
2. Assign dominant orientation from gradient histogram in a 36-bin (10°) window; rotate patch for rotation invariance.
3. Sample 16×16 patch around keypoint, weighted by Gaussian, into 4×4 subregions of 8×8 gradients → 128-D vector of 8 orientation histograms.
4. Normalize for illumination invariance; clip large values and renormalize for robustness to non-linear illumination.

SIFT is patented-free since 2020; implementations exist everywhere (OpenCV, VLFeat). Its weaknesses: slow (~50–100 ms/image CPU), struggles with repeated structures and extreme viewpoint.

### 11.3 Matching strategies

- **Nearest neighbor ratio test** (Lowe): accept match if distance to best < 0.7–0.8 × distance to second-best — filters ambiguous matches cheaply.
- **Cross-check**: mutual nearest neighbors in both directions.
- **Lowe's guided matching**: estimate homography from initial matches, warp image B to A's viewpoint, re-extract features, rematch — dramatically improves inlier ratio for planar/near-planar scenes.
- **Learned matchers** (SuperGlue, LightGlue): graph neural networks / transformers over keypoints+descriptors predict matches directly, handling many-to-many ambiguity and outliers; LightGlue prunes easy matches early for speed.

## 12. Learned Descriptors and End-to-End Matching

### 12.1 SuperPoint and self-supervised detection

SuperPoint (DeTone et al. 2018) trains a VGG-style network on synthetic shapes (warped programmatically to create ground-truth correspondences) to predict keypoint heatmaps and descriptors jointly. Self-supervised homographic adaptation fine-tunes on real images using random homographies as free supervision.

### 12.2 HardNet and descriptor learning

HardNet (Mishchuk et al. 2017) reformulates descriptor learning as metric learning with hardest-in-batch triplet mining: for each anchor, find the hardest positive and hardest negative within a batch of matching/non-matching pairs. Trained on HPatches and MegaDepth, learned descriptors outperform SIFT on viewpoint/illumination benchmarks while being more compact (128-D vs. float-heavy pipelines).

### 12.3 LoFTR: detector-free matching

LoFTR (Sun et al. 2021) abandons explicit keypoint detection: a CNN backbone produces coarse feature maps; a transformer with self- and cross-attention establishes correspondences at coarse resolution, then a local correlation refines them to sub-pixel. Detector-free matching handles textureless regions and wide baselines where detectors find no keypoints — at higher compute cost. Follow-ups (ASpanFormer, MatchFormer) improve efficiency and accuracy.

## 13. Applications: How Features Drive Geometry

- **Image stitching**: match features → estimate homography (RANSAC) → warp + blend. Feature quality determines seam artifacts.
- **SLAM / visual odometry**: track features frame-to-frame → estimate essential matrix → triangulate landmarks → bundle adjust. ORB-SLAM3 runs real-time on CPU.
- **3D reconstruction**: COLMAP-style pipelines match features across image pairs → SfM. Weak features → sparse, inaccurate reconstructions.
- **Place recognition**: bag-of-visual-words / NetVLAD global descriptors for loop closure.
- **Object recognition**: BoVW pipelines (pre-deep-learning) and modern dense-feature methods (DINOv2 patch features for correspondence and retrieval).

## 14. Worked Example: RANSAC Homography Estimation

Given N matched point pairs {(p_i, p'_i)} between two views of a planar scene:

```
repeat K times:
    sample 4 pairs at random
    compute homography H mapping p_i -> p'_i (DLT: solve Ah=0 via SVD)
    count inliers: pairs with ||H p_i - p'_i|| < threshold
keep H with most inliers; refit on inliers
```

With inlier ratio w and sample size s = 4, the probability all samples are inliers in one iteration is w^s; iterations needed for 99% success: K = log(1−0.99)/log(1−w^s). For w = 0.5, K ≈ 72 — explaining why robust estimators need many iterations and why better matchers (ratio test, learned matchers) directly reduce compute.

## 15. Exercises and Further Reading

**Exercises.**

1. Compute the Harris response R for structure tensor M = [[4, 1], [1, 1]] with k = 0.04; classify corner/edge/flat.
2. Explain why SIFT descriptors are computed in a rotation-normalized patch — what goes wrong without orientation assignment?
3. Implement Lowe's ratio test and cross-check matching on a small descriptor set; measure the inlier rate improvement.
4. Why does DINOv2 produce dense features useful for correspondence despite being trained without correspondence supervision?
5. Estimate RANSAC iterations needed for w = 0.3 inlier ratio, s = 4 samples, 99.9% confidence.
6. Compare SIFT, ORB, and SuperPoint on: compute cost, descriptor dimension, repeatability under rotation/scale, and license status.

**Further reading.**

- Lowe, "Distinctive image features from scale-invariant keypoints" (IJCV 2004) — SIFT.
- Harris & Stephens, "A combined corner and edge detector" (1988); Shi & Tomasi, "Good features to track" (CVPR 1994).
- Rublee et al., "ORB: An efficient alternative to SIFT" (ICCV 2011).
- DeTone, Malisiewicz & Rabinovich, "SuperPoint" (CVPRW 2018).
- Mishchuk et al., "Working hard to know your neighbor's margins" (NIPS 2017) — HardNet.
- Sarlin et al., "SuperGlue" (CVPR 2020); Lindenberger et al., "LightGlue" (ICCV 2023).
- Sun et al., "LoFTR" (CVPR 2021).
- Oquab et al., "DINOv2" (2023); Leroy et al., "Grounding image matching in 3D" (MASt3R).
- Hartley & Zisserman, *Multiple View Geometry* — estimation chapters.

## 16. Additional Depth: Descriptor Evaluation and Failure Analysis

### 16.1 Benchmark methodology

- **HPatches**: sequences of 56 image patches under illumination and viewpoint change; evaluates descriptor distinctiveness (matching accuracy) and detector repeatability separately — the standard classical benchmark.
- **MegaDepth**: internet photo-tourism pairs with known SfM geometry — the standard for learned matchers; harder than HPatches due to extreme viewpoint/appearance variation.
- **IMC (Image Matching Challenge)**: annual competition with pose-estimation AUC metrics — measures end-to-end utility, not just descriptor quality.
- **Ablation insight**: a matcher with slightly worse descriptor distinctiveness can outperform a better one if it produces fewer outliers — downstream robustness (RANSAC) matters more than raw matching accuracy.

### 16.2 Common failure modes

- **Repeated structures**: windows, tiles, railings produce many similar descriptors → mismatches; spatial verification (homography/fundamental consistency) and learned matchers that model global context help.
- **Symmetry**: symmetric objects yield ambiguous correspondences; descriptors can't disambiguate without context.
- **Blur and motion**: fast-moving or defocused images degrade both detection and description; deblurring preprocessing sometimes helps.
- **Seasonal/illumination extremes**: snow, night, strong backlight — learned features trained on diverse data handle more of this than classical descriptors.
- **Adversarial patches**: printed patterns can hijack learned detectors — a security concern for SLAM and recognition systems.

### 16.3 Descriptor compactness and efficiency

SIFT descriptors are 128-D float vectors — ~512 bytes each; ORB's binary descriptors are 256 bits (~32 bytes) enabling hamming-distance matching via popcount — orders of magnitude faster. Binary descriptors trade some discriminative power for speed; modern learned binary descriptors (HyNet, HardNet binarized) narrow the gap. For large-scale retrieval, product quantization (PQ) compresses float descriptors to ~8–16 bytes with minimal recall loss — essential for million-image databases.

### 16.4 From features to foundation models

The trajectory of the field: hand-crafted detectors+descriptors (1990s–2010s) → learned local features (SuperPoint 2018, HardNet 2017) → learned matchers (SuperGlue 2020, LoFTR 2021) → dense foundation features (DINOv2 2023) → feed-forward 3-D reconstruction (DUSt3R/MASt3R 2024). Each step reduces hand-engineering and improves robustness; each step also increases compute requirements. The endgame may be models that don't need explicit keypoints at all — dense correspondence predicted directly, as in MASt3R's pointmap regression.

### 16.5 Practical selection guide

| Scenario | Recommended approach |
|---|---|
| Real-time SLAM on CPU | ORB-SLAM3 (ORB features) |
| Offline high-quality SfM | COLMAP with SIFT + SuperGlue/LightGlue matching |
| Wide-baseline/textureless matching | LoFTR, ASpanFormer |
| Dense correspondence / retrieval | DINOv2 features |
| End-to-end 3-D from images | DUSt3R/MASt3R |
| Mobile/embedded | DISK or binary descriptors |

## 17. Additional Worked Examples and Pseudocode

### 17.1 Worked example: SIFT orientation assignment

Around a keypoint, compute gradients in a 16×16 window, weight by Gaussian (σ = 1.5×keypoint scale), build a 36-bin orientation histogram (0–360° in 10° bins). Find peak; if second peak > 0.8×first, create second keypoint with that orientation. Rotate the patch by −dominant_orientation so descriptor computation is rotation-invariant.

### 17.2 Worked example: Harris corner detection pipeline

```
# 1. Gaussian blur to reduce noise
# 2. Compute gradients Ix, Iy via Sobel
# 3. Structure tensor per pixel: M = [[Ix², IxIy],[IxIy, Iy²]] (windowed sum)
# 4. Harris score R = det(M) - k*tr(M)², k=0.04
# 5. Non-maximum suppression in 3×3 neighborhood
# 6. Threshold R > threshold (adaptive per image)
```

### 17.3 Pseudocode: Lowe's ratio test

```
def ratio_test(desc1, desc2, ratio=0.8):
    # desc1: (N, 128), desc2: (M, 128)
    dists = cdist(desc1, desc2)              # (N, M) pairwise distances
    sorted_d = sort(dists, axis=1)
    best = sorted_d[:, 0]
    second = sorted_d[:, 1]
    matches = where(best < ratio * second)   # unambiguous matches only
    return matches
```

### 17.4 Worked example: ORB descriptor computation

1. Detect FAST-9 corners with orientation from intensity centroid.
2. Rotate patch to canonical orientation.
3. Sample 256 point pairs in a 31×31 patch at learned positions.
4. For each pair, compare smoothed intensities → 1 bit → 256-bit binary string.
5. Matching via Hamming distance (popcount XOR) — hardware-accelerated, ~100× faster than float L2.

### 17.5 Descriptor dimension vs. distinctiveness trade-off

| Descriptor | Dim | Type | Invariance | Speed |
|---|---|---|---|---|
| SIFT | 128 float | Dense | Scale+rot+illum | Slow |
| SURF | 64 float | Dense | Scale+rot | Faster |
| ORB | 256 bits | Binary | Scale+rot | Very fast |
| HardNet | 128 float | Dense | Learned | Moderate |
| SuperPoint | 256 float | Dense | Learned | GPU-dependent |
| DINOv2 patch | 384–1024 float | Dense | Learned | Heavy but versatile |

## 18. Summary

Local features enable robust image matching across views: classical detectors (Harris corners, blobs) + descriptors (SIFT, ORB) dominated for decades; learned methods (SuperPoint, SuperGlue, LoFTR, DINOv2) now achieve state-of-art, especially under challenging conditions. Applications span image stitching, SLAM, 3D reconstruction, and visual odometry. The field continues advancing toward foundation models that learn correspondence implicitly rather than through explicit feature pipelines.
