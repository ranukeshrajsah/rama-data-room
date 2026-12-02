---
domain_id: MMC-22-108
title: "Molecular and Biochemical Methods in Microbiology"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-12-15
author_agent: agent-mmc-p22-26
keywords: [DNA extraction, RNA extraction, PCR, quantitative PCR, digital PCR, sequencing, agarose gel electrophoresis, blotting, hybridization, protein analysis, enzyme assays, mass spectrometry, chromatography, immunoassays]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/22_MICROBIOLOGICAL_METHODS/CH108_molecular_and_biochemical_methods_in_microbiology.md
document_type: chapter
last_reviewed: 2026-12-15
---

# Molecular and Biochemical Methods in Microbiology

## Abstract

Modern microbiology is built on a shared molecular toolkit spanning nucleic acid extraction, amplification, sequencing, and detection; protein analysis; and biochemical characterization. This chapter reviews the principal methods: DNA and RNA extraction strategies and quality control; PCR and its quantitative and digital variants; gel electrophoresis and hybridization techniques (Southern, Northern, Western blotting); DNA sequencing from Sanger to next-generation platforms; protein analysis by SDS-PAGE, Western blotting, and mass spectrometry; enzyme kinetics and biochemical assays; chromatography and spectroscopy; immunological detection methods (ELISA, immunoblot, agglutination); and the integration of these methods into identification, quantification, and functional characterization workflows. Each method is described in terms of principle, typical protocols, controls, limitations, and applications in microbiology. Special attention is given to the extraction of nucleic acids from difficult matrices (soil, biofilms, Gram-positive organisms, spores, viruses), inhibitor management, and the complementary roles of culture-based and molecular methods.

## Keywords

dNA extraction, RNA extraction, polymerase chain reaction, quantitative PCR, digital PCR, agarose gel electrophoresis, Southern blotting, Northern blotting, Western blotting, DNA sequencing, mass spectrometry, SDS-PAGE, enzyme assays, chromatography, ELISA, immunoblot

## 1. Nucleic Acid Extraction

### 1.1 Principles and Quality Metrics

Nucleic acid extraction separates DNA or RNA from cells and matrix components (proteins, lipids, polysaccharides, humic acids) that inhibit downstream enzymatic reactions [ESTABLISHED]. Quality is assessed by:

- **Spectrophotometry**: A260/A280 ratio (~1.8 for pure DNA, ~2.0 for pure RNA) and A260/A230 (~2.0–2.2) indicate protein and organic contamination, respectively [ESTABLISHED].
- **Fluorometry**: Qubit and similar assays use fluorescent dyes specific to dsDNA, ssDNA, or RNA, giving more accurate quantification than absorbance [ESTABLISHED].
- **Electrophoresis**: genomic DNA appears as a high-molecular-weight band; RNA shows 23S/16S rRNA bands (prokaryotes) or 28S/18S (eukaryotes) plus a 5S band [ESTABLISHED].
- **Integrity**: RNA Integrity Number (RIN) scores 1–10; values >7 are acceptable for most transcriptomics [ESTABLISHED].

### 1.2 DNA Extraction Methods

**Mechanical lysis**: bead beating (with glass, zirconia, or silica beads) disrupts Gram-positive cell walls and spores; French press and sonication shear cells [ESTABLISHED]. Bead beating is essential for tough organisms but shears high-molecular-weight DNA [ESTABLISHED].

**Enzymatic lysis**: lysozyme degrades peptidoglycan; proteinase K digests proteins; mutanolysin and lysostaphin target specific cell walls; these are gentler and preserve high-molecular-weight DNA [ESTABLISHED].

**Chemical lysis**: SDS and CTAB disrupt membranes and denature proteins; chaotropic salts (guanidine) solubilize nucleic acids [ESTABLISHED].

**Extraction chemistries**:

- **Phenol–chloroform**: classic liquid–liquid extraction; efficient but uses hazardous chemicals and yields variable purity [HISTORICAL/ESTABLISHED].
- **Silica column purification**: chaotropic salts bind nucleic acids to silica membranes; wash steps remove contaminants; elution in low-salt buffer; fast and safe but loses small fragments [ESTABLISHED].
- **Magnetic bead-based extraction**: paramagnetic beads coated with nucleic-acid-binding ligands enable automation-friendly, high-throughput extraction; basis of most clinical and commercial kits [ESTABLISHED].
- **Organic solvent precipitation**: ethanol or isopropanol precipitation concentrates nucleic acids; used for cleanup and low-input samples [ESTABLISHED].

