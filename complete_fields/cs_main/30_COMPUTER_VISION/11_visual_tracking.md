---
id: cv-11
title: "Visual Tracking: From Correlation Filters to Transformer Trackers"
domain: computer_vision
subdomain: visual_tracking
abstract: "Visual tracking follows objects across video frames — estimating position, scale, and sometimes pose over time. This treatise covers tracking paradigms (discriminative vs. generative, template vs. detection-based), classical methods (KCF, MOSSE), deep learning approaches (Siamese networks, MDNet, ATOM), transformer trackers, long-term tracking with re-detection, multi-object tracking (MOT), evaluation metrics (precision, success rate, MOTA), and applications in surveillance, autonomous driving, and sports."
keywords: [visual tracking, object tracking, correlation filter, Siamese network, multi-object tracking, KCF, ATOM, transformer tracking, long-term tracking]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Henriques et al. 2015 KCF, Bertinetto et al. 2016 SiamFC, Kristan et al. 2019 GOT-10k, Sun et al. 2022 OSTrack, Bewley et al. 2016 SORT]
evidence_class: widely_accepted_practice
related: [cv-06, cv-10, cv-14]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/11_visual_tracking.md
document_type: document
last_reviewed: 2026-11-25
---

# Visual Tracking: From Correlation Filters to Transformer Trackers

## 1. The Tracking Task

Visual tracking estimates an object's state (position, scale, sometimes pose, occlusion) across video frames given initial bounding box. Single-object tracking (SOT): follow one target; multi-object tracking (MOT): track multiple objects simultaneously. Challenges: appearance changes (illumination, pose, occlusion), motion blur, fast motion, scale variation, distractors, long-term occlusion.

Applications: surveillance, autonomous driving (vehicle/pedestrian tracking), sports analytics, robotics, video editing, AR.

## 2. Tracking Paradigms

### 2.1 Generative vs. discriminative

- **Generative**: model target appearance, find region maximizing likelihood — e.g., template matching, mean-shift. Limited by appearance model only.
- **Discriminative**: distinguish target from background — learn classifier separating object vs. surroundings. Generally more robust — modern trackers are discriminative.

### 2.2 Online vs. offline learning

- **Online**: update model during tracking — adapts to appearance changes but risks drift (accumulate errors).
- **Offline**: train on large video datasets beforehand — generalizes better, less drift, but can't adapt to novel objects as well.

Modern deep trackers combine: offline pretraining on tracking datasets + online adaptation (template update, score-based selection).

## 3. Classical Trackers

### 3.1 MOSSE (2010)

Minimum Output Sum of Squared Error: correlation filter in Fourier domain — extremely fast (hundreds of FPS), low accuracy. First real-time tracker.

### 3.2 KCF (Kernelized Correlation Filter)

Henriques et al. (2015): circulant matrix kernel — train correlation filter on cyclic shifts of target patch (data augmentation for free). Fast, accurate ~2015. Extended with color names, deep features (HCFT, DeepSRDCF).

### 3.3 Other classical

- **TLD** (Tracking-Learning-Detection): ensemble of tracker, learner, detector — handles long-term occlusion via re-detection.
- **Struck**: structured SVM tracker.
- **Staple**: color + HOG features with correlation filters.

Classical trackers: fast, no GPU needed, but struggle with large appearance changes, deep learning surpassed them.

## 4. Deep Learning Trackers

### 4.1 MDNet (2016)

Multi-Domain Network: CNN trained on multiple video domains, domain-specific branches + shared layers. Online fine-tuning on first frame. First deep tracker competitive with classical — state-of-art ~2016.

### 4.2 Siamese trackers

Frame tracking as similarity learning — learn to match target template to search region:

- **SiamFC** (Bertinetto et al. 2016): fully-convolutional Siamese network — template branch + search branch → correlation map → peak = target location. Fast (exponential), accurate ~2016.
- **SiamRPN**: add region proposal network — predict box directly (not just center).
- **DaSiamRPN, SiamRPN++**: improvements — deeper networks, better training.
- **SiamMask**: add segmentation mask — track object segmentation too.
- **SiamCAR, SiamBAN**: anchor-free variants.

Siamese trackers: offline trained (no online update), fast, accurate, but fixed template limits adaptation.

