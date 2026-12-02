---
domain_id: STAT-24-095
title: Statistical Communication and Reporting — Uncertainty, Effect Sizes, Transparency, and Public Risk Communication
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p24
keywords: [statistical communication, uncertainty communication, confidence intervals, p-values, natural frequencies, effect sizes, practical significance, reporting standards, TRIPOD, CONSORT, STROBE, reproducible reporting, risk communication, statistical literacy]
evidence_labels: [ESTABLISHED, CONTESTED, HISTORICAL]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/24_ETHICS_GOVERNANCE/CH095_STATISTICAL_COMMUNICATION_REPORTING.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Statistical Communication and Reporting — Uncertainty, Effect Sizes, Transparency, and Public Risk Communication

## Abstract

The final statistical act is communicative: after data are collected, models fitted, and inferences drawn, the researcher must convey what was found — and, crucially, how uncertain the finding is — to an audience that may include clinicians, policymakers, journalists, and the public. This chapter surveys the craft and ethics of statistical reporting. We examine how uncertainty is communicated — the persistent misuse of p-values, the advantages of confidence intervals and natural frequencies, and the psychological research on what audiences actually understand. We cover the reporting of estimates and tests: effect sizes, practical significance, and the ASA's 2016 statement on p-values. We review transparent reporting standards for studies and models — CONSORT, STROBE, TRIPOD — and the infrastructure of reproducible supplements (code, data, analysis scripts). We address the distinct challenge of risk communication to the public — how to convey probabilities of rare events, screening results, and health risks without inducing panic or false reassurance. We conclude with statistical literacy: the competencies required to consume statistical claims critically, and the educational and institutional responses to widespread innumeracy. The chapter's central argument is that statistical communication is not a translation of technical results into plain language but a distinct skill with its own theory, evidence base, and ethical obligations — because miscommunication of uncertainty is a form of statistical error with real-world consequences.

## Keywords

statistical communication; uncertainty; confidence intervals; p-values; natural frequencies; effect sizes; reporting standards; TRIPOD; CONSORT; STROBE; reproducibility; risk communication; statistical literacy

## 1. The Communication Imperative

### 1.1 Statistics as a communicative act [ESTABLISHED]

A statistical analysis that is never communicated has no effect on the world. Every reported estimate, test, and model is a message to an audience, and like all messages it can be misunderstood, misused, or deliberately distorted. The statistical literature has historically focused on the *production* of inferences — estimation, testing, modeling — while treating communication as a secondary concern. But the evidence is clear that communication failures are common and consequential: medical guidelines have been shaped by misreported trials; public health responses have been distorted by misunderstood risk statistics; and public trust in science has been eroded by retracted findings that were communicated with more confidence than the evidence warranted. Statistical communication is therefore not a soft skill but a technical competency with its own literature, standards, and ethical obligations [ESTABLISHED].

### 1.2 The audience problem [ESTABLISHED]

Statistical reports reach heterogeneous audiences with vastly different statistical literacy. A paper in *The Lancet* may be read by a clinical trialist, a hospital administrator, a science journalist, and an educated layperson — each with different prior knowledge, cognitive resources, and goals. The communicator must decide how much technical detail to include, which representations to use (numbers, tables, graphs, analogies), and how to calibrate the level of uncertainty disclosure. The research on risk communication (Fischhoff, Slovic, Lichtenstein & Read, 1978; Gigerenzer, 2008) shows that the same information can be understood very differently depending on format: "a 30% chance of rain" means something different to a meteorologist than to a farmer deciding whether to hold a wedding. Effective communication requires tailoring to the audience's decision context, not merely translating jargon into plain language [ESTABLISHED].

## 2. Communicating Uncertainty

### 2.1 The p-value problem [ESTABLISHED]

The p-value is the most commonly reported statistical quantity and the most commonly misunderstood. The ASA's 2016 statement (Wasserstein & Lazar, 2016) identified six principles: p-values indicate the incompatibility of data with a specified statistical model; they do not measure the probability that the hypothesis is true; they do not measure effect size or importance; and "statistical significance" does not imply "practical significance." Despite this, p-values continue to be reported as if they were probabilities of truth — "p < 0.05 means there's a 95% chance the effect is real" — which is a fundamental misunderstanding. The p-value is a conditional probability under the null hypothesis; it says nothing about the probability of the alternative. Communicating p-values responsibly requires explicit acknowledgment of what they do and do not show, and ideally supplementing or replacing them with more informative quantities [ESTABLISHED].

