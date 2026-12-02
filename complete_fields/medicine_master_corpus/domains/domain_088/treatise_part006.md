---
title: "DOMAIN 088 — ARTIFICIAL INTELLIGENCE, MACHINE LEARNING AND COMPUTATIONAL MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_088/treatise_part006.md
document_type: treatise
last_reviewed: 2026-11-30
department: "XVIII — Medical Technology and Digital Health"
domain: 088 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 006"
blueprint_reference: "`blueprint/department_18_technology.md`"
---
# DOMAIN 088 — ARTIFICIAL INTELLIGENCE, MACHINE LEARNING AND COMPUTATIONAL MEDICINE

## Treatise — Part 006: Model Pathologies — Shortcut Learning, Label Leakage, Distribution Shift, Adversarial Fragility and the Limits of Mitigation

**Department:** XVIII — Medical Technology and Digital Health
**Domain:** 088 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 006
**Blueprint reference:** `blueprint/department_18_technology.md`

---

*Continuity note: Part 006 deepens CG-06, the chapter group on model pathology. Parts 003–005 established what medical AI can do and how to evaluate it; this installment asks a more uncomfortable question: why do medical AI systems fail in ways that benchmark performance does not reveal? The pathology literature matters because most consequential failures are not random errors but systematic, mechanistically interpretable behaviors — models learning the wrong thing, confidently. The same epistemic discipline applies: a pathology is not a defect in the code alone but a mismatch between what the model learned, what the data encoded and what the deployment context demands.*

---

## 27. MODEL PATHOLOGY AS A SCIENTIFIC OBJECT

### 27.1 Failure is not noise

Most discussions of medical AI failure treat errors as stochastic — the residue of irreducible uncertainty that no model could eliminate. The pathology literature treats failure as structured. Models fail in characteristic ways because they optimize a surrogate objective on a particular dataset under particular inductive biases, and those choices leave fingerprints. A model trained to detect pneumonia from chest radiographs learns whatever features discriminate the training labels, which may include scanner models, hospital-specific post-processing, laterality markers or the presence of support devices that correlate with disease labels in the source population. A sepsis early-warning model learns the documentation rhythms of the hospital that generated its training data — when nurses chart vitals, which labs are ordered for which patients — as much as it learns physiology. A risk model trained on insured populations learns insurance status as a proxy for access to care.

Pathology, in this framing, is the study of these systematic behaviors: their mechanisms, their signatures, their detectability and their remediation limits. It is worth treating pathology as a first-class scientific object because mitigation strategies differ by pathology type. Recalibration fixes calibration drift but not shortcut learning. More data fixes some distribution shift but not label leakage. Fairness constraints fix one metric while worsening another. Understanding *which* pathology is present determines whether any intervention can help.

### 27.2 A working taxonomy

The table below summarizes the principal pathologies relevant to clinical ML. The categories overlap — leakage can produce shortcuts, shift can masquerade as shortcut learning, and unfairness can be a consequence of any of them — but the distinctions matter for diagnosis and remedy.

**Table 6.1 — Taxonomy of medical AI pathologies**

