---
id: qc-005
title: "Shor's Algorithm and Quantum Fourier Transform"
domain: "Quantum Computing"
subdomain: "Quantum Algorithms"
abstract: "Shor's algorithm for integer factorization and discrete logarithm: the quantum Fourier transform, period finding, modular exponentiation, and the implications for cryptography and quantum complexity."
keywords: ["Shor's algorithm", "quantum Fourier transform", "period finding", "modular exponentiation", "integer factorization", "discrete logarithm", "RSA", "quantum speedup"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Shor, P.W. (1994). 'Algorithms for quantum computation: discrete logarithms and factoring'. FOCS."
  - "Nielsen & Chuang (2010). 'Quantum Computation and Quantum Information'."
  - "Preskill, J. (2018). 'Quantum Computing in the NISQ era'. Quantum."
verification_status: "unverified_draft"
evidence_class: "mathematically_proven"
related: ["qc-001", "qc-003", "qc-004", "qc-006", "qc-008"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/38_QUANTUM_COMPUTING/05_shors_algorithm.md
document_type: document
last_reviewed: 2026-11-25
---

# Shor's Algorithm and Quantum Fourier Transform

## 1. The Factorization Problem

Integer factorization — finding prime factors of a composite number — is believed to be computationally hard for classical computers. The best known classical algorithm (General Number Field Sieve) has sub-exponential complexity, making factorization of large numbers (e.g., 2048-bit RSA keys) infeasible.

Shor's algorithm (1994) demonstrated that quantum computers can factor integers in polynomial time, threatening RSA and other cryptosystems based on factorization or discrete logarithms.

## 2. Shor's Algorithm Overview

Shor's algorithm reduces factorization to period finding, which can be solved efficiently using quantum Fourier transform (QFT).

### 2.1 Algorithm Steps

1. **Choose random a**: Pick a < N (the number to factor), coprime to N.
2. **Period finding**: Find the period r of the function f(x) = a^x mod N.
3. **Check period**: If r is even and a^(r/2) ≢ -1 (mod N), compute gcd(a^(r/2) ± 1, N) to get a factor.
4. **Repeat**: If conditions fail, choose different a and repeat.

### 2.2 Period Finding via QFT

Period finding is the quantum subroutine that provides the speedup:

1. **Superposition**: Create uniform superposition over x: (1/√N)Σ|x⟩|0⟩.
2. **Modular exponentiation**: Compute f(x) = a^x mod N into second register: (1/√N)Σ|x⟩|a^x mod N⟩.
3. **Measure second register**: Collapse to |x₀⟩|a^x₀ mod N⟩ for some x₀.
4. **First register state**: Now contains superposition over x values with same f(x) value: (1/√r)Σ|x₀ + kr⟩.
5. **QFT**: Apply quantum Fourier transform to extract period r.
6. **Measure**: Obtain r with high probability.

## 3. Quantum Fourier Transform (QFT)

### 3.1 Definition

The QFT on n qubits transforms computational basis states to Fourier basis states:

```
QFT|x⟩ = (1/√(2ⁿ)) Σ_{y=0}^{2ⁿ-1} e^(2πixy/2ⁿ) |y⟩
```

The QFT is the quantum analogue of the discrete Fourier transform, with exponential speedup for certain tasks.

### 3.2 QFT Circuit

The QFT circuit consists of:

1. **Hadamard gates**: Create superposition.
2. **Controlled phase rotations**: Apply phases conditioned on other qubits.
3. **SWAP gates**: Reverse qubit order.

For n qubits, QFT requires O(n²) gates.

### 3.3 Inverse QFT

The inverse QFT (IQFT) is used for period finding. It can be implemented with similar complexity.

## 4. Modular Exponentiation

Modular exponentiation computes a^x mod N efficiently:

- **Classical**: O(log x) multiplications using square-and-multiply.
- **Quantum**: Implemented as reversible circuit with O((log N)³) gates.

The quantum circuit computes |x⟩|0⟩ → |x⟩|a^x mod N⟩ in superposition.

## 5. Complexity Analysis

### 5.1 Quantum Complexity

Shor's algorithm runs in O((log N)³) quantum gates, polynomial in the number of bits of N.

### 5.2 Classical Complexity

Best classical factorization algorithms are sub-exponential: L_n[1/3, c] = exp((c+o(1))(ln n)^(1/3)(ln ln n)^(2/3)).

### 5.3 Speedup

For factoring n-bit numbers:
- Classical: sub-exponential in n.
- Quantum: polynomial O(n³).

This exponential speedup is the most dramatic known quantum advantage.

## 6. Applications

### 6.1 Integer Factorization

Factoring large integers breaks RSA encryption. A 2048-bit RSA key would require ~10²⁰ classical operations but only ~10⁶ quantum operations.

### 6.2 Discrete Logarithm

Shor's algorithm also solves discrete logarithm in polynomial time, breaking Diffie-Hellman, ElGamal, and ECC (elliptic curve cryptography).

### 6.3 Period Finding

Period finding has applications in:
- Order finding in groups.
- Abelian hidden subgroup problem.
- Certain lattice problems.

## 7. Implementation Challenges

### 7.1 Qubit Requirements

Shor's algorithm requires ~2n qubits for n-bit numbers, plus ancilla qubits. For RSA-2048, ~4096 qubits needed.

### 7.2 Error Correction

Fault-tolerant quantum computing requires error correction, adding significant overhead. Current estimates suggest ~10⁶ physical qubits for RSA-2048 factoring.

### 7.3 Gate Fidelity

High-fidelity gates are required for long computations. Current NISQ devices have limited coherence and gate errors.

## 8. Post-Quantum Cryptography

Shor's algorithm motivates post-quantum cryptography:

- **Lattice-based**: Learning with Errors (LWE), Ring-LWE.
- **Hash-based**: Lamport signatures, Merkle trees.
- **Code-based**: McEliece cryptosystem.
- **Multivariate**: Oil and Vinegar.
- **Isogeny-based**: Supersingular isogeny Diffie-Hellman.

NIST has standardized several post-quantum cryptographic algorithms (2024).

## 9. Experimental Demonstrations

Shor's algorithm has been demonstrated on small numbers:

- **1994**: First experimental demonstration factoring 15 = 3×5 using NMR.
- **2001**: Factoring 15 using a 7-qubit NMR quantum computer.
- **2012**: Factoring 143 = 11×13 using a photonic quantum computer.
- **2019**: Factoring larger numbers using superconducting qubits.

These demonstrations validate the algorithm but are far from cryptographically relevant sizes.

## 10. Quantum Fourier Transform in Other Algorithms

QFT is used in other quantum algorithms:

- **Quantum phase estimation**: Estimate eigenvalues of unitary operators.
- **Quantum counting**: Count solutions to NP problems.
- **Hidden subgroup problem**: Find hidden structure in functions.

## 11. Summary

Shor's algorithm demonstrates exponential quantum speedup for integer factorization and discrete logarithm, threatening RSA and ECC cryptography. The algorithm reduces factorization to period finding, which is solved efficiently using quantum Fourier transform. While current quantum computers cannot factor cryptographically relevant numbers, the algorithm motivates post-quantum cryptography and represents the most compelling application of quantum computing. Understanding Shor's algorithm is essential for quantum complexity theory, cryptography, and the future of secure communication.

## 12. Worked Example: Factoring N = 21

Let us trace the algorithm concretely. N = 21 = 3 × 7.

**Step 1 — Choose a.** Pick a = 2 (coprime to 21).

**Step 2 — Find the period of f(x) = 2ˣ mod 21.** Compute classically first (the quantum computer does this in superposition):

```
x:    0  1  2  3  4  5  6
2ˣ mod 21: 1, 2, 4, 8, 16, 11, 1, ...
```

The values repeat with period r = 6: f(0) = f(6) = 1.

**Step 3 — Extract a factor.** r = 6 is even, and a^{r/2} = 2³ = 8 ≢ −1 (mod 21). Compute

```
gcd(a^{r/2} − 1, N) = gcd(7, 21) = 7
```

Done: N = 21 = 3 × 7. (The other factor is gcd(a^{r/2}+1, N) = gcd(9, 21) = 3.)

**Why it works.** Since r is the order of a modulo N, a^{r/2} ≢ ±1 (mod N) implies a^{r/2} is a nontrivial square root of 1 mod N — a number x with x² ≡ 1 but x ≢ ±1. Then x−1 and x+1 share factors with N but not with each other, so gcds reveal factors. If r is odd or a^{r/2} ≡ −1, the attempt fails and a new a is chosen; for N = pq (distinct odd primes), at least half of all a values succeed, so expected repetitions are constant.

**The quantum part.** The classical work above is what the quantum computer accelerates: finding r for a 2048-bit N requires evaluating 2ˣ mod N over ~2²⁰⁴⁸ values classically, but the quantum period-finding subroutine does it in polynomial time.

## 13. Period Finding: Why QFT Reveals r

### 13.1 State After Modular Exponentiation

Start with two registers of t ≈ 2 log₂N qubits (first) and log₂N qubits (second):

```
(1/√2^t) Σ_{x=0}^{2^t−1} |x⟩|0⟩  →  (1/√2^t) Σ_x |x⟩|aˣ mod N⟩
```

Measuring the second register yields some value y = a^{x₀} mod N. The first register collapses to a uniform superposition over the arithmetic progression {x₀, x₀+r, x₀+2r, ...} ∩ [0, 2^t):

```
|ψ₁⟩ = (1/√K) Σ_{k=0}^{K−1} |x₀ + kr⟩
```

where K ≈ 2^t/r. Crucially, x₀ is unknown and irrelevant — the *spacing* r is what we want.

### 13.2 Applying QFT and Reading Off r

Apply QFT to |ψ₁⟩. The QFT of a periodic superposition concentrates amplitude on basis states |y⟩ where y·r ≈ 0 (mod 2^t) — i.e., y ≈ j·2^t/r for integers j. Measuring yields (with high probability) a value y ≈ j·2^t/r, from which j/2^t approximates... rearranged: y/2^t ≈ j/r. Since y is measured exactly but the approximation has error < 1/(2r²) when t is chosen large enough (t ≈ 2 log₂N suffices), the **continued fraction expansion** of y/2^t recovers the fraction j/r in lowest terms, and r is read off the denominator.

This is the same mathematics as the classical Fourier sampling view: the first register's amplitude distribution is a Dirichlet kernel peaked at multiples of 2^t/r; QFT converts position-periodicity into momentum-peaks.

### 13.3 Success Probability and Repetitions

The probability that a single run yields a y from which r is recovered is bounded below by a constant (~0.4 or better with the standard analysis; exact bounds depend on the ratio 2^t/r). Repeating O(1) times and taking the most frequent denominator suffices — the algorithm is Monte Carlo with constant expected repetitions.

## 14. The QFT Circuit in Detail

### 14.1 Recursive Structure

For n qubits, label them |x_{n−1} ... x₁ x₀⟩. The QFT is built recursively:

```
QFT_n = SWAP · (H on qubit n−1) · controlled-R₂ on (n−2→n−1) · H on n−2 · ... 
```

Concretely, for each qubit j from most to least significant:

1. Apply H to qubit j.
2. For each less-significant qubit k < j, apply controlled-phase R_k = diag(1, e^{2πi/2^k}) with qubit j as control and qubit k as target — implementing the phase e^{2πi x_j x_k / 2^{j−k+1}} terms of the DFT kernel.
3. After all qubits, apply SWAPs to reverse the order (QFT output is bit-reversed relative to the textbook DFT).

### 14.2 Gate Count

n Hadamards + n(n−1)/2 controlled-phase gates + n/2 SWAPs = O(n²) gates. For Shor's algorithm with t ≈ 2 log₂N qubits in the first register, the QFT contributes O(log²N) gates — negligible compared to modular exponentiation's O(log³N).

### 14.3 Semiclassical QFT

The inverse QFT used in period finding can be implemented **semiclassically**: measure each qubit immediately after its H and phase gates, feed the classical outcome forward as phase corrections to later qubits. This eliminates the need for qubit-to-qubit phase gates beyond nearest-neighbor and reduces coherence requirements — important because long-range controlled-phase gates are among the hardest to implement on superconducting hardware.

## 15. Modular Exponentiation as a Quantum Circuit

### 15.1 Reversibility Requirement

Quantum circuits must be unitary, so we cannot "compute and erase." Modular exponentiation computes |x⟩|0⟩ → |x⟩|aˣ mod N⟩ using only reversible gates. The standard construction:

1. Write x in binary: x = Σ xᵢ 2ⁱ.
2. Then aˣ = ∏ᵢ (a^{2ⁱ})^{xᵢ} — a product of precomputed constants raised to bits of x.
3. For each bit xᵢ, conditionally multiply the output register by a^{2ⁱ} mod N. Each conditional modular multiplication is itself built from O(log N) Toffoli gates implementing a reversible adder/modular reduction.

### 15.2 Complexity

Precompute a^{2ⁱ} mod N classically for i = 0..t−1 (O(t) classical modular exponentiations). The quantum circuit uses O(t · log N · log log N) Toffoli-class gates — overall O(log³N) gates for t = O(log N). The output register needs log₂N qubits plus O(log N) workspace, giving the ~2n-qubit count quoted for RSA-2048 (~4096 qubits, before error correction).

### 15.3 Why Exponentiation Is the Bottleneck

The QFT is cheap; modular exponentiation dominates both qubit count and gate count. Every optimization of Shor's circuit (e.g., Ekerå–Håstad's "windowed" exponentiation reducing Toffoli count, or Gidney's construction claiming ~millions rather than billions of Toffolis for RSA-2048) targets this subroutine. These resource estimates — still far beyond current hardware — guide how many physical qubits a cryptographically relevant quantum computer needs.

## 16. Discrete Logarithm and ECC

The same period-finding core solves the discrete logarithm problem: given g, h = gˣ mod p, find x. Using period finding on f(a, b) = gᵃhᵇ mod p (a two-dimensional period problem solvable by a 2D-QFT variant), Shor's algorithm finds x in polynomial time. Since elliptic-curve cryptography (ECDSA, ECDH, EdDSA) relies on the analogous problem on elliptic-curve groups — and Shor's algorithm generalizes to any abelian group including elliptic-curve groups — a sufficiently large quantum computer breaks essentially all public-key cryptography deployed today except hash-based and code-based schemes.

## 17. Exercises

1. Factor N = 33 by hand: choose a = 2, find the period of 2ˣ mod 33, and extract the factors. (Answer: r = 10, a^{r/2} = 32 ≡ −1 mod 33 — this attempt fails; try a = 5.)
2. For N = 15, a = 7: compute the period of 7ˣ mod 15 and extract factors.
3. Explain why choosing a with ord_N(a) odd guarantees failure, and estimate the probability of success per random a for N = pq.
4. Derive the QFT matrix element QFT_{y,x} = (1/√2ⁿ) e^{2πixy/2ⁿ} and verify unitarity (rows orthonormal).
5. In period finding, suppose t = 8 and r = 5. Compute approximately which y-values have large amplitude after QFT, and check that continued fractions of y/256 recover 5.
6. Research question: why does the semiclassical QFT require the measurement outcomes to be fed forward in a specific order, and what happens if they are delayed?

## 18. Further Reading

- Shor (1994), the original FOCS paper — concise and still the clearest statement.
- Nielsen & Chuang (2010), Section 5.3: period finding and Shor's algorithm in full detail.
- Ekerå & Håstad (2017) and Gidney (2021): modern resource estimates for RSA factoring.

## 19. Additional Worked Examples and Details

### 19.1 Factoring N = 15 with a = 11

N = 15 = 3 × 5. Choose a = 11. Compute powers mod 15:

```
11¹ = 11, 11² = 121 ≡ 1 (mod 15)  → period r = 2
```

r = 2 is even; a^{r/2} = 11¹ = 11 ≡ −4 (mod 15), and −4 ≢ −1. Compute gcd(11−1, 15) = gcd(10,15) = 5 and gcd(11+1, 15) = gcd(12,15) = 3. Both factors recovered. This is the smallest nontrivial Shor instance — factored in early NMR experiments.

Note the edge case a^{r/2} ≡ −1 (mod N) would give gcds of N and 1 — failure. For a = 4 mod 15: 4¹=4, 4²=16≡1, r=2, a^{r/2}=4, gcd(3,15)=3, gcd(5,15)=5 — also works.

### 19.2 Why t ≈ 2 log₂N Qubits Suffice

The continued-fraction recovery needs the measured y/2^t to approximate j/r with error < 1/(2r²). Since r < N (the order divides φ(N) < N), we need 2^t > 2N² roughly — taking t = ⌈2 log₂N⌉ guarantees enough resolution. This is why the first register needs ~2n qubits for an n-bit N, not just n.

### 19.3 Phase Kickback in Period Finding

The QFT in period finding works via phase kickback: after modular exponentiation and measurement of the output register, the first register holds |x₀ + kr⟩ superpositions. The QFT converts the *position* periodicity (period r in x) into *frequency* peaks at multiples of 2^t/r. This is the duality at the heart of all Fourier-based quantum algorithms: Shor's, Simon's, and phase estimation are all instances of "create periodicity, Fourier-transform, read the frequency."

### 19.4 Classical Preprocessing and Postprocessing

Shor's algorithm has substantial classical components:

- **Preprocessing**: choose a, verify gcd(a,N)=1, compute a^{2^i} mod N for the exponentiation circuit.
- **Quantum core**: period finding via QFT (the only part needing a quantum computer).
- **Postprocessing**: continued fractions on measurement outcomes, gcd computations, verification that the candidate factor is nontrivial.

The quantum computer is used only for the period-finding oracle calls — everything else is efficient classical computation. This hybrid structure is typical of quantum algorithms: quantum for the exponentially hard subroutine, classical for orchestration.

### 19.5 Failure Probability Analysis

Each run of period finding succeeds with probability ≥ c for some constant c ≈ 0.4 (varies with analysis). Failure modes: measured y gives a convergent that doesn't yield r (wrong denominator), or r turns out odd, or a^{r/2} ≡ −1. With O(log N) repetitions and classical verification of each candidate factor, the overall algorithm succeeds with probability → 1. The verification step is crucial: we can always check gcd(candidate, N) classically, so wrong quantum answers are caught for free.

## 20. Additional Exercises

7. For N = 33 and a = 2, verify the claim that r = 10 is even but a^{r/2} = 32 ≡ −1 (mod 33), causing failure — then find a working a.
8. Compute the QFT of the 2-qubit state (|00⟩ + |10⟩)/√2 step by step through the circuit (H gates and controlled phases).
9. Explain why measuring the *second* register first (rather than applying QFT to the full state) is essential — what would go wrong if we applied QFT before measurement?
10. For the continued fraction recovery: given y/2^t = 0.10110011...₂, show how to extract candidate fractions and identify r.
11. Estimate the total gate count for Shor's algorithm on a 1024-bit number assuming t = 2048 first-register qubits and O(log³N) for modular exponentiation.
12. Research: what is the current record for the largest number factored by a quantum computer, and what architecture was used?

## 21. Shor's Algorithm Variants and Related Results

### 21.1 Order Finding vs Factoring

The core subroutine — quantum order finding — solves a more general problem: given a and N, find the smallest r such that aʳ ≡ 1 (mod N). Factoring reduces to this via the gcd trick, but order finding also applies directly to:

- **Discrete logarithms** in ℤ_p* (the multiplicative group).
- **Elliptic-curve groups** (for ECC).
- **Class groups** of imaginary quadratic fields — factoring via class-group computations offers an alternative route.

### 21.2 The Hidden Subgroup Framework

Shor's algorithm is an instance of the **hidden subgroup problem (HSP)**: given a function f constant on cosets of a hidden subgroup H ≤ G, find H. For abelian G, QFT solves HSP efficiently. Shor's period finding is HSP over ℤ_N; discrete log is HSP over ℤ_p*; Simon's problem is HSP over ℤ₂ⁿ. The non-abelian HSP remains unsolved efficiently — a major open problem whose solution would have implications for graph isomorphism and lattice problems.

### 21.3 Quantum Algorithms for Other Hard Problems

Beyond factoring, quantum algorithms address:

- ** Pell's equation / class groups**: related number-theoretic problems.
- **Principal ideal problem**: subexponential quantum speedups.
- **Shortest vector problem (approximate)**: some quantum speedups for bounded-distance decoding, relevant to lattice cryptography — though current PQC schemes remain secure against known quantum attacks.

### 21.4 Practical Considerations for Implementation

Real implementations face:

- **Qubit count**: ~2n for n-bit N plus workspace — RSA-2048 needs ~4096 logical qubits.
- **Circuit depth**: modular exponentiation dominates — ~O(n³) gates means ~10¹⁰–10¹² gates for RSA-2048, requiring error rates below ~10⁻¹⁰ per gate without error correction... with surface-code QEC this translates to ~10⁷–10⁸ physical qubits and ~hours of runtime.
- **Classical bottleneck**: decoding and control electronics must keep pace with gate rates (~MHz) — a significant engineering challenge.

### 21.5 Timeline and Impact

The "harvest now, decrypt later" threat: adversaries can record encrypted traffic today and decrypt it when quantum computers mature. This motivates urgent post-quantum migration for long-lived secrets (government, healthcare, financial records). NIST's 2024 standardization of ML-KEM (Kyber), ML-DSA (Dilithium), and SLH-DSA (SPHINCS+) provides the first generation of quantum-resistant algorithms for deployment.
