---
domain_id: 178
title: Climate Economics and Climate Policy
department: Environmental & Resource Economics
status: DRAFT COMPLETE
agent: devin-specialist-environmental-econ
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/19_ENVIRONMENTAL_AND_RESOURCE_ECONOMICS/178_climate-economics-climate-policy.md
document_type: document
last_reviewed: 2026-11-24
---

# Climate Economics and Climate Policy

## 1. Definition, scope, boundaries

Climate economics studies the economic causes and consequences of climate change: the economics of greenhouse gas emissions, the damages from a warming planet, the costs of mitigation and adaptation, and the design of climate policy instruments. It sits at the intersection of environmental economics (externalities, welfare), macroeconomics (growth, discounting), energy economics (decarbonization), and public economics (international cooperation). Its distinguishing feature is the long-run, global, and deeply uncertain nature of the problem: decisions made today affect temperatures and damages for centuries, and the discounting of far-future outcomes is the field's defining controversy.

## 2. Historical origins

Climate economics emerged from the energy-crisis economics of the 1970s and early IAM work in the 1980s. William Nordhaus began work on the economics of climate policy in the early 1990s, culminating in the DICE model (1994, with Joseph Boyer) and the 1991–1992 Science papers on "gearing the economy to abate global warming." The 1990 IPCC First Assessment Report and the 1992 UNFCCC Framework Convention gave the field institutional form. Nicholas Stern's 2006 *Stern Review on the Economics of Climate Change* — commissioned by the UK government — became a landmark by arguing for aggressive near-term mitigation based on low discount rates; its contrast with Nordhaus's higher-discount-rate approach framed the field's central debate. The 2015 Paris Agreement (holding warming "well below 2°C") and the 2018 IPCC Special Report on 1.5°C made the field mainstream policy-relevant. The 2018 Nobel Prize in Economics to Nordhaus (for integrating climate change into long-run macroeconomic analysis) recognized the field's maturity.

## 3. Core concepts & terminology

- **Greenhouse gas (GHG)**: CO₂, methane, nitrous oxide, fluorinated gases trapping heat; CO₂ dominates (~76% of anthropogenic warming) due to fossil fuel combustion.
- **Radiative forcing**: energy imbalance (W/m²) from GHG concentrations; doubled CO₂ ≈ 3.7 W/m².
- **Social cost of carbon (SCC)**: marginal damage per tonne CO₂ emitted; the key benefit metric for carbon pricing; ranges from ~$50 to ~$200+/tCO₂ depending on assumptions.
- **Integrated assessment model (IAM)**: model coupling climate physics, damages, and economics — DICE/RICE (Nordhaus), PAGE (Hope), FUND (Anthoff & Tol).
- **Discount rate**: the rate converting future damages to present value; central controversy (Stern ~1.4% vs. Nordhaus ~4–5%).
- **Mitigation**: reducing emissions (carbon pricing, technology, efficiency, land use).
- **Adaptation**: adjusting to unavoidable impacts (sea walls, crop shifts, early-warning systems).
- **Tipping points / tipping elements**: self-reinforcing climate thresholds (ice-sheet collapse, Amazon dieback, AMOC slowdown) creating discontinuous damages.
- **Climate sensitivity**: equilibrium warming per doubling CO₂; likely 2.5–4°C, with fat right tail.
- **Net zero / carbon budget**: cumulative emissions consistent with temperature targets; 1.5°C budget roughly 500 GtCO₂ from 2020 (~10–15 years at current rates).

## 4. Philosophical/methodological foundations

Climate economics inherits welfare economics and intertemporal optimization, but its philosophical foundations are contested. The utilitarian framework — maximizing expected discounted utility of a representative global agent — embeds strong assumptions: aggregation across individuals and generations, treatment of catastrophic risk, and the moral status of future people. The Stern Review's low discount rate (1.4%) reflected an ethical judgment about intergenerational equity — "a low rate of pure time preference" — while Nordhaus's higher rates (~4–5%) reflected market-based opportunity costs. This disagreement is fundamentally ethical, not empirical: it asks whether future generations deserve equal weight and whether the current generation should sacrifice consumption for uncertain distant benefits. Climate economics also faces deep uncertainty — the damage function is poorly known, climate sensitivity has a fat tail, and tipping points may make damages discontinuous — challenging the expected-value framework's adequacy. Precautionary and robust-decision-making approaches respond by optimizing for worst cases or maintaining flexibility rather than maximizing expected NPV.

