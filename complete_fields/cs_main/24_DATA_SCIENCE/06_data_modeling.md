---
id: dsci-06-modeling
title: "Data Modeling for Analytics"
domain: data-science
subdomain: data-engineering
description: "Data modeling approaches for analytics: conceptual, logical, and physical models; entity-relationship modeling; dimensional modeling (star/snowflake schemas, facts, dimensions, slowly changing dimensions); normal forms and denormalization trade-offs; and choosing models for OLTP vs OLAP workloads."
abstract: "This treatise covers data modeling—the practice of structuring data for storage, retrieval, and analysis. It presents the three levels: conceptual (entities and relationships, ER diagrams), logical (tables, keys, attributes, normalization), and physical (storage details, indexes, partitioning). It develops dimensional modeling for analytics: fact tables (measures at a grain), dimension tables (descriptive context), star vs snowflake schemas, slowly changing dimensions (SCD types), and conformed dimensions. It contrasts normalized (3NF) models for OLTP with denormalized dimensional models for OLAP, explaining the trade-offs in redundancy, query simplicity, and update anomalies. It provides practical guidance for choosing and evolving models."
keywords: [data modeling, ER diagram, dimensional modeling, star schema, snowflake, normalization, fact table, dimension table, SCD]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kimball & Ross — The Data Warehouse Toolkit"
  - "Elmasri & Navathe — Fundamentals of Database Systems"
  - "Inmon — Building the Data Warehouse"
evidence_class: widely_accepted_practice
related: [db-02-relational-model, db-14-warehousing, dsci-07-pipelines]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/06_data_modeling.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Modeling for Analytics

## 1. What Is Data Modeling

Data modeling is the practice of defining how data is structured: entities, attributes, relationships, constraints, and the rules governing them. A good model balances competing concerns: storage efficiency, query performance, ease of understanding, and resilience to change.

## 2. Three Levels of Modeling

### 2.1 Conceptual Model

Highest level: what entities exist and how they relate, independent of implementation.

- **ER diagrams**: entities (rectangles), attributes (ovals/columns), relationships (diamonds/lines with cardinality).
- **Example**: `CUSTOMER`—places—`ORDER`—contains—`ORDER_LINE`; `PRODUCT`—described-by—`CATEGORY`.

### 2.2 Logical Model

Translates conceptual to tables: table names, column names, data types, primary/foreign keys, constraints. Still implementation-agnostic.

### 2.3 Physical Model

Implementation details: storage engine, indexes, partitioning, compression, replication. Specific to the DBMS.

## 3. Entity-Relationship Modeling

### 3.1 Entity Types

- **Strong entity**: exists independently (CUSTOMER, PRODUCT).
- **Weak entity**: depends on another (ORDER_LINE depends on ORDER).

### 3.2 Relationships

- **One-to-one**: rare; often merge entities.
- **One-to-many**: common (CUSTOMER → ORDERS).
- **Many-to-many**: requires junction table (STUDENT ↔ COURSE via ENROLLMENT).

### 3.3 Cardinality Notation

- **Chen**: 1, N, M on relationship lines.
- **Crow's foot**: symbols for one/many/zero-or-many.
- **IE notation**: similar to Crow's foot.

## 4. Normalization (OLTP)

Normalization eliminates redundancy and update anomalies.

### 4.1 First Normal Form (1NF)

Atomic values; no repeating groups; no multi-valued attributes.

### 4.2 Second Normal Form (2NF)

1NF + every non-key attribute fully dependent on the whole primary key (no partial dependency).

### 4.3 Third Normal Form (3NF)

2NF + no transitive dependencies (non-key attributes depend only on key, not on other non-key attributes).

Higher forms (BCNF, 4NF, 5NF) handle edge cases; 3NF is the practical standard for OLTP.

**Example violation**: `ORDER(order_id, customer_id, customer_name, product_id, product_name, qty)`—customer_name depends on customer_id, product_name on product_id → transitive dependency → split into ORDER, CUSTOMER, PRODUCT tables.

## 5. Dimensional Modeling (OLAP)

For analytics, Kimball's dimensional modeling denormalizes intentionally for query simplicity.

