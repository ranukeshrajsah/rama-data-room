---
domain_id: 71
title: Input-Output Analysis
department: Computational Economics
status: DRAFT COMPLETE
agent: econometrics-research-agent
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/08_COMPUTATIONAL_ECONOMICS/71_input-output-analysis.md
document_type: document
last_reviewed: 2026-11-24
---

# Input-Output Analysis

## 1. Definition, Scope, and Boundaries

Input-output analysis traces the flows of goods and services between sectors of an economy — how production in one sector depends on inputs from other sectors. This treatise covers the Leontief input-output framework, the technical coefficients matrix, the Leontief inverse, and applications (impact analysis, multiplier analysis, supply chain analysis, environmental accounting). It does not cover general equilibrium models (file 67) or social accounting matrices (file 72) though it uses similar data. The central insight is that economies are networks of interdependent sectors — a shock in one sector propagates through the network.

## 2. Historical Origins

Input-output analysis was developed by Wassily Leontief (1936, Nobel Prize 1973) — the first empirical implementation for the US economy. Leontief's insight was that production requires inputs from other sectors — the economy is a circular flow, not a one-way chain. The framework was extended by Miller, Blair, and others in the 1960s–80s. The 1990s–2000s saw the proliferation of global input-output tables (WIOD, EORA, OECD ICIO) and the integration with environmental accounting (carbon footprints). Today, input-output analysis is standard for impact analysis, supply chain analysis, and environmental accounting.

## 3. Core Concepts and Terminology

Input-output table; technical coefficients matrix (A); Leontief inverse (I−A)⁻¹; direct requirements; total requirements; multipliers (output, income, employment); supply chain; backward/forward linkages; impact analysis; environmental input-output (EEIO); carbon footprint; value added; intermediate consumption; final demand; gross output.

## 4. Philosophical and Methodological Foundations

Input-output analysis rests on the **fixed-coefficient assumption**: production requires fixed proportions of inputs — no substitution between inputs. This is a strong assumption — in reality, firms can substitute between inputs when prices change.

Two philosophical tensions:
- **Fixed coefficients vs. substitution:** whether production requires fixed input proportions or allows substitution.
- **Partial vs. general equilibrium:** input-output analysis is a reduced-form method — it doesn't model price adjustments or substitution.

Input-output analysis also embodies the **network perspective**: the economy is a network of interdependent sectors — shocks propagate through the network.

## 5. Mathematical and Statistical Foundations

**Input-output table:** a matrix Z where Z_ij is the flow of good i to sector j. Row sums give total output of i; column sums give total input to j.

**Technical coefficients matrix:** A_ij = Z_ij / X_j, where X_j is total output of sector j — the proportion of input i needed per unit of output j.

**Leontief inverse:** L = (I − A)⁻¹ — captures total requirements including indirect effects. L_ij is the total output of sector i needed to produce one unit of final demand for sector j.

**Output multipliers:** column sums of L — total output generated per unit of final demand.

**Income multipliers:** value added coefficients × output multipliers — income generated per unit of final demand.

**Employment multipliers:** employment coefficients × output multipliers — jobs generated per unit of final demand.

**Environmental input-output:** extend A matrix with emissions coefficients — carbon footprint = emissions per unit of final demand × Leontief inverse.

## 6. Core Principles

1. **Fixed coefficients:** production requires fixed input proportions — no substitution.
2. **Leontief inverse captures total effects:** direct + indirect + induced effects through the network.
3. **Multipliers measure impact:** output, income, employment multipliers quantify economic impact.
4. **Supply chains matter:** shocks propagate through the network — disruptions in one sector affect others.
5. **Environmental accounting:** input-output analysis extends to environmental impacts — carbon footprints, water use.

## 7. Foundational Theories

- **Leontief's input-output framework (1936):** the foundational theory — Nobel Prize 1973.
- **Fixed-coefficient production:** production requires fixed input proportions.
- **Leontief inverse:** captures total requirements including indirect effects.
- **Multiplier analysis:** measures economic impact of final demand changes.
- **Environmental input-output:** extends the framework to environmental accounting.
- **Global input-output tables:** WIOD, EORA, OECD ICIO — trace global supply chains.

## 8. Advanced and Contemporary Developments

- **Environmental input-output (EEIO):** carbon footprints, water footprints — environmental accounting.
- **Global input-output tables:** WIOD, EORA, OECD ICIO — trace global supply chains.
- **Dynamic input-output:** capital accumulation, technological change — dynamic extensions.
- **Regional input-output:** subnational input-output tables — regional impact analysis.
- **Firm-level input-output:** firm-level supply chains — micro-level analysis.
- **Big data input-output:** using transaction data, customs data — more granular supply chains.
- **Machine learning input-output:** ML for estimating missing coefficients — filling data gaps.

