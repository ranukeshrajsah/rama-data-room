---
domain_id: 84
title: Digital Money and Central Bank Digital Currency
department: Monetary Economics
status: DRAFT COMPLETE
agent: agent-monetary-finance
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/09_MONETARY_ECONOMICS/84_digital-money-cbdc.md
document_type: document
last_reviewed: 2026-11-24
---

# 84. Digital Money and Central Bank Digital Currency

## 1. Definition, Scope, and Boundaries

**Digital money** is money existing purely in electronic form — bank deposits, payment system balances, and digital tokens. **Central Bank Digital Currency (CBDC)** is a digital form of central bank money — a liability of the central bank denominated in the national currency, designed for broad public use. It is distinct from: (a) commercial bank deposits (private money), (b) cryptocurrencies (private, decentralized), and (c) stablecoins (private tokens pegged to fiat).

This treatise covers: the types and motivations for CBDC (retail vs. wholesale), the technical architectures (account-based vs. token-based, intermediated vs. direct), the economic implications (monetary transmission, financial intermediation, financial inclusion, privacy), the international dimension (reserve currency competition, cross-border payments), and the policy debates surrounding CBDC design.

## 2. Historical Origins

Central bank money has always been partially digital — reserves and interbank settlements are electronic. The CBDC concept emerged in the 2010s as a response to: (a) declining cash use, (b) private digital currency competition (Bitcoin 2009, stablecoins), (c) payment system modernization needs, and (d) financial inclusion goals in developing economies.

Key milestones:
- **Bahamas Sand Dollar** (2020): first live retail CBDC.
- **China e-CNY** (2020 pilot, ongoing): largest-scale retail CBDC experiment — ~260 million wallets by 2023.
- **Nigeria eNaira** (2021): Africa's first CBDC.
- **Digital euro** (ECB): preparation phase 2021–23, decision pending.
- **Fed**: research phase since 2021 — no decision to issue.
- **BIS Innovation Hub**: Project mBridge (cross-border CBDC), Project Aurora (bond settlement).

## 3. Core Concepts and Terminology

- **Retail CBDC**: digital central bank money for public use — like digital cash.
- **Wholesale CBDC**: digital central bank money for interbank settlement — like reserves but tokenized.
- **Account-based CBDC**: balances in accounts — like bank deposits but at central bank.
- **Token-based CBDC**: cryptographic tokens transferred peer-to-peer — like digital cash with bearer instrument properties.
- **Intermediated model**: commercial banks distribute CBDC — preserves two-tier banking.
- **Direct model**: public holds CBDC directly at central bank — disintermediates banks.
- **Hybrid model**: intermediated distribution with central bank as ultimate issuer — most likely design.
- **Holding limits**: caps on CBDC balances to prevent bank disintermediation.
- **Remuneration**: whether CBDC pays interest — affects competition with bank deposits.
- **Offline capability**: CBDC usable without connectivity — preserves cash-like properties.
- **Privacy design**: anonymous vs. identified — tension between AML and privacy.
- **Programmable money**: CBDC with smart contract functionality — conditional transfers, expiry dates.
- **Two-tier banking system**: central bank issues, commercial banks distribute — the current architecture.

## 4. Philosophical and Methodological Foundations

**Institutionalist**: CBDC is a monetary institution — its design (access, privacy, remuneration) shapes economic outcomes as much as its technology. The question is not whether to issue but how to design.

**Public choice**: central banks face political pressure — CBDC could expand state power (surveillance) or enhance financial inclusion — design choices are political.

**Market-based**: private digital currencies (crypto, stablecoins) may suffice — CBDC is a public option to preserve monetary sovereignty against private alternatives.

**Financial stability**: CBDC could destabilize banks (deposit flight) or stabilize them (safe asset provision) — depends on design.

**Monetary sovereignty**: CBDC preserves national monetary authority in a digital age — a strategic response to private currency competition and sanctions weaponization.

## 5. Mathematical and Statistical Foundations

