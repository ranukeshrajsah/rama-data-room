---
domain_id: MMC-24-114
title: "Molecular Epidemiology and Phylodynamics"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-12-15
author_agent: agent-mmc-p22-26
keywords: [molecular epidemiology, phylodynamics, phylogenetics, genomic epidemiology, SNP typing, MLST, outbreak investigation, transmission chains, phylogeography, genomic surveillance]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/24_MICROBIAL_EPIDEMIOLOGY_PUBLIC_HEALTH/CH114_molecular_epidemiology_and_phylodynamics.md
document_type: chapter
last_reviewed: 2026-12-15
---

# Molecular Epidemiology and Phylodynamics

## Abstract

Molecular epidemiology uses genetic information to track pathogen transmission, identify outbreak sources, and understand evolutionary dynamics during epidemics. This chapter covers the genomic tools of molecular epidemiology: whole-genome sequencing (WGS) for outbreak investigation, strain typing methods (MLST, cgMLST, SNP analysis, PFGE legacy), and the analysis of transmission chains. It describes phylodynamics—the integration of phylogenetics with epidemiological models—to estimate transmission parameters (R0, generation time, superspreading), reconstruct ancestral states, and infer spatial spread. Applications include real-time genomic surveillance of SARS-CoV-2, influenza, tuberculosis, and foodborne pathogens; detection of antimicrobial resistance emergence; and identification of transmission networks in hospitals and communities. The chapter emphasizes both the power of genomic data to resolve outbreaks and the challenges of interpretation, including sampling bias, recombination, and the need for epidemiological context.

## Keywords

molecular epidemiology, phylodynamics, phylogenetics, genomic epidemiology, SNP typing, MLST, cgMLST, outbreak investigation, transmission chains, phylogeography, genomic surveillance, superspreading

## 1. From Phenotype to Genotype

Traditional epidemiology relied on phenotypic markers (serotyping, biotyping, antibiotic susceptibility patterns) to track strains [HISTORICAL]. Molecular methods revolutionized this: DNA fingerprinting (RFLP, PFGE) provided higher resolution; PCR-based methods enabled rapid detection; and WGS now provides near-complete genetic information for every isolate [ESTABLISHED].

**Advantages of WGS**: simultaneous detection of species, strain, virulence factors, antimicrobial resistance genes, and phylogenetic relationships; standardized, reproducible, and increasingly affordable ($50–200 per bacterial genome) [ESTABLISHED]. **Limitations**: requires bioinformatics expertise, reference databases, and epidemiological context for interpretation [ESTABLISHED].

## 2. Genomic Typing Methods

### 2.1 Multi-Locus Sequence Typing (MLST)

MLST sequences 7 housekeeping genes and assigns allelic profiles; each unique profile is a sequence type (ST) [ESTABLISHED]. **Applications**: long-term epidemiology, population structure, tracking global spread of clones (e.g., *S. aureus* ST239, *E. coli* ST131) [ESTABLISHED]. **Resolution**: sufficient for species-level and clone-level analysis but insufficient for outbreak investigation of closely related isolates [ESTABLISHED].

**cgMLST**: extends MLST to thousands of core genome loci; provides much higher resolution for outbreak investigation; standard for *S. aureus*, *E. coli*, *Salmonella*, *C. difficile* [ESTABLISHED].

### 2.2 SNP Analysis

**Single nucleotide polymorphisms (SNPs)** accumulate at relatively constant rates; SNP distance between isolates indicates relatedness [ESTABLISHED]. **Thresholds**: outbreak isolates typically differ by <10–50 SNPs (organism-dependent); unrelated isolates differ by thousands [ESTABLISHED].

**Tools**: **Snippy**, **Parsnp**, **kSNP**, **Harvest** for SNP calling and phylogeny; **Gubbins** removes recombination before phylogenetic analysis [ESTABLISHED].

**Advantages**: highest resolution; detects microevolution during outbreaks; distinguishes transmission chains [ESTABLISHED]. **Challenges**: requires reference genome; recombination can confound; homoplasy (convergent evolution) creates false relatedness [ESTABLISHED].

