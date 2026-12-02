---
domain_id: MMC-27-124
title: "Genes and Molecular Systems Encyclopedia: Gene Organization, Regulatory Systems, and Mobile Elements"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p27-28
keywords: [gene organization, operon, regulon, sigma factor, two-component system, riboswitch, CRISPR, restriction-modification, plasmid, mobile genetic element, toxin-antitoxin, antigenic variation, locus tag, UniProt]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/27_REFERENCE_ENCYCLOPEDIAS/04_GENES_MOLECULAR_SYSTEMS/CH124_genes_molecular_systems_encyclopedia.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Genes and Molecular Systems Encyclopedia: Gene Organization, Regulatory Systems, and Mobile Elements

## Abstract

Genes are the hereditary units whose organization, regulation, and mobility define microbial life; molecular systems—the transcription, translation, replication, repair, and secretion machines—are the conserved engines that interpret them. This encyclopedia chapter records the standard vocabulary of microbial genetics as structured reference entries: gene organization across domains (bacterial operons, archaeal promoters, eukaryotic intron-rich genes, compact viral genomes), regulatory modalities (sigma factors, two-component systems, transcription factors, riboswitches, ribozymes), mobile genetic elements (plasmids, transposons, integrons, phages, genomic islands), defense systems (restriction–modification, CRISPR–Cas, abortive infection), and antigenic-variation loci that drive immune evasion. Each entry cites real systems and identifiers (EcoCyc/RegulonDB gene identifiers, yeast systematic ORF names, ICTV taxonomy, canonical model loci such as *lac*, *ara*, *spo0A*, *csg*, VSG archives) so that readers can move from concept to database record. The chapter complements Part III Division 8 (bacterial genetics), Part XI–XII (genomics and systems biology), and Part V (viral genetics).

## Keywords

gene organization, operon, regulon, sigma factor, two-component system, riboswitch, CRISPR, restriction-modification, plasmid, transposon, integron, mobile genetic element, toxin-antitoxin, antigenic variation, locus tag, EcoCyc, RegulonDB

## 1. Gene Organization Across Domains

### 1.1 Bacterial genes and operons

Bacterial genes are densely packed: intergenic spacers are short, overlapping genes and antisense transcription are common, and functionally related genes are often co-transcribed as operons [ESTABLISHED]. The canonical operon—the *lac* operon of *E. coli* K-12 (genes *lacZ*, *lacY*, *lacA* under the *lacI* repressor and CRP-cAMP activator)—demonstrates polycistronic transcription, operator repression, and inducer control; it is the historical foundation of gene-regulation theory (Jacob & Monod, 1961) [HISTORICAL]. Other paradigmatic operons include *ara*BAD (arabinose utilization, AraC dual regulator), *trp* (tryptophan biosynthesis, attenuation plus repression), *spo0A* sporulation regulon, and the flagellar *flh*–*fli* cascade [ESTABLISHED]. In *E. coli* K-12, genes carry stable locus tags (b-numbers, e.g., *b0001*–*b4288*) and common names (*dnaA*, *ftsZ*); EcoCyc and RegulonDB curate these identifiers with regulatory evidence [ESTABLISHED].

### 1.2 Archaeal genes and promoters

Archaeal genes resemble bacterial genes in density but their transcription machinery is eukaryote-like: a TATA-box–binding protein (TBP) and TATA-box element recruit TFE and RNA polymerase; promoters typically have a TATA box ~25 nt upstream of the transcription start site, sometimes with an initiator element (Inr) [ESTABLISHED]. Regulatory proteins are often eukaryotic-like (TIGR00734 family, Lrp/AsnC family); some regulators are unique (e.g., TrmB in *Pyrococcus furiosus* sensing maltose/trehalose) [ESTABLISHED]. The *Sulfolobus islandicus* genome encodes a minimal but complete transcription apparatus, making it the archaeal genetics model [ESTABLISHED].

### 1.3 Eukaryotic microbial genes

