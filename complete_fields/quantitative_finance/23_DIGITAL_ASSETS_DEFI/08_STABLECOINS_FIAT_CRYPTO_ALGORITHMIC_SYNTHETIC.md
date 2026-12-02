---
title: "23.8 Stablecoins: Design, Mechanics, and Failure Modes"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/08_STABLECOINS_FIAT_CRYPTO_ALGORITHMIC_SYNTHETIC.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.8 Stablecoins: Design, Mechanics, and Failure Modes

## 1. Introduction and Notation

A **stablecoin** is a crypto asset engineered to maintain a target price (typically $1.00 USD). Stablecoins are the settlement asset of DeFi — ~$150B+ combined market cap (USDT + USDC dominate ~80%) — and function as the unit of account for lending, trading, and collateral. This file covers the four design families, the quantitative mechanics of pegs, and the empirical record of failures.

Let $P_t$ be the stablecoin's market price and $R_t$ the redemption/issue mechanism. The design goal is

$$\lim_{t \to \infty} P_t = 1 \quad \text{with bounded deviation } |P_t - 1| \le \delta$$

## 2. Fiat-Backed (Reserve-Collateralized) Stablecoins

### 2.1 Mechanics

Issuer maintains reserves $\mathcal{R}$ of cash/T-bills/money-market funds backing outstanding supply $S$:

$$\text{Reserve ratio} = \frac{\mathcal{V}(\mathcal{R})}{S} \ge 1 \quad \text{(fully reserved)}$$

Redemption: holder sends $1$ stablecoin → receives $1$ USD (minus fees). Issuance: deposit $1$ USD → receive $1$ stablecoin.

**USDT (Tether)**: ~$120B supply, reserves disclosed quarterly as ~85% T-bills, ~10% cash, remainder "other" incl. secured loans and—historically—commercial paper. Attestations by BDO (not full audits). Depegs observed: 2017–18 ($0.85–0.92), March 2023 SVB crisis ($0.95), May 2022 ($0.95).

