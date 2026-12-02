---
domain_id: EV-XVI-072
title: "Domestication Genomics and Archaeology: Reconstructing Evolutionary History"
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-dom
keywords: [domestication genomics, selection scans, ancient DNA, demographic reconstruction, domestication genes, feralization, ongoing evolution]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/17_ARTIFICIAL_SELECTION_AND_DOMESTICATION/domestication_genomics_and_archaeology.md
document_type: document
last_reviewed: 2026-11-25
---

# Domestication Genomics and Archaeology: Reconstructing Evolutionary History





## Abstract

The genomic revolution has transformed the study of domestication from an inference-based discipline into a data-rich, mechanistic science. Where once archaeologists and breeders could only speculate about how and when species were domesticated, population genomics now provides direct evidence of selection, demography, and gene flow across thousands of years. This chapter examines how genomics has rewritten our understanding of domestication: the use of selection scans (XP-CLR, hapFLK, and related methods) to identify domestication loci; the contribution of ancient DNA (aDNA) in reconstructing domestication trajectories and demographic histories; the reconstruction of bottlenecks and population size changes during domestication; the identification of candidate domestication genes — *tb1* in maize, myostatin (*MSTN*) in cattle, and *EDNRB* in coat color — and their pleiotropic effects; the ongoing debate over the "core domestication syndrome" and its genetic basis; the phenomenon of feralization as reverse evolution; and the continuing evolution of domesticates under modern breeding and environmental change. Together, genomics and archaeology have produced a synthesis in which the domestication process is no longer a black box but a series of measurable, datable, and mechanistically explicable evolutionary events.

## Keywords

domestication genomics, selection scans, XP-CLR, hapFLK, ancient DNA, demographic reconstruction, domestication genes, domestication syndrome, feralization, ongoing evolution

## 1. Genomics and the Transformation of Domestication Studies

### 1.1 From phenotype to genotype

Before the genomic era, domestication was studied through archaeology, morphology, and breeding records. These approaches revealed *that* domestication happened and *roughly when*, but they could not identify the genetic changes, the number of domestication events, or the mechanisms by which selection operated. The advent of high-throughput sequencing — first of model organisms, then of crops and livestock — changed everything. By comparing the genomes of domesticated species to their wild progenitors, researchers could identify regions under selection, estimate the timing and strength of selection, and reconstruct population histories with unprecedented resolution.

The first wave of domestication genomics (early 2000s) focused on model crops like maize and rice, where draft genomes were available. Studies identified candidate domestication genes by looking for regions with reduced diversity and high-frequency derived alleles in domesticated populations — the signature of selective sweeps. The second wave (2010s) expanded to livestock and companion animals, using SNP arrays and then whole-genome sequencing. The third wave (2020s) integrates ancient DNA, allowing researchers to track domestication trajectories through time rather than just comparing modern endpoints.

### 1.2 The domestication model in genomics

The standard model of domestication genomics posits that domestication involved: (1) a bottleneck during the initial transition, reducing genetic diversity; (2) strong selection on a small number of loci controlling key domestication traits; (3) selective sweeps that dragged linked neutral variants to high frequency; and (4) post-domestication diversification through mutation, selection, and gene flow. This model predicts specific genomic signatures: reduced diversity around domestication loci, elevated linkage disequilibrium, and characteristic patterns of allele frequency spectra. Modern methods are designed to detect and quantify these signatures.

## 2. Selection Scans: Finding Domestication Loci

### 2.1 The challenge of detecting selection

Domestication loci are not just any genes; they are genes that were under unusually strong and recent selection. Detecting them requires methods that can distinguish selection from drift, demography, and other evolutionary forces. The primary challenge is that domestication bottlenecks reduce diversity genome-wide, making it difficult to distinguish selected loci from merely drifted regions. Methods must therefore account for demography or compare domesticated populations to appropriate wild references.

### 2.2 FST-based and diversity-based scans

The simplest methods compare genetic differentiation (FST) between domesticated and wild populations, or compare diversity within domesticated populations to wild ones. Domestication loci show elevated FST and reduced diversity. However, these methods are sensitive to demography and can produce false positives if not properly controlled. They remain useful as first-pass scans but are increasingly supplemented by more sophisticated methods.

### 2.3 XP-CLR and hapFLK

