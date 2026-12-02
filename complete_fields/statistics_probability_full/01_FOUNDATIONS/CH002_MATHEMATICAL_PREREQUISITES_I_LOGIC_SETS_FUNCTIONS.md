---
domain_id: STAT-01-002
title: Mathematical Prerequisites I — Logic, Sets, Functions, Proof, and Numerical Foundations
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p1-3
keywords: [mathematical prerequisites, logic, set theory, functions, proofs, inequalities, floating point, numerical stability]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/01_FOUNDATIONS/CH002_MATHEMATICAL_PREREQUISITES_I_LOGIC_SETS_FUNCTIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Mathematical Prerequisites I — Logic, Sets, Functions, Proof, and Numerical Foundations

## Abstract

This chapter collects the mathematical machinery assumed throughout the corpus that does not belong to analysis proper: formal logic and proof techniques, set theory and the language of events, functions and their classification, elementary inequalities and algebraic identities used constantly in probability, and the numerical foundations — floating-point arithmetic, rounding error, and stability — that determine whether a correct algorithm produces a correct answer. Chapter 3 covers the analytic prerequisites: sequences, series, limits, calculus, multivariable methods, linear algebra, and optimization. Together they form the working toolkit for every later chapter. [ESTABLISHED]

## Keywords

mathematical prerequisites, logic, set theory, functions, injective, surjective, bijective, proof by induction, proof by contradiction, inequalities, floating-point arithmetic, numerical stability, condition number

## 1. Why Prerequisites Matter in a Mathematical Corpus

A statistics corpus is not a statistics textbook; it assumes the reader can follow real analysis, elementary abstract algebra, and formal logic. The prerequisites are collected explicitly rather than assumed silently for two reasons. First, statistics uses a compressed notation — $\sigma$-algebras, $L^p$ spaces, characteristic functions, Radon–Nikodym derivatives — in which a single symbol can conceal an entire theory; naming the underlying objects prevents cargo-cult manipulation of formulas whose hypotheses have been forgotten. Second, errors in statistics are frequently *mathematical* errors rather than statistical ones: an unjustified interchange of limit and expectation, a misapplied inequality, a convergence claim that fails for heavy-tailed distributions, a proof by induction with a missing base case. The prerequisites below are the error-checking layer for everything that follows.

## 2. Logic and Proof

### 2.1 Propositional and predicate logic

Statistics is built on statements of the form "with probability at least $1-\alpha$, the interval covers the parameter." Formalizing such statements requires elementary logic:

- **Propositions** are statements with definite truth values; **connectives** ($\neg$, $\wedge$, $\vee$, $\Rightarrow$, $\Leftrightarrow$) combine them into compound statements.
- **Quantifiers**: $\forall$ (for all) and $\exists$ (there exists) range over domains. The order of quantifiers is part of the meaning: "$\forall x\,\exists y\; P(x,y)$" says every $x$ has some (possibly different) $y$ satisfying $P$, while "$\exists y\,\forall x\; P(x,y)$" asserts a single $y$ works for all $x$. Statistical claims are quantifier-sensitive: "there exists an unbiased estimator" is weaker than "for every parameter value, this estimator is unbiased."
- **Implication** $P \Rightarrow Q$ is false only when $P$ is true and $Q$ is false. Its **converse** ($Q \Rightarrow P$) and **contrapositive** ($\neg Q \Rightarrow \neg P$, which is logically equivalent to the original) are distinct objects; confusing converse with implication is a standard fallacy. The transposed-conditional fallacy — reading "reject $H_0$" as "the probability that $H_0$ is true is small" — is exactly this error in statistical dress, and it motivates much of the hypothesis-testing philosophy treated in Parts VI and XXIII.
- **Material versus strict implication**: in classical logic, a false premise makes an implication vacuously true. Probability theory sidesteps this by working with events and measures rather than material implication, but the habit of checking vacuity remains useful.

### 2.2 Proof techniques

Four proof patterns recur throughout the corpus:

- **Direct proof**: assume $P$, derive $Q$ by a chain of justified steps. Most derivations of distributional properties (means, variances, generating functions) are direct proofs.
- **Proof by contradiction**: assume $\neg Q$, derive a contradiction. Used constantly in probability — impossibility results (no unbiased estimator of certain functionals), uniqueness arguments, and the derivation of bounds by showing a violation would contradict a known inequality.
- **Proof by induction**: prove a base case and an inductive step $P(n) \Rightarrow P(n+1)$. Used for finite additivity, for the strong law's truncation arguments, for combinatorial identities such as Vandermonde's convolution $\sum_k \binom{m}{k}\binom{n}{r-k} = \binom{m+n}{r}$, and for recursion formulas satisfied by orthogonal polynomials.
- **Counterexample**: to disprove a universal claim, one counterexample suffices. The corpus relies on counterexamples heavily — pairwise independence does not imply mutual independence, convergence in probability does not imply almost-sure convergence, uncorrelated does not imply independent — because the boundary cases are where intuition fails and where the precise hypotheses of theorems live.

