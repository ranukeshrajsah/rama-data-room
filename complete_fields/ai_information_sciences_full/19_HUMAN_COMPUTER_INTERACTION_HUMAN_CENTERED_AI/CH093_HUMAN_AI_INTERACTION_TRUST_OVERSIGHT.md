---
domain_id: AIIS-19-093
title: Human-AI Interaction — Trust, Oversight, and HITL/HOTL Patterns
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [human-AI interaction, trust calibration, human-in-the-loop, human-on-the-loop, oversight, automation bias, explainable AI, appropriate reliance, supervisory control]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/19_HUMAN_COMPUTER_INTERACTION_HUMAN_CENTERED_AI/CH093_HUMAN_AI_INTERACTION_TRUST_OVERSIGHT.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Human-AI Interaction — Trust, Oversight, and HITL/HOTL Patterns

## Abstract

This chapter develops the interactional core of human-centered AI: how humans and AI systems share authority, monitor each other, and maintain appropriate reliance. We formalize the key constructs — trust and trust calibration, appropriate reliance, automation bias, out-of-the-loop performance, and the levels-of-automation framework — and then survey the principal oversight patterns: human-in-the-loop (HITL), human-on-the-loop (HOTL), human-in-command, and human-out-of-the-loop configurations, with formal criteria for when each is appropriate. We analyze the empirical literature on trust formation and repair in human-AI teams, the documented failure modes of oversight (rubber-stamping, alert fatigue, vigilance decrement, automation complacency), and the role of explanations and uncertainty communication in calibrating reliance. We examine contested questions — whether explanations improve decisions or merely increase acceptance, whether more oversight always helps, and how to design for skill retention under automation. The chapter concludes with a design framework for oversight architectures and identifies open problems in measuring and maintaining appropriate reliance over time.

## Keywords

human-AI interaction, trust calibration, human-in-the-loop, human-on-the-loop, oversight, automation bias, explainable AI, appropriate reliance, supervisory control, vigilance

## 1. Introduction

Chapter CH091 established that AI systems introduce a new interaction paradigm characterized by probabilistic outputs, partial opacity, and delegated authority. This chapter addresses the central question that paradigm raises: **how should humans and AI systems share control, and how do we ensure the human remains an effective supervisor rather than a passive observer?** [ESTABLISHED]

The problem is not new — it is the automation problem, studied since Bainbridge's "Ironies of Automation" (1983) — but AI systems make it acute: they are more capable than prior automation (so more is delegated), less predictable (so monitoring is harder), and more fluent (so errors are more persuasive) [ESTABLISHED]. The difference between a well-designed and poorly designed human-AI system is often the difference between augmentation and harm [ESTABLISHED].

This chapter covers: formal foundations of trust and reliance (§2); the oversight pattern taxonomy — HITL, HOTL, and variants (§3); empirical evidence on trust formation, automation bias, and vigilance (§4); the role of explanations and uncertainty (§5); contested design questions (§6); and open problems (§7).

## 2. Formal Foundations

### 2.1 Trust in automation

Trust in automation is typically modeled as a function of the system's perceived ability, benevolence, and integrity — dimensions borrowed from interpersonal trust research — combined with the user's disposition to trust [ESTABLISHED]. In automation contexts, trust is better understood as *calibrated reliance*: the degree to which a user's dependence on the system matches the system's actual reliability in the current context [ESTABLISHED]. Formally, if $R$ is system reliability and $D$ is user dependence, appropriate reliance requires $D \approx R$; over-reliance ($D > R$) produces automation bias; under-reliance ($D < R$) produces disuse and lost benefit [ESTABLISHED].

### 2.2 Appropriate reliance and the reliance gap

