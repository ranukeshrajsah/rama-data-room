---
domain_id: EV-VIII-034
title: Comparative Genomics — Genome Size, Duplication, Synteny, and Cross-Taxa Comparison
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-mola
keywords: [comparative_genomics, C_value_paradox, whole_genome_duplication, orthologs_paralogs, synteny, genome_reduction, paleopolyploidy, endosymbionts]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/09_MOLECULAR_AND_GENOMIC_EVOLUTION/34_comparative_genomics.md
document_type: document
last_reviewed: 2026-11-25
---

# Comparative Genomics — Genome Size, Duplication, Synteny, and Cross-Taxa Comparison

## Abstract

Comparative genomics is the discipline of comparing genome sequences across species to infer evolutionary history, gene function, and the mechanisms of genomic change. It asks how genomes are organized, how they duplicate and shrink, how genes retain or lose homology, and how genomic architecture correlates with phenotype and ecology. This chapter covers genome size evolution and the C-value paradox, the evidence for ancient whole-genome duplications (the 2R hypothesis and paleopolyploidy), gene-family expansion and contraction, the ortholog–paralog distinction, synteny and conserved chromosomal regions, chromosomal evolution, genome reduction in endosymbionts and parasites, the architecture of eukaryotic and prokaryotic genomes, comparative functional genomics, and the comparative method across the tree of life. The chapter emphasizes that genome comparison is not merely descriptive: it is the primary evidence for deep evolutionary events, the source of most functional annotations, and the basis of modern phylogenomics.

## Keywords

Comparative genomics; C-value paradox; whole-genome duplication; orthologs; paralogs; synteny; genome reduction; endosymbionts; comparative functional genomics

## 1. The Logic and Methods of Comparative Genomics

### 1.1 What comparative genomics is

Comparative genomics compares the complete DNA content of two or more species to infer evolutionary relationships among genes, chromosomes, and whole genomes. It differs from molecular evolution in scale: instead of analyzing a handful of genes, it uses thousands to millions of loci simultaneously. It differs from phylogenetics in focus: where phylogenetics reconstructs the branching order of species, comparative genomics asks how genomic features — gene order, copy number, regulatory elements, chromosome structure — have changed along that tree. The two are now inseparable: phylogenomics (Chapter 35) is the phylogenetic inference built on genome-scale comparative data.

### 1.2 Methods and data types

Comparative genomics rests on several computational operations. Sequence alignment identifies homologous regions; orthology inference (e.g., OrthoFinder, InParanoid, OMA) groups genes into families across species; synteny analysis detects conserved gene order on chromosomes; and whole-genome alignment (e.g., Progressive Cactus, minimap2-based pipelines) aligns entire genomes including noncoding regions. Functional annotation — mapping genes to Gene Ontology terms, pathways, and phenotypes — allows comparison of gene content beyond sequence. Structural comparison of chromosomes (via Hi-C, optical mapping, and cytogenetics) connects sequence-level synteny to physical architecture.

### 1.3 Why comparison is powerful

The comparative method exploits the fact that evolutionary history is written in the genome. Shared derived changes (synapomorphies) reveal ancestry; conserved regions reveal functional constraint; lineage-specific changes reveal adaptation. Comparative genomics has resolved deep phylogenetic questions (e.g., the position of turtles within reptiles, the relationships among major mammalian clades), identified the genetic basis of convergent traits (e.g., echolocation, flight, marine adaptation), and enabled functional annotation of genomes by transferring knowledge from model organisms to non-model species. It is also the foundation of modern biotechnology: comparative analysis identifies conserved drug targets, virulence factors, and crop-improvement loci.

## 2. Genome Size Evolution and the C-Value Paradox

### 2.1 The C-value paradox

The C-value is the amount of DNA in a haploid genome, typically measured in picograms or base pairs. Genome size varies enormously: bacteria typically have 0.5–10 Mb; yeast ~12 Mb; fruit fly ~180 Mb; humans ~3.2 Gb; some plants and amphibians exceed 100 Gb. The C-value paradox is the observation that genome size does not correlate with organismal complexity: the human genome is smaller than that of many amphibians, and some unicellular organisms have genomes larger than many animals. The paradox is resolved by recognizing that most eukaryotic DNA is noncoding — introns, regulatory sequences, and especially repetitive elements and transposable elements — and that genome size is shaped by evolutionary forces acting on this "junk" DNA rather than by the needs of coding genes.

