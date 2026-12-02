---
domain_id: 38
title: New Keynesian Economics
department: Advanced Macroeconomics
status: DRAFT COMPLETE
agent: economics-research-agent
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/05_ADVANCED_MACROECONOMICS/38_new-keynesian-economics.md
document_type: document
last_reviewed: 2026-11-24
---

# New Keynesian Economics

## 1. Definition, Scope, Boundaries
New Keynesian economics (NKE) is the microfounded, rational-expectations branch of Keynesian macroeconomics that emerged in the 1980s–90s. It retains Keynesian conclusions — nominal rigidities make monetary policy non-neutral in the short run, demand shocks matter — while adopting neoclassical methodology: optimizing agents, rational expectations, and equilibrium analysis. It is the dominant framework in modern central-bank DSGE models.

## 2. Historical Origins
NKE arose from the "new classical" critique of 1970s Keynesianism (Lucas critique, rational expectations). Early contributions: menu-cost models (Mankiw 1985), staggered price-setting (Taylor 1980), and Calvo pricing (1983). The synthesis came with Rotemberg–Woodford (1997) and Clarida–Galí–Gertler (1999, 2000), who built fully microfounded DSGE models with sticky prices and a Taylor rule. Smets–Wouters (2007) produced the benchmark estimated model. NKE absorbed later developments: sticky wages, financial frictions, and heterogeneous-agent extensions (HANK).

## 3. Core Concepts & Terminology
- **Calvo pricing**: firms can adjust prices only with probability (1−θ) each period — staggered price-setting.
- **Nominal rigidities**: sticky prices and wages prevent immediate adjustment.
- **New Keynesian Phillips curve (NKPC)**: π_t = β E_t π_{t+1} + κ x_t — inflation driven by expected inflation and real marginal cost/output gap.
- **Taylor rule**: i_t = ρ + φ_π π_t + φ_x x_t — systematic monetary policy response.
- **Rational expectations**: agents use all available information; expectations are model-consistent.
- **DSGE model**: dynamic stochastic general equilibrium — microfounded, intertemporal, stochastic.
- **Real marginal cost**: mc_t = (w_t/P_t)/MPL — drives inflation in NKPC.
- **Taylor principle**: φ_π > 1 — policy must raise rates more than inflation to ensure determinacy.
- **Price dispersion**: staggered adjustment creates inefficient price dispersion.
- **Forward guidance**: communicating future policy to shape expectations.

## 4. Philosophical/Methodological Foundations
NKE accepts the neoclassical methodological core — optimizing agents, rational expectations, equilibrium — but adds nominal rigidities that justify Keynesian conclusions. The Lucas critique (policy changes alter expectations and behavior) forced microfoundations. NKE's stance is pragmatic: whatever microfounded model best fits data while preserving Keynesian insights. Critics argue rational expectations and equilibrium assumptions are unrealistic; defenders cite empirical success.

## 5. Mathematical & Statistical Foundations
Core NKE equations (log-linearized):
Consumption Euler: x_t = E_t x_{t+1} − σ^{-1}(i_t − E_t π_{t+1} − r_t^n)
NKPC: π_t = β E_t π_{t+1} + κ x_t where κ = (1−θ)(1−βθ)/θ · (σ + φ)
Taylor rule: i_t = ρ + φ_π π_t + φ_x x_t + ε_t^i
Determinacy condition: φ_π > 1 (Taylor principle) or more precisely φ_π + (1−β)/κ·φ_x > 1.
Calvo pricing: probability θ of not adjusting; price index P_t = [(1−θ)P_{t−1}^{1−ε} + θ p_t^{1−ε}]^{1/(1−ε)}.
Steady state: π* = π_target (usually 0 or 2%), i* = r* + π*, x* = 0.

Expanded formal details:

**Consumption Euler equation.** Derived from household optimization: u'(c_t) = β E_t[(1+i_t)/(1+π_{t+1}) u'(c_{t+1})]. Log-linearizing with CRRA utility u(c) = c^{1−σ}/(1−σ) gives x_t = E_t x_{t+1} − σ^{-1}(i_t − E_t π_{t+1} − r_t^n). The output gap x_t responds to the real interest rate deviation from natural rate — higher real rate reduces demand.

