---
title: "07 — Causal Machine Learning for Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/07_causal_ml_finance.md
document_type: document
last_reviewed: 2026-11-30
---
# 07 — Causal Machine Learning for Finance

## 7.1 Why Causal ML?

Standard machine learning optimizes **prediction**: $\hat Y = f(X)$. Causal ML optimizes **intervention**: what happens to $Y$ if we do $X = x$? This distinction is crucial for finance:

- **Prediction:** "Which stocks will go up?" → use any correlational model.
- **Causal:** "What happens to spreads if the Fed hikes?" → need causal inference.

Finance is full of causal questions: the effect of monetary policy on asset prices, the effect of a merger on stock prices, the effect of a regulation on credit supply. Causal ML provides tools to answer these questions rigorously.


## 7.2 The Causal Inference Framework

### 7.2.1 Potential outcomes and the fundamental problem

The **potential outcomes framework** (Rubin 1974; Imbens–Rubin 2015) defines causal effects via counterfactuals:

$$Y_i(1), Y_i(0) \quad \text{(outcome under treatment and control)}.$$

The **individual treatment effect** is $Y_i(1) - Y_i(0)$, but we observe only one of the two — the **fundamental problem of causal inference**. We can only estimate **average treatment effects** (ATE) or **conditional average treatment effects** (CATE).

### 7.2.2 Identification strategies

To identify causal effects, we need **exogenous variation** in the treatment. Common strategies in finance:

1. **Instrumental variables (IV):** find a variable $Z$ that affects treatment $D$ but affects outcome $Y$ only through $D$. Example: weather shocks as instruments for agricultural commodity prices.
2. **Regression discontinuity (RD):** exploit a threshold — e.g., stocks just above/below a rating cutoff.
3. **Difference-in-differences (DiD):** compare treated and control groups before/after treatment.
4. **Synthetic control:** construct a weighted combination of control units to match the treated unit's pre-treatment trajectory.
5. **Randomized controlled trials (RCTs):** rare in finance but possible in market design experiments.

### 7.2.3 The causal graph / DAG approach

**Directed acyclic graphs (DAGs)** represent causal relationships. The **backdoor criterion** (Pearl 2009) says: to identify the causal effect of $X$ on $Y$, we must block all backdoor paths (confounders) while not blocking causal paths. **Do-calculus** provides rules for determining when causal effects are identifiable from observational data.

## 7.3 Causal ML Methods

### 7.3.1 Double machine learning (DML)

**DML** (Chernozhukov et al. 2018) combines ML for nuisance functions with semiparametric estimation of causal effects:

1. Estimate $E[Y|X]$ and $E[D|X]$ using ML (random forests, gradient boosting, neural nets).
2. Compute residuals $\tilde Y = Y - \hat E[Y|X]$ and $\tilde D = D - \hat E[D|X]$.
3. Regress $\tilde Y$ on $\tilde D$ to estimate the causal effect.

DML is **robust to overfitting** in the nuisance functions and provides valid confidence intervals. It is the workhorse of modern causal ML.

### 7.3.2 Causal forests

**Causal forests** (Wager–Athey 2018) estimate CATE by growing trees that split on covariates to maximize treatment-effect heterogeneity. They are the causal analogue of random forests and are widely used in finance for heterogeneous treatment effects.

### 7.3.3 Double/debiased machine learning for time series

**Time-series causal ML** (e.g., Babii–Ghysels–Striaukas 2021) extends DML to time series with lags and leads. Key challenges: autocorrelation, non-stationarity, and dynamic treatment effects.

### 7.3.4 Causal discovery

**Causal discovery algorithms** (PC algorithm, GES, NOTEARS) learn the DAG from observational data. In finance, they can identify which variables are causes vs. effects — e.g., does credit growth cause asset prices, or vice versa?

## 7.4 Applications in Finance

### 7.4.1 Monetary policy effects

**Question:** What is the causal effect of a 25 bp rate hike on equity returns?

**Challenge:** rate hikes are endogenous — the Fed hikes when the economy is strong, so simple correlations are biased.

**Solution:** use **high-frequency identification** — FOMC announcements are quasi-random surprises; measure the surprise component of rate changes and regress asset returns on it. This is the **Romer–Romer narrative** approach or the **Gürkaynak–Sack–Swanson** high-frequency approach.

**Causal ML extension:** use causal forests to estimate **heterogeneous effects** — the effect of rate hikes on different sectors, sizes, or leverage levels.

### 7.4.2 Credit supply and lending

**Question:** What is the causal effect of bank capital requirements on lending?

**Challenge:** banks with more capital may lend more for other reasons (better management, lower risk).

**Solution:** use **regulatory discontinuities** — banks just above/below a capital threshold face different requirements; compare their lending. This is a **regression discontinuity design**.

### 7.4.3 Algorithmic trading and market impact

**Question:** What is the causal effect of a large trade on price impact?

**Challenge:** large trades may be executed when volatility is high, so observed impact is biased.

**Solution:** use **instrumental variables** — the timing of trades is quasi-random relative to price impact; or use **synthetic control** to compare similar stocks.

### 7.4.4 ESG and performance

**Question:** Do ESG investments outperform conventional investments?

**Challenge:** ESG funds may hold different stocks (quality, low volatility) for reasons unrelated to ESG.

**Solution:** use **matching** — match ESG and non-ESG funds on observable characteristics, then compare returns. Or use **difference-in-differences** — compare ESG and non-ESG funds before/after ESG adoption.

## 7.5 Worked Example: Causal Effect of QE on Bond Yields

**Question:** What is the causal effect of the Fed's QE1 ($1.7T asset purchases) on 10-year Treasury yields?

**Challenge:** QE was implemented during a crisis; yields were already falling for other reasons (flight to safety, recession).

**Solution:** **event study** — measure yield changes around QE announcement dates, controlling for other news. This is a **difference-in-differences** design: compare yield changes on announcement days vs. non-announcement days.

**Result:** QE1 compressed 10-year yields ~90 bp (Gagnon et al. 2011). This is the **causal effect** of QE, not just correlation.

**Causal ML extension:** use causal forests to estimate **heterogeneous effects** — the effect of QE on different maturities, sectors, or credit ratings.

## 7.6 Limitations and Challenges

1. **Unobserved confounders:** causal inference requires no unobserved confounders — hard to verify in finance.
2. **Dynamic treatment effects:** treatments have lagged and persistent effects; standard methods assume static effects.
3. **Non-stationarity:** financial relationships change over time; causal effects estimated on one period may not apply to another.
4. **Data requirements:** causal methods need large samples and rich covariates.
5. **Interpretation:** causal effects are model-dependent; different identification strategies can give different answers.

## 7.7 References

- Imbens, G. W. and Rubin, D. B. (2015), *Causal Inference in Statistics, Social, and Biomedical Sciences*, Cambridge UP.
- Chernozhukov, V. et al. (2018), "Double/Debiased Machine Learning for Treatment and Structural Parameters," *Econometrics Journal* 21(1).
- Wager, S. and Athey, S. (2018), "Estimation and Inference of Heterogeneous Treatment Effects Using Random Forests," *JASA* 113(523).
- Pearl, J. (2009), *Causality: Models, Reasoning, and Inference*, 2nd ed., Cambridge UP.
- Babii, A., Ghysels, E., and Striaukas, J. (2021), "Causal Factor Model Estimation with Double Machine Learning," *Journal of Econometrics* 221(2).
- Athey, S. and Imbens, G. W. (2017), "The State of Applied Econometrics: Causality and Policy Evaluation," *Journal of Economic Perspectives* 31(2).