## 5. Mathematical & statistical foundations

**DICE model structure**: production Y = Ω(t)·A(t)·K(t)^α·L(t)^{1−α}·(1−Λ(t)) where Λ is abatement fraction; emissions E = σ(t)·Y·(1−Λ(t)/μ(t)) + E_land; atmospheric CO₂ stock follows a carbon-cycle model; temperature follows a two-box energy-balance model; damages D(T) = Y·(a₁T + a₂T²); utility = Σ e^{−ρt}·L(t)·(c(t)^{1−θ}−1)/(1−θ) discounted. FOCs determine optimal carbon tax (= SCC) and abatement path.

**Damage function**: mainstream IAMs use quadratic damage functions calibrated to historical temperature-output relationships — but these may underestimate high-temperature damages and omit tipping points. Recent research (e.g., Burke, Hsiang & Miguel 2015, *Nature*) finds temperature–growth relationships are nonlinear and persistent — heat reduces GDP growth for decades, contradicting IAM assumptions of one-off level effects.

**SCC calculation**: SCC = marginal damage integrated over time, discounted to present; highly sensitive to discount rate (Nordhaus's ~3–4% yields SCC ~$30–50/tCO₂; Stern's 1.4% yields ~$85+/tCO₂ in 2006 dollars; U.S. IWG 2023 estimate ~$190/tCO₂ at 2% near-term Ramsey discount rate).

**Carbon budget**: cumulative emissions ≈ budget for a temperature target; TCRE (transient climate response to cumulative emissions) ≈ 1.65°C per 1000 GtCO₂ implies 1.5°C budget ~300–500 GtCO₂ remaining (from ~2020).

**Meta-analysis of SCC estimates**: across IAMs and studies, estimates span roughly $10–$1000+/tCO₂ — driven mainly by discount rates, damage functions, and treatment of tipping points.

## 6. Core principles

1. Climate change is a global externality: emissions anywhere affect everyone, so unilateral action is inefficient without coordination.
2. Mitigation costs are relatively certain and modest; damages are uncertain, potentially large, and long-delayed — asymmetric information structure favors early action.
3. The efficient carbon price equals the SCC; IAMs produce rising carbon tax paths (~$50–100/tCO₂ by 2030, rising to $200+/tCO² by 2050–2100 in most scenarios).
4. Temperature targets require cumulative emission constraints; the carbon budget is the binding constraint, not annual flow.
5. Adaptation complements mitigation but cannot substitute for emissions reductions — residual damages remain.
6. Policy design matters as much as stringency: revenue recycling, border adjustments, and technology policy affect costs and political feasibility.
7. Uncertainty is irreducible: robust strategies (precaution, flexibility, real options) may dominate expected-value optimization.

## 7. Foundational theories

- **Nordhaus's neoclassical IAM framework** (DICE, RICE): cost–benefit optimization of abatement vs. damages; the dominant paradigm.
- **Stern Review's precautionary approach**: low discount rate, aggressive early mitigation; ethical rather than purely efficient.
- **Weitzman's dismal theorem / fat-tailed uncertainty** (2009, 2011): with sufficiently fat-tailed climate sensitivity, expected-value cost–benefit analysis breaks down — the expected marginal utility of emissions reduction may be infinite; calls for precautionary maximin approaches.
- **Robust decision making** (Lempert, Bankes): optimize across scenarios rather than expected values; used for adaptation planning.
- **Green growth vs. degrowth**: whether absolute decoupling of GDP from emissions is feasible — empirical evidence mixed; some studies find decoupling in high-income countries, others find it insufficient for 1.5°C.
- **Climate economics of tipping points**: Lemoine & Traeger (2014) show that with tipping risks, optimal carbon taxes are higher than standard IAMs suggest; Dietz, Gollier, Kessler (2013) formalize precautionary effects.

## 8. Advanced/contemporary developments

