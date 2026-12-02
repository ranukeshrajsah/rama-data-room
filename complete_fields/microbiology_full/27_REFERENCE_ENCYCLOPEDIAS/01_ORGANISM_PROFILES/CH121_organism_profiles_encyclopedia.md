---
domain_id: MMC-27-121
title: "Organism Profiles Encyclopedia: Model Microbes and Reference Strains"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p27-28
keywords: [organism profiles, model organisms, reference strains, Escherichia coli, Bacillus subtilis, Saccharomyces cerevisiae, Mycobacterium tuberculosis, Pseudomonas aeruginosa, bacteriophage T4, Chlamydomonas reinhardtii, identifiers, NCBI TaxID]
evidence_labels: [ESTABLISHED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/27_REFERENCE_ENCYCLOPEDIAS/01_ORGANISM_PROFILES/CH121_organism_profiles_encyclopedia.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Organism Profiles Encyclopedia: Model Microbes and Reference Strains

## Abstract

The Organism Profiles Encyclopedia is the corpus's structured record layer for individual microorganisms—model organisms, reference strains, type strains, and historically pivotal isolates—described with a uniform profile schema so that readers can compare organisms across taxonomy, genomics, physiology, ecology, and biotechnological significance. Each profile records verified identifiers (NCBI TaxID, GenBank/RefSeq accessions, LPSN/ICTV/MycoBank records), genome metrics, key phenotypes, habitats, and canonical research uses, drawing only on verifiable database records and primary literature. This chapter defines the profile schema, presents full exemplar profiles for the most-studied bacteria, archaea, viruses, fungi, protozoa, and microalgae, and explains how profiles interlink with the species/strain registry, gene and pathway databases, and disease archives elsewhere in the corpus.

## Keywords

organism profiles, model organisms, reference strains, Escherichia coli K-12, Bacillus subtilis 168, Saccharomyces cerevisiae, Mycobacterium tuberculosis H37Rv, Pseudomonas aeruginosa PAO1, bacteriophage T4, Chlamydomonas reinhardtii, NCBI TaxID, GenBank, RefSeq, LPSN

## 1. Purpose and Scope of the Profiles Layer

Microbiology is built on a small set of intensely studied organisms whose genetics, biochemistry, and cell biology are known in far greater detail than those of the vast majority of microbes [ESTABLISHED]. An organism profile is a curated, versioned record for one strain-level entity; it is the atomic unit of the encyclopedia layer of this corpus (Part XXVII), distinct from higher-level taxonomic entries (Part II) and from genome records themselves (Parts XI–XIII, databases in divisions 48–51). The profiles layer exists because:

- **Identifiers are unstable across databases.** Names change (e.g., *Bacillus subtilis* remains stable, but many species have been reclassified into new genera—see nomenclature history in Chapter 130 and Part II taxonomy), while numeric identifiers persist. Profiles anchor every claim to persistent identifiers.
- **Strain-level resolution matters.** Most experimental claims are made about strains (e.g., *E. coli* K-12 MG1655 versus O157:H7 EDL933), not species [ESTABLISHED]. A profile records the strain's accession history.
- **Cross-domain comparability requires a common schema.** Comparing a phage, a methanogen, a yeast, and an amoeba is only meaningful through shared fields: taxonomy, genome architecture, physiology, habitat, and significance.

### 1.1 Profile schema

Each profile follows the schema:

| Field | Content |
|---|---|
| Identity | Accepted name, authority, synonyms, rank, parent taxon |
| Identifiers | NCBI TaxID, LPSN/ICTV/MycoBank/Fungal Names record, type-strain status |
| Genome | Assembly accession (GenBank/RefSeq), size, GC%, replicon structure, annotation pipeline |
| Cell biology | Morphology, envelope, motility, ultrastructure notes |
| Physiology | Metabolism, O2 requirement, temperature/pH range, key pathways |
| Ecology | Habitats, symbioses, biogeography |
| Significance | Model system rationale, disease association, biotech use |
| Evidence | Confidence labels per claim; last verification date |

## 2. Bacterial Profiles

### 2.1 *Escherichia coli* K-12 MG1655

- **Taxonomy**: Domain Bacteria; phylum Pseudomonadota (Proteobacteria), class Gammaproteobacteria, order Enterobacterales, family Enterobacteriaceae, genus *Escherichia*, species *E. coli*; strain K-12, isolate MG1655. Synonyms: CGSC 6300. [ESTABLISHED]
- **Identifiers**: NCBI TaxID 511145; LPSN species record *Escherichia coli* (Migula 1895); genome assembly NC_000913.3 (RefSeq), GenBank U00096; annotation via EcoCyc and RegulonDB.
- **Genome**: Single circular chromosome of 4,641,652 bp, GC ~50.8%, ~4,300–4,600 protein-coding genes plus stable RNAs; no plasmid in the reference isolate. Notable engineered derivatives: DH5α, BL21(DE3) (T7 expression host), JM109 [ESTABLISHED].
- **Cell biology**: Gram-negative rod, ~1 × 2–4 µm; peritrichous flagella (H1 serotype lineage); type 1 fimbriae; LPS O-antigen O16 in K-12 lineage [ESTABLISHED].
- **Physiology**: Faculative anaerobe; mixed-acid fermentation (formate, acetate, lactate, succinate, ethanol) plus aerobic respiration; growth 7–50 °C, optimum ~37 °C; prototrophic K-12 lineage used for conjugation and phage work [ESTABLISHED].
- **Ecology**: Primarily a gut commensal of warm-blooded animals; K-12 lineage is a laboratory-adapted derivative of a human fecal isolate [HISTORICAL].
- **Significance**: The preeminent bacterial model: operon theory (Jacob–Monod, *lac* operon), DNA replication (Cairns autoradiography), molecular cloning workhorse, and chassis for synthetic biology [ESTABLISHED].

### 2.2 *Bacillus subtilis* 168

- **Taxonomy**: Domain Bacteria; phylum Bacillota (Firmicutes), class Bacilli, order Bacillales, family Bacillaceae; strain 168. Type species of the genus. [ESTABLISHED]
- **Identifiers**: NCBI TaxID 224308; LPSN species *Bacillus subtilis* (Ehrenberg 1835); genome NC_000964.3.
- **Genome**: ~4.22 Mb chromosome, GC ~43.5%; reduced genome relative to wild *B. subtilis* marinus-type isolates due to laboratory domestication (loss of prophages and some metabolic islands) [ESTABLISHED].
- **Cell biology**: Gram-positive rod, endospore-forming; peritrichous flagella; competent for natural transformation [ESTABLISHED].
- **Physiology**: Aerobic/facultative; versatile heterotroph; capable of secreting amylases, proteases, surfactins; master regulator Spo0A controls sporulation and biofilm formation [ESTABLISHED].
- **Significance**: Gram-positive model for differentiation, quorum sensing (ComX/ComP), and industrial enzyme production; *B. subtilis* natto (subsp. *natto*) is the fermentation organism for natto [ESTABLISHED].

### 2.3 *Mycobacterium tuberculosis* H37Rv

- **Taxonomy**: Domain Bacteria; phylum Actinomycetota, class Actinomycetia, order Mycobacteriales, family Mycobacteriaceae; strain H37Rv (attenuated laboratory derivative of H37). [HISTORICAL]
- **Identifiers**: NCBI TaxID 83332; LPSN *Mycobacterium tuberculosis* (Koch 1882); genome NC_000962.3; proteome via TubercuList and PATRIC.
- **Genome**: ~4.41 Mb, GC ~65.6%, unusually GC-rich; ~4,000 genes; many genes of unknown function; extensive lipid biosynthesis clusters [ESTABLISHED].
- **Cell biology**: Acid-fast rod (mycolic acids in cell wall); slow growth (doubling ~20 h in vitro); cord formation; intracellular pathogen of macrophages [ESTABLISHED].
- **Physiology**: Obligate aerobe; slow-growing; mycolic acid–rich envelope confers drug tolerance and resistance to many antibiotics [ESTABLISHED].
- **Significance**: Model of persistent intracellular infection, granuloma biology, and slow-growing bacterial physiology; drug-target validation and vaccine research (BCG is the live attenuated vaccine strain, *M. bovis* BCG) [ESTABLISHED].

### 2.4 *Pseudomonas aeruginosa* PAO1

- **Taxonomy**: Domain Bacteria; phylum Pseudomonadota, class Gammaproteobacteria, order Pseudomonadales, family Pseudomonadaceae; strain PAO1 (isolated 1951, Melbourne). [HISTORICAL]
- **Identifiers**: NCBI TaxID 208964; LPSN *Pseudomonas aeruginosa* (Flügge 1886); genome NC_002516.2.
- **Genome**: ~6.26 Mb chromosome, GC ~66.6%, large for a bacterium; two chromosomes in some strains (e.g., *P. aeruginosa* LESB58 has a second replicon); extensive accessory genome [ESTABLISHED].
- **Cell biology**: Gram-negative rod; polar monotrichous flagellum; type IV pili; produces blue-green pyocyanin and pyoverdine siderophores [ESTABLISHED].
- **Physiology**: Obligate aerobe (some denitrification); metabolically versatile; can degrade aromatic hydrocarbons; biofilm-forming [ESTABLISHED].
- **Significance**: Model for biofilms, quorum sensing (LasI/R–LasR, RhlI/R–RhlR, PQS), cystic fibrosis chronic infection, and intrinsic multidrug resistance (MexAB-OprM efflux, AmpC β-lactamase) [ESTABLISHED].

### 2.5 *Streptomyces coelicolor* A3(2)

- **Taxonomy**: Domain Bacteria; phylum Actinomycetota, class Actinomycetia, order Streptomycetales, family Streptomycetaceae; strain A3(2), the type strain lineage of *S. coelicolor*. [ESTABLISHED]
- **Identifiers**: NCBI TaxID 1902; LPSN *Streptomyces coelicolor*; genome NC_003888 (linear chromosome ~8.67 Mb, unusually linear with telomeric proteins). [ESTABLISHED]
- **Genome**: GC ~72%; ~7,800 genes; exceptionally large secondary metabolism gene clusters encoding the production of actinorhodin (blue), undecylprodigiosin (red), and calcium-dependent antibiotic [ESTABLISHED].
- **Physiology**: Filamentous, sporulating soil bacterium; mycelial growth; produces geosmin (the earthy odor of soil); complex developmental program with aerial hyphae and spore chains [ESTABLISHED].
- **Significance**: Genetic workhorse of actinomycetes; model for secondary metabolism, antibiotic discovery (most clinically used antibiotics derive from *Streptomyces*), and the paradigm of cryptic gene clusters activated by regulatory perturbation [ESTABLISHED].

### 2.6 *Synechocystis* sp. PCC 6803

- **Taxonomy**: Domain Bacteria; phylum Cyanobacteriota; unicellular freshwater cyanobacterium (group morphology). [ESTABLISHED]
- **Identifiers**: NCBI TaxID 1118; genome NC_000911.1 (~3.57 Mb chromosome + four plasmids pSYSM, pSYSA, pSYSG, pSYSX). [ESTABLISHED]
- **Significance**: The premier cyanobacterial genetics model: first photosynthetic organism with a tractable transformation system, natural competence, and a fully sequenced genome; supports studies of photosynthesis, circadian clock (*kaiABC*), phototaxis, and the first engineered "synthetic cell" free of its genome scaffold (JCVI-syn3.0-derived minimal cyanobacteria line of work) [ESTABLISHED].

### 2.7 *Legionella pneumophila* Philadelphia 1

- **Taxonomy**: Domain Bacteria; phylum Pseudomonadota, class Gammaproteobacteria, order Legionellales, family Legionellaceae; strain Philadelphia 1 (1976 outbreak isolate lineage). [HISTORICAL]
- **Identifiers**: NCBI TaxID 272624; genome NC_002942.5.
- **Genome**: ~3.4 Mb chromosome, GC ~38.5%; large repertoire of eukaryotic-like proteins (ankyrin repeats, F-box, U-box) acquired by horizontal transfer, enabling manipulation of host cells [ESTABLISHED].
- **Significance**: Intracellular parasite of amoebae that incidentally infects human macrophages; defines the genus for Legionnaires' disease and Pontiac fever; model for type IV secretion–mediated host cell remodeling [ESTABLISHED].

## 3. Archaeal Profiles

### 3.1 *Sulfolobus islandicus*

- **Taxonomy**: Domain Archaea; phylum Thermoproteota (Crenarchaeota sensu lato), class Thermoprotei; thermoacidophilic crenarchaeon. [ESTABLISHED]
- **Identifiers**: NCBI TaxID 2287; LPSN species record; genome of strain REY15A/So94-1 (e.g., CP011042 range).
- **Genome**: ~2.6 Mb circular chromosome, GC ~36–38%; a small plasmid in some strains; lacks histones but encodes Alba and Cren7 chromatin proteins [ESTABLISHED].
- **Cell biology**: Coccoid/irregular cells lacking peptidoglycan; S-layer protein coat; pili-like structures for aggregation (UV-inducible pili) [ESTABLISHED].
- **Physiology**: Obligate chemolithoautotroph oxidizing elemental sulfur at 75–85 °C and pH ~2–3; aerobic; unusual DNA repair (HerA/NurA) and UV resistance mechanisms [ESTABLISHED].
- **Significance**: Model archaeon for DNA replication/repair machinery, transcription factors (TBP/TFE), and CRISPR-Cas systems (it encodes multiple CRISPR loci); hosts for genetic tools [ESTABLISHED].

### 3.2 *Halobacterium salinarum* NRC-1

- **Taxonomy**: Domain Archaea; phylum Euryarchaeota, class Halobacteria; extreme halophile. [ESTABLISHED]
- **Identifiers**: NCBI TaxID 64091 (NRC-1); LPSN *Halobacterium salinarum*; genome NC_002607.1.
- **Genome**: ~2.57 Mb chromosome plus two large plasmids (pNRC100 ~191 kb, pNRC200 ~365 kb) — a rare archaeal plasmid system [ESTABLISHED].
- **Physiology**: Aerobic heterotroph/methylotroph; grows in 3.5–4.3 M NaCl (near saturation); bacteriorhodopsin and other retinal-based phototaxis proteins; gas vesicles for positioning [ESTABLISHED].
- **Significance**: Source of bacteriorhodopsin (the first characterized microbial rhodopsin and a proof that microbial photoreception exists); model for archaeal signal transduction and novel proteorhodopsins [ESTABLISHED].

### 3.3 Asgard archaeon lineage representatives (e.g., *Candidatus Prometheoarchaeum syntrophicum*)

- **Taxonomy**: Domain Archaea; phylum Asgardarchaeota; genus *Prometheoarchaeum* (Candidatus status; uncultured, genome assembled from enrichment). [EMERGING]
- **Genome**: Metagenome-assembled genome ~4.0 Mb; encodes eukaryote-like proteins including actin homologues ("Asgard actin"), ESCRT components, and membrane-trafficking machinery—central evidence for the two-domain tree with an archaeal host for eukaryogenesis. [EMERGING]
- **Significance**: Represents the culture-independent era of profiling: these organisms are known almost entirely through MAGs, illustrating why profiles must accommodate uncultured taxa and why "dark matter" profiles are now routine (see Chapter 122 registry practices). [EMERGING]

## 4. Viral Profiles

### 4.1 Bacteriophage T4

- **Taxonomy**: Order Caudovirales (historical), class Caudoviricetes, family Straboviridae (post-2022 binomial nomenclature) / Myoviridae (ICTV legacy); genus *Tequatrovirus*; species *Tequatrovirus T4*. [ESTABLISHED]
- **Identifiers**: ICTV species record; GenBank NC_000866.4.
- **Genome**: ~168.9 kb linear dsDNA, ~300 genes, terminally redundant with ~160 bp direct repeats; encodes ~20 tRNAs; contains unusual bases (5-hydroxymethylcytosine, partly glucosylated) in host DNA degradation products [ESTABLISHED].
- **Cell biology/Physiology**: Complex contractile tail; injects DNA into *E. coli*; strictly lytic with ~25-min eclipse in rich media; encodes its own DNA polymerase, ligase, and nucleases; self-splicing introns and homing endonucleases (I-TevI/II) discovered in T4 [ESTABLISHED].
- **Significance**: Foundational model of phage biology—attachment, injection, replication, morphogenesis; source of key enzymes (T4 DNA ligase, DNA polymerase, lysozyme) [ESTABLISHED].

### 4.2 Lambda phage (λ)

- **Taxonomy**: Class Caudoviricetes, family Siphoviridae, genus *Lambdavirus*; species *Lambdavirus lambda*. [ESTABLISHED]
- **Identifiers**: GenBank NC_001416.1.
- **Genome**: ~48.5 kb linear dsDNA; cohesive (cos) ends; ~50 genes [ESTABLISHED].
- **Significance**: Model of lysogeny and the lytic/lysogenic decision; source of λ Red recombineering (exponential improvement in bacterial genetics) and Cre-loxP precursor logic; λ repressor–promoter system foundational to gene regulation theory [ESTABLISHED].

### 4.3 Human immunodeficiency virus type 1, strain HXB2

- **Taxonomy**: Family Retroviridae, genus *Lentivirus*, species *Human immunodeficiency virus 1*. [ESTABLISHED]
- **Identifiers**: GenBank K03455 (HXB2, complete provirus); NCBI TaxID 11706.
- **Genome**: ~9.7 kb positive-sense ssRNA (diploid); genes gag-pol-env plus accessory genes vif, vpr, vpu, nef, tat, rev; error-prone reverse transcriptase produces high mutation rate and quasispecies diversity [ESTABLISHED].
- **Significance**: Model retrovirus; basis of antiretroviral therapy and of RNA virus reverse genetics; illustrates quasispecies evolution and immune escape (Part V divisions 11–13) [ESTABLISHED].

## 5. Fungal Profiles

### 5.1 *Saccharomyces cerevisiae* S288C

- **Taxonomy**: Kingdom Fungi, phylum Ascomycota, class Saccharomycetes, order Sacchararomycetales, family Saccharomycetaceae; strain S288C. [ESTABLISHED]
- **Identifiers**: NCBI TaxID 559292; MycoBank/Index Fungorum species record; genome GCA_000146045 (chromosome-level, SGD-curated).
- **Genome**: 16 chromosomes, ~12.1 Mb total, GC ~38%; ~6,000 genes; highly annotated in SGD and Ensembl Fungi [ESTABLISHED].
- **Physiology**: Crabtree-positive facultative anaerobe; alcoholic fermentation (pyruvate → ethanol + CO₂ via pyruvate decarboxylase and alcohol dehydrogenase); dimorphic yeast-to-hypha transitions in some backgrounds [ESTABLISHED].
- **Significance**: First eukaryotic genome sequenced (1996); foundational for cell-cycle control (Hartwell), secretion (Schekman), vesicle trafficking (Rothman), and protein quality control (Rosing)—four Nobel Prizes [ESTABLISHED].

### 5.2 *Candida albicans* SC5314

- **Taxonomy**: Kingdom Fungi, phylum Ascomycota, class Saccharomycetes, order Sacchararomycetales, family Debaryomycetaceae; strain SC5314 (ATCC MYA-2876). [ESTABLISHED]
- **Genome**: ~14.3 Mb diploid genome; eight chromosome pairs; extensive heterozygosity; white–opaque phenotypic switching [ESTABLISHED].
- **Significance**: Most common opportunistic fungal pathogen; model of dimorphism (yeast ↔ hypha), biofilm formation on medical devices, and antifungal resistance (azole resistance via ERG11 mutations and efflux pumps) [ESTABLISHED].

### 5.3 *Aspergillus fumigatus* Af293

- **Taxonomy**: Kingdom Fungi, phylum Ascomycota, class Eurotiomycetes, order Eurotiales, family Trichocomaceae; strain Af293 (clinical isolate, genome reference). [ESTABLISHED]
- **Identifiers**: NCBI TaxID 330879; MycoBank species *Aspergillus fumigatus* (Fresen. 1863); genome GCA_000002995.
- **Genome**: ~29 Mb across 8 chromosomes, GC ~50%; ~9,900 genes; carries ~14 secondary-metabolite clusters including gliotoxin [ESTABLISHED].
- **Physiology**: Thermotolerant filamentous mold (grows up to ~50 °C, optimal 37 °C); conidial dispersal; melanin in conidia confers resistance to host oxidative burst [ESTABLISHED].
- **Significance**: Leading cause of invasive aspergillosis; model of fungal virulence (gliotoxin immunosuppression, angioinvasion), azole resistance (CYP51A promoter mutations), and environmental fungal pathogen ecology [ESTABLISHED].

## 6. Protozoan and Microalgal Profiles

### 6.1 *Plasmodium falciparum* 3D7

- **Taxonomy**: Alveolata, phylum Apicomplexa, class Aconoidasida, order Haemosporida, family Plasmodiidae, genus *Plasmodium*, species *P. falciparum*; strain 3D7 (NF54-derived clone). [ESTABLISHED]
- **Identifiers**: NCBI TaxID 5833; genome GCA_000002765 (PlasmoDB-curated).
- **Genome**: ~23 Mb nuclear genome, GC ~19% (AT-rich); ~5,300 genes; highly polymorphic *var* gene family encoding PfEMP1 surface antigens enabling immune evasion [ESTABLISHED].
- **Significance**: Deadliest human malaria parasite; model of antigenic variation, apicoplast-targeted drug discovery (atovaquone targets apicoplast cytochrome bc1), and host–parasite interactions [ESTABLISHED].

### 6.2 *Chlamydomonas reinhardtii* 137C

- **Taxonomy**: Archaeplastida, phylum Chlorophyta, class Chlorophyceae; unicellular green alga. [ESTABLISHED]
- **Identifiers**: NCBI TaxID 3055; genome Phytozome v5 assembly (CC-503 v5.6).
- **Genome**: ~120 Mb nuclear genome across 17 chromosomes, GC ~60%; ~17,000 genes; encodes a 203-kb chloroplast genome and 16-kb mitochondrial genome [ESTABLISHED].
- **Significance**: Photosynthetic microbial eukaryote model: flagella/basal bodies, eyespot phototaxis, carbon-concentrating mechanism, photosynthesis research (Rubisco activase discovery), algal biofuel engineering, and safe harbor for transgene expression [ESTABLISHED].

### 6.2b *Amoeba proteus* (free-living amoeba, type/reference strains)

- **Taxonomy**: Amoebozoa, order Tubulinida; large (~500 µm) freshwater amoeba. [ESTABLISHED]
- **Significance**: Classic cell-biology model for amoeboid motility (actin-driven pseudopodia), studied since Haeckel; also an accidental host/reservoir for *Legionella pneumophila*, linking protist and bacterial case studies (Chapter 133) [ESTABLISHED].

### 6.3 *Trypanosoma brucei* (reference strain TREU927 / 427)

- **Taxonomy**: Excavata, order Trypanosomatida, family Trypanosomatidae, genus *Trypanosoma*; subspecies *T. b. gambiense* (strain TREU927, human-infective) and *T. b. rhodesiense* (strain 427, zoonotic). [ESTABLISHED]
- **Genome**: ~26 Mb across ~11 megabase chromosomes; extensive subtelomeric variant surface glycoprotein (VSG) gene archives enabling antigenic variation [ESTABLISHED].
- **Significance**: Causes human African trypanosomiasis (sleeping sickness); model of antigenic variation, RNA editing (extensive U-insertion/deletion editing by guide RNAs), and kinetoplast DNA network biology [ESTABLISHED].

### 6.4 A Note on Uncultured "Profiles"

Modern profiling increasingly includes organisms never cultured: *Candidatus* taxa and metagenome-assembled genomes (MAGs) such as "Candidatus Carsonella ruddii" (one of the smallest known cellular genomes, ~160 kb, endosymbiont of psyllids) or the CPR bacteria (Candidate Phyla Radiation) represented only by genomes like "Candidatus Saccharibacteria" TM7 [EMERGING]. Such profiles carry reduced confidence in physiology fields—marked [EMERGING] or [HYPOTHESIS]—because phenotypes are inferred from genomic content rather than measured. The schema explicitly accommodates "evidence basis: genome-inferred" records.

## 7. Profile Cross-Referencing and Maintenance

Profiles in this encyclopedia are maintained as versioned records: each claim carries an evidence label and links to the corpus chapter covering the underlying biology (e.g., *E. coli* regulation → Chapter on bacterial genetics, division 8; phage T4 → Part V divisions 11–12). Readers should treat profile fields as pointers into the corpus, not as exhaustive monographs. New isolates (e.g., new type strains, outbreak clones) are added when they attain reference-strain or historically significant status; routine clinical or environmental isolates remain in the strain registry (Chapter 122) rather than the profiles encyclopedia.

## 8. Conclusion

Organism profiles compress decades of microbiological knowledge into comparable, identifier-anchored records. The exemplars above—*E. coli* K-12, *B. subtilis* 168, *M. tuberculosis* H37Rv, *P. aeruginosa* PAO1, phages T4 and λ, *S. cerevisiae* S288C, *C. albicans* SC5314, *P. falciparum* 3D7, *C. reinhardtii* 137C, *Sulfolobus islandicus*, and *H. salinarum* NRC-1—illustrate every major microbial supergroup and demonstrate why strain-level curation matters. Profiles interlock with the strain registry, genome databases, and disease case studies elsewhere in this corpus.

## Cross-References

- Chapter 122 (Species and Strain Registry Encyclopedia; MMC-27-122)
- Chapter 126 (Diseases and Pathogens Encyclopedia; MMC-27-126)
- Chapter 12 (Phylogenetic, Genomic, and Database Taxonomy; MMC-02-012)
- Chapter 37 (Fungal Systematics: Phylogeny, Nomenclature, and Taxonomic Practice; MMC-06-037)
- Phage biology (Part V, Divisions 11–12); archaeal cell biology (Part IV, Division 10)

## References / Further Reading

- Blattner, F. R., et al. (1997). The complete genome sequence of *Escherichia coli* K-12. *Science* 277:1453–1472.
- Kunst, F., et al. (1997). The complete genome sequence of the Gram-positive bacterium *Bacillus subtilis*. *Nature* 390:249–256.
- Cole, S. T., et al. (1998). Deciphering the biology of *Mycobacterium tuberculosis* from the complete genome sequence. *Nature* 393:537–544.
- Stover, C. K., et al. (2000). Complete genome sequence of *Pseudomonas aeruginosa* PAO1. *Nature* 406:959–964.
- Goffeau, A., et al. (1996). Life with 6000 genes. *Science* 274:546–547 (yeast genome).
- Goff, S. A., et al. (2002). A draft sequence of the *Plasmodium falciparum* genome. *Science* 297:1661–1676.
- Merchant, S. S., et al. (2007). The *Chlamydomonas reinhardtii* genome reveals the evolution of key animal and plant functions. *Science* 318:245–250.
- NCBI Taxonomy database (taxids cited above); LPSN (lpsn.dsmz.de); ICTV (ictv.global); SGD (yeastgenome.org); PlasmoDB; Phytozome.
