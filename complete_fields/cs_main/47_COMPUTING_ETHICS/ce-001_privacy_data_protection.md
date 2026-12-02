---
id: ce-001
title: "Privacy, Data Protection, and Surveillance"
domain: computing_ethics
subdomain: privacy
abstract: "Privacy is the right to control personal information and be free from unwanted observation. This treatise covers privacy theory (Westin, Nissenbaum), privacy threats in digital systems (data collection, surveillance, profiling), privacy-enhancing technologies (encryption, anonymization, differential privacy), and the regulatory landscape (GDPR, CCPA, surveillance law)."
keywords: [privacy, data protection, surveillance, GDPR, CCPA, encryption, anonymization, differential privacy, profiling, consent]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Westin, 'Privacy and Freedom' (1967)", "Nissenbaum, 'Privacy in Context' (2010)", "GDPR (EU 2016/679)", "Solove, 'Understanding Privacy' (2008)"]
evidence_class: widely_accepted_practice
related: [ce-002, ce-005]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/47_COMPUTING_ETHICS/ce-001_privacy_data_protection.md
document_type: document
last_reviewed: 2026-11-25
---

# Privacy, Data Protection, and Surveillance

Privacy is the right to control personal information and be free from unwanted observation. In the digital age, privacy faces unprecedented threats: pervasive data collection, algorithmic profiling, and state surveillance. This treatise covers privacy theory, threats, protections, and the regulatory landscape.





## Privacy theory

### Westin's definition

Alan Westin (1967) defined privacy as "the claim of individuals, groups, or institutions to determine for themselves when, how, and to what extent information about them is communicated to others." Privacy is the ability to control information about oneself.

### Nissenbaum's contextual integrity

Helen Nissenbaum (2010) proposed **contextual integrity**: privacy is not about secrecy but about appropriate information flows. Information that is appropriate in one context (doctor-patient) may be inappropriate in another (advertising). Privacy violations occur when information flows violate contextual norms.

### Types of privacy

- **Informational privacy**: control over personal information.
- **Bodily privacy**: control over one's body and physical space.
- **Communicative privacy**: control over one's communications.
- **Associational privacy**: freedom of association without surveillance.

## Privacy threats in digital systems

### Data collection

Organizations collect vast amounts of personal data:

- **Behavioral tracking**: websites, apps, and services track user behavior.
- **Location tracking**: GPS, WiFi, cell towers, beacons.
- **Biometric data**: fingerprints, face recognition, voiceprints.
- **Social data**: social media posts, connections, interactions.
- **Financial data**: purchases, transactions, credit history.

### Surveillance

- **Government surveillance**: NSA, GCHQ, and other intelligence agencies.
- **Corporate surveillance**: data brokers, ad networks, social media platforms.
- **Workplace surveillance**: employee monitoring, productivity tracking.
- **Public surveillance**: CCTV, facial recognition, license plate readers.

### Profiling and discrimination

Algorithmic profiling can lead to discrimination:

- **Credit scoring**: algorithmic decisions about creditworthiness.
- **Insurance**: risk assessment based on data.
- **Employment**: resume screening, hiring algorithms.
- **Criminal justice**: risk assessment, predictive policing.

## Privacy-enhancing technologies

### Encryption

- **End-to-end encryption**: only sender and receiver can read messages (Signal, WhatsApp).
- **Encryption at rest**: data encrypted in storage.
- **Encryption in transit**: data encrypted during transmission.

### Anonymization

- **Data anonymization**: removing personally identifiable information.
- **Pseudonymization**: replacing identifiers with pseudonyms.
- **K-anonymity**: ensuring each record is indistinguishable from k-1 others.
- **Differential privacy**: adding noise to queries to protect individual privacy.

### Privacy by design

- **Data minimization**: collect only necessary data.
- **Purpose limitation**: use data only for stated purposes.
- **Consent**: obtain informed consent.
- **Right to erasure**: delete data on request.

## Regulatory landscape

### GDPR (EU)

The General Data Protection Regulation (2018) is the most comprehensive privacy regulation:

- **Lawful basis**: consent, contract, legitimate interest, etc.
- **Data subject rights**: access, rectification, erasure, portability.
- **Data protection officer**: required for large organizations.
- **Penalties**: up to 4% of global revenue or €20 million.

### CCPA/CPRA (California)

The California Consumer Privacy Act (2020) and California Privacy Rights Act (2023) provide similar rights:

- **Right to know**: what data is collected.
- **Right to delete**: delete personal information.
- **Right to opt-out**: opt out of sale of personal information.
- **Right to non-discrimination**: no discrimination for exercising rights.

### Other regulations

- **PIPEDA** (Canada): Personal Information Protection and Electronic Documents Act.
- **LGPD** (Brazil): Lei Geral de Proteção de Dados.
- **PDPA** (Singapore): Personal Data Protection Act.
- **HIPAA** (US): Health Insurance Portability and Accountability Act.

## Surveillance and privacy

### Government surveillance

- **PRISM** (2013): NSA surveillance program revealed by Snowden.
- **Bulk collection**: mass collection of communications metadata.
- **FISA warrants**: surveillance of foreign targets.

### Corporate surveillance

- **Data brokers**: companies that collect and sell personal data.
- **Adtech**: real-time bidding and tracking.
- **Social media**: platform surveillance for engagement and advertising.

### Workplace surveillance

- **Employee monitoring**: keystroke logging, screen capture, location tracking.
- **Productivity tracking**: time tracking, activity monitoring.
- **AI surveillance**: algorithmic monitoring of employee behavior.

## Formalizing privacy

### Privacy as control: a working model

Westin's definition can be operationalized. Let a data subject $D$ hold a set of personal facts $F = \{f_1, f_2, \ldots, f_n\}$. Each fact has an associated **sensitivity** $s_i \in [0,1]$ and a set of **authorized recipients** $A_i$. Privacy is preserved when, for every $f_i$, every disclosure event $E$ satisfies $E \subseteq A_i$; that is, information flows only to parties the subject has authorized. A privacy violation is an event in which $f_i$ reaches an unauthorized party, or is used for a purpose outside the scope of the original authorization — a formulation closely aligned with Nissenbaum's contextual integrity, where the "context" determines which flows are appropriate.

This model makes three commitments explicit:

1. **Privacy is about flows, not secrecy.** A person may willingly disclose salary to an employer (context: employment) while objecting to the same figure appearing in an advertising profile (context: commerce). The fact is not secret in the absolute sense; the *flow* is inappropriate.
2. **Authorization is scoped.** Consent obtained for purpose $P$ does not authorize purpose $Q$. This is why GDPR's "purpose limitation" principle matters technically, not just legally: a system that logs consent narrowly but reuses data broadly has violated the model even if every individual data point was once "consented to."
3. **Inferences count.** Even if raw facts never leave the system, derived inferences (e.g., inferring political affiliation from browsing history) can constitute disclosures. Formal privacy accounts must therefore consider not just stored data but the information content of outputs.

![Bayesian update: prior × likelihood → posterior](assets/bayes.png) <!-- asset:cs_main-bayes.png -->

### Solove's taxonomy of privacy harms

Daniel Solove's *Understanding Privacy* (2008) is the standard reference for categorizing privacy harms in information systems. His taxonomy distinguishes four broad harm types:

- **Information collection**: surveillance, interrogation, information processing. Merely gathering data changes the subject's relationship to the collector — the "panopticon effect" — even if nothing is done with it.
- **Information processing**: aggregation, identification, insecurity, secondary use, exclusion. Aggregation combines innocuous facts into revealing profiles; secondary use applies data to purposes the subject did not anticipate.
- **Information dissemination**: breach of confidentiality, disclosure, exposure, increased accessibility, blackmail, distortion, intrusion.
- **Invasion**: decisional interference (when profiling forecloses options, e.g., a credit algorithm that never explains a denial) and intrusion into seclusion.