### 2.2 Mechanisms of genome size change

Genome size changes through several mechanisms. Insertions of transposable elements (TEs) and other repeats can expand genomes rapidly; TEs can constitute 40–80% of many eukaryotic genomes. Deletion bias — the tendency for small deletions to exceed insertions — can shrink genomes, especially in prokaryotes where selection favors compactness. Whole-genome duplication doubles size instantaneously but is followed by massive gene loss and repeat turnover. Polyploidy — whole-genome duplication within a species — is common in plants and some animals, and can be followed by diploidization (return to disomic inheritance). Intron size also varies enormously and contributes to C-value differences; some genes have introns of megabases, while others have none.

### 2.3 The evolutionary drivers of genome size

Why do genomes grow or shrink? Several hypotheses compete. The "selection for economy" hypothesis argues that small genomes are favored in fast-growing organisms because replication cost scales with genome size — this explains the streamlined genomes of bacteria and some protists. The "drift-barrier" hypothesis (Lynch 2007) argues that in small populations, slightly deleterious genome expansion (e.g., transposon insertions, intron retention) can fix by drift, leading to larger genomes in species with small effective population sizes; conversely, large populations select against genome bloat. The "adaptive complexity" hypothesis argues that larger genomes enable greater regulatory complexity and phenotypic diversity, though the evidence is mixed — some complex organisms have small genomes. Empirical data support a combination: population size and life history strongly influence genome size, with parasites and endosymbionts having tiny genomes due to selection for streamlining, and many plants and salamanders having huge genomes possibly due to drift and TE activity in populations with complex life histories.

### 2.4 Transposable elements as genome architects

Transposable elements are not merely genomic parasites; they are major drivers of genome evolution. TEs can create new genes (e.g., the RAG1/RAG2 recombinase of the adaptive immune system derived from a transposon), rewire regulatory networks (TE-derived enhancers and promoters), cause chromosomal rearrangements (through ectopic recombination), and generate genetic diversity. The host genome responds by silencing TEs through DNA methylation, piRNA pathways, and heterochromatin formation — an ongoing genomic arms race. The balance between TE activity and host suppression is a major determinant of genome size and architecture across eukaryotes.

## 3. Genome Duplication and Whole-Genome Duplication

### 3.1 The 2R hypothesis and paleopolyploidy

The 2R hypothesis proposes that the vertebrate genome arose through two rounds of whole-genome duplication (WGD) early in chordate evolution, giving rise to four copies of many ancestral genes. Ohno (1970) first proposed this based on the observation that many vertebrate gene families have four members where other animals have one. Subsequent genomic analysis provided strong support: paralogous chromosomal regions (paralogons) with conserved gene order are found throughout the vertebrate genome, and the timing of these duplications coincides with early vertebrate evolution. However, the exact number and timing of WGDs remain debated — some analyses suggest three rounds, others two, and the placement of the duplications relative to the origin of vertebrates is contested (EMERGING/CONTESTED).

### 3.2 WGD in other lineages

WGD is not unique to vertebrates. Plants are particularly prone to polyploidy, with many crop species (wheat, cotton, Brassica) having experienced recent or ancient WGD. The yeast Saccharomyces cerevisiae underwent a WGD ~100 million years ago, followed by massive gene loss and functional divergence. Teleost fish underwent an additional WGD after diverging from other vertebrates, explaining their expanded gene families and morphological diversity. Even some animals (e.g., some amphibians, certain insects) show evidence of ancient WGD. The recurrent nature of WGD suggests it is a major evolutionary mechanism for generating novelty, though most duplicated genes are lost and only a minority contribute to long-term innovation.

### 3.3 The aftermath of WGD

After WGD, genomes undergo a process of "diploidization": redundant genes are lost, chromosome number is reduced through rearrangements and fusions, and remaining duplicates diverge functionally. Retained duplicates fall into several categories: (1) dosage-sensitive genes where both copies are needed for sufficient expression; (2) genes that subfunctionalize — partition ancestral functions between copies; (3) genes that neofunctionize — one copy gains a novel function; and (4) genes retained for their role in regulatory networks or protein complexes. The fraction of retained duplicates is typically small (~10–20%) but these retained copies can drive major evolutionary innovations, as in the vertebrate Hox gene clusters and the diversification of developmental pathways.

