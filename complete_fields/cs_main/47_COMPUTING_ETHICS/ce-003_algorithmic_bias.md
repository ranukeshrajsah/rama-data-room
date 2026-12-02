---
id: ce-003
title: "Algorithmic Discrimination, Bias, and Fairness"
domain: computing_ethics
subdomain: algorithmic_bias
abstract: "Algorithmic systems can perpetuate and amplify discrimination based on race, gender, age, disability, and other protected characteristics. This treatise covers sources of algorithmic bias (data bias, algorithmic bias, deployment bias), fairness metrics (demographic parity, equalized odds, individual fairness), bias mitigation techniques, and case studies of algorithmic discrimination in hiring, lending, criminal justice, and healthcare."
keywords: [algorithmic bias, discrimination, fairness, demographic parity, equalized odds, bias mitigation, machine learning fairness]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["O'Neil, 'Weapons of Math Destruction' (2016)", "Barocas, Hardt & Narayanan, 'Fairness and Machine Learning' (2019)", "Eubanks, 'Automating Inequality' (2018)", "Buolamwini & Gebru, 'Gender Shades' (2018)"]
evidence_class: empirically_measured
related: [ce-004, ce-005]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/47_COMPUTING_ETHICS/ce-003_algorithmic_bias.md
document_type: document
last_reviewed: 2026-11-25
---

# Algorithmic Discrimination, Bias, and Fairness

Algorithmic systems can perpetuate and amplify discrimination based on race, gender, age, disability, and other protected characteristics. Machine learning models trained on historical data can learn and reproduce existing biases, leading to unfair outcomes. This treatise covers sources of algorithmic bias, fairness metrics, mitigation techniques, and real-world cases of algorithmic discrimination.

## Sources of algorithmic bias

### Data bias

Data bias arises from historical discrimination and sampling issues:

- **Historical bias**: training data reflects past discrimination (e.g., hiring data where women were underrepresented).
- **Representation bias**: certain groups underrepresented in training data.
- **Measurement bias**: proxy variables that correlate with protected characteristics (e.g., zip code as proxy for race).
- **Aggregation bias**: treating heterogeneous groups as homogeneous.

### Algorithmic bias

Algorithmic bias arises from model design and optimization:

- **Objective function**: optimizing for accuracy may sacrifice fairness.
- **Feature selection**: including features that correlate with protected characteristics.
- **Model architecture**: certain architectures may amplify bias.

### Deployment bias

Deployment bias arises from how models are used:

- **Feedback loops**: model predictions influence future data, reinforcing bias.
- **Selective deployment**: model applied only to certain groups.
- **Human override**: humans may override model decisions in biased ways.

## Fairness metrics

### Group fairness

Group fairness requires equal treatment across groups:

- **Demographic parity**: equal positive prediction rates across groups.
- **Equalized odds**: equal true positive and false positive rates across groups.
- **Equal opportunity**: equal true positive rates across groups.

### Individual fairness

Individual fairness requires similar individuals receive similar treatment:

- **Individual fairness**: individuals who are similar should receive similar predictions.
- **Counterfactual fairness**: predictions should be the same if protected attributes were changed.

### Fairness trade-offs

Fairness metrics often conflict:

- **Demographic parity vs. accuracy**: achieving demographic parity may reduce accuracy.
- **Equalized odds vs. demographic parity**: cannot achieve both simultaneously in general.
- **Individual vs. group fairness**: may conflict.

## Bias mitigation techniques

### Pre-processing

- **Data reweighting**: adjusting sample weights to balance groups.
- **Data augmentation**: generating synthetic data for underrepresented groups.
- **Feature selection**: removing proxy variables for protected characteristics.

### In-processing

- **Fairness constraints**: adding fairness constraints to the optimization objective.
- **Adversarial debiasing**: training a model to be fair by adversarially removing protected information.
- **Regularization**: penalizing models that produce unfair predictions.

### Post-processing

- **Threshold adjustment**: adjusting decision thresholds for different groups.
- **Calibration**: adjusting predicted probabilities.
- **Reject option**: allowing abstention for uncertain cases.

## Case studies

### Amazon hiring tool (2018)

Amazon's AI hiring tool was found to discriminate against women: it was trained on historical hiring data where men were preferred, leading the model to penalize resumes containing "women's" (e.g., "women's chess club"). Amazon discontinued the tool.

### COMPAS recidivism (2016)

ProPublica's analysis of COMPAS (Correctional Offender Management Profiling for Alternative Sanctions) found that the algorithm was twice as likely to falsely predict recidivism for Black defendants compared to white defendants.

### Gender Shades (2018)

Joy Buolamwini and Timnit Gebru's "Gender Shades" study found that commercial facial recognition systems had higher error rates for darker-skinned and female faces. IBM, Microsoft, and Amazon improved their systems after the study.

