---
title: No-Arbitrage Principles in Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/01_NO_ARBITRAGE.md
document_type: document
last_reviewed: 2026-11-30
---
# No-Arbitrage Principles in Quantitative Finance

## Definition

No-arbitrage is the fundamental principle that in efficient markets, it should be impossible to make a riskless profit with zero initial investment. This principle underpins modern asset pricing theory.

## Types of Arbitrage

### Static Arbitrage
**Definition**: Arbitrage opportunities that exist at a single point in time without trading over time.

**Examples**:
- Law of one price violation
- Put-call parity violation
- Mispriced bonds
- Triangular arbitrage in FX

**Financial Application**: 
- Pricing bounds
- Market efficiency checks
- Trading opportunities

### Dynamic Arbitrage
**Definition**: Arbitrage requiring trading strategy over time.

**Examples**:
- Delta hedging
- Statistical arbitrage
- Pairs trading
- Convergence trades

**Financial Application**: 
- Derivative pricing
- Hedging strategies
- Risk management








## Law of One Price

**Principle**: Two portfolios with identical future payoffs must have the same current price.

**Violations**: Create arbitrage opportunities.

**Financial Application**: 
- Option pricing bounds
- Asset valuation
- Market consistency

## Arbitrage Pricing

**Complete Markets**: Unique arbitrage-free price exists.

**Incomplete Markets**: Range of arbitrage-free prices.

**Super-Replication**: Minimum cost to dominate payoff.

**Sub-Replication**: Maximum cost to be dominated by payoff.

**Financial Application**: 
- Option pricing bounds
- American options
- Exotic derivatives

## Applications

### Option Pricing
No-arbitrage leads to:
- Put-call parity
- Option bounds
- Black-Scholes PDE
- Risk-neutral pricing

### Interest Rate Modeling
No-arbitrage constrains:
- Yield curve shape
- Forward rates
- Bond pricing models

### FX Markets
No-arbitrage implies:
- Covered interest parity
- Forward-spot relationship
- Triangular arbitrage bounds

## Common Pitfalls

1. **Transaction costs**: Real markets have frictions
2. **Market frictions**: Short-selling constraints, borrowing costs
3. **Model risk**: Arbitrage may be model-dependent
4. **Liquidity**: Illiquid positions may not be realizable
5. **Counterparty risk**: Default risk affects arbitrage

## Key References

- *Asset Pricing* - John Cochrane
- *Options, Futures, and Other Derivatives* - John Hull
- *Arbitrage Theory in Continuous Time* - Tomas Björk
