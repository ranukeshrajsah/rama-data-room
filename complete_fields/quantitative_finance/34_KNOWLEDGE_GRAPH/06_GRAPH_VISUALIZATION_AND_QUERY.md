---
title: "Graph Visualization & Query Examples"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/34_KNOWLEDGE_GRAPH/06_GRAPH_VISUALIZATION_AND_QUERY.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Mermaid visualizations of major corpus subgraphs and practical query examples in Cypher (Neo4j/NetworkX) and Gremlin (Amazon Neptune/TinkerPop)."
---
# Graph Visualization & Query Examples

**Status:** Deep (first pass)
**Scope:** Mermaid visualizations of major corpus subgraphs and practical query examples in Cypher (Neo4j/NetworkX) and Gremlin (Amazon Neptune/TinkerPop).

---

## 1. Major Subgraph Visualizations

### 1.1 Derivatives Pricing Model Family

```mermaid
graph TD
    subgraph Foundations
        GBM[Geometric Brownian Motion]
        Ito[Ito Calculus]
        NA[No-Arbitrage]
    end
    subgraph Equity_Derivatives
        BS[Black-Scholes]
        Heston[Heston]
        SABR[SABR]
        LV[Local Volatility]
        JD[Jump Diffusion]
    end
    subgraph Rates_Derivatives
        HW[Hull-White]
        HJM[Heath-Jarrow-Morton]
        LMM[LIBOR Market Model]
        B76[Black-76]
    end
    subgraph Credit_Derivatives
        Merton[Merton Structural]
        RF[Reduced-Form]
        CDS[CDS Pricing]
    end
    subgraph Methods
        MC[Monte Carlo]
        FD[Finite Difference]
        FT[Fourier Transform]
        PDE[PDE Solvers]
        TREE[Binomial Trees]
    end
    GBM --> BS & Heston & SABR & LV & JD & HW & HJM & Merton
    Ito --> BS & Heston & SABR & LV & JD
    NA --> BS & Heston & SABR & LV & JD & HW & HJM & Merton & RF
    BS --> Heston & SABR & LV & JD & B76 & GarmanKohlhagen[Garman-Kohlhagen]
    HW --> HJM --> LMM
    B76 --> CapsFloors[Caps & Floors]
    Merton --> RF --> CDS
    MC --> AmericanOpt[American Options]
    FD --> AmericanOpt
    FT --> Exotic[Exotic Options]
    PDE --> AllModels[All Continuous Models]
    TREE --> AmericanOpt
```

### 1.2 Risk Management Stack

```mermaid
graph TD
    subgraph Risk_Types
        MR[Market Risk]
        CR[Credit Risk]
        LR[Liquidity Risk]
        OR[Operational Risk]
        IR[Interest Rate Risk]
        FR[FX Risk]
        CR2[Commodity Risk]
    end
    subgraph Measurement
        VaR[Value at Risk]
        ES[Expected Shortfall]
        StressedVaR[Stressed VaR]
        Sens[Greeks/Scenario]
        Duration[Duration/Convexity]
        PVBP[PVBP]
    end
    subgraph Models
        HS[Historical Simulation]
        MC2[Monte Carlo VaR]
        Param[Parametric VaR]
        Filter[Filtered Historical Simulation]
        EVT[Extreme Value Theory]
        Copula[Copula Models]
        CreditMigration[Credit Migration Models]
    end
    subgraph Governance
        BIII[Basel III]
        FRTB[FRTB]
        SA-CCR[SA-CCR]
        CCAR[CCAR Stress]
        SR117[SR 11-7]
    end
    MR --> VaR & ES & Sens
    CR --> CreditMigration & Copula
    LR --> LiquidityModels[Liquidity Models]
    IR --> Duration & PVBP
    VaR --> HS & MC2 & Param & Filter
    ES --> EVT
    FRTB --> ES
    SA-CCR --> CR
    CCAR --> StressedVaR
    BIII --> ES
    SR117 --> AllModels
```