A related discipline is the distinction between **necessary and sufficient conditions**. Theorems in statistics are almost always of the form "under assumptions $A$, conclusion $C$ holds." The assumptions are sufficient for $C$; whether they are necessary is a separate, harder question usually left open. A result "requires normality" usually means "our proof uses normality," not "normality is logically required."

### 2.3 Worked examples of proof technique

**Example 1 (direct proof).** *Claim:* if $X$ and $Y$ are independent random variables, then $\operatorname{Cov}(X,Y) = 0$. *Proof:* independence gives $E[XY] = E[X]E[Y]$, so $\operatorname{Cov}(X,Y) = E[XY] - E[X]E[Y] = 0$. The proof is a chain of definitions and one theorem — the model for most "routine" results in the corpus.

**Example 2 (counterexample).** *Claim:* if $\operatorname{Cov}(X,Y)=0$, then $X$ and $Y$ are independent. *Disproof:* take $X \sim \mathrm{Uniform}\{-1,0,1\}$ and $Y = X^2$. Then $E[X]=0$, $E[XY] = E[X^3] = 0$, so $\operatorname{Cov}(X,Y)=0$, yet $Y$ is a deterministic function of $X$, hence maximally dependent. The claim fails; the correct statement is only the converse (independence implies zero covariance).

**Example 3 (contradiction).** *Claim:* no unbiased estimator of $1/\theta$ exists based on a single observation $X \sim \mathrm{Poisson}(\theta)$... (full treatment appears in Part VI; the technique is: suppose an unbiased estimator $T(X)$ existed, write $E_\theta[T(X)] = 1/\theta$ for all $\theta > 0$, expand both sides as power series in $\theta$, and equate coefficients — the left side is entire in $\theta$ while $1/\theta$ is not, contradiction). The pattern — assume existence, derive a property the two sides cannot share — is the workhorse of impossibility theorems.

## 3. Sets and the Language of Events

### 3.1 Sets, operations, and the algebra of events

A **set** is a collection of objects; $x \in A$ denotes membership. The operations — union $A \cup B$, intersection $A \cap B$, complement $A^c$ (relative to a universe), difference $A \setminus B$, subset $A \subseteq B$ — obey the Boolean laws: commutativity, associativity, idempotence, distributivity, identity, and De Morgan's laws $(A \cup B)^c = A^c \cap B^c$. These laws are not decorative: they are exactly the algebra obeyed by events in probability, and probability is a *finitely or countably additive measure on a set algebra* (Chapter 5). The inclusion–exclusion principle,
$$|A \cup B| = |A| + |B| - |A \cap B|,$$
generalizes to $n$ sets and to probability as $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ — the first instance of the measure-theoretic view.

The **Cartesian product** $A \times B = \{(a,b) : a \in A,\ b \in B\}$ constructs sample spaces of repeated trials; $A^n$ is the space of $n$-tuples. **Partitions** — collections of pairwise disjoint sets whose union is the whole space — underpin the law of total probability and mixture decompositions throughout the corpus.

### 3.2 Relations and functions

A **relation** $R \subseteq X \times Y$ generalizes functions; a **function** $f: X \to Y$ assigns each $x \in X$ exactly one $y \in Y$. The classification matters:

- **Injective** (one-to-one): distinct inputs give distinct outputs; $f$ admits a left inverse on its range.
- **Surjective** (onto): every $y \in Y$ is attained; $f$ admits a right inverse.
- **Bijective**: both; then $f$ has an inverse $f^{-1}$.

In probability, a random variable is a *measurable function* from a sample space to $\mathbb{R}$ (or $\mathbb{R}^k$); a distribution is the *pushforward measure* under such a function; the change-of-variables formula computes densities of transformed variables (Chapter 7). The composition rule $(f \circ g)(x) = f(g(x))$ and the chain rule for derivatives govern how distributions transform.

The **indicator function** $\mathbf{1}_A(x)$, equal to 1 on $A$ and 0 elsewhere, is the bridge between events and random variables: $P(A) = E[\mathbf{1}_A]$. Nearly every probabilistic identity has an indicator-function proof.

### 3.3 Cardinality and countability

Finite sets have cardinality $|A|$; infinite sets are **countable** if in bijection with $\mathbb{N}$ (or finite), otherwise **uncountable**. Countable additivity in probability applies exactly to countable collections of disjoint events. The distinction is not pedantic: an uncountable union of probability-zero events can have probability one (the union of all singletons of $[0,1]$ is the whole interval), which is why Kolmogorov's axioms restrict additivity to countable unions and why events must be restricted to a $\sigma$-algebra (Chapter 5).

