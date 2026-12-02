---
domain_id: AIIS-08-044
title: Visual Generation and Editing — Image Synthesis, Restoration, and Style Transfer
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div06-08
keywords: [visual generation, text-to-image, image-to-image, inpainting, outpainting, super-resolution, style transfer, image restoration, diffusion models]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/08_COMPUTER_VISION_PERCEPTION/CH044_VISUAL_GENERATION_AND_EDITING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Visual Generation and Editing — Image Synthesis, Restoration, and Style Transfer

## Abstract

Visual generation enables machines to create, modify, and enhance images. This chapter surveys generative approaches for image synthesis (text-to-image, class-conditional, unconditional), image-to-image translation (style transfer, super-resolution, colorization), editing operations (inpainting, outpainting, object removal/addition), and restoration (denoising, deblurring, dehazing). We examine GAN-based methods (StyleGAN, Pix2Pix, CycleGAN), diffusion-based methods (Stable Diffusion, DALL-E, Imagen), and emerging approaches (flow matching, consistency models). The chapter addresses challenges: controllability, consistency, physical realism, ethical concerns (deepfakes, copyright), and evaluation metrics. Evidence labels distinguish established techniques from emerging approaches and contested claims about photorealism and artistic capability.

## Keywords
visual generation, text-to-image, image-to-image, inpainting, outpainting, super-resolution, style transfer, image restoration

## 1. Generative Models for Vision

### 1.1 GANs for Image Generation

- **DCGAN**: convolutional GAN for stable image generation.
- **StyleGAN**: style-based generator; high-fidelity faces, controllable attributes.
- **BigGAN**: large-scale class-conditional generation.
- **StyleGAN3**: translation/rotation equivariance.
- **Limitations**: mode collapse, training instability, no likelihood [ESTABLISHED].

### 1.2 Diffusion Models for Images

- **DDPM**: denoising diffusion probabilistic models.
- **Latent Diffusion**: operate in VAE latent space (Stable Diffusion).
- **DiT**: diffusion transformer architecture.
- **Flow matching**: continuous normalizing flows.
- **Consistency models**: one-step generation.

### 1.3 Autoregressive Models

- **PixelCNN**: autoregressive pixel generation.
- **VQ-VAE + Transformer**: discrete token generation.
- **Parti, Muse**: text-to-image via autoregressive modeling.

## 2. Text-to-Image Generation

### 2.1 Task Definition

Generate image from natural language description:

- **Input**: text prompt (e.g., "a cat sitting on a windowsill").
- **Output**: photorealistic or artistic image.
- **Challenges**: semantic alignment, compositional reasoning, text rendering.

### 2.2 Key Models (Dated Snapshot)

- **DALL-E 2/3** (OpenAI): high-quality, diverse generation.
- **Stable Diffusion** (Stability AI): open-source, customizable.
- **Imagen** (Google): large-scale diffusion, photorealistic.
- **Midjourney**: artistic, high aesthetic quality.
- **Ideogram, Flux**: strong text rendering.
- **Open source**: SDXL, SD3, Kandinsky, PixArt.

### 2.3 Architecture Patterns

- **Text encoder**: CLIP, T5, LLM-based encoding.
- **Diffusion backbone**: U-Net or transformer in latent space.
- **Cross-attention**: text conditioning via attention.
- **VAE**: compress images to latent space for efficiency.

### 2.4 Control and Conditioning

- **Classifier-free guidance**: balance fidelity and diversity.
- **ControlNet**: spatial conditioning (edges, depth, pose).
- **LoRA/Adapters**: fine-tune for specific styles/subjects.
- **Inpainting/outpainting**: partial image generation.

## 3. Image-to-Image Translation

### 3.1 Style Transfer

Apply artistic style to content image:

- **Optimization-based**: Gatys et al.; slow but flexible.
- **Feed-forward**: Johnson et al.; fast but limited styles.
- **GAN-based**: CycleGAN, MUNIT, StarGAN for unpaired translation.
- **Diffusion-based**: SDEdit, DiffStyle; high quality.
- **Applications**: art, design, photo editing.

