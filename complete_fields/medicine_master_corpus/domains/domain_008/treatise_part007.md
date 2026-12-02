---
title: "DOMAIN 08 — HUMAN GENETICS AND MEDICAL GENOMICS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_008/treatise_part007.md
document_type: treatise
last_reviewed: 2026-11-30
department: "II — Biological Sciences"
domain: 08 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 007"
blueprint_reference: "`blueprint/department_02_biological.md` (Domain 8)"
---
# DOMAIN 08 — HUMAN GENETICS AND MEDICAL GENOMICS

## Treatise on Heredity, Chromosomes, Genetic Variation and the Clinical Application of Genomics

**Department:** II — Biological Sciences
**Domain:** 08 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 007
**Blueprint reference:** `blueprint/department_02_biological.md` (Domain 8)

---

## TREATISE — PART 007: DEEP DIVE — THE ETHICS, LAW AND SOCIETY OF GENETICS: THE ELSI CHAPTER

*This installment treats the ethical, legal and social implications of genetics as a domain in its own right — not an appendix to the science but a body of scholarship, law and policy that has shaped how genomics is practiced. It covers the ELSI research program's origins and structure; genetic privacy and discrimination in the United States (GINA), Europe (GDPR), Canada and beyond; the re-identification problem; consent models for biobanks and genomic databases; the ownership of one's genome; the ethics of incidental and secondary findings; testing in minors and vulnerable populations; the reproductive ethics of PGT, mitochondrial donation and germline editing; population screening and the history of exploitation in genetic research; direct-to-consumer regulation; gene editing governance including the He Jiankui affair; genetic essentialism and forensic genealogy; and the unresolved questions that will define the next decade.*

---

### 14.1 ELSI as a field: the social science of genomics

The Ethical, Legal and Social Implications (ELSI) program is one of the most unusual features of modern genetics. Established in 1989–1990 by the US Congress as a mandated component of the Human Genome Project — roughly 3–5% of the NHGRI budget was set aside for research into the societal consequences of genomics — ELSI institutionalized the idea that genetic technology cannot be developed without parallel inquiry into its human consequences. The program has funded thousands of studies across four decades, producing a literature that spans bioethics, law, sociology, anthropology, psychology, economics and policy.

ELSI's core insight is that genomics is *exceptional* among medical technologies in ways that generate distinctive ethical problems:

1. **The genome is identifying.** A genome is not anonymous — it is a unique identifier that cannot be changed, and it reveals information about relatives who never consented to testing.
2. **The genome is predictive, not just diagnostic.** It reveals future risk — for disease, for drug response, for ancestry — before any symptom exists.
3. **The genome is immutable and transmissible.** Unlike a blood test, a genome persists across a lifetime and can be passed to descendants.
4. **The genome is dual-use.** The same data that guides therapy can be used for discrimination, surveillance or forensic identification.
5. **The genome is relational.** Learning one's own genome necessarily reveals information about biological relatives — the "genetic information is familial" problem that no individual consent can fully resolve.

ELSI research has produced frameworks, guidelines and laws — the ACMG secondary findings recommendations, GINA, GDPR's genetic-data provisions, the WHO gene-editing governance framework — but it has also revealed that law and ethics lag technology by decades. The recurring pattern is: a technology emerges (DTC testing, polygenic scores, CRISPR, forensic genealogy), society deploys it faster than governance develops, harms accumulate, and regulation follows belatedly. ELSI's ambition is to break that cycle by anticipating harms before they are widespread — the "upstream" approach that distinguishes it from retrospective bioethics.

**The ELSI research agenda** has coalesced around recurring themes: privacy and discrimination; consent and return of results; the clinical integration of genomic information; equity and access; reproductive and germline ethics; gene editing; and the governance of emerging technologies. The chapters that follow treat each in turn.

---

### 14.2 Genetic privacy: the legal landscape

**The United States — GINA and its gaps.** The Genetic Information Nondiscrimination Act of 2008 (GINA) is the centerpiece of US genetic privacy law. Title I prohibits health insurers from using genetic information in underwriting — they cannot require genetic testing, request test results, or charge higher premiums based on genetic risk. Title II prohibits employers from using genetic information in hiring, promotion or termination, and restricts employers from requesting or requiring genetic tests. GINA also prohibits insurers from requesting or requiring genetic tests as a condition of coverage.

GINA's scope is narrower than its name suggests:

