---
domain_id: 18
title: General Equilibrium Theory
department: Macroeconomics
status: DRAFT COMPLETE
agent: agent-micro
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/04_MACROECONOMICS/018_general-equilibrium-theory.md
document_type: document
last_reviewed: 2026-11-24
---

# General Equilibrium Theory

## 1. Definition, Scope, and Boundaries

This treatise analyzes the simultaneous determination of all prices and quantities in an economy — the general equilibrium (GE) framework. Where partial equilibrium (Marshall, domains 13–14) analyzes one market at a time holding others constant, GE asks whether there exists a set of prices such that every market clears simultaneously. It covers the Arrow-Debreu model, existence and uniqueness of equilibrium, welfare theorems, stability, and the gap between abstract theory and computable/empirical models. It is housed in the Macroeconomics directory per corpus layout because GE underpins macroeconomic theory, though it is formally an advanced microeconomics domain.

## 2. Historical Origins

Leon Walras's *Éléments d'économie politique pure* (1874) posed the question: can all markets clear simultaneously? Walras imagined an auctioneer adjusting prices until excess demands vanished — the "tâtonnement" process. His student, Vilfredo Pareto, proved existence for two-agent exchange economies.

The modern theory was completed in the 1950s–70s: Kenneth Arrow and Gérard Debreu proved existence of competitive equilibrium under general conditions (Arrow-Debreu 1954; Debreu *Theory of Value* 1959). They showed that under convex preferences, continuous technologies, and free disposal, a competitive equilibrium exists. The second welfare theorem — that any Pareto-efficient allocation can be decentralized as a competitive equilibrium with appropriate transfers — completed the welfare analysis. Later work addressed uniqueness, stability, and computation (Scarf's counterexamples showed tatonnement may not converge; Dierker's work on uniqueness; Kehoe's computation of large applied general equilibrium models).

## 3. Core Concepts and Terminology

- **General equilibrium:** A price vector where all markets clear simultaneously.
- **Excess demand function:** $z_i(p) = x_i(p) - w_i$ — demand minus supply for agent $i$.
- **Walras's law:** If all but one markets clear, the last clears automatically (homogeneity of degree zero).
- **Arrow-Debreu model:** The canonical GE model with consumers, producers, and complete markets.
- **First welfare theorem:** Competitive equilibrium is Pareto efficient.
- **Second welfare theorem:** Any Pareto-efficient allocation can be achieved as a competitive equilibrium with suitable lump-sum transfers.
- **Tâtonnement:** Walras's auctioneer process adjusting prices in response to excess demand.
- **Core:** The set of allocations no coalition can improve upon; converges to competitive equilibrium as economies grow.
- **Edgeworth box:** The graphical representation of exchange between two agents.
- **Representative agent:** The fiction used in macro models to aggregate heterogeneous agents.

## 4. Philosophical and Methodological Foundations

GE theory rests on methodological individualism pushed to its limit: all prices and quantities emerge from individual optimization. The model assumes complete markets — every contingency has a price — which is the deepest assumption and the source of most criticism. The framework treats equilibrium as the central concept: a state where no agent wants to change behavior given prices.

Normative interpretations diverge. Neoclassical welfare economics reads GE as the benchmark for efficiency; the first and second welfare theorems provide the intellectual basis for the market-fundamentalist position. Critics (Keynes, post-Keynesians, institutionalists) argue that real economies lack the completeness, convexity, and stability the theory requires. General equilibrium is better understood as a consistency check on the logic of optimization than as a description of actual market processes.

## 5. Mathematical and Statistical Foundations

**The Arrow-Debreu model:** $n$ consumers, $m$ commodities, $l$ producers. Each consumer $i$ has preferences $\succsim_i$ over consumption bundles and an endowment $w_i$. Each producer $j$ has a production set $Y_j$. Prices $p \in \mathbb{R}^m_+$.

**Consumer problem:**
$$\max_{x_i \geq 0} \; u_i(x_i) \quad \text{s.t.} \; p \cdot x_i \leq p \cdot w_i + \sum_j \theta_{ij} p \cdot y_j$$
where $\theta_{ij}$ is consumer $i$'s share of producer $j$'s profits.

**Producer problem:** $y_j \in \arg\max \{p \cdot y : y \in Y_j\}$.

**Market clearing:** $	ext{Aggregate demand} = \text{Aggregate supply}$ for every commodity.

**Existence proof sketch:** Define excess demand $z(p)$. Show $z$ is continuous, homogeneous of degree zero, satisfies Walras's law, and maps into a compact set. By Brouwer's fixed-point theorem, there exists $p^*$ with $z(p^*) = 0$.

**First welfare theorem:** If preferences are locally nonsatiated and markets clear, the equilibrium allocation is Pareto efficient. Proof: if an agent could be made better off without harming others, they could afford a preferred bundle at equilibrium prices — contradiction.

## 6. Core Principles

1. All markets must clear simultaneously; partial equilibrium is a special case with ceteris paribus.
2. Competitive equilibrium exists under convexity, continuity, and free-disposal assumptions.
3. Competitive equilibrium is Pareto efficient (first welfare theorem).
4. Any Pareto-efficient allocation can be decentralized with lump-sum transfers (second welfare theorem).
5. Equilibrium is generally not unique; multiplicity of equilibria is a theoretical possibility.
6. Stability of equilibrium is not guaranteed; tatonnement may fail to converge.
7. The core of an exchange economy converges to competitive equilibrium as replication increases.
8. Complete markets are required for full efficiency; missing markets imply inefficiency.
9. General equilibrium is a consistency condition, not a description of adjustment dynamics — it tells us what must be true at equilibrium, not how the economy gets there.
10. The theory's greatest practical use is negative: it identifies precisely which assumptions (convexity, completeness, price-taking) fail in real economies, guiding where market-failure analysis should begin.

## 7. Foundational Theories

**Arrow-Debreu-McKenzie model:** The canonical existence proof. **Edgeworth's conjecture** (proved by Debreu): core converges to Walrasian equilibrium as economy replicates. **Sonnenschein-Mantel-Debreu theorem:** Aggregate excess demand can take almost any shape — individual rationality does not restrict aggregate behavior. **GE with incomplete markets:** Duffie, Geanakoplos, and others analyze economies where not all contingencies are priced.

**Applied GE:** Computable general equilibrium (CGE) models — used by the World Bank, IMF, and national governments — solve for equilibrium prices and quantities numerically to evaluate policy (tax reform, trade liberalization, climate policy).

## 8. Advanced and Contemporary Developments

- **Incomplete markets:** GE with missing markets generates indeterminacy and sunspot equilibria.
- **GE with externalities:** Pigouvian taxes can restore efficiency if markets are otherwise complete.
- **GE and money:** How does money emerge in a GE world? The "double coincidence of wants" problem; monetary GE models (Grandmont, Woodford).
- **GE computation:** Scarf's algorithm and modern solvers (MPSGE, GAMS) make CGE models practical for policy analysis.
- **GE and growth:** Endogenous growth models embed GE structure in dynamic frameworks.
- **GE critique:** Sonnenschein-Mantel-Debreu showed aggregate demand need not be downward-sloping — undermining the microfoundations of macro models that assume representative-agent optimization.
- **GE with search and matching:** Diamond-Mortensen-Pissarides models embed GE logic in frictional labor markets — wages and employment are equilibrium outcomes of search frictions, not just supply-demand intersection.
- **GE and inequalities:** GE models with heterogeneous agents and incomplete markets (Aiyagari, Huggett) show how borrowing constraints generate wealth dispersion — connecting GE theory to the empirical study of inequality.

## 9. Models, Assumptions, and Frameworks

**Arrow-Debreu:** Complete markets, convex preferences/technology, price-taking agents, Walrasian equilibrium.

**Edgeworth box:** Two-agent, two-good exchange; contract curve shows Pareto-efficient allocations.

**CGE models:** Numerical implementations with calibrated parameters; used for policy counterfactuals.

**GE with money:** Adds fiat money or inside money; analyzes nominal indeterminacy.

**GE with incomplete markets:** Some contingencies uninsurable; generates risk-sharing failures and potential multiplicity.

**Framework assumptions to note:** The canonical model presumes price-taking behavior, so it is silent on the strategic interaction of domains 015–017; it treats production as one-shot rather than dynamic; and it requires that agents can trade claims on all states of the world. Each relaxation — finite agents, dynamics, missing markets — produces a different theory, which is why GE is better understood as a family of models sharing an equilibrium-consistency requirement than as a single model.

## 10. Formal Derivations

*Walras's law:* Sum of all agents' budget constraints implies that if $n-1$ markets clear, the $n$th clears automatically. Homogeneity of degree zero in prices follows from budget homogeneity.

*First welfare theorem:* Suppose equilibrium allocation $x^*$ is not Pareto efficient. Then there exists $x'$ Pareto-dominating $x^*$. Since $p^* \cdot x_i' > p^* \cdot x_i^*$ for at least one agent (else $x'$ is affordable), that agent could have afforded a better bundle — contradicting utility maximization.

*Second welfare theorem:* Given Pareto-efficient allocation $x^*$, separate the aggregate production possibility set and aggregate consumption set by a hyperplane (supporting hyperplane theorem). The normal to this hyperplane defines prices $p^*$ under which $x^*$ is a competitive equilibrium. Requires convexity.

*Beyond existence:* The Sonnenschein-Mantel-Debreu results show that the two restrictions on aggregate excess demand (continuity, Walras's law) are too weak to guarantee a unique or stable equilibrium. Uniqueness can be restored under gross substitutes or other strong conditions (e.g., Debreu 1970 on regular economies), but these are special cases rather than the norm.

*Sonnenschein-Mantel-Debreu:* Individual excess demands are homogeneous of degree zero and satisfy Walras's law, but these restrictions are too weak to imply downward-sloping aggregate demand — almost any continuous function satisfying the two restrictions can be an aggregate excess demand.

## 11. Empirical Evidence

GE theory is primarily theoretical; empirical evidence comes indirectly:

- **CGE model validation:** Applied models reproduce observed data when calibrated; policy counterfactuals are the main use.
- **Trade:** CGE models are standard tools for evaluating trade agreements (NAFTA, TPP, Brexit).
- **Climate policy:** CGE models analyze carbon pricing, cap-and-trade, and green subsidies.
- **General equilibrium effects in trade:** Caliendo-Parro (2015) estimate GE effects of trade using quantitative trade models.
- **Monetary GE:** Models with money and nominal rigidity (Woodford's *Interest and Prices*) provide the rigorous microfoundations for New Keynesian macro.
- **Heterogeneous-agent GE:** Akerlof-style GE with borrowing constraints generates realistic wealth distributions and consumption responses — the foundation of modern HANK models.
- **Validation:** CGE models are typically validated by their ability to reproduce benchmark data; their counterfactual predictions are the object of policy interest rather than direct testing.
- **Spatial equilibrium:** GE models of cities and regions (Roback 1982) explain land prices, wages, and amenities as simultaneous equilibrium outcomes — an extension from goods markets to location markets.
- **GE and development:** CGE models are used in developing countries for trade and fiscal policy; their reliance on benchmark data makes them sensitive to data quality in low-income settings.

## 12. Research Methods and Measurement

- **Analytical:** Fixed-point theorems, separation theorems, duality.
- **Computational:** Numerical solution of large nonlinear systems; homotopy methods (Scarf).
- **Calibration:** Matching model parameters to observed data (benchmark equilibrium).
- **Counterfactual simulation:** Solve for new equilibrium under policy shocks.
- **Sensitivity analysis:** CGE results are typically reported across closure assumptions (how savings/investment adjust, how labor markets clear) because conclusions can flip depending on closure.
- **Welfare decomposition:** Decompose GE effects into direct (partial equilibrium) and indirect (GE feedback) components — increasingly standard in applied trade work.

## 13. Historical Case Studies

- **Arrow-Debreu (1954):** The foundational existence proof.
- **Debreu's *Theory of Value* (1959):** Mathematical completion; Nobel 1983.
- **Scarf's counterexample (1960):** Showed tatonnement may cycle rather than converge — stability is not guaranteed.
- **Sonnenschein-Mantel-Debreu (1972–74):** Showed aggregate demand restrictions are weak — undermining representative-agent macro.
- **CGE models in policy:** World Bank's LINKAGE model, GTAP (Global Trade Analysis Project), and national models evaluate trade and climate policy routinely.
- **Debreu's regular economies:** Debreu (1970) showed that for almost all economies, equilibrium is locally unique — a measure-theoretic result restoring some predictive content.
- **Geanakoplos and Polemarchakis on sunspots:** Work in the 1980s showed that extrinsic uncertainty can matter for real allocations — challenging the classical dichotomy between real and nominal.
- **Kehoe's computation program:** Numerical computation of GE equilibria became practical in the 1990s; applied general equilibrium models now inform policy in dozens of countries.

## 14. Contemporary Applications

CGE models are used by the IMF, World Bank, OECD, and national governments for policy analysis: trade agreements, tax reform, pension reform, climate policy, and financial regulation. Quantitative trade models (Eaton-Kortum, Melitz) embed GE structure in international trade. GE thinking informs DSGE models in macroeconomics (though with representative agents and simplifying assumptions).

The practical impact of GE is arguably larger than its theoretical purity: every major trade agreement (NAFTA/USMCA, EU single market, CPTPP), every carbon-pricing proposal evaluated by government agencies, and every pension or tax reform scored by finance ministries is analyzed through a CGE or closely related model. The GTAP (Global Trade Analysis Project) database alone supports hundreds of published CGE studies annually, making GE the most applied branch of abstract economic theory. Its limitations — static structure, limited dynamics, sensitivity to closure assumptions — are well documented, and results are typically reported as ranges across model variants rather than point estimates.

## 15. Institutions, Policies, and Real-World Systems

GE theory has no direct institutional embodiment — it is a framework for analyzing market systems. Applied GE models inform policy institutions (treasuries, central banks, trade ministries). The theory's influence is intellectual: it shaped welfare economics, antitrust analysis, and the microfoundations of macroeconomics.

## 16. Competing Schools and Disagreements

- **Neoclassical:** GE provides the benchmark; competitive equilibrium is efficient.
- **Post-Keynesian:** GE is irrelevant — real economies are path-dependent, non-ergodic, and lack complete markets.
- **Institutional:** GE abstracts from institutions; real markets are embedded in rules and power.
- **Marxian:** GE describes exchange but ignores production relations and class conflict.
- **Evolutionary:** GE's static equilibrium is the wrong concept; economies evolve.

## 17. Limitations, Criticisms, and Open Problems

The completeness assumption is empirically false — most contingencies are uninsurable. Convexity fails with increasing returns (the domain of monopoly and oligopoly). Uniqueness is not guaranteed; multiplicity of equilibria undermines predictive power. Stability is not guaranteed; tatonnement may not converge. The representative-agent aggregation is theoretically invalid (Sonnenschein-Mantel-Debreu). Open problems: GE with incomplete markets and money; dynamic GE; GE foundations for macro.

## 18. Interdisciplinary Connections

GE connects to mathematics (fixed-point theory, convex analysis), physics (equilibrium analogies), computer science (computation of equilibria), and philosophy (the nature of equilibrium). It is the foundation of welfare economics, antitrust analysis, and the microfoundations of macroeconomic models.

## 19. Future Research

Frontiers include: GE with incomplete markets and financial frictions; dynamic GE models; GE computation for large economies; GE foundations for heterogeneous-agent macro; and the relationship between GE and agent-based computational economics.

## 20. Synthesis

General equilibrium theory is the crown jewel of neoclassical economics: a rigorous proof that decentralized markets can coordinate economic activity efficiently. Its mathematical elegance is matched by its distance from reality — complete markets, convexity, and stability are strong assumptions that real economies violate. Yet the framework remains indispensable: it provides the consistency check for all economic models, the foundation for welfare economics, and the template for applied policy analysis through CGE models. The first and second welfare theorems — competitive equilibrium is efficient, and any efficient allocation can be decentralized — are among the most profound results in social science, even if their assumptions are heroic.

## Extended Analysis I

### The computational challenge: finding equilibrium in large economies

One of the most practical limitations of general equilibrium theory is computational. Even if an equilibrium exists, finding it in an economy with thousands of goods, agents, and markets is extraordinarily difficult. The Arrow-Debreu model requires solving a system of equations where each agent's optimal choice depends on prices, and prices adjust to clear all markets simultaneously. For a small economy with a handful of goods and agents, this is tractable; for a real economy with millions of goods and agents, it is computationally infeasible.

The development of computable general equilibrium (CGE) models addressed this challenge by aggregating the economy into a manageable number of sectors and agents. CGE models — used extensively for trade policy analysis, tax reform evaluation, and climate policy assessment — typically divide the economy into 10–50 sectors and represent households as a small number of representative agents. The models solve for equilibrium prices and quantities that clear all markets, incorporating production functions, consumer preferences, government policy, and international trade.

The accuracy of CGE models depends critically on their assumptions. The models assume that markets are competitive, that agents optimize, and that equilibrium is unique and stable. They often use static frameworks that ignore dynamics, adjustment costs, and expectations. And they aggregate households, missing the distributional effects that are central to many policy questions. Despite these limitations, CGE models remain the standard tool for economy-wide policy analysis because they provide a consistent framework for evaluating the general equilibrium effects of policy changes.

### The welfare theorems and their policy implications

The first and second welfare theorems are the most important results in general equilibrium theory, but their policy implications are often misunderstood. The first theorem states that competitive equilibrium is Pareto efficient — no reallocation can make someone better off without making someone else worse off. This does not mean that competitive equilibrium is socially optimal — it may be highly unequal — but it does mean that there are no unexploited gains from trade or production.

The second theorem states that any Pareto efficient allocation can be achieved as a competitive equilibrium with appropriate lump-sum transfers. This means that efficiency and distribution can be separated: the market can achieve efficiency, and the government can redistribute income without distorting incentives. The theorem is the foundation for the standard welfare economics argument that redistribution should be done through lump-sum transfers rather than distortionary taxes or regulations.

The policy implications are both powerful and limited. The theorems provide a benchmark for evaluating market outcomes: deviations from competitive equilibrium — due to monopoly power, externalities, or incomplete markets — represent potential efficiency losses. They also provide a framework for policy design: interventions should aim to restore efficiency without distorting incentives. But the theorems' assumptions — complete markets, convex preferences, no externalities — are rarely satisfied in practice, and the lump-sum transfers they require are administratively infeasible. The result is that the theorems provide a theoretical benchmark rather than a practical guide.

### Incomplete markets and the role of money

The Arrow-Debreu model assumes complete markets: every contingency has a market for contingent claims. This assumption is empirically false — most risks are uninsurable — and it has profound implications for equilibrium existence and efficiency. When markets are incomplete, the first welfare theorem may fail: competitive equilibrium may not be Pareto efficient because agents cannot fully insure against risks.

The role of money in general equilibrium is another unresolved issue. The Arrow-Debreu model is timeless — it describes a single-period economy with no dynamics. Money is introduced as a numéraire (a unit of account) but has no essential role. Dynamic extensions — overlapping generations models, sequential economies — attempt to give money a more fundamental role, but the results are mixed. Some models show that money can improve welfare by providing liquidity and insurance; others show that money is redundant if other assets can provide the same functions.

The incomplete markets literature has important implications for macroeconomic policy. If markets are incomplete, agents may be unable to fully smooth consumption over time, leading to excessive sensitivity to income shocks. This provides a microfoundation for Keynesian consumption theory and for policies that stabilize income (unemployment insurance, social safety nets). The literature also suggests that financial innovation — the development of new financial instruments — can improve welfare by completing markets, but it can also create new risks and instabilities.

### The aggregation problem and heterogeneous agents

The Sonnenschein-Mantel-Debreu theorem demonstrates that general equilibrium does not aggregate: the aggregate demand for goods does not depend only on aggregate income and prices, but also on the distribution of income and preferences across agents. This result has profound implications for macroeconomics, which typically assumes that the economy can be represented by a representative agent.

The aggregation problem is particularly important for understanding the distributional effects of policy. A policy that raises aggregate income may harm some agents while benefiting others; a policy that raises average welfare may increase inequality. The representative-agent framework cannot capture these distributional effects, leading to potentially misleading policy conclusions.

The heterogeneous-agent literature addresses this problem by modeling economies with diverse agents — different skills, preferences, and constraints — and analyzing the distributional effects of policy. These models show that the effects of policy can be very different from what representative-agent models predict. For example, monetary policy may have different effects on borrowers and savers; fiscal policy may have different effects on different income groups; and financial crises may have different effects on agents with different levels of wealth and access to credit.

The aggregation problem remains one of the most important open questions in economics. The challenge is to develop models that capture heterogeneity while remaining computationally tractable. The recent development of heterogeneous-agent computational models — which simulate economies with millions of agents — represents a promising frontier, but the models are still in their early stages and face significant computational and methodological challenges.

## Extended Analysis II

### The Edgeworth-box intuition and why exchange alone is instructive

Before the general proofs, the two-good, two-agent exchange economy (the Edgeworth box) already contains the core logic. Two consumers endowed with quantities of two goods trade at prices $(p_1, p_2)$; each picks the bundle on her budget line tangent to an indifference curve. Because endowments differ, the set of mutually beneficial trades is the "lens" between the two agents' indifference curves through the endowment point. Any competitive allocation lies inside or on the lens; Pareto improvements remain until the marginal rates of substitution equalize across agents — the condition that prices equal marginal rates of substitution for everyone. This is the first welfare theorem in miniature: the price mechanism pushes agents to the contract curve. What the box cannot show is why a price vector clearing all markets simultaneously exists when there are many goods and many agents — that requires the fixed-point machinery.

### The existence proof in outline

Arrow and Debreu (1954) and, independently, McKenzie (1954) proved existence under four pillars: (i) consumers have continuous, convex preferences representable by utility functions; (ii) production sets are convex and satisfy free disposal; (iii) markets are complete — a contingent claim exists for every state of nature; (iv) aggregate excess demand satisfies Walras' law (the value of excess demand is zero at every price vector, so if all but one market clear, the last clears). The proof converts the market-clearing problem into a fixed-point problem on the price simplex via Kakutani's theorem: define a correspondence mapping each price vector to the set of price vectors that would be demanded if agents optimally responded; continuity of preferences plus the boundedness imposed by Walras' law give a nonempty, convex-valued, upper-hemicontinuous correspondence, which must have a fixed point. Scarf (1967) sharpened the assumptions — free disposal and a strictly positive endowment of at least one good suffice — but the economic content is unchanged.

### Sonnenschein–Mantel–Debreu and the death of the representative consumer

A subtle but devastating result: even if every individual consumer has well-behaved (homothetic, strongly monotone) preferences, aggregate excess demand can be essentially any continuous function satisfying Walras' law. Sonnenschein (1972), Mantel (1974), and Debreu (1974) showed that individual regularity does not aggregate. Consequences: (a) the "representative agent" used throughout macroeconomics is not generally a valid aggregation of heterogeneous consumers; (b) comparative statics that hold for one consumer (e.g., normal goods, gross substitutes) need not hold in aggregate; (c) the law of demand can fail at the market level even when it holds for every individual. This theorem is the formal root of much of modern heterogeneous-agent macroeconomics, where distributions rather than means carry the state.

### Computation and applied GE: CGE models in practice

Computing equilibria is itself a research problem. Scarf's algorithm (1967) computes fixed points to arbitrary precision but scales poorly; modern solvers (PATH, MPSGE/GAMS implementations) exploit the structure of excess-demand systems. Applied workhorse is the computable general equilibrium (CGE) model — GTAP for global trade and GTAP-E for energy-environment linkages, MAGNET for the EU, and national models such as USAGE. A CGE model takes a benchmark year of national accounts, calibrates a nested-CES production structure and Armington trade blocks, then simulates policy shocks (tariffs, carbon prices, labor-market reforms) with full cross-market feedback. Empirical discipline comes from calibrating elasticities to micro estimates where possible — e.g., trade elasticities from gravity regressions — though many remain assumption-driven. Famous applications include estimates that NAFTA-style liberalization produced modest net gains concentrated in specific sectors, and that carbon border adjustments shift incidence across trading partners.

### Money, dynamics, and the missing arrow of time

Static Arrow–Debreu has no role for money: with complete Arrow securities, agents trade state-contingent claims, not currency. Integrating money requires either an overlapping-generations structure (Samuelson 1958, where money circulates because tomorrow's generations will accept it) or a cash-in-advance constraint (Clower 1967, Lucas 1990) that gives money a transactions role. Dynamic extensions (Radner 1972) face the further problem that future markets are incomplete in practice — people cannot buy state-contingent claims against all contingencies — so sequential spot markets with rational expectations replace the once-and-for-all equilibrium. This connects GE to the Sonnenschein critique of macro: if aggregate behavior does not inherit micro regularity, DSGE models built on a representative agent stand on shaky microfoundations — a live debate between New Classical macro and the heterogeneous-agent literature (Aiyagari, Huggett, Krusell–Smith).

### Empirical footing: asset-pricing tests and market efficiency

The closest empirical tests of GE logic come from asset pricing, where the CAPM can be read as a general-equilibrium statement: if all agents hold mean-variance preferences and markets clear, expected returns are linear in beta. Roll (1977) showed the CAPM is essentially untestable because the true market portfolio is unobservable; Fama–French factor models are reduced-form repairs. Broader tests of market efficiency (weak-form random-walk tests such as Lo–MacKinlay's variance-ratio tests on weekly Dow returns, 1988) found statistically significant but economically small predictability, consistent with frictions rather than exploitable inefficiency. These results illustrate a general pattern: GE's qualitative predictions (prices reflect information, arbitrage is limited) survive, while its quantitative parameter-free claims do not.

### Why GE endures despite its assumptions

The theory's value is partly normative: it defines the benchmark against which every observed inefficiency is measured. Antitrust merger simulation, trade-policy CGE, and the second welfare theorem's logic (equity-efficiency separability) all inherit its structure. Partly methodological: it forces modelers to specify endowments, technology, and preferences completely before claiming equilibrium results — a discipline that prevents partial-equilibrium reasoning errors. And partly honest: the field's own results (Sonnenschein–Mantel–Debreu, Scarf's multiplicity examples, Sonnenschein's demonstration that even unique equilibria can be unstable under tatonnement) document precisely where the theory stops describing reality — making it a map of its own boundaries.
