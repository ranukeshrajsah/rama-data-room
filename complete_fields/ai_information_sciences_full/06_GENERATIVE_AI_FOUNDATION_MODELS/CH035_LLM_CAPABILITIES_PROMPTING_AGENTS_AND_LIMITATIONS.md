---
domain_id: AIIS-06-035
title: LLM Capabilities, Prompting, Agents, and Limitations
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div06-08
keywords: [LLM capabilities, prompting, instruction following, tool use, agents, hallucination, reasoning, structured output, limitations]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/06_GENERATIVE_AI_FOUNDATION_MODELS/CH035_LLM_CAPABILITIES_PROMPTING_AGENTS_AND_LIMITATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# LLM Capabilities, Prompting, Agents, and Limitations

## Abstract

This chapter surveys the practical capabilities of large language models and the techniques used to elicit them: prompting strategies (zero-shot, few-shot, chain-of-thought, role prompting), instruction following, structured output, tool use, and agentic systems that combine LLMs with external tools and environments. We cover applications across text generation, summarization, translation, code generation, mathematical reasoning, information extraction, creative writing, and research assistance. We then examine prompting as an engineering discipline—context engineering, prompt optimization, and evaluation—and discuss agent architectures (ReAct, tool-augmented, multi-agent, planning). Finally, we address limitations: hallucination, inconsistency, reasoning gaps, context sensitivity, data dependence, bias, calibration issues, robustness to adversarial inputs, and model collapse from synthetic feedback. The chapter emphasizes that capabilities are rapidly evolving; specific examples are dated snapshots.

## Keywords
LLM capabilities, prompting, instruction following, tool use, agents, hallucination, reasoning, structured output, limitations

## 1. Core Capabilities

### 1.1 Text Generation

- **Open-ended generation**: stories, essays, code, poetry.
- **Conditional generation**: given constraints, style, format.
- **Few-shot learning**: learn task from examples in prompt.

### 1.2 Language Understanding

- **Summarization**: extractive (select sentences) vs abstractive (generate novel summary).
- **Translation**: high-resource language pairs near human parity; low-resource still challenging.
- **Question answering**: extractive (span), abstractive (generate), multi-hop (reason over multiple sources).
- **Information extraction**: entities, relations, events, structured data.
- **Sentiment/opinion analysis**: classify attitudes, detect sarcasm/irony (still challenging).
- **Text classification**: intent detection, topic classification, spam detection.

### 1.3 Reasoning and Problem Solving

- **Mathematical reasoning**: arithmetic, algebra, word problems; chain-of-thought improves performance.
- **Logical reasoning**: deductive, inductive, abductive; still limited for complex multi-step inference.
- **Planning**: break down tasks into steps; can plan simple sequences but struggles with long-horizon planning.
- **Code generation**: translate natural language to code; strong on common patterns, weak on novel algorithms.

### 1.4 Creative and Research Tasks

- **Creative writing**: fiction, poetry, screenwriting; quality varies, often formulaic.
- **Brainstorming**: generate ideas, alternatives, variations.
- **Research assistance**: literature review, hypothesis generation, data analysis (requires domain expertise to evaluate).

## 2. Prompting as Engineering

### 2.1 Prompt Design Principles

- **Clarity**: unambiguous instructions.
- **Specificity**: detailed requirements, constraints, examples.
- **Structure**: use formatting, delimiters, templates.
- **Context**: provide relevant background, examples, constraints.
- **Role assignment**: "You are an expert..." can improve performance.

### 2.2 Common Techniques

- **Zero-shot**: direct instruction; works for simple tasks.
- **Few-shot**: provide 2–10 examples; improves complex tasks.
- **Chain-of-thought (CoT)**: ask model to reason step-by-step; improves math/logic [ESTABLISHED].
- **Self-consistency**: sample multiple CoT paths, majority vote [EMERGING].
- **Tree-of-thoughts**: explore multiple reasoning branches [EMERGING].
- **ReAct**: interleave reasoning and acting (tool calls) [ESTABLISHED].
- **Role prompting**: assign persona (e.g., "You are a helpful tutor").
- **Constraint prompting**: specify output format, length, style, forbidden content.

### 2.3 Context Engineering

Modern prompting emphasizes managing the context window:

- **Context selection**: include only relevant information.
- **Context ordering**: position important info strategically (beginning/end).
- **Context compression**: summarize long contexts.
- **Context isolation**: separate instructions from data.

