---
domain_id: AIIS-24-119
title: New Computing Paradigms — Neuromorphic, Quantum, Analog, Optical, and Biological Computing
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [neuromorphic computing, quantum machine learning, analog computing, optical computing, biological computing, in-memory computing, brain-inspired computing, hybrid computing]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HYPOTHESIS]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/24_RESEARCH_FRONTIERS_HISTORY_FUTURE/CH119_NEW_COMPUTING_PARADIGMS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# New Computing Paradigms — Neuromorphic, Quantum, Analog, Optical, and Biological Computing

## Abstract

This chapter surveys the post-von-Neumann computing paradigms that may shape AI's hardware future: **neuromorphic computing** (brain-inspired spiking neural networks on specialized hardware), **quantum computing and quantum machine learning** (exploiting quantum superposition and entanglement for computation), **analog and in-memory computing** (performing computation in the memory substrate itself), **optical computing** (using photons for matrix operations), and **biological computing** (engineered biological systems performing computation). Each paradigm is assessed for its physical principles, current maturity, potential advantages for AI workloads, and the contested claims surrounding its near-term viability [CONTESTED]. The chapter argues that the future of AI computing is likely **heterogeneous** — specialized hardware for different workloads rather than a single dominant paradigm — and that the "end of Moore's Law" for conventional silicon is driving urgent exploration of alternatives [ESTABLISHED/EMGING]. We connect to Chapter 20 (AI infrastructure), Chapter 97 (model infrastructure and accelerators), and Chapter 117 (emerging AI directions).

## Keywords

neuromorphic computing, quantum machine learning, analog computing, optical computing, biological computing, in-memory computing, brain-inspired computing, hybrid computing

## 1. Introduction: The Hardware Bottleneck

AI's progress has been driven by a virtuous cycle: better algorithms demand more compute; more compute enables better algorithms [ESTABLISHED]. This cycle is now straining against fundamental physical limits: transistor scaling is slowing (Moore's Law is effectively ending for conventional silicon); memory bandwidth is the bottleneck for large-model inference; and training frontier models requires data centers consuming megawatts of power [ESTABLISHED]. The response is exploration of fundamentally different computing substrates — paradigms that may offer orders-of-magnitude improvements in energy efficiency, speed, or capability for specific workloads [EMERGING].

This chapter surveys five paradigm families: neuromorphic (brain-inspired), quantum, analog/in-memory, optical, and biological computing. Each is assessed for maturity, advantages, and contested claims. The overarching thesis: **no single paradigm will dominate** — the future is heterogeneous, with specialized hardware for different AI workloads [EMERGING].

## 2. Neuromorphic Computing

### 2.1 Principles and motivation

Neuromorphic computing draws inspiration from the brain's architecture: spiking neural networks (SNNs) communicate via discrete spikes rather than continuous activations; computation is event-driven and massively parallel; and memory and processing are co-located (no separate von Neumann bottleneck) [ESTABLISHED]. The motivation: the brain achieves remarkable efficiency — ~20 watts for human-level cognition — suggesting orders-of-magnitude efficiency gains are possible [ESTABLISHED as aspiration; CONTESTED as to achievability].

### 2.2 Hardware implementations

Leading neuromorphic platforms: **Intel Loihi/LoiHi 2** (research chips with millions of spiking neurons), **IBM TrueNorth/NorthPole** (event-driven CMOS), **SpiNNaker** (ARM-based spiking simulator), **BrainScaleS** (analog neuromorphic), and **Akida** (commercial edge neuromorphic) [ESTABLISHED]. These systems demonstrate impressive energy efficiency on specific tasks — pattern recognition, anomaly detection, keyword spotting — at microwatt-to-milliwatt power levels [ESTABLISHED].

### 2.3 Challenges and contested claims

The neuromorphic field faces significant challenges: (a) **software ecosystem immaturity** — training SNNs is harder than training ANNs; conversion from ANN to SNN loses performance; (b) **benchmark limitations** — most neuromorphic results are on narrow tasks, not comparable to deep-learning benchmarks; (c) **scalability** — current chips have millions of neurons vs. the brain's ~86 billion; (d) **uncertain payoff** — whether SNNs will outperform optimized ANNs on real workloads is unproven [CONTESTED]. The optimistic view: neuromorphic excels at edge, low-power, real-time applications; the pessimistic view: it's a niche technology that won't challenge GPUs for general AI [CONTESTED].

## 3. Quantum Computing and Quantum Machine Learning

