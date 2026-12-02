---
domain_id: STAT-02-005
title: Axiomatic Probability — Sample Spaces, Events, and the Kolmogorov Framework
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p1-3
keywords: [probability axioms, Kolmogorov, sample space, sigma-algebra, events, independence, conditional probability, Bayes theorem, total probability]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/02_PROBABILITY_THEORY/CH005_AXIOMATIC_PROBABILITY.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Axiomatic Probability

## Abstract

This chapter develops the axiomatic foundation of probability theory: the sample space and event space, the Kolmogorov axioms and their derived properties, independence, conditional probability, the law of total probability, and Bayes' theorem. It works at the level of finite and countable sample spaces with $\sigma$-algebra awareness, deferring the full measure-theoretic development to Part IV. Every probabilistic object used in later chapters — distributions, expectations, conditional expectations, stochastic processes — is built on this foundation. [ESTABLISHED]

## Keywords

probability axioms, Kolmogorov axioms, sample space, sigma-algebra, measurable space, events, countable additivity, independence, conditional probability, total probability, Bayes theorem, odds form

## 1. Why Axiomatize Probability?

Classical probability (Chapter 4) defined probability as favorable-to-total cases — adequate for finite equiprobable spaces but inadequate for continuous models (the "uniform on $[0,1]$" has no atoms to count) and for infinite sample spaces. The axiomatic approach, completed by Kolmogorov in 1933, defines probability as a *measure* — a function on events satisfying three axioms — which subsumes counting, length, and more general notions of "size" in one framework. The axioms are not arbitrary: they are the minimal conditions needed for probability to behave like a generalized area/length/count, and they are *forced* by requiring finite additivity plus continuity from below. [ESTABLISHED]

## 2. The Sample Space and Events

### 2.1 Sample space

A **sample space** $\Omega$ is the set of all possible outcomes of a random experiment. Examples:

- One coin flip: $\Omega = \{H, T\}$.
- $n$ coin flips: $\Omega = \{H,T\}^n$, $|\Omega| = 2^n$.
- One roll of a die: $\Omega = \{1,2,3,4,5,6\}$.
- A measurement of a continuous quantity: $\Omega = \mathbb{R}$.
- An infinite sequence of coin flips: $\Omega = \{H,T\}^{\mathbb{N}}$ — uncountable.

The sample space is a modeling choice: the same physical experiment admits different $\Omega$'s depending on what is recorded. Rolling two dice can be modeled as $\Omega = \{1,\dots,6\}^2$ (ordered pairs, 36 outcomes) or as sums $\{2,\dots,12\}$ (11 outcomes, unequal probabilities). The first is the *fundamental* space; the second is a *derived* space obtained by mapping outcomes through a function (the sum). This distinction — fundamental versus derived sample spaces — is the ancestor of the random-variable formalism in Chapter 7.

### 2.2 Events and the event space

An **event** is a subset of $\Omega$ — a collection of outcomes about which we can meaningfully ask "did it occur?" Not every subset need be an event: in uncountable spaces, pathological subsets (nonmeasurable sets) cannot be assigned consistent probabilities. The collection $\mathcal{F}$ of events must be a **$\sigma$-algebra**:

1. $\Omega \in \mathcal{F}$ (the sure event).
2. If $A \in \mathcal{F}$, then $A^c \in \mathcal{F}$ (complements are events).
3. If $A_1, A_2, \dots \in \mathcal{F}$, then $\bigcup_{n=1}^\infty A_n \in \mathcal{F}$ (countable unions are events).

Countable unions together with complements imply countable intersections ($\bigcap A_n = (\bigcup A_n^c)^c$) and finite unions/intersections. The pair $(\Omega, \mathcal{F})$ is a **measurable space**. For finite $\Omega$, $\mathcal{F} = 2^\Omega$ (all subsets); for $\mathbb{R}$, the standard choice is the **Borel $\sigma$-algebra** $\mathcal{B}(\mathbb{R})$ — the smallest $\sigma$-algebra containing all open intervals — which contains all intervals, rays, and Borel sets but excludes pathological nonmeasurable sets. [ESTABLISHED]

