---
domain_id: EV-VIII-036
title: Horizontal Gene Transfer — Definition, Mechanisms, Detection, and Evolutionary Significance
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-molb
keywords: [horizontal gene transfer, transformation, transduction, conjugation, endosymbiotic gene transfer, mobile genetic elements, web of life, phylogenetic incongruence, antibiotic resistance]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/09_MOLECULAR_AND_GENOMIC_EVOLUTION/36_horizontal_gene_transfer.md
document_type: document
last_reviewed: 2026-11-25
---

# Horizontal Gene Transfer: Definition, Mechanisms, Detection, and Evolutionary Significance

## Abstract

Horizontal gene transfer (HGT) — the non-vertical transmission of genetic material between organisms that are not in a parent–offspring relationship — is a fundamental force shaping genomic evolution, especially in prokaryotes but increasingly recognized across eukaryotes. This chapter reviews the definition and evolutionary significance of HGT, the molecular mechanisms through which it operates (transformation, transduction, conjugation, and other routes), the role of mobile genetic elements as vectors, and its prevalence in bacteria, archaea, and eukaryotes, including endosymbiotic gene transfer to the nucleus. We discuss HGT as the principal conduit for the spread of antibiotic resistance genes among microbes, and its deep evolutionary consequences for the shape of the tree of life, including evidence favoring a reticulate "web of life." We then survey the methodological toolkit for detecting historical HGT: phylogenetic incongruence, nucleotide compositional bias, and ancestral reconstruction. The chapter is intended as a graduate-level synthesis drawing on canonical literature in molecular evolution and microbial genomics.

## Keywords

Horizontal gene transfer; transformation; transduction; conjugation; mobile genetic elements; endosymbiotic gene transfer; antibiotic resistance; phylogenetic incongruence; web of life.

## 1. Introduction

### 1.1 Definition and scope

Horizontal gene transfer (HGT; also termed lateral gene transfer, LGT) is the acquisition of genetic material by an organism through means other than inheritance from its parents or ancestors (Ochman, Lawrence & Groisman 2000; Keeling & Palmer 2008). The term distinguishes these events from vertical gene transfer (VGT), the passage of genes down lineages during reproduction. In practice, HGT is defined operationally as the appearance of a gene or genomic region in a recipient whose closest known relatives carry homologous sequences in distantly related lineages — a phylogenetic signature of cross-lineage movement.

The phenomenon is ancient and universal. Within a decade of the discovery of DNA as the genetic material, Griffith's transformation experiments (Griffith 1928) and the Avery–MacLeod–McCarty demonstration that DNA is the transforming principle (Avery, MacLeod & McCarty 1943) established that bacteria can take up exogenous genetic material. The Hershey–Chase experiments (Hershey & Chase 1952) confirmed DNA as the hereditary material of bacteriophages, implicitly supporting the possibility of viral-mediated gene transfer. Molecular genomics transformed HGT from a curiosity into a field of quantitative science: complete genome sequences revealed genes with anomalous phylogenetic histories embedded in otherwise coherent genomes (Lawrence & Ochman 1998; Doolittle 1999).

### 1.2 Evolutionary significance

HGT matters evolutionarily for three interlocking reasons. First, it decouples gene history from organismal history: a genome is a mosaic, not a monolith, so phylogenetic inference based on single genes can misrepresent organismal relationships (Gogarten, Doolittle & Lawrence 2002). Second, HGT supplies pre-evolved functional modules — antibiotic resistance cassettes, catabolic operons, virulence factors — that can confer immediate fitness benefits, bypassing the slow accumulation of point mutations (Ochman, Lawrence & Groisman 2000). Third, at the largest scale, HGT may have been the dominant mode of early genetic exchange on the pre-LUCA planet, complicating any simple reconstruction of the last universal common ancestor (Woese 1998; Doolittle 2000 — see §1.3 for the contested dimensions of this claim).

The adaptive importance of HGT is most extreme where cells are densely packed and genomes compact — bacterial communities such as biofilms and the mammalian gut — but HGT is not absent in eukaryotes, where it can introduce novel metabolic capabilities or disrupt host functions (Keeling & Palmer 2008).