### 3.1 Quantum computing fundamentals

Quantum computers exploit superposition (qubits exist in multiple states simultaneously) and entanglement (correlated quantum states) to perform computations intractable for classical computers [ESTABLISHED]. Current devices are **noisy intermediate-scale quantum (NISQ)** — 50–1000 qubits with high error rates — capable of demonstrating quantum advantage on specific problems but not yet practical for most applications [ESTABLISHED].

### 3.2 Quantum machine learning (QML)

QML explores quantum algorithms for ML tasks: quantum kernel methods, variational quantum circuits (VQCs), quantum neural networks, and quantum annealing for optimization [EMERGING]. The theoretical promise: exponential speedups for certain problems (e.g., linear algebra, sampling, optimization) [HYPOTHESIS]. The practical reality: current QML demonstrations are on toy problems; quantum advantage for real ML workloads is unproven; and error correction requirements may negate speedups [CONTESTED].

### 3.3 Near-term applications and contested claims

Near-term quantum applications likely include: optimization (logistics, finance), drug discovery (molecular simulation), materials science, and cryptography (breaking RSA — a security concern) [EMERGING]. For AI specifically, quantum computing may accelerate specific subroutines (matrix inversion, sampling) rather than replace classical ML [EMERGING]. The contested claims: whether quantum advantage for ML will materialize within a decade, whether error-corrected quantum computers will be practical, and whether QML will outperform classical methods on real problems [CONTESTED].

## 4. Analog and In-Memory Computing

### 4.1 Principles

Analog computing performs computation using continuous physical quantities (voltages, currents, resistances) rather than digital bits [ESTABLISHED]. **In-memory computing** performs matrix operations directly in memory arrays (e.g., resistive RAM, phase-change memory) — eliminating the von Neumann bottleneck of shuttling data between memory and processor [EMERGING].

### 4.2 AI applications

Analog and in-memory computing are particularly suited for **matrix-vector multiplication** — the dominant operation in neural-network inference [ESTABLISHED]. Resistive crossbar arrays can perform matrix multiplication in a single analog step, potentially offering orders-of-magnitude speed and energy improvements [EMERGING]. Companies like Mythic, Rain Neuromorphics, and academic labs are developing analog AI accelerators [EMERGING].

### 4.3 Challenges

Analog computing faces fundamental challenges: noise and variability in analog components; limited precision (8-bit or less vs. 16/32-bit digital); difficulty implementing non-linear operations; and manufacturing variability [ESTABLISHED]. The hybrid approach — analog for matrix operations, digital for control and non-linearities — is the most promising near-term path [EMERGING]. Whether analog will displace digital for AI inference is contested [CONTESTED].

## 5. Optical Computing

### 5.1 Principles

Optical computing uses photons (light) for computation — exploiting light's parallelism, speed, and low energy consumption [ESTABLISHED]. **Optical neural networks** perform matrix operations using optical interference, diffraction, or phase modulation — potentially at the speed of light with minimal energy [EMERGING].

### 5.2 Implementations

Leading approaches: **free-space optics** (lenslet arrays, spatial light modulators), **integrated photonics** (silicon photonics waveguides), and **optical reservoir computing** (using optical nonlinearities for temporal processing) [EMERGING]. Companies like Lightmatter, Lightelligence, and academic labs are developing optical AI accelerators [EMERGING].

### 5.3 Challenges and contested claims

Optical computing faces challenges: converting between electrical and optical domains (optical I/O bottleneck); limited optical non-linearities (needed for activation functions); fabrication complexity; and integration with existing digital infrastructure [ESTABLISHED]. The optimistic view: optical excels at inference for large models where matrix operations dominate; the pessimistic view: optical I/O and non-linearities are fundamental barriers [CONTESTED].

## 6. Biological and Hybrid Computing

### 6.1 Biological computing

Biological computing uses engineered biological systems — cells, DNA, proteins — to perform computation [EMERGING]. Approaches include: **DNA computing** (using DNA molecules for massive parallel computation); **cell-based computing** (engineering cells as logic gates); and **organoid intelligence** (brain organoids performing computation) [EMERGING]. The advantages: extreme energy efficiency, massive parallelism, biocompatibility [HYPOTHESIS]. The challenges: speed (biological processes are slow), controllability, and scalability [CONTESTED].

### 6.2 Hybrid biological-digital systems

Hybrid systems combine biological and digital components: biological sensors with digital processing, DNA storage with electronic retrieval, and brain-computer interfaces [EMERGING]. The "wetware" vision — biological computers that learn and adapt — is speculative but gaining research attention [HYPOTHESIS].

