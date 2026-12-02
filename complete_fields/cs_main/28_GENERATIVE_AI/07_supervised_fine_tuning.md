---
id: supervised-fine-tuning
title: "Supervised Fine-Tuning: Adapting Foundation Models to Tasks"
domain: generative_ai
subdomain: alignment
abstract: "A detailed treatise on supervised fine-tuning: instruction tuning, data collection, training methods, parameter-efficient approaches (LoRA, adapters), and evaluation of fine-tuned models."
keywords: ["SFT", "fine-tuning", "instruction tuning", "LoRA", "adapters", "parameter-efficient", "transfer learning"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Ouyang, L. et al. (2022). Training language models to follow instructions with human feedback. NeurIPS 2022."
  - "Wei, J. et al. (2022). Finetuned language models are zero-shot learners. ICLR 2022."
  - "Hu, E. J. et al. (2022). LoRA: Low-rank adaptation of large language models. ICLR 2022."
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/07_supervised_fine_tuning.md
document_type: document
last_reviewed: 2026-11-25
---

# Supervised Fine-Tuning

## What is SFT?

**Supervised fine-tuning (SFT)** adapts a pretrained model to follow instructions or perform specific tasks by training on labeled input-output pairs.

```
Pretrained model → SFT on instruction-response pairs → Instruct model
```

### Why fine-tune?

- **Instruction following**: pretrained models complete text, don't follow instructions.
- **Task specialization**: adapt to specific domain (medical, legal, code).
- **Format control**: learn desired output format (JSON, markdown, code).
- **Behavior shaping**: instill desired behaviors (helpfulness, harmlessness).

## Instruction tuning

**Wei et al. (2022)**: fine-tune on diverse instruction-response pairs improves zero-shot performance.

### Data format

```
Instruction: "Summarize the following text: ..."
Response: "The text discusses..."
```

### Instruction diversity

- **Task diversity**: classification, generation, reasoning, extraction.
- **Format diversity**: question answering, summarization, translation, coding.
- **Style diversity**: formal, casual, technical, creative.

### Scaling instruction data

- **Self-Instruct** (Wang et al., 2023): use LLM to generate instruction data.
- **Alpaca** (Taori et al., 2023): 52k instructions from GPT-3.5.
- **Dolly** (Databricks): human-written instructions.

## Training methods

### Full fine-tuning

Update all model parameters:

```
L = -Σ_t log P(y_t | x, y_{<t})
```

where `x` = instruction, `y` = response.

**Pros**: maximum flexibility, best performance.
**Cons**: expensive, requires large GPU memory, catastrophic forgetting risk.

### Parameter-efficient fine-tuning (PEFT)

Update small subset of parameters:

#### LoRA (Low-Rank Adaptation)

Hu et al. (2022): freeze pretrained weights, train low-rank decomposition:

```
W' = W + BA    where B ∈ R^{d×r}, A ∈ R^{r×d}, r << d
```

**Benefits**: 10,000x fewer parameters, faster training, less memory, can switch adapters.

#### Adapters

Insert small bottleneck modules:

```
h → down-project → activation → up-project → residual
```

Only train adapter parameters.

#### Prefix tuning

Learnable prefix tokens prepended to input — only train prefix embeddings.

#### Prompt tuning

Learn soft prompts (continuous embeddings) — only train prompt parameters.

## Data collection

### Human-written

- **Highest quality**: human expertise ensures accuracy.
- **Expensive**: slow, costly to scale.
- **Dolly, OpenAssistant**: open datasets.

### LLM-generated

- **Self-Instruct**: LLM generates instructions and responses.
- **Alpaca**: distill from GPT-3.5.
- **Synthetic data**: use stronger model to generate training data for weaker model.

**Benefits**: scalable, cheap.
**Risks**: may inherit teacher model's biases/errors.

### Hybrid

Combine human-written seed data with LLM-generated expansions.

## Training hyperparameters

- **Learning rate**: 1e-5 to 5e-5 (much smaller than pretraining).
- **Epochs**: 1-3 typical (avoid overfitting).
- **Batch size**: 16-128.
- **Warmup**: 3-10% of training.
- **Weight decay**: 0.01-0.1.

## Evaluation

### Automated metrics

- **Perplexity**: on held-out instruction data.
- **Task-specific metrics**: accuracy, F1, ROUGE, BLEU.
- **Human evaluation**: rate helpfulness, correctness, safety.

### Benchmarks

- **MMLU**: multitask language understanding.
- **HumanEval**: code generation.
- **GSM8K**: math reasoning.
- **MT-Bench**: multi-turn dialogue.
- **AlpacaEval**: instruction following.

### Human preference

- **Win rate**: how often fine-tuned model preferred over baseline.
- **Side-by-side comparison**: human raters compare outputs.

## Best practices

### Data quality

- **Diverse instructions**: cover wide range of tasks.
- **High-quality responses**: accurate, helpful, safe.
- **Format consistency**: consistent input-output format.

### Avoiding overfitting

- **Early stopping**: monitor validation loss.
- **Regularization**: weight decay, dropout.
- **Data augmentation**: paraphrase instructions, vary formats.

### Catastrophic forgetting

Fine-tuning may degrade general capabilities. Mitigations:
- **Replay**: mix in general-domain data.
- **Lower LR**: gentler updates.
- **PEFT**: fewer parameters updated.

## Applications

### Task-specific models

- **Medical**: fine-tune on medical literature.
- **Legal**: fine-tune on legal documents.
- **Code**: fine-tune on code repositories.

### Style adaptation

- **Tone**: formal, casual, technical.
- **Format**: JSON, markdown, plain text.

### Domain adaptation

- **Company-specific**: internal documents, terminology.
- **Industry-specific**: finance, healthcare, education.

## Limitations

### Data requirements

Need high-quality instruction data — expensive to create.

### Generalization

May overfit to training instructions — poor on novel tasks.

### Catastrophic forgetting

May lose general capabilities — need careful training.

## Historical context

- **2018**: ULMFiT — discriminative fine-tuning.
- **2019**: GPT-2 — task-agnostic fine-tuning.
- **2020**: GPT-3 — few-shot learning reduces need for fine-tuning.
- **2022**: InstructGPT — RLHF for instruction following.
- **2023**: Alpaca, Vicuna — open instruction-tuned models.
- **Present**: SFT standard for adapting foundation models.

## References within the treatise

Ouyang et al. (2022) InstructGPT; Wei et al. (2022) instruction tuning; Hu et al. (2022) LoRA; Wang et al. (2023) Self-Instruct; Taori et al. (2023) Alpaca; Houlsby et al. (2019) adapters.

---

## Formal framework

Supervised fine-tuning (SFT) adapts a pretrained model `p_θ` to follow instructions by minimizing the negative log-likelihood on instruction-response pairs:

```
L_SFT = -(1/N) Σ_{i=1}^{N} Σ_{t∈response_i} log p_θ(y_t | instruction_i, y_{<t})
```

The critical detail: **loss is computed only on response tokens**, not on the instruction/prompt tokens. This teaches the model to generate appropriate responses conditioned on instructions, without learning to predict the instructions themselves. In practice, this is implemented via attention masks that zero out prompt-token losses.

### Data format

Standard SFT data is a list of `{instruction, input, output}` or `{messages: [{role, content}]}`. The chat template serializes this into a single string:

```
<|im_start|>system\n{system}<|im_end|>\n
<|im_start|>user\n{instruction}<|im_end|>\n
<|im_start|>assistant\n{output}<|im_end|>
```

The exact template must match what the base model saw during any prior alignment — mismatched templates degrade performance.

## Instruction tuning at scale

Wei et al. (2022) showed that fine-tuning on ~60 diverse NLP tasks with natural-language instructions produces zero-shot generalization to unseen tasks. Key findings:

- **Diversity > volume**: 60 well-chosen tasks beat thousands of redundant examples.
- **Natural language instructions**: "Classify this review as positive or negative" generalizes better than rigid formats.
- **Scaling**: instruction-tuned models improve with more diverse instruction data, but with diminishing returns.

### Modern instruction datasets

- **FLAN** (Google): thousands of tasks reformatted as instructions.
- **Dolly** (Databricks): 15k human-written instruction-response pairs.
- **Alpaca** (Stanford): 52k GPT-3.5-generated examples — showed synthetic data viability.
- **Self-Instruct** (Wang et al.): bootstrapping instruction data from the model itself.
- **OpenAssistant**: crowdsourced human conversations.
- **LIMA** (Zhou et al.): "less is more" — 1k carefully curated examples match GPT-4-level instruction following on some evals.

## Parameter-efficient fine-tuning (PEFT)

Full fine-tuning updates all `N` parameters — expensive for large models. PEFT methods update a small subset:

### LoRA (Low-Rank Adaptation)

Freeze pretrained weights `W ∈ R^{d×k}`; learn low-rank update `ΔW = BA` where `B ∈ R^{d×r}`, `A ∈ R^{r×k}`, `r << min(d,k)`:

```
W' = W + BA·(α/r)
```

Only `B` and `A` are trained — typically <1% of parameters. At inference, `BA` can be merged into `W` (no overhead) or kept separate (easy swapping of adapters). LoRA rank `r=8–64` works for most tasks; `α` scales the update magnitude.

### Adapters

Insert small bottleneck modules `h → down(W_d) → act → up(W_u) → h` into each layer, where `W_d ∈ R^{d×r}`, `W_u ∈ R^{r×d}` with `r ~ 64–256`. Only adapter weights train. More parameters than LoRA but sometimes better quality.

### Prefix tuning / prompt tuning

Learn continuous "soft prompts" prepended to keys/values (prefix) or embeddings (prompt tuning). Very few parameters but limited expressiveness.

## Training hyperparameters

| Parameter | Typical value | Notes |
|---|---|---|
| Learning rate | 1e-5 to 2e-5 | Lower than pretraining; too high causes catastrophic forgetting |
| Epochs | 1–3 | More epochs → overfitting on small datasets |
| Batch size | 32–128 | Larger batches more stable but need LR tuning |
| Warmup | 3–10% of steps | Prevents early divergence |
| Weight decay | 0.01–0.1 | Regularization |
| Max sequence length | 2048–8192 | Must cover instruction+response |

### Full vs. LoRA comparison

| Aspect | Full FT | LoRA |
|---|---|---|
| Parameters updated | 100% | ~0.1–1% |
| Memory | High (optimizer states for all params) | Low (only adapter states) |
| Quality | Slightly better on complex tasks | Within 1–3% of full on most tasks |
| Flexibility | One model per task | Swap adapters on shared base |
| Catastrophic forgetting | Higher risk | Lower risk (frozen base) |

## Data collection strategies

### Human-written

Highest quality but expensive. Used for flagship models (GPT-4, Claude) where safety and nuance matter.

### LLM-generated

Use a stronger model (e.g., GPT-4) to generate instruction-response pairs. Scaled Alpaca showed this works; quality depends on generator and filtering.

### Hybrid

Human-written seeds + LLM expansion + human filtering — balances quality and scale.

### Self-instruct / bootstrapping

Model generates its own instructions, filters for quality/diversity, fine-tunes on the result. Risk: self-reinforcing biases.

## Evaluation

- **Automated**: perplexity on held-out instruction data, task-specific metrics (accuracy, BLEU, ROUGE).
- **Benchmarks**: MMLU, HumanEval, GSM8K, MT-Bench, AlpacaEval.
- **Human preference**: pairwise comparison vs. baseline — gold standard but expensive.

## Best practices

1. **Quality over quantity**: 1k excellent examples > 100k noisy ones.
2. **Diverse instructions**: cover reasoning, coding, creative writing, factual QA, safety refusals.
3. **Loss masking**: ensure prompt tokens don't contribute to loss.
4. **Validation split**: hold out 5–10% for early stopping.
5. **Catastrophic forgetting**: mix in some pretraining-style data or use lower LR.

## Exercises

1. Implement loss masking for instruction tuning: given token IDs and labels, zero out prompt-token losses.
2. Compare LoRA vs. full fine-tuning on a small task: measure quality, memory, and training time.
3. Design an instruction dataset for a specific domain (e.g., medical QA) — what sources, what format, what size?
4. Explain why SFT alone doesn't produce a helpful assistant — what does RLHF/DPO add?

## Further reading

Ouyang et al. (2022) InstructGPT; Wei et al. (2022) instruction tuning; Hu et al. (2022) LoRA; Houlsby et al. (2019) adapters; Wang et al. (2023) Self-Instruct; Taori et al. (2023) Alpaca; Zhou et al. (2023) LIMA.

## LoRA in depth: math and practice

LoRA's key insight: weight updates during fine-tuning have low intrinsic rank. Instead of learning `ΔW ∈ R^{d×k}` directly, factor it:

```
ΔW = (α/r) · B A
```

where `B ∈ R^{d×r}`, `A ∈ R^{r×k}`, and `r` is the rank (typically 8–64). The scaling factor `α/r` keeps the update magnitude consistent across ranks.

### Why it works

- **Parameter efficiency**: for `d=k=4096, r=16`, LoRA trains `2·4096·16 = 131k` params vs. `16.7M` for full update — 128× fewer.
- **No inference overhead**: `BA` can be merged into `W` post-training, producing a standard model.
- **Modularity**: multiple LoRA adapters can be trained on different tasks and swapped at inference — one base model serves many specialized versions.
- **Preservation**: frozen base weights prevent catastrophic forgetting of pretraining knowledge.

### Practical considerations

- **Which layers?** Apply LoRA to attention projections (`q`, `k`, `v`, `o`) and optionally MLP layers; some find attention-only sufficient.
- **Rank selection**: `r=8` for simple tasks, `r=64` for complex reasoning; higher rank → closer to full fine-tuning but more params.
- **Alpha scaling**: `α=2r` is common; higher `α` = stronger adaptation.
- **Learning rate**: LoRA typically uses higher LR (1e-4 to 3e-4) than full FT since fewer params need bigger steps.

## Catastrophic forgetting and mitigation

Fine-tuning on narrow data can degrade general capabilities. Mitigations:

- **Replay**: mix pretraining-style data (e.g., 10% general text) into SFT batches.
- **Lower LR + fewer epochs**: gentler updates preserve more pretrained knowledge.
- **LoRA/PEFT**: frozen base weights inherently resist forgetting.
- **Elastic weight consolidation**: penalize changes to important weights (complex, rarely used in LLMs).

## Domain adaptation case study

Adapting a general LLM to medical QA:

1. **Data**: 5k medical QA pairs (human-written or LLM-generated + expert review).
2. **Format**: instruction-response with medical context.
3. **Method**: LoRA `r=32` on attention layers, LR `2e-4`, 2 epochs.
4. **Eval**: held-out medical QA accuracy + general capability retention (MMLU subset).
5. **Result**: medical accuracy improves 15–25%; general capability drops <2%.

This is the standard recipe for domain adaptation: small high-quality dataset + PEFT + careful eval.

## Exercises (continued)

5. Implement LoRA for a toy transformer: freeze base weights, add low-rank adapters, verify only adapter params update.
6. Measure catastrophic forgetting: fine-tune on task A, evaluate on task B before/after; test replay mitigation.
7. Design an SFT dataset for code generation: what languages, what difficulty, what format, what size?

## Closing synthesis

SFT is where foundation models become assistants. It teaches the chat format, instruction following, and task-specific behaviors that pretraining alone doesn't produce. The art is in data quality and diversity — a small well-curated dataset often beats a large noisy one. PEFT methods like LoRA make SFT practical for organizations that can't afford full fine-tuning of 70B+ models.

## Appendix A: The SFT Objective in Detail

SFT minimizes token-level cross-entropy over assistant-generated tokens only:

L_SFT = −(1/Σ_i m_i) Σ_i m_i · log p_θ(y_i | x, y_{<i})

where x is the instruction/context, y is the target response, and m_i ∈ {0,1} masks out prompt tokens so the loss never penalizes the model for the user's text. Three implementation details matter:

1. **Packing.** Multiple examples are concatenated into one sequence with a block-diagonal attention mask (or position_ids reset) so examples don't attend to each other. Packing improves throughput ~3–5× but requires correct masking or you silently train cross-example dependencies.
2. **Sequence length.** Most SFT data fits in 2k–8k tokens; longer examples need truncation strategies that keep the answer intact (truncate the prompt, not the response).
3. **Loss weighting.** Some recipes upweight the final answer tokens or downweight boilerplate like "Sure, here is..." — effective but easy to over-tune.

Worked example: a dataset of 100k examples averaging 1,500 tokens each contains ~150M tokens. At a global batch of 64 sequences × 4k packed tokens ≈ 256k tokens/step, one epoch is ~600 steps — small enough that LR choice dominates data quantity in determining quality.

## Appendix B: LoRA Mathematics

LoRA (Hu et al., 2022) freezes W₀ ∈ R^{d×k} and trains a low-rank update ΔW = BA where B ∈ R^{d×r}, A ∈ R^{r×k}, r ≪ min(d,k):

h = W₀ x + (α/r) B A x

The α/r scaling normalizes the update magnitude so α can be tuned independently of rank. Typical r ∈ {8, 16, 32, 64}; α often = 2r. Trainable parameters drop from d·k to r(d+k): for a 4096×4096 matrix with r=16, that's 16.8M → 131k parameters (~0.8%).

Initialization matters: A ~ N(0, σ²), B = 0, so ΔW = 0 at step 0 and training begins from the base model exactly. Gradients flow to both A and B because dL/dA ∝ B^T(...) is nonzero once B leaves zero — but B's gradient is zero at init, so B moves first, then A follows.

### Where to apply adapters

Common practice targets all attention projections (q, k, v, o) plus optionally the FFN (gate, up, down). Applying to attention-only is the cheapest config; FFN inclusion adds ~2/3 more parameters and often helps reasoning-heavy tasks. Ablation on your own task beats default advice.

## Appendix C: Failure Modes

- **Catastrophic forgetting**: narrow-domain SFT degrades general ability; mitigations are replay mixing (10–30% general data), lower LR, fewer epochs (1–3 typical), and LoRA (frozen base preserves more).
- **Format overfitting**: model learns the template but not the capability — always hold out a capability eval, not just format checks.
- **Echo/degeneration**: SFT on model-generated data without filtering amplifies artifacts; dedupe and quality-filter aggressively.
- **LR sensitivity**: too high → loss spikes and gibberish; too low → underfit with no visible signal. 1e-5–2e-4 for full FT, 1e-4–3e-4 for LoRA are common starting points, always with warmup + cosine decay.
- **Eval contamination**: SFT examples derived from benchmarks inflate scores; decontaminate by n-gram overlap.

## Appendix D: Further Exercises

8. For a transformer block with d_model=4096 and r=32, compute trainable params per adapted matrix (q_proj) and total across q,k,v,o,gate,up,down; express as % of a 7B model.
9. Derive ∂L/∂A and ∂L/∂B for LoRA and explain why B must be initialized to zero.
10. Design an experiment measuring forgetting: fine-tune on math SFT, then evaluate MMLU before/after across LR ∈ {5e-6, 2e-5, 1e-4}; predict the shape of the curve.
11. Implement token-level loss masking in PyTorch: given input_ids, labels with -100 for prompt positions, verify loss only over response tokens.

## Further Reading

- Hu, E. J., et al. (2022). LoRA: Low-rank adaptation of large language models. *ICLR*.
- Ouyang, L., et al. (2022). Training language models to follow instructions with human feedback. *NeurIPS* (InstructGPT — includes SFT stage).
- Chung, H. W., et al. (2024). Scaling instruction-finetuned language models. *JMLR* (Flan).
- Gudibande, A., et al. (2023). The false promise of imitating proprietary LLMs. *ICML*.
- Li, Y., et al. (2024). Sequence-level knowledge distillation. *EMNLP/EACL*.
- Dettmers, T., et al. (2023). QLoRA: Efficient finetuning of quantized LLMs. *NeurIPS*.

## Instruction data design principles

### Diversity dimensions

- **Task type**: reasoning, coding, creative writing, factual QA, summarization, translation, safety refusals.
- **Difficulty**: easy (single-step) to hard (multi-step reasoning, ambiguous requests).
- **Format**: single-turn, multi-turn, with/without context, structured output (JSON, code).
- **Style**: concise vs. detailed, formal vs. casual, technical vs. accessible.

### Quality criteria

- **Correctness**: responses must be factually accurate and logically sound.
- **Helpfulness**: responses should address the actual user need, not just be plausible.
- **Safety**: refuse harmful requests appropriately; don't over-refuse benign ones.
- **Consistency**: maintain persona, facts, and tone across turns.

### Common data pitfalls

- **Template artifacts**: all examples follow same format → model overfits to format, not substance.
- **Length bias**: longer responses in training → model learns verbosity regardless of quality.
- **Self-reinforcement**: LLM-generated data amplifies model's existing biases.
- **Distribution shift**: training data doesn't match deployment distribution → poor generalization.

## Training dynamics and diagnostics

- **Loss curves**: SFT loss should decrease smoothly; spikes indicate bad batches or LR too high.
- **Overfitting**: training loss decreases but validation loss plateaus or increases — reduce epochs, add dropout, or increase data diversity.
- **Catastrophic forgetting**: general capabilities degrade — mix in pretraining-style data or use lower LR.
- **Mode collapse**: model converges to narrow response distribution — increase data diversity, lower LR.

## Evaluation methodology

### Automated metrics

- **Perplexity**: on held-out instruction data — lower is better but doesn't capture helpfulness.
- **Task-specific**: accuracy (classification), BLEU/ROUGE (generation), pass@k (code).
- **Benchmarks**: MMLU, HumanEval, GSM8K, MT-Bench, AlpacaEval.

### Human evaluation

- **Pairwise comparison**: model A vs. model B on same prompts — gold standard but expensive.
- **Likert scale**: rate responses 1–5 on helpfulness, accuracy, safety.
- **A/B testing**: deploy variants, measure user satisfaction/engagement.

### Red-teaming

Adversarial testing for jailbreaks, bias, harmful outputs — essential before deployment.

## PEFT method comparison

| Method | Params updated | Memory | Quality | Flexibility |
|---|---|---|---|---|
| Full FT | 100% | High | Best | One model per task |
| LoRA | ~0.1–1% | Low | Within 1–3% | Swap adapters |
| Adapters | ~1–5% | Medium | Good | Modular |
| Prefix tuning | <0.1% | Very low | Limited | Task-specific prefixes |
| Prompt tuning | <0.1% | Very low | Limited | Soft prompts |

## Production deployment considerations

- **Latency**: LoRA adapters add minimal inference overhead; full FT requires separate model per task.
- **Storage**: LoRA adapters are ~10–100MB vs. ~100GB for full model copies.
- **Updates**: LoRA enables rapid iteration — train new adapter, deploy without retraining base.
- **Safety**: fine-tuned models can bypass safety training — test thoroughly before deployment.

## Exercises (final set)

8. Implement a simple instruction dataset: 100 examples across 5 task types; measure diversity metrics.
9. Compare LoRA vs. full FT on a domain-specific task: quality, memory, training time, catastrophic forgetting.
10. Design an evaluation suite for a customer-service chatbot: automated metrics + human eval + red-teaming.
11. Given a model that overfits after 2 epochs, diagnose and propose three fixes.

## Closing synthesis

SFT is the bridge between pretraining and deployment. It transforms a text predictor into a task-following assistant through instruction tuning on carefully curated data. The key insight: quality and diversity of instruction data matter more than quantity — a small well-designed dataset can outperform a large noisy one. PEFT methods make SFT accessible to organizations that can't afford full fine-tuning of frontier models.
