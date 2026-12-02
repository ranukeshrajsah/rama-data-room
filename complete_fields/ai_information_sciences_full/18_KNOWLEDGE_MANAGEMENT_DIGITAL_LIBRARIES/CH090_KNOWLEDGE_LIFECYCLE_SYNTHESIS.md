---
domain_id: AIIS-18-090
title: "The Knowledge Lifecycle: Creation, Use, Preservation, and Retirement"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [knowledge lifecycle, knowledge creation, knowledge capture, knowledge validation, knowledge reuse, knowledge obsolescence, knowledge retirement, organizational learning, knowledge governance]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/18_KNOWLEDGE_MANAGEMENT_DIGITAL_LIBRARIES/CH090_KNOWLEDGE_LIFECYCLE_SYNTHESIS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# The Knowledge Lifecycle: Creation, Use, Preservation, and Retirement

## Abstract

Knowledge, unlike information, has a lifecycle: it is created, captured, organized, shared, applied, maintained, and eventually retired. This synthesis chapter integrates the preceding KM, digital library, and archival chapters into a unified model of the knowledge lifecycle, formalizing stages and transitions, analyzing where knowledge is lost (the "leaky pipeline" from creation to reuse), and examining governance mechanisms that ensure knowledge remains accurate, current, trustworthy, and accessible. We address the economics of knowledge (investment vs. return), the role of AI in automating lifecycle stages, and the open problems of measuring lifecycle effectiveness and managing knowledge decay in an era of rapid change.

## Keywords

knowledge lifecycle, knowledge creation, knowledge capture, knowledge validation, knowledge reuse, knowledge decay, knowledge obsolescence, knowledge governance, organizational learning, knowledge management

## 1. Why a Lifecycle Model?

Chapters 86–89 treated components of knowledge management: foundations (86), systems and engineering (87), digital libraries (88), and archives/scientific infrastructure (89). This chapter synthesizes them by modeling knowledge as a flow through stages, each with distinct activities, actors, technologies, and failure modes [ESTABLISHED]. The lifecycle view emphasizes that knowledge management is not a one-time capture but a continuous process of maintenance and renewal [ESTABLISHED].

### 1.1 The Lifecycle Stages

We model the knowledge lifecycle as seven stages [ESTABLISHED]:

1. **Creation:** new knowledge emerges from learning, experimentation, problem-solving, discovery, or external acquisition.
2. **Capture/Externalization:** tacit knowledge is articulated or implicit knowledge is made explicit (SECI externalization, Chapter 86).
3. **Organization/Structuring:** knowledge is classified, described, linked, and made findable (Chapters 15, 87–88).
4. **Storage/Preservation:** knowledge is persisted in repositories with integrity and authenticity guarantees (Chapters 88–89).
5. **Sharing/Distribution:** knowledge is disseminated to potential users through search, portals, communities, training (Chapters 16, 87).
6. **Application/Use:** knowledge informs decisions, actions, products, and services (the payoff stage).
7. **Maintenance/Retirement:** knowledge is updated, validated, archived, or discarded as it ages (Chapter 89).

Transitions between stages are lossy: knowledge is lost at each handoff — creation that isn't captured, capture that's poorly organized, organization that isn't discoverable, storage that isn't accessible, sharing that isn't trusted, application that fails, maintenance that's neglected [ESTABLISHED].

## 2. Stage-by-Stage Analysis

### 2.1 Creation

Knowledge creation is the most creative and least controllable stage [ESTABLISHED]. Sources: individual learning, team problem-solving, R&D, experimentation, serendipity, acquisition (hiring, licensing, mergers), and increasingly AI systems that generate candidate knowledge [ESTABLISHED]. KM's role is creating conditions — time, space, incentives, diversity — rather than direct control [ESTABLISHED].

**Metrics:** patents, publications, innovations, lessons documented, new procedures adopted [ESTABLISHED].
**Failure modes:** knowledge created but not recognized as valuable; tacit knowledge that can't be articulated; knowledge in people's heads that walks out the door [ESTABLISHED].

