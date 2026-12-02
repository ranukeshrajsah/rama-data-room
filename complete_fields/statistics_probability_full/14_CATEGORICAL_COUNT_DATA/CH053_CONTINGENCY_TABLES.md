---
domain_id: STAT-14-053
title: Contingency Tables, Categorical Association, and Log-Linear Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [contingency table, chi-square test, odds ratio, log-linear model, association, exact test, sparse table, survey-weighted]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/14_CATEGORICAL_COUNT_DATA/CH053_CONTINGENCY_TABLES.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Contingency Tables, Categorical Association, and Log-Linear Models

## Abstract

Categorical data — outcomes that take values in a finite set — require a statistical toolkit distinct from continuous-data methods. This chapter covers the foundations: two-way and multi-way contingency tables, measures of association (chi-square statistic, odds ratio, risk ratio, Cramér's V, Goodman–Kruskal lambda), the chi-square test of independence and its assumptions, Fisher's exact test for small tables, the log-linear model as the natural regression framework for categorical counts, handling of sparse and zero cells, and the complications introduced by survey weights and complex sampling. We distinguish the test of independence (a statement about the population) from measures of association (a statement about effect size), and we emphasize that statistical significance is not the same as practical importance. The chapter is a prerequisite for the regression chapters on categorical outcomes that follow.

## Keywords

contingency table · chi-square · odds ratio · risk ratio · log-linear model · Fisher's exact test · association · sparse table · survey weights · categorical data

## 1. Categorical Data Structures

Categorical variables take values in finite sets. The four levels of measurement (nominal, ordinal, interval, ratio — see the descriptive data part) determine which analyses are appropriate:

- **Nominal**: unordered categories (blood type, ethnicity, treatment arm). Association measures must be symmetric; no ordering can be exploited.
- **Ordinal**: ordered categories (mild/moderate/severe; low/medium/high). Ordinal structure allows more powerful tests and models (e.g., ordinal logistic regression, next chapter).
- **Interval/ratio**: treated as continuous; not the focus here.

A **contingency table** cross-classifies observations by two or more categorical variables. A two-way table with $r$ rows and $c$ columns has cell counts $n_{ij}$, row margins $n_{i\cdot}$, column margins $n_{\cdot j}$, and total $n$. Multi-way tables extend this to three or more dimensions.

## 2. Measures of Association

### 2.1 The chi-square statistic

The **Pearson chi-square statistic** for a two-way table tests independence:

$$\chi^2 = \sum_{i=1}^{r}\sum_{j=1}^{c} \frac{(n_{ij} - e_{ij})^2}{e_{ij}}, \qquad e_{ij} = \frac{n_{i\cdot} n_{\cdot j}}{n},$$

where $e_{ij}$ is the expected count under independence. Under $H_0$ (independence) and for large enough expected counts, $\chi^2 \sim \chi^2_{(r-1)(c-1)}$. The statistic measures *departure from independence* but not its direction or magnitude in interpretable units.

### 2.2 Odds ratio and risk ratio

For a 2×2 table

$$\begin{array}{c|cc} & Y=1 & Y=0 \\ \hline X=1 & a & b \\ X=0 & c & d \end{array},$$

the **odds ratio** is

$$\text{OR} = \frac{a/b}{c/d} = \frac{ad}{bc} = \frac{P(Y=1 \mid X=1)/P(Y=0 \mid X=1)}{P(Y=1 \mid X=0)/P(Y=0 \mid X=0)}.$$

The OR measures the multiplicative change in odds of $Y=1$ when $X$ goes from 0 to 1. $\text{OR} = 1$ means no association; $\text{OR} > 1$ means $X=1$ is associated with higher odds of $Y=1$; $\text{OR} < 1$ the reverse. The OR is symmetric in rows and columns and is the natural effect measure for case-control studies.

The **risk ratio** (relative risk) is

$$\text{RR} = \frac{P(Y=1 \mid X=1)}{P(Y=1 \mid X=0)} = \frac{a/(a+b)}{c/(c+d)},$$

which measures the multiplicative change in *risk* (probability) rather than odds. RR is more interpretable than OR for cohort studies but cannot be estimated from case-control data (where the marginal probabilities of $Y$ are not estimable).

**OR vs. RR**: when the outcome is rare ($P(Y=1) < 0.1$), OR ≈ RR. When the outcome is common, OR exaggerates the RR — a common source of misinterpretation in medical literature.

### 2.3 Other measures

- **Cramér's V**: $V = \sqrt{\chi^2 / (n \cdot \min(r-1, c-1))}$, a normalized measure in $[0, 1]$ for association strength.
- **Goodman–Kruskal lambda**: measures proportional reduction in error when predicting one variable from the other; asymmetric.
- **Phi coefficient**: for 2×2 tables, $\phi = \sqrt{\chi^2/n}$, equivalent to the Pearson correlation of the binary variables.

## 3. The Chi-Square Test of Independence

### 3.1 Assumptions and validity

The chi-square test requires:

1. **Independence** of observations (each observation contributes to exactly one cell).
2. **Adequate expected counts**: the standard rule is that no more than 20% of cells should have $e_{ij} < 5$ and no cell should have $e_{ij} < 1$. For smaller expected counts, the chi-square approximation is unreliable.
3. **Fixed margins** (for the exact test) or **random sampling** (for the asymptotic test).

When expected counts are small, **Fisher's exact test** is preferred: it computes the exact probability of the observed table (and more extreme tables) under the null of independence, conditional on the margins, using the hypergeometric distribution. For a 2×2 table, the probability of the observed table under independence is

$$P(a) = \frac{\binom{a+b}{a}\binom{c+d}{c}\binom{a+c}{a}\binom{b+d}{b}}{\binom{n}{a+c}}.$$

Fisher's exact test is computationally feasible for small tables but becomes expensive for large ones; for large sparse tables, Monte Carlo or asymptotic approximations are used.

### 3.2 Worked example: 2×2 table

Suppose we observe:

$$\begin{array}{c|cc} & \text{Disease} & \text{No disease} \\ \hline \text{Exposed} & 30 & 70 \\ \text{Unexposed} & 10 & 90 \end{array}$$

$n = 200$. Expected counts: $e_{11} = 40 \cdot 100 / 200 = 20$, $e_{12} = 40 \cdot 100/200 = 20$, $e_{13}$... let me be careful: row margins are 100 (exposed) and 100 (unexposed); column margins are 40 (disease) and 160 (no disease). Expected: $e_{11} = 100 \cdot 40/200 = 20$, $e_{12} = 100 \cdot 160/200 = 80$, $e_{21} = 20$, $e_{22} = 80$.

$\chi^2 = (30-20)^2/20 + (70-80)^2/80 + (10-20)^2/20 + (90-80)^2/80 = 5 + 1.25 + 5 + 1.25 = 12.5$.

With 1 degree of freedom, $p < 0.001$ — strong evidence against independence.

OR $= (30 \cdot 90)/(70 \cdot 10) = 2700/700 \approx 3.86$.
RR $= (30/100)/(10/100) = 3.0$.

The OR (3.86) exceeds the RR (3.0) because the outcome is not rare ($P(\text{disease}) = 0.2$). Both indicate exposed individuals have ~3–4× the risk/odds of disease.

### 3.3 Multiple comparisons and multiplicity

When many contingency tables are tested (e.g., gene-by-gene association scans), the family-wise error rate must be controlled. Bonferroni correction ($\alpha / m$) is conservative; FDR-controlling procedures (Benjamini–Hochberg) are standard in high-dimensional settings. See the multiple testing chapter in Part VI.

## 4. Log-Linear Models

### 4.1 The log-linear framework

Log-linear models treat the cell counts as Poisson (or multinomial) random variables and model the log of the expected count as a linear function of categorical predictors. For a two-way table, the **independence model** is

$$\log E[n_{ij}] = \alpha + \beta_i + \gamma_j,$$

where $\alpha$ is the grand mean, $\beta_i$ the row effect, and $\gamma_j$ the column effect. The **saturated model** adds the interaction term $\delta_{ij}$:

$$\log E[n_{ij}] = \alpha + \beta_i + \gamma_j + \delta_{ij}.$$

The saturated model fits the observed counts exactly (up to the Poisson/multinomial constraint) and has $(r-1)(c-1)$ interaction degrees of freedom. The independence model is the null; the saturated model is the alternative.

### 4.2 Association measures from log-linear models

The interaction parameters $\delta_{ij}$ are log-odds ratios (or log-risk ratios, depending on the sampling scheme). For a 2×2 table, the single interaction parameter is $\log(\text{OR})$. For larger tables, the interaction structure can be decomposed into main effects, two-way interactions, and higher-order interactions.

### 4.3 Multi-way tables and conditional independence

For three-way tables, log-linear models can test **conditional independence**: e.g., whether $X$ and $Y$ are independent given $Z$ corresponds to the model $\log E[n_{ijk}] = \alpha + \beta_i + \gamma_j + \delta_k + \eta_{ik} + \theta_{jk}$ (no $X$–$Y$ interaction given $Z$). This is the categorical analog of regression adjustment.

### 4.4 Log-linear vs. logistic regression

Log-linear models treat all variables symmetrically (all are responses); logistic regression treats one variable as the outcome and the others as predictors. For a 2×2 table, the two approaches give the same odds ratio but different interpretations. Log-linear models are natural for exploratory analysis of multi-way tables; logistic regression is natural for predictive/explanatory modeling with a designated outcome.

## 5. Sparse Tables and Zero Cells

### 5.1 The sparse table problem

When the table has many cells relative to the sample size, expected counts are small and the chi-square approximation fails. This is common in:

- High-dimensional categorical data (many variables or levels).
- Rare outcomes (case-control studies with rare diseases).
- Multi-way tables (the number of cells grows exponentially with dimension).

### 5.2 Remedies

- **Collapse categories**: merge rare categories to increase expected counts.
- **Exact tests**: Fisher's exact test for 2×2; Monte Carlo exact tests for larger tables.
- **Bayesian methods**: place priors on cell probabilities (e.g., Dirichlet-multinomial) to regularize sparse estimates.
- **Log-linear with regularization**: penalized likelihood or Bayesian shrinkage for interaction terms.
- **Firth's correction**: for logistic regression with separation (see next chapter).

### 5.3 Structural vs. sampling zeros

A zero cell can be **structural** (impossible by design, e.g., "male pregnancy") or **sampling** (possible but not observed). Structural zeros must be modeled explicitly (the cell is excluded from the sample space); sampling zeros are handled by the models above. Confusing the two leads to biased estimates.

## 6. Survey-Weighted Contingency Tables

When data come from complex surveys (stratified, clustered, unequal probability sampling), the cell counts must be weighted. The **survey-weighted chi-square statistic** uses weighted counts $\hat n_{ij} = \sum_k w_k \mathbf{1}\{\text{obs } k \text{ in cell } (i,j)\}$ and a design-based variance estimator that accounts for the sampling design. Ignoring weights or treating weighted counts as unweighted leads to incorrect standard errors and invalid tests. Software: R's `survey` package, Stata's `svy:` prefix, SAS's `PROC SURVEYFREQ`.

## 7. Multi-Way Tables: A Worked Example of Conditional Independence

Consider a three-way table cross-classifying patients by treatment ($T$: drug/placebo), recovery ($R$: yes/no), and severity ($S$: mild/severe). The question: does treatment affect recovery *within* severity strata, or only through severity?

Under the model $\log E[n_{ijk}] = \alpha + \beta_i^T + \beta_j^R + \beta_k^S + \eta_{ik}^{TR} + \theta_{jk}^{RS}$ (no $T$–$R$ interaction given $S$), the $T$ and $R$ variables are conditionally independent given $S$ — treatment has no direct effect on recovery within severity levels. Testing this hypothesis is a **likelihood ratio test** comparing this model to the saturated model. The deviance difference is chi-square with degrees of freedom equal to the number of dropped interaction parameters.

The interpretation parallels regression adjustment: if the conditional independence model fits, the apparent treatment–recovery association in the marginal table is entirely explained by severity (a confounder). If it does not fit, there is a direct treatment effect within severity strata — but it could still be confounded by unmeasured variables. Log-linear models thus provide a formal framework for the kind of stratified analysis that epidemiologists perform manually.

### 7.1 The role of the sampling scheme

Log-linear models can be fit under different sampling schemes, and the interpretation of parameters depends on which margins are fixed:

- **Multinomial sampling** (total $n$ fixed): all parameters are log-probabilities; the model describes the joint distribution.
- **Poisson sampling** (each cell count independent Poisson): same likelihood as multinomial up to a constant; parameters are log-rates.
- **Product-multinomial sampling** (row or column margins fixed): parameters are log-odds ratios; this is the setting where logistic regression and log-linear models coincide.

The choice of sampling scheme affects which parameters are estimable and how they are interpreted, but the fitted values and goodness-of-fit tests are the same across schemes for the same model.

## 8. Bayesian Categorical Analysis

For sparse tables, Bayesian methods provide a principled alternative to asymptotic chi-square tests. Placing a Dirichlet prior on the cell probabilities,

$$p \sim \text{Dirichlet}(\alpha_1, \ldots, \alpha_K), \qquad n \mid p \sim \text{Multinomial}(n, p),$$

gives the posterior $p \mid n \sim \text{Dirichlet}(\alpha_1 + n_1, \ldots, \alpha_K + n_K)$. The posterior mean shrinks cell proportions toward the prior mean, which is especially useful when some cells have zero counts. For testing independence, one can compute the posterior probability that the odds ratio equals 1, or use Bayes factors to compare independence vs. association models. Bayesian methods are particularly attractive for small samples and sparse tables where asymptotic approximations fail.

## 9. Beyond Two-Way Tables: Log-Linear as a General Framework

Log-linear models are the most general framework for categorical data analysis. They can handle:

- **Multi-way tables**: any number of categorical variables.
- **Continuous covariates**: by discretizing or by including them as offsets.
- **Longitudinal categorical data**: by including time as a factor.
- **Missing data**: by treating missingness as another categorical variable.

The log-linear model is the categorical-data analog of the linear model: it provides a unified framework for testing independence, modeling association, and adjusting for covariates. The key difference is that all variables are treated symmetrically — there is no designated "outcome" unless one is chosen for interpretation.

## 10. Association Measures for Ordinal Data

When both variables are ordinal, the chi-square test ignores the ordering and measures of association like Cramér's V treat categories as unordered. Ordinal association measures exploit the ordering:

- **Spearman's rank correlation** $\rho_s$: Pearson correlation of the ranks; measures monotonic association. Appropriate for ordinal data treated as ranks.
- **Kendall's tau** $\tau$: proportion of concordant minus discordant pairs; robust to outliers and more interpretable than $\rho_s$ for small samples.
- **Goodman–Kruskal gamma** $\gamma$: $(P_{conc} - P_{disc})/(P_{conc} + P_{disc})$; measures association conditional on the pair being comparable (neither tied). More powerful than tau for ordinal data with many ties.
- **Somers' D**: asymmetric version of gamma; measures how well one variable predicts the other.

For a 2×2 ordinal table, all these measures reduce to simple functions of the cell counts. For larger ordinal tables, they provide more powerful tests of trend than the chi-square test of independence, which is why ordinal logistic regression (next chapter) is preferred when one variable is ordinal and the other is a predictor.

### 10.1 Trend tests for ordinal tables

When one or both variables are ordinal, the chi-square test of independence ignores the ordering and can lack power. **Cochran–Armitage trend test** is the standard for a 2×K table with an ordinal row variable; **linear-by-linear association test** generalizes to r×c ordinal tables. These tests assign scores to the ordinal categories and test for a linear trend in the association — more powerful than chi-square when the association is monotone. For a 2×2 table, the trend test reduces to a test of the correlation between the binary variables.

## 11. Exploratory Techniques: Correspondence Analysis and Mosaic Displays

Before formal modeling, exploratory analysis of contingency tables benefits from visualization. **Correspondence analysis** is the categorical analog of PCA: it represents rows and columns of a table as points in a low-dimensional space such that distances reflect chi-square distances between profiles. A two-way table can be visualized as a biplot where row and column points that are close together indicate strong association. **Mosaic displays** show the table as a set of nested rectangles whose areas are proportional to cell counts; the pattern of shading reveals departures from independence at a glance. Both are exploratory tools — they suggest hypotheses but do not test them — and they complement the formal chi-square and log-linear analyses described above.

### 11.1 Fitting log-linear models: iterative proportional fitting

Log-linear models are typically fit by **iterative proportional fitting (IPF)**, also known as the RAS algorithm or iterative scaling. IPF adjusts the fitted values iteratively so that they match the observed marginal totals (or the sufficient statistics of the model). For the independence model, IPF converges to the expected counts $e_{ij} = n_{i\cdot}n_{\cdot j}/n$ in one step; for models with interactions, it iterates until convergence. IPF is computationally efficient and handles sparse tables gracefully because it never requires inverting large matrices. Maximum likelihood estimation via Newton–Raphson is an alternative for small tables but can be unstable for sparse data.

### 11.2 Graphical models for categorical data

Log-linear models are a special case of **graphical models** (Markov random fields) for categorical variables. In a decomposable log-linear model, the interaction structure corresponds to a graph: variables are nodes, and edges indicate direct interactions. The **junction tree algorithm** enables efficient inference in decomposable models by exploiting the graph structure. For non-decomposable models, MCMC or variational methods are used. Graphical models provide a unified framework for categorical dependence, connecting contingency tables to Bayesian networks and Markov random fields.

## 12. Conclusion / Synthesis

Contingency tables are the foundational data structure for categorical analysis. The chi-square test provides a quick check for independence, but its validity depends on adequate expected counts; Fisher's exact test is the fallback for small tables. Measures of association — odds ratio, risk ratio, Cramér's V — quantify the strength and direction of association in interpretable units. Log-linear models provide the general regression framework for categorical counts, handling multi-way tables, conditional independence, and sparse data through regularization or exact methods. Survey weights must be incorporated when data come from complex sampling designs. The chapter's central lesson is that categorical data require their own toolkit: the chi-square test is not a panacea, and the choice of association measure (OR vs. RR) depends on the study design and outcome rarity.

## Cross-References

- Chapter 54 (Logistic, Multinomial, and Ordinal Regression; STAT-14-054)
- Chapter 55 (Poisson and Negative Binomial Regression; STAT-14-055)
- Chapter 56 (Zero-Inflated, Hurdle, and Advanced Count Models; STAT-14-056)
- Part XIV remaining chapters (survey-weighted categorical analysis, exact methods)
- Part V sampling chapters (complex surveys, unequal probability sampling)
- Part VI hypothesis testing chapters (chi-square tests, exact tests, multiple comparisons)

## References / Further Reading

- Agresti, A. (2018). *An Introduction to Categorical Data Analysis* (3rd ed.). Wiley.
- Agresti, A. (2013). *Categorical Data Analysis* (3rd ed.). Wiley.
- Bishop, Y. M. M., Fienberg, S. E., & Holland, P. W. (1975). *Discrete Multivariate Analysis: Theory and Practice*. MIT Press.
- Fisher, R. A. (1922). On the interpretation of χ² from contingency tables, and the calculation of P. *JRSS*, 85, 87–94.
- Fienberg, S. E. (2007). *The Analysis of Cross-Classified Categorical Data* (2nd ed.). Springer.
- Neyman, J. (1949). Contributions to the theory of sampling human populations. In *Contributions to Statistics*.
- Raftery, A. E. (1986). A log-linear model for sparse contingency tables. *JRSS B*, 48, 161–175.
