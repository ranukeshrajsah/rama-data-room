---
title: "02 — Interview Preparation: Probability Puzzles and Brain Teasers"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/29_PROFESSIONAL_PRACTICE/02_interview_prep_probability_brain_teasers.md
document_type: document
last_reviewed: 2026-11-30
problem: "You pick one of three doors. Behind one is a car; behind the other two are goats. The host, who knows what's behind each door, opens one of the other doors revealing a goat. Should you switch to the remaining door?"
solution: "Yes — switching doubles your win probability from 1/3 to 2/3. The host's action provides information: the opened door was guaranteed to be a goat, so the remaining door has a 2/3 chance."
interview_lesson: conditional probability and updating beliefs.
---
# 02 — Interview Preparation: Probability Puzzles and Brain Teasers

## 2.1 Why Puzzles Matter

Quantitative finance interviews test **probabilistic reasoning**, **mathematical intuition**, and **the ability to think under pressure**. Puzzles are not about memorization — they assess how you decompose problems, handle uncertainty, and communicate your reasoning.

## 2.2 Classic Probability Puzzles

### 2.2.1 The Monty Hall problem

**Problem:** You pick one of three doors. Behind one is a car; behind the other two are goats. The host, who knows what's behind each door, opens one of the other doors revealing a goat. Should you switch to the remaining door?

**Solution:** Yes — switching doubles your win probability from 1/3 to 2/3. The host's action provides information: the opened door was guaranteed to be a goat, so the remaining door has a 2/3 chance.

**Interview lesson:** conditional probability and updating beliefs.

### 2.2.2 The birthday problem

**Problem:** How many people are needed for a 50% chance that two share a birthday?

**Solution:** ~23 people. The probability of no shared birthday is $\prod_{i=0}^{n-1}(1 - i/365)$. For $n = 23$, this is ~0.5.

**Interview lesson:** combinatorial probability, approximation, counterintuitive results.

### 2.2.3 The two-child problem

**Problem:** A parent has two children. One is a boy born on Tuesday. What is the probability the other is a girl?

**Solution:** 13/27, not 1/2. The Tuesday detail changes the conditional probability — there are 27 equally likely scenarios, 13 have a girl.

**Interview lesson:** careful enumeration of the sample space.

### 2.2.4 The gambler's ruin

**Problem:** A gambler with $X$ dollars plays a fair game, betting $1 at a time, until reaching $0 or $N. What is the probability of reaching $N$?

**Solution:** $X/N$. The gambler's ruin is a classic random walk problem — the probability is proportional to current wealth.

**Interview lesson:** random walks, martingales, boundary conditions.

### 2.2.5 The secretary problem

**Problem:** Interview $n$ candidates one at a time; you must hire one immediately or lose them. How do you maximize the probability of hiring the best?

**Solution:** Interview the first $n/e \approx 0.37n$ candidates without hiring; then hire the first candidate better than all previous. This maximizes success probability at ~37%.

**Interview lesson:** optimal stopping, sequential decision-making.






## 2.3 Brain Teasers and Fermi Problems

### 2.3.1 Fermi estimation

**Problem:** Estimate the number of piano tuners in Chicago.

**Solution:** Break it down:
- Chicago population: ~3M.
- Households: ~1.2M.
- Pianos per household: ~0.1 → ~120k pianos.
- Tunings per year: ~1 → ~120k tunings/year.
- Tunings per tuner per year: ~500 → ~240 tuners.

**Interview lesson:** decomposition, order-of-magnitude estimation, making assumptions explicit.

### 2.3.2 The coin weighing problem

**Problem:** You have 12 coins, one is counterfeit (heavier or lighter). Using a balance scale 3 times, find the counterfeit.

**Solution:** Divide into 3 groups of 4. Weigh 4 vs 4. If balanced, the counterfeit is in the remaining 4; if not, it's in the heavier/lighter group. Then weigh 2 vs 2 from the suspect group. This narrows to 1 coin in 3 weighings.

**Interview lesson:** information theory, binary search, systematic elimination.

### 2.3.3 The poisoned wine problem

**Problem:** 1000 bottles of wine, one is poisoned. You have 10 prisoners and 24 hours to find it. How?

**Solution:** Assign each prisoner a binary representation of bottle numbers (1–1000). Each prisoner drinks from all bottles where their bit is 1. After 24 hours, the dead prisoners' binary representation gives the poisoned bottle.

**Interview lesson:** binary encoding, information theory, parallel testing.

## 2.4 Probability Questions in Finance Context

### 2.4.1 Expected value of a trading strategy

**Problem:** A strategy wins $100 with probability 0.6 and loses $50 with probability 0.4. What is the expected value?

**Solution:** $0.6 \times 100 - 0.4 \times 50 = 60 - 20 = 40$.

**Interview lesson:** expected value, risk-reward, Kelly criterion.

### 2.4.2 Kelly criterion

**Problem:** A strategy has 60% win rate and 2:1 reward-to-risk. What fraction of bankroll should you bet?

**Solution:** Kelly fraction $f^* = p - q/b = 0.6 - 0.4/2 = 0.4$ — bet 40% of bankroll.

**Interview lesson:** position sizing, risk management, long-term growth.

### 2.4.3 Variance and Sharpe ratio

**Problem:** A strategy has mean return 10% and volatility 20%. What is the Sharpe ratio?

**Solution:** Sharpe = $0.10/0.20 = 0.5$ (assuming risk-free rate = 0).

**Interview lesson:** risk-adjusted returns, Sharpe ratio, information ratio.

## 2.5 How to Approach Puzzles

1. **Clarify the problem:** restate it in your own words; ask for clarification.
2. **Decompose:** break the problem into smaller parts.
3. **Enumerate:** list all possibilities systematically.
4. **Simplify:** solve a simpler version first.
5. **Check:** verify your answer makes sense.
6. **Communicate:** explain your reasoning step by step.

## 2.6 Common Pitfalls

- **Rushing:** take time to think; don't guess.
- **Overcomplicating:** start with the simplest approach.
- **Forgetting assumptions:** state your assumptions explicitly.
- **Not checking:** verify your answer before submitting.

## 2.7 References

- Grimmett, G. and Stirzaker, D. (2001), *Probability and Random Processes*, 3rd ed., Oxford UP.
- Mosteller, F. (1987), *Fifty Challenging Problems in Probability*, Dover.
- Bollobás, B. (2006), *The Art of Mathematics*, Cambridge UP.
- Pólya, G. (1957), *How to Solve It*, Princeton UP.
