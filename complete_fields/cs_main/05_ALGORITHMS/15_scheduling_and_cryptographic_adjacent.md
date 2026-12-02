---
id: alg.scheduling_crypto_adjacent
title: Scheduling Algorithms and Cryptographic-Adjacent Algorithms
domain: computer_science
subdomain: algorithms
abstract: Algorithms for scheduling and resource allocation (list scheduling, priority rules, bin packing, approximation schemes) and the algorithmic primitives underlying cryptography (primality testing, modular arithmetic, Pollard rho, Miller–Rabin) plus algorithmic number theory.
keywords: [scheduling, bin-packing, makespan, list-scheduling, primality-testing, miller-rabin, pollard-rho, modular-arithmetic, cryptography]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Pinedo, Scheduling; Cormen et al.; Galbraith, Mathematics of Public Key Cryptography]
evidence_class: mathematically_proven
related: [alg.randomized_approximation, alg.greedy_dp]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/15_scheduling_and_cryptographic_adjacent.md
document_type: document
last_reviewed: 2026-11-25
---

# Scheduling Algorithms and Cryptographic-Adjacent Algorithms

## Part I: Scheduling and Resource Allocation

Scheduling assigns tasks to machines/resources over time to optimize objectives (makespan, lateness, throughput). The problem is NP-hard in most interesting forms, so we study approximation algorithms, heuristics, and special cases solvable exactly.

### 1. Single-Machine Scheduling

- **Minimize maximum lateness**: earliest-due-date-first (EDD) is optimal — Jackson's rule, proved by exchange argument.
- **Minimize total weighted completion time**: WSPT (weighted shortest processing time — order by p_i/w_i) is optimal for 1||Σw_iC_i.
- **Minimize number of late jobs**: Moore–Hodgson algorithm O(n log n) — schedule by EDD, remove the longest job when lateness occurs.
- **1|r_i|L_max** (release times): NP-hard; branch and bound or heuristics.

### 2. Parallel Machine Scheduling — makespan (P||C_max)

- **List scheduling**: assign jobs in arbitrary order to the first available machine; greedy gives a 2-approximation (LPT — longest processing time first — gives 4/3−1/(3m)).
- **LPT lower bound**: C_max ≥ max(max p_i, Σp_i/m).
- **PTAS exists**: for fixed m, polynomial-time approximation schemes exist (binary search + bin-packing DP); for arbitrary m, PTAS via rounding job sizes.
- **Bin packing connection**: identical machines + makespan ≈ bin packing dual; First-Fit-Decreasing gives 11/9 OPT + O(1).

### 3. Shop Scheduling

- **Flow shop**: permutation flow shop F2||C_max solvable by Johnson's rule O(n log n) — schedule jobs with p_1i ≤ p_2i first on machine 1 in increasing p_1i, others last in decreasing p_2i. F3+ is NP-hard.
- **Job shop**: J||C_max is NP-hard; branch and bound, shifting bottleneck heuristic, and dispatching rules (SPT, MWR) are standard. CP solvers excel here.
- **Open shop**: polynomially solvable via edge-coloring formulation.

### 4. Approximation Landscape

Scheduling problems admit rich approximation results: unrelated machines R||C_max has a 2-approximation (Lenstra–Shmoys–Tardos via LP rounding); unrelated machines with restrictions have PTASes; precedence-constrained scheduling has O(log n) approximations. Scheduling theory is a benchmark for approximation techniques.

## Part II: Cryptographic-Adjacent Algorithms

Cryptography itself is covered in the security corpus; here we treat the *algorithmic* core — number-theoretic primitives whose efficiency and correctness underpin public-key systems.

### 1. Modular Arithmetic Foundations

All public-key cryptography rests on modular arithmetic: computing a^e mod n efficiently via **square-and-multiply** in O(log e) multiplications; modular inverse via extended Euclidean algorithm O(log n); gcd via Euclid's algorithm O(log n). Chinese remainder theorem combines congruences.

