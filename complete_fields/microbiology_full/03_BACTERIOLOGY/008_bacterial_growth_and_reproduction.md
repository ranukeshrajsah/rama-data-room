---
domain_id: "MB-II-08"
title: "Bacterial Growth and Reproduction"
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-8
keywords: [bacterial growth, binary fission, bacterial cell cycle, batch culture, exponential phase, stationary phase, death phase, generation time, chemostat, turbidostat, biofilm growth, population dynamics, growth limitation]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/03_BACTERIOLOGY/008_bacterial_growth_and_reproduction.md
document_type: document
last_reviewed: 2026-11-25
---

# Bacterial Growth and Reproduction

## Abstract

Bacterial growth and reproduction describe the processes by which a bacterial cell increases its biomass, replicates its genome, divides, and gives rise to a population that expands or declines according to environmental conditions. For most bacteria, reproduction occurs by binary fission — a tightly orchestrated progression through an S phase (DNA replication), a G2 phase, and a division event driven by the conserved cell-cycle machinery centered on FtsZ at the division septum. Populations exhibit characteristic growth kinetics, classically described in batch culture by lag, exponential (log), stationary, and death phases. Growth rate is governed by nutrient availability, temperature, pH, oxygen tension, water activity, and a host of interacting environmental factors, and it can be quantified by generation time, growth rate constants, and cell-density measurements. Continuous-culture devices such as the chemostat and turbidostat decouple growth from nutrient exhaustion and have become central tools of physiology, evolution experiments, and industrial biotechnology. Biofilm growth, adaptive heterogeneity, and the distinction between viable and non-viable cells complicate the simple exponential picture and underpin much of modern research on persistence, pathogenesis, and resistance. This chapter reviews each of these topics at the level of both mechanism and quantitative description, with connections to the companion chapters on bacterial genetics and physiology in this volume.

## Keywords

binary fission; bacterial cell cycle; FtsZ; growth phases; lag phase; exponential phase; stationary phase; death phase; generation time; growth kinetics; batch culture; continuous culture; chemostat; turbidostat; biofilm; population dynamics; viable counts; viable-but-nonculturable cells

## 1. Binary Fission and the Bacterial Cell Cycle

Most bacteria reproduce by binary fission: a single cell elongates, replicates its chromosome, assembles a division apparatus at the cell midpoint, and partitions its contents between two daughter cells that are typically similar in size to one another and roughly equal in generation time to the parent. Binary fission is not a passive splitting event but an ordered, genetically regulated cycle analogous to eukaryotic mitosis in function, though mechanistically distinct. [ESTABLISHED]

Under nutrient-rich conditions the bacterial cell cycle can be simplified to two overlapping phases conventionally labeled B (growth/mass accumulation, during which the cell elongates and produces membrane, ribosomes, and metabolites) and C (chromosome replication). When replication is faster than doubling, multiple overlapping rounds of replication may occur, producing cells with multiple chromosome copies (polyploidy or multifork replication), as is common in fast-growing *Escherichia coli*. [ESTABLISHED]

The physical act of division is driven by the FtsZ protein, a tubulin homolog that polymerizes at the future division site to form the Z-ring, which constricts and recruits a downstream divisome containing proteins such as FtsA, FtsB, FtsK, FtsI (penicillin-binding protein 3), and the septal peptidoglycan synthase. FtsZ was first identified through cell-division mutants and has since been shown to be highly conserved across bacteria, making it a target for several antibiotic classes. [ESTABLISHED]

Growth rate and cell-cycle timing are intertwined: under fast-growth conditions bacteria may spend relatively more time in B and less in a discrete post-replication period, while slow-growing cells introduce additional phases (analogous to eukaryotic G1, S, G2, M) to enforce origin-to-terminus synchrony and prevent premature septation. Mathematical models (cooper-helmstetter models) relate doubling time to the durations of replication and division. [ESTABLISHED]

## 2. Growth Phases in Batch Culture

When bacteria are inoculated into a closed vessel containing a fixed quantity of medium, the population follows a characteristic four-phase growth curve that has been a cornerstone of bacteriology since the late nineteenth century. [ESTABLISHED]

### 2.1 Lag Phase

During the lag phase, cell number (and usually cell mass) remains approximately constant or increases slowly while the cells adapt to the new medium. Cells may be reactivating metabolism, synthesizing missing enzymes, repairing DNA damage, and recovering from stress imposed during transfer or storage. Lag duration depends on the physiological state of the inoculum, the degree of nutritional and environmental change, and can range from minutes to many hours; inoculum age and starvation strongly lengthen it. [ESTABLISHED]

