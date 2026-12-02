---
domain_id: AIIS-21-101
title: AI Evaluation Foundations — Benchmarks, Datasets, and Methodology
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [AI evaluation, benchmarks, datasets, validation, reproducibility, baselines, data contamination, evaluation methodology, statistical significance]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/21_AI_EVALUATION_RELIABILITY_SAFETY/CH101_AI_EVALUATION_FOUNDATIONS_BENCHMARKS_DATASETS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI Evaluation Foundations — Benchmarks, Datasets, and Methodology

## Abstract

Evaluation is the discipline that determines whether AI systems work, how well they work, and whether they are safe to deploy. This chapter establishes the foundations of AI evaluation methodology: what we evaluate (objectives, capabilities, safety properties), how we evaluate (benchmarks, datasets, metrics, protocols), and the methodological challenges that make AI evaluation uniquely difficult — data contamination, benchmark saturation, distribution shift, and the gap between benchmark performance and real-world capability. We formalize the evaluation problem (what constitutes a valid measurement of AI capability), survey the major benchmark families (GLUE/SuperGLUE, MMLU, HumanEval, GSM8K, ImageNet, etc.) and their evolution, analyze evaluation methodology (train/validation/test splits, cross-validation, statistical significance, baseline comparison), and examine the critical issues of data contamination (benchmark leakage into training data), benchmark saturation (ceiling effects), and construct validity (does the benchmark measure what we think it measures?). We discuss the reproducibility crisis in AI evaluation and the emerging practices of dynamic benchmarks, human evaluation, and evaluation ecosystems. The chapter concludes that evaluation is not a neutral measurement but a contested construction that shapes what AI systems are optimized for and how progress is measured.

## Keywords

AI evaluation, benchmarks, datasets, validation, reproducibility, baselines, data contamination, benchmark saturation, evaluation methodology, statistical significance, human evaluation

## 1. Introduction

AI evaluation answers the question: "how do we know if an AI system works?" — but the question is deceptively complex because "works" depends on what capability we mean, what context we evaluate in, and what trade-offs we accept [ESTABLISHED]. Evaluation is not just measurement; it is a *construction* — benchmarks define what counts as progress, metrics determine what gets optimized, and evaluation protocols shape what researchers and practitioners build [ESTABLISHED].

The stakes are high: AI systems are deployed based on benchmark results; benchmark performance drives investment decisions; and benchmark gaming — optimizing for the metric rather than the underlying capability — is a documented problem [ESTABLISHED]. A model that scores 95% on a benchmark may fail catastrophically in production if the benchmark doesn't capture the relevant capability [ESTABLISHED].

This chapter covers: the evaluation problem formalized (§2); benchmark families and their evolution (§3); evaluation methodology (§4); critical issues — contamination, saturation, validity (§5); reproducibility (§6); human and dynamic evaluation (§7); a worked evaluation protocol with statistical computations (§8); and open problems (§9).

## 2. The Evaluation Problem

### 2.1 What constitutes valid evaluation

Valid AI evaluation requires: a clear objective (what capability is being measured), a representative dataset (does the test data reflect real-world distribution?), a reliable metric (does the metric capture the objective?), and a fair comparison (are baselines and conditions controlled?) [ESTABLISHED]. Violations of any of these produce misleading results: a benchmark that doesn't match real-world distribution measures the wrong thing; a metric that doesn't capture the objective rewards the wrong behavior [ESTABLISHED].

### 2.2 The construct validity problem

Construct validity asks: does the benchmark measure the construct we care about? [ESTABLISHED]. For example, MMLU (Massive Multitask Language Understanding) is intended to measure "knowledge and reasoning" but may actually measure pattern matching on exam-style questions [CONTESTED]. HumanEval measures "code generation" but may not capture debugging, code review, or software engineering judgment [CONTESTED]. The gap between benchmark construct and real-world capability is a persistent problem [ESTABLISHED].

### 2.3 Evaluation as optimization target

