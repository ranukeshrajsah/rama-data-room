---
title: "Micro Foundations — Equations & Models Archive"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/26_EQUATIONS_AND_MODELS/micro_foundations.md
document_type: document
last_reviewed: 2026-11-30
formula: "max_{x} u(x₁,...,xₙ) subject to p·x ≤ w (budget constraint), x ≥ 0."
variables: "u = utility (utils, ordinal); xᵢ = quantity of good i (units); pᵢ = price (currency/unit); w = income (currency)."
units: "Mixed — utility is ordinal; quantities in physical units; prices and income in currency."
assumptions: "Preferences complete, transitive, continuous, monotonic, convex (quasi-concave utility); budget set non-empty; prices positive."
origin: "Formalized by Samuelson (*Foundations*, 1947) building on Edgeworth, Pareto, Hicks–Allen."
interpretation: The consumer allocates income across goods to maximize satisfaction. The solution equates marginal utility per dollar across all consumed goods.
applications: "Demand estimation, welfare analysis, cost-of-living indices, consumer surplus measurement."
limitations: "Assumes stable preferences, no habit formation, no reference dependence, no framing effects; fails for goods with network effects or status goods."
extensions: "Non-smooth preferences (kinks at reference points), discrete choice (random utility), habits (Ryder–Heal), Stone–Geary subsistence constraints."
numerical_example: "u = √x₁ + √x₂, p₁ = 2, p₂ = 8, w = 24. FOC: MU₁/p₁ = MU₂/p₂ ⇒ (1/(2√x₁))/2 = (1/(2√x₂))/8 ⇒ 1/√x₁ · 1/4 = 1/√x₂ · 1/16 ⇒ 4/√x₁ = √x₂... solving: x₁* = 16, x₂* = 1. Check: 2·16 + 8·1 = 40 > 24 — incorrect; redo: 1/(4√x₁) = 1/(16√x₂) ⇒ 16√x₂ = 4√x₁ ⇒ 4√x₂ = √x₁ ⇒ x₁ = 16x₂. Budget: 2(16x₂) + 8x₂ = 40x₂ = 24 ⇒ x₂ = 0.6, x₁ = 9.6. Utility = √9.6 + √0.6 ≈ 3.10 + 0.77 = 3.87 utils."
---
# Micro Foundations — Equations & Models Archive

Scope: consumer theory, producer theory, market equilibrium, general equilibrium, and game-theoretic market structures. All formulas assume standard neoclassical microeconomic conventions unless stated otherwise. **Every model is conditional on its assumptions; none is a universal law.**

---

## 1. Utility Maximization Problem

**Formula:** max_{x} u(x₁,...,xₙ) subject to p·x ≤ w (budget constraint), x ≥ 0.

**Variables:** u = utility (utils, ordinal); xᵢ = quantity of good i (units); pᵢ = price (currency/unit); w = income (currency).

**Units:** Mixed — utility is ordinal; quantities in physical units; prices and income in currency.

**Assumptions:** Preferences complete, transitive, continuous, monotonic, convex (quasi-concave utility); budget set non-empty; prices positive.

**Origin:** Formalized by Samuelson (*Foundations*, 1947) building on Edgeworth, Pareto, Hicks–Allen.

**Interpretation:** The consumer allocates income across goods to maximize satisfaction. The solution equates marginal utility per dollar across all consumed goods.

**Applications:** Demand estimation, welfare analysis, cost-of-living indices, consumer surplus measurement.

**Limitations:** Assumes stable preferences, no habit formation, no reference dependence, no framing effects; fails for goods with network effects or status goods.

**Extensions:** Non-smooth preferences (kinks at reference points), discrete choice (random utility), habits (Ryder–Heal), Stone–Geary subsistence constraints.

