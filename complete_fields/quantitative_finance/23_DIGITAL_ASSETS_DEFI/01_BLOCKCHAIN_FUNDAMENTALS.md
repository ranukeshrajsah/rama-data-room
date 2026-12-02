---
title: 23.1 Blockchain Fundamentals
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/01_BLOCKCHAIN_FUNDAMENTALS.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.1 Blockchain Fundamentals

## 1. Introduction and Definitions

A **blockchain** is a replicated, append-only ledger maintained by a distributed set of participants who reach agreement on its contents without a trusted central authority. The term conflates two separable components: the **distributed ledger** (data structure and replication protocol) and the **consensus mechanism** (the protocol by which nodes agree on which updates to accept). For quantitative finance, the relevant object is the ledger's ability to timestamp and order transactions in a way that makes certain forms of fraud (double spending, retroactive rewriting) computationally or economically infeasible.

Three properties matter financially:

1. **Censorship resistance**: no single party can block a valid transaction.
2. **Finality**: the probability of a confirmed transaction being reversed decays with confirmations.
3. **Verifiability**: any node can independently validate the entire state transition function.

### 1.1 Notation

Let the ledger state at height $h$ be $S_h$. A block $B_h = (H_{h-1}, \mathcal{T}_h, \pi_h, \tau_h)$ contains the hash of the parent block $H_{h-1}$, an ordered list of transactions $\mathcal{T}_h$, proof-of-work/proof-of-stake metadata $\pi_h$, and a timestamp $\tau_h$. The state transition is

$$S_h = F(S_{h-1}, \mathcal{T}_h)$$

where $F$ is deterministic given the protocol specification. In a **permissionless** system $F$ is public (e.g., Bitcoin's UTXO validation rules, Ethereum's EVM); in a **permissioned** system (Hyperledger Fabric, R3 Corda, enterprise ledgers) $F$ is defined by consortium governance and the validator set is known.

### 1.2 Cryptographic primitives

| Primitive | Construction | Financial role |
|---|---|---|
| Hash | SHA-256 (Bitcoin), Keccak-256 (Ethereum) | Block identity, commitment, Merkle proofs |
| Signature | ECDSA secp256k1, Ed25519, Schnorr | Authorization, non-repudiation |
| Merkle tree | $H_{\text{root}} = H\big(H(L) \| H(R)\big)$ | Compact proofs of inclusion |
| Commitment | Pedersen, hash-based | Privacy-preserving state (amounts hidden, integrity kept) |
| Zero-knowledge proof | zk-SNARK, zk-STARK, Bulletproof | Validity without disclosure |
| Threshold signature | FROST, GG20 | Distributed custody, MPC wallets |

The security of all of the above is *computational*: it rests on assumptions about the hardness of preimage/inverse problems and the infeasibility of solving elliptic-curve discrete logarithms. This is a qualitative difference from traditional finance, where control rests on legal enforceability — a point central to the oracle problem and cross-chain bridge design.

## 2. Distributed Ledger Architecture

### 2.1 Replication and consistency

Each node maintains a full or partial copy of $\{S_h\}$. The consensus layer solves the **Byzantine Generals Problem** (Lamport, Shostak & Pease 1982): agreement among $n$ parties tolerates $f$ arbitrary (Byzantine) faults only if $n \ge 3f+1$. Practical systems relax this via probabilistic finality (Nakamoto consensus), partially synchronous assumptions (BFT), or economic deterrence (slashing).

### 2.2 UTXO vs. account models

- **UTXO (Bitcoin)**: state is the set of unspent transaction outputs. $S = \{(txid_{\text{out}}, v, \text{scriptPubKey})\}$. A transaction consumes inputs and creates outputs; conservation $\sum v_{\text{in}} = \sum v_{\text{out}} + \text{fee}$ is enforced per transaction.
- **Account (Ethereum)**: state is a mapping $\text{address} \to (\text{nonce}, \text{balance}, \text{code}, \text{storage})$. Transactions mutate accounts directly.