## 9. Models, Assumptions, and Frameworks

The **basic input-output model** assumes: fixed coefficients; linear production; no substitution; no price adjustments.

The **environmental input-output model** adds: emissions coefficients; environmental impacts per unit of output.

The **dynamic input-output model** adds: capital accumulation; technological change; time dimension.

The **regional input-output model** adds: regional breakdown; inter-regional trade.

The **global input-output model** adds: international trade; global supply chains.

## 10. Formal Derivations

**Technical coefficients:** A_ij = Z_ij / X_j — input i per unit of output j.

**Leontief inverse:** L = (I − A)⁻¹ = I + A + A² + A³ + … — captures total requirements including all rounds of indirect effects.

**Output equation:** X = AX + F → X = (I − A)⁻¹F = LF, where F is final demand vector.

**Output multipliers:** column sums of L — total output per unit of final demand.

**Income multipliers:** V·L, where V is value added coefficients — income per unit of final demand.

**Employment multipliers:** E·L, where E is employment coefficients — jobs per unit of final demand.

**Environmental impact:** E = S·L·F, where S is emissions per unit of output — total emissions from final demand.

**Backward vs. forward linkages:** backward linkages measure dependence on upstream suppliers (column sums of A); forward linkages measure dependence on downstream buyers (row sums of A) — key indicators of sectoral importance in development economics.

**Hypothetical extraction method (HEM):** removes a sector and measures the output loss — a measure of sectoral importance that accounts for substitution possibilities, addressing the fixed-coefficient limitation.

## 11. Empirical Evidence

Input-output analysis is validated through: (i) comparison with national accounts; (ii) sensitivity analysis; (iii) cross-validation with alternative methods. Evidence on accuracy: input-output tables are based on real data but fixed coefficients are a strong assumption — substitution is ignored, so impact estimates are likely overstated for large shocks. Evidence on supply chains: input-output analysis successfully traces supply chain dependencies — COVID-19 supply chain disruptions were analyzed using input-output methods, revealing that a shock in one sector propagates widely through the network. Environmental input-output (EEIO) models have been validated against direct emissions measurements and used for corporate carbon accounting — though they inherit the same fixed-coefficient limitations.

## 12. Research Methods and Measurement

Input-output analysis requires: (i) data (input-output tables, national accounts); (ii) construction of technical coefficients matrix; (iii) computation of Leontief inverse; (iv) multiplier analysis; (v) impact analysis. Data sources: national statistical offices, OECD, WIOD, EORA. Key challenges: data availability, fixed coefficient assumption, and the gap between model and reality. A practical detail: the Leontief inverse is computed as a matrix inverse — for large tables (hundreds of sectors), sparse-matrix methods are essential since the technical coefficients matrix is sparse.

## 13. Historical Case Studies

- **Leontief's US input-output table (1936):** first empirical implementation — Nobel Prize 1973.
- **Miller–Blair textbook (1969):** standardized input-output methodology.
- **GTAP input-output (1990s):** global trade input-output — standard for trade analysis.
- **WIOD (2010s):** World Input-Output Database — global supply chain analysis.
- **COVID-19 supply chain analysis:** input-output methods used to analyze pandemic disruptions.
- **Carbon footprint accounting:** EEIO models used for corporate and national carbon accounting — e.g., estimating embodied emissions in trade.

## 14. Contemporary Applications

Input-output analysis is used for: impact analysis (policy, projects, events), supply chain analysis (dependencies, vulnerabilities), environmental accounting (carbon footprints, water use), trade analysis (embodied emissions, value chains), and regional analysis (economic impact). Modern extensions: environmental input-output, global input-output, and big data input-output. Concrete applications include estimating the carbon footprint of consumption (household carbon accounting), analyzing semiconductor supply chain vulnerabilities, and measuring the economic impact of natural disasters and infrastructure projects. The method's transparency — every number traces to a documented transaction flow — is its enduring strength.

## 15. Institutions, Policies, and Real-World Systems

National statistical offices produce input-output tables. International organizations (OECD, WIOD, EORA) maintain global input-output databases. Governments use input-output for policy analysis. Academic research uses input-output for structural analysis. The proliferation of open-source tools has democratized input-output analysis.

## 16. Competing Schools and Disagreements