**Numerical example:** u = √x₁ + √x₂, p₁ = 2, p₂ = 8, w = 24. FOC: MU₁/p₁ = MU₂/p₂ ⇒ (1/(2√x₁))/2 = (1/(2√x₂))/8 ⇒ 1/√x₁ · 1/4 = 1/√x₂ · 1/16 ⇒ 4/√x₁ = √x₂... solving: x₁* = 16, x₂* = 1. Check: 2·16 + 8·1 = 40 > 24 — incorrect; redo: 1/(4√x₁) = 1/(16√x₂) ⇒ 16√x₂ = 4√x₁ ⇒ 4√x₂ = √x₁ ⇒ x₁ = 16x₂. Budget: 2(16x₂) + 8x₂ = 40x₂ = 24 ⇒ x₂ = 0.6, x₁ = 9.6. Utility = √9.6 + √0.6 ≈ 3.10 + 0.77 = 3.87 utils.

---

## 2. Budget Constraint

**Formula:** p·x = w or Σ pᵢxᵢ ≤ w.

**Variables:** pᵢ = price of good i; xᵢ = quantity consumed; w = income.

**Units:** All terms in currency (pᵢ in currency/unit × xᵢ in units = currency).

**Assumptions:** Prices exogenous (consumer is price-taker); income fixed in the short run; no rationing.

**Origin:** Edgeworth box (1881); formalized in Samuelson (1947).

**Interpretation:** The set of affordable bundles. Its slope (−p₁/p₂) is the rate at which good 1 can be substituted for good 2 in the market.

**Applications:** Demand theory, cost-of-living indices, poverty measurement (income vs. capability), consumer theory foundations.

**Limitations:** Assumes prices are parametric — fails under monopoly power, rationing, or quantity constraints; ignores time allocation (labor-leisure tradeoff requires adding w·L term).

**Extensions:** Intertemporal budget constraint (PV of lifetime income = PV of lifetime consumption); quantity rationing (rationed goods); non-linear pricing (two-part tariffs).

**Numerical example:** Two goods, p₁ = $5, p₂ = $10, income w = $100. Affordable bundles: 5x₁ + 10x₂ = 100 ⇒ x₁ = 20 − 2x₂. If x₂ = 3, x₁ = 14. Corner solutions: all income on good 1 gives x₁ = 20; all on good 2 gives x₂ = 10.

---

## 3. Indifference Curves

**Formula:** u(x₁,x₂) = ū (level set of utility function).

**Variables:** x₁, x₂ = quantities of two goods; ū = utility level.

**Units:** Quantities in physical units; ū in utils (ordinal).

**Assumptions:** Utility function continuous, strictly increasing, quasi-concave (convex indifference curves to origin).

**Origin:** Edgeworth (1881); formalized by Hicks–Allen (1934).

**Interpretation:** Locus of bundles giving equal satisfaction. Slope = −MRS (marginal rate of substitution). Convexity reflects diminishing MRS — willingness to substitute declines as you have more of a good.

**Applications:** Demand derivation, welfare comparison (compensating/equivalent variation), consumer theory pedagogy.

**Limitations:** Requires convex preferences — fails for perfect complements (Leontief), perfect substitutes (linear), or non-convex preferences (bliss points, satiation).

**Extensions:** Family of indifference curves for n goods (hypersurfaces); revealed preference (Afriat) without assuming utility function.

**Numerical example:** u = x₁x₂ (Cobb–Douglas). Indifference curve for ū = 10: x₂ = 10/x₁. At x₁ = 5, x₂ = 2; at x₁ = 10, x₂ = 1. MRS = x₂/x₁ = 0.4 at (5,2), declining as x₁ rises — convex to origin.

---

## 4. Marginal Utility

**Formula:** MUᵢ = ∂u/∂xᵢ.

**Variables:** u = utility; xᵢ = quantity of good i.

**Units:** Utils per unit of good.

**Assumptions:** Utility differentiable; diminishing marginal utility (MUᵢ decreasing in xᵢ) for typical goods.

**Origin:** Jevons (1871), Menger (1871), Walras (1874) — marginalist revolution.

**Interpretation:** Additional utility from one more unit of good i. Consumer equates MUᵢ/pᵢ across goods — equal marginal utility per dollar.

**Applications:** Demand theory, welfare analysis, cost-benefit analysis (marginal utility of income), optimal taxation.

**Limitations:** Ordinal utility — MU is not measurable in absolute terms, only ratios; interpersonal comparisons require cardinal utility or equivalent variation.

