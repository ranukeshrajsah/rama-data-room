---
id: dm-002
title: "Digital Audio and Video: Signal Processing and Compression"
domain: digital_media_and_games
subdomain: signal_processing_compression
abstract: "Digital audio and video are sampled, quantized representations of analog signals processed through sophisticated compression algorithms. This treatise covers the signal processing foundations (sampling, Fourier analysis, psychoacoustics/psychovisuals), audio compression (MP3, AAC, Opus, FLAC), video compression (MPEG family, H.264, H.265, AV1, AV2), and the perceptual coding principles that make modern media possible."
keywords: [digital audio, digital video, compression, MP3, AAC, Opus, FLAC, H.264, H.265, AV1, AV2, psychoacoustics, psychovisuals, sampling]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Shapiro, 'Embedded Multimedia' (2008)", "Sayood, 'Introduction to Data Compression' (2012)", "Wiegand et al., 'Overview of the H.264/AVC Video Coding Standard' (2003)", "AV1/AV2 specification documents"]
evidence_class: mathematically_proven
related: [dm-001, dm-003, dm-004]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/44_DIGITAL_MEDIA_AND_GAMES/dm-002_digital_audio_video.md
document_type: document
last_reviewed: 2026-11-25
---

# Digital Audio and Video: Signal Processing and Compression

Digital audio and video are representations of continuous analog signals as discrete samples. The transformation from analog to digital involves sampling (measuring the signal at discrete time intervals) and quantization (representing each measurement with finite precision). Compression reduces the resulting data volumes using perceptual models that exploit the limitations of human hearing and vision. This treatise covers the signal processing foundations and compression algorithms that make modern media possible.






## The analog-to-digital conversion

### Sampling

The **Nyquist-Shannon sampling theorem** states that a bandlimited signal can be perfectly reconstructed from samples taken at twice the maximum frequency. For audio, human hearing extends to ~20 kHz, so CD-quality audio samples at 44.1 kHz. For video, the sampling is spatial (pixels) and temporal (frames).

### Quantization

Each sample is quantized to a finite number of bits. Audio typically uses 16 bits (CD) or 24 bits (professional). Quantization introduces noise; the signal-to-noise ratio is approximately 6 dB per bit. Dithering adds controlled noise to reduce quantization distortion.

## Audio compression

Audio compression exploits **psychoacoustic** principles—properties of human hearing that allow perceptual redundancy to be removed.

### Psychoacoustic masking

The human auditory system cannot perceive sounds masked by louder sounds at nearby frequencies. This **frequency masking** and **temporal masking** allow encoders to discard inaudible components.

### Transform coding

Audio is transformed from time domain to frequency domain using the **Modified Discrete Cosine Transform (MDCT)**. The MDCT provides good frequency resolution for perceptual modeling. The transform coefficients are quantized based on perceptual importance and entropy-coded.

### MP3 (MPEG-1/2 Audio Layer III)

MP3 (1993) was the first widely successful audio compression format. It uses MDCT, psychoacoustic modeling, and Huffman coding to achieve ~10:1 compression (128 kbps vs. 1.4 Mbps CD). MP3's success launched the digital music revolution.

### AAC (Advanced Audio Coding)

AAC (1997) improved on MP3 with better compression efficiency, support for higher sample rates and more channels, and better handling of transients. AAC is the standard for iTunes, YouTube, and most streaming services. AAC-LC is the most common profile; HE-AAC adds spectral band replication for low bitrates.

### Opus

Opus (2012) is a modern audio codec designed for both speech and music, supporting bitrates from 6 kbps (speech) to 510 kbps (high-quality music). It uses SILK (speech-optimized) and CELT (music-optimized) algorithms, switching between them based on content. Opus is the standard for WebRTC, Discord, and modern streaming.

### FLAC and lossless

FLAC (Free Lossless Audio Codec) compresses audio without loss, typically achieving 50–70% of original size. It uses linear prediction and Rice coding. FLAC is the standard for archival audio.

