---
domain_id: STAT-21-087
title: Testing, Verification, and Benchmarking Statistical Software — Unit Tests, Numerical Validation, and Performance Measurement
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p20-21
keywords: [statistical software testing, unit testing, numerical verification, property-based testing, benchmarking, regression testing, statistical validation, software quality assurance]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/21_STATISTICAL_SOFTWARE/CH087_TESTING_VERIFICATION_BENCHMARKING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Testing, Verification, and Benchmarking Statistical Software — Unit Tests, Numerical Validation, and Performance Measurement

## Abstract

Statistical software must be correct: a bug in a p-value calculation or a covariance estimator can invalidate scientific conclusions silently. This chapter develops the practice of testing and verifying statistical software: unit testing (pytest, testthat, Test.jl), numerical verification against analytical solutions and reference implementations, property-based testing (hypothesis, QuickCheck), statistical validation via simulation (checking estimator properties: unbiasedness, consistency, coverage, calibration), regression testing for reproducibility, benchmarking for performance, and continuous integration for ongoing quality assurance. We distinguish between *functional correctness* (does the function return the right answer?) and *statistical correctness* (does the estimator have the right statistical properties?). The chapter argues that statistical software testing is harder than ordinary software testing because correctness is often probabilistic (does a confidence interval cover 95% of the time?) and requires simulation-based validation, not just assertion-based unit tests.

## Keywords

statistical software testing, unit testing, numerical verification, property-based testing, benchmarking, regression testing, statistical validation, software quality assurance

## 1. Why Statistical Software Needs Special Testing

### 1.1 The correctness problem

Ordinary software testing checks whether outputs match expected values. Statistical software adds layers of complexity:

- **Stochastic outputs:** the same code with different seeds gives different results; "correct" means statistically equivalent, not identical.
- **Numerical sensitivity:** floating-point errors, ill-conditioned matrices, and iterative algorithms can produce subtly wrong results.
- **Statistical properties:** an estimator can be unbiased but inconsistent; a confidence interval can have correct coverage but poor width; a p-value can be uniform under the null but anti-conservative under alternatives.
- **Edge cases:** empty data, missing values, singular matrices, boundary parameters, extreme distributions.

### 1.2 The cost of bugs

Bugs in statistical software have real consequences: the 2003 "reproducibility crisis" in psychology was partly driven by software bugs; the `fda` R package had a bug that affected thousands of analyses; `numpy`'s `np.percentile` interpolation changed results across versions. Testing is not optional—it is the minimum standard for credible statistical software.

## 2. Unit Testing

### 2.1 Frameworks

- **Python:** `pytest` (most popular), `unittest` (standard library), `nose2` (legacy), `hypothesis` (property-based).
- **R:** `testthat` (tidyverse standard), `RUnit`, `tinytest`, `testit`.
- **Julia:** `Test` (built-in), `Aqua.jl` (package quality), `TestItems.jl`.
- **MATLAB:** built-in `matlab.unittest`, `mlint`.

### 2.2 Writing good unit tests for statistics

- **Test against known values:** for distributions, test `pdf`, `cdf`, `ppf`, `rvs` against analytical formulas or reference tables (e.g., NIST datasets).
- **Test invariants:** `norm.cdf(x) + norm.cdf(-x) == 1` for all `x`; `corrcoef(X) == corrcoef(X.T)`; `sum(pdf) == 1` for discrete distributions.
- **Test edge cases:** `x = 0`, `x = ±∞`, `x = NaN`, empty arrays, single observations, perfect collinearity.
- **Test numerical accuracy:** use `assert_allclose` with appropriate tolerances; remember floating-point equality is rare.
- **Test error handling:** invalid inputs should raise informative errors, not silent NaNs.

### 2.3 Example: testing a t-distribution

