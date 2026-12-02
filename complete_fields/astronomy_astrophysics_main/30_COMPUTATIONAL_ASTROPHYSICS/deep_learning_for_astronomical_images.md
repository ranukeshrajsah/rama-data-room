---
domain_id: AA-30-517
title: Deep Learning for Astronomical Images
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/deep_learning_for_astronomical_images.md
document_type: document
last_reviewed: 2026-11-24
---

# Deep Learning for Astronomical Images

## Abstract

Deep learning — neural networks with many layers trained by gradient
descent — has revolutionized image analysis in astronomy, enabling
automated detection, segmentation, classification, and parameter
estimation directly from pixels. Convolutional neural networks (CNNs),
u-Net architectures, vision transformers, and generative models
(autoencoders, GANs, diffusion models) now handle tasks that were
previously impossible at survey scale: galaxy morphology classification,
strong-lens detection, source deblending, transient detection in
difference images, and denoising/reconstruction of astronomical images.
This treatise covers the foundations of deep learning for images
(convolution, pooling, normalization, loss functions), the major
architectures and their astronomical applications, training-data
challenges (simulation-based training, transfer learning, data
augmentation), uncertainty quantification, and the interpretability
problems that arise when CNNs learn instrumental artifacts rather than
astrophysics.

**Keywords:** deep learning, convolutional neural network, U-Net,
vision transformer, image segmentation, source detection, strong
lensing, galaxy morphology, transfer learning, autoencoder, diffusion
model

## 1. Definition and Scope

Deep learning for astronomical images applies neural networks with
multiple layers of learned feature extraction to pixel data. Unlike
classical ML (which requires hand-crafted features), deep networks
learn hierarchical representations directly from images. Applications:

- **Classification**: galaxy morphology, star vs. galaxy, transient
  type.
- **Segmentation**: pixel-level source detection, deblending,
  mask prediction.
- **Detection**: bounding-box or keypoint detection of objects
  (stars, galaxies, lensed arcs).
- **Regression**: predicting physical parameters (photometric
  redshift, stellar mass, lens mass) from images.
- **Generative modeling**: denoising, inpainting, super-resolution,
  simulation-to-observation translation.

## 2. Foundations of Deep Learning for Images

### 2.1 Convolutional Neural Networks (CNNs)

CNNs exploit spatial locality via convolutional filters:

    y_{i,j} = Σ_{k,l} w_{k,l} x_{i+k,j+l} + b

where w is a learned filter, x the input image, y the output feature
map. Key components:

- **Convolution**: shared weights across spatial positions;
  translation equivariance.
- **Pooling**: downsampling (max/average) for spatial hierarchy.
- **Activation functions**: ReLU, LeakyReLU, GELU, SiLU.
- **Normalization**: batch norm, layer norm, group norm.
- **Fully connected layers**: at the end for classification.

**Worked example — a simple CNN for galaxy classification.** Input:
128×128×3 image (g,r,i bands). Architecture: Conv(3→32, 3×3) +
ReLU + MaxPool(2×2) → Conv(32→64, 3×3) + ReLU + MaxPool →
Conv(64→128, 3×3) + ReLU + GlobalAvgPool → Dense(128→2) +
Softmax. Total parameters ~100k–1M; trains in minutes on GPU.

### 2.2 U-Net and encoder-decoder architectures

**U-Net** (Ronneberger et al. 2015) combines a contracting encoder
(downsampling) with an expanding decoder (upsampling), connected by
skip connections that preserve spatial detail. Dominates
segmentation tasks: source detection, deblending, mask prediction.

### 2.3 Vision Transformers (ViT)

Transformers apply self-attention to image patches:

    Attention(Q,K,V) = softmax(QK^T/√d_k)V

where Q,K,V are query, key, value matrices. ViTs capture long-range
dependencies but require more data than CNNs; increasingly used
for galaxy morphology (e.g., AstroCLIP, Galaxy Zoo transformers).

### 2.4 Generative models

- **Autoencoders**: compress images to latent space; used for
  denoising, anomaly detection, representation learning.
- **GANs**: generator-discriminator adversarial training; used for
  simulation-to-real translation, super-resolution.
- **Diffusion models**: iterative denoising; state-of-the-art for
  image generation; applied to astronomical image synthesis.
- **Normalizing flows**: invertible transformations for density
  estimation; used for likelihood-free inference.

## 3. Training Data: The Central Challenge

Deep learning requires large labeled datasets. Astronomy faces:

- **Limited labeled data**: expert labels are expensive; most
  surveys lack labels for all objects.
- **Simulation-reality gap**: models trained on simulations may fail
  on real data due to unmodeled systematics.
- **Class imbalance**: rare classes (lenses, exotic transients)
  have few examples.
- **Redshift/evolution**: object appearance changes with cosmic
  time.

**Solutions:**

- **Simulation-based training**: generate labeled training data
  with image simulators (e.g., GalSim for weak lensing, STIPS for
  star clusters, HST mock catalogs).
- **Transfer learning**: pretrain on ImageNet or other large
  datasets, fine-tune on astronomical data.
- **Data augmentation**: rotations, flips, noise injection, PSF
  variation, color jittering.
- **Self-supervised pretraining**: learn representations from
  unlabeled survey images (contrastive learning, masked autoencoders).
- **Citizen science labels**: Galaxy Zoo provides millions of
  human labels.

## 4. Major Astronomical Applications

### 4.1 Galaxy morphology classification

CNNs classify galaxies into Hubble types (elliptical, spiral,
irregular) or finer morphology parameters. Applications:

- **Galaxy Zoo DECaLS** (Walmsley et al. 2022): CNN trained on
  citizen-science labels classifies ~10 million galaxies.