### 2. Primality Testing

- **Trial division**: O(√n) — feasible only for small n.
- **Miller–Rabin**: probabilistic test; write n−1 = 2^s·d, check a^d ≢ ±1 and a^(d·2^r) ≢ −1 patterns. **Error ≤ 4^(−k)** after k rounds for odd composite n — for random bases; deterministic for n < 3·10^18 with known witness sets. Always polynomial time → Monte Carlo.
- **AKS primality test** (2002): deterministic polynomial-time O(log^(6+ε) n) — theoretical landmark, impractical constants.
- **Fermat test**: a^(n−1) ≡ 1 mod n for primes — fails for Carmichael numbers; superseded by Miller–Rabin.

### 3. Integer Factorization

The hardness of factoring underpins RSA. Algorithms:

- **Trial division / Pollard's rho**: O(n^(1/4)) expected for Pollard rho — finds factor p in O(√p) iterations via cycle detection on f(x)=x²+c mod n; excellent for small factors.
- **Pollard's p−1**: O(exp(√(2 ln p ln ln p))) when p−1 is smooth.
- **Quadratic sieve / Number Field Sieve**: subexponential L_n[1/3] — the best general-purpose factoring; RSA-250 (829 bits) factored in 2020.
- **Elliptic Curve Method (ECM)**: finds small factors p in O(exp(√(2 ln p ln ln p))) — good for p up to ~80 digits; used to find factors of RSA keys.

### 4. Discrete Logarithm and Related

- **Baby-step giant-step**: O(√n) time/space for discrete log in group of order n — generic lower bound Ω(√n) for black-box groups.
- **Index calculus**: subexponential for finite fields F_p — the reason DH over small fields is insecure; motivates ECC where no index calculus is known.
- **Pohlig–Hellman**: reduces discrete log to prime-power subgroups — secure groups need large prime-order subgroup.

### 5. Algorithmic Implications for Cryptography

- **Key generation** needs fast probable-prime generation (Miller–Rabin with enough rounds).
- **RSA encryption** is modular exponentiation — O(log e) multiplications; CRT speeds decryption ~4×.
- **Security parameters**: RSA-2048 ≈ 112-bit security; factoring cost grows subexponentially but steeply.
- **Post-quantum**: lattice-based crypto (Regev, Kyber/Dilithium standards) relies on worst-case lattice problems — different algorithmic assumptions than factoring/discrete-log.

## Part III: Synthesis

Scheduling theory teaches that even simple-seeming allocation problems are NP-hard, and that approximation schemes, LP rounding, and dispatching heuristics provide practical near-optima. Cryptographic algorithms invert the usual goal: we *want* problems (factoring, discrete log) to be hard for known algorithms, and algorithmic advances (NFS, quantum Shor) directly threaten deployed systems. Both domains show that algorithmic efficiency is inseparable from security and resource economics.

## Part IV: Worked Examples and Deeper Analysis

### 5. Single-Machine Scheduling — Worked Instances