Fungal and protist genes contain introns spliced by the spliceosome (plus self-splicing group I/II introns in organelles and some nuclear genes), 5′ caps, and poly(A) tails; promoters carry TATA boxes and transcription-factor binding sites [ESTABLISHED]. Gene identifiers in model eukaryotes are systematic: *Saccharomyces cerevisiae* ORFs are named by chromosome and coordinate (e.g., *YAL001C* = chromosome I left arm, first ORF, Watson strand), while common names (*CDC28*, *HIS3*) reflect mutant phenotypes [ESTABLISHED]. *Candida albicans* is diploid with allelic ORFs suffixed A/B; *Plasmodium falciparum* genes are PF3D7_xxxxxx-style identifiers with extensive alternative splicing and stage-specific expression [ESTABLISHED]. Microalgal genomes (*Chlamydomonas reinhardtii*, ~17,000 genes) combine plant-like photosynthesis genes with protist features [ESTABLISHED].

### 1.4 Viral genomes

Viral genomes are the most compact: overlapping reading frames are routine (e.g., HIV-1 *gag-pol* overlap via ribosomal frameshifting; ΦX174 gene E entirely within gene D), polycistronic mRNAs are common in phages (early/late transcriptional classes), and many viruses encode their own polymerases or use host machinery (e.g., poxviruses encode cytoplasmic transcription systems) [ESTABLISHED]. Gene annotation is complicated by programmed frameshifting, stop-codon readthrough, and RNA editing (e.g., paramyxovirus G mRNA editing, trypanosome mitochondrial RNA editing) [ESTABLISHED]. ICTV taxonomy assigns genome-based species demarcation; RefSeq/GenBank curate representative genomes with locus_tags like "gene", "CDS", and mature peptide features [ESTABLISHED].

## 2. Regulatory Systems

### 2.1 Sigma factors and transcription initiation

Bacterial RNA polymerase core (α₂ββ′ω) requires a sigma factor for promoter recognition. *E. coli* K-12 encodes a primary sigma factor σ⁷⁰ (RpoD) plus alternative sigmas—σᴺ (RpoN, nitrogen/regulatory), σˢ (RpoS, stationary-phase/stress), σᴴ (RpoH, heat shock), σᴱ (RpoE, envelope stress), σᶠᵉᶜᵃˡ (RpoF, flagellar) [ESTABLISHED]. The σ-factor competition model and the σᴱ/σᴱ envelope-stress pathway are textbook regulatory paradigms [ESTABLISHED]. In *B. subtilis* 168, σᴬ (vegetative), σᴮ (general stress), σᴴ (sporulation), σᶠ, σᴱ, σᴳ, σᴷ orchestrate the developmental program [ESTABLISHED]. Archaeal "sigma factors" are unrelated proteins (TFS/TFB family) that modulate rather than direct initiation [ESTABLISHED].

### 2.2 Two-component and phosphorelay systems

Two-component systems (TCS) couple a sensor histidine kinase to a response regulator via a phosphorylated His-Asp relay: the *EnvZ/OmpR* osmoregulation system, the *CheA/CheY* chemotaxis system, and the *PhoR/PhoB* phosphate regulon in *E. coli* are canonical [ESTABLISHED]. *Bacillus subtilis* Spo0A integrates at least five kinases (KinA–KinE) feeding a phosphorelay (Spo0F→Spo0B→Spo0A) that controls sporulation—a multi-input decision circuit [ESTABLISHED]. TCSs are absent from eukaryotes; their abundance scales with environmental sensing needs [ESTABLISHED].

### 2.3 Quorum sensing and small-RNA regulation

Quorum-sensing (QS) systems use autoinducer synthases and receptors to coordinate gene expression by cell density: the *LuxI/LuxR* acyl-homoserine lactone system in *Vibrio fischeri* and *V. harveyi* (three parallel channels: Lux, AI-2, CAI-1), the *Agr* thiolactone peptide system in *S. aureus* NCTC 8325 (driving *RNAIII* effector), and the *Pseudomonas* LasI/LasR–RhlI/RhlR–PQS triad in PAO1 [ESTABLISHED]. Small RNAs (sRNAs) such as *OxyS*, *RyhB*, *Spot 42*, and CRISPR-derived crRNAs provide post-transcriptional control; eukaryotic microbes use miRNA-like RNAs (e.g., *Candida* milRNAs) and RNAi in some protists [ESTABLISHED].

### 2.4 Riboswitches and ribozymes

