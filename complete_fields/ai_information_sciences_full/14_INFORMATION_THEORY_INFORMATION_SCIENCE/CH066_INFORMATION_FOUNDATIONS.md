---
title: "Foundations of Information: Definitions, Meaning, and Perspectives"
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/14_INFORMATION_THEORY_INFORMATION_SCIENCE/CH066_INFORMATION_FOUNDATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
domain_id: AIIS-14-066
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div13-15
keywords: "[information, entropy, information theory, Shannon, meaning, semantics, pragmatics, information as physical, Landauer, quantum information, algorithmic information]"
evidence_labels: "[ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]"
---

# Foundations of Information: Definitions, Meaning, and Perspectives

## Abstract

Before formalizing information theory (Chapters 67–69), this chapter establishes what "information" means across the AIIS corpus — a term used by engineers, physicists, cognitive scientists, librarians, and philosophers with materially different definitions. It traces the historical development from Hartley and Nyquist through Shannon's 1948 synthesis, then surveys the major perspectives: information as a measurable reduction of uncertainty (Shannon), as a physical quantity (thermodynamics, Landauer's principle, quantum information), as a computational object (algorithmic information theory, Kolmogorov complexity), as meaningful content (semantic and pragmatic information), as cognitive resource (attention, working memory), and as social resource (institutions, flows, inequality). Each perspective is assessed for what it can and cannot measure, and the chapter identifies the contested core problem: whether a single formalism can capture "meaning" — or whether meaning is irreducibly contextual. This chapter supplies the conceptual vocabulary for the rest of Division 14.

## Keywords

information, entropy, Shannon information, semantic information, pragmatic information, physical information, algorithmic information, Landauer principle, quantum information, meaning

## 1. The Problem of Defining Information

"Information" is among the most overloaded terms in science and scholarship [ESTABLISHED]. A string of bits, a newspaper article, a DNA sequence, a brain state, and a market signal are all called "information" — but the properties attributed to them differ radically. The DIKW hierarchy (Chapter 61 §1) provides one frame: data become information when organized and interpreted, and become knowledge when actionable. This chapter asks the prior question: what makes anything *information* at all?

### 1.1 Candidate definitions

Candidate definitions cluster into families:

- **Uncertainty reduction**: information is what reduces uncertainty about a state of the world [ESTABLISHED — Shannon tradition].
- **Difference that makes a difference**: Bateson's influential formulation — information is any difference that makes a difference to some system [HISTORICAL, widely cited].
- **Physical instantiation**: information is a physical property of states — what is instantiated in matter/energy configurations [ESTABLISHED in physics; CONTESTED as universal definition].
- **Meaning-bearing content**: information carries semantic content about something [CONTESTED — requires theory of meaning].
- **Action-guiding structure**: information is what guides behavior or decision [EMERGING — cybernetic/information-philosophy view].

No single definition has achieved consensus; most researchers adopt a *perspectival* stance — the relevant definition depends on the question asked [CONTESTED as meta-position, ESTABLISHED as descriptive fact].

## 2. Historical Development

### 2.1 Pre-Shannon foundations

- **Hartley (1928)**: proposed measuring information logarithmically — $H = \log s$ for $s$ equally likely symbols [HISTORICAL].
- **Nyquist (1924)** and **Hartley**: telegraph-era work on signaling rates.
- **Shannon (1948)**: "A Mathematical Theory of Communication" — defined entropy $H(X) = -\sum_i p_i \log p_i$, showed it bounds compression and channel capacity, and deliberately excluded meaning: "the semantic aspects are irrelevant to the engineering problem" [HISTORICAL/ESTABLISHED].

Shannon's choice was strategic: by formalizing information as a statistical property of symbol distributions, he made communication engineering mathematically tractable — at the cost of excluding semantics entirely [ESTABLISHED].

### 2.2 Post-Shannon diversification

- **Algorithmic information theory** (Kolmogorov, Solomonoff, Chaitin, 1960s): information as compressibility — the length of the shortest program producing an object [ESTABLISHED — Chapter 69].
- **Semantic information theory** (Bar-Hillel, Carnap 1952; Dretske; Floridi): attempts to quantify meaningful content [CONTESTED — no consensus measure].
- **Physical information theory**: information-thermodynamics links, Landauer principle, quantum information [ESTABLISHED — Chapter 70].
- **Cognitive/social information science**: information behavior, information seeking, institutional flows [ESTABLISHED as fields; definitions plural].

## 3. The Shannon Framework (Preview)

Shannon's formalism, detailed in Chapters 67–68:

- **Entropy** of discrete source $H(X) = -\sum_x p(x) \log_2 p(x)$ bits — the expected surprise, and the compression limit.
- **Conditional entropy** $H(X|Y)$ — residual uncertainty given observation.
- **Mutual information** $I(X;Y) = H(X) - H(X|Y)$ — information shared between variables.
- **Channel capacity** $C = \max_{p(x)} I(X;Y)$ — maximum reliable rate.