Appropriate reliance is the behavioral outcome we want: users accept correct AI outputs and reject incorrect ones at rates that maximize joint performance [ESTABLISHED]. The *reliance gap* — the difference between actual and appropriate reliance — is the key measurable quantity. Empirical studies consistently find that unassisted humans show both over-reliance (accepting wrong AI answers, especially when AI is confident and fluent) and under-reliance (rejecting correct AI answers when users have prior knowledge or the AI's reasoning is opaque) [ESTABLISHED].

### 2.3 Automation bias and complacency

Automation bias is the tendency to over-rely on automated cues and neglect contradictory manual information [ESTABLISHED]. It has two forms: *omission* (failing to act because the automation didn't flag it) and *commission* (following the automation's recommendation despite contradictory evidence) [ESTABLISHED]. Complacency — reduced vigilance when automation is reliable — and vigilance decrement — declining attention over time — are well-documented in supervisory control literature [ESTABLISHED]. AI systems are especially prone to inducing complacency because their outputs are fluent, confident, and often correct — users learn to trust and stop checking [ESTABLISHED].

### 2.4 Out-of-the-loop performance

The out-of-the-loop (OOTL) problem describes degraded human performance when automation handles a task for extended periods: skills atrophy, situation awareness declines, and manual takeover becomes error-prone [ESTABLISHED]. Endsley's research shows that operators removed from active control lose the mental models needed to understand system state and predict failures [ESTABLISHED]. This is critical for AI agents that operate autonomously for hours or days: when the human is called back in, they may lack the context to supervise effectively [ESTABLISHED].

### 2.5 The levels-of-automation framework

Parasuraman, Sheridan, and Wickens (2000) define ten levels of automation across four stages: information acquisition, information analysis, decision selection, and action implementation [ESTABLISHED]. At low levels the human does everything; at high levels the machine does everything. Intermediate levels allocate functions differently. The framework's key insight: **the appropriate level depends on the task, the stakes, the human's expertise, and the system's reliability** — there is no universally correct level [ESTABLISHED]. For AI systems, the practical question is which functions to automate and which to retain for human judgment, and how to make the allocation dynamic (more automation when reliable, more human control when uncertain or high-stakes) [EMERGING].

## 3. Oversight Pattern Taxonomy

### 3.1 Human-in-the-loop (HITL)

In HITL, the human reviews and approves every significant AI action or output before it takes effect [ESTABLISHED]. HITL is appropriate when: stakes are high and irreversible; the AI's reliability is unproven; the domain requires human judgment that the AI lacks; or regulatory requirements mandate human oversight [ESTABLISHED]. HITL's costs are well-documented: review fatigue (humans rubber-stamp after reviewing many items), bottlenecking (human review limits throughput), and the illusion of oversight (humans approve without actually checking) [ESTABLISHED]. Effective HITL requires designing the review task to be tractable — showing what changed, why, and what the alternatives were — not just presenting the AI's output for a yes/no decision [EMERGING].

### 3.2 Human-on-the-loop (HOTL)

In HOTL, the AI acts autonomously but the human monitors and can intervene [ESTABLISHED]. HOTL is appropriate when: the AI is reliable enough for routine operation but occasional failures are possible; the cost of human latency is high; and the human can maintain sufficient situation awareness to intervene effectively [ESTABLISHED]. HOTL's failure mode is the out-of-the-loop problem: humans monitoring automated systems show degraded detection of failures, slower response times, and poorer decisions than active operators [ESTABLISHED]. Effective HOTL requires: meaningful monitoring interfaces (not just dashboards but actionable alerts), periodic human engagement (forcing functions to maintain skill and awareness), clear intervention protocols, and kill switches [EMERGING].

### 3.3 Human-in-command (HIC)

In HIC, the human sets goals, constraints, and policies while the AI executes within them [ESTABLISHED]. The human operates at a higher level of abstraction — specifying intent and boundaries rather than reviewing each action. HIC is appropriate for agentic systems where step-by-step review is impractical: the human defines what success looks like, what is forbidden, and when to escalate, while the AI handles execution details [EMERGING]. The challenge is specifying constraints precisely enough to prevent unwanted behavior while leaving enough freedom for the agent to be useful — the specification problem that connects to AI safety (see CH104) [CONTESTED].

### 3.4 Human-out-of-the-loop (HOOTL)

In HOOTL, the AI operates fully autonomously with no human oversight during operation [ESTABLISHED]. This is appropriate only for low-stakes, high-volume, well-understood tasks where the cost of errors is low and the system's reliability is proven [ESTABLISHED]. HOOTL is inappropriate for high-stakes decisions, novel situations, or domains where human judgment is legally or ethically required [ESTABLISHED]. The danger is scope creep: systems designed for HOOTL in bounded domains get deployed in broader contexts where oversight is needed [EMERGING].

### 3.5 Hybrid and dynamic patterns

Real systems increasingly use dynamic allocation: HITL for novel or high-stakes cases, HOTL for routine operation, HIC for strategic direction, and HOOTL for bounded subtasks [EMERGING]. The key design challenge is *transitioning* between modes — helping the human re-engage when the system escalates, and helping the system hand off gracefully when it encounters uncertainty [EMERGING].

## 4. Empirical Evidence on Trust and Oversight

### 4.1 Trust formation

Trust in AI systems forms through: initial disposition (some users are more trusting), early experience (first interactions disproportionately shape trust), performance feedback (reliability over time), explanation quality (understanding *why* builds calibrated trust), and consistency (predictable behavior builds trust; erratic behavior destroys it) [ESTABLISHED]. Trust is fragile: a single significant failure can collapse trust that took many successes to build, and trust recovery is slow [ESTABLISHED].

### 4.2 Trust repair

After failures, trust repair requires: acknowledgment of the failure, explanation of what went wrong, evidence of correction, and demonstrated improved reliability over time [ESTABLISHED]. Interfaces that hide failures or blame the user destroy trust faster than the failures themselves [ESTABLISHED]. Transparency about limitations — "this system is unreliable for X" — paradoxically increases trust by enabling appropriate reliance [ESTABLISHED].

### 4.3 The explanation paradox

Explanations are intended to calibrate trust, but empirical evidence is mixed [CONTESTED]. Explanations can improve decision quality when they help users verify AI reasoning; they can also increase acceptance of wrong answers by creating an illusion of understanding — users see a plausible explanation and stop checking [ESTABLISHED]. The explanation paradox: explanations that make AI seem more understandable can increase over-reliance without improving actual verification ability [ESTABLISHED]. Effective explanations must support *verification*, not just *acceptance* — showing what evidence supports the claim, what alternatives were considered, and where uncertainty lies [EMERGING].

### 4.4 Vigilance and monitoring performance

Human monitoring of automated systems shows well-documented vigilance decrement: detection rates for rare events decline over time-on-task, and monitoring is cognitively demanding even when events are infrequent [ESTABLISHED]. AI systems that produce few alerts (because they are reliable) paradoxically make monitoring harder — the human has nothing to check and loses the skill to check when needed [ESTABLISHED]. Design responses include: varying task demands, providing meaningful work during monitoring, periodic calibration tests (does the human still catch planted errors?), and adaptive automation that increases human workload when vigilance is likely low [EMERGING].

## 5. Designing for Appropriate Reliance

### 5.1 Calibrated confidence display

Systems should communicate confidence honestly: not just "high/medium/low" but calibrated probabilities where feasible, and explicit uncertainty when the system doesn't know [ESTABLISHED]. Confidence display is most useful when it is *predictive* — when stated confidence correlates with actual accuracy — which requires calibration work on the model side (see CH102 for calibration metrics) [ESTABLISHED]. Miscalibrated confidence is worse than no confidence: it teaches users wrong trust levels [ESTABLISHED].

### 5.2 Verification affordances

Interfaces should make verification easy: click-through to sources, side-by-side comparison with alternatives, diffs showing what changed, and "show me why" explanations that reveal reasoning [ESTABLISHED]. Verification must be *cheaper* than blind acceptance — if checking takes more effort than trusting, users will trust [ESTABLISHED]. This is a design constraint, not a suggestion.

### 5.3 Graceful escalation

Systems should know when to ask for help: escalate when confidence is low, when the situation is novel, when stakes are high, or when the human's input would materially change the outcome [ESTABLISHED]. Escalation must be well-designed: the system should present what it knows, what it's unsure about, and what it needs — not just "I'm stuck" [EMERGING]. Poor escalation (vague requests, excessive escalation for trivial issues) trains users to ignore the system's requests for help [ESTABLISHED].

### 5.4 Contestability and recourse

Users must be able to contest AI decisions: challenge outputs, correct errors, appeal automated decisions, and receive explanations they can act on [ESTABLISHED]. Contestability is both an ethical requirement (human dignity, due process) and a practical one (users who can correct errors trust the system more and catch more errors) [ESTABLISHED]. Interfaces that make contestation easy — "this is wrong" buttons, correction workflows, appeal paths — produce better outcomes than those that make it hard [ESTABLISHED].

### 5.5 Cognitive forcing functions

An emerging design approach is the *cognitive forcing function*: interface elements that require the human to engage cognitively before accepting AI output, rather than passively receiving it [ESTABLISHED]. Examples include: requiring users to predict the answer before seeing the AI's suggestion, asking users to identify what evidence supports a claim before revealing the AI's reasoning, or forcing a delay between AI output and acceptance to prevent impulsive agreement [ESTABLISHED]. Empirical studies show that cognitive forcing functions reduce over-reliance on AI — users catch more AI errors — at the cost of increased interaction effort [ESTABLISHED]. The trade-off is real: forcing functions that are too burdensome will be routed around or abandoned, while those too subtle won't change behavior [EMERGING]. The design challenge is finding the minimum friction that preserves appropriate reliance without undermining the efficiency benefits that make AI assistance valuable [EMERGING].

### 5.6 Designing for skill preservation

Long-term reliance on AI risks skill atrophy: users who always accept AI suggestions may lose the ability to perform the task independently [EMERGING]. Interface designs that preserve skill include: occasional manual-mode prompts ("try this one yourself"), graduated assistance (more help for novices, less for experts), learning modes that explain rather than just do, and difficulty calibration that keeps tasks challenging enough to maintain competence [EMERGING]. The empirical evidence on effective interventions is thin — we know skill atrophy happens but don't yet know which designs prevent it [HYPOTHESIS]. This connects to the broader question of whether AI assistance is a crutch or a scaffold: scaffolds are removed as competence grows, crutches are not [CONTESTED].

### 5.7 Team-level oversight and distributed supervision

Oversight is not only individual: organizations deploy AI oversight at team and institutional levels — review boards, audit functions, compliance teams, and governance committees that monitor AI use across an organization [EMERGING]. Team-level oversight introduces new dynamics: diffusion of responsibility (no individual feels accountable for AI errors), normalization of deviance (small oversights accumulate), and the challenge of auditing systems whose behavior emerges from interaction rather than design [EMERGING]. Effective organizational oversight requires: clear accountability assignments (who is responsible when AI fails?), regular review cadences, incident escalation paths, and training that builds AI literacy across the organization — not just among specialists [EMERGING]. This connects to AI governance in Division 22 and to multi-agent oversight challenges in CH054.

## 6. Contested Questions

Several questions remain genuinely contested in the literature [CONTESTED]:

1. **Do explanations improve decisions or just increase acceptance?** Evidence is mixed; explanations help when they support verification but harm when they create false confidence [CONTESTED].
2. **Is more oversight always better?** Excessive oversight creates burden without improving safety; too little creates automation bias; the optimal level is context-dependent and not well understood [CONTESTED].
3. **Can trust be calibrated through interface design alone?** Some argue trust calibration requires model-side work (better calibration, honest uncertainty); others argue interface design can compensate for model limitations [CONTESTED].
4. **Should users know when they're interacting with AI?** Transparency requirements conflict with seamless UX; some argue disclosure reduces over-trust, others argue it reduces engagement without improving decisions [CONTESTED].

### 6.5 Measuring trust in deployment

Lab measures of trust — self-report scales, reliance rates in controlled tasks — may not transfer to deployment [ESTABLISHED]. In real use, trust manifests differently: users develop reliance patterns over weeks, trust is domain-specific (trusted for writing but not medical advice), and social context shapes reliance (deference to authority, peer recommendations) [ESTABLISHED]. Deployment measurement requires telemetry that respects privacy: aggregated reliance statistics, override rates, escalation frequency, and downstream outcome tracking where feasible [EMERGING]. The challenge is that the most important trust failures — silent over-reliance leading to undetected errors — leave no trace in usage logs; detecting them requires proactive evaluation, user research, and incident analysis [EMERGING].

### 6.6 Cultural and contextual variation in trust

Trust in automation is not universal: cultural dimensions (power distance, uncertainty avoidance), institutional context (regulation, liability, professional norms), and domain stakes (medical vs. entertainment) all shape how humans calibrate reliance on AI [ESTABLISHED]. A level of automation appropriate in one context may be unacceptable in another — medical diagnosis demands more oversight than movie recommendation [ESTABLISHED]. Designing for appropriate reliance therefore requires contextual inquiry: understanding the norms, incentives, and risk tolerances of the specific user population and deployment domain, not applying universal design patterns [EMERGING]. This connects to value-sensitive design (CH091) and the governance frameworks of Division 22.

## 7. Open Problems

Open problems include: measuring appropriate reliance in the wild (not just in lab studies); designing oversight for agents that act over hours or days; maintaining human skill under prolonged automation; calibrating trust in systems that improve continuously; and extending oversight frameworks to multi-agent and multi-human systems where accountability is distributed [EMERGING]. The deeper open problem is whether current HCI methods — designed for stable, inspectable systems — can scale to probabilistic, generative, agentic AI at all [HYPOTHESIS].

## 8. Conclusion

Human-AI interaction is ultimately about *shared control under uncertainty*. The field has moved from asking "can AI be trusted?" to asking "how can humans and AI maintain appropriate reliance over time?" The answer involves: honest capability signaling, verification affordances that make checking cheaper than trusting, escalation protocols that bring humans in when needed, contestability that preserves human agency, and oversight architectures (HITL/HOTL/HIC) matched to stakes and reliability. The central insight is that trust is not a property of the AI system alone — it is a property of the *relationship* between human and system, shaped by interface design, task context, and accumulated experience. Good human-AI interaction design is therefore not about making AI seem trustworthy; it is about making reliance *appropriate* — neither blind nor dismissive.

## Cross-References

- Chapter 91 (HCI Foundations and Human-Centered AI Principles; AIIS-19-091) — cognitive foundations of trust and oversight.
- Chapter 92 (Interface Design for AI Systems; AIIS-19-092) — interface patterns that implement oversight.
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — agent capabilities that oversight must govern.
- Chapter 104 (AI Safety, Alignment, and Misspecification; AIIS-21-104) — technical safety foundations underlying oversight needs.
- Chapter 95 (Accessibility, Inclusion, and HCI Evaluation; AIIS-19-095) — evaluation methods for trust and reliance.

## References / Further Reading

- Parasuraman, R., Sheridan, T. B., Wickens, C. D. "A Model for Types and Levels of Human Interaction with Automation." *IEEE Trans. Systems, Man, and Cybernetics* 30(3), 2000.
- Bainbridge, L. "Ironies of Automation." *Automatica* 19(6), 1983.
- Endsley, M. R. "Toward a Theory of Situation Awareness in Dynamic Systems." *Human Factors* 37(1), 1995.
- Lee, J. D. & See, K. A. "Trust in Automation: Designing for Appropriate Reliance." *Human Factors* 46(1), 2004.
- Hoff, K. A. & Bashir, M. "Trust in Automation: Integrating Empirical Evidence on Factors That Influence Trust." *Human Factors* 57(3), 2015.
- Bansal, G., et al. "Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance." *CHI 2021*.
- Bucinca, Z., et al. "To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI." *CHI 2021*.
- Vasconcelos, H., et al. "Explanations Can Reduce Overreliance on AI Systems During Decision-Making." *CSCW 2023*.
- Amershi, S., et al. "Guidelines for Human-AI Interaction." *CHI 2019*.
- Horvitz, E. "Principles of Mixed-Initiative User Interfaces." CHI 1999.