### 4.3 Discriminative deep trackers

- **ATOM** (Danelljan et al. 2019): target estimation via IoU prediction + classification — state-of-art ~2019.
- **DiMP**: discriminative model prediction — learn target-specific model online.
- **PrDiMP**: probabilistic regression.
- **SuperDiMP**: improved discriminative model.

### 4.4 Transformer trackers

- **TrDiMP, TransT**: transformer for template-search interaction — attention models target-search relationship.
- **OSTrack** (Ye et al. 2022): one-stream transformer — joint feature extraction + interaction, no separate template/search streams. State-of-art ~2022.
- **MixFormer, SwinTrack, SeqTrack**: transformer variants — sequence modeling for temporal info.
- **DropTrack, AQATrack**: attention-based improvements.

Transformer trackers: state-of-art accuracy, handle complex appearance changes via attention, but computationally expensive.

## 5. Long-Term Tracking

Track objects through long occlusions, out-of-view periods:

- **Detect-then-track**: combine detector (re-detect when tracker fails) + tracker — GlobalTrack, LTMU.
- **Memory networks**: store target appearance over time — memory-augmented trackers.
- **Re-identification**: when target reappears, match to stored appearance — Siamese re-ID.

Long-term tracking: LaSOT dataset (1000+ sequences, avg 2500 frames) — standard benchmark.

## 6. Multi-Object Tracking (MOT)

Track multiple objects simultaneously:

### 6.1 Tracking-by-detection

Detect objects each frame → associate detections across frames:

- **SORT** (Bewley et al. 2016): Kalman filter for motion prediction + Hungarian algorithm for association. Simple, fast.
- **DeepSORT**: adds appearance features (ReID) for better association — handles occlusions.
- **ByteTrack**: associate low-confidence detections too — improves recall.
- **BoT-SORT**: camera motion compensation + improved association.

### 6.2 Joint detection and tracking (JDT)

Track and detect jointly — FairMOT, CenterTrack:

- **CenterTrack**: predict object centers in current frame conditioned on previous frame — no separate detector needed.
- **FairMOT**: anchor-free detection + ReID in one network.

### 6.3 Transformer MOT

- **MOTR, TrackFormer**: transformer queries track objects over time — query propagation maintains identity.
- **MOTRv2**: combine detection + tracking in transformer.

### 6.4 Evaluation

- **MOTA** (Multiple Object Tracking Accuracy): combines FP, FN, ID switches.
- **IDF1**: ID F1 — balance detection + identity preservation.
- **HOTA**: Higher Order Tracking Accuracy — balances detection, association, localization.
- **Datasets**: MOTChallenge, KITTI tracking, BDD100K.

## 7. Applications

- **Autonomous driving**: track vehicles, pedestrians, cyclists — critical for prediction and planning.
- **Surveillance**: track persons of interest, loitering detection, activity analysis.
- **Sports analytics**: player and ball tracking — automatic stats, highlight generation.
- **Robotics**: track moving objects for manipulation, human-robot interaction.
- **Video editing**: object tracking for effects, stabilization.
- **Retail**: customer tracking, dwell time analysis.

## 8. Open Problems

- **Long-term robustness**: survive minutes-long occlusions, viewpoint changes.
- **Multi-object interaction**: crowded scenes, occlusions between tracked objects.
- **Real-time**: high-resolution, many objects on edge devices.
- **Domain shift**: tracking models trained on one domain fail on another.
- **Identity preservation**: maintain consistent IDs through occlusions — ReID integration.
- **Transformer efficiency**: transformer trackers accurate but slow — efficient variants needed.

## 9. Summary

Visual tracking follows objects across frames: classical correlation filters (KCF) gave way to deep Siamese networks (SiamFC), discriminative models (ATOM, DiMP), and transformer trackers (OSTrack) achieving state-of-art. Long-term tracking handles occlusions via re-detection; multi-object tracking associates detections across frames using Kalman filters, appearance features, or transformer queries. Applications span autonomous driving, surveillance, sports, and robotics. Challenges remain in long-term robustness, real-time efficiency, and crowded scenes.

## 10. Formal Foundations

### 10.1 Correlation filters and the circulant trick

