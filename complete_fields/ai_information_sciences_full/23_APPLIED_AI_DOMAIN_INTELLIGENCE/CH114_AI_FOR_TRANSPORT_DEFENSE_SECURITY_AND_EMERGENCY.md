---
domain_id: AIIS-23-114
title: AI for Transport, Defense, Security, and Emergency Response — Mobility, Safety, and Sovereignty
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [autonomous vehicles, traffic optimization, smart logistics, defense AI, cybersecurity AI, critical infrastructure, disaster response, military AI, emergency management]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/23_APPLIED_AI_DOMAIN_INTELLIGENCE/CH114_AI_FOR_TRANSPORT_DEFENSE_SECURITY_AND_EMERGENCY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI for Transport, Defense, Security, and Emergency Response — Mobility, Safety, and Sovereignty

## Abstract

This chapter covers two clusters of high-stakes AI application: **transport and infrastructure** (autonomous vehicles, traffic optimization, smart logistics, route planning, and infrastructure monitoring) and **defense, security, and emergency response** (military AI, cybersecurity, intelligence analysis, critical-infrastructure protection, and disaster management). These domains share extreme safety requirements, complex human-machine interaction, and profound accountability questions — errors can kill, and the systems involved operate in adversarial environments where opponents actively try to defeat them [ESTABLISHED]. Autonomous vehicles represent the most visible transport AI: after decades of development and billions in investment, deployment remains limited to narrow operational design domains (robotaxis in specific cities, highway driving assists) despite impressive technical progress — the "long tail" of rare edge cases remains the central unsolved problem [ESTABLISHED/CONTESTED]. Defense AI spans intelligence analysis, autonomous weapons (lethal autonomous weapons systems — LAWS — remain banned by many states but not universally), cyber defense, and decision support — raising acute questions of meaningful human control, escalation risks, and arms-race dynamics [CONTESTED]. Emergency-response AI (disaster prediction, resource allocation, situational awareness) shows clear benefits but faces the "last mile" problem of getting predictions to affected populations [ESTABLISHED]. We examine the state of deployment, safety cases, governance challenges, and the contested future of autonomous systems in safety-critical and adversarial contexts.

## Keywords

autonomous vehicles, traffic optimization, smart logistics, defense AI, cybersecurity AI, critical infrastructure, disaster response, military AI, emergency management

## 1. Introduction: AI Where Errors Are Catastrophic

Transport and defense/security/emergency AI share a defining property: **the cost of failure is measured in lives, not dollars** [ESTABLISHED]. A misclassified image in a recommendation system costs a click; a misclassified pedestrian in an autonomous vehicle costs a life. This elevates the requirements for verification, validation, safety cases, and human oversight far above those of consumer AI [ESTABLISHED]. It also creates distinctive governance challenges: these systems operate in regulated, safety-critical, and often adversarial environments where certification, liability, and international law constrain deployment [ESTABLISHED].

The chapter covers two clusters: (1) transport and infrastructure — where AI must navigate physical reality and human behavior; and (2) defense, security, and emergency response — where AI operates in adversarial settings and raises questions of sovereignty, escalation, and the future of warfare. Both connect to the safety and security foundations of Chapter 105 and the ethical frameworks of Chapters 106–109.

## 2. AI for Transport and Infrastructure

### 2.1 Autonomous vehicles: progress and the edge-case problem

