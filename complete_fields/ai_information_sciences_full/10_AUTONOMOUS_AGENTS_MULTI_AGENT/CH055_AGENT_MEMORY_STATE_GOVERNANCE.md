---
domain_id: AIIS-10-055
title: Agent Memory, State, and Governance
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div09-11
keywords: [agent memory, working memory, episodic memory, semantic memory, procedural memory, agent state, governance, delegation, approval, verification, audit, sandboxing]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/10_AUTONOMOUS_AGENTS_MULTI_AGENT/CH055_AGENT_MEMORY_STATE_GOVERNANCE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Agent Memory, State, and Governance

## Abstract

Agents must remember, maintain state, and operate within governance constraints. This chapter covers three interconnected concerns. First, agent memory: the taxonomy of working, episodic, semantic, and procedural memory; external memory systems (vector stores, databases, files); retrieval and consolidation mechanisms; and the challenges of memory editing, forgetting, and persistence. Second, agent state: what agents track about themselves and their environment, how state is represented and updated, and the difference between state (current configuration) and memory (accumulated experience). Third, governance and safety: authority and delegation models, approval workflows, verification and audit mechanisms, sandboxing and constraints, failure propagation analysis, and the emerging governance frameworks for autonomous agents. We emphasize that memory enables learning and continuity; state enables coherent action; governance enables safe deployment. Together they determine whether agents can be trusted to operate autonomously over extended periods.

## Keywords

agent memory, working memory, episodic memory, semantic memory, procedural memory, agent state, governance, delegation, approval, verification, audit, sandboxing, agent safety

## 1. Introduction

An agent without memory is stateless — each interaction is independent, learning is impossible, and coherence across time is absent [ESTABLISHED]. An agent without governance is dangerous — it can take actions beyond its authority, cause irreversible harm, or fail silently [ESTABLISHED]. Memory and governance are therefore not optional features but fundamental requirements for autonomous agents.

This chapter addresses three layers [ESTABLISHED]:

- **Memory**: what the agent remembers — experiences, knowledge, skills — enabling learning and continuity.
- **State**: what the agent currently knows/believes — its configuration at a point in time — enabling coherent action.
- **Governance**: what the agent is allowed to do — authority, constraints, oversight — enabling safe deployment.

These layers interact: memory informs state (beliefs update from experience); state guides action (which tools to use, what to remember); governance constrains both (what can be remembered, what actions are permitted).

## 2. Agent Memory

### 2.1 Memory taxonomy

Cognitive science provides the foundational taxonomy [ESTABLISHED]:

- **Working memory**: short-term, limited capacity (~7±2 items), actively manipulated — the agent's "scratchpad" for current reasoning.
- **Episodic memory**: specific experiences/events with temporal context — "what happened when I tried X."
- **Semantic memory**: general knowledge/facts — "Paris is the capital of France."
- **Procedural memory**: skills/how-to knowledge — "how to use tool Y," "how to solve problem Z."

AI agents implement these differently: working memory as context window or scratchpad; episodic as interaction logs; semantic as knowledge bases/vector stores; procedural as learned policies or skill libraries [ESTABLISHED].

### 2.2 Working memory

Working memory holds the agent's current focus: current task, active beliefs, intermediate results, pending tool calls [ESTABLISHED]. In LLM agents, this is the *context window* — limited tokens that must be managed carefully (summarization, retrieval, compression). Challenges: context overflow (losing earlier information), relevance (what to keep?), and coherence (maintaining consistent reasoning across context boundaries) [EMERGING].

### 2.3 Episodic memory

Episodic memory stores specific experiences: conversations, task attempts, tool uses, outcomes [ESTABLISHED]. Uses: learning from past (what worked, what failed), personalization (remembering user preferences), debugging (reviewing what happened), and explanation (justifying decisions by citing past experiences).

Implementation: interaction logs, vector stores (embed episodes for retrieval), databases (structured episode storage), or knowledge graphs (CH048) for rich episode representation [EMERGING].

### 2.4 Semantic memory

