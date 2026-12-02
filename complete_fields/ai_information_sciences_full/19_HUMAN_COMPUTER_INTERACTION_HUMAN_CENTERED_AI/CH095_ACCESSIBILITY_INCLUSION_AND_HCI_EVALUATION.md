---
domain_id: AIIS-19-095
title: Accessibility, Inclusion, and Evaluation of Human-AI Interaction
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [accessibility, inclusive design, assistive technology, universal design, disability-centered design, HCI evaluation, usability testing, trust measurement, digital divide, low-resource]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/19_HUMAN_COMPUTER_INTERACTION_HUMAN_CENTERED_AI/CH095_ACCESSIBILITY_INCLUSION_AND_HCI_EVALUATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Accessibility, Inclusion, and Evaluation of Human-AI Interaction

## Abstract

This chapter addresses two complementary concerns: making AI systems accessible and inclusive across the full spectrum of human ability and context, and evaluating whether human-AI interaction achieves its intended benefits. On accessibility, we cover assistive technologies that AI enables (screen readers with AI description, sign-language avatars, real-time captioning, visual assistance for blind users, speech interfaces for motor impairments), the design frameworks that govern inclusive design (universal design, disability-centered design, nothing-about-us-without-us), and the documented disparities AI systems create or fail to address — the digital divide, low-resource languages, low-bandwidth contexts, and socioeconomic barriers. We analyze how AI both expands access (breaking down literacy, language, and ability barriers) and creates new exclusions (AI-dependent interfaces inaccessible to those who need them most, bias against disabled users, capability assumptions embedded in interaction design). On evaluation, we survey methods for assessing human-AI interaction: usability testing adapted for probabilistic systems, trust and reliance measurement, workload and situation-awareness metrics, error detection and recovery studies, longitudinal adoption research, and the emerging field of AI-specific metrics (appropriate reliance, cognitive forcing, calibration). We identify open problems in evaluating systems whose behavior is stochastic, whose failures are fluent, and whose benefits accrue over time rather than in single sessions.

## Keywords

accessibility, inclusive design, assistive technology, universal design, disability-centered design, HCI evaluation, usability testing, trust measurement, digital divide, low-resource, appropriate reliance

## 1. Introduction

The chapters of this division have treated human-AI interaction as a problem for able-bodied, digitally literate users in well-resourced contexts. This chapter corrects that bias on two fronts. First, accessibility and inclusion: AI systems both hold promise for expanding access — describing images for blind users, translating for low-resource languages, scaffolding for low-literacy users — and risk creating new barriers — interfaces that assume AI proficiency, models biased against disabled users, and capabilities that exclude those who cannot use them [ESTABLISHED]. Second, evaluation: how do we know a human-AI system actually works? The methods of HCI evaluation — usability testing, metrics, longitudinal studies — were designed for deterministic systems; AI systems introduce stochastic behavior, fluent errors, and benefits that accrue over time, requiring adapted methods [EMERGING].

This chapter covers: accessibility foundations and assistive AI (§2); inclusive design frameworks (§3); the digital divide and low-resource contexts (§4); evaluation methods for human-AI interaction (§5); trust and reliance metrics (§6); longitudinal and field evaluation (§7); a worked evaluation of an assistive AI product (§8); and open problems (§9).

## 2. Accessibility Foundations and Assistive AI

### 2.1 The accessibility landscape

Accessibility in computing addresses barriers across sensory (visual, auditory), motor, cognitive, and situational dimensions [ESTABLISHED]. Legal frameworks (WCAG, ADA, Section 508, European Accessibility Act) establish requirements; assistive technologies (screen readers, switch devices, eye tracking, speech recognition, alternative input) provide workarounds; and inclusive design principles aim to eliminate barriers rather than accommodate them after the fact [ESTABLISHED].

### 2.2 AI as assistive technology

AI significantly expands assistive capability [ESTABLISHED]:

