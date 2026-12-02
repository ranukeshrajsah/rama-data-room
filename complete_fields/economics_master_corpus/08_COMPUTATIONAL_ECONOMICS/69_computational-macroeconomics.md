---
domain_id: 69
title: Computational Macroeconomics
department: Computational Economics
status: DRAFT COMPLETE
agent: econometrics-research-agent
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/08_COMPUTATIONAL_ECONOMICS/69_computational-macroeconomics.md
document_type: document
last_reviewed: 2026-11-24
---

# Computational Macroeconomics


## 1. Definition, Scope, and Boundaries

Computational macroeconomics is the use of computational methods to analyze macroeconomic questions — solving dynamic stochastic general equilibrium (DSGE) models, estimating structural parameters, simulating counterfactuals, and forecasting. This treatise covers DSGE model solution methods (perturbation, projection, time iteration), estimation (Bayesian methods, simulated method of moments), and applications (monetary policy, fiscal policy, financial crises). It does not cover the economic theory of DSGE models (that appears in macroeconomics treatises) but focuses on the computational machinery. The central problem is that DSGE models are complex nonlinear dynamic systems — solving them requires sophisticated numerical methods.

## 2. Historical Origins

Computational macroeconomics emerged from the rational expectations revolution (1970s) — Kydland–Prescott (1982) introduced DSGE modeling, and Lucas (1972) emphasized the need for microfounded models. The computational breakthrough came with the development of solution methods for nonlinear rational expectations models — perturbation methods (Uhlig 1999), projection methods (Judd), and time iteration. The 2000s brought the proliferation of DSGE models for policy analysis — Smets–Wouters (2007) became the standard for monetary policy. The 2010s saw the integration with Bayesian estimation (Dynare, IRIS) and the proliferation of open-source tools. Today, DSGE models are standard tools for central bank forecasting and policy analysis — used by the Fed (FRB/US model), ECB (NAWM), and Bank of England for scenario analysis and forecast fan charts.

## 3. Core Concepts and Terminology

DSGE model; dynamic stochastic general equilibrium; rational expectations; perturbation methods; projection methods; time iteration; value function iteration; policy function iteration; calibration; estimation (Bayesian, SMM, GMM); impulse response functions; forecast error variance decomposition; monetary policy rules; fiscal policy rules; financial frictions; occasionally binding constraints; heterogeneous agents; solution accuracy; convergence.

## 4. Philosophical and Methodological Foundations

DSGE models rest on the **rational expectations** hypothesis: agents form expectations consistent with the model — they know the model and use it to forecast. This contrasts with **adaptive expectations** (agents learn from past data) and **bounded rationality** (agents have limited cognitive capacity).

Key philosophical commitments:
- **Microfoundations:** macro relationships derive from optimizing behavior of households and firms.
- **Equilibrium:** markets clear; agents optimize; expectations are rational.
- **Stochastic shocks:** uncertainty drives fluctuations — technology, preference, monetary policy shocks.

The **Lucas critique** (1976) emphasized that policy changes alter the very relationships being estimated — DSGE models address this by deriving policy responses from microfounded optimization.

## 5. Mathematical and Statistical Foundations

**DSGE model structure:** households maximize utility, firms maximize profits, markets clear, agents have rational expectations. The model is a system of nonlinear difference equations.

**Perturbation methods:** linearize the model around the steady state, solve the linear system, then add higher-order terms. Uhlig's method (1999) is the standard — solves the linearized system using generalized Schur decomposition.

**Projection methods:** approximate the policy function with basis functions (Chebyshev polynomials, splines) and solve for coefficients that satisfy the equilibrium conditions.

**Time iteration:** iterate on the value function or policy function until convergence — simple but can be slow.

