---
id: hci-02
title: "Cognitive Psychology for HCI"
domain: human_computer_interaction
subdomain: cognitive_psychology
abstract: "Cognitive psychology studies mental processes — perception, attention, memory, learning, reasoning — that underpin interaction design. This treatise covers core cognitive theories (working memory, long-term memory, attention, mental models), their application to interface design, cognitive load theory, expertise and skill acquisition, error mechanisms (slips, mistakes), and the implications for designing usable systems."
keywords: [cognitive psychology, working memory, attention, mental models, cognitive load, memory, learning, errors, HCI]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Card Moran Newell Psychology of HCI, Norman Design of Everyday Things, Sweller Cognitive Load Theory, Wickens Engineering Psychology]
evidence_class: widely_accepted_practice
related: [hci-01, hci-03, hci-13]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/32_HUMAN_COMPUTER_INTERACTION/02_cognitive_psychology.md
document_type: document
last_reviewed: 2026-11-25
---

# Cognitive Psychology for HCI

## 1. Why Cognition Matters in HCI

Users' mental processes determine how they perceive interfaces, remember information, learn systems, make decisions, and commit errors. Understanding cognition enables design that aligns with human capabilities — reducing cognitive load, supporting memory, guiding attention, preventing errors.

Core cognitive processes relevant to HCI: perception, attention, memory (working + long-term), learning, reasoning, language processing, decision-making.

## 2. Perception and Attention

### 2.1 Visual perception

- **Gestalt principles**: proximity, similarity, continuity, closure, common fate — users perceive grouped elements as units.
- **Figure-ground**: distinguish foreground from background — design for clear hierarchy.
- **Perceptual constancy**: recognize objects despite changes — users recognize icons regardless of size/color.

### 2.2 Attention

- **Selective attention**: focus on relevant information — design for salience, reduce distractions.
- **Divided attention**: multitasking — limited capacity, design for single-focus tasks.
- **Inattentional blindness**: miss unexpected events — critical information must be salient.
- **Change blindness**: miss changes between views — highlight changes explicitly.

Design implications: use visual hierarchy, salience, grouping — guide attention to important elements.

## 3. Memory Systems

### 3.1 Working memory (short-term)

Limited capacity (~4 chunks, Cowan 2001) — holds current information for processing:

- **Chunking**: group information into meaningful units — phone numbers as chunks.
- **Design**: minimize working memory load — don't require users to remember information across screens.
- **External memory**: use interface as external memory — display information rather than requiring recall.

### 3.2 Long-term memory

- **Declarative**: facts, events — semantic (concepts) + episodic (experiences).
- **Procedural**: skills, habits — learned through practice.
- **Design**: leverage recognition over recall — menus vs. commands; consistent patterns build procedural memory.

### 3.3 Memory in interface design

- **Recognition vs. recall**: recognition easier than recall — provide visible options (menus, autocomplete).
- **Spatial memory**: users remember locations — consistent placement aids navigation.
- **Muscle memory**: repeated actions become automatic — keyboard shortcuts for experts.

## 4. Mental Models

Users' internal representations of how systems work:

- **Mental models**: simplified understanding — 'file = document', 'folder = container'.
- **Design**: align interface with users' mental models — use familiar metaphors (desktop, trash can).
- **Mismatch problems**: system model ≠ user mental model — confusion, errors.
- **Conceptual models**: designers' intended understanding — communicate through design.

Example: users expect 'undo' to reverse last action — systems that violate this confuse users.

## 5. Cognitive Load Theory

Total cognitive load = intrinsic (task complexity) + extraneous (poor design) + germane (learning effort):

- **Intrinsic load**: inherent task difficulty — can't reduce, but can manage via scaffolding.
- **Extraneous load**: unnecessary processing from poor design — minimize via good design.
- **Germane load**: effort toward learning — support via practice, feedback.

Design goal: minimize extraneous load, manage intrinsic, support germane.

### Cognitive load reduction strategies

- **Chunking**: group related information.
- **Visual hierarchy**: emphasize important elements.
- **Progressive disclosure**: show essential first, details on demand.
- **Consistency**: reduce learning load via familiar patterns.
- **Minimize splits**: keep related information together (spatial/temporal contiguity).

## 6. Learning and Skill Acquisition

### 6.1 Learning stages

- **Cognitive stage**: conscious effort, slow, error-prone — novices.
- **Associative stage**: fewer errors, faster — developing skill.
- **Autonomous stage**: automatic, fluent — experts.

### 6.2 Design for learning

- **Scaffolding**: support early users, fade as they learn — tooltips, guided tours.
- **Practice**: enable repeated practice — undo, trial-and-error safe.
- **Feedback**: immediate feedback accelerates learning.
- **Mental model building**: help users understand system — tutorials, documentation.

