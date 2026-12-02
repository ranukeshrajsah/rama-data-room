---
id: eq-pcp-theorem
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "PCP Theorem (Probabilistically Checkable Proofs)"
domain: equations_and_theorems
subdomain: complexity
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [PCP theorem, NP, proof verification, hardness of approximation]
sources: [Arora-Safra 1998, Arora-Barak "Computational Complexity"]
related: [eq-cook-levin, eq-hierarchy-theorems]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_pcp_theorem.md
document_type: document
last_reviewed: 2026-11-24
---

# PCP Theorem

- **Name**: PCP Theorem ($\mathbf{PCP}$ Theorem; Arora–Lund–Motwani–Sudan–Szegedy)
- **Formal statement**: $\mathbf{NP} = \mathbf{PCP}[O(\log n), O(1)]$ — every language in NP has proofs verifiable by a probabilistic polynomial-time oracle machine that reads only a *constant* number of bits of the proof, using $O(\log n)$ random bits.
- **Expression**: $\mathbf{NP} = \mathbf{PCP}_{1,1/2}[O(\log n), O(1)]$; equivalently, NP proofs can be checked by examining $O(1)$ bits with perfect completeness and soundness $\le 1/2$.
- **Symbol definitions**: $\mathbf{PCP}[r(n), q(n)]$ = languages with proofs checkable using $r(n)$ random bits and $q(n)$ proof-bit queries; verifier = probabilistic polynomial-time oracle machine; completeness = accepts valid proofs always; soundness = rejects invalid proofs with probability ≥ 1/2.
- **Preconditions**: Proof is a string the prover supplies; verifier has oracle access to proof bits.
- **Assumptions**: Polynomial-time verifier; randomness and query complexity as stated.
- **Proof/derivation**: Highly nontrivial — proved by Arora–Safra (1998) via arithmetization (encoding computations as low-degree polynomials) plus composition of PCPs. The key steps: (1) reduce NP to gap problems via error-correcting codes; (2) use low-degree tests to check that the proof encodes a valid computation; (3) composition/amplification reduces query complexity to constant while preserving soundness.
- **Interpretation**: NP proofs are "locally checkable" — you don't need to read the whole proof, just a few random bits. This is profound: it means NP-complete problems have proofs with local structure, and it underlies modern proof systems (SNARKs, STARKs) and hardness-of-approximation results.
- **Example**: For SAT, the PCP theorem implies a satisfying assignment can be encoded so that checking $O(1)$ randomly chosen bits detects unsatisfiability with constant probability — the proof is an error-correcting encoding of the computation tableau.
- **Applications**: Foundation of hardness of approximation (PCP + gap amplification ⇒ APX-hardness of MAX-3SAT, vertex cover, etc.); theoretical basis for succinct arguments (SNARKs/STARKs) used in blockchains and verifiable computation; property testing.
- **Limitations**: The theorem is existential — it doesn't give efficient constructions for all NP problems; practical PCP-based proofs (SNARKs) require cryptographic assumptions; constant query complexity hides large constants.
- **Related**: eq-cook-levin, eq-hierarchy-theorems, cs-cook-levin-theorem.
- **References**: Arora–Safra (1998) "Probabilistic checking of proofs"; Arora–Barak, *Computational Complexity*; Arora–Lund–Motwani–Sudan–Szegedy (1998) "Proof verification and hardness of approximation".