### 2.4 Structured Output

Force models to output valid JSON, XML, code, or other structured formats:

- **Prompt-based**: instruct format, hope for compliance (unreliable).
- **Constrained decoding**: use grammar/JSON schema to guarantee validity [EMERGING].
- **Function calling**: models output structured calls to predefined functions [ESTABLISHED].

## 3. Tool Use and Agents

### 3.1 Tool-Augmented LLMs

LLMs can call external tools:

- **Code execution**: run Python, query databases.
- **Web search**: retrieve current information.
- **APIs**: call external services (weather, calendars, CRMs).
- **File systems**: read/write files, browse directories.
- **Specialized models**: image generation, translation, etc.

### 3.2 Agent Architectures

- **ReAct**: Reason + Act loop; model thinks, acts, observes, repeats.
- **Plan-and-execute**: generate plan, execute steps, adjust as needed.
- **Reflexion**: model reflects on failures and retries.
- **Multi-agent**: multiple LLMs collaborate (planner, executor, critic) [EMERGING].

### 3.3 Agent Capabilities

- **Task decomposition**: break complex tasks into subtasks.
- **Memory**: retain context across steps (short-term in context, long-term via retrieval).
- **Tool selection**: choose appropriate tool for each step.
- **Self-correction**: detect and fix errors.
- **Long-horizon planning**: maintain coherence over many steps (challenging) [EMERGING].

## 4. Limitations and Failure Modes

### 4.1 Hallucination

Generating plausible but false information:

- **Factual hallucination**: incorrect facts, fabricated citations.
- **Logical hallucination**: flawed reasoning presented confidently.
- **Mitigation**: RAG, verification, self-consistency, uncertainty estimation; none fully solve [ESTABLISHED].

### 4.2 Inconsistency

- **Context sensitivity**: small prompt changes cause large output differences.
- **Temporal inconsistency**: answers vary across sessions/temperatures.
- **Logical inconsistency**: contradicts itself within a response.

### 4.3 Reasoning Limitations

- **Multi-step reasoning**: degrades with number of steps.
- **Abstract reasoning**: struggles with novel problems requiring conceptual leaps.
- **Causal reasoning**: correlational patterns dominate over causal models.
- **Spatial reasoning**: limited understanding of physical space (improving) [EMERGING].

### 4.4 Context and Memory

- **Lost in the middle**: models may ignore middle portions of long contexts [ESTABLISHED].
- **Context window limits**: information beyond window is inaccessible.
- **Memory decay**: long conversations lose earlier context.

### 4.5 Data Dependence and Bias

- **Training data bias**: models reflect biases in web text (gender, race, political, cultural) [ESTABLISHED].
- **Knowledge cutoff**: models unaware of events after training date.
- **Coverage gaps**: poor performance on low-resource languages, specialized domains.

### 4.6 Calibration and Uncertainty

- **Overconfidence**: models express high confidence even when wrong.
- **Poor calibration**: predicted probabilities don't match actual accuracy.
- **Uncertainty estimation**: challenging; verbalized uncertainty unreliable [ESTABLISHED].

### 4.7 Robustness and Adversarial Inputs

- **Prompt injection**: malicious instructions embedded in data.
- **Jailbreaking**: bypass safety training via adversarial prompts.
- **Adversarial examples**: small perturbations cause large output changes.

### 4.8 Model Collapse and Synthetic Feedback

Training on model-generated data can cause:

- **Distribution narrowing**: loss of diversity, mode collapse.
- **Error amplification**: model mistakes become training signal.
- **Homogenization**: outputs converge to average, lose tail behaviors.

Evidence is emerging but not fully established [EMERGING].

## 6. Prompt Optimization and Automated Prompt Engineering

Hand-written prompts are brittle; a growing literature treats prompts as optimizable artifacts [EMERGING]:

- **Automatic prompt engineering (APE)**: use an LLM to generate and score candidate instructions on a validation set.
- **DSPy/OPRO-style optimization**: gradient-free or text-gradient methods that iteratively refine prompts against a metric.
- **Soft prompts / prefix tuning**: optimize continuous embeddings prepended to inputs—more parameter-efficient but less interpretable.
- **Rubric-based refinement**: generate output, critique against rubric, revise; self-improvement loops (see Self-Refine line of work).

