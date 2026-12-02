---
title: "23.6 Ethereum, the EVM, and Smart-Contract Economics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/06_ETHEREUM_EVM_SMART_CONTRACTS_DEEP.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.6 Ethereum, the EVM, and Smart-Contract Economics

## 1. Introduction and Notation

The **Ethereum Virtual Machine (EVM)** is a deterministic, sandboxed, stack-based virtual machine that executes bytecode on every full node. Ethereum's state is a mapping from 160-bit addresses to accounts

$$\text{state}: \; a \mapsto (\text{nonce}, \text{balance}, \text{codeHash}, \text{storageRoot})$$

where storage is itself a persistent key–value map $\text{storage}: (a, \text{slot}) \mapsto \text{word}$ with slots $\in \mathbb{Z}_{2^{256}}$. Every state transition is a pure function of $(\text{state}, \text{block}, \text{tx})$, verified by re-execution — this *re-execution model* is what makes Ethereum a "world computer" rather than a payment ledger.

This file deepens §2 of the division: the execution environment, gas economics, the token standards, and the security model that DeFi protocols inherit.

## 2. The EVM Execution Model

### 2.1 Machine architecture

- **Word size**: 256 bits. Arithmetic is modulo $2^{256}$ for unsigned ops; signed ops reinterpret two's complement.
- **Stack**: max depth 1024, each element 256-bit.
- **Memory**: byte-addressable, expanded on demand; expansion cost is quadratic in the highest touched byte ($C_{\text{mem}}(w) = 3w + \lfloor w^2/512 \rfloor$ where $w$ is words).
- **Storage**: 256-bit slots, read cost 2100 gas (post-Berlin cold) / 100 gas warm; write costs 20,000 gas for zero→nonzero, 5,000 for nonzero→nonzero, refund 4,800 for nonzero→zero (capped refunds at 20% of gas used, post-London).
- **Transient storage** (EIP-1153): cheap scratch space cleared at transaction end — used by Uniswap v4-style hooks.

### 2.2 Opcodes and gas schedule (selected)

| Opcode | Operation | Gas (approx., post-London warm/cold) |
|---|---|---|
| `ADD`/`MUL`/`SUB` | Arithmetic | 3 / 5 / 3 |
| `SHA3` | Keccak-256 | 30 + 6/word |
| `SLOAD` | Storage read | 100 / 2,100 |
| `SSTORE` | Storage write | 100 / 2,900 (+20k on zero→nonzero) |
| `CALL` | External call | 100 / 2,600 + value transfer 9,000 |
| `LOG0..4` | Events | 375 + 375/topic + 8/byte |
| `CREATE` | Contract deploy | 32,000 + code deposit 200/byte |

Gas exists to price computation so that block validation cost is bounded: a block is valid only if total gas $\le G_{\text{block}}$ (currently $30\text{M}$–$45\text{M}$ mainnet, higher on L2s). Miners/proposers select transactions maximizing fee revenue; users bid in a **first-price auction** post-EIP-1559 with base fee burned and priority fee to the proposer.

### 2.3 EIP-1559 fee market

Base fee adjusts every block toward a target utilization $u = 0.5$:

$$b_{t+1} = b_t \left(1 + \frac{1}{8}\left(\frac{u_t - 0.5}{0.5}\right)\right) \quad \text{clamped to } [b_t \cdot 0.875,\; b_t \cdot 1.125]$$

where $u_t$ is the gas used fraction. The base fee is **burned** (removed from supply — a deflationary sink), while the priority fee ($\text{maxFee} - \text{baseFee}$) accrues to the proposer. This converted fee volatility into a congestion signal and made transaction costs more predictable — a prerequisite for DeFi strategies that depend on execution cost.