- **Fixed vs. flexible coefficients:** whether to assume fixed input proportions or allow substitution.
- **Partial vs. general equilibrium:** whether to use input-output (reduced-form) or CGE (general equilibrium).
- **Static vs. dynamic:** whether to model static relationships or dynamic adjustment.
- **National vs. global:** whether to use national or global input-output tables.
- **Environmental vs. economic:** whether to focus on economic or environmental impacts.
- **Fixed coefficients vs. substitution:** whether to assume fixed input proportions or allow substitution — the fundamental methodological choice.
- **Aggregation level:** whether to use detailed (hundreds of sectors) or aggregated (tens of sectors) tables — detail improves accuracy but requires more data.

## 17. Limitations, Criticisms, and Open Problems

- **Fixed coefficients:** no substitution between inputs — strong assumption.
- **No price adjustments:** input-output analysis doesn't model price changes.
- **Data limitations:** input-output tables are available for some countries/years only.
- **Aggregation:** sectoral aggregation may miss important details.
- **Open problems:** flexible coefficients; dynamic input-output; big data input-output; uncertainty quantification; integration with CGE; firm-level supply chain analysis; and real-time input-output (using transaction data for current-period tables).

## 18. Interdisciplinary Connections

Input-output connects to economics (general equilibrium, trade theory, development economics), environmental science (carbon accounting, ecological economics, lifecycle assessment), operations research (supply chain management, network analysis), and computer science (network analysis, sparse matrix computation). Social accounting matrices connect to national accounts and input-output statistics; environmental extensions connect to industrial ecology. The Leontief inverse connects to matrix analysis and to the theory of productive networks.

## 19. Future Research

Frontiers: flexible coefficients; dynamic input-output; big data input-output (transaction data, customs data); environmental input-output; global input-output; uncertainty quantification; and integration with CGE. The input-output paradigm continues to evolve — increasingly granular, dynamic, and environmentally integrated.

A further frontier is the **integration of input-output analysis with environmental and social accounting**: environmental input-output (EEIO) models extend the framework to carbon footprints, water use, and land use — enabling consumption-based environmental accounting and corporate supply-chain emissions reporting. Social input-output extends to household production and unpaid work. The method's transparency — every number traces to a documented transaction flow — makes it the standard tool for environmental footprinting despite its fixed-coefficient limitations. Another frontier is **dynamic and stochastic input-output**: adding capital accumulation, technological change, and uncertainty to capture adjustment dynamics that static tables miss.

The Leontief framework's mathematical structure deserves emphasis because it explains both its power and its limitations. The technical coefficients matrix A encodes direct input requirements; the Leontief inverse L = (I−A)⁻¹ expands as I + A + A² + A³ + …, where the k-th power A^k captures requirements propagated through k rounds of production — the geometric series interpretation makes explicit that total requirements sum an infinite chain of direct and indirect demands. Convergence of this series requires the spectral radius of A to be less than one — economically, that the economy is productive (output exceeds intermediate inputs). When A is estimated from survey data with measurement error, the inverse can amplify errors multiplicatively, which is why practitioners report sensitivity to coefficient uncertainty. Extensions relax the fixed-coefficient assumption in different ways: the hypothetical extraction method allows substitution by removing a sector and recomputing equilibrium; dynamic input-output adds capital stocks and time lags; and stochastic input-output propagates coefficient uncertainty through Monte Carlo simulation. Each extension trades the transparency of the original framework for realism — the same trade-off that runs through all of computational economics.

The input-output framework's practical implementation reveals why it remains indispensable despite its simplifying assumptions. The technical coefficients matrix A is estimated from supply-use tables or directly from survey data — each coefficient A_ij = Z_ij/X_j represents the proportion of sector j's output that comes from sector i. The Leontief inverse L = (I−A)⁻¹ is then computed by matrix inversion — for large tables (hundreds of sectors), sparse-matrix methods are essential since A is sparse. The resulting multipliers — output, income, employment — measure the total impact of a change in final demand, including all rounds of indirect effects. The method's transparency is its enduring strength: every number traces to a documented transaction flow, and the propagation mechanism is explicit in the matrix algebra. Its limitations — fixed coefficients, no substitution, no price adjustment — mean that results are best interpreted as first-order approximations valid for small shocks, not as precise predictions for large policy changes.

A practical note on input-output practice is worth adding: the workflow typically involves data assembly (input-output tables, national accounts), construction of technical coefficients matrix A, computation of Leontief inverse L = (I−A)⁻¹, multiplier analysis (output, income, employment), and impact analysis (policy, projects). Software like R's io package and Python's pandas handle the matrix algebra. The key methodological choice is the level of sectoral detail — detailed tables (hundreds of sectors) capture sectoral specificity but require more data; aggregated tables (tens of sectors) are more robust but miss detail. The choice of valuation — basic prices vs. purchasers' prices — affects results. These choices are not merely technical; they determine what the analysis can and cannot capture.