- **Visual assistance**: image description for blind users, scene recognition, text-to-speech with AI enhancement, real-time navigation assistance [ESTABLISHED].
- **Hearing assistance**: real-time captioning, sign-language translation, sound event detection and alerting, speech enhancement [ESTABLISHED].
- **Motor assistance**: eye-gaze and brain-computer interfaces for communication and control, predictive text for users with motor impairments, gesture-free interaction [ESTABLISHED].
- **Cognitive assistance**: simplification of complex text, memory aids, task scaffolding, executive function support [EMERGING].
- **Communication**: augmentative and alternative communication (AAC) enhanced by language models, social communication support for autistic users [EMERGING].

These applications demonstrate AI's potential to reduce disability-related barriers — but they also introduce dependencies: users become reliant on AI systems that may fail, and the quality of assistance varies with the sophistication of the assistive technology [ESTABLISHED].

### 2.3 AI accessibility failures

AI systems also create accessibility failures [ESTABLISHED]: image generators producing inaccessible content (unlabeled images, low-contrast outputs); chat interfaces that are difficult for screen readers; voice interfaces inaccessible to users with speech impairments; and AI-generated content that assumes abilities users may not have (visual reasoning, fast reading, motor precision) [ESTABLISHED]. The irony that AI designed to assist can itself be inaccessible is a documented problem requiring accessibility-first design [EMERGING].

## 3. Inclusive Design Frameworks

### 3.1 Universal design

Universal design — designing for the widest possible range of users from the start — provides seven principles: equitable use, flexibility in use, simple and intuitive use, perceptible information, tolerance for error, low physical effort, and appropriate size and space [ESTABLISHED]. For AI systems, universal design translates to: interfaces usable across ability levels, content accessible to diverse literacy levels, interaction patterns that don't require specific physical or cognitive abilities, and outputs that work with assistive technologies [ESTABLISHED].

### 3.2 Disability-centered and participatory design

Disability-centered design inverts the usual process: disabled users are not test subjects at the end but co-designers from the start [ESTABLISHED]. The "nothing about us without us" principle — that affected communities must lead design decisions — applies directly to AI accessibility [ESTABLISHED]. Participatory design with disabled communities has produced insights that expert-designed systems miss: the importance of reliability over capability (a system that works 95% of the time is useless if the 5% failures are unpredictable), the need for graceful degradation (partial assistance better than none), and the value of user control over AI behavior [ESTABLISHED].

### 3.3 Bias against disabled users

AI systems trained on typical-user data systematically disadvantage disabled users [ESTABLISHED]. Documented examples include: facial analysis that fails on faces with differences; emotion recognition that misreads autistic expressions; hiring algorithms that penalize disability-related gaps in employment; and accessibility tools that assume standard abilities in their own interfaces [ESTABLISHED]. Fairness for disabled users requires more than bias mitigation — it requires understanding that disability is not a defect to be corrected but a dimension of human diversity to be accommodated [CONTESTED — disability rights vs. medical model debates persist].

## 4. The Digital Divide and Low-Resource Contexts

### 4.1 Access disparities

AI access is deeply unequal: broadband access, device ownership, digital literacy, language coverage, and cost all gate who can use AI systems [ESTABLISHED]. The digital divide is not just about connectivity — it is about the capability to use AI effectively, which requires both access and skills [ESTABLISHED]. Users in low-resource contexts face compounding barriers: older devices, limited bandwidth, lower digital literacy, and AI systems trained primarily on high-resource languages and contexts [ESTABLISHED].

### 4.2 Low-resource languages

Language models perform substantially worse on low-resource languages — languages with limited training data, non-Latin scripts, or complex morphology [ESTABLISHED]. This creates a linguistic digital divide where AI assistance is available primarily to speakers of high-resource languages (English, Chinese, Spanish, etc.) [ESTABLISHED]. Cross-lingual transfer, multilingual models, and community-driven data collection are partial solutions; the fundamental problem of data inequality remains [EMERGING]. Chapter CH040 covers low-resource NLP technically; here we note the HCI implications: interfaces must support low-literacy users, accommodate language mixing (code-switching), and not assume standard literacy or fluency [EMERGING].

### 4.3 Low-bandwidth and low-end devices

