---
id: cv-04
title: "Object Detection: From Sliding Windows to Real-Time Transformers"
domain: computer_vision
subdomain: object_detection
abstract: "Object detection localizes and classifies objects in images — bounding boxes + labels. This treatise covers classical methods (Haar cascades, HOG+SVM, DPM), the deep learning revolution (R-CNN family, YOLO, SSD), one-stage vs. two-stage architectures, anchor-based vs. anchor-free methods, transformer detectors (DETR, Deformable DETR), real-time and edge deployment, small object detection, evaluation metrics (mAP), and applications in autonomous driving, surveillance, and robotics."
keywords: [object detection, bounding box, R-CNN, YOLO, SSD, mAP, anchor-free, DETR, real-time detection, small object detection]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Szeliski Computer Vision, Girshick et al. 2014 R-CNN, Redmon et al. 2016 YOLO, Ren et al. 2015 Faster R-CNN, Carion et al. 2020 DETR, Lin et al. 2017 FPN]
evidence_class: widely_accepted_practice
related: [cv-03, cv-05, cv-15]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/04_object_detection.md
document_type: document
last_reviewed: 2026-11-25
---

# Object Detection: From Sliding Windows to Real-Time Transformers

## 1. The Detection Task

Object detection answers: where are objects (bounding boxes) and what are they (class labels)? Output: list of (x, y, w, h, class, confidence) tuples. Harder than classification (localization + classification) and segmentation (pixel-level). Applications: autonomous driving (pedestrians, vehicles), surveillance, retail analytics, medical imaging, robotics, content moderation.

## 2. Classical Detection

### 2.1 Haar cascades (Viola-Jones, 2001)

First real-time face detector: Haar-like features (rectangle differences) + AdaBoost + cascade classifier. Fast rejection of non-face regions. Revolutionized real-time detection but limited to specific objects (faces, pedestrians) — needed per-object training.

### 2.2 HOG + SVM

Histogram of Oriented Gradients (Dalal & Triggs 2005): dense gradient orientation histograms capture shape. Combined with linear SVM for pedestrian detection — state-of-art ~2005-2010. Sliding window over scales.

### 2.3 Deformable Part Models (DPM)

Felzenszwalb et al. (2010): objects as mixtures of parts (head, torso, limbs) with deformable configurations. Latent SVM training. State-of-art PASCAL VOC ~2010-2012 but slow.

Classical methods: hand-crafted features, sliding windows (exhaustive), per-class models — accurate but slow and limited generalization.

## 3. Deep Learning Revolution

### 3.1 R-CNN family (two-stage)

**R-CNN** (Girshick et al. 2014): selective search proposes ~2000 regions → CNN classifies each → bounding box regression. Accurate but slow (seconds per image).

**Fast R-CNN** (Girshick 2015): share CNN features across proposals — one forward pass, ROI pooling. Faster but still proposal-dependent.

**Faster R-CNN** (Ren et al. 2015): replace selective search with Region Proposal Network (RPN) — learnable proposal generation. End-to-end trainable. State-of-art ~2015-2018.

Two-stage: propose regions → classify/refine. Accurate, handles small objects well, but slower.

### 3.2 Single-stage detectors (YOLO, SSD)

**YOLO** (Redmon et al. 2016): frame detection as regression — single CNN predicts boxes + classes in one pass. Extremely fast (45 FPS) but initially lower accuracy on small objects.

- **YOLOv2-v7**: iterative improvements — anchor boxes, batch norm, multi-scale, CSPDarknet backbone.
- **YOLOv8, YOLOv9, YOLOv10, YOLO11**: continued evolution — anchor-free, improved architectures, NMS-free variants.
- **SSD** (Single Shot Detector): multi-scale feature maps detect objects at different sizes — faster than YOLO initially, competitive accuracy.

One-stage: direct prediction, no separate proposal stage — faster, simpler, but historically struggled with small objects (solved by multi-scale features, FPN).

### 3.3 Feature Pyramid Networks (FPN)

Lin et al. (2017): top-down + lateral connections create multi-scale feature pyramid — detects objects at all sizes. Integrated into most modern detectors.

### 3.4 Anchor-free methods

Classical detectors predict offsets from anchor boxes (predefined shapes). Anchor-free: predict object centers/points directly:

- **CenterNet**: predict center points + width/height — objects as points.
- **FCOS**: fully convolutional one-stage — anchor-free, per-pixel prediction.
- **DETR** (Carion et al. 2020): transformer-based — object queries attend to image, predict boxes directly. Eliminates anchors, NMS, hand-crafted components. Slower to converge initially but elegant.
- **Deformable DETR, DINO**: improvements — deformable attention, better convergence.

## 4. Architecture Components

### 4.1 Backbones

Feature extractors — ImageNet-pretrained CNNs or transformers:

- **CNNs**: ResNet, ResNeXt, EfficientNet, ConvNeXt — hierarchical features.
- **Transformers**: ViT, Swin Transformer — self-attention captures global context; Swin's hierarchical design suits detection.
- **Modern**: YOLOv8 uses CSPDarknet; DETR uses ResNet/ViT/Swin.

### 4.2 Detection heads

Predict boxes, classes, objectness:

- **Anchor-based**: predict offsets from anchors.
- **Anchor-free**: predict centers, sizes directly.
- **Query-based (transformer)**: object queries → box + class predictions.

### 4.3 Post-processing

- **NMS** (Non-Maximum Suppression): remove duplicate detections — keep highest confidence per object. Standard but can suppress correct detections in crowds.
- **Soft-NMS**: decay scores instead of hard removal — better for overlapping objects.
- **NMS-free**: DETR uses bipartite matching — no NMS needed.

## 5. Detection Variants

### 5.1 Rotated detection

Objects at arbitrary angles (aerial imagery, documents): predict oriented bounding boxes (OBB). DOTA dataset, methods like OBB-DETR, ROI-Transformer.

### 5.2 Keypoint detection

Detect object keypoints (human pose, facial landmarks): higher-level than boxes — bottom-up (OpenPose, HRNet) or top-down (detect person → estimate pose).

### 5.3 3D object detection

Predict 3D bounding boxes from images/LiDAR: monocular (infer depth), stereo, LiDAR-based (PointPillars, PV-RCNN). Critical for autonomous driving.

### 5.4 Few-shot / zero-shot detection

Detect objects not in training classes:

- **Few-shot**: meta-learning, metric learning — detect novel classes with few examples.
- **Zero-shot**: use class descriptions/attributes — CLIP-based detectors (GLIP, OWL-ViT) align text-image, detect any described object.
- **Open-vocabulary**: detect objects beyond training vocabulary — RegionCLIP, Detic.

### 5.5 Small object detection

Objects <32×32 pixels — challenging due to limited features:

- **Multi-scale features**: FPN, high-resolution feature maps.
- **Super-resolution**: upsample small regions before detection.
- **Context**: use surrounding context to infer small objects.
- **Specialized datasets**: TinyPerson, AI-TOD benchmarks.

## 6. Evaluation

- **mAP** (mean Average Precision): primary metric — average precision per class, averaged across classes at IoU thresholds (0.5:0.95 for COCO). Higher is better.
- **FPS/latency**: speed matters for real-time — trade-off with accuracy.
- **Small object AP**: separate metric for small objects.
- **Dataset benchmarks**: PASCAL VOC (20 classes), MS COCO (80 classes, 330k images), Open Images (600 classes).

## 7. Applications

- **Autonomous driving**: detect pedestrians, vehicles, cyclists, traffic signs — safety-critical, real-time requirement.
- **Surveillance**: person detection, loitering, intrusion detection.
- **Retail**: shelf monitoring, checkout-free stores (Amazon Go), inventory management.
- **Medical imaging**: lesion detection, cell counting — domain-specific training.
- **Robotics**: object detection for manipulation, navigation.
- **Content moderation**: detect prohibited content (violence, weapons).
- **Agriculture**: crop/weed/pest detection for precision farming.
- **Sports analytics**: player tracking, ball detection.

## 8. Current State and Open Problems

- **Accuracy vs. speed**: YOLO variants dominate real-time; DETR/transformers for accuracy; efficient transformers (RT-DETR) bridging gap.
- **Small objects**: still challenging — dedicated methods needed.
- **Occlusion**: heavily occluded objects — partial detection, amodal completion.
- **Domain shift**: synthetic→real, day→night, camera changes — domain adaptation.
- **Open-world**: detect unknown objects — open-vocabulary models emerging.
- **3D detection**: monocular depth inference improving; LiDAR fusion standard for autonomous vehicles.
- **Edge deployment**: model compression, quantization, efficient architectures for embedded devices.