**Environmental challenges**: soil and sediment contain humic acids and polysaccharides that co-purify with DNA and inhibit PCR; CTAB treatment, commercial humic-acid removal kits, and dilution mitigate this [ESTABLISHED]. Biofilms require dispersion (sonication, enzymatic digestion of EPS) before extraction [ESTABLISHED]. Spores and mycelia need harsher lysis (bead beating, lysozyme + mutanolysin) [ESTABLISHED].

### 1.3 RNA Extraction

RNA extraction adds RNase control: RNase-free reagents, DEPC treatment or RNase inhibitors, and cold temperatures [ESTABLISHED]. Total RNA includes mRNA, rRNA, and tRNA; mRNA enrichment (poly-A selection for eukaryotes; rRNA depletion for prokaryotes) precedes most transcriptomics [ESTABLISHED]. Bacterial mRNA is short-lived (half-lives of minutes), requiring rapid stabilization (RNAprotect, immediate freezing in liquid nitrogen) [ESTABLISHED].

## 2. PCR and Amplification Technologies

### 2.1 Conventional PCR

PCR exponentially amplifies target DNA through repeated cycles of denaturation (~94–95 °C), primer annealing (~50–65 °C), and extension (~72 °C with Taq polymerase) [ESTABLISHED]. Typical reactions use 20–40 cycles with specific primers; products are analyzed by agarose gel electrophoresis [ESTABLISHED].

**Applications in microbiology**: species identification (16S rRNA gene PCR), virulence gene detection, antibiotic resistance gene screening, pathogen detection in clinical and environmental samples [ESTABLISHED].

**Limitations**: contamination risk (especially with high-copy targets), inhibitor sensitivity, qualitative output (presence/absence, not quantity), and amplicon size limits (~10–20 kb with standard Taq) [ESTABLISHED].

**Variants**:

- **Multiplex PCR**: multiple primer pairs in one reaction for simultaneous detection of several targets; requires careful primer design to avoid competition [ESTABLISHED].
- **Nested PCR**: two rounds of amplification with inner primers; increases sensitivity but raises contamination risk [ESTABLISHED].
- **Reverse transcription PCR (RT-PCR)**: converts RNA to cDNA before amplification; detects RNA viruses and gene expression [ESTABLISHED].
- ** touchdown PCR, hot-start PCR, long-range PCR**: modifications for specificity, yield, or long amplicons [ESTABLISHED].
- **isothermal amplification**: loop-mediated isothermal amplification (LAMP), recombinase polymerase amplification (RPA), and helicase-dependent amplification (HDA) amplify DNA at constant temperature without thermocyclers; enable field-deployable diagnostics (e.g., LAMP for *Plasmodium*, SARS-CoV-2) [ESTABLISHED].

### 2.2 Quantitative PCR (qPCR)

qPCR monitors amplification in real time using fluorescent reporters—SYBR Green I (binds dsDNA) or TaqMan probes (sequence-specific hydrolysis probes)—quantifying initial template by threshold cycle (Ct) [ESTABLISHED]. Standard curves from known concentrations enable absolute quantification; relative quantification uses reference genes (ΔΔCt method) [ESTABLISHED].

**Applications**: pathogen load monitoring, gene expression analysis, antibiotic resistance gene quantification, environmental monitoring [ESTABLISHED].

**Digital PCR (dPCR)**: partitions the sample into thousands of nanoliter droplets or wells, each containing 0 or 1 template molecule; end-point positive/negative counts follow Poisson statistics for absolute quantification without standard curves; superior for low-copy targets, rare variants, and inhibitor tolerance [EMERGING].

**Limitations**: qPCR efficiency varies with inhibitors and target accessibility; SYBR Green can detect nonspecific products; standardization across labs requires reference materials [ESTABLISHED].

## 3. Electrophoresis and Blotting

### 3.1 Gel Electrophoresis

**Agarose gel electrophoresis** separates DNA/RNA fragments by size through an agarose matrix; smaller fragments migrate faster; ethidium bromide or SYBR Safe stains visualize bands; resolution ~10 bp to ~25 kb depending on agarose concentration and voltage [ESTABLISHED].

**Polyacrylamide gel electrophoresis (PAGE)** resolves smaller fragments and proteins with higher resolution; SDS-PAGE denatures proteins and separates by molecular weight [ESTABLISHED].

**Pulse-field gel electrophoresis (PFGE)**: alternating electric fields separate very large DNA fragments (up to ~10 Mb); historically the gold standard for strain typing (e.g., *E. coli* O157:H7, *S. aureus* outbreaks) before WGS replaced it [HISTORICAL/ESTABLISHED].