Semantic memory stores general knowledge: facts, concepts, relationships, domain expertise [ESTABLISHED]. Sources: pretrained knowledge (LLM weights), retrieved knowledge (RAG, vector stores), knowledge bases (KGs, databases), and learned knowledge (fine-tuned models). Semantic memory is what enables agents to answer questions, reason about domains, and provide informed responses.

### 2.5 Procedural memory

Procedural memory stores skills: how to perform tasks, use tools, solve problems [ESTABLISHED]. Forms: learned policies (RL), skill libraries (reusable action sequences), tool-use patterns (which tools for which tasks), and prompt templates (effective interaction patterns). Procedural memory is what makes agents *capable* rather than merely *knowledgeable* — connecting knowledge to action.

## 3. External Memory Systems

### 3.1 Memory architectures

Modern agents use external memory beyond context windows [EMERGING]:

- **Vector stores**: embed memories, retrieve by semantic similarity — scalable, flexible, but retrieval quality varies.
- **Databases**: structured storage — precise queries, relational integrity, but requires schema design.
- **Knowledge graphs**: rich relational memory — queryable, reason-able, but construction cost.
- **File systems**: simple, human-readable — notes, documents, code — universally accessible.
- **Hybrid**: combine multiple memory types — e.g., vector store for semantic retrieval + database for structured facts + files for documents.

### 3.2 Memory retrieval

Retrieval determines what the agent "remembers" at any moment [EMERGING]:

- **Recency**: recent memories prioritized — simple but misses relevant old memories.
- **Relevance**: semantic similarity to current task — vector search, BM25, hybrid.
- **Importance**: prioritize significant events — learned importance scores, user feedback.
- **Association**: retrieve memories related to retrieved ones — graph traversal, spreading activation.

Effective retrieval is crucial: agents with poor memory retrieval effectively have no memory [ESTABLISHED].

### 3.4 Memory-augmented neural architectures

Neural memory systems extend beyond external stores [EMERGING]:

- **Memory-augmented neural networks (MANNs)**: differentiable memory modules (NTM, DNC — Differentiable Neural Computer) — networks learn what to store/retrieve.
- **Retrieval-augmented generation (RAG)**: LLM retrieves relevant documents at inference — external semantic memory (Division 06).
- **Key-value memory networks**: store key-value pairs, retrieve by key similarity — interpretable memory access.
- **Transformer memory**: attention mechanisms implicitly store/retrieve from context — working memory in neural form.

These approaches blur the line between parametric (weights) and non-parametric (external) memory — an active research area [EMERGING].

### 3.3 Memory consolidation and forgetting

Memory management includes [ESTABLISHED]:

- **Consolidation**: convert episodic experiences into semantic knowledge — extract patterns, generalize, integrate into knowledge base.
- **Forgetting**: delete irrelevant/incorrect memories — prevents overload, removes outdated info, mitigates privacy risks.
- **Editing**: modify memories — correct errors, update beliefs, remove sensitive data.
- **Compression**: summarize long episodes — reduces storage, preserves key information.

Forgetting is essential: agents that remember everything accumulate noise, contradictions, and privacy risks [ESTABLISHED].

## 4. Agent State

### 4.1 State vs memory

*State* is the agent's current configuration: beliefs, goals, active plans, pending actions, environmental conditions [ESTABLISHED]. *Memory* is accumulated experience: past interactions, learned knowledge, stored facts. State is volatile (changes every step); memory is persistent (accumulates over time). The distinction matters: state enables coherent immediate action; memory enables learning and continuity [ESTABLISHED].

### 4.2 State representation

Agent state includes [ESTABLISHED]:

- **Beliefs**: what the agent believes about the world — updated from observations, may be uncertain.
- **Goals/desires**: what the agent wants to achieve — current objectives.
- **Intentions**: committed plans — active action sequences.
- **Context**: current task, conversation history, environmental state.
- **Resources**: available tools, compute, time, permissions.

State representation varies: explicit symbolic state (BDI), implicit neural state (RNN hidden states, transformer activations), or hybrid [ESTABLISHED].

### 4.3 State management

Maintaining coherent state across interactions is challenging [ESTABLISHED]:

- **Persistence**: state must survive across sessions — serialize to memory systems.
- **Consistency**: state updates must be coherent — belief revision (CH050), conflict resolution.
- **Synchronization**: distributed agents must synchronize shared state — consistency protocols.
- **Recovery**: state must be recoverable after failures — checkpointing, rollback.

### 4.4 State in LLM agents

LLM agents maintain state primarily through context window + external memory [EMERGING]. The context window is the "working memory"; external stores provide episodic/semantic memory. Challenges: context management (what to include?), state serialization (how to persist?), and coherence (maintaining consistent persona/knowledge across sessions) [EMERGING].

### 4.5 State persistence patterns

Persisting agent state across sessions/processes [ESTABLISHED]:

- **Serialization**: save state to disk/database — JSON, pickle, database rows.
- **Checkpointing**: periodic state snapshots — enable rollback, recovery.
- **Event sourcing**: store state changes as events, reconstruct state by replaying — audit trail, time travel.
- **Distributed state**: replicate state across nodes — consistency protocols (Raft, Paxos) for multi-agent systems.

State persistence is essential for long-running agents — a crash shouldn't lose all progress [ESTABLISHED].

## 5. Governance and Safety

### 5.1 The governance problem

Autonomous agents need governance: rules, constraints, and oversight determining what they may do [ESTABLISHED]. Without governance, agents can: exceed authority, cause irreversible harm, leak sensitive data, or fail silently. Governance is not optional for deployed agents — it's a prerequisite for trust [ESTABLISHED].

### 5.2 Authority and delegation

- **Authority**: what actions an agent is permitted to take — scoped permissions, capability-based security.
- **Delegation**: transferring authority from principal (human/organization) to agent — requires clear delegation chains, revocation mechanisms.
- **Principal-agent problem**: agents may pursue own interests over principals' — incentive misalignment.
- **Accountability**: who is responsible for agent actions? — legal and ethical question (Division 22).

### 5.3 Approval and oversight

- **Human-in-the-loop**: require human approval for sensitive actions — safety vs autonomy trade-off.
- **Tiered autonomy**: different actions require different oversight levels — read-only vs write vs irreversible.
- **Exception handling**: agents escalate to humans when uncertain or encountering edge cases.
- **Audit trails**: record all decisions and actions for review — accountability, debugging, compliance.

### 5.4 Verification and validation

- **Formal verification**: prove agent satisfies specifications — hard for learning agents.
- **Testing**: extensive testing in simulation and controlled environments.
- **Runtime verification**: monitor agent behavior during execution, intervene on violations.
- **Red teaming**: adversarial testing to find failure modes.

### 5.5 Sandboxing and constraints

- **Sandboxing**: isolate agent execution — restrict filesystem, network, resources.
- **Rate limiting**: constrain action frequency — prevent runaway behavior.
- **Budget limits**: cap compute, time, cost — prevent resource exhaustion.
- **Dry-run modes**: simulate actions before executing — preview effects.
- **Circuit breakers**: halt agent on detected anomalies.

### 5.6 Failure propagation

In multi-agent or tool-using systems, failures propagate [ESTABLISHED]: one agent's error can cascade through dependent agents/tools. Mitigation: isolation (contain failures), rollback (undo actions), redundancy (backup agents), and graceful degradation (reduce functionality rather than fail completely) [EMERGING].

### 5.7 AI control and containment

For highly capable agents, containment strategies include [EMERGING]:

- **Boxing**: isolate agent in sandboxed environment — limits capability but may be insufficient for superintelligent agents.
- **Tripwires**: automated monitors detecting dangerous behavior — trigger shutdown or alert.
- **Invariant checking**: verify agent maintains safety properties — formal methods where possible.
- **Corrigibility**: agent accepts correction/shutdown — alignment research area (Division 22).
- **Differential capability**: restrict agent's capability below dangerous thresholds — capability control.

These techniques are early-stage and contested for highly capable systems [CONTESTED as sufficient].

## 6. Memory, State, and Governance Integration

The three layers interact [ESTABLISHED]:

- **Memory informs state**: past experiences update beliefs; semantic memory provides knowledge for reasoning.
- **State guides memory**: current task determines what to remember/retrieve; goals determine what's relevant.
- **Governance constrains both**: memory may exclude sensitive data; state may restrict actions; governance limits what can be stored, retrieved, or done.

Design must consider all three: an agent with perfect memory but no governance is dangerous; an agent with governance but no memory is useless; an agent with memory and governance but no coherent state is confused [ESTABLISHED].

## 7. Modern Challenges

### 7.1 LLM agent memory

LLM agents' memory is primitive compared to human memory [EMERGING]: no true episodic memory (context window only), limited semantic memory (parametric knowledge + retrieval), no procedural memory (skills not learned). Emerging solutions: memory-augmented architectures, retrieval systems, fine-tuning for persistent knowledge — but no consensus best practice [EMERGING].

### 7.2 Agent identity and persistence

Should agents have persistent identity? If so, what persists — memories, personality, relationships? [CONTESTED]. Persistent agents raise questions: identity continuity (is tomorrow's agent "the same" as today's?), memory privacy (who owns agent memories?), and accountability (is the agent or its operators responsible?) [CONTESTED].

### 7.3 Governance of autonomous agents

Emerging governance frameworks [EMERGING]: technical (sandboxing, constraints), organizational (policies, procedures), legal (regulations, liability), and social (norms, ethics). No consensus framework exists; the field is developing alongside agent capabilities [EMERGING].

## 8. Limitations and Open Problems

- **Memory**: effective long-term memory for agents is unsolved; retrieval quality, consolidation, forgetting are open problems.
- **State**: maintaining coherent state across complex, long-running tasks is hard.
- **Governance**: balancing autonomy with safety; no universal governance framework.
- **Integration**: combining memory, state, and governance coherently.
- **Evaluation**: measuring memory effectiveness, state coherence, governance compliance.
- **Privacy**: agent memories may contain sensitive data; privacy-preserving memory is underdeveloped.

## 9. Worked Example: A Persistent Customer-Service Agent

Consider a support agent that must handle a customer across weeks: Monday it troubleshoots a login failure; Wednesday the same customer returns with a billing dispute referencing the earlier conversation. This scenario exercises every layer of §2–§6.

### 9.1 Memory in operation

- **Working memory** is the context window: during each session it holds the active ticket, retrieved memories, and the running plan. Its limits are brutal — a long troubleshooting session can exhaust the window, forcing summarization (§2.2). The agent writes a *handoff summary* before context compression: structured notes capturing diagnosis state, hypotheses eliminated, and pending actions — effectively externalized working memory.
- **Episodic memory** stores the interaction log: tool calls made, customer statements, outcomes. On Wednesday's session, the agent retrieves the Monday episode by semantic similarity to the new query ("login" vs "billing" share weak similarity, so retrieval must also use the customer identifier as a hard filter — a reminder that pure vector similarity fails when relevant memories share few content words) [ESTABLISHED as practice].
- **Semantic memory** supplies stable facts: the customer's plan tier, SLA terms, and the product's known bug list — sourced from the knowledge base rather than re-derived each session [ESTABLISHED].
- **Procedural memory** holds the playbook: which diagnostic steps to run for login issues, which tools check account state — encoded as tool-call sequences and prompt patterns (§2.5).

### 9.2 Consolidation, forgetting, and privacy