Key insight: Shannon information is *syntactic* — it measures statistical structure, not meaning. Two equiprobable messages carry identical Shannon information regardless of content [ESTABLISHED]. This limitation motivates Chapters 69–70.

## 4. Meaning, Semantics, and Pragmatics

### 4.1 The semantic gap

Shannon's framework cannot distinguish a meaningful sentence from a random string of equal length and symbol statistics. Closing this gap requires theories of meaning:

- **Reference/denotation**: meaning as relation to world states (Frege, Russell, possible-worlds semantics).
- **Use/pragmatics**: meaning as communicative function in context (Grice's maxims, speech-act theory).
- **Cognitive semantics**: meaning as mental representation or embodied simulation.

Formal attempts: **semantic information** measures (e.g., Floridi's truth-linked information, Dretske's "semantic information as nomic correlation") remain contested — no consensus quantitative measure exists [CONTESTED].

### 4.2 Pragmatic information

Pragmatic information concerns *value for action*: what difference the information makes to a decision-maker. Bateson's "difference that makes a difference" is the classic formulation; cybernetics formalizes it via feedback and control (Ashby's law of requisite variety — a controller must have at least as much variety as the system it regulates) [ESTABLISHED as cybernetic principle].

### 4.3 Quality and misleading information

Information can be false, misleading, or useless. **Veracity** — correspondence to fact — is orthogonal to Shannon information: false statements can be highly informative statistically. Misinformation research treats accuracy, relevance, and novelty as separate dimensions [ESTABLISHED as research area].

## 5. Information as Physical Quantity

### 5.1 Thermodynamic links

Landauer's principle (1961, established 1990s–2000s): erasing one bit of information dissipates at least $kT \ln 2$ of heat — information has physical cost [ESTABLISHED]. Bennett's resolution of Maxwell's demon showed information processing has thermodynamic consequences; experimental confirmations using colloidal particles and single-electron boxes have verified the principle [ESTABLISHED].

Brillouin's earlier identification $S = k \ln 2 \cdot H$ (negentropy) connects information and entropy — widely cited though the general identification is contested [CONTESTED as general claim, ESTABLISHED for specific cases].

### 5.2 Quantum information

Quantum systems store information in superposition and entanglement; qubits generalize bits; quantum information theory adds no-cloning, measurement disturbance, and entanglement measures (von Neumann entropy $S(\rho) = -\text{Tr}(\rho \log \rho)$) [ESTABLISHED — Chapter 70 details].

## 6. Information as Computational Object

Algorithmic information theory (AIT) defines information intrinsically: the **Kolmogorov complexity** $K(x)$ of string $x$ is the length of the shortest program producing it on a universal Turing machine [ESTABLISHED — Chapter 69]. This grounds information in computation rather than communication, enabling model selection via MDL and a formal account of randomness (incompressible strings are random). AIT is uncomputable in general (no algorithm computes $K$) — a fundamental limitation [ESTABLISHED].

## 7. Cognitive Information Science

In cognitive science and human information behavior, "information" is what humans perceive, attend to, remember, seek, and use [ESTABLISHED as field]. Key phenomena:

- **Attention as filter**: limited capacity means most available information never enters awareness (Broadbent's filter theory; later attenuation/multi-level models) [ESTABLISHED].
- **Working memory**: ~4 chunks capacity (Cowan's revision of Miller's 7±2) [ESTABLISHED].
- **Information seeking**: sense-making (Dervin), anomalous states of knowledge (Belkin ASK), and everyday information behavior research [ESTABLISHED].
- **Mental models**: internal representations guide interpretation and decision; information design aims to match external representations to them [ESTABLISHED].

Formalization attempts: bounded rationality (Simon), rational inattention models (Sims), and cognitive load theory (Sweller) provide partial formal accounts [ESTABLISHED/EMERGING].

## 8. Social Information Science

Information is embedded in institutions, networks, and power structures [ESTABLISHED]:

- **Information flows**: who produces, controls, and accesses information; gatekeeping, agenda-setting, and information inequalities [ESTABLISHED].
- **Information poverty/digital divide**: differential access creates stratification [ESTABLISHED].
- **Knowledge institutions**: libraries, archives, universities, publishers — the subject of Division 15's organization systems.
- **Information economics**: information as commodity, public good, and strategic asset; Arrow's information paradox (buyers can't value info before having it) [ESTABLISHED].
- **Algorithmic curation**: search engines and recommender systems are now primary information gatekeepers — a contested locus of power [CONTESTED/EMERGING].

## 9. Comparing the Perspectives

