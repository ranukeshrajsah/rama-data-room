---
title: "Reliability and Lifetime Statistics I: Failure-Time Distributions, System Reliability, and Life Testing"
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/12_SURVIVAL_RELIABILITY_EXTREMES/CH047_RELIABILITY_LIFETIME_STATISTICS.md
document_type: chapter
last_reviewed: 2026-11-29
domain_id: STAT-12-047
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p12b
keywords: "[reliability, failure-time distribution, hazard rate, bathtub curve, system reliability, series-parallel, k-out-of-n, redundancy, reliability block diagram, accelerated life testing, degradation model, renewal theory, availability, reliability growth, warranty analysis]"
evidence_labels: "[ESTABLISHED, EMERGING]"
---

# Reliability and Lifetime Statistics I: Failure-Time Distributions, System Reliability, and Life Testing

## Abstract

This chapter develops the engineering side of lifetime statistics, complementing the biomedical focus of Chapters 045–046. We define reliability functions and interpret them as engineering probabilities under specified usage and stress conditions; catalog the classical failure-time distributions (exponential, Weibull, log-normal, gamma, inverse Gaussian, generalized gamma) with derivations and hazard-rate shapes; analyze system reliability for series, parallel, and $k$-out-of-n configurations via reliability block diagrams; treat redundancy, including imperfect and standby redundancy; develop accelerated life testing (stress–strength regression, design, and life-stress extrapolation); cover degradation-based reliability models; and connect repairable systems to renewal theory, yielding formulas for availability and maintainability. We close with reliability growth (Duane, AMSAA, Crow), warranty analysis, and reliability-centered experimentation. Throughout, we stress that reliability is not a universal property of a product but a probability statement about a design under stated conditions—a distinction routinely violated in marketing and certification practice.

## Keywords

Reliability function, failure-time distribution, hazard rate, mean time to failure, bathtub curve, Weibull distribution, log-normal distribution, accelerated failure time, system reliability, reliability block diagram, series and parallel systems, k-out-of-n system, redundancy, standby system, accelerated life testing, stress model, degradation data, renewal process, availability, maintainability, reliability growth, Duane model, AMSAA, warranty analysis, burn-in, preventive maintenance

## 1. Reliability as Engineering Probability

### 1.1 Definitions

For a repairable or non-repairable item, let $T$ denote the time to failure (or a degradation threshold crossing). The **reliability function** is

$$R(t) = P(T > t),\qquad t \ge 0,$$

with density $f(t)$, distribution $F(t) = 1 - R(t)$, and moments $\mathrm{MTTF} = E[T]$, $E[T^2]$, etc. Reliability is thus the survival function of Chapter 045 renamed for engineering, but the *estimand* is subtly different: $R(t)$ is a conditional probability under specified conditions of use, stress level, maintenance regime, and technology generation. Stating "a Toyota Camry has 99% reliability" without specifying mileage and environment is meaningless; "95% of units survive 150,000 km under EPA combined driving" is a falsifiable engineering claim.

The three reliability metrics that dominate practice:

- **Reliability $R(t)$**: probability of surviving to $t$ (unit or mission time).
- **Failure probability $F(t)$**: complement; for rare events $F(t) \approx \int_0^t f(s)ds$.
- **Mean time to failure (MTTF)**: $E[T]$ for non-repairable items; **mean time between failures (MTBF)** for repairable systems in steady state. MTTF is a summary statistic that conceals the entire distribution—two systems can share MTTF while differing wildly in infant-mortality vs. wear-out risk, a point we return to in §4.

**Failure rate / hazard**: $h(t) = f(t)/R(t) = -\,d\log R(t)/dt$ as in Chapter 045, but in reliability engineering $h(t)$ is often called the **force of mortality** or failure intensity and $\Lambda(t) = \int_0^t h(s)ds = -\log R(t)$ the **cumulative hazard**. For repairable systems, $h(t)$ generalizes to the intensity of a point process (§7).