### 3.2 Colorization

Add color to grayscale images:

- **Classical**: histogram matching, color transfer.
- **Deep learning**: CNNs, transformers; DeOldify, DDColor.
- **Challenges**: color ambiguity, historical accuracy.

### 3.3 Super-Resolution

Upscale low-resolution images:

- **Classical**: bicubic interpolation, Lanczos.
- **Deep learning**: SRCNN, EDSR, SRGAN, ESRGAN, SwinIR.
- **Diffusion-based**: SR3, StableSR; photorealistic details.
- **Applications**: medical imaging, satellite imagery, restoration.

### 3.4 Other Image-to-Image Tasks

- **Deblurring**: remove motion/defocus blur.
- **Denoising**: remove sensor/ compression noise.
- **Dehazing**: remove atmospheric haze.
- **Inpainting**: fill missing regions.
- **Outpainting**: extend image beyond borders.

## 4. Image Editing

### 4.1 Inpainting

Fill missing/corrupted regions:

- **Classical**: exemplar-based, patchmatch.
- **Deep learning**: Context Encoder, LaMa, MAT.
- **Diffusion-based**: Stable Diffusion Inpainting; high quality.
- **Applications**: object removal, restoration, creative editing.

### 4.2 Outpainting

Extend image beyond original boundaries:

- **Methods**: similar to inpainting but for borders.
- **Challenges**: maintaining consistency, plausible continuation.

### 4.3 Object Manipulation

- **Add objects**: generate new objects in scene.
- **Remove objects**: erase objects seamlessly.
- **Replace objects**: swap object categories.
- **Modify attributes**: change color, size, pose.

### 4.4 Semantic Editing

- **GAN inversion**: map image to latent space for editing.
- **Text-guided editing**: modify image via text instructions.
- **Mask-based editing**: specify regions to edit.
- **Challenges**: preserving identity, maintaining consistency.

## 5. Image Restoration

### 5.1 Denoising

Remove noise while preserving details:

- **Classical**: Gaussian, median, bilateral filtering.
- **Deep learning**: DnCNN, NAFNet, Restormer.
- **Challenges**: real noise vs synthetic, detail preservation.

### 5.2 Deblurring

Remove blur:

- **Motion blur**: camera shake, object motion.
- **Defocus blur**: lens aperture.
- **Methods**: CNNs, transformers; DeblurGAN, MIMO-UNet.

### 5.3 Dehazing and Deraining

- **Dehazing**: remove atmospheric haze (AOD-Net, FFA-Net).
- **Deraining**: remove rain streaks (RESCAN, MSPFN).

### 5.4 JPEG Artifacts Removal

- **Compression artifacts**: blockiness, ringing.
- **Methods**: ARCNN, DnCNN-3, SwinIR.

## 6. Evaluation

### 6.1 Image Quality Metrics

- **PSNR, SSIM**: pixel-level fidelity (limited perceptual correlation).
- **LPIPS**: learned perceptual similarity.
- **FID, KID**: distribution-level quality.
- **IS**: diversity and quality.

### 6.2 Task-Specific Metrics

- **Perceptual quality**: human preference studies.
- **Faithfulness**: does output match input/condition?
- **Consistency**: temporal/spatial coherence.

### 6.3 Human Evaluation

- **Preference**: which image is better?
- **Realism**: does it look real?
- **Aesthetic**: artistic quality.
- **Challenges**: subjective, expensive, biased.

## 7. Challenges and Limitations

### 7.1 Controllability

- **Precise control**: hard to specify exact attributes.
- **Consistency**: maintaining identity/details across edits.
- **Compositionality**: combining multiple elements correctly.

### 7.2 Physical Realism

- **Physics violations**: impossible shadows, reflections.
- **Anatomy errors**: distorted faces, hands.
- **Text rendering**: garbled text in generated images (improving).

### 7.3 Ethical Concerns

- **Deepfakes**: manipulated images for misinformation.
- **Copyright**: training data copyright issues.
- **Bias**: models reflect training data biases.
- **Consent**: face/voice cloning without permission.

