---
id: rs-001
title: "Dependability and Reliability Theory: Foundations and Mathematics"
domain: reliability_and_safety
subdomain: dependability_theory
abstract: "Dependability is the ability of a system to deliver service that can justifiably be trusted. This treatise covers the theoretical foundations of reliability engineering: the dependability taxonomy (reliability, availability, maintainability, safety), probability models (exponential, Weibull, Poisson), reliability metrics (MTBF, MTTR, failure rate), redundancy analysis, and the mathematical frameworks used to predict and improve system dependability."
keywords: [dependability, reliability, availability, MTBF, MTTR, failure rate, Weibull, redundancy, fault tolerance, safety]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Avizienis et al., 'Basic Concepts and Taxonomy of Dependable and Secure Computing' (2004)", "Rausand & Hoyland, 'System Reliability Theory' (2004)", "Modarres, Kaminskiy & Krivtsov, 'Reliability Engineering and Risk Analysis' (2017)"]
evidence_class: mathematically_proven
related: [rs-002, rs-003, rs-004]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/45_RELIABILITY_AND_SAFETY/rs-001_dependability_theory.md
document_type: document
last_reviewed: 2026-11-25
---

# Dependability and Reliability Theory: Foundations and Mathematics

Dependability is the ability of a system to deliver service that can justifiably be trusted. It encompasses reliability, availability, safety, integrity, and confidentiality. This treatise covers the theoretical foundations of reliability engineering: the mathematical models, metrics, and analytical techniques used to predict, measure, and improve system dependability.

## The dependability taxonomy

The Avizienis taxonomy (2004) defines dependability through attributes and threats:

### Dependability attributes

- **Availability**: the probability that a system is operational at a given time.
- **Reliability**: the probability that a system performs correctly over a specified period.
- **Safety**: the probability that a system does not cause harm.
- **Integrity**: the probability that a system's data and state are correct.
- **Maintainability**: the probability that a system can be repaired within a specified time.
- **Confidentiality**: the probability that information is not disclosed to unauthorized parties.

### Dependability threats

- **Faults**: defects in hardware or software (e.g., a buggy line of code).
- **Errors**: incorrect states resulting from faults (e.g., a wrong computation).
- **Failures**: deviations from specified behavior (e.g., system crash).

The causal chain: **fault → error → failure**. A fault may cause an error, which may propagate to cause a failure. Not all faults cause failures; not all errors cause failures.

## Reliability metrics

### Failure rate (λ)

The failure rate is the probability of failure per unit time. For a component with constant failure rate λ, the reliability function is:

R(t) = e^(-λt)

This is the **exponential distribution**, which assumes failures occur randomly and independently (memoryless property).

### Mean Time Between Failures (MTBF)

MTBF = 1/λ for exponential distribution. It represents the average time between failures. For repairable systems, MTBF is the mean time between consecutive failures.

### Mean Time To Repair (MTTR)

MTTR is the average time to repair a failed component. It includes detection, diagnosis, repair, and testing time.

### Availability

For a repairable component, availability is:

A = MTBF / (MTBF + MTTR)

This is the **steady-state availability**—the fraction of time the component is operational. For systems with redundancy, availability is higher.

### Failure rate units

Failure rates are often expressed in FITs (Failures In Time): 1 FIT = 1 failure per billion hours. A component with λ = 100 FITs has MTBF = 10^7 hours (~1140 years).

## Probability distributions

### Exponential distribution

The exponential distribution models random failures with constant failure rate. It is memoryless: the probability of failure in the next time interval is independent of elapsed time. Used for electronic components, software failures, and many hardware failures.

### Weibull distribution

The Weibull distribution is more flexible:

f(t) = (β/η) (t/η)^(β-1) e^(-(t/η)^β)

- β < 1: decreasing failure rate (infant mortality).
- β = 1: constant failure rate (exponential).
- β > 1: increasing failure rate (wear-out).

Weibull is the most commonly used distribution in reliability engineering because it can model all three failure phases.

### Lognormal distribution

The lognormal distribution models failures where the logarithm of time-to-failure is normally distributed. Used for some mechanical and electronic components.

### Gamma distribution

The gamma distribution models the time until k events occur. Used for systems with multiple failure modes or phased missions.

## Reliability block diagrams (RBDs)

RBDs model system reliability as a graph of components:

- **Series**: all components must work for system to work. R_system = R_1 × R_2 × ... × R_n.
- **Parallel**: at least one component must work. R_system = 1 - (1-R_1)(1-R_2)...(1-R_n).
- **k-out-of-n**: at least k of n components must work.
- **Complex structures**: combinations of series, parallel, and k-out-of-n.

RBDs assume independence between components. For dependent failures (common cause), more sophisticated models are needed.

## Redundancy analysis

### Active redundancy

All redundant components operate simultaneously; if one fails, others take over. Provides fastest failover but highest cost.

### Standby redundancy

Redundant components are idle until needed. Lower cost but slower failover and requires switching mechanism.

### N-modular redundancy (NMR)

N identical components operate in parallel; a voter selects the majority output. Used in safety-critical systems (avionics, nuclear). TMR (triple modular redundancy) is common.

### Cold vs. hot standby

- **Cold standby**: backup is offline; requires manual or automatic activation.
- **Hot standby**: backup is online and synchronized; can take over immediately.

## Availability modeling

### Steady-state availability

For a single repairable component:

A = MTBF / (MTBF + MTTR)

For series systems:

A_system = A_1 × A_2 × ... × A_n

For parallel systems:

A_system = 1 - (1-A_1)(1-A_2)...(1-A_n)

### Availability vs. reliability

Availability is about being operational at a point in time; reliability is about operating correctly over a period. A system can be highly available (frequently repaired) but not very reliable (fails often). Conversely, a system can be reliable (rarely fails) but not available (long repair times).

## Common cause failures

Common cause failures (CCF) occur when multiple components fail due to a shared cause: environmental stress, design flaws, maintenance errors, or external events. CCF can defeat redundancy. Models include:

- **Beta factor model**: fraction β of failures are common cause.
- **Multiple Greek letter model**: more detailed CCF modeling.
- **Shock models**: external events causing simultaneous failures.

## Software reliability

Software reliability differs from hardware:

- **No wear-out**: software doesn't degrade with use.
- **Faults are latent**: bugs exist from creation; they're revealed by execution.
- **Failures are deterministic**: same input produces same failure (unlike hardware's probabilistic failures).
- **Perfect repair**: fixing a bug eliminates it permanently (unlike hardware repair which may be imperfect).

Software reliability models include:

- **Goel-Okumoto**: exponential failure rate decrease.
- **Musa-Okumoto**: logarithmic Poisson.
- **Duane**: power law.
- **NHPP (Non-Homogeneous Poisson Process)**: general framework for software reliability growth.

## Assessment

Dependability theory provides the mathematical foundation for reliability engineering. The key insights: failures are probabilistic events modeled by distributions; redundancy improves availability but introduces complexity and common cause risks; availability and reliability are distinct properties requiring different analysis. The field has evolved from simple MTBF calculations to sophisticated models incorporating software, common cause failures, and human factors.

## Formal definitions

### Random variables and survival functions

Let $T$ be a nonnegative random variable representing the time to failure of a component. The **cumulative distribution function** (CDF) $F(t) = P(T \le t)$ gives the probability that failure occurs by time $t$. The **reliability function** (survival function) is

$$R(t) = P(T > t) = 1 - F(t).$$

The **probability density function** is $f(t) = dF/dt = -dR/dt$, so that $R(t) = \int_t^\infty f(u)\,du$.

### Hazard rate (failure rate function)

The hazard rate (or failure rate function) $z(t)$ is defined as

$$z(t) = \lim_{\Delta t \to 0} \frac{P(t < T \le t+\Delta t \mid T > t)}{\Delta t} = \frac{f(t)}{R(t)} = -\frac{d}{dt}\ln R(t).$$

This is a conditional quantity: the probability of failing in the next instant given survival to $t$. Integrating the hazard rate gives

$$R(t) = \exp\left(-\int_0^t z(u)\,du\right).$$

This relationship is fundamental: specifying the hazard rate uniquely determines the reliability function, and vice versa.

### Mean time to failure (MTTF) and mean time between failures (MTBF)

For a non-repairable component, the mean time to failure is

$$\text{MTTF} = E[T] = \int_0^\infty R(t)\,dt.$$

For a repairable component in steady state, MTBF is the mean of the renewal process of failure times. Under the exponential assumption (constant hazard $z(t)=\lambda$), MTTF $= 1/\lambda$, and for a repairable system MTBF equals MTTF.

**Important distinction**: MTBF is not "time until first failure" for a repairable system—after a repair, the clock resets. It is the mean of the inter-failure times, not the total uptime.

### Availability functions

- **Point availability** $A(t) = P(\text{system is operational at time } t)$.
- **Interval availability** $A(t_1, t_2) = \frac{1}{t_2-t_1}\int_{t_1}^{t_2} A(t)\,dt$.
- **Steady-state (limiting) availability** $A = \lim_{t\to\infty} A(t)$.

For a single repairable component with failure rate $\lambda$ and repair rate $\mu = 1/\text{MTTR}$, the steady-state availability is

$$A = \frac{\mu}{\lambda + \mu} = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}.$$

