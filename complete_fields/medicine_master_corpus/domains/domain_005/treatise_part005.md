---
title: "DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_005/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "I — Foundations of Medical Science"
domain: 05 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 005"
blueprint_reference: "`blueprint/department_01_foundations.md`"
---
# DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE

## Treatise on How Medical Knowledge Is Generated, Evaluated and Applied

**Department:** I — Foundations of Medical Science
**Domain:** 05 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 005
**Blueprint reference:** `blueprint/department_01_foundations.md`

---





## TREATISE — PART 005: HEALTH ECONOMICS AND ECONOMIC EVALUATION IN MEDICAL RESEARCH

*Covers introduced Chapter 23: economic evaluation as a research method — the forms of evaluation (cost-effectiveness, cost-utility, cost-benefit), the measurement of costs and outcomes (QALY, DALY), discounting, decision-analytic modeling (trees, Markov, microsimulation), incremental cost-effectiveness ratios and thresholds, sensitivity and value-of-information analysis, budget-impact analysis, health-technology assessment bodies and reference cases, pharmacoeconomics in drug regulation, methods research, and the methodological critiques of the QALY framework.*

---

## 23. HEALTH ECONOMICS AND ECONOMIC EVALUATION IN MEDICAL RESEARCH

### 23.1 Why economics belongs inside the methodology domain

Every clinical trial answers a question of the form "does intervention A produce better outcomes than intervention B?" The economic question is different and prior: "is the additional benefit worth the additional resources?" Medicine operates under scarcity. A health system has finite staff time, equipment, operating-theatre hours, and budgets; every dollar spent on one intervention is a dollar not spent on another. A trial that demonstrates a statistically significant but economically absurd benefit — a marginally better drug at fifty times the cost — has produced true knowledge and made a bad recommendation. Economic evaluation is the methodological bridge between *what works* and *what should be done*, and it belongs in a domain about research methods for the same reason statistics does: it is a disciplined technology for answering a question that clinical intuition answers badly.

The field has its own vocabulary, which must be fixed before anything else. **Cost-effectiveness analysis (CEA)** compares interventions in terms of a natural unit — cost per life-year gained, per case detected, per relapse prevented, per point of symptom reduction. **Cost-utility analysis (CUA)** is the dominant form in modern HTA because it uses the quality-adjusted life year (QALY), a unit that combines length and quality of survival into one metric. **Cost-benefit analysis (CBA)** monetizes both costs and outcomes, expressing everything in currency units; it is theoretically pure but rarely feasible because placing a dollar value on a life or a year of health is methodologically contested. **Cost-minimization analysis** applies only when outcomes are demonstrably equivalent — the cheaper intervention wins — and is often misused to avoid the harder question of whether outcomes are truly equal. **Cost-consequence analysis** disaggregates costs and outcomes without forcing them into a single ratio, and is useful when the outcome space is multidimensional and a single index would obscure clinically important differences.

A related discipline, **health economics**, is broader: it studies how health systems allocate resources, how markets for pharmaceuticals and provider services function, how insurance and payment systems shape behavior, and how population health is produced. This chapter treats only the *evaluation* subset — the methods by which a research study or a decision model estimates whether an intervention is worth its cost. That is the part that functions as a research method alongside trial design, causal inference, and evidence synthesis.

### 23.2 The perspective problem: whose costs count?

The single most consequential methodological choice in economic evaluation is the **perspective** — the viewpoint from which costs and outcomes are counted. The same intervention produces entirely different cost-effectiveness ratios under different perspectives.

- **Healthcare/payer perspective** counts only costs borne by the health system: drugs, procedures, hospital stays, physician fees. It answers "what does this cost the payer?"
- **Societal perspective** counts everything: healthcare costs plus patient-borne costs (copayments, travel, informal caregiving, lost productivity). It answers "what does this cost society?"
- **Patient/family perspective** counts costs and outcomes experienced directly by the patient and family.
- **Provider perspective** counts the costs and revenues of the delivering organization.
- **Government perspective** counts costs to a specific level of government — sometimes narrower than the healthcare payer when budgets span ministries.

