---
title: "Trade & Finance — Equations & Models Archive"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/26_EQUATIONS_AND_MODELS/trade_finance.md
document_type: document
last_reviewed: 2026-11-30
formula: "P = E·P* (absolute PPP) or %ΔE = π − π* (relative PPP), where P = domestic price level, E = exchange rate (domestic per foreign currency), P* = foreign price level, π = domestic inflation, π* = foreign inflation."
variables: "P = domestic price level; P* = foreign price level; E = nominal exchange rate; π, π* = inflation rates."
units: "P, P* in index or currency/unit; E in domestic currency per foreign currency; π in percent."
assumptions: "Law of one price holds for all goods; no transport costs, tariffs, or non-traded goods; goods are homogeneous; markets integrated."
origin: "Cassel (1918) formalized; earlier by Wheatley (1779), Ricardo."
interpretation: "Exchange rates adjust to equalize price levels across countries. If domestic inflation exceeds foreign, domestic currency depreciates (E rises). Absolute PPP rarely holds exactly; relative PPP holds better in long run."
applications: "Exchange-rate forecasting, currency crisis analysis, international price comparisons (Big Mac index), trade policy."
limitations: "Law of one price fails for non-traded goods, services, differentiated products; transport costs and tariffs create persistent deviations; Balassa–Samuelson effect (productivity differences)."
extensions: "Balassa–Samuelson model (productivity-driven real appreciation); Penn effect (price level differences correlate with income); purchasing power parity puzzles (persistent deviations)."
numerical_example: "US price level P_US = 1.0, Eurozone P_EU = 1.2. Absolute PPP exchange rate: E = P_US/P_EU = 1/1.2 = 0.833 USD per EUR. If actual E = 1.10 USD per EUR, euro is overvalued by 32% — eurozone goods expensive. Relative PPP: if US inflation π_US = 3%, EU inflation π_EU = 1%: %ΔE = 3 − 1 = 2% — dollar depreciates 2% per year to maintain PPP."
---
# Trade & Finance — Equations & Models Archive

Scope: international trade theory, exchange rates, and asset-pricing foundations. All formulas assume standard neoclassical or finance conventions. **Every model is conditional on its assumptions; none is a universal law.**

---

## 1. Purchasing Power Parity (PPP)

**Formula:** P = E·P* (absolute PPP) or %ΔE = π − π* (relative PPP), where P = domestic price level, E = exchange rate (domestic per foreign currency), P* = foreign price level, π = domestic inflation, π* = foreign inflation.

**Variables:** P = domestic price level; P* = foreign price level; E = nominal exchange rate; π, π* = inflation rates.

**Units:** P, P* in index or currency/unit; E in domestic currency per foreign currency; π in percent.

**Assumptions:** Law of one price holds for all goods; no transport costs, tariffs, or non-traded goods; goods are homogeneous; markets integrated.

**Origin:** Cassel (1918) formalized; earlier by Wheatley (1779), Ricardo.

**Interpretation:** Exchange rates adjust to equalize price levels across countries. If domestic inflation exceeds foreign, domestic currency depreciates (E rises). Absolute PPP rarely holds exactly; relative PPP holds better in long run.

**Applications:** Exchange-rate forecasting, currency crisis analysis, international price comparisons (Big Mac index), trade policy.

**Limitations:** Law of one price fails for non-traded goods, services, differentiated products; transport costs and tariffs create persistent deviations; Balassa–Samuelson effect (productivity differences).

**Extensions:** Balassa–Samuelson model (productivity-driven real appreciation); Penn effect (price level differences correlate with income); purchasing power parity puzzles (persistent deviations).

**Numerical example:** US price level P_US = 1.0, Eurozone P_EU = 1.2. Absolute PPP exchange rate: E = P_US/P_EU = 1/1.2 = 0.833 USD per EUR. If actual E = 1.10 USD per EUR, euro is overvalued by 32% — eurozone goods expensive. Relative PPP: if US inflation π_US = 3%, EU inflation π_EU = 1%: %ΔE = 3 − 1 = 2% — dollar depreciates 2% per year to maintain PPP.

