---
id: rs-008
title: "Human Error, Human Factors, and Systemic Failures"
domain: reliability_and_safety
subdomain: human_factors
abstract: "Human error is a leading cause of system failures, yet traditional safety engineering often treats humans as unreliable components. This treatise covers human factors engineering, human error models (slips, lapses, mistakes), the systems approach to human error (Reason's Swiss cheese model, Leveson's STAMP), human reliability analysis, and the design of systems that account for human capabilities and limitations."
keywords: [human error, human factors, Swiss cheese model, STAMP, human reliability, error prevention, safety culture, usability]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Reason, 'Human Error' (1990)", "Leveson, 'Engineering a Safer World' (2011)", "Hollnagel, 'Safety-I and Safety-II' (2014)", "NASA Human Factors research"]
evidence_class: strongly_supported
related: [rs-006, rs-009, rs-010]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/45_RELIABILITY_AND_SAFETY/rs-008_human_error_systemic.md
document_type: document
last_reviewed: 2026-11-25
---

# Human Error, Human Factors, and Systemic Failures

Human error is implicated in 70–90% of accidents and incidents, yet traditional safety engineering often treats humans as unreliable components to be eliminated or automated. The human factors and systems safety communities have developed a deeper understanding: human error is not a cause but a symptom of systemic problems. This treatise covers human factors engineering, human error models, and the systems approach to understanding failures.





## Human error models

### Slips and lapses

- **Slips**: correct intention, wrong action (e.g., pressing wrong button). Caused by attention failures, similar controls.
- **Lapses**: correct intention, forgotten action (e.g., forgetting a step). Caused by memory failures, interruptions.

Slips and lapses are execution failures—people know what to do but fail to do it correctly.

### Mistakes

Mistakes are wrong intentions or wrong plans:

- **Rule-based mistakes**: applying the wrong rule or misapplying a rule.
- **Knowledge-based mistakes**: incorrect reasoning in novel situations.

Mistakes are planning failures—people intend the wrong thing or have incorrect mental models.

### Violations

Violations are deliberate departures from procedures:

- **Routine violations**: commonly accepted shortcuts.
- **Exceptional violations**: situational pressures.
- **Acts of sabotage**: intentional harm.

## Reason's Swiss cheese model

James Reason's Swiss cheese model (1990) explains how accidents occur despite multiple defenses:

- Each defense layer is like a slice of Swiss cheese with holes (latent conditions).
- Latent conditions (organizational, managerial, design) create holes in defenses.
- Active failures (human errors, equipment failures) are the final hole that aligns with latent condition holes.
- When holes align, an accident occurs.

The model emphasizes that accidents are systemic: latent conditions (poor training, inadequate procedures, organizational pressure) create the conditions for active failures.

## Leveson's STAMP

Nancy Leveson's Systems-Theoretic Accident Model and Processes (STAMP) (2011) treats safety as a control problem:

- **Safety is a control problem**: systems must be controlled to maintain safety constraints.
- **Unsafe control actions**: accidents occur when control actions are inadequate, missing, or incorrect.
- **Control structures**: hierarchies of controllers (humans, automation, procedures) must coordinate to maintain safety.

STAMP identifies four types of unsafe control actions:

1. **Not providing required control**: missing or inadequate control action.
2. **Providing unsafe control**: control action that causes hazard.
3. **Providing control too late**: delayed control action.
4. **Stopping control too soon**: premature termination of control.

STAMP is particularly effective for complex, software-intensive systems where traditional component-failure models struggle.

## Human reliability analysis

### THERP (Technique for Human Error Rate Prediction)

THERP decomposes tasks into basic actions and assigns error probabilities. Used in nuclear and chemical industries.

### CREAM (Cognitive Reliability and Error Analysis Method)

CREAM analyzes human performance using cognitive models and context factors. More flexible than THERP.

### HEART (Human Error Assessment and Reduction Technique)

HEART uses error-producing conditions (EPCs) to estimate human error probability. Used in process industries.

## Human factors engineering

### Design for human capabilities

- **Affordances**: design so actions are obvious.
- **Constraints**: prevent errors through design (poka-yoke).
- **Feedback**: provide clear feedback on actions.
- **Mental models**: align system behavior with user expectations.