### 7.4 Computational Cost

- **Training**: expensive GPU clusters.
- **Inference**: slow for high-resolution images.
- **Efficiency**: model compression, distillation.

## 8. Diffusion Mathematics for Images

Latent diffusion models operate on a compressed representation: an autoencoder maps image *x* to latent *z = E(x)* (typically 4–16× spatial downsampling, 4–16 channels) [ESTABLISHED]. The diffusion process adds noise to *z* over *T* steps; a U-Net or DiT denoises conditioned on text embeddings [ESTABLISHED]. Classifier-free guidance combines conditional and unconditional predictions:

*ε̂ = ε_uncond + s · (ε_cond − ε_uncond)*

with guidance scale *s* typically 5–12; higher *s* improves prompt adherence but amplifies artifacts and reduces diversity [ESTABLISHED]. Latent-space operation reduces compute by ~48× versus pixel-space diffusion (for 8× downsampling, 3 channels→4 channels: (8²×3)/(4) ≈ 48) [ESTABLISHED].

Sampler choice affects quality/speed: DDIM (deterministic, ~50 steps), DPM-Solver++ (few-step ODE solver, ~10–20 steps), and distilled consistency models (1–4 steps) trade speed for slight quality loss [ESTABLISHED].

## 9. Controllability Techniques

- **Prompt engineering**: weighted tokens ("(word:1.3)"), negative prompts, detailed descriptions; powerful but imprecise.
- **ControlNet**: trains a parallel branch on spatial conditioning (Canny edges, depth maps, human pose, segmentation); enables pose-guided generation, structural control [ESTABLISHED].
- **LoRA / fine-tuning**: low-rank adapters or full fine-tunes on style/subject datasets; enables consistent characters and styles [ESTABLISHED].
- **Inpainting masks**: specify edit regions precisely; combine with text prompts for targeted edits.
- **Multi-image conditioning**: IP-Adapter, reference-based generation for style/subject transfer [EMERGING].
- **Regional prompting**: different prompts for different image regions via masks [EMERGING].

## 10. Extensions: Video, 3D, and Beyond

- **Image-to-video**: animate images with motion priors; models like AnimateDiff, SVD add temporal layers to image diffusion [EMERGING].
- **Text-to-3D**: generate 3D assets (NeRF, meshes, Gaussian splats) from text via score distillation sampling (SDS) or multi-view diffusion [EMERGING].
- **3D-aware generation**: EG3D, GET3D generate multi-view-consistent images/3D from GAN/diffusion backbones [EMERGING].
- **Audio-visual generation**: joint image+audio or video+audio generation emerging [EMERGING].

These extensions inherit the same controllability and consistency challenges as 2D generation, amplified by the additional dimensions [ESTABLISHED].

## 11. Open Problems

1. **Precise controllability**: fine-grained control over generated content.
2. **Physical consistency**: enforce physical laws in generation.
3. **Compositional reasoning**: understand object relationships.
4. **Text rendering**: accurate text generation in images.
5. **Real-time generation**: fast enough for interactive use.
6. **Ethical safeguards**: prevent misuse, ensure consent.

## 12. Comparative Analysis: GANs vs. Diffusion for Editing Tasks

| Task | GAN-era winner | Diffusion-era status |
|---|---|---|
| Style transfer | CycleGAN/MUNIT (unpaired) | Diffusion (SDEdit, style LoRAs) — higher quality, slower |
| Inpainting | Context Encoders, LaMa | Diffusion inpainting — photorealistic, promptable |
| Face editing | StyleGAN latent space | Diffusion + IP-Adapter/ControlNet — more flexible |
| Super-resolution | ESRGAN (GAN-based) | Diffusion SR — better perceptual quality, slower |
| Real-time | GANs (single pass) | Distilled diffusion closing gap (1–4 steps) |

The pattern: diffusion won on quality and controllability; GANs retain speed advantages that few-step distillation is eroding [EMERGING]. For interactive editing (photoshop plugins, real-time filters), GANs and lightweight models persist; for offline high-quality generation, diffusion dominates [ESTABLISHED].

