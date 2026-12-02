---
domain_id: MMC-02-012
title: "Phylogenetic, Genomic, and Database-Driven Taxonomy"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p1-2
keywords: [phylogenetics, phylogenomics, whole-genome taxonomy, GTDB, ANI, metagenome-assembled genomes, taxonomic databases, LPSN, SILVA, NCBI, uncultured microorganisms]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/02_MICROBIAL_DIVERSITY_TAXONOMY/CH012_phylogenetic_genomic_and_database_taxonomy.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Phylogenetic, Genomic, and Database-Driven Taxonomy

## Abstract

This chapter covers the modern, genome-based approach to microbial taxonomy: the principles of phylogenetic inference; the shift from single-marker (16S rRNA) to whole-genome phylogenomics; the Genome Taxonomy Database (GTDB) and its rank-normalised taxonomy; the classification of uncultivated organisms via metagenome-assembled genomes (MAGs) and single-cell genomes; and the major taxonomic databases (LPSN, GTDB, SILVA, NCBI Taxonomy, ICTV). It shows how genomic data have transformed classification from a morphological exercise into a phylogenetic and genomic science, and how databases now serve as the infrastructure of microbial taxonomy.

## Keywords

Phylogenetics; phylogenomics; whole-genome taxonomy; GTDB; ANI; metagenome-assembled genomes; taxonomic databases; LPSN; SILVA; NCBI; uncultured microorganisms; polyphasic taxonomy.

## 1. From Morphology to Molecules

Microbial classification has undergone three revolutions: (1) morphological classification (shape, staining) in the nineteenth century; (2) physiological classification (metabolism, biochemistry) in the early twentieth century; and (3) molecular and genomic classification (sequence and genome data) from the 1970s to the present [ESTABLISHED]. Each revolution revealed the limitations of the previous approach: morphology missed deep divergences; physiology missed genetic relationships; and molecules revealed the vast uncultivated majority [ESTABLISHED]. The current paradigm is genome-based, phylogenetically informed, and database-driven [ESTABLISHED].

## 2. Phylogenetic Inference

Phylogenetic inference reconstructs evolutionary relationships from sequence data [ESTABLISHED]. The basic steps are: sequence alignment, substitution model selection, tree building (distance, maximum likelihood, or Bayesian methods), and bootstrap or posterior support assessment [ESTABLISHED]. For microbes, phylogenies are built from single genes (16S rRNA, MLSA) or from concatenated alignments of many genes (phylogenomics) [ESTABLISHED]. The resulting trees are hypotheses about evolutionary relationships, subject to revision as data and methods improve [ESTABLISHED].

## 3. The 16S rRNA Gene and Its Limitations

The 16S rRNA gene remains the most widely used marker for bacterial and archaeal phylogeny [ESTABLISHED]. Its advantages are universality, conservation, and the presence of variable regions that resolve both deep and shallow divergences [ESTABLISHED]. Its limitations are: (1) incomplete resolution of closely related species (many species share >99% 16S identity); (2) multiple copies per genome (complicating quantification); (3) horizontal gene transfer of the gene itself (rare but documented); and (4) inability to capture the full genomic diversity [ESTABLISHED]. These limitations have driven the shift to whole-genome methods [ESTABLISHED].

## 4. Multi-Locus Sequence Analysis

Multi-locus sequence analysis (MLSA) uses sequences from multiple housekeeping genes to infer phylogenetic relationships [ESTABLISHED]. MLSA is more robust than single-gene analysis because it averages out the effects of horizontal gene transfer and provides better resolution [ESTABLISHED]. Common MLSA schemes use 5–10 genes; the choice of genes affects the resulting phylogeny [ESTABLISHED]. MLSA is widely used for species delineation in bacteria [ESTABLISHED].

## 5. Whole-Genome Phylogenomics

Phylogenomics uses sequences from many genes or entire genomes to infer phylogenetic relationships [ESTABLISHED]. Methods include: (1) concatenated alignments of conserved single-copy genes; (2) gene content (presence/absence) phylogenies; (3) ANI-based clustering; and (4) supertree or supermatrix approaches [ESTABLISHED]. Phylogenomics provides higher resolution and greater robustness than single-marker methods, but it requires genome sequences, which are not available for all organisms [ESTABLISHED].