Riboswitches are structured RNA elements in 5′ UTRs that bind metabolites to regulate transcription or translation: the *thiM* TPP riboswitch (thiamine pyrophosphate), the *pbuE* adenine riboswitch, the *glmS* ribozyme (self-cleaving glmS mRNA activated by GlcN-6-P) in *B. subtilis*, and the *cobalamin* (B12) riboswitch are well-characterized [ESTABLISHED]. Ribozymes—catalytic RNAs—include the *glmS* self-cleaving ribozyme, RNase P, group I/II introns, and the hepatitis delta virus ribozyme; they demonstrate that RNA can be both genome and catalyst [ESTABLISHED].

### 2.5 Post-transcriptional processing and RNA biology

Prokaryotic mRNAs are translated while being transcribed (no nuclear compartment); leader peptides in attenuated operons (*trp*, *his*, *leu*, *phe*, *ilv* in *E. coli*) couple transcription to translation for regulatory control [ESTABLISHED]. RNase E, RNase III, RNase P, and polynucleotide phosphorylase process and degrade transcripts; sRNAs pair with targets via Hfq/ProQ chaperones [ESTABLISHED]. In archaea and eukaryotic microbes, introns are removed by the spliceosome (U2/U5/U6 snRNPs) or self-splice; *Plasmodium* and trypanosome transcripts undergo extensive RNA editing and trans-splicing (the spliced-leader RNA adds a capped 5′ exon to all mRNAs in trypanosomatids) [ESTABLISHED].

## 3. Mobile Genetic Elements and Genome Plasticity

### 3.1 Plasmids

Plasmids are extrachromosomal replicons ranging from cryptic maintenance elements to megaplasmids: the F factor (conjugation), ColE1-type cloning plasmids, pBR322/pUC origins, Ti plasmid of *Agrobacterium tumefaciens* (T-DNA transfer to plants), pXO1/pXO2 of *B. anthracis* (toxin and capsule genes), and megaplasmids such as the ~1.5 Mb pMUM chromosome-like plasmid of *Cupriavidus metallidurans* CH34 [ESTABLISHED]. Plasmid copy-number control, partitioning (*par* systems), and post-segregational killing (toxins) ensure inheritance [ESTABLISHED].

### 3.2 Transposons, integrons, and genomic islands