## 10. Formal Evaluation: mAP Derivation

### 10.1 Precision–recall and AP

For a single class, sort all detections by confidence descending. Each detection is TP if it matches a ground-truth box (IoU ≥ threshold, typically 0.5) and is the best match for that GT; otherwise FP (duplicate matches also count FP; unmatched GTs are FN). Sweeping the confidence threshold yields a precision–recall curve; **Average Precision** is the area under it. COCO's mAP averages AP over IoU thresholds 0.50:0.05:0.95 — ten thresholds — making it much stricter than PASCAL's single-threshold mAP@0.5.

### 10.2 Why confidence ranking matters

AP is not symmetric: ranking all true positives above false positives yields AP = 1 regardless of absolute scores. This is why detectors are trained with ranking losses (focal loss implicitly, and explicit ranking in some detectors) — calibration matters for downstream use but not for AP.

### 10.3 NMS and its failure modes

Non-maximum suppression greedily keeps the highest-confidence box and removes same-class boxes with IoU > threshold (typically 0.5–0.7). It fails for (a) overlapping objects of the same class (two people hugging → one suppressed), (b) occluded objects where boxes legitimately overlap, and (c) soft-NMS / matrix-NMS variants mitigate this by decaying scores of neighbors instead of deleting them. Learned NMS and DETR's set-prediction formulation remove NMS entirely.

## 11. Architecture Deep Dive: Two-Stage vs. One-Stage

### 11.1 Two-stage pipeline (R-CNN family)

1. **Region proposal**: selective search (R-CNN, 2014) → RPN (Faster R-CNN, 2015) — a fully convolutional network predicts objectness and box regressions at every anchor location.
2. **Classification + refinement**: RoI-pooled features feed per-class classifiers and box regressors.

The RPN is the crucial innovation: it shares convolutional features with the detector, making proposals nearly free. Cascade R-CNN adds iterative refinement stages; Mask R-CNN adds segmentation; Cascade Mask R-CNN achieves top COCO accuracy.

### 11.2 One-stage pipeline (YOLO, SSD)

One-stage detectors skip explicit proposals: a dense grid of anchor boxes (or points for anchor-free) each predicts class scores and box offsets in a single forward pass. YOLO (Redmon et al. 2016) reframed detection as regression — dividing the image into an S×S grid, each cell predicts B boxes with class probabilities. Later versions (YOLOv3–v8, YOLO-NAS) evolved through anchor-based → anchor-free (FCOS-style center-ness) → transformer hybrids (RT-DETR, YOLOv10) and end-to-end NMS-free designs (DETR, DINO).

### 11.3 Anchor design and its evolution

Anchors are pre-defined box shapes (scales × aspect ratios) at each spatial location. Poor anchor design caused systematic misses on extreme aspect ratios. Anchor-free methods (FCOS, CenterNet, ATSS) instead predict distances from each location to box boundaries — simpler, scale-invariant, and empirically superior. ATSS (Adaptive Training Sample Selection) auto-selects positive samples per ground truth based on IoU statistics, bridging anchor and anchor-free paradigms.

## 12. Transformer Detectors and Open-Vocabulary Detection

DETR (Carion et al. 2020) treats detection as set prediction: a CNN/ViT backbone extracts features, a transformer encoder-decoder with learned object queries predicts a fixed-size set of (class, box) pairs, trained with bipartite matching (Hungarian algorithm) so no NMS is needed. Deformable DETR (Zhu et al. 2021) replaces global attention with sparse deformable attention over a few sampled key points — converging in far fewer epochs and enabling real-time variants (RT-DETR). DINO adds contrastive denoising training for further gains.

Open-vocabulary detectors (OWL-ViT, GLIP, Grounding DINO) fuse a vision transformer with a language model so queries like "red fire hydrant" work zero-shot — the detector's vocabulary is decoupled from training classes. Region-level vision-language pretraining (GLIP) and grounded pretraining (Grounding DINO) achieve strong zero-shot COCO performance, though still below fully supervised specialized detectors.

## 13. Worked Example: mAP Calculation

Suppose 3 detections for class "car" sorted by confidence: scores 0.9 (TP), 0.7 (TP), 0.4 (FP), with 3 GT cars total.

