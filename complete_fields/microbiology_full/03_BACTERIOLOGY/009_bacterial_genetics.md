---
domain_id: MB-II-9
title: Bacterial Genetics
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-9
keywords: [bacterial genetics, plasmids, operons, gene regulation, transformation, transduction, conjugation, recombination, mobile genetic elements, horizontal gene transfer, antibiotic resistance]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/03_BACTERIOLOGY/009_bacterial_genetics.md
document_type: document
last_reviewed: 2026-11-25
---

# Bacterial Genetics

## Abstract

Bacterial genetics is the study of how prokaryotic organisms organize, transmit, mutate, and regulate their hereditary material. Because bacteria are unicellular organisms with extremely short generation times and no nuclear membrane, their genetics operates under fundamentally different rules from the Mendelian genetics of eukaryotes: there are typically haploid cells, a single main chromosome, dense polycistronic transcriptional units (operons), and a remarkable capacity for horizontal gene transfer through transformation, transduction, and conjugation. This chapter covers the architecture of bacterial chromosomes, plasmids, and mobile genetic elements; the molecular machinery of transcription, translation, replication, and repair; the mechanisms of mutation and recombination; the three classic modes of horizontal gene transfer; and the genetic basis of antibiotic resistance — the most clinically urgent manifestation of bacterial gene flow. Where relevant, sister topics including `005_general_bacteriology.md`, `006_bacterial_cell_structure_and_architecture.md`, `007_bacterial_physiology.md`, `009_bacterial_genetics.md` itself, `010_bacterial_molecular_biology.md`, `020_viral_genetics_and_evolution.md`, and `021_bacteriophages.md` are cross-referenced.

## Keywords

Bacterial chromosome, plasmid, operon, lac operon, mobile genetic element, transposon, integron, horizontal gene transfer, transformation, transduction, conjugation, antibiotic resistance, genome evolution.

## 1. Introduction and Historical Foundations

Bacterial genetics emerged as a discipline by two distinct paths that converged only in the late twentieth century. On the molecular side, the elucidation of the genetic code and the discovery of messenger RNA in the 1960s by Marshall Nirenberg, Har Gobind Khorana, and others was achieved largely through bacterial systems — *Escherichia coli* and its T-phage became the founding model organisms. On the genetic side, the discovery that bacteria could acquire genes without reproduction — classical "bacterial sex" — was demonstrated by Joshua Lederberg and Edward Tatum in 1946 in their landmark *Neurospora-free* experiments with *E. coli* K-12 auxotrophs, and independently explored by Edward Adelberg and Luigi Luca Cavalli-Sforza through phage-mediated transfer (transduction). [HISTORICAL]

The modern synthesis of bacterial genetics was enabled by three technical revolutions: the demonstration of natural competence and transformation in *Streptococcus pneumoniae* by Fred Griffith (1928) and its molecular resolution by Avery, MacLeod, and McCarty (1944); the molecular characterization of conjugation by François Jacob and Sydney Brenner (1961) and others through the now-classic interrupted-mating experiments; and the advent of recombinant DNA technology in the 1970s, which transformed bacteria into programmable factories for biotechnological and biomedical purposes. The field continues to expand through metagenomic surveys that reveal the mobile genetic pool of the biosphere as a major engine of microbial evolution.

## 2. Bacterial Chromosomes and Genome Organization

The bacterial chromosome (or nucleoid) is a single, typically circular, double-stranded DNA molecule. *E. coli* K-12 maintains a circular chromosome of approximately 4.6 megabases; mycoplasmas such as *Mycoplasma genitalium* have reduced genomes near 580 kilobases, while large environmental isolates can exceed 10 megabases. Although the chromosome is a single molecule, it is physically organized into an ordered nucleoid structure involving DNA supercoiling, nucleoid-associated proteins (NAPs) such as HU, H-NS (histone-like nucleoid-structuring protein), Fis, and IHF, and a nucleoid-associated RNA fraction. NAPs compact DNA and help regulate transcription, particularly silencing horizontally acquired DNA through the H-NS bridge in enterobacteria. [ESTABLISHED]

