---
domain_id: MMC-03-021
title: Bacterial Internal Organization and Growth — Nucleoid, Ribosomes, Cell Division, Growth Kinetics, and Dormancy
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p3-4
keywords: [nucleoid, bacterial chromosome, ribosome, 70S, FtsZ, cell division, septum, growth curve, exponential phase, stationary phase, chemostat, dormancy, persister cells, VBNC]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/03_BACTERIOLOGY/CH021_BACTERIAL_INTERNAL_ORGANIZATION_GROWTH_DIVISION_DORMANCY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Bacterial Internal Organization and Growth — Nucleoid, Ribosomes, Cell Division, Growth Kinetics, and Dormancy

## Abstract

This chapter covers the internal architecture and dynamic physiology of bacteria: the nucleoid and its organization despite the absence of a nucleus; the 70S ribosome and protein synthesis; the cell-division machinery centered on FtsZ and the divisome; the kinetics of bacterial growth — exponential, stationary, and death phases — and the chemostat as a tool for studying steady-state growth; and the phenomenon of dormancy, including persister cells and viable-but-nonculturable (VBNC) states that underlie antibiotic tolerance and environmental survival. [ESTABLISHED]

## Keywords

Nucleoid; bacterial chromosome; supercoiling; histone-like proteins; ribosome; 70S; FtsZ; Z-ring; divisome; cell division; septum; growth curve; exponential growth; chemostat; stationary phase; persister cells; VBNC; dormancy.

## 1. The Nucleoid: Chromosome Organization Without a Nucleus

Bacterial cells lack a membrane-bound nucleus, yet their chromosome — typically a single circular molecule of 0.5–10 Mb — is highly organized within a region called the **nucleoid** [ESTABLISHED]. The nucleoid occupies about 15–30% of the cell volume and is not randomly distributed; it is organized into topologically associated domains (TADs) and loop structures by a combination of supercoiling, nucleoid-associated proteins (NAPs), and transcriptional activity [ESTABLISHED].

**DNA supercoiling:** the circular chromosome is maintained in a negatively supercoiled state by topoisomerases — DNA gyrase introduces negative supercoils using ATP, while topoisomerase I relaxes positive supercoils; topoisomerase IV decatenates daughter chromosomes after replication [ESTABLISHED]. Negative supercoiling compacts the DNA and facilitates transcription and replication; its disruption by antibiotics (fluoroquinolones inhibit gyrase/topoisomerase IV) is lethal [ESTABLISHED].

**Nucleoid-associated proteins (NAPs):** small, abundant proteins that bend, bridge, or coat DNA. Major NAPs include **HU** (a histone-like protein that compacts DNA), **IHF** (integration host factor, involved in site-specific recombination and gene regulation), **H-NS** (histone-like nucleoid-structuring protein, which silences horizontally acquired genes and AT-rich regions), **Fis** (factor for inversion stimulation), and **Dps** (DNA-binding protein from starved cells, which protects DNA during stress) [ESTABLISHED]. NAPs are not histones but perform analogous compaction functions; their regulation is a major mechanism of gene control [ESTABLISHED].

**Chromosome segregation:** in bacteria, chromosome segregation is coupled to the cell cycle but does not involve a mitotic spindle; instead, it relies on the **ParABS system** (partition proteins), **SMC complexes** (structural maintenance of chromosomes, related to eukaryotic cohesins), and **tethering to the cell poles** via PopZ and related proteins [ESTABLISHED]. The oriC region is replicated early and segregates to opposite cell halves while the rest of the chromosome is replicated; termination occurs at dif site resolved by XerCD recombinases [ESTABLISHED].

**Multiple chromosomes and plasmids:** some bacteria have multiple chromosomes (e.g., *Vibrio cholerae* has two circular chromosomes; *Burkholderia cepacia* has three) or linear chromosomes (e.g., *Borrelia*, *Streptomyces*, *Agrobacterium* has a linear chromosome and plasmids) [ESTABLISHED]. Plasmids are extrachromosomal replicons covered in CH023 [ESTABLISHED].

## 2. Ribosomes and Protein Synthesis