- **Monetary transmission**: CBDC could change the interest rate corridor — direct central bank liabilities to public alter the money market equilibrium.
- **Bank disintermediation model**: if CBDC pays interest or offers safety, deposits flow from banks to central bank → credit creation constrained → financial instability. Holding limits and non-remuneration are mitigation devices.
- **Payment system efficiency**: CBDC could reduce settlement risk (delivery-vs-payment atomicity) and cross-border friction.
- **Network effects**: CBDC adoption follows standard diffusion S-curves — early movers gain network advantages.
- **Seigniorage**: CBDC issuance generates seigniorage revenue — a fiscal benefit of digital money.
- **Macroprudential**: CBDC could enable countercyclical tools — automatic stabilizers, targeted lending.

## 6. Core Principles

1. **CBDC is a design problem, not a technology problem**: the architecture (account vs. token, direct vs. intermediated) determines economic effects.
2. **Financial stability requires careful calibration**: holding limits, non-remuneration, and intermediated models protect bank intermediation.
3. **Privacy vs. AML is a fundamental tension**: anonymous digital cash vs. traceable transactions — design choice with political implications.
4. **CBDC could enhance or undermine monetary sovereignty**: it preserves national monetary authority but could also enable state surveillance.
5. **Cross-border CBDC is the next frontier**: mBridge and similar projects could reshape international payments and reserve currency dynamics.
6. **CBDC is not crypto**: it is centralized, legal-tender digital money — not a decentralized cryptocurrency.
7. **Adoption is uncertain**: even well-designed CBDCs may fail if private alternatives (stablecoins, bank apps) suffice.

## 7. Foundational Theories

- **Two-tier banking**: central bank issues, commercial banks distribute — preserves financial intermediation.
- **Minsky financial instability**: CBDC could reduce maturity mismatch (safe liquid asset) or increase it (deposit flight).
- **Network effects**: money adoption depends on network size — CBDC must achieve critical mass.
- **Monetary sovereignty theory**: state monopoly on money issuance is a core sovereign function — CBDC preserves it digitally.
- **Financial inclusion**: CBDC could reach unbanked populations — digital wallets without bank accounts.
- **Payment system economics**: reducing transaction costs, settlement risk, and cross-border friction.

## 8. Mathematical and Statistical Foundations (continued)

- **Deposit substitution elasticity**: how sensitive bank deposits are to CBDC availability — key parameter for financial stability.
- **Laffer-curve for CBDC**: seigniorage revenue vs. adoption rate — optimal design maximizes both.
- **Payment system throughput**: CBDC could process millions of transactions — scaling requirements.
- **Cross-border settlement**: CBDC could reduce correspondent banking layers — mBridge atomic settlement.

## 9. Models, Assumptions, Frameworks

| Model | Key mechanism | CBDC implication |
|---|---|---|
| Two-tier intermediated | Banks distribute CBDC | Preserves intermediation, limits disintermediation |
| Direct central bank account | Public holds at CB | Maximum disintermediation risk |
| Token-based bearer | Offline, anonymous | Cash-like privacy, AML risk |
| Account-based identified | Full traceability | AML compliant, privacy limited |
| Hybrid holding limits | Cap CBDC balances | Balances stability vs. utility |
| Programmable money | Smart contracts | Conditional transfers, expiry |

## 10. Formal Derivations

**Bank disintermediation model**: Banks fund loans with deposits D and capital K. If CBDC pays interest i_c > deposit rate i_d, depositors shift: dD/dt = −α(i_c − i_d). Credit supply falls: dL/dt = −β·dD/dt. If i_c = 0 (non-remunerated), deposit substitution depends on safety preference and transaction convenience — CBDC must offer compensating benefits (offline, universal acceptance).

**Seigniorage**: CBDC outstanding C pays no interest → central bank profits = C × (return on assets − 0). With C = $1T and asset return 3%, seigniorage = $30B/year — significant fiscal revenue.

**Payment system efficiency**: Current cross-border payment: sender bank → correspondent banks → recipient bank — 3–5 intermediaries, 2–5 days, ~$25–50 cost. CBDC: sender CBDC → recipient CBDC — atomic settlement, seconds, minimal cost. Efficiency gain depends on adoption.

