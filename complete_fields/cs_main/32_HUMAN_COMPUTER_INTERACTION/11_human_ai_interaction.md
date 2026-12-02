---
id: hci-11
title: "Human-AI Interaction: Trust, Transparency, and Collaboration"
domain: human_computer_interaction
subdomain: human_ai_interaction
abstract: "Human-AI interaction studies how people use, trust, and collaborate with AI systems — chatbots, assistants, recommender systems, autonomous agents. This treatise covers trust calibration, transparency and explainability, mental models of AI, automation bias, appropriate reliance, AI literacy, ethical concerns, and design principles for effective human-AI collaboration."
keywords: [human-AI interaction, AI trust, transparency, explainability, automation bias, mental models, AI assistants, appropriate reliance, XAI]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Amershi et al. 2019 Guidelines for Human-AI Interaction, Lee & See 2004 trust in automation, Parasuraman automation levels, SHAP/LIME explainability literature]
evidence_class: widely_accepted_practice
related: [hci-02, hci-09, hci-12]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/32_HUMAN_COMPUTER_INTERACTION/11_human_ai_interaction.md
document_type: document
last_reviewed: 2026-11-25
---

# Human-AI Interaction: Trust, Transparency, and Collaboration

## 1. The Rise of Human-AI Interaction

AI systems increasingly mediate human decisions — recommender systems, chatbots, medical diagnosis, autonomous vehicles, content moderation. Unlike traditional software, AI systems are probabilistic, opaque, and sometimes wrong. Human-AI interaction (HAII) studies how people understand, trust, and collaborate with AI — designing systems that augment rather than replace human judgment.

## 2. Trust in AI

### 2.1 Trust formation

Trust develops through: reliability (consistent performance), transparency (understandable behavior), competence (demonstrated capability), benevolence (aligned with user goals).

### 2.2 Trust calibration

Appropriate trust — neither over-trust nor under-trust:

- **Over-trust (automation bias)**: humans over-rely on AI, miss errors — complacency, reduced vigilance.
- **Under-trust (algorithm aversion)**: humans reject AI even when better than humans — distrust after seeing errors.
- **Design goal**: calibrate trust to match actual AI capability — communicate limitations clearly.

### 2.3 Trust dynamics

- **Initial trust**: formed by reputation, prior experience, interface cues.
- **Trust repair**: after failures — apologies, explanations, demonstrated improvement.
- **Trust erosion**: accumulated errors — gradual decline.
- **Context dependence**: trust varies by task, stakes, user expertise.

## 3. Transparency and Explainability

### 3.1 What to explain

- **What AI did**: output + confidence — 'I classified this as spam (87% confidence)'.
- **Why AI did it**: reasoning — feature importance, similar examples, rules.
- **What AI doesn't know**: uncertainty, limitations — 'I don't have enough information'.
- **How to correct**: user feedback mechanisms — 'this is wrong', retrain.

### 3.2 Explanation methods

- **Feature importance**: which inputs mattered — SHAP, LIME.
- **Counterfactuals**: 'what would change the decision?' — 'if income were higher'.
- **Example-based**: similar cases — 'patients like this were diagnosed X'.
- **Rule-based**: decision rules — 'approved because credit score > 700'.
- **Attention visualization**: what AI focused on — imperfect, may mislead.

### 3.3 Explanation challenges

- **Fidelity vs. interpretability**: accurate explanations may be complex; simple explanations may be wrong.
- **User understanding**: explanations must match user's mental model — not too technical.
- **Cognitive load**: explanations add complexity — balance detail vs. simplicity.
- **Timing**: when to explain — proactive vs. on-demand.

## 4. Mental Models of AI

Users form mental models of how AI works:

### 4.1 Common misconceptions

- **AI as oracle**: AI always right — leads to over-trust.
- **AI as human**: anthropomorphize AI — attribute intentions, emotions.
- **AI as magic**: no understanding of mechanism — can't predict failures.
- **AI as tool**: passive instrument — underestimate autonomy.

### 4.2 Building accurate mental models

- **Onboarding**: explain capabilities, limitations, how it works.
- **Progressive disclosure**: reveal complexity as needed.
- **Transparency**: show reasoning, uncertainty, confidence.
- **Consistency**: predictable behavior builds accurate models.
- **Calibration**: communicate confidence levels — users learn when to trust.

