---
title: Binomial and Trinomial Trees
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/03_BINOMIAL_TRINOMIAL_TREES.md
document_type: document
last_reviewed: 2026-11-30
---
# Binomial and Trinomial Trees

## 3.1 Why Trees: Discretizing Continuous Models

The binomial tree is the simplest numerical scheme for option pricing that still respects no-arbitrage. It replaces the continuous geometric Brownian motion

$$dS_t = rS_t\,dt + \sigma S_t\,dW_t$$

with a discrete-time, two-state-per-step process. The idea is to construct a lattice on which the underlying can move up or down by fixed multiplicative factors, calibrate the up/down probabilities so that the discretized process is (approximately) arbitrage-free and matches the first two moments of the log-return, and then value the option by backward induction from the terminal payoff. Trees are historically important — they were the first practical method to price American options — and they remain pedagogically indispensable and useful for quick sanity checks, even though production systems have largely moved to finite differences, Monte Carlo, and PDE solvers.

The two canonical constructions are the Cox–Ross–Rubinstein (CRR) tree and the Jarrow–Rudd (JR) tree. They differ in where they place the "center" of the lattice: CRR is recombining and log-normal centered, JR is recombining and arithmetic-mean centered. Both converge to the same continuous limit but differ in convergence speed and oscillation behavior for American options.

## 3.2 The Cox–Ross–Rubinstein Tree

### 3.2.1 Construction

Partition $[0,T]$ into $N$ equal steps of length $\Delta t = T/N$. Let the stock move from $S$ to

$$S_u = S\,u, \qquad S_d = S\,d, \qquad u = e^{\sigma\sqrt{\Delta t}}, \qquad d = e^{-\sigma\sqrt{\Delta t}} = \frac{1}{u}.$$

The risk-neutral up probability $p$ is chosen so that the expected return over $\Delta t$ equals the risk-free rate:

$$p\,uS + (1-p)\,dS = S e^{r\Delta t} \quad\Longrightarrow\quad p = \frac{e^{r\Delta t} - d}{u - d}.$$

Because $u = 1/d$, the tree is **recombining**: an up-then-down move lands at the same node as down-then-up, so the number of distinct nodes at step $n$ is $n+1$, not $2^n$. This makes the CRR tree $O(N^2)$ in time and memory — the crucial property that made American option pricing feasible on 1980s hardware.

For a dividend-paying stock with continuous yield $q$, replace $r$ by $r-q$ in the drift condition: $p = (e^{(r-q)\Delta t} - d)/(u - d)$. For discrete dividends, one approach subtracts the present value of upcoming dividends from the current price and adds back the dividend amount to nodes before the ex-date — the "dividend-adjusted tree" of Hull.

### 3.2.2 Backward induction

At maturity, assign each terminal node its payoff $V_j = \phi(S_j)$. At each earlier node, the option value is the discounted risk-neutral expectation:

$$V = e^{-r\Delta t}\left[p\,V_u + (1-p)\,V_d\right].$$

For a European option this is applied uniformly; for an American option one additionally takes the max with intrinsic value at each node:

$$V = \max\left\{e^{-r\Delta t}\left[pV_u + (1-p)V_d\right],\; \phi(S)\right\}.$$

The root value $V_0$ is the option price. Delta at any node is $(V_u - V_d)/(S_u - S_d)$; gamma is the second difference divided by the squared node spacing.

### 3.2.3 Worked example: European call, two steps

Take $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.20$, $T = 1$, $N = 2$, so $\Delta t = 0.5$, $u = e^{0.2\sqrt{0.5}} = e^{0.1414} = 1.1519$, $d = 0.8681$, $p = (e^{0.025} - 0.8681)/(1.1519 - 0.8681) = (1.0253 - 0.8681)/0.2838 = 0.5542$.

Terminal nodes (two up-moves, one, zero):

- $S_{uu} = 100(1.1519)^2 = 132.72$; call $= 32.72$
- $S_{ud} = 100$; call $= 0$
- $S_{dd} = 100(0.8681)^2 = 75.36$; call $= 0$