The account model is far more convenient for complex financial contracts (DeFi); the UTXO model gives stronger per-transaction auditability. Quantitatively, UTXO systems require different on-chain analytics: entity graphs are reconstructed from co-spending heuristics rather than direct address balances.

### 2.3 Finality and reorgs

In Nakamoto-style chains, a block at depth $k$ can be orphaned with probability decaying roughly as

$$P(\text{reorg of depth } k) \sim \left(\frac{q}{p}\right)^k$$

where $p$ is the honest hashrate (or stake) share and $q = 1-p$ the adversary's. A common operational rule is $k = 6$ confirmations for Bitcoin ($P \approx 2^{-6}$ under $p = 0.9$ assumptions, far lower in practice because blocks arrive slowly relative to propagation). Exchanges typically require $k \in [2, 100]$ depending on asset and value-at-risk; large OTC settlements use probabilistic finality thresholds derived from adversarial hashrate estimates.

**Worked example 2.1.** Suppose an attacker controls $q = 30\%$ of hashrate. Probability that the honest chain leads at a given fork height is bounded by the gambler's-ruin result

$$P = 1 - \left(\frac{q}{p}\right)^z, \quad z = \text{deficit in blocks}.$$

For the attacker's private chain to catch up a 6-block deficit: $P(\text{success}) = (q/p)^6 = (0.3/0.7)^6 \approx 0.006$. At $q = 0.4$: $(0.4/0.6)^6 \approx 0.088$ — still material, which is why high-value transactions wait for more confirmations or use checkpointed finality.

## 3. Consensus Mechanisms

### 3.1 Proof of Work (PoW)

Miners find a nonce $n$ such that

$$H(H_{\text{prev}} \| \text{merkle root} \| n \| \text{timestamp} \| \text{bits}) < T$$

where $T$ is the difficulty target, adjusted every $2016$ blocks ($\sim$14 days) to target $600$ seconds per block:

$$\text{new target} = \text{old target} \times \frac{\text{actual time}}{\text{target time}}, \quad \text{clamped to } [\tfrac{1}{4}, 4] \times \text{old}.$$

Security is economic: reverting a confirmed transaction of value $V$ requires recomputing a heavier chain, costing $\approx (\text{hashrate} \times \text{time} \times \text{energy price})$. The **nothing-at-stake** problem does not arise because computation is rivalrous.

Drawbacks: energy consumption (Bitcoin ~150 TWh/yr, comparable to mid-size countries), ASIC centralization pressure, 51% attack cost as a function of hardware efficiency (ASIC vs. GPU asymmetry), and throughput ceiling $\approx$ 7 tx/s (Bitcoin) — 1 MB blocks every 600 s.

### 3.2 Proof of Stake (PoS)

Validators lock (stake) tokens $S_i$ and are selected to propose/attest blocks with probability proportional to stake. Ethereum's Gasper protocol (post-Merge, Sept. 2022) combines LMD-GHOST fork choice with a Casper-FFG finality gadget:

- **LMD-GHOST**: at each slot, validators attest to the head of the heaviest subtree, weighting each validator's vote by its *latest* message only.
- **FFG finality**: a checkpoint pair $(a, b)$ is *justified* if $\ge 2/3$ of stake votes for $b$ with source $a$; *finalized* if the next checkpoint also achieves $\ge 2/3$ votes on top of it. Finality is thus deterministic after two epochs (~12.8 min).

The security trade-off is the **nothing-at-stake / long-range attack**: validators can sign conflicting histories at zero marginal cost, so protocols add (i) slashing for double-signing ("evidence" transactions confiscate stake), (ii) weak subjectivity checkpoints (light clients must trust a recent finalized state), and (iii) inactivity leak to penalize non-participation.

Slashing economics: a slashable offense typically removes $1/32$ of stake immediately plus a correlation penalty scaling with the number of simultaneously slashed validators; in Ethereum's design the maximum slashable fraction is bounded so that honest majority ($>2/3$) always retains control.

### 3.3 Byzantine Fault Tolerant (BFT) consensus