## 5. Automation Levels and Roles

Parasuraman's levels of automation:

1. **Information acquisition**: AI gathers data — sensors, search.
2. **Information analysis**: AI processes/analyzes — diagnosis, prediction.
3. **Decision selection**: AI recommends options — ranking, suggestions.
4. **Action implementation**: AI executes — autonomous actions.

Different levels suit different contexts — high stakes need human oversight; routine tasks can be automated.

### Human-AI teaming

- **Complementary strengths**: AI for computation, humans for judgment, context, ethics.
- **Role allocation**: who does what? — dynamic based on task, confidence, expertise.
- **Hand-off**: smooth transition between AI and human control.
- **Shared mental models**: both understand each other's capabilities/limitations.

## 6. AI Literacy

Users need skills to interact effectively with AI:

- **Understanding capabilities**: what AI can/can't do — realistic expectations.
- **Prompt engineering**: how to communicate with AI — effective queries.
- **Critical evaluation**: assess AI outputs — spot errors, biases.
- **Appropriate reliance**: when to trust, when to verify — calibrated trust.
- **Privacy awareness**: understand data usage — informed consent.

AI literacy is a new digital skill — education needed.

## 7. Ethical Concerns

### 7.1 Bias and fairness

- **Algorithmic bias**: AI systems inherit biases from training data — discriminatory outcomes.
- **Fairness metrics**: demographic parity, equalized odds — measure and mitigate.
- **Design**: diverse training data, bias auditing, fairness constraints.

### 7.2 Privacy

- **Data collection**: AI systems collect vast data — privacy risks.
- **Surveillance**: AI-enabled surveillance — facial recognition, tracking.
- **Design**: data minimization, consent, transparency, local processing.

### 7.3 Accountability

- **Who is responsible**: AI errors, biased outcomes — liability questions.
- **Explainability**: can we explain AI decisions? — for accountability.
- **Human oversight**: maintain human control — meaningful oversight, not rubber-stamping.

### 7.4 Manipulation and deception

- **Persuasive AI**: AI designed to influence — dark patterns, manipulation.
- **Deceptive AI**: AI pretending to be human — transparency requirements.
- **Design**: honest AI, user autonomy, informed consent.

## 8. Design Principles for Human-AI Interaction

Amershi et al. (2019) guidelines:

- **G1**: Make clear what system can do — capabilities and limitations.
- **G2**: Make clear how well system can do it — performance expectations.
- **G3**: Time services based on context — when to interrupt, when to wait.
- **G4**: Show contextually relevant information — don't overwhelm.
- **G5**: Match relevant social norms — appropriate tone, etiquette.
- **G6**: Mitigate social biases — avoid stereotypes, discrimination.
- **G7**: Support efficient invocation — easy to use, invoke, dismiss.
- **G8**: Support efficient dismissal — easy to correct, undo, opt out.
- **G9**: Support efficient correction — make it easy to fix errors.
- **G10**: Scope services when in doubt — conservative when uncertain.
- **G11**: Make clear why system did what it did — explain reasoning.
- **G12**: Remember recent interactions — maintain context.
- **G13**: Learn from user behavior — adapt, but respect privacy.
- **G14**: Update and adapt cautiously — don't surprise users.
- **G15**: Encourage granular feedback — specific feedback improves AI.
- **G16**: Convey the consequences of user actions — what happens next.
- **G17**: Provide global controls — user control over AI behavior.
- **G18**: Notify users about changes — transparency about updates.

## 9. Applications

- **AI assistants**: Siri, Alexa, ChatGPT — conversational AI.
- **Recommender systems**: Netflix, Amazon — personalized suggestions.
- **Medical AI**: diagnostic assistance — radiology, pathology.
- **Autonomous vehicles**: human oversight of driving automation.
- **Customer service**: chatbots, virtual agents.
- **Content moderation**: AI-assisted moderation — human review.

## 10. Open Problems

