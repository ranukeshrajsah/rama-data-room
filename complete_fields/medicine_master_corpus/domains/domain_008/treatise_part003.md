---
title: "DOMAIN 08 — HUMAN GENETICS AND MEDICAL GENOMICS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_008/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
department: "II — Biological Sciences"
domain: 08 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 003"
blueprint_reference: "`blueprint/department_02_biological.md` (Domain 8)"
---
# DOMAIN 08 — HUMAN GENETICS AND MEDICAL GENOMICS

## Treatise on Heredity, Chromosomes, Genetic Variation and the Clinical Application of Genomics

**Department:** II — Biological Sciences
**Domain:** 08 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 003
**Blueprint reference:** `blueprint/department_02_biological.md` (Domain 8)

---

## TREATISE — PART 003: DEEP DIVE — CYTOGENETICS, CHROMOSOMAL DISORDERS, SINGLE-GENE DISEASES AND MITOCHONDRIAL INHERITANCE

*This installment deepens Chapters 3–4 of the blueprint: the cytogenetic laboratory techniques that detect large-scale genomic imbalance, the mechanistic basis of chromosomal disorders, the clinical detail of the classic numerical and structural syndromes, a disease-by-disease survey of representative Mendelian disorders across inheritance classes, and mitochondrial genetics. Where Part 001 established the vocabulary and principles, Part 003 supplies the diagnostic and phenotypic detail that turns those principles into clinical knowledge.*

---

### 9.1 Cytogenetic techniques: how chromosomes are examined

Cytogenetics is the study of chromosomes as seen under the microscope — the "karyotype level" of genomic resolution, sitting between gross anatomy and molecular sequence. Its techniques detect changes too large for sequencing panels to see (whole-chromosome aneuploidy, large structural rearrangements) and too small for the eye to see at sequence level (submicroscopic deletions), and they remain first-line tools in specific clinical situations.

#### 9.1.1 Karyotyping: G-banded chromosomes

The standard human karyotype requires dividing cells. Cultured lymphocytes (from peripheral blood), amniocytes (from amniocentesis), chorionic villus cells or bone marrow are arrested in metaphase with colcemid, a spindle poison that halts cells at the moment chromosomes are maximally condensed. Cells are then treated with a hypotonic solution to swell them, fixed, and spread on slides.

Chromosomes are stained by **G-banding** (Giemsa banding): trypsin digestion followed by Giemsa stain produces a characteristic dark-and-light banding pattern along each chromosome. The bands arise because AT-rich, gene-poor regions stain darkly while GC-rich, gene-dense regions stain lightly. Each chromosome has a unique banding signature — the current nomenclature (ISCN, International System for Human Cytogenomic Nomenclature) resolves roughly 550–850 bands per haploid genome at routine resolution, corresponding to a **detection limit of about 5–10 megabases (Mb)**. A deletion must typically exceed ~5 Mb to be visible as a missing band; smaller lesions are invisible to karyotype and require molecular methods.

Chromosomes are arranged by size and centromere position into seven groups (A–G): the largest metacentric/submetacentric pairs are groups A–C, the smaller ones D–G, and the acrocentric chromosomes (13, 14, 15, 21, 22) are grouped separately. Sex chromosomes X and Y are identified by size and banding. A normal karyotype is written **46,XX** (female) or **46,XY** (male); deviations are described with ISCN notation, e.g., **47,XY,+21** for a male with trisomy 21.

Clinical indications for karyotype include: suspected aneuploidy (Down syndrome features, Turner syndrome stigmata), multiple congenital anomalies, infertility or recurrent pregnancy loss, certain leukemias and lymphomas (clonal chromosomal markers define disease subtypes and prognosis), and follow-up of prenatal screening abnormalities. Karyotype remains essential for leukemia cytogenetics — translocations like t(9;22) producing the *BCR-ABL1* fusion in chronic myeloid leukemia are diagnostic and prognostic landmarks — and for detecting balanced rearrangements that sequencing can miss.

**Limitations:** ~5–10 Mb resolution; requires dividing cells (fails in some solid tumors); cannot detect copy-number changes below band resolution; cannot identify uniparental disomy, triploidy mosaicism subtlety, or the mechanism (e.g., whether trisomy 21 is meiotic or mitotic); and cannot see sequence-level variants at all.

#### 9.1.2 Fluorescence in situ hybridization (FISH)

FISH bridges microscopy and molecular specificity. A DNA probe — usually a cloned fragment or a pool of fragments labeled with fluorescent dyes — is hybridized to denatured chromosomes on a slide. Because hybridization requires sequence complementarity, FISH can detect specific sequences on specific chromosomes at much higher resolution than banding: probes can interrogate ~100 kilobases (kb) or smaller regions.

Probe classes include:

- **Centromeric probes** — label the alpha-satellite repeats at each centromere; used to count chromosomes (aneuploidy screening) and identify marker chromosomes.
- **Locus-specific probes** — single-copy or low-copy sequences at defined loci; e.g., the 22q11.2 deletion probe, the *ERBB2* probe in breast cancer.
- **Subtelomeric probes** — sequences near chromosome ends; used to detect cryptic subtelomeric rearrangements in unexplained developmental disability.
- **Whole-chromosome paints** — pools of probes covering an entire chromosome; used to identify translocation partners and complex rearrangements.
- **Dual-fusion/translocation probes** — e.g., *BCR-ABL1* dual-color dual-fusion probes for CML; *PML-RARA* for acute promyelocytic leukemia.

FISH can be performed on **metaphase chromosomes** (highest resolution, needs dividing cells) or **interphase nuclei** (faster, no culture required, can screen many cells for mosaicism — used in rapid aneuploidy screening of amniocytes and in leukemia monitoring where dividing cells are scarce).

**Clinical uses:** confirmatory testing after abnormal karyotype; targeted testing when a specific microdeletion is suspected (22q11.2, Williams, Prader-Willi/Angelman regions); cancer diagnostics (HER2 amplification in breast cancer by FISH remains a standard alongside IHC); prenatal rapid testing for common aneuploidies; and detection of gene fusions in hematologic malignancies.

FISH's limitation is that it only answers the question asked: a negative FISH for 22q11.2 does not exclude other microdeletions. It is a targeted tool, not a genome-wide screen.

#### 9.1.3 Array comparative genomic hybridization (array CGH) and SNP arrays