**NKPC derivation.** With Calvo pricing, fraction θ of firms cannot adjust prices each period. Optimal reset price p* = (1/(1−θβ)) Σ_{k=0}^∞ (βθ)^k E_t mc_{t+k} where mc is real marginal cost. Log-linearizing: π_t = β E_t π_{t+1} + κ·mĉ_t. With mĉ_t ≈ (σ+φ)x_t (marginal cost proportional to output gap), π_t = β E_t π_{t+1} + κ x_t where κ = (1−θ)(1−βθ)/θ · (σ+φ). Higher θ (stickier prices) → lower κ → flatter Phillips curve.

**Determinacy.** Solving the system (IS, NKPC, Taylor rule) gives characteristic equation; roots inside unit circle iff φ_π > 1 (Taylor principle) or φ_π + (1−β)/κ·φ_x > 1. If φ_π < 1, sunspot equilibria possible — inflation indeterminate.

**Price dispersion.** Staggered adjustment creates dispersion in prices across firms — an inefficiency. Welfare cost depends on θ and shock volatility; Woodford's "timeless perspective" derives optimal policy minimizing this distortion.

## 6. Core Principles
1. Nominal rigidities make monetary policy non-neutral in the short run: policy affects real variables via expectations and real rates.
2. Inflation is forward-looking: current inflation depends on expected future inflation and real marginal cost.
3. Systematic policy rules stabilize: Taylor-type rules ensure determinacy and optimal stabilization.
4. Rational expectations discipline models: agents internalize policy rules — policy surprises matter, not systematic policy.
5. Microfoundations matter: aggregate behavior must derive from optimizing individual behavior.
6. Price dispersion is inefficient: staggered adjustment creates real resource costs.
7. In the long run, money is neutral: nominal rigidities are short-run phenomena.
8. Fiscal policy can matter via government spending shocks, but monetary policy dominates stabilization.

## 7. Foundational Theories
- **Calvo pricing / staggered prices**: nominal rigidity source.
- **New Keynesian Phillips curve**: inflation dynamics with forward-looking expectations.
- **Taylor rule / policy rule**: systematic monetary policy.
- **DSGE synthesis**: microfounded general equilibrium with nominal rigidities.
- **Real marginal cost channel**: inflation driven by firms' marginal cost, not just output gap.
- **Price dispersion / menu costs**: real costs of nominal rigidity.
- **Optimal monetary policy**: welfare-based policy design (Woodford's timeless perspective).
- **HANK extension**: heterogeneous agents amplify monetary non-neutrality.

## 8. Advanced/Contemporary Developments
- **Sticky wages**: Gali–Gertler–López-Salido (2007) added sticky wages to NKPC.
- **Financial frictions**: Bernanke–Gertler–Gilchrist financial accelerator in DSGE.
- **Heterogeneous-agent NKE** (HANK): Kaplan–Moll–Violante — incomplete markets amplify policy effects.
- **Forward guidance puzzles**: Delphic vs. Odyssean guidance; effectiveness debated.
- **Fiscal theory of price level** in NKE: Sargent–Wallace tradition.
- **Zero lower bound**: unconventional policy (QE, negative rates) in NKE.
- **Climate/NK integration**: environmental shocks in DSGE.
- **Behavioral NKE**: diagnostic expectations (Bordalo–Gennaioli–Shleifer) replacing rational expectations.

## 9. Models, Assumptions, Frameworks
Standard NKE DSGE: households (Euler equation, labor supply), firms (Calvo pricing, production), government (Taylor rule). Extensions: sticky wages, financial frictions, heterogeneous agents, government spending shocks. Assumptions: rational expectations, Calvo price-setting, competitive markets, representative agent (baseline) vs. heterogeneous (HANK), complete markets (baseline) vs. incomplete (HANK).

The canonical NKE DSGE has three blocks: (i) households — intertemporal optimization with consumption Euler equation and labor-leisure trade-off; (ii) firms — monopolistic competition with Calvo price-setting, production with labor; (iii) government/central bank — fiscal policy (spending, taxes) and monetary policy (Taylor rule). Log-linearized around steady state, the system yields determinate dynamics when Taylor principle holds.

## 10. Formal Derivations
NKPC derivation: with Calvo pricing, firms adjust with probability (1−θ); optimal reset price p* satisfies p* = [Σ_{k=0}^∞ β^k θ^k E_t mc_{t+k}]/[(1−θ)Σ β^k θ^k] = (1/(1−θβ))Σ (βθ)^k E_t mc_{t+k}; log-linearizing gives π_t = β E_t π_{t+1} + κ x_t where κ = (1−θ)(1−βθ)/θ · (σ+φ).
Euler equation: u'(c_t) = β E_t[(1+i_t)/(1+π_{t+1}) u'(c_{t+1})]; log-linearizing with CRRA gives x_t = E_t x_{t+1} − σ^{-1}(i_t − E_t π_{t+1} − r_t^n).
Determinacy: solve 2-equation system (IS, NKPC) with Taylor rule; characteristic equation roots inside unit circle iff φ_π > 1 (or modified condition).
Steady state: π* = 0 (or target), x* = 0, i* = r*; natural rate r* = ρ + θg.