### Usability

- **Learnability**: ease of learning.
- **Efficiency**: speed of use after learning.
- **Memorability**: ease of remembering how to use.
- **Errors**: error rate and recovery.
- **Satisfaction**: user satisfaction.

### Safety-critical UI design

- **Alarm management**: prioritize alarms, avoid alarm floods.
- **Mode awareness**: make system mode visible.
- **Confirmation for critical actions**: require confirmation for dangerous operations.
- **Fail-safe defaults**: default to safe state.

## Safety culture

Safety culture is the shared values, beliefs, and practices regarding safety:

- **Reporting culture**: employees feel safe reporting errors and near-misses.
- **Just culture**: distinguishing between human error, at-risk behavior, and reckless behavior.
- **Learning culture**: learning from incidents and near-misses.
- **Flexibility**: adapting procedures to circumstances.

## Human error in software systems

Software systems increasingly involve human operators:

- **Human-machine interfaces**: HMI design affects error rates.
- **Automation surprises**: unexpected automation behavior.
- **Mode confusion**: operator loses track of automation mode.
- **Out-of-the-loop performance**: degraded manual performance when automation fails.

## Assessment

Human error is not a cause of accidents but a symptom of systemic problems. The shift from "human error" to "system design" and "safety culture" represents a mature understanding that humans are not unreliable components but essential parts of complex systems. The challenge is designing systems that account for human capabilities and limitations while enabling effective human-automation collaboration.

## Human performance models

### The skill-rule-knowledge (SRK) framework

Jens Rasmussen's SRK model classifies human performance:

- **Skill-based**: highly practiced, automatic behavior (e.g., driving a familiar route). Fast, low mental workload, but vulnerable to slips.
- **Rule-based**: applying stored procedures (e.g., following a checklist). Requires recognition of the situation type.
- **Knowledge-based**: novel situations requiring analysis and problem-solving. Slow, high workload, prone to mistakes.

Errors occur differently at each level: slips/lapses at skill level, rule-based mistakes at rule level, knowledge-based mistakes at knowledge level.

### SRK and automation

Automation changes which level humans operate at:

- **Manual operation**: skill-based performance dominates.
- **Automation monitoring**: humans shift to knowledge-based supervision ("what is it doing? why?").
- **Automation takeover**: humans must re-engage skill-based control after periods of passivity—leading to skill degradation.

This is the **out-of-the-loop performance problem**: operators who supervise automation for long periods lose manual skills and situation awareness, making manual takeover difficult when automation fails.

## Cognitive factors in human error

### Situation awareness

Endsley's three-level model:

1. **Perception**: noticing relevant cues.
2. **Comprehension**: understanding what they mean.
3. **Projection**: predicting future states.

Failures at any level cause errors. Automation can degrade situation awareness by removing the need for direct engagement ("automation-induced complacency").

### Cognitive workload

Workload affects performance:

- **Too low**: boredom, vigilance decrement, missed signals.
- **Optimal**: peak performance.
- **Too high**: tunnel vision, errors, omission of steps.

The **Yerkes-Dodson law** describes the inverted-U relationship between arousal and performance. Safety-critical tasks often operate near the optimal point, leaving little margin for unexpected demands.

### Fatigue and circadian effects

- **Acute fatigue**: from extended wakefulness; impairs attention, memory, decision-making.
- **Circadian low**: 2–6 AM performance degradation equivalent to alcohol intoxication.
- **Chronic fatigue**: accumulated sleep debt; harder to recover.

Fatigue is a major contributor to industrial accidents, medical errors, and transportation incidents. Mitigations: rest breaks, shift scheduling, fatigue risk management systems (FRMS).

## Human factors engineering methods

### Task analysis

Break down tasks into subtasks, identify:

- **Cognitive demands**: memory, attention, decision-making.
- **Physical demands**: strength, dexterity, reach.
- **Environmental demands**: noise, vibration, temperature.
- **Social demands**: communication, coordination.

### Human reliability analysis (HRA)

Quantify human error probability:

**THERP** (Technique for Human Error Rate Prediction):
- Decompose tasks into basic actions (e.g., "read indicator", "select control").
- Assign nominal error probabilities (e.g., 0.001 for simple selection).
- Apply performance shaping factors (PSFs): stress, fatigue, training, procedures.
- Calculate task error probability.

