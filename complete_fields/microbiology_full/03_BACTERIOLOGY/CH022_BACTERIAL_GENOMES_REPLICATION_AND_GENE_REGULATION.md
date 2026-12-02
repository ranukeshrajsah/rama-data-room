---
domain_id: MMC-03-022
title: Bacterial Genomes, Replication, and Gene Regulation — Chromosome Organization, Operons, and Regulatory Networks
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p3-4
keywords: [bacterial genome, chromosome, oriC, DnaA, replication, operon, lac operon, trp operon, sigma factor, two-component system, transcription, translation, ribosome binding site, regulon, gene regulation]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/03_BACTERIOLOGY/CH022_BACTERIAL_GENOMES_REPLICATION_AND_GENE_REGULATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Bacterial Genomes, Replication, and Gene Regulation — Chromosome Organization, Operons, and Regulatory Networks

## Abstract

This chapter covers the organization and expression of bacterial genomes: genome size and architecture (single circular chromosomes, multiple chromosomes, linear chromosomes, plasmids); the replication machinery centered on DnaA and oriC; the polycistronic operon as the fundamental unit of gene regulation, exemplified by the lac and trp operons; sigma factors and two-component systems as the primary regulatory mechanisms; the coupled transcription–translation that distinguishes bacteria from eukaryotes; and the global regulatory networks — stringent response, catabolite repression, quorum sensing — that coordinate gene expression with physiology and environment. [ESTABLISHED]

## Keywords

Bacterial genome; chromosome; oriC; DnaA; replication fork; operon; lac operon; trp operon; sigma factor; sigma S; two-component system; transcription; translation; ribosome binding site; regulon; stringent response; catabolite repression; quorum sensing.

## 1. Genome Organization and Architecture

Bacterial genomes are typically a single circular chromosome ranging from ~0.1 Mb (mycoplasmas) to ~10 Mb (some actinomycetes, cyanobacteria), encoding 400–10,000 genes [ESTABLISHED]. Genome size correlates with ecological strategy: free-living bacteria have larger genomes encoding diverse metabolic pathways, while parasites and symbionts have reduced genomes [ESTABLISHED]. Examples: *Mycoplasma genitalium* (~580 kb, ~470 genes), *Haemophilus influenzae* (~1.8 Mb), *Escherichia coli* (~4.6 Mb, ~4,300 genes), *Streptomyces coelicolor* (~8.7 Mb), *Nostoc punctiforme* (~9 Mb) [ESTABLISHED].

**Multiple chromosomes:** some bacteria possess more than one chromosome, usually with one larger "primary" and one or more smaller "secondary" chromosomes; *Vibrio cholerae* has two circular chromosomes (~2.9 Mb and ~1.1 Mb) with distinct gene content and replication timing [ESTABLISHED]. *Burkholderia cepacia* has three chromosomes; *Rhodobacter sphaeroides* has two [ESTABLISHED]. Secondary chromosomes may carry niche-specific genes and replicate under different control [ESTABLISHED].

**Linear chromosomes:** several bacteria have linear chromosomes with telomeres: *Borrelia burgdorferi* (linear chromosome + linear plasmids), *Streptomyces* species, *Agrobacterium tumefaciens* (linear chromosome), and *Brachyspira hyodysenteriae* [ESTABLISHED]. Linear chromosomes require specialized replication and telomere maintenance mechanisms [ESTABLISHED].

**Plasmids:** extrachromosomal, self-replicating DNA molecules that carry accessory genes (antibiotic resistance, virulence, degradation pathways, symbiosis factors) [ESTABLISHED]. Plasmids range from small cryptic plasmids to large megaplasmids (>1 Mb) such as the *Sinorhizobium meliloti* pSymA/pSymB symbiosis plasmids and the *Bacillus anthracis* pXO1/pXO2 virulence plasmids [ESTABLISHED]. Plasmid copy number is controlled by replication initiation and partitioning systems (ParA/ParB) [ESTABLISHED].