| Perspective | Core measure | Strengths | Limitations |
|---|---|---|---|
| Shannon (syntactic) | Entropy, MI | Rigorous, operational | Excludes meaning |
| Algorithmic | Kolmogorov complexity | Intrinsic, model-free | Uncomputable, individual strings only |
| Semantic | Meaning measures (contested) | Captures content | No consensus formalism |
| Physical | Thermodynamic cost | Connects to physics | Narrow scope, subtle interpretation |
| Cognitive | Attention, load | Human-centered | Hard to formalize |
| Social | Flows, access | Institutional reality | Not quantifiable uniformly |

The corpus's stance: information is a *family* of related concepts unified by role — reducing uncertainty for some agent in some context — rather than a single measurable quantity [CONTESTED as synthesis, but defensible].

## 10. Open Problems

- **A unified theory of information** remains elusive; proposals (e.g., "information as causal power") are active but unproven [EMERGING].
- **Meaning measurement**: whether semantic information can be quantified without circularity is open [CONTESTED].
- **Information in AI systems**: how LLMs process "information" without Shannon-style guarantees raises foundational questions [EMERGING/HYPOTHESIS].
- **Value of information**: decision-theoretic VOI (expected value of sample information) is well-developed for decisions but not generalized to all contexts [ESTABLISHED for VOI].

## 11. Worked Examples: One Event, Five Definitions

A sensor reports: *"Fire detected in Building C, sector 4."* Trace how each perspective of §1–§8 measures this single event differently.

### 11.1 Shannon information

The message arrives over a channel where alerts are drawn from a known distribution. If "fire in sector 4" is one of 64 equiprobable alert types, its Shannon information content is $-\log_2(1/64) = 6$ bits — the surprise of this particular outcome [ESTABLISHED]. If sector-4 fires are routine (say $p = 0.5$), the same message carries only 1 bit. Shannon information measures *statistical surprise*, not urgency: a routine fire alarm and a catastrophic one carry identical information if equally probable — the syntactic limitation of §3 [ESTABLISHED].

### 11.2 Algorithmic information

The string "Fire detected in Building C, sector 4" has Kolmogorov complexity $K(x)$ — the shortest program producing it (§6). A templated alert ("Fire detected in Building {X}, sector {Y}") compresses to a short program: low $K$. A novel, unstructured message compresses poorly: high $K$. AIT thus measures *intrinsic compressibility* — related to but distinct from Shannon's ensemble-based measure. The fire alert's $K$ is low because it's templated; its *meaning* — that a real fire is burning — is orthogonal to both measures [ESTABLISHED].

### 11.3 Semantic information

The message means something because it denotes a state of affairs: a fire exists at a location. Semantic information theory (§4.1) attempts to measure content — Floridi's truth-linked information requires the statement be true *and* meaningful; Dretske's nomic-correlation view requires a law-like connection between signal and condition. The contested status (§4.1) is visible here: "fire detected" is true only if the sensor works and no false positive occurred — semantic content depends on facts outside the message itself [CONTESTED as formalizable].

### 11.4 Pragmatic information

The same alert has radically different pragmatic value by recipient (§4.2): for the building manager it triggers evacuation (high value); for a resident already evacuating, it's redundant; for someone in another city, irrelevant. Bateson's "difference that makes a difference" (§1.1) captures this: the alert is information *for agents whose decisions it changes* — pragmatic information is inherently relational to a decision-maker's goals and state. Ashby's requisite variety (§4.2) formalizes the receiver side: the manager's response repertoire must match the alert's variety to be useful [ESTABLISHED].

### 11.5 Physical information

Physically, the alert was instantiated by a sensor: photons struck a detector, electrons moved, a signal propagated through wire or radio. Landauer's principle (§5.1) applies at the erasure points in this chain: each bit erased in the processing dissipates ≥ $kT\ln 2$ heat — at room temperature ($T = 300$ K), $kT\ln 2 \approx 2.87 \times 10^{-21}$ J per bit, ~3 zeptojoules — negligible per bit, but at data-center scale ($10^{20}$ bits/day) it becomes a measurable energy cost [ESTABLISHED]. Quantum information (§5.2) extends this: if the sensor were quantum, superposition and entanglement would add measures (von Neumann entropy) absent classically — but the fire alert is classical throughout [ESTABLISHED].

### 11.6 The synthesis