**XP-CLR** (Cross-Population Composite Likelihood Ratio; Chen et al. 2010) is a powerful method for detecting selective sweeps by comparing the allele frequency spectra of two populations. It identifies regions where one population has undergone a selective sweep relative to the other, making it well-suited for domestication studies where wild and domestic populations are compared. XP-CLR has been used to identify domestication loci in maize, rice, cattle, and pigs.

**hapFLK** (Fariello et al. 2013) is a haplotype-based method that detects selection by comparing haplotype frequencies across populations. It is particularly powerful for detecting soft sweeps (selection on standing variation) and for identifying selection in structured populations. hapFLK has been applied to detect selection in livestock breeds and to identify domestication-related haplotypes.

### 2.4 Other methods and integrative approaches

Additional methods include: **iHS** (integrated haplotype score) for detecting recent sweeps within a population; **LSBL** (locus-specific branch length) for identifying population-specific selection; **SweeD** and **SweepFinder** for sweep detection; and **PAML**-based methods for detecting positive selection on specific genes. Modern studies increasingly use integrative approaches that combine multiple methods, validate candidates with functional assays, and use ancient DNA to confirm the timing of selection.

## 3. Ancient DNA and Domestication Trajectories

### 3.1 The ancient DNA revolution

Ancient DNA (aDNA) — DNA extracted from archaeological remains — has transformed domestication studies by providing direct genetic evidence from the past. Unlike modern genomes, which only show the endpoint of domestication, aDNA allows researchers to track changes in allele frequencies, genetic diversity, and population structure through time. This is crucial for distinguishing between different domestication scenarios: single vs. multiple origins, gradual vs. rapid transitions, and the role of gene flow.

The first major aDNA studies of domestication focused on dogs, cattle, and pigs, revealing that domestication was often more complex than previously thought. Dogs, for example, were domesticated at least twice, with distinct lineages in Europe and East Asia. Cattle show evidence of multiple domestication events and extensive introgression from wild aurochs. Pigs were domesticated independently in multiple regions, with gene flow from wild boar continuing for millennia after initial domestication.

### 3.2 Tracking domestication through time

The most powerful aDNA studies track domestication trajectories through archaeological time. For example, aDNA from ancient maize cobs and teosinte remains shows a gradual transition over ~9,000 years, with intermediate forms coexisting for millennia. In cattle, aDNA reveals that early domesticates were genetically similar to wild aurochs and that domestication traits (e.g., smaller size, altered horn shape) appeared gradually. In dogs, aDNA shows that early dogs were more diverse than modern breeds and that breed formation is a very recent phenomenon.

### 3.3 Demographic reconstruction from aDNA

Ancient DNA also enables demographic reconstruction — estimating past population sizes, bottlenecks, and expansions. Methods like PSMC (pairwise sequentially Markovian coalescent) and MSMC (multiple sequentially Markovian coalescent) use the distribution of coalescence times in genome sequences to infer historical population sizes. Applied to ancient genomes, these methods reveal the demographic history of domesticates: the bottleneck during domestication, the subsequent expansion as agriculture spread, and more recent fluctuations due to breeding and human management.

## 4. Demographic Reconstruction During Bottlenecks

### 4.1 The bottleneck signature in genomes

Domestication bottlenecks leave a characteristic signature in the genome: reduced genetic diversity, increased linkage disequilibrium, and a skewed site frequency spectrum. These signatures can be quantified using methods like nucleotide diversity (π), heterozygosity, and the site frequency spectrum. Domesticated populations typically show 10–50% lower diversity than their wild progenitors, with the exact reduction depending on the severity and duration of the bottleneck.

### 4.2 Estimating bottleneck parameters

Population genetics methods can estimate the timing, severity, and duration of bottlenecks. For example, the site frequency spectrum can be used to estimate the effective population size (Ne) through time, revealing the bottleneck and subsequent recovery. Methods like ∂a∂i (diffusion approximation for demographic inference) fit demographic models to the site frequency spectrum, allowing researchers to estimate parameters like bottleneck size, duration, and timing. These estimates are crucial for understanding the evolutionary consequences of domestication: how much diversity was lost, how quickly it was lost, and how much gene flow occurred afterward.

### 4.3 Bottlenecks and domestication genes

