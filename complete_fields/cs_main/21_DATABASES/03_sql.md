---
id: db-03-sql
title: "SQL: The Structured Query Language"
domain: databases
subdomain: languages
description: "A comprehensive treatment of SQL as the de facto standard for relational databases: history and standardization, the major statement classes (DDL, DML, DQL, TCL, DCL), joins and set operations, aggregation and GROUP BY, subqueries and CTEs, window functions, procedural extensions, and the dialect problem that makes 'SQL' a family of languages rather than one."
abstract: "This treatise surveys SQL from its origins in SQUARE/SEQUEL and System R through the ANSI/ISO standardization series (SQL-86 through SQL:2023) to modern dialects (PostgreSQL, MySQL, SQL Server, SQLite, BigQuery, Snowflake). It covers the core statement classes, the query clauses in logical processing order, joins, aggregation, subqueries and common table expressions, window functions, transactions statements, procedural extensions (PL/pgSQL, T-SQL, PL/SQL), and a candid account of dialect divergence, three-valued logic, and performance pitfalls."
keywords: [SQL, query language, DDL, DML, joins, window functions, CTE, stored procedures, dialects]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "ISO/IEC 9075 (SQL standard, multiple parts)"
  - "Melton & Simon — SQL:1999 Understanding Relational Language Components"
  - "Date & Darwen — A Guide to the SQL Standard"
  - "PostgreSQL, MySQL, Microsoft SQL Server, SQLite documentation"
evidence_class: officially_specified
related: [db-02-relational-model, db-04-query-processing, db-06-storage-engines]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/03_sql.md
document_type: document
last_reviewed: 2026-11-24
---

# SQL: The Structured Query Language

## 1. Origins and Standardization

