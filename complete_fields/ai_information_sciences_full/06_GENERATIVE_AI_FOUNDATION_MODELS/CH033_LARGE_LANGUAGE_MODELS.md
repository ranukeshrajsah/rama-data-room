---
domain_id: AIIS-06-033
title: Large Language Models — Tokenization, Scaling, Alignment, and Decoding
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div06-08
keywords: [large language models, tokenization, scaling laws, transformer, instruction tuning, RLHF, DPO, decoding, quantization, context windows]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/06_GENERATIVE_AI_FOUNDATION_MODELS/CH033_LARGE_LANGUAGE_MODELS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Large Language Models — Tokenization, Scaling, Alignment, and Decoding

## Abstract

Large language models (LLMs) are autoregressive transformer networks trained on massive text corpora to predict the next token. This chapter covers the full stack: tokenization (how text becomes discrete units), architecture (transformer blocks, attention, positional encoding), pretraining objectives and scaling laws (how capability grows with parameters, data, and compute), context windows and long-range dependencies, instruction tuning and alignment (SFT, RLHF, DPO, constitutional methods), decoding strategies (sampling, beam search, nucleus, temperature), and compression/quantization for deployment. We discuss major model families (GPT, Claude, Gemini, Llama, Mistral, DeepSeek) with appropriate temporal hedging, since specific capabilities and benchmarks evolve rapidly. The chapter also addresses limitations: hallucination, reasoning gaps, context insensitivity, and the contested question of whether scale alone yields understanding.

## Keywords
large language models, tokenization, scaling laws, transformer, instruction tuning, RLHF, DPO, decoding, quantization, context windows

## 1. Tokenization

### 1.1 Subword Algorithms

Text is discrete; LLMs operate on tokens from a fixed vocabulary. Subword tokenization (BPE, WordPiece, SentencePiece, Unigram) balances vocabulary size and sequence length [ESTABLISHED].

- **BPE**: iteratively merge most frequent pairs; used by GPT, Llama.
- **WordPiece**: BERT-style; merges based on likelihood.
- **SentencePiece**: language-agnostic, handles Unicode directly; used by T5, Llama.
- **Unigram**: probabilistic segmentation; used by ALBERT, T5 variants.

### 1.2 Implications

- **Vocabulary size**: larger vocab → fewer tokens per word but larger embedding matrix and softmax cost. Typical sizes: 32k–256k.
- **Multilingual fairness**: English-centric tokenizers give English fewer tokens per word than low-resource languages, creating compute disparities [ESTABLISHED].
- **Special tokens**: BOS, EOS, PAD, and role markers (e.g., `<|user|>`) structure prompts.
- **Byte-level fallback**: modern tokenizers (e.g., tiktoken, SentencePiece with byte fallback) handle arbitrary Unicode and code.

### 1.3 Tokenization Pathologies

- Numbers split inconsistently ("100" vs "1000").
- Rare words/typos become many tokens, inflating cost.
- Code and structured data tokenized suboptimally vs. whitespace.
- CJK languages often require more tokens than English for equivalent content [ESTABLISHED].

## 2. Transformer Architecture

### 2.1 Core Components

The transformer [ESTABLISHED] consists of:

- **Token embedding**: maps tokens to d_model-dimensional vectors.
- **Positional encoding**: RoPE (rotary), ALiBi, or learned absolute positions; critical for sequence order.
- **Multi-head attention**: parallel attention heads compute weighted sums of value vectors; scaled dot-product: *Attention(Q,K,V) = softmax(QK^T/√d_k)V*.
- **Feed-forward networks**: position-wise MLPs (often SwiGLU activation).
- **Layer normalization**: pre-norm (modern standard) vs post-norm.
- **Residual connections**: stabilize deep networks.

### 2.2 Architectural Variants

- **Decoder-only**: GPT-style; dominant for generation.
- **Encoder-decoder**: T5, BART; good for translation/summarization.
- **Encoder-only**: BERT; discriminative tasks.
- **Hybrid**: Mamba/SSM layers mixed with attention for efficiency [EMERGING].