## 13. Safety, Provenance, and Responsible Generation

### 13.1 Deepfake and Misinformation Risks

Text-to-image and face-swap models enable convincing fabricated imagery at scale [ESTABLISHED]. Documented harms include non-consensual intimate imagery, election disinformation, fraud (fake invoices/documents), and harassment [ESTABLISHED]. Mitigations are partial: C2PA/content credentials provide provenance for compliant tools; detection models lag generation quality; legal frameworks are evolving unevenly across jurisdictions [ESTABLISHED].

### 13.2 Copyright and Training Data

Diffusion models trained on web-scraped images raise unresolved copyright questions: whether training constitutes infringement, whether outputs can infringe, and whether artists' styles can be "copied" via prompting or LoRA training [CONTESTED — active litigation]. Several jurisdictions have introduced text-and-data-mining exceptions; the US fair-use question for generative training remained unresolved as of late 2026 [CONTESTED].

### 13.3 Bias in Generated Imagery

Prompt-conditioned generation amplifies stereotypes present in training data: occupational prompts skew gendered, demographic prompts skew toward majority groups, and "default person" generations under-represent minorities [ESTABLISHED]. Mitigations: data filtering, prompt guidance, fine-tuning on balanced data — each trades off capability or cost [ESTABLISHED]. Systematic audits (e.g., measuring demographic distribution across generated occupations) are becoming standard practice [EMERGING].

### 13.4 Provenance Standards

Emerging infrastructure: C2PA manifests embedded in image metadata, SynthID-style invisible watermarks, and signed generation logs [EMERGING]. Effectiveness against determined adversaries is limited (watermarks can be stripped, metadata removed), but they raise the cost of casual misuse and enable attribution for compliant pipelines [EMERGING].

## 14. Restoration as Inverse Problem Solving

Image restoration tasks are inverse problems: recover clean image *x* from degraded observation *y = D(x) + n* where D is a degradation operator (blur kernel, downsampling, noise, compression) [ESTABLISHED].

- **Model-based**: plug-and-play priors combine classical optimization with learned denoisers; RED and deep-unfolding networks unroll iterative solvers into trainable architectures [ESTABLISHED].
- **Blind restoration**: when the degradation is unknown (real-world blur kernels, noise levels), blind methods estimate degradation jointly with restoration — harder but necessary for real photos [ESTABLISHED].
- **Diffusion priors**: diffusion models serve as powerful generative priors for restoration via posterior sampling or DPS (diffusion posterior sampling); they hallucinate plausible detail where information is truly lost — perceptually pleasing but potentially unfaithful [ESTABLISHED].
- **Domain gap**: models trained on synthetic degradations (Gaussian blur, AWGN) fail on real degradations (motion blur, sensor noise, compression pipelines); Real-ESRGAN addressed this with second-order degradation modeling [ESTABLISHED].

The faithfulness–realism trade-off is fundamental: restoration can invent detail; whether invented detail is acceptable depends on the application (forensics vs. consumer photos) [CONTESTED].

## 15. The Creative Workflow: Human-AI Collaboration

Visual generation tools have shifted creative work from execution to direction [ESTABLISHED]:

- **Iterative refinement**: designers generate dozens of candidates, select, and refine via inpainting/variation; the model is a brainstorming partner, not a final renderer.
- **Control hierarchies**: practitioners combine global control (prompt, style LoRA) with local control (inpainting masks, ControlNet depth/pose) — layered conditioning is the practical skill [ESTABLISHED].
- **Asset pipelines**: concept art → refined generation → upscaling (Real-ESRGAN class) → inpainting cleanup is a common production chain; fully automated pipelines still produce artifacts requiring human touch-up [ESTABLISHED].
- **Consistency tools**: character/subject consistency across scenes remains the hardest practical problem; multi-image conditioning and LoRA training on character references are the current best approaches, with visible drift over many generations [EMERGING].