**Array CGH (aCGH)** detects copy-number variants (CNVs) genome-wide at much higher resolution than karyotype. Patient DNA and a reference DNA are differentially labeled (e.g., Cy3/Cy5), co-hybridized to a microarray containing tens of thousands to millions of oligonucleotide probes spanning the genome, and the log-ratio of fluorescence at each probe estimates local copy number. Modern clinical aCGH arrays resolve variants down to ~50–200 kb depending on probe density — orders of magnitude finer than G-banding. The current standard in many labs is actually the **SNP array**, which genotypes hundreds of thousands to millions of SNPs and infers copy number from allele intensity and allele-frequency shifts.

The combined platform, often called **chromosomal microarray (CMA)**, has become the first-tier test for unexplained developmental delay, intellectual disability, autism spectrum disorder, and multiple congenital anomalies — detecting pathogenic CNVs in ~10–15% of such cases where karyotype is normal. CMA detects:

- **Deletions and duplications** at kilobase-to-megabase resolution (the "microdeletion/microduplication syndromes").
- **Uniparental disomy (UPD)** — when both copies of a chromosome (or segment) come from one parent, inferred from absence of heterozygosity across the region (on SNP arrays).
- **Mosaicism** — below the ~20–30% cell-fraction detection limit typically, though sensitive algorithms can detect lower-level mosaicism.
- **Regions of homozygosity** — stretches of the genome with no heterozygous SNPs, suggesting consanguinity or UPD, and sometimes unmasking recessive variants.

**What CMA cannot detect:** balanced rearrangements (translocations, inversions without net copy change), sequence-level point mutations or small indels, repeat expansions, and methylation defects (e.g., Prader-Willi caused by imprinting defect rather than deletion). This is why CMA is complemented — and in many cases superseded — by sequencing.

#### 9.1.4 The resolution hierarchy

| Method | Resolution | What it detects | What it misses |
|---|---|---|---|
| Karyotype (G-banding) | ~5–10 Mb | Aneuploidy, large rearrangements, balanced translocations, leukemia markers | Submicroscopic CNVs, point mutations, UPD, low-level mosaicism |
| FISH | ~100 kb targeted | Specific loci, gene fusions, aneuploidy in interphase | Genome-wide survey; everything except the probed locus |
| Array CGH / SNP array (CMA) | ~50–200 kb genome-wide | CNVs, UPD, ROH, mosaicism above ~20–30% | Balanced rearrangements, SNVs/indels, repeat expansions, methylation |
| MLPA / multiplex ligation probe amplification | Single-exon to gene-level | Copy number of specific genes/exons (e.g., *DMD*, *PMP22*, *SMN1*) | Genome-wide; SNVs |
| Exome sequencing | Coding SNVs/indels + some CNVs | Point mutations, small indels | Deep intronic, UTR, regulatory, large SVs, mtDNA (unless included) |
| Genome sequencing | All variant classes | SNVs, indels, CNVs, SVs, repeat expansions (partially) | Some complex SVs, methylation, phase without parental data |
| Long-read sequencing | SVs, repeats, phase | Complex rearrangements, repeat expansions, full-length genes | Base-level accuracy slightly lower than short-read |

The modern diagnostic cascade for a child with unexplained developmental delay is typically: karyotype + CMA first (fast, cheap, high yield for structural anomalies) → exome or genome sequencing if negative (detects the majority of remaining monogenic causes) → targeted tests (MLPA for specific genes, repeat sizing for fragile X/myotonic dystrophy, methylation studies for imprinting disorders) as indicated by phenotype. For metabolic or clinically specific presentations, a gene panel may precede or replace exome.

---

### 9.2 Mechanisms of chromosomal abnormality

Before cataloging syndromes, it is worth understanding *how* chromosomes go wrong, because mechanism determines recurrence risk and prenatal diagnosis options.

#### 9.2.1 Numerical abnormalities: nondisjunction

**Nondisjunction** is the failure of homologous chromosomes (meiosis I) or sister chromatids (meiosis II or mitosis) to separate. The products are gametes with an extra chromosome (n+1) or missing chromosome (n−1). Fertilization produces trisomy (47 chromosomes) or monosomy (45 chromosomes).

- **Trisomy 21 (Down syndrome)** is almost always meiotic nondisjunction — ~95% of cases are trisomy, ~4% Robertsonian translocation, ~1% mosaic. Maternal meiotic nondisjunction predominates; risk rises steeply with maternal age (from ~1/1,500 at age 20 to ~1/100 at age 40), because oocytes arrest in meiosis I for decades and cohesin proteins holding chromosomes together degrade.
- **Trisomy 18 and 13** are almost always meiotic, overwhelmingly maternal, and almost always lethal — most affected fetuses miscarry; live-born infants have severe anomalies and short survival.
- **Monosomy X (Turner syndrome)** arises from loss of a sex chromosome — 45,X or mosaic forms; most conceptuses with 45,X miscarry (~99%), but live-born Turner girls have the characteristic phenotype.
- **Sex chromosome aneuploidies** (47,XXY, 47,XXX, 47,XYY) are surprisingly common (roughly 1/500–1/1,000 births each) because the extra X is largely inactivated and an extra Y adds little — a striking illustration that *which* chromosome is gained matters more than the count.

**Mosaicism** results when nondisjunction occurs post-zygotically (mitotic). Mosaic trisomy 21 occurs in ~1–2% of Down syndrome cases and produces milder phenotype with fewer features and higher IQ on average; the proportion of trisomic cells correlates imperfectly with severity. Mosaicism also underlies milder presentations of Turner syndrome and some leukemia predispositions (e.g., low-level *RUNX1* or *GATA2* mosaicism).

#### 9.2.2 Structural abnormalities

Structural rearrangements arise from chromosome breakage and faulty repair:

- **Deletions** — loss of a segment; terminal deletions lose a telomere (often stabilized by "healing" or fusion), interstitial deletions lose an internal segment. Cri-du-chat (5p−), 22q11.2 deletion, Williams (7q11.23), Prader-Willi/Angelman (15q11–q13) are deletion syndromes.
- **Duplications** — the reciprocal product; often less severe than deletions because gene dosage excess is generally better tolerated than loss.
- **Translocations** — exchange between non-homologous chromosomes. **Balanced translocations** have no net gain/loss and usually cause no phenotype in the carrier but produce unbalanced gametes → recurrent miscarriages or unbalanced offspring. **Robertsonian translocations** fuse at the centromeres of two acrocentric chromosomes (13–15, 21–22); carriers have 45 chromosomes but are phenotypically normal, yet have elevated risk of unbalanced offspring — e.g., a carrier of rob(14;21) has a ~10% risk of a child with translocation Down syndrome.
- **Inversions** — a segment flips orientation. **Paracentric** inversions (not involving the centromere) usually produce unbalanced gametes that are lethal; **pericentric** inversions can produce viable unbalanced offspring with partial monosomy/trisomy of the involved arms. Inversion carriers are typically normal but may have reproductive issues.
- **Isochromosomes** — a chromosome with two identical arms (e.g., isochromosome Xq in Turner syndrome variants); formed by transverse centromere division.
- **Ring chromosomes** — a chromosome that loses both telomeres and circularizes; unstable during mitosis → dynamic mosaicism.
- **Marker chromosomes** — small extra chromosomes of uncertain origin; require FISH/karyotype/microarray characterization.
- **Uniparental disomy (UPD)** — both copies of a chromosome/segment from one parent. Mechanisms: trisomy rescue (loss of one chromosome from a trisomic zygote leaves two copies from the surviving parent), monosomy rescue (duplication of the single chromosome), gamete complementation. UPD is clinically critical for **imprinted regions** (Prader-Willi/Angelman at 15q11–q13) and for recessive disease (UPD can unmask a recessive allele by duplicating it).

#### 9.2.3 Imprinting and UPD disorders

Genomic imprinting — parent-of-origin-dependent gene expression — makes some chromosomes behave differently depending on which parent contributed them. The classic example is 15q11–q13:

- **Prader-Willi syndrome (PWS):** loss of paternally expressed genes in 15q11–q13 — most commonly a ~4–6 Mb deletion on the paternal chromosome (~70%), UPD (both copies maternal, ~25%), or an imprinting defect (~5%). Features: neonatal hypotonia and feeding failure, failure to thrive in infancy, then **hyperphagia and childhood-onset obesity**, hypogonadism, small hands/feet, mild-to-moderate intellectual disability, and behavioral problems (skin picking, temper outbursts). The critical region includes *SNRPN* and a cluster of C/D-box snoRNA genes (*SNORD116*/*HBII-85*); loss of the snoRNAs is now considered the key driver of the hyperphagia phenotype.
- **Angelman syndrome (AS):** loss of maternally expressed *UBE3A* in the same region — deletion (~70%), UPD (~7%), imprinting defect, or *UBE3A* point mutation (~10% of cases). Features: severe developmental delay, absent speech, ataxia, paroxysmal laughter, seizures, and a characteristic happy demeanor with hand-flapping. The reciprocal parent-of-origin mechanism produces two entirely different diseases from the same chromosomal region — the textbook example of imprinting.

UPD also matters for chromosome 7 (Silver–Russell syndrome with maternal UPD 7; Beckwith–Wiedemann with paternal UPD 11p15 or imprinting defects at the *IGF2/H19* locus), chromosome 14 (Temple syndrome / Kagami–Ogata syndrome), and recessive disorders where UPD duplicates a mutant allele (e.g., cystic fibrosis, many metabolic diseases).

---

### 9.3 Chromosomal disorders in detail

#### 9.3.1 Trisomy 21 — Down syndrome

**Genetics:** three copies of chromosome 21 (~95% free trisomy from meiotic nondisjunction, ~4% Robertsonian translocation rob(14;21) or other, ~1–2% mosaic). The critical region for most features maps to 21q22 — the *DSCR* (Down syndrome critical region) — though no single gene explains the phenotype; it is a **contiguous gene syndrome** involving dosage effects on multiple genes including *DYRK1A* (brain development), *APP* (amyloid precursor protein — explaining early-onset Alzheimer pathology), *RCAN1*, *DSCAM*, and others.

**Phenotype:** characteristic facies (upslanting palpebral fissures, epicanthal folds, flat nasal bridge, single transverse palmar crease, small ears), hypotonia, intellectual disability (typically mild–moderate, IQ ~40–70), congenital heart defects in ~40–50% (atrioventricular septal defect most common), duodenal atresia, Hirschsprung disease, atlantoaxial instability, hearing loss, hypothyroidism, increased leukemia risk (transient myeloproliferative disorder in infancy, acute megakaryoblastic leukemia), and — uniquely among chromosomal syndromes — **early-onset Alzheimer disease**: virtually all individuals with trisomy 21 develop Alzheimer pathology by age 40 due to triplicated *APP*, though clinical dementia onset is later and variable.

**Risk:** maternal age is the dominant factor — at 20 the risk is ~1/1,500; at 35 ~1/400; at 40 ~1/100; at 45 ~1/30. Paternal age contributes a smaller independent risk, particularly for Robertsonian translocations. Recurrence risk after a trisomy 21 child is ~1% (empiric, slightly elevated above age-matched risk) for free trisomy, and depends on the translocation carrier status for Robertsonian cases — a carrier parent has up to ~10–15% recurrence risk.

**Screening/diagnosis:** first-trimester combined screening (nuchal translucency + PAPP-A + free β-hCG), second-trimester quad screen, cell-free DNA screening (high sensitivity/specificity for trisomies 21/18/13 but a screening test, not diagnostic), then diagnostic confirmation by karyotype or microarray on CVS or amniocentesis.

#### 9.3.2 Monosomy X — Turner syndrome

**Genetics:** complete 45,X (~50%), mosaic 45,X/46,XX (~25%), or structural X abnormalities (isodicentric X, ring X, deletions) (~25%). The phenotype arises from **haploinsufficiency of X-linked genes that escape X-inactivation** — notably *SHOX* (short stature homeobox) in the pseudoautosomal region PAR1 at Xp22.33/Yp11.32; *SHOX* haploinsufficiency explains short stature, and its location also explains why 45,X individuals are female (loss of the Y-bearing sperm or X-bearing sperm contribution). Mosaicism and structural abnormalities produce milder phenotypes.

**Phenotype:** short stature (untreated adult height ~145 cm), webbed neck, low posterior hairline, broad chest with widely spaced nipples, lymphedema of hands/feet at birth, gonadal dysgenesis/primary ovarian insufficiency (most are sterile; spontaneous puberty in ~30%, spontaneous pregnancy rare but possible in mosaic forms), cardiovascular anomalies in ~30% (bicuspid aortic valve, coarctation of the aorta — the major cause of premature mortality), renal anomalies, sensorineural hearing loss, autoimmune hypothyroidism, and characteristic neurocognitive profile (normal verbal skills, impaired visual-spatial/mathematical reasoning, social cognition difficulties).

**Diagnosis:** often missed at birth if mild; karyotype is diagnostic. Newborn screening for Turner is not routine; diagnosis typically occurs in childhood (short stature workup) or adolescence (primary amenorrhea). Growth hormone and estrogen replacement are standard; cardiac MRI surveillance for aortopathy is essential.

#### 9.3.3 Klinefelter syndrome (47,XXY) and other sex chromosome aneuploidies

**Klinefelter syndrome (47,XXY):** the most common sex chromosome disorder (~1/500–1,000 males). Features: tall stature, gynecomastia, small firm testes with hyalinized seminiferous tubules, azoospermia/infertility (most), low testosterone, eunuchoid habitus, learning difficulties (language-based, executive function), increased breast cancer and autoimmune disease risk. Diagnosis is frequently missed until infertility workup or incidental karyotype; testosterone replacement from adolescence improves bone density, muscle mass and well-being but does not restore fertility. Mosaic forms (46,XY/47,XXY) may have residual spermatogenesis enabling TESE-ICSI.

**Triple X syndrome (47,XXX):** ~1/1,000 females; often asymptomatic, mild tall stature, learning difficulties, premature ovarian insufficiency risk. Many go undiagnosed.

**47,XYY:** ~1/1,000 males; tall stature, acne, mild learning/behavioral issues; historically over-represented in tall-stature studies and prison populations (a cautionary tale about ascertainment bias — the effect size is small and confounded).

**49,XXXXY and other pentasomies:** rare; severe phenotype with intellectual disability, characteristic facies, genital anomalies; essentially all have the extra X chromosomes inactivated.

**Key principle:** the phenotype severity of sex chromosome aneuploidy does **not** scale linearly with chromosome number the way autosomal aneuploidy does. One extra X is nearly benign; three extra X (49,XXXXY) is severe; extra Y (47,XYY) is milder than expected because Y contributes little beyond *SRY* and AZF spermatogenesis genes.

#### 9.3.4 22q11.2 deletion syndrome (DiGeorge / velocardiofacial syndrome)

**Genetics:** a recurrent ~3 Mb (or ~1.5 Mb nested) deletion at 22q11.2, mediated by non-allelic homologous recombination (NAHR) between segmental duplications (low-copy repeats) flanking the region — one of the most common microdeletion syndromes (~1/4,000 births). Hemizygous loss of ~40–50 genes including *TBX1* (the key gene for most features) and *COMT*, *HIRA*, *DGCR8*, *RTN4R*.

**Phenotype:** the classic "CATCH-22" mnemonic — Cardiac defects (conotruncal: tetralogy of Fallot, interrupted aortic arch, truncus arteriosus in ~75%), Abnormal facies (long face, hooded eyelids, bulbous nasal tip, small ears), Thymic hypoplasia (T-cell immunodeficiency — variable, can be complete DiGeorge with absent thymus), Cleft palate (velopharyngeal insufficiency, submucous cleft), and Hypocalcemia (parathyroid hypoplasia → neonatal hypocalcemic seizures). Plus: learning difficulties (average IQ ~70, nonverbal learning disability pattern), psychiatric disorders (schizophrenia risk ~25–30% — the strongest known genetic risk factor for schizophrenia), renal anomalies, autoimmune disease, growth delay.

**Inheritance:** ~90% de novo; ~10% inherited from a parent (who may be mildly affected — making cascade testing and parental evaluation important). Recurrence risk for a de novo case is low (~<1%) but nonzero due to parental gonadal mosaicism and the possibility of an undetected balanced translocation or the "distal" deletion mediated by different LCRs.

**Diagnosis:** FISH or chromosomal microarray (CMA); multiplex ligation probe amplification (MLPA) also used. Thymic imaging and T-cell subset analysis guide immune management; calcium monitoring is lifelong.

#### 9.3.5 Williams syndrome (7q11.23 deletion)

A recurrent ~1.5–1.8 Mb deletion at 7q11.23 mediated by NAHR between flanking segmental duplications. Loss of ~26–28 genes including ***ELN*** (elastin — explains supravalvar aortic stenosis and peripheral pulmonary stenosis), *GTF2I* and *GTF2IRD1* (contribute to the distinctive personality and craniofacial features), * LIMK1*, * CYLN2*.

**Phenotype:** "elfin facies" (periorbital fullness, stellate iris pattern, wide mouth, small upturned nose), supravalvular aortic stenosis and other arteriopathies (~70%), connective tissue laxity, infantile hypercalcemia (transient, can be severe), short stature, **a striking cognitive dissociation**: severe visuospatial construction deficits but relatively preserved language, face recognition and social engagement — individuals are often described as "cocktail party" personality: overly friendly, anxious, empathetic, with strong musical interest. Cardiovascular disease is the major cause of morbidity/mortality; calcium and vitamin D status requires lifelong monitoring.

#### 9.3.6 Cri-du-chat syndrome (5p deletion)

A terminal deletion of the short arm of chromosome 5 (5p15.3–p15.2), usually de novo (~85%). The name derives from the characteristic high-pitched cat-like cry of infancy (due to laryngeal/neuromuscular anomalies). Features: severe intellectual disability, microcephaly, characteristic facies (round face, hypertelorism, epicanthal folds), hypotonia, feeding difficulties, and structural anomalies. The critical region for the cry maps to 5p15.3; the critical region for the intellectual disability to 5p15.2. Survival to adulthood is common with supportive care; older individuals have a recognizable behavioral phenotype.

#### 9.3.7 Other microdeletion/microduplication syndromes worth knowing

- **1p36 deletion** — the most common terminal deletion syndrome; intellectual disability, seizures, hypotonia, characteristic facies, congenital heart defects, hearing loss.
- **Wolf–Hirschhorn syndrome (4p16.3 deletion)** — severe growth restriction, intellectual disability, characteristic "Greek helmet" facies, midline defects; often lethal in infancy.
- **Pallister–Killian syndrome** — mosaic tetrasomy 12p from an isochromosome 12p; coarse facies, sparse hair, developmental delay; diagnosis requires detecting the mosaic marker chromosome.
- **Sotos syndrome (5q35 NSD1 deletion/mutation)** — cerebral gigantism, overgrowth, advanced bone age.
- **Potocki–Lupski/17p11.2 duplication** — reciprocal of Smith–Magenis (17p11.2 deletion: self-injurious behavior, sleep inversion, distinctive facies).
- **1q21.1 deletion/duplication, 16p11.2 deletion/duplication, 15q13.3, 15q24, 16p13.11** — recurrent CNVs associated with neurodevelopmental disorders and variable penetrance; interpretive caution required because these are "risk factor" CNVs, not fully penetrant Mendelian lesions.

The overarching clinical point: **a CNV is not automatically pathogenic**. Interpretation requires evaluating gene content, inheritance (de novo vs. inherited), population frequency of the CNV (DGV/gnomAD-SV databases), and phenotype specificity. Many CNVs are found in healthy individuals — e.g., the 16p13.11 duplication is present in ~0.2% of controls — and must be weighed carefully.

---

### 9.4 Single-gene disorders: the representative catalog

The Mendelian disorders below illustrate the full range of molecular mechanisms and inheritance patterns. They are chosen not for completeness but for clinical importance, mechanistic diversity and their role in teaching variant interpretation.

#### 9.4.1 Cystic fibrosis (CF) — autosomal recessive, *CFTR* (7q31.2)

**Gene/protein:** *CFTR* encodes the cystic fibrosis transmembrane conductance regulator — a chloride channel that also regulates other ion channels (ENaC, bicarbonate transport). Defective CFTR → thick, dehydrated mucus in lungs, pancreas, intestine, vas deferens.

**Mutation spectrum:** >2,000 variants catalogued in CFTR2; ~90% of disease alleles in Europeans are the **ΔF508** deletion (loss of phenylalanine 508 → misfolding and degradation, class II processing defect). Other common variants include G551D (class III gating defect), R117H, 3849+10kb C→T (splice defect), and hundreds of rare variants. Variant class predicts residual function: class I (no protein: nonsense, frameshift), II (misfolding/trafficking: ΔF508), III (gating: G551D), IV (reduced conductance: R117H), V (reduced synthesis), VI (reduced stability).

**Phenotype:** chronic sinopulmonary infection, pancreatic insufficiency (~85%, malabsorption, diabetes), meconium ileus at birth, congenital bilateral absence of the vas deferens (CBAVD — male infertility), elevated sweat chloride (>60 mmol/L diagnostic), liver disease, osteoporosis, reduced fertility in females.

**Treatment revolution:** CFTR modulators — **ivacaftor** (potentiator, for gating mutations like G551D), **lumacaftor/ivacaftor** and **tezacaftor/ivacaftor/elexacaftor** (correctors + potentiator, for ΔF508 and many class II/III) — restore partial CFTR function and have transformed prognosis. CF is now a chronic disease with median survival >50 years; newborn screening (immunoreactive trypsinogen) enables presymptomatic diagnosis.

**Carrier screening:** offered to all couples of reproductive age (ACMG/ACOG guidelines); ~1/25–1/30 European carriers, higher in Ashkenazi (~1/24), lower in East Asian (~1/46) and African (~1/65) populations; carrier detection depends on panel population-matched variants.

#### 9.4.2 Sickle cell disease and thalassemias — *HBB* (11p15.5) and globin loci

**Sickle cell disease (SCD):** autosomal recessive; the sickle mutation is **c.20A>T (p.Glu6Val)** in *HBB* — glutamate → valine at position 6. HbS polymerizes under deoxygenation → sickled erythrocytes → vaso-occlusion (pain crises, acute chest syndrome, stroke, splenic infarction), hemolysis, and organ damage. Genotypes: HbSS (most severe), HbS/β-thalassemia, HbSC (milder), HbS/HbO-Arab, etc.

**Thalassemias:** quantitative globin-chain defects — **α-thalassemia** (deletions of α-globin genes on 16p13.3; α-thalassemia trait from one/two deletions, HbH disease from three, hydrops fetalis from four — incompatible with life without intrauterine transfusion) and **β-thalassemia** (point mutations reducing β-globin: β-thalassemia major = Cooley anemia, severe transfusion-dependent anemia; β-thalassemia intermedia = intermediate; trait = silent carrier). Genotype-phenotype correlation is complex because β-globin expression varies by promoter mutations, and HbF (fetal hemoglobin) level modifies severity — hydroxyurea, which raises HbF, is a key therapy; gene therapy (betibeglogene autotemcel/Lyfgenia, exa-cel/Casgevy) now offers curative options for SCD and β-thalassemia.

**Population genetics:** both disorders persist at high frequency in malaria zones (heterozygote advantage — *Plasmodium* cannot complete its life cycle in sickle trait or thalassemia trait erythrocytes), illustrating selection maintaining "disease" alleles. Carrier screening is standard in at-risk populations and in newborn screening programs.

#### 9.4.3 Tay–Sachs disease — autosomal recessive, *HEXA* (15q23)

**Gene/protein:** *HEXA* encodes the α-subunit of **hexosaminidase A**, a lysosomal enzyme that degrades GM2 ganglioside. Deficiency → GM2 accumulation in neurons → progressive neurodegeneration.

**Forms:** infantile (most common in Ashkenazi Jews — carrier frequency ~1/27; also French-Canadian, Cajun, Irish populations): normal development for ~6 months then rapid regression — hypotonia, exaggerated startle, cherry-red spot on macula, seizures, death by age ~4. Juvenile and adult/late-onset forms exist with slower progression.

**Screening:** carrier screening programs since the 1970s dramatically reduced incidence in screened populations; enzyme assay (hexosaminidase A activity) plus molecular testing; pseudodeficiency alleles complicate interpretation. No effective treatment — management is supportive; carrier screening remains the only effective "treatment."

#### 9.4.4 Gaucher disease — autosomal recessive, *GBA* (1q21)

**Gene/protein:** *GBA* encodes **glucocerebrosidase**, a lysosomal enzyme degrading glucocerebroside (glucosylceramide). Deficiency → substrate accumulation in macrophages → "Gaucher cells" infiltrating spleen, liver, bone marrow, lungs.

**Types:** Type 1 (non-neuronopathic, most common — especially Ashkenazi Jewish, carrier frequency ~1/15): hepatosplenomegaly, cytopenias, bone crises/avascular necrosis, lung disease; variable severity, some asymptomatic. Type 2 (acute neuronopathic): severe, death in infancy. Type 3 (chronic neuronopathic): intermediate — neurological involvement with longer survival.

**Treatment:** enzyme replacement therapy (imiglucerase, velaglucerase alfa, taliglucerase alfa), substrate reduction therapy (eliglustat, miglustat), and recently gene therapy. *GBA* variants also confer risk for Parkinson disease (heterozygous carriers have ~5-fold increased PD risk) — a striking example of a "recessive disease gene" with dominant risk effects for a common disease, relevant to PGx and risk counseling.

#### 9.4.5 Huntington's disease — autosomal dominant, *HTT* (4p16.3)

**Gene/protein:** *HTT* encodes huntingtin, a large protein of uncertain function. The disease is caused by **CAG trinucleotide repeat expansion** in exon 1: normal <26 repeats; intermediate 27–35 (stable, may expand in offspring); **premutation/reduced penetrance 36–39** (may or may not cause disease, unstable); **full mutation ≥40** (fully penetrant). Each generation can expand the repeat (anticipation) — affected children may have earlier onset than parents.

**Phenotype:** adult-onset chorea (involuntary movements), cognitive decline (subcortical dementia), psychiatric symptoms (depression, psychosis, apathy), and progressive functional decline over ~15–20 years. Juvenile Huntington's (onset <20) presents with rigidity, seizures and rapid decline — usually inherited from an affected father with a large expansion.

**Genetic testing:** predictive testing in at-risk adults is offered only after extensive counseling and a "right not to know" is respected — the archetypal example of presymptomatic genetic testing ethics. Prenatal diagnosis (including preimplantation genetic testing for monogenic disorders, PGTM) is available; exclusion testing (testing a partner's child without revealing the parent's status) is an option.

#### 9.4.6 Myotonic dystrophy — *DMPK* (19q13.32), AD

Type 1: CTG repeat expansion in the 3' UTR of *DMPK* — normal <37, premutation 38–49 (may cause mild symptoms), affected ≥50. The expanded RNA forms hairpins that sequester splicing factors (MBNL1, CUGBP1) → mis-splicing of hundreds of genes → multisystem disease: myotonia (delayed muscle relaxation), progressive muscle weakness, cataracts, cardiac conduction defects (sudden death risk), insulin resistance, excessive daytime sleepiness, frontal balding, cognitive impairment. Anticipation is pronounced — expansions of thousands of repeats cause congenital myotonic dystrophy (severe neonatal hypotonia, respiratory failure). Type 2 (CNBP/ZNF9 expansion) is milder, proximal weakness.

#### 9.4.7 Fragile X syndrome — X-linked, *FMR1* (Xq27.3)

**Mechanism:** CGG repeat expansion in the 5' UTR of *FMR1* (FMRP = fragile X mental retardation protein, an RNA-binding protein regulating translation). Normal <45 repeats; intermediate 45–54; **premutation 55–200** (mRNA overexpression — carriers at risk of FXTAS (fragile X-associated tremor/ataxia syndrome, a late-onset neurodegenerative disorder in older carriers) and FXPOI (premature ovarian insufficiency)); **full mutation >200** — the repeat triggers hypermethylation and histone modification silencing *FMR1* → no FMRP → fragile X syndrome.

**Phenotype (males):** intellectual disability (most common inherited cause of intellectual disability and autism in males), long face, large ears, macroorchidism, connective tissue laxity, ADHD/autism features. Females with full mutations are milder due to X-inactivation skewing; females with premutations have FXPOI/FXTAS risk.

**Testing:** repeat sizing by PCR + Southern blot (PCR fails on large expansions); methylation analysis confirms full mutation; carrier screening in high-risk populations; important because premutation carriers need FXPOI/FXTAS counseling distinct from fragile X risk.

#### 9.4.8 Neurofibromatosis type 1 and 2 — tumor suppressor disorders

**NF1 (*NF1* gene, 17q11.2, AD):** neurofibromin, a GAP protein negatively regulating RAS signaling. Diagnostic criteria (≥2 of): ≥6 café-au-lait macules, ≥2 neurofibromas or one plexiform neurofibroma, axillary/inguinal freckling, ≥2 Lisch nodules (iris hamartomas), optic glioma, ≥2 skeletal lesions (sphenoid dysplasia, tibial pseudarthrosis), first-degree relative with NF1. Lifelong tumor predisposition — plexiform neurofibromas can transform to malignant peripheral nerve sheath tumors (~10% lifetime risk); learning disabilities common. **NF2 (*NF2*, 22q12.2, AD):** merlin/schwannomin, links membrane to cytoskeleton. Bilateral vestibular schwannomas (pathognomonic), meningiomas, ependymomas, cataracts, peripheral neuropathy; earlier onset and more severe than NF1.

#### 9.4.9 Tuberous sclerosis complex — *TSC1*/*TSC2*, AD

*TSC1* (9q34) encodes hamartin, *TSC2* (16p13.3) encodes tuberin; the TSC1–TSC2 complex inhibits mTORC1. Loss → constitutive mTOR activation → hamartomas in brain (cortical tubers, subependymal giant cell astrocytomas), skin (hypomelanotic macules/"ash leaf spots," facial angiofibromas, shagreen patches, ungual fibromas), kidneys (angiomyolipomas, renal cell carcinoma risk), lungs (LAM — lymphangioleiomyomatosis), heart (rhabdomyomas in infancy), and epilepsy (often infantile spasms). Diagnosis via clinical criteria + genetic testing; **everolimus** (mTOR inhibitor) is a disease-modifying therapy — the archetype of genotype-directed therapy in a Mendelian disease.

#### 9.4.10 Marfan syndrome and related connective tissue disorders — *FBN1* (15q21.1), AD

Fibrillin-1 is a microfibrillar glycoprotein; *FBN1* mutations → defective elastic fibers → aortic root dilation/aneurysm/dissection (the lethal complication), lens dislocation (ectopia lentis — upward), arachnodactyly, tall stature, pectus deformities, dural ectasia, mitral valve prolapse. Marfan is diagnosed clinically (Ghent criteria, revised 2010) and genetically; **TGF-β signaling** is secondarily dysregulated — losartan (ARB) trials target this; β-blockers remain standard for aortic protection. Related fibrillinopathies: MASS phenotype, familial thoracic aortic aneurysm/dissection, Loeys–Dietz syndrome (*TGFBR1/2* — more aggressive vascular disease), Ehlers–Danlos vascular type (*COL3A1*).

#### 9.4.11 Ehlers–Danlos syndromes — collagen and matrix disorders

The 2017 international classification recognizes 13 types. Key ones:

- **Classical EDS (cEDS):** *COL5A1/COL5A2* (mostly), sometimes *COL1A1*; skin hyperextensibility, atrophic scarring, joint hypermobility; wounds heal poorly.
- **Hypermobile EDS (hEDS):** the most common type; **no known molecular cause** — diagnosed clinically; joint hypermobility, pain, GI/dysautonomia comorbidity; a major example of a clinically defined syndrome awaiting molecular definition.
- **Vascular EDS (vEDS):** *COL3A1*, AD; thin translucent skin, characteristic facial appearance, arterial/uterine/intestinal rupture — life-threatening; surgical and pregnancy management differ radically from other types.
- **Kyphoscoliotic EDS:** *PLOD1*; severe congenital scoliosis, hypotonia.
- **Dermatosparaxis EDS:** *ADAMTS2*.

The clinical point: "EDS" is not one disease — molecular diagnosis determines prognosis and management (vascular vs. classical have completely different risks).

#### 9.4.12 Osteogenesis imperfecta — *COL1A1*/*COL1A2*, mostly AD

Type I collagen defects → bone fragility. Type I (COL1A1 null → reduced quantity, mild — blue sclerae, fractures in childhood, normal intelligence/lifespan near-normal); Type II (severe, lethal neonatal — "accordion" bones); Type III (severe, progressively deforming, wheelchair dependence); Type IV (moderate). Genotype-phenotype correlation is imperfect because glycine substitutions in the collagen triple helix vary by position; dominant-negative effects dominate. Bisphosphonates reduce fracture rate in moderate–severe types; newer therapies (antisense to increase COL1A1 expression, setrusumab anti-TGFβ antibody) are emerging.

#### 9.4.13 Muscular dystrophies — the structural and splicing spectrums

- **Duchenne muscular dystrophy (DMD):** X-linked recessive, *DMD* gene (Xp21, largest human gene ~2.4 Mb, 79 exons). Absent/near-absent **dystrophin** → progressive muscle degeneration; onset ~3–5 years, loss of ambulation ~12, respiratory/cardiac failure in 20s–30s without intervention. The gene's size makes it a hotspot for de novo mutations and enables **exon-skipping therapies** (eteplirsen, golodirsen, viltolarsen, casimersen) that restore the reading frame for specific exon mutations; microdystrophin gene therapy (delandistrogene moxeparvovec/Sarepta SRP-9001) is approved. **Becker MD** is allelic — in-frame deletions produce truncated but partially functional dystrophin → milder, later-onset disease. Carrier females can manifest (manifesting carriers) due to X-inactivation skewing.
- **Myotonic dystrophy type 1** — covered above; the most common adult-onset muscular dystrophy.
- **Facioscapulohumeral muscular dystrophy (FSHD1):** contraction of the D4Z4 repeat array on 4q35 (normally 11–100 repeats; disease <10 repeats) → derepression of *DUX4* → muscle degeneration; also FSHD2 (digenic: *SMCHD1* mutation + permissive D4Z4 haplotype) — a rare example of a digenic inheritance requiring two hits.
- **Limb-girdle muscular dystrophies (LGMD):** a genetically heterogeneous group (>30 genes): LGMD2A (calpain-3), 2B (dysferlin), 2I (FKRP), etc.; recessive; onset variable.
- **Spinal muscular atrophy (SMA):** *SMN1* deletion/mutation on 5q13; *SMN2* copy number modifies severity — the paradigm of a modifier gene determining phenotype; **nusinersen, onasemnogene abeparvovec (Zolgensma gene therapy), risdiplam** are transformative treatments — the exemplar of newborn screening enabling pre-symptomatic treatment.
- **Charcot–Marie–Tooth disease:** the most common inherited neuropathy; *PMP22* duplication (CMT1A) — MLPA-detectable — is the classic dosage-sensitive neuropathy.

---

### 9.5 Mitochondrial inheritance in detail

Mitochondrial DNA is a small (16,569 bp), circular, maternally inherited genome encoding 13 oxidative phosphorylation proteins, 22 tRNAs and 2 rRNAs; the remaining ~1,500 mitochondrial proteins are nuclear-encoded and imported. Mitochondrial disease results from pathogenic variants in **both genomes** — a unique dual-genome architecture that complicates diagnosis, counseling and therapy.

#### 9.5.1 Maternal inheritance and heteroplasmy

- **Maternal inheritance:** sperm mitochondria are degraded after fertilization (with rare paternal leakage documented); essentially all mtDNA is maternally transmitted. Affected fathers do not transmit mtDNA disease (though nuclear mitochondrial genes can be paternally transmitted).
- **Heteroplasmy:** cells contain hundreds–thousands of mtDNA copies; pathogenic and wild-type mtDNA coexist in varying proportions. The **threshold effect** means disease manifests only when the mutant load exceeds a tissue-specific threshold (~60–90% depending on tissue energy demand). Heteroplasmy levels vary between tissues and can shift during development — explaining why affected individuals show different organ involvement and why the same mother can have children with different severity.
- **The mitochondrial bottleneck:** during oogenesis, mtDNA copy number is reduced then re-expanded, causing rapid shifts in heteroplasmy between generations — a mother at 30% mutant load can produce an egg at 80% (affected child) or 5% (unaffected). This makes recurrence risk for mtDNA disease difficult to predict precisely; empirical risks apply.
- **Mitotic segregation:** heteroplasmy shifts during mitosis in somatic tissues → segmental (e.g., segmental mtDNA deletion syndromes) or progressive worsening over time in some disorders.

#### 9.5.2 mtDNA disease spectrum

- **MELAS** (mitochondrial encephalomyopathy, lactic acidosis, stroke-like episodes): m.3243A>G in *MT-TL1* (tRNA^Leu) is the commonest mutation; stroke-like episodes before age 40, seizures, dementia, short stature, hearing loss, diabetes; maternally inherited; heteroplasmy determines severity.
- **MERRF** (myoclonic epilepsy with ragged-red fibers): m.8344A>G in *MT-TK* (tRNA^Lys); myoclonus, seizures, ataxia, ragged-red fibers on muscle biopsy (modified Gomori trichrome), lactic acidosis.
- **LHON** (Leber hereditary optic neuropathy): mtDNA point mutations (m.11778G>A most common, m.3460G>A, m.14484C>T) affecting complex I → bilateral central vision loss in young adults; male predominance (~50% of carriers affected — incomplete penetrance possibly related to nuclear/X modifiers and smoking); maternally inherited but only ~50% of carrier females and fewer males develop disease — a model of incomplete penetrance in mtDNA disease.
- **Kearns–Sayre syndrome:** large-scale mtDNA deletions (~1.3–7.7 kb) → progressive external ophthalmoplegia, pigmentary retinopathy, cardiac conduction defects; usually sporadic (deletions are often de novo, arising during development); deletion size correlates with severity.
- **Pearson syndrome:** large mtDNA deletions with sideroblastic anemia and pancreatic insufficiency in infancy; often progresses to Kearns–Sayre — illustrating that deletion size determines phenotype.
- **Leigh syndrome:** subacute necrotizing encephalomyelopathy — caused by both mtDNA mutations (e.g., m.8993T>G in *MT-ATP6*, "NARP/MILS" spectrum) and many nuclear genes (SURF1, NDUFS*, etc.) — a prototype of dual-genome disease.
- **Mitochondrial depletion syndromes:** nuclear gene defects (e.g., *TK2*, *SUCLA2*, *DGUOK*, *MPV17*) causing reduced mtDNA copy number → Alpers syndrome, hepatocerebral mtDNA depletion.

#### 9.5.3 Nuclear mitochondrial disorders and mitonuclear interaction

The ~1,500 nuclear-encoded mitochondrial proteins mean most "mitochondrial diseases" are actually **nuclear Mendelian disorders**: OXPHOS assembly factors (e.g., *SURF1* in Leigh), mtDNA replication factors (*POLG*, *TWNK*, *RRM2B* — *POLG* mutations cause Alpers, PEO, ataxia-neuropathy spectrum), mitochondrial translation factors, and cofactor synthesis genes. These follow standard Mendelian inheritance — the identical phenotype can arise from mtDNA or nuclear defects, a diagnostic challenge resolved only by sequencing both genomes (the "mitochondrial genome + nuclear OXPHOS panel" approach, now often whole exome/genome with dedicated mtDNA analysis).

**Mitochondrial replacement therapy ("three-parent IVF"):** approved in the UK (2015 regulations) and legal in some jurisdictions; transfers the nuclear genome from an affected mother's egg to an enucleated donor egg containing healthy mtDNA → prevents transmission of mtDNA disease while ~0.1% carryover of mutant mtDNA remains. Ethical and regulatory debates continue about germline modification.

#### 9.5.4 Diagnostic approach to suspected mitochondrial disease

1. **Clinical suspicion:** multisystem involvement, lactic acidosis, ragged-red fibers, family history consistent with maternal inheritance.
2. **Biochemical:** blood/CSF lactate, pyruvate, alanine, acylcarnitine profile; muscle biopsy historically definitive (COX-negative/SDH-positive fibers, ragged-red fibers) but largely replaced by genetic testing.
3. **Genetic:** mtDNA genome sequencing (detects point mutations and deletions; heteroplasmy quantification); if negative, nuclear gene panels/exome with mtDNA-aware analysis; deletion testing in muscle (heteroplasmy is tissue-specific — blood may miss it).
4. **Functional:** respiratory chain enzyme assays on muscle; fibroblast studies for some defects.

**Management:** no disease-modifying therapy for most mtDNA diseases; supportive care, avoidance of mitochondrial toxins (valproate, aminoglycosides, linezolid — these can precipitate or worsen disease), cofactor supplementation (CoQ10, riboflavin, thiamine — evidence limited), and multidisciplinary care. LHON has emerging gene therapy (lenadogene nolparvovec/GenSight) and idebenone trials.

---

### 9.6 Synthesis: what chromosomal and single-gene detail teaches

Three principles emerge from the disease catalog:

1. **Mechanism predicts pattern predicts risk.** Nondisjunction, NAHR-mediated deletions, imprinting defects, repeat expansions and heteroplasmy each have characteristic inheritance patterns, recurrence risks and prenatal diagnostic options. A cytogeneticist's first question is "what mechanism?" — it determines everything downstream.
2. **Dosage and timing are everything.** Trisomy 21 is viable; trisomy 16 is lethal. Haploinsufficiency of *SHOX* explains Turner stature; triplication of *APP* explains Alzheimer pathology. The same gene at different dosage or in different developmental windows produces different diseases.
3. **The molecular diagnosis redefines the clinical category.** "Muscular dystrophy," "Ehlers–Danlos," "intellectual disability" are phenotypic buckets containing dozens of molecular diseases with different prognoses, treatments and inheritance patterns. Genomic medicine's central promise — and current bottleneck — is replacing the bucket with the mechanism.

---

*Part 003 complete (~7,000 words): cytogenetic techniques (karyotype, FISH, array CGH/SNP arrays, resolution hierarchy), mechanisms of chromosomal abnormality (nondisjunction, structural rearrangements, imprinting/UPD), chromosomal disorders in detail (Down, Turner, Klinefelter/sex chromosome aneuploidies, 22q11.2/DiGeorge, Williams, cri-du-chat, microdeletion syndromes), single-gene disorder catalog (CF, sickle cell/thalassemia, Tay–Sachs, Gaucher, Huntington's, myotonic dystrophy, fragile X, NF1/2, TSC, Marfan, EDS, OI, muscular dystrophies), and mitochondrial inheritance (heteroplasmy, threshold, bottleneck, mtDNA disease spectrum, nuclear mitochondrial disorders, diagnosis).*

**Next installment (Part 004):** genomic medicine — NGS platforms and variant calling, ACMG/AMP classification in depth, the VUS problem, incidental findings (ACMG SF v3.2), cascade screening, newborn screening genomics, pharmacogenomics (CPIC, PharmGKB), population genomics (gnomAD, UK Biobank, All of Us), polygenic risk scores, direct-to-consumer genomics, and genetic counseling practice.
