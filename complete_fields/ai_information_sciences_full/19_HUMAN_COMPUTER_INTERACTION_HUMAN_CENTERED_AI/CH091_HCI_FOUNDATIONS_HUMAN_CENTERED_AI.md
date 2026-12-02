---
domain_id: AIIS-19-091
title: HCI Foundations and Human-Centered AI Principles
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [human-computer interaction, human-centered AI, human factors, interaction paradigms, mental models, usability, affordances, activity theory, cognitive load, trust]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/19_HUMAN_COMPUTER_INTERACTION_HUMAN_CENTERED_AI/CH091_HCI_FOUNDATIONS_HUMAN_CENTERED_AI.md
document_type: chapter
last_reviewed: 2026-11-29
---

# HCI Foundations and Human-Centered AI Principles

## Abstract

Human–computer interaction (HCI) is the discipline that studies, designs, and evaluates the ways humans and computational systems exchange information and share control. As AI systems move from narrow tools to general-purpose assistants and agents, HCI becomes the engineering discipline that determines whether system capability translates into human benefit. This chapter establishes the foundations of HCI as applied to AI: the cognitive and perceptual basis of interaction (attention, memory, mental models, situational awareness), the historical evolution of interaction paradigms (command line → GUI → conversational → agentic), core design principles (affordances, feedback, mapping, constraints), and the specific challenges AI introduces — probabilistic outputs, opacity, autonomy, delegation of judgment, and asymmetric competence. We formalize key constructs such as trust calibration, cognitive offloading, automation bias, and the levels-of-automation framework, and we survey the principal research traditions (cognitive walkthrough, activity theory, distributed cognition, value-sensitive design) that inform human-centered AI. The chapter concludes that HCI is not a layer applied after AI systems are built but a co-equal constraint on their design, and identifies open problems at the intersection of agency, accountability, and human autonomy.

## Keywords

human-computer interaction, human-centered AI, human factors, interaction paradigms, mental models, usability, affordances, cognitive load, trust calibration, automation bias

## 1. Introduction

The central question of HCI is deceptively simple: how should a system present information and accept action so that a human can accomplish their goals effectively, efficiently, and safely? For most of computing history the answer concerned deterministic systems whose behavior could, in principle, be fully specified. AI systems break that assumption. A foundation model or agent produces probabilistic, context-dependent outputs; it may be wrong in ways that are fluent and plausible; it may act autonomously over extended horizons; and its internal state is largely opaque to the user [ESTABLISHED]. HCI for AI is therefore not merely interface design — it is the study of how humans and probabilistic, partially autonomous machines can form effective partnerships [EMERGING].

The stakes are concrete. Empirical studies repeatedly show that automation designed without attention to human factors degrades performance: operators lose situational awareness, over-trust or under-trust system outputs, and fail to catch errors the system itself cannot detect [ESTABLISHED]. The aviation industry learned this lesson expensively through accidents in which highly reliable autopilots lulled crews into passivity, and medicine confronts it through clinical decision support that alerts so frequently that physicians ignore it [ESTABLISHED]. AI systems face the same failure modes at larger scale, which is why HCI foundations — not just usability heuristics — are prerequisites for responsible deployment.

This chapter covers: the human cognitive basis of interaction (§2); the historical evolution of interaction paradigms and what each taught us (§3); core design principles and their AI-specific reinterpretation (§4); AI-specific interaction challenges including trust, calibration, and delegation (§5); the major theoretical frameworks that organize HCI research (§6); and open problems (§7).

## 2. The Human Cognitive Basis of Interaction

### 2.1 Perception, attention, and the limits of human processing

Human interaction is bounded by hard perceptual and cognitive limits that interface design must respect [ESTABLISHED]. Visual working memory holds roughly 3–4 chunks of information; change blindness means users miss alterations outside their focus; inattentional blindness causes missed critical alerts when attention is elsewhere [ESTABLISHED]. These limits imply design rules that apply doubly to AI systems, which generate far more information than a human can monitor: salience must be engineered, alerts must be interruptive only when warranted, and information density must match the operator's task demands.