Bacterial chromosomes exhibit a striking feature known as **replichore organization**: most genomes are organized with the origin of replication (*oriC*) and the replication-terminus region (*ter*) arranged so that the two replication forks proceed bidirectionally across two roughly equal replichores, with highly expressed genes often biased toward orientation matching direction of replication — a phenomenon interpreted as reducing head-on collisions between transcription and replication machinery. [ESTABLISHED]

The chromosome contains one (occasionally several) **origin of replication (*oriC*)** recognized by the DnaA protein, which initiates helicase loading by DnaC and the hexameric DnaB helicase. Bidirectional replication proceeds through the theta (θ) intermediate and terminates near *ter* sites, resolved by the Tus–Ter system in *E. coli*. [ESTABLISHED]

Beyond the chromosome, most bacteria harbor extrachromosomal DNA in the form of **plasmids**, bacteriophages (whether integrated or free), and insertion sequences. Together these elements constitute the **mobilome** and account for a substantial fraction of phenotypic and evolutionary variation among strains of the same species.

## 3. Plasmid Genetics

A **plasmid** is an autonomously replicating, extrachromosomal DNA element, usually circular, ranging from a few kilobases to several hundred kilobases. Plasmids are classified by incompatibility groups (Inc groups): two plasmids that cannot stably coexist in the same cell belong to the same incompatibility group because they share replication or partitioning control elements. Major *E. coli* Inc groups include IncF, IncI, IncN, and IncP; IncP plasmids such as RP4/R68 are broad-host-range and historically important as conjugative vectors. [ESTABLISHED]

Plasmids carry genes for traits that may be advantageous in some environments but dispensable in others: antibiotic resistance (R plasmids), virulence determinants (V plasmids, e.g., the Ti plasmid of *Agrobacterium tumefaciens* and the pX plasmids of *Yersinia pestis*), degradative enzymes, bacteriocin production, and symbiosis (e.g., the nodulation genes on *Rhizobium* plasmids). [ESTABLISHED]

Plasmid replication is classified into types: **theta (θ) replication** involving a DnaA-dependent origin, **strand-displacement replication** initiated by an RNA or DNA primer, and **rolling-circle replication** characteristic of many conjugative plasmids and bacteriophages. Plasmid copy number is controlled by iteron-regulated initiation (e.g., ColE1-type plasmids with RNA I/RNA II antisense control) or by partitioning systems that actively distribute copies to daughter cells (par loci encoding ParA/ParB ATPases). [ESTABLISHED]

## 4. Gene Organization and the Operon Concept

Bacterial genes are organized into polycistronic transcriptional units called **operons** — clusters of functionally related genes transcribed as a single mRNA from a common promoter. The operon model, proposed by François Jacob and Jacques Monod in 1961, was first demonstrated for the *lac* operon of *E. coli*, which encodes the enzymes for lactose utilization: *lacZ* (β-galactosidase), *lacY* (permease), and *lacA* (transacetylase). [HISTORICAL]

The operon comprises a promoter (RNA polymerase binding site), an operator (a DNA sequence binding the repressor protein), and the structural genes. Regulation can be **negative** (repressor binding blocks transcription, as in the *lac* operon) or **positive** (activator required, as in the *ara* operon). The *lac* operon is regulated by the LacI repressor (binding the operator when lactose is absent) and by catabolite repression: cyclic AMP–CAP complexes activate transcription when glucose is scarce, ensuring the cell prefers glucose over lactose — the classic demonstration of **diauxic growth**. [ESTABLISHED]

Operons extend far beyond metabolism. The tryptophan (*trp*) operon of *E. coli* is a classic example of **attenuation**, in which a leader peptide-coding region allows premature transcription termination when tryptophan is abundant. Riboswitches — structured RNA elements that bind metabolites directly — provide a second layer of post-transcriptional or translational control, discovered in the late 1990s and now recognized across bacteria. [ESTABLISHED]