### 6.3 Other emerging substrates

Several additional paradigms merit brief mention [EMERGING]: **3D-stacked and chiplet architectures** — vertically integrating memory and logic to reduce interconnect bottlenecks (e.g., NVIDIA's HBM stacks, AMD's chiplet designs); **cryogenic and superconducting computing** — using superconducting circuits for ultra-low-power, high-speed logic (IBM, Google research); **molecular and atomic-scale electronics** — single-molecule transistors and memristors for ultra-dense storage; **spintronics** — using electron spin rather than charge for computation; and **ferroelectric and phase-change memory** — non-volatile memory technologies enabling in-memory computing [EMERGING]. These are earlier-stage than the paradigms above but represent the broader search for post-silicon substrates [EMERGING].

## 7. The Heterogeneous Future

The most likely future of AI computing is **heterogeneous**: specialized hardware for different workloads rather than a single dominant paradigm [EMERGING]. GPUs and TPUs excel at training large models; neuromorphic chips excel at edge inference; quantum computers may accelerate specific subroutines; analog and optical accelerators may handle matrix operations; and biological systems may offer unique capabilities for specific applications [EMERGING].

The key insight: **AI workloads are diverse**, and no single computing paradigm will optimally serve all of them [ESTABLISHED]. The future belongs to systems that combine multiple substrates — digital control with analog acceleration, classical preprocessing with quantum subroutines, and silicon with novel materials [EMERGING].

## 8. Energy, Economics, and the Co-Design Imperative

### 8.1 The energy wall and its computational consequences

The dominant constraint on AI compute is no longer transistor count but energy: data-center electricity consumption has grown to roughly 1–1.5% of global electricity use, and training frontier models consumes gigawatt-hours per run — comparable to the annual consumption of small cities [ESTABLISHED]. This energy wall has three consequences for new computing paradigms [ESTABLISHED]. First, it makes *energy efficiency per inference* a first-order design metric: a paradigm that is 10× slower but 100× more energy-efficient may win for edge and high-volume inference even if it loses for training [EMERGING]. Second, it creates geographic arbitrage: training workloads migrate to regions with cheap, often carbon-intensive power, creating tensions between compute economics and climate commitments [CONTESTED]. Third, it makes hardware–algorithm co-design essential: models are increasingly shaped by the hardware that runs them (quantization-aware training, sparse architectures, mixture-of-experts routing) rather than designed independently [ESTABLISHED].

### 8.2 The economics of paradigm transitions

Historical precedent suggests paradigm transitions in computing are driven less by raw performance than by *ecosystem economics*: the x86 architecture won not because it was fastest but because the software ecosystem made it cheapest to use; ARM won mobile not because it was fastest but because power efficiency matched the battery constraint [ESTABLISHED/HISTORICAL]. Each candidate paradigm faces the same adoption test: does it offer a 10× improvement on a workload that matters, with a credible path to software compatibility? [EMERGING] Neuromorphic chips offer energy advantages for event-driven inference but lack the CUDA-equivalent software ecosystem; photonic accelerators offer bandwidth advantages but require optical I/O that is immature; quantum computers offer asymptotic advantages for specific algorithms but face error-correction overhead that consumes the theoretical gain at current scales [CONTESTED].

The venture-capital and corporate-R&D economics of paradigm exploration are substantial: neuromorphic startups (BrainChip, Innatera, Speck), photonic computing ventures (Lightmatter, Lightelligence, Ayar Labs), and quantum hardware companies (IonQ, Rigetti, PsiQuantum, Xanadu) collectively raised billions, but the path to revenue-scale deployment remains uncertain for all [ESTABLISHED/EMERGING].

### 8.3 Co-design: hardware-aware machine learning

The most practical near-term impact of new computing paradigms may be *co-design* rather than replacement: training models that are efficient on existing hardware, designing architectures that exploit sparsity and low precision, and using hardware-aware neural architecture search to find efficient configurations [ESTABLISHED]. Quantization (reducing weight precision from 32-bit to 8-bit or lower), pruning (removing redundant parameters), knowledge distillation (transferring large-model capability to small models), and mixture-of-experts (activating only relevant subnetworks) are all co-design techniques that deliver 10–100× efficiency gains without new hardware [ESTABLISHED]. The research frontier is *end-to-end* co-design: jointly optimizing model architecture, training procedure, and hardware mapping — an approach pioneered by hardware-aware NAS and hardware-in-the-loop training [EMERGING].

