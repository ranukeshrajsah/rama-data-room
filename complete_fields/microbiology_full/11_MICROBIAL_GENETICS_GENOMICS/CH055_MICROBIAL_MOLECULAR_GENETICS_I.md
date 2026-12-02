---
domain_id: MMC-11-055
title: Microbial Molecular Genetics I — Genome Organization, Replication, Repair, Transcription, and Translation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p9-11
keywords: [bacterial chromosome, genome organization, replication, oriC, DnaA, replisome, DNA repair, mismatch repair, SOS response, transcription, sigma factor, operon, translation, ribosome, tRNA, genetic code]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/11_MICROBIAL_GENETICS_GENOMICS/CH055_MICROBIAL_MOLECULAR_GENETICS_I.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Microbial Molecular Genetics I — Genome Organization, Replication, Repair, Transcription, and Translation

## Abstract

Microbial molecular genetics is the study of how genetic information is stored, replicated, repaired, expressed, and inherited in microorganisms. This chapter covers the organization of bacterial and archaeal genomes (chromosome, plasmids, operons, nucleoid structure); the molecular machinery of DNA replication (initiator proteins, replisome, leading and lagging strands, termination); DNA repair systems (mismatch repair, base excision, nucleotide excision, homologous recombination, SOS response); transcription (sigma factors, promoters, operons, attenuation, terminators); and translation (ribosomes, tRNA, genetic code, initiation, elongation, termination). These mechanisms are the foundation of all genetic variation, evolution, and biotechnology in microbes. [ESTABLISHED]

## Keywords

Bacterial chromosome; genome organization; replication; oriC; DnaA; replisome; DNA repair; mismatch repair; SOS response; transcription; sigma factor; operon; translation; ribosome; tRNA; genetic code; gene expression.

## 1. Genome Organization in Prokaryotes

Bacterial genomes are typically a single circular chromosome of 0.1–13 Mb (most ~2–5 Mb) plus plasmids, phages, and mobile elements [ESTABLISHED]. Key features:

- **Chromosome:** a single circular dsDNA molecule (rarely linear, e.g., *Borrelia*, *Streptomyces*); organized into topologically associated domains; supercoiled by DNA gyrase (topoisomerase II) and topoisomerase I/IV [ESTABLISHED].
- **Nucleoid:** the chromosome is not membrane-bound but is highly organized — super-resolution microscopy shows domains, transcription-coupled organization, and spatial segregation of origin and terminus [EMERGING].
- **Plasmids:** extrachromosomal circular or linear DNA elements (1 kb–2 Mb) that replicate independently; carry accessory genes (antibiotic resistance, virulence, catabolic pathways); classified by incompatibility groups [ESTABLISHED].
- **Operons:** clusters of genes transcribed as a single mRNA under one promoter — the lac operon (lactose utilization), trp operon (tryptophan biosynthesis), and many others; operons enable coordinated regulation of metabolic pathways [ESTABLISHED].
- **Gene density:** bacterial genes are densely packed (~85–90% coding), with few introns and minimal intergenic regions; overlapping genes and antisense transcripts are common [ESTABLISHED].
- **Archaeal genomes:** typically smaller and simpler than bacterial; some are linear; have histone-like proteins and eukaryotic-like transcription machinery [ESTABLISHED].

The genome is the target of horizontal gene transfer (see CH056), mobile genetic elements, and the evolution of antibiotic resistance — making genome organization central to microbial genetics [ESTABLISHED].

## 2. DNA Replication

Bacterial DNA replication is a highly coordinated process [ESTABLISHED]:

### 2.1 Initiation

Replication begins at **oriC**, a ~245-bp region containing DnaA boxes; **DnaA-ATP** binds oriC and unwinds it, recruiting **DnaC** (helicase loader) and **DnaB** (replicative helicase) [ESTABLISHED]. In *E. coli*, initiation is tied to cell size and growth rate via the **initiation mass** concept — cells initiate replication when they reach a critical mass, resulting in multifork replication (multiple replication forks) in fast-growing cells [ESTABLISHED]. Other bacteria use different initiator proteins (e.g., DnaA homologs in archaea) but the principle is conserved [ESTABLISHED].