### 2.3 Context Windows

Context length determines how much the model can "see" at once. Modern LLMs support 128k–1M+ tokens via:

- **Positional interpolation/NTK scaling**: extend RoPE beyond training length.
- **Sparse/efficient attention**: FlashAttention, sliding window, linear attention [EMERGING].
- **Memory mechanisms**: recurrent memory, external memory, retrieval augmentation [EMERGING].

However, *effective* context usage degrades with length; models may ignore distant information ("lost in the middle" phenomenon) [ESTABLISHED].

## 3. Pretraining Objectives

### 3.1 Next-Token Prediction (NTP)

Standard causal LM objective: maximize *Σ log p(x_t | x_{<t})*. Trained on trillions of tokens [ESTABLISHED].

### 3.2 Alternatives

- **Masked language modeling (MLM)**: BERT-style; predict masked tokens bidirectionally.
- **Prefix LM / UL2**: mix causal and denoising objectives.
- **Instruction tuning during pretraining**: some models interleave instruction-following data in pretraining corpus [EMERGING].

### 3.3 Data Curation

Pretraining data quality matters as much as quantity:

- **Deduplication**: exact and fuzzy dedup reduce memorization.
- **Quality filtering**: perplexity-based, classifier-based, heuristic filters.
- **Decontamination**: remove benchmark test sets to avoid leakage.
- **Synthetic data**: self-instruct, distillation from larger models; risks model collapse [EMERGING].

## 4. Scaling Laws

### 4.1 Empirical Regularities

Model performance follows power laws in parameters *N*, data *D*, and compute *C* [ESTABLISHED]:

- *L(N) ∝ N^{-α}* for fixed data/compute (Chinchilla scaling).
- Optimal compute allocation: *N ∝ C^{0.5}*, *D ∝ C^{0.5}* (Chinchilla) vs earlier *N ∝ C^{0.73}*, *D ∝ C^{0.27}* (Kaplan) [ESTABLISHED].

### 4.2 Implications

- Bigger is not always better; undertrained models waste compute.
- Data quality and quantity become bottlenecks; high-quality text is finite [EMERGING].
- Inference cost scales with model size; distillation and quantization mitigate.

### 4.3 Emergent Abilities

Some capabilities (few-shot reasoning, instruction following) appear abruptly at scale thresholds [EMERGING]. Whether these are truly emergent or artifacts of metric discontinuities is contested [CONTESTED].

## 5. Instruction Tuning and Alignment

### 5.1 Supervised Fine-Tuning (SFT)

Train on human-written instruction–response pairs to teach format and style [ESTABLISHED]. Typically uses 10k–1M examples.

### 5.2 Reinforcement Learning from Human Feedback (RLHF)

- **Reward model**: trained on human preference comparisons.
- **PPO/GRPO**: optimize policy against reward model.
- Aligns model with human preferences for helpfulness, harmlessness, honesty [ESTABLISHED].

### 5.3 Direct Preference Optimization (DPO)

Simpler alternative to RLHF: directly optimize policy from preference pairs without explicit reward model [ESTABLISHED]. Now widely adopted for its stability and simplicity.

### 5.4 Constitutional AI and RLAIF

Use AI feedback (Constitutional AI, RLAIF) instead of human labels to reduce cost and improve scalability [EMERGING].

### 5.5 Alignment Trade-offs

- **Helpfulness vs harmlessness**: over-alignment can make models refuse benign requests.
- **Truthfulness vs helpfulness**: models may hallucinate to please users.
- **Diversity vs safety**: alignment can reduce output diversity.
- **Jailbreaking**: adversarial prompts bypass safety training; ongoing cat-and-mouse [ESTABLISHED].

## 6. Decoding Strategies

### 6.1 Deterministic vs Stochastic