### 2.2 Exponential (Log) Phase

In exponential phase, cells grow and divide at a maximal rate, doubling population size at regular intervals; on a semilogarithmic plot of cell number versus time, growth is linear. During this phase the culture is balanced: all components of the cell are synthesized proportionally, generation time is constant, and the specific growth rate µ reaches its maximum for the given conditions. Exponential-phase cultures are most susceptible to many antimicrobials and are the preferred physiological state for physiological and biochemical studies, although they are metabolically heterogeneous in ways that complicate "pure" interpretation. [ESTABLISHED]

### 2.3 Stationary Phase

Stationary phase begins when growth ceases despite continued viability. Nutrient depletion, accumulation of inhibitory metabolites (acetate, organic acids, ammonia), oxygen limitation, or pH shifts trigger a global transcriptional response. Cells in stationary phase are smaller, denser, and more stress-resistant; many species induce the RpoS (σ^S) general-stress sigma factor, alter cell-wall composition, and may enter subpopulations of "persister" cells that tolerate antibiotics without genetic resistance. Stationary phase is not homogeneous: some cells continue slow metabolism, some enter dormant or VBNC states, and biofilm formation is often promoted. [ESTABLISHED]

### 2.4 Death Phase

In death phase, viable cell numbers decline. Cells die from nutrient exhaustion, toxic buildup, and loss of membrane integrity; however, death is asynchronous and lysis may release nutrients that support a small surviving subpopulation, producing "cryptic growth" or regrowth upon subculturing. The apparent death rate may therefore underestimate the residual viable fraction, which is a recurrent source of error in viability assays. [ESTABLISHED]

## 3. Generation Time and Growth Kinetics

Generation time (doubling time, *T*ₑ or *t*g) is the interval required for a population to double under specified conditions. It varies enormously among species and conditions: *Mycobacterium tuberculosis* may require ~18–24 hours per generation, while *E. coli* under ideal conditions doubles in ~20 minutes, and some copiotrophic marine bacteria and *Vibrio* species can double in well under an hour. Slow growers dominate soil, oligotrophic environments, and chronic infections. [ESTABLISHED]

The specific growth rate µ is defined as the number of doublings per unit time; it can be determined from the slope of the natural-logarithm cell-density curve: µ = (ln *N*₂ − ln *N*₁)/(*t*₂ − *t*₁). Its inverse (1/µ, with appropriate unit conversion) is the generation time. Maximum specific growth rate µmax and the half-saturation constant *K*s are the two parameters of the Monod equation, µ = µmax·[S]/(*K*s + [S]), which relates growth rate to limiting-substrate concentration and remains the standard phenomenological description of bacterial growth. [ESTABLISHED]

Growth kinetics must be measured on log scales because populations grow multiplicatively; linear-scale measurements obscure the exponential character and can produce misleading estimates of rates and yields. [ESTABLISHED]

## 4. Batch Culture

Batch culture — inoculating a closed vessel of sterile medium and allowing growth until nutrients are exhausted — is the classical and most widely used growth system. It is simple, inexpensive, and well suited to physiology, antibiotic susceptibility testing, and industrial fermentations with defined endpoints. Its limitations are inherent to its design: growth rate declines continuously after the exponential phase, product formation is coupled to growth, and the culture is never in a true steady state. Most industrial and laboratory processes are therefore "fed-batch" variants in which nutrients are added incrementally to extend productive growth while controlling overflow metabolism and oxygen demand. [ESTABLISHED]

Batch systems also produce important artifacts. For example, "growth" measured by turbidity includes dead cells and debris; viable plate counts can decline while total cell mass appears stable; and population heterogeneity means that cells sampled from different phases are not physiologically interchangeable. Careful experimental design requires specifying whether measurements report cell number, cell mass, colony-forming units, or metabolic activity. [ESTABLISHED]

## 5. Continuous Culture

Continuous culture keeps a population at a constant density and growth rate by continuously supplying fresh medium and removing culture effluent at controlled rates. Two canonical devices dominate the field: the chemostat and the turbidostat.

### 5.1 The Chemostat

In a chemostat, fresh medium flows into a well-stirred culture vessel at flow rate *F* and volume *V*, giving a dilution rate *D* = *F*/*V*. Cells grow at a rate set by the limiting nutrient according to Monod kinetics; when *D* < µmax, the culture reaches a steady state in which growth exactly balances dilution outflow, and the residual nutrient concentration adjusts to *S* = *K*s·*D*/(µmax − *D*). The cell density at steady state is (Y/(*D*))·(S₀ − *S*), where *Y* is the yield coefficient. By varying *D*, the investigator can impose and sustain any growth rate below µmax — a capability impossible in batch culture — making the chemostat the principal tool for studying growth-rate-dependent physiology, evolution under constant selection, and industrial continuous fermentation. [ESTABLISHED]

