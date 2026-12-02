---
title: 08. Wrong-Way Risk and Right-Way Risk
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/08_wrong_way_and_right_way_risk.md
document_type: document
last_reviewed: 2026-11-30
---
# 08. Wrong-Way Risk and Right-Way Risk

## 8.1 Introduction

Wrong-way risk (WWR) is the dangerous correlation between a counterparty's credit quality and the bank's exposure to that counterparty: the exposure is highest precisely when the counterparty is most likely to default. Right-way risk (RWR) is the benign opposite — exposure high when the counterparty is safest. WWR is one of the most important and least tractable aspects of CCR: it can multiply CVA by an order of magnitude and is a primary driver of wrong-way capital charges and limit exceptions. This chapter develops the taxonomy, the modeling approaches, and the management framework.

**Canonical references.. Gregory, *Counterparty Credit Risk* (chapters on wrong-way risk); Pykhtin (2009, 2010) on WWR modeling; Gregory & Lickert; BCBS *Application of Basel II to trading activities* (2009); Canabarro et al. (2003).

## 8.2 Taxonomy of Wrong-Way Risk

### 8.2.1 Specific vs. general wrong-way risk

- **Specific WWR**: the correlation is driven by a *name-specific* factor linking the counterparty's credit to the exposure. Example: a bank lends to a company and simultaneously sells it a commodity swap on the company's own product — if the product price falls, both the company's credit and the swap's value-to-us deteriorate.
- **General WWR**: the correlation runs through a *systematic* factor affecting many names and the market simultaneously. Example: an equity swap with a bank counterparty — in a market crash, equity exposures rise (for payer swaps) and *all* bank credits widen (systematic WWR).

### 8.2.2 The exposure-credit correlation

The core quantity is the correlation $\rho$ between the market factor driving exposure $V(t)$ and the counterparty's credit spread (or default intensity $\lambda_C$). WWR exists when $\rho > 0$ in the relevant direction:

- If $V$ increases when credit widens → specific/general WWR.
- If $V$ decreases when credit widens → right-way risk.

### 8.2.3 Direction matters

WWR is asymmetric: it only matters when the exposure is *positive* to us. A payer swap that gains value when rates fall is WWR if the counterparty's credit *also* widens when rates fall (e.g., a rates receiver... need care). The relevant correlation is between the counterparty's default intensity and *our positive exposure*.

## 8.3 Examples of Wrong-Way Risk

### 8.3.1 Commodity producers and consumers

A gold miner enters a gold-price *receiver* swap (sells forward gold production). If gold prices fall, the swap gains value to the miner (they sold high)... wait — for the *bank*, the swap is the opposite: the bank is long gold via the swap. If gold falls, the swap loses value to the bank → exposure to the miner *decreases*. But the miner's credit *also* deteriorates when gold falls → the bank's *negative* exposure (we owe them) increases while their default probability rises. This is WWR for the *negative* exposure — it matters for DVA and for collateral, but for CVA (positive exposure) it's actually right-way.

The classic WWR example is the reverse: a bank *buys* commodity exposure from a producer via a swap — if commodity prices rise, exposure to the producer rises and the producer's credit *improves* (right-way). To create WWR, the bank must be *short* the commodity with a producer counterparty: if prices fall, the producer defaults AND the swap moves against the bank (bank is long... need consistent signs).

The cleanest example: **an airline hedging fuel costs**. The airline buys oil swaps (payer of fixed, receiver of floating oil price — i.e., the bank is short oil). If oil prices *rise*, the airline's hedge loses money (they pay fixed, receive... actually the airline *receives* the floating oil price leg). If oil rises, airline's credit *improves* (lower fuel costs net of hedge) but the swap's MTM to the bank... The WWR arises when the airline's credit deteriorates (oil rises → higher fuel costs → weaker credit) while the swap exposure to the bank increases — if the bank is *long* oil via the swap (received fixed, pays floating), oil rising means the bank pays more floating → swap loses value to bank → negative exposure. Hmm.

