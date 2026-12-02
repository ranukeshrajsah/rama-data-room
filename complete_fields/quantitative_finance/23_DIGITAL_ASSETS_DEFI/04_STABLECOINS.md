---
title: 23.4 Stablecoins
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/04_STABLECOINS.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.4 Stablecoins

## 1. Definition and Design Space

A **stablecoin** is a cryptoasset designed to maintain a stable value relative to a reference unit — almost always the US dollar, occasionally a basket (e.g., EUR, gold, CPI). Stability is achieved through four mechanisms, often combined:

1. **Fiat backing with reserve assets** (USDT, USDC, PYUSD): each token redeemable 1:1 for dollars held in reserves (cash, T-bills, repo). Stability is a legal/operational claim, not an algorithmic one.
2. **Crypto-collateralized over-collateralization** (DAI/USDS, crvUSD): token backed by volatile crypto collateral exceeding the liability; stability via liquidation of collateral when price falls.
3. **Algorithmic seigniorage / partial collateral** (historical: UST/Luna, FRAX hybrid): supply adjusts via bonding curves or algorithmic mint/burn; historically catastrophic when reflexivity fails.
4. **Hybrid / interest-bearing** (sDAI, USDe via Ethena): yield-bearing wrapper or synthetic dollar backed by delta-neutral derivatives positions.

The unifying invariant: at redemption or arbitrage equilibrium,

$$P_{\text{stablecoin}} \approx P_{\text{reference}} \quad \text{and} \quad \text{redemption value} \approx \text{reference}.$$

Deviations from peg create arbitrage opportunities that should, in equilibrium, restore the peg — but arbitrage requires working redemption/issuance rails, which fail precisely during stress.



## 2. Fiat-Backed Stablecoins

### 2.1 Reserve structure and transparency

USDC (Circle) holds reserves in US Treasury bills, repo, and cash at BNY Mellon; monthly attestations by Deloitte. USDT (Tether) historically held commercial paper and opaque bank deposits; attestations (now by BDO/others) show increasing T-bill allocation. PYUSD (PayPal) holds similar instruments.

Quantitative risk factors:

- **Duration risk**: T-bill-heavy reserves are short-duration (safe), but commercial-paper or longer-duration holdings expose stablecoin NAV to rate risk. In March 2023, USDC held $3.3B at Silicon Valley Bank; SVB's failure froze ~$3.3B of reserves → USDC depegged to $0.88 on secondary markets within hours. This is a **bank-run-on-reserves** event transmitted through a stablecoin.
- **Counterparty concentration**: reserves at a single custodian bank create correlated failure risk.
- **Redemption gating**: issuers can suspend redemptions (USDT has done so for specific addresses); redemption minimums ($100k+ for USDC institutional) exclude retail from arbitrage, weakening peg defense.
- **Attestation lag**: monthly attestations are point-in-time; intramonth liquidity stress is invisible until next report.

### 2.2 Peg defense mechanics

For a fiat-backed coin, the arbitrage loop is:

- $P < 1$: buy stablecoin at discount, redeem at par → profit $1 - P$ per token.
- $P > 1$: mint at par (deposit $1), sell at premium → profit $P - 1$.

This requires (i) redemption capacity, (ii) minting capacity, (iii) arbitrageurs with fiat access. During March 2023 USDC depeg, arbitrageurs were constrained by (i) frozen reserves and (iii) weekend timing (SVB failed Friday, markets reopened Monday) — the peg restored only after FDIC backstop announcement.

**Worked example 2.1.** Suppose USDC trades at $0.97 with redemption capacity $5B/day and mint capacity $2B/day. Arbitrageurs can close a $0.03 spread up to $5B/day → full peg restoration within hours *if* reserves are liquid and trust holds. The observed 13% depeg (to $0.87) implies either reserve impairment fears or redemption freeze — i.e., the market was pricing a credit event, not a liquidity event.

### 2.3 Regulatory classification

USDT/USDC sit at the intersection of:

