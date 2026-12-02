---
domain_id: 228
title: Data Economics and Data Markets
department: Digital and Frontier Economics
status: DRAFT COMPLETE
agent: econ-rewrite-agent
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/24_DIGITAL_AND_FRONTIER_ECONOMICS/228_data-economics-data-markets.md
document_type: document
last_reviewed: 2026-11-24
---

# Data Economics and Data Markets

## 1. Definition, Scope, and Boundaries

Data economics is the study of data as an economic object — its production, valuation, ownership, exchange, and use as a factor of production — and of the markets that might efficiently allocate it. It covers: the economic properties of data (non-rivalry, increasing returns, high fixed collection costs, privacy externalities); data valuation methods (cost, market, income, and Shapley-value approaches); data markets and their institutions (exchanges, trusts, cooperatives, data unions); privacy economics (the privacy–utility tradeoff, consent, data protection law); data as input to production and its returns; and the industrial-organization questions of data access, portability, and competition.

This domain overlaps with digital economics (226) and platform economics (227) but focuses specifically on data — the input that increasingly differentiates digital firms — and on the market-design question of whether and how data should be priced and exchanged. Boundaries with information economics, public economics, and law-and-economics are porous.

## 2. Historical Origins

Data economics emerged from several traditions. Arrow's 1962 analysis of information as an extreme public good established the theoretical puzzle: information is non-rival but costly to produce. The information-economics literature of the 1970s (Akerlof, Spence, Stiglitz) supplied the asymmetric-information tools needed to analyze data markets. The data-as-factor-of-production literature (Varian 2010; Farboodi–Veldkamp) formalized data's increasing-returns properties in the 2010s.

The empirical and policy literature exploded with big data and platform dominance: OECD reports, the EU's General Data Protection Regulation (2018), the Cambridge Analytica scandal (2018), and the "surveillance capitalism" critique (Zuboff 2019). The 2020s added data trusts, data cooperatives, data unions, and EU Data Act proposals — institutional experiments in data governance. Machine learning's data hunger made data's economic properties a first-order question for AI economics (domain 229).

## 3. Core Concepts and Terminology

- **Data as factor of production**: data as an input into production — used for prediction, targeting, recommendation, and algorithmic decision-making — alongside capital and labor.
- **Non-rivalry**: one user's data can be used by multiple producers simultaneously without depletion — the defining economic property distinguishing data from conventional goods.
- **Increasing returns**: more data improves algorithms, which attract more users, which generate more data — the "data flywheel" or "data network effect."
- **Privacy externality**: one person's data use imposes costs on others (discrimination, manipulation, surveillance) not borne by the data user.
- **Data valuation**: methods for pricing data — cost-based, market-based, income-based (productivity), and Shapley-value (marginal contribution) approaches.
- **Data market**: a mechanism for exchanging data — exchanges, brokers, trusts, or direct licensing.
- **Consent and notice-and-choice**: the dominant legal framework for data collection — criticized as ineffective.
- **Data portability**: the right to move one's data between services — a competition policy tool.
- **Data trust**: an institution holding data in trust for a defined beneficiary, licensing it under conditions.
- **Data union/cooperative**: collective bargaining by data producers for data value.
- **Information asymmetry in data markets**: buyers cannot observe data quality before purchase — the "lemons" problem applied to data.
- **Differential privacy**: a technical framework providing formal privacy guarantees while preserving statistical utility.

## 4. Philosophical/Methodological Foundations

Data economics draws on public economics (data as a public good with externalities), information economics (asymmetric information, mechanism design), industrial organization (data as a competitive asset), and law (property rights, privacy, competition). The central theoretical puzzle is whether data markets can be efficient given three properties: non-rivalry (suggesting near-zero marginal cost and hence under-provision via pricing), increasing returns (suggesting concentration and winner-take-most), and externalities (suggesting both under- and over-provision).

Two normative frameworks compete. The **commodity view** treats data as a tradeable asset — property rights, markets, and pricing allocate it efficiently. The **rights view** treats personal data as fundamentally different — a matter of autonomy, dignity, and consent rather than commerce. GDPR embodies the rights view; data markets and data trusts attempt to reconcile them.

Methodologically, the field struggles with measurement: data's value is often realized indirectly (through improved products, ad targeting, or algorithmic performance) rather than through market prices, making valuation inherently model-dependent. The counterfactual problem — what would the firm have earned without this data? — is the central identification challenge.

