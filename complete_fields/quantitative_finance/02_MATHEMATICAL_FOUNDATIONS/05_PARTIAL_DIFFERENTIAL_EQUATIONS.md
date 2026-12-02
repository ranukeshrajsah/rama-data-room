---
title: Partial Differential Equations in Quantitative Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/02_MATHEMATICAL_FOUNDATIONS/05_PARTIAL_DIFFERENTIAL_EQUATIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# Partial Differential Equations in Quantitative Finance

## Definition

Partial differential equations (PDEs) are equations that involve unknown functions of several variables and their partial derivatives. They are fundamental to quantitative finance, particularly in option pricing where the Black-Scholes equation is a parabolic PDE.

## Classification of PDEs

### Second-Order Linear PDEs

**General Form**:
$$A\frac{\partial^2 u}{\partial x^2} + B\frac{\partial^2 u}{\partial x \partial y} + C\frac{\partial^2 u}{\partial y^2} + D\frac{\partial u}{\partial x} + E\frac{\partial u}{\partial y} + Fu = G$$

**Classification by Discriminant**: Δ = B² - 4AC

| Type | Condition | Example |
|------|-----------|---------|
| Elliptic | Δ < 0 | Laplace equation, Poisson equation |
| Parabolic | Δ = 0 | Heat equation, Black-Scholes equation |
| Hyperbolic | Δ > 0 | Wave equation |

**Financial Application**: 
- Elliptic: Equilibrium problems, steady-state solutions
- Parabolic: Option pricing, diffusion processes
- Hyperbolic: Wave propagation, less common in finance

## Elliptic Equations

### Laplace Equation

$$\Delta u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0$$

**Properties**:
- Solutions are harmonic functions
- Maximum principle: Maximum occurs on boundary
- Mean value property: Value at point equals average over any sphere

**Financial Application**: Potential theory, equilibrium models.

### Poisson Equation

$$\Delta u = f(x,y)$$

**Financial Application**: Steady-state distributions, certain optimization problems.

## Parabolic Equations

### Heat Equation

$$\frac{\partial u}{\partial t} = \alpha \Delta u$$

where α is the thermal diffusivity.

**Fundamental Solution**:
$$u(x,t) = \frac{1}{\sqrt{4\pi \alpha t}} \exp\left(-\frac{x^2}{4\alpha t}\right)$$

**Properties**:
- Infinite propagation speed (disturbance felt everywhere instantly)
- Smoothing effect: Solutions become smoother as t increases
- Maximum principle: Maximum occurs on parabolic boundary

**Financial Application**: 
- Diffusion processes
- Kernel of Brownian motion
- Foundation for Black-Scholes equation

### Black-Scholes Equation

**Equation**:
$$\frac{\partial V}{\partial t} + \frac{1}{2}\sigma^2 S^2 \frac{\partial^2 V}{\partial S^2} + rS \frac{\partial V}{\partial S} - rV = 0$$

where:
- V(S,t): Option value as function of underlying S and time t
- σ: Volatility
- r: Risk-free rate

**Transformation to Heat Equation**:
Let x = ln(S), τ = (T-t)σ²/2, and V = e^{ax+bτ}u(x,τ). With appropriate a, b:
$$\frac{\partial u}{\partial \tau} = \frac{\partial^2 u}{\partial x^2}$$

This transformation allows using heat equation solution methods.

**Boundary Conditions**:
- For European call: V(S,T) = max(S-K, 0), V(0,t) = 0, V(S,t) ~ S as S → ∞
- For European put: V(S,T) = max(K-S, 0), V(0,t) = Ke^{-r(T-t)}, V(S,t) → 0 as S → ∞

## Hyperbolic Equations

### Wave Equation

$$\frac{\partial^2 u}{\partial t^2} = c^2 \Delta u$$

**d'Alembert's Solution** (1D):
$$u(x,t) = f(x-ct) + g(x+ct)$$

**Properties**:
- Finite propagation speed
- Superposition of waves traveling in opposite directions
- No smoothing effect

**Financial Application**: Less common, appears in some market microstructure models.

## Boundary and Initial Conditions

### Types of Boundary Conditions

**Dirichlet Boundary Condition**: Value specified on boundary:
$$u|_{\partial \Omega} = g$$

**Neumann Boundary Condition**: Normal derivative specified:
$$\frac{\partial u}{\partial n}\bigg|_{\partial \Omega} = g$$

**Robin (Mixed) Boundary Condition**: Linear combination:
$$\alpha u + \beta \frac{\partial u}{\partial n} = g$$

**Financial Application**:
- Dirichlet: Option payoff at expiration
- Neumann: Delta boundary conditions
- Robin: Reflecting boundary conditions