### 5.2 The Turbidostat

A turbidostat instead maintains a constant cell density (measured by turbidity) by modulating either the flow rate or the nutrient concentration: when cell density falls below setpoint, flow is reduced or nutrients enriched; when it rises, dilution increases. Because the growth rate is not fixed a priori, turbidostats are used for selecting for maximum growth rate ("faster" mutants are retained) and for studies requiring constant biomass rather than constant growth rate. [ESTABLISHED]

### 5.3 Other Continuous Systems

Auxostat variants hold a physiological parameter constant by feedback control; perfusion systems and membrane bioreactors retain cells while exchanging medium; and microfluidic "mother machines" track single cells across many generations. Each sacrifices some simplicity for a specific experimental control. [ESTABLISHED]

## 6. Biofilm Growth

Biofilm growth is a surface-associated mode of bacterial growth in which cells embed themselves in a self-produced extracellular polymeric substance (EPS) matrix composed of polysaccharides, proteins, and extracellular DNA. Biofilms form on virtually every submerged surface — medical devices, industrial pipes, aquatic substrates, and host tissues — and proceed through attachment of planktonic cells, reversible then irreversible adhesion, microcolony formation, maturation into a structured three-dimensional community, and eventual dispersal of planktonic cells that seed new surfaces. [ESTABLISHED]