## 5. Gene Regulation: Transcription and Translation

Bacterial transcription is carried out by a multisubunit RNA polymerase (core enzyme α2ββ′ω plus a σ-factor specifying promoter specificity). The principal σ-factor, σ70, recognizes housekeeping promoters; alternative σ-factors (σ32 for heat-shock response, σS for stationary-phase stress, σ54 for nitrogen and flagellar regulation, and sporulation-specific σ-factors in *Bacillus*) redirect the polymerase to specialized gene sets. [ESTABLISHED]

Transcription is organized into initiation, elongation, and termination phases; termination occurs at intrinsic (rho-independent) terminators forming stem-loop structures or at rho-dependent sites. Transcriptional regulation also involves DNA topology — supercoiling controlled by gyrase and topoisomerases modulates promoter accessibility — and nucleoid-associated proteins.

Bacterial translation uses 70S ribosomes (30S + 50S subunits) with a simplified initiation pathway relative to eukaryotes: Shine-Dalgarno ribosome-binding sequences position mRNA on the small subunit. Codon usage bias is strong, and many genes use overlapping reading frames or programmed frameshifting. [ESTABLISHED]

Regulation operates at multiple levels: transcription initiation (promoters, repressors, activators), elongation (attenuation, premature termination), mRNA stability and processing, translation initiation (riboswitches, small RNAs), and protein stability and secretion. **Small regulatory RNAs (sRNAs)** — e.g., the OxyS RNA induced by oxidative stress — bind mRNA targets via the Hfq chaperone to repress or activate translation; these are discussed in detail in `010_bacterial_molecular_biology.md`. [ESTABLISHED]

## 6. DNA Replication, Repair, and Mutation

Chromosomal replication initiates at *oriC* through the concerted action of DnaA (initiator), DnaB (helicase), DnaC (helicase loader), single-strand binding protein (SSB), and the primosome (DnaG primase plus τ-clamp-loader machinery). The replisome includes DNA polymerase III holoenzyme, which synthesizes DNA bidirectionally at speeds up to ~1 kb/s in fast-growing *E. coli*. [ESTABLISHED]

Because bacteria lack a dedicated S-phase, replication is coupled to cell growth: under rich conditions a chromosome may initiate a new round of replication before the previous one terminates, resulting in **multifork chromosomes** and a cell cycle that effectively partitions chromosome copies rather than segregating them in discrete phases.

Bacteria possess multiple DNA repair systems: mismatch repair (MutS/MutL homologs), base-excision repair (DNA glycosylases), nucleotide-excision repair (UvrABC system, important for UV damage), recombinational repair (RecA/RuvABC), and error-prone translesion synthesis polymerases (DinB, UmuC/D) that trade fidelity for survival under stress — a major source of adaptive mutation under antibiotic pressure. [ESTABLISHED]

**Mutation** in bacteria arises spontaneously through replication errors, chemical modification, and DNA damage. Point mutations (transitions, transversions) and frameshift mutations produce allelic variation; because bacterial populations are huge and generations are short, spontaneous mutation rates of ~10⁻¹⁰ per base per replication accumulate rapidly. Mutations can be advantageous, neutral, or deleterious, and they provide the raw material on which selection acts. [ESTABLISHED]

## 7. Genetic Recombination and Horizontal Gene Transfer

Bacterial cells are haploid and generally lack a meiotic program, yet they constantly exchange genetic material. **Horizontal (lateral) gene transfer (HGT)** — the acquisition of genes from organisms other than direct ancestors — is the dominant force shaping bacterial genomes and distinguishing them from vertically inherited lineages. Three mechanisms dominate: transformation, transduction, and conjugation. [ESTABLISHED]