**Worked example 2.1.** A Uniswap swap consumes $180\text{k}$ gas. At base fee $30\text{ gwei}$ and priority fee $2\text{ gwei}$: cost $= 180{,}000 \times 32 \times 10^{-9}\text{ ETH} = 5.76\times10^{-3}\text{ ETH}$. At ETH $= 3{,}000$ USD, that is $17.28$ USD — the *minimum* economically viable trade size for a strategy with 10 bps edge on a $10\text{k}$ position is marginal; this is why DEX volume concentrates in large trades or cheap L2s.

## 3. Contract Security Model

### 3.1 Reentrancy

The EVM executes calls synchronously and atomically *per transaction*, but contracts can re-enter during an external call before state updates complete. The canonical bug:

```solidity
function withdraw() external {
    uint amt = balances[msg.sender];
    (bool ok,) = msg.sender.call{value: amt}("");   // re-enters here
    require(ok);
    balances[msg.sender] = 0;                        // too late
}
```

The fix is **checks-effects-interactions**: update `balances` before the external call, or use a reentrancy lock (`nonReentrant` modifier). The 2016 DAO hack (~3.6M ETH) was precisely this pattern across a recursive `splitDAO` call.

Quantitatively, reentrancy risk is a *path-dependent* failure: it requires the attacker to reach the vulnerable function during a callback window. Automated exploit scanners (Slither, Mythril) flag ~80% of textbook instances, but novel cross-function reentrancy (read-only reentrancy, Curve-style oracle reads mid-callback) bypassed this for years — see §23.12 oracle file.

### 3.2 Integer and arithmetic safety

Pre-Solidity-0.8 arithmetic wrapped silently on overflow; post-0.8 it reverts. SafeMath-style libraries remain relevant in older contracts. The financial consequence of an overflow is unbounded token minting or balance corruption — the class of bug behind the BeautyChain (BEC) and SMT hacks.

### 3.3 Access control and upgradeability

- **Ownable/admin keys**: a single EOA controlling `mint`, `pause`, `upgrade` is a rug-pull vector. Quantitative audit metric: measure *privilege concentration* — number of distinct privileged functions × number of distinct keys that can trigger them.
- **Proxy patterns**: EIP-1967 transparent/UUPS proxies delegatecall to implementation contracts, allowing upgrades. Storage layout collisions between implementation versions corrupt state silently — the Parity wallet library selfdestruct bug (2017) froze ~$150M because a shared library contract was destructible.

### 3.4 Oracle dependence

Every DeFi contract consuming external prices is only as safe as its oracle (see §23.12). The EVM has no native randomness and no native price feeds — both must be imported, creating the two largest DeFi exploit surfaces (oracle manipulation, weak randomness).

## 4. Token Standards

### 4.1 ERC-20: fungible tokens

```solidity
interface IERC20 {
    function transfer(address to, uint256 amount) external returns (bool);
    function transferFrom(address from, address to, uint256 amount) external returns (bool);
    function approve(address spender, uint256 amount) external returns (bool);
    function balanceOf(address) external view returns (uint256);
}
```

Key economics:

- **Decimals**: most tokens use 18 decimals but not all (USDC = 6). Any integrator hard-coding `1e18` misprices by orders of magnitude — a recurring integration bug class.
- **Fee-on-transfer / rebasing**: tokens that alter `amount` during transfer break naive `balance` accounting; integrators must measure `balanceOf` deltas, not nominal amounts.
- **Infinite approval risk**: `approve(spender, type(uint256).max)` persists until revoked; a compromised spender drains all future tokens. Best practice is `permit` (EIP-2612) for single-use signatures.
- **The missing `transfer` return**: some tokens (USDT historically) omit the `bool` return; integrators must not `require` it.

### 4.2 ERC-721: non-fungible tokens

`tokenId` maps to a unique `ownerOf` and metadata URI. Financially relevant extensions:

- **ERC-2981**: on-chain royalty enforcement (2.5–10% secondary royalties) — largely unenforceable post-OpenSea policy change, illustrating that *code-enforced* royalties fail when marketplaces route around them.
- **ERC-1155**: semi-fungible multi-token standard — one contract holds many token types with per-id balances; used for game items and editions. Gas-efficient for batch mints (a single `safeBatchTransferFrom` vs. thousands of ERC-721 calls).