Bacterial ribosomes are **70S** particles (50S + 30S subunits) composed of rRNA (23S, 5S, 16S) and ~55 proteins [ESTABLISHED]. They are smaller than eukaryotic 80S ribosomes and are the target of many antibiotics: aminoglycosides and tetracyclines bind the 30S subunit; macrolides, chloramphenicol, and lincomycin bind the 50S subunit [ESTABLISHED]. The 70S ribosome translates mRNA with a distinct initiation mechanism: Shine-Dalgarno sequences base-pair with the 16S rRNA to position the start codon, and initiation factors IF1, IF2, and IF3 (homologs of eukaryotic eIFs) coordinate assembly [ESTABLISHED].

Protein synthesis in bacteria is tightly coupled to growth rate: fast-growing cells have more ribosomes per cell (up to ~70,000 in rapidly dividing *E. coli*) and higher translational capacity [ESTABLISHED]. Ribosome biogenesis involves rRNA transcription by RNA polymerase, ribosomal protein synthesis, and assembly in the cytoplasm; ribosome profiling (Ribo-seq) has revealed that translation is widespread on leaderless and small ORFs previously thought noncoding [EMERGING].

## 3. Cell Division: FtsZ and the Divisome

Bacterial cell division is a precisely timed, spatially regulated process centered on the **divisome** — a multiprotein complex that assembles at midcell and drives septation [ESTABLISHED].

**FtsZ** is a tubulin homolog that polymerizes into a ring (the Z-ring) at the future division site; GTP hydrolysis drives constriction [ESTABLISHED]. FtsZ is recruited by FtsA and ZipA (membrane anchors), and the Z-ring serves as a scaffold for recruitment of the divisome: FtsK (DNA translocase for chromosome segregation), FtsQ, FtsL, FtsB, FtsW, PBP3 (peptidoglycan transpeptidase for septum synthesis), and other proteins [ESTABLISHED]. The divisome synthesizes a new peptidoglycan layer inward (septum) while autolysins degrade the old wall at the division plane; the two daughter cells separate by lysis or, in some species, by sliding [ESTABLISHED].

**Spatial regulation:** the position of the Z-ring is controlled by the **Min system** (MinC/MinD oscillate to prevent polar division), **Nucleoid Occlusion (Noc)** (blocks division over the nucleoid), and **SlmA** (a DNA-binding protein that inhibits FtsZ near the nucleoid) [ESTABLISHED]. In *E. coli*, these systems ensure that division occurs only at midcell when chromosomes are segregated [ESTABLISHED]. Other bacteria use alternative positioning systems: **ParA/ParB** in *Caulobacter*, **DivIVA** in *Bacillus* and *Corynebacterium* for polar growth, and **PomZ/PomX** in *Myxococcus* [ESTABLISHED].

**Morphogenesis:** cell shape is determined by the cytoskeleton: **MreB** (bacterial actin homolog) forms helical cables that direct peptidoglycan synthesis along the sidewall, producing rods; **crescentin (CreS)** produces curved shapes in *Caulobacter*; and FtsZ alone produces cocci [ESTABLISHED]. Rod-shaped bacteria require MreB for elongation; cocci do not [ESTABLISHED].

**Cell cycle:** the bacterial cell cycle integrates chromosome replication, segregation, and division through overlapping regulatory circuits; in fast-growing cells, multiple rounds of replication can be ongoing simultaneously (multifork replication), and division occurs when a critical cell mass is reached [ESTABLISHED].

## 4. Growth Kinetics: Exponential, Stationary, and Death Phases

When bacteria are inoculated into fresh medium, they grow through a characteristic cycle [ESTABLISHED]:

- **Lag phase:** cells adapt to new conditions; no net growth; enzymes and transport systems are induced [ESTABLISHED].
- **Exponential (log) phase:** cells divide at a constant rate; population grows as N = N₀·e^(μt), where μ is the specific growth rate. In batch culture, doubling times range from ~20 min (*E. coli* at 37°C) to days or weeks for slow growers [ESTABLISHED].
- **Stationary phase:** nutrient depletion and waste accumulation stop net growth; cells enter a stress-resistant state with altered metabolism, increased stress proteins, and (in some species) biofilm formation or sporulation [ESTABLISHED].
- **Death phase:** viable cells decline as nutrients are exhausted and toxic products accumulate; death may be exponential or tailing due to persisters [ESTABLISHED].

**Monod kinetics:** in continuous culture, growth rate μ is related to substrate concentration S by μ = μ_max·S/(K_s + S), where K_s is the half-saturation constant — the substrate concentration at which growth is half-maximal [ESTABLISHED]. This relationship underlies chemostat theory and explains why bacteria grow faster at higher substrate concentrations up to a maximum [ESTABLISHED].