- **Money transmission** (US state MTLs, FinCEN MSB rules).
- **Securities**: if deemed an investment contract or if yield is offered (e.g., Coinbase's USDC rewards were structured to avoid securities classification by not paying yield directly).
- **MiCA (EU)**: "e-money tokens" (EMTs) require e-money license, 1:1 reserve in EU credit institutions, redemption at par; "asset-referenced tokens" (ARTs) face additional requirements. USDT/USDC must comply for EU users.
- **GENIUS Act (US, 2025)**: federal stablecoin framework requiring 1:1 reserves in specified safe assets, monthly disclosures, no algorithmic stablecoins for payment stablecoins.

## 3. Crypto-Collateralized Stablecoins

### 3.1 CDP design (DAI/USDS)

MakerDAO's design: user deposits ETH (and later other collateral) into a **Collateralized Debt Position (CDP)**, mints DAI stablecoins up to a collateralization ratio. Example:

- Deposit 10 ETH worth $3,000 → mint up to 2,000 DAI at 150% collateralization.
- If ETH price drops such that collateralization falls below 150%, position becomes eligible for liquidation.
- Liquidation: auction collateral to cover debt + penalty (stability fee + liquidation penalty ~13%).

Parameters: per-collateral-type debt ceiling, liquidation ratio (varies 125%–400%+), stability fee (borrow rate). Governance (MKR/SKY token holders) sets these via executive votes.

**Quantitative risk**: liquidation cascades in volatile markets. March 2020 "Black Thursday": ETH dropped ~50% in hours; MakerDAO liquidated ~$8M of collateral, but many auctions failed because bidders were also under-margined → bad debt. Mitigations: higher collateralization for volatile assets, multiple collateral types, OSM (oracle security module) delay to prevent oracle manipulation.

### 3.2 crvUSD and newer designs

Curve's crvUSD uses **LLAMMA** (Liquidity-Loan AMM): a specialized AMM where the collateral itself is the liquidity — as price moves, the position converts between stable and volatile exposure. This reduces liquidation risk by soft-liquidating through the AMM curve rather than hard liquidation events. Interesting hybrid: stability mechanism without traditional CDP liquidation.

### 3.3 Liquity and redemption mechanisms

Liquity (BOLD/LUSD) introduces a **redemption mechanism**: if LUSD trades above $1, anyone can redeem 1 LUSD for $1 worth of ETH collateral. This creates a hard floor on the stablecoin price (unlike soft pegs). Cost: redemption can drain collateral during stress; LUSD has historically traded $0.95–$1.05.

## 4. Algorithmic Stablecoins and Historical Failures

### 4.1 UST/Luna collapse (May 2022)

Terra's UST was an algorithmic stablecoin backed by LUNA. Mechanism:

- Mint 1 UST: burn $1 of LUNA (algorithmic "peg" via seigniorage).
- Redeem 1 UST: burn UST, mint $1 of LUNA.

This is a reflexive system: UST demand → LUNA burn → LUNA price up → UST confidence up → more UST demand. When confidence broke (Anchor protocol stopped subsidizing ~20% yield, large withdrawals), the arbitrage loop reversed:

1. UST fell below $1 → arbitrageurs redeemed UST for LUNA → LUNA supply exploded.
2. LUNA price collapsed → collateral backing UST evaporated.
3. Death spiral: UST went from $1 to $0.10 in ~72 hours; LUNA from $80 to ~$0.00001.

Total loss ~$40B. Lessons: algorithmic pegs without exogenous collateral are inherently unstable under reflexive attacks; high yield subsidized by inflation is a ponzinomic signal.

### 4.2 FRAX fractional-algorithmic

FRAX targets fractional collateralization: partially collateralized by USDC/USDT, partially algorithmic via FXS seigniorage. More resilient than pure algorithmic but still dependent on FXS demand. Never depegged catastrophically but trades $0.98–$1.02.

### 4.3 Modern attempts

- **Ethena USDe**: synthetic dollar backed by delta-neutral ETH/BTC spot-perp positions. Yield from funding rates (~10–30% in bull markets). Risk: funding rate collapse, exchange counterparty risk, smart contract risk. USDe reached ~$6B+ supply by late 2024.
- **FDUSD, TUSD, USDP**: smaller fiat-backed coins with varying reserve quality.

## 5. Yield-Bearing and Synthetic Dollars

### 5.1 sDAI / sUSDe wrappers

Staked/receipt tokens accrue yield automatically via exchange rate: $1 sDAI claims $1.05 DAI after a year. Exchange rate mechanism:

$$\text{Rate}_t = \frac{\text{TotalAssets}_t}{\text{TotalShares}_t}, \quad \text{Share price appreciates as yield accrues.}$$

### 5.2 Synthetic dollar via delta-neutral basis trade

Ethena's USDe: deposit ETH → short equivalent ETH perp → receive yield from funding rate + staking yield. The position is market-neutral (delta = 0) but exposed to:

- **Funding rate risk**: if funding goes negative, shorts pay longs → yield evaporates.
- **Exchange counterparty risk**: positions held on centralized exchanges (Binance, Bybit, OKX) → custodial risk.
- **Liquidation risk**: if collateralization management fails during volatility.
- **Smart contract risk**: custody contract bugs.

Quantitatively, USDe yield ≈ staking yield (~3%) + average funding rate (~10–20% annualized in bull markets). This is a leveraged basis trade packaged as a stablecoin — the risk is that funding rates can go deeply negative for extended periods.

## 6. Peg Stability and Arbitrage Mechanics

### 6.1 Theoretical framework

Model stablecoin price $P_t$ as mean-reverting to peg $P^* = 1$:

$$dP_t = -\lambda(P_t - 1)dt + \sigma dW_t + J_t$$

where $J_t$ is jump component for credit/depeg events. The mean-reversion speed $\lambda$ depends on arbitrage capacity and reserve liquidity.

Empirical estimates: USDC/USDT show $\lambda \approx 5–20$ per day in normal conditions (half-life of deviation ~1–3 hours), collapsing to near-zero during stress.

### 6.2 Depeg events catalog

| Date | Coin | Low | Cause |
|---|---|---|---|
| Mar 2023 | USDC | $0.87 | SVB reserve freeze |
| May 2022 | UST | $0.10 | Algorithmic death spiral |
| Jun 2022 | USDT | $0.95 | Celsius/3AC contagion fears |
| Nov 2022 | USDC | $0.97 | FTX contagion |
| Mar 2023 | USDe | $0.98 | Brief panic |
| Aug 2024 | USDe | $0.65 | Yen carry unwind panic (brief) |

Pattern: depegs cluster around systemic crypto stress and TradFi contagion events. Stablecoins are not risk-free; they are **short-duration credit instruments with crypto liquidity risk**.

## 7. Regulatory and Quantitative Monitoring

### 7.1 Key metrics for stablecoin risk dashboards

- **Secondary market price** (Coinbase, Kraken, Binance) — real-time peg deviation.
- **Reserve attestations** — composition, custodian, audit frequency.
- **Redemption queue / capacity** — how much can be redeemed per day.
- **Exchange netflows** — stablecoin inflows predict buying pressure.
- **DeFi integration** — TVL in protocols accepting the stablecoin as collateral.

### 7.2 Portfolio implications

Stablecoins function as the **settlement layer and collateral base** for DeFi. A stablecoin depeg propagates to:

- Lending protocols using it as numéraire → mass liquidations.
- LP pools → impermanent loss amplification.
- Perp funding rates → distorted basis.

For institutional allocation, treat stablecoins as **cash equivalents with counterparty risk** — not risk-free. Diversify across USDC/USDT/DAI/USDe; monitor reserve attestations monthly; stress-test depeg scenarios (e.g., 5% depeg → protocol losses).

## 8. Open Problems

1. Optimal reserve composition for fiat-backed stablecoins (duration, custodian diversification).
2. Design of algorithmic seigniorage that survives reflexive attacks.
3. Cross-chain stablecoin interoperability (bridged USDC vs. native).
4. Regulatory harmonization (US GENIUS Act vs. EU MiCA vs. offshore).
5. Yield-bearing stablecoins and securities classification.

## 9. References

- Gorton & Zhang (2020), *Taming Wildcat Stablecoins*.
- Lyons & Viswanath-Natraj (2023), *What Keeps Stablecoins Stable?*
- Auer & Tercero-Lucas (2023), *Capitalizing on Crypto's Run*.
- Eichengreen (2024), *Stablecoins: The Quest for Safety*.
- Circle/Paxos attestations; Tether quarterly reports.
- GENIUS Act (2025); MiCA (EU) 2023/1114; FATF R.16.
