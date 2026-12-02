---
domain_id: AIIS-14-070
title: "Semantic, Pragmatic, and Cognitive Information: Beyond Shannon's Quantitative Framework"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-final-gapfill
keywords: [semantic information, pragmatic information, cognitive information, meaning, relevance, informativeness, Bar-Hillel-Carnap theory, situated information, information behavior]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HYPOTHESIS]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/14_INFORMATION_THEORY_INFORMATION_SCIENCE/CH070_SEMANTIC_PRAGMATIC_COGNITIVE_INFORMATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Semantic, Pragmatic, and Cognitive Information: Beyond Shannon's Quantitative Framework

## Abstract

Shannon's framework quantifies information as reduction of uncertainty, deliberately bracketing questions of meaning. This chapter develops the complementary traditions that treat information as *semantic content* (what a message says), *pragmatic content* (what it does in context — intent, effect, relevance to a receiver), and *cognitive content* (how information is processed by minds — attention, memory, decision-making). We trace the classical attempts to formalize semantic information (Bar-Hillel–Carnap theory, Floridi's strongly semantic information, Dretske's indicator semantics), the pragmatic turn (relevance theory, speech-act approaches), and cognitive information science (information behavior, information foraging, cognitive load, mental models). For each tradition we give definitions, formal apparatus where it exists, evidence of practical impact, and limitations. The honest summary: no consensus formalization of semantic information exists; what does exist is a rich ecosystem of models, measures, and design principles that govern how humans and machines exchange meaningful content — and that is precisely what information science, as a discipline distinct from information theory, is for.

## Keywords

semantic information, pragmatic information, cognitive information, meaning, relevance, informativeness, Bar-Hillel-Carnap theory, information behavior, mental models

## 1. The Gap Shannon Left

### 1.1 Shannon's deliberate exclusion

Shannon's 1948 theory treats the *engineering* problem: reproducing a message selected at one point and used at another [ESTABLISHED]. He explicitly excluded semantics: "the semantic aspects of communication are irrelevant to the engineering problem" [HISTORICAL]. This was a strength — it made information mathematically tractable — and a limitation: two messages with identical statistical structure but opposite truth values are equivalent under Shannon information [ESTABLISHED].

### 1.2 The three-level schema

The classical semiotic hierarchy (Morris 1938; later popularized by communication theory) distinguishes:

- **Syntax** — relations among signs (formal structure; Shannon's domain) [ESTABLISHED].
- **Semantics** — relations between signs and what they designate (meaning, reference, truth) [ESTABLISHED].
- **Pragmatics** — relations between signs and their users/contexts (intention, effect, interpretation) [ESTABLISHED].

A fourth, cognitive level — how information is *processed* — underlies much of information science proper [ESTABLISHED].

## 2. Semantic Information: What Messages Say

### 2.1 The Bar-Hillel–Carnap program

The first serious formal attempt (Bar-Hillel & Carnap, 1952) defined semantic information of a sentence as the set of possible states of affairs it *rules out* ("incongruent with"), weighted by their a priori probability [ESTABLISHED/HISTORICAL]. This elegantly resolved a paradox: a tautology ("it is raining or it is not raining") conveys zero information because it rules out nothing; a contradiction conveys maximal but useless information because it rules out everything — a flaw the theory acknowledges [ESTABLISHED].

### 2.2 Floridi's strongly semantic information

Floridi (2004–2011) refined the framework into **strongly semantic information (SSI)**: information must be (a) well-formed, (b) meaningful, and (c) *truthful* — false information is "semantic noise," not information [ESTABLISHED as a philosophical position; CONTESTED as a definition]. SSI quantifies informativeness via the probability of the described state of affairs. This makes information truth-dependent — controversial because it excludes fiction, metaphor, and error-correction-by-design [CONTESTED].

### 2.3 Dretske and the indicator tradition

Dretske (1981) treats information as an objective relation: a signal carries information about a condition if it is *lawfully correlated* with that condition — a thermometer reading carries information about temperature because of the physical regularity linking them [ESTABLISHED as philosophy of information]. This grounds information in causation rather than probability, useful for biological and engineering semantics [EMERGING].

### 2.4 Probabilistic and logical approaches today

Modern formalizations include **semantic information theory** (Piantadosi, Tenenbaum & Goodman) using Bayesian inference over possible world models, and **logical information theory** using possible-worlds semantics [EMERGING]. No consensus measure exists — the "semantic information" literature remains philosophically plural [CONTESTED]. Practical NLP, meanwhile, operationalizes semantics through distributional meaning, embeddings, and truth conditions without claiming a Shannon-like formula [EMERGING].

### 2.5 Why semantic information resists a Shannon formula

Every proposed semantic measure faces the same structural problem Shannon avoided: meaning is relative to a *model of the world*, and different receivers hold different models [CONTESTED]. The Bar-Hillel–Carnap measure depends on the choice of possible states and their probabilities; Floridi's SSI requires a truth predicate; Dretske's regularity requires a law-like correlation. Each is defensible within its framework, none generalizes cleanly to metaphor, fiction, or probabilistic claims [ESTABLISHED as critique]. Practically, this has pushed semantic information toward *operational* definitions — what a receiver can do with a message, what task it enables, what decision it changes — which is closer to pragmatics than to semantics [EMERGING].

### 2.6 Semantic compression and task-oriented communication

Engineering echoes of semantic theory: **semantic compression** transmits features sufficient for a downstream task rather than all bits; **semantic communication** research asks what information a receiver *needs*, not what was sent [EMERGING]. These ideas challenge the classical separation theorem (source and channel coding are separable) and motivate new protocols [EMERGING].

### 2.7 Where semantic information meets AI practice

Contemporary AI operationalizes fragments of the semantic program without adopting its philosophy. **Semantic textual similarity** metrics (BERTScore, embedding cosine) measure meaning-preservation in MT and summarization — a practical, if unprincipled, semantic information measure [EMERGING]. **Information retrieval relevance judgments** (TREC assessors) embody pragmatic semantics: relevance is defined relative to a topic description and user, not abstract truth [ESTABLISHED]. **Fact-checking and NLI systems** implement a truth-conditional semantics — a claim is checked against evidence, approximating Floridi's truth requirement in a narrow domain [EMERGING]. **LLM evaluation** increasingly asks not "what did the model say" but "what did it mean and did it help the user" — pragmatic and cognitive questions that Shannon-style metrics cannot answer [EMERGING]. The gap between philosophical rigor and engineering pragmatism is itself a research frontier [HYPOTHESIS].

## 3. Pragmatic Information: What Messages Do

### 3.1 Speech-act and relevance approaches

Pragmatic information concerns *effects*: illocutionary force, perlocutionary effect, and relevance to the receiver's situation. Austin and Searle's speech-act theory grounds pragmatic meaning in conventional rules linking utterances to actions (promising, ordering, asserting) [ESTABLISHED/HISTORICAL]. Sperber & Wilson's **relevance theory** (1986) proposes that human comprehension is governed by a cognitive principle — maximize relevance — and a communicative principle — every utterance conveys a presumption of optimal relevance [ESTABLISHED as cognitive pragmatics; the quantitative claims are contested].

### 3.2 Informativeness vs. utility

Two messages can be equally informative (reduce uncertainty equally) yet differ radically in pragmatic value: a weather forecast matters more to a farmer before harvest than to a city commuter [ESTABLISHED as an observation]. This motivates **value-of-information** frameworks (Howard, 1966) formalizing the expected utility of acquiring information before a decision: $VOI = E[\text{utility} \mid \text{information}] - E[\text{utility} \mid \text{current knowledge}]$ [ESTABLISHED]. Active learning, experiment design, and data acquisition are direct applications [ESTABLISHED].

### 3.3 Misleading and manipulated information

Pragmatics also explains failure modes Shannon cannot: disinformation, framing, and misleading-but-true statements exploit the gap between what is transmitted and what is understood [ESTABLISHED]. Information quality research (see Chapter 66, §4) treats credibility, bias, and deceptive intent as pragmatic properties [ESTABLISHED].

### 3.4 Context, deixis, and situated meaning

Pragmatic meaning depends on context in ways semantics cannot capture. **Deixis** — "this," "here," "now," "I" — has no fixed semantic content; it resolves only against the speech situation [ESTABLISHED]. **Presupposition** — what an utterance takes for granted ("Have you stopped beating your spouse?" presupposes you did) — can smuggle contested claims past critical scrutiny [ESTABLISHED]. **Implicature** — meaning conveyed beyond what is literally said ("Some students passed" implicates not all did, under Gricean maxims) — is the engine of irony, hinting, and strategic ambiguity [ESTABLISHED]. For information systems, these phenomena explain why literal text matching fails: the same words carry different pragmatic force in different contexts, which is why retrieval and generation systems increasingly model context, user state, and discourse history rather than isolated strings [EMERGING].

## 4. Cognitive Information: How Minds Process Information

### 4.1 Information behavior

Information science's distinctive contribution is the study of **information behavior** — how people seek, use, avoid, and share information (Case & Given, 2016) [ESTABLISHED]. The **information search process** (Kuhlthau) describes affective, cognitive, and behavioral stages from uncertainty to resolution [ESTABLISHED]. **Information foraging theory** (Pirolli & Card) analogizes search to optimal foraging, predicting click-through behavior via information scent [ESTABLISHED].

### 4.2 Cognitive load and attention

Human cognition is a bottleneck: working memory holds ~4±1 chunks (Cowan) or 7±2 items (Miller, earlier) [ESTABLISHED]. Cognitive load theory distinguishes intrinsic, extraneous, and germane load; information design that ignores it wastes user effort [ESTABLISHED]. In HCI and AI systems, **attention is the scarce resource** — interfaces, recommendations, and notifications compete for it [ESTABLISHED].

### 4.3 Mental models and sensemaking

People construct **mental models** — internal representations guiding comprehension and prediction (Johnson-Laird; Norman's conceptual models) [ESTABLISHED]. **Sensemaking** (Weick; Dervin's sense-making methodology) describes how people retrospectively construct plausible accounts from ambiguous cues — the cognitive substrate of intelligence analysis, diagnosis, and research [ESTABLISHED]. Information systems succeed or fail partly on whether they support sensemaking rather than merely deliver data [ESTABLISHED].

### 4.4 Cognitive information measures

Attempts to quantify cognitive information include **surprisal-based processing effort** (surprising words take longer to read — a measurable cognitive cost), **informativeness judgments** in relevance assessment, and **cognitive load metrics** derived from interaction logs [EMERGING]. No unified cognitive-information metric exists [CONTESTED].

### 4.5 Cognitive architectures and computational models

The cognitive tradition intersects AI directly through **cognitive architectures** — unified computational models of cognition: ACT-R (Anderson) models procedural and declarative memory with production rules and subsymbolic learning; SOAR uses universal subgoaling; LIDA (Franklin) integrates attention, working memory, and consciousness-like broadcast; CLARION separates implicit and explicit learning [ESTABLISHED as research programs; EMERGING as unified theories]. These systems matter for AIIS because they operationalize "cognitive information processing" — specifying how information enters perception, is held in working memory, consolidated into long-term stores, and retrieved for action — providing the missing middle layer between Shannon's signal and human meaning [EMERGING]. They also caution against over-claiming: none reproduces human semantic understanding, and their information-processing metaphors are themselves contested (the "computer metaphor" critique) [CONTESTED].

### 4.6 Information needs and affective dimensions

Information seeking is not purely rational: **information anxiety** (Wurman) describes the stress of not knowing whether one has enough information; **information avoidance** describes deliberate strategies for not encountering threatening information (e.g., avoiding medical test results) [ESTABLISHED]. **Anomalous states of knowledge** (Belkin) — situations where existing knowledge structures fail to resolve a problem — motivate why people seek information at all: not to fill a known gap but to resolve a felt anomaly [ESTABLISHED]. These affective and motivational dimensions are invisible to system-centered models but dominate real-world information behavior; they also explain why users sometimes reject accurate information that threatens existing beliefs (motivated reasoning) [ESTABLISHED]. For AI systems, designing for information needs means modeling not just queries but the uncertainty, emotion, and situation that generate them [EMERGING].

## 5. Synthesis: One Object, Three Lenses

The three levels compose rather than compete: a message has syntax (is it well-formed?), semantics (what does it say?), pragmatics (what does it do?), and cognitive effect (what does it change in the receiver?) [ESTABLISHED]. A DNA sequence, a diplomatic cable, and a push notification instantiate all four simultaneously [HYPOTHESIS as organizing claim]. Modern AI systems blur the boundaries: LLMs process semantics statistically, act pragmatically through tool use, and affect cognition through interface design — which is why the information-science framing remains necessary alongside the ML framing [EMERGING].

### 5.1 Worked examples across the three lenses

Take a single artifact — a public-health alert about a contaminated water supply:

- **Syntactic:** the alert is well-formed text, transmittable at some bit rate; Shannon measures its length and compressibility [ESTABLISHED].
- **Semantic:** it asserts a proposition — "water from source X is contaminated" — truth-evaluable, informative relative to a possible-worlds model; it rules out the state where the water is safe [ESTABLISHED].
- **Pragmatic:** it is issued by an authority, intended to change behavior (boil water, avoid source X); its perlocutionary effect is panic or compliance depending on framing and trust; its relevance to a specific household depends on whether they use source X [ESTABLISHED].
- **Cognitive:** recipients process it through attention (will they notice?), working memory (do they understand "boil water"?), mental models (do they know what "contaminated" means in this context?), and sensemaking (do they integrate it with other cues — smell, illness reports — into a coherent account?) [ESTABLISHED].

The same artifact can succeed syntactically (transmitted perfectly) while failing semantically (ambiguous "source X"), pragmatically (wrong channel, wrong time), or cognitively (unreadable due to jargon) — which is why information quality is multi-dimensional and cannot be reduced to a bit count [ESTABLISHED].

### 5.2 Practical implications

- **Design:** optimize for the receiver's situation, not just transmission fidelity — relevance, timing, and cognitive load dominate user outcomes [ESTABLISHED].
- **Evaluation:** semantic/pragmatic quality needs task-grounded metrics (comprehension, decision quality, trust calibration), not just perplexity or BLEU [EMERGING].
- **AI systems:** RAG, agents, and recommenders are pragmatic-information systems — they select and frame content for a purpose [ESTABLISHED].

## 6. Information Science as a Discipline: A Brief History

The discipline emerged independently of Shannon's program, largely in library and documentation science:

- **Documentation movement (1890s–1930s):** Paul Otlet and Henri La Fontaine built the Mundaneum and Universal Decimal Classification, envisioning a "paper Google" — a universal index of human knowledge. Their Répertoire Bibliographique Universel aimed at exhaustive bibliographic control [HISTORICAL].
- **Vannevar Bush (1945):** "As We May Think" proposed the memex — a personal, associative information machine anticipating hypertext and personal knowledge management [HISTORICAL].
- **Shannon and Weaver (1949):** Shannon's mathematical theory plus Warren Weaver's popularization framed communication in three levels — technical (Level A), semantic (Level B), and effectiveness (Level C) — explicitly acknowledging that engineering was only Level A [HISTORICAL/ESTABLISHED].
- **Post-war information science (1950s–):** the field consolidated around libraries, documentation, and emerging computing; key figures include Jesse Shera (epistemological/social foundations), Tefko Saracevic (strata of relevance), Nicholas Belkin (anomalous states of knowledge), and Carol Kuhlthau (information search process) [HISTORICAL].
- **Cognitive turn (1970s–80s):** research shifted from system-centered to user-centered models — information seeking, sensemaking, and relevance became central [HISTORICAL].
- **Digital turn (1990s–):** the web, digital libraries, and networked information transformed the field; bibliometrics, informetrics, and webometrics emerged as quantitative subfields; information science now encompasses data science, knowledge management, and AI-adjacent retrieval [ESTABLISHED].
- **AI convergence (2010s–):** neural IR, knowledge graphs, and foundation models re-encounter the semantic problem Shannon deferred: LLMs appear to encode something like meaning, yet their "semantics" is statistical regularity over text, not truth-conditional content [CONTESTED]. Information science's conceptual toolkit — relevance, provenance, authority, context — supplies the evaluative frameworks AI systems currently lack [EMERGING].

Two institutional threads deserve note. First, **documentation science** treated information as an organized, retrievable object independent of its carrier — the ancestor of metadata and knowledge organization (Divisions 15, 18) [HISTORICAL]. Second, **cybernetics** (Wiener, 1948) framed information as control and feedback in systems — an explicitly pragmatic, effect-oriented view that influenced both engineering and cognitive science [HISTORICAL]. The field's pluralism is its strength: where physics seeks one quantity, information science cultivates a family of concepts matched to different questions [ESTABLISHED].

This history explains the discipline's distinctive vocabulary: "information" in information science means something closer to Floridi's "semantic content" than to Shannon's bit — it is inherently about meaning, use, and human context [ESTABLISHED].

## 7. Limitations and Open Problems

1. **No consensus formalism:** semantic information resists quantification; every proposed measure embeds contested philosophical commitments [CONTESTED].
2. **Truth-dependence problem:** requiring truth excludes fiction, fiction-like communication, and probabilistic claims [CONTESTED].
3. **Receiver-dependence:** pragmatic and cognitive information are inherently relative to a particular mind and situation — hard to standardize [ESTABLISHED].
4. **Measurement gap:** cognitive processes are inferred from behavior and self-report, both noisy [ESTABLISHED].
5. **AI-native semantics:** whether LLM "meaning" counts as semantic information is philosophically open [CONTESTED/HYPOTHESIS].

## 8. Conclusion / Synthesis

Information theory tells us how much; information science asks what it means, what it does, and what it changes. The semantic tradition formalizes meaning through possible-worlds and probability; the pragmatic tradition grounds it in action and relevance; the cognitive tradition measures it through behavior and mental models [ESTABLISHED]. None has produced Shannon's elegant formula — probably none can — but together they supply the conceptual toolkit that makes information a social, cultural, and cognitive resource rather than merely a physical quantity [ESTABLISHED]. For AIIS, this chapter bridges Division 14 with NLP (07), HCI (19), and knowledge management (18).

## Cross-References

- Chapter 66 (Information Foundations; AIIS-14-066) — defines information and previews these perspectives.
- Chapter 67 (Entropy and Source Coding; AIIS-14-067) — the syntactic/engineering layer.
- Chapter 68 (Channel Capacity and Rate-Distortion; AIIS-14-068) — the physical layer.
- Chapter 36 (Linguistic Foundations and NLP; AIIS-07-036) — semantics and pragmatics of language.
- Chapter 93 (Human-AI Interaction, Trust, Oversight; AIIS-19-093) — pragmatic effects of AI-mediated information.
- Chapter 118 (Emerging Information Science Directions; AIIS-24-118) — future semantic infrastructure.

## References / Further Reading

- Shannon, C. E. (1948). "A Mathematical Theory of Communication." *Bell System Technical Journal* 27(3,4).
- Bar-Hillel, Y. & Carnap, R. (1952). "An Outline of a Theory of Semantic Information." *Methodology*.
- Floridi, L. (2011). *The Philosophy of Information*. Oxford University Press.
- Dretske, F. (1981). *Knowledge and the Flow of Information*. MIT Press.
- Sperber, D. & Wilson, D. (1986). *Relevance: Communication and Cognition*. Harvard University Press.
- Austin, J. L. (1962). *How to Do Things with Words*. Oxford University Press.
- Searle, J. R. (1969). *Speech Acts*. Cambridge University Press.
- Case, D. O. & Given, L. M. (2016). *Looking for Information: A Survey of Research Needs, Investigations, and Questions* (3rd ed.). Libraries Unlimited.
- Kuhlthau, C. C. (1991). "Inside the Search Process: Information Seeking from the User's Perspective." *JASIS*.
- Pirolli, P. & Card, S. (1999). "Information Foraging." *Psychological Review* 106(4).
- Cowan, N. (2001). "The Magical Number 4 in Short-Term Memory." *Behavioral and Brain Sciences*.
- Norman, D. A. (1983). "Some Observations on Mental Models." In *Mental Models* (ed. Gentner & Stevens).
- Weick, K. E. (1995). *Sensemaking in Organizations*. Sage.
- Morris, C. W. (1938). "Foundations of the Theory of Signs." *International Encyclopedia of Unified Science*.