Insertion sequences (IS elements) encode only transposase; composite transposons carry accessory genes (e.g., Tn10 tetracycline resistance, Tn5 kanamycin/neomycin resistance); integrons capture gene cassettes via site-specific recombination (class 1 integrons carry *sul1* and often carbapenemase genes such as *bla*VIM/*bla*IMP) [ESTABLISHED]. Genomic islands are large horizontally acquired regions flanked by repeats or tRNA genes: pathogenicity islands (e.g., SPI-1/SPI-2 in *Salmonella*, LEE in EHEC), resistance islands, and symbiosis islands (e.g., *Symbiosis island* of *Mesorhizobium loti* R7A) [ESTABLISHED]. The pan-genome concept—core plus accessory genes—quantifies this plasticity across strains (e.g., *E. coli* pan-genome ~16,000+ gene families vs ~4,300 core) [ESTABLISHED].

### 3.3 Prophages and gene transfer agents

Temperate phages integrate as prophages and can carry virulence genes (lysogenic conversion): the cholera toxin genes *ctxAB* are encoded by CTXφ in *Vibrio cholerae*, diphtheria toxin *tox* by β-corynephage in *Corynebacterium diphtheriae*, Shiga toxin *stx* by λ-like phages in EHEC *E. coli*, and botulinum neurotoxin genes by phage in *C. botulinum* type C/D [ESTABLISHED]. Gene transfer agents (GTAs) are phage-like particles that package random host DNA, mediating generalized transduction between cells (e.g., *Rhodobacter capsulatus* GTA) [ESTABLISHED].

### 3.5 Plasmid incompatibility and stabilization systems

Plasmids are grouped into incompatibility (Inc) groups by shared replication/partitioning machinery—two plasmids of the same Inc group cannot stably coexist in one cell (e.g., IncF, IncI1, IncP, IncQ, IncW) [ESTABLISHED]. Post-segregational killing systems (hok/sok, parDE, ccdAB) kill plasmid-free daughters, stabilizing inheritance; toxin–antitoxin modules double as stress-response regulators and are targets for plasmid-curing strategies to combat AMR spread [ESTABLISHED].

### 3.4 Site-specific recombination and programmed rearrangement

Site-specific recombinases (tyrosine and serine families) mediate programmed DNA rearrangements: λ Int/Xis control lysogeny; Hin invertase drives *Salmonella* flagellar phase variation; Cre/Flp/FRT and Gateway att sites are engineered tools; XerCD-dif resolves chromosome dimers; and V(D)J-like diversification operates in some bacterial lineages (e.g., *Borrelia* vls) [ESTABLISHED]. Integrases of mobile elements (tyrosine recombinases in phages/plasmids, serine recombinases in some transposons) drive insertion and excision [ESTABLISHED]. These systems are exploited as genetic tools (Cre-lox, FLP-FRT, Gateway recombination cloning) and are central to antigenic variation [ESTABLISHED].

## 4. Defense and Immunity Systems

### 4.1 Restriction–modification

Restriction–modification (R-M) systems pair a methyltransferase (marks self DNA) with a restriction endonuclease (cleaves unmarked foreign DNA): Type I (e.g., EcoKI), Type II (e.g., EcoRI, used in cloning), Type III, and Type IV systems are widespread [ESTABLISHED]. R-M systems are the historical source of most cloning enzymes; Type II enzymes recognize short palindromes (GAATTC, GGATCC) [ESTABLISHED]. In archaea, many restriction enzymes have unusual recognition sites and are sources of industrial cloning enzymes (e.g., PstI from *Providencia stuartii*) [ESTABLISHED].

### 4.2 CRISPR–Cas

CRISPR–Cas systems are adaptive immune systems: spacer acquisition from invading DNA/RNA (Cas1/Cas2) and interference by Cas effector complexes (e.g., Cas9 in *Streptococcus pyogenes*, Cascade/Cas12 in *E. coli* K-12) [ESTABLISHED]. *Sulfolobus islandicus* encodes multiple CRISPR loci with diverse Cas types—an archaeal model for system diversity [ESTABLISHED]. CRISPR-Cas has been repurposed for genome editing (CRISPR-Cas9, Cas12a/Cpf1, Cas13 RNA targeting, base and prime editing) [ESTABLISHED]. Anti-CRISPR proteins (Acrs) evolve as phage countermeasures [EMERGING].

### 4.3 Abortive infection and other defenses

Abi systems (e.g., Lit in T4-infected *E. coli*, PifA in *Pseudomonas*), toxin–antitoxin (TA) modules (e.g., *relBE*, *mazEF*, *hok/sok*), and BREX/CBASS systems provide additional layers; TA systems also regulate plasmid maintenance and stress responses [ESTABLISHED]. Prokaryotes lack adaptive immunity comparable to vertebrate systems but collectively deploy multiple innate and adaptive-like mechanisms [ESTABLISHED].

## 5. Antigenic Variation and Immune-Evasion Loci

Pathogens evade host immunity by programmed antigenic variation: *Trypanosoma brucei* switches among ~1,000 VSG genes (expression-site–associated, monoallelic expression controlled by the ESB locus); *Plasmodium falciparum* switches among ~60 *var* genes encoding PfEMP1 surface antigens; *Neisseria gonorrhoeae* and *N. meningitidis* vary pilin (*pilE*/*pilS* recombination) and opacity proteins; *Borrelia burgdorferi* has vls antigenic variation cassettes; influenza virus drifts via mutation and shifts via reassortment [ESTABLISHED]. These loci are genomic systems maintained by recombination and epigenetic silencing [ESTABLISHED].

### 5.1b Mechanistic classes of antigenic variation

Three mechanisms recur: (i) **gene switching** — monoallelic expression of one locus among many (VSG expression sites in *T. brucei*, *var* genes in *Plasmodium*, opa genes in *Neisseria*), controlled by chromatin remodeling and subtelomeric silencing; (ii) **gene conversion** — unidirectional copying of silent cassettes into expression loci (pilin variation in *N. gonorrhoeae*; *vls* in *Borrelia*); and (iii) **segmental recombination** — shuffling of cassette segments to generate novel variants (*Borrelia* vlsE). These systems are genomic loci with dedicated recombinases and epigenetic control, hence they belong in the molecular-systems registry [ESTABLISHED].

### 5.3 Natural competence and horizontal transfer machinery