The choice is not cosmetic; it is definitional. An intervention that shifts costs from the hospital to the patient — cheaper drug, more self-administration, more travel — looks cost-saving to the payer but cost-increasing to society. A hospital-at-home program that reduces inpatient days but requires a family caregiver looks cost-effective to the health system but may impose real burdens on families. Most HTA bodies now mandate the **societal perspective** for the reference case or come close to it (NICE in the UK uses a healthcare perspective with exceptions for social care and some patient costs; Australia's PBAC and Canada's CADTH have moved toward broader perspectives), but the debate continues because the societal perspective requires data — productivity losses, caregiver time — that health systems do not routinely collect.

A second definitional problem is **cost vs. transfer**. A price paid to another sector (e.g., a hospital paying a pharmacy) is a cost to one agent and a benefit to another; within a societal calculation it nets out. **Opportunity cost** — what the resources could have produced if used elsewhere — is the theoretically correct measure of cost, and prices are used as proxies because opportunity costs are almost never directly observable. When prices are distorted — patented drugs priced far above production cost, regulated tariffs far below market value — the cost-effectiveness ratio inherits the distortion. The pharmaceutical industry's own prices are the most contested input in the whole enterprise: a drug's list price is a strategic choice by the manufacturer, not a measure of resource cost, and HTA bodies in some jurisdictions negotiate confidential discounts that change the effective price without changing the published one.

### 23.3 Measuring costs

Costs fall into categories that recur across every economic evaluation:

- **Direct medical costs** — the intervention itself, drugs, procedures, hospital days, outpatient visits, diagnostics, adverse-event management.
- **Direct non-medical costs** — patient-borne expenses: transport to care, home modifications, informal caregiving time valued at a wage or replacement cost.
- **Indirect costs (productivity costs)** — lost output due to illness or treatment: absenteeism, presenteeism, early retirement, premature mortality. Measured either by the **human-capital approach** (value lost wages and output) or the **friction-cost approach** (value only the period until a worker is replaced — generally considered more realistic because most workers are eventually replaced and the economy adjusts).
- **Informal caregiver costs** — the time family members spend caring, which is real resource use even though unpaid.
- **Future costs** — the cost of treating unrelated diseases later in life gained by extending survival. This is the controversial "future costs" or "medical costs of survival" problem: an intervention that extends life will generate additional healthcare costs in the extended years, and whether these count against the intervention depends on the framework. The issue is most acute for preventive interventions in children, where decades of future healthcare costs accrue.

**Costing methods** range from **micro-costing** (itemizing every resource used — most accurate, most labor-intensive) through **case-mix and DRG-based costing** (assigning average costs per diagnosis-related group) to **charges-to-cost conversion** (using billing data with conversion factors) and **literature-based costing** (adopting costs from published studies). The methodological quality of costing is frequently the weakest link in economic evaluations: trials rarely collect resource-use data prospectively, and retrospective costing introduces error that sensitivity analysis must acknowledge.

Two practical details matter more than they appear. First, **currency and price year**: costs must be expressed in a stated currency and a stated price year, with inflation adjustment when combining sources from different years. Second, **unit costs vs. quantities**: a well-reported evaluation separates the *quantity* of resources used (which the intervention controls) from the *unit price* (which the payer controls). This separation matters because interventions that reduce quantities but not prices — shorter hospital stays at unchanged daily rates — look different from those that reduce both.

A third detail is the distinction between **accounting cost and economic cost**. The tariff a hospital charges for a bed-day is an accounting construct shaped by reimbursement rules, not the resource cost of providing that bed-day. Conversely, the *marginal* cost of an extra patient in a hospital with spare capacity may be far below the average cost, because fixed costs (buildings, equipment, core staffing) are incurred regardless. Economic evaluation that uses average tariffs systematically overstates the cost of interventions that add utilization in systems with slack capacity — and understates it in systems already at capacity. This is why some evaluations adopt a **capacity-adjusted** or **marginal-cost** perspective for specific questions, even though the reference case uses average costs for comparability.

