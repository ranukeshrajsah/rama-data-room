---
id: cv-02
title: "Image Processing and Enhancement: From Filtering to Computational Photography"
domain: computer_vision
subdomain: image_processing
abstract: "Image processing transforms images to improve quality or extract information — filtering, enhancement, restoration, and computational photography. This treatise covers spatial and frequency domain filtering, denoising (Gaussian, median, bilateral, non-local means, learning-based), deblurring, super-resolution, HDR imaging, tone mapping, computational photography techniques (multi-frame fusion, RAW processing), and the mathematical foundations underlying these operations."
keywords: [image processing, filtering, denoising, deconvolution, super-resolution, HDR, computational photography, bilateral filter, Fourier transform, image restoration]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Gonzalez & Woods Digital Image Processing, Szeliski Computer Vision, Buades et al. 2005 NLM, Tomasi & Manduchi 1998 bilateral, He et al. 2010 guided filter, Hasinoff computational photography]
evidence_class: widely_accepted_practice
related: [cv-01, cv-03, cv-14]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/02_image_processing_enhancement.md
document_type: document
last_reviewed: 2026-11-25
---

# Image Processing and Enhancement: From Filtering to Computational Photography

## 1. Why Process Images?

Raw sensor output is imperfect: noisy, blurry, low-resolution, poorly exposed. Image processing corrects these defects and extracts information — enabling downstream tasks (recognition, detection) to work better. Applications span photography (enhancement, HDR), medical imaging (denoising, enhancement), remote sensing, microscopy, autonomous vehicles (preprocessing for detection), and computational photography (multi-frame fusion replacing optical hardware).

## 2. Filtering Fundamentals

Filtering modifies pixel values based on neighborhood — smoothing (remove noise), sharpening (enhance edges), edge detection (find boundaries).

### 2.1 Spatial domain filtering

Apply kernel (small matrix) sliding across image:

- **Box filter**: uniform average — simple smoothing, blurs edges.
- **Gaussian filter**: weighted average with Gaussian kernel — smooth falloff, better edge preservation than box.
- **Median filter**: replace pixel with neighborhood median — excellent for salt-and-pepper noise, preserves edges.
- **Bilateral filter** (Tomasi & Manduchi 1998): weight by spatial distance AND intensity similarity — smooths flat regions while preserving edges. Edge-preserving but computationally expensive (O(r²) per pixel).
- **Guided filter** (He et al. 2010): fast edge-preserving filter using guidance image — O(1) per pixel regardless of kernel size; used in computational photography.

### 2.2 Frequency domain filtering

Fourier transform decomposes image into frequency components; filter in frequency domain, transform back:

- **Low-pass**: keep low frequencies (smooth regions), remove high (edges, noise) → smoothing/blur.
- **High-pass**: keep high frequencies → edges, details → sharpening, edge detection.
- **Band-pass/band-stop**: specific frequency ranges.
- **Ideal vs. real filters**: ideal (sharp cutoff) causes ringing (Gibbs phenomenon); Gaussian filters smooth transitions.

Frequency filtering is mathematically elegant but spatial filtering often more intuitive and efficient for small kernels.

### 2.3 Edge detection

Detect intensity discontinuities — object boundaries, surface changes:

- **Sobel, Prewitt**: gradient operators — compute horizontal/vertical derivatives via convolution; magnitude = edge strength.
- **Canny edge detector**: multi-stage — Gaussian smoothing → gradient → non-maximum suppression → hysteresis thresholding. Best classical edge detector, widely used.
- **Laplacian of Gaussian (LoG), Difference of Gaussians (DoG)**: zero-crossing edge detection.
- **Deep edge detection**: learned models (HED, DexiN) outperform classical on complex images.

## 3. Denoising

Remove noise while preserving signal:

### 3.1 Classical methods

