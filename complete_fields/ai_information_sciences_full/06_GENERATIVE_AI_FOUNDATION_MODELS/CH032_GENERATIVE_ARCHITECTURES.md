---
domain_id: AIIS-06-032
title: Generative Architectures — Autoregressive, VAE, GAN, Diffusion, Flows, and Hybrids
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div06-08
keywords: [autoregressive models, variational autoencoders, GANs, diffusion models, normalizing flows, energy-based models, hybrid architectures, score matching]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/06_GENERATIVE_AI_FOUNDATION_MODELS/CH032_GENERATIVE_ARCHITECTURES.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Generative Architectures — Autoregressive, VAE, GAN, Diffusion, Flows, and Hybrids

## Abstract

This chapter provides a detailed survey of the major architectural families for generative modeling: autoregressive models, variational autoencoders (VAEs), generative adversarial networks (GANs), diffusion and score-based models, normalizing flows, and energy-based models, plus emerging hybrids. For each family we present the core mathematical formulation, training objective, sampling procedure, strengths and weaknesses, and representative applications. The chapter emphasizes comparative analysis: how each architecture trades off tractability, sample quality, diversity, controllability, and computational cost. We trace the historical trajectory from classical latent-variable models to modern diffusion transformers and large language models, noting which paradigms dominate which modalities as of late 2026. The chapter also covers architectural innovations—mixture-of-experts, sparse attention, consistency models, flow matching—that blur traditional boundaries. Throughout, evidence labels distinguish established results from emerging trends and contested claims.

## Keywords
autoregressive, VAE, GAN, diffusion, normalizing flows, energy-based models, hybrid architectures, score matching

## 1. Introduction

Generative architectures implement the probabilistic frameworks described in Chapter 31. Each family encodes a different inductive bias about data structure and a different strategy for approximating *p(x)* or *p(x|c)*. Understanding these architectures requires familiarity with probability, variational inference, adversarial training, and score-based methods.

## 2. Autoregressive Models

### 2.1 Formulation

Autoregressive (AR) models factorize the joint distribution as:

*p(x_1, ..., x_T) = ∏_{t=1}^{T} p(x_t | x_1, ..., x_{t-1})*

Each conditional is modeled by a neural network (typically a transformer for sequences). This factorization is exact—no approximation—making likelihood tractable [ESTABLISHED].

### 2.2 Training and Sampling

- **Training**: maximize log-likelihood via teacher forcing; parallelizable across positions for masked/causal variants.
- **Sampling**: sequential; each token sampled from softmax distribution; can be accelerated via caching (KV cache), speculative decoding, or parallel decoding schemes [EMERGING].

### 2.3 Variants

- **PixelCNN/PixelSNAIL**: AR over pixels for images; tractable but slow.
- **Transformer LMs**: AR over tokens; dominant for text, code, and increasingly multimodal sequences.
- **Masked/diffusion LMs**: predict masked tokens in parallel; hybrid between AR and bidirectional.
- **Neural code models**: AR over discrete tokens for images/video (VQ-VAE codebooks).

### 2.4 Strengths and Weaknesses

| Strengths | Weaknesses |
|---|---|
| Exact likelihood | Sequential sampling is slow |
| Stable training | Exposure bias (train/test mismatch) |
| Strong long-range dependencies | Mode dropping in high-entropy regions |
| Scalable to huge models | Requires discrete tokenization |

## 3. Variational Autoencoders (VAEs)

### 3.1 Formulation

VAE learns *p_θ(x|z)* and *q_φ(z|x)* by maximizing the evidence lower bound (ELBO):

*ELBO = E_{q_φ(z|x)}[log p_θ(x|z)] - KL(q_φ(z|x) || p(z))*

The first term is reconstruction; the second regularizes the posterior toward the prior [ESTABLISHED].

### 3.2 Variants

- **β-VAE**: adds weight β to KL term to encourage disentanglement.
- **VQ-VAE**: discretizes latent space via vector quantization; enables discrete codebooks for downstream generation.
- **NVAE, VDVAE**: hierarchical VAEs with many latent layers.
- **Denoising/score VAEs**: integrate diffusion into latent space.

