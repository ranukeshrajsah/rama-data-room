---
title: Coverage Gap Methodology
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/41_QUALITY_AUDITS/06_COVERAGE_GAP_METHODOLOGY.md
document_type: document
last_reviewed: 2026-11-30
division: "41_QUALITY_AUDITS · **Purpose:** identify and prioritize missing topics · **Applies to:** corpus planning and quality assurance"
---
# Coverage Gap Methodology

**Division:** 41_QUALITY_AUDITS · **Purpose:** identify and prioritize missing topics · **Applies to:** corpus planning and quality assurance

A comprehensive corpus requires systematic identification of coverage gaps. This methodology defines how to map the knowledge domain, identify gaps, prioritize them, and track closure. Gaps are not just missing documents — they include shallow coverage, outdated content, and missing cross-references.

## 1. Domain mapping

### Step 1: Define the domain boundary

The quantitative finance domain includes:
- **Core theory:** mathematical foundations, stochastic processes, probability
- **Asset classes:** equities, fixed income, derivatives, commodities, FX, credit, alternatives
- **Methods:** econometrics, machine learning, optimization, statistics
- **Practice:** trading, risk management, portfolio construction, execution
- **Infrastructure:** data engineering, software, research platforms
- **Regulation:** compliance, governance, reporting

### Step 2: Create a topic taxonomy

Build a hierarchical taxonomy of topics:

```
Quantitative Finance
├── Mathematical Foundations
│   ├── Probability Theory
│   │   ├── Measure Theory
│   │   ├── Stochastic Processes
│   │   └── Martingales
│   ├── Linear Algebra
│   └── Optimization
├── Asset Classes
│   ├── Equities
│   │   ├── Equity Derivatives
│   │   ├── Equity Market Microstructure
│   │   └── Equity Portfolio Management
│   ├── Fixed Income
│   │   ├── Interest Rate Models
│   │   ├── Credit Derivatives
│   │   └── Structured Products
│   └── ...
└── ...
```

### Step 3: Map existing coverage

For each topic in the taxonomy, document:
- **Documents covering topic:** list of files
- **Depth of coverage:** surface / adequate / deep / comprehensive
- **Quality score:** average rubric score (see `02_CONTENT_QUALITY_RUBRIC.md`)
- **Last updated:** date of last revision
- **Currency:** current / somewhat dated / outdated

## 2. Gap identification

### Type 1: Missing topics

Topics in the taxonomy with zero documents:
- **Example:** "Rough volatility models" if no documents exist
- **Severity:** High if core topic, Medium if specialized, Low if niche

### Type 2: Shallow coverage

Topics with documents but insufficient depth:
- **Example:** "GARCH models" with only a definition, no calibration or forecasting
- **Severity:** High if topic is frequently used, Medium if specialized

### Type 3: Outdated content

Topics with documents that are no longer current:
- **Example:** "Basel II capital requirements" (superseded by Basel III/IV)
- **Severity:** High for regulations, Medium for methods, Low for historical content

### Type 4: Missing cross-references

Topics that should link to related topics but don't:
- **Example:** "VaR" document doesn't link to "Expected Shortfall" or "Backtesting"
- **Severity:** Medium (impacts discoverability)

### Type 5: Missing practical content

Topics with theory but no implementation:
- **Example:** "Heston model" with formulas but no code or calibration guide
- **Severity:** High for implementation-focused corpus

## 3. Gap prioritization

Score each gap on three dimensions:

| Dimension | Weight | Scale |
|---|---|---|
| **Importance** | 40% | 1 (niche) to 5 (core) |
| **Current coverage** | 30% | 0 (none) to 4 (comprehensive) |
| **User demand** | 30% | 1 (rarely requested) to 5 (frequently requested) |

$$\text{Priority Score} = \frac{0.4 \times \text{Importance} + 0.3 \times (5 - \text{Coverage}) + 0.3 \times \text{Demand}}{5}$$

| Priority | Score | Action |
|---|---|---|
| **P0** | ≥ 4.0 | Immediate action; allocate resources now |
| **P1** | 3.0–3.99 | High priority; schedule within next quarter |
| **P2** | 2.0–2.99 | Medium priority; schedule within next year |
| **P3** | < 2.0 | Low priority; backlog |

## 4. Gap analysis template

For each identified gap, document:

| Field | Description |
|---|---|
| **Gap ID** | Unique identifier (e.g., GAP-2026-001) |
| **Topic** | Topic name from taxonomy |
| **Gap type** | Missing / Shallow / Outdated / Cross-reference / Practical |
| **Current coverage** | List of existing documents (if any) |
| **Severity** | High / Medium / Low |
| **Priority score** | Calculated score |
| **Recommended action** | Create new / Expand existing / Update / Add links |
| **Estimated effort** | Hours / Days / Weeks |
| **Dependencies** | Prerequisite topics that must be covered first |
| **Owner** | Person responsible for closure |
| **Target date** | When gap should be closed |
| **Status** | Open / In Progress / Closed |

## 5. Coverage metrics

Track corpus coverage over time:

### Topic coverage
- **Total topics in taxonomy:** ___
- **Topics with documents:** ___
- **Coverage rate:** ___%
- **Topics with deep coverage:** ___
- **Deep coverage rate:** ___%

### Quality coverage
- **Documents audited:** ___
- **Average rubric score:** ___
- **Documents scoring A/B:** ___%
- **Documents scoring C/D/F:** ___%

### Currency coverage
- **Documents current:** ___
- **Documents somewhat dated:** ___
- **Documents outdated:** ___
- **Currency rate:** ___%

### Practical coverage
- **Topics with code examples:** ___
- **Topics with worked examples:** ___
- **Implementation coverage rate:** ___%

## 6. Gap closure process

### For missing topics:
1. Create topic specification (scope, depth, target audience)
2. Assign author or research team
3. Draft document following template
4. Review and audit (see `41_QUALITY_AUDITS/03_PER_DIVISION_AUDIT_CHECKLIST.md`)
5. Publish and update taxonomy

### For shallow coverage:
1. Identify specific gaps (missing sections, shallow explanations)
2. Assign revision to subject matter expert
3. Expand content to target depth
4. Re-audit and update quality score
5. Update coverage metrics

### For outdated content:
1. Identify outdated sections and reason (regulation change, new research, etc.)
2. Research current best practices
3. Update or rewrite outdated sections
4. Add "last updated" date and change log
5. Re-audit for accuracy and currency

### For missing cross-references:
1. Identify related topics that should be linked
2. Add "See also" sections or inline links
3. Update index and search tags
4. Verify links work

## 7. Continuous monitoring

- **Quarterly gap review:** re-run gap analysis, update taxonomy
- **Annual comprehensive audit:** full corpus review with fresh gap analysis
- **Trigger-based updates:** when new regulations, models, or tools emerge
- **User feedback:** incorporate requests for missing topics

## 8. References

- Internal: `41_QUALITY_AUDITS/02_CONTENT_QUALITY_RUBRIC.md` (quality scoring)
- Internal: `41_QUALITY_AUDITS/03_PER_DIVISION_AUDIT_CHECKLIST.md` (audit checklist)
- ISO 9001:2015 clause 6.1 (actions to address risks and opportunities)
- Knowledge management best practices (Nonaka & Takeuchi, 1995)