The economic effect is contested: generation tools displace some stock imagery and junior illustration work while creating demand for AI-literate artists who direct rather than execute [CONTESTED].

## 16. Evaluation of Generative Image Systems: Practical Notes

### 16.1 Metric Pitfalls

FID measures distributional distance but rewards mode-covering over fidelity and is sensitive to the feature extractor used (Inception-v3 biases) [ESTABLISHED]. Human evaluation remains necessary for: prompt adherence (does the image match the text?), compositional correctness, text rendering accuracy, and artifact detection [ESTABLISHED].

### 16.2 Benchmarks (Dated)

GenEval, DPGBench, and T2I-CompBench measure compositional generation (attribute binding, counting, spatial relations) — areas where early diffusion models scored poorly; newer models improve but remain imperfect [ESTABLISHED]. Dated caveat: scores change with each model release.

### 16.3 Edit-Specific Evaluation

Editing tasks need metrics beyond quality: preservation (does the unedited region stay identical?), instruction following (did the requested change happen?), and minimal-change preference (least modification achieving the goal) [EMERGING]. PIE-bench and similar edit benchmarks are emerging; human eval still dominates [EMERGING].

## 17. Generation for Specialized Domains

General-purpose text-to-image models underperform in specialized visual domains; domain adaptation is an active area [EMERGING]:

- **Medical/scientific illustration**: diffusion models fine-tuned on medical atlases generate anatomical diagrams; accuracy concerns limit clinical use — generated imagery must never substitute for real scans in diagnosis [ESTABLISHED].
- **Product/commercial photography**: controlled generation for marketing (virtual try-on, product staging); commercial tools (e.g., Photoroom-style background replacement) are mature products.
- **Satellite/geospatial**: synthetic satellite imagery for training downstream models; generative augmentation improves rare-class detection [EMERGING].
- **Industrial inspection**: synthetic defect generation addresses data scarcity in manufacturing QA [EMERGING].
- **Architectural/design visualization**: text-to-3D and image-to-3D generate preliminary design assets; professional workflows still require human refinement [EMERGING].

## 18. Model Families and Ecosystem (Dated Snapshot)

As of late 2026, the image generation landscape includes [ESTABLISHED]:

- **Proprietary/API**: DALL-E 3 (OpenAI), Imagen 3/4 (Google), Midjourney v7, Adobe Firefly (commercially licensed training data), Flux (Black Forest Labs, open weights), Ideogram (strong text rendering).
- **Open-weight diffusion**: Stable Diffusion XL/3.5, FLUX.1 [dev/schnell], Kandinsky, PixArt-Σ, Hunyuan-DiT; community fine-tunes (Realistic Vision, DreamShaper, Pony) dominate enthusiast use.
- **Specialized**: IP-Adapter for subject-driven generation, ControlNet ecosystem for structural control, InstantID/PuLID for face/identity preservation.
- **Editing-specific**: InstructPix2Pix (instruction-based editing), MagicQuill/brush-based diffusion editing.

Capabilities evolve monthly; specific version numbers and leaderboard positions should be verified against current sources before citation in downstream work.

## 19. Training Data and Model Lineage

Image generation models inherit their character from training data choices [ESTABLISHED]:

- **LAION-5B and derivatives**: the dominant open dataset (~5.85B image–text pairs scraped from Common Crawl) enabled Stable Diffusion and much open research; documented issues include CSAM filtering failures, watermark artifacts, and demographic skew toward Western, English-captioned imagery.
- **Proprietary corpora**: OpenAI, Google, and Midjourney use undisclosed or partially disclosed datasets; licensing and consent practices differ and are contested.
- **High-quality subsets**: DataComp, DiffusionDB (prompts), and aesthetic-scored subsets improve generation quality at smaller scale.
- **Synthetic data loops**: generated images increasingly appear in training corpora; without provenance labels, future models cannot distinguish real from synthetic — a slow-motion version of the model-collapse concern in Chapter 31.

Dataset provenance directly determines what models can and cannot generate, what biases they encode, and what legal exposures they carry [ESTABLISHED].

## 20. Open Problems in Visual Generation

