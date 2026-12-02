---
id: dm-number-theory-basics
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Number Theory: Fundamentals for Computing"
domain: discrete_mathematics
subdomain: number_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Elementary number theory relevant to computing: divisibility, GCD/LCM, prime numbers, modular arithmetic, Fermat's little theorem, Euler's theorem, and cryptographic applications."
keywords: [number theory, divisibility, GCD, LCM, primes, modular arithmetic, Fermat, Euler, cryptography]
sources: [Rosen "Elementary Number Theory", Hardy & Wright "An Introduction to the Theory of Numbers", Koblitz "A Course in Number Theory and Cryptography"]
related: [dm-modular-arithmetic, mf-cryptography, dm-combinatorics-counting]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/08_number_theory_basics.md
document_type: document
last_reviewed: 2026-11-24
---

# Number Theory: Fundamentals for Computing

## 1. Divisibility

An integer $a$ is **divisible** by nonzero integer $d$ (written $d \mid a$) if $a = dk$ for some integer $k$.

### Properties
- $1 \mid a$ for all $a$; $a \mid 0$ for all $a$
- If $a \mid b$ and $b \mid c$, then $a \mid c$ (transitivity)
- If $a \mid b$ and $a \mid c$, then $a \mid (b + c)$ and $a \mid (b - c)$
- If $a \mid b$, then $ac \mid bc$ for any $c$
- If $a \mid b$ and $b \mid a$, then $a = \pm b$

### Division algorithm

For integers $a$ and $d > 0$, there exist unique $q$ (quotient) and $r$ (remainder) such that:
$$a = dq + r, \quad 0 \leq r < d$$

We write $a \bmod d = r$.

## 2. GCD and LCM

The **greatest common divisor** $\gcd(a, b)$ is the largest positive integer dividing both $a$ and $b$. The **least common multiple** $\text{lcm}(a, b)$ is the smallest positive integer divisible by both.

### Euclidean algorithm

$\gcd(a, b) = \gcd(b, a \bmod b)$, with $\gcd(a, 0) = a$.

**Proof**: if $d \mid a$ and $d \mid b$, then $d \mid (a - qb) = a \bmod b$.

**Example**: $\gcd(48, 18) = \gcd(18, 12) = \gcd(12, 6) = \gcd(6, 0) = 6$.

**Complexity**: $O(\log \min(a,b))$ — very efficient.

### Extended Euclidean algorithm

