---
id: cr-014
title: "Differential Privacy"
domain: cryptography
subdomain: privacy
abstract: "Differential privacy foundations: formal definition (ε,δ)-DP, sensitivity and noise mechanisms (Laplace, Gaussian), composition theorems, privacy budgets, local vs. central DP, applications in data analysis and ML, and deployment challenges including the privacy-utility tradeoff."
keywords: [differential privacy, epsilon, Laplace mechanism, Gaussian mechanism, privacy budget, composition, local DP, privacy-preserving analytics]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Dwork et al. 2006 differential privacy", "Dwork & Roth 2014 survey", "Apple DP deployment", "Google RAPPOR/Prochlo", "NIST DP guidance"]
evidence_class: mathematically_proven
related: [cr-013, cs-016]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/14_differential_privacy.md
document_type: document
last_reviewed: 2026-11-25
---

# Differential Privacy

Differential privacy (DP) provides a formal, mathematical guarantee that an individual's data contributes negligibly to any analysis — privacy as a provable property, not a policy promise.

## 1. Formal Definition

A mechanism M satisfies (ε,δ)-differential privacy if for all neighboring datasets D, D' (differing in one individual's data) and all outputs S:

Pr[M(D) ∈ S] ≤ e^ε · Pr[M(D') ∈ S] + δ

- **ε (epsilon)**: privacy loss parameter — smaller = stronger privacy; ε=1 is common target.
- **δ (delta)**: probability of privacy failure — typically negligible (10⁻⁵ or smaller).
- **Pure DP**: δ=0 — stronger but harder to achieve.
- **Approximate DP**: δ>0 — practical compromise.

**Interpretation**: an adversary observing the output cannot determine whether any specific individual was in the dataset — the output distribution is nearly identical whether they were or weren't.

## 2. Sensitivity and Noise Mechanisms

The key insight: add calibrated noise to hide individual contributions.

### 2.1 Global sensitivity

Δf = max over neighboring datasets of ||f(D) − f(D')|| — how much one individual can change the output.

- **Count queries**: sensitivity 1 — adding/removing one person changes count by 1.
- **Sum queries**: sensitivity = max value — unbounded for unbounded data → must clip/bound.
- **Mean queries**: sensitivity depends on bounds — typically clip to [a,b].

### 2.2 Laplace mechanism

Add noise ~ Laplace(Δf/ε) — calibrated to sensitivity and privacy budget.

- **Pure DP**: δ=0 — strongest guarantee.
- **Noise magnitude**: Laplace scale b = Δf/ε — for ε=1, noise ≈ sensitivity.

### 2.3 Gaussian mechanism

Add noise ~ N(0, σ²) where σ = Δf · √(2ln(1.25/δ))/ε.

- **Approximate DP**: δ>0 — allows less noise than Laplace for same ε.
- **Better utility**: Gaussian tails decay faster — often preferred in practice.

### 2.4 Exponential mechanism

For non-numeric outputs (selection, ranking): sample output with probability ∝ exp(ε·u(D,o)/(2Δu)) where u is utility function.

## 3. Composition

Multiple DP queries on same data — privacy degrades:

- **Basic composition**: k mechanisms each (ε,δ) → total (kε, kδ) — linear degradation.
- **Advanced composition**: k mechanisms each (ε,δ) → total (ε√(2kln(1/δ')) + kε(e^ε−1), kδ+δ') — sublinear for small ε.
- **Privacy budget**: total ε allocated across all queries — once spent, no more DP queries on that data.
- **Privacy filters/odometers**: track budget consumption, stop when exhausted.

## 4. Local vs. Central DP

- **Central DP**: trusted curator holds raw data, adds noise to queries — stronger utility, requires trusting curator.
- **Local DP**: each user adds noise to their own data before sending — no trust needed, but much higher noise (each user's data individually protected).
  - **Apple**: local DP for emoji usage, lookup hints.
  - **Google RAPPAR/Prochlo**: local DP for Chrome browsing, Android usage.
  - **Trade-off**: local DP requires ~10-100× more data for same utility.

## 5. Applications

- **Census data**: US Census Bureau used DP for 2020 census — first major government deployment.
- **Tech companies**: Apple, Google, Microsoft, Uber — telemetry, usage analytics.
- **Healthcare**: genomic data sharing, disease surveillance — privacy-preserving research.
- **Machine learning**: DP-SGD (different DP stochastic gradient descent) — train models with privacy guarantees.
- **Advertising**: measure ad effectiveness without tracking individuals.

## 6. Challenges

- **Privacy-utility tradeoff**: noise degrades accuracy — fundamental tension.
- **Parameter selection**: ε choice is subjective — ε=1 vs ε=8 debate; smaller is safer but less useful.
- **Composition complexity**: tracking budget across many queries/analysts — easy to overspend.
- **Side channels**: auxiliary information can weaken DP guarantees — DP protects only what's in the model.
- **Adoption**: requires cultural/organizational change — privacy as engineering discipline.

## 7. Relationship to Other Privacy Techniques

- **k-anonymity**: groups of k similar records — vulnerable to linkage attacks (Netflix prize de-anonymization).
- **Differential privacy**: stronger, formal guarantee — resistant to auxiliary information.
- **Homomorphic encryption/MPC**: complementary — compute on encrypted data vs. add noise to outputs.
- **Federated learning**: keeps data local — often combined with DP for stronger guarantees.

## 8. Summary

Differential privacy provides provable privacy guarantees through calibrated noise addition. (ε,δ)-DP formalizes privacy loss; Laplace/Gaussian mechanisms add sensitivity-calibrated noise; composition theorems manage privacy budgets. Central DP offers better utility with trusted curator; local DP removes trust requirement at higher noise cost. Deployed by Apple, Google, US Census, and healthcare researchers — the strongest formal privacy guarantee available for data analysis.

## 9. The DP Toolkit: Fundamental Properties

Three properties make DP composable and analyzable:

**Post-processing immunity.** If M is (ε,δ)-DP, then for *any* function g (randomized or not), g∘M is also (ε,δ)-DP. Intuition: once the noisy output is released, no further computation can increase what the adversary learns — the privacy loss was already paid. This is why DP analyses can be modular: prove each mechanism private, then compose arbitrarily.

**Group privacy.** If datasets D, D' differ in at most k individuals' records, then (ε,δ)-DP implies Pr[M(D)∈S] ≤ e^{kε}·Pr[M(D')∈S] + (e^{kε}−1)/(e^ε−1)·δ. Privacy degrades exponentially with the number of differing records — protecting "one person" does not automatically protect "a family of five" unless k is accounted for.

**Adaptive composition.** Queries may depend on previous answers (analyst sees result, chooses next query). Standard composition theorems still hold under adaptivity because each mechanism's privacy loss is bounded regardless of the adversary's strategy — the proof conditions on the transcript so far.

**Proof sketch for basic composition.** For mechanisms M₁,…,M_k each (ε,δ)-DP applied adaptively, the joint mechanism satisfies (kε, kδ)-DP: write the joint density ratio as a telescoping product ∏ Pr[M_i(D)|transcript]/Pr[M_i(D')|transcript], each factor bounded by e^ε plus δ mass, giving total ratio e^{kε} with failure mass kδ. Advanced composition uses Azuma–Hoeffding concentration on the privacy-loss random variable to get the √k dependence instead of k.

## 10. Mechanism Calibration, Derived

**Laplace mechanism derivation.** For query f with sensitivity Δf, add noise η ~ Lap(Δf/ε). Why this scale? The privacy loss for output y is log(P(M(D)=y)/P(M(D')=y)) = (|f(D')−y| − |f(D)−y|)/b ≤ |f(D)−f(D')|/b ≤ Δf/b = ε. Setting b = Δf/ε makes the worst-case loss exactly ε — and Laplace is optimal among all mechanisms for pure DP on numeric queries (the "staircase" mechanism of Geng–Viswanath matches it up to constants).

**Gaussian mechanism derivation.** For (ε,δ)-DP, σ must satisfy σ ≥ Δf·√(2ln(1.25/δ))/ε. The proof uses the analytic Gaussian mechanism's tail bound: the privacy-loss variable is approximately Gaussian with mean ε₀ = Δf²/(2σ²) and variance related to Δf²/σ²; setting the δ-quantile of the loss below ε yields the formula. For ε=1, δ=10⁻⁵, Δf=1: σ ≈ 4.13 — noticeably less noise than Laplace's scale-1 exponential tails for most outputs, which is why the Gaussian mechanism dominates practical deployments.

**Exponential mechanism** handles categorical outputs: for utility u(D,o) with sensitivity Δu, sample o with probability ∝ exp(ε·u(D,o)/(2Δu)). Utility guarantees: expected utility within O(Δu·log|O|/ε) of optimal — the log|O| factor is the price of choosing among many options privately.

## 11. Worked Example: Noisy Count

Dataset: hospital records, query f(D) = number of patients with disease X. Neighboring datasets differ by one patient → Δf = 1.

- True count: 1,247.
- Laplace mechanism, ε = 1: add η ~ Lap(1). Sample noise η = −3.4 (density at this point: (1/2)e^{−3.4} ≈ 0.017). Released: 1,243.6 → rounds to 1,244.
- Interpretation: whether the 1,248th patient (who has X) is in the dataset or not changes the output distribution negligibly — the ±few-counts noise swamps the ±1 contribution of any individual.

**Composition cost.** If the analyst runs 50 such count queries on overlapping subpopulations at ε=1 each: basic composition gives ε_total = 50 — meaningless privacy. Advanced composition at δ'=10⁻⁶ gives roughly ε_total ≈ √(2·50·ln(10⁶)) + 50·(e−2) ≈ 37 + small ≈ still large. The right approach: allocate ε=0.1 per query → 50 queries ≈ ε=5 with advanced composition ~1.9 — demonstrating that privacy budgets force prioritization: not every question can be asked privately.

## 12. DP-SGD: Training with Guarantees

Differentially private stochastic gradient descent (Abadi et al., 2016) is the standard for private ML:

1. Per-example gradient clipping: clip each ∇_θ L(θ; xᵢ) to L2 norm C — bounds per-example influence (analogous to sensitivity).
2. Add Gaussian noise to the summed clipped gradients: g̃ = (1/B)(Σ clip(∇ᵢ, C) + N(0, σ²C²I)).
3. Update θ ← θ − η·g̃.
4. Accountant tracks (ε,δ) spent across all steps — moments accountant or RDP accountant converts per-step RDP guarantees into tight overall bounds.

**RDP (Rényi DP)** is the modern accounting tool: a mechanism is (α,ε)-RDP if the Rényi divergence of order α between output distributions on neighboring datasets ≤ ε. RDP composes *additively and exactly* (ε_total = Σ εᵢ for fixed α), then converts to (ε,δ)-DP via ε_DP = ε_RDP(α) + log(1/δ)/(α−1), optimized over α. This gives orders-of-magnitude tighter budgets than basic composition for thousands of SGD steps.

**Utility trade-off.** DP-SGD on CIFAR-10-class tasks achieves ~60-70% accuracy at ε≈3-8 vs. ~95% non-private — the gap is real but closing with better optimizers (adaptive clipping, public pretraining). Google's federated learning deployments use DP-SGD with ε in the single digits per round over many rounds — budgets managed via RDP accounting.

## 13. Local DP Mechanisms

When the curator is untrusted, each user privatizes locally:

- **Randomized response:** for a yes/no question, answer truthfully with probability p = e^ε/(e^ε+1), flip otherwise — pure ε-LDP. Frequency estimates recover via debiasing: true_rate ≈ (observed − 1/(e^ε+1)) / (e^ε−1)/(e^ε+1)... precisely, observed = p·true + (1−p)·(1−true) → solve.
- **RAPPOR (Google, 2014):** encode URL in a Bloom filter, flip each bit with probability depending on ε — longitudinal collection with memoization ("permanent randomized response" for consistency over time).
- **Hadamard Response / subset selection:** for frequency estimation over large domains, sample a random subset containing the true value with calibrated probability — optimal for heavy-tauser distributions.
- **Trade-off quantified:** local ε=1 gives per-user noise equivalent to ~e noise per bit; estimating a population proportion to ±1% requires ~10⁵–10⁶ users vs. ~10³ under central DP — the "local model penalty" is roughly quadratic in accuracy for the same ε.

## 14. Attacks and Limitations

- **Membership inference:** adversaries test whether a specific record was in training data — DP bounds this advantage to ~e^ε, but non-DP models can leak far more; DP-SGD models show measurably reduced attack success.
- **Differencing/linkage:** repeated queries on overlapping populations let analysts subtract answers to isolate individuals — DP's composition theorems are precisely the defense, provided the budget is enforced.
- **Auxiliary information:** DP protects only the specified neighboring relation — if the adversary knows 99 of 100 records, the "one person's" protection may be moot; group privacy and attribute-level definitions address this partially.
- **Correlated data:** DP assumes independence between individuals' contributions; correlated records (families, organizations) weaken guarantees — a known open problem.
- **ε is a policy choice:** ε=1 is strong-ish; ε=8-10 is common in industry deployments and offers weaker protection; there is no consensus "safe" ε — the debate (Dwork vs. practical deployments) continues.

## 15. Deployment Case Studies

- **US Census 2020:** first large-scale government DP deployment — injected noise into population counts at block level; controversy over accuracy loss in small geographies led to post-processing adjustments (accepting some privacy loss for usability).
- **Apple:** local DP since iOS 10 — emoji suggestions, lookup hints, health data types; per-device ε budgets with cohort-level aggregation.
- **Google:** RAPPOR for Chrome, Prochlo/Prio for telemetry — Prio uses secret-sharing + DP so Google learns only aggregates.
- **Microsoft:** DP in Windows diagnostic data, LinkedIn audience estimates, COVID exposure notifications (GAEN used DP for aggregation in some deployments).
- **Uber:** DP for aggregate trip statistics; **Airbnb:** DP for search/supply analytics.
- **Healthcare:** COVID-19 exposure notification systems and genomic data sharing consortia pilot DP.

## 15a. The DP Variant Zoo

| Variant | Definition flavor | Composition | Use |
|---|---|---|---|
| Pure (ε,0)-DP | Laplace mechanism | kε linear | Strongest guarantee, worst utility |
| Approximate (ε,δ)-DP | Gaussian mechanism | advanced ~√k | Practical default |
| Concentrated DP (zCDP) | privacy loss ~ subgaussian | additive in ρ | Clean ML accounting |
| RDP | Rényi divergence bound | additive per α | Tightest practical accounting |
| Local DP | per-user mechanism | per-user budget | Untrusted curator |
| Pan-private | streaming + untrusted storage | — | Continual observation |

**zCDP and RDP** are technically relaxations convertible to (ε,δ)-DP, but they compose so cleanly (ρ adds exactly across mechanisms; RDP adds per-order-α) that they are the accounting currencies of DP-SGD. The conversion: (α,ε_RDP) → (ε = ε_RDP + ln(1/δ)/(α−1), δ)-DP, minimized over α.

## 15b. Sensitivity Variants and Advanced Mechanisms

- **Local sensitivity:** max change for the *actual* dataset rather than worst-case neighbor — smaller but data-dependent; naive use breaks DP (the mechanism itself must be private), motivating:
- **Smooth sensitivity** (Nissim–Raskhodnikova–Smith): max of local sensitivity over nearby datasets — enables accurate median/percentile queries privately.
- **Private multiplicative weights / MWEM:** synthetic-data generation via iterative private measurement — the engine behind the Census synthetic data products and Google's DP synthetic data research.
- **Private selection / report-noisy-max:** for argmax-type queries ("which hospital has most cases?"), add Gumbel noise to scores — the exponential mechanism's efficient special case; foundational for private hyperparameter tuning and feature selection.
- **Continual observation / pan-privacy:** DP under unbounded streams where the mechanism cannot store raw data — Dwork et al.'s binary-tree mechanism answers count queries at every prefix with polylogarithmic error growth; essential for real-time telemetry.

## 15c. Statistical Mechanics of the Guarantee

The (ε,δ) guarantee admits an operational reading via the *privacy loss random variable* L = log(dP_D/dP_{D'})(M(D)). (ε,δ)-DP ⇔ Pr[L > ε] ≤ δ (for the appropriate direction) — i.e., with probability ≥ 1−δ the adversary's posterior odds ratio between "D" and "D'" is at most e^ε. For ε=1, an adversary's belief can shift by at most a factor of e ≈ 2.72 — meaningful but bounded. For ε=0.1, factor 1.105 — quite strong. δ accounts for the rare catastrophic event where the ratio is unbounded (Gaussian mechanism tails); δ=10⁻⁵ means such events occur for at most 1 in 100,000 queries.

This framing clarifies why "average-case" privacy arguments are insufficient: DP bounds the *worst-case* distinguishing advantage, protecting every individual simultaneously against every adversary — the guarantee does not average over datasets or attackers.

## 15d. Why Earlier Anonymity Definitions Failed

DP emerged partly because its predecessors were broken by concrete attacks:

- **k-anonymity** (Sweeney, 2002): every record indistinguishable from k−1 others on quasi-identifiers. Broken by *homogeneity attacks* (all k records share the same sensitive value — anonymity without diversity) and *background-knowledge attacks* (adversary knows a target is in the dataset and narrows candidates using external data). The Netflix Prize de-anonymization (Narayanan–Shmatikov, 2008) cross-referenced anonymized ratings with public IMDb profiles to re-identify users — no k-anonymity parameter would have prevented it.
- **l-diversity** (Machanavajjhala et al.): each equivalence class must contain ≥ l distinct sensitive values — fixes homogeneity but not *skewness* (95% one value still leaks) or *similarity* (values "0", "1", "2" dollars are distinct but effectively identical).
- **t-closeness:** requires the sensitive-value distribution in each class within distance t of the global distribution — better, but the distance metric choice is itself problematic, and composition across multiple releases remains unaddressed.

None of these provide *composition guarantees* — publish dataset D₁, then D₂ derived from overlapping data, and privacy erodes unpredictably. DP's composition theorems are precisely what earlier frameworks lacked: a formal budget that accounts for cumulative leakage across arbitrary adaptive analyses. This is DP's decisive advantage — not that it adds noise (many schemes do) but that it *proves* how much privacy remains after any sequence of queries.

## 16. Exercises

1. For f(D) = sum of ages clipped to [0,120], compute Δf and the Laplace noise scale at ε=0.5.
2. Prove post-processing immunity formally: show that for any g, Pr[g(M(D))∈T] ≤ e^ε Pr[g(M(D'))∈T] + δ.
3. Using RDP composition, compute the (ε,δ) for 1000 DP-SGD steps each with per-step (α=10, ε=0.01) RDP guarantee, δ=10⁻⁵ — optimize over α if possible.
4. In randomized response with ε=ln 3, what is the probability a truthful 'yes' is flipped? Derive the debiasing estimator for population proportion.
5. The Census Bureau's dilemma: small towns need accurate counts but DP noise is relatively large there. Explain the bias-variance trade-off and why post-processing (e.g., non-negativity, hierarchical consistency constraints) helps.
6. Compare central vs. local DP for a hospital consortium: who must be trusted in each model, and what accuracy penalty does local DP impose for the same ε?
7. The Gaussian mechanism formula σ = Δf·√(2ln(1.25/δ))/ε is derived for a *single* mechanism. Explain why applying it naively per-step in DP-SGD without an accountant still over-counts privacy loss, and what RDP buys you.
8. Design a private histogram over 1000 possible values using the exponential mechanism: what is the utility guarantee, and how does it compare to running 1000 independent Laplace count queries under composition?
9. A rideshare company wants to publish average trip duration per neighborhood (500 neighborhoods) weekly for a year. Budget the privacy cost under basic vs. advanced composition and decide whether the publication is feasible at ε=1 total.

## 17. Further Reading

- Dwork, McSherry, Nissim, Smith, *Calibrating noise to sensitivity in private data analysis* (TCC 2006) — the founding paper.
- Dwork & Roth, *The Algorithmic Foundations of Differential Privacy* (FnT 2014) — the definitive monograph.
- Abadi et al., *Deep learning with differential privacy* (CCS 2016) — DP-SGD.
- Erlingsson, Pihur, Korolova, *RAPPOR*; Erlingsson et al., *Prochlo* — local DP deployments.
- NIST SP 800-226 (2025) — guidelines for DP; the US Census disclosure-avoidance documentation.
- Vadhan, *The Complexity of Differential Privacy* (2017 survey); Bun & Steinke on concentrated DP and RDP accounting.
