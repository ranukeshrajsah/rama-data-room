---
title: "23.9 DeFi Primitives: AMMs, Lending, Derivatives, and Yield"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/09_DEFI_PRIMITIVES_AMM_LENDING_DERIVATIVES_YIELD.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.9 DeFi Primitives: AMMs, Lending, Derivatives, and Yield

## 1. Introduction and Notation

DeFi protocols replicate traditional financial primitives — exchange, lending, derivatives, insurance — in composable smart contracts. This file derives the core quantitative machinery: constant-function market makers, overcollateralized lending with liquidation, on-chain derivatives, and yield aggregation. Throughout, $x$ and $y$ denote token reserves, $P$ price, and $L$ liquidity.

## 2. Automated Market Makers (AMMs)

### 2.1 Constant-product market maker (Uniswap v2/v3)

Uniswap v2 uses the invariant

$$x \cdot y = k$$

For a swap of $\Delta x$ input, output

$$\Delta y = y - \frac{k}{x + \Delta x (1 - f)} = \frac{y \cdot \Delta x (1-f)}{x + \Delta x (1-f)}$$

where $f = 0.3\%$ (v2) or $0.05\%$–$1\%$ (v3 tiers) is the fee. Spot price

$$P = \frac{y}{x}$$

**Slippage** for trade size $\Delta x$ relative to marginal price:

$$\text{slippage} = 1 - \frac{\Delta y / \Delta x}{P} = \frac{\Delta x (1-f)}{x + \Delta x (1-f)}$$

For small trades, slippage ≈ $(1-f)\Delta x / x$ — linear in trade size relative to reserve. **Worked example 2.1.** Pool with $x = y = 1\text{M}$ USDC-equivalent, fee 0.3%. A $100\text{k}$ buy: $\Delta y = 1\text{M} \cdot 100\text{k} \cdot 0.997 / (1\text{M} + 99.7\text{k}) \approx 90{,}700$. Price impact $= 1 - (90{,}700/100{,}000)/1 \approx 9.3\%$ — demonstrating why large trades must be split or routed through deeper pools/aggregators.

### 2.2 Concentrated liquidity (Uniswap v3)

v3 restricts liquidity to price ranges $[P_a, P_b]$. Within range, the pool behaves as a constant-product AMM with virtual reserves; at range boundaries, liquidity is withdrawn and the position becomes single-asset. The **capital efficiency** gain is

$$\text{efficiency} = \frac{P_b - P_a}{P_b + P_a} \cdot \frac{2}{\text{full-range equivalent}}$$

A $\pm 10\%$ range concentrates ~10× more liquidity than full-range, but requires active management (rebalancing) — the LP's return decomposes into fee income minus impermanent loss plus gas for rebalancing.

### 2.3 Impermanent loss (IL)

For a full-range v2 position, IL vs. hold-both is

$$\text{IL}(P) = \frac{2\sqrt{P}}{1 + P} - 1$$

where $P$ is the price ratio (new/old). At $P = 2$ (price doubles): $\text{IL} = 2\sqrt{2}/3 - 1 \approx -5.7\%$. At $P = 4$: $\text{IL} = 4/5 - 1 = -20\%$. IL is bounded below by $-1$ (as $P \to 0$ or $\infty$, position becomes entirely the depreciated asset).

**Net LP return** = fee income + IL + any incentives. A position is profitable iff fee APR exceeds IL rate + gas + management. Empirically, stablecoin pairs (low volatility) generate positive net returns; volatile pairs often negative for passive LPs.

### 2.4 Stable-swap invariants (Curve)

Curve's StableSwap uses a hybrid invariant interpolating constant-sum ($x + y = k$) for stable pairs and constant-product for volatile pairs:

$$A \cdot n^n \cdot \sum x_i + D = A \cdot n^n \cdot D + \frac{D^{n+1}}{n^n \prod x_i}$$

