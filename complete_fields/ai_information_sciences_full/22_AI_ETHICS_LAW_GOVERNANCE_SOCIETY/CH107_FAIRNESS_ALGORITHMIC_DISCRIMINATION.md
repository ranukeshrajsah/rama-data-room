---
domain_id: AIIS-22-107
title: Fairness and Algorithmic Discrimination — Metrics, Mechanisms, and Mitigation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [algorithmic fairness, discrimination, disparate impact, demographic parity, equalized odds, bias mitigation, intersectionality, fairness metrics]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/22_AI_ETHICS_LAW_GOVERNANCE_SOCIETY/CH107_FAIRNESS_ALGORITHMIC_DISCRIMINATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Fairness and Algorithmic Discrimination — Metrics, Mechanisms, and Mitigation

## Abstract

This chapter examines how AI systems produce, amplify, and sometimes mask discrimination, and how the field of algorithmic fairness attempts to measure and mitigate these harms. We distinguish the major sources of unfairness — historical bias in training data, representation bias, measurement bias, and aggregation/sampling bias — following the taxonomy of Barocas, Hardt, and Narayanan (2019). We then survey the principal formal fairness criteria (demographic parity, equalized odds, predictive parity, calibration, individual fairness), establish — via impossibility results such as Kleinberg et al. (2016) and Chouldechova (2017) — that these criteria are generally mutually incompatible when base rates differ across groups, and analyze the political and philosophical disputes this creates. We cover mitigation techniques at pre-processing, in-processing, and post-processing stages, the debate over whether group fairness metrics are the right framework at all (correlation vs. causation; counterfactual fairness; intersectionality), and landmark cases (COMPAS, Amazon's hiring tool, the Dutch childcare benefits scandal) that ground the theory in documented harm. We conclude that fairness is not a property that can be computed once but a contested social and political property requiring ongoing governance — connecting directly to Chapter 106 (ethical foundations), Chapter 109 (law and regulation), and Chapter 110 (governance).

## Keywords

algorithmic fairness, discrimination, disparate impact, demographic parity, equalized odds, bias mitigation, intersectionality, fairness metrics

## 1. Introduction: Discrimination by Machine

Discrimination — treating persons unequally on the basis of protected characteristics such as race, sex, age, disability, religion, or national origin — is among the oldest injustices addressed by law and ethics. What is new with AI is the *form* discrimination takes: not the malice of an individual decision-maker but the statistical residue of historical inequality encoded into models trained on past data [ESTABLISHED]. A credit model that learns from decades of lending data will reproduce the lending patterns of that era, including redlining and other discriminatory practices, with apparent mathematical neutrality [ESTABLISHED].

The field of algorithmic fairness emerged in the mid-2010s in response to documented harms: ProPublica's 2016 analysis of the COMPAS recidivism score suggested racial bias in pretrial risk assessments [HISTORICAL]; Amazon abandoned an internal recruiting tool in 2018 after discovering it penalized women's resumes [HISTORICAL]; and the Dutch childcare benefits scandal (2019–2021) showed a tax algorithm falsely accusing tens of thousands of parents — disproportionately of immigrant background — of fraud, leading to government resignations [HISTORICAL]. These cases established that algorithmic discrimination is not hypothetical [ESTABLISHED].

This chapter treats fairness as both a measurable technical property and an essentially contested normative one. The technical literature supplies metrics and mitigation algorithms; the philosophical and legal literature supplies the prior question of *which* distributions of outcomes count as fair — a question with no algorithmic answer [CONTESTED].

## 2. Sources of Unfairness: Where Bias Enters the Pipeline

Barocas, Hardt, and Narayanan's taxonomy (2019) remains the standard decomposition [ESTABLISHED]. Bias is not a single defect but enters at multiple stages:

**Historical bias.** Even a perfectly accurate model trained on unbiased measurement will reproduce inequalities that exist in the world. If historical lending was discriminatory, a model that predicts repayment *accurately* will still deny loans to groups the bank historically underserved — because the label itself (default) is partly a product of past discrimination [ESTABLISHED]. This is sometimes called *label bias* or *target variable bias* and is arguably the deepest problem: the ground truth is contaminated [EMERGING analysis; the mechanics are ESTABLISHED].

**Representation bias.** Training data underrepresents some groups — facial recognition datasets historically skewed toward lighter-skinned men, producing error-rate disparities of 10–20 percentage points across demographic groups in early commercial systems [ESTABLISHED; documented by Buolamwini & Gebru 2018]. Underrepresentation degrades both accuracy and the validity of fairness metrics estimated on small subgroups [ESTABLISHED].

**Measurement bias.** Proxy variables encode protected attributes. Even when race or gender is excluded from the feature set, correlated variables — zip code, name, purchase history — can reconstruct group membership with high fidelity, a phenomenon formalized as the *redundant encoding* or *proxy discrimination* problem [ESTABLISHED]. O'Neil's concept of "weapons of math destruction" popularized this concern [HISTORICAL].

**Aggregation and sampling bias.** A single model fit to pooled data may be optimal on average while performing poorly for subgroups; Simpson's paradox means aggregate metrics can mask subgroup disparities [ESTABLISHED]. Conversely, fitting separate models per group can itself entrench inequality by allocating resources by group identity.

**Deployment bias and feedback loops.** Models deployed in the world change the data-generating process. Predictive policing creates feedback: more patrols in predicted-crime areas produce more arrests there, which become training data, amplifying the prediction — a self-fulfilling prophecy mechanism documented in analyses of systems like PredPol [EMERGING/CONTESTED empirically].

## 3. Formalizing Fairness: Definitions and Their Incompatibility

The algorithmic fairness literature formalized "fairness" as statistical parity conditions on the joint distribution of predictions, protected attributes, and outcomes [ESTABLISHED]. Let $A$ denote a protected attribute, $Y$ the true outcome, $\hat{Y}$ the prediction.

**Group fairness criteria.** *Demographic parity* (statistical parity) requires $P(\hat{Y} = 1 \mid A = a) = P(\hat{Y} = 1)$ for all groups $a$ — equal positive prediction rates [ESTABLISHED]. *Equalized odds* (Hardt et al. 2016) requires equal true positive and false positive rates across groups: $P(\hat{Y} = 1 \mid Y = y, A = a)$ independent of $a$ [ESTABLISHED]. *Predictive parity* requires calibration within each group: $P(Y = 1 \mid \hat{Y} = y, A = a)$ independent of $a$ [ESTABLISHED]. *Equal opportunity* requires equal TPR only [ESTABLISHED].

**Individual fairness.** Dwork et al. (2012) proposed that *similar individuals should be treated similarly*: there exists a task-specific distance metric $d$ such that $D(f(x), f(x')) \le L \cdot d(x, x')$ — a Lipschitz condition on the predictor [ESTABLISHED]. Individual fairness avoids reliance on protected-group enumeration but requires specifying what "similar" means — itself a contested normative judgment [CONTESTED].

**Counterfactual fairness.** Kusner et al. (2017) defined a predictor as counterfactually fair if its output is unchanged in the counterfactual world where the individual belonged to a different protected group, holding all else equal [EMERGING]. This requires a causal model of how $A$ affects other features — connecting fairness to the causal inference literature (see Chapter 118).

### 3.1 The impossibility results

The most important technical result in the field is that these criteria cannot generally be satisfied simultaneously. Kleinberg, Mullainathan, and Raghavan (2016) proved that when base rates $P(Y=1 \mid A=a)$ differ across groups — as they almost always do in real data — *calibration* (predictive parity) and *equalized odds* are incompatible except in degenerate cases [ESTABLISHED]. Chouldechova (2017) showed an analogous tension between predictive parity and equal false-positive/negative rates in the recidivism context, directly addressing the COMPAS debate [ESTABLISHED].

The practical consequence is profound: **there is no neutral fairness metric**. Choosing among criteria is choosing which harm to accept — false positives vs. false negatives, equal selection rates vs. equal error rates — and these choices track political and legal commitments (retributive vs. distributive justice, anti-classification vs. anti-subordination). This is why fairness audits cannot be purely technical exercises [ESTABLISHED as a logical consequence of the impossibility theorems; the normative weight is CONTESTED].

## 4. Mitigation: Pre-, In-, and Post-Processing

Mitigation techniques operate at three lifecycle stages [ESTABLISHED as a taxonomy]:

**Pre-processing** modifies the data before training: reweighting or resampling to balance groups, learning fair representations (e.g., adversarial removal of protected-attribute information from embeddings — Zemel et al. 2013), or transforming labels to remove historical bias. Advantages: model-agnostic, works with any learner. Weaknesses: information loss; cannot fix biased labels; "fairness through unawareness" (simply deleting $A$) fails because proxies reconstruct it [ESTABLISHED].

**In-processing** modifies the learning objective: adding fairness regularizers or constraints to the loss (e.g., reductions approach of Agarwal et al. 2018, which casts fairness-constrained classification as a zero-sum game solvable via no-regret dynamics); adversarial debiasing (gradient reversal to prevent a discriminator from predicting $A$); or constrained optimization enforcing a chosen criterion during training [ESTABLISHED]. These methods directly trade accuracy for parity and inherit the impossibility results — satisfying one criterion may violate another [ESTABLISHED].

**Post-processing** adjusts model outputs: group-specific thresholds (e.g., equalizing TPR by choosing different score cutoffs per group — the approach analyzed in the COMPAS debate), calibrated score transformations, or randomized selection. Advantages: simple, auditable, applied to black-box models. Weaknesses: can be seen as explicit group discrimination in itself — a legal paradox: remedies for discrimination may constitute discrimination under anti-classification doctrine [CONTESTED; the paradox is ESTABLISHED].

**Emerging approaches** include causal fairness methods (using causal graphs to block or adjust for discriminatory pathways), distributionally robust optimization (minimizing worst-group error rather than average error — Sagawa et al. 2020), and fairness under distribution shift. All remain active research areas [EMERGING].

## 5. Beyond Group Metrics: Intersectionality and the Limits of the Framework

Two critiques challenge the group-parity paradigm itself. First, **intersectionality** (Crenshaw 1989, imported into algorithmic fairness by Buolamwini & Gebru and others): treating race and gender as separate axes misses compounded harms — a model fair on average for women and on average for Black people may still fail Black women specifically. Intersectional subgroup analysis multiplies the number of groups exponentially, making estimates noisy and criteria even more mutually incompatible [ESTABLISHED as a critique; practical resolution EMERGING].

Second, the **correlation-vs-causation critique**: statistical parity metrics measure associations, not discrimination. A model may produce unequal outcomes for reasons that are not wrongful — e.g., differential base rates reflecting real differences in qualification distributions, which may themselves reflect structural injustice upstream. Deciding whether a disparity is *wrongful* requires causal and normative analysis that metrics alone cannot supply [CONTESTED]. Conversely, metrics can be gamed: a deployer can satisfy demographic parity while embedding discrimination elsewhere, or optimize for the metric rather than the underlying harm [EMERGING].

The deepest critique is political: fairness metrics presuppose that the affected groups, the protected attributes, and the decision context are correctly specified — but the specification itself embeds contestable choices (who counts as a protected group? Is the relevant comparison within-group or across-group? What time horizon?). This returns us to Chapter 106: fairness is ultimately a question of justice, and justice is a political concept [CONTESTED].

## 6. Fairness in Practice: Domains, Audits, and Organizational Capacity

Fairness harms concentrate in domains where algorithmic decisions gate access to opportunity or liberty: hiring and promotion, credit and insurance, housing, healthcare allocation, education, criminal justice, and content moderation [ESTABLISHED]. Each domain has distinctive features. In hiring, historical bias is severe because training labels (who was hired and promoted) reflect past discrimination, and "culture fit" proxies encode demographic norms [EMERGING]. In lending, the ECOA and FCRA impose specific analytical obligations; lenders must demonstrate that models do not produce unjustified disparate impact, and the CFPM's 2022 circular clarified that discriminatory outcomes are unlawful "even if the lender did not intend to discriminate and even if a neutral third party developed the algorithm" [ESTABLISHED]. In medicine, allocation algorithms like the widely used eGFR equations encoded race corrections that delayed care for Black patients — the National Kidney Foundation and NKF-ASN Task Force recommended their removal in 2021 [HISTORICAL/ESTABLISHED].

Fairness auditing has become a professional practice: internal reviews, third-party audits, and regulatory examinations increasingly test models for subgroup performance and proxy discrimination. However, audits face structural limitations [EMERGING]: auditors typically see the model but not the full sociotechnical context; protected-attribute data is often legally or practically unavailable for testing (creating a paradox — you cannot measure discrimination without collecting the very data privacy law restricts); and audit findings rarely bind deployers to remediation. The emerging practice of *algorithmic impact assessments* (AIAs) — systematic pre-deployment reviews analogous to environmental impact statements — attempts to institutionalize fairness review, but standardization remains weak [EMERGING].

Organizational capacity is the binding constraint. Fairness work fails not from lack of metrics but from incentives: teams are rewarded for accuracy and speed, not equity; fairness trade-offs are invisible in aggregate dashboards; and responsibility for harms is diffused across data scientists, product managers, legal, and executives — the "problem of many hands" from Chapter 106 applied to discrimination specifically [CONTESTED as to remedies].

## 7. Legal Frameworks and Case Law

U.S. law approaches algorithmic discrimination through disparate treatment (intentional discrimination — hard to prove against statistical systems) and disparate impact (facially neutral practices producing unjustified adverse effects — the framework applied in *Griggs v. Duke Power* (1971) and codified in the Equal Employment Opportunity Act). The EEOC and courts have begun applying disparate-impact analysis to algorithmic hiring and lending tools [ESTABLISHED as legal doctrine; application to AI is EMERGING].

The EU AI Act classifies certain AI systems as "high-risk" and imposes risk-management, data-governance, and fundamental-rights requirements — including obligations to examine possible biases (see Chapter 109). GDPR Article 22 restricts solely automated decisions with legal or similarly significant effect, though its interaction with profiling-based decisions remains contested [ESTABLISHED/CONTESTED]. The proposed U.S. Algorithmic Accountability Act (never enacted as of 2025) would have required impact assessments for high-risk systems [HISTORICAL/EMERGING].

## 8. Measurement, Auditing, and Open Problems

Fairness cannot be managed without measurement, yet measurement itself is fraught. *Fairness metrics* require labeled data across protected groups; when group labels are unavailable or legally restricted, metrics cannot be computed — an epistemic-legal bind documented in critiques of fairness auditing practice [ESTABLISHED]. *Subgroup analysis* multiplies comparisons and inflates false-positive findings; standard statistical corrections (multiple-comparison adjustments) reduce but do not eliminate this [ESTABLISHED]. *Metric gaming* is documented: models optimized for a fairness metric on a test set may exhibit discrimination on deployment distributions not captured by the audit [EMERGING].

Auditing methodologies are immature relative to the harms they address. Internal audits are subject to organizational capture; external audits face access limitations and confidentiality constraints; regulatory audits are rare and resource-constrained. The emerging practice of *algorithmic auditing as a profession* — drawing on accounting and financial-audit analogies — is contested: auditors' independence, liability for missed harms, and the appropriate scope of assurance are unresolved [EMERGING/CONTESTED].

The deepest open problems are structural: (a) fairness under *distribution shift* — criteria satisfied at deployment may fail as populations and behaviors change; (b) fairness in *generative* systems — output-level discrimination in LLMs and image models is harder to define and measure than classification parity; (c) fairness across *time* — interventions that reduce current disparities may perpetuate the upstream causes (e.g., using historically biased data to define "qualified" candidates); and (d) fairness in *multi-agent and market* settings — when many actors deploy interacting algorithms, individual fairness does not aggregate to systemic fairness (analogous to the fallacy of composition) [EMERGING/CONTESTED].

## 9. Conclusion and Open Problems

Algorithmic fairness has matured from a set of ad hoc fixes into a rigorous but essentially contested research program. Its firmest results are negative: fairness criteria are incompatible in realistic settings, proxies defeat naive debiasing, and metrics can be satisfied while harms persist. Its constructive contributions — impossibility theorems, mitigation algorithms, audit methodologies — provide necessary but not sufficient tools. The open problems are largely non-technical: specifying the right fairness criterion for a given context, handling intersectionality at scale, governing feedback loops in deployed systems, and reconciling anti-classification and anti-subordination legal traditions. These connect directly to Chapter 109 (regulation), Chapter 110 (governance and social consequences), and Chapter 120 (open problems). The deepest open problems are: whether fairness criteria can be made context-sensitive without becoming unenforceable; how to measure and mitigate discrimination when protected attributes cannot be collected; whether causal fairness methods can distinguish wrongful from merely unfortunate disparities at scale; and whether fairness obligations should attach to the model, the deployer, or the institution — a question that is simultaneously technical, legal, and political.

## Cross-References

- Chapter 106 (Ethical Foundations of AI; AIIS-22-106) — justice as a foundational ethical category; responsibility for discriminatory outcomes
- Chapter 108 (Privacy, Data Rights, and Personal Information Protection; AIIS-22-108) — data protection constraints on fairness-relevant processing
- Chapter 109 (AI Law, Regulation, and Compliance; AIIS-22-109) — disparate impact doctrine, AI Act high-risk requirements
- Chapter 110 (AI Governance, Social Consequences, Information Integrity, and Global Dimensions; AIIS-22-110) — institutional mechanisms for ongoing fairness assurance
- Chapter 118 (Emerging Information Science Directions; AIIS-24-118) — causal fairness and provenance as emerging methods
- Chapter 123 (Trustworthy AI; AIIS-25-123) — fairness as a component of trustworthy AI (subcorpus)

## References / Further Reading

- Barocas, S., Hardt, M., & Narayanan, A. (2019). *Fairness and Machine Learning: Limitations and Opportunities*. fairmlbook.org.
- Hardt, M., Price, E., & Srebro, N. (2016). "Equality of opportunity in supervised learning." *NeurIPS*.
- Kleinberg, J., Mullainathan, S., & Raghavan, M. (2016). "Inherent trade-offs in the fair determination of risk scores." *ITCS*.
- Chouldechova, A. (2017). "Fair prediction with disparate impact." *Big Data* 5(2): 153–163.
- Dwork, C. et al. (2012). "Fairness through awareness." *ITCS*.
- Kusner, M. et al. (2017). "Counterfactual fairness." *NeurIPS*.
- Buolamwini, J. & Gebru, T. (2018). "Gender shades: Intersectional accuracy disparities in commercial gender classification." *FAT*.
- O'Neil, C. (2016). *Weapons of Math Destruction*. Crown.
- Angwin, J. et al. (2016). "Machine bias." *ProPublica*.
- Sagawa, S. et al. (2020). "Distributionally robust neural networks for group shifts." *ICLR*.
- Corbett-Davies, S. et al. (2017). "Algorithmic decision making and the cost of fairness." *KDD*.
- Selbst, A. et al. (2019). "Fairness and abstraction in sociotechnical systems." *FAT*.
- EU AI Act (Regulation (EU) 2024/1689).
