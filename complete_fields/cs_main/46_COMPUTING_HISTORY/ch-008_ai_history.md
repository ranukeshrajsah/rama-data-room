---
id: ch-008
title: "Artificial Intelligence: From Early Dreams to Deep Learning"
domain: computing_history
subdomain: ai_history
abstract: "Artificial intelligence has evolved through cycles of optimism and disillusionment. This treatise covers the history of AI: the Dartmouth conference (1956), the first AI programs, the AI winters, expert systems, the machine learning revolution, deep learning, and the current era of large language models and generative AI."
keywords: [artificial intelligence, AI history, Dartmouth, machine learning, deep learning, neural networks, expert systems, LLMs, generative AI]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["McCorduck, 'Machines Who Think' (1979)", "Russell & Norvig, 'Artificial Intelligence: A Modern Approach'", "Goodfellow, Bengio & Courville, 'Deep Learning' (2016)", "Bostrom, 'Superintelligence' (2014)"]
evidence_class: historically_documented
related: [ch-007, ch-009]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/46_COMPUTING_HISTORY/ch-008_ai_history.md
document_type: document
last_reviewed: 2026-11-25
---

# Artificial Intelligence: From Early Dreams to Deep Learning

Artificial intelligence has evolved through cycles of optimism and disillusionment. From early symbolic AI to modern deep learning and large language models, the field has transformed from academic curiosity to transformative technology. This treatise covers the history of AI, its major paradigms, and its current trajectory.

## The birth of AI (1950s)

### The Turing test

Alan Turing's 1950 paper "Computing Machinery and Intelligence" proposed the **Turing test**: a machine is intelligent if it can converse with a human without being distinguished from another human. The test framed AI as a behavioral question rather than a mechanistic one.

### The Dartmouth conference (1956)

The **Dartmouth Summer Research Project on Artificial Intelligence** (1956) is considered the birth of AI as a field. Organized by John McCarthy, Marvin Minsky, Nathaniel Rochester, and Claude Shannon, it brought together researchers who coined the term "artificial intelligence."

### Early AI programs

- **Logic Theorist** (1956): Newell and Simon's program that proved mathematical theorems.
- **General Problem Solver** (1957): attempted to solve any problem expressed as a set of rules.
- **ELIZA** (1966): Joseph Weizenbaum's chatbot that simulated a Rogerian psychotherapist.
- **SHRDLU** (1970): Terry Winograd's program that manipulated blocks in a simulated world.

### The perceptron

Frank Rosenblatt's **perceptron** (1957) was an early neural network that could learn to classify patterns. Minsky and Papert's 1969 book "Perceptrons" showed its limitations, contributing to the first AI winter.

## The AI winters (1970s–1980s)

### First AI winter (1974–1980)

The first AI winter was caused by:

- **Overpromising**: AI researchers made unrealistic claims.
- **Limited hardware**: computers lacked the power for complex AI.
- **Lack of data**: insufficient data for learning systems.
- **Symbolic AI limitations**: rule-based systems couldn't handle real-world complexity.

Funding dried up, and AI research declined.

### Second AI winter (1987–1993)

The second AI winter was caused by:

- **Expert system limitations**: expert systems were brittle and expensive.
- **Hardware limitations**: still insufficient computing power.
- **Lisp machine market collapse**: specialized Lisp machines lost to general-purpose workstations.

## Expert systems (1980s)

Expert systems attempted to capture human expertise in rules:

- **MYCIN** (1970s): medical diagnosis system.
- **XCON/R1** (1980s): DEC's configuration system, saved millions.
- **DENDRAL** (1960s): chemical analysis.

Expert systems were successful in narrow domains but failed to generalize. They were expensive to build and maintain, and couldn't learn from experience.

## The machine learning revolution (1990s–2000s)

### Statistical learning

The shift from symbolic AI to statistical learning:

- **Support vector machines**: effective for classification.
- **Decision trees**: interpretable models.
- **Ensemble methods**: random forests, gradient boosting.
- **Bayesian methods**: probabilistic reasoning.

### Data mining and big data

The explosion of data enabled machine learning:

- **Web data**: search, recommendation, social media.
- **Business data**: customer analytics, fraud detection.
- **Scientific data**: genomics, climate modeling.

### The ImageNet moment (2012)