### 3.4 Detecting ancient WGD

Ancient WGD is detected by several signatures: (1) the age distribution of gene duplicates shows a spike at the WGD time; (2) syntenic blocks (paralogons) show conserved gene order between duplicated chromosomal regions; (3) phylogenetic analysis of gene families shows topologies consistent with WGD rather than independent duplications; and (4) chromosome-level analysis reveals patterns of conserved segments. However, subsequent rearrangements, gene loss, and chromosomal fusions can obscure WGD signatures, making detection increasingly difficult with time. The most robust evidence comes from combining multiple lines of evidence — gene family phylogenies, synteny, and chromosome structure.

## 4. Gene-Family Evolution: Expansion and Contraction

### 4.1 Orthologs and paralogs

Gene-family evolution is built on the distinction between orthologs and paralogs (Fitch 1970). Orthologs are genes in different species that descended from a common ancestral gene by speciation — they typically retain the same function. Paralogs are genes within the same species (or across species) that descended from a common ancestral gene by duplication — they may diverge in function. The distinction is crucial for functional annotation: orthologs are reliable predictors of function, while paralogs may have diverged. The terms are sometimes extended: xenologs arise by horizontal gene transfer, and outparalogs/ingroup-paralogs distinguish duplications before vs after a speciation event.

### 4.2 Methods of orthology inference

Orthology inference typically combines sequence similarity (BLAST, DIAMOND) with phylogenetic analysis. Graph-based methods (e.g., OrthoFinder, InParanoid, OMA) cluster genes into orthogroups by reciprocal best hits and then reconcile gene trees with species trees to distinguish orthologs from paralogs. Phylogenetic methods (e.g., TreeFam, Ensembl Compara) build gene trees for each family and use reconciliation algorithms (e.g., NOTUNG, Forester) to infer duplication and speciation events. The accuracy of orthology inference decreases with evolutionary distance and gene family complexity; rapidly evolving families and those with extensive duplication/loss are hardest to resolve.

### 4.3 Gene-family expansion and contraction

Gene families expand and contract through duplication and loss. Expansion is favored when there is selection for increased dosage or functional diversification; contraction occurs when genes become redundant or nonessential. The rates of expansion and contraction vary enormously among families and lineages: immune genes, detoxification enzymes, and sensory receptors expand rapidly in response to ecological pressures, while housekeeping genes remain stable. Copy-number variation within species — polymorphic gene duplications and deletions — contributes to phenotypic diversity and disease susceptibility. Gene-family size is thus a dynamic genomic trait that reflects both deep evolutionary history and recent adaptation.

### 4.4 Functional consequences of gene-family dynamics

Gene-family expansion can enable new functions: the vertebrate olfactory receptor family expanded to thousands of genes, enabling sophisticated smell; the cytochrome P450 family expanded in plants to detoxify environmental compounds; the immunoglobulin family diversified to recognize diverse pathogens. Contraction can be adaptive too: loss of genes for functions no longer needed (e.g., vision genes in cavefish, digestive enzymes in carnivores) reflects specialization. Gene-family dynamics also interact with genome architecture: tandem duplications create arrays that evolve by concerted evolution, while dispersed duplications create paralogons that retain synteny.

## 5. Synteny and Conserved Regions

### 5.1 Defining synteny

Synteny refers to the conservation of gene order along chromosomes between species. Strict synteny means the same genes are in the same order; loose synteny allows for rearrangements, insertions, and deletions while preserving blocks of conserved order. Synteny is a powerful tool for comparative genomics because it reveals both orthologous relationships and the history of chromosomal rearrangements. Highly syntenic regions indicate recent divergence or strong functional constraint on gene order; regions of broken synteny indicate ancient rearrangements or rapid evolution.

### 5.2 Synteny blocks and evolutionary rearrangements

Genomes are mosaics of synteny blocks — contiguous regions of conserved gene order — separated by breakpoints where rearrangements have occurred. Chromosomal rearrangements (inversions, translocations, fusions, fissions) break and rejoin synteny blocks. The pattern of synteny blocks reveals the history of chromosomal evolution: humans and mice share large syntenic blocks despite ~80 million years of divergence, while more distant comparisons show increasingly fragmented synteny. Synteny analysis is also used to identify orthologous regions and to detect chromosomal rearrangements associated with speciation or disease.

