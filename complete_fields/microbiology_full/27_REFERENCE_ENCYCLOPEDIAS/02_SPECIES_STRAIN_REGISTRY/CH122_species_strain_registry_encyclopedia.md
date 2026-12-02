---
domain_id: MMC-27-122
title: "Species and Strain Registry Encyclopedia: Nomenclature, Type Strains, and Culture Collections"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p27-28
keywords: [strain registry, species registry, type strain, culture collection, ATCC, DSMZ, NCTC, BacDive, StrainInfo, LPSN, NCBI TaxID, GTDB, ICTV species demarcation, nomenclature]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/27_REFERENCE_ENCYCLOPEDIAS/02_SPECIES_STRAIN_REGISTRY/CH122_species_strain_registry_encyclopedia.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Species and Strain Registry Encyclopedia: Nomenclature, Type Strains, and Culture Collections

## Abstract

Microbial identity exists at two nested levels: the species (a taxonomic construct defined by nomenclatural rules and, increasingly, genome-based criteria) and the strain (an individual isolate propagated in a collection). This encyclopedia chapter documents the registry infrastructure that anchors microbial identity: nomenclatural codes (ICNP, ICTV), authoritative name lists (LPSN, ICTV Master Species List, MycoBank, Index Fungorum), type-strain repositories (DSMZ, ATCC, NCTC, JCM, CIP, BEI), strain-level databases (BacDive, StrainInfo, PATRIC/BV-BRC), and genome-based species frameworks (GTDB, CheckM completeness). It explains naming conventions (genospecies, Candidatus, pathovar/serovar), registry curation workflows, quality-control problems (misidentified strains, contamination), and how this corpus links registry records to organism profiles, genomes, and disease records.

## Keywords

strain registry, species registry, type strain, culture collection, ATCC, DSMZ, NCTC, JCM, CIP, BacDive, StrainInfo, LPSN, NCBI TaxID, GTDB, species demarcation, Candidatus, nomenclatural type

## 1. Why a Registry Layer Is Necessary

Microbial taxonomy is revisionist: names are redefined as phylogenetic evidence accumulates, synonyms accumulate, and a single species name may have referred to several historically distinct groups [ESTABLISHED]. Meanwhile, virtually all experimental microbiology is performed on strains—*E. coli* K-12 MG1655, *M. tuberculosis* H37Rv, *S. aureus* NCTC 8325—whose exact provenance determines reproducibility [ESTABLISHED]. A registry layer provides:

1. **Persistent identifiers** independent of changing binomial names.
2. **Provenance chains** from isolate → collection accession → published genome → literature.
3. **Reproducibility anchors** for methods, disease diagnostics, and industrial fermentations.

The registry is therefore the identity backbone of this encyclopedia (Part XXVII) and feeds the knowledge graph entities *Species*, *Strain*, *Taxon*, and *Genome* (see Part XXX, Division 78).

The registry layer exists because names are revisionist while strains are permanent. Modern curation workflows combine culture-based authentication (MALDI-TOF MS, biochemical panels), sequence-based verification (16S rRNA gene, whole-genome ANI against reference clusters), and metadata reconciliation across collections—three independent evidentiary layers that together catch most misidentification events [ESTABLISHED].

### 1.1 Registry principles

1. **Names change; accessions persist.** A collection accession (DSM, ATCC, NCTC) is never reassigned; the name attached to it may change.
2. **Two-deposition rule.** ICNP requires type strains in two collections in different countries, giving redundancy against loss.
3. **Sequence anchors everything.** Modern registries attach genome assemblies to strain records so that identity can be verified computationally even when cultures are unavailable.
4. **Provenance is metadata.** Where, when, and by whom a strain was isolated is part of the record, not an annotation.

## 2. Species-Level Registry Systems

### 2.1 Nomenclatural frameworks