## Video compression

Video compression is far more complex than audio: it must handle spatial redundancy (within frames), temporal redundancy (between frames), and perceptual redundancy (what humans can see).

### Block-based motion compensation

Video codecs divide frames into blocks (typically 16×16 or smaller) and encode each block by predicting it from a reference frame using **motion vectors**. If a block hasn't moved, only the motion vector is coded; if it has, the residual (difference) is coded.

### Transform coding

Residuals are transformed using the **Discrete Cosine Transform (DCT)** or newer transforms (DST, integer transforms). Transform coefficients are quantized—coarser quantization for less important coefficients. Quantization is the primary source of compression and quality loss.

### Entropy coding

Quantized coefficients are entropy-coded using **Context-Adaptive Binary Arithmetic Coding (CABAC)** (in H.264/HEVC) or **Asymmetric Numeral Systems (ANS)** (in AV1/AV2).

### Intra vs. inter prediction

- **Intra frames (I-frames)**: coded independently, serve as reference points.
- **Predicted frames (P-frames)**: coded using motion compensation from previous frames.
- **Bidirectional frames (B-frames)**: coded using motion compensation from both past and future frames.

### MPEG-2 and H.264/AVC

**MPEG-2** (1994) was the first widely deployed digital video standard (DVD, digital TV). **H.264/AVC** (2003) revolutionized video compression with CABAC, multiple reference frames, and flexible macroblock partitioning, achieving 2–3× better compression than MPEG-2 at the same quality.

### H.265/HEVC

**H.265/HEVC** (2013) improved compression by another 40–50% over H.264, supporting up to 8K resolution and 4:2:2/4:4:4 chroma. It is used for 4K streaming, broadcast, and storage. However, HEVC licensing is complex (patent pools), which slowed adoption.

### AV1

**AV1** (2018) is the open, royalty-free codec developed by the Alliance for Open Media (AOMedia). It achieves similar compression to HEVC but with no patent licensing fees. AV1 is supported by YouTube, Netflix, and major browsers.

### AV2

**AV2** (in development) aims to further improve compression, targeting 30% better than AV1. It is being developed by AOMedia with support from major tech companies.

## Perceptual coding principles

Both audio and video compression exploit perceptual limitations:

- **Frequency masking** (audio): louder sounds mask quieter nearby frequencies.
- **Temporal masking** (audio): recent sounds mask subsequent quieter sounds.
- **Spatial masking** (video): edges and textures mask nearby details.
- **Motion masking** (video): moving objects mask artifacts in their vicinity.
- **Contrast sensitivity** (video): humans are less sensitive to detail in low-contrast regions.
- **Color perception** (video): humans are less sensitive to color detail than luminance detail—chroma subsampling (4:2:0) exploits this.

## Rate control and quality

Compression requires balancing bitrate and quality:

- **Constant bitrate (CBR)**: fixed bitrate, variable quality.
- **Variable bitrate (VBR)**: variable bitrate, more consistent quality.
- **Constant quality (CQ/CRF)**: target quality, variable bitrate. CRF (Constant Rate Factor) in x264/x265 is the standard for quality-focused encoding.
- **Adaptive bitrate streaming**: multiple quality levels, client selects based on bandwidth.

## Hardware acceleration

Modern CPUs and GPUs include dedicated hardware for encoding/decoding:

- **Intel Quick Sync**: H.264, H.265, VP9, AV1 encoding/decoding.
- **NVIDIA NVENC/NVDEC**: hardware encode/decode for NVIDIA GPUs.
- **Apple VideoToolbox**: hardware acceleration on Apple silicon.
- **ARM Mali/VideoCore**: hardware on mobile SoCs.

Hardware acceleration enables real-time encoding/decoding on consumer devices, making HD/4K video practical on phones and laptops.

## Assessment

