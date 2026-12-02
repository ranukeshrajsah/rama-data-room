---
domain_id: AIIS-22-106
title: Ethical Foundations of AI — Moral Agency, Responsibility, and Value Frameworks
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24
keywords: [AI ethics, moral agency, responsibility gap, value alignment, machine ethics, deontology, consequentialism, virtue ethics, human dignity, AI governance ethics]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/22_AI_ETHICS_LAW_GOVERNANCE_SOCIETY/CH106_ETHICAL_FOUNDATIONS_OF_AI.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Ethical Foundations of AI — Moral Agency, Responsibility, and Value Frameworks

## Abstract

This chapter establishes the philosophical and normative foundations on which all AI ethics, law, and governance rest. We examine whether AI systems can be moral agents or bear moral responsibility — the "responsibility gap" debate initiated by Matthias (2004) — and survey the principal ethical traditions applied to AI: consequentialist and utilitarian frameworks, deontological and rights-based approaches, virtue ethics, care ethics, and contractualist perspectives. We analyze the distinctive features of AI systems that complicate traditional ethics: opacity (the "black box" problem), scale and speed of automated decisions, delegation of judgment to probabilistic systems, and the distributed locus of responsibility across developers, deployers, data providers, and users. The chapter introduces formal concepts used throughout the division — moral crumple zones, meaningful human control, the problem of many hands, and value alignment — and discusses how foundational AI concepts (agency, autonomy, rationality; see Chapter 1 and Chapter 2 of Division 01) ground these debates. We conclude that AI ethics is best understood not as a single theory but as a contested, pluralistic field in which the central task is designing institutions and systems that preserve human accountability while exploiting machine capability.

## Keywords

AI ethics, moral agency, responsibility gap, value alignment, machine ethics, deontology, consequentialism, virtue ethics, meaningful human control, problem of many hands

## 1. Introduction: Why AI Ethics Is a Distinct Field

The deployment of AI systems at scale raises questions that neither engineering nor law alone can answer: Should a hiring algorithm be allowed to reject a candidate? Who is responsible when an autonomous vehicle harms a pedestrian? Is it acceptable for a recommendation system to exploit psychological vulnerabilities? These questions are normative, not technical — they concern what *ought* to happen, not merely what *can* be computed [ESTABLISHED].

AI ethics emerged as a recognizable field in the 2010s, catalyzed by three developments [HISTORICAL]: (1) the rise of machine learning systems whose decisions affect consequential domains (credit, hiring, policing, medicine); (2) high-profile failures and scandals (COMPAS recidivism scores, the Tay chatbot, facial recognition misidentification of minorities, the Cambridge Analytica affair); and (3) institutional responses — the EU's High-Level Expert Group on AI ethics guidelines (2019), the OECD AI Principles (2019), UNESCO's Recommendation on the Ethics of AI (2021), and national strategies worldwide [ESTABLISHED].

The field draws on, but is not reducible to, older traditions: computer ethics (Nissenbaum's contextual integrity), robot ethics (Asimov's laws as thought experiments, not engineering specifications), bioethics (which supplies frameworks for consequentialist and rights-based analysis of novel technologies), and professional ethics (codes of conduct for engineers) [ESTABLISHED]. What is distinctive about AI is the combination of *opacity*, *scale*, *autonomy*, and *pervasiveness* — systems that make decisions nobody fully understands, affecting millions, without continuous human oversight [EMERGING as a characterization; the underlying facts are ESTABLISHED].

## 2. Can Machines Be Moral Agents?

### 2.1 The agency question

Philosophers distinguish several senses of agency relevant to AI [ESTABLISHED]. An *instrumental* agent is a tool used by a moral agent; a *moral agent* is an entity that can understand moral considerations, deliberate about them, and be held responsible for its actions. Contemporary AI systems — including large language models and agents — occupy an unsettled middle ground [CONTESTED].

Arguments for limited machine moral agency note that systems can exhibit goal-directed behavior, respond to incentives, and in some architectures maintain internal models of their environment [ESTABLISHED]. However, the dominant view holds that current systems lack the capacities constitutive of moral agency: understanding of moral concepts as such, genuine (rather than simulated) intention, and the ability to be bound by reasons [CONTESTED]. The philosopher John Searle's Chinese Room argument and related critiques of computational understanding remain central to this debate [HISTORICAL].