Let me state it cleanly: **WWR exists when the counterparty's credit spread is positively correlated with our positive exposure.** A concrete case: a European bank with an FX swap against a Greek corporate — if EUR weakens (Greek credit widens), the FX exposure to the Greek corporate increases while their default probability rises.

### 8.3.2 Sovereign and financial institution WWR

A bank has a derivatives portfolio with a sovereign counterparty (e.g., an emerging-market government). If the sovereign's currency devalues, the sovereign's credit widens and the bank's FX exposure to the sovereign (if the bank is long the sovereign's currency) increases — classic sovereign WWR. This was a major factor in the 2010s European sovereign crisis: banks' exposures to peripheral sovereigns and banks were correlated.

### 8.3.3 Financial institution WWR

A bank trades with another bank; both have correlated credit (systematic WWR). In a crisis, all bank credits widen together and exposures (especially to risky products) increase. This is the "wrong-way" that amplifies systemic risk — the reason G-SIBs face higher CVA capital.

## 8.4 Modeling Wrong-Way Risk

### 8.4.1 The joint simulation approach

The rigorous approach simulates market factors and the counterparty's credit *jointly*:

1. Model the counterparty's default intensity $\lambda_C(t)$ as a function of the market factors: $\lambda_C = f(X(t), \epsilon_C)$ where $\epsilon_C$ is an idiosyncratic credit factor.
2. Simulate $X(t)$ (market) and $\epsilon_C$ (credit) with correlation $\rho$.
3. At each path, compute $V(t)$ (exposure) and $\lambda_C(t)$ (default intensity).
4. CVA = $\mathbb{E}[\int D \cdot \max(V,0) \cdot \lambda_C \cdot \mathbf{1}_{\text{survival}} dt]$ — the exposure and default intensity are now correlated within each path.

This is the "full" WWR model. It requires:
- A credit model for the counterparty (e.g., a reduced-form intensity model or structural model).
- A specified correlation between the credit factor and market factors.
- Joint calibration to CDS spreads and market data.

### 8.4.2 The credit-factor approach

A practical implementation adds a **credit factor** to the market simulation:

$$
\lambda_C(t) = \bar\lambda_C(t) \exp\left(\beta \cdot Z(t) + \sigma_C W_C(t)\right),
$$

where $Z(t)$ is a market factor (e.g., the relevant rate/FX/commodity) and $W_C$ an idiosyncratic Brownian. The loading $\beta$ controls the WWR strength. Calibrate $\beta$ to:
- Historical correlation between the counterparty's CDS spread and the market factor.
- Stress scenarios (e.g., the 2008 crisis correlation).
- Expert judgment for names with no history.

### 8.4.3 The multiplier approach

A simpler approach computes CVA assuming independence, then applies a **WWR multiplier**:

$$
\mathrm{CVA}_{\text{WWR}} = \mathrm{CVA}_{\text{indep}} \times (1 + \alpha \cdot \rho \cdot \text{tail factor}),
$$

where $\alpha$ is a calibration constant. This is less accurate but operationally simple — used for screening and limit purposes. Regulators require explicit WWR treatment for material exposures; the multiplier is acceptable for small ones.

### 8.4.4 Specific WWR modeling

For specific WWR (name-specific correlation), the counterparty's credit is modeled as a function of the *specific* exposure driver. Example: a mining company counterparty whose credit depends on the commodity price that also drives the swap. The model links $\lambda_C$ directly to the commodity price factor — the WWR is built into the credit model.

## 8.5 Right-Way Risk

Right-way risk is the mirror image: exposure high when counterparty credit is strong. It *reduces* CVA relative to independence. Regulators do not give capital credit for RWR in the standardized framework, but economic pricing can recognize it. RWR is less dangerous but still matters for accurate XVA — a book full of RWR trades has lower CVA than the independence assumption suggests.

## 8.6 WWR in Capital and Margining

### 8.6.1 Capital

Basel III requires explicit WWR capital: under SA-CCR and IMM, exposures with WWR characteristics receive higher risk weights or additional capital. The CVA capital framework (FRTB-CVA) includes a WWR multiplier for certain exposures. Desks must identify and flag WWR trades.

### 8.6.2 Margining