- **Gaussian smoothing**: simple but blurs edges — trades noise for detail.
- **Median filtering**: good for impulse noise (salt-and-pepper), poor for Gaussian noise.
- **Non-local means (NLM)** (Buades et al. 2005): exploit self-similarity — patch at location x averaged with similar patches elsewhere in image. State-of-art classical denoiser, computationally expensive.
- **BM3D**: block-matching + 3D collaborative filtering — state-of-art classical, used as benchmark.
- **Wavelet denoising**: threshold wavelet coefficients — separates signal (large coefficients) from noise (small).

### 3.2 Learning-based denoising

- **CNN denoisers**: DnCNN (Zhang et al. 2017) — residual learning predicts noise, subtracts. Trained on synthetic noise (add Gaussian noise to clean images).
- **FFDNet, RIDNet**: faster, blind denoising (unknown noise level).
- **Transformer denoisers**: Restormer, Uformer — attention captures long-range dependencies; state-of-art.
- **Self-supervised**: Noise2Noise (train on noisy pairs), Noise2Void (blind-spot), Noise2Self — learn denoising without clean ground truth.

### 3.3 Real-world noise

Real sensor noise is complex: signal-dependent (Poisson), spatially correlated, non-Gaussian. Methods trained on synthetic Gaussian noise generalize poorly; need realistic noise models or self-supervised training on real noisy data.

## 4. Deblurring and Restoration

### 4.1 Deblurring (deconvolution)

Blur from camera shake, defocus, motion. Model: blurred = sharp ⊗ kernel + noise. Recover sharp via deconvolution:

- **Wiener filter**: frequency-domain deconvolution with regularization — assumes Gaussian noise, known kernel.
- **Richardson-Lucy**: iterative deconvolution — good for Poisson noise (astronomy, microscopy).
- **Deep deblurring**: DeblurGAN, MPRNet — learn blur kernel and sharp image jointly; handle real-world blur.

### 4.2 Super-resolution

Reconstruct high-resolution from low-resolution:

- **Classical**: interpolation (bicubic, Lanczos) — smooth but blurry; example-based (patch matching) — better detail.
- **Deep learning**: SRCNN, VDSR, EDSR, SwinIR — learn mapping from LR to HR. State-of-art on benchmarks.
- **Real-world SR**: Real-ESRGAN — handles real degradation (blur, noise, compression) not just downsampling.
- **Video SR**: exploit temporal information across frames.

### 4.3 Inpainting

Fill missing regions (object removal, damaged photos):

- **Classical**: diffusion (PDE-based), patch-based (copy similar patches).
- **Deep learning**: context encoders, GANs (Contextual Attention), transformers (MaskGIT). State-of-art generates plausible content.

## 5. Enhancement and Tone Mapping

### 5.1 Histogram operations

- **Histogram equalization**: redistribute pixel intensities for uniform histogram — improves contrast globally but may over-enhance.
- **CLAHE** (Contrast Limited Adaptive Histogram Equalization): local equalization with clipping — prevents noise amplification; standard in medical imaging.

### 5.2 Color enhancement

- **White balance**: correct color casts from lighting — gray world assumption, gamut mapping.
- **Color grading**: adjust hue, saturation, contrast for aesthetic — LUTs (look-up tables), curves.
- **HDR tone mapping**: compress high dynamic range to displayable range — Reinhard, Mantiuk operators; preserve details in shadows/highlights.

### 5.3 Sharpening

Unsharp masking: image - blurred(image) = details; add back scaled. Enhances edges but amplifies noise. Better: edge-aware sharpening (bilateral/guided filter based).

## 6. Computational Photography

Modern cameras/software replace optical hardware with computation — multi-frame processing:

### 6.1 Multi-frame fusion

Capture multiple frames (burst, different exposures) → fuse for better quality:

