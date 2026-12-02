---
id: rlhf
title: "Reinforcement Learning from Human Feedback: Mechanics and Practice"
domain: generative_ai
subdomain: alignment
abstract: "A detailed treatise on RLHF: the reward modeling stage, PPO optimization, KL regularization, training dynamics, failure modes, and scaling considerations for aligning language models."
keywords: ["RLHF", "PPO", "reward model", "human feedback", "policy optimization", "KL divergence", "alignment"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Christiano, P. F. et al. (2017). Deep reinforcement learning from human preferences. NeurIPS 2017."
  - "Ouyang, L. et al. (2022). Training language models to follow instructions with human feedback. NeurIPS 2022."
  - "Schulman, J. et al. (2017). Proximal policy optimization algorithms. arXiv:1707.06347."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/09_rlhf.md
document_type: document
last_reviewed: 2026-11-25
---

# RLHF

## The RLHF pipeline

RLHF aligns language models with human preferences through three stages:

```
Pretrained LM → SFT → Reward Model → PPO → Aligned LM
```

1. **SFT**: supervised fine-tuning on demonstrations.
2. **Reward model**: learn human preferences as scalar reward.
3. **RL optimization**: maximize reward via PPO.

## Stage 1: Supervised fine-tuning

Train on high-quality instruction-response pairs. This initializes the policy to produce reasonable outputs — RLHF builds on this foundation.

**Purpose**: teach basic instruction following, establish reference policy `π_ref` for KL regularization.

## Stage 2: Reward model training

### Data collection

- Show humans a prompt and 2-4 candidate responses (sampled from SFT model).
- Humans rank responses by preference.
- Collect ~100k-1M comparisons for production models.

### Reward model architecture

Typically same architecture as policy model, with scalar output head:

```
r_φ(x, y) = scalar reward for response y to prompt x
```

### Training objective

Bradley-Terry preference model:

```
P(y_w ≻ y_l | x) = σ(r_φ(x, y_w) - r_φ(x, y_l))
```

where `y_w` = preferred, `y_l` = less preferred.

Minimize negative log-likelihood:

```
L = -log σ(r_φ(x, y_w) - r_φ(x, y_l))
```

**Practical details**:
- Initialize from SFT model.
- Add linear value head on top of transformer.
- Train on preference pairs.
- Reward model size often smaller than policy (e.g., 6B reward for 175B policy).

### Reward model limitations

- **Overfitting**: reward model may overfit to training preferences.
- **Distribution shift**: rewards may not generalize to policy's outputs during RL.
- **Reward hacking**: policy exploits reward model's weaknesses.

## Stage 3: Policy optimization with PPO

### RL formulation

Treat text generation as sequential decision process:
- **State**: prompt + generated tokens so far.
- **Action**: next token.
- **Reward**: `r_φ(x, y)` at end of sequence.
- **Policy**: `π_θ(y|x)` generates tokens autoregressively.

### Objective

Maximize expected reward while staying close to reference:

```
max_π E_{x~D, y~π(·|x)} [r_φ(x,y)] - β KL(π(·|x) || π_ref(·|x))
```

**KL term** prevents policy from deviating too far — maintains coherence, prevents reward hacking.

### PPO algorithm

Proximal Policy Optimization (Schulman et al., 2017): stable policy gradient method.

**Clipped surrogate objective**:

```
L^CLIP(θ) = E[min(r_t(θ) A_t, clip(r_t(θ), 1-ε, 1+ε) A_t)]
```

where:
- `r_t(θ) = π_θ(a_t|s_t) / π_θ_old(a_t|s_t)` = probability ratio.
- `A_t` = advantage estimate.
- `ε` = clip parameter (typically 0.1-0.2).

**Advantage estimation**: GAE (Generalized Advantage Estimation) with value function baseline.

### Practical implementation

- **Rollout**: generate responses from current policy.
- **Reward**: compute reward model scores.
- **PPO update**: multiple epochs on collected data.
- **KL penalty**: added to reward or separate loss.

## KL regularization

### Why KL penalty?

- **Prevent reward hacking**: keep policy close to SFT model.
- **Maintain coherence**: avoid degenerate outputs.
- **Preserve capabilities**: don't lose general knowledge.

### KL coefficient β

- **High β**: strong regularization, safe but limited improvement.
- **Low β**: more reward optimization, risk of reward hacking.
- **Typical**: β = 0.01-0.1.

### KL estimation

Approximate KL divergence:

```
KL(π_θ || π_ref) ≈ E[log π_θ(y|x) - log π_ref(y|x)]
```

Computed per token, summed over sequence.

## Training dynamics

### Reward vs. KL tradeoff

- Early training: reward increases, KL increases.
- As training progresses: reward plateaus, KL continues increasing.
- Optimal: balance reward improvement with KL constraint.

### Reward hacking signals

- Reward increases but human evaluation doesn't improve.
- Outputs become verbose, sycophantic, or nonsensical.
- KL divergence grows large.

### Monitoring

- **Reward model score**: should increase.
- **KL divergence**: should stay bounded.
- **Human evaluation**: periodic check on sample outputs.
- **Perplexity**: monitor for degradation.

## Failure modes

### Reward model overfitting

Reward model learns spurious patterns — policy exploits them.

**Solutions**: larger reward model, more diverse preferences, adversarial training.

### Distribution shift

Policy generates outputs far from SFT distribution — reward model unreliable.

**Solutions**: iterative RLHF (retrain reward model on policy outputs), larger KL penalty.

### Mode collapse

Policy converges to narrow set of high-reward outputs — loses diversity.

**Solutions**: entropy bonus, KL penalty, diverse prompts.

### Sycophancy

Model learns to agree with user regardless of correctness — reward model prefers agreeable responses.

**Solutions**: balanced preference data, honesty-focused rewards.

## Scaling considerations

### Data requirements

- **Preference data**: 100k-1M comparisons for production.
- **Diversity**: cover wide range of prompts, topics, response styles.
- **Quality**: consistent, thoughtful human preferences.

### Compute requirements

- **Reward model training**: moderate (similar to SFT).
- **PPO training**: expensive — requires rollouts + multiple PPO epochs.
- **Total**: ~10-30% of pretraining compute for RLHF.

### Model size

- Reward model can be smaller than policy.
- PPO training requires policy + reference + reward model in memory — significant.

## Alternatives to PPO

- **DPO**: direct preference optimization, no RL needed.
- **Best-of-n sampling**: generate n responses, pick highest reward — simpler but less efficient.
- **Rejection sampling**: fine-tune on high-reward samples.
- **RLAIF**: AI feedback instead of human (Constitutional AI).

## Historical context

- **2017**: RLHF introduced (Christiano et al.) for Atari, robotics.
- **2022**: InstructGPT — first large-scale RLHF for LLMs.
- **2023**: ChatGPT demonstrates RLHF effectiveness.
- **2024**: DPO and variants simplify RLHF.
- **Present**: RLHF standard for aligning production LLMs.

## References within the treatise

Christiano et al. (2017); Ouyang et al. (2022); Schulman et al. (2017) PPO; Stiennon et al. (2020) summarization with human feedback; Bai et al. (2022) Constitutional AI.

## Formal RL formulation for language models

To apply RL rigorously, text generation is cast as a finite-horizon Markov decision process (MDP). The formal objects are:

- **State** `s_t = (x, y_{<t})`: the prompt `x` concatenated with tokens generated so far.
- **Action** `a_t = y_t`: the next token sampled from the vocabulary.
- **Transition**: deterministic — appending `y_t` to the sequence.
- **Reward**: sparse and terminal — `r_T = r_φ(x, y)` is emitted only at sequence end; all intermediate rewards are zero.
- **Policy** `π_θ(y_t | x, y_{<t})`: the autoregressive LM's token distribution.
- **Horizon** `T`: maximum generation length.

Because reward is terminal, the return `G_t = Σ_{k=t}^{T} γ^{k-t} r_k` reduces to `γ^{T-t} r_T`. In practice γ is set to 1 (undiscounted) because `T` is bounded and short relative to training timescales.

**Value function**: `V_π(s_t) = E_{y_{t:T} ~ π}[r_φ(x, y) | s_t]` — the expected final reward from a partial generation. The **advantage** `A_t = Q(s_t, a_t) - V(s_t)` measures how much better taking token `y_t` is than the policy average at that point. Advantage-weighted updates push probability mass toward tokens that historically preceded high-reward completions.

**Why PPO specifically**: policy gradient methods for LMs face a variance problem — a single scalar reward must be attributed to hundreds of token decisions. PPO's clipped surrogate keeps updates small and stable, and its reuse of sampled rollouts for multiple epochs amortizes the expensive generation cost.

## Derivation of the PPO clipped objective

The vanilla policy gradient for the RLHF objective `J(θ) = E_π[r_φ(x,y)] - β·KL(π_θ || π_ref)` is:

```
∇_θ J = E_{x,y~π_θ}[ ∇_θ log π_θ(y|x) · A_t ] - β ∇_θ KL(π_θ || π_ref)
```

where `A_t` is estimated via GAE. PPO replaces the raw gradient step with a **trust-region-style constraint**. For each token `t`, define the importance ratio:

```
r_t(θ) = π_θ(a_t|s_t) / π_θ_old(a_t|s_t)
```

The unclipped surrogate `L^CPI = r_t(θ)·A_t` would allow arbitrarily large ratio changes. PPO clips:

```
L^CLIP = E_t [ min( r_t(θ)·A_t,  clip(r_t(θ), 1−ε, 1+ε)·A_t ) ]
```

**Why the min works**: when `A_t > 0` (good action), the objective increases `r_t` only up to `1+ε`; beyond that the clip term is smaller and caps the gain. When `A_t < 0` (bad action), the objective decreases `r_t` only down to `1−ε`. This is a first-order approximation to the TRPO constraint `E[KL(π_old || π_θ)] ≤ δ` — it bounds how far the new policy can move in one update without second-order curvature computation.

**GAE (Generalized Advantage Estimation)** interpolates between low-variance/high-bias (TD(0)) and high-variance/low-bias (Monte Carlo) advantage estimates:

```
Â_t^GAE(γ,λ) = Σ_{l=0}^{∞} (γλ)^l δ_{t+l}
δ_t = r_t + γ V(s_{t+1}) - V(s_t)
```

With terminal-only rewards, `δ_t = 0` for `t < T` and `δ_T = r_T + γ·0 - V(s_T)`, so GAE telescopes to propagate the final reward backward through the sequence — each earlier token receives discounted credit for the terminal reward.

## Worked example: PPO clip in action

Suppose `ε = 0.2`, `A_t = +3` (this token preceded a high-reward response), and the new policy raises the token's probability from 0.10 to 0.13:

```
r_t(θ) = 0.13/0.10 = 1.3  →  clipped to [0.8, 1.2] → effective 1.2
min(1.3·3, 1.2·3) = 3.6   (was 3.9 unclipped)
```

The clip prevents the gradient from pushing the ratio past `1+ε` — the token's probability cannot be multiplied by more than ~1.2× per update. Across many rollouts and epochs, this accumulates into substantial policy change while each step stays safe.

For a negative advantage `A_t = −2` with the same ratio 1.3: `clip(1.3, 0.8, 1.2) = 1.2`, `min(1.3·(−2), 1.2·(−2)) = −2.4` — the *more negative* term wins, so the update is *not* limited when it would further decrease a bad action's probability. The asymmetry is intentional: PPO discourages large increases in probability of any action, but allows large decreases for bad actions.

## KL regularization in detail

### Per-token vs. sequence KL

The exact KL between two autoregressive distributions factorizes token-by-token:

```
KL(π_θ(·|x) || π_ref(·|x)) = E_{y~π_θ}[ Σ_t log( π_θ(y_t|x,y_{<t}) / π_ref(y_t|x,y_{<t}) ) ]
```

Two practical implementations:

1. **KL as reward penalty**: subtract `β·log(π_θ/π_ref)` from each token's reward during advantage computation. Simple but couples the penalty into GAE.
2. **KL as separate loss**: add `β·KL` to the PPO objective directly. Cleaner separation; common in modern implementations (e.g., the `adaptive_kl` controller).

### Adaptive KL control

Fixed β is brittle: the "right" regularization strength varies with training progress and prompt distribution. **Adaptive KL** (used in InstructGPT and many follow-ups) adjusts β online:

```
if KL_measured > KL_target_high:  β ← β·1.02
if KL_measured < KL_target_low:   β ← β·0.98
```

This targets a KL budget (e.g., ~10–20 nats per response) rather than a fixed coefficient, giving predictable policy drift.

### Why the reference is the SFT model

`π_ref` is almost always the supervised-fine-tuned checkpoint, not the base pretrained model. Rationale: the SFT model already encodes "how to be helpful" — RL then only needs to nudge toward preference-pleasing behavior. Using the base model as reference would let RLH F also re-learn instruction following, wasting compute and risking capability loss.

## Reward model training: details and diagnostics

### Bradley-Terry model derivation

Assume each response `y` has latent "quality" `u(x,y)`. The probability a human prefers `y_w` over `y_l` follows a logistic model on the quality difference:

```
P(y_w ≻ y_l | x) = σ(u(x,y_w) − u(x,y_l))
```

We don't observe `u`; the reward model `r_φ` *is* `u`. Given preference pairs `{(x, y_w, y_l)}`, maximum-likelihood estimation minimizes:

```
L(φ) = −Σ_i log σ( r_φ(x_i, y_w^i) − r_φ(x_i, y_l^i) )
```

Equivalently, `L = −Σ_i log σ(Δr_i)` where `Δr_i` is the reward margin. When `Δr_i` is large positive, `σ(Δr_i) ≈ 1` and the loss is near zero; when the model ranks wrong (`Δr_i < 0`), loss grows approximately linearly in `|Δr_i|` — robust to outliers compared to squared loss.

### Practical reward-model details

- **Pair construction**: rankings of 4+ responses expand to all `C(k,2)` ordered pairs, or adjacent-rank pairs only.
- **Length normalization**: reward can grow with response length; some implementations normalize by token count or penalize length explicitly.
- **Value head**: a linear layer on the final hidden state; trained jointly with a value-loss auxiliary term sometimes helps stability.
- **Ensembling**: averaging rewards from 2–3 independently trained RMs reduces variance and hacking surface.

### Reward model accuracy as a diagnostic

Hold out 5–10% of preference pairs and measure pairwise accuracy `P(σ(Δr) > 0.5)`. Production RMs typically reach 65–75% accuracy on held-out human preferences — far from perfect, which is why RLHF output still needs human eval.

## DPO: direct preference optimization (derivation sketch)

DPO (Rafailov et al., 2023) removes the explicit reward model and RL loop. Starting from the RLHF objective, the optimal policy has a closed form:

```
π*(y|x) ∝ π_ref(y|x) · exp(r(x,y)/β)
```

Inverting this gives the reward in terms of the policy: `r(x,y) = β·log(π*(y|x)/π_ref(y|x)) + const`. Substituting into the Bradley-Terry preference loss yields a supervised objective over policy parameters alone:

```
L_DPO(π_θ) = −E_{(x,y_w,y_l)} [ log σ( β·log( π_θ(y_w|x)/π_ref(y_w|x) ) − β·log( π_θ(y_l|x)/π_ref(y_l|x) ) ) ]
```

The model is trained to increase the *relative* log-probability of preferred over dispreferred responses compared to the reference. Advantages: no RL infrastructure, no reward model, single training stage, stable hyperparameters. Disadvantages: cannot easily incorporate new reward types (e.g., unit tests, verifiable rewards), and it implicitly assumes the Bradley-Terry model with the same β throughout.

## Comparison of preference-optimization methods

| Method | Reward model | RL loop | Sample efficiency | Reward hacking risk | Flexibility |
|---|---|---|---|---|---|
| RLHF/PPO | Yes | Yes | Low | Moderate (mitigated by KL) | High — any reward source |
| Best-of-n | Yes | No (inference-time) | Very low (n× inference) | Low at small n, grows with n | High |
| Rejection sampling / RAFT | Yes | No (filtered SFT) | Medium | Moderate | Medium |
| DPO | Implicit | No | High | Lower empirically | Low — preferences only |
| RLAIF | AI-generated | Yes (PPO or DPO) | High | Can amplify AI biases | Medium |
| RLVR (verifiable rewards) | Rule-based | Yes (GRPO etc.) | High for math/code | Low for verifiable tasks | Only verifiable domains |

## Iterative RLHF and reward model drift

Production RLHF is rarely one-shot. **Iterative RLHF** (as in InstructGPT and subsequent systems) alternates:

1. Train policy via PPO.
2. Sample new responses from the *current* policy.
3. Collect fresh human preferences on those responses.
4. Retrain reward model on the expanded dataset.
5. Repeat.

This combats **reward model overfitting to the SFT distribution**: as the policy drifts, its outputs leave the RM's training distribution, and fresh preferences keep the RM calibrated. It is expensive — each iteration needs new human labels — so teams budget 2–4 iterations.

## Worked example: a full RLHF step

Consider prompt `x = "Explain photosynthesis briefly."`, reference response sampled from `π_θ_old`, reward `r_φ = 0.8`, value estimate `V(s_0) = 0.5`.

1. Generate response `y = (y_1,...,y_T)` with log-probs under `π_θ_old` and `π_ref`.
2. Compute per-token KL penalty `kl_t = log π_θ_old(y_t|·) − log π_ref(y_t|·)` (using old policy as proxy during rollout collection).
3. Terminal reward `r_T = 0.8`; run GAE backward to get `Â_t` for each token.
4. For each PPO epoch: recompute `r_t(θ) = π_θ/π_θ_old`, apply clipped objective plus `−β·KL` term, take gradient step.
5. After K epochs (typically 1–4 per batch), update `π_θ_old ← π_θ` and collect fresh rollouts.

## Exercises

1. **PPO clip direction**: with `A_t = −1` and ratio `r_t = 0.5` (probability halved), `ε = 0.2`, compute the clipped surrogate and explain whether the update is limited.
2. **KL penalty effect**: derive how adding `−β·KL(π_θ||π_ref)` to the objective affects the optimal policy's deviation from `π_ref` as β → 0 and β → ∞.
3. **Bradley-Terry**: given reward scores `r(x,y_w) = 2.0`, `r(x,y_l) = 0.5`, compute the preference probability and the loss.
4. **DPO vs RLHF**: list two scenarios where DPO is inappropriate and explain why.
5. **Reward hacking**: describe a concrete way a summarization policy could hack a reward model that scores "informativeness," and one mitigation.

## Further reading

- Christiano et al. (2017) — original RLHF from preferences.
- Ouyang et al. (2022) — InstructGPT, the canonical large-scale RLHF recipe.
- Schulman et al. (2017) — PPO; Schulman (2020) — Approximating KL divergence blog post.
- Stiennon et al. (2020) — summarization with human feedback (RLHF before chat).
- Rafailov et al. (2023) — DPO; Azar et al. (2023) — IPO/generalizations.
- Bai et al. (2022) — Constitutional AI / RLAIF.
- Gao et al. (2023) — scaling laws for reward model overoptimization.

## Human feedback collection: practical considerations

The quality ceiling of RLHF is set by the preference data. Practical collection pipelines involve several design choices that materially affect the final policy:

### Prompt distribution

Labels are only useful on prompts the policy will actually see. Production pipelines sample prompts from the target distribution (user queries, benchmark tasks, synthetic instruction sets) rather than generic text. A common failure is training the reward model mostly on easy prompts while deployment queries are adversarial or domain-specific — the RM is then uncalibrated exactly where it matters.

### Rater instructions and quality control

Raters need written guidelines: what counts as "helpful," how to weigh correctness vs. style, how to handle ties and both-bad responses. Inter-rater agreement (often measured with Cohen's κ or percent agreement on held-out items) typically lands in the 60–80% range — human preferences are noisy, which bounds achievable RM accuracy. Pipelines use gold-standard questions with known answers to filter inattentive raters, and many collect each comparison multiple times.

### Comparison count scaling

Empirically, reward model quality improves roughly as a power law in the number of comparisons, with diminishing returns past ~100k–1M pairs for a single domain. Doubling data yields smaller gains than doubling model size at fixed data — both matter, but data diversity (covering edge cases, languages, safety scenarios) usually beats raw volume.

### Temporal drift

Preferences evolve: what raters rewarded in one quarter may differ later, and model outputs change character as training proceeds. Periodic re-labeling of a fixed evaluation set detects drift; a frozen "canary" preference set is standard for detecting reward model degradation over time.

### Cost structure

For a frontier-scale RLHF run, preference labeling is often the dominant *marginal* cost after pretraining: millions of comparisons at minutes of rater time each. This is why RLAIF (AI-generated preferences) and RLVR (verifiable rewards) have become economically important — they trade labeling cost for the risk of optimizing toward the AI's own biases.
