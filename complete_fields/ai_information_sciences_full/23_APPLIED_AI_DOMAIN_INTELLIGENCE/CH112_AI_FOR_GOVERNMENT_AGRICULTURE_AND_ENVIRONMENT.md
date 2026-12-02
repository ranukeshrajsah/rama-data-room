---
domain_id: AIIS-23-112
title: AI for Government, Agriculture, and Environment — Public Services, Food Systems, and Planetary Stewardship
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [government AI, public sector AI, precision agriculture, climate AI, environmental monitoring, disaster response, smart cities, digital government]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/23_APPLIED_AI_DOMAIN_INTELLIGENCE/CH112_AI_FOR_GOVERNMENT_AGRICULTURE_AND_ENVIRONMENT.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI for Government, Agriculture, and Environment — Public Services, Food Systems, and Planetary Stewardship

## Abstract

This chapter covers three application domains where AI intersects with public goods and planetary systems: **government and public sector** (automation of administrative services, decision support for policy, benefits eligibility, urban planning, and digital government infrastructure), **agriculture** (precision farming, crop monitoring, pest prediction, soil analysis, and supply-chain optimization), and **environment** (climate modeling, biodiversity monitoring, disaster response, resource management, and environmental compliance). These domains share a distinctive profile: they serve collective rather than individual ends, operate under public accountability rather than market discipline, and face acute equity and legitimacy constraints [ESTABLISHED]. Government AI promises efficiency and better services but carries documented risks of automation bias in benefits decisions, surveillance overreach, and opaque algorithmic administration (the Dutch childcare scandal is a canonical case) [ESTABLISHED]. Agriculture AI delivers measurable productivity gains but concentrates benefits among large-scale farmers with capital for sensors and data infrastructure, widening rural inequality [ESTABLISHED/CONTESTED]. Environmental AI is among the most consequential applications — climate models, deforestation detection, species monitoring — but faces challenges of data scarcity, model uncertainty, and the gap between prediction and policy action [ESTABLISHED/EMERGING]. We examine the state of deployment, evidence of impact, and governance challenges, connecting to Chapters 107–109 (fairness, privacy, regulation), 110 (scientific AI), and 120 (open problems).

## Keywords

government AI, public sector AI, precision agriculture, climate AI, environmental monitoring, disaster response, smart cities, digital government

## 1. Introduction: AI for Public Goods

Unlike business AI (Chapter 111) which optimizes private returns, the domains in this chapter optimize *public* outcomes: equitable service delivery, food security, environmental sustainability, disaster resilience [ESTABLISHED]. This changes the evaluation criteria fundamentally. A fraud-detection model that saves money but wrongly denies benefits to eligible citizens is a failure in public-sector terms even if profitable in business terms; a crop-yield model that helps industrial farms but excludes smallholders may increase aggregate output while worsening food security [CONTESTED].

The governance context also differs: public-sector AI is subject to democratic accountability, administrative law, procurement rules, and constitutional constraints that private deployment largely escapes [ESTABLISHED]. The "automation of the state" — replacing human bureaucratic judgment with algorithmic decision-making — raises distinctive legitimacy questions: Can citizens contest algorithmic decisions? Are affected communities consulted? Who is accountable when the algorithm errs? [ESTABLISHED/CONTESTED]. This chapter surveys each domain in turn.

## 2. AI for Government and the Public Sector

### 2.1 Administrative automation and digital government

Governments deploy AI across the administrative stack: document processing (visa applications, tax filings, permit applications), citizen-service chatbots, records management, translation, and fraud detection in benefits programs [ESTABLISHED]. Estonia's e-government, India's Digital India and Aadhaar-linked services, and the UK's GOV.UK platform represent different models of digital government; AI adds predictive and generative layers on top of digitized infrastructure [ESTABLISHED/EMERGING].

The efficiency gains are real but modest relative to hype: AI chatbots reduce call-center volume; document AI accelerates processing; predictive analytics flag high-risk cases for human review [ESTABLISHED]. The risks are documented: the Dutch childcare-benefits algorithm falsely accused ~26,000 parents of fraud (2013–2019), leading to government resignations in 2021 [HISTORICAL/ESTABLISHED]; Australia's Robodebt scheme (2015–2019) automated debt recovery using flawed income-averaging and was ruled unlawful by the Federal Court in 2019, with a $1.8B settlement [HISTORICAL/ESTABLISHED]. These cases establish that algorithmic administration without adequate human oversight, contestability, and appeal mechanisms produces systematic injustice [ESTABLISHED].

