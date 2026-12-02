---
title: "23.13 Cross-Chain Bridges: Lock-and-Mint, Burn-and-Mint, and Trust Assumptions"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/13_CROSS_CHAIN_BRIDGES.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.13 Cross-Chain Bridges: Lock-and-Mint, Burn-and-Mint, and Trust Assumptions

## 1. Introduction and Notation

Cross-chain bridges enable asset and message transfer between blockchains. They are the **largest attack surface in DeFi**: cumulative bridge exploits exceed $2B (2021–2023), with individual losses up to $625M (Ronin, Mar 2022) and $320M (Wormhole, Feb 2022). This file covers bridge architectures, security models, and quantitative risk assessment.

A bridge must solve: **how does chain A know that chain B executed a transaction?** The answer determines the trust model.

## 2. Bridge Architectures

### 2.1 Lock-and-mint (custodial)

Tokens are locked on chain A in a vault; equivalent wrapped tokens are minted on chain B.

$$\text{Chain A: lock } x \text{ tokens} \to \text{Chain B: mint } x \text{ wrapped tokens}$$

Examples: WBTC (Bitcoin→Ethereum), most wrapped assets. Security = **custodian honesty + vault security**. If the custodian is compromised or the vault keys leaked, wrapped tokens become unbacked.

**Worked example 2.1.** WBTC custodian (BitGo multisig) holds 100k BTC backing 100k WBTC. A $2B BTC price move doesn't affect backing ratio, but a custodian key compromise could mint unbacked WBTC → depeg. Quantitative risk = $P_{\text{custodian compromise}} \times \text{TVL}$.

### 2.2 Burn-and-mint (native)

Tokens are burned on chain A and minted on chain B by the destination chain's protocol — requires both chains to recognize the same asset standard (e.g., Cosmos IBC, Polkadot XCMP). Security = **both chains' consensus + light client verification**.

### 2.3 Liquidity networks (market makers)

Users swap assets on chain A for assets on chain B via a network of liquidity providers who front capital on both chains. Examples: THORChain, Chainflip, Across.

Security = **LP solvency + oracle for exchange rates**. LPs take inventory risk; if a chain halts or oracle fails, LPs are stuck.

### 2.4 Light-client bridges

Chain B runs a light client of chain A, verifying chain A's consensus proofs. Examples: Cosmos IBC, Rainbow Bridge (Near→Ethereum), some zk bridges.

Security = **cryptographic verification of chain A's consensus**. Strongest trust model but requires chain A to have light-client-friendly consensus (PoS with deterministic finality preferred).

### 2.5 Optimistic and ZK bridges

- **Optimistic**: assume messages are valid; allow challenge period (7 days typical) for fraud proofs. Examples: Optimism's canonical bridge, Arbitrum's bridge.
- **ZK**: prove message validity via zero-knowledge proofs. Examples: zkBridge, Polyhedra, Succinct.

Security = **optimistic: challenge mechanism + honest challengers; ZK: proof system soundness**.

## 3. Bridge Security Models

| Model | Trust assumption | Failure mode | Example exploits |
|---|---|---|---|
| Custodial lock-and-mint | Custodian keys | Key compromise, rug | Ronin ($625M), Harmony ($100M) |
| Light client | Chain consensus | Consensus bug, light client bug | Wormhole ($320M — signature verification bypass) |
| Liquidity network | LP honesty + oracles | Oracle manipulation, LP bank run | THORChain exploits |
| Optimistic | Challenge mechanism | Collusion, challenge failure | Nomad ($190M — message replay) |
| ZK | Proof soundness | Proof system bug | (theoretical, fewer incidents) |

## 4. Quantitative Risk Assessment

### 4.1 Bridge risk decomposition

$$\text{Risk}_{\text{bridge}} = P_{\text{exploit}} \times \text{TVL}_{\text{bridge}} + \text{opportunity cost of lockup}$$

For a bridge with $500\text{M}$ TVL and historical exploit rate of 2%/yr, expected annual loss = $10\text{M}$ — a 2% "insurance premium" equivalent. Users should demand yield > this premium to justify bridging.

### 4.2 Empirical exploit rates

| Bridge type | TVL share | Exploit frequency | Avg loss |
|---|---|---|---|
| Custodial | ~40% | High | $100M+ |
| Light client | ~20% | Low | Variable |
| Liquidity network | ~15% | Medium | $10–50M |
| Optimistic | ~15% | Medium | $50–200M |
| ZK | ~10% | Very low | (few incidents) |

### 4.3 Worked example 4.1

A user wants to move $10\text{M}$ USDC from Ethereum to Arbitrum. Options:

- **Canonical bridge** (optimistic): 7-day challenge, gas ~$50, risk = challenge failure (~0.1% historically) + sequencer downtime.
- **Across** (liquidity network): instant, fee ~0.1% = $10k, risk = LP insolvency + oracle.
- **Stargate** (LayerZero): instant, fee ~0.05%, risk = LayerZero validator set compromise.

Expected cost comparison: canonical = $10\text{M} \times 0.001 + $50 = $10{,}050$; Across = $10k + $10\text{M} \times 0.001 = $20k$; Stargate = $5k + $10\text{M} \times 0.002 = $25k$. Canonical is cheapest but locks capital 7 days — opportunity cost matters.

## 5. Bridge Design Trade-offs

### 5.1 Security vs. capital efficiency

- **Custodial**: high capital efficiency (no lockup on source chain beyond vault), low security.
- **Light client**: high security, high capital cost (must run full node or light client).
- **Liquidity network**: instant settlement, LP capital at risk.
- **ZK**: high security + capital efficiency, high proving cost + complexity.

### 5.2 Interoperability vs. sovereignty

Bridges create **shared security** but also **shared failure**: a bug in one bridge can drain assets on multiple chains. This is why institutional DeFi prefers **canonical bridges** (native to the rollup/L2 design) over third-party bridges.

## 6. Case Studies

### 6.1 Ronin Bridge (Mar 2022, $625M)

Validator set of 9; attacker compromised 5 keys (including via Axie Infinity insider). Lesson: **small validator sets are vulnerable to social engineering + key compromise**.

### 6.2 Wormhole (Feb 2022, $320M)

Signature verification bypass in Solana-side contract allowed minting 120k wETH unbacked. Lesson: **implementation bugs in light client verification are catastrophic**.

### 6.3 Nomad (Aug 2022, $190M)

Message replay due to uninitialized root in optimistic bridge. Lesson: **optimistic bridges need robust initialization + upgrade governance**.

## 7. Canonical References

- Buterin (2021). *Chain Abstraction*; Ethereum.org bridge docs.
- Nomad post-mortem; Wormhole post-mortem; Ronin post-mortem.
- zkBridge paper; Polyhedra documentation.
- Chainlink CCIP; LayerZero documentation.

## 8. Exercises

1. Compare security models of WBTC (custodial) vs. Cosmos IBC (light client) vs. Across (liquidity network) for a $50M transfer. Which minimizes expected loss?
2. A bridge has $1B TVL and suffers a $200M exploit. What is the implied annual exploit rate? How should a DeFi protocol price bridge risk?
3. Design a ZK bridge for Ethereum→Solana: what proof system, what trust assumptions, what are the proving costs?
4. Explain why canonical bridges (L2→L1) are generally safer than third-party bridges, and when third-party bridges are necessary.
