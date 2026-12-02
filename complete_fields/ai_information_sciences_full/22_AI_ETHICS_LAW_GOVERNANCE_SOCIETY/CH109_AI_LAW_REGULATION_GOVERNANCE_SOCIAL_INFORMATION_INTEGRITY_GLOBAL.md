---
domain_id: AIIS-22-109
title: AI Law, Governance, Social Consequences, Information Integrity, and Global Dimensions
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [AI regulation, AI governance, EU AI Act, liability, social consequences, misinformation, disinformation, deepfakes, AI geopolitics, algorithmic accountability]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/22_AI_ETHICS_LAW_GOVERNANCE_SOCIETY/CH109_AI_LAW_REGULATION_GOVERNANCE_SOCIAL_INFORMATION_INTEGRITY_GLOBAL.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI Law, Governance, Social Consequences, Information Integrity, and Global Dimensions

## Abstract

This chapter covers five interconnected domains of AI's societal embedding: (1) **law and regulation** — liability frameworks, intellectual property, automated-decision rules, and the emerging statutory landscape exemplified by the EU AI Act; (2) **AI governance** — institutional structures, risk management, auditing, and accountability mechanisms inside organizations and states; (3) **social consequences** — effects on employment, inequality, education, and political life; (4) **information integrity** — misinformation, disinformation, synthetic media, and the provenance/verification problem; and (5) **global and geopolitical dimensions** — the AI race between the U.S. and China, sovereignty and dependency, standards competition, and cross-border data flows. Each section distinguishes established legal and empirical facts from contested projections. The chapter synthesizes Chapter 106's ethical foundations, Chapter 107's fairness analysis, and Chapter 108's privacy framework into the institutional layer where norms become enforceable rules and where AI's societal effects are governed or left to markets.

## Keywords

AI regulation, AI governance, EU AI Act, liability, social consequences, misinformation, disinformation, deepfakes, AI geopolitics, algorithmic accountability

## 1. AI Law and Regulation

### 1.1 Liability frameworks

AI liability is doctrinally unsettled [CONTESTED]. Traditional product-liability law assumes a fixed product whose defects can be identified at manufacture; ML systems learn, update, and behave probabilistically, complicating defect analysis [ESTABLISHED as a doctrinal problem]. Three approaches dominate: (a) *negligence* — did the developer/deployer exercise reasonable care? (b) *strict product liability* — was the product defective? (c) *professional malpractice* — did the deployer meet domain standards? Each allocates risk differently and none cleanly fits foundation models whose behavior emerges from training data [ESTABLISHED].

The EU AI Liability Directive proposal (withdrawn in 2025 in favor of revised product-liability rules) and national adaptations are converging on a *presumption of causation* approach for AI-related harm — shifting the burden of proof to defendants [EMERGING]. The revised EU Product Liability Directive (2024) extends strict liability to software including AI and introduces disclosure obligations for algorithmic evidence [ESTABLISHED]. U.S. law remains case-by-case, with courts applying existing negligence and product-liability doctrines to AI incidents [ESTABLISHED/CONTESTED].

### 1.2 Intellectual property and training data

The legality of training AI models on copyrighted works is the defining IP question of the 2020s [CONTESTED]. Three U.S. theories are in litigation: *fair use* (the dominant theory — arguing training is transformative, does not substitute for the original, and is essential to a new technological purpose; invoked in *Authors Guild v. Google* (2020) for book scanning and now tested in *Bartz v. Anthropic*, *Kadrey v. Meta*, *The New York Times v. OpenAI*); *license* (opt-in licensing markets); and *public domain* (training on non-copyrightable facts). The U.S. Copyright Office's 2023–2025 reports concluded that training may be fair use in some cases but that outputs infringing on copyrighted expression are not protected [EMERGING]. The EU approach is more restrictive: text-and-data-mining exceptions require rights-holder opt-outs, and the DSM Directive's TDM provisions differ for commercial vs. research use [ESTABLISHED]. Japan and Singapore have enacted explicit TDM exceptions [ESTABLISHED]. Global divergence here is a major source of regulatory fragmentation [CONTESTED as to ultimate resolution].

