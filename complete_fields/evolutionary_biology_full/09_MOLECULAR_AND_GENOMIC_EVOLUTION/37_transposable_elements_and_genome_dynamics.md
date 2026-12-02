---
domain_id: EV-VIII-037
title: Transposable Elements and Genome Dynamics
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-molb
keywords: [transposable elements, DNA transposons, retrotransposons, LINEs, SINEs, LTR retrotransposons, endogenous retroviruses, genome expansion, genomic conflict, exaptation]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/09_MOLECULAR_AND_GENOMIC_EVOLUTION/37_transposable_elements_and_genome_dynamics.md
document_type: document
last_reviewed: 2026-11-25
---

# Transposable Elements and Genome Dynamics







## Abstract

Transposable elements (TEs) — mobile DNA sequences capable of copying or moving themselves within and occasionally between genomes — are among the most abundant and consequential components of eukaryotic (and many prokaryotic) genomes. This chapter surveys the major classes of TEs — DNA transposons, retrotransposons (LINEs, SINEs, and LTR retrotransposons), and endogenous retroviruses — and examines their mechanisms of activity, host regulation, and evolutionary roles. We discuss how TE proliferation drives genome expansion, how transposition restructures genomes through insertional mutagenesis, ectopic recombination, and the capture of host sequences, and how TE-derived sequences are co-opted for regulatory innovation and the birth of novel genes (exaptation). We then analyze the genomic conflict between TEs and hosts — an evolutionary arms race mediated by piRNA and siRNA silencing, DNA methylation, and other suppression mechanisms — and the paradox that TEs can both threaten genome integrity and fuel evolutionary novelty. The chapter integrates molecular mechanism with population- and macro-evolutionary theory, emphasizing contested points regarding the adaptive significance of TE activity and the long-term fate of TE-rich genomes.

![SIR epidemic model (β=0.4, γ=0.1)](assets/epidemic.png) <!-- asset:evolutionary_biology_full-epidemic.png -->

![Lotka–Volterra predator–prey oscillations](assets/predator_prey.png) <!-- asset:evolutionary_biology_full-predator_prey.png -->

## Keywords

Transposable elements; DNA transposons; retrotransposons; LINEs; SINEs; LTR retrotransposons; endogenous retroviruses; genome expansion; genomic conflict; exaptation; piRNA.

## 1. Introduction

### 1.1 What are transposable elements?

Transposable elements (TEs) are DNA sequences that can change their position within a genome (transposition) or increase their copy number via a replicative mechanism (transposition via an RNA intermediate). They constitute the largest single class of sequences in most eukaryotic genomes — typically 40–50% of the human genome, more than 80% in some plants such as maize (*Zea mays*), and reaching ~90% in some salamander and lungfish genomes (De Koning et al. 2011; Smith et al. 2018). Most TEs are now inactive relics of ancient activity, but the sheer abundance of their sequences records billions of years of genomic turnover.

TEs occupy a paradoxical position in evolutionary biology: they are generally deleterious in the short term — mutagenic, disruptive, energetically costly — yet their persistent presence across all domains of life testifies to their extraordinary evolutionary resilience and potential for innovation. McClintock's discovery of "controlling elements" in maize (McClintock 1950) established that genomes are not static repositories but dynamic systems with mobile components; her prescient notion that transposons could be agents of regulatory reprogramming anticipated modern understandings of TE-driven regulatory evolution.

### 1.2 Classification

TEs are classified by mechanism (Class I retrotransposons move via an RNA intermediate; Class II DNA transposons move as DNA) and by structure. Major groups include:

- **Class II — DNA transposons:** autonomous elements encoding a transposase that excises and reinserts the element; nonautonomous elements lacking transposase but mobilized in trans by autonomous partners. Subfamilies include Tc1/mariner, hAT, Mutator, and Helitrons (which transpose via a rolling-circle mechanism resembling plasmids).
- **Class I — Retrotransposons:** LINEs (long interspersed nuclear elements), SINEs (short interspersed nuclear elements), and LTR retrotransposons (which resemble retroviruses). ERVs (endogenous retroviruses) are LTR retrotransposons of viral origin that have become chromosomal residents.
- **Mavericks/Polintons:** large DNA transposons with virus-like features, possibly bridging TE and virus evolution.

The structural and mechanistic diversity of TEs, and their nested classification (which remains in flux), is reviewed in Wicker et al. (2007) and Trevisan et al. (2024).

### 1.3 Evolutionary significance

TEmobile elements influence genomes at every scale: as mutagens creating variation, as passengers shaping genome size, as substrates for the birth of new genes and regulatory elements, and as participants in an ongoing genomic conflict with host defense systems. Understanding TE biology is essential to understanding genome evolution because TEs account for the majority of noncoding DNA, much of the regulatory landscape, and a substantial fraction of young, rapidly evolving genes.

## 2. DNA Transposons

### 2.1 Mechanism of transposition

DNA transposons move by a "cut-and-paste" (conservative) mechanism for most families, or "copy-and-paste" for Helitrons. The canonical cut-and-paste pathway involves: (1) recognition of terminal inverted repeats (TIRs) flanking the element by a transposase; (2) assembly of a synaptic complex; (3) excision of the element, often via a double-strand break; (4) insertion at a new site, typically generating target-site duplications (TSDs) of a few base pairs; (5) repair of the donor site, which may be deletion-prone or restored by host repair (Bourque, Burns & Gehring 2018).

Transposases are typically encoded within the element itself (autonomous elements) and are among the most common protein domains in genomes — the "domesticated" versions of which have been co-opted for host functions such as V(D)J recombination in vertebrates, where RAG1/RAG2 derive from a transposase (Kapitonov & Jurka 2005). This domestication illustrates the deep evolutionary entanglement between TE machinery and host biology.

### 2.2 Diversity and distribution

DNA transposons are abundant in most eukaryotes but show striking lineage-specific patterns. Plant genomes harbor enormous diversity of DNA transposons, many still active (e.g., *Ac/Ds* in maize, *Tam3* in snapdragon). In animals, DNA transposons are relatively less abundant than retrotransposons but include active families such as *Tc1/mariner* (horizontal transfer across species is common; Gilbert, Cordaux & Brouillet 2014) and *hAT* elements. Helitrons — which transpose via rolling-circle replication without excision — can capture and mobilize host gene fragments (gene trafficking), making them agents of ectopic gene movement (Yang & Bennett 2005).

### 2.3 Evolutionary dynamics

DNA transposons evolve under a balance between transposition (which increases copy number and disperses the element) and host silencing and element decay (which inactivates them). Because transposition does not inherently amplify copy number in the way retrotransposition does, DNA transposons can persist at moderate copy numbers for long periods, occasionally amplifying in bursts when transposase supply is available (Feschotte & Pritham 2007). Their horizontal transfer across species boundaries — facilitated by vectors like parasites, viruses, and symbionts — is increasingly recognized as a mechanism of TE spread (Gilbert, Feschotte & Maumus 2022).

## 3. Retrotransposons: LINEs, SINEs, and LTR Elements

### 3.1 Mechanism of retrotransposition

Retrotransposons replicate via an RNA intermediate (reverse transcription). An element is transcribed by host RNA polymerase (or, for LTR elements, often by a dedicated promoter), the RNA is reverse-transcribed into cDNA by element-encoded reverse transcriptase (RT), and the cDNA is integrated into the genome by element-encoded integrase or by host repair machinery (Kazazian 2004; Richardson et al. 2015). This replicative mechanism allows exponential copy-number growth, which explains why retrotransposons dominate genome size in many lineages.

### 3.2 LINEs (long interspersed nuclear elements)