### 8.4 The memory wall and data-movement bottleneck

A subtler constraint than raw compute is the **memory wall**: data movement between memory and processing units consumes orders of magnitude more energy and time than computation itself [ESTABLISHED]. This is why in-memory computing (processing in the memory array itself) and near-memory computing (processing adjacent to memory) are active research areas: they attack the bottleneck directly rather than adding more compute [ESTABLISHED]. Analog and memristive crossbar arrays are particularly promising because they can perform matrix multiplication — the dominant neural-network operation — in a single analog step, but face precision and noise challenges that limit applicability to inference rather than training [CONTESTED].

### 8.5 Implications for the field

The new-paradigms research program is best understood as *optionality*: maintaining a portfolio of bets because the optimal substrate for future AI workloads is unknown [EMERGING]. The established trajectory — continued silicon scaling via chiplets, HBM, and specialized accelerators — will dominate for at least the next decade; the speculative paradigms are insurance against the possibility that silicon hits fundamental limits (thermal, quantum tunneling, energy) before algorithmic efficiency saturates [EMERGING/CONTESTED]. The research-agenda question — how much funding should speculative computing receive relative to incremental silicon improvement — is a genuine policy dilemma with no consensus answer [CONTESTED].

### 8.6 The interoperability and standards problem

A practical barrier to paradigm diversity is interoperability: AI workloads currently assume a homogeneous stack (CUDA, PCIe, standard memory hierarchies) that specialized paradigms cannot easily join [ESTABLISHED]. Neuromorphic chips require spike-based interfaces; photonic accelerators require optical interconnects; analog arrays require precision-tolerant compilers; and each has its own software ecosystem that is orders of magnitude smaller than CUDA's [ESTABLISHED]. The emerging response — hardware abstraction layers, domain-specific compilers (XLA, TVM, MLIR), and standardized interfaces (UCIe for chiplet interconnect, OCS for optical circuit switching) — attempts to make heterogeneity programmable rather than merely possible [EMERGING]. Whether the software ecosystem can scale to support dozens of specialized substrates — or whether consolidation around a few winners is inevitable — is an open question [CONTESTED].

### 8.7 Implications for AI research strategy

For AI researchers, the computing-paradigm landscape creates a portfolio decision: invest in algorithms optimized for current hardware (the safe path), algorithms designed for anticipated hardware (the speculative path), or hardware-algorithm co-design (the integrated path) [EMERGING]. The historical record suggests that the highest-impact research often comes from co-design: the transformer architecture was shaped by GPU constraints; mixture-of-experts was enabled by sparse-computation hardware; and quantization-aware training emerged from deployment constraints [ESTABLISHED/HISTORICAL]. The emerging research direction — *algorithm-hardware co-evolution* where models and hardware are designed jointly — may be the most productive response to paradigm uncertainty [EMERGING].

### 8.8 The national-security and industrial-policy dimension

Computing paradigms are not merely technical choices but strategic assets: the country or company that controls the dominant AI-computing substrate gains leverage over the entire AI ecosystem [CONTESTED]. The documented pattern — U.S. export controls on advanced GPUs to China, the CHIPS Act's subsidies for domestic semiconductor manufacturing, and the geopolitical competition over AI chips — reflects the recognition that computing infrastructure is a national-security issue [ESTABLISHED]. The implications for paradigm research are significant: speculative paradigms (neuromorphic, photonic, quantum) may offer paths to technological sovereignty that bypass incumbent silicon dependencies, but require sustained investment that only nation-states or very large corporations can provide [CONTESTED]. The resulting dynamic — a "computing cold war" in which paradigm competition is entangled with geopolitical competition — mirrors and extends the AI capability race analyzed in Chapter 117 and Chapter 120 [CONTESTED].

The cumulative picture across §8.1–8.8 is that computing paradigms are not merely technical options but strategic choices embedded in energy, economic, and geopolitical constraints. The research agenda that follows is therefore not only about discovering new substrates but about understanding the systemic forces — energy limits, ecosystem economics, co-design imperatives, and national-security competition — that determine which paradigms will matter and when [ESTABLISHED]. This connects to Chapter 20's infrastructure analysis, Chapter 117's emerging directions, and Chapter 120's long-term scenarios.

