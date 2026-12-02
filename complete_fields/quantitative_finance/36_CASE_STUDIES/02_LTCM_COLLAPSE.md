---
title: "Case Study — LTCM Collapse (1998)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/02_LTCM_COLLAPSE.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
period: "1997–1998"
theme: "Nobel laureates, leverage, convergence trades, and liquidity spirals."
---
# Case Study — LTCM Collapse (1998)

**Status:** Deep
**Period:** 1997–1998
**Theme:** Nobel laureates, leverage, convergence trades, and liquidity spirals.

---

## 1. Background

Long-Term Capital Management (LTCM), founded 1994 by John Meriwether (former Salomon Brothers bond arbitrageur), employed Myron Scholes and Robert Merton (Nobel laureates 1997). The fund used convergence trades: long-term bets that related securities would converge to fair value.

---

## 2. Strategy and Leverage

### 2.1 Core Trades

- **On-the-run/off-the-run Treasury spreads:** Long less-liquid older Treasuries, short liquid new issues.
- **Swap spreads:** Long swap spreads (receive fixed, pay Libor).
- **Mortgage-backed securities:** Long MBS, short Treasuries.
- **European government bonds:** Convergence of Italian/British/French yields post-EMU.
- **Russian GKOs:** Long Russian bonds (pre-default).

### 2.2 Leverage

- Capital: ~$4.8B (1997).
- Assets under management: ~$125B.
- **Effective leverage: ~25:1** (balance sheet) to **~100:1** (notional derivatives).
- Derivatives notional: >$1 trillion.

### 2.3 Risk Model

LTCM's risk models assumed:
- Convergence trades would converge within months.
- Correlations stable at historical levels.
- No liquidity crises (spreads would tighten, not widen).

---

## 3. The Collapse Sequence

| Date | Event | Impact |
|------|-------|--------|
| Jul 1997 | Asian crisis begins | Emerging market spreads widen |
| Aug 1998 | Russia defaults on GKOs | Russian bonds → ~0; LTCM loses ~$550M in days |
| Aug–Sep 1998 | Flight to quality | All spreads widen simultaneously |
| Sep 1998 | Fed-orchestrated bailout | $3.6B from 14 banks |

---

## 4. Quantitative Analysis

### 4.1 Why Models Failed

1. **Correlation breakdown:** Historical correlations (used for VaR) spiked to ~1 in crisis — diversification evaporated.
2. **Liquidity spirals:** Forced selling by LTCM and others widened spreads further, creating self-reinforcing losses.
3. **Leverage amplification:** 25:1 leverage meant a 4% adverse move wiped out equity.
4. **Margin calls:** Derivative counterparties demanded more collateral as spreads widened, forcing asset sales at depressed prices.

### 4.2 VaR Underestimate

LTCM reportedly computed daily VaR of ~$35M. Actual daily losses in August 1998 exceeded $500M — **14x VaR**. The model used 1-year historical data and assumed normal distributions, missing fat tails and regime changes.

### 4.3 The "Convergence" Bet

LTCM's trades were based on the premise that spreads would narrow. Instead, they widened:
- Swap spreads: from ~50bp to ~150bp.
- On-the-run/off-the-run: from ~10bp to ~50bp.
- Russian GKOs: from ~700bp to default.

**Expected return:** ~20% annually on convergence. **Actual:** −45% in August 1998 alone.

---

## 5. Lessons

1. **Leverage is not a strategy.** 25:1 leverage requires near-perfect models.
2. **Convergence trades have crash risk.** "Safe" arbitrage can lose catastrophically.
3. **Liquidity is not constant.** Spreads widen when everyone runs for the exit.
4. **Nobel laureates ≠ risk-free.** Models are only as good as their assumptions.
5. **Contagion is real.** LTCM's failure threatened the entire financial system → "too big to fail" precedent.

---

## 6. Regulatory Impact

- **Basel II:** Enhanced counterparty risk capital for derivatives.
- **OTC derivatives reform:** Push toward central clearing (later Dodd-Frank, EMIR).
- **Hedge fund oversight:** Increased SEC scrutiny of large funds.
- **"LTCM lesson" in textbooks:** Standard case for model risk and liquidity risk.

---

## 7. References

- Lowenstein (2000), *When Genius Failed*.
- Jorion (2000), "Risk Management Lessons from LTCM," *Journal of Derivatives*.
- Perold (1999), "The Business Risks of LTCM," *Journal of Portfolio Management*.
- Dunbar (2000), *Inventing Money*.