- **HDR imaging**: bracketed exposures (dark/normal/bright) → merge for high dynamic range. Tone map for display.
- **Night mode**: multiple short exposures → align and average → low noise in low light (iPhone Night Sight, Google Night Sight).
- **Super-resolution**: multiple slightly-shifted frames → fuse sub-pixel detail (Google Pixel, iPhone).
- **Denoising**: average aligned frames → noise reduction by √N.
- **Motion deblurring**: burst captures estimate motion, deblur.

### 6.2 RAW processing pipeline

Modern computational photography pipeline:

1. Demosaicing: Bayer pattern → RGB (debayering algorithms — Malvar, AHD).
2. White balance, color correction.
3. Denoising, sharpening.
4. Tone mapping, HDR merge.
5. Compression (JPEG/HEIF).

### 6.3 Portrait mode / depth effects

Dual-pixel/dual-camera depth estimation → synthetic bokeh (background blur). Challenges: hair/fine edges, depth estimation accuracy.

## 7. Medical and Scientific Imaging

Image processing critical in specialized domains:

- **Medical**: CT/MRI denoising, enhancement, segmentation — diagnostic accuracy depends on preprocessing.
- **Microscopy**: fluorescence microscopy denoising (CARE — content-aware restoration), deconvolution microscopy (confocal), super-resolution (STORM/PALM).
- **Astronomy**: image stacking (combine many short exposures), deconvolution (adaptive optics), cosmic ray removal.
- **Remote sensing**: atmospheric correction, pansharpening (fuse high-res panchromatic + multi-spectral), cloud removal.

## 8. Open Problems

- **Real-world degradation**: models trained on synthetic noise/blur fail on real images — need realistic degradation models or unsupervised methods.
- **Blind restoration**: unknown degradation parameters — estimate kernel/noise/blur jointly.
- **Efficiency**: high-resolution, real-time processing on mobile/edge — model compression, efficient architectures.
- **Perceptual quality**: metrics (PSNR, SSIM) don't capture perceptual quality perfectly — LPIPS, human evaluation needed.
- **Hallucination in restoration**: deep methods may hallucinate details not present in input — problematic for forensics/medical.

## 9. Filtering Theory: Formal Foundations

### 9.1 Convolution and shift-invariance

A linear shift-invariant (LSI) system satisfies two properties: linearity (superposition holds) and shift-invariance (a shifted input produces a shifted output). For LSI systems the input–output relation is fully characterized by the impulse response h: y = x ⊗ h. In the Fourier domain convolution becomes multiplication — Ŷ(ω) = X̂(ω)·Ĥ(ω) — which makes frequency-selective filtering trivial to analyze and implement via FFT.

### 9.2 Canonical filters and their transfer functions

| Filter | Impulse response | Frequency response | Effect |
|---|---|---|---|
| Box (moving average) | rect | sinc | Cheap smoothing; ringing in frequency |
| Gaussian | exp(−x²/2σ²) | Gaussian | No ringing; optimal time-frequency localization |
| Butterworth low-pass | IIR | 1/√(1+(ω/ω_c)^{2n}) | Maximally flat passband |

The Gaussian kernel is special: it is its own Fourier transform (up to scale), so a Gaussian blur in space is a Gaussian low-pass in frequency, and repeated convolution with a Gaussian is equivalent to a single wider Gaussian. This is why Gaussian pyramids (SIFT, LK optical flow) build multi-scale representations cleanly.

### 9.3 Bilateral and guided filtering

Standard linear filters blur edges along with noise — unacceptable for detail preservation. The **bilateral filter** (Tomasi & Manduchi 1998) weights neighbors by both spatial distance and intensity similarity:

I'(p) = (1/W_p) Σ_q G_σs(||p−q||) G_σr(|I_p − I_q|) I_q

This preserves edges because pixels across an edge have large intensity differences and get near-zero weight. Cost is O(N·r²) for radius r — expensive at high resolution. The **guided filter** (He et al. 2010) achieves edge-preserving smoothing in O(N) by assuming a locally linear model between a guidance image and the output, enabling real-time detail enhancement and flash/no-flash fusion on phones.

