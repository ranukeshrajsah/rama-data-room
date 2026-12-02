---
id: multi-agent-systems
title: "Multi-Agent AI Systems: Collaboration, Competition, and Coordination"
domain: generative_ai
subdomain: agents
abstract: "A comprehensive treatise on multi-agent LLM systems: agent roles, communication protocols, orchestration frameworks, debate and ensemble methods, and applications in complex task solving."
keywords: ["multi-agent", "LLM agents", "agent collaboration", "orchestration", "debate", "ensemble", "coordination", "multi-agent systems"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Hong, S. et al. (2024). MetaGPT: Meta programming for multi-agent collaborative framework. ICLR 2024."
  - "Wu, Q. et al. (2023). AutoGen: Enabling next-gen LLM applications via multi-agent conversation. arXiv:2308.08155."
  - "Liang, T. et al. (2023). Encouraging divergent thinking in large language models through multi-agent debate. arXiv:2305.19118."
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/12_multi_agent_systems.md
document_type: document
last_reviewed: 2026-11-25
---

# Multi-Agent AI Systems

## Why multiple agents?

Single LLM agents have limitations: context constraints, single perspective, no specialization. **Multi-agent systems** decompose tasks across specialized agents.

### Benefits

- **Specialization**: each agent excels at specific role.
- **Parallelization**: agents work simultaneously on subtasks.
- **Diverse perspectives**: multiple viewpoints improve decision quality.
- **Scalability**: handle complex tasks beyond single agent capacity.
- **Robustness**: redundancy, error correction through debate.

## Agent roles

### Common roles

- **Planner**: decomposes task into subtasks.
- **Executor**: performs specific actions.
- **Critic/Reviewer**: evaluates outputs, provides feedback.
- **Researcher**: gathers information.
- **Coder**: writes code.
- **Tester**: validates solutions.
- **Orchestrator**: coordinates agents, manages workflow.

### Role specialization

Each agent may use different:
- **Models**: different LLMs for different strengths.
- **Prompts**: role-specific instructions.
- **Tools**: specialized tool access.
- **Memory**: separate context windows.

## Communication protocols

### Message passing

Agents communicate via structured messages:

```
Agent A → Agent B: "Task: analyze data"
Agent B → Agent A: "Result: [analysis]"
```

### Shared memory

Agents access common knowledge base:
- **Blackboard**: shared workspace for intermediate results.
- **Vector database**: shared semantic memory.

### Debate/discussion

Agents argue different positions, converge on consensus:
- **Multi-agent debate** (Liang et al., 2023): agents generate arguments, rebut, refine.
- **Red team/blue team**: adversarial evaluation.

## Orchestration frameworks

### AutoGen (Microsoft)

Wu et al. (2023): conversational framework for multi-agent LLM applications.

- **Conversable agents**: agents that communicate via messages.
- **Group chat**: multiple agents in conversation.
- **Human-in-the-loop**: humans can participate.

### MetaGPT

Hong et al. (2024): meta-programming for multi-agent collaboration.

- **SOPs** (Standard Operating Procedures): encode workflows.
- **Role specialization**: PM, architect, engineer roles.
- **Structured communication**: standardized message formats.

### CrewAI

Role-based agent framework — define agents with roles, goals, backstories.

### LangGraph

Graph-based orchestration — define agent workflows as directed graphs.

## Multi-agent patterns

### Supervisor pattern

Central supervisor agent delegates to worker agents, aggregates results.

### Hierarchical pattern

Manager agents delegate to sub-managers, who delegate to workers.

### Peer-to-peer pattern

Agents communicate directly, no central coordinator.

### Market-based pattern

Agents bid on tasks, auction determines assignment.

## Applications

### Software development

- **MetaGPT**: generate software from requirements.
- **ChatDev**: virtual software company with specialized roles.
- **Code review**: multiple agents review different aspects.

### Research

- **Literature review**: agents search, summarize, synthesize.
- **Experiment design**: agents propose, critique, refine experiments.
- **Data analysis**: agents analyze different aspects.

### Content creation

- **Writing**: planner, writer, editor agents.
- **Design**: creative, technical, marketing perspectives.

### Decision making

- **Investment**: analysts with different strategies debate.
- **Policy**: multiple stakeholders provide perspectives.

## Multi-agent debate

Liang et al. (2023): multiple agents debate to improve reasoning.

### Process

1. Agents generate initial answers independently.
2. Agents see others' answers, generate rebuttals.
3. Iterate until convergence or max rounds.
4. Final answer: majority vote or synthesis.

### Benefits

- **Diverse perspectives**: reduces individual biases.
- **Error correction**: agents catch each other's mistakes.
- **Improved reasoning**: debate forces justification.

### Limitations

- **Cost**: multiple agent calls per task.
- **Convergence**: may not converge, may reinforce errors.
- **Sycoophancy**: agents may agree too easily.

## Ensemble methods

### Mixture of agents

Combine outputs from multiple agents:
- **Voting**: majority vote.
- **Weighted averaging**: weight by confidence.
- **Meta-learner**: learn optimal combination.

### Self-consistency

Generate multiple reasoning paths, select most consistent answer.

## Challenges

### Coordination overhead

Multiple agents require coordination — communication, synchronization.

### Cost

Multiple LLM calls per task — expensive for complex workflows.

### Reliability

Errors compound across agents — one agent's mistake affects others.

### Evaluation

Hard to evaluate multi-agent system performance — need end-to-end metrics.

## Historical context

- **2023**: AutoGen, MetaGPT — multi-agent frameworks emerge.
- **2024**: Multi-agent debate, hierarchical systems.
- **Present**: multi-agent systems active research, production deployments.

## References within the treatise

Hong et al. (2024) MetaGPT; Wu et al. (2023) AutoGen; Liang et al. (2023) multi-agent debate; Guo et al. (2024) multi-agent systems survey; Park et al. (2023) generative agents.

## Formal framing: multi-agent as Dec-POMDP

A multi-agent LLM system can be modeled as a **decentralized partially observable Markov decision process (Dec-POMDP)**:

- Each agent `i` has observation `o_i` (its own context window — it cannot see other agents' full histories).
- Joint action `a = (a_1,...,a_n)` where each `a_i` is a message or tool call.
- Shared environment state evolves based on joint actions.
- Each agent maximizes its own return `R_i`, which may or may not align with the global objective.

Two consequences follow immediately:

1. **Partial observability is the norm**: agent B only knows what agent A *told* it. Communication isn't just coordination — it's how information enters each agent's belief state. A message is simultaneously an action and an observation channel.
2. **Incentive alignment matters**: if agents have separate objectives (e.g., a "sales" agent and a "compliance" agent), the joint outcome can be Pareto-suboptimal even when each agent acts rationally. Role prompts encode soft incentives; the orchestrator enforces hard constraints.

In practice, most systems sidestep game theory: roles are prompt-engineered, communication is structured (not free-form negotiation), and the orchestrator imposes a workflow DAG. The Dec-POMDP view is most useful for *analyzing failure modes* — e.g., when two agents' messages contradict each other, it's a partial-observability problem.

## Communication protocols in detail

### Structured message schemas

Free-form chat between agents is flexible but hard to debug and easy to derail. Production systems use typed messages:

```
Message = {
  "type": "task_assignment" | "result" | "critique" | "handoff" | "escalation",
  "from": agent_id,
  "to": agent_id | "broadcast",
  "payload": {...type-specific fields...},
  "trace_id": "..."          # for end-to-end audit
}
```

Typed protocols let the orchestrator enforce workflow invariants: a "result" message is only valid in response to a "task_assignment"; a "handoff" must include required artifacts.

### Blackboard architecture

All agents read/write a shared structured store rather than messaging pairwise:

- **Write**: agents post intermediate artifacts (findings, code, critiques) with metadata.
- **Read**: agents query the blackboard by type, recency, or embedding similarity.
- **Advantage**: no point-to-point bottlenecks; any agent can pick up unclaimed subtasks.
- **Risk**: uncontrolled writes create noise; needs write-schemas and garbage collection.

### Debate protocol mechanics

Multi-agent debate (Liang et al., 2023) follows a round structure:

```
Round 0: each agent independently answers → {a_1^0, ..., a_n^0}
Round k: each agent sees all others' round-(k−1) answers,
         generates rebuttal/updated answer → {a_1^k, ..., a_n^k}
Stop:    consensus (all answers agree) or k = K_max
Final:   majority vote or judge-agent synthesis
```

Empirically, debate helps most on problems with **verifiable intermediate structure** (math, logic, factual QA with a known answer) where wrong answers contain detectable inconsistencies. On open-ended tasks, debate can amplify shared biases — six copies of the same base model tend to make correlated errors, so "diverse perspectives" requires genuinely different models, prompts, or retrieved evidence, not just different agent names.

## Orchestration patterns: detailed comparison

| Pattern | Topology | Strengths | Weaknesses | Best for |
|---|---|---|---|---|
| Supervisor | Star: orchestrator → workers | Simple, controllable, easy HITL | Orchestrator bottleneck/context | Most production systems |
| Hierarchical | Tree of managers | Scales to many agents, division of labor | Coordination cost, latency | Large org-style workflows |
| Peer-to-peer | Mesh | Flexible, no single point of failure | Hard to guarantee termination, debugging | Research/exploration |
| Market/auction | Bid-based assignment | Efficient allocation under capacity constraints | Overhead, strategic bidding pathologies | Resource-constrained scheduling |
| Pipeline | Sequential stages | Predictable, easy to eval per stage | No parallelism, brittle to stage failure | Document processing, ETL-like tasks |
| Swarm | Emergent, local rules | Robust, adaptive | Unpredictable, hard to certify | Simulation, games |

### Supervisor pattern anatomy

The orchestrator maintains a task queue and worker registry. Each dispatch includes: task spec, relevant context slice, tool permissions, and expected output schema. The supervisor aggregates results, detects conflicts (two workers disagree → escalate to debate or human), and decides the next dispatch. The supervisor's context is the scarce resource — good designs give it *summaries* of worker outputs, not raw transcripts.

### Hierarchical decomposition example

A "build me a SaaS app" request:

```
CEO agent → decomposes into: product spec, architecture, frontend, backend, tests
  PM agent → writes spec, reviews deliverables against it
  Architect → produces system design, API contracts
  Engineers (parallel) → implement frontend/backend per contract
  QA agent → runs tests, files bug reports back to engineers
  Release agent → packages, documents
```

Each manager only sees its subtree's summaries — this is how context limits are managed: information flows up compressed, flows down as needed.

## MetaGPT and SOP-driven collaboration

MetaGPT's key insight: software teams already have **Standard Operating Procedures** — role definitions, document formats, handoff rules. Encoding these as prompts gives structure that free-form agent chat lacks:

1. **User requirement** → Product Manager agent writes a PRD (structured markdown).
2. PRD → Architect agent writes system design + API specs.
3. Specs → Engineers write code modules in parallel.
4. Code → QA writes and runs tests; failures loop back.

Each handoff is a *typed artifact* (PRD, design doc, code, test report) with a defined schema — the "communication protocol" is document exchange, not conversation. This dramatically reduces ambiguity vs. agents chatting freely, at the cost of rigidity: novel tasks outside the SOP need human intervention or custom workflows.

## AutoGen conversation patterns

AutoGen models multi-agent interaction as **conversable agents** exchanging messages in group chats or directed pairs. Useful patterns:

- **Sequential chat**: agents take turns in fixed order (planner → coder → critic).
- **Group chat** with speaker selection: a selector function picks the next speaker based on context (dynamic, flexible).
- **Nested chats**: one agent can spawn a sub-conversation with other agents to solve a subproblem, then report back — recursion as a coordination primitive.
- **Human-in-the-loop**: `user_proxy` agent that can approve, edit, or redirect at any turn.

## Ensemble and aggregation methods

### Self-consistency (single-agent multi-sample)

Sample `k` independent reasoning traces (temperature > 0), extract each final answer, take the majority vote. Wang et al. (2022) showed this substantially improves math/logic accuracy — it's the cheapest "multi-agent" method since samples can be generated in parallel and need no communication.

### Mixture-of-agents

Different agents produce candidate outputs; an aggregator synthesizes or selects:

- **Voting/weighted**: each agent's vote weighted by historical accuracy on similar tasks.
- **LLM judge**: a meta-agent scores candidates on rubric (correctness, completeness, style).
- **Synthesis**: aggregator merges complementary parts (agent A's analysis + agent B's recommendations).

### When ensembles fail

If all agents share the same base model and similar prompts, their errors are correlated — voting among correlated voters amplifies rather than cancels errors. Diversity must come from somewhere real: different models, different retrieval corpora, different reasoning strategies (e.g., one agent does chain-of-thought, another does retrieval-first, another critiques).

## Worked example: code review multi-agent system

Task: review a pull request.

1. **Orchestrator** receives PR diff, spawns three reviewers in parallel:
   - *Security reviewer*: prompt focuses on injection, auth, secrets → finds SQL injection in `user.py:42`.
   - *Performance reviewer*: focuses on complexity, N+1 queries → flags O(n²) loop.
   - *Style reviewer*: lint conventions, naming → 3 minor issues.
2. Results post to blackboard as typed `critique` messages.
3. **Synthesizer agent** merges findings, deduplicates, orders by severity.
4. Optional **debate round**: security reviewer and author-agent exchange messages on whether the flagged line is exploitable given the auth middleware — converges on "exploitable, must fix."
5. Orchestrator posts consolidated review; human approves before posting to GitHub.

Total: 5 LLM calls + 1 human checkpoint vs. 1 call for single-agent review — justified only if the parallel specialized reviews catch things a single pass misses (empirically they do for security-critical code).

## Failure modes specific to multi-agent systems

- **Error cascades**: agent A's wrong intermediate result poisons agents B and C. Mitigation: typed artifacts with validation, confidence flags, spot-check audits.
- **Infinite delegation**: agents keep spawning subtasks. Mitigation: depth limits, budget caps, termination proofs for DAG workflows.
- **Consensus collapse**: debate converges to the wrong answer confidently. Mitigation: include a "devil's advocate" role instructed to argue against the emerging consensus; keep one agent retrieval-grounded to external evidence.
- **Cost blowup**: n agents × m rounds × context size. A 5-agent, 4-round debate can cost 50–100× a single call. Mitigation: cheap models for simple roles, early stopping on consensus, caching repeated context.
- **Accountability gaps**: when output is wrong, which agent failed? Mitigation: trace_id propagation, per-agent logging, artifact provenance.

## Exercises

1. Formalize a 3-agent debate as a Dec-POMDP: define observations, actions, and reward for each agent.
2. Compare supervisor vs. hierarchical patterns for a system with 20 specialized agents — which scales better and why?
3. Design a typed message schema for a "research team" of 4 agents (planner, searcher, analyst, writer).
4. Explain why majority vote fails when all agents use the same base model, and propose two concrete diversity mechanisms.
5. A multi-agent system costs $0.50/task vs. $0.02 for single-agent but improves accuracy 8%. At what task value does the multi-agent version break even? What other factors should enter the decision?

## Further reading

- Hong et al. (2024) — MetaGPT; Wu et al. (2024) — AutoGen; Qian et al. (2024) — ChatDev.
- Liang et al. (2023) — multi-agent debate; Du et al. (2023) — multi-agent debate improvements.
- Wang et al. (2022) — self-consistency; Wang et al. (2024) — Mixture-of-Agents.
- Guo et al. (2024) — comprehensive survey on LLM-based multi-agent systems.
- Park et al. (2023) — generative agents (simulated society); Li et al. (2023) — CAMEL.

## Designing multi-agent workflows

### When multi-agent is worth it

The honest engineering question: does decomposition beat a single well-prompted agent? Multi-agent helps when:

- **Context isolation matters**: subtasks need different corpora/tools; a single agent's context would be polluted or overflow.
- **Specialization is real**: distinct prompts/models genuinely perform better (e.g., a code model for coding, a retrieval model for search).
- **Verification benefits from independence**: a critic with a different prompt/model catches errors the generator shares.
- **Parallelism pays**: independent subtasks run concurrently, cutting wall-clock time.

It hurts when: the task is simple enough for one call; coordination overhead exceeds the benefit; agents share the same failure modes (correlated errors); or the workflow is so rigid it can't handle the task's actual variance.

### Workflow specification patterns

**Explicit DAG** (LangGraph-style): nodes = agents/functions, edges = data flow with conditional routing. Best for predictable pipelines — software build, document processing. Pro: deterministic, debuggable. Con: brittle to novel cases.

**Dynamic orchestration** (AutoGen group chat, supervisor with LLM routing): orchestrator decides next speaker/action per turn. Best for open-ended research tasks. Pro: adaptive. Con: termination not guaranteed; needs budgets.

**SOP-encoded** (MetaGPT): workflow implicit in role definitions and document schemas. Best for domains with established procedures (software dev, legal review). Pro: captures institutional knowledge. Con: rigid outside the SOP.

### Context engineering across agents

Each handoff is a context-engineering decision: what does the receiving agent need?

- **Too little**: agent lacks info to do its job → asks for clarification or hallucinates.
- **Too much**: irrelevant context dilutes attention → errors; also leaks info across role boundaries (a "public researcher" agent shouldn't see "confidential financials").
- **Right amount**: typed artifacts with the necessary fields — a PRD contains requirements and constraints, not the full chat history that produced it.

Rule of thumb: **pass artifacts, not transcripts**. A summary document beats a raw conversation dump because it distills what matters and filters noise.

## Role design and prompt specialization

Effective agent roles are defined by four elements:

1. **Identity**: "You are a senior security engineer reviewing code for vulnerabilities."
2. **Expertise scope**: what it knows and, crucially, what it *doesn't* handle ("You do not review style or performance — other agents cover those").
3. **Output contract**: exact format expected (JSON schema, markdown template, typed message).
4. **Escalation rules**: when to ask for help, defer to another agent, or flag uncertainty.

Diversity mechanisms that actually decorrelate errors:

- **Different base models** (GPT-4-class + Claude + open models) — different training data, different biases.
- **Different retrieval corpora** — agents grounded in different sources disagree meaningfully.
- **Different reasoning strategies** — one does CoT, one does retrieval-first, one argues devil's advocate.
- **Different temperatures/sampling** — cheap diversity, weaker decorrelation.

## Consensus and aggregation theory

When agents disagree, how to combine? Options ranked by sophistication:

1. **Majority vote**: works when errors are independent and unbiased; fails with correlated errors or when correct answers are in the minority (e.g., 1 of 5 agents has the right niche fact).
2. **Weighted vote**: weights by per-agent historical accuracy on similar tasks — better when agent reliability varies.
3. **Judge/synthesizer agent**: an LLM reads all outputs + rubric, produces final answer — most flexible, adds another failure point (judge biases).
4. **Debate-then-vote**: agents argue, then vote — improves when debate surfaces new information; wastes compute when it just rehearses prior arguments.
5. **Human escalation**: for high-stakes or low-confidence cases, route to human — the honest answer for cases where automation isn't reliable enough.

Confidence estimation: if agents' outputs are semantically similar (embedding distance small), confidence is high; if they diverge wildly, escalate. This "agreement-as-confidence" signal is crude but useful.

## Multi-agent vs. single-agent-with-tools

A key architectural question: is a "multi-agent system" just a single agent with subroutines? The distinction that matters:

- **Single agent, sequential subtasks**: one context, one model, tool calls handle complexity. Simpler, cheaper, easier to debug. Fails when subtasks need *isolation* (different tools/permissions) or *parallel* execution.
- **True multi-agent**: separate contexts, possibly separate models, structured handoffs. Needed for specialization and parallelism, at coordination cost.

Many production "multi-agent" systems are really single-agent loops with well-designed tools — the agent calls `delegate_to_specialist()` which internally runs a sub-agent. This nested-agent pattern gets multi-agent benefits (context isolation) without full orchestration overhead.

## Cost-benefit analysis framework

For a proposed multi-agent system, estimate:

```
Cost_multi = Σ_agents (calls_per_task × avg_tokens × price) + coordination_overhead
Benefit = accuracy_multi − accuracy_single  (on your eval set)
Break-even: Benefit × value_per_correct_answer > Cost_multi − Cost_single
```

Example: single agent 75% accurate at $0.02/task; 3-agent system 85% accurate at $0.15/task. If a correct answer is worth $1.00 (saved labor, prevented error), single-agent EV = 0.75; multi-agent EV = 0.85 − 0.15 = 0.70 — **single agent wins on EV** despite lower accuracy, because the cost difference exceeds the accuracy gain's value. This calculation should precede any multi-agent build.

## Exercises (continued)

6. For a legal contract review task, design a 4-agent workflow with role prompts, message schemas, and a human checkpoint placement.
7. Given agent accuracies [0.7, 0.75, 0.8] with independent errors, compute majority-vote accuracy on a binary task and compare to the best single agent.
8. Explain why "agreement-as-confidence" fails when all agents share the same base model — propose a fix.
9. Design a routing layer that sends queries to either single-agent (cheap) or multi-agent (expensive) paths based on predicted task complexity.
10. A multi-agent debate converges to a wrong answer with high confidence. Diagnose possible causes and propose three mitigations.