---

## 2. Interest Rate Parity (IRP)

**Formula:** (1+i)/(1+i*) = E^e/E or F/E = (1+i)/(1+i*) (covered interest parity); or (F−E)/E = i − i* (approximation).

**Variables:** i = domestic nominal interest rate; i* = foreign nominal interest rate; E = spot exchange rate; F = forward exchange rate; E^e = expected future spot rate.

**Units:** Rates in percent or decimal; E, F in domestic currency per foreign currency.

**Assumptions:** Covered: no arbitrage, capital mobility, no transaction costs, forward market exists. Uncovered: rational expectations, risk neutrality (or constant risk premium).

**Origin:** Keynes (1923) covered; formalized by Mundell (1962), Fleming (1962).

**Interpretation:** Covered IRP: forward premium/discount equals interest differential — no arbitrage. Uncovered IRP: expected depreciation equals interest differential — expected return equalization.

**Applications:** Currency crisis analysis, carry trade, international capital flows, monetary policy coordination.

**Limitations:** Covered IRP holds tightly (arbitrage); uncovered IRP fails empirically (forward premium puzzle — high-interest currencies tend to appreciate, not depreciate); risk premia vary.

**Extensions:** Uncovered interest parity puzzle (Fama 1984); risk premium models; carry trade anomalies; Dornbusch overshooting model.

**Numerical example:** US interest rate i = 5%, Japan i* = 1%, spot E = 110 JPY per USD. Covered IRP: F = E·(1+i*)/(1+i) = 110·1.01/1.05 = 105.8 JPY per USD (forward discount of dollar — dollar expected to depreciate). If actual forward F = 106, arbitrage: borrow USD at 5%, convert to JPY, invest at 1%, sell forward at 106 — check: borrow $100 → ¥11,000 → invest → ¥11,110 → convert forward at 106 → $104.81 < $105 owed — no arbitrage if F = 105.8 exactly. Uncovered IRP: if expected future spot E^e = 105.8, expected return equalization holds.

---

## 3. Gravity Model of Trade

**Formula:** X_ij = G·(Y_i·Y_j)/D_ij^β or X_ij = exp(β₀ + β₁lnY_i + β₂lnY_j − β₃lnD_ij + γ·Controls_ij + ε_ij).

**Variables:** X_ij = trade flow from country i to j; Y_i, Y_j = GDP of countries; D_ij = distance; G = constant; β = elasticities; Controls = language, borders, colonial ties, etc.

**Units:** X_ij in currency; Y in currency; D in km; β dimensionless.

**Assumptions:** Trade flows proportional to economic size and inversely to distance; frictionless except for distance and controls; symmetric trade costs.

**Origin:** Tinbergen (1962) applied Newton's gravity to trade; Anderson–van Wincoop (2003) structural foundation.

**Interpretation:** Larger economies trade more; closer economies trade more; common language/colonial ties increase trade. Distance elasticity typically −0.7 to −1.0.

**Applications:** Trade policy evaluation, gravity-based trade forecasts, sanctions analysis, migration modeling.

**Limitations:** Reduced-form — no microfoundation in basic version (Anderson–van Wincoop provides structural); distance is imperfect proxy for trade costs; endogeneity (trade may affect GDP).

**Extensions:** Structural gravity (Anderson–van Wincoop); firm-level gravity (Melitz); dynamic gravity; gravity with non-tariff barriers.

**Numerical example:** X_ij = 0.1·(Y_i·Y_j)/D_ij. US GDP Y_i = $20T, China Y_j = $14T, distance D = 10,000 km: X = 0.1·(20·14)/10000 = 0.1·280/10000 = 0.0028 ($2.8B). If distance halves to 5,000 km: X = 0.1·280/5000 = 0.0056 ($5.6B) — doubles. If China GDP doubles to $28T: X = 0.1·(20·28)/10000 = 0.0056 — also doubles. Gravity model well-fit to trade data (R² typically > 0.9 in log form).