### 4.3 Token supply and mint authority

Quantitative audit of any token's monetary policy:

$$\text{maxSupply},\quad \text{mintAuthority} \subseteq \text{keys},\quad \text{burn mechanics},\quad \text{tax/fee hooks}$$

A token with unlimited `mint` callable by a multisig is a contingent liability: holders are long an option on the minter's restraint. DeFi lending protocols mitigate this via supply caps and listing governance.

## 5. The Account Abstraction and L2 Context

Post-Dencun (March 2024) Ethereum uses **proto-danksharding** (EIP-4844 blobspace): rollups post data availability as blobs at ~$0.001–$0.01 per MB equivalent, reducing L2 fees by ~10–100×. L2s (Optimism, Arbitrum, Base, zkSync, Starknet) execute transactions off-chain and post compressed proofs to L1:

- **Optimistic rollups**: assume validity, allow a 7-day fraud-proof challenge window.
- **ZK rollups**: prove validity via zero-knowledge proofs each batch; instant finality contingent on proof verification.

The security decomposition matters for quant modeling: L2 execution correctness depends on (i) the rollup's proof system, (ii) L1 data availability (blobs must remain accessible for reconstruction), and (iii) bridge security (§23.13). A DeFi position on an L2 is therefore *long* a stack of assumptions, each with its own failure probability.

**Worked example 4.1.** If L1 reorg risk is $10^{-9}$ per settlement, rollup proof failure $10^{-6}$/yr, bridge exploit probability $0.5\%$/yr, and data-availability failure $0.1\%$/yr, a naive annual loss probability for an L2 position is ~$1.6\%$ — an order of magnitude above L1-native risk. This decomposition is how institutional DeFi risk teams budget "chain risk."

## 6. Quantitative Audit Checklist for Smart Contracts

| Dimension | Metric | Failure mode |
|---|---|---|
| Access control | # privileged roles, key type (EOA/multisig/timelock) | Rug pull, hostage |
| Upgradeability | proxy type, timelock delay, governance path | Instant rug via upgrade |
| Oracle | source, update cadence, deviation threshold, fallback | Price manipulation |
| Reentrancy | external calls before state update | Drain |
| Arithmetic | Solidity version, unchecked blocks | Overflow mint |
| Token standard | decimals, fee hooks, return semantics | Accounting corruption |
| Dependency graph | # external contracts called, trust assumptions | Transitive exploit |
| Formal verification | % of critical functions proven | Residual bugs |

## 7. Canonical References

- Wood, G. (2014). *Ethereum: A Secure Decentralised Generalised Transaction Ledger*, Ethereum Yellow Paper.
- Buterin (2013). *Ethereum Whitepaper*; EIP-1559 (2021); EIP-4844 (2022).
- Solidity docs: *Checks-Effects-Interactions*, *Reentrancy*, *Proxy Upgradeability*.
- Atzei et al. (2017). *A Survey of Attacks on Ethereum Smart Contracts*, POST.
- Torres et al. (2021). *The Security of DeFi: A Multidisciplinary Framework* (framework taxonomy).
- Zhou et al. (2023). *SoK: Decentralized Finance (DeFi) Attacks*, IEEE S&P.

## 8. Exercises

1. Compute the gas cost and USD cost of deploying a minimal ERC-20 at gas price 25 gwei and ETH = $3,200.
2. A contract holds 1M USDC and implements `withdraw` with a post-call balance zeroing. An attacker contract re-enters 5 times. How many withdrawals succeed and what is the loss?
3. Derive the base-fee update when gas used is 90% of target for 10 consecutive blocks, starting at 20 gwei.
4. Model the exchange rate $r(t)$ of a liquid-staking token given a slashing event of size $s$ at time $\tau$: show $r$ jumps down by $s \cdot (\text{slashable stake}/\text{total supply})$ and discuss why secondary-market price may gap below $r$.