### 2.3 Whole-Genome MLST and Core Genome Phylogeny

**Core genome phylogeny**: align concatenated single-copy orthologs shared across strains; more robust than single-gene or SNP-only trees for deep relationships [ESTABLISHED]. **Tools**: **Roary**, **Panaroo** for pangenome; **IQ-TREE**, **RAxML** for phylogenetics [ESTABLISHED].

### 2.4 Legacy Methods

**PFGE** (pulsed-field gel electrophoresis): separated large DNA fragments; was gold standard for outbreak investigation in 1990s–2000s; labor-intensive, poor inter-lab reproducibility; largely replaced by WGS [HISTORICAL]. **RFLP**, **ribotyping**, **IS typing**: older methods now superseded [HISTORICAL].

## 3. Outbreak Investigation with Genomics

### 3.1 Workflow

1. **Isolate collection**: obtain cultures from cases, contacts, and suspected sources [ESTABLISHED].
2. **WGS**: sequence isolates; assemble genomes [ESTABLISHED].
3. **Quality control**: check assembly quality, contamination [ESTABLISHED].
4. **Typing**: SNP analysis or cgMLST for relatedness [ESTABLISHED].
5. **Phylogenetic analysis**: construct trees showing relationships [ESTABLISHED].
6. **Interpretation**: integrate with epidemiological data (dates, locations, exposures) [ESTABLISHED].

### 3.2 Interpreting Genomic Relatedness

**Closely related isolates** (few SNPs) suggest recent common ancestor and possible transmission link [ESTABLISHED]. **Distant isolates** suggest separate sources or longer time since divergence [ESTABLISHED]. **Identical isolates** may indicate point-source outbreak or ongoing transmission [ESTABLISHED].

**Caveats**: identical genomes can arise independently (convergent evolution); recombination can obscure relationships; sampling bias affects conclusions [ESTABLISHED].

### 3.3 Examples

- **E. coli O157:H7 outbreaks**: WGS linked cases to specific food sources; identified novel serotypes [ESTABLISHED].
- **S. aureus CC398**: livestock-associated MRSA spread to humans; genomic analysis revealed transmission routes [ESTABLISHED].
- **C. difficile outbreaks**: WGS distinguished hospital-acquired vs. community strains; identified hypervirulent ribotypes [ESTABLISHED].
- **Salmonella outbreaks**: WGS linked cases across states and countries; identified contaminated products [ESTABLISHED].

## 4. Phylodynamics

### 4.1 Concept

Phylodynamics integrates phylogenetic trees with epidemiological models to infer transmission dynamics from genetic data [ESTABLISHED]. Developed by Grenfell, Pybus, and colleagues in early 2000s [ESTABLISHED].

**Key parameters inferred**: effective population size (Ne), growth rate, R0, generation time, population structure, migration rates [ESTABLISHED].

### 4.2 Methods

**Coalescent models**: trace ancestry backward in time; estimate Ne(t) over time [ESTABLISHED]. **Birth-death models**: model speciation/extinction forward in time; estimate R0, sampling proportion, removal rate [ESTABLISHED].

**Tools**: **BEAST** (Bayesian Evolutionary Analysis Sampling Trees), **BEAST2**, **MASCOT**, **BDSKY** [ESTABLISHED]. **Nextstrain**: real-time phylodynamic analysis platform used for SARS-CoV-2, influenza, Ebola, Zika [ESTABLISHED].

### 4.3 Applications

**Estimating R0**: from phylogenetic tree shape and sampling times; can estimate time-varying R0 during interventions [ESTABLISHED]. **Dating origins**: molecular clock estimates when pathogen emerged (e.g., HIV ~1920s, SARS-CoV-2 ~late 2019) [ESTABLISHED]. **Tracking spread**: phylogeography infers geographic origins and migration routes [ESTABLISHED]. **Detecting selection**: identify adaptive mutations (e.g., immune escape, drug resistance) [ESTABLISHED].

### 4.4 Limitations