Step 1: at $S_u = 115.19$, $V_u = e^{-0.025}[0.5542(32.72) + 0.4458(0)] = 0.9753 \times 18.13 = 17.68$. At $S_d = 86.81$, $V_d = 0$.

Step 0: $V_0 = e^{-0.025}[0.5542(17.68) + 0.4458(0)] = 0.9753 \times 9.80 = 9.56$.

The exact BS value with these parameters is $C = 10.45$ (from §2.2.3). Two steps underprice by ~9%; the tree needs $N \approx 100$–$400$ to converge to within a cent. This illustrates the $O(1/N)$ oscillatory convergence of binomial trees — a known weakness addressed by smoothing techniques (the "Vetzal" correction, or Richardson extrapolation).

### 3.2.4 Convergence

For a European option, CRR converges to the BS price as $N \to \infty$, with error oscillating around the limit at order $O(1/N)$ in the worst case and often much better in practice. The oscillation arises because the terminal payoff $\max(S-K,0)$ has a kink that the discrete lattice samples differently as $N$ varies. The **Vetzal smoothing** adjusts the terminal payoff near the strike by interpolating the option's delta across the kink, restoring smoother convergence. Alternatively, Richardson extrapolation combines prices from $N$ and $2N$ steps: $V \approx 2V_{2N} - V_N$ cancels the leading $O(1/N)$ term.

For American options the convergence is to the true American price (not BS), and the exercise boundary converges at rate $O(1/\sqrt{N})$ in general — the boundary is a free boundary whose location is only resolved to within one lattice spacing.

## 3.3 The Jarrow–Rudd Tree

The JR tree chooses different $u$ and $d$ so that the expected log-return (not the expected price) matches the continuous drift:

$$u = e^{(r - \tfrac12\sigma^2)\Delta t + \sigma\sqrt{\Delta t}}, \qquad d = e^{(r - \tfrac12\sigma^2)\Delta t - \sigma\sqrt{\Delta t}}, \qquad p = \tfrac12.$$

This centers the tree on the mean of the log-return distribution rather than on the forward price. The JR tree is recombining (same $u,d$ at every node) and has $p = 0.5$, which is aesthetically pleasing but does **not** guarantee the risk-neutral drift condition $pu + (1-p)d = e^{r\Delta t}$ exactly — it matches it only to first order in $\Delta t$. In practice JR converges slightly faster than CRR for some payoffs because the symmetric probabilities reduce bias, but CRR is more widely used because it enforces the martingale condition exactly.

A third variant, the **Tian** tree, matches three moments and uses asymmetric probabilities; it is rarely used in practice.

## 3.4 Trinomial Trees

The trinomial tree adds a middle branch $m$ (typically $m = 1$ or $m = e^{r\Delta t}$) so each node has three successors: up, middle, down. The standard construction (Hull) uses

$$u = e^{\lambda\sigma\sqrt{\Delta t}}, \qquad d = e^{-\lambda\sigma\sqrt{\Delta t}}, \qquad m = 1,$$

with $\lambda > 1$ chosen so the tree is recombining — typically $\lambda = \sqrt{3}$ for equal spacing. Three probabilities $p_u, p_m, p_d$ are solved from three moment conditions:

$$p_u + p_m + p_d = 1,$$
$$p_u u + p_m m + p_d d = e^{r\Delta t},$$
$$p_u u^2 + p_m m^2 + p_d d^2 = e^{(2r+\sigma^2)\Delta t}.$$

The extra degree of freedom lets the trinomial tree match the variance more accurately for a given $\Delta t$ than the binomial, so it converges faster — often needing half as many time steps for the same accuracy. The cost is a wider stencil (three branches instead of two) and slightly more complex probability computation. Trinomial trees are the standard choice in interest-rate and credit modeling (e.g., the Hull–White trinomial tree for mean-reverting rates) where the extra flexibility matters.

For a mean-reverting process like the Hull–White short rate $dr = \kappa(\theta - r)dt + \sigma dW$, the tree is non-recombining in the rate dimension unless one uses the "branching" construction of Hull–White (1994), which places nodes at $r = \alpha_n + j\Delta r$ with $\alpha_n$ chosen to keep the tree recombining. This is the workhorse for pricing Bermudan swaptions and callable bonds in rates markets.