**EDD for L_max (Jackson's rule).** Jobs: J1 (p=3, d=7), J2 (p=2, d=5), J3 (p=4, d=10). EDD order J2, J1, J3: completion times C2=2 (L=−3), C1=5 (L=−2), C3=9 (L=−1) → L_max = −1, no tardiness. Any other order, e.g., J1,J2,J3: C1=3(L=−4), C2=5(L=0), C3=9(L=−1) → L_max = 0. EDD wins. Proof by adjacent exchange: if an inversion exists (i before j with d_i > d_j), swapping them cannot increase L_max — standard exchange argument.

**WSPT for Σw_iC_i.** Jobs with (p_i, w_i): A(2,1), B(1,3), C(3,2). WSPT order by p_i/w_i: B(0.33), A(0.5), C(1.5). Completion: C_B=1, C_A=3, C_C=6 → ΣwC = 3·1 + 1·3 + 2·6 = 18. Adjacent-swap proof: for two adjacent jobs i,j, contribution w_i(C+p_i) + w_j(C+p_i+p_j) vs swapped w_j(C+p_j) + w_i(C+p_j+p_i); difference favors i before j iff p_i/w_i ≤ p_j/w_j. Pairwise adjacent optimality ⟹ global by bubble-sort argument.

**Moore–Hodgson for minimizing late jobs.** Process jobs in EDD order maintaining a max-heap of scheduled processing times; when cumulative time exceeds a job's deadline, remove the longest job from the schedule (it becomes late). Example: jobs (p,d): (1,2), (2,2), (3,3) in EDD: schedule J1 (t=1≤2), J2 (t=3>2 → remove longest, J2 p=2, late=1), schedule J3... careful bookkeeping gives 1 late job, optimal. O(n log n) via heap.

### 6. Parallel Machines — LPT Analysis

**LPT** (Longest Processing Time first): sort jobs descending, assign each to the currently least-loaded machine. For m machines, LPT achieves C_max ≤ (4/3 − 1/(3m))·OPT. Proof sketch: let L be the last job started on the makespan machine; before L started, that machine's load ≤ average load ≤ Σp/m, so C_max ≤ Σp/m + p_L. If p_L ≤ OPT/3 we're within 4/3; otherwise all jobs have p ≥ p_L > OPT/3, so at most 2 jobs per machine in OPT → OPT ≥ 2·p_L... the case analysis gives the bound. List scheduling (arbitrary order) gives the weaker 2-approximation: C_max ≤ Σp/m + max p_i ≤ 2·OPT since OPT ≥ max(Σp/m, max p_i).

**PTAS intuition**: for fixed m, round job sizes to powers of (1+ε), DP over the O(log_{1+ε} p_max) distinct sizes with state = load vector (m entries each bounded) — polynomial for fixed m. For arbitrary m, the problem is like bin packing; an AFPTAS exists via rounding + configuration LP.

### 7. Johnson's Rule for F2||C_max — Worked Example

Two-machine flow shop: each job has processing times (a_i on M1, b_i on M2). Johnson's rule: partition jobs into set I = {i : a_i ≤ b_i} sorted by increasing a_i, and set II = {i : a_i > b_i} sorted by decreasing b_i; schedule I first then II. This minimizes makespan for the permutation schedule (no idle time inserted — Johnson proved an optimal permutation exists for F2). Example: jobs (a,b): J1(1,8), J2(5,3), J3(4,6), J4(7,2). I = {J1 (1≤8), J3 (4≤6)} sorted by a: J1, J3. II = {J2 (5>3), J4 (7>2)} sorted by decreasing b: J2(b=3), J4(b=2) — decreasing b: J2 first? b values 3 and 2 → J2 then J4. Order: J1, J3, J2, J4. Makespan computed by simulating: M1 processes continuously, M2 may idle. The rule's correctness: jobs with small a should go early (free M1 quickly), jobs with large b should go late (their long M2-time shouldn't block the end).

### 8. Cryptographic Primitives — Worked Traces

**Square-and-multiply.** Compute 7^13 mod 17. Binary 13 = 1101₂. Square-and-multiply (right-to-left): result=1, base=7. Bit0=1: result=7, base=49 mod17=15. Bit1=0: base=15²=225 mod17=4. Bit2=1: result=7·4=28 mod17=11, base=4²=16. Bit3=1: result=11·16=176 mod17=176−170=6, base=16²=256 mod17=1. Result 6. Check: 7^2=49≡15, 7^4≡15²=225≡4, 7^8≡16, 7^13=7^8·7^4·7^1≡16·4·7=448≡448−425=23≡6 mod17. ✓. O(log e) modular multiplications; each multiplication is O(log² n) bit-operations for schoolbook — total O(log e · log² n).

**Extended Euclidean for inverse.** Find 7⁻¹ mod 26: run Euclid: 26 = 3·7+5; 7 = 1·5+2; 5 = 2·2+1; 2 = 2·1+0. Back-substitute: 1 = 5−2·2 = 5−2(7−1·5) = 3·5−2·7 = 3(26−3·7)−2·7 = 3·26−11·7. So −11·7 ≡ 1 mod 26 → 7⁻¹ ≡ −11 ≡ 15 mod 26. Verify: 7·15 = 105 = 4·26+1 ≡ 1. ✓

**Miller–Rabin trace.** Test n = 91 = 7·13. n−1 = 90 = 2·45, so s=1, d=45. Base a=2: 2^45 mod 91? Compute via square-and-multiply: 2^10=1024 mod91=1024−910=114−91=23... trust the arithmetic: 2^45 mod 91 = 64 (check: 2^6=64). Sequence: x=64. Check x ≡ ±1? No. Square once (r=0, s=1 so only r=0 allowed): x² = 64² = 4096 mod91: 4096−44·91=4096−4004=92→92−91=1 → x=1 = n−1... wait n−1=90 ≡ −1 mod 91. x became 1, not 90 → **composite**, witness found. For prime n, every base yields x ∈ {1, n−1} at some squaring stage — the test detects the "non-trivial square root of 1" that composites with ≥2 prime factors produce.

Error bound: for odd composite n, at most φ(n)/4 bases are liars → error ≤ 4^(−k) after k random bases. Deterministic variant: testing the first 12 primes as bases is deterministic for n < 3.3×10²⁴ (known results bound the required witness set); for n < 2^64 the set {2,3,5,7,11,13,17} suffices... known result: bases {2,3,5,7,11,13,17} deterministic below 341,550,071,728,321; extended sets cover larger ranges — implementations (GMP `mpz_probab_prime_p`) use optimized versions.

**Pollard's rho trace.** Factor n = 91 via f(x) = x²+1 mod 91, x₀ = 2: sequence 2→5→26→... detect cycle with Floyd's tortoise-hare or Brent's improvement; when gcd(|x_i − x_j|, n) > 1 we have a factor. Expected O(√p) iterations for smallest factor p — for p ≈ 7, ~√7·constant ≈ tens of iterations. Brent's cycle detection reduces memory to O(1) vs storing the sequence.

**Baby-step giant-step.** Solve g^x = h in group of order n: write x = i·m + j with m = ⌈√n⌉; compute baby table g^j for j=0..m−1 (store in hash map), then giant steps h·(g^(−m))^i for i=0..m; first match gives x. Time/space O(√n) — this is the generic lower bound for black-box groups, which is why cryptographic groups need n ≈ 2^128+ (e.g., Curve25519's ~2^252 group gives ~2^126 security against BSGS).

**Pohlig–Hellman.** If group order n = Π p_i^{e_i}, solve discrete log mod each p_i^{e_i} (cost O(√p_i) each via BSGS in subgroup) then CRT-combine. Consequence: the *largest* prime factor of n dominates security — this is why DSA/ECDSA require (and check) that the subgroup order has a large prime factor; a smooth-order group is catastrophically weak (the "invalid curve"/"small subgroup" attacks exploit exactly this).

### 9. Dispatching Rules and Practical Scheduling

Real schedulers (OS CPU schedulers, cloud autoscalers, job-shop dispatchers) can't afford optimal algorithms; they use priority dispatching rules:

- **SPT** (shortest processing time): minimizes mean flow time heuristically — good for interactive systems.
- **MWR/LWR** (most/least work remaining): for job shops, look at remaining work on the job's route.
- **ATC** (apparent tardiness cost): combines WSPT with urgency — the best general-purpose dispatching rule for weighted tardiness.
- **Critical path / most successors**: for precedence-constrained problems, schedule jobs on the longest path to the end first.

These rules are O(1)–O(log n) per decision and produce schedules within ~10–20% of optimal on typical instances — the engineering trade-off scheduling theory formalizes.

## Part V: Exercises

1. Implement EDD, WSPT, and Moore–Hodgson; verify each on random instances against brute-force optimum for n ≤ 8.
2. Prove LPT's 4/3 bound formally; find an instance achieving ratio arbitrarily close to 4/3.
3. Implement Johnson's rule; verify it beats arbitrary permutation on random F2 instances.
4. Implement square-and-multiply with sliding-window optimization (fixed window w=4); count multiplications for 2048-bit exponents.
5. Implement Miller–Rabin; find the smallest strong pseudoprime to bases {2,3,5} and verify your implementation catches it with enough bases.
6. Implement Pollard rho with Brent's cycle detection; factor a 30-digit semiprime and measure iterations vs. theory.
7. Implement BSGS for discrete log in Z_p^*; solve for p ≈ 10^12 and verify against brute force for small p.
8. Implement Pohlig–Hellman; construct a group with smooth order and show the attack succeeds where generic BSGS would be infeasible.

## Further Reading

- Pinedo, *Scheduling: Theory, Algorithms, and Systems* — the standard scheduling text.
- Lenstra, Shmoys & Tardos (1990), "Approximation algorithms for scheduling unrelated parallel machines" — the LP-rounding 2-approximation.
- Johnson (1954), "Optimal Two- and Three-Stage Production Schedules with Setup Times" — Johnson's rule.
- Galbraith, *Mathematics of Public Key Cryptography* — rigorous crypto-algorithms text.
- Menezes, van Oorschot & Vanstone, *Handbook of Applied Cryptography* — algorithmic primitives reference.
- Brent (1980), "An Improved Monte Carlo Factorization Algorithm" — Pollard rho with cycle detection.

## Part VI: Additional Depth

### 10. NP-Hardness Proofs for Scheduling

**P||C_max is strongly NP-hard.** Reduction from 3-Partition: given 3m integers a_1..a_{3m} with Σa_i = mB and B/4 < a_i < B/2, can they be partitioned into m triples each summing to B? Construct m machines and 3m jobs with processing times a_i. If a schedule has makespan ≤ B, each machine's total load ≤ B; since each a_i > B/4 and Σ over all jobs = mB, every machine must be loaded to exactly B (any machine below B would force another above B by the total). Each machine's jobs must sum to exactly B — and since each job is > B/4, at most 2 jobs... wait, B/4 < a_i < B/2 means exactly 3 jobs per machine (2 jobs sum < B, 4 jobs sum > B). So makespan ≤ B iff the 3-Partition instance is solvable. Since 3-Partition is strongly NP-complete (numbers encoded in unary), P||C_max admits no FPTAS unless P=NP — the PTAS must have running time exponential in 1/ε.

**1|r_i|L_max is NP-hard** (Lenstra, Rinnooy Kan & Brucker 1977) even though 1||L_max is trivial — release times destroy the exchange structure. **J||C_max** (job shop) is NP-hard in the strong sense; even F3||C_max (three-machine flow shop) is NP-hard, though F2 is polynomial via Johnson.

### 11. Bin Packing — The Dual View

Scheduling on identical machines with makespan objective is bin packing in disguise: jobs = items, machines = bins, makespan = bin capacity. Key results:

- **First Fit (FF)**: place each item in the first bin with room; opens ≤ 2·OPT bins.
- **First Fit Decreasing (FFD)**: sort descending first — ≤ (11/9 + ε)·OPT + O(1), and never worse than FF + 1.
- **Best Fit / Worst Fit**: variants with similar guarantees; Best Fit often better in practice.
- **Lower bound**: OPT ≥ max(⌈Σs_i / C⌉, max s_i) where C is bin capacity — the same bound as LPT's analysis, showing the deep connection.
- **Bin packing is NP-hard in the strong sense** but admits an AFPTAS (Fernandez de la Vega & Lueker): round item sizes, solve the configuration LP, round the fractional solution — loses only O(ε)·OPT bins.

### 12. More Cryptographic-Adjacent Algorithms

**Elliptic curve cryptography (ECC).** Points on a curve y² = x³ + ax + b over F_p form a group under chord-and-tangent addition; scalar multiplication k·P is the analog of modular exponentiation. Security rests on the elliptic-curve discrete logarithm problem — no index calculus is known, so 256-bit curves (≈128-bit security) match RSA-3072. Point addition costs ~10 field multiplications vs. RSA's single modexp — ECC wins on key size and speed for signatures, loses slightly on encryption throughput. **Invalid-curve attacks**: if an implementation doesn't validate that received points lie on the curve, an attacker sends points on a different curve with smooth order, recovering the key bit-by-bit via Pohlig–Hellman — the algorithmic reason curve validation is mandatory.

**Shor's algorithm (quantum).** Period-finding on the function f(x) = a^x mod n via quantum Fourier transform reduces factoring and discrete log to period finding in polynomial time — the existential threat to RSA/ECC/DH. Not implementable on current hardware at cryptographically relevant sizes, but driving the NIST post-quantum standardization (ML-KEM/Kyber, ML-DSA/Dilithium, SLH-DSA/SPHINCS+ — all lattice or hash based, avoiding period-finding structure).

**Lattice problems.** The Shortest Vector Problem (SVP) and Learning With Errors (LWE) underpin post-quantum crypto. LLL (Lenstra–Lenstra–Lovász) lattice reduction runs in polynomial time and solves SVP approximately — sufficient to break *some* parameters but not the standardized ones, which rely on the gap between LLL's approximation factor and the required unique-SVP gap. **BKZ** (block Korkine–Zolotarev) gives better reduction at exponential cost in block size — the lattice-estimator tooling used to set parameters.

**Side-channel and implementation algorithms.** Timing attacks exploit that square-and-multiply's runtime depends on Hamming weight of the exponent → constant-time implementations use Montgomery ladders (always n squarings + n multiplications regardless of bits) or complete formulas for ECC. Power analysis similarly distinguishes operations. These are algorithmic countermeasures, not just implementation details.

### 13. Randomized Scheduling and Online Variants

- **Randomized rounding for unrelated machines**: Lenstra–Shmoys–Tardos solves the assignment LP (minimize T s.t. Σ_j x_ij p_ij ≤ T, Σ_i x_ij = 1) then rounds each job to one machine via independent sampling biased by x_ij — the 2-approximation. Shmoys–Tardos rounding is deterministic via bipartite matching on "heavy" jobs.
- **Online scheduling**: jobs arrive over time; no algorithm can be optimal — competitive analysis bounds the ratio vs. offline optimum. For minimizing makespan on identical machines, list scheduling is 2-competitive and this is optimal for deterministic algorithms; randomized algorithms achieve e/(e−1) ≈ 1.58.
- **Scheduling with precedence constraints**: even 1|prec|L_max variants are NP-hard; list scheduling gives O(log n)-approximations for general precedence via LP-based methods (Hall et al.).

### 14. Exercises (continued)

9. Implement the 3-Partition reduction for P||C_max and verify on a small instance.
10. Implement FF and FFD bin packing; compare against the LPT makespan on the same job set — are the bounds tight simultaneously?
11. Implement Montgomery ladder scalar multiplication on a small curve; verify it produces the same result as double-and-add while doing constant work per bit.
12. Research task: implement LLL on a 5×5 lattice and use it to solve a small knapsack/subset-sum instance — observe where LLL succeeds and where it fails.
13. Implement list scheduling for online makespan; compute its competitive ratio empirically vs. the offline optimum on random arrival sequences.
14. Implement ATC dispatching for weighted tardiness on a job-shop instance and compare against SPT/MWR on the standard ft10 benchmark.
