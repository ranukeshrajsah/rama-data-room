---
domain_id: STAT-05-019
title: Sampling Designs and Survey Sampling
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p4-6
keywords: [sampling design, SRS, stratified sampling, cluster sampling, PPS, inclusion probabilities, design effect, survey sampling, Horvitz-Thompson]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/05_DESCRIPTIVE_DATA/CH019_SAMPLING_DESIGNS_SURVEYS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Sampling Designs and Survey Sampling

## Abstract

Inference about a population requires a defensible route from sample to population. This chapter develops probability sampling from first principles: frames and coverage, simple random sampling with and without replacement, stratified, cluster, multistage, and systematic designs, unequal-probability sampling (PPS), inclusion probabilities and the Horvitz–Thompson estimator, sampling distributions, design effects, and the comparison with nonprobability sampling. The chapter treats design-based (randomization) inference as distinct from model-based inference.

## Keywords

Sampling design, SRS, stratified sampling, cluster sampling, PPS, inclusion probabilities, design effect, survey sampling, Horvitz-Thompson.

## 1. The Sampling Framework

**Definition 1.1.** A *finite population* U = {1,…,N} consists of N units; each unit i has a fixed (possibly vector) value y_i. A *parameter* is a function of the population values, e.g., the total Y = Σᵢ y_i or mean Ȳ = Y/N. A *sample* s ⊂ U of size n is drawn by a known probability mechanism p(s); the *design* is the probability distribution over samples.

**Design-based vs model-based inference.** In the *design-based* (randomization) approach, the y_i are fixed constants and randomness comes only from the sampling mechanism: E_p and Var_p denote expectation/variance over the design. In the *model-based* approach, units are i.i.d. draws from a superpopulation; inference conditions on the model. Design-based inference is assumption-light (needs only the known design) and is the foundation of official statistics; model-based methods are needed when the design is unknown or nonprobability (model-assisted hybrids exist, e.g., GREG calibration — CH020).

## 2. Simple Random Sampling

**Definition 2.1.** *SRS without replacement* (SRSWOR): all C(N,n) subsets equally likely. *SRS with replacement*: n independent uniform draws, allowing repeats. Inclusion probability π_i = n/N for all i; joint π_{ij} = n(n−1)/(N(N−1)) for WOR, π_{ij} = (n/N)² for WR.

**Horvitz–Thompson estimator.** For the population total Y, the HT estimator Ŷ_HT = Σᵢ∈s y_i/π_i is design-unbiased: E_p[Ŷ_HT] = Σᵢ U y_i π_i/π_i = Y. Its variance Var_p(Ŷ_HT) = ΣᵢΣⱼ Δ_{ij} y_i y_j/(π_i π_j), where Δ_{ij} = π_{ij} − π_i π_j is the joint-inclusion covariance.

**Variance under SRSWOR.** For the mean ȳ = (1/n)Σ_{i∈s} y_i:
Var_p(ȳ) = (1 − f) S²/n, where f = n/N is the *sampling fraction* and S² = (1/(N−1))Σᵢ(y_i − Ȳ)² is the population variance.
The finite population correction (1−f) shows that sampling a large fraction reduces variance below the with-replacement formula S²/n. *With replacement* gives Var(ȳ_WR) = S²/n; WOR is always more efficient for the same n. The (1−f) factor vanishes when f < 0.05 (the usual "5% rule" for ignoring FPC).

**Estimated variance.** Since S² is unknown, estimate by s² = (1/(n−1))Σ(y_i − ȳ)² and v̂ar(ȳ) = (1−f)s²/n. For means, the estimated standard error is √((1−f)s²/n); confidence intervals use t_{n−1} or normal approximations.

## 3. Stratified Sampling

**Definition 3.1.** Partition U into H strata U₁,…,U_H of sizes N_h with known stratum membership for all units. Draw an independent SRS of size n_h within each stratum. *Proportional allocation*: n_h = n·N_h/N; *Neyman allocation*: n_h ∝ N_h S_h (optimal for fixed total n when minimizing variance of the total — allocate more to larger and more variable strata); *optimal allocation* under cost constraints: n_h ∝ N_h S_h/√C_h.