### 5.3 Conserved noncoding elements

Synteny is not limited to genes. Conserved noncoding elements (CNEs) — regulatory sequences, enhancers, silencers, and structural elements — are often more conserved than the genes they regulate, because they are under strong purifying selection. CNEs can be identified by comparative genomics as regions that are conserved across species but do not code for proteins. Many CNEs are enhancers that regulate developmental genes; their conservation across hundreds of millions of years indicates deep functional constraint. The discovery of CNEs has transformed understanding of gene regulation and provided a new class of markers for phylogenetic inference.

### 5.4 Synteny and functional annotation

Synteny is a powerful tool for functional annotation. If a gene of unknown function in species A is syntenic with a well-characterized gene in species B, it is likely to have a similar function. Synteny can also identify regulatory elements: if a gene is conserved but its upstream regulatory region is not, the gene may be under different regulatory control in different species. Synteny analysis is routinely used in genome annotation pipelines to transfer functional information between species and to identify candidate genes for traits of interest.

## 6. Chromosomal Evolution

### 6.1 Chromosome number and structure

Chromosome number varies enormously across eukaryotes, from a single chromosome in some insects and plants to hundreds in some ferns and insects. Chromosome structure — centromere position, telomere structure, heterochromatin content — also varies and evolves. Chromosomal rearrangements (fusions, fissions, inversions, translocations) are major drivers of karyotypic diversity and can contribute to speciation by creating reproductive isolation through meiotic problems. However, many chromosomal changes are selectively neutral and accumulate by drift, especially in small populations.

### 6.2 Mechanisms of chromosomal rearrangement

Chromosomal rearrangements arise through several mechanisms: double-strand breaks repaired by non-homologous end joining or homologous recombination; transposon-mediated rearrangements; and errors in meiosis (e.g., unequal crossing over). Rearrangements can be adaptive — e.g., inversions that suppress recombination and maintain co-adapted gene complexes — or neutral. The rate of chromosomal evolution varies among lineages: some groups (e.g., mammals) show relatively stable karyotypes, while others (e.g., insects, plants) show rapid chromosomal diversification.

### 6.3 Chromosomal speciation

Chromosomal rearrangements can contribute to speciation by creating reproductive isolation. Inversions can suppress recombination, allowing divergent alleles to accumulate; translocations can cause meiotic failure in heterozygotes; and chromosome number changes can create barriers to gene flow. However, the role of chromosomal speciation is debated — many speciation events occur without major karyotypic changes, and chromosomal differences may be consequences rather than causes of divergence. The relative importance of chromosomal vs. genic speciation remains an open question (CONTESTED).

## 7. Genome Reduction: Endosymbionts, Parasites, and Streamlining

### 7.1 Endosymbiont genome reduction

Obligate intracellular symbionts and parasites undergo dramatic genome reduction. Mitochondria and plastids — once free-living bacteria — have genomes of only ~16 kb and ~150 kb respectively, having lost most genes to the host nucleus. The bacterial endosymbiont Buchnera aphidicola, which lives inside aphids, has a genome of ~640 kb with only ~600 genes, having lost most metabolic and regulatory genes because the host provides them. Genome reduction in endosymbionts is driven by genetic drift in small populations and selection for streamlining — the host provides a stable environment, so genes for environmental sensing, defense, and redundant metabolism are unnecessary.

### 7.2 Parasite genome reduction

Parasites show similar genome reduction. Mycoplasma pneumoniae has a genome of ~800 kb, one of the smallest cellular genomes. The microsporidian Encephalitozoon cuniculi has a genome of ~2.9 Mb but with extremely high gene density and few introns. Parasites lose genes for functions provided by the host (e.g., amino acid synthesis, nucleotide synthesis) and retain only essential functions. Some parasites have lost so many genes that they cannot survive outside the host — an extreme form of host dependence.

### 7.3 Streamlining in free-living organisms

Genome streamlining also occurs in free-living organisms, particularly in nutrient-poor environments. Prochlorococcus, a marine cyanobacterium, has one of the smallest free-living bacterial genomes (~1.7–2.7 Mb) and is highly efficient at photosynthesis and nutrient uptake. Streamlining involves loss of nonessential genes, reduction of intergenic regions, and selection for rapid replication. The benefits include faster growth rates and lower nutrient requirements; the costs include reduced metabolic flexibility and inability to cope with environmental change.