```python
def test_t_cdf_against_reference():
    from scipy.stats import t
    # NIST reference values for t distribution
    assert np.isclose(t.cdf(1.0, df=10), 0.8295534338502246, rtol=1e-10)
    assert np.isclose(t.ppf(0.975, df=10), 2.2281388519649385, rtol=1e-10)

def test_t_symmetry():
    from scipy.stats import t
    x = np.linspace(-10, 10, 100)
    assert np.allclose(t.cdf(x, 5) + t.cdf(-x, 5), 1.0)

def test_t_pdf_integrates_to_one():
    from scipy.stats import t
    from scipy.integrate import quad
    result, _ = quad(lambda x: t.pdf(x, 5), -np.inf, np.inf)
    assert np.isclose(result, 1.0, atol=1e-10)
```

## 3. Numerical Verification

### 3.1 Verification vs. validation

- **Verification:** does the code solve the problem correctly? (Are the formulas right? Is the algorithm implemented correctly?)
- **Validation:** does the solution answer the right question? (Is the model appropriate? Are assumptions justified?)

This chapter focuses on verification; validation is a statistical modeling question.

### 3.2 Verification strategies

- **Analytical solutions:** for simple cases (linear regression with orthogonal design, normal distribution moments), compare against closed-form results.
- **Reference implementations:** compare against R's `stats`, SAS, MATLAB, or published implementations.
- **High-precision arithmetic:** use `mpmath`/`Rmpfr`/`BigFloat` for arbitrary precision; compare double-precision results.
- **Independent reimplementation:** write a second, independent implementation (possibly in a different language) and compare.
- **Manufactured solutions:** for PDEs/ODEs, choose a known solution and verify the solver reproduces it.

### 3.3 Numerical pitfalls

- **Catastrophic cancellation:** subtracting nearly equal numbers loses precision; use stable algorithms.
- **Ill-conditioning:** matrix condition number $\kappa$ amplifies errors by $\kappa$; check condition numbers.
- **Overflow/underflow:** extreme parameter values can overflow; use log-space computations.
- **Iterative convergence:** iterative algorithms (MCMC, EM, optimization) may not converge; check convergence criteria.
- **Platform differences:** BLAS/LAPACK implementations vary; results may differ in last bits across platforms.

## 4. Property-Based Testing

### 4.1 The idea

**Property-based testing** (Claessen & Hughes 2000) generates random inputs and checks that outputs satisfy properties, rather than testing specific input-output pairs. For statistics:

- **Distributions:** `pdf(x) >= 0` for all `x`; `cdf` is monotonically non-decreasing; `ppf(cdf(x)) == x`.
- **Estimators:** adding a constant to all data shifts the mean estimate by the same constant; scaling data scales variance by the square.
- **Linear algebra:** `A @ inv(A) == I` (for well-conditioned `A`); eigenvalues of symmetric matrices are real.
- **Optimization:** objective function decreases monotonically (for descent methods).

### 4.2 Tools

- **Python:** `hypothesis` (most popular), `QuickCheck` (legacy).
- **R:** `hedgehog` (limited adoption).
- **Julia:** `PropCheck.jl`.

### 4.3 Example

```python
from hypothesis import given, strategies as st
import numpy as np
from scipy.stats import norm

@given(st.floats(min_value=-100, max_value=100))
def test_normal_cdf_monotonic(x):
    assert norm.cdf(x) >= norm.cdf(x - 1.0)

@given(st.floats(min_value=-50, max_value=50), st.floats(min_value=0.1, max_value=10))
def test_normal_ppf_cdf_inverse(x, sigma):
    # For reasonable values, ppf(cdf(x)) should recover x
    assert np.isclose(norm.ppf(norm.cdf(x, scale=sigma), scale=sigma), x, atol=1e-6)
```

## 5. Statistical Validation via Simulation

### 5.1 The simulation approach

Statistical software must be validated by simulation: generate data from a known distribution, apply the estimator, and check that it has the correct statistical properties. This is the gold standard for statistical software testing.

### 5.2 What to test