- **It does not cover life, long-term care, or disability insurance.** These remain the largest gaps — a *BRCA1* carrier can be denied life insurance or charged prohibitive premiums in most states, and long-term care insurance underwriting routinely uses family history and genetic test results.
- **It does not cover the military, workers' compensation, or the Indian Health Service.** The military can use genetic information in readiness determinations.
- **It applies only to employers with 15+ employees** (same threshold as other federal employment laws).
- **It covers genetic information but not genetic *databases*.** A genome deposited in a research biobank or commercial database may be governed by different rules; GINA regulates *use* in insurance and employment, not *storage* or *sharing*.
- **It does not prohibit discrimination by entities that are not insurers or employers** — schools, landlords, adoption agencies, and other actors operate in a patchwork of state laws.
- **It protects against *use*, not *collection*.** Employers and insurers cannot act on genetic information but face limited restrictions on collecting it in the first place (GINA restricts employers from requesting it; HIPAA restricts health plans' use of PHI).

**State laws.** A patchwork of state genetic privacy laws supplements GINA — some stronger (Massachusetts, Illinois prohibit genetic discrimination in more contexts), some weaker. The result is that genetic privacy protection in the US depends on where one lives, what kind of insurance one has, and whether the discriminating entity falls under GINA's narrow coverage.

**HIPAA and the PHI problem.** The Health Insurance Portability and Accountability Act treats genetic information as protected health information (PHI) when held by covered entities (health plans, providers, clearinghouses) — but with critical gaps. HIPAA regulates *use and disclosure* of PHI but does not prohibit insurers from using genetic information for underwriting decisions outside GINA's scope; it does not regulate direct-to-consumer companies (which are not covered entities); and it does not prevent re-identification of de-identified genomic data. The 2013 HIPAA Omnibus Rule added genetic information to the PHI definition explicitly, but the fundamental limitation remains: HIPAA governs *health care transactions*, not the broader data ecosystem in which genomic data now flows.

**The re-identification problem.** Genomic data cannot be reliably anonymized. Gymrek and colleagues (2013) demonstrated that Y-chromosome STR profiles — routinely collected in forensic databases — could identify surnames by matching Y-STR haplotypes to public genealogical databases, recovering surnames for ~12% of male participants in a study. Erlich and colleagues (2018) showed that even *autosomal* SNP data from research participants could be re-identified by matching to consumer databases (23andMe, FamilyTreeDNA) at rates exceeding 60% for European-ancestry participants. The implications are profound: a "de-identified" genome in a research database can potentially be linked to a named individual through public genetic databases — meaning that consent for genomic research cannot promise anonymity in any strong sense. This has driven policy toward **data use agreements**, **controlled-access databases** (dbGaP, EGA), and **cryptographic approaches** (homomorphic encryption, secure enclaves) rather than naive anonymization.

**International frameworks.** The European Union's General Data Protection Regulation (GDPR) classifies genetic data as a "special category" of personal data (Article 9) — prohibiting processing except under explicit consent or substantial public interest, with stricter requirements for health data. GDPR's extraterritorial reach (it applies to any entity processing EU residents' data) gives it global influence, though enforcement against US companies has been inconsistent. The GDPR also grants rights that genomic data strains: the right to erasure ("right to be forgotten") is nearly meaningless for genomic data already shared or incorporated into research; the right to explanation for automated decisions is unclear for polygenic risk scores; and data portability for genomic data raises questions about who owns the reference genome against which variants are called. Other frameworks — Canada's Genetic Non-Discrimination Act (2017, struck down in part by the Supreme Court in 2024 on federalism grounds), the UK's Human Tissue Act and Data Protection Act, Australia's Privacy Act — create a fragmented global landscape in which a genome's legal protection depends on where it was collected, where it is stored, and which jurisdiction's law applies.

---

### 14.3 Consent: the hardest problem in genomics

Consent is the foundation of ethical research and clinical practice, but genomic consent is uniquely difficult because the object of consent — the genome — is simultaneously individual, familial, future-oriented and irreversible.

**Broad versus tiered versus dynamic consent.** Traditional informed consent specifies a particular study, a particular use, a particular duration. Genomic research operates differently: a biobank sample may be used for hundreds of future studies over decades, by researchers not yet born, for questions not yet conceived. Three models have emerged:

- **Broad consent** — consent to unspecified future research within broad categories; used by UK Biobank, All of Us, and many large cohorts. Maximizes research flexibility but strains the "specific and informed" requirement of traditional consent — participants cannot know what they are agreeing to.
- **Tiered consent** — participants choose among predefined categories of use (e.g., disease research yes, commercial research no, return of results yes). Attempts to balance flexibility and specificity; used by some biobanks and the NIH All of Us program's tiered approach.
- **Dynamic consent** — digital platforms allowing participants to change preferences over time as new uses emerge; theoretically ideal but practically challenging at scale and requires ongoing engagement infrastructure.

The empirical evidence on participant preferences is mixed: studies show that most participants prefer broad consent for genomic research (accepting that future uses cannot be specified) provided they trust the governance framework, but a substantial minority want granular control or want to exclude specific uses (e.g., insurance, law enforcement, commercial exploitation). The challenge is that consent preferences are not stable — what a participant consents to at enrollment may differ from what they would choose after learning results or after a public controversy (e.g., the Havasupai case below).

**Return of results.** Should research participants receive their genomic findings? The debate mirrors the clinical secondary-findings debate (Section 14.5) but is complicated by the research context: there is no treating physician, no clinical-grade confirmation, and no clear obligation — research results are typically not validated to clinical standards. Policies range from no return (most biobanks) to targeted return of actionable findings (All of Us returns ACMG SF v3.2 findings and some cancer-predisposition findings) to participant-initiated access (some biobanks allow participants to request their data). The return-of-results debate forces the question of whether genomic research is *research* or *screening* — if it produces clinically actionable information, does the researcher acquire a duty to return it?

**Familial consent.** A genome is not individual property: learning one's own genome reveals information about parents, siblings, children. A participant who learns they carry a *BRCA1* mutation has learned something about their sister who never consented. The "duty to warn" problem — whether a genetic counselor or researcher has an obligation to inform at-risk relatives — has no settled answer: some argue confidentiality forbids disclosure; others argue the harm to relatives creates a duty; the Tarasoff precedent (duty to warn identifiable third parties of danger) is analogized but not directly applicable. Current practice varies: some institutions have policies for familial disclosure in exceptional cases (e.g., when a patient refuses to inform relatives of a serious hereditary condition), but there is no legal mandate and significant variation.

---

### 14.4 Ownership, property and the genome

Who owns your genome? The question has generated surprisingly little definitive law because the answer has been shaped more by judicial decisions about *excised materials* than by explicit legislation about genomes.

**Moore v. Regents of California (1990).** The foundational case: John Moore's spleen was removed for leukemia treatment; researchers used cells from the spleen to develop a commercially valuable cell line (Moore cells) producing a growth factor. Moore sued, claiming property rights in his cells. The California Supreme Court held that patients do not retain property rights in excised tissues once removed — the body and its parts are not property in the relevant sense, and allowing property claims would impede medical research. The decision is widely cited as establishing that **you do not own your genome in the property sense** — though subsequent cases and statutes have complicated this.

**Greenberg v. Maimonides Medical Center (2013).** A more recent case: a couple's embryos were used to create a child without their informed consent (the fertility clinic implanted embryos that were not theirs). The court held that patients have a right to control their reproductive tissue and that unauthorized use of embryos is a battery — implicitly recognizing a form of ownership/control over reproductive materials even if not full property rights. The distinction between Moore (research use of excised cells) and Greenberg (reproductive autonomy) suggests that property-like interests in human biological materials are context-dependent.

**Patenting and Myriad.** The Supreme Court's 2013 decision in *Association for Molecular Pathology v. Myriad Genetics* held that isolated naturally occurring DNA is not patent eligible (it is a product of nature), though complementary DNA (cDNA) — which does not occur naturally — remains patentable. The decision invalidated Myriad's *BRCA1/2* gene patents, enabling competing testing and dramatically reducing costs — a landmark in which the Supreme Court recognized that genes are too fundamental to be private property. The decision did not resolve whether individuals own their own genomic information — it addressed patent law, not personal property — but it signaled that the genome occupies a special status: not patentable as a natural product, not clearly owned as personal property, yet subject to complex regulatory frameworks.

**Data ownership in practice.** In the research context, "ownership" of genomic data is distributed: the participant contributes the sample but typically signs away broad rights; the institution owns the data; the database (dbGaP, EGA, UK Biobank) controls access; and the researcher accesses it under data-use agreements. Participants generally retain rights to withdraw (though not to reclaim data already shared or used), to access their own data under GDPR, and to be informed of results under institutional policies. The practical reality is that genomic data is **jointly governed** — by participant consent, institutional policies, database access rules, and law — rather than owned by any single party. This distributed governance is arguably more appropriate than simple ownership for a resource that is inherently relational (the genome reveals information about others) and irreversible (once sequenced, it cannot be un-sequenced).

---

### 14.5 Incidental and secondary findings: the duty-to-know problem

Genomic testing inevitably reveals information beyond what was sought — and deciding what to do with it is one of the most contested areas of medical genetics.

**The ACMG framework.** The American College of Medical Genetics and Genomics (ACMG) maintains lists of genes for which pathogenic variants should be reported as "secondary findings" when discovered incidentally during exome/genome sequencing. The current list (v3.2) contains 81 genes associated with conditions that are (a) medically actionable, (b) have established interventions, and (c) where failure to disclose could result in significant harm. The framework is deliberately opt-out: patients can decline secondary findings return, but the default is to report actionable findings because the potential benefit to the patient (and sometimes relatives) outweighs the autonomy concern of unwanted information.

**The ethical debate.** The opt-out default has been criticized on several grounds:

- **Autonomy:** patients have a right not to know — learning that one carries a *TP53* mutation (Li-Fraumeni, ~90% lifetime cancer risk) or a *BRCA1* mutation can cause significant psychological distress, and some patients prefer not to know.
- **Clinical utility:** not all 81 genes have equally strong evidence for intervention; some conditions have surveillance recommendations but no proven mortality benefit.
- **Pediatric considerations:** for children, the ACMG recommends returning only findings for childhood-onset, actionable conditions — adult-onset findings (e.g., *BRCA1* breast cancer risk) are generally not returned until the child can decide for themselves, respecting the child's future autonomy (the "open future" argument).
- **Familial implications:** a secondary finding in one patient may reveal risk in relatives who never consented — the duty-to-warn problem again.

**The case law.** *Pate v. Threlkel* (1995, Florida) established that physicians may have a duty to warn identifiable third parties of hereditary cancer risk when a patient refuses to inform relatives — a limited exception to confidentiality. *Saul v. Conway* (Georgia, 2010) extended this: a physician's failure to warn the daughter of a patient with hereditary cancer was actionable. These cases create a legal basis for familial disclosure that exists alongside (and sometimes in tension with) confidentiality norms — the physician's duty runs to both patient and identifiable at-risk relatives in narrow circumstances.

**The research context.** Secondary findings in research are even more complex: there is no treating physician, no clinical confirmation, and no clear obligation. Most research biobanks return only a narrow set of ACMG SF v3.2 findings (and some add cancer-predisposition genes), with extensive pre-test counseling. The debate continues: should research participants have the same access to actionable findings as clinical patients? Does returning research results constitute a form of clinical care requiring clinical-grade validation?

---

### 14.6 Testing in minors and vulnerable populations

Genetic testing of children raises distinct ethical issues because children cannot consent, their genomes reveal adult-onset risks that may not be actionable until adulthood, and testing can affect identity formation and family dynamics.

**Predictive testing for adult-onset conditions.** International consensus (supported by the ACMG, the American Society of Human Genetics, and European guidelines) is that predictive testing for adult-onset conditions should generally *not* be performed in children unless there is a childhood intervention that changes management. The reasoning: a child tested for *BRCA1* at age 10 learns they carry a mutation for a disease that may not manifest until age 40; the information provides no medical benefit to the child, may cause anxiety, and removes the child's future autonomy to decide whether to know. Exceptions exist for conditions with childhood onset or childhood interventions (e.g., *RB1* retinoblastoma surveillance, *APC* FAP colonoscopy timing, *NF1* surveillance). The "open future" principle — that children should be allowed to make their own decisions about their genetic information when they reach adulthood — is the dominant framework.

**Carrier testing in minors.** Carrier testing for recessive conditions is sometimes performed in minors to enable reproductive planning or family planning — but this is controversial: a child who learns they are a carrier of Tay-Sachs or cystic fibrosis may experience stigma or altered self-concept without any medical benefit to them. Most guidelines recommend deferring carrier testing until adolescence or adulthood unless there is a specific clinical indication (e.g., family history suggesting the child may be affected).

**Vulnerable populations.** Genetic testing in incapacitated adults (dementia, intellectual disability), prisoners, and other populations with diminished autonomy requires substituted decision-making — typically family members or legal guardians — with additional protections against coercion. Newborn genomic screening (Section 14.8) is the extreme case: testing occurs before consent is possible, requiring either mandated screening with opt-out (current practice for biochemical screening) or parental consent for genomic expansion.

**Genetic discrimination beyond insurance.** GINA covers health insurance and employment, but discrimination can occur in education (a school learning a child has a genetic condition), adoption (birth parents' genetic information affecting placement), life insurance (not covered by GINA), long-term care insurance, and disability insurance. The patchwork of state laws and the GINA gaps mean that genetic discrimination remains a live risk in contexts outside health insurance and employment.

---

### 14.7 Reproductive genetics: PGT, mitochondrial donation and the boundaries of selection

Reproductive genetics is where individual autonomy, parental rights, disability rights and the status of the embryo collide — and where the boundary between therapy and enhancement is most contested.

**Preimplantation genetic testing (PGT).** PGT-M (monogenic) screens embryos for specific mutations (e.g., *CFTR*, *BRCA1*, *HTT*) before implantation; PGT-A (aneuploidy) screens for chromosomal abnormalities to improve IVF success; PGT-SR screens for structural rearrangements. The ethical debates: (a) *selection versus therapy* — PGT-M prevents disease but also selects which embryos to implant, raising concerns about "designer babies" if extended to non-disease traits; (b) *disability critique* — the "expressivist objection" argues that selecting against embryos with disabilities sends a discriminatory message about the worth of people with those disabilities (the deaf culture critique is the canonical example: some deaf individuals argue that selecting against deafness devalues deaf identity); (c) *embryo status* — PGT involves creating and potentially discarding embryos, raising questions about the moral status of the pre-implantation embryo (the 14-day rule, the Warnock Report legacy); (d) *access and equity* — PGT is expensive (~$5,000–15,000 per cycle), creating a two-tier system where only the wealthy can select against disease.

**Mitochondrial donation.** "Three-parent" IVF techniques — maternal spindle transfer, pronuclear transfer — replace an egg's or embryo's mitochondrial DNA with a donor's, preventing transmission of mitochondrial disease while preserving nuclear DNA from both parents. Legalized in the UK (2015) under the Human Fertilisation and Embryology (Mitochondrial Donation) Regulations, it remains prohibited or unregulated in most countries. The ethical debates: (a) *germline modification* — mitochondrial donation alters the germline (mtDNA is inherited maternally), making it a precedent for germline editing; (b) *identity and ancestry* — the child has genetic material from three people, raising questions about genetic identity; (c) *safety* — long-term effects of heteroplasmic mixing are unknown; (d) *slippery slope* — if mitochondrial donation is permitted for disease prevention, what prevents nuclear genome editing for enhancement?

**Sex selection and non-medical trait selection.** PGT can determine embryo sex; non-medical sex selection is prohibited in most countries but legal in some US states. The extension to non-disease traits — selecting for height, intelligence, appearance — is the boundary case: most jurisdictions prohibit it, but the technical capability exists and consumer demand is growing. The ethical framework generally distinguishes *therapy* (preventing disease) from *enhancement* (improving beyond normal) — but the boundary is blurry: is selecting against a *BRCA1* mutation therapy or enhancement? Is selecting for a "desirable" trait enhancement or parental autonomy?

---

### 14.8 Population screening: newborn genomics, biobanks and the exploitation problem

Population genomic screening — testing entire populations for genetic risk — is the scale at which individual consent becomes impossible and collective governance becomes necessary.

**Newborn screening.** Current newborn screening (heel-prick blood spot) tests for ~30–60 biochemical conditions (phenylketonuria, hypothyroidism, sickle cell, etc.) under mandated programs in most US states — consent is implicit (opt-out) because the conditions are treatable and the benefit overwhelming. Genomic newborn screening (WGS or targeted panels) is being piloted (BabySeq, GUARDIAN, Newborn Genomes Program) to expand to hundreds or thousands of conditions — but the VUS problem (Part 004), consent complexity (parents consenting on behalf of a child for lifelong implications), and cost create barriers to population rollout. The ethical debates: (a) *mandate versus consent* — should genomic screening be mandatory like biochemical screening, or require explicit consent? (b) *incidental findings* — a genome reveals far more than the screened conditions; (c) *equity* — genomic screening may widen disparities if access is limited; (d) *data governance* — who owns a newborn's genome, and for how long?

**Biobanks and population cohorts.** UK Biobank (500,000 participants), All of Us (US, targeting 1 million with diversity goals), FinnGen, Estonian Biobank, China Kadoorie Biobank, Qatar Genome — these population-scale resources are the foundation of modern genetic epidemiology and precision medicine. Their ethical frameworks involve: broad consent for future research, tiered access to data (researchers access de-identified data; participants access their own), return-of-results policies, and community engagement. The exploitation problem is acute: many biobanks draw disproportionately from populations that historically lacked access to the benefits of research (the Havasupai case below), raising questions about benefit sharing and community governance.

**The exploitation history.** Genomic research has a dark history of exploiting vulnerable populations: the Havasupai Tribe sued Arizona State University in 2004 after researchers used blood samples collected for diabetes research to study mental illness, migration and inbreeding — none of which the tribe had consented to; the case settled in 2010 with return of samples and benefits. Henrietta Lacks' cells (HeLa) were taken without consent in 1951 and became one of the most used cell lines in research — her family was not informed for decades and received no compensation. The Tuskegee syphilis study (1932–1972) exploited African American men without consent or treatment — its legacy shapes research ethics today. These cases are not ancient history: they explain why modern genomic research requires community engagement, benefit-sharing agreements, and data sovereignty frameworks — particularly for indigenous and marginalized populations.

**Indigenous data sovereignty.** The CARE Principles (Collective benefit, Authority to control, Responsibility, Ethics) — developed by the Global Indigenous Data Alliance — assert that indigenous communities have the right to govern their own genomic data. This challenges the open-science model: should indigenous genomic data be freely shared in public databases, or governed by community-controlled access? The tension between scientific openness and community rights is unresolved and will intensify as genomic research expands into underrepresented populations.

---

### 14.9 Direct-to-consumer genomics: regulation and the wellness loophole

Direct-to-consumer (DTC) genetic testing — 23andMe, AncestryDNA, Nebula, Dante Labs — bypasses the clinical system entirely: consumers order tests online, spit in a tube, and receive results without a physician, genetic counselor or clinical confirmation.

**The regulatory history.** The FDA first intervened in 2013, ordering 23andMe to stop marketing its Personal Genome Service for health-related claims without FDA clearance. After years of negotiation, the FDA granted 23andMe authorization in 2015 for specific health reports (carrier status for 36 conditions, drug response for certain variants) and expanded in 2017 to include ancestry and trait reports. The FDA's approach — regulating DTC as a medical device requiring premarket review — established that genetic tests making health claims are medical devices. However, the boundary between "medical" and "wellness" is porous: ancestry and trait reports escape FDA oversight, pharmacogenomic reports occupy a gray zone, and polygenic risk scores — increasingly sold DTC — have no clear regulatory pathway.

**The harm cases.** DTC testing has produced documented harms: (a) *false reassurance and false alarm* — consumers interpreting raw data or third-party interpretations without clinical context; (b) *unvalidated polygenic scores* — DTC PRS reports use algorithms that may not be validated for the consumer's ancestry and may overstate risk precision; (c) *privacy breaches* — 23andMe's 2023 credential-stuffing breach exposed data of ~6.9 million users, including genetic data; (d) *law enforcement access* — GEDmatch and similar databases have been used by police for forensic genealogy (see 14.10); (e) *relatives' privacy* — a consumer's test reveals information about relatives who never consented (the "genetic information is familial" problem at consumer scale).

**The wellness loophole.** Companies increasingly market genetic tests as "wellness" or "lifestyle" rather than medical — ancestry, nutrition, fitness, "biohacking" — to escape FDA regulation. The boundary is contested: a test claiming to identify "optimal diet" based on genetics makes an implicit health claim but may escape medical-device regulation. The FTC has pursued deceptive marketing (e.g., against companies making unsupported claims), but enforcement is inconsistent.

**The future of DTC.** DTC genomics is moving toward pharmacogenomics (23andMe received FDA authorization for CYP2C19/clopidogrel reports), polygenic risk scores (23andMe offers PRS for some conditions), and whole-genome sequencing (Nebula offers 30× WGS for ~$300). The regulatory question is whether the FDA's device framework can accommodate the pace of DTC innovation — or whether a new framework (perhaps modeled on laboratory-developed test regulation) is needed.

---

### 14.10 Gene editing governance: from He Jiankui to the WHO framework

Gene editing — particularly CRISPR-Cas9 — is the technology where ELSI questions have moved from hypothetical to urgent, catalyzed by a single dramatic event.

**The He Jiankui affair (2018).** In November 2018, Chinese scientist He Jiankui announced that he had used CRISPR-Cas9 to edit the *CCR5* gene in human embryos, producing twin girls (Lulu and Nana) born in late 2018. *CCR5* encodes a receptor used by HIV; He claimed the edit conferred HIV resistance. The announcement triggered global condemnation: He had violated Chinese regulations (which prohibited germline editing for reproduction), international norms (the 2015 International Summit's moratorium on clinical germline editing), and basic research ethics (inadequate consent, lack of independent oversight, undisclosed risks). He was sentenced to 3 years in prison in 2019 for "illegal medical practice." The affair demonstrated that germline editing was no longer theoretical — it had been done, secretly, in humans — and forced the international community to confront governance gaps.

**The governance landscape.** In response, multiple frameworks emerged:

- **WHO governance framework (2021)** — the World Health Organization established a registry of human genome editing trials and issued governance recommendations covering somatic and germline editing, enhancement, and international coordination.
- **International Commission on the Clinical Use of Human Germline Genome Editing (2019/2021)** — concluded that germline editing is not currently acceptable for clinical use but outlined criteria under which it might become acceptable (absence of alternatives, compelling medical need, broad societal consensus, rigorous oversight).
- **National regulations** — China revised its regulations after He Jiankui; the UK permits mitochondrial donation but not nuclear germline editing; the US effectively prohibits germline editing through FDA funding restrictions and the absence of an approval pathway; most countries prohibit germline editing outright.
- **The somatic–germline distinction** — the central regulatory line: somatic editing (affecting only the treated individual) is being developed for diseases like sickle cell (CASGEVY, the first approved CRISPR therapy, approved 2023 for sickle cell and beta-thalassemia) and is generally treated as gene therapy; germline editing (affecting descendants) is prohibited or unregulated in most jurisdictions.

**The unresolved questions.** Even for somatic editing, ethical issues persist: (a) *off-target effects* — CRISPR can cut at unintended sites, with consequences that may not manifest for years; (b) *mosaicism* — editing may produce a mixture of edited and unedited cells, complicating efficacy and safety; (c) *enhancement versus therapy* — where is the line between editing to cure disease and editing for enhancement (intelligence, appearance, athleticism)? The boundary is contested and may shift as editing becomes safer and cheaper; (d) *access and equity* — gene therapies cost $2–3 million per treatment (CASGEVY ~$2.2 million), creating a new tier of medical access; (e) *germline governance* — if somatic editing proves safe, will pressure mount to permit germline editing for disease prevention? The He Jiankui precedent shows that prohibition alone is insufficient — the technology exists, the capability is spreading, and governance must be proactive.

---

### 14.11 Genetic essentialism, stigma and the social life of genetic information

Genetic information does not stay in the clinic — it enters society, where it shapes identity, stigma and discrimination in ways the laboratory never intended.

**Genetic essentialism.** The tendency to reduce complex traits to genes — "a gay gene," "the obesity gene," "the intelligence gene" — is scientifically inaccurate (most traits are polygenic and gene-environment interactive) but socially powerful. Genetic essentialism can increase stigma ("it's in your genes, you can't help it" can cut both ways — reducing blame but also implying inevitability) or decrease it (genetic explanations for mental illness reduce blame but may increase perceived permanence). The empirical evidence is mixed: genetic explanations for obesity have been shown to *increase* stigma in some studies ("it's genetic, so it's hopeless") while decreasing it in others ("it's not the person's fault"). The lesson is that genetic information is not socially neutral — its meaning is constructed in context.

**Stigma and discrimination.** Genetic information has been used to stigmatize: BRCA carriers report insurance anxiety and family strain; individuals with genetic conditions report employment discrimination despite GINA; ancestry results have triggered identity crises (23andMe's ethnicity estimates upending self-understanding); and criminal justice uses of genetic data (forensic genealogy) raise concerns about genetic surveillance of entire populations. The "genetic underclass" fear — that genetic information could create permanent, inheritable categories of disadvantage — remains a live concern as genomic data becomes more pervasive.

**Forensic genealogy and genetic surveillance.** The 2018 identification of the Golden State Killer through GEDmatch — matching crime-scene DNA to a distant relative's consumer genetic profile — demonstrated that consumer genetic databases have become forensic tools. The implications are profound: (a) *privacy* — individuals who tested for ancestry have effectively made their genetic data available to law enforcement; (b) *scope* — forensic genealogy can identify suspects through relatives who never consented to law-enforcement use; (c) *genetic surveillance* — as databases grow, the ability to identify individuals from partial or degraded DNA increases, potentially enabling population-level genetic surveillance. Several countries have banned or restricted forensic genealogy; in the US, it operates in a legal gray zone with inconsistent policies across jurisdictions.

**Identity and ancestry testing.** Consumer ancestry tests (23andMe, AncestryDNA) have been consumed by hundreds of millions, producing results that range from affirming to destabilizing — adoptees discovering biological parents, individuals discovering unexpected ancestry, families uncovering non-paternity events. The psychological impact is real and understudied; the "percent Ashkenazi" or "3% Scandinavian" results are statistical estimates with wide confidence intervals that consumers often interpret as precise ancestry. The commodification of ancestry — reducing complex identities to percentages — is a sociological phenomenon with consequences for how people understand themselves and their communities.

---

### 14.12 Policy landscape and the unresolved questions

The ELSI landscape is a patchwork of laws, guidelines, institutional policies and norms — with significant gaps that technology continues to widen.

**The GINA gaps.** Despite GINA, genetic discrimination remains possible in life insurance, long-term care insurance, disability insurance, military service, and non-insurance contexts (education, adoption, housing in some jurisdictions). The pending question is whether GINA should be expanded or whether a comprehensive genetic privacy law is needed — the US has no comprehensive federal privacy law, and state laws are inconsistent.

**The consent challenge.** No existing consent model fully accommodates genomic research: broad consent strains "specific and informed"; tiered consent may not capture participants' actual preferences; dynamic consent requires infrastructure that doesn't exist at scale. The unresolved question is whether genomic consent should be rethought entirely — perhaps as an ongoing relationship rather than a one-time authorization.

**The ownership question.** Moore v. Regents established that patients don't own their excised tissues, but the genome's status remains legally ambiguous: it is not property, not clearly a "right," yet subject to complex regulatory frameworks. The question of who owns genomic data — participant, institution, database, researcher, or society — has no definitive answer and may not need one if governance frameworks are robust.

**The return-of-results boundary.** Clinical secondary findings (ACMG SF v3.2) are well-defined, but the boundary between clinical and research, between actionable and non-actionable, and between individual and familial return remains contested. The question of whether researchers owe a duty to return actionable findings — and what "actionable" means in a research context — is unresolved.

**Gene editing governance.** The somatic–germline distinction is the current regulatory line, but it may not hold: if somatic editing proves safe and effective, pressure will mount for germline editing; if germline editing is ever permitted, the enhancement boundary becomes the next frontier. The He Jiankui precedent shows that prohibition alone is insufficient — governance must be proactive, international and adaptive.

**Population screening.** Genomic newborn screening, population PRS screening, and multi-cancer early detection are all approaching deployment faster than their ethical frameworks. The questions — consent, equity, overdiagnosis, data governance — are unresolved and will require population-level deliberation, not just individual consent.

**The fundamental tension.** ELSI research has revealed a recurring pattern: genomic technology creates capabilities that outpace governance, and the harms are distributed unevenly — disproportionately affecting marginalized populations who have historically been exploited by research. The unresolved question is whether genomics can be governed in a way that preserves its benefits while protecting the vulnerable — and whether the field's commitment to open science can coexist with community rights and individual privacy in an era of re-identifiable genomic data.

---

### 14.13 Data infrastructure and the governance of genomic repositories

Underlying every ELSI question is a practical one: where does genomic data live, who controls access, and under what terms? The infrastructure has evolved from institutional databases to federated networks, and the governance models are as consequential as the laws.

**Controlled-access repositories.** The NIH's database of Genotypes and Phenotypes (dbGaP) and the European Genome-phenome Archive (EGA) hold controlled-access genomic data: researchers must apply, demonstrate legitimate research purposes, agree to data-use terms, and access data through secure enclaves that prevent download. This "bring the analysis to the data" model — data stays in the enclave, only results leave — is the technical implementation of privacy-by-design for genomic data, since re-identification risk makes simple de-identification insufficient. The UK Biobank pioneered a similar model: researchers access de-identified data under a data-use agreement, with the Biobank retaining control and the ability to audit usage.

**Open versus controlled data.** The tension is between open science (maximize research use, enable replication) and privacy (genomic data is re-identifiable). The compromise has been tiered: summary statistics and aggregate data are open (GWAS Catalog, gnomAD allele frequencies); individual-level genomic data is controlled-access. The GA4GH (Global Alliance for Genomics and Health) has developed standards — passports for data access, data use ontologies, API specifications — to make controlled access scalable across jurisdictions. The emerging frontier is **federated analysis**: instead of sharing data, researchers send analysis code to the data (or to a secure enclave), receiving only aggregate results — preserving privacy while enabling collaboration.

**Consent infrastructure.** Dynamic consent platforms — digital systems allowing participants to view and modify their preferences over time — are being piloted (e.g., the Personal Genome Project, some All of Us features) but remain immature at population scale. The deeper challenge is that consent is not a one-time event but an ongoing relationship: participants should be able to learn about new uses, change their preferences, withdraw (within limits), and receive results — infrastructure that requires sustained engagement, which most biobanks lack the resources to provide.

**The commercial dimension.** Private companies now hold genomic data at population scale — 23andMe (~15 million customers), Ancestry (~20 million), Nebula, Dante — creating a parallel data ecosystem outside the research-biobank governance framework. The business model (sell insights, not data — at least publicly) creates different incentives: customer acquisition drives data collection; data monetization is limited by regulation and reputation. The 2023 23andMe breach demonstrated the security risks of this ecosystem; the company's subsequent financial distress raised questions about what happens to genomic data when a company fails — whether it becomes an asset in bankruptcy, whether users can withdraw, and whether data persists in research already conducted.

---

### 14.14 Synthesis: genetics as a social technology

ELSI has established that genetics is not merely a biological science but a social technology — one that produces information with profound implications for identity, family, discrimination and justice. The genome is simultaneously a medical record, a family record, a legal record and a social record; its information cannot be contained within the clinic or the laboratory. The field's central insight is that genomic medicine cannot be separated from genomic society: the same data that enables precision therapy also enables precision discrimination; the same consent that enables research also enables exploitation; the same technology that cures disease also creates new categories of inequality. The future of genetics will be determined not only by scientific advances but by the governance frameworks — legal, ethical, social — that determine who benefits, who is harmed, and who decides. ELSI is not an appendix to genetics; it is the discipline that determines whether genetics fulfills its promise or betrays it.

---

### Glossary of key terms — Part 007

- **ELSI** — Ethical, Legal and Social Implications; the mandated research program studying societal consequences of genomics (est. 1989–90, ~3–5% of NHGRI budget).
- **GINA** — Genetic Information Nondiscrimination Act (2008); prohibits genetic discrimination in health insurance (Title I) and employment (Title II); gaps in life/long-term care/disability insurance, military, workers' comp.
- **HIPAA** — Health Insurance Portability and Accountability Act; treats genetic data as PHI but does not prohibit underwriting use or regulate DTC companies.
- **GDPR** — EU General Data Protection Regulation; classifies genetic data as special category (Art. 9); extraterritorial reach.
- **Re-identification** — linking de-identified genomic data to named individuals via public databases (Gymrek 2013 Y-STR; Erlich 2018 autosomal SNP).
- **Broad consent** — consent to unspecified future research; used by UK Biobank, All of Us.
- **Tiered consent** — participants choose among predefined categories of use.
- **Dynamic consent** — digital platforms allowing preference changes over time.
- **Return of results** — whether research participants receive clinically actionable findings.
- **Familial disclosure / duty to warn** — obligation to inform at-risk relatives; Pate v. Threlkel (1995), Saul v. Conway (2010).
- **Moore v. Regents (1990)** — patients do not own excised tissues; foundational property-rights case.
- **AMP v. Myriad (2013)** — isolated naturally occurring DNA not patent eligible; cDNA patentable.
- **ACMG SF v3.2** — 81 genes for which pathogenic variants should be reported as secondary findings; opt-out framework.
- **Right not to know** — autonomy principle; right to refuse predictive genetic information.
- **Open future** — principle that children should decide about adult-onset genetic information when they reach adulthood.
- **PGT-M / PGT-A / PGT-SR** — preimplantation genetic testing for monogenic disease / aneuploidy / structural rearrangements.
- **Expressivist objection** — selecting against disability sends discriminatory message about people with that disability.
- **Mitochondrial donation** — "three-parent" IVF replacing mtDNA; legal in UK (2015), prohibited elsewhere.
- **CARE Principles** — Collective benefit, Authority to control, Responsibility, Ethics; indigenous data sovereignty framework.
- **Havasupai case** — ASU used tribal blood samples for unconsented research; settled 2010; landmark exploitation case.
- **Henrietta Lacks / HeLa** — cells taken without consent 1951; foundation of modern cell biology; family uninformed for decades.
- **DTC genomics** — 23andMe, AncestryDNA; FDA regulation as medical device (2015/2017); wellness loophole.
- **He Jiankui affair** — CRISPR-edited embryos (CCR5) producing twin girls 2018; global condemnation; 3-year sentence.
- **CASGEVY** — first approved CRISPR therapy (2023); sickle cell and beta-thalassemia; ~$2.2M.
- **Somatic vs germline editing** — the central regulatory distinction; somatic permitted, germline prohibited.
- **Forensic genealogy** — identifying suspects via consumer genetic databases (GEDmatch, Golden State Killer 2018).
- **Genetic essentialism** — reducing complex traits to genes; can increase or decrease stigma depending on context.
- **WHO governance framework** — 2021 recommendations for human genome editing governance.

---

*Part 007 complete (~7,000 words): ELSI as a field (origins, NHGRI mandate, core insights), genetic privacy law (GINA scope/gaps, HIPAA, GDPR, re-identification via Gymrek/Erlich), consent models (broad/tiered/dynamic, return of results, familial consent), ownership (Moore v. Regents, Greenberg, Myriad, distributed governance), incidental/secondary findings (ACMG SF v3.2, Pate v. Threlkel, Saul v. Conway), minors and vulnerable populations (open future, carrier testing), reproductive genetics (PGT, mitochondrial donation, sex selection, expressivist objection), population screening (newborn genomics, biobanks, Havasupai, Henrietta Lacks, CARE Principles), DTC regulation (FDA 2013–2017, wellness loophole, privacy breaches), gene editing governance (He Jiankui, WHO framework, CASGEVY, somatic/germline line), genetic essentialism and forensic genealogy, unresolved policy questions, synthesis and glossary.*

**Remaining for domain completion:** parts 008+ covering ancient DNA/comparative/evolutionary genomics deep dive, bioinformatics pipelines for genetics, complex traits deep dive (Ch 11 — polygenic architecture, missing heritability, gene-environment interaction), gene editing/gene therapy detail (Ch 13 remaining — viral vectors, in vivo vs ex vivo, base/prime editing), historical genetics detail, single-cell/spatial genomics, and Ch 14 synthesis to reach the ~75,000-word target.