Situation awareness — perception of elements, comprehension of their meaning, and projection of their future state — is the cognitive foundation of supervisory control [ESTABLISHED]. Endsley's three-level model of situation awareness has been validated across domains from aviation to process control, and it predicts exactly how AI supervision fails: operators lose Level 1 awareness when systems summarize rather than display raw data, lose Level 2 when opaque models withhold the reasoning behind recommendations, and lose Level 3 when they can no longer anticipate system behavior [ESTABLISHED].

### 2.2 Mental models and the gulf of execution/evaluation

Users interact through *mental models* — internal representations of how a system works — which are often wrong, incomplete, and resistant to correction [ESTABLISHED]. Norman's gulf of execution (the gap between user intent and the actions a system affords) and gulf of evaluation (the gap between system state and the user's ability to perceive it) remain the most useful abstraction for diagnosing interaction failures [ESTABLISHED]. AI systems widen both gulfs dramatically: the gulf of evaluation is widened because a model's internal reasoning is hidden, so users cannot tell *why* an output was produced or whether it is reliable; the gulf of execution is widened because natural-language or agentic interfaces accept extremely broad intents whose mapping to system action is unpredictable [ESTABLISHED].

### 2.3 Cognitive load, offloading, and skill degradation

Cognitive load theory distinguishes intrinsic load (task difficulty), extraneous load (poor design), and germane load (schema construction) [ESTABLISHED]. AI assistants reduce intrinsic and extraneous load but introduce a subtler hazard: *cognitive offloading* can atrophy the skills being offloaded [EMERGING]. Studies of autocomplete, spell-check, and GPS navigation show measurable declines in spelling, recall, and spatial navigation ability with heavy reliance [ESTABLISHED]. The HCI design question is not whether to offload cognition — offloading is the point — but whether the human retains enough skill and awareness to supervise, intervene, and recover when the system fails [HYPOTHESIS, with emerging empirical support].

### 2.4 Heuristics, biases, and automation effects

Humans bring systematic biases to interaction: automation bias (over-reliance on automated cues), anchoring on first suggestions, confirmation-seeking in ambiguous outputs, and the illusion of explanatory depth [ESTABLISHED]. AI outputs are unusually persuasive because they are fluent, confident, and personalized; users anthropomorphize assistants and attribute understanding and intent where none exists [ESTABLISHED]. Design must counteract these tendencies rather than exploit them — persuasive design of AI outputs is now recognized as a distinct ethical and usability problem, since fluent errors are more dangerous than obviously machine-like ones [EMERGING].

## 3. Historical Evolution of Interaction Paradigms

Understanding current AI interfaces requires the historical sequence, because each paradigm embedded assumptions that AI now strains [HISTORICAL].

### 3.1 Batch, command-line, and conversational eras

The earliest computing required users to adapt entirely to the machine: punch cards, batch jobs, command-line syntax memorized by specialists [HISTORICAL]. The command-line interface (CLI) established enduring HCI principles — explicit commands, composable tools, scriptability — but demanded that users internalize machine grammar [ESTABLISHED]. The conversational metaphor (natural language as the interface) appeared early — ELIZA (1966), SHRDLU (1970s), and command-and-control speech systems — but failed for general use because narrow competence produced brittle, frustrating interactions [HISTORICAL].

### 3.2 The graphical user interface

The GUI (Xerox PARC → Apple Macintosh → Microsoft Windows, 1970s–1980s) established the paradigm that dominated computing for forty years: direct manipulation, visible objects, WIMP (windows, icons, menus, pointer), and the desktop metaphor [HISTORICAL]. Its lasting contributions include Nielsen's ten usability heuristics (visibility of system status, match between system and real world, user control, consistency, error prevention, recognition over recall, flexibility, minimalist design, error recovery, help) [ESTABLISHED], which remain the standard checklist for AI interface design. The GUI paradigm assumes the user performs discrete, inspectable actions on visible objects — an assumption agentic AI violates when it acts asynchronously and invisibly [ESTABLISHED].

### 3.3 Web, mobile, and touch paradigms

The web normalized hyperlink navigation, search-as-interface, and infinite content feeds; mobile added touch, gesture, context sensing, and always-on presence [HISTORICAL]. Each added constraints (small screens, interrupt-driven attention, one-handed use) that shape AI interface design today. Voice interfaces (early 2000s onward) introduced hands-free, eyes-free interaction but exposed the *Gulf of Articulation*: users cannot easily specify precise commands in speech [ESTABLISHED].

### 3.4 The AI/agentic paradigm

