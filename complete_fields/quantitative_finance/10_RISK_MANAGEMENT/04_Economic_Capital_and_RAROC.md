---
title: "04 — Economic Capital, RAROC, and Capital Allocation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/04_Economic_Capital_and_RAROC.md
document_type: document
last_reviewed: 2026-11-30
---
# 04 — Economic Capital, RAROC, and Capital Allocation

## 4.1 Economic Capital vs. Regulatory Capital

**Regulatory capital** is the minimum capital a bank must hold to satisfy its
domicile's prudential rules — Basel III Pillar 1 standardized or IRB
approaches, plus Pillar 2 add-ons and capital conservation buffers. It is
externally imposed, formulaic, and deliberately conservative; its purpose is
systemic stability, not the institution's own view of risk.

**Economic capital (EC)** is the bank's *internal* estimate of the capital
required to support its risk profile at a chosen solvency standard —
traditionally a one-year default probability of ~0.03%–0.1% (a "AA" or "AA+"
confidence level), though institutions increasingly express EC at multiple
confidence levels (99%, 99.5%, 99.9%) for different uses. EC is not a
regulatory minimum; it is the denominator in the bank's own performance
metric (RAROC) and the numerator in its limit framework. Where regulatory
capital asks "what must we hold?", economic capital asks "what *should* we
hold, given our own risk model and target rating?"

The distinction matters because they diverge: regulatory capital may
understate or overstate true risk depending on the standardization; EC
captures risks regulators ignore (concentration, wrong-way risk, liquidity
spirals) and excludes risks that don't threaten solvency. A well-run risk
function computes both and explains the gap — the gap itself is a finding.

## 4.2 The EC Calculation Architecture

EC is almost always computed bottom-up:

1. **Measure risk at the finest granular level** — desk, business line,
   counterparty, asset class — using the appropriate risk engine (market-risk
   VaR/ES for trading; credit VaR for loan books; operational-risk models for
   non-market losses; liquidity stress haircuts where relevant).
2. **Aggregate with dependence.** Sum marginal ECs is conservative; the
   standard is a correlation matrix or copula to capture diversification —
   but correlations must be estimated on stressed windows, and wrong-way
   dependence (see 08/09) requires explicit overlay, not matrix algebra.
3. **Scale to the target confidence.** Most banks use a one-year horizon at
   the 99.9th percentile of the loss distribution (consistent with an
   AA-equivalent default rate of ~0.03%–0.1%); some use 99.5% for trading
   books and 99.9% for credit.
4. **Allocate back down** for RAROC and limit-setting (Section 4.5).

The aggregation step is the methodological crux. Options:

- **Covariance/correlation matrix** — fast, transparent, but linear and
  Gaussian; fails in tails.
- **Copula-based** — model the joint distribution of desk-level losses
  directly; can capture tail dependence; see 09.
- **Scenario-based** — run the firm's stress scenarios at firm level and
  back out an EC consistent with them; most intuitive, least precise.
- **Euler allocation / marginal contribution** — the standard for capital
  attribution; see below.

## 4.3 RAROC and Risk-Adjusted Return

The canonical performance metric is Return on Risk-Adjusted Capital (RAROC),
popularized by Bankers Trust in the 1970s–80s:

$$\mathrm{RAROC} = \frac{\text{Risk-adjusted return}}{\text{Economic capital}}
= \frac{\mathbb{E}[\text{P\&L}] - \text{Expected loss} - \text{cost of funding}
- \text{tax}}{\text{EC}}.$$