### 3.3 Strengths and Weaknesses

VAEs provide a principled latent space and fast sampling but suffer from posterior collapse (encoder ignores latent), blurry reconstructions, and the ELBO gap (approximation error) [ESTABLISHED]. Disentanglement is not guaranteed and often fails in practice [CONTESTED].

## 4. Generative Adversarial Networks (GANs)

### 4.1 Formulation

GAN pits generator *G* against discriminator *D* in a minimax game:

*min_G max_D E_{x~p_data}[log D(x)] + E_{z~p(z)}[log(1 - D(G(z)))]*

At equilibrium, *G* recovers the data distribution [ESTABLISHED].

### 4.2 Training Dynamics

GAN training is notoriously unstable: mode collapse, vanishing gradients, and non-convergence are common [ESTABLISHED]. Mitigations include Wasserstein GAN (WGAN) with gradient penalty, spectral normalization, progressive growing, and StyleGAN's style-based architecture [ESTABLISHED].

### 4.3 Variants

- **DCGAN**: convolutional architecture for stable image generation.
- **StyleGAN**: style-based generator enabling fine-grained control; dominant for high-fidelity faces.
- **Pix2Pix, CycleGAN**: conditional/image-to-image translation.
- **BigGAN**: large-scale class-conditional generation.
- **StyleGAN3**: translation/rotation equivariance.

### 4.4 Strengths and Weaknesses

GANs produce sharp, high-quality samples but lack a tractable likelihood, are sensitive to hyperparameters, and may collapse to few modes [ESTABLISHED]. They remain competitive for image synthesis and editing but have been largely superseded by diffusion for general-purpose generation [EMERGING].

## 5. Diffusion and Score-Based Models

### 5.1 Formulation

Diffusion models define a forward process that gradually adds Gaussian noise to data and learn to reverse it:

*q(x_t | x_{t-1}) = N(x_t; √(1-β_t) x_{t-1}, β_t I)*

The reverse process *p_θ(x_{t-1}|x_t)* is learned to denoise [ESTABLISHED]. Equivalent to score matching: learn *∇_x log p(x)* and sample via Langevin dynamics [ESTABLISHED].

### 5.2 Key Variants

- **DDPM**: denoising diffusion probabilistic models; discrete timesteps.
- **Score SDE**: continuous-time formulation via stochastic differential equations.
- **DDIM**: deterministic, faster sampling.
- **Latent diffusion (Stable Diffusion)**: operate in VAE latent space for efficiency.
- **Consistency models**: one-step generation via consistency training.
- **Flow matching**: learn vector fields for probability flow ODEs; simpler objective than score matching.

### 5.3 Architectures

Modern diffusion models use U-Net (convolutional) or Diffusion Transformer (DiT) backbones. DiT scales better and has become dominant for high-resolution generation [ESTABLISHED]. Conditioning via cross-attention (text, class) or adaptive normalization is standard [ESTABLISHED].

### 5.4 Strengths and Weaknesses

Diffusion offers stable training, high sample quality, and controllability but requires many sampling steps (now reduced to O(1)–O(10) via distillation) and does not provide explicit likelihood [ESTABLISHED]. It has become the dominant paradigm for image, video, and 3D generation [ESTABLISHED].

## 6. Normalizing Flows

### 6.1 Formulation

Flows define an invertible transformation *x = f(z; θ)* from a simple base distribution *p(z)* to data space. The change-of-variables formula gives exact likelihood:

*log p(x) = log p(z) - log |det J_f(z)|*

### 6.2 Architectures

- **RealNVP, Glow**: affine coupling layers.
- **Neural spline flows**: monotonic rational-quadratic splines for flexibility.
- **Continuous normalizing flows (CNFs)**: ODE-based flows with instantaneous change of variables.

### 6.3 Strengths and Weaknesses

Flows give exact likelihood and fast sampling but are constrained by invertibility and Jacobian computation; scaling to high-dimensional data is difficult [ESTABLISHED]. They remain useful for density estimation and as components in hybrid models [EMERGING].