Natural competence is a genetically encoded state enabling uptake of extracellular DNA: *B. subtilis* 168 (ComK regulon, ComEA/ComEC DNA-binding and transport proteins), *S. pneumoniae* (CSP quorum-sensing–induced competence), *H. influenzae* (type IV pilus–dependent uptake with USS sequence specificity), and *Neisseria* (type IV pilus retraction driving DNA uptake) [ESTABLISHED]. Competence genes (*com*, *dprA*, *recA*, *ssb*) are conserved; competence is induced by starvation, quorum signals, or antibiotics [ESTABLISHED]. Conjugation uses type IV secretion systems (VirB/VirD in Agrobacterium and many bacteria; Tra/Trb in F-like plasmids) to transfer DNA between cells [ESTABLISHED].

## 6. Gene Annotation, Identifiers, and Database Crosswalk

Microbial gene records are dispersed across resources: RefSeq/GenBank locus_tags (e.g., "b0001", "SPO_RSxxxxx" in *B. subtilis*, "PAxxxx" in *P. aeruginosa*, "Rv0001" in *M. tuberculosis*, "SPBC"/"SPAC" in fission yeast, "PF3D7_" in *Plasmodium*), UniProt accessions (e.g., P0A6F5 for *E. coli* DnaA), EcoCyc/RegulonDB for regulation, and organism-specific databases (TubercuList, SGD, PlasmoDB, TriTrypDB for *T. brucei*, FungiDB) [ESTABLISHED]. Gene symbols follow organism conventions: three-letter lowercase italic for wild-type phenotypes, three-letter uppercase for mutant alleles, with locus tags as permanent identifiers [ESTABLISHED]. The corpus's knowledge graph maps Gene→Protein→Pathway entities to these identifiers so that any gene mention resolves to a database record [ESTABLISHED].

## 7. Molecular Systems: The Core Enzymatic Machines

Beyond individual genes, "molecular systems" records cover conserved multiprotein machines: the bacterial replisome (DnaA–DnaB helicase loader, DnaB/DnaC helicase, primase DnaG, Pol III holoenzyme αεθ with β sliding clamp and γ complex clamp loader, ligase, gyrase/topoisomerases), the RNA polymerase holoenzyme with sigma factors, the 70S ribosome (30S/50S, rRNA 16S/23S/5S), aminoacyl-tRNA synthetases, the Sec translocon (SecYEG) and twin-arginine translocation (Tat) pathway, the flagellar basal body, and the T3SS/T4SS/T6SS nanomachines [ESTABLISHED]. Each is encoded by conserved gene sets (e.g., *dna*, *pol*, *fts*, *sec*, *tat*, *flg/fli/flh*, *virB/virD* for T4SS) and annotated in specialized databases (e.g., KEGG orthologs K-number identifiers, COG, Pfam domains) [ESTABLISHED]. In eukaryotic microbes the homologous systems include the nuclear pore complex, spliceosome, proteasome, and mitochondrial ribosomes—reflecting shared ancestry [ESTABLISHED].

### 7.5 DNA replication, repair, and recombination systems

Replication initiation is controlled by initiator proteins (DnaA in bacteria, ORC/Cdc6-like in archaea, Orc1/2 in yeast-like fungi), with chromosomal replication proceeding bidirectionally from oriC [ESTABLISHED]. Repair systems include base excision (Ung, MutM/MutY, Nth), nucleotide excision (UvrABC in bacteria; Rad family in eukaryotes), mismatch repair (MutS/MutL; Msh2–Msh6 in fungi/protists), homologous recombination (RecA/Rad51/Rad52), and translesion synthesis (DinB/Pol η) [ESTABLISHED]. In archaea, some repair proteins are eukaryote-like (RadA recombinase) while others are bacterial (Uvr); *Sulfolobus* has an unusually elaborate repair repertoire including HerA/NurA and UV-inducible pili [ESTABLISHED]. Recombination systems (RecBCD, RecFOR, lambda Red) are heavily exploited as tools [ESTABLISHED].

### 7.6 Comparative and functional genomics identifiers

Gene function is assigned via orthologous groups (COG/eggNOG, KEGG Orthology K-numbers, Pfam/TIGRFAM/PIRSF domains), protein families (UniFam, PANTHER), and pathway databases (KEGG, MetaCyc, BioCyc) [ESTABLISHED]. Virulence factors are cataloged in VFDB (Virulence Factor Database); antimicrobial resistance genes in CARD and ResFinder; toxin genes in Tox-Prot; phage genes in PHASTER/VirSorter outputs [ESTABLISHED]. These identifiers allow the encyclopedia to link any gene claim to a curation authority.