Empirical findings: optimized prompts can match or exceed human-engineered ones on narrow tasks, but gains often fail to transfer across models or task formulations [ESTABLISHED]. Prompt engineering should therefore be treated as model-specific empirical tuning, not portable knowledge [ESTABLISHED].

## 7. Security, Abuse, and Misuse Vectors

LLM capabilities create dual-use risks that are part of the capability story, not an afterthought [ESTABLISHED]:

- **Jailbreaking**: adversarial prompts (DAN-style, encoding tricks, multi-turn escalation) bypass safety fine-tuning; defenses are reactive and incomplete.
- **Prompt injection**: malicious instructions embedded in retrieved documents or tool outputs can hijack agent behavior—especially dangerous for RAG and agentic systems that consume untrusted content [ESTABLISHED].
- **Data exfiltration**: agents with tool access can be manipulated into leaking private data via crafted instructions.
- **Scalable abuse**: spam, phishing, disinformation, and academic dishonesty at near-zero marginal cost; watermarking and provenance standards are partial mitigations [EMERGING].
- **Bioweapon/lab-risk uplift**: contested; expert assessments disagree on whether LLMs meaningfully lower barriers to dangerous knowledge [CONTESTED].

Defensive patterns: instruction hierarchy (system > user > retrieved content), tool allowlists and sandboxing, output filtering, human-in-the-loop for high-stakes actions, and treating all retrieved/tool content as untrusted by default [ESTABLISHED].

## 8. Evaluation of LLM Systems

### 5.1 Benchmarks

- **General**: MMLU, BIG-bench, HELM.
- **Reasoning**: GSM8K, MATH, ARC.
- **Code**: HumanEval, MBPP, SWE-bench.
- **Instruction following**: IFEval, MT-Bench.
- **Safety**: TruthfulQA, HarmBench.

Benchmarks saturate quickly; new benchmarks constantly needed [ESTABLISHED].

### 5.2 Human Evaluation

- **Preference**: A/B testing, Likert scales.
- **Expert evaluation**: domain specialists assess quality.
- **Challenges**: cost, bias, inter-annotator agreement.

### 5.3 Task-Specific Metrics

- **Factuality**: accuracy, citation precision/recall.
- **Fluency**: perplexity, human ratings.
- **Coherence**: logical consistency checks.
- **Helpfulness**: task completion, user satisfaction.

## 9. Open Problems

1. **Reliable reasoning**: multi-step logical inference with verifiable correctness.
2. **Grounded generation**: outputs faithful to retrieved/provided context.
3. **Uncertainty quantification**: calibrated confidence estimates.
4. **Long-horizon agents**: maintain coherence and goal-directedness over extended tasks.
5. **Interpretability**: understand internal representations and decision processes.
6. **Efficient alignment**: align models without sacrificing capability or diversity.
7. **Multimodal reasoning**: integrate visual, audio, and textual reasoning.

## 10. From Chatbot to Infrastructure: A Capability Assessment

A fair assessment of LLM capabilities as of late 2026 must separate demonstrations from reliability [ESTABLISHED]:

- **Impressive but brittle**: frontier models routinely solve tasks that were impossible two years ago, yet fail unpredictably on slight rephrasings, adversarial framings, or out-of-distribution inputs.
- **Expert-amplification, not replacement**: the strongest documented use cases augment skilled professionals (lawyers drafting, programmers completing, analysts summarizing) rather than autonomously performing expert work.
- **Asymmetric competence**: models are strong at breadth (many domains passably) and weak at depth (reliable correctness in any single domain without verification).
- **Metacognitive gaps**: models cannot reliably report what they know vs. don't know; verbalized confidence is uncorrelated with correctness at the individual level [ESTABLISHED].

These properties imply a deployment doctrine: pair LLMs with verification (execution, retrieval, human review), constrain their action space, and measure systems end-to-end rather than trusting component benchmarks. The gap between benchmark scores and production reliability is the central practical finding of the agentic-LLM literature [EMERGING].

## 11. Agentic Systems in Depth

### 11.1 The Agent Loop Formalized

An LLM agent can be described as a partially observable Markov decision process where the LLM policy π chooses actions (text responses, tool calls) given observation history. The ReAct pattern interleaves:

```
Thought: reason about current state and next step
Action: tool_name(args)
Observation: tool result
...repeat until done...
```

This structure emerged because pure chain-of-thought cannot access external information or execute actions; tool use grounds reasoning in the environment [ESTABLISHED].

### 11.2 Tool Use Mechanics

