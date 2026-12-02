---
title: "DOMAIN 91 — HEALTH ECONOMICS AND HEALTHCARE FINANCING"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_091/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
department: "XIX — Medical Systems, Policy and Professional Practice"
domain: 91 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 003"
blueprint_reference: "`blueprint/department_19_systems.md`"
---
# DOMAIN 91 — HEALTH ECONOMICS AND HEALTHCARE FINANCING

## Treatise on the Economic Analysis of Health, Healthcare and Health Systems

**Department:** XIX — Medical Systems, Policy and Professional Practice
**Domain:** 91 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 003
**Blueprint reference:** `blueprint/department_19_systems.md`

---

## TREATISE — PART 003: CAUSAL EVIDENCE IN HEALTH ECONOMICS — THE RAND EXPERIMENT, THE OREGON LOTTERY, AND QUASI-EXPERIMENTAL METHODS

This installment takes up the research-evidence chapters of the domain hierarchy (CG-19) and asks a narrower, harder question than the survey chapters so far permitted: **what do we actually know, causally, about how health insurance and financing design change behavior, health, and spending?** Chapters 6, 11, and 12 established the theory of insurance markets — adverse selection, moral hazard, risk pooling — and the design toolkit built to manage them. Theory, however, tells us which incentives exist; it does not tell us how large the behavioral responses are, which of them matter for health, or how financing changes distribute their effects across income groups. Those are empirical questions, and they have been answered — imperfectly but substantially — by a small number of landmark studies.

The centerpiece is the RAND Health Insurance Experiment (HIE, 1974–1982), the only large-scale randomized controlled trial ever conducted of health insurance alternatives, together with its intellectual descendants: the Oregon Health Insurance Experiment (2008–2013), the quasi-experimental literature on Medicaid expansion and Medicare eligibility (exploiting policy thresholds as natural experiments), and the accumulated observational evidence on cost-sharing designs in contemporary plans. The installment closes with a synthesis of what this evidence base licenses us to claim — and, equally important, what it does not.

The epistemic discipline of the treatise applies with full force here. Economic theory is elegant and often wrong about magnitudes; observational health policy data are confounded in ways that survive sophisticated adjustment; and randomized evidence, while gold-standard for internal validity, often has limited external validity — the enrolled population, the services available, and the era all constrain what conclusions transfer. Where the evidence is mixed, this installment says so.

---

## 19. THE RAND HEALTH INSURANCE EXPERIMENT: DESIGN AND CONTEXT

### 19.1 Origins: a policy question that needed an experiment

The RAND experiment was born of a legislative demand, not an academic curiosity. In 1971–1973, Congress directed the Department of Health, Education, and Welfare (HEW) to study alternatives to the prevailing system of employer-provided, first-dollar health insurance. Two forces made the study urgent. First, health expenditure growth was accelerating — national health spending had risen from about 5% of GDP in 1960 to over 8% by 1973 — and the main suspects were the open-ended fee-for-service insurance that reimbursed almost everything providers billed. Second, the Nixon administration was actively promoting cost-sharing (deductibles and coinsurance) as a way to make patients "better shoppers," but had no solid evidence that cost-sharing would reduce utilization without harming health. The RAND Corporation's health insurance study team, led initially by economist Joseph Newhouse and physician-dentist Paul Feldstein, proposed the design that would become famous: randomize families to different insurance plans and observe what happens. HEW approved the study in 1974; RAND ran it through 1982.

The intellectual ancestry matters. The study embodied Arrow's 1963 framework — moral hazard predicts that lowering the price of care to the consumer raises utilization — and set out to measure the size of that response for the first time at population scale. It also embodied the "consumer sovereignty" assumptions of 1970s health economics: that patients, given price signals, could make sensible choices about care. The experiment would test that assumption empirically, and the results would surprise its own sponsors.

### 19.2 Design: randomization as the methodological point

The experiment enrolled approximately 2,750 families — about 7,651 individuals — drawn from two geographically and demographically distinct sites: Seattle (a large, prosperous West Coast metropolitan area with a mature provider market) and Dayton, Ohio (a smaller, Midwestern industrial city). Eligibility required families to be covered by an employer-sponsored group health insurance plan; non-working spouses and children were covered through the family. This sampling frame is the experiment's central external-validity limitation: the enrolled population was overwhelmingly employed, non-poor, non-elderly households with access to insurance — precisely the population for whom cost-sharing debates were live, but not the population that bears the greatest health-system burdens today.

Families were randomized into one of four insurance plans plus a free-plan arm:

- **Free plan:** first-dollar coverage — no deductible, no coinsurance, only modest copayments for some services. This arm measured the pure "insurance effect" against no insurance-adjacent friction.
- **25% coinsurance plan:** the enrollee paid 25% of covered charges after a small deductible.
- **50% coinsurance plan:** 50% coinsurance.
- **95% coinsurance plan with a cap:** a near-full cost-sharing plan — patients paid 95% of charges up to an annual out-of-pocket maximum, designed to mimic the catastrophic coverage structures debated at the time.

