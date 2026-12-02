---
title: "19.09 — Debugging Numerical Code"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/19_SOFTWARE_ENGINEERING/09_debugging_numerical.md
document_type: document
last_reviewed: 2026-11-30
---
# 19.09 — Debugging Numerical Code

## 1. The Unique Challenges of Numerical Debugging

Debugging numerical code differs fundamentally from debugging typical
application code. In application code, bugs produce wrong outputs, crashes,
or hangs — usually detectable. In numerical code, bugs produce **plausible
but wrong numbers**: a pricing formula with a sign error returns a positive
price that's 5% too high; a Monte Carlo simulation with wrong drift converges
to a wrong but reasonable-looking distribution; a covariance matrix with a
rounding error produces negative eigenvalues that silently corrupt downstream
optimization.

The debugging toolkit must therefore include:

1. **Analytical verification** — compare against closed-form solutions or
   known reference values.
2. **Statistical testing** — verify distributions, moments, and convergence.
3. **Sensitivity analysis** — perturb inputs and verify outputs change
   predictably.
4. **Invariant checking** — verify mathematical properties (no-arbitrage,
   conservation, bounds) hold.
5. **Differential testing** — compare two implementations of the same
   algorithm.

This chapter covers these techniques plus the tooling (debuggers, profilers,
logging strategies) specific to numerical code.





## 2. Common Numerical Bug Categories

### 2.1 Algorithmic errors

- **Wrong formula** — typo in Black-Scholes, missing term in Heston characteristic
  function, wrong sign in drift.
- **Wrong discretization** — Euler vs Milstein scheme for SDEs; Euler has
  $O(\sqrt{dt})$ strong convergence for SDEs with non-Lipschitz coefficients,
  Milstein has $O(dt)$; using Euler for GBM introduces bias.
- **Wrong boundary conditions** — finite difference grids with wrong boundary
  conditions produce oscillations or wrong prices.
- **Convergence tolerance too loose** — iterative solvers (Newton, bisection)
  stopping early produce approximate but wrong answers.

### 2.2 Floating-point errors

- **Catastrophic cancellation** — subtracting nearly equal numbers:
  $(1+x) - 1$ for small $x$ loses precision; use `expm1(x)` instead.
- **Accumulated rounding** — summing millions of small numbers in `float32`
  loses precision; use `float64` or Kahan summation.
- **Overflow/underflow** — `exp(1000)` overflows; `exp(-1000)` underflows to
  0. Use log-space computations for products of probabilities.
- **NaN propagation** — a single NaN in input contaminates all outputs;
  always check for NaN/Inf.

### 2.3 Index and shape errors

- **Off-by-one** — array indexing errors in time series (inclusive vs
  exclusive endpoints).
- **Axis confusion** — `axis=0` vs `axis=1` in NumPy operations; transposed
  matrices.
- **Shape mismatch** — broadcasting errors that silently produce wrong shapes.

### 2.4 Concurrency bugs

- **Race conditions** — shared state modified by multiple threads without
  synchronization.
- **Memory ordering** — missing memory barriers in lock-free code.
- **Deadlocks** — circular wait in multi-threaded systems.

## 3. Debugging Techniques

### 3.1 Analytical verification

The gold standard: compare numerical results against closed-form solutions.

```python
def test_euler_vs_analytic():
    """Verify Euler-Maruyama discretization converges to analytic GBM."""
    S0, mu, sigma, T = 100, 0.05, 0.2, 1.0
    n_steps = 252
    dt = T / n_steps
    n_paths = 100000
    
    # Simulate GBM with Euler
    Z = np.random.standard_normal((n_paths, n_steps))
    S = np.zeros((n_paths, n_steps + 1))
    S[:, 0] = S0
    for t in range(n_steps):
        S[:, t+1] = S[:, t] * (1 + mu*dt + sigma*np.sqrt(dt)*Z[:, t])
    
    # Analytic: E[S_T] = S0 * exp(mu*T)
    expected_mean = S0 * np.exp(mu * T)
    actual_mean = S[:, -1].mean()
    
    # Euler has O(sqrt(dt)) bias for GBM; check within tolerance
    assert abs(actual_mean - expected_mean) / expected_mean < 0.02
```

### 3.2 Statistical property testing

For stochastic simulations, verify statistical properties:

```python
def test_gbm_moments():
    """Verify simulated GBM has correct mean and variance."""
    S0, mu, sigma, T = 100, 0.05, 0.2, 1.0
    n_paths = 100000
    dt = T / 252
    
    # Simulate
    Z = np.random.standard_normal((n_paths, 252))
    log_returns = (mu - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*Z
    S_T = S0 * np.exp(log_returns.sum(axis=1))
    
    # Theoretical moments
    expected_mean = S0 * np.exp(mu * T)
    expected_var = S0**2 * np.exp(2*mu*T) * (np.exp(sigma**2*T) - 1)
    
    actual_mean = S_T.mean()
    actual_var = S_T.var()
    
    # Check within statistical tolerance (3 standard errors)
    se_mean = np.sqrt(expected_var / n_paths)
    se_var = np.sqrt(2 * expected_var**2 / n_paths)  # approx
    
    assert abs(actual_mean - expected_mean) < 3 * se_mean
    assert abs(actual_var - expected_var) < 3 * se_var
```