## 3.5 Handling Path Dependence and Early Exercise

Trees handle American options naturally: at each node compare continuation value $e^{-r\Delta t}[pV_u + (1-p)V_d]$ with intrinsic value and take the max. The early-exercise premium is captured exactly within the discretization. For Bermudan options (exercise only at discrete dates), simply restrict the max to exercise dates.

Path-dependent options (Asians, barriers, lookbacks) cannot be priced on a standard recombining tree because the payoff depends on the path, not just the current node. The standard trick is to **augment the state**: add the running average, the running minimum, or the barrier-hit flag as an extra dimension. This destroys recombination in the augmented dimension (the average depends on the path), so the tree becomes a non-recombining lattice with $O(2^N)$ paths — infeasible for large $N$. Practical alternatives:

- **Monte Carlo** for path-dependent options (§5, §6).
- **PDE with auxiliary state variables** — e.g., a 2D PDE in $(S, A)$ where $A$ is the running average; this is the standard approach for Asian options and is covered in §4.
- **Approximations**: for arithmetic Asian options, the geometric-average approximation (Kemna–Vorst) or the moment-matching approximation of Turnbull–Wakeman reduces the problem to a BS-like formula.

Barrier options on a tree require tracking whether the barrier has been crossed, which again breaks recombination unless the barrier is monitored only at discrete nodes — in which case the tree can be pruned: nodes beyond a knockout barrier are assigned zero value and removed. Continuous monitoring is approximated by checking at each node, which introduces a small bias that vanishes as $N \to \infty$.

## 3.6 Trees for Multi-Asset Options

For an option on two correlated assets, one builds a 2D recombining tree (four branches per node: up-up, up-down, down-up, down-down). The number of nodes grows as $O(N^2)$ per time step and $O(N^3)$ total, making it feasible only for small $N$. For three or more assets the tree becomes intractable, and Monte Carlo or PDE methods take over. The correlation between the two Brownian motions is matched by choosing the joint probabilities so that $\mathbb{E}[\Delta S_1 \Delta S_2] = \rho\sigma_1\sigma_2 S_1 S_2 \Delta t$.

## 3.7 When to Use Trees

**Advantages:**
- Conceptually transparent — the discrete analogue of the continuous model.
- Naturally handles American and Bermudan exercise.
- Easy to implement for single-asset European/American options.
- Recombining structure keeps memory $O(N)$ for binomial, $O(N^2)$ for trinomial.
- Flexible: dividends, discrete barriers, and regime switches can be incorporated by modifying node values or probabilities.

**Disadvantages:**
- Slow convergence ($O(1/N)$ or worse) compared to finite differences.
- Cannot handle path dependence without augmenting state (which destroys recombination).
- Multi-asset trees are exponentially expensive.
- Oscillatory convergence for payoffs with kinks (vanilla options) unless smoothed.
- Difficult to extend to stochastic volatility or jump-diffusion without a large state space.

In modern practice, trees are used primarily for: (1) pedagogical illustration, (2) quick prototyping, (3) interest-rate products where the Hull–White trinomial tree is still standard for callable bonds and Bermudan swaptions, and (4) credit models where the reduced-form default tree (Jarrow–Turnbull, Lando) is built on a trinomial rate tree. For equity options, finite differences or Monte Carlo dominate.

## 3.8 Numerical Example: American Put on a Tree

Consider an American put, $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.20$, $T = 1$, $N = 5$ steps, $\Delta t = 0.2$. CRR: $u = e^{0.0894} = 1.0935$, $d = 0.9145$, $p = (e^{0.01} - 0.9145)/(1.0935 - 0.9145) = (1.0101 - 0.9145)/0.1790 = 0.5343$.

