---
domain_id: AIIS-21-102
title: Machine Learning Evaluation Metrics — Classification, Regression, Ranking, Calibration, and Robustness
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [ML metrics, classification metrics, regression metrics, ranking metrics, calibration, generalization, robustness, fairness metrics, OOD detection, uncertainty quantification]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/21_AI_EVALUATION_RELIABILITY_SAFETY/CH102_ML_EVALUATION_METRICS_CALIBRATION_ROBUSTNESS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Machine Learning Evaluation Metrics — Classification, Regression, Ranking, Calibration, and Robustness

## Abstract

This chapter provides a comprehensive treatment of the metrics used to evaluate machine learning systems. While Chapter CH101 covers evaluation methodology and benchmarks at a high level, this chapter focuses on the specific quantitative metrics that measure model performance across task types and dimensions. We cover classification metrics (accuracy, precision, recall, F1, ROC-AUC, PR-AUC, confusion matrices), regression metrics (MSE, MAE, R², and their variants), ranking and retrieval metrics (precision@k, recall@k, NDCG, MAP, MRR), and calibration metrics (ECE, reliability diagrams, Brier score). We then address the dimensions beyond raw performance: generalization (train/test gap, learning curves), robustness (adversarial, distribution shift, OOD detection), fairness (demographic parity, equalized odds, disparate impact), and uncertainty quantification (confidence calibration, conformal prediction). For each metric we provide formal definitions, mathematical formulations, when to use them, and their limitations. The chapter emphasizes that metric selection is a design decision with real consequences — the wrong metric can optimize for the wrong behavior — and that no single metric captures all dimensions of model quality.

## Keywords

ML metrics, classification metrics, regression metrics, ranking metrics, calibration, ECE, generalization, robustness, fairness metrics, OOD detection, uncertainty quantification, conformal prediction

## 1. Introduction

Metrics are the quantitative instruments of ML evaluation: they convert model behavior into numbers that can be compared, optimized, and tracked [ESTABLISHED]. The choice of metric is not neutral — it determines what behavior is rewarded, what failures are tolerated, and what trade-offs are acceptable [ESTABLISHED]. A medical diagnosis system optimized for accuracy may miss rare diseases; a spam filter optimized for precision may block legitimate email; a recommendation system optimized for click-through may reduce user satisfaction [ESTABLISHED].

This chapter covers: classification metrics (§2); regression metrics (§3); ranking and retrieval metrics (§4); calibration and uncertainty (§5); generalization and robustness (§6); fairness metrics (§7); metric selection principles (§8); a worked end-to-end metric case study (§9); and open problems (§10).

## 2. Classification Metrics

### 2.1 The confusion matrix

All classification metrics derive from the confusion matrix: true positives (TP), false positives (FP), true negatives (TN), false negatives (FN) [ESTABLISHED]. For binary classification:

- **Accuracy** = (TP + TN) / (TP + TN + FP + FN) — overall correctness; misleading for imbalanced data.
- **Precision** = TP / (TP + FP) — of predicted positives, how many are correct; measures false positive rate.
- **Recall** (sensitivity, true positive rate) = TP / (TP + FN) — of actual positives, how many are found; measures false negative rate.
- **Specificity** = TN / (TN + FP) — of actual negatives, how many are correctly identified.
- **F1 score** = 2 × (precision × recall) / (precision + recall) — harmonic mean of precision and recall; balances both.

For imbalanced data (common in fraud detection, disease diagnosis), accuracy is misleading — a model predicting "negative" for everything achieves high accuracy but is useless [ESTABLISHED]. Precision-recall metrics are more informative [ESTABLISHED].

### 2.2 ROC and PR curves

ROC curves plot true positive rate vs. false positive rate across classification thresholds; AUC (area under curve) summarizes discriminative ability [ESTABLISHED]. ROC-AUC is threshold-independent but can be misleading for imbalanced data [ESTABLISHED]. PR curves plot precision vs. recall; PR-AUC is more informative for imbalanced data [ESTABLISHED].

### 2.3 Multi-class and multi-label metrics