We adopt a working taxonomy: AI systems are *moral patients* in some contexts (their treatment may matter if they ever possess morally relevant experience — a question tied to machine consciousness, an open problem; see Chapter 120), but they are not currently *moral agents* in the strong sense [CONTESTED, with majority scholarly view]. This does not make AI ethics irrelevant — it relocates responsibility to the humans and institutions that design, deploy, and govern these systems [ESTABLISHED].

### 2.2 The responsibility gap

Matthias (2004) identified the *responsibility gap*: when a learning system causes harm, it may be impossible to locate responsibility in any single agent, because (a) no human fully understands or controls the system's learned behavior, (b) the harm was not specifically intended by any designer, and (c) the system itself cannot be blamed in a way that satisfies backward-looking responsibility [ESTABLISHED as a conceptual problem; empirical frequency contested].

The gap arises from the architecture of modern ML: a model trained on data by a team, deployed by another team, operating in an environment its designers did not fully anticipate [ESTABLISHED]. Santoni de Sio and van den Hoven (2018) argue the gap is best addressed not by denying responsibility but by *redistributing* it — designing systems so that responsibility remains traceable to identifiable human and institutional decision-points [EMERGING]. This connects directly to the governance chapter of this division (Chapter 109): accountability structures are an ethical requirement, not merely a compliance exercise.

## 3. Major Ethical Frameworks Applied to AI

No single framework commands consensus; each illuminates different aspects of AI's moral landscape [CONTESTED as to which is primary; all are ESTABLISHED as traditions].

### 3.1 Consequentialist and utilitarian approaches

Consequentialism evaluates actions by outcomes — an AI system is permissible insofar as it produces the best aggregate consequences. Utilitarian versions quantify welfare across affected parties; this is the implicit logic of much cost-benefit analysis in AI deployment [ESTABLISHED as a framework].

Strengths: consequentialism scales naturally to AI's mass effects and forces explicit trade-off reasoning. Weaknesses: (1) prediction problems — consequences of novel technologies are deeply uncertain, making expected-utility calculations unreliable [ESTABLISHED]; (2) the separateness of persons objection — aggregate welfare can justify harming minorities (the classic objection to pure utilitarianism); (3) perverse incentives — optimization of a proxy metric can worsen true welfare, analogous to reward hacking in RL systems (see Chapter 19 and Chapter 21) [ESTABLISHED in the technical domain]. Effective altruism and longtermist variants extend consequentialism to AI's civilizational stakes, a contested but influential position [CONTESTED].

### 3.2 Deontological and rights-based approaches

Deontology holds that certain duties and rights constrain action regardless of consequences. In AI ethics this grounds: the right to explanation of automated decisions, the right not to be subject to solely automated decisions with legal effect (GDPR Article 22), rights to privacy and dignity, and prohibitions on certain uses (e.g., social scoring, manipulative targeting) [ESTABLISHED].

The rights-based approach treats individuals as ends, not means — directly relevant to concerns about manipulation by persuasive systems and exploitation of attention [ESTABLISHED]. Tensions: rights conflict (privacy vs. security; transparency vs. confidentiality of trade secrets); and rights are culturally variable, complicating global governance (Chapter 109) [CONTESTED].

### 3.3 Virtue ethics and care ethics

Virtue ethics asks what a *virtuous* AI developer, deployer, or institution would do — emphasizing character, practical wisdom (phronesis), and habits of excellence rather than rule-following or outcome calculation [ESTABLISHED as a tradition; EMERGING in AI application]. It is well-suited to the many unanticipated cases where rules are silent. Critics note virtue ethics is hard to operationalize and audit [CONTESTED].

Care ethics, developed by Gilligan, Noddings, and others, emphasizes relationships, vulnerability, and contextual responsibility — particularly relevant to AI in medicine, elder care, and education, where the affected parties are often dependent or vulnerable [EMERGING]. It resists the abstraction of persons into data points and foregrounds the relational context of technology use.

### 3.4 Contractualist and public-reason approaches

