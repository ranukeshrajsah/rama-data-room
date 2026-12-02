---
id: ce-002
title: "Surveillance, Monitoring, and the Surveillance State"
domain: computing_ethics
subdomain: surveillance
abstract: "Surveillance—the systematic monitoring of people, activities, or information—is increasingly pervasive in digital society. This treatise covers types of surveillance (government, corporate, workplace, public), surveillance technologies (CCTV, facial recognition, metadata collection, AI monitoring), the surveillance state concept, chilling effects, and the balance between security and privacy."
keywords: [surveillance, monitoring, surveillance state, CCTV, facial recognition, metadata, AI surveillance, chilling effects, privacy]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Zuboff, 'The Age of Surveillance Capitalism' (2019)", "Snowden revelations (2013)", "Greenwald, 'No Place to Hide' (2014)", "ACLU surveillance research"]
evidence_class: strongly_supported
related: [ce-001, ce-003]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/47_COMPUTING_ETHICS/ce-002_surveillance.md
document_type: document
last_reviewed: 2026-11-25
---

# Surveillance, Monitoring, and the Surveillance State

Surveillance—the systematic monitoring of people, activities, or information—is increasingly pervasive in digital society. From government intelligence agencies to corporate data collection to workplace monitoring, surveillance technologies have become ubiquitous. This treatise covers types of surveillance, technologies, the surveillance state concept, and the balance between security and privacy.

## Types of surveillance

### Government surveillance

- **Signals intelligence**: interception of communications (NSA, GCHQ).
- **Metadata collection**: phone records, internet traffic, location data.
- **FISA warrants**: surveillance of foreign targets on US soil.
- **National security letters**: secret subpoenas for records.
- **PRISM**: upstream collection from internet companies.

### Corporate surveillance

- **Adtech**: tracking users across websites and apps.
- **Data brokers**: collecting and selling personal data.
- **Social media**: platform surveillance for engagement.
- **IoT devices**: smart speakers, cameras, wearables collecting data.

### Workplace surveillance

- **Employee monitoring**: keystroke logging, screen capture, email monitoring.
- **Productivity tracking**: time tracking, activity monitoring.
- **Location tracking**: GPS tracking of company vehicles and devices.
- **AI surveillance**: algorithmic monitoring of employee behavior.

### Public surveillance

- **CCTV**: video surveillance in public spaces.
- **Facial recognition**: automated identification of individuals.
- **License plate readers**: tracking vehicle movements.
- **Body cameras**: police body cameras.
- **Drones**: aerial surveillance.

## Surveillance technologies

### Metadata collection

Metadata—data about data—is often more revealing than content:

- **Phone metadata**: who called whom, when, where.
- **Internet metadata**: websites visited, emails sent, files downloaded.
- **Location metadata**: movements tracked via GPS, WiFi, cell towers.

Metadata can reveal patterns of behavior, associations, and routines without accessing content.

### Facial recognition

Facial recognition technology identifies individuals from images:

- **Law enforcement**: identifying suspects, missing persons.
- **Surveillance**: real-time identification in public spaces.
- **Access control**: biometric authentication.
- **Concerns**: accuracy, bias, privacy, mass surveillance.

### AI-powered surveillance

- **Behavioral analysis**: detecting unusual behavior patterns.
- **Predictive policing**: predicting crime locations.
- **Sentiment analysis**: monitoring public opinion.
- **Social media monitoring**: tracking online activity.

## The surveillance state

### Definition

The surveillance state is a government that systematically monitors its citizens, often without their knowledge or consent. It uses surveillance to maintain control, suppress dissent, and predict behavior.

### Examples

- **China**: extensive surveillance system including facial recognition, social credit, and internet monitoring.
- **Russia**: SORM system for internet surveillance, facial recognition.
- **United States**: NSA surveillance, FBI facial recognition, fusion centers.
- **Iran**: internet monitoring, social media surveillance.

### Chilling effects

Surveillance can have chilling effects on behavior:

- **Self-censorship**: people avoid expressing unpopular opinions.
- **Behavioral modification**: people change behavior to avoid surveillance.
- **Social trust erosion**: surveillance undermines trust in institutions.

## The security-privacy balance

### Arguments for surveillance

- **National security**: preventing terrorism and crime.
- **Public safety**: detecting and preventing crime.
- **Efficiency**: automated monitoring is more efficient than human surveillance.

### Arguments against surveillance

- **Privacy violation**: surveillance violates fundamental rights.
- **Mission creep**: surveillance systems expand beyond original purpose.
- **Bias and discrimination**: surveillance disproportionately affects marginalized groups.
- **False positives**: surveillance generates false alarms and wrongful accusations.

## Regulation and oversight

### Legal frameworks

