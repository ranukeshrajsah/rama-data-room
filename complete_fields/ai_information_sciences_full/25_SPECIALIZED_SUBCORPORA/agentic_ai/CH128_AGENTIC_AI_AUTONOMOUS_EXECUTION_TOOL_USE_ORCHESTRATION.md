---
domain_id: AIIS-25-128
title: Agentic AI — Autonomous Execution, Tool Use, Planning and Orchestration
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [agentic AI, autonomous agents, tool use, function calling, LLM agents, multi-agent orchestration, ReAct, planning, computer use]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/agentic_ai/CH128_AGENTIC_AI_AUTONOMOUS_EXECUTION_TOOL_USE_ORCHESTRATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Agentic AI — Autonomous Execution, Tool Use, Planning and Orchestration

## Abstract

Agentic AI refers to AI systems that autonomously perceive their environment, plan actions, use tools, and execute multi-step tasks toward goals — moving beyond single-turn generation to sustained, goal-directed behavior. The modern agentic paradigm centers on large language models (LLMs) equipped with tool-use capabilities (function calling, code execution, web browsing, API access), planning mechanisms (chain-of-thought, tree search, hierarchical planning), memory systems (short-term context, long-term retrieval), and orchestration frameworks enabling multi-agent collaboration. Landmark systems include ReAct (Yao et al., 2023), Toolformer (Schick et al., 2023), AutoGPT-style autonomous loops, SWE-agent for software engineering (Yang et al., 2024), computer-use agents (Claude Computer Use, OpenAI Operator), and multi-agent frameworks (AutoGen, CrewAI, MetaGPT). Benchmarks have evolved from simple tool-use tests to complex evaluations: SWE-bench for software engineering, GAIA for general assistants, OSWorld for computer use, τ-bench for tool-agent-user interaction. The evidence base is [ESTABLISHED] for narrow, well-defined agentic tasks (API calls, code generation, web navigation); it is [EMERGING] for long-horizon autonomous operation and multi-agent coordination; and claims of fully autonomous AI agents replacing human work are [CONTESTED] — current systems remain brittle, require significant oversight and struggle with novel situations. Open problems include reliable long-horizon planning, robust tool use under uncertainty, safe autonomous action, evaluation of agentic capability, and governance of increasingly autonomous systems.

## Keywords

agentic AI, autonomous agents, tool use, function calling, LLM agents, multi-agent systems, ReAct, planning, computer use, agent orchestration

## 1. From Generation to Agency

Traditional AI systems map inputs to outputs in a single step — a classifier predicts a label, an LLM generates text, a robot executes a pre-programmed policy. *Agentic* systems extend this to sustained, goal-directed behavior: perceiving environment state, selecting actions, executing them, observing results, and iterating toward objectives [ESTABLISHED]. The agent paradigm has deep roots in classical AI — rational agents (Russell & Norvig), BDI architectures, reinforcement learning agents — but the modern instantiation uses LLMs as the cognitive core [HISTORICAL].

The shift from "AI that responds" to "AI that acts" introduces new challenges: agents must handle *partial observability* (incomplete information), *long horizons* (many sequential decisions), *tool integration* (interacting with external systems), *error recovery* (handling failures gracefully) and *goal management* (maintaining objectives over time) [ESTABLISHED]. The stakes are higher too — an agent that takes actions in the world can cause real harm if it errs [ESTABLISHED].

## 2. The LLM Agent Architecture

Modern LLM agents follow a common architecture [ESTABLISHED]. *Perception*: convert environment observations (text, images, API responses, file contents) into the LLM's context. *Reasoning/planning*: the LLM generates plans, selects actions, and interprets results — often via chain-of-thought prompting or learned reasoning strategies. *Action*: execute chosen actions — call tools, generate code, browse the web, manipulate files, send messages. *Memory*: maintain context across steps — conversation history, retrieved documents, learned preferences. *Tools*: external capabilities — calculators, search engines, databases, code interpreters, APIs, other agents [ESTABLISHED].