**Sampling bias**: sequences overrepresent certain regions, time periods, or populations [ESTABLISHED]. **Model assumptions**: coalescent and birth-death models assume specific population dynamics; violations bias estimates [ESTABLISHED]. **Recombination**: violates tree assumptions; need recombinant-aware methods [ESTABLISHED]. **Temporal signal**: requires sampling over time; serially sampled data essential [ESTABLISHED].

## 5. Genomic Surveillance

### 5.1 Real-Time Genomic Surveillance

**SARS-CoV-2**: global genomic surveillance (GISAID, Nextstrain) tracked variant emergence (Alpha, Delta, Omicron) in real-time; informed public health responses [ESTABLISHED]. **Influenza**: WHO GISRS collects and sequences thousands of isolates annually for vaccine strain selection [ESTABLISHED]. **HIV**: drug resistance surveillance guides treatment guidelines [ESTABLISHED]. **TB**: genomic surveillance tracks MDR/XDR-TB spread [ESTABLISHED].

### 5.2 Public Health Genomics

**Reference laboratories**: national and international labs perform WGS for surveillance; **PulseNet** (US CDC) uses WGS for foodborne outbreak detection; **EnteroBase** tracks *Salmonella* and *E. coli* [ESTABLISHED]. **Data sharing**: GISAID, GenBank, ENA, SRA enable global collaboration but raise governance issues (data ownership, pathogen sharing) [ESTABLISHED].

### 5.3 Antimicrobial Resistance Genomics

WGS detects resistance genes and mutations; predicts phenotype; tracks resistance emergence and spread [ESTABLISHED]. **Tools**: **AMRFinderPlus**, **ResFinder**, **CARD**, **PointFinder** [ESTABLISHED]. **Limitations**: genotype-phenotype discordance; novel mechanisms not in databases; heteroresistance [ESTABLISHED].

## 6. Phylogeography

Phylogeography infers geographic spread from phylogenetic trees annotated with location [ESTABLISHED]. **Discrete traits**: locations as categorical states; **continuous traits**: latitude/longitude [ESTABLISHED]. **Tools**: **BEAST** with discrete phylogeography, **MASCOT**, **TreeTime** [ESTABLISHED].

**Applications**: track Ebola spread in West Africa 2014, SARS-CoV-2 global spread, Zika introduction to Americas, TB migration patterns [ESTABLISHED]. **Challenges**: sampling bias toward certain locations; travel history often unknown; model complexity [ESTABLISHED].

## 7. Challenges and Future Directions

### 7.1 Interpretation Challenges

**Epidemiological context**: genomic relatedness must be interpreted with case dates, locations, exposures; identical genomes may reflect point source or ongoing transmission [ESTABLISHED]. **Sampling**: biased sampling (hospital-based, wealthy countries) distorts inference [ESTABLISHED]. **Recombination**: bacterial recombination complicates phylogenies; need recombinant-aware methods [ESTABLISHED]. **Horizontal gene transfer**: mobile elements (plasmids, transposons) move between lineages; can spread resistance independently of chromosomal phylogeny [ESTABLISHED].

### 7.2 Emerging Methods

**Long-read sequencing**: resolves repetitive regions and plasmids; improves outbreak resolution [EMERGING]. **Single-cell genomics**: sequence individual cells; detect within-host diversity [EMERGING]. **Real-time sequencing**: portable nanopore devices enable field-based outbreak investigation [EMERGING]. **AI integration**: machine learning for outbreak prediction, transmission inference, variant characterization [EMERGING].

### 7.3 Data Governance

Genomic data sharing raises issues: pathogen sequences could enable synthesis of dangerous agents (biosecurity concern); data ownership and benefit-sharing in international collaborations; privacy for human-associated pathogens [EMERGING]. WHO Pathogen Access Benefit-Sharing Framework addresses some of these issues [ESTABLISHED].

## 8. Case Studies in Molecular Epidemiology

### 8.1 SARS-CoV-2 Genomic Surveillance

