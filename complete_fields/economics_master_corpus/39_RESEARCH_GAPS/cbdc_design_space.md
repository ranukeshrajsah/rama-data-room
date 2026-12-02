---
title: "Central Bank Digital Currencies: Design Space, Privacy Trade-offs, and Pilot Status"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/39_RESEARCH_GAPS/cbdc_design_space.md
document_type: document
last_reviewed: 2026-11-30
status: "Frontier dossier — active policy frontier; most claims are design reasoning, not settled empirics."
---
# Central Bank Digital Currencies: Design Space, Privacy Trade-offs, and Pilot Status

**Status:** Frontier dossier — active policy frontier; most claims are design reasoning, not settled empirics.

## 1. Architecture taxonomy

CBDC design space spans several orthogonal choices:

**Tier structure:**
- **Wholesale (interbank) CBDC:** settlement asset for banks/financial institutions. BIS projects mBridge, Jura, Mariana (now Project Dunbar+). Lower privacy concerns; mostly technical.
- **Retail (general public) CBDC:** direct central bank liability to households. The contested design space.

**Access model:**
- **Token-based (bearer):** like cash — transferable without bank intermediaries. Maximum resilience/privacy, weak AML controls.
- **Account-based:** held in accounts (direct or via intermediaries). Better for policy implementation (programmability, targeted transfers), weaker anonymity.

**Intermediation model:**
- **Direct:** central bank holds retail accounts — disintermediates commercial banks entirely (unlikely politically).
- **Indirect:** banks distribute CBDC — preserves bank role.
- **Hybrid/intermediated:** central bank issues, private sector distributes — the ECB digital euro model.

**Holding limits / remuneration:** caps on CBDC holdings (e.g., €3,000 digital euro limit) are the primary tool to prevent bank disintermediation during stress — converts the "flight to safety" risk into a capped convenience product.






## 2. Privacy trade-offs — the core design tension

The design trilemma: **privacy, AML/CFT compliance, and financial inclusion cannot all be maximized simultaneously.**

- **Offline capability:** cash-like offline transactions require either bearer instruments (privacy, weak controls) or hardware-based solutions (e.g., Bundesbank's blockchain offline pilot). Most live pilots are online-only — a major usability gap.
- **Transaction visibility:** account-based CBDCs give the central bank (and potentially government) visibility into all transactions — a surveillance capability cash never provided. Tiered access (transaction-level vs. aggregate-only visibility) is the proposed mitigation.
- **Programmability:** "smart contract" CBDCs (China e-CNY supports conditional payments) enable fiscal policy precision (targeted stimulus, expiration dates) but create infrastructure for financial surveillance and behavioral control — the authoritarian-governance concern raised by BIS, IMF, and civil society.

## 3. Disintermediation risks — the banking stability question

The core macro-financial concern:

- **Flight to safety:** in a crisis, depositors could move bank deposits to CBDC instantaneously, accelerating bank runs. Holding limits mitigate but don't eliminate (limits can be raised in stress).
- **Disintermediation in normal times:** if CBDC offers higher convenience/safety than deposits, banks lose stable funding — especially if CBDC is interest-bearing.
- **Payment market disruption:** private payment providers (Visa, Mastercard, Apple Pay, Alipay, UPI) currently intermediate payments; CBDCs could disintermediate them or make them redundant — a political economy battle, not just technical.

ECB estimates suggest digital euro adoption could reduce bank deposits by ~8–20% in stress scenarios without adequate safeguards — hence the two-tier holding limit design.

## 4. Pilot status (as of early 2026)

| Jurisdiction | Program | Status | Architecture |
|---|---|---|---|
| **China** | e-CNY | ~260M wallets, ~$8B+ transactions (2023–24); stalled expansion | Token-based, two-tier, heavily surveilled |
| **Eurozone** | Digital euro | Investigation phase complete; preparation phase launched Nov 2023 | Hybrid, holding limit, offline possible |
| **UK** | Digital pound | Still in design phase; no decision | Undecided |
| **US** | No retail CBDC | Fed research ongoing; 2025 executive order directed study of "digital asset stockpile" (crypto, not CBDC) | No decision; Congress opposed |
| **Nigeria** | eNaira | ~1M wallets, low adoption; stalled | Account-based |
| **India** | e₹ (e-rupee | Retail pilot since Dec 2022 (~5M+ users, 16 banks); wholesale live | Account/token hybrid |
| **Brazil** | Drex | Wholesale CBDC in development; Drex pilot launched 2024 | DLT-based wholesale |
| **Singapore** | Project Orchid | Wholesale + limited retail trials | DLT |
| **Bahamas** | Sand Dollar | Live since 2020; low adoption (~0.5% of population) | Account-based |
| **Caribbean (DCash)** | Eastern Caribbean | Live; hurricane resilience motivation | Account-based |

**Wholesale CBDCs are further along:** BIS mBridge (China-HK-Thailand-UAE-Saudi), Project Mariana (France-Singapore-Switzerland BIS), Jura (Switzerland-France) — all in pilot/MVP stage, focused on cross-border settlement, not replacing domestic money.

## 5. Cross-border implications and wholesale dynamics

The most concrete near-term CBDC value is **cross-border settlement**. mBridge (multi-CBDC arrangement linking digital yuan, digital HKD, digital baht, digital dirham, and digital riyal) demonstrated atomic cross-border settlement in pilot transactions — potentially bypassing correspondent banking and SWIFT entirely. Whether this scales depends on: (a) participants' willingness to expose transaction data to each other's central banks, (b) FX conversion mechanisms (still unsettled), and (c) whether it remains a niche corridor instrument or becomes general infrastructure.

The geopolitical dimension is real but often overstated: mBridge does not yet threaten the dollar because (a) it settles *between* CBDCs, not replacing the dollar in invoicing, (b) most trade is still invoiced and financed in dollars, and (c) China's capital controls limit the yuan's appeal as a settlement asset. Wholesale CBDCs are best understood as **payment infrastructure**, not currency replacement — the same distinction that makes the de-dollarization evidence weaker than headlines suggest.

## 6. The deeper questions (where economics meets politics)

- **Seigniorage and monetary sovereignty:** CBDCs could reduce commercial bank intermediation and shift credit creation to fiscal policy — a regime change disguised as a payment upgrade.
- **Financial inclusion:** the strongest economic case — CBDCs could reach unbanked populations (Nigeria, Bahamas motivations). Evidence so far: low adoption where tried.
- **Geopolitical competition:** China uses e-CNY for cross-border (mBridge), potentially bypassing SWIFT — the CBDC race is partly a sanctions-evasion infrastructure race.
- **Crypto competition:** stablecoins (USDT/USDC ~$250B) already do much of what retail CBDCs promise — central banks may be responding to private money, not creating it.

## 7. Open questions

**Evidence:** holding limits work to prevent disintermediation in models; pilots show technical feasibility but low organic adoption; wholesale CBDCs viable for cross-border settlement.

**Speculative:** whether CBDCs achieve meaningful financial inclusion; whether programmability enables beneficial targeted fiscal policy vs. surveillance; whether the US ever issues one; whether wholesale CBDCs meaningfully reduce dollar dependence in trade settlement.

*Sources:* BIS CBDC surveys/reports; ECB digital euro progress reports; Federal Reserve CBDC research; IMF working papers; Auer, Frost, Gambacorta (BIS); Bech et al. ("Searching for the optimal CBDC design"); national pilot disclosures.*