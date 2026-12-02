---
id: large-language-models
title: "Large Language Models: Architecture, Training, and Capabilities"
domain: generative_ai
subdomain: foundation_models
abstract: "A comprehensive treatise on large language models: transformer architecture, pretraining objectives, scaling, emergent capabilities, and the GPT/BERT/Claude/Gemini model families."
keywords: ["LLM", "large language model", "transformer", "GPT", "BERT", "pretraining", "language modeling", "natural language processing"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Vaswani, A. et al. (2017). Attention is all you need. NeurIPS 2017."
  - "Devlin, J. et al. (2019). BERT: Pre-training of deep bidirectional transformers. NAACL 2019."
  - "Brown, T. et al. (2020). Language models are few-shot learners. NeurIPS 2020."
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/02_large_language_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Large Language Models

## What are LLMs?

**Large language models (LLMs)** are neural networks trained on massive text corpora to predict tokens, enabling them to generate, understand, and manipulate natural language. Key characteristics:

- **Scale**: billions to trillions of parameters.
- **Transformer architecture**: attention-based, parallelizable.
- **Pretraining**: self-supervised on unlabeled text.
- **Emergent capabilities**: abilities appearing at scale.

## Architecture: transformer

LLMs are based on transformer architecture (Vaswani et al., 2017):

### Core components

- **Token embeddings**: convert tokens to vectors.
- **Positional encodings**: encode token positions.
- **Multi-head self-attention**: attend to all positions.
- **Feed-forward networks**: process attended representations.
- **Layer normalization**: stabilize training.
- **Residual connections**: enable deep networks.

### Decoder-only vs. encoder-decoder

- **Decoder-only** (GPT, LLaMA): autoregressive, generate left-to-right. Dominant for generation.
- **Encoder-decoder** (T5, BART): bidirectional encoding, seq2seq. Good for translation/summarization.
- **Encoder-only** (BERT): bidirectional, masked language modeling. Good for understanding/classification.

## Pretraining objectives

### Autoregressive language modeling

Predict next token given previous tokens:

```
L = -Σ_t log P(x_t | x_1, ..., x_{t-1})
```

Used by GPT, LLaMA, Claude, Gemini.

### Masked language modeling

Predict masked tokens given context (bidirectional):

```
L = -Σ_{i∈masked} log P(x_i | x_{\masked})
```

Used by BERT, RoBERTa.

### Other objectives

- **Span corruption** (T5): corrupt spans, reconstruct.
- **Sentence order prediction** (BERT): predict if sentences are in order.
- **Contrastive learning** (SimCSE): learn sentence embeddings.

## Scaling laws

### Kaplan et al. (2020)

Loss decreases as power law in:
- Model size (parameters).
- Dataset size (tokens).
- Compute (FLOPs).

### Chinchilla (Hoffmann et al., 2022)

Optimal: model size and data size should scale equally. Previous models undertrained.

### Practical implications

- Bigger models need proportionally more data.
- Compute-optimal training balances model/data.
- Diminishing returns at extreme scale.

## Model families

### OpenAI GPT series

- **GPT-1** (2018): 117M parameters, transformer decoder.
- **GPT-2** (2019): 1.5B parameters, zero-shot learning.
- **GPT-3** (2020): 175B parameters, few-shot learning.
- **GPT-4** (2023): multimodal, improved reasoning.
- **GPT-4o** (2024): optimized for speed, multimodal.

### Google

- **BERT** (2018): bidirectional encoder, masked LM.
- **T5** (2019): text-to-text framework.
- **PaLM** (2022): 540B parameters, few-shot learning.
- **Gemini** (2023): natively multimodal, long context.

### Anthropic

- **Claude** (2023): Constitutional AI, helpful/harmless.
- **Claude 3** (2024): improved reasoning, longer context.
- **Claude 3.5 Sonnet** (2024): coding, computer use.

### Meta

- **LLaMA** (2023): open-weight models, efficient.
- **LLaMA 2** (2023): improved, commercial use allowed.
- **LLaMA 3** (2024): 8B-70B parameters, competitive.

### Others

- **Mistral** (2023): efficient open models.
- **Qwen** (Alibaba): open-weight models.
- **DeepSeek** (2024): efficient reasoning models.

## Capabilities

### Language understanding

- Sentiment analysis, topic classification, named entity recognition.
- Question answering, reading comprehension.
- Summarization, translation.

### Language generation

- Text completion, creative writing.
- Code generation, debugging.
- Dialogue, conversation.

### Reasoning

- Mathematical reasoning (with chain-of-thought).
- Logical reasoning, common sense.
- Multi-step problem solving.

### Emergent capabilities

- **In-context learning**: learn from examples in prompt.
- **Few-shot learning**: perform with minimal examples.
- **Instruction following**: follow natural language instructions.
- **Chain-of-thought**: step-by-step reasoning.

## Limitations

### Hallucination

Generate plausible but false information — see companion hallucination treatise.

### Reasoning errors

Make logical errors, especially on complex multi-step problems.

### Knowledge cutoff

Training data has cutoff date — unaware of recent events.

### Bias

Reflect biases in training data — see companion bias/safety treatise.

### Context window

Limited context length — can't process very long documents.

## Training pipeline

### Pretraining

Self-supervised on massive text corpus (trillions of tokens).

### Supervised fine-tuning (SFT)

Fine-tune on instruction-response pairs to improve instruction following.

### RLHF / preference optimization

Align with human preferences via reinforcement learning or direct preference optimization. See companion treatises.

### Evaluation

Benchmark performance on tasks (MMLU, HumanEval, GSM8K, etc.). See companion evaluation treatise.

## Efficiency

### Model size vs. performance

Smaller models can match larger on specific tasks with fine-tuning.

### Quantization

Reduce precision (16-bit → 8-bit → 4-bit) for faster inference, less memory.

### Distillation

Train smaller model to mimic larger model's behavior.

### Sparse models

Mixture of experts (MoE): activate subset of parameters per token — efficient scaling.

## References within the treatise

Vaswani et al. (2017); Devlin et al. (2019) BERT; Brown et al. (2020) GPT-3; Chowdhery et al. (2022) PaLM; Touvron et al. (2023) LLaMA; OpenAI GPT-4 technical report; Anthropic Claude documentation.

---

## Formal definition

A **large language model** is a parametric conditional distribution `p_θ(y | x)` over token sequences, where `θ` has on the order of `10^8`–`10^{12}` parameters, trained by minimizing the average negative log-likelihood of a large text corpus. The defining scale threshold is fuzzy — "large" historically meant "large enough that few-shot in-context learning appears" — but operationally it distinguishes models whose capabilities are predicted by scaling laws from small task-specific networks.

### The autoregressive factorization

Any sequence probability factorizes as:

```
p_θ(x_1 ... x_T) = Π_{t=1}^{T} p_θ(x_t | x_1 ... x_{t-1})
```

For decoder-only LLMs, each conditional is a softmax over the vocabulary:

```
p_θ(x_t | prefix) = softmax(W_E · h_t + b)[x_t]
```

where `h_t` is the hidden state at position `t` produced by the transformer stack, and `W_E` is often tied to the input embedding matrix (weight tying reduces parameters and improves small-vocabulary efficiency). Training minimizes:

```
L(θ) = -(1/T) Σ_t log p_θ(x_t | x_<t)
```

Perplexity is `exp(L)` — the effective branching factor of the model's predictions. A perplexity of 10 means the model is, on average, as uncertain as if choosing uniformly among 10 options at each step.

### Why next-token prediction generalizes

The next-token objective is remarkable because it forces the model to implicitly model grammar, facts, reasoning patterns, and discourse structure — anything needed to predict plausible continuations. It is also **self-supervised**: every token in the corpus provides a training signal, yielding trillions of examples from unlabeled text. This is the deepest reason LLMs scale: the data is essentially free compared to human annotation.

## Transformer anatomy for LLMs

A decoder-only block contains, in order:

1. **Causal multi-head self-attention**: each position attends only to itself and earlier positions (the causal mask sets future logits to `-∞`). With `H` heads of dimension `d_k = d_model/H`, attention output is:

   `Attention(Q,K,V) = softmax(QK^T / √d_k + M) V`

   where `M` is the causal mask.

2. **Feed-forward network**: typically a two-layer MLP with expansion factor ~4–8× `d_model`, using SwiGLU or GELU activations in modern models.

3. **Residual connections + RMSNorm/LayerNorm** around both sublayers.

Modern variants differ mainly in normalization placement (pre-norm is standard), positional encoding (RoPE rotary embeddings dominate), and attention efficiency (grouped-query attention, sliding-window attention, linear approximations).

### Parameter accounting example

For a rough transformer size estimate: embedding parameters ≈ `V × d_model`; each layer contributes ≈ `12 × d_model²` for attention+MLP (attention `4d²`, MLP `8d²` for 4× expansion, plus norms). A 7B model with `d_model = 4096`, ~32 layers, vocabulary ~32k: embeddings ≈ 130M; per-layer ≈ 12 × 16.8M ≈ 200M; total ≈ 6.5B — right order of magnitude. This accounting is how labs sanity-check config files before training.

## Training pipeline in depth

### Stage 1 — pretraining

Objective: minimize next-token loss on a filtered web corpus (order `10^{12}`–`10^{13}` tokens for frontier models). Practical details:

- **Sequence packing**: documents concatenated into fixed-length sequences (e.g., 4096–8192 tokens) to avoid padding waste; document boundaries masked so attention does not leak across unrelated texts.
- **Learning rate**: warmup over ~1–2% of steps, then cosine or WSD decay to ~10% of peak. Peak LR scales roughly with batch size and inversely with model width.
- **Batch size**: large-batch training (millions of tokens per step) with gradient accumulation across data-parallel ranks.
- **Monitoring**: train/val loss curves, gradient norm spikes (clipped at ~1.0), and downstream probe evaluations at checkpoints.

### Stage 2 — supervised fine-tuning (SFT)

The base model is an excellent text completer but a poor assistant. SFT teaches the **chat format**: system prompt, user turn, assistant turn, with loss computed only on assistant tokens. Typical SFT corpora range from tens of thousands to millions of instruction examples. See the SFT treatise for details.

### Stage 3 — preference alignment

RLHF/DPO/constitutional methods align the SFT model with human preferences. See the preference-optimization and RLHF treatises.

### Stage 4 — evaluation and release

Automated benchmarks (knowledge: MMLU; reasoning: GSM8K, MATH; code: HumanEval/MBPP; instruction following: IFEval), plus human evals and red-teaming, gate release.

## Capabilities: what "emergent" looks like concretely

- **In-context learning**: GPT-3 showed that a frozen 175B model could perform tasks it was never fine-tuned on, given a few demonstrations in the prompt. Mechanistically, attention heads appear to implement something like gradient descent or nearest-neighbor retrieval over the prompt — an active research area.
- **Instruction following**: after SFT on diverse instructions, models generalize to unseen phrasings and novel task combinations.
- **Chain-of-thought**: prompting "think step by step" elicits intermediate reasoning tokens that improve accuracy on arithmetic and logic benchmarks by orders of magnitude — though the "reasoning" is often post-hoc rationalization rather than verified deduction.
- **Multilingual transfer**: training on English-heavy corpora still yields usable performance in dozens of languages, with quality roughly tracking corpus share.

## Limitations, precisely stated

1. **Hallucination**: the model samples plausible continuations, not verified facts. There is no internal truth-checking; confidence is not calibrated to correctness.
2. **Reasoning fragility**: multi-step arithmetic and logic degrade with problem depth; errors compound because each step conditions on possibly-wrong predecessors.
3. **Context window**: attention is quadratic in naive form; long contexts dilute attention ("lost in the middle" effects) even when technically supported.
4. **Knowledge cutoff**: parametric knowledge freezes at training time; anything newer requires retrieval or fine-tuning.
5. **Bias and toxicity**: training data mirrors society's biases; alignment reduces but does not eliminate them.
6. **Adversarial vulnerability**: prompt injection, jailbreaks, and carefully crafted inputs can override intended behavior.

## Model comparison table

| Model family | Architecture | Params (flagship) | Context | Access |
|---|---|---|---|---|
| GPT-4o | Decoder-only | Undisclosed (~trillions rumored) | ~128k | API |
| Claude 3.5 | Decoder-only | Undisclosed | ~200k | API |
| Gemini 1.5/2 | Decoder-only, MoE | Undisclosed | 1M+ | API |
| LLaMA 3 | Decoder-only | 70B (405B announced) | 128k | Open weights |
| Mistral/Mixtral | Decoder-only / MoE | 8×22B MoE | 32k+ | Open weights |
| Qwen 2.5 | Decoder-only | 72B | 128k | Open weights |

## Exercises

1. Derive perplexity from cross-entropy and explain why perplexity is not comparable across different tokenizers.
2. Compute the approximate parameter count of a transformer with `d_model=2048`, 24 layers, 32k vocab, 4× MLP expansion — show your arithmetic.
3. Explain why causal masking is required for autoregressive training but would hurt a masked-LM encoder; what breaks if you remove it?
4. A model achieves low loss but poor instruction-following before SFT. Why does the next-token objective not automatically produce a good assistant?

## Further reading

Vaswani et al. (2017); Brown et al. (2020); Chowdhery et al. (2022); Touvron et al. (2023); Biderman et al., *Pythia* (2023) for open training-dynamics data; Soldaini et al., *Dolma* (2024) for open pretraining corpora.

## Inference and decoding

At deployment, an LLM is a conditional sampler. Given a prompt, the model produces logits over the vocabulary for each position; a **decoding strategy** converts logits into tokens:

- **Greedy**: `argmax` each step — deterministic but prone to repetition loops.
- **Temperature**: divide logits by `T` before softmax; `T>1` flattens (more random), `T<1` sharpens (more deterministic).
- **Top-k**: sample only among the `k` most likely tokens.
- **Top-p (nucleus)**: sample among the smallest set of tokens whose cumulative probability exceeds `p` — adapts `k` per position.
- **Beam search**: maintain `k` candidate sequences — used in translation, rarely in chat because it reduces diversity and can produce bland outputs.

### KV-cache mechanics

Transformer inference recomputes attention over the whole prefix each step unless you cache the per-layer key and value projections. With caching, each new token costs `O(d_model)` per layer for the new projections plus `O(context)` attention over cached keys/values — versus `O(context²)` recomputation without it. The cache memory is `2 × n_layers × n_kv_heads × d_head × context_length × bytes_per_element`; for long contexts and large batches this dominates GPU memory, which is why KV-cache quantization and multi-query/grouped-query attention are active engineering fronts.

### Speculative decoding

A small draft model proposes `k` tokens autoregressively; the large model verifies them in one parallel forward pass, accepting the longest prefix that matches its own distribution. This yields 2–3× speedups with **lossless** outputs (rejection sampling preserves the target distribution exactly). It is the standard trick for serving cost reduction.

## Interpretability: what we know about how LLMs work

Mechanistic interpretability has identified several recurring circuits:

- **Induction heads**: attention heads that implement "copy the token that followed this pattern earlier" — the primitive behind in-context learning and repeated-structure completion.
- **Knowledge neurons / factual associations**: feed-forward layers store much of the model's factual knowledge; early layers handle syntax, middle layers semantics, late layers task-specific formatting.
- **Attention sinks**: some heads dump probability mass on early tokens (often the first token or newline) to stabilize softmax denominators on long sequences.

These findings are partial — full circuit-level understanding of a 70B model remains out of reach — but they already inform practical interventions like activation steering and targeted fine-tuning.

## Safety and alignment surface

- **Jailbreaks**: adversarial prompts that circumvent refusal training (roleplay framings, encoding tricks, many-shot prompting). Defenses include adversarial training, input classifiers, and constitutional constraints.
- **Prompt injection**: malicious instructions embedded in retrieved documents or tool outputs that hijack the model's instructions. This is the dominant security concern for RAG and agentic deployments.
- **Data extraction**: models can regurgitate memorized training data; deduplication and prefix-aware training reduce but do not eliminate this.

## Worked example: decoding math

Given logits `[2.0, 1.0, 0.1]` over 3 tokens at temperature `T=2.0`: scaled logits are `[1.0, 0.5, 0.05]`; softmax gives approximately `[0.56, 0.31, 0.13]` — much flatter than the `T=1` distribution `[0.71, 0.26, 0.03]`. At `T→0`, decoding approaches greedy. This is why temperature is the first knob turned in production debugging: a "random" bad answer is often just `T` set too high for a task needing determinism (e.g., JSON extraction).

## Exercises (continued)

5. Explain why top-p sampling tends to outperform fixed top-k across positions of varying entropy, using the vocabulary distribution intuition.
6. Estimate KV-cache memory for a 70B model (80 layers, GQA with 8 KV heads of dim 128) at context 32k in fp16; then estimate the speedup if you quantize the cache to int8.
7. Argue why speculative decoding preserves the target distribution exactly (hint: think of it as rejection sampling with a proposal distribution).

## Glossary additions

- **Perplexity**: `exp(cross-entropy)`; geometric-mean inverse probability of the data.
- **Weight tying**: sharing the input embedding matrix with the output projection, saving `V × d_model` parameters.
- **Induction head**: attention pattern implementing sequence-copying, the mechanistic basis of in-context learning.
- **Rejection sampling**: accept a drafted token only if a uniform random test passes; preserves the exact target distribution.

## Closing synthesis

An LLM is at bottom a very large, very well-regularized conditional distribution over text. Everything else — instruction following, reasoning flashes, coding ability — is a consequence of scale applied to next-token prediction plus the alignment pipeline that shapes its outputs. Understanding the model means holding three levels simultaneously: the math (attention, softmax, factorization), the systems (data, compute, parallelism), and the empirical science (benchmarks, emergence, failure analysis).

## Quick-reference checklist for practitioners

Before deploying or fine-tuning an LLM, verify: (1) tokenizer match between training and inference; (2) chat template applied exactly as trained; (3) context length vs. prompt+output budget; (4) decoding parameters tuned per task; (5) system prompt tested for injection resistance; (6) eval set covers your real distribution, not just public benchmarks; (7) fallback behavior defined when the model refuses or hallucinates; (8) logging captures prompt, params, and output for debugging. Most production incidents trace to one of these eight items rather than to model quality itself.

## Where the field is heading

Three trajectories dominate current research: **reasoning specialization** (models trained with verifiable rewards for math/code, often via RL on chain-of-thought traces); **efficient scaling** (MoE, sub-quadratic attention, speculative and parallel decoding pushing inference costs down); and **agentic integration** (models as components in tool-using systems rather than standalone oracles). Each extends the same core object — the pretrained transformer — in a different direction, which is why deep LLM literacy remains the prerequisite for all of them, from fundamental research through applied engineering to production deployment.

## Historical timeline (condensed)

2017 transformer architecture; 2018 BERT/GPT-1 encoder-decoder era; 2019 GPT-2 showed zero-shot promise; 2020 GPT-3 demonstrated few-shot scaling; 2021-22 instruction tuning and RLHF (InstructGPT) turned base models into assistants; 2023 open-weight wave (LLaMA, Mistral) plus multimodal GPT-4V; 2024 frontier reasoning models and million-token contexts; 2025+ agentic and reasoning-specialized systems. Each step was less a new architecture than a new recipe applied to the same transformer substrate. The cumulative lesson: capability came from better data, bigger compute, and sharper post-training — not from abandoning the attention mechanism. Students should track open-weight releases (LLaMA, Qwen, Mistral, DeepSeek) as the primary hands-on learning substrate, since API-only models cannot be inspected, fine-tuned locally, or probed mechanistically. Open checkpoints also make scaling-law replication and mechanistic interpretability research possible for the broader community, which is why open-weight releases have become the field's primary scientific instrument for reproducible, inspectable, extensible, and community-auditable research.