**Capillary electrophoresis**: automated, high-throughput DNA fragment analysis used in Sanger sequencing and fragment analysis [ESTABLISHED].

### 3.2 Blotting Techniques

- **Southern blot**: DNA separated by gel, transferred to membrane, probed with labeled complementary DNA; detects specific sequences, gene copy number, rearrangements [ESTABLISHED].
- **Northern blot**: RNA separated and probed; detects specific transcripts and their sizes; largely replaced by RNA-seq [HISTORICAL].
- **Western blot**: proteins separated by SDS-PAGE, transferred to membrane, probed with antibodies; detects specific proteins and their size/quantity; standard for virulence factor and antibiotic resistance protein confirmation [ESTABLISHED].
- **Dot/slot blot**: rapid detection of target molecules on membrane without separation; lower resolution [ESTABLISHED].
- **Colony blotting**: transfer of colonies from agar to membrane for screening libraries or detecting gene expression [ESTABLISHED].

## 4. DNA Sequencing

### 4.1 Sanger Sequencing

Sanger dideoxy sequencing uses chain-terminating ddNTPs and capillary electrophoresis to read ~500–1000 bp per reaction; remains the gold standard for confirming PCR products, plasmid inserts, and 16S rRNA gene identification [ESTABLISHED]. Cost per base is high compared to NGS but accuracy is excellent (~99.99%) [ESTABLISHED].

### 4.2 Next-Generation Sequencing (NGS)

NGS platforms generate millions of short reads in parallel:

- **Illumina (sequencing by synthesis)**: reversible terminator chemistry with fluorescently labeled nucleotides; dominant platform for bacterial genomes, metagenomes, and transcriptomes; read lengths 100–300 bp (paired-end); high accuracy (~0.1% error) [ESTABLISHED].
- **Ion Torrent**: semiconductor pH detection of nucleotide incorporation; shorter reads, faster runs, lower cost; less dominant for microbiology [ESTABLISHED].
- **PacBio (SMRT) and Oxford Nanopore**: long-read sequencing (>10 kb, up to Mb for nanopore) enables complete genome assembly, plasmid/virus resolution, and epigenetic modification detection; nanopore is portable (MinION) for field use [ESTABLISHED].

**Applications**: whole-genome sequencing for outbreak investigation, antimicrobial resistance prediction, virulence profiling; amplicon sequencing (16S rRNA, ITS) for community profiling; metagenomic sequencing for culture-independent community analysis (Chapter 111) [ESTABLISHED].

**Library preparation**: DNA fragmentation (enzymatic or acoustic), adapter ligation, optional PCR amplification; quality control by Bioanalyzer/TapeStation; indexing for multiplexing [ESTABLISHED].

## 5. Protein Analysis

### 5.1 Electrophoresis and Blotting

**SDS-PAGE**: proteins denatured and separated by size; Coomassie blue or silver staining visualizes bands; 2D-PAGE separates by isoelectric point then size for proteome-wide analysis [ESTABLISHED].

**Western blotting**: as described in Section 3.2; detection by chemiluminescence (HRP-conjugated secondary antibodies) or fluorescence; quantitative with standards [ESTABLISHED].

### 5.2 Mass Spectrometry

**Matrix-assisted laser desorption/ionization–time of flight (MALDI-TOF MS)**: identifies microorganisms by mass fingerprinting of ribosomal proteins; rapid (~minutes), requires minimal sample prep; standard for clinical bacterial and fungal identification; databases (Bruker Biotyper, VITEK MS) cover thousands of species [ESTABLISHED]. Limitations: database gaps for rare organisms, inability to distinguish closely related strains, poor performance for some organism groups [ESTABLISHED].

**LC-MS/MS proteomics**: liquid chromatography separates peptides; tandem mass spectrometry fragments them for sequence identification; shotgun proteomics identifies thousands of proteins per sample; used for virulence factor detection, antibiotic resistance protein identification, and metaproteomics [ESTABLISHED].

**Top-down proteomics**: intact proteins analyzed without digestion; preserves post-translational modifications [EMERGING].

### 5.3 Enzyme Assays and Biochemical Characterization

Enzyme activity is measured by substrate disappearance or product formation using spectrophotometry, fluorometry, or coupled assays [ESTABLISHED]. Standard assays exist for key microbial enzymes: catalase, oxidase, coagulase, gelatinase, DNase, lipase, protease [ESTABLISHED]. Biochemical identification panels (API strips, Vitek cards) automate ~20–50 enzymatic reactions for species identification [ESTABLISHED].