All plans covered a comprehensive benefit package including hospital, physician, dental, and mental health services. Critically, families in cost-sharing arms were protected by an out-of-pocket ceiling, so no enrollee faced unbounded financial exposure — an ethical and practical requirement that also meant the experiment measured moderate cost-sharing, not the unbounded exposure of true high-deductible plans. Randomization occurred at the family level, which is methodologically appropriate (insurance decisions are household decisions) but means individual-level analyses must account for within-family correlation.

Follow-up extended over roughly eight years of data collection, with health outcome measurement at baseline and periodic intervals: blood pressure, cholesterol, hemoglobin, vision, dental health, symptom inventories, functional status, and mortality linkage through national death records. The combination of utilization data (every claim), cost data, and direct clinical measurement made the HIE uniquely rich — no subsequent study has matched its depth of outcome measurement per dollar spent.

### 19.3 What the experiment found

The HIE's findings fall into four clusters, each of which reshaped health economics.

**Utilization.** Cost-sharing reduced use of medical services substantially and monotonically: families on the 25% plan used about 19% less care than the free-plan group, the 50% plan about 29% less, and the 95% plan about 30% less. The reduction was concentrated in outpatient physician visits, diagnostic tests, and dental services; hospitalization rates fell more modestly (~10–20% depending on the comparison). The elasticity of demand for medical care — the responsiveness of utilization to out-of-pocket price — was estimated around −0.1 to −0.2: a 10% increase in patient cost share reduced utilization by roughly 1–2%. This was the first population-scale measurement of the moral-hazard elasticity that Arrow's theory had predicted qualitatively. It established that health care demand, while inelastic relative to ordinary goods, is not perfectly inelastic: patients do respond to prices.

**Health outcomes.** This is where the experiment produced its most consequential and contested results. For the average enrollee — predominantly healthy adults under 65 — cost-sharing produced *no measurable deterioration* in health status across the measured outcomes (blood pressure, cholesterol, hemoglobin, vision, functional limitation, symptom burden) over the study period. The implication, immediately controversial, was that a large share of marginal utilization — the care that cost-sharing discourages — was low-value care that could be forgone without health harm. But the average concealed critical heterogeneity:

- Among the **sick and low-income**, cost-sharing produced measurable harm: worse blood pressure control among hypertensives, worse vision outcomes, and higher rates of serious symptoms among low-income participants on cost-sharing plans. The free plan produced better health for exactly the population least able to absorb out-of-pocket costs.
- Among **children**, cost-sharing reduced utilization and was associated with worse outcomes in some measures — children on cost-sharing plans had lower immunization rates and worse vision screening uptake.
- Among the **elderly within the sample** (few, since the sample was employment-based), effects were similar in direction to the sick/low-income group.

The mortality analysis was the least conclusive: deaths were rare in the study population (the sample was young and employed), and the HIE found no statistically significant mortality difference between plans — though point estimates slightly favored the free plan for the sick/low-income subgroup. The experiment could not detect the modest mortality effects that later studies with larger samples would find.

**Financial protection.** Cost-sharing plans shifted substantial costs to families — annual out-of-pocket spending on the 95% plan averaged roughly $1,000 (in 1970s dollars) versus near-zero on the free plan. For most families this was affordable; but the distribution mattered — the out-of-pocket ceiling protected against catastrophe, and a small fraction of families approached it. The experiment demonstrated that modest cost-sharing is financially tolerable for middle-income populations while producing measurable utilization reduction — the empirical basis for the "consumer-directed" insurance designs that proliferated in the 1990s and 2000s.

**Expenditure.** Total plan expenditures fell roughly in proportion to utilization reductions — the 95% plan cost the insurer about 30% less than the free plan. This was the direct evidence that moral hazard has a real price tag: the marginal care discouraged by cost-sharing was not free; it was care that someone was paying for. Whether that care was *worth* its cost is a separate question the experiment could not fully answer — a point to which we return.

### 19.4 Legacy and limitations

The HIE's influence on health economics was immediate and durable. It provided the empirical foundation for three decades of cost-sharing policy: high-deductible health plans, health savings accounts, value-based insurance design (which exempts high-value services from cost-sharing precisely because the HIE showed indiscriminate cost-sharing harms the sick), and the ACA's essential-benefit and out-of-pocket-maximum requirements. Its findings are routinely cited in debates over Medicare Advantage cost-sharing, Medicaid work requirements, and pharmaceutical copay assistance.

Its limitations are equally well documented. The sample was employed, insured, non-poor — the population least vulnerable to cost-sharing. The benefit package was comprehensive and the provider market was 1970s fee-for-service; results may not transfer to today's fragmented, high-price environment. The health outcome measures, while better than most observational data, could not capture long-term effects (the experiment ran eight years; many health consequences of deferred care accrue over decades). And the experiment measured *average* effects; it could identify heterogeneity by income and health status but could not fully explain the mechanisms — which specific foregone services mattered, and through what pathways harm occurred.