The $\sigma$-algebra restriction is not pedantry: Vitali's construction shows that a translation-invariant measure on all subsets of $\mathbb{R}$ is impossible, so "every subset is an event" cannot coexist with the axioms in uncountable spaces. Restricting to Borel sets resolves the paradox.

### 2.3 Modeling choices: what is an event?

The choice of $\mathcal{F}$ encodes what questions are being asked. For a single real-valued measurement, one may take $\mathcal{F}$ = Borel sets (all interval questions allowed) or a coarser algebra like $\{\emptyset, \Omega, (-\infty, 0], (0,\infty)\}$ (only "is it positive?" allowed). Coarser $\mathcal{F}$ means fewer measurable functions and fewer random variables: a random variable must be measurable with respect to $\mathcal{F}$, so information that cannot be expressed as events cannot be expressed as random variables. This is the formal content of "you can't analyze what you didn't measure." In statistics, the data's $\sigma$-algebra is generated by the observed variables; latent variables live on a finer $\sigma$-algebra that must be modeled, not observed — the measure-theoretic form of missing data and latent-variable models (Parts XIX, XVI).

## 3. The Kolmogorov Axioms

A **probability measure** $P$ on $(\Omega, \mathcal{F})$ is a function $P: \mathcal{F} \to [0,1]$ satisfying:

- **(P1) Nonnegativity and normalization**: $P(A) \ge 0$ for all $A \in \mathcal{F}$, and $P(\Omega) = 1$.
- **(P2) Countable additivity**: for pairwise disjoint $A_1, A_2, \dots \in \mathcal{F}$,
$$P\left(\bigcup_{n=1}^\infty A_n\right) = \sum_{n=1}^\infty P(A_n).$$

The triple $(\Omega, \mathcal{F}, P)$ is a **probability space**. Countable additivity is stronger than finite additivity and is the axiom that makes limits of events behave correctly — it yields continuity of probability (Section 4) and is essential for infinite sequences of trials.

### 3.1 Derived properties

From (P1)–(P2) follow, by standard arguments:

- $P(\emptyset) = 0$.
- **Finite additivity**: for disjoint $A_1,\dots,A_n$, $P(\bigcup A_i) = \sum P(A_i)$ (take $A_{n+1} = A_{n+2} = \cdots = \emptyset$).
- **Complement rule**: $P(A^c) = 1 - P(A)$.
- **Monotonicity**: $A \subseteq B \Rightarrow P(A) \le P(B)$.
- **Inclusion–exclusion**: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$; extends to $n$ events via the general formula.
- **Continuity from below**: if $A_1 \subseteq A_2 \subseteq \cdots$ and $A = \bigcup_n A_n$, then $P(A_n) \uparrow P(A)$.
- **Continuity from above**: if $A_1 \supseteq A_2 \supseteq \cdots$ and $A = \bigcap_n A_n$, then $P(A_n) \downarrow P(A)$.

These are proved by writing unions/intersections as disjoint unions of differences — the same telescoping technique used throughout analysis.

### 3.1.1 A proof in detail: continuity from below

Let $A_1 \subseteq A_2 \subseteq \cdots$ and $A = \bigcup_n A_n$. Write $A$ as the disjoint union $A = A_1 \cup \bigcup_{n\ge2} (A_{n+1} \setminus A_n)$ — the "shells" $A_{n+1}\setminus A_n$ are pairwise disjoint because the sequence is increasing. Countable additivity gives
$$P(A) = P(A_1) + \sum_{n\ge1} P(A_{n+1}\setminus A_n) = \lim_{N\to\infty} \left[ P(A_1) + \sum_{n=1}^{N-1} P(A_{n+1}\setminus A_n) \right] = \lim_N P(A_N),$$
where the last equality telescopes the partial sums back to $P(A_N)$. This is the template for nearly every convergence argument in measure theory: decompose into disjoint pieces, apply countable additivity, recognize the telescoping sum.

### 3.2 Discrete and continuous probability spaces