**Isotope tracing**: stable isotopes (13C, 15N, 18O, 2H) track metabolic fluxes through pathways; combined with MS or NMR, enables metabolic flux analysis of microbial physiology [ESTABLISHED].

## 6. Chromatography and Spectroscopy

**High-performance liquid chromatography (HPLC)**: separates metabolites, pigments, antibiotics, and other compounds; reversed-phase C18 columns for hydrophobic compounds, ion-exchange for charged molecules; detection by UV-Vis, fluorescence, or MS [ESTABLISHED].

**Gas chromatography (GC)**: volatile compounds (fatty acids, alcohols, gases) after derivatization; GC-MS combines separation with mass spectral identification; used for fatty acid methyl ester (FAME) profiling in bacterial taxonomy [ESTABLISHED].

**Thin-layer chromatography (TLC)**: rapid qualitative screening of pigments and lipids; still used in actinomycete and mycology labs [ESTABLISHED].

**Spectrophotometry**: absorbance measurements for growth (OD600), enzyme assays, and pigment quantification; fluorometry for sensitive detection (e.g., chlorophyll, NADH) [ESTABLISHED].

**Fourier-transform infrared (FTIR) spectroscopy**: identifies chemical bonds in intact cells; rapid phenotypic fingerprinting for strain identification and metabolic state assessment [ESTABLISHED].

## 7. Immunological Detection Methods

**Enzyme-linked immunosorbent assay (ELISA)**: antigen or antibody immobilized on plates; enzyme-conjugated detection antibodies produce colorimetric or chemiluminescent signal proportional to target concentration; sandwich ELISAs detect microbial antigens and toxins; indirect ELISAs detect antibodies [ESTABLISHED].

**Agglutination tests**: latex agglutination, hemagglutination for rapid antigen/antibody detection; used in point-of-care diagnostics [ESTABLISHED].

**Immunofluorescence**: direct (fluorophore-labeled primary antibody) and indirect (labeled secondary) methods for microscopy and flow cytometry; as described in Chapter 106 [ESTABLISHED].

**Immunoblot**: as Western blot; sensitivity and specificity depend on antibody quality [ESTABLISHED].

**Lateral flow assays**: immunochromatographic strips for point-of-care detection of pathogens and toxins; used in pregnancy tests, COVID-19 antigen tests, and enteric pathogen detection [ESTABLISHED].

## 8. Integrated Workflows and Complementary Methods

Modern microbiology integrates multiple methods in workflows:

- **Clinical identification**: Gram stain → culture → MALDI-TOF or biochemical panels → AST; molecular confirmation by PCR or sequencing for unusual isolates [ESTABLISHED].
- **Outbreak investigation**: culture-based isolation → WGS for phylogenomics (Chapter 114); qPCR for rapid screening [ESTABLISHED].
- **Environmental monitoring**: qPCR/MPN for indicator organisms; metagenomics for community composition (Chapter 111); cultivation for isolates of interest [ESTABLISHED].
- **Functional characterization**: gene expression by qPCR/RNA-seq; protein function by Western/MS/enzyme assays; metabolism by GC-MS/LC-MS metabolomics [ESTABLISHED].

**Quality control**: negative controls (no-template controls for PCR), positive controls, internal standards for quantification, and reference strains for calibration are essential [ESTABLISHED]. Inhibitors (humic acids, heme, polysaccharides) can cause false negatives in PCR; internal amplification controls detect inhibition [ESTABLISHED].

## 9. Method Selection, Troubleshooting, and Emerging Technologies

### 9.1 Choosing the Right Method

Method selection follows the biological question: detection (PCR, immunoassay), quantification (qPCR, CFU, flow cytometry), identification (sequencing, MALDI-TOF, biochemical panels), characterization (enzyme assays, chromatography, MS), or expression analysis (RT-PCR, RNA-seq, Western blot) [ESTABLISHED]. Sample type dictates extraction method (soil requires inhibitor removal; blood requires pathogen concentration); required sensitivity dictates amplification (nested PCR, digital PCR); and turnaround time dictates platform (LAMP for field use, NGS for comprehensive analysis) [ESTABLISHED].

### 9.2 Troubleshooting Common Problems

**PCR failures**: no product (inhibitors, bad primers, wrong annealing temperature, degraded template); multiple bands (nonspecific amplification, contamination); smearing (template degradation, excessive cycles) [ESTABLISHED]. **Solutions**: internal amplification controls, primer redesign, touchdown PCR, template purification, hot-start polymerases [ESTABLISHED].