The five measures answer different questions: Shannon — *how surprising?* AIT — *how compressible?* Semantic — *what does it mean?* Pragmatic — *what does it change?* Physical — *what does it cost?* No single number captures "information" because the concept is functional: it names whatever reduces uncertainty *for some purpose in some context* (§9's perspectival stance). This is why the corpus treats information as a boundary concept — the fire alert is simultaneously 6 bits, a short program, a true statement, an evacuation trigger, and a thermodynamic process, and which description is "correct" depends entirely on the question asked.

### 11.7 Arrow's information paradox, worked

Information economics (§8) provides a crisp example of pragmatic information's economic dimension. A seller knows a used car is a lemon; a buyer doesn't. The seller can credibly signal quality by offering a warranty — but the warranty's *cost* must exceed its *value to the seller of a lemon* while remaining affordable to a buyer of a good car [ESTABLISHED]. Arrow's paradox (§8) is the flip side: a buyer cannot value information before acquiring it — "how much would you pay to know the exam questions?" is unanswerable without knowing the questions. The paradox explains why information markets are thin: sellers can't price what buyers can't evaluate, and buyers can't evaluate what they can't see — resolved in practice by warranties, trials, reputation, and regulation rather than by markets for information itself [ESTABLISHED]. This connects to §4.2's pragmatic view: information's value is inherently contextual — worth different amounts to different agents with different decision problems.

### 11.8 Value of information calculation

Decision-theoretic VOI (§10) makes pragmatic information computable. A doctor must decide whether to order a $500 test before treating a patient with possible condition X (prevalence 10%, treatment cost $2,000 if X present, $0 if absent; test sensitivity 95%, specificity 90%) [ESTABLISHED]:

- Treat without testing: expected cost = 0.1 × $2,000 = $200.
- Test first: if positive (prob ≈ 0.095+0.09 = ~0.14), treat; if negative, don't. Expected cost ≈ test ($500) + treatment cost weighted by posterior ≈ $500 + ~$150 = $650.

VOI = $200 − $650 = −$450 — the test *costs* more than it saves at these parameters; don't test. This is the formal machinery behind "is this diagnostic worth it?" — information has a price, and rational acquisition requires the expected decision improvement to exceed the acquisition cost [ESTABLISHED]. The same calculation governs whether to sample more data, run another experiment, or query another sensor — VOI is the universal currency of information acquisition decisions [ESTABLISHED].

### 11.9 The meaning bottleneck in LLMs

Modern LLMs process text at Shannon-scale: they model $p(token \mid context)$ — statistical regularities over symbol sequences — without Shannon's source-coding guarantees (no proof that outputs are faithful to inputs) and without semantic grounding (no guarantee that "understanding" occurred) [EMERGING]. The embodiment gap (CH058 §6.1) and the semantic gap (§4.1) converge here: an LLM can produce fluent, statistically-plausible text about fires, economics, and physics while lacking the sensorimotor experience, truth-tracking, and pragmatic stakes that make information *matter* to an agent. Whether scaling closes this gap or reveals its depth is the contested question of §10 — and the reason Division 14 treats information as a boundary concept rather than a solved formalism [CONTESTED/EMERGING].

## 12. Conclusion / Synthesis

Information is a boundary concept — defined differently by each discipline that studies it, yet converging on a common intuition: reduction of uncertainty for an agent. Shannon gave us the rigorous syntactic core; algorithmic theory gave intrinsic content; physics revealed its material cost; semantics, cognition, and society revealed its meaning-laden, human dimensions. Chapters 67–69 develop the formal theory; Chapter 70 covers physical and quantum extensions; Chapters 71–75 address how information is organized into knowledge structures. The contested question — whether meaning can be formalized — runs through all of it.

## Cross-References

- Chapter 67 (Entropy and Source Coding; AIIS-14-067) — Shannon formalism previewed in §3.
- Chapter 69 (Algorithmic Information Theory; AIIS-14-069) — computational definition of information.
- Chapter 70 (Physical and Quantum Information; AIIS-14-070) — Landauer and quantum perspectives.
- Chapter 61 (Data Foundations; AIIS-13-061) — data–information–knowledge hierarchy this chapter deepens.
- Chapter 71 (KOS Theory; AIIS-15-071) — organization of information into knowledge structures.

## References / Further Reading

- Shannon, C. E. (1948). "A Mathematical Theory of Communication." *Bell System Technical Journal*, 27(3), 379–423.
- Hartley, R. V. L. (1928). "Transmission of Information." *Bell System Technical Journal*, 7(3), 535–563.
- Bateson, G. (1972). *Steps to an Ecology of Mind*. Chandler.
- Floridi, L. (2004). "Outline of a Theory of Strongly Semantic Information." *Minds and Machines*, 14, 197–221.
- Dretske, F. (1981). *Knowledge and the Flow of Information*. MIT Press.
- Landauer, R. (1961). "Irreversibility and Heat Generation in the Computing Process." *IBM J. Research and Development*, 5(3), 183–191.
- Kolmogorov, A. N. (1965). "Three Approaches to the Quantitative Definition of Information." *Problems of Information Transmission*, 1(1), 1–7.
- Ashby, W. R. (1956). *An Introduction to Cybernetics*. Chapman & Hall.
- Simon, H. A. (1955). "A Behavioral Model of Rational Choice." *QJE*, 69(1), 99–118.
