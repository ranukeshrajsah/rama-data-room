---
domain_id: EV-XX-087
title: Artificial Life and Digital Evolution
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-frontb
keywords: [artificial life, digital organisms, Avida, Tierra, genetic algorithms, open-ended evolution, digital natural selection]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/21_EVOLUTIONARY_FRONTIERS/87_artificial_life_and_digital_evolution.md
document_type: document
last_reviewed: 2026-11-25
---

# Artificial Life and Digital Evolution

## Abstract

Artificial life (ALife) investigates living processes by constructing and analyzing artificial systems that exhibit lifelike behavior. Digital evolution — the application of Darwinian principles to self-replicating computer programs — is the most mature subfield, producing both methodological tools (evolutionary computation, genetic algorithms) and foundational insights into the generality of evolutionary dynamics. This chapter reviews the intellectual origins of ALife from von Neumann's self-replicating automata and Langton's cellular automata through to the landmark digital evolution systems Tierra (Ray 1991) and Avida (Adami and Brown 1994). It covers evolutionary algorithms and their applications, the dynamics of digital natural selection in self-replicating programs, the ongoing challenge of achieving open-ended (indefinitely innovative) evolution, and the construction of artificial ecosystems. It concludes with a comparative analysis of biological vs. digital evolution and an assessment of philosophical implications: whether digital evolution can inform biological theory, what it can and cannot tell us about the origin of life, and its role as a laboratory for testing evolutionary hypotheses that would be impractical to test in biological systems.

## Keywords

artificial life, digital evolution, Avida, Tierra, evolutionary computation, open-ended evolution

## 1. Foundations of Artificial Life

### 1.1 Intellectual origins

Artificial life emerged as a named field in the late 1980s, but its intellectual roots extend back to the earliest mathematical studies of self-replication. Von Neumann's (1948–1966, published posthumously 1966) theory of self-reproducing automata established that a machine capable of constructing its own copy requires a complete description of itself — a result that anticipated the genetic code by over a decade. Conway's Game of Life (1970) demonstrated that simple local rules could generate complex emergent behavior, while Langton (1986, 1990) formalized the concept of "computation in nature" and showed that cellular automata could achieve a critical balance between order and chaos — the "edge of chaos" hypothesis.

The ALife community coalesced around Christopher Langton's 1987 workshop at Los Alamos, producing the proceedings *Artificial Life* (Langton 1989) that defined the field. Key founding questions included: What is life? Can life-like processes arise in non-biological substrates? What are the necessary and sufficient conditions for open-ended evolution?

### 1.2 Categories of artificial life

Alife research is conventionally divided into three approaches (Langton 1989; Bedau 2003):

- **Soft ALife**: Digital simulations of biological processes — evolutionary algorithms, cellular automata, agent-based models. This is the dominant form and the focus of this chapter.
- **Hard ALife**: Physical robots and hardware implementations of life-like processes. Relevant to embodiment and the role of physical constraints in evolution.
- **Wet ALife**: Chemical systems, protocells, and synthetic biology approaches — life-like processes in chemistry. Largely overlaps with origin-of-life research.

### 1.3 Core assumptions and debates

ALife rests on the assumption that life is defined by process, not substrate — a functionalist view associated with later work on "life as a class of self-sustaining chemical systems" (Kauffman 1993; Ruiz-Mirazo et al. 2004). The strongest version of this claim — that digital evolution is genuinely evolutionary, not merely metaphorical — is supported by the observation that digital organisms undergo mutation, selection, drift, and adaptation under the same population-genetic formalism as biological organisms (Adami 2006).

Debates persist about whether ALife systems capture the essential features of biological evolution or whether they abstract away the chemical and physical constraints that define biological life [CONTESTED].

## 2. Digital Organisms and Digital Evolution Systems

### 2.1 Tierra

Thomas Ray's Tierra (Ray 1991) was the first major system to implement open-ended digital evolution. Tierra consists of a virtual computer with a memory space, a CPU executing a simple instruction set, and self-replicating programs competing for memory and CPU cycles. Each program is a sequence of instructions that must copy itself to reproduce; mutations (instruction substitutions, insertions, deletions) occur at a controlled rate during copying.