**Network adoption**: Standard diffusion: dN/dt = r·N·(1 − N/M) — logistic growth. Critical mass threshold ~10–20% of population for payment networks.

## 11. Empirical Evidence

- **China e-CNY**: ~260 million wallets (2023), transaction volume still low (~$5B cumulative vs. Alipay/WeChat Pay ~$50T annual) — adoption slower than expected; incentives (lotteries, subsidies) needed.
- **Bahamas Sand Dollar**: low adoption (~1% of population) — convenience of existing payment systems dominated.
- **Nigeria eNaira**: ~0.5% adoption despite government push — cash and mobile money sufficed.
- **ECB digital euro**: preparation phase complete; decision pending — concerns about bank disintermediation and privacy.
- **Fed**: no decision — Chair Powell cited "no need" given robust private payment systems.
- **Stablecoins**: USDT/USDC ~$130B market cap — private digital dollars growing faster than CBDCs; regulatory response (GENIUS Act 2025) to bring under oversight.
- **mBridge**: BIS project with China, Hong Kong, UAE, Thailand — cross-border CBDC settlement pilot; geopolitically sensitive.

## 12. Research Methods and Measurement

- **CBDC pilots**: live experiments (e-CNY, Sand Dollar, eNaira) — measuring adoption, usage patterns, stability effects.
- **Survey research**: household/business willingness to adopt CBDC — ECB, Fed, BIS surveys.
- **Agent-based models**: simulating deposit substitution, network effects, payment flows.
- **Technical prototypes**: distributed ledger vs. centralized database architectures — performance, security, privacy tradeoffs.
- **Cross-country comparison**: design choices (direct vs. intermediated, remuneration, holding limits) and outcomes.

## 13. Historical Case Studies

- **Sweden e-krona**: Riksbank exploring CBDC as cash declines (~10% of payments) — the "cashless society" pioneer.
- **China e-CNY**: largest-scale retail CBDC — dual-track system (banks distribute, PBoC issues); programmable features (expiry dates for subsidies).
- **Eurozone digital euro**: ECB preparation phase — offline capability, holding limits (~€3,000), non-remunerated — design choices driven by bank stability concerns.
- **US Fed**: research phase — no decision; concerns about financial stability, privacy, and private sector sufficiency.
- **Private stablecoins**: USDT/USDC growth → regulatory response (US GENIUS Act 2025, EU MiCA 2023) — private digital money forcing public response.
- **mBridge**: BIS Innovation Hub cross-border CBDC project — Hong Kong, China, UAE, Thailand — atomic cross-border settlement; geopolitical implications for dollar hegemony.

## 14. Contemporary Applications

- **Financial inclusion**: CBDC wallets without bank accounts — reaching unbanked populations in developing economies.
- **Cross-border payments**: mBridge and similar projects — reducing correspondent banking friction.
- **Programmable money**: conditional transfers (food subsidies, carbon credits), expiry dates — new policy tools.
- **Offline payments**: CBDC usable without connectivity — preserving cash-like properties in poor connectivity areas.
- **Monetary policy transmission**: direct central bank liabilities to public — bypassing bank intermediation could strengthen or weaken transmission.
- **Sanctions resistance**: CBDC could enable alternative payment systems — geopolitical dimension.

## 15. Institutions, Policies, and Real-World Systems

- **BIS**: Innovation Hub coordinating CBDC research; Project mBridge, Aurora, Dunbar.
- **ECB**: digital euro preparation phase — design choices: holding limits, offline, non-remunerated.
- **Fed**: research phase — no decision; papers on CBDC design published 2022–24.
- **PBoC**: e-CNY largest deployment — dual-track intermediated model.
- **IMF**: CBDC policy papers — financial stability, privacy, international coordination.
- **Private sector**: stablecoin issuers (Tether, Circle), bank consortia (JPMorgan Kinexys, Visa), fintech — private digital money competing with CBDCs.

## 16. Competing Schools and Disagreements