### 2.2 Elongation

The **replisome** — a ~1-MDa machine — coordinates leading and lagging strand synthesis [ESTABLISHED]:

- **Leading strand:** synthesized continuously by DNA polymerase III (Pol III) at ~1,000 nt/s in *E. coli* [ESTABLISHED].
- **Lagging strand:** synthesized discontinuously as Okazaki fragments (~1–2 kb) by Pol III, primed by DnaG primase [ESTABLISHED].
- **Clamp loader:** the β-clamp (DnaN) encircles DNA and tethers Pol III for processivity; loaded by the γ-complex (DnaX, DnaQ, DnaL, HolA, HolB) [ESTABLISHED].
- **Unwinding:** DnaB helicase unwinds DNA; single-strand binding protein (SSB) stabilizes ssDNA; topoisomerases relieve supercoiling [ESTABLISHED].

### 2.3 Termination

Replication terminates at **ter** sites where Tus protein (in *E. coli*) blocks fork progression; chromosome dimerization is resolved by XerCD recombination at dif sites [ESTABLISHED]. In fast-growing cells, replication can complete before division, producing multifork chromosomes [ESTABLISHED].

## 3. DNA Repair

DNA is constantly damaged by radiation, chemicals, and endogenous ROS; repair systems are essential for genome stability [ESTABLISHED]:

- **Mismatch repair (MMR):** MutS recognizes mismatches, MutL/MutH excise the incorrect strand, and the gap is resynthesized; defects cause hypermutation and cancer predisposition in eukaryotes [ESTABLISHED].
- **Base excision repair (BER):** glycosylases remove damaged bases (uracil, oxidized bases), AP endonuclease cuts the backbone, and DNA polymerase I fills the gap [ESTABLISHED].
- **Nucleotide excision repair (NER):** removes bulky lesions (thymine dimers, adducts) by excising a ~12-nt oligonucleotide and resynthesizing [ESTABLISHED].
- **Homologous recombination (HR):** RecA-mediated strand invasion repairs double-strand breaks using a homologous template; essential for DSB repair and transformation [ESTABLISHED].
- **Non-homologous end joining (NHEJ):** joins broken DNA ends without a template; less accurate but faster; present in some bacteria and archaea [ESTABLISHED].
- **SOS response:** DNA damage activates RecA, which promotes LexA autocleavage, derepressing ~40 repair genes including error-prone polymerases (Pol IV, Pol V) that perform translesion synthesis — increasing mutagenesis at the cost of fidelity [ESTABLISHED].

Repair systems are both protective and mutagenic — they prevent lethal damage but also generate the mutations that drive evolution; the balance between fidelity and adaptability is a fundamental evolutionary trade-off [ESTABLISHED].

## 4. Transcription

Transcription converts DNA to RNA and is the first step of gene expression [ESTABLISHED]:

### 4.1 Bacterial transcription