## 5. Mathematical and Statistical Foundations

**Non-rivalry and cost structure.** Data has high fixed collection cost $F$ (infrastructure, sensors, consent infrastructure) and near-zero marginal cost of use — $mc \approx 0$ for additional copies or queries, though marginal *usefulness* declines with redundancy. Average cost $AC(n) = F/n + mc \to mc$ — the same increasing-returns structure as digital goods, generating concentration incentives.

**Data as input.** Production takes the form $Y = F(K, L, D)$ where $D$ is data. Under Cobb–Douglas or CES aggregation, the marginal product of data is

$$\frac{\partial Y}{\partial D} = \alpha_D \frac{Y}{D}$$

under Cobb–Douglas. The returns to data depend on whether $D$ is rival (one firm's use depletes another's) or non-rival (congestion-free sharing). Empirical estimates of $\alpha_D$ vary widely.

**Privacy–utility tradeoff.** A data collector chooses precision $\tau$ of information extracted; the data subject bears privacy cost $C(\tau)$ increasing in $\tau$. The efficient precision equates marginal utility of information to marginal privacy cost:

$$\frac{\partial U}{\partial \tau} = C'(\tau).$$

Differential privacy formalizes this: adding calibrated noise $\epsilon$ bounds information leakage while preserving aggregate utility — the privacy-loss parameter $\epsilon$ trades off privacy against accuracy.

**Data valuation — Shapley value.** For a dataset $D = \{d_1,...,d_n\}$ and a prediction model with performance $v(S)$ on subset $S$, the Shapley value of datum $i$ is

$$\phi_i = \sum_{S \subseteq D \setminus \{i\}} \frac{|S|!(n-|S|-1)!}{n!}\big[v(S \cup \{i\}) - v(S)\big],$$

the average marginal contribution across all subsets — a principled but computationally expensive valuation method.

**Information asymmetry.** In a data market, seller knows quality $q \in \{H,L\}$; buyer observes only a signal. Under Akerlof's logic, if buyers cannot distinguish quality, the market collapses to lemons — only low-quality data trades. Institutions (certification, escrow, reputation, data trusts) attempt to restore separation.

## 6. Core Principles

1. **Data is non-rival.** One firm's data use does not deplete another's — efficient marginal price is near zero, creating under-provision via pricing and over-provision via extraction.
2. **Data has increasing returns.** More data → better algorithms → more users → more data — the flywheel gives data-rich firms durable advantages.
3. **Privacy is an externality.** Data use imposes costs (discrimination, manipulation, surveillance) on data subjects not captured in market prices — justifying regulation beyond market solutions.
4. **Valuation is counterfactual.** Data's value is what it enables, not what it costs — all valuation methods are model-dependent.
5. **Information asymmetry is pervasive.** Buyers cannot verify data quality; sellers have incentives to misrepresent — markets for data are lemons-prone.
6. **Consent is necessary but insufficient.** Notice-and-choice fails when choices are uninformed, coerced, or meaningless — privacy requires institutional design beyond individual consent.
7. **Portability and interoperability reduce lock-in.** Data portability lets users move data between services — a competition remedy for data-driven network effects.
8. **Institutional design matters more than pricing.** Whether data markets work depends on governance — trusts, cooperatives, audits — more than on price mechanisms alone.

## 7. Foundational Theories

- **Arrow's information paradox** (1962): information's public-good properties — the foundational puzzle for data economics.
- **Varian's data-as-input** (2010): data as a non-rival factor of production with increasing returns.
- **Farboodi–Veldkamp** (2021): the macroeconomics of the data economy — data as a source of aggregate increasing returns and potential stagnation.
- **Acemoglu–Makhdoumi–Malekian–Ozdaglar privacy economics**: the privacy-utility tradeoff in data markets — when privacy regulation improves welfare.
- **Akerlof's lemons applied to data**: information asymmetry in data markets — why certification and institutions matter.
- **Shapley value for data valuation**: principled marginal-contribution pricing.
- **Differential privacy** (Dwork et al.): formal privacy guarantees — the technical foundation for privacy-preserving data use.
- **Data trusts and cooperatives**: institutional experiments — fiduciary governance of data for beneficiaries.
- **Zuboff's surveillance capitalism**: the critical account — data extraction as a new form of capital accumulation.
- **GDPR and data protection law**: the rights-based regulatory framework.

