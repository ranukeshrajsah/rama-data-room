---
id: cc-08-pcp-theorem
title: "The PCP Theorem and Probabilistically Checkable Proofs"
domain: "Computational Complexity"
subdomain: "Proof Complexity and Approximation"
abstract: "This treatise develops probabilistically checkable proofs, states the PCP theorem, explains its equivalence to NP-hardness of approximation, and discusses applications to hardness of approximation and property testing."
keywords: ["PCP theorem", "probabilistically checkable proof", "NP-hardness of approximation", "property testing", "proof verification", "gap amplification", "PCP"]
agent: "agent_theory_expand"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.3"
status: "DRAFT COMPLETE"
sources: ["Arora, Lund, Motwani, Sudan, Szegedy (1998)", "Arora and Barak", "Goldreich"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/08_COMPUTATIONAL_COMPLEXITY/08_pcp_theorem.md
document_type: document
last_reviewed: 2026-11-25
---

# The PCP Theorem and Probabilistically Checkable Proofs

## 1. What is a PCP?

A probabilistically checkable proof (PCP) is a proof system in which a verifier can check a proof by reading only a small number of randomly chosen bits or symbols. The verifier may use randomness and must accept valid proofs with high probability and reject invalid proofs with high probability.

The PCP theorem states that every language in NP has proofs checkable by a verifier that reads only a constant number of proof bits and uses only \(O(\log n)\) random bits. Equivalently, NP = PCP[\(O(\log n)\), \(O(1)\)].

This theorem is one of the most important results in computational complexity because it implies optimal inapproximability for many NP-hard problems.

## 2. Formal definition

A PCP verifier for a language \(L\) is a probabilistic polynomial-time machine \(V\) that takes an input \(x\) and oracle access to a proof string \(\pi\). It uses \(r(n)\) random bits and queries \(q(n)\) bits of \(\pi\). The verifier accepts if \(V^{\pi}(x)=1\).

Completeness: if \(x\in L\), there exists a proof \(\pi\) such that \(V\) accepts with probability at least \(2/3\).

Soundness: if \(x\notin L\), for every proof \(\pi\), \(V\) accepts with probability at most \(1/3\).

The PCP theorem says that \(r(n)=O(\log n)\) and \(q(n)=O(1)\) suffice for all NP languages.

## 3. Proof idea

The proof of the PCP theorem is complex and uses several ingredients:

- arithmetization: encode NP computations as low-degree polynomials or error-correcting codes;
- gap amplification: transform a PCP with constant soundness error into one with very small error;
- composition: combine PCPs to reduce query complexity while preserving soundness.

The original proof by Arora, Lund, Motwani, Sudan, and Szegedy uses algebraic techniques and property testing. Later proofs simplified the argument and improved parameters.

## 4. Consequences for approximation

The PCP theorem implies that many NP-hard optimization problems cannot be approximated within certain factors unless P=NP. For example:

- MAX-3SAT cannot be approximated within a factor better than \(8/7\) (Håstad);
- graph coloring cannot be approximated within \(n^{1-\epsilon}\);
- set cover cannot be approximated within \((1-\epsilon)\ln n\);
- label cover and constraint satisfaction problems have strong inapproximability results.

These results are called PCP-based inapproximability. They show that even approximate solutions to NP-hard problems may be hard to find.

## 5. Property testing

PCPs are related to property testing, where the goal is to distinguish objects satisfying a property from those far from satisfying it using few queries. The PCP theorem can be viewed as a proof that NP witnesses can be checked locally, which is analogous to testing whether a proof is close to valid.

Property testing has applications in sublinear algorithms, streaming, and distributed computing.

## 6. Interactive proofs and PCPs

PCPs can be viewed as non-interactive proofs with randomness. Interactive proofs allow multiple rounds of communication between prover and verifier. The PCP theorem shows that interaction is not necessary for NP if randomness and proof access are allowed. This is surprising because it means a static proof can be locally checkable.

## 7. Variants and extensions

Variants include:

- PCPs with different query and randomness bounds;
- probabilistically checkable proofs of proximity (PCPPs);
- locally testable codes and locally decodable codes;
- quantum PCPs, which are less understood.

The PCP theorem has been strengthened to show that even two queries suffice for NP with certain parameters, and that proofs can be made robust to errors.

## 8. Practical implications

PCPs inspire proof systems used in cryptography, such as arguments and succinct proofs. They also motivate locally checkable proofs and verifiable computation. However, the theoretical PCP constructions are often impractical; practical proof systems use different techniques.

## 9. Limitations

The PCP theorem does not imply P=NP or provide efficient algorithms for NP problems. It shows that proofs can be locally checkable, not that witnesses can be found efficiently. It also does not settle the approximability of every NP-hard problem; specific results require additional work.

## 10. Detailed PCP definition

A PCP verifier for a language \(L\) is a probabilistic polynomial-time machine \(V\) that takes an input \(x\) and oracle access to a proof string \(\pi\). It uses \(r(n)\) random bits and queries \(q(n)\) bits of \(\pi\). The verifier accepts if \(V^{\pi}(x)=1\).

Completeness: if \(x\in L\), there exists a proof \(\pi\) such that \(V\) accepts with probability at least \(2/3\).

Soundness: if \(x\notin L\), for every proof \(\pi\), \(V\) accepts with probability at most \(1/3\).

The PCP theorem says that \(r(n)=O(\log n)\) and \(q(n)=O(1)\) suffice for all NP languages.

## 11. Detailed proof idea

The proof of the PCP theorem is complex and uses several ingredients:

- arithmetization: encode NP computations as low-degree polynomials or error-correcting codes;
- gap amplification: transform a PCP with constant soundness error into one with very small error;
- composition: combine PCPs to reduce query complexity while preserving soundness.

The original proof by Arora, Lund, Motwani, Sudan, and Szegedy uses algebraic techniques and property testing. Later proofs simplified the argument and improved parameters.

## 12. Detailed consequences for approximation

The PCP theorem implies that many NP-hard optimization problems cannot be approximated within certain factors unless P=NP. For example:

- MAX-3SAT cannot be approximated within a factor better than \(8/7\) (Håstad);
- graph coloring cannot be approximated within \(n^{1-\epsilon}\);
- set cover cannot be approximated within \((1-\epsilon)\ln n\);
- label cover and constraint satisfaction problems have strong inapproximability results.

These results are called PCP-based inapproximability. They show that even approximate solutions to NP-hard problems may be hard to find.

## 13. Property testing connection

PCPs are related to property testing, where the goal is to distinguish objects satisfying a property from those far from satisfying it using few queries. The PCP theorem can be viewed as a proof that NP witnesses can be checked locally, which is analogous to testing whether a proof is close to valid.

Property testing has applications in sublinear algorithms, streaming, and distributed computing.

## 14. Interactive proofs and PCPs

PCPs can be viewed as non-interactive proofs with randomness. Interactive proofs allow multiple rounds of communication between prover and verifier. The PCP theorem shows that interaction is not necessary for NP if randomness and proof access are allowed.

This is surprising because it means a static proof can be locally checkable. It also connects PCPs to interactive proofs and zero-knowledge proofs.

## 15. Variants and extensions

Variants include:

- PCPs with different query and randomness bounds;
- probabilistically checkable proofs of proximity (PCPPs);
- locally testable codes and locally decodable codes;
- quantum PCPs, which are less understood.

The PCP theorem has been strengthened to show that even two queries suffice for NP with certain parameters, and that proofs can be made robust to errors.

## 16. Practical implications

PCPs inspire proof systems used in cryptography, such as arguments and succinct proofs. They also motivate locally checkable proofs and verifiable computation. However, the theoretical PCP constructions are often impractical; practical proof systems use different techniques.

## 17. Limitations

The PCP theorem does not imply P=NP or provide efficient algorithms for NP problems. It shows that proofs can be locally checkable, not that witnesses can be found efficiently. It also does not settle the approximability of every NP-hard problem; specific results require additional work.

## 10. Summary

The PCP theorem states that NP proofs can be checked by reading only a constant number of bits with logarithmic randomness. It implies strong NP-hardness of approximation results and connects proof complexity to property testing. The theorem is a cornerstone of modern complexity theory and has wide applications in hardness of approximation and cryptography.

## Appendix A: Probabilistically checkable proofs defined

A PCP verifier for a language \(L\) is a probabilistic polynomial-time oracle machine \(V\) such that:

- **Completeness:** if \(x\in L\), there exists a proof string \(\pi\) such that \(V(x,\pi)\) accepts with probability \(\ge 2/3\).
- **Soundness:** if \(x\notin L\), then for every proof \(\pi\), \(V(x,\pi)\) accepts with probability \(\le 1/3\).

The verifier may query the proof \(\pi\) adaptively or non-adaptively. The key parameters are the **query complexity** \(q(n)\) (number of proof bits read) and the **randomness complexity** \(r(n)\) (number of random bits used).

A PCP with \(q(n)=O(1)\) and \(r(n)=O(\log n)\) is called a PCP with logarithmic randomness and constant queries. The PCP theorem states that every language in NP has such a PCP.

## Appendix B: The PCP theorem and its proof strategy

The PCP theorem (Arora–Lund–Motwani–Sudan–Szegedy, 1998; improved by Arora–Safra and Dinur) states:

\[
\mathrm{NP} = \mathrm{PCP}[O(\log n), O(1)].
\]

This means every NP language has proofs verifiable by reading only constantly many bits with logarithmic randomness. The proof is one of the most complex in complexity theory, involving:

1. **Arithmetization:** Encode the NP computation as a low-degree polynomial over a finite field. The tableau becomes a polynomial whose values encode accepting computations.

2. **Low-degree testing:** Verify that the proof is close to a low-degree polynomial by querying random points and checking consistency. This uses the line-point test or Rubinfeld–Sudan test.

3. **Composition:** Recursively compose PCPs to reduce query complexity while maintaining soundness. The "PCP theorem via composition" approach by Dinur simplifies the original proof.

4. **Gap amplification:** Start with a weak PCP (many queries) and amplify the soundness gap through composition until constant queries suffice.

The theorem's difficulty explains why it took 15 years after the conjecture to prove. Dinur's 2007 proof via gap amplification of constraint satisfaction problems was a major simplification.

## Appendix C: Implications for hardness of approximation

The PCP theorem implies that NP-hard optimization problems cannot be approximated within certain factors unless P=NP. This is the **PCP theorem of approximation**:

- **MAX-3SAT:** cannot be approximated within \(8/7 - \epsilon\) (Håstad).
- **Vertex Cover:** cannot be approximated within \(2 - \epsilon\) (Dinur–Steurer).
- **Graph Coloring:** cannot be approximated within \(n^{1-\epsilon}\) (Zuckerman).
- **Label Cover:** cannot be approximated within any constant factor (unless P=NP).

The connection: a PCP verifier that reads \(q\) bits can be viewed as an approximation algorithm for a constraint satisfaction problem. If the proof is far from satisfying, the verifier rejects with high probability. This translates to hardness of approximation.

## Appendix D: Property testing and local testability

PCPs are closely related to **property testing**, where the goal is to distinguish objects with a property from those far from having it using few queries. PCPs show that proofs (which are objects) can be tested for correctness locally.

**Locally testable codes (LTCs)** are error-correcting codes where membership can be verified by reading a constant number of coordinates. The PCP theorem implies the existence of LTCs with constant rate and distance, a major result in coding theory.

**Locally decodable codes (LDCs)** allow decoding a single symbol by reading few codeword symbols. These have applications in private information retrieval and secure computation.

The PCP theorem thus connects proof verification, coding theory, and approximation algorithms in a unified framework.

## Appendix E: Variants and open problems

Variants of the PCP theorem include:

- **PCPs with two queries:** The best known PCP for NP uses 2 queries with subconstant soundness error, or \(O(1)\) queries with constant error.
- **Quantum PCPs:** Whether quantum proofs can be checked locally is an active open problem; a quantum PCP theorem would have implications for quantum complexity.
- **PCPs of proximity (PCPPs):** Verify that an input is close to satisfying without reading the entire input.

Open problems include whether the PCP theorem extends to quantum NP (QMA), whether perfect completeness is possible, and whether the query complexity can be reduced to 1 (which would imply unexpected consequences).

## Appendix F: Exercises

1. Define a PCP verifier and explain the completeness and soundness conditions.
2. State the PCP theorem and identify the key parameters (queries, randomness).
3. Explain how the PCP theorem implies NP-hardness of approximation for MAX-3SAT.
4. Describe the arithmetization step in the PCP proof and its purpose.
5. Explain how Dinur's gap amplification proof differs from the original ALMSS proof.
6. Give an example of a locally testable code and explain its connection to PCPs.
7. Research one open problem in PCP theory (e.g., quantum PCP or 2-query PCPs) and describe its significance.

## Appendix G: The PCP theorem parameterized

Different sources state the PCP theorem with different parameters; it helps to keep them separate because each controls a different consequence.

| Parameter | ALMSS (1998) | Dinur (2007) | Best known for NP (roughly) |
|---|---|---|---|
| Queries \(q\) | \(O(1)\) (large constant) | \(O(1)\) | 2 queries suffice with subconstant error, or \(O(1)\) with constant error |
| Randomness \(r(n)\) | \(O(\log n)\) | \(O(\log n)\) | \(O(\log n)\) |
| Completeness \(c\) | 1 (or \(1-\epsilon\)) | \(1-\epsilon\) | arbitrarily close to 1 |
| Soundness \(s\) | \(1/2 + \epsilon\) (constant gap) | \(1/2 + \epsilon\) | constant \(< 1\) |
| Proof alphabet | exponential in \(q\) | constant | polynomial |

The essential content is the **constant gap**: completeness and soundness differ by a constant independent of \(n\). A verifier that reads only \(O(1)\) proof bits cannot distinguish "proof is correct" from "proof is totally wrong" unless the gap is constant — and the PCP theorem says such a verifier *exists* for every NP language.

**The canonical statement.** For every language \(L \in \mathrm{NP}\) there exist constants \(q, r, c, s\) with \(c - s \ge \delta > 0\) and a probabilistic polynomial-time oracle machine \(V\) such that: if \(x \in L\), some proof string \(\pi\) makes \(V^\pi(x)\) accept with probability \(\ge c\); if \(x \notin L\), *every* proof string makes \(V^\pi(x)\) accept with probability \(\le s\). Equivalently, \(L\) has a PCP verifier using \(O(\log n)\) randomness and \(O(1)\) queries.

**Why \(O(\log n)\) randomness matters.** The verifier's random tape has only polynomially many possible values, so its entire computation can be unfolded into a polynomial-size circuit — this is what connects PCPs to circuit complexity and to the algebraic machinery (arithmetization) used in the original proof. If the verifier used polynomially many random bits, the unfolded object would be exponential and the connection would collapse.

## Appendix H: From PCP to inapproximability — the MAX-3SAT chain

The most famous consequence is the hardness of approximating MAX-3SAT, and tracing the chain makes the PCP theorem concrete.

1. **PCP theorem for NP** implies that distinguishing satisfiable 3-CNF formulas from those where every assignment falsifies at least a \(1 - \epsilon\) fraction of clauses is NP-hard, for some constant \(\epsilon > 0\). Reason: take the PCP verifier for SAT; each random string and query pattern defines a "local constraint" on the proof bits. The collection of all constraints over all random strings forms a constraint satisfaction problem — a 3-CNF-like formula — where a correct proof satisfies all constraints and any incorrect proof satisfies at most a \((1-\delta)\) fraction, by the soundness gap.

2. **Label-cover reformulation.** The verifier's queries define a bipartite constraint graph between proof locations: left vertices are random strings, right vertices are proof positions, and each edge carries a constraint on the queried bits. This is exactly a label-cover / 2-prover-1-round game. Dinur's proof works directly on this object: she amplifies the gap of an initial constraint graph (built from the NP computation) by repeated powering and alphabet reduction, showing gap amplification is possible while keeping degree and size polynomial.

3. **Gap amplification (Dinur's key lemma).** Given a constraint graph where YES instances satisfy \(1 - \epsilon\) of constraints and NO instances satisfy at most \(\epsilon\), Dinur's transformation produces a new graph where YES satisfies \(1 - O(\epsilon^c)\) and NO satisfies \(O(\epsilon^{c'})\), strictly improving the gap, while increasing size by only a polynomial factor. Iterating \(O(\log \log n)\) or \(O(1)\) times yields a constant gap. The transformation uses the graph's expander-like structure: powering replaces each vertex by paths of length \(t\), turning local inconsistencies into global ones detectable by constant-size neighborhoods.

4. **Back to MAX-3SAT.** A constraint graph with constant gap and constant alphabet encodes into MAX-3SAT with constant gap via standard gadget reductions (each label-cover constraint becomes a constant number of 3-clauses). The result: for some explicit constant \(\alpha < 1\) (historically \(\approx 0.9999\)-hardness; subsequent work pushed MAX-3SAT inapproximability toward the \(7/8\) threshold of Håstad's optimal results), no polynomial algorithm approximates MAX-3SAT within that factor unless P=NP. The PCP theorem thus converts "proofs can be checked locally" into "optimization problems cannot be approximated well" — one structural fact, two faces.

5. **General template.** The same pipeline yields optimal inapproximability for Vertex Cover, Clique, Set Cover, and hundreds of other problems: express the problem as a label-cover or CSP, apply PCP-style gap amplification, and read off the approximation threshold. This is why the PCP theorem is often called the "mother of all inapproximability results."

## Appendix I: PCPs beyond NP — a brief tour

The PCP framework extends far beyond NP, and each extension answers a different structural question.

**PCPs for other classes.** Every language in PSPACE has a PCP verifier with polynomially many queries (polynomially many, not constant) — this characterizes PSPACE rather than NP. For NEXP, the analogous statement uses exponential-size proofs with polynomial queries; the NEXP PCP theorem (Babai–Fortnow–Lund) was a precursor to the NP PCP theorem and established that "large" proofs can still be locally checkable.

**PCPs of proximity (PCPPs).** Standard PCPs verify a *proof*; PCPPs verify that a given *input* is close to a satisfying instance without reading all of it. This is crucial for property testing and for verifying that a computation transcript is locally consistent — the verifier checks a random window rather than the whole tableau.

**Locally testable codes (LTCs).** A code is locally testable if a random constant-size set of coordinates suffices to distinguish codewords from far-from-codeword strings with constant probability. LTCs are the combinatorial backbone of PCPs: Dinur's proof implicitly constructs them, and explicit constructions (Reed–Muller codes, expander-based codes) connect coding theory to hardness of approximation. The tension between rate, distance, and query complexity in LTCs mirrors the PCP parameter tradeoffs.

**Interactive vs PCP.** A PCP is a non-interactive proof: the prover sends everything, the verifier flips coins and queries. Interactive proofs (IP) allow multiple rounds of challenge–response. The PCP theorem shows NP proofs can be made non-interactive with only constant query overhead; the IP=PSPACE theorem shows that *interaction* can exponentially compress the proof for PSPACE languages. The two results are complementary: PCPs minimize interaction, IPs minimize proof length.

**Why the PCP theorem was hard.** Before 1992, the best verifiers for NP needed to read a polynomial fraction of the proof — essentially as hard as solving the problem. The breakthrough was showing that *gap amplification* is possible: a verifier with a tiny advantage (accepting correct proofs with probability \(1-\epsilon\) vs incorrect with \(\epsilon\)) can be transformed into one with a constant gap, while keeping the proof length and query complexity polynomial. Dinur's 2007 proof made this intuition rigorous using expander graphs and graph powering, replacing the earlier algebraic machinery with elementary combinatorics — arguably the most elegant proof in complexity theory.
