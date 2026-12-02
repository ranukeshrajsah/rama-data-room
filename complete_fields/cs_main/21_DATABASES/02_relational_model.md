---
id: db-02-relational-model
title: "The Relational Model: Relations, Algebra, and Calculus"
domain: databases
subdomain: theory
description: "A rigorous treatment of Codd's relational model: relations as sets of tuples, candidate/super/primary keys, integrity constraints, the eight relational algebra operators, domain and tuple relational calculus, and the formal properties (closure, equivalence, completeness) that make the model a stable foundation for database theory and SQL."
abstract: "This treatise develops the relational model from first principles. It defines relations, attributes, domains, keys, and integrity constraints (entity and referential); presents the relational algebra—selection, projection, union, set difference, Cartesian product, rename, intersection, division, natural join—with worked examples; introduces the two relational calculi (tuple-oriented TRC and domain-oriented DRC); proves the key metatheoretic facts (algebraic closure, the equivalence of the calculi and algebra, and the relationship to first-order logic); and shows how SQL is a practical, partially non-relational surface over this foundation."
keywords: [relational model, relational algebra, relational calculus, SQL, keys, constraints, first-order logic]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "Codd (1970), 'A Relational Model of Data for Large Shared Data Banks', CACM 13(6)"
  - "Date, An Introduction to Database Systems (8th ed.)"
  - "Abiteboul, Hull, Vianu — Foundations of Databases"
  - "Ullman — Principles of Database and Knowledge-Base Systems, Vol. I"
evidence_class: mathematically_proven
related: [db-01-foundations, db-03-sql, db-04-query-processing]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/02_relational_model.md
document_type: document
last_reviewed: 2026-11-24
---

# The Relational Model: Relations, Algebra, and Calculus

## 1. Motivation and Definition

Edgar F. Codd's 1970 paper proposed replacing navigational database access with a model based on mathematics. His central claim: "all information in a data bank is represented exclusively at the conceptual level and in one and only one way." Concretely, a relational database is a collection of **relations**, and a relation is a set of **tuples**.

Formally, given a set of attribute names $A_1, \dots, A_n$ (each with an associated **domain** $D_i$ of permissible values), a relation $R$ on schema $A_1 \times \dots \times A_n$ is a finite subset of the Cartesian product $D_1 \times \dots \times D_n$. Each tuple is a function assigning a value from $D_i$ to each attribute $A_i$.

Two consequences follow immediately and are often under-appreciated:

1. **Tuples are unordered.** A relation is a *set*; there is no first row or next row. Any ordering must be imposed at query time (ORDER BY) and is never part of the stored semantics.
2. **Tuples are unique.** Because a relation is a set, duplicate tuples cannot exist. In practice SQL tables permit duplicates (SQL relations are *bags*/multisets), which is one of the places where SQL deviates from pure relational theory—see §8.

The "one and only one way" clause is equally important: every fact in the database is stored as a value in a relation at the conceptual level. Physical representations—indexes, materialized aggregates, caches—are implementation details that must never leak into the logical model.

## 2. Relations, Attributes, and Domains

A **domain** is a set of atomic (indivisible) values with an associated type. Codd's insistence on atomicity—no nested relations, no repeating groups—was the normalization rule that eliminated the update anomalies of earlier models. In practice, modern SQL systems have partially abandoned strict atomicity (arrays, JSON, composite types), which reintroduces structural redundancy at the type level even if the relational algebra still treats values opaquely.

A **relation scheme** (or schema) $R(A_1, \dots, A_n)$ declares attribute names and their domains. An **instance** $r$ of $R$ is a finite subset of $D_1 \times \cdots \times D_n$ at a point in time. Schemas are fixed; instances evolve. Time-varying relations are modeled either by timestamp attributes (valid time) or by transaction-time versioning (as in temporal databases and bitemporal systems).

A relation can be visualized as a table—rows are tuples, columns are attributes—but the table is only a notational convenience. Because tuples are sets, there is no inherent row order, no row number, and no positional access; this is why SQL forbids `SELECT * FROM t ORDER BY` being part of a view definition's semantics (in standard SQL, ORDER BY in a view is ignored unless combined with LIMIT).

## 3. Keys and Integrity Constraints

