---
title: "23.11 MEV and Sandwich Attacks: Market Microstructure of Public Blockchains"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/11_MEV_SANDWICH_ATTACKS.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.11 MEV and Sandwich Attacks: Market Microstructure of Public Blockchains

## 1. Introduction and Notation

**Maximal Extractable Value (MEV)** is the profit a block producer (miner/validator) or third party can extract by reordering, inserting, or censoring transactions within a block. Because the EVM mempool is public and transactions are deterministic, any actor who observes pending transactions can simulate their execution and construct profitable reorderings — a form of **frontrunning** impossible in traditional finance at this speed.

Formally, let a block $B = (\tau_1, \dots, \tau_n)$ be an ordered list of transactions. MEV is

$$\text{MEV} = \max_{\pi \in S_n} \sum_i \pi_i(\text{state}_{i-1}) - \text{baseline}$$

where $\pi$ is a permutation and $\pi_i$ the profit of transaction $i$ given the state left by predecessors. In practice, MEV is extracted via:

1. **Arbitrage**: backrunning DEX price discrepancies (most common, ~50–70% of MEV).
2. **Liquidations**: liquidating undercollateralized positions before others.
3. **Sandwich attacks**: frontrun + backrun a victim swap.
4. **JIT liquidity**: providing concentrated liquidity just before a large swap, removing after.
5. **Long-range attacks**: validator-level reordering for private order flow.






## 2. The Mempool as a Public Order Book

### 2.1 Mempool mechanics

Pending transactions propagate through a peer-to-peer gossip network. Each node maintains a mempool of valid, unconfirmed transactions. Key properties:

- **Public visibility**: anyone running a node sees pending transactions (unless using private relays like Flashbots Protect, MEV Blocker).
- **Fee ordering**: proposers typically order by effective gas price ($\text{maxFee} - \text{baseFee}$ priority fee), but can reorder arbitrarily within a block.
- **Simulation**: any actor can fork the EVM state locally, insert their transaction at any position, and measure profit — this is what MEV bots do at scale.

### 2.2 MEV-Boost and PBS

**Proposer-Builder Separation (PBS)** decouples block construction from block proposal:

- **Builders** (e.g., Beaver, Titan, Rsync) construct blocks maximizing MEV, bid for inclusion.
- **Proposers** (validators) select the highest-paying block via **MEV-Boost** relay.

This has professionalized MEV extraction: a small number of builders win ~90% of blocks, creating a **builder centralization** concern. Quantitatively, the builder market is an auction where expected MEV per block $\mathbb{E}[\text{MEV}]$ is bid away minus builder costs — proposer receives most of MEV as builder payment.

## 3. Sandwich Attacks

### 3.1 Mechanics

For a victim swap of size $\Delta x$ on a constant-product pool:

1. **Frontrun**: attacker buys the same asset, pushing price up.
2. **Victim executes**: at worse price due to frontrun.
3. **Backrun**: attacker sells, capturing the price impact.

Profit formula (simplified, ignoring fees):

$$\pi \approx \Delta x_v \cdot \left(\frac{\partial P}{\partial x}\right) \cdot \Delta x_a - \text{fees}$$

where $\Delta x_a$ is attacker frontrun size. Optimal frontrun size balances price impact vs. victim trade size.

**Worked example 3.1.** Pool $x = y = 1\text{M}$ USDC-ETH, victim buys 50k USDC of ETH. Attacker frontruns with 25k USDC buy. Price impact of frontrun ≈ $2.5\%$, victim gets ~2.5% worse price, attacker backruns selling at ~2.5% higher — capturing roughly half the victim's price impact ≈ $50k \times 0.025 / 2 \approx 625$ USD before gas/fees.

### 3.2 Detection and defense

- **Slippage protection**: victim sets `minOut`; sandwich bots must keep victim within tolerance, limiting extractable value.
- **Private order flow**: Flashbots Protect, MEV Blocker, private RPCs submit transactions directly to builders, bypassing public mempool.
- **Batch auctions**: protocols like CoW Swap use uniform-price batch clearing — all orders in a batch execute at the same price, eliminating intra-batch ordering MEV.
- **Encrypted mempools**: threshold encryption (e.g., Shutter Network) delays transaction visibility until inclusion.

### 3.3 Quantifying sandwich risk

For a DEX with daily volume $V$ and average trade size $\bar{t}$, sandwich profit potential scales with:

$$\text{MEV}_{\text{sandwich}} \approx \alpha \cdot V \cdot \mathbb{E}[\text{price impact}]$$

where $\alpha$ is the fraction of volume sandwichable (public mempool, no slippage protection). Empirical estimates (Daian et al. 2020; Qin et al. 2022) put total Ethereum MEV at ~$500M–$1B annually, with sandwich attacks ~10–20% of that.

## 4. Arbitrage MEV

### 4.1 Cross-DEX arbitrage

When price of asset $A$ differs between pools $P_1$ and $P_2$:

$$\pi = (P_2 - P_1) \cdot Q - \text{gas} - \text{fees}$$

where $Q$ is arbitrage size limited by pool depth. With gas ~$5–50 per transaction on L1 and sub-cent on L2s, only large discrepancies are profitable on L1; L2s see more frequent small arbs.

### 4.2 Liquidation MEV

When a lending position becomes liquidatable, liquidators compete to claim the bonus (5–10% of collateral). This is a **first-come-first-served auction** — bots monitor mempool for price moves and submit liquidation txs with high priority fees. The liquidation bonus is effectively MEV paid by the protocol/borrower.

**Worked example 4.1.** A $1\text{M}$ position at 80% LTV becomes liquidatable after 10% price drop. Liquidator repays $800\text{k}$ debt, seizes $880\text{k}$ collateral (10% bonus) → $80\text{k}$ profit. Multiple bots compete; winner pays priority fee to proposer, capturing most of the $80\text{k}$.

## 5. JIT Liquidity and Other Strategies

### 5.1 Just-in-time liquidity

For Uniswap v3 concentrated liquidity: a large swap creates predictable price impact. An attacker can:

1. Observe pending large swap in mempool.
2. Provide concentrated liquidity in the swap's price range.
3. Collect fees on the swap.
4. Remove liquidity immediately after.

This extracts LP fees without impermanent loss exposure — a pure MEV strategy. Estimated JIT extraction ~$10–50M annually on Ethereum.

### 5.2 Long-range MEV

Validators with significant stake can reorder transactions across multiple blocks or censor competing transactions — a form of **proposer-level MEV** beyond simple reordering. PBS mitigates but doesn't eliminate this; builder-validator collusion is a known concern.

## 6. MEV in L2s and Rollups

L2 sequencers (single-operator for OP Stack, centralized for most rollups) have **monopoly MEV extraction** — they can reorder all transactions in their sequencer. Mitigations:

- **App-level MEV protection**: CoW Swap batch auctions on Gnosis Chain.
- **Encrypted mempools**: Shutter, Penumbra.
- **Decentralized sequencing**: based rollups, espresso.

Quantitatively, L2 MEV is often *higher* per-transaction because sequencing is centralized and gas is cheap — bots extract more aggressively. However, L1 MEV remains larger in absolute terms due to TVL concentration.

## 7. DefiLlama/MEV Data and Metrics

Key metrics for MEV quantification:

| Metric | Source | Use |
|---|---|---|
| Daily MEV extracted | Flashbots MEV-Explore, EigenPhi | Market size |
| Sandwich attack volume | EigenPhi, Zerome | User harm |
| Builder market share | relay data | Centralization |
| Proposer MEV revenue | beaconcha.in | Validator economics |

## 8. Canonical References

- Daian et al. (2020). *Flash Boys 2.0: Frontrunning in Decentralized Exchanges*, IEEE S&P.
- Qin, Zhou, Livshits (2022). *Attacking the DeFi Ecosystem with Flash Loans*, USENIX.
- Flashbots documentation; MEV-Boost relay specs.
- Zhou et al. (2023). *SoK: Decentralized Finance (DeFi) Attacks*, IEEE S&P.
- Torres, Steichen, route2market (2021). *The Alignment Problem in DeFi*.

## 9. Exercises

1. A victim swaps 100 ETH→USDC on a pool with $10M liquidity. Estimate sandwich profit if attacker frontruns with 10% of victim size and price impact is linear.
2. Compare MEV extraction on Ethereum L1 (gas $20, block time 12s) vs. Arbitrum L2 (gas $0.10, block time 0.25s). Which sees more frequent smaller arbs?
3. A builder wins a block with $50k MEV opportunity. If MEV-Boost auction is competitive with 5 builders, what is expected payment to proposer?
4. Design a batch auction mechanism that eliminates sandwich MEV while preserving price discovery — what are the trade-offs?