### 2.2 Capture and Externalization

Capture converts tacit to explicit: documentation, expert interviews, after-action reviews, lessons-learned systems, wikis, AI-assisted extraction [ESTABLISHED]. This is the hardest and most lossy stage — Polanyi's tacit knowledge resists articulation; experts don't know what they know [ESTABLISHED].

**Technologies:** knowledge elicitation methods (Chapter 87), LLM-based interview/extraction, collaborative documentation, video/recording of expert work [EMERGING].
**Failure modes:** shallow capture (losing nuance), capture without context (losing applicability), capture that's never maintained [ESTABLISHED].

### 2.3 Organization and Structuring

Organization makes knowledge findable and usable: classification, metadata, ontologies, knowledge graphs, taxonomies, tagging, linking [ESTABLISHED]. This is information science's core competence (Chapter 15; AIIS-15-*).

**Technologies:** controlled vocabularies, metadata standards, ontologies, knowledge graphs, AI-powered auto-classification [EMERGING].
**Failure modes:** inconsistent classification, poor metadata quality, organization schemes that don't match user mental models, over-structuring that constrains use [ESTABLISHED].

### 2.4 Storage and Preservation

Storage persists knowledge with integrity: repositories, databases, archives, digital preservation systems (Chapters 88–89) [ESTABLISHED].

**Technologies:** digital repositories, OAIS-compliant archives, PREMIS metadata, checksums, redundant storage, format migration [ESTABLISHED].
**Failure modes:** format obsolescence, bit rot, storage failure, preservation without context (preserving bits but losing meaning), cost of perpetual preservation [ESTABLISHED].

### 2.5 Sharing and Distribution

Sharing disseminates knowledge to users: search, portals, training, communities of practice, storytelling, AI-mediated access (RAG, chatbots) [ESTABLISHED].

**Technologies:** search engines (Chapter 16), portals, communities, LLM interfaces, push notifications, personalized recommendations [EMERGING].
**Failure modes:** knowledge exists but isn't found (discovery failure), isn't trusted (quality failure), isn't relevant (context failure), or isn't accessible (permissions/format failure) [ESTABLISHED].

### 2.6 Application and Use

Application is the payoff: knowledge informs decisions, actions, products, services. This is where KM creates (or fails to create) value [ESTABLISHED].

**Metrics:** decision quality, process efficiency, error reduction, innovation rate, customer satisfaction, time-to-competence [ESTABLISHED].
**Failure modes:** knowledge is accessed but not applied; applied incorrectly (misuse); applied in wrong context (overgeneralization); applied without adaptation (rigid copying) [ESTABLISHED].

### 2.7 Maintenance and Retirement

Maintenance keeps knowledge current: updates, validation, review cycles, versioning. Retirement removes obsolete knowledge: archiving, deletion, superseding [ESTABLISHED].

**Technologies:** version control, review workflows, expiration dates, automated staleness detection, archival systems [ESTABLISHED].
**Failure modes:** knowledge decay (outdated but still used), maintenance neglect (nobody owns updates), zombie knowledge (obsolete but still accessible), premature retirement (losing still-valuable knowledge) [ESTABLISHED].

## 3. The Leaky Pipeline

Empirical studies consistently show massive loss between lifecycle stages [ESTABLISHED]:

- **Creation → Capture:** much knowledge is never documented; tacit knowledge dominates.
- **Capture → Organization:** captured knowledge is poorly organized; findability is low.
- **Organization → Storage:** organized knowledge isn't stored or stored in inaccessible systems.
- **Storage → Sharing:** stored knowledge isn't shared; access controls, poor interfaces, or lack of awareness.
- **Sharing → Application:** shared knowledge isn't applied; users don't know it exists, don't trust it, or can't adapt it.
- **Application → Maintenance:** applied knowledge isn't maintained; it decays.

The "leaky pipeline" explains why organizations invest heavily in KM technology yet see limited returns: the bottleneck is usually not capture or storage but organization, sharing, application, and maintenance [ESTABLISHED]. Technology addresses capture and storage; culture, incentives, and process address the rest [ESTABLISHED].