- **USA PATRIOT Act**: expanded surveillance powers.
- **FISA**: Foreign Intelligence Surveillance Act.
- **GDPR**: restricts surveillance in EU.
- **State laws**: varying regulations on facial recognition, cell phone tracking.

### Oversight

- **Courts**: warrants and judicial oversight.
- **Inspectors general**: internal oversight.
- **Civil liberties organizations**: ACLU, EFF monitoring surveillance.
- **Legislative oversight**: congressional committees.

## Formalizing surveillance

### Definitions

Surveillance can be defined precisely enough to be analytically useful. Following David Lyon and Andrew Goldsmith, **surveillance** is the focused, routine, and systematic attention to personal details for purposes of influence, management, protection, or direction. Three features distinguish surveillance from ordinary observation:

1. **Routine and systematic**: it is not episodic but organized into standing processes — databases, watchlists, automated pipelines.
2. **Focused on personal details**: it targets identifiable persons or behavior patterns, not aggregate phenomena.
3. **Purpose-laden**: it exists to sort, classify, predict, or control — surveillance without a sorting function is just recording.

**Surveillant assemblage** (Haggerty and Ericson, 2000) names the decentralized architecture: data flows from many sources (CCTV, loyalty cards, browsers, toll transponders) into databases that can be cross-referenced. No single watcher needs to be watching; the *system* watches continuously. This matters ethically because responsibility diffuses across the assemblage — no one operator "surveils" you, yet the effect is totalizing.

**Panopticism** (Foucault, *Discipline and Punish*, 1975) describes the mechanism: the prisoner cannot tell whether the guard is watching, so the prisoner internalizes the guard's gaze and self-disciplining. Digital surveillance reproduces this structurally — you cannot know which data points are being collected or which algorithm will consume them — which is why the chilling effect operates even when surveillance is rarely actually exercised.

### A typology of surveillance

| Dimension | Axis | Examples |
|---|---|---|
| Watcher | State / corporate / interpersonal / self | NSA bulk collection; adtech tracking; a partner checking a phone; quantified self |
| Visibility | Covert / overt | Hidden CCTV vs. posted cameras; undisclosed data sales vs. loyalty program disclosure |
| Scope | Targeted / mass | A FISA warrant on one suspect; Section 215 bulk telephony metadata |
| Data type | Content / metadata / derived | Message bodies; call detail records; an inferred "risk score" |
| Temporality | Real-time / retrospective / predictive | Live CCTV feed; historical search of records; predictive policing |
| Consent | Consent-based / coerced / non-consensual | Smart-speaker opt-in; employer-mandated badge tracking; scraped social data |

The ethically hardest cases combine several worst-case cells: covert + mass + derived + non-consensual. Most consumer adtech is overt and consent-theater-based but mass and non-consensual in practice; most state bulk programs are covert, mass, and metadata-centric.

## How metadata surveillance works: a worked example

### The call detail record problem

Suppose an intelligence agency collects mobile phone **call detail records (CDRs)**: for every call, the fields {calling number, called number, timestamp, cell tower, duration}. No audio, no text — "just metadata." Why is this so revealing? Three properties:

1. **Relational structure**: the CDR graph reveals the subject's social network — who they call, how often, at what hours. Calling a domestic-violence hotline at 3 a.m., a union organizer daily, or a foreign embassy weekly each carry strong inferences.
2. **Spatiotemporal regularity**: cell-tower handoffs trace movement. A subject whose phone is at a clinic every Tuesday, a place of worship on Fridays, and a protest site once produces a pattern-of-life map more detailed than most GPS tracks, because it is collected 24/7 by the carrier regardless of the phone's own settings.
3. **Composability**: CDRs joined with credit-card records, transit fares, and license-plate reads yield a dossier no single dataset could provide. The NSA's own bulk collection under Section 215 produced records for essentially all US call detail for years, as revealed in 2013; the program was ruled unlawful by the Federal court in *ACLU v. Clapper* (2015) and the USA FREEDOM Act ended bulk CDR collection in 2015, replacing it with targeted production under specific authority.

### Location metadata at scale

Location data brokers aggregate signals from hundreds of thousands of apps. A 2021 investigation found that data sold commercially could place devices at sensitive locations — reproductive health clinics, places of worship, addiction treatment centers — enabling the kind of retrospective tracking that the Supreme Court addressed in *Carpenter v. United States* (2018), holding that historical cell-site location information requires a warrant because it "provides an all-encompassing record of the holder's whereabouts."

## Documented cases and systems

### United States