## 11. Empirical Evidence
- Smets–Wouters (2007): benchmark estimated NKE model fits U.S. data reasonably; seven structural shocks explain most variation.
- Great Moderation: NKE models attribute volatility decline to better policy and luck; estimated Taylor-rule coefficients stable.
- NKPC fit: forward-looking NKPC fits inflation poorly in some periods ("forward guidance puzzle"); hybrid NKPC (adding lagged inflation) fits better empirically but less microfounded.
- HANK: matches monetary non-neutrality better than representative-agent NKE; hand-to-mouth share ~25–50% needed.
- Financial frictions: BGG model improves crisis-period fit; credit spreads endogenous.
- Determinacy: Taylor principle empirically supported — central banks raised rates more than inflation in 1979–82 and 2022–23.
- Shock decomposition: Smets–Wouters attributes output variance to technology (~40%), monetary policy, risk premium, wage markup, and government spending shocks — evidence that monetary shocks matter but aren't dominant.
- Price-setting microdata: Bils–Klenow and Nakamura–Steinsson find menu costs small but price adjustment infrequent — supports Calvo-style stickiness.
- Forward guidance puzzle: Odyssean guidance in NKE models produces implausibly large effects — empirical long-rate responses are smaller, motivating HANK and information-rigidity extensions.
- Post-2021 inflation: NKE models initially predicted transitory inflation; persistent supply shocks + demand overheating challenged "transitory" assumption.

## 12. Research Methods & Measurement
Bayesian estimation of DSGE models (Smets–Wouters), impulse-response matching, moment matching, VAR comparisons, microdata on price-setting (Bils–Klenow, Nakamura–Steinsson menu-cost estimates), and narrative policy episodes.

## 13. Historical Case Studies
- **Great Moderation 1984–2007**: NKE models explain lower volatility via better policy and reduced shocks.
- **2008 GFC**: NKE without financial frictions failed; BGG extension helped but still missed severity.
- **Zero lower bound 2008–15**: unconventional policy in NKE; forward guidance puzzles.
- **Post-2021 inflation**: NKE models initially predicted transitory inflation; supply shocks + demand overheating challenged.
- **Eurozone**: NKE models of currency union; TARGET2 imbalances; fiscal-monetary interactions.
- **Japan 1990s–**: ZLB pioneer; QE, YCC; NKE models of liquidity trap and unconventional policy.
- **Volcker disinflation**: credible policy rule → disinflation with lower cost than Keynesian models predicted.

## 14. Contemporary Applications
Central-bank DSGE models (FRB/US, ECB, Bank of England); inflation-targeting framework design; forward-guidance communication; macroprudential policy integration; climate-NK DSGE development.

## 15. Institutions, Policies, Real-World Systems
Central banks' DSGE-based forecasting and policy analysis; FOMC/ECB communication strategy; inflation-targeting frameworks; macroprudential tools; fiscal-monetary coordination under NKE logic.

