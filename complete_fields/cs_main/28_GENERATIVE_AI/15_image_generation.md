---
id: image-generation
title: "Image Generation: Diffusion Models, GANs, and Text-to-Image Systems"
domain: generative_ai
subdomain: generative_models
abstract: "A comprehensive treatise on image generation: diffusion models (DDPM, latent diffusion, Stable Diffusion), GANs, text-to-image systems, control mechanisms, and evaluation."
keywords: ["image generation", "diffusion models", "Stable Diffusion", "text-to-image", "GAN", "DALL-E", "Imagen", "latent diffusion"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Ho, J., Jain, A., & Abbeel, P. (2020). Denoising diffusion probabilistic models. NeurIPS 2020."
  - "Rombach, R. et al. (2022). High-resolution image synthesis with latent diffusion models. CVPR 2022."
  - "Saharia, C. et al. (2022). Photorealistic text-to-image diffusion models with deep language understanding. NeurIPS 2022."
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/15_image_generation.md
document_type: document
last_reviewed: 2026-11-25
---

# Image Generation

## The generative image landscape

Modern image generation is dominated by **diffusion models**, which have surpassed GANs in quality and stability.

## Diffusion models

### DDPM (Denoising Diffusion Probabilistic Models)

Ho et al. (2020): learn to reverse gradual noising process.

**Forward process**: add Gaussian noise over T steps.
**Reverse process**: learn denoising via neural network.

**Training**: predict noise added at each timestep.
**Sampling**: iteratively denoise from pure noise.

### Latent Diffusion Models (LDM)

Rombach et al. (2022): operate in latent space for efficiency:

1. Train autoencoder to compress images to latent.
2. Train diffusion model on latent representations.
3. Decode latents to images.

**Benefits**: faster, lower memory, higher resolution.

**Stable Diffusion**: open-source LDM, community-driven ecosystem.

### Text-to-image diffusion

Condition diffusion on text embeddings:
- **Imagen** (Google): large language model + diffusion.
- **DALL-E 2** (OpenAI): CLIP-guided diffusion.
- **Stable Diffusion**: CLIP text encoder + latent diffusion.
- **Midjourney**: proprietary, artistic focus.

### Architecture details

- **U-Net backbone**: encoder-decoder with skip connections.
- **Attention**: self-attention and cross-attention to text.
- **Timestep conditioning**: embed timestep for noise schedule.

### Classifier-free guidance

Train with and without text conditioning:

```
ε̂ = ε_uncond + s(ε_cond - ε_uncond)
```

where `s` = guidance scale (higher = more text adherence, less diversity).

## GANs for image generation

### StyleGAN

Karras et al. (2019-2021): state-of-art GAN for faces:
- Mapping network transforms latent to style space.
- Style injection at multiple layers.
- Progressive growing for high resolution.

### BigGAN

Large-scale GAN for ImageNet — high quality, class-conditional.

### GAN limitations

- Training instability.
- Mode collapse.
- Lower diversity than diffusion.

## Control mechanisms

### Text prompts

Natural language descriptions guide generation:
- "a photo of a cat"
- "cyberpunk city at night"
- "oil painting of mountains"

### Negative prompts

Specify what to avoid:
- "blurry, low quality, distorted"

### Image-to-image

Transform existing images:
- **Img2img**: modify image with prompt.
- **Inpainting**: fill masked regions.
- **Outpainting**: extend image boundaries.

### ControlNet

Zhang et al. (2023): add spatial conditioning:
- Edge maps, depth maps, pose estimation.
- Precise control over composition.

### LoRA (Low-Rank Adaptation)

Fine-tune diffusion models with LoRA for style/subject:
- Train on small dataset (10-100 images).
- Learn specific style or character.
- Combine multiple LoRAs.

## Evaluation

### FID (Fréchet Inception Distance)

Compare feature distributions of real and generated images — lower is better.

### CLIP Score

Measure text-image alignment — higher is better.

### Human evaluation

- **Preference**: which image do you prefer?
- **Quality**: rate realism, coherence, aesthetics.
- **Adherence**: does image match prompt?

## Applications

### Art and design

- Concept art, illustrations, graphic design.
- Fashion, interior design.

### Marketing

- Product visualization, advertising.
- Social media content.

### Entertainment

- Game assets, movie concept art.
- Virtual worlds, metaverse.

### Education

- Visual explanations, illustrations.
- Historical reconstructions.

### Accessibility

- Alt text generation.
- Visual descriptions for visually impaired.

## Challenges

### Bias and fairness

Models reflect training data biases — may generate stereotypical or offensive content.

### Deepfakes

Generate realistic fake images — misinformation risk.

### Copyright

Models trained on copyrighted images — legal questions about ownership.

### Consistency

Generating consistent characters/objects across images is hard.

## Efficiency

### Model size

Stable Diffusion ~2B parameters, DALL-E 2 ~3.5B, Imagen ~7B.

### Inference speed

- **DDPM**: 1000 steps, slow.
- **DDIM**: 50-100 steps, faster.
- **DPM-Solver**: 10-20 steps, fastest.
- **LCM/Consistency models**: 1-4 steps, real-time.

### Hardware requirements

- Consumer GPUs: Stable Diffusion runs on 8GB VRAM.
- Cloud APIs: DALL-E, Midjourney, Imagen.

## Historical context

- **2014**: GANs introduced.
- **2020**: DDPM — diffusion models practical.
- **2021**: DALL-E, GLIDE — text-to-image.
- **2022**: Stable Diffusion, Imagen — high quality, open source.
- **2023**: DALL-E 3, Midjourney v6 — improved quality.
- **Present**: image generation commoditized, quality excellent.

## References within the treatise

Ho et al. (2020) DDPM; Rombach et al. (2022) Stable Diffusion; Saharia et al. (2022) Imagen; Ramesh et al. (2022) DALL-E 2; Karras et al. (2019) StyleGAN; Zhang et al. (2023) ControlNet.

## DDPM mathematics

### Forward process

Given clean image `x_0`, the forward (noising) process adds Gaussian noise over `T` steps with a variance schedule `β_1,...,β_T`:

```
q(x_t | x_{t−1}) = N(x_t; √(1−β_t)·x_{t−1}, β_t·I)
```

Because Gaussians compose, the marginal at any step is closed-form:

```
q(x_t | x_0) = N(x_t; √(ᾱ_t)·x_0, (1−ᾱ_t)·I),   ᾱ_t = Π_{s≤t}(1−β_s)
```

For typical schedules (`β` linear 1e-4→0.02, T=1000), `ᾱ_T ≈ 0` — `x_T` is pure Gaussian noise. Sampling `x_t` directly from `x_0` is a single step: `x_t = √ᾱ_t·x_0 + √(1−ᾱ_t)·ε`, `ε ~ N(0,I)` — this is what makes training efficient.

### Reverse process and the training objective

The reverse process learns `p_θ(x_{t−1}|x_t) = N(x_{t−1}; μ_θ(x_t,t), σ_t²I)`. The variational lower bound on `log p(x_0)` decomposes into a reconstruction term plus `T` KL terms matching `q(x_{t−1}|x_t,x_0)` to `p_θ`. Ho et al. showed the optimal parameterization predicts the *noise*:

```
L_simple = E_{t, x_0, ε} [ || ε − ε_θ(x_t, t) ||² ]
```

i.e., the network `ε_θ` (a U-Net) takes the noisy image and timestep, outputs a noise prediction; loss is MSE between predicted and actual noise. Remarkably, this simple objective (dropping weighting terms from the full ELBO) works best in practice.

### Sampling (reverse diffusion)

```
x_T ~ N(0, I)
for t = T ... 1:
    ε̂ = ε_θ(x_t, t)
    x_{t−1} = (1/√(1−β_t))·(x_t − β_t/√(1−ᾱ_t)·ε̂) + σ_t·z   (z ~ N(0,I) if t>1 else 0)
```

Each step removes a little noise; `T` sequential network evaluations → slow for large T. This motivates faster samplers below.

## Faster sampling: DDIM, DPM-Solver, consistency models

### DDIM (Song et al., 2021)

Reformulates the reverse process as a non-Markovian family indexed by `η ∈ [0,1]`: `η=1` recovers DDPM (stochastic), `η=0` gives a **deterministic** ODE-like trajectory. Fewer steps (20–50) still produce good images because the trajectory is straighter. DDIM also enables **interpolation** (noise-space arithmetic between two images) and **reconstruction** (encode image → latents by running forward process).

### DPM-Solver / DPM-Solver++

Views sampling as numerically solving the probability-flow ODE:

```
dx/dt = f(t)·x + g(t)²/2 · ∇_x log p_t(x)
```

where `∇log p_t` is estimated by the noise predictor (`score ≈ −ε_θ/√(1−ᾱ_t)`). High-order ODE solvers (DPM-Solver++) achieve good quality in **10–20 steps** — the workhorse for most open-source pipelines.

### Consistency models & LCM

Consistency models (Song et al., 2023) learn a function mapping *any* point on the diffusion trajectory directly to the clean image — collapsing the multi-step chain into 1–4 evaluations. Latent Consistency Models (LCM, Luo et al., 2023) apply this to Stable Diffusion latents, enabling ~4-step generation at modest quality cost — the basis of real-time image generation features.

## Latent Diffusion: full pipeline

Stable Diffusion's three-stage design:

1. **Autoencoder** (VQ or KL variant): encoder `E` compresses `512×512×3` image → `64×64×4` latent; decoder `D` reconstructs. The latent is ~48× smaller than pixels → diffusion runs on 4,096-d vectors instead of 786k pixels — orders of magnitude cheaper.
2. **Diffusion UNet** in latent space, conditioned on text via cross-attention: CLIP text encoder embeds the prompt; each UNet block's cross-attention lets image features query text features.
3. **Sampling**: noise latent → denoise (20–50 steps) → `D` → image.

**Why latent space wins**: pixel-space diffusion at 512×512 needs attention over huge spatial grids; latent diffusion gets global coherence "for free" because the autoencoder already learned spatial structure. The tradeoff: autoencoder reconstruction loss caps fine detail — latent diffusion can't generate details the autoencoder never encoded.

## Text conditioning and guidance

### Text encoders

- **CLIP** (SD 1.x/SDXL): aligns image and text spaces; strong for short prompts, weaker on complex compositional descriptions.
- **T5 / T5-XXL** (Imagen, PixArt): pure text model, better at long, detailed prompts; no image alignment — relies on the diffusion model to learn the mapping.
- **LLM-based** (DALL-E 3, SD3/FLUX use T5+CLIP+LLM hybrids): richer prompt understanding, better text rendering in images, longer prompts.

### Classifier-free guidance (CFG), derivation

Training randomly drops the text condition (e.g., 10% of examples trained unconditional). At sampling, the noise prediction is extrapolated:

```
ε̂ = ε_uncond + s·(ε_cond − ε_uncond)
```

Equivalently, this approximates sampling from `p(x|c)^s · p(x)^{1−s}` — sharpening the conditional distribution. `s` (guidance scale, typical 5–8 for SD): higher → tighter prompt adherence, more contrast/saturation, less diversity; `s→1` → no guidance (more variety, weaker conditioning); `s>10` → over-saturated artifacts. CFG doubles sampling cost (two forward passes per step, though `ε_uncond` can be batched).

## Control mechanisms in depth

### ControlNet (Zhang et al., 2023)

Adds a trainable copy of the UNet encoder that takes a **conditioning image** (Canny edges, depth map, pose skeleton, segmentation) and injects its features into the diffusion UNet via zero-convolutions:

```
h_out = h_base + ZeroConv( h_cond )
```

Zero-convolutions (weights initialized to zero) ensure the pretrained model's behavior is unchanged at initialization — training only learns the *delta* the conditioning adds. This lets one frozen base model serve hundreds of control types, each a small (~300M) adapter. Variants: ControlNet-XS, T2I-Adapter (lighter), IP-Adapter (image-prompt conditioning without spatial maps).

### LoRA for diffusion

LoRA (Hu et al., 2021) freezes base weights `W` and trains low-rank deltas:

```
W' = W + B·A,   A ∈ R^{r×d_in}, B ∈ R^{d_out×r}, r ≪ min(d_in, d_out)
```

With `r = 4–64`, a full fine-tune's memory drops ~10× and adapters are a few MB — enabling per-style/per-character LoRAs that can be hot-swapped or merged at inference. DreamBooth-style subject personalization combines LoRA/dreambooth fine-tuning on 3–20 images with a rare-token trigger ("a photo of sks person").

### Inpainting/outpainting mechanics

Masked regions are noised while unmasked pixels are kept clean-ish at each step (RePaint-style: resample masked area from the current estimate each denoising step). Boundary consistency is the hard part — models use additional boundary-loss or Poisson blending post-hoc.

## GAN recap and comparison

### GAN objective

```
min_G max_D  E_{x~p_data}[log D(x)] + E_{z~p_z}[log(1 − D(G(z)))]
```

Generator `G` maps noise `z` to images; discriminator `D` distinguishes real from fake. At equilibrium `D = 0.5` everywhere and `G`'s distribution matches data. Practical issues: vanishing gradients (fix: non-saturating loss, WGAN-GP), mode collapse (fix: minibatch discrimination, unrolled GANs, feature matching), and training instability requiring careful LR scheduling — StyleGAN's progressive growing + path-length regularization largely solved stability for faces/portraits but GANs still lag diffusion on text-conditional, diverse generation.

### Diffusion vs. GAN tradeoffs

| Aspect | GAN | Diffusion |
|---|---|---|
| Sample quality | Excellent (faces) | Excellent (general) |
| Training stability | Fragile | Stable |
| Mode coverage | Prone to collapse | Better coverage |
| Sampling speed | 1 forward pass | 10–50 sequential steps (improving) |
| Conditional control | Moderate | Excellent (CFG, ControlNet) |
| Editable/invertible | Latent space walkable | DDIM inversion possible |
| Training cost | Lower per-image | Higher but more predictable |

## Evaluation metrics, formalized

- **FID**: `||μ_r − μ_g||² + Tr(Σ_r + Σ_g − 2(Σ_r Σ_g)^{1/2})` — Fréchet distance between Inception-v3 feature Gaussians of real vs. generated sets. Lower = closer distribution match. Caveats: sensitive to image count, biased by augmentation, doesn't measure prompt adherence.
- **CLIP Score**: mean cosine similarity between prompt embedding and generated image embedding — measures text–image alignment, not quality.
- **PickScore / ImageReward / HPS**: learned human-preference models — correlate better with human judgment than FID/CLIP for T2I.
- **GenEval / T2I-CompBench**: compositional benchmarks — object presence, counts, spatial relations, attribute binding. Modern models score 80–95% on GenEval; earlier ones ~50%.

## Worked example: sampling loop (SDXL-class)

```
prompt → CLIP+T5 encoders → conditioning c, uncond c_∅
z ~ N(0,I), shape 64×64×4
for t in scheduler.timesteps:              # e.g., 30 steps, DPM++ 2M
    ε_c  = UNet(z, t, c)                   # conditional pass
    ε_u  = UNet(z, t, c_∅)                 # unconditional pass
    ε̂    = ε_u + s·(ε_c − ε_u)             # CFG, s = 6
    z    = scheduler.step(ε̂, t, z)        # Euler/DPM update
image = VAE_decode(z)
```

Runtime on an A100: ~2–5 s for 1024×1024 at 30 steps; ~0.3 s with LCM at 4 steps. Batch size and attention backend (FlashAttention/SageAttention) dominate throughput.

## Safety and provenance

- **Content filters**: prompt classifiers + post-hoc image classifiers; open models rely on community filters (e.g., SD safety checker) — uneven coverage.
- **Provenance**: C2PA content credentials, SynthID-style watermarking (invisible perturbations detectable post-hoc), visible watermarks.
- **Training-data consent**: LAION-style scraping controversies drove opt-in datasets (e.g., Stockphoto companies' licensed sets) — an active legal/ethical frontier.

## Exercises

1. Derive `q(x_t|x_0)` from the Markov forward process for `t=2` with `β_1=β_2=0.1` (numerically).
2. Explain why `L_simple` (plain noise MSE) beats the full weighted ELBO in practice.
3. Compute the memory savings of latent diffusion vs. pixel-space for 512×512 RGB vs. 64×64×4 latent.
4. With CFG scale `s`, show that `s=1` recovers the unconditional+conditional average and `s→∞` approaches argmax conditioning — discuss failure modes at each extreme.
5. Design a test to detect whether a generated image's text (e.g., a sign in the image) was rendered by the model or copied from training data.

## Further reading

- Ho et al. (2020) — DDPM; Song et al. (2021) — DDIM; Song et al. (2023) — consistency models.
- Rombach et al. (2022) — Latent Diffusion / Stable Diffusion; Podell et al. (2024) — SDXL.
- Saharia et al. (2022) — Imagen; Ramesh et al. (2022) — DALL-E 2; Betker et al. (2023) — DALL-E 3.
- Zhang et al. (2023) — ControlNet; Hu et al. (2021) — LoRA; Podell et al. (2024) — SDXL.
- Esser et al. (2024) — SD3/rectified flow; labs' FLUX reports; Lipsync/general T2I surveys (e.g., Yang et al. 2023).

## Flow matching and rectified flow

A newer paradigm replacing the noise-prediction objective: instead of learning to reverse a fixed noising process, learn a **velocity field** that transports a simple distribution (Gaussian) to the data distribution along straight paths.

**Rectified flow** (Liu et al., 2022/2023): define interpolation `x_t = (1−t)·x_0 + t·ε` between data `x_0` and noise `ε`; the model learns `v_θ(x_t, t) ≈ dx_t/dt = ε − x_0`. Sampling integrates the ODE `dx/dt = v_θ(x,t)` from `t=1` to `t=0` with an Euler solver — typically 20–50 steps, but the *straight paths* mean fewer steps suffice vs. DDPM's curved trajectories. Stability AI's **SD3/FLUX** use rectified-flow/flow-matching objectives in latent space — better sample quality per step and simpler training (no ELBO weighting, no noise-schedule design). The MSE-on-velocity objective is arguably simpler than DDPM's noise-prediction loss.

## Distillation and one-step generation

The research frontier compresses multi-step samplers into few-step or single-step generators:

- **Progressive distillation** (Salimans & Ho, 2022): train a student to match a 2-step sampler's output distribution; iterate halving steps each round — 1024 steps → 1 step possible in principle.
- **Consistency distillation**: as covered — consistency models trained by distilling pretrained diffusion trajectories.
- **Adversarial diffusion distillation (ADD)**: combine distillation with a GAN discriminator to preserve quality at 1–4 steps — powers real-time generators (e.g., SDXL-Turbo).
- **TRACT / LCM-LoRA**: distilled adapters applicable to many base models.

Practical impact: 1–4 step generation enables interactive editing, video-frame-rate image generation, and mobile deployment — quality still trails 25–50 step sampling but the gap is closing.

## Dataset and training-pipeline realities

What "training Stable Diffusion" actually involves:

1. **Data**: LAION-5B-scale image–text pairs (filtered by aesthetic score, resolution, CLIP-score alignment). Filtering matters more than raw scale — ~1–2B usable pairs after aggressive filtering.
2. **Autoencoder training**: first train the VAE on images alone (reconstruction + KL/quantization loss); ~weeks on A100s.
3. **Text encoder**: frozen pretrained CLIP (SD 1.x) or trained T5 (Imagen).
4. **Diffusion training**: UNet on noised latents with text conditioning; ~weeks–months on hundreds of GPUs; loss is the noise-prediction MSE above.
5. **Safety**: NSFW filtering at data and inference level; concept-erasure fine-tunes for specific categories.

Total compute for an SD-class model: low thousands of GPU-days — expensive but within reach of well-funded labs; community fine-tunes cost hundreds of GPU-hours.

## Editing and personalization beyond basic ControlNet

- **InstructPix2Pix** (Brooks et al., 2023): fine-tuned diffusion model that edits images from *instruction text* ("make it nighttime") — no mask needed; trained on synthetic edit pairs generated by GPT-3 + Prompt-to-Prompt.
- **Prompt-to-Prompt / attention control**: manipulate cross-attention maps during sampling to edit specific objects while preserving the rest — no extra training, works on any diffusion model.
- **Null-text inversion / DDIM inversion**: encode a real image into noise latents, then re-denoise with a modified prompt — enables "edit this photo" workflows preserving composition.
- **Multi-concept composition**: combining multiple subjects/styles in one image — trained via region-wise attention losses or joint fine-tuning; still imperfect for >2–3 concepts.

## Resolution and aspect-ratio handling

- **Multi-resolution training**: train at base res (512²), fine-tune at target (1024²) — SDXL recipe; positional embeddings in the UNet must generalize or be interpolated.
- **Aspect ratio buckets**: training on varied aspect ratios (not just square) enables portrait/landscape/widescreen outputs natively.
- **Tiled diffusion**: for resolutions beyond training (e.g., 4K), process overlapping tiles with shared context — VAE decode and diffusion both support tiling; seams handled by blending.
- **Regional prompting**: different prompts for different image regions via masked cross-attention — compositional control without ControlNet.

## Failure analysis: reading diffusion outputs

Common artifacts and causes:

- **Extra/missing fingers, garbled text**: text rendering requires high-frequency detail the latent+VAE may not preserve; modern models (DALL-E 3, SD3, Flux) improved via better text encoders and higher latent resolution.
- **Asymmetric faces, wrong object counts**: attention doesn't reliably bind count to instances — compositional weakness, improving with scale and better guidance.
- **Over-saturation at high CFG**: guidance amplifies the conditional direction including its color biases — fix: lower `s`, dynamic CFG schedules, or distilled guidance.
- **Mushy textures at low steps**: under-denoised latents — fix: more steps or better sampler, not higher CFG.
- **Identity drift in personalization**: LoRA/dreambooth overfits training angles or underfits identity — fix: more diverse training images, lower LR, regularization toward base model.

## Exercises (continued)

6. Compare rectified flow vs. DDPM objectives: what is learned in each case, and why do flow paths permit fewer sampling steps?
7. A product needs "generate 60 product images in 10 seconds." Compute required per-image latency and identify which techniques (distillation, batching, lower res) get you there.
8. Explain Prompt-to-Prompt editing: which attention maps are manipulated and why that preserves non-target content?
9. Estimate training cost for an SD-class model: autoencoder (500 GPU-days) + UNet (1500 GPU-days) at $2/GPU-hour — total dollar figure and comparison to API revenue needed to break even.
10. Design an A/B test comparing two T2I models for an e-commerce use case: metrics, sample size, and failure criteria.