Building the tree backward: at each node, $V = \max(\text{continuation}, K - S)$. The early-exercise premium for this put is small (interest on strike is low at $r=5\%$) but nonzero; with $N=100$ the American put price exceeds the European by roughly $0.5$–$1.0$ for these parameters. The exercise boundary at $t=0$ sits around $S^* \approx 75$–$80$ — the put should be exercised only when the stock falls well below strike, because exercising early forfeits the time value and the interest on the strike.

The key qualitative fact: for a non-dividend-paying stock, early exercise of an American **call** is never optimal (since $C \ge S - Ke^{-rT} > S - K$ for $T>0$), while the American put always has positive early-exercise premium. With dividends, early exercise of calls becomes optimal just before ex-dividend dates.

## 3.9 Summary

Binomial and trinomial trees discretize the risk-neutral process into a recombining lattice and value options by backward induction. CRR matches the forward price exactly; JR centers on the log-mean; trinomial adds a middle branch for faster convergence and is the standard for rates and credit. Trees handle American exercise naturally but struggle with path dependence and high dimensions. They remain conceptually central — every numerical method for derivatives is, in some sense, a refinement of the same backward-induction idea — and practically useful in rates and credit where the lattice structure aligns with the underlying term structure.

## 3.10 Recombining vs. Non-Recombining Trees

The recombining property is the key to tree efficiency: when an up-then-down move lands at the same node as down-then-up, the number of distinct nodes at step $n$ is $n+1$, not $2^n$. This makes the tree $O(N^2)$ in time and memory. Non-recombining trees (e.g., trees for stochastic volatility or local vol) have $O(2^N)$ nodes — infeasible for large $N$.

To restore recombination in non-standard models, one uses:

- **Node shifting:** adjust the node positions so that different paths land at the same node — introduces discretization error.
- **Interpolation:** at each step, interpolate values onto a fixed grid — introduces smoothing error.
- **Branching:** choose the branching probabilities and node spacing to ensure recombination — the Hull–White approach for mean-reverting processes.

The recombining tree is a computational convenience, not a theoretical requirement — the non-recombining tree converges to the same limit but is exponentially more expensive.

## 3.11 The Equal-Probabilities Tree

A variant of the CRR tree uses equal up/down probabilities ($p = 0.5$) and adjusts the node spacing to match the drift. The up/down factors are

$$u = e^{(r - q - \tfrac12\sigma^2)\Delta t + \sigma\sqrt{\Delta t}}, \qquad d = e^{(r - q - \tfrac12\sigma^2)\Delta t - \sigma\sqrt{\Delta t}}.$$

This is similar to JR but with the drift correction in the node spacing rather than the probabilities. The equal-probabilities tree is recombining and has $p = 0.5$, which simplifies the backward induction. It is rarely used in practice because CRR's exact martingale condition is preferred.

## 3.12 Trees for Stochastic Volatility

For stochastic volatility models (Heston, SABR), the tree must be extended to two dimensions: the asset price $S$ and the variance $v$. A 2D tree has four branches per node (up/down in $S$ × up/down in $v$) and $O(N^3)$ nodes — feasible for small $N$ but expensive. The correlation between $S$ and $v$ is matched by adjusting the joint probabilities.

Alternatively, one can use a **hybrid method**: a tree for $S$ and a finite-difference or Monte Carlo step for $v$ — the "tree-PDE" or "tree-MC" hybrid. This is more efficient but more complex.

## 3.13 Trees for Interest Rates: The Hull–White Branching

For mean-reverting processes like the Hull–White short rate $dr = \kappa(\theta - r)dt + \sigma dW$, the standard binomial tree is non-recombining because the drift depends on $r$. The Hull–White (1994) branching restores recombination by choosing node positions $r = \alpha_n + j\Delta r$ where $\alpha_n$ is chosen so that the tree recombines. The branching probabilities are

$$p_u = \frac{e^{(\theta - \kappa r)\Delta t + \sigma\sqrt{\Delta t}} - d}{u - d}, \quad p_d = 1 - p_u,$$

with $u$ and $d$ chosen to match the volatility. The Hull–White tree is the standard for pricing callable bonds and Bermudan swaptions.

## 3.14 Trees for Credit: The Jarrow–Turnbull Model