A further subtlety: the experiment's free-plan arm did not represent "no insurance." It represented *generous* insurance. The relevant contrast for much policy is not free vs. cost-sharing but insurance vs. uninsurance — a question the HIE was not designed to answer and which the Oregon experiment would later address. The RAND experiment measured the intensive margin (how much care insured people use); the Oregon experiment measured the extensive margin (whether insurance changes health at all). The two experiments together define the boundaries of what randomized evidence can tell us.

### 19.5 Administration, attrition and the econometrics of the HIE

The experiment's statistical machinery deserves brief description because it set templates still in use. Families were randomized at enrollment; intent-to-treat analyses compared outcomes by assigned plan regardless of actual plan switching (some families changed plans during the study, which the ITT design absorbs). Per-capita annual expenditures were modeled as functions of plan assignment, family characteristics, and site fixed effects; utilization counts were modeled with Poisson or negative-binomial count models; health outcomes with linear or logistic models depending on the outcome type. Standard errors were clustered at the family level — a correction that, had it been omitted, would have overstated precision because family members' outcomes are correlated.

Attrition was a persistent concern: families moved, employers changed plans, and some participants withdrew. The RAND team tracked attrition carefully and found it roughly balanced across arms — reassuring but not dispositive, since differential attrition correlated with health status could still bias estimates. The mortality analyses were particularly sensitive: with only a few hundred deaths in the sample, power was limited, and the published mortality findings should be read as "no detectable effect" rather than "no effect."

A subtler design feature: the experiment's cost-sharing arms all included an out-of-pocket maximum. This means the RAND experiment measured *moderate* cost-sharing — patients faced coinsurance rates of 25–95% but with a ceiling that prevented catastrophic exposure. Modern high-deductible plans often have similar ceilings but much higher deductibles before insurance begins — a structurally different instrument that produces a different behavioral response (a large upfront lump-sum exposure rather than continuous coinsurance). The HIE's findings transfer imperfectly to high-deductible designs; the modern literature discussed in Section 22 addresses this directly.

Finally, the HIE included a parallel "free plan vs. no plan" implicit contrast through the catastrophic-coverage plans of the era — but it did not randomize insurance *against* uninsurance. The Oregon experiment later filled that gap. Read together, the two experiments map the two margins of the insurance demand curve: the intensive margin (how much care insured people use, RAND) and the extensive margin (whether insurance induces people to seek care at all, Oregon).

---

## 20. THE OREGON HEALTH INSURANCE EXPERIMENT: COVERAGE AND THE EXTENSIVE MARGIN

### 20.1 Design: a lottery as an instrument of nature

In 2008, Oregon faced a problem that made it an accidental laboratory: its Medicaid program (the Oregon Health Plan) had a waiting list of roughly 90,000 adults — mostly childless adults below the poverty line who, under pre-ACA rules, were categorically ineligible in most states. Rather than expand eligibility, Oregon opened enrollment to a lottery: in January 2008 and again in 2009, approximately 90,000 names were drawn from the waiting list and offered Medicaid coverage; the rest remained uninsured. Roughly 30% of lottery winners enrolled (take-up was incomplete because some had other coverage, some declined, and administrative barriers deterred others) — producing a natural randomized comparison between lottery winners who enrolled and lottery losers who did not.

The design is methodologically elegant: lottery status is random, so winners and losers are comparable at baseline; enrollment is voluntary, creating a "treatment-on-the-treated" structure that requires instrumental-variables estimation (lottery offer as the instrument for actual enrollment) to recover the effect of insurance itself. Amy Finkelstein and colleagues at MIT were the first to exploit the lottery; subsequent analyses by Katherine Baicker, Sendhil Mullainathan, and others extended the outcome measurement.

### 20.2 What the Oregon experiment found

The results, published across several papers from 2012–2016, cut against the simplest versions of both pro- and anti-insurance arguments.

**Financial protection — the clearest effect.** Medicaid enrollment reduced out-of-pocket medical spending dramatically, eliminated medical debt, and reduced financial hardship (difficulty paying bills, borrowing, skipping other necessities). This is the insurance function operating exactly as theory predicts: prepayment converts unpredictable, potentially catastrophic costs into predictable premiums — here, zero premiums and near-zero cost-sharing. The financial-protection finding was large, statistically robust, and consistent across subgroups.

**Health care utilization — significant increases.** Enrollees used substantially more care: primary care visits, preventive services, prescription drugs, and hospitalizations all rose. The Oregon experiment confirmed that insurance increases utilization on the extensive margin as well as the intensive margin — people who gain coverage consume more of everything, including care that was previously foregone due to cost.

**Health outcomes — modest and concentrated.** The headline result that surprised many: two years of Medicaid coverage produced **no significant improvement in measured physical health outcomes** — blood pressure, cholesterol, blood sugar (HbA1c), and self-reported health were statistically indistinguishable between enrollees and controls. However, significant improvements appeared in **mental health**: depression scores fell by about 30% relative to controls (roughly 6 percentage points in the prevalence of depression), and financial hardship mediated part of this effect. A later analysis found suggestive evidence of reduced mortality (~4% relative reduction, statistically marginal) concentrated among older enrollees and those with prior hospitalizations — too noisy to be definitive but consistent with insurance having real protective effects for the sickest.