## 6. Average Nucleotide Identity

Average nucleotide identity (ANI) measures genome-wide sequence similarity by comparing all orthologous genes between two genomes [ESTABLISHED]. The 95% ANI threshold—organisms sharing >95% ANI are considered the same species—is now the standard for genome-based species definition [ESTABLISHED]. ANI is more accurate than 16S rRNA or DDH because it uses the entire genome rather than a single marker [ESTABLISHED]. ANI is computed by tools such as FastANI and is treated in the genomics division.

## 7. The Genome Taxonomy Database

The Genome Taxonomy Database (GTDB) is a standardised, genome-based taxonomy of bacteria and archaea [ESTABLISHED]. GTDB uses phylogenomic analysis of conserved single-copy genes to construct a reference tree, then clusters genomes into species (95% ANI), genera (various thresholds), and higher taxa [ESTABLISHED]. GTDB provides rank-normalised taxonomy (e.g., all phyla end in "ota," all classes in "ia," all orders in "ales") and has become the de facto standard for bacterial and archaeal classification [ESTABLISHED]. GTDB is continuously updated as new genomes are deposited [ESTABLISHED].

## 8. Metagenome-Assembled Genomes

Metagenome-assembled genomes (MAGs) are genomes reconstructed from environmental DNA sequences without cultivation [ESTABLISHED]. MAGs are assembled from metagenomic reads, binned into draft genomes, and quality-assessed for completeness and contamination [ESTABLISHED]. MAGs have revealed vast numbers of previously unknown lineages and are now a major source of new taxa [ESTABLISHED]. The GTDB incorporates MAGs, expanding the known tree of life [ESTABLISHED]. MAGs are treated in the metagenomics division.

## 9. Single-Cell Genomes

Single-cell genomics sequences the genome of individual cells sorted from environmental samples [EMERGING]. This technique bypasses cultivation and reveals the metabolic potential of uncultured organisms [EMERGING]. Single-cell genomes are lower quality than MAGs (due to amplification bias) but can resolve strain-level diversity [EMERGING]. They are treated in the uncultured microbiology division.

## 10. The Uncultured Majority

The "uncultured majority"—the vast fraction of microbial diversity that cannot be cultivated by standard methods—has been revealed by metagenomics and single-cell genomics [ESTABLISHED]. These methods have discovered novel phyla, candidate divisions, and metabolic capabilities that were invisible to culture-based methods [ESTABLISHED]. The uncultured majority is now being characterised at genome scale, though cultivation remains important for physiological verification [EMERGING].

## 11. Taxonomic Databases

Microbial taxonomy is supported by several databases: LPSN (List of Prokaryotic names with Standing in Nomenclature) for validly published prokaryotic names; GTDB for genome-based taxonomy; SILVA for rRNA-based classification; NCBI Taxonomy for general taxonomic information; ICTV for viruses; and MycoBank/Index Fungorum for fungi [ESTABLISHED]. These databases provide standardised nomenclature, identifiers, and phylogenetic information [ESTABLISHED]. They are treated in the reference encyclopedias.

## 12. The Polyphasic Approach Revisited

Modern microbial taxonomy uses a polyphasic approach: combining phenotypic, genotypic, and phylogenetic data to classify organisms [ESTABLISHED]. In practice, this means: (1) phenotype for identification and functional characterisation; (2) 16S rRNA or MLSA for initial phylogenetic placement; (3) whole-genome sequencing for species delineation and phylogenomic analysis; and (4) database submission for nomenclatural registration [ESTABLISHED]. The polyphasic approach recognises that no single criterion is sufficient [ESTABLISHED].

## 13. The Tree of Life

The tree of life—the phylogenetic tree of all cellular life—has been reconstructed primarily from rRNA and genome sequences [ESTABLISHED]. The three-domain system (Bacteria, Archaea, Eukarya) is the current framework, but the tree is more complex than a simple hierarchy: horizontal gene transfer, endosymbiosis, and incomplete lineage sorting create networks rather than trees [CONTESTED]. The tree of life is treated in Chapter 13–15.