**Transformation** is the uptake of naked, extracellular DNA. It occurs naturally in many Gram-positive (e.g., *Streptococcus pneumoniae*, *Bacillus subtilis*) and Gram-negative (e.g., *Neisseria gonorrhoeae*, *Haemophilus influenzae*) species. Competence is regulated by environmental cues (nutrient limitation, cell density) and involves DNA-binding proteins (Com proteins) that transport double-stranded DNA across the envelope; inside the cell, single-stranded DNA is incorporated by RecA-mediated homologous recombination. Artificial competence can be induced chemically (CaCl₂ treatment) or electrically (electroporation), enabling routine laboratory transformation. [ESTABLISHED]

**Transduction** is the transfer of bacterial genes by bacteriophages. In **generalized transduction**, phage packaging machinery occasionally packages random host DNA fragments into virions, transferring them to a new host upon infection (demonstrated by Zinder and Lederberg in 1952 with phage P22 in *Salmonella*). In **specialized transduction**, temperate phages such as λ excise incorrectly, carrying adjacent host genes (e.g., the *gal* or *bio* operons in *E. coli*). Transduction can also be **lateral transduction**, in which large chromosomal segments adjacent to prophage attachment sites are packaged, enabling transfer of contiguous gene clusters including pathogenicity islands. [ESTABLISHED]

**Conjugation** is the direct, cell-to-cell transfer of DNA mediated by conjugative plasmids or integrative conjugative elements (ICEs). It requires cell-to-cell contact via a conjugation pilus (type IV secretion system) and proceeds through rolling-circle replication of the plasmid: a single-stranded DNA strand is transferred to the recipient, complementary strands are synthesized in both donor and recipient, and the plasmid is established in the recipient. The classic interrupted-mating experiments of Jacob and Wollman (1955–56) mapped the *E. coli* chromosome and demonstrated that transfer of the Hfr (high-frequency recombination) chromosome occurs as a time-dependent linear gradient. Conjugation can also mobilize chromosomal DNA — in Hfr strains, or when plasmids integrate into the chromosome — enabling transfer of large chromosomal segments. Broad-host-range plasmids can transfer between Gram-negative bacteria of different genera, and interdomain conjugation between bacteria and archaea has been documented. [ESTABLISHED]

**Homologous recombination** requires sequence similarity and is mediated by RecA, which catalyzes strand invasion and exchange; it repairs DNA damage and integrates incoming DNA. **Site-specific recombination** (e.g., λ Int/Xis, Cre-loxP) recombines at defined sequences and underlies prophage integration and ICE excision. ** illegitimate (nonhomologous) recombination** can join unrelated sequences and generates novel gene fusions. [ESTABLISHED]

## 8. Mobile Genetic Elements

Mobile genetic elements (MGEs) are DNA segments capable of changing position within or between genomes. Major classes include:

- **Insertion sequences (IS elements)**: the simplest transposable elements, encoding only a transposase and terminal inverted repeats; they mediate insertional mutagenesis and provide ends for composite transposons.
- **Transposons**: composite transposons (two IS elements flanking cargo genes, e.g., Tn10 with tetracycline resistance) and replicative transposons (Tn3 family, resolved by resolvase). Transposition can be conservative (cut-and-paste) or replicative (copy-and-paste).
- **Integrons**: genetic elements that capture and express gene cassettes via an integrase (IntI) and a promoter (Pc); class 1 integrons are notorious vehicles for antibiotic resistance gene arrays, particularly in Gram-negative pathogens. [ESTABLISHED]
- **Genomic/pathogenicity islands (GIs/PIs)**: large (10–200 kb) horizontally acquired regions flanked by direct repeats, tRNA genes, or insertion sequences, often carrying virulence factors, secretion systems, or resistance determinants. The Salmonella pathogenicity islands SPI-1 and SPI-2, the *E. coli* locus of enterocyte effacement (LEE), and the *Agrobacterium* Ti plasmid are paradigmatic. [ESTABLISHED]
- **Bacteriophages**: temperate phages as integrated prophages contribute cargo genes including toxins (e.g., *Stx* Shiga toxins in *E. coli* O157:H7, carried by lambdoid phages) and superantigens. See `021_bacteriophages.md`.
- **CRISPR-Cas systems**: adaptive immune systems that store fragments of invader DNA as spacers and use them to target and cleave matching nucleic acids; they also shape the evolution of MGEs by restricting their transfer. [ESTABLISHED]

