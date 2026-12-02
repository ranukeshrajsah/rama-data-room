---
id: cc-14-quantum-complexity
title: "Quantum Complexity: BQP, Quantum NP, and the Limits of Quantum Speedup"
domain: "Computational Complexity"
subdomain: "Quantum Complexity"
abstract: "This treatise develops quantum computation models, BQP, quantum NP, quantum proofs, and the relationship between quantum and classical complexity. It explains known quantum speedups, limitations, and open problems."
keywords: ["quantum complexity", "BQP", "quantum NP", "quantum circuit", "quantum Turing machine", "Shor's algorithm", "Grover's algorithm", "quantum supremacy"]
agent: "agent_theory"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Bernstein and Vazirani (1993)", "Arora and Barak", "Nielsen and Chuang"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/08_COMPUTATIONAL_COMPLEXITY/14_quantum_complexity.md
document_type: document
last_reviewed: 2026-11-25
---

# Quantum Complexity: BQP, Quantum NP, and the Limits of Quantum Speedup"


## 1. Quantum computation models

Quantum computers use qubits, superposition, and interference. Quantum circuits consist of quantum gates applied to qubits; quantum Turing machines are the theoretical model. Quantum computation is probabilistic and can exploit quantum parallelism, but measurement collapses superposition.

The class BQP (bounded-error quantum polynomial time) is the quantum analogue of BPP: languages decidable by quantum polynomial-time algorithms with bounded error.

## 2. Known quantum speedups

Quantum computers offer speedups for specific problems:

- Shor's algorithm factors integers and computes discrete logarithms in polynomial time, breaking RSA and related cryptosystems;
- Grover's algorithm searches an unstructured database in \(O(\sqrt{N})\) time, a quadratic speedup;
- quantum simulation can simulate quantum systems more efficiently than classical computers;
- quantum algorithms for linear systems, optimization, and machine learning are active research areas.

These speedups are problem-specific; quantum computers do not solve all problems faster.

## 3. Relationship to classical classes

It is known that

\[
\mathrm P\subseteq\mathrm BQP\subseteq\mathrm{PSPACE},
\]

and that BQP is contained in EXP. Whether BQP equals P, BPP, or NP is unknown. Quantum computers are not known to solve NP-complete problems efficiently; Shor's algorithm breaks specific cryptographic assumptions, not NP-hardness.

Quantum computers cannot compute uncomputable functions; they still compute only computable functions. The Church-Turing thesis in its broad form remains intact, though the complexity landscape changes.

## 4. Quantum NP and proofs

Quantum NP (QMA) is the quantum analogue of NP: languages with quantum proofs checkable by quantum polynomial-time verifiers. QMA contains NP and is contained in PSPACE. Whether QMA equals NP or is larger is open.

Quantum proofs can be more powerful than classical proofs because quantum states can encode complex amplitudes. However, verifying quantum proofs may require quantum computation, which is not always practical.

## 5. Quantum supremacy and advantage

Quantum supremacy refers to solving a problem that is infeasible for classical computers. Quantum advantage refers to solving a problem faster than the best known classical algorithm. Experiments have claimed quantum supremacy for specific sampling problems, but practical quantum advantage for useful problems remains limited.

## 6. Limitations

Quantum computers face decoherence, error correction overhead, and limited qubit counts. Error-corrected quantum computers may require many physical qubits per logical qubit. Current devices are noisy and small, making large-scale quantum algorithms impractical.

Quantum speedups are often modest (quadratic) or problem-specific. Grover's algorithm gives only a quadratic speedup for unstructured search; Shor's algorithm is exponential for factoring but does not apply to all NP problems.

## 7. Open problems

Major open problems include:

- whether BQP equals P or BPP;
- whether QMA equals NP;
- whether quantum computers can solve NP-complete problems efficiently;
- whether quantum error correction can be made practical;
- whether quantum algorithms can provide exponential speedups for useful problems beyond factoring.

## 8. Detailed quantum models

Quantum computers use qubits, superposition, and interference. Quantum circuits consist of quantum gates applied to qubits; quantum Turing machines are the theoretical model. Quantum computation is probabilistic and can exploit quantum parallelism, but measurement collapses superposition.

The class BQP (bounded-error quantum polynomial time) is the quantum analogue of BPP: languages decidable by quantum polynomial-time algorithms with bounded error.