### 2.2 Confidence intervals vs. p-values [ESTABLISHED]

Confidence intervals (CIs) are widely regarded as superior to p-values for communication because they convey both the magnitude and the precision of an estimate. A 95% CI of [0.02, 0.18] for a treatment effect tells the reader that the effect is likely positive (the interval excludes zero) and that the plausible range is from a small to a moderate effect — information that a p-value of 0.01 cannot convey. However, CIs are also frequently misinterpreted: the common error is to say "there's a 95% probability the true value is in this interval" — which is incorrect for a frequentist CI (the interval either contains the true value or it doesn't; the 95% refers to the long-run coverage of the procedure). Bayesian credible intervals avoid this problem but require specifying a prior, which may not be appropriate in all contexts. The choice between CI types and the care with which they are explained are matters of statistical communication ethics [ESTABLISHED, CONTESTED].

### 2.3 Natural frequencies [ESTABLISHED]

Gerd Gigerenzer and colleagues have demonstrated that **natural frequencies** — expressing probabilities as counts out of a natural reference class ("10 out of every 1,000 women with a positive mammogram actually have breast cancer") — are understood far better than equivalent percentages or conditional probabilities. In the classic mammography problem, when the base rate is low (0.8%), a positive test result implies only about a 7–9% probability of actually having the disease — a counterintuitive result that most physicians and patients get wrong when the problem is presented in conditional-probability format but get right when presented as natural frequencies. Gigerenzer's work (Gigerenzer & Hoffrage, 1995; Gigerenzer, 2008) shows that the *format* of statistical information is as important as its content: the same numbers, presented differently, can produce dramatically different understanding. Natural frequencies align with how humans naturally process quantities — as counts of things that happen to people like us — rather than as abstract probabilities [ESTABLISHED].

### 2.4 Visual communication of uncertainty [ESTABLISHED]

Graphs can communicate uncertainty effectively or misleadingly. A forest plot showing effect sizes with confidence intervals allows a reader to see both the magnitude and precision of multiple studies at a glance; a bar chart showing only point estimates without error bars conceals uncertainty entirely. The literature on statistical graphics (Tufte, 1983; Few, 2009; Chapter 089) emphasizes that visual representations should make uncertainty *visible* — through error bars, confidence bands, and distributions — rather than hiding it. The ethical obligation is to choose representations that accurately convey the degree of uncertainty, not those that maximize the apparent significance of the result [ESTABLISHED].

## 3. Reporting Estimates, Tests, and Effect Sizes

### 3.1 The ASA statement and practical significance [ESTABLISHED]

The ASA's 2016 statement explicitly calls for reporting effect sizes and confidence intervals alongside p-values, and for discussing "practical significance" separately from "statistical significance." A statistically significant result with a trivial effect size is not a finding of practical importance; a non-significant result with a large effect size and wide confidence interval may still be practically important (the study may simply be underpowered). Reporting only p-values hides this distinction. The ethical obligation is to report the full picture: the point estimate, its uncertainty, and an honest assessment of whether the effect matters in context [ESTABLISHED].

### 3.2 Effect sizes [ESTABLISHED]

Effect sizes quantify the magnitude of a relationship or difference, independent of sample size. Common measures include Cohen's d (standardized mean difference), odds ratios, correlation coefficients (r), and regression coefficients. Reporting effect sizes is essential because p-values depend on sample size: with a large enough sample, even a trivially small effect can be statistically significant. Effect sizes allow readers to judge practical importance — a Cohen's d of 0.2 is "small," 0.5 is "medium," and 0.8 is "large" by convention (Cohen, 1988) — though these benchmarks are guidelines, not laws, and the practical significance of an effect depends on context. The ethical failure is reporting a p-value without an effect size, or reporting an effect size without discussing its practical implications [ESTABLISHED].

### 3.3 Transparent reporting of tests [ESTABLISHED]

When reporting hypothesis tests, ethical practice requires: specifying the null and alternative hypotheses; reporting the test statistic, degrees of freedom, and p-value; reporting the effect size; reporting the confidence interval; discussing assumptions and whether they were checked; and acknowledging any deviations from the planned analysis. The CONSORT statement (for randomized trials) and STROBE statement (for observational studies) provide checklists for this kind of transparent reporting (see §4). The deeper ethical obligation is to report *all* analyses that were conducted, not just the ones that produced significant results — selective reporting of tests is a form of p-hacking (Chapter 093) [ESTABLISHED].

## 4. Reporting Standards for Studies and Models

### 4.1 CONSORT for randomized trials [ESTABLISHED]

The **CONSORT statement** (Consolidated Standards of Reporting Trials; Schulz, Altman & Moher, 2010) is a 25-item checklist for reporting randomized controlled trials. It requires reporting of the trial design, participant flow, baseline characteristics, outcomes, harms, and limitations. CONSORT was developed in response to evidence that many trials were reported inadequately — key information about randomization, blinding, and missing data was often omitted, making it impossible to assess the trial's validity. The CONSORT checklist and flow diagram have become the standard for trial reporting, and extensions exist for cluster trials, non-inferiority trials, pragmatic trials, and other designs. The statistical point is that transparent reporting is a precondition for meta-analysis: if trials report their methods and results completely, they can be combined reliably; if they omit key details, the meta-analysis inherits the omissions [ESTABLISHED].

### 4.2 STROBE for observational studies [ESTABLISHED]

The **STROBE statement** (Strengthening the Reporting of Observational Studies in Epidemiology; von Elm et al., 2007) is the observational-study counterpart to CONSORT, with 22 items covering cohort, case-control, and cross-sectional designs. Like CONSORT, STROBE addresses the problem of incomplete reporting: observational studies often fail to describe how participants were selected, how variables were measured, how confounding was addressed, and how missing data were handled. STROBE-compliant reporting enables readers to assess the study's validity and to include it in meta-analyses. The EQUATOR Network (Enhancing the QUAlity and Transparency Of health Research) maintains a comprehensive database of reporting guidelines for different study types [ESTABLISHED].

### 4.3 TRIPOD for prediction models [ESTABLISHED]

The **TRIPOD statement** (Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis; Coll et al., 2015) addresses the reporting of studies that develop, validate, or update prediction models — increasingly common in medicine (e.g., cardiovascular risk scores, cancer prognosis models). TRIPOD requires reporting of the model's development data, predictors, outcome, model-building procedure, model performance (discrimination and calibration), and validation results. The statement was motivated by evidence that many prediction model studies were poorly reported, making it impossible to assess whether the model was valid or applicable to new populations. TRIPOD's emphasis on calibration — how well predicted probabilities match observed frequencies — reflects the recognition that discrimination (AUC) alone is insufficient for clinical utility [ESTABLISHED].

### 4.4 Statistical model reporting beyond guidelines [ESTABLISHED]

Beyond formal guidelines, ethical model reporting requires: documenting the software and versions used; reporting random seeds for stochastic procedures; providing access to code and data where possible; describing preprocessing steps; reporting hyperparameter choices; and acknowledging computational limitations. These are the domain of reproducible research (Chapter 086), but they are also ethical obligations: if a model cannot be reproduced, its results cannot be verified, and unverifiable results should not inform decisions. The rise of open science — pre-registration, open data, open code, registered reports — represents a structural response to the reproducibility crisis documented in Chapter 093 [ESTABLISHED].

## 5. Reproducible Supplements and Open Science

### 5.1 The reproducibility crisis [ESTABLISHED]

The reproducibility crisis — the finding that many published results cannot be replicated — has been documented across disciplines. The Reproducibility Project: Psychology (Open Science Collaboration, 2015) found that only about 36% of replications achieved statistical significance, with effect sizes in replications averaging about half those of the originals. Similar projects in cancer biology (Begley & Ellis, 2012; Prinz et al., 2011), economics (Camerer et al., 2016), and other fields have found comparable replication rates. The causes are multifactorial — publication bias, p-hacking, low power, and inadequate reporting — but a consistent theme is that incomplete reporting makes replication impossible: if the original analysis is not fully documented, the replication attempt is a guess [ESTABLISHED].

### 5.2 Supplements as a statistical obligation [ESTABLISHED]

Reproducible supplements — code, data, analysis scripts, and detailed documentation — are increasingly expected by journals and funders. A well-constructed supplement allows an independent researcher to reproduce the analysis exactly, verify the reported results, and explore alternative analyses. The statistical point is that transparency is not merely a matter of openness but of *verifiability*: a result that cannot be reproduced is not a reliable result, and reporting standards that omit the information needed for reproduction are ethically deficient. Journals that require data and code availability (e.g., *Nature*, *Science*, PLOS) are implementing this principle; others lag behind [ESTABLISHED].

## 6. Risk Communication to the Public

### 6.1 The distinct challenge [ESTABLISHED]

Communicating statistical risk to the public — the probability of disease, the likelihood of a natural disaster, the safety of a product — is a specialized form of statistical communication with its own challenges. The public is often innumerate (unable to reason probabilistically), emotionally engaged (fear, hope, and trust affect interpretation), and decision-relevant (they must act on the information). The communicator's task is to convey the magnitude and uncertainty of risk in a way that supports informed decision-making without inducing panic or false reassurance [ESTABLISHED].

### 6.2 Effective risk communication [ESTABLISHED]

The risk communication literature (Fischhoff, Slovic, Lichtenstein & Read, 1978; Gigerenzer, 2008; Lipkus, 2007) identifies several principles for effective communication: use natural frequencies rather than conditional probabilities; provide absolute risks rather than relative risks ("the risk increases from 1 in 10,000 to 2 in 10,000" is more informative than "the risk doubles"); use visual aids (icon arrays, frequency trees) to make quantities concrete; acknowledge uncertainty explicitly; and tailor the message to the audience's numeracy and decision context. The ethical obligation is to communicate risk honestly — not to exaggerate to motivate behavior change, nor to downplay to avoid alarm — and to provide enough information for the audience to make their own informed decisions [ESTABLISHED].

### 6.3 The "screening dilemma" [CONTESTED]

A persistent challenge in risk communication is the communication of screening results — mammograms, PSA tests, colonoscopies — where the base rate of disease is low and false positives are common. A woman who receives a positive mammogram may believe she has a high probability of breast cancer, when in fact the probability may be only 10–20% (depending on age and risk factors). Communicating this accurately requires natural frequencies and explicit discussion of base rates; failing to do so can lead to unnecessary anxiety, overtreatment, and erosion of trust in screening programs. The ethical obligation is to communicate the full picture — the probability of disease given a positive test, the probability of a false positive, and the potential harms of follow-up procedures — not just the alarming headline [CONTESTED].

## 7. Statistical Literacy and Its Discontents

### 7.1 The numeracy problem [ESTABLISHED]

Statistical literacy — the ability to understand, evaluate, and communicate statistical information — is a foundational competency for citizenship in a data-driven society. Yet studies consistently find that many adults struggle with basic probabilistic reasoning: the mammography problem (above) is correctly solved by only about 10–20% of physicians and a similar fraction of the general public when presented in conditional-probability format; natural frequencies improve performance dramatically but do not eliminate errors. The problem is not merely educational but structural: statistical information is often presented in formats that are hard to understand (conditional probabilities, relative risks, p-values), and the people responsible for communicating it (journalists, clinicians, policymakers) may themselves lack statistical literacy [ESTABLISHED].

### 7.2 Gigerenzer's critique of "mindless statistics" [HISTORICAL]

Gerd Gigerenzer's essay "Mindless Statistics" (2004) argued that statistical practice has become ritualized — researchers apply statistical tests mechanically, report p-values without understanding them, and confuse statistical significance with practical importance. Gigerenzer's critique is not anti-statistical but pro-understanding: he argues that statistical methods should be chosen for their fitness to the research question, not for their ritual significance. The implication for communication is that statistical reports should explain *why* a particular method was chosen, what it can and cannot show, and how the results should be interpreted — not merely report the output of a statistical procedure [HISTORICAL].

### 7.3 Educational and institutional responses [ESTABLISHED]

Responses to the numeracy problem include: reforming statistics education to emphasize conceptual understanding over mechanical computation (the "statistical literacy" movement); developing communication tools (natural frequencies, icon arrays, visualizations) that make statistical information accessible; requiring statistical literacy training for professionals who communicate statistics (journalists, clinicians, policymakers); and promoting open science practices that make statistical claims verifiable. The statistical researcher has an ethical obligation to communicate in ways that are accessible to the intended audience — not to dumb down the science, but to present it in formats that support accurate understanding [ESTABLISHED].

## 8. Conclusion / Synthesis

Statistical communication is the final and most consequential stage of statistical practice: it determines whether rigorous analysis produces accurate understanding or dangerous misunderstanding. The evidence is clear that p-values are routinely misinterpreted; that confidence intervals and natural frequencies are better communication tools but require careful explanation; that effect sizes and practical significance must be reported alongside statistical significance; and that transparent reporting standards (CONSORT, STROBE, TRIPOD) are essential for cumulative science. Risk communication to the public requires specialized skills — natural frequencies, absolute risks, visual aids, and explicit acknowledgment of uncertainty — that differ from technical reporting to peers. Statistical literacy is a societal challenge that requires educational reform, better communication tools, and institutional support. The ethical obligation of the statistical researcher is not merely to conduct rigorous analysis but to communicate its results honestly, accurately, and accessibly — because miscommunication of uncertainty is a form of statistical error with real-world consequences. Chapters 093 and 094 established the ethical foundations of research integrity and governance; this chapter completes the triad by addressing the communication that makes statistical knowledge actionable.

## Cross-References

- Chapter 024 (Hypothesis Testing; STAT-06-024)
- Chapter 086 (Reproducible Computing; STAT-21-086)
- Chapter 089 (Statistical Visualization Foundations; STAT-22-089)
- Chapter 091 (Philosophy of Statistics; STAT-23-091)
- Chapter 092 (Probability Paradoxes and Foundations; STAT-23-092)
- Chapter 093 (Ethics of Statistical Research; STAT-24-093)
- Chapter 094 (Privacy, Fairness, and Statistical Governance; STAT-24-094)
- Chapter 110 (Encyclopedia of Methods and Tests; STAT-28-110)

## References / Further Reading

- American Statistical Association. (2016). ASA statement on p-values and statistical significance. *The American Statistician*, 70(2), 129–133.
- Begley, C. G., & Ellis, L. M. (2012). Drug development: Raise standards for preclinical cancer research. *Nature*, 483, 531–533.
- Camerer, C. F., et al. (2016). Evaluating replicability of laboratory experiments in economics. *Science*, 351(6280), 1433–1436.
- Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.). Erlbaum.
- Coll, A., et al. (2015). Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis (TRIPOD). *Annals of Internal Medicine*, 162(1), 55–63.
- Fischhoff, B., Slovic, P., Lichtenstein, S., & Read, S. (1978). *How Safe Is Safe Enough?* Plenum Press.
- Few, S. (2009). *Now You See It: Simple Visualization Techniques for Quantitative Analysis*. Analytics Press.
- Gigerenzer, G. (2004). Mindless statistics. *The Journal of Socio-Economics*, 33(5), 587–606.
- Gigerenzer, G. (2008). *Rationality for Mortals: How People Cope with Uncertainty*. Oxford University Press.
- Gigerenzer, G., & Hoffrage, U. (1995). How to improve Bayesian reasoning without instruction: Frequency formats. *Psychological Review*, 102(4), 684–704.
- Lipkus, I. M. (2007). Numeric, verbal, and visual formats of conveying health risks: A review of patient preference. *Medical Decision Making*, 27(2), 140–150.
- Open Science Collaboration. (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716.
- Prinz, F., Schlange, T., & Asadullah, K. (2011). Believe it or not: How much can we rely on published data on potential drug targets? *Nature Reviews Drug Discovery*, 10, 712–712.
- Schulz, K. F., Altman, D. G., & Moher, D. (2010). CONSORT 2010 statement: Updated guidelines for reporting parallel group randomised trials. *BMJ*, 340, c332.
- Tufte, E. R. (1983). *The Visual Display of Quantitative Information*. Graphics Press.
- von Elm, E., et al. (2007). The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement. *PLoS Medicine*, 4(10), e296.
- Wasserstein, R. L., & Lazar, N. A. (2016). The ASA's statement on p-values: Context, process, and purpose. *The American Statistician*, 70(2), 129–133.