Biofilm physiology differs fundamentally from planktonic growth. Diffusion gradients through EPS create microniches of oxygen, nutrient, and pH; cells in the interior may enter slow-growth or VBNC states; horizontal gene transfer is enhanced; and antibiotic tolerance rises by one to three orders of magnitude independent of acquired resistance genes. The canonical developmental model was established largely through work on *Pseudomonas aeruginosa* biofilms (Costerton's group and subsequent investigators). Understanding biofilm formation is essential for treating device-associated infections, dental plaque, and chronic wounds, and for engineering beneficial biofilms in bioremediation and industrial biocatalysis. [ESTABLISHED]

## 7. Bacterial Population Dynamics

Bacterial populations are rarely uniform; their dynamics are shaped by interactions among genotypes, phenotypes, and the environment. Key processes include selection of faster-growing variants (e.g., "small colony variants" and compensatory mutants in chronic infections), bet-hedging through phenotypic heterogeneity, persister-cell formation, cross-feeding and syntrophy in mixed communities, and density-dependent regulation via quorum sensing. [ESTABLISHED]

Quorum sensing — the production and sensing of autoinducer molecules (acyl-homoserine lactones in Gram-negatives, peptides in Gram-positives) that coordinate gene expression as a function of population density — modulates virulence factor production, bioluminescence, and biofilm maturation in species such as *Vibrio fischeri*, *Pseudomonas aeruginosa*, and *Staphylococcus aureus*. Recent work shows quorum-sensing signals also mediate interspecies and even interkingdom communication. [ESTABLISHED]

Population dynamics also connect growth to evolution: serial transfer and chemostat experiments (notably Lenski's *E. coli* long-term evolution experiment, running since 1988) demonstrate that growth-rate advantages, trade-offs, and occasional mutator phenotypes drive rapid adaptation. Frequency-dependent selection, where rare types are favored (e.g., siderophore "cheaters" that exploit public goods), maintains diversity in many natural populations. [ESTABLISHED]

## 8. Growth Limitation

Growth limitation occurs whenever an essential factor is supplied below the concentration needed to saturate its uptake or utilization systems. The limiting factor — termed the growth-limiting substrate — can be a carbon source, nitrogen, phosphorus, sulfur, iron, oxygen, or any other essential nutrient or physical factor. Liebig's law of the minimum applies qualitatively: growth proceeds at the rate permitted by the scarcest essential resource until that resource is replenished or another becomes limiting. [ESTABLISHED]

Cells respond to limitation by upregulating high-affinity transporters (e.g., *E. coli*'s multiple ammonium and phosphate uptake systems), inducing starvation-survival programs, scavenging alternative substrates, and, in some species, entering dormancy. Limitation is not merely a laboratory concept: natural environments are almost always limited in one or more resources, which is why oligotrophic bacteria dominate most habitats and why copiotrophs flourish only transiently after nutrient pulses. [ESTABLISHED]

## 9. Nutrient Limitation and Growth Yield

Nutrient limitation directly controls both rate and yield. In Monod terms, the residual concentration of the limiting substrate at steady state determines the growth rate, while the yield coefficient *Y* (mass of cells produced per mass of substrate consumed) determines biomass accumulation. *Y* is substrate-specific (higher on glucose than on acetate or methane) and condition-dependent; it can decline under energy-limited growth because maintenance energy requirements consume an increasing fraction of substrate. [ESTABLISHED]

Multiple nutrient limitations produce characteristic stoichiometric constraints — Redfield-like C:N:P ratios in aquatic systems — and organisms may simultaneously be limited by several resources whose supply ratios are mismatched. Luxurious uptake and storage (e.g., polyhydroxyalkanoates, glycogen, polyphosphate) allow cells to bridge transient limitation but impose fitness costs. Secondary limitations arise sequentially: once the primary limiting nutrient is supplied, a different resource becomes rate-limiting, producing successive plateaus in growth curves. [ESTABLISHED]

## 10. Environmental Influences on Growth

### 10.1 Temperature

Temperature affects every enzyme-catalyzed reaction and membrane process. Bacteria are classified as psychrophiles (optimal ~15 °C), psychrotrophs (grow at refrigeration but optimally at ~30 °C), mesophiles (~37 °C), thermophiles (~50–80 °C), and hyperthermophiles (>80 °C, mostly archaea). Each group has temperature-adapted membrane lipid composition, protein stability, and chaperone systems. Q₁₀ values near 2 describe the approximate doubling of rate per 10 °C within the permissive range. [ESTABLISHED]

### 10.2 pH

Most bacteria grow optimally near neutral pH, but acidophiles (e.g., *Acidithiobacillus*, optimum pH 1–3), alkaliphiles (e.g., *Bacillus alcalophilus*, *Natronomonas*), and neutrophiles partition environments accordingly. pH affects membrane potential, protein charge, and the speciation of weak acids; many pathogens sense pH to regulate virulence (e.g., *Salmonella* acid-tolerance response, gastric acid survival). [ESTABLISHED]

### 10.3 Oxygen

Oxygen requirements define obligate aerobes, facultative anaerobes, microaerophiles, and obligate anaerobes. Oxygen influences growth through respiratory metabolism but is also toxic: reactive oxygen species damage DNA, proteins, and membranes. Aerobes induce superoxide dismutase, catalase, and peroxidases; anaerobes lack these defenses and are killed by oxygen exposure. Oxygen gradients in biofilms and host tissues create metabolic stratification central to infection and biogeochemistry. [ESTABLISHED]

### 10.4 Water Activity, Osmolarity, and Other Factors

Water activity (*a*w), the availability of water for biological reactions, limits growth below ~0.90 for most bacteria; halophiles, xerophiles, and osmotolerant organisms extend this range via compatible solutes (e.g., glycine betaine, ectoine, trehalose). Pressure (barophathy), radiation, desiccation, and redox potential impose additional constraints. Each factor interacts with others — high temperature exacerbates desiccation, low pH increases metal solubility — so growth response surfaces are multidimensional rather than one-dimensional. [ESTABLISHED]

### 10.5 Growth Physiology and Metabolic Modes

The same environmental factor can be exploited differently depending on metabolic mode. Aerobic heterotrophs oxidize organic carbon with oxygen as terminal electron acceptor; fermentative organisms generate ATP by substrate-level phosphorylation and secrete organic acids or alcohols, with growth yields far below respiratory values. Lithoautotrophs fix CO₂ using inorganic electron donors (H₂, H₂S, Fe²⁺, NH₄⁺, reduced sulfur species), powering global primary production in oceans and soils; phototrophs harvest light energy through bacteriochlorophyll or rhodopsin-based systems. Mixotrophs combine strategies. These metabolic modes determine not only growth rates but also the elemental fluxes — carbon fixation, nitrogen and sulfur cycling, iron oxidation — that bacteria mediate in every ecosystem. [ESTABLISHED]

### 10.6 Growth-Rate Variation Across Species and Conditions

Generation times span four orders of magnitude. Among the fastest are some marine copiotrophs and lab-adapted *E. coli* (20–30 minutes); many soil and sediment bacteria grow only over hours to days; *Mycobacterium tuberculosis* divides roughly once per day in culture and possibly slower in vivo; and obligate intracellular parasites such as *Chlamydia* and *Rickettsia* depend entirely on host metabolism for replication. Cultivation bias means our generation-time catalog is systematically skewed toward fast, copiotrophic organisms, and single-cell methods are beginning to reveal the true distribution of in situ growth rates, which in oligotrophic environments may be measured in divisions per year for some taxa. [ESTABLISHED]

## 11. Measuring Viable and Nonviable Cells

Distinguishing viable from dead or injured cells is a persistent methodological challenge. Colony-forming units (CFU) on solid medium are the classical viability measure but undercount viable-but-nonculturable (VBNC) cells, which retain metabolic activity and can sometimes be resuscitated; they also fail for unculturable organisms entirely. Total cell counts by microscopy (with stains such as acridine orange or SYTO dyes) count all cells regardless of viability. Flow cytometry combined with fluorescent viability stains (e.g., propidium iodide exclusion, esterase activity, membrane potential dyes) discriminates intact from compromised cells and can quantify heterogeneity at single-cell resolution. [ESTABLISHED]

Culture-independent molecular methods — qPCR of rRNA genes, metagenomics, and viability-PCR using propidium monoazide to exclude free DNA — increasingly complement plating. Discrepancies between CFU, total counts, and molecular abundances routinely exceed one to two orders of magnitude and must be interpreted carefully; a culture-negative result does not prove sterility. [ESTABLISHED]

## 12. Experimental Approaches to Measuring Growth

Growth can be quantified by a hierarchy of methods differing in what they actually measure. Direct cell counts by light or electron microscopy are absolute but laborious and cannot distinguish viable from dead cells without staining. Colony-forming units on solid medium are the standard viability assay and inherently select for cells capable of division under the chosen conditions, making them blind to VBNC cells and to organisms with complex growth requirements. Turbidimetry — optical density at 600 nm — is fast, non-destructive, and ideal for continuous monitoring, but the relationship between absorbance and cell number is nonlinear at high density and confounded by cell size, shape, pigmentation, and debris; a calibration curve against viable counts is required for each organism and medium. [ESTABLISHED]

Biomass can also be estimated by dry weight, ATP content, total protein, or carbon content; metabolic activity by oxygen uptake, CO₂ evolution, substrate consumption, or reduction of redox dyes such as tetrazolium salts (which, like CFU assays, report only metabolically competent cells). Flow cytometry enables single-cell resolution of size, granularity, membrane integrity, and nucleic-acid content at rates of thousands of cells per second, and modern sorters can physically separate subpopulations for downstream analysis. [ESTABLISHED]

Reporter-based methods — fluorescent proteins under growth-phase or stress-promoter control, lux bioluminescence — allow real-time monitoring of gene expression synchronized with population growth. In single-cell studies, microfluidic devices such as the "mother machine" trap a single cell and continuously remove its progeny, enabling lineage tracking across hundreds of generations and revealing age- and size-dependent division timing that population averages obscure. [ESTABLISHED]

## 13. Integrating Growth, Reproduction, and Population Behavior

Bacterial growth and reproduction cannot be separated from genetics, metabolism, and ecology. Growth-rate differences translate directly into fitness; mutations that accelerate division under one condition often carry trade-offs under another. The same regulatory circuits (RpoS, stringent response via ppGpp, CsrA/Rsm systems) couple nutrient sensing to cell-cycle progression, stress resistance, and virulence. Quantitative models linking single-cell cycle timing to population dynamics remain an active frontier, as do single-cell and microfluidic approaches that reveal heterogeneity hidden by population averages. [ESTABLISHED]

For clinical microbiology, growth parameters inform diagnostic culture times, antibiotic pharmacodynamics (bactericidal effects depend on growth phase), and the persistence of slow-growing or VBNC pathogens. For biotechnology, growth-phase control determines product yields of primary metabolites, enzymes, and recombinant proteins. For ecology, growth efficiencies and yield coefficients parameterize biogeochemical models of carbon and nutrient cycling. Companion chapters in this volume on bacterial genetics, physiology, and biofilms expand each of these connections.

## Summary of Key Points

- Bacteria reproduce predominantly by binary fission, orchestrated through overlapping B and C phases and executed by the FtsZ-dependent divisome.
- Batch cultures progress through lag, exponential, stationary, and death phases; each phase has distinct physiology and experimental implications.
- Generation time and the Monod parameters µmax and *K*s quantitatively describe growth and its dependence on limiting substrate.
- Chemostats sustain any sub-maximal growth rate at steady state; turbidostats hold density constant and select for maximal growth.
- Biofilm growth is a surface-associated developmental program with diffusion-limited physiology, elevated antibiotic tolerance, and enhanced gene transfer.
- Population dynamics — selection, persistence, quorum sensing, bet-hedging — determine the composition and fate of bacterial communities.
- Growth limitation by nutrients, temperature, pH, oxygen, water activity, and pressure defines the fundamental niche of every species.
- Viability is multidimensional; CFU, total counts, flow cytometry, and molecular methods measure different facets and frequently disagree.