Contractualism (Rawls, Scanlon) asks what principles free and equal persons could reasonably accept; public-reason approaches ask what justifications are acceptable in a pluralistic society. These frameworks underpin deliberative approaches to AI governance — citizens' assemblies, stakeholder consultation, and legitimacy requirements for algorithmic decisions [EMERGING]. They are less common in engineering practice but increasingly invoked in regulatory design (e.g., EU AI Act recitals) [ESTABLISHED in policy].

## 4. Core Normative Concepts in AI Ethics

### 4.1 Transparency and the opacity problem

Transparency can mean (a) *process transparency* (exposing how the system works), (b) *outcome transparency* (explaining individual decisions), and (c) *institutional transparency* (disclosing governance structures) [ESTABLISHED as a taxonomy]. AI systems challenge all three: deep networks resist mechanistic explanation (see Chapter 21 for interpretability methods), individual explanations may be misleading, and institutions resist disclosure [ESTABLISHED].

Burrell's "three opacity problems" — inherent complexity, intentional proprietary secrecy, and mismatched scale — structure much of the literature [ESTABLISHED]. The contested question is how much transparency is *required* versus desirable: some argue explanations can be harmful if they increase over-reliance on flawed rationales [EMERGING]; others argue opacity itself is a rights violation [CONTESTED].

### 4.2 Meaningful human control and the problem of many hands

*Meaningful human control* requires that humans retain the ability to understand, intervene in, and override system decisions — operationalized variously as "meaningful human oversight" (EU AI Act), "human-in-the-loop" (see Chapter 19), and "contestability" [ESTABLISHED as a requirement; the adequacy of implementations is CONTESTED].

The *problem of many hands* (van de Poel et al.) notes that responsibility in complex technological systems is distributed across designers, manufacturers, operators, regulators, and users — making individual blame difficult without dissolving accountability entirely [ESTABLISHED]. The ethical design response is to make responsibility *traceable*: documented decision-points, clear chains of delegation, and audit trails that survive organizational turnover [EMERGING].

### 4.3 Value alignment and the specification problem

Value alignment asks whether an AI system's objectives reflect human values. The *specification problem* — that human values are tacit, context-dependent, plural, and dynamically revised — means no fixed reward function can capture them [ESTABLISHED as a conceptual claim; CONTESTED as to severity]. Russell's formulation of the value alignment problem and the "King Midas" parable of literal specification illustrate the stakes [HISTORICAL]. Technical approaches (inverse reinforcement learning, debate, scalable oversight) are treated in Chapter 118; here we note the ethical premise: alignment is ultimately a question of *whose* values and *who* decides — irreducibly political as well as technical [CONTESTED].

### 4.4 Dignity, autonomy, and manipulation

Three related but distinct concerns recur: (1) *dignity* — treating persons as ends, violated by degrading or deceptive treatment; (2) *autonomy* — preserving individuals' capacity for self-determination against manipulation, addiction-by-design, and subliminal influence [EMERGING evidence on persuasive technology effects]; (3) *manipulation* — covert influence that bypasses rational deliberation, which is ethically distinct from persuasion precisely because it subverts rather than engages agency [ESTABLISHED as a philosophical distinction; application to AI is EMERGING]. Social media recommender systems and persuasive chatbots are the principal case studies (see Chapter 109 on social consequences).

## 5. Distinctive Ethical Challenges of AI Systems

### 5.1 Scale, speed, and irreversible decisions

AI systems operate at machine speed and planetary scale; decisions that once required individual human judgment are now made continuously and automatically [ESTABLISHED]. This amplifies both benefits and harms: a biased credit model can disadvantage millions in a single deployment cycle, while fraud detection prevents billions in losses [ESTABLISHED]. The ethical question is whether governance mechanisms designed for human-paced, individual-scale decisions can govern machine-paced, population-scale ones [EMERGING].

### 5.2 Learning systems and the moving target of responsibility

Unlike deterministic software, ML systems change behavior with data and retraining; a system approved at deployment may behave differently after updates [ESTABLISHED]. This breaks the traditional software liability model (where the artifact is fixed at release) and demands *continuous* ethical evaluation — a shift from point-in-time certification to ongoing assurance [EMERGING]. This connects to model governance and monitoring in Chapters 21 and 110.

### 5.3 Opacity and the asymmetry of knowledge