## 14. Higher Taxa and Rank Normalisation

GTDB and other databases use rank-normalised taxonomy: all phyla end in "ota," all classes in "ia," all orders in "ales," all families in "aceae," and all genera in "us" or "ia" [ESTABLISHED]. This normalisation makes ranks comparable across domains and facilitates phylogenetic interpretation [ESTABLISHED]. Higher taxa are increasingly treated as arbitrary subdivisions of the phylogenetic tree rather than natural categories [CONTESTED].

## 15. The Role of Culture Collections

Culture collections—ATCC, DSMZ, NCTC, JCM, CIP—preserve type strains and reference material, enabling verification of taxonomic assignments [ESTABLISHED]. These collections are essential for reproducibility and for resolving nomenclatural disputes [ESTABLISHED]. They are treated in the reference collections division.

## 16. Taxonomic Revision and Synonymy

Taxonomy is provisional: as new data emerge, classifications are revised, names are changed, and synonyms are identified [ESTABLISHED]. The process of revision involves comparing new isolates to type strains, analysing molecular data, and publishing formal proposals for name changes [ESTABLISHED]. Synonymy—recognising that two names refer to the same organism—is common in microbes because of historical confusion [ESTABLISHED].

## 17. The Future of Taxonomy

The future of microbial taxonomy lies in genome-based classification of all lineages, including uncultivated ones [EMERGING]. As sequencing costs fall and MAGs accumulate, the tree of life will be increasingly resolved; as nomenclatural rules adapt, names will become more stable and informative [EMERGING]. The challenge is to integrate the vast uncultivated majority into a coherent nomenclatural framework [EMERGING].

## 18. Substitution Models and Tree Building

Phylogenetic inference requires models of sequence evolution: substitution models (e.g., GTR, HKY) describe how nucleotides change over time; tree-building methods (distance, maximum likelihood, Bayesian) use these models to find the tree that best explains the data [ESTABLISHED]. Model selection affects the resulting tree; poor models can lead to incorrect phylogenies [ESTABLISHED]. These methods are treated in the bioinformatics division.

## 19. Bootstrap and Support

Phylogenetic trees are uncertain: different data and methods can give different trees [ESTABLISHED]. Bootstrap analysis resamples the data to estimate support for each branch; Bayesian methods provide posterior probabilities [ESTABLISHED]. Low support indicates uncertainty; high support indicates robustness [ESTABLISHED]. These measures are essential for interpreting phylogenetic results [ESTABLISHED].

## 20. Horizontal Gene Transfer and Phylogenetic Incongruence

Horizontal gene transfer (HGT) creates phylogenetic incongruence: different genes can have different evolutionary histories [ESTABLISHED]. For example, a bacterium may have a 16S rRNA gene that places it in one phylum but a metabolic gene that places it in another [ESTABLISHED]. Phylogenomics mitigates this by using many genes, but HGT can still create conflicts [ESTABLISHED]. The tree of life is therefore better represented as a network than a simple hierarchy [CONTESTED].

## 21. The Root of the Tree of Life

The root of the tree of life—the last universal common ancestor (LUCA)—is inferred from phylogenetic analysis of deeply conserved genes [ESTABLISHED]. The root's position is debated: some analyses place it between Bacteria and Archaea+Eukarya; others suggest a more complex root [CONTESTED]. LUCA is treated in Chapter 13.

## 22. Eukaryotic Microbial Phylogeny

Eukaryotic microbes—protists and microalgae—have complex phylogenies because of endosymbiosis (mitochondria, chloroplasts) and horizontal gene transfer [ESTABLISHED]. Major groups include Amoebozoa, Alveolata, Stramenopiles, Rhizaria, Excavata, and Archaeplastida [ESTABLISHED]. These groups are treated in the protozoology and microalgal biology divisions.

## 23. Viral Phylogeny