- **Galaxy Zoo 2** (Willett et al. 2013): human labels + ML for
  detailed morphology.
- **HST/CANDELS morphology**: CNNs classify high-z galaxies.
- **SDSS DR17 morphology**: CNN classifiers for ~millions of
  galaxies.

### 4.2 Strong gravitational lensing

CNNs detect strongly lensed arcs and Einstein rings in imaging
surveys:

- **Collett (2015)**: CNN trained on simulated lenses achieves
  ~90% completeness at ~10% false-positive rate.
- **Metcalf et al. (2019)**: CNN + residual networks for lens
  detection in DES.
- **Space Warps**: citizen science + ML for lens finding.
- **LSST/Rubin preparation**: CNNs trained on simulated lens
  populations for the alert stream.

### 4.3 Source detection and deblending

Traditional source detection (SExtractor, DAOPHOT) struggles in
crowded fields and with extended sources. Deep learning:

- **Deblending**: U-Nets separate overlapping sources pixel-by-pixel.
- **Source detection in crowded fields**: CNNs detect faint sources
  below traditional thresholds.
- **Star cluster photometry**: CNNs for crowded-field photometry
  (e.g., in M31, Galactic center).

### 4.4 Transient detection

Difference imaging pipelines (ZTF, LSST) produce difference images
highlighting transients. Deep learning:

- **Real/bogus classification**: CNNs distinguish real transients
  from artifacts (cosmic rays, bad pixels, subtraction residuals).
- **Light-curve classification**: temporal CNNs/transformers
  classify supernovae, kilonovae, TDEs from multi-epoch data.
- **ALeRCE, ANTARES, FINK**: ML brokers for LSST alert
  classification.

### 4.5 Image reconstruction and enhancement

- **Denoising**: autoencoders, CNNs remove noise while preserving
  signal.
- **Super-resolution**: CNNs upsample low-resolution images
  (e.g., HST → JWST-like resolution).
- **Inpainting**: fill masked regions (e.g., saturated stars,
  cosmic-ray hits).
- **Simulation-to-real**: GANs/diffusion models translate simulated
  images to realistic observations for training-data augmentation.

### 4.6 Physical parameter estimation

CNNs regress physical parameters directly from images:

- **Photometric redshift**: CNNs predict z from multi-band images.
- **Stellar mass, SFR**: CNNs predict galaxy properties.
- **Lens mass profile**: CNNs infer lens parameters from lensed
  images.
- **Protoplanetary disk properties**: CNNs infer disk parameters
  from ALMA images.

## 5. Architectures and Their Use Cases

| Architecture | Use case | Examples |
|---|---|---|
| CNN (ResNet, EfficientNet) | Classification, regression | Galaxy morphology, photo-z |
| U-Net | Segmentation, deblending | Source detection, masks |
| Vision Transformer | Classification, detection | AstroCLIP, Galaxy Zoo |
| Autoencoder | Denoising, representation | Anomaly detection |
| GAN | Image translation, super-resolution | Simulation-to-real |
| Diffusion model | Generation, inpainting | Image synthesis |
| YOLO/Faster R-CNN | Object detection | Source detection, lenses |
| 3D CNN | Spectral cubes | HI data, molecular clouds |

## 6. Uncertainty Quantification

Deep learning predictions need uncertainty estimates:

- **Monte Carlo dropout**: stochastic dropout at inference gives
  predictive variance.
- **Deep ensembles**: train multiple models; variance across
  predictions estimates uncertainty.
- **Bayesian neural networks**: probabilistic weights; computationally
  expensive.
- **Conformal prediction**: distribution-free prediction sets with
  coverage guarantees.
- **Evidential deep learning**: predict mean + variance in one
  forward pass.

## 7. Interpretability

Understanding what CNNs learn is critical:

- **Grad-CAM**: gradient-weighted class activation maps highlight
  image regions influencing predictions.
- **Feature visualization**: optimize input to maximize neuron
  activation.
- **Saliency maps**: pixel-level importance.
- **Physical validation**: test whether predictions correlate with
  known physical parameters.
- **Bias detection**: check for instrumental artifacts (e.g., CNNs
  learning telescope PSF rather than galaxy morphology).

## 8. Major Scientific Contributors

- **Yarin Gal** — Bayesian deep learning for astronomy.
- **Mike Walmsley** — Galaxy Zoo DECaLS, morphology CNNs.
- **Kyle Willett** — Galaxy Zoo, morphology classification.
- **Tianqi Huang** — simulation-based training.
- **Geraint F. Lewis** — strong lensing ML.
- **Adam Bolton** — strong lensing surveys.
- **Ivana Horvat** — CNN lens detection.
- **Connor Stone** — ML for time-domain astronomy.

## 9. Representative Case Studies

- **Galaxy Zoo DECaLS** [MULTI-OBSERVATION SUPPORTED]: CNN classifies
  ~10 million galaxies with >90% agreement with human labels.
- **Strong lensing in DES** [PRELIMINARY]: CNN finds ~hundreds of
  lens candidates; spectroscopic follow-up confirms subset.
- **HST deblending** [STRONGLY SUPPORTED INCOMPLETE]: U-Nets improve
  photometry in crowded fields but struggle with extreme blending.
- **JWST deep fields** [PRELIMINARY]: CNNs detect high-z galaxies
  and AGN in early-release images.
- **ZTF real/bogus** [MULTI-OBSERVATION SUPPORTED]: CNNs achieve
  ~95% purity for transient alerts.

## 10. Current Research Frontiers

