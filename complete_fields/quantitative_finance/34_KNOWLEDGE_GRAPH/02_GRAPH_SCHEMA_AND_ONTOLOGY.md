---
title: "Knowledge Graph Schema & Ontology"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/34_KNOWLEDGE_GRAPH/02_GRAPH_SCHEMA_AND_ONTOLOGY.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Formal schema for the corpus knowledge graph: entity types, relation types, properties, namespaces, and machine-readable export formats (JSON-LD, RDF/Turtle)."
---
# Knowledge Graph Schema & Ontology

**Status:** Deep (first pass)
**Scope:** Formal schema for the corpus knowledge graph: entity types, relation types, properties, namespaces, and machine-readable export formats (JSON-LD, RDF/Turtle).

The master graph (`00_MASTER_KNOWLEDGE_GRAPH.md`) maps entities and relationships narratively. This file defines the formal schema needed to serialize that graph for computation — graph databases, SPARQL queries, or programmatic traversal.

![European call & put payoff at expiry](assets/option_payoff.png) <!-- asset:quantitative_finance-option_payoff.png -->

---








## 1. Entity Types (Nodes)

| Type | IRI Prefix | Examples | Key Properties |
|------|-----------|----------|----------------|
| `Concept` | `qf:Concept` | Arbitrage, RiskPremium, Volatility | `label`, `definition`, `domain` |
| `Model` | `qf:Model` | BlackScholes, Heston, CAPM, GARCH | `label`, `authors`, `year`, `complexity` |
| `Instrument` | `qf:Instrument` | Equity, Bond, Option, Swap, CDS, Future | `label`, `asset_class`, `derivative?` |
| `Regulation` | `qf:Regulation` | BaselIII, MiFID2, DoddFrank, EMIR | `label`, `jurisdiction`, `effective_date` |
| `Dataset` | `qf:Dataset` | CRSP, Compustat, IBES, TAQ, FRED, ALFRED | `provider`, `frequency`, `coverage`, `cost_tier` |
| `Market` | `qf:Market` | NYSE, Nasdaq, CME, LSE, Binance | `exchange`, `asset_class`, `region` |
| `Institution` | `qf:Institution` | FederalReserve, ECB, IMF, BIS, SEC | `type`, `jurisdiction` |
| `Method` | `qf:Method` | MonteCarlo, FiniteDifference, KalmanFilter, Fourier | `label`, `applicable_models` |
| `RiskFactor` | `qf:RiskFactor` | MarketRisk, CreditRisk, LiquidityRisk, OpRisk | `label`, `basel_category` |
| `AssetClass` | `qf:AssetClass` | Equities, FixedIncome, FX, Commodities, Crypto | `label` |
| `Division` | `qf:Division` | Division04, Division12, Division33 | `folder`, `title`, `word_count` |
| `CareerRole` | `qf:CareerRole` | QuantResearcher, RiskManager, Trader, DataEngineer | `level`, `skills_required` |
| `LearningPath` | `qf:LearningPath` | MathFoundations→Stochastic→Derivatives | `sequence`, `difficulty` |

Namespace: `qf:` = `https://quant.finance/kg/`

---

## 2. Relation Types (Edges)

| Relation | Domain → Range | Semantics | Example |
|----------|---------------|-----------|---------|
| `prerequisite` | Concept/Model → Concept/Model | Required before | `BlackScholes prerequisite StochasticCalculus` |
| `extends` | Model → Model | Builds on / generalizes | `Heston extends BlackScholes` |
| `applies_to` | Model → Instrument/AssetClass | Pricing/application domain | `BlackScholes applies_to Option` |
| `uses_dataset` | Model/Research → Dataset | Empirical input | `FamaFrenchFactors uses_dataset CRSP` |
| `regulated_by` | Instrument/Activity → Regulation | Legal constraint | `Swap regulated_by EMIR` |
| `implemented_in` | Model → Division | Corpus location | `Heston implemented_in Division05` |
| `requires_method` | Model → Method | Solution technique | `AmericanOption requires_method FiniteDifference` |
| `traded_on` | Instrument → Market | Venue | `SPXOption traded_on Cboe` |
| `produces` | Institution → Dataset | Data publisher | `FederalReserve produces FRED` |
| `measures` | Dataset → Concept/RiskFactor | What it captures | `VIX measures Volatility` |
| `co_occurs_with` | Concept ↔ Concept | Statistical association | `Momentum co_occurs_with BehavioralFinance` |
| `career_path` | CareerRole → Skill/Concept | Competency requirement | `QuantTrader career_path MarketMicrostructure` |
| `supersedes` | Regulation/Model → Regulation/Model | Temporal replacement | `BaselIV supersedes BaselIII elements` |
| `depends_on` | Division → Division | Content dependency | `Division14 depends_on Division02` |
| `has_skill` | CareerRole → Skill | Required competency | `RiskManager has_skill VaR` |

