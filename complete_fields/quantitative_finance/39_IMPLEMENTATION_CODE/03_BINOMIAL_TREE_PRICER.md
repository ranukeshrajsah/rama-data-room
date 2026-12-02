---
title: Binomial Tree Option Pricer
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/03_BINOMIAL_TREE_PRICER.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** intermediate · **Prerequisites:** `numpy`, `scipy.stats`"
---
# Binomial Tree Option Pricer

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** intermediate · **Prerequisites:** `numpy`, `scipy.stats`

The Cox–Ross–Rubinstein (CRR) binomial tree prices European and American options by backward induction. Unlike Black–Scholes it handles early exercise natively, making it the canonical teaching/pricing tool for American puts, Bermudan swaptions, and convertible bonds. This note implements a vectorized CRR tree, an American exercise engine, and a convergence study.

## 1. Tree construction

Over each step $\Delta t = T/N$ the underlying moves up by factor $u$ or down by $d$:

$$u = e^{\sigma\sqrt{\Delta t}}, \qquad d = 1/u, \qquad p = \frac{e^{r\Delta t} - d}{u - d},$$

with risk-neutral probability $p$ (require $d < e^{r\Delta t} < u$). At node $(n,j)$ — step $n$, $j$ up-moves — the spot is $S_{n,j} = S_0 u^j d^{n-j}$.


## 2. Vectorized implementation

```python
import numpy as np
from scipy.stats import norm

def crr_price(S0, K, T, r, sigma, N=1000, option_type="call",
              american=False, dividend=0.0):
    """CRR binomial price. N steps. dividend = continuous yield q."""
    dt = T / N
    u = np.exp(sigma*np.sqrt(dt))
    d = 1.0/u
    disc = np.exp(-(r - dividend)*dt)          # discount with carry r-q
    growth = np.exp((r - dividend)*dt)
    p = (growth - d) / (u - d)
    if not (0.0 < p < 1.0):
        raise ValueError(f"p={p:.4f} outside (0,1); check r-q vs sigma bounds")

    # Terminal payoffs at step N: j = 0..N up-moves.
    j = np.arange(N + 1)
    S_T = S0 * u**j * d**(N - j)
    if option_type == "call":
        V = np.maximum(S_T - K, 0.0)
    else:
        V = np.maximum(K - S_T, 0.0)

    # Backward induction, vectorized over nodes at each step.
    for n in range(N - 1, -1, -1):
        # At step n there are n+1 nodes; V currently holds n+2 values.
        V = disc * (p * V[1:] + (1 - p) * V[:-1])
        if american:
            jn = np.arange(n + 1)
            S_n = S0 * u**jn * d**(n - jn)
            intrinsic = np.maximum(S_n - K, 0.0) if option_type == "call" \
                        else np.maximum(K - S_n, 0.0)
            V = np.maximum(V, intrinsic)          # early-exercise check
    return float(V[0])
```

**Commentary.** The backward sweep keeps only the current layer: $O(N)$ memory, $O(N^2)$ time. For $N=1000$ this is ~0.5M operations — fast in NumPy. The `american=True` branch compares continuation value against intrinsic at every node, which is the entire point of the tree method: American options have no closed form.

## 3. Validation against Black–Scholes

```python
from scipy.stats import norm

def bs_call(S, K, T, r, sigma):
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    return S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)

S0, K, T, r, sig = 100.0, 100.0, 1.0, 0.05, 0.25
bs = bs_call(S0, K, T, r, sig)
for N in (100, 500, 1000, 2000):
    tree = crr_price(S0, K, T, r, sig, N=N, option_type="call")
    print(f"N={N:5d}  tree={tree:.5f}  BS={bs:.5f}  err={tree-bs:+.5f}")
```

Typical output shows oscillating convergence — the CRR tree error is $O(1/N)$ with a sawtooth pattern, which is why production pricers smooth by averaging prices at $N$ and $N{+}1$ (the "jitter" or Richardson trick):

```python
def smoothed_crr(S0, K, T, r, sigma, N, **kw):
    p1 = crr_price(S0, K, T, r, sigma, N=N, **kw)
    p2 = crr_price(S0, K, T, r, sigma, N=N+1, **kw)
    return 0.5*(p1 + p2)   # kills the leading oscillatory term
```

## 4. American put: where the tree earns its keep

```python
# American put on same params — BS undervalues because it forbids early exercise.
put_euro = crr_price(S0, K, T, r, sig, N=2000, option_type="put", american=False)
put_amer = crr_price(S0, K, T, r, sig, N=2000, option_type="put", american=True)
print(f"European put={put_euro:.4f}  American put={put_amer:.4f}  "
      f"early-exercise premium={put_amer-put_euro:.4f}")
```

For an at-the-money 1Y put with $r=5\%$, the early-exercise premium is small but positive; it grows sharply as $r$ rises (the cost of carry on the strike) and for deep ITM puts. This is the canonical demonstration that American ≠ European.

## 5. Extensions and pitfalls

- **Dividends:** handled via continuous yield $q$ in the code above; discrete dividends require subtracting PV(dividends) from $S_0$ and adjusting strike timing.
- **Non-constant rates/vol:** replace scalar $r,\sigma$ with step functions $r_n,\sigma_n$ per layer — trivial extension since the tree is rebuilt layer-by-layer anyway.
- **Cox–Ross–Rubinstein vs. Jarrow–Rudd vs. Tian:** CRR matches the first two moments with $u=1/d$; JR uses symmetric $u = e^{(r-q)\Delta t}e^{\sigma\sqrt{\Delta t}}$ for lower oscillation. All converge to BS as $N\to\infty$.
- **Trinomial trees** (Boyle) add a middle node and converge faster ($O(1/N^2)$) for smooth payoffs but complicate American exercise.
- **Never price barrier/digital options on a plain CRR tree** — use the barrier-aware adjustments of Reiner–Rubinstein or a PDE solver; naive trees mis-handle barrier crossing between nodes.

## 6. References

- Cox, J. C., Ross, S. A. & Rubinstein, M. (1979). *Option Pricing: A Simplified Approach.* JFE 7(3).
- Hull, J. C. (2022). *Options, Futures, and Other Derivatives*, 11th ed., Ch. 21.
- Haug, E. G. (2007). *The Complete Guide to Option Pricing Formulas*, 2nd ed., Ch. 4.