**USDC (Circle)**: ~$35B supply, monthly attested reserves ~100% in cash + short-dated T-bills held at BlackRock-managed portfolio. Mint/redeem restricted to authorized participants (KYC'd); secondary market provides retail access.

### 2.2 Quantitative peg mechanics

Depeg risk decomposes into:

1. **Reserve risk**: probability that $\mathcal{V}(\mathcal{R}) < S$ (credit, duration, or fraud).
2. **Run risk**: redemption demand exceeding liquid reserves — Tether holds only ~1–3% as cash; the rest in T-bills has a settlement lag. A redemption wave of >3% of supply cannot be met instantly.
3. **Regulatory risk**: freeze authority (USDC/USDT both have `blacklist` functions), delisting from exchanges, or reserve-account seizures.

**Worked example 2.1.** USDT supply $S = 120\text{B}$; liquid cash $= 3\text{B}$, rest in 3-month T-bills. A redemption wave of $10\text{B}$ in 24 hours: $3\text{B}$ paid immediately, remaining $7\text{B}$ requires T-bill liquidation — feasible at a small discount but with settlement delay of T+1 to T+2. Secondary-market price gaps down because sellers cannot redeem instantly. The peg is therefore *state-dependent*: robust to small flows, fragile to runs exceeding liquid reserves.

### 2.3 Attestation vs. audit gap

Fiat-backed stablecoins publish **attestations** (accountant confirms reserves exist at a point in time) rather than full audits (opinion on internal controls). For quant purposes, the relevant metric is **verified liquid reserve coverage**:

$$\text{coverage} = \frac{\text{cash} + \text{overnight-repoable securities}}{S}$$

USDC ≈ 100% T-bills+cash but T-bill liquidation is T+1; effective instant liquidity maybe ~10–20% of supply.

## 3. Crypto-Backed Stablecoins (Overcollateralized)

### 3.1 DAI / Sky (formerly MakerDAO)

DAI is soft-pegged to USD via **overcollateralized vaults**: users deposit ETH (and other assets) into CDPs (collateralized debt positions), minting DAI at a minimum collateralization ratio (MCR), historically 150%:

$$\text{max DAI mintable} = \frac{V_{\text{collateral}} \cdot \text{LTV}}{1}$$

with liquidation when $V_{\text{collateral}} / \text{debt} < \text{MCR}$.

**Stability fee**: borrowers pay a variable rate $s$ on debt; when DAI trades above $1, governance raises $s$ to incentivize repayment (supply contraction); below $1, lowers $s$ to encourage borrowing (supply expansion). This is an **algorithmic interest-rate peg** — a monetary-policy rule analogous to a Taylor rule.

$$s_t = s_{t-1} + \alpha \cdot \text{clip}(P_t - 1, -\delta, +\delta)$$

### 3.2 Liquidity coverage ratio (LCR) analog

For DAI, the relevant solvency metric is the **system collateralization ratio**:

$$\text{SCR} = \frac{\sum_i V_i \cdot \text{LTV}_i}{\text{DAI supply}}$$

Post-2023 "Endgame" upgrades, Sky added USDC/USDS reserves and real-world assets, diluting crypto-collateral purity but raising SCR stability.

## 4. Algorithmic Stablecoins — The UST/LUNA Collapse

### 4.1 Design

Terra's UST was an **algorithmic seigniorage** stablecoin: 1 UST could be redeemed for $1 of LUNA (burned/burned mechanism). When UST < $1, arbitrageurs burned UST and minted LUNA, expanding LUNA supply; when UST > $1, the reverse. The peg relied on **credible future redemption demand** rather than exogenous collateral.

### 4.2 The death spiral (May 2022)

Quantitative anatomy of the collapse:

1. **Trigger**: large coordinated withdrawals from Anchor Protocol (UST yield vault offering ~20% APY) and LFG Reserve selling.
2. **Feedback loop**: UST depeg → arbitrage burns UST → mints LUNA → LUNA price falls → collateral value falls → more UST selling → deeper depeg.
3. **Death spiral math**: with LUNA supply hyperinflating from redemption arbitrage, price $P_{\text{LUNA}} \propto 1/S_{\text{LUNA}}$ under constant demand; as $S \to \infty$, $P \to 0$, destroying the redemption backing entirely.

**Worked example 4.1.** Suppose $10\text{B}$ UST is redeemed when LUNA market cap is $20\text{B}$. Burning $10\text{B}$ UST mints $10\text{B}$ new LUNA — doubling LUNA supply and halving its price (constant demand). The next redemption wave faces half the backing value, triggering further minting. After $n$ waves, $P_{\text{LUNA}} \approx P_0 / 2^n$ — exponential collapse in ~5 waves.

### 4.3 Lessons for stablecoin design

- **No exogenous collateral = reflexive backing**: the stablecoin's own ecosystem token is the collateral, creating circularity.
- **Yield subsidies are unsustainable**: Anchor's 20% APY was funded by LFG reserves, a finite Ponzi-like subsidy.
- **Bank-run dynamics apply**: fractional or reflexive backing is vulnerable to the same Diamond-Dybvig logic as fractional-reserve banking.

## 5. Synthetic and Hybrid Designs

- **Synthetic USD (sUSD, now Synthetix v3)**: minted against SNX collateral at overcollateralization ratios; tracks an oracle price of USD. Exposed to SNX price and oracle risk.
- **Hybrid fiat+crypto**: USDS (Sky) backed by USDC + crypto collateral; USDe (Ethena) uses **delta-neutral hedging**: deposit ETH/stablecoins, short an equivalent perp position to hedge, earn funding-rate yield + staking yield. USDe ~$15B+ demonstrates that **crypto-native basis trades can produce stable yield** — but the strategy is exposed to exchange/bridge/counterparty risk and funding-rate reversals.

### 5.1 Ethena's delta-neutral construction

Deposit $1$ of collateral → mint $1$ USDe → short $1$ of ETH/BTC perpetuals. Net delta ≈ 0; yield = funding rate received on shorts + staking rewards on collateral. The risk: funding rates can go negative (shorts pay), exchange insolvency, or collateral liquidation cascades. Quantitatively, USDe yield ≈ $E[\text{funding}] + r_{\text{stake}} - c_{\text{ops}} - \text{tail risk}$.

## 6. Comparative Framework

| Design | Backing | Peg mechanism | Failure mode |
|---|---|---|---|
| Fiat-backed | Cash/T-bills | Redemption arbitrage | Reserve fraud, run, regulation |
| Crypto-backed | Overcollateralized crypto | CDP + stability fee | Collateral crash, liquidation cascade |
| Algorithmic | Reflexive token | Seigniorage arbitrage | Death spiral (UST) |
| Synthetic | Crypto + oracle | Mint/redeem vs oracle | Oracle manipulation, collateral risk |
| Delta-neutral | Hedged perp | Funding + staking yield | Exchange risk, funding reversal |

## 7. Canonical References

- Tether/Circle attestation reports (quarterly/monthly).
- Lyons & Viswanath-Natraj (2023). *What Keeps Stablecoins Stable?*, J. Int. Money and Finance.
- Gorton & Zhang (2023). *Taming Wildcat Stablecoins*, NBER.
- Fei Protocol post-mortems; Terra/Do Kwon proceedings (SEC v. Terraform Labs, 2023).
- Ethena documentation; Schär (2021) DeFi taxonomy.

## 8. Exercises

1. Model a fiat-backed stablecoin with $S=50\text{B}$, cash 5%, T-bills 95% (3-month duration). Compute the max instant redemption capacity and the T+1 settlement need for a 10% redemption wave.
2. For DAI with MCR=150% and ETH collateral at $P_{\text{ETH}}$, find the ETH price at which a vault with 100 ETH collateral and 60k DAI debt liquidates.
3. Reproduce the UST death-spiral: starting LUNA price $80, supply $1T; each redemption wave doubles LUNA supply. After 5 waves, what is implied LUNA price?
4. Ethena USDe: collateral yield 4%, funding rate avg 8% APR, ops cost 1%. Compute net yield. If funding turns to -2% APR, what is the yield?