A correlation filter w is trained so that the correlation response y = x ⋆ w equals a desired Gaussian peak centered on the target. For a patch x of size N with all cyclic shifts {x_k}, the training matrix X is circulant, and the ridge-regression solution in the Fourier domain is:

ŵ = (X^H X + λ)^{-1} X^H y  ⟺  ŵ = F^{-1}[ F(y) / (F(x)^* F(x) + λ) ]

This closed-form diagonalizes because circulant matrices are diagonalized by the DFT — training and detection each cost one FFT pair, enabling hundreds of FPS in MOSSE/KCF. Multi-channel extensions (HOG, color names, deep CNN features) sum the numerator and denominator per channel, preserving the single-FFT efficiency. The kernelized variant (KCF proper) replaces linear correlation with a Gaussian kernel over cyclic shifts, evaluated via the kernel trick on the DFT coefficients.

### 10.2 Why filters drift

Online correlation-filter updates w ← (1-η)w + η·w_new accumulate small errors each frame; once the target is partially occluded or leaves the search window, the filter learns background as target (model drift). Modern mitigations: conservative learning rates, peak-to-sidelobe ratio gating (update only on confident detections), template ensembles, and — decisively — offline-trained Siamese/transformer trackers that never update their weights online.

### 10.3 Siamese formulation

SiamFC learns an embedding f(·) such that the cross-correlation of template embedding z = f(z_img) with search-region embeddings x = f(x_img) produces a response map R = z ⋆ x whose argmax is the target center. Training uses pairs (template crop, search crop with known displacement) and logistic loss on the response map — the network never sees the target identity, only learns 'same object' similarity, which is why it generalizes zero-shot to unseen objects. The fixed-template limitation is mitigated in practice by periodically re-centering the template on high-confidence detections and by keeping multiple templates (DiMP-style model prediction stores an adaptive target model instead).

### 10.4 SORT/DeepSORT association math

SORT predicts each track's next box with a constant-velocity Kalman filter, then solves assignment by the Hungarian algorithm on IoU cost. DeepSORT augments cost with appearance: c(i,j) = λ·(1 - IoU) + (1-λ)·(1 - cos(a_i, g_j)) where a_i is the track's stored ReID embedding and g_j the detection's. BYTE-style improvements feed low-confidence detections through a second association round — recoverable tracks get matched before unmatched tracks spawn new IDs, cutting ID switches substantially. MOTA = 1 - (FP + FN + IDSW) / GT_count; IDF1 balances ID precision and recall; HOTA decomposes into DetA (detection), AssA (association), and LocA (localization) sub-scores averaged over IoU thresholds — report all three because a tracker can game MOTA with high recall and poor identity.

## 11. Pseudocode: Modern Tracking Loop

```
function trackSequence(frames, initBox):
    template = crop(firstFrame, initBox)
    track = {box: initBox, state: initMotionModel()}
    for t in 2..T:
        searchRegion = crop(frames[t], enlarge(track.box, 4x))
        response = correlationOrTransformer(template, searchRegion)
        peak = argmax(response); score = max(response)
        if score < CONF_THRESHOLD:
            if longTermMode: triggerRedetector()     # global detection + re-id match
            else: markOccluded(); predictOnly()
        else:
            newBox = decodeBox(peak, response)
            if shouldUpdate(score, t):             # score-gated template update
                template = selectTemplate(newBox, response)
            track.box = newBox
        smooth(track)                              # one-euro / Kalman smoothing
    return track
```

## 12. Comparison of Tracker Families

| Family | Learning | Update | Speed | Strength | Weakness |
|--------|----------|--------|-------|----------|----------|
| MOSSE/KCF | Online CF | Per-frame | ~500 FPS | CPU-real-time, simple | Drifts on occlusion/blur |
| MDNet | Online CNN fine-tune | First frame + selective | ~1 FPS | First deep online tracker | Slow, fragile tuning |
| SiamFC/SiamRPN | Offline | None/fixed | ~100 FPS | Zero-shot, fast | Fixed template limits adaptation |
| ATOM/DiMP | Offline + online model | Learned update | ~30 FPS | Adaptive discriminative model | Complex, moderate speed |
| TransT/OSTrack | Offline transformer | None/minimal | ~30–60 FPS | SOTA accuracy | Compute-heavy |
| Tracking-by-detection (SORT/ByteTrack) | Offline detector+ReID | Per-frame | Detector-bound | Multi-object, robust IDs | Depends on detector quality |