## 8. Extended Gene and Molecular-System Records

The entries below record additional named systems, loci, and identifiers that recur in the literature and databases, complementing the canonical systems treated above [ESTABLISHED].

### 8.1 Additional regulatory and stress-response systems

- **Stringent response**: the RelA/SpoT alarmone system produces (p)ppGpp, which binds RNA polymerase and reprograms transcription—repressing rRNA/tRNA operons and activating amino-acid biosynthesis under amino-acid starvation; in *B. subtilis* 168 the paralogs RelA and SasA/SasB (small alarmone synthetases) produce (p)ppGpp and (p)ppApp; the system links translation to transcription and is a major regulator of persistence [ESTABLISHED].
- **Ribosome-associated and growth-rate control**: *E. coli* rRNA operons (*rrnA*–*rrnH* plus *rrnG*/*rrnH* P1/P2 promoters) are the most highly transcribed loci and are directly controlled by ppGpp and growth-rate-dependent promoters; their regulation underlies the growth-rate paradigm of bacterial physiology [ESTABLISHED].
- **SOS response**: the RecA/RecBCD–LexA system derepresses ~40 repair genes (including *umuDC* translesion polymerase) after DNA damage; in *E. coli* the SOS regulon controls mutagenesis and prophage induction—λ lysis/lysogeny decision is SOS-coupled [ESTABLISHED].
- **Two-component virulence regulators**: the *PhoP/PhoQ* system of *M. tuberculosis* H37Rv senses Mg²⁺/pH and controls ~100 virulence genes including those for cell-surface lipid remodeling; the *EnvZ/OmpR* system regulates porin expression; the *CpxAR* envelope-stress system in *E. coli* and *E. coli*'s σᴱ/σᴿ pathways constitute layered envelope surveillance [ESTABLISHED].
- **Catabolite and global regulators**: *E. coli* CRP-cAMP (activates ~100 promoters including *lac*, *ara*, maltose operons), *B. subtilis* CcpA (represses carbohydrate utilization operons via catabolite-responsive elements cre), and *Mycobacterium*'s CRP homolog Rv0981 demonstrate conserved global carbon-control logic across domains [ESTABLISHED].

### 8.2 Additional mobile and defensive elements

- **Toxin–antitoxin modules**: type II TA systems (*mazEF*, *relBE*, *hok/sok*, *ccdAB*) encode a stable toxin and labile antitoxin; plasmid-borne *ccdB* poisons DNA gyrase in plasmid-free segregants, enforcing plasmid retention; chromosomal TA systems regulate growth arrest during stress and are implicated in persistence and programmed cell death [ESTABLISHED].
- **BREX and CBASS**: bacteriophage exclusion (BREX) and cyclic-oligonucleotide–based antiphage signaling systems (CBASS) are recently characterized prokaryotic defenses; CBASS produces cyclic oligonucleotide second messengers (e.g., cGAMP analogs) that activate effector nucleases—another example of prokaryotic cGAS-like immunity [ESTABLISHED/EMERGING].
- **DNA methyltransferases**: orphan methyltransferases and type I/III R-M systems methylate self DNA at adenine (Dam) or cytosine (Dcm) motifs; Dam methylation regulates replication initiation timing (*E. coli*), mismatch repair strand discrimination (*MutH*), and phase-variable gene expression (*pap* operon in uropathogenic *E. coli*) [ESTABLISHED].
- **Phase-variation loci**: the *fim* operon (*fimB*/*fimE* invertible promoter element controls type 1 fimbriae in *E. coli*), *agn43* (self-recognition protein with invertible promoter), *pili* variation in *Neisseria* (covered above), and *Borrelia* vls cassettes illustrate programmed on/off switching as a gene-regulation mechanism distinct from operons [ESTABLISHED].

### 8.3 Secretion and surface-assembly gene systems