| Rank | Score | TP/FP | Precision | Recall |
|---|---|---|---|---|
| 1 | 0.9 | TP | 1.00 | 0.33 |
| 2 | 0.7 | TP | 1.00 | 0.67 |
| 3 | 0.4 | FP | 0.67 | 0.67 |

Interpolated AP (11-point or all-point) ≈ area under the step curve ≈ 0.67·(something between) — the FP at the end caps precision at 0.67 for recall ∈ [0.67, 1]. The remaining FN (third car undetected) caps recall at 0.67. This illustrates both precision and recall contribute multiplicatively.

## 14. Exercises and Further Reading

**Exercises.**

1. Implement NMS in NumPy: given boxes and scores, greedily suppress IoU > 0.5. What is the complexity?
2. Explain why focal loss (−(1−p_t)^γ log p_t) helps one-stage detectors specifically — what imbalance does it address?
3. A detector outputs boxes at strides 8, 16, 32 over a 640×640 input. How many spatial locations per level, and which objects are best detected at each stride?
4. For DETR's bipartite matching cost c = λ_cls·L_cls + λ_L1·L_box + λ_giou·L_giou, why include both L1 and GIoU box losses?
5. Design a test to detect whether a detector relies on context (e.g., detects "keyboard" only when a monitor is present) vs. object appearance.
6. Estimate the FLOPs of a ResNet-50 backbone at 640×640 input vs. 1280×1280 — how does cost scale?

**Further reading.**

- Redmon et al., "You only look once" (CVPR 2016) and the YOLOv3/v4/v7/v8 lineage.
- Ren et al., "Faster R-CNN" (NeurIPS 2015); He et al., "Mask R-CNN" (ICCV 2017).
- Lin et al., "Focal loss for dense object detection" (ICCV 2017) — RetinaNet.
- Carion et al., "End-to-end object detection with transformers" (ECCV 2020) — DETR.
- Zhu et al., "Deformable DETR" (ICLR 2021); Zhang et al., "DINO" (ICLR 2023).
- Liu et al., "RT-DETR" (2024) — real-time transformer detector.
- Lin et al., "Microsoft COCO" (ECCV 2014); Everingham et al., "PASCAL VOC" (IJCV 2010).
- Zou et al., "Object detection in 20 years" (Proc. IEEE 2023) — comprehensive survey.

## 15. Additional Depth: Small Objects, Occlusion, and Deployment

### 15.1 Small object detection

Small objects (e.g., < 32×32 px on COCO) are hard because (a) few pixels carry little appearance information, (b) downsampling in backbones erases them, (c) few anchors/proposals land on them. Countermeasures:

- **Higher input resolution**: 1280+ px inputs help but cost quadratically in compute for CNNs.
- **Feature pyramid levels**: P2/P3 strides (4, 8) preserve small-object features; standard FPN starts at stride 4 already but deeper strides lose them.
- **Query-based detection**: DETR-style learned queries attend globally — less reliant on anchor density at small scales.
- **Copy-paste augmentation**: paste segmented object instances onto training images at small scales — effective and cheap.
- **Super-resolution preprocessing**: upscale small regions before detection — trade-off in artifacts vs. detail.

COCO reports AP specifically for small/medium/large objects — small-object AP is typically 10–20 points below overall AP even for strong detectors.

### 15.2 Occlusion handling

Partial occlusion violates the "object looks like training" assumption. Approaches:

- **Amodal detection**: predict the full extent of occluded objects (amodal bounding boxes/masks) — requires datasets with amodal annotations (COCO-A, KINS for autonomous driving).
- **Part-based models**: detect visible parts and reason about occluded wholes — classical DPM idea, revived in some transformer detectors.
- **Temporal cues**: in video, track objects through occlusion using motion/appearance prediction (tracking-by-detection with re-identification).
- **Multi-frame aggregation**: fuse detections across frames where different parts are visible.

### 15.3 Deployment engineering

- **Quantization**: INT8 post-training quantization (PTQ) or quantization-aware training (QAT) shrinks models 4× with ~1% mAP loss on modern detectors.
- **Pruning and distillation**: remove redundant channels/attention heads; distill a large teacher (e.g., RT-DETR-X) into a small student.
- **TensorRT / ONNX Runtime / OpenVINO**: operator fusion, layer precision selection, and graph optimization give 2–5× speedups on the same hardware.
- **Edge constraints**: Jetson Orin-class devices run YOLOv8n/s at 30+ fps; sub-10 ms budgets (automotive ECUs) demand specialized architectures or FPGA/ASIC accelerators.
- **Temporal consistency**: video detectors flicker frame-to-frame; temporal smoothing, tracking integration, or recurrent architectures stabilize outputs — critical for downstream planning.