### 1.2 The bathtub curve

Most engineered products exhibit a hazard shaped like a bathtub [ESTABLISHED]: high early failures (**infant mortality**, decreasing hazard), a long low constant-failure period (**random failures**), and rising late failures (**wear-out**, increasing hazard). The bathtub is a *theoretical construct assembled from three regimes*, not a single parametric model. Its statistical consequence is important: single-distribution fits to pooled data across all life phases are usually misspecified; practitioners fit early-life and wear-out models separately or use mixture models. The engineering responses—burn-in testing to screen infant failures, preventive replacement for wear-out—are direct consequences of hazard shape (see §12).

### 1.3 Data structures in reliability

Reliability data are typically right-censored (items still working at test end), **interval-censored** (inspection-based: failed sometime between inspections), **left-truncated** (fielded population: items that already failed before observation began), or **destructively censored** (each test destroys the unit). **Warranty data** add left truncation naturally: only failures reported within warranty appear, and units leaving the population by other means are lost. The likelihood for a single observation is $f(t_i)^{\delta_i} R(t_i)^{1-\delta_i}$ under non-informative censoring—the same factorization as Chapter 045 — with $F(L_i) - F(R_i)$ replacing $f(t)$ for interval censoring (§8.3 of CH046 applies verbatim). Field data additionally suffer from selection: high-mileage survivors, customer non-reporting, and changing usage patterns—all forms of the informative-censoring problem.

## 2. Failure-Time Distributions

We catalog the distributions used in reliability, giving the hazard shape and typical applications. All are special cases of Chapter 045's parametric families; the reliability-specific interest is in hazard interpretation and inference.

### 2.1 Exponential

$R(t) = e^{-\lambda t}$, $h(t) = \lambda$ constant. The exponential is the only distribution with a **memoryless** property: $R(s+t \mid T > s) = R(t)$. Physically, constant hazard implies failures arising from a Poisson process of random external shocks with no aging mechanism—plausible for electronics subject to random voltage spikes, implausible for mechanical wear. Its MTTF is $1/\lambda$ and its memorylessness makes it the natural model for the random-failure middle of the bathtub. For a non-repairable component, the exponential implies the *best* case for replacement: a used unit is as good as new.

### 2.2 Weibull

$R(t) = \exp\left[-(t/\eta)^\beta\right]$, $h(t) = (\beta/\eta)(t/\eta)^{\beta-1}$, with shape $\beta$ and scale $\eta$. The Weibull is the workhorse of reliability because $\beta$ indexes hazard shape: $\beta < 1$ decreasing (infant mortality / defect-dominated), $\beta = 1$ exponential, $\beta > 1$ increasing (wear-out). $\beta \approx 3.5$ approximates a normal distribution. Its quantile function $t_p = \eta[-\log(1-p)]^{1/\beta}$ is closed form, and it is simultaneously an AFT model (Chapter 046) and, with covariates, a PH model—making it the default regression model for life data (Weibull PH regression is the industry standard in `survival`/`flexsurv` implementations).

Derivation sketch: if $\log T$ follows an extreme-value (Gumbel) distribution, $T$ is Weibull — this connection to Chapter 048's extreme-value theory is not accidental: the smallest of $n$ iid failures concentrates near the left tail of the parent distribution, and the Weibull is the limiting law for minima of light-tailed parents.

### 2.3 Log-normal