Viral phylogeny is fundamentally different from cellular phylogeny because viruses lack ribosomes and evolve rapidly [ESTABLISHED]. Viral classification uses morphology, genome type, and sequence similarity; the ICTV maintains the official taxonomy [ESTABLISHED]. Viral phylogenies are often incongruent with host phylogenies because of host switching and recombination [ESTABLISHED].

## 24. Fungal Phylogeny

Fungal phylogeny has been revolutionised by molecular data: the traditional classification based on morphology (ascomycetes, basidiomycetes, zygomycetes) has been replaced by phylogenetic classification that recognises major clades (e.g., Agaricomycotina, Pucciniomycotina, Ustilaginomycotina) [ESTABLISHED]. Fungal taxonomy is treated in the mycology division.

## 25. The Role of Fossils in Phylogeny

Fossils provide minimum ages for evolutionary events and help calibrate molecular clocks [ESTABLISHED]. Microbial fossils—stromatolites, microfossils, biomarkers—are rare and often controversial, but they provide crucial constraints on the timing of microbial evolution [ESTABLISHED]. These fossils are treated in Chapter 15.

## 26. Taxonomic Databases in Detail

The major taxonomic databases serve different functions. LPSN (List of Prokaryotic names with Standing in Nomenclature) catalogues validly published prokaryotic names and their nomenclatural status; GTDB provides a standardised, genome-based taxonomy with rank-normalised names; SILVA provides rRNA-based classification aligned to NCBI; NCBI Taxonomy provides general taxonomic information and numerical identifiers (TaxIDs) [ESTABLISHED]. For viruses, ICTV maintains the official taxonomy; for fungi, MycoBank and Index Fungorum provide nomenclatural databases [ESTABLISHED]. These databases are treated in the reference encyclopedias.

## 27. The Role of Identifiers

Stable identifiers are essential for unambiguous reference: NCBI TaxID is a numerical identifier for each taxon; GTDB species clusters have identifiers; SILVA accessions identify rRNA sequences; and culture collection numbers identify strains [ESTABLISHED]. These identifiers are used in sequence databases, publications, and clinical reports [ESTABLISHED].

## 28. The Challenge of Naming Uncultured Taxa

The vast majority of microbial diversity is uncultivated, making it impossible to describe species using traditional methods that require living type strains [ESTABLISHED]. The "Candidatus" designation allows naming of uncultivated taxa based on sequence data, but it is provisional and not formally regulated [ESTABLISHED]. Proposals for sequence-based nomenclature (e.g., the "SeqCode") aim to provide stable names for uncultivated taxa [EMERGING].

## 29. Phylogenetic Networks

The tree of life is increasingly recognised as a network rather than a simple hierarchy because of horizontal gene transfer, endosymbiosis, and incomplete lineage sorting [CONTESTED]. Phylogenetic networks represent reticulate evolution; they are more accurate than trees for many microbial groups but are harder to interpret [CONTESTED]. The network perspective is treated in Chapter 14.

## 30. The Integration of Taxonomy and Genomics

Modern taxonomy is inseparable from genomics: species are defined by genome similarity (ANI), phylogenies are built from genome sequences, and databases are populated by genome sequences [ESTABLISHED]. This integration has transformed taxonomy from a descriptive science into a genomic one [ESTABLISHED]. The challenge is to keep pace with the exponential growth of sequence data [EMERGING].

## 31. The Future of the Tree of Life

The future of the tree of life lies in resolving the vast uncultivated majority: as MAGs and single-cell genomes accumulate, the tree will be increasingly complete [EMERGING]. However, the tree may never be fully resolved because of the fluidity of microbial genomes and the difficulty of defining higher taxa [CONTESTED]. The tree of life is treated in Chapter 13–15.

## 32. The Role of Phenotype in Genomic Taxonomy

Despite the shift to genomes, phenotype remains essential: it links genotype to function and ecology, and it is essential for clinical identification [ESTABLISHED]. Genomic taxonomy predicts phenotype from genotype (e.g., predicting antibiotic resistance from resistance genes), but experimental verification remains necessary [ESTABLISHED]. The polyphasic approach integrates phenotypic and genomic data [ESTABLISHED].

## 33. The Challenge of Higher Taxa