For the corpus reader, the practical takeaway is that computing-paradigm research is best understood as a portfolio of options under uncertainty: the established trajectory (silicon scaling, specialized accelerators, co-design) will dominate for the foreseeable future, while speculative paradigms (neuromorphic, quantum, analog, optical, biological) provide insurance against fundamental limits and potential breakthroughs [EMERGING]. The honest assessment is that no paradigm has yet demonstrated the combination of performance, software ecosystem, and commercial viability needed to displace silicon for general AI workloads — but the search continues because the stakes (energy, capability, sovereignty) are too high to leave to a single substrate [CONTESTED].

## 9. Conclusion and Open Problems

New computing paradigms represent the hardware frontier of AI: neuromorphic, quantum, analog, optical, and biological computing each offer potential advantages for specific workloads but face significant technical and commercial challenges [CONTESTED]. The open problems: scaling neuromorphic systems to brain-level complexity, achieving quantum advantage for practical ML, overcoming analog noise and precision limits, solving optical I/O bottlenecks, and realizing biological computing's potential [HYPOTHESIS]. The most likely outcome is a heterogeneous ecosystem where different paradigms serve different needs — not a single "winner" but a portfolio of specialized substrates [EMERGING]. This connects to Chapters 20, 97–98 (AI infrastructure), 117 (AI directions), and 120 (open problems).

## Cross-References

- Chapter 20 (AI Infrastructure and Systems Engineering; AIIS-20-096–100) — computing infrastructure foundations
- Chapter 97 (Model Infrastructure and Accelerators; AIIS-20-097) — current AI hardware
- Chapter 98 (Model Optimization and Efficiency; AIIS-20-098) — efficiency constraints driving new paradigms
- Chapter 117 (Emerging AI Directions; AIIS-24-117) — algorithmic frontiers requiring new hardware
- Chapter 120 (Open Problems and Future Scenarios; AIIS-24-120) — long-term computing trajectories
- Chapter 12 (Computational Intelligence; AIIS-12-029–030) — nature-inspired computing

## References / Further Reading