## 9. Detailed quantum speedups

Quantum computers offer speedups for specific problems:

- Shor's algorithm factors integers and computes discrete logarithms in polynomial time, breaking RSA and related cryptosystems;
- Grover's algorithm searches an unstructured database in \(O(\sqrt{N})\) time, a quadratic speedup;
- quantum simulation can simulate quantum systems more efficiently than classical computers;
- quantum algorithms for linear systems, optimization, and machine learning are active research areas.

These speedups are problem-specific; quantum computers do not solve all problems faster.

## 10. Relationship to classical classes

It is known that

\[
\mathrm P\subseteq\mathrm BQP\subseteq\mathrm{PSPACE},
\]

and that BQP is contained in EXP. Whether BQP equals P, BPP, or NP is unknown. Quantum computers are not known to solve NP-complete problems efficiently; Shor's algorithm breaks specific cryptographic assumptions, not NP-hardness.

Quantum computers cannot compute uncomputable functions; they still compute only computable functions. The Church-Turing thesis in its broad form remains intact, though the complexity landscape changes.

## 11. Quantum NP and proofs

Quantum NP (QMA) is the quantum analogue of NP: languages with quantum proofs checkable by quantum polynomial-time verifiers. QMA contains NP and is contained in PSPACE. Whether QMA equals NP or is larger is open.

Quantum proofs can be more powerful than classical proofs because quantum states can encode complex amplitudes. However, verifying quantum proofs may require quantum computation, which is not always practical.

## 12. Quantum supremacy and advantage

Quantum supremacy refers to solving a problem that is infeasible for classical computers. Quantum advantage refers to solving a problem faster than the best known classical algorithm. Experiments have claimed quantum supremacy for specific sampling problems, but practical quantum advantage for useful problems remains limited.

## 13. Limitations of quantum computation

Quantum computers face decoherence, error correction overhead, and limited qubit counts. Error-corrected quantum computers may require many physical qubits per logical qubit. Current devices are noisy and small, making large-scale quantum algorithms impractical.

Quantum speedups are often modest (quadratic) or problem-specific. Grover's algorithm gives only a quadratic speedup for unstructured search; Shor's algorithm is exponential for factoring but does not apply to all NP problems.

## 14. Open problems in quantum complexity

Major open problems include:

- whether BQP equals P or BPP;
- whether QMA equals NP;
- whether quantum computers can solve NP-complete problems efficiently;
- whether quantum error correction can be made practical;
- whether quantum algorithms can provide exponential speedups for useful problems beyond factoring.

## 15. Practical implications

Quantum computing is a rapidly developing field with potential applications in cryptography, chemistry, optimization, and machine learning. However, practical quantum advantage remains limited by hardware constraints and the difficulty of designing quantum algorithms.

## 8. Summary

Quantum complexity studies computation with quantum states and gates. BQP is the quantum analogue of BPP; QMA is the quantum analogue of NP. Quantum computers offer speedups for specific problems like factoring and search, but not for all problems. Whether BQP equals classical classes is unknown, and practical quantum advantage remains limited.

## Appendix F: Quantum circuit model — formal definitions

A **quantum circuit** is a sequence of quantum gates applied to qubits. Unlike classical circuits, quantum gates are unitary operations (reversible) and can create superposition and entanglement.

**Basic gates:**
- **Hadamard (H):** Creates superposition: \(H|0\rangle=|+\rangle=\frac{1}{\sqrt2}(|0\rangle+|1\rangle)\), \(H|1\rangle=|\rangle-\rangle=\frac{1}{\sqrt2}(|0\rangle-|1\rangle)\).
- **Pauli-X (NOT):** Bit flip: \(X|0\rangle=|1\rangle\), \(X|1\rangle=|0\rangle\).
- **CNOT:** Controlled-NOT: flips target if control is 1.
- **Phase gates (S, T):** Add phase to \(|1\rangle\).
- **Toffoli:** 3-qubit Toffoli (CCNOT) — universal for classical reversible computation.

**Universality:** The set \(\{H, T, CNOT\}\) is universal for quantum computation — any unitary can be approximated to arbitrary precision. The set \(\{H, X, CNOT, T\}\) is the standard universal set.