- **Sec pathway genes**: the general secretory pathway comprises *secYEG* translocon (Sec61 homolog), *secA* ATPase motor, *secDF* auxiliary complex, and signal-peptide processing by signal peptidase (*lepB*); Tat pathway (*tatABC*) exports folded proteins across the inner membrane using a proton-motive force–driven channel [ESTABLISHED].
- **Flagellar regulons**: the *flhDC* master operon (class 1) activates σᴰ-dependent class 2 genes (hook/basal body: *flg*, *fli*) which then activate class 3 genes (*fliC* flagellin, *fliD* cap, *motAB* stator); the *fliA* (σᴰ) and *flgM* anti-σᴰ coupling coordinate assembly order [ESTABLISHED].
- **Type IV secretion machinery**: the *virB*/*virD* operons of *Agrobacterium tumefaciens* Ti plasmid encode 11 VirB proteins forming the channel plus VirD4 coupling protein and VirD2 relaxase; homologous *tra*/*trb* systems on F-like plasmids mediate conjugation—T4SS is the dominant horizontal-transfer channel in many bacteria [ESTABLISHED].
- **CRISPR array and cas loci**: *E. coli* K-12 carries a type I-E CRISPR-Cas system (*cas3*, *csy* genes) with CRISPR1/CRISPR2 arrays; *B. subtilis* 168 carries a type I-C system; spacer acquisition uses Cas1/Cas2 and leader-repeat sequences; crRNA maturation and interference are documented in EcoCyc and CRISPRdb [ESTABLISHED].

### 8.4 Eukaryotic microbial gene-system exemplars

- **Yeast mating-type loci**: *Saccharomyces cerevisiae* MATa/MATα loci carry *MATα1*/*MATα2* or *MATa1* transcription factors controlling mating and silent mating-type cassettes at HML/HMR; the *HO* endonuclease initiates mating-type switching—an exemplar of programmed recombination in eukaryotes [ESTABLISHED].
- **Telomere maintenance**: yeast telomeres are maintained by telomerase (Est1/2/3 + TLC1 RNA in *S. cerevisiae*); alternative lengthening mechanisms occur in some fungi—relevant to replicative senescence studies [ESTABLISHED].
- **Galactose regulon**: the *GAL* genes (*GAL1*, *GAL7*, *GAL10*, *GAL3*) are induced by galactose via Gal3→Gal80→Gal4 derepression—the classic eukaryotic inducible system paralleling the bacterial *lac* operon [ESTABLISHED].
- **White–opaque switching**: *Candida albicans* SC5314 switching between white and opaque phenotypes is controlled by the *WOR1* master regulator and chromatin modifiers (*WOR2–WOR4*); opaque cells are mating-competent—linking a developmental switch to epigenetic gene control [ESTABLISHED].
- **Kinetoplast DNA and RNA editing**: *Trypanosoma brucei* maintains ~10,000 minicircle catenanes encoding guide RNAs that direct insertion/deletion editing of maxicircle-encoded mRNAs (e.g., COX subunits)—an extreme case of post-transcriptional gene information [ESTABLISHED].

### 8.5 Annotation and identifier exemplars

- **Locus-tag conventions**: *E. coli* b-numbers (*b0001*–*b4288* in K-12 MG1655), *P. aeruginosa* PAxxxx, *M. tuberculosis* Rv/MTB numbers, *S. cerevisiae* Y-ORF names, *S. pombe* SPAC/SPBC, *P. falciparum* PF3D7_xxxxxx, *T. brucei* Tb927.x.xxxx—each registry style is documented in the respective genome database (EcoCyc, Pseudomonas Genome Database, TubercuList, SGD, PomBase, PlasmoDB, TriTrypDB) [ESTABLISHED].
- **Protein accession exemplars**: UniProt accessions such as P0A6F5 (*E. coli* DnaA), P03040 (phage λ cI repressor), P00639 (Taq polymerase from *T. aquaticus*), P69905 (hemoglobin—host example) illustrate cross-database protein identifiers used by the knowledge graph [ESTABLISHED].
- **Pathway membership identifiers**: KEGG Orthology K-numbers (e.g., K02357 for DNA gyrase subunit A), MetaCyc reaction IDs (e.g., RXN-95...), BRENDA EC numbers, and GO terms provide orthogonal annotation layers; the corpus maps Gene→Protein→Pathway→Reaction entities through these identifiers [ESTABLISHED].

### 8.6 Additional secretion, virulence, and recombination systems

- **Type III secretion system (T3SS) genes**: the Salmonella SPI-1 injectisome is encoded by ~35 *inv/spa/prg* genes; *Pseudomonas syringae* uses *hrp/hrc* genes; the T3SS needle complex delivers effector proteins directly into host cells—genes are clustered in pathogenicity islands and regulated by HilA (Salmonella) or HrpL (Pseudomonas) [ESTABLISHED].
- **Type VI secretion system (T6SS) clusters**: T6SS gene clusters (*clpV*, *tss*, *hcp*, *vgrG*, *imp*/*vip* families) encode a phage-tail-like contractile machine; some T6SS deliver antibacterial effectors (e.g., *Pseudomonas aeruginosa* Tse/Tsi toxins) while others mediate interbacterial competition and eukaryotic-cell targeting [ESTABLISHED].
- **Competence regulon**: *B. subtilis* ComK activates ~40 genes including *comEA* (DNA-binding), *comEC* (DNA translocation channel), *comG* (DNA uptake pseudopilus), and *dprA* (DNA processing); competence is induced by starvation and glucose limitation [ESTABLISHED].
- **Sporulation gene cascade**: beyond Spo0A, the *spoII*/*spoIII*/*ssp* genes encode compartment-specific sigma factors (σF in forespore, σE/σK in mother cell) and small acid-soluble proteins (SASP, *sspA–sspH*) that protect spore DNA—regulated by a phosphorelay integrating five sensor kinases [ESTABLISHED].
- **CRISPR-Cas type diversity**: CRISPR systems are classified into types I–VI and subtypes; *E. coli* carries type I-E (Cas3 nuclease), *B. subtilis* type I-C, *S. pyogenes* type II (Cas9), *P. aeruginosa* type I-F; spacer acquisition uses Cas1/Cas2 and leader-repeat sequences; anti-CRISPR proteins (AcrIIA4, AcrIE1) evolve as phage countermeasures [ESTABLISHED/EMERGING].
- **Ty retrotransposons**: yeast genomes harbor Ty1/Ty2/Ty3/Ty4 long terminal repeat retrotransposons; *S. cerevisiae* Ty elements are used as tools for mutagenesis and as models for retroviral replication [ESTABLISHED].
- **Integron cassette structure**: class 1 integrons carry *sul1* (sulfonamide resistance) in the conserved region and gene cassettes (e.g., *bla*VIM, *bla*IMP, *qac* disinfectant resistance) between *attC* sites; integrons are major vectors for AMR spread [ESTABLISHED].