Higher taxa—phylum, class, order, family—are increasingly recognised as arbitrary subdivisions of the phylogenetic tree rather than natural categories [CONTESTED]. GTDB's rank normalisation provides consistency, but the ranks themselves remain provisional [CONTESTED]. The challenge is to balance stability (for communication) with accuracy (for phylogeny) [CONTESTED].

## 34. The Integration of Taxonomy and Ecology

Taxonomy and ecology are increasingly integrated: ecological traits (niche, habitat, function) are used to inform classification, and taxonomic information is used to interpret ecological patterns [ESTABLISHED]. The ecological species concept and the phylogenetic species concept are complementary rather than competing [ESTABLISHED]. This integration is treated in the ecology division.

## 35. The Future of Nomenclature

The future of microbial nomenclature may shift from Latin binomials to sequence-based identifiers as the number of uncultivated lineages exceeds the capacity of traditional nomenclature [EMERGING]. Whether names will remain stable or become purely computational is an open question [EMERGING]. These developments are treated in the governance division.

## 36. Taxonomic Identifiers and Interoperability

Standardised identifiers enable interoperability across databases and publications: NCBI TaxID identifies taxa; GTDB species cluster identifiers identify genome-based species; SILVA accessions identify rRNA sequences; and culture collection numbers identify strains [ESTABLISHED]. These identifiers are used in sequence submissions, publications, and clinical reports [ESTABLISHED]. They are treated in the governance division.

## 37. Open Questions and Further Directions

The integration of taxonomy and genomics has created new challenges: how to classify the vast uncultivated majority, how to maintain nomenclatural stability as phylogenies are revised, and how to integrate phenotype and genotype into a coherent framework [EMERGING]. The GTDB model—rank-normalised, genome-based taxonomy—represents a major step forward, but it is still evolving as new data accumulate [EMERGING]. Whether taxonomy will converge on a single standard or remain a federation of databases is an open question [EMERGING].

## 38. Worked Example: Classifying a Novel Isolate from Genome Sequence to Species Assignment

This worked example follows a newly sequenced bacterial isolate through the modern taxonomy pipeline, showing how phylogenomic placement, average nucleotide identity, and database curation combine to produce a defensible classification.

### 38.1 Starting material

A research group isolates a Gram-negative, oxidase-positive rod from a hot spring sediment. The genome is sequenced (Illumina paired-end, ~150× coverage) and assembled into 45 contigs totaling 3.8 Mb with 96% completeness and 1.5% contamination by CheckM estimates [ESTABLISHED typical quality metrics]. 16S rRNA gene sequencing places it within the family *Thermotogaceae* but cannot resolve genus [ESTABLISHED].

### 38.2 Step 1: Phylogenomic placement

The isolate's genome is annotated (Prokka/Bakta) and screened for the 120 bacterial single-copy marker genes used by GTDB-Tk [ESTABLISHED]. A maximum-likelihood tree is built from the concatenated alignment and placed into the GTDB reference tree using the classify workflow [ESTABLISHED]. Result: the isolate falls within genus *Thermotoga*, sister to *T. maritima* and *T. neapolitana*, with bootstrap support >95% [ESTABLISHED illustrative]. This establishes its higher-level classification independent of any species-level criterion.

### 38.3 Step 2: Species delineation by ANI

Average nucleotide identity (ANI) is computed between the query genome and all *Thermotoga* type-strain genomes using FastANI or the GTDB-Tk `ani` screen [ESTABLISHED]:

| Comparator | ANI (%) | Interpretation |
|---|---|---|
| *T. maritima* DSM 3109 (type strain) | 78.4 | Below 95% species threshold — not same species |
| *T. neapolitana* NBRC 107843 | 76.1 | Not same species |
| *T. lettingae* TMO | 74.8 | Not same species |
| Next closest MAG cluster | 81.2 | Closest known relative is an uncultured lineage |

The ~95% ANI boundary corresponds to ~70% DNA–DNA hybridization, the historical species criterion [ESTABLISHED]. At 78–81% ANI, the isolate is clearly a distinct species — but the closest relative being an uncultured MAG raises the question of whether it represents a novel species or a novel genus-level lineage.