Digital audio and video compression are remarkable achievements: they reduce data volumes by factors of 10–100× while maintaining perceptual quality. The field has evolved from simple transform coding to sophisticated perceptual models and machine learning-based approaches. The trend is toward better compression (AV1/AV2), lower latency (low-delay codecs), and immersive formats (VR/AR, 360° video). The fundamental insight—that human perception has exploitable limitations—will continue to drive innovation.

## Signal representations in depth

### The sampling theorem and its limits

The Nyquist–Shannon theorem guarantees perfect reconstruction of a bandlimited signal sampled at $f_s > 2B$, where $B$ is the signal bandwidth. Real signals are never perfectly bandlimited, so a low-pass **anti-aliasing filter** must remove energy above $f_s/2$ before quantization. In practice the filter is imperfect: aliasing artifacts appear as harsh high-frequency content when a downsampling step omits it. This is why professional audio chains sample at 96 kHz even when the final deliverable is 44.1 kHz — headroom lets filters roll off gradually instead of abruptly.

### Quantization and signal-to-noise ratio

For a uniform quantizer with step size $\Delta$, the quantization error is approximately uniform over $[-\Delta/2, \Delta/2]$, giving mean-square error $\Delta^2/12$. For a full-scale sine wave of amplitude $A$, the signal-to-noise ratio is

$$\mathrm{SNR} \approx 6.02\,b + 1.76 \;\text{dB},$$

where $b$ is the bit depth. Sixteen bits gives ~98 dB SNR — below the threshold of hearing for most listeners in most environments, which is why 16-bit audio is "transparent" in practice. Twenty-four-bit recording (~146 dB) leaves headroom for heavy processing without exposing quantization noise. **Dithering** decorrelates quantization error from the signal; without it, low-level signals quantize to a periodic pattern that sounds like distortion rather than noise.

### The Fourier view of compression

Both MDCT-based audio coding and DCT-based video coding rest on one observation: natural signals concentrate their energy in a small fraction of transform coefficients. A pure tone occupies one frequency bin; a typical audio frame spreads energy across bins according to the signal's spectrum. Quantization then allocates fewer bits to small coefficients — often zeroing them entirely — because the error they introduce is masked or below the noise floor. Entropy coding (Huffman or arithmetic coding) compresses the remaining sparse coefficient stream.

## Audio codec architecture

A modern perceptual audio encoder runs a pipeline per frame:

1. **Time–frequency analysis**: windowed MDCT produces spectral coefficients. Frame sizes trade frequency resolution against time resolution; short frames track transients, long frames resolve low frequencies.
2. **Psychoacoustic modeling**: the encoder computes a masking threshold curve — the level below which noise is inaudible given the current signal — using models of simultaneous and temporal masking. This curve sets the allowable quantization noise per frequency band.
3. **Bit allocation**: bits are distributed across bands to keep quantization noise just under the masking threshold, minimizing rate for a target distortion.
4. **Quantization and entropy coding**: coefficients are quantized and the resulting symbols entropy-coded (Huffman in most codecs, range coding in some).

### Worked example: bit-rate savings from masking

Consider a 44.1 kHz stereo signal. Uncompressed it needs ~1.41 Mbps. A masking-model encoder might determine that, in a given 20 ms frame, only frequencies between 200 Hz and 16 kHz carry audible content at the current level, and that within that band roughly half the coefficients can be quantized to zero without audible effect. If the entropy-coded output averages 64 kbps, the codec achieves ~22:1 compression — precisely the regime where MP3/AAC/Opus operate at high quality.

### Codec comparison

| Codec | Year | Bitrate range | Strengths | Typical use |
|---|---|---|---|---|
| MP3 | 1993 | 32–320 kbps | Ubiquitous, simple | Legacy music files, podcasts |
| AAC-LC | 1997 | 32–256 kbps | Better quality/bit than MP3 | iTunes, YouTube, broadcast |
| HE-AAC | ~2000 | 8–64 kbps | Spectral band replication | Low-bandwidth streaming, DAB |
| Opus | 2012 | 6–510 kbps | Speech+music, low delay | WebRTC, Discord, VoIP |
| FLAC | 2001 | lossless ~50–70% | Bit-exact, fast decode | Archival, audiophile |