- **Discrete**: $\Omega$ countable, $\mathcal{F} = 2^\Omega$, $P$ determined by point masses $p(\omega) = P(\{\omega\})$ with $\sum_\omega p(\omega) = 1$. Events have $P(A) = \sum_{\omega \in A} p(\omega)$.
- **Continuous**: $\Omega = \mathbb{R}^n$ (or a manifold), $\mathcal{F} = \mathcal{B}$, and $P$ has a density $f$ with $P(A) = \int_A f(x)\,dx$. Singletons have probability zero.
- **Mixed**: combinations — atoms plus continuous parts — handled uniformly by the Lebesgue–Stieltjes integral $\int g(x)\,dF(x)$ (Chapter 7).

## 4. Independence

### 4.1 Definition

Events $A$ and $B$ are **independent** if
$$P(A \cap B) = P(A)\,P(B).$$
Equivalently, $P(A \mid B) = P(A)$ when $P(B) > 0$: knowing $B$ occurred does not change the probability of $A$. Independence extends to collections: events $A_1, \dots, A_n$ are **mutually independent** if for every subcollection $P(\bigcap_{i \in S} A_i) = \prod_{i \in S} P(A_i)$. Mutual independence is stronger than pairwise independence (Chapter 6 gives a counterexample).

### 4.2 Operations preserving independence

- If $A_1,\dots,A_n$ are independent and we replace some by their complements, independence is preserved.
- Functions of independent random variables are independent (Chapter 7).
- **Conditional independence** given an event $C$: $P(A \cap B \mid C) = P(A \mid C)P(B \mid C)$ — a weaker and subtler notion treated in Chapter 6.

## 5. Conditional Probability

### 5.1 Definition and chain rule

For events $A, B$ with $P(B) > 0$, the **conditional probability** of $A$ given $B$ is
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}.$$
This is a probability measure on the restricted space (events intersected with $B$, renormalized). The **chain rule** (multiplication rule) follows immediately:
$$P(A \cap B) = P(A \mid B)\,P(B),$$
and iterates to $P(A_1 \cap \cdots \cap A_n) = P(A_1) \prod_{k=2}^n P(A_k \mid A_1 \cap \cdots \cap A_{k-1})$ — the basis of sequential probability calculations and of likelihood factorization.

### 5.2 Law of total probability

If $\{B_1, B_2, \dots\}$ is a partition of $\Omega$ (pairwise disjoint, union $\Omega$) with $P(B_i) > 0$, then for any event $A$:
$$P(A) = \sum_i P(A \mid B_i)\,P(B_i).$$
This is the **law of total probability** — the discrete version; the general version integrates over a conditioning variable (Chapter 9). It is the workhorse of mixture models, stratified sampling, and multi-stage experiments.

**Worked example.** A diagnostic test has sensitivity $P(+ \mid D) = 0.95$ and false-positive rate $P(+ \mid D^c) = 0.05$; disease prevalence $P(D) = 0.01$. Then
$$P(D \mid +) = \frac{0.95 \times 0.01}{0.95 \times 0.01 + 0.05 \times 0.99} = \frac{0.0095}{0.0095 + 0.0495} \approx 0.161.$$
Despite 95% sensitivity, only ~16% of positives are true cases — the base-rate fallacy made quantitative. This single computation motivates the entire Bayesian inference literature.

### 5.3 Bayes' theorem

Rearranging the chain rule gives **Bayes' theorem**:
$$P(B \mid A) = \frac{P(A \mid B)\,P(B)}{P(A)} = \frac{P(A \mid B)\,P(B)}{\sum_i P(A \mid B_i)\,P(B_i)},$$
where the denominator is expanded by total probability. Bayes' theorem converts "forward" probabilities $P(\text{data} \mid \text{hypothesis})$ into "inverse" probabilities $P(\text{hypothesis} \mid \text{data})$ — the mathematical engine of all Bayesian inference (Part VII) and of diagnostic reasoning.