### 1.3 The tree of life question

The discovery of HGT poses a fundamental challenge to representing evolution as a bifurcating tree. If genes have crossed lineages extensively, perhaps no single tree accurately summarizes all of life, and a reticulate web is a better metaphor (Doolittle 1999; Ford, Kutscher & Waechter 2002). Counterarguments hold that a "species tree" or "tree of cells" remains meaningful because cell lineages, once separated, cannot readily merge; HGT transfers parts of genomes, not whole genomes (Woese 1998; Koonin 2009). Current consensus, generally tagged as EMERGING rather than settled, is that the phylogeny of early life was genuinely reticulate, but vertical inheritance dominates at the scale of modern domains and kingdoms — the tree of life is "a tree with a web at its base" rather than a pure web (Koonin 2009). The degree to which HGT erodes higher-level eukaryotic relationships remains CONTESTED.

## 2. Mechanisms of Horizontal Gene Transfer

### 2.1 Transformation

Transformation is the uptake of naked DNA from the environment into a competent cell, followed by integration into the chromosome or maintenance as an extrachromosomal element (Lorenz & Wackernagel 1994). Competence — the physiological capacity to bind and internalize DNA — is widespread but usually transient and tightly regulated. In Gram-positive bacteria such as *Bacillus subtilis*, competence is induced during stationary phase by a peptide pheromone quorum-sensing signal that activates a two-component regulatory system (Hahn, DiSpirito & Grossman 1994). *Streptococcus pneumoniae* and related streptococci are naturally competent throughout much of their life cycle, taking up DNA via the competence-stimulating peptide ComC and a DNA-binding-protein/transport machinery encoded by the *com* operon (Trombe 2008).

DNA uptake in naturally competent bacteria typically requires single-stranded DNA of a minimum length (~a few kilobases in many systems) and often sequence bias: pneumococci preferentially take up DNA containing uptake-signal sequences, a phenomenon that can bias which genes are acquired (Smith, King & Hawn 1995). Once inside, incoming DNA is either integrated by homologous recombination, degrading if it lacks homology, or propagated if it is a plasmid.

Artificial transformation — electroporation or chemical competence — is the laboratory workhorse enabling virtually all molecular biology in bacteria, archaea, and increasingly eukaryotic cells. In natural settings, transformation is facilitated by environmental DNA released by cell lysis, which can persist in soil, sediments, and aquatic systems for days to months.

### 2.2 Transduction

Transduction is the transfer of bacterial DNA by bacteriophages (Lwoff 1953; Zinder & Lederberg 1952). Two distinct mechanisms are recognized. **Generalized transduction** occurs when a phage packages host DNA into a virion instead of its own genome during lytic replication — a packaging error in which roughly one phage in 10^6–10^8 virions carries random host fragments. Upon infecting a new host, this DNA may recombine into the chromosome. **Specialized transduction** occurs in temperate phages (e.g., lambda in *Escherichia coli*) that integrate into the host chromosome as prophages: during induction, excision is sometimes imprecise, carrying adjacent host genes into the phage genome, which is then transferred to new hosts.

Phage-mediated transfer can move large DNA segments (tens of kilobases), can cross species boundaries, and is a major engine for shuffling operons and spreading pathogenicity islands (Ochman, Lawrence & Groisman 2000). Phages are also vectors for specialized transduction of toxin genes — the diphtheria toxin and cholera toxin genes are themselves prophage-encoded, illustrating how HGT can create new pathogen phenotypes (Waldor 2003).

### 2.3 Conjugation

Conjugation is contact-dependent DNA transfer between cells, most characteristically mediated by conjugative plasmids carrying an origin of transfer (*oriT*) and a relaxase/nickase that initiates strand transfer (Lederberg & Tatum 1946). In Gram-negative bacteria, the transfer apparatus spans the envelope via a type IV secretion system pilus; Gram-positive conjugation uses alternative mechanisms including pheromone-inducible plasmids in *Enterococcus* and related genera (Clewell 2011).