Deployers often cannot explain, predict, or even fully audit system behavior; affected parties have even less access [ESTABLISHED]. This creates an epistemic asymmetry — institutions know more about (and can act on) individuals than individuals know about the institutions' systems — which is itself a form of power that ethics must address [EMERGING as analysis; the underlying information asymmetries are ESTABLISHED].

### 5.4 The dual-use and open-weights dilemma

Foundation models are simultaneously tools for enormous benefit and vectors for harm (disinformation, cyber offense, bioweapon assistance). Restricting access reduces misuse but concentrates power in gatekeeping institutions and slows beneficial research [CONTESTED]. The ethical debate pits openness principles (Mertonian norms of communalism) against security concerns — a genuinely unresolved tension discussed further in Chapter 118 and Chapter 120.

## 6. Institutionalizing Ethics: From Principles to Practice

Ethical principles fail in practice when they remain aspirational. The operationalization literature identifies recurring gaps [ESTABLISHED]: (a) *ethics washing* — adopting ethical language without substantive change; (b) the *translation problem* — converting abstract principles into engineering requirements; (c) the *governance gap* — principles without enforcement mechanisms.

Effective approaches include: ethics review boards with actual authority, red-teaming and pre-deployment assessment, algorithmic impact assessments, value-sensitive design methods (Friedman), and embedding ethicists in development teams [EMERGING]. The deeper critique — that individual-level ethics cannot substitute for structural reform of the political economy of AI development — is developed in Chapter 109 [CONTESTED as to the sufficiency of institutional approaches].

## 7. Applied Ethical Analysis: Recurring Dilemmas

### 7.1 The trolley problem and its discontents

The autonomous-vehicle ethics literature has been dominated by the "trolley problem" framing — should an AV swerve to save five pedestrians at the cost of its passenger? — which philosophers and engineers have largely rejected as a misleading guide to real deployment decisions [CONTESTED]. The critique, articulated by researchers like Jason Millar and Natasha Merle, is that trolley problems are contrived dilemmas with no real-world analogue: real AVs face sensor uncertainty, probabilistic outcomes, and distribution-level trade-offs that cannot be reduced to single-case moral choices [ESTABLISHED]. The practical consequence has been a shift from "teaching machines ethics" to "designing systems that avoid the dilemma entirely" — through conservative operational design domains, geofencing, and speed restrictions that reduce the frequency of unavoidable-harm scenarios [ESTABLISHED]. The deeper ethical insight is that the trolley problem's persistence in public discourse reflects a desire for algorithmic accountability: people want to know what the machine will do, even if the question is ultimately unanswerable [CONTESTED].

### 7.2 The problem of moral luck and distributed responsibility

AI systems introduce a distinctive problem for responsibility attribution: outcomes depend on the interaction of model behavior, deployment context, human oversight, and environmental factors in ways that resist single-agent attribution [CONTESTED]. The "moral luck" problem — where we judge actions by outcomes rather than intentions — is amplified when AI systems make probabilistic decisions whose consequences cannot be fully predicted at design time [CONTESTED]. The distributed-responsibility problem — where a harm results from the interaction of a model, a deployer, a user, and an environment — exceeds the capacity of traditional responsibility frameworks designed for individual agents [CONTESTED]. Matthias's "responsibility gap" (2004) identified this problem for learning automata; the foundation-model era has made it acute: when a frontier model produces harmful output, the chain of responsibility extends through the model trainer, the fine-tuner, the deployer, the user, and the users whose data trained the model [CONTESTED].

### 7.3 Consent, autonomy, and the manipulation problem

AI systems that interact with humans raise questions about consent and autonomy that classical ethics frameworks handle poorly [CONTESTED]. Recommendation systems, persuasive technologies, and AI companions shape user preferences in ways users may not recognize or consent to; the "manipulation" problem — whether AI systems can be said to manipulate users in morally problematic ways — is contested but increasingly salient [CONTESTED]. The Cambridge Analytica scandal (2018) demonstrated that data-driven psychological targeting could influence electoral behavior at scale; the subsequent regulatory response (GDPR, platform accountability) treated manipulation as a privacy violation rather than an autonomy violation — a distinction that matters for which remedies apply [ESTABLISHED/CONTESTED]. The deeper question — whether AI systems can be said to *respect* autonomy in the Kantian sense when they are designed to influence behavior — remains open [CONTESTED].

