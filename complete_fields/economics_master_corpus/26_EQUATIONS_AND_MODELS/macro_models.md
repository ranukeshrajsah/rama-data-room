---
title: "Macro Models — Equations & Models Archive"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/26_EQUATIONS_AND_MODELS/macro_models.md
document_type: document
last_reviewed: 2026-11-30
formula: "k̇ = sf(k) − (n + g + δ)k, where k = K/L (capital per worker), s = saving rate, f(k) = production per worker, n = population growth, g = technological progress rate, δ = depreciation rate."
variables: "k = capital-labor ratio; s = saving rate; f(k) = output per worker; n = labor force growth; g = TFP growth; δ = depreciation."
units: "k, y in currency or physical units per worker; rates dimensionless (per year)."
assumptions: "Closed economy; constant returns to scale; diminishing returns to capital; exogenous saving rate; no human capital (in basic model); Cobb–Douglas or CES production."
origin: "Solow (1956), Swan (1956); extended by Mankiw–Romer–Weil (1992) with human capital."
interpretation: "Capital deepening (k rises) until depreciation + dilution balance investment. Steady state: sf(k*) = (n+g+δ)k*. Growth rate of output per worker = g (exogenous); level effects from saving rate, population growth, depreciation."
applications: "Growth accounting, convergence analysis, development policy, cross-country income comparisons."
limitations: "Exogenous saving rate — no optimization; exogenous technological progress; no human capital (in basic model); assumes closed economy."
extensions: "Endogenous growth (AK, Romer); human capital; open economy (Mundell–Fleming); multiple sectors; human capital (Mankiw–Romer–Weil); quality-adjusted labor."
numerical_example: "Cobb–Douglas y = k^0.3, s = 0.2, n = 0.01, g = 0.02, δ = 0.05. Steady state: 0.2·k^0.3 = (0.01+0.02+0.05)k = 0.08k ⇒ k^0.7 = 2.5 ⇒ k* = 2.5^{1/0.7} ≈ 2.5^{1.4286} ≈ 3.64. y* = 3.64^0.3 ≈ 1.47. Output growth = g = 2% per year. If s rises to 0.25: 0.25·k^0.3 = 0.08k ⇒ k^0.7 = 3.125 ⇒ k* = 3.125^{1.4286} ≈ 4.86, y* ≈ 1.60 — higher saving rate raises steady-state level but not growth rate."
---
# Macro Models — Equations & Models Archive

Scope: growth models, business-cycle models, monetary models, and labor-market models. All formulas assume standard neoclassical or Keynesian conventions. **Every model is conditional on its assumptions; none is a universal law.**

---

## 1. Solow Growth Model

**Formula:** k̇ = sf(k) − (n + g + δ)k, where k = K/L (capital per worker), s = saving rate, f(k) = production per worker, n = population growth, g = technological progress rate, δ = depreciation rate.

**Variables:** k = capital-labor ratio; s = saving rate; f(k) = output per worker; n = labor force growth; g = TFP growth; δ = depreciation.

**Units:** k, y in currency or physical units per worker; rates dimensionless (per year).

**Assumptions:** Closed economy; constant returns to scale; diminishing returns to capital; exogenous saving rate; no human capital (in basic model); Cobb–Douglas or CES production.

**Origin:** Solow (1956), Swan (1956); extended by Mankiw–Romer–Weil (1992) with human capital.

**Interpretation:** Capital deepening (k rises) until depreciation + dilution balance investment. Steady state: sf(k*) = (n+g+δ)k*. Growth rate of output per worker = g (exogenous); level effects from saving rate, population growth, depreciation.

**Applications:** Growth accounting, convergence analysis, development policy, cross-country income comparisons.

**Limitations:** Exogenous saving rate — no optimization; exogenous technological progress; no human capital (in basic model); assumes closed economy.

**Extensions:** Endogenous growth (AK, Romer); human capital; open economy (Mundell–Fleming); multiple sectors; human capital (Mankiw–Romer–Weil); quality-adjusted labor.

**Numerical example:** Cobb–Douglas y = k^0.3, s = 0.2, n = 0.01, g = 0.02, δ = 0.05. Steady state: 0.2·k^0.3 = (0.01+0.02+0.05)k = 0.08k ⇒ k^0.7 = 2.5 ⇒ k* = 2.5^{1/0.7} ≈ 2.5^{1.4286} ≈ 3.64. y* = 3.64^0.3 ≈ 1.47. Output growth = g = 2% per year. If s rises to 0.25: 0.25·k^0.3 = 0.08k ⇒ k^0.7 = 3.125 ⇒ k* = 3.125^{1.4286} ≈ 4.86, y* ≈ 1.60 — higher saving rate raises steady-state level but not growth rate.