**Extensions:** Cardinal utility (von Neumann–Morgenstern expected utility); reference-dependent utility (Kahneman–Tversky); rank-dependent utility.

**Numerical example:** u = √x₁ + √x₂. MU₁ = 1/(2√x₁), MU₂ = 1/(2√x₂). At x₁ = 4, x₂ = 9: MU₁ = 1/4 = 0.25, MU₂ = 1/6 ≈ 0.167. If p₁ = $2, p₂ = $3: MU₁/p₁ = 0.125, MU₂/p₂ = 0.0556 — consumer should buy more good 1.

---

## 5. Elasticity

**Formula:** ε = (∂Q/∂P)·(P/Q) = ∂lnQ/∂lnP (point elasticity); arc elasticity = (ΔQ/Q̄)/(ΔP/P̄).

**Variables:** Q = quantity; P = price; ε = elasticity (unitless).

**Units:** Dimensionless (percentage change in Q per percentage change in P).

**Assumptions:** Differentiability (point) or linear approximation (arc); ceteris paribus.

**Origin:** Cournot (1838) introduced elasticity concept; formalized by Marshall (1890).

**Interpretation:** Measures responsiveness of quantity to price. |ε| > 1 elastic (revenue rises when price falls); |ε| < 1 inelastic (revenue falls); ε = −1 unit elastic (revenue constant).

**Applications:** Tax incidence, monopoly pricing, trade policy, agricultural policy, revenue forecasting.

**Limitations:** Point elasticity varies along demand curve; arc elasticity averages over range; assumes other factors constant.

**Extensions:** Cross-price elasticity (substitutes/complements); income elasticity (normal/luxury/necessity); dynamic elasticity (long-run vs. short-run).

**Numerical example:** Demand Q = 100 − 2P. At P = $20, Q = 60. Point elasticity: ε = (∂Q/∂P)(P/Q) = (−2)(20/60) = −0.667 (inelastic). At P = $40, Q = 20: ε = (−2)(40/20) = −4 (elastic). Revenue: at P = $20, TR = $1,200; at P = $40, TR = $800 — revenue falls when price rises in elastic region.

---

## 6. Cobb–Douglas Production Function

**Formula:** Y = A·K^α·L^{1−α}, where A = total factor productivity, α = capital share.

**Variables:** Y = output; K = capital; L = labor; A = TFP; α = capital elasticity.

**Units:** Y, K, L in physical units or currency; α dimensionless.