In 2012, **AlexNet** (Krizhevsky, Sutskever, Hinton) won the ImageNet competition by a large margin using a deep convolutional neural network trained on GPUs. This demonstrated that deep learning could dramatically outperform traditional methods, igniting the deep learning revolution.

## Deep learning (2010s–present)

### Neural networks and backpropagation

Neural networks were invented in the 1940s–1950s but couldn't be trained effectively until **backpropagation** (popularized by Rumelhart, Hinton, Williams 1986) enabled efficient training of multi-layer networks.

### Deep learning breakthroughs

- **ImageNet** (2012): AlexNet demonstrated deep learning for vision.
- **AlphaGo** (2016): DeepMind's program defeated Go champion Lee Sedol.
- **AlphaZero** (2017): self-play reinforcement learning for chess, Go, shogi.
- **Transformer** (2017): "Attention is All You Need" revolutionized NLP.
- **BERT** (2018): bidirectional language model for NLP.
- **GPT-2/3** (2019): large language models.

### The transformer revolution

The **transformer architecture** (2017) enabled:

- **Parallelization**: training on massive datasets.
- **Attention**: modeling long-range dependencies.
- **Scalability**: larger models = better performance.

Transformers became the foundation of modern NLP and are now used across AI.

## Large language models and generative AI (2020s)

### GPT series

OpenAI's GPT series demonstrated the power of scale:

- **GPT-1** (2018): 117M parameters.
- **GPT-2** (2019): 1.5B parameters.
- **GPT-3** (2020): 175B parameters, few-shot learning.
- **GPT-4** (2023): multimodal, reasoning.
- **GPT-5** (2024+): further improvements.

### Other LLMs

- **Claude** (Anthropic): constitutional AI, safety focus.
- **Gemini** (Google): multimodal, integrated with Google ecosystem.
- **Llama** (Meta): open-source large language model.
- **Mistral** (Mistral AI): efficient open-source models.

### Generative AI

Generative AI extends beyond text:

- **Image generation**: DALL-E, Midjourney, Stable Diffusion.
- **Video generation**: Sora, Runway, Pika.
- **Audio generation**: MusicLM, AudioLM.
- **Code generation**: GitHub Copilot, Cursor.

## AI paradigms

### Symbolic AI

Rule-based, knowledge representation, logic. Limited by brittleness and scalability.

### Statistical AI

Machine learning from data. Dominant paradigm since 1990s.

### Deep learning

Neural networks with many layers. Dominant since 2012.

### Foundation models

Large pretrained models adapted to many tasks. Dominant since 2020.

### Neuro-symbolic AI

Combining neural networks with symbolic reasoning. Emerging paradigm.

## Assessment

AI has evolved through multiple paradigms: symbolic, statistical, deep learning, and foundation models. Each era brought new capabilities and limitations. The current era of large language models and generative AI represents a qualitative leap in capability, but also raises new challenges: alignment, safety, bias, and societal impact. The history of AI is a story of ambitious goals, technical breakthroughs, and the ongoing tension between optimism and realism.

---

## Deep dive: early AI programs

### Logic Theorist (1956)

Newell, Simon, and Shaw's **Logic Theorist** proved mathematical theorems from *Principia Mathematica* by Whitehead and Russell. It used:

- **Symbolic logic**: represented theorems as logical expressions.
- **Heuristic search**: applied logical rules to transform expressions.
- **Subgoal generation**: broke complex proofs into simpler subgoals.

Logic Theorist proved 38 of the first 52 theorems in *Principia Mathematica*—a remarkable achievement for 1956 hardware. It demonstrated that machines could perform **symbolic reasoning**, not just numerical calculation.

### General Problem Solver (1957)

Newell and Simon's **General Problem Solver (GPS)** attempted to solve any problem expressible as a set of means-ends rules. It used:

- **Problem space**: states and operators.
- **Means-ends analysis**: identify differences between current and goal states, select operators that reduce differences.
- **Subgoaling**: recursively solve subproblems.

GPS worked on toy problems (blocks world, missionaries and cannibals) but couldn't scale to real-world complexity. It established the **search-based problem-solving** paradigm that influenced later AI.

### ELIZA (1966)

Joseph Weizenbaum's **ELIZA** simulated a Rogerian psychotherapist using simple pattern matching:

- **Script**: transformed user statements into questions ("You say you're depressed" → "Why do you say you're depressed?").
- **No understanding**: ELIZA had no model of meaning, yet users reported feeling understood.
- **ELIZA effect**: humans attribute intelligence to systems that mimic human conversation.

ELIZA's success was a warning: **apparent intelligence ≠ actual intelligence**. Weizenbaum himself became a critic of AI, warning about dehumanization.

### SHRDLU (1970)

Terry Winograd's **SHRDLU** manipulated blocks in a simulated world using natural language:

- **World**: blocks of different shapes and colors on a table.
- **Commands**: "Pick up the red block," "Stack the blue block on the green one."
- **Planning**: decomposed commands into primitive actions.
- **Dialogue**: answered questions about the world state.

SHRDLU demonstrated **grounded language understanding**—connecting words to physical objects and actions. Its limitations (tiny domain, hand-coded rules) showed the brittleness of symbolic AI.

## Deep dive: the AI winters

### First AI winter (1974–1980)

Causes:

- **Overpromising**: 1960s predictions of human-level AI by 2000 proved wildly optimistic.
- **Limited hardware**: computers lacked the processing power and memory for complex AI.
- **Lack of data**: insufficient data for learning systems; symbolic AI required hand-coded knowledge.
- **Symbolic AI limitations**: rule-based systems couldn't handle ambiguity, uncertainty, or real-world complexity.
- **Lighthill Report** (1973): UK government report criticized AI's progress, leading to funding cuts.

Funding dried up; AI research declined sharply.

### Second AI winter (1987–1993)

Causes:

- **Expert system limitations**: expert systems were brittle, expensive to build/maintain, and couldn't learn.
- **Lisp machine market collapse**: specialized Lisp machines (Symbolics, Lisp Machines Inc.) lost to general-purpose workstations.
- **Hardware limitations**: still insufficient computing power for neural networks.
- **AI hype cycle**: expert systems were oversold; expectations exceeded reality.

The winters taught humility: **AI progress is slower and harder than optimists claim**.

## Deep dive: expert systems

### How expert systems worked

Expert systems encoded human expertise as **production rules**:

```
IF patient has fever AND patient has cough AND patient has been exposed to flu
THEN diagnose influenza with confidence 0.8
```

A **rule engine** (forward chaining or backward chaining) applied rules to facts to reach conclusions. **MYCIN** (1970s) diagnosed blood infections with ~65% accuracy, comparable to physicians.

### XCON/R1: industrial success

DEC's **XCON/R1** (1980s) configured VAX computer orders—selecting compatible components based on customer requirements. It saved DEC ~$25 million/year and was one of the few commercially successful AI systems.

### Why expert systems failed

- **Knowledge acquisition bottleneck**: extracting expertise from humans was slow and expensive.
- **Brittleness**: couldn't handle situations outside the rule base.
- **No learning**: couldn't improve from experience.
- **Maintenance**: rules became inconsistent and outdated.
- **Scalability**: real-world domains too complex for explicit rules.

Expert systems were superseded by **machine learning**: systems that learn from data rather than hand-coded rules.

## Deep dive: the machine learning revolution

### Statistical learning methods

The shift from symbolic AI to statistical learning:

- **Support Vector Machines (SVM)**: find optimal hyperplane separating classes; effective for high-dimensional data.
- **Decision trees**: interpretable models based on feature thresholds.
- **Random forests**: ensembles of decision trees for robustness.
- **Gradient boosting**: sequential tree ensembles (XGBoost, LightGBM) dominating tabular data competitions.
- **Naive Bayes**: probabilistic classifier assuming feature independence.
- **k-nearest neighbors**: instance-based learning.

### The ImageNet moment (2012)

In 2012, **AlexNet** (Krizhevsky, Sutskever, Hinton) won ImageNet by a large margin using:

- **Deep convolutional neural network**: 8 layers, 60M parameters.
- **GPU training**: trained on two NVIDIA GTX 580 GPUs.
- **ReLU activation**: faster training than sigmoid/tanh.
- **Dropout**: regularization to prevent overfitting.
- **Data augmentation**: random crops, flips to expand training data.

AlexNet achieved 15.3% top-5 error vs. 26.2% for the second-place method—demonstrating that **deep learning** could dramatically outperform traditional methods. This ignited the deep learning revolution.

