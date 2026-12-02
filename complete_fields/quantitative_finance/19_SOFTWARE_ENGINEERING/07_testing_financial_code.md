---
title: "19.07 — Testing Strategies for Financial Software"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/19_SOFTWARE_ENGINEERING/07_testing_financial_code.md
document_type: document
last_reviewed: 2026-11-30
---
# 19.07 — Testing Strategies for Financial Software

## 1. Why Financial Code Demands Unusual Testing Rigor

Financial software has three properties that make testing harder than typical
application code:

1. **Correctness is money.** A bug in a pricing model or risk check can lose
   millions; a bug in a backtest can invalidate months of research. The cost
   of a production bug is not a crash — it's silent wrong answers.
2. **Numerical complexity.** Floating-point arithmetic, stochastic processes,
   optimization convergence, and edge cases (zero volatility, negative rates,
   extreme quantiles) create a vast input space that unit tests can't fully
   cover.
3. **Regulatory auditability.** Regulators (SEC, FCA, MAS, MiFID II) require
   demonstrable model validation, change control, and reproducibility.
   Testing is not optional — it's a compliance requirement.

This chapter covers the testing pyramid adapted for quant code, from unit
tests of pure functions to integration tests of full trading pipelines, plus
the specialized techniques (property-based testing, golden-file regression,
Monte Carlo verification) that financial code demands.

## 2. The Testing Pyramid for Quant

```
        ┌─────────────────┐
        │  E2E / System   │  Few, slow, comprehensive
        │  (live-ish)     │
        ├─────────────────┤
        │  Integration    │  Moderate, medium speed
        │  (components)   │
        ├─────────────────┤
        │  Unit           │  Many, fast, isolated
        │  (functions)    │
        └─────────────────┘
```

### 2.1 Unit tests

Test individual functions in isolation with mocked dependencies. For pure
numerical functions (Black-Scholes, yield curve bootstrapping, VaR
calculation), unit tests are exact: given inputs, assert outputs within
tolerance.

```python
def test_black_scholes_call():
    price = bs_call(S=100, K=100, T=1, r=0.05, sigma=0.2)
    # Known value from closed-form or reference implementation
    assert price == pytest.approx(10.4506, abs=1e-4)
```

For stochastic functions, test statistical properties: mean of simulated
GBM terminal prices ≈ theoretical forward; variance of returns ≈ σ²T.

### 2.2 Integration tests

Test component interactions: strategy + broker + risk engine wired together
with fake external systems. The strategy generates signals, the broker
simulates fills, the risk engine checks limits. These tests catch interface
mismatches that unit tests miss.

### 2.3 System / E2E tests

Full pipeline tests: replay historical market data through the entire system,
compare outputs to golden files. Slow but comprehensive. Run nightly, not on
every commit.

## 3. Testing Numerical Code

### 3.1 Tolerance-based assertions

Never use `==` for floats. Use `pytest.approx` or `np.testing.assert_allclose`
with explicit tolerances:

```python
np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=1e-12)
```

Choose tolerances based on the algorithm's expected error: closed-form
solutions → 1e-12; iterative solvers → 1e-6 to 1e-8; Monte Carlo → statistical
tolerances (see §3.4).

### 3.2 Property-based testing

Instead of example-based tests, specify properties that must hold for all
inputs:

```python
from hypothesis import given, strategies as st

@given(st.floats(min_value=0.01, max_value=10),
       st.floats(min_value=0.01, max_value=10))
@given(S=st.floats(min_value=1, max_value=1000),
       K=st.floats(min_value=1, max_value=1000),
       T=st.floats(min_value=0.001, max_value=5),
       sigma=st.floats(min_value=0.001, max_value=5))
def test_call_put_parity(S, K, T, r, sigma):
    call = bs_call(S, K, T, r, sigma)
    put = bs_put(S, K, T, r, sigma)
    # C - P = S - K*e^{-rT}
    assert call - put == pytest.approx(S - K*np.exp(-r*T), rel=1e-10)
```

Hypothesis generates edge cases automatically (zero, negative, extreme
values) and shrinks failing inputs to minimal reproductions. Invaluable for
financial code where edge cases are where bugs hide.

### 3.3 Invariant testing

Test properties that must hold regardless of inputs:

- **No-arbitrage:** call prices ≥ max(S - Ke^{-rT}, 0); put prices ≥
  max(Ke^{-rT} - S, 0); calendar spreads non-negative for European options.
- **Monotonicity:** option price increases with volatility, decreases with
  time to expiry (for European calls on non-dividend assets).
- **Conservation:** portfolio delta after hedge ≈ 0; cash + positions = equity.
- **Boundedness:** probabilities ∈ [0,1]; correlations ∈ [-1,1]; variances ≥ 0.

```python
def test_no_arbitrage_bounds():
    for S in [50, 100, 150]:
        for K in [50, 100, 150]:
            for sigma in [0.1, 0.3, 0.5]:
                call = bs_call(S, K, 1, 0.05, sigma)
                intrinsic = max(S - K*np.exp(-0.05), 0)
                assert call >= intrinsic - 1e-10
```

### 3.4 Monte Carlo verification

For simulation-based pricers, verify against analytical solutions:

```python
def test_mc_european_call():
    S, K, T, r, sigma = 100, 100, 1, 0.05, 0.2
    mc_price = monte_carlo_price(S, K, T, r, sigma, n_paths=100000)
    analytic = bs_call(S, K, T, r, sigma)
    # MC standard error ~ sigma_payoff / sqrt(n_paths)
    # For ATM call, sigma_payoff ~ 20, SE ~ 0.063
    assert mc_price == pytest.approx(analytic, abs=0.2)  # ~3 SE
```

Use statistical tolerances: the assertion should pass with high probability
but catch real bugs (wrong drift, wrong payoff, wrong discounting).

### 3.5 Regression tests (golden files)

For complex pipelines (full backtest, calibration, report generation), store
expected outputs as golden files and compare:

```python
def test_backtest_regression():
    result = run_backtest(fixture_data)
    expected = load_golden("backtest_expected.json")
    assert result.total_return == pytest.approx(expected["total_return"], rel=1e-6)
    assert result.max_drawdown == pytest.approx(expected["max_drawdown"], rel=1e-4)
    # Compare trade list exactly
    assert [t.symbol for t in result.trades] == expected["trade_symbols"]
```

Golden files catch unintended changes from refactoring. Regenerate deliberately
when behavior changes are intended, with code review of the diff.

## 4. Testing Trading Systems

### 4.1 Deterministic replay

The most powerful testing technique for trading systems: record market data
and system events, replay deterministically, verify identical outputs.

```python
class ReplayMarketData:
    def __init__(self, recording_file):
        self.events = load_events(recording_file)
    def replay(self, start_ts, end_ts):
        for event in self.events:
            if start_ts <= event.ts <= end_ts:
                yield event
```

Combined with a fixed RNG seed and deterministic clock, this enables
bit-for-bit reproducibility testing. Any divergence indicates a bug.

### 4.2 Fault injection

Test system behavior under failure:

- **Network partition:** drop 10% of market data messages; verify gap
  detection and recovery.
- **Broker rejection:** simulate order rejects; verify risk engine handles
  gracefully.
- **Clock skew:** advance clock by 100ms mid-session; verify timestamp
  handling.
- **Resource exhaustion:** fill disk, exhaust memory; verify graceful
  degradation.

Tools: `toxiproxy` for network faults, `chaos monkey` for process kills,
custom fault-injection wrappers for deterministic testing.

### 4.3 Load and stress testing

Verify the system handles peak load: 10× normal message rate, 1000 concurrent
connections, 1M orders/sec. Use tools like `wrk`, ` vegeta`, or custom
load generators. Measure latency percentiles (p50, p99, p999), not just
averages — tail latency is what matters in trading.

### 4.4 Regulatory compliance tests

For systems subject to regulation:

- **MiFID II RTS 6:** algorithmic trading testing requirements — kill
  functionality, risk controls, testing of order-to-trade ratios.
- **SEC Rule 15c3-5:** market access rule — pre-trade risk checks.
- **MAR (Market Abuse Regulation):** surveillance for market manipulation.

Automate compliance checks as tests: "verify that all orders pass through
risk engine before reaching broker" is a testable invariant.

## 5. Testing Machine Learning Models in Finance

### 5.1 Data leakage detection

The most common ML bug in finance: using future information. Tests:

- **Walk-forward validation:** train on [0, t], test on [t, t+k]; never
  train on test data.