### 2.2 Policy decision support and evidence synthesis

AI assists policy analysis through: evidence synthesis (automated literature review, meta-analysis assistance), policy impact modeling, stakeholder sentiment analysis, and scenario planning [EMERGING]. The UK Government's "Policy Lab" and Singapore's Smart Nation initiative experiment with AI-augmented policy design [ESTABLISHED as initiatives]. The methodological challenge is that policy questions are rarely reducible to prediction — they involve value trade-offs, distributional effects, and political feasibility that models cannot resolve [CONTESTED].

### 2.3 Urban planning and smart cities

AI in urban governance includes: traffic prediction and signal optimization, building-code compliance checking, infrastructure monitoring (bridge, road, utility sensors), urban heat-island mapping, and participatory planning tools [ESTABLISHED]. Predictive policing — using crime forecasts to allocate patrols — is the most controversial application, documented to produce feedback loops that amplify surveillance in already-policed neighborhoods [ESTABLISHED/CONTESTED]. The smart-city literature warns of "surveillance creep" — infrastructure deployed for efficiency enabling pervasive monitoring [CONTESTED].

### 2.4 Public procurement and AI governance in government

Governments are major AI purchasers; procurement rules increasingly require algorithmic impact assessments, bias audits, and transparency documentation for public-sector AI [ESTABLISHED/EMERGING]. The U.S. OMB M-24-10 memorandum requires federal agencies to inventory AI use, conduct impact assessments for rights-impacting systems, and maintain public AI use-case inventories [ESTABLISHED]. The EU AI Act applies to public-sector deployments with additional obligations [ESTABLISHED].

## 3. AI for Agriculture

### 3.1 Precision agriculture

Precision agriculture uses sensors, drones, satellite imagery, and IoT to optimize inputs (water, fertilizer, pesticides) at sub-field resolution [ESTABLISHED]. Computer vision detects crop diseases and pests from drone/satellite imagery; soil sensors enable variable-rate application; autonomous tractors and harvesters perform precision operations [ESTABLISHED]. Yield-prediction models combine weather, soil, and remote-sensing data to forecast harvests — improving food security and commodity-market stability [ESTABLISHED].

The evidence base shows measurable benefits: reduced input costs, improved yields, lower environmental impact from precision pesticide/herbicide application [ESTABLISHED]. However, adoption is highly unequal: precision agriculture requires capital investment (sensors, drones, connectivity, data infrastructure) that excludes smallholder farmers — the majority of farmers in developing countries — widening the agricultural productivity gap [ESTABLISHED/CONTESTED].

### 3.2 Climate-smart agriculture and resilience

AI supports climate adaptation through: drought and flood prediction, pest-outbreak forecasting under changing climate, crop-variety recommendation for climate resilience, and carbon-sequestration monitoring [EMERGING]. Digital advisory services (e.g., Plantwise, Digital Green) deliver AI-generated agronomic advice to smallholders via mobile phones in low-connectivity contexts [ESTABLISHED/EMERGING].

### 3.4 AI for smallholder farmers and financial inclusion

A critical equity challenge is extending AI benefits to smallholder farmers — who produce a large share of food in developing countries but lack capital for sensors, connectivity, and data infrastructure [ESTABLISHED]. Emerging approaches: **digital advisory services** (mobile-based AI agronomy advice), **alternative credit scoring** (using mobile-phone data for loan eligibility), **pay-as-you-go sensor models** (shared equipment), and **public-private partnerships** for data infrastructure [EMERGING]. The evidence on impact is mixed: some programs show yield improvements; others show limited adoption due to trust, literacy, and connectivity barriers [CONTESTED].

### 3.5 Food systems and supply chains

AI optimizes food supply chains: demand forecasting reduces waste; quality inspection via computer vision grades produce; blockchain-AI hybrids trace provenance [ESTABLISHED/EMERGING]. Food waste — ~30% of global food production lost or wasted — is a major sustainability target where AI prediction could yield significant benefits [ESTABLISHED].

## 4. AI for Environment and Climate

### 4.1 Climate modeling and prediction