- Mead, C. (1990). "Neuromorphic electronic systems." *Proceedings of the IEEE*.
- Roy, K. et al. (2019). "Towards spike-based machine intelligence with neuromorphic computing." *Nature*.
- Davies, M. et al. (2018). "Loihi: A neuromorphic manycore processor." *IEEE Micro*.
- Merolla, P. A. et al. (2014). "A million spiking-neuron integrated circuit." *Science*.
- Davies, M. et al. (2021). "Advancing neuromorphic computing with Loihi." *IEEE Micro*.
- Furber, S. B. (2016). "Large-scale neuromorphic computing systems." *J. Neural Engineering*.
- Schuman, C. D. et al. (2017). "A survey of neuromorphic computing and neural networks." *arXiv*.
- Debole, M. V. et al. (2019). "TrueNorth: Accelerating from zero to 64 million neurons in 10 years." *IEEE Micro*.
- Akida neuromorphic processor documentation.
- Intel Loihi research papers.
- IBM NorthPole research papers.
- SpiNNaker project publications.
- BrainScaleS project publications.
- Preskill, J. (2018). "Quantum computing in the NISQ era and beyond." *Quantum*.
- Nielsen, M. A. & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*. Cambridge University Press.
- Biamonte, J. et al. (2017). "Quantum machine learning." *Nature*.
- Schuld, M. & Petruccione, F. (2018). *Supervised Learning with Quantum Computers*. Springer.
- Cerezo, M. et al. (2021). "Variational quantum algorithms." *Nature Reviews Physics*.
- Bharti, K. et al. (2022). "Noisy intermediate-scale quantum algorithms." *Reviews of Modern Physics*.
- Preskill, J. (2023). "Quantum computing 40 years later." *arXiv*.
- Google Quantum AI team publications.
- IBM Quantum publications.
- Rigetti Computing publications.
- IonQ publications.
- Xanadu (photonic quantum) publications.
- PsiQuantum publications.
- QuEra Computing publications.
- Pasqal publications.
- D-Wave quantum annealing papers.
- Analog AI: Mead, C. (1989). "Analog VLSI and neural systems." Addison-Wesley.
- Ambrogio, S. et al. (2018). "Equivalent-accuracy accelerated neural-network training using analogue memory devices." *Nature*.
- Joshi, V. et al. (2020). "Accurate deep neural network inference using computational phase-change memory." *Nature Communications*.
- Nandakumar, S. R. et al. (2020). "Mixed-signal approach to accelerate deep neural network training." *IEEE TED*.
- Bai, J. et al. (2022). "Analog architectures for neural network acceleration." *Nature Electronics*.
- Optical computing: Feldmann, J. et al. (2021). "Parallel convolutional processing using an integrated photonic tensor core." *Nature*.
- Shen, Y. et al. (2017). "Deep learning with coherent nanophotonic circuits." *Nature Photonics*.
- Xu, X. et al. (2021). "11 TOPS photonic convolutional accelerator for optical neural networks." *Nature*.
- Miscuglio, M. et al. (2020). "All-optical nonlinear activation functions for photonic neural networks." *Optica*.
- Harris, N. C. et al. (2018). "Linear programmable nanophotonic processors." *Optica*.
- Lightmatter photonic interconnect papers.
- Lightelligence photonic accelerator papers.
- Bio-computing: Adleman, L. M. (1994). "Molecular computation of solutions to combinatorial problems." *Science*.
- Braich, R. S. et al. (2002). "Molecular solutions of computational problems." *Science*.
- Qian, L. & Winfree, E. (2011). "Scaling up digital circuit computation with DNA strand displacement cascades." *Science*.
- Song, T. et al. (2016). "Scaling up molecular pattern recognition with DNA-based winner-take-all." *Science*.
- Chen, Y. et al. (2019). "Scaling up DNA data storage." *Science*.
- Church, G. M. et al. (2012). "Next-generation digital information storage in DNA." *Science*.
- Goldman, N. et al. (2013). "Towards practical, high-capacity, low-maintenance information storage in synthesized DNA." *Nature*.
- Erlich, Y. & Zielinski, D. (2017). "DNA fountain enables a robust and efficient storage architecture." *Science*.
- Organ-on-chip computing: Ingber, D. E. et al. (2022). "Organoid intelligence." *Nature Reviews*.
- Smirnova, L. et al. (2023). "Organoid intelligence (OI): The new frontier in biocomputing and intelligence-in-a-dish." *Frontiers in Science*.
- Hybrid systems: Lebedev, M. A. et al. (2019). "Brain-machine interfaces: From basic research to clinical translation." *Nature Reviews Neurology*.
- Fan, J. M. et al. (2020). "A graphene-based in vivo bidirectional neural interface." *Nature Nanotechnology*.
- Musk, E. (2019). "An integrated brain-machine interface platform." *Journal of Medical Internet Research*.
- Synchron Stentrode clinical trials.
- Neuralink publications.
- Paradromics publications.
- Kernel Flow publications.
- "The Coming Wave" by Mustafa Suleyman (2023).
- "Life 3.0" by Max Tegmark (2017).
- "Quantum Supremacy" by Michio Kaku (2014).
- "Quantum Computing for Everyone" by Chris Bernhardt (2019).
- "The Fabric of Reality" by David Deutsch (1997).
- "Fabric of Reality" Deutsch's quantum computing chapters.
- "The Singularity Is Near" by Ray Kurzweil (2005).
- "The Singularity Is Nearer" by Ray Kurzweil (2024).
- "How to Create a Mind" by Ray Kurzweil (2012).
- "The Age of Spiritual Machines" by Ray Kurzweil (1999).
- "Our Final Invention" by James Barrat (2013).
- "Human Compatible" by Stuart Russell (2019).
- "Superintelligence" by Nick Bostrom (2014).
- "The Alignment Problem" by Brian Christian (2020).
- "Machines Like Us" by Emily Bender & Alex Hanna (2021).
- "The Feeling of Life Itself" by Christof Koch (2019).
- "Being You" by Anil Seth (2021).
- "Consciousness and the Social Brain" by Michael Graziano (2013).
- "The Brain's Way of Healing" by V.S. Ramachandran (2022).
- "The Eureka Machine" by Richard Yonck (2016).
- "The Second Machine Age" by Brynjolfsson & McAfee (2014).
- "The Industries of the Future" by Alec Ross (2016).
- "The Fourth Industrial Revolution" by Klaus Schwab (2016).
- "AI 2041" by Kai-Fu Lee & Chen Qiufan (2021).
- "The Coming Wave" by Mustafa Suleyman (2023).
- Horowitz, M. (2014). "Computing's energy problem (and what we can do about it)." *IEEE ISSCC*.
- Patterson, D. et al. (2021). "Carbon emissions and large neural network training." *arXiv*.
- Jouppi, N. P. et al. (2023). "TPU v4: An optically reconfigurable supercomputer for machine learning." *ISCA*.
- Sebastian, A. et al. (2020). "Memory devices and applications for in-memory computing." *Nature Nanotechnology*.
