---
id: diffusion-models
title: "Diffusion Models: Denoising Diffusion Probabilistic Models and Score-Based Generation"
domain: deep_learning
subdomain: generative_models
abstract: "A comprehensive treatise on diffusion models: forward and reverse processes, denoising score matching, DDPM, score-based models, and applications in image and audio generation."
keywords: ["diffusion models", "DDPM", "score-based models", "denoising", "generative modeling", "image generation", "stable diffusion"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Ho, J., Jain, A., & Abbeel, P. (2020). Denoising diffusion probabilistic models. NeurIPS 2020."
  - "Song, Y. & Ermon, S. (2019). Generative modeling by estimating gradients of the data distribution. NeurIPS 2019."
  - "Dhariwal, P. & Nichol, A. (2021). Diffusion models beat GANs on image synthesis. NeurIPS 2021."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/12_diffusion_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Diffusion Models

## The diffusion framework

**Diffusion models** generate data by learning to reverse a gradual noising process. Two processes:

- **Forward process**: gradually add noise to data until pure noise.
- **Reverse process**: learn to denoise, generating data from noise.

### Forward process (diffusion)

Markov chain adding Gaussian noise:

```
q(x_t | x_{t-1}) = N(x_t; √(1-β_t) x_{t-1}, β_t I)
```

where `β_t` = noise schedule (increasing over time).

After `T` steps, `x_T` is approximately pure Gaussian noise.

### Reverse process (denoising)

Learn to reverse noise:

```
p_θ(x_{t-1} | x_t) = N(x_{t-1}; μ_θ(x_t, t), Σ_θ(x_t, t))
```

Neural network predicts mean and variance of reverse transition.

### Training objective

Simplified loss (Ho et al., 2020):

```
L = E_{t,x_0,ε} [ ||ε - ε_θ(√ᾱ_t x_0 + √(1-ᾱ_t) ε, t)||² ]
```

where:
- `ε` = noise added
- `ε_θ` = noise prediction network
- `ᾱ_t` = cumulative product of noise schedule
- `t` = timestep

Network learns to predict noise added at each step — enables denoising.

## DDPM (Denoising Diffusion Probabilistic Models)

Ho et al. (2020): practical implementation with simplified objective.

### Noise schedule

Linear schedule: `β_t` increases linearly from `β_1 = 10^{-4}` to `β_T = 0.02` over `T = 1000` steps.

### Training

1. Sample data `x_0`, timestep `t`, noise `ε ~ N(0,I)`.
2. Create noisy sample: `x_t = √ᾱ_t x_0 + √(1-ᾱ_t) ε`.
3. Train network to predict noise: `ε_θ(x_t, t) ≈ ε`.

### Sampling

Iteratively denoise from `x_T ~ N(0,I)`:

```
for t = T to 1:
    ε̂ = ε_θ(x_t, t)
    x_{t-1} = (1/√α_t)(x_t - (β_t/√(1-ᾱ_t)) ε̂) + σ_t z
```

where `z ~ N(0,I)` for `t > 1`, `z = 0` for `t = 1`.

## Score-based models

Song & Ermon (2019): learn gradient of log-density (`score function`).

### Score matching

Train network to estimate `∇_x log p(x)`:

```
L = E_x [ ||s_θ(x) - ∇_x log p(x)||² ]
```

### Denoising score matching

Add noise at multiple scales, learn score of noisy distribution:

```
L = E_{x,σ} [ ||s_θ(x_σ) - ∇_{x_σ} log p_σ(x_σ)||² ]
```

where `x_σ = x + σ ε`.

### Connection to diffusion

Score-based models and diffusion models are equivalent — both learn to reverse diffusion process. Diffusion models parameterize noise prediction; score-based models parameterize score directly.

## Architectural improvements

### U-Net backbone

Diffusion models typically use U-Net architecture:
- Encoder-decoder with skip connections.
- Attention mechanisms for long-range dependencies.
- Timestep conditioning via embeddings.

### Improved noise schedules

- **Cosine schedule**: better than linear for high-resolution images.
- **Learned schedules**: optimize noise schedule during training.

### Classifier-free guidance

Train model with and without class conditioning:

```
ε̂ = ε_uncond + s(ε_cond - ε_uncond)
```

where `s` = guidance scale. Improves sample quality at cost of diversity.

### Latent diffusion

Operate in latent space instead of pixel space:
- Train autoencoder to compress images to latent.
- Train diffusion model on latent representations.
- Much faster, lower memory.

**Stable Diffusion** uses latent diffusion — enables high-resolution generation on consumer GPUs.

## Applications

### Image generation

- **Text-to-image**: Stable Diffusion, DALL-E 2, Imagen.
- **Image-to-image**: img2img, inpainting, outpainting.
- **Super-resolution**: enhance image resolution.

### Other modalities

- **Audio generation**: WaveGrad, DiffWave for speech synthesis.
- **Video generation**: Make-A-Video, Imagen Video.
- **3D generation**: DreamFusion, Magic3D.
- **Molecule generation**: drug discovery.

## Advantages over GANs

| Aspect | Diffusion | GAN |
|--------|-----------|-----|
| Training stability | Stable | Unstable |
| Sample quality | Excellent | Excellent |
| Mode coverage | Good | May collapse |
| Training speed | Slow (many steps) | Fast |
| Inference speed | Slow (iterative) | Fast (single pass) |
| Interpretability | More interpretable | Less |

Diffusion models dominate image generation despite slower inference — stability and quality outweigh speed.

## Efficiency improvements

### Reduced steps

- **DDIM** (Denoising Diffusion Implicit Models): deterministic sampling, fewer steps.
- **DPM-Solver**: ODE-based solver, 10-20 steps instead of 1000.
- **Consistency models**: one-step or few-step generation.

### Distillation

Train smaller/faster model to mimic diffusion model.

### Quantization

Reduce precision for faster inference (8-bit, 4-bit).

## Historical context

- **2015**: Diffusion concepts in non-equilibrium thermodynamics.
- **2019**: Score-based generative models (Song & Ermon).
- **2020**: DDPM (Ho et al.) — practical implementation.
- **2021**: Diffusion beats GANs on image synthesis (Dhariwal & Nichol).
- **2022**: Latent diffusion, Stable Diffusion — democratizes image generation.
- **Present**: Diffusion models dominate generative AI.

## References within the treatise

Ho et al. (2020) DDPM; Song & Ermon (2019) score-based; Dhariwal & Nichol (2021); Rombach et al. (2022) Stable Diffusion; Song et al. (2021) DDIM; Lipman et al. (2023) flow matching.

## Detailed derivation: why predicting ε works

### The forward marginal

Because the forward process is Gaussian with a fixed schedule, `q(x_t | x_0)` has a closed form — no need to iterate:

```
q(x_t | x_0) = N( x_t ; √ᾱ_t · x_0 , (1 - ᾱ_t) I )
where ᾱ_t = Π_{s=1}^{t} (1 - β_s)
```

So `x_t = √ᾱ_t · x_0 + √(1-ᾱ_t) · ε` for `ε ~ N(0,I)` — a clean linear-Gaussian corruption.

### Posterior q(x_{t-1} | x_t, x_0) is tractable

The key trick in DDPM: although the true reverse `q(x_{t-1} | x_t)` is intractable, conditioning on `x_0` makes it Gaussian with closed-form parameters:

```
q(x_{t-1} | x_t, x_0) = N( x_{t-1} ; μ̃_t(x_t, x_0), β̃_t I )
μ̃_t = [ √ᾱ_{t-1} β_t / (1-ᾱ_t) ] x_0 + [ √α_t (1-ᾱ_{t-1}) / (1-ᾱ_t) ] x_t
β̃_t = (1-ᾱ_{t-1}) / (1-ᾱ_t) · β_t
```

The network is trained to predict the *noise* `ε` rather than `x_0` or `μ̃` directly. Why ε? Because `ε` is the only unknown in the reparameterization `x_t = √ᾱ_t x_0 + √(1-ᾱ_t) ε` — predicting it is equivalent to predicting `x_0` (`x̂_0 = (x_t - √(1-ᾱ_t) ε̂)/√ᾱ_t`), and the ε-parameterization has empirically better-conditioned gradients, especially at high noise levels where `x_0`-prediction would be dominated by the prior.

### The simplified objective

Ho et al. showed that dropping all weighting coefficients from the full variational bound and training plain MSE on `ε` works best in practice:

```
L_simple = E_{t, x_0, ε} [ ||ε - ε_θ(x_t, t)||² ]
```

The timestep `t` is embedded (via sinusoidal encoding + MLP) and fed to every residual block — the network conditions its denoising behavior on the noise level.

## Sampling: the reverse chain in detail

```
x_T ~ N(0, I)
for t = T, T-1, ..., 1:
    ε̂ = ε_θ(x_t, t)
    μ_θ = (1/√α_t) · (x_t - (β_t / √(1-ᾱ_t)) · ε̂)
    σ_t² = β̃_t   (or β_t — DDPM uses β̃_t; "DDPM-η" interpolates)
    x_{t-1} = μ_θ + σ_t · z,   z ~ N(0,I)  for t > 1;  z = 0 for t = 1
return x_0
```

The stochastic term `σ_t z` is what makes each sample unique given the same noise — it re-injects uncertainty consistent with the learned reverse transition. Setting `σ_t = 0` yields a deterministic ODE-like sampler (the DDIM limit).

## Noise schedules compared

| Schedule | β_t form | Properties |
|---|---|---|
| Linear (DDPM) | `β_1=1e-4 → β_T=0.02` | Simple; fine for ≤64×64 |
| Cosine (Nichol & Dhariwal) | `ᾱ_t` follows cosine | Spends more steps at mid-noise; better for high-res |
| Learned | `β_t` optimized | Marginal gains; rarely used |
| VP-SDE continuous | `β(t)` in SDE limit | Foundation of score-based view |

The cosine schedule's insight: linear β puts too few steps in the critical mid-noise regime where semantic content forms. Cosine `ᾱ` allocates more denoising capacity there.

## DDIM: deterministic fast sampling

DDIM (Song et al., 2021) reparameterizes the reverse process to be non-Markovian, enabling deterministic sampling and far fewer steps:

```
x_{t-1} = √ᾱ_{t-1} · x̂_0 + √(1-ᾱ_{t-1} - σ_t²) · ε̂ + σ_t · z
```

With `σ_t = 0` this is a deterministic map — same `x_T` always yields the same `x_0`. DDIM with 20–50 steps produces good samples vs. 1000 for DDPM, at some diversity cost.

## Score-based formulation: the unifying view

The denoising score-matching objective trains `s_θ(x_t, t) ≈ ∇_{x_t} log p_t(x_t)` — the gradient of the log-density of the noisy distribution. Tweedie's formula connects the two parameterizations:

```
E[x_0 | x_t] = (x_t + (1-ᾱ_t) · ∇_{x_t} log p_t(x_t)) / √ᾱ_t
```

So predicting ε is (up to scale) predicting the score — diffusion models *are* score-based generative models, just parameterized differently. This equivalence unified the literature: DDPM (discrete-time Markov), NCSN (Song & Ermon, continuous noise levels), and score-SDE (Song et al., 2021) are all instances of one framework.

## Classifier-free guidance: the quality-diversity dial

Condition the model on text/image label `c` during training by randomly dropping `c` (replaced with ∅) ~10–20% of the time. At inference:

```
ε̂ = ε_θ(x_t, ∅, t) + s · ( ε_θ(x_t, c, t) - ε_θ(x_t, ∅, t) )
```

`s > 1` amplifies the conditional direction — better prompt adherence and fidelity, less diversity. Typical `s = 5–12` for images. This single trick accounts for much of the quality jump in modern text-to-image systems.

## Latent diffusion: why pixels → latents

Pixel-space diffusion on 512×512×3 images means the U-Net processes ~786k values per step — expensive. **Latent diffusion** (Rombach et al., 2022, Stable Diffusion):

1. Train an autoencoder (usually VAE or VQ-VAE) to compress images `x` to latents `z` of shape e.g. `64×64×4` — a ~48× spatial reduction.
2. Train the diffusion model entirely in latent space: forward process corrupts `z`, U-Net denoises `z`.
3. At inference, denoise `z` then decode to pixels with the frozen decoder.

Perceptual quality stays high because the autoencoder preserves semantic content; speed improves ~4×+ and memory drops dramatically, enabling consumer-GPU generation and the entire open text-to-image ecosystem.

## Beyond ε-prediction: flow matching and rectified flow

**Flow matching** (Lipman et al., 2023) generalizes diffusion: instead of a fixed noising process, learn a velocity field `v_θ(x_t, t)` that transports noise to data along straight paths (rectified flow). Fewer steps needed, simpler theory, and it subsumes diffusion as a special case. Stable Diffusion 3 and several video models adopt flow-matching objectives.

## Practical training notes

- **Loss weighting**: `L_simple` treats all timesteps equally; some works reweight by `λ_t` (e.g., Min-SNR weighting) to emphasize mid-noise levels.
- **EMA weights**: exponential moving average of parameters is standard for evaluation — diffusion models benefit strongly.
- **Mixed precision**: bf16 for the U-Net; keep the autoencoder and guidance math in fp32.
- **Timestep sampling**: uniform `t` is standard; some prefer log-uniform or cosine-weighted sampling.

## Exercises

1. Derive `q(x_t | x_0)` for the linear schedule and verify it matches iterative application of the Markov forward process for `t = 3`.
2. Implement a minimal DDPM on 2-D Gaussian-mixture data in NumPy; visualize the reverse trajectory.
3. Implement DDIM sampling with `σ_t = 0` and measure quality vs. step count (10, 20, 50, 100).
4. Derive the Tweedie formula connection: show that `ε̂` and the score `s` differ only by a known scale factor.
5. Implement classifier-free guidance on a toy conditional model and plot the fidelity-diversity tradeoff vs. guidance scale `s`.
6. Explain why latent diffusion preserves quality: what does the autoencoder bottleneck remove, and why doesn't the diffusion model need to model it?

## Conditional generation and image editing

Modern diffusion systems are overwhelmingly conditional:

- **Text conditioning**: a text encoder (CLIP, T5) embeds the prompt; its output is injected into the U-Net via **cross-attention** — image tokens attend to text tokens, so generation is grounded in the prompt. Classifier-free guidance (covered above) amplifies this conditioning.
- **Image conditioning (img2img)**: start the reverse process from a noisy version of a real image rather than pure noise — the model denoises toward a semantically similar but stylistically new image. The noise level controls the strength of the transformation.
- **Inpainting**: mask the region to generate; the model conditions on unmasked context and fills the hole coherently.
- **ControlNet**: freeze the base model and train a parallel encoder that injects spatial conditions (edges, depth, pose) into the decoder — precise structural control without retraining the backbone.
- **LoRA fine-tuning**: train small low-rank adapter matrices on top of frozen weights — cheap personalization (a specific artist's style, a character) without full model copies.

## From images to other modalities

- **Audio**: WaveGrad, DiffWave adapt the same ε-prediction framework to waveforms — mel-spectrogram diffusion + vocoder is the standard TTS/music pipeline.
- **Video**: extends image diffusion with temporal attention or 3-D convolutions; models like Sora-style systems factorize into a spatiotemporal VAE + diffusion transformer.
- **3D**: DreamFusion optimizes a NeRF/3D representation against a 2-D diffusion model's score — no 3-D training data needed (score distillation sampling).
- **Molecules**: EQ-GNN-diffusion and similar generate valid molecular graphs by denoising in a learned chemical space.

## Theoretical connections

- **Score matching ↔ diffusion**: covered above — they are the same framework under different parameterizations.
- **Stochastic interpolants / flow matching**: generalize the path between noise and data; diffusion is the variance-preserving special case.
- **Entropy and the second law**: the forward noising process increases entropy monotonically; the learned reverse is a learned Maxwell's-demon that decreases it — a thermodynamic framing from the non-equilibrium-statistical-mechanics roots of the method (Sohl-Dickstein et al., 2015).

## Sampling quality: what actually matters

- **Step count**: DDPM needs ~1000 steps; DDIM/DPM-solver get acceptable quality at 20–50; consistency models at 1–4.
- **Guidance scale**: the single most impactful inference hyperparameter — `s=1` is faithful but bland, `s=7–12` is the typical sweet spot, higher over-saturates.
- **Scheduler choice**: DPMSolver++/UniPC are current defaults for few-step sampling; Euler is the baseline.
- **Seed sensitivity**: same prompt + different seed → meaningfully different images; there is no "the" correct output.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Blurry/oversmoothed | Too few steps, guidance too low | More steps, higher guidance, better scheduler |
| Oversaturated/artifacts | Guidance too high | Lower `s`, fewer steps |
| Prompt ignored | Weak text encoder, low guidance | Stronger encoder, higher `s`, negative prompts |
| Incoherent composition | Attention dilution at high res | Regional prompting, multi-diffusion |
| Hand/finger artifacts | Training data + inductive bias limits | Negative prompts, hand-tuned LoRAs, newer models |

## Exercises (continued)

7. Implement DDPM sampling on a pre-trained small model (or toy data) and measure FID vs. step count for DDPM vs. DDIM.
8. Derive the posterior mean `μ̃_t` for `q(x_{t-1}|x_t,x_0)` from Bayes' rule and the Gaussian forward process.
9. Implement classifier-free guidance on a toy conditional diffusion and visualize the fidelity-diversity tradeoff.
10. Research consistency models (Song et al., 2023): how do they achieve 1–4 step generation, and what is distilled from the teacher?

## The diffusion training pipeline end-to-end

A complete text-to-image pipeline (Stable Diffusion-style) has four components:

1. **Text encoder**: CLIP/T5 embeds the prompt into a sequence of token embeddings.
2. **Variational autoencoder**: compresses images to latents; decoder reconstructs at inference.
3. **Denoising U-Net**: conditioned on timestep `t` and text embeddings via cross-attention; predicts `ε` (or `v` in flow-matching variants).
4. **Sampler + scheduler**: DDIM/DPM-Solver/UniPC iterates the reverse process with classifier-free guidance.

Training touches only components 2 and 3; the text encoder is frozen (or lightly fine-tuned). This modularity is why the ecosystem exploded — swap the text encoder, the autoencoder, or the sampler independently.

## Scaling laws and compute

Diffusion model quality scales predictably with compute, similar to LLMs:

- **Model size**: bigger U-Nets/DiTs → better FID, diminishing returns after ~1B params for images.
- **Training steps**: more iterations → better convergence; quality plateaus eventually.
- **Resolution**: higher resolution needs more compute quadratically (attention) or linearly (conv); latent diffusion mitigates this.
- **Data**: more diverse, high-quality images → better generalization; LAION-scale datasets enabled the open ecosystem.

## Distillation and acceleration

The slow iterative sampling is diffusion's main weakness. Acceleration strategies:

- **Progressive distillation** (Salimans & Ho, 2022): train a student to match a teacher's multi-step output in fewer steps — halving steps each round.
- **Consistency models** (Song et al., 2023): learn a function mapping any point on the diffusion trajectory to the origin — enables 1–4 step generation.
- **Adversarial diffusion distillation** (Sauer et al., 2023): combine distillation with adversarial loss — 1–4 step generation at near-original quality.
- **Speculative decoding analog**: draft model proposes, diffusion model verifies — parallelizes the sequential chain.

## Safety and alignment considerations

- **NSFW filtering**: training data filtering + inference-time safety checkers; open models vary widely in safety posture.
- **Deepfakes**: diffusion models make photorealistic synthetic media trivial — watermarking (e.g., C2PA, SynthID) and detection are active research areas.
- **Copyright**: models trained on scraped data raise unresolved legal questions; opt-out mechanisms and licensed datasets are emerging responses.
- **Bias**: training data biases propagate to generated content — underrepresentation in data → underrepresentation in outputs.

## Exercises (continued)

11. Implement progressive distillation on a toy diffusion model: halve the step count each round and measure quality.
12. Compare latent-space vs. pixel-space diffusion on a small dataset — measure FID, speed, and memory.
13. Implement a simple consistency model objective and explain how it enables few-step generation.
14. Research the score-SDE formulation (Song et al., 2021): how does it unify VP-SDE and sub-VP-SDE, and what does it reveal about the noise schedule?

## Further reading

- Ho, Jain & Abbeel (2020), *Denoising Diffusion Probabilistic Models* — DDPM.
- Song & Ermon (2019), *Generative modeling by estimating gradients of the data distribution* — score matching origin.
- Song et al. (2021), *Score-Based Generative Modeling through Stochastic Differential Equations* — the unifying SDE framework.
- Dhariwal & Nichol (2021), *Diffusion Models Beat GANs on Image Synthesis* — the quality milestone.
- Rombach et al. (2022), *High-Resolution Image Synthesis with Latent Diffusion Models* — Stable Diffusion.
- Song et al. (2021), *Denoising Diffusion Implicit Models* — DDIM fast sampling.
- Lipman et al. (2023), *Flow Matching for Generative Modeling* — the flow-matching generalization.