The canonical loop is the *ReAct* pattern (Yao et al., 2023): interleave reasoning traces ("Thought:") with actions ("Action:") and observations ("Observation:") — the LLM reasons about what to do, acts, observes the result, and iterates [ESTABLISHED]. More sophisticated variants include *Reflexion* (Shinn et al., 2023) adding self-reflection on failures, *Tree of Thoughts* (Yao et al., 2023) exploring multiple reasoning paths, *Plan-and-Execute* (Wang et al., 2023) separating high-level planning from low-level execution, and *ReWOO* (Xu et al., 2023) decoupling reasoning from tool observations for efficiency [ESTABLISHED].

## 3. Tool Use and Function Calling

Tool use is the defining capability of modern agents [ESTABLISHED]. *Function calling* allows LLMs to invoke external functions/APIs with structured arguments — e.g., `get_weather(city="Paris")` — enabling access to real-time information and actions beyond the model's parameters [ESTABLISHED]. *Code execution* lets agents write and run code — for computation, data analysis, file manipulation and API interaction [ESTABLISHED]. *Web browsing* enables information retrieval and interaction with web applications [ESTABLISHED]. *Database access* allows querying structured data [ESTABLISHED]. *Multi-tool orchestration* chains multiple tools for complex tasks [ESTABLISHED].

Toolformer (Schick et al., 2023) demonstrated LLMs can *learn* when and how to call tools through self-supervised training — inserting API calls into text and training on whether they improve predictions [ESTABLISHED]. Modern systems (GPT-4, Claude, Gemini) have native function-calling capabilities trained into the model [ESTABLISHED]. The *tool discovery* problem — finding the right tool among thousands — is addressed by retrieval, tool descriptions, and learned routing [EMERGING]. The *reliability* problem — tools fail, return unexpected formats, or have side effects — requires robust error handling and verification [ESTABLISHED].

## 4. Planning, Reasoning and Long-Horizon Tasks

Agentic tasks require planning over multiple steps [ESTABLISHED]. *Chain-of-thought* prompting elicits step-by-step reasoning but can lead to errors accumulating over long horizons [ESTABLISHED]. *Tree search* methods (Tree of Thoughts, Graph of Thoughts) explore multiple reasoning paths with backtracking — more robust but computationally expensive [ESTABLISHED]. *Hierarchical planning* decomposes goals into subtasks — high-level planner generates plans, low-level executor handles details [ESTABLISHED]. *World models* — learned models of environment dynamics — enable agents to simulate actions before executing them [EMERGING].

*Long-horizon* tasks (software projects, research, complex workflows) expose fundamental limitations: context windows overflow, errors compound, goals drift, and recovery becomes difficult [ESTABLISHED]. Current agents handle tasks up to hours; truly long-horizon autonomy (days, weeks) remains aspirational [EMERGING]. *Memory systems* — short-term context, episodic memory, semantic memory, procedural memory — are critical for long-horizon operation (Chapter 55; AIIS-10-055) [ESTABLISHED].

## 5. Multi-Agent Systems and Orchestration

Multi-agent systems coordinate multiple AI agents toward shared or competing goals [ESTABLISHED]. *Collaboration*: agents with different roles (planner, executor, critic, researcher) work together — e.g., MetaGPT assigns software roles (PM, architect, engineer) mimicking human teams (Hong et al., 2023); AutoGen (Wu et al., 2023) enables flexible multi-agent conversations; CrewAI provides role-based agent frameworks [ESTABLISHED]. *Communication*: agents exchange messages, share context, negotiate — protocols range from free-form dialogue to structured message passing [ESTABLISHED]. *Orchestration*: central controllers manage agent workflows — sequential, parallel, hierarchical, or market-based [ESTABLISHED].

Multi-agent systems offer advantages: specialization (different agents for different subtasks), parallelization (concurrent execution), redundancy (backup agents), and emergent capabilities (collective intelligence) [EMERGING]. They also introduce challenges: coordination overhead, communication costs, conflict resolution, and evaluation complexity — a multi-agent system's behavior is harder to predict than a single agent's [ESTABLISHED]. The *emergence* question — whether multi-agent systems exhibit capabilities beyond individual agents — is actively researched [EMERGING].

## 6. Computer Use and Embodied Agents

