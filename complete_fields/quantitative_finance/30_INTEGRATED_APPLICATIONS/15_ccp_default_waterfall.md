---
title: "15 — Designing a CCP Default Waterfall: End-to-End Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/15_ccp_default_waterfall.md
document_type: document
last_reviewed: 2026-11-30
models: "historical simulation, filtered historical simulation, or parametric VaR. Portfolio margining recognizes offsets across correlated products."
---
# 15 — Designing a CCP Default Waterfall: End-to-End Case Study

## 15.1 Situation and Mandate

A major central counterparty (CCP) clears exchange-traded derivatives (ETDs) and over-the-counter (OTC) derivatives for global banks and hedge funds. Daily cleared notional: $500T (ETD) + $20T (OTC). The CCP must design a **default waterfall** — the sequence of resources used to cover a member default — that is robust, fair, and compliant with PFMI (Principles for Financial Market Infrastructures).

**Scale:**
- Clearing members: ~60 major banks and dealers.
- Client accounts: ~5,000 client accounts cleared through members.
- Initial margin: ~$300B total.
- Default fund: ~$50B mutualized.
- CCP skin-in-the-game (SIG): $5B.

## 15.2 The Default Waterfall

The waterfall specifies the order in which resources absorb losses from a member default:

### Layer 1: Defaulter's resources

- **Defaulter's margin:** the defaulting member's initial margin (~$5–20B for a large member).
- **Defaulter's default fund contribution:** the member's contribution to the mutualized default fund (~$0.5–2B).

### Layer 2: CCP skin-in-the-game

- **CCP capital:** $5B dedicated to absorbing losses before mutualization.

### Layer 3: Mutualized default fund

- **Remaining default fund:** ~$45B contributed by all non-defaulting members.

### Layer 4: Assessments

- **Unfunded assessments:** additional calls on surviving members, up to 2× their default fund contribution (~$90B total).
- **Recovery timing:** assessments called within days of default.

### Layer 5: Resolution

- **Last resort:** CCP resolution under EMIR/Dodd-Frank Title II or similar regime.

## 15.3 Margin Methodology

### 15.3.1 Initial margin

Initial margin (IM) covers potential future exposure (PFE) over a 5-day close-out period at 99% confidence:

$$IM_i = \text{PFE}_i(99\%, 5\text{ days}) + \text{concentration}\ add-on,$$

where $\text{PFE}_i$ is the potential future exposure for member $i$'s portfolio.

**Models:** historical simulation, filtered historical simulation, or parametric VaR. Portfolio margining recognizes offsets across correlated products.

### 15.3.2 Variation margin

Variation margin (VM) is exchanged daily to cover current mark-to-market losses — it is not part of the default waterfall but reduces exposure.

### 15.3.2 Worked example: margin for a rates portfolio

A member clears $50B notional in 10-year interest-rate swaps. Daily volatility ~50 bp on rates → daily P&L vol ~ $50B × 0.005 × duration(~8) ≈ $200M. Five-day 99% PFE ≈ $200M × 2.33 × √5 ≈ $1.04B. Add concentration and wrong-way risk add-ons → IM ≈ $1.2B.

## 15.4 Default Management Process

### 15.4.1 Default declaration

A member is declared in default when it fails to meet margin calls, enters insolvency, or is determined by the CCP to be unable to meet obligations. The **default management group (DMG)** — comprising risk, legal, and senior management — is activated.

### 15.4.2 Hedging and auction

The CCP's **risk committee** decides how to manage the defaulted portfolio:

1. **Immediate hedging:** hedge the portfolio's market risk while seeking a buyer.
2. **Auction:** run a competitive auction of the portfolio to surviving members (typically within 2–5 days).
3. **Backstop auction:** if the first auction fails, run a second auction with broader participation.

**Worked example:** a defaulted member holds a $10B swap portfolio. The CCP hedges delta, then auctions the portfolio in a blind auction. Surviving members bid on the portfolio in terms of spread; the winning bidder assumes the portfolio and pays/receives compensation based on the auction price vs. the CCP's mark.

### 15.4.3 Loss allocation

If the auction price is below the CCP's mark-to-market value, the shortfall flows through the waterfall:

$$\text{Loss} = \text{Mark-to-market} - \text{Auction price}.$$

Example: portfolio MTM = $10B; auction price = $9.6B; loss = $400M.
- Layer 1: defaulter's margin covers $400M (if margin > $400M, waterfall stops).
- If margin = $300M: remaining $100M hits SIG, then default fund, then assessments.

## 15.5 Stress Testing and Recovery Planning

### 15.5.1 Stress scenarios

The CCP runs monthly stress tests covering:

- **Historical:** 2008, 2020 COVID, 2015 CHF de-peg.
- **Hypothetical:** simultaneous default of the two largest members + 30% market move.
- **Reverse stress:** find the scenario that exhausts the default fund.

### 15.5.2 Cover-2 standard

Under the **Cover-2** principle (CPMI-IOSCO PFMI), the CCP must withstand the simultaneous default of the two largest clearing members under extreme but plausible conditions. The waterfall is calibrated so that:

$$\text{IM}_{\text{two largest}} + \text{SIG} + \text{DF} + \text{Assessments} \geq \text{PFE}_{\text{Cover-2}}.$$

### 15.5.3 Recovery and resolution

If the waterfall is exhausted (beyond Cover-2), the CCP enters **recovery**:

- **Variation margin gain haircut (VMGH):** impose losses on survivors' gains.
- **Tear-up:** terminate contracts and net obligations.
- **Bail-in:** convert or write down members' equity in the CCP.
- **Resolution:** statutory resolution under Title II or EMIR resolution regime.

## 15.6 Design Trade-offs

### 15.6.1 Mutualization vs. skin-in-the-game

- **Higher SIG:** more CCP capital at risk → more skin in the game, but more taxpayer/owner exposure.
- **Higher default fund:** more mutualization → more risk sharing, but more contagion risk.
- **Optimal balance:** SIG ~5–10% of default fund is typical (e.g., LCH SIG ~€300M vs. DF ~€7B is lower; CME SIG larger).

### 15.6.2 Assessments vs. prefunded resources

- **Prefunded (default fund):** certain but costly — ties up member capital.
- **Unfunded assessments:** cheaper but risk member inability to pay in stress.
- **Hybrid:** prefunded for first loss, unfunded for tail.

### 15.6.3 Auction design

- **Blind auction:** preserves price discovery but may produce low prices.
- **Sealed-bid vs. open-outcry:** trade-off between speed and price quality.
- **Incentives:** members who bid well get priority in future auctions or fee discounts.

## 15.7 Worked Example: Full Waterfall Walk-Through

**Scenario:** Member X (3rd largest) defaults with a $15B derivative portfolio.

1. **Close-out:** CCP hedges the portfolio; auction price = $14.2B vs. MTM $15B → loss = $800M.
2. **Layer 1:** Member X's margin = $1.2B → covers $800M. **Waterfall stops.**

**Larger scenario:** Member X defaults with a $50B portfolio; MTM = $50B; auction price = $46B → loss = $4B.
- Member X margin = $5B → covers $4B? No — margin covers up to its amount; $5B margin absorbs $4B fully. Waterfall stops at layer 1.

**Extreme scenario:** portfolio MTM = $50B; auction price = $40B → loss = $10B.
- Member X margin = $5B → remaining loss $5B.
- Member X default fund contribution = $1B → remaining $4B.
- SIG = $5B → covers $4B. Waterfall stops at layer 2.

**Catastrophic scenario:** loss = $60B (portfolio $100B, auction at $40B).
- Member X margin $5B + DF contribution $1B = $6B → remaining $54B.
- SIG $5B → remaining $49B.
- Remaining DF ~$44B → covers $44B → remaining $5B.
- Assessments: call 2× DF on survivors → $90B available → covers $5B.
- **Waterfall survives; members pay $5B in assessments.**

## 15.8 Governance

- **Default management group:** activated on default; includes CRO, CFO, legal, compliance.
- **Risk committee:** approves auction strategy, margin methodology, stress test results.
- **Board:** approves waterfall changes, SIG level, assessment caps.
- **Regulatory reporting:** report defaults to regulators (CFTC, FCA, EMIR).

## 15.9 Lessons Learned

1. **The waterfall is only as strong as its weakest assumption** — wrong-way risk, correlated defaults, and fire-sale dynamics can exhaust it.
2. **Cover-2 is a minimum, not a ceiling** — plan for Cover-3 and idiosyncratic shocks.
3. **Auction design is critical** — a failed auction amplifies losses; invest in auction infrastructure and member incentives.
4. **Transparency builds confidence** — publish waterfall, stress test results, and recovery plans.

## 15.10 References

- CPMI-IOSCO, *Principles for Financial Market Infrastructures* (2012).
- CPMI-IOSCO, *Resilience of Central Counterparties* (2017).
- Duffie, D. and Zhu, H. (2011), "Does a Central Clearing Counterparty Reduce Counterparty Risk?" *Review of Asset Pricing Studies*.
- LCH, CME, ICE — public default waterfall disclosures.
- Gregory, J. (2015), *The xVA Challenge*, Wiley — counterparty risk and CCP mechanics.