- **High-resolution IAMs and downscaling**: regional damage functions, sectoral impacts (agriculture, health, infrastructure), and stochastic runs capturing climate sensitivity uncertainty.
- **Climate economics of inequality**: differential impacts by income, latitude, and adaptive capacity — the poor bear disproportionate damages; distributional weights in CBA.
- **Climate policy evaluation**: ex-post analysis of carbon pricing (BC carbon tax, EU ETS, RGGI); studies find modest but real emissions reductions and innovation effects.
- **Just transition economics**: distributional costs of decarbonization (fossil-fuel workers, regions); just-transition funds and retraining programs.
- **Solar radiation modification (SRM) economics**: stratospheric aerosol injection as a potential cheap but risky complement to mitigation — ethical and governance challenges.
- **Climate tipping points in IAMs**: emerging literature incorporating ice-sheet, Amazon, and AMOC thresholds into economic models.

## 9. Models, assumptions, frameworks

DICE/RICE assumptions: representative global agent; smooth damage functions; two-box climate; perfect foresight or rational expectations; constant elasticity preferences; abatement cost curves from engineering estimates. Alternative frameworks: PAGE (multiple impact regions, probabilistic); FUND (sectoral impacts); MimiGIVE, GIVE (latest Nordhaus model); stochastic/fat-tailed IAMs; agent-based and macroeconomic LPMs. Key weaknesses: damage functions miss tipping points and regional heterogeneity; aggregation hides distributional effects; discount rates embed contested ethics; abatement cost curves may be optimistic.

## 10. Formal derivations (where applicable)

Carbon budget constraint: cumulative emissions E_cum ≤ B(T_target); temperature approximately linear in cumulative emissions: T ≈ T₀ + TCRE·(E_cum/1000 GtCO₂). Optimal carbon tax path: τ(t) = SCC(t) = ∫_t^∞ e^{−r(s−t)}·(∂D/∂E)(s)ds where D is cumulative damages and ∂D/∂E is marginal damage per tonne. In DICE, the optimal abatement fraction rises over time as damages accumulate and abatement costs fall; the carbon tax equals the shadow price of the carbon constraint. Ramsey discounting: r = ρ + θ·g where ρ is pure time preference, θ elasticity of marginal utility, g per-capita growth — the Stern–Nordhaus debate reduces to ρ (0.1% vs. ~1.5%) and θ assumptions.

## 11. Empirical evidence

- **Temperature–growth relationship**: Burke, Hsiang & Miguel (2015, *Nature*) using subnational data from 166 countries found that a 1°C warming reduces GDP growth by ~1.3 percentage points persistently — far larger than IAM damage functions imply. This is among the most-cited empirical challenges to mainstream IAMs.
- **Extreme weather and GDP**: studies link heatwaves, floods, and storms to output losses; attribution science increasingly links specific events to climate change.
- **Carbon pricing effectiveness**: BC carbon tax (2008–) reduced fuel consumption ~15–17% relative to counterfactual (Rivers & Schaufele 2015); EU ETS achieved modest abatement in covered sectors; RGGI states saw ~30% power-sector emissions reductions (2009–2017) though attribution is debated.
- **Renewable energy cost declines**: solar PV costs fell ~90% (2010–2023), wind ~60–70% — learning curves validated, supporting optimism about mitigation costs.
- **Climate impacts on agriculture**: yield impacts vary by crop and region; heat stress reduces yields, CO₂ fertilization partially offsets; net effects uncertain and regionally heterogeneous.
- **Migration and climate**: evidence of climate-linked migration is growing but attribution and magnitudes remain contested.

## 12. Research methods & measurement

Methods: (a) IAM simulation (calibrated to climate models and damage estimates); (b) econometric reduced-form estimates of temperature–outcomes (subnational panel regressions); (c) cost–benefit analysis with sensitivity analysis; (d) econometric evaluation of carbon pricing (difference-in-differences, synthetic control); (e) integrated assessment with Monte Carlo uncertainty; (f) robust decision making and scenario analysis; (g) climate econometrics of attribution. Measurement challenges: counterfactual temperatures; separating climate signal from noise in economic outcomes; valuing non-market impacts (biodiversity, cultural heritage); estimating SCC under deep uncertainty.

## 13. Historical case studies