where $A$ is the amplification coefficient and $D$ the invariant. Higher $A$ → closer to constant-sum → lower slippage for stable pairs but higher IL risk for volatile pairs. This is why Curve dominates stablecoin and correlated-asset pools.

### 2.5 Weighted pools and Balancer

Balancer generalizes to weighted constant-product:

$$\prod_i x_i^{w_i} = k, \quad \sum_i w_i = 1$$

Spot price of asset $i$ in terms of $j$: $P_{ij} = (w_i / w_j)(x_j / x_i)$. Weighted pools (e.g., 80/20) offer asymmetric exposure — useful for single-sided liquidity provision.


## 3. Lending Protocols

### 3.1 Overcollateralized lending (Aave, Compound)

Users deposit collateral $C$ and borrow asset $B$ up to a loan-to-value (LTV) limit:

$$\text{max borrow} = \text{LTV} \cdot V_C, \quad \text{LTV}_{\text{ETH}} \approx 0.80,\; \text{LTV}_{\text{BTC}} \approx 0.75$$

**Health factor** (Aave):

$$HF = \frac{\sum_i V_{C,i} \cdot \text{LT}_i}{\text{total debt} \cdot \text{liq bonus}}$$

where $\text{LT}$ is liquidation threshold (higher than LTV to allow borrowing but trigger liquidation before insolvency). Liquidation when $HF < 1$.

**Liquidation mechanics**: liquidator repays $X\%$ of debt (typically 50–100% depending on protocol and position size), seizes collateral worth $X \cdot (1 + \text{bonus})$ where bonus ≈ 5–10%. This is a **Dutch auction** in some protocols (Liquity: collateral sold at a discount that rises over time).

**Worked example 3.1.** Deposit 10 ETH at $P = 3{,}000$ ($30\text{k}$ collateral, LTV 80%, LT 82.5%). Borrow 20k USDC. ETH drops to $2{,}800$: collateral $= 28\text{k}$, LT-adjusted $= 23{,}100$, debt $= 20\text{k}$, $HF = 23{,}100/20{,}000 \times (1/1.05) \approx 1.10$ — safe. At $P = 2{,}600$: collateral $= 26\text{k}$, LT-adjusted $= 21{,}450$, $HF = 21{,}450/(20{,}000 \times 1.05) \approx 1.02$ — near liquidation. At $P = 2{,}500$: $HF < 1$, liquidatable. The liquidation price solves

$$P_{\text{liq}} = \frac{\text{debt} \cdot (1 + \text{bonus})}{\text{LT} \cdot \text{collateral amount}}$$

### 3.2 Interest rate models

Aave/Compound use a **kinked utilization curve**:

$$r(U) = \begin{cases} r_0 + \frac{U}{U_{\text{kink}}}(r_{\text{kink}} - r_0) & U \le U_{\text{kink}} \\ r_{\text{kink}} + \frac{U - U_{\text{kink}}}{1 - U_{\text{kink}}}(r_{\max} - r_{\text{kink}}) & U > U_{\text{kink}} \end{cases}$$

where $U$ = utilization = borrows/supplies. Typical: $U_{\text{kink}} = 0.8$, $r_0 = 0\%$, $r_{\text{kink}} = 4\%$, $r_{\max} = 100\%$. The steep post-kink slope is designed to incentivize repayment before $U \to 1$ (which would freeze withdrawals). Borrow rate $r_b = r(U) \cdot U$; supply rate $r_s = r(U) \cdot U \cdot (1 - \text{protocol fee})$.

### 3.3 Liquidation cascades

When collateral price falls, liquidations sell collateral into the market, pushing price down further — a **positive feedback loop**. The cascade condition:

$$\frac{dP}{dt} < 0 \iff \text{liquidation volume} > \text{market absorption}$$

May 2021 and June 2022 cascades saw >$1\text{B}$ liquidated in hours. Mitigations: lower LTV for volatile assets, higher liquidation bonuses to attract arbitrageurs quickly, circuit breakers (rare on-chain), and overcollateralization buffers.

