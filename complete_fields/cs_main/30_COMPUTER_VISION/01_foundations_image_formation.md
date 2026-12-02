---
id: cv-01
title: "Computer Vision Foundations: Image Formation and Perception"
domain: computer_vision
subdomain: foundations
abstract: "Computer vision enables machines to interpret visual data — from digital images to video streams. This treatise covers the foundational theory: the image formation pipeline (optics, sensor physics, sampling, quantization), the geometry of image projection (pinhole camera, intrinsic/extrinsic parameters, homographies), color science (RGB, color spaces, human color perception), basic image properties (resolution, dynamic range, noise), and the computational principles underlying vision — from biological inspiration to the engineering of modern vision systems."
keywords: [computer vision, image formation, camera geometry, pinhole model, color spaces, sampling, quantization, image sensor, lens optics, homography]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Hartley & Zisserman Multiple View Geometry, Szeliski Computer Vision: Algorithms and Applications, Gonzalez & Woods Digital Image Processing, Forsyth & Ponce Computer Vision: A Modern Approach]
evidence_class: widely_accepted_practice
related: [cv-02, cv-08, cv-09]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/30_COMPUTER_VISION/01_foundations_image_formation.md
document_type: document
last_reviewed: 2026-11-25
---

# Computer Vision Foundations: Image Formation and Perception

## 1. What Is Computer Vision?

Computer vision enables computers to extract meaningful information from visual data — images, video, depth maps. The field spans theory (how light becomes pixels, how geometry projects to images) and applications (recognition, reconstruction, understanding). Core challenge: visual data is high-dimensional, ambiguous, and noisy — a 2D image is a projection of a 3D world, losing depth, occluded surfaces, and much information. Vision systems must invert this lossy projection using priors, geometry, and learning.

## 2. The Image Formation Pipeline

### 2.1 From scene to sensor

Light from a scene passes through a lens, forms an image on a sensor (CCD/CMOS), which converts photons to electrical signals → digitized to pixel values.

**Lens optics**: thin lens equation 1/f = 1/u + 1/v relates focal length (f), object distance (u), image distance (v). Aperture controls light amount and depth of field; shutter speed controls exposure time; ISO/gain amplifies signal (and noise).

**Sensor physics**: CMOS sensors dominate — each pixel has photodiode converting photons to electrons, with color filter array (Bayer pattern — RGGB) for color. Sensor characteristics: quantum efficiency (photon→electron conversion), read noise, dark current (thermal noise), full-well capacity (saturation). Dynamic range: ratio of brightest to darkest detectable — HDR techniques extend this.

### 2.2 Sampling and quantization

Continuous scene → discrete image via two processes:

- **Sampling**: spatial discretization — pixel grid. Nyquist criterion: sample at ≥2× highest spatial frequency to avoid aliasing. Real sensors have anti-aliasing filters (optical low-pass) to prevent moiré patterns.
- **Quantization**: amplitude discretization — pixel values to integers (8-bit = 256 levels per channel, 10/12/14-bit in RAW). Quantization error introduces noise; higher bit depth preserves more information.

### 2.3 Image properties

- **Resolution**: spatial detail — megapixels (width×height). Higher resolution captures finer detail but increases compute/storage.
- **Aspect ratio**: width/height — affects display and processing.
- **Color depth**: bits per channel — 8-bit standard (16.7M colors for RGB), 10/12-bit for HDR/professional.
- **Frame rate**: video — 24/30/60/120fps; higher rates capture faster motion but more data.

## 3. Camera Geometry

Understanding how 3D scenes project to 2D images is fundamental for reconstruction, measurement, and robotics.

### 3.1 Pinhole camera model

Simplest model: light passes through a point (pinhole) onto image plane. Projection equations:

x = f·X/Z, y = f·Y/Z

where (X,Y,Z) is 3D point, f is focal length, (x,y) is image coordinate. This is a perspective projection — preserves straight lines, introduces foreshortening (distant objects smaller).

### 3.2 Camera parameters