This follows from a two-state continuous-time Markov chain: state 0 (up) at rate $\lambda$, state 1 (down) at rate $\mu$. The stationary distribution satisfies $\pi_0 \lambda = \pi_1 \mu$ with $\pi_0 + \pi_1 = 1$, giving $\pi_0 = \mu/(\lambda+\mu)$.

## Worked example: reliability of a series–parallel system

Consider a system with three subsystems:

- Subsystem A: two components in series, each with $R_c(t) = e^{-0.001t}$ (MTTF = 1000 h).
- Subsystem B: two components in parallel, each with $R_c(t) = e^{-0.002t}$ (MTTF = 500 h).
- Subsystem C: a single component with $R_c(t) = e^{-0.0005t}$ (MTTF = 2000 h).

The subsystems are in series with each other.

**Step 1 — Subsystem A (series):**

$$R_A(t) = e^{-0.001t} \cdot e^{-0.001t} = e^{-0.002t}.$$

**Step 2 — Subsystem B (parallel):**

$$R_B(t) = 1 - (1 - e^{-0.002t})^2 = 2e^{-0.002t} - e^{-0.004t}.$$

**Step 3 — System reliability:**

$$R_S(t) = R_A(t)\, R_B(t)\, R_C(t) = e^{-0.002t}\,(2e^{-0.002t} - e^{-0.004t})\,e^{-0.0005t}.$$

$$= 2e^{-0.0045t} - e^{-0.0065t}.$$

**Step 4 — Reliability at t = 1000 h:**

$$R_S(1000) = 2e^{-4.5} - e^{-6.5} \approx 2(0.0111) - 0.0015 \approx 0.0207.$$

So the system has only about 2% probability of surviving 1000 hours, despite each individual component having high reliability. This illustrates how series configurations multiply failure probabilities.

**Step 5 — MTTF of the system:** Since $R_S(t) = 2e^{-0.0045t} - e^{-0.0065t}$ is a mixture of exponentials, the MTTF is

$$\text{MTTF}_S = \frac{2}{0.0045} - \frac{1}{0.0065} \approx 444.4 - 153.8 \approx 290.6 \text{ hours}.$$

## Comparison of probability distributions

| Distribution | Hazard shape | Typical use | Parameters |
|---|---|---|---|
| Exponential | Constant | Electronic components, random failures | $\lambda$ |
| Weibull | Monotonic (any shape) | General purpose, wear-out, infant mortality | $\beta, \eta$ |
| Lognormal | Increases then decreases | Mechanical failures, maintenance | $\mu, \sigma$ |
| Gamma | Increases from 0 | Time to k-th failure | $k, \theta$ |
| Normal | N/A (symmetric) | Wear-out phase (approx.) | $\mu, \sigma$ |

The **bathtub curve** describes the typical failure rate over a component's life: high infant mortality (decreasing hazard, $\beta<1$), low constant random failures (exponential), and increasing wear-out ($\beta>1$). Burn-in and preventive maintenance target the first and third phases respectively.

## Reliability growth and software reliability

For software, reliability grows as bugs are found and fixed. The **Non-Homogeneous Poisson Process (NHPP)** models this: the failure intensity $\lambda(t)$ decreases over time as testing progresses.

The **Goel-Okumoto model** assumes an exponential decay of failure intensity:

$$\lambda(t) = \lambda_0 e^{-\beta t}$$

where $\lambda_0$ is the initial failure intensity and $\beta$ is the decay rate. The expected number of failures by time $t$ is

$$E[N(t)] = \frac{\lambda_0}{\beta}(1 - e^{-\beta t}).$$

The **Musa-Okumoto model** uses a logarithmic Poisson process, which better fits empirical data for many systems. These models support reliability demonstration testing and release decisions: "how much more testing is needed to reach a target failure rate?"