**Value function iteration:** Bellman equation V(s) = max_a [u(a,s) + βV(s'(a,s))] — iterates on value function.

**Policy function iteration:** iterates on policy function directly — faster than value function iteration for some problems.

**Estimation:** Bayesian methods (MCMC, variational inference) or frequentist methods (SMM, GMM) — estimate structural parameters from data.

## 6. Core Principles

1. **Microfoundations are essential:** macro relationships must derive from optimizing behavior.
2. **Rational expectations are central:** agents form expectations consistent with the model.
3. **Stochastic shocks drive fluctuations:** technology, preference, monetary policy shocks generate business cycles.
4. **Policy rules matter:** monetary and fiscal policy rules affect equilibrium outcomes.
5. **Solution accuracy is critical:** numerical approximations must be accurate — check convergence and accuracy.

## 7. Foundational Theories

- **Kydland–Prescott (1982):** foundational DSGE model — Nobel Prize 2004.
- **Lucas critique (1976):** policy changes alter relationships — foundation of microfounded modeling.
- **Smets–Wouters (2007):** standard DSGE model for monetary policy — widely used by central banks.
- **Christiano–Eichenbaum–Evans (2005):** DSGE model with financial frictions.
- **Rare disasters (Rietz, Barro):** DSGE models with fat-tailed shocks — alternative to Gaussian shocks.
- **Heterogeneous agent DSGE:** multiple household types — addresses representative agent critique.

## 8. Advanced and Contemporary Developments

- **Bayesian estimation:** MCMC, variational inference — standard for DSGE estimation.
- **Nonlinear solution methods:** projection, time iteration — handle occasionally binding constraints.
- **Heterogeneous agent DSGE:** multiple household types — addresses representative agent critique.
- **Financial frictions:** credit constraints, financial accelerators — foundation of crisis models.
- **Fiscal policy:** government spending, taxes, debt — foundation of fiscal DSGE models.
- **Open economy DSGE:** trade, exchange rates, capital flows — foundation of international macro.
- **Machine learning DSGE:** neural networks for solution and estimation — frontier of computational macro.

## 9. Models, Assumptions, and Frameworks

The **basic DSGE model** assumes: representative household; representative firm; perfect competition; rational expectations; stochastic shocks; market clearing.

The **monetary DSGE model** adds: central bank with Taylor rule; nominal rigidities; money demand.

The **fiscal DSGE model** adds: government spending; taxes; debt; fiscal rules.

The **financial DSGE model** adds: financial frictions; credit constraints; banking sector.

The **open economy DSGE model** adds: trade; exchange rates; capital flows; international borrowing/lending.

The **heterogeneous agent DSGE model** adds: multiple household types; income distributions; distributional effects.

## 10. Formal Derivations

**DSGE equilibrium conditions:** system of nonlinear equations — households' Euler equation, firms' FOCs, market clearing, resource constraint.

**Perturbation method:** linearize around steady state → solve linear system → add higher-order terms. Uhlig's method uses generalized Schur decomposition for stable solution.

**Projection method:** approximate policy function g(s) ≈ Σ φ_j(s)·c_j — solve for coefficients c_j that satisfy equilibrium conditions.

**Value function iteration:** V_{n+1}(s) = max_a [u(a,s) + βV_n(s'(a,s))] — iterates until convergence.

**Policy function iteration:** g_{n+1}(s) = argmax_a [u(a,s) + βV_n(s'(a,s))] — iterates on policy function.

**Bayesian estimation:** posterior p(θ|y) ∝ p(y|θ)p(θ) — estimate parameters via MCMC or variational inference. The Smets–Wouters model estimated on postwar US data illustrates the approach: priors discipline the posterior, and the resulting parameter estimates feed into policy analysis.

**Occasionally binding constraints:** when constraints bind only sometimes (zero lower bound on interest rates, borrowing constraints), perturbation methods fail; projection or piecewise-linear methods handle the nonlinearity — a key advance for analyzing liquidity traps and financial crises.

**Impulse response functions:** trace the dynamic response of variables to a one-standard-deviation shock — the primary diagnostic for DSGE models; compared against VAR-based empirical IRFs for validation.

**Forecast error variance decomposition:** attributes forecast error variance to different shocks — measures the relative importance of technology, monetary policy, and other shocks in driving fluctuations.

## 11. Empirical Evidence

DSGE models are validated through: (i) fit to data (impulse responses, forecast accuracy); (ii) comparison with alternative models (VAR, BVAR); (iii) sensitivity analysis. Evidence on fit: DSGE models fit macro data reasonably but miss some features (fat tails, volatility clustering) — standard Gaussian-shock models underpredict crisis frequency, motivating rare-disaster and stochastic-volatility extensions. Evidence on forecasting: DSGE models are competitive with VARs but not always better — the Smets–Wouters model was competitive at the time of publication, but subsequent evaluations show mixed results, and judgmental forecasts often outperform mechanical DSGE forecasts at short horizons. Evidence on policy: DSGE models have been used for monetary policy analysis — with mixed success; their counterfactual policy experiments are only as credible as their assumptions about expectations and equilibrium. The model-comparison literature (Del Negro–Schorfheide, An–Schorfheide) uses Bayesian marginal likelihoods to compare DSGE variants — a formal approach to model selection that has become standard practice.

## 12. Research Methods and Measurement

DSGE modeling requires: (i) model specification (households, firms, government, central bank); (ii) calibration or estimation (parameters from data); (iii) solution (numerical methods); (iv) simulation (impulse responses, forecasts); (v) validation (fit to data). Data sources: national accounts, price indices, financial data. Key challenges: model complexity, parameter uncertainty, and the gap between model assumptions and reality. The estimation step is typically Bayesian — priors on deep parameters (Calvo pricing probabilities, habit persistence, monetary policy coefficients) discipline the posterior and prevent overfitting to the likelihood.

## 13. Historical Case Studies

- **Kydland–Prescott (1982):** foundational DSGE model — Nobel Prize 2004.
- **Smets–Wouters (2007):** standard DSGE model for monetary policy — used by central banks.
- **Christiano–Eichenbaum–Evans (2005):** DSGE model with financial frictions — foundation of crisis models.
- **Gertler–Karadi (2011):** DSGE model with financial accelerator — foundation of monetary DSGE.
- **Rare disasters (Barro 2006):** DSGE models with fat-tailed shocks — alternative to Gaussian shocks.

## 14. Contemporary Applications

DSGE models are standard tools for central bank forecasting and policy analysis. They are used for: monetary policy (interest rates, quantitative easing), fiscal policy (stimulus, austerity), financial stability (crisis prediction, stress testing), and international macro (exchange rates, capital flows). Modern extensions: heterogeneous agent DSGE, financial frictions, and machine learning integration. Central banks maintain suites of DSGE models — medium-scale New Keynesian models for policy analysis, large-scale models for forecasting, and specialized models for financial stability — each serving different purposes.

## 15. Institutions, Policies, and Real-World Systems

Central banks (Fed, ECB, BoE) use DSGE models for forecasting and policy analysis. International organizations (IMF, BIS) use DSGE for global analysis. Academic research uses DSGE for structural analysis. The proliferation of open-source tools (Dynare, IRIS, CompEcon) has democratized DSGE modeling.

## 16. Competing Schools and Disagreements

- **Rational vs. adaptive expectations:** whether agents form expectations consistent with the model or learn from data.
- **Representative agent vs. heterogeneous agents:** whether to model a single agent or heterogeneous agents.
- **Equilibrium vs. disequilibrium:** whether markets always clear or can be stuck in disequilibrium.
- **DSGE vs. VAR:** whether to use structural DSGE models or reduced-form VARs.
- **Microfounded vs. reduced-form:** whether to derive macro relationships from microfoundations or estimate them directly.
- **Gaussian vs. fat-tailed shocks:** whether to use Gaussian innovations or heavy-tailed distributions (rare disasters, stochastic volatility) — the choice materially affects crisis probability and welfare calculations.
- **Rational vs. behavioral expectations:** whether agents form model-consistent expectations or use heuristics — the "behavioral DSGE" literature (Farhi–Gabaix, Angeletos) explores departures from rationality.

## 17. Limitations, Criticisms, and Open Problems

- **Strong assumptions:** rational expectations, representative agent, perfect competition — DSGE models are stylized.
- **Missing features:** fat tails, volatility clustering, financial frictions — standard DSGE models miss these.
- **Parameter uncertainty:** parameters are estimated but uncertainty is hard to quantify.
- **Lucas critique:** even DSGE models may not capture policy changes — the critique applies to all models.
- **Open problems:** heterogeneous agent DSGE; nonlinear solution methods for large models; integration with machine learning (neural-network solution and estimation); validation against data; uncertainty quantification for policy experiments; combining DSGE with agent-based or network models; and the treatment of financial crises (rare events poorly captured by linearized models).

## 18. Interdisciplinary Connections

DSGE connects to economics (general equilibrium theory, rational expectations, New Keynesian economics), mathematics (dynamic optimization, differential equations, fixed-point theory), computer science (numerical methods, machine learning, probabilistic programming), and statistics (Bayesian estimation, state-space models). The integration with machine learning connects to neural networks and automatic differentiation; financial frictions connect to finance and banking theory; heterogeneous agent models connect to inequality economics and computational methods for high-dimensional heterogeneity.

## 19. Future Research

Frontiers: heterogeneous agent DSGE; nonlinear solution methods; machine learning DSGE; integration with agent-based models; validation against data; uncertainty quantification; and the integration with big data. The DSGE paradigm continues to evolve — increasingly heterogeneous, nonlinear, and data-driven.

A further frontier is the **integration of DSGE with heterogeneous agents and financial detail**: the representative-agent critique has driven "HANK" (Heterogeneous Agent New Keynesian) models — DSGE models with multiple household types differing in income, wealth, and liquidity — which generate realistic distributional effects of monetary policy (the poor benefit more from stimulus because they are liquidity-constrained). Combined with financial-friction modules (banking sectors, credit constraints), these models address the two biggest critiques of standard DSGE: representative agents and frictionless finance. Another frontier is **machine-learning DSGE**: neural networks that learn the policy function directly, bypassing perturbation or projection — promising for models too complex for traditional solution methods.

The DSGE solution methods deserve closer examination because they reveal the computational cost of microfoundations. The perturbation approach — linearize around steady state, solve the linear rational-expectations system, add higher-order terms — is fast enough for estimation (thousands of likelihood evaluations) but only accurate near the steady state; large shocks (financial crises, policy regime changes) push the economy outside the perturbation's valid region. Projection methods — approximate the policy function globally with basis functions — handle large shocks but are computationally expensive and suffer the curse of dimensionality as the state space grows. Time iteration — iterate on the value function — is simple and robust but slow and can fail to converge for models with many states. The practical solution is a hierarchy: perturbation for estimation, projection for accuracy checks, and time iteration for validation — a workflow that has become standard in DSGE practice. The estimation step adds another layer: Bayesian MCMC requires solving the model thousands of times, so the solution method must be fast enough for the estimation algorithm — which is why perturbation methods dominate estimation even when projection would be more accurate.

A practical note on DSGE practice is worth adding: the workflow typically involves model specification (households, firms, government, central bank), calibration or Bayesian estimation (parameters from data), solution (perturbation or projection), and simulation (impulse responses, forecasts). Software like Dynare, IRIS, and CompEcon automate much of this. The key methodological choice is the model's complexity — simple RBC models are transparent but miss nominal rigidities; medium-scale NK models add price stickiness and monetary policy; large-scale models add multiple sectors, households, and frictions. The choice of shocks — technology, preference, monetary policy, fiscal — determines what the model can explain. These choices are not merely technical; they embed economic assumptions about behavior and institutions that drive all results.

## 20. Synthesis

Computational macroeconomics is the discipline of solving and estimating dynamic stochastic general equilibrium models — microfounded models of the macroeconomy with rational expectations and stochastic shocks. Its central contribution is the recognition that macroeconomic relationships must derive from optimizing behavior — the Lucas critique's lesson. Its central limitation is the strong assumptions required — rational expectations, representative agent, perfect competition — which abstract from the heterogeneity, frictions, and complexity of real economies. The modern DSGE practitioner's craft lies in choosing appropriate assumptions, solving models accurately, estimating parameters carefully, and recognizing that DSGE models are tools for thought, not oracles — all results require interpretation and validation.

## Extended Analysis

### From RBC to New Keynesian: The Model Architecture

The canonical DSGE model's architecture reflects forty years of refinement. The Real Business Cycle core (Kydland–Prescott) established the template: infinitely-lived representative households maximize intertemporal utility subject to budget constraints; firms maximize profits with Cobb–Douglas production; a social planner or competitive equilibrium determines allocation; and technology shocks drive fluctuations. Its key insight — that technology shocks alone could generate realistic business-cycle volatility — was later challenged by the finding that technology shocks account for too little of output variance and too little of hours-worked volatility, motivating nominal and real rigidities. The New Keynesian synthesis added sticky prices (Calvo pricing: firms adjust prices with probability 1−θ each period), sticky wages, and a monetary-policy rule (Taylor principle: interest rates respond to inflation and output gaps) — together producing the hump-shaped impulse responses to monetary shocks that match VAR evidence. Modern medium-scale models add capital adjustment costs, investment adjustment frictions (time-to-build, convex costs), habit formation in consumption, and variable capital utilization; large-scale models (Smets–Wouters) add dozens of parameters estimated on postwar U.S. data and become the workhorse for policy counterfactuals at central banks.

### Estimation: Bayesian MCMC as the Standard

DSGE estimation is dominated by Bayesian methods because the models are highly nonlinear and the parameter space is high-dimensional. The workflow: specify priors (often calibrated to plausible ranges rather than estimated), compute the likelihood by solving the model and evaluating the probability of observed data given parameters, and use Markov Chain Monte Carlo (Metropolis–Hastings or Hamiltonian Monte Carlo variants) to sample the posterior distribution. Software platforms — Dynare, IRIS Toolbox, and custom MATLAB/Python code — automate model solution and estimation. The output is a posterior distribution over parameters and, crucially, a measure of fit: does the model reproduce the data's key moments (volatility, autocorrelation, cross-correlations)? The Smets–Wouters model became influential precisely because it fit postwar U.S. data well across many moments simultaneously, though critics note that moment-matching is not the same as structural identification — different parameter combinations can produce similar fits.

### The HANK Revolution and the Heterogeneity Frontier

The representative-agent assumption — one household type optimizing on behalf of everyone — is DSGE's most criticized feature, and the field's most active frontier is dismantling it. HANK (Heterogeneous-Agent New Keynesian) models distinguish households by income, wealth, and liquidity constraints: some hold liquid assets and smooth consumption; others are hand-to-mouth and consume their current income. This heterogeneity transforms monetary-policy analysis: stimulus benefits the liquidity-constrained (who spend each dollar) more than the wealthy (who save it), so the aggregate consumption response is larger than representative-agent models predict. Kaplan–Moll and Kaplan–Violante showed that even a modest fraction of hand-to-mouth households (around 25–30% of the population) can double the consumption response to monetary policy. Combined with financial-friction modules — banks with leverage constraints, credit spreads, occasionally binding constraints — HANK models address the two critiques that mattered most in the 2008 crisis: representative agents and frictionless finance. The computational cost is severe — heterogeneous-agent models require tracking distributions over idiosyncratic states, making them far slower to solve than representative-agent models — but the behavioral realism gained is considered worth the expense for policy analysis.
