---
title: "06 — Hamiltonian Monte Carlo and the No-U-Turn Sampler"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/06_HAMILTONIAN_MONTE_CARLO_NUTS.md
document_type: document
last_reviewed: 2026-11-30
---
# 06 — Hamiltonian Monte Carlo and the No-U-Turn Sampler

## 6.1 Why gradient-based sampling

Random-walk Metropolis (file 05) proposes moves blind to the target geometry: in high dimensions it either takes tiny steps (low acceptance, slow exploration) or large steps (low acceptance). Gradient information — the direction of increasing posterior density — can be exploited to make long, informed moves. **Hamiltonian Monte Carlo (HMC)** does this by recasting posterior sampling as Hamiltonian dynamics.

## 6.2 Hamiltonian mechanics formulation

Introduce auxiliary **momentum** variables $p \in \mathbb{R}^d$ and define the Hamiltonian

$$
H(\theta, p) = U(\theta) + K(p),
$$

where $U(\theta) = -\log \pi(\theta\mid x)$ is the **potential energy** (negative log-posterior) and $K(p) = \frac12 p' M^{-1} p$ is the **kinetic energy** with mass matrix $M$ (usually $M=I$). The joint density

$$
\pi(\theta, p \mid x) \propto \exp(-H(\theta,p)) = \pi(\theta\mid x)\,\phi(p)
$$

factorizes: $p$ is independent standard normal, $\theta$ has the posterior marginal. Hamilton's equations,

$$
\dot\theta = \frac{\partial H}{\partial p} = M^{-1}p, \qquad
\dot p = -\frac{\partial H}{\partial\theta} = -\nabla U(\theta),
$$

define a conservative dynamical system: $H$ is conserved along trajectories, so $(\theta,p)$ moves along contours of constant posterior density while the momentum carries it through low-density regions and back — producing distant, low-correlation proposals that random walks cannot achieve.

## 6.3 The leapfrog integrator

The exact Hamiltonian flow is approximated by the **leapfrog (Störmer–Verlet) integrator** with step size $\epsilon$ and $L$ steps:

$$
\begin{aligned}
p^{(t+\epsilon/2)} &= p^{(t)} - \frac{\epsilon}{2}\nabla U(\theta^{(t)}),\\
\theta^{(t+\epsilon)} &= \theta^{(t)} + \epsilon\, M^{-1} p^{(t+\epsilon/2)},\\
p^{(t+\epsilon)} &= p^{(t+\epsilon/2)} - \frac{\epsilon}{2}\nabla U(\theta^{(t+\epsilon)}),
\end{aligned}
$$

repeated $L$ times for trajectory length $\tau = L\epsilon$. The leapfrog is **symplectic** — it preserves phase-space volume exactly and energy approximately (energy error $O(\epsilon^2)$ per step, bounded over long times, unlike non-symplectic integrators whose energy drifts). This volume preservation is what makes the MH accept/reject correction tractable: the proposal is reversible and the Jacobian of the leapfrog map is 1.

## 6.4 The HMC algorithm

Given current state $(\theta^{(t)}, p^{(t)})$:

1. **Resample momentum:** $p^{(t)} \sim N(0, M)$ — fresh Gaussian momentum each iteration (this momentum refresh is what makes the chain ergodic).
2. **Simulate dynamics:** run $L$ leapfrog steps of size $\epsilon$ to get $(\theta', p')$.
3. **Accept/reject:** accept $(\theta', -p')$ with probability
$$
\alpha = \min\left\{1,\; \exp\bigl(-H(\theta',p') + H(\theta^{(t)},p^{(t)})\bigr)\right\},
$$
negating momentum on acceptance for reversibility. Otherwise stay at $\theta^{(t)}$.

Since $H$ is conserved by exact dynamics, $H(\theta',p')\approx H(\theta,p)$ and acceptance is high when the integrator is accurate (small $\epsilon$); larger $\epsilon$ gives longer trajectories but more rejections. The negated momentum ensures detailed balance.

