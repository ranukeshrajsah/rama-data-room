---
title: Modeling and Simulation in Economics
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/38_INTERDISCIPLINARY_STUDIES/methodology/modeling_and_simulation.md
document_type: document
last_reviewed: 2026-11-30
---
# Modeling and Simulation in Economics

*Methodology note — Economics Master Corpus, section 38_INTERDISCIPLINARY_STUDIES/methodology*

## 1. Structural vs. reduced-form models

The foundational methodological divide in economics is between **structural** and **reduced-form** approaches. A structural model specifies the deep parameters of optimizing behavior — preferences, technology, expectations, institutions — and derives observable outcomes as equilibrium implications. A reduced-form model estimates statistical relationships between observables without modeling the underlying optimization (Wolpin 2013). The Lucas critique (Lucas 1976) motivates structural work: reduced-form coefficients are not policy-invariant because agents re-optimize when policy changes. But structural models face the inverse problem — specification search over functional forms, identification of deep parameters from limited moments, and computational cost.

The practical synthesis in modern work: structural models for counterfactuals where extrapolation is required (tax reform, pension design), reduced-form/design-based methods for evaluating programs at observed margins. **Rust (2014)** and **Heckman & Vytlacil (2007)** articulate the mapping between structural parameters and program evaluation.








## 2. Dynamic stochastic general equilibrium (DSGE)

The dominant macro modeling framework. Agents (households, firms, government, sometimes financial intermediaries) optimize intertemporally under uncertainty; equilibrium requires market clearing and rational expectations. Canonical references: Kydland & Prescott (1982) real business cycle; Christiano, Eichenbaum & Evans (2005) New Keynesian; Smets & Wouters (2007) medium-scale DSGE.

Criticisms: the "impossible trinity" of DSGE — parsimonious enough to solve, rich enough to match moments, credible enough for policy — is rarely achieved. The financial crisis exposed DSGE's weakness in modeling financial frictions and heterogeneous agents. The frontier: heterogeneous-agent New Keynesian models (Kaplan, Moll & Violante 2018), occasionally binding constraints ( Guerrieri & Iacoviello 2015), and ML-augmented solution methods.

## 3. Agent-based computational economics (ABM)

ABM simulates economies as systems of interacting heterogeneous agents — households, firms, banks — following behavioral rules rather than solving equilibrium. Originating with Schelling's segregation model and Epstein & Axtell's *Growing Artificial Societies* (1996), ABM gained prominence after 2008 as a complement to equilibrium models. Advantages: handles heterogeneity, non-equilibrium dynamics, network effects, and emergent phenomena (crashes, bubbles, cascades) that representative-agent models cannot. The **Santa Fe Institute's** work on financial markets and the **ECB/Bank of England** ABM projects demonstrate macro policy applications.

Limitations: calibration is often ad hoc (matching a few moments), validation is contested, and ABM can produce any result depending on rule specification — the "anything can happen" critique. The methodological frontier is **pattern-oriented modeling** (Grimm et al. 2005): requiring models to match multiple independent empirical patterns before trusting counterfactuals.

## 4. Computable general equilibrium (CGE)

CGE models disaggregate the economy into sectors and regions, solving for equilibrium prices and quantities under policy shocks (taxes, tariffs, climate policy). The GTAP model is the workhorse for trade and climate policy. Methodology: Social Accounting Matrices (SAMs) provide the benchmark data; the model solves for new equilibria given shocks. Strengths: economy-wide incidence analysis, distributional effects across households, multi-region trade flows. Weaknesses: static or recursive-dynamic structure misses adjustment dynamics; the "black box" critique — results depend on closure rules and elasticity assumptions; aggregation hides within-sector heterogeneity.

The methodological frontier: dynamic CGE with capital accumulation, CGE-SDG linkages, and coupling CGE with microsimulation for distributional detail.

## 5. Microsimulation

Microsimulation models individual or household units, applying policy rules and behavioral responses to microdata. Uses: tax-benefit incidence, poverty dynamics, pension systems, health care financing. The **EUROMOD** model for European tax-benefit systems and **Tax-Calculator** (US) are canonical. Strengths: distributional detail that aggregate models miss; policy counterfactuals at household level. Weaknesses: behavioral responses are typically imposed (from external estimates) rather than modeled; no equilibrium feedback unless coupled with CGE.

The **macro-micro link** — iterating between a CGE core and a microsimulation overlay — is the state of the art for distributional policy analysis (Decaluwé, Savard & Thorbecke 1999).

## 6. Machine learning vs. structural models for forecasting

The forecasting literature has been transformed by ML. Findings:

- **Makridakis et al. (2018, M4 competition)** and **Makridakis, Spiliotis & Assimakopoulos (2022, M5)**: ML methods (gradient boosting, neural networks) dominate point-forecast accuracy, especially at longer horizons.
- **Friedberg et al. (2021)** at the Federal Reserve: ML improves macroeconomic nowcasting and short-horizon forecasting.
- **Coulombe, Leroux, Stevanovic & Surprenant (2022)**: random forests outperform for Canadian GDP nowcasting.

