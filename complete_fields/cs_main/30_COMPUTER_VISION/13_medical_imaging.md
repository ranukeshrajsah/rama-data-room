---
id: cv-13
title: "Medical Imaging and Computational Pathology"
domain: computer_vision
subdomain: medical_imaging
abstract: "Medical imaging applies computer vision to clinical data — radiology (X-ray, CT, MRI), pathology (histology slides), ophthalmology, dermatology. This treatise covers medical image characteristics (modalities, noise, artifacts), segmentation (organ, tumor, lesion), detection and classification (disease diagnosis), registration (multi-modal alignment), 3D reconstruction from slices, computer-aided diagnosis, regulatory considerations (FDA approval), and the unique challenges of medical data (limited labels, class imbalance, interpretability requirements)."
keywords: [medical imaging, radiology, pathology, computer-aided diagnosis, medical image segmentation, tumor detection, CT, MRI, histopathology, FDA]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Litjens et al. 2017 survey, Shen et al. 2017 deep learning in medical imaging, Esteva et al. 2017 dermatologist-level classification, Litjens et al. 2019 state of AI in pathology]
evidence_class: widely_accepted_practice
related: [cv-03, cv-04, cv-05, cv-08]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/13_medical_imaging.md
document_type: document
last_reviewed: 2026-11-25
---

# Medical Imaging and Computational Pathology

## 1. Medical Imaging Modalities

Medical imaging captures internal anatomy — non-invasive diagnosis, treatment planning, monitoring:

- **X-ray**: 2D projection of X-ray attenuation — fast, cheap, low dose; chest X-rays for pneumonia, fractures.
- **CT (Computed Tomography)**: X-ray slices reconstructed into 3D — cross-sectional anatomy; excellent bone/soft tissue contrast.
- **MRI (Magnetic Resonance Imaging)**: magnetic fields + radio waves — superior soft tissue contrast; brain, musculoskeletal, cardiac.
- **Ultrasound**: sound waves — real-time, portable, no radiation; fetal imaging, cardiac, abdominal.
- **PET/SPECT**: nuclear medicine — metabolic activity; oncology staging, neurology.
- **Mammography**: specialized X-ray for breast cancer screening.
- **Histopathology**: microscope slides of tissue biopsies — gold standard for cancer diagnosis.
- **Dermatology**: clinical photographs of skin lesions.
- **Ophthalmology**: fundus photography, OCT (optical coherence tomography) — retinal imaging.
- **Endoscopy**: internal organ imaging — GI tract, lungs.

Each modality has unique characteristics: noise, artifacts, resolution, contrast mechanisms — requiring specialized processing.

## 2. Medical Image Characteristics

### 2.1 Data properties

- **High resolution**: pathology slides gigapixel-scale (100k×100k pixels) — whole slide imaging (WSI).
- **3D volumes**: CT/MRI produce volumetric data (256³ to 512³ voxels) — 3D CNNs, slice-by-slice processing.
- **Class imbalance**: lesions/tumors rare vs. normal tissue — extreme imbalance common.
- **Limited labels**: expert annotation expensive, inter-observer variability.
- **Domain shift**: different scanners, protocols, institutions — models trained at one hospital fail at another.
- **Artifacts**: motion, metal, noise, reconstruction artifacts — degrade image quality.

### 2.2 Annotation challenges

- **Pixel-level segmentation**: tumor boundaries require expert pathologist/radiologist annotation — hours per case.
- **Weak labels**: image-level diagnosis known but not localization — multiple instance learning.
- **Inter-observer variability**: radiologists disagree on subtle findings — label noise.

## 3. Medical Image Segmentation

Delineate structures: organs, tumors, lesions, anatomical regions.

### 3.1 Architectures

- **U-Net** (Ronneberger et al. 2015): encoder-decoder with skip connections — revolutionized medical segmentation; still dominant for limited data.
- **nnU-Net**: self-configuring U-Net variant — automatically adapts to dataset; state-of-art on many benchmarks without manual tuning.
- **V-Net**: 3D U-Net variant for volumetric data.
- **Attention U-Net, UNet++**: improved skip connections, nested architectures.
- **Transformer segmentation**: Swin-UNet, TransUNet, nnFormer — attention captures long-range dependencies.
- **SAM/MedSAM**: Segment Anything adapted for medical — promptable segmentation, zero-shot generalization.

### 3.2 Applications