## Video codec internals

### Prediction hierarchy

Video codecs exploit three levels of redundancy:

- **Spatial (intra)**: within a frame, neighboring pixels correlate. Transform coding + quantization compresses this.
- **Temporal (inter)**: consecutive frames share content. Motion compensation predicts a block from a reference frame; only the residual is coded. Multiple reference frames and weighted prediction extend the search window.
- **Perceptual**: quantization noise is shaped to hide in textured regions and along edges where the eye is least sensitive — controlled by the quantization parameter (QP) and psycho-visual tuning.

### Group of pictures (GOP) structure

Encoders structure frames into a GOP: an I-frame anchors random access; P-frames predict forward; B-frames predict bidirectionally. Larger GOPs compress better (more B-frames) but increase seek latency and error propagation — a corrupted P-frame corrupts everything predicted from it until the next I-frame. Typical GOPs run 1–2 seconds; live encoding uses shorter GOPs for resilience.

### CABAC and context modeling

H.264/HEVC's CABAC encodes each syntax element with a probability model conditioned on neighboring syntax elements — the same coefficient is coded cheaper when neighbors suggest it will be small or zero. AV1/AV2 use ANS-based multi-symbol arithmetic coding with learned or hand-tuned probability models, plus tools like palette mode, intra block copy, and directional transforms that target screen content and specific artifact classes.

### HEVC's CTU and quadtree partitioning

HEVC replaced H.264's fixed macroblocks with Coding Tree Units (CTUs, up to 64×64) partitioned by a quadtree: each CTU can split into four sub-blocks recursively, down to 4×4. This lets the encoder use large blocks for smooth areas and small blocks for detailed edges, and supports asymmetric partitions (rectangular splits) that better match object boundaries. The flexibility costs encoder complexity — HEVC encodes are typically several times slower than H.264 at equivalent quality settings.

## Rate–distortion theory applied

Compression is fundamentally a rate–distortion optimization: for a given bit budget $R$, minimize distortion $D$, or vice versa. The Lagrangian $J = D + \lambda R$ converts the constrained problem into an unconstrained one; the encoder sweeps $\lambda$ (via the QP) to trace the rate–distortion curve. Two practical consequences:

- **Diminishing returns**: each additional bit buys less quality. The "knee" of the curve is where most services operate.
- **Content dependence**: the curve shifts with content — high-motion sports video needs 2–3× the bits of a static interview at the same QP, which is why per-title bitrate ladders outperform fixed ladders.

## Exercises

1. Compute the theoretical SNR of 8-bit, 16-bit, and 24-bit quantization using $6.02b + 1.76$. At what bit depth does quantization noise fall below typical ambient noise (~30 dBA)?
2. Explain why a 48 kHz sample rate is preferred over 44.1 kHz for video production even though both exceed the 20 kHz hearing limit. Consider aliasing, filter rolloff, and resampling.
3. A video encoder produces an I-frame every 2 seconds. If a P-frame is lost mid-GOP, how many frames are affected? How does B-frame usage change the answer?
4. Compare MDCT (audio) and DCT (video) transforms: what properties make each suitable for its domain, and why does video additionally need motion compensation?

## Further reading

- Shapiro, *Embedded Multimedia* — balanced coverage of audio and video coding.
- Sayood, *Introduction to Data Compression* — rigorous treatment of transforms and entropy coding.
- Wiegand et al., "Overview of the H.264/AVC Video Coding Standard," *IEEE Trans. CSVT* (2003).
- The AV1 Bitstream & Decoding Process Specification (AOMedia) — the definitive open codec reference.

## Lossy vs. lossless: when each is correct