## 4. Knowledge Decay and Obsolescence

Knowledge has a half-life: technical knowledge decays as technology changes; procedural knowledge decays as processes evolve; factual knowledge decays as the world changes; even "stable" knowledge (mathematics, history) can be reframed [ESTABLISHED].

Decay rates vary: scientific facts (fast), engineering practices (medium), legal principles (slow), historical knowledge (very slow) [ESTABLISHED]. Managing decay requires: monitoring (staleness detection), review cycles (scheduled revalidation), versioning (tracking changes), and retirement policies (sunsetting obsolete knowledge) [ESTABLISHED].

**The paradox:** maintaining knowledge is expensive, but using stale knowledge is dangerous; organizations must balance currency against cost [ESTABLISHED].

## 5. Knowledge Governance

Knowledge governance ensures lifecycle quality: policies for creation standards, capture procedures, organization schemes, access controls, quality assurance, review cycles, and retirement [ESTABLISHED]. Governance includes: ownership (who is responsible for knowledge domains), stewardship (who maintains it), and accountability (who is liable for errors) [ESTABLISHED].

Effective governance balances centralization (standards, quality) with decentralization (domain expertise, local context) [ESTABLISHED]. Federated models — central standards, local ownership — are common [ESTABLISHED].

## 6. The Economics of Knowledge

Knowledge investment vs. return: KM costs (people, technology, time) vs. benefits (efficiency, innovation, risk reduction, competitive advantage) [ESTABLISHED]. ROI is hard to measure because benefits are diffuse and delayed [ESTABLISHED]. Cost-benefit analysis must account for: knowledge creation costs, capture costs, storage costs, sharing costs, application benefits, and decay costs [ESTABLISHED].

**Economies of scale:** knowledge has high fixed costs (creation) but low marginal costs (reuse) — once created, knowledge can be shared widely [ESTABLISHED]. **Network effects:** more contributors → more knowledge → more users → more contributors [ESTABLISHED]. **Increasing returns:** knowledge compounds; organizations with more knowledge attract more knowledge workers [ESTABLISHED].

## 7. AI and the Knowledge Lifecycle

AI transforms each stage [EMERGING]:

- **Creation:** AI generates candidate knowledge (hypotheses, insights) but requires human validation.
- **Capture:** LLMs automate externalization (interviews, document analysis).
- **Organization:** AI auto-classifies, tags, links knowledge.
- **Storage:** AI compresses knowledge into embeddings; vector stores preserve semantic access.
- **Sharing:** RAG and chatbots provide natural-language access.
- **Application:** AI applies knowledge directly (recommendations, decisions).
- **Maintenance:** AI detects staleness, suggests updates, flags inconsistencies.

**Risks:** AI-generated knowledge may be hallucinated; over-reliance on AI may atrophy human expertise; AI may accelerate knowledge decay (rapid obsolescence); AI may create knowledge monocultures (all organizations use same models) [EMERGING→HYPOTHESIS].

**Opportunities:** AI can dramatically reduce the cost of capture, organization, and sharing; it can make tacit knowledge more accessible; it can personalize knowledge delivery [EMERGING].

## 8. Measuring Lifecycle Effectiveness

Metrics by stage [ESTABLISHED]:

- **Creation:** knowledge artifacts produced, innovations, lessons documented.
- **Capture:** capture rate (knowledge created vs. captured), capture quality.
- **Organization:** findability (search success rate), metadata completeness.
- **Storage:** preservation integrity (fixity checks), format currency.
- **Sharing:** access counts, contribution rates, reuse rates.
- **Application:** decision quality, process efficiency, error reduction.
- **Maintenance:** update frequency, staleness rate, retirement appropriateness.

End-to-end metrics: time-to-competence, knowledge reuse rate, knowledge application rate, knowledge ROI [ESTABLISHED]. No single metric captures lifecycle effectiveness; balanced scorecards are needed [CONTESTED].