- **Feature timestamp audit:** verify all features have timestamps ≤
  prediction timestamp.
- **Purge/embargo:** remove overlapping samples in time-series CV.

### 5.2 Model invariance tests

Verify the model behaves sensibly:

- **Monotonicity:** if feature X increases, prediction should move in the
  expected direction (for monotonic relationships).
- **Perturbation stability:** small input changes → small output changes
  (no cliffs).
- **Fairness/bias:** check for unintended discrimination (less relevant
  in finance but required for credit models under ECOA/FCRA).

### 5.3 Backtest overfitting detection

Multiple testing inflates false discovery rates. Tests:

- **Deflated Sharpe Ratio:** adjust Sharpe for number of trials.
- **Cross-validation:** evaluate on held-out periods.
- **Permutation tests:** shuffle returns, verify strategy doesn't beat
  random.

## 6. Testing Infrastructure

### 6.1 Test organization

```
tests/
├── unit/           # fast, isolated, mocked
├── integration/    # components wired together
├── system/         # full pipeline, replay data
├── fixtures/       # test data, golden files
└── conftest.py     # shared fixtures, markers
```

Use pytest markers to control execution:

```python
@pytest.mark.slow
def test_full_backtest(): ...

@pytest.mark.requires_gpu
def test_cuda_pricer(): ...
```

### 6.2 Continuous integration

Every commit runs:
- Unit tests (< 1 min)
- Integration tests (< 5 min)
- Linting (ruff, mypy, pylint)
- Type checking (mypy strict for critical modules)
- Security scanning (bandit, safety)

Nightly:
- System tests with replay data
- Property-based tests with more examples
- Load tests
- Full regression suite

### 6.3 Coverage and mutation testing

- **Coverage:** `pytest-cov` for line coverage; aim for >80% on critical
  modules, but coverage is necessary not sufficient — a test that asserts
  `True` covers lines without testing behavior.
- **Mutation testing:** `mutmut` or `cosmic-ray` introduce small changes
  (flip operators, change constants) and verify tests catch them. A test
  suite that survives 90% of mutations is weak.

## 7. Worked Example: Testing a Yield Curve Bootstrapper

```python
def test_bootstrap_reprices_inputs():
    """Bootstrapped curve must reprice input instruments."""
    instruments = load_fixture("swaps.json")
    curve = bootstrap_curve(instruments)
    for inst in instruments:
        pv = curve.pv(inst)
        assert pv == pytest.approx(0, abs=1e-8)  # par instruments have PV=0

def test_bootstrap_monotonicity():
    """Discount factors must be monotonically decreasing."""
    curve = bootstrap_curve(load_fixture("swaps.json"))
    dfs = [curve.df(t) for t in np.linspace(0.1, 30, 100)]
    assert all(dfs[i] > dfs[i+1] for i in range(len(dfs)-1))

def test_bootstrap_negative_rates():
    """Handle negative rates (post-2020 reality)."""
    instruments = [Swap(rate=-0.005, tenor=2), Swap(rate=-0.002, tenor=5)]
    curve = bootstrap_curve(instruments)
    assert curve.df(2) > 0  # still positive discount factor
```

## 8. Anti-Patterns in Financial Testing

1. **Testing implementation, not behavior** — asserting internal state
   rather than outputs.
2. **Brittle tests** — tests that break on refactoring but not on bugs.
   Test contracts, not internals.
3. **No edge case tests** — happy path only; bugs live in edge cases.
4. **Flaky tests** — tests that pass/fail randomly due to timing, ordering,
   or shared state. Fix or quarantine.
5. **No regression tests for bugs** — every production bug should generate
   a test that would have caught it.
6. **Over-mocking** — mocking so much that tests don't test real behavior.
   Use integration tests for real interactions.

## 9. Key References

- *Growing Object-Oriented Software, Guided by Tests* (Freeman & Pryce).
- *xUnit Test Patterns* (Meszaros) — test smells and patterns.
- Hypothesis documentation (`hypothesis.readthedocs.io`).
- *Software Testing: A Craftsman's Approach* (Grazi & Carver).
- SEC Rule 15c3-5; MiFID II RTS 6; FCA SYSC 6.1.2 (algorithmic trading).
- *Advances in Financial Machine Learning* (López de Prado) — backtest
  overfitting, cross-validation for finance.