- **Foundation models**: large pretrained astronomical image models
  (e.g., AstroCLIP, Hubble Foundation Model).
- **Vision transformers**: replacing CNNs for morphology.
- **Diffusion models**: generating realistic training data and
  denoising observations.
- **Self-supervised learning**: pretraining on unlabeled survey
  images.
- **Real-time inference**: ML in the LSST alert pipeline.
- **Multi-wavelength fusion**: combining optical, IR, radio, X-ray
  images.

## 11. Uncertainties and Limitations

- **Simulation-reality gap**: models trained on simulations may
  fail on real data.
- **Class imbalance**: rare classes poorly represented in training.
- **Interpretability**: CNN decisions are hard to interpret;
  physical validation essential.
- **Distribution shift**: models fail when applied to different
  surveys or redshifts.
- **Uncertainty calibration**: many DL models are overconfident.
- **Data leakage**: augmented or correlated training data can
  inflate performance estimates.

## 12. Unsolved Problems

- Reliable uncertainty quantification for DL predictions.
- Domain adaptation across surveys with different systematics.
- Interpretable DL for scientific discovery.
- Rare-event detection with minimal false positives.
- DL for multi-messenger astronomy.
- Physics-constrained DL that respects conservation laws.

## Appendix A — Neural Network Architectures for Astronomy

### A.1 Convolutional Neural Networks (CNNs)

CNNs are the dominant architecture for image analysis:

**Key components**:
- **Convolution layers**: learn local features (edges, textures,
  shapes) via learned kernels.
- **Pooling layers**: downsample to reduce spatial dimensions and
  increase receptive field.
- **Activation functions**: ReLU, LeakyReLU, GELU introduce
  non-linearity.
- **Fully connected layers**: combine features for classification
  or regression.

**Astronomical adaptations**:
- **Multi-channel input**: different wavelengths as channels
  (e.g., u,g,r,i,z bands).
- **Arbitrary input sizes**: fully convolutional networks handle
  variable-size images.
- **Physical constraints**: rotation invariance (galaxies can be
  oriented arbitrarily), translation invariance.

### A.2 Architectures by Task

**Classification** (image → label):
- **ResNet**: residual connections enable deep networks; standard
  for classification.
- **EfficientNet**: compound scaling for efficiency.
- **Vision Transformer (ViT)**: attention-based; state-of-the-art
  for large datasets.

**Segmentation** (image → pixel labels):
- **U-Net**: encoder-decoder with skip connections; standard for
  segmentation (e.g., galaxy segmentation, star/galaxy masks).
- **DeepLab**: atrous convolutions for multi-scale context.
- **Mask R-CNN**: instance segmentation for individual objects.

**Detection** (image → bounding boxes + labels):
- **YOLO**: single-stage detector; fast.
- **Faster R-CNN**: two-stage; more accurate.
- **DETR**: transformer-based; end-to-end.

**Generation** (noise → image):
- **GANs**: generative adversarial networks for realistic images.
- **Diffusion models**: iterative denoising; state-of-the-art.
- **VAEs**: variational autoencoders for latent representations.

### A.3 Worked Example: Galaxy Classification CNN

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class GalaxyCNN(nn.Module):
    def __init__(self, num_classes=5):
        super().__init__()
        # Input: 3 channels (g,r,i bands), 64x64 pixels
        self.conv1 = nn.Conv2d(3, 32, 3, padding=1)
        self.conv2 = nn.Conv2d(32, 64, 3, padding=1)
        self.conv3 = nn.Conv2d(64, 128, 3, padding=1)
        self.conv4 = nn.Conv2d(128, 256, 3, padding=1)
        self.pool = nn.MaxPool2d(2, 2)
        self.fc1 = nn.Linear(256 * 4 * 4, 512)
        self.fc2 = nn.Linear(512, num_classes)
        self.dropout = nn.Dropout(0.5)

    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))  # 32x32
        x = self.pool(F.relu(self.conv2(x)))  # 16x16
        x = self.pool(F.relu(self.conv3(x)))  # 8x8
        x = self.pool(F.relu(self.conv4(x)))  # 4x4
        x = x.view(x.size(0), -1)
        x = F.relu(self.fc1(x))
        x = self.dropout(x)
        x = self.fc2(x)
        return x

# Training
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = GalaxyCNN().to(device)
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-4)

# Training loop
for epoch in range(100):
    model.train()
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
```

## Appendix B — Training Strategies

### B.1 Data Augmentation

Astronomical images need careful augmentation:

**Standard augmentations**:
- Rotation: galaxies have arbitrary orientation → random
  rotations (0-360°).
- Flipping: horizontal/vertical flips (unless chirality matters).
- Scaling: simulate different resolutions/redshifts.
- Cropping: random crops for translation invariance.
- Brightness/contrast: simulate different exposure times.

**Astronomy-specific**:
- **PSF variation**: convolve with different PSFs to simulate
  seeing variations.
- **Noise injection**: add Poisson/Gaussian noise.
- **Cosmic rays**: add synthetic cosmic ray hits.
- **Background variation**: add/remove sky background.
- **Redshift simulation**: resample to simulate high-z appearance
  (surface brightness dimming, band-shifting).

```python
from torchvision import transforms

transform = transforms.Compose([
    transforms.RandomRotation(360),
    transforms.RandomHorizontalFlip(),
    transforms.RandomVerticalFlip(),
    transforms.RandomResizedCrop(64, scale=(0.8, 1.0)),
    transforms.ColorJitter(brightness=0.2, contrast=0.2),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                        std=[0.229, 0.224, 0.225])
])
```

### B.2 Transfer Learning

Pre-trained models (ImageNet, etc.) provide feature extractors:

```python
import torchvision.models as models

