---
domain_id: MMC-09-049
title: Microbial Motility, Chemotaxis, and Cellular Signaling — Flagella, Gliding, Secretion, and Stress Responses
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p9-11
keywords: [motility, flagella, rotary motor, chemotaxis, MCP, CheY, gliding motility, twitching, swarming, secretion, type III secretion, quorum sensing, two-component system, stress response, stringent response, SOS response]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/09_MICROBIAL_CELL_BIOLOGY/CH049_MOTILITY_CHEMOTAXIS_AND_CELLULAR_SIGNALING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Microbial Motility, Chemotaxis, and Cellular Signaling — Flagella, Gliding, Secretion, and Stress Responses

## Abstract

Microbial motility and signaling are how cells sense, move through, and communicate within their environments. This chapter covers the molecular mechanisms of bacterial and archaeal motility (rotary flagellar motors, type IV pili, gliding motility), eukaryotic microbial motility (flagella, cilia, amoeboid movement), chemotaxis and sensory transduction (methyl-accepting chemotaxis proteins, two-component systems), intercellular communication (quorum sensing, diffusible signals), protein secretion systems (Sec, Tat, Type I–VIII), and the stress-response regulatory networks (stringent response, SOS response, heat shock, cold shock, oxidative stress) that allow microbes to survive and adapt. These systems are deeply connected: motility is guided by chemotaxis, which is regulated by two-component signaling, which responds to the same environmental cues that trigger stress responses and secretion. [ESTABLISHED]

## Keywords

Motility; flagellar motor; chemotaxis; MCP; CheY; gliding motility; twitching; swarming; type IV pili; secretion; type III secretion; Sec pathway; Tat pathway; quorum sensing; two-component system; stringent response; SOS response; stress response; signal transduction.

## 1. Introduction: Movement as Information Processing

Motility is not merely locomotion — it is a computational process: a cell must sense gradients, integrate signals, and modulate movement direction and speed to reach nutrients or escape toxins [ESTABLISHED]. Microbial motility spans a 10⁴-fold range of speeds: bacterial flagella rotate at ~100–300 Hz producing swimming speeds of ~20–60 µm/s; gliding bacteria move at ~1–10 µm/s; eukaryotic flagella beat at ~10–50 Hz; amoeboid movement is slower still but highly versatile [ESTABLISHED]. Motility is energetically expensive — flagellar rotation alone can consume 10–30% of cellular energy in swimming cells — so it is tightly regulated and often induced only when needed (e.g., chemotaxis toward nutrients, swarming on surfaces) [ESTABLISHED].

The evolutionary diversity of motility mechanisms is remarkable: bacteria use rotary flagella driven by proton or sodium motive force; archaea use a structurally distinct archaellum; bacteria and archaea use type IV pili for twitching and attachment; many bacteria glide on surfaces without flagella; eukaryotic microbes use actin-based pseudopods, microtubule-based flagella, and dynein-driven cilia — a case of convergent evolution solving the same problem with different molecular machinery [ESTABLISHED].

## 2. Bacterial Flagella and the Rotary Motor

The bacterial flagellum is a self-assembling nanomachine — one of the most complex structures a cell builds [ESTABLISHED]:

**Structure.** The flagellum consists of a basal body (motor rings embedded in the cell envelope), a hook (universal joint), and a filament (propeller). The filament is composed of flagellin subunits polymerized in a helical array; the hook is flexible; the basal body spans the membranes and contains the stator units (MotA/MotB) that generate torque [ESTABLISHED].

**Motor mechanism.** The flagellar motor is a **proton- or sodium-motive-force-driven rotary motor**: protons (or Na⁺ ions) flow through the MotA/MotB stator complexes, causing conformational changes that rotate the rotor (FliG) relative to the stator; the rotor is connected via the C-ring to the rod and filament [ESTABLISHED]. This is a biological version of an electric motor: the pmf provides the energy, the stator provides the torque, and the rotor converts it to rotation [ESTABLISHED]. Some motors rotate counterclockwise (CCW, smooth swimming), others clockwise (CW, tumble/reorientation); the switch is controlled by phosphorylated CheY binding to FliM/FliN in the C-ring [ESTABLISHED].

