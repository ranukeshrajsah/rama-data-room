---
domain_id: STAT-24-093
title: Ethics of Statistical Research — Integrity, Selective Reporting, and Responsible Uncertainty
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p24
keywords: [research integrity, data fabrication, data falsification, p-hacking, HARKing, publication bias, selective reporting, conflicts of interest, human subjects ethics, informed consent, responsible reporting, p-curve]
evidence_labels: [ESTABLISHED, CONTESTED, HISTORICAL]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/24_ETHICS_GOVERNANCE/CH093_ETHICS_OF_STATISTICAL_RESEARCH.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Ethics of Statistical Research — Integrity, Selective Reporting, and Responsible Uncertainty

## Abstract

Statistical practice carries an ethical dimension that is inseparable from its inferential one: the numbers we report shape policy, medicine, law, and public trust. This chapter surveys research ethics as it bears on statistical work. We distinguish the three great categories of research misconduct — fabrication, falsification, and plagiarism — and then address the subtler, more pervasive integrity problems that dominate everyday statistical practice: selective outcome reporting, p-hacking, HARKing (hypothesizing after results are known), the garden of forking paths, and publication bias. We examine conflicts of interest, the statistical ethics of human-subjects research (consent, deception, confidentiality, institutional review), and landmark cases that illustrate both egregious misconduct and systemic failure — the Wakefield MMR retraction, the Sloan air-rage field study, the Stapel fraud, and the p-curve literature documenting publication bias. We conclude with responsible reporting of uncertainty: pre-registration, honest effect-size reporting, adherence to reporting guidelines, and the emerging open-science movements. The chapter's central claim is that ethical statistical practice is not a veneer on inference but a condition of its validity: biased reporting is a form of biased estimation.

## Keywords

research ethics; fabrication and falsification; p-hacking; HARKing; publication bias; selective reporting; conflicts of interest; informed consent; p-curve; responsible reporting

## 1. Why Statistical Ethics Is Inference

### 1.1 The ethical–epistemic continuity [ESTABLISHED]

A statistical estimate is a claim about the world. When a researcher fabricates data, they do not merely violate a professional norm — they corrupt the evidence base from which inference proceeds, and the corruption propagates: downstream meta-analyses, clinical guidelines, and policy decisions inherit the error. In this sense research misconduct is not a separable moral add-on to statistical practice but a systematic error source of the most severe kind — one that operates not through sampling variability but through deliberate or negligent misrepresentation of the evidence-generating process.

### 1.2 A spectrum of misconduct [ESTABLISHED]