1. **Compositional correctness**: reliably generating specified combinations of objects, attributes, counts, and spatial relations; current models still fail ~20–40% of compositional prompts on benchmarks [ESTABLISHED].
2. **Identity consistency**: maintaining a specific person's/product's appearance across generations without training a LoRA per subject.
3. **Text rendering**: accurate text in images is improving but still unreliable for long strings, rare fonts, and non-Latin scripts.
4. **Physical plausibility**: shadows, reflections, occlusion consistency, and contact physics remain imperfect.
5. **Temporal consistency**: extending quality to video (see Chapter 42) multiplies these problems.
6. **Watermarking/provenance**: reliable invisible watermarking that survives editing and compression.

## 21. A Worked Pipeline: One Prompt Through Latent Diffusion

### 21.1 From text to latent noise

Prompt: *"a watercolor painting of a lighthouse on a cliff at sunset, soft edges, visible paper texture"* [ESTABLISHED as illustration].

1. **Text encoding:** the prompt is tokenized and encoded by a frozen text encoder (CLIP ViT-L/14 or T5-XXL depending on model) into a sequence of embeddings $c = \{c_1, \dots, c_m\}$ [ESTABLISHED].
2. **Latent initialization:** a $4 \times 64 \times 64$ latent tensor $z_T \sim \mathcal{N}(0, I)$ is sampled (for SDXL-class models; the VAE compresses $512 \times 512$ pixels by $8\times$) [ESTABLISHED].
3. **Denoising loop:** for $t = T \to 1$, the U-Net/DiT predicts noise $\epsilon_\theta(z_t, t, c)$; the latent is updated via the scheduler (DDIM/DDPM or flow-matching ODE) with classifier-free guidance $\hat{\epsilon} = \epsilon_{uncond} + s(\epsilon_{cond} - \epsilon_{uncond})$, where guidance scale $s \approx 7$–$12$ trades prompt adherence for diversity [ESTABLISHED]. Typical steps: 20–50 for DDIM, fewer for distilled/consistency models [ESTABLISHED].
4. **Decoding:** the final latent $z_0$ is passed through the VAE decoder to produce RGB pixels [ESTABLISHED].

### 21.2 Where each component can fail

- **Text encoder limits:** CLIP-style encoders compress language into a single embedding bag—complex prompts with negation ("a lighthouse *without* a keeper") or counting ("exactly three boats") often fail because the encoder never represented the constraint distinctly [ESTABLISHED/EMERGING]. Newer models use LLM-based encoders (T5, LLaMA-derived) with better instruction following [EMERGING].
- **Attention leakage:** cross-attention maps sometimes bind attributes to the wrong objects ("red car and blue bike" may swap colors); prompt engineering (repeating attributes, ordering nouns) mitigates but doesn't eliminate [ESTABLISHED].
- **VAE bottleneck:** latents are $8\times$ downsampled; fine text and thin structures can be lost before diffusion even runs; higher-resolution VAEs or pixel-space models address this at higher cost [ESTABLISHED/EMERGING].
- **Scheduler artifacts:** too few steps → blurry/unfinished details; too many with high guidance → oversaturated colors and artifacts [ESTABLISHED].

### 21.3 Inference economics

A 20-step SDXL generation on an A100 takes ~5–10 seconds; on consumer GPUs ~20–60s [ESTABLISHED]. Distillation (LCM, SDXL-Turbo) achieves 1–4 step generation with modest quality loss; consistency models push toward single-step [EMERGING]. For batch production, guidance can be batched across prompts and CFG computed in one forward pass by concatenating conditional/unconditional inputs [ESTABLISHED].

## 22. Implementation Notes: Editing, LoRA, and Control in Practice

### 22.1 Editing operations taxonomy

- **Global edits:** style transfer, color grading, lighting changes—condition on text or reference image [ESTABLISHED].
- **Local edits:** inpainting (masked region regeneration), object removal (inpaint with background prompt), object addition/swap (masked + text) [ESTABLISHED].
- **Structural edits:** pose/depth/edge-guided generation via ControlNet or T2I-Adapter preserves composition while changing appearance [ESTABLISHED].
- **Identity preservation:** LoRA fine-tuned on ~10–50 subject images, or IP-Adapter/reference-attention injecting subject embeddings without training [EMERGING/ESTABLISHED].