For multi-class classification: macro-averaged metrics (average across classes equally), micro-averaged (pool all predictions), and weighted-averaged (weight by class frequency) metrics [ESTABLISHED]. For multi-label classification: Hamming loss, subset accuracy, and per-label metrics [ESTABLISHED]. The choice depends on whether all classes are equally important [ESTABLISHED].

### 2.4 Cost-sensitive metrics

When errors have different costs (false negative in cancer screening is worse than false positive), cost-sensitive metrics weight errors by their consequences [ESTABLISHED]. Expected cost = FP_rate × cost_FP + FN_rate × cost_FN; minimizing expected cost may differ from maximizing accuracy [ESTABLISHED].

## 3. Regression Metrics

### 3.1 Standard regression metrics

- **MSE** (Mean Squared Error) = mean((y_pred - y_true)²) — penalizes large errors heavily; sensitive to outliers.
- **RMSE** = sqrt(MSE) — same units as target; more interpretable.
- **MAE** (Mean Absolute Error) = mean(|y_pred - y_true|) — robust to outliers; less sensitive to large errors.
- **R²** (coefficient of determination) = 1 - SS_res/SS_tot — proportion of variance explained; can be negative for poor models.
- **MAPE** (Mean Absolute Percentage Error) = mean(|y_pred - y_true|/|y_true|) — relative error; problematic when y_true near zero.

### 3.2 Choosing regression metrics

Metric choice depends on error distribution and business impact: MSE/RMSE for normally distributed errors; MAE for heavy-tailed distributions or when outliers shouldn't dominate; R² for comparing models on same data; MAPE for relative errors when scale matters [ESTABLISHED]. No single metric is universally best — report multiple metrics for comprehensive evaluation [ESTABLISHED].

## 4. Ranking and Retrieval Metrics

### 4.1 Precision@k and recall@k