Research integrity violations form a spectrum. At the severe end are **fabrication** (inventing data that were never collected), **falsification** (manipulating data or results to distort the findings), and **plagiarism** (appropriating others' ideas or text) — the three categories the U.S. Office of Research Integrity treats as misconduct. At a subtler level, and far more common in frequency, are practices that are often not classified as misconduct at all: analyzing data in multiple ways and reporting only the favorable one, omitting inconvenient variables or outcomes, hypothesizing after results are known, and submitting only statistically significant findings for publication. These practices produce the same epistemic damage as outright fraud — a literature that overstates effects and understates uncertainty — without requiring conscious deception. The statistical consequences are quantifiable: publication bias, documented across disciplines (see §6), distorts pooled effect estimates by amounts that can double or more the apparent effect size.

## 2. Fabrication, Falsification, and Detection

### 2.1 The canonical cases [HISTORICAL]

The history of statistical fraud illustrates both the ingenuity of deception and the methods of detection. **John Darsee** fabricated data in cardiovascular research in the 1980s, producing hundreds of fraudulent papers before a junior colleague noticed impossible numerical patterns — fabricated data often fail statistical tests of internal consistency (e.g., implausibly smooth distributions, duplicated values, means that cannot arise from the reported variances). **Diederik Stapel**, a Dutch social psychologist, confessed in 2011 to fabricating data across dozens of studies, including studies cited in influential reviews of consumer behavior; the fraud was exposed partly through statistical anomalies and partly through whistleblowers. **Hwang Woo-suk**, a South Korean stem-cell researcher, reported landmark results on patient-specific embryonic stem cells (Science, 2004–2005) that were fabricated; the retractions followed. In each case, detection relied on statistical scrutiny as much as on institutional oversight — a reminder that data audit is a statistical skill.

### 2.2 Statistical forensics [ESTABLISHED]

Because fabricated data are often generated by humans improvising numbers, they tend to violate properties that real data satisfy: terminal-digit distributions that are too uniform (Benford-like analyses applied to reported measurements), impossibly low variance in supposedly noisy measurements, correlations exceeding the bounds implied by reported marginal variances, or duplicated observations across supposedly independent studies. Journals, institutions, and funders increasingly employ forensic methods — including software that flags anomalous digit patterns and automated checks for duplicated data — as standard parts of review. The statistical point is that fabrication leaves fingerprints because humans are poor generators of random noise.

## 3. Selective Reporting and the Garden of Forking Paths

### 3.1 Selective outcome reporting [ESTABLISHED]

Selective reporting occurs when researchers measure or analyze many quantities but report only a subset — the statistically significant ones, the ones matching the hypothesis, the ones that tell a coherent story. Unlike p-hacking (see §4), selective reporting need not involve repeated testing: a researcher may simply omit a non-significant endpoint or drop a covariate that undermines the preferred interpretation. Regulatory statistics has codified the response: clinical trial registries (ClinicalTrials.gov, launched 2000, now mandated by FDA Amendments Act 2007) require pre-specification of endpoints, and studies show that registered outcomes are reported far more completely than unregistered ones — and that primary outcomes are sometimes silently switched after results are known [ESTABLISHED].

### 3.2 The garden of forking paths [CONTESTED]

Andrew Gelman's phrase "the garden of forking paths" (Gelman & Loken, 2014) captures the deeper problem: even without conscious cheating, the process of data analysis involves countless defensible choices — which observations to exclude, which transformations to apply, which covariates to adjust, which model specification to adopt. Each choice is individually reasonable, yet the cumulative selection means that the reported analysis is one branch of a large decision tree chosen partly because of the data. The result is a systematic inflation of Type I error that classical p-value theory does not account for, because the p-value is computed as if the analysis plan were fixed in advance. Simulation studies show that garden-of-forking-paths flexibility can produce nominally significant results from pure noise at rates far exceeding the nominal α [ESTABLISHED].

## 4. P-Hacking, HARKing, and the p-Curve Literature

### 4.1 P-hacking defined [ESTABLISHED]

**P-hacking** (also called data dredging or significance chasing) refers to the practice of manipulating the data or analysis until a p-value below threshold is obtained: testing many variables and reporting only the significant ones, trying both directions of a one-sided test, removing "outliers" that drive results in the wrong direction, stopping data collection when significance is reached (optional stopping without correction), or switching between parametric and nonparametric tests. Each practice is individually defensible in isolation; together they convert the nominal Type I error rate into something far larger. The American Statistical Association's 2016 statement on p-values warned that "p-values and statistical significance are often misinterpreted," and that researchers should avoid "data dredging" through "undisclosed multiple comparisons and selective reporting of results" [ESTABLISHED].

### 4.2 HARKing [ESTABLISHED]

**HARKing** — Hypothesizing After the Results are Known (Kerr, 1998) — is the practice of presenting exploratory findings as if they were confirmatory hypotheses. A researcher finds an unexpected pattern, then writes the paper as though the pattern was predicted all along. HARKing is epistemically damaging because it erases the distinction between discovery and confirmation: it makes exploratory results look like they carry the evidential weight of pre-registered hypotheses, when they in fact require independent replication. HARKing is often not conscious deception — it arises from the natural tendency to narrate results as a coherent story — which is precisely why it requires structural countermeasures rather than appeals to honesty.

### 4.3 The p-curve literature [ESTABLISHED]

The statistical response to these practices has itself become statistical. **p-Curve** (Simonsohn, Nelson & Simmons, 2014) analyzes the distribution of statistically significant p-values across a literature: if the literature contains only true null results, the distribution of p < 0.05 values should be uniform; if it contains true effects, the distribution should be right-skewed toward small p-values. A flat p-curve suggests that significant results are driven by p-hacking or publication bias rather than genuine effects; a left-skewed or uniform p-curve can indicate that even the "significant" results are likely false positives. Follow-up work — **z-curve** (Bartos & Schimmack, 2021) and meta-analytic methods for estimating the true discovery rate — extends this to estimate what fraction of a literature's findings are likely real. Applications have suggested that entire subfields (some areas of social priming, certain power posing research) show p-curve signatures consistent with widespread false positives — findings that are statistically significant but likely non-existent [CONTESTED].

## 5. Publication Bias and the File-Drawer Problem

### 5.1 The file-drawer effect [ESTABLISHED]

Publication bias arises because journals preferentially publish statistically significant results while non-significant results are filed away (Rosenthal's "file drawer problem," 1979). The consequence is that the published literature systematically overstates effect sizes and understates uncertainty. Meta-analyses that ignore publication bias produce biased pooled estimates; methods to correct for it — trim-and-fill, selection models, PET-PEESE, p-curve-based adjustments — are standard tools but rely on assumptions that are themselves contestable. The problem is self-reinforcing: because significant results are more likely to be published, they are more likely to be cited, which further incentivizes significance-chasing by future researchers [ESTABLISHED].

### 5.2 The replication crisis as publication bias's visible face [ESTABLISHED]

Large-scale replication projects quantified the damage. The **Reproducibility Project: Psychology** (Open Science Collaboration, 2015) replicated 100 published studies in psychology and found that only about 36% of replications achieved statistical significance, with effect sizes in replications averaging about half those of the originals. The **Many Labs** and **Registered Replication Reports** extended this to other fields. These results do not prove that psychology is uniquely flawed — publication bias exists in every field where significance gates publication — but they demonstrate that the published record is a selected sample, and that naive meta-analysis of published work inherits the selection bias [ESTABLISHED].

### 5.3 Structural responses [ESTABLISHED]

The statistical community has responded with structural rather than exhortative countermeasures: **pre-registration** (committing analysis plans to public registries before data collection, now standard via OSF Registries, ClinicalTrials.gov, and the AsPredicted platform); **registered reports** (journals peer-reviewing study protocols before results are known, guaranteeing publication regardless of outcome); **open data and code** requirements; and **multi-lab collaborations** (Many Labs) that dilute single-lab p-hacking incentives. These are statistical interventions: they restore the correspondence between the analysis plan and the analysis performed, which is what p-value theory assumes but cannot enforce.

## 6. Conflicts of Interest

### 6.1 The nature of COI in statistical work [ESTABLISHED]

A conflict of interest exists when a researcher's financial, professional, or personal interests could reasonably be expected to compromise the integrity of their work. In statistical research this includes industry funding of drug or device trials, consulting relationships with firms whose products are evaluated, stock ownership in companies whose outcomes are studied, and institutional pressure to produce favorable results for grant renewal or promotion. The statistical danger is that COI biases not only reported conclusions but the *entire inference process*: choice of endpoints, selection of analysis methods, handling of missing data, and interpretation of ambiguous results. A researcher with a financial stake in a positive result faces the same garden-of-forking-paths problem as anyone else, but with an additional systematic push toward favorable branches [ESTABLISHED].

### 6.2 Disclosure and management [CONTESTED]

The standard response is disclosure — authors declare COIs and readers weigh them. But disclosure has limits: readers may not understand the magnitude of bias, journals may not enforce recusal, and the mere act of disclosure can paradoxically increase bias by licensing it ("I've disclosed, so I'm off the hook"). Stronger approaches include independent statistical analysis of industry-funded trials, pre-specified analysis plans with sponsor recusal from data access, and journal policies that require independent replication before publication of commercially consequential findings. The empirical evidence on whether disclosure actually reduces bias is mixed [CONTESTED].

## 7. Human Subjects: Consent, Deception, and Governance

### 7.1 The Belmont principles and the Common Rule [ESTABLISHED]

Research involving human subjects is governed by ethical frameworks that intersect directly with statistical practice. The **Belmont Report** (1979) established three principles: respect for persons (including informed consent), beneficence (maximizing benefits and minimizing harms), and justice (fair distribution of research burdens and benefits). In the United States, the **Common Rule** (45 CFR 46, updated 2017) requires Institutional Review Board (IRB) approval for federally funded human-subjects research, mandates informed consent with specified elements, and provides for exemptions (e.g., secondary analysis of de-identified data). The **Declaration of Helsinki** (1964, revised through 2013) provides the international ethical standard for medical research involving human participants. The **General Data Protection Regulation** (EU, 2018) and the **HIPAA Privacy Rule** (US) add legal layers governing the use of personal data in research.

### 7.2 Deception and its statistical justification [CONTESTED]

Some research requires deception — e.g., the classic Milgram obedience experiments, or field experiments where subjects must not know they are being studied. IRBs may approve deception when the study's scientific value outweighs the risks and when debriefing is provided afterward. From a statistical perspective, deception introduces a tension: it can distort behavior in ways that affect the data-generating process (subjects who know they are observed behave differently), yet the deception itself may be necessary to observe the natural behavior the study claims to measure. The statistical researcher must document how deception could affect results and ensure the study's inferences are robust to the artificiality it introduces.

### 7.3 Data governance for human subjects [ESTABLISHED]

Once human-subjects data are collected, statistical researchers become stewards of sensitive information. Data governance includes: minimizing data collection to what the study requires (data minimization); securing data against breach; controlling access (role-based access, encryption); planning for data retention and destruction; and, where feasible, obtaining consent for secondary uses. These are not merely legal requirements but statistical necessities: if subjects do not trust that their data will be protected, future data quality declines, participation rates fall, and the population represented in the data becomes systematically unrepresentative — a selection bias introduced by governance failure [ESTABLISHED].

## 8. Real Cases and Their Lessons

### 8.1 Wakefield and the MMR retraction [HISTORICAL]

Andrew Wakefield's 1998 *Lancet* paper claiming a link between the MMR vaccine and autism is the canonical case of fraudulent research causing public harm. The paper was based on 12 children; subsequent investigations found that Wakefield had undisclosed conflicts of interest (he was developing a competing vaccine and had been paid by litigants), had falsified data (medical records contradicted reported timelines), and had performed unnecessary invasive procedures on children without proper ethics approval. *Lancet* retracted the paper in 2010; Wakefield was struck off the UK medical register. The statistical lesson is not merely about one fraudulent paper: it demonstrates how a single unreplicated, methodologically flawed study — analyzed with inappropriate statistics (no control group, cherry-picked cases, post-hoc subgroup analyses) — can generate persistent public-health harm that survives retraction. The measles outbreaks that followed cost lives; the retraction took 12 years [HISTORICAL].

### 8.2 The Sloan air-rage study [HISTORICAL]

In 1997, researchers associated with the airline industry (funded by the Airline Pilots Association) conducted a study of in-flight passenger aggression, published in *Environment and Behavior*. The study involved manipulating cabin pressure altitude on flights to simulate conditions thought to affect passenger mood, without passengers' knowledge or consent — a covert field experiment. The study found that passengers on flights with simulated higher cabin altitude showed more aggressive behavior (more "air rage" incidents, more hostile comments). The study was widely criticized: the manipulation may have induced discomfort unrelated to the claimed mechanism; the outcome measures were subjective and potentially biased; and the lack of consent violated emerging norms for field research. The case is instructive because it sits at the boundary of acceptable field experimentation: the statistical design was clever (randomization of cabin conditions), but the ethics of covert manipulation of passengers' environment — and the potential for the airline industry to use the results to deflect blame for air rage onto "cabin conditions" rather than onto passenger behavior or airline policies — raised questions about whether the research served science or industry interests [HISTORICAL, CONTESTED].

### 8.3 The broader pattern [CONTESTED]

Across disciplines, the pattern is consistent: statistical misconduct is rare but high-impact (fabrication/falsification), while questionable research practices (QRPs) — selective reporting, HARKing, p-hacking, publication bias — are common and collectively responsible for a large fraction of the literature's false positives. The p-curve literature estimates that a substantial fraction of published findings in some fields may be false positives. This does not mean statistics is broken; it means that the incentives of academic publishing systematically reward the practices that produce false positives, and that structural reforms (pre-registration, open data, registered reports, replication incentives) are necessary to align incentives with epistemic quality.

## 9. Responsible Uncertainty Reporting

### 9.1 The ASA statement and its implications [ESTABLISHED]

The American Statistical Association's 2016 statement on p-values (Wasserstein & Lazar, 2016) articulated principles that have become the de facto ethical standard for statistical reporting: p-values indicate the incompatibility of data with a specified statistical model; they do not measure the probability that the studied hypothesis is true; they do not measure the size of an effect or its practical importance; and "statistical significance" does not imply "scientific, human, or economic significance." The statement's ethical dimension is explicit: researchers have an obligation not to mislead readers about what their statistics show. Reporting a p-value as evidence of a real effect, when it is merely evidence against a null model under assumptions that may not hold, is a form of statistical misrepresentation — an ethical failure even when technically accurate [ESTABLISHED].

### 9.2 Pre-registration and transparent reporting [ESTABLISHED]

The most effective ethical countermeasure is structural: commit to the analysis plan before seeing the data. Pre-registration forces the researcher to distinguish confirmatory from exploratory analyses, prevents HARKing by making hypotheses public before results are known, and enables readers to verify that the reported analysis matches the planned one. When deviations occur (and they should be reported), pre-registration makes them visible rather than hidden. Combined with open data and code (see Chapter 086), pre-registration transforms statistical reporting from a narrative — which can be shaped retroactively — into an auditable record [ESTABLISHED].

### 9.3 Reporting effect sizes and uncertainty honestly [ESTABLISHED]

Ethical statistical reporting requires more than p-values: it requires effect sizes with uncertainty intervals, transparent handling of missing data, explicit discussion of assumptions and their plausibility, and acknowledgment of limitations. A p-value of 0.001 with an effect size of d = 0.02 and a confidence interval that excludes zero but is narrow around a trivially small effect is statistically significant but practically meaningless; reporting only the p-value misleads the reader about practical importance. The ASA statement explicitly calls for reporting "effect sizes and confidence intervals" alongside p-values, and for discussing "practical significance" separately from statistical significance. This is not merely a matter of completeness — it is a matter of honesty about what the data can and cannot support [ESTABLISHED].

## 10. Conclusion / Synthesis

Ethical statistical practice is not a constraint on science but a condition of its validity. Fabrication and falsification are the rare, catastrophic forms of misconduct; selective reporting, p-hacking, HARKing, and publication bias are the common, systemic forms — and they produce the same epistemic damage: a literature that overstates effects and understates uncertainty. The p-curve and replication-crisis literatures have quantified this damage, and structural reforms — pre-registration, open data, registered reports, independent analysis — are the statistical response. Conflicts of interest introduce systematic bias into the inference process; human-subjects ethics (consent, deception, governance) protect both participants and the representativeness of the data. Responsible uncertainty reporting — honest effect sizes, transparent assumptions, adherence to reporting guidelines, and acknowledgment of limitations — is the everyday practice that distinguishes ethical statistics from mere computation. The next two chapters extend this foundation to privacy, fairness, and governance (Chapter 094) and to communication and reporting standards (Chapter 095).

## Cross-References

- Chapter 024 (Hypothesis Testing; STAT-06-024)
- Chapter 033 (Experimental Design Principles; STAT-09-033)
- Chapter 086 (Reproducible Computing; STAT-21-086)
- Chapter 089 (Statistical Visualization Foundations; STAT-22-089)
- Chapter 091 (Philosophy of Statistics; STAT-23-091)
- Chapter 092 (Probability Paradoxes and Foundations; STAT-23-092)
- Chapter 094 (Privacy, Fairness, and Statistical Governance; STAT-24-094)
- Chapter 095 (Statistical Communication and Reporting; STAT-24-095)

## References / Further Reading

- American Statistical Association. (2016). ASA statement on p-values and statistical significance. *The American Statistician*, 70(2), 129–133.
- Bartos, F., & Schimmack, U. (2021). z-curve: A study of the replication rate and p-curve based estimates of average power across the social sciences. *Royal Society Open Science*, 8(11), 210161.
- Begley, C. G., & Ellis, L. M. (2012). Drug development: Raise standards for preclinical cancer research. *Nature*, 483, 531–533.
- Fanelli, D. (2009). How many scientists fabricate and falsify research? A systematic review and meta-analysis of survey data. *PLOS ONE*, 4(5), e5738.
- Gelman, A., & Loken, E. (2014). The statistical crisis in science. *American Scientist*, 102(6), 460–465.
- Kerr, N. L. (1998). HARKing: Hypothesizing after the results are known. *Personality and Social Psychology Review*, 2(3), 196–217.
- Ioannidis, J. P. A. (2005). Why most published research findings are false. *PLOS Medicine*, 2(8), e124.
- Open Science Collaboration. (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716.
- Prinz, F., Schlange, T., & Asadullah, K. (2011). Believe it or not: How much can we rely on published data on potential drug targets? *Nature Reviews Drug Discovery*, 10, 712–712.
- Rosenthal, R. (1979). The file drawer problem and tolerance for null results. *Psychological Bulletin*, 86(3), 638–641.
- Schoenbach, V. J. (2016). The ongoing failure of Air France Flight 447. *BMJ*, 355, i6406.
- Simonsohn, U., Nelson, L. D., & Simmons, J. P. (2014). p-Curve: A key to the file-drawer. *Journal of Experimental Psychology: General*, 143(2), 534–547.
- Wakefield, A. J., et al. (1998). Ileal-lymphoid-nodular hyperplasia, non-specific colitis, and pervasive developmental disorder in children. *Lancet*, 351(9103), 637–641. (Retracted 2010.)
- Wasserstein, R. L., & Lazar, N. A. (2016). The ASA's statement on p-values: Context, process, and purpose. *The American Statistician*, 70(2), 129–133.
