---
title: 08. Project Finance and Public-Private Partnerships
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/08_project_finance_and_ppp.md
document_type: document
last_reviewed: 2026-11-30
---
# 08. Project Finance and Public-Private Partnerships

## 8.1 Introduction

Project finance and public-private partnerships (PPPs) are structured finance applied to large infrastructure and public projects. In project finance, a special purpose vehicle (SPV) is created to finance a single project — the project's cash flows, not the sponsor's balance sheet, support the debt. In PPPs, the private sector finances, builds, and operates public infrastructure in exchange for payments from the government or users. This chapter develops the structures, the risk allocation, the financing mechanics, and the key differences between the two.

**Canonical references.. Yescombe, *Principles of Project Finance*; Babcock & Brown on PPP; HM Treasury PPP guidance; World Bank PPP Reference Guide; Esty on project finance; "Project Finance" by Fletcher.

## 8.2 Project Finance: The Basics

### 8.2.1 The non-recourse principle

Project finance is **non-recourse** (or limited-recourse): the lenders' only claim is on the project's cash flows and assets, not on the sponsor's other assets. This is achieved through:

- **SPV**: a bankruptcy-remote special purpose vehicle owns the project.
- **Ring-fencing**: project cash flows are trapped in the SPV and cannot be upstreamed to the sponsor.
- **Security**: lenders take security over project assets, contracts, and cash flows.

If the project fails, the lenders lose — the sponsor walks away (subject to limited guarantees). This is the opposite of corporate finance, where lenders have recourse to the whole group.

### 8.2.2 Why project finance exists

Project finance is used when:

- The project is large and capital-intensive ($100mm–$10bn+).
- The sponsor wants to isolate project risk from its balance sheet.
- The project's cash flows are predictable and ring-fenceable (e.g., a toll road, a power plant with a PPA).
- The sponsor's credit is weaker than the project's cash flows.

### 8.2.3 The SPV structure

```
Sponsor(s) → Equity → SPV → Project
                ↓
           Lenders → Debt → SPV
```

The SPV owns the project, contracts with customers/suppliers, and services debt from project cash flows. The sponsor provides equity and limited guarantees; lenders provide senior debt.

## 8.3 Project Finance Risk Allocation

### 8.3.1 The risk matrix

Project finance allocates risks to the party best able to manage them:

| Risk | Allocated to |
|---|---|
| Construction | EPC contractor (fixed-price, delay LDs) |
| Operations | Operator (O&M contract) |
| Market/demand | Offtaker (take-or-pay contract) or market |
| Fuel/supply | Supplier (supply contract) |
| Political/regulatory | Government (concession agreement) |
| Force majeure | Shared (insurance + contracts) |
| Technology | Technology provider (performance guarantees) |

The art of project finance is the contract structure that allocates each risk to the party best able to bear it.

### 8.3.2 Key contracts

- **Concession agreement**: the government's grant of the right to build/operate the project — defines the term, the revenue mechanism, and termination rights.
- **EPC contract**: engineering, procurement, construction — fixed price, fixed date, performance guarantees.
- **O&M contract**: operations and maintenance — performance guarantees, availability requirements.
- **Offtake agreement**: the customer's commitment to buy the project's output — take-or-pay or take-and-pay.
- **Supply agreement**: fuel/raw material supply — price, volume, quality.

Each contract is a risk allocation mechanism — the project's bankability depends on the quality of these contracts.

## 8.4 Project Finance Debt

### 8.4.1 Debt sizing
n
Debt is sized to the project's cash flows — typically 70–90% of project cost, sized so that the **debt service coverage ratio (DSCR)** is adequate:

$$
\mathrm{DSCR} = \frac{\text{cash available for debt service (CADS)}}{\text{debt service}}.
$$

Lenders require DSCR ≥ 1.2–1.5 (depending on project risk) throughout the debt life. The debt is sized so that even in downside scenarios, the project can service the debt.

### 8.4.2 Debt structure

