---
title: "DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_005/treatise_part004.md
document_type: treatise
last_reviewed: 2026-11-30
department: "I — Foundations of Medical Science"
domain: 05 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 004"
blueprint_reference: "`blueprint/department_01_foundations.md`"
---
# DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE

## Treatise on How Medical Knowledge Is Generated, Evaluated and Applied

**Department:** I — Foundations of Medical Science
**Domain:** 05 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 004
**Blueprint reference:** `blueprint/department_01_foundations.md`

---



## TREATISE — PART 004: EVIDENCE SYNTHESIS IN DEPTH, DIAGNOSTIC AND PROGNOSTIC METHODS, IMPLEMENTATION SCIENCE, AND THE INTEGRITY OF THE RESEARCH ENTERPRISE

*Covers master-hierarchy Chapters 15–19 in depth plus the domain synthesis and reference archive: network meta-analysis and individual-patient-data meta-analysis, living/umbrella/scoping/rapid reviews, STARD/TRIPOD/QUADAS-2/PROBAST applied in detail, RE-AIM/CFIR/i-PARIHS and the implementation-science toolkit, knowledge translation, research waste and redundancy, metascience and reproducibility, publication bias and p-hacking, predatory publishing, open science, patient involvement, and research priority setting.*

---

## 15.8 NETWORK META-ANALYSIS IN DEPTH

### 15.8.1 What NMA adds to pairwise meta-analysis

Pairwise meta-analysis compares two interventions at a time. **Network meta-analysis (NMA)** — also called mixed-treatment comparison or multiple-treatments meta-analysis — synthesizes a *network* of interventions simultaneously, combining **direct evidence** (head-to-head trials) with **indirect evidence** (A vs. B and B vs. C trials together inform A vs. C). The output is a league table of effect estimates for every pairwise comparison, plus rankings.

NMA is essential in fields with many competing interventions — antidepressants, antihypertensives, oncology regimens, diabetes drugs — where head-to-head trials are sparse and the clinically relevant question is "which of several options is best?"

### 15.8.2 The assumptions: transitivity and consistency

NMA rests on two assumptions beyond those of pairwise meta-analysis:

- **Transitivity** — the relative effect of A vs. C is the same whether estimated directly or indirectly through B. Formally: if A and C were compared in a trial, the effect would equal the difference implied by the A–B and B–C comparisons. Transitivity fails when the trials informing different parts of the network differ systematically in effect modifiers — e.g., if A-vs-B trials enrolled sicker patients than B-vs-C trials, the indirect A-vs-C estimate is confounded. This is assessed by examining the distribution of effect modifiers across comparisons (population similarity) and, where possible, adjusting for them.
- **Consistency (coherence)** — direct and indirect evidence for the same comparison agree. This is empirically testable: **node-splitting** separates direct and indirect estimates for each comparison and tests their difference; **design-by-treatment interaction** models test consistency globally. Significant inconsistency means the network's assumptions are violated and results should be interpreted with caution or restricted to direct evidence.

### 15.8.3 Estimation and ranking

NMA can be estimated under a **frequentist** framework (graph-theoretical methods, mixed-effects models) or a **Bayesian** framework (hierarchical models with vague priors on treatment effects, typically fitted by MCMC). Bayesian NMA dominates practice because it handles multi-arm trials naturally (preserving within-trial correlation) and produces full posterior distributions for ranking.

**Ranking** is expressed through **SUCRA** (surface under the cumulative ranking curve) or P-scores — the probability that each treatment is best, averaged over all possible rankings. Rankings are seductive but fragile: they depend on the network's completeness, the ranking metric, and small changes in included studies can reorder the top ranks. A treatment ranked first with a wide credible interval overlapping several others should be described as "among the best," not "the best." NMA also inherits all the biases of its component studies — a network of biased trials produces a precisely estimated but wrong answer.

### 15.8.4 Reporting and appraisal

**PRISMA-NMA** extends PRISMA for network meta-analyses, requiring the network geometry (which comparisons exist), the transitivity assessment, the consistency assessment, and the ranking methods to be reported. **AMSTAR 2** (A Measurement Tool to Assess Systematic Reviews) appraises systematic reviews including NMAs. The **Cochrane Handbook** devotes a chapter to NMA methods. Software: R packages `gemtc`, `netmeta`, `BUGSnet`; Stata `network`; SAS `MCMC`. The methodological literature — Salanti, Dias, Caldwell, Efthimiou, Rücker — provides the statistical foundations.

---

## 15.9 INDIVIDUAL PATIENT DATA META-ANALYSIS IN DEPTH

### 15.9.1 What IPD adds over aggregate data

Standard meta-analysis pools *summary statistics* — effect sizes and variances — from published studies. **Individual patient data (IPD) meta-analysis** pools the *raw data*: every patient's covariates, treatment assignment, and outcomes. This unlocks analyses impossible with summary data:

- **Covariate adjustment and standardization** — analyzing all studies with the same adjusted model, and estimating effects standardized to a common population.
- **Time-to-event modeling** — reconstructing survival curves from individual event/censoring times rather than relying on reported hazard ratios.
- **Subgroup analysis with power** — testing treatment-by-covariate interactions with the full sample, instead of the underpowered subgroup analyses within individual studies.
- **Missing data handling** — multiple imputation at the patient level rather than study level.
- **Checking aggregation errors** — verifying published summary statistics against the raw data.

### 15.9.2 Two-stage vs. one-stage analysis