### 6.3 Expertise reversal effect

Support that helps novices can hinder experts — design for both: hide advanced features, provide shortcuts.

## 7. Errors: Slips and Mistakes

### 7.1 Slips (execution errors)

Correct intention, wrong execution — automatic actions go wrong:

- **Capture errors**: habit overrides intention — autopilot takes wrong exit.
- **Description-similarity errors**: confuse similar items — click wrong button.
- **Loss of activation**: forget intention mid-task — get distracted.
- **Mode errors**: wrong mode active — insert vs. overwrite.

Design: prevent slips via constraints, confirmations for destructive actions, mode indicators.

### 7.2 Mistakes (planning errors)

Wrong intention — misunderstood task or system:

- **Rule-based mistakes**: apply wrong rule — wrong mental model.
- **Knowledge-based mistakes**: incomplete understanding — novel situation.

Design: prevent mistakes via clear feedback, mental model support, error recovery.

## 8. Reasoning and Decision-Making

### 8.1 Heuristics and biases

- **Availability heuristic**: judge by ease of recall — recent events seem more likely.
- **Anchoring**: rely on first information — initial values influence estimates.
- **Confirmation bias**: seek confirming evidence — users interpret data to confirm beliefs.

Design implications: present balanced information, avoid anchoring, support critical thinking.

### 8.2 Decision-making

- **Recognition-primed decision**: experts recognize patterns, act intuitively — design for pattern recognition.
- **Analytic decision**: novices reason step-by-step — design for guided analysis.
- ** satisficing**: choose first acceptable option — don't require optimal choice.

## 9. Language Processing

- **Reading**: users scan, don't read thoroughly — design for scannability (headings, bullets, bold).
- **Comprehension**: users understand faster with simple language — avoid jargon.
- **Working memory in reading**: don't require remembering across paragraphs — keep related info together.

## 10. Applications to Interface Design

| Cognitive principle | Design application |
|---------------------|-------------------|
| Working memory limits | Minimize memory load, use external memory (interface) |
| Recognition > recall | Provide visible options, menus, autocomplete |
| Attention is selective | Use salience, visual hierarchy, reduce distractions |
| Mental models | Align with user expectations, familiar metaphors |
| Cognitive load | Chunk information, progressive disclosure, consistency |
| Slips vs. mistakes | Constraints for slips, feedback for mistakes |
| Learning stages | Scaffolding for novices, shortcuts for experts |

## 11. Open Problems

- **AI interaction**: how do users form mental models of AI? — transparency, explainability.
- **Cognitive augmentation**: does technology enhance or atrophy cognition? — research ongoing.
- **Individual differences**: cognitive abilities vary — adaptive interfaces.
- **Long-term effects**: how does technology use affect cognition over time?
- **Measurement**: quantifying cognitive load, mental workload — NASA-TLX, physiological measures.

## 12. Summary

Cognitive psychology informs HCI design: working memory limits require minimizing load and using external memory; attention is selective, requiring salience and visual hierarchy; mental models must align with user expectations; cognitive load theory guides information presentation; learning stages inform scaffolding; error mechanisms (slips vs. mistakes) suggest different prevention strategies. Understanding cognition enables design that works with human capabilities rather than against them — the foundation of usable, learnable, and satisfying interfaces.

## 13. Formal Models of Cognition

### 13.1 The Atkinson–Shiffrin Model

The classical multi-store model (Atkinson & Shiffrin, 1968) divides memory into sensory registers, short-term store, and long-term store. Sensory memory holds raw input for tens to hundreds of milliseconds; attention transfers selected items into short-term store; rehearsal or elaboration transfers them into long-term store. The model is simplified — modern views treat memory as a continuum of activation rather than discrete stores — but it remains useful pedagogically and captures the key design insight: **attention is the bottleneck between perception and memory**. Interfaces that present information faster than users can attend to it lose information regardless of how clearly it is displayed.

### 13.2 Baddeley's Working Memory Model

Alan Baddeley's model refines working memory into four components:

- **Phonological loop** — holds and rehearses speech-based information (~2 seconds of material, about 7–9 items). Explains why users struggle to remember long product codes or URLs.
- **Visuospatial sketchpad** — holds visual and spatial information. Explains why users remember icon positions and screen layouts.
- **Central executive** — allocates attention between subsystems and coordinates processing.
- **Episodic buffer** (added later) — binds information across modalities into integrated episodes.

**Design implications.** Reducing phonological load (short labels, chunked numbers) helps users holding verbal information. Reducing visuospatial load (less visual clutter during tasks) helps users holding spatial information. Dual-task interference — e.g., listening to instructions while driving — follows directly: both tasks compete for the central executive and phonological loop.

### 13.3 ACT-R and Production Systems