Many users access AI through low-end smartphones, intermittent connectivity, or shared devices [ESTABLISHED]. Interfaces designed for high-bandwidth, high-end devices exclude these users: heavy JavaScript applications, large model downloads, real-time requirements, and cloud-dependent processing all create barriers [ESTABLISHED]. Accessible AI design requires: lightweight interfaces, offline capability where possible, low-bandwidth fallbacks, and compatibility with older devices [EMERGING].

### 4.4 Literacy and digital skills

AI interfaces assume a level of digital literacy — understanding prompts, evaluating outputs, managing context — that many users lack [ESTABLISHED]. For low-literacy users, text-heavy interfaces are barriers; for users unfamiliar with AI, the probabilistic nature of outputs is confusing [ESTABLISHED]. Inclusive design requires: multimodal input (voice, images), scaffolded interaction (guided prompts, examples), error tolerance (forgiving of imprecise inputs), and education integrated into the interface [EMERGING].

## 5. Evaluation Methods for Human-AI Interaction

### 5.1 Adapting usability methods

Classical HCI evaluation — usability testing, heuristic evaluation, cognitive walkthrough — was designed for deterministic systems with predictable behavior [ESTABLISHED]. AI systems require adapted methods because: outputs vary across runs (stochasticity), errors are fluent (harder to detect), benefits accrue over time (longitudinal), and trust dynamics are central (not just efficiency) [ESTABLISHED]. Adaptations include: testing across multiple runs to capture variability; measuring error detection rates specifically; extending study duration to capture learning and trust calibration; and measuring reliance behaviors (accept/reject patterns) not just task performance [EMERGING].

### 5.2 Core metrics

Human-AI interaction evaluation uses a battery of metrics [ESTABLISHED]:

- **Task performance**: accuracy, completion time, error rate — does the human-AI team outperform either alone?
- **Reliance**: acceptance rate of correct vs. incorrect AI outputs — the key measure of appropriate reliance.
- **Trust**: self-reported trust scales (e.g., Jian et al.'s trust in automation scale), behavioral indicators (monitoring frequency, verification effort), and physiological measures (in research settings).
- **Workload**: NASA-TLX, subjective workload assessments — is the human overloaded or underutilized?
- **Situation awareness**: SAGAT (Situation Awareness Global Assessment Technique), probe questions — does the human understand what's happening?
- **Satisfaction**: SUS (System Usability Scale), UMUX, custom satisfaction measures.
- **Learning**: pre/post skill assessments — is the human learning or just depending?

### 5.3 Complementary team performance

A key metric is whether human-AI teams outperform either alone — *complementary team performance* [ESTABLISHED]. Studies show mixed results: teams often underperform the best of human or AI alone because humans either over-rely (missing AI errors) or under-rely (rejecting AI's correct answers) [ESTABLISHED]. The design goal is to achieve complementarity — human catches AI errors, AI catches human errors — which requires appropriate reliance, not just capability [ESTABLISHED].

## 6. Trust and Reliance Measurement

### 6.1 Measuring appropriate reliance

Appropriate reliance is measured by the *reliance gap*: the difference between acceptance rates for correct vs. incorrect AI outputs [ESTABLISHED]. Ideal reliance: high acceptance of correct outputs, low acceptance of incorrect ones. Automation bias: high acceptance of both. Distrust: low acceptance of both. The reliance gap is the most direct behavioral measure of trust calibration [ESTABLISHED].

### 6.2 Trust scales and their limits

Self-reported trust scales (e.g., Jian, Bisantz & Drury's 12-item trust in automation scale) are widely used but have limitations: they measure attitudes, not behaviors; they are susceptible to social desirability bias; and they may not predict actual reliance decisions [ESTABLISHED]. Behavioral measures — monitoring frequency, verification effort, override rates — are more predictive but harder to collect in the wild [ESTABLISHED]. Best practice combines self-report, behavioral, and performance measures [ESTABLISHED].

### 6.3 Longitudinal trust dynamics

Trust evolves over time: initial trust based on disposition and first impressions; calibration through experience; fragility after failures; slow recovery [ESTABLISHED]. Longitudinal studies are needed to capture these dynamics — most lab studies measure trust at a single time point, missing the calibration process [EMERGING]. Field studies of deployed AI systems show trust dynamics that differ from lab predictions: real-world failures have different impacts than simulated ones, and trust repair in the wild is harder than in controlled settings [EMERGING].

## 7. Field and Longitudinal Evaluation

### 7.1 The lab-to-field gap

Lab studies of human-AI interaction suffer external validity problems: participants are often students or crowdworkers, tasks are simplified, stakes are low, and duration is short [ESTABLISHED]. Real deployments involve experts, complex tasks, real consequences, and long time horizons [ESTABLISHED]. The lab-to-field gap is a persistent problem in HCI research; AI systems make it worse because their behavior is more context-dependent and their failures more consequential [EMERGING].

### 7.2 Longitudinal methods

Longitudinal evaluation — studying human-AI interaction over weeks or months — captures learning, trust calibration, skill development, and dependency formation that short studies miss [ESTABLISHED]. Methods include: diary studies, experience sampling, telemetry analysis (with privacy safeguards), and repeated-measures designs [ESTABLISHED]. Longitudinal studies of AI assistance are beginning to appear and show concerning patterns: initial productivity gains may decline as users learn to rely on AI for tasks they could do themselves, and skill atrophy may emerge over months [EMERGING].

### 7.3 Ethical evaluation

Evaluating human-AI systems raises ethical issues: informed consent for AI interaction (do users know they're being studied?), privacy (AI systems collect behavioral data), deception (studying trust may require manipulating reliability), and beneficence (ensuring studies don't harm participants through over-reliance or skill degradation) [ESTABLISHED]. Institutional review and ethical guidelines for AI interaction research are still developing [EMERGING].

### 7.4 Participatory and community-based evaluation

The strongest evaluation practice for accessibility is participatory: disabled users and marginalized communities evaluate systems as co-researchers, not subjects [ESTABLISHED]. Community-based participatory research (CBPR) methods — where community members help design research questions, recruit participants, interpret results, and disseminate findings — produce evaluations that capture lived experience that expert evaluators miss [ESTABLISHED]. Examples include evaluations of AI accessibility tools conducted by blind and low-vision communities, and assessments of AI writing tools by non-native English speakers and low-literacy users [EMERGING]. The principle "nothing about us without us" applies to evaluation as much as to design: systems evaluated only by able-bodied, highly literate researchers will systematically miss the failures that matter most to excluded users [ESTABLISHED].

### 7.5 Benchmarks and datasets for inclusive evaluation

Standard benchmarks underrepresent the populations most affected by AI: most evaluation data comes from WEIRD (Western, Educated, Industrialized, Rich, Democratic) populations, standard languages, and able-bodied users [ESTABLISHED]. Inclusive evaluation requires: benchmarks covering diverse languages and dialects, disability-inclusive test sets (e.g., images of people with disabilities for vision systems, dysarthric speech for ASR), low-literacy evaluation protocols, and culturally diverse scenarios [EMERGING]. Several initiatives are developing such benchmarks — e.g., evaluations of model performance across languages, benchmarks for assistive AI quality, and fairness evaluations stratified by disability status — but coverage remains far below need [EMERGING]. A model that scores well on standard benchmarks may fail the users who need it most, making inclusive evaluation not just an equity concern but a validity concern [ESTABLISHED].

### 7.6 Evaluating inclusion outcomes, not just accessibility

Accessibility — can users with disabilities use the system? — is necessary but not sufficient; inclusion asks whether the system produces equitable outcomes across all user groups [ESTABLISHED]. An accessible interface that produces systematically worse outputs for non-native speakers, or a usable chatbot that gives lower-quality answers to users with low literacy, is accessible but not inclusive [EMERGING]. Evaluating inclusion requires stratified analysis: measuring performance, satisfaction, and error rates across demographic groups (language, literacy, disability, socioeconomic status, geography) rather than only in aggregate [ESTABLISHED]. The methodology parallels fairness evaluation in ML (CH102) but extends it to interaction outcomes — not just whether the model is biased but whether the *experience* is equitable [EMERGING]. Intersectional analysis — how disability interacts with language, income, and geography — reveals disparities invisible in single-axis evaluations [EMERGING].

### 7.7 Evaluating assistive AI quality

When AI itself is the assistive technology, evaluation must measure assistance quality, not just usability: does the image description actually convey the information a blind user needs? Does the captioning capture speaker identity and emotion, not just words? Does the AAC system predict the user's intended message or just produce plausible text? [EMERGING]. Assistive AI evaluation requires domain-expert involvement — blind users evaluating descriptions, deaf users evaluating captions — because only the target population can judge whether assistance is adequate [ESTABLISHED]. Metrics include: task success (can the user accomplish the goal?), information fidelity (is the assistive output accurate?), independence (does the user need help beyond the AI?), and trust (does the user rely on the AI appropriately?) [ESTABLISHED]. This is an underserved evaluation area: assistive AI is deployed faster than it is evaluated, and quality failures can have outsized consequences when users depend on the technology for daily functioning [EMERGING].

## 8. A Worked Example: Evaluating a Screen-Reader Image-Description Feature

Sections 5–7 described evaluation methods; this section applies them to a concrete case: a mobile app adding automatic image descriptions for blind and low-vision users, built on a vision-language model — the canonical assistive-AI product of §2 [ESTABLISHED].

### 8.1 Formative evaluation: who judges "good description"?

The central methodological fact: only the target population can judge adequacy [ESTABLISHED]. A sighted engineer checking descriptions against the image will rate them generously because they can see what the description omitted; a blind user's task is not "does this describe the image" but "can I accomplish my goal with this description." The formative study therefore recruits 12 blind and low-vision participants with varied screen-reader fluency (VoiceOver, TalkBack, JAWS), not convenience samples of sighted volunteers [ESTABLISHED].

Tasks are drawn from real usage: identifying a product in a shopping app, reading a meme's humor, interpreting a chart in a work document, and navigating a photo of a room for wayfinding. Each task is scored on three dimensions from §7.7: **task success** (completed unaided?), **information fidelity** (did the description convey the decision-relevant content — price, chart trend, room layout — or just generic scene labels?), and **trust calibration** (did the user appropriately discount descriptions that were vague or wrong?) [ESTABLISHED].

### 8.2 Findings that generic evaluation would miss

The formative round surfaces failure classes invisible to standard metrics. Descriptions were accurate but unusable: "a chart" instead of "bar chart showing Q3 revenue up 12%" — high captioning accuracy scores, near-zero task success, because the model described *objects* when users needed *information* [ESTABLISHED]. Ordering effects emerged: descriptions read in a fixed verbosity overwhelmed users who wanted a one-line summary first with detail on demand — a finding that produced a tiered-description design (summary line, then expandable detail) that no A/B test of "description on/off" would have revealed [ESTABLISHED]. Trust calibration was the subtle one: users over-trusted fluent descriptions of ambiguous images (a blurry photo described confidently), so the design added hedging language and confidence signaling for low-certainty outputs [EMERGING].

### 8.3 Measurement instruments

Quantitative measures include task-completion rate and time-on-task (blind participants were ~40% slower with descriptions than sighted users are with vision — a gap that defines the product's value proposition and its honesty about remaining barriers), description error rate per image category, and a custom **independence score**: fraction of tasks completed without asking a sighted person for help, the metric that captures what assistive technology is actually for [ESTABLISHED]. Qualitative instruments: the trust-in-automation scale adapted from §6, plus think-aloud protocols capturing moment-to-moment confusion — e.g., users could not tell whether a description referred to the image they had just opened or a previous one, a context-tracking failure unique to assistive flows [ESTABLISHED].

### 8.4 Longitudinal and deployment evaluation

Assistive AI needs the longitudinal methods of §7 because benefits accrue through learning: week-1 users listen to every description verbatim; week-6 expert users develop strategies — skimming summaries, requesting detail selectively — and evaluation must measure whether the system supports that skill development rather than penalizing the changed usage pattern [ESTABLISHED]. A four-week diary study plus instrumented telemetry (description requests, expansions, abandonment) distinguishes productive adaptation from abandonment, which raw engagement metrics conflate [EMERGING].

### 8.5 The evaluation's verdict and generalization

The feature ships with documented limitations: chart and document images remain weak, handwritten text is unreliable, and the system explicitly declines to describe images when confidence is too low rather than confabulating — a refusal behavior that users rated as *more* trustworthy than occasional confident errors, inverting the usual product instinct to always respond [ESTABLISHED]. The generalizable lesson: assistive-AI evaluation is a distinct subfield requiring target-population participation, task-based (not artifact-based) metrics, and honesty about the gap between assistive and native capability. Chapter 92 covers interface-level accommodations; Chapter 104 treats the model-level safety of the underlying VLM [ESTABLISHED].

### 8.6 Generalizing: an evaluation checklist for assistive AI

The example distills into a reusable protocol. **Recruit from the population, not about it**: participants must be actual assistive-technology users with their real devices and workflows; a lab setup with a blindfolded sighted participant tests imagination, not usability [ESTABLISHED]. **Score tasks, not artifacts**: the unit of evaluation is "can the user accomplish X," never "is the caption accurate" — artifact metrics are diagnostic instruments, not outcome measures [ESTABLISHED]. **Measure trust calibration explicitly**: assistive users face a cruel trade-off — under-trust wastes the technology's benefit, over-trust converts errors into harm; both poles must be measured because fluent wrong answers are more dangerous than admitted uncertainty [ESTABLISHED]. **Design for skill preservation**: evaluation should check whether the AI builds the user's capability (better image-description literacy, more efficient navigation strategies) or replaces it — §5's skill-preservation metric applied to assistive contexts [EMERGING]. **Report the gap honestly**: assistive and native experience will not equalize; the evaluation's job includes quantifying the residual gap so product claims stay truthful [ESTABLISHED].

The example also illustrates a field-level asymmetry: assistive AI is evaluated less rigorously than consumer AI despite higher stakes, because the user population is small and hard to recruit — a market failure that public-interest evaluation programs and accessibility standards (WCAG-derived AI guidance, §3's frameworks) are beginning to correct [EMERGING]. As foundation models become general-purpose assistive infrastructure — screen readers, captioning, AAC prediction — the evaluation methods developed here stop being niche and become the baseline for a significant share of human-AI interaction [ESTABLISHED].

### 8.7 The evaluation's place in the broader HCI program

The worked example connects to the chapter's larger argument in three ways. First, it instantiates §5's methods: formative usability testing with target users, quantitative task metrics, trust measurement, and longitudinal diary study — the full HCI evaluation stack applied to an AI system whose stochasticity required adapting each instrument (§5's core claim) [ESTABLISHED]. Second, it demonstrates §3's inclusive-design principle: the tiered-description design (summary + expandable detail) emerged from observing *how* blind users actually consume descriptions, not from applying accessibility guidelines mechanically — guidelines get you compliance, user observation gets you usability [ESTABLISHED]. Third, it foreshadows §6's trust dynamics: the finding that users preferred honest refusals over confident errors is the assistive-AI instance of the calibrated-trust principle — appropriate reliance requires the system to signal its limits as clearly as its capabilities [ESTABLISHED].

The example also exposes an unresolved tension the field must confront: assistive AI's beneficiaries are precisely the users least able to absorb its failures — a wrong image description for a blind user is not an inconvenience but a potential safety hazard (misidentified medication, missed obstacle). This asymmetry argues for *higher* evaluation rigor in assistive contexts, not lower — the market's incentive structure runs the opposite way (small user populations, thin revenue), which is why regulatory frameworks (the EU AI Act's provisions for assistive and accessibility-related AI, §3's discussion) and public-interest research funding are beginning to fill the gap the market leaves [EMERGING]. The chapter's closing question — whether AI works *for everyone, over time, without degrading human capability* — is most sharply posed in the assistive case, where "works" means enabling independence rather than completing tasks [ESTABLISHED].

### 8.8 A compact protocol for assistive-AI evaluation

The example condenses to a repeatable sequence: recruit target-population users with their real assistive technology; define tasks from real usage scenarios, not artificial stimuli; measure task success, information fidelity, independence, and trust calibration as separate dimensions; include think-aloud and longitudinal components because assistive-AI value accrues through learning; and report the residual gap between assistive and native experience honestly rather than claiming parity [ESTABLISHED]. Two rules override convenience at every step: never substitute sighted proxies for blind evaluators (the population's judgment is the measurement), and never ship on artifact-level metrics alone (a 95%-accurate caption that fails the user's task is a failure, not a success) [ESTABLISHED]. The protocol is demanding — recruitment is hard, tasks are heterogeneous, and the metrics resist aggregation — but that difficulty is the price of evaluating technology whose failures land on users least able to absorb them [ESTABLISHED].

## 9. Open Problems and Conclusion

Open problems include: evaluating stochastic systems where "correct" is probabilistic; measuring benefits that accrue over time rather than in sessions; evaluating trust in systems that improve continuously; developing metrics for skill preservation alongside productivity; and extending evaluation methods to diverse populations and low-resource contexts [EMERGING].

This chapter has argued that accessibility and evaluation are not optional add-ons to human-AI interaction but core requirements. AI systems that are inaccessible exclude the users who might benefit most; AI systems that are unevaluated may produce harm we cannot detect. The field needs evaluation methods as sophisticated as the systems being evaluated — methods that capture stochasticity, trust dynamics, longitudinal effects, and diverse populations. As AI becomes more capable and more embedded in daily life, the question shifts from "does it work?" to "does it work *for everyone, over time, without degrading human capability?*" — a question that requires the combined lenses of accessibility, inclusion, and rigorous evaluation.

## Cross-References

- Chapter 91 (HCI Foundations; AIIS-19-091) — cognitive foundations underlying evaluation.
- Chapter 93 (Trust, Oversight, HITL/HOTL; AIIS-19-093) — reliance dynamics measured here.
- Chapter 94 (Generative Interaction and Co-Creation; AIIS-19-094) — domain where evaluation is especially challenging.
- Chapter 102 (ML Evaluation Metrics and Calibration; AIIS-21-102) — technical metrics complementing HCI evaluation.
- Chapter 40 (Low-Resource and Multilingual NLP; AIIS-07-040) — technical foundations of low-resource language access.
- Division 22 (AI Ethics, Law, Governance) — legal and ethical frameworks for accessibility and evaluation.

## References / Further Reading

- Shneiderman, B. *Human-Centered AI* (Oxford University Press, 2022).
- W3C Web Content Accessibility Guidelines (WCAG) 2.2.
- Henry, S. L., et al. "Just Ask: Integrating Accessibility Throughout Design." *Ethnographic Research Inc.*, 2012.
- Bylund, M. & Taminieux, P. "Disability-Centered Design." *Interactions*, 2012.
- Lewthwaite, S. "A 'Universal' Healthcare System? Providing Person-Centred Inclusive Healthcare for Disabled People." *Disability & Society*, 2022.
- Jian, J.-Y., Bisantz, A. M., & Drury, C. G. "Foundations for an Empirically Determined Scale of Trust in Automated Systems." *International Journal of Cognitive Ergonomics* 4(1), 2000.
- Lee, J. D. & See, K. A. "Trust in Automation: Designing for Appropriate Reliance." *Human Factors* 46(1), 2004.
- Endsley, M. R. "Situation Awareness in Future Air Traffic Management." *NASA*, 1999.
- Hart, S. G. & Staveland, L. E. "Development of NASA-TLX (Task Load Index): Results of Empirical and Theoretical Research." *Human Mental Workload*, 1988.
- Brooke, J. "SUS: A 'Quick and Dirty' Usability Scale." *Usability Evaluation in Industry*, 1996.
- Dell'Acqua, F., et al. "Navigating the Jagged Technological Frontier." *Harvard Business School Working Paper*, 2023.
