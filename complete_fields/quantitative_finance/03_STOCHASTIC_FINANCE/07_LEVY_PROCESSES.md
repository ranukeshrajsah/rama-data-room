---
title: "Lévy Processes in Quantitative Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/03_STOCHASTIC_FINANCE/07_LEVY_PROCESSES.md
document_type: document
last_reviewed: 2026-11-30
---
# Lévy Processes in Quantitative Finance

## Definition

Lévy processes are stochastic processes with independent and stationary increments, generalizing Brownian motion and Poisson processes. They provide flexible models for asset returns with jumps and heavy tails.

## Lévy-Khintchine Formula

**Characteristic Function**: For Lévy process Xₜ:
$$E[e^{iuX_t}] = \exp\left(t\left(i\gamma u - \frac{1}{2}\sigma^2 u^2 + \int_{\mathbb{R}\setminus\{0\}}(e^{iux} - 1 - iux1_{|x|<1})\nu(dx)\right)\right)$$

Components:
- γ: drift
- σ²: Gaussian variance
- ν(dx): Lévy measure (jump intensity)

## Lévy-Itô Decomposition

**Decomposition**: Xₜ = γt + σWₜ + Jₜ

where Jₜ is jump process:
$$J_t = \int_0^t \int_{|x|<1} x N(ds,dx) + \int_0^t \int_{|x|\geq 1} x N(ds,dx)$$

## Financial Models

### Variance Gamma (VG)
**Infinite activity**: Many small jumps.

**Applications**: Equity options, fat tails.

### CGMY
**More flexible**: Controls jump activity and tail behavior.

### Normal Inverse Gaussian (NIG)
**Mixture**: Normal with inverse Gaussian mixing.

**Applications**: Equity, FX options.

## Applications

**Fat-tailed returns**: Capture skewness and kurtosis.

**Option pricing**: Via characteristic function (FFT methods).

**Volatility smile**: Better fit than Black-Scholes.

## Key References

- *Financial Modeling with Jump Processes* - Rama Cont and Peter Tankov
- *Lévy Processes and Stochastic Calculus* - David Applebaum