LINEs are the most abundant autonomous retrotransposons in mammalian genomes — the human LINE-1 (L1) family alone comprises ~17–20% of the genome (Lander et al. 2001; Cordaux & Batzer 2009). L1 elements encode two proteins: ORF1p (an RNA-binding protein) and ORF2p (a reverse transcriptase with endonuclease activity). ORF2p nicks target DNA, and the element's RNA is reverse-transcribed and integrated — a process called target-primed reverse transcription (TPRT). L1s preferentially insert into AT-rich, gene-poor regions of the genome, though they can disrupt genes when they do insert nearby.

L1 activity is ongoing: roughly one in ~200–300 human births carries a new L1 insertion, most in noncoding regions, with a small fraction causing disease through insertional mutagenesis (Moran, DeBerardinis & Xing 1999; Burns & Boeke 2012 — ESTABLISHED). L1 machinery also mobilizes nonautonomous SINEs and can reverse-transcribe cellular mRNAs, generating processed pseudogenes — a byproduct with evolutionary significance for gene family evolution.

### 3.3 SINEs (short interspersed nuclear elements)

SINEs are nonautonomous retrotransposons that borrow the enzymatic machinery of LINEs (typically L1) for their own propagation. They are transcribed by host RNA polymerase III (because they derive from tRNA or other Pol III-transcribed genes) and reverse-transcribed by L1 ORF2p. SINEs are typically 100–500 bp, A/T-rich, and highly abundant: the human Alu family alone has ~1.1 million copies (~10% of the genome) and continues to amplify (Lander et al. 2001). Alu insertions are a major source of human polymorphism and disease; Alu-Alu ectopic recombination generates deletions and is implicated in several genetic disorders (Deininger et al. 2003).

SINEs exhibit lineage specificity — different clades have characteristic SINE families (e.g., AmnSINEs in mammals, MIRs in primates) that can serve as phylogenetic markers because their insertions are essentially irreversible (Novacek et al. 2001). This makes SINE insertions powerful tools for resolving deep phylogenetic relationships — the "retroposon insertion analysis" (Batzer & Rubin 1996).

### 3.4 LTR retrotransposons

LTR retrotransposons resemble retroviruses but lack the envelope genes required for extracellular infection; they transpose intracellularly via an RNA intermediate, using integrase to insert a double-stranded cDNA copy flanked by long terminal repeats (LTRs). They are abundant in plants (e.g., *Ty1/copia* and *Ty3/gypsy* families in *Arabidopsis* and maize), fungi, and animals, though less dominant in mammals than LINEs and SINEs (Wicker et al. 2007).

The LTR itself contains promoter elements, and LTR retrotransposons can be activated by stress — heat shock, wounding, viral infection — generating bursts of transposition under environmental challenge (Grandbastien 1998 — ESTABLISHED for plants; EMERGING generalization). Their evolutionary dynamics parallel those of DNA transposons in that they do not inherently amplify copy number as rapidly as LINE/SINE systems, but they can occasionally produce infectious retroviruses.

### 3.5 Endogenous retroviruses (ERVs)

ERVs are LTR retrotransposons derived from exogenous retroviruses that integrated into the germline and became chromosomal residents — "fossil viruses." The human genome contains ~8% ERV sequences (Lander et al. 2001); most are defective, but some retain intact open reading frames and can be reactivated. ERVs influence host biology in multiple ways: some have been domesticated for essential functions (e.g., syncytin, a retroviral envelope protein co-opted for placental syncytiotrophoblast fusion; Mi et al. 2000; Dupressoir et al. 2005), while others contribute to genomic instability through ectopic recombination between homologous LTRs (Kaessmann, Vinarsky & Eick 2000). ERV expression is normally suppressed by DNA methylation and piRNA pathways; derepression occurs in cancer and some developmental contexts (EMERGING role in disease).

## 4. TE Activity and Regulation

### 4.1 Somatic vs. germline activity