### 23.4 Measuring outcomes: QALY, DALY, and the problem of quality

The QALY is defined as: **time in a health state × the utility weight of that state**. A year lived in perfect health contributes 1.0 QALY; a year lived at utility 0.6 contributes 0.6. The utilities come from preference measurements — **standard gamble**, **time trade-off**, **visual analogue scale** — or, more commonly, from population value sets applied to multi-attribute instruments like the **EQ-5D** (mobility, self-care, usual activities, pain/discomfort, anxiety/depression). The EQ-5D is the dominant utility instrument in HTA because it has value sets for dozens of countries, enabling cross-national comparisons. Alternative instruments — **SF-6D**, **HUI2/HUI3** (used for children), **AQoL** — exist and produce systematically different utilities, which is why instrument choice is a methodological decision with real consequences.

The DALY (disability-adjusted life year) inverts the logic: it measures *loss* — years of life lost to premature mortality plus years lived with disability weighted by severity — and is used primarily in burden-of-disease work (Global Burden of Disease) and global-health priority setting rather than in intervention-level HTA.

The methodological problems with QALYs are substantial and must be stated plainly:

- **Whose preferences?** Utilities are typically measured in the general population, not among patients experiencing the condition. Patients often value their own health states differently — they may adapt to disability and rate it higher than healthy respondents do. The QALY thus encodes a particular, contestable set of preferences.
- **The disability critique** — the "disability paradox": people with disabilities often report quality of life comparable to or better than the general population would predict. A QALY framework built on general-population utilities systematically devalues interventions for disabled people, because it treats their health states as inherently lower-value. This is not merely a measurement issue; it is an equity issue with distributional consequences.
- **The aggregation problem** — QALYs assume a year of health is interchangeable across people. A QALY gained by a person with a mild condition counts the same as one gained by a person with a severe disability, even though the marginal value of health may differ.
- **Scale compression** — most health states cluster between utilities of 0.7 and 1.0, compressing the differences that matter clinically. Small measurement errors in utilities produce large swings in cost-effectiveness ratios.
- **Condition-specific measures** — disease-specific quality-of-life instruments (e.g., disease activity scores) are more sensitive but are not utilities and cannot be directly converted to QALYs without mapping studies, which introduces additional uncertainty.
- **Children and the QALY** — valuing health states in children is methodologically fraught: children cannot reliably express preferences, proxy respondents (parents) have their own biases, and instruments designed for adults do not fit. Pediatric economic evaluation remains an active methods problem.

These problems do not invalidate economic evaluation — they qualify it. The mature position is that QALYs are a *convention*, useful because they are transparent, comparable, and quantifiable, not because they are the uniquely correct measure of health value. Alternatives — multi-criteria decision analysis, cost-consequence analysis with explicit disaggregation, equity-weighted QALYs — are active research areas but have not displaced the QALY as the HTA lingua franca.

### 23.5 Discounting and time preference

Costs and benefits in economic evaluation accrue over time — a cancer drug costs money now and produces survival benefits over decades. Comparing them requires **discounting**: future costs and benefits are weighted down to present value using a **discount rate**.

The theoretical justification is **time preference**: people prefer benefits now over identical benefits later, and costs later over costs now. The discount rate therefore has two components: the **pure time-preference rate** (impatience) and the **opportunity-cost rate** (what the resources could earn if invested elsewhere). Empirical estimates of the appropriate rate vary widely; HTA bodies use reference values — NICE historically used 3.5% for both costs and benefits, with sensitivity analyses at higher rates; the US Panel on Cost-Effectiveness in Health and Medicine recommended 3% for costs and benefits with 5% sensitivity analyses.

The methodological subtlety: **discounting costs and benefits at the same rate** is appropriate when both accrue to the same agent; **differential discounting** (costs at a higher rate than benefits) was once used to account for the growth of real incomes making future health "cheaper" in relative terms, but it was abandoned because it systematically biases toward interventions with delayed benefits. **Hyperbolic discounting** — declining discount rates over long horizons — has been proposed for very long-term models but is not standard in HTA. **Declining discount rates** (e.g., 3.5% for years 0–30, then lower rates thereafter) are used in some jurisdictions for very long horizons, reflecting uncertainty about the appropriate long-run rate.