## 7. Energy-Based Models (EBMs)

EBMs define *p(x) ∝ exp(-E_θ(x))* where *E* is a learned energy function. Training via contrastive divergence or score matching is possible but sampling requires MCMC [ESTABLISHED]. EBMs are theoretically elegant but practically limited by slow inference and training instability [ESTABLISHED]. Recent work integrates energy-based objectives into diffusion models [EMERGING].

## 8. Hybrid and Emerging Architectures

### 8.1 Diffusion Language Models

Apply diffusion to discrete text by corrupting tokens and learning to denoise. Offers parallel decoding vs AR but lags in quality as of late 2026 [EMERGING].

### 8.2 Masked Autoregressive Models

Combine AR and bidirectional prediction (e.g., MUSE, LLaDA). Improve parallelism while maintaining quality [EMERGING].

### 8.3 Mixture-of-Experts (MoE)

Sparse activation of expert subnetworks scales capacity without proportional compute. Dominant in large LLMs (e.g., Mixtral, Grok) [ESTABLISHED].

### 8.4 Multimodal Unified Models

Single architectures handling text, image, audio, and video (e.g., Gemini, GPT-4o). Early evidence suggests unified training improves cross-modal transfer but may sacrifice modality-specific depth [CONTESTED].

## 9. Comparative Analysis

| Architecture | Likelihood | Sampling Speed | Sample Quality | Training Stability | Controllability |
|---|---|---|---|---|---|
| Autoregressive | Exact | Slow | High | High | Medium |
| VAE | Bound | Fast | Medium | High | Medium |
| GAN | None | Fast | Very High | Low | High |
| Diffusion | Implicit | Medium→Fast | Very High | High | High |
| Flow | Exact | Fast | Medium-High | Medium | Medium |
| EBM | Implicit | Slow | High | Low | Medium |

No architecture dominates all dimensions; the choice depends on modality, quality requirements, and computational budget [ESTABLISHED].

## 10. Historical Trajectory and Current Dominance

- **2014**: GANs introduced; VAEs refined.
- **2017**: Transformers enable large AR models.
- **2020**: Diffusion models match GANs on images.
- **2021–2023**: Latent diffusion and large LLMs dominate.
- **2024–2026**: Diffusion transformers, multimodal models, and agentic systems emerge; GANs decline but persist in specialized domains [ESTABLISHED].

## 12. Training Dynamics and Optimization

### 12.1 Autoregressive Training Details

Teacher forcing trains on gold prefixes while inference consumes model-generated prefixes—exposure bias causes error accumulation, especially for long sequences [ESTABLISHED]. Mitigations include scheduled sampling (mix gold and model tokens during training), Professor forcing (train on model outputs with a discriminator), and reinforcement learning on sequence-level rewards. In practice, modern LLMs mitigate exposure bias largely through scale and instruction tuning rather than explicit correction [EMERGING].

Key hyperparameters: learning rate (typically 1e-4 to 6e-4 with warmup and cosine decay), batch size (millions of tokens per step at frontier scale), weight decay (~0.1), gradient clipping, and dropout (often minimal at scale) [ESTABLISHED].

### 12.2 GAN Training Instability, Explained

The GAN objective is a saddle-point problem, not a minimization problem; simultaneous gradient descent can cycle or diverge [ESTABLISHED]. Practical symptoms: discriminator overpowering generator (vanishing gradients), generator collapsing to few modes, oscillating losses. Established mitigations:

- **Wasserstein loss with gradient penalty**: replaces JS divergence with Earth-Mover distance, providing gradients everywhere [ESTABLISHED].
- **Spectral normalization**: constrain Lipschitz constant of discriminator.
- **TTUR**: different learning rates for generator and discriminator.
- **Progressive growing**: start low-resolution, add layers gradually.
- **Consistency regularization** and **diffaug**: stabilize via augmentation.

Despite these, GANs remain harder to train than diffusion models, which is the proximate cause of their decline in general-purpose generation [ESTABLISHED].