### 3.3 Sensitivity analysis

Perturb inputs and verify outputs change predictably:

```python
def test_price_sensitivity():
    """Verify option price sensitivities (Greeks) have correct signs."""
    base = dict(S=100, K=100, T=1, r=0.05, sigma=0.2)
    
    # Delta: dC/dS > 0 for calls
    price_up = black_scholes_call(**{**base, 'S': 101})
    price_down = black_scholes_call(**{**base, 'S': 99})
    assert price_up > price_down
    
    # Vega: dC/dσ > 0 for options with time value
    price_high_vol = black_scholes_call(**{**base, 'sigma': 0.3})
    price_low_vol = black_scholes_call(**{**base, 'sigma': 0.1})
    assert price_high_vol > price_low_vol
    
    # Theta: dC/dT < 0 for European calls on non-dividend assets
    price_short = black_scholes_call(**{**base, 'T': 0.5})
    price_long = black_scholes_call(**{**base, 'T': 1.5})
    # Note: longer maturity = higher price for calls (more time value)
    assert price_long > price_short
```

### 3.4 Invariant checking

Verify mathematical invariants hold:

```python
def test_no_arbitrage_invariants():
    """Verify no-arbitrage bounds hold for all inputs."""
    for S in [50, 100, 150]:
        for K in [50, 100, 150]:
            for sigma in [0.1, 0.3, 0.5]:
                for T in [0.1, 0.5, 1.0]:
                    call = black_scholes_call(S, K, T, 0.05, sigma)
                    put = black_scholes_put(S, K, T, 0.05, sigma)
                    
                    # Call >= intrinsic value
                    intrinsic_call = max(S - K*np.exp(-0.05*T), 0)
                    assert call >= intrinsic_call - 1e-10
                    
                    # Put >= intrinsic value
                    intrinsic_put = max(K*np.exp(-0.05*T) - S, 0)
                    assert put >= intrinsic_put - 1e-10
                    
                    # Call - Put = S - K*e^{-rT} (put-call parity)
                    parity = S - K*np.exp(-0.05*T)
                    assert abs((call - put) - parity) < 1e-10
```

### 3.5 Differential testing

Compare two implementations of the same algorithm:

```python
def test_pricing_consistency():
    """Verify NumPy and pure Python implementations agree."""
    test_cases = [
        (100, 100, 1, 0.05, 0.2),
        (50, 60, 0.5, 0.03, 0.3),
        (200, 150, 2, 0.07, 0.15),
    ]
    
    for S, K, T, r, sigma in test_cases:
        numpy_price = black_scholes_call_numpy(S, K, T, r, sigma)
        python_price = black_scholes_call_python(S, K, T, r, sigma)
        assert numpy_price == pytest.approx(python_price, rel=1e-12)
```

### 3.6 Debugging tools

- **`pdb`/`ipdb`** — interactive debugger for Python.
- **`pudb`** — console-based debugger with better UI.
- **`birdseye`** — visual debugger showing variable values at each line.
- **`numpy.set_printoptions`** — control array printing for debugging.
- **`np.seterr(all='raise')`** — turn floating-point warnings into exceptions.
- **`warnings.simplefilter('error')`** — turn warnings into errors for testing.

```python
# Enable strict floating-point checking during debugging
np.seterr(all='raise')  # Raise on overflow, underflow, invalid, divide by zero

# Or selectively
np.seterr(over='raise', invalid='raise', divide='raise')
```

### 3.7 Logging for numerical debugging

Log intermediate values, not just final results:

```python
def heston_price(...):
    logger.debug(f"Heston params: kappa={kappa}, theta={theta}, sigma={sigma}, rho={rho}")
    
    # ... characteristic function computation ...
    logger.debug(f"Characteristic function at u=0: phi(0)={phi(0)}")
    logger.debug(f"Integral result: {integral_result}")
    
    price = S*Pi1 - K*np.exp(-r*T)*Pi2
    logger.debug(f"Final price: {price}")
    return price
```

Use structured logging (JSON) for machine-parseable debug output. Log at
multiple levels: `DEBUG` for intermediate values, `INFO` for results,
`WARNING` for suspicious values (NaN, negative prices), `ERROR` for failures.

### 3.8 Reproducing bugs

Numerical bugs often depend on specific inputs or random seeds. To reproduce:

1. **Fix the random seed** — `np.random.seed(42)` or use a seeded RNG.
2. **Save the exact inputs** — serialize test case to file.
3. **Minimize the reproducer** — reduce to smallest input that triggers bug.
4. **Document the environment** — Python version, NumPy version, OS, CPU.

```python
# Save failing test case
np.save("failing_inputs.npy", {'S': S, 'K': K, 'T': T, 'r': r, 'sigma': sigma})

# Load and reproduce
inputs = np.load("failing_inputs.npy", allow_pickle=True).item()
price = black_scholes_call(**inputs)
```

