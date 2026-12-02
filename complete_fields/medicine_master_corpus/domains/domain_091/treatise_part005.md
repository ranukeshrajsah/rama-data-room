---
title: "DOMAIN 91 — HEALTH ECONOMICS AND HEALTHCARE FINANCING"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_091/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "XIX — Medical Systems, Policy and Professional Practice"
domain: 91 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 005"
blueprint_reference: "`blueprint/department_19_systems.md`"
---
# DOMAIN 91 — HEALTH ECONOMICS AND HEALTHCARE FINANCING

## Treatise on the Economic Analysis of Health, Healthcare and Health Systems

**Department:** XIX — Medical Systems, Policy and Professional Practice
**Domain:** 91 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 005
**Blueprint reference:** `blueprint/department_19_systems.md`

---





## TREATISE — PART 005: QUANTITATIVE METHODS IN HEALTH ECONOMICS — WORKED EXAMPLES IN COST-EFFECTIVENESS, DECOMPOSITION OF COST GROWTH, AND CROSS-COUNTRY EVIDENCE

Parts 001–002 laid out the chapters of this treatise at survey depth. Part 003 supplied the causal evidence base. Part 004 supplied the historical episodes. This installment turns to the quantitative machinery itself: the arithmetic of cost-effectiveness with worked examples, the decomposition methods used to explain why health spending grows, and the cross-country regression evidence that underpins much of the policy literature. The aim is not to replace Chapters 7–8 — which described what economic evaluation is and how it is conducted — but to make the calculations concrete enough that a reader can reproduce them, audit them, and recognize where the published analyses go wrong.

Three disciplines recur throughout. The first is **precision about what is being estimated**: an ICER is not a fact about the world but a ratio of two modeled quantities, each with a distribution; treating it as a point estimate is the most common error in applied health economics. The second is **identification discipline**: cost-growth decompositions and cross-country regressions identify partial correlations at best, and the interpretive temptation to read causal structure into them must be resisted. The third is **compositional honesty**: health spending aggregates hide enormous heterogeneity — by service type, payer, income group, and clinical condition — and analyses that do not decompose the aggregate before explaining it will usually explain the wrong thing.

The examples throughout are deliberately stylized where necessary — real published appraisals involve patient-level data and confidential pricing — but the arithmetic is genuine, the methods are those actually used by NICE, the Institute for Clinical and Economic Review (ICER), and the academic literature, and the pitfalls illustrated are the ones that appear in real submissions.

---

## 34. THE ARITHMETIC OF COST-EFFECTIVENESS: FROM DECISION TREE TO ICER

### 34.1 What the ICER actually is

The incremental cost-effectiveness ratio is

$$ICER = \frac{C_{new} - C_{std}}{E_{new} - E_{std}}$$

where $C$ is total discounted cost and $E$ is total discounted effect, typically measured in quality-adjusted life years (QALYs). Everything else in economic evaluation — the model structure, the parameter estimates, the discount rates, the sensitivity analysis — exists to estimate the numerator and denominator of this ratio. It is worth pausing on what this means epistemically. The ICER is a property of a **model of the world**, not of the world. Two analysts evaluating the same drug with different assumptions about treatment duration, adherence decay, or comparator selection can obtain ICERs differing by an order of magnitude. The ratio is therefore best understood as a disciplined way of organizing uncertainty, not as a measurement in the sense a blood pressure reading is a measurement.

The decision rule that follows depends on the payer's willingness-to-pay threshold $\lambda$: adopt the intervention if and only if $ICER < \lambda$, or equivalently if the net monetary benefit $NMB = \lambda(E_{new} - E_{std}) - (C_{new} - C_{std})$ is positive. Net benefit formulation is almost always preferable in computation because it handles multiple comparators, dominance, and uncertainty more gracefully than ratio comparisons — a point that became standard practice after the methods literature of the 1990s and 2000s (see Chapter 8 for the formal treatment).

### 34.2 A worked decision-tree example

Consider a stylized but realistic evaluation of a new oral therapy for a chronic condition, evaluated over five years from a health-system payer perspective.

**Setup.** Standard care costs $\$4,000$ per year and yields a quality-of-life weight of $0.80$ (utility) with an annual mortality rate of $4\%$. The new therapy costs $\$9,000$ per year, improves utility to $0.85$, and reduces annual mortality to $3\%$. Both arms accrue costs for five years; patients who die accrue costs only until death. Discount at 3.5% per year (the NICE reference case).

**Effortless arithmetic, careful bookkeeping.** Computing exact expected costs and QALYs requires the full state-transition calculation — each year, survivors accrue utility and cost; deaths truncate both. For transparency, approximate each arm as: five years of annual cost and utility for survivors, with expected survival computed from the mortality rates. Under standard care, survival probabilities are $0.96^t$ for $t=1..5$; under the new therapy, $0.97^t$.

The discounted sums (at 3.5%, discount factors approximately 0.966, 0.934, 0.902, 0.871, 0.842):