### 3.4 Equivalence relations and partitions

An **equivalence relation** (reflexive, symmetric, transitive) partitions a set into equivalence classes. In statistics, exchangeability of random variables (Chapter 6), conditioning on $\sigma$-algebras (Part IV), and the partition of a sample space into atoms of a finite experiment are all instances. Recognizing when a problem reduces to a partition is often the key simplification.

### 3.5 A worked example: set algebra for events

Let $\Omega$ be the sample space of two independent coin flips, $\Omega = \{HH, HT, TH, TT\}$. Define events $A = \{\text{first flip is } H\} = \{HH, HT\}$ and $B = \{\text{second flip is } H\} = \{HH, TH\}$. Then $A \cup B = \{HH, HT, TH\}$ ("at least one head"), $A \cap B = \{HH\}$ ("two heads"), $A^c = \{TH, TT\}$. De Morgan's law gives $(A \cup B)^c = \{TT\} = A^c \cap B^c$ — "no heads" equals "first not $H$ and second not $H$." With the uniform probability $P(\omega) = 1/4$, inclusion–exclusion gives $P(A \cup B) = 1/2 + 1/2 - 1/4 = 3/4$, and independence gives $P(A \cap B) = P(A)P(B) = 1/4$, consistent with the direct count $|A \cap B|/|\Omega| = 1/4$. This small computation contains the entire apparatus of finite probability: sets as events, functions as outcomes, counting as measure.

## 4. Inequalities and Algebraic Identities

Probability is an inequality-driven subject: every bound, concentration result, and optimality theorem is an inequality. The working set:

- **AM–GM inequality**: for $a_1,\dots,a_n \ge 0$, $\frac{1}{n}\sum_i a_i \ge \left(\prod_i a_i\right)^{1/n}$, with equality iff all $a_i$ equal. Basis for entropy maximization and moment comparisons.
- **Cauchy–Schwarz**: $\left(\sum_i a_i b_i\right)^2 \le \left(\sum_i a_i^2\right)\left(\sum_i b_i^2\right)$, equality iff $(a_i)$ and $(b_i)$ are proportional. Its integral form underlies covariance bounds, $L^2$ theory, and the geometry of random variables (Chapter 9).
- **Young's inequality**: $ab \le a^p/p + b^q/q$ for $1/p + 1/q = 1$, $a,b \ge 0$ — the seed of Hölder's inequality (Chapter 10).
- **Triangle inequality** in $L^p$ norms: $\|X+Y\|_p \le \|X\|_p + \|Y\|_p$; Minkowski's inequality generalizes it.
- **Bernoulli's inequality**: $(1+x)^r \ge 1 + rx$ for $x \ge -1$, $r \ge 1$ or $r \le 0$; reversed for $0 \le r \le 1$. Used in moment bounds and large-deviation estimates.
- **Rearrangement and Chebyshev sum inequalities** for monotone sequences.
- **Data-processing and log-sum inequalities** underlying information theory (Part XVII).

Algebraic workhorses include the **binomial theorem** $(a+b)^n = \sum_{k=0}^n \binom{n}{k} a^k b^{n-k}$, the **geometric series** $\sum_{k=0}^\infty r^k = (1-r)^{-1}$ for $|r| < 1$, **telescoping sums** $\sum_{k=1}^n (a_{k+1}-a_k) = a_{n+1} - a_1$, and **Vandermonde's identity**. Expectation calculations are telescoping sums and binomial expansions in disguise; generating functions (Chapter 6) systematize them.

## 5. Numerical Foundations: Floating Point and Stability

### 5.1 Floating-point representation

Modern computers store reals in IEEE-754 format: a sign bit, an exponent, and a mantissa. Double precision gives roughly 15–16 significant decimal digits. Consequences that matter statistically:

- **Finite precision**: every stored number is rounded. Rounding errors accumulate; catastrophic cancellation occurs when subtracting nearly equal numbers (e.g., computing variance as $E[X^2] - (E[X])^2$ when $X$ has large mean and small variance).
- **Overflow and underflow**: $e^{1000}$ overflows to $\infty$; a product of many small probabilities underflows to $0$. Log-space computation — the *log-sum-exp* trick $\log\sum_i e^{a_i} = \max_j a_j + \log\sum_i e^{a_i - \max_j a_j}$ — exists precisely to avoid this and is used throughout computational statistics (Part XVI).
- **Non-associativity**: in floating point $(a+b)+c \neq a+(b+c)$ in general; summation order changes the result. Stable algorithms specify summation order deliberately (pairwise summation, compensated summation).

### 5.2 Error propagation and conditioning