For very long horizons (chronic disease, prevention), the choice of discount rate materially changes the result: an intervention with upfront costs and delayed benefits looks worse at 5% than at 1.5%. Reporting the result across a range of discount rates is a methodological requirement, not a nicety.

### 23.6 Decision-analytic modeling

Economic evaluation in medicine is rarely a single calculation; it is a **model** — a mathematical representation of the disease, the intervention, and the costs and outcomes over time. The model's structure determines what questions it can answer.

**Decision trees** model mutually exclusive pathways with probabilities at each branch. They are intuitive and transparent but explode combinatorially when multiple events recur over time — a patient who can relapse, recover, die, or develop a complication generates thousands of branches. Decision trees are best for **acute, one-time decisions** (e.g., whether to screen once, whether to operate).

**Markov models** discretize time into cycles (months, years) and model patients as occupying one of several health states — e.g., "disease-free," "progression-free," "relapsed," "dead." Each cycle, patients transition between states with probabilities that may depend on time in state, treatment, and covariates. Costs and quality-of-life weights accrue per state per cycle. Markov models handle recurrent events gracefully and are the workhorse of HTA models. Their limitations: **memorylessness** (the Markov property — transition probabilities depend only on current state, not history) forces state definitions that encode history implicitly (e.g., "relapsed within 6 months" vs. "relapsed more than 6 months ago" as separate states); **time-homogeneity** assumptions can be violated; and cycle length introduces approximation error.

**Microsimulation** models individuals rather than cohorts: each simulated patient has a set of characteristics and a trajectory through health states drawn from distributions. It handles heterogeneity, individual-level covariates, and complex event histories naturally, at the cost of computational complexity and a larger number of assumptions. Microsimulation is increasingly dominant for chronic diseases where individual characteristics matter.

**Discrete-event simulation** models the system — clinics, beds, staff — rather than patients, capturing queuing, capacity constraints, and resource flows. It answers questions about system-level cost-effectiveness that patient-level models cannot.

Every model makes **structural assumptions** — the states, transitions, and time horizon — and **parameter assumptions** — the probabilities, costs, and utilities. Both must be reported transparently and tested in sensitivity analysis. The **CHEERS** reporting guideline (Consolidated Health Economic Evaluation Reporting Standards) specifies what must be reported; **EQUATOR** hosts it alongside clinical reporting guidelines.

**Model validation** is a distinct methodological step with its own standards. A model should be validated on: **face validity** (does the structure make clinical sense to experts?), **internal validity** (does it reproduce the input data and the trial results it is based on?), **cross-validation** (does it predict outcomes in a dataset not used to build it?), and **predictive validity** (does it predict future real-world outcomes?). Models that have never been validated against independent data — the majority — should be treated as exploratory, not definitive.

To make the abstraction concrete, consider the canonical **cardiovascular risk model** used in countless statin evaluations: a Markov model with states "no CVD," "non-fatal MI," "non-fatal stroke," "post-event," and "dead." Annual cycles track transitions driven by age, sex, blood pressure, cholesterol, smoking, and diabetes. Statins enter by reducing the probability of first events; their cost is the drug price plus monitoring; their benefit is avoided events, each carrying its own cost and utility weight. The structure is simple enough to audit — which is precisely why Markov models remain dominant despite their memorylessness: the assumptions are visible, and each can be contested individually in sensitivity analysis.

### 23.7 The incremental ratio and the threshold problem

The primary output of economic evaluation is the **incremental cost-effectiveness ratio (ICER)**:

$$ICER = \frac{Cost_{new} - Cost_{standard}}{Effect_{new} - Effect_{standard}}$$

expressed in currency per unit of effect (per QALY, per life-year, per case prevented). A positive ICER means the new intervention costs more and produces more effect; the question is whether the additional effect justifies the additional cost.