### Initial Conditions

For time-dependent PDEs, specify initial state:
$$u(x,0) = f(x)$$

**Financial Application**: Initial condition for option pricing is the payoff function at expiration.

## Solution Methods

### Analytical Methods

#### Separation of Variables

Assume solution of form u(x,t) = X(x)T(t). Substituting into PDE yields ODEs for X and T.

**Heat Equation**: X(x) = sin(kx), T(t) = exp(-αk²t)

**Financial Application**: Rarely used in finance due to complex boundary conditions.

#### Fourier Transform

**Definition**:
$$\hat{u}(\omega,t) = \int_{-\infty}^{\infty} u(x,t) e^{-i\omega x} dx$$

**Heat Equation in Fourier Domain**:
$$\frac{\partial \hat{u}}{\partial t} = -\alpha \omega^2 \hat{u}$$

Solution: $\hat{u}(\omega,t) = \hat{u}(\omega,0) e^{-\alpha \omega^2 t}$

Inverse transform gives solution in physical domain.

**Financial Application**: Fourier methods for option pricing (Carr-Madan method).

#### Similarity Solutions

For PDEs with scaling invariance, reduce PDE to ODE by introducing similarity variable.

**Heat Equation**: Let η = x/√(4αt). PDE reduces to ODE in η.

**Financial Application**: Similarity solutions for certain exotic options.

### Numerical Methods

#### Finite Difference Methods

**Discretization**: Replace derivatives with finite differences.

**Forward Difference**:
$$\frac{\partial u}{\partial x} \approx \frac{u_{i+1,j} - u_{i,j}}{\Delta x}$$

**Backward Difference**:
$$\frac{\partial u}{\partial x} \approx \frac{u_{i,j} - u_{i-1,j}}{\Delta x}$$

**Central Difference**:
$$\frac{\partial u}{\partial x} \approx \frac{u_{i+1,j} - u_{i-1,j}}{2\Delta x}$$

**Second Derivative**:
$$\frac{\partial^2 u}{\partial x^2} \approx \frac{u_{i+1,j} - 2u_{i,j} + u_{i-1,j}}{(\Delta x)^2}$$

**Time Stepping Schemes**:

**Explicit Scheme**:
$$\frac{u_{i,j+1} - u_{i,j}}{\Delta t} = \alpha \frac{u_{i+1,j} - 2u_{i,j} + u_{i-1,j}}{(\Delta x)^2}$$

Stability condition: Δt ≤ (Δx)²/(2α) (CFL condition)

**Implicit Scheme** (Backward Euler):
$$\frac{u_{i,j+1} - u_{i,j}}{\Delta t} = \alpha \frac{u_{i+1,j+1} - 2u_{i,j+1} + u_{i-1,j+1}}{(\Delta x)^2}$$

Unconditionally stable but requires solving linear system.

**Crank-Nicolson Scheme**:
$$\frac{u_{i,j+1} - u_{i,j}}{\Delta t} = \frac{\alpha}{2}\left(\frac{u_{i+1,j+1} - 2u_{i,j+1} + u_{i-1,j+1}}{(\Delta x)^2} + \frac{u_{i+1,j} - 2u_{i,j} + u_{i-1,j}}{(\Delta x)^2}\right)$$

Second-order accurate in both space and time, unconditionally stable.

**Financial Application**: 
- Finite difference methods for American options
- PDE solvers for exotic derivatives
- Barrier options, Asian options

#### Finite Element Methods

**Weak Formulation**: Multiply PDE by test function and integrate by parts.

**Discretization**: Represent solution as linear combination of basis functions:
$$u(x) = \sum_{j=1}^N u_j \phi_j(x)$$

**Financial Application**: 
- Complex geometries
- Multi-dimensional problems
- American options with free boundaries

#### Finite Volume Methods

**Conservative**: Based on integral form of conservation law.

**Financial Application**: Less common in finance, used in some computational fluid dynamics analogies.

#### Monte Carlo Methods

For PDEs of parabolic type, use Feynman-Kac representation:
$$u(x,t) = E[e^{-\int_t^T r(s)ds} \psi(X_T) | X_t = x]$$

Simulate stochastic process and compute expectation.

**Financial Application**: 
- High-dimensional problems where grid methods fail
- Path-dependent options
- Multi-asset options

## Advanced Topics

### Free Boundary Problems

**Problem**: Boundary is unknown and must be determined as part of solution.

**American Option**: Optimal exercise boundary S*(t) where:
$$V(S,t) = \max(S-K, 0) \text{ for } S \geq S^*(t)$$
$$V(S,t) > \max(S-K, 0) \text{ for } S < S^*(t)$$

