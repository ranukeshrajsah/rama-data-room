---
id: pretraining
title: "Pretraining: Self-Supervised Learning at Scale"
domain: generative_ai
subdomain: training
abstract: "A detailed treatise on pretraining: self-supervised objectives (autoregressive, masked, contrastive), data curation, curriculum, and the role of pretraining in foundation models."
keywords: ["pretraining", "self-supervised learning", "language modeling", "masked language modeling", "data curation", "curriculum learning", "foundation models"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Devlin, J. et al. (2019). BERT: Pre-training of deep bidirectional transformers. NAACL 2019."
  - "Brown, T. et al. (2020). Language models are few-shot learners. NeurIPS 2020."
  - "Radford, A. et al. (2021). Learning transferable visual models from natural language supervision. ICML 2021."
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/06_pretraining.md
document_type: document
last_reviewed: 2026-11-25
---

# Pretraining

## What is pretraining?

**Pretraining** is the first stage of foundation model development: train on massive unlabeled data with self-supervised objective, learning general representations before task-specific fine-tuning.

### Why pretrain?

- **Label scarcity**: unlabeled data is abundant, labeled data is scarce.
- **Transfer learning**: representations learned on one task transfer to others.
- **Foundation**: pretrained model serves as base for many downstream tasks.

## Self-supervised objectives

### Autoregressive language modeling

Predict next token given previous tokens:

```
L = -Σ_t log P(x_t | x_1, ..., x_{t-1})
```

Used by GPT, LLaMA, Claude, Gemini. Decoder-only architecture.

**Strengths**: simple, scalable, good for generation.
**Weaknesses**: can't see future context during pretraining.

### Masked language modeling

Predict masked tokens given bidirectional context:

```
L = -Σ_{i∈masked} log P(x_i | x_{\masked})
```

Used by BERT, RoBERTa. Encoder-only or encoder-decoder architecture.

**Strengths**: bidirectional context, good for understanding.
**Weaknesses**: not directly generative, requires fine-tuning for generation.

### Span corruption (T5)

Corrupt contiguous spans, reconstruct original:

```
"The cat sat on the mat" → "The [X] sat [Y] mat" → reconstruct
```

Used by T5, UL2. Text-to-text framework.

### Contrastive learning

Learn representations by contrasting positive/negative pairs:

- **CLIP**: image-text pairs.
- **SimCLR**: augmented views of images.
- **Sentence-BERT**: sentence pairs.

### Other objectives

- **Denoising**: reconstruct corrupted input.
- **Next sentence prediction**: predict if sentences are consecutive.
- **Permutation language modeling**: XLNet's objective.

## Data curation

### Scale

- **Web text**: Common Crawl, billions of pages.
- **Books**: Project Gutenberg, published books.
- **Code**: GitHub repositories.
- **Papers**: arXiv, scientific literature.
- **Multilingual**: diverse language corpora.

### Quality filtering

- **Deduplication**: remove duplicate documents.
- **Quality scoring**: filter low-quality text (boilerplate, spam).
- **Domain filtering**: remove irrelevant domains.
- **Language identification**: filter by language.

### Data mixtures

Balance different data sources:
- **Web text**: largest source, most diverse.
- **Books**: high-quality, formal language.
- **Code**: structured, technical.
- **Papers**: scientific, technical.

Optimal mixture depends on target tasks.

## Curriculum learning

Present data in order of increasing difficulty:

- **Sequence length**: start with short sequences, increase length.
- **Data quality**: start with high-quality data, add lower-quality.
- **Task complexity**: start with simple tasks, add complex.

**Benefits**: faster convergence, better final performance.

## Training dynamics

### Loss curves

- **Training loss**: should decrease smoothly.
- **Validation loss**: monitor for overfitting.
- **Perplexity**: exponentiated loss, measures prediction uncertainty.

### Emergence during pretraining

Capabilities emerge at scale:
- **In-context learning**: appears at ~10B+ parameters.
- **Chain-of-thought**: appears at ~100B+ parameters.
- **Instruction following**: improves with scale + fine-tuning.

## Pretraining vs. fine-tuning

### Pretraining

- **Objective**: self-supervised (next token, masked token).
- **Data**: massive unlabeled corpus.
- **Goal**: learn general representations.
- **Cost**: millions of GPU hours.

### Fine-tuning

- **Objective**: supervised (instruction-response pairs).
- **Data**: smaller labeled dataset.
- **Goal**: adapt to specific tasks.
- **Cost**: thousands of GPU hours.

## Pretraining for different modalities

### Language

Autoregressive or masked language modeling on text corpus.

### Vision

- **CLIP**: contrastive image-text.
- **MAE**: masked autoencoder.
- **DINO**: self-distillation.

### Multimodal

- **Flamingo**: vision-language few-shot.
- **BLIP-2**: bootstrapped vision-language.
- **ImageBind**: six modalities.

### Audio

- **wav2vec**: contrastive speech pretraining.
- **HuBERT**: masked prediction for speech.

## Efficiency techniques

### Parameter-efficient pretraining

- **Adapters**: small modules inserted into frozen pretrained model.
- **Prefix tuning**: learnable prefix tokens.
- **LoRA**: low-rank adaptation of weight matrices.

### Knowledge distillation

Train smaller model to mimic larger pretrained model.

### Quantization

Reduce precision for faster inference.

## Challenges

### Data quality

Low-quality data can hurt performance — filtering critical.

### Compute cost

Pretraining requires massive compute — only feasible for well-funded labs.

### Evaluation

How to evaluate pretrained representations? Downstream task performance is standard but expensive.

### Bias

Pretraining data contains biases — models learn and amplify them.

## Historical context

- **2013**: Word2Vec — self-supervised word embeddings.
- **2018**: BERT — masked language modeling.
- **2019**: GPT-2 — autoregressive pretraining.
- **2020**: GPT-3 — few-shot learning at scale.
- **2021**: CLIP — vision-language pretraining.
- **2022+**: Foundation models — pretraining standard for all modalities.

## References within the treatise

Devlin et al. (2019); Brown et al. (2020); Radford et al. (2021); Bommasani et al. (2021); Kaplan et al. (2020); Hoffmann et al. (2022).

---

## Formal objectives in depth

### Autoregressive language modeling

The dominant pretraining objective for decoder-only models. For a token sequence `x_1 ... x_T`, minimize:

```
L_AR = -(1/T) Σ_{t=1}^{T} log p_θ(x_t | x_{<t})
```

The model sees only past tokens (causal mask), forcing it to learn forward prediction — which incidentally teaches grammar, facts, and reasoning patterns needed for plausible continuation. Training data is typically packed sequences of fixed length with document-boundary masks.

### Masked language modeling (MLM)

BERT-style: randomly mask ~15% of tokens (80% → `[MASK]`, 10% → random token, 10% unchanged) and predict them bidirectionally:

```
L_MLM = -(1/|M|) Σ_{i∈M} log p_θ(x_i | x_{\M})
```

The 80/10/10 split prevents the model from learning to only attend to `[MASK]` positions; the unchanged tokens force contextual understanding. MLM produces strong bidirectional representations but is not naturally generative — BERT needed a separate generation head or was used only for encoding.

### Span corruption (T5)

Replace contiguous spans (mean length ~3 tokens) with sentinel tokens `<extra_id_0>` etc.; the decoder reconstructs the original spans autoregressively. This unifies all NLP tasks as text-to-text and trains both encoder (understanding) and decoder (generation) simultaneously — the architecture behind T5, UL2, and many instruction models.

### Contrastive objectives (CLIP-style)

For image-text pairs, maximize similarity of matched pairs within a batch:

```
L_contrastive = -log [ exp(s(i,t)/τ) / Σ_j exp(s(i,t_j)/τ) ]
```

This is not a generative objective — it learns a shared embedding space directly. Used for vision-language models, sentence embeddings, and multimodal retrieval.

## Data curation at scale

Pretraining quality is bounded by data quality. The modern pipeline:

1. **Collection**: web crawls (Common Crawl), books, code repositories, scientific papers, licensed datasets.
2. **Deduplication**: exact (hashing) and fuzzy (MinHash/LSH) to remove near-duplicates — repeated content wastes compute and causes memorization.
3. **Quality filtering**: heuristic (language ID, boilerplate removal), model-based (perplexity under a reference LM — remove too-easy and too-hard), classifier-based (quality scores from human-labeled examples).
4. **Safety filtering**: remove CSAM, extreme toxicity, PII where policy requires.
5. **Mixture**: combine domains in proportions tuned on downstream evals — e.g., ~80% web, ~10% code, ~10% books/papers for general LLMs.

### The data wall

High-quality public text is finite. Estimates suggest web text suitable for training may be exhausted within a few years at current consumption rates — driving interest in synthetic data, licensed corpora, and multimodal data (images, video, audio) as new sources.

## Training dynamics and emergence

- **Loss curves**: pretraining loss decreases smoothly as power law; no phase transitions visible in aggregate metrics.
- **Emergent capabilities**: appear discontinuously on downstream benchmarks at scale thresholds — see foundation-models treatise for the emergence debate.
- **Checkpoint analysis**: probing intermediate checkpoints reveals that syntactic competence emerges early, factual knowledge accumulates steadily, and reasoning abilities appear late — suggesting a curriculum-like ordering emerges naturally from next-token prediction.

## Compute budgeting

Given `C ≈ 6ND` for dense models:

- **Model size**: `N` parameters; Chinchilla-optimal ~20 tokens/param.
- **Data**: `D` tokens; more data per param than early models used.
- **Compute**: `C` FLOPs; determines feasible `(N, D)` pairs.
- **Memory**: model weights + optimizer states + activations + gradients — often exceeds single-GPU memory, requiring ZeRO/pipeline parallelism.

## Exercises

1. Derive why MLM uses 80/10/10 masking rather than 100% `[MASK]` — what failure mode does the split prevent?
2. Compute the FLOPs for pretraining a 7B model on 140B tokens; estimate wall-clock on 512 accelerators at 40% MFU.
3. Explain why span corruption might outperform MLM for generation tasks despite MLM's bidirectional advantage.
4. Design a data-mixture ablation: which domains, what proportions, what eval metrics?

## Further reading

Devlin et al. (2019) BERT; Brown et al. (2020) GPT-3; Raffel et al. (2020) T5; Radford et al. (2021) CLIP; Hoffmann et al. (2022) Chinchilla; Penedo et al. (2024) FineWeb; Soldaini et al. (2024) Dolma.

## Curriculum learning and data ordering

While most pretraining shuffles data uniformly, curriculum approaches order examples by difficulty:

- **Length curriculum**: short sequences early, longer later — stabilizes early training.
- **Quality curriculum**: high-quality data first, noisier later — some evidence of faster convergence.
- **Domain curriculum**: general web → specialized domains (code, math, science) — may improve domain-specific capabilities.

Empirical results are mixed: curriculum learning sometimes helps small models or short runs but rarely beats uniform shuffling at frontier scale, where data diversity matters more than order.

## Efficiency techniques for pretraining

- **Mixed precision**: bf16 compute + fp32 master weights — ~2× speedup, minimal quality loss.
- **Gradient checkpointing**: recompute activations during backward — ~30% slowdown but enables larger models/batches.
- **ZeRO / FSDP**: partition optimizer states, gradients, parameters across GPUs — enables models too large for single-device memory.
- **FlashAttention**: IO-aware attention implementation — 2–4× speedup on long sequences by reducing HBM reads/writes.
- **Sequence packing**: concatenate documents to fill fixed-length sequences — eliminates padding waste.

## Pretraining for different modalities

### Language

Covered above: autoregressive or masked objectives on text corpora.

### Vision

- **Masked autoencoders (MAE)**: mask 75% of image patches, reconstruct pixels — learns strong visual features from unlabeled images.
- **Contrastive (CLIP/DINO)**: align image-text pairs or learn view-invariant features — produces transferable representations.
- **Generative (latent diffusion)**: train denoising models in latent space — the basis of modern image generation.

### Multimodal

- **Contrastive alignment**: CLIP-style joint embedding of images and text.
- **Generative fusion**: train on interleaved image-text sequences (Flamingo, LLaVA) — enables few-shot multimodal reasoning.
- **Video**: extend image-text to temporal sequences (e.g., video captioning, temporal contrastive learning).

### Audio/speech

- **Wav2vec 2.0**: masked prediction of quantized audio units — self-supervised speech representation.
- **Whisper**: weakly supervised on 680k hours of labeled audio — multilingual ASR foundation model.

## Challenges and open problems

- **Data quality ceiling**: diminishing returns from more web data; need better filtering or new sources.
- **Compute cost**: frontier runs cost millions of dollars; efficiency research is critical.
- **Evaluation**: how to measure general capability before deployment? Benchmarks saturate quickly.
- **Bias and toxicity**: pretraining data mirrors societal biases; mitigation requires filtering, fine-tuning, or decoding-time interventions.
- **Environmental impact**: energy consumption of large training runs; carbon-aware scheduling and efficient hardware help.

## Exercises (continued)

5. Implement masked LM training in PyTorch on a toy corpus; measure how masking ratio affects learned representations.
6. Compare autoregressive vs. masked objectives on a small dataset for a generation task — which converges faster?
7. Design an experiment testing whether curriculum learning (easy→hard) improves sample efficiency on a reasoning task.

## Closing synthesis

Pretraining is the foundation of modern AI: it converts raw data into general-purpose representations that downstream tasks adapt cheaply. The recipe — scale data, scale model, scale compute, filter aggressively, train with self-supervision — is simple in principle but requires enormous engineering to execute at frontier scale. Understanding pretraining means understanding why foundation models exist at all.

## Appendix A: The Pretraining Loss and Its Interpretation

The canonical objective is next-token cross-entropy:

L(θ) = −(1/T) Σ_{t=1..T} log p_θ(x_t | x_{<t}),   p_θ(x_t|x_{<t}) = softmax(W_o h_t + b)[x_t]

where h_t is the final hidden state at position t and W_o is the (often tied) output projection. Two consequences deserve emphasis:

1. **Perplexity is the exponential of loss**: PPL = exp(L). A model at L = 2.0 nats has perplexity ≈ 7.39, meaning it assigns average probability ~1/7.4 to the true next token — better than uniform over a 50k vocabulary (uniform loss = ln 50000 ≈ 10.8) but far from confident.
2. **Loss is measured in nats, not bits.** Dividing by ln 2 converts to bits-per-character or bits-per-token for compression comparisons.

Worked example: suppose a model reaches L = 1.8 on held-out text. Its perplexity is e^1.8 ≈ 6.05. If a second model halves the loss to 0.9, perplexity drops to e^0.9 ≈ 2.46 — roughly a 2.5× improvement in predictive sharpness, illustrating why small loss reductions at the frontier correspond to large capability gains.

### Masked-LM variant

BERT-style objectives replace a fraction ρ of tokens (typically ρ ≈ 0.15) with [MASK] and predict them bidirectionally:

L_MLM = −(1/|M|) Σ_{t∈M} log p_θ(x_t | x̃),   x̃ = mask(x, M)

Ablation results in Devlin et al. (2019) showed 15% masking outperformed 10% and 20%, and that 80% of masked positions were replaced with [MASK], 10% with random tokens, and 10% left unchanged — the noise injection prevents the model from relying on the mask token's identity.

## Appendix B: Scaling Laws and Compute Budgets

Chinchilla (Hoffmann et al., 2022) established that for a fixed compute budget C ≈ 6 N D (N = parameters, D = training tokens), loss follows a power law and is minimized near D ≈ 20 N tokens — i.e., models should be trained on roughly 20 tokens per parameter. Earlier frontier models were substantially undertrained relative to this ratio. Kaplan et al. (2020) reached similar conclusions with a different functional form; the practical takeaway — compute-optimal allocation balances N and D — is robust across both analyses.

A worked budget example: with C = 1e24 FLOPs (roughly a mid-size cluster run), Chinchilla-optimal allocation gives N ≈ (C/6/20)^{1/2}-ish scaling; in practice teams solve the joint equations L(N,D) = E + A/N^α + B/D^β. For intuition: doubling model size at fixed compute requires halving tokens, which raises the data term; the optimum is where marginal loss reductions per FLOP equalize.

### Learning-rate schedule

Standard recipe: linear warmup over ~1–5% of steps (LR rises 0 → peak), then cosine decay to ~10% of peak over the remaining schedule. Warmup prevents early-layer instability when Adam's second-moment estimates are uninitialized; cosine decay lets the model settle into a sharp minimum. Constant-then-drop schedules (used in some recent runs) are a simpler alternative with similar end performance.

### Data pipeline

- **Deduplication**: exact and fuzzy (MinHash) dedup remove near-duplicate documents; Lee et al. (2021) showed dedup improves perplexity and reduces memorization.
- **Filtering**: heuristic rules (length, boilerplate, language ID) plus learned classifiers (quality, safety). FineWeb (Penedo et al., 2024) and Dolma (Soldaini et al., 2024) document reproducible open pipelines.
- **Decontamination**: n-gram overlap checks remove benchmark test items from training data.
- **Mixtures**: code, math, books, and web data are upsampled relative to their natural frequency; ratios are tuned by small-scale ablations.

## Appendix C: Failure Modes and Diagnostics

- **Loss plateau early**: LR too low, warmup too long, or data ordering bug (e.g., sorted-by-length batches).
- **Gradual loss creep**: data distribution drift across shards; check per-shard loss.
- **Sudden spike + NaN**: bf16 underflow in attention softmax denominators or a corrupted checkpoint; skip-step recovery usually works.
- **Good loss, bad eval**: train/eval mismatch — verify eval uses same tokenizer, chat template absent/present as intended, and no leakage.
- **Memorization vs. generalization**: high train accuracy with slow loss decay on held-out can indicate benchmark contamination rather than learning.

## Appendix D: Further Exercises

8. Given L(N,D) = E + A/N^0.34 + B/D^0.28 (illustrative exponents), compute the compute-optimal N for C = 6ND = 6e23 and estimate D; compare to Chinchilla's D ≈ 20N rule.
9. A corpus has 40% exact duplicates by document hash. Estimate the effective unique-token count and explain how dedup changes the tokens-per-parameter ratio.
10. Plot (conceptually) loss vs. step for warmup lengths of 0, 500, and 5000 steps at batch 512; which is safest and why?
11. Derive why cosine decay to nonzero final LR (rather than zero) is preferred for continued pretraining.

## Further Reading

- Kaplan, J., et al. (2020). Scaling laws for neural language models. *arXiv:2001.08361*.
- Hoffmann, J., et al. (2022). Training compute-optimal large language models. *NeurIPS* (Chinchilla).
- Devlin, J., et al. (2019). BERT: Pre-training of deep bidirectional transformers. *NAACL*.
- Lee, K., et al. (2021). Deduplicating training data makes language models better. *arXiv:2107.06499*.
- Penedo, G., et al. (2024). The FineWeb datasets: Decanting the web for the finest text data. *NeurIPS D&B*.
- Soldaini, L., et al. (2024). Dolma: An open corpus of three trillion tokens. *arXiv:2402.00159*.

## Historical progression

- **2013–2017**: Word embeddings (word2vec, GloVe) — static, task-agnostic.
- **2018**: ELMo, GPT-1 — contextual, small scale.
- **2019**: BERT, GPT-2 — transformer pretraining at scale.
- **2020**: GPT-3 — few-shot learning emerges at 175B params.
- **2021**: CLIP, PaLM, Codex — multimodal, code, scale.
- **2022**: ChatGPT, LLaMA, Chinchilla — instruction tuning + compute-optimal.
- **2023+**: GPT-4, Claude, Gemini, open-weight wave — multimodal, reasoning, agents.

Each step was less a new architecture than a new recipe applied to the same transformer substrate — bigger data, bigger compute, better objectives, sharper post-training.

## Pretraining objectives compared

| Objective | Architecture | Direction | Generation? | Best for |
|---|---|---|---|---|
| Autoregressive LM | Decoder-only | Left-to-right | Yes | LLMs, code, dialogue |
| Masked LM | Encoder-only | Bidirectional | No (needs head) | Understanding, classification |
| Span corruption | Encoder-decoder | Bidirectional → autoregressive | Yes | T5-style seq2seq |
| Contrastive | Dual encoder | Joint embedding | No | Retrieval, CLIP |
| Diffusion | U-Net/Transformer | Iterative denoising | Yes | Images, audio |

The choice of objective determines the model's native capabilities: autoregressive models are natural generators; masked models are natural encoders; contrastive models are natural retrievers.

## Data curation pipeline in detail

Modern pretraining corpora (FineWeb, Dolma, RedPajama) apply multi-stage filtering:

1. **Collection**: Common Crawl, books, code (GitHub, StackOverflow), papers (arXiv), licensed datasets.
2. **Language ID**: fastText classifier to identify and filter by language.
3. **Boilerplate removal**: strip navigation, ads, cookie banners, footer text.
4. **Quality filtering**: heuristic (length, punctuation density) + model-based (perplexity under reference LM).
5. **Deduplication**: exact (hashing) + fuzzy (MinHash/LSH) — near-duplicates waste compute and cause memorization.
6. **Safety filtering**: remove CSAM, extreme toxicity, PII where policy requires.
7. **Mixture**: combine domains in proportions tuned on downstream evals.

### Quality metrics

- **Perplexity filtering**: remove documents too easy (boilerplate, template text) or too hard (garbage, non-linguistic) under a reference LM.
- **Classifier-based**: train on human-labeled quality examples (e.g., FineWeb-Edu uses educational quality scores).
- **Deduplication impact**: removing 30–50% of web data via dedup improves downstream performance while reducing compute.

## Training dynamics: what to expect

- **Loss curves**: smooth power-law decrease; no phase transitions in aggregate metrics.
- **Emergent capabilities**: appear discontinuously on downstream benchmarks at scale thresholds — see foundation-models treatise.
- **Checkpoint analysis**: syntactic competence emerges early (~10% of training), factual knowledge accumulates steadily, reasoning abilities appear late (~80%+).
- **Loss spikes**: occasional instability from bad data batches or LR too high; usually recoverable with gradient clipping.

## Compute budgeting formula

For dense transformer:

```
C ≈ 6 · N · D   (FLOPs)
```

where `N` = parameters, `D` = tokens. Chinchilla-optimal: `D ≈ 20 · N` tokens.

For MoE: replace `N` with **activated** parameters per token; total parameters can be much larger.

### Example: 7B model

- `N = 7e9`, `D = 140e9` (20 tok/param)
- `C = 6 × 7e9 × 140e9 ≈ 5.9e21` FLOPs
- On 512 H100s at 40% MFU (~200 TFLOP/s effective each): `5.9e21 / (512 × 200e12 × 0.4) ≈ 1.4e5 s ≈ 40 hours`

## Pretraining vs. fine-tuning

| Aspect | Pretraining | Fine-tuning |
|---|---|---|
| Objective | Next-token prediction | Task-specific (SFT, RLHF) |
| Data | Massive unlabeled corpus | Small labeled dataset |
| Compute | Millions of GPU-hours | Thousands of GPU-hours |
| Output | Base model | Specialized model |
| Cost | $10M–$100M+ | $10K–$1M |

Pretraining creates the foundation; fine-tuning adapts it. The ratio of pretraining to fine-tuning compute is typically 100:1 or higher.

## Exercises (final set)

8. Implement masked LM training on a toy corpus; measure how masking ratio (15% vs. 30%) affects learned representations.
9. Compare autoregressive vs. span corruption on a small seq2seq task: which converges faster, which generalizes better?
10. Design a data-mixture ablation for a code-generation model: which domains, what proportions, what eval metrics?
11. Given a 30-day training budget on 1024 GPUs, compute the maximum model size at Chinchilla-optimal ratio.