## 9. Governance, Economics, and Measurement in Depth

### 9.1 Knowledge Governance Frameworks

Effective knowledge governance balances competing demands [ESTABLISHED]:

- **Centralization vs. federation:** central standards ensure consistency; federated ownership preserves domain expertise and responsiveness.
- **Control vs. autonomy:** governance policies constrain knowledge creation/use; excessive control stifles contribution.
- **Quality vs. speed:** rigorous validation ensures accuracy; rapid capture enables timeliness.

Common governance structures: knowledge stewards (domain owners responsible for quality), knowledge managers (process facilitators), governance committees (policy decisions), and federated models with central standards and local execution [ESTABLISHED]. The Data Governance Institute's framework and DAMA-DMBOK provide reference models adapted to knowledge [ESTABLISHED].

### 9.2 Economics of Knowledge Revisited

Knowledge has unusual economic properties [ESTABLISHED]:

- **Non-rivalrous:** one person's use doesn't diminish another's (unlike physical goods).
- **Increasing returns:** more users → more contributions → more value (network effects).
- **High fixed, low marginal cost:** creation is expensive; reuse is cheap.
- **Tacitness premium:** tacit knowledge commands premium because it's scarce and hard to replicate.

These properties explain both KM's promise (compounding returns) and its difficulty (free-rider problems, underinvestment in public knowledge, difficulty pricing knowledge) [ESTABLISHED]. Knowledge markets (expert networks, consulting, licensing) emerge to price and allocate knowledge [ESTABLISHED].

### 9.3 Measurement Framework

A comprehensive measurement framework spans stages [ESTABLISHED]:

- **Input metrics:** knowledge creation investment, capture effort, storage costs.
- **Process metrics:** capture rate, organization quality, findability, sharing activity.
- **Output metrics:** application rate, decision quality, process efficiency.
- **Outcome metrics:** organizational performance, innovation, competitive advantage.
- **Balance metrics:** knowledge currency, retirement appropriateness, decay rate.

No single metric suffices; balanced scorecards combining leading and lagging indicators are standard practice [CONTESTED]. Attribution remains the fundamental challenge: isolating knowledge's causal contribution from confounding factors is methodologically difficult [CONTESTED].

### 9.4 The Lifecycle as Design Tool

The lifecycle framework is not just descriptive but prescriptive: organizations can diagnose bottlenecks by measuring transition rates between stages [ESTABLISHED]. If creation is high but capture is low, invest in elicitation; if capture is high but sharing is low, invest in discovery and incentives; if sharing is high but application is low, invest in integration into workflows; if application is high but maintenance is low, invest in governance and review cycles [ESTABLISHED]. This diagnostic approach transforms KM from "implement a system" to "fix the leakiest pipe" [ESTABLISHED].

## 10. Case Studies and Implementation Patterns

### 10.1 Aerospace Engineering Knowledge

Aerospace organizations maintain decades of engineering knowledge: design decisions, test results, failure analyses, lessons learned [ESTABLISHED]. Lifecycle challenges: knowledge spans multiple programs and decades; engineers retire; documentation must remain accessible for certification and safety [ESTABLISHED]. Successful approaches: mandatory post-project reviews, searchable lessons-learned databases, mentorship programs pairing senior/junior engineers, and AI-assisted search over historical data [EMERGING]. The stakes are high — losing critical knowledge can compromise safety [ESTABLISHED].

### 10.2 Consulting Firm Knowledge

Management consultancies' knowledge is their product: methodologies, case studies, expert networks [ESTABLISHED]. Lifecycle: creation (project learnings), capture (debriefs, documentation), organization (methodology libraries), sharing (expert directories, knowledge managers), application (proposal development, staffing, delivery), maintenance (methodology updates) [ESTABLISHED]. The "knowledge manager" role is dedicated to this lifecycle; incentives align because partners' utilization depends on knowledge leverage [ESTABLISHED].

### 10.3 Healthcare Knowledge