**HEART** (Human Error Assessment and Reduction Technique):
- Identify error-producing conditions (EPCs): poor procedures, time pressure, unfamiliarity.
- Estimate base error probability, multiply by EPC weights.

**CREAM** (Cognitive Reliability and Error Analysis Method):
- Classify performance at each task step as precise/sharp/latent/opportunistic/nonchalant.
- Determine error probability based on classification and context.

### Usability engineering

ISO 9241-11 defines usability as effectiveness, efficiency, and satisfaction. Safety-critical usability adds:

- **Error prevention**: design so errors are impossible or easily corrected (poka-yoke).
- **Error recovery**: clear feedback, undo capability, confirmation for critical actions.
- **Situation awareness support**: display relevant information clearly.
- **Mode awareness**: make automation state visible.

## Safety culture deep dive

### Components of safety culture

- **Reporting culture**: employees feel safe reporting errors and near-misses without punishment.
- **Just culture**: distinguishes between human error (no blame), at-risk behavior (coaching), and reckless behavior (discipline).
- **Learning culture**: incidents are analyzed for systemic improvements, not just individual blame.
- **Flexibility**: procedures can be adapted to circumstances without violating safety.
- **Commitment**: leadership visibly prioritizes safety over production.

### Measuring safety culture

- **Surveys**: validated instruments (e.g., Safety Climate Inventory, AHRQ Hospital Survey on Patient Safety).
- **Behavioral indicators**: near-miss reporting rates, safety meeting attendance, procedure adherence.
- **Incident metrics**: lost-time injuries, severity rates, repeat incidents.

### Safety culture failures

- **Normalization of deviance**: accepting unsafe practices as normal (Challenger, Columbia).
- **Production pressure**: schedule pressure overriding safety procedures.
- **Blame culture**: punishing reporters, driving errors underground.
- **Complacency**: "it hasn't happened here" mentality after long accident-free periods.

## Human-automation interaction

### Levels of automation

Sheridan & Verplank's 10 levels (simplified):

1. **Manual**: human does everything.
2. **Decision support**: computer suggests options, human decides.
3. **Consistent basis**: computer executes if human approves.
4. **Semi-autonomous**: computer executes, human can veto.
5. **Full autonomy**: computer decides and acts; human monitors.

Higher automation reduces workload but increases out-of-the-loop problems and reduces situation awareness.

### Automation surprises

Unexpected automation behavior causes errors:

- **Mode confusion**: operator doesn't know which mode automation is in.
- **Automation bias**: over-relying on automation, ignoring contradictory evidence.
- **Clumsy automation**: automation that helps in normal situations but hinders in emergencies.

### Design principles for human-automation teams

- **Transparency**: automation explains its reasoning and confidence.
- **Appropriate reliance**: calibrate trust to automation reliability.
- **Graceful handoff**: smooth transition between human and automation control.
- **Shared situation awareness**: both human and automation have accurate models of the situation.

## Case study: Three Mile Island (1979)

The partial meltdown at Three Mile Island illustrates systemic human factors failures:

- **Ambiguous indicators**: the PORV (pilot-operated relief valve) indicator showed the valve command, not actual position—operators thought it was closed when it was stuck open.
- **Alarm overload**: hundreds of alarms activated simultaneously, overwhelming operators.
- **Misdiagnosis**: operators focused on wrong hypothesis (loss of coolant vs. actually they had it backwards).
- **Training gaps**: operators had not been trained on the specific accident scenario.
- **Procedures inadequate**: procedures didn't cover this failure mode.

The accident led to fundamental changes in control room design, alarm management, and operator training—demonstrating that human factors are system design issues, not just operator issues.

## Exercises

1. Classify the following as slip, lapse, mistake, or violation: (a) pressing wrong button, (b) forgetting a checklist step, (c) applying wrong procedure, (d) skipping safety check to save time.

2. Explain why automation can degrade situation awareness even while reducing workload. What design features mitigate this?

3. A control room has 200 alarms, 50 of which are standing (chronic). What alarm management actions would you recommend?

4. Compare THERP and HEART for human reliability analysis. When would you choose one over the other?