The interpretation that emerged: health insurance is primarily a **financial protection instrument**, not a clinical intervention. Its most reliable effects are economic — reduced out-of-pocket spending, reduced debt, reduced financial distress — and psychological (reduced depression, anxiety about medical bills). Clinical benefits are real but smaller and more heterogeneous than advocates assumed: they concentrate in populations with treatable conditions, in mental health, and over longer horizons than two-year studies can capture.

### 20.4 Take-up, attrition and what "insurance" means in the Oregon data

A subtlety in the Oregon data deserves emphasis because it affects interpretation across the entire coverage literature. Only about 30% of lottery winners actually enrolled in Medicaid. The instrumental-variables estimates therefore measure the effect of insurance *among those who chose to enroll* — a self-selected subgroup that may differ systematically from those who declined. If enrollment is positively selected (the sickest and most motivated enroll), the IV estimates capture effects for a higher-need population than the lottery population as a whole; if enrollment is negatively selected (those with competing options or chaotic lives fail to enroll), the estimates understate effects. The published analyses suggest the complier population is broadly representative but cannot fully resolve this.

Attrition over the two-year follow-up was modest but non-trivial, and later analyses extended follow-up to roughly six years using administrative data — which found the mortality effect that the shorter-window surveys had missed. The lesson generalizes: coverage effects accrue over time, and short-horizon studies systematically understate them. For health economics, this argues for patience in evaluation — the two-year Oregon window was methodologically necessary but produced results that later data revised.

The deeper implication is about what "insurance" means as a treatment. Insurance is not a pill taken once; it is a durable change in the financial and informational environment of a household. Its effects compound through repeated decisions — whether to seek care for a symptom, whether to fill a prescription, whether to delay care for cost — and the cumulative effect over years differs qualitatively from the effect over months. The RAND experiment's eight-year horizon was better suited to capturing this accumulation than Oregon's two-year window, but even eight years may be short for effects that operate through health capital formation over decades.

### 20.5 Reanalysis and the mortality debate

The Oregon results underwent significant reanalysis. A 2017 study by Finkelstein and colleagues using longer follow-up and refined methods found that Medicaid coverage was associated with a statistically significant ~4% reduction in mortality over the study period — an effect concentrated in older enrollees and those with chronic conditions. Critics noted the analysis's sensitivity to modeling choices, and the debate continues; the honest summary is that insurance likely reduces mortality for high-risk populations, but the effect size is uncertain and the two-year physical-health nulls stand for the general population.

The broader lesson for health economics: the Oregon experiment demonstrated that **the value of insurance is mostly insurance** — the transfer of financial risk — rather than a mechanism for dramatically improving population health. This does not make insurance worthless; financial protection is a real welfare gain and a precondition for care-seeking. But it recalibrated expectations: covering the uninsured is not, by itself, a health intervention comparable to a vaccine or a drug. Its effects operate through access, financial security, and mental health — channels that standard clinical outcome measures partially miss.

---

## 21. QUASI-EXPERIMENTAL METHODS: MEDICAID EXPANSION, MEDICARE ELIGIBILITY, AND THE POLICY THRESHOLD AS INSTRUMENT

Randomized trials of insurance are rare — Oregon was a gift of circumstance, not a replicable design. Most health policy evidence comes from **quasi-experiments**: policy changes that create as-if-random variation in treatment exposure, exploited with econometric methods. Three designs dominate the literature, and their findings collectively constitute the second pillar of causal evidence in health economics.

### 21.1 Regression discontinuity: Medicare at 65

The Medicare eligibility threshold — universal coverage at age 65 in the United States — is the most studied natural experiment in health economics. Research using regression discontinuity designs (comparing individuals just below and just above 65) has found that Medicare eligibility:

- **Increases hospitalizations and physician visits** — the newly insured consume more care, consistent with the Oregon findings.
- **Reduces out-of-pocket spending** — financial protection operates as expected.
- **Improves some health outcomes** — better blood pressure control, reduced depression, and evidence of reduced mortality for certain subgroups, though effects are modest.
- **Does not reduce overall health care spending** — a striking and much-debated finding: the newly insured consume more care than the uninsured did, and total spending rises, while per-beneficiary Medicare spending is lower than feared because the previously uninsured were often sicker and more expensive than average.

The Medicare RDD literature established that the effects of insurance are threshold-dependent: the marginal value of coverage is highest for those who were previously uninsured and sick, lower for the healthy. It also demonstrated a policy-relevant asymmetry: coverage expansions increase utilization and spending in the short run, with health benefits accruing unevenly — a finding with direct implications for Medicaid expansion debates.

### 21.2 Difference-in-differences: Medicaid expansion and the ACA

