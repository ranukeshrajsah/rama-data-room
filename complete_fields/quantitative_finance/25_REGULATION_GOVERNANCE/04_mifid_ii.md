---
title: "04. MiFID II: Markets in Financial Instruments Directive — Trading Regulation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/25_REGULATION_GOVERNANCE/04_mifid_ii.md
document_type: document
last_reviewed: 2026-11-30
---
# 04. MiFID II: Markets in Financial Instruments Directive — Trading Regulation

## 4.1 Introduction

MiFID II (Markets in Financial Instruments Directive II), effective January 2018, is the EU's comprehensive framework for regulating investment firms, trading venues, and financial markets. It reformed MiFID I (2007) with a focus on transparency, investor protection, market structure, and systemic risk. MiFID II is one of the most detailed and complex financial regulations — it covers everything from best execution to transaction reporting to position limits. This chapter develops the key components: scope, investor protection, trading venue regulation, transparency, and the impact on market structure.

**Canonical references.. Directive 2014/65/EU (MiFID II); ESMA technical standards; FCA/PRA MiFID II implementation; "MiFID II" analyses (LSE, FIA); ESMA guidance and Q&As.

## 4.2 Scope and Definitions

### 4.2.1 Who is covered?

MiFID II applies to:

- **Investment firms**: banks and brokers providing investment services (execution, advice, portfolio management).
- **Trading venues**: regulated markets (RM), multilateral trading facilities (MTF), organized trading facilities (OTF).
- **Systematic internalizers (SIs)**: investment firms that deal on their own account on an organized basis.
- **Data reporting service providers (DRSPs)**: APA (approved publication arrangements), ARM (approved reporting mechanisms), CTP (consolidated tape provider).

### 4.2.2 The investment services

MiFID II covers: reception/transmission of orders, execution of orders, dealing on own account, portfolio management, investment advice, underwriting, placing, operation of MTF/OTF, and providing data services.

## 4.3 Investor Protection

### 4.3.1 Client categorization

MiFID II categorizes clients:

- **Retail clients**: highest protection — suitability tests, best execution, cost disclosure.
- **Professional clients**: moderate protection — can waive some protections.
- **Eligible counterparties**: lowest protection — banks, large corporates, governments.

### 4.3.2 Suitability and appropriateness

- **Suitability** (advice/portfolio management): the firm must assess the client's knowledge, experience, financial situation, and investment objectives — and recommend suitable products.
- **Appropriateness** (execution-only): the firm must assess the client's knowledge and experience — can execute without suitability if the client has the expertise.

### 4.3.3 Best execution

Firms must take all sufficient steps to obtain the **best possible result** for clients — considering price, costs, speed, likelihood of execution, and settlement. Best execution must be monitored and reported annually.

### 4.3.4 Costs and charges disclosure

Firms must disclose all costs and charges — including third-party payments (research, distribution) — in a standardized format. The "unbundling" of research from execution was a major MiFID II change: research must be paid separately or via a research payment account.

## 4.4 Trading Venue Regulation

### 4.4.1 Regulated markets (RM)

The traditional stock exchange — strict admission requirements, transparency, surveillance.

### 4.4.2 Multilateral trading facilities (MTF)

Alternative trading venues — lighter regulation than RM, can trade a wider range of instruments. Dark pools are a type of MTF.

### 4.4.3 Organized trading facilities (OTF)

A new MiFID II category — venues that can execute orders on a discretionary basis (the venue has discretion over execution). OTFs are more flexible than MTFs but less than OTC.

### 4.4.4 Systematic internalizers (SIs)

Investment firms that deal on their own account on an organized, frequent, systematic basis in financial instruments where they are the counterparty to the client. SIs must quote bid/ask prices and meet minimum size requirements — a "quoting obligation" that brings OTC trading into the regulatory perimeter.

## 4.5 Transparency Requirements

### 4.5.1 Pre-trade transparency

Trading venues must publish bid/ask quotes and order book depth before trading — for liquid instruments. Dark pools and SIs have different requirements.

### 4.5.2 Post-trade transparency

All trades must be reported publicly — price, volume, time, venue. The consolidated tape (CTP) aggregates this data.

### 4.5.3 The double volume cap
n
To prevent dark trading from undermining lit markets, MiFID II imposes a **double volume cap**: dark trading in a liquid instrument is capped at 4% of total volume per venue and 8% across all venues. If exceeded, dark trading in that instrument must stop.

## 4.6 Market Structure Reforms

### 4.6.1 The tick size regime

MiFID II harmonized tick sizes across EU venues — reducing fragmentation and improving comparability.

### 4.6.2 Position limits

For commodity derivatives, MiFID II imposes position limits to prevent market abuse and excessive speculation.

### 4.6.3 Algorithmic trading

Firms using algorithmic trading must have:

- **Risk controls**: pre-trade controls to prevent erroneous orders.
- **Testing**: algorithms must be tested before deployment.
- **Kill switches**: ability to halt trading.
- **Registration**: algorithmic traders must register with regulators.

## 4.7 Transaction Reporting

### 4.7.1 The reporting obligation

All transactions in financial instruments must be reported to regulators within one business day — the "transaction reporting" requirement. Reports go to ARM/CTP and then to ESMA.

### 4.7.2 The data explosion

MiFID II transaction reporting generated massive data volumes — the "MiFID II data challenge" is one of the biggest operational burdens. Firms must report dozens of fields per trade.

## 4.8 Impact on Market Structure

### 4.8.1 Fragmentation

MiFID II increased venue fragmentation — more MTFs, SIs, and OTFs. The consolidated tape was meant to address this but remains incomplete.

### 4.8.2 Dark trading

The double volume cap limited dark trading but didn't eliminate it — dark pools remain significant for large institutional orders.

### 4.8.3 The buy-side impact

MiFID II's unbundling of research forced asset managers to pay for research separately — changing the economics of the asset management industry. Many smaller managers consolidated or exited.

### 4.8.4 The systematic internalizer shift

SIs grew significantly — banks internalizing more flow rather than routing to exchanges. This is a form of "internalization" that reduces exchange volume but may improve execution for clients.

## 4.9 MiFID II vs. MiFID I

| Feature | MiFID I | MiFID II |
|---|---|---|
| Scope | Investment services | Expanded (data, commodities) |
| Transparency | Limited | Comprehensive (pre/post trade) |
| Venue types | RM, MTF | RM, MTF, OTF, SI |
| Best execution | General | Detailed (cost disclosure) |
| Transaction reporting | Limited | Comprehensive |
| Algorithmic trading | Not covered | Regulated |

## 4.10 Summary

- **MiFID II** = EU framework for investment firms, trading venues, and market structure.
- **Investor protection**: client categorization, suitability, best execution, cost disclosure.
- **Trading venues**: RM, MTF, OTF, SI — with transparency requirements.
- **Transparency**: pre/post-trade transparency, double volume cap for dark trading.
- **Market structure**: tick sizes, position limits, algorithmic trading rules.
- **Impact**: fragmentation, dark trading limits, research unbundling, SI growth.