For ranked lists (search results, recommendations), evaluate the top-k results: Precision@k = (# relevant in top-k) / k; Recall@k = (# relevant in top-k) / (total relevant) [ESTABLISHED]. These are standard for search and recommendation evaluation [ESTABLISHED].

### 4.2 NDCG (Normalized Discounted Cumulative Gain)

NDCG accounts for both relevance and position: DCG = Σ (rel_i / log2(i+1)) for position i; NDCG = DCG / IDCG (ideal DCG) [ESTABLISHED]. NDCG rewards putting relevant items higher in the ranking and normalizes by the best possible ranking [ESTABLISHED]. It is the standard metric for ranked retrieval evaluation [ESTABLISHED].

### 4.3 MAP and MRR

MAP (Mean Average Precision) averages precision at each relevant item position across queries; MRR (Mean Reciprocal Rank) measures the rank of the first relevant result [ESTABLISHED]. These are standard for question answering and search evaluation [ESTABLISHED].

### 4.4 Ranking metrics for recommendations

Recommendation systems use additional metrics: coverage (fraction of items recommended), diversity (variety of recommendations), novelty (newness), and serendipity (unexpected but relevant) [ESTABLISHED]. These capture dimensions beyond accuracy — a system recommending only popular items may have high accuracy but low diversity [ESTABLISHED].

## 5. Calibration and Uncertainty

### 5.1 Calibration

Calibration measures whether predicted probabilities match actual frequencies: a model predicting 80% confidence should be correct 80% of the time [ESTABLISHED]. Miscalibration — overconfident or underconfident predictions — is common in modern ML [ESTABLISHED]. Calibration metrics include: ECE (Expected Calibration Error), reliability diagrams, and Brier score [ESTABLISHED].

### 5.2 Expected Calibration Error (ECE)

ECE bins predictions by confidence and measures the difference between average confidence and accuracy in each bin: ECE = Σ (|accuracy_i - confidence_i| × n_i/N) [ESTABLISHED]. Lower ECE is better; ECE < 0.05 is typically considered well-calibrated [ESTABLISHED]. ECE has limitations — binning choices affect results, and it doesn't capture calibration across all confidence levels [ESTABLISHED].

### 5.3 Calibration methods

Post-hoc calibration methods adjust predicted probabilities without retraining: Platt scaling (logistic regression on validation set), isotonic regression (non-parametric), and temperature scaling (single parameter adjustment) [ESTABLISHED]. Temperature scaling is simple and effective for neural networks; isotonic regression is more flexible but requires more data [ESTABLISHED].

### 5.4 Uncertainty quantification

Beyond calibration, uncertainty quantification estimates confidence in predictions: aleatoric uncertainty (inherent noise in data), epistemic uncertainty (model uncertainty, reducible with more data), and total uncertainty [ESTABLISHED]. Methods include: ensemble methods (variance across models), Bayesian neural networks, Monte Carlo dropout, and conformal prediction [ESTABLISHED]. Uncertainty is critical for high-stakes applications where knowing when the model is unsure matters as much as the prediction itself [ESTABLISHED].

### 5.5 Conformal prediction

Conformal prediction provides distribution-free uncertainty quantification with coverage guarantees: prediction sets that contain the true value with probability ≥ 1-α [ESTABLISHED]. Unlike calibration, conformal prediction provides finite-sample guarantees without distributional assumptions [ESTABLISHED]. It is increasingly used for high-stakes applications requiring reliability guarantees [ESTABLISHED].

### 5.6 Selective prediction and abstention

Selective prediction — allowing the model to abstain on inputs where confidence is low — reframes evaluation as a risk-coverage trade-off [ESTABLISHED]. The risk-coverage curve plots error rate against the fraction of inputs the model answers; a good selective predictor achieves low error on high-confidence inputs while abstaining on uncertain ones [ESTABLISHED]. Metrics include: area under the risk-coverage curve (AURC), coverage at a fixed risk threshold, and selective accuracy [ESTABLISHED]. For high-stakes deployment, selective prediction is often more valuable than marginal accuracy improvements: a medical model that answers 80% of cases at 99% accuracy and abstains on the rest may be safer than one that answers everything at 95% accuracy [ESTABLISHED]. Abstention is especially important for LLMs, where hallucination risk makes "I don't know" a valuable capability [EMERGING].

## 6. Generalization and Robustness

### 6.1 Generalization gap

The generalization gap — difference between training and test performance — measures overfitting [ESTABLISHED]. A large gap indicates the model memorized training data rather than learning generalizable patterns [ESTABLISHED]. Monitoring the gap over training (learning curves) reveals whether more data, regularization, or simpler models are needed [ESTABLISHED].

### 6.2 Distribution shift and OOD

Models trained on one distribution may fail on another: covariate shift (input distribution changes), label shift (output distribution changes), and concept drift (relationship changes) [ESTABLISHED]. OOD detection — identifying inputs unlike training data — is critical for safety: models should abstain or flag OOD inputs rather than make confident wrong predictions [ESTABLISHED]. OOD detection methods include: confidence thresholds, density estimation, and dedicated OOD classifiers [ESTABLISHED].

### 6.3 Adversarial robustness

Adversarial examples — inputs with small perturbations that cause misclassification — reveal model vulnerabilities [ESTABLISHED]. Robustness evaluation includes: adversarial attacks (FGSM, PGD, AutoAttack), certified defenses (provable robustness bounds), and robustness metrics (accuracy under attack) [ESTABLISHED]. For security-critical applications, adversarial robustness is essential; for most applications, it remains an open research problem [ESTABLISHED].

## 7. Fairness Metrics

### 7.1 Fairness definitions

Fairness has multiple, sometimes conflicting, definitions [CONTESTED]: demographic parity (equal positive rates across groups), equalized odds (equal TPR and FPR across groups), equal opportunity (equal TPR across groups), and individual fairness (similar individuals treated similarly) [ESTABLISHED]. No single definition is universally correct — the choice depends on the application and ethical framework [CONTESTED].

### 7.2 Fairness metrics

Fairness metrics quantify disparities: demographic parity difference, equalized odds difference, disparate impact ratio, and fairness-through-awareness measures [ESTABLISHED]. These metrics are covered more deeply in Division 22 (AI Ethics); here we note their role in evaluation: fairness must be measured alongside accuracy, and improving fairness often requires trading off accuracy [CONTESTED].

## 8. Metric Selection Principles

### 8.1 Aligning metrics with objectives

The first principle: choose metrics that align with the actual objective [ESTABLISHED]. If the goal is minimizing harm, use cost-sensitive metrics; if the goal is maximizing user satisfaction, use engagement metrics; if the goal is fairness, use fairness metrics [ESTABLISHED]. Misaligned metrics produce misaligned systems [ESTABLISHED].

### 8.2 Multiple metrics over single metrics

No single metric captures all dimensions of quality — report multiple metrics to get a complete picture [ESTABLISHED]. A model with high accuracy but poor calibration, high fairness but low recall, or high precision but poor robustness is not "good" — it's good at one thing and bad at others [ESTABLISHED].

### 8.3 Metric limitations

Every metric has limitations: accuracy fails for imbalanced data; F1 doesn't distinguish precision vs. recall trade-offs; AUC can be misleading for imbalanced data; NDCG assumes relevance is binary or graded; calibration metrics depend on binning [ESTABLISHED]. Understanding metric limitations is as important as understanding metric definitions [ESTABLISHED].

### 8.4 Task-specific metric guidance

Metric selection should be grounded in the task's structure and stakes [ESTABLISHED]. For imbalanced classification (fraud, disease), use PR-AUC and recall at fixed precision rather than accuracy; for ranking tasks, use NDCG or MAP depending on whether position or set membership matters; for regression with heavy-tailed errors, use MAE or Huber loss rather than MSE; for safety-critical abstention, use risk-coverage curves; for fairness-constrained deployment, report metrics stratified by demographic group alongside aggregate metrics [ESTABLISHED]. A practical heuristic: define the decision the metric will inform, identify the costs of each error type, and choose metrics that make those costs explicit [ESTABLISHED]. Reporting a single "headline" metric without stratified breakdowns (by subgroup, by difficulty, by input type) hides failures that matter in deployment [EMERGING].

### 8.5 Metric reporting standards and comparability

Comparing metrics across papers and systems requires standardized reporting: the dataset version, preprocessing pipeline, train/validation/test split, number of runs and variance, confidence intervals, and baseline configurations all affect results [ESTABLISHED]. The ML community has moved toward checklists (e.g., model cards, datasheets) that document these details, but compliance is inconsistent [ESTABLISHED]. For foundation models, additional reporting dimensions include: prompting strategy, decoding parameters, context configuration, and evaluation harness version — all of which can shift scores by several points [EMERGING]. The practical consequence is that leaderboard comparisons are often apples-to-oranges; careful readers check methodology before trusting rankings [ESTABLISHED].

### 8.6 Metrics for generative and agentic systems

The metrics above were developed for discriminative tasks; generative and agentic systems require extensions [ESTABLISHED]. For generation: overlap metrics (BLEU, ROUGE) capture surface similarity but miss quality; learned metrics (BERTScore, BLEURT, COMET) correlate better with human judgment; and task-specific metrics (exact match for QA, pass@k for code, factuality scores for knowledge) dominate practice [ESTABLISHED]. For agents: completion rate, efficiency (steps, tokens, cost), tool-use accuracy, and recovery metrics supplement traditional performance measures — covered in detail in CH103 [ESTABLISHED]. A cross-cutting addition is *efficiency-aware evaluation*: reporting quality alongside cost, latency, and energy so that capability is compared at equal resource budgets [EMERGING]. As models saturate quality benchmarks, efficiency metrics increasingly differentiate systems [EMERGING].

### 8.7 Statistical rigor in metric reporting

Metric values without uncertainty estimates are incomplete: a 1% improvement on a 1,000-example test set is within noise; differences between models require confidence intervals, paired tests (same test items), and multiple seeds where stochasticity exists [ESTABLISHED]. Best practices include: reporting mean ± std over multiple runs, bootstrap confidence intervals for small test sets, McNemar's test or paired permutation tests for comparing classifiers on the same data, and power analysis to determine adequate test set sizes [ESTABLISHED]. The community's move toward reporting variance and significance — driven partly by reproducibility concerns — has made metric reporting more rigorous, though compliance remains uneven, especially in industry publications and leaderboards [ESTABLISHED].

### 8.8 Metrics for sequential and time-series prediction

Time-series and sequential prediction tasks — forecasting, anomaly detection in streams, online learning — require metrics beyond static classification/regression [ESTABLISHED]. Forecasting metrics include: MAE/RMSE over horizons, directional accuracy, and skill scores relative to baselines (e.g., beating a naive forecast); anomaly detection uses precision/recall at the event level plus detection delay; online learning evaluates cumulative regret or prequential (predict-then-update) error [ESTABLISHED]. The temporal dimension adds challenges: metrics must account for horizon-dependent performance (accuracy at 1 step vs. 100 steps), concept drift over time, and the cost of false alarms vs. missed detections in streaming contexts [ESTABLISHED]. These metrics are covered in the time-series literature and Division 23 domain applications; here we note that temporal evaluation is a distinct subfield with its own metric conventions [ESTABLISHED].

### 8.9 Human-centered and downstream metrics

Ultimately, ML metrics are proxies for what matters: user outcomes, business value, and societal impact [ESTABLISHED]. Proxy metrics can diverge from true objectives — a recommendation system optimizing click-through may reduce user satisfaction; a content moderator optimizing accuracy may disproportionately censor marginalized voices [ESTABLISHED]. Downstream metrics — measuring the actual effect of model decisions on users and outcomes — are harder to obtain but more meaningful: A/B testing in production, longitudinal user studies, and impact evaluations [ESTABLISHED]. The trend is toward *outcome-based evaluation*: measuring whether the system achieves its intended real-world effect, not just whether it scores well on proxy metrics [EMERGING]. This connects to HCI evaluation (CH095) and the societal impact discussions in Division 22 [ESTABLISHED].

## 9. A Worked Example: Choosing and Interpreting Metrics for a Fraud-Detection System

Sections 2–8 presented the metric catalog and selection principles. This section runs them end-to-end on a concrete system: a payment processor's fraud classifier handling ~50 million transactions/day at a fraud prevalence of ~0.08% [ESTABLISHED].

### 9.1 Why accuracy is meaningless here

At prevalence π = 0.0008, a classifier that flags nothing achieves accuracy 99.92% while missing every fraud — the canonical demonstration that accuracy is the wrong metric under class imbalance [ESTABLISHED]. The base-rate fallacy cuts deeper: with π = 0.0008, daily fraud count is 40,000. A detector with recall 80% and precision 40% flags 80,000 transactions — 32,000 true frauds and 48,000 false positives — for a fraud-ops team that can realistically review ~2,000. The metric question is therefore not "how accurate" but "what alert budget does the operation support, and what recall does that buy" [ESTABLISHED].

### 9.2 Threshold selection from the cost matrix

Let the cost matrix be: missed fraud costs $C_{FN}$ (chargeback + losses ≈ $180 average), false alert costs $C_{FP}$ (analyst time ≈ $4), and a confirmed-fraud block carries friction cost $C_{block}$ on good customers. Expected cost per transaction at threshold *t* is

$$C(t) = \pi(1-\text{TPR}(t))\,C_{FN} + (1-\pi)\,\text{FPR}(t)\,C_{FP} + \pi\,\text{TPR}(t)\,C_{block}$$

Minimizing over *t* yields the operating point; equivalently, one ranks thresholds by the expected-cost curve and picks the minimum, reporting the TPR/FPR pair rather than a single number [ESTABLISHED]. Practitioners should also report **precision at the top-k** the ops team can actually handle — precision@2000/day — because that is the number that determines whether the queue is workable [ESTABLISHED].

### 9.3 Calibration and the reliability diagram

Fraud scores feed downstream decisions — auto-block vs. step-up authentication vs. review — so calibration matters as much as ranking [ESTABLISHED]. The Brier score decomposes as

$$\text{BS} = \frac{1}{n}\sum_i (p_i - y_i)^2 = \text{REL} - \text{RES} + \text{UNC}$$

where REL is calibration error, RES is refinement (how much the predictions discriminate), and UNC is the irreducible variance π(1−π) ≈ 0.0008 here [ESTABLISHED]. A well-calibrated model at this base rate has BS near 0.0008; a model with BS = 0.01 is badly miscalibrated even if its AUC is 0.95 — AUC measures ranking only and is blind to calibration [ESTABLISHED]. Reliability diagrams (predicted vs. observed frequency in decile bins) should be checked per segment: fraud models notoriously degrade on new card products and new geographies, so calibration is reported per cohort (§6 robustness) [ESTABLISHED].

### 9.4 Worked ranking-metric computation

For the analyst-review queue, retrieval-style metrics apply. Suppose each day the system produces a ranked alert list and analysts confirm the top items first; **NDCG@k** measures ranking quality with relevance graded by confirmed fraud:

$$\text{DCG@k} = \sum_{i=1}^{k} \frac{2^{rel_i} - 1}{\log_2(i+1)}, \qquad \text{NDCG@k} = \frac{\text{DCG@k}}{\text{IDCG@k}}$$

A worked micro-example: at *k* = 5, if confirmed frauds occupy ranks {1, 3} with binary rel = 1, DCG@5 = (2¹−1)/log₂(1+1) + (2¹−1)/log₂(3+1) = 1 + 0.5 = 1.5; the ideal ranking places both frauds at ranks 1–2, giving IDCG@5 = 1 + (2¹−1)/log₂3 ≈ 1.63, so NDCG@5 ≈ 0.92 — the gap from 1.0 is the penalty for the fraud at rank 3 instead of rank 2. The point of the exercise is that rank position is logarithmically discounted: a fraud at rank 10 contributes ~1/log₂11 ≈ 0.29 of a rank-1 fraud, which is why alert ordering — not just the threshold — is a first-class metric [ESTABLISHED].

### 9.5 The metric dashboard that results

The system is governed by a small metric panel rather than a single score: AUC-PR (not ROC-AUC — precision-recall curves are the informative ones under extreme imbalance) as the ranking summary; TPR@the-budgeted-FPR operating point; Brier score and reliability slope for calibration; per-cohort NDCG@k for the review queue; and fairness slices (approval rates and fraud-catch rates by card product, geography, customer tenure) per §7 [ESTABLISHED]. Each metric maps to a decision owner: data science owns AUC-PR and calibration, fraud ops owns queue metrics, compliance owns fairness slices. This separation prevents the classic failure where one team optimizes the headline metric while the operational metric silently degrades [EMERGING].

### 9.6 Stress-testing the metrics themselves

A metric dashboard is only as honest as its inputs, so the example closes with adversarial checks on the evaluation itself. **Threshold gaming**: if the alert budget is the binding constraint, teams face pressure to tune the threshold to hit the budget rather than minimize cost — the §8.3 Goodhart dynamic in miniature; the defense is to fix the threshold by the cost-minimization rule *before* knowing the budget, then report what recall that yields, rather than fitting the metric to the org chart [ESTABLISHED]. **Segment masking**: aggregate calibration can look fine while a cohort (new card product, new geography) is badly miscalibrated; the per-cohort reliability checks in §9.3 exist because fraud models are among the fastest-drifting in production, with concept drift arriving with every fraud-ring adaptation [ESTABLISHED]. **Metric lag**: fraud labels arrive days after the transaction (chargebacks), so the evaluation pipeline must handle delayed ground truth — a problem classical ML evaluation rarely faces and one that makes online monitoring (§5's calibration drift detection) the primary signal with offline re-scoring as confirmation [EMERGING].

The deeper lesson of the worked example is that metric selection is a *governance* act: the fraud system's metrics encode organizational trade-offs — how much analyst labor, how much customer friction, which customer segments bear the false-positive burden — and no formula chooses them. The evaluation framework's job is to make those trade-offs explicit and measurable so they are decided deliberately rather than discovered in an incident review [ESTABLISHED]. Chapter 104 extends the same governance logic to safety metrics, where the trade-offs are starker still [ESTABLISHED].

### 9.7 A compact reference: the metric-selection decision tree

The worked example's logic condenses into a decision procedure applicable to any ML system. **Is the outcome binary with asymmetric costs?** Then accuracy is almost certainly wrong; use the cost-minimizing threshold over the precision–recall curve and report TPR/FPR at that point plus precision at the operationally feasible review budget (§9.2). **Is the base rate extreme (<1% or >99%)?** Then ROC-AUC is misleading; use precision-recall AUC and calibration metrics, because ROC curves flatten deceptively under imbalance [ESTABLISHED]. **Are scores consumed by downstream decisions?** Then calibration is mandatory — Brier score, reliability slope, per-cohort reliability diagrams — not optional polish (§9.3). **Is the output ranked or retrieved?** Then position-discounted metrics (NDCG, MAP) capture what users experience; a high recall with bad ordering is a bad product (§9.4). **Does the system affect people differently across groups?** Then fairness slices (§7) are part of the core dashboard, not an appendix. **Does the metric have a deadline?** Then delayed-label problems (chargebacks, churn) require online monitoring with offline confirmation (§9.6). Each branch of this tree corresponds to a way the naive metric choice produces a confidently wrong system — the tree exists because the cost of the wrong metric is not a bad number but a bad decision [ESTABLISHED].

### 9.8 Final note: metrics as organizational artifacts

The fraud example's quietest lesson is that metrics are not neutral instruments but *organizational artifacts*: the choice to report AUC-PR rather than accuracy, to fix the threshold by cost rather of fit it to budget, to slice by cohort — each encodes a decision about what the organization values and who bears the costs of error [ESTABLISHED]. Two teams evaluating the same fraud model with different metric panels will reach different deployment decisions, not because the model differs but because the panel encodes different trade-offs [ESTABLISHED]. This is why §8's metric-selection principles matter more than any individual formula: the formulas are well-established (Chapters 2–7 catalogued them); the judgment about which apply, in which combination, for which stakeholders, is the craft that separates evaluation as measurement from evaluation as governance [ESTABLISHED]. The worked example is ultimately a study in making the implicit explicit — every number on the dashboard was chosen, and choosing well is the evaluator's actual job [ESTABLISHED].

## 10. Open Problems and Conclusion

Open problems include: metrics for open-ended generation (beyond n-gram overlap); metrics for reasoning and multi-step tasks; metrics for safety and alignment; metrics that capture real-world utility rather than proxy measures; and metrics for evaluating AI systems' impact on human capability and society [EMERGING].

ML evaluation metrics are the quantitative instruments that determine how we measure, compare, and improve AI systems. The field has developed a rich toolkit — classification, regression, ranking, calibration, robustness, fairness metrics — but the challenge is not having metrics but choosing the right ones for the right purpose. The central insight is that metrics are not neutral measurements but design decisions: they encode values, shape behavior, and determine what "good" means. As AI systems become more complex and consequential, the sophistication of our metrics must keep pace — measuring not just whether models work but whether they work well, safely, fairly, and reliably.

## Cross-References

- Chapter 101 (AI Evaluation Foundations; AIIS-21-101) — evaluation methodology and benchmarks.
- Chapter 103 (Foundation Model and Agent Evaluation; AIIS-21-103) — domain-specific metrics for modern AI.
- Chapter 16 (Information Retrieval; AIIS-16-*) — IR metrics (precision, recall, NDCG) applicable here.
- Chapter 17 (Supervised Learning; AIIS-04-017) — classification and regression tasks being evaluated.
- Chapter 104 (AI Safety; AIIS-21-104) — safety metrics and evaluation.
- Chapter 95 (HCI Evaluation; AIIS-19-095) — human-centered evaluation metrics.

## References / Further Reading

- "The Elements of Statistical Learning" by Hastie, Tibshirani, Friedman — foundational ML metrics.
- "Pattern Recognition and Machine Learning" by Bishop — probabilistic metrics.
- Powers, D. M. W. "Evaluation: From Precision, Recall and F-Measure to ROC, Informedness, Markedness & Correlation." *Journal of Machine Learning Technologies* 2(1), 2011.
- Guo, C., et al. "On Calibration of Modern Neural Networks." *ICML 2017*.
- Lakshminarayanan, B., et al. "Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles." *NeurIPS 2017*.
- Angelopoulos, A. N., & Bates, S. "Conformal Prediction: A Gentle Introduction." *Foundations and Trends in ML*, 2023.
- "Fairness and Machine Learning" by Barocas, Hardt, Narayanan — fairness metrics.
- "Adversarial Machine Learning" surveys — robustness evaluation.
- "Evaluation Metrics for Information Retrieval" — IR metrics survey.