A trading desk is "creating value" when RAROC exceeds the bank's hurdle rate
$h$ — the return the bank could earn on the same capital deployed in its next-
best alternative (often the bank's cost of equity or a target ROE). If
RAROC < $h$, the desk is destroying value even if its raw P&L is positive —
the capital it consumes could earn more elsewhere. This is the intellectual
foundation of risk-adjusted pricing (RAP), where the bank prices loans and
trades to earn $h$ over EC, internalizing the true cost of risk-bearing.

Variants:

- **RAROC$_T$ (tax-adjusted)** — numerator net of tax; used for after-tax
  comparison.
- **RAROC$_E$** — uses expected loss subtracted (credit desks); distinguishes
  "expected" from "unexpected" loss.
- **RORAC (Return on Risk-Adjusted Capital)** — same concept, sometimes
  computed on regulatory capital instead of EC.
- **EVA (Economic Value Added)** — the dollar version: $\mathrm{EVA} =
  \mathrm{NOPAT} - h \times \text{capital}$; RAROC is the ratio form.

## 4.4 Hurdle Rates and Capital Pricing

The hurdle rate is not arbitrary; it is the bank's marginal cost of capital —
the return shareholders require for bearing the bank's risk. For a bank with
cost of equity $r_e$ and target leverage, the hurdle on economic capital is
often set at or slightly above $r_e$ (because EC is risk capital, not total
capital). For internal transfer pricing, desks are charged an internal
"cost of capital" equal to $h \times \mathrm{EC}_{\text{allocated}}$ — a desk
that consumes $\$50$M of EC and earns $h = 12\%$ must generate $\$6$M of
risk-adjusted return just to break even.

This creates a powerful incentive: desks are motivated to reduce EC (via
hedging, netting, diversification) not just to increase P&L. A desk that
hedges a position may reduce P&L volatility (and EC) without reducing
expected return — RAROC rises. This is the correct economic signal; raw P&L
maximization would discourage the hedge.

## 4.5 Capital Allocation: Euler and Marginal Contribution

Once firm-level EC is computed, it must be allocated to desks for RAROC.
The standard method is **Euler allocation**, which exploits Euler's theorem
for homogeneous risk measures:

$$\mathrm{EC}(\mathbf{w}) = \sum_i w_i \frac{\partial \mathrm{EC}}{\partial w_i}
\cdot \frac{\partial \mathrm{EC}}{\partial w_i} = \frac{w_i (\Sigma\mathbf{w})_i}{\sigma_p}
\quad \text{for volatility-based measures.}$$

For ES-based EC, the Euler allocation is the expected shortfall contribution
of each position:

$$\mathrm{ESC}_i = \mathbb{E}[L_i \mid L_p \ge \mathrm{VaR}_c(L_p)],$$

the expected loss of position $i$ conditional on the portfolio being in its
tail — computable directly from the scenario set as the average of position
$i$'s P&L over the scenarios where portfolio loss exceeds VaR. This is
exactly what FRTB's ES-based capital uses for desk-level attribution.

Euler allocation has two desirable properties: (i) allocations sum exactly
to total EC (no residual), and (ii) it rewards diversification — a position
that hedges the portfolio has a *negative* Euler contribution, correctly
reflecting that it reduces firm risk. This is the mechanism by which a
hedging desk can have negative allocated capital and therefore "earn" RAROC
on a negative denominator — a feature, not a bug, provided the hedge is real.

## 4.6 Limit Frameworks and EC Consumption

EC is the natural unit for risk limits because it is additive and comparable
across risk types. A desk's limit is expressed as "maximum EC consumption":
e.g., a rates desk may have a $\$200$M EC limit; when its Euler-allocated EC
approaches the limit, new trades require explicit approval or offsetting
reductions. This is more coherent than notional limits (which ignore risk)
or VaR limits (which ignore tail severity).

Limit breaches trigger a ladder: warning → review → mandatory de-risking →
capital add-on. The ladder must be pre-committed and enforced by the risk
function independent of the trading desk — a limit that can be overridden by
the desk whose risk it measures is not a limit.

## 4.7 Worked Example: Allocating EC to Two Desks

Firm-level ES$_{99}$ = $\$800$M. Desk A (rates) has marginal ES = $\$500$M,
Desk B (credit) has marginal ES = $\$600$M, with correlation between their
tail losses of 0.4. Euler allocation:

$$\mathrm{ESC}_A = \frac{500 \times (500^2 + 0.4 \times 500 \times 600)}
{800^2}\times 800 \approx \$312\text{M}, \quad
\mathrm{ESC}_B \approx \$488\text{M}.$$

Sum = $\$800$M. If Desk A earns $\$45$M risk-adjusted P&L, its RAROC =
$45/312 = 14.4\%$; if the hurdle is 12%, it creates value. Desk B earning
$\$50$M has RAROC = $50/488 = 10.2\%$ — below hurdle, a candidate for
restructuring even though its absolute P&L is higher. This is exactly the
discipline EC-based allocation enforces.

## 4.8 Challenges and Pathologies

- **Model risk in EC.** EC is only as good as the underlying risk models;
  model uncertainty should be reflected by running EC under multiple models
  and taking a conservative bound, or by adding a model-risk capital buffer
  (see 08).
- **Wrong-way risk.** When exposure and counterparty credit quality move
together (e.g., a bank lending to a hedge fund that is short the bank's
stock), Euler allocation on P&L scenarios misses the feedback loop; explicit
wrong-way overlays are required.
- **Liquidity spirals.** EC measures solvency risk, not liquidity risk; a
  firm can be solvent but illiquid (see 07). Some banks compute a separate
  "liquidity EC" or run liquidity stress tests alongside EC.
- **Procyclicality.** EC rises in crises (volatility clustering, correlation
  spikes), forcing deleveraging precisely when markets are most fragile —
  a feedback loop regulators try to damp with buffers and smoothing.
- **Gaming.** Desks may structure trades to minimize Euler allocation rather
  than true risk — e.g., via netting or hedges that look diversifying in
  the model but fail in the scenario that matters. Independent validation
  and reverse stress testing are the antidotes.

## 4.9 References

- Basel Committee, *International Convergence of Capital Measurement and
  Capital Standards* (Basel II/III), 2004–2017.
- Matzner, Smirnov, Siefert, "Credit risk assessment using economic capital
  modelling", *Journal of Risk* 3(2), 2000.
- Hoehener & Shuster, "The Markowitz optimization enigma: is optimized
  optimal?", *Journal of Portfolio Management* 36(2), 2010.
- Tasche, "Capital allocation to business units and sub-portfolios: the
  Euler principle", *in* Pillar II in the New Basel Accord, 2008.
- Gordy, "A risk-factor model foundation for ratings-based bank capital
  rules", *Journal of Financial Intermediation* 12(3), 2003.