---









## 2. AK / Endogenous Growth Model

**Formula:** Y = AK (AK model); or Y = K^α(AL_Y)^βL_h^{1−α−β} with α+β = 1 (Romer 1990).

**Variables:** Y = output; A = productivity/knowledge; K = capital; L_Y = labor in goods; L_h = labor in R&D; α, β = elasticities.

**Units:** Same as Solow; α, β dimensionless.

**Assumptions:** Constant returns to capital (α+β = 1); increasing returns to ideas (knowledge is non-rival); endogenous technological progress via R&D.

**Origin:** AK model (Rebelo 1991); Romer (1990) *Endogenous Technological Change*; Lucas (1988) human capital.

**Interpretation:** With constant returns to capital, growth rate depends on saving/investment rate — no diminishing returns. In Romer, ideas are non-rival — R&D investment creates permanent growth.

**Applications:** Growth theory, development economics, innovation policy, convergence debates.

**Limitations:** Constant returns to capital is strong — empirical evidence mixed; R&D externalities difficult to measure; assumes perfect competition in goods (Romer uses monopolistic competition in ideas).

**Extensions:** Schumpeterian growth (Aghion–Howitt); quality ladders; semi-endogenous growth (Jones 1995); directed technical change.

**Numerical example:** AK model: Y = AK, A = 2, K = 100 ⇒ Y = 200. Growth rate g = sA − δ = 0.2·2 − 0.05 = 0.35 (35% per year — unrealistically high; illustrates sensitivity). With depreciation: g = sA − (n+δ) = 0.4 − 0.08 = 0.32. If A grows exogenously at rate g_A: g_Y = sA·(1+g_A) − (n+δ)... standard result: with A exogenous, growth = g_A; with A endogenous, growth depends on R&D parameters.

---

## 3. Harrod–Domar Model

**Formula:** G = s/v − δ (growth rate = saving rate / capital-output ratio − depreciation).

**Variables:** G = growth rate of output; s = saving rate; v = capital-output ratio; δ = depreciation rate.

**Units:** All rates dimensionless (per year); v dimensionless.

**Assumptions:** Fixed coefficients (Leontief production); no factor substitution; exogenous saving rate; closed economy.

**Origin:** Harrod (1939), Domar (1946); development economics.

**Interpretation:** To sustain growth rate G, investment must grow at rate G; capital stock grows at rate s/v; if s/v > δ, economy grows; if s/v < δ, economy declines.

**Applications:** Development planning, growth diagnostics, capital accumulation analysis.