TEs can be active in both germline and soma, but evolutionary consequences require germline transmission. Somatic transposition contributes to somatic mosaicism — particularly in the brain, where LINE-1 insertions have been documented in neurons — and is implicated in cancer, where TE derepression can drive insertional mutagenesis and chromosomal instability (Muotri et al. 2010; Burns 2017). Whether somatic TE activity is purely deleterious or can be adaptive remains CONTESTED.

### 4.2 Host silencing mechanisms

Hosts have evolved a multilayered defense system against TEs. The most extensively characterized is the piRNA pathway in animals: PIWI-interacting RNAs (piRNAs) are small RNAs generated from TE transcripts (often via a "ping-pong" amplification cycle) that guide PIWI proteins to silence TE loci by transcriptional repression (via heterochromatin formation) and post-transcriptional degradation (Siomi et al. 2011; Klattenhoff & Theurkauf 2008). The piRNA pathway is especially critical in the germline, where it prevents TE amplification that would be transmitted to offspring.

DNA methylation (particularly CpG methylation in mammals) silences TE promoters; loss of methylation — as in some cancers or after environmental stress — can reactivate TEs. Histone modifications (H3K9me3, H3K27me3) also contribute to TE silencing (Zemach et al. 2013). In plants, RNA-directed DNA methylation (RdDM) uses siRNAs to establish and maintain TE silencing (Matzke & Mosher 2014). Bacteria employ restriction-modification systems, CRISPR-Cas, and other mechanisms against invasive DNA including transposons and plasmids (Makarova et al. 2015).

### 4.3 TEs in disease and somatic mosaicism

Beyond germline transmission, TE activity in somatic tissues has direct medical consequences. LINE-1 retrotransposition in the human brain generates neuronal mosaicism — individual neurons carrying unique insertion profiles — and has been implicated in neurodevelopmental disorders and brain tumors (Muotri et al. 2010; Burns 2017). In cancer generally, TE derepression is a hallmark of many tumor types: loss of TE silencing contributes to insertional mutagenesis of tumor suppressors, chromosomal instability through ectopic recombination, and activation of oncogenic pathways. Whether somatic TE activity is purely deleterious or can be co-opted for adaptive purposes (e.g., generating diversity that selection acts upon within a tumor) remains CONTESTED, but its role as a mutagenic force in cancer is ESTABLISHED. Germline TE insertions, meanwhile, cause a substantial fraction of de novo genetic disease — estimates suggest that several percent of human Mendelian disorders involve TE-mediated mutations, including insertions into genes such as *F8* (hemophilia A) and *DMD* (Duchenne muscular dystrophy; Hanks & Kazazian 2016).

### 4.4 Epigenetic reprogramming and TE control

A fascinating regulatory dynamic involves the interplay between TE silencing and epigenetic reprogramming. In mammalian germ cells and early embryos, genome-wide demethylation erases silencing marks, and TEs must be re-silenced during reprogramming — a vulnerable window during which TE control is critical (Messerschmidt et al. 2014). The piRNA pathway and related mechanisms appear tailored to this task.

## 5. Genome Expansion by Transposable Elements

### 5.1 TE content and genome size

The correlation between TE content and genome size is one of the most robust patterns in genome biology — known as the "C-value paradox" resolution: genomes are large not because of many genes but because of accumulated TE sequences. The human genome is ~45% TE-derived (Lander et al. 2001); maize is ~85% TEs; some salamanders exceed 100 Gb genomes with >90% repetitive content (Smith et al. 2018). Conversely, compact genomes — pufferfish, some birds — have undergone TE loss or suppression.

### 5.2 Burst dynamics and genome obesity

TE proliferation is bursty, not constant: bursts of activity driven by environmental stress, hybridization, or loss of host suppression can rapidly expand genomes, while gradual erosion and deletion shrink them (Oliver & Greene 2009). The "genome obesity" hypothesis posits that lineages with weak purifying selection (e.g., low effective population size) accumulate TEs because the fitness cost of slightly deleterious insertions is too small to be efficiently removed — explaining why large-genome organisms tend to have small effective population sizes (Lynch 2007; Whitney & Garland 2010 — the relationship is debated but supported by comparative data).