But ML forecasts are **reduced-form**: they extrapolate historical correlations and cannot answer "what if policy changes." Structural models remain necessary for counterfactual policy analysis even where ML dominates pure prediction. The frontier: **ML-augmented structural models** — using ML to estimate policy functions inside structural models (e.g., deep-learning solutions to HJB equations), or **hybrid approaches** that combine ML forecasts with structural scenarios.

## 7. Model uncertainty and evaluation

All models are wrong; the methodological question is how to quantify and propagate uncertainty. Approaches:

- **Bayesian model averaging** over specifications.
- **Ensemble forecasting**: combining structural and ML forecasts improves robustness (Genre, Kenny, Meyler & Timmermann 2013).
- **Scenario analysis** for deep uncertainty (climate economics: Nordhaus's DICE model vs. Weitzman's dismal theorem).
- **Validation metrics**: pseudo-out-of-sample forecasting, moment matching, and the "forecast evaluation" literature (Diebold & Mariano 1995).

The deeper issue is **model risk**: the possibility that the entire modeling framework is misspecified. For policy-relevant models, the honest approach combines multiple models, reports sensitivity to assumptions, and distinguishes between "best estimate" and "plausible range."

## 8. Simulation methods beyond economics

- **Monte Carlo methods** for integrating over uncertainty (Bayesian estimation, policy simulation).
- **Agent-based models in epidemiology** (Ferguson et al. 2020 COVID modeling) influencing economic lockdown analysis.
- **System dynamics** (Forrester 1961) for long-run feedback modeling.
- **Stochastic volatility and regime-switching models** for financial and macro time series.

## 9. Additional modeling traditions worth knowing

- **Optimal growth and overlapping-generations (OLG) models**: Ramsey-Cass-Koopmans for infinite-horizon optimization; Diamond (1965) OLG for generational structure. These remain workhorses for fiscal sustainability and pension analysis.
- **Search and matching models**: Pissarides (2000), Mortensen-Pissarides for labor markets; used for unemployment dynamics, minimum-wage analysis, and matching-platform design.
- **Industrial organization structural models**: Berry-Levinsohn-Pakes (1995) demand estimation, dynamic oligopoly (Ericson & Pakes 1995), auction theory (Milgrom & Weber 1982). These estimate strategic interaction parameters that reduced-form cannot recover.
- **Input-output and social accounting**: Leontief matrices for inter-industry linkages; used for supply-chain shock analysis and environmental footprint accounting.
- **Game-theoretic mechanism design**: Myerson (1981) optimal auctions; used for spectrum allocation, procurement, and platform pricing.
- **Epidemiological-economic models (SEIR- economic hybrids)**: post-COVID literature integrates disease transmission with economic activity, revealing feedback loops between behavior and outcomes.

## 10. Model validation and the problem of overfitting

All models face the validation problem: how do we know a model is good? Economic models are validated on three criteria: (1) **empirical fit** — matching observed moments or time series; (2) **out-of-sample forecasting** — predicting data not used in calibration; (3) **counterfactual plausibility** — generating reasonable responses to shocks never observed. DSGE models are typically estimated by matching impulse responses or by Bayesian estimation on observed data; ABM by matching multiple patterns; CGE by reproducing benchmark accounts. The deeper problem is **overfitting to the past**: models calibrated to historical crises may fail in novel regimes. Ensemble approaches and model averaging mitigate this, but the fundamental tension remains — a model complex enough to capture economic reality may be too complex to trust for counterfactuals, and vice versa.

## 11. Numerical methods and computational infrastructure

Economic models are solved numerically: DSGE models via perturbation (Dynare, IRIS), value-function iteration or policy functions (Rust 1996), or machine-learning approximations of the value function; ABM via agent-level simulation; CGE via nonlinear complementarity solvers (MPSGE, GAMS); microsimulation via direct calculation. The choice of solution method affects both accuracy and speed: perturbation methods are fast but local (fail far from steady state); global methods (value iteration, projection) are robust but expensive; ML-based solvers (deep reinforcement learning, physics-informed networks) are emerging as a middle path. **Judd (1998)** provides the canonical computational-economics reference; **Rust (1996)** shows how nested fixed-point algorithms made dynamic discrete choice estimation tractable — a methodological breakthrough that enabled the structural revolution in labor and industrial organization.

## 12. Choosing the right tool

The methodological decision tree: (1) If the question is "what is the causal effect of X?" → identification strategy first, then estimation. (2) If "what would happen under policy Y?" → structural model, CGE, or simulation depending on scale and heterogeneity needs. (3) If "what will the data look like next quarter?" → ML forecasting likely best. (4) If "how do emergent phenomena arise?" → ABM. The frontier is integration: structural models with ML components, CGE with microsimulation, ABM calibrated to structural parameters, and Bayesian model averaging across frameworks. The unifying principle: match the model's complexity and assumptions to the decision it informs, and be explicit about what the model cannot tell you.