**Genomic islands and pathogenicity islands:** horizontally acquired gene clusters integrated into the chromosome, often carrying virulence determinants, metabolic pathways, or resistance genes; they are flanked by direct repeats, insertion sequences, or tRNA genes and may have different G+C content from the core genome [ESTABLISHED]. Examples: the *Salmonella* pathogenicity island SPI-1/SPI-2, the *Helicobacter pylori* cag pathogenicity island, and the *Vibrio cholerae* VPI and VSP islands [ESTABLISHED].

**Operons and gene order:** bacterial genes are organized into operons — polycistronic transcriptional units under a single promoter — and the genome is densely packed with minimal intergenic regions [ESTABLISHED]. Gene order often reflects functional grouping (pathway genes clustered) but also reflects evolutionary history and horizontal transfer [ESTABLISHED].

## 2. Chromosome Replication

Bacterial chromosome replication is a highly coordinated process that must complete before cell division [ESTABLISHED]:

**Initiation:** replication begins at the **origin of replication (oriC)**, a ~245 bp AT-rich region containing DnaA boxes [ESTABLISHED]. The initiator protein **DnaA** binds oriC and, when sufficient DnaA-ATP accumulates, unwinds the DNA and recruits the replicative helicase DnaB [ESTABLISHED]. DnaA activity is regulated by the ratio of DnaA-ATP to DnaA-ADP (regulated by the datA locus and regulatory proteins), by sequestration of oriC after initiation ( sequestration ), and by the cell cycle [ESTABLISHED].

**Elongation:** two replication forks proceed bidirectionally from oriC, unwinding DNA and synthesizing leading and lagging strands [ESTABLISHED]. The replisome includes DnaB helicase, DnaG primase (synthesizing RNA primers), DNA polymerase III (the main replicative polymerase), and accessory proteins (β-clamp, clamp loader, single-strand binding protein) [ESTABLISHED]. Okazaki fragments on the lagging strand are processed by DNA polymerase I and DNA ligase [ESTABLISHED].

**Termination:** replication forks meet at the **terminus (ter)** region, where Tus protein (in *E. coli*) blocks fork progression and organizes termination; the resulting catenated daughter chromosomes are decatenated by topoisomerase IV and site-specific recombinases (XerCD at dif) [ESTABLISHED].

**Coordination with division:** replication initiation is coupled to cell size and growth rate; in fast-growing cells, multifork replication produces multiple replication forks simultaneously, and division occurs when a critical mass and chromosome number are achieved [ESTABLISHED]. The DnaA titration model proposes that the ratio of oriC copies to DnaA determines initiation timing [EMERGING].

**Fidelity:** the replicative polymerase has high fidelity (~10⁻¹⁰ errors per base per replication) due to proofreading (3'→5' exonuclease) and mismatch repair (MutS/MutL/MutH) [ESTABLISHED]; see CH024 for mutation and repair.

## 3. Gene Expression: Transcription and Translation

Bacterial gene expression involves two coupled processes: transcription by RNA polymerase and translation by ribosomes [ESTABLISHED].