Key findings from Tierra:

- **Emergence of parasites**: Programs that could not self-replicate but could hijack the copying machinery of "hosts" emerged and proliferated — digital analogues of viruses and parasites.
- **Hyperparasitism and defense**: Hosts evolved defenses against parasites; parasites evolved countermeasures; hyperparasites exploited parasite machinery. This demonstrated that complex ecological interactions could emerge spontaneously.
- **Open-endedness**: Tierra produced sustained innovation over thousands of generations — new "species" (defined by size and genome) continued to emerge rather than converging on a fixed optimum.

Limitations: Tierra's "fitness" was memory allocation and CPU time — artificial criteria with no direct biological analogue. The evolution was open-ended in the sense of sustained innovation but bounded by the instruction set's expressive capacity.

### 2.2 Avida

The Avida system (Adami and Brown 1994; Ofria and Wilke 2004) refined digital evolution by implementing more realistic population genetics and computational tasks. Digital organisms in Avida are self-replicating computer programs that must perform logic operations on binary numbers to earn "fitness bonuses" — computational rewards that can be mapped onto real-world problems (e.g., cryptographic functions, optimization problems).

Key findings:

- **Evolution of complex computation**: Avida populations evolved to solve non-trivial computational tasks — including arithmetic operations and logic functions — through stepwise accumulation of beneficial mutations. Lenski et al. (2003) demonstrated that the evolution of complex functions requires "irreducible complexity" in the sense that intermediate steps provide no immediate benefit — evolution had to discover a sequence of individually neutral or slightly deleterious mutations that together conferred function.
- **Tradeoffs and constraints**: Avida demonstrated that the order of mutations matters; that epistasis (gene-gene interactions) can create fitness valleys that evolution must cross; and that mutational robustness and evolvability can be selected (Lenski et al. 2006).
- **Evolvability**: Wilke and Adami (1992) showed that evolution can increase evolvability — populations evolve to be better at evolving — a result with direct parallels to biological evolvability research.

Avida has become the standard testbed for theoretical population genetics, allowing precise manipulation of population size, mutation rate, recombination, and selection that would be impossible in biological systems.

### 2.3 Other digital evolution systems

- **Polyworld**: A 3D physics-based artificial life simulation where organisms evolve locomotion strategies in a physical environment (Yaeger 1994).
- **Critters**: An artificial ecosystem with trophic levels, predators, prey, and sexual reproduction (Weisberg and Beekman 2000).
- **Evita / EcoSim**: Agent-based models exploring ecological and evolutionary dynamics at scale.
- **MS2 phage model systems**: Early work on RNA virus populations in silico presaged the digital organism paradigm (Eigen et al. 1989).

### 2.4 Evolutionary robotics and embodied digital life

A related thread of soft ALife is evolutionary robotics, in which robot controllers (neural networks, genetic programs) evolve through simulated or physical environments rather than explicit fitness functions. Karl Sims' (1994) evolved virtual creatures demonstrated that complex locomotion strategies — swimming, walking, jumping — could emerge from selection on simple physics-based organisms. Later work (e.g., Bongard 2011; Cheney et al. 2018) showed that morphological evolution (co-evolving body plans and controllers) can produce novel solutions inaccessible to fixed-morphology systems. Embodiment introduces physical constraints — gravity, inertia, material limits — that channel evolution toward biologically plausible solutions, partially addressing the "too easy" critique that unconstrained digital evolution may produce solutions impossible in the physical world.

## 3. Evolutionary Algorithms and Evolutionary Computation

### 3.1 Genetic algorithms

Genetic algorithms (GAs) are optimization methods inspired by biological evolution: a population of candidate solutions undergoes selection (based on a fitness function), recombination (crossover), and mutation to iteratively improve solutions (Holland 1975; Goldberg 1989). GAs are used when the search space is too large for exhaustive search or when the fitness landscape is rugged.

Classical GA structure:

- **Representation**: Solutions encoded as bit strings, trees, or other structures.
- **Fitness function**: A scalar evaluation of solution quality.
- **Selection**: Tournament selection, roulette wheel, or rank-based selection.
- **Recombination**: Crossover operators that mix parental solutions.
- **Mutation**: Random perturbations that maintain diversity.

### 3.2 Evolutionary strategies and genetic programming

- **Evolutionary strategies (ES)**: Focus on mutation and selection without recombination; effective for continuous optimization (Rechenberg 1973; Schwefel 1977). Modern variants (CMA-ES) are state-of-the-art for many optimization problems.
- **Genetic programming (GP)**: Evolves computer programs or mathematical expressions to solve problems — used for symbolic regression, circuit design, and automated programming (Koza 1992; Poli et al. 2008).

### 3.3 Applications

Evolutionary computation is used in engineering (aerospace design, robotics), operations research (scheduling, routing), finance (portfolio optimization), and machine learning (neuroevolution, quality diversity algorithms). The "quality diversity" paradigm — maintaining diverse high-performing solutions rather than a single optimum — has proven valuable in robotics and game design (Mouret and Clune 2015). A related insight from ALife is that explicit fitness objectives can be counterproductive: novelty search and quality-diversity algorithms, which reward behavioral diversity rather than task performance, often discover solutions that fitness-driven evolution cannot reach (Lehman and Stanley 2011). This parallels biological evolution, where exploration of neutral networks and drift can access regions of phenotype space that direct selection would miss.

## 4. Digital Natural Selection

### 4.1 Formal equivalence with biological evolution

Digital evolution systems implement the same algorithmic core as biological evolution: variation, inheritance, selection. This has been formalized by Adami (2006) as a universal property of evolving systems — any system that exhibits heritable variation and differential reproductive success will evolve. Digital organisms thus serve as "model organisms" for testing evolutionary theory. Because digital evolution operates orders of magnitude faster than biological evolution — a digital organism can undergo millions of generations in hours — it permits experiments on evolutionary timescales that would require millennia in the lab or the field. This speed, combined with complete experimental control over population size, mutation rate, and environmental structure, makes digital evolution an unusually powerful laboratory for isolating the causal factors in evolutionary dynamics.

### 4.2 Key phenomena demonstrated in silico

- **Adaptation**: Digital organisms adapt to environmental challenges — e.g., evolving resistance to mutagens in Avida (Ofria and Wilke 2004).
- **Speciation**: Reproductive isolation can emerge in digital populations through genetic divergence, analogous to biological speciation (Godin and DeLong 2005).
- **Cooperation and social evolution**: Digital organisms can evolve cooperation, cheating, and punishment dynamics when interacting in shared environments (Lenski and Adami 1994; Ofria and Wilke 2004).
- **Extinction and rescue**: Digital populations undergo extinction and recovery events analogous to evolutionary rescue in nature.

### 4.3 Differences from biological evolution

Digital evolution differs from biological evolution in several critical ways:

- **Mutation spectrum**: Digital mutations are typically point mutations in instruction space; biological mutations include indels, inversions, translocations, and epigenetic changes.
- **Recombination**: Avida implements homologous recombination but simplified; biological recombination involves complex molecular machinery.
- **Fitness landscapes**: Digital fitness functions are often simpler than biological fitness landscapes, which involve tradeoffs, pleiotropy, and environmental feedback.
- **Substrate independence**: Digital evolution is substrate-independent by construction — it could in principle run on any computational substrate. Biological evolution is constrained by chemistry (the genetic code, protein folding, metabolic networks).
- **No true death**: Digital organisms can persist indefinitely as long as they occupy memory; biological organisms die, and death is a fundamental component of life history evolution.

## 5. Open-Ended Evolution

### 5.1 The challenge

Open-ended evolution (OEE) is the indefinite, ongoing production of novelty — the property that has characterized biological evolution for ~4 billion years. Most artificial evolution systems converge on a fixed optimum or enter stasis; OEE remains the "holy grail" of artificial life research.

### 5.2 Requirements for OEE

Analysis of biological and digital systems suggests OEE requires (Taylor 2019; Watson and Szathmáry 2015):