## Extended Analysis — Extensions and Limitations

### Supply-Chain Linkages and Network Effects

Modern input-output analysis extends beyond the simple Leontief inverse to incorporate supply-chain networks, where disruptions propagate through the economy via intermediate-input linkages. Acemoglu et al. (2012) showed that the structure of production networks — the pattern of input-output connections — determines how idiosyncratic shocks aggregate into macroeconomic fluctuations. A shock to a highly central sector (energy, finance, transportation) can have disproportionate macroeconomic effects; a shock to a peripheral sector may have negligible impact. The 2011 Tohoku earthquake and tsunami provided a natural experiment: the disruption to Japanese semiconductor and auto parts suppliers propagated through global supply chains, halting production at firms with no direct exposure to the disaster. The COVID-19 pandemic further demonstrated the fragility of just-in-time supply chains optimized for efficiency rather than resilience.

### Environmental and Social Extensions

Traditional input-output tables capture monetary flows but not environmental externalities or social welfare. Environmentally extended input-output (EEIO) analysis multiplies the Leontief inverse by emission coefficients to estimate the embodied carbon, water, and other environmental impacts of final demand. This has become essential for corporate carbon accounting and for estimating the carbon footprint of consumption (the "consumer responsibility" debate). Social accounting matrices extend the framework to include household accounts, government accounts, and capital accounts, providing a comprehensive picture of the circular flow. The System of National Accounts (SNA) is the international standard for these matrices, though it has been criticized for excluding non-market activities (household production, ecosystem services) and for treating natural capital as a free input rather than a depreciating asset.

### Dynamic and Spatial Extensions

Static input-output analysis captures a single period's interdependencies; dynamic input-output models incorporate capital accumulation and intertemporal linkages, showing how investment today affects future production possibilities. Spatial input-output models extend the framework to multiple regions, capturing interregional trade and the spatial distribution of economic activity. These extensions are essential for analyzing regional development, infrastructure investment, and the spatial distribution of environmental impacts. The World Input-Output Database (WIOD) and the OECD's Inter-Country Input-Output (ICIO) tables provide the data infrastructure for these analyses, enabling researchers to trace value chains across countries and estimate the domestic value-added content of exports — a key measure for understanding global value chains and trade policy.

### Limitations and the Case for CGE Models

Input-output analysis assumes fixed coefficients (no substitution between inputs) and linear technology (constant returns to scale), which are reasonable approximations for short-run analysis but restrictive for long-run policy evaluation. Computable general equilibrium (CGE) models relax these assumptions by incorporating substitution elasticities, optimizing behavior, and price adjustments. The choice between IO and CGE depends on the question: IO is appropriate for short-run impact analysis (the effect of a demand shock on sectoral output) where prices and technology are assumed fixed; CGE is appropriate for long-run policy evaluation (the effect of a tariff on trade and welfare) where agents re-optimize. The practical implication is that IO and CGE are complementary tools, not substitutes — IO provides the accounting framework, CGE provides the behavioral model.

### Policy Applications and Controversies

Input-output analysis has been used to evaluate the economic impact of major events (natural disasters, pandemics, infrastructure projects) and to design industrial policy. The controversy is over whether IO multipliers overstate the true economic impact: the "multiplier effect" of government spending is often estimated by applying IO multipliers to the direct spending, but this ignores crowding-out (the displacement of private investment), leakages (spending that flows abroad or to savings), and the opportunity cost of the resources used. The modern literature has developed "effective multipliers" that account for these factors, often finding that the true multiplier is a fraction of the IO estimate. The debate mirrors the broader controversy over fiscal stimulus: Keynesians argue for large multipliers in recessions; classical economists argue for small multipliers due to crowding-out and Ricardian effects.
## 20. Synthesis

Input-output analysis is the discipline of tracing the flows of goods and services between sectors — how production in one sector depends on inputs from other sectors. Its central contribution is the recognition that economies are networks of interdependent sectors — shocks propagate through the network. Its central limitation is the fixed-coefficient assumption — no substitution between inputs, no price adjustments. The modern input-output practitioner's craft lies in using appropriate data, computing multipliers carefully, interpreting results cautiously, and recognizing that input-output analysis is a reduced-form method — all results require interpretation and validation. Its comparative advantage is transparency: the Leontief inverse makes the propagation mechanism explicit, which is why it remains the standard tool for impact analysis despite its simplifying assumptions.