**Sequencing failures**: low coverage (insufficient input, poor library prep), high duplication (low complexity, PCR bias), adapter contamination (incomplete cleanup), chimeric reads (index hopping, template switching) [ESTABLISHED]. **Solutions**: input quantification, library QC, unique dual indexing, read trimming [ESTABLISHED].

**Protein analysis issues**: low yield (inefficient extraction), degradation (proteases), poor resolution (overloading, old gels), weak signal (antibody quality, transfer efficiency) [ESTABLISHED]. **Solutions**: protease inhibitors, fresh samples, optimized protocols, validated antibodies [ESTABLISHED].

### 9.3 Emerging Technologies

**CRISPR-based diagnostics**: SHERLOCK and DETECTR use Cas13/Cas12 to detect nucleic acids with single-molecule sensitivity and isothermal amplification; enable point-of-care pathogen detection [EMERGING]. **Nanopore sequencing**: portable, real-time DNA/RNA sequencing; enables field-based pathogen identification and outbreak investigation [EMERGING]. **Single-molecule sequencing**: PacBio and Oxford Nanopore provide long reads; resolve complex genomes and epigenetic modifications [EMERGING]. **Spatial omics**: combine spatial transcriptomics/proteomics with microbial identification [EMERGING]. **AI-assisted analysis**: machine learning for basecalling, variant calling, taxonomic classification, and functional annotation [EMERGING].

**Microfluidics**: lab-on-chip devices integrate sample processing, amplification, and detection; enable rapid, low-volume diagnostics [EMERGING]. **Biosensors**: electrochemical, optical, and piezoelectric sensors for real-time pathogen detection [EMERGING]. **CRISPR screens**: genome-wide functional screens using CRISPR libraries [EMERGING].

## 10. Laboratory Safety, Quality Management, and Documentation

### 10.1 Biosafety in Molecular Laboratories

Molecular microbiology laboratories handle pathogens, genetically modified organisms, and potentially infectious material; biosafety requirements depend on the organism's risk group (Chapter 116) [ESTABLISHED]. Standard practices include: working in biological safety cabinets for aerosol-generating procedures; using filter tips for PCR to prevent contamination; autoclaving waste; and maintaining separation of pre- and post-amplification areas to prevent amplicon carryover [ESTABLISHED]. Genetically modified organisms require institutional biosafety committee approval and containment appropriate to their risk assessment [ESTABLISHED].

### 10.2 Quality Management Systems

Clinical and reference laboratories operate under quality management systems (ISO 15189, CLIA, CAP accreditation) requiring: documented standard operating procedures, equipment calibration and maintenance, reagent lot verification, personnel competency assessment, internal quality control, external proficiency testing, and corrective action procedures [ESTABLISHED]. Molecular assays require validation (analytical sensitivity, specificity, precision, reportable range) before clinical use; laboratory-developed tests (LDTs) face evolving regulatory requirements [ESTABLISHED].

### 10.3 Documentation and Traceability

Every analytical result should be traceable: sample receipt and accessioning, extraction batch records, PCR run parameters and controls, sequencing run metadata, and result interpretation [ESTABLISHED]. Electronic laboratory information systems (LIMS) manage sample tracking, data storage, and reporting; audit trails ensure data integrity [ESTABLISHED]. For research, electronic lab notebooks and version-controlled protocols enhance reproducibility [ESTABLISHED].

### 10.4 Contamination Prevention

PCR contamination is the bane of molecular microbiology: amplicons from previous reactions can contaminate reagents and equipment, producing false positives [ESTABLISHED]. Prevention strategies: physical separation of pre- and post-PCR areas (ideally separate rooms or buildings); unidirectional workflow (reagents → sample prep → amplification → analysis); dedicated equipment and pipettes; uracil-N-glycosylase (UNG) treatment to degrade carryover amplicons; no-template controls in every run [ESTABLISHED]. For sequencing, index hopping and cross-sample contamination require unique dual indexing and computational decontamination [ESTABLISHED].

## 11. Future Directions in Microbial Analytics

### 11.1 Integrated Multi-Omics Platforms

The convergence of nucleic acid sequencing, mass spectrometry, and imaging is creating integrated analytical platforms that characterize microbes at multiple levels simultaneously [EMERGING]. Single-cell multi-omics (genome + transcriptome + proteome from the same cell) is becoming feasible; spatial omics maps molecular information to tissue or biofilm locations [EMERGING]. These approaches move beyond single-analyte measurements to comprehensive molecular profiling [ESTABLISHED].

