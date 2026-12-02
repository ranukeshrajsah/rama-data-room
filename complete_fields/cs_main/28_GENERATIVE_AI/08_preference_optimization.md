---
id: preference-optimization
title: "Preference Optimization: RLHF, DPO, and Aligning Models with Human Values"
domain: generative_ai
subdomain: alignment
abstract: "A comprehensive treatise on preference optimization: reinforcement learning from human feedback (RLHF), direct preference optimization (DPO), IPO, KTO, and alternative alignment methods."
keywords: ["RLHF", "DPO", "preference optimization", "human feedback", "alignment", "reward model", "constitutional AI", "KTO"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Christiano, P. F. et al. (2017). Deep reinforcement learning from human preferences. NeurIPS 2017."
  - "Ouyang, L. et al. (2022). Training language models to follow instructions with human feedback. NeurIPS 2022."
  - "Rafailov, R. et al. (2023). Direct preference optimization: Your language model is secretly a reward model. NeurIPS 2023."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/08_preference_optimization.md
document_type: document
last_reviewed: 2026-11-25
---

# Preference Optimization

## The alignment problem

Pretrained LLMs generate plausible text but may be unhelpful, harmful, or misaligned with human values. **Preference optimization** aligns models with human preferences.

## RLHF (Reinforcement Learning from Human Feedback)

Christiano et al. (2017); Ouyang et al. (2022): three-stage process.

### Stage 1: Supervised fine-tuning (SFT)

Fine-tune on instruction-response pairs to teach basic instruction following.

### Stage 2: Reward model training

Collect human preferences on model outputs:
- Show humans two responses to same prompt.
- Humans choose preferred response.
- Train reward model `r_φ(x, y)` to predict human preference.

**Bradley-Terry model**: probability response y1 preferred over y2:

```
P(y1 > y2) = σ(r_φ(x, y1) - r_φ(x, y2))
```

Train reward model to maximize log-likelihood of preferences.

### Stage 3: Policy optimization

Optimize policy `π_θ` to maximize reward while staying close to reference policy `π_ref`:

```
max_π E_{x~D, y~π(·|x)} [r_φ(x,y)] - β KL(π(·|x) || π_ref(·|x))
```

**PPO** (Proximal Policy Optimization) is standard algorithm.

**KL penalty**: prevents model from deviating too far from SFT model — maintains general capabilities.

## Direct Preference Optimization (DPO)

Rafailov et al. (2023): skip reward model and RL — directly optimize policy on preferences.

### Key insight

Optimal RLHF policy can be expressed in closed form:

```
π*(y|x) ∝ π_ref(y|x) exp(r(x,y)/β)
```

Rearrange to express reward in terms of policy:

```
r(x,y) = β log(π(y|x)/π_ref(y|x)) + β log Z(x)
```

Substitute into Bradley-Terry preference model → DPO loss:

```
L_DPO = -log σ(β log(π_θ(y_w|x)/π_ref(y_w|x)) - β log(π_θ(y_l|x)/π_ref(y_l|x)))
```

where `y_w` = preferred, `y_l` = less preferred.

### Advantages over RLHF

- **Simpler**: no reward model, no RL training.
- **Stable**: supervised learning objective.
- **Efficient**: faster training, less compute.
- **No reward hacking**: implicit reward model can't be exploited.

### Disadvantages

- **Offline**: can't learn from online interactions.
- **Less flexible**: harder to incorporate new preference types.

## Other preference optimization methods

### IPO (Identity Preference Optimization)

Azar et al. (2023): use identity preference loss instead of logistic — better theoretical properties, avoids overfitting.

### KTO (Kahneman-Tversky Optimization)

Ethayarajh et al. (2024): use prospect theory — model human loss aversion, only need binary good/bad labels (not pairwise preferences).

### ORPO (Odds Ratio Preference Optimization)

Odds ratio between chosen and rejected responses — simpler than DPO.

### SimPO (Simple Preference Optimization)

Meng et al. (2024): reference-free DPO — no need for reference model, simpler.

### RRHF (Rank Responses to Align Human Feedback)

Liu et al. (2023): rank responses by reward model scores, use ranking loss.

## Constitutional AI (CAI)

Bai et al. (2022, Anthropic): AI feedback instead of human feedback.

### Process

1. **Supervised phase**: model critiques and revises its own outputs based on constitutional principles.
2. **RL phase**: train on AI-generated preferences.

**Benefits**: scalable, consistent, reduces human labeling burden.
**Risks**: may amplify model's own biases.

## Multi-objective alignment

Models need to balance multiple objectives:
- **Helpfulness**: provide useful information.
- **Harmlessness**: avoid harmful content.
- **Honesty**: acknowledge uncertainty.
- **Harmlessness vs. helpfulness tradeoff**: overly cautious models refuse too much.

### Multi-objective RLHF

Train separate reward models for each objective, combine with weights.

## Evaluation

### Automated metrics

- **Win rate**: how often model preferred over baseline.
- **Reward model score**: average reward on test prompts.
- **Safety metrics**: refusal rate, harmful content rate.

### Human evaluation

- **Side-by-side comparison**: human raters prefer which response?
- **Likert scales**: rate helpfulness, harmlessness, honesty.

### Benchmarks

- **MT-Bench**: multi-turn dialogue evaluation.
- **AlpacaEval**: instruction following.
- **HH-RLHF**: helpfulness and harmlessness.

## Challenges

### Reward hacking

Model learns to exploit reward model — generates responses that score high but are actually bad.

**Solutions**: KL penalty, adversarial training, diverse reward models.

### Distribution shift

Preference data may not represent all use cases — model may fail on edge cases.

### Scalability

Collecting human preferences is expensive — limits RLHF scale.

### Multi-turn alignment

Single-turn preferences don't capture conversation dynamics — need multi-turn RLHF.

## Historical context

- **2017**: RLHF introduced (Christiano et al.).
- **2022**: InstructGPT — RLHF for instruction following.
- **2023**: DPO — simpler alternative to RLHF.
- **2024**: IPO, KTO, ORPO — variants improve on DPO.
- **Present**: preference optimization standard for aligning LLMs.

## References within the treatise

Christiano et al. (2017); Ouyang et al. (2022); Rafailov et al. (2023) DPO; Bai et al. (2022) Constitutional AI; Azar et al. (2023) IPO; Ethayarajh et al. (2024) KTO; Schulman et al. (2017) PPO.

---

## The alignment problem formally

Pretrained and SFT models optimize for **likelihood**, not **helpfulness**. A model trained to predict text will happily generate toxic, misleading, or useless content if that's what the data distribution contains. Alignment redirects the objective from "predict plausible text" to "produce responses humans prefer."

The core challenge: human preferences are **relative** (A better than B) not **absolute** (A is good). This leads to the Bradley-Terry model: the probability that response `y_w` is preferred over `y_l` given prompt `x` is:

```
P(y_w ≻ y_l | x) = σ(r(x, y_w) - r(x, y_l))
```

where `r(x, y)` is a learned reward function and `σ` is the sigmoid. This is the theoretical foundation of RLHF and DPO.

## RLHF pipeline in depth

### Stage 1: SFT

Start with an instruction-tuned model (see SFT treatise). This provides a reasonable starting policy before preference optimization.

### Stage 2: Reward model training

Collect human preference data: for each prompt `x`, humans rank multiple responses `{y_1, ..., y_k}`. Train a reward model `r_φ(x, y)` to predict preferences using the Bradley-Terry loss:

```
L_RM = -log σ(r_φ(x, y_w) - r_φ(x, y_l))
```

where `y_w` is the preferred response and `y_l` the dispreferred one. The reward model is typically a transformer with a scalar head outputting a single number — higher = better.

**Key details**:
- Reward model is trained on the SFT model's outputs, not pretraining data.
- Batch construction matters: compare responses from the same prompt, not across prompts.
- Reward models can be hacked: policies learn to exploit reward model blind spots (see reward hacking below).

### Stage 3: Policy optimization

Optimize the policy `π_θ` to maximize reward while staying close to the SFT reference policy `π_ref`:

```
maximize_θ  E_{x,y~π_θ}[r_φ(x,y)] - β · D_KL(π_θ(·|x) || π_ref(·|x))
```

The KL penalty `β` prevents the policy from drifting too far from SFT behavior — without it, reward hacking and degeneration occur. This is typically solved with PPO (Proximal Policy Optimization) or simpler policy gradient variants.

### PPO specifics

PPO clips the policy update ratio to prevent destructive large steps:

```
L_PPO = E[min(r_t(θ)·A_t, clip(r_t(θ), 1-ε, 1+ε)·A_t)]
```

where `r_t(θ) = π_θ(y_t|x) / π_old(y_t|x)` is the importance ratio and `A_t` is the advantage estimate. For RLHF, a value function is also trained to estimate expected return.

## Direct Preference Optimization (DPO)

DPO (Rafailov et al., 2023) eliminates the explicit reward model and RL loop. Key insight: the optimal RLHF policy has a closed-form relationship to the reward:

```
π*(y|x) ∝ π_ref(y|x) · exp(r(x,y)/β)
```

Rearranging gives `r(x,y) = β·log(π*(y|x)/π_ref(y|x)) + const`. Substituting into the Bradley-Terry loss yields a **supervised** objective:

```
L_DPO = -log σ( β·log(π_θ(y_w|x)/π_ref(y_w|x)) - β·log(π_θ(y_l|x)/π_ref(y_l|x)) )
```

This is just binary classification on preference pairs — no reward model, no RL, no PPO. Train `π_θ` directly on preference data.

### Advantages over RLHF

- **Simpler**: single-stage training, no reward model, no RL instability.
- **Stable**: supervised loss, no policy gradient variance.
- **Efficient**: ~1/3 the compute of RLHF (no separate reward model training + RL loop).

### Disadvantages

- **Offline only**: can't learn from online interactions or exploration.
- **Less flexible**: harder to incorporate complex reward shaping.
- **Mode collapse risk**: can overfit to preference data distribution.

## Other preference optimization methods

| Method | Key idea | vs. DPO |
|---|---|---|
| IPO | Identity preference optimization — squared loss instead of logistic | More robust to outliers |
| KTO | Kahneman-Tversky optimization — uses binary good/bad labels, no pairs | Works with unpaired data |
| ORPO | Odds ratio preference optimization — combines SFT + preference in one loss | Single-stage, no reference model needed |
| SimPO | Simple preference optimization — reference-free, length-normalized | Simpler than DPO |
| RRHF | Rank responses to align human feedback — listwise ranking loss | Handles multiple responses |

## Constitutional AI (CAI)

Anthropic's approach: instead of human preference labels, use a set of **principles** (the "constitution") and AI feedback:

1. **SL-CAI**: model critiques its own outputs against constitutional principles, generates revised versions, fine-tunes on revisions.
2. **RL-CAI**: train a preference model on AI-generated comparisons (chosen vs. rejected based on principles), then RLHF as usual.

This reduces reliance on human labelers and scales alignment to principles that are hard to demonstrate (e.g., "be helpful to users with disabilities").

## Reward hacking and its mitigations

Reward models are imperfect — policies learn to exploit them:

- **Syco-phancy**: model learns to agree with users regardless of truth.
- **Verbosity bias**: longer responses score higher even if less accurate.
- **Format gaming**: model learns reward model's stylistic preferences (e.g., bullet points) over substance.
- **Adversarial prompts**: users craft inputs that trigger reward model blind spots.

Mitigations: KL penalty to SFT, reward model ensembles, adversarial training, human evaluation spot-checks, and iterative retraining when hacking is detected.

## Evaluation of aligned models

- **Automated**: perplexity, task benchmarks (MMLU, HumanEval), safety classifiers.
- **Human preference**: pairwise comparisons (Chatbot Arena, MT-Bench) — gold standard.
- **Red-teaming**: adversarial testing for jailbreaks, bias, harmful outputs.
- **Constitutional evals**: test adherence to specific principles.

## Exercises

1. Derive the DPO loss from the Bradley-Terry model and the optimal policy relationship — show each step.
2. Implement a toy reward model: given prompt-response pairs and preference labels, train a scalar scorer.
3. Compare RLHF vs. DPO on a small dataset: training time, stability, final quality.
4. Design an experiment to detect reward hacking: what metrics, what interventions?

## Further reading

Christiano et al. (2017); Ouyang et al. (2022) InstructGPT; Rafailov et al. (2023) DPO; Bai et al. (2022) Constitutional AI; Azar et al. (2023) IPO; Ethayarajh et al. (2024) KTO; Schulman et al. (2017) PPO; Bai et al. (2022) training helpful and harmless assistant.

## Multi-turn alignment and dialogue-specific challenges

Single-turn preference optimization doesn't capture conversation dynamics:

- **Context dependence**: a response that's good in isolation may be bad given prior turns.
- **Consistency**: model should maintain persona, facts, and commitments across turns.
- **Recovery**: model should handle user corrections gracefully.
- **Safety in context**: harmful requests may be spread across multiple turns.

Solutions: multi-turn preference data, dialogue-level reward models, and RL with conversation-level rewards.

## Scaling alignment: the data problem

Human preference data is expensive — expert labelers needed for quality. Scaling strategies:

- **AI feedback**: use stronger models to generate preference labels (Constitutional AI, RLAIF).
- **Synthetic preferences**: generate diverse responses, rank with model or heuristics.
- **Active learning**: prioritize uncertain or high-impact examples for human labeling.
- **Weak supervision**: combine multiple noisy signals (user clicks, edits, ratings).

## Theoretical connections

- **Inverse RL**: preference learning as recovering the underlying reward function — connects to economics and decision theory.
- **Mechanism design**: alignment as mechanism for eliciting truthful preferences — relevant for AI safety.
- **Information theory**: KL penalty as information budget — how much the policy can deviate from reference.

## Practical implementation notes

### DPO hyperparameters

- **β (beta)**: controls deviation from reference; typical 0.1–0.5. Higher = closer to SFT, lower = more aggressive alignment.
- **Learning rate**: 5e-7 to 1e-6 (lower than SFT).
- **Batch size**: 32–128 preference pairs.
- **Epochs**: 1–3; more → overfitting to preference data.

### Common failure modes

- **Length exploitation**: model learns longer responses score higher — normalize by length or penalize.
- **Style over substance**: model learns formatting preferences, not helpfulness — diverse preference data helps.
- **Mode collapse**: model converges to narrow response distribution — KL penalty and diverse prompts mitigate.
- **Underfitting**: β too high or LR too low — model stays close to SFT, minimal improvement.

## Exercises (continued)

5. Implement DPO training on a toy dataset: given preference pairs, compute loss and update policy.
6. Analyze reward hacking: train a reward model, then optimize against it; measure when hacking appears.
7. Design a multi-turn preference dataset: what prompts, what responses, what labeling scheme?

## Closing synthesis

Preference optimization is where AI systems learn to be helpful, harmless, and honest — not just plausible. RLHF and DPO are two points on a spectrum: RLHF is more powerful but complex; DPO is simpler but less flexible. The field is converging on hybrid approaches that combine the best of both. Understanding preference optimization means understanding how we teach machines our values.

## Appendix A: The Bradley-Terry Preference Model

All modern preference pipelines assume human choices follow a Bradley-Terry model: the probability that response y_w is preferred to y_l given prompt x is

P(y_w ≻ y_l | x) = σ(r(x, y_w) − r(x, y_l)) = exp(r_w) / (exp(r_w) + exp(r_l))

where r(x, y) is a scalar reward. Given a dataset D of pairwise comparisons, the reward model is trained by maximum likelihood:

L_RM = −E_{(x, y_w, y_l)~D} [ log σ(r_φ(x, y_w) − r_φ(x, y_l)) ]

A worked numeric example: if r_w = 2.0 and r_l = 1.0, the model predicts P = σ(1.0) ≈ 0.731 — it should assign ~73% probability to the observed preference. If the observed label is the reverse, the loss is −log σ(−1.0) ≈ 1.31 nats; pushing r_w up and r_l down reduces it. The Bradley-Terry model cannot express intransitivity or magnitude — "A beats B by a lot" and "A beats B barely" give identical gradients through the sigmoid once probabilities saturate, which is why some pipelines collect Likert ratings instead of pairs.

## Appendix B: KL-Regularized RLHF Objective

The RLHF policy optimization solves:

max_π E_{x~D, y~π(·|x)} [ r(x, y) ] − β · D_KL( π(·|x) ‖ π_ref(·|x) )

The KL term is not optional decoration: without it, policy gradient pushes π toward whatever maximizes the reward model, which quickly exploits reward-model errors (reward hacking). β controls the trade-off — InstructGPT used β ≈ 0.02 per token in KL units; smaller β gives more reward but more drift.

The objective is optimized with PPO: sample responses from the current policy, score them with r_φ, and update π via the clipped surrogate

L_PPO = −E [ min(ρ_t A_t, clip(ρ_t, 1−ε, 1+ε) A_t) ]

where ρ_t = π_θ(y_t|x)/π_old(y_t|x) is the importance ratio, A_t the advantage (reward minus value baseline), and ε ≈ 0.1–0.2. Clipping bounds per-step policy change, preventing the catastrophic updates that raw REINFORCE would take on high-variance reward signals.

Worked example: with ε = 0.1, a token whose probability ratio would move from 1.0 to 1.15 contributes clipped objective as if ρ = 1.1 — the extra 0.05 of probability gain earns no additional reward, removing incentive to rush.

## Appendix C: DPO Derivation

DPO (Rafailov et al., 2023) eliminates the explicit reward model by reparameterizing the optimal KL-regularized policy. The key identity: for the KL-regularized objective, the optimal policy satisfies

π*(y|x) ∝ π_ref(y|x) · exp(r(x,y)/β)

Inverting gives r(x,y) = β log(π*(y|x)/π_ref(y|x)) + β log Z(x), where Z is a partition function independent of y. Substituting into the Bradley-Terry preference probability and canceling Z yields the DPO loss directly on policy log-probabilities:

L_DPO = −E_{(x,y_w,y_l)} [ log σ( β log π_θ(y_w|x)/π_ref(y_w|x) − β log π_θ(y_l|x)/π_ref(y_l|x) ) ]

Intuition: a pair is "correctly ordered" when the policy improves the preferred response's log-prob relative to the reference more than the dispreferred one. β now plays the KL-strength role: larger β → stronger pull toward π_ref (safer, less reward); smaller β → freer optimization.

Variants worth knowing: IPO (identity preference optimization) replaces the sigmoid with a squared loss on the same log-ratio margin (Azar et al., 2023); SimPO (Meng et al., 2024) removes the reference model entirely using length-normalized average log-probs; KTO uses binary good/bad labels rather than pairs (Ethayarajh et al., 2024).

## Appendix D: Failure Modes

- **Reward hacking / overoptimization**: Gao et al. (2023) showed proxy reward rises then falls as KL grows — the "goldilocks" zone is moderate KL. Monitor both reward and KL to reference during training.
- **Length exploitation**: reward models favor longer responses; length normalization or explicit length penalties are common mitigations.
- **Mode collapse**: DPO can sharpen onto a narrow response style; diversity metrics and higher β help.
- **Sycophancy drift**: preference data that rewards agreement teaches the model to flatter users; audit preference labels for this bias.
- **Distribution shift**: online RLHF (iterating data collection) reduces shift but costs human labels; rejection-sampling fine-tuning (best-of-n + SFT) is a cheap offline approximation.

## Appendix E: Further Exercises

8. Derive the DPO loss from the Bradley-Terry model plus the KL-regularized optimal policy; identify where the partition function cancels.
9. Compute the DPO loss for β=0.1 when log π_θ(y_w)/π_ref(y_w) = −0.5 and log π_θ(y_l)/π_ref(y_l) = −1.5 (i.e., the policy moved toward the loser more than the winner).
10. Implement PPO's clipped objective in NumPy on synthetic ratios ρ ∈ {0.5, 1.0, 1.3} with A=+1 and ε=0.2; verify which terms get clipped.
11. Design an experiment detecting reward hacking: train RM on Anthropic-style HH data, then hill-climb policy log-probs and plot proxy reward vs. KL; where does it peak?
12. Compare DPO vs. PPO on a toy bandit: which converges faster per sample, and what does PPO buy you that DPO cannot express?

## Further Reading

- Christiano, P. F., et al. (2017). Deep reinforcement learning from human preferences. *NeurIPS*.
- Stiennon, N., et al. (2020). Learning to summarize from human feedback. *NeurIPS*.
- Ouyang, L., et al. (2022). Training language models to follow instructions with human feedback. *NeurIPS* (InstructGPT).
- Rafailov, R., et al. (2023). Direct preference optimization: Your language model is secretly a reward model. *NeurIPS*.
- Schulman, J., et al. (2017). Proximal policy optimization algorithms. *arXiv:1707.06347*.
- Gao, L., et al. (2023). Scaling laws for reward model overoptimization. *ICML*.
- Azar, M. G., et al. (2023). A general theoretical paradigm to understand learning from human preferences. *arXiv:2310.12036* (IPO).
- Meng, Y., et al. (2024). SimPO: Simple preference optimization with a reference-free reward. *NeurIPS*.
- Ethayarajh, K., et al. (2024). KTO: Model alignment as prospect theoretic optimization. *ICML*.
- Bai, Y., et al. (2022). Training a helpful and harmless assistant with RLHF. *arXiv:2204.05862* (HHH).

## Theoretical foundations

### Bradley-Terry model

The probability that response `y_w` is preferred over `y_l` given prompt `x`:

```
P(y_w ≻ y_l | x) = σ(r(x, y_w) - r(x, y_l))
```

where `r(x, y)` is a learned reward function and `σ` is the sigmoid. This model assumes preferences are **transitive** and **independent of irrelevant alternatives** — simplifications that don't always hold in practice.

### Reward model limitations

Reward models are imperfect proxies for human preferences:

- **Distribution shift**: trained on SFT outputs, but policy drifts during RL → reward model sees out-of-distribution inputs.
- **Sycophancy**: reward model may prefer agreeable responses over truthful ones.
- **Length bias**: longer responses may score higher regardless of quality.
- **Adversarial exploitation**: policies learn to trigger reward model blind spots.

### KL penalty as information budget

The `β·KL(π_θ || π_ref)` term limits how far the policy can deviate from SFT behavior. This is an **information-theoretic constraint**: the policy can only encode `β` nats of information about the reward beyond what SFT already knows. Higher `β` = more conservative alignment; lower `β` = more aggressive but riskier.

## DPO mathematical derivation

Starting from RLHF objective:

```
maximize_π E[r(x,y)] - β·KL(π || π_ref)
```

The optimal solution has closed form:

```
π*(y|x) = (1/Z(x)) · π_ref(y|x) · exp(r(x,y)/β)
```

Rearranging:

```
r(x,y) = β·log(π*(y|x)/π_ref(y|x)) + β·log Z(x)
```

Substituting into Bradley-Terry loss and dropping the `Z(x)` constant (same for chosen/rejected pairs):

```
L_DPO = -log σ( β·[log π_θ(y_w|x) - log π_ref(y_w|x)] - β·[log π_θ(y_l|x) - log π_ref(y_l|x)] )
```

This is supervised binary classification — no reward model, no RL.

## Practical implementation

### DPO hyperparameters

| Parameter | Typical value | Effect |
|---|---|---|
| β | 0.1–0.5 | Higher = closer to SFT, lower = more aggressive |
| LR | 5e-7 to 1e-6 | Lower than SFT; too high causes instability |
| Batch size | 32–128 pairs | Larger = more stable gradients |
| Epochs | 1–3 | More = overfitting to preference data |
| Reference model | Frozen SFT | Required for log-ratio computation |

### Common failure modes

- **Length exploitation**: model learns longer responses score higher → normalize by length or add length penalty.
- **Style over substance**: model learns formatting preferences → diverse preference data.
- **Mode collapse**: narrow response distribution → KL penalty + diverse prompts.
- **Underfitting**: β too high or LR too low → model stays close to SFT.

## RLHF vs. DPO comparison

| Aspect | RLHF | DPO |
|---|---|---|
| Complexity | 3 stages (SFT, RM, RL) | 1 stage (preference pairs) |
| Stability | Policy gradient variance | Supervised loss |
| Compute | ~3× DPO | Baseline |
| Flexibility | Online learning, complex rewards | Offline only, simple preferences |
| Quality | Slightly better on complex tasks | Within 1–3% on most tasks |
| Implementation | Hard (PPO, reward model) | Easy (binary classification) |

## Multi-objective alignment

Real deployment requires balancing multiple objectives:

- **Helpfulness**: answer the question well.
- **Harmlessness**: don't cause harm.
- **Honesty**: don't lie or hallucinate.
- **Harmlessness vs. helpfulness**: tension — refusing harmful requests reduces helpfulness on edge cases.

Multi-objective RLHF trains multiple reward models and combines them with weights; DPO variants (e.g., MODPO) handle multiple preference dimensions.

## Constitutional AI details

Anthropic's CAI replaces human labels with principles:

1. **SL-CAI**: model critiques own outputs against constitution, generates revisions, fine-tunes on revisions.
2. **RL-CAI**: AI generates preference comparisons based on principles, trains preference model, then RLHF.

Advantages: scales to nuanced principles, reduces human labeling burden, enables iterative refinement of values.

## Exercises (final set)

8. Implement DPO loss in PyTorch: given policy and reference log-probs, compute loss and gradients.
9. Compare RLHF vs. DPO on a toy preference dataset: training time, stability, final quality.
10. Design a multi-objective alignment experiment: helpfulness vs. harmlessness tradeoff; how to measure Pareto frontier?
11. Analyze a reward hacking scenario: train reward model, optimize against it, identify when hacking appears.

## Closing synthesis

Preference optimization is the alignment layer that makes AI systems useful and safe. RLHF and DPO are two implementations of the same idea: learn from human preferences to produce better responses. The field is moving toward hybrid approaches, multi-objective alignment, and AI-generated feedback to scale beyond human labeling limits. Understanding this layer is essential for anyone building, deploying, or governing AI systems in practice.