# Load pre-trained ResNet
model = models.resnet50(pretrained=True)

# Replace final layer for our task
num_features = model.fc.in_features
model.fc = nn.Linear(num_features, num_classes)

# Freeze early layers (optional)
for param in model.parameters():
    param.requires_grad = False
for param in model.fc.parameters():
    param.requires_grad = True
```

Benefits:
- Less training data needed.
- Faster convergence.
- Better generalization.

Challenges:
- ImageNet features may not transfer to astronomical images.
- Domain gap between natural and astronomical images.
- Better: use astronomy-specific pre-trained models (e.g.,
  AstroCLIP, foundation models).

### B.3 Loss Functions

- **Cross-entropy**: standard for classification.
- **Focal loss**: handles class imbalance (rare classes).
- **Dice loss**: for segmentation, handles class imbalance.
- **Custom losses**: physics-informed (e.g., conservation laws,
  morphological constraints).

### B.4 Optimization

- **Adam/AdamW**: adaptive learning rates; standard choice.
- **Learning rate scheduling**: cosine annealing, warmup.
- **Batch size**: larger batches → more stable gradients but
  slower convergence.
- **Mixed precision**: FP16 for speed, FP32 for stability.

## Appendix C — Handling Astronomical Image Challenges

### C.1 Dynamic Range

Astronomical images span enormous dynamic ranges (bright stars to
faint galaxies). Solutions:

- **Log scaling**: compress dynamic range before input.
- **Asinh scaling**: Lupton et al. (2004) method; standard for
  astronomical images.
- **Multi-scale processing**: process different brightness ranges
  separately.
- **HDR imaging**: combine multiple exposures at different
  depths.

### C.2 Noise and Artifacts

- **Poisson noise**: photon counting statistics; signal-dependent.
- **Read noise**: additive Gaussian noise.
- **Cosmic rays**: high-energy particle hits; sharp, localized.
- **Saturation**: pixels exceeding detector capacity.
- **Fringing**: thin-film interference patterns.
- **Scattered light**: optical artifacts.

Mitigation:
- **Data augmentation**: train on noisy images.
- **Artifact detection**: separate models for artifact rejection.
- **Robust architectures**: attention mechanisms, residual
  connections.

### C.3 Variable Resolution and Field of View

- **Multi-scale architectures**: feature pyramids, FPN.
- **Fully convolutional**: handle arbitrary sizes.
- **Pyramid pooling**: aggregate features at multiple scales.

### C.4 Sparse and Irregular Data

Some astronomical data is sparse (e.g., interferometric visibilities,
spectra). Approaches:

- **Graph neural networks**: for irregular point clouds.
- **Set transformers**: for variable-size sets.
- **Neural fields**: implicit representations (e.g., NeRF for
  image reconstruction).

## Appendix D — Specific Applications

### D.1 Galaxy Morphology Classification

**Task**: classify galaxies as elliptical, spiral, irregular, etc.

**Data**: image cutouts from surveys (SDSS, DES, HSC, LSST).

**Approaches**:
- **CNNs**: ResNet, EfficientNet trained on labeled images.
- **Citizen science**: Galaxy Zoo provides millions of labels.
- **Self-supervised**: contrastive learning on unlabeled images.
- **Multi-band**: combine multiple wavelengths.

**Challenges**:
- Irregular/peculiar morphologies.
- Redshift evolution.
- Resolution variations.
- Band-shifting.

**Performance**: >95% accuracy for bright, low-z galaxies; degrades
for faint, high-z.

### D.2 Strong Gravitational Lensing

**Task**: detect and characterize strong lens systems.

**Detection**: CNNs trained on simulated lenses; anomaly detection
for unusual arc-like features.

**Modeling**: neural networks predict lens mass parameters from
imaging; simulation-based inference for source reconstruction.

**Challenges**:
- Rare objects (~10,000 known lenses).
- Complex mass distributions.
- Degeneracies between lens and source.

### D.3 Supernova Classification

**Task**: classify supernovae by type (Ia, II, etc.) from light
curves and spectra.

**Light curve classification**: RNNs, transformers, Gaussian
processes on time-series data.

**Spectral classification**: CNNs on 1D spectra; template matching.

**Challenges**:
- Sparse, irregular sampling.
- Limited labeled data (~10,000 classified SNe).
- Real-time classification for follow-up.

### D.4 Exoplanet Detection

**Task**: detect transits and radial velocity signals in time-series
data.

**Transit detection**: CNNs on light-curve images; BLS + ML
classification for candidates.

**RV detection**: Gaussian processes, periodograms, ML for
periodic signal detection.

**Challenges**:
- Extremely low signal-to-noise.
- Systematics (stellar variability, instrumental).
- Sparse sampling.
- False positives (eclipsing binaries, stellar activity).

### D.5 Radio Interferometric Imaging

**Task**: reconstruct images from sparse interferometric
visibilities.

**Approaches**:
- **CNNs**: learn to deconvolve dirty images.
- **Neural fields**: implicit representations for image
  reconstruction.
- **Uncertainty quantification**: Bayesian neural networks for
  image uncertainties.

**Challenges**:
- Ill-posed inverse problem.
- Sparse, noisy data.
- Need for uncertainty quantification.

### D.6 21cm Cosmology

**Task**: detect and characterize the 21cm signal from the
epoch of reionization.

**Challenges**:
- Extremely faint signal (mK vs. thousands of K foregrounds).
- Complex instrumental systematics.
- Need for foreground removal.

**ML approaches**:
- **Foreground separation**: ML to separate smooth foregrounds
  from structured 21cm signal.
- **Power spectrum estimation**: ML to estimate cosmological
  power spectrum from noisy data.
- **Parameter inference**: ML emulators for astrophysical
  parameters.

## Appendix E — Evaluation and Validation

### E.1 Metrics for Classification

- **Accuracy**: fraction correct; misleading for imbalanced data.
- **Precision/Recall/F1**: for imbalanced classes.
- **ROC AUC**: area under receiver operating characteristic.
- **Confusion matrix**: detailed error analysis.
- **Calibration**: predicted probabilities vs. actual frequencies.

### E.2 Metrics for Segmentation

- **IoU (Intersection over Union)**: overlap between predicted and
  true masks.
- **Dice coefficient**: similar to IoU, more weight to overlap.
- **Pixel accuracy**: fraction of correctly classified pixels.
- **Boundary metrics**: distance between predicted and true
  boundaries.

### E.3 Metrics for Detection

- **mAP (mean Average Precision)**: standard for object detection.
- **Recall@k**: fraction of objects detected in top-k predictions.
- **Localization error**: distance between predicted and true
  bounding boxes.

### E.4 Astronomical-Specific Validation

- **Injection tests**: inject artificial sources/objects; verify
  recovery.
- **Cross-survey validation**: train on one survey, test on
  another.
- **Expert evaluation**: astronomers review predictions.
- **Physical consistency**: check if predictions make physical
  sense (e.g., colors consistent with galaxy types).
- **Uncertainty calibration**: verify predicted uncertainties
  match actual errors.

### E.5 Domain Shift and Generalization

Models trained on one survey may fail on another due to:

- **Different resolution**: seeing, pixel scale.
- **Different depth**: limiting magnitude.
- **Different bands**: wavelength coverage.
- **Different systematics**: instrumental effects.

Solutions:
- **Domain adaptation**: align feature distributions.
- **Domain randomization**: train on diverse simulated data.
- **Fine-tuning**: adapt pre-trained models to new domains.
- **Multi-survey training**: train on combined datasets.

## Appendix F — Interpretability

### F.1 Why Interpretability Matters

Astronomers need to understand model decisions:

- **Scientific insight**: what features drive classification?
- **Trust**: is the model learning physics or artifacts?
- **Debugging**: identify failure modes.
- **Publication**: reviewers require explanation.

### F.2 Techniques for Images

- **Saliency maps**: which pixels contribute most to prediction.
- **Grad-CAM**: gradient-weighted class activation mapping.
- **Integrated gradients**: attribute prediction to input features.
- **SHAP**: Shapley values for feature importance.
- **Attention visualization**: for transformer models.

### F.3 Worked Example: Grad-CAM for Galaxy Classification

```python
import torch
import cv2
import numpy as np