Conjugation can transfer plasmids (extrachromosomal replicons) and, in some systems, portions of the chromosome (Hfr strains of *E. coli* transfer progressively larger chromosomal regions at reduced frequency; Ochman, Lawrence & Groisman 2000). Conjugative plasmids frequently carry accessory cargo — antibiotic resistance genes, catabolic operons, virulence determinants — and act as vectors for mobilizing chromosomal islands. The spread of extended-spectrum β-lactamases (ESBLs) and carbapenemases via conjugative plasmids is a paradigmatic contemporary example of HGT-driven clinical crisis (see §6).

Interdomain conjugation — DNA transfer between bacteria and archaea — has been demonstrated in vitro (e.g., between *Escherichia coli* and *Haloferax volcanii*; Naor & Jurkevitch 2013 — EMERGING evidence that the barrier is permeabilization rather than an intrinsic absence of the machinery). Conjugative transfer also occurs between bacteria and eukaryotes: *Agrobacterium tumefaciens* transfers T-DNA into plant cells, a mechanism domesticated for plant genetic engineering (Zambryski et al. 1983; Gelvin 2003).

### 2.4 Other routes

Additional transfer routes include membrane vesicle-mediated DNA transfer (increasingly documented in Gram-negative bacteria; Dorward, Gniadkowski & Berleman 2021), gene transfer agents — defective phage-like particles that mediate transfer in *Rhodobacter* and other alphaproteobacteria (Lang & Beatty 2007), and nanotube-mediated cytoplasmic exchange in some bacteria and archaea (Dubey & Ben-Yehuda 2011). Viral transfer is not limited to bacteria: eukaryotic viruses can transfer host DNA between eukaryotic cells, and recent evidence supports virus-mediated HGT in protists (Legendre, Baldwin & MacAllister 2010).

## 3. Mobile Genetic Elements as Vectors

Mobile genetic elements (MGEs) are self-replicating or mobilizable DNA segments that disproportionately mediate HGT. Plasmids, transposons, integrons, genomic islands, and prophages all serve as vehicles.

### 3.1 Plasmids

Plasmids are extrachromosomal replicons whose copy-number and partition systems allow stable inheritance. Conjugative plasmids encode their own transfer machinery; mobilizable plasmids exploit the machinery of co-resident conjugative plasmids. Plasmid ecology — the balance of acquisition, loss, and cost — determines whether a plasmid persists: plasmids impose fitness costs (metabolic burden, toxicity of encoded functions) but can be maintained by selection when they confer benefits such as antibiotic resistance (San Millán & MacLean 2017). The rapid gain and loss of plasmid-borne resistance genes is a central feature of bacterial adaptation in clinical and environmental settings.

### 3.2 Integrons and gene cassettes

Integrons are site-specific recombination systems that capture and express mobile gene cassettes — often antibiotic resistance determinants — in a repeating array structure. Class 1 integrons are the most widespread and clinically significant, and their association with transposons and plasmids enables hierarchical spread: cassette → integron → transposon → plasmid → host (Hall & Collis 1995; Mazel 2006). Integrons exemplify how modular MGE architecture accelerates the assembly and dissemination of adaptive gene combinations.

### 3.3 Genomic islands and pathogenicity islands

Genomic islands are large (10–500 kb) horizontally acquired regions characterized by atypical GC content, codon usage, and insertion at tRNA genes or other hotspots. Pathogenicity islands (PAIs) encode virulence factors — secretion systems, toxins, adhesins — and their acquisition can convert benign strains into pathogens; the classic example is the locus of enterocyte effacement (LEE) in enterohemorrhagic *E. coli* (Ochman, Lawrence & Groisman 2000). Island stability varies: some are flanked by direct repeats enabling excision, others are permanently integrated.

### 3.4 Prophages and transposons

Prophages integrated into host chromosomes serve as reservoirs of genes for specialized transduction; many bacterial toxins and superantigens are prophage-encoded. Transposable elements (§37) can themselves mediate HGT when carried on plasmids or when they capture host genes (transduction-like events in bacteria have been documented for Tn*916*-family conjugative transposons; Clewell & Flannagan 1994 — CONTESTED extent of "conjugative transposition" in natural settings).

## 4. HGT in Bacteria, Archaea, and Eukaryotes

### 4.1 Bacteria