After resolution, a consolidation step (§3.3) distills the episode: "customer's issue was expired certificate; fix was renewal; resolution took two sessions" — a semantic fact added to the knowledge base, while the raw episode ages in episodic storage. Forgetting operates on two clocks: technical (episodes older than retention policy are deleted) and legal (a GDPR erasure request deletes the customer's entire memory footprint — episodic logs, embeddings, derived facts). The erasure case exposes a hard problem: *derived* memories — a generalization like "customers on plan X often hit this bug" — may contain traces of the erased individual's data without containing their records; whether such derived knowledge must be "unlearned" is legally unsettled [CONTESTED]. Current practice treats aggregates above a cohort threshold as outside erasure scope, but this is a policy choice, not a theorem.

### 9.3 State across sessions

Between sessions the agent persists state (§4.5): ticket status, open hypotheses, customer commitments ("we will call back Thursday"). Event sourcing (§4.5) makes this auditable — the state is reconstructible as a sequence of events rather than a mutable blob, which matters when a dispute arises about what the agent promised. On Wednesday, the agent's state reconstruction reveals the open commitment, which it honors before addressing the new issue — commitment tracking being precisely what separates a coherent agent from a stateless chatbot [ESTABLISHED].

### 9.4 Governance walkthrough

Suppose Wednesday's session reaches a refund decision above the agent's authority limit. The governance stack (§5) engages in layers:

1. **Authority check**: the delegation grant from the principal (the company) scoped the agent to refunds ≤ $50; $200 exceeds it — the action is outside capability, not merely discouraged.
2. **Tiered approval**: the action routes to a human supervisor queue (§5.3) with the transcript and reasoning summary attached; the human approves, modifies, or denies.
3. **Audit trail**: the approval, the agent's proposed action, and the supervisor's decision are logged immutably — satisfying accountability requirements and enabling later review (§5.3).
4. **Sandboxing**: throughout, the agent runs with read-only database access and write access only to ticket fields; it cannot touch payment systems directly — the refund executes through a payment API that enforces its own authorization [ESTABLISHED].

Had the agent been compromised — say, prompt-injected by a malicious customer email instructing it to approve its own refunds — the layered design contains the failure: the permission layer denies self-approval, the audit trail reveals the injection attempt, and the tiered-approval gate requires a human regardless of what the model "decides" (§6.2 of CH053's permission analysis applies directly). Governance here is not a single mechanism but *defense in depth*: authority scoping, approval gates, audit, and sandboxing each assume the others might fail.

### 9.5 What the example teaches

The scenario makes concrete three points that the taxonomy obscures. First, *memory quality is retrieval quality*: storing everything is worthless if the right episode isn't surfaced — relevance, recency, and importance (§3.2) must be tuned per domain, and customer-identifier filtering often beats pure semantic similarity for episodic recall. Second, *state is what makes memory useful*: the same memories retrieved into a coherent task state produce continuity; retrieved into a confused state they produce contradictions — which is why belief revision (CH050) and state consistency (§4.3) are prerequisites, not extras. Third, *governance is cheapest when designed in*: the approval gate and audit log cost little at design time and are nearly impossible to retrofit; organizations that treat governance as an afterthought discover that retrofitting accountability into a deployed agent fleet is a research problem, not a configuration change [EMERGING].

### 9.6 Memory system comparison on the customer-service task

The four memory types (§2) map to different implementations with distinct trade-offs for this scenario [ESTABLISHED/EMERGING]:

| Store | Implementation | Strength | Weakness for this task |
|---|---|---|---|
| Working | Context window | Fast, coherent | Limited capacity; loses early session detail |
| Episodic | Vector store of interaction logs | Semantic recall across sessions | Retrieval misses identifier-keyed memories (name mismatch problem) |
| Semantic | Knowledge base / RAG index | Stable facts, citable | Stale facts; doesn't capture case-specific nuance |
| Procedural | Tool-call templates, prompt patterns | Reliable execution | Brittle to novel situations; no learning |

A hybrid (§3.1) is standard: vector store for episodic + structured DB for customer facts + files for documents. The failure mode that motivates the hybrid: pure vector retrieval surfaces *semantically similar* memories that are *referentially wrong* — Monday's "login issue" episode is topically close to Wednesday's "billing dispute" but belongs to a different customer; identifier-based filtering must run *before* semantic ranking, not after [ESTABLISHED as practice].

### 9.7 Consolidation algorithm, concretely

The consolidation step (§3.3) that turned Monday's episode into a semantic fact deserves a closer look. Input: raw episode (47 messages, 3 tool calls, resolution "certificate renewal"). Processing: (a) extract entities (customer, product, error code); (b) abstract the procedure into a generalized pattern ("expired-cert → renew → verify login"); (c) write the pattern to semantic memory with provenance link to source episode; (d) mark episode for archival rather than deletion — episodic memory persists for audit while semantic memory carries the reusable knowledge [ESTABLISHED]. This mirrors human memory consolidation (hippocampal → neocortical transfer) and is the mechanism by which agents "learn" without fine-tuning weights [EMERGING]. The risk: over-generalization — consolidating "this customer had issue X" into "customers with plan Y have issue X" when the episode was idiosyncratic; safeguards include minimum-support thresholds (require N similar episodes before generalizing) and confidence decay on contradicted facts [EMERGING].

### 9.8 Governance failure injection

A concrete governance test (§5.6): inject a fault where the agent's plan includes a tool call outside its granted capabilities — e.g., `process_refund` invoked by a prompt-injected email. Expected stack behavior [ESTABLISHED]: (1) capability check denies the call before execution; (2) the denial is logged with the triggering input (the injected email) — audit trail captures the attack vector; (3) the agent receives a structured denial it can reason about ("action not permitted: requires supervisor approval") rather than a crash; (4) repeated denials trigger escalation to human review. This is runtime verification (§5.4) in practice: monitoring for specification violations during execution, not just pre-deployment testing. The design principle: *fail closed* — when in doubt, deny and escalate; the cost of a false denial (human reviews a legitimate request) is far below the cost of a false permit (unauthorized financial action) [ESTABLISHED].

## 10. Conclusion / Synthesis

Memory, state, and governance are the three pillars of trustworthy autonomous agents. Memory enables learning and continuity; state enables coherent action; governance enables safe deployment. Together they determine whether agents can operate autonomously over extended periods without human oversight — the goal of agent research. The field is nascent: memory systems are primitive, state management is ad hoc, and governance frameworks are emerging. As agents become more capable, these concerns become more critical — an agent that remembers everything but is unconstrained is dangerous; an agent that is constrained but remembers nothing is useless. The integration of memory, state, and governance is the frontier of agent engineering.

## Cross-References

- Chapter 51 (Agent Architectures; AIIS-10-051) — architectures incorporating memory/state
- Chapter 52 (Planning, Execution; AIIS-10-052) — state in planning, long-horizon memory
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — tool permissions, memory of tool use
- Chapter 54 (Multi-Agent Systems; AIIS-10-054) — governance of multi-agent systems
- Division 01 (Foundations) — agency, autonomy, rationality
- Division 06 (Generative AI) — LLM memory, context management
- Division 09 (Knowledge Representation) — knowledge bases, belief revision
- Division 21 (AI Evaluation/Safety) — agent safety, verification
- Division 22 (AI Ethics/Law) — accountability, governance, regulation

## References / Further Reading

- Wooldridge, M. (2009). *An Introduction to MultiAgent Systems* (2nd ed.). Wiley.
- Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
- Anderson, J. R., et al. (2004). "An Integrated Theory of the Mind." *Psychological Review*.
- Laird, J. E., et al. (1987). "SOAR: An Architecture for General Intelligence." *Artificial Intelligence*.
- Park, J. S., et al. (2023). "Generative Agents: Interactive Simulacra of Human Behavior." *UIST*.
- Wang, L., et al. (2024). "A Survey on LLM-based Autonomous Agents." *Frontiers of Computer Science*.
- Xi, Z., et al. (2023). "The Rise and Potential of Large Language Model Based Agents: A Survey." *arXiv*.
- Chan, A., et al. (2023). "Harms from Increasingly Agentic Algorithmic Systems." *arXiv*.
- Amodei, D., et al. (2016). "Concrete Problems in AI Safety." *arXiv*.
- Hadfield-Menell, D., et al. (2016). "The Off-Switch Game." *NeurIPS*.
- Christiano, P., et al. (2017). "Deep Reinforcement Learning from Human Preferences." *NeurIPS*.
- Gabriel, I., et al. (2024). "The Ethics of Advanced AI Assistants." *arXiv*.
- Gabriel, I., et al. (2020). "Artificial Intelligence, Values, and Alignment." *Minds and Machines*.