- **Organ segmentation**: liver, lungs, heart, brain structures — prerequisite for quantification.
- **Tumor segmentation**: delineate tumors for treatment planning, response assessment.
- **Lesion segmentation**: brain lesions (MS), lung nodules, liver lesions.
- **Cell segmentation**: nuclei, cells in histopathology — instance segmentation.
- **Vessel segmentation**: retinal vessels, coronary arteries — topology preservation critical.

### 3.3 Evaluation

- **Dice coefficient**: 2|A∩B| / (|A|+|B|) — overlap metric, standard for segmentation.
- **IoU**: intersection over union.
- **Hausdorff distance**: boundary distance — penalizes outliers.
- **Surface distance metrics**: average/robust surface distance.

## 4. Medical Image Classification and Detection

### 4.1 Disease classification

Classify images as normal/abnormal or specific diseases:

- **Chest X-ray**: pneumonia, tuberculosis, COVID-19 detection.
- **Dermatology**: skin cancer classification — Esteva et al. (2017) showed dermatologist-level performance on skin lesion classification.
- **Retinal imaging**: diabetic retinopathy grading, glaucoma detection.
- **Pathology**: cancer vs. normal, tumor grading, subtype classification.

### 4.2 Object detection

Detect lesions, nodules, fractures:

- **Lung nodule detection**: CT scans — early lung cancer screening.
- **Mammography**: microcalcifications, masses — breast cancer screening.
- **Cell detection**: count cells, detect mitosis in histopathology.

### 4.3 Architectures

- **CNNs**: ResNet, DenseNet pretrained on ImageNet → fine-tune on medical data.
- **3D CNNs**: for volumetric CT/MRI — 3D ResNet, V-Net.
- **Vision transformers**: ViT, Swin Transformer — state-of-art on some benchmarks.
- **Multiple instance learning**: weakly-supervised — bag of patches → bag label.

## 5. Medical Image Registration

Align images from different times, modalities, or patients:

- **Rigid registration**: rotation + translation — align same anatomy across scans.
- **Affine registration**: + scaling, shearing.
- **Deformable registration**: non-linear warps — account for anatomical differences.
- **Multi-modal registration**: align CT to MRI, PET to CT — different contrast mechanisms.
- **Applications**: longitudinal studies (tumor growth), image-guided surgery, atlas-based segmentation.

Methods: intensity-based (mutual information), feature-based, deep learning (VoxelMorph, TransMorph).

## 6. Computer-Aided Diagnosis (CAD)

AI assists clinicians, doesn't replace:

- **Second reader**: flag suspicious regions for radiologist review — reduces missed findings.
- **Triage**: prioritize urgent cases — stroke detection in CT, pulmonary embolism.
- **Quantification**: tumor volume, lesion burden — objective measurements.
- **Screening**: population-level screening (mammography, diabetic retinopathy).

### Regulatory landscape

FDA regulates medical AI as medical devices — requires clinical validation, prospective trials for high-risk applications. CE marking in Europe. Most approved systems are assistive (CAD), not autonomous diagnosis.

## 7. Computational Pathology

Histopathology — microscopy of tissue biopsies — gold standard for cancer diagnosis:

### 7.1 Whole slide imaging (WSI)

Gigapixel images (100k×100k pixels) — scanning entire tissue section at high magnification. Challenges: massive size, multi-scale (different magnifications), stain variation.

### 7.2 Tasks

- **Cancer detection**: distinguish tumor from normal tissue — slide-level classification.
- **Tumor grading**: grade aggressiveness (Gleason score for prostate, Nottingham for breast).
- **Subtype classification**: cancer subtypes with different prognoses.
- **Biomarker prediction**: predict molecular markers (HER2, ER/PR) from morphology — reduces need for expensive assays.
- **Prognosis**: predict patient outcomes from histology.

### 7.3 Approaches

- **Multiple instance learning (MIL)**: slide = bag of patches, patch-level features → slide-level prediction. Standard for WSI.
- **Attention MIL**: learn which patches are diagnostic — interpretability.
- **Foundation models**: UNI, CONCH, Virchow — pretrained on millions of pathology images; state-of-art features.
- **Spatial transcriptomics**: combine histology with gene expression — emerging field.

## 8. Unique Challenges in Medical AI

- **Data scarcity**: annotated medical data limited — federated learning, self-supervised pretraining help.
- **Class imbalance**: rare diseases, small lesions — focal loss, oversampling, anomaly detection.
- **Interpretability**: clinicians need explanations — saliency maps, attention visualization, uncertainty quantification.
- **Generalization**: models fail on unseen scanners, institutions, patient populations — domain adaptation critical.
- **Regulatory**: FDA/CE approval requires prospective clinical validation — deployment slow.
- **Bias**: training data skewed toward certain demographics — performance disparities across populations.
- **Liability**: who is responsible for AI errors? — medico-legal questions unresolved.

