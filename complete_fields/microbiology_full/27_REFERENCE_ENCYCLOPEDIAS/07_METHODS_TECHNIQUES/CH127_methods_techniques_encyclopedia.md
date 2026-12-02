---
domain_id: MMC-27-127
title: "Methods and Techniques Encyclopedia: Laboratory Methods for Microbiology"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p27-28
keywords: [microbiology methods, microscopy, cultivation, PCR, sequencing, MALDI-TOF, antimicrobial susceptibility testing, ELISA, mass spectrometry, flow cytometry, sterile technique, quality control, biosafety]
evidence_labels: [ESTABLISHED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/27_REFERENCE_ENCYCLOPEDIAS/07_METHODS_TECHNIQUES/CH127_methods_techniques_encyclopedia.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Methods and Techniques Encyclopedia: Laboratory Methods for Microbiology

## Abstract

Laboratory methods are the operational vocabulary of microbiology: the techniques by which microbes are observed, grown, isolated, identified, characterized, and manipulated. This encyclopedia chapter catalogs the major method classes as structured records—each entry recording principle, reagents/instruments, typical protocol outline, applications, limitations, and canonical exemplar organisms or standards (e.g., Kirby–Bauer disk diffusion per CLSI M02, MALDI-TOF identification per FDA-cleared platforms, 16S rRNA sequencing, WHO/CDC diagnostic algorithms). Coverage spans microscopy (brightfield through cryo-EM and AFM), cultivation and isolation (media, enrichment, anaerobiosis, continuous culture), molecular methods (PCR variants, sequencing, hybridization, editing), immunological assays, biochemical and analytical methods (chromatography, mass spectrometry, enzyme assays), identification methods (biochemical panels, MALDI-TOF, sequencing), antimicrobial susceptibility testing, quality-control and biosafety practices, and bioinformatics tools. The chapter complements Parts XV (Division 36 clinical microbiology), XXII (Divisions 51–54 methods), XXIII (bioinformatics), and XXV (biosafety) by providing the reference layer that unifies method naming across the corpus.

## Keywords

microscopy, cultivation, isolation, enrichment, anaerobic culture, chemostat, PCR, qPCR, sequencing, MALDI-TOF, antimicrobial susceptibility testing, ELISA, mass spectrometry, flow cytometry, sterile technique, quality control, biosafety

## 1. Method Record Conventions

A method record carries: (i) principle; (ii) required equipment/reagents; (iii) protocol outline (condensed); (iv) applications; (v) limitations/controls; and (vi) standards or exemplar references (CLSI, EUCAST, FDA, WHO guidelines; canonical papers). Methods are evidence-bearing claims: a protocol's reliability depends on controls, replication, and validation [ESTABLISHED].

## 2. Microscopy Methods

### 2.1 Light microscopy

- **Brightfield**: transmitted light; stained specimens (Gram stain, acid-fast, endospore, capsule India ink); resolution ~200 nm; Köhler illumination; standard for bacteriology [ESTABLISHED].
- **Phase contrast**: converts refractive-index differences to intensity; live unstained cells (e.g., *Mycoplasma* lack cell walls but are visible); limited for thick specimens [ESTABLISHED].
- **Differential interference contrast (DIC/Nomarski)**: pseudo-3D relief; excellent for protozoa (*Paramecium*, *Amoeba*), fungal hyphae, yeast budding; requires birefringent prism [ESTABLISHED].
- **Dark-field**: scattered light only; detects unstained bacteria, spirochetes (*Treponema pallidum*, *Borrelia*), motility in wet mounts; condenser blocks direct light [ESTABLISHED].
- **Fluorescence**: excitation/emission filters; GFP/YFP/RFP fusions, fluorescent dyes (DAPI, acridine orange, SYTO), immunofluorescence (FITC/TRITC conjugates); basis of FISH (fluorescence in situ hybridization for taxon-specific probes) and confocal imaging [ESTABLISHED].
- **Confocal laser scanning microscopy (CLSM)**: optical sectioning, 3D reconstruction, live-cell imaging; pair with fluorescent reporters; limited by photobleaching/phototoxicity [ESTABLISHED].

### 2.2 Electron microscopy

- **Transmission EM (TEM)**: ~0.1–0.2 nm resolution; ultrathin sections, negative staining, cryo-EM (vitrified samples, near-native structure); resolves flagellar motor, ribosomes, viral capsids, membrane microdomains [ESTABLISHED].
- **Scanning EM (SEM)**: surface topography; biofilm architecture, spore coat, fungal conidiophores, microalgal frustules [ESTABLISHED].
- **Cryo-electron tomography (cryo-ET)**: 3D reconstructions of macromolecular assemblies in situ (e.g., bacterial flagellar motor, type III secretion system, carboxysomes) [ESTABLISHED].
- **Atomic force microscopy (AFM)**: force spectroscopy and imaging at nm resolution; single-molecule unfolding, biofilm mechanics, S-layer lattices, virus–host interactions [ESTABLISHED].

### 2.3 Advanced light microscopy

- **Super-resolution**: STED, PALM/STORM, SIM—break the diffraction limit to ~20–50 nm; resolve bacterial cell division proteins (FtsZ rings), single-molecule tracking [ESTABLISHED].
- **Live-cell imaging**: microfluidics + time-lapse; single-cell growth analysis, lineage tracking, persister cell dynamics [ESTABLISHED].
- **Digital holographic microscopy**: label-free 3D imaging; rapid microbial enumeration [EMERGING].

### 2.4 Digital imaging and image analysis

Modern microscopy is inseparable from computational analysis: deconvolution algorithms (Huygens, Fiji), particle tracking (TrackMate, u-track), cell segmentation (CellPose, Ilastik), fluorescence intensity quantification, and super-resolution reconstruction (ThunderSTORM, SRRF) [ESTABLISHED]. Raw image metadata (OME-TIFF, instrument parameters) are preserved for reproducibility; image-analysis pipelines are now published as executable workflows (e.g., on Image.sc / protocols.io) [ESTABLISHED].

## 3. Cultivation and Isolation

### 3.1 Culture media

Media provide carbon/energy sources, nitrogen, minerals, and growth factors: defined (synthetic) vs complex (peptone, yeast extract, brain-heart infusion); general-purpose (nutrient agar, TSB), selective (MacConkey for Gram-negatives, mannitol salt for *Staph*, cetrimide for *Pseudomonas*), differential (blood agar for hemolysis, MacConkey lactose fermentation, EMB for *E. coli*), and enrichment media (selenite broth for *Salmonella*, tellurite for *Corynebacterium*) [ESTABLISHED]. Special media: chocolate agar for fastidious organisms (*Haemophilus*, *Neisseria*), Buffered charcoal yeast extract (BCYE) for *Legionella*, Thayer-Martin for *Neisseria* gonorrhoeae, anaerobic chamber/ jars with GasPak or Whitley anaerobic workstations [ESTABLISHED].

### 3.2 Sterile technique and pure culture

Sterile technique: flaming/loop sterilization, aseptic transfers, laminar flow hood, autoclaving (121 °C, 15–20 psi, 15–30 min) for media/equipment, membrane filtration (0.22 µm) for heat-labile solutions [ESTABLISHED]. Pure culture methods: quadrant streaking for single colonies, pour plates, spread plates, membrane filtration for water, limiting dilution (most probable number, MPN), micromanipulation for single cells [ESTABLISHED].

### 3.3 Growth measurement and kinetics

Growth measurement: optical density (OD600) turbidimetry, colony-forming units (CFU) plating, viable counts, direct microscopic counts (hemocytometer, counting chamber), dry weight, ATP bioluminescence, impedance, flow cytometry; growth curves yield lag, log, stationary, death phases; Monod equation μ = μmax·S/(Ks+S) describes substrate-limited growth [ESTABLISHED].

### 3.4 Specialized cultivation

- **Anaerobic culture**: anaerobic jars (GasPak), anaerobic chambers with CO₂/H₂/N₂ atmosphere, anaerobic workstations (Whitley); reduced media with cysteine/sodium thioglycollate; strict anaerobes (*Clostridium*, methanogens) require O₂-free handling [ESTABLISHED].
- **Microaerophilic**: CampyGen packs or 5–10% CO₂ atmosphere for *Campylobacter*, *Helicobacter* [ESTABLISHED].
- **Extremophile cultivation**: high-temperature incubators, acid/alkali-resistant media, high-salt media (halophiles), high-pressure vessels (piezophiles) [ESTABLISHED].
- **Continuous culture**: chemostat (constant dilution rate, steady-state), turbidostat (constant cell density), fed-batch (industrial fermentation), perfusion; used for physiology studies and industrial bioprocessing [ESTABLISHED].
- **Unculturable organisms**: diffusion chambers, iChip (isolates previously unculturable bacteria by in situ incubation), single-cell genomics, and co-culture with helper organisms have expanded the culturable fraction [EMERGING].

### 3.5 Phage and virus cultivation

Bacteriophage work requires specific techniques: enrichment cultures (host + environmental sample), plaque assays on soft-agar overlays for titer determination, one-step growth curves for burst size/latency, host-range assays, and transduction/complementation assays [ESTABLISHED]. Virus propagation uses cell culture (adherent/suspension), embryonated eggs (influenza, some arboviruses historically), and animal models; viral titration by plaque assay or TCID50; modern quantification uses digital PCR or reporter-based assays [ESTABLISHED].

## 4. Molecular Biology Methods

### 4.1 Nucleic acid extraction and purification

DNA/RNA extraction: mechanical lysis (bead beating, French press), enzymatic lysis (lysozyme, proteinase K), chemical lysis (SDS, guanidinium thiocyanate), column-based purification (silica spin columns), phenol-chloroform extraction, magnetic-bead purification; quality assessment by Nanodrop (A260/A280), Qubit fluorometry, agarose gel electrophoresis [ESTABLISHED].

### 4.2 PCR and variants

- **PCR**: denaturation–annealing–extension cycling (94/55/72 °C); Taq polymerase; primers; amplicon detection by gel electrophoresis or qPCR [ESTABLISHED].
- **qPCR/RT-qPCR**: real-time fluorescence (SYBR Green or TaqMan probes); absolute/relative quantification; diagnostic NAATs (e.g., Xpert MTB/RIF) [ESTABLISHED].
- **ddPCR**: droplet digital PCR for absolute quantification without standard curve; useful for low-abundance targets [ESTABLISHED].
- **Multiplex PCR**: multiple primer sets in one reaction (e.g., respiratory panel detecting influenza A/B, RSV, SARS-CoV-2, etc.) [ESTABLISHED].
- **Isothermal amplification**: LAMP (loop-mediated isothermal amplification), RPA, NASBA—field-deployable diagnostics without thermal cyclers [ESTABLISHED].
- **Nested PCR**: increased sensitivity but contamination risk [ESTABLISHED].

### 4.3 Sequencing technologies

- **Sanger sequencing**: dideoxy chain termination; gold standard for single-gene/16S sequencing; ~500–1,000 bp reads [ESTABLISHED].
- **Next-generation sequencing (NGS)**: Illumina (short reads 150–300 bp, high throughput), PacBio HiFi/ONT (long reads 10 kb–1 Mb, resolve repeats and complete genomes), Oxford Nanopore (real-time, portable MinION) [ESTABLISHED].
- **Applications**: whole-genome sequencing (WGS) for outbreak investigation (cgMLST, SNP phylogenetics), amplicon sequencing (16S rRNA, ITS), metagenomics (shotgun), transcriptomics (RNA-seq), targeted panels [ESTABLISHED].

### 4.4 Hybridization and microarrays

DNA microarrays: spotted or synthesized oligonucleotide arrays for gene expression, comparative genomic hybridization, SNP detection; declining vs NGS but still used for specialized applications [ESTABLISHED]. Fluorescence in situ hybridization (FISH): fluorescently labeled probes hybridize to rRNA/DNA in situ; identifies bacteria in environmental samples, tissue sections; CARD-FISH enhances sensitivity [ESTABLISHED]. Southern blotting: DNA fragment detection by probe hybridization (largely superseded by sequencing) [ESTABLISHED].

### 4.5 Genome editing and genetic manipulation

- **CRISPR-Cas**: guide RNA + Cas9/12/13 for targeted editing, knockouts, knock-ins; base editing and prime editing for point mutations [ESTABLISHED].
- **Homologous recombination**: suicide/plasmid-based gene deletion (λ Red recombineering in *E. coli*, FLP-FRT in yeast) [ESTABLISHED].
- **Transposon mutagenesis**: Himar1, Tn5 for random insertional mutagenesis; TraDIS/Tn-seq for essentiality screens [ESTABLISHED].
- **Conjugation/transformation**: plasmid delivery via conjugation (broad host range), electroporation, chemical competence, natural competence [ESTABLISHED].

## 5. Immunological and Serological Methods

### 5.1 Antibody-based detection

- **ELISA (enzyme-linked immunosorbent assay)**: capture/detection antibodies with enzyme-conjugated secondary; quantitative; used for HIV, hepatitis, COVID-19 serology, toxin detection [ESTABLISHED].
- **Western blot**: protein separation by SDS-PAGE + immunodetection; confirmatory for HIV/HCV serology, viral protein characterization [ESTABLISHED].
- **Immunofluorescence (IFA)**: fluorescent antibodies for direct/indirect detection; used in virology (CMV, HSV), parasitology (malaria blood smears), mycology [ESTABLISHED].
- **Immunohistochemistry (IHC)**: tissue-based antigen detection [ESTABLISHED].

### 5.2 Agglutination and precipitation

- **Slide/ tube agglutination**: bacterial serotyping (Salmonella, Shigella, E. coli O:H), latex agglutination for antigen detection (cryptococcal antigen, pneumococcal antigen) [ESTABLISHED].
- **Precipitation**: antibody–antigen precipitate formation; complement fixation test (CFT, classic for syphilis/viral serology) [ESTABLISHED].

### 5.3 Neutralization and complement assays

- **Neutralization tests**: antibody prevents viral infectivity (e.g., poliovirus neutralization, rabies fluorescent antibody test) [ESTABLISHED].
- **Complement fixation**: classical serology (Wassermann test for syphilis historically) [ESTABLISHED].
- **Hemagglutination inhibition**: influenza and other HA viruses [ESTABLISHED].

### 5.4 Flow cytometry

Fluorescence-activated cell sorting (FACS): single-cell fluorescence quantification and sorting; used for CD4 counting (HIV monitoring), cell-cycle analysis, microbial detection with fluorescent probes (e.g., Live/Dead staining, species-specific antibodies) [ESTABLISHED].

## 6. Biochemical and Analytical Methods

### 6.1 Electrophoresis and blotting

- **Agarose gel electrophoresis**: DNA/RNA fragment separation; Southern blot for DNA, Northern blot for RNA [ESTABLISHED].
- **SDS-PAGE**: protein separation by molecular weight; Western blot for immunodetection [ESTABLISHED].
- **2D-PAGE**: proteomics by isoelectric point + MW [ESTABLISHED].

### 6.2 Chromatography and spectroscopy

- **HPLC/UPLC**: amino acids, organic acids, antibiotics, mycotoxins [ESTABLISHED].
- **GC-MS**: volatile metabolites, fatty acids, environmental contaminants [ESTABLISHED].
- **LC-MS/MS**: peptides, proteins, toxins (e.g., botulinum toxin detection) [ESTABLISHED].
- **UV-Vis spectroscopy**: nucleic acid/protein quantification (260/280 nm), enzyme kinetics [ESTABLISHED].
- **NMR**: metabolomics, structural elucidation [ESTABLISHED].

### 6.3 Enzyme assays and biochemical identification

- **Enzyme assays**: spectrophotometric monitoring of NADH/NADPH or p-nitrophenol release; API/miniaturized biochemical panels (API 20E for Enterobacteriaceae, API 20NE for non-fermenters, VITEK 2 automated system) [ESTABLISHED].
- **Catalase/oxidase/coagulase tests**: rapid phenotypic tests for *Staph*, *Strep*, *Neisseria*, *Pseudomonas* [ESTABLISHED].
- **Sugar fermentation**: OF/TSI tubes, phenol red broths [ESTABLISHED].

## 7. Identification Methods

### 7.1 Biochemical and phenotypic ID

Gram stain → colony morphology → biochemical tests → automated systems (VITEK 2, Phoenix) → MALDI-TOF MS confirmation; turnaround time hours [ESTABLISHED].

### 7.2 MALDI-TOF mass spectrometry

Matrix-assisted laser desorption/ionization time-of-flight MS identifies organisms by protein fingerprint (ribosomal proteins); databases (Bruker Biotyper, VITEK MS) cover bacteria and yeasts; FDA-cleared for routine diagnostics; cannot identify all species (some require sequencing) [ESTABLISHED].

### 7.3 Molecular identification

- **16S rRNA sequencing**: universal bacterial/archaeal marker; ~1,500 bp; species-level resolution limited for closely related species; databases (Greengenes, SILVA, RDP) [ESTABLISHED].
- **Multi-locus sequence typing (MLST)**: 7 housekeeping genes; standardized schemes for major pathogens (PubMLST) [ESTABLISHED].
- **Whole-genome sequencing (WGS)**: definitive identification; cgMLST, ANI for species assignment; outbreak typing [ESTABLISHED].
- **Fungal ID**: ITS sequencing (universal fungal barcode), D1/D2 LSU for yeasts [ESTABLISHED].
- **Viral ID**: PCR + sequencing, serotyping, neutralization [ESTABLISHED].
- **Protozoal ID**: microscopy (wet mount, stained smears), antigen detection, PCR [ESTABLISHED].

### 7.4 Parasitology and mycology-specific identification

Protozoa are identified by microscopy of stool smears (wet mount, trichrome, iron-hematoxylin stains), blood films (malaria thick/thin smears, Giemsa), antigen detection (cryptosporidium EIA), and PCR [ESTABLISHED]. Fungi are identified by colony morphology, microscopic features (yeast budding, hyphae, conidiophores, septation), biochemical assimilation tests (API 20C AUX), MALDI-TOF, and sequencing (ITS for molds, D1/D2 for yeasts) [ESTABLISHED].

## 8. Antimicrobial Susceptibility Testing (AST)

### 8.1 Phenotypic AST

- **Disk diffusion (Kirby–Bauer)**: antibiotic disks on agar; zone diameter interpreted per CLSI M02/EUCAST breakpoints; rapid screening [ESTABLISHED].
- **Broth microdilution (BMD)**: gold standard; serial twofold dilutions; MIC determination; automated systems (VITEK 2, Phoenix, Sensititre) [ESTABLISHED].
- **Etest (gradient diffusion)**: MIC by antibiotic gradient strip; convenient for fastidious organisms [ESTABLISHED].
- **Agar dilution**: reference method [ESTABLISHED].
- **Molecular AST**: PCR detection of resistance genes (mecA, vanA, blaCTX-M, carbapenemases); WGS-based prediction [ESTABLISHED].

### 8.2 Breakpoints and interpretation

CLSI (US) and EUCAST (Europe) publish species-specific breakpoints; interpretation categories: S (susceptible), I (intermediate), R (resistant); epidemiological cutoff values (ECOFFs) distinguish wild-type from non-wild-type [ESTABLISHED]. Quality control strains (*E. coli* ATCC 25922, *S. aureus* ATCC 29213, *P. aeruginosa* ATCC 27853, *E. faecalis* ATCC 29212) monitor test performance [ESTABLISHED].

### 8.3 Specialized AST methods

- **Time-kill assays**: colony counts over time to assess bactericidal vs bacteriostatic activity and post-antibiotic effect [ESTABLISHED].
- **Synergy testing**: checkerboard, time-kill, Etest synergy strips for combination therapy (e.g., β-lactam + aminoglycoside in endocarditis) [ESTABLISHED].
- **Population analysis profiling (PAP)**: detects heteroresistant subpopulations (e.g., hVISA) [ESTABLISHED].
- **Molecular resistance detection**: PCR for mecA/mecC (MRSA), vanA/vanB (VRE), blaCTX-M, carbapenemases (KPC, NDM, VIM, IMP, OXA-48), mcr-1 (colistin resistance); whole-genome sequencing prediction [ESTABLISHED].

## 9. Quality Control, Biosafety, and Standards

- **Quality control**: internal controls (positive/negative), external quality assessment (EQA/proficiency testing), reagent lot verification, instrument calibration, standard operating procedures (SOPs), ISO 15189 accreditation [ESTABLISHED].
- **Biosafety**: BSL-1 to BSL-4 containment levels; biological safety cabinets (Class I/II/III), PPE, autoclaving, chemical disinfection (bleach, glutaraldehyde, VHP), sharps disposal, spill kits [ESTABLISHED].
- **Standards bodies**: CLSI, EUCAST, ISO, FDA (device clearance), WHO (diagnostic guidelines), CDC (surveillance protocols) [ESTABLISHED].

## 10. Bioinformatics Methods

- **Sequence analysis**: BLAST, aligners (Bowtie2, BWA, HISAT2), assemblers (SPAdes, Canu, Flye), annotators (Prokka, RAST, PGAP) [ESTABLISHED].
- **Taxonomic classification**: Kraken2/Bracken, MetaPhlAn, GTDB-Tk [ESTABLISHED].
- **Variant calling**: GATK, FreeBayes, bcftools [ESTABLISHED].
- **Metagenomics**: MEGAHIT, metaSPAdes, HUMAnN, Kraken2/Bracken [ESTABLISHED].
- **Machine learning**: taxonomic classifiers, AMR predictors, outbreak detection [EMERGING].

### 10.1 Single-cell and spatial methods

- **Single-cell genomics**: whole-genome amplification + sequencing of individual cells; resolves strain heterogeneity within infections [ESTABLISHED].
- **Single-cell transcriptomics**: droplet-based (10x Genomics Chromium) or plate-based (Smart-seq2) RNA-seq of individual cells; identifies rare cell states in infections [ESTABLISHED].
- **Spatial transcriptomics**: Visium, MERFISH, seqFISH for tissue-resident microbes and host–pathogen interactions in situ [EMERGING].
- **Live-cell reporters**: GFP transcriptional fusions, fluorescent protein timers for real-time gene expression [ESTABLISHED].

## 11. Extended Methods Records

The methods below extend the catalog with specialized protocols and platforms widely used in clinical, environmental, and research microbiology [ESTABLISHED].

### 11.1 Molecular diagnostics beyond standard PCR

- **CRISPR-based diagnostics**: SHERLOCK (Cas13a + lateral-flow readout) and DETECTR (Cas12a + fluorescence) enable isothermal, amplification-free detection of viral and bacterial nucleic acids at attomolar sensitivity; field-deployed during Ebola, Zika, and SARS-CoV-2 outbreaks [ESTABLISHED/EMERGING].
- **Isothermal amplification detail**: loop-mediated isothermal amplification (LAMP, ~65 °C, Bst polymerase, 4–6 primers) is deployed in FDA-cleared kits (e.g., Eiken/Loopamp for *Mycobacterium tuberculosis*, *Legionella*, SARS-CoV-2) and enables visual readout via turbidity or pH indicators; recombinase polymerase amplification (RPA) operates at ~37–42 °C for point-of-care use [ESTABLISHED].
- **Digital PCR**: droplet-based ddPCR partitions a sample into ~20,000 nanoliter droplets for absolute target quantification without a standard curve; used for low-abundance viral loads, copy-number variation, and rare-variant detection [ESTABLISHED].
- **Multiplexed panel diagnostics**: syndromic panels (e.g., BioFire FilmArray respiratory/meningitis/GI panels, Luminex xTAG, Verigene) combine extraction, amplification, and detection for 10–30 pathogens per cartridge in ~1 hour; limitations include inability to distinguish colonization from infection and cost [ESTABLISHED].
- **Nanopore sequencing in diagnostics**: Oxford Nanopore MinION/Flongle platforms provide real-time long-read sequencing; field applications include Ebola surveillance (West Africa 2014–16), Zika in Brazil, SARS-CoV-2 variant tracking, and rapid AMR gene detection; adaptive sampling enriches target regions [ESTABLISHED].
- **Host-response diagnostics**: mRNA expression signatures (e.g., SeptiCyte for sepsis) and proteomic classifiers distinguish bacterial vs viral infection—an emerging complement to pathogen detection [EMERGING].

### 11.2 Specialized culture and isolation methods

- **Roll-tube and Hungate anaerobic technique**: pre-reduced media, CO₂/H₂ anaerobic atmosphere, and the Hungate roll-tube method enable cultivation of strict anaerobes (*Bacteroides*, methanogens); modern anaerobic workstations (Whitley, Coy) replace roll tubes but preserve the anaerobic-chamber principle [ESTABLISHED].
- **Winogradsky column**: a stratified sediment column (mud + sulfate source + light) enriches a gradient of phototrophs, sulfur oxidizers, and sulfate reducers—an educational and enrichment-culture classic for demonstrating redox zonation [ESTABLISHED].
- **Chemostat and turbidostat operation**: chemostats maintain steady-state growth at fixed dilution rate (D = F/V) for physiology studies; turbidostats hold constant cell density via feedback-controlled medium addition; both are the standard continuous-culture systems for studying competition, resistance evolution, and overflow metabolism [ESTABLISHED].
- **iChip and diffusion-chamber cultivation**: the iChip isolates single cells in membrane-diffusion chambers returned to the environment, recovering previously unculturable taxa; diffusion chambers and gel microdroplets extend this approach for rare/slow-growing microbes [ESTABLISHED/EMERGING].
- **Co-culture and helper-organism methods**: co-cultivation with helper strains (e.g., *Staphylococcus* or mycorrhizal fungi supporting fastidious bacteria), conditioned media, and quorum-sensing supplements rescue organisms that fail in axenic culture [ESTABLISHED].

### 11.3 Specialized identification and typing methods

- **MALDI-TOF database coverage**: Bruker Biotyper and bioMérieux VITEK MS identify bacteria/yeasts from ribosomal protein fingerprints in seconds; databases cover thousands of species but underperform on uncommon fungi, molds requiring sporulation, and some mycobacteria (which need extraction protocols); cannot distinguish some closely related species [ESTABLISHED].
- **Serological and immunoassay identification**: latex agglutination kits (e.g., Slidex pneumo-kit for *Streptococcus pneumoniae*), immunochromatographic strips (malaria HRP2/pLDH, *Cryptococcus* antigen lateral flow—WHO prequalified CrAg LFA), and chemiluminescent immunoassays (e.g., DiaSorin Liaison) complement culture and molecular methods [ESTABLISHED].
- **Phage typing and lysogeny profiling**: historical phage typing (e.g., Salmonella Typhi phages, Staph aureus typing phages) and modern prophage profiling (PHASTER, VICTER) serve as strain-level typing tools [ESTABLISHED].
- **Host-range and receptor typing**: phage susceptibility patterns and receptor profiling (OmpF/OmpC/LamB for *E. coli*) remain adjunct typing tools in reference laboratories [ESTABLISHED].

### 11.4 Specialized AST and pharmacodynamic methods

- **Gradient and automated AST**: Etest strips combine disk and MIC in one; automated systems (VITEK 2, Phoenix, Sensititre, MicroScan) read turbidity or fluorescence endpoints; broth microdilution remains the CLSI/EUCAST reference method for new agents and unusual organisms [ESTABLISHED].
- **Population analysis profiling (PAP)**: detects heteroresistant subpopulations—e.g., hVISA (heterogeneous vancomycin-intermediate *S. aureus*)—by plating large inocula on gradient plates; important for detecting resistant subpopulations missed by standard MIC [ESTABLISHED].
- **Hollow-fiber infection model (HFIM)**: simulates human pharmacokinetics in vitro using semipermeable fibers; used to optimize dosing and detect resistance for drugs like daptomycin, ceftazidime-avibactam [ESTABLISHED].
- **Time-kill and post-antibiotic effect**: colony counts over 24 h assess bactericidal vs bacteriostatic activity and post-antibiotic effect (PAE); synergy testing (checkerboard, time-kill, Etest synergy) guides combination therapy [ESTABLISHED].
- **PK/PD indices**: time-dependent killing (β-lactams: %T>MIC), concentration-dependent killing (aminoglycosides/fluoroquinolones: Cmax/MIC or AUC/MIC) guide dosing; these indices are standardized in CLSI/EUCAST documents and FDA breakpoints [ESTABLISHED].

### 11.5 In vitro and alternative infection models

- **Galleria mellonella (wax moth) model**: larvae tolerate 37 °C injection with bacteria/fungi and exhibit dose-dependent mortality; used for virulence screening, antimicrobial efficacy, and immune-pathogenesis studies—low cost, no ethical approval in most jurisdictions [ESTABLISHED].
- **Zebrafish embryo and larvae**: transparent embryos allow real-time imaging of infection (e.g., *Mycobacterium marinum* granuloma formation, *Pseudomonas aeruginosa* sepsis); innate-immune-only larvae simplify host-pathogen analysis [ESTABLISHED].
- **Caenorhabditis elegans infection models**: nematodes infected with *Pseudomonas*, *Salmonella*, *Staphylococcus* show conserved innate-immune responses; used for virulence factor screening and longevity studies [ESTABLISHED].
- **Air–liquid interface (ALI) and organoid models**: differentiated airway epithelial ALI cultures and intestinal organoids model mucosal infection (influenza, SARS-CoV-2, *Pseudomonas* in CF) better than monolayer cultures [ESTABLISHED/EMERGING].

### 11.6 Imaging, cytometry, and analytical methods

- **Flow cytometry applications**: microbial viability staining (SYTO9/PI Live/Dead), cell-cycle analysis, species-specific antibody labeling, and sorting for single-cell genomics (e.g., FACS-based capture of CPR bacteria for single-cell sequencing) [ESTABLISHED].
- **Microfluidics droplet methods**: droplet microfluidics encapsulate single cells with reagents for high-throughput screening, antibiotic susceptibility (e.g., SlipChip, daptomycin MIC chips), and single-cell transcriptomics (Drop-seq) [ESTABLISHED/EMERGING].
- **Raman microspectroscopy and FTIR**: label-free chemical fingerprinting of single cells (Raman) and bulk samples (FTIR) for rapid identification of bacteria, yeasts, and microalgae; used for water-quality monitoring and species-level discrimination [ESTABLISHED/EMERGING].
- **Cryo-ET and subtomogram averaging**: resolves intact cells in near-native state; has imaged bacterial nanomachines (flagellar motor, T3SS, T6SS, carboxysomes) and viral assemblies at sub-nanometer resolution [ESTABLISHED].

### 11.7 Specimen collection, transport, and environmental methods

- **Blood culture systems**: automated continuous-monitoring systems (BACTEC FX/BacT/ALERT) detect microbial growth via CO₂ production; standard sets include aerobic, anaerobic, and pediatric bottles; specialized bottles for fungi and mycobacteria; time-to-positivity is itself diagnostic information [ESTABLISHED].
- **Specimen transport media**: Amies/Amies-with-charcoal for bacterial swabs, Cary-Blair for enteric pathogens, Stuart for fastidious organisms, viral transport media (VTM) with protein stabilizers—appropriate transport media preserve viability and prevent overgrowth [ESTABLISHED].
- **Stool concentration and ova/parasite exams**: formalin–ethyl acetate sedimentation concentrates ova and cysts; permanent stains (trichrome, iron-hematoxylin) differentiate *Entamoeba histolytica* from non-pathogenic *E. dispar*; antigen detection (EIA) and PCR complement microscopy [ESTABLISHED].
- **Water microbiology methods**: membrane filtration per SM 9222 for total coliforms/E. coli, defined-substrate methods (Colilert/Quanti-Tray MPN, IDEXX) for rapid enumeration, heterotrophic plate count (HPC) per SM 9215, and qPCR for Legionella (*Legionella* spp. and *L. pneumophila* per ISO 11731) are standard methods [ESTABLISHED].
- **Mycology direct examination**: KOH preparation, calcofluor white fluorescence (binds chitin), and Grocott's methenamine silver (GMS) stain reveal fungal elements in tissue; fungal culture uses Sabouraud dextrose agar and brain-heart infusion—identification by colony morphology, microscopic features, and MALDI-TOF/sequencing [ESTABLISHED].
- **Urine and wound cultures**: urine is cultured quantitatively (≥10⁵ CFU/mL significant bacteriuria per Kass) on blood and CLED agar; wound specimens are sampled by Levine or swab technique and cultured aerobically and anaerobically; quantitative biopsy cultures (>10⁵ CFU/g) diagnose burn-wound infection [ESTABLISHED].

## 12. Synthesis

Methods are the reproducible substrate of microbiological knowledge: microscopy reveals structure, cultivation provides material, molecular methods reveal sequence, immunology reveals host response, and analytics reveals chemistry. Each method record in this encyclopedia anchors to standards (CLSI/EUCAST/FDA/WHO) and to the corpus chapters that apply them clinically, environmentally, or industrially. The layer ensures that claims about "how we know" resolve to verifiable protocols.

## Cross-References

- Chapter 121 (Organism Profiles Encyclopedia; MMC-27-121)
- Chapter 123 (Structures and Components Encyclopedia; MMC-27-123)
- Chapter 126 (Diseases and Pathogens Encyclopedia; MMC-27-126)
- Clinical microbiology methods (Part XV, Division 36); microscopy (Part XXII, Division 51); cultivation (Part XXII, Division 52); molecular methods (Part XXII, Division 53); experimental design (Part XXII, Division 54); bioinformatics (Part XXIII, Division 55–56)

## References / Further Reading

- CLSI M02 (disk diffusion), M07 (broth microdilution), M100 (performance standards).
- EUCAST breakpoint tables (eucast.org).
- Murray, Pfaller, *Clinical Microbiology* methods chapters.
- Bruker MALDI Biotyper documentation; FDA MALDI-TOF clearances.
- Caporaso et al. (2010) QIIME; Callahan et al. (2016) DADA2 for amplicon analysis.
- Wood, D. E., et al. (2019) Minimap2; Li, H. (2013) BWA.
- Knight, R., et al. (2018) best practices for microbiome analysis.
- ISO 15189 medical laboratory quality requirements.
