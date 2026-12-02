---
id: eq-handshake-lemma
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Handshake Lemma (Handshaking Theorem)"
domain: equations_and_theorems
subdomain: graph_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [handshake lemma, graph theory, degree, Euler, degree sum]
sources: [Bondy & Murty "Graph Theory", Diestel "Graph Theory"]
related: [eq-pigeonhole-principle, dm-graph-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_handshake_lemma.md
document_type: document
last_reviewed: 2026-11-24
---

# Handshake Lemma

- **Name**: Handshake Lemma / Handshaking Theorem
- **Formal statement**: In any finite graph $G = (V, E)$, the sum of vertex degrees equals twice the number of edges: $\sum_{v \in V} \deg(v) = 2|E|$. Consequently, the number of odd-degree vertices is even.
- **Expression**: $\sum_{v \in V} \deg(v) = 2|E|$; equivalently $\sum_{v} \deg(v) \equiv 0 \pmod 2$ implies even count of odd-degree vertices.
- **Symbol definitions**: $G=(V,E)$ finite (multi)graph; $\deg(v)$ = number of edge endpoints at $v$ (loop contributes 2); $|E|$ = edge count.
- **Preconditions**: $G$ finite; loops counted twice in degree.
- **Assumptions**: none; holds for directed graphs counting in+out degree as $\deg^+ + \deg^-$.
- **Proof/derivation**: Count pairs $(v, e)$ where $e$ is incident to $v$. Summing over vertices counts each edge once per endpoint = $2|E|$ (loop counts twice at same vertex). Hence $\sum_v \deg(v) = 2|E|$, even. Odd-degree vertices must pair up since sum of odd numbers is odd iff odd count.
- **Interpretation**: a conservation law for graphs — every "half-edge" must be matched. The handshake analogy: each handshake contributes 1 to each of two people's counts.
- **Example**: $K_4$ has 4 vertices each of degree 3: $\sum \deg = 12 = 2 \cdot 6 = 2|E|$. Odd-degree vertices: 4 (even). A graph with exactly one odd-degree vertex is impossible.
- **Applications**: Euler's theorem on Eulerian circuits (all degrees even ⇔ Euler circuit exists); necessary condition for Eulerian trails (exactly 0 or 2 odd vertices); proof that $K_n$ has $n(n-1)/2$ edges; network degree analysis; tournament scheduling.
- **Limitations**: only a parity constraint — necessary but not sufficient for Eulerian properties; says nothing about which vertices are odd.
- **Related**: eq-pigeonhole-principle, dm-graph-theory, dm-trees.
- **References**: Euler (1736); Bondy & Murty, *Graph Theory*.