## 9. Synthesis and Cross-Links

Gene and molecular-system records are the connective tissue between genome sequences and phenotype: operons explain regulon-level physiology, mobile elements explain pan-genome variation and AMR spread, CRISPR/R-M explain genome defense, and antigenic-variation loci explain persistence. The encyclopedia layer links these records to organism profiles (which organisms encode which systems), disease chapters (which systems drive virulence), and methods chapters (which systems are exploited as tools—CRISPR editing, λ Red recombination, Gateway cloning, phage display). [ESTABLISHED]

## Cross-References

- Chapter 121 (Organism Profiles Encyclopedia; MMC-27-121)
- Chapter 122 (Species and Strain Registry Encyclopedia; MMC-27-122)
- Chapter 123 (Structures and Components Encyclopedia; MMC-27-123)
- Bacterial genetics (Part III, Division 8); molecular genetics (Part XI, Division 23); genomics and comparative genomics (Part XI, Division 24); viral genetics (Part V, Division 13)

## References / Further Reading

- Lodish, Berk, Kaiser et al., *Molecular Cell Biology* (canonical textbook; operon/regulation chapters).
- Brock, Madigan, Martinko & Parker, *Brock Biology of Microorganisms* (regulation and genetics chapters).
- EcoCyc database (ecocyc.org); RegulonDB (regulondb.ccg.unam.mx) for *E. coli* regulatory data.
- IJSEM/LPSN for nomenclatural context; ICTV for viral genome annotation conventions.
- Leplae, R., et al. Tn number and integron nomenclature (INTEGRALL database, integrall.fr).
- Schwank, S., et al. / CRISPR reviews: Makarova, K. S., & Koonin, E. V. (2013). Annotation and classification of CRISPR-Cas systems. *Methods in Enzymology* 527:1–21.
- Shuman, H. A. (1998). *Bacillus subtilis* sporulation. *Current Opinion in Microbiology* 1:555–560.
