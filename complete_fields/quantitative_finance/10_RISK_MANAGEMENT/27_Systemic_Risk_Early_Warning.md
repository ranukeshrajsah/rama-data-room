---
title: "27 — Systemic Risk Indicators and Early Warning Systems"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/27_Systemic_Risk_Early_Warning.md
document_type: document
last_reviewed: 2026-11-30
---
# 27 — Systemic Risk Indicators and Early Warning Systems

## 27.1 Systemic Risk Indicators

Systemic risk indicators provide early warning of financial crises.
They monitor the conditions that precede systemic stress: leverage,
liquidity, asset prices, credit growth, and interconnectedness.

### 27.1.1 Leverage indicators

- **Bank leverage**: total assets / equity; high leverage amplifies
  shocks.
- **Repo leverage**: securities financing / equity; high repo leverage
  indicates funding fragility.
- **Derivatives leverage**: notional derivatives / equity; high
  derivatives exposure indicates counterparty risk.

### 27.1.2 Liquidity indicators

- **Bid-ask spreads**: widening spreads indicate deteriorating
  liquidity.
- **Market depth**: declining depth indicates thinner markets.
- **Funding costs**: rising repo rates, CD spreads, and deposit
  rates indicate funding stress.
- **Central bank balance sheet**: expanding balance sheets indicate
  liquidity provision; contracting indicates tightening.

### 27.1.3 Asset price indicators

- **Price volatility**: rising volatility indicates stress.
- **Correlation**: rising correlations indicate contagion.
- **Drawdowns**: large drawdowns indicate stress.
- **Valuation metrics**: extreme valuations (high P/E, low yields)
  indicate fragility.

### 27.1.4 Credit indicators

- **Credit spreads**: widening spreads indicate credit stress.
- **Default rates**: rising defaults indicate credit deterioration.
- **Rating migrations**: downgrades indicate credit stress.
- **Credit growth**: rapid credit growth indicates fragility.

## 27.2 Early Warning Systems

### 27.2.1 Signal-based systems

Use statistical models to identify signals of impending crisis:
(i) threshold models (e.g., "if credit growth > 10% and leverage >
20×, crisis risk is high"), (ii) probit/logit models, (iii) machine
learning models.

### 27.2.2 Composite indices

Combine multiple indicators into a composite index (e.g., the
Financial Stress Index, the Cleveland Fed's Financial Stress Index).
Composite indices provide a single measure of systemic stress.

### 27.2.3 Network models

Model the web of interconnections (interbank lending, derivatives,
securities) and simulate contagion. Network models identify which
institutions are most systemically important.

## 27.3 Policy Response

Early warning systems inform macroprudential policy:

- **Countercyclical capital buffer**: activate when systemic risk
  is elevated.
- **Leverage limits**: tighten leverage constraints when systemic
  risk is high.
- **Liquidity requirements**: tighten liquidity requirements when
  systemic risk is high.
- **Stress testing**: intensify stress testing when systemic risk
  is elevated.

## 27.4 References

- Acharya, Pedersen, Philippon, Richardson, "Measuring systemic risk",
  *Review of Financial Studies* 30(1), 2017.
- Adrian & Brunnermeier, "CoVaR", *American Economic Review* 106(7),
  2016.
- BIS, "Early warning indicators of banking crises", 2011.
- Federal Reserve, "Financial Stress Index", 2020.