### 38.4 Step 3: Rank normalization via RED

GTDB assigns rank using the Relative Evolutionary Divergence (RED) index, which measures phylogenetic branch length rather than arbitrary cutoffs [ESTABLISHED]. The pipeline computes RED for each node; if the isolate's clade falls within the RED range defined for genus *Thermotoga* but outside any existing species cluster, the result is a novel species within an existing genus — reported as "*Thermotoga* sp. strain HT-1" pending formal description [ESTABLISHED].

### 38.5 Step 4: Phenotypic and ecological corroboration

Polyphasic taxonomy requires that genomic classification be consistent with phenotype [ESTABLISHED]:

- **Physiology**: the isolate grows optimally at 80 °C on complex peptides but cannot use carbohydrates — consistent with the peptide-fermenting *Thermotoga* phenotype; produces acetate, CO₂, and H₂ as fermentation products [ESTABLISHED].
- **Chemotaxonomy**: ether-linked membrane lipids and a diabolic acid profile typical of *Thermotoga* [ESTABLISHED].
- **Ecology**: hot-spring sediment origin matches the genus's geothermal distribution [ESTABLISHED].
- **Unique traits**: the genome encodes a CRISPR-Cas system absent from *T. maritima* and a distinct set of ABC transporters — candidate phenotypic differentiators for the formal species description [ESTABLISHED].

### 38.6 Publication pathway

A defensible species description requires: (i) deposition of the genome in a public archive (NCBI/ENA) with BioSample metadata; (ii) deposition of the live culture in two recognized culture collections; (iii) a formal description validating the name under the International Code of Nomenclature of Prokaryotes (ICNP); and (iv) ideally a type-strain genome to anchor future ANI comparisons [ESTABLISHED]. For uncultured lineages, the "Candidatus" pathway or GTDB placeholder nomenclature (e.g., "*Thermotoga* bacterium HT-1") is used [ESTABLISHED].

### 38.7 Why the pipeline matters

This example illustrates why modern taxonomy is polyphasic and genome-centered: 16S alone could not resolve the isolate; ANI provided the species boundary; RED provided rank-consistent placement; and phenotype provided the biological validation [ESTABLISHED]. Each layer catches errors the others miss — a contaminant genome can inflate ANI, a misassembled marker gene can misplace the phylogeny, and a phenotypic outlier can reveal a mislabeled culture collection strain [ESTABLISHED]. The pipeline is also iterative: as new genomes are deposited, the isolate's closest relatives may change, requiring re-classification — taxonomy is a living hypothesis, not a fixed label [ESTABLISHED].

Key references: Parks et al. (2022) *NAR* 50:D785 (GTDB); Jain et al. (2018) *Nat. Commun.* 9:5114 (ANI species boundary); Richter & Rosselló-Móra (2009) *PNAS* 106:19126 (ANI vs DDH); Chun et al. (2018) *Int. J. Syst. Evol. Microbiol.* 68:461 (minimal standards for prokaryote description); Yarza et al. (2014) *Nat. Rev. Microbiol.* 12:729 (unified bacterial taxonomy).

### 38.8 Worked example extended: resolving taxonomic conflicts

Taxonomic pipelines occasionally produce conflicting results that require expert adjudication [ESTABLISHED]:

- **ANI vs phylogeny conflict**: two genomes may share >95% ANI (same species by ANI) but fall in different phylogenetic clades — indicating recent HGT or misassembly [ESTABLISHED]. Resolution: inspect the alignment for contamination or misassembly; if the genomes are truly chimeric, they should be re-sequenced [ESTABLISHED].
- **GTDB vs NCBI conflict**: GTDB-Tk may assign a genome to a different genus than NCBI Taxonomy based on different phylogenetic markers [ESTABLISHED]. Resolution: GTDB is generally preferred for prokaryotes because it uses a standardized, genome-based approach; NCBI may lag behind [ESTABLISHED].
- **Phenotype vs genotype conflict**: a genome may cluster with one genus phylogenetically but have phenotypic traits of another — indicating convergent evolution or misidentification [ESTABLISHED]. Resolution: polyphasic taxonomy requires integrating all evidence; if conflict persists, the isolate may represent a novel lineage [ESTABLISHED].
- **MAG quality issues**: a metagenome-assembled genome may be incomplete or contaminated, leading to unreliable classification [ESTABLISHED]. Resolution: CheckM completeness/contamination estimates; only genomes >90% complete and <5% contaminated should be used for species-level classification [ESTABLISHED].