### 6.4.1 Why HMC mixes better than RWM

A single HMC iteration moves along a Hamiltonian trajectory that can traverse the typical set of the posterior in $O(1)$ steps regardless of dimension — the trajectory length is tuned to the geometry rather than the dimension. Empirically HMC achieves ESS per gradient evaluation orders of magnitude higher than RWM in dimensions $d\gtrsim 10$, and its cost scales near-linearly with dimension where RWM degrades.

## 6.5 Tuning HMC: step size, trajectory length, mass matrix

- **Step size $\epsilon$:** controlled by dual averaging to target acceptance rate ≈0.65–0.8 (higher than RWM's 0.234 because each iteration is more expensive). Too large → divergences (energy error explodes, numerical instability); too small → random-walk behavior (trajectory too short to matter).
- **Trajectory length:** fixed $L$ causes periodicity (the chain can get stuck in loops); randomizing $L$ or trajectory time $\tau=L\epsilon \sim \mathrm{Uniform}(t_{\min},t_{\max})$ avoids this. Optimal trajectory length approaches the posterior's characteristic oscillation period.
- **Mass matrix $M$:** should approximate the posterior covariance — $M \approx \Sigma^{-1}$ in the kinetic term $K = \frac12 p' M^{-1} p$... precisely, choosing $M$ so that $M^{-1}$ matches the posterior covariance rescales the space to near-isotropic, dramatically improving conditioning. Estimated during warmup from the sample covariance of pilot draws.

## 6.6 Divergences and their meaning

A **divergence** occurs when the leapfrog integrator's energy error becomes so large that the acceptance probability is effectively zero — the trajectory enters a region of extreme curvature (typically the funnel of a hierarchical model, a near-zero variance boundary, or a sharp likelihood ridge). Divergences signal that the integrator cannot resolve the posterior geometry at the current step size; they bias inference if ignored because the chain never explores those regions. Remedies: reduce $\epsilon$ globally (expensive), use a dense/adaptive mass matrix, reparameterize (non-centered parameterizations, file 04), or use algorithms robust to divergences.

## 6.7 The No-U-Turn Sampler (NUTS)

NUTS (Hoffman & Gelman 2014) automates trajectory-length selection by building the trajectory adaptively: it simulates leapfrog steps and checks a **U-turn criterion** — whether the momentum has turned back on itself, i.e., whether continuing would move backward along the trajectory toward the starting point:

$$
\frac{d}{dt}\,\mathrm{dist}(\theta(t),\theta(0)) = p(t)' M^{-1}(\theta(t)-\theta(0)) < 0
$$

for both the current and a slice-sampled point. The trajectory stops at the first U-turn (or maximum depth), then a point is drawn uniformly from the valid trajectory points via **slice sampling** — a valid MH correction without fixing $L$. NUTS thus removes the most sensitive tuning parameter, leaving only $\epsilon$ (adapted by dual averaging) and the mass matrix (adapted from warmup draws). This is why NUTS is the default engine in Stan, NumPyro, and PyMC.

### 6.7.1 Slice sampling within NUTS

Rather than accepting the trajectory endpoint, NUTS samples uniformly from all points along the trajectory satisfying the slice condition $H(\theta,p) < H_0 - \log u$ where $u\sim U(0,1)$ — a slice-sampling construction that preserves detailed balance while letting trajectory length adapt to local geometry.

## 6.8 Riemannian manifold HMC

Standard HMC uses a constant mass matrix; **Riemannian manifold HMC (RMHMC)** lets the metric vary with position, $M(\theta)$, adapting to local curvature — essential for posteriors with strongly varying scales (funnel geometries, constraints). Girolami & Calderhead (2011) developed the theory; implementation cost is high (requires Hessian or Fisher information at each step), so NUTS with a well-estimated mass matrix is usually preferred unless divergences persist.

## 6.9 HMC for constrained and latent-variable models

- **Constrained parameters:** parameters on bounded domains (e.g., correlations in $(-1,1)$, volatilities $>0$) require either constrained dynamics (leapfrog with reflection at boundaries — Betancourt 2017) or unconstraining transforms: sample $\tilde\theta = g^{-1}(\theta)$ (e.g., logit for probabilities, log for positive quantities) and add the Jacobian correction $\log|\det J|$ to the potential. Stan does this automatically.
- **Discrete latent variables:** HMC requires continuous parameters; discrete latents (regime indicators, mixture assignments) must be marginalized analytically, handled by Gibbs steps within the model (e.g., forward-filtering backward-sampling for regime-switching), or approximated.
- **Funnel geometries:** hierarchical variance components produce funnel posteriors where curvature varies by orders of magnitude across the space; non-centered parameterization (file 04) or RMHMC resolves them.

## 6.10 Diagnostics and practical workflow

1. **Warmup:** adapt $\epsilon$ (dual averaging, target acceptance 0.8), estimate mass matrix from warmup sample covariance (dense for $d\lesssim 100$, diagonal for larger).
2. **Sampling:** run 4+ chains from dispersed starts; NUTS trajectory lengths adapt per iteration.
3. **Diagnostics:** $\hat R<1.01$, ESS>400 per parameter, zero divergences (or investigate), trace plots clean.
4. **Posterior analysis:** compute quantities of interest from draws; for functions like Sharpe ratios, compute per-draw then summarize.

## 6.11 When to use HMC/NUTS vs. MH/Gibbs

| Criterion | RWM/Gibbs | HMC/NUTS |
|---|---|---|
| Gradient available | Not needed | Required |
| Dimension | Poor scaling $O(d)$ | Near-linear |
| Correlated posteriors | Slow | Mass matrix handles |
| Latent discrete vars | Natural (Gibbs) | Marginalize or hybrid |
| Implementation | Simple | Complex (Stan handles) |
| Cost per iteration | Cheap | $L$ gradient evals |

For most continuous-parameter Bayesian models in finance (regression, stochastic volatility, state-space, hierarchical), NUTS is the default. Gibbs remains valuable for discrete latents and conjugate blocks; MH for cases where gradients are unavailable or expensive.

## 6.12 Summary

HMC exploits gradient information to make distant, low-correlation proposals via Hamiltonian dynamics; the symplectic leapfrog integrator preserves the geometry needed for valid MH correction. NUTS automates trajectory length via U-turn detection and slice sampling, leaving step-size and mass-matrix adaptation to warmup. Together they provide efficient, robust sampling for the continuous-parameter posteriors that dominate modern Bayesian finance — stochastic volatility, state-space models, hierarchical shrinkage, and Bayesian portfolio optimization.

### Canonical references

- Duane, S. et al. (1987). "Hybrid Monte Carlo." *Phys. Lett. B* 195, 216–222.
- Neal, R. M. (2011). "MCMC Using Hamiltonian Dynamics." In *Handbook of Markov Chain Monte Carlo*, Brooks et al. (eds.), CRC Press.
- Hoffman, M. D. & Gelman, A. (2014). "The No-U-Turn Sampler: Adaptively Setting Path Lengths in Hamiltonian Monte Carlo." *J. Mach. Learn. Res.* 15, 1593–1623.
- Girolami, M. & Calderhead, B. (2011). "Riemann Manifold Langevin and Hamiltonian Monte Carlo Methods." *J. R. Statist. Soc. B* 73, 123–214.
- Betancourt, M. (2017). "A Conceptual Introduction to Hamiltonian Monte Carlo." arXiv:1701.02434.
- Beskos, A. et al. (2013). "Optimal Scaling for Hamiltonian Monte Carlo for Gaussian Targets." *Ann. Appl. Probab.* 23, 718–738.
- Carpenter, B. et al. (2017). "Stan: A Probabilistic Programming Language." *J. Stat. Softw.* 76, 1–32.
- Stan Development Team. *Stan Reference Manual*. https://mc-stan.org.
