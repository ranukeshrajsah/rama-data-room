---
id: em-008
title: "Probabilistic and Stochastic Computing"
domain: "Emerging Computation"
subdomain: "Unconventional Computing"
abstract: "Probabilistic and stochastic computing: computation with randomness, stochastic logic, probabilistic bits (p-bits), Boltzmann machines, and computing paradigms that embrace uncertainty."
keywords: ["probabilistic computing", "stochastic computing", "p-bit", "stochastic logic", "Boltzmann machine", "probabilistic bits", "unconventional computing"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Gaines, 'Stochastic computing systems' (1969)."
  - "Camsari et al., 'Stochastic p-bits for invertible logic' (2017)."
  - "Ackley, Hinton & Sejnowski, 'A learning algorithm for Boltzmann machines' (1985)."
verification_status: "unverified_draft"
evidence_class: "experimentally_demonstrated"
related: ["em-002", "em-009", "em-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/42_EMERGING_COMPUTATION/08_probabilistic_stochastic_computing.md
document_type: document
last_reviewed: 2026-11-25
---

# Probabilistic and Stochastic Computing

## 1. Stochastic Computing

### 1.1 Principle

Stochastic computing represents values as probabilities:

- **Bit streams**: Random sequences with desired probability.
- **Operations**: Simple logic gates implement arithmetic.
- **Parallelism**: Many bit streams processed simultaneously.

### 1.2 Operations

- **Multiplication**: AND gate.
- **Addition**: MUX gate.
- **Complement**: NOT gate.

### 1.3 Advantages

- **Fault tolerance**: Errors average out.
- **Low power**: Simple circuits.
- **Area efficiency**: Few gates.

### 1.4 Disadvantages

- **Speed**: Requires many bits for precision.
- **Latency**: Statistical convergence.
- **Correlation**: Hard to control correlations.

## 2. Probabilistic Bits (p-bits)

### 2.1 Definition

p-bit is a probabilistic binary unit:

```
m = tanh(I₀) * random fluctuation
```

- **Input**: Control current I₀.
- **Output**: 0 or 1 probabilistically.
- **Correlation**: Multiple p-bits can correlate.

### 2.2 Implementations

- **CMOS**: Standard transistors.
- **Spintronics**: Magnetic tunnel junctions.
- **Superconducting**: Josephson junctions.

### 2.3 Applications

- **Boltzmann machines**: Probabilistic neural networks.
- **Optimization**: Combinatorial optimization.
- **Sampling**: Probabilistic sampling.
- **Machine learning**: Stochastic neural networks.

## 3. Boltzmann Machines

### 3.1 Architecture

- **Visible units**: Input/output.
- **Hidden units**: Latent variables.
- **Energy function**: E = -Σwᵢⱼsᵢsⱼ - Σbᵢsᵢ.

### 3.2 Learning

- **Contrastive divergence**: Approximate maximum likelihood.
- **Simulated annealing**: Thermal annealing.

### 3.3 Restricted Boltzmann Machines (RBM)

- **Bipartite**: No hidden-hidden connections.
- **Efficient**: Tractable inference.

## 4. Applications

- **Optimization**: Combinatorial problems.
- **Machine learning**: Boltzmann machines, RBMs.
- **Cryptography**: Probabilistic encryption.
- **Sensor fusion**: Probabilistic fusion.

## 5. Challenges

- **Precision**: Statistical precision requires many samples.
- **Scalability**: Large networks difficult.
- **Training**: Learning algorithms complex.
- **Hardware**: Specialized hardware needed.

## 6. State-of-the-Art

- **Toshiba**: p-bit research.
- **Purdue**: p-bit circuits.
- **HRL**: Probabilistic computing.

## 7. Summary

Probabilistic and stochastic computing embrace randomness for computation, using bit streams, p-bits, and Boltzmann machines. Stochastic computing offers fault tolerance and low power but requires many samples for precision. p-bits provide probabilistic binary units for Boltzmann machines and optimization. Challenges include precision, scalability, training, and hardware. Probabilistic computing represents a promising direction for energy-efficient, fault-tolerant computation.

## 8. Stochastic Computing: Formal Foundations

### 8.1 Representation

In stochastic computing (SC), a real number $x \in [0,1]$ is represented not by binary bits but by a *Bernoulli process*: a random bit stream $X_1, X_2, \ldots$ where $P(X_i = 1) = x$. The value is the *probability* of a 1, estimated by the observed frequency.

This representation has remarkable properties for hardware:

- **Multiplication = AND**: for independent streams with $P(A=1) = x$, $P(B=1) = y$, the AND output has $P(A \wedge B = 1) = xy$ — multiplication by a single gate.
- **Addition = MUX**: a multiplexer selecting $A$ with probability $p$ and $B$ with probability $1-p$ yields $P(out=1) = p x_A + (1-p) x_B$ — scaled addition with one gate.
- **Complement = NOT**: inverting a stream maps $x \to 1-x$ exactly.

Arithmetic that requires multi-bit adders and multipliers in binary collapses to a handful of gates in SC — at the cost of needing many stream bits to converge.

### 8.2 Precision and convergence

The estimate $\hat{x} = \frac{1}{N}\sum_i X_i$ has standard error $\sigma = \sqrt{x(1-x)/N}$. For 8-bit-equivalent precision ($\sigma \approx 1/256$), need $N \approx 65,536$ bits; for 4-bit precision, $N \approx 256$ bits. This is the central trade-off: SC trades *time* (stream length) for *area* (gate count). For error-tolerant applications (signal processing, ML inference), 4–8 bit precision suffices, making SC competitive — a 2005-era study showed SC could be 10–100× more area-efficient for DSP kernels.

### 8.3 Correlation problem

SC's Achilles heel: outputs of logic gates on correlated inputs are correlated, breaking the independence assumption that makes AND=mul and MUX=add work exactly. Managing correlation — via stream decorrelation, randomization, or careful circuit design — is an active design problem. Uncontrolled correlation causes systematic computation error that does not average out.

## 9. Probabilistic Bits (p-bits)

### 9.1 Definition and math

A p-bit (probabilistic bit) is a stochastic binary unit whose output probability is a tunable function of an input "bias" $I_0$:

$$m = \tanh(I_0) \cdot \xi, \qquad s = \begin{cases} 1 & \text{w.p. } (1+m)/2 \\ -1 & \text{w.p. } (1-m)/2 \end{cases}$$

where $\xi$ is a random fluctuation. The output $s \in \{-1, +1\}$ is a Bernoulli variable with mean $\tanh(I_0)$ — a sigmoid nonlinearity on a binary output. This is exactly the activation function of a Boltzmann machine neuron, implemented in *hardware* rather than software.

### 9.2 Physical implementations

- **CMOS p-bits**: a comparator or latch driven by a tunable noise source; the noise amplitude and bias set the output probability. Demonstrated in standard CMOS.
- **MTJ p-bits**: a superparamagnetic magnetic tunnel junction fluctuates between states; a small input current biases the fluctuation. Ultra-low energy (~fJ per flip), natural randomness.
- **Superconducting p-bits**: Josephson junctions with thermal or quantum noise provide fast, low-noise randomness.

### 9.3 Why p-bits matter

p-bits make *probabilistic inference physical*: a Boltzmann machine's Gibbs sampling — iteratively sampling each neuron conditioned on its neighbors — maps directly onto a network of p-bits with weighted connections. The hardware runs the sampling loop in real time without a clock, at energies approaching the Landauer limit for the stochastic operation. Camsari, Datta and colleagues demonstrated p-bit circuits for invertible logic and Boltzmann-machine sampling, arguing they could outperform digital implementations for probabilistic workloads by orders of magnitude in energy.

## 10. Boltzmann Machines and Stochastic Neural Networks

### 10.1 Energy-based formulation

A Boltzmann machine is an undirected graphical model over binary spins $s_i \in \{-1, +1\}$ with energy

$$E(\mathbf{s}) = -\sum_{i<j} w_{ij} s_i s_j - \sum_i b_i s_i.$$

The probability of configuration $\mathbf{s}$ at temperature $T$ is the Boltzmann distribution $P(\mathbf{s}) \propto e^{-E(\mathbf{s})/kT}$. Learning adjusts $w_{ij}, b_i$ to make data configurations probable.

### 10.2 Restricted Boltzmann Machines (RBMs)

The RBM restricts connections to a bipartite graph — visible units $v$ connected only to hidden units $h$, no within-layer links. This makes inference tractable: hidden units are conditionally independent given visible units, enabling exact computation of conditional probabilities and efficient contrastive-divergence training. RBMs were historically important as building blocks of deep belief networks and remain relevant in generative modeling.

### 10.3 Stochastic gradient and sampling

Training Boltzmann machines requires estimating expectations under the model distribution — intractable for large networks. Solutions:

- **Contrastive divergence**: approximate with a few steps of Gibbs sampling from the data distribution.
- **Persistent contrastive divergence**: maintain a "fantasy particle" chain across updates.
- **Simulated annealing**: cool temperature during sampling to escape local minima.
- **Wang-Landau / parallel tempering**: advanced MCMC for rugged energy landscapes.

### 10.4 Modern descendants

Energy-based models persist in modern ML: score-based generative models (diffusion models) can be viewed as learning energy gradients; Hopfield networks (classical and modern continuous versions) are Boltzmann machines with specific weight structures. The p-bit hardware angle connects to *thermodynamic computing* — using physical systems that naturally sample Boltzmann distributions to perform inference.

## 11. Comparison of Computing Paradigms

| Paradigm | Information carrier | Determinism | Energy/op | Precision | Best use |
|---|---|---|---|---|---|
| Boolean/digital | Bits | Exact | ~pJ | Arbitrary | General purpose |
| Stochastic computing | Bit streams | Probabilistic | ~fJ–pJ | ~4–8 bits | DSP, error-tolerant ML |
| p-bit networks | Probabilistic bits | Inherently random | ~fJ | Statistical | Boltzmann sampling, opt. |
| Boltzmann machines | Spin configurations | Probabilistic | n/a (algorithmic) | Statistical | Generative modeling |
| Quantum annealing | Qubits | Probabilistic | ~µJ/control | Statistical | Optimization |

## 12. Applications

- **Combinatorial optimization**: Ising/QUBO formulations map optimization problems to Boltzmann-machine ground states; p-bit networks and quantum annealers both attack this.
- **Probabilistic ML inference**: RBMs, deep belief nets, and energy-based models benefit from hardware that natively samples.
- **Sensor fusion**: probabilistic graphical models (e.g., Kalman filters, Bayesian networks) map naturally to stochastic hardware.
- **Cryptography**: true random number generation and probabilistic encryption primitives.
- **Error-tolerant computing**: SC's graceful degradation suits approximate computing and neural-network inference.

## 13. Challenges

1. **Precision**: statistical methods need many samples; real-time constraints limit achievable precision.
2. **Correlation control**: SC and p-bit networks are sensitive to unintended correlations.
3. **Scalability**: large Boltzmann machines have intractable partition functions; hardware doesn't fix the math.
4. **Training complexity**: contrastive divergence and variants are approximate; convergence is finicky.
5. **Hardware maturity**: p-bits and stochastic circuits are research-stage; no commercial probabilistic processor exists.
6. **Verification**: probabilistic outputs resist conventional testing; correctness is statistical.

## 14. Exercises

1. Derive the AND-gate multiplication rule for stochastic bit streams: show $P(A \wedge B = 1) = P(A=1)P(B=1)$ for independent streams and compute the variance of the product estimate after $N$ bits.
2. Compute the stream length $N$ needed for 8-bit precision in SC; compare the area of an SC multiplier vs. an 8-bit binary multiplier.
3. For a p-bit with bias $I_0 = 2$, compute the output probabilities $P(s=\pm1)$ and the expected value $\langle s \rangle$.
4. Implement a small RBM in software: write the energy function, derive conditional probabilities $P(h_j=1|v)$ and $P(v_i=1|h)$, and run one contrastive-divergence step.
5. Analyze correlation in SC: give an example where AND-ing two copies of the same stream gives $x^2$ instead of $x \cdot x$ correctly, and explain when independence fails.
6. Map a 3-SAT instance to an Ising Hamiltonian; identify the coupling terms and ground-state energy of a satisfying assignment.
7. Compare energy per inference for a digital vs. p-bit Boltzmann machine on a 100-unit network; identify where p-bits win and lose.
8. Research and summarize one experimental p-bit demonstration (e.g., Camsari et al. or a spintronic p-bit); describe the device, the demonstrated function, and measured energy.

## 15. Further Reading

- Gaines, "Stochastic computing systems," in *Advances in Information Systems Science* (1969).
- Ackley, Hinton & Sejnowski, "A learning algorithm for Boltzmann machines," *Cognitive Science* 9, 147–169 (1985).
- Camsari, Faria, Sutton, Datta, "Stochastic p-bits for invertible logic," *Physical Review Applied* 10, 034016 (2018).
- Borders et al., "Integer factorization using stochastic magnetic tunnel junctions," *Nature* 573, 390–393 (2019).
- Aadit et al., "Massively parallel probabilistic computing with sparse Ising machines," *Nature Electronics* (2022).

## 16. Stochastic Computing: Deeper Analysis

### 16.1 The arithmetic collapse

Stochastic computing's power is that it replaces arithmetic circuits with logic gates. Consider multiplication of two 8-bit numbers $a, b \in [0,1]$: a binary multiplier requires ~O(n²) gates and multiple pipeline stages. In SC, an AND gate computes the product of the *probabilities* — one gate, one clock cycle of stream length. The price is precision: an 8-bit binary result is exact; an SC result with $N = 65{,}536$ stream bits has standard error $\sigma \approx 1/256$, matching 8-bit precision *statistically*.

This is a profound trade: SC spends *time* (stream length) to save *space* (gate count). For applications where area is scarce and time is abundant — sensor fusion at the edge, approximate neural inference, error-tolerant control — SC wins. For latency-critical or precision-critical tasks, binary wins.

### 16.2 Worked example: SC multiply-accumulate

Compute $y = a \cdot x + b \cdot z$ where $a = 0.7$, $b = 0.3$ are fixed weights and $x, z$ are inputs, using SC:

1. Represent $x$ as stream with $P(X=1) = x$; same for $z$.
2. AND $X$ with a stream of probability $a$ → $P = a \cdot x$.
3. AND $Z$ with a stream of probability $b$ → $P = b \cdot z$.
4. MUX the two outputs with selection probability proportional to... actually for exact sum need scaled addition: MUX with prob $p$ selects first, giving $p \cdot ax + (1-p) \cdot bz$.

For $y = ax + bz$ directly (unscaled), use an OR-with-correction or a more complex gate network — SC addition of two probabilities requires care to avoid exceeding 1. The standard approach: compute each product, then add via a scaled MUX and rescale the interpretation.

The entire MAC uses ~3 gates vs. ~50+ for an 8-bit binary MAC — a ~15× area reduction, at the cost of needing ~256–65,536 stream bits for precision.

### 16.3 Correlation management

SC's correlation problem deserves formal treatment. If two input streams are *identical* (same random bits), AND-ing them gives $x^2$ not $x \cdot x$ — the operation computes a different function. If streams are *complementary* (one is the other's NOT), AND gives 0 always. Independent streams give correct multiplication.

Managing correlation requires:

- **Independent RNGs** per stream (costly in area).
- **Stream decorrelation** via different seeds or phases.
- **Deterministic bit patterns** (e.g., counter-based streams) that are uncorrelated by construction.
- **Error-feedback** to correct systematic bias.

This is why SC has not replaced binary computing despite its elegance — correlation control is hard in practice.

## 17. p-bits: Device Physics and Circuit Design

### 17.1 The stochastic neuron's math

A p-bit's behavior is described by a stochastic differential equation:

$$\tau_m \frac{dm}{dt} = -m + \tanh\left(\frac{I_0}{I_c}\right) + \sigma \xi(t)$$

where $m$ is the magnetization (or equivalent state variable), $\tau_m$ the relaxation time, $I_0$ the input current, and $\xi(t)$ thermal noise. The output is a random telegraph signal switching between ±1 with probability set by $\tanh(I_0/I_c)$.

For MTJ-based p-bits, the magnetization fluctuates superparamagnetrically — thermal energy $kT$ is comparable to the anisotropy barrier $KV$, so the device randomly switches states. A small bias current tilts the energy landscape, shifting the switching probability — exactly the sigmoid nonlinearity needed for Boltzmann sampling.

### 17.2 Energy advantage

A digital p-bit emulation requires an LFSR or TRNG + comparator + registers — ~100s of transistors and ~pJ per flip. A physical MTJ p-bit uses a single nanoscale device flipping at thermal rates — ~fJ per flip, ~1000× less energy. For Boltzmann machines requiring billions of sampling steps, this energy advantage is the entire pitch.

## 18. Boltzmann Machines: Learning and Inference

### 18.1 Contrastive divergence details

Training a Boltzmann machine minimizes the difference between data statistics and model statistics:

$$\Delta w_{ij} \propto \langle s_i s_j \rangle_{data} - \langle s_i s_j \rangle_{model}$$

Contrastive divergence approximates the model expectation with $k$ steps of Gibbs sampling starting from data — $k=1$ (CD-1) often suffices in practice. Persistent CD maintains a fantasy particle across updates for lower-variance gradients.

### 18.2 Why Boltzmann machines fell out of favor — and returned

Boltzmann machines were eclipsed by backprop-trained networks in the 1990s–2000s because:

- **Partition function intractability**: exact likelihood requires summing over $2^N$ states.
- **Slow mixing**: Gibbs sampling on loopy graphs mixes slowly near phase transitions.
- **Shallow architectures**: deep belief nets helped, but backprop ultimately won.

They returned because:

- **Energy-based interpretation**: modern score-based models (diffusion) and energy-based GANs revived the framework.
- **Hardware motivation**: p-bits and probabilistic circuits make Boltzmann sampling physical, bypassing the software sampling bottleneck.
- **Optimization connection**: Ising machines (quantum and classical) use Boltzmann-machine formulations for combinatorial optimization.

## 19. Applications: Where Probabilistic Computing Wins

| Application | Why probabilistic helps | Maturity |
|---|---|---|
| Combinatorial optimization (MaxCut, QUBO) | Boltzmann/Ising sampling finds good solutions | Research–early commercial |
| Probabilistic inference (Bayesian nets) | Native probabilistic representation | Academic |
| Error-tolerant DSP | SC's statistical averaging tolerates noise | Research |
| Neural network inference | Approximate computing sufficient | Research |
| Cryptographic randomness | True entropy source | Commercial (TRNGs) |
| Sensor fusion | Probabilistic graphical models | Mature (software) |

The pattern: probabilistic computing wins where the *problem itself is probabilistic* — optimization, inference, sampling — not where determinism is required.

## 20. Challenges: A Critical Assessment

1. **Precision ceiling**: statistical methods need $O(1/\epsilon^2)$ samples for $\epsilon$ precision — fundamentally slower convergence than digital.
2. **Correlation is the killer**: uncontrolled correlations in SC and p-bit networks cause systematic errors that don't average out.
3. **Training remains hard**: even with hardware sampling, learning Boltzmann machines involves intractable partition functions and slow mixing.
4. **Verification**: probabilistic outputs resist conventional testing; correctness is statistical, complicating validation.
5. **Ecosystem absence**: no compiler, no standard library, no "CUDA for probabilistic computing" — every deployment is bespoke.
6. **Niche vs. general**: probabilistic computing will likely remain a *specialized accelerator* for optimization and inference, not a general-purpose paradigm.

The honest assessment: probabilistic and stochastic computing are *demonstrated in research prototypes* and *commercially relevant only for true random number generation*; their broader promise depends on solving correlation, training, and ecosystem challenges that remain open.

## 21. True Random Number Generation: The One Commercial Success

Probabilistic computing's most commercially successful application is **true random number generation (TRNG)** — exploiting physical entropy sources (thermal noise, quantum tunneling, metastability) to generate genuinely random bits. TRNGs are:

- **Cryptographically essential**: key generation, nonces, and one-time pads require true randomness; pseudorandom generators are predictable.
- **Commercially deployed**: Intel's SGX/TDX include TRNG instructions; many IoT chips have hardware TRNGs; quantum random number generators (ID Quantique, etc.) are commercial products.
- **Energy-efficient**: a physical TRNG can generate bits at ~fJ per bit — orders of magnitude cheaper than algorithmic PRNGs for cryptographic use.

This is the one area where probabilistic computing has *already won* — not as a computing paradigm, but as a source of physical entropy that digital systems cannot efficiently replicate.

## 22. Ising Machines: The Optimization Connection

The most promising near-term application of probabilistic computing is **Ising machines** — hardware that finds ground states of Ising Hamiltonians:

$$H = -\sum_{i<j} J_{ij} s_i s_j - \sum_i h_i s_i, \quad s_i \in \{-1, +1\}$$

Many NP-hard problems (MaxCut, graph coloring, satisfiability, portfolio optimization) map to Ising ground-state finding. Ising machines use:

- **Quantum annealers** (D-Wave): quantum fluctuations explore the energy landscape.
- **CMOS Ising machines**: probabilistic bits or stochastic oscillators implement simulated annealing in hardware.
- **Optical Ising machines**: coherent optical networks with feedback implement Ising dynamics at light speed.
- **Memristive Ising machines**: crossbar arrays with device nonlinearity implement coupled oscillator dynamics.

The key advantage over classical solvers: Ising machines perform *parallel* stochastic search — millions of candidate states explored simultaneously — potentially finding good solutions faster than sequential branch-and-bound. Whether this translates to practical advantage for real-world optimization remains an open empirical question.

## 23. The Future of Probabilistic Computing

Probabilistic computing will likely evolve along three paths:

1. **Specialized accelerators**: p-bit networks and Ising machines for optimization and probabilistic inference — niches where stochastic hardware's parallelism and energy efficiency win.
2. **Hybrid systems**: probabilistic units integrated with digital logic — e.g., a GPU with p-bit coprocessors for sampling-intensive subroutines.
3. **Fundamental research**: thermodynamic computing, energy-based models, and the physics of computation continue to blur the line between hardware and algorithm.

The field's deepest contribution may not be a specific product but a *conceptual shift*: treating computation as a physical process governed by statistical mechanics, where randomness is a resource rather than a nuisance. This perspective — computation as physics, not just as logic — is the enduring legacy of probabilistic and stochastic computing research.

## 24. Exercises (continued)

9. Implement a p-bit network in software: simulate the stochastic differential equation and verify Boltzmann sampling on a small Ising model.
10. Design an Ising machine for MaxCut: map a graph to couplings $J_{ij}$, implement simulated annealing with p-bits, and compare solution quality to a classical solver.
11. Analyze the energy advantage of a physical TRNG vs. a software PRNG for cryptographic key generation; estimate energy per bit for each.
12. Research a commercial Ising machine (e.g., Toshiba's simulated bifurcation machine or a photonic Ising machine); report its demonstrated problem size and speedup vs. classical solvers.
13. Explain why Boltzmann machines require sampling and how contrastive divergence approximates the gradient; identify the sources of approximation error.