---

## 4. Heckscher–Ohlin Model

**Formula:** Comparative advantage determined by factor endowments — capital-abundant country exports capital-intensive goods; labor-abundant exports labor-intensive goods.

**Variables:** K/L = capital-labor ratio; goods classified by factor intensity (capital-intensive vs. labor-intensive).

**Units:** Ratios dimensionless; output in units.

**Assumptions:** Two factors (K, L); two goods; constant returns to scale; identical technology across countries; factor immobility between countries (but mobile within); perfect competition.

**Origin:** Heckscher (1919), Ohlin (1933); formalized by Samuelson (1948), Stolper–Samuelson (1941).

**Interpretation:** Countries export goods intensive in their abundant factor. Trade raises demand for abundant factor — raises its relative price (Stolper–Samuelson theorem). Trade can hurt the scarce factor (distributional consequences).

**Applications:** Trade policy, development economics, factor-price equalization predictions, trade and inequality analysis.

**Limitations:** Factor-price equalization rarely observed empirically; assumes identical technology — fails with technology differences; static model (no dynamics); assumes no increasing returns.

**Extensions:** Specific factors model (short-run); new trade theory (Krugman — increasing returns); Ricardian model (technology differences); gravity model (empirical).

**Numerical example:** Country A: K/L = 10 (capital-abundant); Country B: K/L = 2 (labor-abundant). Good X capital-intensive (K/L = 8), Good Y labor-intensive (K/L = 1). Country A exports X, imports Y. Trade raises demand for capital in A — capital price rises, labor price falls (Stolper–Samuelson). Country B exports Y, imports X — labor price rises, capital price falls. Factor-price equalization: if trade equalizes goods prices, factor prices converge — but empirically incomplete.

---

## 5. Ricardian Trade Model

**Formula:** Comparative advantage determined by relative productivity — country exports good with lower opportunity cost (relative price of labor).

**Variables:** a_ij = unit labor requirement for good i in country j; w_i = wage rate; p_i = price of good i.

**Units:** a_ij in labor-hours per unit; wages in currency/hour; prices in currency/unit.

**Assumptions:** One factor (labor); two goods; constant returns to scale; labor mobile within country, immobile between countries; perfect competition; no transport costs.

**Origin:** Ricardo (1817) *On the Principles of Political Economy*; formalized by Jones (1961).

**Interpretation:** Even if one country is absolutely more efficient in both goods, it specializes in the good where its advantage is greatest (comparative advantage). Trade benefits both countries by expanding consumption possibilities.

**Applications:** Trade theory foundations, comparative advantage analysis, trade policy debates.

**Limitations:** One-factor model — ignores capital, land, technology differences; assumes constant returns; static (no dynamics); labor immobility between countries is strong assumption.

**Extensions:** Multi-country, multi-good models; specific factors; new trade theory; gravity model; heterogeneous firms (Melitz 2003).

**Numerical example:** Country A: a_wine = 1 labor-hour, a_cloth = 2 labor-hours. Country B: a_wine = 6, a_cloth = 3. Country A has absolute advantage in both, but comparative advantage in wine (opportunity cost: 1/2 cloth per wine vs. B's 2 cloth per wine). Country B has comparative advantage in cloth (opportunity cost: 3/6 = 0.5 wine per cloth vs. A's 2 wine per cloth). Trade: A specializes in wine, B in cloth. World output increases: without trade, each produces both goods; with trade, specialization frees labor for more production.

---

## 6. Ricardian Equivalence

**Formula:** ΔB = −PV(ΔT) (increase in government borrowing equals present value of future tax increases); or ΔC = −ΔT/(1+r) for one-period horizon.