---

## 3. JSON-LD Export Format

The graph serializes to JSON-LD for interchange:

```json
{
  "@context": {
    "qf": "https://quant.finance/kg/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "schema": "https://schema.org/"
  },
  "@graph": [
    {
      "@id": "qf:Model/BlackScholes",
      "@type": "qf:Model",
      "qf:label": "Black-Scholes-Merton",
      "qf:authors": ["Fischer Black", "Myron Scholes", "Robert Merton"],
      "qf:year": 1973,
      "qf:applies_to": ["qf:Instrument/EuropeanOption"],
      "qf:requires_method": ["qf:Method/PartialDifferentialEquation"],
      "qf:prerequisite": ["qf:Concept/GeometricBrownianMotion", "qf:Concept/ItôCalculus"],
      "qf:extended_by": ["qf:Model/Heston", "qf:Model/SABR", "qf:Model/LocalVol"]
    },
    {
      "@id": "qf:Dataset/CRSP",
      "@type": "qf:Dataset",
      "qf:provider": "Center for Research in Security Prices",
      "qf:frequency": "daily",
      "qf:coverage": "US equities",
      "qf:produced_by": "qf:Institution/UniversityOfChicago"
    }
  ]
}
```

![GBM stock price path (μ=8%, σ=20%, daily steps)](assets/gbm.png) <!-- asset:quantitative_finance-gbm.png -->

### 3.1 JSON-LD Context Design

The `@context` maps short prefixes to IRIs. For SKOS compatibility (library/science ontologies), `qf:label` can be dual-mapped to `skos:prefLabel`. For schema.org compatibility, `qf:Model` can be `schema:DefinedTerm`.

---

## 4. RDF/Turtle Export

```turtle
@prefix qf: <https://quant.finance/kg/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

qf:Model/BlackScholes a qf:Model ;
    qf:label "Black-Scholes-Merton" ;
    qf:authors "Fischer Black", "Myron Scholes", "Robert Merton" ;
    qf:year "1973"^^xsd:gYear ;
    qf:prerequisite qf:Concept/GeometricBrownianMotion, qf:Concept/ItosCalculus ;
    qf:extended_by qf:Model/Heston, qf:Model/SABR, qf:Model/LocalVol ;
    qf:applies_to qf:Instrument/EuropeanOption ;
    qf:requires_method qf:Method/PDE .

qf:Dataset/CRSP a qf:Dataset ;
    qf:provider "Center for Research in Security Prices" ;
    qf:frequency "daily" ;
    qf:produced_by qf:Institution/UChicago .
```

### 4.1 RDF Benefits

- **SPARQL queries**: standard query language for RDF graphs.
- **Linked data**: can link to external ontologies (FIBO, schema.org, DBpedia).
- **Reasoning**: OWL/RDFS inference for transitive prerequisites, disjoint types.
- **Interchange**: Turtle, RDF/XML, JSON-LD, N-Triples all express the same graph.

---

## 5. Property Graph vs. RDF

| Aspect | Property Graph (Neo4j, NetworkX) | RDF (Jena, RDF4J, Oxigraph) |
|--------|----------------------------------|------------------------------|
| Model | Nodes + directed labeled edges + properties on both | Triples: subject-predicate-object |
| Query | Cypher, Gremlin | SPARQL |
| Schema | Optional, flexible | Formal (OWL/RDFS) |
| Best for | Traversal, path queries, analytics | Semantic web, inference, linking |
| Export | JSON, CSV | Turtle, RDF/XML, JSON-LD |

**Recommendation**: maintain the canonical graph as JSON-LD (portable, human-readable); load into a property graph (Neo4j/NetworkX) for traversal queries; export to RDF for SPARQL/inference when needed.

---

## 6. Namespace Governance