WWR names typically require **higher IM** — the MPOR exposure is larger because the exposure-credit correlation amplifies the tail. SIMM has a WWR add-on for certain product/risk-class combinations. CSAs may include larger IA or more frequent margining for WWR names.

### 8.6.3 Limits

WWR exposures are subject to tighter limits: lower counterparty limits, higher capital charges, mandatory hedging where possible. Some banks prohibit WWR trades outright unless hedged.

## 8.7 Hedging Wrong-Way Risk

### 8.7.1 The hedging challenge

WWR is hard to hedge because the exposure and the credit are correlated — you cannot independently hedge the market risk and the credit risk. If you hedge the market exposure (e.g., sell the commodity), you change the exposure profile and may *reduce* the WWR. If you hedge the credit (buy CDS), you reduce CVA but the CDS itself has market risk.

### 8.7.2 Practical hedges

- **CDS on the counterparty**: reduces CVA but introduces basis risk (the CDS spread may not move with the exposure driver).
- **Proxy hedges**: for general WWR (e.g., bank counterparty), hedge with index CDS or a basket — imperfect but better than nothing.
- **Structural changes**: move the trade to a cleared CCP (eliminates bilateral WWR), or restructure so the exposure driver differs from the credit driver.
- **Limits and avoidance**: for severe WWR, the cheapest hedge is not to trade.

## 8.8 Worked Example: Sovereign WWR

**Setup.** Bank has a $200$mm FX swap with a peripheral European sovereign counterparty: bank receives EUR, pays USD (long EUR exposure). EUR/USD = 1.10. Sovereign 5Y CDS = 300bp.

**WWR mechanism:** if EUR weakens (say to 1.00), the bank's EUR receivable falls in USD terms → exposure to the sovereign *decreases* — actually this is right-way for the bank's positive exposure. But if the bank is *short* EUR (pays EUR, receives USD), EUR weakening increases the USD value of what the sovereign owes... Let me set: bank pays EUR, receives USD → bank is short EUR. If EUR weakens, the bank's obligation (pay EUR) is worth less in USD → the sovereign owes the bank less? No — if bank pays EUR and receives USD fixed, and EUR weakens, the bank pays fewer USD-equivalent... 

The clean version: bank has a trade where it is *long* the sovereign's currency exposure (receives the sovereign currency). If the currency devalues, the sovereign's credit widens AND the bank's exposure (in the devalued currency converted at spot) changes. For a EUR receiver vs USD payer, if EUR falls, the EUR leg is worth less → bank's positive exposure *falls* → right-way. For a USD receiver vs EUR payer (bank pays EUR), if EUR falls, bank pays less EUR → owes less → the sovereign's obligation to bank (USD) unchanged... 

The actual WWR case: bank is *short* EUR (pays EUR, receives USD) with a peripheral sovereign. EUR crashes → sovereign credit widens → the bank's EUR payment obligation is now cheaper in USD → the *value to the bank* of the trade *increases* (they pay less valuable EUR). If EUR → 0.80, the bank's gain on the trade increases while sovereign default risk rises → WWR on the *positive* exposure. Yes — this is the classic setup: **paying the weakening currency creates WWR when the payer's counterparty is the sovereign whose currency is weakening.**

**Quantification:** EUR falls 20% (1.10→0.88). Bank's EUR payment leg PV drops by ~$36$mm on $200$mm notional. Bank's positive exposure to sovereign rises by ~$36$mm while sovereign CDS widens from 300→800bp. CVA roughly triples. This is why peripheral sovereign trades were severely restricted post-2010.

## 8.9 Summary

- **WWR** = positive correlation between counterparty credit and our positive exposure; **RWR** = negative correlation.
- **Specific WWR** is name-driven; **general WWR** is systematic (e.g., all bank credits in a crisis).
- Modeling: joint simulation of market factors and credit intensity with correlation $\beta$; or multiplier approximation for screening.
- WWR amplifies CVA, PE, IM, and capital; requires explicit treatment.
- Hedging is hard; CDS hedges have basis risk; structural fixes (clearing, restructuring) may be cheaper.
- Severe WWR trades are limited or prohibited.