### 5.1 Fact Tables

Contain **measures** (numeric, additive: sales_amount, quantity) and **foreign keys** to dimensions. One row per business event at a defined **grain** (e.g., one row per order line item).

```sql
CREATE TABLE sales_fact (
  sale_key       BIGINT PRIMARY KEY,
  date_key       INT REFERENCES date_dim(date_key),
  product_key    INT REFERENCES product_dim(product_key),
  customer_key   INT REFERENCES customer_dim(customer_key),
  store_key      INT REFERENCES store_dim(store_key),
  quantity       INT,
  unit_price     DECIMAL(10,2),
  sales_amount   DECIMAL(12,2)  -- quantity * unit_price
);
```

### 5.2 Dimension Tables

Descriptive context: `date_dim` (day, month, quarter, year, holiday_flag), `product_dim` (SKU, name, category, brand), `customer_dim` (id, name, segment, region), `store_dim` (id, name, city, state).

### 5.3 Star vs Snowflake

- **Star**: fact table + denormalized dimension tables; simple, fast joins.
- **Snowflake**: normalized dimensions (PRODUCT → CATEGORY → SUBCATEGORY); saves space, more joins.

Most warehouses use star or snowflake selectively; star is more common for usability.

### 5.4 Slowly Changing Dimensions (SCD)

Dimensions change; handling depends on need:

- **Type 1**: overwrite (current state only; lose history).
- **Type 2**: new row with surrogate key + validity dates (full history).
- **Type 3**: add previous-value columns (limited history).
- **Type 6**: hybrid (Type 1 + Type 2).

Example Type 2 `customer_dim`:

```sql
customer_key | customer_id | name  | city | valid_from | valid_to   | is_current
1001         | C001        | Alice | NYC  | 2020-01-01 | 2023-06-01 | N
1002         | C001        | Alice | LA   | 2023-06-01 | NULL       | Y
```

## 6. Normalized vs Dimensional

| Aspect | Normalized (3NF) | Dimensional (Star) |
|---|---|---|
| Redundancy | Minimal | Denormalized |
| Query simplicity | Complex joins | Simple star joins |
| Update anomalies | Avoided | Possible (but rare in append-only facts) |
| Storage | Efficient | More space |
| Best for | OLTP, transactions | OLAP, analytics |

## 7. Other Modeling Approaches

- **Data vault**: hub/link/satellite tables; auditability, flexibility; complex.
- **Anchor modeling**: anchors (entities), ties (relationships), attributes; temporal focus.
- **Graph models**: nodes/edges for relationship-heavy data.
- **Document models**: flexible schemas for semi-structured data.

## 8. Practical Guidance

- **Start with questions**: model serves the queries you need.
- **Grain matters**: define fact table grain precisely; it determines what's measurable.
- **Conformed dimensions**: share dimension tables across fact tables for consistency.
- **Surrogate keys**: use integer surrogate keys for joins; natural keys can change.
- **Document decisions**: model rationale, assumptions, change history.
- **Evolve carefully**: schema changes in warehouses require coordination; use views for abstraction.

## 9. Summary

Data modeling structures data for storage and retrieval. Conceptual/logical/physical models serve different audiences; ER diagrams capture entities and relationships. Normalization (3NF) suits OLTP; dimensional modeling (star schema, facts, dimensions, SCDs) suits OLAP. The choice depends on workload: transactions need integrity; analytics need query simplicity. Good models are stable, understandable, and aligned with business questions.

## Part II — Modeling in Depth

### 10. Normalization: Formal Treatment and Anomalies

Normalization eliminates **update anomalies** — the three classic problems with unnormalized data:

- **Insertion anomaly**: cannot add a fact without also adding unrelated data. In the denormalized `ORDER(order_id, customer_id, customer_name, product_id, product_name, qty)` table, you cannot record a new customer until they place an order.
- **Update anomaly**: changing a fact requires updating many rows; miss one and data is inconsistent. Renaming a customer requires updating every order row.
- **Deletion anomaly**: deleting the last order of a customer loses the customer record entirely.

The normal forms formalize "no redundancy":