### 1.3 The EU AI Act and global regulatory landscape

The EU AI Act (Regulation (EU) 2024/1689, entered into force August 2024) is the most comprehensive AI statute [ESTABLISHED]. It adopts a *risk-based* approach: unacceptable-risk practices (social scoring, real-time biometric identification in public spaces except narrow exceptions, manipulative subliminal techniques) are prohibited; high-risk systems (employment, credit, law enforcement, critical infrastructure, education) face conformity-assessment, risk-management, data-governance, transparency, and human-oversight obligations; limited-risk systems (chatbots, deepfakes) face transparency duties; minimal-risk systems face none [ESTABLISHED]. Penalties reach €35M or 7% of global turnover [ESTABLISHED]. The Act's extraterritorial reach mirrors GDPR's Brussels Effect — firms worldwide must comply to access the EU market [ESTABLISHED/EMERGING].

Other jurisdictions: China has sectoral rules (algorithmic recommendation regulations 2022, deep synthesis rules 2023, generative-AI interim measures 2023) emphasizing state control and content governance [ESTABLISHED]; the U.S. relies on sectoral agency action (FTC enforcement, EEOC guidance, NIST AI RMF as voluntary framework) without comprehensive federal AI law [ESTABLISHED]; the UK favors principles-based, sectoral regulation [ESTABLISHED]; UNESCO's 2021 Recommendation provides soft-law global norms [ESTABLISHED]. Convergence on risk-based tiers is emerging; divergence on enforcement, rights, and state access persists [EMERGING].

## 2. AI Governance: Institutions, Risk Management, and Accountability

AI governance spans three levels [ESTABLISHED]: (a) *organizational* — how firms manage AI risk internally; (b) *sectoral/regulatory* — how states and agencies oversee deployment; (c) *international* — coordination across jurisdictions.

At the organizational level, the dominant framework is the NIST AI Risk Management Framework (AI RMF, 2023) — voluntary but increasingly adopted — structured around Govern, Map, Measure, and Manage functions [ESTABLISHED]. ISO/IEC 42001 (2023) provides an auditable AI management-system standard [ESTABLISHED]. Internal governance mechanisms include AI review boards, model registries, algorithmic impact assessments, and "red team" exercises [EMERGING]. The persistent failure mode is *ethics washing*: adopting governance language without operational authority — documented in critiques of corporate AI ethics boards that lack binding power [ESTABLISHED as critique; prevalence CONTESTED].