**Assembly.** Flagellar genes are organized in operons (flg, fli, flh) expressed in a strict temporal order; assembly proceeds inside-out — basal body first, then rod, hook, and finally filament — with the filament extending at its distal tip by adding flagellin subunits transported through the hollow core by the type III secretion system (the flagellum's own export apparatus) [ESTABLISHED].

**Regulation.** Flagellar expression is controlled by the master regulator FlhDC (a σ⁵⁴-dependent transcription factor) and the anti-σ factor FlgM; phase variation and environmental signals modulate flagellation — many bacteria downregulate flagella in biofilms or intracellular environments where motility is disadvantageous [ESTABLISHED].

## 3. Archaeal Motility: The Archaellum

Archaea possess a motility structure called the **archaellum**, which is structurally and evolutionarily distinct from bacterial flagella [ESTABLISHED]. The archaellum is assembled from archaellins (pili-like subunits) and is powered by a motor related to type IV pili rather than the bacterial flagellar motor; it rotates or undulates to propel the cell [ESTABLISHED]. Archaella are found in many motile archaea (e.g., *Halobacterium*, *Sulfolobus*) and are the archaeal equivalent of flagella — a case of convergent evolution [ESTABLISHED]. Some archaea also use type IV pili for attachment and twitching motility, and some gliding mechanisms are suspected but less well characterized [EMERGING].

## 4. Non-Flagellar Motility Mechanisms

Many bacteria and archaea move without flagella [ESTABLISHED]:

- **Gliding motility:** movement over surfaces without appendage rotation. Mechanisms include type IX secretion system–powered adhesion in cyanobacteria and Bacteroidota (type IX secretion secretes adhesins and moves the cell via focal adhesion complexes), actin-like cytoskeletal waves in *Myxococcus*, and slime extrusion in some Firmicutes [ESTABLISHED].
- **Twitching motility:** type IV pili extend, attach to surfaces, and retract, pulling the cell forward; powered by PilB (extension ATPase) and PilT (retraction ATPase); important in *Pseudomonas aeruginosa*, *Neisseria*, and myxobacteria [ESTABLISHED].
- **Swarming:** coordinated multicellular movement on surfaces, often involving flagella and surfactant production; *Proteus mirabilis* and *Bacillus subtilis* swarm on agar, forming concentric rings [ESTABLISHED].
- **Spreading via sliding:** some bacteria move by secreting surfactants or by growth itself pushing cells apart [ESTABLISHED].
- **Eukaryotic motility:** actin-based amoeboid movement (pseudopods), microtubule-based flagella (9+2 axoneme, dynein motors), cilia (short flagella for locomotion and feeding currents), and gliding (actin/myosin-based, as in apicomplexan zoites and diatoms) [ESTABLISHED].

## 5. Chemotaxis: Navigating Chemical Gradients

Chemotaxis is the directed movement of cells along chemical gradients — toward attractants (nutrients, oxygen) or away from repellents (toxins, protons) [ESTABLISHED]. It is a model of sensory transduction and is among the best-understood signaling systems in biology [ESTABLISHED].

**The machinery.** Motile bacteria sense chemicals through **methyl-accepting chemotaxis proteins (MCPs)** — transmembrane receptors with extracellular ligand-binding domains and intracellular signaling domains [ESTABLISHED]. MCPs cluster into large arrays at the cell poles (in *E. coli*, ~15–20 receptors and thousands of Che proteins form a lattice visible by cryo-EM) [ESTABLISHED]. Ligand binding changes MCP conformation, which modulates the activity of the associated histidine kinase **CheA** [ESTABLISHED].

**The signaling cascade.** CheA autophosphorylates and transfers phosphate to the response regulator **CheY**; phosphorylated CheY (CheY-P) binds the flagellar motor switch proteins (FliM/FliN) and biases rotation toward CW (tumble) [ESTABLISHED]. The system is adapted by **CheB** (a methylesterase that demethylates MCPs, resetting sensitivity) and **CheR** (a methyltransferase that methylates them) — a negative feedback loop that allows cells to detect changes in concentration rather than absolute levels [ESTABLISHED]. This is a **perfect adaptation** system: cells respond to the rate of change of ligand, not its concentration [ESTABLISHED].

**Behavioral output.** In a gradient, cells alternate smooth swimming (CCW, long runs) and tumbles (CW, random reorientation); when moving up a gradient, runs are lengthened because CheY-P is lower; when moving down, tumbles increase, randomizing direction until the cell finds the gradient again [ESTABLISHED]. This is a biased random walk — not directed navigation but statistical bias [ESTABLISHED]. Eukaryotic microbes use different mechanisms: *Dictyostelium* uses cAMP waves for aggregation; algae and protists use calcium and photoreceptor signaling for phototaxis; sperm-like gametes use chemotaxis toward egg-derived signals [ESTABLISHED].

## 6. Two-Component Signal Transduction

The **two-component system (TCS)** is the dominant bacterial signaling architecture: a membrane-bound **sensor histidine kinase (HK)** autophosphorylates on a conserved histidine upon stimulus detection, then transfers the phosphate to a cytoplasmic **response regulator (RR)** that typically binds DNA or affects protein activity [ESTABLISHED]. The chemotaxis CheA/CheY system is one example; others regulate osmolarity (EnvZ/OmpR controls porin expression), phosphate uptake (PhoR/PhoB), nitrogen regulation (NtrB/NtrC), and virulence (e.g., *Salmonella* PhoP/PhoQ, *Staphylococcus* WalKR) [ESTABLISHED].

TCSs are extraordinarily abundant: a typical bacterium has 20–200 HK-RR pairs covering most environmental stimuli; some have dozens of hybrid kinases with multiple input domains [ESTABLISHED]. They are major antibiotic targets in development (e.g., inhibitors of WalKR in *S. aureus*, PhoQ in Gram-negatives) [EMERGING]. Archaea use a related but distinct system based on serine/threonine kinases and response regulators [ESTABLISHED].

## 7. Intercellular Communication: Quorum Sensing and Beyond

Microbes communicate using diffusible chemical signals [ESTABLISHED]:

- **Acyl-homoserine lactones (AHLs):** produced by LuxI-type synthases in many Gram-negatives; bind LuxR-type receptors to regulate gene expression at high cell density; the archetypal *Vibrio fischeri* lux system controls bioluminescence [ESTABLISHED].
- **Autoinducing peptides (AIPs):** cyclic peptides in Gram-positives (*Staphylococcus aureus* agr system) that regulate virulence and biofilm formation [ESTABLISHED].
- **Autoinducer-2 (AI-2):** a furanosyl borate diester produced by LuxS in many bacteria; a proposed interspecies "universal" signal, though its role is debated [CONTESTED].
- **Diffusible signal factors (DSFs):** cis-2-unsaturated fatty acids in *Xanthomonas* and *Pseudomonas* regulating virulence and biofilm dispersal [ESTABLISHED].
- **Pheromones and mating signals:** yeast α-factor, bacterial competence peptides (ComX in *Bacillus*), and fungal mating pheromones coordinate conjugation and development [ESTABLISHED].

Quorum sensing coordinates population-level behaviors: bioluminescence, virulence factor production, biofilm maturation and dispersal, sporulation, and competence — behaviors that are only advantageous at high cell density [ESTABLISHED]. Quorum quenching (enzymatic or chemical degradation of signals) is an emerging therapeutic strategy to disrupt bacterial communication without killing cells, potentially reducing resistance selection [EMERGING]. Detailed treatment of microbial communication and interactions appears in division 28 [ESTABLISHED].

## 8. Protein Secretion Systems

Microbes secrete proteins across membranes using multiple conserved machineries [ESTABLISHED]:

- **Sec (secretion) pathway:** the general secretory system — SecYEG translocon in bacteria and Sec61 in eukaryotes — translocates unfolded proteins across or into membranes; requires signal peptides and the SecA ATPase or proton motive force; handles most secreted and membrane proteins [ESTABLISHED].
- **Tat (twin-arginine translocation) pathway:** transports fully folded proteins across membranes, powered by pmf; important for redox enzymes (e.g., hydrogenases, nitrate reductases) that must fold before export [ESTABLISHED].
- **Type I secretion:** ATP-binding cassette (ABC) transporters that secrete proteins directly across both membranes in one step (e.g., *E. coli* α-hemolysin) [ESTABLISHED].
- **Type II secretion:** Sec-dependent proteins that cross the inner membrane then traverse the outer membrane via a secretin channel (e.g., *Pseudomonas* exoenzymes, pectinases) [ESTABLISHED].
- **Type III secretion system (T3SS):** a needle-like injectisome that directly delivers effector proteins into host cells, bypassing the extracellular space; used by many Gram-negative pathogens (*Salmonella*, *Yersinia*, *Pseudomonas*) for invasion and immune modulation; structurally related to flagellar export [ESTABLISHED].
- **Type IV secretion:** conjugative pili for DNA transfer (bacterial conjugation) and effector injection by some pathogens (*Legionella*, *Bordetella*) [ESTABLISHED].
- **Type V secretion:** autotransporters and two-partner systems for outer-membrane protein secretion [ESTABLISHED].
- **Type VI secretion:** a contractile tail-like machine that injects effectors into adjacent cells — used by bacteria for interbacterial warfare and by some pathogens for host-cell modulation [ESTABLISHED].
- **Type VII (ESX) secretion:** found in mycobacteria and some Gram-positives; secretes effectors and mediates conjugation [ESTABLISHED].

Eukaryotic microbes use the ER–Golgi pathway (see CH047) plus specialized systems: the **apicoplast protein export** in apicomplexans, **glycosome import** in kinetoplastids, and fungal effector secretion via conventional and unconventional pathways [ESTABLISHED].

## 9. Stress Responses and Survival Strategies

Microbes encounter constant stress — starvation, temperature extremes, pH shifts, oxidative damage, osmotic shock, antibiotics, and immune attack — and have evolved dedicated regulatory systems [ESTABLISHED]:

- **Stringent response:** the global starvation alarm — uncharged tRNAs activate RelA, which synthesizes (p)ppGpp, a nucleotide alarmone that globally represses rRNA and activates amino-acid biosynthesis; also induces persistence and stress survival [ESTABLISHED].
- **SOS response:** DNA damage activates RecA, which promotes LexA autocleavage, derepressing ~40 repair genes including error-prone polymerases; induces mutagenesis and cell-cycle arrest [ESTABLISHED].
- **Heat shock response:** σ³² (RpoH) in bacteria induces chaperones (DnaK, GroEL) and proteases; eukaryotes use heat-shock factors (HSF) [ESTABLISHED].
- **Cold shock response:** Csp proteins maintain translation and RNA folding at low temperature [ESTABLISHED].
- **Oxidative stress:** SoxRS and OxyR regulons induce superoxide dismutase, catalase, and peroxiredoxins; iron-sulfur cluster repair [ESTABLISHED].
- **Osmotic stress:** EnvZ/OmpR and BetT/ProP systems regulate porins and osmolyte uptake (trehalose, glycine betaine, proline) [ESTABLISHED].
- **Acid stress:** glutamate decarboxylase ( GadA/B/C ) and arginine decarboxylase systems maintain cytoplasmic pH; important for gastric pathogens (*Helicobacter*) [ESTABLISHED].
- **Antibiotic stress:** specific responses include β-lactamase induction, efflux pump expression, and biofilm formation; general stress responses overlap with starvation [ESTABLISHED].

These systems are interconnected: the stringent response links nutrient status to growth; the SOS response links DNA damage to mutagenesis (and thus evolution); and stress responses often induce motility, secretion, or sporulation — coupling survival to population-level strategies [ESTABLISHED].

## 10. Transport Across Membranes

Nutrient uptake and waste export depend on transport systems that work against or with gradients [ESTABLISHED]:

- **ABC transporters:** ATP-binding cassette transporters use ATP hydrolysis to import nutrients (sugars, amino acids, metals, peptides) or export toxins; the most common bacterial uptake system [ESTABLISHED].
- **Symporters and antiporters:** secondary active transporters coupled to ion gradients — e.g., LacY (lactose/H⁺ symport), GlpT (glycerol-3-phosphate/Pi antiport) [ESTABLISHED].
- **Porins:** passive diffusion channels in the outer membrane of Gram-negatives for small hydrophilic molecules [ESTABLISHED].
- **TonB-dependent transporters:** outer-membrane receptors that bind siderophores and other ligands, energized by the inner-membrane TonB-ExbB-ExbD complex [ESTABLISHED].
- **Group translocation:** phosphotransferase system (PTS) imports and phosphorylates sugars in one step using phosphoenolpyruvate [ESTABLISHED].

Transport is energetically coupled to metabolism: the pmf and ATP drive uptake; the cost of transport is a major term in the energy budget of growth [ESTABLISHED].

## 11. Signal Integration and Crosstalk

Microbial signaling is not a collection of independent pathways but an integrated network [ESTABLISHED]. The chemotaxis system senses chemical gradients; two-component systems sense osmolarity, nutrients, and stress; quorum sensing senses cell density; and stress responses sense damage — all feeding into the same regulatory output (gene expression, motility, secretion) [ESTABLISHED]. Crosstalk between systems allows cells to prioritize responses: for example, starvation induces stringent response (ppGpp) which reduces growth and induces stress genes while simultaneously affecting chemotaxis receptor methylation [ESTABLISHED].

Signal integration occurs at multiple levels [ESTABLISHED]:

- **Receptor level:** MCPs can sense multiple ligands; two-component HKs can have multiple input domains [ESTABLISHED].
- **Transducer level:** response regulators can regulate multiple targets; σ factors compete for RNAP binding [ESTABLISHED].
- **Network level:** transcription factors form interconnected networks; sRNAs provide rapid post-transcriptional control [ESTABLISHED].
- **Metabolic level:** metabolite levels directly regulate enzymes and signaling (e.g., cAMP-CAP senses glucose via cAMP; ppGpp senses amino acids via tRNA charging) [ESTABLISHED].

This integration allows microbes to make context-dependent decisions — when to move, when to secrete, when to sporulate, when to fight — based on the simultaneous evaluation of multiple signals [ESTABLISHED]. The complexity of signal integration is a major challenge for systems biology modeling and a rich source of drug targets [ESTABLISHED].

## 12. Evolutionary and Comparative Perspectives

Motility and signaling mechanisms have evolved independently and convergently across domains [ESTABLISHED]. The bacterial flagellar motor is unique to bacteria (and distantly related to archaeal archaella); eukaryotic flagella are built on microtubules and dynein — completely different machinery [ESTABLISHED]. Chemotaxis signaling differs fundamentally: bacteria use two-component systems with histidine kinases; eukaryotes use GPCRs, calcium signaling, and cAMP pathways [ESTABLISHED]. Quorum sensing uses different molecules in different lineages (AHLs in Gram-negatives, peptides in Gram-positives, AI-2 as a proposed universal signal) [ESTABLISHED].

The evolutionary significance of motility is debated: motility is energetically expensive and may be lost in stable environments; it is regained when environments become heterogeneous [EMERGING]. The flagellum itself may have evolved from a secretion system (the type III secretion system is homologous to the flagellar export apparatus) — a striking example of evolutionary repurposing [EMERGING]. Understanding the evolutionary history of motility and signaling informs both basic biology and the development of anti-virulence strategies that target signaling rather than killing cells [EMERGING].

## 13. Applied and Clinical Implications

Motility and signaling are major targets for intervention [ESTABLISHED]:

- **Anti-virulence strategies:** rather than killing bacteria (which selects for resistance), anti-virulence drugs target motility, secretion, or quorum sensing to disable pathogenicity without killing — potentially reducing resistance selection [EMERGING].
- **Quorum quenching:** enzymatic or chemical degradation of autoinducers disrupts bacterial communication; explored as adjunct therapy for biofilm infections [EMERGING].
- **Motility inhibition:** flagellar inhibitors (e.g., compounds blocking the stator or switch) could prevent colonization and invasion by pathogens like *Pseudomonas*, *Helicobacter*, and *Vibrio* [EMERGING].
- **Secretion system inhibitors:** T3SS inhibitors block effector delivery by Gram-negative pathogens; explored as anti-infectives [EMERGING].
- **Biofilm disruption:** targeting twitching motility, swarming, or biofilm matrix could prevent or disperse biofilms [EMERGING].

These strategies are attractive because they target non-essential functions — resistance may be slower to evolve — but clinical translation remains challenging [EMERGING].

## 14. Conclusion and Synthesis

Microbial motility, signaling, secretion, and stress responses form an integrated system for interacting with the environment. The rotary flagellar motor converts pmf to motion; chemotaxis converts chemical gradients to directed movement via perfect-adaptation signaling; two-component systems transduce diverse stimuli into gene regulation; quorum sensing coordinates population-level behavior; secretion systems deliver proteins to hosts, surfaces, and competitors; and stress responses ensure survival under adverse conditions [ESTABLISHED]. These mechanisms are deeply conserved and deeply diverse — bacterial, archaeal, and eukaryotic microbes use homologous and analogous systems — and they are major targets for antibiotics, vaccines, and industrial strain engineering [ESTABLISHED].

## Cross-References

- Chapter 46 (Comparative Cell Architecture; MMC-09-046) — membranes, pmf, cytoskeletons
- Chapter 48 (Growth and Division; MMC-09-048) — cell cycle and differentiation
- Division 28 (Interactions) — quorum sensing, cooperation, competition
- Division 29 (Biofilms) — surface motility and community development
- Division 33 (Medical Bacteriology) — secretion systems and virulence
- Division 42 (Plant Pathology) — pathogen secretion and effector biology

## References / Further Reading

- Berg HC. (2004) *E. coli in Motion* — classic text on bacterial motility and chemotaxis
- Sourjik V, Wingreen NS. (2012) *Curr Opin Microbiol* 15:95 — chemotaxis signaling
- Greenfield D, et al. (2017) *Science* 350:aaa9837 — cryo-EM of chemoreceptor arrays
- Manson MD. (2013) *Annu Rev Microbiol* 67:559 — bacterial motility review
- Purcell EB, Beatty JT. (2021) *Nat Rev Microbiol* 19:571 — archaeal motility
- Cascales E, Typas A. (2015) *Nat Rev Microbiol* 13:689 — bacterial secretion systems
- Waters CM, Bassler BL. (2005) *Annu Rev Cell Dev Biol* 21:319 — quorum sensing
- Hengge R, et al. (2013) *Nat Rev Microbiol* 11:265 — bacterial biofilms and swarming
- Nystrom T. (2004) *Annu Rev Microbiol* 58:501 — bacterial stringent response
- Friedberg EC, et al. (2006) *DNA Repair and Mutagenesis*, ASM Press — SOS response