**Chemostats:** continuous-flow reactors maintain bacteria in exponential growth at steady state by continuously adding fresh medium and removing spent medium; they allow precise control of growth rate, substrate limitation, and dilution rate, and are used to study evolution, physiology, and competition [ESTABLISHED]. The chemostat was invented by Novick and Szilard in 1950 and remains a foundational tool in microbial physiology [HISTORICAL].

**Growth yields and energetics:** bacterial growth is limited by energy and carbon availability; the yield coefficient (Y = g cells/g substrate) reflects metabolic efficiency; maintenance energy (the energy required to stay alive without growth) is a key parameter in bioprocess engineering [ESTABLISHED].

## 5. Dormancy: Persisters, VBNC, and Environmental Survival

Bacteria do not always grow; many enter states of dormancy or reduced metabolism that allow survival under adverse conditions [ESTABLISHED]:

**Persister cells:** a small fraction (~0.01–1%) of a bacterial population enters a dormant, antibiotic-tolerant state without genetic change; persisters survive antibiotic exposure that kills the majority, and when conditions improve they resuscitate and regrow [ESTABLISHED]. Persisters are a major cause of chronic and recurrent infections (e.g., *Pseudomonas aeruginosa* in cystic fibrosis, *Staphylococcus aureus* biofilm infections) [ESTABLISHED]. Mechanisms include toxin-antitoxin modules (e.g., HipA7 in *E. coli*, RelE in *E. coli*), stringent response (ppGpp-mediated), and reduced metabolism [ESTABLISHED]. Persisters are not resistant mutants; they are phenotypic variants that can be killed by removing the antibiotic and allowing regrowth [ESTABLISHED].

**Viable-but-nonculturable (VBNC):** bacteria in environmental samples may be alive but unable to form colonies on standard media, often due to stress-induced physiological changes; VBNC cells can resuscitate under favorable conditions and are important in environmental persistence and infection recurrence [ESTABLISHED]. VBNC is distinct from persistence — it involves a physiological state change, not just dormancy [EMERGING].

**Endospores:** as covered in CH020, endospores are the ultimate dormancy structure for Bacillota, allowing survival for decades [ESTABLISHED].

**Stationary-phase survival:** cells in stationary phase upregulate stress proteins (GroEL, DnaK, σS/RpoS regulon), produce catalase and superoxide dismutase, and alter membrane composition to survive starvation and oxidative stress [ESTABLISHED]. The σS sigma factor is the master regulator of the general stress response in *E. coli* [ESTABLISHED].

**Environmental persistence:** bacteria in oligotrophic environments may have doubling times of days to years (e.g., *Candidatus* Pelagibacter in the ocean, estimated doubling time of ~1.3 days; deep subsurface bacteria with doubling times of years or decades) [EMERGING]. These slow-growing cells are difficult to cultivate and may be in a state of maintenance metabolism [EMERGING].

## 6. Metabolic Classes and Energy Generation Underlying Growth

Growth rate and yield are ultimately determined by energy metabolism, which varies widely among bacteria [ESTABLISHED].

**Energy sources:** bacteria are classified by energy source as **phototrophs** (light; cyanobacteria, purple/green sulfur bacteria), **chemolithotrophs** (inorganic chemicals; nitrifiers, sulfur oxidizers, iron oxidizers), and **chemoorganotrophs** (organic compounds; most heterotrophs) [ESTABLISHED]. Within chemoorganotrophs, **respirers** use an electron transport chain with an external electron acceptor (O₂, nitrate, sulfate, fumarate, metal oxides), while **fermenters** generate ATP by substrate-level phosphorylation without an external acceptor, producing reduced end-products (ethanol, lactate, butyrate, acetate, H₂) [ESTABLISHED].

**Oxygen relationships:** **obligate aerobes** require O₂; **facultative anaerobes** use O₂ when available but ferment otherwise; **microaerophiles** require low O₂; **aerotolerant anaerobes** grow in O₂ but ferment; **obligate anaerobes** are killed by O₂ (e.g., *Clostridium*, methanogens) [ESTABLISHED].

**Electron transport and ATP synthesis:** respiratory bacteria generate a proton motive force (pmf) across the membrane via electron transport chains; the pmf drives ATP synthesis by F₁F₀-ATP synthase and powers transport and motility [ESTABLISHED]. The pmf has two components — electrical (Δψ) and chemical (ΔpH) — and its magnitude (~150–200 mV) determines energy availability [ESTABLISHED].