## Exercises

1. A component has Weibull reliability $R(t) = \exp(-(t/\eta)^\beta)$ with $\beta=2$, $\eta=1000$ h. Compute the hazard rate at $t=500$ h and interpret its meaning.

2. A system consists of 3 components in series, each with availability $A=0.99$. What is the system availability? If each component has MTTR = 4 hours, what is each component's MTBF?

3. For the parallel subsystem in the worked example, verify that $R_B(0)=1$ and that $R_B(t)\to 0$ as $t\to\infty$. Explain why.

4. A repairable system has MTBF = 2000 h and MTTR = 10 h. What is its steady-state availability? Express it in "nines".

5. Two redundant components each have $R=0.9$ at time $t$. What is the system reliability if they are in parallel? In series?

## Further reading

- Rausand & Hoyland, *System Reliability Theory: Models, Statistical Methods, and Applications* (Wiley, 2nd ed. 2004).
- Modarres, Kaminskiy & Krivtsov, *Reliability Engineering and Risk Analysis* (CRC Press, 2017).
- O'Connor & Kleyner, *Practical Reliability Engineering* (Wiley, 5th ed. 2012).
- Avizienis et al., "Basic Concepts and Taxonomy of Dependable and Secure Computing," *IEEE Trans. Dependable and Secure Computing* 1(1), 2004.

## Importance measures

For a coherent system (one whose structure function is monotone in component states), **Birnbaum importance** measures the sensitivity of system reliability to component $i$:

$$I_B^{(i)} = \frac{\partial R_S}{\partial R_i} = R_S(R_i = 1) - R_S(R_i = 0).$$

A component is critical at time $t$ if it is the sole working path; Birnbaum importance captures marginal contribution.

**Structural importance** measures the probability that component $i$ is critical over its lifetime:

$$I_S^{(i)} = \frac{1}{n}\sum_{x \in \{0,1\}^{n-1}} [\phi(1_i, x) - \phi(0_i, x)]$$

where $\phi$ is the structure function. Structural importance is time-independent and reflects topology alone.

**Criticality importance** combines Birnbaum and structural importance weighted by component reliability:

$$I_C^{(i)} = I_B^{(i)} \cdot R_i \cdot I_S^{(i)}.$$

Importance measures guide maintenance prioritization and spare-parts stocking: the component whose failure most reduces system reliability deserves the most attention.

## Markov models of dependability

### Continuous-time Markov chains (CTMCs)

Many reliability systems are modeled as CTMCs. The canonical example is a single repairable component with states \{up, down\} and transition rates $\lambda$ (failure) and $\mu$ (repair). The generator matrix is

$$Q = \begin{pmatrix} -\lambda & \lambda \\ \mu & -\mu \end{pmatrix}$$

Stationary probabilities $\pi$ satisfy $\pi Q = 0$, $\sum \pi_i = 1$, yielding $\pi_{\text{up}} = \mu/(\lambda+\mu)$ — the availability formula derived earlier.

### Standby redundancy as a Markov chain

For a 2-component standby system with perfect switching, states are the number of working components {2, 1, 0} and repair rates. If failed components are repaired at rate $\mu$ each, transitions from state $k$ go to $k-1$ at rate $k\lambda$ (any of $k$ working components fails) and to $k+1$ at rate $(n-k)\mu$ (any failed component is repaired). The steady-state unavailability can be computed by solving the balance equations.

### Semi-Markov and phase-type distributions

When sojourn times are not exponential, **phase-type distributions** approximate general distributions by mixtures of exponential phases. This allows Markovian analysis of systems with deterministic repair times or Erlang-distributed failures—a standard technique in performance and dependability modeling tools.

## Maintenance and renewal theory

### Preventive vs. corrective maintenance

- **Corrective maintenance**: repair after failure. Cost-effective for cheap components; unacceptable when downtime is costly.
- **Preventive maintenance**: scheduled replacement/inspection before failure. Optimal interval balances maintenance cost against failure cost.

The **age-based replacement policy** replaces a component at age $T_p$ or on failure, whichever first. For a Weibull hazard with $\beta>1$, there is an optimal $T_p$ minimizing long-run cost per unit time:

$$C(T_p) = \frac{c_p R(T_p) + c_f F(T_p)}{\int_0^{T_p} R(t)\,dt}.$$