- **1NF**: atomic values — no repeating groups, no multi-valued attributes in a cell. `phone_numbers = "555-1234, 555-5678"` violates 1NF.
- **2NF**: 1NF + every non-key attribute depends on the *whole* primary key, not part of it. Violated when the key is composite and an attribute depends on only one component.
- **3NF**: 2NF + no transitive dependencies — non-key attributes depend only on the key, not on other non-key attributes. `customer_name` depending on `customer_id` (not on `order_id`) is a transitive dependency.

**Boyce-Codd Normal Form (BCNF)** tightens 3NF for cases where a non-key attribute determines part of a composite key — rare in practice. **4NF/5NF** address multi-valued and join dependencies — mostly theoretical for operational systems.

The trade-off: normalization saves storage and prevents anomalies but requires more joins for queries. OLTP systems (order entry, inventory) need it; OLAP systems often deliberately denormalize.

### 11. Dimensional Modeling: The Kimball Method

Section 5 introduced facts and dimensions; the deeper principles:

#### 11.1 Grain

The **grain** of a fact table is the level of detail at which measurements are recorded — one row per order line, per day per store, per customer per month. Grain is the single most important modeling decision: it determines what questions can be answered and what aggregations are valid. A sales fact at order-line grain can answer "total sales by region by month" but cannot answer "average order value" without re-aggregating to order grain first.

#### 11.2 Additive vs Non-Additive Measures

- **Additive**: can be summed across any dimension (sales_amount, quantity). The most useful measures.
- **Semi-additive**: summable across some dimensions but not others (inventory level — sum across products but not across time, since you want the latest value, not the sum).
- **Non-additive**: cannot be summed at all (ratios, percentages, averages). Must be computed from additive components (e.g., store `revenue` and `cost` separately, compute margin as `(revenue-cost)/revenue` in the query).

#### 11.3 Fact Table Types

- **Transaction fact**: one row per transaction event (each order line).
- **Periodic snapshot**: one row per entity per period (daily inventory levels per product).
- **Accumulating snapshot**: one row per entity with milestone dates (order → pick → ship → deliver pipeline).
- **Degenerate dimension**: transaction ID stored directly on the fact (no separate dimension table needed).

### 12. Slowly Changing Dimensions: Full Taxonomy

Section 5.4 introduced SCD types 1–3 and 6; the complete taxonomy:

| Type | Mechanism | Use when | History? |
|---|---|---|---|
| 0 | No tracking | Attribute never changes | None |
| 1 | Overwrite | Only current value matters | No |
| 2 | New row + surrogate key + validity dates | Full history needed | Yes |
| 3 | Add "previous value" column | Limited history (one prior value) | Partial |
| 4 | Add history table | Current + separate history table | Yes |
| 5 | Type 1 + Type 4 combined | Current view + audit history | Yes |
| 6 | Type 1 + Type 2 hybrid | Current attributes + historical attributes | Yes |
| 7 | Type 1 + Type 2 with derived current flag | Similar to 6, different implementation | Yes |

**Type 2 is the workhorse** for dimensions where history matters (customer address changes, product price changes). The pattern: when an attribute changes, insert a new row with a new surrogate key, update the old row's `valid_to` date and `is_current` flag, and link new fact rows to the new key.

```sql
-- Type 2 SCD: customer moved from NYC to LA on 2023-06-01
-- Old row: customer_key=1001, city=NYC, valid_to=2023-06-01, is_current=N
-- New row: customer_key=1002, city=LA,  valid_from=2023-06-01, is_current=Y
-- Facts before 2023-06-01 point to 1001; facts after point to 1002
```

The cost: dimension tables grow over time, and queries must join on the correct surrogate key based on the fact's date — handled by joining facts to dimensions on both the key *and* the date range, or by storing the surrogate key at fact-insert time.

### 13. Star vs Snowflake vs Data Vault vs Anchor