- **Prokaryotes — ICNP**: The International Code of Nomenclature of Prokaryotes (formerly the Bacteriological Code) governs valid publication of names; the *List of Prokaryotic names with Standing in Nomenclature* is curated at LPSN (List of Prokaryotic names with Standing in Nomenclature, lpsn.dsmz.de) [ESTABLISHED]. Valid publication requires a description in a recognized journal (or, since 2020 rule changes, effective publication in a DOI-registered journal), a proposed name with etymology, and deposition of a type strain in two collections in different countries [ESTABLISHED]. The semiannual *Validation List* (published in IJSEM) confirms names that appeared in Validation List–eligible publications; names that fail validation remain "Candidatus"-like unpublished or are later rejected [ESTABLISHED].
- **Viruses — ICTV**: The International Committee on Taxonomy of Viruses assigns binomial species names (since 2021) and maintains the Master Species List and species demarcation criteria (e.g., >95% nucleotide identity over genome length for many families, or protein-level criteria) [ESTABLISHED].
- **Fungi — ICNafp**: Governed by the International Code of Nomenclature for algae, fungi, and plants; sanctioned names are tracked in MycoBank and Index Fungorum/Fungal Names [ESTABLISHED]. The "one fungus, one name" rule (effective 2013, Melbourne Code) abolished dual teleomorph/anamorph naming [ESTABLISHED].
- **Protozoa and microalgae**: Nomenclature follows the ICN for eukaryotes; taxonomic practice is less centralized, with specialist compendia (e.g., AlgaeBase for microalgae) serving as de facto registries [ESTABLISHED].

### 2.2 Genome-based species frameworks

- **GTDB (Genome Taxonomy Database)**: Reclassifies prokaryotic diversity from genome sequences; defines species clusters (typically ~95% Average Nucleotide Identity, ANI, as operational proxy) and proposes hundreds of new genera; releases periodic GTDB-Tk classification and a redelimited taxonomy distinct in places from LPSN [ESTABLISHED]. Conflicts between GTDB species and LPSN names are a known, documented feature requiring care in the registry [ESTABLISHED].
- **ANI and digital DNA–DNA hybridization (dDDH)**: Species boundaries for prokaryotes are operationalized by ANI (~95–96% for same species, with subspecies ~98.5%) and dDDH (~70% genome similarity) thresholds; these are registry-adjacent standards rather than code-mandated criteria [ESTABLISHED].
- **Candidatus taxa**: For organisms known only from sequence data (e.g., "Candidatus Prometheoarchaeum syntrophicum"), names are provisional and must be italicized with the Candidatus prefix; the registry marks these as sequence-only [ESTABLISHED].

### 2.3 Special-name categories the registry must handle

- **Pathovars and pathotype designators**: *Pseudomonas syringae* pv. *tomato* (type III secretion–dependent virulence), enterohemorrhagic *E. coli* (EHEC), Shiga toxin–producing *E. coli* (STEC)—regulated under ICNP Appendix rules but increasingly applied at strain level rather than species level [ESTABLISHED].
- **Serovars**: *Salmonella enterica* serovar Typhimurium, *Leptospira interrogans* serovars—maintained by antigenic schemes (Kauffmann–White for *Salmonella*) with strain-level antigenic formulas [ESTABLISHED].
- **Biovars, formae speciales, and host-adapted lineages**: e.g., *Agrobacterium tumefaciens* biovars; registry records preserve these infrasubspecific labels alongside core strain IDs [ESTABLISHED].
- **Cryptic and sibling species**: morphologically identical but genetically distinct species (e.g., *Saccharomyces cerevisiae* vs. *S. paradoxus*; the *Mycobacterium tuberculosis* complex members *M. bovis*, *M. africanum*, *M. microti*, *M. caprae*, *M. pinnipedii*, *M. orygis*, *M. mungi*) require sequence-level discrimination [ESTABLISHED].

## 3. Strain-Level Registry Systems

### 3.1 Culture collections as primary registries

| Collection | Scope | Examples |
|---|---|---|
| ATCC (American Type Culture Collection) | Broad; bacteria, fungi, viruses, cell lines | *E. coli* K-12 derivatives; *S. aureus* NCTC strains distributed via ATCC |
| DSMZ (German Collection of Microorganisms and Cell Cultures) | Prokaryotes, fungi, phages; operates BacDive | Type strains for most described prokaryotes; holds DSM accession numbers |
| NCTC (National Collection of Type Cultures, UK) | Pathogenic/reference strains | *S. aureus* NCTC 8325, *E. coli* NCTC 9001 |
| JCM / NBRC / CIP / IFO | Regional collections (Japan, France) | Satisfy ICNP two-country deposition rule |
| BEI Resources / ATCC VR | Viruses, reagents | SARS-CoV-2 isolates, HIV reagents |