## 16. Competing Schools & Disagreements
- **Post-Keynesian**: fundamental uncertainty, endogenous money, path dependence — rejects rational expectations/equilibrium. NKE's rational expectations and market clearing are unrealistic.
- **MMT**: currency issuer, sectoral balances, inflation as real constraint — radically different framework. NKE's monetary policy focus is misplaced.
- **RBC/Classical**: flexible prices, real shocks — NKE's nominal rigidities unnecessary. Policy ineffective.
- **Heterodox**: distribution, power, institutions matter beyond representative-agent NKE. Aggregate models miss structural forces.
- **Behavioral**: diagnostic/extrapolative expectations better than rational; bounded rationality. NKE's rational expectations too strong.
- **Ecological**: NKE assumes growth-compatible demand; ignores planetary boundaries. Climate constraints require different framework.

## 17. Limitations, Criticisms, Open Problems
Representative-agent assumption misses distribution (HANK fixes partially); rational expectations unrealistic (behavioral critiques); Calvo pricing ad hoc; NKPC empirical fit poor; financial frictions underspecified; zero-lower-bound and fiscal dominance challenges; climate/externalities absent. Open problems: heterogeneous-agent NKE, behavioral expectations, climate integration, and policy under fiscal dominance.

Deeper limitations: (i) the representative-agent assumption is the deepest flaw — aggregate demand depends on who receives income, and ~25–50% hand-to-mouth households have MPC ≈ 1 while savers have MPC ≈ 0; (ii) rational expectations assumes agents know the model — behavioral evidence shows extrapolation, diagnostic expectations, and bounded rationality; (iii) Calvo pricing is ad hoc — real price-setting involves menu costs, state-dependent pricing, and strategic interaction; (iv) the NKPC's forward-looking form fits inflation poorly — hybrid NKPC (adding lagged inflation) fits better but lacks microfoundation; (v) financial frictions are often bolted on — banking sectors, credit spreads, and balance-sheet channels need fuller integration; (vi) the framework struggles with compound shocks — simultaneous demand and supply disturbances violate single-shock identification.

## 18. Interdisciplinary Connections
Behavioral economics (expectations formation), finance (credit frictions, asset pricing), political economy (central-bank independence), ecology (climate macro), and complexity (emergent dynamics).

## 19. Future Research
HANK-NKE integration; diagnostic expectations; climate-NK DSGE; fiscal-monetary interaction under fiscal dominance; AI/productivity shocks in NKE; and improving NKPC empirical fit.

## 20. Synthesis
New Keynesian economics is the dominant modern macro framework — microfounded, rational-expectations, DSGE-based, and empirically successful in fitting business cycles and informing central-bank policy. It preserves Keynesian insights (nominal rigidities, demand shocks, monetary non-neutrality) while adopting neoclassical rigor. Its limitations — representative agents, rational expectations, ad hoc rigidities — have spawned HANK, behavioral, and heterodox critiques. NKE's central achievement is demonstrating that Keynesian conclusions can be derived from optimizing microfoundations — making it the indispensable bridge between Keynes' intuition and modern quantitative macro.

## Extended Analysis I

### The Three Core Equations of New Keynesian DSGE

The canonical New Keynesian model consists of three equations that capture the essential dynamics of a monetary economy with nominal rigidities. The New Keynesian Phillips Curve (NKPC) relates inflation to the output gap and expected future inflation: π_t = β·E_t[π_{t+1}] + κ·ỹ_t, where β is the discount factor, κ measures price stickiness, and ỹ_t is the output gap. The output-gap equation (dynamic IS) relates the gap to expected future gaps and the real interest rate: ỹ_t = E_t[ỹ_{t+1}] − σ·(i_t − E_t[π_{t+1}] − r_t), where σ is the intertemporal elasticity of substitution and r_t is the natural rate. The Taylor rule describes monetary policy: i_t = r_t + φ_π·(π_t − π*) + φ_y·ỹ_t, where φ_π > 1 ensures determinacy.

These equations generate several key predictions. Monetary policy is effective because nominal interest rates affect real rates (through the Fisher equation) and hence intertemporal consumption decisions. Demand shocks have persistent effects because of forward-looking expectations — agents smooth consumption but respond to expected future income. Supply shocks (cost-push) create inflation-output trade-offs that monetary policy must navigate. The model also generates hump-shaped responses: monetary tightening initially reduces output and inflation, but the effects persist as agents adjust expectations.

### Nominal Rigidities: Calvo Pricing and Menu Costs