- **CBDC advocates**: preserve monetary sovereignty, enhance inclusion, modernize payments — public good.
- **CBDC skeptics**: private payment systems suffice; CBDC risks bank disintermediation, surveillance, mission creep.
- **Direct vs. intermediated**: maximum access vs. preservation of banking — the core design tension.
- **Interest-bearing vs. non-remunerated**: policy tool vs. bank stability — remuneration could drain deposits.
- **Privacy spectrum**: anonymous cash-like vs. fully traceable — AML vs. civil liberties.
- **Stablecoins vs. CBDC**: private digital dollars vs. public digital money — regulatory response vs. public provision.
- **MMT**: CBDC as sovereign money creation tool — direct fiscal-monetary interaction.

## 17. Limitations, Criticisms, Open Problems

- **Adoption uncertainty**: even well-designed CBDCs may fail if private alternatives suffice — the "build it and they will come" fallacy.
- **Distributional effects of design choices**: holding limits, remuneration, and offline features determine who benefits — design is inherently political, not merely technical.
- **Bank disintermediation**: deposit flight could destabilize credit creation — the central design constraint.
- **Privacy vs. AML**: anonymous digital money enables crime; traceable money enables surveillance — no perfect solution.
- **Cybersecurity**: digital money is hackable — operational risk concentrated at central bank.
- **Financial exclusion paradox**: CBDC requires digital access — may exclude those without smartphones/connectivity.
- **Geopolitical weaponization**: CBDC could enable sanctions evasion or be used for sanctions — double-edged sword.
- **Technical complexity**: scalability, offline capability, interoperability — engineering challenges.
- **Fiscal implications**: seigniorage gains vs. bank funding costs — distributional effects.
- **Interoperability**: CBDC must interoperate with existing payment systems, private wallets, and cross-border arrangements — fragmentation risks reducing rather than enhancing payment efficiency.
- **Legal tender status**: whether CBDC would be legal tender, or merely a central bank liability alongside cash and reserves, affects its monetary role and its competition with bank deposits.
- **Adoption incentives**: unlike cash (which central banks issue at near-zero cost), CBDC requires substantial fixed investment in infrastructure — the cost-benefit calculus depends on uncertain network adoption.
- **Two-tier system stress**: if CBDC proves more attractive than bank deposits, the disintermediation scenario could force either heavy restrictions (holding limits) that reduce usefulness, or acceptance of a smaller banking sector — a politically difficult trade-off.
- **International spillovers**: a widely adopted CBDC could internationalize a currency (digital renminbi, digital euro ambitions), altering reserve-currency dynamics in ways neither theory nor evidence has fully mapped.
- **Offline and resilience**: power outages, network failures, and cyberattacks are routine in payments; CBDC architectures must replicate cash's resilience properties without reintroducing anonymity.
- **Dual circulation**: introducing CBDC alongside cash and bank deposits creates a multi-tier monetary system whose interaction effects — substitution, complementarity, arbitrage between tiers — are poorly understood theoretically.
- **Exit and reversibility**: unlike cash, which can be withdrawn gradually, CBDC infrastructure commitments are largely irreversible — once payment systems migrate, abandoning CBDC is politically and technically costly.
- **Monetary policy transmission ambiguity**: it is theoretically unclear whether direct central bank liabilities to the public strengthen or weaken transmission — bypassing banks removes an intermediation buffer but also removes a private risk-pricing layer.

## 18. Interdisciplinary Connections

Computer science (distributed ledger, cryptography, zero-knowledge proofs), law (AML/KYC, privacy law, central bank mandates), political science (monetary sovereignty, sanctions, geopolitical competition), sociology (financial inclusion, trust in institutions, cash culture), psychology (payment behavior, trust in digital money), and ethics (surveillance, privacy, state power).

## 19. Future Research

- CBDC adoption dynamics — why e-CNY, Sand Dollar, eNaira underperformed expectations.
- Cross-border CBDC — mBridge scalability, geopolitical implications.
- CBDC and monetary policy — direct transmission vs. bank intermediation.
- Stablecoin-CBDC interaction — regulatory arbitrage, competition.
- Programmable money — conditional transfers, policy automation.
- Privacy-preserving CBDC — zero-knowledge proofs, anonymous credentials.
- CBDC and financial stability — deposit substitution models, crisis dynamics.