**Limitations:** Fixed coefficients — no substitution between capital and labor; instability (Harrod's knife-edge); no technological progress; developing-country focus.

**Extensions:** Solow model (variable coefficients); endogenous growth; multi-sector models; human capital.

**Numerical example:** s = 0.2, v = 4, δ = 0.05. G = 0.2/4 − 0.05 = 0.05 − 0.05 = 0. Zero growth — knife-edge. If s rises to 0.25: G = 0.0625 − 0.05 = 0.0125 (1.25% per year). If v falls to 3 (more efficient capital): G = 0.2/3 − 0.05 = 0.067 − 0.05 = 0.017 (1.7% per year). Shows sensitivity to parameters.

---

## 4. IS–LM Model

**Formula:** IS: Y = C(Y−T) + I(r) + G + NX; LM: M/P = L(Y, r).

**Variables:** Y = output/income; C = consumption; T = taxes; I = investment; r = interest rate; G = government spending; NX = net exports; M = money supply; P = price level; L = money demand.

**Units:** Y, C, I, G, NX in currency; r in percent or decimal; M in currency; P in currency/unit.

**Assumptions:** Closed economy (basic); Keynesian consumption function; investment depends on interest rate; money demand depends on income and interest rate; price level fixed (short run).

**Origin:** Hicks (1937) formalized Keynes (1936); IS–LM framework.

**Interpretation:** IS curve: goods market equilibrium — output determined by aggregate demand. LM curve: money market equilibrium — interest rate determined by money supply/demand. Intersection gives equilibrium Y and r.

**Applications:** Fiscal and monetary policy analysis, business-cycle analysis, macroeconomic pedagogy.

**Limitations:** Fixed price level — no inflation; closed economy (Mundell–Fleming extends); no expectations; no microfoundations (consumption, investment, money demand are ad hoc).

**Extensions:** Mundell–Fleming (open economy); AD–AS (price adjustment); New Keynesian DSGE (microfounded).

**Numerical example:** C = 0.8(Y−T) + 100 − 10r, I = 200 − 20r, G = 100, T = 100, NX = 0. M = 500, P = 1, L = 0.5Y − 10r. IS: Y = 0.8(Y−100) + 100 − 10r + 200 − 20r + 100 ⇒ Y = 0.8Y − 80 + 400 − 30r ⇒ 0.2Y = 320 − 30r ⇒ Y = 1600 − 150r. LM: 500 = 0.5Y − 10r ⇒ Y = 1000 + 20r. Solve: 1600 − 150r = 1000 + 20r ⇒ 600 = 170r ⇒ r = 3.53, Y = 1070.6. Fiscal multiplier: ΔG = 50 ⇒ ΔY = 50·(1/(1−0.8))·(LM adjustment)... with vertical LM: ΔY = 50/0.2 = 250; with upward-sloping LM: smaller multiplier.

---

## 5. AD–AS Model

**Formula:** AD: Y = Y(P) (aggregate demand, downward sloping in P); AS: Y = Y(P) (aggregate supply, upward sloping in P); equilibrium: AD = AS.

**Variables:** Y = output; P = price level; AD = aggregate demand; AS = aggregate supply.

**Units:** Y in currency or index; P in index.

**Assumptions:** Short run: sticky prices/wages (AS upward sloping); long run: flexible prices (AS vertical at potential output); demand determined by IS–LM or DSGE.

**Origin:** Samuelson (1948); formalized by Modigliani (1944), Klein (1947).

**Interpretation:** AD shifts with fiscal/monetary policy, expectations, external demand. AS shifts with technology, input prices, expectations. Intersection determines equilibrium output and price level. Short run: output can deviate from potential; long run: output returns to potential, only prices adjust.

**Applications:** Business-cycle analysis, inflation analysis, policy evaluation.

**Limitations:** Aggregate supply microfoundations weak (New Keynesian provides better); assumes single price level; ignores distribution.

**Extensions:** New Keynesian Phillips curve (microfounded); DSGE models; sectoral AD–AS; open-economy AD–AS.

**Numerical example:** AD: Y = 1000 − 50P; AS (short run): Y = 200 + 100P. Equilibrium: 1000 − 50P = 200 + 100P ⇒ 800 = 150P ⇒ P = 5.33, Y = 733.3. If AD shifts right by 100 (Y = 1100 − 50P): 1100 − 50P = 200 + 100P ⇒ 900 = 150P ⇒ P = 6, Y = 800. Both output and prices rise — demand-driven expansion. In long run, AS vertical at Y* = 800: only prices adjust to P = 6.

---

## 6. Phillips Curve

**Formula:** π = π^e − β(u − u*) + ν (expectations-augmented Phillips curve); or Δπ = −β(u − u*) + ν (accelerationist version).

**Variables:** π = inflation rate; π^e = expected inflation; u = unemployment rate; u* = natural rate of unemployment; β = slope parameter; ν = supply shock.

**Units:** Rates in percent or decimal; β dimensionless.

**Assumptions:** Short run: sticky wages/prices; long run: adaptive or rational expectations; no money illusion in long run.

**Origin:** Phillips (1958) empirical; Friedman (1968), Phelps (1967) expectations-augmented; Lucas (1972) critique.

**Interpretation:** Short run: inflation and unemployment inversely related (trade-off). Long run: no trade-off — unemployment returns to natural rate, inflation determined by expected inflation + shocks. Policy cannot permanently reduce unemployment below natural rate.

**Applications:** Monetary policy, inflation targeting, central banking, wage-price dynamics.

**Limitations:** Stability of Phillips curve questioned (flattening in 1990s–2000s); supply shocks can shift curve; measurement of u* difficult; time-varying slope.

**Extensions:** New Keynesian Phillips curve (microfounded); time-varying natural rate; hysteresis; nonlinear Phillips curve.

**Numerical example:** π = π^e − 0.5(u − 5) + ν. If π^e = 2%, u* = 5%, ν = 0: at u = 4%, π = 2 − 0.5(−1) = 2.5%. At u = 6%, π = 2 − 0.5(1) = 1.5%. If central bank tries to keep u = 4% permanently: π^e adjusts upward each period until π^e = π (expectations catch up), then u returns to 5% with π = 2.5% — no permanent gain.

---

## 7. Taylor Rule

**Formula:** i = r* + π + 0.5(π − π*) + 0.5(y − y*) (Taylor 1993); or i = r* + π + α(π − π*) + β(y − y*).

**Variables:** i = nominal interest rate (policy rate); r* = equilibrium real rate; π = inflation rate; π* = inflation target; y − y* = output gap; α, β = policy weights.

**Units:** Rates in percent or decimal; output gap in percent or decimal.

**Assumptions:** Central bank has instrument (policy rate); inflation and output gap observable (or nowcastable); stable relationship between policy rate and macro variables.

**Origin:** Taylor (1993) *Discretion versus policy rules*; Woodford (2003) microfounded version.

**Interpretation:** Central bank raises interest rate when inflation above target or output above potential; lowers when below. Taylor principle: α + β/4 > 1 for determinacy (more than one-for-one response to inflation).

**Applications:** Monetary policy, central banking, inflation targeting, DSGE models.

**Limitations:** Parameters may vary over time; zero lower bound constraint; financial stability concerns; assumes central bank can control short rate.

**Extensions:** Inertial Taylor rule (smooth rate changes); robust Taylor rules; regime-switching; zero lower bound (forward guidance).

**Numerical example:** r* = 2%, π* = 2%, α = 0.5, β = 0.5. If π = 3%, y − y* = 1%: i = 2 + 3 + 0.5(1) + 0.5(1) = 6%. If π = 1%, y − y* = −1%: i = 2 + 1 + 0.5(−1) + 0.5(−1) = 1%. Taylor principle check: α + β/4 = 0.5 + 0.125 = 0.625 < 1 — violates determinacy condition; need α + β/4 > 1. Adjust α = 1.5, β = 0.5: α + β/4 = 1.5 + 0.125 = 1.625 > 1 — satisfies.

---

## 8. Quantity Theory of Money

**Formula:** MV = PY (or M·V = P·Y), where M = money supply, V = velocity of money, P = price level, Y = real output.

**Variables:** M = money supply; V = velocity (income velocity); P = price level; Y = real GDP.

**Units:** M, PY in currency; V dimensionless (turns per year); Y in physical units or index.

**Assumptions:** V stable or predictable (quantity theorists assume constant); Y exogenous (real output determined by real factors); M exogenous (controlled by central bank).

**Origin:** Fisher (1911) *The Purchasing Power of Money*; Cambridge cash-balance approach (Marshall, Pigou, Robertson).

**Interpretation:** If V and Y are stable, changes in M cause proportional changes in P — money is neutral in long run. Inflation is a monetary phenomenon.

**Applications:** Inflation analysis, monetary policy, hyperinflation analysis, currency crises.

**Limitations:** V not stable in short run (endogenous to interest rates); Y not exogenous (Keynesian critique); assumes no financial innovation; ignores asset prices.

**Extensions:** Monetarist model (Friedman); New Keynesian (money demand microfounded); fiscal theory of price level (Sargent–Wallace); money demand with interest-rate elasticity.

**Numerical example:** M = $1,000B, V = 5, Y = $20,000B (real). PY = MV = $5,000B ⇒ P = 5000/20000 = 0.25 (price index). If M doubles to $2,000B with V, Y constant: P = 10000/20000 = 0.5 — prices double (100% inflation). If V rises to 6 (financial innovation): P = 12000/20000 = 0.6 — inflation even higher. If Y grows to $22,000B: P = 12000/22000 = 0.545 — growth absorbs some inflation.

---

## 9. Fisher Equation

**Formula:** i = r + π^e (nominal interest rate = real interest rate + expected inflation); or r = i − π^e (ex-ante real rate).

**Variables:** i = nominal interest rate; r = real interest rate; π^e = expected inflation rate.

**Units:** All rates in percent or decimal (per year).

**Assumptions:** Fisher effect holds — nominal rates adjust one-for-one with expected inflation; no risk premium (or premium constant); rational expectations or adaptive expectations.

**Origin:** Fisher (1930) *The Theory of Interest*; formalized by Tobin, Mundell.

**Interpretation:** Lenders require compensation for inflation — nominal rate = real rate + inflation premium. If central bank raises money growth, expected inflation rises, nominal rates rise, real rates unchanged (neutrality of money).

**Applications:** Monetary policy, inflation indexing, bond pricing, interest-rate forecasting.

**Limitations:** Fisher effect may not hold in short run (sticky prices, liquidity effects); risk premium varies; expected inflation hard to measure.

**Extensions:** Liquidity effect (short-run nominal rates fall with money growth); term structure (expectations hypothesis); risk premium (credit risk, term premium).

**Numerical example:** i = 5%, π^e = 2% ⇒ r = 3% (ex-ante real rate). If actual inflation π = 3%: ex-post real rate = i − π = 2% — lower than expected. If inflation surprise is +1%: real rate falls to 2% — unexpected inflation benefits borrowers, hurts lenders. Fisher effect: if π^e rises to 4%, i should rise to 7% (5 + 2) to keep r = 3% constant.

---

## 10. Keynesian Multiplier

**Formula:** k = 1/(1 − MPC) = 1/(1 − c) where MPC = marginal propensity to consume, c = MPC.

**Variables:** k = multiplier; MPC = marginal propensity to consume (ΔC/ΔY); c = MPC.

**Units:** k dimensionless; MPC dimensionless.

**Assumptions:** Closed economy (basic); no crowding out; no induced investment; linear consumption function; exogenous investment and government spending.

**Origin:** Kahn (1931) introduced multiplier; Keynes (1936) *General Theory* popularized.

**Interpretation:** A $1 increase in autonomous spending (G, I, or NX) increases income by k dollars. Higher MPC ⇒ larger multiplier. With MPC = 0.8, multiplier = 5 — $100 government spending increase ⇒ $500 income increase.

**Applications:** Fiscal policy, stimulus packages, recession response, multiplier debates.

**Limitations:** Closed economy — open economy multiplier smaller (import leakage); crowding out in long run; Ricardian equivalence may offset; nonlinearities at high income.

**Extensions:** Open-economy multiplier (includes MPM); balanced-budget multiplier (= 1); Haavelmo theorem; modern DSGE multipliers (state-dependent).

**Numerical example:** MPC = 0.8, MPM = 0.2 (marginal propensity to import). Closed-economy multiplier = 1/(1−0.8) = 5. Open-economy multiplier = 1/(1 − MPC + MPM) = 1/(1 − 0.8 + 0.2) = 1/0.4 = 2.5. Government spending increase of $100B: closed economy ⇒ ΔY = $500B; open economy ⇒ ΔY = $250B. Crowding out: if interest rates rise, investment falls — multiplier smaller.

---

## 11. Okun's Law

**Formula:** (u − u*) = −γ(y − y*)/y* or Δu = −γ·Δy/y* (Okun's law).

**Variables:** u = unemployment rate; u* = natural rate; y = actual output; y* = potential output; γ ≈ 2 (empirical estimate for US).

**Units:** Rates in percent; output in currency or index; γ dimensionless.

**Assumptions:** Short-run relationship between output and unemployment; sticky wages/prices; no structural breaks.

**Origin:** Okun (1962) empirical regularity; formalized by McCallum (1983), Gordon (1983).

**Interpretation:** When output grows 1% above potential, unemployment falls by ~0.5% (γ ≈ 2 ⇒ 1% output gap ⇒ 0.5% unemployment change). Not a structural law — empirical regularity that varies across countries and time.

**Applications:** Output-gap estimation, unemployment forecasting, business-cycle analysis, potential output estimation.

**Limitations:** Relationship has weakened in recent decades (jobless recoveries); varies across countries; γ not stable over time; causality direction debated.

**Extensions:** Time-varying Okun coefficient; nonlinear Okun's law; hysteresis (unemployment depends on history); sectoral Okun's law.

**Numerical example:** u* = 5%, y* = $20,000B, γ = 2. If y = $20,400B (2% above potential): u − u* = −2·(0.02) = −0.04 ⇒ u = 4.6%. If y = $19,600B (2% below): u = 5.4%. If growth is 2.5% and potential growth is 2%: output gap grows 0.5% per year ⇒ unemployment falls 0.25% per year (until u* reached). In US 2009–2019, Okun coefficient estimated ~0.3–0.5 (weaker than historical 2).

---

*End of macro models. See also: `micro_foundations.md`, `trade_finance.md`, `econometrics_methods.md`, `quantitative_applied.md`.*