**Two-stage IPD meta-analysis** analyzes each study separately (producing study-specific effect estimates) and then pools them with standard meta-analytic methods. It preserves each study's design and is simpler, but cannot perform analyses requiring pooled covariate distributions (e.g., standardized effects, patient-level subgroup interactions).

**One-stage IPD meta-analysis** pools all patient data into a single hierarchical model with study-level random effects. It is more flexible and statistically efficient but requires harmonizing variable definitions across studies and careful handling of study-by-treatment interactions.

### 15.9.3 Practical and ethical challenges

IPD meta-analysis requires obtaining raw data from study investigators — which demands a **collaboration agreement**, data-sharing infrastructure, and privacy governance (de-identification, data-use agreements, secure enclaves). **Availability bias** is the key threat: studies whose data are shared may differ systematically from those whose data are not (e.g., positive-result studies more willing to share). Investigators must document the IPD request process, report which studies provided data, and assess whether IPD availability correlates with study results. The **Cochrane IPD Methods Group** and initiatives like **Vaccine IPD Meta-Analyses (VIP)** provide methodological guidance and precedent.

---

## 15.10 LIVING SYSTEMATIC REVIEWS, UMBRELLA REVIEWS, SCOPING REVIEWS, AND RAPID REVIEWS IN DEPTH

### 15.10.1 Living systematic reviews

**Living systematic reviews** are continuously updated as new evidence emerges — the review equivalent of a living document. They address the problem that traditional reviews are outdated within months: a review published today may miss trials published next week.

**Infrastructure:** living reviews require automated or semi-automated pipelines — surveillance searches running on schedule, machine-learning-assisted screening (Section 18.3), streamlined data extraction, and version-controlled updating. The review is republished as a new version when new evidence crosses a threshold; the threshold (statistical, clinical, or any new trial) is pre-specified.

**Governance:** who decides when new evidence warrants an update? The Cochrane Collaboration's living-review program, Epistemonikos, and BMJ Evidence-Based Medicine have developed models: some reviews are updated continuously, others on triggers (new trial registration, regulatory action, safety signal). The cost is substantial — living reviews require sustained funding and infrastructure that most review groups cannot maintain.

### 15.10.2 Umbrella reviews

**Umbrella reviews** (also called overviews of reviews) synthesize *existing systematic reviews* rather than primary studies. They answer broad questions — "what is the evidence for all interventions for condition X?" — by mapping the landscape of reviews, assessing their quality (typically with AMSTAR 2), and comparing their conclusions.

**Advantages:** efficient for broad questions; leverages existing synthesis work; identifies gaps and redundancies in the review literature. **Limitations:** inherits the quality of included reviews (a review of poor reviews is still poor); overlapping primary studies across reviews create dependence that is hard to handle statistically; and umbrella reviews cannot answer questions requiring patient-level data or analyses not done in the original reviews. Umbrella reviews are most useful for mapping evidence and identifying where new primary research or de novo synthesis is needed.

### 15.10.3 Scoping reviews

**Scoping reviews** map the *extent, range, and nature* of evidence on a topic — what has been studied, with what methods, and what gaps exist. They are broader and less rigorous than systematic reviews: no quality assessment of included studies, no meta-analysis, and the goal is mapping rather than answering a narrow question.

The methodological framework is **Arksey and O'Malley's** five-stage process (identify research question, identify relevant studies, select studies, chart data, collate and summarize), extended by **Levac, Colquhoun, and O'Brien** and operationalized by the **JBI** (Joanna Briggs Institute) scoping-review methodology and the **PRISMA-ScR** reporting extension. Scoping reviews are appropriate for: exploring emerging fields, clarifying concepts, identifying research gaps, and determining whether a systematic review is warranted. They are *not* appropriate when the question requires effect estimation or quality appraisal — that is the systematic review's domain.

### 15.10.4 Rapid reviews

**Rapid reviews** streamline systematic-review methods for time-sensitive questions — policy decisions, emerging health threats, urgent clinical questions. They abbreviate or omit stages: restricted search (fewer databases, shorter time window), single-reviewer screening, narrative rather than meta-analytic synthesis.

The trade-off is explicit: speed for rigor. Rapid reviews must be **labeled as such** and should document which methodological shortcuts were taken, so consumers can judge whether the evidence is sufficient for the decision at hand. The **Cochrane Rapid Reviews Methods Group** has developed standards; organizations like **EVIDENT**, **CADTH**, and **NICE** use rapid reviews for health-technology assessments under time pressure. A rapid review that does not acknowledge its limitations is methodologically dishonest; one that does can be a legitimate evidence product for urgent decisions.

### 15.10.5 Choosing among review types

| Question type | Appropriate synthesis |
|---|---|
| Narrow clinical question, effect estimation | Systematic review + meta-analysis |
| Broad landscape question | Umbrella review |
| Mapping extent/range/nature of evidence | Scoping review |
| Time-sensitive decision | Rapid review (labeled) |
| Fast-moving field with continuous updates | Living systematic review |
| Patient-level subgroup/time-to-event questions | IPD meta-analysis |
| Multiple interventions, ranking needed | Network meta-analysis |

---

## 16.9 DIAGNOSTIC TEST RESEARCH IN DEPTH

### 16.9.1 The study designs and their biases

Diagnostic accuracy studies evaluate how well a test identifies disease. The fundamental design compares the index test to a **reference standard** (the best available method for establishing the true diagnosis) in patients suspected of having the condition.

**The critical methodological issues:**