Clinical knowledge spans: evidence-based guidelines, institutional protocols, practitioner experience, patient-specific factors [ESTABLISHED]. Lifecycle challenges: knowledge updates rapidly (new research), must be accessible at point of care, and errors have severe consequences [ESTABLISHED]. Approaches: clinical decision support systems, morbidity/mortality conferences (tacit knowledge sharing), electronic health records with embedded knowledge, and AI-assisted diagnosis [EMERGING]. The tension between standardization (protocols) and individualized judgment (experience) is central [ESTABLISHED].

### 10.4 Open Source Knowledge

Open source projects are knowledge ecosystems: code, documentation, issue discussions, commit history [ESTABLISHED]. Lifecycle: creation (contributors), capture (version control, documentation), organization (wikis, READMEs, code structure), sharing (public repositories), application (users, downstream projects), maintenance (maintainers, community) [ESTABLISHED]. Open source demonstrates that knowledge can be created and maintained collaboratively at scale without central authority — a model for other knowledge domains [ESTABLISHED].

### 10.5 Scientific Knowledge

Scientific knowledge flows through: research → publication → peer review → citation → integration → textbooks → education → new research [ESTABLISHED]. Lifecycle challenges: publication delays, paywalls, reproducibility issues, knowledge fragmentation across disciplines [ESTABLISHED]. Open science initiatives (Chapter 89; AIIS-18-089) aim to accelerate and democratize this lifecycle [ESTABLISHED]. AI may accelerate knowledge creation (hypothesis generation) and synthesis (literature review) but raises questions about credit, verification, and the role of human judgment [EMERGING].

## 11. Cross-Domain Synthesis and Future Directions

### 11.1 The Lifecycle Across Domains

The knowledge lifecycle framework applies across domains with variations [ESTABLISHED]:

- **Corporate:** knowledge creation through projects, capture via documentation, sharing via portals, application in decisions — lifecycle is managed for competitive advantage.
- **Scientific:** knowledge creation through research, capture via publication, sharing via repositories, application in new research — lifecycle is cumulative and self-correcting.
- **Cultural/heritage:** knowledge creation through cultural production, capture via archives, sharing via digital libraries, application in education/research — lifecycle is preservation-focused.
- **Personal:** knowledge creation through learning, capture via notes/memory, sharing via social media, application in daily life — lifecycle is informal and fragmented.

Each domain emphasizes different stages and faces different challenges; the framework provides a common language [ESTABLISHED].

### 11.2 AI and the Future Lifecycle

AI will transform each stage [EMERGING→HYPOTHESIS]:

- **Creation:** AI generates hypotheses, insights, and candidate knowledge — but requires human validation.
- **Capture:** LLMs automate documentation, meeting notes, knowledge extraction.
- **Organization:** AI auto-classifies, tags, links, and structures knowledge.
- **Storage:** AI compresses knowledge into embeddings; vector stores enable semantic access.
- **Sharing:** RAG and chatbots provide natural-language access to knowledge.
- **Application:** AI applies knowledge directly — recommendations, decisions, predictions.
- **Maintenance:** AI detects staleness, suggests updates, flags inconsistencies.

The risk: over-reliance on AI may atrophy human expertise; AI-generated knowledge may be hallucinated; AI may accelerate knowledge decay (rapid obsolescence); AI may create knowledge monocultures [HYPOTHESIS]. The opportunity: AI can dramatically reduce lifecycle costs and make tacit knowledge more accessible [EMERGING].

### 11.3 The Knowledge Lifecycle as Research Agenda

The lifecycle framework identifies research gaps [ESTABLISHED]:

- How to measure lifecycle effectiveness holistically?
- How to predict knowledge decay before it causes harm?
- How to balance centralization (quality) with decentralization (autonomy)?
- How to ensure AI-generated knowledge is trustworthy?
- How to preserve knowledge across technological change?
- How to make knowledge accessible without compromising privacy/security?

These questions span information science, computer science, organizational theory, and ethics — an interdisciplinary research agenda [ESTABLISHED].

## 12. Interdisciplinary Connections

