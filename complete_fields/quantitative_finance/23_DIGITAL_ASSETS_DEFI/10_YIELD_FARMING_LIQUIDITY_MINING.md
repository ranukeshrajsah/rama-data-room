---
title: "23.10 Yield Farming and Liquidity Mining: Mechanics and Sustainability"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/10_YIELD_FARMING_LIQUIDITY_MINING.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.10 Yield Farming and Liquidity Mining: Mechanics and Sustainability

## 1. Introduction and Notation

**Liquidity mining** (yield farming) pays protocol governance tokens to users who supply liquidity or stake assets, bootstrapping TVL and usage. The economics are fundamentally a **subsidy program**: emissions $E_t$ of token $T$ are distributed pro-rata to liquidity providers, creating a temporary yield $y_t$ that typically decays as emissions schedule or token price adjusts.

For an LP depositing $L_i$ into pool $i$ receiving share $s_i$ of emissions:

$$y_{\text{farm}} = \frac{s_i \cdot E_t \cdot P_T}{L_i}$$

This file derives the sustainability math, quantifies the "farm-and-dump" dynamic, and covers leveraged farming and points programs.

## 2. Emission Mechanics

### 2.1 Emission schedules

Most protocols use a decaying emission curve:

$$E_t = E_0 \cdot \left(1 - \frac{t}{T_{\text{total}}}\right) \quad \text{or} \quad E_t = E_0 \cdot 2^{-t/T_{1/2}}$$

Compound's COMP distribution: 2,000 COMP/day initially, declining; Uniswap's UNI: 15M UNI over 4 years (vested); Aave: variable per governance.

**Worked example 2.1.** A farm emits 10,000 tokens/day at price $0.50 = $5,000/day across $100M TVL → average yield = 5,000/100M × 365 = 1.8% APR. If TVL grows to $500M (capital inflow attracted by the yield), per-dollar yield drops to 0.37% APR — the **yield dilution paradox**: the yield attracts capital that dilutes the yield.

### 2.2 Points programs and pre-TGE farming

Protocols like EigenLayer, Ethena, and Hyperliquid used **points** — non-transferable credits redeemable for future tokens. The economics:

- Points create a **real option** on future token allocation.
- Sybil attacks: users split capital across many wallets to maximize points-per-dollar → protocols counter with minimum thresholds, soulbound identity, or activity requirements.
- Post-TGE, points convert to tokens at a fixed ratio → immediate sell pressure as farmers exit.

**Quantitative model**: points farming is a **negative-carry trade** if the expected token value < capital cost + impermanent loss + gas. Rational farmers farm only when

$$\mathbb{E}[V_{\text{points}}] > c_{\text{capital}} + \text{IL} + \text{gas}$$

## 3. Leveraged Yield Farming

### 3.1 Construction

Leveraged farming loops: deposit collateral → borrow stablecoin → provide liquidity to farm → repeat. Effective leverage on the LP position:

$$L = \frac{1}{1 - \text{LTV}_{\text{loop}}}$$

At 80% LTV single loop: $L = 5×$. A 5× leveraged farm amplifies both fee income and IL/ liquidation risk.

**Worked example 3.1.** Farm offers 30% APR base yield. With 5× leverage: gross yield = 150% APR, but liquidation occurs at ~20% adverse price move in the LP pair. If the pair has 40% annualized volatility, probability of a 20% move within a year is high (~70% under lognormal) — the leveraged position will be liquidated before harvest.

### 3.2 Risk decomposition for leveraged farms

$$\text{Risk} = \underbrace{\text{IL}}_{\text{AMM}} + \underbrace{\text{liquidation}}_{\text{lending leg}} + \underbrace{\text{emission decay}}_{\text{token price}} + \underbrace{\text{smart contract}}_{\text{code}}$$

The lending leg introduces a **cliff risk**: if collateral price drops below liquidation threshold, the entire leveraged position is seized — converting a yield farm into a forced seller of the farmed token at the worst time.

## 4. Yield Aggregators and Auto-Compounding