### 12.3 Diffusion Training Objectives Compared

| Objective | Form | Properties |
|---|---|---|
| DDPM (ε-prediction) | predict noise ε | Simple, stable, many steps |
| v-prediction | predict v = α·ε − σ·x | Better at low SNR; used in SDXL |
| x0-prediction | predict clean data | Intuitive; sensitive at high noise |
| Flow matching | regress vector field | Straight paths, few-step capable |
| Consistency | self-consistency across t | One-step generation |

The choice of parameterization materially affects sample quality and the number of sampling steps required [ESTABLISHED]. Flow matching's straight probability paths explain its rise as a simpler alternative to score matching [EMERGING].

### 12.4 Conditioning Mechanisms

- **Cross-attention**: text/class embeddings attend into the denoising network; the dominant mechanism for text-to-image [ESTABLISHED].
- **Adaptive normalization (AdaGN/FiLM)**: scale and shift features by condition embedding; common in class-conditional models.
- **Concatenation**: condition channels appended to input; simple but less expressive.
- **ControlNet-style adapters**: frozen backbone + trainable copy conditioned on extra inputs (depth maps, poses, edges) [ESTABLISHED].

### 12.5 Scaling Behavior

Across architectures, increasing parameters, data, and compute improves sample quality up to a point, then saturates or degrades due to optimization and data limits. Diffusion transformers (DiT) show cleaner scaling than U-Nets; autoregressive LMs show the most reliable power-law scaling [ESTABLISHED]. Whether similar scaling laws hold for video and 3D generation is an active empirical question [EMERGING].

## 13. Detailed Architectural Comparisons

### 13.1 Autoregressive vs. Diffusion for Text

Autoregressive LMs dominate text because discrete tokens suit factorization and likelihood evaluation is exact. Diffusion LMs (e.g., LLaDA, Dream) corrupt and denoise token sequences, enabling parallel generation and bidirectional context, but as of late 2026 they trail AR models on most benchmarks while showing promise for edit-friendly generation [EMERGING]. Masked models (BERT-style) remain better for understanding than generation [ESTABLISHED].

### 13.2 VAE Latent Spaces in Practice

VQ-VAE discretizes latents into a learned codebook, enabling transformer models over discrete codes—this pipeline underlies DALL·E's first version, Parti, and modern image tokenizers (e.g., SDXL's VAE, MAGVIT-v2) [ESTABLISHED]. The codebook size (typically 8k–16k entries) and downsampling factor (8×–16×) determine the fidelity–efficiency trade-off [ESTABLISHED].

### 13.3 GANs Where They Still Win

GANs retain niches: real-time image generation on edge devices, image editing with few-step inference, and domains where adversarial objectives align with perceptual quality (faces, textures) [EMERGING]. StyleGAN remains the standard for face synthesis and manipulation; its latent space supports interpretable edits (age, pose, expression) [ESTABLISHED].

### 13.4 Normalizing Flows in Hybrid Systems

Flows are rarely used standalone for high-dimensional generation but excel as invertible components: variational posteriors, coupling layers inside VAEs, and exact-likelihood modules for hybrid models [EMERGING]. Their Jacobian constraint makes them awkward at scale, which explains their niche status [ESTABLISHED].

## 14. Architectural Decision Framework

Choosing a generative architecture reduces to answering:

1. **Do we need exact likelihood?** → flows, autoregressive, (VAE bound). Otherwise diffusion/GAN suffice.
2. **Is sampling latency critical?** → GAN, distilled diffusion, few-step consistency models.
3. **Is diversity or fidelity prioritized?** → maximum-likelihood favors coverage; adversarial favors sharpness.
4. **What is the data modality?** → discrete sequences suit AR; continuous high-dimensional data suit diffusion; small structured data suits flows/EBMs.
5. **How much control is needed?** → diffusion and AR with classifier-free guidance offer the richest conditioning.
6. **What is the compute budget?** → training cost: GAN ≈ diffusion > flow > VAE ≈ AR; inference cost varies by sampling steps.