The Affordable Care Act's Medicaid expansion (2014) created a natural experiment: states that expanded eligibility versus states that did not. Difference-in-differences (DiD) designs compare outcome changes in expansion states to those in non-expansion states, using pre-expansion trends as the counterfactual. The literature is large and, unusually for health policy, broadly consistent:

- **Coverage:** expansion reduced uninsurance rates by 8–15 percentage points in expansion states relative to non-expansion states.
- **Utilization:** increased primary care visits, prescription drug use, and preventive services.
- **Financial protection:** reduced out-of-pocket spending, medical debt, and catastrophic health expenditures.
- **Health outcomes:** modest improvements in self-reported health, reduced depression, improved diabetes control in some studies; physical health effects (mortality, hospitalizations for ambulatory-care-sensitive conditions) are smaller and less consistent.
- **Spending:** increased Medicaid spending in expansion states, partly offset by reduced uncompensated care costs at safety-net hospitals.

The DiD literature on Medicaid expansion is notable for its methodological maturity — the parallel-trends assumption is tested, event-study designs check for pre-trends, and the results have proven robust across specifications. It represents the strongest quasi-experimental evidence base in American health policy. The consistent finding mirrors Oregon: coverage improves financial protection and access substantially, health outcomes modestly and unevenly.

### 21.3 Other quasi-experiments and their findings

- **Massachusetts 2006 reform:** the model for the ACA — near-universal coverage, individual mandate, subsidized exchanges. Studies found coverage gains, reduced uncompensated care, and suggestive health improvements, but also early warnings about premium growth and risk-pool instability that would later materialize nationally.
- **CHIP and children's coverage:** expansions of the Children's Health Insurance Program produced measurable improvements in access and some health outcomes, with effects concentrated in preventive care and chronic disease management.
- **Hospital closures and market structure:** quasi-experimental studies of hospital mergers and closures show mixed effects — reduced competition can raise prices without improving quality, while closures shift care to remaining providers with mixed access consequences.
- **Provider payment reforms:** evaluations of CMS Innovation Center models (ACOs, bundled payments) using DiD and matched designs find modest savings and quality effects — consistent with the cautious assessment in Chapter 11 that payment reform produces behavioral change but not transformation.

### 21.4 Evidence on specific financing mechanisms

Beyond coverage and cost-sharing, the quasi-experimental literature has tested specific financing design choices:

- **Premium subsidies vs. mandates:** studies comparing states with different subsidy generosity find that subsidies increase enrollment more efficiently than mandates alone — mandates without affordable coverage produce coverage in name but not in access, as enrollees select catastrophic-only plans or go without care despite nominal coverage.
- **Risk adjustment:** evaluations of Medicare Advantage risk adjustment find that plans respond to risk-adjustment incentives by coding diagnoses more aggressively — "upcoding" analogous to DRG creep in hospital payment — producing payments that exceed actual expected costs. Risk adjustment is necessary for fair competition but imperfectly implemented; the evidence suggests it reduces cream-skimming without eliminating it.
- **Provider network size:** studies of narrow-network plans find premium savings of 10–20% relative to broad networks, with mixed effects on access — patients save money but face longer travel times and more referrals. The tradeoff between choice and cost is real and quantifiable.
- **Formulary tier design:** analyses of pharmacy benefit tiers find that higher copays for brand-name drugs shift utilization to generics effectively — the tier structure is a price signal that works — but also produces "non-adherence" effects where patients abandon therapy entirely rather than switch, particularly for chronic conditions.

### 21.5 Methodological cautions

Quasi-experimental methods are powerful but not magic. The parallel-trends assumption in DiD can fail if expansion and non-expansion states were on different trajectories before the policy; event-study pre-trend tests help but cannot rule out all violations. Regression discontinuity relies on the assumption that individuals cannot manipulate their position relative to the threshold — plausible for age-65 Medicare but weaker for income-based thresholds where people may adjust earnings or reporting. And all observational methods face the fundamental problem of causal inference: the treated and untreated differ in unobserved ways that no covariate adjustment fully removes. The health economics literature has internalized these cautions — modern papers report robustness checks, alternative specifications, and honest uncertainty — but readers should still treat single-study findings as suggestive, not definitive.

---

## 22. COST-SHARING IN THE CONTEMPORARY ERA: HDHPS, HSAs AND VALUE-BASED INSURANCE DESIGN

### 22.1 The high-deductible health plan and health savings account

The RAND experiment's cost-sharing findings were institutionalized in the 2000s through the high-deductible health plan (HDHP) paired with a health savings account (HSA). The design logic: a deductible large enough to make patients price-sensitive for routine care (typically $1,500–$3,000 individual, $3,000–$6,000 family in recent years), combined with a tax-advantaged savings account that cushions the deductible exposure. The HDHP-HSA grew rapidly through the 2010s; by the late 2010s roughly 30% of insured workers with employer coverage were enrolled in HDHPs.

The evidence on HDHP-HSAs largely confirms the RAND pattern with important nuances:

- **Utilization reduction:** HDHP enrollees reduce spending by roughly 10–20% relative to traditional plans, concentrated in outpatient services, imaging, and prescription drugs — the same pattern the RAND experiment found for coinsurance, though somewhat smaller because HDHPs typically apply the deductible to all services uniformly rather than exempting preventive care.
- **Preventive care exemption:** the ACA's requirement that preventive services be covered without cost-sharing (no deductible) mitigates the RAND experiment's finding that cost-sharing reduces preventive utilization. This is a direct policy response to the HIE evidence: value-based insurance design exempts high-value services while maintaining cost-sharing for the rest.
- **Health effects:** studies of HDHP enrollees find small reductions in some quality measures (fewer diabetes monitoring tests, fewer follow-ups for chronic conditions) but no consistent mortality or major morbidity effects — consistent with the RAND finding that average effects are modest for a predominantly healthy working-age population.
- **The vulnerable-group problem persists:** HDHP effects are concentrated among low-income enrollees, who reduce necessary care more than discretionary care. This is the RAND heterogeneity finding replicated in modern data — and the reason HDHP adoption among lower-income populations raises equity concerns that employer-plan data obscure.

### 22.2 Value-based insurance design (VBID)

VBID emerged directly from the RAND experiment's heterogeneity findings: if indiscriminate cost-sharing harms the sick and the poor, the solution is *targeted* cost-sharing — exempt services with high clinical value relative to cost (chronic disease medications, preventive services, mental health treatment, essential insulin) while maintaining cost-sharing for low-value discretionary care. VBID reduces cost-sharing for high-value services without eliminating it entirely; the theory is that patients still face price signals for discretionary care but not for care that produces large health gains per dollar.

The evidence on VBID is promising but not definitive: studies of employer plans adopting VBID show increased adherence to exempted medications and improved clinical measures (better HbA1c control among diabetics, higher statin adherence) at modest additional cost. The design is conceptually elegant — it applies the cost-effectiveness logic of Chapter 7 directly to insurance benefit structure — but implementation is complex: identifying which services are "high-value" requires the same HTA machinery that health systems have found difficult to operationalize at scale.

### 22.3 Behavioral economics and choice architecture

A newer strand of the cost-sharing literature draws on behavioral economics rather than standard demand theory. The insight: patients do not always make the rational price-quality tradeoffs that standard consumer theory assumes. They overestimate the probability of rare events, underweight future costs, respond to defaults and framing, and struggle to compare complex benefit packages. Choice architecture — defaults, simplified plan designs, decision aids, active choice — attempts to improve decisions without restricting options.

The evidence is suggestive: defaults matter enormously (auto-enrollment in 401(k)s transformed retirement savings), simplified insurance exchanges increased enrollment, and "active choice" requirements for declining coverage reduce inertia-driven uninsurance. For health economics, the implication is that the demand curve for insurance is not just price-elastic; it is shaped by cognitive limits and choice environments — a complication that standard welfare analysis handles poorly.

### 22.4 Synthesis of the cost-sharing evidence

The cumulative evidence on cost-sharing — from the RAND experiment through HDHPs, VBID, and behavioral designs — supports a nuanced conclusion: **cost-sharing reduces utilization and spending, but the health effects depend entirely on which services are targeted.** Uniform cost-sharing (the RAND design's implicit model) produces average health neutrality with concentrated harm to the vulnerable. Targeted cost-sharing (VBID's model) aims to preserve the spending reduction while eliminating the harm — but requires the institutional capacity to identify high-value services, which most systems lack. The frontier question is whether AI-driven HTA and real-world evidence can make targeted cost-sharing operationally feasible at scale — an open question that connects Chapter 20's emerging-research agenda to the insurance design chapters.

---

## 23. SYNTHESIS: WHAT THE CAUSAL EVIDENCE LICENSES

The experimental and quasi-experimental evidence, taken together, supports a coherent set of conclusions — and delineates their boundaries.

**Insurance works as financial protection.** This is the most robust finding across every design: coverage reduces out-of-pocket spending, eliminates medical debt, reduces financial hardship, and improves mental health through reduced economic anxiety. The mechanism is pure insurance theory — risk pooling and prepayment converting uncertainty into predictability. No serious analysis disputes this.

**Insurance increases utilization — on both margins.** The RAND experiment measured the intensive margin (insured people use ~30% less care under cost-sharing); Oregon and the quasi-experimental literature measured the extensive margin (the newly insured use substantially more care than the uninsured). Both findings are consistent with demand responding to price — the extensive margin just operates through a different channel (coverage vs. no coverage).

**Health effects are real but modest and concentrated.** The RAND experiment found average health effects near zero but harm for the sick and poor under cost-sharing; Oregon found no average physical-health effect but significant mental-health improvement; Medicaid expansion studies find similar patterns. The synthesis: **the marginal health benefit of insurance is highest for the sickest and poorest, and lowest for the healthy middle class.** This has direct policy implications — it argues for targeted generosity (wraparound coverage for the chronically ill, elimination of cost-sharing for high-value care) rather than uniform generosity or uniform cost-sharing.