| Pathology | Mechanism | Typical signature | Detectability | Primary remedies |
|-----------|-----------|-------------------|---------------|------------------|
| Shortcut learning | Model exploits spurious correlates of the label | Performance collapses when correlate absent; high AUC with implausible features | Moderate (requires ablation, counterfactuals, subgroup analysis) | Feature audit, counterfactual data, causal constraints, prospective testing |
| Label leakage | Target information encoded in inputs or preprocessing | Near-perfect training metrics; failure at deployment | High if detected early; often missed | Temporal ordering audits, pipeline review, site-holdout |
| Covariate shift | Input distribution changes; conditional P(Y|X) stable | Input feature drift precedes performance drop | Moderate (drift monitors) | Recalibration, importance weighting, retraining |
| Prior-probability shift | P(Y) changes; P(X|Y) stable | Calibration degrades; discrimination may hold | High with monitoring | Prior correction, threshold adjustment |
| Concept drift | P(Y|X) itself changes | Discrimination falls despite stable inputs | Moderate–low | Frequent retraining, mechanistic review |
| Label noise / annotation error | Training labels are wrong or unstable | Ceiling on achievable performance; inconsistency across sites | Low without duplicate annotation | Multi-rater studies, adjudication, robust losses |
| Confounding by indication | Treatment or documentation patterns encode clinical judgment | Model predicts "who gets treated" rather than "who is sick" | Moderate (requires causal reasoning) | Causal framing, target redesign, propensity-aware evaluation |
| Adversarial fragility | Small input perturbations flip predictions | Implausible confidence on corrupted inputs | Moderate (requires adversarial testing) | Adversarial training, input sanitization, abstention |
| Subgroup underperformance | Average metrics mask heterogeneity | Unequal calibration/discrimination across strata | Requires subgroup analysis by design | Stratified evaluation, targeted data collection, fairness constraints |
| Silent failure | Model outputs remain plausible while inputs are out-of-distribution | Confidence unchanged on novel inputs | Low (this is the pathology's point) | OOD detectors, uncertainty gates, human-in-loop rules |

*(Uncertainty: the taxonomy is a working scaffold, not an exhaustive partition. Real deployments exhibit mixtures — a shortcut learned because of leakage, preserved by shift and masked by subgroup heterogeneity. Clinical diagnoses of pathology should be probabilistic and evidence-based, not categorical.)*

### 27.3 Why pathologies matter more than raw accuracy

A model with 90% AUC that fails silently on a new scanner is more dangerous than a model with 80% AUC that reports calibrated uncertainty and abstains appropriately. Pathology analysis shifts attention from aggregate performance to *where and why* performance comes from. In medicine, where the cost of a confident error can exceed the cost of an honest abstention, this distinction is the difference between a tool and a hazard.

---

## 28. SHORTCUT LEARNING: WHAT MODELS ACTUALLY LEARN

### 28.1 The mechanism

Shortcut learning is the tendency of models to exploit features that correlate with the label in the training distribution but do not reflect the causal or clinically intended relationship. Deep networks are unusually susceptible because they will use any signal that reduces loss, including signals humans would consider illegitimate. In natural images, a cow classifier learned to key on grass backgrounds because most training photos of cows were taken in fields; remove the grass and accuracy collapsed. Medical analogues are pervasive and documented.

The canonical medical example: chest radiograph classifiers trained on large public datasets have been shown to exploit laterality markers, embedded text annotations, hospital-specific image processing and the presence of portable equipment as proxies for labels. A model distinguishing "pneumonia" from "normal" in a dataset assembled from multiple hospitals may learn the hospital rather than the disease, because hospital correlates with label prevalence. When deployed at a hospital not in training, or on images processed differently, performance degrades in ways that aggregate metrics in the source data never revealed.

### 28.2 Why medical data is unusually vulnerable

Medical datasets concentrate the conditions for shortcut learning. Labels are often noisy proxies for the true construct (billing codes for disease, report impressions for findings, survival for treatment response). Data are collected in specific institutions with specific workflows, so site, scanner, protocol and documentation practice are perfectly confounded with case mix in single-site datasets. Negative controls and counterfactuals are rare — we rarely have the same patient imaged without the finding, or the same tumor profiled before and after a known intervention.

Furthermore, clinical workflows mean that *who gets tested* is itself informative. A biopsy-proven label exists only for patients who underwent biopsy; a model trained on biopsy-confirmed cases learns features of biopsy candidates as much as features of disease. This is the intersection of shortcut learning and confounding by indication (Section 31.3), and it is one of the most consequential and least discussed pathologies in diagnostic AI.

### 28.3 Detecting shortcuts

Shortcut detection requires deliberate adversarial thinking about one's own model. Standard techniques include:

- **Feature attribution audits**: do the regions driving predictions correspond to anatomy and pathology, or to borders, markers, text overlays or equipment? Attribution methods themselves can be misleading — a saliency map that highlights a lesion may reflect a shortcut layered on top of real signal — but grossly implausible attribution is diagnostic.
- **Counterfactual and subgroup testing**: remove or alter the suspected shortcut (strip text overlays, swap scanner post-processing, restrict to one site) and measure performance change. A model whose AUC drops from 0.95 to 0.70 when hospital-specific artifacts are removed was largely measuring the hospital.
- **Negative-control tasks**: train the same architecture to predict an attribute that should be unpredictable from anatomy (e.g., scanner model from a cropped lung field, scheduling slot from an image). High performance on negative controls reveals exploitable confounds in the data.
- **Prospective and external evaluation**: the ultimate shortcut test is deployment where the shortcut is absent or differs. External validation is not merely a performance check; it is a confound-removal experiment.

*(Uncertainty: attribution and counterfactual methods detect *that* a shortcut exists more reliably than they identify *which* feature it is. Attribution methods disagree with each other, and counterfactual manipulations may change multiple variables at once. Shortcut forensics remains partly art.)*

### 28.4 Why shortcuts are hard to fix

Removing a known shortcut is often insufficient because models find substitutes. If scanner identity is removed, the model may key on noise texture, compression artifacts or reconstruction kernels — all of which are scanner-correlated. If site labels are dropped, institutional case-mix differences remain. The robust remedy is not feature removal but *causal alignment*: training data in which the label–shortcut correlation is broken or randomized, or model constraints that force reliance on the intended signal. In practice, such data are expensive or impossible to obtain, which is why shortcut pathologies persist even in well-validated models.

A sobering corollary: a model that performs well across many external sites may still be shortcut-dependent if the shortcut is universal (e.g., all sites use similar post-processing) or if evaluation sites share the confound with training sites. External validation reduces shortcut risk; it does not eliminate it.

---

## 29. LABEL LEAKAGE AND TARGET CONTAMINATION

### 29.1 What leakage is

Label leakage occurs when information about the target is available to the model through the input features or the preprocessing pipeline — not through generalization but through a pipeline artifact. In medicine, leakage takes distinctive forms because the data-generating process is itself clinical:

- **Temporal leakage**: using lab results, medications or outcomes that were recorded *after* the prediction timepoint. A "predict deterioration in the next 6 hours" model trained on the full ICU stay will appear excellent because it sees post-deterioration data.
- **Target-encoded leakage**: features derived from the label itself — e.g., a "severity score" computed from the same variables used to define the outcome, or medication features that encode the treatment decision the model is meant to predict.
- **Preprocessing leakage**: imputation, normalization or feature selection fit on the full dataset including test cases, so test-set information leaks into training statistics.
- **Identifier leakage**: patient IDs, encounter IDs or admission timestamps that correlate with labels because data were collected in temporal blocks (e.g., all COVID-positive cases from a specific month).
- **Documentation leakage**: clinical notes written after the outcome of interest (e.g., discharge summaries containing the diagnosis being predicted from pre-discharge notes).

### 29.2 Why leakage is insidious

Leakage produces models with suspiciously good performance — AUCs of 0.98 on tasks where clinical reality suggests 0.80 is excellent. The pathology is dangerous precisely because it masquerades as success. Leakage is often discovered only at deployment, when performance collapses, or not at all, when a leaked model is deployed on a pipeline that preserves the leakage (rare) — more commonly, it fails on the first honest evaluation.

The sepsis prediction literature provides cautionary examples: early widely deployed early-warning scores were later found to incorporate variables measured after sepsis onset or to define sepsis using the same criteria the model was trained to predict, inflating apparent performance. Re-analyses with strict temporal ordering substantially reduced estimated benefit.

### 29.3 Detection and prevention

Leakage prevention is a pipeline-discipline problem, not a modeling problem:

- **Strict temporal alignment**: every feature must be demonstrably available before the prediction timepoint, verified by timestamps, not by clinical intuition.
- **Pipeline isolation**: all preprocessing (imputation, scaling, feature selection, target encoding) must be fit inside cross-validation folds, never on the full dataset.
- **Site- and time-held-out evaluation**: leakage is often site- or era-specific; only holdout that mimics deployment reveals it.
- **Adversarial review**: treat any result that seems too good as a leakage suspect until proven otherwise. In clinical ML, "too good" is evidence of a bug until demonstrated otherwise.

*(Uncertainty: perfect leakage detection is impossible; subtle leaks — a feature that is a noisy proxy for the outcome measured slightly before the cutoff — can persist through careful review. The standard should be demonstrated temporal and causal justification for every feature, not merely absence of obvious leakage.)*

---

## 30. DATASET SHIFT: A TAXONOMY WITH DIFFERENT REMEDIES

### 30.1 The anatomy of shift

Distribution shift is the umbrella term for any change between training and deployment data distributions. The distinctions matter because different shifts require different responses:

**Covariate shift** — P(X) changes, P(Y|X) is stable. The patient population changes (different age mix, different case mix) but the relationship between features and outcome is the same. Example: a model trained at a tertiary referral center deployed at a community hospital. Remedies: importance weighting, recalibration, or retraining on representative data.

**Prior-probability shift** — P(Y) changes, P(X|Y) is stable. Disease prevalence changes (flu season, post-vaccine era) but feature distributions within each class are stable. This is common and usually benign for discrimination but devastating for calibration and threshold-based decisions. Remedies: prior correction (e.g., Saerens–Latinne–Decaestecker adjustment), threshold re-tuning, prevalence monitoring.

**Concept drift** — P(Y|X) itself changes. The relationship between features and outcome evolves: treatment standards change, definitions of disease are revised, new biomarkers alter the meaning of old measurements. Example: sepsis definitions changed in 2016 (Sepsis-3); models trained on older definitions encode outdated constructs. Remedies: scheduled retraining, mechanistic review of whether the target itself changed.

**Label shift / annotation drift** — the labeling process changes even if the underlying biology does not. A new documentation system, a new coding standard or a new clinician workforce changes what labels mean. Models trained on old labels inherit old label noise.

**Compound and temporal shift** — in real deployments, multiple shifts occur simultaneously and continuously. ICU populations drift with seasons, staffing, policies and epidemics. Radiology caseloads shift with screening program changes. The interaction of simultaneous shifts is the realistic case and the hardest to correct.

### 30.2 Why medical shift is structural, not incidental

Unlike image benchmarks where shift is often a domain-adaptation nuisance, medical shift is generated by the healthcare system itself. Hospital mergers change case mix. New guidelines change who gets tested and when. Payment reform changes documentation intensity. Public health events (pandemics, opioid crises) change disease prevalence overnight. Clinical trials select populations that differ systematically from practice populations. There is no deployment context that is guaranteed stable, which means every medical AI system is a drift-monitoring problem from day one.

### 30.3 Monitoring shift in practice
n
Effective drift monitoring combines input-side and output-side signals. Input-side monitors track feature distributions (population stability index, maximum mean discrepancy, classifier-based drift detection). Output-side monitors track prediction distributions, alert rates and case-mix proxies. Neither alone is sufficient: covariate shift can occur without output shift (benign), and output shift can occur without detectable input shift (concept drift). Monitoring should also track *subgroup* distributions because aggregate stability can mask subgroup drift — a model can remain calibrated on average while becoming miscalibrated for a growing minority.

A critical subtlety: the data needed to detect concept drift (true outcomes) arrive late and are themselves biased — only patients who received follow-up, tests or diagnoses generate labels. Drift monitoring is therefore partially blind by construction, and should be paired with mechanistic review of what could have changed clinically, not just statistically.

---

## 31. CONFOUNDING, INDICATION AND THE TARGET PROBLEM

### 31.1 The estimand pathology

A subtler pathology than leakage is **target misspecification**: the model predicts a well-defined quantity that is not the quantity clinicians need. Predicting "will this patient receive dialysis" differs from predicting "does this patient need dialysis"; predicting "30-day readmission" differs from predicting "preventable readmission"; predicting "ICU mortality" trained on patients admitted to ICU differs from predicting mortality risk among all comers. Each mismatch is a confounding-by-indication or selection-effect pathology.

The readmission literature illustrates this vividly. Models predicting 30-day readmission largely learn which patients were discharged with certain documentation, follow-up arrangements and social circumstances — i.e., they predict the administrative event, not the clinical risk. When used to target interventions, they may preferentially flag patients whose readmission was already arranged (planned procedures, chemotherapy cycles) rather than those at modifiable risk. The model is accurate for its actual estimand and useless for its intended one.

### 31.2 Confounding by indication in treatment-effect models

When the target involves treatment response or treatment recommendation, confounding by indication is the dominant pathology. Patients who receive a treatment differ systematically from those who do not — they are sicker, or healthier, or have different contraindications — so naive comparisons of treated vs. untreated outcomes are biased. Models trained on observational treatment data learn prescribing patterns: who doctors choose to treat, with what, under what circumstances. Deploying such a model as a treatment recommender can amplify existing biases, because it reproduces the historical allocation function rather than optimizing outcomes.

This pathology is why treatment-effect estimation requires explicit causal machinery — propensity scores, doubly robust estimators, marginal structural models, or randomized evidence — rather than predictive modeling alone. The distinction between prediction and causal effect estimation is not pedantic; it determines whether a model can support intervention claims at all. A model that predicts outcomes under observed treatment patterns cannot, by itself, predict outcomes under counterfactual treatment assignments.

### 31.3 Selection bias and verification bias

Two related pathologies deserve separate mention because they are pervasive in diagnostic AI. **Verification bias** occurs when the reference standard is applied selectively — only patients with positive screening tests get biopsies, so the training data systematically lacks confirmed negatives among screened-positive cases. A model trained on biopsy-verified cases learns a world where every screened-positive was verified, which is not the deployment world. **Spectrum bias** occurs when training cases are more clearly diseased or healthy than deployment cases — academic medical centers see referred, complex cases; screening programs see borderline cases. Both biases inflate apparent performance relative to deployment.

These are not fixable by better algorithms. They require study designs that mimic deployment: consecutive enrollment, complete verification or latent-class reference standards, and prespecified analysis of indeterminate cases. Much of the gap between published AI performance and real-world performance is attributable to these selection pathologies rather than to model quality per se.

---

## 32. ADVERSARIAL FRAGILITY AND INPUT ROBUSTNESS

### 32.1 The adversarial pathology

Adversarial examples — inputs modified by imperceptible perturbations that flip model predictions — were demonstrated in natural images and have analogues in medical data. In medical imaging, perturbations can be embedded in image noise, reconstruction parameters or acquisition settings rather than requiring malicious intent. A scanner firmware update that changes noise texture, a new compression standard, or a PACS system that alters windowing can function as an unintentional adversarial perturbation, degrading performance in ways invisible to standard validation.

The clinical significance of adversarial fragility is often overstated in popular accounts and understated in engineering ones. Deliberate adversarial attacks on deployed medical AI are rare because the attack surface is narrow and the attacker model unclear. The realistic threat is **accidental fragility**: models that fail under routine perturbations — slight rotations, intensity changes, different reconstruction kernels, motion artifacts — that clinicians routinely produce. Robustness testing should therefore emphasize realistic clinical perturbations, not worst-case adversarial examples.

### 32.2 Robustness testing as pathology screening

A robustness battery is a pathology screen applied to inputs. Standard perturbations for imaging include geometric transforms, intensity shifts, noise injection, compression, and cross-scanner/cross-protocol evaluation. For waveforms and EHR data, perturbations include sampling-rate changes, missing-channel dropout, unit errors, and timestamp jitter. For text, perturbations include negation, laterality, temporal expressions and formatting variation — because clinical language is adversarially structured by its need for precision.

Models that are fragile to realistic perturbations should not be deployed even if their clean-data metrics are excellent. Fragility is a pathology because it indicates the model's decision boundary lies in regions of input space that are clinically irrelevant — the model is responding to noise dimensions, not signal.

### 32.3 The deeper issue: invariance vs. sensitivity

Robustness failures reveal a tension at the heart of clinical ML. Some variation should be ignored (scanner noise, formatting), and some should be respected (a real change in lesion appearance). A model robust to everything is useless; a model sensitive to everything is fragile. The correct invariances are *clinical* invariances, defined by what a clinician would consider the same underlying condition. This is why robustness cannot be fully specified a priori — it depends on clinical judgment about which variations are meaningful. Medical AI robustness is therefore partly a clinical-knowledge problem, not purely a technical one.

---

## 33. FAIRNESS FAILURE MODES AND THE LIMITS OF MITIGATION

### 33.1 Fairness as pathology, not just metric

Fairness failures in medical AI are pathologies with the same structure as other model pathologies: systematic, mechanistically interpretable, and resistant to naive correction. They arise because training data encode historical and structural inequities — underdiagnosis in certain populations, differential access to testing, biased documentation, insurance-status confounding — and models learn these patterns faithfully. A model trained to predict healthcare costs will learn that Black patients incur lower costs *because they receive less care*, not because they need less care; deployed as a needs-assessment tool, it will systematically deprioritize them.

The cost-prediction example is canonical because it demonstrates that fairness failures are not algorithmic bugs but faithful reproductions of biased data-generating processes. No amount of algorithmic fairness constraint fixes a target that is itself biased; the remedy must operate on the target, the data collection, or the decision context.

### 33.2 The impossibility of simultaneous fairness

Multiple fairness criteria — demographic parity, equalized odds, calibration within groups, predictive parity — are mathematically incompatible when base rates differ across groups. A model cannot simultaneously have equal false-positive rates across groups and equal positive predictive values across groups unless the groups have identical outcome distributions or the model is deliberately miscalibrated. This is not a technical limitation to be engineered around; it is a theorem about the geometry of prediction.

The clinical implication is that fairness is a *choice among trade-offs*, not an optimization target. Which fairness criterion matters depends on the clinical context and the values at stake: equalizing false negatives may matter more in screening (missed cancer), while equalizing false positives may matter more in resource-limited settings (unnecessary procedures). Medical AI governance must therefore treat fairness as a values-laden decision requiring explicit justification, not as a checkbox.

### 33.3 Mitigation strategies and their limits

Standard fairness mitigations — reweighting, adversarial debiasing, fairness constraints, data augmentation — operate on the model or the data but cannot fix biased targets, biased labels or biased deployment contexts. Pre-processing fixes can remove explicit proxies but not the latent structure of inequity; in-processing constraints trade one fairness metric against another; post-processing thresholds equalize one metric while breaking calibration.

The deeper limit is that fairness evaluation itself requires the very data that are missing: outcomes for underrepresented groups are often unobserved because those groups were historically undertested or undertreated. You cannot measure calibration for a population your data never included. Fairness in medical AI is therefore partly an *evidence-collection* problem — the field needs representative data before it can demonstrate fairness, and representative data require the equity that the models are supposed to help achieve. This circularity is a genuine open problem, not a rhetorical one.

*(Uncertainty: the impossibility results assume the groups are well-defined and the protected attribute is measured without error. Intersectional identities, fluid self-identification and unmeasured protected attributes complicate both the theory and the practice. Fairness metrics remain contested even among specialists.)*

---

## 34. SILENT FAILURE: THE PATHOLOGY OF CONFIDENT WRONGNESS

### 34.1 The defining feature

The most dangerous pathology is not inaccurate prediction but *confident, plausible prediction on inputs the model was never designed to handle*. Deep networks are poorly calibrated out-of-distribution and tend to produce high-confidence outputs on inputs far from training data. A skin-lesion classifier shown images of a ruler, a handwritten note or a photograph of a shoe can return a melanoma probability with high confidence. A chest X-ray model given a lateral view when trained on frontal views may produce a confident, meaningless output. An EHR model given a patient with a feature combination never seen in training may extrapolate smoothly and wrongly.

Silent failure is a pathology because it violates the basic contract of a clinical tool: that the user can tell when the tool is operating outside its competence. Standard uncertainty quantification — softmax probabilities, ensemble variance, Monte Carlo dropout — often fails precisely in the regime where it is needed most, because these methods measure uncertainty *within* the model's learned function, not distance from the training distribution.

### 34.2 Detecting and gating OOD inputs

Out-of-distribution (OOD) detection attempts to identify inputs unlike training data before prediction. Methods include density estimation in feature space, distance-to-training-set measures, ensemble disagreement, and dedicated OOD classifiers. Each has limitations: density estimators fail in high dimensions; distance measures assume feature-space geometry is meaningful; OOD classifiers trained on known anomalies miss novel ones.

In clinical deployment, OOD gating is best implemented as a *multi-layer* defense rather than a single detector. Input-side checks (signal quality, missingness, format validation) catch obvious anomalies. Model-side checks (uncertainty, ensemble disagreement, prediction extremity) flag suspicious outputs. Workflow-side checks (does this prediction make sense given the clinical context? does it contradict other available data?) catch residual errors. No single layer is sufficient; the layered approach is the engineering realization of clinical skepticism.

### 34.3 Abstention as a clinical capability

The ability to abstain — to say "I don't know" or "this input is outside my validated scope" — is a clinical capability, not a failure. Clinicians abstain routinely: they order more tests, consult specialists, or acknowledge uncertainty. Medical AI systems that cannot abstain are not merely imperfect; they are *miscalibrated about their own limitations*, which is a distinct and more serious pathology than ordinary inaccuracy.

Abstention policies must be designed, not emergent. They should specify: what triggers abstention (low confidence, OOD flag, missing critical inputs), what happens after abstention (human review, additional testing, deferral), and how abstention rates are monitored (an abstention rate that drifts upward signals either improving safety or degrading coverage — the distinction matters). A system that abstains on 5% of cases in validation but 40% in deployment has a deployment problem, not a safety success.

---

## 35. CASE MATERIAL: PATHOLOGIES IN THE WILD

### 35.1 The chest radiograph classifier

A widely discussed class of failures involves chest X-ray classifiers trained on public datasets (e.g., ChestX-ray14, CheXpert) and evaluated on external data. Reported external AUCs often dropped substantially — from 0.90+ to 0.70–0.80 — when models were tested on different institutions, different patient populations or different acquisition protocols. Root-cause analyses attributed much of the gap to shortcut learning: models keyed on image-processing artifacts, patient-positioning markers, support-device presence and hospital-specific post-processing rather than on pathology.

The pathology is instructive because the models were not "wrong" in a naive sense — they genuinely learned predictive features — but the features were institution-specific correlates, not disease mechanisms. The lesson generalizes: in medical imaging, *the image formation process is part of the label-generating process*, and models trained without accounting for it learn the imaging pipeline as much as the anatomy.

### 35.2 The sepsis early-warning model

Sepsis prediction models illustrate the compound pathology of label circularity plus shortcut learning plus shift. Early models defined sepsis using the same criteria (SIRS, qSOFA, Sepsis-3) that generated their training labels, then predicted those criteria from physiological data — a partially circular task that inflated apparent performance. When deployed, models triggered alerts that were often already known to clinicians, contributing to alert fatigue without improving outcomes. Subsequent analyses showed that model performance degraded substantially across sites and time periods, consistent with concept drift (changing sepsis definitions, changing treatment practices) and site-specific shortcut learning (documentation patterns).

The sepsis case demonstrates that pathology analysis must extend beyond the model to the *clinical task definition*. A model can be technically excellent at predicting a construct that is itself poorly aligned with clinical need — predicting sepsis criteria rather than actionable deterioration, or predicting an event that clinicians already recognize in real time.

### 35.3 The dermatology classifier

Skin-lesion classifiers trained on curated datasets (e.g., HAM10000, ISIC) achieved dermatologist-level AUCs on held-out test sets but degraded on real-world images — smartphone photos, non-dermatoscopic images, images with rulers or markings, images of non-skin objects. The pathology is a combination of spectrum bias (training images were dermatoscopic, well-lit, lesion-centered) and shortcut learning (models learned dataset-specific image characteristics). Prospective studies in real clinical workflows showed substantially lower sensitivity than benchmark results suggested.

The dermatology case is a paradigm for the deployment gap: benchmark datasets are *curated* to be clean and standardized, while clinical reality is messy and heterogeneous. The gap between curated-benchmark and real-world performance is not a model defect but a data-representativeness defect — and it is one of the most reliable predictors of deployment failure.

### 35.4 The readmission model

Thirty-day readmission prediction models, widely deployed for CMS penalties and care-management targeting, illustrate target misspecification plus confounding by indication. The models predict administrative readmission — an event heavily influenced by documentation, discharge planning, follow-up arrangements and social determinants — rather than preventable clinical deterioration. Deployed as intervention-targeting tools, they preferentially flag patients whose readmission is already scheduled (planned procedures, chemotherapy) or whose social circumstances make readmission likely regardless of clinical intervention. The models are accurate for their estimand and ineffective for their intended use.

The readmission pathology is a reminder that the hardest pathology to detect is not a technical failure but a *framing failure*: the model answers the question it was trained on, not the question the institution needs answered.

---

## 36. MITIGATION STRATEGIES AND THEIR LIMITS

### 36.1 What works, partially

**More representative data** is the most reliable mitigation for shortcut learning, spectrum bias and subgroup underperformance — but "more" must mean *representative*, not merely larger. Data collected to match deployment demographics, acquisition protocols and workflow patterns addresses the root cause rather than the symptom. The cost is that representative data are expensive to collect prospectively and may not exist for rare conditions.

**External validation** catches shortcut learning and shift that internal validation misses, but only if the external data actually differ in the relevant ways. A model validated on a second site from the same health system may share the same shortcuts as the training site. External validation is necessary but not sufficient.

**Calibration and uncertainty** mitigate silent failure by making confidence commensurate with accuracy, but only if calibration is maintained under shift — which requires monitoring and recalibration, not a one-time fix.

**Fairness constraints** can equalize specific metrics but cannot resolve the underlying trade-offs or fix biased targets. They should be understood as explicit value choices, not technical corrections.

### 36.2 What does not work

**Post-hoc explanation** does not fix pathologies; it can make them more visible but does not change model behavior. A model that learned a shortcut will continue to use it even if a saliency map reveals the shortcut.

**Larger models** do not fix pathologies; if anything, higher-capacity models are better at finding shortcuts because they can exploit subtler correlates. Scaling is not a pathology remedy.

**More training epochs or regularization** addresses overfitting to noise but not overfitting to systematic confounds — a model can be well-regularized and still learn the hospital instead of the disease.

**Ensembling** reduces variance but not bias; if all ensemble members learn the same shortcut, the ensemble is confidently wrong.

### 36.3 The limits of mitigation

The deepest limit is that pathology mitigation requires *knowing what the model learned*, and current interpretability methods provide only partial, contested access to that knowledge. We can detect that a shortcut exists (performance drops when the correlate is removed) more reliably than we can identify which feature it is. We can measure that a model is miscalibrated under shift more reliably than we can predict when recalibration will be needed. We can document that a fairness metric is violated more reliably than we can justify which fairness metric *should* be satisfied.

This epistemic asymmetry — we can detect failure better than we can prevent it — is the fundamental constraint on medical AI safety. It implies that deployment must be treated as a continuing experiment: monitored, evaluated and reversible, not as a one-time validation event after which the system is trusted.

### 36.4 Pathology under foundation models and large-scale systems

The pathology taxonomy applies with modifications to foundation models and large language models, which introduce a distinct failure surface. A foundation model's "training data" is not a curated clinical dataset but a vast, heterogeneous corpus — biomedical literature, clinical text, web content, code — whose relationship to any specific clinical task is indirect and poorly understood. Pathologies specific to this regime include:

- **Pretraining shortcut entrenchment**: shortcuts learned during pretraining (e.g., associating certain phrasing with certain diagnoses because of how case reports are written) may be deeply embedded and resistant to fine-tuning.
- **Memorization masquerading as reasoning**: LLMs can reproduce memorized clinical knowledge that appears to be reasoning; distinguishing genuine clinical inference from retrieval-and-recombination is an open evaluation problem.
- **Confidence without calibration**: LLMs produce fluent, confident text regardless of underlying uncertainty; their stated confidence is not calibrated to factual accuracy in the way probabilistic classifiers' outputs are.
- **Context-window pathologies**: LLM performance degrades with long contexts, and information buried in the middle of a long prompt may be ignored — a failure mode with no analogue in discriminative models.
- **Prompt sensitivity**: minor changes in prompt formulation can produce substantially different outputs, meaning the "model" being evaluated is really a model-plus-prompt system whose behavior is unstable across trivial variations.

These pathologies do not make foundation models useless for medicine, but they change the evaluation burden: a foundation model must be evaluated as a *system* (model + prompt + retrieval + workflow), not as a model in isolation. The pathology framework of this part — assume unintended learning, design evaluation to find it — applies with even greater force when the model's internal structure is opaque and its training corpus is undocumented.

---

## 37. PATHOLOGY AS EVALUATION DESIGN

### 37.1 Evaluation as confound removal

The pathology literature reframes evaluation. Standard evaluation asks "how well does the model predict the label?" Pathology-aware evaluation asks "what is the model actually using to predict, and would that signal exist at deployment?" This is a subtly different question with different methods. Pathology-aware evaluation requires:

- **Negative-control analyses**: can the model predict attributes it should not be able to predict (scanner, site, scheduling slot)?
- **Counterfactual ablations**: does performance survive when suspected shortcuts are removed or randomized?
- **Subgroup-stratified metrics**: are aggregate metrics masking subgroup failures?
- **Temporal and site holdouts**: does performance survive when the deployment context differs from training?
- **Prospective shadow-mode testing**: does the model maintain performance when its outputs are compared to outcomes in real workflow, without influencing care?

### 37.2 The deployment-as-experiment principle

Because pathology detection is imperfect, deployment must be designed as a controlled experiment rather than a trust decision. This means: predefined monitoring metrics, predefined retraining triggers, predefined rollback criteria, and honest reporting of failures. The alternative — deploy-and-forget — is how pathology becomes patient harm. The learning health system framework (Part 005, Section 25.5) provides the institutional structure for this, but it requires that institutions treat AI deployment with the same rigor as clinical trials, not as software installation.

### 37.3 Reporting pathologies honestly

Pathology-aware research should report not only aggregate performance but also the *conditions under which performance holds*. Model cards and datasheets should document known shortcuts, known failure modes, validated scope and untested contexts. A model card that says "validated on adults, frontal chest radiographs, patients aged 18–90, sites A–D; untested on pediatric, lateral, or post-surgical imaging" is more clinically useful than one reporting only an AUC. Honest pathology reporting is not a weakness; it is the mechanism by which clinicians can use tools within their validated scope and refer outside it.

### 37.4 Incident reporting and the learning loop

Pathology science is incomplete without a mechanism for learning from deployment failures. Medical AI incidents — a model that missed a finding, a drift event that degraded performance, a fairness failure discovered post-deployment — must be reported, investigated and incorporated into the collective understanding of model behavior. This requires: (1) **incident reporting systems** analogous to those for medical devices, where clinicians and institutions can report AI-related adverse events; (2) **root-cause analysis** that distinguishes model failure from data failure from workflow failure; (3) **shared learning** where incident findings inform the broader community's understanding of pathologies; and (4) **feedback into model development** where identified pathologies trigger retraining, redesign or retirement.

The current state of AI incident reporting is primitive. Many deployments lack clear reporting pathways; incidents may be attributed to "clinical judgment" rather than "model failure"; and there is no central repository of AI pathology findings comparable to pharmacovigilance databases for drugs. Building this infrastructure is as important as building the models themselves, because it is the mechanism by which the field learns which pathologies actually occur in practice — as opposed to which ones we imagine might occur.

---

## 38. CROSS-DOMAIN SYNTHESIS AND OPEN PROBLEMS

### 38.1 Pathology as a bridge to other domains

Model pathology sits at the intersection of several corpus domains. It connects to **Domain 087** (health information systems) because leakage and shortcut learning are often information-infrastructure failures — poor timestamps, missing provenance, undocumented preprocessing. It connects to **Domains 31–35** (imaging and diagnostics) because spectrum bias and acquisition confounds are dominant pathologies in image AI. It connects to **Domains 76–80** (epidemiology and population health) because selection bias, confounding and representativeness are epidemiological problems before they are algorithmic ones. It connects to **Domains 92–95** (health systems and regulation) because silent failure and monitoring are governance problems as much as technical ones.

### 38.2 Open problems in pathology science

Several problems remain unresolved:

- **Shortcut forensics**: reliably identifying *which* features a model uses, not just *that* it uses shortcuts, remains technically and scientifically open.
- **OOD detection under realistic shift**: distinguishing benign shift from harmful shift, and harmful shift from novel-but-valid inputs, is unsolved.
- **Fairness under intersectionality**: fairness metrics assume well-defined groups; intersectional identities and unmeasured protected attributes break the framework.
- **Pathology under foundation models**: large pretrained models may encode shortcuts from their pretraining corpora that are invisible to downstream evaluation; the pathology surface is larger and less understood.
- **Causal alignment**: training models to rely on causal rather than correlational features is theoretically appealing but practically difficult when causal structure is unknown or contested.
- **Monitoring economics**: continuous drift monitoring and retraining are expensive; the cost-effectiveness of pathology surveillance at scale is an open health-systems question.

### 38.3 The pathology mindset

The pathology literature teaches a specific intellectual posture: assume the model has learned something unintended, and design evaluation to find out what. This is the opposite of the benchmark mindset, which assumes the model has learned the right thing and measures how well. Medical AI needs both, but the pathology mindset is the one that protects patients. A field that takes its own failures seriously — that treats every deployment as a hypothesis to be tested, every surprising result as a potential shortcut, every confident prediction as a claim requiring verification — will build systems that are less impressive on leaderboards and more trustworthy at the bedside.

---

## 39. SYNTHESIS: PATHOLOGY AS THE SCIENCE OF TRUSTWORTHY FAILURE

Model pathology is not a subfield of machine learning applied to medicine; it is a distinct scientific discipline concerned with understanding how medical AI systems fail, why they fail in characteristic ways and what can be done — and what cannot — to prevent those failures from harming patients. Its objects of study are not models in the abstract but models-in-context: specific architectures trained on specific data for specific clinical tasks in specific healthcare systems.

The central lesson of Part 006 is that medical AI failure is *structured*, not random. Models fail because they learn the wrong thing, because the data encode biases and confounds, because the deployment context differs from the training context and because confidence is not the same as correctness. These are not bugs to be patched but properties of the learning process that must be understood, monitored and governed.

The practical consequence is that trustworthy medical AI requires a fundamentally different relationship between developers, institutions and regulators than trustworthy software does. Software can be validated once and trusted; medical AI must be validated continuously and trusted provisionally. The pathology literature provides the scientific basis for this posture: it shows that failure is predictable enough to monitor for, structured enough to diagnose and persistent enough that mitigation is never complete. The goal is not a model that never fails but a system that fails detectably, recoverably and accountably.

---

*End of Part 006. Domain 088 continues toward the ~75,000-word target. Part 007 will extend the deepening pass to clinical applications and special populations (CG-12–CG-18), covering differential diagnosis, treatment and prognosis modeling, surgical and procedural AI, pediatrics, geriatrics, pregnancy, rare disease, low-resource settings and health equity — with attention to how model pathologies from Part 006 manifest differently across populations.*