## 13. Worked Example: Diagnosing a Tracking Failure

Scenario: a vehicle tracker loses a car during a tunnel exit. Frame-by-frame analysis: (1) inside the tunnel, low light + glare → response score drops below threshold for 40 frames; (2) if the tracker is short-term, it drifts onto a lane marking and never recovers → failure is a *temporal support* problem; (3) a long-term variant with a global detector would re-acquire the car on exit but must then solve *identity* — ReID embedding cosine similarity between pre-tunnel and post-tunnel appearances typically exceeds 0.7 for same-vehicle matches vs. ~0.4 for different vehicles, so a threshold of ~0.6 plus motion-consistency gating resolves the association. The lesson: separate the three failure axes — detection (is the target visible?), localization (where is it?), and identity (is it the same object?) — and instrument each independently; most 'tracking failures' are actually detection failures masquerading as drift.

## 14. Long-Term and Multi-Object Edge Cases

Long-term benchmarks (LaSOT, OxUvA) reveal that the dominant error is not localization but *target absence*: sequences contain out-of-view segments where the correct behavior is to report 'not visible' rather than hallucinate a box on a distractor. The standard architecture is therefore a cascaded verifier — tracker proposes, a dedicated global detection stage re-detects candidates each N frames, and a memory module (feature queue or transformer memory) matches candidates to the target's appearance history with a learned scoring function. In multi-object tracking, the hardest regimes are (a) crowds with >50 persons where Hungarian assignment is O(n³), (b) object births/deaths requiring careful track lifecycle management (tentative → confirmed → lost → deleted states, with max-age and min-hits parameters), and (c) camera motion — global ego-motion corrupts IoU-based costs unless compensated by homography estimation (as in BoT-SORT) or learned motion models. Bird's-eye-view MOT (automotive) additionally requires lifting 2D detections to 3D and tracking in a consistent world frame, where occlusion ordering and lane topology provide strong priors that image-plane trackers lack.

## 15. Exercises

1. **Derivation**: Show that the MOSSE filter solution w = F⁻¹[F(y)/(F(x)*F(x)+λ)] minimizes Σ_k |x_k ⋆ w - y_k|² + λ‖w‖² and explain why only one FFT is needed per frame at test time.
2. **Numerical**: For DeepSORT association with λ=0.7, IoU=0.4, cosine similarity=0.85, compute the combined cost c(i,j) and determine whether the match beats a competing detection with IoU=0.55, similarity=0.60.
3. **Design**: A drone must track a soccer ball for 10 minutes through occlusions by players. Choose and justify a tracker architecture: components, memory mechanism, re-detection trigger, and failure-handling policy.
4. **Analysis**: Explain precisely why ByteTrack's second-round association of low-confidence detections reduces ID switches, and construct a scenario where it could *increase* them.
5. **Implementation**: Write pseudocode for HOTA computation given per-frame detections and ground truth, specifying how DetA and AssA are aggregated over IoU thresholds.
6. **Critical thinking**: Transformer trackers achieve SOTA accuracy but ~30 FPS. Argue whether accuracy or speed should dominate for (a) broadcast sports, (b) autonomous driving, (c) mobile AR — and what architectural compromise each domain suggests.
7. **Failure analysis**: A Siamese tracker consistently locks onto a visually similar distractor (e.g., tracking person A but grabbing person B in identical uniforms). Diagnose whether this is a template, search-region, or score-threshold failure and propose two concrete fixes.

## 16. Further Reading

- Henriques et al., "High-Speed Tracking with Kernelized Correlation Filters" (TPAMI 2015) — KCF derivation.
- Bertinetto et al., "Fully-Convolutional Siamese Networks for Object Tracking" (ECCV 2016 workshop) — SiamFC.
- Danelljan et al., "ATOM: Accurate Tracking by Overlap Maximization" (CVPR 2019); Bhat et al., "DiMP" (ICCV 2019).
- Ye et al., "Joint Feature Learning and Relation Modeling for Tracking" (ECCV 2022) — OSTrack.
- Bewley et al., "Simple Online and Realtime Tracking" (ICIP 2016) — SORT; Wojke et al., "Simple Online and Realtime Tracking with a Deep Association Metric" (ICIP 2017) — DeepSORT.
- Zhang et al., "ByteTrack" (ECCV 2022); Aharon et al., "BoT-SORT" (2022).
- Kristan et al., "The Seventh Visual Object Tracking VOT2019 Challenge" and GOT-10k/LaSOT benchmark papers for evaluation protocols.