The **cost-effectiveness threshold** is the maximum ICER a decision-maker is willing to accept — the shadow price of a QALY. Thresholds are contested: they can be derived from the **supply side** (the marginal productivity of the health system — what the last dollar spent actually buys in QALYs) or the **demand side** (what the population is willing to pay, revealed by insurance choices or stated-preference studies). Empirical estimates vary enormously: analyses of the UK NHS suggest thresholds around £12,000–£30,000 per QALY; US analyses suggest $50,000–$200,000 per QALY or higher; there is no universal "right" threshold, and the choice is ultimately a social value judgment.

The **incremental net monetary benefit (INMB)** formulation avoids some of the threshold's problems:

$$INMB = \lambda \cdot \Delta E - \Delta C$$

where λ is the threshold (willingness-to-pay per QALY). A positive INMB means the intervention is cost-effective at threshold λ. INMB is statistically better-behaved than the ICER — it is linear in both costs and effects and does not blow up when effects are near zero — and it supports **probabilistic sensitivity analysis** cleanly. The **cost-effectiveness acceptability curve (CEAC)** plots the probability that the intervention is cost-effective across a range of thresholds, showing how the decision changes with the threshold value. The **cost-effectiveness plane** — plotting Δcosts against Δeffects with the threshold line — visualizes the four quadrants: dominant (cheaper, more effective), dominated (more expensive, less effective), and the two trade-off quadrants where the ICER matters.

**Dominance** simplifies interpretation: an intervention that is both cheaper and more effective than the comparator is unambiguously preferred; one that is both more expensive and less effective is unambiguously rejected. Many real comparisons fall in the "south-east" quadrant (more cost, more effect), where the ICER and threshold are needed. **Extended dominance** occurs when a mixture of two other interventions dominates an intermediate one — the intermediate should be excluded from the efficient frontier.

### 23.8 Sensitivity analysis and value of information

Because every parameter in an economic model is uncertain, a point estimate of the ICER is almost meaningless without an assessment of how robust it is to that uncertainty. Three levels of analysis are standard:

- **Deterministic (one-way) sensitivity analysis** — varying one parameter at a time across a plausible range and observing the effect on the ICER. Produces a **tornado diagram** ranking parameters by their influence. It misses interactions between parameters.
- **Scenario analysis** — varying a set of related parameters together (e.g., all costs ±20%, all utilities ±0.1) to test structural assumptions.
- **Probabilistic sensitivity analysis (PSA)** — assigning probability distributions to all parameters (e.g., gamma for costs, beta for probabilities, lognormal for ratios) and Monte-Carlo sampling thousands of iterations to produce a distribution of ICERs, the CEAC, and the expected value of the decision. PSA is now the standard for HTA submissions.

**Value of information (VOI) analysis** goes further: it asks whether the *uncertainty itself* is worth resolving. The **expected value of perfect information (EVPI)** is the expected gain in net benefit if all uncertainty were resolved — it measures the maximum worth of further research. The **expected value of sample information (EVSI)** is the expected gain from a study of a given size — it informs whether a trial is worth doing and how large it should be. **Expected value of partial perfect information (EVPPI)** identifies which parameters contribute most to decision uncertainty, prioritizing research. VOI connects economic evaluation to research prioritization (Section 19.6.2) with a formal quantitative framework — it is the methodological link between "is this worth researching?" and "is this worth adopting?"

The mechanics deserve emphasis because they invert the usual logic of evidence appraisal. Standard appraisal asks "how certain is this estimate?" VOI asks "how much would certainty be worth?" A parameter can be highly uncertain but irrelevant — if resolving it would not change the adoption decision, further research on it is waste. Conversely, a parameter can be moderately uncertain but decision-critical: if the ICER straddles the threshold and this parameter determines which side it falls on, resolving it has high value. This is why EVPI analyses routinely show that the most valuable research is not on the most uncertain parameters but on the parameters where uncertainty intersects with decision relevance — often long-term outcomes, adherence, or real-world effectiveness rather than the short-term efficacy endpoints that trials prioritize.

### 23.9 Budget impact analysis and affordability