**Odds form**: writing $O(B) = P(B)/P(B^c)$, Bayes' theorem becomes
$$O(B \mid A) = O(B) \cdot \frac{P(A \mid B)}{P(A \mid B^c)},$$
i.e., prior odds multiplied by the likelihood ratio. This form is used in forensic science, medical testing, and sequential probability ratios (Part XX).

### 5.4 Conditional independence and its subtlety

Events $A$ and $B$ are **conditionally independent given $C$** if $P(A \cap B \mid C) = P(A \mid C)P(B \mid C)$. Conditional independence does not imply marginal independence and vice versa — the classical example: $A$ = "rain", $B$ = "sprinkler on", $C$ = "grass wet". Given $C$, $A$ and $B$ are dependent (both cause wet grass); marginally they may be independent. This structure — dependence created by conditioning — is the algebraic form of **collider bias** and **Simpson's paradox** (Chapter 6), and underlies causal DAG reasoning (Part IX).

## 6. Inequalities for Events

- **Union bound (Boole's inequality)**: $P\left(\bigcup_n A_n\right) \le \sum_n P(A_n)$ — no independence needed. The workhorse of first-moment arguments in probability and statistics.
- **Bonferroni inequalities**: alternating bounds refining inclusion–exclusion.
- **Boole–Fréchet bounds**: $\max(0, P(A)+P(B)-1) \le P(A \cap B) \le \min(P(A), P(B))$ — the Fréchet–Hoeffding bounds on joint probabilities given marginals.
- **Cauchy–Schwarz for events**: $P(A \cap B)^2 \le P(A)P(B)$.

These are proved directly from the axioms by inclusion–exclusion and monotonicity; their random-variable counterparts (Markov, Chebyshev, Cauchy–Schwarz on expectations) are developed in Chapters 9–10.

### 6.1 More worked examples

**Example: three-event inclusion–exclusion.** For events $A, B, C$,
$$P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A\cap B) - P(A\cap C) - P(B\cap C) + P(A \cap B \cap C).$$
The alternating-sign structure is forced by countable additivity: each point in exactly $k$ of the sets is counted $\binom{k}{1} - \binom{k}{2} + \binom{k}{3} - \cdots = 1$ times — the binomial identity $\sum_{j\ge1} (-1)^{j-1}\binom{k}{j} = 1$ for $k \ge 1$. This combinatorial verification is the general pattern behind all inclusion–exclusion formulas.

**Example: Boole's inequality in use.** If $n$ rare events each have probability at most $\varepsilon$, their union has probability at most $n\varepsilon$ — regardless of dependence. This is why union bounds suffice for existence proofs (the probabilistic method) and why Bonferroni corrections in multiple testing use the same first-order bound. When events are rare and roughly independent, the union bound is nearly tight: $P(\cup A_i) \approx \sum P(A_i)$ to first order.

## 7. Constructing Probability Spaces

Two constructions recur:

- **Finite products**: for independent trials, $\Omega = \prod_{i=1}^n \Omega_i$ with product measure $P(A_1 \times \cdots \times A_n) = \prod P_i(A_i)$ — formalizing "independent repetitions."
- **Product spaces for sequences**: infinite product spaces require the Kolmogorov extension theorem (Part IV) to guarantee existence.

The **disintegration** of a joint space into conditional spaces — writing $P$ as an integral of conditional measures — is the measure-theoretic form of total probability and is treated in Part IV.

### 7.1 Product spaces in detail

For two probability spaces $(\Omega_1, \mathcal{F}_1, P_1)$ and $(\Omega_2, \mathcal{F}_2, P_2)$, the product space $(\Omega_1 \times \Omega_2, \mathcal{F}_1 \otimes \mathcal{F}_2, P_1 \otimes P_2)$ has the product $\sigma$-algebra generated by rectangles $A_1 \times A_2$ and product measure $P_1 \otimes P_2(A_1 \times A_2) = P_1(A_1)P_2(A_2)$ extended by Carathéodory's extension theorem. For countably many spaces, the product measure exists by Kolmogorov's extension theorem provided the finite-dimensional distributions are consistent — the theorem that makes infinite sequences of independent trials and stochastic processes well-defined (Part IV). Independence of coordinates under the product measure is the formal definition of "independent repetitions."