The COVID-19 pandemic demonstrated the power and challenges of real-time genomic surveillance. GISAID and Nextstrain enabled tracking of variant emergence (Alpha, Beta, Gamma, Delta, Omicron sublineages) within weeks of detection [ESTABLISHED]. Phylodynamic analysis estimated R0 for each variant, tracked geographic spread, and identified superspreading events [ESTABLISHED]. **Challenges**: uneven global sequencing (overrepresentation of wealthy countries), sampling bias, rapid evolution outpacing analysis [ESTABLISHED]. **Impact**: genomic surveillance informed vaccine updates, travel restrictions, and public health messaging [ESTABLISHED].

### 8.2 Foodborne Outbreak Investigation

PulseNet (CDC) uses WGS to detect and investigate foodborne outbreaks: *Salmonella*, *E. coli* O157:H7, *Listeria*, *Campylobacter* [ESTABLISHED]. Genomic clustering identifies outbreak strains; comparison to PulseNet database identifies sources (e.g., specific food products, processing plants) [ESTABLISHED]. **Example**: 2008 *Salmonella* Saintpaul outbreak linked to tomatoes; 2011 *E. coli* O104:H4 outbreak in Germany linked to fenugreek sprouts [ESTABLISHED].

### 8.3 Hospital Outbreaks

WGS resolved hospital outbreaks of MRSA, VRE, CRE, *C. difficile* by distinguishing transmission chains from independent acquisitions [ESTABLISHED]. Identified environmental reservoirs, contaminated equipment, and healthcare worker colonization [ESTABLISHED]. **Example**: *C. difficile* outbreak in Quebec hospital traced to contaminated equipment [ESTABLISHED].

### 8.4 Tuberculosis Molecular Epidemiology

MIRU-VNTR and WGS track TB transmission in communities; distinguish recent transmission from reactivation; identify outbreak clusters [ESTABLISHED]. Revealed that most TB cases in low-incidence settings are reactivation of latent infection, not recent transmission [ESTABLISHED].

## 9. Data Governance and Sharing

### 9.1 Data Sharing Frameworks

**GISAID**: requires registration and agreement to data use terms; widely used for influenza and SARS-CoV-2 [ESTABLISHED]. **GenBank/ENA/SRA**: open access; used for bacterial and viral genomes [ESTABLISHED]. **WHO Pathogen Access and Benefit-Sharing Framework** (2022): balances access to pathogen sequences with benefit-sharing for countries providing samples [ESTABLISHED].

### 9.2 Governance Challenges

**Dual-use concerns**: pathogen sequences could enable synthesis of dangerous agents; some databases restrict access [EMERGING]. **Data ownership**: who owns sequences—researchers, institutions, countries of origin? [CONTESTED]. **Benefit-sharing**: samples from LMICs often sequenced in HICs; benefits (publications, patents) may not flow back [ESTABLISHED]. **Privacy**: human-associated pathogen sequences could reveal individual information [EMERGING].

## 10. Phylodynamic Methods in Detail

### 10.1 Molecular Clock Models

Phylodynamic analyses require a molecular clock model relating genetic divergence to time. **Strict clock**: constant rate across lineages; **relaxed clock**: rate varies among lineages (log-normal or exponential distribution); **uncorrelated relaxed clock**: rates independent across branches [ESTABLISHED]. **BEAST** implements these with Bayesian inference; **TreeTime** offers fast maximum-likelihood dating [ESTABLISHED]. **Temporal signal**: sufficient sampling over time required; root-to-tip regression assesses clock-likeness [ESTABLISHED].

### 10.2 Birth-Death Models

Birth-death skyline models estimate effective population size (Ne) through time, incorporating sampling times and rates [ESTABLISHED]. Parameters: birth rate (λ), death rate (μ), sampling rate (ψ); R0 estimated as λ/(μ+ψ) under assumptions [ESTABLISHED]. **BDSKY** (birth-death skyline serial) model handles serially sampled data with time-varying parameters [ESTABLISHED]. **Structured coalescent** models population structure and migration [ESTABLISHED].

### 10.3 Phylogeographic Models

**Discrete phylogeography**: locations as discrete states; estimates migration rates between locations [ESTABLISHED]. **Continuous phylogeography**: geographic coordinates as continuous traits; reconstructs ancestral locations [ESTABLISHED]. **Validation**: simulation studies test method performance; empirical validation against known epidemiological data [ESTABLISHED].

