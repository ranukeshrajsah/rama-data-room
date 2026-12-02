---
id: eq-index
agent: agent_foundations_math
title: "Equations and Theorems — Index"
domain: equations_and_theorems
subdomain: index
created: 2026-11-24
updated: 2026-11-24
version: "0.2"
evidence_class: widely_accepted_practice
verification_status: reviewed
status: DRAFT COMPLETE
abstract: "Index of foundational equations and theorems covered across the CS foundations, discrete mathematics, and mathematical foundations treatises."
keywords: [index, equations, theorems, foundational results]
sources: [corpus directories 02, 03, 04, 49]
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/INDEX.md
document_type: index
last_reviewed: 2026-11-24
---

# Equations and Theorems — Index

Foundational results covered in this corpus (directories 02–04). Each entry uses the 13-field format: name, formal statement, expression, symbol definitions, preconditions, assumptions, proof/derivation, interpretation, example, applications, limitations, related, references.

## Entries — Mathematics Foundations

| File | Result | Field(s) |
|---|---|---|
| math_pigeonhole_principle.md | Pigeonhole principle | Discrete math |
| math_handshake_lemma.md | Handshaking lemma | Graph theory |
| math_inclusion_exclusion.md | Inclusion–exclusion principle | Combinatorics |
| math_binomial_theorem.md | Binomial theorem | Combinatorics |
| math_bayes_theorem.md | Bayes' theorem | Probability |
| math_shannon_entropy.md | Shannon entropy definition | Information theory |
| math_big_o_definition.md | Big-O formal definition | Complexity |
| math_master_theorem.md | Master theorem (statement) | Recurrences |
| math_euler_formula.md | Euler's formula e^{iθ} | Complex analysis |
| math_lagrange_theorem_group.md | Lagrange's theorem (groups) | Algebra |
| math_fundamental_theorem_calculus.md | Fundamental theorem of calculus | Real analysis |
| math_rank_nullity.md | Rank–nullity theorem | Linear algebra |
| math_cauchy_schwarz.md | Cauchy–Schwarz inequality | Linear algebra/analysis |

## Entries — Theoretical Computer Science

| File | Result | Field(s) |
|---|---|---|
| cs_rice_theorem.md | Rice's theorem | Computability |
| cs_cook_levin_theorem.md | Cook–Levin theorem (SAT NP-complete) | Complexity |
| cs_hierarchy_theorems.md | Time and space hierarchy theorems | Complexity |
| cs_savitch_theorem.md | Savitch's theorem | Space complexity |
| cs_pcp_theorem.md | PCP theorem | Complexity / proof systems |
| cs_cap_flp_theorems.md | CAP theorem and FLP impossibility | Distributed systems |

## Entries — Systems and Machine Learning

| File | Result | Field(s) |
|---|---|---|
| cs_amdahls_law.md | Amdahl's law | Parallel computing |
| cs_gradient_descent.md | Gradient descent update rule | Optimization / ML |
| cs_backpropagation.md | Backpropagation (chain rule) | Deep learning |
| cs_attention_softmax.md | Scaled dot-product attention | Deep learning / NLP |

## Usage

Each file is self-contained: formal statement first, then derivation/proof sketch, then interpretation, examples, applications, limitations, and cross-references. `evidence_class` is `mathematically_proven` unless noted (e.g., `mathematical_derivation`, `mathematical_result` for results whose proofs are constructive or model-dependent).