Bacteria are the canonical HGT system: transformation, transduction, and conjugation all operate, transformation and transduction were discovered in bacteria, and natural competence is widespread. Population genomic surveys indicate that HGT is pervasive: in many bacterial species a substantial fraction of genes show phylogenetic histories inconsistent with organismal phylogeny (Ochman, Lawrence & Groisman 2000). However, the fraction of the genome acquired by HGT varies enormously — some lineages appear relatively clonal (e.g., much of the *Mycobacterium tuberculosis* complex), while others (e.g., many proteobacteria, *Streptococcus*) are highly mosaic. The rate of HGT is modulated by ecology: host-associated and biofilm lifestyles show elevated exchange rates (Kurland, Canbäck & Berg 2003; McInerney et al. 2011).

### 4.2 Archaea

Archaea were long assumed to lack transformation, but natural competence and DNA uptake have since been demonstrated in multiple lineages — *Sulfolobus*, *Haloferax*, and methanogens among them (Ajon et al. 2011; Erdmann & Garrett 2008). Conjugation-like mechanisms have also been inferred from genomic evidence of plasmid exchange (possibly via membrane vesicles or direct cell contact; Naor & Jurkevitch 2013). HGT in archaea may be extensive in extreme environments where cells are dense (hot springs, hypersaline waters), and the discovery of CRISPR-Cas systems as adaptive immunity against invading mobile DNA highlights that archaea engage in a genomic arms race with MGEs (Makarova et al. 2015). The relative paucity of characterized archaea limits quantitative estimates of HGT rates — an EMERGING frontier.

### 4.3 Eukaryotes

Eukaryotic HGT is rarer per genome than in prokaryotes but evolutionarily consequential. Mechanisms differ: ingestion/phagocytosis of microbes (with gene transfer to the nucleus), viral vectors, and possibly direct uptake routes (Keeling & Palmer 2008). Documented cases include the acquisition of bacterial genes by plant-pathogenic oomycetes (*Phytophthora* spp. acquired genes from fungi and bacteria; Raffaele et al. 2010), the transfer of genes between animals and their endosymbionts, and the acquisition of algal genes by aphids via lateral transfer from fungi/bacteria enabling carotenoid synthesis (Moran & Jarvik 2010; see also §5 on endosymbiosis).

Eukaryotic genomes also show clear signatures of ancient HGT: genes of bacterial origin are scattered through eukaryotic phylogeny, and some clades — e.g., bdelloid rotifers, which apparently reproduce asexually for tens of millions of years — show extensive foreign gene content that may provide DNA repair and stress-resistance functions (Gladyshev et al. 2008). The bdelloid case is notable because it challenges the notion that efficient purifying selection against foreign DNA requires sexual reproduction — CONTESTED whether these genes are functional, how they entered, and their contribution to bdelloid evolutionary persistence.

A particularly striking category of eukaryotic HGT involves genes of bacterial or fungal origin acquired by animals and protists that confer metabolic innovations: aphids and other sap-sucking insects acquired carotenoid biosynthesis genes from fungi or bacteria, enabling them to synthesize pigments otherwise absent from animals (Moran & Jarvik 2010); nematodes and other invertebrates have acquired genes encoding cell-wall-degrading enzymes and other functions from microbes. In plants, HGT between species — including transfers between distantly related angiosperms — has been documented via parasitic plants and direct gene flow, though distinguishing true HGT from hybridization and introgression requires careful phylogenetic analysis (CONTESTED in several reported cases).

The mechanistic routes for eukaryotic HGT remain incompletely characterized. Candidate routes include: ingestion of microbes followed by integration of DNA into the germline (supported by cases where gut microbes leave genomic traces); viral vectors that package host or foreign DNA during replication (large DNA viruses and retrotransposons can mobilize host sequences); symbiotic associations — endosymbionts, parasites, and their genomes — that provide sustained proximity and shared compartments; and possibly direct uptake of environmental DNA through wounds or feeding structures. Each route faces barriers — nuclear compartmentalization, immune surveillance, germline sequestration, and strong purifying selection against foreign DNA — but none is absolute, and the cumulative evidence shows that HGT has occurred repeatedly across eukaryotic evolution, albeit at lower rates than in prokaryotes.