### 10.4 Recombination and HGT

Bacterial recombination violates tree assumptions; methods like **Gubbins**, **ClonalFrameML** identify and remove recombinant regions before phylogenetic analysis [ESTABLISHED]. **HGT** complicates species-level phylogenies; mobile elements (plasmids, transposons) move independently of chromosomal phylogeny [ESTABLISHED]. **Core genome approaches** minimize HGT effects by focusing on conserved loci [ESTABLISHED].

## 11. Limitations, Validation, and Future Directions

### 11.1 Sampling Limitations

**Biased sampling**: sequences overrepresent certain regions, time periods, or populations; wealthy countries sequence more than LMICs [ESTABLISHED]. **Temporal gaps**: missing sampling periods obscure dynamics; retrospective studies limited [ESTABLISHED]. **Clinical bias**: hospital-based sampling misses community transmission [ESTABLISHED]. **Mitigation**: targeted sampling, statistical corrections, acknowledgment of uncertainty [ESTABLISHED].

### 11.2 Model Limitations

**Model misspecification**: coalescent and birth-death models assume specific population dynamics; violations bias estimates [ESTABLISHED]. **Parameter identifiability**: some parameters (e.g., sampling proportion) difficult to estimate [ESTABLISHED]. **Computational limits**: large datasets (>10,000 genomes) challenging; approximations needed [ESTABLISHED].

### 11.3 Emerging Methods

**Long-read sequencing**: resolves repetitive regions and plasmids; improves transmission inference [EMERGING]. **Single-cell genomics**: within-host diversity; transmission bottleneck analysis [EMERGING]. **Machine learning**: predict transmission from genomic + epidemiological data; outbreak detection [EMERGING]. **Real-time integration**: genomic data integrated with contact tracing, mobility data, environmental data [EMERGING].

## 12. Practical Guide to Genomic Epidemiology

### 12.1 Sample Collection and Sequencing

**Sampling strategy**: represent outbreak population; include suspected sources and environmental isolates [ESTABLISHED]. **Sequencing platform**: Illumina for most applications; long reads for complex genomes [ESTABLISHED]. **Coverage**: 30–100× for bacterial genomes; higher for low-biomass samples [ESTABLISHED]. **Quality control**: check assembly quality, contamination, completeness [ESTABLISHED].

### 12.2 Analysis Workflow

**Assembly**: SPAdes, Unicycler for bacterial genomes [ESTABLISHED]. **Typing**: MLST, cgMLST for strain characterization [ESTABLISHED]. **Phylogenetics**: SNP-based or core genome phylogeny [ESTABLISHED]. **Interpretation**: integrate with epidemiological data (dates, locations, exposures) [ESTABLISHED].

### 12.3 Reporting and Communication

**Report**: include methods, results, interpretation, limitations; visualizations (trees, SNP distances, timelines) [ESTABLISHED]. **Communication**: translate findings for public health action; avoid overinterpretation [ESTABLISHED]. **Data sharing**: deposit sequences in public databases; respect data governance [ESTABLISHED].

## 13. Integration with Traditional Epidemiology

### 13.1 Complementary Approaches

Genomic epidemiology complements, not replaces, traditional epidemiology: case finding, contact tracing, environmental investigation, and serosurveys provide context that genomics alone cannot [ESTABLISHED]. **Example**: genomic clustering identifies transmission chains; contact tracing identifies exposure routes [ESTABLISHED]. **Integration**: combine genomic relatedness with temporal, spatial, and exposure data for comprehensive outbreak understanding [ESTABLISHED].

### 13.2 When Genomics Helps Most

**Point-source outbreaks**: WGS links cases to specific sources (food, water, environment) [ESTABLISHED]. **Nosocomial transmission**: distinguishes hospital-acquired vs. community strains [ESTABLISHED]. **Silent transmission**: detects cryptic spread missed by surveillance [ESTABLISHED]. **Novel pathogens**: rapid characterization of emerging threats [ESTABLISHED]. **Antimicrobial resistance**: tracks resistance gene spread [ESTABLISHED].