Classical BFT (PBFT, Castro–Liskov 1999) provides deterministic finality in $O(n^2)$ message complexity with $n \ge 3f+1$. Modern variants — Tendermint/Cosmos, HotStuff (used in Aptos, Sui, Diem lineage), Algorand (cryptographic sortition + BA*) — reduce to linear/pipelined message patterns and sub-second finality.

| Property | PoW | PoS (Gasper) | BFT (Tendermint/HotStuff) |
|---|---|---|---|
| Finality | Probabilistic | Deterministic after 2 epochs | Instant (single block) |
| Fault model | $<50\%$ hashrate | $<1/3$ stake Byzantine | $<1/3$ validators Byzantine |
| Throughput | ~7 tx/s | ~15–30 tx/s L1 | ~1k–10k+ tx/s (with pipelining) |
| Energy | High | Low | Low |
| Governance | Code-fork | In-protocol slash/stake | Validator set governance |

**Trade-off for quantitative finance**: probabilistic-finality chains require confirmation-depth risk management; deterministic-finality BFT chains push the risk into validator-set governance (who can change the validator set, and at what cost) and into bridge/custody design.

### 3.4 Other mechanisms (survey)

- **Delegated PoS (DPoS)**: token holders elect a fixed validator set (~21 in EOS/Tron, ~19 in BNB Chain). Fast, but validator cartelization risk.
- **Proof of Authority (PoA)**: identity-based validators (Clique, IBFT). Used in enterprise chains.
- **Proof of Space/Time** (Chia, Filecoin): useful-work alternatives; storage proofs via sequential computation.
- **Proof of History** (Solana): verifiable delay functions timestamp events, reducing consensus overhead; security rests on honest timestamping plus PoS.
- **MPC / threshold consensus** (Fireblocks, Ava, Celo/Optimum): validator set is off-chain key shards; relevant for institutional custody.

## 4. Network and Mempool Mechanics

Transactions propagate through a gossip network (typically Dandelion++ in Bitcoin to obscure origin). The **mempool** is the set of unconfirmed, fee-bidding transactions. Block producers select transactions by fee density:

$$\text{score}(tx) = \frac{\text{fee}}{\text{size (weight units)}}$$

Under congestion, a fee market emerges: equilibrium fee equals the marginal user's willingness to pay for inclusion latency. Empirically, mempool fees exhibit extreme right skew; during bull phases mean fees can exceed $50/tx on Ethereum L1 while median fees remain near base.

**Quantitative implication**: on-chain fee data is a real-time measure of network congestion and, via EIP-1559's `baseFee` burn mechanism, a direct signal of block-space demand. The base fee adjusts per block by

$$\text{baseFee}_{t+1} = \text{baseFee}_t \times \left(1 + \frac{1}{8}\left(\frac{\text{gas used}_t - \text{target}_t}{\text{target}_t}\right)\right),$$

clamped so that it can at most double or halve per block (EIP-1559, London upgrade Aug. 2021). This creates a predictable, mean-reverting fee series — exploitable for transaction scheduling and for modeling L2/L1 settlement costs.

### 4.1 MEV preview

Because block producers (or searchers via private order flow) can reorder, insert, or censor transactions within a block, the ordering of $\mathcal{T}_h$ is itself a tradable resource. Miner/validator Extractable Value (MEV) is treated in detail in §23.5.

## 5. Security Model and Failure Modes

| Attack | Mechanism | Cost driver |
|---|---|---|
| 51% attack | Outcompute honest chain, double-spend | Hashrate/stake acquisition |
| Nothing-at-stake | Sign multiple forks | Slashing design |
| Long-range attack | Rewrite history before weak-subjectivity checkpoint | Stake accumulation over old keys |
| Eclipse attack | Isolate node, feed false view | Network-layer Sybil |
| Sybil attack | Fake identities | Identity cost |
| Selfish mining | Withhold blocks, selectively release | Hashrate share |
| Griefing | Spam mempool, inflate fees | Fee budget |
| Smart-contract exploit | Logic/balance bugs | Code audit + formal verification |