- Standard care discounted survival-years: roughly $0.966 + 0.934(0.96) + 0.902(0.96^2) + 0.871(0.96^3) + 0.842(0.96^4) \approx 4.40$ person-years alive.
- New therapy discounted survival-years: approximately $4.49$ person-years.
- QALYs: multiply by utilities — standard care $\approx 3.52$, new therapy $\approx 3.82$ (also accounting for the 0.05 utility gain during each year alive). Incremental QALYs $\approx 0.30$.
- Costs: standard care $\approx \$4,000 \times 4.40 \approx \$17,600$ plus end-of-life care adjustments; new therapy $\approx \$9,000 \times 4.49 \approx \$40,400$ minus downstream savings from fewer deaths... but deaths are reduced, so end-of-life costs actually *rise* in the new arm. A careful model would include terminal care costs explicitly — an example of how "obvious" cost offsets must be modeled rather than assumed. Incremental cost $\approx \$22,000$–$25,000$ depending on assumptions.

**Result.** $ICER \approx \frac{\$23,000}{0.30} \approx \$77,000$ per QALY. Against a $\$20,000$–$\$30,000$ threshold (NICE's conventional range), the therapy fails; against the $\$50,000$–$\$100,000$ thresholds used by some US payers and by WHO-based analyses in upper-middle-income countries, it passes. **The same evidence produces opposite decisions at different thresholds** — which is precisely why the threshold question, not the ICER, is the contested parameter in health economics (see the unresolved question carried in PROGRESS.md).

Two features of this example deserve emphasis. First, the result is **dominated by the assumptions about survival gains and utility**: if the mortality reduction is smaller, or if quality-of-life weights are lower, the ICER rises steeply. Second, the treatment produces *both* more life-years and better quality in survivors — a "dominant on effectiveness" scenario on the QALY metric — so the ICER is driven almost entirely by the cost difference. When an intervention extends life *and* improves quality, the cost-effectiveness question reduces to whether the payer will pay the premium for the benefit bundle.

### 34.3 Dominance, extended dominance, and the cost-effectiveness frontier

With more than two interventions, ordering matters. If intervention B costs more than A and produces fewer QALYs, B is **dominated** and should never be adopted regardless of threshold. If C costs more than B and produces fewer QALYs *per dollar*, then B is **extended-dominated**: a mixture of A and C (treating a fraction of patients with each) achieves the same average cost and effect more efficiently. Extended dominance is not a theoretical curiosity — it arises routinely in oncology appraisals with sequential lines of therapy, and failing to remove dominated options leads to nonsensical ICER orderings.

The cost-effectiveness frontier — the piecewise-linear hull of non-dominated options in cost-effectiveness space — is the object that threshold comparisons actually operate on. Payers do not choose "the cost-effective drug"; they choose a point on the frontier given their budget and threshold. This reframing matters for Chapter 9's resource-allocation analysis: the frontier is the menu, and priority setting is movement along it.

### 34.4 Discounting: the parameter that dominates long-horizon models

Chapter 5 introduced discounting; its quantitative importance deserves emphasis. In models with long time horizons — cancer therapies, preventive interventions, pediatric vaccines — the discount rate is often the single most influential parameter. A therapy costing $\$100,000$ today that yields QALYs spread over 40 years has an ICER that varies enormously with the discount rate: at 0%, distant QALYs count almost fully; at 5%, they are heavily attenuated. NICE uses 3.5% for costs and outcomes; some argue for differential rates (higher for costs reflecting opportunity cost of capital, lower for health reflecting the value of a statistical life-year growing over time); others argue for 0% on equity grounds. The empirical literature on the appropriate social discount rate for health — drawing on revealed preference from highway safety valuations, environmental economics, and observed willingness-to-pay — suggests values ranging from near-zero to 5%+ depending on assumptions about growth in the value of health. The choice is normative as much as positive, and sensitivity analyses that report only the reference-case result conceal the dependence.

### 34.5 Probabilistic sensitivity analysis and the acceptability curve

Modern appraisals propagate parameter uncertainty through the model via Monte Carlo simulation: each input parameter is assigned a distribution (usually informed by trial data confidence intervals), thousands of model runs sample from these distributions, and the resulting cloud of ICERs is summarized. The **cost-effectiveness acceptability curve (CEAC)** plots the probability that each intervention is cost-effective at each threshold. A drug with a "central" ICER of $\$40,000$ might have a 60% probability of being cost-effective at $\$30,000$ and 90% at $\$50,000$ — the CEAC communicates this gradation that a single ICER cannot.

The interpretive discipline required: the CEAC probability is **not** the probability that the drug works, or that the ICER is "really" below threshold in some Platonic sense. It is the probability, given the modeled uncertainty, that adopting the drug maximizes expected net benefit at that threshold — conditional on the model structure being correct. Model-structure uncertainty (wrong states, wrong transitions, wrong comparators) is not captured by PSA and remains the deepest source of fragility in published appraisals.

### 34.6 Deterministic sensitivity analysis and scenario testing

Before PSA became standard (NICE required it from the mid-2000s), analysts conducted **deterministic sensitivity analysis**: vary one parameter at a time across a plausible range and report the resulting ICER. Tornado diagrams rank parameters by their influence on the result. The method is crude — it ignores parameter correlations and joint uncertainty — but its transparency has virtues PSA lacks: a reviewer can see exactly which assumption moves the result and by how much.

A worked example from our Chapter 34.2 therapy: the ICER of ~$\$77,000$/QALY depends on the mortality reduction (4%→3%). If the true effect is 4%→3.5% (half the modeled benefit), incremental QALYs fall to perhaps 0.15 and the ICER doubles to ~$\$150,000$/QALY. If the drug price were $\$5,000$/year instead of $\$9,000$ (a confidential discount of ~45%), the ICER falls to ~$\$35,000$ — inside NICE's range. Deterministic analysis makes visible what PSA hides in distributions: **the decision often hinges on one or two parameters whose true values are genuinely uncertain**, and the "correct" response is not more modeling but better evidence on those parameters — which is exactly what VOI analysis (Section 39) formalizes.

Scenario analysis extends this further: what if adherence is 60% rather than 80%? What if the comparator changes to a newer standard? What if the time horizon is 10 years rather than lifetime? Each scenario tests structural robustness. The discipline is to report scenarios that could plausibly change the decision — not just the favorable ones — and to be explicit about which scenario is the reference case and why.

### 34.7 Common errors in applied cost-effectiveness

The methods literature and HTA review reports document recurring errors that practitioners should recognize:

- **Double-counting costs or effects.** Including a drug's cost in the intervention arm and again as an offset; counting averted hospitalizations as cost savings without removing the corresponding QALY gains.
- **Inappropriate comparator selection.** Comparing against placebo or an obsolete standard rather than current best practice inflates the intervention's apparent value. NICE's reference case requires the comparator to be the most plausible NHS alternative — a rule designed precisely to prevent this inflation.
- **Unequal time horizons or discounting.** Giving the intervention a longer horizon than the comparator, or discounting costs but not effects (or vice versa).
- **Ignoring non-adherence and treatment switching.** Real-world uptake is partial and patients switch therapies; models assuming perfect adherence overstate effectiveness.
- **Treating the ICER as a measurement.** Reporting a point estimate without uncertainty, or interpreting the ICER as if it were a market price rather than a modeled ratio.
- **Omitting the payer perspective.** Including patient-borne costs (copays, travel) in a health-system perspective analysis, or excluding them in a societal perspective — each is valid in its own frame but not interchangeable.

These errors are not rare. Systematic reviews of NICE appraisals and of published CEAs consistently find that a substantial minority contain methodological problems serious enough to affect the decision. The lesson for consumers of economic evaluation: **the ICER is only as reliable as the model that produced it, and model quality varies enormously across submissions.**

### 34.8 Budget impact analysis: the complement to cost-effectiveness

Cost-effectiveness answers "is this worth it per unit of health gained?" Budget impact analysis (BIA) answers the different question "can the payer afford it?" — what will adoption do to total expenditure over a defined time horizon (usually 3–5 years) for a defined population? BIA is not a welfare calculation: it does not ask whether the health gains justify the cost, only whether the budget can absorb the cost. A drug can be highly cost-effective and still blow the budget if the eligible population is large and the per-patient cost high — the classic "cost-effective but unaffordable" problem that haunts treatments for widespread conditions.

The arithmetic is straightforward but the assumptions are consequential. BIA requires: epidemiological estimates of the eligible population; market-share projections for uptake (who will actually receive it, given formulary placement, physician awareness, patient eligibility); unit costs; and offsetting savings from reduced downstream utilization. Each assumption carries uncertainty, and BIA results are typically reported as scenarios (adoption at 25%, 50%, 75% of eligible patients) rather than point forecasts.

The policy significance is that BIA is the analysis payers actually use to make coverage decisions in budget-constrained systems. NICE requires BIA alongside CEA; US payers commission BIA implicitly through formulary modeling; and the "unaffordable miracle drug" problem — therapies costing $\$2 million per course (gene therapies) or hundreds of thousands annually (specialty drugs) — is fundamentally a BIA problem even when the CEA is favorable. Chapter 13's pharmaceutical economics and Part 006's discussion of managed entry agreements both engage this tension: cost-effectiveness justifies adoption in principle; budget impact determines whether and how adoption can be implemented in practice.

---

## 35. A WORKED APPRAISAL: CHRONIC THERAPY OVER A LIFETIME HORIZON

### 35.1 Model structure

To make the machinery concrete, consider a fuller example: a disease-modifying therapy for a progressive chronic condition (an analog of the hepatitis C or rheumatoid arthritis appraisals that populate NICE's Technology Appraisal programme). Patients progress through three health states — mild, moderate, severe — with annual transition probabilities that differ by treatment arm. Death is an absorbing state. The model runs from treatment initiation until death or age 100, discounted at 3.5%.

Key parameters (stylized but realistic magnitudes):

| Parameter | Standard care | New therapy |
|---|---|---|
| Annual drug cost | $\$2,000$ (symptomatic) | $\$28,000$ |
| Transition mild→moderate | 12% | 7% |
| Transition moderate→severe | 20% | 14% |
| Severe-state annual cost | $\$18,000$ | $\$18,000$ |
| Utility: mild / moderate / severe | 0.85 / 0.65 / 0.40 | same |
| Mortality multiplier in severe | 3× baseline | 2× baseline |

The model is a cohort Markov trace: in each cycle, the cohort is distributed across states; transitions redistribute it; each state contributes cost = (probability in state) × (state cost) and QALY = (probability in state) × (state utility); everything discounted.

### 35.2 The calculation, in outline

Because transition probabilities compound over cycles, the trace must be computed cycle by cycle — this is why analysts use software (TreeAge, Excel, R) rather than hand arithmetic. The qualitative results, however, follow the structure:

- The new therapy slows progression: fewer patients reach the severe state, where costs are highest ($\$18,000$/yr) and utility lowest (0.40).
- But the drug itself costs $\$26,000$ more per year than standard care. Over a lifetime horizon of, say, 15–20 discounted years, drug costs alone run $\$400,000$–$\$500,000$ per patient.
- Offset: delayed entry into severe state saves perhaps $\$100,000$–$\$150,000$ in downstream medical costs, and mortality reduction adds life-years.
- Net incremental cost plausibly $\$250,000$–$\$350,000$; incremental QALYs plausibly 2–4. ICER lands in the $\$60,000$–$\$150,000$ range — squarely in the contested zone where threshold choice, end-of-life considerations, and severity adjustments determine the decision.

This is the characteristic shape of modern appraisals: chronic disease therapies with large upfront drug costs, offsetting but insufficient downstream savings, and ICERs that straddle willingness-to-pay thresholds. The policy controversy — whether such drugs are "worth it" — is not resolvable by better arithmetic; it is a question about the threshold and about how society values health gains in severe disease.

### 35.3 A cycle-by-cycle trace, in miniature

To make the Markov machinery fully concrete, consider the first three cycles of our example in isolation — a simplified two-state version (responding vs progressing) where the algebra can be checked by hand.

Suppose 1,000 patients start in the mild state. Each cycle: 7% of mild patients progress to moderate (new therapy), 14% of moderate progress to severe; 2% of all non-dead patients die annually. State utilities: 0.85, 0.65, 0.40; severe-state annual cost $\$18,000$, others $\$2,000$+drug cost.

- **Cycle 1:** 1,000 mild; cost = 1,000 × ($\$28,000$ drug + $\$2,000$ care) = $\$30$M undiscounted; QALYs = 1,000 × 0.85 = 850 (before mortality adjustment). After transitions: 930 remain mild, 70 move to moderate; deaths ~20.
- **Cycle 2:** ~930 mild + ~70 moderate. QALYs ≈ 930×0.85 + 70×0.65 = 790 + 45 = 835; cost ≈ (930×$30,000$) + (70×($28,000$+$18,000$)) ≈ $\$27.9$M + $\$3.2$M = $\$31.1$M. Discounted at 3.5%: multiply by 0.966.
- **Cycle 3:** distribution shifts further toward moderate; costs rise as more patients enter the high-cost severe pipeline over time.

Over 15–20 cycles, the trace shows the signature pattern of chronic-disease models: costs front-loaded (everyone pays the drug price from cycle 1), benefits back-loaded (mortality and utility gains compound as the treated cohort avoids progression). The discounted QALY gain of 2–4 accrues slowly; the cost is paid immediately. This temporal asymmetry is why discounting matters so much — and why interventions that delay rather than prevent disease can look cost-ineffective under standard discounting even when they are genuinely valuable.

### 35.3 What NICE does with this number

NICE's actual process (detailed in Part 006) applies its threshold range of $\$20,000$–$\$30,000$ per QALY, with modifiers: an "end-of-life" premium for treatments extending life in terminal illness (effectively raising the threshold to ~$\$50,000$), a "severity" modifier for diseases with very low baseline quality of life, and "innovation" considerations for technologies offering significant advances. The result is that ICERs between ~$\$20,000$ and ~$\$50,000$ enter a negotiated zone where patient access schemes (confidential discounts) and managed entry agreements can bring the effective price within threshold. The appraisal is therefore not a mechanical threshold test but a structured bargaining process — an institutional fact that the bare ICER arithmetic conceals.

### 35.4 What the worked example teaches about method

Stepping back from the arithmetic, the exercise illustrates four methodological lessons that recur throughout applied health economics.

First, **the model is the message**. The ICER of $\$60,000$–$\$150,000$/QALY is not a property of the drug; it is a property of assumptions about transition probabilities, utilities, costs, horizon, and discounting. Change the comparator (a cheaper generic enters), and the ICER rises; extend the horizon (lifetime vs five years), and it falls; adjust utilities (patients adapt to illness — the "disability paradox" documented in the quality-of-life literature), and it shifts again. Analysts who treat the ICER as a measurement of the drug's value confuse the map for the territory.

Second, **perspective determines the answer**. From a health-system perspective, the drug's cost is the drug price minus averted downstream costs. From a societal perspective, add patient-borne costs (copays, travel, caregiving time), productivity effects (the therapy may let patients work longer — a gain the payer does not capture but society does), and informal care effects. Each perspective is valid for its decision; they answer different questions. The NICE reference case specifies the NHS/PSS perspective; the Second Panel on Cost-Effectiveness in Health and Medicine (US) recommends the societal perspective. The same evidence base yields different ICERs under each — not because the evidence differs but because the question does.

Third, **the threshold is a political choice wearing a technical costume**. The $\$20,000$–$\$30,000$/QALY range that NICE conventionally applies is not derived from first principles; it emerged from committee judgment in the 1990s and has been defended variously as reflecting opportunity cost (what else the NHS could buy), revealed preference (what the public says it would pay), and international benchmarking. Different countries apply different thresholds — the Netherlands uses €\$20,000$–$\$80,000$ with condition-specific variation; Canada's CADTH has no fixed threshold but effectively applies similar ranges; the WHO suggests 1–3× GDP per capita per DALY for low- and middle-income countries (roughly $\$1,000$–$\$8,000$ in most LMICs — a dramatically lower bar that reflects lower income and thus lower willingness-to-pay). The threshold embodies a theory of distributive justice — how much health a society should buy and from whom the resources should come — that economic analysis can inform but cannot settle.

Fourth, **uncertainty is not a footnote**. The PSA cloud around our worked ICER — perhaps spanning $\$30,000$ to $\$200,000$/QALY — is not noise to be suppressed in favor of the point estimate; it is the honest representation of what is known. A decision-maker who sees only the central ICER is being misled about the evidence's strength. This is why Part 005's methods chapters insist on reporting distributions, acceptability curves, and scenario analyses alongside point estimates — and why the treatise's epistemic discipline requires stating uncertainty explicitly rather than hiding it in false precision.

---

## 36. DECOMPOSING HEALTH EXPENDITURE GROWTH: PRICE, QUANTITY, AND TECHNOLOGY

### 36.1 Why decomposition matters

Chapter 15 established that health spending growth is the central macro-fiscal fact of modern health systems: US health expenditure rose from ~5% of GDP in 1960 to ~18% today; OECD averages rose from ~4% to ~9%. The policy question is *why* — and the answer determines which levers exist. If growth is driven by prices (provider payment rates), payment reform can help. If by quantities (utilization), demand-side and supply-side controls matter. If by technology (new and more expensive treatments), the driver is innovation itself and the question becomes whether the innovation is worth its cost. Decomposition methods exist precisely to separate these channels.

### 36.2 The basic accounting identity

Health expenditure per capita can be written as

$$E = \sum_i p_i q_i$$

where $p_i$ is the price (reimbursement rate) of service $i$ and $q_i$ is quantity (utilization). Growth in $E$ decomposes into growth in prices, growth in quantities, and an interaction term. In practice, "price" and "quantity" are hard to define for health services: a "hospital day" bundles nursing, capital, pharmaceuticals, and technology; "a visit" bundles different intensities of care. The measurement problem is severe enough that decompositions are sensitive to index construction — a point that has generated substantial methodological literature.

A cleaner approach, used by the Bureau of Economic Analysis for US health spending and by OECD researchers cross-nationally, decomposes growth into contributions from:

1. **Price inflation** in health-sector inputs (wages, supplies, capital) relative to the general economy;
2. **Utilization changes** (admissions per capita, visits per capita, procedures per enrollee);
3. **Intensity changes** (services per episode, technology adoption within episodes);
4. **Demographic shifts** (aging changes the case mix of patients);
5. **Benefit/coverage changes** (insurance expansions mechanically raise measured spending).

### 36.3 What the decompositions find

The literature's consensus, accumulated over four decades of work (Fuchs 1968 onward; Cutler, Chernew and colleagues on "technology as the driver"; the CMS Office of the Actuary's annual decomposition), is that **real price growth — the cost of inputs per unit of output — explains a minority of US health spending growth, while increases in the *intensity and price of new medical technology* explain the majority**. This is the "Baumol plus technology" finding: health-sector wages rise with economy-wide productivity growth even though health-sector productivity grows slowly (Baumol's cost disease), *and* the content of care itself becomes more expensive as new technologies diffuse.

Specific findings worth noting:

- **Aging is a smaller driver than commonly believed.** Decompositions consistently attribute only ~10–20% of US health spending growth over recent decades to demographic aging. The intuition — older people use more care — is correct, but aging's quantitative contribution is modest relative to technology and price. This matters politically: "it's just the baby boomers" is empirically inadequate as an explanation of cost growth, and policies targeting aging alone will not bend the curve.
- **Utilization per capita has been roughly stable or declining** in many service categories for decades. Americans do not, on the whole, go to the doctor or hospital more often than they did in 1980; what changed is what happens when they do — more imaging, more specialist referrals, more procedures, more drugs per episode. This is the **intensity margin**, and it is where technology adoption operates.
- **Price growth — the reimbursement rate for a given service — has been positive but secondary.** Studies differ on exact magnitudes, but the pattern is that unit prices grow modestly faster than general inflation, while the *composition* of care shifts toward more expensive services (specialists over primary care, branded over generic drugs, biologics over small molecules).
- **Coverage expansion mechanically raises measured spending.** When Medicaid expanded or the ACA marketplaces enrolled millions, measured national health expenditure rose — not because care became more expensive per episode but because more episodes were financed. Decompositions that omit coverage changes misattribute expansion effects to underlying cost growth.

### 36.4 The technological engine

The deepest finding of the decomposition literature is that health spending growth is substantially a **story about technological change** — and specifically about the diffusion of effective but expensive interventions. New pharmaceuticals (biologics, specialty drugs), imaging technologies (MRI, CT, PET), surgical innovations (robotic surgery, minimally invasive procedures), and devices each expand the production possibility set for health while raising costs. Whether this is "waste" or "progress" cannot be answered by decomposition alone — it requires the value question of whether the health gains from each technology justify its cost. This is precisely the question economic evaluation (Chapters 7–8, 34–35) exists to answer, and the finding that technology drives cost growth is the strongest argument for why economic evaluation matters: without it, the health system adopts every innovation regardless of cost-effectiveness, and spending grows without commensurate health gain.

### 36.5 Cross-country comparison: same disease, different spending

International comparisons add a further dimension. The US spends roughly twice the OECD average per capita on health ($12,000+ vs ~$6,000) but achieves middling health outcomes (life expectancy below the OECD average, infant mortality above it). Decomposition studies suggest the US premium is driven primarily by **higher prices** — physician fees, hospital prices, drug prices — rather than higher quantities of care. US patients do not receive dramatically more care than patients in peer countries; they receive the same or less care at much higher prices. This finding — "US healthcare is expensive because it's priced high, not because it's used much" — has been replicated across multiple studies (Anderson and Reinhardt's 2017 *Health Affairs* comparison being the canonical analysis) and is central to understanding why US cost containment is so difficult: the problem is not utilization to be managed but prices to be negotiated, and the political economy of price negotiation in a fragmented multi-payer system is far more complex than in single-payer systems.

### 36.6 A worked decomposition: US health spending, 2000–2019

To make the decomposition concrete, consider the CMS Office of the Actuary's annual analysis of US National Health Expenditures. Between 2000 and 2019, per-capita health spending grew at roughly 4% per year in nominal terms (~2% real). The actuaries' decomposition attributes this growth roughly as follows: price effects (input prices rising faster than economy-wide inflation — the Baumol channel) account for the largest single share; intensity of services (more services per episode, more technology per admission) accounts for a substantial second share; utilization per capita is roughly flat to slightly positive; demographics (aging) contributes a modest share; and coverage/benefit changes account for episodic jumps (e.g., Medicare Part D in 2006, ACA coverage expansions in 2014).

The policy implications differ sharply by channel. Price-driven growth invites payment reform — prospective payment, reference pricing, rate setting — but faces the Baumol constraint: you cannot squeeze health-sector wages below economy-wide norms without degrading the workforce. Intensity-driven growth invites technology assessment — evaluating whether each new technology is worth its cost — which is the domain of Chapters 7–8 and Part 006's NICE analysis. Utilization-driven growth (where it occurs, e.g., low-value services identified by the Choosing Wisely campaign) invites demand-side management. Demographic growth is largely exogenous — you cannot make the population younger — but its modest quantitative contribution means aging-focused cost projections consistently overstate the problem. The decomposition's real lesson is that "health cost growth" is not a single phenomenon but a bundle of distinct mechanisms requiring distinct policy responses — and that aggregate expenditure targets (as in global budgets) fail because they treat the bundle as uniform.

A further subtlety: **the decomposition is accounting, not causal**. Saying "price effects account for X% of growth" describes how the index number changes, not why input prices rose. The deeper causes — physician supply constraints, hospital market concentration, pharmaceutical monopoly pricing, administrative complexity — operate *through* the price channel but are not themselves prices. The decomposition identifies where to look; it does not explain what is found.

---

## 37. CROSS-COUNTRY EVIDENCE: WHAT REGRESSIONS CAN AND CANNOT SHOW

### 37.1 The empirical program

A large literature attempts to explain cross-country variation in health spending and outcomes using pooled OECD data. The canonical regressions relate health expenditure per capita (or as % GDP) to GDP per capita, population aging, physician density, hospital beds, payment system characteristics, governance measures, and policy variables (copayments, gatekeeping, competition). The findings are robust in direction if not magnitude: health spending rises with income (income elasticity ~1, meaning health is a normal good whose share of consumption rises with prosperity); aging increases spending; supply-side factors (physician density, technology availability) increase spending; and specific policy variables — copayment levels, managed care penetration, price regulation — are associated with lower spending in some specifications.

### 37.2 What the regressions actually identify

The critical methodological point — one that much applied work obscures — is that these regressions identify **correlations, not causal effects**. Countries with higher physician density may spend more because physicians induce demand, or because wealthy, healthy populations demand more care and attract more physicians, or because both reflect deeper institutional factors. Countries with higher copayments may spend less because cost-sharing reduces utilization, or because countries that chose copayments differ systematically in ways that also affect spending. The regression coefficient on a policy variable is a weighted average of the true causal effect and the selection bias from why the policy was adopted.

Instrumental variables and natural experiments can help — the RAND HIE and Oregon experiment supplied causal estimates for specific margins (Part 003) — but cross-country policy variation is rarely exogenous enough for clean identification. The honest reading of the cross-country literature is: **it establishes that health systems differ systematically in ways correlated with financing and organizational design, and that these differences matter for spending and outcomes; it does not establish which specific design features cause which outcomes.** The causal questions require the experimental and quasi-experimental evidence of Part 003, not cross-sectional correlations.

### 37.3 What cross-country comparisons do establish

Despite the identification limits, several findings are robust enough to treat as near-facts:

- **Universal coverage is achievable at widely varying cost levels.** Countries achieve near-universal coverage at per-capita spending ranging from ~$1,000 (Turkey, Mexico) to ~$12,000 (US). The financing mechanism — tax, social insurance, private, mixed — does not determine the cost level; institutional efficiency does.
- **Out-of-pocket spending is the key determinant of financial hardship.** Countries with high OOP shares (the US at ~10% of health spending, but concentrated among the uninsured and underinsured; many lower-income countries at 30–60%) have higher rates of catastrophic health expenditure and medical bankruptcy. The policy lever for financial protection is reducing OOP reliance, however achieved.
- **Administrative costs vary enormously.** The US spends ~8% of health expenditure on administration; most single-payer or social insurance systems spend 1–3%. This is not a small difference: it represents hundreds of billions of dollars annually in the US — a finding that is descriptive (the US system is administratively complex) rather than causal (simplification would save that amount), but large enough to matter for any efficiency assessment.
- **Waiting times and access trade off against cost.** Single-payer systems (Canada, NHS) achieve universal coverage at lower cost but with longer waits for elective care; the US achieves shorter waits for those with insurance but leaves millions uninsured or underinsured. This is the **access-cost tradeoff** that every financing model navigates — there is no free lunch in health financing, only different distributions of the burden.

### 37.4 The limits of league tables

Cross-country health system comparisons — the WHO ranking controversies, the Commonwealth Fund rankings, the Bloomberg efficiency index — deserve methodological caution. Rankings depend heavily on what is measured (spending, outcomes, access, equity, responsiveness), how it is measured (self-report vs administrative data), and how countries are weighted. The WHO's 2000 ranking, which placed France first and the US 37th, was criticized for methodology and never repeated; subsequent rankings produce different orderings. The deeper problem is that "health system performance" is multidimensional — a system can excel on access while failing on equity, or on acute care while failing on prevention — and any single ranking compresses these dimensions into a false precision. Health economics can inform the tradeoffs; it cannot resolve them, because they are ultimately political choices about what matters.

### 37.5 Measuring financial protection: the CHE indicators in detail

Chapter 16 introduced catastrophic health expenditure (CHE); its measurement deserves precision because the indicators are widely cited in global health policy. The WHO/World Bank methodology defines CHE as health spending exceeding 40% of household capacity to pay — capacity to pay being total household expenditure minus subsistence spending (food and housing at minimum needs). A household at the threshold spends two-fifths of its discretionary resources on health — a burden comparable to losing two-fifths of one's income above subsistence. The 10% threshold (spending exceeding 10% of total household expenditure) is a less severe alternative used in some analyses.

The measurement subtleties matter. Capacity-to-pay calculation requires household expenditure surveys that many low-income countries lack or conduct infrequently; informal economies complicate income measurement; and the threshold is arbitrary — a household at 39% has not "escaped" catastrophe in any meaningful sense, and small changes in the threshold produce large changes in estimated prevalence. The indicators are best understood as **screening tools for financial risk**, not precise measurements of hardship. Their policy use — tracking progress toward UHC, identifying populations at risk — is legitimate; their use in cross-country league tables of "financial protection performance" requires the same caution as health system rankings generally.

---

## 38. SYNTHESIZING ECONOMIC EVIDENCE: SYSTEMATIC REVIEWS AND META-ANALYSIS OF COST-EFFECTIVENESS

### 38.1 The evidence hierarchy for economic evaluation

Health economics faces an evidence problem distinct from clinical medicine's: where clinical trials produce a single estimand (the treatment effect), economic evaluations produce **model-dependent ratios whose comparability across studies is limited by heterogeneity in methods, perspectives, and contexts**. A meta-analysis of randomized trials pools effect sizes; a meta-analysis of cost-effectiveness studies must grapple with the fact that two ICERs of $\$30,000$/QALY may reflect entirely different model structures, discount rates, perspectives, and comparator choices. The synthesis problem is therefore harder than in clinical evidence — and the methods are correspondingly less settled.

### 38.2 What systematic reviews of economic evaluations do

The dominant approach — exemplified by the Cochrane Reviews of economic evidence and by HTA agency evidence reviews — is **narrative or structured synthesis rather than statistical pooling**. Reviewers extract each study's ICER, perspective, comparator, time horizon, and quality assessment, then characterize the body of evidence qualitatively: "across 12 studies, ICERs ranged from $\$15,000$ to $\$80,000$/QALY, with higher values associated with lifetime horizons and lower values with shorter horizons." This descriptive approach is honest about heterogeneity but provides limited quantitative guidance.

### 38.3 Attempts at statistical synthesis

Several methods have been proposed for pooling economic evaluations:

- **Meta-analysis of ICERs** — treating each study's ICER as an effect size and pooling with inverse-variance weights. Problematic because ICERs are ratios of correlated random variables; their sampling distributions are non-normal, often bimodal near the dominance boundary, and the ratio itself is undefined when incremental effects approach zero. Ratios of means are not means of ratios.
- **Network meta-analysis of costs and effects separately** — synthesizing incremental costs and incremental QALYs as separate outcomes, then computing the pooled ICER. This respects the joint distribution better but still assumes the studies are estimating the same underlying parameters — an assumption that fails when models differ structurally.
- **Bayesian hierarchical models** — pooling study-level ICERs while allowing for study-level heterogeneity and borrowing strength across related interventions. This is the most sophisticated current approach and the one used in some HTA contexts (e.g., the NICE Decision Support Unit's methods work), but it requires substantial modeling infrastructure.

### 38.4 The practical implication

For decision-makers, the synthesis literature's message is cautionary: **a single published ICER is a weak basis for a coverage decision; a body of evidence with transparent methods and consistent direction is stronger; and even then, local applicability — whether the model's assumptions hold in *your* population and system — matters more than the pooled estimate.** This is why HTA agencies do not simply adopt published ICERs but commission or adapt models to local data. Economic evaluation is inherently local: the same drug has different cost-effectiveness in a system with different prices, different comparators, and different epidemiology. The synthesis methods of Part 005 provide the tools; the case studies of Part 006 show how they are deployed — and contested — in practice.

## 39. QUANTITATIVE FRONTIERS: VALUE OF INFORMATION, HEADROOM ANALYSIS, AND REAL OPTIONS

### 39.1 Value of information

Chapter 8 introduced sensitivity analysis; the quantitative frontier extends to **value of information (VOI) analysis** — the formal calculation of how much additional evidence is worth collecting before making an adoption decision. VOI asks: given current uncertainty about parameters, what is the expected value of resolving that uncertainty (through further trials, better data, or real-world evidence)? If VOI exceeds the cost of obtaining the information, research is worthwhile; if not, decide now with existing evidence.

The arithmetic is instructive. Suppose an appraisal's ICER is $\$45,000$ with wide confidence intervals straddling the $\$30,000$ threshold. There is substantial probability the true ICER is below threshold (adopt) and substantial probability it is above (reject). The expected net benefit of the *decision under uncertainty* is lower than the expected net benefit of the *decision under certainty* — this difference is the **expected value of perfect information (EVPI)**: the maximum any research could be worth. If EVPI is $\$5,000$ per patient and the affected population is 10,000 patients, the total value of eliminating all uncertainty is $\$50$ million — the ceiling on research spending. Partial information (EVSI) is typically a fraction of EVPI. VOI analysis thus converts "we need more evidence" from a rhetorical claim into a calculable quantity — a genuine advance in the rigor of research prioritization.

### 39.2 Headroom analysis

**Headroom analysis** asks the complementary question: given a budget constraint or a threshold, what is the maximum price (or minimum effectiveness) an intervention could have while remaining cost-effective? For a drug with ICER straddling the threshold, headroom analysis computes the price reduction needed to achieve threshold cost-effectiveness — the number that then informs price negotiations. NICE's patient access schemes and the US payer negotiations increasingly use headroom-style calculations: not "is this drug cost-effective at its list price" but "at what price would it be, and can we negotiate to that price?" This reframing — from binary adoption decisions to continuous price negotiation — is one of the most consequential methodological developments in contemporary health economics.

### 39.3 Real options and the timing of adoption

A subtler frontier is **real options analysis**: the recognition that adoption decisions are not one-shot but sequential, and that waiting for more evidence has option value. If a drug's patent expires in five years and generics will follow, adopting it now at high price forecloses the option of waiting for cheaper alternatives; conversely, if a competitor is in late-stage trials, delaying adoption preserves flexibility. Standard CEA treats adoption as a static choice; real options analysis recognizes that the decision has a time dimension and that uncertainty resolution over time has value. This framework is most developed in health technology assessment for devices and diagnostics, where evidence accrues post-market and the timing of coverage decisions interacts with learning curves and competitive dynamics.

### 39.4 The synthesis: what quantitative methods add

The quantitative machinery of Part 005 — ICER arithmetic, model-based evaluation, expenditure decomposition, cross-country regression, VOI, headroom, real options — transforms health economics from a qualitative argument about tradeoffs into a disciplined quantitative enterprise. But the deeper lesson is that each method has a domain of validity and a characteristic failure mode. ICERs are model-dependent; decompositions identify accounting identities not causal mechanisms; cross-country regressions show correlations not effects; VOI values information only within the model's uncertainty structure; headroom assumes the threshold is fixed when it is itself contested. The methods are powerful precisely because they make assumptions explicit — and dangerous precisely when those assumptions are forgotten. The treatise's recurring epistemic commitment — distinguish what evidence shows from what it cannot show — applies with full force to the quantitative frontier.

---

## LOOKING FORWARD

Part 005 established the quantitative machinery of health economics: the arithmetic of cost-effectiveness, the decomposition of cost growth, the limits of cross-country evidence, and the frontier methods (VOI, headroom, real options) that increasingly shape real reimbursement decisions. Part 006 turns to extended case studies that apply these methods in institutional context: the NICE Technology Appraisal programme as a worked example of threshold-based evaluation in practice, the COVID-19 pandemic as a stress test of health economic frameworks, and the distributional analysis of who bears the costs and benefits of health financing choices. These cases will test whether the quantitative tools developed here survive contact with political reality — and where they must be supplemented by the institutional and ethical analysis that constitutes the rest of this treatise.