The Adaptive Control of Thought–Rational (ACT-R) theory models cognition as production rules (if–then procedures) operating over declarative memory (facts) and procedural memory (skills). Cognitive task performance is predicted by the time to fire productions and the fan effect — retrieval time grows with the number of similar items competing in memory.

For HCI, ACT-R predicts that interfaces requiring many similar decisions (e.g., distinguishing between 40 similar icons) incur fan-effect costs. Distinctive visual coding (shape, color, position) reduces interference.

### 13.4 Signal Detection Theory and Interface Errors

User judgments on interfaces are signal-detection problems: distinguishing "system is working" from "system has failed," or "this message is important" from "noise." Signal detection theory decomposes performance into sensitivity ($d'$) and response criterion ($\beta$). Design implications:

- **Low $d'$** (hard to distinguish states) → make states more distinct: stronger contrast, clearer animations, redundant cues (color + icon + text).
- **High criterion** (conservative responding, users ignore alerts) → alerts may be tuned too strictly; conversely, frequent false alarms train users to ignore alerts — the "alarm fatigue" problem documented in clinical monitoring systems.

## 14. Worked Examples of Cognitive Principles

### 14.1 Chunking in Practice

A credit card number is 16 digits. Presented as `4532123456789012`, it exceeds working-memory capacity. Chunked as `4532 1234 5678 9012`, it becomes four chunks — within capacity. Phone numbers follow the same logic (`(555) 123-4567`). Interface design applies this everywhere: social security numbers, order IDs, API keys. The rule: **group into 3–4 meaningful units**, not arbitrary digit counts.

### 14.2 Change Blindness Demonstration

The classic "door study" (Simons & Levin, 1998) showed that when a person is distracted briefly (e.g., by being asked for directions), roughly half fail to notice the person answering being replaced by a different person. HCI relevance: **silent state changes are invisible to users**. When a background process changes data, re-renders content, or updates a dashboard, users will not notice unless the change is visually salient — hence explicit "data updated" indicators and highlighting of diffs in collaborative tools.

### 14.3 Mode Errors

Word processors have insert and overtype modes. Users intending to insert text at cursor position accidentally overwrite when the mode indicator is missed. This is a **slip**: the intention was correct, execution was wrong, because the mode was invisible or ambiguous. Remedy: mode indicators that are always visible, or eliminating modes entirely (modern editors largely removed overtype mode). The general principle: **don't hide state; if state exists, show it**.

### 14.4 Recognition vs. Recall in Menus

A command-line user must *recall* the exact command (`grep -r "pattern" ./src`). A GUI user can *recognize* it in a menu tree or find it via search. Recognition is roughly an order of magnitude more reliable and faster. However, menus impose a serial scanning cost as the option count grows (Hick–Hyman). Modern interfaces combine both: visible menus for recognition, plus command palettes and keyboard shortcuts for recall-efficient experts — serving both populations simultaneously.

## 15. Reason's Error Taxonomy in Depth

James Reason's human error taxonomy distinguishes three levels:

- **Skill-based slips** — automatic actions on autopilot fail: capture errors (taking the usual exit when intending another), description-similarity errors (selecting the wrong similar object), loss of activation (forgetting the goal mid-sequence).
- **Rule-based mistakes** — applying the wrong rule: a procedure was learned but misapplied to a situation where it doesn't fit. Common in software with complex mode logic.
- **Knowledge-based mistakes** — novel situations with no applicable rule; users reason from first principles and can still err. Rare but high-severity; typical of emergency response and incident handling.

**Design mapping.** Skill-based slips are best prevented by *constraints* and *forcing functions* (e.g., confirmation dialogs for irreversible actions, physical interlocks). Rule-based mistakes are best prevented by *clear feedback* and *consistent rules* — if the rule is uniform, it is easier to apply correctly. Knowledge-based mistakes are best prevented by *supporting information* — checklists, runbooks, documentation, and decision aids.

A "forcing function" example: a dangerous industrial control requires two-handed operation, making it physically impossible to trigger while touching the workpiece. Software analogues include typed confirmations ("type DELETE to confirm"), multi-step wizards for destructive flows, and "undo" windows that delay irreversibility.

## 16. Individual Differences and Adaptive Interfaces

Cognitive abilities vary systematically:

- **Working memory capacity** ranges widely; some users can hold 7 chunks, others 3. Interfaces that assume average capacity fail for the tails.
- **Spatial ability** affects navigation and map reading; users with low spatial ability benefit from text-based wayfinding cues ("Step 2 of 5: choose a plan").
- **Processing speed** declines with age; older users need more time for feedback and should never be timed out aggressively.
- **Prior experience** determines whether features are learned or discovered; novices need scaffolding, experts need shortcuts.

**Adaptive interface strategies**: adjust information density, default complexity, and shortcut availability based on observed behavior. However, adaptation itself imposes cognitive cost — users must build a second mental model of "how the system behaves differently for me," which can be worse than a well-designed static interface. Research consensus: adapt conservatively, always allow user override, and never hide functionality silently.

## 17. Exercises

1. **Baddeley analysis.** A driving navigation app gives spoken turn-by-turn directions while the driver also listens to a podcast. Using the working-memory model, explain the interference and predict which component is overloaded.
2. **Fan effect.** A launcher shows 50 app icons in a grid with no labels. Predict the cognitive cost of finding a specific app versus a launcher with categories. Relate to ACT-R's fan effect.
3. **Error classification.** Classify each as slip or mistake: (a) clicking "Send" instead of adjacent "Save draft"; (b) believing a spreadsheet formula recalculates automatically when it doesn't; (c) forgetting to attach a file mid-task because a notification appeared; (d) choosing the wrong troubleshooting rule for a novel error.
4. **Chunking design.** Design a chunked display format for a 20-character hexadecimal license key that stays within working-memory limits while remaining copy-paste friendly.
5. **Signal detection.** A system shows a red banner only when disk usage exceeds 95%. Users report ignoring it. Using signal detection theory, diagnose whether the problem is sensitivity ($d'$) or criterion ($\beta$) and propose two design fixes.

## 18. Additional Cognitive Phenomena Relevant to HCI

### 19.1 Inattentional blindness and interface change

Users focused on a primary task frequently miss unexpected changes elsewhere on screen. Classic demonstrations (Simons & Chabris, 1999) show that roughly half of observers miss a gorilla walking through a scene when counting basketball passes. HCI implications: critical alerts must break through focused attention — passive indicators (a small badge) fail; active signals (modal dialogs, sound, animation) work but must be reserved for genuinely critical events or they become ignored.

### 19.2 Prospective memory

Prospective memory is remembering to do something in the future ("remember to renew the subscription"). Interfaces externalize this burden: reminders, calendar entries, notification systems, "don't forget" prompts. Poor design example: a flow that requires users to remember information from step 1 at step 5 ("enter the code we sent you"). Good design: keep the information visible or re-present it at the point of need.

### 19.3 Cognitive tunneling under stress

Under stress or time pressure, users narrow attention to the immediate task — peripheral cues (warnings, secondary options, "are you sure?") are literally not perceived. Emergency interfaces, medical devices, and incident-response tools must therefore present critical information *in the focus path*, not in peripheral areas. This explains why critical alarms use flashing red and why aviation checklists put items directly in the line of sight.

### 19.4 The von Restorff effect

Items that differ from their surroundings are remembered better. In interface design: the most important element should be visually distinct — but only one thing should be "the" distinctive element per view. If everything is bold, colored, or animated, nothing stands out and the effect is lost.

### 19.5 Goal-gradient and completion effects

People accelerate effort as they approach a goal (goal-gradient effect) and are more likely to complete tasks with visible progress indicators. Progress bars, step counters ("Step 3 of 5"), and completion percentages exploit this — multi-step flows should always show remaining effort.

## 19. A Cognitive Design Audit Framework

Apply this checklist when evaluating any interface:

1. **Perception**: Can users see and distinguish all interactive elements? Is contrast sufficient? Are states (hover, focus, disabled) visually distinct?
2. **Attention**: Does visual hierarchy guide users to the primary task? Are there competing salience signals? Will users notice critical state changes?
3. **Memory**: Does any task require remembering information across screens? Are labels recognizable rather than requiring recall? Are positions consistent?
4. **Mental model**: Does the interface match users' expectations? Do metaphors align with real-world concepts? Are modes and states visible?
5. **Cognitive load**: Is information chunked appropriately? Is related content co-located? Is extraneous processing minimized?
6. **Errors**: Can slips be prevented by constraints? Can mistakes be caught by feedback? Is recovery easy?
7. **Learning**: Can novices succeed with scaffolding? Do experts have shortcuts? Does the interface support skill development?

Each question maps to measurable phenomena — a design audit becomes a structured assessment rather than subjective opinion.

## 20. Further Reading

- John R. Anderson, *Cognitive Psychology and Its Implications* — comprehensive cognitive psychology textbook underlying ACT-R.
- Alan Baddeley, "Working Memory" (2003, Science) — the canonical summary of the working-memory model.
- James Reason, *Human Error* (1990) — the definitive taxonomy of slips, lapses, and mistakes.
- Daniel Kahneman, *Thinking, Fast and Slow* — heuristics and biases with accessible explanations.
- Christopher Wickens, *Engineering Psychology and Human Performance* — applied cognitive psychology for design.
- Gavriel Salvendy (ed.), *Handbook of Human Factors and Ergonomics* — broad reference for human capabilities and their design implications.