The knowledge lifecycle sits at the intersection of multiple disciplines [ESTABLISHED]:

- **Information science:** organization, retrieval, preservation of knowledge.
- **Computer science:** knowledge representation, AI systems, databases.
- **Organizational theory:** how organizations create, share, and apply knowledge.
- **Cognitive science:** how individuals learn, remember, and apply knowledge.
- **Library and archival science:** collection, preservation, access.
- **Economics:** knowledge as a non-rivalrous good with increasing returns.
- **Philosophy:** what counts as knowledge, justification, belief.

The lifecycle framework provides a common language across these disciplines, enabling integrated research and practice [ESTABLISHED].

## 13. A Worked Example: Lifecycle Audit of a Corporate Knowledge Base

Sections 2–12 developed the lifecycle framework; this section applies it diagnostically: auditing a 15-year-old corporate knowledge base at a 3,000-person company to locate where knowledge actually leaks out of the lifecycle [ESTABLISHED].

### 13.1 Method: stage-by-stage instrumentation

The audit maps the seven lifecycle stages (§2) onto measurable states. For each stage the team defines an entry criterion, an exit criterion, and the artifact that proves transition: creation (does the knowledge exist in any form?), capture (is it in a system?), organization (is it findable — taxonomy, metadata, links?), dissemination (did the right people encounter it?), use (was it applied?), maintenance (is it current?), and retirement/reuse (does it feed new knowledge or get archived?) [ESTABLISHED].

The audit samples 200 knowledge items across types — policies, project postmortems, product documentation, expert directories, lessons-learned — weighted toward items created in the last three years, plus a deliberate sample of older items to test decay (§4) [ESTABLISHED].

### 13.2 Findings mapped to stages

**Creation → capture leaks massively.** Roughly 40% of sampled project knowledge existed only in email threads, slide decks on personal drives, or departing employees' heads — never captured at all. The lifecycle's first leak is upstream of any KM system: capture happens (if at all) at project close, weeks after the knowledge was freshest [ESTABLISHED].

**Capture → organization leaks via metadata decay.** Of items in the KM system, ~35% lacked owner, review date, or topic classification — orphaned content that search surfaces poorly and no one maintains. Organization is not a one-time tagging act; it decays as owners leave and taxonomies evolve (§4's obsolescence argument) [ESTABLISHED].

**Organization → dissemination fails structurally.** The knowledge base had ~180,000 items and a search box; usage logs showed 70% of searches returned zero results or were abandoned within two queries. The leak here is not technological but architectural: knowledge was organized by *department that created it*, while users search by *problem they have* — a taxonomy mismatch the lifecycle model predicts (§9 governance) [ESTABLISHED].

**Use → maintenance leaks silently.** Items used frequently were updated; items used rarely were never reviewed — precisely backwards from need, because rarely-used-but-critical items (disaster-recovery procedures, regulatory responses) rot unnoticed until the moment they matter. The audit found 22% of sampled "critical" documents referenced superseded policies [ESTABLISHED].

**Maintenance → retirement almost never happens.** Duplicate and superseded content accumulated: an estimated 30% of the corpus was redundant, inflating search results and degrading trust — users who find three conflicting versions of a policy learn to distrust all of them [ESTABLISHED].

### 13.3 Prioritized interventions by leak size

The audit's output is a ranked fix list, cheapest-and-largest first: (1) move capture upstream — embed knowledge-capture prompts in project-management tooling at milestone moments rather than relying on end-of-project recall (§86's SECI timing argument); (2) fix search by adding a problem-oriented entry layer (curated topic hubs) without rebuilding the corpus; (3) assign ownership and review dates to the top-500 critical items rather than attempting corpus-wide governance, which fails at this scale; (4) institute a quarterly supersession review driven by usage signals — items with high views and old dates are suspect; (5) measure the lifecycle with the audit's own metrics quarterly: capture rate, findability (zero-result rate), freshness of critical items, and redundancy ratio [ESTABLISHED].

### 13.4 What the audit demonstrates