### 7.4 The problem of value pluralism in global systems

AI systems deployed globally must navigate value pluralism: what counts as "fair," "harmful," or "appropriate" varies across cultures, legal systems, and moral traditions [CONTESTED]. The content-moderation problem is paradigmatic: a system that flags content as hate speech in one culture may flag legitimate political speech in another; a system that respects religious sensitivities in one context may censor legitimate artistic expression in another [CONTESTED]. The Jobin et al. (2019) analysis of 84 AI ethics guidelines found broad convergence on principles (transparency, justice, non-maleficence) but deep divergence on interpretation and implementation — suggesting that principle-level agreement masks substantive disagreement [ESTABLISHED]. The practical consequence is that global AI systems must either impose a single value framework (raising sovereignty and cultural-imperialism concerns) or accommodate local variation (raising consistency and scalability concerns) [CONTESTED].

### 7.5 The temporal dimension: intergenerational ethics

AI systems create ethical obligations across time that traditional frameworks struggle to address: training data encodes the values and biases of its creators; models deployed today will shape institutions and norms for decades; and recursive self-improvement scenarios raise questions about obligations to future generations who did not consent to the systems being built [CONTESTED]. The intergenerational-ethics literature (Parfit's "non-identity problem," climate ethics' "pure time preference" debates) provides partial frameworks, but AI's rapid development timescale compresses the temporal horizons that these frameworks assume [CONTESTED]. The precautionary principle — that we should avoid actions with potentially catastrophic and irreversible consequences even when probability is uncertain — is invoked by AI safety advocates but contested by those who argue it paralyzes beneficial innovation [CONTESTED].

### 7.6 The problem of ethical expertise and who decides

A meta-level problem is who has the authority to define and enforce AI ethics: ethicists, engineers, companies, governments, or affected communities? [CONTESTED] The "participatory design" and "community-based participatory research" movements argue for including affected communities in AI governance; the counter-argument is that affected communities lack the technical expertise to evaluate AI systems [CONTESTED]. The EU AI Act's requirement for fundamental-rights impact assessments delegates ethical judgment to deployers with civil-society oversight; the U.S. approach relies more on litigation and market pressure [ESTABLISHED]. The deeper question — whether AI ethics can be democratized or must remain expert-driven — is unresolved and connects to Chapter 109's governance analysis [CONTESTED].

### 7.7 The problem of ethical codes and their limits

Professional ethics codes — the Hippocratic Oath for medicine, the ABA Model Rules for law, the ACM/IEEE codes for computing — provide domain-specific normative frameworks, but their applicability to AI-mediated practice is uncertain [CONTESTED]. A physician using an AI diagnostic tool is bound by medical-ethics norms, but the AI vendor is bound by none of them; a software engineer building an AI system may be bound by a professional code that says little about societal-scale effects [CONTESTED]. The emerging response — extending professional codes to cover AI use, creating AI-specific ethics certifications, and embedding ethical review in procurement standards — attempts to close this gap, but the fundamental problem remains: professional ethics assumes individual practitioners making individual judgments, while AI ethics concerns systemic effects that no individual practitioner controls [CONTESTED].

### 7.8 The role of narrative and public deliberation

A final dimension of applied AI ethics is the role of narrative: public understanding of AI is shaped less by technical documentation than by stories — headlines about killer robots, sci-fi depictions, vendor marketing, and viral incidents [ESTABLISHED]. The narrative environment creates its own ethical problems: fear narratives may drive premature regulation that stifles beneficial applications; hype narratives may suppress warranted concern; and the "alignment" framing itself shapes what problems researchers consider important [CONTESTED]. The emerging response — participatory foresight exercises, citizen assemblies on AI governance, and narrative analysis of AI discourse — treats public deliberation as an ethical practice, not merely a political one [EMERGING]. This connects to Chapter 109's governance analysis and Chapter 120's scenario discussion.

For the corpus reader, the applied dilemmas surveyed here illustrate the chapter's central claim: AI ethics is not a set of abstract principles but a practice of judgment under uncertainty, distributed responsibility, and value pluralism. The frameworks of §2–§5 provide the vocabulary; the dilemmas of §7 show why that vocabulary must be applied with humility, context-sensitivity, and institutional support rather than as a checklist [ESTABLISHED].