# Grad-CAM implementation
class GradCAM:
    def __init__(self, model, target_layer):
        self.model = model
        self.target_layer = target_layer
        self.gradients = None
        self.activations = None

        # Register hooks
        target_layer.register_forward_hook(self.save_activation)
        target_layer.register_full_backward_hook(self.save_gradient)

    def save_activation(self, module, input, output):
        self.activations = output.detach()

    def save_gradient(self, module, grad_input, grad_output):
        self.gradients = grad_output[0].detach()

    def __call__(self, input_image, target_class):
        self.model.eval()
        output = self.model(input_image)
        self.model.zero_grad()

        # Backward pass for target class
        output[0, target_class].backward()

        # Compute weights
        weights = self.gradients.mean(dim=[2, 3])

        # Weighted combination
        cam = torch.sum(weights.unsqueeze(-1).unsqueeze(-1) *
                       self.activations, dim=1)

        # ReLU and normalize
        cam = F.relu(cam)
        cam = cam / cam.max()

        return cam.cpu().numpy()

# Usage
gradcam = GradCAM(model, model.conv4)
cam = gradcam(image, target_class=2)  # spiral class

# Overlay on image
heatmap = cv2.applyColorMap(np.uint8(255 * cam), cv2.COLORMAP_JET)
overlay = cv2.addWeighted(image, 0.5, heatmap, 0.5, 0)
```

This shows which regions of the galaxy image drive the
classification — typically spiral arms for spiral class, smooth
light distribution for elliptical.

## Appendix G — Foundation Models and Self-Supervised Learning

### G.1 The Foundation Model Paradigm

Foundation models are large pre-trained models that can be
fine-tuned for many downstream tasks with minimal labeled data:

- **AstroCLIP** (2024): CLIP-style model trained on millions of
  astronomical images with text captions; enables zero-shot
  classification and image-text retrieval.
- **Pristine** (2023): transformer-based model for galaxy
  spectra; learns representations transferable to redshift
  estimation, stellar parameters.
- **AstroLLaMA**: LLM fine-tuned on astronomy literature for
  question answering and analysis assistance.
- **Spectral foundation models**: models like `spec-foundation`
  learning universal representations of spectra.

### G.2 Self-Supervised Learning

When labeled data is scarce, self-supervised learning extracts
representations from unlabeled data:

**Contrastive learning**:
- SimCLR, MoCo: learn representations by contrasting augmented
  views of the same image.
- Astronomical applications: learn galaxy representations from
  millions of unlabeled images.

**Masked image modeling**:
- MAE (Masked Autoencoders): mask patches, reconstruct them;
  learns spatial structure.
- Applications: pre-training for segmentation, detection.

**Generative pre-training**:
- VAEs, diffusion models: learn data distribution.
- Applications: anomaly detection, data augmentation.

### G.3 Worked Example: Contrastive Learning for Galaxies

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class ProjectionHead(nn.Module):
    def __init__(self, in_dim=512, out_dim=128):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, in_dim),
            nn.ReLU(),
            nn.Linear(in_dim, out_dim)
        )

    def forward(self, x):
        return self.net(x)

# SimCLR-style contrastive loss
def contrastive_loss(z1, z2, temperature=0.5):
    """NT-Xent loss for contrastive learning."""
    batch_size = z1.shape[0]
    z = torch.cat([z1, z2], dim=0)  # 2N x D
    z = F.normalize(z, dim=1)

    # Similarity matrix
    sim = torch.mm(z, z.t()) / temperature

    # Mask out self-similarity
    mask = torch.eye(2 * batch_size, device=z.device).bool()
    sim.masked_fill_(mask, -9e15)

    # Positive pairs: (i, i+N) and (i+N, i)
    labels = torch.cat([
        torch.arange(batch_size, 2*batch_size),
        torch.arange(batch_size)
    ]).to(z.device)

    loss = F.cross_entropy(sim, labels)
    return loss

# Training loop
for images, _ in dataloader:
    # Two augmented views
    view1 = augment(images)
    view2 = augment(images)

    # Encode
    h1 = encoder(view1)
    h2 = encoder(view2)

    # Project
    z1 = projection_head(h1)
    z2 = projection_head(h2)

    # Contrastive loss
    loss = contrastive_loss(z1, z2)

    # Backward
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
```