**Quantum circuit complexity:** The size is the number of gates; depth is the longest path. Quantum circuits can be simulated classically in time exponential in the number of qubits (state vector simulation) or polynomial in the number of gates for Clifford circuits (Gottesman–Knill theorem).

## Appendix G: Grover's algorithm — a derivation

Grover's algorithm searches an unstructured database of \(N\) items for a marked item in \(O(\sqrt{N})\) time — a quadratic speedup over classical \(O(N)\).

**Setup:** The search space is \(N=2^n\) basis states \(|x\rangle\). The marked item is \(x^*\) with \(f(x^*)=1\). The algorithm uses two operators:
- **Oracle \(O_f\):** Flips the phase of the marked state: \(O_f|x\rangle=(-1)^{f(x)}|x\rangle\).
- **Diffusion \(D\):** Reflects about the uniform superposition: \(D=2|s\rangle\langle s|-I\), where \(|s\rangle=\frac{1}{\sqrt{N}}\sum_x|x\rangle\).

**Algorithm:** Start with \(|s\rangle\). Repeat \(k\approx\frac{\pi}{4}\sqrt{N}\) times: apply \(O_f\), then \(D\). Measure — get \(x^*\) with high probability.

**Why it works:** Each Grover iteration rotates the state vector by angle \(2\theta\) in the 2D subspace spanned by \(|x^*\rangle\) and the uniform superposition of unmarked states, where \(\sin\theta=1/\sqrt{N}\). After \(k\) iterations, the amplitude of \(|x^*\rangle\) is \(\sin((2k+1)\theta)\). For \(k\approx\frac{\pi}{4}\sqrt{N}\), this is close to 1.

**Optimality:** Grover's algorithm is optimal for unstructured search — no quantum algorithm can do better than \(O(\sqrt{N})\) queries to the oracle. This is a fundamental limit on quantum speedup for search.

## Appendix H: Shor's algorithm — factoring via period finding

Shor's algorithm factors an integer \(N\) in polynomial time, breaking RSA. The key insight is that factoring reduces to **period finding** in the multiplicative group modulo \(N\).

**Algorithm outline:**
1. Choose a random \(a\) coprime to \(N\).
2. Find the period \(r\) of the function \(f(x)=a^x\bmod N\) — i.e., the smallest \(r\) such that \(a^r\equiv1\pmod N\).
3. If \(r\) is even and \(a^{r/2}\not\equiv-1\pmod N\), then \(\gcd(a^{r/2}-1,N)\) and \(\gcd(a^{r/2}+1,N)\) are nontrivial factors of \(N\).

**Quantum period finding:** The function \(f(x)=a^x\bmod N\) is periodic with period \(r\). Quantum Fourier Transform (QFT) can find the period in \(O((\log N)^3)\) time by:
1. Create superposition \(\frac{1}{\sqrt{2^m}}\sum_x|x\rangle\).
2. Compute \(f(x)\) into a second register: \(\frac{1}{\sqrt{2^m}}\sum_x|x\rangle|f(x)\rangle\).
3. Apply QFT to the first register.
4. Measure — get a value close to a multiple of \(2^m/r\), from which \(r\) can be extracted.

The QFT is the key quantum subroutine: it transforms a periodic state into a state where measurement reveals the period. Classical computers cannot do this efficiently because they cannot create the required superposition.

## Appendix I: Quantum complexity classes — a detailed hierarchy

The quantum complexity classes form a hierarchy analogous to classical classes:

- **BQP:** Bounded-error quantum polynomial time — quantum analogue of BPP.
- **QMA:** Quantum Merlin-Arthur — quantum analogue of NP, with quantum proofs.
- **QIP:** Quantum interactive proofs — quantum analogue of IP, contained in PSPACE.
- **PostBQP:** BQP with postselection — equals PP (probabilistic polynomial time).
- **BQP/qpoly:** BQP with quantum advice — may be larger than BQP.

**Known inclusions:**
\[
\mathrm{P}\subseteq\mathrm{BPP}\subseteq\mathrm{BQP}\subseteq\mathrm{PP}\subseteq\mathrm{PSPACE}
\]
and
\[
\mathrm{NP}\subseteq\mathrm{QMA}\subseteq\mathrm{PSPACE}.
\]

