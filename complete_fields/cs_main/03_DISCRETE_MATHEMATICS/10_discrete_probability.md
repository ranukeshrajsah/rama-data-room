---
id: dm-discrete-probability
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Discrete Probability: Theory and Applications"
domain: discrete_mathematics
subdomain: probability
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Discrete probability theory: sample spaces, events, probability axioms, conditional probability, independence, random variables, expectation, variance, and applications in algorithms and randomized computing."
keywords: [probability, discrete probability, random variables, expectation, variance, conditional probability, independence, randomized algorithms]
sources: [Feller "An Introduction to Probability Theory", Mitzenmacher & Upfal "Probability and Computing", Ross "A First Course in Probability"]
related: [dm-combinatorics-counting, mf-probability-theory, mf-information-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/03_DISCRETE_MATHEMATICS/10_discrete_probability.md
document_type: document
last_reviewed: 2026-11-24
---

# Discrete Probability: Theory and Applications







## 1. Sample spaces and events

A **sample space** $\Omega$ is the set of all possible outcomes of an experiment. An **event** is a subset of $\Omega$.

### Examples

- **Coin flip**: $\Omega = \{H, T\}$
- **Die roll**: $\Omega = \{1, 2, 3, 4, 5, 6\}$
- **Card draw**: $\Omega = \{1, \ldots, 52\}$
- **Two coin flips**: $\Omega = \{HH, HT, TH, TT\}$

## 2. Probability axioms

A **probability measure** $P$ assigns to each event $A \subseteq \Omega$ a number $P(A) \in [0, 1]$ satisfying:

1. $P(\Omega) = 1$ (certainty)
2. $P(\emptyset) = 0$ (impossibility)
3. **Countable additivity**: if $A_1, A_2, \ldots$ are disjoint, $P(\bigcup_i A_i) = \sum_i P(A_i)$

### Finite sample spaces

For finite $\Omega$, if all outcomes equally likely: $P(A) = |A| / |\Omega|$.

### Properties

- $P(A^c) = 1 - P(A)$
- $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
- If $A \subseteq B$, then $P(A) \leq P(B)$

## 3. Conditional probability

The **conditional probability** of $A$ given $B$ is:
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

**Intuition**: probability of $A$ when we know $B$ occurred.

### Bayes' theorem
$$P(A \mid B) = \frac{P(B \mid A) P(A)}{P(B)}$$

**Example**: medical test — $P(\text{disease}) = 0.01$, $P(\text{positive} \mid \text{disease}) = 0.99$, $P(\text{positive} \mid \text{no disease}) = 0.05$. Then $P(\text{disease} \mid \text{positive}) = \frac{0.99 \cdot 0.01}{0.99 \cdot 0.01 + 0.05 \cdot 0.99} \approx 0.167$ — only 16.7% despite positive test!

### Law of total probability

If $B_1, \ldots, B_n$ partition $\Omega$:
$$P(A) = \sum_{i=1}^{n} P(A \mid B_i) P(B_i)$$

## 4. Independence

Events $A$ and $B$ are **independent** if $P(A \cap B) = P(A) P(B)$.

**Conditional independence**: $A$ and $B$ are independent given $C$ if $P(A \cap B \mid C) = P(A \mid C) P(B \mid C)$.

**Mutual independence**: events $A_1, \ldots, A_n$ are mutually independent if for every subset $S$:
$$P\left(\bigcap_{i \in S} A_i\right) = \prod_{i \in S} P(A_i)$$

**Pairwise independence** does NOT imply mutual independence.

## 5. Random variables

A **random variable** $X$ is a function $X: \Omega \to \mathbb{R}$ assigning a real number to each outcome.

### Discrete random variables

If $X$ takes countably many values, its **probability mass function** (PMF) is:
$$p_X(x) = P(X = x)$$

**Properties**: $p_X(x) \geq 0$, $\sum_x p_X(x) = 1$.

### Common distributions

- **Bernoulli**: $X \in \{0, 1\}$, $P(X=1) = p$. $E[X] = p$, $\text{Var}(X) = p(1-p)$.
- **Binomial**: $X \sim \text{Bin}(n, p)$ — number of successes in $n$ independent trials. $E[X] = np$, $\text{Var}(X) = np(1-p)$.
- **Geometric**: number of trials until first success. $E[X] = 1/p$, $\text{Var}(X) = (1-p)/p^2$.
- **Poisson**: $X \sim \text{Poisson}(\lambda)$ — rare events. $E[X] = \text{Var}(X) = \lambda$.
- **Uniform**: $X \sim \text{Uniform}\{1, \ldots, n\}$. $E[X] = (n+1)/2$.

## 6. Expectation

The **expectation** (expected value) of $X$ is:
$$E[X] = \sum_x x \cdot p_X(x)$$

**Linearity**: $E[aX + bY] = aE[X] + bE[Y]$ — holds even if $X, Y$ dependent!

**Independence**: if $X, Y$ independent, $E[XY] = E[X]E[Y]$.

### Examples

- **Dice roll**: $E[X] = (1+2+3+4+5+6)/6 = 3.5$
- **Coin flips**: $E[\text{heads in } n \text{ flips}] = n/2$
- **Birthday paradox**: expected number of people for shared birthday $\approx 23$

## 7. Variance and moments

The **variance** measures spread:
$$\text{Var}(X) = E[(X - E[X])^2] = E[X^2] - (E[X])^2$$

**Standard deviation**: $\sigma = \sqrt{\text{Var}(X)}$.

### Properties
- $\text{Var}(aX + b) = a^2 \text{Var}(X)$
- If $X, Y$ independent: $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$

### Higher moments

- **Skewness**: asymmetry measure
- **Kurtosis**: tail heaviness

## 8. Law of large numbers

**Weak law**: as $n \to \infty$, sample mean $\bar{X}_n \to E[X]$ in probability.

**Strong law**: $\bar{X}_n \to E[X]$ almost surely.

**Intuition**: averages converge to expectations — foundation of statistics.

## 9. Applications in computing

### Randomized algorithms

- **Monte Carlo methods**: estimate probabilities via sampling
- **Randomized quicksort**: expected $O(n \log n)$, worst-case $O(n^2)$
- **Hash tables**: expected $O(1)$ lookup via random hashing
- **Load balancing**: distribute requests randomly

### Performance analysis

- **Expected runtime**: analyze average-case complexity
- **Tail latency**: probability of slow requests
- **Reliability**: probability of system failure

### Machine learning

- **Empirical risk**: expected loss over data distribution
- **Generalization**: probability of good performance on unseen data
- **Bayesian inference**: update probabilities with evidence

## 10. Formal foundations and proofs

### From axioms to computations

The three axioms determine everything on a finite $\Omega$. Since events are closed under complements and finite unions/intersections, countable additivity reduces to finite additivity: for disjoint $A, B$,
$$P(A \cup B) = P(A) + P(B).$$
Indeed, adjoin $\emptyset, \emptyset, \ldots$ to the sequence $A, B$; the infinite sum then equals the finite one. Every probability identity used below is a consequence of these axioms alone.

**Theorem (inclusion–exclusion for probabilities).** For events $A_1, \ldots, A_n$,
$$P\Big(\bigcup_i A_i\Big) = \sum_i P(A_i) - \sum_{i<j} P(A_i \cap A_j) + \sum_{i<j<k} P(A_i \cap A_j \cap A_k) - \cdots$$

**Proof sketch.** Induction on $n$: the case $n=2$ is $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, which follows from $A \cup B = A \sqcup (B \setminus A)$ and $P(B \setminus A) = P(B) - P(A \cap B)$ by additivity on disjoint pieces. The inductive step applies the $n=2$ identity with $\bigcup_{i<n} A_i$ and $A_n$, then expands $P(A_n \cap \bigcup_{i<n} A_i)$ by induction. $\square$

### Linearity of expectation, proved

**Theorem.** For any random variables $X, Y$ on the same probability space (no independence needed), $E[X + Y] = E[X] + E[Y]$.

**Proof.** For discrete variables, $E[X+Y] = \sum_z z \cdot P(X+Y = z) = \sum_z z \sum_{x+y=z} P(X=x, Y=y) = \sum_{x,y} (x+y) P(X=x, Y=y) = \sum_x x \sum_y P(X=x,Y=y) + \sum_y y \sum_x P(X=x,Y=y) = \sum_x x P(X=x) + \sum_y y P(Y=y) = E[X] + E[Y]$. $\square$

**Corollary (indicator trick).** If $X = \sum_i X_i$ where $X_i$ is the indicator of event $A_i$ (i.e., $X$ counts how many of the $A_i$ occur), then $E[X] = \sum_i P(A_i)$ — even when the events are arbitrarily dependent. This is the single most-used trick in probabilistic analysis: expected number of "bad events" is just the sum of their probabilities.

### Worked example: expected number of fixed points of a random permutation

Let $\pi$ be a uniform random permutation of $\{1,\ldots,n\}$ and let $X$ = number of fixed points, $X = \sum_i \mathbf{1}[\pi(i) = i]$. Then $E[X] = \sum_i P(\pi(i)=i) = n \cdot \frac{1}{n} = 1$ for every $n$ — the expected number of fixed points is exactly 1, no matter how large $n$ is. (The distribution is approximately Poisson(1) for large $n$; $P(X=0) \to e^{-1}$, which is the classic derangement asymptotic.)

### Variance theorems

**Theorem.** If $X, Y$ are independent, $\operatorname{Var}(X+Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.

**Proof.** $\operatorname{Var}(X+Y) = E[(X+Y)^2] - (E[X]+E[Y])^2 = E[X^2] + 2E[XY] + E[Y^2] - E[X]^2 - 2E[X]E[Y] - E[Y]^2$. Independence gives $E[XY] = E[X]E[Y]$, and the cross terms cancel, leaving $\operatorname{Var}(X) + \operatorname{Var}(Y)$. $\square$

**Counterexample (dependence matters).** Let $Y = X$ for a non-degenerate $X$. Then $\operatorname{Var}(X+Y) = \operatorname{Var}(2X) = 4\operatorname{Var}(X) \neq 2\operatorname{Var}(X)$.

**Chebyshev's inequality.** $P(|X - E[X]| \geq t) \leq \operatorname{Var}(X)/t^2$ for $t > 0$. Proof: $t^2 P(|X-\mu| \ge t) \le E[(X-\mu)^2]$ since the integrand is $\ge t^2$ on the event.

## 11. Concentration inequalities and the probabilistic method

### Chernoff bound (statement and use)

For $X = \sum_{i=1}^n X_i$ a sum of independent Bernoulli variables with $\mu = E[X]$:
$$P(X \geq (1+\delta)\mu) \leq \left(\frac{e^\delta}{(1+\delta)^{1+\delta}}\right)^\mu \leq e^{-\delta^2 \mu / 3} \quad (0 < \delta < 1),$$
and the symmetric lower-tail bound $P(X \leq (1-\delta)\mu) \leq e^{-\delta^2\mu/2}$.

**CS application — balls into bins.** Throw $n$ balls independently into $n$ bins. Let $X_i$ = indicator that bin $i$ is empty; $E[X_i] = (1-1/n)^n \approx e^{-1}$, so expected empty bins $\approx n/e$. Chernoff-type bounds (or Poisson approximation) show the number of empty bins is concentrated around $n/e$: with high probability between, say, $0.2n$ and $0.4n$ bins are empty. This is why hash tables must size for load factor well below 1 and why consistent-hashing analyses use balls-into-bins.

### The probabilistic method (Lovász)

If a random object has a property with positive probability, an object with that property exists — and random sampling finds one with that probability.

**Example (graph coloring lower bound).** A random 2-coloring of a graph with $m$ edges makes each edge monochromatic with probability $1/2$; expected number of monochromatic edges is $m/2$. If $m < 2n$, some coloring has fewer than... more precisely, if the expected count is $< 1$ there exists a coloring with zero monochromatic edges. This style of argument proves existence results throughout combinatorics and underlies randomized algorithm analysis.

**Lovász Local Lemma (statement).** If bad events $A_1, \ldots, A_n$ each have probability $\le p$ and each is mutually independent of all but at most $d$ others, and $ep(d+1) \le 1$, then $P(\bigcap \bar A_i) > 0$ — all bad events can be avoided simultaneously. Used to prove existence of combinatorial designs (e.g., Ramsey-type and satisfiability results) far beyond naive union bounds.

## 12. Distributions in detail: worked computations

### Binomial, worked

$X \sim \mathrm{Bin}(10, 0.3)$. $P(X = 3) = \binom{10}{3} 0.3^3 0.7^7 = 120 \cdot 0.027 \cdot 0.0823543 \approx 0.2668$. $E[X] = 3$, $\operatorname{Var}(X) = 2.1$, $\sigma \approx 1.45$.

### Geometric, worked

A web request succeeds with probability $p = 0.01$ per retry (independent). Expected retries until first success: $1/p = 100$. $P(X > k) = (1-p)^k$; e.g., $P(X > 300) = 0.99^{300} \approx e^{-3.015} \approx 0.049$. This models timeout/retry analysis.

### Poisson approximation to binomial

When $n$ large, $p$ small, $np = \lambda$ moderate, $\mathrm{Bin}(n,p) \approx \mathrm{Poisson}(\lambda)$. Justification: $(1 - \lambda/n)^n \to e^{-\lambda}$ and $\binom{n}{k} p^k (1-p)^{n-k} \to \frac{\lambda^k e^{-\lambda}}{k!}$. This is why rare-event counts (server failures per hour, hash collisions per batch) are modeled as Poisson.

### Birthday problem, computed

$P(\text{no shared birthday among } n \text{ people}) = \prod_{i=0}^{n-1} \frac{365-i}{365} \approx e^{-n(n-1)/730}$. Setting this $= 0.5$ gives $n \approx 23$: a 50% chance of a collision. Generalized: with $d$ possible values, collision probability exceeds 1/2 around $n \approx 1.18\sqrt{d}$ — the basis of birthday attacks on hash functions (a 128-bit hash needs ~$2^{64}$ evaluations for a collision) and of the birthday-paradox attack on naive MACs.

## 13. Randomized algorithms: Monte Carlo vs. Las Vegas

- **Monte Carlo**: bounded runtime, possibly wrong answer. Example: Miller–Rabin (always fast, tiny error probability); Freivalds' algorithm for verifying $AB = C$ (checks a random vector $x$: test $ABx = Cx$; if $AB \neq C$ the test fails with probability $\ge 2/3$ over $\mathbb{F}_p$).
- **Las Vegas**: always correct, possibly unbounded runtime. Example: randomized quicksort always sorts correctly; expected $O(n \log n)$, worst case $O(n^2)$ with probability exponentially small in bad pivot sequences.

**Analysis of randomized quicksort (sketch).** Let $X$ = number of comparisons. $E[X] = \frac{2(n+1)}{n} H_n - 4 \approx 2n \ln n$ where $H_n = \sum 1/i$ is harmonic — derived by linearity over all $\binom{n}{2}$ pairs: each pair is compared with probability $2/(k+1)$ when the larger-indexed... precisely, elements $i < j$ are compared iff no element between them is chosen as pivot first, giving $P = 2/(j-i+1)$. Summing yields $2(n+1)H_n - 4n$.

## 14. Applications in computing (expanded)

- **Load balancing / balls-into-bins**: throwing $n$ balls into $n$ bins, max load is $\Theta(\log n / \log \log n)$ w.h.p.; the "power of two choices" drops it to $\log \log n / \log 2 + O(1)$ — used in CDN request routing and consistent hashing with multiple choices.
- **Bloom filters**: false-positive probability with $k$ hashes and $m$ bits is $(1 - e^{-kn/m})^k$, minimized near $k = (m/n)\ln 2$ — directly derived from balls-into-bins occupancy.
- **PAC learning**: the generalization bound $P(\text{error} > \epsilon) \le e^{-2\epsilon^2 m}$ for a hypothesis with zero training error on $m$ samples is a Chernoff/Hoeffding application.
- **Randomized numerical methods**: Monte Carlo integration error $O(1/\sqrt{N})$ independent of dimension — contrasted with deterministic quadrature's exponential dimension dependence.
- **Skip lists / treaps**: expected $O(\log n)$ via geometric random priorities — analysis is an expectation computation.
- **Network reliability**: probability that a random $k$-out-of-$n$ redundant system works = sum of binomial-type probabilities; used in availability engineering ("five nines" = $1 - 10^{-5}$ uptime).

## 15. Exercises (additional)

8. Prove that for independent events $A, B$: $P(A \cup B) = 1 - P(A^c)P(B^c)$, and generalize to $n$ events.
9. Compute $E[X]$ and $\operatorname{Var}(X)$ for $X \sim \mathrm{Bin}(n,p)$ from scratch using $X = \sum X_i$ with $X_i$ Bernoulli.
10. Show pairwise independence does not imply mutual independence: let $X, Y$ be independent fair bits and $Z = X \oplus Y$. Prove $X, Y, Z$ are pairwise independent but $P(X=0, Y=0, Z=0) = 1/4 \neq 1/8$.
11. A hash table uses linear probing; estimate the probability that a lookup examines more than $k$ slots under uniform hashing, assuming load factor $\alpha = 0.7$.
12. Prove Chebyshev's inequality and use it to show that the average of $n$ i.i.d. variables with mean $\mu$, variance $\sigma^2$ satisfies $P(|\bar X_n - \mu| \ge \epsilon) \le \sigma^2/(n\epsilon^2)$ — the weak law of large numbers.
13. Derive the expected number of comparisons in randomized quicksort and verify it is $\approx 1.386\, n \log_2 n$.
14. In the birthday problem with $d = 2^{64}$ possible hash values, how many evaluations give a 50% collision probability? What does this imply for birthday attacks on 64-bit nonces?
15. State and prove the union bound $P(\bigcup A_i) \le \sum P(A_i)$ from the axioms.
16. Show that if $X$ counts fixed points of a random permutation of $n$, then $P(X = k) = \frac{1}{k!} \sum_{j=0}^{n-k} \frac{(-1)^j}{j!}$ for $k \le n$ (count permutations with exactly $k$ fixed points via inclusion–exclusion).

### Further reading

- Mitzenmacher & Upfal, *Probability and Computing* — the standard CS text; Chernoff bounds, balls-into-bins, randomized algorithms.
- Feller, *An Introduction to Probability Theory and Its Applications*, Vol. 1 — classical treatment.
- Motwani & Raghavan, *Randomized Algorithms* — Monte Carlo vs. Las Vegas algorithms in depth.
- Alon & Spencer, *The Probabilistic Method* — the LLL and combinatorial existence proofs.

## 16. Summary

Discrete probability provides the mathematical foundation for reasoning about uncertainty and randomness. Its core concepts — sample spaces, events, probability axioms, conditional probability, random variables, expectation, variance — enable analysis of randomized algorithms, performance prediction, and statistical inference. The law of large numbers justifies averaging; Bayes' theorem enables updating beliefs; and probability distributions model everything from coin flips to network traffic. Discrete probability is essential for computer science's empirical and theoretical foundations.

## 11. Additional Topics in Discrete Probability

### 11.1 Conditional expectation and the law of total expectation

For events $A, B$ with $P(B) > 0$, the **conditional expectation** of a random variable $X$ given $B$ is $E[X \mid B] = \sum_x x \cdot P(X = x \mid B)$. The **law of total expectation** states $E[X] = \sum_i P(B_i)\, E[X \mid B_i]$ for any partition $\{B_i\}$ of the sample space. This single identity yields many results almost for free: the expected value of a sum equals the sum of expected values even when the summands are dependent, and randomized-algorithm analyses routinely condition on the first step of a process (e.g., quicksort's expected running time is computed by conditioning on the pivot rank).

### 11.2 Indicator variables and linearity

Write $X = \sum_i X_i$ where $X_i$ is an indicator that "event $i$ occurs." Since $E[X_i] = P(\text{event } i)$, linearity gives $E[X] = \sum_i P(\text{event } i)$ — with **no independence required**. This is the standard trick for expected values of counting variables: expected number of inversions, expected number of fixed points of a random permutation ($=1$), expected number of collisions in balls-into-bins.

### 11.3 Concentration inequalities

- **Markov's inequality:** $P(X \ge a) \le E[X]/a$ for nonnegative $X$.
- **Chebyshev's inequality:** $P(|X - \mu| \ge k\sigma) \le 1/k^2$.
- **Chernoff bounds:** for a sum $X$ of independent Bernoulli variables with mean $\mu$, $P(X \ge (1+\delta)\mu) \le \left(\frac{e^\delta}{(1+\delta)^{1+\delta}}\right)^{\mu}$ — exponentially small in $\mu$. This is what makes "with high probability" statements in randomized algorithms (hash-table sizing, load balancing, randomized rounding) possible.

### 11.4 Randomized algorithms: a worked example

**Fisher–Yates shuffle** produces a uniform permutation in $O(n)$ time. Proof sketch: after step $i$ (swapping position $i$ with a uniform choice in $\{i, \dots, n\}$), the suffix positions $i..n$ contain a uniform random ordering of the remaining elements — induction on $i$.

**Balls into $n$ bins:** throwing $n$ balls uniformly gives expected max load $\Theta(\log n/\log\log n)$ w.h.p.; throwing $n \log n$ balls with power-of-two-choices gives max load $O(\log\log n)$ — the principle behind consistent hashing and load-balanced server assignment.

### 11.5 Markov chains: discrete state space

A **Markov chain** on finite state space $S$ is defined by transition probabilities $P_{ij} = P(X_{t+1} = j \mid X_t = i)$ satisfying $\sum_j P_{ij} = 1$. The **stationary distribution** $\pi$ solves $\pi P = \pi$, $\sum_i \pi_i = 1$. Irreducible, aperiodic finite chains converge to $\pi$ regardless of start; the **mixing time** is the number of steps until the chain is within $\epsilon$ of stationarity. Applications: PageRank (stationary distribution of the web graph), randomized load balancing, coupon-collector analyses, and MCMC sampling in Bayesian inference.

### 11.6 Exercises

12. Prove linearity of expectation for arbitrary (dependent) indicator variables, and compute the expected number of cycles in a uniform random permutation of $n$ elements.
13. Derive Markov's inequality from $E[X] \ge aP(X \ge a)$.
14. Use Chebyshev to show that the sample mean of $n$ iid Bernoulli($p$) variables deviates from $p$ by more than $\epsilon$ with probability at most $p(1-p)/(n\epsilon^2)$.
15. Compute the expected number of comparisons in randomized quicksort using the pivot-rank conditioning argument.
16. Show that the stationary distribution of a two-state chain with $P_{01}=a$, $P_{10}=b$ is $\pi_0 = b/(a+b)$, $\pi_1 = a/(a+b)$.
17. Prove that the expected time to collect all $n$ coupons is $nH_n$ via the waiting-time decomposition.