5. Describe three indicators of a poor safety culture in an organization.

## Further reading

- Reason, *Human Error* (Cambridge, 1990).
- Leveson, *Engineering a Safer World* (MIT Press, 2011).
- Hollnagel, *Safety-I and Safety-II* (2014).
- Endsley, "Designing for Situation Awareness," 2012.
- Sheridan, *Telerobotics, Automation, and Human Supervisory Control* (1992).
- Dekker, *The Field Guide to Understanding Human Error* (2014).

## Detailed human error taxonomies

### Reason's GEMS (Generic Error Modelling System)

Reason's GEMS classifies errors by the cognitive processes involved:

**Skill-based errors** (slips, lapses):
- **Slips**: wrong action, right intention (e.g., pressing wrong button).
- **Lapses**: forgotten action (e.g., forgetting to check a gauge).
- Cause: attention failures, similar controls, interruptions.
- Prevention: design (distinct controls), checklists, forcing functions.

**Rule-based errors** (mistakes):
- **Misapplication of rules**: applying wrong rule or misapplying correct rule.
- Cause: inadequate training, ambiguous procedures, time pressure.
- Prevention: better procedures, training, decision support.

**Knowledge-based errors** (mistakes):
- **Reasoning failures**: incorrect analysis in novel situations.
- Cause: incomplete knowledge, cognitive biases, time pressure.
- Prevention: expertise, decision support, simulation training.

### Violations taxonomy

**Routine violations**: commonly accepted shortcuts that deviate from procedures.
- Example: not wearing required PPE because "it's uncomfortable."
- Cause: procedure design flaws, production pressure, normalization of deviance.

**Exceptional violations**: situational pressures force deviation.
- Example: bypassing safety interlock to complete urgent task.
- Cause: conflicting goals, inadequate resources, time pressure.

**Acts of sabotage**: intentional harm.
- Cause: disgruntled employee, security breach, insider threat.
- Prevention: security measures, background checks, separation of duties.

## Human factors in specific domains

### Healthcare

- **Medical errors**: leading cause of death in US (estimated 250,000/year).
- **Alarm fatigue**: hospitals have hundreds of alarms; clinicians become desensitized.
- **Handwritten prescriptions**: illegible writing causes medication errors.
- **Electronic health records**: copy-paste errors, alert fatigue.

Mitigations: computerized physician order entry (CPOE), barcode medication administration, clinical decision support, alarm management.

### Aviation

- **Controlled flight into terrain (CFIT)**: controlled aircraft flies into ground.
- **Runway incursions**: aircraft/taxiing on wrong runway.
- **Loss of control**: upset from stall, spatial disorientation.

Mitigations: terrain awareness warning systems (TAWS), runway status lights, upset prevention training, crew resource management (CRM).

### Process industries

- **Human error in control rooms**: misreading indicators, wrong valve operation.
- **Alarm floods**: hundreds of alarms during upsets overwhelm operators.
- **Shift handover**: incomplete information transfer between shifts.

Mitigations: alarm management (EEMUA 191, ISA-18.2), shift handover procedures, simulator training.

## Human reliability quantification

### THERP example

Task: Operator must close valve V-101 within 10 minutes of alarm.

Decompose into subtasks:
1. Recognize alarm: 0.001 error probability.
2. Locate valve V-101: 0.01 error probability.
3. Turn valve clockwise: 0.001 error probability.
4. Verify valve closed: 0.01 error probability.

Task error probability ≈ 1 - (1-0.001)(1-0.01)(1-0.001)(1-0.01) ≈ 0.022 (2.2%).

Apply performance shaping factors (PSFs):
- Time pressure: ×5 → 11%.
- Poor lighting: ×2 → 22%.
- Unfamiliar procedure: ×3 → 66%.

Final HEP: ~66%—unacceptably high. Design changes needed.

### HRA limitations

- **Context dependence**: error probabilities vary widely by situation.
- **PSF subjectivity**: multiplying factors are estimates, not measurements.
- **Task decomposition**: arbitrary task breakdown affects results.
- **No learning**: doesn't account for experience or training effects.

HRA is best used for relative comparisons (which design is safer?) rather than absolute predictions.

## Safety culture assessment tools

### Safety Climate Inventory