### 7.2 Probability as generalized length

The axioms admit a geometric reading: on $\Omega = [0,1]$ with Lebesgue measure, $P(A) = \lambda(A)$ is length; on $[0,1]^2$, area; on $\{1,\dots,6\}$ with uniform masses, counting measure normalized. Kolmogorov's axioms are precisely the properties shared by length, area, and count — nonnegative, normalized, additive. This unification is why "probability" can model physical length (uniform distributions), frequencies (discrete), and degrees of belief (subjective interpretations, Part XXIII) within one formalism.

## 7.3 Conditional probability as a new measure

A useful theorem: for fixed $B$ with $P(B) > 0$, the function $A \mapsto P(A \mid B)$ is itself a probability measure on $(\Omega, \mathcal{F})$. It satisfies nonnegativity, $P(\Omega \mid B) = P(B)/P(B) = 1$, and countable additivity because $P(\cdot \mid B) = P(\cdot \cap B)/P(B)$ inherits additivity from $P$. This justifies treating the conditional world as a probability space in its own right — the formal basis for "given that $B$ occurred, what is the probability of $A$?" — and for iterated conditioning $P(A \mid B \cap C)$ computed by successive renormalization. When $P(B) = 0$, the elementary definition fails; the measure-theoretic resolution (regular conditional distributions, Part IV) defines $P(\cdot \mid B)$ as a limit of $P(\cdot \mid B_\varepsilon)$ over shrinking neighborhoods — essential for conditioning on continuous variables like $X = x$.

### 7.4 Common errors to avoid

- **Treating $P(A \mid B)$ as $P(B \mid A)$**: the transposed conditional. Bayes' theorem is precisely the correction formula; neglecting the prior odds is the base-rate fallacy.
- **Assuming $P(A \mid B) = P(A)$ implies $P(A \mid B^c) = P(A)$**: marginal independence of $A$ and $B$ is a two-sided statement.
- **Applying total probability with an uncountable partition**: the discrete sum must be replaced by an integral; naively summing over uncountably many values is meaningless.
- **Confusing "probability of the hypothesis" with "probability of the data"**: $P(H \mid D) \neq P(D \mid H)$; the whole point of Bayes' theorem is the conversion.

## 8. Conclusion

The Kolmogorov axioms reduce probability to three requirements — nonnegative, normalized, countably additive — yet generate the entire theory: events as measurable sets, probability as measure, independence as factorization, conditioning as renormalization, and Bayes' theorem as the inversion formula connecting forward and inverse probabilities. Chapter 6 develops the combinatorial and conditional-probability machinery that makes these axioms computable.

## Cross-References

- Chapter 1 (Statistics as a Discipline; STAT-01-001)
- Chapter 2 (Mathematical Prerequisites I; STAT-01-002) — sets, functions, logic
- Chapter 3 (Mathematical Prerequisites II; STAT-01-003) — measure theory preview
- Chapter 6 (Combinatorial Probability and Conditional Probability; STAT-02-006)
- Chapter 7 (Random Variables; STAT-02-007) — measurable functions, distributions
- Later parts (by topic): measure-theoretic probability and regular conditional distributions (Part IV); hypothesis testing and Bayesian inference (Parts VI–VII); causal DAGs and collider bias (Part IX).

## References / Further Reading

- Kolmogorov, A. N. (1933). *Grundbegriffe der Wahrscheinlichkeitsrechnung*. Springer. (English: *Foundations of the Theory of Probability*, 1950, 2nd ed. 1956.)
- Billingsley, P. (1995). *Probability and Measure* (3rd ed.). Wiley.
- Durrett, R. (2019). *Probability: Theory and Examples* (5th ed.). Cambridge University Press.
- Grimmett, G., & Stirzaker, D. (2001). *Probability and Random Processes* (3rd ed.). Oxford University Press.
- Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vol. 1 (3rd ed.). Wiley.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