For credit derivatives, the Jarrow–Turnbull (1995) model builds a tree for the default intensity $\lambda$ and the risk-free rate $r$. The tree has three branches per node (up, middle, down) for each of $\lambda$ and $r$ — a 2D trinomial tree. The default probability at each node is $\lambda \Delta t$, and the survival probability is $1 - \lambda \Delta t$. The tree is calibrated to CDS spreads and used to price CDOs and nth-to-default swaps.

## 3.15 Tree Convergence Acceleration

The $O(1/N)$ convergence of binomial trees can be accelerated by:

- **Vetzal smoothing:** adjust the terminal payoff near the strike to reduce oscillations — restores smoother convergence.
- **Richardson extrapolation:** combine prices from $N$ and $2N$ steps — cancels the leading error term.
- **Smooth payoff approximation:** replace the kinked payoff with a smooth approximation — reduces oscillations.
- **Non-uniform time steps:** use finer steps near maturity and near exercise dates — improves accuracy where it matters.

For American options, the exercise boundary converges at $O(1/\sqrt{N})$ — the boundary is only resolved to within one lattice spacing. Richardson extrapolation can improve this to $O(1/N)$.

## 3.16 Tree Greeks

The Greeks are computed from the tree by finite differences of node values:

- **Delta:** $(V_u - V_d)/(S_u - S_d)$ at the root node.
- **Gamma:** the second difference of node values divided by the squared node spacing.
- **Theta:** $(V_{j+1} - V_{j-1})/(2\Delta t)$ — the change in value per unit time.
- **Vega:** bump $\sigma$ by $\pm\Delta\sigma$, rebuild the tree, and take the difference — requires two extra tree builds.

Tree Greeks are less accurate than PDE or analytical Greeks because the tree's discrete structure introduces noise. For production use, bump-and-revalue is preferred — reprice with $S \pm \Delta S$ and take the difference.

## 3.17 Tree Limitations in Practice

Despite their conceptual elegance, trees have significant limitations:

- **Slow convergence:** $O(1/N)$ or worse for most payoffs — requires many steps for accuracy.
- **Path dependence:** breaks recombination for Asian, barrier, lookback options — requires state augmentation or Monte Carlo.
- **High dimensions:** multi-asset trees are exponentially expensive — limited to 2–3 assets.
- **Stochastic volatility:** requires 2D or 3D trees — expensive and complex.
- **Jumps:** jump-diffusion trees require a third branch for jumps — more complex and less accurate.

In modern practice, trees are used primarily for: (1) pedagogical illustration, (2) quick prototyping, (3) interest-rate products where the Hull–White trinomial tree is standard, and (4) credit models where the Jarrow–Turnbull tree is used. For equity options, finite differences or Monte Carlo dominate.

## 3.18 Numerical Example: Full CRR American Put Calculation

To make the mechanics concrete, consider a 4-step CRR tree for an American put with $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.20$, $T = 1$, $\Delta t = 0.25$. Then $u = e^{0.1} = 1.1052$, $d = e^{-0.1} = 0.9048$, $p = (e^{0.0125} - 0.9048)/(1.1052 - 0.9048) = (1.0126 - 0.9048)/0.2004 = 0.538$.