## 8. Advanced/Contemporary Developments

- **Data markets and exchanges**: emerging platforms for data trading — Snowflake Data Marketplace, AWS Data Exchange — though liquidity remains limited.
- **Data trusts**: institutional experiments (e.g., Sidewalk Labs Toronto failure; Gaia-X EU initiative; various health-data trusts) — fiduciary data governance.
- **Data unions and cooperatives**: collective bargaining by data producers — the "data labor" movement.
- **Data Act and data spaces**: EU regulatory frameworks for data sharing — sectoral data spaces, interoperability requirements.
- **Differential privacy deployment**: Apple, Google, U.S. Census Bureau — formal privacy in production systems.
- **Synthetic data**: generative models producing privacy-preserving data substitutes — a potential market solution to the privacy–utility tradeoff.
- **Data valuation in AI**: Shapley-value and influence-function methods for pricing training data — the "data dividends" question.
- **Data dividends and data dividends proposals**: compensating individuals for data value — politically contested and technically unresolved.

## 9. Models, Assumptions, Frameworks

### 9.1 Data as a non-rival input

Production $Y = F(K,L,D)$ with $D$ non-rival — one firm's use does not deplete another's. Under Cobb–Douglas $Y = A K^\alpha L^\beta D^\gamma$, the marginal product of data is $\gamma Y/D$. Because $D$ is non-rival, the social value of data exceeds its private value — a firm captures only its own marginal product while its data use may have spillover benefits (or costs) for others. This wedge — between private and social returns — is the formal statement of why data markets may under- or over-provide.

### 9.2 Privacy–utility tradeoff

A data collector extracts information at precision $\tau$; the data subject's privacy cost is $C(\tau)$, increasing and convex ($C'>0$, $C''>0$). The efficient precision maximizes

$$\max_\tau \; U(\tau) - C(\tau)$$

where $U(\tau)$ is the utility of information (targeting, prediction). FOC: $U'(\tau) = C'(\tau)$. Private equilibrium extracts $\tau^p$ where $U'(\tau^p) = 0$ — typically higher than social optimum because the collector ignores privacy costs. Regulation (GDPR, differential privacy) caps $\tau$ or adds noise, moving toward the social optimum. Whether this improves welfare depends on whether privacy costs are real and whether the information's social value is high.

### 9.3 Data market with adverse selection

Seller has data of quality $q \in \{H,L\}$, $\Pr(H)=\pi_0$, cost $c$. Buyer values high-quality data at $v_H$ and low-quality at $v_L < c$ (low-quality data is worthless). Without certification, the buyer's willingness to pay averages $\pi_0 v_H + (1-\pi_0)v_L$. If this average is below $c$, only low-quality data is offered — the lemons collapse. Certification (audits, escrow, reputation) can restore separation: a certifying intermediary reveals quality at cost $k$, enabling efficient trade when $k < $ gains from trade.

### 9.4 Shapley-value data pricing

For dataset $D$ and model performance $v(S)$, the Shapley value $\phi_i$ (§5) allocates total value to individual data points by marginal contribution. Properties: efficiency ($\sum \phi_i = v(D) - v(\emptyset)$), symmetry, dummy (zero contribution → zero value), additivity. Computation is exponential in $n$; approximations (Monte Carlo, permutation sampling, influence functions) make it feasible for large datasets. Shapley pricing is the leading candidate for "data dividends" — compensating individuals for their data's marginal contribution.

## 10. Formal Derivations

### 10.1 Marginal product of data under Cobb–Douglas

$Y = A K^\alpha L^\beta D^\gamma$ with $\alpha+\beta+\gamma=1$ (constant returns). Then

$$\frac{\partial Y}{\partial D} = \gamma A K^\alpha L^\beta D^{\gamma-1} = \gamma \frac{Y}{D}.$$

The marginal revenue product of data is $P \cdot \gamma Y/D$; competitive firms equate this to data cost $c_D$:

$$c_D = P \gamma \frac{Y}{D} \quad\Rightarrow\quad D = \frac{\gamma P Y}{c_D}.$$

Because $D$ is non-rival, $c_D$ should reflect only the marginal cost of use (near zero) rather than collection cost — but collection cost is high and fixed, creating the under-provision/over-concentration tension.

### 10.2 Privacy cost and efficient precision