## 17. Evaluation Protocols and Benchmark Reading

Reading tracking benchmarks requires understanding what each metric rewards. Precision/Success plots (VOT-style) measure the fraction of frames where center error or overlap exceeds a threshold — a tracker that reports 'lost' honestly can score worse on precision than one that hallucinates a box, so modern benchmarks pair them with a robustness measure (expected average overlap over re-initialization trials). On LaSOT, top transformer trackers reach success rates around 0.75–0.80 AUC, while classical KCF-family trackers sit near 0.30 — the gap is driven almost entirely by appearance-change handling, not motion modeling. On MOTChallenge, HOTA scores for top entries cluster near 0.60–0.65; the DetA–AssA decomposition reveals whether a system's weakness is detection (missed people) or association (ID switches). A subtlety practitioners miss: benchmark leaderboards typically use fixed detection inputs for fair comparison, so a tracker evaluated 'end-to-end' with its own detector may rank very differently than its published numbers suggest — always check whether results are 'private detection' or 'public detection' protocol. When reporting results, include confidence intervals across sequences: a 0.01 AUC difference is noise on 50 sequences but signal on 1000.

## 18. Practical Engineering Checklist

Before deploying a tracker, verify: (1) **Input quality** — deinterlace, denoise, and stabilize video; rolling-shutter artifacts and compression blocking degrade correlation responses more than model capacity does. (2) **Scale handling** — always search at the target's native resolution or one octave down; upscaling a small target wastes compute and blurs discriminative detail. (3) **Re-initialization policy** — define explicit lost-state behavior (coast N frames, then freeze template) rather than letting drift compound silently. (4) **Temporal consistency** — apply motion smoothing only to the box center, never to scale independently, to avoid aspect-ratio oscillation. (5) **Logging** — record per-frame response scores, update decisions, and association costs; these traces diagnose failures far faster than re-running with different hyperparameters. (6) **Benchmark on your domain** — public benchmarks skew toward daytime pedestrians and vehicles; a tracker topping LaSOT can fail on industrial parts or underwater scenes, so curate a small in-domain validation set before trusting any leaderboard number.

## 19. From Single-Object to Open-World Tracking

The newest frontier extends tracking beyond closed-set categories: open-vocabulary trackers accept a natural-language or exemplar-image specification ('the person in the red jacket') and must both detect and re-identify arbitrary objects across long horizons. Architecturally this merges the tracking-by-detection stack with open-set detectors (OWL-ViT, Grounding-DINO) and text-conditioned ReID embeddings, producing systems where the 'target' is defined by a prompt rather than an initial box. Two unsolved difficulties stand out: target specification ambiguity (the prompt may match multiple objects — disambiguation requires interactive confirmation or motion/attribute constraints) and catastrophic forgetting in very long sequences (appearance drift over thousands of frames exceeds any fixed embedding space). Research directions include memory-augmented transformers that write salient appearance snapshots to an external store and retrieve them on re-acquisition, and test-time adaptation that fine-tunes only normalization layers to preserve the pretrained representation while absorbing domain shift. For practitioners, the pragmatic path remains: strong detector + strong ReID + conservative lifecycle management beats an end-to-end learned tracker until open-world benchmarks mature.

In summary, visual tracking is best understood as three coupled problems — detection of the target in each frame, precise localization within a search region, and identity maintenance across time — each with its own failure modes, metrics, and remedies. Classical correlation filters proved that discriminative online learning could be extremely fast; Siamese networks proved that offline similarity learning generalizes zero-shot; transformers proved that joint feature extraction and relation modeling maximize accuracy. Production systems today almost always compose these ideas: a learned detector for proposals, a learned similarity or regression head for localization, a motion model for prediction, and a lifecycle manager for identity — tuned per domain rather than chasing a single benchmark champion.