| Approach | Structure | Pros | Cons | Best for |
|---|---|---|---|---|
| Star | Fact + denormalized dims | Simple, fast, easy to understand | Redundancy, harder to maintain conformed dims | Most analytics |
| Snowflake | Normalized dims | Saves space, less redundancy | More joins, more complex | Large dims with deep hierarchies |
| Data Vault | Hubs, links, satellites | Auditability, flexibility, automation-friendly | Complex, hard for business users | Enterprise, regulated, fast-changing sources |
| Anchor | Anchors, ties, attributes | Temporal modeling, history native | Less mainstream, fewer tools | Temporal/audit-heavy domains |
| Inmon (3NF) | Normalized enterprise model | Single source of truth, consistency | Complex queries, ETL-heavy | Enterprise data warehouses |

Most modern analytics uses **star or snowflake**; data vault is chosen for auditability and automation in large enterprises; Inmon's normalized approach persists in organizations prioritizing single-version-of-truth over query simplicity.

### 14. Worked Example: Sales Data Warehouse

A minimal star schema for retail sales:

```sql
-- Dimension: Date (pre-populated for 10 years)
CREATE TABLE dim_date (
  date_key       INT PRIMARY KEY,   -- YYYYMMDD
  full_date      DATE,
  day_of_week    VARCHAR(10),
  day_of_month   INT,
  month          INT,
  quarter        INT,
  year           INT,
  is_weekend     BOOLEAN,
  is_holiday     BOOLEAN
);

-- Dimension: Product (Type 2 SCD for price changes)
CREATE TABLE dim_product (
  product_key    INT PRIMARY KEY,   -- surrogate
  product_id     VARCHAR(20),       -- natural key (SKU)
  product_name   VARCHAR(200),
  category       VARCHAR(100),
  brand          VARCHAR(100),
  unit_cost      DECIMAL(10,2),
  valid_from     DATE,
  valid_to       DATE,
  is_current     BOOLEAN
);

-- Fact: Sales (one row per order line)
CREATE TABLE fact_sales (
  sale_key       BIGINT PRIMARY KEY,
  date_key       INT REFERENCES dim_date(date_key),
  product_key    INT REFERENCES dim_product(product_key),
  store_key      INT REFERENCES dim_store(store_key),
  customer_key   INT REFERENCES dim_customer(customer_key),
  quantity       INT,
  unit_price     DECIMAL(10,2),
  discount       DECIMAL(5,2),
  sales_amount   DECIMAL(12,2)     -- quantity * unit_price * (1 - discount)
);
```

Queries become simple star joins: "total sales by category by month" is a two-table join and a group-by — no normalization gymnastics.

### 15. Modeling for Different Workloads

- **OLTP** (transactions): normalized 3NF, integrity constraints, ACID. Optimized for writes and point lookups.
- **OLAP** (analytics): dimensional star/snowflake, columnar storage, partitioning. Optimized for scans and aggregations.
- **HTAP** (hybrid): systems like SAP HANA, MemSQL, SingleStore attempt both; still maturing.
- **ML feature stores**: neither pure OLTP nor OLAP — optimized for point-in-time feature retrieval at training and inference time; see treatise 14 (platforms).

### 16. Physical Modeling: Storage and Performance

The physical model translates logical design into storage decisions:

- **Partitioning**: splitting large tables by range (date), hash (customer_id), or list (region). Enables partition pruning — queries touching only recent partitions scan less data. Most warehouses partition fact tables by date.
- **Clustering/sorting**: physically ordering data by frequently-filtered columns (e.g., `customer_id`) so queries can skip blocks. Snowflake/BigQuery do this automatically; others require explicit `CLUSTER BY` or `ORDER BY`.
- **Indexing**: B-tree indexes for point lookups and range scans; bitmap indexes for low-cardinality columns; skip indexes for min/max pruning on sorted data. Over-indexing hurts write performance — index only what queries need.
- **Compression**: columnar formats (Parquet, ORC) compress better and scan faster than row formats for analytics; dictionary encoding for low-cardinality strings.
- **Materialized views**: pre-computed aggregates for expensive queries; refresh on schedule or incrementally.

The physical model is where modeling meets engineering: a well-designed star schema on poorly partitioned storage will still be slow.

### 17. Conformed Dimensions and the Enterprise Warehouse