The current shift — conversational assistants, copilots, and agents that plan and execute multi-step tasks — is arguably the largest paradigm change since the GUI, because it changes *who initiates and who controls* [EMERGING]. The interface is no longer a surface of objects but a negotiation channel: the system proposes, the user disposes; the system acts over time, not instantaneously; the system's competence varies by domain and input in ways the user cannot fully predict [ESTABLISHED]. Each prior paradigm contributed tools — direct manipulation, recognition over recall, progressive disclosure — that remain necessary but no longer sufficient [ESTABLISHED].

## 4. Core Design Principles and Their AI Reinterpretation

### 4.1 Affordances, signifiers, and constraints

Gibson's affordances — action possibilities offered by an environment — and Norman's signifiers — cues that communicate those possibilities — remain foundational [ESTABLISHED]. AI systems pose a novel problem: an assistant *affords* nearly everything a human can express in language, which makes affordances uninformative. Effective AI interfaces therefore impose artificial constraints: capability disclosures ("I can search, summarize, and draft but cannot send email"), scope limitations, and explicit action boundaries [EMERGING]. Constraints that would be friction in a GUI become safety features when the cost of a misunderstood natural-language command is high.

### 4.2 Feedback, visibility of status, and progressive disclosure

Visibility of system status is the first Nielsen heuristic and the most violated in AI systems, because generation is slow, asynchronous, and opaque [ESTABLISHED]. Effective AI interfaces show intermediate states (streaming tokens, plan steps, tool calls, confidence cues), expose what the system is doing and why, and allow interruption and correction at every stage [ESTABLISHED]. Progressive disclosure — showing detail on demand — is essential for managing information overload from capable systems, but creates tension with transparency: users cannot supervise what they cannot see, and auditing requires access to details the interface hides by default [CONTESTED — transparency vs. usability trade-off is unresolved].

### 4.3 Mapping and natural mappings

Good mappings align controls with their effects spatially, temporally, and semantically [ESTABLISHED]. Conversational interfaces have weak mappings by nature: a chat log maps to system state only loosely. Modern solutions include structured canvases (the user and system share an editable artifact), inline diffs, plan visualizations, and provenance-linked citations that map outputs back to sources [EMERGING].

### 4.4 Error prevention and recovery

Since prevention is impossible for probabilistic systems, AI interfaces must excel at *detection and recovery*: confidence cues, verification affordances (diffs, citations, preview-before-commit), undo and rollback, and graceful degradation [ESTABLISHED]. The design goal shifts from "prevent errors" to "make errors cheap, visible, and correctable" [ESTABLISHED].

### 4.5 Feedback loops, control, and the locus of agency

A foundational HCI principle is that systems should give users a sense of control — predictability, reversibility, and the ability to influence outcomes [ESTABLISHED]. AI systems strain this principle in three ways: outputs are probabilistic (the same input may yield different results), behavior is partly opaque (users cannot fully predict what the system will do), and autonomy means the system acts without continuous user initiation [ESTABLISHED]. Restoring perceived control requires explicit mechanisms: preview and confirmation for consequential actions, undo and rollback for committed actions, pause and redirect for ongoing processes, and transparency about what the system will do next [ESTABLISHED]. Perceived control — the user's belief that they can influence outcomes — matters as much as actual control; interfaces that *appear* controllable but are not produce frustration and distrust, while interfaces that are genuinely controllable but appear rigid produce disuse [EMERGING]. The design goal is *calibrated agency*: users should understand what they can control, what the system controls, and where the boundaries lie [EMERGING].

## 5. AI-Specific Interaction Challenges

### 5.1 Trust and trust calibration

Trust in automation is a well-studied construct: appropriate trust (matching reliance to actual capability) maximizes performance; over-trust produces automation bias and missed failures; under-trust produces disuse and lost benefit [ESTABLISHED]. AI systems are hard to calibrate because capability is *uneven* — a model may excel at summarization and fail at arithmetic within the same session — and competence varies with phrasing the user cannot see [ESTABLISHED]. Trust calibration requires honest capability signaling: calibrated confidence display, explicit uncertainty, demonstrated competence over time, and — critically — *predictable failure modes* so users learn when not to trust [EMERGING].

### 5.2 Levels of automation and the delegation problem