## 9. Applications and Impact

- **Radiology workflow**: triage, second reader, automated measurements — reduce workload, improve consistency.
- **Pathology**: pre-screen slides, prioritize cases, assist diagnosis — address pathologist shortage.
- **Screening programs**: diabetic retinopathy, breast cancer, lung cancer — population-level impact.
- **Surgical planning**: 3D reconstruction, segmentation for planning.
- **Image-guided interventions**: real-time segmentation during surgery.
- **Drug discovery**: histology-based biomarkers for clinical trials.

## 10. Open Problems

- **Foundation models**: large pretrained models for medical imaging — emerging (RadImageNet, BiomedCLIP).
- **Multi-modal integration**: combine imaging + genomics + clinical data — holistic patient understanding.
- **Uncertainty quantification**: know when model is unsure — critical for clinical trust.
- **Fairness**: ensure equitable performance across demographics.
- **Real-world deployment**: bridge gap between research benchmarks and clinical practice.
- **Regulatory science**: develop frameworks for continuous learning, model updates.

## 11. Summary

Medical imaging applies computer vision to clinical data: segmentation (U-Net, nnU-Net), classification, detection, registration, and computational pathology. Deep learning has achieved dermatologist-level skin cancer classification and aids radiology/pathology workflows. Unique challenges — limited labels, class imbalance, interpretability requirements, regulatory approval, domain shift — distinguish medical AI from general vision. The field is moving toward foundation models, multi-modal integration, and clinically validated deployment.

## 12. Formal Foundations

### 12.1 Segmentation metrics

For binary masks A (prediction) and B (ground truth), the Dice coefficient is:

Dice = 2|A ∩ B| / (|A| + |B|)

Dice is the F1 score of pixels; it equals 1 for perfect overlap and degrades gracefully for small objects (unlike pixel accuracy, which is dominated by the abundant background class — a model predicting 'all background' can score 99% pixel accuracy while missing every lesion). The relationship Dice = 2·IoU/(1+IoU) means the two metrics rank models nearly identically; report Dice for segmentation papers (community convention) and IoU when interfacing with detection literature. Hausdorff distance measures the maximum boundary deviation — sensitive to single-pixel outliers, which is why the *robust* variant (95th percentile) is preferred clinically: a tumor segmentation with one spurious far-away voxel should not be scored as catastrophic.

### 12.2 Class imbalance and loss design

Medical datasets routinely exhibit 1:1000 imbalance (lesion pixels vs. background). Standard mitigations compose: (a) loss reweighting — weighted cross-entropy or Dice loss, which is inherently scale-invariant; (b) sampling — oversample positive patches or use hard-example mining; (c) objective design — Tversky loss generalizes Dice with asymmetric penalties (α·FP + β·FN)/(TP + α·FP + β·FN), letting clinicians penalize false negatives (missed tumor) more heavily than false positives; (d) two-stage pipelines — coarse detector proposes regions of interest, fine segmenter operates only there, reducing the effective imbalance by orders of magnitude.

### 12.3 Multiple instance learning for weak labels

When only slide-level or image-level labels exist (common in pathology), MIL formalizes the bag B = {x_1..x_n} of patches with label Y ∈ {0,1}. The model learns instance scores s_i = g(f(x_i)) and aggregates via attention pooling:

z = Σ_i a_i · f(x_i),   a_i = exp(wᵀ tanh(V f(x_i))) / Σ_j exp(...)

ŷ = σ(W z). Attention weights a_i double as interpretability — high-attention patches localize the diagnostic region without pixel annotations. This is the standard paradigm for WSI analysis and for chest X-ray findings labeled only at image level.

## 13. nnU-Net: Self-Configuring Segmentation