## Deep dive: deep learning and transformers

### Neural networks and backpropagation

Neural networks were invented in the 1940s–1950s (McCulloch-Pitts neuron, 1943; Rosenblatt's perceptron, 1957) but couldn't be trained effectively until **backpropagation** was popularized (Rumelhart, Hinton, Williams, 1986).

Backpropagation computes gradients of the loss function with respect to network weights using the chain rule, enabling efficient training of multi-layer networks. Combined with GPUs for parallel computation, backpropagation made deep learning practical.

### Key architectures

- **CNNs** (convolutional neural networks): for image recognition, spatial hierarchies.
- **RNNs** (recurrent neural networks): for sequential data, but suffered from vanishing gradients.
- **LSTMs** (long short-term memory): gated RNNs that could learn long-term dependencies.
- **Transformers** (2017): attention-based architecture that revolutionized NLP.

### The transformer revolution

The **transformer** ("Attention is All You Need," 2017) replaced recurrence with **self-attention**:

- **Self-attention**: each token attends to all other tokens, capturing long-range dependencies.
- **Parallelization**: unlike RNNs, transformers process sequences in parallel—enabling training on massive datasets.
- **Scalability**: performance improves with model size and data.

Transformers became the foundation of modern NLP (BERT, GPT, T5) and are now used across AI (vision, speech, multimodal).

## Deep dive: large language models

### Scaling laws

Research on **scaling laws** (Kaplan et al., 2020) showed that LLM performance improves predictably with:

- **Model size** (parameters)
- **Dataset size** (tokens)
- **Compute** (FLOPs)

This led to the **scaling hypothesis**: larger models trained on more data with more compute will be more capable. GPT-3 (175B parameters), GPT-4, and subsequent models demonstrated this empirically.

### Emergent abilities

LLMs exhibit **emergent abilities**—capabilities that appear suddenly at certain scales:

- **Few-shot learning**: learning from a few examples in the prompt.
- **Chain-of-thought reasoning**: step-by-step problem solving.
- **In-context learning**: adapting to new tasks without fine-tuning.
- **Code generation**: writing functional code from descriptions.

These abilities were not explicitly programmed—they emerged from scale.

### Alignment and safety

As AI systems become more capable, **alignment**—ensuring AI systems pursue human-intended goals—becomes critical:

- **RLHF** (Reinforcement Learning from Human Feedback): train models to be helpful, harmless, honest.
- **Constitutional AI**: models trained to follow explicit principles.
- **Interpretability**: understanding how models make decisions.
- **Robustness**: ensuring models behave safely under distribution shift.

The **AI safety** community works on technical and governance solutions to ensure advanced AI benefits humanity.

## AI paradigms timeline

| Era | Paradigm | Key technology | Limitation |
|---|---|---|---|
| 1950s–60s | Symbolic AI | Logic, search | brittleness, scalability |
| 1970s–80s | Expert systems | Production rules | knowledge acquisition, maintenance |
| 1990s–2000s | Statistical ML | SVM, decision trees | feature engineering, data hunger |
| 2010s | Deep learning | CNNs, RNNs | data/compute requirements |
| 2020s | Foundation models | Transformers, LLMs | alignment, safety, bias |

## Societal impact

### Positive impacts

- **Healthcare**: medical imaging, drug discovery, diagnosis assistance.
- **Science**: protein folding (AlphaFold), climate modeling, materials discovery.
- **Productivity**: code generation, writing assistance, automation.
- **Accessibility**: speech recognition, image description, translation.

### Challenges

- **Job displacement**: automation of routine tasks.
- **Bias and fairness**: AI systems can perpetuate and amplify societal biases.
- **Misinformation**: deepfakes, synthetic media, AI-generated content.
- **Privacy**: surveillance, data collection, facial recognition.
- **Security**: AI-powered cyberattacks, autonomous weapons.
- **Alignment**: ensuring advanced AI systems behave as intended.

## Exercises and discussion questions

1. **Symbolic vs. statistical AI**: Why did symbolic AI fail while statistical learning succeeded? What are the trade-offs?
2. **Deep learning**: What made deep learning suddenly effective in 2012? Was it algorithmic innovation, hardware, or data?
3. **Scaling laws**: Do you believe larger models will continue to improve indefinitely? What are the limits?
4. **Alignment**: How would you define "aligned" AI? Is it possible to fully align AI systems? What are the risks of misalignment?
5. **Societal impact**: Should AI development be regulated? What kinds of regulation would be effective without stifling innovation?

## Worked example: how a transformer processes text

Input: "The animal didn't cross the street because it was too tired."

1. **Tokenization**: split into subword tokens: ["The", " animal", " didn", "'t", " cross", " the", " street", " because", " it", " was", " too", " tired", "."]
2. **Embedding**: each token → dense vector (e.g., 768–12,288 dimensions).
3. **Positional encoding**: add position information (sinusoidal or learned).
4. **Self-attention layers** (×N): each token's representation is updated by attending to all other tokens. For "it", attention learns to focus on "animal" vs. "street" based on context—resolving the pronoun ambiguity.
5. **Feed-forward layers**: transform each token's representation independently.
6. **Output**: final hidden states → logits over vocabulary → probabilities for next token.

The self-attention mechanism computes, for each token, a weighted sum of all other tokens' representations, where weights are learned from query-key dot products. This is what enables transformers to model long-range dependencies that RNNs struggled with.

## Case study: AlphaGo and the end of a grand challenge

Go was long considered AI's "Mount Everest": the game's branching factor (~10¹⁷⁰ possible games) made brute-force search impossible, and human champions relied on intuition. DeepMind's AlphaGo (2016) defeated Lee Sedol 4–1 using:

- **Policy network**: predicts good moves (like intuition).
- **Value network**: evaluates board positions (like strategic judgment).
- **Monte Carlo tree search**: explores promising lines guided by the networks.
- **Reinforcement learning**: self-play to improve beyond human data.

AlphaGo's move 37 in game 2—a seemingly bizarre move on the fifth line—was described by commentators as "beautiful" and "creative." It demonstrated that AI could develop strategies humans hadn't seen. AlphaZero (2017) generalized this to chess, shogi, and Go with pure self-play—no human data.

## Exercise set: AI numerics and concepts

1. AlexNet had ~60M parameters; GPT-3 has ~175B. Compute the ratio. If training compute scales roughly with parameters × tokens, how much more compute did GPT-3 require vs. AlexNet (assuming ~10× more tokens)?
2. A transformer layer's self-attention is O(n²) in sequence length n. For n = 4,000 tokens vs. n = 1,000, how much more compute? Why do long-context models struggle?
3. Perceptrons can't solve XOR. Explain why a single-layer perceptron fails and how multi-layer networks (with non-linear activations) solve it.
4. Scaling laws suggest loss L ≈ (N·D·C)^(-α). If you double compute C, what happens to loss? Is the relationship linear, diminishing returns, or something else?

## Synthesis: the cycles of AI optimism and realism

AI history follows a pattern of **boom-bust cycles**:

1. **Breakthrough**: new technique or paradigm shows promise.
2. **Hype**: media and funding overestimate near-term capabilities.
3. **Disappointment**: systems fail on real-world complexity.
4. **Winter**: funding dries up, research contracts.
5. **New paradigm**: different approach emerges, cycle repeats.

The current deep learning boom may follow this pattern—or it may represent a genuine phase transition. The difference is **scale**: modern AI systems are trained on trillions of tokens with billions of parameters, enabled by massive compute investment. Whether this scale leads to qualitatively new capabilities (AGI) or merely quantitative improvements remains an open question.

The lesson from history is **humility**: AI has repeatedly been "10 years away" for 70 years. But each cycle has produced real progress, and the current trajectory—larger models, better data, more compute—is unprecedented. The challenge is ensuring that progress benefits humanity while managing the risks.

## Further reading

- McCorduck, P. *Machines Who Think* (1979) — comprehensive AI history.
- Russell & Norvig. *Artificial Intelligence: A Modern Approach* — standard textbook.
- Goodfellow, Bengio & Courville. *Deep Learning* (2016) — technical reference.
- Bostrom, N. *Superintelligence* (2014) — AI safety and existential risk.
- Mitchell, M. *Artificial Intelligence: A Guide for Thinking Humans* (2019) — accessible overview.
- Russell, S. *Human Compatible* (2019) — AI alignment and control.