SQL descends from two 1970s research languages: SQUARE (Boyce, Chamberlin et al., IBM San Jose) and SEQUEL (Chamberlin & Boyce, IBM San Jose, later renamed SQL to avoid trademark conflict with Hawker Siddeley's SEQUEL aircraft). System R implemented SEQUEL and became the first relational DBMS; Oracle (then Relational Software Inc.) shipped the first commercial SQL product in 1979.

The ANSI standardization began in 1986 (SQL-86/SQL-87), with major revisions:

| Standard | Year | Key additions |
|---|---|---|
| SQL-89 | 1989 | Minor integrity constraints |
| SQL-92 | 1992 | JOIN syntax, set operations formalized, CASE, domains, cursors, dynamic SQL |
| SQL:1999 | 1999 | Recursive queries (WITH RECURSIVE), triggers, OLAP (ROLLUP/CUBE/GROUPING SETS), user-defined types, SQL/PSM |
| SQL:2003 | 2003 | XML types, sequences, identity columns, MERGE, window functions (OVER) |
| SQL:2006 | 2006 | XML formalized |
| SQL:2008 | 2008 | INSTEAD OF triggers |
| SQL:2011 | 2011 | Temporal tables (application-time, system-time) |
| SQL:2016 | 2016 | JSON functions |
| SQL:2023 | 2023 | JSON path language, boolean type, IS [NOT] DISTINCT FROM refinements, property graph queries (SQL/PGQ) |

The standard is enormous—parts 1–4 span thousands of pages—and few implementations are fully conformant. In practice, "SQL" names a family of dialects sharing a common core.

## 2. Statement Classes

SQL statements divide into functional classes:

- **DDL — Data Definition Language.** `CREATE`, `ALTER`, `DROP` for schemas, tables, indexes, views, sequences, domains.
- **DQL — Data Query Language.** `SELECT` (the only "query" statement; UPDATE/DELETE also contain implicit SELECT semantics).
- **DML — Data Manipulation Language.** `INSERT`, `UPDATE`, `DELETE`, `MERGE`.
- **TCL — Transaction Control Language.** `BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT`.
- **DCL — Data Control Language.** `GRANT`, `REVOKE` for privileges.

A typical schema:

```sql
CREATE TABLE department (
  dept_id   INTEGER PRIMARY KEY,
  name      VARCHAR(50) NOT NULL UNIQUE,
  budget    DECIMAL(12,2) CHECK (budget >= 0),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE employee (
  emp_id    INTEGER PRIMARY KEY,
  dept_id   INTEGER NOT NULL REFERENCES department(dept_id)
            ON DELETE RESTRICT ON UPDATE CASCADE,
  name      VARCHAR(100) NOT NULL,
  salary    DECIMAL(12,2) NOT NULL CHECK (salary > 0),
  email     VARCHAR(200) UNIQUE
);
```

Note the inline constraints: `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `CHECK`, `REFERENCES` (foreign key). These are enforced by the DBMS, not by application code—a fundamental advantage over file-based storage.

## 3. The SELECT Statement in Detail

The canonical structure:

```sql
SELECT [ALL|DISTINCT] select_list
FROM table_references
[WHERE condition]
[GROUP BY grouping_columns]
[HAVING group_condition]
[ORDER BY sort_columns]
[LIMIT n OFFSET m]   -- dialect-specific
```

### 3.1 Logical processing order

SQL's clause order is *not* the execution order. The logical (conceptual) order is:

1. `FROM` / `JOIN` — construct the combined relation.
2. `WHERE` — filter rows.
3. `GROUP BY` — partition rows into groups.
4. `HAVING` — filter groups.
5. `SELECT` — project expressions and aliases.
6. `DISTINCT` / aggregates — collapse or finalize.
7. `ORDER BY` — sort.
8. `LIMIT`/`OFFSET` — slice.

Understanding this explains classic errors: you cannot reference a SELECT alias in WHERE (`WHERE total > 100` fails when `total` is a SELECT alias), but you can in ORDER BY and HAVING; aggregate functions cannot appear in WHERE but can in HAVING; `ORDER BY` on non-aggregated columns not in GROUP BY is illegal in strict mode but legal in some dialects with ANY_VALUE semantics.

### 3.2 Joins

```sql
SELECT e.name, d.name AS dept
FROM employee e
JOIN department d ON e.dept_id = d.dept_id      -- inner join
LEFT JOIN department d2 ON e.dept_id = d2.dept_id; -- left outer join (keeps employees w/o dept)
```

Join types: `INNER` (default with JOIN), `LEFT`/`RIGHT`/`FULL OUTER`, `CROSS` (Cartesian product), `NATURAL` (join on all common column names—dangerous if schemas drift), `USING`/`ON`. Self-joins require aliases: `FROM employee e1 JOIN employee e2 ON e1.manager_id = e2.emp_id` finds each employee's manager.

Implicit joins via comma (`FROM a, b WHERE a.x=b.x`) are equivalent to CROSS JOIN + WHERE; modern style prefers explicit JOIN.

### 3.3 Aggregation

```sql
SELECT dept_id, COUNT(*) AS n, AVG(salary) AS avg_sal,
       SUM(salary), MIN(salary), MAX(salary)
FROM employee
GROUP BY dept_id
HAVING COUNT(*) > 5 AND AVG(salary) > 50000
ORDER BY avg_sal DESC;
```

`GROUP BY` partitions rows; aggregate functions compute per-group values; `HAVING` filters groups (unlike WHERE, which filters rows before grouping). `GROUPING SETS`, `ROLLUP`, and `CUBE` produce super-aggregate rows (SQL:1999): `GROUP BY ROLLUP(dept_id, city)` yields groupings by (dept_id, city), (dept_id), and (). `FILTER (WHERE ...)` (PostgreSQL 9.4+, SQL:2003-ish) applies aggregates conditionally: `COUNT(*) FILTER (WHERE salary > 100000)`.

### 3.4 Subqueries and CTEs

Scalar subquery:

```sql
SELECT name FROM employee
WHERE salary > (SELECT AVG(salary) FROM employee);
```

Correlated subquery (references outer row):

```sql
SELECT name FROM employee e
WHERE salary > (SELECT AVG(salary) FROM employee e2
                WHERE e2.dept_id = e.dept_id);
```

`EXISTS`/`NOT EXISTS` for semi-joins:

```sql
SELECT d.name FROM department d
WHERE EXISTS (SELECT 1 FROM employee e WHERE e.dept_id = d.dept_id);
```

Common Table Expressions (CTEs) name subqueries:

```sql
WITH regional AS (
  SELECT * FROM employee WHERE dept_id IN (10, 20)
), top_paid AS (
  SELECT * FROM regional ORDER BY salary DESC LIMIT 10
)
SELECT * FROM top_paid;
```

Recursive CTEs (SQL:1999) express transitive closure:

```sql
WITH RECURSIVE subordinates(emp_id, name, mgr_id, depth) AS (
  SELECT emp_id, name, mgr_id, 0 FROM employee WHERE mgr_id IS NULL
  UNION ALL
  SELECT e.emp_id, e.name, e.mgr_id, s.depth + 1
  FROM employee e JOIN subordinates s ON e.mgr_id = s.emp_id
  WHERE s.depth < 10
)
SELECT * FROM subordinates;
```

Caution: recursive CTEs without a depth bound or cycle detection can loop forever; most engines require `UNION` (not `UNION ALL`) for deduplication-based termination or explicit depth limits.

### 3.5 Window functions

`OVER (PARTITION BY ... ORDER BY ... ROWS/RANGE BETWEEN ...)` computes aggregates or rankings over sliding partitions *without* collapsing rows:

```sql
SELECT name, dept_id, salary,
       RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS dept_rank,
       AVG(salary) OVER (PARTITION BY dept_id) AS dept_avg,
       salary - AVG(salary) OVER (PARTITION BY dept_id) AS diff
FROM employee;
```

Window functions: `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `NTILE`, `LAG`/`LEAD`, `FIRST_VALUE`/`LAST_VALUE`, and aggregate functions (`SUM`, `AVG`, `COUNT`) used with OVER. Frame clauses control the window: `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` for running totals; `RANGE` for value-based frames. These are among the most powerful—and most misused—SQL features.

## 4. DML and Transactions

```sql
INSERT INTO employee (emp_id, dept_id, name, salary)
VALUES (101, 10, 'Ada', 95000);

INSERT INTO employee SELECT * FROM staging_employee WHERE validated;

UPDATE employee SET salary = salary * 1.05 WHERE dept_id = 20;

DELETE FROM employee WHERE emp_id = 101;

MERGE INTO employee t
USING staging s ON t.emp_id = s.emp_id
WHEN MATCHED THEN UPDATE SET salary = s.salary
WHEN NOT MATCHED THEN INSERT (emp_id, dept_id, name, salary)
  VALUES (s.emp_id, s.dept_id, s.name, s.salary);
```

Transaction statements: `BEGIN` (or `START TRANSACTION`), `COMMIT`, `ROLLBACK`, `SAVEPOINT name` / `ROLLBACK TO SAVEPOINT name` / `RELEASE SAVEPOINT`. Isolation levels (treatise 08): `SET TRANSACTION ISOLATION LEVEL SERIALIZABLE` (PostgreSQL), `READ COMMITTED` (default in most systems).

## 5. DDL: Views, Indexes, Constraints

```sql
CREATE VIEW high_earners AS
SELECT name, salary FROM employee WHERE salary > 200000;

CREATE INDEX idx_emp_dept ON employee(dept_id);
CREATE INDEX idx_emp_salary ON employee(salary DESC);
-- covering index (PostgreSQL, SQL Server):
CREATE INDEX idx_emp_cover ON employee(dept_id) INCLUDE (name, salary);
```

Views come in flavors: simple views (auto-updatable in most engines), materialized views (physically stored, refreshed manually or automatically—critical for analytics), and security-barrier views. `CREATE MATERIALIZED VIEW` is supported by PostgreSQL, Oracle, SQL Server; not by MySQL.

Constraints can be deferred: `ALTER TABLE employee ADD CONSTRAINT fk_dept
FOREIGN KEY (dept_id) REFERENCES department(dept_id) DEFERRABLE INITIALLY DEFERRED`—checked at COMMIT rather than statement time, essential for cyclic foreign keys.

## 6. Procedural Extensions

Pure SQL cannot express loops, conditional logic, or multi-statement transactions in one call. Vendor extensions fill the gap:

- **PL/pgSQL** (PostgreSQL): block-structured language with variables, IF/ELSIF/ELSE, WHILE/FOR loops, EXCEPTION handlers. Functions declared `RETURNS type`, triggers as `CREATE TRIGGER ... EXECUTE FUNCTION`.
- **PL/SQL** (Oracle): similar lineage, tightly coupled to Oracle's engine.
- **T-SQL** (SQL Server): integrates with .NET via CLR, supports cursors and TRY/CATCH.
- **MySQL**: stored procedures in SQL/PSM dialect; no full procedural language beyond that.
- **SQLite**: no stored procedures; triggers only.

```sql
CREATE OR REPLACE FUNCTION raise_salary(pct NUMERIC)
RETURNS void LANGUAGE plpgsql AS $$
BEGIN
  UPDATE employee SET salary = salary * (1 + pct / 100)
  WHERE dept_id IS NOT NULL;
END; $$;
```

The modern trend is to push procedural logic *out* of the database into application code or orchestration tools (dbt, Airflow, stored procedures only for hot paths), because procedural code in the DBMS is hard to version, test, and debug.

## 7. Dialects and Portability

The "write once, run anywhere" dream of SQL has failed for 40 years. Major divergences:

- **Identifiers**: case sensitivity (PostgreSQL folds unquoted to lowercase; SQL Server/Oracle fold to uppercase; MySQL depends on platform).
- **String literals**: standard `''` escaping vs MySQL's backslash escapes; PostgreSQL dollar-quoting `$$...$$` for functions.
- **Boolean**: standard BOOLEAN type vs SQLite's integer 0/1.
- **Date/time**: `TIMESTAMP` semantics vary (with/without time zone); MySQL `TIMESTAMP` auto-converts.
- **LIMIT**: `LIMIT n` (PostgreSQL, MySQL, SQLite), `TOP n` (SQL Server), `FETCH FIRST n ROWS ONLY` (standard, Oracle, DB2).
- **UPSERT**: `ON CONFLICT ... DO UPDATE` (PostgreSQL, SQLite), `ON DUPLICATE KEY UPDATE` (MySQL), `MERGE` (SQL Server, Oracle, standard).
- **Window functions**: supported everywhere modern, but frame semantics and `IGNORE NULLS` differ.
- **JSON**: each vendor invented its own operators before SQL:2023 standardized `JSON_VALUE`, `JSON_QUERY`, `JSON_TABLE`; dialects still diverge.

Practical guidance: target the SQL standard where possible; use an ORM or query builder for portability; treat vendor-specific features (partial indexes, JSONB operators, `RETURNING`) as deliberate lock-in decisions; maintain integration tests across target dialects.

## 8. Three-Valued Logic

SQL's `NULL` creates three-valued logic: `TRUE`, `FALSE`, `UNKNOWN`. `NULL = NULL` is UNKNOWN, not TRUE; `NULL <> 5` is UNKNOWN; `WHERE` treats UNKNOWN as FALSE. This means:

```sql
SELECT * FROM employee WHERE salary <> 50000;  -- misses rows where salary IS NULL
```

Correct idiom: `WHERE salary IS DISTINCT FROM 50000` (PostgreSQL, SQL:2023 standard) or `WHERE (salary <> 50000 OR salary IS NULL)`. Aggregates ignore NULLs except `COUNT(*)`; `COUNT(col)` counts non-null; `SUM` of all-nulls is NULL, not 0.

## 9. Performance Pitfalls

Common anti-patterns and their fixes:

1. **`SELECT *` in production code**: fetches unused columns, defeats covering indexes, breaks on schema changes. List columns explicitly.
2. **Functions on indexed columns in WHERE**: `WHERE YEAR(created_at) = 2024` defeats the index; rewrite as `WHERE created_at >= '2024-01-01' AND created_at < '2025-01-01'` (sargable).
3. **Correlated subqueries in SELECT**: often rewritten as JOINs by the optimizer, but not always; check `EXPLAIN`.
4. **`OR` conditions spanning columns**: `WHERE a = 1 OR b = 2` can't use a single index; use `UNION ALL` of two indexed queries or a composite index.
5. **Implicit type conversions**: comparing `VARCHAR` column to integer forces cast and kills index usage.
6. **`NOT IN` with subquery**: NULL semantics cause wrong results and poor plans; prefer `NOT EXISTS` or `LEFT JOIN ... IS NULL`.
7. **Missing indexes on foreign keys**: joins and cascading deletes scan the child table.
8. **Over-indexing**: every index slows writes; audit with `pg_stat_user_indexes` (PostgreSQL) or equivalent.

## 10. More SQL in Practice: Patterns Worth Memorizing

### 10.1 CTEs and readability vs performance

Common Table Expressions structure complex queries without temporary tables:

```sql
WITH monthly AS (
  SELECT date_trunc('month', order_date) AS m,
         customer_id,
         SUM(amount) AS total
  FROM orders
  WHERE order_date >= '2025-01-01'
  GROUP BY 1, 2
),
ranked AS (
  SELECT m, customer_id, total,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY m) AS rn
  FROM monthly
)
SELECT * FROM ranked WHERE rn <= 3;
```

The optimizer treats non-recursive CTEs as inlined views (PostgreSQL 12+ materializes only when beneficial or when `MATERIALIZED` is specified). The discipline: name each CTE after the *business concept* it computes, not the mechanics.

### 10.2 Upserts and idempotent writes

```sql
INSERT INTO inventory (sku, qty)
VALUES ('A-100', 10)
ON CONFLICT (sku) DO UPDATE SET qty = inventory.qty + EXCLUDED.qty;
```

`ON CONFLICT` (PostgreSQL, SQLite; `MERGE` in SQL Server/Oracle/DB2) turns "insert or update" into a single atomic statement—critical for idempotent consumers in event-driven pipelines. Without it, check-then-insert races produce duplicates or unique violations under concurrency.

### 10.3 JSON in relational clothing

Modern SQL has absorbed semi-structured data:

```sql
SELECT order_id,
       payload->>'customer_name'        AS customer,
       payload->'items'->0->>'sku'      AS first_sku,
       jsonb_array_length(payload->'items') AS n_items
FROM orders
WHERE payload @> '{"region": "EMEA"}';
```

Operators differ by dialect (`->`, `->>`, `@>`, `jsonb_path_query` in PostgreSQL; `JSON_VALUE`, `JSON_TABLE`, `IS JSON` in SQL:2016+ standard and Oracle). The trap: JSON predicates are rarely sargable—`payload @> ...` can use a GIN index in PostgreSQL, but ad-hoc JSON extraction in `WHERE` usually scans.

### 10.4 Transactions in SQL

```sql
BEGIN ISOLATION LEVEL SERIALIZABLE;
UPDATE accounts SET balance = balance - 100 WHERE id = 42;
UPDATE accounts SET balance = balance + 100 WHERE id = 77;
COMMIT;
```

Dialect surface varies: `START TRANSACTION` (MySQL), `BEGIN`/`COMMIT`/`ROLLBACK` everywhere, `SAVEPOINT` for partial rollback, `SET TRANSACTION ISOLATION LEVEL ...` in Oracle/DB2, `SET SESSION CHARACTERISTICS` in PostgreSQL. Treatise 07 covers the semantics; the practical rule is to set isolation explicitly per transaction rather than relying on defaults, which differ wildly (PostgreSQL defaults to READ COMMITTED; Oracle's "READ COMMITTED" is actually statement-level snapshot semantics closer to SI).

### 10.5 Window-function analytics

```sql
SELECT customer_id, order_date, amount,
       SUM(amount) OVER (PARTITION BY customer_id
                         ORDER BY order_date
                         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total,
       NTILE(4) OVER (ORDER BY amount DESC) AS spend_quartile
FROM orders;
```

Window frames (`ROWS` vs `RANGE`, `UNBOUNDED`, `CURRENT ROW`, `n PRECEDING`) control which rows feed each aggregate. `RANGE` with date intervals enables "sum over the trailing 30 days" semantics; `ROWS` counts physical rows. Getting this wrong is the most common window-function bug.

## 11. Exercises

1. **Sargability audit.** Take five `WHERE` clauses from a real codebase or invent them. For each, state whether a B+ tree index on the filtered column can be used, and rewrite any non-sargable predicate into a sargable equivalent.

2. **NULL logic.** Evaluate `WHERE NOT (a = 5 OR b IS NULL)` for all combinations of `a ∈ {5, 7, NULL}` and `b ∈ {NULL, 3}`. Show where UNKNOWN rows are silently dropped and rewrite so the intent is explicit.

3. **Upsert race.** Explain why `INSERT ... ON CONFLICT` is safer than `SELECT` then `INSERT`/`UPDATE` in application code, referencing unique-constraint enforcement and isolation levels.

4. **CTE vs subquery.** Rewrite the `monthly`/`ranked` CTE query above as nested subqueries. Identify one thing the CTE version expresses more clearly and one optimization the optimizer might do differently.

5. **Dialect translation.** Translate the JSON query in §10.3 into SQL Server syntax (`JSON_VALUE`, `OPENJSON`) and into standard SQL:2016 (`JSON_QUERY`, `JSON_VALUE` with `RETURNING`). Note which constructs have no standard equivalent.

## 12. Further Topics: SQL Evolution and Frontiers

SQL's surface keeps expanding along predictable axes. **Temporal SQL** (`PERIOD FOR`, `WITHOUT OVERLAPS`) is arriving in standard form; **SQL/PGQ** (property graph queries, SQL:2023) lets you mix relational and graph traversal in one statement; **JSON SQL/JSON** (SQL:2016 and its 2023 revision) standardized `JSON_VALUE`, `JSON_QUERY`, `JSON_TABLE`, and predicates—though adoption lags because vendors implemented dialects first. **Match_recognize** (SQL:2016) brings row-pattern recognition—detecting sequences like "price drop followed by volume spike"—into the language itself, previously the domain of streaming engines and procedural code.

The dialect fragmentation documented earlier has a practical consequence: portable SQL is a subset, and the subset keeps shrinking relative to vendor extensions. The ANSI/ISO standard exists but vendors ship features faster than the standardization cycle (which takes ~5 years per edition). This is why ORMs, migration tools, and test suites are effectively "SQL dialect compilers"—they emit the least-common-denominator subset plus targeted extensions.

One frontier worth watching: **vector and AI extensions**. `pgvector`, `VECTOR` type in Oracle 23ai, Snowflake's VECTOR functions, and `VECTOR_SEARCH` in BigQuery are turning similarity search into a first-class SQL citizen. The pattern repeats the JSONB story—specialized capability absorbed into the relational mainstream because the operational simplicity of one engine beats the performance of a dedicated store for most workloads.

## 13. SQL Anti-Patterns: A Final Catalog

Beyond the performance pitfalls in §9, a broader catalog of correctness and maintainability hazards:

- **`SELECT *` in views**: schema changes silently alter view output; always list columns explicitly in view definitions intended for external consumption.
- **Implicit joins in WHERE**: `FROM a, b WHERE a.id = b.a_id` is legal but obscures intent; use explicit `JOIN ... ON`.
- **`ORDER BY` in subqueries without LIMIT**: not guaranteed to be preserved by outer queries; only meaningful with `LIMIT`/`FETCH FIRST`.
- **`GROUP BY` ordinal positions**: `GROUP BY 1, 2` is fragile under column reordering; name columns explicitly in production code.
- **`!=` vs `<>`**: both work in most dialects but `<>` is standard; consistency matters for portability.
- **String concatenation portability**: `||` (standard), `+` (SQL Server), `CONCAT()` (MySQL) differ; `CONCAT()` is safest.
- **Date arithmetic**: `DATE + INTERVAL '1 day'` (PostgreSQL), `DATEADD(day,1,d)` (SQL Server), `DATE + 1` (Oracle, dangerous) differ wildly.
- **Boolean literals**: `TRUE`/`FALSE` work everywhere, but some systems prefer `1`/`0`; avoid `WHERE flag = 'true'` (string comparison).
- **Reserved words as identifiers**: `user`, `order`, `group` are reserved in most dialects; quote or rename.
- **`COUNT(*)` vs `COUNT(col)`**: former counts rows, latter counts non-null values; `COUNT(DISTINCT col)` ignores nulls.

## 14. Summary

SQL is the most successful programming language ever designed: declarative, portable in aspiration, implemented by every serious data system. Its power comes from expressing *what* not *how*, letting the optimizer choose algorithms. Its weaknesses—dialect fragmentation, three-valued logic, bag semantics, and the impedance mismatch with application objects—are the price of 40 years of pragmatic evolution. The treatise on query processing (04) shows how the declarative SQL is compiled into efficient execution; the treatise on storage (06) shows where the physical performance actually comes from.
