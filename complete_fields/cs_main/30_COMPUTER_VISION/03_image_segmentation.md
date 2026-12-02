---
id: cv-03
title: "Image Segmentation: From Thresholding to Deep Learning"
domain: computer_vision
subdomain: segmentation
abstract: "Image segmentation partitions images into meaningful regions — objects, surfaces, semantic categories. This treatise covers classical methods (thresholding, edge-based, region growing, clustering, graph cuts), mid-level approaches (superpixels, normalized cuts), semantic and instance segmentation with deep learning (FCN, U-Net, Mask R-CNN, transformers like SAM), panoptic segmentation, weakly/supervised methods, evaluation metrics (IoU, boundary F-score), and applications in medical imaging, autonomous driving, and scene understanding."
keywords: [image segmentation, semantic segmentation, instance segmentation, panoptic segmentation, U-Net, Mask R-CNN, SAM, superpixels, graph cuts, thresholding]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Szeliski Computer Vision, Ronneberger et al. 2015 U-Net, He et al. 2017 Mask R-CNN, Kirillov et al. 2019 PANet, Long et al. 2015 FCN, Kirillov et al. 2023 SAM]
evidence_class: widely_accepted_practice
related: [cv-02, cv-04, cv-12]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/03_image_segmentation.md
document_type: document
last_reviewed: 2026-11-25
---

# Image Segmentation: From Thresholding to Deep Learning

## 1. What Is Segmentation?

Segmentation partitions an image into regions — pixels grouped by similarity or belonging to same object/category. It is a fundamental vision task: prerequisite for recognition (segment then classify), measurement (area, shape), and understanding (scene parsing). Three levels:

- **Semantic segmentation**: assign each pixel a class label (road, sky, car, person) — all cars same class regardless of instance.
- **Instance segmentation**: distinguish individual objects — each car separate mask even if same class.
- **Panoptic segmentation**: unified — stuff classes (sky, road — amorphous regions) + thing classes (cars, people — countable instances).

## 2. Classical Segmentation

### 2.1 Thresholding

Separate foreground/background by intensity:

