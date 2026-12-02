---
id: autoencoders-vae
title: "Autoencoders and Variational Autoencoders: Learning Compressed Representations"
domain: deep_learning
subdomain: architectures
abstract: "A detailed treatise on autoencoders: architecture, training objectives, denoising and sparse variants, variational autoencoders (VAEs), and applications in representation learning and generation."
keywords: ["autoencoder", "VAE", "variational autoencoder", "representation learning", "generative model", "latent space", "dimensionality reduction"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Hinton, G. E. & Salakhutdinov, R. R. (2006). Reducing the dimensionality of data with neural networks. Science, 313(5786), 504–507."
  - "Kingma, D. P. & Welling, M. (2014). Auto-encoding variational Bayes. ICLR 2014."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/10_autoencoders_vae.md
document_type: document
last_reviewed: 2026-11-25
---

# Autoencoders and Variational Autoencoders

## Autoencoders: learning compressed representations

An **autoencoder** is a neural network that learns to compress input into low-dimensional **latent representation** and reconstruct it:

```
Encoder: x → z = f(x)    (compress to bottleneck)
Decoder: ẑ → x̂ = g(z)   (reconstruct)
```

Trained to minimize reconstruction error: `L = ||x - x̂||²`.

### Architecture

```
Input (d) → Encoder → Latent (k << d) → Decoder → Output (d)
```

where `k` = latent dimension, `d` = input dimension.

### Bottleneck

The latent layer is narrower than input — forces compression. The learned latent representation captures essential structure.

## Types of autoencoders

### Vanilla autoencoder

Standard architecture, minimize reconstruction error. Learns deterministic mapping.

### Denoising autoencoder

Corrupt input (add noise, mask pixels), reconstruct clean input:

```
x̃ = corrupt(x)
z = encoder(x̃)
x̂ = decoder(z)
L = ||x - x̂||²
```

Learns robust representations — must infer clean signal from corrupted input.

### Sparse autoencoder

Add sparsity penalty on hidden activations:

```
L = ||x - x̂||² + λ Σ_j KL(ρ || ρ̂_j)
```

where `ρ` = target sparsity, `ρ̂_j` = average activation of hidden unit j. Forces most units inactive — interpretable features.

### Contractive autoencoder

Penalize Jacobian norm — encourages local invariance:

```
L = ||x - x̂||² + λ ||J_f(x)||_F²
```

Robust to small input perturbations.

### Convolutional autoencoder

Use CNN encoder/decoder for image data — exploits spatial structure.

### Variational autoencoder (VAE)

Probabilistic autoencoder — see below.

## Variational Autoencoders (VAEs)

**Kingma & Welling (2014)**: learn probabilistic latent space enabling generation.

### Problem with vanilla autoencoders

Vanilla autoencoders learn deterministic mapping — latent space is irregular, can't generate new samples easily.

### VAE solution

Instead of point estimate `z`, learn **distribution** `q(z|x)` (encoder) and `p(x|z)` (decoder).

**Encoder** outputs parameters of Gaussian: `μ(x), σ(x)`.
**Latent variable**: `z ~ N(μ(x), σ²(x))`.
**Decoder**: `p(x|z)` reconstructs input.

### Evidence lower bound (ELBO)

Maximize log-likelihood `log p(x)` — intractable due to integral. Use variational inference:

```
log p(x) ≥ E_{q(z|x)}[log p(x|z)] - KL(q(z|x) || p(z))
```

**ELBO** = reconstruction loss - KL divergence.

- **Reconstruction term**: `E[log p(x|z)]` — how well decoder reconstructs.
- **KL term**: `KL(q(z|x) || p(z))` — how close posterior is to prior (usually standard normal).

### Reparameterization trick

To backpropagate through sampling:

```
z = μ(x) + σ(x) ⊙ ε    where ε ~ N(0, I)
```

Makes sampling differentiable — enables gradient-based training.

### Training objective

```
L = -E_{q(z|x)}[log p(x|z)] + KL(q(z|x) || p(z))
```

Minimize negative ELBO.

### Generation

Sample from prior `z ~ p(z)` (usually N(0,I)), decode to generate new samples:

```
z ~ N(0, I)
x̂ = decoder(z)
```

## VAE properties

### Smooth latent space

KL regularization forces latent space to match prior — smooth, continuous. Nearby points in latent space decode to similar outputs.

### Generative model

Can generate new samples by sampling latent space — unlike vanilla autoencoders.

### Interpolation

Can interpolate between samples in latent space — smooth transitions.

### Disentangled representations

β-VAE adds weight β to KL term, encouraging disentanglement — each latent dimension captures independent factor.

## Applications

### Representation learning

- **Dimensionality reduction**: latent space as compressed representation.
- **Feature learning**: learn useful features for downstream tasks.
- **Anomaly detection**: high reconstruction error = anomaly.

### Data generation

- **Image generation**: generate new images.
- **Data augmentation**: generate synthetic training data.
- **Imputation**: fill missing values.

### Semi-supervised learning

VAE can leverage unlabeled data — semi-supervised VAE improves classification with few labels.

### Other applications

- **Molecular generation**: generate new molecules.
- **Text generation**: sequence VAEs.
- **Video prediction**: predict future frames.

## Autoencoders vs. VAEs

| Aspect | Autoencoder | VAE |
|--------|-------------|-----|
| Latent space | Deterministic | Probabilistic |
| Generation | Hard | Easy (sample latent) |
| Interpolation | May not work | Smooth |
| Training | Simple | More complex (KL term) |
| Interpretability | Less | More (disentangled) |

## Practical considerations

### Architecture

- **Encoder/decoder**: symmetric or asymmetric, MLP or CNN.
- **Latent dimension**: tune via validation — too small loses info, too large doesn't compress.
- **Bottleneck**: can be single layer or multiple layers.

### Hyperparameters

- **Learning rate**: typically 1e-3 to 1e-4.
- **KL weight**: β parameter controls regularization strength.
- **Batch size**: 32-256 typical.

### Training issues

- **Posterior collapse**: decoder ignores latent, KL → 0. Solutions: β-VAE, free bits, KL annealing.
- **Blurry reconstructions**: VAE generates average outputs. Solutions: more capacity, better architecture.

## Historical context

- **1980s**: Autoencoder concepts developed.
- **2006**: Hinton & Salakhutdinov use deep autoencoders for dimensionality reduction.
- **2013**: Denoising autoencoders (Vincent et al.).
- **2014**: VAE introduced (Kingma & Welling).
- **Present**: VAEs used for generation, representation learning; GANs and diffusion models often preferred for image quality.

## References within the treatise

Hinton & Salakhutdinov (2006); Kingma & Welling (2014); Vincent et al. (2010) denoising autoencoders; Higgins et al. (2017) β-VAE; Goodfellow, Bengio & Courville (2016).

## Formal derivation of the VAE objective

### The intractable marginal likelihood

A generative model defines `p_θ(x) = ∫ p_θ(x|z) p(z) dz`. For neural-network decoders this integral has no closed form — exact maximum likelihood is impossible.

### Variational bound

Introduce an approximate posterior `q_φ(z|x)`. For any `q`, Jensen's inequality gives:

```
log p_θ(x) = log ∫ p_θ(x|z) p(z) dz
           = log E_{q_φ(z|x)} [ p_θ(x|z) p(z) / q_φ(z|x) ]
           ≥ E_{q_φ(z|x)} [ log p_θ(x|z) ] - KL( q_φ(z|x) || p(z) )
           ≡ ELBO(x; θ, φ)
```

The gap between `log p(x)` and the ELBO is exactly `KL(q_φ(z|x) || p_θ(z|x))` — the true posterior. Training maximizes the ELBO, which simultaneously (a) improves reconstruction and (b) pushes the approximate posterior toward the prior.

For Gaussian encoder/decoder with unit-variance decoder noise, the two terms become:

```
L_recon = E[ ||x - g_θ(z)||² ]                       (or -log p(x|z))
L_KL    = -½ Σ_j (1 + log σ_j² - μ_j² - σ_j²)        (closed form for N(0,I) prior)
```

### Reparameterization trick, formally

Sampling `z ~ q_φ(z|x) = N(μ_φ(x), diag(σ_φ²(x)))` is non-differentiable. Write `z = μ_φ(x) + σ_φ(x) ⊙ ε` with `ε ~ N(0,I)`. The randomness is moved outside the parameters, so `∂z/∂φ` exists — gradients flow through `μ` and `σ` deterministically. This single trick made VAEs trainable with standard backprop.

### Why the KL term prevents memorization

Without `L_KL`, the encoder could map each input to an arbitrary point in latent space — a lookup table with no structure, unusable for generation. The KL penalty forces all posteriors toward `N(0,I)`, so (a) latent space is continuous and (b) sampling `z ~ N(0,I)` produces meaningful decodings. The tension between reconstruction (wants high-capacity, spread-out latents) and KL (wants compact, prior-matching latents) is the central design tradeoff.

## Posterior collapse and its fixes

**Posterior collapse**: the decoder becomes so powerful it ignores `z`, driving `q_φ(z|x) → p(z)` and `L_KL → 0` while `L_recon` stays low. The latent carries no information — generation fails.

| Fix | Mechanism |
|---|---|
| β-VAE (β>1) | Upweights KL — paradoxically can worsen collapse; used mainly for disentanglement |
| β<1 (β-VAE-lite) | Downweights KL early, anneals up — preserves information flow |
| KL annealing | Start with weight 0 on KL, ramp to 1 over training |
| Free bits | Subtract a constant from KL per dimension — guarantees minimum information |
| Decoder dropout/weak decoder | Prevent decoder from bypassing the latent |
| δ-VAE | Threshold KL below which it's ignored |

## Important VAE variants

### β-VAE (Higgins et al., 2017)

`L = L_recon + β·L_KL` with `β > 1`. The higher KL weight pressures the model toward a more factorized posterior where individual latent dimensions correspond to independent generative factors — disentanglement. The price is worse reconstruction.

### Conditional VAE (CVAE)

Condition both encoder and decoder on label `y`: `q(z|x,y)`, `p(x|z,y)`. Enables controlled generation — e.g., generate digit `7` by fixing `y = 7` and sampling `z`.

### Hierarchical VAE (HVAE)

Stack multiple latent levels `z_1 → z_2 → ... → x`. Each level gets its own KL term. Captures multi-scale structure; the top levels encode global factors, bottom levels local detail. NVAE and VDVAE scaled this to high-resolution images.

### Adversarial / hybrid approaches

- **VAEGAN**: add a discriminator on reconstructions to sharpen outputs.
- **VQ-VAE** (van den Oord et al., 2017): replace continuous latent with a learned discrete codebook via vector quantization — latent becomes a sequence of tokens, bridging VAEs and autoregressive models. Foundation of modern image tokenizers (e.g., the tokenizer in many diffusion LLMs).
- **VQ-VAE-2**: hierarchical quantization with a powerful autoregressive prior over codes.

## Deterministic autoencoder variants in depth

### Denoising autoencoder (Vincent et al., 2010)

Corruption types: additive Gaussian noise, masking (zero random pixels), salt-and-pepper. The denoising objective learns `p(x_clean | x_corrupt)` implicitly. Theory (Bengio et al.) connects it to score matching: a denoising AE trained with Gaussian corruption estimates the data score `∇_x log p(x)` in the noise limit — the same quantity diffusion models learn explicitly.

### Sparse autoencoder

KL sparsity penalty `Σ_j KL(ρ || ρ̂_j)` where `ρ̂_j` is the average activation of unit `j`. With `ρ ≈ 0.05`, each input activates ~5% of hidden units — features become localized and interpretable (classic result: edge detectors emerge on natural images). Modern sparse autoencoders are used for interpretability research on LLM activations.

### Contractive autoencoder

Penalty `λ||J_f(x)||_F²` where `f` is the encoder. The Jacobian Frobenius norm measures sensitivity to input perturbations — penalizing it encourages representations locally invariant to small input changes, related to manifold learning.

## Pseudocode: VAE training step

```
# Encoder: x -> (mu, log_var)
mu, log_var = encoder(x)
# Reparameterize
std = exp(0.5 * log_var)
z = mu + std * randn_like(std)
# Decoder
x_hat = decoder(z)
# Losses (Gaussian decoder assumed)
recon = mse(x, x_hat)                    # or -log p(x|z)
kl = -0.5 * sum(1 + log_var - mu**2 - exp(log_var))
loss = recon + beta * kl
loss.backward(); optimizer.step()
```

## Autoencoders beyond images

- **Sequence VAEs**: encode entire sequences into a single latent — used for dialog generation and text style transfer before transformers.
- **Anomaly detection**: train AE on normal data; high reconstruction error flags anomalies — standard in industrial inspection and fraud detection.
- **Recommendation**: autoencoder-based collaborative filtering (e.g., Mult-VAE, Liang et al., 2018) treats users' rating vectors as inputs; the bottleneck learns user preferences.
- **Imputation**: denoising AEs fill missing values by treating missingness as corruption.

## Exercises

1. Derive the closed-form KL divergence `KL(N(μ,σ²) || N(0,1))` element-wise and verify it matches the formula used in code.
2. Implement a VAE on MNIST in PyTorch; visualize 2-D latent space colored by digit label and by digit identity.
3. Reproduce posterior collapse: train a VAE with a powerful decoder and observe `L_KL → 0`; then fix it with KL annealing.
4. Implement β-VAE and compare disentanglement (qualitatively via latent traversals) for β = 0.5, 1, 4.
5. Explain why the reparameterization trick is necessary — what breaks if you sample `z` directly from `q`?
6. Research VQ-VAE: explain vector quantization, the commitment loss, and how the codebook is used downstream.

## Further reading

- Kingma & Welling (2014), *Auto-Encoding Variational Bayes* — the original paper.
- Rezende, Mohamed & Wierstra (2014) — independent VAE derivation.
- Higgins et al. (2017), *β-VAE*; Burgess et al. (2018), *Understanding disentangling*.
- van den Oord et al. (2017), *Neural Discrete Representation Learning* (VQ-VAE).
- Kingma & Dhariwal (2018), *VAE* improvements via normalization flows.

## The autoencoder–PCA connection

A linear autoencoder with a `k`-dimensional bottleneck and squared-error loss learns exactly the top-`k` principal components of the data — the encoder weights span the same subspace as PCA. This is provable: the optimal linear AE minimizes `||X - XWWᵀ||_F` subject to `WᵀW = I`, whose solution is the PCA projection. Nonlinear AEs generalize this to curved manifolds — they learn a *nonlinear* analogue of PCA, which is why they outperform linear methods on image data.

This also explains a failure mode: if the decoder is too powerful relative to the bottleneck, the AE can memorize inputs rather than learn structure. The bottleneck dimension `k` is the capacity knob — too large and reconstructions are perfect but latents carry no compression; too small and reconstructions blur.

## Masked and sequence autoencoders

- **Masked autoencoder (MAE, He et al., 2021)**: mask 75% of image patches, reconstruct them from the visible 25% — forces learning of global structure rather than local texture. Became the dominant self-supervised pretraining recipe for vision transformers.
- **Sequence VAE**: encode an entire text sequence into one latent vector, decode autoregressively. Suffers from posterior collapse on long sequences; mitigated by dilated CNN encoders or hierarchical latents.
- **Denoising sequence AE**: corrupt tokens (mask/delete/replace) and reconstruct — analogous to BERT's MLM but with a bottleneck.

## VAE for time series and beyond

- **Latent ODE / VRNN**: recurrent VAE variants where the latent evolves dynamically — used for video prediction and speech.
- **Factorial HMM connection**: a VAE with binary latents and a structured prior approximates a deep generative model of discrete factors — theoretical bridge to classical latent-variable models.
- **Anomaly detection pipelines**: convolutional denoising AEs are standard in manufacturing inspection; reconstruction error localizes defects spatially.

## Latent space geometry

The KL term shapes latent geometry in predictable ways:

- **Without KL**: encoder can place each input anywhere — latent space is a scattered point cloud with holes; interpolation between points crosses meaningless regions.
- **With KL → N(0,I)**: encoder must pack posteriors into a unit Gaussian — latent space becomes dense and continuous; linear interpolation between two latents produces plausible intermediate decodings.
- **Disentanglement**: when the true generative factors are independent, the factorized `N(0,I)` prior encourages each latent dimension to capture one factor — though provable disentanglement requires additional assumptions (Locatello et al., 2019 showed unsupervised disentanglement is impossible without inductive bias).

## Practical VAE diagnostics

| Symptom | Likely cause | Fix |
|---|---|---|
| Blurry reconstructions | Decoder under-capacity or KL too strong | Weaker decoder, β<1, more capacity |
| Latent ignored (collapse) | Decoder too strong | KL annealing, free bits, dropout on decoder |
| Poor samples, good recon | Prior mismatch | More training, better posterior family (flows) |
| Latent holes | Insufficient KL or overfit encoder | More epochs, β-VAE |

## Exercises (continued)

7. Prove that a linear autoencoder with `k`-dim bottleneck and MSE loss recovers PCA — derive the objective and its solution.
8. Implement a denoising autoencoder on MNIST and visualize learned filters — compare to sparse AE filters.
9. Train a VAE and compute the ELBO decomposition on a test batch; identify whether reconstruction or KL dominates.
10. Research Locatello et al. (2019): what does their impossibility result say about unsupervised disentanglement, and what assumptions break it?

## Autoencoders as feature learners

The encoder of a trained autoencoder doubles as a feature extractor:

- **Transfer learning**: encoder trained on large unlabeled data (images, text) provides features for small labeled downstream tasks — the pre-ViT era equivalent of masked autoencoding.
- **Clustering**: latent vectors cluster by semantic similarity — `k-means` on `z` often reveals meaningful groups without labels.
- **Retrieval**: nearest-neighbor search in latent space finds semantically similar items — standard in recommendation and duplicate detection.
- **Visualization**: project `z` to 2-D (t-SNE, UMAP) — class structure emerges if the bottleneck is well-sized.

## The information bottleneck view

Autoencoders instantiate the **information bottleneck** principle: compress `x` into `z` while preserving information about `x`. The bottleneck dimension and regularization control the compression rate — too little and `z` copies `x`; too much and `z` loses task-relevant detail. VAEs make this explicit: the KL term bounds `I(z;x)` (mutual information) while the reconstruction term requires `I(z;x)` be large enough to decode `x`. The optimal `z` is the minimal sufficient statistic of `x`.

## Generative modeling landscape (context)

Autoencoders and VAEs sit in a family of latent-variable generative models:

| Model | Latent | Training | Sample quality | Training stability |
|---|---|---|---|---|
| Vanilla AE | deterministic point | MSE | n/a (no generation) | very stable |
| Denoising AE | deterministic | MSE on clean | n/a | very stable |
| VAE | Gaussian posterior | ELBO | blurry | stable |
| β-VAE | Gaussian | ELBO·β | blurry, disentangled | stable |
| VQ-VAE | discrete codes | VQ + prior | good with prior | stable |
| GAN | implicit | adversarial | sharp | unstable |
| Diffusion | none (iterative) | denoising score | sharp | very stable |

The field's trajectory — AE → VAE → GAN → diffusion — tracks the tradeoff between training stability and sample quality. Modern systems often combine them (VAE tokenizer + diffusion decoder in Stable Diffusion).

## Exercises (continued)

11. Implement `k-means` clustering on VAE latents for MNIST and measure cluster purity vs. digit labels.
12. Compute mutual information `I(z;x)` empirically for a trained VAE and relate it to the KL term.
13. Compare reconstruction quality of a VAE vs. a denoising AE at the same bottleneck size on CIFAR-10.
14. Explain why VAEs produce blurry reconstructions: connect the Gaussian decoder assumption to the conditional mean `E[x|z]`.

## Further reading

- Kingma & Welling (2014), *Auto-Encoding Variational Bayes* — the original VAE paper.
- Rezende, Mohamed & Wierstra (2014), *Stochastic backpropagation and variational inference* — independent VAE derivation.
- Higgins et al. (2017), *β-VAE: Learning basic visual concepts with a constrained variational framework* — disentanglement.
- van den Oord et al. (2017), *Neural Discrete Representation Learning* — VQ-VAE.
- Locatello et al. (2019), *Challenging common assumptions in the unsupervised learning of disentangled representations* — impossibility result.
- He et al. (2021), *Masked autoencoders are scalable vision learners* — MAE and self-supervised pretraining.