nnU-Net's significance is procedural rather than architectural: it is a U-Net variant whose *entire configuration* — preprocessing (resampling to median spacing, intensity normalization per modality), patch size, batch size, network depth, loss weights, augmentation schedule, and post-processing — is derived automatically from dataset fingerprint statistics. The pipeline: (1) analyze dataset (image shapes, voxel spacings, label ratios, modality), (2) design a fixed rule-based plan (e.g., 3D if anisotropy small, patch size = median shape/1.6 clamped), (3) train 2–5-fold cross-validation ensembles, (4) select best configuration on validation. The result: out-of-the-box state-of-art on most medical segmentation benchmarks (KiTS kidney tumors, LiTS liver lesions, BraTS brain tumors) without per-dataset tuning. The lesson for practitioners: in data-scarce domains, robust engineering (proper resampling, strong augmentation, ensembling, careful validation splits by *patient* not by slice) outperforms architectural novelty. Always split train/val/test by patient ID — random slice splits leak anatomy across sets and inflate metrics by 5–15 Dice points.

## 14. Worked Example: Brain Tumor Segmentation Pipeline

Task: segment enhancing tumor (ET), tumor core (TC), whole tumor (WT) in multimodal MRI (BraTS-style: T1, T1ce, T2, FLAIR).

1. **Preprocessing**: register all modalities to SRI24 atlas (rigid + affine), resample to 1 mm³ isotropic, skull-strip, normalize each modality to zero mean/unit variance per volume.
2. **Model**: 3D nnU-Net (residual encoder, instance norm, deep supervision) on 128³ patches, batch 2, trained ~1000 epochs with Dice + CE loss, heavy augmentation (rotation, scaling, gamma, mirror, elastic).
3. **Training details**: 5-fold patient-level CV; deep supervision adds auxiliary losses at decoder scales; deep supervision stabilizes gradient flow for the deepest layers.
4. **Inference**: sliding-window with 50% overlap, Gaussian-weighted patch fusion, test-time augmentation (8 flips/rotations averaged).
5. **Post-processing**: keep largest connected component per class; fill holes.
6. **Evaluation**: report Dice and 95% Hausdorff per class on held-out test; typical strong models reach ~0.85–0.90 Dice for WT, lower (~0.75–0.80) for the small ET region — small-structure metrics dominate clinical concern.

## 15. Clinical Deployment and Regulatory Pathways

FDA-cleared AI radiology devices (e.g., chest X-ray triage, diabetic retinopathy screening, CT lung nodule detection, intracranial hemorrhage alerts) share a pattern: they are **assistive** — flagging or prioritizing for clinician review — rather than autonomous diagnostic devices. Regulatory pathways: 510(k) clearance (predicate-based, most common), De Novo (novel low-moderate risk), PMA (high risk, rare). Requirements include: locked algorithm or predetermined change control plan, clinical validation on multi-site data, labeling that specifies intended use and limitations, and post-market surveillance. Europe uses the MDR/IVDR framework with notified-body conformity assessment; the UK has UKCA marking. Key practical implications: (a) training on public benchmarks (CheXpert, MIMIC-CXR) does not substitute for prospective clinical validation; (b) 'continuous learning' in deployed devices requires regulatory pre-specification; (c) dataset shift between sites is the dominant real-world failure — federated learning and site-specific fine-tuning with privacy preservation are active research areas; (d) the clinician-AI interaction design (how flags are displayed, override mechanisms, alert fatigue) is as consequential as model accuracy.

## 16. Comparison: Medical vs. Natural Image Vision

| Aspect | Natural images | Medical images |
|--------|---------------|----------------|
| Label cost | Crowdsourced, cheap | Expert-only, expensive (hours/case) |
| Class balance | Roughly manageable | Extreme (1:1000+) |
| Resolution | 0.1–2 MP | Up to gigapixel (WSI) or 3D volumes |
| Interpretability need | Nice-to-have | Required for clinical trust |
| Failure cost | Annoyance | Patient harm, liability |
| Domain shift | Moderate | Severe (scanner/protocol/site) |
| Regulation | None | FDA/CE, prospective trials |
| Data access | Public datasets abundant | Privacy (HIPAA/GDPR), siloed |

## 17. Exercises

1. **Derivation**: Show Dice = 2IoU/(1+IoU) and explain why Dice saturates less severely than IoU for small objects. Compute both for |A|=|B|=100 voxels with |A∩B|=80.
2. **Design**: A chest X-ray dataset has 50,000 normals and 500 positives. Propose a training strategy (loss, sampling, architecture) that achieves sensitivity >95% at acceptable specificity, justifying each choice.
3. **Analysis**: Explain why patient-level (not slice-level) train/test splitting is mandatory for CT/MRI studies, and estimate the metric inflation from random splitting on a 300-patient dataset.
4. **Critical**: A vendor claims 'Dermatologist-level accuracy' on skin lesion classification based on a single-center retrospective study. List five methodological gaps that would prevent FDA clearance and explain each.
5. **Implementation**: Write pseudocode for attention-MIL over a WSI: patch extraction at 20×, feature encoder, attention pooling, slide-level BCE loss, and attention-map visualization.
6. **Compare**: Contrast Tversky loss (α=0.3, β=0.7) vs. Dice loss for tumor segmentation where false negatives are clinically costlier — derive the effective penalty ratio.
7. **Ethics**: A hospital deploys an AI triage model trained predominantly on one demographic. Describe three mechanisms by which performance disparities could arise and two auditing procedures to detect them pre-deployment.