### 9.4 Non-local means

**Non-local means** (Buades et al. 2005) generalizes bilateral filtering: instead of comparing a pixel only to spatial neighbors, it compares small patches across the whole image and averages pixels whose patches are similar. Repetitive textures (fabric, brick, hair) get denoised far better than local methods because self-similarity provides many more "votes." It is the conceptual ancestor of the attention mechanism in transformers — both weight tokens by content similarity.

## 10. Restoration: Deconvolution and Super-Resolution

### 10.1 The degradation model

Image restoration is the inverse problem: given y = (x ⊗ k) + n (blur kernel k, noise n), recover x. Direct inversion amplifies noise because the blur kernel's Fourier transform has near-zero high-frequency response — division by Ĥ explodes. Regularization is mandatory.

**Wiener deconvolution** in the Fourier domain:

X̂ = H*(ω) / (|H(ω)|² + S_n(ω)/S_x(ω)) · Ŷ(ω)

The noise-to-signal spectral ratio term damps frequencies where the kernel has little response. **Richardson–Lucy** deconvolution iterates a multiplicative EM-style update — the standard for fluorescence microscopy and astronomy because it preserves non-negativity and photon statistics.

### 10.2 Blind deconvolution

When k is unknown (out-of-focus blur with unknown radius, motion blur with unknown trajectory), the problem is severely ill-posed — kernel and image can trade off against each other. Practical blind methods alternate: estimate sharp image edges → estimate kernel from edge profiles → deconvolve → repeat. Learning-based blind restoration (e.g., kernel prediction networks) regresses both the blur kernel and the clean image in one forward pass.

### 10.3 Single-image super-resolution

Super-resolution reconstructs a high-resolution image from a low-resolution one. Classical approaches (example-based, sparse coding, anchored neighborhood regression) learned patch priors from external data. Modern CNNs (SRCNN, FSRCNN, EDSR, SwinIR) and diffusion models exceed them substantially. The theoretical limit: if the LR image lost high frequencies to downsampling, SR is hallucination constrained by priors — plausible detail, not recovered truth. This is why SR is trusted in consumer photography but flagged in medical and forensic contexts.

### 10.4 Inpainting and object removal