Privacy cost $C(\tau) = \frac{\kappa}{2}\tau^2$ (convex). Information utility $U(\tau) = u\tau - \frac{v}{2}\tau^2$. Social optimum: $U' = C'$ → $u - v\tau = \kappa\tau$ → $\tau^* = u/(v+\kappa)$. Private optimum (collector ignores privacy cost): $U'=0$ → $\tau^p = u/v$. Since $\tau^p > \tau^*$ whenever $\kappa>0$, the private equilibrium over-extracts information — the formal statement of the privacy externality.

### 10.3 Akerlof lemons for data

Values: high-quality data worth $v_H$ to buyer, low-quality worth $v_L=0$; cost of producing high-quality $c_H < v_H$, low-quality $c_L < c_H$. Without signals, buyer's expected value is $\pi_0 v_H$. Trade occurs iff $\pi_0 v_H \ge c_H$; otherwise only low-quality offered at price approaching $c_L$, and if $v_L < c_L$ no trade occurs — market collapse. Certification at cost $k$ restores trade iff $v_H - c_H - k > 0$ for high-quality — the value of certification equals the gains from trade it enables.

### 10.4 Shapley value computation

For $n$ data points, exact Shapley requires $2^n$ subset evaluations — infeasible beyond $n\approx 20$. Monte Carlo approximation: sample random permutations $\pi$, compute marginal contribution of each point when added, average over permutations. Converges at rate $O(1/\sqrt{m})$ in $m$ samples — feasible for large $n$ with enough compute. Alternative: influence functions (Koh–Liang) approximate marginal contribution via gradients — computationally cheap but less principled.

## 11. Empirical Evidence

- **Data value**: estimates attributing 10–20% of GDP to data in advanced economies are model-dependent and contested; firm-level studies show data-intensive firms (Google, Meta, Amazon) have durable advantages consistent with increasing returns.
- **Privacy costs**: experiments (Acquisti et al.; Grossklags et al.) show consumers' privacy valuations are context-dependent and often inconsistent with their stated preferences — "privacy paradox."
- **Data markets**: liquidity remains limited — most data exchange is intra-firm or via cloud marketplaces; arm's-length data trading is rare.
- **Differential privacy**: deployed by Apple (iOS telemetry), Google (RAPPOR), U.S. Census (2020) — evidence that formal privacy is technically feasible at scale.
- **Data breaches**: IBM Cost of a Data Breach reports put average costs in the millions per incident — evidence that privacy failures have real economic costs.
- **Data dividends**: proposals remain politically contested; no jurisdiction has implemented individual data compensation at scale.
- **Portability effects**: GDPR data-portability rights have had limited competitive effect so far — switching costs remain high.

## 12. Research Methods and Measurement

- **Structural models**: estimating data's marginal product in production; counterfactual data-value estimation.
- **Natural experiments**: data breaches, regulatory changes (GDPR), platform entry/exit.
- **Field experiments**: privacy valuation experiments; consent-interface studies.
- **Shapley and influence-function methods**: data valuation for ML models.
- **Measurement challenges**: data's indirect value; privacy costs unpriced; counterfactual identification; the gap between stated and revealed privacy preferences.

## 13. Historical Case Studies

- **Cambridge Analytica (2018)**: Facebook data harvested for political targeting — the scandal that catalyzed GDPR enforcement and the privacy debate.
- **GDPR implementation (2018–present)**: the rights-based regulatory experiment — effects on innovation, compliance costs, and data flows remain debated.
- **Apple differential privacy (2016)**: formal privacy deployed at consumer scale — the technical feasibility proof.
- **U.S. Census differential privacy (2020)**: privacy-preserving official statistics at national scale.
- **Sidewalk Labs Toronto (2017–2020)**: the failed smart-city data trust — evidence that data governance faces legitimacy and consent barriers.
- **Data broker industry**: Acxiom, LexisNexis, Oracle — the largely invisible market for personal data.
- **EU Data Act (2023)**: the regulatory framework for data sharing and portability — the institutional response to data concentration.

## 14. Contemporary Applications

- **Privacy regulation**: GDPR, CCPA, sectoral rules — balancing privacy externalities against innovation.
- **Competition policy**: data portability, interoperability, merger review of data-rich firms.
- **AI training data**: licensing, Shapley-value compensation, synthetic data — the data inputs to foundation models.
- **Public data**: open government data as a public good; data trusts for health and mobility data.
- **Corporate data strategy**: data monetization, first-party data strategies post-cookie deprecation.