- **Greedy/argmax**: highest probability token; deterministic but repetitive.
- **Beam search**: maintain top-k sequences; better for translation, worse for open-ended generation.
- **Temperature**: scale logits before softmax; T<1 more deterministic, T>1 more diverse.
- **Top-k/top-p (nucleus)**: truncate low-probability tokens; balances quality and diversity.
- **Min-p, typical sampling**: dynamic truncation alternatives [EMERGING].

### 6.2 Advanced Decoding

- **Speculative decoding**: draft model proposes tokens, target model verifies; 2–3× speedup [EMERGING].
- **Constrained decoding**: force output to match grammar/JSON schema; essential for structured outputs.
- **Self-consistency**: sample multiple reasoning paths, majority vote; improves math/reasoning [EMERGING].
- **Repetition penalty**: discourage token reuse.

## 7. Compression and Deployment

### 7.1 Quantization

Reduce precision from FP16/FP32 to INT8, INT4, or lower:

- **Post-training quantization (PTQ)**: calibrate on small dataset; minimal quality loss at INT8, some loss at INT4.
- **Quantization-aware training (QAT)**: simulate quantization during training.
- **GPTQ, AWQ**: advanced PTQ methods enabling 3–4 bit models on consumer hardware [EMERGING].

### 7.2 Distillation

Train smaller model to mimic larger model's outputs or logits; enables efficient deployment [ESTABLISHED].

### 7.3 Pruning and Sparsity

Remove unimportant weights or activations; MoE models activate subset of parameters per token [ESTABLISHED].

### 7.4 Edge and On-Device

Small LMs (1B–7B parameters) run on phones/edge devices via quantization and efficient inference engines (llama.cpp, ONNX Runtime) [EMERGING].

## 8. Model Families and Ecosystem

As of late 2026, major families include (with rapid iteration; specific versions are dated):

- **OpenAI GPT series**: GPT-4, GPT-4o, o1/o3 (reasoning models), GPT-4.5 [ESTABLISHED].
- **Anthropic Claude**: Claude 3.5/3.7 Sonnet, Opus; strong coding and reasoning [ESTABLISHED].
- **Google Gemini**: Gemini 1.5/2.0/2.5 Pro; long context, multimodal [ESTABLISHED].
- **Meta Llama**: Llama 3/4 open-weight models; foundation for fine-tuning ecosystem [ESTABLISHED].
- **Mistral/Mixtral**: efficient open-weight models, MoE variants [ESTABLISHED].
- **DeepSeek**: DeepSeek-V3/R1; strong reasoning at low cost; open-weight [ESTABLISHED].
- **Qwen**: Alibaba's multilingual models; strong on non-English tasks [ESTABLISHED].

Specific benchmark scores change monthly; refer to current leaderboards for latest comparisons.

## 9. Training Infrastructure and Systems

Frontier LLM training is a systems achievement as much as an algorithmic one [ESTABLISHED]:

- **Data parallelism**: replicate model across GPUs, split batches; near-linear scaling until communication-bound.
- **Tensor parallelism**: shard individual weight matrices across GPUs (Megatron-LM style); requires high-bandwidth interconnect.
- **Pipeline parallelism**: split layers across devices; introduces bubble overhead mitigated by interleaved scheduling.
- **Sequence parallelism**: shard long sequences for attention computation (Ring Attention).
- **Mixed precision**: BF16/FP16 with loss scaling; ~2× throughput.
- **Checkpointing**: activation recomputation trades compute for memory, enabling larger models/batches.
- **Data loading**: tokenized datasets streamed from distributed storage; packing multiple documents per sequence to minimize padding waste.

A typical frontier run consumes 10²⁴–10²⁵ FLOPs over weeks on 10⁴–10⁵ accelerators, costing millions of dollars—making training runs capital-intensive artifacts whose documentation (model cards, data statements, evaluation reports) is itself an information-governance problem [ESTABLISHED].

## 10. Reasoning Models and Test-Time Compute

A major shift since ~2024 is the explicit trading of inference compute for reasoning quality [EMERGING]:

- **Chain-of-thought prompting** elicits step-by-step reasoning; improves math and logic benchmarks.
- **Reinforcement learning on verifiable rewards (RLVR)**: reward correct answers on math/code tasks; produces models (e.g., OpenAI o-series, DeepSeek-R1) that generate long internal reasoning traces [ESTABLISHED as technique; EMERGING as capability frontier].
- **Test-time scaling**: generating many candidate solutions and selecting/verifying the best; compute spent at inference rather than training.
- **Self-consistency and verification**: sample multiple reasoning paths; majority vote or learned verifier selects the answer.

Open questions: whether extended reasoning traces reflect genuine multi-step inference or learned pattern-matching over long contexts; whether reasoning ability transfers across domains; and how to bound inference cost for production systems [CONTESTED].

## 11. Knowledge, Memorization, and the Parametric Memory View

LLMs store factual knowledge in their weights—a view termed *parametric memory* [ESTABLISHED]. Consequences:

- **Knowledge cutoffs**: facts learned during training; updates require retraining or retrieval.
- **Memorization vs generalization**: models memorize rare strings (phone numbers, code snippets) while generalizing common patterns; extraction attacks can recover memorized content [ESTABLISHED].
- **Knowledge editing**: techniques (ROME, MEMIT, fine-tuning) attempt surgical updates to stored facts; success is partial and can degrade general capabilities [EMERGING].
- **RAG as non-parametric complement**: external retrieval provides freshness and citability that parametric memory lacks (see Chapter 34).

This parametric/non-parametric distinction is the cleanest way to understand why LLMs hallucinate: generation is sampling, not lookup; high-probability continuations need not be true [ESTABLISHED].

## 12. Limitations and Open Problems

1. **Hallucination**: generating plausible but false content; fundamental to probabilistic training [ESTABLISHED].
2. **Reasoning**: limited multi-step logical reasoning; chain-of-thought helps but is unreliable [EMERGING].
3. **Context utilization**: models may ignore or misweight distant information [ESTABLISHED].
4. **Calibration**: confidence estimates poorly calibrated; models overconfident on wrong answers [ESTABLISHED].
5. **Bias and toxicity**: inherited from training data; alignment mitigates but does not eliminate [ESTABLISHED].
6. **Data dependence**: performance bounded by training data coverage; knowledge cutoff issues [ESTABLISHED].
7. **Interpretability**: internal representations poorly understood; mechanistic interpretability is active research [EMERGING].

## 13. Detailed Alignment Methodology

### 15.1 The RLHF Pipeline in Depth

RLHF proceeds in three stages [ESTABLISHED]:

1. **SFT warmup**: fine-tune base model on high-quality instruction–response pairs (human-written or distilled). This establishes the output format and basic helpfulness.
2. **Reward model training**: collect human comparisons (response A vs B for prompt P); train a scalar reward model *r_φ(prompt, response)* via the Bradley–Terry objective:
   *L = −E[log σ(r_φ(x, y_w) − r_φ(x, y_l))]*
   where y_w is preferred. Reward models are typically initialized from the SFT model with a scalar head.
3. **Policy optimization**: maximize expected reward minus a KL penalty to the SFT reference policy:
   *max_π E[r_φ(x,y)] − β·KL(π || π_ref)*
   Implemented via PPO or, more recently, GRPO (group-relative policy optimization) which avoids a separate critic by normalizing rewards within sampled groups—simpler and more stable in practice [ESTABLISHED].

Failure modes: reward hacking (model exploits reward model blind spots), mode collapse toward bland "safe" outputs, and sensitivity to the comparison data's annotator demographics [ESTABLISHED].

### 15.2 DPO Mechanics

DPO skips explicit reward modeling. Given preference pairs (x, y_w, y_l), it directly optimizes:

*L_DPO = −log σ(β [log π(y_w|x)/π_ref(y_w|x) − log π(y_l|x)/π_ref(y_l|x)])*