| Prefix | IRI | Purpose |
|--------|-----|---------|
| `qf:` | `https://quant.finance/kg/` | Corpus-internal entities |
| `schema:` | `https://schema.org/` | Web schema compatibility |
| `skos:` | `http://www.w3.org/2004/02/skos/core#` | Knowledge organization |
| `foaf:` | `http://xmlns.com/foaf/0.1/` | People/organizations |
| `dct:` | `http://purl.org/dc/terms/` | Dublin Core metadata |
| `prov:` | `http://www.w3.org/ns/prov#` | Provenance |
| `xsd:` | `http://www.w3.org/2001/XMLSchema#` | Datatypes |
| `fib:` | `https://spec.edmcouncil.org/fibo/ontology/` | FIBO (if linking to finance ontology) |

---

## 7. Naming Conventions

### 7.1 Entity IDs

- **Models**: `qf:Model/<CamelCaseName>` — e.g., `qf:Model/BlackScholesMerton`, `qf:Model/HestonStochasticVol`
- **Concepts**: `qf:Concept/<CamelCaseName>` — e.g., `qf:Concept/ValueAtRisk`, `qf:Concept/NoArbitrage`
- **Instruments**: `qf:Instrument/<CamelCaseName>` — e.g., `qf:Instrument/CreditDefaultSwap`
- **Datasets**: `qf:Dataset/<AcronymOrName>` — e.g., `qf:Dataset/CRSP`, `qf:Dataset/FRED`
- **Regulations**: `qf:Regulation/<Name>` — e.g., `qf:Regulation/BaselIII`, `qf:Regulation/MiFID2`
- **Markets**: `qf:Market/<ExchangeName>` — e.g., `qf:Market/NYSE`, `qf:Market/CME`
- **Institutions**: `qf:Institution/<Name>` — e.g., `qf:Institution/FederalReserve`
- **Methods**: `qf:Method/<CamelCaseName>` — e.g., `qf:Method/MonteCarlo`
- **Divisions**: `qf:Division/<NN_Title>` — e.g., `qf:Division/05_DerivativesPricing`

### 7.2 Property Naming

- Use `snake_case` for properties: `valid_from`, `source_count`, `coverage_weight`.
- Use `qf:` prefix for domain-specific properties; standard prefixes (`schema:`, `dct:`) for generic metadata.
- Boolean properties: `is_derived`, `is_survivorship_free`, `requires_license`.

## 8. Example Subgraph (Turtle)

```turtle
@prefix qf: <https://quant.finance/kg/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Derivatives pricing cluster
qf:Model/BlackScholesMerton a qf:Model ;
    qf:label "Black-Scholes-Merton" ;
    qf:year "1973"^^xsd:gYear ;
    qf:prerequisite qf:Concept/GeometricBrownianMotion ;
    qf:extended_by qf:Model/Heston, qf:Model/SABR, qf:Model/LocalVol ;
    qf:applies_to qf:Instrument/EuropeanOption ;
    qf:implemented_in qf:Division/05_DerivativesPricing .

qf:Model/Heston a qf:Model ;
    qf:label "Heston Stochastic Volatility" ;
    qf:year "1993"^^xsd:gYear ;
    qf:extends qf:Model/BlackScholesMerton ;
    qf:prerequisite qf:Concept/StochasticVolatility ;
    qf:implemented_in qf:Division/06_VolatilityModeling .

qf:Concept/Volatility a qf:Concept ;
    qf:label "Volatility" ;
    qf:appears_in qf:Division/05_DerivativesPricing, qf:Division/06_VolatilityModeling, qf:Division/07_FixedIncome ;
    qf:measured_by qf:Dataset/OptionMetricsIvyDB, qf:Dataset/VIXIndex .

# Dataset cluster
qf:Dataset/CRSP a qf:Dataset ;
    qf:provider "Center for Research in Security Prices" ;
    qf:frequency "daily" ;
    qf:coverage "US equities" ;
    qf:produced_by qf:Institution/UniversityOfChicago ;
    qf:discussed_in [ qf:division qf:Division/33_FinancialDatasets ; qf:weight 3 ] ;
    qf:used_by qf:Model/FamaFrenchFactors, qf:Model/MomentumFactor .
```

## 9. SKOS Compatibility Layer

For interoperability with library/science ontologies, map core properties to SKOS:

| qf Property | SKOS Equivalent | Notes |
|-------------|-----------------|-------|
| `qf:label` | `skos:prefLabel` | Preferred label |
| `qf:alt_label` | `skos:altLabel` | Aliases (BSM, VaR, etc.) |
| `qf:definition` | `skos:definition` | Text definition |
| `qf:broader` | `skos:broader` | Taxonomic parent |
| `qf:narrower` | `skos:narrower` | Taxonomic child |
| `qf:related` | `skos:related` | Non-hierarchical association |

Example SKOS mapping for "Black-Scholes":

```turtle
qf:Model/BlackScholesMerton a skos:Concept, qf:Model ;
    skos:prefLabel "Black-Scholes-Merton" ;
    skos:altLabel "BSM", "Black-Scholes model" ;
    skos:definition "A mathematical model for pricing European-style options under geometric Brownian motion assumptions." ;
    skos:broader qf:Concept/DerivativePricing ;
    skos:related qf:Model/Heston, qf:Model/SABR .
```

## 10. Graph Statistics Targets

For a corpus of ~74 divisions and ~500 indexed concepts:

| Statistic | Target Range | Notes |
|-----------|-------------|-------|
| Entity count | 400–800 | Models + concepts + datasets + regulations |
| Relation count | 1,500–3,000 | Typed, confidence-scored |
| Avg degree | 4–8 | Sparse graph is normal |
| Max degree | 30–60 | "Volatility", "risk" are hubs |
| Diameter | 4–6 hops | Small-world property |
| Clustering coefficient | 0.3–0.6 | Strong local clustering |
| Connected components | 1 (main) + few small | Aim for single connected graph |

## 11. External Ontology Alignment

### 11.1 FIBO (Financial Industry Business Ontology)

FIBO, maintained by the EDM Council, is the most comprehensive financial ontology. Alignment opportunities:

| qf Entity | FIBO Equivalent | Notes |
|-----------|-----------------|-------|
| `qf:Instrument/Option` | `fib:FBC/derivatives/Options` | Options hierarchy |
| `qf:Instrument/Bond` | `fib:FBC/debt/FixedIncome` | Fixed income |
| `qf:Instrument/Equity` | `fib:FBC/equity/Equity` | Equity securities |
| `qf:Regulation` | `fib-reg:Regulation` | Regulatory concepts |
| `qf:RiskFactor` | `fib-be:Risk` | Risk taxonomy |

Full FIBO alignment is a large project; for this corpus, a lightweight mapping of the top-level entity types suffices.

### 11.2 schema.org Alignment

For web-publishing the graph (e.g., as structured data on a documentation site):

```json
{
  "@type": "DefinedTerm",
  "name": "Black-Scholes-Merton",
  "description": "A mathematical model for pricing European-style options...",
  "inDefinedTermSet": "Quantitative Finance Knowledge Graph"
}
```

## 12. Graph Versioning

The KG evolves with the corpus. Versioning strategy:

| Aspect | Approach |
|--------|----------|
| Schema versioning | Semantic versioning for the ontology (v1.0, v1.1) |
| Data snapshots | Git-tagged JSON-LD exports (kg-v1, kg-v2) |
| Entity versioning | New entity = new node; deprecated entity gets `qf:valid_to` |
| Relation versioning | Confidence scores updated; old values preserved in history |
| Migration | Forward-only migrations; no breaking changes to entity IDs |

### 12.1 Changelog Format

```markdown
## KG v1.2 (2026-11-27)
- Added: 12 new models (rough volatility family)
- Added: 3 new datasets (L2Beat, Allium, Arkham)
- Modified: Basel IV temporal edges (valid_from updated)
- Deprecated: LIBOR dataset node (valid_to: 2023-06-30)
```

## 13. Minimal Viable Graph

For immediate utility, the graph needs only:

1. **Division → File** mapping (which file covers which topic).
2. **Concept → Division** mapping (which concepts appear where).
3. **Model → Division** mapping (which models are covered where).
4. **Prerequisite edges** (learning-path ordering).
5. **Dataset → Division** mapping (which datasets are discussed where).

Everything else (regulations, careers, markets) is enrichment.

Canonical references: W3C JSON-LD spec; W3C RDF 1.1; FIBO (EDM Council financial ontology); SKOS specification.