### Renewal theory

Repairable systems with perfect repair are **renewal processes**: inter-failure times are i.i.d. The renewal function $M(t) = E[N(t)]$ counts expected renewals by time $t$. For exponential inter-arrival times, $M(t) = \lambda t$ (Poisson process); for general distributions, $M(t) \approx t/\text{MTBF} + \sigma^2/(2\mu^2) - 1/2$ asymptotically (elementary renewal theorem refinements).

**Minimal repair** (as-bad-as-old) leads to a non-homogeneous Poisson process — appropriate for complex systems where repair restores only the failed part. The **as-good-as-new** (perfect repair) vs. **as-bad-as-old** (minimal repair) distinction is fundamental in maintenance modeling.

## Dependability vs. security

Dependability and security are related but distinct:

| Property | Threat addressed | Failure mode |
|---|---|---|
| Reliability | Random faults | Accidental failures |
| Safety | Hazards | Harm to people/environment |
| Security | Adversarial attacks | Malicious compromise |
| Availability | All | Service interruption |

A secure system can be unreliable (attacks succeed probabilistically); a reliable system can be insecure (consistently exploitable). **Dependable-and-secure computing** (the Avizienis framework) treats both together: confidentiality, integrity, and availability are the security attributes paralleling reliability attributes.

## Quantitative dependability assessment workflow

1. **Define the mission**: operating time, environment, required confidence level.
2. **Identify failure modes**: FMEA-style enumeration of component and system failures.
3. **Assign failure models**: distribution, rate, and repair assumptions per mode.
4. **Build the reliability model**: RBD, fault tree, or Markov chain.
5. **Compute metrics**: reliability, availability, MTTF, unavailability contributions.
6. **Sensitivity analysis**: which components dominate system unavailability?
7. **Iterate**: add redundancy, improve repair, or change design.

This workflow is implemented in tools such as ReliaSoft BlockSim, Isograph FaultTree+, and SHERLOCK (NASA). The discipline is sometimes called **probabilistic risk assessment (PRA)** when applied to safety-critical systems.

## Dependability attributes in combination

Real systems must satisfy multiple dependability attributes simultaneously, and they can conflict:

- **Safety vs. availability**: a safety system may need to shut down (unavailable) to remain safe. The "fail-safe" vs. "fail-operational" distinction captures this: fail-safe systems default to a safe state (possibly unavailable), while fail-operational systems must continue operating even during failure.
- **Security vs. availability**: strict security controls (authentication, encryption) can reduce availability. Denial-of-service is an availability attack that exploits security mechanisms.
- **Maintainability vs. reliability**: more redundancy improves reliability but complicates maintenance (more components to diagnose and repair).

The Avizienis taxonomy provides a framework for reasoning about these trade-offs explicitly rather than treating them as afterthoughts.

## Compositional dependability

### Fault trees vs. reliability block diagrams

Two complementary modeling approaches:

- **Reliability Block Diagrams (RBDs)**: bottom-up, focus on success paths. Natural for availability/reliability calculations.
- **Fault Trees (FTs)**: top-down, focus on failure modes. Natural for safety analysis and identifying minimal cut sets.

Both can be converted to each other for moderate-size systems. Dynamic fault trees extend FTs with sequential dependencies (PAND gates, SPARE gates, functional dependencies).

### Dynamic reliability

Static RBDs assume component states are independent of time ordering. **Dynamic fault trees** capture sequences: e.g., "component A must fail before component B for the system to fail" (priority AND gate). These require Markov models or simulation rather than simple Boolean algebra.

### Petri nets and state machines

For complex systems, **Petri nets** model concurrent processes, synchronization, and resource sharing. Stochastic Petri nets assign probabilities to transitions, enabling dependability analysis of systems with intricate control flow—used in avionics, manufacturing, and embedded systems.

## Industry standards and certification

- **IEC 61709**: dependability management for equipment.
- **IEC 61025**: fault tree analysis standard.
- **MIL-HDBK-217**: military reliability prediction (largely superseded by FIDES and Telcordia SR-332 for modern electronics).
- **FIDES guide**: physics-of-failure reliability prediction for electronics.
- **Telcordia SR-332**: reliability prediction for telecom equipment.

Reliability prediction standards provide failure rate models based on component stress (temperature, voltage, humidity). They are increasingly supplemented by physics-of-failure models that predict degradation mechanisms directly.