No architecture dominates; the decision is a multi-objective trade-off that must be made per application [ESTABLISHED].

## 15. Implementation Notes

### 15.1 Reproducibility Concerns

Generative model papers frequently under-report training details: data filtering pipelines, augmentation schedules, sampling hyperparameters (guidance scale, number of steps, sampler type), and random seeds. Sample quality is highly sensitive to these choices—two runs of the same architecture with different seeds can produce visibly different aesthetics [ESTABLISHED]. For corpus-grade documentation, reproduction requires logging: tokenizer version, data mixture and order, optimizer hyperparameters, EMA decay (exponential moving average of weights, near-universal in diffusion training), and evaluation protocol [ESTABLISHED].

### 15.2 Common Failure Modes in Practice

- **Mode collapse** (GAN): monitor discriminator loss and sample diversity; sudden drops in diversity signal collapse.
- **Posterior collapse** (VAE): KL term → 0; monitor KL per dimension; use β scheduling or free-bits.
- **Exposure bias** (AR): monitor perplexity gap between teacher-forced and self-generated text.
- **Train/inference mismatch** (diffusion): classifier-free guidance scale trades prompt adherence against diversity and artifact amplification; typical range 3–12 [ESTABLISHED].
- **Tokenization artifacts** (AR over images/audio): codebook collapse in VQ-VAE; monitor codebook usage statistics.

### 15.3 Hardware and Systems Considerations

Training frontier generative models requires distributed systems expertise: data parallelism, tensor parallelism, pipeline parallelism, activation checkpointing, mixed precision (FP16/BF16), and communication optimization. Inference optimization—KV caching for AR models, step distillation and TensorRT-LLM-style kernels for diffusion—determines whether research prototypes become deployable systems [ESTABLISHED]. These engineering realities increasingly shape which architectures get adopted, independent of pure quality considerations.

## 16. Cross-Architecture Case Study: Image Generation 2014–2026

Tracing image generation illustrates how architectural trade-offs played out in practice [ESTABLISHED]:

- **2014–2017 (GAN era)**: DCGAN stabilized training; Wasserstein GANs fixed mode collapse partially; results were blurry or limited diversity.
- **2018–2019 (StyleGAN)**: style-based modulation achieved photorealistic faces; demonstrated that architecture (not just objective) determines controllability—StyleGAN's W-space enabled semantic editing.
- **2020–2021 (Diffusion emergence)**: DDPM matched GAN quality with stable training; ADM (guided diffusion) scaled to ImageNet; the field began pivoting.
- **2022 (Latent diffusion)**: Stable Diffusion moved diffusion to VAE latents, enabling consumer GPUs and open-source ecosystems; ControlNet added spatial control.
- **2023–2024 (Scaling and unification)**: DiT showed transformers scale better than U-Nets; SDXL/SD3/FLUX pushed resolution and quality; video diffusion extended the paradigm temporally.
- **2025–2026 (Few-step and unified)**: consistency/flow models reduced sampling to O(1) steps; unified multimodal models blur text/image boundaries.

Each transition was driven less by raw quality than by a new capability axis: stability (diffusion vs GAN), efficiency (latent space), controllability (DiT + conditioning), and speed (few-step samplers) [ESTABLISHED].

## 17. Emerging Frontiers (Late 2026 Snapshot)

The following directions were active research areas at the time of writing; claims are hedged because the field moves quickly [EMERGING]:

- **World models for planning**: generative models trained to predict environment dynamics (Genie, GAIA-style interactive world models); used for RL policy training and as simulation engines for agents.
- **Video generation as world simulation**: text-to-video models increasingly exhibit physical consistency and interactivity, blurring the line between content generation and simulation.
- **Unified multimodal architectures**: single models generating and understanding across text/image/audio/video; early evidence of positive transfer but unresolved questions about interference between modalities.
- **Test-time compute architectures**: models that allocate variable compute per input (early-exit, adaptive computation, mixture-of-depths) rather than fixed forward passes.
- **Memory-augmented generation**: architectures with explicit external memory (retrieval, caches, learned memory tokens) extending effective context beyond the window.
- **Energy-based hybrids**: combining EBMs with diffusion or flow objectives for better calibrated densities.