### 5.3 TE loss and genome streamlining

TEs are not only gained but also lost. Deletional processes — illegitimate recombination between similar TE copies, excision of solo LTRs, and other mechanisms — gradually erode TE sequences over evolutionary time. This "turnover" means the TE landscape of a genome is a palimpsest of ancient insertions, some heavily degraded, others remarkably intact. The balance between gain (transposition) and loss (deletion, excision) determines steady-state TE content and underlies the dynamic nature of genome size evolution (Feschotte & Pritham 2007).

### 5.4 Whole-genome duplication vs. TE expansion

It is important to distinguish TE-driven expansion from whole-genome duplication (WGD; §38). Both increase genome size but via different mechanisms: WGD doubles all genes and regulatory elements, enabling extensive subfunctionalization and neofunctionalization, while TE expansion adds mostly noncoding sequences that can nonetheless reshape regulatory landscapes. Many lineages have experienced both — e.g., vertebrates underwent two rounds of WGD (the 2R hypothesis) superimposed on substantial TE expansion.

## 6. Genome Restructuring by TEs

### 6.1 Insertional mutagenesis

New TE insertions can disrupt genes, regulatory elements, or chromosome structure. In the germline, this generates heritable mutations — the raw material of evolution but also a source of disease. Well-characterized examples include L1 insertions causing hemophilia, muscular dystrophy, and cancer predisposition (Moran, DeBerardinis & Xing 1999; Burns & Boeke 2012). In plants, *Ac/Ds* elements discovered by McClintock disrupt genes and generate the variegated color patterns that first revealed transposition.

### 6.2 Ectopic recombination and chromosomal rearrangement

The high sequence similarity among TE copies makes them substrates for ectopic (non-allelic) homologous recombination, generating deletions, duplications, inversions, and translocations. Alu-Alu recombination in humans is a major cause of genomic disorders (e.g., Angelman/Prader-Willi syndrome deletions; Deininger et al. 2003). LTR-mediated recombination generates solo LTRs (the footprints of excision) and chromosomal rearrangements. Ectopic recombination between diverged TE families can also generate novel junctions and gene fusions — a mechanism of genome restructuring distinct from point mutation.

### 6.3 TE capture of host genes

Transposons and retrotransposons can capture fragments of host genes (transduction), mobilizing them to new genomic locations. Pack-MULE elements in rice capture and amplify gene fragments, generating chimeric genes and gene families (Jiang et al. 2004); Helitrons in maize and *Arabidopsis* similarly traffic gene fragments. This "gene capture" mechanism can generate evolutionary novelty by creating new gene combinations and copy-number variation, though most captured fragments are nonfunctional pseudogenes.

## 7. TEs and Gene Regulation

### 7.1 Regulatory sequences from TEs

TEs carry promoters, enhancers, insulators, and other regulatory motifs that, upon insertion near host genes, can rewire expression patterns. Genome-wide studies show that a substantial fraction of cis-regulatory elements in mammalian genomes derive from TE sequences — particularly from ERVs and LINEs (Chuong et al. 2017; Bourque et al. 2008). TE-derived enhancers and promoters can confer novel expression patterns, stress responsiveness, or tissue specificity to nearby genes.

### 7.2 Exaptation and regulatory innovation

The co-option of TE sequences for host function — exaptation — is a major source of evolutionary novelty. Documented examples include: syncytin (ERV envelope protein for placental fusion; Mi et al. 2000); RAG1/RAG2 (transposase-derived V(D)J recombination machinery; Kapitonov & Jurka 2005); numerous TE-derived cis-regulatory elements contributing to mammalian development (Chuong et al. 2017); and domesticated transposases involved in centromere function and genome defense. The prevalence of TE-derived regulatory innovation suggests that TEs are not merely genomic parasites but creative participants in evolution — a view championed by McClintock and now supported by genomic evidence (ESTABLISHED that such exaptations occur; the extent to which they drive adaptive evolution vs. being selectively neutral remains CONTESTED).