**Inpainting** fills masked regions. Classical methods (exemplar-based patch match, PDE diffusion) propagate texture; deep methods (Context Encoders, LaMa, diffusion-based inpainting like Stable Diffusion's) synthesize semantically coherent content. Evaluation is tricky: multiple plausible completions exist, so pixel metrics (PSNR) penalize valid alternatives — LPIPS and human judgment are more appropriate.

## 11. HDR and Tone Mapping in Detail

### 11.1 The HDR pipeline

1. Capture bracketed exposures (e.g., −2, 0, +2 EV).
2. Estimate camera response function (CRF) g mapping scene radiance → pixel value, or assume linear RAW.
3. Merge into a radiance map: weight each exposure by a function peaked at mid-tones (Debevec & Malik 1997) so well-exposed regions dominate.
4. Tone-map to display range: global operators (Reinhard, filmic curves) compress the whole image; local operators (Durand & Dorsey bilateral-based, Mantiuk) adapt per-region preserving local contrast.

A simple global tone map is the Reinhard operator L_out = L/(1+L) applied in log-luminance space; more modern filmic curves (Uncharted 2, AgX, ACES) are parameterized S-curves designed for pleasing highlight rolloff.

### 11.2 Why tone mapping matters for CV

Vision models trained on LDR sRGB images behave erratically on HDR inputs and on extreme exposures — underexposed pedestrians and blown-out skies are common failure modes in driving datasets. Robust pipelines either normalize exposure per-frame (histogram equalization, gamma correction) or train on exposure-augmented data. HDR-aware detectors are an active research area.

## 12. Worked Examples and Pseudocode

**Example: implement a Gaussian blur via separable convolution.**

```
def gaussian_kernel_1d(sigma, radius):
    x = range(-radius, radius+1)
    k = [exp(-i*i/(2*sigma*sigma)) for i in x]
    return [v/sum(k) for v in k]

# Convolve rows then columns — O(N·k) instead of O(N·k²)
def gaussian_blur(img, sigma):
    k = gaussian_kernel_1d(sigma, ceil(3*sigma))
    tmp = convolve_rows(img, k)      # horizontal pass
    return convolve_cols(tmp, k)     # vertical pass
```

**Example: unsharp masking for sharpening.**

```
blurred = gaussian_blur(img, sigma=1.5)
sharpened = img + amount * (img - blurred)   # amount ~0.5–1.0
```

The residual (img − blurred) contains edges and fine detail; adding it back boosts local contrast. Overshooting (amount > 1) amplifies noise — the classic sharpening trade-off.

**Example: histogram equalization.** Compute the cumulative distribution of pixel intensities, remap each intensity to its CDF rank scaled to [0, 255]. This maximizes global contrast but can over-amplify noise in flat regions and shift colors unnaturally in color images — CLAHE (contrast-limited adaptive histogram equalization) tiles the image and clips the CDF to fix both issues.

## 13. Exercises and Further Reading

**Exercises.**

1. Show that convolving a signal with a Gaussian of σ₁ then σ₂ equals a single Gaussian convolution with σ = √(σ₁² + σ₂²).
2. Implement a 3×3 median filter and explain why it removes salt-and-pepper noise better than a mean filter while preserving edges.
3. A bilateral filter has spatial σ_s = 2 and range σ_r = 30 on a 0–255 image. What happens to smoothing across an edge of contrast 100 vs. 10?
4. Given a blur kernel k and additive noise, write the normal equations for Tikhonov-regularized least squares restoration and explain the role of the regularization parameter λ.
5. Why does histogram equalization fail on images with a dominant background (e.g., night sky)? Propose a fix.
6. Estimate the noise variance of a flat image region by computing the local variance after subtracting a Gaussian-blurred version; justify the estimator.

**Further reading.**

- Gonzalez & Woods, *Digital Image Processing* — the standard textbook for filtering, restoration, and enhancement.
- Buades, Coll, & Morel, "A non-local algorithm for image denoising" (CVPR 2005).
- Tomasi & Manduchi, "Bilateral filtering for gray and color images" (ICCV 1998).
- He, Sun, & Tang, "Guided image filtering" (ECCV 2010).
- Debevec & Malik, "Recovering high dynamic range radiance maps from photographs" (SIGGRAPH 1997).
- Lim et al., "Enhanced deep residual networks for single image super-resolution" (CVPRW 2017) — EDSR.
- Ronneberger et al., "U-Net" (MICCAI 2015) — also relevant here for dense prediction pipelines.

## 14. Additional Depth: Noise Models and Practical Restoration

### 14.1 Noise distributions in practice

Real sensor noise is rarely pure Gaussian: shot noise is Poisson (variance = mean, signal-dependent), read noise is approximately Gaussian, and fixed-pattern noise is deterministic. A common practical model is **signal-dependent Gaussian**: variance σ²(y) = a·y + b, where a scales with intensity (shot noise) and b is read noise. Denoisers that assume homoscedastic Gaussian noise (classic BM3D, early CNNs) underperform at low light; variance-stabilizing transforms (Anscombe transform for Poisson data) or heteroscedastic noise models (CBDNet, MIRNet) handle it better.

### 14.2 BM3D: the classical denoising benchmark

BM3D (Dabov et al. 2007) remains a reference point: group similar patches across the image into 3-D arrays (patch + similar neighbors), apply a collaborative 3-D transform (DCT/wavelet), hard-threshold coefficients, inverse transform, and aggregate overlapping estimates. Its grouping step exploits non-local self-similarity — the same principle as non-local means but with transform-domain shrinkage. BM3D is still competitive on Gaussian denoising benchmarks and is widely used as a baseline in learned denoising papers.

### 14.3 Practical pipeline notes

- **Order of operations matters**: denoise before sharpening (sharpening amplifies noise), and before super-resolution (SR models expect clean input or explicitly model noise).
- **Chroma vs. luma**: denoise chroma more aggressively than luma — human vision is less sensitive to color noise, and chroma is typically subsampled in video codecs anyway.
- **RAW vs. JPEG**: restoration on JPEG input must contend with blocking artifacts and quantization; pipelines that decompress to RAW-like linear space first generally perform better.
- **Forensic caution**: any restoration that hallucinates detail (generative SR, aggressive inpainting) alters evidence — provenance and method disclosure matter in legal/medical contexts.

### 14.4 Comparison of denoising families

| Method | Noise model | Edge preservation | Speed | Best for |
|---|---|---|---|---|
| Gaussian blur | Gaussian | Poor | Very fast | Preview, preprocessing |
| Median/bilateral | Impulse/Gaussian | Good | Fast/moderate | Salt-pepper, real-time |
| Non-local means | Gaussian | Very good | Slow | Moderate noise, textures |
| BM3D | Gaussian | Excellent | Slow | Benchmark baseline |
| DnCNN/MIRNet | Learned (heteroscedastic) | Excellent | GPU-dependent | Real-world noise, SOTA |
| Diffusion priors | Learned | Excellent + hallucination risk | Very slow | Extreme degradation |

## 15. Additional Worked Examples

### 15.1 Worked example: unsharp masking computation

Given a grayscale image I, blurred B = G_σ * I, and amount a = 0.8:

- Pixel values: I(p) = 180, B(p) = 150 → residual 30 → output = 180 + 0.8×30 = 204 (clipped to 255 if needed).
- In smooth regions I ≈ B → residual ≈ 0 → output unchanged.
- In noisy flat regions I(p) = 150 ± noise, B(p) = 150 → residual = noise → output amplifies noise by (1+a).

This quantifies the classic trade-off: sharpening boosts edge contrast by factor (1+a) but noise by the same factor.

### 15.2 Worked example: CLAHE tiling

Divide a 1024×1024 image into 8×8 tiles of 128×128. For each tile, compute histogram, clip CDF at a limit (e.g., 3× mean), redistribute clipped counts uniformly, compute CDF, remap intensities. Tiles are then bilinearly interpolated to avoid boundary artifacts. Contrast limit prevents noise amplification in near-flat tiles.

### 15.3 Worked example: PSNR computation

For MSE = 25 (RMSE = 5 gray levels on 0–255): PSNR = 10·log10(255²/25) = 10·log10(2601) ≈ 34.2 dB. A "good" restoration typically targets PSNR > 30 dB; >40 dB is visually near-lossless. Note PSNR ignores perceptual structure — two images with equal PSNR can look very different.

### 15.4 Quick reference: restoration method selection

| Degradation | Classical | Learning-based | Notes |
|---|---|---|---|
| Gaussian noise | BM3D, NLM | DnCNN, MIRNet | BM3D still competitive |
| Salt-pepper | Median | Learned | Median optimal for impulse |
| Motion blur | Wiener (if kernel known) | DeblurGAN, MPRNet | Blind needs kernel estimation |
| Defocus | Wiener | Learning-based | Depth-dependent kernel |
| Low resolution | Example-based | EDSR, SwinIR | Single-image SR = prior-driven |
| Low light | — | Retinex-based, diffusion | Noise + color cast |

## 16. Summary

Image processing transforms raw sensor data into usable images: filtering removes noise while preserving structure; deblurring, super-resolution, and inpainting restore lost information; enhancement improves visual quality; computational photography replaces optical hardware with multi-frame algorithms. Deep learning has dramatically improved restoration quality but faces challenges in real-world generalization, efficiency, and trustworthy restoration. Foundations in filtering theory and image formation remain essential for building robust pipelines.