Together these elements form a dynamic genetic exchange network that is the principal engine of bacterial adaptation, and their abundance in environmental metagenomes — where they are far more numerous than in cultivated isolates — is reshaping our understanding of microbial evolution. [EMERGING]

## 9. Genome Evolution and Pangenomes

Bacterial genomes evolve rapidly through mutation, HGT, and gene loss. Comparative genomics reveals that species-level gene content varies enormously: the *E. coli* species pangenome comprises a core genome shared by all strains plus an accessory genome of strain-specific genes, much of it MGE-derived. Open pangenomes (e.g., *E. coli*, *Streptococcus pneumoniae*) grow indefinitely as new strains are sequenced, while closed pangenomes (e.g., *Bacillus anthracis*) are nearly exhausted. [ESTABLISHED]

Gene loss is a major evolutionary mode: obligate intracellular symbionts and pathogens such as *Mycoplasma*, *Chlamydia*, and *Rickettsia* have shed hundreds of genes, retaining only those essential for their restricted niches. This reductive evolution is the mirror image of the expansive HGT-driven genome inflation seen in free-living bacteria.

Phylogenomics — the inference of evolutionary relationships from whole-genome sequences — has largely replaced single-gene trees (16S rRNA) for species delimitation, though the two approaches can disagree, especially for rapidly radiating groups. Average nucleotide identity (ANI) of ≥95–96% is now a standard operational proxy for species boundaries in prokaryotes, formalized in recent taxonomic proposals. [EMERGING]

## 10. Antibiotic Resistance Genetics

Antibiotic resistance is the most consequential applied topic in bacterial genetics. Resistance mechanisms fall into four broad classes: (1) **drug inactivation or modification** (e.g., β-lactamases hydrolyzing penicillins and cephalosporins, including extended-spectrum β-lactamases (ESBLs) and carbapenemases such as KPC and NDM-1); (2) **target modification** (e.g., altered penicillin-binding proteins in MRSA, ribosomal methylation conferring macrolide resistance); (3) **reduced permeability** (porin loss in Gram-negatives, reduced outer-membrane uptake); and (4) **active efflux** (e.g., AcrAB-TolC in *E. coli*, AdeABC in *Acinetobacter baumannii*, and the AdeFGH pumps). [ESTABLISHED]

Resistance genes are frequently carried on MGEs: R plasmids, transposons (e.g., Tn3-family β-lactamase transposons), integrons, and genomic islands. The spread of **carbapenem resistance** via plasmid-borne metallo-β-lactamases (NDM-1, VIM, IMP) and serine carbapenemases (KPC) has created pan-resistant Gram-negative pathogens — a crisis recognized by the WHO as a top global health threat. [ESTABLISHED]

Chromosomal mutations also generate resistance — e.g., *gyrA* mutations conferring fluoroquinolone resistance, or *rpoB* mutations for rifampicin resistance — but plasmid-mediated HGT accelerates dissemination far more rapidly than mutation alone. The interplay between antibiotic selection pressure and MGE mobility drives resistance epidemics, and resistance genes now circulate in environmental reservoirs (soil, water, wastewater) far beyond clinical settings. [ESTABLISHED]

## 11. Experimental Methods in Bacterial Genetics

Classical bacterial genetics relied on selectable markers (auxotrophy, antibiotic resistance), conjugation mapping, transduction mapping, and complementation tests. The modern toolkit includes: (i) **transposon mutagenesis** for saturated mutant libraries (e.g., Tn-seq, which sequences transposon insertion sites en masse to quantify gene essentiality and fitness); (ii) **allelic exchange** via suicide vectors and counter-selection (e.g., sacB, rpsL) for targeted gene deletion; (iii) **reporter fusions** (lacZ, gfp, luciferase) for gene expression analysis; (iv) **chromosomal engineering** and CRISPR-Cas9/CRISPRi/CRISPRa systems adapted for bacteria; and (v) **next-generation sequencing** enabling complete genome assemblies, transcriptomics (RNA-seq), and metagenomic binning. [ESTABLISHED]

