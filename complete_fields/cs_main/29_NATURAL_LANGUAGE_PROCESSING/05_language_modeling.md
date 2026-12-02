---
id: nlp-05
title: "Language Modeling: From N-grams to Large Language Models"
domain: natural_language_processing
subdomain: language_modeling
abstract: "Language modeling — assigning probability to sequences of words — is the foundational task of NLP and the pretraining objective underlying modern AI. This treatise traces the evolution from n-gram counts through neural models (RNNs, LSTMs, Transformers) to large language models, covering perplexity and evaluation metrics, architectural innovations (attention, scaling laws, mixture-of-experts), training paradigms (pretraining, instruction tuning, RLHF), and the theoretical questions about what language models learn."
keywords: [language model, perplexity, n-gram, transformer, LLM, pretraining, scaling laws, attention, token prediction, neural language model]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Jurafsky & Martin SLP ch. 3-9, Vaswani et al. 2017 Attention Is All You Need, Brown et al. 2020 GPT-3, Kaplan et al. 2020 Scaling Laws, Hoffmann et al. 2022 Chinchilla, Touvron et al. LLaMA, Ouyang et al. 2022 InstructGPT]
evidence_class: experimentally_demonstrated
related: [nlp-01, nlp-04, nlp-10]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/05_language_modeling.md
document_type: document
last_reviewed: 2026-11-24
---

# Language Modeling: From N-grams to Large Language Models







## 1. What Is a Language Model?

A language model (LM) assigns a probability to sequences of tokens: P(w₁, w₂, ..., wₙ). Every NLP system implicitly uses a language model — for speech recognition (P(acoustic|words) × P(words)), machine translation (P(target|source)), and text generation. The field's history is the history of how we model P(words).

### 1.1 N-gram models

The simplest approach: assume each word depends only on the previous n−1 words:

P(wᵢ | w₁..wᵢ₋₁) ≈ P(wᵢ | wᵢ₋ₙ₊₁..wᵢ₋₁)

Trained by counting n-grams in a corpus. Problems:

- **Data sparsity**: most n-grams never appear; need smoothing (add-k, Kneser-Ney — the best classical method).
- **Fixed context window**: can't capture long-range dependencies.
- **No generalization**: 'cat' and 'dog' are unrelated unless seen in identical contexts.

N-grams dominated until ~2000 but remain useful as baselines and in ASR decoding.

### 1.2 Class-based and neural precursor models

Class-based n-grams cluster words into classes (IBM clustering) to fight sparsity. Feedforward neural LMs (Bengio et al. 2003) learned distributed word representations and a neural probability function — the first hint that dense embeddings could capture linguistic structure.

## 2. Neural Language Models

### 2.1 Recurrent models (RNNs, LSTMs, GRUs)

Recurrent neural networks process sequences left-to-right, maintaining hidden state. LSTMs (Hochreiter & Schmidhuber 1997) solved vanishing gradients via gated memory, enabling long-range dependencies. By ~2010 LSTMs were standard for LM, MT, and speech.