- **Unbounded novelty production**: The system must be capable of generating genuinely new types, not just optimizing existing ones.
- **Non-decreasing complexity**: True OEE produces increasing complexity over time, not just diversification within a fixed complexity bound.
- **Major transitions**: The largest jumps in biological complexity (eukaryotic origin, multicellularity, sexual reproduction) represent transitions that digital systems have yet to replicate.
- **Environmental feedback**: OEE requires that organisms modify their environment, creating new selection pressures — co-evolutionary arms races and niche construction.

### 5.3 Progress toward OEE

- **Avida**: Produces sustained innovation but tends toward equilibrium after ~100,000 generations in most experiments (Adami and Brown 1994).
- **Tierra**: Demonstrated prolonged innovation but bounded by instruction set constraints.
- **Open-ended evolution models**: Recent work on "quality diversity" algorithms and novelty search shows that explicitly rewarding novelty rather than fitness can sustain ongoing innovation (Lehman and Stanley 2011; Mouret and Clune 2015).
- **Major transitions in digital evolution**: Research on how digital organisms might evolve multicellularity or other major transitions remains largely theoretical [HYPOTHESIS].

### 5.4 Emergence of complexity in silico

A central claim of ALife is that complexity can emerge from simple rules without explicit design — a digital analogue of Darwinian accounts of biological complexity. Several lines of evidence support this:

- **Computational irreducibility**: Even simple programs in Avida produce behavior that cannot be predicted without running the program — complexity in the Wolfram sense (Wolfram 2002). Evolution discovers programs whose behavior is effectively unpredictable, demonstrating that complexity is a natural consequence of selection on replicating information.
- **Emergence of modularity and hierarchy**: Avida populations evolved modular organization — gene-like segments that could be swapped by recombination without disrupting function — paralleling the modularity of biological genomes (Lenski et al. 2003).
- **Emergence of developmental programs**: Compositional pattern producing networks (CPPNs; Stanley 2007) evolved developmental programs that generate complex phenotypes from compact genetic descriptions — a digital model of evo-devo. These systems produced surprisingly sophisticated solutions to shape-matching and locomotion tasks.
- **Emergence of ecological structure**: In multi-species digital ecosystems (e.g., Critters, Polyworld), trophic levels, food webs, and predator–prey cycles emerged spontaneously from local interaction rules — no global ecology was programmed.

However, digital "complexity" is defined by functional sophistication rather than the morphological, physiological, and developmental complexity that characterizes biological life. Whether the two are commensurate remains debated [CONTESTED].

## 6. Artificial Ecosystems

### 6.1 Agent-based ecological models

Artificial ecosystems extend digital evolution to multi-trophic-level communities. Systems like Polyworld and EcoSim model predator-prey dynamics, resource competition, and spatial structure. These systems test ecological theory — e.g., whether biodiversity begets stability (May 1973; Tilman 1996) — under controlled conditions. Recent work has pushed toward "whole-ecosystem" simulations in which thousands of interacting digital species evolve simultaneously, allowing emergent food-web structure and trophic cascades to be studied at scales impractical in the field (e.g., the Eco Evo Devo framework; Standish 2003; Digby et al. 2015).

### 6.2 Artificial chemistry

Artificial chemistry (Dittrich et al. 2001) models chemical reaction networks as the substrate for evolution — closer to origin-of-life research than to digital evolution proper. Protocell models (Luisi 2002; Rasmussen et al. 2004) explore how self-replicating chemical systems could evolve metabolism, compartmentalization, and heredity.

### 6.3 Hybrid biological-digital systems

Some research integrates biological and digital components — e.g., using bacteria as "wetware" computation or designing synthetic genetic circuits that implement evolutionary algorithms (Boneh et al. 2017). These hybrid systems blur the boundary between artificial and natural evolution.

## 7. Biological vs. Digital Evolution: A Comparative Analysis

### 7.1 Formal equivalence

The core algorithm of evolution — variation, inheritance, selection — is substrate-independent. Both biological and digital evolution produce adaptation, speciation, cooperation, and extinction. In this sense, digital evolution is genuinely evolutionary, not metaphorical (Adami 2006; Bedau et al. 2000).

