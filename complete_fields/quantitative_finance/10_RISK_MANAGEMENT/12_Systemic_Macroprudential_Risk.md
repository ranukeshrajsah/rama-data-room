---
title: "12 — Systemic Risk and Macroprudential Risk Management"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/12_Systemic_Macroprudential_Risk.md
document_type: document
last_reviewed: 2026-11-30
---
# 12 — Systemic Risk and Macroprudential Risk Management

## 12.1 Systemic Risk: Definition and Measurement

Systemic risk is the risk that the failure of one institution or market
triggers a cascade of failures across the financial system. It differs
from individual firm risk in that it is endogenous — the risk arises
from the interactions between institutions, not just their individual
exposures.

The 2008 crisis was a systemic risk event: the failure of Lehman Brothers
triggered a cascade of counterparty defaults, collateral calls, fire
sales, and funding freezes that threatened the entire financial system.

### 12.1.1 Sources of systemic risk

- **Interconnectedness**: banks lend to each other, trade derivatives
  with each other, and hold each other's securities; the web of
  interconnections amplifies shocks.
- **Common exposures**: many institutions hold the same assets (e.g.,
  mortgage-backed securities); a shock to those assets hits everyone
  simultaneously.
- **Fire sales**: when one institution sells assets to meet margin
  calls, prices fall, triggering more margin calls at other institutions
  — a liquidity spiral.
- **Information contagion**: uncertainty about one institution's health
  spreads to others through reputational channels.
- **Procyclicality**: leverage and risk-taking increase in booms and
  decrease in busts, amplifying cycles.

### 12.1.2 Measuring systemic risk

- **CoVaR (Conditional VaR)**: the VaR of the system conditional on
  an institution being in distress; measures the institution's
  contribution to systemic risk.
- **ΔCoVaR**: the change in system VaR when an institution moves from
  median to distress; measures marginal systemic importance.
- **SRISK**: the capital shortfall of an institution in a systemic
  crisis; measures the institution's vulnerability and contribution.
- **Marginal expected shortfall (MES)**: the expected loss of an
  institution when the system is in distress; measures systemic
  importance.
- **Network models**: model the web of interconnections (interbank
  lending, derivatives, securities holdings) and simulate contagion.

## 12.2 Macroprudential Policy

Macroprudential policy aims to prevent systemic crises by addressing
system-wide risks that microprudential regulation (focused on individual
institutions) misses. Key tools:

### 12.2.1 Countercyclical capital buffer (CCyB)

The Basel III CCyB requires banks to hold additional capital (0–2.5% of
risk-weighted assets) when systemic risk is elevated. The buffer is
activated by national regulators based on indicators like credit growth,
leverage, and asset price deviations. The goal: build capital in booms
to use in busts.

### 12.2.2 Leverage ratio

The Basel III leverage ratio (Tier 1 capital / total exposure ≥ 3%)
is a simple, non-risk-weighted constraint that limits leverage regardless
of risk weights. It prevents banks from taking excessive leverage in
low-risk-weighted assets.

### 12.2.3 Liquidity requirements

The LCR and NSFR (see 07) ensure banks have sufficient liquid assets
and stable funding to survive stress. They are macroprudential because
they address system-wide liquidity risk, not just individual bank risk.

### 12.2.4 Stress testing

Systemic stress tests (e.g., the Fed's annual stress test, the EBA's
EU-wide stress test) assess whether the banking system can withstand
severe scenarios. They are macroprudential because they evaluate
system-wide resilience, not just individual bank capital.

### 12.2.5 SIFI surcharges

Globally systemically important banks (G-SIBs) face additional capital
requirements (1–3.5% of risk-weighted assets) based on their systemic
importance score. The surcharge is calibrated to the bank's contribution
to systemic risk.

## 12.3 Network Models and Contagion

Network models represent the financial system as a graph: nodes are
institutions, edges are exposures (lending, derivatives, securities).
Contagion spreads through the network when one node fails, triggering
losses at its counterparties, which may then fail in turn.

### 12.3.1 The Eisenberg-Noe model

The canonical network model (Eisenberg & Noe 2001) assumes a fixed
payment structure and computes the equilibrium where all solvent
institutions pay in full and insolvent institutions pay a fraction of
their obligations. The model shows that contagion can be contained or
amplified depending on the network structure.

### 12.3.2 Extensions

- **Fire sales**: when institutions sell assets to meet obligations,
  prices fall, triggering more fire sales — a liquidity spiral.
- **Information contagion**: uncertainty about one institution's
  health spreads to others, causing runs even without direct exposures.
- **Endogenous networks**: institutions choose their counterparties
  strategically; the network structure is itself an equilibrium outcome.

## 12.4 References

- Acharya, Pedersen, Philippon, Richardson, "Measuring systemic risk",
  *Review of Financial Studies* 30(1), 2017.
- Adrian & Brunnermeier, "CoVaR", *American Economic Review* 106(7),
  2016.
- Eisenberg & Noe, "Systemic risk in financial systems", *Management
  Science* 47(2), 2001.
- Basel Committee, "Global systemically important banks: assessment
  methodology and the additional loss absorbency requirement", 2011.
- Haldane & May, "Systemic risk in banking ecosystems", *Nature*
  469(7330), 2011.