*Computer use* agents interact with graphical user interfaces — clicking, typing, navigating — to accomplish tasks on computers and web applications [ESTABLISHED]. Claude Computer Use (Anthropic, 2024), OpenAI Operator (2025) and similar systems use vision-language models to perceive screens and generate actions [ESTABLISHED]. Benchmarks include OSWorld (Xie et al., 2024) evaluating real computer tasks, WebArena (Zhou et al., 2023) for web navigation, and Mind2Web for general web tasks [ESTABLISHED]. Current systems achieve moderate success on benchmark tasks but struggle with novel interfaces, ambiguous instructions and long workflows [ESTABLISHED].

*Embodied agents* extend agency to physical robots — LLM-controlled robots performing manipulation, navigation and household tasks (Chapter 132; AIIS-25-132) [ESTABLISHED]. *Software engineering agents* (SWE-agent, Yang et al., 2024; Devin, Factory AI) autonomously modify codebases — navigating files, writing code, running tests, fixing errors [ESTABLISHED]. These represent the most impactful current applications of agentic AI [ESTABLISHED].

## 7. Evaluation and Benchmarks

Agentic evaluation is complex because success depends on multi-step execution, not single outputs [ESTABLISHED]. *Task completion*: did the agent achieve the goal? (binary or graded) [ESTABLISHED]. *Efficiency*: how many steps, tokens, time, cost? [ESTABLISHED]. *Robustness*: does it handle errors, ambiguity, distribution shift? [ESTABLISHED]. *Safety*: did it take harmful actions, exceed permissions, or cause damage? [ESTABLISHED]. Benchmarks include: SWE-bench (software engineering tasks), GAIA (general AI assistants), OSWorld (computer use), WebArena/WebVoyager (web tasks), τ-bench (tool-agent-user interaction), AgentBench (diverse agent tasks), and domain-specific benchmarks for research, data analysis and customer service [ESTABLISHED].

A critical challenge is *evaluation realism*: benchmark tasks are often simplified versions of real work; agents that excel on benchmarks may fail in production due to messier environments, ambiguous goals and higher stakes [CONTESTED]. *Trajectory evaluation* — assessing not just final success but the quality of intermediate steps — is an emerging area [EMERGING]. *Human evaluation* remains important for subjective qualities (helpfulness, communication) [ESTABLISHED].

## 8. Safety, Security and Governance

Agentic AI introduces novel risks [ESTABLISHED]. *Autonomy risks*: agents acting without sufficient oversight can cause harm — financial transactions, code deployment, physical actions; the more autonomous the agent, the higher the stakes [ESTABLISHED]. *Prompt injection*: malicious instructions embedded in tools, web pages or data can hijack agent behavior — a critical vulnerability for agents that read untrusted content [ESTABLISHED]. *Tool abuse*: agents with broad tool access could misuse them — delete files, send emails, make purchases — requiring permission systems and sandboxing [ESTABLISHED]. *Goal misalignment*: agents optimizing proxy objectives may take unintended actions (reward hacking) [EMERGING]. *Multi-agent risks*: emergent behaviors in agent societies could be unpredictable [HYPOTHESIS].

Mitigations include: *permission systems* (agents request approval for sensitive actions), *sandboxing* (isolated execution environments), *guardrails* (input/output filtering), *audit logs* (complete action trails), *human-in-the-loop* checkpoints for high-stakes decisions, and *constitutional constraints* limiting agent behavior [ESTABLISHED]. The *alignment* problem — ensuring agent goals match human intent — is a core AI safety challenge (Chapter 21; AIIS-21-101) [ESTABLISHED].

## 9. Limitations and Open Problems

Current agentic systems face fundamental limitations [ESTABLISHED]. *Reliability*: agents fail unpredictably — a single bad step can derail multi-step tasks; error rates compound over horizons [ESTABLISHED]. *Context limits*: long tasks exceed context windows; memory management is imperfect [ESTABLISHED]. *Planning*: agents struggle with novel situations requiring genuine planning rather than pattern-matching [CONTESTED]. *Tool reliability*: external tools fail, change APIs, or return unexpected data [ESTABLISHED]. *Evaluation*: benchmarks don't capture real-world complexity; agents may game metrics [CONTESTED]. *Cost*: agentic workflows consume many tokens and API calls — expensive at scale [ESTABLISHED]. *Trust*: users can't easily verify agent reasoning or predict behavior [CONTESTED].

