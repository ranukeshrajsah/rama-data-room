---
id: rs-006
title: "Safety Engineering: Hazard Analysis and Risk Management"
domain: reliability_and_safety
subdomain: safety_engineering
abstract: "Safety engineering applies systematic methods to identify, analyze, and mitigate hazards in systems. This treatise covers safety lifecycle models, hazard analysis techniques (HAZOP, FMEA, FTA, STPA), risk assessment and ALARP principles, safety requirements engineering, safety cases, and the integration of safety into system development."
keywords: [safety engineering, hazard analysis, HAZOP, FMEA, FTA, STPA, risk assessment, ALARP, safety case, safety requirements]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Leveson, 'Engineering a Safer World' (2011)", "NASA System Safety Handbook", "IEC 61508 functional safety standard", "UK MOD Def Stan 00-56 safety case guidance"]
evidence_class: widely_accepted_practice
related: [rs-007, rs-008, rs-009]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/45_RELIABILITY_AND_SAFETY/rs-006_safety_engineering.md
document_type: document
last_reviewed: 2026-11-25
---

# Safety Engineering: Hazard Analysis and Risk Management

Safety engineering applies systematic methods to identify, analyze, and mitigate hazards in systems. Unlike reliability engineering (which focuses on failure), safety engineering focuses on harm: preventing systems from causing injury, death, or environmental damage. This treatise covers safety lifecycle models, hazard analysis techniques, risk assessment, and safety case development.



## Safety lifecycle

Safety is managed throughout the system lifecycle:

### Concept and requirements

- **Hazard identification**: what could go wrong?
- **Safety requirements**: what must the system do to be safe?
- **Safety concept**: overall approach to safety.

### Design and development

- **Hazard analysis**: detailed analysis of hazards.
- **Safety design**: implementing safety features.
- **Verification and validation**: proving safety requirements are met.

### Operation and maintenance

- **Safety monitoring**: detecting hazardous conditions.
- **Maintenance**: ensuring safety features remain effective.
- **Incident investigation**: learning from failures.

### Decommissioning

- **Safe disposal**: ensuring safe end-of-life.

## Hazard analysis techniques

### HAZOP (Hazard and Operability Study)

HAZOP is a systematic, team-based technique for identifying hazards in process systems. It uses guide words (NO, MORE, LESS, REVERSE, etc.) applied to process parameters (flow, pressure, temperature) to identify deviations and their consequences. HAZOP is widely used in chemical, petroleum, and process industries.

### FMEA (Failure Mode and Effects Analysis)

FMEA identifies potential failure modes and their effects. For each component:

1. Identify failure modes.
2. Assess severity (S), occurrence (O), and detection (D) on 1–10 scales.
3. Calculate Risk Priority Number (RPN) = S × O × D.
4. Prioritize mitigation for high RPN items.

FMEA is widely used in automotive (AIAG-VDA), aerospace, and medical device industries.

### FTA (Fault Tree Analysis)

FTA is a top-down technique: start with an undesired event (top event) and decompose it into contributing causes using AND/OR gates. Quantitative FTA calculates the probability of the top event. Used in nuclear, aerospace, and chemical industries.

### STPA (System-Theoretic Process Analysis)

STPA (Leveson, 2011) is a newer technique based on systems theory rather than component failure. It identifies unsafe control actions and inadequate control structures. STPA is particularly effective for complex, software-intensive systems where traditional techniques struggle.

## Risk assessment

### Risk = Severity × Probability

Risk assessment combines the severity of harm and the probability of occurrence:

- **Qualitative**: risk matrices (low/medium/high).
- **Quantitative**: probabilistic risk assessment (PRA) using fault trees, event trees, and reliability models.

### ALARP principle

ALARP (As Low As Reasonably Practicable) requires that risk be reduced until the cost of further reduction is grossly disproportionate to the benefit. ALARP is used in UK and international safety regulation.

### Tolerable risk

Society tolerates some risk; the question is how much. Tolerable risk levels are set by regulators and vary by domain:

- **Aviation**: ~10^-9 per flight hour for catastrophic failure.
- **Nuclear**: ~10^-6 per year for core damage.
- **Medical devices**: risk-benefit analysis.

## Safety requirements engineering