### 1.3 Machine Learning Pipeline for Finance

```mermaid
graph TD
    subgraph Data
        Mkt[Market Data]
        Fund[Fundamentals]
        Alt[Alternative Data]
        Macro[Macro Data]
        News[News/Sentiment]
    end
    subgraph Preprocessing
        Clean[Data Cleaning]
        PIT[Point-in-Time Alignment]
        Feature[Feature Engineering]
        Norm[Normalization]
    end
    subgraph Models
        Lin[Linear Models]
        Tree[Tree Ensembles]
        NN[Neural Networks]
        NLP[NLP Models]
        RL[Reinforcement Learning]
    end
    subgraph Validation
        CV[Cross-Validation]
        Purged[Purged CV]
        Backtest[Backtesting]
        Reg[Regularization]
    end
    subgraph Deployment
        Paper[Paper Trading]
        Live[Live Trading]
        Monitor[Monitoring]
    end
    Mkt & Fund & Alt & Macro & News --> Clean --> PIT --> Feature --> Norm
    Norm --> Lin & Tree & NN & NLP & RL
    Lin & Tree & NN & NLP & RL --> CV & Purged & Reg
    CV & Purged & Reg --> Backtest
    Backtest --> Paper --> Live --> Monitor
```

### 1.4 Dataset Ecosystem

```mermaid
graph TD
    subgraph Academic
        WRDS[WRDS Platform]
        CRSP[CRSP]
        Comp[Compustat]
        IBES[IBES]
        TAQ[TAQ]
        OM[OptionMetrics]
        TRACE[TRACE]
    end
    subgraph Free
        FRED[FRED/ALFRED]
        SEC[SEC EDGAR]
        BIS[BIS]
        IMF[IMF]
        WB[World Bank]
        GDELT[GDELT]
        DefiLlama[DeFiLlama]
    end
    subgraph Commercial
        BBG[Bloomberg]
        REF[Refinitiv/LSEG]
        FactSet[FactSet]
        S&P[S&P Global]
        ICE[ICE Data]
    end
    subgraph Crypto
        Binance[Binance API]
        Glassnode[Glassnode]
        CQ[CryptoQuant]
        Dune[Dune]
        Nansen[Nansen]
    end
    subgraph Alt
        Planet[Planet Labs]
        Earnest[Earnest Analytics]
        SimilarWeb[SimilarWeb]
        RavenPack[RavenPack]
        Kpler[Kpler AIS]
    end
    WRDS --> CRSP & Comp & IBES & TAQ & OM & TRACE
    FRED --> MacroUsers[Macro Research]
    SEC --> Filings[SEC Filings]
    BBG & REF & FactSet --> AllAssetClasses[All Asset Classes]
    Binance --> CryptoResearch[Crypto Research]
    Glassnode & CQ & Dune & Nansen --> OnChain[On-Chain Analytics]
    Planet & Earnest & SimilarWeb & RavenPack & Kpler --> AltResearch[Alt-Data Research]
```

---

## 2. Cypher Query Examples (Neo4j / openCypher)

### 2.1 Find all prerequisites for Black-Scholes

```cypher
MATCH path = (start:Concept)-[:prerequisite*]->(target:Model {name: "BlackScholes"})
RETURN [n IN nodes(path) | n.name] AS prerequisite_chain
ORDER BY length(path)
```

### 2.2 Find all models extended by Heston (transitive)

```cypher
MATCH (h:Model {name: "Heston"})-[:extended_by*]->(m:Model)
RETURN DISTINCT m.name
```

### 2.3 Find all regulations constraining internal models

```cypher
MATCH (r:Regulation)-[:constrains]->(m:Model)
WHERE m.type = "InternalModel"
RETURN r.name, r.jurisdiction, collect(DISTINCT m.name) AS models
```