When a benchmark becomes the target, it ceases to be a good measure (Goodhart's law) [ESTABLISHED]. Models are trained on benchmark-like data, tuned to benchmark metrics, and sometimes explicitly trained on benchmark test sets — all of which inflate benchmark scores without improving real capability [ESTABLISHED]. This is why evaluation must be complemented by held-out tests, human evaluation, and real-world deployment metrics [ESTABLISHED].

## 3. Benchmark Families and Their Evolution

### 3.1 Classical ML benchmarks

Classical ML benchmarks established the evaluation paradigm: ImageNet (image classification), GLUE/SuperGLUE (NLP understanding), SQuAD (reading comprehension), COCO (object detection) [ESTABLISHED]. These benchmarks provided standardized datasets, metrics (accuracy, F1, BLEU), and leaderboards that drove progress [ESTABLISHED]. Their limitations — saturation (models exceed human performance), narrow scope (single tasks), and contamination (test data in training) — motivated the shift to more challenging benchmarks [ESTABLISHED].

### 3.2 Foundation model benchmarks

Foundation models require benchmarks that measure diverse capabilities: MMLU (knowledge across 57 subjects), GSM8K (math word problems), HumanEval (code generation), BIG-Bench (diverse tasks), HELM (holistic evaluation), and domain-specific benchmarks (MedQA for medicine, LegalBench for law) [ESTABLISHED]. These benchmarks are more challenging but still suffer from saturation, contamination, and construct validity issues [ESTABLISHED].

### 3.3 The benchmark arms race

The benchmark ecosystem has become competitive: new benchmarks are created to be harder, models are trained to beat them, and the cycle repeats [ESTABLISHED]. This arms race produces diminishing returns — each new benchmark is quickly saturated — and incentivizes benchmark-specific optimization over general capability [ESTABLISHED]. Some argue this has led to "benchmark science" — research that optimizes for benchmarks rather than solving real problems [CONTESTED].

### 3.4 Dynamic and living benchmarks

To combat saturation and contamination, dynamic benchmarks are being developed: benchmarks that are continuously updated, generated procedurally, or drawn from recent data [EMERGING]. Examples include LiveBench (updated monthly), Chatbot Arena (human preference votes), and dynamically generated math/coding problems [EMERGING]. These are harder to game but harder to standardize and compare [EMERGING].

## 4. Evaluation Methodology

### 4.1 Train/validation/test protocol

The standard protocol splits data into train (for learning), validation (for model selection), and test (for final evaluation) sets [ESTABLISHED]. For foundation models, the challenge is that test data may be contaminated (included in training data) — requiring careful deduplication and held-out evaluation [ESTABLISHED]. Cross-validation — rotating which data is used for training vs. testing — provides more robust estimates but is expensive for large models [ESTABLISHED].

### 4.2 Baselines and ablation

Evaluation requires baselines: comparing the new model against existing models, ablated versions (model without certain components), and simple heuristics [ESTABLISHED]. Without baselines, it's impossible to know if improvements are meaningful or just noise [ESTABLISHED]. Ablation studies — removing components to measure their contribution — are essential for understanding what makes a model work [ESTABLISHED].

### 4.3 Statistical significance

Evaluation results must be statistically significant: differences between models must exceed noise levels [ESTABLISHED]. For small test sets, confidence intervals are wide; for large models, training variance is high — both require careful statistical analysis [ESTABLISHED]. Common practice: report mean ± standard deviation across multiple runs, use paired statistical tests for comparing models on the same test set, and avoid over-interpreting small differences [ESTABLISHED].

### 4.4 Human evaluation

For open-ended generation (writing, conversation, creative tasks), automated metrics are insufficient — human evaluation remains the gold standard [ESTABLISHED]. Human evaluation methods include: pairwise comparison (which output is better?), Likert scales (rate quality 1-5), rubric-based scoring (detailed criteria), and expert evaluation (domain specialists) [ESTABLISHED]. Human evaluation is expensive and slow but necessary for tasks where automated metrics don't capture quality [ESTABLISHED]. LLM-as-judge — using a model to evaluate outputs — is a scalable alternative but has its own biases [EMERGING].

## 5. Critical Issues in AI Evaluation

### 5.1 Data contamination

Data contamination — test data appearing in training data — is a pervasive problem [ESTABLISHED]. Models trained on web data may have seen benchmark test sets; models trained on synthetic data may have seen benchmark-derived examples; and models may have memorized specific test examples [ESTABLISHED]. Contamination inflates benchmark scores without improving real capability [ESTABLISHED]. Detection methods include: n-gram overlap analysis, membership inference attacks, canary strings (unique strings inserted in test data to detect memorization), and temporal analysis (was the test data created before or after the training cutoff?) [ESTABLISHED].

### 5.2 Benchmark saturation

Benchmark saturation occurs when models approach or exceed human performance, making the benchmark unable to distinguish between models [ESTABLISHED]. Saturated benchmarks lose discriminative power — a model scoring 95% vs. 96% may not differ meaningfully in real capability [ESTABLISHED]. Solutions include: harder benchmarks, more challenging tasks, real-world evaluation, and composite benchmarks that combine multiple capabilities [EMERGING].

### 5.3 Distribution shift and OOD evaluation

Benchmarks evaluate models on data drawn from the same distribution as training — but real-world deployment encounters distribution shift (different data distributions) and out-of-distribution (OOD) inputs [ESTABLISHED]. Evaluating robustness requires: testing on shifted distributions (different domains, languages, formats), adversarial examples (inputs designed to fool the model), and stress tests (extreme inputs, edge cases) [ESTABLISHED]. A model that performs well on benchmarks may fail catastrophically on OOD inputs [ESTABLISHED].

### 5.4 The evaluation gap

The evaluation gap — the difference between benchmark performance and real-world performance — is the central problem of AI evaluation [ESTABLISHED]. Causes include: benchmark contamination, construct invalidity (benchmark doesn't measure real capability), distribution shift (real world differs from benchmark), and Goodhart's law (optimizing for the metric) [ESTABLISHED]. Closing the evaluation gap requires: better benchmarks, real-world evaluation, continuous monitoring, and humility about what benchmarks can tell us [EMERGING].

### 5.5 Evaluating generative and open-ended systems

Generative AI breaks classical evaluation assumptions: outputs are open-ended (no single correct answer), quality is multidimensional (fluency, coherence, relevance, factuality, helpfulness), and ground truth is often unavailable [ESTABLISHED]. This has produced a spectrum of evaluation approaches [ESTABLISHED]: n-gram overlap metrics (BLEU, ROUGE, METEOR) — fast but poorly correlated with human judgment for open-ended generation; embedding-based metrics (BERTScore, MoverScore) — capture semantic similarity but miss factuality; model-based metrics (BERTScore, BLEURT, learned metrics trained on human judgments); LLM-as-judge — scalable but inherits judge model biases; and human evaluation — gold standard but expensive [ESTABLISHED]. Empirical meta-evaluations consistently show that no automated metric reliably predicts human preference for open-ended generation, which is why frontier labs still rely heavily on human evaluation for high-stakes releases [ESTABLISHED].

### 5.6 Private, confidential, and safety-sensitive evaluation data

Some evaluation data cannot be public: medical benchmarks contain patient data, security benchmarks contain exploit details, and safety benchmarks contain harmful prompts [ESTABLISHED]. This creates tension between transparency (needed for reproducibility and trust) and confidentiality (needed for privacy and security) [ESTABLISHED]. Approaches include: private benchmarks evaluated by trusted third parties, synthetic evaluation data, and tiered access (public aggregate results, restricted raw data) [EMERGING]. For dual-use capabilities — where evaluation itself could enable misuse, e.g., benchmarks that measure bioweapon knowledge — evaluation access may itself need gating, a practice adopted for some dangerous-capability evaluations [EMERGING].

### 5.7 Cost and access barriers to evaluation

Running frontier-scale evaluations is expensive: evaluating a large model on comprehensive benchmarks can cost thousands of dollars in compute, and reproducing published results may require infrastructure beyond most researchers' means [ESTABLISHED]. This creates an evaluation access gap: well-resourced labs can evaluate extensively while academic researchers cannot, concentrating evaluation power in the same organizations that build the models [CONTESTED]. Responses include: smaller proxy benchmarks, shared evaluation infrastructure (e.g., lm-evaluation-harness), third-party evaluation services, and standardized small-scale evaluations that correlate with full evaluations [EMERGING].

### 5.8 Community benchmarks and leaderboards

The benchmark ecosystem is shaped by community infrastructure: leaderboards (Hugging Face Open LLM Leaderboard, Papers With Code), shared evaluation harnesses (lm-evaluation-harness, BIG-bench), and benchmark repositories that standardize datasets and metrics [ESTABLISHED]. Leaderboards create visibility and competition but also distort incentives: optimizing for leaderboard position can diverge from optimizing for real capability, and leaderboard mechanics (which benchmarks are included, how scores are aggregated) encode editorial choices that shape what the community values [CONTESTED]. The most influential benchmarks acquire a life of their own — MMLU's dominance shapes what capabilities researchers prioritize, sometimes at the expense of capabilities benchmarks don't measure [CONTESTED].

### 5.9 The politics of evaluation

Evaluation is never purely technical: benchmark creators make choices about what to measure, whose data to include, and whose capabilities to prioritize; model developers choose which benchmarks to report and how; and governments and media interpret benchmark results as evidence of progress or risk [ESTABLISHED]. These choices have political dimensions: benchmarks centered on English and Western knowledge reflect and reinforce those biases; safety benchmarks may be withheld from public release (to prevent misuse) or published (for transparency); and national AI strategies cite benchmark performance as competitive evidence [CONTESTED]. The evaluation community is increasingly aware that benchmark governance — who creates benchmarks, who can access them, how results are reported — is as consequential as benchmark methodology [EMERGING]. This connects to AI governance discussions in Division 22.

## 6. Reproducibility

### 6.1 The reproducibility crisis

AI research faces a reproducibility crisis: many published results cannot be replicated due to incomplete reporting, unavailable code/data, computational barriers, and publication bias [ESTABLISHED]. For evaluation specifically, reproducibility requires: clear benchmark specifications, accessible datasets, documented evaluation protocols, and statistical rigor [ESTABLISHED].

### 6.2 Improving reproducibility

Solutions include: standardized evaluation harnesses (e.g., EleutherAI's lm-evaluation-harness), open datasets and code, pre-registration of experiments, reporting negative results, and independent replication efforts [ESTABLISHED]. For foundation models, reproducibility is harder because models are large, training is expensive, and evaluation requires significant compute [ESTABLISHED]. Third-party evaluation — independent organizations evaluating models — is emerging as a solution [EMERGING].

### 6.3 Third-party and federated evaluation

Independent evaluation is emerging as a complement to self-reported benchmarks: organizations like METR, Apollo Research, and UK AISI conduct evaluations of frontier models using proprietary or newly constructed test suites, reporting results that labs cannot control [EMERGING]. Third-party evaluation addresses the conflict of interest inherent in developers evaluating their own systems [ESTABLISHED]. Challenges include: access (labs must grant model access), methodology transparency (results must be interpretable without revealing test details that could be gamed), and coverage (third parties cannot test everything) [EMERGING]. Federated evaluation — where evaluation data remains distributed and only aggregate metrics are shared — offers a middle path for confidential domains like healthcare and security [EMERGING].

### 6.4 Crowdsourced and continuous evaluation

Beyond static benchmarks, crowdsourced evaluation harnesses collect real-time signals at scale: Chatbot Arena's millions of preference votes, user feedback signals in deployed products, and community-run evaluations of open-weight models [ESTABLISHED]. Continuous evaluation — re-running benchmarks on every model update and tracking scores over time — detects regressions that one-time evaluation misses [EMERGING]. The trend is toward evaluation as a service: continuous, distributed, and integrated into the model lifecycle rather than a gate at release [EMERGING].

## 7. Human and Dynamic Evaluation

### 7.1 Human preference evaluation

For generative AI, human preference is often the most meaningful metric: which response do users prefer? [ESTABLISHED]. Platforms like Chatbot Arena collect millions of human preference votes, providing a crowdsourced evaluation signal [ESTABLISHED]. Human preference correlates with but doesn't perfectly predict downstream utility — users may prefer fluent but wrong answers [CONTESTED].

### 7.2 Dynamic evaluation ecosystems

The evaluation ecosystem is evolving toward continuous, dynamic assessment: models are evaluated not just at release but continuously as they are used; evaluation data is updated to reflect new capabilities and threats; and evaluation results are public and comparable [EMERGING]. This shifts evaluation from a one-time gate to an ongoing process [EMERGING].

## 8. A Worked Evaluation: Protocol, Statistics, and Contamination Audit

The preceding sections described evaluation abstractly. This section instantiates them: we walk through a complete evaluation of a hypothetical retrieval-augmented question-answering system against a 10,000-question benchmark, computing the statistics practitioners actually need — confidence intervals, significance tests, contamination estimates, and power analyses — rather than reporting a bare accuracy number [ESTABLISHED].

### 8.1 Step 1: Fixing the estimand before touching the data

The first act of evaluation is not running the model; it is writing down what is being estimated. Suppose the deployment context is a support-desk assistant handling billing and technical questions, and the estimand is: *the probability that a randomly drawn production query, in the production language and domain mix, receives a correct answer*. Everything downstream — sample size, metric, test set — follows from this sentence [ESTABLISHED].

Two consequences follow immediately. First, the benchmark must be reweighted to the production mix: if 70% of production queries are billing questions but the benchmark contains only 25% billing questions, the raw benchmark score is the wrong estimand and a stratified estimate is required (§8.4). Second, "correct" must be operationalized: for short factual answers, exact match after normalization is defensible; for anything longer, a rubric-based human or LLM-judge protocol is needed, and the judge's own error rate must be estimated (Chapter 103 covers judge calibration) [ESTABLISHED].

### 8.2 Step 2: Sample size and confidence intervals

A result like "87.3% accuracy" is meaningless without an interval. For a proportion estimated from *n* independent items, the Wilson score interval is preferred over the normal approximation at moderate *n* because it stays inside [0,1] and behaves well near the boundaries:

$$\frac{\hat{p} + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}$$

With *n* = 10,000 and *p̂* = 0.873 at 95% confidence (*z* = 1.96), the interval is approximately [0.867, 0.879] — a ±0.6 point band. The practical implication: differences smaller than roughly 1.2 points between two systems evaluated on the same 10k items are within noise unless the items are paired. In practice benchmark items are paired across systems, so the relevant test is on the *discordant pairs* (McNemar's test), which is far more powerful than comparing independent proportions [ESTABLISHED].

### 8.3 Step 3: Paired comparison with McNemar's test

Suppose system A and system B are evaluated on the same items, and we tabulate outcomes: *b* = items A gets right and B gets wrong, *c* = items A gets wrong and B gets right. Under the null hypothesis of equal accuracy, *b* and *c* are drawn from the same binomial process, and the continuity-corrected statistic is

$$\chi^2 = \frac{(|b - c| - 1)^2}{b + c}$$

which is compared against a chi-square distribution with one degree of freedom. A worked example: *b* = 410, *c* = 290 gives χ² ≈ 20.1, *p* < 10⁻⁴ — B's improvement is real. Had the discordant counts been *b* = 60, *c* = 50, χ² ≈ 0.7, *p* ≈ 0.40 — no detectable difference despite a headline gap elsewhere. This is why reporting only aggregate accuracy hides the structure that determines significance [ESTABLISHED].

### 8.4 Step 4: Contamination audit

Before trusting any score, estimate how much of the test set may have leaked into training. The standard lightweight audit is n-gram overlap: for each test item, compute the longest contiguous *k*-gram (typically *k* = 13 tokens for code, *k* = 8 for prose) shared with a sample of the suspected training corpus, and flag items above a threshold [ESTABLISHED]. A stricter variant uses MinHash or embedding-similarity retrieval to catch paraphrased leakage that exact *k*-grams miss [EMERGING].

A defensible protocol reports three numbers: the fraction of test items flagged (contamination rate), the score on flagged vs. unflagged subsets (if flagged items score 95% and unflagged score 71%, the headline score is substantially inflated), and the score restricted to the clean subset, which is the number that should drive decisions [ESTABLISHED]. For high-stakes evaluations, items suspected of contamination should be replaced with freshly authored items and the evaluation rerun [EMERGING].

### 8.5 Step 5: Power analysis before the next comparison

Evaluations are expensive, so the comparison plan should be powered in advance. For a paired binary outcome, the required number of discordant pairs to detect a difference Δ in accuracy at power 1 − β and significance α is approximately

$$n_{\text{disc}} \approx \frac{(z_{1-\alpha/2} + z_{1-\beta})^2 \, p_d}{\Delta^2}$$

where *p_d* is the expected discordance rate. If systems typically disagree on 8% of items (*p_d* = 0.08) and we want to detect Δ = 2 percentage points at α = 0.05, power = 0.8, the required discordant-pair count is roughly (1.96 + 0.84)² × 0.08 / 0.0004 ≈ 1,570 discordant pairs — implying a total *n* on the order of 20,000 items, not 1,000 [ESTABLISHED]. Teams that run underpowered evaluations routinely "confirm" improvements that are pure noise; this calculation is the cheapest insurance against that error [ESTABLISHED].

### 8.6 Step 6: Reporting checklist

A defensible evaluation report states: the estimand and population; the dataset provenance and contamination audit; the metric and its known failure modes; point estimates with intervals; paired tests for comparisons; the full configuration (model version, decoding parameters, prompts, judge prompts); and the raw per-item outputs or a stable hash enabling independent recomputation [ESTABLISHED]. Chapters 102–103 extend this protocol to metric selection and domain-specific evaluation; Chapter 104 addresses how safety properties enter the same framework [ESTABLISHED].

### 8.7 Generalizing: what the protocol assumes and where it breaks

The worked protocol rests on assumptions worth stating explicitly, because they are where real evaluations fail. First, **item independence**: McNemar's test and the Wilson interval assume items are exchangeable; benchmarks with templated item families (50 paraphrases of the same problem) violate this, and the effective sample size is closer to the number of *families* than items — a benchmark of 10,000 items in 500 families supports far weaker claims than its headline *n* suggests [ESTABLISHED]. Second, **stable system under test**: foundation models are updated silently; an evaluation run in March may not reproduce in May because the API behind the model name changed. Pinning requires recording model version identifiers, decoding parameters, and ideally snapshotting outputs — practices still rare in published leaderboards [ESTABLISHED]. Third, **judge validity**: wherever human or LLM judges supply labels (§7.1, Chapter 103), the judge's own agreement with expert labels bounds the evaluation's ceiling; a judge with 90% agreement cannot certify differences smaller than the residual 10% noise without averaging or adjudication [EMERGING].

A subtler failure is **estimand drift**: the quantity measured at evaluation time (accuracy on a static benchmark) diverges from the quantity that matters at deployment (accuracy on the live query distribution, which shifts weekly). The protocol therefore pairs the benchmark evaluation with a lightweight continuous-evaluation loop — a sampled stream of production queries with human spot-checks (§6.4) — so benchmark scores are anchored to a moving reality rather than a frozen one [EMERGING]. Finally, the protocol's statistics assume honest reporting; the field's reproducibility problems (§6) mean that for many published results the raw per-item outputs needed to recompute any of these statistics are simply unavailable — which is why the reporting checklist in §8.6 treats artifact release as part of the evaluation itself, not an afterthought [ESTABLISHED].

### 8.8 A compact checklist distilled from the protocol

For practitioners, the entire section compresses to ten ordered steps: (1) write the estimand and target population before touching data; (2) assemble or select a dataset whose provenance and contamination exposure are documented; (3) run the contamination audit and report scores on clean subsets; (4) fix the metric and its failure modes before seeing results; (5) compute point estimates with intervals, never bare numbers; (6) use paired tests (McNemar or bootstrap on discordant pairs) for system comparisons; (7) stratify results by the dimensions that matter operationally — domain, difficulty, language, user segment; (8) power the comparison in advance so "no significant difference" is interpretable; (9) publish per-item outputs or a reproducibility hash; (10) pair the one-time benchmark with continuous production monitoring (§6.4) so the evaluation stays anchored to deployment reality [ESTABLISHED]. Steps 1–4 are free and prevent most evaluation errors; steps 5–8 are where statistical competence pays; steps 9–10 are where the field's reproducibility crisis is actually addressed [ESTABLISHED]. Evaluation done this way is slower than leaderboard submission — deliberately so, because the speed of leaderboard culture is precisely what produced the contamination and saturation problems §5 catalogued [CONTESTED trade-off between rigor and velocity].

## 9. Open Problems and Conclusion

Open problems include: evaluating open-ended generative capabilities; measuring reasoning vs. pattern matching; evaluating safety and alignment (covered in CH104-CH105); evaluating multimodal and agentic systems; developing benchmarks that resist contamination and gaming; and establishing evaluation standards for high-stakes domains (medicine, law, finance) [EMERGING].

AI evaluation is the foundation of AI progress measurement — but it is contested, imperfect, and constantly evolving. The field has learned that benchmarks are necessary but insufficient: they provide standardized comparison but can be gamed, saturated, and contaminated. The future of evaluation lies in combining multiple approaches — automated metrics, human evaluation, real-world monitoring, and adversarial testing — to build a more complete picture of AI capability and safety. As AI systems become more capable and more consequential, the quality of evaluation will determine whether we can trust them.

## Cross-References

- Chapter 16 (Information Retrieval and Search; AIIS-16-*) — IR evaluation metrics applicable to AI.
- Chapter 102 (ML Evaluation Metrics; AIIS-21-102) — technical metrics for classical ML.
- Chapter 103 (Foundation Model and Agent Evaluation; AIIS-21-103) — domain-specific evaluation.
- Chapter 22 (ML Engineering and Lifecycle; AIIS-04-022) — model lifecycle including evaluation.
- Chapter 35 (LLM Capabilities; AIIS-06-035) — capabilities being evaluated.
- Chapter 104 (AI Safety; AIIS-21-104) — safety evaluation.

## References / Further Reading

- "The Measure and Mismeasure of Machine Learning" — evaluation methodology critiques.
- "AI Evaluation" surveys — comprehensive reviews of evaluation methods.
- Hendrycks, D., et al. "Measuring Massive Multitask Language Understanding" (MMLU). *ICLR 2021*.
- Chen, M., et al. "Evaluating Large Language Models Trained on Code" (HumanEval). *arXiv:2107.03374*, 2021.
- Liang, P., et al. "Holistic Evaluation of Language Models" (HELM). *arXiv:2211.09110*, 2022.
- Srivastava, A., et al. "Beyond the Imitation Game" (BIG-Bench). *TMLR 2023*.
- "Data Contamination in Large Language Models" — surveys of contamination detection.
- "Reproducibility in Machine Learning" — methodology papers.
- Chatbot Arena / LMSYS leaderboard — human preference evaluation.
- "The WMDP Benchmark" — measuring hazardous knowledge in models.