Constraints restrict which instances are legal. The most important:

- **Superkey.** A set of attributes $K$ such that no two distinct tuples in any legal instance agree on all attributes of $K$.
- **Candidate key.** A minimal superkey—no proper subset is a superkey.
- **Primary key.** A designated candidate key. SQL requires primary keys to be non-null; theoretically, nulls are excluded from key comparisons anyway.
- **Foreign key.** A set of attributes in relation $R$ that must match the primary key of some tuple in relation $S$ (referential integrity). SQL supports `ON DELETE/UPDATE CASCADE|RESTRICT|SET NULL` actions; deferred constraints allow violations within a transaction.

Additional constraint classes: **NOT NULL**, **CHECK** (predicate on a tuple), **UNIQUE**, **domain constraints**, and **assertions** (database-wide predicates, rarely supported—PostgreSQL implements them only via triggers or check constraints). Functional dependencies ($X \to Y$) are the basis of normalization theory (covered in treatise on normalization below in the administration/normalization sense; the formal development belongs to database theory).

**Example.** Given

```
Employee(emp_id, name, dept_id, salary)
Department(dept_id, dept_name, budget)
```

`emp_id` is a candidate key of Employee; `dept_id` is a foreign key referencing Department. The constraint that an employee belongs to at most one department is enforced by storing `dept_id` as a single-valued attribute (first normal form).

## 4. The Relational Algebra

The algebra provides a procedural language for constructing relations from base relations. Its operators fall into two groups.

### 4.1 Set-theoretic operators

These require **union-compatible** relations: same number of attributes, pairwise compatible domains.

- **Union** $r \cup s$: tuples in $r$ or $s$ or both.
- **Set difference** $r - s$: tuples in $r$ but not in $s$.
- **Intersection** $r \cap s$: tuples in both. (Derivable: $r \cap s = r - (r - s)$.)
- **Cartesian product** $r \times s$: all pairs $(t, u)$ with $t \in r$, $u \in s$. The schema concatenates attributes of both. This is the only operator that combines relations without a join condition.

### 4.2 Relational operators

