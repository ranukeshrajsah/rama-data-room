---
id: mf-stochastic-processes
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Stochastic Processes: Randomness Over Time"
domain: mathematical_foundations
subdomain: probability
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Stochastic processes: Markov chains, Poisson processes, Brownian motion, queueing theory, and applications in simulation, finance, and network modeling."
keywords: [stochastic processes, Markov chains, Poisson process, Brownian motion, queueing theory, simulation, finance]
sources: [Durrett "Probability: Theory and Examples", Ross "Introduction to Probability Models", Kelly "Reversibility and Stochastic Networks"]
related: [mf-probability-theory, mf-information-theory, mf-optimization-convex]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/12_stochastic_processes.md
document_type: document
last_reviewed: 2026-11-24
---

# Stochastic Processes: Randomness Over Time



## 1. Definition

A **stochastic process** is a collection of random variables $\{X_t : t \in T\}$ indexed by time $t$ (discrete or continuous).

### Types

- **Discrete-time**: $t \in \{0, 1, 2, \ldots\}$
- **Continuous-time**: $t \in [0, \infty)$

### Examples

- **Random walk**: $S_n = X_1 + \cdots + X_n$ where $X_i$ i.i.d.
- **Poisson process**: counting events in continuous time
- **Brownian motion**: continuous random motion
- **Markov chain**: state transitions with memoryless property

## 2. Markov chains

A **Markov chain** satisfies the **Markov property**:
$$P(X_{n+1} = j \mid X_n = i, X_{n-1}, \ldots) = P(X_{n+1} = j \mid X_n = i)$$

Future depends only on present, not past.

### Transition matrix

$P = [p_{ij}]$ where $p_{ij} = P(X_{n+1} = j \mid X_n = i)$.

### Properties

- **Irreducible**: all states communicate
- **Aperiodic**: no periodic cycling
- **Stationary distribution** $\pi$: $\pi P = \pi$ — long-run probabilities

### Examples

- **PageRank**: web pages as states, links as transitions
- **Weather**: sunny/rainy states
- **DNA sequences**: nucleotide transitions
- **Game states**: board positions

### Applications

- **Ranking**: PageRank eigenvector
- **Text generation**: n-gram models
- **Reinforcement learning**: Markov decision processes (MDPs)

## 3. Poisson processes

A **Poisson process** with rate $\lambda$ counts events in continuous time:

- **Inter-arrival times**: exponential with mean $1/\lambda$
- **Number of events** in time $t$: Poisson($\lambda t$)
- **Independent increments**: counts in disjoint intervals independent

### Properties

- $P(N(t) = k) = (\lambda t)^k e^{-\lambda t}/k!$
- $E[N(t)] = \text{Var}(N(t)) = \lambda t$

### Applications

- **Network traffic**: packet arrivals
- **Call centers**: call arrivals
- **Radioactive decay**: particle emissions
- **Queuing**: arrival process

## 4. Brownian motion

**Brownian motion** $B(t)$ is a continuous-time stochastic process with:

- $B(0) = 0$
- Independent increments: $B(t) - B(s)$ independent of past
- $B(t) - B(s) \sim N(0, t-s)$ — Gaussian increments
- Continuous paths

### Properties

- **Martingale**: $E[B(t) \mid \mathcal{F}_s] = B(s)$
- **Markov**: future depends only on present
- **Self-similar**: $B(ct) \stackrel{d}{=} \sqrt{c} B(t)$

### Applications

- **Finance**: stock prices (geometric Brownian motion)
- **Physics**: diffusion, heat equation
- **Neuroscience**: neuron firing models
- **Machine learning**: Langevin dynamics, diffusion models

## 5. Queueing theory

Models waiting lines:

### Components

- **Arrival process**: Poisson, deterministic, general
- **Service process**: exponential, deterministic, general
- **Number of servers**: single, multiple
- **Queue discipline**: FIFO, priority, random

### Key metrics

- **Utilization** $\rho = \lambda/\mu$ (arrival rate / service rate)
- **Expected wait** $E[W]$: depends on model
- **Throughput**: long-run departure rate

### Models

- **M/M/1**: Poisson arrivals, exponential service, 1 server — $E[W] = \rho/(\mu - \lambda)$
- **M/M/c**: $c$ servers — Erlang C formula
- **M/G/1**: general service — Pollaczek-Khinchine formula

### Applications

- **Network design**: buffer sizing, link capacity
- **Call centers**: staffing levels
- **Computer systems**: CPU scheduling, disk I/O
- **Manufacturing**: production line balancing

## 6. Applications in computing

### Simulation

- **Discrete-event simulation**: model systems as stochastic processes
- **Monte Carlo**: estimate probabilities via sampling
- **Agent-based modeling**: simulate emergent behavior

### Machine learning

- **Markov chain Monte Carlo**: sample from distributions
- **Stochastic gradient descent**: noisy gradients
- **Diffusion models**: generate data via reverse diffusion
- **Reinforcement learning**: MDPs, stochastic environments

### Finance

- **Option pricing**: Black-Scholes uses Brownian motion
- **Risk management**: VaR, expected shortfall
- **Portfolio optimization**: stochastic returns

### Networks

- **Traffic modeling**: Poisson arrivals, queueing delays
- **Congestion control**: TCP as stochastic process
- **Reliability**: failure rates, MTBF

## 7. Advanced topics

### Martingales

Sequences where $E[X_{n+1} \mid X_1, \ldots, X_n] = X_n$. Used in gambling, finance, optional stopping theorem.

### Stochastic differential equations

$dX_t = \mu(X_t)dt + \sigma(X_t)dW_t$ — used in finance, physics.

### Ergodic theory

Long-run behavior of dynamical systems — time averages = ensemble averages.

## 8. Summary

Stochastic processes model randomness over time: Markov chains (memoryless transitions), Poisson processes (counting events), Brownian motion (continuous random motion), and queueing theory (waiting lines). Applications span simulation, machine learning (MCMC, diffusion models, RL), finance (option pricing, risk), and networks (traffic, reliability). Understanding stochastic processes is essential for probabilistic modeling and simulation.