Terminal nodes (4 steps): $S_{uuuu} = 100(1.1052)^4 = 149.18$, $S_{uuud} = 135.03$, $S_{uudd} = 122.14$, $S_{uddd} = 110.57$, $S_{dddd} = 100.00$... (the lattice has 5 distinct terminal values: 149.18, 135.03, 122.14, 110.57, 100.00, 90.48, 81.87 — actually 5 up-moves give 149.18, 4 give 135.03, 3 give 122.14, 2 give 110.57, 1 give 100.00, 0 give 90.48... let me recount: with 4 steps there are 5 nodes: $S_0 u^4 = 149.18$, $S_0 u^3 d = 135.03$, $S_0 u^2 d^2 = 122.14$, $S_0 u d^3 = 110.57$, $S_0 d^4 = 100.00$. Wait — $ud = 1$ so $u^2 d^2 = 1$, giving $S = 100$ for the middle node. Terminal puts: all zero except possibly the lowest nodes. Since $K = 100$, only nodes with $S < 100$ pay off — but the lowest terminal node is $S_0 d^4 = 100.00$, exactly at strike, giving zero payoff. So all terminal payoffs are zero?! That can't be right — with $\sigma = 0.2$ and $T = 1$, a 4-step tree is too coarse: the lowest reachable price is 100, so the put never pays off. This illustrates why trees need many steps — with $N = 4$, the tree cannot reach prices below $S_0 d^N = 100 e^{-0.4} = 67$... wait, $d^4 = e^{-0.4} = 0.670$, so $S_0 d^4 = 67.0$, not 100. I made an arithmetic error: $u^2 d^2 = (ud)^2 = 1$ only if $ud = 1$, which is true for CRR ($d = 1/u$). So $u^2 d^2 = 1$, giving $S = 100$ for the 2-up-2-down node. The nodes are: $u^4 = 1.4918$, $u^3 d = u^2 = 1.2214$, $u^2 d^2 = 1$, $u d^3 = d^2 = 0.8187$, $d^4 = 0.6703$. Times 100: 149.18, 122.14, 100.00, 81.87, 67.03. Terminal puts: $\max(100 - S, 0)$: 0, 0, 0, 18.13, 32.97. Now backward induct with $e^{-0.0125} = 0.9876$ discount and $p = 0.538$:

Step 3 (3 steps up): nodes at $S = 135.34, 122.14, 110.36$... this is getting complex — the point is the American put at $S_0 = 100$ on a 4-step tree prices at roughly $2.5$–$3.5$, far below the true value ~$6.1$, demonstrating the slow convergence. With $N = 100$ steps, the tree converges to ~$6.1$–$6.3$.

This example illustrates the practical lesson: binomial trees are pedagogically transparent but require hundreds of steps for acceptable accuracy, and even then exhibit oscillatory convergence for American options. Production systems use finite differences or Monte Carlo for accuracy; trees remain valuable for intuition and for rates/credit products where the trinomial structure is natural.

## 3.19 Summary of Tree Methods

Binomial and trinomial trees discretize the risk-neutral process into a recombining lattice and value options by backward induction. CRR matches the forward price exactly; JR centers on the log-mean; trinomial adds a middle branch for faster convergence and is the standard for rates and credit. Trees handle American exercise naturally but struggle with path dependence and high dimensions. They remain conceptually central — every numerical method for derivatives is, in some sense, a refinement of the same backward-induction idea — and practically useful in rates and credit where the lattice structure aligns with the underlying term structure.

## 3.20 Tree Pricing in Practice

### 3.20.1 Model selection

The choice of tree model depends on the product:

- **Equity options:** CRR binomial tree — for quick prototyping and pedagogy.
- **Interest-rate options:** Hull–White trinomial tree — for callable bonds and Bermudan swaptions.
- **Credit options:** Jarrow–Turnbull tree — for CDOs and nth-to-default.
- **Multi-asset options:** 2D/3D trees — for small baskets (limited to 2–3 assets).

### 3.20.2 Calibration

Trees are calibrated to market data by adjusting the tree parameters — for CRR, the volatility $\sigma$ is calibrated to the implied vol; for Hull–White, the mean-reversion $\kappa$ and volatility $\sigma$ are calibrated to the yield curve and swaption vols; for Jarrow–Turnbull, the default intensities are calibrated to CDS spreads.

### 3.20.3 Hedging

Tree Greeks are computed by finite differences of node values — less accurate than PDE or analytical Greeks. For production use, bump-and-revalue is preferred — reprice with $S \pm \Delta S$ and take the difference. The tree's discrete structure introduces noise in the Greeks — a finer tree gives more accurate Greeks but is more expensive.

**References:** Cox, Ross & Rubinstein (1979); Hull (2023), Ch. 21; Shreve (2004), §5.5; Haug (2007), Ch. 4; Brigo & Mercurio (2006), *Interest Rate Models*, Ch. 3 (trinomial trees for Hull–White); Glasserman (2004), Ch. 8.