### 11.2 Point-of-Care and Field Diagnostics

Isothermal amplification (LAMP, RPA), CRISPR-based detection (SHERLOCK, DETECTR), lateral flow assays, and portable sequencers (MinION) enable diagnostics outside centralized laboratories [ESTABLISHED]. Applications include outbreak investigation in remote areas, food safety testing at production sites, environmental monitoring, and resource-limited settings [ESTABLISHED]. Challenges include sample preparation complexity, cold chain requirements, and regulatory approval [ESTABLISHED].

### 11.3 AI-Assisted Analysis

Machine learning is being applied to: basecalling in nanopore sequencing, variant calling, taxonomic classification, functional annotation, and predicting phenotype from genotype [EMERGING]. Deep learning models can outperform traditional methods for specific tasks but require large training datasets and careful validation [EMERGING]. Explainable AI is needed for clinical applications [EMERGING].

## 12. Integrated Diagnostic Workflows: Case Examples

### 12.1 Case Example 1: Characterizing an Unknown Environmental Isolate

A soil isolate recovered on R2A agar (Chapter 107) must be identified and screened for useful activities. A rational workflow chains complementary methods rather than relying on any single assay [ESTABLISHED]:

1. **Phenotypic triage**: Gram stain, colony morphology, and basic biochemistry (catalase, oxidase) place the isolate in a broad group [ESTABLISHED].
2. **Molecular identification**: PCR amplification of the 16S rRNA gene (Section 2) followed by Sanger sequencing and BLAST comparison provides genus/species-level identification; full-length 16S (~1500 bp) resolves most bacteria, with whole-genome sequencing reserved for ambiguous cases (Chapter 110) [ESTABLISHED].
3. **Functional screening**: Enzyme assays (Section 5) test for amylase, cellulase, or protease activity on indicator agars; antibiotic susceptibility testing (Chapter 109) profiles the isolate against panels [ESTABLISHED].
4. **Genomic follow-up**: If the isolate is novel or of interest, draft genome sequencing plus annotation (Section 4) reveals biosynthetic gene clusters and metabolic pathways; metagenomic context (Chapter 111) indicates its abundance and distribution in the source environment [ESTABLISHED].

The principle demonstrated is **triangulation**: concordant evidence from phenotype, targeted PCR, and genome-scale data yields confidence that no single method can provide, while discordant results flag the need for deeper investigation [ESTABLISHED].

### 12.2 Case Example 2: Foodborne Outbreak Investigation

During a suspected *Listeria monocytogenes* outbreak linked to a deli product, public health laboratories combine methods from this chapter with epidemiology (Chapter 113) and molecular epidemiology (Chapter 114) [ESTABLISHED]:

1. **Isolation and identification**: Enrichment in University of Vermont broth, plating on PALCAM or chromogenic agar, and confirmation by PCR targeting species-specific genes (e.g., *prs*, *hly*) or MALDI-TOF mass spectrometry (Section 5) [ESTABLISHED].
2. **Genotyping for linkage**: Whole-genome sequencing (Section 4) of clinical and food isolates; core-genome MLST or SNP analysis determines whether cases share a recent common source (Chapter 114) [ESTABLISHED].
3. **Resistance profiling**: Detection of resistance genes by PCR or by WGS-based prediction informs treatment guidance; *L. monocytogenes* is intrinsically resistant to cephalosporins, a biochemical finding confirmed by susceptibility testing (Chapter 109) [ESTABLISHED].
4. **Environmental persistence**: Biofilm formation assays (crystal violet staining on polystyrene or stainless steel coupons) and stress-tolerance tests (cold, salt, disinfectant exposure) identify why the organism persisted in the processing environment [ESTABLISHED].

This workflow illustrates how **speed-accuracy trade-offs** govern method choice: chromogenic agars and MALDI-TOF give answers in hours, while WGS takes days but provides definitive linkage and resistance information [ESTABLISHED].

### 12.3 Case Example 3: Detecting Antimicrobial Resistance Mechanisms

For a carbapenem-resistant *Enterobacterales* isolate, confirming the resistance mechanism requires layered testing because phenotypic results can mislead [ESTABLISHED]:

- **Phenotypic screen**: Disk diffusion or broth microdilution (Chapter 109) establishes the resistance profile; carbapenemase production is confirmed by the modified Hodge test or carbapenemase activity assays (e.g., mCIM/eCIM) [ESTABLISHED].
- **Genotypic confirmation**: Multiplex PCR or targeted sequencing identifies specific carbapenemase genes (*bla*KPC, *bla*NDM, *bla*OXA-48-like); WGS provides complete context including plasmid location and co-resistance genes [ESTABLISHED].
- **Mechanistic disambiguation**: A phenotypically resistant isolate lacking carbapenemases may harbor porin loss plus AmpC overproduction; proteomic analysis (Section 5) can quantify porin and β-lactamase expression, resolving the mechanism [ESTABLISHED].

The lesson: resistance phenotypes are emergent properties of multiple mechanisms, and molecular methods are required to distinguish them—critical for infection control decisions (Chapter 115) [ESTABLISHED].

### 12.4 General Principles for Workflow Design

Across these examples, several principles recur [ESTABLISHED]. **Start broad, then narrow**: inexpensive screening methods (stains, colony morphology, MALDI-TOF) precede expensive or slow ones (WGS, proteomics). **Match the method to the question**: identification, quantification, mechanism, and linkage each have different optimal toolsets (Section 8). **Preserve samples and data**: isolates and extracts should be archived so that retrospective analyses (e.g., re-sequencing during an outbreak) remain possible. **Integrate orthogonal evidence**: concordance across methods is the strongest form of verification available in microbiology [ESTABLISHED]. These principles scale from a single clinical isolate to international surveillance programs (Chapters 114–115) [ESTABLISHED].

## 13. Nucleic Acid and Protein Quality Control: Measurement, Pitfalls, and Worked Example

### 13.1 Why Quality Control Matters

Molecular methods amplify whatever is in the tube—template, inhibitors, and contaminants alike (Sections 1–2) [ESTABLISHED]. A degraded or impure nucleic acid preparation can produce clean-looking but meaningless results: failed PCRs, biased sequencing libraries, or protein assays distorted by interfering compounds [ESTABLISHED]. Systematic quality control at each step—from extraction through analysis—is therefore as important as the assay itself (Section 10) [ESTABLISHED].

### 13.2 Quantifying Nucleic Acids: Choosing the Right Instrument

Three common instruments measure nucleic acids differently, and choosing correctly prevents systematic error [ESTABLISHED]:

| Method | What it measures | Advantages | Limitations |
|---|---|---|---|
| Spectrophotometry (NanoDrop) | Absorbance at 260 nm | Fast; measures dsDNA, ssDNA, RNA | Cannot distinguish nucleic acid from protein/phenol contamination; RNA:DNA ratio unreliable |
| Fluorometry (Qubit) | Fluorescence of nucleic-acid-specific dyes | Specific for dsDNA or RNA; less affected by contaminants | Requires standards; measures only the dye's target; cost per assay |
| Capillary electrophoresis (Bioanalyzer/TapeStation) | Size distribution and concentration | Shows integrity (RIN), fragment size, detects degradation | More expensive; lower throughput than plate readers |

The practical rule: **fluorometric quantification is preferred for downstream applications** because it specifically measures the analyte of interest; spectrophotometry suffices for quick estimates but its A260/A280 and A260/A230 ratios are the primary contamination check (A260/A280 ~1.8 for pure DNA, ~2.0 for RNA; A260/A230 ~2.0–2.2 indicates low organic contamination) [ESTABLISHED].

### 13.3 Assessing Nucleic Acid Integrity

Integrity matters most for applications requiring long templates: long-read sequencing, full-length 16S amplicons, and large-insert cloning [ESTABLISHED]. The **RNA Integrity Number (RIN)** from capillary electrophoresis quantifies degradation on a 1–10 scale; RIN ≥ 7 is generally required for RNA-seq, while degraded samples (RIN < 5) produce unreliable expression data [ESTABLISHED]. For DNA, gel electrophoresis or capillary electrophoresis reveals smearing (degradation) versus discrete high-molecular-weight bands; genomic DNA should appear as a tight band above ~20 kb [ESTABLISHED]. Fragmented DNA is acceptable for short-read sequencing but problematic for long-read platforms and certain PCR applications [ESTABLISHED].

### 13.4 Inhibitor Detection and Removal

PCR inhibitors—humic acids from soil, polysaccharides from plants, heme from blood, ethanol carryover—co-purify with nucleic acids and suppress amplification without affecting spectrophotometric quantification [ESTABLISHED]. Detection strategies include: spiking a known template into the sample and measuring amplification efficiency; running an internal amplification control in every reaction; and comparing Ct values of the sample versus a diluted aliquot (inhibition typically shows disproportionate Ct shifts at low dilution) [ESTABLISHED]. Removal methods include dilution (when inhibitor concentration is low), column cleanup, or specific inhibitor-removal kits; for environmental samples, extraction method choice (e.g., bead beating vs. enzymatic lysis) affects both yield and inhibitor co-extraction (Chapter 111) [ESTABLISHED].