The bottleneck is not just a demographic event; it is also the mechanism by which domestication genes rose to high frequency. Strong selection on a few key loci dragged along linked neutral variants, creating selective sweeps. The size and duration of the bottleneck determine the extent of these sweeps: a severe, short bottleneck produces narrow sweeps, while a prolonged bottleneck produces broader sweeps. Ancient DNA allows researchers to track these sweeps through time, showing how domestication genes spread through the population.

### 4.4 Comparing bottlenecks across species

Comparative analyses of bottlenecks across domesticated species reveal striking differences. Maize underwent a relatively mild bottleneck, retaining substantial diversity from teosinte. Rice domestication involved a stronger bottleneck, particularly in japonica. Cattle domestication involved multiple bottlenecks corresponding to independent domestication events in the Near East and the Indian subcontinent. Dogs show evidence of a severe bottleneck early in domestication, followed by extensive post-domestication diversification. These differences reflect the different founding populations, selection intensities, and post-domestication histories of each species, and they have implications for the genetic diversity available for future improvement.

### 4.5 Bottlenecks and the cost of domestication

The bottleneck imposes a "cost of domestication" — a reduction in fitness due to the accumulation of deleterious alleles and the loss of genetic diversity. This cost is visible in domesticated populations as inbreeding depression, reduced disease resistance, and lower adaptive potential. However, the cost is not uniform: some species (e.g., maize) retained enough diversity to avoid severe depression, while others (e.g., some livestock breeds) show significant inbreeding depression. Understanding the demographic history of each domesticate is thus essential for managing its genetic health and for predicting its response to future selection pressures, including climate change and emerging diseases.

## 5. Candidate Domestication Genes

### 5.1 tb1 in maize

The *tb1* (teosinte branched) gene is the most famous domestication gene. In wild teosinte, *tb1* promotes lateral branching, producing a highly branched plant with few small ears. In maize, a mutation in the *tb1* regulatory region suppresses lateral branching, producing a single-stalked plant with a large ear. The *tb1* mutation was one of the first domestication genes identified and remains one of the best-characterized. It demonstrates how regulatory mutations — changes in gene expression rather than protein function — can drive major phenotypic changes.

### 5.2 Myostatin (MSTN) in cattle and other livestock

The myostatin gene (*MSTN*, also called *GDF8*) regulates muscle growth. Mutations in *MSTN* produce the "double-muscling" phenotype — increased muscle mass and reduced fat — seen in some cattle breeds (e.g., Belgian Blue, Piedmontese) and in other livestock. The causal mutation in Belgian Blue cattle is a 11-bp deletion in the coding region, while the Piedmontese mutation is a missense mutation. These mutations were likely selected for their effect on meat yield, but they also have pleiotropic effects on fertility and calving ease. *MSTN* is a classic example of a domestication gene with both beneficial and deleterious effects.

### 5.3 EDNRB and coat color

The *EDNRB* gene (endothelin receptor B) is associated with coat color variation in dogs, pigs, and other animals. Mutations in *EDNRB* produce piebald and spotted coat patterns by affecting the migration and survival of melanocytes (pigment cells) during development. The piebald phenotype is part of the domestication syndrome and is thought to be a correlated response to selection on neural crest cells. *EDNRB* is a prime example of how a single gene can affect multiple domestication traits through its role in neural crest development.

### 5.4 Case study: the dog genome

The dog is the most extensively studied domesticate genomically. Whole-genome sequencing of hundreds of dog breeds and wild canids has revealed: (1) that dogs were domesticated at least twice, with distinct lineages in Europe and East Asia; (2) that modern breeds are a very recent phenomenon, with most breed formation occurring in the last 200 years; (3) that breed-specific traits (body size, skull shape, coat color, behavior) are often controlled by a small number of loci of large effect; and (4) that the extreme morphological diversity of dogs is the product of intense artificial selection on standing variation. Studies have identified specific genes for body size (*IGF1*), skull shape (*BMP3*), coat color (*MC1R*, *KIT*, *EDNRB*), and behavior (*WBSCR17* for hypersociability). The dog genome thus serves as a model for understanding how artificial selection shapes genetic variation.

### 5.5 Case study: cattle and the myostatin story

Cattle genomics has revealed the genetic basis of major breed differences. The *MSTN* gene (Section 5.2) is the most famous, but cattle genomes have also identified genes for polledness (absence of horns), coat color, milk production, and disease resistance. Ancient DNA has shown that early domestic cattle were genetically similar to wild aurochs and that modern breeds diverged relatively recently. The extensive introgression from wild aurochs into domestic cattle — documented by aDNA — complicates the picture of a simple domestication bottleneck and suggests that gene flow from wild relatives was a major source of genetic diversity.