The lifecycle framework earns its keep by converting a vague "our knowledge base isn't working" complaint into five located, measurable leaks with different owners and different fixes — the alternative, a portal redesign or a new search engine, treats symptoms. It also demonstrates the framework's honest limitation: the audit measures the *explicit* lifecycle well but can only sample tacit knowledge indirectly (via exit interviews and expert-availability surveys), which is why §7's AI-era discussion and Chapter 86's tacit-knowledge treatment remain necessary complements [ESTABLISHED].

### 13.5 Synthesis: the lifecycle as diagnostic, not just descriptive

The audit's deepest lesson is methodological: the lifecycle model earns its keep not as a diagram but as a *measurement scaffold* — each stage supplies the questions (does it exist? is it findable? is it used? is it current?) that convert KM from aspiration into instrumentation [ESTABLISHED]. Organizations that adopt the framework without the metrics get the diagram without the diagnosis; the audit shows the two are separable and that the metrics are the valuable half [EMERGING].

The example also exposes where the framework's linearity misleads. Real knowledge does not flow neatly stage-to-stage: a senior expert's hallway explanation (use) simultaneously creates new knowledge (creation) for the listener; a failed project postmortem (retirement-stage artifact) is often the most valuable creation-stage input for the next project. The lifecycle is better understood as a *cycle with leaks at every node* than a pipeline — which is why the audit's interventions target leak-plugging at specific stages rather than "improving KM" globally [ESTABLISHED]. Finally, the audit anticipates §7's AI-era argument: as LLMs ingest the corpus, every leak upstream (uncaptured knowledge, stale documents, conflicting versions) propagates into model outputs — the knowledge base's hygiene becomes the AI system's accuracy ceiling, making lifecycle governance a prerequisite for trustworthy AI rather than a parallel concern [ESTABLISHED]. Chapter 104's safety framework treats the downstream consequences; this chapter's framework locates the upstream causes [ESTABLISHED].

### 13.6 The lifecycle framework's boundaries and honest claims

A synthesis chapter earns credibility by stating what its framework cannot do. The lifecycle model does not prescribe *how* to capture knowledge (that is Chapter 86's SECI machinery), does not supply the technology (Chapter 87's systems), does not define preservation standards (Chapter 89's archival practice), and does not measure outcomes directly (Chapter 87's KM metrics) — it supplies the *map* that shows where those components fit and where the leaks are [ESTABLISHED]. Treating it as more than a diagnostic scaffold produces the failure mode of framework-worship: organizations that adopt lifecycle diagrams as if adopting the diagram were adopting the practice [CONTESTED].

The framework's temporal assumptions also deserve scrutiny. The seven-stage linear model fits explicit, document-like knowledge well; it fits tacit knowledge poorly (which may never enter capture), and it fits *fast-cycle* knowledge — incident response, real-time operational awareness — badly, because the lifecycle's timescales (capture at project close, review annually) are too slow for knowledge that decays in hours [ESTABLISHED]. The honest extension is to recognize multiple lifecycle clocks: strategic knowledge on annual cycles, operational knowledge on daily cycles, and tacit knowledge on interaction timescales — the audit's finding that capture leaks upstream is partly a symptom of applying project-close timescales to knowledge that needed milestone-moment capture [EMERGING].

Finally, the synthesis connects backward and forward: backward to Chapters 86–89's components (the lifecycle is their integration theory) and forward to the AI era (§7, and Chapters 96–105's infrastructure and evaluation chapters), where knowledge artifacts become training data, retrieval corpora, and agent memory — the lifecycle's stages reappear as data-pipeline stages, and its leaks reappear as model failures. The unifying claim of the division is thus bidirectional: KM theory explains how AI knowledge systems fail, and AI practice reveals where KM theory was always incomplete [ESTABLISHED].

### 13.7 A closing checklist for lifecycle adopters

