---
title: "DOMAIN 03 — PHILOSOPHY OF MEDICINE, MEDICAL EPISTEMOLOGY AND MEDICAL ETHICS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_003/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "I — Foundations of Medical Science"
domain: 03 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 005"
blueprint_reference: "`blueprint/department_01_foundations.md` (Domain 3)"
prerequisites: "Domain 01 (General Medicine and Medical Science) strongly recommended"
---
# DOMAIN 03 — PHILOSOPHY OF MEDICINE, MEDICAL EPISTEMOLOGY AND MEDICAL ETHICS

## Treatise on the Conceptual Foundations of Medical Knowledge and Medical Practice

**Department:** I — Foundations of Medical Science
**Domain:** 03 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 005
**Blueprint reference:** `blueprint/department_01_foundations.md` (Domain 3)
**Prerequisites:** Domain 01 (General Medicine and Medical Science) strongly recommended

---






## TREATISE — PART 005: THE STATISTICAL IMAGINATION — PHILOSOPHY OF STATISTICS, CLINICAL INFERENCE, AND THE MANAGEMENT OF UNCERTAINTY

*This installment deepens §13.BIS of Part 003 (the philosophy of evidence) and Ch. 7–8 of Parts 001–002 by developing the philosophy of statistics as applied to medicine in full. It asks what statistical inference *is*, what the p-value does and does not license, how diagnostic test performance depends on the population in which it is measured, how clinical prediction models generalize, how rational decision proceeds under genuine uncertainty, and what the replication crisis of the last decade means for a discipline whose evidence base is statistical. Where claims are contested, contested status is flagged.*

---

# PART I — THE INFERENTIAL FRAMEWORKS: FREQUENTISM, BAYESIANISM, AND THE MEANING OF PROBABILITY

### 5.1 What probability means — and why medicine cannot avoid the question

Statistics enters medicine at the point where knowledge runs out. A single patient's presentation is never itself a proof; it is an instance from which the clinician must infer a class, a cause, a prognosis, or a treatment response. Every such inference is probabilistic, and every use of probability presupposes an interpretation of what probability *is*. The three main interpretations have direct clinical consequences.