In multi-fact-table warehouses, **conformed dimensions** — shared dimension tables used consistently across facts — are essential for cross-functional analytics. If `dim_date` is shared between sales and inventory facts, "sales by month" and "inventory by month" align on the same time axis.

Conformed dimensions require governance: the same `customer_key` must mean the same customer across all fact tables. This is where MDM (treatise 05) and data contracts (treatise 10) intersect with modeling — the model defines the structure; governance ensures the data honors it.

### 18. Model Evolution and Change Management

Models are never static. Schema changes in production warehouses are high-risk:

- **Additive changes** (new nullable column, new dimension) are safe.
- **Destructive changes** (dropping a column, changing a type) require migration planning and consumer notification.
- **Semantic changes** (redefining what `sales_amount` means) are the most dangerous — they silently change historical comparability.

Best practices: version models, document changes, use views for abstraction so consumers see stable interfaces while physical tables evolve, and maintain a changelog. In dbt-centric workflows, models are versioned in Git and changes go through code review — the same discipline as software.

### 19. Common Modeling Mistakes

- **Modeling for the current question only**: designing a schema that answers today's report but can't answer tomorrow's. Models should anticipate the classes of questions, not just the current one.
- **Confusing grain**: mixing order-level and customer-level rows in one fact table makes every aggregation ambiguous.
- **Over-normalizing analytics**: applying 3NF to a warehouse forces analysts into join spaghetti; denormalize deliberately where query simplicity matters.
- **Under-documenting assumptions**: "why is this a Type 2 SCD?" answered six months later requires written rationale, not tribal knowledge.
- **Ignoring the business glossary**: `customer` means different things in sales vs support; conformed dimensions require agreed definitions.
- **Premature optimization**: partitioning and indexing before the schema is correct wastes effort; model first, optimize second.

### 20. Exercises

1. **Normalization exercise.** Given the unnormalized `ORDER` table from Section 4.3, decompose it to 3NF. Identify the anomalies each decomposition eliminates.
2. **Grain definition.** For a healthcare system tracking patient visits, define three possible grains for an encounters fact table and explain what each can and cannot answer.
3. **SCD design.** A product's price changes quarterly. Design a Type 2 SCD and write the query to find the price in effect on a given date.
4. **Additive measures.** Classify these measures as additive, semi-additive, or non-additive: daily sales, inventory level, average rating, customer count, profit margin.
5. **Model selection.** A startup has 50K customers and wants both transactional order processing AND daily analytics. Which modeling approach would you recommend and why?

### 21. Further Reading

- Kimball & Ross, *The Data Warehouse Toolkit* — the dimensional modeling bible.
- Inmon, *Building the Data Warehouse* — the normalized alternative.
- Elmasri & Navathe, *Fundamentals of Database Systems* — normalization theory.
- Linstedt, *Data Vault Modeling* — the audit-focused alternative.

## Closing Checklist

A well-designed data model ensures:

- [ ] The grain of every fact table is explicitly defined and documented.
- [ ] Measures are classified as additive, semi-additive, or non-additive.
- [ ] Normalization level matches the workload: 3NF for OLTP, dimensional for OLAP.
- [ ] Slowly changing dimensions use the appropriate SCD type for each attribute.
- [ ] Conformed dimensions are shared consistently across fact tables.
- [ ] Surrogate keys are used for joins; natural keys are preserved for reference.
- [ ] Physical design (partitioning, clustering, indexing) supports the query patterns.
- [ ] Model changes are versioned, documented, and communicated to consumers.
- [ ] The model serves the business questions, not just the current report.
- [ ] Trade-offs (redundancy vs simplicity, storage vs performance) are explicit.

Data modeling is the foundation of analytics. A good model makes queries simple, data trustworthy, and evolution manageable; a bad model makes everything downstream harder — regardless of how sophisticated the tools or algorithms.

**Key takeaways.** Define grain precisely; it determines what can be measured. Classify measures as additive, semi-additive, or non-additive. Normalize for OLTP, dimensionalize for OLAP. Use the right SCD type for each changing attribute. Share conformed dimensions across facts. Document assumptions and evolve carefully — schema changes in production are high-risk.