**Estimator.** Stratum totals estimated by Ŷ_h = N_h ȳ_h; overall total Ŷ_st = Σ_h Ŷ_h and stratified mean ȳ_st = Σ_h W_h ȳ_h with stratum weights W_h = N_h/N. Variance: Var_p(ȳ_st) = Σ_h W_h² (1 − f_h) S_h²/n_h — no covariance terms because strata are sampled independently.

**Why stratify.** If the stratifying variable correlates with y, within-stratum variance S_h² < overall S², reducing variance even under proportional allocation (the *stratification gain*). Post-stratification applies the same algebra after sampling when stratum sizes are known only from external totals. Extreme example: stratifying on the variable itself (e.g., income deciles for income) eliminates within-stratum variance entirely — not feasible in practice but illustrates the principle.

## 4. Cluster Sampling

**Definition 4.2.** The population is grouped into M clusters (e.g., households, schools, city blocks) of sizes N_i; a sample of m clusters is drawn (SRS), and all units within sampled clusters are measured (one-stage cluster sampling), or subsamples are drawn (multistage). Cluster sampling is used when no frame of individuals exists — only lists of clusters do (area sampling: enumerate blocks, then dwellings, then persons).

**Variance inflation.** Units within a cluster tend to be similar (intracluster correlation ρ = correlation between two units in the same cluster). For equal cluster size M̄, n = mM̄ units:
Var_p(ȳ_cluster) ≈ (1 − f)[1 + (M̄ − 1)ρ] S²/n,
where the factor [1 + (M̄−1)ρ] is the *design effect* (deff) from clustering — the ratio of actual variance to SRS variance at the same n. With ρ = 0.05 and M̄ = 20, deff ≈ 1.95: the cluster sample needs ~2× the size. Deff > 1 always under positive ρ; cluster sampling trades cost efficiency (travel/interview costs drop) against statistical efficiency.

**When clusters help.** If between-cluster variance is large relative to within-cluster, or if only cluster-level frames exist, or if cluster-level treatments are the estimand (cluster-randomized trials — Part IX). Two-stage sampling with subsampling within clusters can reduce the deff by lowering M̄.

## 5. Multistage, Systematic, and PPS Sampling

**Multistage sampling.** A hierarchy of selections: first-stage units (PSUs, e.g., counties) sampled, then second-stage units (households) within selected PSUs, then persons. Variance has contributions from each stage; ultimate cluster approximation (treating PSUs as the sampling units for variance) is standard practice in complex surveys.

**Systematic sampling.** Select every k-th unit from a list ordered by a random start, k = N/n. Equivalent to SRS if the list order is random; if the list is ordered by a variable correlated with y (e.g., alphabetical by surname when y correlates with ethnicity), systematic sampling can be *more* efficient than SRS or, if the order has periodicity k, catastrophically biased (e.g., sampling every 7th apartment in a building with 7-unit floors). Systematic sampling is preferred operationally (spread across the population) but its variance cannot be unbiasedly estimated from a single systematic sample — treat it as SRS for variance estimation, a conservative or liberal approximation depending on order.

**Unequal probability sampling (PPS).** When units vary in size (farms, firms, households), sampling with probability proportional to size improves efficiency for totals. π_i = n·z_i/Z for size measure z_i (e.g., number of employees); the HT estimator Ŷ = Σ_{i∈s} y_i/π_i remains unbiased. PPS with replacement (PPSWR): at each draw select unit i with probability z_i/Z, record multiplicity; Ŷ = (Z/n)Σ_d (y_i/z_i) over distinct sampled units weighted by multiplicity — Hansen–Hurwitz estimator. PPS without replacement is more complex (order-based π_{ij} rarely available in closed form; approximate variance estimators exist). Self-weighting designs: if y_i ∝ z_i (e.g., estimating total yield from farms where yield ∝ area), PPS gives equal weights per sampled unit — a major operational advantage in agricultural and business surveys.

## 6. Sample Size and Precision

