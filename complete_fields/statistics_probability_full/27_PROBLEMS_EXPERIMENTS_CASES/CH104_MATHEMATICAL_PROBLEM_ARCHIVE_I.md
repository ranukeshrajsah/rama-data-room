---
domain_id: STAT-27-104
title: Worked Mathematical Problems Archive I — Elementary Probability, Combinatorics, Distributions, Conditional Probability, Expectation and Variance
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p27
keywords: [worked problems, elementary probability, combinatorics, probability distributions, conditional probability, Bayes theorem, expectation, variance, problem archive]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/27_PROBLEMS_EXPERIMENTS_CASES/CH104_MATHEMATICAL_PROBLEM_ARCHIVE_I.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Worked Mathematical Problems Archive I — Elementary Probability, Combinatorics, Distributions, Conditional Probability, Expectation and Variance

## Abstract

This chapter opens Part XXVII's archive of worked mathematical problems. It collects a curated set of problems at the elementary and intermediate level of probability theory — probability calculations on finite sample spaces, counting and combinatorial arguments, calculations with the standard discrete and continuous distributions, conditional-probability and Bayes-theorem problems, and expectation/variance computations — each presented with a complete worked solution, commentary on the technique used, and pointers to the theorem-level treatment in Part XXV and the narrative treatments in Parts II–III. The problems are classical in the sense that their solutions are derivable from axioms, combinatorics, and distribution formulas alone; no simulation or data analysis is required. They are intended as a practice bank whose solutions double as miniature proofs of technique.

## Keywords

Worked problems, elementary probability, combinatorics, probability distributions, conditional probability, Bayes theorem, expectation, variance, problem archive.

## 1. Scope and Conventions

Throughout, $P$ denotes a probability measure on a probability space $(\Omega, \mathcal{F}, P)$; $X, Y, Z$ are random variables; $\binom{n}{k} = n!/(k!(n-k)!)$ is the binomial coefficient. Unless stated otherwise, dice are fair six-sided, coins are fair, and draws are without replacement only when explicitly stated. Each problem is labeled by topic and difficulty (1 = routine, 2 = requires a nontrivial idea, 3 = requires combining several tools). Solutions state the technique first, then the computation, then a remark on what could go wrong. The theorem statements behind every technique are archived in CH097–CH099 [STAT-25]; the probabilistic foundations appear in CH005–CH008 [STAT-02]. [ESTABLISHED]

## 2. Elementary Probability on Finite Sample Spaces

**Problem 2.1 (Dice sum; difficulty 1).** Two fair dice are rolled. Find (a) $P(\text{sum} = 7)$; (b) $P(\text{sum} > 9)$; (c) $P(\text{at least one die shows } 6 \mid \text{sum} = 7)$.