### 13.3 When Genomics Is Limited

**Low sampling density**: sparse sequencing misses transmission chains [ESTABLISHED]. **High diversity pathogens**: RNA viruses with high mutation rates challenging [ESTABLISHED]. **Recombination**: bacterial recombination obscures phylogenies [ESTABLISHED]. **Resource-limited settings**: infrastructure and expertise gaps [ESTABLISHED]. **Interpretation complexity**: requires epidemiological context [ESTABLISHED].

## 14. Worked Example: Reconstructing a Hospital Outbreak With Genomics

### 14.1 Scenario and Question

A hospital identifies five patients with carbapenem-resistant *Klebsiella pneumoniae* (CRKP) over three weeks (Section 3; Chapter 115). Traditional epidemiology cannot determine whether cases share a common source, are independently imported, or represent ongoing transmission; whole-genome sequencing of clinical isolates plus a convenience sample of environmental and staff isolates is used to reconstruct transmission (Section 12) [ESTABLISHED].

### 14.2 From Sequences to Transmission Clusters

Isolates are assembled (Chapter 110), annotated for resistance genes, and compared by core-genome SNP distance (Section 2). Pairwise SNP distances cluster the five clinical isolates within 0–8 SNPs of each other—far below the ~50–100 SNP threshold typical of unrelated *K. pneumoniae*—indicating recent common ancestry consistent with a single transmission chain [ESTABLISHED]. One environmental isolate from a sink drain matches the cluster within 3 SNPs, identifying a plausible reservoir; a sixth clinical isolate differs by >200 SNPs and represents an unrelated importation, illustrating how genomics distinguishes outbreak from background diversity [ESTABLISHED]. Plasmid analysis shows all cluster members carry the same *bla*KPC-bearing plasmid, while the unrelated isolate carries a different carbapenemase context, refining the mechanistic picture (Chapter 115) [ESTABLISHED].

### 14.3 Building the Transmission Tree

A maximum-likelihood phylogeny of cluster isolates plus historical isolates from the same sequence type (Section 4) shows the outbreak isolates form a monophyletic clade; a time-scaled tree (e.g., BEAST) estimates the time of the most recent common ancestor (tMRCA) at ~6 weeks before the first recognized case—suggesting cryptic circulation or environmental persistence predating detection [ESTABLISHED]. Branch lengths and sampling dates let analysts infer the likely order of transmission: the earliest-branching isolate corresponds to the index case, and descendants map plausibly onto ward movements documented in patient records [ESTABLISHED]. Confidence in tree topology is assessed by bootstrap support and by comparing multiple substitution models; poorly supported branches are treated as unresolved rather than over-interpreted [ESTABLISHED].

### 14.4 Integrating Epidemiological and Genomic Evidence

Genomic clustering is necessary but not sufficient evidence of transmission; epidemiological links must corroborate it (Section 13) [ESTABLISHED]. In this example, patient movement records show that cases 2–4 occupied the same ward room sequentially, consistent with environmental contamination of shared equipment; case 5's isolate is genomically identical but epidemiologically unlinked, prompting extended contact tracing that eventually identifies a shared outpatient clinic exposure [ESTABLISHED]. The discordant case demonstrates why genomic data **expand rather than replace** traditional investigation: it reveals transmission that contact tracing misses and excludes suspected links that are genetically implausible [ESTABLISHED].

### 14.5 Public Health Action and Communication

The genomic findings drive targeted interventions: enhanced environmental cleaning of the implicated ward, sink remediation, and screening of patients sharing the ward during the exposure window rather than hospital-wide screening, which would waste resources on unlinked cases [ESTABLISHED]. Reporting to public health agencies includes the SNP threshold used, the reference database, and the limitations of inference (e.g., unsampled intermediates, recombination) so that downstream users can interpret confidence appropriately (Section 9) [ESTABLISHED]. Real-time genomic surveillance platforms (Section 5) can automate such analyses at scale, but their outputs still require epidemiological interpretation [ESTABLISHED].

### 14.6 Lessons and Limitations