Cost-effectiveness and affordability are different questions. An intervention can be cost-effective (positive INMB at the threshold) yet unaffordable — its total budget impact exceeds what the system can pay. **Budget impact analysis (BIA)** estimates the financial consequences of adopting an intervention over a 3–5 year horizon: the number of eligible patients, the uptake rate, the cost per patient, and the offsetting savings. BIA typically takes the payer perspective and does not discount (or discounts minimally) because it projects actual cash flows.

HTA bodies increasingly require both: the cost-effectiveness analysis establishes *value*, the budget impact analysis establishes *affordability*. An intervention can be recommended for cost-effectiveness but staged for rollout, restricted to subgroups, or subject to price negotiation — the UK Cancer Drugs Fund and managed-entry agreements are mechanisms for managing exactly this gap between value and affordability.

### 23.10 HTA in practice: NICE, ICER, PBAC, and the reference case

Health-technology assessment is the institutionalization of economic evaluation. Major bodies:

- **NICE (UK)** — the National Institute for Health and Care Excellence produces technology appraisals using a reference case: healthcare-plus perspective, EQ-5D-3L/5L utilities, 3.5% discounting, and a threshold historically £20,000–£30,000 per QALY with flexibility above £30,000 for "end-of-life" or highly specialized conditions. NICE appraisals are among the most methodologically rigorous and most influential in the world. The process has stages: scoping (defining the question), evidence submission (manufacturer and academic), appraisal committee deliberation, and guidance publication. **Managed access agreements** — confidential price discounts, outcomes-based reimbursement — are used when evidence is uncertain at launch.
- **ICER (US)** — the Institute for Clinical and Economic Review produces independent assessments for US payers, with thresholds around $50,000–$150,000 per QALY and "value-based price benchmarks" that inform drug pricing negotiations.
- **PBAC (Australia)** — the Pharmaceutical Benefits Advisory Committee uses a similar reference-case approach with its own instrument preferences.
- **CADTH (Canada)** — the Canadian Agency for Drugs and Technologies in Health produces common drug reviews and health-technology assessments for provincial payers.
- **IQWiG (Germany)** — the Institute for Quality and Efficiency in Health Care historically used efficiency-frontier analysis rather than a single threshold, reflecting the German system's different decision logic.
- **HAS (France)** — the Haute Autorité de Santé uses a multi-criteria approach (SMR/ASMR ratings) that does not reduce to a single ICER, reflecting a different decision culture.

The **reference case** is the methodological heart of HTA: a pre-specified set of methods — perspective, instrument, discount rate, time horizon, modeling approach — that ensures comparability across appraisals. Deviations are allowed but must be justified. The reference case is what makes HTA a *methodology* rather than an ad hoc judgment: it standardizes the questions so that the answers are comparable.

### 23.11 Economic evaluation alongside clinical trials

Economic evaluation is most often conducted alongside clinical trials — a **within-trial economic evaluation** collects resource-use and quality-of-life data prospectively alongside clinical outcomes. This is methodologically advantageous: the randomized design controls confounding for costs and utilities as well as clinical outcomes, and the data are collected at the same time points. The **CHEERS** checklist specifies reporting requirements.

Challenges: resource-use data collection is burdensome and often incomplete; utilities measured alongside trials may differ from those measured in routine practice (trial participants may report better quality of life than real-world patients); and within-trial analyses are limited to the trial's time horizon, requiring extrapolation models for long-term cost-effectiveness. Extrapolation — projecting costs and outcomes beyond the trial period using Markov or survival models — is where much of the uncertainty in economic evaluation resides. The **ISPOR-SMDM Modeling Good Research Practices** task-force reports provide detailed guidance on model structure, parameter estimation, and validation.

### 23.12 Pharmacoeconomics and drug regulation