### 7.4 The limits of genome reduction

Genome reduction cannot continue indefinitely. Essential genes cannot be lost, and some functions cannot be provided by the host. The minimal genome — the smallest set of genes sufficient for life — is estimated at ~300–400 genes for a free-living organism under ideal conditions. Endosymbionts approach this limit because the host provides many functions. However, even highly reduced genomes retain some nonessential genes because complete loss is irreversible — a "point of no return" beyond which the organism cannot survive if the host relationship is disrupted.

## 8. Genome Architecture

### 8.1 Prokaryotic genome architecture

Prokaryotic genomes are typically compact, gene-dense, and circular (though some are linear). They lack introns (with rare exceptions), have overlapping genes, and often contain operons — clusters of genes transcribed together. Prokaryotic genomes vary in size from ~140 kb (Nasuia deltocephalinicola, an endosymbiont) to ~13 Mb (some soil bacteria). Genome architecture in prokaryotes is shaped by selection for rapid replication and efficient gene expression, but also by horizontal gene transfer, which can introduce large blocks of foreign DNA.

### 8.2 Eukaryotic genome architecture

Eukaryotic genomes are larger, more complex, and more variable in organization. They contain introns (which can comprise >90% of gene length), repetitive elements, and complex regulatory regions. Chromosomes are linear with telomeres and centromeres. Gene density varies enormously: some regions are gene-rich (e.g., the major histocompatibility complex), while others are gene-poor deserts of repeats. Eukaryotic genome architecture is shaped by a combination of selection (for efficient expression and regulation) and drift (allowing accumulation of nonessential DNA), as well as by historical events like WGD and TE bursts.

### 8.3 Resources and infrastructure

Comparative genomics depends on a large infrastructure of databases and tools. Sequence databases (GenBank, ENSEMBL, NCBI) store genomes and annotations; orthology databases (OrthoDB, EggNOG, Ensembl Compara) provide precomputed gene-family relationships; synteny browsers (Ensembl, JBrowse, UCSC Genome Browser) visualize conserved regions; and functional databases (UniProt, KEGG, Reactome) provide annotations for comparison. Standard pipelines (e.g., BUSCO for completeness assessment, OrthoFinder for ortholog inference, MCScanX for synteny) automate much of the workflow. The availability of thousands of sequenced genomes — from bacteria to mammals — has made comparative genomics a data-rich field, though assembly quality and annotation completeness remain variable, especially for non-model organisms.

### 8.4 Nuclear organization and 3D genome structure

Genome architecture extends beyond linear sequence to three-dimensional organization. Chromosomes occupy distinct territories in the nucleus; genes are organized into topologically associating domains (TADs) and chromatin loops that bring enhancers and promoters together. The 3D genome is highly conserved across species in some respects (e.g., TAD boundaries) but highly variable in others (e.g., specific enhancer-promoter contacts). Comparative analysis of 3D genome organization is an emerging field that promises to reveal how regulatory architecture evolves.

## 9. Comparative Genomics Across the Tree of Life

### 9.1 Prokaryotes

Comparative genomics of prokaryotes reveals extensive horizontal gene transfer (HGT), which complicates phylogenetic inference. Prokaryotic genomes are mosaics of vertically inherited core genes and horizontally acquired accessory genes. Comparative analysis has identified the "tree of life" despite HGT by focusing on conserved single-copy orthologs (e.g., ribosomal proteins, RNA polymerase subunits) and by using methods that account for HGT (e.g., phylogenomic networks). Prokaryotic comparative genomics has also revealed the evolution of antibiotic resistance, virulence factors, and metabolic pathways.

### 9.2 Eukaryotes

Eukaryotic comparative genomics has resolved deep phylogenetic relationships (e.g., the position of fungi relative to animals, the relationships among major plant lineages) and identified the genetic basis of major evolutionary innovations. The human genome project enabled comparison with other primates, revealing the genetic changes underlying human-specific traits. Plant comparative genomics has identified genes for domestication, stress tolerance, and photosynthesis. Comparative genomics of fungi has revealed the evolution of multicellularity, secondary metabolism, and pathogenicity.

### 9.3 Viruses and other entities