The microfoundation of price stickiness is typically Calvo pricing: each period, a fraction λ of firms can adjust prices while the rest (1−λ) must keep prices fixed. This generates staggered price setting — prices adjust slowly because only a subset of firms re-optimize each period. The Calvo parameter λ determines the slope of the NKPC: higher λ (more stickiness) means slower inflation adjustment and stronger output effects of monetary policy.

Alternative mechanisms include menu costs (fixed costs of changing prices), rational inattention (limited attention to price-setting decisions), and implicit contracts (long-term wage and price agreements). Empirical estimates of price stickiness vary: microdata studies find median price durations of 3–12 months depending on the sector, with services more sticky than goods; Calvo parameters are typically estimated around 0.6–0.8 (60–80% of firms unable to adjust each period). The importance of nominal rigidities is confirmed by the inability of flexible-price models to generate realistic monetary non-neutrality.

### The Microfoundations Revolution and Its Critics

New Keynesian economics responded to the Lucas critique — that policy evaluation requires models with microfounded, rational-expectations agents — by building DSGE models where households maximize utility, firms maximize profit subject to nominal rigidities, and the central bank follows an optimizing rule. This "microfoundations revolution" made models more internally consistent and improved their fit to data, but at the cost of realism: the representative-agent assumption eliminates distributional effects, rational expectations assume agents know the model, and the Calvo pricing mechanism is a reduced-form approximation of complex price-setting behavior.

Critics argue that the microfoundations are too stylized: households are assumed to have rational expectations and complete markets, ignoring liquidity constraints, bounded rationality, and financial frictions; firms face only one rigidity (price stickiness) while ignoring wage rigidity, credit constraints, and market power; and the model's linearization around steady state misses nonlinearities important in crises (zero lower bound, financial accelerators). The HANK literature addresses some of these by introducing household heterogeneity, while financial-friction models (Bernanke-Gertler-Gilchrist) add credit-market imperfections.

### Fiscal Policy in New Keynesian Models

New Keynesian models traditionally emphasized monetary policy because fiscal policy was assumed to be neutral or Ricardian — government spending is offset by future taxes, so agents save rather than spend. But this assumption fails when agents are hand-to-mouth (cannot smooth consumption), when there are borrowing constraints, or when the zero lower bound binds (monetary policy is ineffective but fiscal multipliers are large). The New Keynesian literature has increasingly incorporated fiscal policy: government spending multipliers are larger when monetary policy is constrained (ZLB), transfers to liquidity-constrained agents have higher multipliers, and fiscal rules can affect equilibrium determinacy.

The 2008 crisis and COVID-19 pandemic demonstrated the importance of fiscal policy in New Keynesian models: massive government spending and transfers were necessary because monetary policy was constrained by the zero lower bound and because many households were liquidity-constrained. The models' prediction that fiscal multipliers are state-dependent — larger in recessions and at the ZLB — was confirmed empirically, though estimates vary widely depending on identification strategy and model specification.

### Empirical Performance and Policy Influence

New Keynesian DSGE models have become the standard tool for central banks: the Federal Reserve's FRB/US model, the ECB's New Area-Wide Model, and similar models at the Bank of England, Bank of Canada, and elsewhere are all New Keynesian DSGEs. They are used for forecasting, policy simulation, and communication — the "fan charts" of inflation and output projections are generated by these models. Their empirical performance is mixed: they fit the data well in normal times but struggle with crises (2008, 2020) where nonlinearities and financial frictions dominate; they tend to underpredict inflation persistence and overpredict the stability of output; and their welfare-based policy prescriptions sometimes conflict with actual central-bank behavior.

The models' influence on policy is undeniable: inflation targeting, Taylor rules, and forward guidance are all New Keynesian concepts implemented in practice. The debate over whether central banks should follow simple rules or exercise discretion is a New Keynesian question; the debate over whether to target inflation or nominal GDP is a New Keynesian question; and the debate over whether monetary policy can address financial stability is a New Keynesian question. New Keynesian economics is thus not just a school of thought but the operating system of modern monetary policy.

## Extended Analysis II

### The New Keynesian Phillips Curve: Derivation and Empirical Fit