### 2.4 Find all datasets used in Division 33 with weight ≥ 2

```cypher
MATCH (d:Dataset)-[r:discussed_in]->(div:Division {id: "Division33"})
WHERE r.weight >= 2
RETURN d.name, d.provider, r.weight
ORDER BY r.weight DESC
```

### 2.5 Find all career paths requiring stochastic calculus

```cypher
MATCH (role:CareerRole)-[:requires_skill]->(skill:Skill)
WHERE skill.name CONTAINS "stochastic"
RETURN role.name, role.level
```

### 2.6 Find shortest path between two concepts

```cypher
MATCH path = shortestPath((a:Concept {name: "Arbitrage"})-[:related_to*]-(b:Concept {name: "MachineLearning"}))
RETURN [n IN nodes(path) | n.name] AS path_nodes
```

### 2.7 Find all models that use Monte Carlo method

```cypher
MATCH (m:Model)-[:requires_method]->(method:Method {name: "MonteCarlo"})
RETURN m.name, m.division
```

### 2.8 Find all instruments traded on regulated venues

```cypher
MATCH (i:Instrument)-[:traded_on]->(m:Market)-[:regulated_by]->(r:Regulation)
RETURN i.name, m.name, r.name
```

---

## 3. Gremlin Query Examples (Apache TinkerPop / Amazon Neptune)

### 3.1 Find all extensions of Black-Scholes (transitive)

```gremlin
g.V().has('name', 'BlackScholes').repeat(out('extended_by')).until(not(out('extended_by'))).dedup().values('name')
```

### 3.2 Find all prerequisites of a model

```gremlin
g.V().has('name', 'Heston').repeat(in('prerequisite')).until(not(in('prerequisite'))).dedup().values('name')
```

### 3.3 Find all datasets discussed in Division 33 with weight ≥ 2

```gremlin
g.V().has('type', 'Dataset').outE('discussed_in').has('weight', gte(2)).inV().values('name')
```

### 3.4 Find all career roles requiring machine learning

```gremlin
g.V().has('type', 'CareerRole').out('requires_skill').has('name', 'MachineLearning').in('requires_skill').values('name')
```

### 3.5 Find shortest path between two concepts

```gremlin
g.V().has('name', 'Arbitrage').repeat(out().both()).until(has('name', 'MachineLearning')).path().by('name')
```

### 3.6 Find all models using Monte Carlo (via method)

```gremlin
g.V().has('type', 'Method').has('name', 'MonteCarlo').in('requires_method').values('name')
```

---

## 4. NetworkX (Python) Examples

For lightweight graph analysis without a database server:

```python
import networkx as nx

# Build graph from JSON-LD export
graph = nx.DiGraph()

# Add nodes and edges from graph data
for node in graph_data['nodes']:
    G.add_node(node['id'], **node['properties'])
for edge in graph_data['edges']:
    G.add_edge(edge['source'], edge['target'], **edge['properties'])

# Find all prerequisites for a model
prereqs = nx.ancestors(G, 'Model/BlackScholes')

# Find all descendants (extensions)
extensions = nx.descendants(G, 'Model/BlackScholes')

# Shortest path between concepts
path = nx.shortest_path(G.to_undirected(), 'Concept/Arbitrage', 'Concept/MachineLearning')

# PageRank for concept importance
pagerank = nx.pagerank(G.to_undirected())
top_concepts = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)[:20]

# Community detection (concept clusters)
communities = nx.community.louvain_communities(G.to_undirected())
```

---

## 5. Visualization Tools

| Tool | Best For | Input Format |
|------|----------|-------------|
| Mermaid | Documentation, simple graphs | Mermaid syntax (markdown) |
| Neo4j Bloom | Interactive exploration | Cypher queries |
| Gephi | Large-scale network analysis | GraphML, GEXF |
| Cytoscape | Bioinformatics-style networks | GraphML |
| D3.js | Custom web visualizations | JSON |
| Sigma.js | Web-based graph rendering | JSON |
| Graphviz DOT | Static diagram generation | DOT language |
| NetworkX + matplotlib | Python-based plotting | Python objects |