**Selfish mining analysis** (Eyal & Sirer 2014): an attacker with hashrate share $\alpha$ gains revenue advantage over honest mining iff $\alpha > \bar{\alpha}$, where for Bitcoin's reward structure $\bar{\alpha} \approx 0.33$ under the standard model (rational attackers follow the "lead" strategy). This lowers the naive 51% security threshold — a fact often misstated in practitioner literature.

**Worked example 5.1.** For an exchange crediting deposits after $k$ confirmations, expected loss from a double-spend is

$$\mathbb{E}[L] = P(\text{successful } k\text{-deep reorg}) \times V_{\text{credited}} + \text{operational costs}.$$

Using the gambler's-ruin bound with attacker share $q$ and honest share $p = 1-q$:

$$P(\text{catch-up from deficit } k) = \begin{cases} 1 & q \ge p \\ (q/p)^k & q < p \end{cases}$$

At $q = 0.25$, $k = 6$: $P \approx 0.25^6 / 0.75^6 = (1/3)^6 \approx 1.37\times10^{-3}$. An exchange should therefore require $k \gtrsim \log(\epsilon)/\log(q/p)$ confirmations for target failure rate $\epsilon$: for $\epsilon = 10^{-6}$ at $q = 0.25$, $k \approx 13$.

## 6. Economic and Regulatory Dimensions

### 6.1 Monetary policy analogues

Bitcoin's issuance schedule $B(t) = 50 \cdot 2^{-\lfloor t/210{,}000\rfloor}$ halves every ~4 years (210,000 blocks ≈ 4 yrs at 10-min target). Total supply asymptotes to $21\times10^6$. The **stock-to-flow** heuristic (PlanB) models price as

$$\ln P_t = a + b \cdot \ln(\text{SF}_t) + \varepsilon_t, \quad \text{SF}_t = \frac{\text{stock}_t}{\text{flow}_t}$$

and has been empirically unstable; more rigorous treatments model mining cost of production, hashprice, and miner capitulation cycles. Ethereum post-merge has a different regime: issuance ≈ burn via EIP-1559 plus staking yield; net issuance can be negative during high-fee periods ("ultrasound money" episodes).

### 6.2 Regulatory classification

Tokens fall along a spectrum: **commodities** (CFTC view for BTC/ETH spot), **securities** (Howey test: investment of money in a common enterprise with expectation of profits from others' efforts — most ICO/DeFi governance tokens in US analysis), **payment instruments**, or **utility tokens**. MiCA (EU, fully applicable Dec. 2024) introduces CASPs licensing, reserve requirements for e-money/asset-referenced tokens, and a bespoke DeFi "decentralized" carve-out (currently debated). Travel Rule (FATF R.16) applies to VASPs for transfers $\ge$ $1,000 (or lower per jurisdiction).

### 6.3 Quantitative research agenda

Open problems relevant to this corpus's later files: (i) volatility and jump modeling of crypto returns (heavy tails, volatility clustering, regime dependence on macro); (ii) cross-exchange price discovery and lead-lag (Binance historically leads); (iii) on-chain data as alternative data (exchange flows, miner flows, stablecoin supply as liquidity proxy); (iv) network hashrate/staking as cost-of-production signals.

## 7. References and Further Reading

- Nakamoto, S. (2008), *Bitcoin: A Peer-to-Peer Electronic Cash System*.
- Lamport, Shostak, Pease (1982), *The Byzantine Generals Problem*.
- Castro & Liskov (1999), *Practical Byzantine Fault Tolerance*.
- Eyal & Sirer (2014), *Majority is not Enough: Bitcoin Mining is Vulnerable*.
- Buterin et al., Ethereum Yellow Paper; Buterin (2020–24), *Proof of Stake* design notes; Ethereum consensus specs (Gasper).
- Narayanan et al., *Bitcoin and Cryptocurrency Technologies* (Princeton, 2016).
- Guo, Yu & Wang (2023) on DeFi security; Werner et al. on MEV measurement.
- FATF (2019/2021), *Guidance for a Risk-Based Approach to Virtual Assets*; MiCA Regulation (EU) 2023/1114.