Modern LLM APIs support *function calling*: the model outputs structured JSON matching a provided schema (name, description, parameters). The runtime executes the function and returns the result as a tool message. Key engineering details:

- **Schema design**: clear names, descriptions, and parameter docs dominate model tool-selection accuracy more than model size in many cases [EMERGING].
- **Error handling**: tools fail; agents must interpret errors and retry or escalate—most agent failures trace to brittle error recovery, not planning [EMERGING].
- **Parallel vs sequential calls**: models can emit multiple calls per turn; runtimes must handle ordering dependencies.
- **Permissioning**: agents need scoped credentials; least-privilege tool design is a security requirement, not just engineering [ESTABLISHED].

### 11.3 Planning and Decomposition

- **Task decomposition**: prompting "break this into steps" works for shallow tasks; deep hierarchies need explicit plan data structures (e.g., a plan file the agent updates) [ESTABLISHED].
- **Tree search / LATS**: agents that maintain search trees over reasoning+action paths outperform linear ReAct on hard tasks at multiplied compute cost [EMERGING].
- **Reflection**: after failure, prompting the model to critique its trajectory and retry (Reflexion) yields modest gains; risk of rationalizing rather than correcting [EMERGING].
- **Long-horizon coherence**: agents drift from goals over 50+ steps; mitigations include periodic goal restatement, subgoal checkpoints, and external state trackers [EMERGING].

### 11.4 Multi-Agent Orchestration

Patterns observed in practice [EMERGING]:

- **Manager–worker**: orchestrator decomposes tasks, workers execute in parallel, manager synthesizes.
- **Debate/critique**: multiple agents argue or review each other's outputs; improves factuality on some tasks, multiplies cost.
- **Specialized roles**: planner, coder, tester, reviewer personas with different prompts.
- **Emergent coordination**: agents negotiating via shared message boards—research prototypes, not production patterns.

Empirical caveat: multi-agent gains are inconsistent; simple pipelines often beat elaborate agent societies, and token costs scale multiplicatively [ESTABLISHED].

## 12. Memory and Long-Horizon Architectures

Agent memory operates at multiple timescales [ESTABLISHED]:

- **Working memory**: the context window itself; managed by summarization, selective retention, and retrieval.
- **Episodic memory**: logs of past interactions, retrievable by embedding similarity; implemented via vector stores or files.
- **Semantic memory**: distilled facts (user preferences, project state) stored in structured notes or databases.
- **Procedural memory**: learned skills — fine-tuned adapters, prompt libraries, or code the agent writes for itself.

Research directions: memory consolidation (periodically summarizing episodic → semantic), memory editing (correcting stale facts), and forgetting (removing harmful or irrelevant memories) remain immature; most production agents use naive retrieval over unbounded logs, which degrades as history grows [ESTABLISHED]. The connection to cognitive architectures (ACT-R, Soar) and to Division 10's agent-memory topics is direct [ESTABLISHED].

## 13. Human Factors and Interaction Design

LLM capabilities are realized through interfaces; interaction design shapes effective capability [ESTABLISHED]:

- **Streaming vs. batch output**: streaming reduces perceived latency and enables interruption; batch enables post-hoc editing.
- **Citations and provenance UI**: surfacing sources is now standard for search-integrated assistants; citation click-through rates measure trust calibration [EMERGING].
- **Confidence signaling**: models that hedge appropriately ("I'm not sure, but...") produce better-calibrated user trust than uniformly confident systems, even at equal accuracy [EMERGING].
- **Error recovery UX**: when the model errs, can the user correct it cheaply? Systems that make correction easy (editable drafts, follow-up prompts) outperform one-shot generation on real tasks [ESTABLISHED].
- **Automation bias**: users over-trust fluent LLM output; documented in high-stakes domains (legal, medical, coding review) [ESTABLISHED]. Design countermeasures include mandatory review steps, uncertainty display, and provenance links [ESTABLISHED].

## 14. Domain-Specific Capability Profiles

LLM competence is highly uneven across domains; a useful mental model is "broad competence, shallow reliability" [ESTABLISHED]:

- **Strong**: boilerplate code, text transformation, summarization of clean documents, brainstorming, formatting tasks, common-knowledge QA with retrieval.
- **Moderate**: standard math/logic with CoT, well-documented APIs, routine legal/medical templating, translation of common language pairs.
- **Weak**: novel algorithm design, multi-file codebase reasoning at scale, specialized professional judgment (diagnosis, legal strategy), rare factual recall without retrieval, precise arithmetic, subtle humor/sarcasm detection.