## 18. Further Reading

- Ronneberger et al., "U-Net: Convolutional Networks for Biomedical Image Segmentation" (MICCAI 2015).
- Isensee et al., "nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation" (Nature Methods 2021).
- Litjens et al., "A survey on deep learning in medical image analysis" (Medical Image Analysis 2017); Shen et al., "Deep learning in medical image analysis" (Annual Review of Biomedical Engineering 2017).
- Esteva et al., "Dermatologist-level classification of skin cancer with deep neural networks" (Nature 2017).
- Campanella et al., "Clinical-grade computational pathology using weakly supervised deep learning on whole slide images" (Nature Medicine 2019).
- Ma et al., "Segment anything in medical images" (Nature Communications 2024) — MedSAM.
- Vorontsov et al., "Virchow" / Chen et al., "UNI" / Lu et al., "CONCH" — pathology foundation models.
- FDA guidance documents on AI/ML-based SaMD and clinical decision support.

## 19. 3D Reconstruction, Registration, and Quantitative Imaging

Volumetric modalities (CT, MRI) introduce a third spatial dimension that changes both modeling and evaluation. Architecturally, 3D CNNs replace 2D kernels with 3D kernels at the cost of cubic compute growth — mitigated by anisotropic kernels (e.g., 3×3×1 for near-2D slices), patch-based training, and nnU-Net's automatic 2D-vs-3D plan selection. Registration aligns volumes across time (tumor growth), modality (CT↔MRI for PET attenuation correction), or subject (atlas-based segmentation): rigid/affine transformations handle global alignment; deformable registration (VoxelMorph and successors) learns dense displacement fields via unsupervised image-similarity losses — mutual information for multi-modal pairs where intensity meanings differ. Quantitative imaging extends beyond segmentation to biomarker extraction: lesion volume trajectories, radiomics features (handcrafted texture/shape descriptors fed to classical ML), and increasingly deep radiomics where CNN embeddings predict molecular subtypes directly from images — a pathway that could reduce invasive biopsy dependence but demands rigorous external validation because radiomics features are notoriously sensitive to scanner and reconstruction parameters.

## 20. Privacy, Data Sharing, and Collaborative Training

Medical imaging data is among the most regulated data classes: HIPAA (US), GDPR (EU), and institutional review boards govern collection, de-identification, and cross-border sharing. Practical consequences: public datasets (CheXpert, MIMIC-CXR, TCIA collections, BraTS, KiTS) undergo varying de-identification rigor; federated learning lets institutions train jointly without sharing pixels (only gradients or model updates) but introduces its own challenges — non-IID data across sites, communication cost, and the risk of gradient-inversion attacks that can partially reconstruct training images. Differential privacy adds calibrated noise to updates at further utility cost. Self-supervised pretraining on unlabeled in-hospital data (masked autoencoders, contrastive learning on unlabeled volumes) is currently the most practical way to exploit large private corpora: learn representations locally, share only the pretrained encoder — though even encoder weights can leak some dataset information, so contractual and technical safeguards both matter.

## 21. Failure Analysis and Clinical Safety

Systematic failure analysis distinguishes medical AI from benchmark-driven vision. Distribution-shift failures dominate: a model validated at academic medical centers degrades at community hospitals using different scanners, protocols, or patient populations — mitigation requires prospective multi-site validation and explicit monitoring of performance by subgroups. Shortcut learning is pervasive: models exploit dataset artifacts (hospital-specific markers burned into image corners, scanner-model watermarks, laterality markers) rather than pathology; detection requires counterfactual tests (crop artifacts, test across sites). Overconfidence is dangerous in triage: models must output calibrated probabilities and abstain below thresholds, since a confidently wrong 'normal' delays care. Finally, automation bias — clinicians over-trusting AI suggestions — is a human-factors problem requiring interface design (show uncertainty, require explicit agreement) as much as model improvement. These concerns explain why the highest-performing research models are not automatically the safest clinical tools.