### 5.1 Graphviz DOT Example

```dot
digraph derivatives {
    rankdir=TB;
    GBM -> BS -> Heston -> RoughVol;
    BS -> SABR -> SABRLIBOR;
    BS -> LocalVol -> SLV;
    BS -> JumpDiff -> VarianceGamma;
    BS -> AmericanOpt -> {Binomial, FiniteDifference, MonteCarlo};
    HW -> HJM -> LMM;
    Merton -> RF -> CDS;
}
```

## 6. Graph Algorithms for Analysis

### 6.1 Centrality Measures

| Measure | Formula | Finance KG Application |
|---------|---------|----------------------|
| Degree centrality | Number of direct connections | Most-connected concepts ("volatility") |
| Betweenness centrality | Fraction of shortest paths through node | Bridge concepts connecting clusters |
| Closeness centrality | Inverse of average distance | Concepts close to all others |
| PageRank | Eigenvector centrality | Concept importance by recursive influence |
| Eigenvector centrality | Connection to important nodes | Hub concepts |

### 6.2 Community Detection

- **Louvain algorithm**: greedy modularity maximization — fast, good for large graphs.
- **Label propagation**: iterative neighbor-label spreading — simple, fast.
- **Spectral clustering**: eigenvector-based — good for well-separated clusters.

For the finance KG, Louvain on the concept co-occurrence graph yields interpretable clusters (derivatives, risk, ML, macro, credit, crypto).

### 6.3 Path Analysis

- **Shortest path**: minimum hops between entities — used for prerequisite chains.
- **All paths**: enumerate all routes — useful for understanding alternative learning paths.
- **k-shortest paths**: Yen's algorithm — for redundancy analysis.

## 7. Additional Query Examples

### 7.1 Cypher: Find all concepts co-occurring with volatility

```cypher
MATCH (v:Concept {name: "Volatility"})-[:co_occurs_with]-(c:Concept)
RETURN c.name, c.frequency ORDER BY c.frequency DESC LIMIT 20
```

### 7.2 Cypher: Find all models requiring Monte Carlo AND PDE methods

```cypher
MATCH (m:Model)-[:requires_method]->(mc:Method {name: "MonteCarlo"}),
      (m)-[:requires_method]->(pde:Method {name: "PartialDifferentialEquation"})
RETURN m.name
```

### 7.3 Cypher: Find all divisions that discuss both credit risk and ML

```cypher
MATCH (d:Division)
WHERE EXISTS { MATCH (c:Concept {name: "CreditRisk"})-[:appears_in]->(d) }
  AND EXISTS { MATCH (c:Concept {name: "MachineLearning"})-[:appears_in]->(d) }
RETURN d.name
```

### 7.4 Gremlin: Find all models extending Black-Scholes within 2 hops

```gremlin
g.V().has('name', 'BlackScholesMerton').repeat(out('extended_by')).times(2).dedup().values('name')
```

### 7.5 SPARQL: All datasets with daily frequency

```sparql
PREFIX qf: <https://quant.finance/kg/>
SELECT ?dataset WHERE {
  ?dataset a qf:Dataset ;
           qf:frequency "daily" .
}
```

## 8. Export Formats for Visualization Tools

| Tool | Format | Notes |
|------|--------|-------|
| Neo4j Bloom | Native | Interactive exploration |
| Gephi | GraphML, GEXF | Desktop network analysis |
| Cytoscape | GraphML, SIF | Bioinformatics-style |
| D3.js | JSON | Custom web visualizations |
| Sigma.js | JSON | WebGL-accelerated web graphs |
| Graphviz | DOT | Static diagram generation |
| yEd | GraphML | Free diagram editor |
| draw.io | XML/CSV | General-purpose diagramming |