Parasuraman, Sheridan, and Wickens' ten levels of automation (from full manual control to full autonomy) provide the standard framework [ESTABLISHED]. Each level assigns different allocations of information acquisition, analysis, decision selection, and action implementation between human and machine. AI assistants typically operate at levels 6–8 (computer decides, offers alternatives, executes if confirmed) but agentic systems increasingly reach level 9–10 (full autonomy) in bounded domains [ESTABLISHED]. The delegation problem — how much authority to transfer and how to reclaim it — is the central governance question of human-AI interaction [EMERGING]. Empirically, humans are poor at monitoring intermittent automation and at resuming manual control after long disengagement (the "out-of-the-loop" problem) [ESTABLISHED].

### 5.3 Explainability at the interface

Explanations must be designed for the user's decision, not the model's internals: contrastive explanations (why this output vs. alternatives), selective rationales, and example-based explanations outperform feature-attribution dumps for lay users [ESTABLISHED]. Over-explanation can increase over-trust by creating an illusion of understanding — a documented phenomenon in explainable AI research [ESTABLISHED]. The open problem is explanations that support *appropriate* reliance rather than mere acceptance [CONTESTED].

### 5.4 Anthropomorphism and the ELIZA effect

Users attribute intentions, emotions, and competence to conversational agents [ESTABLISHED]. Mild anthropomorphism improves engagement but risks misplaced trust, emotional dependence, and manipulation; it also creates expectations of reciprocity and memory the system may not have [EMERGING]. Design choices — names, avatars, first-person language, disclaimers — measurably shift user behavior and must be treated as safety-relevant parameters, not cosmetic ones [EMERGING].

### 5.5 Asynchronous agency and the collapse of turn-taking

Conversational interfaces borrow the turn-taking structure of dialogue, but agents break it: they act asynchronously, interrupt, retry, and run for hours [ESTABLISHED]. The HCI community has not converged on interaction primitives for asynchronous, partially autonomous collaborators — how to show plans, how to approve sub-steps, how to handle the user being unavailable when the agent needs a decision — and this is a major open design space [EMERGING].

### 5.6 Human-AI teams and organizational interaction

HCI for AI extends beyond the individual user to teams and organizations: AI systems increasingly mediate collaboration between people — shared assistants, automated summaries of team communication, AI-mediated meeting facilitation, and decision-support systems used by groups [EMERGING]. This introduces new interaction questions: how do teams develop shared mental models of what the AI knows and does? How is accountability distributed when an AI contributes to a group decision? How do AI recommendations affect team dynamics — do they homogenize opinions, amplify dominant voices, or marginalize dissent? Research on algorithmic aversion and appreciation in group settings shows that teams often discount AI input when it contradicts the emerging consensus, even when the AI is correct — a dynamic that can entrench groupthink rather than correct it [EMERGING]. Organizational adoption adds a further layer: workflow integration, training, governance, and the renegotiation of professional roles that AI assistance provokes [ESTABLISHED].

## 6. Theoretical Frameworks Organizing HCI Research

### 6.1 Activity theory and distributed cognition

Activity theory models human activity as subjects acting on objects through tools within rules, community, and division-of-labor structures [ESTABLISHED]. It is powerful for analyzing AI systems as *tools within activity systems*: an AI coding assistant is not merely a tool but reshapes the object of work, the community's division of labor, and the rules of what counts as acceptable code [ESTABLISHED]. Distributed cognition extends this: cognition is distributed across people, artifacts, and environments — an insight that reframes "where intelligence resides" in human-AI teams and justifies analyzing the *system* (human + AI + environment) rather than either component alone [ESTABLISHED].

### 6.2 Value-sensitive design and human-centered AI

Value-sensitive design (VSD) integrates human values into design through conceptual, empirical, and technical investigations [ESTABLISHED]. Human-centered AI extends this with explicit commitments: AI should augment rather than replace human capability, respect human autonomy, be accountable, and align with human values across contexts [ESTABLISHED]. These commitments translate into design requirements — meaningful human control, contestability of automated decisions, and support for human dignity and skill — that the rest of this division operationalizes.

### 6.3 The interaction continuum: automation to augmentation