### G.4 Fine-Tuning Foundation Models

Once pre-trained, foundation models are fine-tuned for specific
tasks:

```python
# Load pre-trained AstroCLIP
model = AstroCLIP.from_pretrained("astroclip/astroclip")

# Freeze most layers
for param in model.parameters():
    param.requires_grad = False

# Unfreeze final layers
for param in model.visual.blocks[-2:].parameters():
    param.requires_grad = True
for param in model.visual.ln_post.parameters():
    param.requires_grad = True
for param in model.transformer.resblocks[-2:].parameters():
    param.requires_grad = True
for param in model.ln_final.parameters():
    param.requires_grad = True
for param in model.text_projection.parameters():
    param.requires_grad = True

# Fine-tune on task-specific data
optimizer = torch.optim.AdamW(
    filter(lambda p: p.requires_grad, model.parameters()),
    lr=1e-5
)

for epoch in range(num_epochs):
    for images, texts in dataloader:
        # Forward pass
        image_features = model.encode_image(images)
        text_features = model.encode_text(texts)

        # Contrastive loss
        logits = model.logit_scale * image_features @ text_features.t()
        labels = torch.arange(len(images)).to(device)
        loss = (F.cross_entropy(logits, labels) +
                F.cross_entropy(logits.t(), labels)) / 2

        # Backward
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
```

## Appendix H — Uncertainty Quantification

### H.1 Why Uncertainty Matters

Astronomical decisions often require knowing *how confident* a
model is:

- **Sample selection**: include only high-confidence predictions.
- **Follow-up prioritization**: observe uncertain cases.
- **Error propagation**: propagate model uncertainty to science.
- **Risk assessment**: avoid catastrophic errors.

### H.2 Methods

**Bayesian neural networks**:
- Learn distributions over weights.
- Predictive uncertainty from weight uncertainty.
- Expensive: multiple forward passes or variational inference.

**Monte Carlo Dropout**:
- Keep dropout active at inference.
- Multiple forward passes → distribution of predictions.
- Cheap approximation to Bayesian inference.

```python
model.train()  # Keep dropout active
predictions = []
for _ in range(100):
    pred = model(image)
    predictions.append(pred)
predictions = torch.stack(predictions)
mean_pred = predictions.mean(dim=0)
uncertainty = predictions.std(dim=0)
```

**Deep ensembles**:
- Train multiple models with different initializations.
- Spread of predictions → uncertainty.
- Expensive but robust.

**Evidential deep learning**:
- Predict parameters of probability distribution (e.g., Normal
  for regression, Dirichlet for classification).
- Single forward pass → uncertainty.

**Conformal prediction**:
- Distribution-free uncertainty quantification.
- Provides prediction sets with guaranteed coverage.

### H.3 Calibration

Models often produce overconfident predictions. Calibration
techniques:

- **Temperature scaling**: scale logits by temperature parameter.
- **Platt scaling**: fit sigmoid to predicted probabilities.
- **Isotonic regression**: non-parametric calibration.
- **Conformal prediction**: distribution-free calibration.

### H.4 Worked Example: Uncertainty-Aware Classification

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class EvidentialClassifier(nn.Module):
    """Evidential deep learning for classification."""
    def __init__(self, num_classes):
        super().__init__()
        self.backbone = resnet50()
        self.head = nn.Linear(2048, num_classes)

    def forward(self, x):
        features = self.backbone(x)
        logits = self.head(features)
        # Evidential parameters (Dirichlet)
        alpha = F.softplus(logits) + 1
        return alpha

    def predict(self, x):
        alpha = self.forward(x)
        # Expected class probabilities
        probs = alpha / alpha.sum(dim=-1, keepdim=True)
        # Uncertainty (vacuity)
        uncertainty = alpha.shape[-1] / alpha.sum(dim=-1)
        return probs, uncertainty