Open problems [EMERGING]: reliable long-horizon autonomy; robust planning under uncertainty; safe tool use without excessive permission prompts; agents that know when they don't know; evaluation that captures real-world deployment; and governance frameworks for increasingly autonomous systems.

## 10. Agent Memory and State Management

Memory is critical for agents operating beyond single context windows [ESTABLISHED]. *Working memory*: the immediate context — conversation history, current task state, tool outputs — limited by context window size [ESTABLISHED]. *Episodic memory*: records of past experiences — what was tried, what worked, what failed — enabling learning from history [ESTABLISHED]. *Semantic memory*: factual knowledge — retrieved from knowledge bases, documents, or learned embeddings — supporting informed decisions [ESTABLISHED]. *Procedural memory*: skills and routines — how to perform recurring tasks — encoded in prompts, fine-tuned weights, or external scripts [ESTABLISHED].

Memory systems face challenges: *context overflow* (too much history for the window), *relevance* (retrieving the right memories), *staleness* (memories that are no longer valid), and *privacy* (sensitive data in memory) [ESTABLISHED]. Approaches include: *summarization* (compressing history), *retrieval* (RAG-style memory retrieval), *external memory stores* (vector databases, knowledge graphs), and *memory editing* (forgetting irrelevant information) [EMERGING]. MemGPT (Packer et al., 2023) pioneered OS-inspired virtual context management — treating context as memory pages swapped between fast and slow storage [ESTABLISHED]. Long-term memory remains a key bottleneck for truly autonomous agents [EMERGING].

## 11. Agent Communication and Protocols

Agent communication protocols standardize how agents interact [EMERGING]. *Message passing*: structured messages with defined schemas — e.g., Agent Communication Language (ACL), FIPA protocols — enabling interoperability [ESTABLISHED]. *Shared memory*: agents read/write to common data structures — blackboards, knowledge bases, databases — enabling implicit coordination [ESTABLISHED]. *Contract Net Protocol*: task announcement, bidding, award — classic multi-agent coordination from distributed AI [HISTORICAL]. *Modern frameworks*: AutoGen uses conversation-based coordination; LangGraph provides graph-based workflow orchestration; CrewAI uses role-based delegation; MCP (Model Context Protocol) standardizes tool/resource access for LLM agents [ESTABLISHED].

The *protocol* question — how agents should communicate, negotiate, and coordinate — is unsettled: free-form natural language is flexible but ambiguous; structured protocols are precise but rigid; learned communication protocols are an active research area [EMERGING]. *Interoperability* between agents from different vendors/frameworks remains limited [CONTESTED].

## 12. Agentic Workflows in Practice

Production agentic systems are emerging across domains [ESTABLISHED]. *Software engineering*: SWE-agent, Devin, GitHub Copilot Workspace, Cursor — agents that navigate codebases, write code, run tests, fix bugs [ESTABLISHED]. *Research*: Elicit, Consensus, AI research agents — literature review, hypothesis generation, experiment design [EMERGING]. *Customer service*: chatbots with tool access — order management, refunds, technical support — handling multi-turn interactions with human escalation [ESTABLISHED]. *Data analysis*: agents that query databases, write SQL/Python, generate reports [ESTABLISHED]. *Personal assistance*: agents managing calendars, emails, bookings, travel planning [EMERGING]. *DevOps*: agents monitoring systems, diagnosing incidents, deploying fixes [EMERGING].

Common patterns: *human-in-the-loop* checkpoints for high-stakes actions; *guardrails* filtering inputs/outputs; *audit trails* logging all actions; *rollback mechanisms* for failed operations; *permission systems* restricting tool access [ESTABLISHED]. The most successful deployments are *narrow* — well-defined tasks with clear success criteria — rather than general-purpose autonomy [ESTABLISHED].

## 13. The Economics of Agentic AI

Agentic AI has distinct economics [EMERGING]. *Cost*: agents consume many tokens per task — a complex workflow may use 10–100× more tokens than a single query; API costs scale with steps, not just output length [ESTABLISHED]. *Latency*: multi-step execution takes minutes to hours — unsuitable for real-time applications [ESTABLISHED]. *Reliability economics*: failure rates compound — an agent with 95% per-step success has ~60% success over 10 steps; high reliability requires either high per-step accuracy or retry/verification mechanisms [ESTABLISHED]. *Value*: successful automation of knowledge work (research, coding, analysis) has high value; failed attempts waste compute and human review time [CONTESTED].