Whether \(\mathrm{BQP}=\mathrm{P}\) or \(\mathrm{BQP}=\mathrm{NP}\) is open. Quantum computers are not known to solve NP-complete problems efficiently, but they can solve certain problems exponentially faster than classical computers (factoring, discrete log, quantum simulation).

## Appendix J: Quantum supremacy and advantage — a practical view

**Quantum supremacy** refers to solving a problem that is infeasible for classical computers, regardless of usefulness. **Quantum advantage** refers to solving a problem faster than the best known classical algorithm.

Experiments claiming quantum supremacy:
- **Google Sycamore (2019):** Claimed to solve a random circuit sampling problem in 200 seconds that would take classical supercomputers 10,000 years. This was later disputed by classical simulation improvements.
- **USTC Jiuzhang (2020):** Claimed boson sampling supremacy using photonic quantum computer.
- **IBM, IonQ, Rigetti:** Various claims of quantum advantage for specific problems.

These experiments are controversial because classical simulation algorithms improve rapidly, and the "supremacy" threshold keeps moving. Practical quantum advantage for *useful* problems (like factoring, optimization, or machine learning) remains elusive due to noise and limited qubit counts.

## Appendix K: Quantum error correction — the path to practical quantum computing

Quantum computers are extremely fragile: decoherence (loss of quantum information) occurs rapidly, and errors accumulate. Quantum error correction (QEC) is essential for practical quantum computing.

**Key ideas:**
- **Quantum error-correcting codes:** Encode logical qubits into multiple physical qubits to detect and correct errors. Examples: surface code, color code, stabilizer codes.
- **Threshold theorem:** If the physical error rate is below a threshold (~1% for surface code), QEC can suppress errors arbitrarily with enough physical qubits.
- **Overhead:** Logical qubits require many physical qubits (e.g., ~1000:1 for surface code), making current devices (50-1000 physical qubits) insufficient for large-scale algorithms.

Current quantum computers are **noisy intermediate-scale quantum (NISQ)** devices — too small and noisy for error correction, but useful for experiments. Fault-tolerant quantum computing requires millions of physical qubits, which is a major engineering challenge.

## Appendix L: Exercises and further reading

1. Derive Grover's algorithm rotation angle and prove it is optimal for unstructured search.
2. Explain how Shor's algorithm reduces factoring to period finding, and why period finding is easy for quantum computers but hard for classical ones.
3. Describe the QFT and its role in Shor's algorithm.
4. State the quantum complexity hierarchy and explain the relationship between BQP, QMA, and PSPACE.
5. Explain the difference between quantum supremacy and quantum advantage, and give an example of each.
6. Research one quantum error-correcting code (e.g., surface code) and explain how it works.

**Further reading:** Nielsen and Chuang, *Quantum Computation and Quantum Information*; Arora and Barak, *Computational Complexity*, Chapter on quantum complexity; Preskill, "Quantum computing in the NISQ era and beyond"; the original Shor and Grover papers.

## Appendix M: Quantum oracles and separations

Quantum computation can be exponentially faster than classical for certain oracle problems:

- **Deutsch–Jozsa problem:** Given a function \(f:\{0,1\}^n\to\{0,1\}\) promised to be either constant or balanced, determine which. Classical algorithms need \(O(2^{n-1}+1)\) queries; quantum needs only 1.
- **Simon’s problem:** Given a function \(f:\{0,1\}^n\to\{0,1\}^n\) promised to satisfy \(f(x)=f(y)\iff x\oplus y\in\{0,s\}\) for some secret \(s\), find \(s\). Classical needs \(\Omega(2^{n/2})\) queries; quantum needs \(O(n)\). Simon’s algorithm inspired Shor’s factoring algorithm.
- **Bernstein–Vazirani problem:** Given a function \(f(x)=a\cdot x\oplus b\), find \(a\). Classical needs \(n\) queries; quantum needs 1.

These oracle separations show that quantum computers can be exponentially faster for structured problems, but they do not imply exponential speedup for all problems — the oracle is a promise, and real problems may not have such structure.

## Appendix N: Quantum proofs and QMA

QMA (Quantum Merlin-Arthur) is the quantum analogue of NP: a language \(L\) is in QMA if there is a quantum polynomial-time verifier \(V\) such that:
- If \(x\in L\), there exists a quantum state \(|\psi\rangle\) such that \(V\) accepts with probability \(\ge 2/3\).
- If \(x\notin L\), for all quantum states \(|\psi\rangle\), \(V\) accepts with probability \(\le 1/3\).