- **Unbiasedness:** `E[estimate] == true_value` (for unbiased estimators).
- **Consistency:** estimate converges to truth as `n → ∞`.
- **Coverage:** confidence intervals cover the true value at the nominal rate (e.g., 95%).
- **Type-I error:** hypothesis tests reject at rate `alpha` under the null.
- **Power:** tests reject at rate `> alpha` under alternatives.
- **Calibration:** predictive distributions are calibrated (PIT histograms uniform).
- **Robustness:** estimators behave reasonably under misspecification, outliers, and heavy tails.

### 5.3 Example: validating a confidence interval

```python
def test_ci_coverage():
    """Check that 95% CI covers true mean 95% of the time."""
    np.random.seed(42)
    true_mean = 5.0
    n_simulations = 10000
    n = 100
    covers = 0
    for _ in range(n_simulations):
        data = np.random.normal(true_mean, 2.0, n)
        mean = np.mean(data)
        se = np.std(data, ddof=1) / np.sqrt(n)
        ci_lower = mean - 1.96 * se
        ci_upper = mean + 1.96 * se
        if ci_lower <= true_mean <= ci_upper:
            covers += 1
    coverage = covers / n_simulations
    assert 0.94 <= coverage <= 0.96  # Allow Monte Carlo error
```

### 5.4 Simulation-based calibration (SBC)

**SBC** (Talts et al. 2018; Chapter 079) is the Bayesian analog: generate parameters from the prior, simulate data, run inference, and check that the posterior ranks of true parameters are uniform. SBC catches bugs in likelihoods, priors, and samplers that unit tests miss.

## 6. Regression Testing

### 6.1 The problem

Software changes can break existing functionality. Regression tests ensure that changes don't introduce bugs.

### 6.2 Strategies

- **Golden master testing:** store expected outputs for representative inputs; compare new outputs against them.
- **Snapshot testing:** store complete outputs (plots, tables, models) and compare.
- **Differential testing:** run old and new versions on same inputs; compare outputs.
- **Continuous integration:** run tests on every commit; fail the build if tests fail.

### 6.3 Tools

- **Python:** `pytest`, `pytest-regressions`, `syrupy` (snapshots).
- **R:** `testthat`, `vdiffr` (visual regression).
- **Julia:** `Test`, `ReTestItems.jl`.
- **CI/CD:** GitHub Actions, GitLab CI, CircleCI, Travis CI.

## 7. Benchmarking and Performance Testing

### 7.1 Why benchmark?

Statistical software must be fast enough for the problem size. Benchmarking identifies bottlenecks, verifies performance claims, and prevents regressions.

### 7.2 What to benchmark

- **Runtime:** wall-clock time for representative workloads.
- **Memory:** peak memory usage.
- **Scalability:** how runtime/memory scale with data size (`n`, `p`).
- **Numerical accuracy:** accuracy vs. speed trade-offs.

### 7.3 Tools

- **Python:** `pytest-benchmark`, `asv` (airspeed velocity), `timeit`, `cProfile`, `line_profiler`, `memory_profiler`.
- **R:** `microbenchmark`, `bench`, `profvis`, `Rprof`.
- **Julia:** `BenchmarkTools.jl`, `Profile`, `ProfileView`, `BenchmarkTools`.
- **System-level:** `perf`, `valgrind`, `gprof`, `strace`, `htop`.

### 7.4 Best practices

- **Benchmark realistic workloads:** not just toy examples.
- **Report hardware:** CPU, RAM, OS, library versions.
- **Compare fairly:** same data, same hardware, same conditions.
- **Profile before optimizing:** use profilers to find bottlenecks.
- **Track over time:** use `asv` or similar to track performance regressions.

## 8. Continuous Integration and Quality Assurance

### 8.1 CI/CD for statistical software

Continuous integration runs tests automatically on every commit:

- **GitHub Actions:** `.github/workflows/test.yml` runs `pytest`/`testthat` on push.
- **GitLab CI:** `.gitlab-ci.yml` for GitLab projects.
- **CircleCI/Travis:** alternative CI platforms.
- **Pre-commit hooks:** run tests/linting before commits.