The pattern reflects training data statistics more than reasoning depth: tasks well-represented in web text (code on GitHub, explanations on Stack Overflow) are strong; tasks requiring tacit expertise or rare data are weak [ESTABLISHED]. This has direct implications for deployment: match the task to the data distribution, and always verify outputs in weak domains [ESTABLISHED].

## 15. The Prompting Literature: From Art to Science

Prompting evolved from ad-hoc trial-and-error to a measurable engineering discipline [ESTABLISHED]:

- **Empirical findings**: instruction specificity, examples, and output-format constraints consistently improve performance; effects are model-specific and must be re-measured per model version.
- **Prompt sensitivity**: reordering examples, changing surface wording, or adding irrelevant context can flip outputs — a robustness problem for production systems.
- **Prompt injection as vulnerability**: the same mechanism that makes prompts powerful makes them exploitable; retrieved content containing "ignore previous instructions" hijacks agents — the defining security problem of the agentic era.
- **Emerging formalization**: DSPy-style declarative programming and automatic prompt optimization treat prompts as hyperparameters to be optimized against metrics rather than hand-crafted artifacts [EMERGING].

The durable lesson: prompting is interface design, not magic — effective prompts encode task structure, constraints, and output contracts that the model can reliably exploit [ESTABLISHED].

## 16. Capability Frontiers: Where the Boundary Is Moving

As of late 2026, several capability boundaries were actively shifting [EMERGING]:

- **Agentic coding**: models completing multi-file features, debugging, and refactoring with tool access; reliability improved substantially but remains below senior-engineer consistency on complex tasks.
- **Long-horizon research**: literature review, experiment design, and data analysis assistance; useful as copilots, unreliable as autonomous researchers.
- **Multimodal agents**: combining vision, code execution, and web access in single workflows; early commercial deployments show promise with human oversight.
- **Reasoning depth**: test-time compute scaling (extended chain-of-thought, verification loops) pushed math and logic benchmarks; whether this constitutes genuine reasoning or learned search remains contested.
- **Personalization**: memory-augmented assistants adapting to individual users; privacy and consistency challenges limit deployment.

The pattern: capabilities expand fastest where (a) tasks decompose into verifiable steps, (b) tools provide grounding, and (c) human oversight can catch errors cheaply [ESTABLISHED].

## 17. Conclusion / Synthesis

LLMs are powerful general-purpose tools with broad capabilities across language tasks. Prompting has emerged as a key skill for eliciting desired behaviors. Agentic systems extend LLMs with tools and memory for complex tasks. However, fundamental limitations—hallucination, reasoning gaps, bias, and calibration issues—persist and require careful mitigation. The field evolves rapidly; specific capabilities and benchmarks are dated snapshots. Responsible use requires understanding both capabilities and limitations.

## Cross-References

- Chapter 031 (Generative AI Foundations; AIIS-06-031) — probabilistic foundations.
- Chapter 033 (Large Language Models; AIIS-06-033) — architecture and training.
- Chapter 034 (Multimodal Foundation Models; AIIS-06-034) — multimodal and RAG systems.
- Chapter 036 (Linguistic Foundations; AIIS-07-036) — linguistic theory underlying NLP.
- Chapter 037 (Language Representations; AIIS-07-037) — embeddings and contextual representations.
- Division 10 (Autonomous Agents) — agent architectures and multi-agent systems.

## References / Further Reading

- Brown, T., et al. "Language Models are Few-Shot Learners." NeurIPS 2020.
- Wei, J., et al. "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models." NeurIPS 2022.
- Yao, S., et al. "ReAct: Synergizing Reasoning and Acting in Language Models." ICLR 2023.
- OpenAI. "GPT-4 Technical Report." arXiv 2023.
- Anthropic. "Constitutional AI: Harmlessness from AI Feedback." arXiv 2022.
- Liu, N. F., et al. "Lost in the Middle: How Language Models Use Long Contexts." TACL 2024.
- Lin, S., et al. "TruthfulQA: Measuring How Models Mimic Human Falsehoods." ACL 2022.
- Zheng, L., et al. "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena." NeurIPS 2023.
- Madaan, A., et al. "Self-Refine: Iterative Refinement with Self-Feedback." NeurIPS 2023.
- Guo, C., et al. "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning." arXiv 2025.