QMA contains NP (classical proofs are a special case of quantum proofs) and is contained in PSPACE. Whether QMA=NP is open — quantum proofs may be more powerful because quantum states can encode complex amplitudes that classical proofs cannot.

**Quantum proofs in practice:** QMA-complete problems include the local Hamiltonian problem (does a quantum system have low energy?) and the quantum satisfiability problem. These are relevant to quantum many-body physics and quantum chemistry.

## Appendix O: Table of quantum complexity classes

| Class | Description | Contains | Contained in |
|---|---|---|---|
| BQP | bounded-error quantum poly time | P, BPP | PSPACE, EXP |
| QMA | quantum NP | NP | PSPACE |
| QIP | quantum interactive proofs | QMA | PSPACE |
| PostBQP | BQP + postselection | BQP | PP |
| BQP/qpoly | BQP + quantum advice | BQP | — |
| QSATE | quantum SAT | — | QMA |

The relationships between these classes are subtle. For example, whether \(\mathrm{BQP}=\mathrm{PP}\) is open, and whether \(\mathrm{QMA}=\mathrm{NP}\) is open. Quantum complexity is a young field with many open questions.

## Appendix P: Practical quantum algorithms — beyond Shor and Grover

Beyond the famous Shor and Grover algorithms, quantum computing offers speedups for:

- **Quantum simulation:** Simulating quantum systems (molecules, materials) is exponentially faster on quantum computers than classical ones. This is the most promising near-term application.
- **Quantum linear systems (HHL algorithm):** Solving linear systems \(Ax=b\) in time polynomial in \(\log n\) (vs classical \(O(n)\) or \(O(n^\omega)\)). Requires quantum access to the matrix.
- **Quantum optimization:** Variational quantum algorithms (VQE, QAOA) for optimization problems, though their advantage over classical heuristics is unproven.
- **Quantum machine learning:** Quantum algorithms for classification, clustering, and recommendation systems, though practical advantage is unclear.

These algorithms are promising but face challenges: noise, limited qubit counts, and the difficulty of designing quantum algorithms that beat classical ones.

## Appendix Q: The Church-Turing thesis and quantum computation

The **Church-Turing thesis** states that any effectively computable function can be computed by a Turing machine. Quantum computers do not violate this thesis — they compute only computable functions, just faster for some problems.

The **strong Church-Turing thesis** (now considered false) states that Turing machines can simulate any physical computer with at most polynomial slowdown. Quantum computers violate this: they can simulate certain quantum systems exponentially faster than classical Turing machines.

This distinction is important: quantum computers do not compute uncomputable functions, but they can compute computable functions faster than classical computers for certain problems. The complexity landscape changes, but the set of computable functions remains the same.

## Appendix R: Summary of key takeaways

Quantum complexity studies computation with quantum states and gates. BQP is the quantum analogue of BPP; QMA is the quantum analogue of NP. Quantum computers offer speedups for specific problems (factoring, search, simulation) but not for all problems. Whether BQP equals classical classes is unknown, and practical quantum advantage remains limited by noise and hardware constraints. Quantum error correction is essential for practical quantum computing but requires significant overhead.

## Appendix S: Open problems in quantum complexity

1. **BQP vs P:** Is BQP strictly larger than P? This would show quantum computers are fundamentally more powerful.
2. **QMA vs NP:** Is QMA strictly larger than NP? This would show quantum proofs are more powerful than classical proofs.
3. **Quantum NP-completeness:** Are there quantum analogues of NP-complete problems? The local Hamiltonian problem is QMA-complete.
4. **Quantum error correction:** Can we build practical fault-tolerant quantum computers? This requires overcoming noise and scaling to millions of qubits.
5. **Quantum advantage:** For which practical problems can quantum computers beat classical ones? This is the ultimate goal of quantum computing research.

These problems connect quantum complexity to physics, cryptography, and the foundations of computation.

## Appendix T: Final note

Quantum complexity is a rapidly evolving field. The theoretical foundations are well-established, but practical applications remain limited by hardware constraints. As quantum hardware improves and new algorithms are discovered, the relationship between quantum and classical complexity will become clearer.