### 4.1 Auto-compounders

Yearn Finance, Beefy, and similar vaults automate:

1. Deposit user funds into optimal farm.
2. Periodically harvest reward tokens.
3. Swap rewards to underlying asset (via aggregator).
4. Redeposit compounded position.

The vault's exchange rate $e_t$ grows with compounded yield:

$$e_{t+1} = e_t \cdot \left(1 + \frac{y_t}{n}\right)^n$$

where $n$ is harvest frequency. More frequent harvesting = more gas but less reward-token price exposure.

### 4.2 Strategy risk

Yield aggregators concentrate risk:

- **Strategy contracts** are often upgradeable → admin key risk.
- **Auto-compound swaps** are sandwichable → MEV extraction reduces net yield.
- **Emergency withdrawal** mechanisms may have delays → exit risk during crashes.

## 5. Sustainable vs. Unsustainable Yield

### 5.1 Classification framework

| Yield source | Sustainability | Risk |
|---|---|---|
| Trading fees (AMM) | Sustainable if volume persists | IL, volume decay |
| Lending interest | Sustainable if borrow demand | Utilization risk |
| Liquidation fees | Sustainable but lumpy | Cascade risk |
| Staking rewards | Sustainable (protocol issuance) | Slashing, inflation dilution |
| Liquidity mining | Unsustainable (emission subsidy) | Emission end, token crash |
| Points/airdrop | Speculative | Sybil, TGE dump |
| Basis trade (delta-neutral) | Semi-sustainable | Funding reversal, exchange risk |

### 5.2 The "real yield" test

A protocol has **real yield** if rewards are funded by fees/revenue rather than token emissions:

$$\text{real yield} = \frac{\text{fee revenue to LPs}}{\text{TVL}}$$

vs.

$$\text{nominal yield} = \text{real yield} + \frac{\text{token emissions} \times P_T}{\text{TVL}}$$

When emissions end or token price falls, nominal yield collapses to real yield — often near zero for pure farming protocols.

## 6. Quantitative Metrics for Yield Farmers

| Metric | Definition | Use |
|---|---|---|
| APY vs. APR | Compounding frequency | Compare across protocols |
| TVL | Total value locked | Capacity/dilution |
| Emission schedule | Future token unlocks | Sustainability forecast |
| IL-adjusted yield | Fee yield - expected IL | Net profitability |
| Reward token beta | Correlation of reward token to farmed asset | Hedging need |
| Gas cost per harvest | On-chain cost | Minimum viable position size |

**Worked example 6.1.** Farm A: 25% APY, 50% from emissions (TOKEN at $0.10, mcap $50M). Farm B: 12% APY, 100% real yield. If TOKEN drops 50%, Farm A yield → ~12.5%, equalizing with B but with added volatility. The emission component is a **short-dated option** on token price.

## 7. Canonical References

- Werner et al. (2021). *Sok: Decentralized Finance (DeFi)*, arXiv.
- Schär (2021). *Decentralized Finance*, FRB.
- Daian et al. (2020). *Flash Boys 2.0: Frontrunning in Decentralized Exchanges*, IEEE S&P.
- Liu et al. (2022). *Blockchain Empowers DeFi: A Survey*, ACM.
- Messari/DefiLlama yield dashboards.

## 8. Exercises

1. A farm emits 5,000 TOKEN/day at $0.20 across $50M TVL. Compute APY. If TVL doubles, what is new APY?
2. Leveraged farm: deposit $10k, borrow $40k at 80% LTV, farm yields 40% APR on $50k LP position. Compute gross yield, liquidation price if collateral is ETH at $3k, and net yield after 5% liquidation probability.
3. Points program: expected airdrop 5% of supply to farmers. Supply 1B tokens, TGE price estimate $0.05. A farmer deposits $1M for 6 months. Expected return vs. 5% capital cost?
4. Explain why stablecoin-stablecoin farms (e.g., USDC/USDT) rarely have negative IL but also rarely have high yields — what is the equilibrium?