### 22.2 LoRA mechanics for visual generation

LoRA inserts low-rank adapters into the diffusion U-Net/DiT: only adapter weights train (~10–50MB vs. multi-GB base), enabling per-style or per-subject customization with ~1 GPU-hour of training [ESTABLISHED]. Practical notes: train on 15–50 diverse images; use higher rank (16–64) for complex subjects; merge adapters at inference for zero overhead, or keep separate for flexibility [ESTABLISHED]. Community LoRA ecosystems (Civitai) demonstrate both the power and the IP risks of personalized generation [ESTABLISHED].

### 22.3 Quality control pipeline

Production generative systems need automated QC because manual review doesn't scale [EMERGING]: CLIP-score for prompt alignment, aesthetic predictors for quality, face/identity detectors for consistency, and NSFW/safety classifiers as mandatory filters. Best practice: generate $k$ candidates per request, rank by composite score, return top-1 or offer alternates—effective quality improves substantially at modest compute cost [ESTABLISHED as engineering practice].

## 23. Video Generation and Temporal Extension

### 24.1 The temporal consistency problem

Extending image generation to video multiplies every challenge: not only must each frame be photorealistic and prompt-aligned, but frames must be **temporally consistent**—objects shouldn't flicker, morph, or teleport; motion should be physically plausible; camera movement should be smooth [ESTABLISHED]. Naive frame-by-frame generation produces visibly incoherent video; dedicated video models add temporal layers (3D convolutions, temporal attention) or generate all frames jointly [ESTABLISHED].

### 24.2 Video generation architectures

- **Extend image diffusion to video:** add temporal attention/3D convolutions to the U-Net/DiT; train on video-text pairs (ModelScope, AnimateDiff early approaches) [ESTABLISHED].
- **Autoregressive video:** generate frame-by-frame conditioned on previous frames (phenaki-style, or transformer-based); natural for variable length but accumulates errors [ESTABLISHED].
- **Flow/diffusion on spatiotemporal latents:** operate in a compressed video latent space (temporal VAE) for efficiency; Sora-style models use spacetime patches as tokens [ESTABLISHED/EMERGING].
- **Image-to-video:** animate a still image with a text prompt describing motion; preserves appearance while adding dynamics [ESTABLISHED].

### 24.3 Evaluation challenges for video

Image metrics (FID, CLIP-score) don't capture temporal quality: a video can have perfect frames but terrible motion. Video-specific metrics include **temporal consistency scores** (optical flow coherence, frame-to-frame feature similarity), **motion quality** (naturalness of movement), and **physical plausibility** (do objects obey gravity, collisions?) [EMERGING]. Human evaluation remains essential—no automated metric reliably captures "this video looks real" [ESTABLISHED].

### 24.4 Applications and risks

Video generation enables film previsualization, game asset creation, virtual try-on, and personalized content [ESTABLISHED]. Risks scale with capability: deepfake videos are more convincing and harder to detect than images; non-consensual intimate imagery; and disinformation at scale [ESTABLISHED]. Mitigations: invisible watermarking (C2PA provenance standards), detection models, platform-level labeling requirements, and legal frameworks—an arms race between generation and detection [EMERGING]. The capability curve suggests video generation will reach practical fidelity within 1–2 years of image generation [HYPOTHESIS].

## 24. The Legal and Ethical Landscape of Visual Generation

### 25.1 Copyright and training data

Generative models are trained on billions of images scraped from the web, many copyrighted; whether training constitutes fair use is actively litigated (Getty v. Stability AI, Andersen v. Stability AI, New York Times v. OpenAI for text) [ESTABLISHED as ongoing litigation]. Output ownership is murkier: US Copyright Office guidance (2023–2024) holds that purely AI-generated images lack human authorship and cannot be copyrighted, while human-directed AI outputs with sufficient creative control may qualify [ESTABLISHED]. For commercial use, organizations need provenance documentation and indemnification where available [ESTABLISHED].

