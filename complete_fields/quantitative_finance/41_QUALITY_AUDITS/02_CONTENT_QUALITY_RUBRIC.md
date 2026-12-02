---
title: Content Quality Rubric for the Quantitative Finance Corpus
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/41_QUALITY_AUDITS/02_CONTENT_QUALITY_RUBRIC.md
document_type: document
last_reviewed: 2026-11-30
division: "41_QUALITY_AUDITS · **Purpose:** scoring framework for every document in the corpus · **Applies to:** all divisions 00–43"
---
# Content Quality Rubric for the Quantitative Finance Corpus

**Division:** 41_QUALITY_AUDITS · **Purpose:** scoring framework for every document in the corpus · **Applies to:** all divisions 00–43

This rubric defines the scoring system used by auditors to evaluate corpus documents. Every document receives a score 0–4 on each of five dimensions, with a weighted composite. The rubric is designed to be objective, reproducible, and actionable — an auditor should be able to reach the same score given the same document.

## 1. Scoring dimensions

### 1.1 Accuracy (weight 30%)

Does the document state facts correctly? This is the highest-weighted dimension because a single material error can invalidate an entire section.

| Score | Criteria |
|---|---|
| 0 | Contains material errors: wrong formulas, incorrect claims, fabricated citations, or dangerous misinformation (e.g., recommending a method known to be invalid). |
| 1 | Contains minor errors: typos in formulas, incorrect units in examples, outdated parameter values. |
| 2 | Mostly accurate but contains at least one non-trivial error that could mislead a practitioner (e.g., wrong sign convention, incorrect assumption stated as fact). |
| 3 | Accurate; minor issues only (e.g., imprecise language that doesn't change the technical meaning). |
| 4 | Perfect: all formulas verified, all claims supported by cited sources, all numerical examples correct. |

**Verification method:** every formula must be checked against the cited reference or a canonical source; every numerical example must be recomputed; every claim about market behavior or regulation must be verified against primary sources.

### 1.2 Depth (weight 25%)

Does the document provide substantive technical content beyond surface-level description?

| Score | Criteria |
|---|---|
| 0 | Pure definition/stub: "Black-Scholes is a model for option pricing" with no derivation or application. |
| 1 | Surface-level: definitions and formulas stated without derivation, intuition, or application context. |
| 2 | Adequate: derivations present but incomplete; examples are trivial; limitations not discussed. |
| 3 | Deep: full derivations with intermediate steps, worked examples with realistic parameters, limitations and extensions discussed. |
| 4 | Exceptional: complete mathematical treatment including edge cases, comparison with alternative methods, practical implementation guidance, and references to frontier research. |

### 1.3 Clarity (weight 20%)

Is the document well-organized, readable, and accessible to the target audience?

| Score | Criteria |
|---|---|
| 0 | Incoherent: no structure, broken formatting, unreadable. |
| 1 | Poor: minimal structure, jargon-heavy without explanation, formatting errors. |
| 2 | Adequate: clear sections but some dense passages, inconsistent notation, minor formatting issues. |
| 3 | Good: logical flow, consistent notation, well-formatted equations and code, appropriate level of detail. |
| 4 | Excellent: pedagogically excellent — builds intuition before rigor, uses consistent notation throughout, includes helpful examples and analogies. |

### 1.4 Currency (weight 15%)

Is the content up-to-date with current market practice, regulation, and research?

| Score | Criteria |
|---|---|
| 0 | Severely outdated: references to obsolete regulations (e.g., Basel II as current), deprecated software, or superseded models. |
| 1 | Somewhat outdated: mixes current and outdated information without flagging. |
| 2 | Mostly current but contains some dated material (e.g., pre-2008 crisis risk management practices presented as current). |
| 3 | Current: reflects post-2008 regulatory framework (Basel III/IV, FRTB), modern tools and libraries, recent research. |
| 4 | Cutting-edge: includes frontier developments (rough volatility, deep hedging, conformal prediction in finance) with appropriate context. |

### 1.5 Completeness (weight 10%)

Does the document cover the topic adequately within its scope?

| Score | Criteria |
|---|---|
| 0 | Missing major sections: no examples, no references, incomplete coverage of stated scope. |
| 1 | Significant gaps: covers only part of the stated scope, missing key subtopics. |
| 2 | Mostly complete but missing some expected elements (e.g., no worked example, few references). |
| 3 | Complete: covers all stated scope, includes examples, references, and limitations. |
| 4 | Comprehensive: exceeds expectations — includes extensions, alternative approaches, and pointers to related topics. |

## 2. Composite scoring

$$\text{Score} = 0.30 \times \text{Acc} + 0.25 \times \text{Depth} + 0.20 \times \text{Clarity} + 0.15 \times \text{Curr} + 0.10 \times \text{Comp}$$

| Composite | Grade | Action |
|---|---|---|
| 3.5–4.0 | A | Approved; no revision needed. |
| 3.0–3.49 | B | Approved with minor revisions; address flagged issues within 30 days. |
| 2.5–2.99 | C | Requires revision; major issues must be fixed before re-audit. |
| 2.0–2.49 | D | Significant rework required; may need reassignment. |
| < 2.0 | F | Reject; document does not meet minimum standards. |

## 3. Audit workflow

1. **Initial screening:** auditor reads the document and assigns preliminary scores.
2. **Verification:** all formulas checked, all claims verified against sources, all code tested (if applicable).
3. **Scoring:** final scores assigned with written justification for each dimension.
4. **Report:** audit report filed with specific line references for any score < 3.
5. **Re-audit:** revised documents are re-scored; if composite improves by ≥ 0.5, re-audit is waived.

## 4. Special cases

- **Mathematical proofs:** accuracy weight increases to 40% (errors are more damaging).
- **Code examples:** accuracy weight increases to 35% (code must be runnable).
- **Regulatory content:** currency weight increases to 25% (regulations change frequently).
- **Historical content:** currency weight decreases to 5% (historical accuracy matters more than currency).

## 5. References

- Internal: `41_QUALITY_AUDITS/00_AUDIT_FRAMEWORK.md` (overall framework)
- ISO 9001:2015 quality management principles
- Academic peer review standards (adapted for technical corpus)