Limitations: sequential computation (can't parallelize), vanishing long-range signal in practice despite gating.

### 2.2 The Transformer revolution

Vaswani et al. (2017) 'Attention Is All You Need' replaced recurrence with self-attention: each token attends to all previous tokens, computing relevance-weighted mixtures. Key components:

- **Scaled dot-product attention**: softmax(QKᵀ/√d)V — learns which positions matter.
- **Multi-head attention**: parallel attention 'heads' capture different relation types (syntax, semantics, coreference).
- **Positional encodings**: sinusoids (original) or learned/rotary (RoPE) encode sequence position.
- **Feedforward blocks + residual connections + layer norm**.

Advantages: massive parallelism (all positions computed simultaneously), direct long-range connections. The Transformer became the universal architecture for NLP and beyond (vision, audio, protein folding).

### 2.3 Decoder-only vs. encoder-decoder vs. encoder-only

- **Decoder-only** (GPT family, LLaMA, Mistral): autoregressive next-token prediction. Dominant for general LLMs — simplest training, best scaling.
- **Encoder-decoder** (T5, BART, mT5): seq2seq with attention between encoder states and decoder — natural for translation/summarization.
- **Encoder-only** (BERT, RoBERTa, DeBERTa): bidirectional masked LM pretraining → contextual embeddings for classification/retrieval; less suited to generation.

## 3. Training at Scale

### 3.1 Pretraining objectives

- **Causal LM**: predict next token (decoder-only standard).
- **Masked LM**: predict randomly masked tokens from bidirectional context (BERT) — forces deeper bidirectional understanding.
- **Span corruption / UL2**: T5 masks spans, model reconstructs — versatile seq2seq objective.
- **Replaced token detection** (ELECTRA): discriminate real vs. fake tokens — more sample-efficient than MLM.

### 3.2 Data

Pretraining corpora: Common Crawl (filtered), C4, The Pile, Dolma, RedPajama — hundreds of billions of tokens. Data quality filtering (deduplication, heuristic + classifier-based quality scoring) matters as much as quantity. Contamination with benchmark data is a known evaluation issue.

### 3.3 Scaling laws

Kaplan et al. (2020): loss scales as power law in model size, data, and compute — predictable improvements. Hoffmann et al. (2022, Chinchilla): for compute-optimal training, model size and data should scale equally — challenged the 'bigger is better' assumption, showing many models were undertrained on data. Later work (LLaMA, GPT-4) returned to larger models with massive data, plus inference-cost considerations.

Key insight: performance is predictable from scale — enabling cost-performance planning. Loss follows L(N,D) ≈ E + A/N^α + B/D^β with α≈β≈0.05–0.1.

### 3.4 Architectural variants at scale

- **Mixture-of-Experts (MoE)**: sparse activation — each token routes to a subset of 'expert' FFNs (Switch Transformer, Mixtral, DeepSeek). Same quality as dense at fraction of compute.
- **Long context**: RoPE scaling, ALiBi, sparse/sliding attention, retrieval augmentation — extending context from 2k to 128k+ tokens.
- **State-space models** (Mamba, RWKV): linear-time alternatives to attention — competitive on some tasks, attention still dominant for quality.
- **Multimodal extensions**: vision encoders, audio tokenizers added to LM cores → VLMs, audio LMs.

## 4. Post-Training and Alignment

Pretrained LMs complete text but don't follow instructions or refuse harmful requests. Post-training stages:

1. **Supervised fine-tuning (SFT)**: train on instruction–response pairs (human-written or model-generated, e.g., Self-Instruct). Teaches format-following and instruction adherence.
2. **Preference optimization**: RLHF (PPO with reward model trained on human preferences — InstructGPT, ChatGPT) or simpler DPO (direct preference optimization — train on chosen/rejected pairs without RL). Aligns outputs with human values.
3. **Constitutional AI / RLAIF**: AI-generated feedback instead of human labels — scales alignment.
4. **Tool use and agents**: train on API-call traces, function calling, multi-step reasoning traces.

The result: base models → chat/instruct models → reasoning models (o1, DeepSeek-R1 style with extended chain-of-thought RL).

## 5. Evaluation

- **Perplexity**: exp(average negative log-likelihood) — the classic LM metric; lower is better. Comparable only within same tokenization.
- **Bits-per-byte/character**: tokenizer-agnostic alternatives.
- **Downstream benchmarks**: GLUE/SuperGLUE (now largely saturated), MMLU (massive multitask), BIG-bench, ARC, HellaSwag — test knowledge and reasoning, not just fluency.
- **Human evaluation**: Elo ratings (Chatbot Arena), preference judgments — gold standard for open-ended generation.
- **Emergent abilities**: tasks that appear abruptly at scale (few-shot learning, chain-of-thought) — though 'emergence' claims are partly metric artifacts.

## 6. What Do Language Models Learn?

Open theoretical questions:

- **Linguistic structure**: probing shows transformers encode syntax (dependency distance, constituency), semantics (entity state tracking), and some world knowledge. Whether this mirrors human representations is debated.
- **Memorization vs. generalization**: models memorize training data (extractable via attacks) AND generalize — the balance is unclear.
- **Reasoning**: chain-of-thought prompting and RL improve multi-step reasoning, but whether this is genuine reasoning or sophisticated pattern matching is contested. Systematic failures on compositional and counterfactual tasks suggest limits.
- **World models**: do LLMs build internal simulations of physical/social worlds? Evidence is mixed — they excel at textual prediction of world dynamics but fail at precise physical reasoning.

## 7. Limitations and Risks

- **Hallucination**: fluent falsehoods — models generate plausible-sounding but incorrect content. Root cause: training objective optimizes plausibility, not truth.
- **Brittleness**: small input perturbations cause large output changes; adversarial examples transfer across models.
- **Bias**: corpus biases → stereotyped outputs; alignment reduces but doesn't eliminate.
- **Cost**: training frontier models costs millions of dollars; inference at scale is expensive; efficiency research (quantization, distillation, speculative decoding) is active.
- **Security**: prompt injection, data extraction, jailbreaking — LLMs as attack surface.

## 8. Summary

Language modeling is NLP's central task and the engine of modern AI. The field evolved from n-gram counts through LSTMs to Transformer-based LLMs trained on hundreds of billions of tokens, with scaling laws making capability predictable. Post-training (SFT + preference optimization) transforms text completers into instruction-following assistants. Open problems include hallucination, reasoning depth, memorization-vs-generalization, and the fundamental question of whether next-token prediction suffices for understanding.

## 9. Deep Dive: N-gram Models and Smoothing

### 9.1 Maximum likelihood estimation

The simplest n-gram model estimates probabilities by counting:

P(wᵢ | wᵢ₋ₙ₊₁..wᵢ₋₁) = count(wᵢ₋ₙ₊₁..wᵢ) / count(wᵢ₋ₙ₊₁..wᵢ₋₁)

For a trigram model, P("cat" | "the", "black") = count("the black cat") / count("the black *"). Training is a single pass over the corpus — fast and simple. But MLE fails on unseen n-grams: if "the black cat" never appeared in training, P = 0, making any sentence containing it infinitely unlikely.

### 9.2 Smoothing methods

**Add-k smoothing**: add k to every count — P = (count + k) / (total + k·V). Simple but crude — gives same probability to seen and unseen events.

**Kneser-Ney smoothing** (the gold standard for classical LMs): uses **continuation counts** — how many distinct contexts a word appears in — rather than raw counts. The insight: a word like "the" appears in many contexts (high continuation count) while "photosynthesis" appears in few. Kneser-Ney estimates:

P_KN(wᵢ|context) = max(count(context,wᵢ) − D, 0) / count(context) + λ(context) · P_cont(wᵢ)

where D is a discount (~0.75), λ is the backoff weight, and P_cont is the continuation probability. This handles sparse data far better than add-k, which is why Kneser-Ney dominated language modeling until neural models (~2013).

### 9.3 Why n-grams fail

- **Data sparsity**: most n-grams never appear — exponential vocabulary growth.
- **Fixed window**: can't capture dependencies beyond n−1 words — "The dog that the cat that the mouse chased bit was angry" requires remembering "dog" 10 words back.
- **No generalization**: "cat" and "dog" are unrelated unless seen in identical contexts — no semantic similarity.
- **Storage**: n-gram counts grow exponentially — impractical for n>3.

## 10. Deep Dive: The Transformer Architecture

### 10.1 Scaled dot-product attention

The core mechanism (Vaswani et al. 2017):

Attention(Q, K, V) = softmax(QKᵀ/√d_k)V

where Q (queries), K (keys), V (values) are matrices derived from input embeddings via learned projections. For each token, compute its similarity to all other tokens (QKᵀ), normalize via softmax, then take weighted sum of values.

The √d_k scaling prevents softmax saturation — dot products grow with dimension, pushing softmax toward one-hot. Multi-head attention runs h parallel attention operations with different projections, capturing different relation types (syntax, semantics, coreference).

### 10.2 Positional information

Transformers are permutation-invariant — "dog bites man" and "man bites dog" produce identical representations without positional encoding. Solutions:

- **Sinusoidal** (original): fixed sin/cos functions of position.
- **Learned**: BERT learned absolute position embeddings.
- **RoPE** (Rotary Position Embedding): rotate query/key vectors by position-dependent angles — encodes relative position in attention scores; used by LLaMA, GPT-NeoX.
- **ALiBi**: add linear bias to attention scores based on distance — simpler, extrapolates better to long sequences.

### 10.3 Feedforward and residual connections

Each transformer layer: attention → add residual → layer norm → feedforward (two linear layers with GELU/ReLU) → add residual → layer norm. Residual connections enable deep networks (gradient flow); layer norm stabilizes training. The feedforward layer provides position-wise nonlinearity — attention mixes information across positions, FFN transforms each position independently.

## 11. Deep Dive: Training Recipe for a Small GPT

### 11.1 nanoGPT-style training

Karpathy's nanoGPT demonstrates training a GPT on Shakespeare (~1MB text):

1. **Tokenization**: character-level (65 unique chars) or BPE.
2. **Model**: GPT with n_layer=6, n_head=6, n_embd=384 (~10M params).
3. **Data**: train/val split (90/10), sequences of length 256.
4. **Training**: AdamW, lr=3e-4, batch_size=64, ~5000 iterations.
5. **Objective**: cross-entropy on next-token prediction.
6. **Result**: generates Shakespeare-like text — learns character-level patterns, some word structure.

This demonstrates the core recipe: tokenize → embed → transformer blocks → linear head → cross-entropy. Scale up: more data, more parameters, more compute.

### 11.2 Scaling to frontier models

GPT-3 (Brown et al. 2020): 175B params, 300B tokens, trained on ~300 GPU-years. LLaMA-3: 405B params, 15T tokens. The recipe is the same — the difference is scale. Chinchilla (Hoffmann et al. 2022) showed compute-optimal training uses ~20 tokens per parameter; GPT-3 was undertrained (1.7 tokens/param), LLaMA better balanced.

### 11.3 Compute and data requirements

| Model | Params | Tokens | Compute (approx) |
|-------|--------|--------|------------------|
| GPT-2 | 1.5B | 40B | ~petaflop-days |
| GPT-3 | 175B | 300B | ~hundreds of GPU-years |
| LLaMA-3-70B | 70B | 15T | ~millions of GPU-hours |
| Chinchilla | 70B | 1.4T | compute-optimal |

The compute-optimal frontier: for a given compute budget C, optimal model size N and data D satisfy N ∝ C^0.5, D ∝ C^0.5 (Chinchilla). Deviations (bigger model, less data) trade training efficiency for inference efficiency.

## 12. Deep Dive: Scaling Laws Mathematics

### 12.1 The power-law form

Kaplan et al. (2020) found loss follows power laws in model size N, dataset size D, and compute C:

L(N) ≈ (N_c/N)^α_N  (for fixed data/compute)
L(D) ≈ (D_c/D)^α_D
L(C) ≈ (C_c/C)^α_C

with α ≈ 0.076 for model size, similar for others. Loss decreases predictably — doubling model size reduces loss by a constant factor, enabling extrapolation.

### 12.2 Chinchilla's refinement

Hoffmann et al. (2022) fit a joint scaling law:

L(N,D) = E + A/N^α + B/D^β

where E is irreducible loss, A,B are constants, α≈β≈0.05. For compute-optimal training, N and D should scale equally: N_opt ∝ C^0.5, D_opt ∝ C^0.5. This showed GPT-3 (175B params, 300B tokens) was undertrained — should have been ~70B params with 1.4T tokens for same compute.

### 12.3 Practical implications

- **Predictable improvement**: loss curves are smooth power laws — can estimate final performance from early training.
- **Compute planning**: given budget, predict achievable loss; given target loss, predict required compute.
- **Data vs. model trade-off**: undertrained models waste compute; overtrained models waste inference.
- **Inference costs**: larger models cost more per query — deployment considerations favor smaller well-trained models.

## 13. Deep Dive: Post-Training Alignment

### 13.1 Supervised fine-tuning (SFT)

Train on instruction-response pairs: "Summarize this article" → summary. Teaches format-following, instruction adherence, basic helpfulness. Typically 1k-100k examples, few epochs, low learning rate. InstructGPT used ~13k human-written demonstrations.

### 13.2 RLHF pipeline

1. **Train reward model**: human annotators rank model outputs (chosen vs. rejected) → train classifier to predict preference.
2. **PPO optimization**: fine-tune policy model with RL, reward = reward model score + KL penalty (stay close to SFT model).
3. **Result**: model produces outputs humans prefer — helpful, harmless, honest.

InstructGPT (Ouyang et al. 2022) showed RLHF dramatically improves helpfulness and harmlessness vs. SFT alone — the foundation of ChatGPT.

### 13.3 DPO — simpler alternative

Direct Preference Optimization (Rafailov et al. 2023) skips explicit RL:

- Train on chosen/rejected pairs directly.
- Loss: -log σ(β·(log π_θ(y_w|x)/π_ref(y_w|x) − log π_θ(y_l|x)/π_ref(y_l|x)))

where y_w = chosen, y_l = rejected, π_ref = reference (SFT) model, β = temperature. Simpler, more stable than PPO — became the standard preference optimization method.

### 13.4 Constitutional AI and RLAIF

Anthropic's Constitutional AI uses AI-generated feedback instead of human labels — model critiques its own outputs against a constitution of principles, then trains on self-generated preferences. Scales alignment beyond human annotation capacity.

## 14. Deep Dive: Evaluation Metrics

### 14.1 Perplexity

Perplexity = exp(-1/N · Σᵢ log P(wᵢ|contextᵢ))

Measures how well model predicts held-out text — lower is better. A perplexity of 10 means model is as uncertain as choosing uniformly among 10 options per token. Comparable only within same tokenization — GPT-2's tokenizer ≠ LLaMA's.

### 14.2 Bits-per-byte

Tokenizer-agnostic alternative: total bits needed to encode text / total bytes. Fairly compares models with different vocabularies. LLaMA-3 reports ~0.5-0.6 bits/byte on validation sets.

### 14.3 Downstream benchmarks

- **MMLU**: 57 subjects, multiple-choice — tests knowledge breadth.
- **BIG-bench**: 200+ diverse tasks — tests reasoning, knowledge, social understanding.
- **HumanEval/MBPP**: code generation — tests programming ability.
- **GSM8K/MATH**: math reasoning — tests multi-step reasoning.
- **Chatbot Arena**: human preference Elo ratings — gold standard for open-ended generation.

### 14.4 Emergent abilities

Tasks appearing abruptly at scale: few-shot learning, chain-of-thought reasoning, in-context learning. Debate: genuine emergence vs. metric artifacts (smooth improvements on continuous metrics look abrupt on discontinuous ones).

## 15. Deep Dive: Exercises

1. **Perplexity computation.** Given a model assigning probabilities [0.1, 0.2, 0.5, 0.05, 0.15] to 5 consecutive tokens, compute perplexity. How does it change if probabilities improve to [0.3, 0.3, 0.2, 0.1, 0.1]?

2. **N-gram smoothing.** For trigram model with counts: "the black cat"=5, "the black"=10, "black cat"=8, implement add-0.1 smoothing and compute P(cat|the black).

3. **Attention walkthrough.** For query q = [1,0], keys k₁=[1,0], k₂=[0,1], k₃=[1,1], values v₁=[10,0], v₂=[0,10], v₃=[5,5], compute attention weights and output (d_k=2, no scaling).

4. **Scaling law extrapolation.** If L(N) = 2.0 + 100/N^0.076, predict loss for N=1B, 10B, 100B parameters. What N gives loss=1.5?

5. **DPO loss.** Given log-probabilities: chosen=−2.0, rejected=−3.0 (policy); chosen=−2.5, rejected=−2.8 (reference); β=0.1 — compute DPO loss.

## 16. Deep Dive: Landmark Language Models

| Model | Year | Params | Tokens | Key innovation |
|-------|------|--------|--------|----------------|
| **BERT** | 2018 | 110M–340M | 3.3B | Masked LM, bidirectional |
| **GPT-1** | 2018 | 117M | ~1B | Decoder-only LM |
| **GPT-2** | 2019 | 1.5B | 40B | Zero-shot generation |
| **GPT-3** | 2020 | 175B | 300B | Few-shot learning |
| **T5** | 2019 | 220M–11B | ~1T | Unified text-to-text |
| **Chinchilla** | 2022 | 70B | 1.4T | Compute-optimal |
| **LLaMA-1** | 2023 | 7B–65B | 1T–1.4T | Open weights |
| **LLaMA-3** | 2024 | 8B–405B | 15T | Multilingual, long context |
| **Mistral 7B** | 2023 | 7B | ~8T | Sliding window attention |
| **Mixtral 8x7B** | 2023 | 46.7B (12.9B active) | ~? | MoE architecture |
| **DeepSeek-V3** | 2024 | 671B (37B active) | 14.8T | MoE + MLA |

## 17. Deep Dive: Open Theoretical Questions

### 17.1 Do language models understand language?

The central debate: do LLMs learn linguistic structure (syntax, semantics, world knowledge) or merely statistical patterns? Evidence on both sides:

**For understanding**: probing studies show transformers encode syntactic trees, dependency relations, entity states, and some causal structure. Models generalize to novel combinations (compositional tasks), track discourse referents across long contexts, and exhibit systematic behavior on linguistic phenomena.

**Against understanding**: models fail on compositional generalization benchmarks (SCAN, CFQ), systematic counterfactual reasoning, precise physical prediction, and adversarial inputs that humans handle trivially. They memorize training data (extractable via attacks) and can produce fluent nonsense.

The emerging consensus: LLMs learn something **between** statistical pattern matching and human-like understanding — rich internal representations that approximate linguistic knowledge but lack the systematicity, grounding, and intentionality of human comprehension.

### 17.2 Memorization vs. generalization

LLMs both memorize and generalize — the balance is unclear. Memorization is extractable: training data can be recovered via carefully crafted prompts (Carlini et al. 2021 showed GPT-2 memorizes verbatim text). Generalization is evident: models handle novel inputs, paraphrases, and unseen combinations. The question is whether memorization is a bug (privacy, copyright) or a feature (enables factual recall, in-context learning).

### 17.3 Reasoning depth

Chain-of-thought prompting and RL on reasoning tasks improve multi-step reasoning — but whether this is genuine reasoning or sophisticated pattern matching is contested. Evidence: models succeed on math/logic benchmarks requiring multi-step inference but fail on systematic variations (swap numbers, change operators). The "reasoning" may be learned templates rather than general algorithms.

### 17.4 World models

Do LLMs build internal simulations of physical/social worlds? Evidence is mixed: they excel at textual prediction of world dynamics ("what happens if you drop a glass?") but fail at precise physical reasoning (trajectory prediction, counterfactual simulation). Some researchers argue LLMs learn "world models in text space" — statistical regularities about how the world is described — rather than embodied simulations.

## 18. Deep Dive: Practical Deployment Considerations

### 18.1 Model selection trade-offs

| Model size | Pros | Cons | Best for |
|------------|------|------|----------|
| Small (1-8B) | Fast, cheap, local | Lower quality | Edge devices, high-volume |
| Medium (13-70B) | Good quality/cost | Needs GPU | Most applications |
| Large (70B+) | Best quality | Expensive, slow | Complex reasoning, research |
| API (GPT-4/Claude) | No infra, best quality | Cost per token, privacy | Prototyping, low-volume |

### 18.2 Inference optimization

- **Quantization**: reduce precision (FP16 → INT8 → INT4) — smaller, faster, slight quality loss.
- **Distillation**: train small student on large teacher outputs — retains much quality at fraction of size.
- **Speculative decoding**: small draft model proposes tokens, large model verifies — 2-3x speedup.
- **KV caching**: cache attention keys/values for reuse — critical for multi-turn dialogue.
- **Batching**: process multiple requests together — improves GPU utilization.

### 18.3 Safety and alignment deployment

- **System prompts**: define scope, constraints, persona.
- **Content filters**: input/output scanning for policy violations.
- **Rate limiting**: prevent abuse, manage costs.
- **Logging/monitoring**: audit for misuse patterns.
- **Human escalation**: high-risk queries to human review.
- **Constitutional guidelines**: explicit principles for behavior.