### 25.2 Consent and likeness rights

Generating a recognizable person's face without consent raises right-of-publicity claims; "deepfake" laws vary by jurisdiction (some US states criminalize non-consensual intimate imagery; EU AI Act mandates labeling of synthetic content) [ESTABLISHED]. Style mimicry—generating images "in the style of" living artists—has produced lawsuits and platform policy bans (e.g., DeviantArt's opt-out for AI training) [ESTABLISHED]. Responsible deployment requires consent mechanisms for depicted individuals and respect for artist opt-outs [EMERGING as practice].

### 25.3 Provenance and watermarking

**C2PA/Content Credentials** embed cryptographically signed provenance metadata (creation tool, edits, timestamps) into images; adoption by cameras, platforms, and AI companies is growing [ESTABLISHED]. Invisible watermarks (e.g., Stable Signature, Tree-Ring) survive compression and light editing but can be stripped by determined adversaries [ESTABLISHED]. SynthID (DeepMind) embeds imperceptible watermarks in generated images detectable by Google services [ESTABLISHED]. No single solution is foolproof—the provenance ecosystem is an ongoing arms race [EMERGING].

### 25.4 Disclosure and labeling norms

Regulatory momentum favors mandatory disclosure: EU AI Act requires labeling of AI-generated content; platform policies (Meta, TikTok) require AI-content labels; journalistic standards prohibit undisclosed synthetic imagery in news [ESTABLISHED]. Best practice for creators: disclose AI assistance, avoid presenting synthetic content as documentary, and use provenance metadata when available [ESTABLISHED]. The ethical line is not "AI-assisted vs. human-made" but "deceptive vs. transparent"—disclosure resolves most concerns [CONTESTED as precise boundary].

## 25. Conclusion / Synthesis

Visual generation has progressed from GANs to diffusion models, enabling high-quality image synthesis and editing. Text-to-image models like Stable Diffusion and DALL-E generate photorealistic images from text. Image-to-image translation handles style transfer, super-resolution, and restoration. Diffusion models dominate due to stable training and high quality. Challenges remain: controllability, physical realism, ethical concerns, and computational cost. The field evolves rapidly; specific models and capabilities are dated snapshots.

## Cross-References

- Chapter 041 (Computer Vision Foundations; AIIS-08-041) — vision foundations.
- Chapter 042 (Video Understanding; AIIS-08-042) — video generation.
- Chapter 043 (3D Perception; AIIS-08-043) — 3D generation and reconstruction.
- Chapter 044 (Visual Generation; AIIS-08-044) — this chapter.
- Chapter 034 (Multimodal Foundation Models; AIIS-06-034) — text-to-image models.
- Chapter 032 (Generative Architectures; AIIS-06-032) — diffusion model architecture.

## References / Further Reading

- Goodfellow, I., et al. "Generative Adversarial Nets." NeurIPS 2014.
- Karras, T., et al. "Analyzing and Improving the Image Quality of StyleGAN." CVPR 2020.
- Ho, J., et al. "Denoising Diffusion Probabilistic Models." NeurIPS 2020.
- Rombach, R., et al. "High-Resolution Image Synthesis with Latent Diffusion Models." CVPR 2022.
- Saharia, C., et al. "Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding." NeurIPS 2022.
- Ramesh, A., et al. "Hierarchical Text-Conditional Image Generation with CLIP Latents." arXiv 2022.
- Podell, D., et al. "SDXL: Improving Latent Diffusion Models for High-Resolution Image Synthesis." ICLR 2024.
- Esser, P., et al. "Scaling Rectified Flow Transformers for High-Resolution Image Synthesis." ICML 2024.
- Gatys, L. A., et al. "A Neural Algorithm of Artistic Style." arXiv 2015.
- Johnson, J., et al. "Perceptual Losses for Real-Time Style Transfer and Super-Resolution." ECCV 2016.