If $y = f(x)$ is computed, the **condition number** $\kappa = |x f'(x)/f(x)|$ measures sensitivity of the output to input perturbation: $\kappa \approx 10^8$ means roughly eight digits of input precision are lost. Ill-conditioned problems — near-singular design matrices, nearly flat likelihoods, nearly collinear covariates — amplify input error regardless of algorithm quality. Numerical analysts distinguish *forward error* (error in the computed answer) from *backward error* (how much the input must be perturbed to make the computed answer exact); stable algorithms control both. These numerical errors are distinct from *statistical* errors (sampling variability, bias), which are controlled by design and estimators — a distinction that organizes Part XVI.

### 5.3 Reproducibility primitives

Pseudorandom number generators produce deterministic sequences that *mimic* randomness; a **seed** makes a simulation exactly reproducible. Every Monte Carlo result in this corpus should be reported with its seed, software versions, and algorithm — the computational analogue of stating model assumptions. The quality of pseudorandom generators (period length, lattice structure, statistical tests) is itself a topic of Part XVI.

### 5.4 Common numerical pitfalls in statistics

Four recurring failures deserve explicit warning, since they appear throughout the computational parts of the corpus:

1. **Variance via $E[X^2] - (E[X])^2$.** When $X$ has large mean and small variance, the two terms nearly cancel and rounding error dominates. The stable two-pass algorithm computes $\frac{1}{n}\sum (x_i - \bar{x})^2$; even better, Welford's online algorithm updates mean and sum of squared deviations simultaneously.
2. **Log-probability underflow.** Products of densities across many observations underflow to zero; all likelihood computations should be done in log space and exponentiated only at the end.
3. **Ill-conditioned normal equations.** Solving least squares via $X^\top X \beta = X^\top y$ squares the condition number; QR decomposition or the SVD is the stable route (Chapter 3, Part VIII).
4. **Summation order.** Naive left-to-right summation of $n$ terms accumulates error $O(n\epsilon)$; pairwise summation achieves $O(\log n \cdot \epsilon)$ and is the default in serious libraries.

### 5.5 What is *not* assumed

This chapter deliberately stops short of measure theory, topology, and functional analysis; those appear in Chapter 3 (at survey level) and in full in Part IV (measure-theoretic probability). The division is pragmatic: Chapters 2–3 give enough machinery to follow Chapters 5–12, and Part IV supplies the completion.

## 6. How the Prerequisites Are Used Later

- Set operations, partitions, De Morgan → events, $\sigma$-algebras, total probability (Chapters 5–6).
- Functions, measurability, composition → random variables, transformations, pushforward densities (Chapter 7).
- Inequalities (Cauchy–Schwarz, Hölder, Young, Bernoulli) → covariance bounds and the entire inequality chapter (Chapters 9–10).
- Induction, telescoping, binomial identities → finite additivity, strong-law truncation, combinatorial probability (Chapters 6, 11).
- Floating point, conditioning, log-sum-exp → numerical MLE, MCMC, stable density evaluation (Parts XVI, XXI).
- Logic and proof discipline → every theorem in the corpus carries explicit assumptions, because that is what makes it checkable rather than merely plausible.

## 7. Conclusion

The prerequisites of statistics are not a hurdle to be cleared but the language in which rigor is expressed. Logic supplies the quantifier discipline; set theory supplies events; functions supply random variables; inequalities supply bounds; numerics supplies the bridge between theory and computation. Chapter 3 completes the toolkit with analysis: sequences, limits, calculus, linear algebra, and optimization.

## Cross-References

- Chapter 1 (Statistics as a Discipline; STAT-01-001)
- Chapter 3 (Mathematical Prerequisites II: Analysis for Statistics; STAT-01-003)
- Chapter 5 (Axiomatic Probability; STAT-02-005) — $\sigma$-algebras and measures
- Chapter 7 (Random Variables; STAT-02-007) — measurable functions and transformations
- Chapter 10 (Inequalities and Bounds; STAT-03-010) — the inequality toolkit applied
- Later parts (by topic): computational foundations and numerical stability (Part XVI); reproducible computing (Part XXI).

## References / Further Reading

- Rudin, W. (1976). *Principles of Mathematical Analysis* (3rd ed.). McGraw-Hill — the standard real-analysis prerequisite.
- Halmos, P. R. (1960). *Naive Set Theory*. Van Nostrand — concise treatment of the set/function material above.
- Velleman, D. J. (2019). *How to Prove It: A Structured Approach* (2nd ed.). Cambridge University Press — proof techniques in the style used in this corpus.
- Higham, N. J. (2002). *Accuracy and Stability of Numerical Algorithms* (2nd ed.). SIAM — floating-point error and conditioning.
- Knuth, D. E. (1997). *The Art of Computer Programming*, Vol. 2: *Seminumerical Algorithms* (3rd ed.). Addison-Wesley — random number generation and floating-point arithmetic.
- Billingsley, P. (1995). *Probability and Measure* (3rd ed.). Wiley — for the measure-theoretic completion of these ideas.