AI is transforming climate science: neural-network emulators now approximate computationally expensive climate models at orders-of-magnitude speedup (e.g., NeuralGCM, Google's GraphCast for weather); AI downscaling produces high-resolution regional climate projections; and AI improves subgrid parameterizations in physics-based models [ESTABLISHED/EMERGING]. The IPCC's assessment process increasingly incorporates ML-augmented modeling [ESTABLISHED]. Critical limitation: emulators learn from existing models and inherit their biases; they do not discover new physics — extrapolation to unprecedented climate states remains uncertain [CONTESTED].

### 4.2 Environmental monitoring and conservation

AI enables large-scale environmental monitoring: satellite imagery analysis for deforestation detection (Global Forest Watch, WWF's listening project), wildlife monitoring via camera traps and acoustic sensors, poaching prediction, and pollution tracking [ESTABLISHED]. Conservation AI faces challenges: species data is sparse and biased toward charismatic megafauna; models trained on limited data generalize poorly across ecosystems [EMERGING].

### 4.3 Disaster response and resilience

AI supports disaster management: flood and wildfire prediction, damage assessment from satellite imagery, resource allocation optimization, and early-warning systems [ESTABLISHED]. The 2023 Hawaii wildfire and 2023 Libya floods exposed gaps in warning-system integration and last-mile communication — AI models performed reasonably but institutional response failed [ESTABLISHED as case evidence]. The "last mile" problem — getting predictions to affected populations — is as much a governance as a technical challenge [ESTABLISHED].

### 4.4 Environmental compliance and resource management

AI monitors regulatory compliance (emissions tracking, illegal logging detection, water-quality prediction) and optimizes resource allocation (energy grids, water distribution) [ESTABLISHED]. Smart-grid AI balances renewable intermittency — a critical enabler of energy transition [ESTABLISHED].

### 4.5 Energy systems and the grid transition

Energy is both an environmental domain and critical infrastructure. AI supports the energy transition through: **load forecasting** (predicting electricity demand at fine temporal/spatial resolution), **renewable generation forecasting** (solar/wind output prediction enabling grid integration), **demand-response optimization** (shifting consumption to match supply), **grid anomaly detection** (identifying faults and cyberattacks), and **energy-trading optimization** [ESTABLISHED]. ML-based grid management is now standard in advanced economies; the challenge is scaling to developing-world grids with limited instrumentation [EMERGING]. The "duck curve" problem — midday solar surplus and evening demand peaks — makes AI-driven demand flexibility increasingly valuable [ESTABLISHED].

### 4.6 Climate adaptation and resilience planning

Beyond prediction, AI supports **climate adaptation**: identifying vulnerable populations and infrastructure, optimizing evacuation routes, planning nature-based solutions (e.g., where to plant trees for maximum cooling/shade), and modeling sea-level-rise impacts on coastal communities [EMERGING]. The equity dimension is critical: climate impacts fall disproportionately on the Global South and vulnerable populations, yet AI adaptation tools are concentrated in wealthy nations [CONTESTED].

## 5. Cross-Cutting Challenges

### 5.1 Data infrastructure and the digital divide

All three domains depend on data infrastructure that is unevenly distributed: government data is often siloed and low-quality; agricultural data requires connectivity and sensors absent in developing regions; environmental monitoring requires satellite and sensor networks with unequal global coverage [ESTABLISHED]. The result is that AI benefits concentrate where data and infrastructure already exist — reinforcing rather than reducing inequality [CONTESTED].

### 5.2 Public trust and legitimacy

Public-sector AI faces unique legitimacy constraints: citizens did not choose the algorithm, cannot easily exit, and depend on government services for essential needs (benefits, permits, policing) [ESTABLISHED]. The "automation of the state" raises questions of democratic accountability that are sharper than in consumer contexts [CONTESTED]. Transparency requirements, human-in-the-loop mandates, and algorithmic impact assessments are emerging responses [EMERGING].

### 5.4 Governance capacity and institutional readiness

A less-discussed barrier is **institutional capacity**: deploying AI effectively requires data infrastructure, technical expertise, procurement capability, and governance frameworks that many public institutions lack [ESTABLISHED]. The "AI gap" between well-resourced and resource-constrained governments mirrors the digital divide — advanced economies can experiment with AI services while others struggle with basic digitization [EMERGING]. International capacity-building (UN, World Bank, regional development banks) is an emerging response [EMERGING].

### 5.5 Environmental costs of AI itself

Training large models has significant energy and water costs; the environmental footprint of AI infrastructure is a growing concern — particularly ironic for environmental applications [ESTABLISHED]. Sustainable AI (green AI) research focuses on efficiency, smaller models, and renewable-powered data centers [EMERGING].

## 6. Case Studies and Deployment Patterns

Several documented deployments illustrate the patterns above [ESTABLISHED]:

- **India's AI for agriculture:** The National Mission on Interdisciplinary Cyber-Physical Systems and Digital Agriculture initiatives combine satellite monitoring, pest forecasting, and mobile advisory services for smallholders — a model for reaching underserved populations [EMERGING].
- **Kenya's M-Pesa and digital finance:** While not AI per se, the mobile-money infrastructure now hosts AI-driven credit scoring (e.g., Tala, Branch) that uses alternative data for financial inclusion — demonstrating how AI can serve populations excluded from traditional credit [ESTABLISHED/EMERGING].
- **Singapore's Smart Nation:** Comprehensive sensor networks, digital-twin urban modeling, and AI-driven service delivery represent the high-capacity end of government AI [ESTABLISHED].
- **Estonia's e-government:** Digital identity, X-Road data exchange, and AI-assisted service delivery show how mature digital infrastructure enables AI benefits [ESTABLISHED].
- **China's social credit and surveillance systems:** The contrasting model — AI-enabled state monitoring of citizens — demonstrates the dark side of government AI at scale [CONTESTED].

These cases reveal that **deployment success correlates with institutional maturity, not just technical capability** [EMERGING].

## 7. Measuring Public Value: Evaluation, Metrics, and Accountability

### 7.1 The metric problem in public-sector AI

Public-sector AI faces an evaluation problem distinct from commercial AI: the relevant outcomes are public goods — reduced fraud losses, faster disaster warnings, higher crop yields for smallholders — that resist the clean A/B testing that dominates industry practice [ESTABLISHED]. Government systems serve heterogeneous populations under equity constraints, operate under statutory transparency requirements, and must justify decisions to auditors, legislators, and courts rather than to product managers [ESTABLISHED]. The result is an evaluation literature that borrows heavily from program evaluation and policy analysis: logic models, difference-in-differences designs, and quasi-experimental methods are more appropriate than leaderboard metrics [ESTABLISHED].

Documented evaluation efforts show both progress and gaps. The U.S. Government Accountability Office (GAO) has published systematic assessments of federal AI use, identifying dozens of deployed systems and recurring weaknesses in impact measurement [ESTABLISHED]. The EU's AI Act introduces post-market monitoring obligations for high-risk systems that will force public-sector deployers to maintain performance evidence [ESTABLISHED/EMERGING]. In agriculture, randomized controlled trials of digital advisory services (e.g., precision-agriculture pilots in India and East Africa) provide rare causal evidence that AI advisories improve yields modestly when combined with access to inputs — the AI alone is insufficient [ESTABLISHED/EMERGING].

### 7.2 Counterfactuals, externalities, and the limits of optimization

Public-sector optimization objectives are contested in ways commercial ones are not: should a benefits-eligibility system maximize accuracy, equity, or administrative efficiency — and whose definition of each applies? [CONTESTED] The Robodebt case (Australia) demonstrates the catastrophic failure mode when a debt-recovery algorithm optimized for cost recovery without adequate human review, income-data verification, or appeal pathways: the Royal Commission found the scheme unlawful and caused severe harm to hundreds of thousands of recipients [HISTORICAL/ESTABLISHED]. The Dutch childcare-benefits scandal similarly showed how a fraud-detection model, trained on biased historical labels, wrongly accused tens of thousands of families [HISTORICAL/ESTABLISHED].

Environmental applications raise a parallel problem: AI models optimized for prediction accuracy may not optimize for decision-relevant outcomes. A wildfire-spread model that predicts ignition probability accurately but misestimates suppression-resource allocation may be technically impressive yet operationally useless [CONTESTED]. The emerging practice of "decision-focused learning" — training models end-to-end on downstream decision quality rather than intermediate prediction accuracy — addresses this gap but remains rare in deployment [EMERGING].

### 7.3 Algorithmic accountability mechanisms

The institutional mechanisms for AI accountability in government are still crystallizing. Established mechanisms include: administrative-law review (aggrieved individuals can challenge automated decisions), freedom-of-information requests for algorithmic documentation, inspector-general and ombudsman oversight, legislative algorithmic-impact assessments, and judicial review [ESTABLISHED]. The EU AI Act mandates fundamental-rights impact assessments for certain public deployments; Colorado's AI Act (2024) extends impact-assessment duties to government AI use [ESTABLISHED]. The deeper challenge is *structural*: accountability requires that someone in the organization can explain, contest, and remedy automated decisions — a capability that many procurement processes do not require vendors to provide [CONTESTED].

### 7.4 The data-governance substrate

Underlying every evaluation problem is a data-governance substrate: government AI depends on administrative records (tax, benefits, health, permitting) that were collected for purposes other than machine learning, carry historical biases, and are subject to statutory restrictions on secondary use [ESTABLISHED]. The result is a chronic tension: the most valuable training data for public AI is also the most legally and ethically constrained [CONTESTED]. Emerging responses include data trusts, federated-learning arrangements that keep sensitive data in place, and statutory "data for public good" frameworks that permit specified secondary uses with safeguards [EMERGING]. The methodological connection to Chapter 108 (privacy and data rights) is direct: public-sector AI is where data-protection law meets operational necessity [ESTABLISHED].

### 7.5 Public participation and democratic legitimacy

A final evaluation dimension is democratic legitimacy: public-sector AI systems that affect citizens' lives — benefits eligibility, permitting, policing, disaster response — require not just technical accuracy but perceived legitimacy [CONTESTED]. The documented pattern is that opaque automated decisions generate distrust and political backlash even when technically accurate: the Robodebt scandal's political fallout, the Dutch benefits scandal's government resignation, and ongoing controversies over predictive policing demonstrate that legitimacy failures can be more politically consequential than accuracy failures [HISTORICAL/ESTABLISHED]. The emerging response — algorithmic-impact assessments with public consultation, citizen juries for AI governance, participatory budgeting for AI investments, and transparency portals — attempts to build legitimacy through process rather than outcome [EMERGING]. The deeper question — whether AI governance can be democratized without sacrificing technical competence — remains open [CONTESTED].

### 7.6 Comparative lessons across the three domains

Comparing government, agriculture, and environmental AI reveals a common structure beneath domain differences [EMERGING]. In all three, the binding constraint is not model accuracy but *institutional integration*: government AI fails when procurement and accountability frameworks are absent; agricultural AI fails when smallholders lack connectivity, digital literacy, or access to complementary inputs; environmental AI fails when predictions are not translated into actionable decisions by agencies with mandate and resources [ESTABLISHED]. The successful deployments share a pattern of *humility about scope*: narrow problems, clear baselines, human oversight at decision points, and iterative expansion only after demonstrated value [ESTABLISHED]. This is the same deployment-gap pattern documented in Chapter 115, but with a public-sector twist: the "customer" is diffuse (the public), the "success metric" is contested (equity vs efficiency vs legitimacy), and the failure costs are borne by those least able to bear them [CONTESTED].

### 7.7 The temporal dimension of public value

Public-sector AI evaluation must contend with time horizons that commercial evaluation does not: benefits may accrue over decades (infrastructure resilience, climate adaptation, institutional capacity), while harms can be immediate and irreversible (wrongful detention, benefit denial, environmental damage) [ESTABLISHED]. This asymmetry — delayed benefits, immediate harms — creates a precautionary pressure that is rational for high-stakes public systems but can paralyze deployment if applied uniformly [CONTESTED]. The emerging practice of *staged deployment with sunset clauses* — pilot programs with predefined evaluation milestones and automatic termination if harms exceed thresholds — attempts to balance learning-by-doing against precaution [EMERGING]. The agricultural analog is equally instructive: AI advisories that improve average yields may still harm the most vulnerable farmers if recommendations assume access to inputs they lack; evaluation must therefore be distributional, not merely aggregate [CONTESTED]. This connects to Chapter 114's safety-critical deployment analysis and Chapter 120's long-term scenarios.

The cross-domain synthesis is sobering: government, agricultural, and environmental AI share the same fundamental constraint — the technology is ready before the institutions are. The research agenda that follows is therefore not primarily algorithmic but institutional: building the data infrastructure, governance frameworks, workforce capacity, and public trust that convert technical capability into public value [ESTABLISHED]. Chapters 110–114 document the domain specifics; Chapter 120's open-problems analysis frames the longer-term trajectory.

For the corpus reader, the practical takeaway is methodological: when evaluating public-sector AI claims, demand deployment evidence rather than benchmark performance, distributional analysis rather than aggregate metrics, and institutional-capacity assessment rather than technical specifications alone [ESTABLISHED]. These are the same evidentiary standards the corpus applies throughout; public-sector AI is where they matter most because the stakes are highest and the accountability mechanisms most consequential.

The open problems that follow — equitable access, trustworthy administration, climate-model robustness, and AI's own environmental footprint — are not merely technical challenges but governance and equity challenges that will determine whether AI serves public goods or exacerbates existing inequalities [CONTESTED]. This is the chapter's central caution: the technology is ready; the institutions are not; and closing that gap is the work that remains.

## 8. Conclusion and Open Problems

Government, agriculture, and environmental AI demonstrate AI's capacity to serve public goods, but deployment is constrained by equity, legitimacy, and data-infrastructure challenges. The established successes — fraud detection, crop monitoring, climate emulation — are real but unevenly distributed. The open problems: equitable access to agricultural AI, trustworthy public-sector algorithmic administration, climate-model extrapolation under unprecedented conditions, and the governance of AI's own environmental footprint. These connect to Chapter 110 (scientific/medical), Chapter 111 (business/education), Chapter 114 (transport/defense), and Chapter 120 (open problems).

## Cross-References

- Chapter 110 (Scientific AI and AI for Medicine and Health; AIIS-23-110) — climate science, epidemiology connections
- Chapter 111 (AI for Business, Economics, and Education; AIIS-23-111) — fraud detection, supply-chain parallels
- Chapter 109 (AI Law, Regulation, Governance; AIIS-22-109) — public-sector AI regulation, algorithmic administration
- Chapter 107 (Fairness and Algorithmic Discrimination; AIIS-22-107) — benefits eligibility, predictive policing bias
- Chapter 114 (AI for Transport and Defense; AIIS-23-114) — disaster response, critical infrastructure
- Chapter 117 (Emerging AI Directions; AIIS-24-117) — world models for climate, autonomous research
- Chapter 120 (Open Problems and Future Scenarios; AIIS-24-120) — environmental AI and sustainability scenarios

## References / Further Reading

- Eubanks, V. (2018). *Automating Inequality*. St. Martin's Press.
- O'Neil, C. (2016). *Weapons of Math Destruction*. Crown.
- Crawford, K. (2021). *Atlas of AI*. Yale University Press.
- AI Now Institute reports on algorithmic accountability.
- Australian Robodebt Royal Commission report (2023).
- Dutch childcare benefits scandal parliamentary inquiry (2021).
- Margetts, H. & Dunleavy, P. (2013). *The Second Wave of Digital-Era Governance*. AMS Press.
- Henman, P. (2020). "Improving public services using AI." *Policy and Politics*.
- Bender, E. M. & Friedman, B. (2018). "Data statements for NLP." *TACL*.
- Jordan, M. I. & Mitchell, T. M. (2015). "Machine learning: Trends, perspectives, and prospects." *Science*.
- National Academies (2022). *Fostering Responsible Computing Research*.
- Gebru, T. et al. (2021). "Datasheets for datasets." *CACM*.
- Bommasani, R. et al. (2021). "On the opportunities and risks of foundation models." *arXiv*.
- IPCC AR6 reports (2021–2023).
- Rolnick, D. et al. (2023). "Tackling climate change with machine learning." *ACM Computing Surveys*.
- Nature Climate Change special issues on AI for climate.
- WRI Global Forest Watch documentation.
- CGIAR digital agriculture initiatives.
- FAO "Digital Agriculture" reports.
- World Bank "Digital Technologies in Agriculture" reports.
- U.S. Government Accountability Office (2023–2024). "Artificial Intelligence: Status of Federal Efforts" reports.
- European Parliament and Council (2024). Regulation (EU) 2024/1689 (AI Act), Articles 9 and 27 (risk management, fundamental rights impact assessment).
- Colorado General Assembly (2024). SB 24-205 (consequential decisions made by automated technology).
- NIST AI RMF (2023) and Generative AI Profile (2024) applied to public-sector deployments.
- Wang, S. et al. (2023). "Decision-focused learning: Foundations, state of the art, benchmark and future opportunities." *arXiv* / related decision-focused learning literature.