- **Stern Review (2006)**: pivotal moment — shifted policy debate toward aggressive mitigation; criticized for low discount rate and high damage estimates; vindicated in direction by subsequent warming acceleration.
- **Kyoto Protocol (1997–2012)**: first binding emissions targets; limited participation (US never ratified) and modest results — case study in international cooperation failure; EU met targets partly via economic crisis and offset purchases.
- **Paris Agreement (2015–)**: NDCs (nationally determined contributions) with 5-year ratchet; first globally inclusive framework; implementation gap — current pledges imply ~2.5–2.7°C warming, far above 1.5°C goal.
- **EU ETS (2005–)**: first major carbon market; initial over-allocation and price collapse (~€3/t in 2013) followed by Market Stability Reserve reforms; price rose to €80–100/t (2022–2023) after energy crisis.
- **British Columbia carbon tax (2008–)**: revenue-neutral carbon tax; emissions fell ~15% while GDP growth matched rest of Canada — frequently cited as policy success, though subsequent analysis questions magnitude.
- **COVID-19 emissions dip (2020)**: ~5% global emissions reduction — temporary, followed by rebound; illustrated demand-side limits of crisis-driven decarbonization.
- **2021 IPCC AR6 Working Group III**: synthesis of mitigation pathways; concluded current policies put world on ~3.2°C trajectory; 1.5°C requires immediate, rapid, deep cuts.

## 14. Contemporary applications

