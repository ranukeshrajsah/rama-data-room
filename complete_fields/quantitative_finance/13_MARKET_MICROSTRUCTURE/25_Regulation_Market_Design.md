---
title: "25. Regulatory Landscape: MiFID, Reg NMS, and Market Design"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/25_Regulation_Market_Design.md
document_type: document
last_reviewed: 2026-11-30
pro_fragmentation: "competition lowers costs, innovation, specialized venues."
anti_fragmentation: "complexity, arms race, regulatory arbitrage, systemic risk."
---
# 25. Regulatory Landscape: MiFID, Reg NMS, and Market Design

## 25.1 U.S. Equity Regulation

### 25.1.1 Regulation NMS (2005)

Reg NMS created the modern U.S. equity market structure:

- **Rule 610 (Access):** exchanges must provide non-discriminatory access to quotations; fee caps ($0.003/share for stocks ≥$1).
- **Rule 611 (Order Protection):** trade-through prohibition — must execute at NBBO or better unless exception.
- **Rule 612 (Sub-Penny):** prohibits sub-penny quoting for stocks ≥$1.

Reg NMS accelerated fragmentation — 16 exchanges + ~30 ATSs + wholesalers. Trade-through protection consolidated the NBBO but execution remains dispersed.

### 25.1.2 Regulation ATS

ATSs (dark pools, ECNs) must register with SEC, file Form ATS-N (since 2018), comply with recordkeeping, supervision, fair-access rules.

### 25.1.3 Rule 605/606

- **Rule 605:** monthly execution quality reports — effective spreads, price improvement by venue.
- **Rule 606:** quarterly order-routing reports — where brokers route orders, PFOF amounts.

## 25.2 European Regulation: MiFID II

MiFID II (2018) reformed European markets:

- **Double volume caps:** dark trading limited to 4% per venue, 8% market-wide.
- **Systematic internalizer regime:** investment firms executing client orders internally must be registered and meet transparency obligations.
- **Unbundling:** research and execution services must be priced separately.
- **Transaction reporting:** comprehensive trade reporting to regulators.
- **Best execution:** strengthened obligations with quantitative metrics.

## 25.3 Other Regulatory Frameworks

- **Dodd-Frank (2010):** swaps regulation, spoofing ban, Volcker Rule, clearing mandates.
- **EMIR (EU):** European Market Infrastructure Regulation — clearing and reporting.
- **Basel III:** capital requirements affecting market making.
- **SEC Rule 15c3-5:** market access rule — brokers must have risk controls for direct market access.

## 25.4 Market Design Proposals

- **Frequent batch auctions (Budish, Cramton & Shim 2015):** replace continuous trading with uniform-price auctions every ~100ms — eliminates latency arms race.
- **Transaction taxes:** Tobin tax on financial transactions — reduce speculation but may reduce liquidity.
- **Speed bumps:** IEX model — intentional delays to level field.
- **Consolidated tape:** expand NBBO to include depth and off-exchange trades.
- **Maker-taker reform:** cap or eliminate rebates — reduce routing distortions.

## 25.5 Enforcement and Surveillance

- **SEC/CFTC:** manipulation cases (spoofing, layering, wash trading).
- **Exchange surveillance:** real-time monitoring for market abuse.
- **FINRA:** broker-dealer oversight, best execution.
- **FCA (UK):** post-Brexit UK regime.

## 25.6 The Regulatory Debate

**Pro-fragmentation:** competition lowers costs, innovation, specialized venues.
**Anti-fragmentation:** complexity, arms race, regulatory arbitrage, systemic risk.

The equilibrium is path-dependent — each regulatory change reshapes venue competition and HFT economics.

## 25.7 Summary

U.S. Reg NMS and MiFID II define modern market structure — trade-through protection, access rules, dark pool caps, best execution. Enforcement targets manipulation (spoofing, layering). Market design proposals (batch auctions, transaction taxes, speed bumps) attempt to balance competition, efficiency, and stability. Regulation is path-dependent — each change reshapes the equilibrium.

## References

- SEC Regulation NMS (2005); Regulation ATS.
- MiFID II (2014/65/EU); MiFIR (600/2014).
- Dodd-Frank Wall Street Reform and Consumer Protection Act (2010).
- Budish, E., Cramton, P., & Shim, J. (2015). The high-frequency trading arms race. *QJE*.