**Intrinsic parameters** (camera's internal properties, fixed per camera):

- Focal length (fx, fy) — often different per axis due to sensor geometry.
- Principal point (cx, cy) — where optical axis intersects image plane.
- Skew coefficient — usually zero for modern sensors.

Intrinsic matrix K:
```
[fx  0  cx]
[0  fy  cy]
[0   0   1]
```

**Extrinsic parameters** (camera pose in world): rotation R and translation t — position and orientation of camera relative to world coordinate system.

**Projection**: pixel = K · [R|t] · world_point — combines intrinsics and extrinsics.

### 3.3 Lens distortions

Real lenses deviate from pinhole model:

- **Radial distortion**: barrel/pincushion — straight lines curve near edges. Model: x_distorted = x(1 + k₁r² + k₂r⁴ + k₃r⁶), similarly y.
- **Tangential distortion**: slight decentering — x += 2p₁xy + p₂(r²+2x²), etc.
- **Chromatic aberration**: different wavelengths focus differently — color fringing.

Calibration estimates intrinsic parameters and distortion coefficients — essential for accurate reconstruction. Zhang's method (checkerboard calibration) is standard.

### 3.4 Homographies

A homography is a projective transformation mapping points between two planes (or between images of a planar surface under camera rotation). 8 degrees of freedom (3×3 matrix up to scale). Used for: image stitching (panoramas), planar surface measurement, document rectification, augmented reality alignment.

### 3.5 Epipolar geometry

For two views of same scene: epipolar constraint — corresponding points lie on epipolar lines. Essential/fundamental matrices encode this geometry; enables triangulation (depth from stereo) and structure-from-motion.

## 4. Color Science

### 4.1 Color representation

- **RGB**: additive color — red, green, blue primaries; standard for displays/sensors. Each channel 0-255 (8-bit).
- **CMYK**: subtractive — cyan, magenta, yellow, black; for printing.
- **HSV/HSL**: hue-saturation-value/lightness — intuitive for color manipulation (segmentation, adjustment).
- **YUV/YCbCr**: luminance + chrominance — video compression standard; separates brightness from color.
- **CIELAB/Lab**: perceptually uniform — distances approximate perceived color differences; used for color matching, ΔE metrics.

### 4.2 Human color perception

Trichromatic theory: three cone types (S, M, L) sensitive to short/medium/long wavelengths → color perception. Opponent process: red-green, blue-yellow, luminance channels. Color constancy: perceive object colors as stable under varying illumination — computational challenge (Retinex theory).

### 4.3 Color spaces in CV

RGB for storage/display; HSV for manipulation; Lab for perceptual tasks; grayscale for many algorithms (reduces dimension, focuses on structure). Color is informative but adds complexity — many CV algorithms operate on grayscale or normalized RGB.

## 5. Image Quality and Noise

### 5.1 Noise sources

- **Photon shot noise**: Poisson statistics of photon arrival — fundamental, increases in low light.
- **Read noise**: sensor electronics — fixed pattern + random.
- **Thermal noise (dark current)**: temperature-dependent — long exposures, hot pixels.
- **Quantization noise**: finite bit depth.
- **Compression artifacts**: JPEG blocking, banding — common in web images.

### 5.2 Image quality metrics

- **PSNR** (Peak Signal-to-Noise Ratio): 10·log₁₀(MAX²/MSE) — simple but doesn't correlate perfectly with perceived quality.
- **SSIM** (Structural Similarity): luminance, contrast, structure comparison — better perceptual correlation.
- **LPIPS** (Learned Perceptual Image Patch Similarity): deep features — state-of-art perceptual metric.
- **NIQE, BRISQUE**: no-reference quality metrics — assess without ground truth.

## 6. Computational Principles

### 6.1 Convolution and filtering

Convolution applies kernels (small matrices) to images — fundamental operation for feature extraction, smoothing, edge detection. Linear shift-invariant systems: output = input ⊗ kernel. Implemented efficiently via FFT or optimized libraries (OpenCV, cuDNN).

### 6.2 Sampling theorem and aliasing

Nyquist: sample rate ≥ 2× signal bandwidth. Violation → aliasing (high frequencies appear as low). Anti-aliasing via pre-filtering (blur before downsample). Critical for image resizing, feature pyramid construction.

### 6.3 Frequency domain

Fourier transform decomposes image into frequency components — low frequencies = smooth regions, high frequencies = edges/details. Filtering in frequency domain (low-pass smoothing, high-pass edges) equivalent to spatial convolution. DCT (Discrete Cosine Transform) basis for JPEG compression.

### 6.4 Biological inspiration

Human vision as inspiration: fovea (high-resolution center) vs. periphery (low-res, motion-sensitive); saccades (rapid eye movements); parallel processing streams (ventral 'what' vs. dorsal 'where/how'); Gestalt principles (proximity, similarity, continuity, closure). Modern CV borrows: attention mechanisms (transformers), multi-scale processing (feature pyramids), motion-sensitive pathways (optical flow).

## 7. From Pixels to Understanding

Vision pipeline: image formation → preprocessing (denoising, enhancement) → feature extraction (edges, corners, textures) → mid-level (segmentation, grouping) → high-level (recognition, understanding). Classical CV built each stage with hand-crafted features; modern deep learning learns end-to-end from pixels to task outputs — but understanding image formation remains essential for data augmentation, camera calibration, 3D reconstruction, and debugging model failures.

## 8. Open Problems

- **Robustness**: vision systems fail under distribution shift (lighting, weather, sensor changes) — domain generalization.
- **Interpretability**: why did the model make this decision? Saliency maps, feature visualization — imperfect.
- **Efficiency**: high-resolution, real-time processing on edge devices — model compression, efficient architectures.
- **3D understanding**: recovering 3D structure from 2D images — ill-posed, requires priors/learning.
- **Adversarial robustness**: imperceptible perturbations cause catastrophic failures — security concern.

## 9. Formal Model of Image Formation

### 9.1 Radiometry and photometry

Image formation begins with light. **Radiometry** measures radiant energy in physical units: radiant flux Φ (watts), irradiance E (W/m²), radiance L (W/(sr·m²)), and exitance M. **Photometry** weights these quantities by the human luminous-efficiency function V(λ), producing luminous flux (lumens), illuminance (lux), and luminance (cd/m²). A camera sensor responds to photon count, not watts — which is why the photon-noise floor, not watts-per-pixel, sets the ultimate sensitivity of a detector.

The **bidirectional reflectance distribution function (BRDF)** f_r(ω_i, ω_o) describes how a surface scatters incident light into outgoing directions. The radiance observed at a pixel from a Lambertian surface element is

L_o = (ρ_d / π) · E_i,

where ρ_d is diffuse albedo and E_i is incident irradiance. Real surfaces mix diffuse (Lambertian), specular (mirror-like), and retroreflective components; the BRDF is central to both physics-based rendering and inverse graphics.

### 9.2 The pinhole camera and homogeneous coordinates

The ideal pinhole camera maps a 3D point **X** = (X, Y, Z) in camera coordinates to pixel (u, v) by perspective division:

x = f·X/Z,  y = f·Y/Z,  u = c_x + x,  v = c_y + y

In homogeneous coordinates the projection is a single 3×4 matrix **P** = **K** [**R** | **t**], where

**K** = [[f_x, s, c_x], [0, f_y, c_y], [0, 0, 1]]

is the intrinsic matrix, f_x and f_y the focal lengths in pixel units (f_x = f·s_x where s_x is pixel pitch), s the skew (usually ≈0), and (c_x, c_y) the principal point. The rotation **R** and translation **t** form the extrinsic matrix mapping world points into the camera frame. A full derivation: a point at depth Z projects to sensor coordinates proportional to f/Z — hence the 1/Z dependence that makes near objects appear disproportionately large and gives depth cues.

**Worked example.** Suppose f = 50 mm, pixel pitch 5 µm, so f_x = f_y = 10,000 px; principal point (640, 480); a point at camera coordinates (0.1, −0.05, 2.0) m. Then x = 10000·0.1/2 = 500, y = 10000·(−0.05)/2 = −250, giving pixel (1140, 230) for a 1280×960 image — off-center right and above center, consistent with the point's position.

### 9.3 Lens distortion

Real lenses deviate from the pinhole model. The standard model (used in OpenCV's `calibrateCamera`) is:

x_d = x(1 + k_1 r² + k_2 r⁴ + k_3 r⁶) + 2p_1 xy + p_2(r² + 2x²)
y_d = y(1 + k_1 r² + k_2 r⁴ + k_3 r⁶) + p_1(r² + 2y²) + 2p_2 xy

where (x, y) are normalized undistorted coordinates, r² = x² + y², k_i are radial coefficients (barrel/pincushion) and p_i tangential coefficients (sensor/lens misalignment). Fisheye lenses require an equidistant or stereographic model instead of this polynomial. Distortion grows quadratically-to-quartically with distance from the principal point — another reason center-crop is a cheap rectification trick.

### 9.4 Imaging a scene: the full chain

Radiance field L(x, ω) → lens gathers rays over solid angle Ω → irradiance on sensor E = ∫ L cos⁴θ dΩ (the cos⁴ falloff, or vignetting, is fourth-power because of projection geometry) → photons → electrons (quantum efficiency η) → voltage → ADC → digital counts. Every stage loses information: lens aberrations, vignetting, Bayer subsampling, noise, quantization. Understanding this chain explains why "just use a bigger sensor" trades resolution for noise, why pixel binning helps low light, and why computational photography (multi-frame fusion) compensates for physics.

## 10. Sensor Physics in Depth

### 10.1 Noise model

The dominant noise sources, in order of typical importance:

- **Photon shot noise**: photon arrival is Poisson; variance equals mean. In photon-limited regimes SNR = √N where N is detected photons — the fundamental limit. Doubling exposure time or aperture area (2× light) improves SNR by √2.
- **Read noise**: electronics noise added per pixel during charge→voltage conversion, typically ~1–10 e⁻ RMS. Dominates in bright, short-exposure regimes.
- **Dark current**: thermal electrons accumulating with exposure time and temperature; doubles roughly every 6–8 °C. Mitigated by cooling (astronomy) or dark-frame subtraction.
- **Fixed-pattern noise**: per-pixel offset/gain variations; corrected by flat-field calibration (divide by a uniformly-lit reference image).
- **Quantization noise**: uniform in [−Δ/2, Δ/2] with Δ = full-scale/counts; variance Δ²/12.

Total SNR ≈ signal / √(signal + read² + dark·t + ...). A useful rule: for a well-exposed 8-bit image (say 50% saturation), photon noise dominates; for night photography read noise dominates — which is why computational photography merges frames.

### 10.2 Dynamic range and bit depth

Dynamic range is the ratio of saturation to noise floor, often expressed in stops (factors of 2) or EV. A scene's dynamic range can exceed 100 dB (e.g., a window and a shadowed interior); a single 14-bit sensor capture typically covers ~70–80 dB, forcing a choice between blown highlights and crushed shadows — the motivation for HDR bracketing. Bit depth matters nonlinearly: going from 8 to 10 bits halves the quantization step in each channel, visibly reducing banding in gradients (skies, skin tones).

### 10.3 Color filter arrays and demosaicing

The Bayer pattern places one color filter per pixel (typically RGGB: 50% green, 25% red, 25% blue) because the human eye is most sensitive to green. **Demosaicing** interpolates the two missing color channels at each pixel. Simple bilinear interpolation causes zipper artifacts on edges; edge-directed methods (AHD, Malvar) and learning-based demosaicers reduce them. Because Bayer subsampling halves effective resolution per channel, "12 MP" sensors produce ~3 MP of red/blue data — a fact often obscured in marketing.

### 10.4 Rolling vs. global shutter

CMOS sensors commonly read out rows sequentially (**rolling shutter**): fast motion produces skew (a propeller blade appears bent; a rotating fan looks wavy). Global shutter exposes and reads all pixels simultaneously at higher cost. Flash photography on phones uses a second "global-ish" exposure to freeze motion — computational compensation for a hardware limitation.

## 11. Sampling, Aliasing, and the Modulation Transfer Function

### 11.1 A worked aliasing example

Consider a 1-D sinusoid x(t) = cos(2π f t) sampled at rate f_s. The Nyquist condition requires f_s > 2f. If f = 0.8 f_s (above Nyquist), the samples are indistinguishable from a sinusoid at f' = f_s − f = 0.2 f_s — the high frequency "folds" into a low frequency. In 2-D images this produces moiré (fabric patterns, brick walls) and jagged diagonal edges (staircasing). Anti-aliasing filters (optical low-pass on the sensor, or digital blur before downsampling) attenuate frequencies above Nyquist before sampling destroys them irreversibly.

### 11.2 MTF and resolution

The **modulation transfer function** MTF(f) is the Fourier transform of the point spread function, normalized to MTF(0) = 1. A perfect lens+sensor has MTF ≈ 1 up to Nyquist; real systems roll off earlier due to diffraction (Airy disk: angular resolution θ ≈ 1.22λ/D), aberrations, defocus, and pixel integration. Two "12 MP" cameras can differ enormously in effective resolution because MTF, not pixel count, determines how much fine detail survives. Diffraction sets a hard bound: for aperture D and wavelength λ ≈ 550 nm, the smallest resolvable feature is ~1.22λ/D regardless of sensor resolution.

### 11.3 Practical implications for pipelines

- Downsampling must be preceded by low-pass filtering (Gaussian pyramid construction does this via repeated blur+decimate).
- Feature detectors operate at multiple scales precisely because a fixed-size kernel sees different spatial frequencies at different scales.
- JPEG blocking artifacts are partly an aliasing story: 8×8 DCT blocks quantize high frequencies unevenly.
- Super-resolution is only possible where aliasing has *not* fully destroyed information — single-image SR relies on learned priors, not recovered frequencies.

## 12. Exercises and Further Reading

**Exercises.**

1. Derive the homogeneous projection **p** ∝ **P** **X** from the pinhole equations, and show that a point at infinity (Z → ∞ in camera frame) maps via the left 3×3 block of **P** alone.
2. Compute the pixel coordinate of a point 1 m directly in front of a camera with f_x = 800 px, c = (320, 240), at depths Z = 1 m, 2 m, 4 m. What does the spacing pattern tell you about depth cues?
3. A sensor has read noise 3 e⁻, quantum efficiency 0.6, and receives 10,000 photons/pixel. Estimate signal electrons and SNR. At what photon count does shot noise equal read noise?
4. A 24 MP Bayer sensor has equal red/green/blue pixel counts split as 50/25/25. How many green photosites are there, and what is the effective green resolution relative to total?
5. A 4K video (3840×2160) is displayed on a 1080p screen. Explain why direct subsampling causes aliasing and what pre-filter OpenCV's `INTER_AREA` applies.
6. Given radial distortion coefficients k_1 = −0.2, k_2 = 0.05, compute the distorted position of normalized point (0.3, 0.1) and comment on barrel vs. pincushion sign conventions.

**Further reading.**

- Hartley & Zisserman, *Multiple View Geometry in Computer Vision* — the standard reference for projection, calibration, and epipolar geometry.
- Szeliski, *Computer Vision: Algorithms and Applications* — chapters on image formation and the camera.
- Goodman, *Introduction to Fourier Optics* — diffraction, MTF, and the physics of imaging.
- Hasinoff & Durand, "Noise-optimal capture for high dynamic range photography" (SIGGRAPH 2015) — principled treatment of exposure and noise trade-offs.
- Healey & Kondepudy, *Radiometric CCD Camera Calibration and Control* — practical sensor calibration.

## 13. Additional Worked Examples

### 13.1 Worked example: vignetting falloff

For a lens with f-number N, the irradiance at image height r falls approximately as cos⁴θ relative to the center, where θ is the chief-ray angle. For a 90° diagonal field of view (θ_max ≈ 45° at the corner), cos⁴(45°) ≈ 0.25 — corners receive roughly one quarter of center irradiance before correction. This is why wide-aperture lenses vignette visibly wide open and improve stopped down, and why computational vignetting correction (flat-field or learned) is standard in computational photography pipelines.

### 13.2 Worked example: Bayer channel resolution

A "12 MP" sensor marketed as 4000×3000 contains 12,000,000 photosites but only 6,000,000 green, 3,000,000 red, and 3,000,000 blue. After demosaicing each pixel has three values, but the red and blue channels carry information sampled at half the linear resolution of green in each direction — effective Nyquist for red/blue is ~half the sensor's. This is one reason RGB sensors lose detail compared to the megapixel count suggests, and why "quad Bayer" sensors (binning 2×2 same-color sites) trade resolution for sensitivity.

### 13.3 Worked example: rolling-shutter skew

A camera with 30 fps readout and ~20 ms row-read time captures a fast-moving object with skew proportional to its velocity: an object moving at 10 m/s at 5 m distance subtends ~0.3°/frame; over 20 ms of readout it moves ~0.11 m, shifting the image by tens of pixels between top and bottom rows. Flash synchronization (second-curtain or global-reset exposure) freezes this; video of propellers and sports shows characteristic bending.

### 13.4 Quick reference: key quantities

| Quantity | Symbol | Typical range | Notes |
|---|---|---|---|
| Focal length | f | 1–500 mm equiv. | Determines field of view |
| f-number | N | f/1.4–f/22 | Light gathering ∝ 1/N² |
| Pixel pitch | — | 0.8–5 µm | Smaller = more noise per photon |
| Full well | — | 10k–100k e⁻ | Saturation capacity |
| Read noise | — | 1–15 e⁻ RMS | Post-ISO amplification floor |
| Dynamic range | — | 60–90 dB | Scene-dependent |

## 14. Summary

Computer vision begins with understanding how images form: optics, sensors, sampling, and geometry. The pinhole camera model and its parameters underpin reconstruction and measurement; color science informs representation; noise and quality metrics guide preprocessing. Modern deep learning learns from pixels, but foundational knowledge of image formation remains essential for building robust, interpretable, and efficient vision systems.