The choice between lossy and lossless coding is a systems decision, not merely a quality preference. Lossless coding preserves every bit and is mandatory where downstream processing depends on exact values: medical imaging (a single altered pixel can change a diagnosis), archival masters, scientific data, and any pipeline where multiple encode/decode generations must not accumulate error. Lossy coding is appropriate when the consumer is a human sensory system with known thresholds — audio playback, video display, image viewing — because bits spent below the perceptual threshold buy nothing.

A useful rule of thumb: if the data will be transformed again before display (e.g., a video that will be re-encoded, cropped, or analyzed), preserve quality headroom; if it goes straight to a screen or speaker at a fixed bitrate, spend bits only where perception rewards them.

### Generation loss

Repeated lossy encode/decode cycles compound artifacts — each generation adds quantization noise that the next encoder then wastes bits coding. Professional workflows therefore keep a lossless or visually-lossless master (e.g., ProRes, DNxHR, FFV1, or high-bitrate mezzanine codecs) and generate distribution encodes only at the end. "Visually lossless" codecs target a quality high enough that no human can distinguish output from source under normal viewing, typically at 3–6× the final distribution bitrate.

## Low-latency and real-time coding

Interactive applications — video conferencing, cloud gaming, remote control — impose a latency budget far tighter than streaming's seconds-long buffer. Low-delay codec design trades compression efficiency for immediacy:

- **Reduced lookahead**: encoders normally analyze future frames to make better decisions; low-delay modes restrict lookahead to near zero.
- **No B-frames**: bidirectional prediction requires the decoder to hold frames until their references arrive, adding delay; low-delay streams use only I/P frames.
- **Short GOPs or all-intra**: frequent I-frames enable rapid random access and error recovery but cost bitrate.
- **Specialized tools**: Opus's SILK/CELT hybrid, and low-delay configurations of H.264/HEVC/AV1, expose parameters that trade quality for frame-delay.

A video call tolerates perhaps 150–300 ms of glass-to-glass delay before interaction feels broken; broadcast contribution links target under one second; one-way streaming tolerates several seconds. The codec is only one term in that budget — capture, network transit, jitter buffering, and render all contribute.

## Objective vs. subjective quality metrics

How do we measure whether a codec is "good"? Two families of metrics exist:

- **Objective, full-reference**: PSNR and SSIM compare output to the original pixel-by-pixel. PSNR is simple but poorly correlated with perception; SSIM models local luminance, contrast, and structure and correlates better. Both require the uncompressed reference.
- **Objective, no-reference and learned**: VMAF (Netflix) and newer learned metrics train on human opinion scores to predict perceived quality without a reference, and to weight errors by visibility.
- **Subjective**: standardized testing (ITU-R BT.500 methodologies) has human viewers rate clips; this is the ground truth but is expensive and slow.

Codec development increasingly uses learned metrics as proxies for human judgment during encoder tuning, reserving subjective tests for final validation.

## Exercises (continued)

5. A conferencing product must support 720p at 30 fps within a 300 kbps uplink. Which codec family and configuration would you choose, and what compromises are unavoidable?
6. Explain why all-intra codecs exist (e.g., for video editing) despite being less efficient than inter-coded streams. What property do they guarantee that P/B-frame streams cannot?
7. A service stores both a ProRes master and H.264 distribution files. A user reports a color shift only in the H.264 version. List three points in the pipeline where chroma subsampling or color-space conversion could introduce it.
8. Estimate the bitrate savings of HEVC over H.264 for a typical 1080p stream and explain which HEVC tools contribute most of the gain.
9. A lossy codec achieves 40 dB PSNR at 4 Mbps while a competing codec achieves 38 dB at 2 Mbps. Without running a subjective test, explain why the second codec might still be preferable for a streaming service.
10. Derive the quantization SNR formula $6.02b + 1.76$ from first principles, stating your assumptions about the input signal and quantizer.