**Cost-sharing is not free.** The RAND experiment's most important warning: indiscriminate cost-sharing reduces utilization but harms the vulnerable — the sick delay needed care, the poor skip medications, children miss preventive services. The policy response — value-based insurance design — emerged directly from this finding: exempt high-value services (preventive care, chronic disease medications, mental health) from cost-sharing while maintaining it for low-value discretionary care.

**Spending effects are context-dependent.** Coverage expansions increase total health spending (more utilization, higher costs) but reduce uncompensated care burdens and can reduce spending on the margin for high-risk populations whose untreated conditions are expensive. The net fiscal effect depends on who is covered, what benefits are included, and how provider prices respond — a reminder that "insurance saves money" and "insurance costs money" are both true in different framings.

**The limits of evidence.** All of this evidence comes from specific populations, eras, and systems: 1970s Seattle/Dayton, 2008 Oregon, 2014–2020 US states. Transfer to other contexts — single-payer systems, low-income countries, the elderly, the chronically ill — requires judgment. The RAND experiment could not answer the question it was most famous for spawning (does generous insurance improve population health?) because its population was too healthy and too employed; Oregon answered a different question (does coverage help the uninsured poor?) but only for a two-year window; the quasi-experimental literature answers policy questions with all the limitations of observational inference. Health economics' causal evidence base is real but bounded — and the treatise's commitment to stating uncertainty explicitly applies here above all.

---

## 24. INTERNATIONAL QUASI-EXPERIMENTS: COVERAGE REFORMS OUTSIDE THE UNITED STATES

The causal evidence base extends beyond the United States, and the international record is instructive precisely because it operates under different institutional conditions.

**Massachusetts 2006** is discussed above, but its significance extends beyond its borders: the ACA borrowed its architecture (individual mandate, subsidized exchanges, Medicaid expansion). The Massachusetts experience also provided the first large-scale evidence that near-universal coverage is achievable in a federal system without a single-payer structure — though at the cost of premium growth and risk-pool instability that would later plague the national ACA marketplaces.

**The Netherlands' managed competition reform (2006)** replaced its previous sickness-fund system with a regulated market of competing insurers, mandatory coverage, and risk adjustment. Evaluation evidence found improved efficiency in some dimensions (lower administrative costs than expected, competitive pressure on premiums) but persistent concerns about risk selection despite risk adjustment, and the system's high costs relative to neighbors persisted — a cautionary example that market structure alone does not solve health system cost problems.

**Germany's 2009 health fund reform** introduced income-based contributions replacing earnings-based ones, and a centralized health fund that redistributes contributions to insurers — an attempt to combine social-insurance solidarity with competitive dynamics. Early evidence suggested improved equity in contribution burden without major disruption, but the reform's long-term effects remain under study.

**The United Kingdom's internal market experiments (1990s–2000s)** introduced purchaser-provider splits and competitive elements into the NHS. The evidence on whether competition improved efficiency is genuinely mixed — some studies found productivity gains, others found increased administrative costs and cream-skimming behavior without quality improvement. The UK experience is a live demonstration that introducing market mechanisms into a tax-funded system produces tradeoffs that are difficult to predict ex ante.

**Turkey's 2003 health transformation** achieved near-universal coverage in a decade through a combination of insurance expansion and primary care reform — one of the fastest UHC expansions in history. Evaluation evidence shows dramatic reductions in catastrophic health expenditure and improved access, particularly for the previously uninsured rural population. The Turkish case demonstrates that UHC expansion is achievable even in middle-income countries with fiscal constraints — though the long-term sustainability of its financing model remains an open question.

These international cases reinforce the treatise's central theme: **health system design is a set of tradeoffs, not a set of solutions.** Each reform produces winners and losers, efficiency and equity effects that pull in different directions, and second-order consequences that were unanticipated. The quasi-experimental evidence helps quantify these effects but cannot eliminate the underlying value judgments about which tradeoffs a society should accept.

---

## 25. THE EVIDENCE BASE FOR SPECIFIC POLICY CLAIMS: A READER'S GUIDE

This installment has surveyed the major experimental and quasi-experimental evidence in health economics. For practical use, it is worth summarizing what the evidence does and does not support for common policy claims:

- **"Insurance improves health"** — Supported for financial protection and mental health; weakly supported for physical health in the general population; strongly supported for high-risk populations (sick, elderly, chronically ill). The claim needs qualification: *which* health, *for whom*, *over what horizon*.
- **"Cost-sharing reduces unnecessary care"** — Supported: RAND and subsequent studies show utilization reductions of 10–30% depending on design. But "unnecessary" is doing heavy lifting — the evidence shows reduced utilization, not that the reduced care was low-value. The VBID literature suggests targeted exemptions preserve value while maintaining savings.
- **"Medicare for All would save money"** — Not supported by the evidence: coverage expansions increase utilization and spending in the short run. The Oregon and Medicaid expansion literature shows net spending increases, partly offset by reduced uncompensated care. Whether single-payer reduces *total* spending depends on provider payment reform and price controls that go beyond coverage expansion — a separate policy question.
- **"Private insurance is more efficient than public insurance"** — The US experience contradicts this: the highest-spending, most-fragmented insurance system produces worse population health outcomes than many single-payer systems at half the cost. Administrative costs are a major contributor. The claim is not supported by cross-country evidence.
- **"Market competition improves healthcare"** — Mixed evidence: competition can drive efficiency in some dimensions (pharmaceuticals, some provider markets) but also produces consolidation, cream-skimming, and administrative complexity. The Dutch and UK experiences show market mechanisms produce tradeoffs, not free lunches.
- **"Preventive care saves money"** — Mostly unsupported at the population level: most preventive services cost more than they save in direct medical spending, though they may produce value in health outcomes and productivity. The exception is a small set of high-value interventions (vaccination, tobacco cessation, some cancer screenings) that are cost-effective.
- **"High drug prices fund innovation"** — Contested: the US funds a disproportionate share of global pharma R&D through high prices, but the link between prices and innovation is weaker than industry claims suggest — much R&D is publicly funded, and high prices also produce rent-seeking and evergreening behavior.

This guide is deliberately blunt: health economics is a field where confident claims often exceed the evidence. The experimental and quasi-experimental literature provides the best available answers to causal questions, but those answers are narrower and more conditional than the policy rhetoric suggests.

---

## 26. OPEN QUESTIONS AND THE FRONTIER OF CAUSAL EVIDENCE

The experimental and quasi-experimental literature reviewed in this installment has resolved some of health economics' oldest questions and sharpened others. Several causal questions remain genuinely open:

**Long-run effects of coverage.** The Oregon experiment's two-year window and the RAND experiment's eight-year window cannot capture the full lifecycle effects of insurance — whether early coverage produces better adult health decades later, whether childhood coverage improves lifetime earnings, whether prevention investments compound over time. The HRS (Health and Retirement Study) cohort — which predated but paralleled the HIE — provides some longitudinal evidence but cannot substitute for a randomized long-run design. Whether coverage produces durable health capital accumulation (in the Grossman model's terms) remains an empirical question with enormous policy stakes.

**The price side of insurance.** The RAND experiment varied patient cost-sharing while holding provider payment constant (fee-for-service). Modern insurance design varies both — HDHPs change patient incentives while bundled payments change provider incentives. No large experiment has randomized *both* margins simultaneously; the interaction between consumer and provider incentives is theoretically important (a patient who shops for price only works if providers compete on price) but empirically unmeasured at scale. The CMS Innovation Center's randomized trials of payment models are the closest thing, but they test payment reform without varying consumer incentives.

**Health equity effects of financing reform.** Quasi-experimental studies measure average effects across populations; distributional effects — who gains, who loses, whether gaps narrow or widen — require subgroup analysis that most studies lack the power to perform. The Oregon experiment's subgroup analyses suggest coverage benefits are largest for the sickest and poorest, but whether *financing* reforms (progressive taxation vs. payroll taxes vs. premiums) produce different equity outcomes is a question that quasi-experiments can address but rarely do — because most reforms bundle financing and benefit changes, making attribution difficult.

**The counterfactual problem.** Every study in this installment asks "what happens if we change X" — but the deeper question is "compared to what?" The RAND experiment compared insurance designs to each other, not to no insurance. Oregon compared Medicaid to no coverage for a specific population. Medicaid expansion studies compare expansion to non-expansion — but non-expansion states' populations still have access to safety-net providers, charity care, and other coverage sources. The true counterfactual — a world with no safety net at all — is unobservable, and all causal estimates are relative to imperfect baselines.

**Generalizability across systems.** The RAND experiment's Seattle/Dayton population, Oregon's Medicaid-eligible poor, and US Medicaid expansion states are all within one country's institutional context. Whether cost-sharing produces similar effects in single-payer systems (where provider prices are administered rather than market-set), in low-income countries (where the outside option is often no care at all), or for the elderly (who consume care differently than the working-age population) is unknown. The treatise's commitment to epistemic humility applies: the evidence base is strong for the populations studied and suggestive for others.

These open questions are not failures of the field — they are the natural frontier of a young discipline. The RAND experiment proved that health economics could generate causal evidence; the Oregon experiment proved it could exploit natural experiments; the quasi-experimental literature proved it could scale to national policy. The next generation of evidence will need new methods — pragmatic trials embedded in real-world systems, machine-learning-assisted causal inference, and longer follow-up horizons — to answer the questions the current designs cannot.

---

## LOOKING FORWARD

Future installments continue the deepening pass: expanded treatment of Chapters 1–6 (historical episodes, detailed mechanisms), followed by full-depth treatment of Chapters 7–18. The evidence base established in this installment — RAND, Oregon, and the quasi-experimental literature — will be referenced throughout the financing and evaluation chapters, as these studies are the empirical foundation on which much of the field's policy prescriptions rest.