- **Frequentist (aleatory) probability**: probability is the long-run relative frequency of an event in repeated trials. "This drug lowers mortality by 20%" means: across infinitely many replicate trials, the treated group's event rate is 0.8 times the control group's. Frequency interpretations make sense for populations; they are awkward for singular propositions ("this particular patient will benefit"), for parameters (a fixed unknown quantity cannot have a frequency), and for probabilities that are not repeated (the probability that this genome variant is causal — there is only one genome).
- **Subjective/Bayesian probability**: probability is a degree of belief, ideally coherent (avoiding Dutch-book vulnerability) and updated by evidence via Bayes's theorem. This interpretation handles singular events and parameters naturally, but makes inference dependent on priors — which are themselves judgments that can be disputed.
- **Propensity interpretation** (Popper): probability is a real physical disposition of a system (this coin's tendency to land heads), neither frequency nor belief. Attractive metaphysically; operationally close to frequentism for most clinical uses.

The clinical stakes of the choice are not merely philosophical. Whether one says "the p-value is 0.04, therefore we reject" (frequentist decision procedure) or "the posterior probability of benefit is 87%, therefore we prescribe" (Bayesian decision) produces different thresholds, different reporting norms, and different ways of handling the accumulated body of evidence. Medicine has historically been overwhelmingly frequentist in its inferential machinery while being implicitly Bayesian in its clinical reasoning — a mismatch that is itself a source of error and that this section unpacks.

**Uncertainty flag:** the frequentist–Bayesian dispute is philosophically deep and practically consequential, but many "practical" disagreements between the frameworks dissolve once both sides agree on the same model, priors, and loss functions. The literature often dramatizes the conflict beyond what the mathematics warrants (see also the discussion of "hybrid" approaches below).

#### 5.1.1 Why the distinction matters in medicine specifically

Medicine differs from physics or engineering in three ways that make the interpretation of probability matter more. First, trials are never truly repeated in the strong sense — each patient is unique, trials sample populations once, and "replication" is a metaphor for what actually happens. Second, decisions must be made for individuals, not populations: a treatment that lowers population mortality 20% may harm this patient, and the clinician needs a probability *about this patient*, which is not directly a population frequency. Third, the costs of error are asymmetric and ethically loaded — overtreatment and undertreatment are both harms, and the "right" trade-off depends on values, not just on the data.

### 5.2 Frequentist inference: what p-values license and what they do not

The dominant inferential machinery of evidence-based medicine is Neyman–Pearson hypothesis testing: define a null hypothesis H₀ (typically "no effect"), compute a test statistic, and reject H₀ if the p-value — the probability, assuming H₀ is true, of obtaining data at least as extreme as observed — falls below an alpha threshold (conventionally 0.05). This procedure has five features that are routinely misunderstood.

1. **The p-value is not the probability that H₀ is true.** It is P(data | H₀), not P(H₀ | data). The confusion is so common that the American Statistical Association issued an official statement in 2016 (Wasserstein and Lazar, *The American Statistician*) declaring: "A p-value is the probability of obtaining at least as extreme results assuming the null hypothesis is correct" and explicitly warning against interpreting it as "the probability that the studied hypothesis is true." Bayesian posterior probabilities *are* the latter, and confusing the two is the single most consequential statistical error in medicine.
2. **The p-value is not the probability that the result is due to chance alone in the way clinicians often intend.** It is computed under a specific null and model; violations of model assumptions (non-normality, clustering, informative dropout, multiplicity) distort it.
3. **Statistical significance is not clinical significance.** With large samples, trivially small effects achieve p < 0.001. The effect size and its confidence interval are what matter clinically.
4. **Absence of significance is not evidence of absence.** A non-significant result is compatible with real effects that the study was too small to detect (low power), with effects masked by confounding, or with heterogeneity.
5. **P-values do not accumulate across studies by being "counted."** Meta-analysis must be done properly on effect sizes, not by tallying significant versus non-significant results — which throws away magnitude information and can produce the "file drawer" bias (see §C.1).

The ASA's six principles (2016) deserve restating because they are the closest thing statistics has to an official charter: (1) p-values indicate incompatibility between data and a specified statistical model; (2) they do not measure the probability that the studied hypothesis is true or that the data were produced by random chance alone; (3) scientific conclusions and business/policy decisions should not be based on p-value thresholds alone; (4) proper inference requires full reporting and transparency; (5) a p-value, or statistical significance, does not measure the size of an effect or the importance of a result; (6) by itself, a p-value does not provide a good measure of evidence regarding a model or hypothesis.

#### 5.2.3 Multiplicity: family-wise error, false discovery rates, and modern corrections

When many hypotheses are tested simultaneously — a genome-wide association study tests millions of variants; an outcomes study examines dozens of endpoints — the probability of at least one false positive grows. Two distinct error frameworks exist:

- **Family-wise error rate (FWER)**: the probability of making *any* false rejection among the family of tests. The Bonferroni correction (divide alpha by the number of tests) controls FWER but is conservative and loses power.
- **False discovery rate (FDR)**: the expected proportion of false positives among all rejected hypotheses. The Benjamini–Hochberg procedure controls FDR and is more powerful for exploratory analyses — appropriate when the goal is to identify candidates for follow-up rather than to make definitive claims. Genomics adopted FDR control early; clinical trials rarely test hypotheses at genome scale, so FWER remains the relevant standard, but the same logic applies to multi-endpoint trials (e.g., a trial with five secondary endpoints needs some multiplicity adjustment or a clear pre-specification of which endpoint is primary).

**Uncertainty flag:** the choice between FWER and FDR control is not merely technical; it encodes what kind of error the field considers worse. In confirmatory clinical trials, a false positive can lead to widespread adoption of an ineffective treatment — the cost is borne by patients. In exploratory research, a false positive wastes a follow-up study — the cost is borne by the research budget. The framework choice should reflect the cost structure.

#### 5.2.4 The confidence interval as the better summary

The confidence interval (CI) is more informative than the p-value because it reports a range of plausible values for the effect. But it too is misunderstood: a 95% CI does not mean there is a 95% probability that the true effect lies in this interval (the interval is fixed once computed; the parameter is fixed; the randomness is in the procedure). The correct statement is: if the procedure were repeated infinitely, 95% of the intervals would contain the true value. This is technically correct but practically close to what people want to know, which is why CIs are often interpreted Bayesian-style — and the frequentist is technically right but pragmatically unhelpful. This tension is one reason many methodologists now recommend reporting both frequentist and Bayesian summaries.

**Uncertainty flag:** the "p < 0.05" convention is arbitrary — Fisher chose 0.05 as a convenient conventional threshold, not a principled one, and Neyman's framework institutionalized it. Whether thresholds should be 0.05, 0.005 (as some have proposed, e.g., Benjamin et al. 2018), or eliminated entirely in favor of estimation is an open debate. The defensible position is that thresholds are reporting conveniences, not epistemic facts; the evidence is the effect size, the interval, and the totality of the data.

#### 5.2.5 The "p-hacking" spectrum

The garden of forking paths (Gelman and Loken) describes how researchers' many small decisions — which covariates to include, which subgroup to examine, when to stop recruitment, which outcome to report — create effective multiplicity even without formal "fishing." Each decision is defensible in isolation; the aggregate inflates the false-positive rate far beyond nominal alpha. The result is that published medical literature systematically overstates effect sizes — the "winner's curse" or regression to the mean of published estimates. This is not primarily a problem of dishonest researchers but of a publication and incentive system that rewards significant results.

### 5.3 Bayesian inference in clinical medicine: priors, likelihoods, and the diagnostic use of Bayes's theorem

Bayesian inference formalizes how evidence updates belief. In clinical terms:

**Posterior odds = Prior odds × Likelihood ratio**

or equivalently **P(disease | test result) = P(test result | disease) × P(disease) / P(test result)**.

#### 5.3.1 The prior as clinical judgment made explicit

The prior probability of disease — the prevalence in the relevant population — is not a neutral input; it is a judgment about which population the patient belongs to. The same test result means different things in a screening program (low prevalence) versus a specialty clinic (high prevalence). The Bayesian framework makes this dependence explicit, while the frequentist framework tends to hide it. Clinicians who "intuitively" Bayes are doing so through experience; the formal framework makes the reasoning auditable and correctable.

#### 5.3.2 Bayes's theorem in diagnosis: the worked example

A mammogram has sensitivity ~90% and specificity ~90% (simplified). In a screening population with 1% prevalence, a positive mammogram yields a positive predictive value of only ~8% — meaning 92% of positive results are false positives. In a high-risk clinic with 20% prevalence, the same test yields a PPV of ~69%. The test did not change; the prior did. This is the single most important quantitative lesson in diagnostic reasoning, and it explains why screening programs generate so many false positives — a point that is routinely mishandled in public communication about screening (see also Domains 25, 64–65 on screening programs and epidemiology).

#### 5.3.3 Bayesian clinical trials and adaptive designs

Bayesian methods are increasingly used in clinical trials: they allow continuous monitoring, adaptive sample sizes, and probability statements about treatment benefit ("the probability that treatment A is better than B is 94%") that are more intuitive to clinicians and patients than p-values. Critics note that Bayesian trials depend on priors that may be optimistic or biased, and that "probability of benefit" statements can be misread as frequentist guarantees. The defensible position: Bayesian methods are a legitimate alternative when priors are defensible and pre-specified, but they do not eliminate the need for skepticism about model assumptions — they relocate the assumptions into the prior.

#### 5.3.4 Objective Bayes and the problem of priors

The most persistent objection to Bayesian methods is the dependence on subjective priors. "Objective Bayes" attempts to construct priors from the data or from formal principles (Jeffreys priors, reference priors) to reduce subjectivity, but the results depend on the choice of "objective" prior — a meta-level judgment. In clinical practice the relevant priors are often well-defined by prevalence data, and sensitivity analyses showing how conclusions change across plausible priors are the standard safeguard. The philosophical point: priors are not optional; they are implicit in every inference. The Bayesian framework merely makes them explicit and auditable.

#### 5.3.5 Sequential updating and the accumulation of evidence

One of the deepest strengths of the Bayesian framework is its natural handling of sequential evidence. Each new test result, each new trial, each clinical observation updates the posterior — there is no need to "restart" the analysis. This matches clinical reasoning (the clinician updates beliefs as information arrives) and explains why Bayesian methods are preferred for adaptive trial designs and for integrating multiple diagnostic tests. The frequentist framework handles sequential data poorly — repeated looks at accumulating trial data inflate the type-I error rate, which is why group-sequential frequentist designs require alpha-spending functions, while Bayesian designs handle continuous monitoring naturally. This is not a technical nicety; it reflects a genuine difference in how the two frameworks conceptualize evidence.

### 5.4 The hybrid reality: what medicine actually does

Contemporary medical statistics is a pragmatic hybrid: frequentist machinery (p-values, CIs, randomization-based inference) wrapped around an implicitly Bayesian clinical reasoning process (priors from prevalence and experience, likelihoods from test characteristics, posterior judgments about individual patients). The mismatch generates errors: clinicians who treat p < 0.05 as "proof" (frequentist ritual) while simultaneously treating a single dramatic case report as compelling evidence (informal Bayesianism). Making the two explicit — and acknowledging where each is appropriate — is the practical payoff of the philosophy of statistics for medicine.

| Dimension | Frequentist approach | Bayesian approach |
|---|---|---|
| What probability means | Long-run frequency of procedure outcomes | Degree of belief, updated by evidence |
| Typical output | p-value, confidence interval | Posterior distribution, credible interval, probability of benefit |
| Treatment of priors | Priors excluded from formal inference | Priors explicit and quantified |
| Singular events | Awkward (no frequency for "this patient") | Natural (subjective probability applies) |
| Decision-making | Null-hypothesis significance testing; Neyman–Pearson | Expected utility maximization given posterior |
| Main vulnerability | Misinterpretation of p-values; p-hacking | Prior sensitivity; subjective inputs |
| Best suited to | Estimating effects in populations; regulatory decision rules | Individual patient decisions; diagnostic reasoning; adaptive trials |

---

# PART II — DIAGNOSTIC AND PREDICTIVE STATISTICS: TESTS, MODELS, AND DECISIONS

### 5.5 Diagnostic test evaluation: the 2×2 table and its discontents

Every diagnostic test is evaluated against a reference standard, producing a 2×2 table: true positives (TP), false positives (FP), true negatives (TN), false negatives (FN). From this table derive sensitivity (TP/(TP+FN)), specificity (TN/(TN+FP)), positive predictive value (TP/(TP+FP)), negative predictive value (TN/(TN+FP)), positive and negative likelihood ratios, and diagnostic odds ratio.

#### 5.5.1 The dependence of predictive values on prevalence

As shown in §5.3.2, PPV and NPV depend on prevalence, while sensitivity and specificity are (in theory) prevalence-independent. This has a practical consequence: a test's "accuracy" quoted in a paper is not portable across settings. A test with 95% sensitivity and 95% specificity has a PPV of 95% at 50% prevalence but only ~49% at 1% prevalence. The likely ratios (LR+ and LR−) are the prevalence-independent quantities, and the correct clinical use is to multiply the prior odds by the likelihood ratio to obtain posterior odds — the Bayesian formulation that makes the population-dependence explicit.

#### 5.5.2 Verification bias and spectrum bias

Two biases systematically distort test evaluation. **Verification bias** (work-up bias): the reference standard is applied differentially — diseased patients are more likely to be verified than non-diseased, inflating sensitivity and deflating specificity. **Spectrum bias**: test performance varies with disease severity — a test evaluated on hospitalized severe cases and healthy controls will show inflated performance compared to its performance in the ambiguous middle cases where it will actually be used. Both are instances of the broader problem that test characteristics are population-dependent, and both are routinely ignored in the medical literature's reporting of diagnostic accuracy studies (STARD guidelines were developed partly to address this).

#### 5.5.3 The likelihood-ratio framework as the clinically correct summary

For sequential diagnostic reasoning — start with prior, update with test 1, update with test 2 — the likelihood-ratio framework is the right tool. LR+ = sensitivity/(1−specificity); LR− = (1−sensitivity)/specificity. An LR+ > 10 is "very strong" evidence for disease; 5–10 strong; 2–5 moderate; 1–2 small; 0.5–1 minimal; 0.2–0.5 small against; 0.1–0.2 moderate against; <0.1 strong against (Sackett's conventions — themselves somewhat arbitrary but useful heuristics). The framework's virtue is that it makes explicit that each test *updates* rather than *decides*, which matches how diagnosis actually proceeds.

#### 5.5.4 ROC curves, the AUC, and the Youden index

The 2×2 table collapses a continuous test result into a single cutoff. The ROC curve generalizes this: it plots sensitivity against (1 − specificity) across all possible cutoffs, and the area under the curve (AUC) summarizes discrimination across all thresholds — 0.5 is chance, 1.0 is perfect. The Youden index (sensitivity + specificity − 1) identifies the cutoff maximizing the sum of the two. The philosophical caveat: AUC summarizes discrimination averaged across thresholds, which may not correspond to any clinically relevant operating point — a test with excellent AUC may be useless at the threshold where it would actually be applied, and a test with modest AUC may be decisive at its chosen cutoff. Reporting the full ROC curve, not just the AUC, is the methodologically honest practice.

### 5.6 Clinical prediction models: building, validating, and the generalization problem

Prognostic and diagnostic prediction models — scores, algorithms, risk calculators — are among the most consequential statistical artifacts in medicine. The APACHE score for ICU mortality, the Wells score for pulmonary embolism, the CHA₂DS₂-VASc score for stroke risk in atrial fibrillation, the FRAX tool for fracture risk: these compress multivariable statistical models into usable clinical tools.

#### 5.6.1 Discrimination and calibration: the two dimensions

A prediction model must be evaluated on two distinct dimensions. **Discrimination** is the ability to separate those who will have the event from those who will not — measured by the c-statistic (area under the ROC curve), where 0.5 is chance and 1.0 perfect. **Calibration** is the agreement between predicted probabilities and observed frequencies — if the model predicts 20% risk, does 20% of that group actually experience the event? A model can discriminate well but be miscalibrated (overestimating risk for everyone), or be well-calibrated but non-discriminating (predicting the population average for everyone — perfectly calibrated, useless).

The methodological literature (Steyerberg, *Clinical Prediction Models*; the TRIPOD reporting guidelines) emphasizes that most published prediction models are never externally validated. A model developed in one hospital's population may not transport to another — the generalization problem is the central epistemic challenge for clinical prediction.

#### 5.6.2 Overfitting and the optimism of development cohorts

Models are typically developed by fitting to the same data used to evaluate them, producing optimism — apparent performance that exceeds true performance. The standard remedies (cross-validation, bootstrap resampling for internal validation, shrinkage of coefficients) address statistical overfitting, but cannot address *structural* overfitting: modeling decisions (variable selection, functional forms, interaction terms) made by inspecting the data. This is the "researcher degrees of freedom" problem applied to prediction modeling.

#### 5.6.3 The interpretability–accuracy trade-off and the return of the clinician

There is an active debate about whether complex ("black box") prediction models — gradient-boosted trees, neural networks — outperform traditional logistic regression in clinical prediction. Some studies suggest marginal gains in discrimination at the cost of interpretability. The defensible position: for most clinical prediction problems, well-built logistic regression models perform nearly as well as machine learning methods, and the interpretability advantage is substantial for clinical trust and error detection. Machine learning may add value where interactions are complex and data abundant — radiology image analysis, for example — but the generalization and calibration problems apply equally.

#### 5.6.4 From statistical performance to clinical utility: decision-curve analysis

A model can have excellent discrimination and calibration yet provide no net benefit if it leads to more harmful interventions than it prevents. Decision-curve analysis (Vickers and Elkin, 2006) evaluates models in terms of **net benefit** — the benefit of true positives minus the harm of false positives, weighted by the threshold probability at which a clinician would act. A model is useful only if its net benefit exceeds both "treat everyone" and "treat no one" across the range of plausible thresholds. This reframes the evaluation question from "how accurate is the model?" to "does using the model improve decisions compared to the alternatives?" — a question that is closer to what clinicians actually care about and that exposes the limitations of purely statistical metrics.

### 5.7 Decision theory under uncertainty: thresholds, expected utility, and the rule of three

Diagnosis is not merely inference; it is a prelude to action. The decision-theoretic framework makes explicit that the "correct" diagnosis depends on the costs of the possible errors and the benefits of treatment.

#### 5.7.1 The treatment threshold

Pauker and Kassirer's treatment-threshold model: the decision to treat depends on the probability of disease and the ratio of treatment harms to benefits. If treatment has benefit B when disease is present and harm H when disease is absent, the treatment threshold probability is P* = H/(B+H). Below P*, don't treat; above, treat. This formalizes what clinicians do intuitively — aggressive treatment for dangerous treatable conditions with low treatment risk (low threshold), conservative treatment for self-limited conditions (high threshold) — and makes explicit that the threshold is value-laden, not purely epistemic.

#### 5.7.2 Expected utility and its limits

Expected utility theory says: choose the action maximizing expected utility = Σ P(outcome|action) × U(outcome). This is the formal basis of cost-effectiveness analysis and shared decision-making. Its limits are philosophical as well as practical: (a) utilities are hard to elicit and may be unstable; (b) expected utility can produce counterintuitive results in cases with catastrophic downside (the "St. Petersburg paradox" type problems); (c) patients may not be expected-utility maximizers — they exhibit probability weighting, loss aversion, and framing effects (Kahneman and Tversky's prospect theory). The clinical implication: decision analysis informs but does not dictate; the patient's own risk attitude is part of the decision.

#### 5.7.3 The rule of three and sequential reasoning

When a test is negative, how confident can one be that disease is absent? If a test has sensitivity s and the pre-test probability is p, the post-test probability of disease after a negative test is given by the Bayesian calculation. A useful heuristic — the "rule of three" — states that if n consecutive patients with a condition all have a negative test, the upper 95% confidence bound on the false-negative rate is approximately 3/n. This rule is widely used in emergency medicine (e.g., ruling out pulmonary embolism with serial D-dimer and imaging) and illustrates how sequential negative evidence updates confidence — though it requires the tests to be truly independent, which is often not the case.

#### 5.7.4 Value of information: when more testing is worth it

The decision-theoretic framework also answers the question of whether additional testing is warranted. The **expected value of perfect information** (EVPI) is the maximum amount one would pay to eliminate all uncertainty — the expected improvement in decision quality if the true state were known. In practice, tests provide partial information, and the relevant quantity is the **expected value of sample information** (EVSI) — the expected improvement from a specific test. If EVSI exceeds the cost (financial, temporal, and in terms of patient burden), the test is worth doing. This formalizes the clinical intuition that "we need more information before deciding" and provides a principled basis for choosing among tests, including the choice to do no further testing.

### 5.8 Communicating uncertainty: the clinical and ethical dimension

The statistical machinery produces numbers; the clinical encounter requires translation. Communicating uncertainty — "there is a 30% chance this is X, a 50% chance it is Y, and a 20% chance it is Z" — is both technically difficult and ethically fraught.

#### 5.8.1 The formats matter

Studies consistently show that patients understand natural frequencies ("10 out of 100 people like you will have this happen") better than percentages ("10% risk"), better than relative risks ("50% reduction" — which without the base rate is misleading), and better than verbal descriptors alone ("unlikely" means different things to different people). The framing effect — presenting the same information as survival versus mortality — can swing treatment preferences substantially (McNeil and colleagues' classic studies on surgery versus radiation for cancer). The ethical implication: uncertainty communication is not neutral; the format is a choice with consequences.

#### 5.8.2 Uncertainty tolerance and shared decision-making

Different patients have different tolerance for uncertainty — some prefer maximal information and shared decision-making, others prefer physician recommendation. The statistical concepts (probability, confidence, likelihood) must be translated into the patient's framework, not the statistician's. This is where the philosophy of statistics meets the narrative medicine of §10.BIS: the numbers are necessary but not sufficient; they must be embedded in a story the patient can use.

---

# PART III — THE REPRODUCIBILITY CRISIS AND THE FUTURE OF CLINICAL STATISTICS

### 5.9 The replication crisis: what it means for medical evidence

The "replication crisis" — the discovery that many published findings, especially in psychology and biomedicine, cannot be replicated — has direct implications for evidence-based medicine. The Open Science Collaboration (2015) replicated 100 psychology studies and found only ~36% produced significant results in the same direction. Similar efforts in biomedicine (e.g., the Reproducibility Project: Cancer Biology) have found replication rates in the 40–60% range. Whether this is "crisis" or "correction" is contested, but the implications are clear: a substantial fraction of the published medical literature is less reliable than its citation counts suggest.

#### 5.9.1 The causes: not just fraud

The causes of non-replication are multiple and mostly systemic: (a) **publication bias** — negative results are less likely to be published, so the published literature overstates effects; (b) **low statistical power** — many studies are too small to detect real effects reliably; (c) **p-hacking and researcher degrees of freedom** — as described in §5.2.2; (d) **heterogeneity** — effects may be real but context-dependent, so they don't replicate across populations; (e) **measurement error** — unreliable instruments attenuate true effects; (f) **fraud and QRPs** (questionable research practices) — a minority but real contribution. The defensible position: most non-replication is not fraud but the predictable consequence of a system that rewards significant results and penalizes null findings.

#### 5.9.2 The responses: pre-registration, registered reports, and open data

The methodological responses have been substantial: trial pre-registration (ClinicalTrials.gov, WHO ICTRP), registered reports (journals committing to publish based on peer review of the protocol before results are known), open data requirements, and statistical reforms (the ASA statement, the move toward estimation over testing). Whether these reforms will restore confidence in the literature is uncertain — the incentive structures that produced the problem are slow to change — but they represent a genuine methodological self-correction.

#### 5.9.3 The implication for clinical practice

For the clinician, the replication crisis means: treat single studies as provisional; weight meta-analyses and systematic reviews over individual trials; be skeptical of dramatic effect sizes from small studies; and recognize that "established" treatments may rest on a weaker evidence base than their authority suggests. This is not nihilism — most major treatments rest on replicated evidence — but it is epistemic humility about the literature.

### 5.10 Statistics as ethics: the moral dimension of inference

The philosophy of statistics has an ethical dimension that is easy to overlook. Statistical practices — p-hacking, selective reporting, HARKing (hypothesizing after results are known), salami slicing (publishing one dataset as multiple papers), and outright fabrication — are not merely methodological failures but ethical violations: they deceive the scientific community, waste research resources, and can harm patients through adoption of ineffective or harmful treatments.

#### 5.10.1 The researcher degrees of freedom problem as an ethical problem

The garden of forking paths is not just a statistical issue; it is an ethical one because the researcher *chooses* the path. The decision to exclude an outlier, to analyze a subgroup, to report one of several outcomes — each is a choice that affects the conclusions drawn. The ethical obligation is to make these choices transparent (pre-registration, reporting standards) or to acknowledge them explicitly (sensitivity analyses showing whether conclusions depend on analytic choices).

#### 5.10.2 Fraud detection and the limits of self-correction

Statistical methods can detect some fraud — the GRIM test (granularity-related inconsistency of means) and SPRITE (scaling and plotting to inspect reported data) can identify impossible or implausible data patterns. But most fraud is detected by whistleblowers or by failed replications, not by statistical screening. The ethical framework of research integrity — fabrication, falsification, plagiarism as the "FFP" triad — is the formal structure, but the informal culture of "publish or perish" creates the incentives that FFP exploits.

### 5.11 What philosophy of statistics contributes to medicine

The philosophy of statistics makes several contributions that are not captured by statistical methodology alone:

1. **Clarity about what inference is** — distinguishing estimation from testing, frequency from belief, significance from importance.
2. **Awareness of the interpretive dimensions** — recognizing that statistical procedures embed philosophical commitments (about probability, about evidence, about decision) that are not neutral.
3. **Critical evaluation of conventions** — questioning whether p < 0.05, 95% CIs, and related conventions are justified or merely conventional.
4. **Integration with clinical reasoning** — showing how statistical concepts (likelihood ratios, predictive values, decision thresholds) connect to the clinical judgment described in §14.BIS.
5. **Ethical analysis of statistical practice** — recognizing that how we do statistics is not just a methodological choice but an ethical one.

The defensible conclusion: statistics is not a neutral tool but a framework of assumptions and conventions that must be understood to be used well. The philosophy of statistics provides the conceptual clarity that methodological training alone does not.

---

## CONTINUITY NOTES FOR PART 006

Part 005 has completed the deep development of philosophy of statistics/uncertainty. Remaining deferred items per the master blueprint's unallocated allocation: animal experimentation ethics, forensic/psychiatric ethics, and the history of bioethics. Part 006 should cover the history of bioethics (landmark cases, codes, and their philosophical lessons) — and may fold forensic psychiatry and animal research into it as "the archive of moral failure and its lessons" or defer them to a final Part 007. After that, remaining work: full annotated bibliography, case-study expansions, quality audit, and distribution of the remaining ~40,000 words toward the 75,000-word target.