The New Keynesian Phillips Curve (NKPC) is the central equation of modern monetary economics. It relates inflation to the output gap and expected future inflation:

π_t = β E_t π_{t+1} + κ x_t

where π_t is inflation, E_t π_{t+1} is expected future inflation, x_t is the output gap (or marginal cost gap), and β and κ are parameters. The NKPC is derived from optimizing price-setting firms facing nominal rigidities (Calvo pricing, where firms cannot adjust prices every period). The key insight is that inflation depends on *expected future* inflation, not past inflation — a forward-looking, expectations-augmented Phillips curve.

The NKPC has been criticized for its poor empirical fit. Studies find that the forward-looking form predicts inflation poorly, and that hybrid specifications — adding lagged inflation — fit better. The poor fit may reflect measurement issues (the output gap is hard to measure), expectational issues (agents may not form rational expectations), or structural issues (the Calvo pricing assumption may be unrealistic). The challenge is to develop NKPC specifications that are both theoretically coherent and empirically robust.

### Calvo Pricing and the Microfoundations of Nominal Rigidities

Calvo pricing is the standard assumption for nominal rigidities in New Keynesian models. The assumption is that each period, only a fraction (1−θ) of firms can adjust their prices; the remaining fraction θ are stuck with their previous prices. This generates staggered price-setting and nominal rigidity: prices cannot adjust immediately to changes in demand or supply, so monetary shocks have real effects.

Calvo pricing is a reduced-form assumption: it does not derive the rigidity from first principles (menu costs, information frictions, strategic interaction) but simply posits it. The assumption is convenient because it generates a tractable NKPC, but it is unrealistic: real price-setting is more complex, involving menu costs, state-dependent pricing, and strategic interaction. The challenge is to develop microfounded models of nominal rigidity that are both realistic and tractable.

The empirical evidence on price-setting is growing. Scanner data and microdata studies find that prices are indeed sticky, but the degree of stickiness varies by industry, product, and time. Prices are more sticky for services than goods, more sticky in recessions than booms, and more sticky when demand is low. The challenge is to incorporate this heterogeneity into NKPC models.

### The Zero Lower Bound and the Limits of Monetary Policy

The zero lower bound (ZLB) — the constraint that nominal interest rates cannot go below zero — is a central challenge for New Keynesian economics. At the ZLB, conventional monetary policy (lowering interest rates) becomes ineffective: the central bank cannot lower rates below zero, so it cannot stimulate the economy through the usual channel. The result is that monetary policy may be powerless in deep recessions, requiring unconventional tools (quantitative easing, forward guidance, negative interest rates).

The ZLB has been experienced in several economies: Japan in the 1990s and 2000s, the United States and Europe after 2008, and many economies during the COVID-19 pandemic. The empirical evidence on the ZLB is mixed: some studies find that unconventional monetary policy was effective; others find that it had limited effects. The challenge is to develop models that can handle the ZLB and to design policies that are effective when conventional tools are unavailable.

The ZLB has important implications for fiscal policy. When monetary policy is constrained, fiscal policy becomes the primary tool for stabilization. The New Keynesian framework predicts that fiscal multipliers are larger at the ZLB because monetary policy cannot offset the fiscal expansion. The empirical evidence on fiscal multipliers at the ZLB is mixed but generally supports this prediction.

### The HANK Revolution: Heterogeneity and the Distributional Effects of Policy

The representative-agent assumption in New Keynesian models has been challenged by the HANK (Heterogeneous-Agent New Keynesian) literature. HANK models incorporate household heterogeneity — different income, wealth, and consumption patterns — and analyze the distributional effects of monetary and fiscal policy.

The key insight is that monetary policy affects households differently depending on their position in the wealth distribution. Interest-rate cuts benefit savers (who earn higher returns on savings) but harm borrowers (who pay higher interest on debt). Fiscal transfers benefit hand-to-mouth households (who spend most of their income) but may have limited effects on savers. The result is that the aggregate effects of policy may be very different from what representative-agent models predict.

The empirical evidence on HANK models is growing. Studies find that HANK models fit the data better than representative-agent models, particularly for the effects of fiscal policy and financial crises. The challenge is to develop models that are both realistic and tractable — a balance that the HANK literature is still working to achieve.