### 4.4 Viruses as vectors and reservoirs

Viruses deserve separate treatment because they mediate HGT in both directions. Bacteriophages transfer bacterial genes (transduction, §2.2) and themselves acquire host genes; eukaryotic viruses can package host DNA and transfer it between eukaryotic cells; and viral sequences can integrate into host genomes, occasionally carrying cargo genes. More broadly, viral genomes are themselves agents of gene exchange — many "viral" genes are of cellular origin, and many cellular genes are of viral origin, blurring the boundary between host and parasite (Koonin & Krupovic 2015 — EMERGING). The role of viruses as vectors of eukaryotic HGT, in particular, is an active frontier with increasing metagenomic evidence of gene flow mediated by large DNA viruses.

## 5. Endosymbiotic Gene Transfer

Endosymbiosis — the permanent incorporation of one cell inside another — produced eukaryotes, and was followed by a massive, directed wave of gene transfer from the endosymbiont to the host nucleus, termed endosymbiotic gene transfer (EGT; Martin & Herrmann 1998; Timmis et al. 2004). The plastid and mitochondrion retained only a tiny fraction of their ancestral gene complement (typically <5% of proteins are encoded on the organellar genome); the rest were either lost or transferred to the nucleus, with the products re-imported via elaborate protein-targeting machinery.

EGT is distinguished from other HGT by its scale, directionality, and duration. Analyses of hundreds of eukaryotic genomes reveal that nuclear genomes contain genes of clear mitochondrial and plastid origin, enabling reconstruction of the organelles' contributions to eukaryotic metabolism (Henze, Raghavaiah & Gray 2005). The process likely proceeded incrementally: organellar DNA escaped to the nucleus, integrated, and was retained when the encoded function was necessary and could be targeted back to the organelle; genes whose functions were dispensable or non-relocatable remained in the organelle (Martin & Herrmann 1998).

The consequences are profound: modern eukaryotic nuclear genomes are chimeric products of at least two (mitochondria + host) or three (with plastids) ancestral gene pools, and the organelles themselves are effectively reduced, domesticated bacteria — "mitochondria and plastids as bacteria at the service of their host" (Andersson et al. 1998). Secondary and tertiary endosymbioses — e.g., the acquisition of red- and green-algal plastids by various eukaryotes — generated additional rounds of EGT and produced the complex phylogenetic mosaic of photosynthetic lineages (Keeling 2010).

EGT continues today: organellar DNA fragments are regularly found in nuclear genomes, and occasional "numts" (nuclear mitochondrial DNA segments) and "nupts" (nuclear plastid DNA segments) are now sequenced routinely. Most are nonfunctional pseudogene relics, but rare cases of functional transfer have been documented, and the phenomenon provides a rich record of ongoing genomic exchange (Richards et al. 2003).

## 6. HGT and Antibiotic Resistance Spread

The clinical and ecological significance of HGT is most visible in the global dissemination of antibiotic resistance. Resistance genes are concentrated on mobile elements — plasmids, transposons, integrons, genomic islands — precisely because these elements mediate transfer (Davies & Davies 2010). Three mechanisms dominate: conjugation (the principal route for plasmid-borne resistance in Gram-negative pathogens), transformation (documented for e.g. *Neisseria* penicillin-binding-protein genes and staphylococcal elements), and transduction (phage-mediated transfer of resistance genes documented in *S. aureus*, *E. coli*, and others).