$\log T \sim N(\mu, \sigma^2)$. Hazard rises then falls; widely used for fatigue lives, where crack growth is multiplicative (each stress cycle adds a proportional increment to $\log T$'s deviation). The log-normal is an AFT model but not PH; it produces heavier upper tails than Weibull for the same median and often fits bearing and material-fatigue data better. MTTF lacks a closed form but is readily computed numerically: $E[T] = e^{\mu + \sigma^2/2}$.

### 2.4 Gamma and generalized gamma

$h(t)$ for the gamma starts at 0 for shape $>1$ (a *delayed-failure* shape — no failures at $t=0$, unlike Weibull with $\beta<1$ which gives $h(0)=\infty$) and increases toward $1/\theta$ asymptotically. The gamma arises naturally as the sum of $k$ exponential stage times (Erlang) — appropriate for systems whose failure requires $k$ sequential random stages. The **generalized gamma** nests Weibull, log-normal (as a limit), and gamma; the **inverse Gaussian** (first-passage time of Brownian motion with drift) models degradation-to-failure processes where wear accumulates as a random walk.

### 2.5 Other distributions worth knowing

- **Birnbaum–Saunders**: fatigue-crack model, $T = \beta[\alpha\Phi^{-1}(U) + \sqrt{\alpha^2\Phi^{-1}(U)^2 + 1}]^2/4$-type forms; used in materials.
- **Exponentiated Weibull / additive hazard models**: flexible 4-parameter families; useful but risk overfitting small reliability datasets.
- **Mixture models**: bathtub hazards arise naturally as mixtures (e.g., exponential infant + Weibull wear-out); identifiable only with adequate data across life phases.

A practical warning [ESTABLISHED]: with the typical reliability sample (20–200 units), three- and four-parameter distributions are nearly unidentifiable; fit selection via AIC tends to overfit. Standard practice fits Weibull first, then log-normal, then gamma, and uses probability plots (§8) rather than hypothesis tests for distribution choice.

## 3. Hazard-Rate Models and Failure Mechanisms

The hazard function admits a decomposition: $h(t) = h_{\text{infant}}(t) + h_{\text{random}}(t) + h_{\text{wear}}(t)$. Mechanistic hazard models link $h$ to physics:

- **Arrhenius model**: chemical reaction rates scale as $h(t; T_{\text{temp}}) \propto e^{-E_a/(kT_{\text{temp}})}$ — the basis of temperature-accelerated testing for electronics.
- **Eyring / power-law (Peck's law)**: $h \propto \mathrm{RH}^n e^{-E_a/kT}$ combines humidity and temperature for microelectronics.
- **Paris/Erdogan fatigue**: crack growth $da/dN = C(\Delta K)^m$ integrates to a deterministic time-to-failure given initial flaw size — a degradation model (§6) rather than a hazard model.
- **Coffin–Manson / Basquin**: mechanical/thermal fatigue life laws relating cycles to stress amplitude.

These models matter because ALT (§5) uses them to *choose* the stress variable and functional form of acceleration.

## 4. System Reliability and Reliability Block Diagrams

### 4.1 Independence assumption

For a system of $n$ components, the simplest (and most common) assumption is **statistical independence** of component lifetimes — violated whenever components share manufacturing lots, environments, or maintenance crews (**common-cause failure**, §4.5). Under independence:

- **Series system** (all must work): $R_{\text{sys}}(t) = \prod_{i=1}^n R_i(t)$. The system fails when the *first* component fails; its hazard is $h_{\text{sys}} = \sum_i h_i$ (additive). Series systems inherit the *weakest-link* property: a single exponential component with high $\lambda$ dominates system MTTF.
- **Parallel system** (at least one works): $R_{\text{sys}}(t) = 1 - \prod_{i=1}^n [1 - R_i(t)]$. Failure requires all components to fail.
- **$k$-out-of-$n$ system** (at least $k$ of $n$ must work; e.g., 2-out-of-3 voting): the system works if at least $k$ components work, so

$$R_{\text{sys}}(t) = \sum_{j=k}^{n} \binom{n}{j} R(t)^j [1 - R(t)]^{n-j}$$

for identical components — this is the binomial tail. For a system to survive time $t$, at least $k$ components must individually survive $t$; the number working is Binomial$(n, R(t))$ under independence.

### 4.2 Mixed systems and reliability block diagrams

Real systems mix series and parallel subsystems. **Reliability block diagrams (RBDs)** represent the system as a network of blocks connected in series/parallel logic; for coherent systems (component failures only hurt, repairs only help), reliability can be computed by decomposition:

- **Decomposition method**: condition on one component's state and apply series/parallel rules recursively.
- **Structure function**: $\phi(\boldsymbol{x}) = \phi(x_1, \dots, x_n)$ with $x_i \in \{0,1\}$ indicating component $i$ working; system reliability is $R_{\text{sys}}(t) = E[\phi(\mathbf{1}\{T_i > t\})]$. For coherent systems, $\phi$ is monotone and the **rare-event approximation** gives $F_{\text{sys}}(t) \approx \sum_i P(\text{minimal cut sets all failed})$.
- **Minimal cut sets / path sets**: a cut set is a minimal set of component failures causing system failure; path sets are minimal working sets. Reliability bounds (Esary–Proschan) bracket $R_{\text{sys}}$ between series-of-parallel (lower) and parallel-of-series (upper) bounds using cut/path set probabilities — valuable when full computation is intractible.

For identical components in a general coherent structure, combinatorial enumeration of cut sets yields $R_{\text{sys}}$ exactly; for heterogeneous components, Monte Carlo simulation of component lifetimes through the structure function is standard.

### 4.3 Redundancy

Redundancy raises reliability but with diminishing returns and costs. **Active (parallel) redundancy** keeps all units running; **standby (cold) redundancy** activates spares only on failure, with **perfect switching** (instant, reliable) vs. **imperfect switching** (switch failure probability $p_s$ reduces effective redundancy: standby system reliability $\approx R(t) + [1-R(t)]R_{\text{spare}}(t)(1-p_s)$) and **warm/hot standby** (spares age while idle). A standby system with $n$ identical exponential components, perfect switching, and repairable-primary assumptions has MTTF $= n/\lambda$ — redundancy multiplies MTTF linearly for exponential components but only adds a constant for wear-out components (the Weibull result: standby redundancy helps most when hazards are increasing, because it "resets" the clock). This is a deep point: **redundancy is most valuable against wear-out and least against random exponential failures**, where it merely adds capacity.

### 4.4 MTTF vs. distribution shape

A critical design lesson [ESTABLISHED]: optimizing MTTF alone is dangerous. Two designs with equal MTTF can differ enormously in $R(t)$ at the mission time of interest. Engineering decisions should target $R(t)$ at specified mission times or mission profiles, not average life. Reliability allocation (§12) distributes a system-level reliability goal across subsystems; since series reliability is a product, allocations are typically done on log-reliability: $\log R_{\text{sys}} = \sum \log R_i$, so equal *fractional* reliability loss is the natural allocation rule.

### 4.5 Common-cause and dependent failures

The independence assumption fails under **common-cause failures**: shared environment (fire, flood, EMI), shared maintenance error, or shared design defect knocks out "redundant" components simultaneously. Models: the **beta-factor model** assigns fraction $\beta$ of failures to a common shock affecting all redundant channels; **alpha-factor / multiple Greek letter (MGL)** models generalize to $k$-component groups; shock models treat external Poisson shocks that fail components probabilistically. For safety-critical systems, diversity (different technologies/vendors for redundant channels) is the primary defense — at the cost of maintenance complexity.

## 5. Accelerated Life Testing (ALT)

### 5.1 Rationale

Products designed for decades of service cannot be tested to failure in real time. **ALT** subjects units to elevated stress (temperature, voltage, humidity, mechanical load, duty cycle) so failures occur in weeks or months, then *extrapolates* back to use conditions via a **life–stress relationship**.

### 5.2 Life–stress models

The **Arrhenius model** for temperature: $L(T) = C\,e^{E_a/(kT)}$ (life inversely exponential in absolute temperature), where $E_a$ is activation energy and $k$ Boltzmann's constant. The **power-law model** for voltage/voltage-stress: $L(V) = C V^{-n}$. The **Eyring model** adds a temperature-dependent prefactor; **Peck's law** combines temperature and humidity: $L = C\,\mathrm{RH}^{-n} e^{E_a/kT}$. Each model is an AFT-type relationship: stress enters the time scale multiplicatively.

### 5.3 ALT design and analysis

Standard ALT plans use 2–4 stress levels with multiple units per level, often with right-censoring at test termination. Analysis fits a parametric life distribution whose location parameter is a function of stress — e.g., Weibull ALT: $S(t; s, \boldsymbol{z}) = \exp\left[-(t/\eta(s))^\beta\right]$ with $\log \eta(s) = \beta_0 + \beta_1 x(s)$ where $x(s)$ is the transformed stress ($1/kT$, $\log V$, etc.). Likelihood includes all censored observations; MLE gives $(\beta, \boldsymbol{\beta}_{\text{stress}})$ and prediction intervals for life at use stress are obtained by delta method or profile likelihood — extrapolation uncertainty grows explosively with distance from test conditions, which is why **accelerated conditions should bracket the use condition as closely as possible** and mechanism changes (different failure modes at high stress) must be checked by failure-mode analysis.

Key pitfalls [ESTABLISHED]: (i) failure-mode changes — a mechanism that never occurs at use stress but dominates ALT data contaminates the fit; (ii) extrapolation beyond the tested stress range is indefensible; (iii) ALT measures *intrinsic* life, ignoring use-profile differences (duty cycle, mission mix) unless those are modeled as additional stress variables; (iv) small-sample ALT estimates of low quantiles (e.g., B1 life) have huge relative uncertainty.

### 5.4 ALT variants

- **Step-stress ALT**: units moved through increasing stress levels; analyzed via cumulative-damage/exposure models (Sedyakin, cumulative exposure model). Efficient but riskier for mechanism changes.
- **Progressive-stress / degradation ALT**: measure degradation (e.g., resistance drift, crack length) rather than wait for failure — §6.
- **Use-stress + mild ALT**: hybrid designs bracket use conditions.

## 6. Degradation Models

Many items fail via measurable degradation (battery capacity fade, bearing vibration, tire tread loss, corrosion, crack growth) long before functional failure. **Degradation analysis** models the degradation path $Y_i(t)$ and defines failure as first passage of a threshold $y^*$:

$$T_i = \inf\{t : Y_i(t) \ge y^*\}.$$

Standard models: linear or nonlinear mixed-effects degradation paths $Y_i(t) = f(t; \boldsymbol{b}_i) + \epsilon_i$ with random effects $\boldsymbol{b}_i$ capturing unit-to-unit heterogeneity; the implied failure-time distribution follows from the random effects distribution. Advantages over time-to-failure analysis: degradation is observed continuously or frequently, providing far more information per unit; units need not fail during the test; remaining useful life can be predicted for individual units. Disadvantages: threshold $y^*$ may be uncertain or soft ("functional failure" vs. "catastrophic failure"); degradation may be multivariate (several correlated degradation modes); the first-passage distribution can be analytically intractable and is usually obtained by Monte Carlo over random effects.

Degradation models connect directly to condition-based maintenance (§9): predicting $T_i$ from the current degradation trajectory supports just-in-time replacement.

## 7. Repairable Systems and Renewal Theory

### 7.1 Repairable vs. non-repairable

A **non-repairable** item is replaced on failure; its lifetime distribution fully describes reliability. A **repairable** item is fixed and returned to service; successive inter-failure times may be dependent, and the failure process is generally a point process rather than a sequence of iid lifetimes.

### 7.2 The renewal process

If repairs restore the item to **as-good-as-new** condition and inter-failure times $X_1, X_2, \dots$ are iid with distribution $F$, the failure process is a **renewal process**: $N(t) = \max\{n : S_n \le t\}$ counts renewals by $t$, with $S_n = \sum_{i=1}^n X_i$. Key results [ESTABLISHED]: the renewal function $M(t) = E[N(t)]$ satisfies the renewal equation $M(t) = F(t) + \int_0^t M(t-s)f(s)ds$; by the elementary renewal theorem, $M(t)/t \to 1/E[X]$ as $t \to \infty$ (long-run failure rate = $1/$MTBF). The **equilibrium residual life** and inspection paradox (a randomly observed renewal process sees a longer-than-average current inter-arrival time) follow from size-biased sampling. Renewal theory underlies spares provisioning, maintenance scheduling, and warranty cost models.

### 7.3 General repairable processes

When repairs are imperfect — **minimal repair** restores the item only to its just-before-failure state — failures follow a **nonhomogeneous Poisson process (NHPP)** with intensity $\lambda(t) = h(t)$ equal to the system's hazard (for a non-repairable-equivalent hazard). The NHPP gives the tractable **power-law (Weibull) process**: $\lambda(t) = (\beta/\theta)(t/\theta)^{\beta-1}$, with $\beta<1$ improving (reliability growth through learning), $\beta=1$ HPP (homogeneous Poisson — exponential inter-failures), $\beta>1$ deteriorating. The **generalized renewal process / virtual age models** interpolate between minimal and perfect repair: each repair reduces the item's effective age by a fraction. Model selection between renewal, NHPP, and imperfect-repair models uses likelihood ratio or AIC on inter-failure-time data; ignoring repair quality biases failure-rate estimates.

### 7.4 Maintainability and availability

**Maintainability** is the probability that a failed item is restored within time $t$: $M(t) = P(T_r \le t)$ where $T_r$ is repair time, with metrics MTTR (mean time to repair) and its distribution. **Availability** combines reliability and maintainability:

$$A = \frac{\text{uptime}}{\text{uptime} + \text{downtime}} = \frac{\mathrm{MTBF}}{\mathrm{MTBF} + \mathrm{MTTR} + \mathrm{MDT}},$$

where MDT is mean delay time (logistics, spares wait). For steady-state alternating renewal (up times iid $\sim F$, down times iid $\sim G$), this formula is exact. **Inherent availability** ignores logistics delay; **operational availability** includes it — the distinction matters enormously: a system with MTBF $= 1000$ h and MTTR $= 10$ h but 72 h spares delay has $A_{\text{inherent}} = 0.990$ but $A_{\text{op}} = 0.93$. Availability targets (e.g., "five nines" $= 0.99999$, or ~5 min downtime/year) drive redundancy, sparing, and maintenance design.

### 7.5 Maintenance policies

Age-based replacement at age $t_p$ has cost rate $C(t_p) = [C_p R(t_p) + C_f F(t_p)]/E[\min(T, t_p)]$ (inspection/repair cost vs. failure cost); optimal $t_p$ minimizes this. Block replacement (replace at fixed intervals regardless of condition) vs. age replacement trade spares cost against failure cost. For degradation-monitored items, condition-based and predictive maintenance replace on predicted threshold crossing, dominating fixed schedules when degradation is measurable (§6).

## 8. Reliability Growth

### 8.1 The concept

Reliability **growth** occurs when fixes implemented during test or early field use reduce the failure intensity over time — test-fix-test programs in aerospace/defense, software debugging, and production learning curves. The failure intensity is modeled as decreasing: NHPP with $\beta < 1$ in the power-law process, or parametric growth curves.

### 8.2 Models

- **Duane model** [HISTORICAL/ESTABLISHED]: cumulative failure rate $\lambda_c(t) = a t^{-b}$, i.e., $M(t) = (a/(1-b)) t^{1-b}$; empirical fit on cumulative test time vs. cumulative failures; $b \approx 0.3$–$0.5$ typical.
- **AMSAA (Crow) model**: power-law NHPP $\lambda(t) = \lambda \beta t^{\beta-1}$ with MLEs $\hat\beta = N / \sum \log(T/T_i)$ over test period $T$; the standard DoD reliability-growth standard (MIL-HDBK-189). Crow extended to **piecewise** and **projected** growth (fixes not yet implemented), and to grouped/multidimensional data.
- **Logarithmic / Gompertz growth curves**: alternative parametric forms for software reliability (see Chapter 049-level treatments in software engineering literature).

Growth models require careful bookkeeping: fixes must be verified (failure mode truly eliminated), configuration changes documented, and the distinction between demonstrated (tested) and projected (unfixed) reliability maintained. Reliability growth is a *process model*, not a property of a fixed design.

## 9. Warranty Analysis
**9.1 Warranty as censored failure data**

Warranty claims generate a distinctive dataset: failures are observed only within the warranty period $w$; claims after expiry are unobserved; units may be removed by other causes (sold, scrapped); and claims experience **reporting lag**. The standard model treats warranty data as doubly-truncated failure times: a unit contributes failures only in $[0, w]$, and the exposure (number of units at risk) varies over time as claims occur and cohorts age. The likelihood for $n_i$ claims from unit/cohort $i$ over exposure $e_i$ under a Poisson or renewal failure process is standard; MLE estimates the underlying failure intensity, which is then extrapolated beyond warranty for cost forecasting — a classic extrapolation problem where tail behavior (Chapter 048) and mixture (early-life vs. wear-out) structure dominate.

### 9.2 Warranty cost forecasting

Expected warranty cost per unit $= \int_0^w c(t) f_{\text{claim}}(t) dt$ where $c(t)$ may be time-varying (labor vs. parts) and $f_{\text{claim}}$ the claim intensity. Forecasting uses the fitted failure model plus exposure projections; Bayesian hierarchical models pool across models/years to stabilize estimates. Common failure modes in warranty analysis: **neverseen failures** (defects that manifest after warranty), **early-life clustering** (manufacturing defects), and **supplier-change effects** — all detectable via change-point and mixture models on claim rates.

## 10. Reliability-Centered Experimentation

Reliability demonstration and growth testing are experimental designs:

- **Reliability demonstration tests**: test $n$ units for time $T$ with zero failures to demonstrate $R(T) \ge r$ at confidence $1-\alpha$. For exponential life, zero-failure demonstration requires total test time $nT \ge \ln(1/\alpha)/\lambda$; success-run and failure-truncated plans (MIL-HDBK-781) tabulate required sample sizes. These tests are expensive — a 95% demonstration of 90% reliability at 1000 h needs ~2300 unit-hours with zero failures — which is why ALT (§5) and Bayesian priors from heritage data are used to reduce test burden.
- **Reliability growth test-fix-test**: sequential phases of test → fix → retest, with growth tracked via AMSAA (§8). Optimal phase lengths balance test cost against fix cost.
- **HALT/HASS (Highly Accelerated Life Test / Stress Screening)**: production screening at stresses above spec but below destruct limits to precipitate latent defects; **burn-in** is the lower-stress variant. HASS effectiveness depends on the stress–failure-mode mapping; poorly designed HASS can *induce* damage ( overstress without coverage of real failure modes).
- **Design of experiments for reliability**: factorial/response-surface designs on stress variables to estimate life–stress model parameters efficiently (Chapter 045's DOE chapter covers the design machinery; here the response is a censored failure time, so likelihood-based analysis replaces ANOVA).

## 11. Software and Practical Notes

- **R**: `survival` (Weibull/log-normal AFT, `survreg`), `flexsurv`/`flexsurvreg` (general parametric, ALT via `flexsurvreg` covariates), `WeibullR`, `reliability`/`ReliaGrowR` (RBDs, growth), `SPREDA`-type degradation tools.
- **Python**: `lifelines` (Weibull, log-normal AFT, `WeibullAFTFitter`), `scipy.stats` distributions, `reliability` library (RBD analysis, stress–strength), `pyLife`/`reliability` degradation.
- **SAS/Stata**: `LIFEREG`/`PROC RELIABILITY` (ALT, degradation), `PROC LIFETEST`, JMP reliability platform.
- **Specialty**: ReliaSoft (Weibull++), ITEM, CASRE for growth/warranty; RENO for accelerated degradation.

Practical cautions: always plot probability plots before fitting; report B-life (e.g., B10 = time by which 10% have failed) not just MTTF; check failure-mode homogeneity across stress levels before trusting ALT; treat warranty data as truncated and lagged; verify repair assumptions (minimal vs. renewal) before pooling inter-failure times; never extrapolate ALT beyond the stress range where failure modes were verified.

## 12. Conclusion / Synthesis

Reliability and lifetime statistics is survival analysis wearing engineering clothes, with three distinctive emphases: (1) the hazard function is interpreted *mechanistically* — bathtub regimes, wear-out physics, stress–life laws — rather than merely statistically; (2) **systems** matter: RBDs, redundancy, common-cause failures, and availability convert component distributions into system-level metrics; (3) **testing economics** drive methodology: censoring is the norm, ALT trades mechanism risk for time, degradation data replace failure times, and reliability growth treats improvement as a stochastic process. The unifying mathematical spine is the same as Chapters 045–046 — survival/hazard functions, parametric and semiparametric likelihoods, point processes for repairable systems — but the estimands are engineering: mission reliability at specified times, warranty cost, demonstrated confidence levels. Chapter 048 takes the next step: when the events of interest are rare enough that the data contain essentially no observations in the tail of interest, classical inference must yield to extreme-value theory.

## Cross-References

- Chapter 045 (Survival Foundations: Censoring, Hazard, KM/Nelson–Aalen; STAT-12-045) — shared likelihood machinery
- Chapter 046 (Survival Regression: Cox, AFT, Competing Risks; STAT-12-046) — Weibull/AFT models as failure-time regressions
- Chapter 048 (Extreme-Value Statistics; STAT-12-048) — Weibull as limiting law for minima; tails govern ALT extrapolation and rare failures
- Chapter 011 (Convergence and Limit Theorems II; STAT-03-011) — extreme-value limit theorems underlying failure-time limits
- Chapter 063 (Monte Carlo and MCMC; STAT-16-063) — simulation for RBD reliability and degradation first-passage distributions
- Chapter 034 (Factorial/RSM/Adaptive Designs; STAT-09-034) — experimental design for ALT and demonstration tests
- Part XVIII Domain Sciences (Chapter 070, Econometrics/Finance; STAT-18-070) — reliability-adjacent applications in finance and operations

## References / Further Reading

- Meeker, W. Q., & Escobar, L. A. (1998). *Statistical Methods for Reliability Data*. Wiley. (The standard reference for ALT, degradation, and censored life-data inference.)
- Rausand, M., & Hoyland, A. (2004). *System Reliability Theory: Models, Statistical Methods, and Applications* (2nd ed.). Wiley.
- Barlow, R. E., & Proschan, F. (1975). *Statistical Theory of Reliability and Life Testing: Probability Models*. Holt, Rinehart & Winston. (Classical treatment of coherent systems, cut sets, IFR/DFR classes.)
- O'Connor, P. D. T., & Kleyner, A. (2012). *Practical Reliability Engineering* (5th ed.). Wiley.
- Modarres, M., Kaminskiy, M. P., & Krivtsov, V. (2017). *Reliability Engineering and Risk Analysis* (3rd ed.). CRC Press.
- Abernethy, R. B. (2006). *The New Weibull Handbook* (5th ed.). Dr. ReliaSoft.
- Crow, L. H. (2004). An extended reliability growth model for managing and assessing corrective actions. *RAMS Proceedings*, 73–80.
- MIL-HDBK-781 (Reliability Design Qualification and Production Acceptance Tests) and MIL-HDBK-189 (Reliability Growth Management) — U.S. DoD handbooks.
- Nelson, W. (2003). *Applied Life Data Analysis* (2nd ed.). Wiley. (Accelerated testing chapter.)
- Lawless, J. F. (2011). *Statistical Models and Methods for Lifetime Data* (2nd ed.). Wiley.