### 15.4 Dataset and evaluation realities

Benchmark mAP can be misleading: COCO's 80 classes are dominated by common objects; rare classes, unusual viewpoints, and out-of-distribution conditions degrade sharply. Long-tail recognition (LVIS, OpenImages with 600+ classes) exposes this — average precision on rare classes is often half that of frequent classes. Synthetic data (domain randomization in simulation) helps but introduces a sim-to-real gap that must be closed with real data fine-tuning.

## 16. Additional Worked Examples and Pseudocode

### 16.1 Worked example: anchor generation

For a 640×640 input with FPN strides {8, 16, 32}, anchors per location = 3 scales × 3 aspect ratios = 9. Locations per level: 80×80 + 40×40 + 20×20 = 8400 locations → 75,600 anchors. Most are background — the extreme foreground/background imbalance (often >1000:1) is why focal loss exists.

### 16.2 Pseudocode: one-stage detection head

```
# Feature pyramid P3-P7, each with detection head
for level in pyramid:
    cls_logits = conv_cls(level_feat)    # (B, num_classes*anchors, H, W)
    box_deltas = conv_reg(level_feat)    # (B, 4*anchors, H, W)
    # decode deltas to boxes via anchor offsets
    boxes = decode(box_deltas, anchors)
# concatenate all levels, sigmoid cls scores
# training: assign GT to anchors by IoU/center rules, compute focal loss + box loss
# inference: sigmoid scores → NMS (or learned NMS / DETR set prediction)
```

### 16.3 Worked example: IoU threshold effect on AP

Two detectors with identical ranking but different box quality: Detector A produces tight boxes (IoU 0.6 avg), Detector B loose boxes (IoU 0.4 avg). At mAP@0.5 both get credit; at mAP@[0.5:0.95] B loses credit at thresholds 0.45+ — explaining why COCO mAP separates them while PASCAL mAP@0.5 doesn't. This is why modern detectors optimize GIoU/CIoU losses, not just L1.

### 16.4 Pseudocode: NMS-free set prediction (DETR-style)

```
# queries: learned embeddings (100 object queries)
# transformer decoder: queries attend to image features
# output: 100 (class_scores, boxes) predictions
# Hungarian matching assigns GT to queries for training
# inference: argmax class per query, filter by confidence — no NMS
```

### 16.5 Dataset statistics and class imbalance

COCO train2017: ~118k images, ~860k instances, 80 categories. Person is most frequent (~262k instances), toaster rarest (~200). Long-tail: top-10 classes account for ~50% of instances. This imbalance drives focal loss, class-balanced sampling, and the gap between benchmark AP and real-world rare-class performance.

### 16.6 Confidence calibration for deployment

Benchmark mAP ranks detections but says nothing about whether a 0.9 confidence means "90% likely correct." For safety-critical deployment (autonomous driving, medical triage), calibration matters: temperature scaling on validation logits, or Dirichlet calibration for the full distribution. A detector reporting 0.95 confidence on 100 frames should be wrong ~5 times — verifying this empirically is a standard pre-deployment check. Modern detectors (DETR, YOLOv8+) are reasonably calibrated out of the box; older models often need explicit calibration.

### 16.7 Multi-modal and open-vocabulary extensions

Detection is increasingly fused with language and other modalities: Grounding DINO accepts text prompts ("find the fire hydrant") for open-vocabulary detection; GLIP pretrains on phrase-grounding data for phrase-level localization; multimodal detectors combine RGB with depth, thermal, or radar for robustness in adverse conditions. Audio-visual and text-conditioned detection extend the paradigm further — the detector becomes a general-purpose visual reasoner rather than a fixed-vocabulary classifier.

## 17. Summary

Object detection evolved from Haar cascades and HOG+SVM through R-CNN/Faster R-CNN (two-stage) and YOLO/SSD (one-stage) to transformer detectors (DETR) and open-vocabulary models (OWL-ViT, GLIP). Modern systems achieve real-time performance with high accuracy on standard benchmarks. Challenges remain in small objects, occlusion, domain shift, and edge deployment — critical for autonomous vehicles, surveillance, and robotics.