The insight: the optimal RLHF policy has a closed form π* ∝ π_ref·exp(r/β), so preferences can be matched directly without ever learning r [ESTABLISHED]. DPO is simpler, more stable, and now the default for open-weight alignment; its weakness is less flexibility (cannot easily incorporate new reward types or constraints) [ESTABLISHED].

### 15.3 Constitutional and Scalable Alignment

Constitutional AI (Anthropic) replaces human preference labels with AI-generated critiques against a written "constitution" of principles, then trains on AI feedback (RLAIF) [ESTABLISHED]. RLAIF scales alignment data generation; concerns include the constitution encoding developer values rather than broad societal ones, and feedback models inheriting biases [EMERGING]. Iterative approaches (self-rewarding, SPIN) have the model generate its own preference data [EMERGING].

## 14. Detailed Capability Analysis by Task Domain

### 14.1 Code Generation

LLMs excel at code because code is highly structured, unambiguous, and over-represented in training data [ESTABLISHED]. Strengths: boilerplate, common algorithms, API usage, debugging with error messages. Weaknesses: novel algorithms, large codebase reasoning, subtle semantic bugs that pass tests. Benchmarks (HumanEval, SWE-bench) measure function-level and repository-level competence; frontier models as of late 2026 resolve a substantial fraction of real GitHub issues, though reliability per-task remains below human expert levels [EMERGING — rapidly changing].

### 14.2 Mathematical Reasoning

Arithmetic is a known weakness: transformers compute poorly at exact digit-level arithmetic, though chain-of-thought and tool use (code execution, calculators) largely mitigate this [ESTABLISHED]. Competition mathematics (proofs, olympiad problems) remains far beyond current models; grade-school through undergraduate problems are increasingly tractable with reasoning models [EMERGING].

### 14.3 Translation and Multilingual Tasks

High-resource pairs (English↔major European/Asian languages) approach human parity on standard benchmarks; low-resource languages lag substantially, and evaluation metrics (BLEU, COMET) correlate imperfectly with human judgment [ESTABLISHED]. LLMs offer pivot-free translation and in-context terminology control that traditional NMT lacks [EMERGING].

### 14.4 Long-Form Coherence

Generating coherent multi-page documents remains unreliable: models drift in topic, contradict earlier statements, and lose track of constraints over long horizons [ESTABLISHED]. Mitigations include outline-first generation, iterative refinement, and retrieval grounding; none fully solve the problem [EMERGING].

### 14.5 Factuality and Knowledge Boundaries

Models answer confidently on topics they know poorly—a calibration failure rather than a knowledge absence [ESTABLISHED]. The practical implication: any deployment requiring factual accuracy needs retrieval grounding, verification steps, or explicit uncertainty signaling; the raw model is a prior, not an oracle [ESTABLISHED].

## 15. Data Governance and Provenance for Pretraining Corpora

LLM capability is downstream of corpus construction, which is itself an information-science problem [ESTABLISHED]:

- **Corpus assembly**: Common Crawl-derived pipelines (C4, RefinedWeb, FineWeb) deduplicate, filter, and quality-score trillions of tokens; filtering choices measurably affect downstream capability and bias [ESTABLISHED].
- **Licensing and consent**: web text includes copyrighted works, personal data, and opt-out requests; "data laundering" through aggregation complicates provenance [CONTESTED].
- **Decontamination**: benchmark test sets must be removed from training data; imperfect decontamination inflates reported scores and undermines leaderboard validity [ESTABLISHED].
- **Synthetic data provenance**: model-generated text increasingly enters training corpora; without labeling, future models cannot distinguish human from synthetic sources — a provenance and model-collapse risk [EMERGING].
- **Documentation standards**: datasheets, data statements, and model cards are emerging norms; frontier labs disclose less than open-weight projects, limiting reproducibility [ESTABLISHED].

This connects LLM development to the corpus's information governance divisions: training data is an information resource requiring stewardship, provenance tracking, and rights management [ESTABLISHED].