Finds $x, y$ such that $\gcd(a, b) = ax + by$ (Bézout's identity). Useful for modular inverses.

### Relationship

$$\gcd(a, b) \cdot \text{lcm}(a, b) = |a \cdot b|$$

## 3. Prime numbers

A **prime** is an integer $> 1$ divisible only by 1 and itself. Primes are the "atoms" of integers — every integer $> 1$ factors uniquely into primes (Fundamental Theorem of Arithmetic).

### Prime counting

$\pi(n)$ = number of primes $\leq n$. By Prime Number Theorem: $\pi(n) \sim n / \ln n$ — primes become sparser but infinitely many exist (Euclid's proof).

### Important primes for computing

- **Mersenne primes**: $2^p - 1$ for prime $p$ — used in cryptography, hashing
- **Safe primes**: $p$ such that $(p-1)/2$ is also prime — used in Diffie-Hellman
- **Strong primes**: resistant to certain factoring attacks

## 4. Modular arithmetic

### Definition

$a \equiv b \pmod{m}$ ("a congruent to b mod m") means $m \mid (a - b)$.

### Properties
- Reflexive: $a \equiv a \pmod{m}$
- Symmetric: $a \equiv b \pmod{m} \to b \equiv a \pmod{m}$
- Transitive: $a \equiv b \pmod{m} \wedge b \equiv c \pmod{m} \to a \equiv c \pmod{m}$
- Compatible with operations: if $a \equiv b$ and $c \equiv d$, then $a+c \equiv b+d$, $ac \equiv bd$

### Modular inverse

$a$ has a multiplicative inverse mod $m$ iff $\gcd(a, m) = 1$. The inverse $a^{-1}$ satisfies $a a^{-1} \equiv 1 \pmod{m}$. Found via extended Euclidean algorithm.

## 5. Fermat's little theorem

**Theorem**: If $p$ is prime and $a$ is not divisible by $p$, then:
$$a^{p-1} \equiv 1 \pmod{p}$$

**Corollary**: $a^p \equiv a \pmod{p}$ for all $a$.

**Applications**:
- **Primality testing**: if $a^{n-1} \not\equiv 1 \pmod{n}$ for some $a$, then $n$ is composite (Fermat test — not sufficient, see Carmichael numbers)
- **RSA**: security relies on difficulty of computing $d = e^{-1} \pmod{(p-1)(q-1)}$
- **Miller-Rabin test**: probabilistic primality test using Fermat's theorem

## 6. Euler's theorem

**Theorem**: If $\gcd(a, n) = 1$, then:
$$a^{\phi(n)} \equiv 1 \pmod{n}$$
where $\phi(n)$ is Euler's totient function.

**Euler's totient** $\phi(n)$ = number of integers in $\{1, \ldots, n\}$ coprime to $n$.

**Properties**:
- $\phi(p) = p - 1$ for prime $p$
- $\phi(p^k) = p^k - p^{k-1}$
- $\phi(mn) = \phi(m)\phi(n)$ if $\gcd(m,n) = 1$ (multiplicative)

**Generalization of Fermat**: Fermat's little theorem is the special case $n = p$ prime.

## 7. Chinese remainder theorem

**Theorem**: If $m_1, m_2, \ldots, m_k$ are pairwise coprime, then for any $a_1, \ldots, a_k$ there exists a unique $x \pmod{m_1 m_2 \cdots m_k}$ such that:
$$x \equiv a_i \pmod{m_i} \text{ for all } i$$

**Applications**:
- **CRT-based algorithms**: combine solutions modulo different primes
- **Secret sharing**: Shamir's scheme uses polynomial evaluation mod primes
- **Garner's algorithm**: efficient CRT reconstruction

## 8. Number theory in cryptography

### RSA

- **Key generation**: choose primes $p, q$; compute $n = pq$, $\phi(n) = (p-1)(q-1)$; choose $e$ coprime to $\phi(n)$; compute $d = e^{-1} \pmod{\phi(n)}$
- **Encryption**: $c = m^e \pmod{n}$
- **Decryption**: $m = c^d \pmod{n}$
- **Security**: based on difficulty of factoring $n$ — if you know $p, q$, you can compute $d$

### Diffie-Hellman

- **Setup**: public prime $p$ and generator $g$
- **Key exchange**: Alice sends $g^a$, Bob sends $g^b$; shared secret $= g^{ab} \pmod{p}$
- **Security**: based on difficulty of discrete logarithm problem

### Elliptic curve cryptography

- **Setup**: elliptic curve $y^2 = x^3 + ax + b \pmod{p}$
- **Key exchange**: similar to DH but on curve points
- **Security**: based on difficulty of elliptic curve discrete logarithm — smaller keys for same security

## 9. Algorithms

### Primality testing

- **Trial division**: check divisibility up to $\sqrt{n}$ — $O(\sqrt{n})$
- **Miller-Rabin**: probabilistic, $O(\log^3 n)$ — used in practice
- **AKS**: deterministic polynomial time — $O(\log^6 n)$, impractical but theoretical breakthrough

### Factorization

- **Trial division**: $O(\sqrt{n})$
- **Pollard's rho**: $O(\sqrt[4]{n})$ expected — good for small factors
- **Quadratic sieve**: $O(e^{\sqrt{\ln n \ln \ln n}})$ — best classical for large numbers
- **General number field sieve**: fastest known — used to factor RSA-250 (829 bits) in 2020

## 10. Applications in computing

### Hashing

- **Universal hashing**: use modular arithmetic for hash functions
- **Consistent hashing**: distribute keys across servers using modular arithmetic
- **Bloom filters**: use modular hashing for membership testing

### Random number generation

- **Linear congruential generators**: $x_{n+1} = (ax_n + c) \pmod{m}$
- **Mersenne Twister**: uses Mersenne primes for period $2^{19937} - 1$

### Error-correcting codes

- **Reed-Solomon codes**: polynomial evaluation over finite fields
- **CRC**: cyclic redundancy check using polynomial division mod 2

## 11. Proofs of the central theorems

### Fermat's little theorem, proved

**Theorem.** If $p$ is prime and $p \nmid a$, then $a^{p-1} \equiv 1 \pmod p$.

**Proof.** Consider $S = \{1a, 2a, \ldots, (p-1)a\} \bmod p$. Each element is nonzero mod $p$ (if $ka \equiv 0$ then $p \mid k$ or $p \mid a$, both excluded), and they are distinct: $ia \equiv ja \Rightarrow (i-j)a \equiv 0 \Rightarrow i \equiv j \pmod p$ since $a$ is invertible. So $S$ is a permutation of $\{1, \ldots, p-1\}$, and
$$\prod_{k=1}^{p-1} (ka) \equiv \prod_{k=1}^{p-1} k \pmod p \;\Rightarrow\; a^{p-1} \prod_{k=1}^{p-1} k \equiv \prod_{k=1}^{p-1} k \pmod p.$$
Since $\prod k \not\equiv 0 \pmod p$, cancel it: $a^{p-1} \equiv 1$. $\square$

**Corollary.** $a^p \equiv a \pmod p$ for all $a$: if $p \mid a$ both sides are $0$; else multiply by $a$.

### Euler's theorem, proved

**Theorem.** If $\gcd(a,n) = 1$, then $a^{\phi(n)} \equiv 1 \pmod n$.

**Proof.** Same argument as Fermat using the reduced residue system $R_n = \{k \in \{1,\ldots,n\} : \gcd(k,n) = 1\}$, which has $\phi(n)$ elements. Multiplication by $a$ permutes $R_n$ mod $n$ (it preserves coprimality and is injective since $a$ is invertible mod $n$). Hence $\prod_{k \in R_n} (ka) \equiv \prod_{k \in R_n} k$, giving $a^{\phi(n)} \equiv 1$. $\square$

### Chinese remainder theorem, proved

**Theorem.** If $\gcd(m_i, m_j) = 1$ for $i \neq j$, the system $x \equiv a_i \pmod{m_i}$ has a unique solution mod $M = \prod m_i$.

**Proof.** Existence by induction on $k$: for $k = 2$, $x = a_1 + m_1 t$ requires $m_1 t \equiv a_2 - a_1 \pmod{m_2}$; since $\gcd(m_1, m_2) = 1$, $m_1$ has an inverse mod $m_2$, giving $t$. For the step, combine the first $k-1$ congruences into $x \equiv A \pmod{M'}$ and solve the 2-congruence system with $m_k$ — coprimality $\gcd(M', m_k) = 1$ holds since each $m_i$ is coprime to $m_k$. Uniqueness: two solutions differ by a multiple of each $m_i$, hence of $M$ by coprimality. $\square$

**Explicit formula.** $x \equiv \sum_i a_i M_i N_i \pmod M$ where $M_i = M/m_i$ and $N_i = M_i^{-1} \bmod m_i$ — each term vanishes mod $m_j$ for $j \neq i$ and equals $a_i$ mod $m_i$.

### Worked example: CRT in action

Solve $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$, $x \equiv 2 \pmod 7$. $M = 105$, $M_1 = 35$ ($35 \equiv 2 \pmod 3$, inverse $2$), $M_2 = 21$ ($21 \equiv 1 \pmod 5$, inverse $1$), $M_3 = 15$ ($15 \equiv 1 \pmod 7$, inverse $1$). Then $x \equiv 2\cdot35\cdot2 + 3\cdot21\cdot1 + 2\cdot15\cdot1 = 140 + 63 + 30 = 233 \equiv 23 \pmod{105}$. Check: $23 \bmod 3 = 2$, $23 \bmod 5 = 3$, $23 \bmod 7 = 2$. $\square$

## 12. Algorithms and cryptographic details

### The Euclidean algorithm's complexity

Each step replaces $(a,b)$ with $(b, a \bmod b)$ where $a \bmod b < b \le a$. The pair $(a,b)$ shrinks by at least the Fibonacci ratio: if $a \ge b$ then $a \bmod b \le a - b$, and consecutive remainders satisfy $r_{i+1} < r_i$ with $r_{i+1} \le r_{i-1} - r_i$-type bounds forcing $r_i \le F_{k-i}$ — hence the number of steps is $O(\log a)$, specifically $\le 5 \log_{10} a + O(1)$ (Lamé's theorem). This is why GCD is effectively free even for 2048-bit RSA moduli.

### Miller–Rabin in detail

Write $n - 1 = 2^s d$ with $d$ odd. For base $a$: compute $x = a^d \bmod n$; if $x \equiv 1$ or $x \equiv n-1$, pass; else square up to $s-1$ times looking for $n-1$; failure proves compositeness. **Theorem (correctness):** if $n$ is composite and the test passes for base $a$, then $a$ is a **strong liar**; at most $\varphi(n)/4$ of the bases in $\{1,\ldots,n-1\}$ are strong liars (Monier–Rabin bound), so $k$ random bases give error $\le 4^{-k}$ — deterministic for fixed small bases below known bounds (testing first 12 prime bases proves primality for $n < 3.3 \times 10^{24}$, enough for all practical RSA key sizes... actually sufficient through 64-bit; for 1024-bit keys probabilistic with 40+ rounds is standard).

**Carmichael numbers** ($n$ composite with $a^{n-1} \equiv 1$ for all coprime $a$ — e.g., 561, 1105, 1729) defeat the Fermat test but not Miller–Rabin, which is why MR is the standard.

### RSA, worked

Take $p = 61$, $q = 53$: $n = 3233$, $\phi = 60 \cdot 52 = 3120$. Choose $e = 17$ (coprime to 3120). Extended Euclid gives $d = 2753$ since $17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$. Encrypt $m = 65$: $c = 65^{17} \bmod 3233 = 2790$. Decrypt: $2790^{2753} \bmod 3233 = 65$. $\square$ The security rests on: given only $n$, recovering $p, q$ (hence $\phi$, hence $d$) requires factoring — subexponential classically (NFS), exponential on quantum computers (Shor).

### Discrete logarithm and Diffie–Hellman

DH security = hardness of DLP: given $g, g^a, g^b \in \mathbb{F}_p^\times$ find $g^{ab}$. Best classical algorithms are subexponential (index calculus, NFS-DL — this is why DH needs $\ge 2048$-bit $p$ for ~112-bit security); Shor's algorithm solves DLP in polynomial time on a quantum computer — the motivation for post-quantum cryptography (lattice-based schemes like CRYSTALS-Kyber, code-based like Classic McEliece).

## 13. Primality, distribution of primes, and open problems

### Why primality testing is polynomial but factoring is not

Primality is in **P** (AKS, 2002 — deterministic $\widetilde{O}(\log^{7.5} n)$, later improved), while factoring is not known to be in P and is not NP-complete either — it sits in the limbo of **NP ∩ coNP** (a factorization is easy to verify, and compositeness has short certificates via Pratt certificates). This asymmetry — easy to prove prime, hard to factor — is exactly what RSA exploits: key generation needs only primality proofs.

### Distribution of primes

The **Prime Number Theorem** ($\pi(x) \sim x/\ln x$, Hadamard–de la Vallée Poussin 1896) says primes thin out logarithmically. Stronger results: **Bertrand's postulate** (proven by Chebyshev, later Erdős's elementary proof) — for every $n > 1$ there is a prime in $(n, 2n)$; this guarantees prime gaps are at most a factor of 2 multiplicatively and is used to bound the search for safe primes in DH parameter generation. **Prime gaps** conjecturally $O(\log^2 n)$ on average (Cramér's model); the largest known prime-gap records come from Maynard/Tao bounded-gaps results ($\liminf (p_{n+1} - p_n) \le 246$).

### Arithmetic functions

- **Möbius $\mu(n)$**: $(-1)^k$ if $n$ is a product of $k$ distinct primes, $0$ if squareful. Key to inclusion–exclusion over divisibility posets: $\sum_{d \mid n} \mu(d) = [n = 1]$, the basis of the Möbius inversion formula.
- **Divisor function $\tau(n)$**, **sum-of-divisors $\sigma(n)$**: $n$ is perfect iff $\sigma(n) = 2n$ (6, 28, 496, 8128 known); odd perfect numbers are unknown — a famous open problem.
- **Euler's totient** multiplicativity: $\phi(mn) = \phi(m)\phi(n)$ for coprime $m,n$ — proof: the units of $\mathbb{Z}_{mn}$ correspond via CRT to pairs of units of $\mathbb{Z}_m \times \mathbb{Z}_n$.

### Exercises (continued)

9. Prove Bertrand's postulate's consequence: there is always a prime between $n$ and $2n$, and use it to argue that a random odd number near $2^{256}$ has a prime within a factor-2 window — relevant to RSA prime generation.
10. Show $\sum_{d \mid n} \mu(d) = [n=1]$ by grouping divisors in pairs $d, n/d$.
11. Prove that $\phi(n) \le n - \sqrt{n}$ for composite $n > 4$ — a bound used in analyses of RSA's $\phi$ secrecy (knowing $\phi(n)$ approximately reveals $p+q$).
12. Explain why knowing $ed \equiv 1 \pmod{\phi(n)}$ vs. mod $\lambda(n)$ (Carmichael) matters for RSA correctness — both work, but $\lambda$ is the true exponent of the group.

## 14. Further applications and exercises

### More applications

- **Checksums**: CRC uses polynomial arithmetic mod 2; ISBN/UPC check digits use mod-11 weighted sums; Luhn algorithm (credit cards) uses alternating weighted sums mod 10.
- **Hashing**: multiplicative hashing $h(k) = \lfloor (k \cdot A) \bmod 2^w / 2^{w-l} \rfloor$ (Fibonacci hashing); polynomial rolling hashes mod a large prime for string matching (Karp–Rabin).
- **Universal hashing**: Carter–Wegman scheme — pick random $a$ mod prime $p$, hash $h(x) = ((ax + b) \bmod p) \bmod m$; collision probability $\le 1/p$ regardless of input — the basis of Wegman–Carter MACs and of tabulation hashing analysis.
- **Linear congruential generators**: $x_{n+1} = (ax_n + c) \bmod m$ — full-period conditions (Hull–Dobell theorem: $c$ coprime to $m$, $a-1$ divisible by all prime factors of $m$, and by 4 if $4 \mid m$). Modern RNGs use xorshift/PCG; MT19937's period $2^{19937}-1$ is a Mersenne prime.
- **Finite fields**: $\mathbb{F}_{p^k}$ arithmetic underlies AES (GF($2^8$)), Reed–Solomon codes, and elliptic curves over extension fields.

### Exercises

1. Prove that if $p$ is prime and $p \mid ab$ then $p \mid a$ or $p \mid b$ (Euclid's lemma), and deduce uniqueness in the Fundamental Theorem of Arithmetic.
2. Run the extended Euclidean algorithm on $\gcd(35, 12)$ and find $x, y$ with $35x + 12y = 1$.
3. Compute $\phi(360)$ using the multiplicative formula and prime factorization.
4. Prove that $a^{\phi(n)} \equiv 1 \pmod n$ implies $a^k \equiv 1$ whenever $\phi(n) \mid k$ — and find the *least* such exponent (Carmichael's $\lambda(n)$) for $n = 15$.
5. Show that the map $x \mapsto x^2 \bmod p$ on $\mathbb{F}_p^\times$ has image of size $(p-1)/2$ for odd prime $p$; relate to quadratic residues.
6. Prove Lamé's bound: the Euclidean algorithm on $(a,b)$ with $a > b > 0$ takes at most 5 times the number of digits of $b$ in base 10.
7. Implement (describe) a Miller–Rabin test and argue why bases $\{2,3,5,7,11,13,17\}$ suffice for $n < 341{,}550{,}071{,}728{,}321$.
8. Show that if $n$ is a Carmichael number then $n$ is odd, squarefree, and has at least three prime factors — use Korselt's criterion.

## 15. Additional formal results and worked examples

### The Fundamental Theorem of Arithmetic, proved

**Theorem.** Every integer $n > 1$ factors uniquely (up to order) as a product of primes.

**Proof sketch.** *Existence* is by strong induction: if $n$ is prime we are done; otherwise $n = ab$ with $1 < a, b < n$, and both factors factor by the inductive hypothesis. *Uniqueness* follows from **Euclid's lemma**: if $p$ is prime and $p \mid ab$, then $p \mid a$ or $p \mid b$. Indeed, if $p \nmid a$ then $\gcd(p,a)=1$, so Bézout gives $1 = px + ay$, and multiplying by $b$ yields $b = pbx + aby$; since $p \mid ab$ and $p \mid pbx$, we get $p \mid b$. Given Euclid's lemma, two prime factorizations of $n$ must agree prime by prime by a straightforward induction on the number of factors. $\square$

### Worked example: modular inverse by hand

Find $7^{-1} \bmod 26$. Extended Euclid on $(26, 7)$:
$26 = 3\cdot 7 + 5$; $7 = 1\cdot 5 + 2$; $5 = 2\cdot 2 + 1$; $2 = 2\cdot 1$.
Back-substitute: $1 = 5 - 2\cdot 2 = 5 - 2(7 - 5) = 3\cdot 5 - 2\cdot 7 = 3(26 - 3\cdot 7) - 2\cdot 7 = 3\cdot 26 - 11\cdot 7$.
So $-11 \cdot 7 \equiv 1 \pmod{26}$, i.e., $7^{-1} \equiv 15 \pmod{26}$. Check: $7 \cdot 15 = 105 = 4\cdot 26 + 1$. $\square$

### Counterexample: Fermat's test is not a primality test

$561 = 3 \cdot 11 \cdot 17$ is composite, yet $a^{560} \equiv 1 \pmod{561}$ for every $a$ coprime to 561 (Korselt's criterion: squarefree, and $p - 1 \mid 560$ for each prime factor). The Fermat test therefore accepts 561 for *every* base — a reminder that a single modular exponentiation check proves compositeness when it fails but proves nothing when it passes.

### Counterexample: cancellation fails without coprimality

$2 \cdot 3 \equiv 2 \cdot 8 \pmod{10}$ since $6 \equiv 16 \pmod{10}$, but $3 \not\equiv 8 \pmod{10}$. Cancellation of a common factor $c$ in $ac \equiv bc \pmod m$ requires $\gcd(c, m) = 1$; here $\gcd(2,10) = 2$ and the congruence only survives mod $m/\gcd(c,m) = 5$.

### A CS application: hash-table sizing with primes

Open-addressing hash tables degrade when the table size shares factors with common hash multipliers. Choosing a table size $m$ that is prime (or at least coprime to the step size in double hashing, $h_i = (h_1 + i \cdot h_2) \bmod m$) guarantees the probe sequence visits every slot — this is precisely the condition that $h_2$ be a unit in $\mathbb{Z}_m$, i.e., $\gcd(h_2, m) = 1$. Similarly, linear probing's secondary clustering is analyzed via the divisor structure of $m$. The Euclidean algorithm computes these gcds in microseconds even for 64-bit sizes.

### Exercises (additional)

13. Prove that $\gcd(a,b) = \gcd(a, b - a)$ when $b > a$, and use it to give an alternative proof of the Euclidean algorithm's correctness.
14. Compute $13^{-1} \bmod 41$ using the extended Euclidean algorithm, then verify $13 \cdot 13^{-1} \equiv 1 \pmod{41}$.
15. Show that $n$ is prime iff $a^{n-1} \equiv 1 \pmod n$ fails for no $a$ coprime to $n$ would be a wrong criterion — instead, prove that if $n$ is composite and squarefree with at least two prime factors, there *exists* some base $a$ with $a^{n-1} \not\equiv 1 \pmod n$.
16. A Bloom filter uses $k$ independent hash functions $h_i(x) = (a_i x + b_i) \bmod m$ with $m$ prime. Explain why primality of $m$ is convenient but not strictly necessary, and what property of the $a_i$ matters.
17. Prove that the number of divisors $\tau(n)$ is odd iff $n$ is a perfect square, and use this to design an $O(\sqrt{n})$ primality test (trial division) and explain its limitation for 256-bit RSA primes.
18. Show that $\operatorname{lcm}(a,b) \mid ab$ always, with equality iff $\gcd(a,b) = 1$. Give a counterexample where equality fails.

### Further reading

- Rosen, *Elementary Number Theory and Its Applications* — chapters on divisibility, congruences, and cryptography.
- Koblitz, *A Course in Number Theory and Cryptography* — rigorous treatment of RSA, DH, and primality testing.
- Menezes, van Oorschot, Vanstone, *Handbook of Applied Cryptography* — practical algorithms and complexity tables.
- Hardy & Wright, *An Introduction to the Theory of Numbers* — the classical reference for deeper results (quadratic reciprocity, primitive roots).

## 16. Summary

Number theory provides the mathematical foundation for modern cryptography: primes, modular arithmetic, and theorems like Fermat's little theorem and Euler's theorem enable RSA, Diffie-Hellman, and elliptic curve cryptography. The Euclidean algorithm efficiently computes GCD and modular inverses; the Chinese remainder theorem enables efficient reconstruction; and primality testing and factorization algorithms are essential for key generation. Number theory's connection to computation — algorithms for primes, modular arithmetic for encryption — makes it one of the most practically important areas of pure mathematics.