## 18. Reproducibility and Open-Source Ecosystem

### 18.1 Open-Source Generative Stack

The generative AI ecosystem depends heavily on open-source releases [ESTABLISHED]:

- **Diffusion**: Stable Diffusion (CompVis/Stability), SDXL, SD3/FLUX (Black Forest Labs), Kandinsky, PixArt; Hugging Face Diffusers provides unified APIs.
- **LLMs**: Llama (Meta), Mistral/Mixtral, Qwen, DeepSeek, Gemma (Google), OLMo (AI2) — open-weight models enabling research and fine-tuning.
- **Audio**: AudioLM-style models, MusicGen (Meta), Stable Audio; Whisper for ASR.
- **Video**: AnimateDiff, CogVideoX, open video diffusion models trailing proprietary systems.
- **3D**: Instant-NGP (NeRF implementation), Gaussian splatting reference code, TripoSR feed-forward reconstruction.

### 18.2 Research Reproducibility Gaps

- **Compute disparity**: frontier results require clusters beyond most academic budgets; papers report results without full training details.
- **Data opacity**: proprietary training mixtures are undisclosed; dataset ablations are impossible for closed models.
- **Evaluation inconsistency**: FID implementations vary (feature extractor, sample count); reported numbers are not always comparable.
- **License fragmentation**: open weights carry varying licenses (Llama community license, Apache 2.0, research-only) affecting downstream use [ESTABLISHED].

## 19. Synthesis and Open Questions

The architecture landscape has consolidated: autoregressive transformers for language and tokens, diffusion transformers for continuous media, with hybrids (diffusion LMs, masked AR, MoE) probing the boundaries. Three deep questions remain: (a) whether a single architecture family can achieve state-of-the-art across all modalities; (b) whether the quality gains from scale will continue or hit data/optimization limits; and (c) whether alternative training objectives (energy-based, equilibrium-based, self-supervised hybrids) can match diffusion's stability without its sampling cost. For practitioners, the key insight is that architecture choice is downstream of the probability model being fit and the inference procedure required—architecture and objective are inseparable [ESTABLISHED].

## Cross-References

- Chapter 031 (Generative AI Foundations; AIIS-06-031) — probabilistic foundations and evaluation.
- Chapter 033 (Large Language Models; AIIS-06-033) — transformer AR models at scale.
- Chapter 034 (Multimodal Foundation Models; AIIS-06-034) — diffusion and transformer hybrids for cross-modal generation.
- Chapter 041 (Visual Foundations and Image Understanding; AIIS-08-041) — computer vision context for image generation.
- Chapter 044 (Visual Generation and Editing; AIIS-08-044) — applications of diffusion models in vision.
- Division 05 (Deep Learning) — neural network architectures and training.

## References / Further Reading

- Vaswani, A., et al. "Attention Is All You Need." NeurIPS 2017.
- Kingma, D. P., & Welling, M. "Auto-Encoding Variational Bayes." ICLR 2014.
- Goodfellow, I., et al. "Generative Adversarial Nets." NeurIPS 2014.
- Ho, J., et al. "Denoising Diffusion Probabilistic Models." NeurIPS 2020.
- Song, Y., et al. "Score-Based Generative Modeling through Stochastic Differential Equations." ICLR 2021.
- Karras, T., et al. "Analyzing and Improving the Image Quality of StyleGAN." CVPR 2020.
- Peebles, W., & Xie, S. "Scalable Diffusion Models with Transformers." ICCV 2023.
- Lipman, Y., et al. "Flow Matching for Generative Modeling." ICLR 2023.
- Kingma, D. P., & Gao, R. "Understanding Diffusion Objectives as the ELBO with Simple Data Augmentation." NeurIPS 2023.
- Rombach, R., et al. "High-Resolution Image Synthesis with Latent Diffusion Models." CVPR 2022.