Sectoral governance varies: financial services (SR 11-7 model risk management extended to AI; EU DORA for ICT risk), healthcare (FDA's AI/ML-based device framework), and public procurement (EU AI Act procurement rules; U.S. OMB M-24-10 requiring federal agencies to inventory and govern AI use) [ESTABLISHED]. The common pattern: governance obligations attach to *deployment* more than *development*, creating a gap for foundation-model providers whose models are used in ways they cannot foresee [CONTESTED].

International governance is nascent: the OECD AI Principles (2019, updated 2024) provide shared normative baselines adopted by 46+ countries; the G7 Hiroshima Process International Code of Conduct (2023) and the Bletchley Declaration (2023) extend voluntary commitments; the UN AI Advisory Body and Global Digital Compact process (2024–2025) attempt broader multilateral frameworks [ESTABLISHED/EMERGING]. Binding international AI law remains absent [ESTABLISHED].

## 3. Social Consequences of AI

### 3.1 Labor markets and inequality

The employment impact is the most studied consequence and the most contested. Established findings: AI/automation has polarized labor — routine cognitive and manual tasks decline while demand for high-skill cognitive and interpersonal work rises; wage effects vary by sector and country; productivity gains have been modest relative to hype in aggregate statistics [ESTABLISHED/CONTESTED depending on measure]. Generative AI specifically threatens entry-level cognitive work (paralegal research, translation, junior coding, content creation) — a "hollowing out" pattern distinct from earlier automation waves [EMERGING]. Long-term projections range from negligible disruption to massive displacement; the honest assessment is deep uncertainty [CONTESTED]. Distributional effects compound existing inequalities — capital owners and skilled workers gain disproportionately [ESTABLISHED as a pattern; magnitude contested].

### 3.2 Education, media, and epistemic effects

AI tutoring systems show measurable learning gains in randomized trials (e.g., Khan Academy's Khanmigo, though independent evaluations are limited); adaptive learning platforms personalize pacing but risk tracking and surveillance of students [EMERGING]. In media, generative AI enables synthetic content at scale — cheapfake videos, AI-generated news, synthetic voices — degrading the information environment's trustworthiness (see §4). The epistemic consequence — a "liar's dividend" where real evidence can be dismissed as fake — is documented in political communication research [EMERGING]. Concentration of AI capability in a few firms raises concerns about who controls the infrastructure of knowledge production [CONTESTED].

### 3.3 Political life and democratic governance

AI-driven microtargeting, synthetic media in campaigns, and automated content moderation shape political discourse [EMERGING]. The Cambridge Analytica affair (2018) demonstrated psychographic targeting at scale — though its actual effectiveness is contested [CONTESTED]. Deepfakes of political figures have appeared in elections worldwide (Slovakia 2023, Argentina 2023, U.S. 2024) [ESTABLISHED as occurrences; effects CONTESTED]. Algorithmic amplification of outrage and misinformation is documented on major platforms [ESTABLISHED]; whether AI *causes* polarization or merely amplifies existing dynamics is contested [CONTESTED].

## 4. Information Integrity: Misinformation, Disinformation, and Synthetic Media

### 4.1 The information disorder taxonomy

Wardle & Derakhshan's (2017) framework distinguishes *misinformation* (unintentional falsehood), *disinformation* (deliberate fabrication), and *malinformation* (genuine information shared to harm) [ESTABLISHED]. AI transforms this landscape in three ways: (a) *generation* — LLMs produce fluent false content at scale, lowering the cost of disinformation campaigns; (b) *personalization* — recommender systems and generative agents tailor persuasion to individual vulnerabilities; (c) *detection asymmetry* — generative detection lags generation, and detectors themselves are unreliable and gameable [ESTABLISHED/EMERGING].

### 4.2 Synthetic media and deepfakes

Generative adversarial networks and diffusion models produce photorealistic video, audio, and images; "deepfake" detection is an active research area with limited reliability — current detectors achieve imperfect accuracy and degrade under adversarial compression and editing [ESTABLISHED]. The harms are documented: non-consensual intimate imagery (overwhelmingly targeting women), fraud (the 2019 CEO voice-clone scam cost ~$243,000; a 2024 Arup deepfake video fraud attempt sought ~$25M), election interference, and reputational attacks [HISTORICAL/ESTABLISHED]. Legal responses include criminal bans (UK Online Safety Act 2023, U.S. TAKE IT DOWN Act 2025) and platform labeling requirements; the EU AI Act mandates labeling of synthetic content [ESTABLISHED/EMERGING].

### 4.3 Provenance and the verification crisis

The proposed technical solution is *content provenance*: cryptographically signed metadata recording origin, edits, and chain of custody — the C2PA/Content Credentials standard (backed by Adobe, Microsoft, BBC, etc.) embeds signed provenance manifests in media files [EMERGING]. Complementary approaches: watermarking for AI-generated content (the SynthID and C2PA approaches), reverse-image search at scale, and AI-assisted fact-checking [EMERGING]. The structural problem: provenance systems only work if origins are trusted and the ecosystem adopts them; adversaries can strip or forge metadata; and provenance cannot verify *truth* — only *origin* and *modification history* [CONTESTED]. Information integrity is ultimately a socio-technical problem requiring media literacy, institutional trust, and platform governance alongside technical fixes [CONTESTED].

## 5. Global and Geopolitical Dimensions

### 5.1 The AI race and strategic competition

AI capability is a strategic asset; U.S.–China competition structures the global landscape [ESTABLISHED]. The U.S. leads in frontier foundation models and compute (NVIDIA dominance); China leads in deployment scale, talent pipeline, and state-directed investment ("New Generation AI Development Plan" 2017) [ESTABLISHED]. Export controls on advanced chips (U.S. October 2022, October 2023, December 2024 rules) attempt to slow China's frontier training while preserving commercial interests — effectiveness contested [ESTABLISHED as policy; CONTESTED as to efficacy]. China's response includes domestic chip development (Huawei Ascend, SMIC) and regulatory workarounds [ESTABLISHED/EMERGING].

### 5.2 Sovereignty, dependency, and the Global South

AI dependency creates new forms of technological sovereignty vulnerability: states dependent on foreign cloud infrastructure, models, and chip supply face strategic leverage risks [EMERGING]. The Global South faces asymmetric access — concentrated in a few firms and countries — risking a widening "AI divide" analogous to the digital divide [EMERGING/CONTESTED]. Initiatives like the African Union's AI strategy, India's AI mission, and UNESCO's capacity-building programs attempt to broaden participation [ESTABLISHED as initiatives; impact EMERGING]. Data sovereignty movements (data localization laws in Russia, China, India, Vietnam) conflict with cross-border model training and cloud economies [CONTESTED].

### 5.3 Standards, institutions, and norm competition

Technical standards (IEEE, ISO/IEC, ITU) and governance norms (OECD principles, G20 statements) are sites of geopolitical competition: whose values — privacy vs. security, openness vs. control, innovation vs. precaution — get embedded in global infrastructure [EMERGING]. The UN "Pact for the Future" (2024) and Global Digital Compact negotiations (2024–2025) are the current multilateral venues [EMERGING]. The open question is whether AI governance fragments into rival blocs (U.S.-aligned, China-aligned, EU-regulatory) or converges on shared baselines [CONTESTED]. Historical analogies — nuclear non-proliferation, ozone protection — suggest both cooperation and deadlock are possible [HYPOTHESIS].

## 6. Regulatory Strategies Compared

Jurisdictions have adopted four broad regulatory strategies for AI, often in combination [ESTABLISHED as a taxonomy]:

**Rules-based / command-and-control.** The EU AI Act's prohibited-practices list and high-risk conformity requirements exemplify this: ex ante rules specifying what may and may not be done. Strengths: clarity, enforceability, level playing field. Weaknesses: rules lag technology; compliance costs favor incumbents; risk-tier classification is contestable at the margin [CONTESTED].

**Principles-based / soft law.** The U.K.'s approach and the NIST AI RMF rely on high-level principles and organizational responsibility rather than detailed mandates. Strengths: flexibility, adaptability, lower compliance burden. Weaknesses: weak accountability; "principles without teeth" critique; difficult to enforce [CONTESTED].

**Rights-based.** GDPR-style regimes center individual rights (access, erasure, explanation, contestation) enforced through data-protection authorities. Strengths: empowers individuals; extraterritorial reach. Weaknesses: individual enforcement is resource-intensive; rights conflict; technical feasibility of rights (erasure from models) is uncertain [CONTESTED].

**Market-based / liability.** U.S.-style reliance on tort liability, intellectual-property law, and sectoral regulation allocates risk through courts rather than ex ante rules. Strengths: adaptability through case law; incentivizes care. Weaknesses: litigation costs and delay; uncertainty deters beneficial deployment; victims bear proof burdens [CONTESTED].

A fifth, emerging strategy is **sandboxes and adaptive regulation**: controlled regulatory environments where firms test systems under supervisory oversight (the U.K. FCA and ICO sandboxes; the EU AI Act's regulatory sandboxes provision) [EMERGING]. Whether these produce better outcomes than ex ante rules remains an open empirical question [HYPOTHESIS].

## 7. Enforcement, Liability in Practice, and the Compliance Industry

### 7.1 The enforcement gap

Regulation on paper differs from regulation in practice, and the AI enforcement gap is documented and substantial [ESTABLISHED]. The EU AI Act entered into force in August 2024 with phased application through 2027, but its enforcement machinery — the AI Office within the European Commission, national market-surveillance authorities, and the European Artificial Intelligence Board — was still being built as the first obligations took effect [ESTABLISHED]. The GDPR precedent is instructive: a decade after adoption, enforcement remains uneven, dominated by a handful of large cases (Meta's €1.2 billion Irish fine in 2023) while most violations go unaddressed [ESTABLISHED/HISTORICAL]. The structural problem is capacity: regulators lack the technical expertise, computational resources, and staffing to audit complex AI systems at scale [ESTABLISHED].

The U.S. enforcement landscape is more fragmented: the Federal Trade Commission has used its consumer-protection authority against AI companies (the 2024 settlement with Rite Aid over facial-recognition hiring tools; the ongoing investigation into OpenAI under the same authority); the Equal Employment Opportunity Commission has sued employers over algorithmic hiring discrimination; and state attorneys general have brought AI-related actions under consumer-protection statutes [ESTABLISHED]. The result is a patchwork where enforcement depends on which agency has jurisdiction, which statute applies, and whether a harmed individual or class can afford litigation [CONTESTED].

### 7.2 The emerging AI-compliance industry

Regulation has spawned a compliance industry whose scale is itself a policy variable [ESTABLISHED]. AI governance consultancies, model-risk-management platforms, algorithmic-audit firms, conformity-assessment bodies (notified bodies under the AI Act), and legal-tech tools for AI documentation collectively represent a multi-billion-dollar market [ESTABLISHED/EMERGING]. This creates both benefits — professionalized risk management, standardized documentation practices, diffusion of best practices — and concerns: compliance-theater risk (checkbox exercises that satisfy auditors without improving safety), barrier-to-entry effects that favor well-resourced incumbents over startups, and regulatory capture as compliance vendors develop revolving-door relationships with regulators [CONTESTED]. The ISO/IEC 42001 management-system standard and the NIST AI RMF have become de facto compliance frameworks, but their certification does not guarantee actual safety — a distinction regulators increasingly recognize [CONTESTED].

### 7.3 Liability doctrines in flux

The common-law liability doctrines applied to AI are straining in identifiable ways [CONTESTED]. Product liability assumes a product with fixed characteristics; foundation models change continuously through updates and user fine-tuning, complicating the "defect" analysis [CONTESTED]. Strict liability for abnormally dangerous activities maps poorly onto software whose dangers are probabilistic rather than inherent [CONTESTED]. Negligence requires a duty of care that is undefined for general-purpose AI deployed across unknowable contexts [CONTESTED]. The emerging doctrinal responses include: algorithmic accountability doctrines extending negligence to design and deployment choices; enterprise-liability theories holding organizations responsible for AI systems they deploy; and statutory safe harbors or liability caps designed to balance innovation incentives against victim compensation [EMERGING]. The EU AI Liability Directive (proposed 2022, still under negotiation) would ease plaintiffs' burden of proof in AI-harm cases — a direct attempt to address the evidentiary asymmetry [EMERGING/CONTESTED].

### 7.4 The professional-liability question

A distinctive problem arises when AI systems are used by licensed professionals — physicians, lawyers, accountants, engineers — whose professional-liability frameworks assume human judgment [CONTESTED]. If a physician follows an AI diagnostic recommendation that proves wrong, who is liable: the physician, the AI vendor, or both? [CONTESTED] Medical-board guidance increasingly treats AI as a tool whose use remains the physician's responsibility, but the practical reality of automation bias makes this attribution contestable [CONTESTED]. The parallel question arises in law (AI legal research tools), accounting (automated audit systems), and engineering (AI-assisted design) [EMERGING]. This connects to Chapter 110's medical-AI analysis and Chapter 114's safety-critical deployment discussion.

### 7.5 Regulatory sandboxes and experimental governance

The sandbox model — controlled environments where firms test AI under relaxed regulatory requirements in exchange for oversight and data sharing — has spread from fintech (U.K. FCA, 2016) to AI (U.K. ICO and DSIT; EU AI Act Article 57) [EMERGING]. The theoretical appeal is learning-by-doing: regulators observe real deployments, firms gain legal certainty, and both develop competence that ex ante rulemaking cannot provide [EMERGING]. The documented risks are regulatory capture (sandboxes becoming permanent loopholes), insufficient transparency (results rarely published), and selection bias (only well-resourced firms can afford sandbox participation) [CONTESTED]. Whether sandboxes produce better regulation than rules remains an empirical question the field has not yet answered [HYPOTHESIS].

### 7.6 The private-governance layer

A distinctive feature of AI governance is the extent to which private actors perform regulatory functions: platform content-moderation systems govern speech at scale beyond what any state could manage; cloud providers' acceptable-use policies constrain AI applications; foundation-model developers' safety policies function as private law for AI deployment [ESTABLISHED]. This private-governance layer raises accountability questions: private rules are not subject to administrative-law procedural requirements, are not uniformly transparent, and may conflict with public law [CONTESTED]. The EU Digital Services Act attempts to regulate this layer by imposing transparency and risk-assessment obligations on very large platforms; the U.S. approach relies more on antitrust and consumer-protection law [ESTABLISHED]. The deeper question — whether private governance can be made accountable without converting it into public regulation — is an open institutional-design problem [CONTESTED].

### 7.7 The global-governance architecture

The international dimension of AI governance remains the least developed: unlike nuclear non-proliferation or aviation safety, there is no binding global AI treaty, no international enforcement body, and no consensus on whether AI governance should be centralized (UN-style), fragmented (regional blocs), or polycentric (sectoral and voluntary) [CONTESTED]. The existing instruments — the Bletchley Declaration, the Hiroshima Code of Conduct, the EU AI Act's extraterritorial reach, U.S. export controls — represent partial and often conflicting governance architectures [ESTABLISHED]. The geopolitical dimension — U.S.–China competition, technological sovereignty, and the risk that governance fragmentation enables regulatory arbitrage — is treated in §5; here we note the enforcement implication: even well-designed rules fail if firms can relocate to permissive jurisdictions [CONTESTED].

### 7.8 The compliance-cost distribution problem

A final enforcement concern is the distribution of compliance costs: regulatory requirements that are proportionate for large technology companies may be prohibitive for startups and small deployers, creating a barrier-to-entry effect that entrenches incumbent market power [CONTESTED]. The EU AI Act's conformity-assessment requirements, documentation obligations, and post-market monitoring duties apply most heavily to high-risk systems — precisely the systems developed by well-resourced firms — while smaller players may avoid high-risk applications entirely rather than comply [CONTESTED]. The "regulatory moat" effect — where compliance costs function as a barrier that protects incumbents from competition — is a documented concern in financial regulation and likely applies to AI [CONTESTED]. The emerging response — regulatory sandboxes for startups, tiered compliance requirements based on firm size or system risk, and public funding for compliance infrastructure — attempts to mitigate this effect, but the optimal balance remains contested [EMERGING]. This connects to Chapter 111's SME-adoption analysis and Chapter 120's governance scenarios.

For the corpus reader, the enforcement and liability analysis in §7 reveals the gap between regulatory aspiration and operational reality: rules exist, but enforcement capacity, liability doctrines, and compliance infrastructures are still developing. The practical implication is that effective AI governance requires not just better rules but better *institutions* — regulators with technical capacity, courts with doctrinal clarity, and markets with accountability mechanisms [CONTESTED]. This connects to Chapter 106's ethical foundations and Chapter 120's long-term scenarios.

## 8. Conclusion and Synthesis

AI law and governance are in a formative, contested stage: doctrine is unsettled, enforcement is patchy, and geopolitical competition incentivizes regulatory arbitrage. The established facts are the legal instruments (GDPR, AI Act, sectoral rules) and the documented harms (discrimination, privacy violations, disinformation, labor displacement). The contested questions — liability allocation, copyright fair use, employment impact magnitude, information-integrity remedies, and global governance architecture — will be resolved by courts, markets, and geopolitics as much as by scholarship. This chapter connects upward to Chapter 106 (ethical foundations), sideways to Chapters 107–108 (fairness and privacy specifics), and forward to Chapters 116–120 (history, frontiers, and future scenarios).

## Cross-References

- Chapter 106 (Ethical Foundations of AI; AIIS-22-106) — normative foundations for law and governance
- Chapter 107 (Fairness and Algorithmic Discrimination; AIIS-22-107) — disparate impact doctrine and fairness regulation
- Chapter 108 (Privacy, Data Rights, and Personal Information Protection; AIIS-22-108) — GDPR, data protection, privacy-preserving tech
- Chapter 110 (Scientific AI and AI for Medicine and Health; AIIS-23-110) — high-stakes domain applications that law and governance must address
- Chapter 120 (Open Problems and Future Scenarios; AIIS-24-120) — governance under transformative AI scenarios

## References / Further Reading

- Regulation (EU) 2024/1689 (AI Act).
- Regulation (EU) 2016/679 (GDPR).
- NIST AI Risk Management Framework (2023).
- ISO/IEC 42001:2023 (AI management systems).
- UNESCO (2021). *Recommendation on the Ethics of AI*.
- OECD (2019; updated 2024). *OECD AI Principles*.
- G7 Hiroshima International Code of Conduct for Advanced AI Systems (2023).
- Bletchley Declaration (2023).
- Wardle, C. & Derakhshan, H. (2017). "Information Disorder." Council of Europe.
- Zuboff, S. (2019). *The Age of Surveillance Capitalism*.
- Crawford, K. (2021). *Atlas of AI*.
- Pasquale, F. (2015). *The Black Box Society*. Harvard University Press.
- Citron, D. & Pasquale, F. (2014). "The scored society." *Washington Law Review*.
- Metcalf, J. et al. (2021). "Algorithmic impact assessments." *AI & Society*.
- Ho, D. et al. (2024). "International AI safety report." U.K. AISI/DSIT.
- Stanford HAI AI Index reports (annual).
- C2PA technical specification (c2pa.org).
- Autor, D. (2015). "Why are there still so many jobs?" *Journal of Economic Perspectives*.
- Acemoglu, D. & Restrepo, P. (2019). "Automation and new tasks." *Journal of Economic Perspectives*.
- Eloundou, T. et al. (2024). "GPTs are GPTs." *Science*.
- Veale, M. & Zuiderveen Borgesius, F. (2021). "Demystifying the Draft EU Artificial Intelligence Act." *Computer Law & Security Review*.
- Kaminski, M. E. (2019). "Binary governance." *Southern California Law Review*.
- Citron, D. K. (2008). "Technological due process." *Washington University Law Review*.
- Administrative Conference of the United States (2020). "Automated decision-making" recommendations.
- Calo, R. (2017). "Is there a right to refuse automated decision-making?" *Columbia Science and Technology Law Review*.
- EDPB guidelines on automated individual decision-making under GDPR (WP251rev.01, 2018).