**Transcription:** bacterial RNA polymerase is a multisubunit enzyme (α₂ββ'ω core + σ factor) that recognizes promoters via the σ factor [ESTABLISHED]. The core enzyme synthesizes RNA in the 5'→3' direction using NTPs; the σ factor confers promoter specificity [ESTABLISHED]. The primary σ factor (σ⁷⁰ in *E. coli*) recognizes -35 (TTGACA) and -10 (TATAAT) boxes; alternative σ factors recognize different promoter classes and are induced by stress (σS for stationary phase, σE for envelope stress, σH for heat shock, σN for nitrogen regulation) [ESTABLISHED]. Transcription terminates by rho-dependent or rho-independent (intrinsic) mechanisms; rho-independent termination involves a GC-rich hairpin followed by U-tract [ESTABLISHED].

**Translation:** mRNA is translated by 70S ribosomes; translation initiation requires a Shine-Dalgarno sequence (AGGAGG) upstream of the start codon that base-pairs with 16S rRNA [ESTABLISHED]. Elongation involves EF-Tu (bringing aminoacyl-tRNA), EF-G (translocation); termination uses release factors RF1/RF2/RF3 [ESTABLISHED]. Translation and transcription are coupled in bacteria — ribosomes begin translating mRNA while it is still being transcribed — a feature absent in eukaryotes [ESTABLISHED].

**Regulation at the post-transcriptional level:** small regulatory RNAs (sRNAs) bind mRNA to modulate stability or translation; CRISPR RNAs guide immunity; riboswitches sense metabolites and regulate gene expression; and protein degradation by proteases (Lon, Clp) controls protein levels [ESTABLISHED].

## 4. The Operon: Polygenic Regulation

The operon is the defining organizational feature of bacterial gene regulation: a cluster of genes transcribed as a single mRNA under the control of a single promoter and operator [ESTABLISHED]. Operons allow coordinated expression of functionally related genes and are the primary mechanism of metabolic regulation [ESTABLISHED].

**The lac operon (catabolite repression):** the *lac* operon of *E. coli* encodes genes for lactose utilization (lacZ, lacY, lacA) and is regulated by the LacI repressor and the CAP-cAMP activator [ESTABLISHED]. When lactose is absent, LacI binds the operator and blocks transcription; when lactose is present, allolactose (an isomer of lactose) binds LacI, releasing it [ESTABLISHED]. When glucose is absent, cAMP-CAP binds upstream and activates transcription; when glucose is present, cAMP is low and CAP does not bind, so even if lactose is present, transcription is low — this is **catabolite repression** (preferential use of glucose) [ESTABLISHED]. The lac operon was the first operon characterized (Jacob & Monod, 1961) and remains the paradigm for gene regulation [HISTORICAL].

**The trp operon (attenuation and repression):** the *trp* operon encodes tryptophan biosynthesis genes and is regulated by the TrpR repressor and by **attenuation** — a mechanism in which the leader peptide (containing Trp codons) senses tryptophan levels through transcriptional pausing, causing premature termination when tryptophan is abundant [ESTABLISHED]. Attenuation allows fine-tuned regulation proportional to amino-acid availability and is found in operons for other amino acids (his, leu, phe) [ESTABLISHED].

**Other regulatory paradigms:** two-component systems (sensor kinase + response regulator) transduce environmental signals (osmolarity, nutrients, quorum) into transcriptional responses; alternative sigma factors provide global stress responses; and global regulators such as CRP-cAMP, FNR (anaerobic regulator), and LexA (SOS response) coordinate large regulons [ESTABLISHED].

## 5. Two-Component Systems and Global Regulation

**Two-component systems (TCS):** the dominant signaling mechanism in bacteria, consisting of a membrane-bound histidine kinase sensor and a cytoplasmic response regulator [ESTABLISHED]. The sensor autophosphorylates on a histidine residue upon detecting a stimulus and transfers the phosphate to the response regulator, which typically binds DNA to activate or repress transcription [ESTABLISHED]. *E. coli* has ~30 TCSs regulating osmolarity (EnvZ/OmpR), nitrogen (NtrB/NtrC), phosphate (PhoR/PhoB), and other functions [ESTABLISHED]. TCSs are conserved in archaea and are targets for novel antibiotics [EMERGING].

**Sigma factors:** alternative σ factors redirect RNA polymerase to specific promoter classes; σS (RpoS) is the master regulator of the general stress response and stationary phase, controlling ~10% of the *E. coli* genome [ESTABLISHED]. σE responds to envelope stress, σH to heat shock, σN to nitrogen limitation, and σF/σG/σK to sporulation [ESTABLISHED]. σ factor competition for core RNA polymerase provides a mechanism for global transcriptional prioritization [ESTABLISHED].

**Global regulators:** CRP-cAMP mediates catabolite repression; FNR senses oxygen and regulates anaerobic metabolism; LexA controls the SOS DNA-damage response; DksA and ppGpp mediate the stringent response to amino-acid starvation; and H-NS silences horizontally acquired genes [ESTABLISHED]. These regulators form networks that coordinate metabolism, stress response, and virulence [ESTABLISHED].

## 6. Quorum Sensing and Intercellular Communication

Bacteria communicate through **quorum sensing (QS)** — the production and detection of autoinducer molecules that accumulate with cell density [ESTABLISHED]. QS regulates bioluminescence (*Vibrio fischeri* lux system), virulence (*Pseudomonas aeruginosa* Las/Rhl/Pqs systems, *Vibrio cholerae* HapR), biofilm formation, and sporulation [ESTABLISHED].

**Mechanisms:** Gram-negative bacteria use **acyl-homoserine lactones (AHLs)** synthesized by LuxI-type synthases and detected by LuxR-type receptors; Gram-positive bacteria use **oligopeptides** detected by two-component systems (Agr system in *Staphylococcus aureus*); and both groups can use **autoinducer-2 (AI-2)**, a universal signal produced by LuxS [ESTABLISHED]. Some bacteria produce and degrade QS signals (quorum quenching) as a competitive strategy [ESTABLISHED].

QS is a form of bacterial multicellularity: it allows populations to coordinate gene expression, delay costly processes until population density is sufficient, and synchronize behaviors such as bioluminescence, virulence, and biofilm maturation [ESTABLISHED]. QS is also a target for anti-virulence therapeutics that block signaling rather than killing bacteria [EMERGING].

## 7. Genome Plasticity and Evolution

Bacterial genomes are not static; they evolve rapidly through mutation, recombination, and horizontal gene transfer [ESTABLISHED]. Mutation rates are typically ~10⁻⁹–10⁻¹⁰ per base per generation, but population sizes are enormous, so mutation supplies abundant variation for selection [ESTABLISHED]. Recombination (homologous and site-specific) and horizontal gene transfer (covered in CH023) accelerate adaptation by importing novel genes [ESTABLISHED].

**Regulatory evolution:** changes in promoter sequences, sigma factor specificity, and global regulators can rapidly alter gene expression patterns, allowing bacteria to adapt to new environments or hosts [ESTABLISHED]. Operon structure itself is evolutionarily labile — operons can be gained, lost, or rearranged by horizontal transfer [ESTABLISHED].

**Pangenomes:** the collective gene content of a species or genus includes a **core genome** (shared by all strains) and an **accessory genome** (present in some strains), with the total pangenome often far exceeding any single genome [ESTABLISHED]. Pangenome size correlates with ecological flexibility; *E. coli* has an open pangenome (new genes continue to be discovered), while *Bacillus anthracis* has a closed pangenome [ESTABLISHED]. Pangenome analysis is a major tool in comparative genomics and epidemiology [ESTABLISHED].

## 8. Post-Transcriptional Regulation and the sRNA World

Gene regulation in bacteria does not end at transcription; a rich layer of post-transcriptional control shapes the final protein output [ESTABLISHED].

**Small regulatory RNAs (sRNAs):** bacteria encode hundreds of small RNAs (typically 50–300 nt) that bind mRNA or protein targets to modulate stability, translation, or protein activity [ESTABLISHED]. sRNAs act through base-pairing (often with the help of the Hfq chaperone) to block or expose ribosome binding sites, or by directly binding proteins to alter their activity [ESTABLISHED]. Well-characterized examples include the iron-starvation regulator RyhB (which represses iron-storage and iron-utilization genes by base-pairing with their mRNAs), the quorum-sensing regulator Qrr sRNAs in *Vibrio*, and the stress-induced sRNAs of *E. coli* [ESTABLISHED]. sRNA regulons allow rapid, reversible responses to environmental change [ESTABLISHED].

**Riboswitches:** structured RNA elements in the 5′ untranslated region that bind metabolites directly and regulate transcription or translation without protein factors [ESTABLISHED]. Examples include the TPP riboswitch (thiamine pyrophosphate), the purine riboswitch, and the lysine riboswitch; they provide a direct link between metabolite concentration and gene expression [ESTABLISHED]. Riboswitches are targets for novel antibiotics that mimic metabolites [EMERGING].

**mRNA stability and degradation:** mRNA half-lives in bacteria range from ~1 min to >10 min; degradation is mediated by ribonucleases (RNase E, RNase III, PNPase) and is coupled to translation [ESTABLISHED]. The 5′ triphosphate status of mRNA affects stability and translation initiation; ppGpp and other alarmones modulate RNase activity during stress [ESTABLISHED].

**Protein-level regulation:** protein abundance is further controlled by proteolysis (Lon, ClpXP, ClpAP proteases), by regulated protein degradation tags, and by sequestration into complexes or membrane compartments [ESTABLISHED]. Sigma factors themselves are regulated by anti-sigma factors and anti-anti-sigma factors, creating additional layers of control [ESTABLISHED].

**Ribosome profiling:** ribosome profiling (Ribo-seq) maps ribosome occupancy on mRNAs genome-wide, revealing that translation occurs on many previously unannotated ORFs, that leaderless mRNAs are translated, and that translational control is widespread [EMERGING]. These data are reshaping annotation and our understanding of gene expression [EMERGING].

Together, transcriptional, post-transcriptional, and translational controls form an integrated regulatory network that allows bacteria to respond to environmental cues with speed and precision proportional to the need [ESTABLISHED].

## 9. Transcription Termination and mRNA Processing

Transcription in bacteria terminates by two mechanisms and mRNAs undergo limited processing compared to eukaryotes [ESTABLISHED].

**Rho-independent termination:** intrinsic termination involves a GC-rich stem-loop followed by a U-rich tract; the hairpin forms in the RNA and causes the transcription complex to pause, and the weak U–A base pairs in the tract allow dissociation of the RNA–DNA hybrid, releasing the transcript [ESTABLISHED]. This is the most common termination mechanism in bacteria [ESTABLISHED].

**Rho-dependent termination:** the Rho helicase binds RNA at rut sites, chases the transcription complex, and when it catches up, it unwinds the RNA–DNA hybrid and terminates transcription; Rho is important for terminating transcription of some operons and for quality control [ESTABLISHED].

**mRNA processing:** bacterial mRNAs undergo limited processing: 5′ triphosphates may be removed by RNA pyrophosphohydrolase (RppH) to create a 5′ monophosphate that affects translation and stability; RNases (RNase E, RNase III, PNPase) degrade mRNA; and some mRNAs are processed to generate regulatory sRNAs [ESTABLISHED].

**Coupled transcription–translation:** in bacteria, ribosomes begin translating nascent mRNA while it is still being transcribed; this coupling means that transcriptional regulation and translational regulation are temporally linked, and that transcriptional polarity (the effect of premature transcription termination on downstream gene expression) is common [ESTABLISHED].

**Polycistronic mRNAs:** operon mRNAs are polycistronic, with multiple ORFs translated from a single transcript; translation of downstream ORFs depends on ribosome reinitiation and intergenic spacing [ESTABLISHED].

## 10. Integration of Regulatory Signals: Global Networks

Bacterial gene regulation is not a collection of independent circuits but an integrated network that responds to multiple signals simultaneously [ESTABLISHED].

**Signal integration:** bacteria receive information about nutrient availability (cAMP, ppGpp), oxygen (FNR, ArcA/B), osmolarity (EnvZ/OmpR), temperature (RpoH, Csp), and cell density (quorum sensing) through dedicated sensors; these signals converge on global regulators that coordinate large-scale transcriptional responses [ESTABLISHED].

**Hierarchical regulation:** global regulators (CRP, FNR, σS) control regulons of dozens to hundreds of genes; within these regulons, local regulators fine-tune specific operons; this hierarchy allows both global responses (e.g., stationary-phase survival) and specific adaptations (e.g., lactose utilization) [ESTABLISHED].

**Cross-talk and feedback:** regulatory networks contain feedback loops, feedforward loops, and cross-talk between pathways; these motifs allow robust responses, noise filtering, and adaptation to fluctuating environments [ESTABLISHED].

**Regulatory evolution:** changes in promoter sequences, sigma factor specificity, and global regulators can rapidly alter gene expression patterns; horizontal transfer of regulatory elements can rewire networks and create novel phenotypes [ESTABLISHED].

**Systems biology:** bacterial regulatory networks are modeled as dynamical systems; genome-scale models (e.g., *E. coli* iJO1366) integrate metabolism, regulation, and physiology to predict behavior [ESTABLISHED]. These models are used in metabolic engineering and drug discovery [ESTABLISHED].

## 11. Conclusion and Synthesis

Bacterial genomes are compact, gene-dense, and organized into operons and regulons that coordinate expression with physiology and environment [ESTABLISHED]. Replication is initiated at oriC by DnaA and completed by a highly coordinated replisome; gene expression is regulated by sigma factors, two-component systems, global regulators, and quorum sensing [ESTABLISHED]. The operon — exemplified by lac and trp — is the fundamental unit of bacterial regulation, allowing polycistronic transcription and coordinated control [ESTABLISHED]. Genome plasticity through mutation, recombination, and horizontal transfer drives rapid adaptation, and pangenome analysis reveals the genetic basis of ecological diversity [ESTABLISHED]. These mechanisms set the stage for the next chapter's focus on horizontal gene transfer and mobile genetic elements, and the final chapter's focus on mutation, repair, and adaptive evolution. [ESTABLISHED]

## Cross-References

- Chapter 16–18 (Bacterial Diversity; MMC-03-016–018)
- Chapter 19 (Bacterial Cell Envelope; MMC-03-019)
- Chapter 20 (Bacterial Motility, Adhesion, Endospores; MMC-03-020)
- Chapter 21 (Bacterial Internal Organization and Growth; MMC-03-021)
- Chapter 23 (Horizontal Gene Transfer and Mobile Genetic Elements; MMC-03-023)
- Chapter 24 (Bacterial Mutation, Repair, and Adaptive Evolution; MMC-03-024)
- Division 11 (Microbial Genetics/Genomics) — molecular genetics and genomics
- Division 10 (Microbial Metabolism) — metabolic pathways and regulation

## References / Further Reading

- Jacob F, Monod J (1961). Genetic regulatory mechanisms in the synthesis of proteins. *J. Mol. Biol.* 3:318–356.
- Ptashne M (2004). *A Genetic Switch: Phage Lambda Revisited* (3rd ed.). Cold Spring Harbor Laboratory Press.
- Alon U (2019). *An Introduction to Systems Biology: Design Principles of Biological Circuits* (2nd ed.). CRC Press. (Chapter on operons and regulation.)
- Madigan MT, Bender KS, Buckley DH, Sattley WM, Stahl DA (2020). *Brock Biology of Microorganisms* (15th ed.). Pearson. (Chapters on genetics and regulation.)
- Prescott LM, Harley JP, Klein DA (2019). *Microbiology* (10th ed.). McGraw-Hill. (Chapters on operons and regulation.)
- Gottesman S (2019). Bacterial small RNAs: versatile regulators of gene expression and bacterial stress response. *Curr. Opin. Microbiol.* 51:70–80.
- Hengge R, et al. (2000). Bacterial two-component signal transduction: complexes in action. *Science* 288:1874–1878.
- Bassler BL (2002). Small talk: cell-to-cell communication in bacteria. *Cell* 109:421–424.
- Parks DH, Chuvochina M, Waite DW, et al. (2022). GTDB: an ongoing census of bacterial and archaeal diversity. *Nucleic Acids Res.* 50:D785–D794.
- Tettelin H, et al. (2005). Genome analysis of multiple pathogenic isolates of Streptococcus agalactiae: implications for the microbial "pan-genome." *Proc. Natl. Acad. Sci. USA* 102:13950–13955.