The case illustrates both the power and boundaries of genomic epidemiology [ESTABLISHED]. **Strengths**: SNP-level resolution distinguishes transmission from coincidental similarity; resistance-gene context adds mechanistic depth; environmental sampling can identify reservoirs. **Limitations**: sampling is never complete—missing intermediates can make direct transmission look indirect; recombination can distort distance-based clustering in some species; and genomic relatedness alone cannot establish direction or timing without epidemiological corroboration (Section 11) [ESTABLISHED]. The durable lesson: genomic epidemiology is most powerful as a **hypothesis-generating layer integrated with classical epidemiology**, not as a standalone arbiter of transmission [ESTABLISHED].

## 15. Genomic Surveillance of Antimicrobial Resistance: Methods and Interpretation

### 15.1 Why AMR Requires Genomic Surveillance

Phenotypic surveillance (antibiograms) tracks resistance rates but cannot distinguish whether resistance is spreading clonally, emerging independently, or being imported (Sections 5, 13) [ESTABLISHED]. Genomic surveillance adds the resolution needed to answer these questions: which resistance genes are present, on what mobile elements, in which lineages, and how they are moving through populations (Section 3; Chapter 115) [ESTABLISHED]. This distinction matters because interventions differ: clonal spread calls for infection control; independent emergence calls for antibiotic stewardship; importation calls for border screening and travel measures [ESTABLISHED].

### 15.2 Detecting and Contextualizing Resistance Genes

Resistance gene detection from WGS uses curated databases—**CARD** (Comprehensive Antibiotic Resistance Database), **ResFinder**, **AMRFinderPlus**—which match predicted proteins or nucleotide sequences against known resistance determinants [ESTABLISHED]. Detection is only the first step; **contextualization** determines epidemiological meaning: (i) is the gene on a plasmid (mobile, transmissible) or chromosome (clonal inheritance)? Plasmid reconstruction tools (e.g., plasmidSPAdes, cBar) and long-read sequencing resolve this; (ii) is the gene expressed and functional? Frameshifts, promoter mutations, or porin context can render a gene nonfunctional [ESTABLISHED]; (iii) does the isolate also carry compensatory mutations that stabilize resistance (e.g., porin loss accompanying carbapenemases)? [ESTABLISHED].

### 15.3 Plasmid Epidemiology

Plasmids are the primary vehicles for horizontal resistance spread, and plasmid-level analysis reveals transmission networks invisible to strain-level phylogenies (Section 13) [ESTABLISHED]. Plasmid typing schemes (e.g., replicon typing, plasmid MLST) classify plasmids by incompatibility groups and backbone lineages; identical plasmid backbones carrying different resistance cargo indicate recent horizontal transfer between strains [ESTABLISHED]. IncA/C, IncF, and IncI1 plasmids are common vectors for extended-spectrum β-lactamases and carbapenemases; their promiscuous host range explains rapid resistance dissemination across species boundaries (Chapter 115) [ESTABLISHED]. The epidemiological implication: controlling plasmid spread requires targeting the plasmid itself (e.g., plasmid-curing strategies) or the mobile genetic elements that mobilize it, not just the bacterial host [EMERGING].

### 15.4 Worked Example: Distinguishing Clonal Spread From Horizontal Transfer

A hospital detects rising rates of ceftriaxone-resistant *E. coli* [ESTABLISHED]. WGS of 100 isolates reveals: (i) two major sequence types (ST131 and ST38) dominate; (ii) within ST131, an IncF plasmid carrying *bla*CTX-M-15 is conserved across isolates, indicating clonal dissemination of a resistant lineage; (iii) the same plasmid backbone appears in ST38 isolates and in *Klebsiella pneumoniae*, indicating horizontal transfer of the plasmid between species; (iv) a third group of isolates carries *bla*CTX-M-14 on a different plasmid type, representing independent acquisition [ESTABLISHED]. The genomic data thus reveal **three distinct epidemiological processes**—clonal expansion, plasmid-mediated spread, and independent emergence—each requiring different control measures: contact precautions for the ST131 cluster, environmental cleaning and antibiotic stewardship to limit plasmid transfer, and surveillance for the emerging *bla*CTX-M-14 lineage [ESTABLISHED]. Without genomic resolution, these would appear as a single undifferentiated resistance trend (Section 3) [ESTABLISHED].