**Biosynthesis and biomass:** growth requires not just energy but precursor molecules; bacteria synthesize amino acids, nucleotides, lipids, and cell-wall components from central metabolites; auxotrophs require external supply of specific nutrients [ESTABLISHED]. The balance between catabolism (energy generation) and anabolism (biomass synthesis) determines growth yield [ESTABLISHED].

**Temperature and pH optima:** bacteria have characteristic temperature optima (psychrophiles <20°C, mesophiles 20–45°C, thermophiles 45–80°C, hyperthermophiles >80°C) and pH optima (acidophiles <pH 3, neutrophiles pH 5–8, alkaliphiles >pH 9) that constrain their habitats [ESTABLISHED]. Enzymes are adapted to the optimum; deviations reduce growth rate [ESTABLISHED].

This metabolic diversity underlies the ecological success of bacteria and determines their roles in biogeochemical cycles, host interactions, and industrial applications [ESTABLISHED].

## 7. Growth Measurement and Experimental Approaches

Bacterial growth is measured by colony counts (CFU), optical density (OD₆₀₀), ATP bioluminescence, flow cytometry, and most-probable-number (MPN) methods [ESTABLISHED]. Colony counts measure viable cells but miss VBNC; OD measures total biomass including dead cells; flow cytometry can count individual cells and distinguish live/dead by membrane integrity dyes [ESTABLISHED].

**Synchronous cultures:** to study cell-cycle events, researchers synchronize cultures using starvation-recovery, DNA replication inhibitors (e.g., thymine starvation), or cell-size selection; synchronous cultures allow analysis of gene expression and division timing at single-cell resolution [ESTABLISHED].

**Single-cell analysis:** microfluidics and time-lapse microscopy have revealed that bacterial growth is not perfectly exponential at the single-cell level; cells show stochastic variation in growth rate, division timing, and gene expression, challenging the deterministic view of population growth [EMERGING].

## 8. Comparative Summary and Ecological Significance

Table 1 summarizes key growth parameters and dormancy strategies.

| Organism | Doubling time | Dormancy strategy | Habitat |
|---|---|---|---|
| *E. coli* | ~20 min (37°C) | Persisters, VBNC | Gut, environment |
| *Mycobacterium tuberculosis* | ~20 h | Intracellular persistence, VBNC | Human macrophages |
| *Candidatus* Pelagibacter | ~1.3 days | Low metabolism | Ocean surface |
| *Deinococcus radiodurans* | ~1–2 h | DNA repair, dormancy | Deserts, radiation sites |
| *Bacillus subtilis* | ~30 min | Endospores | Soil |
| *Clostridium difficile* | ~30–60 min | Endospores | Gut, environment |

## 9. Cell Cycle Regulation and Coordination of Replication and Division

The bacterial cell cycle integrates chromosome replication, segregation, and division through overlapping regulatory circuits [ESTABLISHED].

**Initiation control:** replication initiation at oriC is controlled by DnaA-ATP levels, which depend on growth rate, nutrient availability, and cell size; the datA locus and regulatory proteins (SeqA, Hda) sequester oriC after initiation to prevent re-initiation [ESTABLISHED]. In fast-growing cells, multiple rounds of replication overlap (multifork replication), and division occurs when a critical mass and chromosome number are achieved [ESTABLISHED].

**Segregation:** chromosome segregation is coupled to the cell cycle through the ParABS system (partition proteins that actively segregate plasmids and some chromosomes), SMC complexes (structural maintenance of chromosomes), and polar tethering (PopZ, TipN/TipF) [ESTABLISHED]. The oriC region is replicated early and segregates to opposite cell halves while the rest of the chromosome is replicated; termination occurs at dif site resolved by XerCD recombinases [ESTABLISHED].

**Division timing:** the Z-ring forms at midcell after chromosome segregation is complete; the Min system (MinC/MinD oscillate to prevent polar division), Nucleoid Occlusion (Noc blocks division over the nucleoid), and SlmA (DNA-binding protein that inhibits FtsZ near the nucleoid) ensure division occurs only at the correct site and time [ESTABLISHED].

**Cell-size control:** bacteria divide when they reach a critical size, not after a fixed time; the "adder" model proposes that cells add a constant volume before dividing, while the "sizer" model proposes division at a critical size; both are supported by different organisms and conditions [CONTESTED]. The coordination of size, chromosome number, and division timing is a central problem in bacterial cell biology [EMERGING].