*Solution.* The sample space has $36$ equiprobable outcomes $(i,j)$. (a) Sum $=7$ occurs for $(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$: six outcomes, so $P = 6/36 = 1/6$. (b) Sum $>9$ means $10, 11, 12$: counts $3, 2, 1$, total $6$, so $P = 1/6$. (c) Among the six sum-$7$ outcomes, only $(1,6)$ and $(6,1)$ contain a six: $P = 2/6 = 1/3$. *Remark:* part (c) is a conditional probability computed by restricting the sample space to the conditioning event — the definition $P(A\mid B) = P(A\cap B)/P(B)$ applied directly.

**Problem 2.2 (At least one; difficulty 1).** In a class of $n$ students, each independently has probability $p$ of being left-handed. Find the probability that at least one student is left-handed, and the probability that exactly $k$ are.

*Solution.* "At least one" is the complement of "none": $1 - (1-p)^n$. Exactly $k$ is a binomial count: $\binom{n}{k}p^k(1-p)^{n-k}$. *Remark:* complement-of-none is the standard first move for "at least one" problems; the binomial formula is derived from independence in CH006.

**Problem 2.3 (Birthday problem; difficulty 2).** In a room of $n$ people, what is the probability that at least two share a birthday (365 equally likely days)? Evaluate for $n = 23$ and find the smallest $n$ giving probability $> 1/2$.

*Solution.* Use the complement: all birthdays distinct. Counting ordered $n$-tuples of distinct days: $365 \cdot 364 \cdots (365-n+1) = 365!/(365-n)!$ out of $365^n$ total tuples. Hence $P(\text{at least one collision}) = 1 - \frac{365!}{(365-n)!\,365^n} = 1 - \prod_{i=0}^{n-1}\left(1 - \frac{i}{365}\right)$. For $n = 23$ this equals approximately $0.507$. The threshold $n = 23$ follows because the product crosses $1/2$ between $n=22$ ($\approx 0.476$) and $n=23$. *Remark:* the approximation $1 - e^{-n(n-1)/(2\cdot 365)}$ explains why the threshold is near $\sqrt{2\ln 2 \cdot 365} \approx 22.5$ — a square-root law for collision probabilities that generalizes to the coupon-collector and hashing analyses in Part XX.

## 3. Combinatorial Problems

**Problem 3.1 (Committee; difficulty 1).** From $10$ people, choose a committee of $4$ with exactly $2$ women, given that $6$ are women and $4$ are men. How many committees? If committees are equally likely, what is the probability of exactly $2$ women?

*Solution.* Choose $2$ of $6$ women and $2$ of $4$ men: $\binom{6}{2}\binom{4}{2} = 15 \cdot 6 = 90$. Total committees: $\binom{10}{4} = 210$. Probability: $90/210 = 3/7 \approx 0.4286$. *Remark:* the hypergeometric structure — sampling without replacement from two types — recurs in acceptance sampling (Part XII/XVIII) and in the hypergeometric distribution chapter (CH007).

**Problem 3.2 (Card hands; difficulty 2).** Five cards are drawn without replacement from a standard $52$-card deck. Find (a) $P(\text{all five are hearts})$; (b) $P(\text{a flush: all same suit})$; (c) $P(\text{exactly two pairs})$.

*Solution.* (a) $\binom{13}{5}/\binom{52}{5} = 1287/2598960 \approx 4.95\times 10^{-4}$. (b) Four suits, so $4\binom{13}{5}/\binom{52}{5} \approx 1.98\times 10^{-3}$. (c) Two pairs plus one singleton: choose the two ranks for pairs $\binom{13}{2}$, choose suits for each pair $\binom{4}{2}^2$, choose the singleton rank $11$, its suit $4$, and divide by $5!/(2!2!1!) = 30$ arrangements — equivalently count unordered hands directly: $\binom{13}{2}\binom{4}{2}^2 \cdot 11 \cdot 4 = 78 \cdot 36 \cdot 44 = 123552$; divide by $\binom{52}{5} = 2598960$ to get $\approx 0.04754$. *Remark:* poker probabilities are the canonical application of multivariate hypergeometric counting; the same machinery computes probabilities in bridge and in randomized algorithm analysis.

**Problem 3.3 (Occupancy; difficulty 2).** $n$ balls are thrown independently and uniformly into $k$ boxes. Find the probability that a specified box is empty, and the expected number of empty boxes.

*Solution.* A specified box is empty with probability $(1 - 1/k)^n$ (each ball misses it). By linearity of expectation — which needs no independence — the expected number of empty boxes is $k(1-1/k)^n$. For $n = k$, this is $\approx k/e$. *Remark:* this is the occupancy problem underlying hashing analysis, balls-in-bins load balancing, and the coupon-collector problem (expected draws $k H_k$).

## 4. Distribution Problems

**Problem 4.1 (Binomial mean/variance; difficulty 1).** $X \sim \mathrm{Binomial}(n,p)$. Compute $E[X]$ and $\mathrm{Var}(X)$ from the pmf.

*Solution.* Write $X = \sum_{i=1}^n I_i$ with $I_i$ independent Bernoulli$(p)$. Then $E[X] = np$ by linearity, and $\mathrm{Var}(X) = \sum_i \mathrm{Var}(I_i) = np(1-p)$ since the indicators are independent (uncorrelated suffices). *Remark:* the indicator decomposition is the template for almost every mean/variance computation in this chapter and in CH008.

**Problem 4.2 (Poisson waiting time; difficulty 2).** Calls arrive at a switchboard as a Poisson process of rate $\lambda$ per hour. Find (a) $P(\text{exactly } 3 \text{ calls in } 1 \text{ hour})$ for $\lambda = 2$; (b) the probability that the waiting time for the first call exceeds $30$ minutes; (c) $E[\text{waiting time}]$ and its variance.

*Solution.* (a) $e^{-2}2^3/3! = 4e^{-2}/3 \approx 0.1804$. (b) Interarrival times are exponential: $P(T > 0.5) = e^{-2\cdot 0.5} = e^{-1} \approx 0.3679$. (c) $E[T] = 1/\lambda = 0.5$ hours, $\mathrm{Var}(T) = 1/\lambda^2 = 0.25$. *Remark:* the Poisson–exponential duality (counts are Poisson, gaps are exponential) is proved via the memoryless property; see CH007 and CH109.

**Problem 4.3 (Normal probability; difficulty 1).** $X \sim N(\mu, \sigma^2)$. Find $P(|X - \mu| \le \sigma)$, $P(|X-\mu| \le 2\sigma)$, $P(|X-\mu| \le 3\sigma)$, and the value $c$ with $P(|X-\mu| > c\sigma) = 0.05$.

*Solution.* Standardize $Z = (X-\mu)/\sigma \sim N(0,1)$: $P(|Z|\le 1) = 0.6827$, $P(|Z|\le 2) = 0.9545$, $P(|Z|\le 3) = 0.9973$ (the empirical rule). For the last, $P(|Z|>c) = 0.05$ gives $c = z_{0.975} = 1.96$. *Remark:* Chebyshev's inequality gives only $P(|Z|>3) \le 1/9 \approx 0.11$; the normal's actual tail is $0.0027$ — the gap between distribution-free and Gaussian tails is the whole point of concentration inequalities (CH009, CH098).

**Problem 4.5 (Geometric mean; difficulty 1).** A biased coin lands heads with probability $p$. Let $T$ be the number of tosses until the first head. Find $P(T > k)$, $E[T]$, $\mathrm{Var}(T)$, and the probability of needing more than $k$ tosses.

*Solution.* $P(T > k) = (1-p)^k$ — $T$ exceeds $k$ exactly when the first $k$ tosses are all tails. Writing $T = \sum_{j\ge0} \mathbf{1}\{T > j\}$ gives $E[T] = \sum_{j\ge0}(1-p)^j = 1/p$. For the second moment, $E[T^2] = \sum_j (2j+1)P(T>j) = \sum_j (2j+1)(1-p)^j = \frac{2-p}{p^2}$, so $\mathrm{Var}(T) = \frac{2-p}{p^2} - \frac{1}{p^2} = \frac{1-p}{p^2}$. *Remark:* the geometric is the discrete memoryless law; its variance $(1-p)/p^2$ equals its mean divided by $p$ — for rare events ($p$ small) the standard deviation is roughly $1/p$, i.e., of the same order as the mean, which is why waiting times for rare events are highly variable.

**Problem 4.6 (Uniform spacings; difficulty 3).** Let $U_1, U_2$ be independent $\mathrm{Uniform}(0,1)$. Find $P(|U_1 - U_2| < t)$ and the expected distance $E|U_1 - U_2|$.

*Solution.* The joint density is $1$ on the unit square. $P(|U_1-U_2| < t)$ is the area of the band $|x-y|<t$ inside the square: for $0 \le t \le 1$ this is $1 - (1-t)^2 = 2t - t^2$. For the expectation, integrate the tail: $E|U_1-U_2| = \int_0^1 P(|U_1-U_2| > s)\,ds = \int_0^1 (1-s)^2 ds = 1/3$. Equivalently, $E|U_1-U_2| = \int\int |x-y|\,dx\,dy = 1/3$ by symmetry. *Remark:* geometric probability reduces to area computation; spacings of uniform order statistics (the gaps between sorted uniforms) are Dirichlet$(1,\dots,1)$ and underlie scan statistics (Part XIII).

**Problem 4.4 (Exponential minimum; difficulty 2).** Two independent machines fail at exponential times with rates $\lambda_1, \lambda_2$. Find the distribution of the time until the first failure and its mean.

*Solution.* $P(\min(T_1,T_2) > t) = P(T_1>t)P(T_2>t) = e^{-(\lambda_1+\lambda_2)t}$ by independence, so $\min$ is exponential with rate $\lambda_1+\lambda_2$, mean $1/(\lambda_1+\lambda_2)$. *Remark:* competing exponentials is the simplest competing-risks calculation; the same memoryless argument extends to minimums of $n$ exponentials in reliability (Part XII).

## 5. Conditional Probability and Bayes Problems

**Problem 5.1 (Two children; difficulty 2).** A family has two children. Given that at least one is a girl, what is the probability both are girls? Given that the older child is a girl, same question.

*Solution.* Sample space $\{BB, BG, GB, GG\}$ equiprobable. Given at least one girl, conditioning set is $\{BG, GB, GG\}$, one of which is $GG$: $P = 1/3$. Given the older is a girl, the set is $\{GB, GG\}$: $P = 1/2$. *Remark:* the two answers differ because the conditioning events partition differently — the classic illustration that "at least one" and "a specified one" are different information, paralleling Simpson's-paradox-style conditioning pitfalls (Part VI).

**Problem 5.2 (Medical test; difficulty 2).** A disease has prevalence $1\%$. A test has sensitivity $95\%$ and specificity $90\%$. Find $P(\text{disease} \mid \text{positive})$.

*Solution.* Let $D$ = disease, $+$ = positive. $P(+\mid D) = 0.95$, $P(+\mid D^c) = 0.10$. Bayes: $P(D\mid +) = \frac{0.95 \cdot 0.01}{0.95\cdot0.01 + 0.10\cdot0.99} = \frac{0.0095}{0.0095 + 0.099} = \frac{0.0095}{0.1085} \approx 0.0876$. *Remark:* despite a "95% accurate" test, the posterior is under $9\%$ — base rates dominate, the canonical lesson of Bayes' theorem (CH026) and of predictive-value dependence on prevalence.

**Problem 5.3 (Urn transfer; difficulty 2).** An urn starts with $5$ red and $5$ black balls. One ball is drawn and returned with a second ball of the same color, then one ball is drawn again. Find the probability the second draw is red.

*Solution.* First draw red with probability $1/2$, leaving $6$ red, $5$ black; second red then has probability $6/11$. Similarly if first was black: $5/11$. Total: $\frac12\cdot\frac{6}{11} + \frac12\cdot\frac{5}{11} = \frac{11}{22} = 1/2$. *Remark:* Pólya-urn symmetry — the composition stays exchangeable; this is a discrete ancestor of Dirichlet-process reasoning (Part XX).

**Problem 5.4 (Monty Hall; difficulty 2).** On a game show, a prize is behind one of three doors; you pick a door, the host (who knows) opens a different empty door, and offers a switch. Should you switch?

*Solution.* Label your door $1$. The host's action reveals information: if your door was wrong (probability $2/3$), the prize is behind the other closed door with certainty; if your door was right (probability $1/3$), switching loses. Hence $P(\text{win}\mid\text{switch}) = 2/3$, $P(\text{win}\mid\text{stay}) = 1/3$. *Remark:* the host's non-random choice is the conditioning event; treating his reveal as random gives the wrong answer $1/2$. This is conditional probability with an informed agent — a staple of decision-theoretic analysis (CH028).

**Problem 5.5 (Independent trials and runs; difficulty 3).** A biased coin with $P(H) = p$ is tossed $n$ times. Show that the probability of exactly $r$ heads is $\binom{n}{r}p^r(1-p)^{n-r}$, and explain why the binomial coefficient counts *orders* rather than sets.

*Solution.* Each specific sequence with $r$ heads and $n-r$ tails has probability $p^r(1-p)^{n-r}$ by independence. There are $\binom{n}{r}$ such sequences — choose which $r$ of the $n$ positions are heads — and they are disjoint events, so probabilities add. The coefficient counts arrangements of labeled positions, not subsets of outcomes. *Remark:* this derivation is the template for all multinomial-type counting: independence makes sequence probabilities multiplicative, and combinatorics counts the sequences. The same argument yields the multinomial distribution for $k$ categories with cell probabilities $p_1,\dots,p_k$.

## 6. Expectation and Variance Problems

**Problem 6.1 (Dice sum; difficulty 1).** Find $E[S]$ and $\mathrm{Var}(S)$ for the sum $S$ of two independent dice.

*Solution.* For one die, $E[X] = 7/2$ and $E[X^2] = (1+4+9+16+25+36)/6 = 91/6$, so $\mathrm{Var}(X) = 91/6 - 49/4 = 35/12$. By independence, $E[S] = 7$, $\mathrm{Var}(S) = 2\cdot 35/12 = 35/6$. *Remark:* independence is what licenses adding variances; without it the covariance term appears (CH008, Theorem 5.3 there).

**Problem 6.2 (Record indicators; difficulty 3).** Cards are drawn one at a time without replacement from a shuffled $52$-card deck. Let $I_j = 1$ if the $j$-th card is a heart. Find $E[\sum_j I_j]$ and $\mathrm{Var}(\sum_j I_j)$.

*Solution.* There are $13$ hearts among $52$ cards. $E[I_j] = 13/52 = 1/4$ for every $j$ by symmetry, so the expected total is $52 \cdot 1/4 = 13$. For the variance, indicators are exchangeable but not independent: $P(I_j = I_k = 1) = \frac{13}{52}\cdot\frac{12}{51} = \frac{1}{17}$ for $j \ne k$, so $\mathrm{Cov}(I_j,I_k) = \frac{1}{17} - \frac{1}{16} = -\frac{1}{272}$. Then $\mathrm{Var}(\sum I_j) = 52\cdot\frac{1}{4}\cdot\frac{3}{4} + 52\cdot 51 \cdot \left(-\frac{1}{272}\right) = 9.75 - 9.75 = 0$. *Remark:* the total number of hearts drawn is identically $13$ — a deterministic quantity, so its variance is $0$. The computation is a check on the hypergeometric variance formula $n\frac{K}{N}(1-\frac{K}{N})\frac{N-n}{N-1}$ with $N = 52, K = 13, n = 52$: the finite-population correction factor $(N-n)/(N-1) = 0$ forces zero variance. This exemplifies how negative covariance encodes fixed totals.

**Problem 6.3 (Random sum; difficulty 2).** A box contains $n$ items, each defective independently with probability $p$. You inspect items until the first defective is found (or all $n$). Let $T$ be the number inspected. Find $E[T]$ and interpret.

*Solution.* $T$ is the minimum of a geometric-type stopping time truncated at $n$: $P(T > j) = (1-p)^j$ for $j = 0, \dots, n-1$, so $E[T] = \sum_{j=0}^{n-1} P(T>j) = \sum_{j=0}^{n-1}(1-p)^j = \frac{1-(1-p)^n}{p}$. *Remark:* the tail-sum formula $E[T] = \sum_j P(T > j)$ for positive integer $T$ is the workhorse behind expected waiting-time computations throughout the corpus.

**Problem 6.5 (Variance of a sample mean under dependence; difficulty 3).** Let $X_1, \dots, X_n$ be identically distributed with mean $\mu$, variance $\sigma^2$, and common pairwise covariance $c$ (an equicorrelated sequence). Find $\mathrm{Var}(\bar X_n)$ and discuss what happens as $n \to \infty$.

*Solution.* $\mathrm{Var}(\sum_i X_i) = n\sigma^2 + n(n-1)c$, so $\mathrm{Var}(\bar X_n) = \frac{\sigma^2}{n} + \frac{n-1}{n}c \to c$ as $n\to\infty$. Unless $c = 0$, the variance of the mean does not vanish: averaging does not reduce uncertainty when all observations share a common source of variation. This is the algebraic reason cluster sampling requires design-effect corrections and why random-effects models (Part VIII) exist. *Remark:* equicorrelation is the simplest dependence model; it appears in intraclass correlation, twin studies, and shared-environment effects.

**Problem 6.4 (Insurance; difficulty 2).** An insurer pays $X$ for a claim where $X$ is exponential with mean $\mu$, but the policy caps payment at $c$ and charges premium $\pi$. Find expected payout and expected profit $\pi - \min(X,c)$.

*Solution.* $E[\min(X,c)] = \int_0^c x\,\frac{1}{\mu}e^{-x/\mu}dx + c\,P(X>c) = \mu(1 - e^{-c/\mu})$. Expected profit $= \pi - \mu(1-e^{-c/\mu})$. *Remark:* capped-loss expectations are the basis of limited expected value theory in reinsurance and of stop-loss transforms in actuarial science (Part XII reliability/extremes).

## 7. Pedagogical Notes on the Archive

Three patterns recur across the solutions and are worth naming for readers building problem-solving skill. First, *complement first*: "at least one" and "no more than" problems are almost always easiest via complements. Second, *indicator decomposition*: expectations of counts are sums of marginal probabilities via linearity, even under dependence; variances require covariance bookkeeping. Third, *conditioning partitions*: Bayes-type problems are solved by identifying the partition of the sample space and applying the law of total probability — the same structure that underlies likelihood, sufficiency, and Bayesian updating (CH021–CH027). Each problem above maps to a theorem in CH097–CH099; consult those entries for proofs of the formulas used here.

## 8. Conclusion

This archive demonstrates that elementary probability is a small toolkit — counting, complements, conditioning, linearity, distribution formulas — applied with discipline. The worked solutions double as proof sketches for the axioms-to-expectation chain developed in Parts II–III and archived theorem-by-theorem in Part XXV. CH105 continues the archive at the research frontier.

## Cross-References

- Chapter 5 (Axiomatic Probability; STAT-02-005)
- Chapter 6 (Combinatorial and Conditional Probability; STAT-02-006)
- Chapter 7 (Random Variables and Distributions; STAT-02-007)
- Chapter 8 (Expectation and Moments; STAT-02-008)
- Chapter 97 (Probability Theorems I; STAT-25-097)
- Chapter 98 (Probability Theorems II — Inequalities and Limit Theorems; STAT-25-098)
- Chapter 109 (Encyclopedia: Distributions and Theorems; STAT-28-109)

## References / Further Reading

- Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vol. 1, 3rd ed. Wiley. (Standard source for all elementary problems; Sections on combinatorial probability, occupancy, and conditional probability.)
- Grimmett, G. and Stirzaker, D. (2001). *Probability and Random Processes*, 3rd ed. Oxford University Press.
- Blitzstein, J. and Hwang, J. (2015). *Introduction to Probability*, 2nd ed. CRC Press. (Indicator-decomposition and symmetry techniques.)
- Ross, S. (2014). *A First Course in Probability*, 9th ed. Pearson. (Birthday problem, balls-in-bins, and stopping-time problems.)