- **Global threshold**: single value — works for bimodal histograms (Otsu's method finds optimal threshold automatically).
- **Adaptive threshold**: local thresholds vary across image — handles uneven lighting.
- **Multi-threshold**: multiple levels for multiple classes.

Limitations: assumes uniform intensity, fails with complex textures/gradients.

### 2.2 Edge-based segmentation

Detect edges → close contours → regions enclosed are segments. Canny edge detector + contour following. Problems: edge gaps, noise, texture edges mistaken for boundaries.

### 2.3 Region-based methods

- **Region growing**: start from seed pixels, add similar neighbors — needs seeds, sensitive to parameters.
- **Region splitting/merging** (quadtree): recursively split heterogeneous regions, merge similar adjacent — top-down approach.
- **Watershed**: treat image as topography, flood from markers — good for touching objects (cells, coins) but over-segments without markers.

### 2.4 Clustering-based

Group pixels by feature similarity (color, texture, position):

- **K-means**: cluster pixel features — simple but fixed cluster count.
- **Gaussian mixture models**: probabilistic clustering.
- **Graph-based**: pixels as nodes, edges weighted by similarity — normalized cuts, spectral clustering.

### 2.5 Graph cuts

Formulate segmentation as energy minimization: minimize boundary length + data cost. Graph cuts solve via max-flow/min-cut — globally optimal for submodular energies. Interactive segmentation (user scribbles foreground/background) — GrabCut extends to automatic initialization.

## 3. Mid-Level: Superpixels

Superpixels group pixels into perceptually meaningful regions (SLIC — Simple Linear Iterative Clustering). Reduce computation by 10-100× while preserving boundaries. Used as preprocessing for recognition, tracking, and as input to deep networks (some architectures segment superpixels then classify).

## 4. Deep Learning Segmentation

### 4.1 Fully convolutional networks (FCN)

Long et al. (2015): replace fully-connected layers with convolutions → dense pixel-wise predictions. Key insight: classification networks can be repurposed for segmentation. Skip connections combine low-level detail with high-level semantics. Foundation of modern segmentation.

### 4.2 Encoder-decoder architectures

- **U-Net** (Ronneberger et al. 2015): symmetric encoder-decoder with skip connections — preserves spatial detail while capturing context. State-of-art for medical imaging (limited data). Still widely used.
- **DeepLab**: atrous (dilated) convolutions expand receptive field without losing resolution; ASPP (atrous spatial pyramid pooling) captures multi-scale context.
- **PSPNet**: pyramid pooling for global context.
- **Feature pyramid networks (FPN)**: multi-scale features for detecting objects at different sizes.

### 4.3 Instance segmentation

- **Mask R-CNN** (He et al. 2017): extends Faster R-CNN — adds mask prediction branch. State-of-art instance segmentation ~2017-2020.
- **PANet**: bottom-up path augmentation for better feature propagation.
- **CondInst, BlendMask**: lighter-weight alternatives.
- **Query-based (transformer)**: DETR-style — object queries predict boxes + masks directly; Mask2Former, Mask DINO — unified architectures.

### 4.4 Panoptic segmentation

- **Panoptic-DeepLab**: semantic + instance in one framework.
- **Panoptic-FPN**: extends Mask R-CNN + semantic branch.
- **OneFormer, Mask2Former**: unified transformer approaches — single model for semantic/instance/panoptic.

### 4.5 Foundation models: SAM

Segment Anything Model (Kirillov et al. 2023): trained on 1B+ masks — promptable segmentation (point, box, text prompts). Zero-shot generalization to new domains. Foundation model paradigm — like GPT for segmentation. Variants: SAM 2 (video), MobileSAM (efficient), MedSAM (medical).

## 5. Training and Supervision

### 5.1 Supervised segmentation

Requires pixel-level annotations — expensive (hours per image). Datasets: PASCAL VOC, MS COCO (semantic/instance), Cityscapes (urban scenes), ADE20K (scene parsing), medical datasets.

### 5.2 Weakly supervised

- **Image-level labels**: only know image contains class X — CAM (class activation maps) localize, then refine.
- **Bounding boxes**: segment within box — BoxSup, SDI.
- **Scribbles**: partial annotations — regularization fills gaps.
- **Points**: click-based annotation — extremely cheap labeling.

### 5.3 Self-supervised and unsupervised

- **Contrastive learning**: learn representations without labels — then fine-tune with few labels.
- **Masked autoencoders**: reconstruct masked patches — learn features.
- **Unsupervised segmentation**: IIC (invariant information clustering), DeepCluster — group similar pixels without labels.

## 6. Evaluation

- **IoU (Intersection over Union)**: |pred ∩ gt| / |pred ∪ gt| — standard metric. mIoU = mean across classes.
- **Boundary F-score**: boundary alignment — penalizes blobby predictions.
- **Pixel accuracy**: simple but misleading with class imbalance.
- **PQ (Panoptic Quality)**: panoptic segmentation metric combining recognition + segmentation quality.
- **AP (Average Precision)**: for instance segmentation — detection-style metric.

## 7. Applications

- **Medical imaging**: tumor segmentation, organ delineation — U-Net dominates; SAM variants emerging.
- **Autonomous driving**: road, lane, pedestrian, vehicle segmentation — critical for safety.
- **Satellite/remote sensing**: land cover classification, change detection.
- **Industrial inspection**: defect segmentation in manufacturing.
- **Agriculture**: crop/weed segmentation for precision farming.
- **Video editing**: background removal, rotoscoping — SAM makes interactive editing easy.
- **AR/VR**: scene understanding, occlusion handling.

## 8. Open Problems

- **Annotation cost**: pixel-level labeling expensive — weakly/self-supervised methods needed.
- **Fine-grained boundaries**: hair, fur, thin structures — still challenging.
- **Domain shift**: models trained on one domain fail on another — domain adaptation.
- **Real-time**: high-resolution segmentation on edge devices — efficiency.
- **Open-world**: segment unknown objects — SAM helps but classification still needed.
- **3D segmentation**: extend to point clouds, meshes — related to 3D vision.

## 9. Formal Problem Formulation

### 9.1 Definitions

Let I: Ω → ℝ^d be an image on domain Ω ⊂ ℝ². A **segmentation** is a partition of Ω into disjoint regions {R_1, ..., R_K} such that ∪ R_k = Ω and R_i ∩ R_j = ∅ for i ≠ j. Equivalently, it assigns each pixel p a label L(p) ∈ {1, ..., K}.

Three canonical tasks sit on a spectrum of granularity:

- **Semantic segmentation**: every pixel gets a class label ("road", "car") — instances of the same class merge.
- **Instance segmentation**: each pixel gets (class, instance ID) — two cars are two regions.
- **Panoptic segmentation**: "stuff" classes (sky, road — amorphous, uncountable) get semantic labels; "things" classes (car, person — countable objects) get instance labels. Defined formally by Kirillov et al. (2019) as a unification where PQ = SQ × RQ decomposes quality into segmentation quality and recognition quality.

### 9.2 Energy-based view of classical segmentation

Classical methods cast segmentation as energy minimization. The **Markov Random Field (MRF)** model assigns energy

E(L) = Σ_p D_p(L_p) + λ Σ_{p,q ∈ N} V(L_p, L_q)

where D_p is a data term (how well label L_p explains pixel p, e.g., color distance to class mean) and V is a smoothness/edge term (Potts model: V = 0 if L_p = L_q, else w). Minimizing this balances fidelity to local appearance against boundary smoothness. Graph cuts (Kolmogorov & Zabih) solve binary-label cases exactly via max-flow/min-cut; α-expansion handles multi-label approximately. The λ parameter is the classic knob: too small → noisy fragmentation; too large → regions bleed across true boundaries.

### 9.3 Normalized cuts and spectral clustering

Shi & Malik's **Normalized Cut** partitions a graph of pixels/superpixels by minimizing cut(A,B)/assoc(A,V) + cut(A,B)/assoc(B,V) — penalizing cuts that isolate small regions. The relaxation is solved via the eigenvectors of the normalized graph Laplacian; recursive bipartitioning yields a hierarchy. This elegantly handles the "small region" bias of plain min-cut and remains a strong baseline for interactive segmentation.

## 10. Deep Segmentation Architectures in Depth

### 10.1 Fully convolutional networks (FCN)

Long et al. (2015) replaced fully-connected classification layers with convolutions, turning classification nets into dense predictors. FCN-32s/16s/8s fuses coarse semantic features with finer spatial detail via skip connections. The key insight: translation equivariance of convolutions makes dense prediction natural — a 1×1 convolution is just per-pixel classification over learned features.

### 10.2 U-Net and the encoder–decoder with skips

U-Net (Ronneberger et al. 2015) pairs a contracting path (max-pool + conv) with an expanding path (up-conv + conv), concatenating encoder features to decoder features at each resolution. Skip connections restore spatial precision lost to pooling — critical for thin structures (vessels, membranes, cell boundaries). Its symmetric design and small training-data requirement made it the default for medical imaging; variants (Attention U-Net, nnU-Net's self-configuring pipeline) remain state-of-art on many medical benchmarks.

### 10.3 Mask R-CNN and instance segmentation

Mask R-CNN (He et al. 2017) extends Faster R-CNN with a parallel mask head predicting a binary mask per region proposal. The key trick is **RoIAlign**: instead of quantizing proposal coordinates to feature-map grid (RoIPool's rounding errors that blur masks), it samples features at exact floating-point locations via bilinear interpolation. Subsequent work (Cascade R-CNN, HTC, QueryInst) improved box/mask quality through cascaded refinement and mask scoring.

### 10.4 Vision transformers for segmentation

Segmenter, SegFormer, and MaskFormer adapt ViT backbones: patch tokens are decoded into dense masks via MLP decoders or masked-attention transformers. SegFormer pairs a hierarchical MiT encoder with a lightweight all-MLP decoder, achieving strong results without positional encodings. SETR showed plain ViT features work for segmentation when fine-tuned. The trade-off: transformers capture global context better than CNNs but demand more data and compute.

### 10.5 SAM and promptable segmentation

The **Segment Anything Model** (Kirillov et al. 2023) reframes segmentation as prompt-conditioned prediction: a ViT image encoder produces a dense embedding once; a lightweight mask decoder turns prompts (points, boxes, masks, text in SAM 2) into segmentation masks in real time. Trained on SA-1B (11M images, 1B masks), SAM generalizes zero-shot to new domains. Its limitations: it segments "objects" rather than semantic categories (a "car" prompt needs downstream classification), struggles with thin structures and shadow boundaries, and produces masks without understanding — foundation capability ≠ task solution.

## 11. Weakly and Semi-Supervised Segmentation

Annotation cost drives this subfield. **Weak supervision** uses image-level labels ("image contains tumor") via multiple-instance learning or CAM-based pseudo-labels (SEAM, Adv-CAM, PuzzleCAM). **Semi-supervised** methods exploit unlabeled data: consistency regularization (student/teacher with perturbations — FixMatch, UniMatch), pseudo-labeling with confidence thresholds, and contrastive learning. **Self-supervised pretraining** (DINO, MAE, SimCLR on images) then fine-tuning on small labeled sets closes much of the gap to fully supervised models — the dominant modern recipe when labels are scarce.

## 12. Worked Example: Computing IoU and PQ

Consider a ground-truth mask of a car (GT = 1000 px) and a prediction (P = 900 px) with intersection 800 px.

- IoU = 800 / (1000 + 900 − 800) = 800/1100 ≈ 0.727.
- Detection-style AP at IoU threshold 0.5: the prediction counts as a true positive if IoU ≥ 0.5.
- Panoptic Quality for a matched segment: SQ = Σ IoU / |TP|, RQ = |TP| / (|TP| + ½|FP| + ½|FN|), PQ = SQ × RQ — rewarding both boundary quality and detection completeness.

A common pitfall: pixel accuracy on imbalanced scenes. A model predicting "road" everywhere on a driving dataset can exceed 95% pixel accuracy while being useless — hence mIoU, not accuracy, is the reported metric.

## 13. Exercises and Further Reading

**Exercises.**

1. Write the Potts-model pairwise term for a 4-connected grid and explain why graph cuts require submodularity (V(0,0)+V(1,1) ≤ V(0,1)+V(1,0)).
2. Implement Otsu's thresholding: compute the between-class variance for all thresholds and pick the maximizer. Why is this optimal under the two-class Gaussian assumption?
3. A U-Net has 4 downsamplings. What is the spatial resolution of the bottleneck feature map for a 512×512 input, and how do skip connections restore it?
4. Explain why RoIAlign uses bilinear sampling at fractional coordinates instead of nearest-neighbor, and what artifact RoIPool's quantization causes at small object scales.
5. SAM produces three candidate masks per prompt with predicted IoU scores. When would you prefer the highest-IoU candidate vs. the smallest/hierarchical one?
6. Design an experiment to measure how much a segmentation model's mIoU degrades under domain shift (e.g., Cityscapes → rain). Which augmentation would you apply?

**Further reading.**

- Long, Shelhamer & Darrell, "Fully convolutional networks for semantic segmentation" (CVPR 2015).
- Ronneberger, Fischer & Brox, "U-Net" (MICCAI 2015); Isensee et al., "nnU-Net" (Nature Methods 2021).
- He et al., "Mask R-CNN" (ICCV 2017).
- Kirillov et al., "Panoptic segmentation" (CVPR 2019) and "Segment Anything" (ICCV 2023).
- Chen et al., "Encoder-decoder with atrous separable convolution for semantic image segmentation" (DeepLabv3+, ECCV 2018).
- Xie et al., "SegFormer" (NeurIPS 2021).
- Szeliski, *Computer Vision: Algorithms and Applications*, ch. on segmentation; Boykov & Kolmogorov, "An experimental comparison of min-cut/max-flow algorithms" (PAMI 2004).

## 14. Additional Depth: Metrics, Failure Modes, and Systems

### 14.1 Metric details and pitfalls

- **mIoU** averages per-class IoU equally — classes with few pixels count as much as dominant ones. Report both mIoU and per-class IoU to spot systematic failures.
- **Boundary F-score** (Martín et al.) measures boundary alignment within a tolerance distance — complements region-based IoU because two masks can have high IoU but poorly aligned boundaries (thick vs. thin predictions).
- **PQ decomposition**: PQ = SQ × RQ where SQ is mean IoU of matched segments and RQ combines detection precision/recall — a model can have high SQ (good masks) but low RQ (missed objects), diagnosing whether errors are localization or recognition.
- **Calibration of confidence**: for deployment, predicted mask quality scores should correlate with actual IoU — SAM's predicted IoU heads and modern mask-scoring heads (Mask Scoring R-CNN) address this.

### 14.2 Common failure modes

- **Thin structures**: vessels, wires, hair — a few pixels wide; downsampling in encoder destroys them; high-resolution inputs or dedicated boundary losses help.
- **Ambiguous boundaries**: shadow edges, depth discontinuities, transparency — appearance alone insufficient; geometric or temporal cues needed.
- **Class confusion under domain shift**: a model trained on daytime roads fails on wet/night scenes; test-time adaptation and diverse training data mitigate.
- **Instance merging**: touching objects of the same class merge into one region in semantic segmentation — instance methods or boundary-aware losses (e.g., discriminative loss, watershed on learned embeddings) separate them.
- **Overconfident hallucination**: foundation models produce plausible masks even where no object exists — always validate against task semantics.

### 14.3 Systems considerations

- **Resolution vs. memory**: a 2048×2048 image at FP16 with a ViT backbone can exceed GPU memory; sliding-window inference (with overlap blending) or hierarchical processing is required for gigapixel pathology/remote-sensing images.
- **Latency budget**: real-time segmentation (30 fps) typically needs ≤ 33 ms/frame — achievable with MobileNet/SegFormer-B0 backbones or distilled models; accuracy drops are the price.
- **Annotation tooling**: interactive segmentation (clicks/boxes → SAM masks → human correction) reduces labeling cost by 5–10× vs. polygon annotation — the practical path to large labeled datasets.
- **Active learning**: prioritize annotating images where model uncertainty (entropy, margin) is highest — measured improvements per label are substantially better than random sampling.

### 14.4 Beyond 2-D: segmentation in other modalities

- **3-D point clouds**: PointNet/PointNet++/Point Transformer segment lidar or RGB-D points; panoptic 3-D segmentation assigns semantic+instance labels to points.
- **Video**: per-frame masks flicker; temporal consistency via optical-flow propagation, tracking-by-detection (mask tracking), or video transformers (Tube-Link, Video K-Net) enforces coherence.
- **Medical volumes**: 3-D U-Nets segment CT/MRI volumes slice-consistent; anisotropic voxels require care in kernel design.

## 15. Additional Depth: Classical Methods in Detail

### 15.1 Thresholding methods beyond Otsu

- **Adaptive thresholding**: compute threshold per local neighborhood (mean or Gaussian-weighted) — handles uneven illumination; Sauvola's method adds local std-dev normalization, standard in document analysis.
- **Multi-Otsu**: extend to k classes by maximizing between-class variance across k−1 thresholds — useful for multi-level images.
- **Active contours (snakes)**: evolve a contour to minimize energy E = ∫ [α|C'|² + β|C''|² + E_image(C)] ds — balances smoothness against image gradients; classic for boundary refinement, largely superseded by deep methods for complex shapes.
- **Level sets**: implicit contour representation via signed distance function — handles topology changes (splitting/merging) naturally; used in medical segmentation refinements.

### 15.2 Superpixels in depth

Superpixels group pixels into perceptually meaningful atomic regions (~10–100× fewer than pixels) preserving boundaries. Algorithms:

- **SLIC** (Simple Linear Iterative Clustering): k-means in 5-D (x, y, L, a, b) space with spatial compactness constraint — fast, boundary-aware, the standard choice.
- **SEEDS**: entropy-based energy optimization — better boundary adherence, slower.
- **Graph-based (FH)**: Felzenszwalb–Huttenlocher greedy merge on pixel graph — near-linear time.

Uses: efficient graph-cut segmentation (nodes = superpixels not pixels), region proposals for detection, interactive segmentation primitives, and feature aggregation (pool CNN features within superpixels for segmentation without dense decoder).

### 15.3 Watershed and morphological segmentation

- **Watershed**: treat intensity as terrain, flood from markers — boundaries form at ridges; prone to over-segmentation without marker control or preprocessing.
- **Morphological operators**: erosion/dilation/opening/closing with structuring elements; top-hat transforms extract bright/dark features; standard for preprocessing (remove noise, fill holes) before segmentation.
- **Distance transform + watershed**: for touching objects (cells, coins), compute distance transform of binary mask, find local maxima as markers, watershed separates them — the standard cell-counting pipeline.

### 15.4 Interactive and prompt-based segmentation

- **GrabCut**: iterative graph-cut with user-provided foreground/background seeds — classic interactive method.
- **Random walker**: probabilistic segmentation from sparse seeds — solves harmonic function over graph.
- **SAM prompting**: point/box/mask prompts → mask decoder produces segmentation; SAM 2 extends to video with memory of previous masks. The practical impact: segmentation became an interactive tool rather than a batch pipeline.

## 16. Summary

Image segmentation evolved from thresholding and region growing through superpixels and graph cuts to deep learning: FCN enabled dense prediction, U-Net excelled at medical imaging, Mask R-CNN handled instances, and SAM provides promptable foundation-model segmentation. The field continues advancing on annotation efficiency, domain generalization, and real-time performance — critical for medical imaging, autonomous systems, and scene understanding.