**Single-cell variability:** at the single-cell level, division timing and growth rate are stochastic; cells in a population show significant variability in size at division, growth rate, and gene expression, challenging the deterministic view of the cell cycle [EMERGING]. Microfluidics and time-lapse microscopy have revealed that bacterial growth is not perfectly exponential at the single-cell level [EMERGING].

## 10. Bacterial Growth in Natural Environments

Bacterial growth in nature differs fundamentally from laboratory conditions [ESTABLISHED].

**Oligotrophy:** most environmental bacteria are oligotrophs adapted to low nutrient concentrations; they have high-affinity transporters, low maintenance energy, and slow growth rates; many have doubling times of days to years [ESTABLISHED].

**Biofilms:** bacteria in biofilms grow in structured communities with gradients of nutrients, oxygen, and waste; growth rates are heterogeneous, with slow-growing or dormant cells in the interior [ESTABLISHED].

**Host-associated growth:** bacteria in hosts face immune pressure, nutrient limitation, and competition; they often enter persistence or VBNC states or form biofilms [ESTABLISHED].

**Extreme environments:** bacteria in extreme environments have growth rates limited by temperature, pH, salinity, or pressure; their enzymes and membranes are adapted to the extremes [ESTABLISHED].

**Seasonal and spatial variation:** bacterial growth in nature is patchy and episodic; blooms follow nutrient pulses, and dormancy allows survival between favorable periods [ESTABLISHED].

## 11. Conclusion and Synthesis

Bacterial internal organization — the nucleoid, ribosomes, and cytoskeletal division machinery — is elegant in its simplicity: a single chromosome organized by supercoiling and NAPs, a 70S ribosome targeted by antibiotics, and a Z-ring-driven divisome that ensures accurate cell division [ESTABLISHED]. Growth kinetics follow predictable patterns — lag, exponential, stationary, death — and are quantified by Monod kinetics and chemostat theory; dormancy strategies — persisters, VBNC, endospores — explain bacterial survival through adverse conditions and antibiotic treatment [ESTABLISHED]. These dynamics are fundamental to bacterial ecology, pathogenesis, and industrial fermentation, and they frame the genetic and metabolic chapters that follow. [ESTABLISHED]

## Cross-References

- Chapter 16–18 (Bacterial Diversity; MMC-03-016–018)
- Chapter 19 (Bacterial Cell Envelope; MMC-03-019)
- Chapter 20 (Bacterial Motility, Adhesion, Endospores; MMC-03-020)
- Chapter 22 (Bacterial Genomes, Replication, Gene Expression; MMC-03-022)
- Division 9 (Microbial Cell Biology) — cell division and cytoskeleton across domains
- Division 12 (Microbial Ecology) — growth in natural environments

## References / Further Reading

- Prescott LM, Harley JP, Klein DA (2019). *Microbiology* (10th ed.). McGraw-Hill. (Growth kinetics and cell division.)
- Madigan MT, Bender KS, Buckley DH, Sattley WM, Stahl DA (2020). *Brock Biology of Microorganisms* (15th ed.). Pearson. (Chapters on growth, division, dormancy.)
- Novick A, Szilard L (1950). Description of the chemostat. *Science* 112:716–717.
- Monod J (1949). *The Growth of Bacterial Cultures*. Annual Reviews, Inc.
- Michalet X, et al. (2012). Nucleoid organization in bacteria. *Curr. Opin. Microbiol.* 15:187–193.
- Thanbichler M, Wang SC, Shapiro L (2005). The bacterial nucleoid and chromosome segregation. *Curr. Opin. Microbiol.* 8:181–188.
- Thanbichler M, Levin PA (2006). FtsZ and divisome dynamics in Escherichia coli during growth and division. *Annu. Rev. Microbiol.* 60:397–420.
- Levin PA, Shimabuku CM, Grossman AD (1998). Effect of spatial separation of Min proteins from the division site on division frequency. *EMBO J.* 17:6723–6731.
- Lewis K (2010). Persister cells. *Annu. Rev. Microbiol.* 64:357–372.
- Domingues S, Boisrame A, Azevedo N, Venturi V (2016). Prophages and persisters: new insights into the persistence phenomenon. *J. Bacteriol.* 198:254–263.
- Rojarska A, Dziuba D, Król E (2019). Viable but non-culturable state in bacteria: mechanisms and applications. *Microorganisms* 7:231.