### 15.5 Integration With Phenotypic Surveillance

Genomic predictions of resistance must be validated against phenotypic testing because genotype–phenotype relationships are imperfect: some resistance genes are not expressed, some phenotypes arise from mechanisms not captured by current databases, and breakpoint interpretations require clinical correlation (Chapter 109) [ESTABLISHED]. Best practice integrates both: WGS for mechanism and transmission inference, phenotypic testing for clinical interpretation [ESTABLISHED]. Discrepancies between genotype and phenotype are scientifically informative—they reveal novel mechanisms or database gaps that warrant investigation [ESTABLISHED].

### 15.6 Limitations and Future Directions

Genomic AMR surveillance faces challenges: sequencing costs and infrastructure requirements limit coverage in resource-poor settings; data-sharing governance must balance rapid response with privacy and security concerns (Section 9); and the rapid evolution of resistance mechanisms means databases require continuous updating [ESTABLISHED]. Emerging approaches include metagenomic surveillance of resistance genes in wastewater and agricultural environments (Chapters 111, 115), and real-time sequencing integrated into clinical microbiology workflows for immediate infection-control decisions [EMERGING].

## 16. Conclusion / Synthesis

Molecular epidemiology and phylodynamics have transformed outbreak investigation from hypothesis-driven to data-driven science. WGS provides unprecedented resolution; phylodynamic methods extract epidemiological parameters from genetic data; and real-time genomic surveillance enables rapid response to emerging threats. The integration of genomic data with traditional epidemiology—case finding, contact tracing, environmental investigation—creates a powerful toolkit. Challenges remain in interpretation, sampling, and data governance, but the trajectory is clear: genomics will become as routine in epidemiology as microscopy is in diagnosis.

## Cross-References

- Chapter 110 (Sequence and Genome Analysis; MMC-23-110) — computational methods
- Chapter 113 (Infectious Disease Epidemiology; MMC-24-113) — epidemiological principles
- Chapter 115 (Antimicrobial Resistance and Public Health; MMC-24-115) — resistance genomics
- Chapter 108 (Molecular and Biochemical Methods; MMC-22-108) — sequencing methods
- Chapter 116 (Laboratory Biosafety; MMC-25-116) — biosafety for outbreak labs
- Chapter 119 (Uncultured Microbiology; MMC-26-119) — single-cell genomics

## References / Further Reading

- Didelot, X., Walker, A.S., Didelot, A., Lawson, D.J., Parker, M. "Methods for genomic epidemiology." *PLoS Comput. Biol.* 18: e1010097, 2022.
- Park, S.W., Sun, K., Champredon, D., Li, M., Bolker, B.M., Earn, D.J.D., Grenfell, B.T., Dushoff, J. "Forward-looking serial intervals correctly link epidemic growth to reproduction numbers." *Proc. Natl. Acad. Sci. USA* 118: e2100996118, 2021.
- Gostic, K.M. et al. "Practical considerations for measuring the effective reproduction number, Rt." *PLoS Comput. Biol.* 16: e1008409, 2020.
- Hadfield, J. et al. "Nextstrain: real-time tracking of pathogen evolution." *Bioinformatics* 34: 4121–4123, 2018.
- Kühnert, D. et al. "Phylodynamics with migration: a computational framework to quantify population structure, divergence and dispersal." *Mol. Biol. Evol.* 33: 2104–2117, 2016.
- WHO. *Pathogen Access and Benefit-Sharing Framework*, World Health Organization, 2022.
- Grad, Y.H., Lipsitch, M. "Does antimicrobial resistance actually pose a serious threat to health?" *Lancet Infect. Dis.* 12: 999–1001, 2012.
- Snippy — Snippy documentation (SNP calling for outbreak investigation).
- EnteroBase — Enteric pathogen WGS surveillance platform documentation.
- GISAID — Global Initiative on Sharing All Influenza Data platform description.