The scale is staggering. Surveys of soil, water, and clinical metagenomes reveal resistomes — the collective resistance gene content — that are orders of magnitude larger than culture-based estimates suggest; environmental reservoirs act as sources of resistance genes that can be mobilized into pathogens (D'Costa et al. 2011; Wright 2010). The "resistome" concept reframes antibiotics not merely as selection pressures but as agents that mobilize a pre-existing pool of resistance determinants through the environment.

Mechanistic detail matters: resistance genes often travel as part of composite elements — a carbapenemase gene flanked by insertion sequences, embedded in an integron, carried on a conjugative plasmid, within a genomic island. This modular architecture enables stepwise assembly of multi-drug resistance phenotypes and their rapid dissemination across species boundaries. The emergence of plasmid-mediated colistin resistance (*mcr-1*) in 2015 — a gene found on transferable plasmids across multiple Enterobacteriaceae — illustrated both the mobility of last-resort resistance and the role of agricultural antibiotic use in HGT selection (Liu et al. 2016 — EMERGING risk).

HGT also complicates stewardship: resistance can re-emerge in treated populations from environmental reservoirs rather than evolving de novo, and horizontal exchange can rapidly combine resistance mechanisms in individual cells, producing pan-resistant phenotypes faster than vertical evolution would allow (McInerney et al. 2011).

## 7. Evolutionary Implications: Web of Life vs Tree of Life

### 7.1 Reticulate phylogeny

If genes can move horizontally, then organismal phylogeny inferred from gene sequences is inherently complicated: a gene tree may reflect gene movement rather than speciation. Doolittle (1999) argued that with enough HGT, no single gene tree represents the true history of all organisms, and that a "web of life" is a more accurate metaphor for early evolution. Ford, Kutscher & Waechter (2002) extended this to the network/graph representation of phylogeny, showing how horizontal edges connect otherwise separate lineages.

Quantitative analyses temper the picture. In modern cellular life, HGT rates are high within domains but comparatively low between domains — archaeal–bacterial exchange exists but is constrained. In eukaryotes, HGT is episodic and lineage-specific. The emerging synthesis (Koonin 2009) posits a deep reticulate phase in pre-LUCA evolution — when the machinery of life was still modular and exchange-friendly — followed by increasing cellular and genomic compartmentalization that progressively channeled evolution onto vertical tracks. The "tree of life" is thus a late-arising structure imposed on an originally fluid genetic commons.

### 7.2 HGT as evolutionary innovation engine

Beyond phylogenetic bookkeeping, HGT is an engine of novelty. By importing complete functional modules, HGT can instantaneously expand an organism's ecological niche — e.g., the acquisition of photosynthesis genes, novel catabolic pathways, or virulence factors. This contrasts with de novo evolution, which must assemble functions stepwise. Horizontal transfer can also supply genetic raw material for subsequent diversification: an imported gene can be duplicated, modified, and co-opted (see §38 on genome evolution). In this sense HGT acts as both a creative and a conservative force — importing solutions while constraining the space of possible outcomes.

### 7.3 HGT and speciation/barriers

HGT frequency itself is an evolving trait. Cells have evolved mechanisms to limit DNA uptake — restriction-modification systems, CRISPR-Cas, competence regulation — suggesting that unrestricted HGT imposes costs (genome disruption, acquisition of parasitic elements, maladaptive gene expression). The balance between permissiveness (for adaptation) and restriction (for genome integrity) may itself be subject to selection, varying with ecology. How much HGT contributes to lineage divergence vs. homogenization remains an open empirical question (McInerney et al. 2011).

## 8. Detecting Historical Horizontal Gene Transfer

### 8.1 Phylogenetic incongruence

The primary signature of HGT is phylogenetic incongruence: a gene tree that conflicts with the organismal (species) tree. Detection proceeds by inferring gene trees and species trees and identifying discordant topologies — e.g., a bacterial gene nested within eukaryotes, or a eukaryotic gene within bacteria. Methods range from simple topological comparison to formal tests (e.g., AU test, Shimodaira–Hasegawa; Shimodaira & Hasegawa 1999) and reconciliation algorithms. Caveats are substantial: incomplete lineage sorting, ancient duplication/loss, and phylogenetic error can produce false positives (Gogarten & Townsend 2005). The strongest cases involve multiple genes or whole operons sharing anomalous phylogenies.

### 8.2 Compositional bias

Horizontally acquired DNA often retains compositional signatures of its donor: distinct GC content, codon usage bias, dinucleotide frequencies, and tetranucleotide patterns relative to the host genome (Garcia-Vallvé, Helgason & Gabriel 2000). These biases decay over evolutionary time as the foreign sequence mutates toward host norms, making compositional methods most effective for detecting recent transfers. Modern tools integrate multiple compositional features (e.g., SIGI-HMM, IslandViewer; Bertels et al. 2017) and machine-learning classifiers trained on known island signatures.

### 8.3 Flanking features and insertion sites

Foreign DNA tends to insert at hotspots — tRNA genes, tmRNA, insertion sequences, direct repeats — and is often flanked by characteristic features: direct repeats at insertion boundaries, target-site duplications, mobile-element genes (transposases, integrases), and anomalous gene density or strand bias. These contextual signals are powerful adjuncts to phylogenetic and compositional evidence.

### 8.4 Ancestral reconstruction and timing

Reconstructing gene presence/absence across a species tree (parsimony or probabilistic models) identifies genes whose distributions require multiple independent origins or losses — signatures of HGT (Gogarten & Townsend 2005). Combined with molecular clock estimates, one can bound the timing of transfers. More sophisticated phylogenomic pipelines integrate incongruence, composition, and gene-tree/species-tree reconciliation into probabilistic HGT-detection frameworks (e.g., ALE, Ranger-DTL; Szöllősi et al. 2015). Each method has characteristic false-positive/false-negative profiles; robust claims of HGT typically require concordance across multiple independent lines of evidence — CONTESTED how often this standard is met in published claims, particularly for ancient or single-gene transfers.

## 9. Synthesis and Open Questions

HGT is now recognized as a permanent, quantifiable feature of genome evolution across all domains of life, with the highest rates in prokaryotes and the deepest evolutionary imprint at the root of the tree. Its mechanisms — transformation, transduction, conjugation, and a growing catalog of alternatives — are well characterized in bacteria and increasingly in archaea and eukaryotes. Mobile genetic elements are the principal vectors, and their modular architecture makes them exceptionally effective agents of rapid adaptation, most consequentially in the global spread of antibiotic resistance.

Open questions remain genuinely open: the relative contribution of HGT vs. vertical inheritance to eukaryotic innovation; the extent of interdomain exchange in natural settings; whether HGT rates are themselves adaptive traits under selection; and how to integrate reticulate events into a coherent phylogenetic framework. As genomic and metagenomic sampling expands — particularly of uncultured archaea and environmental microbes — estimates of HGT's true scope will continue to revise upward. The tree of life, far from being undermined, is being redrawn as a richer structure in which vertical descent provides the scaffold and horizontal exchange supplies the ornamentation — the "tree of life with a web at its base" being an increasingly literal rather than metaphorical description.

## 10. Further Reading

For graduate-level depth, the following reviews and syntheses are recommended: Ochman, Lawrence & Groisman (2000) on mechanisms and adaptive significance; Doolittle (1999) and Koonin (2009) on the tree-vs-web debate; Keeling & Palmer (2008) on eukaryotic HGT; Gogarten & Townsend (2005) on detection methods; Davies & Davies (2010) on resistance dissemination; and McInerney et al. (2011) on the evolutionary consequences of HGT.

## References

Ajon, M., et al. 2011. *Nature* 470: 549–552.
Avery, O.T., MacLeod, C.M., McCarty, M. 1943. *J. Exp. Med.* 79: 137–158.
Andersson, S.G.E., et al. 1998. *Nature* 396: 113–116.
Bertels, F., et al. 2017. *Nucleic Acids Res.* 45: W571–W578.
Clewell, D.B. 2011. *Microbiol. Spectr.* 3: PLAS-0034-2014.
Clewell, D.B., Flannagan, S.E. 1994. In *Mobile DNA II*, ASM Press.
D'Costa, V.M., et al. 2011. *Nature* 477: 457–461.
Davies, J., Davies, D. 2010. *Microbiol. Mol. Biol. Rev.* 74: 417–433.
Dorward, D.W., Gniadkowski, M., Berleman, J.E. 2021. *mBio* 12: e00686-21.
Doolittle, W.F. 1999. *Science* 284: 2124–2128.
Doolittle, W.F. 2000. *Science* 288: 1403.
Dubey, G.P., Ben-Yehuda, S. 2011. *Cell* 144: 590–600.
Erdmann, S., Garrett, R.A. 2008. *Trends Microbiol.* 16: 443–451.
Ford, D., Kutscher, D., Waechter, A. 2002. *PNAS* 99: 13483–13488.
Gelvin, S.B. 2003. *Microbiol. Mol. Biol. Rev.* 67: 16–37.
Gladyshev, E.A., et al. 2008. *Science* 320: 1210–1213.
Gogarten, J.P., Townsend, J.P. 2005. *Mol. Biol. Evol.* 22: 1435–1444.
Gogarten, J.P., Doolittle, W.F., Lawrence, J.G. 2002. *PNAS* 99: 8747–8749.
Griffith, F. 1928. *J. Hyg.* 27: 113–159.
Hahn, J., DiSpirito, A.A., Grossman, A.D. 1994. *J. Bacteriol.* 176: 4834–4842.
Hall, R.M., Collis, C.M. 1995. *Mol. Microbiol.* 15: 593–600.
Henze, K., Raghavaiah, P.C., Gray, M.W. 2005. *PLoS ONE* 10: e0012003.
Hershey, A.D., Chase, M. 1952. *J. Gen. Physiol.* 36: 39–56.
Keeling, P.J. 2010. *Annu. Rev. Microbiol.* 64: 119–138.
Keeling, P.J., Palmer, J.D. 2008. *Nat. Rev. Genet.* 9: 605–618.
Koonin, E.V. 2009. *Biol. Direct* 4: 29.
Koonin, E.V., Krupovic, M. 2015. *Curr. Opin. Microbiol.* 25: 67–77.
Kurland, C.G., Canbäck, B., Berg, O.G. 2003. *Annu. Rev. Genet.* 37: 283–307.
Lang, A.S., Beatty, J.T. 2007. *Nat. Rev. Microbiol.* 5: 817–823.
Lederberg, J., Tatum, E.L. 1946. *J. Bacteriol.* 51: 227–230.
Legendre, M., Baldwin, A.G., MacAllister, I. 2010. *Science* 329: 1617–1619.
Liu, Y.-Y., et al. 2016. *Lancet Infect. Dis.* 16: 161–168.
Loffler, A., et al. — see Ajon et al. 2011.
Lorenz, M.G., Wackernagel, W. 1994. *Microbiol. Rev.* 58: 563–602.
Makarova, K.S., et al. 2015. *Nat. Rev. Microbiol.* 13: 722–736.
Martin, W., Herrmann, R.G. 1998. *Curr. Opin. Genet. Dev.* 8: 812–819.
Mazel, D. 2006. *Nat. Rev. Microbiol.* 4: 608–620.
McInerney, J.O., et al. 2011. *Nat. Rev. Microbiol.* 9: 86–96.
Moran, N.A., Jarvik, T. 2010. *Curr. Opin. Genet. Dev.* 20: 624–629.
Naor, A., Jurkevitch, E. 2013. *Front. Microbiol.* 4: 297.
Ochman, H., Lawrence, J.G., Groisman, E.A. 2000. *Nature* 405: 299–304.
Raffaele, S., et al. 2010. *Science* 330: 1540–1543.
Richards, M., et al. 2003. *J. Mol. Evol.* 57: 133–144.
San Millán, A., MacLean, R.C. 2017. *Curr. Opin. Microbiol.* 38: 20–25.
Shimodaira, H., Hasegawa, M. 1999. *Mol. Biol. Evol.* 16: 1114–1116.
Smith, H.O., King, R.R., Hawn, C.L. 1995. *Mol. Microbiol.* 16: 655–664.
Szöllősi, G.J., et al. 2015. *Bioinformatics* 31: i39–i47.
Timmis, J.N., et al. 2004. *Nat. Rev. Genet.* 5: 123–135.
Trombe, M.-C. 2008. *J. Mol. Microbiol. Biotechnol.* 14: 215–224.
Waldor, M.K. 2003. *Annu. Rev. Microbiol.* 57: 677–702.
Woese, C.R. 1998. *PNAS* 95: 6854–6859.
Wright, G.D. 2010. *Curr. Opin. Microbiol.* 13: 416–421.
Zambryski, P., et al. 1983. *Cell* 32: 1033–1043.
Zinder, N.D., Lederberg, J. 1952. *J. Bacteriol.* 64: 679–699.