[ESTABLISHED]

### 3.2 Aggregator databases

- **BacDive** (Bacterial Diversity Metadatabase): strain-centric records from DSMZ and partners; ~70,000+ strains with phenotypic, MALDI-TOF, and genome data; each strain gets a BacDive identifier (e.g., DSMZ strain DSM 40213) [ESTABLISHED].
- **StrainInfo** (straininfo.net): cross-collection strain synonym resolution—one isolate may carry different accession numbers at different collections (e.g., *E. coli* K-12 MG1655 also appears under CGSC and CGSC-equivalent identifiers) [ESTABLISHED].
- **PATRIC/BV-BRC** (Bacterial and Viral Bioinformatics Resource Center): genome-centric strain records with taxonomy, AMR genes, phenotype; BV-BRC strain identifiers (e.g., "83332.12" for *M. tuberculosis* H37Rv) [ESTABLISHED].
- **NCBI Taxonomy + BioSample/Assembly**: TaxID for taxa; BioSample accessions (SAMN/SAMD/SAMEA) for individual samples; Assembly accessions (GCA/GCF) for genome assemblies; SRA run accessions for raw reads [ESTABLISHED].

### 3.3 Sequence archives and identifier schemes

Beyond culture collections, the modern registry is anchored in sequence archives:

- **NCBI**: TaxID (taxonomy), BioSample (SAMN/SAMD/SAMEA/SERS accessions), Assembly (GCA_/GCF_ prefixes; GCF denotes RefSeq-curated), SRA (SRR/ERR/DRR run accessions), and Pathogen Detection isolates.
- **ENA/EBI**: mirror accessions (ERS/ERA/ERX) fully interoperable with NCBI.
- **DDBJ**: Japanese mirror completing the INSDC triad.
- **Strain-specific resources**: BV-BRC genome records, PATRIC legacy IDs, MicroScope (TBR/ToxoDB/PlasmoDB/FungiDB/VectorBase) for eukaryotic pathogens, and organism-specific databases (EcoCyc/RegulonDB for *E. coli*, TubercuList for *M. tuberculosis*, SGD for yeast, TAIR for plants—though plant microbiology lies outside this corpus's core) [ESTABLISHED].

The practical consequence: a single well-documented strain record may carry ten or more accessions across collections and archives; the registry's job is equivalence mapping, not deduplication to a single number [ESTABLISHED].

## 3.5 Registry Data Model

A strain registry record can be represented schematically as:

```
StrainRecord {
  strain_id: "DSM 40213"            # primary accession
  synonyms: ["B. subtilis 168", "BGSC 1A1", "CGSC ..."]
  species: "Bacillus subtilis"
  taxid: 224308
  collection: DSMZ
  isolation: {source: "soil/unknown", date: "pre-1946", depositor: "Burkholder"}
  preservation: "lyophilized; -80 °C glycerol stock"
  genome: {assembly: "GCF_000009045.2", biosample: "SAMN...", sra: "SRR..."}
  publications: [PMIDs linking deposit to description]
  quality_flags: [contamination_screened, maldi_verified]
  history: [passage_events, renames]
}
```

[ESTABLISHED] This mirrors BacDive and BV-BRC schemas; corpus entries should retain the same fields so that registry links are machine-actionable.

## 4. Strain Naming Conventions and Identifiers

- **Binomial + strain designator**: *Salmonella enterica* serovar Typhimurium strain LT2; *Bacillus subtilis* 168; *Escherichia coli* O157:H7 EDL933 [ESTABLISHED].
- **Infrasubspecific ranks**: pathovar (pv.), serovar, biovar, forma specialis—regulated by ICNP for prokaryotes but historically chaotic; registry notes that these ranks are below species and not universally formalized [ESTABLISHED].
- **Sequence-only and provisional names**: "Candidatus" for prokaryotes (e.g., "Candidatus Carsonella ruddii"), "Candidatus" is also used in virus taxonomy for uncultured species [ESTABLISHED].
- **Culture-collection accession**: DSM 40213, ATCC 25922 (*E. coli* QC strain), NCTC 8325—these are permanent and never reused [ESTABLISHED].

## 4.5 Registry History and Institutional Landscape

Culture collections predate formal taxonomy: early collections (the Centraalbureau voor Schimmelcultures, CBS, founded 1904 in the Netherlands; the USDA collection; the UK National Collection) accumulated isolates used to define species. The ICNP two-country deposition rule was designed so every valid name has at least two independent back-up custodies [HISTORICAL]. Modern megacollections (ATCC ~ tens of thousands of strains; DSMZ ~ tens of thousands; NCTC ~ tens of thousands) operate under quality-management systems with documented preservation, authentication, and distribution policies [ESTABLISHED]. Virus collections (ATCC VR, BEI Resources) distribute categorized reagents under biosafety frameworks; many Select Agent strains have restricted distribution [ESTABLISHED].

## 4.6 Preservation and Custody Standards

Standard preservation methods include lyophilization (freeze-drying), cryopreservation in liquid nitrogen or −80 °C glycerol stocks, and serial transfer on agar for organisms that do not tolerate freezing [ESTABLISHED]. Collections maintain multiple lots per strain and periodic viability testing; a registry accession is only as reliable as its preservation chain. Genetically engineered strains are typically not deposited to public collections without explicit authorization due to dual-use considerations (see Part XXV, Divisions 59–60) [ESTABLISHED].

## 4.7 Taxonomic Revision Events the Registry Must Track

- **Shigella–Escherichia consolidation**: molecular phylogenetics showed *Shigella* species nested within *E. coli*; many authorities now treat Shigella as *E. coli* pathovars/serogroups, though clinical nomenclature retains "Shigella" for diagnosis [ESTABLISHED, CONTESTED naming practice].
- **Genus-level reassignments**: *Bacillus* sensu lato was split into *Geobacillus*, *Paenibacillus*, *Lysinibacillus*, etc.; *Clostridium* sensu lato into *Clostridioides* (e.g., *C. difficile* → *Clostridioides difficile*) and related genera [ESTABLISHED].
- **Fungal teleomorph merges**: e.g., *Aspergillus* anamorph names (*Neosartorya*, *Emericella*) merged under one-fungus-one-name [ESTABLISHED].

The registry handles these by keeping the accepted name current while preserving the historical name as a synonym with a "formerly known as" timestamp—essential for literature retrieval.

## 5. Registry Curation in Practice

A well-formed registry record for a strain includes: collection accession(s), original isolation source and date, depositor, passage history, preservation method (lyophilization, −80 °C glycerol, cryopreservation), genome accession(s), associated publications, and quality flags. Curation issues that the registry must handle:

- **Misidentification**: MALDI-TOF and 16S/ANI re-screening regularly reveal collection strains mislabeled at species level (documented historically for many collections; e.g., numerous *Bacillus* and *Pseudomonas* mislabels) [ESTABLISHED].
- **Contamination**: Mixed cultures detected by genome assembly anomalies; some historic "axenic" strains carry cryptic contaminants [ESTABLISHED].
- **Passage drift**: Serial passage changes phenotype (e.g., *M. tuberculosis* H37Rv loses virulence determinants relative to H37Ra/H37Rv relative comparisons; laboratory strains accumulate mutations—*E. coli* K-12 lost ~300 kb relative to wild-type ancestors) [HISTORICAL, ESTABLISHED].
- **Synonym resolution**: StrainInfo-style equivalence classes prevent duplicate records of the same isolate [ESTABLISHED].

## 5.1 Authentication Workflows

Collections authenticate incoming and outgoing strains by several routes: MALDI-TOF mass spectrometry (species-level for common isolates, database-dependent), 16S rRNA or housekeeping-gene sequencing for bacteria, ITS sequencing for fungi, and increasingly whole-genome sequencing for high-value deposits. StrainInfo and BacDive record these authentication results; a strain whose genome ANI falls below ~95% against its labeled species reference is flagged for re-identification [ESTABLISHED]. The registry therefore stores not only the strain but the evidence that its label is correct.

## 5.2 Regulated and Restricted Strains

A small but important registry class comprises agents under biosecurity frameworks: the U.S. CDC/USDA Select Agent and Toxin List and equivalent national regulations restrict distribution of strains such as *Bacillus anthracis* Ames, *Yersinia pestis* CO92, *Francisella tularensis* SCHU S4, and variola virus DNA. Registries handle these via restricted-access records—metadata visible, material distribution gated by authorization and institutional biosafety committees [ESTABLISHED]. Gain-of-function–derived strains carry additional provenance documentation requirements under evolving policy frameworks [EMERGING]. See Part XXV (Divisions 59–60) for biosafety governance.

## 6. Exemplars of Registry Records

- **ATCC 25922** (*Escherichia coli*): standard quality-control strain for antimicrobial susceptibility testing and media QC; registry record lists all synonymous accessions [ESTABLISHED].
- **DSM 40213 / strain 168** (*Bacillus subtilis*): deposited by Burkholder at NRRL and maintained at DSMZ; the reference genome's strain provenance traces through CGSC/BGSC collections [ESTABLISHED].
- **NCTC 8325** (*Staphylococcus aureus*): restriction-modification–proficient derivative used for phage work; multiple sub-strains (8325-4, RN4220 with restored transformability) carry distinct registry records [ESTABLISHED].
- **DSM 20547 / PG-01** type strain patterns: for every validly published species, at least two collection accessions exist; LPSN cross-links them [ESTABLISHED].
- **SARS-CoV-2 isolate records**: BEI Resources and WHO collaborating centers distribute characterized isolates (e.g., hCoV-19/USA-WA1/2020 lineage B.1); each carries GISAID EPI_ISL accessions alongside collection IDs—illustrating viral registry dual-track (culture + sequence) practice [ESTABLISHED].
- **Plasmodium falciparum 3D7**: maintained by MR4/BEI and in continuous culture; the reference genome (PlasmoDB) links strain 3D7 to NF54 parent clone lineage, demonstrating eukaryotic-pathogen registry practice where "strain" granularity is clone-level [ESTABLISHED].

## 6.5 Virus and Fungal Registry Particularities

- **Viruses**: ICTV demarcation is family-specific (e.g., ~95% nucleotide identity across the genome for many DNA virus families; different criteria for segmented RNA viruses where reassortment complicates identity). Strain-level records are maintained by repositories such as the WHO collaborating centers and strain collections (e.g., BEI Resources SARS-CoV-2 panel) [ESTABLISHED].
- **Fungi**: Live cultures are held by CBS (now Westerdijk Fungal Biodiversity Institute), IMI (CABI), ATCC, and specialist collections; reference strains include *Candida albicans* SC5314 (ATCC MYA-2876), *Aspergillus fumigatus* Af293, and *Cryptococcus neoformans* H99 [ESTABLISHED]. Molecular databases MycoBank and Index Fungorum/Fungal Names record nomenclatural acts and typifications [ESTABLISHED].
- **Protozoa and microalgae**: Living collections are smaller and specialized (e.g., ATCC protist collections, CCAP for algae and protozoa, the Malaria Research and Reference Reagent Resource, MR4, for *Plasmodium* strains). Registry granularity is coarser; strain provenance often rests on publication records rather than a single accession [ESTABLISHED].

## 7. Interoperability and Corpus Integration

The registry layer maps cleanly onto the corpus knowledge graph: each *Strain* entity carries collection accessions and BioSample/Assembly IDs; each *Species* entity carries LPSN/ICTV/MycoBank IDs and GTDB cluster affiliation; genome entities link to SRA runs. Curators should record taxonomic revisions as explicit *evolves_from*/synonym relations rather than overwriting history. Where LPSN and GTDB disagree on species boundaries, the registry retains both classifications with provenance rather than forcing consensus [ESTABLISHED practice].

## 7.5 Worked Example: Resolving an Ambiguous Strain Citation

Consider the citation "*Staphylococcus aureus* Newman." Registry resolution proceeds: (i) the name resolves to species *S. aureus* (LPSN; type strain NCTC 8325 lineage context); (ii) strain "Newman" is a clinical isolate (ATCC BA-00012 / NCTC 8172 lineage reported) used extensively in pathogenesis studies because it carries a functional *spa* and is transformable; (iii) synonyms are merged via StrainInfo/BacDive; (iv) the record links to genomes GCA_000013425 (Newman) and associated MRSA literature; (v) quality flags note that Newman is methicillin-susceptible laboratory strain distinct from USA300 epidemic clones [ESTABLISHED]. This illustrates the registry's core function: turning a two-word citation into a unique, quality-flagged entity.

## 7.6 Scale and Coverage Statistics

Authoritative registries operate at scale: LPSN tracks on the order of 20,000+ validly published prokaryotic names; GTDB clusters >100,000 bacterial and archaeal genomes into species-level bins; BacDive indexes >70,000 strains; BV-BRC indexes millions of genome records. Coverage is highly uneven: a handful of species (*E. coli*, *S. aureus*, *M. tuberculosis*, *S. cerevisiae*, major viruses) dominate records, while most described species have only their type-strain genome and minimal phenotype data [ESTABLISHED]. The registry therefore must represent both deep records (hundreds of strains per species) and shallow records (name + type strain + one genome).

## 8. Additional Registry Records: Genomes, Restricted Agents, and Cross-Domain Strains

The following additional registry exemplars illustrate the breadth of identifier practice across prokaryotes, viruses, fungi, and eukaryotic pathogens. Each record shows how a single strain resolves across culture collections, genome archives, and organism-specific databases [ESTABLISHED].

### 8.1 Bacterial registry records

- ***Salmonella enterica* serovar Typhi CT18**: the canonical typhoid reference genome (GCA_000007505.2; BioSample SAMN00004463); carries the Vi capsular antigen locus and the typhoid toxin genes *pltAB*; serovar-level registry uses Kauffmann–White antigenic formula 9,12:d:- and WGS-based SNP typing rather than culture-based serotyping for outbreak linkage [ESTABLISHED].
- ***Klebsiella pneumoniae* MGH78578**: hypervirulent clinical isolate (GCA_000008865.2) with capsule type K2 and aerobactin siderophore locus *iucABCD*; registry record links plasmid-borne resistance/virulence determinants (IncFIIk-type plasmids) to specific BioSample accessions [ESTABLISHED].
- ***Vibrio cholerae* N16961**: El Tor O1 reference strain (GCA_000006745.1); ATCC 39315/ DSM 19663 equivalents; genome encodes CTXφ prophage (*ctxAB*) and TCP pilus (*tcp* operon); registry distinguishes O1 classical vs El Tor biotypes by *gyrA*/*parC* and toxin profiles [ESTABLISHED].
- ***Listeria monocytogenes* EGD-e**: laboratory reference strain (ATCC 15313 / NCTC 17394); genome GCA_000196815.2; used for virulence studies (*listeriolysin O* *hly*, internalin *inlA/inlB*); registry links it to the EGD lineage used in foodborne outbreak tracing [ESTABLISHED].
- ***Clostridioides difficile* 630**: epidemic PCR ribotype 027 reference strain (ATCC BAA-3231); genome GCA_000007085.1; carries the 629-kb PaLoc pathogenicity island encoding toxins A/B and binary toxin CDT; registry notes PCR ribotype designations as infraspecific labels with specific epidemiological meaning [ESTABLISHED].
- ***Mycobacterium smegmatis* mc²155**: fast-growing nonpathogenic mycobacterial model (ATCC 700084); genome GCA_000030675.1; used as a safe surrogate for mycobacterial genetics and drug screening; registry distinguishes it from *M. tuberculosis* complex despite shared mycolic-acid envelope [ESTABLISHED].
- ***Deinococcus radiodurans* R1**: radiation-resistant reference strain (ATCC 13939); genome GCA_000008445.1; recA-mediated genome reassembly; registry records its use as the genomic benchmark for DNA repair studies [ESTABLISHED].
- ***Shewanella oneidensis* MR-1**: metal-reducing model (ATCC 700899); genome GCA_000013465.1; extracellular electron transfer (MtrCAB, OmcB); registry links it to bioremediation and bioelectrochemical studies [ESTABLISHED].
- ***Cupriavidus necator* H16**: PHA-producing betaproteobacterium (DSM 428 / ATCC 17699); genome GCA_000009485.1; registry records its use as a chassis for bioplastic production and metabolic engineering [ESTABLISHED].
- ***Zymomonas mobilis* ZM4**: high-rate ethanol producer (ATCC 31821 / DSM 165); plasmid pZMO1; registry records its plasmid content and engineered derivatives for biofuel research [ESTABLISHED].
- ***Acinetobacter baumannii* AYE**: early complete A. baumannii genome (GCA_000010485.1) with multiple resistance plasmids; registry links AYE to the MDR outbreak-era isolate collections maintained by ATCC and BEI Resources [ESTABLISHED].
- ***Campylobacter jejuni* 81-176**: clinical isolate used for virulence studies (GCA_000006325.1; genome NC_008787); registry links it to virulence loci (*cdtABC* cytolethal distending toxin, *flaA* flagellin) and MLST clonal complex CC21 [ESTABLISHED].

### 8.2 Viral and eukaryotic-pathogen registry records

- ***Cryptococcus neoformans* H99**: serotype A reference strain (ATCC 208821); genome GCA_000002765-class assemblies curated in FungiDB; registry uses ITS and MLST (7-locus scheme) for isolate typing; links clinical isolates by sequence type (e.g., ST93, ST5) [ESTABLISHED].
- ***Candida glabrata* CBS 138**: haploid yeast reference strain (CBS 138 / ATCC MYA-2950); genome GCA_000004055.2; registry notes the smaller ~12.3 Mb genome and its distinct clade relative to *C. albicans* [ESTABLISHED].
- **Poliovirus Sabin type 1 (LS-c2ab)**: live attenuated vaccine strain distributed by BEI Resources with WHO reference reagents; registry records its neurovirulence reversion history and requires biosafety documentation for distribution [ESTABLISHED].
- **SARS-CoV-2 reference isolate**: GISAID accessions (e.g., EPI_ISL_402125 for hCoV-19/USA-WA1/2020) are the dominant registry layer for COVID-19; BEI Resources and WHO collaborating centers distribute cultured isolates with paired genomic and phenotypic characterization [ESTABLISHED].
- ***Plasmodium berghei* ANKA**: rodent malaria model maintained by BEI Resources/MR4; used for vaccine and drug testing; registry links parasite clone names (ANKA, 17XNL, NY-9) to passage histories [ESTABLISHED].

### 8.3 Registry practice notes for special categories

- **Ancient and historical isolates**: strains recovered from frozen stocks, museum specimens, or archives (e.g., 1918 influenza lung tissue resequenced from permafrost samples; archival *S. enterica* isolates from pre-antibiotic era collections at Statens Serum Institut) carry provenance metadata distinguishing them from modern isolates; sequence-derived genomes from ancient DNA carry damage signatures used for authentication [HISTORICAL/EMERGING].
- **Derived and engineered strains**: laboratory derivatives (e.g., *E. coli* K-12 MG1655 vs. DH5α vs. BL21(DE3); *M. tuberculosis* H37Rv vs. H37Ra) have distinct registry records; the record links them by lineage and documents the engineering/selection history rather than treating them as synonyms [ESTABLISHED].
- **Restricted and dual-use strains**: accessions for select agents remain public at metadata level while material distribution is gated; registry entries for strains such as *Bacillus anthracis* Ames and *Yersinia pestis* CO92 carry biosafety level and regulatory annotations [ESTABLISHED].

### 8.4 Pathogen reference genomes in registry practice

High-priority pathogen genomes illustrate how registry records link strain identity to assembly quality and epidemiological typing [ESTABLISHED]:

- ***Escherichia coli* O157:H7 EDL933**: outbreak-associated reference genome (NC_002655); serotype O157:H7 determined by *rfbE*/*fliC*/*wzy* loci; registry links it to PulseNet PFGE pattern databases and MLST sequence type ST11 complex [ESTABLISHED].
- ***Mycobacterium tuberculosis* CDC1551**: CDC strain used for drug-susceptibility reference; genome NC_002755; registry distinguishes it from H37Rv (drug-susceptible laboratory strain) and H37Ra (attenuated) [ESTABLISHED].
- ***Staphylococcus aureus* USA300_FPR3757**: community-associated MRSA reference strain (GCA_000006385); SCCmec type IV + PVL (*lukS-PV/lukF-PV*) loci; registry links USA300 lineage to NCTC/ATCC accessions [ESTABLISHED].
- ***Streptococcus pneumoniae* TIGR4**: encapsulated serotype 4 clinical isolate (NC_003028); registry links capsule type to conjugate-vaccine serotype coverage [ESTABLISHED].
- ***Neisseria meningitidis* MC58**: hyperinvasive serogroup B isolate (NC_003112); registry links it to MenB vaccine strain coverage and MLST clonal complex ST-11 [ESTABLISHED].
- ***Haemophilus influenzae* Rd KW20**: nonencapsulated type b (Hib) ancestor; genome NC_000921; first free-living bacterial genome sequenced (1995) [ESTABLISHED].
- ***Helicobacter pylori* 26695**: reference strain (NC_000915); registry links it to virulence loci (*cagA* pathogenicity island, *vacA* vacuolating cytotoxin) [ESTABLISHED].
- ***Treponema pallidum* Nichols**: syphilis reference strain (NC_000919); cannot be cultured in vitro—registry relies on rabbit-passaged stocks and sequence data [ESTABLISHED].
- ***Borrelia burgdorferi* B31**: Lyme disease reference strain (NC_001318); linear chromosome + ~20 linear plasmids; registry links it to antigenic-variation loci [ESTABLISHED].
- ***Francisella tularensis* SCHU S4**: highly virulent Type A reference strain (GCA_000007125); restricted-access registry record [ESTABLISHED].
- ***Yersinia pestis* CO92**: plague reference strain (NC_003143); registry links it to plasmid-borne virulence genes (pMT1, pPCP1, pCD1) [ESTABLISHED].
- ***Measles vaccine strain Edmonston**: live attenuated vaccine strain (Moraten); distributed by WHO collaborating centers; registry records its passage history and neurovirulence testing [ESTABLISHED].
- ***Vaccinia virus WR**: vaccinia vaccine strain (ATCC VR-119); registry records its use in smallpox eradication and current vaccine research [ESTABLISHED].
- ***Influenza A/California/04/2009 (H1N1pdm09)**: pandemic strain reference (GISAID EPI_ISL_109129-class); registry links it to vaccine seed strains [ESTABLISHED].

### 8.5 Registry crosswalk notes

Each exemplar above resolves across multiple identifier systems simultaneously: a culture-collection accession (ATCC/DSM/NCTC), a BioSample accession (SAMN/SAMD), an Assembly accession (GCA_/GCF_), and organism-specific database IDs (EcoCyc, Pseudomonas Genome Database, TubercuList, PlasmoDB, FungiDB, VectorBase). The registry's equivalence mapping prevents these from being treated as distinct entities; conversely, distinct strains sharing a species name (e.g., *E. coli* K-12 MG1655 vs. O157:H7 EDL933) are kept separate because their genomes, phenotypes, and provenance differ materially. For uncultured or sequence-only taxa (Candidatus lineages, CPR bacteria, Asgard archaea), the registry relies on MAG/SAG accessions and GTDB cluster assignments rather than culture collections—demonstrating that registry practice has expanded beyond viable isolates to include the microbial dark matter recovered by metagenomics and single-cell genomics [ESTABLISHED].

## 9. Conclusion

Species and strain registries convert microbiology from a literature of names into a literature of identifiers. The layered system—nomenclatural codes, LPSN/ICTV/MycoBank lists, culture collections, BacDive/StrainInfo aggregators, NCBI BioSample/Assembly, and GTDB genome clusters—ensures that every profile, genome, and case study in this corpus can be traced to a stable accession. Curation remains a human-plus-algorithm task: misidentification, contamination, and taxonomic revision are permanent features requiring continual re-verification.

## Cross-References

- Chapter 121 (Organism Profiles Encyclopedia; MMC-27-121)
- Chapter 12 (Phylogenetic, Genomic, and Database Taxonomy; MMC-02-012)
- Chapter 130 (Terminology and Concepts Encyclopedia; MMC-27-130)
- Taxonomic databases and identifiers (Part XXX, Division 78); strain/culture databases (Part XXXII, Division 51)

## References / Further Reading

- Parte, A. C. (2018). LPSN — List of Prokaryotic names with Standing in Nomenclature. *Nucleic Acids Research* 46:D1607–D1614.
- Parks, D. H., et al. (2020). A complete domain-to-species taxonomy for Bacteria and Archaea. *Nature Biotechnology* 38:1079–1086 (GTDB).
- Federation of European Microbiological Societies: List of Prokaryotic names with Standing in Nomenclature (LPSN), lpsn.dsmz.de.
- BacDive — The Bacterial Diversity Metadatabase, bacdive.dsmz.de.
- StrainInfo database, straininfo.net.
- International Committee on Taxonomy of Viruses (ICTV), ictv.global.
- MycoBank / Index Fungorum / Fungal Names registries.
- Jain, C., et al. (2018). High throughput ANI analysis of 90K prokaryotic genomes reveals clear species boundaries. *Nature Communications* 9:5114.