- **Senior debt**: bank loans or bonds — 70–80% of project cost.
- **Mezzanine**: subordinated debt — fills gaps.
- **Equity**: sponsor equity — 10–30% of project cost, first loss.
- **Government support**: guarantees, viability gap funding, subordinated loans.

### 8.4.3 The cash waterfall

Project cash flows are allocated per a waterfall:

1. Operating costs and taxes.
2. Senior debt service (interest + principal).
3. Reserve accounts (DSRA, MRA).
4. Mezzanine debt service.
5. Equity distributions.

This is similar to the securitization waterfall — cash is trapped to protect lenders.

## 8.5 Public-Private Partnerships (PPPs)

### 8.5.1 The PPP model

In a PPP, the private sector finances, builds, and operates a public infrastructure project in exchange for payments. The key difference from pure project finance: the **government is the customer** — the private sector provides a service to the public, and the government pays for it.

### 8.5.2 PPP payment mechanisms

- **Availability payments**: the government pays the private operator for making the asset *available* (e.g., a hospital that's open and staffed) — regardless of usage. Common for hospitals, schools, roads.
- **User payments**: the private operator collects tolls/fares directly from users (e.g., toll roads, airports). The government may provide minimum revenue guarantees.
- **Hybrid**: availability payments + user payments.

### 8.5.3 PPP risk allocation

PPPs allocate risk differently from pure project finance:

- **Construction risk**: private sector (EPC contract).
- **Demand risk**: varies — availability PPPs put demand risk on the government; user-pay PPPs put it on the private sector.
- **Political/regulatory**: government (it controls the regulatory environment).
- **Force majeure**: shared.

### 8.5.4 PPP vs. project finance

| Feature | Project finance | PPP |
|---|---|---|
| Customer | Private offtaker | Government/public |
| Demand risk | Offtaker or market | Government (availability) or private (user-pay) |
| Revenue | Commercial | Government payments or user fees |
| Term | Project life | Concession period (25–40Y) |
| Asset ownership | Private (SPV) | Reverts to government at end |

## 8.6 Worked Example: A Toll Road PPP

**Setup.** $500$mm toll road, 30-year concession. Private consortium builds and operates; government grants the concession.

**Structure:**
- SPV owns the road; consortium provides equity ($75$mm, 15%) and debt ($425$mm, 85%).
- Revenue: tolls from users.
- Government provides: land, permits, minimum revenue guarantee ($20$mm/year).
- Risk allocation: construction → EPC contractor; demand → private sector (with government floor); political → government.

**Debt sizing:** projected tolls $60$mm/year growing 2%/year; debt service $35$mm/year → DSCR ≈ 1.7 — bankable.

**Outcome:** if tolls underperform, the government guarantee kicks in; if construction fails, the EPC contractor pays delay damages; the SPV's lenders are protected by the ring-fencing and security.

## 8.7 Key Risks and Challenges

### 8.7.1 Construction risk

The biggest risk — cost overruns, delays, technical failure. Mitigated by fixed-price EPC contracts with performance guarantees and delay liquidated damages.

### 8.7.2 Demand risk

Will users pay? For availability PPPs, the government bears it; for user-pay, the private sector does. Demand risk is the hardest to allocate and the most common cause of project failure.

### 8.7.3 Political/regulatory risk

Government can change rules, taxes, or the concession terms. Mitigated by concession agreements with change-of-law provisions and government guarantees.

### 8.7.4 Refinancing risk

Project debt is often short-term (5–7Y) but the project life is long (25–30Y). The project must be refinanced — if credit conditions tighten, refinancing fails. This was a major issue in 2008.

## 8.8 Summary

- **Project finance** = non-recourse SPV financing based on project cash flows; debt sized to DSCR.
- **Risk allocation** is the core skill — each risk assigned to the party best able to manage it.
- **Key contracts**: concession, EPC, O&M, offtake, supply — each allocates risk.
- **PPPs** = private finance/build/operate of public infrastructure; government pays availability or users pay tolls.
- **Waterfall**: operating costs → senior debt → reserves → mezzanine → equity.
- **Risks**: construction, demand, political, refinancing — mitigated by contract structure.