Comparative genomics extends to viruses, plasmids, and other mobile genetic elements. Viral genomes evolve rapidly and are shaped by host immune pressure; comparative analysis reveals patterns of host adaptation and spillover. Plasmids and transposons evolve by their own rules, with horizontal transfer and selfish replication. Comparative genomics of mobile elements reveals their role in shaping host genomes and their potential as vectors for gene transfer.

## 10. Comparative Functional Genomics

### 10.1 From sequence to function

Comparative functional genomics asks not just how genomes differ in sequence but how these differences translate into functional differences. It combines comparative genomics with transcriptomics, proteomics, metabolomics, and phenomics to identify the functional consequences of genomic changes. The goal is to link genotype to phenotype: which genes, regulatory elements, and genomic features are responsible for traits of interest?

### 10.2 Methods and applications

Comparative functional genomics uses several approaches. Transcriptome comparison identifies genes that are differentially expressed across species or conditions; this can reveal the genetic basis of phenotypic differences. Protein comparison (e.g., mass spectrometry) identifies differences in protein abundance and post-translational modification. Metabolomics identifies differences in metabolic profiles. Phenotyping (e.g., morphological, physiological, behavioral) provides the ultimate readout of genomic differences. Integrating these data across species enables the identification of genotype–phenotype relationships.

Applications include identifying genes underlying domestication (e.g., in crops and livestock), understanding the genetic basis of disease (e.g., comparative analysis of human and model organism genomes), developing biomarkers for conservation (e.g., identifying genes associated with endangered status), and engineering crops and livestock for improved traits.

### 10.3 Landmark comparisons and case studies

Several comparative genomic comparisons have transformed specific fields. The human–chimpanzee comparison revealed that the two species share ~98–99% of their coding sequence but differ substantially in regulatory regions, structural variants, and gene expression — supporting the view that regulatory evolution drives phenotypic divergence (King & Wilson 1975; Carroll 2008). The comparison of domesticated and wild crops (e.g., maize vs. teosinte, rice vs. wild rice) identified the genetic basis of domestication traits and enabled targeted crop improvement. The comparison of pathogen genomes (e.g., Mycobacterium tuberculosis complex, influenza viruses) revealed the evolutionary dynamics of virulence and drug resistance. The comparison of primate genomes identified genes under positive selection in the human lineage, including those involved in brain development, metabolism, and immunity.

### 10.4 Challenges and frontiers

Comparative functional genomics faces several challenges. Functional annotation remains incomplete, especially for non-model organisms; many genes have unknown function. Phenotypic data are often hard to standardize across species; measuring the "same" trait in different organisms is difficult. The relationship between genotype and phenotype is complex and context-dependent; the same mutation can have different effects in different genetic backgrounds or environments. Despite these challenges, comparative functional genomics is a rapidly growing field that promises to bridge the gap between genome sequence and biological function.

## 11. Synthesis

Comparative genomics has transformed our understanding of genome evolution. It has revealed that genome size is shaped by a complex interplay of selection, drift, and historical accident; that whole-genome duplication is a major source of evolutionary novelty; that gene families expand and contract in response to ecological pressures; that synteny and conserved elements reveal deep functional constraints; that chromosomal evolution contributes to speciation and adaptation; that genome reduction is a common response to parasitism and endosymbiosis; and that comparative functional genomics can link genomic differences to phenotypic traits. The field continues to evolve, with new technologies (long-read sequencing, single-cell genomics, spatial genomics) enabling ever more detailed comparisons. The ultimate goal is a comprehensive understanding of how genomes are built, maintained, and diversified across the tree of life.

## References Cited (selected)

Carroll, S. B. 2008. Evo-Devo and an Expanding Evolutionary Synthesis: A Genetic Theory of Morphological Evolution. Cell 134: 25–36.
Fitch, W. M. 1970. Distinguishing homologous from analogous proteins. Systematic Zoology 19: 99–113.
King, M. C., & Wilson, A. C. 1975. Evolution at two levels in humans and chimpanzees. Science 188: 107–116.
International Human Genome Sequencing Consortium. 2001. Initial sequencing and analysis of the human genome. Nature 409: 860–921.
Lynch, M. 2007. The Origins of Genome Architecture. Sinauer.
Ohno, S. 1970. Evolution by Gene Duplication. Springer.
Venter, J. C., et al. 2001. The sequence of the human genome. Science 291: 1304–1351.