### 7.2 Key differences

| Feature | Biological Evolution | Digital Evolution |
|---------|---------------------|-------------------|
| Substrate | Chemistry (DNA/RNA/proteins) | Computational instructions |
| Mutation | Complex spectrum (point, indel, chromosomal) | Simplified (usually point mutations) |
| Recombination | Homologous + illegitimate + horizontal | Homologous only (mostly) |
| Fitness | Emergent from ecology/physiology | Designed (explicit fitness function) |
| Generation time | Minutes to decades | Microseconds to hours |
| Population size | 10²–10¹² | 10²–10⁷ |
| Timescale | 4 billion years | Days to years |
| Death | Universal | Optional (programs can persist) |
| Physical constraints | Chemistry, thermodynamics | Abstract computation |

### 7.3 What digital evolution can tell us about biological evolution

Digital evolution provides a "model system" for testing evolutionary hypotheses:

- **Evolvability**: Digital systems can measure evolvability directly — the rate at which populations can adapt to novel challenges (Lenski et al. 2006).
- **Major transitions**: Digital analogues of major evolutionary transitions (e.g., transition from individual to group selection) can be studied under controlled conditions (Michod and Roze 2000).
- **Evo-devo analogues**: Digital development systems (e.g., compositional pattern producing networks) can explore how developmental constraints shape evolution (Stanley and Miikkulainen 2003).

### 7.4 What digital evolution cannot tell us

- **Origin of life**: Digital evolution assumes a pre-existing replication mechanism; it cannot explain how self-replication arose from non-replicating chemistry.
- **Physical constraints**: Digital systems lack the chemical constraints (protein folding, metabolic costs, thermodynamic limits) that shape biological evolution.
- **Scale**: Digital populations are orders of magnitude smaller than biological populations, limiting the power of drift and the timescale of adaptation.

## 8. Applications and Philosophical Implications

### 8.1 Applications

- **Optimization**: Genetic algorithms and evolutionary strategies solve problems in engineering, finance, and operations research.
- **Scientific discovery**: Evolutionary computation discovers novel solutions to scientific problems — e.g., predicting protein structure, designing materials, optimizing neural networks.
- **Education**: Digital evolution systems (e.g., Avida-ED) teach evolutionary principles through hands-on experimentation.
- **Artificial intelligence**: Neuroevolution and quality diversity algorithms contribute to AI research — evolving neural networks that rival gradient-based methods on certain tasks (Such et al. 2017).

### 8.2 Philosophical implications

- **Substrate independence**: Digital evolution supports the view that evolution is a universal algorithm — it can occur in any system with heritable variation and selection. This has implications for astrobiology (does life require DNA/RNA?) and for the search for extraterrestrial intelligence.
- **Artificial vs. natural selection**: Digital evolution uses designed fitness functions — a form of artificial selection. Whether this constitutes "genuine" evolution or merely optimization is debated. The strongest position (Bedau 2003; Adami 2006) is that any system exhibiting the formal properties of evolution is evolving, regardless of whether the environment was designed.
- **Emergence of complexity**: Digital evolution demonstrates that complexity can arise from simple rules without explicit design — supporting Darwinian accounts of biological complexity. However, digital complexity metrics (e.g., program length, functional sophistication) may not capture the same properties as biological complexity (e.g., morphological, ecological, behavioral).
- **Limits of simulation**: Digital evolution cannot capture the historical contingency of biological evolution — the specific path-dependence that makes biological history unique. It provides general principles, not specific predictions.

### 8.3 What digital evolution is not

It is worth being explicit about the limits of the digital-evolution-as-biology analogy:

- **No chemistry**: Digital evolution abstracts away the molecular machinery of life — no proteins fold, no membranes form, no metabolism burns energy. Whether this abstraction preserves the essential dynamics of evolution is the central open question of the field.
- **Designed fitness landscapes**: In most digital systems, the fitness function is explicitly designed by the researcher. Biological fitness is emergent from ecology — organisms do not "know" their fitness; it arises from interactions with other organisms and the environment. The designed landscape may channel evolution toward solutions that biology would never find.
- **Selection is the only force**: Many digital systems implement selection, mutation, and drift but omit gene flow, sexual selection, frequency-dependent selection, and other forces that shape biological evolution.
- **No historical contingency**: Each digital evolution experiment is a single trajectory; the accumulated historical contingency that shapes biological genomes — the fossil record of past adaptations — has no digital analogue unless explicitly modeled.

### 8.4 Open questions

1. **Can digital evolution achieve true open-endedness?** Despite decades of effort, sustained innovation remains elusive. Whether this is a fundamental limitation or an engineering challenge remains debated.
2. **Does digital evolution inform biological theory?** Some argue it provides testable hypotheses; others argue the simplifications make it misleading [CONTESTED]. A productive middle position holds that digital systems are useful for exploring *formal* properties of evolutionary dynamics (e.g., the conditions under which evolvability increases) while being useless for predicting *specific* biological outcomes.
3. **What is the role of physical embodiment?** Hard ALife and robotics suggest that physical constraints are essential for certain forms of complexity; pure digital evolution may miss these.
4. **Can digital evolution help us understand the origin of life?** Artificial chemistry and protocell models suggest pathways, but the gap between digital simulation and wet chemistry remains large.
5. **Could digital evolution be used to study the search for extraterrestrial intelligence?** As a model for how technological intelligence might arise through evolution, digital evolution offers a case study — though the biological constraints on intelligence remain poorly understood.

## References Cited