- **PRISM** (revealed 2013): upstream collection of communications content from internet companies under Section 702 of FISA. Companies contested the characterization but confirmed they received directives.
- **Upstream collection**: tapping fiber-optic cables at internet exchange points — bulk, untargeted, content-inclusive. XKEYSCORE (documented by Snowden in GCHQ materials) allowed analysts to query by email, IP, phone number, or even characteristic strings in content.
- **Fusion centers**: post-9/11 state-fusion centers aggregate federal, state, and local intelligence; Government Accountability Office reviews found persistent problems with privacy violations and low investigative value.
- **Facial recognition networks**: Clearview AI scraped billions of images from social media to build a face-search database sold to law enforcement; multiple states and the EU have restricted or banned its use by police.
- **Ring/Neighbors**: doorbell-camera footage shared with police through a private platform, blurring the line between corporate and state surveillance.

### China

China operates the most comprehensive integrated surveillance system: **Skynet**/**Sharp Eyes** camera networks with facial and gait recognition, the **social credit system** (a patchwork of local and sectoral scoring schemes rather than a single unified score, as commonly misreported), **Golden Shield** internet filtering and monitoring, and mandatory real-name registration for phones and internet accounts. The 2022 White Paper protests and subsequent surveillance of protesters illustrated both the system's reach and the limits of totalizing control.

### Corporate exemplars

- **Adtech RTB**: the real-time bidding ecosystem exposes users' inferred interests to thousands of bidders per page load — surveillance as the business model itself.
- **Workplace productivity AI**: tools that capture keystrokes, screenshots, and "attention scores" represent surveillance internalized into employment; the EU's Works Council system and German case law impose proportionality limits largely absent in US law.
- **Wearables and smart-home devices**: always-on microphones and cameras normalize ambient sensing; vendor access and law-enforcement portals turn domestic spaces into queryable archives.

## Chilling effects: theory and evidence

The chilling effect is surveillance's primary democratic harm even absent any punishment: people alter behavior because they cannot know when they are watched or what counts as suspicious.

**Evidence base.** After the Snowden revelations, a 2013–2014 survey-based literature (e.g., Penney, "Chilling Effects: Online Surveillance and Wikipedia Use," 2016) found measurable declines in pageviews to politically sensitive Wikipedia articles in the weeks following disclosure — evidence that surveillance awareness changes information-seeking. Studies of journalists, lawyers, and activists document systematic self-censorship in client communications. The mechanism is not paranoia but rational response to documented cases: sources refusing to talk to reporters, activists encrypting innocuous messages, and ordinary users avoiding searches on sensitive topics.

**Structural chilling** is subtler: when platforms know their users are watched, they over-remove borderline content (as documented in platform transparency reports and "over-removal" studies of DSA implementation); when employers know workers are monitored, workers optimize for the metric rather than the mission — Goodhart's law applied to human behavior under surveillance.

## The security–privacy balance: a structured analysis

### The strongest case for surveillance

Counterterrorism and serious-crime investigation benefit from capabilities that privacy-respecting architectures cannot easily replicate: retrospective queries ("who was near X on date Y?"), network analysis (who associates with whom?), and real-time alerting on watchlisted individuals. The 9/11 Commission identified intelligence-sharing failures that fusion centers and data integration were meant to fix. Absent any surveillance, investigators face an evidentiary desert for sophisticated adversaries.

### The strongest case against

- **Empirical underperformance**: official reviews (US PCLOB reports, UK Investigatory Powers Commissioner reports, German parliamentary inquiries into NSA cooperation) repeatedly found bulk programs produced few unique investigative leads relative to their intrusiveness.
- **Disparate impact**: facial recognition error rates vary by demographics (Gender Shades, 2018), so mass deployment systematically misidentifies some populations at higher rates — surveillance burden falls unevenly.
- **Mission creep**: systems built for terrorism are routinely repurposed for drug enforcement, immigration, and petty crime. The US "wall" separating foreign-intelligence and domestic-law-enforcement surveillance eroded repeatedly after 2001.
- **Insider and function creep**: classified programs have been abused — the DEA's parallel construction scandal (2013) involved the agency using NSA-collected data in ordinary criminal cases while concealing its origin from courts.

### Where the balance is actually struck

The honest assessment is that the balance is struck politically, not technically: legislatures set collection authorities, courts set warrant thresholds (with persistent disagreement — the third-party doctrine vs. Carpenter), and oversight bodies (PCLOB, Inspectors General, parliamentary committees) have varying independence and resources. The technical architecture determines what is *possible*; law determines what is *permitted*; culture determines what is *normalized*.

## Self-surveillance and the quantified self

A frequently overlooked cell of the typology is **self-surveillance**: voluntary tracking of one's own behavior — step counts, sleep scores, screen time, location history — via wearables and quantified-self apps. Unlike state or corporate surveillance, self-tracking is chosen and often pleasurable; yet it internalizes the surveillant gaze most completely, because the watcher and the watched are the same person. The ethical questions are distinctive: Does gamified self-optimization produce anxiety or distorted behavior (orthosomnia — pursuing wearable sleep scores at the expense of actual sleep)? Who owns the intimate behavioral record — the user, the device vendor, or insurers who purchase it? And does voluntary self-surveillance normalize the norms of constant measurement that then justify external monitoring ("you already track yourself; why object to your employer?")? The quantified-self literature treats self-tracking as a technology of the self in Foucault's sense: a practice through which subjects constitute themselves as objects of knowledge — here, as optimization problems.

## Doctrinal foundations: how law frames surveillance

### The reasonable-expectation test

US Fourth Amendment doctrine centers on the **reasonable expectation of privacy** test from *Katz v. United States* (1967): a search occurs when the government intrudes on an area or matter in which the subject has exhibited an actual (subjective) expectation of privacy that society is prepared to recognize as reasonable (objective). Applied to digital surveillance, *Carpenter* held that historical cell-site location records are protected because their comprehensiveness — "not the kind of data point that leaves a trail of crumbs to follow" but an "all-encompassing record" — makes the reasonable-expectation analysis different from isolated disclosures. The **third-party doctrine** (*Smith v. Maryland*, 1979; *United States v. Miller*, 1976) holds that information voluntarily conveyed to third parties loses Fourth Amendment protection — the doctrinal basis on which the government initially claimed no warrant was needed for CDRs. *Carpenter* carved back the doctrine for comprehensive digital records but left it intact for many other data types, producing ongoing doctrinal instability as new sensing modalities (smart meters, connected vehicles, smart speakers) generate data categories courts have not yet classified.

### The proportionality framework (Europe)

EU and Council of Europe law frame surveillance through **proportionality**: interference with privacy must be prescribed by law, pursue a legitimate aim, and be necessary and proportionate in a democratic society. The European Court of Human Rights applies this in cases like *Big Brother Watch v. United Kingdom* (2021), which found aspects of UK bulk interception incompatible with the European Convention because safeguards against abuse were inadequate. The proportionality test differs from the US approach by requiring affirmative justification of necessity — a structural difference that produces systematically stricter limits on bulk collection in Europe.

### Evaluating a surveillance system

A defensible evaluation framework asks six questions of any proposed system:

1. **Necessity**: Is surveillance necessary to achieve the stated aim, or would less intrusive means suffice?
2. **Proportionality**: Is the scope of collection proportionate to the threat or problem addressed?
3. **Minimization**: Are collection, retention, and access limited to what is strictly required?
4. **Oversight**: Is there independent, resourced oversight with real powers to investigate and sanction?
5. **Transparency**: Are affected persons and the public informed about the system's existence and rules — and are exceptions justified?
6. **Remedy**: Can individuals challenge collection, access decisions, and errors, and obtain correction or deletion?

## Exercises and discussion questions

1. **Analytical**: Choose one surveillance program (PRISM, Section 215 CDR collection, China's Sharp Eyes, or your country's equivalent). Identify which cells of the typology table it occupies and which legal instrument authorizes it.
2. **Quantitative**: Using the de Montjoye et al. result that four spatiotemporal points uniquely identify 95% of mobility traces, argue why "anonymized" location data sold by brokers cannot be made safe by adding noise without destroying utility — and relate this to the privacy-utility trade-off in differential privacy.
3. **Comparative**: Compare the US warrant-based model (Carpenter) with the EU ePrivacy/GDPR model for location data. Which better protects against retrospective pattern-of-life surveillance, and at what cost to law-enforcement capability?
4. **Design**: Propose a surveillance oversight mechanism for a municipal CCTV + facial recognition deployment that satisfies transparency, proportionality, and accountability requirements. What metrics would you publish?
5. **Ethical**: Does the panopticon model apply to surveillance one does not know exists? Argue whether covert surveillance produces the same chilling effect as overt surveillance, citing the Penney result.

## Further reading

- Zuboff, S. *The Age of Surveillance Capitalism* (2019) — the definitive account of corporate surveillance economics.
- Lyon, D. *The Electronic Eye* (2001) and *Surveillance Studies* (2007) — surveillance theory foundations.
- Greenwald, G. *No Place to Hide* (2014) — journalistic account of NSA programs.
- Foucault, M. *Discipline and Punish* (1975) — panopticism.
- Haggerty, K. & Ericson, R. "The Surveillant Assemblage," *British Journal of Sociology* (2000).
- Penney, J. W. "Chilling Effects: Online Surveillance and Wikipedia Use," *Berkeley Technology Law Journal* (2016).
- *Carpenter v. United States*, 585 U.S. ___ (2018); *Katz v. United States*, 389 U.S. 347 (1967); *United States v. Jones*, 565 U.S. 400 (2012).

## Assessment

Surveillance is a powerful tool with significant benefits and risks. The challenge is balancing security and privacy, ensuring oversight and accountability, and preventing mission creep. The surveillance state concept highlights the risks of unchecked surveillance power. The future will require careful regulation, transparency, and public debate about the appropriate limits of surveillance.