### 5.6 Case study: pigs and independent domestication

Pigs were domesticated independently in the Near East, China, and possibly Europe, from different wild boar populations. Genomic studies have confirmed these multiple origins and revealed extensive gene flow from wild boar into domestic pigs over millennia. This gene flow introduced new genetic variation and may have contributed to local adaptation. The pig genome also shows evidence of selection for traits like coat color, body size, and reproductive output, with different domestication loci in different regions.

### 5.7 Other candidate genes

Other well-characterized domestication genes include: *sh4* (seed shattering) in rice; *PROG1* (tiller angle) in maize; *WARFARER*/*OsLG1* (shattering) in rice; *T1* (tiller number) in rice; *PAP2* (leaf angle) in rice; *CASP4*/*CASP5* (seed coat) in cowpea; and *KIT* (coat color) in many species. Each of these genes illustrates a different mechanism of domestication: regulatory mutations, loss-of-function mutations, and changes in gene expression timing or location.

### 5.8 The genetics of domestication traits: pleiotropy and trade-offs

Many domestication genes exhibit pleiotropic effects — a single mutation affects multiple traits. *tb1* in maize affects not only plant architecture but also kernel number and ear size. *MSTN* in cattle affects muscle mass but also fertility and calving ease. *EDNRB* in dogs affects coat color but also hearing and sometimes vision. These pleiotropic effects create trade-offs that complicate breeding: selecting for one trait may inadvertently select for or against another. Understanding these trade-offs is essential for modern breeding programs, which must balance productivity, quality, health, and welfare. Genomic studies are increasingly identifying the specific variants responsible for these pleiotropic effects, allowing breeders to make more informed decisions.

### 5.9 Regulatory vs. coding mutations

A striking pattern in domestication genomics is the prevalence of regulatory mutations — changes in gene expression rather than protein function. *tb1* in maize is a regulatory mutation; *sh4* in rice affects seed shattering through changes in expression timing; and many coat color mutations affect regulatory regions of pigmentation genes. Regulatory mutations are thought to be favored during domestication because they can produce large phenotypic changes with minimal pleiotropic effects — a single change in expression can alter one trait without disrupting the protein's other functions. This pattern suggests that domestication selected for changes in *when* and *where* genes are expressed, not just *what* they encode.

### 5.10 Standing variation vs. new mutations

A key question in domestication genomics is whether domestication alleles arose as new mutations during domestication or were already present at low frequency in wild populations (standing variation). Evidence supports both scenarios. Some domestication alleles, like the *tb1* mutation in maize, appear to have been selected from standing variation — the allele existed in teosinte but was rare. Others, like the *sh4* mutation in rice, appear to have arisen independently in different domestication events. Ancient DNA has been crucial in distinguishing these scenarios by tracking allele frequencies through time.

## 6. Integrating Genomics and Archaeology

### 6.1 The power of the combined approach

The most powerful domestication studies integrate genomics with archaeology. Genomics identifies the genes and selection events; archaeology provides the temporal and spatial context — when and where domestication occurred, how it spread, and how it interacted with human culture. The combination allows researchers to test hypotheses that neither discipline could address alone: Was domestication a single event or multiple? Was it gradual or rapid? Did it involve gene flow from wild relatives? How did it interact with climate change and human migration?

### 6.2 Case study: the domestication of maize

The domestication of maize is a paradigm case for the integration of genomics and archaeology. Archaeological evidence from teosinte and maize remains in Mexico shows a gradual transition over ~9,000 years, with intermediate forms coexisting for millennia. Ancient DNA from archaeological maize and teosinte confirms this trajectory and reveals the genetic changes associated with domestication. Population genomics identifies the key domestication loci — *tb1*, *tga1*, *ZmSh1*, and numerous QTL — and shows that selection on these loci was strong and sustained. The integration of these approaches has produced a detailed picture of maize domestication that would have been impossible with any single method.

### 6.3 Case study: the domestication of dogs