The pharmaceutical industry conducts its own economic evaluations — **pharmacoeconomics** — primarily to support pricing and reimbursement negotiations rather than regulatory approval. In the US, the FDA does not require cost-effectiveness data for approval (it evaluates safety and efficacy); the CMS does not use formal CEA for Medicare coverage decisions, though it has moved toward value-based frameworks. In Europe, EMA similarly evaluates benefit-risk, while national HTA bodies (NICE, HAS, IQWiG, G-BA) determine reimbursement using economic evaluation. Germany's **AMNOG** law requires early benefit assessment by IQWiG at launch, with pricing negotiations following. The result is a two-gate system: regulatory approval establishes *that a drug works*; HTA establishes *whether it is worth paying for*.

### 23.13 The hard cases: rare diseases and advanced therapies

Economic evaluation faces its hardest methodological problems at the extremes. **Rare diseases** have small populations, uncertain long-term outcomes, and interventions with very high prices — the cost-effectiveness ratio becomes extremely sensitive to small changes in modeled survival. **Advanced therapies** — CAR-T cell therapies, gene therapies, RNA therapeutics — are one-time or short-course treatments costing hundreds of thousands to millions of dollars, with benefits that may last a lifetime or fail early. The modeling challenge is extrapolating long-term survival from short follow-up; the ethical challenge is that denying access to a potentially curative therapy because of a modeled ICER is a different decision than denying a marginally better chronic-disease drug. **Managed entry agreements**, outcomes-based reimbursement, and annuity models are institutional responses to this uncertainty.

### 23.14 Reporting, appraisal, and methods research

The **CHEERS 2022** checklist specifies the minimum reporting standards for economic evaluations: the study question, perspective, time horizon, discounting, model type, data sources, results, sensitivity analysis, and limitations. The **Drummond checklist** and **ISPOR's good practices** provide appraisal frameworks. Methods research in health economics is active: how to estimate cost-effectiveness thresholds empirically, how to handle equity weights, how to value informal care, how to model when data are sparse, and how to communicate uncertainty to decision-makers who need actionable answers. The field's maturity is measured by whether its methods are transparent, its assumptions are testable, and its conclusions are appropriately provisional.

### 23.15 A worked example: screening for a chronic disease

Consider a hypothetical evaluation of a national screening program for a slowly progressive chronic disease — the kind of question HTA bodies face routinely. The evaluation proceeds in stages that mirror the chapter's structure.

**Question and comparator.** Should adults aged 50–70 be screened every five years with a biomarker test, compared with no screening? The comparator is current practice (opportunistic diagnosis at symptom onset), not "no care" — a common error is comparing screening to nothing rather than to the realistic alternative.

**Outcomes.** The clinical outcome is life-years and QALYs gained through earlier detection and treatment. The utility weights come from a mapping study: patients in the early-detected state are assigned a utility derived from a disease-specific quality-of-life instrument mapped to EQ-5D values; patients in advanced disease get a lower weight. The QALY gain is the integral of the survival curve difference weighted by state utilities over a lifetime horizon.

**Costs.** Direct costs include the screening test, confirmatory diagnostics, treatment of screen-detected cases, and treatment of clinically detected cases (which continue in both arms). Indirect costs include productivity losses from treatment side effects and, under a societal perspective, caregiver time. Future medical costs of extended survival are included under some frameworks and excluded under others — the choice is stated explicitly and tested in sensitivity analysis.

**Model.** A Markov model with states "no disease," "early detected," "advanced disease," and "dead" runs annual cycles over a lifetime horizon. Transition probabilities come from natural-history studies for the unscreened arm and from screening-trial data for the screened arm; treatment effect modifies progression rates. Costs and utilities accrue per state per cycle; everything is discounted at the reference rate.

**Result.** The analysis yields an ICER — say, $35,000 per QALY — with a CEAC showing the probability of cost-effectiveness rising from ~40% at $20,000/QALY to ~80% at $50,000/QALY. The EVPI identifies that the largest uncertainty is the long-term treatment benefit in screen-detected cases — the parameter most worth resolving through longer follow-up. The budget impact analysis shows the program adds $120 million in year one but generates offsetting savings by year five as advanced cases decline. The appraisal committee sees a value-for-money case that is positive but not overwhelming, with affordability concerns that may justify staged rollout or targeted screening of higher-risk subgroups — which the model can evaluate by re-running with subgroup-specific transition probabilities.