## 4. On-Chain Derivatives

### 4.1 Perpetual swaps

Perpetuals are futures with no expiry, pegged to spot via **funding rate** payments every 8h:

$$\text{funding} = \text{premium index} + \text{interest rate}$$

where premium index = clamp(impact price - index price, ±0.05%). If perp trades above spot, longs pay shorts — incentivizing convergence.

**Worked example 4.1.** Perp at $3{,}010$ vs index $3{,}000$: premium $= 10/3000 = 0.33\%$, capped at 0.05% per 8h → funding ≈ 0.05% + 0.01% interest = 0.06%/8h ≈ 6.6% APR paid by longs to shorts. A delta-neutral basis trade: long spot, short perp → earns funding ~6.6% APR minus fees — the core strategy behind "cash-and-carry" crypto basis trades.

### 4.2 Options on-chain

- **LYNX, Premia, Dopex**: options AMMs using virtual reserves or order books.
- **Deribit** (off-chain but dominant): BTC/ETH options with ~$30B notional OI. Black-Scholes implied vols trade at a persistent premium to realized — the **variance risk premium** exists in crypto as in equities.

### 4.3 Synthetic assets

Synthetix issues synthetic tokens tracking real-world assets (sTSLA, sGold) backed by SNX collateral at 400–800% ratios. The synthetic price = oracle price × collateral health factor; if SNX collateral falls, synths depeg — synthetic assets inherit oracle and collateral risk simultaneously.

## 5. Yield Aggregation and Strategies

### 5.1 Yield sources decomposition

Total DeFi yield $y$ on a position decomposes:

$$y = y_{\text{fees}} + y_{\text{incentives}} + y_{\text{liquidation}} + y_{\text{basis}} + y_{\text{staking}}$$

where $y_{\text{incentives}}$ (liquidity mining emissions) is typically unsustainable — funded by token inflation, not protocol revenue — and decays as emissions schedule ends or token price falls.

### 5.2 Leveraged looping

Recursive leverage on lending: deposit collateral → borrow → swap to collateral asset → redeposit → repeat. Effective leverage $L = 1/(1 - \text{LTV})$ for single loop. At LTV 80%, max leverage = 5×. Liquidation risk compounds: a 20% adverse move wipes equity at 5× leverage. Quantitatively, leveraged looping converts a spot position into a leveraged long with liquidation price

$$P_{\text{liq}} = P_0 \left(1 - \frac{1}{L} \cdot \frac{1}{\text{LTV}}\right)$$

## 6. Canonical References

- Uniswap v2/v3 whitepapers; Adams et al. (2021) *Uniswap v3 Core*.
- Angeris & Chitra (2020). *Improved Price Oracles: Constant Function Market Makers*, arXiv.
- Aave/Compound documentation; liquidation mechanics per protocol docs.
- Schär (2021). *Decentralized Finance*, FRB.
- Zhang et al. (2020). *High Frequency Trading on Decentralized On-Chain Exchanges*, IEEE.
- Angeris, Kao, Chiang, Chitra, Evans, Park (2022). *An Analysis of Uniswap Markets*, Cryptoeconomic Systems.

## 7. Exercises

1. Compute the output and effective price for a 50k USDC→ETH swap in a pool with reserves 2M/2M ETH-USDC at 0.3% fee.
2. An LP deposits into a ±20% concentrated position vs. full range. If fee APR is 15% and price stays in range, compare capital efficiency and IL.
3. Aave: 15 ETH collateral at $3k, borrow 33k USDC at LT 82.5%, bonus 5%. Find liquidation price and max borrow before HF=1.
4. A perp trades at a 0.02% premium over index; funding = premium + 0.01% interest every 8h. Annualized funding rate? If you run cash-and-carry with $1M, what is annual yield before fees?