- Adami, C. and Brown, C.T. (1994) Evolutionary learning in the 2D artificial life system "Avida". In: *Artificial Life IV Proceedings*. MIT Press, pp. 377–388.
- Adami, C. (2006) *Evolutionary Learning: Biological and Sociocultural Approaches*. MIT Press.
- Bedau, M.A. (2003) Artificial life: organization, adaptation and evolution on the desktop. *Artificial Life* 8:505–512.
- Bedau, M.A. et al. (2000) Open problems in artificial life. *Artificial Life* 6:363–376.
- Boneh, S. et al. (2017) A synthetic multicellular system for programmed pattern formation. *Nature* 541:172–177.
- Conway, J.H. (1970) The Game of Life. *Scientific American* 223:120–123.
- Dittrich, P., Ziegler, J. and Banzhaf, W. (2001) Artificial chemistries – a review. *Artificial Life* 7:225–275.
- Digby, A. et al. (2015) Eco Evo Devo universe: experimental evolution of digital organisms in a virtual world. *Proceedings of the 2015 Annual Conference on Genetic and Evolutionary Computation* (GECCO '15), pp. 627–634.
- Bongard, J.C. (2011) Morphological computation: a basis for the analysis of morphology and evolutionary scalable robotics. *Physical Review E* 84:051917.
- Cheney, N. et al. (2018) Scalable co-evolution of morphology and control with the asynchronous stochastic evolution strategy. *Proceedings of the Genetic and Evolutionary Computation Conference*, pp. 553–560.
- Eigen, M., McCaskill, J. and Schuster, P. (1989) The molecular quasi-species. *Advances in Chemical Physics* 75:149–263.
- Godin, M.-A. and DeLong, J.P. (2005) Speciation in a digital organism: spontaneous evolution of asexual reproduction. *Proceedings of the Royal Society B* 272:2739–2743.
- Goldberg, D.E. (1989) *Genetic Algorithms in Search, Optimization and Machine Learning*. Addison-Wesley.
- Holland, J.H. (1975) *Adaptation in Natural and Artificial Systems*. University of Michigan Press.
- Kauffman, S.A. (1993) *The Origins of Order*. Oxford University Press.
- Koza, J.R. (1992) *Genetic Programming: On the Programming of Computers by Means of Natural Selection*. MIT Press.
- Langton, C.G. (1986) Studying artificial life with cellular automata. *Physica D* 22:120–149.
- Langton, C.G. (1989) *Artificial Life*. Addison-Wesley.
- Langton, C.G. (1990) Computation at the edge of chaos: phase transitions and emergent computation. *Physica D* 42:12–37.
- Lehman, J. and Stanley, K.O. (2011) Abandoning objectives: evolution through the search for novelty alone. *Evolutionary Computation* 19:189–223.
- Lenski, R.E. and Adami, C. (1994) Coevolutionary arms races between hosts and parasites cause extinction of parasites. *Proceedings of the Royal Society B* 257:161–167.
- Lenski, R.E. et al. (2003) The evolutionary origin of complex features. *Nature* 423:139–144.
- Lenski, R.E. et al. (2006) The evolutionary origin of complex features. *Nature* 423:139–144.
- Luisi, P.L. (2002) Toward a theory of minimal living systems. *Origins of Life and Evolution of Biospheres* 32:469–482.
- May, R.M. (1973) *Stability and Complexity in Model Ecosystems*. Princeton University Press.
- Michod, R.E. and Roze, D. (2000) The nature of the transition from unicellular to multicellular life. *Proceedings of the Royal Society B* 267:1829–1836.
- Mouret, J.-B. and Clune, J. (2015) Illuminating search spaces by mapping elites. *arXiv:1504.04909*.
- Ofria, C. and Wilke, C.O. (2004) Avida: a software platform for research in computational evolutionary biology. *Artificial Life* 10:191–229.
- Poli, R., Langdon, W.B. and McPhee, N.F. (2008) *A Field Guide to Genetic Programming*. Lulu Press.
- Ray, T.S. (1991) An approach to the synthesis of life. In: *Artificial Life II*. Addison-Wesley, pp. 371–408.
- Rasmussen, S. et al. (2004) Transitions from nonliving to living matter. *Science* 303:963–965.
- Rechenberg, I. (1973) *Evolutionsstrategie: Optimierung technischer Systeme nach Prinzipien der biologischen Evolution*. Frommann-Holzboog.
- Ruiz-Mirazo, K., Peretó, J. and Moreno, A. (2004) A universal definition of life: autonomy and open-ended evolution. *Origins of Life and Evolution of Biospheres* 34:323–346.
- Schwefel, H.-P. (1977) *Numerische Optimierung von Computer-Modellen*. Birkhäuser.
- Sims, K. (1994) Evolving virtual creatures. *Proceedings of the 21st Annual Conference on Computer Graphics and Interactive Techniques* (SIGGRAPH '94), pp. 15–22.
- Standish, R.K. (2003) Open-ended artificial evolution. *International Journal of Computational Intelligence and Applications* 3:101–111.
- Stanley, K.O. (2007) Compositional pattern producing networks: a novel abstraction of development. *Genetic Programming and Evolvable Machines* 8:131–162.
- Stanley, K.O. and Miikkulainen, R. (2003) A taxonomy for artificial embryogeny. *Artificial Life* 9:93–130.
- Such, F.P. et al. (2017) Deep neuroevolution: genetic algorithms are a competitive alternative for training deep neural networks for reinforcement learning. *arXiv:1712.06567*.
- Taylor, T. (2019) *Artificial Life: A Philosophical Study*. Bloomsbury.
- Tilman, D. et al. (1996) Biodiversity and ecosystem functioning. *Nature* 379:367–374.
- von Neumann, J. (1966) *Theory of Self-Reproducing Automata*. University of Illinois Press.
- Watson, R.A. and Szathmáry, E. (2015) How can evolution construct rational individuals? *European Philosophical Review* 1:41–61.
- Weisberg, M. and Beekman, M. (2000) Critters: a simulation for understanding evolution. *Artificial Life* 6:227–239.
- Wilke, C.O. and Adami, C. (1992) Evolutionary adaptation in digital organisms. In: *Artificial Life II*. Addison-Wesley, pp. 369–372.
- Wolfram, S. (2002) *A New Kind of Science*. Wolfram Media.
- Yaeger, L. (1994) Computational genetics, physiology, metabolism, neural systems, learning, vision, and behavior or PolyWorld: Life in a new context. In: *Artificial Life III*. Addison-Wesley, pp. 263–298.