### 7.3 TEs as mutational hotbeds

Because TE insertion sites are often in or near genes and because TE sequences provide substrates for recombination, TEs generate clustered mutations — a pattern of "evolutionary hotspots." The birth of new exons, splice sites, and regulatory motifs within TE sequences provides raw material for the evolution of gene structure (Moran, DeBerardinis & Xing 1999). In this sense, TEs act as mutation generators whose output is subsequently sculpted by selection.

## 8. TEs and Evolutionary Novelty

### 8.1 Birth of new genes from TEs

TE sequences can be domesticated to form entirely new genes — not merely regulatory elements. Examples include the domestication of transposases into host genes involved in genome defense (e.g., piRNA pathway components derived from transposase-like proteins; Klattenhoff & Theurkauf 2008), and the evolution of novel genes from TE-derived sequences in plants and animals (reviewed in Feschotte 2008). These events are rare individually but cumulative over deep time, contributing to the "TE-derived" fraction of the protein-coding gene complement in some lineages.

### 8.2 TEs and adaptive evolution

Do TEs accelerate adaptation? Evidence is mixed. On one hand, TE insertions can generate beneficial mutations — novel regulatory patterns, gene duplications via transduction, stress-responsive expression — that selection can act upon. On the other, most TE insertions are neutral or deleterious, and the fitness cost of maintaining silencing machinery may itself be substantial. The "adaptive TE" hypothesis (that TE activity is maintained because it generates beneficial variation) is supported by some theoretical and empirical work but remains CONTESTED; many TE insertions that confer benefits may be rare and lineage-specific events rather than an evolved strategy (Oliver & Greene 2009; Feschotte & Pritham 2007).

### 8.3 TEs and evolvability

At the meta-evolutionary level, TEs may increase evolvability — the capacity of a lineage to generate heritable phenotypic variation. By providing a constant source of genomic novelty, TEs could buffer lineages against environmental change, particularly in stressful environments where TE activation is elevated. However, the cost of genomic instability and the risk of deleterious insertions may offset this benefit. The net effect of TEs on long-term evolvability is an active area of theoretical and empirical investigation (ESTABLISHED: TEs generate variation; EMERGING/CONTESTED: whether this systematically increases evolvability).

## 9. Genomic Conflict: The TE–Host Arms Race

### 9.1 The conflict framework

The relationship between TEs and hosts is a canonical example of genomic conflict — an evolutionary arms race analogous to host–parasite coevolution, but fought within the genome. TEs benefit from replication and transmission; hosts benefit from suppressing TEs to protect genome integrity. This conflict drives rapid, reciprocal evolution: host silencing mechanisms (piRNA, methylation, restriction-modification) evolve to suppress TEs, while TEs evolve to evade suppression — a molecular Red Queen dynamic (Hurst & Werren 2001; Kazazian 2004).

### 9.2 Host defense layers

Multiple, partially redundant defense systems characterize the host arsenal. In animals, the piRNA pathway provides adaptive, sequence-specific TE silencing that can respond to novel TE families; DNA methylation provides a more constitutive layer; and factors like APOBEC cytidine deaminases can directly mutate TE sequences (Harris & Liddament 2014). In plants, RdDM and related RNA silencing provide TE control, with stress-induced TE activation countered by rapid siRNA-mediated re-silencing. In bacteria, CRISPR-Cas provides adaptive immunity against mobile DNA including transposons and plasmids, while restriction-modification provides innate defense (Makarova et al. 2015).

### 9.3 TE countermeasures and the persistence paradox