The domestication of dogs is another paradigm case. Archaeological evidence places dog domestication between 20,000 and 40,000 years ago, predating agriculture. Ancient DNA from archaeological dog remains reveals that early dogs were genetically diverse and that modern breeds are a recent phenomenon. Population genomics identifies the genes associated with tameness, coat color, and body size, and shows that dog domestication involved selection on neural crest-related genes. The integration of archaeology, aDNA, and genomics has resolved the long-standing debate about the number and location of dog domestication events, showing that dogs were domesticated at least twice — once in Europe and once in East Asia.

### 6.4 Epigenetics and developmental mechanisms

An emerging frontier in domestication genomics concerns epigenetic and developmental mechanisms. Domestication traits may be influenced not only by DNA sequence changes but also by epigenetic modifications — DNA methylation, histone modifications, and non-coding RNAs — that alter gene expression without changing the underlying sequence. Studies in maize, rice, and livestock have identified epigenetic differences between domesticated and wild populations, and Belyaev's fox experiment suggested that selection on behavior may act partly through epigenetic pathways. The developmental timing of gene expression (heterochrony) is also important: many domestication traits — prolonged juvenile features, altered reproductive cycles — reflect changes in developmental timing rather than in the genes themselves. Integrating epigenomic and transcriptomic data with population genomics is a major current direction.

### 6.5 Functional validation and gene editing

Identifying a candidate domestication gene is not the same as proving its function. Functional validation — demonstrating that a specific variant causes a specific phenotype — requires experimental approaches: transgenic or gene-edited organisms, allele replacement in model systems, or detailed developmental and physiological studies. CRISPR-Cas9 gene editing has revolutionized this process, allowing researchers to introduce or remove specific domestication alleles in crops and animals and observe the phenotypic effects directly. For example, editing the *tb1* regulatory region in maize or the *MSTN* gene in cattle can confirm the causal role of these loci. Functional validation is the bridge between population-genetic inference and mechanistic understanding.

### 6.6 Challenges and limitations

Despite its power, the integration of genomics and archaeology faces challenges. Ancient DNA is often degraded and contaminated, making it difficult to obtain high-quality genomes from old specimens. Archaeological context can be ambiguous — a maize cob in a cave might be a wild teosinte or a domesticated maize. Population genomics methods make assumptions about demography and selection that may not always hold. And the interpretation of genetic data requires careful consideration of alternative explanations. Despite these challenges, the combined approach has revolutionized domestication studies and will continue to do so as methods improve.

## 7. The Core Domestication Syndrome Debate

### 7.1 The syndrome and its genetic basis