Safety requirements specify what the system must do to be safe:

- **Functional safety requirements**: what the system must do (e.g., "the system shall shut down if temperature exceeds X").
- **Safety integrity levels (SIL)**: required safety integrity (IEC 61508).
- **Derived safety requirements**: allocated to subsystems.

### IEC 61508

IEC 61508 is the foundational functional safety standard. It defines Safety Integrity Levels (SIL 1–4) based on risk:

- SIL 1: lowest safety integrity.
- SIL 4: highest safety integrity.

SIL determines required techniques, diagnostic coverage, and proof testing intervals.

## Safety cases

A safety case is a structured argument that a system is safe. It includes:

- **Claims**: assertions about safety.
- **Evidence**: data supporting claims.
- **Argument**: logical structure linking evidence to claims.
- **Assumptions**: conditions under which the argument holds.

Safety cases are required in many domains: nuclear (ONR), rail (CENELEC), defense (UK MOD Def Stan 00-56), and increasingly in automotive (ISO 26262) and medical devices.

## Safety in software-intensive systems

Traditional safety engineering assumed hardware failures; modern systems are software-intensive. Challenges:

- **Complexity**: software is more complex than hardware.
- **Specification gaps**: safety requirements may be incomplete or incorrect.
- **Emergent behavior**: system behavior emerges from component interactions.
- **Human factors**: human operators are part of the system.

Approaches: STPA, formal methods, model-based development, safety certification.

## Assessment

Safety engineering is essential for systems where failure can cause harm. The field has evolved from component-focused analysis (FMEA, FTA) to system-theoretic approaches (STPA) that better handle software-intensive systems. The safety case concept provides a structured way to argue for safety. The challenge is that safety is not a property of components but of systems—and systems are increasingly complex, software-intensive, and interconnected.

## Detailed hazard analysis techniques

### HAZOP methodology

HAZOP (Hazard and Operability Study) applies guide words systematically to process parameters:

| Guide word | Meaning | Example deviation |
|---|---|---|
| NO/NOT | Negation of intent | No flow in pipe |
| MORE | Quantitative increase | Excessive pressure |
| LESS | Quantitative decrease | Low temperature |
| AS WELL AS | Qualitative increase | Extra contaminant |
| PART OF | Qualitative decrease | Missing reagent |
| REVERSE | Logical opposite | Flow reversed |
| OTHER THAN | Complete substitution | Wrong fluid |

For each parameter–guide word combination, the team asks: "What deviation is possible? What are the causes? What are the consequences? What safeguards exist? What additional safeguards are needed?"

HAZOP is team-based (typically 5–8 members with diverse expertise), structured (follows a documented procedure), and creative (uses brainstorming within a framework). It is labor-intensive but effective for process plants.

### FMEA/FMECA methodology

Failure Mode and Effects Analysis (and its extension FMECA—Failure Mode, Effects, and Criticality Analysis) proceeds:

1. **Define scope**: system, subsystem, or component boundary.
2. **Identify functions**: what each item is supposed to do.
3. **Identify failure modes**: how it can fail to perform its function.
4. **Assess effects**: what happens to the system/user/environment.
5. **Rate severity (S), occurrence (O), detection (D)**: typically 1–10 each.
6. **Calculate RPN** = S × O × D (1–1000).
7. **Prioritize**: high RPN items get mitigation first.

**Limitations**: RPN treats all combinations equally (S=10,O=1,D=1 same as S=1,O=1,D=10), doesn't account for interactions between failure modes, and detection ratings are subjective. AIAG-VDA FMEA (2019) addresses some issues with a different scoring approach.

### FTA methodology

Fault Tree Analysis builds a top-down logical model:

- **Top event**: the undesired outcome (e.g., "reactor meltdown").
- **Intermediate events**: contributing causes, connected by AND/OR gates.
- **Basic events**: fundamental failures with probabilities.

Quantitative analysis computes top event probability using Boolean algebra and probability rules. **Minimal cut sets** identify the smallest combinations of basic events causing the top event—these guide mitigation priority.

### STPA methodology

System-Theoretic Process Analysis (Leveson) steps:

1. **Define purpose and scope**: system boundaries, goals.
2. **Model control structure**: controllers, actuators, sensors, processes, and their interactions.
3. **Identify unsafe control actions (UCAs)**: four types (not provided, unsafe, too late, too soon).
4. **Identify causal scenarios**: how UCAs arise from process model flaws, inadequate feedback, or communication breakdowns.
5. **Determine requirements**: constraints that must be enforced.

STPA excels for software-intensive systems because it analyzes control inadequacies, not just component failures. It has been applied to autonomous vehicles, medical devices, and aerospace.

## Risk assessment frameworks

### Risk matrices

Qualitative risk assessment uses matrices like:

| | Catastrophic | Critical | Marginal | Negligible |
|---|---|---|---|---|
| **Frequent** | High | High | Medium | Medium |
| **Probable** | High | Medium | Medium | Low |
| **Occasional** | Medium | Medium | Low | Low |
| **Remote** | Medium | Low | Low | Low |
| **Improbable** | Low | Low | Low | Low |

Risk = f(severity, probability). The matrix compresses continuous judgments into actionable categories.

### ALARP and tolerability

**ALARP** (As Low As Reasonably Practicable): risk must be reduced until further reduction cost is grossly disproportionate to benefit. The "gross disproportion" factor typically ranges 2:1 to 10:1 depending on jurisdiction and risk level.

**Tolerability triangle**: risk is intolerable (must be eliminated), tolerable if ALARP (reduce as far as practicable), or broadly acceptable (no action needed).

### SIL determination (IEC 61508)

Safety Integrity Level is determined by risk graph:

- **SFF** (Safe Failure Fraction): fraction of failures that are safe or detected.
- **Route 1H**: qualitative (architectural constraints, diagnostic coverage).
- **Route 2H**: quantitative (PFD/PFH calculations).

| SIL | PFD (low demand) | PFH (high demand) |
|---|---|---|
| 1 | 10^-2 to 10^-3 | 10^-6 to 10^-7 /h |
| 2 | 10^-3 to 10^-4 | 10^-7 to 10^-8 /h |
| 3 | 10^-4 to 10^-5 | 10^-8 to 10^-9 /h |
| 4 | 10^-5 to 10^-6 | 10^-9 to 10^-10 /h |

## Safety requirements engineering

### Safety requirement types

- **Functional safety requirements**: what the system must do (e.g., "engage brakes when deceleration exceeds X").
- **Safety integrity requirements**: how reliably it must do it (SIL/ASIL level).
- **Safety constraints**: what the system must never do.
- **Derived requirements**: allocated from system to subsystem level.

### Requirements traceability

Every safety requirement must trace:

- **Upward**: to hazard analysis (which hazard does this mitigate?).
- **Downward**: to design elements, code, and tests (how is it implemented and verified?).

Traceability gaps mean either unmitigated hazards or unverified requirements—both certification blockers.

## Safety case structure

A safety case uses **Goal Structuring Notation (GSN)**:

- **Goals** (claims): "The system is acceptably safe."
- **Strategies**: argument decomposition ("by showing subsystem A is safe AND subsystem B is safe").
- **Solutions** (evidence): test results, analysis reports, certificates.
- **Context**: assumptions, definitions, scope.

GSN provides a visual, auditable argument. Regulators review the safety case to determine whether the argument is sufficient—not just whether the system works.

## Worked example: FMEA for an automotive braking system

| Item | Failure mode | Effect | S | O | D | RPN | Action |
|---|---|---|---|---|---|---|---|
| Brake pedal sensor | Stuck at zero | No brake input | 10 | 2 | 3 | 60 | Add redundant sensor |
| Brake ECU | Software crash | Loss of braking | 10 | 1 | 2 | 20 | Watchdog + fail-safe |
| Brake lines | Leak | Reduced pressure | 9 | 3 | 4 | 108 | Dual circuits |
| ABS module | False activation | Pulsing brakes | 6 | 4 | 5 | 120 | Improve algorithm |

The ABS module has highest RPN despite lower severity because occurrence and detection are worse. This illustrates why RPN prioritization can differ from intuition.

## Exercises

1. Apply HAZOP guide words "MORE" and "REVERSE" to a chemical reactor's temperature parameter. What deviations and consequences would you consider?

2. In the FMEA example above, recalculate priorities if the brake lines failure mode had S=9, O=1, D=9 (rare but undetectable). Does RPN ranking change? What does this reveal about RPN limitations?