### 8.1 GraphML Export Example

```xml
<?xml version="1.0" encoding="UTF-8"?>
<graphml xmlns="http://graphml.graphdrawing.org/xmlns">
  <graph id="G" edgedefault="directed">
    <node id="BS"><data key="label">Black-Scholes</data></node>
    <node id="Heston"><data key="label">Heston</data></node>
    <edge source="BS" target="Heston"><data key="label">extended_by</data></edge>
  </graph>
</graphml>
```

### 8.2 D3.js JSON Format

```json
{
  "nodes": [
    {"id": "BS", "label": "Black-Scholes", "type": "Model"},
    {"id": "Heston", "label": "Heston", "type": "Model"}
  ],
  "links": [
    {"source": "BS", "target": "Heston", "type": "extended_by"}
  ]
}
```

## 9. Temporal Queries

For the temporal KG (valid-time edges), queries must filter by time:

### 9.1 Cypher: All regulations active at a date

```cypher
MATCH (r:Regulation)
WHERE r.valid_from <= datetime("2008-09-15T00:00:00Z")
  AND (r.valid_to IS NULL OR r.valid_to > datetime("2008-09-15T00:00:00Z"))
RETURN r.name, r.jurisdiction
```

### 9.2 Cypher: Models superseded by a given regulation

```cypher
MATCH (r:Regulation {name: "BaselIV"})-[:supersedes]->(old:Regulation)-[:constrains]->(m:Model)
RETURN DISTINCT m.name
```

### 9.3 Cypher: Datasets introduced before 2000

```cypher
MATCH (d:Dataset)
WHERE d.valid_from < date("2000-01-01")
RETURN d.name ORDER BY d.valid_from
```

### 9.4 Temporal Edge Traversal

```cypher
// Find the regulation chain: Basel I → II → III → IV
MATCH path = (b1:Regulation {name: "BaselI"})-[:supersedes*]->(b4:Regulation {name: "BaselIV"})
RETURN [n IN nodes(path) | n.name] AS chain
```

## 10. Performance Tips

| Scenario | Recommendation |
|----------|---------------|
| Graph < 10k nodes | NetworkX in Python is sufficient |
| Graph 10k–1M nodes | Neo4j Community or Neptune |
| Graph > 1M nodes | Neptune with Neptune Analytics, or dedicated cluster |
| Frequent traversals | Materialize common paths as edges |
| Text search on labels | Add full-text index (Neo4j) or Elasticsearch |
| Temporal queries | Index `valid_from`/`valid_to` properties |
| Export for offline | GraphML/JSON snapshot + version in git |

## 11. Visualization Best Practices

### 11.1 Layout Guidelines

- **Hierarchical layouts** (top-down): for prerequisite chains, dependency DAGs.
- **Force-directed layouts**: for community structure, co-occurrence graphs.
- **Circular layouts**: for cyclic regulatory relationships.
- **Matrix layouts**: for co-occurrence matrices (heatmap-style).

### 11.2 Color Coding

| Entity Type | Suggested Color |
|-------------|----------------|
| Model | Blue |
| Concept | Green |
| Dataset | Orange |
| Regulation | Red |
| Instrument | Purple |
| Method | Gray |
| Division | Yellow |

### 11.3 Interactive Features

For web-based exploration (Sigma.js, D3.js):

- **Node size**: proportional to degree or PageRank.
- **Edge thickness**: proportional to relation confidence or weight.
- **Filtering**: by entity type, division, confidence threshold.
- **Search**: fuzzy match on labels.
- **Drill-down**: click node → show neighbors + properties.
- **Time slider**: for temporal KG, animate valid-time changes.

Canonical references: Neo4j Cypher manual; Apache TinkerPop Gremlin docs; NetworkX documentation; Mermaid.js syntax reference.