### 13.5 Protein Quality Control

Protein preparations require analogous controls: **purity** by SDS-PAGE (single band at expected size) or mass spectrometry; **concentration** by Bradford, BCA, or A280 (with extinction coefficient); **integrity** by intact mass or N-terminal sequencing; and **activity** by functional assay where applicable (Section 5) [ESTABLISHED]. Common contaminants—nucleic acids, lipids, detergents—interfere with quantification and downstream applications; protease inhibitors must be included during extraction to prevent degradation [ESTABLISHED]. For antibody-based assays (Section 7), antibody specificity and titer require validation with positive and negative controls in every run [ESTABLISHED].

### 13.6 Worked Example: Diagnosing a Failed PCR

A soil metagenomic PCR yields no product despite adequate DNA concentration by NanoDrop [ESTABLISHED]. Systematic troubleshooting proceeds: (i) verify primer design and annealing temperature in silico and empirically; (ii) test the reaction with a known-positive control to exclude reagent failure; (iii) test the sample with a housekeeping gene primer set to check for inhibitors; (iv) if housekeeping PCR also fails, dilute the template 1:10 and 1:100—restoration of amplification indicates inhibitor carryover; (v) if dilution fails, re-extract with a different kit or add inhibitor-removal steps; (vi) check DNA integrity on a gel—severe shearing may have destroyed template [ESTABLISHED]. This decision tree illustrates that failed reactions usually reflect template quality or inhibitors rather than primer problems, and that systematic QC saves reagents and time (Section 9) [ESTABLISHED].

## 14. Conclusion / Synthesis

Molecular and biochemical methods form the analytical backbone of modern microbiology. Nucleic acid extraction, PCR/qPCR, sequencing, electrophoresis, blotting, protein analysis, enzyme assays, chromatography, and immunodetection each address different questions—identity, quantity, function, structure, and activity. The choice of method depends on the question, sample type, and required sensitivity/specificity. Integration of multiple methods, with rigorous controls and awareness of limitations, enables comprehensive characterization of microbial organisms and communities. As sequencing and mass spectrometry become cheaper and more accessible, the boundary between "molecular" and "omic" methods continues to blur (Chapters 110–112).

## Cross-References

- Chapter 106 (Microbial Microscopy and Imaging; MMC-22-106) — morphological and imaging methods
- Chapter 107 (Microbial Cultivation and Isolation; MMC-22-107) — culture-based methods
- Chapter 109 (Experimental Design and Analytics; MMC-22-109) — statistical methods for molecular data
- Chapter 110 (Sequence and Genome Analysis; MMC-23-110) — bioinformatics for sequencing data
- Chapter 111 (Metagenomics; MMC-23-111) — community-level molecular analysis
- Chapter 36 (Clinical Microbiology and Diagnostics; MMC-15-036) — clinical applications

## References / Further Reading

- Sambrook, J., Russell, D.W. *Molecular Cloning: A Laboratory Manual*, 4th ed., Cold Spring Harbor Laboratory Press, 2012.
- Dieffenbach, C.W., Lowe, T.M., Dveksler, G.S. *General Concepts for PCR-Based Microbial Methods*, ASM Press, 1995.
- Wilson, I.G. "Inhibition and facilitation of nucleic acid amplification." *Appl. Environ. Microbiol.* 63: 3741–3751, 1997.
- Percival, S.L., Hunt, C.R., Szostakowska, M., Yoshida, M., Walker, J. "A review of the bioanalytical approach for forensic fingerprinting and forensics." *Sci. Justice* 53: 1–20, 2013.
- Mietzner, T., Singer, D., Bunsogi, M., Scheffer, J. "Proposals for a useful MALDI-TOF database for rapid diagnosis of infectious diseases." *Ann. Clin. Microbiol. Antimicrob.* 18: 9, 2019.
- Coelho, P.S., Ascher, D.B. "MAFFT: a multiple sequence alignment program for Windows and Linux." *Bioinformatics* 25: 2937–2938, 2009.
- Babraham Bioinformatics — FastQC documentation (quality control for sequencing data).
- Thermo Fisher Scientific — MALDI-TOF MS clinical microbiology application notes.
- Bustin, S.A. et al. "The MIQE guidelines: minimum information for publication of quantitative real-time PCR experiments." *Clin. Chem.* 55: 611–622, 2009.