The "core domestication syndrome" refers to the recurring set of traits — tameness, altered coat color, floppy ears, shortened snouts, reduced brain size, altered reproductive cycles — that appear across independently domesticated animals. The syndrome has been observed in dogs, foxes (Belyaev's experiment), pigs, cattle, sheep, goats, and horses, as well as in some plants (though the plant syndrome differs). The question is whether these traits are independently selected or arise as correlated responses to a single selection pressure — most likely tameness or reduced fear of humans.

### 7.2 The neural crest hypothesis

Wilkins et al. (2014) proposed that the domestication syndrome arises from selection on neural crest cells — embryonic cells that give rise to the adrenal glands, pigment cells, cartilage, and parts of the nervous system. Selection for tameness may have favored alleles that reduce neural crest cell number or alter their migration, producing the constellation of traits as a correlated response. This hypothesis provides a mechanistic explanation for why the syndrome appears as a package and why it emerges so rapidly under selection for behavior. However, it remains a hypothesis; the specific genetic pathways linking tameness to the other syndrome traits are still being elucidated.

### 7.3 Alternative explanations

Not all researchers accept the neural crest hypothesis. Some argue that the syndrome traits are independently selected — that humans deliberately bred for floppy ears, coat color, and other traits, and that these selections happened to coincide with tameness. Others argue that the syndrome is a byproduct of inbreeding and relaxed selection rather than a specific genetic mechanism. The debate is ongoing, and genomic studies are beginning to provide evidence for both sides: some domestication loci show signatures of selection on behavior-related genes, while others show selection on coat color and morphology genes that may have been independently selected.

## 8. Feralization: Reverse Domestication

### 8.1 The phenomenon of feralization

Feralization is the process by which domesticates revert to a wild-like state when they escape human management. Feral populations of pigs, cats, dogs, horses, and other species exist on every continent, and they often show phenotypic changes: increased size, restored coloration, altered behavior, and re-evolution of traits lost during domestication. Feralization is not simply the reverse of domestication — it is a new evolutionary process driven by natural selection in a novel environment.

### 8.2 Genomic evidence of feralization

Genomic studies of feral populations reveal that feralization involves both reversion to wild-like alleles and novel mutations. For example, feral pigs show introgression from wild boar and selection for traits like camouflage coloration and disease resistance. Feral cats show selection for hunting ability and reduced dependence on humans. Feral dogs show a mix of domestic and wild-like traits, with some populations (e.g., dingoes) having been isolated for thousands of years. Feralization thus provides a natural experiment in reverse domestication, allowing researchers to study how quickly and completely domestication traits can be lost or reversed.

### 8.3 Implications for domestication theory

Feralization challenges the idea that domestication is irreversible. It shows that domesticates retain the genetic potential for wild phenotypes and that selection can rapidly reshape them when the selective pressure of human management is removed. This has implications for conservation (feral domesticates can threaten native species), for understanding the genetic basis of domestication (feral populations provide a "wild-like" comparison), and for the study of evolution in general (feralization is a form of rapid adaptive evolution).

## 9. Ongoing Evolution of Domesticates

### 9.1 Modern breeding as ongoing evolution

Domesticates continue to evolve under modern breeding. The last century has seen rapid genetic change in livestock and crops, driven by intense selection for productivity, efficiency, and quality. Genomic selection has accelerated this process, allowing breeders to select on traits that were previously unmeasurable. However, modern breeding also faces new challenges: the need to balance productivity with sustainability, disease resistance, and animal welfare; the narrowing of genetic diversity due to intensive selection; and the need to adapt to climate change.

### 9.2 Domesticates in the wild

Some domesticates have escaped cultivation and become invasive species — e.g., feral pigs, cats, dogs, and plants like kudzu and water hyacinth. These invasions demonstrate that domestication does not eliminate the capacity for independent survival and that domesticates can evolve rapidly in new environments. The study of invasive domesticates provides insights into the evolutionary potential of domesticated genomes and the ecological consequences of domestication.

### 9.3 Future directions

Future domestication research will likely focus on: integrating ancient DNA with modern genomics to build complete domestication histories; identifying the genetic basis of domestication traits through functional genomics and gene editing; understanding the role of epigenetics and developmental plasticity in domestication; and studying the coevolution of domesticates with their human partners. Three specific frontiers stand out. First, paleogenomics is extending the genomic record deeper into the past — recovering genomes from specimens tens of thousands of years old — which will reveal the full arc of domestication from wild ancestor to modern breed. Second, single-cell and spatial transcriptomics are resolving the developmental pathways through which domestication genes act, connecting genotype to phenotype at cellular resolution. Third, the growing availability of wild-relative genomes is enabling genome-wide association studies in wild populations, identifying the standing variation from which domestication alleles were drawn.

### 9.4 Domestication genomics beyond food

Domestication genomics is not limited to crops and livestock. Companion animals — dogs, cats, horses — provide some of the clearest examples of rapid artificial selection, with breed-specific traits mapped to individual loci. Domesticated microbes, from wine yeast to industrial bacteria, offer the fastest timescale for studying selection in action. And emerging domestication efforts — algae for biofuels, insects for food, and even wild species being brought under management for conservation or production — provide new opportunities to observe domestication in real time. The genomic toolkit developed for studying ancient domestication is thus being applied to understand and guide ongoing domestication processes.

## 10. Conclusion

Domestication genomics and archaeology have transformed our understanding of domestication from a speculative narrative into a data-driven science. Selection scans identify the loci under selection; ancient DNA reveals the trajectories through time; demographic reconstruction quantifies the bottlenecks; candidate genes illuminate the mechanisms; and feralization and ongoing evolution demonstrate that domestication is not a terminal state but a continuing process. The synthesis of these approaches has produced a picture of domestication that is both more detailed and more complex than previously imagined — a process of multiple origins, complex demography, gene flow, and selection on a wide range of traits, all driven by the unique selective pressures imposed by human management.

The domesticates — the wheat, rice, maize, cattle, pigs, sheep, goats, chickens, dogs, and the countless other species brought under human control — are the most familiar products of evolution, yet they are also among the most extraordinary. They are the proof that selection, whether by human hand or by natural force, can reshape life in profound and lasting ways. Domestication genomics and archaeology have given us the tools to read this story in the genome, and the story is still being written.