For estimating a mean with margin of error E at confidence 1−α:
n₀ = (z_{1−α/2} σ/E)² (infinite population, σ known or pilot-estimated).
With finite population: n = n₀/(1 + n₀/N). For proportions, σ² = p(1−p) ≤ 1/4; worst-case planning uses p = 0.5. For stratified designs, allocate per stratum; for cluster designs multiply by the design effect deff = 1 + (M̄−1)ρ — so sample-size formulas must incorporate the design, not just SRS formulas. Nonresponse inflates required n further: if response rate is r, invite n/r to obtain n respondents (assuming MCAR; nonignorable nonresponse needs modeling — CH020).

## 7. Nonprobability Sampling

**Definition 7.1.** Samples selected by nonrandom mechanisms: convenience (first available), volunteer (self-selected), quota (interviewer fills cells), purposive (expert-chosen), snowball (referral chains), web panels (opt-in). Inclusion probabilities are unknown, so design-based unbiasedness is unavailable; HT estimators cannot be formed.

Nonprobability samples can still support inference via *model-based* or *pseudo-design-based* approaches: propensity-score weighting (model inclusion as function of covariates), calibration to known population totals (raking), Bayesian population models, and machine-learning-assisted estimation. But these rely on untestable ignorability assumptions (selection on observables), and coverage bias (online panels exclude the offline) can dominate. Official statistics (e.g., U.S. Census Bureau guidance) treats nonprobability samples as requiring explicit modeling assumptions; they are standard for market research where cost constraints dominate. The epistemic gap: a probability sample of 1,000 supports design-unbiased inference; a nonprobability sample of 1,000,000 supports only model-dependent inference — size does not substitute for design.

## 8. Worked Examples and Design Comparisons

**Example 8.1 (Stratified vs SRS).** Population N = 10,000 farms; stratify into small (N₁ = 8,000, S₁ = 2) and large (N₂ = 2,000, S₂ = 10) by acreage; estimate mean yield with n = 400. SRS variance: (1 − 0.04)S²/400 where S² = pooled ≈ 0.64·4 + 0.36·100 ≈ 38.6 ⇒ Var_SRS ≈ 0.093. Proportional stratified: Var = ΣW_h²(1−f_h)S_h²/n_h = 0.64²·0.96·4/320 + 0.36²·0.96·100/80 ≈ 0.0047 + 0.1556 ≈ 0.16 — *worse*, because proportional allocation oversamples the small homogeneous stratum. Neyman allocation n_h ∝ N_hS_h: n₁ = 400·(8000·2)/(8000·2+2000·10) = 400·16000/36000 ≈ 178, n₂ ≈ 222: Var = 0.64²·0.98·4/178 + 0.36²·0.89·100/222 ≈ 0.0090 + 0.0520 ≈ 0.061 — 35% variance reduction vs SRS. The lesson: allocation matters as much as stratification; Neyman allocation requires pilot estimates of S_h.

**Example 8.2 (Cluster deff).** Household survey: m = 100 PSUs (city blocks) of M̄ = 40 households each, n = 4,000; intracluster correlation ρ = 0.02 for income. deff = 1 + (40−1)(0.02) ≈ 1.78 — the cluster sample's variance equals an SRS of n/1.78 ≈ 2,250. If ρ = 0.10 (strong neighborhood homogeneity), deff ≈ 4.9 — the effective sample is < 800. This is why design effects are reported with every complex survey: the nominal n overstates precision.

**Example 8.3 (PPS self-weighting).** Estimate total crop yield from N = 5,000 farms with size measure z_i = planted acres, Σz = 500,000. PPSWR with n = 200 draws: select farm i with prob z_i/Z each draw; estimate Ŷ = (Z/n)Σ_d y_i/z_i over drawn farms (with multiplicity). A 1,000-acre farm is 10× as likely to be drawn as a 100-acre farm, and its y_i/z_i (yield per acre) is what enters — if yield ∝ acres, y_i/z_i ≈ constant, so every draw contributes roughly equally: the design is approximately self-weighting and robust.

**Design comparison summary.**