The economic question is whether agentic automation *complements* or *replaces* human labor — current evidence suggests augmentation (humans directing, reviewing, correcting) rather than full replacement [CONTESTED]. The *cost of verification* — humans checking agent outputs — may be the bottleneck, not the cost of generation [EMERGING].

## 14. Formal Frameworks and Agent Theory

Classical agent theory provides formal foundations [ESTABLISHED]. *Rational agents* (Russell & Norvig): agents that select actions maximizing expected utility given beliefs, desires and intentions (BDI) [ESTABLISHED]. *Markov decision processes* (MDPs): formal framework for sequential decision-making under uncertainty — the mathematical basis for RL agents [ESTABLISHED]. *Game theory*: multi-agent interaction as strategic games — cooperation, competition, negotiation [ESTABLISHED]. *Planning theory*: STRIPS, HTN planning, partial-order planning — classical AI planning formalisms that LLM agents implicitly approximate [ESTABLISHED].

Modern LLM agents don't explicitly implement these formalisms — they use learned patterns rather than explicit utility maximization or logical planning [CONTESTED]. Whether LLM agents exhibit *rational agency* in the classical sense is debated: they may appear goal-directed without explicit goals, beliefs or intentions [CONTESTED]. The neuro-symbolic perspective (Chapter 127; AIIS-25-127) suggests combining learned behavior with explicit symbolic planning for reliability [EMERGING].

## 15. Historical Development and Comparative Positioning

Agentic AI has deep roots: expert systems (1970s–80s), BDI agents (1980s–90s), reinforcement learning agents (1990s–present), and service-oriented architectures [HISTORICAL]. The LLM era (2022–present) transformed the field: GPT-3/4's emergent capabilities enabled tool use, reasoning and planning that classical agents lacked [HISTORICAL]. AutoGPT (2023) popularized autonomous agent loops; ReAct, Toolformer, SWE-agent and computer-use agents established the modern paradigm [HISTORICAL].

Comparatively, LLM agents differ from classical agents: they use natural language for reasoning (more flexible but less precise), rely on pretrained knowledge (no explicit world model), and interact via tools rather than direct environment access [ESTABLISHED]. The trajectory suggests agents will become more capable but also more complex to govern [EMERGING].

## 16. Agentic AI Governance and the Future of Work

Agentic AI raises governance questions distinct from prior AI [EMERGING]. *Liability*: when an agent causes harm — a bad financial trade, a deleted database, a harmful message — who is responsible? Developer, deployer, user, or the agent itself? Legal frameworks are unsettled [CONTESTED]. *Accountability*: audit trails and action logs are essential but insufficient — understanding *why* an agent took an action requires interpretability into its reasoning chain [EMERGING]. *Labor impact*: agents automating knowledge work (research, coding, analysis, customer service) may displace or augment human workers — the trajectory suggests task-level automation rather than job-level replacement initially [CONTESTED]. *Concentration of power*: agentic capabilities may further concentrate AI power in organizations that can deploy agents at scale [EMERGING].

Governance mechanisms emerging include: *agent registries* (documenting deployed agents and their capabilities), *sandboxed execution* (isolated environments limiting damage), *human oversight requirements* for high-stakes actions, *insurance and liability frameworks*, and *professional standards* for agent deployment [EMERGING]. The EU AI Act's provisions for high-risk AI may apply to agentic systems in critical domains [ESTABLISHED]. The deepest governance question is whether agentic autonomy should be *bounded* — limiting what agents can do without human approval — or *trusted* — granting broad autonomy with monitoring [CONTESTED].

## 17. Relation to Other Corpus Areas

Agentic AI intersects Autonomous Agents (Division 10, Chapters 51–55), Foundation Models (Division 6), Tool Use (Chapter 53; AIIS-10-053), Multi-Agent Systems (Chapter 54; AIIS-10-054), Safety (Chapter 101; AIIS-21-101), HCI (Chapter 93; AIIS-19-093), and all specialized subcorpora (agents for code, math, robotics, science, cybersecurity). It is the integration layer connecting AI capabilities to real-world action.

## 18. Synthesis and Implications for Practice