### Healthcare algorithms (2019)

A study found that a widely used healthcare algorithm systematically underestimated the healthcare needs of Black patients because it used healthcare costs as a proxy for health needs, and Black patients historically had lower healthcare spending.

## The fairness challenge

### No universal definition

There is no universally accepted definition of fairness. Different metrics capture different notions of fairness and often conflict. The choice of fairness metric is a value judgment, not a technical decision.

### Trade-offs

Fairness often comes at the cost of accuracy or other objectives. Organizations must decide how to balance competing values.

### Context matters

Fairness requirements vary by context: hiring, lending, criminal justice, and healthcare have different legal and ethical requirements.

## Assessment

Algorithmic bias is a significant challenge in machine learning. The sources of bias are diverse (data, algorithmic, deployment), and fairness metrics are complex and often conflicting. Mitigation techniques exist but require careful implementation and ongoing monitoring. The challenge is not just technical but also ethical and legal: deciding what fairness means and how to achieve it.

## Formal definitions

### Protected attributes and sensitive features

Let $A \in \mathcal{A}$ denote a **protected attribute** (e.g., race, sex, age, disability status) taking values in a finite set. A learning algorithm produces a predictor $\hat{Y} = h(X)$ from features $X$, trained to approximate a target $Y$. A feature $X_j$ is a **proxy** for $A$ if $X_j$ is statistically dependent on $A$ conditional on legitimate features — proxies are the primary channel through which protected information leaks into models even when $A$ itself is excluded.

### The fairness–accuracy tension, formalized