Autonomous vehicle development has produced impressive capabilities: Waymo's robotaxis operate commercially in Phoenix, San Francisco, and Los Angeles; Tesla's FSD operates in supervised mode on highways; cruise/robotaxi services expanded then contracted after high-profile incidents (Cruise's 2023 pedestrian-dragging incident led to permit revocation in California) [ESTABLISHED/HISTORICAL]. The technical achievement is real — AVs handle routine driving better than humans in many conditions — but the "long tail" of rare edge cases (unusual weather, construction zones, emergency vehicles, erratic human behavior, sensor degradation) remains unsolved [ESTABLISHED]. The statistical challenge is brutal: a system that is 99.9% reliable still fails once per thousand encounters; at highway speeds, that is a crash every few hours of driving per vehicle [ESTABLISHED].

The safety-case problem is equally challenging: how do you *prove* an AV is safe enough to deploy when the test space is effectively infinite? Manufacturers rely on massive simulation (billions of simulated miles), real-world testing, and statistical argumentation — but no AV has yet accumulated enough real-world miles to demonstrate safety by direct experience [CONTESTED]. The regulatory response — UNECE WP.29 regulations, NHTSA AV guidance, EU type-approval frameworks — is evolving but incomplete [ESTABLISHED].

### 2.2 Traffic optimization and smart mobility

AI optimizes traffic flow through: adaptive signal control (e.g., Surtrac, SCATS systems), congestion prediction, route guidance, and demand management [ESTABLISHED]. These systems deliver measurable benefits — reduced travel time, emissions, and accidents in deployed corridors [ESTABLISHED]. The methodological challenge is multi-agent: thousands of vehicles and signals interact strategically; game-theoretic and RL approaches attempt to optimize system-level outcomes rather than individual routes [EMERGING].

### 2.3 Logistics and supply chain

AI optimizes logistics: warehouse robotics, delivery routing, fleet management, demand forecasting, and last-mile optimization [ESTABLISHED]. Amazon's fulfillment automation and UPS's ORION routing system demonstrate large-scale deployment [ESTABLISHED]. The labor implications — automation of driving, warehousing, and delivery — are significant and contested [CONTESTED].

### 2.4 Infrastructure monitoring and smart cities

AI monitors infrastructure: bridge and road condition assessment from imagery, utility-grid anomaly detection, and predictive maintenance for transport assets [ESTABLISHED]. Smart-city platforms integrate these with traffic, energy, and public-safety data — raising surveillance concerns covered in Chapter 112 [CONTESTED].

### 2.5 Airspace, drones, and advanced air mobility

Unmanned aircraft systems (UAS/drones) are among the most rapidly deploying AI platforms: delivery drones (Wing, Zipline), inspection drones (infrastructure, agriculture), and military drones (reconnaissance, strike) [ESTABLISHED]. Beyond visual line of sight (BVLOS) operations require AI for sense-and-avoid, airspace deconfliction, and autonomous navigation in complex environments [EMERGING]. Advanced Air Mobility (AAM) — electric vertical takeoff and landing (eVTOL) aircraft for urban air transport — is an emerging industry (Joby, Archer, Lilium) that will require AI for autonomous or pilot-assist operations [EMERGING]. The regulatory frameworks (FAA Part 107/135, EASA U-space) are evolving rapidly [ESTABLISHED].

### 2.6 Rail, maritime, and other transport modes

AI extends to rail (predictive maintenance for rolling stock, autonomous train operation, collision avoidance), maritime (route optimization, port automation, vessel monitoring), and public transit (demand prediction, schedule optimization, crowd management) [ESTABLISHED]. The autonomous-shipping question — fully crewless vessels — is more tractable than autonomous cars due to simpler environments but faces regulatory and labor challenges [CONTESTED].

## 3. AI for Defense, Security, and Emergency Response

### 3.1 Military AI and autonomous weapons

Military AI applications span: intelligence analysis (satellite imagery, signals intelligence, open-source monitoring), targeting and strike planning, autonomous drones and vehicles, cyber operations, and logistics [ESTABLISHED]. The most contested application is **lethal autonomous weapons systems (LAWS)** — weapons that select and engage targets without meaningful human control. The UN Convention on Certain Conventional Weapons (CCW) has debated LAWS regulation since 2014; a binding treaty remains elusive [ESTABLISHED/CONTESTED]. Major powers (U.S., China, Russia) are investing heavily in military AI; the result is an emerging **AI arms race** with escalation risks [CONTESTED]. The "meaningful human control" requirement — that humans must retain the ability to understand, intervene in, and override lethal decisions — is the emerging normative standard, but its operationalization is contested [CONTESTED].

### 3.2 Cybersecurity AI

AI is a double-edged sword in cybersecurity: it enhances defense (anomaly detection, threat intelligence, automated incident response, phishing detection) and offense (automated vulnerability discovery, social-engineering at scale, AI-generated malware) [ESTABLISHED]. The offense-defense balance is contested: defenders argue AI favors defense because attackers must succeed once while defenders must succeed always; attackers argue AI lowers the cost of sophisticated attacks [CONTESTED]. The "AI cyber arms race" is a documented concern in national security strategies [ESTABLISHED].

### 3.3 Intelligence analysis and decision support

AI assists intelligence analysis: satellite imagery interpretation, pattern-of-life analysis, document summarization, and anomaly detection across multi-source intelligence [ESTABLISHED/EMERGING]. The 2023–2024 conflicts (Ukraine, Gaza) demonstrated AI's role in intelligence fusion and targeting — with documented concerns about civilian harm from AI-assisted targeting [ESTABLISHED/CONTESTED]. The "fog of war" problem — AI models trained on past conflicts may fail in novel contexts — is acute [CONTESTED].

### 3.4 Critical infrastructure protection

AI protects critical infrastructure: power grids (anomaly detection, load forecasting, renewable integration), water systems, transportation networks, and financial systems [ESTABLISHED]. The attack surface is expanding: AI-enabled cyberattacks on critical infrastructure are a documented threat (e.g., the 2021 Colonial Pipeline ransomware attack) [HISTORICAL/ESTABLISHED]. The "AI vs. AI" dynamic — autonomous attack and defense systems interacting at machine speed — raises concerns about escalation and loss of human control [CONTESTED].

### 3.5 Emergency response and disaster management

AI supports emergency response: disaster prediction (wildfires, floods, earthquakes), damage assessment from satellite imagery, resource allocation optimization, and situational awareness for first responders [ESTABLISHED]. The 2023 Turkey–Syria earthquake and Hawaii wildfires exposed gaps in warning-system integration and last-mile communication — AI models performed reasonably but institutional response failed [ESTABLISHED]. The "last mile" problem — getting predictions to affected populations — is as much a governance as a technical challenge [ESTABLISHED]. FEMA's AI strategy and the EU's emergency-management frameworks are emerging [EMERGING].

### 3.6 Space and satellite systems

AI extends to space: satellite imagery analysis for earth observation, conjunction screening for space debris, autonomous spacecraft navigation, and mission planning [ESTABLISHED]. The NewSpace sector (SpaceX Starlink, Planet Labs) generates massive Earth-observation data requiring AI for processing — enabling applications from deforestation monitoring to maritime tracking [ESTABLISHED]. Military space applications — ISR (intelligence, surveillance, reconnaissance), satellite tasking, and space-domain awareness — are strategically sensitive [CONTESTED].

### 3.7 Emergency management and humanitarian AI

AI supports humanitarian response: needs assessment from satellite/aerial imagery, damage mapping, resource allocation optimization, and beneficiary targeting [ESTABLISHED]. The 2010 Haiti earthquake catalyzed "crisis mapping" (Ushahidi); modern AI automates much of this analysis [ESTABLISHED]. The ethical constraints are acute: humanitarian AI must avoid surveillance creep, respect beneficiary dignity, and operate under conditions of extreme uncertainty and urgency [CONTESTED]. The Humanitarian AI governance literature (IASC, UN OCHA guidance) is emerging [EMERGING].

## 4. Cross-Cutting Challenges

### 4.1 Safety cases and verification

Safety-critical AI requires *safety cases* — structured arguments that a system is acceptably safe for its intended use. Unlike traditional safety cases for aviation or nuclear, AI safety cases must contend with learned components whose behavior cannot be exhaustively specified [CONTESTED]. The UL 4600 standard for autonomous-product safety and ISO 21448 (SOTIF — safety of the intended functionality) provide frameworks, but their application to ML systems is incomplete [EMERGING].

### 4.2 Adversarial robustness

Transport and defense AI operate in adversarial environments: attackers can manipulate sensors (LiDAR spoofing, camera blinding), poison training data, or exploit model vulnerabilities [ESTABLISHED]. The robustness of AV perception to adversarial attacks is an active research area with no complete solution [CONTESTED].

### 4.3 Human-machine teaming

Effective human-AI teaming requires calibrated trust: humans must neither over-trust (automation bias) nor under-trust (disuse) AI recommendations [ESTABLISHED]. In military contexts, the "human out of the loop" problem — operators overwhelmed by AI-generated information — is documented [ESTABLISHED]. The design challenge is preserving meaningful human control without sacrificing AI's speed advantage [CONTESTED].

### 4.4 Testing, certification, and the regulatory gap

Safety-critical AI requires certification regimes that don't yet exist for learned systems [CONTESTED]. Aviation certification (DO-178C) assumes deterministic software; automotive standards (ISO 26262) assume finite state spaces; AI systems violate both assumptions [ESTABLISHED]. The emerging approaches — safety cases, statistical validation, and "safety by design" arguments — are contested and incomplete [CONTESTED]. The regulatory gap is widest for defense AI, where classified systems evade public scrutiny [CONTESTED].

### 4.5 International law and governance

Autonomous weapons, cyber operations, and AI-enabled surveillance raise international-law questions: does AI-assisted targeting comply with distinction and proportionality? Who is responsible for autonomous-system errors? How should AI military capabilities be regulated? The existing legal framework (Geneva Conventions, Additional Protocol I, customary humanitarian law) was not designed for autonomous systems [CONTESTED].

## 5. Deployment Economics, Liability, and Insurance

### 5.1 The economics of safety-critical AI

Transport and defense AI face an economic structure unlike consumer AI: the systems are expensive to develop, slow to certify, and must clear an extraordinarily high safety bar before generating revenue [ESTABLISHED]. Autonomous-vehicle development has consumed an estimated $100+ billion across industry since 2015, yet only a handful of operators deploy paid robotaxi services, and none has demonstrated fleet-level profitability at scale [ESTABLISHED]. The economics are dominated by the "long tail" problem: rare edge cases require either enormous testing fleets or conservative operational design domains that limit commercial reach [ESTABLISHED]. Waymo's strategy — geofenced service areas, detailed high-definition maps, remote assistance — trades generality for safety and cost control; the result is a service that works well in a few cities but does not scale trivially [ESTABLISHED]. Tesla's approach — fleet learning from millions of customer vehicles — inverts this trade-off, pursuing generality through data volume while accepting higher residual risk; the June 2023 California DMV suspension of FSD deployment and subsequent reinstatement under stricter conditions illustrates the regulatory volatility [ESTABLISHED/HISTORICAL].

Traffic-optimization AI has a more favorable economic profile: adaptive signal control systems deliver measurable travel-time and emissions reductions at deployment costs in the low millions per corridor, with payback periods measured in years [ESTABLISHED]. The documented deployments — Surtrac in Pittsburgh, SCOOT in London, SCATS globally — demonstrate that modest-scope AI can deliver reliable value without frontier-model risk [ESTABLISHED]. The binding constraint is institutional, not technical: traffic agencies lack the data infrastructure, procurement expertise, and political mandate to deploy and maintain these systems [ESTABLISHED].

Defense AI economics are even more distinctive: procurement is slow, classified, and insulated from normal market feedback; the U.S. Department of Defense's Joint AI Center and subsequent Chief Digital and Artificial Intelligence Office have struggled to translate AI investment into fielded capability at the pace demanded by strategic competition [ESTABLISHED]. The "pilot purgatory" phenomenon — AI demonstrations that never reach operational deployment — is documented across defense acquisition [ESTABLISHED]. Conversely, dual-use commercial AI (computer vision, language models, autonomy stacks) is increasingly adopted by militaries through commercial pathways that bypass traditional procurement, creating governance tensions [EMERGING].

### 5.2 Liability, insurance, and the allocation of risk

The question "who pays when the AI fails?" has no settled answer in transport and defense domains [CONTESTED]. In autonomous vehicles, product-liability doctrine suggests manufacturers bear responsibility for design defects, but the "black box" problem — inability to reconstruct why a neural network made a particular decision — complicates forensic attribution [CONTESTED]. The Cruise pedestrian-dragging incident (October 2023) produced criminal charges against an operator and permit revocation, establishing that corporate and individual liability attach even to deployed-with-approval systems [ESTABLISHED/HISTORICAL]. Insurance markets are adapting: Waymo carries third-party liability coverage exceeding $30 million per vehicle, and Munich Re and other reinsurers have developed AV-specific products, but the long-tail actuarial data needed for pricing does not yet exist [ESTABLISHED].

For defense systems, liability operates differently: the state assumes risk for military operations, and the laws of armed conflict allocate responsibility through command responsibility rather than tort [CONTESTED]. The contested question — whether a commander who deploys an autonomous weapon retains meaningful control over its lethal decisions — is the operational form of the LAWS debate covered in §3.1 [CONTESTED]. Insurance and risk-transfer mechanisms (performance bonds, surety arrangements) are proposed but undeveloped for military AI [EMERGING].

Emergency-response AI raises a different liability structure: the "failure to warn" problem — when an AI system fails to predict a disaster or warns too late — has analogues in weather forecasting liability but lacks established doctrine for learned systems [CONTESTED]. FEMA and national meteorological services have historically operated under sovereign-immunity frameworks that limit liability for forecast errors, an arrangement that may not survive if private AI vendors supply core prediction capability [CONTESTED].

### 5.3 Insurance, actuarial science, and the data problem

Insurers are among the most important latent stakeholders in transport AI: they price risk, shape behavior through premiums, and accumulate the longitudinal incident data that regulators and manufacturers need [ESTABLISHED]. The actuarial challenge is severe: AV safety must be demonstrated over billions of miles, but insurers see only the small deployed fleet; the resulting selection effects mean early insurance data may not generalize to broader deployment [CONTESTED]. Usage-based insurance (UBI) telematics already collects driving-behavior data at scale; extending these programs to measure automated-driving exposure is an emerging practice [EMERGING]. The privacy implications — insurers accessing granular vehicle telemetry — intersect with Chapter 108's data-protection analysis [CONTESTED].

For defense and critical infrastructure, insurance markets are thinner and more specialized: cyber-insurance policies increasingly exclude or surcharge for AI-enabled attack vectors, and war-risk exclusions create gaps for AI-augmented conflict scenarios [EMERGING]. The Lloyd's of London market has published emerging-risk guidance on autonomous systems, and the Geneva Association has analyzed AI's insurance implications, but pricing frameworks remain immature [ESTABLISHED].

### 5.4 Procurement, standards, and the institutional pathway

Deployment at scale requires institutional pathways that are themselves AI-adjacent problems: procurement rules written for deterministic software must accommodate learning systems whose behavior changes with updates; certification regimes must handle continuous deployment rather than one-time type approval; and safety culture must adapt from aviation's "zero-defect" paradigm to ML's statistical-risk paradigm [CONTESTED]. The UNECE WP.29 framework for vehicle automation — with its emphasis on type approval, software updates, and cybersecurity — represents the most developed regulatory template, but its applicability to driverless operation beyond defined operational design domains remains incomplete [ESTABLISHED/CONTESTED]. The EU AI Act classifies most transport AI as high-risk, imposing conformity-assessment obligations that will shape deployment economics through compliance costs [ESTABLISHED].

The military procurement analog is the DoD's Responsible AI framework and the emerging "AI acquisition" reforms that attempt to field commercial technology at commercial speed — with documented tension between rapid deployment and the safety and ethics review processes [ESTABLISHED]. The result is a bifurcated ecosystem: commercial AVs deploying under state vehicle codes, and military AI deploying under classified acquisition authority, with limited cross-fertilization of safety practice [CONTESTED].

### 5.5 Public acceptance, trust, and the social license to operate

Deployment at scale ultimately depends on public acceptance — the "social license" that permits safety-critical AI to operate in shared spaces [ESTABLISHED]. The evidence on public attitudes is nuanced: surveys consistently show higher acceptance of AI in aviation and rail (where automation is normalized) than in road vehicles and public surveillance; acceptance correlates with perceived safety, transparency, and the availability of human alternatives [ESTABLISHED]. The Cruise pedestrian incident produced measurable declines in robotaxi acceptance in San Francisco; Waymo's more conservative operating profile has sustained higher trust in its deployment cities [ESTABLISHED/HISTORICAL].

The trust-calibration problem is distinct in safety-critical contexts: unlike consumer AI where over-trust produces inconvenience, over-trust in AVs produces catastrophic harm; under-trust produces disuse and lost safety benefits (AVs are statistically safer than human drivers in many conditions, but public perception lags the data) [CONTESTED]. The "risk compensation" literature — whether drivers of partially automated vehicles take more risks because they feel protected — documents real behavioral effects that complicate the safety calculus [ESTABLISHED]. The governance implication is that technical safety alone is insufficient: deployment requires sustained public trust, which requires transparency about capabilities and limits, meaningful incident reporting, and demonstrable accountability when failures occur [CONTESTED].

## 6. Conclusion and Open Problems

Transport and defense/security/emergency AI represent AI's most consequential and contested applications. The established results — AV progress, traffic optimization, cybersecurity AI, disaster prediction — are real but embedded in unresolved safety, security, and governance challenges. The open problems: verification of safety-critical AI, robustness to adversarial attack, meaningful human control in lethal systems, international regulation of military AI, and the "last mile" of emergency response. These connect to Chapters 105 (safety/security), 106–109 (ethics/law), 110–113 (other domains), and 120 (open problems).

## Cross-References

- Chapter 105 (AI Security, Adversarial, Verification, Assurance; AIIS-21-105) — adversarial robustness, verification methods
- Chapter 106 (Ethical Foundations of AI; AIIS-22-106) — moral agency, responsibility in lethal systems
- Chapter 109 (AI Law, Regulation, Governance; AIIS-22-109) — international law, weapons regulation
- Chapter 110 (Scientific AI and AI for Medicine and Health; AIIS-23-110) — medical AI parallels for safety-critical domains
- Chapter 112 (AI for Government, Agriculture, Environment; AIIS-23-112) — disaster response, critical infrastructure
- Chapter 117 (Emerging AI Directions; AIIS-24-117) — embodied AI, autonomous systems
- Chapter 120 (Open Problems and Future Scenarios; AIIS-24-120) — autonomous weapons, AI arms race scenarios

## References / Further Reading

- National Academies (2021). *Transportation Research Board — Connected and Automated Vehicles*.
- NHTSA (2021). "Automated Vehicles for Safety" guidance.
- UNECE WP.29 regulations on automated driving.
- Waymo Safety Reports (annual).
- Cruise incident reports and California DMV revocation (2023).
- Bansal, G. et al. (2019). "Does the whole exceed the sum of its parts?" *CHI* (automation bias).
- Parasuraman, R. & Riley, V. (1997). "Humans and automation: Use, misuse, disuse, abuse." *Human Factors*.
- Endsley, M. R. (2017). "From here to autonomy." *Human Factors*.
- Horowitz, M. C. (2019). "Artificial intelligence, international competition, and the balance of power." *Texas National Security Review*.
- Scharre, P. (2018). *Army of None: Autonomous Weapons and the Future of War*. W.W. Norton.
- Human Rights Watch reports on LAWS.
- Campaign to Stop Killer Robots.
- CCW Group of Governmental Experts on LAWS (2014–present).
- U.S. DoD AI Ethics Principles (2020).
- NATO AI Strategy (2021).
- EU Cybersecurity Act and NIS2 Directive.
- CISA AI security guidance.
- ISO/IEC 24028:2020 AI robustness.
- ISO 21448:2022 (SOTIF).
- UL 4600 standard for autonomous products.
- FEMA AI strategy documents.
- UN Office for the Coordination of Humanitarian Affairs AI guidance.
- Nature Climate Change / Nature papers on AI for disaster response.
- IEEE Spectrum coverage of AV safety cases.
- RAND Corporation reports on military AI.
- CNAS reports on AI and national security.
- Brookings Institution AI governance reports.
- Kalra, N. & Paddock, S. M. (2016). "Driving to safety." *RAND Corporation* (miles-to-crash analysis).
- Fagnant, D. J. & Kockelman, K. (2015). "Preparing a nation for autonomous vehicles." *Transportation Research Part A*.
- Insurance Journal / Munich Re publications on autonomous-vehicle insurance products.
- Geneva Association (2020). "Artificial intelligence and insurance."