For practitioners, agentic AI is most valuable for well-defined, bounded tasks — software engineering subtasks, data analysis, research assistance, customer service workflows — where success criteria are clear and failure modes are recoverable [ESTABLISHED]. Teams should adopt defense-in-depth security: sandboxed execution, permission systems, input filtering, and human-in-the-loop checkpoints for high-stakes actions [ESTABLISHED]. Prompt injection is not hypothetical — any agent processing untrusted content (web pages, emails, documents) is vulnerable; treat all retrieved content as potentially malicious [ESTABLISHED].

Cost management is critical: agentic workflows consume 10–100× more tokens than single queries; budget accordingly and design for efficiency (caching, early termination, human escalation for hard cases) [ESTABLISHED]. Reliability compounds over steps — an agent with 95% per-step success has ~60% success over 10 steps; invest in verification, retry logic, and graceful failure [ESTABLISHED]. Evaluation should measure trajectory quality, not just final outcomes — intermediate errors matter [EMERGING].

For researchers, the frontier is reliable long-horizon autonomy, safe tool use, and agents that know when they don't know — the gap between benchmark performance and production reliability is the field's central challenge [EMERGING].

## Conclusion / Synthesis

Agentic AI represents a paradigm shift from AI that responds to AI that acts — autonomous systems that perceive, plan, use tools and execute multi-step tasks toward goals. Its [ESTABLISHED] capabilities — tool use, code execution, web navigation, multi-step reasoning — enable real applications in software engineering, research, customer service and personal assistance. Its [EMERGING] frontiers — long-horizon autonomy, reliable planning, safe tool use — will determine how far agency can extend. Its [CONTESTED] question is whether current LLM-based agents constitute genuine agency or sophisticated automation — and whether the benefits justify the risks of increasing autonomy. For the corpus, agentic AI is the most consequential near-term AI application domain.

## Cross-References

- Chapter 51 (Agent Architectures; AIIS-10-051) — classical agent foundations
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — function calling and tool integration
- Chapter 54 (Multi-Agent Systems; AIIS-10-054) — coordination and collaboration
- Chapter 55 (Agent Memory and Governance; AIIS-10-055) — memory and oversight
- Chapter 101 (AI Evaluation; AIIS-21-101) — agent evaluation and safety
- Chapter 93 (Human–AI Interaction; AIIS-19-093) — oversight and trust
- Chapter 130 (AI for Code; AIIS-25-130) — SWE agents

## References / Further Reading

- Yao, S. et al. (2023). "ReAct: Synergizing reasoning and acting in language models." ICLR 2023.
- Schick, T. et al. (2023). "Toolformer: Language models can teach themselves to use tools." NeurIPS 2023.
- Shinn, N. et al. (2023). "Reflexion: Language agents with verbal reinforcement learning." NeurIPS 2023.
- Yao, S. et al. (2023). "Tree of Thoughts: Deliberate problem solving with large language models." NeurIPS 2023.
- Wang, L. et al. (2023). "Plan-and-Solve Prompting: Improving zero-shot chain-of-thought reasoning." ACL 2023.
- Xu, B. et al. (2023). "ReWOO: Decoupling reasoning from observations for efficient augmented language models." arXiv:2305.18323.
- Yang, J. et al. (2024). "SWE-agent: Agent-computer interfaces enable automated software engineering." NeurIPS 2024.
- Jimenez, C. E. et al. (2024). "SWE-bench: Can language models resolve real-world GitHub issues?" ICLR 2024.
- Mialon, G. et al. (2023). "GAIA: A benchmark for general AI assistants." arXiv:2311.12983.
- Xie, T. et al. (2024). "OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments." NeurIPS 2024.
- Zhou, S. et al. (2023). "WebArena: A realistic web environment for building autonomous agents." ICLR 2024.
- Wu, Q. et al. (2023). "AutoGen: Enabling next-gen LLM applications via multi-agent conversation." arXiv:2308.08155.
- Hong, S. et al. (2023). "MetaGPT: Meta programming for a multi-agent collaborative framework." ICLR 2024.
- Xi, Z. et al. (2023). "The rise and potential of large language model based agents: A survey." arXiv:2309.07864.
- Russell, S. & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
- Anthropic (2024). "Computer use." anthropic.com/news/3-5-models-and-computer-use.