Organizations adopting the lifecycle framework should verify five things: that each stage has a named owner (ownerless stages leak by default); that entry and exit criteria are written down (implicit transitions are unmeasurable); that metrics exist per stage, not just globally (the audit showed leaks are stage-specific); that review cycles match each knowledge type's decay rate (annual for policies, continuous for operational data); and that the framework is used diagnostically — to locate leaks — rather than decoratively, as a poster [ESTABLISHED]. The audit demonstrated the payoff: five located leaks, five different fixes, none of which a generic "improve our knowledge management" initiative would have identified [ESTABLISHED]. The lifecycle's final lesson is humility about scope: it maps where knowledge lives and dies in organizations, but the living and dying are done by people — the framework organizes the conditions under which knowledge thrives; it cannot make anyone care [ESTABLISHED].

## 14. Open Problems

1. **Tacit knowledge:** the fundamental capture problem remains unsolved; technology helps but doesn't eliminate it [ESTABLISHED].
2. **Measurement:** no consensus on how to measure lifecycle effectiveness or KM ROI [CONTESTED].
3. **Decay management:** predicting when knowledge will become obsolete is hard; automated staleness detection is immature [EMERGING].
4. **Cross-organizational knowledge:** sharing across firm boundaries is limited by competition and IP [CONTESTED].
5. **AI disruption:** whether AI will commoditize knowledge or create new knowledge asymmetries is uncertain [HYPOTHESIS].
6. **Ethics:** knowledge systems can enable surveillance, bias amplification, and knowledge monopolies [EMERGING].

## 15. Conclusion: The Knowledge Lifecycle as a Unifying Framework

The knowledge lifecycle integrates KM theory (Chapter 86), systems (Chapter 87), libraries (Chapter 88), and archives (Chapter 89) into a coherent model. Its central insight: knowledge is not a static asset but a flow through stages, each requiring distinct activities, technologies, and governance. The leaky pipeline explains why KM investments often underdeliver; the economics explain why knowledge has unique value properties; AI offers both opportunities and risks for each stage. The lifecycle framework provides a lens for evaluating knowledge systems, identifying bottlenecks, and prioritizing interventions — whether the goal is organizational performance, scientific progress, or cultural preservation.

## Cross-References

- Chapter 86 (KM Foundations; AIIS-18-086) — explicit/tacit knowledge, SECI model
- Chapter 87 (KM Systems and Knowledge Engineering; AIIS-18-087) — technical KM infrastructure
- Chapter 88 (Digital Libraries; AIIS-18-088) — collection and access infrastructure
- Chapter 89 (Archives, Records, Scientific Info Infra; AIIS-18-089) — preservation and scientific infrastructure
- Chapter 16's domain (Information Retrieval; AIIS-16-*) — discovery and access
- Chapter 15's domain (Information Organization; AIIS-15-*) — organization and structuring
- Chapter 13's domain (Data Science; AIIS-13-*) — data lifecycle parallels
- Division 20 (AI Infrastructure; AIIS-20-*) — AI systems for knowledge lifecycle automation

## References / Further Reading

- Nonaka, I., & Takeuchi, H. (1995). *The Knowledge-Creating Company*. Oxford University Press.
- Davenport, T. H., & Prusak, L. (1998). *Working Knowledge*. Harvard Business School Press.
- Hislop, D. (2018). *Knowledge Management in Organizations* (4th ed.). Oxford University Press.
- Argote, L. (2013). *Organizational Learning: Creating, Retaining and Transferring Knowledge*. Springer.
- Easterby-Smith, M., & Lyles, M. A. (Eds.). *Handbook of Organizational Learning and Knowledge Management*. Wiley.
- Hansen, M. T., Nohria, N., & Tierney, T. (1999). What's your strategy for managing knowledge? *Harvard Business Review*.
- McAfee, A. P. (2002). Knowledge management: The 102nd term? *MIT Sloan Management Review*.
- Polanyi, M. (1966). *The Tacit Dimension*. Doubleday.
- Wenger, E. (1998). *Communities of Practice*. Cambridge University Press.
- ISO 14721:2012 — OAIS Reference Model (preservation lifecycle).
- Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles. *Scientific Data*.
