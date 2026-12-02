---
title: "02 — Multiple Testing Corrections"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/02_MULTIPLE_TESTING_CORRECTIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# 02 — Multiple Testing Corrections

## 2.1 The multiplicity problem

When $m$ hypothesis tests are performed simultaneously — testing $m$ factors, $m$ trading strategies, $m$ countries, or $m$ lags — the probability of at least one false rejection grows rapidly even when every individual test controls its own type I error at level $\alpha$. Under independence and the global null (all $m$ nulls true), the family-wise error rate is

$$
\mathrm{FWER} = 1-(1-\alpha)^m \approx m\alpha \quad \text{for small } \alpha.
$$

With $m=100$ tests at $\alpha=0.05$, FWER ≈ 0.994 — virtually certain to produce a false positive. In quantitative finance the problem is severe: a quant team screening 500 anomaly signals, a researcher testing 200 factor specifications, or a bank running daily VaR breach tests across thousands of portfolios all face multiplicity that naive per-test thresholds cannot handle.

Two error frameworks organize the corrections:

- **Family-wise error rate (FWER):** probability of ≥1 false rejection among all true nulls. Controls are conservative; appropriate when any single false positive is costly (regulatory reporting, safety-critical screening).
- **False discovery rate (FDR):** expected proportion of false discoveries among all rejections, $\mathrm{FDR} = \mathbb{E}[V/R \mid R>0]P(R>0)$ where $V$ = # false rejections, $R$ = # total rejections. Less conservative; appropriate for exploratory screening where a controlled fraction of false positives is tolerable.

## 2.2 Dependence structure

All correction procedures must contend with dependence among test statistics. Return-based tests across strategies on the same underlying are strongly correlated; factor returns across anomalies share common components; daily VaR tests across portfolios sharing assets are dependent. Dependence affects both the severity of multiplicity (positive dependence actually makes naive thresholds less bad in some regimes — see the Šidák vs. Bonferroni comparison below) and the validity of certain procedures (BH requires positive regression dependence on a subset, PRDS, which holds for most finance-relevant statistics).

## 2.3 Bonferroni correction

The Bonferroni inequality gives, for any events $A_1,\dots,A_m$,

$$
P\Bigl(\bigcup_i A_i\Bigr) \le \sum_i P(A_i).
$$

Applying it to the family of $m$ tests: reject test $i$ only if $p_i \le \alpha/m$. This controls FWER at level $\alpha$ under **arbitrary dependence** — no assumptions about correlation. It is simple, distribution-free, and valid even for dependent tests; its cost is power: the per-test threshold shrinks linearly in $m$.

**Šidák correction.** If tests are independent, the exact FWER is $1-(1-\alpha^*)^m$ where $\alpha^*$ is the per-test level; solving gives the Šidák threshold $\alpha^* = 1-(1-\alpha)^{1/m} \approx \alpha/m$ — nearly identical to Bonferroni for small $\alpha$. Šidák is slightly less conservative but assumes independence, which fails in finance; Bonferroni is the safe default.

**Šidák–Holm (step-down).** Order p-values $p_{(1)}\le p_{(2)}\le\cdots\le p_{(m)}$. Reject $H_{(i)}$ for all $i$ such that $p_{(j)}\le \alpha/(m-j+1)$ for every $j\le i$. This is uniformly more powerful than Bonferroni while controlling FWER under arbitrary dependence (Holm 1979; the Šidák version assumes independence).

### 2.3.1 Example: screening 200 strategies

A desk tests 200 strategy variants at nominal $\alpha=0.05$ each. Bonferroni requires $p<0.00025$ per test. If true strategy Sharpe is 1.0 with 60 monthly observations, the t-statistic under the alternative has noncentrality $\delta\approx 1.0\sqrt{60}/\sqrt{12}\approx 2.24$, and power at threshold corresponding to $\alpha^*=0.00025$ (two-sided $z\approx 3.48$... i.e., reject $|t|>3.48$... approximately) is roughly $P(|N(2.24,1)|>3.48)\approx 0.12$ — only 12% of truly good strategies would be found. The multiplicity correction converts an already-underpowered search into a nearly hopeless one; this is the fundamental tension driving the shift toward FDR and pre-registration.

## 2.4 Hochberg and Hommel step-up procedures