**Variables:** B = government debt; T = taxes; r = interest rate; C = consumption; PV = present value.

**Units:** All in currency.

**Assumptions:** Rational expectations; perfect capital markets; lump-sum taxes; no borrowing constraints; consumers internalize government's intertemporal budget constraint; no distortionary taxes.

**Origin:** Barro (1974) building on Ricardo (1817); formalized by Barro (1979).

**Interpretation:** Government borrowing is equivalent to taxation — consumers anticipate future taxes to repay debt, so they save the tax cut, leaving consumption unchanged. Fiscal policy is neutral.

**Applications:** Fiscal policy analysis, debt sustainability, tax policy, macroeconomic theory.

**Limitations:** Borrowing constraints (liquidity-constrained consumers don't save); finite horizons (bequest motives needed); distortionary taxes (deadweight loss); myopia; uncertainty.

**Extensions:** Liquidity-constrained consumers (MPC higher); finite horizons; distortionary taxation (Barro's own extension); Ricardian non-equivalence (empirical evidence mixed).

**Numerical example:** Government cuts taxes by $100, borrows $100 at r = 5%. Consumers anticipate future tax of $105 in one year. Present value of future tax = $105/1.05 = $100 — equals tax cut. If consumers are Ricardian, they save the $100 (invest at 5% → $105), pay future tax $105 — consumption unchanged. If consumers are liquidity-constrained (can't borrow), they spend the $100 — consumption rises by $100. Empirical evidence: mixed — some studies find partial Ricardian equivalence (MPC ~0.2–0.5), others find no equivalence.

---

## 7. Consumption Euler Equation

**Formula:** E_t[β(C_{t+1}/C_t)^{−γ} R_{t+1}] = 1, where β = discount factor, γ = relative risk aversion, R_{t+1} = gross return on asset.

**Variables:** C_t = consumption; β = time preference (0 < β < 1); γ = risk aversion; R_{t+1} = gross return; E_t = conditional expectation.

**Units:** β, γ dimensionless; C in currency; R dimensionless (1 + net return).

**Assumptions:** Rational expectations; smooth consumption; complete markets (or complete spanning); no borrowing constraints; CRRA utility (or general smooth utility).

**Origin:** Lucas (1978), Breeden (1979); consumption CAPM; Hansen–Singleton (1982) GMM estimation.

**Interpretation:** Marginal utility today equals discounted expected marginal utility tomorrow times return. High risk aversion (γ) ⇒ higher required returns for risky assets. Links consumption to asset pricing — consumption-based CAPM.

**Applications:** Asset pricing, consumption forecasting, GMM estimation of risk aversion, macro-finance integration.

**Limitations:** Consumption is smooth — Euler equation implies low equity premium puzzle (Mehra–Prescott 1985); measurement error in consumption; incomplete markets; borrowing constraints.

**Extensions:** Habit formation; long-run risks (Bansal–Yaron); rare disasters; heterogeneous agents; Epstein–Zin preferences (separate risk aversion and intertemporal substitution).

**Numerical example:** β = 0.98, γ = 2, C_{t+1}/C_t = 1.02 (expected growth), R_{t+1} = 1.05 (gross return). Check: 0.98·(1.02)^{−2}·1.05 = 0.98·0.961·1.05 = 0.989 — less than 1, Euler equation not satisfied. To satisfy: need higher R or lower γ. If R = 1.06: 0.98·0.961·1.06 = 0.998 ≈ 1. If γ = 1.5: 0.98·(1.02)^{−1.5}·1.05 = 0.98·0.971·1.05 = 0.999 ≈ 1. GMM estimation: use moments E[β(C_{t+1}/C_t)^{−γ}R_{t+1} − 1] = 0 with instruments — Hansen–Singleton (1982) estimated γ ≈ 1–10 depending on specification.

---

*End of trade & finance. See also: `micro_foundations.md`, `macro_models.md`, `econometrics_methods.md`, `quantitative_applied.md`.*
