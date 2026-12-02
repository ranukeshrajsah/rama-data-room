---
domain_id: STAT-02-006
title: Combinatorial Probability and Conditional Probability — Counting, Independence, and Dependence
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p1-3
keywords: [combinatorial probability, permutations, combinations, multinomial, generating functions, occupancy, birthday problem, conditional independence, pairwise independence, exchangeability, Simpson's paradox]
evidence_labels: [ESTABLISHED, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/02_PROBABILITY_THEORY/CH006_COMBINATORIAL_AND_CONDITIONAL_PROBABILITY.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Combinatorial Probability and Conditional Probability

## Abstract

This chapter covers two foundational pillars of probability. First, combinatorial probability: the counting principles — permutations, combinations, multinomial coefficients — together with generating functions, occupancy problems, and classical paradoxes such as the birthday problem, which convert counting into probability on finite equiprobable spaces. Second, conditional probability and independence: the algebra of conditioning, conditional independence, the distinction between pairwise and mutual independence, exchangeability, and the paradoxes — Simpson's paradox and collider bias — that arise when conditioning on colliders. [ESTABLISHED]

## Keywords

combinatorial probability, permutations, combinations, multinomial coefficient, stars and bars, generating function, occupancy problem, birthday problem, conditional probability, conditional independence, pairwise independence, mutual independence, exchangeability, Simpson's paradox

## 1. Combinatorial Probability: From Counting to Probability

### 1.1 The classical principle

On a finite equiprobable space, probability is counting: $P(A) = |A|/|\Omega|$. Every classical probability problem is therefore a counting problem. The art lies in counting correctly — the same event admits many decompositions, and choosing the right one is the skill.

### 1.2 Basic counting principles

- **Multiplication rule**: if a procedure consists of $k$ stages with $n_1, n_2, \dots, n_k$ choices at stage $i$ (independent of earlier choices), the total number of outcomes is $\prod_i n_i$. This is the Cartesian-product rule.
- **Addition rule**: for disjoint cases, add the counts.

**Permutations**: the number of orderings of $n$ distinct objects is $n! = n(n-1)\cdots 1$ (with $0! = 1$). The number of ordered arrangements of $k$ objects chosen from $n$ is
$$P(n,k) = \frac{n!}{(n-k)!}.$$
**Combinations**: the number of unordered subsets of size $k$ from $n$ objects is
$$\binom{n}{k} = \frac{n!}{k!(n-k)!} = \frac{P(n,k)}{k!},$$
since each combination corresponds to $k!$ orderings. The binomial coefficient satisfies the symmetries $\binom{n}{k} = \binom{n}{n-k}$ and Pascal's recurrence $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$, which has a direct combinatorial proof: count $k$-subsets of $\{1,\dots,n\}$ by whether they contain $n$.

**Multinomial coefficients**: the number of ways to partition $n$ distinct objects into groups of sizes $k_1, \dots, k_r$ (with $\sum k_i = n$) is
$$\binom{n}{k_1, k_2, \dots, k_r} = \frac{n!}{k_1! k_2! \cdots k_r!}.$$
This counts arrangements of a multiset and underlies the multinomial distribution (Chapter 8).

### 1.3 Stars and bars

The number of nonnegative integer solutions to $x_1 + \cdots + x_k = n$ is $\binom{n+k-1}{k-1}$: arrange $n$ stars and $k-1$ bars in a row. If each $x_i \ge 1$, substitute $y_i = x_i - 1$ to get $\binom{n-1}{k-1}$. This counts weak compositions — the combinatorial basis of occupancy problems and of the Bose–Einstein statistics of indistinguishable particles.

### 1.4 Generating functions

A **generating function** encodes a sequence $(a_n)$ as a formal power series $G(z) = \sum_n a_n z^n$; coefficients are extracted by expansion or contour integration. Two types dominate:

- **Ordinary generating functions (OGF)**: $G(z) = \sum a_n z^n$ — natural for counting subsets by size.
- **Exponential generating functions (EGF)**: $G(z) = \sum a_n z^n/n!$ — natural for labeled structures (permutations, set partitions).

The power of generating functions is that *convolution* of sequences corresponds to *product* of generating functions: if $c_n = \sum_k a_k b_{n-k}$, then $C(z) = A(z)B(z)$. This turns recurrence relations into algebraic equations. Example: the number of ways to make change, the Fibonacci recurrence $F_n = F_{n-1} + F_{n-2}$ with $F(z) = z/(1 - z - z^2)$, and the binomial theorem $(1+z)^n = \sum_k \binom{n}{k} z^k$ are all generating-function identities. Generating functions are developed further in the distribution chapter (Chapter 8) as probability generating functions.

### 1.5 Occupancy problems

The classical occupancy problem: $n$ balls thrown independently into $k$ boxes. Questions include: probability a given box is empty ($((k-1)/k)^n$), expected number of empty boxes ($k(1-1/k)^n$), probability all boxes occupied (inclusion–exclusion), and the maximum load. These are the combinatorial ancestors of hashing analysis, balls-into-bins load balancing, and coupon-collector problems — all treated probabilistically in later chapters.

**Worked example (coupon collector).** To collect all $k$ coupon types when each draw is uniform, the expected number of draws is $k \sum_{j=1}^k 1/j = k H_k \approx k \ln k + \gamma k$. Derivation: after collecting $j-1$ distinct coupons, the waiting time for a new one is geometric with success probability $(k-j+1)/k$, mean $k/(k-j+1)$; summing over $j$ gives the harmonic sum.

### 1.6 The birthday problem

The probability that at least two of $n$ people share a birthday (365 equally likely days) is
$$P(\text{collision}) = 1 - \frac{365 \cdot 364 \cdots (365-n+1)}{365^n} = 1 - \prod_{j=0}^{n-1}\left(1 - \frac{j}{365}\right).$$
Using $1 - x \approx e^{-x}$, this is approximately $1 - e^{-n(n-1)/(2 \cdot 365)}$. Setting this equal to $1/2$ gives $n \approx 23$: with just 23 people, a shared birthday is more likely than not. The problem illustrates two lessons: (i) probabilities of "no collision" decay quadratically in $n$, not linearly — the exponent is $n^2/730$; (ii) human intuition systematically underestimates collision probabilities because it tracks individual comparisons rather than pairs ($\binom{n}{2}$ pairs). The birthday problem is the prototype of collision analysis in hashing and cryptography (Part XVI).

### 1.7 Further combinatorial structures

Several classical counting problems recur across the corpus:

- **Derangements**: permutations with no fixed point — the number $!n = n! \sum_{k=0}^n (-1)^k/k! \approx n!/e$. The probability that a random permutation has no fixed point approaches $1/e \approx 0.368$. This is inclusion–exclusion applied to the union of "element $i$ is fixed" events; it models the probability that no letter is in its correct envelope.
- **Stirling numbers** count partitions of an $n$-set into $k$ nonempty subsets ($S(n,k)$, second kind) and permutations with $k$ cycles ($\left[{n \atop k}\right]$, first kind); both appear in occupancy-with-distinct-boxes problems and in random permutation statistics.
- **Catalan numbers** $C_n = \frac{1}{n+1}\binom{2n}{n}$ count noncrossing partitions, binary trees, and Dyck paths — they arise in the analysis of random walks conditioned to stay positive (Part IV).
- **The hypergeometric setup**: drawing without replacement from a finite population of two types gives the hypergeometric distribution — the finite-population analogue of the binomial (Chapter 8), whose pmf is a ratio of binomial coefficients.

### 1.8 Combinatorial probability: worked example

Draw 5 cards from a standard 52-card deck. Probability of a flush (all same suit):
$$P = \frac{4 \binom{13}{5}}{\binom{52}{5}} = \frac{4 \times 1287}{2{,}598{,}960} \approx 0.00198.$$
The numerator counts favorable hands (choose one of 4 suits, then 5 cards from its 13); the denominator counts all 5-card hands. Poker probabilities are pure combinatorics — the game-theoretic version is treated in Part XXVII (problems and cases).

## 2. Conditional Probability: The Algebra of Given

### 2.1 Review and chain rule

Conditional probability $P(A \mid B) = P(A \cap B)/P(B)$ (Chapter 5) defines a new probability measure. The **chain rule** $P(A \cap B) = P(A \mid B)P(B)$ iterates to arbitrary finite intersections. A crucial derived identity is **Bayes' theorem in odds form**: $O(A \mid B) = O(A) \cdot P(B \mid A)/P(B \mid A^c)$, where $O(A) = P(A)/P(A^c)$.

### 2.2 Conditional independence

Events $A$ and $B$ are **conditionally independent given $C$** if
$$P(A \cap B \mid C) = P(A \mid C)\,P(B \mid C),$$
or equivalently $P(A \mid B \cap C) = P(A \mid C)$ when the conditioning events have positive probability. Conditional independence is the workhorse of graphical models (Part VIII): a DAG encodes conditional independencies among variables, and $d$-separation reads them off the graph. It is strictly weaker than marginal independence — events can be marginally independent yet conditionally dependent (collider bias) or marginally dependent yet conditionally independent (explaining away).

**Example (explaining away).** Let $A$ = "power outage", $B$ = "computer broken", $C$ = "I am typing". Marginally $A$ and $B$ may be independent; given $C$ (I am typing successfully), learning $A$ occurred makes $B$ less likely (the outage explains the typing, so the computer is probably fine) — conditional dependence created by a common effect.

### 2.3 Conditioning on random variables

For random variables $X, Y$, the conditional probability $P(Y \in B \mid X = x)$ is defined when $P(X = x) > 0$ (discrete case) or via regular conditional distributions when $X$ is continuous (Part IV). The **law of total probability** extends: for a partition $\{B_i\}$,
$$P(A) = \sum_i P(A \mid B_i)P(B_i),$$
and its random-variable version $P(A) = \int P(A \mid X = x) f_X(x)\,dx$ — the continuous analogue used throughout Chapter 9 (total expectation) and in mixture models.

### 2.4 The prosecutor's fallacy and base-rate neglect

Two practical consequences of conditional probability deserve emphasis:

- **Prosecutor's fallacy**: confusing $P(\text{evidence} \mid \text{innocent})$ with $P(\text{innocent} \mid \text{evidence})$. If a DNA match has $P(\text{match} \mid \text{innocent}) = 10^{-6}$ and prior $P(\text{innocent}) \approx 1$, Bayes gives $P(\text{innocent} \mid \text{match}) \approx 1 - 10^{-6}$ only if the guilty alternative also matches with probability ~1 — the likelihood ratio, not the error rate, is what matters.
- **Base-rate neglect**: ignoring $P(H)$ in favor of $P(D \mid H)$. The medical-test example of Chapter 5 (sensitivity 95%, prevalence 1% → posterior ~16%) is the canonical demonstration.

### 2.5 Conditional probability paradoxes

Several famous puzzles are conditional-probability computations where the "obvious" answer conditions on the wrong event. They are instructive precisely because the correct answer depends on the *sampling protocol* — what information the conditioner actually has.

**The Monty Hall problem.** Three doors hide one car and two goats. You pick a door; the host, who knows the layout, opens a different door revealing a goat; you may switch to the remaining closed door. Switching wins with probability $2/3$: initially your door has $P(\text{car}) = 1/3$; the host's action concentrates the remaining $2/3$ probability on the other closed door. The paradox persists because intuition treats the two remaining doors as symmetric — they are not, because the host's choice was constrained by knowledge you lack. [Full philosophical treatment in Part XXIII.]

**The two-child problem.** A family has two children; at least one is a boy. What is the probability both are boys? If the information is "at least one boy," the sample space is $\{BB, BG, GB\}$ (excluding $GG$), giving $1/3$. If the information is "the *older* child is a boy," the space is $\{BB, BG\}$, giving $1/2$. The difference is which conditioning event is meant — an ambiguity that makes the "paradox" a lesson in precise conditioning rather than a contradiction.

**The boy-or-girl paradox (Tuesday's child).** A man says "I have two children; at least one is a boy born on Tuesday." The probability both are boys is slightly *more* than $1/3$ — about $13/27$ under uniform assumptions — because the Tuesday information selects differentially among the three "at least one boy" configurations. The effect is small but nonzero, and it demonstrates that conditioning on compound events can produce unintuitive posteriors.

## 3. Independence: Pairwise versus Mutual

### 3.1 Definitions

Events $A_1, \dots, A_n$ are **mutually (jointly) independent** if for every subset $S \subseteq \{1,\dots,n\}$,
$$P\left(\bigcap_{i \in S} A_i\right) = \prod_{i \in S} P(A_i).$$
They are **pairwise independent** if the condition holds only for $|S| = 2$. Mutual independence implies pairwise; the converse fails.

### 3.2 Counterexample

Let $\Omega = \{1,2,3,4\}$ uniform, and define events $A = \{1,2\}$, $B = \{1,3\}$, $C = \{1,4\}$. Each pair is independent: $P(A \cap B) = P(\{1\}) = 1/4 = P(A)P(B) = (1/2)(1/2)$, and similarly for $(A,C)$ and $(B,C)$. But $P(A \cap B \cap C) = P(\{1\}) = 1/4 \neq (1/2)^3 = 1/8$. Pairwise independence does not imply mutual independence — a fact that matters whenever "independent" is claimed without specifying the order of quantification.

### 3.3 Independence of random variables

Random variables $X_1, \dots, X_n$ are independent if for all Borel sets $B_i$,
$$P(X_1 \in B_1, \dots, X_n \in B_n) = \prod_i P(X_i \in B_i).$$
For discrete variables this reduces to joint pmf factorization $p(x_1,\dots,x_n) = \prod p_i(x_i)$; for continuous, joint density factorization $f(x_1,\dots,x_n) = \prod f_i(x_i)$. Independence implies uncorrelatedness (Chapter 9) but not conversely — the earlier $Y = X^2$ example.

### 3.4 Conditional independence structures

The three-variable case has exactly eight possible independence/conditional-independence patterns (the "intersection" and "composition" properties constrain which are possible). The key structures:

- **Marginal independence, conditional dependence**: collider structure $A \to C \leftarrow B$ — conditioning on the common effect $C$ induces dependence between causes.
- **Marginal dependence, conditional independence**: common-cause structure $A \leftarrow C \to B$ — conditioning on the common cause $C$ removes the dependence.
- **Chain**: $A \to B \to C$ — $A$ and $C$ marginally dependent but conditionally independent given $B$.

These patterns are the elementary building blocks of causal graphs (Part IX) and graphical models (Part VIII).

## 4. Exchangeability

Random variables $X_1, \dots, X_n$ are **exchangeable** if their joint distribution is invariant under permutations: $P(X_1 = x_1, \dots, X_n = x_n) = P(X_{\pi(1)} = x_1, \dots, X_{\pi(n)} = x_n)$ for all permutations $\pi$. Exchangeability is weaker than independence — iid sequences are exchangeable, but exchangeable sequences need not be independent (sampling without replacement is exchangeable). De Finetti's theorem (Part VII) states that infinite exchangeable sequences are mixtures of iid sequences — the mathematical foundation of subjective Bayesian probability.

## 5. Simpson's Paradox and Aggregation Bias

**Simpson's paradox**: a trend appears in several different groups of data but disappears or reverses when the groups are combined. Classic example: treatment appears harmful overall but beneficial within each sex subgroup, because the treatment group has more males (who have higher baseline mortality). The mechanism is a lurking variable — sex — that is associated with both treatment assignment and outcome. Formally, the pooled association differs from the stratum-specific associations because the stratum weights differ across treatment arms.

Simpson's paradox is not a paradox but a warning: **aggregation can reverse associations**. It arises whenever a confounder is unevenly distributed across compared groups — which is precisely why observational comparisons require adjustment (Part IX). The kidney-stone treatment example (treatment A better overall but worse in each stone-size stratum) and the Berkeley admissions case (1973, Bickel et al.) are the standard illustrations; the latter showed that apparent sex discrimination in admissions reversed after adjusting for department — a finding later contested on causal grounds [CONTESTED].

A quantitative check: suppose treatment $T$ has effect $+1$ within each stratum $S \in \{M, F\}$, but the treated group has 80% males while controls have 20% males, and males have baseline outcome 10 points higher than females. The pooled difference is approximately $1 + (0.8 - 0.2) \times 10 = 7$ — dominated by the composition difference, not the treatment effect. Within each sex, the effect is correctly estimated as $+1$. The arithmetic is elementary; the lesson — that marginal comparisons are meaningless without knowing the joint distribution of confounders — is foundational to all of causal inference.

## 6. Conclusion

Combinatorial probability converts counting into probability on finite spaces; conditional probability converts joint information into updated beliefs; independence is the algebraic structure that makes joint probability factor; and the paradoxes — pairwise-vs-mutual, collider bias, Simpson's reversal — mark the boundaries where naive reasoning fails. These tools are the computational substrate for everything in Chapters 7–12.

## Cross-References

- Chapter 5 (Axiomatic Probability; STAT-02-005) — axioms, total probability, Bayes
- Chapter 7 (Random Variables; STAT-02-007) — random variables, joint distributions
- Chapter 8 (Probability Distributions; STAT-02-008) — binomial, multinomial, hypergeometric
- Chapter 9 (Expectation and Moments; STAT-03-009) — total expectation, exchangeability
- Later parts (by topic): graphical models and conditional independence (Part VIII); causal DAGs and confounding (Part IX); Bayesian foundations and de Finetti's theorem (Part VII); philosophy of probability paradoxes (Part XXIII).

## References / Further Reading

- Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vol. 1 (3rd ed.). Wiley.
- Grimmett, G., & Stirzaker, D. (2001). *Probability and Random Processes* (3rd ed.). Oxford University Press.
- Durrett, R. (2019). *Probability: Theory and Examples* (5th ed.). Cambridge University Press.
- Aldous, D. (1985). "Exchangeability and related topics." In *École d'Été de Probabilités de Saint-Flour XIII*, Lecture Notes in Math. 1117, Springer.
- Simpson, E. H. (1951). "The interpretation of interaction in contingency tables." *Journal of the Royal Statistical Society, Series B*, 13(2), 238–241.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
- Bickel, P. J., Hammel, E. A., & O'Connell, J. W. (1975). "Sex bias in graduate admissions: Data from Berkeley." *Science*, 187(4175), 398–404.