A useful organizing distinction: systems can *automate* (replace human work), *augment* (enhance human capability while humans retain control), or *mediate* (shape human-human and human-information relationships) [ESTABLISHED]. The same technology can occupy different points depending on design choices. HCI research consistently finds augmentation designs produce better outcomes than automation designs for complex, high-stakes work — because humans retain contextual judgment and can catch errors [ESTABLISHED]. This is a design conclusion, not a law of nature, and the right balance is domain-dependent [CONTESTED].

### 6.4 HCI research methods for AI systems

Evaluating and studying human-AI interaction requires methods adapted from HCI but modified for probabilistic systems: controlled experiments (comparing interface designs, measuring reliance and performance), longitudinal field studies (capturing trust calibration and skill development over time), diary and experience-sampling methods (capturing in-situ interaction), telemetry analysis (aggregate usage patterns at scale), and qualitative methods (interviews, contextual inquiry) to understand user experience [ESTABLISHED]. The methodological challenge is that AI systems are non-deterministic — the same interface may produce different behaviors across sessions — so experimental designs must account for within-system variance in addition to between-condition variance [ESTABLISHED]. Wizard-of-Oz studies — where a human simulates AI behavior — remain valuable for exploring interaction designs before committing to model development [ESTABLISHED].

## 7. Open Problems

Several problems remain unresolved at the foundations of human-AI interaction [EMERGING]: (1) how to represent and communicate *uneven, context-dependent competence* honestly at scale; (2) how to design interfaces for agents whose plans and state are partially hidden; (3) how to preserve human skill and judgment under prolonged AI assistance; (4) how to calibrate trust in systems that improve continuously after deployment; and (5) how to extend HCI methods — designed for stable, inspectable systems — to probabilistic, generative, and agentic ones [HYPOTHESIS]. Chapter CH092 addresses interface-level design; CH093 develops the trust/oversight framework; CH094 covers generative interaction specifically; and CH095 covers evaluation methodology.

## 8. Conclusion

HCI foundations provide the cognitive science, design principles, and historical lessons that make AI systems usable, trustworthy, and safe. The central insight of this chapter is that AI interaction is a *new paradigm* requiring new primitives — for delegation, uncertainty, asynchronous agency, and calibrated reliance — while still depending on timeless principles: visibility, feedback, recoverability, and respect for human cognition. Treating HCI as an afterthought produces systems that are capable but unusable, or usable but unsafe; treating it as a co-equal discipline produces systems that genuinely augment human intelligence.

## Cross-References

- Chapter 53 (Tool-Using Agents and Agent-Environment Integration; AIIS-10-053) — agent tool use and the agent-computer interface are direct descendants of HCI principles.
- Chapter 39 (Dialogue Systems and Conversational AI; AIIS-07-039) — conversational interaction history underlying modern AI interfaces.
- Chapter 93 (Human-AI Interaction: Trust, Oversight, and HITL/HOTL; AIIS-19-093) — operationalizes the trust and delegation frameworks introduced here.
- Chapter 94 (Generative Interaction and Co-Creation; AIIS-19-094) — applies these foundations to prompt-and-refine interaction.
- Chapter 95 (Accessibility, Inclusion, and HCI Evaluation; AIIS-19-095) — extends foundations to inclusive design and evaluation methodology.

## References / Further Reading

- Norman, D. A. *The Design of Everyday Things* (Basic Books, 2013).
- Nielsen, J. "Ten Usability Heuristics." Nielsen Norman Group (1994).
- Parasuraman, R., Sheridan, T. B., Wickens, C. D. "A Model for Types and Levels of Human Interaction with Automation." *IEEE Trans. Systems, Man, and Cybernetics* 30(3), 2000.
- Endsley, M. R. "Toward a Theory of Situation Awareness in Dynamic Systems." *Human Factors* 37(1), 1995.
- Shneiderman, B. "Human-Centered AI." Oxford University Press, 2022.
- Amershi, S., et al. "Guidelines for Human-AI Interaction." *CHI 2019*.
- Horvitz, E. "Principles of Mixed-Initiative User Interfaces." CHI 1999.
- Bainbridge, L. "Ironies of Automation." *Automatica* 19(6), 1983.
- Parasuraman, R. & Riley, V. "Humans and Automation: Use, Misuse, Disuse, Abuse." *Human Factors* 39(2), 1997.
- Wertheim, J. "Moving Up the Continuum of Human-Machine Teaming." Human-AI Interaction proceedings, 2023.