## 4. Debugging Specific Numerical Issues

### 4.1 Convergence problems

Iterative solvers (Newton, bisection, fixed-point) may fail to converge. Debug:

```python
def debug_newton_solver(f, x0, tol=1e-10, max_iter=100):
    x = x0
    for i in range(max_iter):
        fx = f(x)
        fpx = derivative(f, x)
        if abs(fpx) < 1e-15:
            print(f"Warning: derivative near zero at x={x}, f(x)={fx}")
            break
        x_new = x - fx / fpx
        print(f"Iter {i}: x={x:.10f}, f(x)={fx:.10e}, step={x_new-x:.10e}")
        if abs(x_new - x) < tol:
            print(f"Converged at iter {i}")
            return x_new
        x = x_new
    print(f"Failed to converge after {max_iter} iterations")
    return x
```

### 4.2 NaN/Inf propagation

Trace where NaN originates:

```python
# Add NaN checks at each step
def safe_divide(a, b):
    with np.errstate(divide='ignore', invalid='ignore'):
        result = a / b
    if np.any(np.isnan(result)):
        print(f"NaN in division: a={a}, b={b}")
        print(f"a shape: {a.shape}, b shape: {b.shape}")
    return result
```

### 4.3 Performance debugging

For slow numerical code:

```python
import cProfile
import pstats

# Profile the function
cProfile.run('price_all_options()', 'profile_stats')
p = pstats.Stats('profile_stats')
p.sort_stats('cumulative').print_stats(20)
```

Look for: unexpected Python loops, repeated array copies, inefficient
pandas operations, memory allocations in loops.

### 4.4 GPU debugging

CUDA debugging is harder:

- **`compute-sanitizer`** — detects memory errors, race conditions.
- **`cuda-gdb`** — GDB for CUDA kernels.
- **`printf` in kernels** — debug output (slow, use sparingly).
- **Sync points** — `cudaDeviceSynchronize()` to catch async errors.

```python
# CuPy debugging
cp.cuda.Device().synchronize()  # Force sync to catch errors
print(cp.cuda.runtime.getLastError())  # Check for CUDA errors
```

## 5. Preventing Numerical Bugs

### 5.1 Defensive programming

- **Validate inputs** — check for NaN, Inf, negative values where
  inappropriate.
- **Assert invariants** — use `assert` for internal consistency checks
  (disabled in production with `-O`).
- **Fail fast** — raise exceptions immediately on invalid input rather
  than propagating errors.

```python
def black_scholes_call(S, K, T, r, sigma):
    """Price European call. Raises ValueError on invalid inputs."""
    if S <= 0 or K <= 0:
        raise ValueError(f"Spot and strike must be positive: S={S}, K={K}")
    if T <= 0:
        raise ValueError(f"Time to expiry must be positive: T={T}")
    if sigma <= 0:
        raise ValueError(f"Volatility must be positive: sigma={sigma}")
    if not np.isfinite(S + K + T + r + sigma):
        raise ValueError("Inputs contain NaN or Inf")
    ...
```

### 5.2 Test-driven development for numerical code

Write tests first, implement to pass:

1. Write test with known analytical solution.
2. Implement function.
3. Verify test passes.
4. Add edge case tests.
5. Refactor.

### 5.3 Code review for numerical correctness

Have a second person verify the math:

- Does the formula match the reference?
- Are units consistent?
- Are edge cases handled?
- Are numerical approximations justified?

### 5.4 Documentation of approximations

When using approximations (e.g., Taylor expansion, asymptotic formula),
document the error bounds:

```python
def heston_price_approx(S, K, T, r, kappa, theta, sigma, rho, v0):
    """Heston price using small-time asymptotic expansion.

    Approximation valid for T < 0.1 years.
    Error bound: O(T²) relative to exact price.
    For T >= 0.1, use full Fourier inversion.
    """
    if T >= 0.1:
        return heston_price_full(S, K, T, r, kappa, theta, sigma, rho, v0)
    # ... asymptotic approximation ...
```

## 6. Anti-Patterns in Numerical Debugging

1. **"It looks right"** — visual inspection of plots is not verification.
   Use quantitative tests.
2. **Testing only happy path** — bugs live in edge cases.
3. **Ignoring warnings** — `RuntimeWarning: invalid value encountered`
   means something is wrong.
4. **Float equality** — `==` on floats is always wrong.
5. **No reproducible test cases** — "it worked on my machine" is not
   debugging.
6. **Optimizing before correctness** — a fast wrong answer is worse than
   a slow right answer.

## 7. Key References

- Higham, N. J., *Accuracy and Stability of Numerical Algorithms* —
  numerical error analysis.
- *The Art of Debugging* (Zeller) — general debugging techniques.
- NumPy documentation on floating-point error (`numpy.org/doc/stable/user/numpy-for-matlab-users.html`).
- CUDA debugging guide (NVIDIA).
- `pytest` documentation on floating-point comparison (`pytest.approx`).
- Hypothesis documentation for property-based testing.