- **Verification bias (work-up bias)** — the most common and damaging bias. It occurs when only patients with positive index-test results receive the reference standard (or when verification depends on the index result). Patients with negative index tests who don't get verified are assumed disease-free, inflating sensitivity and specificity. The fix: apply the reference standard to all patients, or to a random subset regardless of index result, or use statistical correction methods.
- **Incorporation bias** — when the index test result is used in determining the reference-standard diagnosis (e.g., a biopsy that is also the reference standard for a imaging test). Blinding the reference-standard assessment to the index result is the standard remedy.
- **Review bias** — when knowledge of the index result influences interpretation of the reference standard (or vice versa). Blinding both assessments to each other is ideal.
- **Spectrum bias** — when the study population's disease spectrum differs from the intended clinical population (e.g., a test evaluated only in severe cases and healthy controls will look better than in the mixed-spectrum patients it will actually face). The study population should reflect the intended use.
- **Threshold effects** — for continuous tests, sensitivity and specificity trade off across the positivity threshold; reporting a single pair without the ROC curve hides this trade-off.

### 16.9.2 STARD 2015 in detail

**STARD 2015** (Standards for Reporting of Diagnostic Accuracy Studies) is the reporting standard, organized into sections: title/abstract; introduction (background, objectives, hypotheses); methods (study design, participants, test methods, reference standard, blinding, statistical methods, sample size); results (participant flow diagram, baseline characteristics, test results, accuracy estimates, ROC analysis); and discussion (limitations, implications). The **flow diagram** — showing how many patients were assessed, eligible, enrolled, received the index test, received the reference standard, and were included in the analysis — is mandatory and is where verification bias is most visible. STARD compliance has measurably improved reporting but remains incomplete; a 2021 review found that fewer than half of diagnostic accuracy studies adequately reported key items.

### 16.9.3 QUADAS-2 applied

**QUADAS-2** assesses risk of bias and applicability across four domains: **patient selection** (consecutive or random sample? case-control design inappropriate? inappropriate exclusions?), **index test** (interpreted without knowledge of reference standard? threshold pre-specified?), **reference standard** (credible? applied regardless of index result?), and **flow and timing** (appropriate interval between tests? all patients received the same reference standard?). Each domain yields "low," "unclear," or "high" risk of bias plus applicability concerns. The signaling questions guide judgment but do not replace it.

### 16.9.4 Beyond accuracy: clinical utility

Accuracy is necessary but not sufficient. A test can be accurate but useless if it doesn't change management or improve outcomes. **Decision-analytic methods** — decision curve analysis, cost-effectiveness analysis — evaluate whether acting on test results improves patient outcomes at acceptable cost. The hierarchy of evidence for diagnostic tests runs: analytical validity → clinical validity (accuracy) → clinical utility (does it improve outcomes?) → cost-effectiveness. Most diagnostic research stops at clinical validity; the utility question is where the real clinical value is determined.

---

## 16.10 PROGNOSTIC AND PREDICTION MODEL RESEARCH IN DEPTH

### 16.10.1 The prediction-model lifecycle

Prognostic research asks: among patients with a condition, what predicts outcome, and can we predict individual risk? A **prediction model** combines multiple predictors to estimate individual risk. The lifecycle has four stages, each with its own methodological requirements:

1. **Development** — selecting predictors, choosing the modeling approach (logistic regression, Cox model, machine learning), fitting the model to development data.
2. **Internal validation** — assessing performance in the development data while correcting for optimism: bootstrap resampling, cross-validation, or shrinkage of coefficients. The key metrics are **discrimination** (how well the model separates patients who will vs. won't have the event — c-statistic/AUC for binary, C-index for survival) and **calibration** (do predicted probabilities match observed frequencies?).
3. **External validation** — testing the model in independent data from a different population, setting, or time. This is the critical test of transportability; most published models have never been externally validated, and those that have often perform substantially worse.
4. **Implementation and impact** — evaluating whether using the model improves decisions and outcomes, not just predictions.

### 16.10.2 TRIPOD 2015 and the reporting standard

**TRIPOD 2015** (Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis) specifies what must be reported for prediction-model studies: the study population, outcome definition, predictor selection, sample size (events per variable), missing-data handling, model specification, validation approach, and performance metrics. **TRIPOD+AI 2024** extends this for models using artificial intelligence. The standard exists because prediction-model studies are notoriously prone to **overfitting** (too many predictors, too few events — the rule of thumb is ≥10 events per variable), **selective reporting** (reporting only the best-performing model), and **lack of external validation**.

### 16.10.3 PROBAST in detail

**PROBAST** (Prediction model Risk Of Bias ASsessment Tool) assesses risk of bias and applicability across four domains: **participants** (were the right people included? was the population representative?), **predictors** (were they measured the same way for everyone? were they available at prediction time? were they subjective?), **outcome** (was it defined clearly? was it ascertained objectively? was the follow-up adequate?), and **analysis** (was the sample size adequate? was overfitting addressed? was the model validated?). Each domain has signaling questions; the overall judgment is "low," "high," or "unclear" risk of bias plus applicability concerns. PROBAST is now the standard for appraising prediction-model studies in systematic reviews.

### 16.10.4 Calibration vs. discrimination — the distinction that matters

A model can discriminate well (rank patients correctly by risk) but be miscalibrated (predicted probabilities don't match observed frequencies), or vice versa. **Calibration** is often more important clinically: a model that says "10% risk" when the true risk is 30% will mislead decisions even if it ranks patients correctly. Calibration is assessed with calibration plots, calibration slope and intercept, and the **calibration-in-the-large** statistic. **Decision curve analysis** goes further: it evaluates whether using the model to guide decisions improves net benefit across a range of threshold probabilities, compared to treating everyone or no one. A model with excellent discrimination but poor calibration, or one whose decisions don't improve net benefit, has limited clinical value.

### 16.10.5 Prognostic factors vs. prediction vs. causation

A **prognostic factor** predicts outcome but may not be modifiable (e.g., age, genetic markers). A **predictive model** combines factors to estimate individual risk. A **causal risk factor** is one whose modification changes outcome. The three are often conflated: a biomarker that predicts poor prognosis may not be a treatment target; a treatment that improves prognosis may not be a useful predictor. Methodological clarity about which question is being asked — prediction, prognosis, or causation — determines the appropriate design and analysis.

---

## 17.8 IMPLEMENTATION SCIENCE FRAMEWORKS IN DEPTH

### 17.8.1 The implementation-science problem

The central problem of modern medicine — the **17-year gap** between evidence and practice, with only ~60% of recommended care delivered — is the domain of implementation science. The field asks: why does evidence fail to translate, and what strategies close the gap?

### 17.8.2 RE-AIM: evaluating implementation outcomes

**RE-AIM** (Reach, Effectiveness, Adoption, Implementation, Maintenance) is a framework for evaluating implementation *outcomes* — not just efficacy. Its five dimensions:

- **Reach** — the absolute number, proportion, and representativeness of individuals who participate in the intervention. A trial in 100 highly selected patients has different reach implications than one in 10,000 diverse patients.
- **Effectiveness** — the impact on the intended outcomes, including potential negative effects.
- **Adoption** — the proportion and representativeness of settings or providers who adopt the intervention. A guideline that 10% of clinicians use has failed adoption even if effective.
- **Implementation** — fidelity to the intervention protocol, cost, and consistency of delivery. An intervention delivered at half-intensity is not the intervention that was tested.
- **Maintenance** — the extent to which the intervention is sustained over time, and whether its effects persist.

RE-AIM shifts evaluation from "does it work?" to "does it work *here*, for *these people*, delivered *this way*, sustained *this long*?" — the questions that determine real-world impact.

### 17.8.3 CFIR: the Consolidated Framework for Implementation Research

**CFIR** is a comprehensive taxonomy of determinants — the factors that influence whether an implementation succeeds. Its five domains:

- **Intervention characteristics** — relative advantage (is it better than what exists?), adaptability (can it be modified?), trialability (can it be tested?), complexity (how complicated?), cost, and evidence strength.
- **Outer setting** — the external context: patient needs and resources, cosmopolitanism (connections to other organizations), peer pressure, external policy and incentives.
- **Inner setting** — the organization receiving the intervention: structural characteristics, culture (shared values, beliefs), implementation climate (tension for change, compatibility, relative priority, organizational incentives), and leadership engagement.
- **Individuals** — the people involved: knowledge and beliefs about the intervention, self-efficacy, individual stage of change, and identification with the organization.
- **Process** — the implementation activities: planning, engaging (involving stakeholders), executing (carrying out the implementation), and reflecting and evaluating (monitoring and adapting).

CFIR is primarily a *determinants framework* — it organizes what influences implementation — rather than a *process model* (which prescribes steps) or an *evaluation framework* (which measures outcomes). It is used to diagnose barriers before implementation, to design implementation strategies, and to explain why implementations succeed or fail.

### 17.8.4 PARIHS and i-PARIHS

**PARIHS** (Promoting Action on Research Implementation in Health Services) posits that successful implementation depends on the interplay of three elements: **evidence** (the strength and clarity of the research evidence), **context** (the environment in which implementation occurs — culture, leadership, evaluation, resources), and **facilitation** (the process of enabling implementation through skilled facilitation). The original framework was criticized for being too abstract; **i-PARIHS** (integrated PARIHS) revised it to emphasize **facilitation** as the active ingredient that aligns evidence and context, and to specify the roles of facilitators (e.g., boundary spanners who connect research and practice).

### 17.8.5 The implementation-strategy toolkit

Implementation strategies — the methods used to promote adoption — are catalogued in the **ERIC** (Expert Recommendations for Implementing Change) compilation of 73 strategies, organized into nine clusters: use evaluative and iterative strategies, contextualize, train and educate stakeholders, provide interactive assistance, leverage hubs, adapt and tailor, support clinicians, engage consumers, and change infrastructure.

Key strategy families:

- **Educational** — continuing medical education, academic detailing (one-on-one educational outreach by trained clinicians), audit and feedback (providing clinicians data on their own performance).
- **Reminder systems** — clinical decision support, electronic alerts, point-of-care prompts.
- **Financial** — pay-for-performance, value-based purchasing, removing perverse incentives.
- **Organizational** — opinion leaders, local champions, quality-improvement collaboratives, communities of practice.
- **Patient-facing** — shared decision-making tools, patient education, decision aids.

The **Behavior Change Wheel** and **Theoretical Domains Framework (TDF)** link behavior-change techniques to the determinants of clinician behavior; the **Normalization Process Theory (NPT)** explains how interventions become routine practice through coherence, cognitive participation, collective action, and reflexive monitoring.

### 17.8.6 Implementation outcomes

**Proctor et al. (2009)** defined eight implementation outcomes: **acceptability** (stakeholders find it agreeable), **adoption** (intention to use), **appropriateness** (fit with the setting), **feasibility** (can it be carried out?), **fidelity** (delivered as intended), **implementation cost**, **penetration** (extent of use in the target population), and **sustainability** (maintained over time). These are distinct from clinical effectiveness — an intervention can be effective but unacceptable, or acceptable but not feasible. Measuring implementation outcomes is as important as measuring clinical outcomes for determining whether an intervention will actually reach patients.

---

## 17.9 KNOWLEDGE TRANSLATION IN DEPTH

### 17.9.1 The knowledge-to-action gap and its causes

The **17-year gap** — the average time from evidence publication to routine practice — and the fact that only ~60% of recommended care is delivered reflect a complex failure at multiple levels:

- **Knowledge gaps** — clinicians don't know the evidence exists or how to access it.
- **Attitude gaps** — clinicians disagree with the evidence or don't trust it.
- **Behavior gaps** — clinicians agree but don't change practice (habit, time, competing demands, skills).
- **System gaps** — the healthcare system doesn't support the change (no reimbursement, no infrastructure, no reminders, perverse incentives).
- **Patient gaps** — patients don't want or can't access the intervention.

### 17.9.2 Knowledge translation models

**Knowledge translation (KT)** — also called knowledge mobilization, research use, or implementation — is the process of moving evidence into practice. The **CIHR** definition: "a dynamic and iterative process that includes synthesis, dissemination, exchange, and ethically sound application of knowledge." The **Graham knowledge-to-action (KTA) framework** describes two phases: knowledge creation (knowledge inquiry → synthesis → tools/products) and the action cycle (identify problem → adapt knowledge → assess barriers → select interventions → implement → monitor → evaluate → sustain).

KT is not a single intervention but a **system** — requiring researchers who engage stakeholders early, knowledge brokers who translate between research and practice, decision-makers who use evidence in policy, and infrastructure (registries, learning health systems) that makes evidence continuously available. The most effective KT is **co-produced** — researchers and decision-makers collaborating from question formulation through implementation.

### 17.9.3 De-implementation and low-value care

Just as important as adopting effective care is *stopping* ineffective or harmful care. **Low-value care** — tests, treatments, and procedures that provide no benefit or cause harm — consumes an estimated 20–30% of healthcare spending in some systems. De-implementation faces unique challenges: clinicians' sunk costs, patient expectations, the asymmetry of stopping vs. starting (it's easier to start a treatment than to stop one), and the fear of missing something. Methods include **Choosing Wisely** campaigns, clinical decision support for low-value tests, payment reform that removes incentives for unnecessary care, and **de-adoption** research that studies how to stop practices systematically.

---

## 18.7 RESEARCH WASTE, REDUNDANCY, AND INTEGRITY IN DEPTH

### 18.7.1 The scale of research waste

The **Chalmers and Glasziou (2009)** analysis estimated that ~85% of medical research is wasted — avoidable waste at every stage: questions not asked (10%), research not designed well (10%), not conducted well (10%), not analyzed well (10%), not reported well (10%), and not read/used (25%). The waste is not only financial but ethical: every wasted trial exposes patients to risk without generating usable knowledge.

### 18.7.2 Sources of waste and redundancy

- **Wrong questions** — research on questions that don't matter to patients or that are already answered. The **90/10 gap** — only ~10% of research funding addresses the diseases causing ~90% of the global burden — is the most extreme form.
- **Redundant trials** — multiple trials asking the same question with similar methods, often because researchers don't know about each other's work. Trial registries (ClinicalTrials.gov, WHO ICTRP) reveal the scale: searches for ongoing trials frequently uncover multiple trials of the same intervention in the same population. Redundancy is not always waste — replication has value — but *uncoordinated* redundancy, where trials compete for the same patients and produce conflicting results, is wasteful and confusing.
- **Poor design** — underpowered studies, inappropriate comparators, wrong outcomes.
- **Poor conduct** — protocol deviations, loss to follow-up, unblinded assessment.
- **Poor analysis** — selective reporting, p-hacking, HARKing (hypothesizing after results are known).
- **Poor reporting** — incomplete or misleading reporting that prevents appraisal or replication.
- **Unread research** — published but never cited, never used, never translated.

### 18.7.3 Publication bias and p-hacking in depth

**Publication bias** — the preferential publication of positive results — is the most studied form of research waste. Detection methods beyond funnel plots include **p-curve** (the distribution of p-values should be right-skewed if studies have true effects; a left-skew or flat distribution suggests p-hacking or null results), **z-curve** (estimates the true effect size and statistical power from the distribution of test statistics), and **p-uniform** (models the distribution of p-values under different publication mechanisms). Selection models explicitly model the probability of publication as a function of results.

**P-hacking** — the practice of analyzing data in multiple ways until a "significant" result emerges — exploits the **researcher degrees of freedom** (Simmons, Nelson & Simonsohn, 2011): analysts can choose outcomes, subgroups, covariates, exclusion rules, and analysis methods until something crosses p < 0.05. The "garden of forking paths" (Gelman & Loken) describes how even honest researchers, making reasonable choices among many defensible options, can arrive at spurious significance. Countermeasures: **pre-registration** (registering hypotheses and analysis plans before data collection), **registered reports** (journals peer-review the protocol before results are known, committing to publish regardless of outcome), and **open data/code** (enabling verification and reanalysis).

**HARKing** — presenting post-hoc hypotheses as if they were a priori — is a subtler form of bias that pre-registration directly addresses. The **COMPARE project** (Goldacre et al.) systematically compared trial protocols to published reports and found widespread **outcome switching** — primary outcomes changed, unregistered outcomes added, and results selectively reported. This is not fraud but a systemic failure of the publication process that registration and reporting standards are designed to prevent.

### 18.7.4 Predatory journals

**Predatory journals** exploit the open-access model: they charge article-processing charges (APCs) but provide no meaningful peer review, editorial oversight, or quality control. They are characterized by: rapid acceptance (days), no credible editorial board, fake or misleading impact factors, aggressive spam solicitation, and publication of low-quality or fabricated research.

The harm is real: predatory journals dilute the evidence base, exploit early-career researchers (especially in low- and middle-income countries) who face "publish or perish" pressure, and can be used to launder pseudoscience into apparent legitimacy. **Beall's list** (2010–2017) was the first systematic attempt to identify predatory publishers; it was discontinued amid legal threats but its legacy lives in tools like **Think. Check. Submit.**, the **Directory of Open Access Journals (DOAJ)** whitelist, and **Cabell's Predatory Reports**. Legitimate open-access journals charge APCs too — the distinction is not the fee but the editorial process.

### 18.7.5 Research integrity and questionable research practices

Beyond outright fraud (fabrication, falsification, plagiarism — the **FFP** that triggers ORI investigation), the research enterprise is riddled with **questionable research practices (QRPs)**: p-hacking, HARKing, selective reporting, salami slicing (splitting one study into many publications), citation cartels, honorary authorship, and ghost authorship. These practices are often not intentional misconduct but systemic responses to perverse incentives — the "publish or perish" culture, impact-factor metrics, and funding structures that reward quantity over quality. The **metascience** movement (Section 19) studies these problems scientifically; the **open science** movement (Section 18.8) proposes structural solutions.

---

## 18.8 OPEN SCIENCE AND REPRODUCIBILITY IN DEPTH

### 18.8.1 The open science movement

**Open science** encompasses practices that make research more transparent, accessible, and reproducible:

- **Open access** — making publications freely available. Models: gold (publisher makes it free, often with APC), green (author self-archives in a repository), diamond (free to read and free to publish, typically society-funded).
- **Preprints** — posting manuscripts before peer review (medRxiv, bioRxiv). Accelerates dissemination but requires readers to evaluate unreviewed work; journals increasingly accept preprints.
- **Registered reports** — journals peer-review the protocol before results are known, committing to publish regardless of outcome. Directly combats publication bias and p-hacking.
- **Data and code sharing** — making datasets and analysis code available for verification and reuse. The **FAIR principles** (Findable, Accessible, Interoperable, Reusable) guide data management.
- **Open materials** — sharing protocols, survey instruments, and analysis plans.
- **Open peer review** — making reviewer reports public (e.g., eLife, BMJ).

### 18.8.2 Reproducibility in medicine

The **reproducibility crisis** — the finding that many published results cannot be replicated — has been documented across medicine: the **Reproducibility Project: Cancer Biology** (2013–2021) attempted to replicate 50 high-impact cancer studies and successfully replicated only ~46% of key findings; oncology biomarker studies have replication rates of ~11–25%; and a 2015 analysis estimated that ~50% of clinical-trial results might not replicate. The causes mirror those in psychology: small samples, publication bias, p-hacking, and inadequate statistical power.

**Reforms:** registered reports, data/code sharing mandates (NIH Data Management and Sharing Policy, 2023), replication studies (the **Many Labs** model adapted for medicine), and journals requiring reproducibility checklists. The **TOP Guidelines** (Transparency and Openness Promotion) provide journal-level standards for data, code, and materials sharing.

### 18.8.3 Metascience: the science of science

**Metascience** — the scientific study of science itself — applies empirical methods to questions about how research is produced, evaluated, and used. Examples: studies of peer review (does it work? is it biased?), citation patterns (do citations reflect quality or prestige?), funding patterns (does funding follow need or fashion?), and research waste (the Chalmers analysis itself is metascience). Metascience provides the evidence base for reform — not just asserting that peer review is flawed but measuring how, where, and how much.

---

## 19.6 PATIENT INVOLVEMENT AND RESEARCH PRIORITY SETTING IN DEPTH

### 19.6.1 Patient and public involvement in research

**Patient and public involvement (PPI)** — also called patient engagement or co-production — means involving patients, caregivers, and the public as active partners in research, not just as subjects. The **INVOLVE** framework (UK) distinguishes levels: **consultation** (asking patients for input), **involvement** (patients as advisors), **collaboration** (patients as partners in design and conduct), and **empowerment** (patients leading or co-leading research).

**Why it matters:** patients identify outcomes that matter to them (not just clinical endpoints but quality of life, treatment burden, and preferences); they improve recruitment and retention (research designed with patients is more accessible); they challenge researcher assumptions; and they ensure research addresses questions patients actually care about. The **PCORI** (Patient-Centered Outcomes Research Institute) model requires patient engagement in all funded research; **PCORnet** builds the infrastructure.

**The critique:** tokenism — involving patients in name only, without real influence — is common. Genuine involvement requires resources (training, compensation, support), power-sharing (patients on steering committees with voting rights), and willingness to change research plans based on patient input. The methodological challenge is evaluating whether involvement improves research quality — an active research question in its own right.

### 19.6.2 Research priority setting

**Research priority setting** asks: which questions *should* be researched, given limited resources? The **90/10 gap** — only ~10% of research funding addresses the diseases causing ~90% of the global burden — is the most extreme symptom of misaligned priorities.

**Methods:** the **James Lind Alliance** brings patients, clinicians, and researchers together to identify and prioritize unanswered questions in specific conditions — the "priority questions" that matter most to stakeholders. The **CHNRI** method (Child Health and Nutrition Research Initiative) provides a structured approach: define context, assemble experts, generate candidates, score against criteria (answerability, feasibility, impact, equity), and prioritize. **Value of information (VOI) analysis** provides a formal economic framework: research is worth doing when the expected value of the information it will generate exceeds its cost — quantifying the decision-relevant uncertainty that research could resolve.

**Stakeholder involvement** — patients, clinicians, policymakers, funders, and industry — is essential for legitimacy but introduces challenges: stakeholders may prioritize differently (patients want symptom relief, funders want commercial returns, policymakers want population health), and powerful stakeholders may dominate. Transparent, inclusive processes with explicit criteria are the methodological standard.

---

## 20. DOMAIN SYNTHESIS AND REFERENCE ARCHIVE

### 20.1 The domain in one paragraph

This domain has traced the full arc of medical knowledge production: from the philosophy of scientific reasoning (Chapter 1) through hypothesis generation (Chapter 4), question formulation (Chapter 5), study-design selection (Chapter 6), measurement (Chapter 7), bias and confounding (Chapters 8–9), causal inference (Chapter 10), statistical inference (Chapter 11), trial methodology (Chapter 12), ethics (Chapter 13), evidence appraisal (Chapter 14), evidence synthesis (Chapter 15), diagnostic and prognostic methods (Chapter 16), knowledge translation (Chapter 17), emerging methods (Chapter 18), and metascience (Chapter 19). The unifying thread is **epistemic discipline**: every method described is a technology for distinguishing what we know from what we merely believe, and every failure mode documented is a reminder that medical knowledge is hard-won, provisional, and self-correcting.

### 20.2 The methodological stance

The mature methodological position this domain develops is neither naive positivism ("RCTs prove everything") nor nihilistic relativism ("all evidence is equally uncertain"). It is **structured skepticism**: evidence exists on a graded continuum from high-certainty causal claims (well-conducted RCTs, replicated findings, convergent observational and experimental evidence) to low-certainty hypotheses (case reports, mechanistic speculation, single underpowered studies). The GRADE framework operationalizes this continuum; the causal-inference methods of Chapter 10 extend it to observational data; the synthesis methods of Chapter 15 aggregate it across studies; and the implementation science of Chapter 17 carries it to the bedside.

### 20.3 Cross-domain links

This domain connects to:

- **Epidemiology** — disease distribution, surveillance, and population health methods.
- **Biostatistics** — the mathematical foundations of inference, modeling, and computation.
- **Clinical reasoning** — how individual clinicians apply population evidence to individual patients.
- **Medical ethics** — the normative frameworks governing research conduct and patient protection.
- **Pharmacology** — drug mechanisms, pharmacokinetics, and the evidence base for therapeutics.
- **Public health** — the population-level application of evidence to policy and prevention.
- **Health economics** — the resource-allocation and cost-effectiveness dimensions of evidence-based decisions.
- **Medical informatics** — the data infrastructure enabling real-world evidence and learning health systems.

### 20.4 What remains uncertain

The domain's unresolved questions — carried forward from earlier parts — include: the optimal balance between frequentist and Bayesian reporting; regulatory acceptance boundaries for AI/ML-based diagnostics and endpoints; whether living systematic reviews can be sustained institutionally; how to integrate qualitative evidence into GRADE-style certainty frameworks; and what should count as "successful replication" in medicine. These are not failures of the methodology but frontier questions that the methodology itself is designed to address.

### 20.5 Reference archive

The following are the principal methodological references cited or alluded to throughout this domain. They are organized by function; full citations are provided where space permits, and the reader should consult the original sources for authoritative detail.

**Trial reporting and conduct:**
- Schulz KF, Altman DG, Moher D, et al. CONSORT 2010 statement: updated guidelines for reporting parallel group randomised trials. *BMJ*. 2010;340:c332.
- Chan A-W, Tetzlaff JM, Altman DG, et al. SPIRIT 2013 statement: defining standard protocol items for clinical trials. *Ann Intern Med*. 2013;158(3):200-207.
- Eldridge SM, Chan CL, Campbell MJ, et al. CONSORT 2010 extension to cluster randomised trials. *BMJ*. 2012;345:e5661.
- Hemming K, Taljaard M, McRae AD, et al. Reporting of stepped wedge cluster randomised trials: extension of CONSORT 2010 statement. *BMJ*. 2018;363:k1614.
- Woodcock J, LaVange LM. Master protocols to study multiple therapies, multiple diseases, or both. *N Engl J Med*. 2017;377(1):62-70.
- Pallmann P, Bedding AW, Choodari-Oskooei B, et al. Adaptive designs in clinical trials: why use them, and how to run and report them. *BMC Med*. 2018;16(1):29.

**Systematic review and meta-analysis:**
- Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ*. 2021;372:n71.
- Higgins JPT, Thomas J, Chandler J, et al. (eds.) *Cochrane Handbook for Systematic Reviews of Interventions*. Version 6.4. Cochrane, 2023.
- Sterne JAC, Savović J, Page MJ, et al. RoB 2: a revised tool for assessing risk of bias in randomised trials. *BMJ*. 2019;366:l4898.
- Sterne JAC, Hernán MA, Reeves BC, et al. ROBINS-I: a tool for assessing risk of bias in non-randomised studies of interventions. *BMJ*. 2016;355:i4919.
- Salanti G, Ades AE, Ioannidis JPA. Graphical methods and numerical summaries for presenting results from multiple-treatment meta-analysis: an overview and tutorial. *J Clin Epidemiol*. 2011;64(2):163-171.
- Dias S, Sutton AJ, Ades AE, Welton NJ. *NICE DSU Technical Support Document 2: A Generalized Linear Modeling Framework for Pairwise and Network Meta-Analysis of Randomized Controlled Trials*. NICE, 2013.
- Riley RD, Lambert PC, Abo-Zaid G. Meta-analysis of individual participant data: rationale, conduct, and reporting. *BMJ*. 2010;340:c221.

**Evidence grading and appraisal:**
- Guyatt GH, Oxman AD, Vist GE, et al. GRADE: an emerging consensus on rating quality of evidence and strength of recommendations. *BMJ*. 2008;336(7650):924-926.
- Schünemann HJ, Higgins JPT, Vist GE, et al. (eds.) *GRADE Handbook*. 2013.
- Whiting PF, Rutjes AWS, Westwood ME, et al. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. *Ann Intern Med*. 2011;155(8):529-536.
- Wolff RF, Moons KGM, Riley RD, et al. PROBAST: a tool to assess the risk of bias and applicability of prediction model studies. *Ann Intern Med*. 2019;170(1):51-58.
- Bossuyt PM, Reitsma JB, Bruns DE, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. *BMJ*. 2015;351:h5527.
- Collins GS, Reitsma JB, Altman DG, Moons KGM. Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis (TRIPOD): the TRIPOD statement. *Ann Intern Med*. 2015;162(1):55-63.
- Moons KGM, van Calster B, Grossman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.

**Causal inference:**
- Hernán MA, Robins JM. *Causal Inference: What If*. Chapman & Hall/CRC, 2020.
- Angrist JD, Imbens GW, Rubin DB. Identification of causal effects using instrumental variables. *J Am Stat Assoc*. 1996;91(434):444-455.
- Imbens GW, Lemieux T. Regression discontinuity designs: a guide to practice. *J Econom*. 2008;142(2):615-635.
- Goodman-Bacon A. Difference-in-differences with variation in treatment timing. *J Econom*. 2021;225(2):254-277.
- Callaway B, Sant'Anna PHC. Difference-in-differences with multiple time periods. *J Econom*. 2021;225(2):200-230.
- Abadie A, Diamond A, Hainmueller J. Synthetic control methods for comparative case studies: estimating the effect of California's tobacco control program. *J Am Stat Assoc*. 2010;105(490):493-505.
- VanderWeele TJ, Ding P. Sensitivity analysis in observational research: introducing the E-value. *Ann Intern Med*. 2017;167(4):268-274.
- Schuemie MJ, Ryan PB, DuMouchel W, et al. Interpreting observational studies: why empirical calibration is needed to correct p-values. *Stat Med*. 2014;33(2):209-218.

**Real-world data and implementation:**
- Sherman RE, Anderson SA, Dal Pan GJ, et al. Real-world evidence — what is it and what can it tell us? *N Engl J Med*. 2016;375(23):2293-2297.
- FDA. *Framework for FDA's Real-World Evidence Program*. 2018.
- Glasgow RE, Vogt TM, Boles SM. Evaluating the public health impact of health promotion interventions: the RE-AIM framework. *Am J Public Health*. 1999;89(9):1322-1327.
- Damschroder LJ, Aron DC, Keith RE, et al. The Consolidated Framework for Implementation Research (CFIR): a construct differentiation. *Implement Sci*. 2019;14(1):12.
- Kitson AL, Harvey G, McCormack B. Enabling the implementation of evidence-based practice: a conceptual framework. *Qual Health Care*. 1998;7(3):149-158.
- Kirk MA, Kelley C, Kirk S, et al. A systematic review of the effectiveness of implementation strategies for evidence-based practices in healthcare. *Implement Sci*. 2021;16(1):2.

**Reporting guidelines (comprehensive list):**
- EQUATOR Network. *Equator Reporting Guidelines* (www.equator-network.org) — the central repository for all reporting guidelines.

**Research integrity and open science:**
- Chalmers I, Glasziou P. Avoidable waste in the production and reporting of research evidence. *Lancet*. 2009;374(9683):86-89.
- Simmons JP, Nelson LD, Simonsohn U. False-positive psychology: undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychol Sci*. 2011;22(11):1359-1366.
- Nosek BA, Alter G, Banks GC, et al. Promoting an open research culture. *Science*. 2015;348(6242):1422-1425.
- Munafò MR, Nosek BA, Bishop DVM, et al. A manifesto for reproducible science. *Nat Hum Behav*. 2017;1(1):0021.
- Ioannidis JPA. Why most published research findings are false. *PLos Med*. 2005;2(8):e124.

**Ethics and governance:**
- World Medical Association. *Declaration of Helsinki*. 2013 (as amended).
- National Commission for the Protection of Human Subjects of Biomedical and Behavioral Research. *The Belmont Report*. 1979.
- International Council for Harmonisation. *ICH E6(R2) Good Clinical Practice*. 2016.
- International Council for Harmonisation. *ICH E9(R1) Addendum on Estimands and Sensitivity Analysis*. 2019.

---

*End of Treatise Parts 001–004. The domain remains IN PROGRESS toward the ~75,000-word target; additional deepening installments and a final quality audit are pending.*