## 8. Conclusion and Open Problems

AI ethics provides the normative vocabulary — responsibility, rights, dignity, justice, transparency — without which law and governance are empty, and without which technical safety measures lack direction. Its central insight is that AI ethics is not primarily a problem of *making machines ethical* but of *keeping humans responsible* in systems that increasingly exceed individual comprehension and control.

Open problems include: whether machine moral patienthood will ever arise; how to operationalize contested concepts like dignity and manipulation; how to reconcile pluralistic values across cultures in global systems; and whether ethics can keep pace with recursive self-improvement scenarios where the objects of evaluation change faster than evaluators [HYPOTHESIS/CONTESTED — the future scenarios are treated in Chapter 120].

## Cross-References

- Chapter 1 (Concepts, Definitions and Types of Intelligence; AIIS-01-001) — agency, autonomy, and intelligence definitions underlying moral-agency debates
- Chapter 2 (Intelligence, Rationality, and Agency; AIIS-01-002) — rational-agent foundations relevant to value alignment
- Chapter 5 (Philosophy of AI and Machine Minds; AIIS-01-005) — consciousness, understanding, and the philosophical basis of the agency question
- Chapter 21 (AI Evaluation, Reliability and Safety; Division 21) — technical safety methods that operationalize ethical requirements
- Chapter 107 (Fairness and Algorithmic Discrimination; AIIS-22-107) — justice-based analysis of differential AI impacts
- Chapter 108 (Privacy, Data Rights, and Personal Information Protection; AIIS-22-108) — rights-based framework applied to data-intensive AI
- Chapter 109 (AI Law, Regulation, and Compliance; AIIS-22-109) — legal codification of ethical norms
- Chapter 109 (AI Governance, Social Consequences, Information Integrity, and Global Dimensions; AIIS-22-109) — institutional and societal extension of this chapter's frameworks
- Chapter 118 (Emerging AI Directions; AIIS-24-118) — AGI/ASI scenarios that stress-test these ethical frameworks

## References / Further Reading

- Matthias, A. (2004). "The responsibility gap: Ascribing responsibility for the actions of learning automata." *Ethics and Information Technology* 6(3): 289–304.
- Santoni de Sio, F. & van den Hoven, J. (2018). "Meaningful human control over autonomous systems." *Frontiers in Robotics and AI* 5: 15.
- Russell, S. (2019). *Human Compatible: Artificial Intelligence and the Problem of Control*. Viking.
- Floridi, L. et al. (2018). "AI4People — An ethical framework for a good AI society." *Minds and Machines* 28: 689–707.
- Jobin, A., Ienca, M. & Vayena, E. (2019). "The global landscape of AI ethics guidelines." *Nature Machine Intelligence* 1: 389–399.
- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press.
- Crawford, K. (2021). *Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence*. Yale University Press.
- UNESCO (2021). *Recommendation on the Ethics of Artificial Intelligence*.
- Nissenbaum, H. (2010). *Privacy in Context: Technology, Policy, and the Integrity of Social Life*. Stanford University Press.
- Van de Poel, I. & Royakkers, L. (2011). "The moral calculus of technological design." *Ethics and Information Technology* 13: 297–312.
- Mittelstadt, B. (2019). "Principles alone cannot make AI ethical." *Nature Machine Intelligence* 1: 501–507.
- Parfit, D. (1984). *Reasons and Persons*. Oxford University Press (intergenerational ethics foundations).
- Millar, J. & Elzer, S. (2018). "Trolley problems for autonomous vehicles." *Ethics and Information Technology* (critique of trolley framing).
- Nissenbaum, H. (2011). "A contextual approach to privacy online." *Daedalus*.
- Sunstein, C. R. (2016). "Algorithms, regulation, and the rule of law." *Harvard Law Review Forum*.
- Angwin, J. et al. (2016). "Machine bias." *ProPublica* (COMPAS analysis, foundational for fairness ethics).
- Selbst, A. D. et al. (2019). "Fairness and abstraction in sociotechnical systems." *FAT*.
- Buolamwini, J. & Gebru, T. (2018). "Gender shades: Intersectional accuracy disparities in commercial gender classification." *FAT*.