3. Explain the difference between STPA and FTA. When would you choose STPA over FTA for an autonomous vehicle?

4. A safety function has PFD = 5×10^-4. What SIL does this correspond to? Is it acceptable for a SIL 2 requirement?

5. Draw a simple GSN argument for "the aircraft braking system is safe" with at least 3 goals, 2 strategies, and 3 evidence items.

## Further reading

- Leveson, *Engineering a Safer World* (MIT Press, 2011).
- NASA System Safety Handbook (NASA/SP-2015-456).
- IEC 61508 series, *Functional safety of electrical/electronic/programmable electronic safety-related systems*.
- UK MOD Def Stan 00-56, *Safety Management Requirements for Defence Systems*.
- Reason, *Human Error* (Cambridge, 1990).

## Safety lifecycle standards

### IEC 61508 lifecycle phases

The IEC 61508 safety lifecycle has 16 phases across three stages:

**Stage 1: Concept and definition**
1. Hazard and risk analysis
2. Safety requirements specification
3. Safety concept

**Stage 2: Realization**
4. System design and development
5. Hardware design and development
6. Software design and development
7. Installation and commissioning

**Stage 3: Operation and maintenance**
8. Operation and maintenance
9. Modification
10. Decommissioning or disposal

Each phase has required activities, documentation, and verification/validation.

### ISO 26262 automotive lifecycle

Automotive safety lifecycle includes:

1. **Item definition**: system boundaries, functions, interactions.
2. **Hazard analysis and risk assessment**: HARA identifies hazards, severity, exposure, controllability.
3. **Safety goals**: top-level safety requirements.
4. **Technical safety requirements**: allocated to hardware/software.
5. **Hardware/software development**: with ASIL-appropriate rigor.
6. **Verification and validation**: testing, analysis, inspection.
7. **Production and operation**: safety monitoring, field monitoring.

### DO-178C avionics lifecycle

Similar structure but with DO-178C-specific artifacts:

- **PSAC** (Plan for Software Aspects of Certification)
- **SDP** (Software Development Plan)
- **SVP** (Software Verification Plan)
- **SCMP** (Software Configuration Management Plan)
- **SQAP** (Software Quality Assurance Plan)
- **SAS** (Software Accomplishment Summary)

## Safety integrity levels in detail

### SIL assignment process

1. **Hazard identification**: what could go wrong?
2. **Risk assessment**: severity × probability.
3. **Risk reduction**: determine required risk reduction factor (RRF).
4. **SIL determination**: map RRF to SIL.

**Risk Reduction Factor (RRF)**: the factor by which risk must be reduced.

| SIL | RRF range |
|---|---|
| 1 | 10–100 |
| 2 | 100–1,000 |
| 3 | 1,000–10,000 |
| 4 | 10,000–100,000 |

### SIL verification techniques

For each SIL, required techniques include:

- **SIL 1**: basic testing, inspection, analysis.
- **SIL 2**: more rigorous testing, some formal methods recommended.
- **SIL 3**: extensive testing, formal methods recommended, diverse design.
- **SIL 4**: formal methods required, diverse redundant design, comprehensive verification.

### Diagnostic coverage and proof testing

**Diagnostic coverage (DC)**: fraction of dangerous failures detected by automatic diagnostics.

**Proof test interval**: how often the safety function is tested to detect undetected failures.

For a component with dangerous undetected failure rate $\lambda_{DU}$ and proof test interval $T$:

$$PFD_{avg} \approx \frac{\lambda_{DU} \cdot T}{2}$$

This approximation assumes failures occur uniformly between proof tests.

## Safety analysis tools

### Fault tree analysis tools

- **Isograph FaultTree+**: commercial FTA software.
- **CAFTA**: NASA's fault tree analysis tool.
- **Galileo**: FTA software with Markov analysis.

### FMEA tools

- **AIAG-VDA FMEA**: automotive FMEA standard.
- **ReliaSoft Xfmea**: commercial FMEA software.
- **APIS IQ-ET**: FMEA software for process industries.

### STPA tools

- **STAMP/STPA**: Leveson's methodology.
- **ASuRA**: MIT's STPA analysis tool.
- **SafetyHAT**: STPA analysis tool.