| Design | Cost | Variance vs SRS | Best when |
|---|---|---|---|
| SRS | medium | baseline | homogeneous pop, good frame |
| Stratified | medium | lower (gain ∝ between-stratum var) | strata correlate with y |
| Cluster | low | higher (deff = 1+(M̄−1)ρ) | no individual frame, cheap clusters |
| Multistage | lowest | higher still | national surveys, area frames |
| Systematic | low | ≈SRS if order random | operational simplicity |
| PPS | medium | lower for size-related totals | units vary in size |

## 9. Two-Phase and Adaptive Sampling

**Two-phase sampling.** Phase 1: cheap auxiliary measurement on a large sample (e.g., satellite imagery for all plots); phase 2: expensive measurement (field yield) on a subsample selected using phase-1 information. Ratio/regression estimators using the auxiliary achieve large variance reductions — the model-assisted analogue of stratification with continuous auxiliaries. This is the design behind remote-sensing agricultural surveys and adaptive cluster sampling.

**Adaptive sampling.** Selection probabilities for later phases depend on observed earlier data (e.g., sample more where phase-1 indicates high values). Adaptive designs can outperform fixed designs but complicate unbiased variance estimation — the HT estimator remains unbiased if the adaptive probabilities are accounted for (the design is still a probability design, just data-dependent). Network sampling (respondent-driven sampling for hidden populations — RDS) is an adaptive design for populations without frames: participants recruit peers, and inclusion probabilities are estimated from recruitment counts; used for HIV surveillance, homeless populations, and hard-to-reach groups.

## 10. Estimator Choices Beyond Horvitz–Thompson

The HT estimator is unbiased but not always efficient. Alternatives exploit auxiliary information:

**Ratio estimator.** When a size variable z_i is known for all population units and y_i is approximately proportional to z_i, the ratio estimator is Ŷ_R = Z·(Σ_{i∈s} d_i y_i)/(Σ_{i∈s} d_i z_i), where Z = Σ_U z_i is the known population total of z and d_i = 1/π_i are design weights. It estimates the ratio R = Y/Z by the weighted sample ratio and multiplies by Z. The estimator is biased (ratio of random quantities) but the bias is O(1/n) and variance can be much lower than HT when y/z is nearly constant — the classic use is estimating totals from farms where yield ∝ acreage.

**Regression estimator.** Ŷ_reg = Σ_U x_iᵀβ̂ + Σ_s d_i(y_i − x_iᵀβ̂) — the model-assisted version of GREG (§CH020). Uses auxiliary x known for the whole population; asymptotically equivalent to HT but lower variance. This is the modern default for official statistics.

**Difference estimator.** Ŷ_diff = Σ_s d_i(y_i − z_i) + Σ_U z_i — subtracts a known-total auxiliary; efficient when y and z are highly correlated.

**When HT is preferred.** HT is the only estimator that is *exactly* design-unbiased for any population values; ratio/regression estimators are model-assisted (approximately unbiased, possibly biased in small samples). For official statistics publishing totals, HT or GREG with calibration to known totals is standard; the choice depends on available auxiliaries and tolerance for small-sample bias.

## 11. Practical Considerations