This example illustrates the discipline: every number traces to a source, every assumption is stated, the result is conditional on the threshold and the model structure, and the uncertainty is quantified rather than hidden.

### 23.16 Economic evaluation in low- and middle-income settings

The methods described above were developed largely in high-income health systems with established HTA institutions, reliable cost data, and functioning insurance or taxation systems to fund the recommended interventions. Applying them in low- and middle-income countries (LMICs) introduces systematic challenges.

**Data scarcity.** Unit costs, disease epidemiology, and treatment effectiveness are often poorly measured. Costing must frequently rely on facility surveys, willingness-to-pay studies, or regional benchmarks rather than administrative data. Epidemiological inputs may come from modeling (e.g., Global Burden of Disease estimates) rather than local surveillance.

**Perspective and affordability.** In settings where most healthcare is paid out-of-pocket, the patient perspective dominates: an intervention can be cost-effective to the health system but catastrophic to households. **Catastrophic health expenditure** and **impoverishment** are outcome dimensions that QALYs alone do not capture; distributional cost-effectiveness analysis — weighting health gains by socioeconomic status — has been proposed as a correction.

**Thresholds.** There is no agreed cost-effectiveness threshold for most LMICs. Using high-income thresholds would justify almost nothing; using zero would justify only cost-saving interventions. Some analysts use thresholds derived from GDP per capita (e.g., 1–3× GDP per capita per DALY averted, following WHO-CHOICE conventions), but the empirical basis is weak.

**Priority setting.** Where HTA institutions do not exist, economic evaluation competes with other allocation methods — burden-of-disease ranking, cost-effectiveness league tables, multi-criteria decision analysis, and political negotiation. The methodological challenge is the same as in high-income settings — explicit, transparent, reproducible reasoning about trade-offs — but the institutional infrastructure is thinner and the data are worse.

### 23.17 The future of health-economics methods

Several methodological frontiers are active. **Real-world data** — claims, EHR, and registry data — increasingly supply the long-term outcomes and costs that trials cannot, reducing reliance on extrapolation. **Machine learning** is being applied to cost prediction, utility mapping, and model calibration, though with the same overfitting risks as in clinical prediction. **Dynamic pricing and subscription models** for high-cost therapies challenge the one-time-purchase assumptions underlying most economic evaluations. **Equity-weighted cost-effectiveness** — adjusting QALYs for socioeconomic deprivation — is an active research area addressing the distributional critique. **Multi-criteria decision analysis** offers structured alternatives to the single ICER for contexts where QALYs are contested. And **AI-assisted HTA** — automated evidence synthesis, model building, and report drafting — is emerging, with the same methodological questions about validity, bias, and accountability that AI raises everywhere else in this domain.

### 23.18 The critiques: what economic evaluation cannot settle

Economic evaluation answers a specific question — is this worth its cost relative to alternatives — and it is methodologically honest about its limits. It cannot answer whether the threshold itself is just; it cannot capture distributional concerns (a QALY-maximizing allocation may systematically disadvantage the sickest, who have the lowest baseline utility); it cannot value non-health outcomes (equity, dignity, autonomy) that fall outside the QALY; and it embeds the preferences of whoever set the utilities and the threshold. The **extra-welfarist** critique argues that health is not a commodity to be maximized like any other good and that decision frameworks should consider a broader set of values than cost per QALY.

These critiques are not arguments against economic evaluation; they are arguments for using it as *one input* among several — alongside clinical effectiveness, equity considerations, patient preferences, and implementation feasibility — rather than as a mechanical decision rule. The mature methodological stance is the same as for every tool in this domain: economic evaluation is a disciplined technology for answering a bounded question, and its results are provisional, contestable, and one input to a broader decision.

---

*Part 006 continues the deepening: qualitative and mixed-methods research — the epistemological foundations, core qualitative designs, thematic analysis, quality appraisal, realist evaluation and synthesis, mixed-methods integration, and the incorporation of qualitative evidence into GRADE.*
