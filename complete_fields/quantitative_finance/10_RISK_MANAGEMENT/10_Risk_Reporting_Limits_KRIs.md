---
title: "10 — Risk Reporting, Limits, Key Risk Indicators, and Risk Governance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/10_Risk_Reporting_Limits_KRIs.md
document_type: document
last_reviewed: 2026-11-30
---
# 10 — Risk Reporting, Limits, Key Risk Indicators, and Risk Governance

## 10.1 The Risk Reporting Stack

Risk management produces information; reporting is how that information
reaches decision-makers. The reporting stack typically has three layers:

- **Operational reports** (daily/weekly): desk-level P&L, positions,
  VaR/ES, limit utilization, limit breaches. Consumed by traders, risk
  managers, and controllers.
- **Tactical reports** (monthly/quarterly): firm-wide risk profile,
  risk-adjusted returns (RAROC), capital usage, stress test results,
  model validation status. Consumed by CRO, CFO, and business-line heads.
- **Strategic reports** (annual/semi-annual): enterprise risk appetite
  vs. actual, capital planning, strategic risk assessment, regulatory
  disclosures. Consumed by board risk committee and regulators.

The key design principle: each report should answer a specific decision
question. A daily VaR report answers "are we within limits today?"; a
quarterly RAROC report answers "which businesses create value?"; an annual
stress report answers "can we survive the worst plausible scenario?"

## 10.2 Key Risk Indicators (KRIs)

KRIs are metrics that provide early warning of emerging risks — leading
indicators that precede losses. Unlike VaR/ES (which measure current
exposure), KRIs measure the conditions that make losses more likely.

### 10.2.1 Market-risk KRIs

- **Volatility regime**: current realized vol vs. historical average;
  vol spikes precede losses.
- **Correlation regime**: average pairwise correlation of positions;
  correlation spikes reduce diversification.
- **Concentration**: top-10 position weight, sector weight, factor
  exposure; concentration precedes idiosyncratic losses.
- **Liquidity metrics**: bid-ask spreads, market depth, days-to-liquidate;
  liquidity deterioration precedes forced selling.

### 10.2.2 Credit-risk KRIs

- **Rating migration**: downgrades in the portfolio; leading indicator
  of default.
- **Spread widening**: CDS spreads or bond spreads widening; market
  pricing of credit deterioration.
- **Concentration**: exposure to single names, sectors, geographies;
  concentration amplifies losses.
- **Collateral coverage**: collateral value vs. exposure; declining
  coverage precedes collateral calls.

### 10.2.3 Operational-risk KRIs

- **Control exceptions**: number and severity of control breaches;
  leading indicator of operational losses.
- **Near-misses**: incidents that could have caused losses but didn't;
  best predictor of future losses.
- **System availability**: uptime, latency, error rates; system
  degradation precedes failures.
- **Staff turnover**: key-person risk; loss of critical staff precedes
  operational failures.

### 10.2.4 Liquidity-risk KRIs

- **Funding costs**: repo rates, CD spreads, deposit rates; rising
  funding costs precede liquidity stress.
- **Collateral calls**: margin calls as % of capital; rising calls
  precede liquidity crises.
- **Deposit outflows**: rate of deposit withdrawals; accelerating
  outflows precede runs.
- **Asset-liability mismatch**: duration gap, maturity gap; mismatches
  precede funding stress.

## 10.3 Risk Limits and Escalation

Risk limits are the primary control mechanism — they constrain exposure
to prevent losses exceeding the firm's risk appetite. The limit framework
includes:

- **Limit types**: notional limits, VaR/ES limits, concentration limits,
  liquidity limits, leverage limits.
- **Limit setting**: limits are set based on risk appetite, capital
  availability, and business strategy; they are reviewed periodically.
- **Limit monitoring**: real-time monitoring of limit utilization;
  alerts at warning levels (e.g., 80% of limit) and breaches at 100%.
- **Escalation**: breaches trigger a defined escalation process —
  trader notification, risk manager review, CRO approval, mandatory
  de-risking.

### 10.3.1 Limit design principles

- **Risk-based, not notional**: limits should be based on risk
  contribution (VaR, ES, EC) not notional exposure.
- **Granular**: limits at desk, strategy, asset-class, and firm level.
- **Dynamic**: limits should adjust to changing market conditions
  (volatility, liquidity, correlations).
- **Enforceable**: limits must be enforced by systems that can block
  trades, not just report breaches.

## 10.4 Risk Governance

Risk governance is the system of oversight that ensures risks are
managed effectively. The three-lines-of-defense model:

1. **First line**: business units own and manage their risks; they
   have the authority and responsibility to take and manage risk.
2. **Second line**: risk management, compliance, and legal provide
   oversight, challenge, and aggregation; they are independent of the
   first line.
3. **Third line**: internal audit provides independent assurance;
   they report to the board audit committee.

The CRO (Chief Risk Officer) typically reports to the CEO or board,
not to the business lines they oversee — independence is essential.

## 10.5 Risk Appetite and Risk Tolerance

The **risk appetite statement** defines the level of risk the firm is
willing to take in pursuit of its objectives. It is expressed in
quantitative terms:

- Maximum economic capital as % of equity
- Maximum drawdown tolerance
- Maximum leverage ratio
- Maximum concentration limits
- Maximum liquidity stress losses

**Risk tolerance** is the acceptable variation around the appetite —
the range within which risk can fluctuate without triggering escalation.
For example, if the appetite is "maximum 5% drawdown", the tolerance
might be "4–6% drawdown triggers review".

## 10.6 References

- COSO, "Enterprise Risk Management — Integrating with Strategy and
  Performance", 2017.
- ISO 31000, "Risk management — Principles and guidelines", 2018.
- Basel Committee, "Principles for the Sound Management of Risk",
  2021.
- McNeil, Frey, Embrechts, *Quantitative Risk Management*, Princeton
  UP, 2005.