## 15. Institutions, Policies, Real-World Systems

- **Regulators**: data protection authorities (EU DPAs, FTC, state AGs); competition authorities.
- **Data brokers**: Acxiom, LexisNexis, Oracle, Experian — the intermediaries of personal data.
- **Cloud data marketplaces**: AWS Data Exchange, Snowflake Marketplace, Databricks — emerging exchange infrastructure.
- **Data trusts and cooperatives**: institutional experiments in fiduciary data governance.
- **Standards bodies**: W3C (privacy standards), IEEE — technical governance.
- **International frameworks**: GDPR adequacy decisions, OECD data principles, UN data governance.
- **Civil society**: privacy advocates (EFF, ACLU), data-rights organizations, algorithmic-accountability groups.

## 16. Competing Schools and Disagreements

- **Commodity vs. rights view**: data as tradeable asset vs. personal data as a fundamental right.
- **Market vs. regulatory allocation**: efficient data markets vs. regulation as necessary correction.
- **Privacy paradox**: consumers say they value privacy but behave otherwise — is privacy preference real or constructed?
- **Data dividends feasibility**: individual compensation for data value vs. practical and ethical impossibility.
- **Open vs. proprietary data**: open data as public good vs. proprietary data as competitive asset.
- **Consent sufficiency**: notice-and-choice as adequate vs. fundamentally broken.
- **Data trusts efficacy**: fiduciary governance as solution vs. unproven institutional experiment.
- **Synthetic data promise**: privacy-preserving substitutes vs. fidelity and bias concerns.

## 17. Limitations, Criticisms, Open Problems

- **Valuation model-dependence**: all data-value estimates are counterfactual and model-dependent.
- **Privacy paradox**: stated vs. revealed preferences diverge — welfare analysis is ambiguous.
- **Market failure persistence**: data markets remain thin despite theoretical case for exchange.
- **Institutional unproven**: data trusts, cooperatives, dividends are experiments without established efficacy.
- **Measurement gaps**: privacy costs unpriced; data externalities unmeasured; counterfactual identification hard.
- **Open problems**: efficient data-market design; data valuation standards; privacy-preserving computation economics; data governance for AI training; global data-governance frameworks.

## 18. Interdisciplinary Connections

- **Public economics**: public goods, externalities, regulation.
- **Information economics**: asymmetric information, mechanism design, signaling.
- **Industrial organization**: data as competitive asset, market structure.
- **Law**: property rights, privacy, competition, contract.
- **Computer science**: differential privacy, synthetic data, secure computation.
- **Sociology**: surveillance, data labor, digital inequality.
- **Political science**: data governance, democratic accountability.
- **Ethics**: autonomy, dignity, consent, surveillance.

## 19. Future Research

- **Data market design**: mechanisms for efficient data exchange under privacy constraints.
- **Data valuation standards**: principled methods for pricing data in AI and elsewhere.
- **Privacy-preserving computation economics**: homomorphic encryption, federated learning, synthetic data — the economics of technical privacy.
- **Data governance institutions**: evaluating trusts, cooperatives, unions, dividends.
- **Data and inequality**: how data ownership and access distribute gains and losses.
- **Global data governance**: cross-border data flows, adequacy, sovereignty.
- **AI data economics**: training-data markets, licensing, Shapley compensation, synthetic data supply.

## 20. Synthesis

Data economics is the study of data as an economic object — non-rival, increasing-returns, privacy-externality-laden, and hard to value. Its central puzzle is whether markets can efficiently allocate a good that is simultaneously a public good (non-rival), a competitive asset (increasing returns), and a source of externalities (privacy). The theoretical results are clear: private equilibrium over-extracts information relative to social optimum; adverse selection threatens data markets without certification; and Shapley-value methods provide principled valuation. The empirical record shows data's value is real but concentrated — data-rich firms dominate — while data markets remain thin and privacy regulation's effects are contested.

The field's unresolved questions concern institutional design more than price theory: whether data trusts, cooperatives, or dividends can capture data's value for society; whether differential privacy and synthetic data resolve the privacy–utility tradeoff; and whether portability and interoperability can contest data-driven concentration. As AI makes data the critical input to the economy's most valuable technologies, data economics will remain central — not just as a market-design problem but as a question of who owns, controls, and benefits from the information that increasingly runs the economy.