**Hochberg (1988)** is a step-up procedure: find the largest $k$ such that $p_{(k)}\le \alpha/(m-k+1)$, and reject all $H_{(i)}$ for $i\le k$. It is more powerful than Holm but valid only under independence (or positive dependence satisfying Simes' inequality). **Hommel (1988)** is the most powerful FWER procedure but computationally intensive; rarely used in practice.

## 2.5 Benjamini–Hochberg (BH) procedure

Benjamini & Hochberg (1995) introduced the FDR-controlling procedure that dominates modern multiple-testing practice. Order p-values $p_{(1)}\le\cdots\le p_{(m)}$ and find

$$
k^* = \max\Bigl\{k : p_{(k)} \le \frac{k}{m}q\Bigr\},
$$

then reject $H_{(1)},\dots,H_{(k^*)}$. Under independence, or under positive regression dependence on a subset (PRDS — satisfied by test statistics that are monotone functions of independent observations, covering t-tests, F-tests, and most parametric procedures), this controls

$$
\mathrm{FDR} \le \frac{m_0}{m}q \le q,
$$

where $m_0$ is the number of true nulls. The factor $m_0/m$ shows BH is adaptive: when most nulls are false (many real effects), it is conservative relative to its nominal level.

### 2.5.1 Interpretation and the $q$-value

The BH threshold $p_{(k)} \le qk/m$ defines a line of slope $q/m$ through the origin in the (rank, p-value) plane. The **q-value** (Storey 2003) for a given p-value is the minimum FDR at which that test would be rejected — analogous to a p-value but on the FDR scale:

$$
q(p_i) = \min_{k\ge i}\frac{m\,p_{(k)}}{k}.
$$

A q-value of 0.05 means that among all tests with q ≤ 0.05, at most 5% are expected to be false discoveries.

### 2.5.2 Example: factor zoo screening

Suppose 300 published factors are tested on equity returns, with p-values sorted. At FDR $q=0.10$, BH finds $k^*$ where $p_{(k^*)}\le 0.10 k/300$. If 60 factors have $p<0.01$, then for $k=60$, threshold is $0.10\times60/300=0.02$; factors with p between 0.01 and 0.02 enter the rejection set. The expected number of false discoveries is at most $0.10 \times 60 = 6$ — a far more informative guarantee than "60 significant factors at 5% each" (which would expect ~15 false positives among the nulls).

## 2.6 Benjamini–Yekutieli (BY) procedure

BY (2001) extends BH to **arbitrary dependence** by replacing the threshold $kq/m$ with

$$
p_{(k)} \le \frac{k}{m}\cdot\frac{q}{c(m)}, \qquad c(m)=\sum_{i=1}^m \frac{1}{i} \approx \log m + \gamma.
$$

The penalty $c(m)$ is the cost of arbitrary dependence: for $m=1000$, $c(m)\approx 7.49$, making BY ~7.5× more conservative than BH. In finance, dependence among test statistics is typically positive (shared market factor), for which PRDS holds and BH is valid; BY is the conservative fallback when dependence structure is unknown or negative.

## 2.7 Storey's q-value and positive FDR

Storey (2002, 2003) proposed estimating $\pi_0 = m_0/m$, the proportion of true nulls, and using the **positive FDR** (pFDR):

$$
\mathrm{pFDR} = P(H_i \text{ false} \mid p_i \le t) = \frac{\pi_0 t}{\mathbb{E}[R(t)]/m}.
$$

Estimating $\pi_0$ via the proportion of large p-values (e.g., $\hat\pi_0 = \#\{p_i>\lambda\}/[m(1-\lambda)]$ for tuning parameter $\lambda$, typically 0.5) allows more powerful procedures when many nulls are false. In factor research where a substantial fraction of tested factors have genuine (if small) effects, $\hat\pi_0$ may be 0.6–0.8, materially improving power over conservative BH.

## 2.8 Family-wise vs. FDR: choosing a framework

| Criterion | FWER (Bonferroni/Holm) | FDR (BH/BY) |
|---|---|---|
| Error controlled | $P(\ge1$ false rejection$)$ | $\mathbb{E}[V/R]$ |
| Typical use | Confirmatory, regulatory, safety | Exploratory screening, genomics |
| Conservativeness | Very conservative at large $m$ | Adaptive to signal density |
| Dependence assumptions | Arbitrary (Bonferroni/Holm) | PRDS (BH) or arbitrary (BY) |
| Power at large $m$ | Low | Higher |

In quant finance: **FWER** for regulatory model validation (e.g., confirming a single approved model), **FDR** for signal/factor discovery, **permutation-based FWER** for clustered hypotheses.

## 2.9 Resampling-based multiplicity control

### 2.9.1 Westfall–Young step-down maxT

Westfall & Young (1993) proposed a resampling approach: compute the maximum test statistic across all $m$ hypotheses under the complete null (all effects zero), generating its null distribution by bootstrap or permutation. The adjusted p-value for test $i$ is the proportion of resamples where $T_i^{(b)} \ge T_i^{\text{obs}}$, using the maxT distribution for step-down control. This controls FWER under arbitrary dependence and is exact up to Monte Carlo error — the gold standard for correlated tests.

### 2.9.2 Romano–Wolf stepwise

Romano & Wolf (2005) extended this to stepwise procedures that iteratively remove rejected hypotheses, recomputing the max statistic over remaining hypotheses — more powerful than single-step maxT while maintaining FWER control.

### 2.9.3 Example: testing 50 portfolio alphas with correlation

Fifty strategies with pairwise return correlations of 0.3–0.8. Bonferroni at $\alpha=0.05$ requires $p<0.001$ per test. Westfall–Young maxT with 10,000 bootstrap resamples of the joint return distribution captures the dependence: the effective number of independent tests is less than 50 (perhaps ~15–20 given correlation), so the max-statistic null distribution is narrower than Bonferroni implies, yielding higher power while controlling FWER.

## 2.10 Multiplicity in time series and finance-specific issues

- **Repeated testing over time:** daily strategy monitoring compounds multiplicity across both tests and time. E-values (§1.12 of file 01) or alpha-spending functions are required.
- **Selection bias:** choosing the "best" strategy from $m$ candidates and reporting its backtest p-value ignores the selection. The deflated Sharpe ratio (Bailey & López de Prado 2014) adjusts for the number of trials and non-normality: $\mathrm{DSR} = \Phi\left(\frac{\widehat{SR} - SR^*}{\sqrt{V[\widehat{SR}]}}\right)$ where $SR^*$ is the expected maximum Sharpe under the null across $N$ trials.
- **Data snooping:** Lo & MacKinlay (1990) and Sullivan, Timmermann & White (1999, "Data-Snooping, Technical Trading Rule Performance, and the Bootstrap") showed that apparent technical-trading profits vanish after accounting for the search over thousands of rules — the bootstrap reality check.
- **Clustered hypotheses:** testing alphas across sectors or asset classes involves clustered dependence; cluster-robust or cluster-bootstrap corrections apply.

## 2.11 Summary

Multiple testing is unavoidable in quant research; the question is which error criterion matches the decision context and which procedure matches the dependence structure. Bonferroni/Holm provide assumption-free FWER control; BH/BY provide FWER/FDR control with dependence caveats; resampling procedures (Westfall–Young, Romano–Wolf) handle arbitrary dependence at computational cost; e-values and alpha-spending handle sequential monitoring. The deflated Sharpe ratio and bootstrap reality check are the finance-specific tools that translate these general corrections into practice.

### Canonical references

- Bonferroni, C. (1936). *Teoria statistica delle classi e calcolo delle probabilità*. Pubblicazioni del R. Istituto Superiore di Scienze Economiche e Commerciali, Florence.
- Holm, S. (1979). "A Simple Sequentially Rejective Multiple Test Procedure." *Scand. J. Statist.* 6, 65–70.
- Hochberg, Y. (1988). "A Sharper Bonferroni Procedure for Multiple Tests of Significance." *Biometrika* 75, 800–802.
- Hommel, G. (1988). "A Stagewise Rejective Multiple Test Procedure Based on a Modified Bonferroni Test." *Biometrika* 75, 383–386.
- Benjamini, Y. & Hochberg, Y. (1995). "Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing." *J. R. Statist. Soc. B* 57, 289–300.
- Benjamini, Y. & Yekutieli, D. (2001). "The Control of the False Discovery Rate in Multiple Testing under Dependency." *Ann. Statist.* 29, 1165–1188.
- Storey, J. D. (2002). "A Direct Approach to False Discovery Rates." *J. R. Statist. Soc. B* 64, 479–498.
- Storey, J. D. (2003). "The Positive False Discovery Rate: A Bayesian Interpretation and the q-Value." *Ann. Statist.* 31, 2013–2035.
- Westfall, P. H. & Young, S. S. (1993). *Resampling-Based Multiple Testing*. Wiley.
- Romano, J. P. & Wolf, M. (2005). "Stepwise Multiple Testing as Formalized Data Snooping." *Econometrica* 73, 1237–1282.
- Bailey, D. H. & López de Prado, M. (2014). "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality." *J. Portfolio Management* 40(5), 94–107.
- Sullivan, R., Timmermann, A. & White, H. (1999). "Data-Snooping, Technical Trading Rule Performance, and the Bootstrap." *J. Finance* 54, 1647–1691.