- **Frame quality** dominates: coverage error is usually the largest error component and is unaffected by sample size (CH017 §7).
- **Nonresponse** is the second major threat: unit nonresponse (selected unit doesn't respond) and item nonresponse (partial data). Response rates have declined for decades in developed countries (AAPOR trends); weighting adjustments (CH020) mitigate but cannot eliminate bias if nonresponse is informative.
- **Fieldwork realities**: callback protocols, interviewer effects, mode effects (phone vs web vs face-to-face produce different responses), and questionnaire design (order effects, leading questions, social desirability) belong to survey methodology proper; see Part XVIII domain chapters for official-survey examples.
- **Pilot studies** estimate variances, response rates, and costs before committing resources.

## 12. Measurement Effects in Survey Data

Sampling design is only half the story; *measurement* within the sample introduces additional error:

**Coverage vs sampling vs nonresponse vs measurement error.** Total survey error decomposes into: coverage error (frame ≠ population — CH017 §7), sampling error (design-based variance — this chapter), nonresponse error (unit/item nonresponse — CH020), and measurement error (question wording, interviewer effects, respondent recall, social desirability). Measurement error is often the largest component and is least studied — a perfectly designed sample with biased questions yields biased data.

**Questionnaire effects.** Question order (context effects — earlier questions prime later answers), response scales (number of points, labeling, direction), wording ("do you support X?" vs "do you oppose X?" — acquiescence bias), and mode (phone vs web vs face-to-face produce different responses to sensitive questions) all affect data quality. Cognitive interviewing and pretesting are the standard tools for detecting these problems before fielding.

**Interviewer effects.** Interviewers vary in probing, recording, and rapport — clustering of responses within interviewers is a real design effect. Standardization, training, and monitoring (recorded interviews, back-checks) mitigate but don't eliminate it; interviewer ID should be retained as a clustering variable for variance estimation.

**Mode effects.** Self-administered modes (web, mail) reduce social-desirability bias but increase item nonresponse and breakoff; interviewer-administered modes improve completion but introduce interviewer variance. Mixed-mode designs must model mode as a potential confounder — mode differences can masquerade as substantive trends.

## 13. Reporting Survey Results

Survey reports must disclose enough for readers to judge quality: sample design (probability vs nonprobability), sample sizes at each stage, weighting scheme, response rates (unit and item), design effects, and variance estimation method. AAPOR standards specify response-rate definitions (RR1–RR6) that must be named explicitly — "response rate" without qualification is ambiguous. Precision should be reported as design-based standard errors or CIs, not as if SRS — the effective sample size and deff communicate the real precision. For small-area or model-assisted estimates, the modeling assumptions must be stated (CH020). Transparency about these choices is what separates a survey from an anecdote with percentages.

**Ethical and legal constraints.** Sampling must respect privacy (consent, data protection regulations — GDPR, HIPAA), vulnerable populations (extra protections for minors, prisoners, cognitively impaired), and community norms (indigenous data sovereignty — CARE principles alongside FAIR). The sampling frame itself may be restricted (e.g., voter files for political surveys only in some jurisdictions). These constraints are part of design, not afterthoughts — see Part XXIV ethics.

## 14. Conclusion / Synthesis

Probability sampling replaces assumption-laden convenience with known randomization: inclusion probabilities π_i determine unbiased HT estimators; stratification reduces variance when strata correlate with the outcome; clustering inflates variance via the design effect; PPS improves efficiency for size-varying populations; systematic sampling trades estimability for practicality. Design-based inference requires only that the design be known and executed as specified — a lighter burden than any superpopulation model, and the reason official statistics prefer probability samples. Nonprobability sampling demands explicit modeling assumptions whose validity cannot be verified from the sample alone.

## Cross-References

- Chapter CH017 (Data Structures and Measurement; STAT-05-017) — frames, populations, coverage error
- Chapter CH020 (Complex Surveys and Small-Area Estimation; STAT-05-020) — weighting, calibration, domain estimation
- Chapter CH022 (Point Estimation; STAT-06-022) — model-based estimators for comparison
- Part IX experimental design (STAT-09) — randomization as the design-based analogue in experiments
- Part XVIII domain sciences (STAT-18) — official surveys, political polling examples

## References / Further Reading

- Cochran, W. G. (1977). *Sampling Techniques*, 3rd ed. Wiley. — the classical text.
- Lohr, S. L. (2021). *Sampling: Design and Analysis*, 3rd ed. Chapman & Hall/CRC.
- Särndal, C.-E., Swensson, B. & Wretman, J. (1992). *Model Assisted Survey Sampling*. Springer. — HT, calibration, GREG.
- Hansen, M. H. & Hurwitz, W. N. (1943). On the theory of sampling from finite populations. *Annals of Mathematical Statistics* 14, 333–362.
- Horvitz, D. G. & Thompson, D. J. (1952). A generalization of sampling without replacement from a finite universe. *JASA* 47, 663–685.
- Kish, L. (1965). *Survey Sampling*. Wiley. — design effects, weighting.
- Bethlehem, J. (2009). *Applied Survey Methods*. Wiley.
- Groves, R. M., Fowler, F. J., Couper, M., Lepkowski, J. M., Singer, E. & Tourangeau, R. (2009). *Survey Methodology*, 2nd ed. Wiley.