```

## Appendix I — Diffusion Models and Generative AI

### I.1 Diffusion Models

Diffusion models learn to generate data by reversing a gradual
noising process:

**Forward process**: add Gaussian noise to data over T steps.

$$q(x_t | x_{t-1}) = \mathcal{N}(x_t; \sqrt{1-\beta_t} x_{t-1},
\beta_t I)$$

**Reverse process**: learn to denoise step by step.

$$p_\theta(x_{t-1} | x_t) = \mathcal{N}(x_{t-1};
\mu_\theta(x_t, t), \Sigma_\theta(x_t, t))$$

**Astronomical applications**:
- **Image generation**: generate realistic galaxy images for
  training data augmentation.
- **Inpainting**: fill in missing regions (e.g., masked stars,
  artifacts).
- **Super-resolution**: enhance low-resolution images.
- **Anomaly detection**: unusual images have high reconstruction
  error.

### I.2 Worked Example: Diffusion for Galaxy Images

```python
# Simplified diffusion model for galaxy images
import torch
import torch.nn as nn
import torch.nn.functional as F

class DenoisingUNet(nn.Module):
    def __init__(self, in_channels=3, out_channels=3):
        super().__init__()
        # Encoder
        self.enc1 = self.conv_block(in_channels, 64)
        self.enc2 = self.conv_block(64, 128)
        self.enc3 = self.conv_block(128, 256)
        self.enc4 = self.conv_block(256, 512)

        # Decoder
        self.dec4 = self.conv_block(512 + 256, 256)
        self.dec3 = self.conv_block(256 + 128, 128)
        self.dec2 = self.conv_block(128 + 64, 64)
        self.dec1 = self.conv_block(64, out_channels)

    def conv_block(self, in_ch, out_ch):
        return nn.Sequential(
            nn.Conv2d(in_ch, out_ch, 3, padding=1),
            nn.BatchNorm2d(out_ch),
            nn.ReLU(inplace=True),
            nn.Conv2d(out_ch, out_ch, 3, padding=1),
            nn.BatchNorm2d(out_ch),
            nn.ReLU(inplace=True)
        )

    def forward(self, x, t):
        # Time embedding
        t_emb = self.time_embedding(t, x.shape)

        # Encoder
        e1 = self.enc1(x)
        e2 = self.enc2(F.max_pool2d(e1, 2))
        e3 = self.enc3(F.max_pool2d(e2, 2))
        e4 = self.enc4(F.max_pool2d(e3, 2))

        # Decoder with skip connections
        d4 = self.dec4(torch.cat([F.interpolate(e4, scale_factor=2), e3], dim=1))
        d3 = self.dec3(torch.cat([F.interpolate(d4, scale_factor=2), e2], dim=1))
        d2 = self.dec2(torch.cat([F.interpolate(d3, scale_factor=2), e1], dim=1))
        d1 = self.dec1(d2)

        return d1

# Training
for images, _ in dataloader:
    # Sample random timestep
    t = torch.randint(0, T, (images.shape[0],), device=device)

    # Add noise
    noise = torch.randn_like(images)
    alpha_bar = get_alpha_bar(t)  # Precomputed schedule
    noisy_images = torch.sqrt(alpha_bar) * images + \
                   torch.sqrt(1 - alpha_bar) * noise

    # Predict noise
    predicted_noise = model(noisy_images, t)

    # Loss
    loss = F.mse_loss(predicted_noise, noise)

    # Backward
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
```

### I.3 Image Inpainting for Astronomy

Diffusion models excel at inpainting — reconstructing missing
regions:

- **Star masking**: remove foreground stars to reveal background
  galaxies.
- **Artifact removal**: reconstruct regions affected by cosmic
  rays, satellite trails.
- **Gap filling**: interpolate across detector gaps.

```python
# Inpainting with diffusion model
masked_image = image.clone()
mask = create_mask(star_positions)  # 1 for masked regions
masked_image[mask] = 0

# Iterative denoising with mask
for t in reversed(range(T)):
    # Predict noise
    noise_pred = model(masked_image, t)

    # Denoise
    denoised = denoise_step(masked_image, noise_pred, t)

    # Re-apply mask (keep known regions fixed)
    denoised[~mask] = image[~mask]
    masked_image = denoised
```

## Appendix J — Distributed and Scalable Training

### J.1 Data Parallelism

Train on multiple GPUs/TPUs:

```python
import torch
import torch.distributed as dist
from torch.nn.parallel import DistributedDataParallel

# Initialize distributed training
dist.init_process_group(backend="nccl")

# Wrap model
model = DistributedDataParallel(model, device_ids=[local_rank])

# Distributed data loader
train_sampler = DistributedSampler(dataset)
train_loader = DataLoader(dataset, batch_size=batch_size,
                         sampler=train_sampler)

# Training loop (same as single GPU)
for epoch in range(num_epochs):
    train_sampler.set_epoch(epoch)
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
```

### J.2 Model Parallelism

Split model across devices:

- **Pipeline parallelism**: different layers on different GPUs.
- **Tensor parallelism**: split tensors across GPUs.
- **ZeRO**: DeepSpeed's memory-efficient sharding.

For large models (e.g., vision transformers), model parallelism
enables training that wouldn't fit on single GPU.

### J.3 Mixed Precision Training

Use FP16/BF16 for speed:

```python
from torch.cuda.amp import autocast, GradScaler

scaler = GradScaler()

for images, labels in dataloader:
    with autocast():
        outputs = model(images)
        loss = criterion(outputs, labels)

    scaler.scale(loss).backward()
    scaler.step(optimizer)
    scaler.update()
    optimizer.zero_grad()