Model organisms include *E. coli* K-12 and B strains (the workhorses of molecular biology), *Bacillus subtilis* (the Gram-positive model, notable for natural competence and sporulation), *Pseudomonas aeruginosa* (opportunistic pathogen with complex regulation), *Caulobacter crescentus* (cell-cycle model), *Mycobacterium tuberculosis* (slow-growing pathogen genetics), and *Synechococcus*/*Anabaena* (photosynthetic bacteria). [ESTABLISHED]

## 12. Contemporary Frontiers and Open Questions

Several frontiers are actively reshaping bacterial genetics. First, **pangenome-scale functional genomics** is moving beyond cataloging gene content toward quantifying how accessory genes shape phenotypes; large-scale mutant libraries and Tn-seq screens are being applied across dozens of species simultaneously, revealing that many "nonessential" genes are conditionally essential under specific stresses. [EMERGING]

Second, **the mobilome is being mapped at ecosystem scale**. Metagenomic assembly and binning have revealed enormous reservoirs of novel plasmids, integrons, and CRISPR arrays in soil, ocean, and wastewater communities. Whether these reservoirs serve primarily as gene donors for pathogens or as a buffer maintaining microbial diversity is debated; some evidence suggests that environmental resistomes act as a standing pool from which clinical resistance emerges after HGT into pathogens. [EMERGING]

Third, **synthetic biology is turning bacterial genetics into an engineering discipline**. Standardized genetic parts, genome-reduced chassis (e.g., *E. coli* MDS42 with deletions of mobile elements and prophages), and CRISPR-based multiplex editing enable the construction of minimal cells and programmed bacterial therapeutics. The JCVI-syn3.0 minimal cell project demonstrated that a synthetic genome of ~473 genes could support autonomous life, though ~150 genes remained of unknown function — a reminder that bacterial genetics still contains substantial unknown biology. [ESTABLISHED]

Fourth, **population genomics and phylodynamics** are tracking real-time evolution of pathogens. Whole-genome sequencing of outbreak isolates has transformed epidemiology, enabling near-real-time reconstruction of transmission chains (as in the 2014–2016 West African Ebola outbreak and SARS-CoV-2 surveillance), and revealing the stepwise acquisition of virulence and resistance determinants. [ESTABLISHED]

Finally, **the boundary between bacterial and eukaryotic genetics is being blurred** by discoveries of eukaryote-like signaling in bacteria (serine/threonine kinases, ubiquitin-like systems, actin homologs) and by evidence that some bacteria employ histone-like nucleoid proteins and chromatin remodeling to regulate gene expression — suggesting convergent or ancestral solutions to common regulatory problems. [EMERGING]

## 13. Conclusion and Perspectives

Bacterial genetics reveals a mode of heredity fundamentally different from eukaryotic genetics: haploid genomes, polycistronic operons, and continuous lateral exchange of genes through transformation, transduction, and conjugation. The discovery that bacteria could acquire genes horizontally transformed microbiology from a descriptive science into a predictive, engineering discipline. The mobilome — plasmids, transposons, integrons, pathogenicity islands, and phages — is now recognized as the principal substrate of bacterial adaptation, and metagenomic surveys indicate that the true diversity of this mobile gene pool vastly exceeds what cultivation has revealed. Antibiotic resistance remains the field's most urgent challenge, but the same genetic machinery that spreads resistance also spreads degradative pathways, biosynthetic gene clusters for antibiotics and secondary metabolites, and symbiotic functions — suggesting that bacterial genetics will continue to yield both problems and solutions for biotechnology, medicine, and ecology. [EMERGING]