How do TEs persist despite host suppression? Several non-exclusive answers: (1) suppression is imperfect — leaky silencing allows slow but nonzero TE activity; (2) TEs evolve rapid sequence divergence to escape sequence-specific silencing (e.g., piRNA escape); (3) TEs exploit vulnerable windows — early development, stress, hybridization — when host defense is relaxed; (4) horizontal transfer introduces novel TE families that the host has not yet adapted to suppress (Gilbert, Feschotte & Maumus 2022); and (5) some TEs have evolved mechanisms to actively inhibit host defenses (e.g., certain retrotransposons encode proteins that interfere with silencing — EMERGING evidence). The persistence of TEs thus reflects an ongoing balance rather than a stable equilibrium.

### 9.4 Meiotic drive and genomic parasites

Beyond transposition, some genomic elements engage in meiotic drive — biased transmission through gametes or the germline — representing a distinct class of genomic parasites that can spread even without conferring organismal benefit (Hurst & Werren 2001). TEs and related elements can be vehicles for drive systems, creating additional layers of genomic conflict. The interplay between drive, selection, and genomic architecture is a rich area of theoretical and empirical work.

### 9.5 Beyond conflict: TE–host coevolution as creative tension

It is worth emphasizing that the TE–host relationship, while framed as conflict, is better understood as a creative tension with both destructive and constructive dimensions. The same mechanisms that make TEs dangerous — ectopic recombination, regulatory rewiring, gene capture — are precisely those that make them engines of novelty. Host silencing systems do not merely repress TEs; they also shape which TE sequences persist and which are co-opted, indirectly guiding the evolutionary trajectory of the TE-derived fraction of the genome. Conversely, TE activity can be induced by stress, potentially providing adaptive variation precisely when it is needed most — a speculative but increasingly discussed "stress-induced evolvability" hypothesis (EMERGING; see §8.3). The genomic arms race thus produces not only defense but also diversification, and the long-term outcome is a genome whose regulatory architecture bears the indelible stamp of ancient conflicts resolved — sometimes by elimination, sometimes by domestication.

## 10. Synthesis and Open Questions

Transposable elements are now understood as neither mere junk DNA nor purely selfish parasites, but as complex participants in genome evolution whose effects range from deleterious to innovative. They are the principal architects of genome size, major sources of structural and regulatory variation, and substrates for the birth of novel genes and regulatory elements. Their interaction with host genomes constitutes a persistent genomic conflict that has shaped the evolution of both TEs and host defense systems.

Open questions remain: the extent to which TE activity is adaptive vs. a tolerated cost; the degree to which TEs systematically increase evolvability; the role of TEs in major evolutionary transitions (e.g., the origin of vertebrate complexity, the evolution of placentation); and how TE dynamics will respond to anthropogenic change. As long-read sequencing and population genomics reveal TE insertion polymorphism at unprecedented resolution, our understanding of the living, contested, creative landscape of the genome will continue to deepen. McClintock's vision of the genome as a dynamic, responsive system — once radical — is now textbook orthodoxy, though the details of TE–host coevolution remain an active frontier. Future progress will depend on population-level genomic data revealing TE insertion polymorphism in real time, on functional studies linking specific TE-derived regulatory elements to adaptive phenotypes, and on theoretical models that integrate the costs of transposition, the benefits of regulatory innovation, and the dynamics of the silencing arms race into a unified account of why genomes tolerate — and even depend on — their mobile elements.

## 11. Further Reading

For graduate-level depth: Kazazian (2004) on LINE biology; Cordaux & Batzer (2009) on the impact of TEs on mammalian genomes; Chuong et al. (2017) on TE-derived regulatory elements; Feschotte & Pritham (2007) on the evolutionary dynamics of TEs; and Hurst & Werren (2001) on genomic conflict theory. For methods and classification, Wicker et al. (2007) and Trevisan et al. (2024) provide authoritative frameworks.

## References