```

Benefits:
- 2-3× faster training.
- Reduced memory usage.
- Minimal accuracy loss (with proper scaling).

### J.4 Cloud and HPC Training

- **AWS/GCP/Azure**: cloud GPUs (A100, H100).
- **HPC centers**: NERSC, OLCF, ALCF provide GPU allocations.
- **Spot instances**: cheaper but preemptible.
- **Multi-node training**: for very large models/datasets.

## Appendix K — Case Studies and Landmark Results

### K.1 Galaxy Zoo DECaLS

- **Dataset**: ~10 million galaxy images from DECaLS survey.
- **Labels**: Citizen science classifications from Galaxy Zoo.
- **Model**: CNN trained on Galaxy Zoo labels.
- **Result**: Morphology classification for ~10 million galaxies;
  revealed that spiral galaxies are more common in low-density
  environments, elliptical galaxies in clusters.
- **Impact**: largest morphology catalog to date; enabled studies
  of galaxy evolution across cosmic time.

### K.2 Strong Lensing Detection

- **Dataset**: simulated lenses + real survey images.
- **Model**: CNNs, anomaly detection.
- **Result**: discovered thousands of new strong lens candidates
  in surveys (e.g., DES, HSC).
- **Impact**: strong lenses probe dark matter substructure and
  constrain cosmology.

### K.3 Gravitational Wave Detection

- **Dataset**: LIGO/Virgo strain data.
- **Model**: CNNs, normalizing flows for detection and parameter
  estimation.
- **Result**: faster detection, better parameter estimation than
  traditional matched filtering.
- **Impact**: enabled real-time alerts and multi-messenger
  astronomy.

### K.4 Exoplanet Detection

- **Dataset**: Kepler/TESS light curves.
- **Model**: CNNs, transformers on time-series data.
- **Result**: discovered thousands of new exoplanet candidates;
  improved false positive rejection.
- **Impact**: expanded exoplanet census, enabled demographic
  studies.

### K.5 21cm Cosmology

- **Dataset**: simulated 21cm signals + foregrounds.
- **Model**: U-Nets, transformers for foreground removal and
  power spectrum estimation.
- **Result**: improved foreground removal by orders of magnitude.
- **Impact**: brought detection of cosmic dawn signal within
  reach.

## Appendix L — Best Practices Summary

1. **Start with baselines**: simple CNN before complex architectures.
2. **Augment carefully**: astronomical augmentations (PSF, noise,
   redshift) are crucial.
3. **Validate rigorously**: injection tests, cross-survey
   validation, expert review.
4. **Quantify uncertainty**: MC dropout, ensembles, evidential
   learning.
5. **Interpret models**: saliency maps, Grad-CAM, SHAP.
6. **Document everything**: code, data, hyperparameters, seeds.
7. **Monitor for domain shift**: performance may degrade on new
   data.
8. **Consider foundation models**: pre-trained models reduce data
   requirements.
9. **Test on real data**: simulations may not capture all
   systematics.
10. **Share models**: publish trained models with documentation.
## 13. Bibliography

### Books
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep
  Learning*. MIT Press.
- Bishop, C. M. (2006). *Pattern Recognition and Machine
  Learning*. Springer.
- Ivezic, Z., et al. (2014). *Statistics, Data Mining, and Machine
  Learning in Astronomy*. Princeton University Press.

### Original papers
- Ronneberger, O., Fischer, P., & Brox, T. (2015). U-Net.
  *MICCAI*, 234–241.
- LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning.
  *Nature*, 521, 436.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). AlexNet.
  *NeurIPS*, 1097.
- He, K., et al. (2016). Deep residual learning (ResNet).
  *CVPR*, 770.
- Dosovitskiy, A., et al. (2021). An image is worth 16×16 words
  (ViT). *ICLR*.
- Walmsley, M., et al. (2022). Galaxy Zoo DECaLS. *MNRAS*, 509,
  3966.
- Hocking, A., et al. (2018). Deep learning for galaxy morphology.
  *MNRAS*, 473, 1108.
- Collett, T. E. (2015). Deep learning for strong lensing.
  *ApJ*, 811, 20.
- Metcalf, R. B., et al. (2019). Fast lens detection with CNNs.
  *A&A*, 625, A119.
- Popping, A., et al. (2022). Deep learning for astronomical image
  analysis. *Nature Astronomy*, 6, 1.
- Lanusse, F., et al. (2018). Deep learning for weak lensing.
  *A&A*, 619, A77.
- Cheng, T.-Y., et al. (2021). Deep learning for radio astronomy.
  *MNRAS*, 503, 1191.

### Web resources
- pytorch.org; tensorflow.org; galSim.org; AstroCLIP;
  galaxyzoo.org.

## 14. Glossary

- **CNN** — convolutional neural network.
- **U-Net** — encoder-decoder segmentation architecture.
- **Vision transformer** — attention-based image model.
- **Autoencoder** — learns compressed latent representation.
- **GAN** — generative adversarial network.
- **Diffusion model** — iterative denoising generative model.
- **Transfer learning** — fine-tuning pretrained models.
- **Data augmentation** — synthetic training data expansion.
- **Segmentation** — pixel-level classification.
- **Strong lensing** — gravitationally lensed images.
- **Deblending** — separating overlapping sources.
- **Grad-CAM** — gradient-weighted class activation mapping.
- **Conformal prediction** — distribution-free uncertainty.
- **Domain shift** — distribution mismatch between train/test.

## 15. Equation and Symbol Index

- Convolution: y_{i,j} = Σ w_{k,l} x_{i+k,j+l} + b.
- Attention: softmax(QK^T/√d_k)V.
- ReLU: max(0, x).
- Cross-entropy loss: L = −Σ y log ŷ.
- U-Net skip connections.
- ResNet residual: y = F(x) + x.

## 16. Suggested Further Study

- Goodfellow et al. (2016) for deep learning foundations.
- The U-Net and ResNet papers for architectures.
- The Galaxy Zoo DECaLS and strong-lensing papers for applications.
- The AstroCLIP and foundation-model papers for current trends.