- **Trust measurement**: how to measure appropriate trust? — behavioral, physiological.
- **Explainability at scale**: explanations for complex models — computational cost.
- **Human-AI teaming**: optimal role allocation — dynamic, context-dependent.
- **Long-term interaction**: how trust evolves over time — longitudinal studies.
- **Cultural differences**: trust in AI varies by culture — localization.
- **Regulation**: AI transparency requirements — evolving legal frameworks.

## 11. Summary

Human-AI interaction studies how people trust and collaborate with AI: trust calibration (avoid automation bias and algorithm aversion); transparency and explainability (show reasoning, uncertainty, limitations); mental models of AI (accurate understanding of capabilities); automation levels (information acquisition → action implementation); AI literacy (skills for effective interaction); ethical concerns (bias, privacy, accountability, manipulation). Design principles (Amershi guidelines) provide actionable guidance. As AI becomes more capable and autonomous, designing effective human-AI collaboration — augmenting rather than replacing human judgment — is critical for beneficial AI deployment.

## 12. Trust: A Formal Treatment

### 12.1 Trust as a decision under uncertainty

Trust in automation is typically modeled as a function of three antecedents (Lee & See; Hoff & Bashir's three-layer model):

- **Dispositional trust**: the user's general tendency to trust — shaped by culture, personality, prior technology experience.
- **Situational trust**: trust for this context — perceived risk, task criticality, time pressure.
- **Learned trust**: trust built from direct experience with the system's performance history.

A compact formulation from trust-in-automation research is that reliance depends on the operator's estimate of system capability **relative to their own capability** and the **cost of failure**. When stakes are low, even modest AI capability justifies reliance; when failure is costly or irreversible, the required confidence bar rises — and a well-calibrated system must therefore communicate *why* it is confident, not merely *that* it is confident.

### 12.2 Appropriate reliance metrics

Calibration can be measured behaviorally:

- **Complacency rate**: fraction of automation errors the human fails to detect (under-monitoring).
- **Disuse/abandonment rate**: fraction of cases where the human rejects correct automation output (over-monitoring or distrust).
- **Appropriate reliance**: the residual — accepting correct outputs and rejecting incorrect ones at rates matching system reliability.

A useful classroom exercise: if an AI diagnostic is 90% accurate, calculate the expected harm of full reliance vs. full override vs. selective verification. With a 10% error rate and symmetric costs, blind reliance yields ~10% errors; blind override yields ~10% (humans are also imperfect); optimal selective checking concentrates human review on low-confidence cases, potentially cutting total error substantially below either extreme — which is the mathematical argument for confidence-thresholded escalation.

### 12.3 Automation bias and complacency

Two distinct failure modes:

- **Automation bias** (decision automation): uncritical acceptance of automated cues — especially under time pressure or high workload. Documented in aviation (mode confusion), radiology, and military systems.
- **Complacency** (monitoring automation): reduced vigilance when automation is reliable for long stretches; performance on manual tasks degrades even when the automation then fails. Parasuraman & Manzey's meta-analytic work found automation can produce *larger* performance decrements than no automation at all in some monitoring tasks.
- **Ironies of automation** (Bainbridge, 1983): automating the easy parts leaves humans with the hardest residual cases while degrading their practiced skill to intervene — a core argument for keeping humans in the loop *with meaningful practice*, not as passive supervisors.

## 13. Explainability: Methods Compared

| Method | What it shows | Fidelity | Scalability | Typical user |
|--------|---------------|----------|-------------|--------------|
| Feature importance (SHAP/LIME) | Which inputs drove the output | Approximate (LIME is local) | Good | Developer, analyst |
| Counterfactual | Minimal change that flips the decision | High | Moderate | End user, recourse |
| Example-based (k-NN) | Similar past cases | High | Poor at scale | Clinician, customer |
| Rule extraction | Human-readable decision rules | Low–moderate | Poor for deep nets | Regulator, auditor |
| Attention maps | What the model "looked at" | Low (advisory only) | Good | ML practitioner |
| Natural-language summary | Prose rationale | Variable | Good | General public |

Key insight from XAI evaluation research: explanations that improve *user understanding* are not always the most *faithful* ones. A plausible-but-wrong explanation can increase misplaced trust. Rigorous evaluation of explanations requires measuring both comprehension and appropriate reliance, not explanation satisfaction alone.

**Counterfactual explanation example**: a loan denied by a model. "Your application was denied primarily because your debt-to-income ratio was 0.48; reducing it below 0.40 would likely result in approval" — actionable, minimal, and testable. This is the explanation style with the strongest link to *recourse*, which fairness literature treats as a requirement, not a nicety.

## 14. Mental Models and Mental Model Repair

Users do not need a technically correct model of the AI; they need a *functionally adequate* one — a model that lets them predict behavior in the situations they will actually face. Norman's distinction between the system image and the user's model applies directly:

- **Onboarding reveals the system image**: capability statements, demo interactions, and explicit limits shape the initial model.
- **Behavior maintains or corrupts it**: a system that says "I'm not sure" honestly teaches calibrated trust; a system that confidently hallucinates teaches over-trust.
- **Repair events**: a surprising failure is a model-repair opportunity — systems that explain failures ("I don't have data for flights after 2024") rebuild trust faster than silent recovery.

Anthropomorphism deserves special care: giving AI a name, avatar, and first-person voice invites users to attribute intentions, feelings, and moral accountability. Studies find mixed effects — anthropomorphic cues can increase engagement but also inflate trust beyond warranted and provoke stronger negative reactions when the system fails (the "machine more human, machine more culpable" effect).

## 15. Human-AI Teaming: Role Allocation

Parasuraman's four-stage model (information acquisition → analysis → decision → action) maps to increasing autonomy, but effective teaming is dynamic. Consider a radiology workflow:

- **Triage (AI-led)**: model flags high-priority scans — a decision-support role where human verifies.
- **Primary read (human-led, AI-assisted)**: radiologist reads with AI highlighting suspicious regions — here the AI's role is *attention direction*, not verdict.
- **Quality assurance (AI-led audit)**: model double-checks human reads for missed findings — reversing the direction of oversight.

Three design patterns recur in the literature:

- **AI as advisor**: human retains decision authority; AI supplies recommendations and confidence.
- **AI as executor with veto**: AI acts; human can interrupt or reverse (e.g., autonomous vehicle emergency braking with driver override).
- **AI as teammate**: negotiated task allocation — suited to repeated collaboration where both parties learn each other's strengths (joint cognition literature).

**Handoff quality** is the operational crux: a handoff that arrives without context, confidence, or rationale forces the human to reconstruct the situation — negating the time saved by automation. Good handoffs package: what was done, confidence, alternatives considered, and what is being asked of the human.

## 16. AI Literacy as a Curriculum

Operationalize AI literacy into five teachable competencies:

1. **Capability calibration**: given a task, predict whether AI is likely to help — builds on knowing training-data coverage and failure modes.
2. **Query formulation**: decompose goals into prompts that supply context, constraints, and output format.
3. **Output verification**: spot-check facts, check logic, test edge cases — treat AI output as a draft requiring review, not an answer.
4. **Bias recognition**: notice when outputs systematically favor or disfavor groups; know which fairness metrics exist and their limits.
5. **Privacy hygiene**: know what data leaves the device, what is retained, and how to minimize exposure.

## 17. Worked Example: A Medical Triage Assistant

A hospital deploys an AI that prioritizes ER patients from triage notes. Apply the design framework:

- **Transparency**: the tool shows its ranked list with confidence bands, but nurses cannot see *why* a patient ranked high — add top contributing features ("elevated heart rate, chest pain keywords").
- **Trust calibration**: the model is 85% accurate at flagging critical cases; brief staff that it misses ~15% — pair every AI-flagged review with a checklist item for unflagged high-risk presentations (guard against complacency).
- **Override**: nurses can re-prioritize any patient with one tap; overrides are logged for model improvement (closing the feedback loop — guideline G15).
- **Ethics**: monitor for demographic disparities in triage outcomes quarterly; publish the monitoring cadence internally.
- **Failure mode**: if the model is down, revert to manual triage protocol — graceful degradation is a designed behavior, not an accident.

## 18. Open Research Directions

- **Trust measurement at scale**: most trust studies are lab-based with small samples; field telemetry (override rates, verification rates) offers scalable proxies but confounds trust with other factors.
- **Longitudinal trust**: does trust in AI stabilize, drift, or cyclically recover after failures? Multi-month deployment studies are rare.
- **Collective trust**: how do teams' trust in AI propagate — do early adopters' reliance patterns get copied by skeptics?
- **Regulatory transparency**: EU AI Act risk tiers increasingly mandate disclosure; the HCI community must operationalize "meaningful information" for lay users.
- **AI agents**: tool-using agents introduce new failure surfaces (compounding errors across tool calls) that single-shot XAI does not address.

## 19. Exercises

1. Pick an AI product you use. Identify which Parasuraman stage it automates and what human role remains. Is the handoff explicit or implicit?
2. For a credit-scoring model, write a counterfactual explanation and a feature-importance explanation for the same denied applicant. Which better supports an appeal? Why?
3. Design a study measuring automation bias in a medical alert system: independent/dependent variables, controls, and how you would distinguish bias from legitimate trust.
4. List three ways an AI assistant could anthropomorphize unintentionally (voice, pronouns, "I think"). Rewrite three system prompts to reduce it.
5. A team lead says "the AI is 95% accurate so we can skip human review." Identify the three flaws in this reasoning and propose a calibrated workflow.

## 20. Further Reading

- Amershi et al., "Guidelines for Human-AI Interaction" (CHI 2019).
- Lee & See, "Trust in Automation: Designing for Appropriate Reliance" (Human Factors, 2004).
- Parasuraman & Manzey, "Complacency and Bias in Human Use of Automation" (Human Factors, 2010).
- Bainbridge, "Ironies of Automation" (1983).
- Hoff & Bashir, "Trust in Automation: Integrating Empirical Evidence" (Human Factors, 2015).
- Lipton, "The Mythos of Model Interpretability" (2018) — critical counterpoint on explanation fidelity.

## 21. Measuring Trust: Instruments and Behavioral Proxies

### 21.1 Self-report instruments

- **Trust in Automation scales**: multi-item questionnaires (e.g., Jian, Bisantz & Drury's 19-item scale) measuring perceived reliability, understandability, and faith in the system.
- **Single-item trust**: "How much do you trust this system?" on a 0–100 or Likert scale — surprisingly robust for quick pulses.
- **Trust subdimensions**: separate items for *competence* trust ("it performs well") and *integrity* trust ("it acts in my interest") — they respond to different interventions.

### 21.2 Behavioral proxies

- **Override rate**: how often users reject or modify AI output — low override may indicate trust or complacency; interpret jointly with error rates.
- **Verification behavior**: do users check AI answers (open sources, re-read, test)? Healthy calibrated users verify selectively on high-stakes items.
- **Compliance latency**: time between AI suggestion and user action — instant compliance on consequential items is a complacency warning.
- **Disuse**: ignoring or abandoning a correctly functioning system signals under-trust.

### 21.3 Physiological and implicit measures

Pupillometry, galvanic skin response, and EEG correlates of trust are studied but not yet deployment-ready. The pragmatic path: combine lightweight self-report with behavioral telemetry, and validate that telemetry changes track known trust manipulations (e.g., induced failures).

## 22. Case Studies in Trust Calibration

### 22.1 Aviation autopilot

The canonical long-running human-automation trust study: pilots develop calibrated trust through extensive training, explicit mode awareness displays, and recurrent manual-flying requirements that preserve skill. The 2009 Air France 447 accident illustrates the failure mode — automation disengaged, pilots lacked practiced manual skill and misdiagnosed the stall. Lesson: trust calibration requires *practice at the boundary*, not just knowledge of limits.

### 22.2 Recommender systems

Netflix-style recommenders operate at massive scale with implicit trust — users rarely verify suggestions because the cost of a bad recommendation is seconds. Trust here is *statistical*: users tolerate errors because the hit rate is high. The design implication is counterintuitive — improving single-item accuracy matters less than protecting the aggregate hit rate and explaining misses ("because you watched X").

### 22.3 Clinical decision support

Physicians show algorithm aversion: studies find clinicians override correct AI recommendations at high rates, especially after seeing the AI err once. Successful deployments (e.g., sepsis-alert tools) pair the model with transparent feature displays and allow easy dismissal — treating the alert as a *prompt to look*, not a verdict.