Solove's key contribution is that privacy harms are often *structural and cumulative*: no single data collection is catastrophic, but the architecture of collection, aggregation, and reuse produces harm that no individual transaction reveals. This reframes privacy engineering from "protect each data point" to "design the information flows."

## Anonymization, pseudonymization, and their limits

### K-anonymity

A dataset satisfies **$k$-anonymity** if, for every combination of quasi-identifier values in the released table, there are at least $k$ records sharing those values. Quasi-identifiers are attributes — age, ZIP code, gender, purchase history — that could be linked to external data.

**Worked example.** Suppose a hospital releases a microdata table with attributes {ZIP, age, gender, diagnosis}. A record with ZIP=02139, age=34, gender=F is unique. An attacker who knows "a 34-year-old woman in ZIP 02139 was hospitalized" can identify the record. To achieve 2-anonymity, generalize age to a range (30–39) and ZIP to the first three digits (021***) until every equivalence class contains ≥2 records. The cost: the released data is coarser.

K-anonymity fails in three ways:

- **Homogeneity attack**: if all $k$ records in a class share the same sensitive attribute (e.g., all have HIV), knowing membership reveals the sensitive value.
- **Background knowledge attack**: an attacker with auxiliary knowledge can single out a record even within a large equivalence class.
- **It is not robust to composition**: multiple anonymized releases can be joined to re-identify individuals.

### L-diversity and t-closeness

**$l$-diversity** (Machanavajjhala et al., 2007) extends k-anonymity by requiring each equivalence class to contain at least $l$ "well-represented" values of the sensitive attribute. **$t$-closeness** further requires the distribution of sensitive values in each class to be within distance $t$ of the global distribution. These are refinements; none fully solves re-identification, which is why modern practice favors differential privacy for aggregate queries.

### Pseudonymization vs. anonymization

Pseudonymization replaces direct identifiers with tokens (hashes, random IDs) but retains a re-identification key. Under GDPR, pseudonymized data is still personal data — the controller can re-identify it. True anonymization removes the possibility of re-identification by anyone, including the controller. The distinction is legally consequential: anonymized data falls outside GDPR's scope; pseudonymized data does not.

### Re-identification evidence

Empirical work shows how fragile "anonymous" data is. The classic demonstration: merging an anonymized medical dataset with a voter registration file re-identified Governor William Weld of Massachusetts (Sweeney, 1997). More recently, de Montjoye et al. (2013) showed that four spatiotemporal points uniquely identify 95% of individuals in a mobility dataset of 1.5 million people. Location traces, browsing histories, and even "anonymized" purchase records carry enough entropy for re-identification; this is a fundamental information-theoretic constraint, not a fixable implementation flaw.

## Differential privacy: definition and a worked example

### Definition

A randomized mechanism $\mathcal{M}$ satisfies **$\varepsilon$-differential privacy** if, for every pair of neighboring datasets $D$ and $D'$ (differing in exactly one record) and every measurable output set $S$:

$$\Pr[\mathcal{M}(D) \in S] \le e^{\varepsilon} \cdot \Pr[\mathcal{M}(D') \in S]$$

Intuitively: an observer cannot tell, with high confidence, whether any single individual's data was in the input. $\varepsilon$ is the privacy budget — smaller is more private; $\varepsilon = 0$ gives identical output distributions (total privacy, no utility). Values around $\varepsilon \le 1$ are commonly cited as a reasonable regime, though the "right" budget is context-dependent.

### Mechanisms

- **Laplace mechanism**: for a numeric query $f$ with sensitivity $\Delta f = \max_{D \sim D'} |f(D) - f(D')|$, release $f(D) + \mathrm{Lap}(\Delta f / \varepsilon)$, where $\mathrm{Lap}(b)$ draws from the Laplace distribution with scale $b$.
- **Randomized response**: each respondent answers truthfully with probability $p$ and flips a coin otherwise; the aggregate is corrected statistically. Used in surveys and census-style collection.
- **Exponential mechanism**: for non-numeric outputs (e.g., choosing a histogram bin), sample output $o$ with probability proportional to $\exp(\varepsilon \cdot u(D, o) / (2\Delta u))$ where $u$ is a utility function.

### Worked example

Suppose a hospital wants to release the count of patients with a rare disease, $f(D) = 37$, with sensitivity $\Delta f = 1$ (adding/removing one patient changes the count by at most 1). With $\varepsilon = 1$, add noise drawn from $\mathrm{Lap}(1)$ — a distribution with density $\frac{1}{2}e^{-|x|}$, which places substantial mass near 0 but has heavy tails. A plausible release might be 38.2 → rounded 38, or 41. The privacy guarantee: whether or not patient P (who has the disease) was in the dataset, the probability of releasing any particular noisy value changes by at most a factor of $e^1 \approx 2.718$.

### Composition and the privacy budget

Differential privacy composes: if mechanism $\mathcal{M}_1$ is $\varepsilon_1$-DP and $\mathcal{M}_2$ is $\varepsilon_2$-DP on the same data, running both yields $(\varepsilon_1 + \varepsilon_2)$-DP (basic composition). Advanced composition gives $\varepsilon' = \sqrt{2k\ln(1/\delta)}\,\varepsilon + k\varepsilon(e^\varepsilon - 1)$ for $k$ mechanisms with failure probability $\delta$ — roughly $O(\sqrt{k})$ rather than $O(k)$. This is why production systems (Apple's local DP, Google's RAPPOR, the US Census Bureau's 2020 release) maintain a **privacy budget ledger**: each query consumes budget, and the total across all queries is capped.

## The privacy threat landscape, organized

| Threat vector | Mechanism | Example harms | Primary defenses |
|---|---|---|---|
| Behavioral tracking | Cookies, fingerprinting, SDK telemetry | Cross-site profiling, ad targeting | ETPs, consent banners (weak), browser partitioning |
| Location tracking | GPS, WiFi positioning, cell towers, BLE beacons | Stalking, movement inference, pattern-of-life | OS-level location controls, DP location services |
| Data brokerage | Aggregation and resale of personal records | Identity theft, discriminatory targeting | State broker registries, deletion rights (CCPA) |
| Biometric collection | Face recognition, gait, voiceprints | Mass identification, irreversible credential leak | Moratoria, accuracy audits, template protection |
| IoT eavesdropping | Always-on microphones/cameras | Domestic privacy invasion | Local processing, hardware kill switches |
| Workplace monitoring | Keystroke logs, screen capture, badge data | Chilling effects, discriminatory productivity scores | Works councils (EU), proportionality limits |
| Inference attacks | Linking anonymized datasets, model inversion | Re-identification, attribute disclosure | DP training, federated learning, data minimization |
| Government access | Subpoenas, national security letters, bulk collection | Chilling effects, bulk surveillance | Warrant requirements, minimization procedures |

## Privacy engineering in practice

### Privacy by design and default (PbD)

Ann Cavoukian's seven principles remain the canonical framework: proactive not reactive; privacy as the default; privacy embedded in design; full functionality (positive-sum, not zero-sum); end-to-end security; visibility and transparency; respect for user privacy. In engineering terms, PbD translates to:

- **Data minimization**: collect the smallest dataset that serves the purpose. Every retained field is a liability surface.
- **Purpose binding**: tag each record with its authorized purposes; enforce at the query layer, not just in policy documents.
- **Retention limits**: automatic expiry. Data that is deleted cannot be breached.
- **Locality**: process data on-device where feasible (on-device ML, local search indexes).

### PET landscape

| Technology | What it protects | Limitation |
|---|---|---|
| TLS/HTTPS | Content in transit | Metadata still visible; endpoints still see plaintext |
| E2E encryption (Signal protocol) | Message content | Metadata (who, when, how often) exposed |
| Tor / mix networks | Network-layer identity | Endpoint correlation, traffic analysis |
| VPN | IP address from ISP | VPN provider sees traffic; does not anonymize accounts |
| Federated learning | Raw data stays on device | Gradients can leak information; requires secure aggregation |
| Secure enclaves (SGX/TrustZone) | Computation integrity | Side channels, attestation trust in vendor |
| Differential privacy | Aggregate query outputs | Utility loss; budget management complexity |
| Zero-knowledge proofs | Predicate truth without revealing witness | Proving system complexity; not a general privacy tool |

### Organizational measures

Technical PETs fail without governance: data protection impact assessments (DPIAs) before new processing, records of processing activities, breach notification procedures (GDPR requires notification within 72 hours), and data protection officers where mandated. The engineering and legal layers must be co-designed — a perfectly encrypted database is still a violation if it was collected without lawful basis.

## Exercises and discussion questions

1. **Formal**: A dataset has 1,000 records. Using Laplace mechanism with $\varepsilon = 0.5$ and sensitivity 1, compute the probability that the noisy count differs from the true count by more than 3. (Hint: $\Pr[|\mathrm{Lap}(b)| > t] = e^{-t/b}$.)
2. **Applied**: A fitness app claims its "anonymized" dataset of workout times and locations is safe to sell. Using the re-identification evidence above, argue why this claim is likely false and propose a DP-based alternative with a concrete privacy budget.
3. **Ethical**: Nissenbaum's contextual integrity says context determines appropriate flows. Construct a case where the *same* data flow is appropriate in one context and a violation in another, and identify which technical controls could enforce the distinction.
4. **Regulatory**: Compare GDPR's "legitimate interest" lawful basis with CCPA's "business purpose" framing. Where do they diverge in practice, and which is more protective of the data subject?
5. **Design**: Sketch a privacy-by-design architecture for a city bike-share system that must release aggregate usage statistics to planners without enabling tracking of individual riders.

## Further reading

- Solove, D. J. *Understanding Privacy* (Harvard University Press, 2008) — the standard taxonomy of privacy harms.
- Nissenbaum, H. *Privacy in Context: Technology, Policy, and the Integrity of Social Life* (Stanford University Press, 2010) — contextual integrity framework.
- Dwork, C. & Roth, A. "The Algorithmic Foundations of Differential Privacy," *Foundations and Trends in Theoretical Computer Science* (2014) — the definitive DP reference.
- Westin, A. F. *Privacy and Freedom* (Atheneum, 1967) — the foundational definition.
- Regulation (EU) 2016/679 (GDPR), full text; California Civil Code §§1798.100–199.100 (CCPA/CPRA).
- Sweeney, L. "k-Anonymity: A Model for Protecting Privacy," *International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems* (2002).

## Landmark cases and historical context

Privacy law and practice did not begin with the internet. Warren and Brandeis's 1890 Harvard Law Review article "The Right to Privacy" argued that emerging photography and newspaper technology required recognizing a right "to be let alone" — the doctrinal ancestor of modern informational privacy. The US Fourth Amendment's protection against unreasonable searches was extended to electronic surveillance in *Katz v. United States* (1967), which held that privacy attaches to contexts where a person has a "reasonable expectation of privacy," not merely to physical spaces.

In the digital era, several events defined the field. The 2013 Snowden disclosures revealed bulk metadata collection programs (e.g., the NSA's collection of telephone records under Section 215 of the PATRIOT Act), which the US Supreme Court partially curtailed in *United States v. Jones* (2012, GPS tracking) and *Carpenter v. United States* (2018, cell-site location records require a warrant). The European Court of Justice's *Google Spain* (2014) decision established the "right to be forgotten," later codified in GDPR Article 17. The Cambridge Analytica scandal (2018) demonstrated how psychological profiles built from social media data could be weaponized for political targeting, catalyzing GDPR enforcement and the CCPA's passage. Each case illustrates the same pattern: a new sensing or inference capability outpaces legal categories, then law adapts — usually after harm has occurred.

## Assessment

Privacy is a fundamental right threatened by pervasive data collection and surveillance. The regulatory landscape is evolving rapidly, but enforcement remains challenging. Privacy-enhancing technologies provide tools for protection, but true privacy requires both technical measures and legal frameworks. The tension between privacy and other values (security, innovation, convenience) is ongoing.