Carbon pricing (taxes and ETS in ~70 jurisdictions covering ~23% of global emissions per World Bank); renewable portfolio standards; green industrial policy (U.S. IRA 2022, EU Green Deal, China's dual-carbon targets); climate risk disclosure (TCFD, ISSB); climate litigation (Urgenda, Juliana v. U.S.); loss-and-damage finance (COP27, 2022); carbon border adjustments (EU CBAM); methane regulations; coal phase-outs; climate adaptation finance; just-transition programs.

## 15. Institutions, policies, real-world systems

Institutions: IPCC (1988–), UNFCCC (1992), Paris Agreement (2015), national climate agencies, central banks' climate supervision (NGFS, 2017–), carbon registries, climate litigation courts. Policies: carbon taxes, cap-and-trade, performance standards, feebates, technology subsidies, border carbon adjustments, climate finance (Green Climate Fund, ~$10B+ pledged), adaptation funds. Real-world systems: global energy system (~80% fossil fuels), electricity grids, transportation, agriculture, industry; carbon markets covering ~23% of global emissions.

## 16. Competing schools & disagreements

- **Neoclassical/IAM mainstream** (Nordhaus, Tol, Anthoff): expected-value cost–benefit, market-based instruments, moderate carbon prices; criticized for underestimating damages and discounting ethics.
- **Sternian precautionary**: low discount rates, aggressive early action; criticized for political infeasibility and high costs.
- **Weitzman/disappointment-aversion**: fat tails make expected-value analysis meaningless; calls for maximin or robust approaches.
- **Degrowth/post-growth**: argues absolute decoupling unproven; calls for planned reduction of throughput — heterodox, gaining attention.
- **Ecomodernist/green growth**: technology and market solutions can decouple growth from emissions — contested empirically.
- **Marxist/ecological-Marxist**: climate crisis as systemic to capitalism; calls for system change rather than carbon pricing.
- **Adaptation-first/realist**: given warming already locked in, prioritize adaptation and resilience over costly mitigation — debated.

## 17. Limitations, criticisms, open problems

- **Discount rate crisis**: the Stern–Nordhaus disagreement reduces to ethics (pure time preference, inequality aversion) but has enormous policy implications — SCC varies by ~4x across plausible rates.
- **Damage function uncertainty**: quadratic functions calibrated to historical data may miss tipping points, regional heterogeneity, and non-market losses; Burke et al. suggest impacts are larger and more persistent.
- **Tipping points**: ice sheets, Amazon, AMOC, permafrost — potentially irreversible, poorly modeled in IAMs; may dominate expected damages.
- **Aggregate vs. distributional**: IAMs use representative agents; real impacts are highly unequal — poor countries and tropical regions bear disproportionate damages.
- **Political economy**: carbon pricing faces distributional and competitiveness concerns; implementation gaps mean pledges ≠ action.
- **Open problems**: valuing biodiversity and cultural losses; modeling compound risks (climate × conflict × inequality); SRM governance; climate migration economics; just transition design.

## 18. Interdisciplinary connections

Climate science (radiative forcing, ECS, carbon cycle), ecology (tipping points, ecosystem services), energy systems engineering (decarbonization pathways), law (climate litigation, UNFCCC), political science (international cooperation, interest groups), sociology (climate justice, vulnerability), ethics (intergenerational justice, climate duties), development economics (climate impacts on poor countries), geography (climate risk mapping), psychology (climate denial, behavior change).

## 19. Future research

Stochastic/fat-tailed IAMs; tipping-point-inclusive damage functions; regional and sectoral impact modeling; empirical evaluation of climate policies at scale; climate-economy feedbacks; just-transition economics; climate finance effectiveness; SRM economics and governance; AI-driven climate modeling; climate attribution economics.

## Extended Analysis I — Integrated Assessment Models and the Social Cost of Carbon

### Integrated Assessment Models (IAMs)

Integrated assessment models (IAMs) are the standard tool for analyzing the economics of climate change: they link the climate system (temperature, sea-level rise, extreme weather) to the economic system (emissions, abatement costs, damages) and optimize over time to find the cost-effective path of emissions reductions. The key IAMs are: (1) DICE (Nordhaus) — a global model with a single representative region; (2) PAGE (Hope) — a global model with multiple regions and damage functions; (3) FUND (Anthoff and Tol) — a global model with multiple regions and sectoral detail; and (4) RICE (Nordhaus and Yang) — a regional model with multiple regions and strategic interaction. The key insight is that IAMs provide a framework for analyzing the trade-offs between abatement costs and climate damages, but they are subject to major uncertainties: the climate sensitivity (how much warming results from a given concentration of greenhouse gases), the damage function (how much damage results from a given amount of warming), and the discount rate (how much weight to place on future costs and benefits). The empirical literature has found that IAMs are sensitive to these uncertainties: different assumptions about climate sensitivity, damages, and discounting can lead to vastly different policy recommendations.

### The Social Cost of Carbon

The social cost of carbon (SCC) — the present value of the damages caused by an additional ton of CO2 emissions — is the key metric for climate policy: it provides a benchmark for evaluating the costs and benefits of emissions reductions. The empirical literature has found that the SCC is highly uncertain: estimates range from $10 to $100 per ton of CO2, depending on the assumptions about climate sensitivity, damages, and discounting. The modern literature has developed methods for estimating the SCC using IAMs, econometric models, and revealed-preference methods; and for addressing the uncertainties in the SCC through sensitivity analysis and scenario analysis. The key insight is that the SCC is not a fixed number but a range: the appropriate value depends on the assumptions about climate change and the policy objectives.

### Carbon Pricing and Market-Based Instruments

Carbon pricing — putting a price on carbon emissions to incentivize emissions reductions — is a major tool for climate policy: it can be implemented through carbon taxes (a tax on emissions) or cap-and-trade systems (a market for emissions permits). The empirical literature has found that carbon pricing can be effective in reducing emissions: carbon taxes in British Columbia and Sweden have reduced emissions by 5-15% without significant economic costs; and cap-and-trade systems in the EU and California have reduced emissions by 10-20% while generating revenue for climate investments. The modern literature has developed methods for analyzing the effects of carbon pricing using natural experiments and for designing policies that maximize the benefits of carbon pricing while minimizing the costs.

### Climate Policy and the Just Transition

Climate policy has major distributional implications: emissions reductions can increase energy prices, reduce employment in fossil-fuel industries, and affect low-income households disproportionately. The key challenge is ensuring that climate policy is just: that the costs of climate policy are shared fairly and that the benefits are shared broadly. The empirical literature has found that climate policy can have significant distributional effects: carbon taxes can be regressive (affecting low-income households disproportionately); cap-and-trade systems can create windfall profits for polluters; and emissions reductions can affect employment in fossil-fuel industries. The modern literature has developed methods for analyzing the distributional effects of climate policy and for designing policies (carbon dividends, revenue recycling, targeted assistance) that address the challenges of the just transition.
## 20. Synthesis

Climate economics is the most consequential applied field in environmental economics: it asks how much the current generation should sacrifice for uncertain distant benefits, and answers with integrated assessment models whose carbon prices range from ~$30 to $200+/tCO₂ depending on assumptions. Its central controversy — the discount rate — is fundamentally ethical: whether future generations deserve equal weight and whether catastrophe risk justifies precaution. The field's empirical foundations are shakier than its policy influence suggests: damage functions may underestimate impacts (Burke et al.), tipping points are poorly modeled, and aggregate IAMs hide distributional realities. The Paris Agreement's implementation gap — pledges implying ~2.5–2.7°C vs. 1.5°C goal — reveals that the binding constraint is political, not economic: the models produce carbon prices that politics cannot sustain. For the master corpus, climate economics must be read alongside climate science, energy economics, and the ecological/degrowth literatures that challenge the growth framework itself.

## Extended Analysis II

### Integrated Assessment Models: The Engine of Climate Economics

Integrated Assessment Models (IAMs) are the computational workhorses of climate economics, coupling economic models of growth and emissions with climate models of temperature and damages to compute optimal mitigation pathways. The canonical DICE model (Nordhaus) treats climate as a stock pollutant: emissions accumulate in the atmosphere, temperature rises with a lag, and damages reduce output — generating an optimal carbon price that balances abatement costs against avoided damages. The SCC (social cost of carbon) — the present value of future damages from one ton of CO₂ — is the key output, but its estimate varies enormously (from ~$30 to over $300 per ton) depending on discount rate, damage function, and climate sensitivity assumptions. The critique of IAMs is substantial: damages are highly uncertain (especially at high temperatures), the models may understate catastrophic risks (tipping points, sea-level rise, extreme weather), and the optimization framework assumes cost-benefit rationality that may not capture ethical obligations to future generations. The newer generation of IAMs incorporates more realistic damage functions, tipping points, and distributional effects, but fundamental uncertainties remain — which is why policy often relies on precautionary principles rather than precise SCC estimates.

### The Discount Rate Debate: Ethics in Disguise

The discount rate is climate economics' most consequential and most contested parameter. It determines how much future damages are worth today: a high discount rate (5%+) makes future climate damages nearly irrelevant, justifying minimal mitigation; a low discount rate (1–2%) makes distant damages significant, justifying aggressive action. The debate is fundamentally ethical: should we sacrifice current consumption for benefits that accrue to people not yet born? The Ramsey rule — discount rate = pure time preference + growth rate × elasticity of marginal utility — decomposes the choice into time preference (how much we value future versus present utility) and inequality aversion (how much we value the poor relative to the rich, since future generations may be richer or poorer). The empirical evidence on time preference is mixed (people discount the future heavily but inconsistently), and the normative debate is unresolved: some argue for the market interest rate (opportunity cost of capital), others for a low rate reflecting intergenerational equity, and others for declining rates over time (Weitzman's "disaster insurance" argument). The policy consequence is enormous: the choice of discount rate determines whether the optimal carbon price is $50 or $500 per ton — a tenfold difference that drives fundamentally different policy recommendations.

### Policy Instruments: Carbon Pricing, Standards, and the Just Transition

Climate policy has converged on a small set of instruments: carbon pricing (taxes or cap-and-trade), performance standards (fuel-economy standards, renewable portfolio standards), and subsidies for clean technology. The economic evidence favors carbon pricing as the most cost-effective instrument — it internalizes the externality, provides continuous incentives for innovation, and raises revenue — but implementation faces political and practical challenges. Carbon taxes are transparent and predictable but politically difficult (visible costs); cap-and-trade is more politically palatable (permit prices are less visible) but suffers price volatility and complexity. The emerging consensus is for hybrid instruments: carbon taxes with price floors and ceilings, cap-and-trade with auction revenues recycled to households, and border carbon adjustments to prevent leakage. The distributional challenge is acute: carbon pricing raises energy costs, which disproportionately affect low-income households who spend larger shares of income on energy — requiring revenue recycling (lump-sum rebates, payroll-tax cuts) to maintain political feasibility. The "just transition" framework extends this concern to workers and communities dependent on fossil fuels — recognizing that climate policy must address the economic and social costs of transition, not just the environmental benefits.