Consider a binary classifier with positive prediction rate $p_g = P(\hat{Y} = 1 \mid A = g)$ for group $g$. **Demographic parity** requires $p_g = p_{g'}$ for all groups $g, g'$. **Equalized odds** requires equal true positive rates $P(\hat{Y}=1 \mid Y=1, A=g)$ and equal false positive rates $P(\hat{Y}=1 \mid Y=0, A=g)$ across groups. A classic result (Kleinberg, Mullainathan & Raghavan 2017; Chouldechova 2017) shows these criteria are generically incompatible when base rates $P(Y=1 \mid A=g)$ differ across groups: satisfying demographic parity forces different error rates, and vice versa. The incompatibility is not a defect of particular metrics but a consequence of Bayes-optimality under unequal base rates — no classifier can satisfy all fairness criteria simultaneously unless base rates are equal.

### Individual fairness

Dwork et al. (2012) define individual fairness via a **similarity metric** $d$: individuals $i, j$ with $d(i,j) \le \epsilon$ should receive predictions differing by at most $\delta$. The metric $d$ encodes which differences between individuals are task-relevant — a normative choice that cannot be derived from data alone.

## Worked example: the COMPAS numbers

ProPublica's 2016 analysis of the COMPAS recidivism risk score provides a canonical worked example of metric incompatibility. On Broward County, Florida data:

- Black defendants were assigned high-risk scores at roughly twice the rate of white defendants (demographic parity violated).
- The algorithm's true positive rate was similar across races, but the **false positive rate was about twice as high for Black defendants** (equalized odds violated) — because Black defendants in the data were more frequently rearrested, base rates differed.
- Northpointe (COMPAS's developer) countered that the algorithm satisfied **calibration**: among defendants scored at a given risk level, the fraction who actually recidivated was similar across races. Calibration, false-positive-rate parity, and demographic parity form an "impossibility triangle" — you can have any two but not all three when base rates differ.

This example illustrates why "the algorithm is biased" is often the wrong framing: the bias may live in the data-generating process (differential arrest and charging patterns), in the target variable chosen (rearrest ≠ reoffense), or in the deployment context — not only in the model.

## Comparison table: fairness metrics

| Metric | Requirement | Strength | Weakness |
|---|---|---|---|
| Demographic parity | Equal positive rates across groups | Simple, intuitive | Ignores differences in qualification; can harm the disadvantaged group |
| Equalized odds | Equal TPR and FPR across groups | Aligns errors | Requires group labels; conflicts with calibration |
| Equal opportunity | Equal TPR only | Focuses on the advantaged outcome | Ignores false positives |
| Calibration (within groups) | $P(Y=1 \mid \hat{Y}=s, A=g)$ equal across $g$ | Probabilities stay meaningful | Compatible with unequal error rates |
| Individual fairness | Similar individuals → similar predictions | Normatively appealing | Requires specifying $d$; hard to verify at scale |
| Counterfactual fairness | Prediction invariant under $A$ intervention | Causal framing | Requires causal model of the world |

## Counterexamples and subtleties

- **Removing protected attributes does not remove bias.** The Amazon hiring tool excluded explicit gender indicators yet learned to penalize "women's" (as in "women's chess club") because gender leaked through correlated features. Excluding $A$ is necessary but nowhere near sufficient.
- **"Bias" is not always discrimination.** A model can have unequal error rates because the underlying task genuinely differs across groups (e.g., sensor noise varies by skin tone in camera hardware). Diagnosing whether disparity is unjust requires examining the data-generating process, not just model outputs.
- **Fairness interventions can backfire.** Threshold adjustment for demographic parity can increase false positives for the disadvantaged group — trading one harm for another. Post-processing that equalizes selection rates may reduce overall welfare if qualification signals are informative.
- **Bias auditing has limits.** Auditors see aggregate statistics, not the deployment context; a system can pass an audit yet harm users through interaction effects (feedback loops, selective enforcement).

## Case study deep dive: the healthcare algorithm (Obermeyer et al. 2019)

The widely deployed Optum healthcare risk algorithm used predicted annual healthcare costs as a proxy for health needs. Because Black patients historically received less healthcare spending for equivalent conditions, the algorithm systematically scored Black patients as healthier than equally sick white patients — affecting resource allocation for millions. This case is important because it shows bias can enter through **the target variable itself**: the algorithm was not "wrong" at predicting costs; it was wrong at predicting need. No amount of fairness-constrained training on the same target fixes a mis-specified target.

## Exercises

1. Construct a small confusion-matrix example (two groups, base rates 0.3 vs 0.5) showing that demographic parity and equalized odds cannot both hold for a Bayes-optimal classifier. Explain which metric a lender should prefer and why.
2. The COMPAS case: given calibration, unequal FPRs, and unequal selection rates, explain which two of the three properties Northpointe could claim and which they could not simultaneously achieve.
3. Design a pre-processing mitigation for a hiring model where zip code is a proxy for race. What information is lost, and what is gained? When might removing the proxy be unethical (e.g., it encodes real access barriers the employer should accommodate)?
4. Why might adversarial debiasing fail to produce individual fairness even when it achieves group fairness? Relate your answer to the choice of similarity metric $d$.
5. Propose an audit protocol for a recidivism model that goes beyond aggregate metrics: what data would you need, and what questions would you ask the deploying jurisdiction?

## Further reading

- Barocas, Hardt & Narayanan, *Fairness and Machine Learning* (2019) — the standard technical reference.
- Kleinberg, Mullainathan & Raghavan, "Inherent Trade-Offs in the Fair Determination of Risk Scores" (2017).
- Chouldechova, "Fair prediction with disparate impact" (2017).
- Dwork et al., "Fairness Through Awareness" (2012).
- Obermeyer et al., "Dissecting racial bias in an algorithm used to manage the health of populations" (Science 2019).
- Buolamwini & Gebru, "Gender Shades" (2018).
- Eubanks, *Automating Inequality* (2018); O'Neil, *Weapons of Math Destruction* (2016).
- Corbett-Davies et al., "The measure and mismeasure of fairness" (2018) — critiques of metric choices in criminal justice.

## Synthesis (continued)

The formal results matter practically: because fairness criteria are provably incompatible under unequal base rates, "fixing bias" is always a **choice among harms**, and that choice should be made explicitly by accountable stakeholders — not hidden inside a metric selection by an engineering team. The most defensible deployments combine (a) scrutiny of the target variable and data-generating process, (b) explicit documentation of which fairness criterion is being optimized and why, (c) pre-deployment audits with affected communities, and (d) ongoing monitoring for feedback loops. Technical mitigation is necessary but never sufficient; the ethical work is deciding what fairness means in context.

## Additional case studies

### The Gender Shades audit and its aftermath (2018)

Buolamwini and Gebru's Gender Shades study evaluated three commercial facial analysis APIs (IBM, Microsoft, Face++). Key findings: error rates for darker-skinned women were 20–34% higher than for lighter-skinned men — in the worst case, IBM's system misclassified dark-skinned women 34.7% of the time versus 0.8% for light-skinned men. The study's significance was not just the disparity but the **intersectional** nature: race and gender compounded rather than merely adding. IBM, Microsoft, and Amazon subsequently improved their systems — demonstrating that public auditing can drive remediation, though follow-up research shows disparities persist at lower absolute levels. Gender Shades established the template for "algorithmic audits" now institutionalized in EU AI Act conformity assessments.

### The Dutch SyRI welfare fraud system (2020 ruling)

The SyRI (System Risk Indication) welfare fraud detection system in the Netherlands was ruled unlawful by The Hague District Court in February 2020 — the first major judicial ruling striking down an algorithmic welfare system wholesale. The court held the system violated Article 8 ECHR (right to private life) because it processed vast amounts of data without sufficient transparency or human review. The ruling established that **algorithmic welfare surveillance requires the same legal safeguards as human decision-making** — a precedent with implications far beyond the Netherlands.

### Hiring algorithm litigation wave

Multiple jurisdictions now see active litigation: EEOC charges against HireVue (algorithmic interview scoring allegedly discriminating by disability and age, settled 2023), New York City's Local Law 144 (2021) requiring bias audits for automated employment decision tools — the first US municipal law mandating algorithmic audits — and the EU Platform Work Directive's algorithmic management provisions for gig workers.

## Fairness in specific domains

### Lending and credit

Credit scoring historically embeds redlining legacy: the features most predictive of default (zip code, rental history, thin-file status) correlate with race and class. The Equal Credit Opportunity Act prohibits discrimination, but **disparate impact** doctrine (Griggs v. Duke Power, 1971) means facially neutral policies with discriminatory effects can still violate the law — forcing lenders to justify business necessity. Algorithmic lending intensifies this: ML models can detect proxies with superhuman precision.

### Criminal justice

Beyond COMPAS: pretrial risk assessments, sentencing recommendations, and parole decisions all use algorithmic tools. The key insight from the impossibility results is that **risk assessment accuracy and fairness cannot be simultaneously maximized** when base rates differ — a policy-relevant finding that courts have begun to grapple with. Some jurisdictions (California, several states) now restrict or ban algorithmic risk tools in sentencing.

### Healthcare

Beyond the Obermeyer cost-proxy case: diagnostic algorithms trained on biased imaging data (e.g., dermatology datasets predominantly light-skinned), clinical prediction models embedding treatment disparities, and triage algorithms allocating scarce resources (the 2020 COVID-19 ventilator allocation debates). Healthcare bias is uniquely dangerous because biased decisions are literally life-or-death.

### Education

Predictive analytics for student success, automated essay scoring, proctoring software (ProctorU/Proctorio) that flags "suspicious behavior" with documented racial and disability bias — students of color and students with disabilities are disproportionately flagged. Educational technology's bias is compounded by the power asymmetry: students cannot contest algorithmic grades.

## Mitigation techniques in depth

### Reweighting and resampling

The simplest pre-processing approach: assign higher weights to underrepresented groups or oversample minority examples. Works for moderate imbalances; fails when the minority group is tiny or when bias is embedded in feature-target relationships rather than group proportions.

### Adversarial debiasing mechanics

Train a discriminator to predict the protected attribute from the model's internal representations; penalize the main model when the discriminator succeeds. The model learns representations from which protected information is (approximately) unrecoverable. Works well for representation bias; struggles with label bias (when ground-truth labels themselves reflect discrimination).

### Post-processing: threshold optimization

For each group, adjust the decision threshold to satisfy a chosen fairness criterion (e.g., equalize selection rates). Simple and model-agnostic, but requires group labels at deployment — which may be legally restricted (e.g., EU GDPR limits processing of protected attributes) and ethically fraught ("we need your race to treat you fairly").

### The "fairness through awareness" vs. "fairness through unawareness" debate

Fairness through unawareness (just exclude protected attributes) is provably insufficient — proxies leak protected information. Fairness through awareness (explicitly use protected attributes to enforce fairness) is more effective but legally and ethically contested. The emerging consensus: awareness is necessary for fairness, but its use must be transparent and justified.

## Exercises (continued)

6. In the Gender Shades study, why did intersectional analysis (race × gender) reveal disparities that single-axis analysis would miss? Design an experiment to test whether the same pattern holds for a hiring algorithm.
7. The SyRI ruling established that algorithmic welfare systems require "the same legal safeguards as human decision-making." What specific safeguards would you mandate, and how would you verify compliance?
8. Suppose a lending model achieves 90% accuracy but has a 15% false-positive-rate gap between racial groups. Using the impossibility results, explain what other fairness property must be violated and whether the model could be "fixed" without retraining.
9. Compare pre-processing (reweighting), in-processing (adversarial debiasing), and post-processing (threshold adjustment) for a recidivism model: which preserves calibration, which preserves accuracy, and which is most legally defensible?
10. Design a fairness audit for an educational proctoring system. What metrics would you compute, what stakeholder input would you need, and what remediation would you recommend?

## Further reading (continued)

- Corbett-Davies & Goel, "The measure and mismeasure of fairness" (2018).
- Chouldechova, "Fair prediction with disparate impact" (2017).
- Kleinberg, Mullainathan & Raghavan, "Inherent trade-offs in the fair determination of risk scores" (2017).
- Dwork et al., "Fairness through awareness" (2012).
- Hardt, Price & Srebro, "Equality of opportunity in supervised learning" (2016).
- Obermeyer et al., "Dissecting racial bias in an algorithm used to manage the health of populations" (Science 2019).
- Angwin et al., "Machine bias" (ProPublica 2016).
- Raji & Buolamwini, "Actionable auditing" (2019) — AI auditing methodology.
- EU AI Act high-risk system requirements; NYC Local Law 144.