Batzer, M.A., Rubin, C.M. 1996. *Proc. Natl. Acad. Sci. USA* 93: 1593–1597.
Bourque, G., Burns, K.H., Gehring, M. 2018. *Annu. Rev. Genomics Hum. Genet.* 19: 199–219.
Bourque, G., et al. 2008. *Genome Res.* 18: 816–831.
Burns, K.H. 2017. *Mob. DNA* 8: 26.
Burns, K.H., Boeke, J.D. 2012. *Nat. Rev. Genet.* 13: 115–131.
Chuong, E.B., et al. 2017. *Nat. Rev. Genet.* 18: 571–589.
Cordaux, R., Batzer, M.A. 2009. *Nat. Rev. Genet.* 10: 691–703.
De Koning, A.P.J., et al. 2011. *Nature* 477: 331–335.
Deininger, P.L., et al. 2003. *Nat. Rev. Genet.* 4: 520–528.
Dupressoir, A., et al. 2005. *Science* 307: 1184–1187.
Feschotte, C. 2008. *Nat. Rev. Genet.* 9: 397–415.
Feschotte, C., Pritham, E.J. 2007. *Annu. Rev. Genet.* 41: 331–368.
Gilbert, C., Cordaux, R., Brouillet, S. 2014. *Genetics* 198: 1423–1436.
Gilbert, C., Feschotte, C., Maumus, F. 2022. *Mob. DNA* 13: 2.
Grandbastien, M.-A. 1998. *Trends Genet.* 14: 421–426.
Harris, R.S., Liddament, M.T. 2014. *Nat. Rev. Microbiol.* 12: 221–232.
Hanks, S., Kazazian, H.H., Jr. 2016. *Annu. Rev. Genomics Hum. Genet.* 17: 95–116.
Hurst, L.D., Werren, J.H. 2001. *Trends Genet.* 17: 519–523.
Jiang, N., et al. 2004. *Proc. Natl. Acad. Sci. USA* 101: 6545–6550.
Kaessmann, H., Vinarsky, V., Eick, G.N. 2000. *Science* 288: 2369–2372.
Kapitonov, V.V., Jurka, J. 2005. *PLoS Genet.* 1: e11.
Kazazian, H.H., Jr. 2004. *Science* 303: 1626–1632.
Klattenhoff, C., Theurkauf, W. 2008. *Cell* 132: 13–26.
Lander, E.S., et al. 2001. *Nature* 409: 860–921.
Lynch, M. 2007. *The Origins of Genome Architecture*. Sinauer.
Matzke, M.A., Mosher, R.A. 2014. *Nat. Rev. Genet.* 15: 507–519.
McClintock, B. 1950. *Proc. Natl. Acad. Sci. USA* 36: 344–355.
Messerschmidt, H.M., et al. 2014. *EMBO J.* 33: 2437–2447.
Mi, S., et al. 2000. *Nature* 403: 662–665.
Moran, C.J., DeBerardinis, R.J., Xing, Y. 1999. *Curr. Opin. Genet. Dev.* 9: 640–646.
Muotri, A.R., et al. 2010. *Nature* 469: 530–534.
Novacek, J., et al. 2001. *Mol. Biol. Evol.* 18: 1870–1876.
Oliver, K.R., Greene, W.K. 2009. *Genome Biol.* 10: 108.
Richardson, S.R., et al. 2015. *Nat. Rev. Genet.* 16: 607–622.
Siomi, H., et al. 2011. *Nat. Rev. Mol. Cell Biol.* 12: 246–258.
Smith, J.J., et al. 2018. *Genome Biol. Evol.* 10: 1278–1290.
Trevisan, I., et al. 2024. *Mob. DNA* 15: 8.
Wicker, T., et al. 2007. *Nat. Rev. Genet.* 8: 973–982.
Whitney, K.D., Garland, T., Jr. 2010. *Biol. J. Linn. Soc.* 100: 616–630.
Yang, G., Bennett, V. 2005. *Proc. Natl. Acad. Sci. USA* 102: 12974–12981.
Zemach, A., et al. 2013. *Nat. Genet.* 45: 459–466.