Measures employee perceptions of:
- Management commitment to safety.
- Safety communication.
- Safety training.
- Reporting culture.
- Non-punitive response to errors.

### AHRQ Hospital Survey on Patient Safety

12 dimensions of patient safety culture:
1. Teamwork within units.
2. Teamwork across units.
3. Staffing.
4. Management expectations.
5. Learning orientation.
6. Feedback about error.
7. Frequency of event reporting.
8. Non-punitive response.
9. Staffing levels.
10. Management support.
11. Organizational learning.
12. Overall safety grade.

### Safety culture maturity model

1. **Pathological**: safety is a nuisance; cover-ups; blame.
2. **Reactive**: safety after accidents; compliance-driven.
3. **Calculative**: safety systems exist; procedures followed.
4. **Proactive**: safety is value; near-misses reported; continuous improvement.
5. **Generative**: safety is inherent; high reliability; collective mindfulness.

Most organizations are at calculative level; few reach generative.

## Human factors in software systems

### Usability vs. safety

Usability focuses on efficiency and satisfaction; safety adds error prevention and recovery. A usable system can still be unsafe if it allows dangerous errors; a safe system can be unusable if it's overly restrictive.

### Safety-critical UI design principles

**Mode awareness**: make automation state visible.
- Display current mode prominently.
- Use distinct visual indicators for different modes.
- Provide mode transition feedback.

**Alarm management**:
- Prioritize alarms by severity.
- Suppress nuisance alarms.
- Group related alarms.
- Provide clear alarm response procedures.

**Confirmation for critical actions**:
- Require explicit confirmation for dangerous operations.
- Display consequences before execution.
- Allow cancellation during execution.

**Fail-safe defaults**:
- Default to safe state on error.
- Require explicit action to enter dangerous modes.
- Auto-revert to safe state after timeout.

**Undo capability**:
- Allow reversal of non-destructive actions.
- Provide clear undo feedback.
- Prevent undo of irreversible actions.

### Automation surprises

Unexpected automation behavior causes errors:

- **Mode confusion**: operator doesn't know which mode automation is in.
- **Automation bias**: over-relying on automation, ignoring contradictory evidence.
- **Clumsy automation**: automation that helps in normal situations but hinders in emergencies.
- **Out-of-the-loop**: degraded manual performance when automation fails.

Mitigations: transparency (show what automation is doing), appropriate trust calibration, graceful handoff procedures.

## Human error in incident investigation

### Blameless postmortem principles

- **Focus on systems, not individuals**: "How did the system allow this error?" not "Who made the mistake?"
- **Assume good intent**: people were trying to do the right thing given their knowledge and context.
- **Identify contributing factors**: not just root cause but conditions that enabled error.
- **Actionable improvements**: specific, owned, time-bound changes.

### The "second story"

Sidney Dekker's concept: the official story (what happened) vs. the second story (why it made sense to the people involved). Understanding the second story reveals systemic issues that the official story misses.

### Learning from near-misses

Near-misses (incidents that could have caused harm but didn't) are valuable learning opportunities:

- **Report near-misses**: create psychological safety for reporting.
- **Analyze near-misses**: same analysis as actual incidents.
- **Share lessons**: disseminate across organization.
- **Track trends**: identify systemic issues before they cause harm.

## Human factors checklist for system design

When designing safety-critical systems, ask:

1. **Can users make errors?** If yes, how can design prevent or mitigate them?
2. **Is feedback clear?** Can users tell if their actions succeeded?
3. **Are dangerous actions protected?** Do they require confirmation or authorization?
4. **Is the system state visible?** Can users see what the system is doing?
5. **Can users recover from errors?** Is there undo or rollback?
6. **Are procedures usable?** Are they clear, concise, and accessible?
7. **Is training adequate?** Do users know how to use the system safely?
8. **Is the work environment suitable?** Lighting, noise, temperature, workload?

### Human factors integration in development

- **Early involvement**: human factors experts in requirements and design.
- **User testing**: real users test prototypes and systems.
- **Heuristic evaluation**: experts evaluate against usability principles.
- **Field studies**: observe users in real environments.
- **Incident analysis**: learn from human errors in operations.

Human factors is not a one-time activity but an ongoing process integrated throughout the system lifecycle.