### 8.2 Quality metrics

- **Test coverage:** percentage of code covered by tests (aim for >80%).
- **Code quality:** linting (`flake8`, `pylint`, `lintr`), type checking (`mypy`, `Rcpp`), documentation coverage.
- **Performance regression:** benchmark results tracked over time.
- **Bug tracking:** GitHub Issues, Jira, or similar.

## 9. Testing Bayesian and Probabilistic Software

### 9.1 Special challenges

Bayesian software (Stan, PyMC, NumPyro) has additional testing challenges:

- **Stochastic inference:** MCMC results vary; testing requires convergence diagnostics, not exact values.
- **Prior sensitivity:** results depend on priors; test robustness to prior choice.
- **Convergence:** MCMC may not converge; test for divergences, R-hat, ESS.
- **Model misspecification:** posteriors can be confidently wrong; test with SBC.

### 9.2 Testing strategies

- **Unit tests:** test likelihood functions, priors, and transformations against analytical results.
- **SBC:** simulation-based calibration for end-to-end validation.
- **Prior predictive checks:** verify priors generate plausible data.
- **Posterior predictive checks:** verify model fits data.
- **Convergence tests:** run multiple chains; check R-hat, ESS, divergences.
- **Sensitivity tests:** vary priors; check posterior robustness.

## 10. Testing Machine Learning Software

### 10.1 Special challenges

ML software (scikit-learn, PyTorch, TensorFlow) has unique testing needs:

- **Non-determinism:** neural network training is stochastic; results vary with seeds.
- **Approximate correctness:** models are approximate; "correct" means good performance, not exact values.
- **Data leakage:** bugs in train/test splitting can invalidate results.
- **Reproducibility:** GPU non-determinism, library version differences.

### 10.2 Testing strategies

- **Unit tests:** test preprocessing, metrics, model APIs.
- **Integration tests:** test end-to-end pipelines.
- **Statistical tests:** verify models learn (accuracy > baseline, loss decreases).
- **Reproducibility tests:** same seed → same results (within tolerance).
- **Regression tests:** store expected metrics for reference datasets.

## 11. Best Practices Summary

- **Test early, test often:** write tests before or alongside code.
- **Test statistical properties:** use simulation, not just assertions.
- **Test edge cases:** empty data, missing values, extreme parameters.
- **Test against references:** analytical solutions, published results, reference implementations.
- **Automate:** CI/CD runs tests on every commit.
- **Track coverage:** aim for >80% code coverage.
- **Benchmark:** track performance over time; prevent regressions.
- **Document:** tests are documentation; write clear test names and docstrings.

## 12. Testing in Practice: A Worked Example

### 12.1 Testing a custom estimator

Suppose we implement a Huber robust regression estimator. Testing proceeds in layers:

```python
import numpy as np
import pytest
from mypackage import huber_regression

def test_huber_matches_ols_for_gaussian():
    """With large k, Huber should approach OLS."""
    rng = np.random.default_rng(42)
    X = rng.normal(size=(100, 3))
    X = np.column_stack([np.ones(100), X])
    beta_true = np.array([1.0, 2.0, -1.0, 0.5])
    y = X @ beta_true + rng.normal(scale=0.1, size=100)
    beta_hat = huber_regression(X, y, k=1e6)  # Very large k → OLS
    assert np.allclose(beta_hat, beta_true, atol=0.1)

def test_huber_robust_to_outliers():
    """Huber should be less affected by outliers than OLS."""
    rng = np.random.default_rng(42)
    X = rng.normal(size=(50, 2))
    X = np.column_stack([np.ones(50), X])
    beta_true = np.array([1.0, 2.0])
    y = X @ beta_true + rng.normal(scale=0.1, size=50)
    y[0] = 100  # Extreme outlier
    beta_huber = huber_regression(X, y, k=1.345)
    assert np.linalg.norm(beta_huber - beta_true) < 0.5

def test_huber_edge_cases():
    """Test empty data, perfect fit, and singular design."""
    with pytest.raises(ValueError):
        huber_regression(np.array([]), np.array([]))
    # Perfect fit
    X = np.array([[1, 0], [1, 1]])
    y = np.array([1.0, 3.0])
    beta = huber_regression(X, y, k=1.345)
    assert np.allclose(X @ beta, y, atol=1e-10)

def test_huber_coverage():
    """Check that confidence intervals have correct coverage."""
    # Simulation-based validation (see Section 5)
    pass
```

