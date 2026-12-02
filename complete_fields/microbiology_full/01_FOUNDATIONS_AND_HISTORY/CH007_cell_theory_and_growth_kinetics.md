---
domain_id: MMC-01-007
title: "Cell Theory, Microbial Cell Organisation, and Growth Kinetics"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p1-2
keywords: [cell theory, prokaryotic cell, eukaryotic cell, microbial cell, binary fission, growth curve, generation time, chemostat, microbial growth kinetics]
evidence_labels: [ESTABLISHED, EMERGING, HISTORICAL, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/01_FOUNDATIONS_AND_HISTORY/CH007_cell_theory_and_growth_kinetics.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Cell Theory, Microbial Cell Organisation, and Growth Kinetics

## Abstract

This chapter treats the foundational concepts of microbiology: the cell theory and its microbial extensions; the organisational differences between prokaryotic (bacterial and archaeal) and eukaryotic microbial cells; the mechanisms of microbial reproduction and growth; the mathematics of growth kinetics (exponential growth, generation time, Monod kinetics, chemostats); and the measurement of microbial growth. It establishes the quantitative and conceptual framework on which all subsequent chapters on cell biology, genetics, physiology, and ecology depend.

## Keywords

Cell theory; prokaryotic cell; eukaryotic cell; binary fission; growth curve; generation time; Monod kinetics; chemostat; microbial growth; viable count.

## 1. The Cell Theory and Its Microbial Extensions

The cell theory—that all organisms are composed of cells and that all cells arise from pre-existing cells—was formulated in 1838–1839 by Matthias Jakob Schleiden and Theodor Schwann, and completed by Rudolf Virchow's *omnis cellula e cellula* (1858) [HISTORICAL]. The theory was developed primarily from plant and animal tissues; microorganisms were initially thought to be "infusoria" or "animalcules" outside the cellular framework [HISTORICAL]. The extension of cell theory to microbes required the recognition that bacteria and other unicellular organisms are cells—complete, self-contained units of life—rather than mere particles or fluids [ESTABLISHED]. This recognition was gradual: Ehrenberg classified bacteria as "Infusionsthierchen"; Cohn demonstrated their cellular nature; and the electron microscope finally confirmed that bacteria possess the internal structures expected of cells [ESTABLISHED].

## 2. Prokaryotic versus Eukaryotic Cells

The fundamental division in cellular organisation is between prokaryotes (bacteria and archaea) and eukaryotes (fungi, protists, microalgae, and all multicellular organisms) [ESTABLISHED]. Prokaryotic cells lack a membrane-bound nucleus; their chromosome is typically a single circular molecule in a nucleoid region; they lack membrane-bound organelles; and they possess a peptidoglycan cell wall (in bacteria) or S-layer protein coat (in archaea) [ESTABLISHED]. Eukaryotic cells possess a nucleus, membrane-bound organelles (mitochondria, chloroplasts, Golgi apparatus, endoplasmic reticulum), and a cytoskeleton; their cells are typically larger and more compartmentalised [ESTABLISHED]. These organisational differences reflect deep evolutionary divergence and underlie the fundamental distinctions between the domains of life [ESTABLISHED].

## 3. Bacterial Cell Organisation

Bacterial cells are typically 0.5–5 µm in length and possess a characteristic envelope: a cytoplasmic membrane (a phospholipid bilayer with proteins), a peptidoglycan cell wall (in most bacteria), and, in Gram-negative bacteria, an outer membrane containing lipopolysaccharide [ESTABLISHED]. The cytoplasm contains ribosomes (70S, smaller than eukaryotic 80S), the nucleoid (the chromosome and associated proteins), and various inclusions (storage granules, gas vesicles, magnetosomes) [ESTABLISHED]. Many bacteria possess appendages—flagella for motility, pili and fimbriae for attachment and conjugation—that extend beyond the cell envelope [ESTABLISHED]. The cell envelope is the primary interface between the cell and its environment, and its structure determines Gram staining, antibiotic susceptibility, and environmental tolerance [ESTABLISHED].

## 4. Archaeal Cell Organisation

Archaeal cells share the prokaryotic plan with bacteria but differ in key details. Their membranes contain ether-linked isoprenoid lipids (often forming monolayers or bilayers) rather than ester-linked fatty acids; their cell walls lack peptidoglycan (many have S-layer protein coats or pseudopeptidoglycan); and their information-processing machinery (DNA replication, transcription, translation) more closely resembles eukaryotes [ESTABLISHED]. Archaeal ribosomes are also distinct. These differences reflect the deep evolutionary separation of the three domains [ESTABLISHED].

## 5. Eukaryotic Microbial Cell Organisation

Eukaryotic microbes—yeasts, moulds, protozoa, and microalgae—possess the full complement of eukaryotic organelles. Yeasts (*Saccharomyces cerevisiae*, *Schizosaccharomyces pombe*) are unicellular fungi with a nucleus, mitochondria, and a chitinous cell wall; they reproduce by budding or fission [ESTABLISHED]. Protozoa exhibit diverse forms: *Paramecium* has cilia and a complex oral apparatus; *Amoeba* moves by pseudopodia; *Plasmodium* has an apicoplast (a relict plastid) and specialized organelles for invasion [ESTABLISHED]. Microalgae possess chloroplasts for photosynthesis. The compartmentalisation of eukaryotic cells enables processes—phagocytosis, lysosomal digestion, motility—that are fundamentally different from prokaryotic strategies [ESTABLISHED].

## 6. Viral "Cells": The Acellular Exception

Viruses are not cells: they lack ribosomes, cannot synthesise proteins independently, and have no metabolism of their own [ESTABLISHED]. A virus consists of nucleic acid (DNA or RNA) enclosed in a protein capsid, sometimes with an envelope derived from host membranes [ESTABLISHED]. Viruses replicate only inside host cells, hijacking the host's machinery to produce new virions [ESTABLISHED]. Their acellular nature places them outside the cell theory, though they are studied by microbiological methods and are included in the corpus for practical and biological reasons [ESTABLISHED].

## 7. Microbial Reproduction and Cell Division

Bacteria reproduce primarily by binary fission: the chromosome replicates, the cell elongates, and a septum forms to divide the cell into two daughters [ESTABLISHED]. The process is coordinated by the divisome, a protein complex that includes FtsZ (a tubulin homolog) and other proteins that localise the division site [ESTABLISHED]. Some bacteria exhibit alternative strategies: budding (e.g., *Caulobacter*), fragmentation (e.g., *Streptomyces*), or complex developmental programmes (e.g., sporulation in *Bacillus* and *Clostridium*) [ESTABLISHED]. Archaea generally reproduce by binary fission or budding, with some exhibiting a distinct cell cycle [ESTABLISHED]. Eukaryotic microbes reproduce by mitosis (vegetative) and meiosis (sexual), with yeasts undergoing budding followed by nuclear division [ESTABLISHED]. Viruses replicate by hijacking host cells, with lytic and lysogenic cycles [ESTABLISHED].

## 8. The Bacterial Cell Cycle

The bacterial cell cycle consists of three phases: B (birth to initiation of replication), C (replication), and D (division) [ESTABLISHED]. Under rapid growth, multiple rounds of replication can overlap, so that cells contain multiple chromosomes or partially replicated chromosomes [ESTABLISHED]. The cell cycle is regulated by the concentration of the initiator protein DnaA, which binds to the origin of replication (*oriC*) and triggers replication when its concentration exceeds a threshold [ESTABLISHED]. The divisome assembles at midcell and coordinates septum formation and chromosome segregation [ESTABLISHED]. The molecular details are treated in the bacterial cell biology division.

## 9. Growth Kinetics: The Mathematics of Exponential Growth

Microbial growth is often exponential: each cell divides to produce two daughters, so the population doubles at regular intervals [ESTABLISHED]. The simplest model is dN/dt = μN, where N is the population size, t is time, and μ is the specific growth rate (per unit time) [ESTABLISHED]. The solution is N(t) = N₀e^(μt), and the doubling time (generation time) is g = ln2/μ [ESTABLISHED]. For *E. coli* under optimal conditions, μ ≈ 2 h⁻¹ and g ≈ 20 minutes; under less favourable conditions, growth rates are lower [ESTABLISHED]. Exponential growth cannot continue indefinitely: nutrients are depleted, waste products accumulate, and the population enters stationary phase [ESTABLISHED].

## 10. The Growth Curve

When a microbial population is grown in a closed system (batch culture), it typically exhibits four phases: lag phase (cells adapt to new conditions, no net growth), exponential phase (logarithmic growth at maximum rate), stationary phase (growth ceases as nutrients are depleted or waste accumulates), and death phase (viable cells decline) [ESTABLISHED]. The lag phase duration depends on the physiological state of the inoculum and the new environment; the exponential phase is the period of maximum growth rate; the stationary phase represents a balance between growth and death; and the death phase reflects the accumulation of toxic products or starvation [ESTABLISHED]. The growth curve is a fundamental tool for characterising microbial physiology and is treated in detail in the growth and reproduction division.

## 11. Continuous Culture and the Chemostat

Continuous culture maintains microbes in exponential growth indefinitely by continuously supplying fresh medium and removing spent medium [ESTABLISHED]. The chemostat is the most common continuous-culture device: fresh medium flows in at a constant rate, and culture flows out at the same rate, maintaining a constant volume and, at steady state, a constant population density [ESTABLISHED]. The dilution rate (D = F/V, where F is flow rate and V is volume) determines the growth rate: at steady state, μ = D, and the population density is determined by the Monod equation (see below) [ESTABLISHED]. The chemostat allows study of growth under constant, defined conditions and is a standard tool in physiology, ecology, and evolution experiments [ESTABLISHED].

## 12. Monod Kinetics and Nutrient Limitation

Jacques Monod (1949) proposed that the specific growth rate depends on the concentration of the limiting nutrient according to μ = μ_max S/(K_s + S), where μ_max is the maximum growth rate, S is the substrate concentration, and K_s is the half-saturation constant (the substrate concentration at which μ = μ_max/2) [ESTABLISHED]. This equation describes the transition from nutrient-limited growth (low S, μ proportional to S) to saturation (high S, μ approaches μ_max) [ESTABLISHED]. Monod kinetics underlie our understanding of nutrient competition, chemostat dynamics, and the ecological strategies of microbes [ESTABLISHED]. The parameters μ_max and K_s are diagnostic of a strain's competitive ability: organisms with high μ_max and low K_s are superior competitors under nutrient limitation [ESTABLISHED].

## 13. Measuring Microbial Growth

Microbial growth can be measured by several methods: viable plate counts (colony-forming units), direct microscopic counts (total cells), turbidity (optical density), dry weight, ATP content, and molecular methods (qPCR, metagenomics) [ESTABLISHED]. Each method has advantages and limitations: viable counts measure only culturable cells; direct counts include dead cells; turbidity is quick but indirect; molecular methods detect DNA regardless of viability [ESTABLISHED]. The choice of method depends on the question: viable counts for infectious dose, direct counts for total biomass, turbidity for growth curves, and molecular methods for community analysis [ESTABLISHED]. These methods are treated in the quantification division.

## 14. Dormancy, Viability, and the VBNC State

Not all cells in a microbial population are actively growing. Many bacteria can enter dormant states—spores, cysts, or viable-but-non-culturable (VBNC) states—in response to stress [ESTABLISHED]. VBNC cells are metabolically inactive but retain the potential to resume growth when conditions improve; they are detected by molecular methods but not by standard culture [ESTABLISHED]. Dormancy is a major survival strategy in soil, sediment, and host-associated environments, and it complicates both enumeration and risk assessment [ESTABLISHED]. These states are treated in the stress response and survival divisions.

## 15. Growth in Natural Environments

Microbes in natural environments rarely grow at the maximum rates observed in the laboratory. Nutrient limitation, temperature fluctuations, predation, and competition constrain growth [ESTABLISHED]. Many environmental microbes have generation times measured in days or years, not minutes [ESTABLISHED]. The deep subsurface biosphere contains cells with estimated generation times of decades to millennia [EMERGING]. These slow-growing cells challenge the assumption that microbial evolution is always rapid, and they complicate efforts to model microbial communities [EMERGING]. Environmental growth dynamics are treated in the ecology divisions.

## 16. Cell Size and Its Consequences

Microbial size is constrained by physics and biochemistry. The surface-area-to-volume ratio scales as 1/r, so small cells have high surface-to-volume ratios, enabling rapid nutrient uptake by diffusion [ESTABLISHED]. Small size also permits high specific metabolic rates and rapid growth [ESTABLISHED]. However, there is a lower limit: the smallest cells (~200 nm) must fit the minimal complement of ribosomes, DNA, and membrane needed for independent metabolism [ESTABLISHED]. At the upper end, some cyanobacteria and giant viruses exceed 1 µm, approaching eukaryotic cell sizes [ESTABLISHED]. These constraints are treated in the cell biology divisions.

## 17. Comparative Cell Biology

The comparison of prokaryotic, archaeal, and eukaryotic cells reveals both unity and diversity. All cells share a common ancestry (LUCA) and use the same genetic code, ribosomes, and core metabolic pathways [ESTABLISHED]. However, they differ in compartmentalisation, information processing, and cell envelope structure [ESTABLISHED]. The three-domain system (Woese, 1990) formalises these differences; the endosymbiotic origin of mitochondria and chloroplasts explains the eukaryotic cell's complexity [ESTABLISHED]. These comparative principles are treated in the evolution divisions.

## 18. Cell Envelope Diversity

The cell envelope is the interface between the cell and its environment, and its structure varies enormously across microbes [ESTABLISHED]. Gram-positive bacteria have a thick peptidoglycan layer (20–80 nm) external to the cytoplasmic membrane; Gram-negative bacteria have a thin peptidoglycan layer sandwiched between the cytoplasmic membrane and an outer membrane containing lipopolysaccharide [ESTABLISHED]. Some bacteria lack peptidoglycan entirely (Mycoplasmatota) or have unusual envelopes (the S-layer of some archaea and bacteria, the outer sheath of cyanobacteria) [ESTABLISHED]. The envelope determines permeability, antibiotic susceptibility, and environmental tolerance [ESTABLISHED]. These variations are treated in the cell biology divisions.

## 19. The Nucleoid and Chromosome Organisation

Bacterial chromosomes are typically single circular molecules of double-stranded DNA, ranging from ~0.5 Mb (smallest genomes) to ~10 Mb (largest) [ESTABLISHED]. The chromosome is organised in a nucleoid region, not membrane-bound, and is compacted by nucleoid-associated proteins (NAPs) and supercoiling [ESTABLISHED]. Some bacteria have linear chromosomes or multiple chromosomes; some are polyploid [ESTABLISHED]. The nucleoid is a dynamic structure that changes during the cell cycle, and its organisation affects gene expression and replication [ESTABLISHED]. These details are treated in the bacterial genetics division.

## 20. Inclusion Bodies and Storage

Microbial cells contain various inclusions: storage granules (glycogen, polyhydroxybutyrate, polyphosphate, sulfur), gas vesicles (for buoyancy in aquatic bacteria), magnetosomes (for magnetotaxis), and carboxysomes (for CO₂ fixation) [ESTABLISHED]. These inclusions reflect metabolic strategies and environmental adaptations [ESTABLISHED]. For example, polyhydroxybutyrate granules store carbon for use when nutrients are scarce; gas vesicles allow cyanobacteria to regulate their position in the water column; magnetosomes allow magnetotactic bacteria to orient along magnetic field lines [ESTABLISHED]. These structures are treated in the cell biology division.

## 21. Cell Differentiation in Microbes

Many microbes exhibit cell differentiation: morphological and physiological changes during the life cycle that are not simply growth [ESTABLISHED]. *Caulobacter crescentus* alternates between motile swarmer and sessile stalked cells; *Bacillus subtilis* forms endospores under stress; *Streptomyces* forms aerial hyphae and spores through a complex programme; and many cyanobacteria form heterocysts for nitrogen fixation [ESTABLISHED]. These developmental programmes involve sophisticated gene regulatory networks and are treated in the cell biology and genetics divisions [ESTABLISHED].

## 22. Bioenergetics and Growth Yield

Growth yield—the biomass produced per unit of substrate consumed—is a measure of metabolic efficiency [ESTABLISHED]. The theoretical maximum yield depends on the energy source and the efficiency of energy conservation; in practice, yields are lower due to maintenance energy requirements and inefficiencies [ESTABLISHED]. The maintenance energy—the energy required to keep cells alive without growth—becomes significant at low growth rates and explains why slow-growing environmental microbes have low yields [ESTABLISHED]. Bioenergetic constraints shape microbial ecology and evolution [ESTABLISHED]. These principles are treated in the metabolism division.

## 23. Water: The Universal Solvent

Water is essential for microbial life because it serves as the solvent for all biochemical reactions, the medium for nutrient transport, and the environment in which membranes and proteins function [ESTABLISHED]. Microbes can tolerate a range of water activities (a_w), from ~0.99 in most environments to ~0.6 in hypersaline brines; below this threshold, growth ceases because essential proteins and membranes lose function [ESTABLISHED]. Halophiles and xerophiles have evolved strategies—compatible solutes, specialised proteins, modified membranes—to cope with low water activity [ESTABLISHED]. Water activity is a key parameter in food preservation and environmental microbiology [ESTABLISHED].

## 24. Temperature and Growth

Microbial growth occurs over an enormous temperature range: from below 0 °C (psychrophiles) to above 100 °C (hyperthermophiles, mostly archaea) [ESTABLISHED]. Each organism has a minimum, optimum, and maximum temperature; growth rate increases with temperature up to the optimum, then declines rapidly as proteins denature and membranes destabilise [ESTABLISHED]. The temperature coefficient (Q₁₀) describes the rate change per 10 °C increase; for most microbes, Q₁₀ ≈ 2 within the growth range [ESTABLISHED]. Temperature adaptation is a major axis of microbial ecology and evolution [ESTABLISHED]. These adaptations are treated in the extremophile divisions.

## 25. pH and Growth

Microbial growth occurs over a wide pH range: acidophiles grow below pH 3, neutrophiles around pH 7, and alkaliphiles above pH 10 [ESTABLISHED]. pH affects enzyme activity, membrane potential, and nutrient availability; cells maintain internal pH homeostasis through proton pumps and buffering [ESTABLISHED]. Acidophiles and alkaliphiles have evolved specialised mechanisms—modified membranes, unique proteins, and active pH regulation—to survive extreme pH [ESTABLISHED]. These adaptations are treated in the extremophile divisions.

## 26. Open Questions and Further Directions

Open questions in growth kinetics include how cells coordinate growth rate with cell size and division timing, how dormancy is regulated at the molecular level, and how growth laws differ between fast-growing laboratory strains and slow-growing environmental microbes [EMERGING]. The "growth law" literature (e.g., Scott et al.'s work on *E. coli* growth laws) shows that growth rate is coupled to ribosome content, metabolic allocation, and cell size in predictable ways [ESTABLISHED]. Extending these laws to diverse microbes remains an active frontier [EMERGING].

## 27. Conclusion / Synthesis

The cell theory, extended to microbes, provides the conceptual foundation of microbiology. Prokaryotic and eukaryotic cells represent two fundamental organisational strategies, with archaea occupying an intermediate position; viruses are acellular exceptions. Microbial growth follows predictable kinetics—exponential growth limited by nutrients and described by Monod kinetics—with generation times ranging from minutes to millennia depending on environment. These concepts underpin all subsequent chapters on cell biology, genetics, physiology, and ecology.

## Cross-References

- Chapter 8 (Microbial Inheritance, Metabolism, and Evolutionary Principles; MMC-01-008)
- Chapter 9 (Host–Microbe Relations, Communities, and Microbial Biotechnology; MMC-01-009)
- Chapter 13 (Origins of Life and the Last Universal Common Ancestor; MMC-02-013)

## References / Further Reading

- Schleiden, M. J. (1838). *Contributions to Phytogenesis*. F. Hofmann.
- Schwann, T. (1839). *Microscopical Researches into the Accordance in the Structure and Growth of Animals and Plants*. Sydenham Society.
- Virchow, R. (1858). *Die Cellularpathologie*. (English translation 1860.)
- Monod, J. (1949). *The Growth of Bacterial Cultures*. Annual Reviews of Microbiology, 3, 371–394.
- Madigan, M. T., Bender, K. S., Buckley, D. H., et al. (2021). *Brock Biology of Microorganisms* (16th ed.). Pearson.
- Prescott, L. M., Harley, J. P., & Klein, D. A. (2017). *Microbiology* (10th ed.). McGraw-Hill.
- Woese, C. R., Kandler, O., & Wheelis, M. L. (1990). Towards a natural system of organisms. *PNAS*, 87(12), 4576–4579.