### 38.9 Worked example extended: taxonomy of uncultured lineages

Most microbial diversity is uncultured; taxonomy must accommodate lineages known only from sequence data [ESTABLISHED]:

- **Candidatus names**: formally described but uncultured taxa receive "Candidatus" status (e.g., *Candidatus Carsonella ruddii*) — valid for nomenclature but not for type-strain deposition [ESTABLISHED].
- **GTDB placeholder names**: uncultured lineages are assigned alphanumeric placeholders (e.g., "UBA1234" or "GCA_123456") until formally described [ESTABLISHED].
- **MAG-based species**: species defined by metagenome-assembled genomes are increasingly accepted; GTDB includes thousands of MAG-derived species [ESTABLISHED].
- **Single-cell genomes**: genomes from sorted single cells provide another route to uncultured diversity [ESTABLISHED].

The challenge is that uncultured taxa cannot be validated by phenotype — the gold standard of polyphasic taxonomy — so their classification relies entirely on genomic evidence [ESTABLISHED]. This is a fundamental limitation that may require new nomenclatural rules as sequence-based taxonomy becomes dominant [ESTABLISHED].

### 38.10 Worked example extended: the future of microbial nomenclature

The current nomenclatural system (ICNP for prokaryotes, ICNafp for fungi) was designed for cultured organisms with type strains [ESTABLISHED]. As sequence-based taxonomy expands to uncultured lineages, several reforms are proposed [EMERGING]:

- **Genome-based type material**: allowing genome sequences (rather than live cultures) to serve as nomenclatural types [EMERGING].
- **Rank-free classification**: abandoning Linnaean ranks in favor of phylogenetically defined clades [EMERGING].
- **Digital nomenclature**: registering names and definitions in databases rather than publications [EMERGING].
- **Integration with databases**: making taxonomy inherently linked to genomic databases (GTDB, NCBI) rather than separate publications [ESTABLISHED trend].

These reforms aim to make microbial taxonomy scalable to the uncultured majority while preserving the stability and universality that nomenclature provides [EMERGING].

## 39. Conclusion / Synthesis

Microbial taxonomy has shifted from morphology to molecules and genomes. Phylogenetic inference, whole-genome phylogenomics, and database-driven classification now provide the framework for organising microbial diversity. The GTDB, MAGs, and single-cell genomics have revealed the uncultivated majority; databases have standardised nomenclature; and the polyphasic approach integrates multiple criteria. These developments underpin the classification of all microbial life.

## Cross-References

- Chapter 10 (Principles of Biological Classification and Microbial Nomenclature; MMC-02-010)
- Chapter 11 (Species Concepts, Identification, and Phenotypic/Genotypic Classification; MMC-02-011)
- Chapter 13 (Origins of Life and the Last Universal Common Ancestor; MMC-02-013)

## References / Further Reading

- Parks, D. H., et al. (2022). GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy. *Nucleic Acids Research*, 50(D1), D785–D794.
- Jain, C., et al. (2018). High throughput ANI analysis of 90K prokaryotic genomes reveals clear species boundaries. *Nature Communications*, 9, 5114.
- Parks, D. H., et al. (2017). Recovery of nearly 8,000 metagenome-assembled genomes substantially expands the tree of life. *Nature Microbiology*, 2, 1533–1542.
- Quast, C., et al. (2013). The SILVA ribosomal RNA gene database project. *Nucleic Acids Research*, 41(D1), D590–D596.
- Federhen, S. (2012). The NCBI taxonomy database. *Nucleic Acids Research*, 40(D1), D136–D143.
- Madigan, M. T., Bender, K. S., Buckley, D. H., et al. (2021). *Brock Biology of Microorganisms* (16th ed.). Pearson.