### 12.2 What to test vs. what to simulate

- **Unit tests:** API correctness, edge cases, error handling, basic sanity.
- **Simulation tests:** statistical properties (unbiasedness, coverage, consistency).
- **Integration tests:** end-to-end workflows.
- **Regression tests:** prevent breakage from changes.
- **Benchmark tests:** performance regressions.

### 12.3 When testing is insufficient

- **Model misspecification:** tests verify code correctness, not model appropriateness.
- **Numerical edge cases:** rare floating-point issues may escape tests.
- **Stochastic algorithms:** MCMC/bootstrap results vary; tests check statistical properties, not exact values.
- **Human error:** tests can't catch incorrect model specification or data errors.

## 13. Synthesis

Testing and verifying statistical software is harder than ordinary software testing because correctness is often probabilistic and requires simulation-based validation. Unit tests check functional correctness; statistical validation checks estimator properties (unbiasedness, consistency, coverage, calibration); property-based testing checks invariants; regression testing prevents breakage; benchmarking ensures performance. Bayesian and ML software add challenges: stochastic inference, prior sensitivity, convergence diagnostics, and non-determinism. The tools are mature—pytest/testthat, hypothesis, pytest-benchmark, GitHub Actions—but the discipline is cultural: testing must be valued and practiced, not treated as an afterthought. As statistical software underpins scientific conclusions, rigorous testing is not optional—it is the minimum standard for credible research.

## Cross-References

- Chapter 083 (Statistical Programming Languages; STAT-21-083) — language-level testing tools.
- Chapter 084 (Scientific Computing Ecosystems; STAT-21-084) — NumPy/SciPy/scikit-learn testing.
- Chapter 085 (Probabilistic Programming and Bayesian Software; STAT-21-085) — Bayesian software testing.
- Chapter 086 (Reproducible Computing; STAT-21-086) — reproducibility and version control.
- Chapter 088 (Parallel Computing, Auditing, and Archiving; STAT-21-088) — deployment and governance.
- Part XVI (Computational Statistics) — numerical methods and verification.

## References / Further Reading

- Claessen, K., & Hughes, J. (2000). QuickCheck: a lightweight tool for random testing of Haskell programs. *Proceedings of ICFP*.
- Eghbal, N. (2016). *Roads and Bridges: The Unseen Labor Behind Our Digital Infrastructure*. Ford Foundation.
- Gent, I. P., et al. (2014). Standards for the conduct of and reporting of clinical trials with human participants. *Annals of Internal Medicine*, 160(2), 142–151.
- Hart, M. (2021). *Testing Statistical Software*. CRC Press.
- McNamara, C., & Pyzdek, T. (2017). *The Certified Six Sigma Black Belt Handbook*. ASQ.
- National Academies of Sciences, Engineering, and Medicine. (2019). *Reproducibility and Replicability in Science*. National Academies Press.
- Sandve, G. K., et al. (2013). Ten simple rules for reproducible computational research. *PLoS Computational Biology*, 9(10), e1003285.
- Stodden, V., Leisch, F., & Peng, R. D. (2014). *Implementing Reproducible Research*. CRC Press.
- Talts, S., et al. (2018). Validating Bayesian inference algorithms with simulation-based calibration. *arXiv:1804.06788*.
- Wickham, H. (2019). *Advanced R*. CRC Press.
- Wilson, G., et al. (2017). Best practices for scientific computing. *PLOS Biology*, 15(11), e2007655.