- **Selection** $\sigma_\theta(r)$: tuples of $r$ satisfying predicate $\theta$. $\theta$ is a formula built from comparisons ($=, <>, <, \le, >, \ge$), Boolean connectives ($\land, \lor, \neg$), and attribute references.
- **Projection** $\pi_{A}(r)$: restrict each tuple to attributes in list $A$.
- **Join** $r \bowtie_\theta s$: $\sigma_\theta(r \times s)$—the filtered Cartesian product. Natural join $r \bowtie s$ joins on all same-named attributes and removes duplicates.
- **Division** $r \div s$: the relation $t$ such that $t \times s \subseteq r$—the formal basis of "for all" queries.
- **Rename** $\rho_{R'}(r)$: change the relation name (and optionally attribute names).

### 4.3 Worked example

Schema:

```
Student(sid, name, major)
Enrollment(sid, course_id, semester, grade)
Course(course_id, title, credits)
```

Query: "names of students enrolled in course 'CS101' in Fall 2025."

Algebraic expression:

$$\pi_{name}\Big(\sigma_{title='CS101'}(Course) \bowtie_{course\_id} \sigma_{semester='F25'}(Enrollment) \bowtie_{sid} Student\Big)$$

Step by step:

1. $E' = \sigma_{semester='F25'}(Enrollment)$ — restrict to the semester.
2. $C' = \sigma_{title='CS101'}(Course)$ — restrict to the course.
3. $J = C' \bowtie_{course\_id} E'$ — join on course id.
4. $J' = J \bowtie_{sid} Student$ — join students.
5. $\pi_{name}(J')$ — project names.

Note that joins are binary; n-way joins are left-deep trees of binary joins. The *order* in which joins are performed is the central problem of query optimization (treatise 04), because intermediate result sizes vary by orders of magnitude.

## 5. Relational Calculus

Where the algebra is procedural ("how" to build the answer), the calculus is declarative ("what" the answer is). Both express exactly the same class of queries—first-order logic queries without recursion.

### 5.1 Tuple Relational Calculus (TRC)

$\{ t \mid \phi(t) \}$ where $t$ is a tuple variable ranging over some relation and $\phi$ is a first-order formula. The example query becomes:

$$\{ s.name \mid s \in Student \land \exists e \in Enrollment,\ c \in Course:\ e.sid = s.sid \land e.course\_id = c.course\_id \land c.title = 'CS101' \land e.semester = 'F25' \}
$$

### 5.2 Domain Relational Calculus (DRC)

$\{ \langle x_1, \dots, x_n \rangle \mid \psi(x_1,\dots,x_n) \}$ quantifying over *domain values* rather than tuples:

$$\{ \langle n \rangle \mid \exists sid, cid:\ Student(sid, n, m) \land Enrollment(sid, cid, 'F25', g) \land Course(cid, 'CS101', cr) \}$$

where $m, g, cr$ are existentially quantified domain variables.

### 5.3 Equivalence and safety

The fundamental metatheorems (Codd 1972; proved rigorously by Bancilhon, DOM+LT, and others):

- Every algebra expression translates to an equivalent calculus formula and vice versa.
- Every safe calculus formula (one where every value in the result provably comes from the database, i.e., is "domain restricted") translates to an algebra expression.
- Neither can express transitive closure or recursion; both capture exactly the safe fragment of first-order logic without function symbols—queries evaluable in time polynomial in database size (data complexity is in PTIME; expression complexity depends on quantifier alternation).

This result is why SQL—despite its procedural-looking syntax—cannot express arbitrary recursive queries without an explicit `WITH RECURSIVE` extension (SQL:1999), and why graph reachability historically required procedural code until recursive CTEs and graph databases.

## 6. From Algebra to SQL

SQL is not purely relational; it is a practical language that sits *on top of* the relational model. The mapping:

| Algebra | SQL |
|---|---|
| $\sigma_\theta(r)$ | `SELECT * FROM r WHERE θ` |
| $\pi_A(r)$ | `SELECT A FROM r` |
| $r \bowtie_\theta s$ | `FROM r JOIN s ON θ` |
| $r \cup s$ | `UNION` |
| $r - s$ | `EXCEPT` |
| $r \cap s$ | `INTERSECT` |
| $\rho$ | `AS` aliasing |

SQL extends the core with constructs outside pure first-order logic: `GROUP BY`/`HAVING` (aggregation and nested-multiset semantics), `ORDER BY` (presentation ordering), window functions (compute over partitions without collapsing them), and `WITH RECURSIVE` (transitive closure). SQL relations are bags, not sets—`UNION` removes duplicates but `UNION ALL` does not—so query results can contain duplicate tuples, a deviation the optimizer must track via cardinality estimates.

## 7. Worked Example: A Non-Trivial Algebra Query

**Query:** "Departments whose total salary exceeds the average department budget."

Schema: `Emp(emp_id, dept_id, salary)`, `Dept(dept_id, name, budget)`.

Algebra:

$$\pi_{name}\Big(Dept \bowtie_{dept\_id} \big(\pi_{dept\_id}\big(\sigma_{total > avg\_budget}(S)\big)\big)\Big)$$

where the aggregate computation requires an extension: relational algebra proper has no aggregation; we use extended relational algebra with $\mathcal{G}_{dept\_id; total\_salary = SUM(salary)}(Emp)$ to produce a grouped relation, then compare against $\frac{1}{|Dept|}\sum budget$ computed by another aggregate. This illustrates a real limitation: pure algebra cannot express aggregation, which is why extended relational algebra (and then SQL's `GROUP BY`) was added. In SQL:

```sql
SELECT d.name
FROM dept d
JOIN (
  SELECT dept_id, SUM(salary) AS total
  FROM emp GROUP BY dept_id
) t ON t.dept_id = d.dept_id
WHERE t.total > (SELECT AVG(budget) FROM dept);
```

The subquery computes a scalar aggregate; the derived table groups salaries; the join correlates them. Each clause maps to algebraic operations, though the optimizer may reorder them freely subject to equivalence rules.

## 8. Deviations and Extensions in Practice

- **NULLs.** Three-valued logic ($true, false, unknown$) breaks several algebraic laws: $r - s \neq r \cap \overline{s}$ under nulls; join conditions with nulls silently drop tuples. Codd's original model had no null; SQL's null semantics are a pragmatic wart studied extensively (Grant's "In Predicate" problem).
- **Duplicate tuples.** SQL bags mean $r \cup s$ (SQL UNION) and multiset union differ; `COUNT(*)` vs `COUNT(col)` counts nulls differently.
- **Bag semantics in joins.** A join on a non-key attribute multiplies tuples; algebra on sets hides this.
- **Recursion.** `WITH RECURSIVE` extends beyond first-order expressiveness to fixpoint computation.
- **Nested/multiset types.** JSON, arrays, and `UNNEST` blur the flat relational structure.

## 9. Why the Model Endured

Despite 55 years of challenges—object databases, XML, NoSQL, graphs—the relational model persists because it provides three things no successor has fully replaced:

1. **A precise specification language.** First-order logic gives unambiguous semantics for queries and constraints.
2. **A stable optimization substrate.** The algebra's equivalence laws (commutativity/associativity of joins, selection pushdown, projection elimination) are the rewrite rules that make cost-based optimization tractable.
3. **Physical independence.** The logical/physical separation means storage engines can be replaced—row stores, column stores, LSM-trees—without changing what queries mean.

Every modern system, including document and graph databases, either implements relational semantics internally (MongoDB's aggregation pipeline, Neo4j's Cypher over a property-graph model that borrows relational ideas) or explicitly documents where it departs. Understanding the algebra is therefore not optional background; it is the grammar in which all database theory is written.

## 10. Translating Between Algebra and SQL: A Worked Gallery

Because SQL is the de facto surface syntax of the relational model, fluency means being able to move in both directions. The following gallery shows non-trivial translations; each exercises a different operator or combination.

### 10.1 Division in SQL

Division has no direct SQL operator; it must be expressed via double negation or aggregates. "Students enrolled in *all* sections of course CS101":

```sql
SELECT s.sid
FROM student s
WHERE NOT EXISTS (
  SELECT 1 FROM section sec
  WHERE sec.course_id = 'CS101'
    AND NOT EXISTS (
      SELECT 1 FROM enrollment e
      WHERE e.sid = s.sid AND e.section_id = sec.section_id
    )
);
```

The inner `NOT EXISTS` finds missing enrollments; the outer `NOT EXISTS` keeps only students with none. Algebraically this is $Student - \pi_{sid}(Sections_{CS101} \times_{anti} Enrollment)$—a difference of products, which is exactly what division expands to: $r \div s = \pi_{R-S}(r) - \pi_{R-S}\big((\pi_{R-S}(r) \times s) - r\big)$.

### 10.2 Aggregation as extended algebra

Extended relational algebra adds the grouping operator $\gamma_{G;\,f_1(A_1),\dots}(r)$, which partitions $r$ by attributes $G$ and applies aggregate functions $f_i$ to attribute sets $A_i$. `GROUP BY`/`HAVING` map directly:

```sql
SELECT dept_id, COUNT(*) AS n, AVG(salary) AS avg_sal
FROM emp
GROUP BY dept_id
HAVING COUNT(*) > 5 AND AVG(salary) > 60000;
```

$$\gamma_{dept\_id;\, count(*),\, avg(salary)}(Emp) \;\text{then}\; \sigma_{n>5 \land avg\_sal>60000}$$

Note the algebraic subtlety: `HAVING` is a selection *after* aggregation, while `WHERE` is a selection *before* it. This ordering is not cosmetic—aggregates cannot appear in `WHERE` because grouping has not happened yet.

### 10.3 Window functions vs grouping

Window functions compute aggregates *without* collapsing groups:

```sql
SELECT emp_id, dept_id, salary,
       RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS dept_rank,
       salary - AVG(salary) OVER (PARTITION BY dept_id) AS diff_from_avg
FROM emp;
```

There is no pure-algebra equivalent; windowing is a multiset-valued extension that returns one row per input tuple. Optimizers implement it with sort or hash partitioning followed by streaming aggregate state per partition.

### 10.4 Recursive queries

`WITH RECURSIVE` escapes first-order expressiveness by computing least fixed points:

```sql
WITH RECURSIVE subordinates(emp_id, mgr_id, depth) AS (
  SELECT emp_id, mgr_id, 1 FROM emp WHERE mgr_id IS NULL
  UNION ALL
  SELECT e.emp_id, e.mgr_id, s.depth + 1
  FROM emp e JOIN subordinates s ON e.mgr_id = s.emp_id
)
SELECT * FROM subordinates;
```

Semantically this is $R_0 = \text{roots}$, $R_{i+1} = R_i \cup (Emp \bowtie_{mgr=mgr} R_i)$ iterated to fixpoint—exactly the inflationary transitive-closure computation that Datalog performs. SQL engines typically evaluate it semi-naively (only the delta of each iteration) to avoid recomputation.

### 10.5 Anti-joins and semi-joins

`NOT EXISTS` and `IN` compile to anti-join and semi-join operators that the algebra expresses only awkwardly:

- Semi-join $r \ltimes_\theta s$: tuples of $r$ that have a match in $s$ (existential).
- Anti-join $r \triangleright\!\!\triangleleft_\theta s$: tuples of $r$ with no match.

```sql
SELECT c.cid, c.name
FROM customer c
WHERE EXISTS (SELECT 1 FROM orders o WHERE o.cid = c.cid);
```

These operators matter enormously for optimization: a semi-join never duplicates left-side tuples, so it is far cheaper than the equivalent `JOIN` + `DISTINCT`. Cost-based optimizers recognize `IN`/`EXISTS` subqueries and decorrelate them into semi-joins during logical optimization (treatise 04).

## 12. Further Reading and Extensions

The core theory sketched here has three natural extensions worth flagging for the reader who wants to go deeper:

**Temporal databases.** Standard relations capture only *current* state. Temporal extensions add `valid time` (when the fact was true in the real world) and `transaction time` (when the database recorded it), yielding bitemporal relations that can answer "what did we believe on date X about a fact valid on date Y?" SQL:2011 added period specifications and `WITHOUT OVERLAPS` constraints; systems like MariaDB's system-versioned tables and XTDB implement variants. The relational algebra extends cleanly—selection and join simply carry the extra time dimensions—but constraint checking becomes subtler (no two periods for the same key may overlap).

**Deductive databases and Datalog.** Relational calculus expresses queries; Datalog adds rules of the form `ancestor(X,Z) :- parent(X,Z). ancestor(X,Z) :- parent(X,Y), ancestor(Y,Z).`—a function-free Horn-clause logic that computes least fixed points and is the theoretical basis of recursive SQL, logic programming (Prolog), and modern graph query languages. The safety and stratification conditions on Datalog mirror the domain-restriction conditions on safe calculus formulas.

**Dependencies beyond functional.** Multivalued dependencies ($X \twoheadrightarrow Y$) capture "for each X, the Y-values form a set independent of the Z-values"—the formal basis of fourth normal form. Join dependencies generalize further and underlie fifth normal form and the theory of decomposition. These are rarely implemented in practice but explain *why* certain decompositions preserve information and others lose it.

The practical takeaway: the relational model is not a finished theory but a stable core. Every extension—temporal, recursive, graph, document—either enriches the algebra or deliberately departs from it, and the departures are always documented against this baseline.

## 13. Exercises — Additional Problems

1. **Algebra translation.** Given `R(a,b)` and `S(b,c)`, write algebra and SQL for: (a) pairs $(a,c)$ where $b$ values match; (b) $a$-values appearing with *every* $c$-value in $S$ (division); (c) $a$-values with *no* matching $b$ in $S$.

2. **Equivalence check.** Are $\sigma_{A>5}(r) \bowtie s$ and $\sigma_{A>5}(r \bowtie s)$ equivalent when the predicate mentions only attributes of $r$? Prove it or give a counterexample involving nulls.

3. **Bag semantics.** SQL `UNION ALL` preserves duplicates while `UNION` removes them. Construct a concrete database instance and query showing that $r \cup s$ in bag semantics differs from set union, and explain which SQL operator corresponds to each.

4. **Safety.** The calculus formula $\{\langle x\rangle \mid \forall y\, P(x,y)\}$ may be unsafe (it can require values not present in the database). Explain domain restriction and give a safe reformulation.

5. **Design critique.** Pick a SQL feature (window functions, `JSON_TABLE`, `MATCH_RECOGNIZE`, or recursive CTEs) and argue whether it can be expressed in extended relational algebra. Identify exactly which extension is required.