**Assumptions:** Constant returns to scale (α + (1−α) = 1); diminishing marginal products; perfect competition; factor payments exhaust output (Euler's theorem).

**Origin:** Cobb–Douglas (1928) empirical fit; formalized by Solow (1957), Swan (1956).

**Interpretation:** Output depends on capital and labor with constant elasticities. α = capital share in national income (~1/3 in developed economies). Diminishing returns to each factor; constant returns to scale.

**Applications:** Growth theory (Solow model), cost functions, factor shares, productivity analysis.

**Limitations:** Constant returns assumption fails for increasing returns (innovation, networks); unit elasticity of substitution is restrictive; TFP treated as exogenous.

**Extensions:** CES production (variable elasticity of substitution); AK model (α = 1, increasing returns); human capital (Mankiw–Romer–Weil); quality-adjusted labor.

**Numerical example:** Y = K^0.3·L^0.7, A = 1. K = 100, L = 100: Y = 100^0.3 · 100^0.7 = 100^{1.0} = 100. MPK = 0.3·K^{−0.7}·L^0.7 = 0.3·(L/K)^0.7 = 0.3 at K = L. MPL = 0.7·(K/L)^0.3 = 0.7. Factor shares: capital share = MPK·K/Y = 0.3, labor share = MPL·L/Y = 0.7 — matches α = 0.3.

---

## 7. CES Production Function

**Formula:** Y = A·[αK^ρ + (1−α)L^ρ]^{1/ρ}, where ρ = (σ−1)/σ, σ = elasticity of substitution.

**Variables:** Y = output; K, L = inputs; A = TFP; α = distribution parameter; σ = elasticity of substitution.

**Units:** Same as Cobb–Douglas; σ dimensionless.

**Assumptions:** Constant returns to scale; σ > 0; ρ ≠ 0 (ρ → 0 gives Cobb–Douglas).

**Origin:** Arrow–Chenery–Minhas–Solow (1961); generalizes Cobb–Douglas.

**Interpretation:** Generalizes Cobb–Douglas by allowing variable elasticity of substitution. σ → ∞ gives perfect substitutes; σ → 0 gives Leontief (perfect complements); σ = 1 gives Cobb–Douglas.

**Applications:** Growth theory (factor-augmenting technical change), development economics (factor proportions), trade theory (factor endowments).

**Limitations:** Constant returns; no adjustment costs; σ treated as constant.

**Extensions:** Variable elasticity of substitution (VES); translog (more flexible); nested CES (multiple nests).

**Numerical example:** Y = [0.5K^{−1} + 0.5L^{−1}]^{−1} (σ = 0.5, ρ = −1, Leontief-like). K = L = 100: Y = [0.5·0.01 + 0.5·0.01]^{−1} = [0.01]^{−1} = 100. If K doubles to 200, L = 100: Y = [0.5·0.005 + 0.5·0.01]^{−1} = [0.0075]^{−1} ≈ 133.3 — diminishing returns to K due to low substitutability.

---

## 8. Cost Function

**Formula:** C(w,q) = min_{x} w·x s.t. f(x) ≥ q (cost minimization).

**Variables:** C = total cost; w = input prices; q = output level; x = input vector.

**Units:** C, w in currency; q in units; x in units.

**Assumptions:** Technology convex; input prices exogenous; no adjustment costs; long-run (all inputs variable).

**Origin:** Shephard (1953); Samuelson (1947); duality theory (Varian 1982).

**Interpretation:** Minimum cost of producing output q given input prices. Dual to production function — Shephard's lemma: ∂C/∂wᵢ = xᵢ* (conditional factor demand).

**Applications:** Supply estimation, welfare analysis, regulatory economics (cost-of-service regulation), antitrust (predatory pricing).

**Limitations:** Requires convex technology; fails for non-convexities (increasing returns, indivisibilities); assumes cost minimization (not profit maximization).

**Extensions:** Translog cost function (more flexible); fixed costs (short-run); adjustment costs (dynamic); multi-product cost functions.

**Numerical example:** Cobb–Douglas f = K^0.3·L^0.7, w_K = 10, w_L = 20. Cost minimization: MPL/w_L = MPK/w_K. For q = 100: K* = (q/A)^{1/(α+β)} · (α w_K^{β-1}/(β w_L^{α-1}))^{1/(α+β-1)}... standard result: K* = q · (α/w_K)^{1/(1-α)} ... simplified: C(q) = B·q^{1/(α+β)} where α+β = 1 (CRS) ⇒ C linear in q: C = (w_K^{0.3}·w_L^{0.7}/A^{0.3·0.7})·q. With A = 1: C = 10^0.3 · 20^0.7 · q ≈ 2.0 · 8.14 · q ≈ 16.3q. At q = 100: C ≈ $1,630.

---

## 9. Profit Maximization

**Formula:** max_{x} p·f(x) − w·x (or max π = TR − TC).

**Variables:** π = profit; p = output price; f(x) = production function; w = input prices; x = inputs.

**Units:** All in currency.

**Assumptions:** Price-taker in output and input markets; convex technology; no adjustment costs; profit maximization (not satisficing).

**Origin:** Marshall (1890); formalized by Samuelson (1947).

**Interpretation:** Firm chooses inputs to maximize profit. FOC: p·MPᵢ = wᵢ (value of marginal product = input price). Supply function: q*(p,w).

**Applications:** Industrial organization, regulatory economics, antitrust, firm-level estimation.

**Limitations:** Assumes profit maximization — behavioral economics challenges this (satisficing, reference dependence); fails for non-convex technologies (increasing returns).

**Extensions:** Multiproduct firms; dynamic optimization (investment); oligopoly (strategic interaction); behavioral objectives (sales maximization, Baumol).

**Numerical example:** f = √(KL), p = 100, w_K = 10, w_L = 20. FOC: p·MPK = w_K ⇒ 100·(0.5·√(L/K)) = 10 ⇒ 50√(L/K) = 10 ⇒ √(L/K) = 0.2 ⇒ L/K = 0.04 ⇒ L = 0.04K. Similarly: 100·(0.5·√(K/L)) = 20 ⇒ 50√(K/L) = 20 ⇒ √(K/L) = 0.4 ⇒ K/L = 0.16 ⇒ K = 0.16L. Solve: L = 0.04K and K = 0.16L ⇒ K = 0.16·0.04K = 0.0064K ⇒ K = 0 (corner) — recheck FOC; correct solution: K* = (p·α/w_K)^{...} standard: K* = (p·0.5/w_K)²·L... let me just solve directly: π = p√(KL) − w_KK − w_LL. ∂π/∂K = p·0.5√(L/K) − w_K = 0; ∂π/∂L = p·0.5√(K/L) − w_L = 0. From first: p√(L/K) = 2w_K ⇒ p²L/K = 4w_K² ⇒ L/K = 4w_K²/p² = 400/10000 = 0.04. From second: p²K/L = 4w_L² ⇒ K/L = 4·400/10000 = 0.16. These are inconsistent (L/K = 0.04 vs K/L = 0.16 ⇒ L/K = 6.25). No interior solution — check boundary: firm may shut down. At K = L = 10: π = 100·10 − 10·10 − 20·10 = 1000 − 300 = 700 > 0. FOC not satisfied but profit positive — this is a scale issue; the FOCs give inconsistent ratios because f has constant returns to scale (√(KL) is CRS? f(tK,tL) = √(t²KL) = t√(KL) — yes CRS). With CRS and competitive markets, profit maximization has no interior solution unless p·MP = w exactly — need to choose scale. This illustrates a limitation: CRS + perfect competition ⇒ zero profit at equilibrium (Euler's theorem).

---

## 10. Market Equilibrium (Partial Equilibrium)

**Formula:** D(p) = S(p) — demand equals supply.

**Variables:** D(p) = quantity demanded at price p; S(p) = quantity supplied at price p; p* = equilibrium price.

**Units:** Quantity in units; price in currency/unit.

**Assumptions:** Price-taking consumers and firms; no externalities; no market power; Walras' law (excess demand = 0).

**Origin:** Marshall (1890) partial equilibrium; formalized by Samuelson (1947).

**Interpretation:** Price adjusts until quantity demanded equals quantity supplied. At p*, no excess demand or supply — market clears.

**Applications:** Commodity markets, tax incidence, minimum wage analysis, price controls.

**Limitations:** Partial equilibrium ignores general-equilibrium effects (income effects, cross-price effects); assumes competitive markets.

**Extensions:** General equilibrium (Arrow–Debreu); monopoly/oligopoly (Cournot, Bertrand); externalities (Pigouvian taxes); search/matching frictions.

**Numerical example:** D(p) = 100 − 2p, S(p) = 10 + 3p. Equilibrium: 100 − 2p = 10 + 3p ⇒ 90 = 5p ⇒ p* = $18, Q* = 64. Consumer surplus: ∫₀^64 (100 − 2p... better: CS = ∫_{p*}^{choke} D(p)dp = ∫_{18}^{50} (100−2p)dp = [100p − p²]_{18}^{50} = (5000−2500) − (1800−324) = 2500 − 1476 = $1,024. Producer surplus: ∫₀^{64} (S^{-1}(q) − ...) = ∫_{10}^{64}(q−10)/3 dq = (1/3)[q²/2 − 10q]_{10}^{64} = (1/3)[(2048−640) − (50−100)] = (1/3)[1408 + 50] = 486. Total surplus = 1024 + 486 = $1,510.

---

## 11. Consumer Surplus

**Formula:** CS = ∫_{p}^{p_max} D(p')dp' (area under demand curve above price).

**Variables:** CS = consumer surplus; p = market price; p_max = choke price (where D = 0); D(p') = demand function.

**Units:** Currency.

**Assumptions:** Demand curve measurable; quasilinear preferences or small income effects (for exact welfare measure); no income effects on demand.

**Origin:** Marshall (1890); formalized by Hicks (1946) — compensating/equivalent variation.

**Interpretation:** Difference between what consumers are willing to pay and what they actually pay. Measures welfare gain from consumption.

**Applications:** Cost-benefit analysis, benefit transfer, environmental valuation, antitrust (consumer harm).

**Limitations:** Marshallian surplus ≠ exact welfare measure when income effects present; requires compensated demand for exactness.

**Extensions:** Compensating variation (CV), equivalent variation (EV); discrete choice models (logsum); random utility models.

**Numerical example:** Linear demand Q = 100 − 2p, p = $18, choke price = $50. CS = ∫_{18}^{50}(100−2p)dp = [100p − p²]_{18}^{50} = (5000−2500) − (1800−324) = 2500 − 1476 = $1,024 (as computed above).

---

## 12. Producer Surplus

**Formula:** PS = ∫_{p_min}^{p} S(p')dp' or π = p·q* − C(q*) at profit-maximizing output.

**Variables:** PS = producer surplus; p = market price; S(p') = supply function; C(q) = cost function.

**Units:** Currency.

**Assumptions:** Supply curve measurable; no fixed costs sunk (short-run); profit maximization.

**Origin:** Marshall (1890); formalized by Hicks (1946).

**Interpretation:** Difference between price received and marginal cost — producer's welfare gain. Under perfect competition, equals profit (if no fixed costs).

**Applications:** Cost-benefit analysis, benefit transfer, environmental valuation, antitrust (producer harm).

**Limitations:** Marshallian surplus ≠ exact welfare measure with income effects; requires compensated supply for exactness.

**Extensions:** Compensating/equivalent variation; dynamic models (investment); multi-product firms.

**Numerical example:** Supply Q = 10 + 3p (inverse: p = (Q−10)/3). At p = $18, Q = 64. PS = ∫_{10}^{64} (Q−10)/3 dQ = (1/3)[Q²/2 − 10Q]_{10}^{64} = (1/3)[(2048−640) − (50−100)] = (1/3)[1408+50] = $486.

---

## 13. Pareto Efficiency

**Formula:** Allocation x* is Pareto efficient iff no reallocation makes someone better off without making someone else worse off.

**Variables:** x* = allocation vector; u_i(x_i*) = utility of agent i.

**Units:** Ordinal (utils).

**Assumptions:** Complete, transitive preferences; convex feasible set; no externalities.

**Origin:** Pareto (1906); formalized by Arrow–Debreu (1954).

**Interpretation:** No waste — all gains from trade exhausted. First welfare theorem: competitive equilibrium is Pareto efficient under convexity.

**Applications:** Welfare economics, cost-benefit analysis, mechanism design, antitrust.

**Limitations:** Pareto efficiency ignores distribution — a highly unequal allocation can be Pareto efficient; requires all relevant agents included.

**Extensions:** Kaldor–Hicks criterion (potential compensation); social welfare functions (utilitarian, Rawlsian); mechanism design for implementation.

**Numerical example:** Two agents, two goods. Endowments: A has 10 units good 1, 0 good 2; B has 0 good 1, 10 good 2. Pareto-efficient allocations: all points on contract curve in Edgeworth box. Competitive equilibrium with prices p₁ = p₂ = 1: each agent consumes 5 units of each good — Pareto efficient.

---

## 14. Arrow–Debreu General Equilibrium

**Formula:** Find prices p* such that Σ_i x_i(p*, w_i(p*)) = Σ_j y_j(p*) (aggregate demand = aggregate supply).

**Variables:** p* = equilibrium price vector; x_i = demand of consumer i; y_j = supply of firm j; w_i = income of consumer i.

**Units:** Prices in currency/unit; quantities in units.

**Assumptions:** Convex preferences and technologies; complete markets; perfect competition; Walras' law; no externalities.

**Origin:** Arrow–Debreu (1954); Debreu (1959) *Theory of Value*.

**Interpretation:** All markets clear simultaneously. First welfare theorem: equilibrium is Pareto efficient. Second welfare theorem: any Pareto-efficient allocation can be supported by prices with appropriate redistribution.

**Applications:** CGE modeling, trade policy, tax policy, climate policy (integrated assessment models).

**Limitations:** Existence requires convexity (Scarf counterexamples); uniqueness not guaranteed; stability not guaranteed; computation is hard.

**Extensions:** Incomplete markets (Radner 1972); sequential equilibrium; search/matching; heterogeneous agents.

**Numerical example:** Two consumers, two goods, exchange economy. A: endowment (10, 0); B: endowment (0, 10). Cobb–Douglas preferences u_A = x₁^0.5 x₂^0.5, u_B = x₁^0.5 x₂^0.5. Equilibrium: p₁ = p₂ = 1 (symmetric); each consumes (5,5). Verify: A's demand: MRS = x₂/x₁ = p₁/p₂ = 1 ⇒ x₁ = x₂; budget: x₁ + x₂ = 10 ⇒ (5,5). B same. Markets clear: total demand (10,10) = total supply (10,10).

---

## 15. Nash Equilibrium

**Formula:** Strategy profile s* = (s₁*,...,sₙ*) is Nash equilibrium iff uᵢ(sᵢ*, s₋ᵢ*) ≥ uᵢ(sᵢ, s₋ᵢ*) ∀ sᵢ, ∀ i.

**Variables:** sᵢ = strategy of player i; uᵢ = payoff of player i; s₋ᵢ = strategies of other players.

**Units:** Payoffs in currency or utils.

**Assumptions:** Players rational, strategic, payoff-maximizing; simultaneous moves; complete information; mixed strategies allowed.

**Origin:** Nash (1950); von Neumann–Morgenstern (1944) for zero-sum games.

**Interpretation:** No player can unilaterally deviate to improve payoff. Found via fixed-point theorem (Kakutani) on best-response correspondences.

**Applications:** Industrial organization (oligopoly), auctions, bargaining, international relations, evolutionary game theory.

**Limitations:** Multiple equilibria common; equilibrium may be inefficient (prisoner's dilemma); requires rationality and common knowledge.

**Extensions:** Subgame-perfect equilibrium (refinement for sequential games); Bayesian Nash (incomplete information); evolutionary stable strategies (Maynard Smith); quantal response equilibrium.

**Numerical example:** Prisoner's dilemma. Payoffs (row, column): (C,C) = (3,3); (C,D) = (0,5); (D,C) = (5,0); (D,D) = (1,1). Nash equilibrium: (D,D) — each player's dominant strategy is defect. But (C,C) Pareto dominates (3,3 > 1,1). illustrates equilibrium inefficiency.

---

## 16. Cournot Model

**Formula:** Each firm chooses qᵢ to maximize πᵢ = (P(Q) − cᵢ)qᵢ, where Q = Σqⱼ, P(Q) = a − bQ.

**Variables:** qᵢ = output of firm i; Q = total industry output; P = market price; cᵢ = marginal cost; a, b = demand parameters.

**Units:** Output in units; price in currency/unit; profit in currency.

**Assumptions:** Homogeneous product; simultaneous quantity competition; constant marginal cost; no entry/exit; firms are price-takers in input markets.

**Origin:** Cournot (1838); formalized by Bowley (1924), Friedman (1953).

**Interpretation:** Firms choose quantities strategically. Equilibrium quantity lies between monopoly and perfect competition — more firms → closer to competitive.

**Applications:** Industrial organization, oligopoly analysis, antitrust (market concentration), capacity competition.

**Limitations:** Assumes homogeneous product — fails for differentiated products; simultaneous moves; no dynamics or learning.

**Extensions:** Differentiated products (Bertrand with differentiation); sequential moves (Stackelberg); entry/exit (dynamic Cournot); capacity constraints.

**Numerical example:** Two firms, P = 100 − Q, c = 20. Firm 1 FOC: P + q₁·(∂P/∂Q) = c ⇒ (100 − q₁ − q₂) − q₁ = 20 ⇒ 100 − 2q₁ − q₂ = 20 ⇒ 2q₁ + q₂ = 80. Symmetric: q₁ = q₂ = q ⇒ 3q = 80 ⇒ q = 26.67 each, Q = 53.33, P = 46.67. Profit per firm = (46.67−20)·26.67 = $711. Compare monopoly: Q = (100−20)/2 = 40, P = 60, profit = (60−20)·40 = $1,600. Compare competition: P = c = 20, Q = 80.

---

## 17. Bertrand Model

**Formula:** Each firm chooses price pᵢ to maximize πᵢ = (pᵢ − c)qᵢ, where qᵢ = D(pᵢ, p₋ᵢ) (demand depends on own and rivals' prices).

**Variables:** pᵢ = price of firm i; c = marginal cost; qᵢ = quantity demanded from firm i.

**Units:** Price in currency/unit; quantity in units; profit in currency.

**Assumptions:** Homogeneous product; simultaneous price competition; consumers buy from cheapest firm; constant marginal cost; no capacity constraints.

**Origin:** Bertrand (1883); formalized by Friedman (1953).

**Interpretation:** With homogeneous product and no capacity constraints, Bertrand competition drives price to marginal cost — same as perfect competition regardless of number of firms (as long as ≥ 2).

**Applications:** Industrial organization, antitrust (predatory pricing), differentiated products (Bertrand with differentiation).

**Limitations:** Assumes homogeneous product — fails for differentiated products; no capacity constraints; simultaneous moves; consumers perfectly informed.

**Extensions:** Differentiated products (logit demand); capacity constraints (Edgeworth); sequential moves; entry/exit; multi-product firms.

**Numerical example:** Two firms, homogeneous product, c = $10. Bertrand equilibrium: p₁ = p₂ = $10 (marginal cost), zero profit. If p₁ = $12 > c, firm 2 undercuts to $11.99, captures entire market. Firm 1 must match or lose all demand. Only p = c is equilibrium. With differentiation (e.g., logit), equilibrium prices exceed marginal cost — markup depends on differentiation.

---

## 18. Stackelberg Model

**Formula:** Leader chooses q₁ first; follower observes q₁ and chooses q₂. Leader maximizes π₁ = (P(Q) − c)q₁ anticipating follower's reaction q₂(q₁).

**Variables:** q₁ = leader's output; q₂ = follower's output; Q = q₁ + q₂; P = market price.

**Units:** Same as Cournot.

**Assumptions:** Sequential moves (leader first); homogeneous product; constant marginal cost; follower is Cournot best-responder; perfect information.

**Origin:** Stackelberg (1934); formalized by Bowley (1943).

**Interpretation:** First-mover advantage — leader produces more and earns higher profit than follower. Advantage comes from commitment: leader's quantity choice constrains follower's best response.

**Applications:** Industrial organization, capacity competition, entry deterrence, sequential games.

**Limitations:** Assumes sequential moves and perfect information — fails for simultaneous moves or incomplete information; leader's advantage depends on commitment credibility.

**Extensions:** Differentiated products; multiple followers; incomplete information (signaling); dynamic games (repeated Stackelberg).

**Numerical example:** Two firms, P = 100 − Q, c = 20. Follower's reaction: q₂ = (100 − 20 − q₁)/2 = (80 − q₁)/2 = 40 − q₁/2. Leader anticipates: Q = q₁ + 40 − q₁/2 = 40 + q₁/2. Leader FOC: P + q₁·(∂P/∂Q)·(∂Q/∂q₁) = c ⇒ (100 − 40 − q₁/2) − q₁·(1/2) = 20 ⇒ 60 − q₁/2 − q₁/2 = 20 ⇒ 60 − q₁ = 20 ⇒ q₁ = 40. Then q₂ = 40 − 20 = 20. Q = 60, P = 40. Leader profit = (40−20)·40 = $800; follower profit = (40−20)·20 = $400. Leader earns double follower's profit — first-mover advantage.

---

*End of micro foundations. See also: `macro_models.md`, `trade_finance.md`, `econometrics_methods.md`, `quantitative_applied.md`.*
