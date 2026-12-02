---
id: foundation-models
title: "Foundation Models: Pretraining, Scaling, and the Rise of General-Purpose AI"
domain: generative_ai
subdomain: foundation_models
abstract: "A treatise on foundation models: the pretraining paradigm, scaling laws, emergent capabilities, model families (LLMs, vision, multimodal), and the societal implications of general-purpose pretrained models."
keywords: ["foundation models", "pretraining", "scaling laws", "large language models", "emergent capabilities", "general-purpose AI"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Bommasani, R. et al. (2021). On the opportunities and risks of foundation models. arXiv:2108.07258."
  - "Kaplan, J. et al. (2020). Scaling laws for neural language models. arXiv:2001.08361."
  - "Hoffmann, J. et al. (2022). Training compute-optimal large language models. NeurIPS 2022."
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/01_foundation_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Foundation Models



## What are foundation models?

**Foundation models** (Bommasani et al., 2021) are large-scale models pretrained on broad data that can be adapted to many downstream tasks. Unlike task-specific models, foundation models learn general representations from massive unlabeled data, then adapt via fine-tuning, prompting, or retrieval.

### Key properties

- **Pretrained**: trained on massive unlabeled data (text, images, code).
- **General-purpose**: adaptable to diverse tasks without retraining.
- **Emergent capabilities**: abilities that appear at scale, not present in smaller models.
- **Foundation for adaptation**: serve as base for fine-tuning, prompting, retrieval.

## The pretraining paradigm

### Self-supervised pretraining

Foundation models learn from data itself — no human labels needed:

- **Language models**: predict next token (autoregressive) or masked tokens.
- **Vision models**: contrastive learning (CLIP), masked autoencoders (MAE).
- **Multimodal models**: contrast image-text pairs, generate captions.

### Why it works

- **Scale**: massive data provides rich learning signal.
- **Transfer**: representations learned on one task transfer to others.
- **Emergence**: capabilities appear at scale without explicit training.

## Scaling laws

### Kaplan et al. (2020)

Performance improves predictably with scale:

```
L(N) = (N_c/N)^α_N    where N = model size, N_c = compute
L(D) = (D_c/D)^α_D    where D = dataset size
L(C) = (C_c/C)^α_C    where C = compute
```

**Key insight**: loss decreases as power law in model size, data size, compute.

### Chinchilla (Hoffmann et al., 2022)

Optimal compute allocation: model size and data size should scale equally. Previous models undertrained (too many parameters, too little data).

**Implication**: for fixed compute, balance model size and training data.

### Beyond scaling

- **Data quality**: high-quality data more valuable than quantity.
- **Data diversity**: diverse domains improve generalization.
- **Architecture**: better architectures learn more efficiently.
- **Training methods**: better optimization, regularization.

## Emergent capabilities

Abilities that appear at scale, not predictable from smaller models:

### In-context learning

LLMs learn from examples in prompt without weight updates:

```
Prompt: "Translate English to French: cat → chat, dog → chien, bird →"
Output: "oiseau"
```

No fine-tuning needed — model learns task from context.

### Few-shot learning

Perform well with very few examples:

```
Prompt: "Classify sentiment: great movie → positive, terrible film → negative, amazing acting →"
Output: "positive"
```

### Chain-of-thought reasoning

Generate step-by-step reasoning:

```
Prompt: "If John has 5 apples and gives 2 to Mary, how many does he have?"
Output: "John starts with 5 apples. He gives away 2 apples. 5 - 2 = 3. John has 3 apples."
```

### Instruction following

Follow natural language instructions without task-specific training.

### Emergence debate

Are emergent capabilities truly emergent or artifacts of evaluation?
- **Wei et al. (2022)**: emergence is real, appears at scale.
- **Schaeffer et al. (2023)**: emergence is metric artifact — smooth improvement appears discontinuous due to nonlinear metrics.

## Foundation model families

### Large language models (LLMs)

- **GPT series** (OpenAI): GPT-3, GPT-4, GPT-4o.
- **Claude** (Anthropic): Claude 3, Claude 3.5.
- **Gemini** (Google): Gemini 1.5, Gemini 2.0.
- **LLaMA** (Meta): open-weight models.
- **Qwen** (Alibaba): open-weight models.
- **Mistral** (Mistral AI): efficient open models.

### Vision models

- **CLIP**: contrastive vision-language.
- **DINO**: self-supervised vision.
- **SAM**: segment anything model.
- **Vision transformers**: ViT, Swin.

### Multimodal models

- **Flamingo**: vision-language few-shot learning.
- **BLIP-2**: bootstrapped vision-language.
- **GPT-4V**: vision-capable language model.
- **Gemini**: natively multimodal.

### Specialized models

- **Code models**: Codex, StarCoder, CodeLlama.
- **Scientific models**: AlphaFold for protein folding.
- **Audio models**: Whisper for speech recognition.

## Adaptation methods

### Prompting

No weight updates — provide instructions/examples in prompt:
- **Zero-shot**: task description only.
- **Few-shot**: examples in prompt.
- **Chain-of-thought**: step-by-step reasoning prompt.

### Fine-tuning

Update model weights on task-specific data:
- **Full fine-tuning**: update all parameters.
- **Parameter-efficient**: LoRA, adapters, prefix tuning — update small subset.

### Retrieval-augmented generation (RAG)

Retrieve relevant documents, condition generation on retrieved content. See companion RAG treatise.

### Tool use

Models call external tools (search, code execution, APIs). See companion agentic systems treatise.

## Societal implications

### Benefits

- **Democratization**: powerful AI accessible to everyone.
- **Productivity**: automate tasks, augment human capabilities.
- **Research**: accelerate scientific discovery.
- **Education**: personalized tutoring, accessible knowledge.

### Risks

- **Misinformation**: generate convincing false content.
- **Bias**: amplify societal biases in training data.
- **Job displacement**: automate knowledge work.
- **Concentration of power**: few companies control foundation models.
- **Safety**: misuse for harmful purposes.

### Governance

- **Regulation**: EU AI Act, proposed US frameworks.
- **Safety research**: alignment, robustness, interpretability.
- **Open vs. closed**: open-weight models enable research but risk misuse.

## Open challenges

### Reliability

Foundation models hallucinate, make errors, lack consistent reasoning. Improving reliability is active research.

### Alignment

Ensuring models behave as intended, aligned with human values. See companion alignment treatise.

### Efficiency

Foundation models are expensive to train and serve. Efficient architectures, quantization, distillation needed.

### Evaluation

How to evaluate general capabilities? Benchmarks saturate, new evals needed.

### Long-term

Will scaling continue? Data, compute, energy constraints may limit progress.

## References within the treatise

Bommasani et al. (2021); Kaplan et al. (2020); Hoffmann et al. (2022); Wei et al. (2022) emergent abilities; Schaeffer et al. (2023) emergence critique; Brown et al. (2020) GPT-3; Chowdhery et al. (2022) PaLM.

---

## Formal framework

### The foundation model interface

A foundation model can be formalized as a pair `(Φ, T)` where `Φ` is a pretrained parameter vector (or a generative process over it) and `T` is a set of adaptation operators. Given a task specification `τ` (data, objective, or prompt), an adaptation operator produces a specialized model `Φ_τ = A(Φ, τ)`. The key requirement distinguishing foundation models from ordinary pretrained networks is **breadth**: the same `Φ` must support many different `τ` without retraining from scratch. This is what makes them "foundational" — downstream systems compose them rather than replace them.

The interface has three observable surfaces:

1. **Zero-shot prompting**: `τ` is entirely expressed in the input context; `A` is the identity.
2. **Few-shot in-context learning**: `τ` includes demonstrations inside the context window.
3. **Weight-space adaptation**: `τ` modifies parameters via fine-tuning, LoRA, adapters, or distillation.

### Homogenization and concentration

Bommasani et al. argued that foundation models create **homogenization effects**: because many downstream applications build on the same base model, errors, biases, and capabilities are inherited and amplified across the ecosystem. The same argument produces **concentration effects**: the compute and data required for frontier pretraining concentrates capability in a small number of organizations. These are not incidental engineering facts but structural properties of the paradigm, and they motivate much of the governance discussion in the literature.

## Scaling laws in detail

### The Kaplan power laws

Kaplan et al. (2020) fit validation loss `L` as a function of three axes:

```
L(N)      = (N_c / N)^α_N        α_N ≈ 0.076
L(D)      = (D_c / D)^α_D        α_D ≈ 0.095
L(C)      = (C_c / C)^α_C        α_C ≈ 0.050
L(N,D)    = E + A/N^α + B/D^β    (joint fit)
```

Two practical consequences follow. First, **compute is the binding constraint**: for a fixed training budget, the achievable loss is set by `C`, and the optimal split between `N` and `D` is roughly `N ∝ C^0.5` and `D ∝ C^0.5` in their analysis — but they found earlier LLMs were **over-parameterized** relative to data, i.e., models had more parameters than their token counts justified.

Second, loss is **not** a direct proxy for downstream capability. A 10% reduction in cross-entropy loss can correspond to large or small capability gains depending on the regime, which is why later work (Hoffmann et al.; Hoffmann's "compute-optimal" framing) rebalanced the exponents.

### Chinchilla and compute-optimal training

Hoffmann et al. (2022) trained models from 70M to 16B parameters on varying token counts and found that for a fixed compute budget `C ≈ 6ND` (the approximation `C = 6 · N · D` counts multiply-accumulate FLOPs for forward+backward), the loss-minimizing allocation satisfies approximately:

```
N_opt ∝ C^(1/2),   D_opt ∝ C^(1/2)
```

with the empirical ratio near **20 tokens per parameter** — dramatically more data per parameter than GPT-3's ~20 tokens/parameter... rather, GPT-3 used roughly 300B tokens for 175B parameters (~1.7 tokens/parameter equivalent in the Kaplan sense, or ~20 in Chinchilla terms depending on counting convention; the Chinchilla point stands that prior models were data-starved). A 70B model trained compute-optimally needs on the order of 1.4 trillion tokens. This single result reshaped industry practice: later frontier runs report token budgets in the trillions rather than hundreds of billions.

### Beyond pure scaling

- **Data quality**: repeated tokens have diminishing value ("epoch effects"); deduplication and quality filtering change the effective `D` substantially.
- **Data mixture**: domain proportions act like a second hyperparameter axis orthogonal to `N` and `D`.
- **Architecture efficiency**: attention variants, normalization placement, and MoE routing can shift the loss curves down at fixed `C`.
- **MoE scaling**: mixture-of-experts decouples total parameters from per-token compute, changing the `C ≈ 6ND` accounting since only activated parameters contribute to forward FLOPs.

## The emergence debate formalized

Wei et al. (2022) defined an emergent ability as one that is **absent below a scale threshold and present above it**, with sharp transitions on benchmarks. Schaeffer et al. (2023) countered that many such transitions are artifacts of **nonlinear evaluation metrics**: if underlying accuracy improves smoothly but the metric is, say, exact-match or a thresholded score, the plotted curve looks discontinuous. The resolution matters practically: if emergence is real, capability forecasting is unreliable and one should train to the largest feasible scale; if it is an artifact, smooth extrapolation of smaller models is informative.

A careful reading of the evidence suggests both are true for different abilities: some skills (e.g., multi-digit arithmetic reliability) track smoothly with loss, while others (in-context learning of entirely new task formats) show threshold-like behavior consistent with a phase transition in the learned algorithm. The honest engineering position is to treat emergence as **task-dependent** rather than universal.

## Adaptation methods compared

| Method | Weight updates | Data needed | Compute cost | Best for |
|---|---|---|---|---|
| Zero-shot prompting | None | None | ~0 | Quick tasks, strong base models |
| Few-shot prompting | None | K examples in context | Context tokens × K | Format-sensitive tasks |
| RAG | None (or light) | Corpus + retriever | Retrieval + longer context | Knowledge freshness, citations |
| Full fine-tuning | All params | 10K–1M examples | High (≈ pretraining-scale compute for large data) | Domain shift, style |
| LoRA / PEFT | ~0.1–1% params | 1K–100K examples | Low | Most adaptation scenarios |
| Distillation | Student params | Teacher outputs | Medium | Deployment-size reduction |

## Worked example: estimating a pretraining budget

Suppose a team wants to train a dense decoder-only model. Using `C ≈ 6ND`:

- Target: 7B parameters, compute-optimal ~20 tokens/parameter → `D ≈ 140B` tokens.
- `C ≈ 6 × 7×10^9 × 140×10^9 ≈ 5.9×10^21` FLOPs.
- At an effective throughput of ~40% MFU on 1,024 accelerators delivering ~300 TFLOP/s each (bf16 dense peak ~989 TFLOP/s per H100-class part is optimistic; use measured sustained numbers), wall-clock time is on the order of months. This is why frontier runs are multi-month, multi-thousand-accelerator projects and why budget forecasting uses FLOP-counting spreadsheets before any code is written.

The exercise also reveals the MoE caveat: for an MoE model, `N` in `C ≈ 6ND` should be **activated** parameters per token, while memory and optimizer state scale with total parameters — a distinction that makes MoE attractive for serving but changes the compute-optimal analysis.

## Exercises

1. Derive the `C ≈ 6ND` approximation from the cost of forward and backward passes through a dense transformer, stating assumptions.
2. Given Kaplan's fitted exponents, estimate how much validation loss improves when model size doubles at fixed data — then explain why Chinchilla disagreed with the implied allocation.
3. Design an experiment to test whether a specific capability (e.g., 4-digit multiplication) is emergent or a metric artifact. What would falsify each hypothesis?
4. Compare the homogenization and concentration effects: give one concrete scenario where each harms a different stakeholder class.

## Further reading

Bommasani et al., *On the Opportunities and Risks of Foundation Models* (2021); Kaplan et al., *Scaling Laws for Neural Language Models* (2020); Hoffmann et al., *Training Compute-Optimal Large Language Models* (2022); Wei et al., *Emergent Abilities of Large Language Models* (2022); Schaeffer et al., *Are Emergent Abilities a Mirage?* (2023).

## Model families in depth

### The decoder-only dominance

The decisive architectural convergence of the 2020s is that **decoder-only transformers** won the generative-AI market. The reasons are practical rather than theoretical: causal masking lets the same model serve as a next-token predictor during pretraining and as a controllable generator at inference; KV-cache reuse makes autoregressive decoding efficient; and the objective is simple enough that scaling experiments transfer cleanly across labs. Encoder-decoder models (T5, BART) remain competitive for sequence-to-sequence tasks but lost the general-purpose race because their bidirectional encoder does not naturally support open-ended generation without an added decoder stage.

### Representative model cards

| Family | Maker | Open weights? | Notable traits |
|---|---|---|---|
| GPT series | OpenAI | No (API only) | Frontier capability, broad multimodality |
| Claude | Anthropic | No | Constitutional AI, long-context strength |
| Gemini | Google | Partial (Gemma open line) | Native multimodality, huge context |
| LLaMA | Meta | Yes | De-facto open research base |
| Qwen | Alibaba | Yes | Strong multilingual + code variants |
| Mistral | Mistral AI | Yes (most) | Efficient small models, MoE (Mixtral) |
| DeepSeek | DeepSeek | Yes | Reasoning-focused, MoE efficiency |

### Vision and multimodal foundations

Vision foundation models followed a parallel trajectory: CLIP-style contrastive pretraining aligned image and text embeddings on web-scale pairs; masked autoencoders (MAE) learned visual representations from unlabeled images; and later systems fused both into unified multimodal models. The important conceptual point is that **the same foundation-model logic applies across modalities** — pretrain broadly and cheaply, adapt narrowly and cheaply.

## Case study: the lifecycle of a foundation model release

A typical frontier release proceeds through identifiable phases:

1. **Pretraining**: months of training on curated web, code, and licensed data; produces a base model that is a competent text predictor but a poor assistant.
2. **SFT**: thousands of human-written or model-generated instruction examples teach the chat format and basic helpfulness.
3. **Preference optimization**: RLHF or DPO aligns outputs with human judgments, adding refusal behavior and style.
4. **Evaluation and red-teaming**: automated benchmarks plus adversarial testing surface failures before release.
5. **Deployment infrastructure**: quantization, KV-cache management, routing, and safety classifiers wrap the raw model.
6. **Post-release iteration**: user feedback, eval regressions, and capability gaps drive the next version.

Each phase is a distinct engineering discipline, which is why "the model" is really a pipeline of artifacts, not a single file.

## Failure modes as a systems problem

Foundation-model failures are rarely single-cause. A bad answer can trace to: (a) absent or stale knowledge in pretraining data; (b) tokenizer artifacts distorting the input; (c) attention failures on long contexts; (d) reward-model exploitation during preference optimization; (e) decoding choices (temperature, top-p) amplifying low-probability tokens; or (f) prompt ambiguity. Debugging therefore requires instrumentation at every stage — logprobs, retrieved context, sampling parameters, and the system prompt — not just inspection of the final text.

## Open problems worth tracking

- **Continuous learning**: updating knowledge without full retraining or catastrophic forgetting.
- **Verifiable reasoning**: models that check their own work, or external verifiers for math/code.
- **Efficient long context**: sub-quadratic attention alternatives that hold quality at million-token scale.
- **Data provenance**: licensing, consent, and copyright for training corpora.
- **Evaluation science**: benchmarks that resist saturation and gaming.
- **Interpretability**: mechanistic understanding sufficient to predict or audit behavior.

## Exercises (continued)

5. Sketch the Pareto frontier of model size vs. data size at fixed compute for two different token-to-parameter ratios, and explain which point Chinchilla would call optimal.
6. Argue for or against the claim that open-weight releases accelerate overall capability progress; cite one benefit and one risk.
7. Given a deployment budget, decide between a larger quantized model and a smaller full-precision model; list the factors that determine the answer.

## Glossary of terms used above

- **Homogenization**: downstream diversity collapses because many products share one base model's biases and blind spots.
- **Compute-optimal**: the allocation of parameters and tokens that minimizes loss for a fixed training FLOP budget.
- **Epoch effect**: repeating the same token more than once yields sublinear learning value; deduplicated unique tokens matter more than raw counts.
- **KV cache**: the stored key/value tensors from prior tokens that let autoregressive decoding avoid recomputation; its memory footprint is a primary serving bottleneck.
- **Reward hacking**: the policy exploiting imperfections in the learned reward model rather than genuinely improving helpfulness.

## Closing synthesis

Foundation models matter less as a single technology than as a **paradigm**: pretrain once at scale, adapt cheaply many times. Every subsequent treatise in this section — tokenization, training, preference optimization, retrieval, agents — is a chapter in making that paradigm reliable, efficient, and governable. The open question for the next decade is whether the paradigm's economics (data, compute, energy) sustain the scaling trajectory that produced it, or whether efficiency, multimodality, and algorithmic innovation must carry the field forward. For students, the durable takeaway is methodological: foundation models reward systems thinking — data curation, compute budgeting, and evaluation design matter as much as architecture.