## 16. Interpretability and Mechanistic Analysis

Understanding what LLMs compute internally is an active research frontier [EMERGING]:

- **Probing**: train classifiers on intermediate activations to test whether properties (syntax, sentiment, truthfulness, world knowledge) are linearly encoded — many are, but encoding ≠ use [ESTABLISHED].
- **Circuit analysis**: identify small subgraphs of attention heads and MLPs implementing specific behaviors (induction heads for in-context learning, IOI circuits for indirect object identification) [EMERGING].
- **Sparse autoencoders (SAEs)**: decompose polysemantic neurons into interpretable features; scaling SAEs to frontier models is computationally expensive but revealing [EMERGING].
- **Activation steering / representation engineering**: add vectors to activations to control traits (honesty, sentiment); demonstrates causal structure in representations [EMERGING].
- **Limitations**: interpretability methods work on small models; whether findings scale to trillion-parameter models is unverified [CONTESTED].

The interpretability agenda matters beyond science: it underpins arguments about deception, goal-directed behavior, and whether models might develop unmonitored capabilities — relevant to the AI-safety division of this corpus [ESTABLISHED].

## 17. Open Problems in LLM Research

Synthesizing the chapter's threads, the major open problems are [ESTABLISHED as open; solutions unknown]:

1. **Reliability engineering**: making outputs verifiably correct, not just plausible; formal verification of LLM outputs is nascent.
2. **Efficient reasoning**: achieving human-level multi-step inference without 10–100× inference cost.
3. **Continual learning**: updating models with new knowledge without catastrophic forgetting; current solutions (RAG, periodic retraining) are workarounds.
4. **Interpretability at scale**: understanding trillion-parameter models' internal computation.
5. **Energy and compute sustainability**: training/inference costs and their environmental footprint.
6. **Democratic access**: concentration of frontier capabilities in a few organizations raises governance questions addressed in later divisions.

## 18. Conclusion / Synthesis

LLMs are the dominant generative paradigm for language. Their success rests on three pillars: scalable transformer architectures, massive pretraining on diverse text, and alignment techniques that shape behavior. Tokenization, decoding, and compression determine practical utility. While capabilities continue to expand, fundamental limitations—hallucination, reasoning gaps, and imperfect alignment—persist. The field moves fast; specific models and benchmarks are dated snapshots, but the architectural and methodological foundations are stable.

## Cross-References

- Chapter 031 (Generative AI Foundations; AIIS-06-031) — probabilistic foundations of LLMs.
- Chapter 032 (Generative Architectures; AIIS-06-032) — transformer architecture details.
- Chapter 034 (Multimodal Foundation Models; AIIS-06-034) — extending LLMs to vision/audio.
- Chapter 035 (LLM Capabilities, Prompting, Agents; AIIS-06-035) — practical applications and limitations.
- Chapter 037 (Language Representations; AIIS-07-037) — embeddings and contextual representations.
- Division 05 (Deep Learning) — transformer and training fundamentals.

## References / Further Reading

- Vaswani, A., et al. "Attention Is All You Need." NeurIPS 2017.
- Brown, T., et al. "Language Models are Few-Shot Learners." NeurIPS 2020.
- Hoffmann, J., et al. "Training Compute-Optimal Large Language Models." NeurIPS 2022.
- Ouyang, L., et al. "Training Language Models to Follow Instructions with Human Feedback." NeurIPS 2022.
- Rafailov, R., et al. "Direct Preference Optimization." NeurIPS 2023.
- Radford, A., et al. "Language Models are Unsupervised Multitask Learners." OpenAI 2019.
- Touvron, H., et al. "LLaMA: Open and Efficient Foundation Language Models." arXiv 2023.
- DeepSeek-AI. "DeepSeek-V3 Technical Report." arXiv 2024.
- Kaplan, J., et al. "Scaling Laws for Neural Language Models." arXiv 2020.
- Liu, A., et al. "Lost in the Middle: How Language Models Use Long Contexts." TACL 2024.