## 20. Synthesis

Digital money and CBDC represent the next frontier of monetary evolution — the transition from physical cash and bank deposits to programmable, potentially anonymous, central bank digital money. The concept is simple — a digital liability of the central bank — but the design space is vast: retail vs. wholesale, account vs. token, direct vs. intermediated, remunerated vs. not, anonymous vs. identified. The economic implications hinge on design choices that balance financial stability (protecting bank intermediation), monetary sovereignty (preserving national monetary authority), financial inclusion (reaching the unbanked), and privacy (protecting civil liberties). The early CBDC experiments — e-CNY, Sand Dollar, eNaira — revealed that adoption is harder than expected when private payment systems already suffice. Meanwhile, private stablecoins have grown into a parallel digital dollar system, forcing regulatory responses. The future will likely involve a hybrid monetary system: CBDCs for public money, stablecoins for private digital dollars, and bank deposits for credit — with the exact boundaries determined by regulation, technology, and user preference.

## Extended Analysis

### Design spectrum and trade-offs

CBDCs come in two architectures: retail (general public can hold and use CBDC directly) and wholesale (only banks and financial institutions). Retail CBDCs can be interest-bearing or non-interest-bearing; they can have holding limits or unlimited balances; they can be account-based (like bank deposits) or token-based (like cash). Each design choice has consequences: interest-bearing CBDCs compete with bank deposits (risking disintermediation) but enable direct monetary policy transmission (negative rates without the cash constraint); holding limits preserve bank funding but limit CBDC's usefulness as money; token-based designs preserve privacy but complicate AML.

### Motivation and the policy case

Central banks cite several motivations: (i) declining cash usage (Sweden's Riksbank reports cash below 10% of transactions) threatens the payment system's resilience; (ii) private digital currencies (stablecoins, crypto) could erode monetary sovereignty and financial stability; (iii) CBDCs could improve financial inclusion (reaching the unbanked); (iv) programmable money could enable targeted policy (helicopter drops, conditional stimulus); (v) cross-border payments could be faster and cheaper. The Bank for International Settlements (BIS) Innovation Hub coordinates research across central banks.

### Financial stability concerns

The biggest risk is deposit flight: in a crisis, depositors might move funds from commercial banks to CBDC (perceived as safer), triggering bank runs. Mitigations: holding limits, non-interest-bearing CBDC, two-tier systems (banks distribute CBDC), or making CBDC less convenient than deposits (no rewards, transaction limits). The 2023 US regional banking crisis (SVB collapse) showed deposit flight risk is real — though it was to other banks, not CBDC. Empirical evidence from e-krona pilots (Sweden) and digital yuan trials (China) suggests usage depends heavily on incentives — people won't switch unless it's clearly better.

### Privacy, surveillance, and political economy

CBDCs raise profound privacy questions: a state-issued digital currency can be programmed, monitored, and controlled in ways physical cash cannot. Authoritarian uses are a concern (China's digital yuan with its programmable features), but democratic safeguards are possible (privacy-preserving design, transaction limits, judicial oversight). The deeper issue: CBDCs centralize monetary power — the state becomes the dominant payment provider, challenging commercial banks' franchise and private payment innovation. The "fintech vs. CBDC" debate: should the state compete with private payment providers or regulate them?

### Evidence and status

As of 2024, no major economy has launched a retail CBDC; China's digital yuan (e-CNY) is the most advanced, with over 260 million wallets but limited usage outside pilot cities. The Bahamas' Sand Dollar (2020) and Nigeria's eNaira (2021) are the first live retail CBDCs — both show low adoption. The ECB's digital euro is in preparation phase; the Fed has no decision. The consensus: CBDCs are technically feasible but politically and economically premature — the benefits are uncertain, the risks are real, and the private sector may deliver digital money faster.