Bacteria have a single RNA polymerase (RNAP) with a core enzyme (α₂ββ'ω) and a dissociable σ factor that confers promoter specificity [ESTABLISHED]. Major σ factors include:

- **σ⁷⁰ (RpoD):** the housekeeping σ factor recognizing −10 (TATAAT) and −35 (TTGACA) promoter elements; transcribes most genes during exponential growth [ESTABLISHED].
- **σ³² (RpoH):** heat-shock σ factor induced by temperature upshift; transcribes chaperones and proteases [ESTABLISHED].
- **σ⁵⁴ (RpoN):** nitrogen-regulated σ factor for genes involved in nitrogen metabolism, flagellar biosynthesis, and nitrogen fixation [ESTABLISHED].
- **σᴱ (RpoE):** extracytoplasmic stress σ factor for envelope stress [ESTABLISHED].
- **σˢ (RpoS):** stationary-phase σ factor for stress survival genes [ESTABLISHED].

**Operons:** the lac operon is the classic example — LacI repressor binds the operator; allolactose (or IPTG) inactivates it; CAP-cAMP activates transcription when glucose is low; the operon coordinates lactose utilization genes [ESTABLISHED]. The trp operon uses attenuation — a leader peptide and terminator hairpin that respond to tryptophan levels via tRNA charging [ESTABLISHED]. Many operons are regulated by two-component systems, transcription factors, and small RNAs [ESTABLISHED].

### 4.2 Archaeal transcription

Archaea use a eukaryotic-like RNAP with multiple subunits and TATA-box promoters recognized by TBP (TATA-binding protein) and TFIIB-like factors; they lack σ factors but have transcription factors analogous to eukaryotic ones [ESTABLISHED].

## 5. Translation

Translation converts mRNA to protein on ribosomes [ESTABLISHED]:

- **Ribosomes:** bacteria have 70S ribosomes (50S + 30S subunits); archaea have 70S ribosomes with eukaryotic-like proteins; eukaryotes have 80S ribosomes (60S + 40S) [ESTABLISHED]. The ribosome is the target of many antibiotics (aminoglycosides, macrolides, tetracyclines, chloramphenicol) [ESTABLISHED].
- **Genetic code:** nearly universal triplet code; bacteria use AUG (sometimes GUG/UUG) as start; 61 sense codons, 3 stop codons (UAA, UAG, UGA); codon usage is biased and correlates with gene expression level [ESTABLISHED].
- **tRNA:** adapter molecules carrying amino acids to the ribosome; charged by aminoacyl-tRNA synthetases; wobble base pairing at the third position allows one tRNA to recognize multiple codons [ESTABLISHED].
- **Initiation:** 30S subunit binds mRNA via Shine-Dalgarno sequence (complementary to 16S rRNA); fMet-tRNA^fMet initiates; elongation adds amino acids at ~20 aa/s in bacteria; termination at stop codons by release factors [ESTABLISHED].
- **Regulation:** translation is regulated by riboswitches (mRNA elements that bind metabolites and affect transcription/translation), small RNAs (sRNAs that base-pair with mRNAs), and protein factors [ESTABLISHED].

## 6. Gene Expression Regulation

Gene expression is regulated at multiple levels [ESTABLISHED]:

- **Transcriptional:** σ factors, repressors, activators, two-component systems, CRP-cAMP, stringent response (ppGpp reduces rRNA transcription during starvation) [ESTABLISHED].
- **Post-transcriptional:** mRNA stability, riboswitches, sRNAs, antisense RNA, RNases [ESTABLISHED].
- **Translational:** initiation factor availability, mRNA structure, codon usage, tRNA modification [ESTABLISHED].
- **Post-translational:** protein degradation (Lon, Clp proteases), phosphorylation, acetylation, proteolysis of regulatory proteins (e.g., RpoS degradation by ClpXP) [ESTABLISHED].

The integration of these levels allows microbes to respond rapidly to environmental changes — essential for survival in fluctuating habitats [ESTABLISHED].

## 7. Replication Modes and Chromosome Diversity

While theta replication of a circular chromosome is the canonical bacterial mode, microbial genomes show remarkable structural and replicative diversity [ESTABLISHED]:

- **Theta replication:** bidirectional replication from oriC producing theta-shaped intermediates; the mode for most bacteria [ESTABLISHED].
- **Rolling-circle replication:** unidirectional replication used by plasmids, phages, and conjugative elements; produces concatemers that are resolved by site-specific recombination [ESTABLISHED].
- **Linear chromosomes:** present in *Borrelia burgdorferi*, *Streptomyces*, some phages, and many archaea; require special mechanisms for end replication (telomeres, hairpin ends, or protein-primed initiation) [ESTABLISHED].
- **Multipartite genomes:** *Vibrio cholerae* has two chromosomes (large + small); *Rhizobium* and *Burkholderia* have multiple replicons; chromosome number correlates with ecological complexity [ESTABLISHED].
- **Archaeal chromosomes:** often smaller, sometimes linear, with histone-like proteins; some have multiple origins; replication machinery is eukaryotic-like (MCM helicase, PCNA, RFC) rather than bacterial [ESTABLISHED].
- **Endosymbiont genome reduction:** obligate intracellular bacteria have genomes of 160–700 kb with high AT content and loss of repair genes — an extreme of reductive evolution [ESTABLISHED].

## 8. Transcription Elongation, Termination, and mRNA Processing

Transcription proceeds through initiation, elongation, and termination [ESTABLISHED]:

- **Initiation:** RNAP-σ binds promoter, melts ~10–15 bp of DNA, and synthesizes the first ~10 nt abortively before committing to elongation (promoter escape) [ESTABLISHED].
- **Elongation:** RNAP translocates along DNA at ~40–80 nt/s, synthesizing RNA 5'→3'; transcription and translation are coupled in bacteria (no nuclear envelope separates them) [ESTABLISHED].
- **Termination:** two mechanisms — **rho-dependent** (Rho helicase chases RNAP and dissociates it at rut sites) and **rho-independent** (intrinsic termination via a GC-rich hairpin followed by a U-tract that destabilizes the RNA-DNA hybrid) [ESTABLISHED].
- **Antitermination:** phages and some operons (e.g., λ phage, T4) use antitermination factors to read through terminators and express downstream genes [ESTABLISHED].
- **mRNA processing:** bacterial mRNAs are typically not capped or polyadenylated (though some have 5' triphosphates and 3' stems); mRNA stability is regulated by RNases (RNase E, RNase III, RNase J) and by 5' stem-loops that protect from degradation [ESTABLISHED].
- **Archaeal/eukaryotic processing:** archaea have some polyadenylation and splicing (rare introns); eukaryotes have extensive splicing, capping, and polyadenylation [ESTABLISHED].

## 9. Translation Machinery and Regulation

The ribosome is a 2.5-MDa ribozyme that catalyzes peptide bond formation; it is the target of ~50% of clinically used antibiotics [ESTABLISHED]:

- **Structure:** 30S subunit (16S rRNA + 21 proteins) decodes mRNA; 50S subunit (23S + 5S rRNA + 34 proteins) catalyzes peptide bond formation; the catalytic center is the **peptidyl transferase center** (a ribozyme, not a protein) [ESTABLISHED].
- **Antibiotic targets:** aminoglycosides bind 16S rRNA (30S), macrolides bind 23S rRNA (50S) blocking translocation, tetracyclines block tRNA binding, chloramphenicol inhibits peptidyl transferase [ESTABLISHED].
- **Initiation:** Shine-Dalgarno sequence pairs with 16S rRNA; initiation factors IF1/IF2/IF3 position fMet-tRNA and mRNA [ESTABLISHED].
- **Elongation:** EF-Tu delivers aminoacyl-tRNA (GTP-dependent); EF-G translocates the ribosome; peptide bond formation at ~20 aa/s in bacteria [ESTABLISHED].
- **Termination:** release factors RF1/RF2 recognize stop codons; RF3 recycles [ESTABLISHED].
- **Regulation:** riboswitches (cobalamin, thiamine, lysine, purine riboswitches) bind metabolites and affect transcription/translation; small RNAs (sRNAs like RyhB, DsrA, OxyS) base-pair with mRNAs to regulate expression; tmRNA rescues stalled ribosomes [ESTABLISHED].
- **Post-translational:** signal peptidase cleaves signal peptides; secretion pathways (see CH049) route proteins to membranes or extracellular space [ESTABLISHED].

## 10. Post-Transcriptional and Post-Translational Regulation

Gene expression is controlled not only at transcription but also after RNA and protein synthesis [ESTABLISHED]:

### 10.1 mRNA stability and degradation

mRNA half-lives range from seconds to hours; stability is controlled by 5' stem-loops, 3' stem-loops, RNase cleavage sites, and small RNAs [ESTABLISHED]. In *E. coli*, RNase E cleaves mRNAs at AU-rich sites; mRNAs with 5' triphosphates are protected from exonucleases; sRNAs can promote or inhibit degradation [ESTABLISHED]. mRNA decay is a major regulatory mechanism — many stress genes are induced by stabilizing their mRNAs rather than increasing transcription [ESTABLISHED].

### 10.2 Riboswitches

Riboswitches are cis-acting mRNA elements that bind small molecules and regulate transcription or translation [ESTABLISHED]. The aptamer domain binds the ligand (e.g., cobalamin, thiamine pyrophosphate, lysine, purines); binding induces a conformational change in the expression platform that affects transcription termination, translation initiation, or mRNA stability [ESTABLISHED]. Riboswitches are predominantly found in bacteria and represent a primitive form of gene regulation that predates protein transcription factors [ESTABLISHED].

### 10.3 Small RNA regulation

Bacterial sRNAs (~50–300 nt) regulate gene expression by base-pairing with target mRNAs [ESTABLISHED]. They can block translation (by sequestering the ribosome binding site), promote mRNA degradation (by recruiting RNase E), or stabilize mRNAs (by protecting from degradation) [ESTABLISHED]. Examples: RyhB (iron homeostasis), OxyS (oxidative stress), DsrA (cold shock), RprA (RpoS activation) [ESTABLISHED]. sRNA regulation is rapid and reversible, making it ideal for stress responses [ESTABLISHED].

### 10.4 Post-translational regulation

Protein activity is regulated by modification and degradation [ESTABLISHED]:

- **Phosphorylation:** two-component response regulators are phosphorylated by histidine kinases; serine/threonine kinases regulate metabolism [ESTABLISHED].
- **Acetylation:** lysine acetylation regulates metabolism and stress responses in bacteria [ESTABLISHED].
- **Proteolysis:** Lon, ClpXP, and other proteases degrade regulatory proteins (e.g., RpoS is degraded by ClpXP when nutrients are abundant) [ESTABLISHED].
- **Protein sequestration:** proteins can be sequestered by partners or membranes to regulate activity [ESTABLISHED].

## 11. Mutation and Genetic Variation

Mutations arise from replication errors, DNA damage, and mobile elements [ESTABLISHED]:

- **Point mutations:** substitutions, insertions, deletions; rates ~10⁻⁹–10⁻¹⁰ per base per generation in bacteria; higher in error-prone polymerases during SOS [ESTABLISHED].
- **Recombination:** homologous recombination, site-specific recombination (e.g., integrases, resolvases), transposition [ESTABLISHED].
- **Mobile elements:** transposons, insertion sequences, integrons, plasmids — vehicles for horizontal gene transfer [ESTABLISHED; see CH056].

Mutation is the ultimate source of genetic variation; repair systems modulate its rate, creating a balance between fidelity and evolvability [ESTABLISHED].

## 12. Comparative Gene Expression Across Domains

Gene expression machinery differs fundamentally between bacteria, archaea, and eukaryotes [ESTABLISHED]:

| Feature | Bacteria | Archaea | Microbial Eukarya |
|---|---|---|---|
| RNA polymerase | Single RNAP, σ factors | Multi-subunit RNAP, TBP/TFIIB | Multi-subunit RNAP, many TFs |
| Promoters | −10/−35 elements | TATA box + BRE | TATA box, enhancers |
| mRNA processing | Minimal (no cap, no polyA) | Some polyA, rare splicing | Splicing, capping, polyA |
| Ribosomes | 70S | 70S (eukaryotic-like proteins) | 80S |
| Translation initiation | Shine-Dalgarno | Shine-Dalgarno-like | 5' cap, Kozak |
| Gene organization | Operons | Some operons | Individual genes |

These differences reflect deep evolutionary divergence: bacteria use σ factors and operons for rapid coordinated regulation; archaea use eukaryotic-like transcription machinery but prokaryotic translation; eukaryotes use complex regulatory networks, splicing, and compartmentalization [ESTABLISHED]. The differences are exploited by antibiotics — many target bacterial-specific machinery (ribosomes, RNA polymerase, peptidoglycan) while sparing eukaryotic cells [ESTABLISHED].

## 13. Applications in Biotechnology and Medicine

Molecular genetics mechanisms are foundational to biotechnology and medicine [ESTABLISHED]:

- **Gene expression systems:** inducible promoters (lac, ara, T7) control recombinant protein expression; used in industrial fermentation and research [ESTABLISHED].
- **Gene knockout and complementation:** targeted gene deletion (via homologous recombination or CRISPR) identifies gene function; essential for functional genomics [ESTABLISHED].
- **Reporter genes:** GFP, luciferase, and other reporters visualize gene expression and protein localization [ESTABLISHED].
- **Antibiotic resistance:** understanding ribosome and RNA polymerase targets guides antibiotic development; resistance mechanisms (efflux pumps, modifying enzymes, target mutations) inform treatment [ESTABLISHED].
- **Vaccine development:** expression of antigens in heterologous hosts (e.g., hepatitis B vaccine in yeast) relies on gene expression systems [ESTABLISHED].
- **Diagnostic PCR:** amplification of specific genes (16S rRNA, virulence factors, resistance genes) identifies pathogens [ESTABLISHED].
- **Metabolic engineering:** manipulating gene expression redirects metabolic flux for bioproduction [ESTABLISHED].

Molecular genetics is the foundation of modern biotechnology — every recombinant protein, engineered microbe, and genetic diagnostic relies on these mechanisms [ESTABLISHED].

## 14. Replication Fidelity and Mutational Supply

The balance between replication fidelity and mutational supply is a fundamental evolutionary constraint [ESTABLISHED]. High-fidelity replication (proofreading polymerases, mismatch repair) minimizes deleterious mutations but slows adaptation; low-fidelity replication (error-prone polymerases, reduced repair) increases mutation rates and accelerates evolution at the cost of genetic load [ESTABLISHED].

Microbes modulate this balance dynamically: the SOS response induces error-prone polymerases (Pol IV, Pol V) under DNA damage, increasing mutagenesis precisely when adaptation is needed [ESTABLISHED]. Stress responses (stringent response, heat shock) also increase mutation rates [ESTABLISHED]. Some pathogens (e.g., *Helicobacter pylori*, *Mycobacterium tuberculosis*) have inherently high mutation rates due to reduced repair, facilitating rapid adaptation to antibiotics and immune pressure [ESTABLISHED].

The mutational supply — the rate at which new mutations arise — determines the speed of evolution; microbes with larger populations and faster growth generate more mutations per unit time, explaining why bacteria evolve antibiotic resistance so rapidly [ESTABLISHED].

## 15. Conclusion and Synthesis

Microbial molecular genetics is the machinery of heredity and evolution: genomes are organized for compact expression; replication is coordinated with cell division; repair systems maintain fidelity while enabling adaptation; transcription and translation convert genetic information into phenotype; and regulation at multiple levels allows rapid environmental response [ESTABLISHED]. These mechanisms are the foundation of antibiotic resistance, virulence evolution, and biotechnology — making microbial genetics one of the most consequential fields in biology [ESTABLISHED].

## Cross-References

- Chapter 55 continues (Microbial Molecular Genetics II; MMC-11-056) — mutation, recombination, HGT, MGEs
- Chapter 57–58 (Genomics; MMC-11-057–058) — sequencing, annotation, omics
- Chapter 59–60 (Systems Biology; MMC-11-059–060) — modeling and prediction
- Part III (Bacteriology) — bacterial genetics in detail
- Division 23 (Bioinformatics) — sequence analysis methods

## References / Further Reading

- Snyder L, Champness W. (2007) *Molecular Genetics of Bacteria* (3rd ed., ASM Press)
- Kornberg A, Baker TA. (1992) *DNA Replication* (2nd ed., Freeman)
- Fuchs RP, Goodman MF. (1995) *Annu Rev Biochem* 64:269 — DNA repair mechanisms
- Burgess RR, Travers AA. (2007) *Bacterial Transcription* (ASM Press)
- Rodnina MV, Wintermeyer W. (2009) *Nat Rev Microbiol* 7:477 — translation mechanisms
- Casjens S. (1998) *Annu Rev Microbiol* 52:211 — bacterial chromosome organization
- Hansen NR, et al. (2017) *Nat Rev Microbiol* 15:319 — nucleoid organization
- Fisher K, et al. (2017) *Nat Rev Microbiol* 15:467 — bacterial DNA replication review
- Orelle M, et al. (2019) *Nat Rev Microbiol* 17:85 — transcriptional regulation
- Ibba M, Söll D. (2000) *Annu Rev Biochem* 69:617 — genetic code and tRNA