**Smooth Pasting Condition**: At optimal boundary:
$$\frac{\partial V}{\partial S}\bigg|_{S=S^*(t)} = 1$$

**Financial Application**: American options, optimal stopping problems.

### Stochastic PDEs

PDEs with random coefficients or forcing terms.

**Financial Application**: 
- Stochastic volatility models
- Interest rate models with stochastic parameters
- Uncertain volatility

### Multidimensional PDEs

PDEs in multiple spatial dimensions:
$$\frac{\partial u}{\partial t} = \sum_{i,j} a_{ij}(x) \frac{\partial^2 u}{\partial x_i \partial x_j} + \sum_i b_i(x) \frac{\partial u}{\partial x_i} + c(x)u$$

**Curse of Dimensionality**: Computational cost grows exponentially with dimension.

**Financial Application**: 
- Multi-asset options
- Basket options
- Spread options

### Numerical Stability and Convergence

**Consistency**: Numerical scheme approximates PDE as Δx, Δt → 0.

**Stability**: Errors don't grow unbounded.

**Convergence**: Numerical solution → true solution as Δx, Δt → 0.

**Lax Equivalence Theorem**: For consistent linear schemes, stability is necessary and sufficient for convergence.

**Financial Application**: Ensuring accurate and stable option pricing algorithms.

## Applications in Quantitative Finance

### 1. European Option Pricing

**Black-Scholes PDE** with analytical solution via transformation to heat equation.

**Closed-Form Solution**:
$$C(S,t) = S N(d_1) - Ke^{-r(T-t)} N(d_2)$$

where:
$$d_1 = \frac{\ln(S/K) + (r + \sigma^2/2)(T-t)}{\sigma\sqrt{T-t}}$$
$$d_2 = d_1 - \sigma\sqrt{T-t}$$

### 2. American Option Pricing

**Free Boundary Problem**: Early exercise boundary must be determined.

**Numerical Methods**:
- Finite difference with penalty method
- Finite difference with projected SOR
- Binomial/trinomial trees
- Least-squares Monte Carlo (Longstaff-Schwartz)

### 3. Barrier Options

**Additional Boundary Condition**: 
- Knock-out: V = 0 at barrier
- Knock-in: V = vanilla option value at barrier

**PDE**: Same as Black-Scholes with modified boundary conditions.

### 4. Asian Options

**Path-Dependent**: Depends on average of underlying price.

**PDE Approach**: Add dimension for running average:
$$\frac{\partial V}{\partial t} + \frac{1}{2}\sigma^2 S^2 \frac{\partial^2 V}{\partial S^2} + rS \frac{\partial V}{\partial S} + \frac{S - A}{T-t} \frac{\partial V}{\partial A} - rV = 0$$

where A is the running average.

### 5. Interest Rate Models

**Short Rate Models**: PDE for bond price P(r,t):
$$\frac{\partial P}{\partial t} + \mu(r,t) \frac{\partial P}{\partial r} + \frac{1}{2}\sigma^2(r,t) \frac{\partial^2 P}{\partial r^2} - rP = 0$$

**Models**: Vasicek, CIR, Hull-White

### 6. Volatility Models

**Local Volatility** (Dupire equation):
$$\frac{\partial C}{\partial T} = \frac{1}{2}\sigma_{loc}^2(K,T) K^2 \frac{\partial^2 C}{\partial K^2} - rK \frac{\partial C}{\partial K}$$

Inverts to find local volatility surface from market prices.

## Common Pitfalls

1. **Boundary condition errors**: Incorrect boundary conditions lead to wrong solutions
2. **Numerical instability**: Explicit schemes can be unstable if CFL condition violated
3. **Grid convergence**: Need to verify solution converges as grid is refined
4. **American option discontinuities**: Delta and gamma can be discontinuous at exercise boundary
5. **Multidimensional curse**: Grid methods become impractical beyond ~3 dimensions

## Key References

- *Partial Differential Equations* - Walter Strauss
- *Numerical Solution of Partial Differential Equations* - K. W. Morton and D. F. Mayers
- *Option Pricing: Mathematical Models and Computation* - Paul Wilmott, Sam Howison, and Jeff Dewynne
- *The Mathematics of Financial Derivatives* - Paul Wilmott
- *Finite Difference Methods in Financial Engineering* - Daniel Duffy

## Exercises

1. Derive the Black-Scholes PDE from no-arbitrage arguments
2. Transform the Black-Scholes equation to the heat equation
3. Implement explicit finite difference scheme for European option pricing
4. Compare explicit, implicit, and Crank-Nicolson schemes for stability and accuracy
5. Formulate the American option pricing problem as a free boundary problem