## Worked example: SIL determination for emergency shutdown system

**Scenario**: Chemical reactor with runaway reaction risk.

**Hazard**: Reactor overpressure leading to vessel rupture.

**Risk assessment**:
- Severity: Catastrophic (multiple fatalities) → S4.
- Frequency: Possible (once per 10 years without safeguards) → F3.
- Risk: High (S4 × F3).

**Required risk reduction**: 10,000× (from tolerable frequency to acceptable).

**SIL determination**: 10,000× RRF → SIL 3.

**Safety function**: Emergency shutdown system (ESS) that closes feed valves and opens relief valves on high pressure.

**Verification**: SIL 3 requires PFD < 10^-3, diagnostic coverage > 99%, proof test interval < 1 year.

**Architecture**: 2oo3 (two-out-of-three) voting architecture for high diagnostic coverage.

## Safety analysis in practice

### When to use which technique

| Technique | Best for | Limitations |
|---|---|---|
| HAZOP | Process plants, chemical systems | Team-intensive, less effective for software |
| FMEA | Component-level analysis, automotive | Doesn't capture interactions well |
| FTA | Top-down failure analysis, nuclear | Requires expert construction, hard for complex systems |
| STPA | Software-intensive systems, complex control | Newer, less established, requires training |
| What-if | Quick brainstorming | Less systematic than HAZOP |
| Checklist | Routine operations | May miss novel hazards |

### Combining techniques

Real safety analysis uses multiple techniques:

1. **HAZOP or What-if** for initial hazard identification.
2. **FMEA** for component-level failure modes.
3. **FTA** for critical hazards requiring quantitative analysis.
4. **STPA** for control structure and software hazards.

Each technique reveals different aspects; together they provide comprehensive coverage.

## Safety requirements specification

### Safety requirement characteristics

Good safety requirements are:

- **Unambiguous**: clear, testable, no room for interpretation.
- **Complete**: cover all safety functions and constraints.
- **Consistent**: no contradictions with other requirements.
- **Verifiable**: can be tested or analyzed.
- **Traceable**: linked to hazards and verification methods.

### Safety requirement examples

**Poor**: "The system shall be safe."
**Better**: "The system shall shut down within 500ms if temperature exceeds 150°C."
**Best**: "The system shall shut down within 500ms if temperature exceeds 150°C, verified by test T-042 under worst-case conditions."

### Safety integrity allocation

Safety integrity is allocated from system level to subsystems:

- **System safety requirements** → allocated to subsystems.
- **Subsystem safety requirements** → allocated to components.
- **Component safety requirements** → allocated to hardware/software elements.

Each allocation must maintain or improve safety integrity. Allocation errors can introduce new hazards.

## Safety verification and validation

### Verification vs. validation

- **Verification**: "Did we build the system right?" (conformance to requirements).
- **Validation**: "Did we build the right system?" (fitness for intended use).

Safety requires both: verify safety requirements are implemented correctly AND validate that the system achieves its safety goals in the intended environment.

### Safety verification techniques

- **Testing**: execute safety functions under test conditions.
- **Analysis**: calculations, simulations, fault tree analysis.
- **Inspection**: review designs, code, procedures.
- **Demonstration**: show safety functions work in realistic scenarios.
- **Formal methods**: mathematical proof of correctness.

### Safety validation

- **Field testing**: real-world trials under operational conditions.
- **User trials**: end users operate system in realistic scenarios.
- **Hazard analysis review**: verify all hazards identified and mitigated.
- **Safety case review**: independent assessment of safety argument.

## Safety monitoring and maintenance

### Safety monitoring

Continuous monitoring of safety functions:

- **Self-test**: automatic diagnostic tests.
- **Proof test**: periodic verification of safety function.
- **Condition monitoring**: sensors detect degradation.
- **Performance monitoring**: verify safety function responds correctly.

### Maintenance for safety

- **Preventive maintenance**: scheduled inspections and replacements.
- **Corrective maintenance**: repair after failure.
- **Proof testing**: verify safety function still works.
- **Calibration**: ensure sensors and instruments are accurate.

Maintenance errors can introduce hazards: improper repair, wrong spare parts, inadequate testing after maintenance.
