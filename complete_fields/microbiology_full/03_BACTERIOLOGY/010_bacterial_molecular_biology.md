---
domain_id: MB-II-010
title: Bacterial Molecular Biology
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-10
keywords: [gene expression, operons, sigma factors, two-component systems, quorum sensing, small RNAs, riboswitches, transcription, translation, secretion systems, cell division, chromosome organization, stress response, protein folding]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/03_BACTERIOLOGY/010_bacterial_molecular_biology.md
document_type: document
last_reviewed: 2026-11-25
---

# Bacterial Molecular Biology

## Abstract

Bacterial molecular biology describes the molecular machinery that enables a single-celled organism to propagate genetic information, regulate gene expression in response to environment, synthesize macromolecules, coordinate cellular behavior, and execute complex developmental programs. Building on the operon paradigm established by Jacob and Monod in 1961, the field encompasses transcription and translation, regulatory RNAs, signal transduction networks, protein secretion, chromosome architecture, and the differentiation pathways that produce specialized cell types such as endospores, fruiting bodies, and persister cells. Modern work — from single-cell imaging of the divisome to high-resolution structures of RNA polymerase and the ribosome — has transformed these mechanisms from abstractions into atomically resolved processes. This chapter reviews the molecular foundations of bacterial life across the domains of gene expression, regulation, RNA biology, protein synthesis and transport, signaling, stress adaptation, cell division, chromosome organization, and differentiation.

## Keywords

operon, sigma factor, two-component system, small regulatory RNA, riboswitch, type II secretion, divisome, supercoiling, endospore, persistence

## 1. Gene Expression Systems and the Operon Paradigm

Bacteria package transcription and translation into tightly coupled systems optimized for speed and economy. Because they lack a nuclear membrane, ribosomes begin translating mRNAs while they are still being transcribed, a phenomenon termed translational coupling that links gene expression directly to mRNA synthesis. The archetypal regulatory unit is the operon, first elucidated in *Escherichia coli* by Jacques Monod, François Jacob, and André Lwoff, whose 1961 genetic dissection of the *lac* and *ara* systems earned a Nobel Prize [HISTORICAL].

In the lac operon, the *lacI* repressor binds the operator to block RNA polymerase; when lactose enters the cell, its isomer allolactose binds the repressor and inactivates it. The *ara* operon exemplifies positive control: AraC protein activates transcription only when bound to arabinose, functioning as a dual regulator whose conformation depends on ligand. Operons are often polycistronic — a single mRNA encodes several polypeptides — a common arrangement in biosynthetic pathways where a pathway requires a coordinated stoichiometry of enzymes.

Global regulation adds a second layer. The *E. coli* nucleoid is partitioned into macrodomains, and nucleoid-associated proteins (NAPs) such as H-NS, Fis, and IHF bend, bridge, or occlude DNA to influence promoter accessibility. H-NS in particular silences horizontally acquired, AT-rich sequences, acting as a gatekeeper of xenogeneic DNA and shaping operon architecture.

## 2. RNA Polymerase, Sigma Factors, and the Architecture of Transcription

Bacterial transcription is carried out by a multisubunit RNA polymerase (RNAP) composed of core α₂ββ′ω and a dissociable sigma (σ) factor that confers promoter specificity. σ⁷⁰ (RpoD) in *E. coli* recognizes −35 and −10 consensus elements; alternative sigma factors redirect RNAP to specialized promoters under stress. σ³² (RpoH) drives the heat-shock response; σᴱ (σ²⁴) governs extracytoplasmic stress in the σᴱ–anti-σᴱ protease (RseA–RseP) circuit; σ⁵⁴ (RpoN) enables nitrogen assimilation via enhancer-binding proteins; and sporulation sigma factors σᴮ through σᴷ (or σᴳ, σᴷ in *Bacillus subtilis* numbering) implement sequential developmental gene expression. This temporal hierarchy of sigma-factor activation is a defining feature of bacterial differentiation (Section 13).

Regulation occurs at every stage: promoter recognition, open-complex formation, promoter escape, elongation, termination, and antitermination. Termination uses two mechanisms — intrinsic hairpin-plus-U-rich tract and factor-dependent ρ termination. Regulatory RNAs and proteins act as activators or repressors by modulating these steps, enabling rapid, ligand-responsive control.

A complementary control layer operates at the level of RNAP recruitment and isomerization. Transcription activators such as CAP–cAMP (cAMP receptor protein) bind upstream DNA and recruit RNAP, converting low-affinity promoters into highly expressed ones when glucose is scarce. Repressors that bind operator sites overlapping promoters exclude polymerase through steric and allosteric mechanisms. Enhancer-like elements and DNA looping, mediated by proteins such as Lrp and IHF, bring distant regulatory sites into contact with promoters, allowing single proteins to integrate multiple inputs. The energetic cost of transcription explains why bacteria tightly couple expression to need: ribosomal RNA transcription alone can account for over half of cellular RNAP flux during rapid growth, a budget that shifts dramatically upon entry into stationary phase.

## 3. Translation and the Ribosome

Translation uses 70S ribosomes (30S + 50S subunits) in bacteria. The mRNA is decoded by tRNA anticodons at the A, P, and E sites; initiation requires initiation factor IF3 (fidelity), IF2 (fMet-tRNA delivery), and IF1. Initiation can be Shine–Dalgarno-dependent (base-pairing between mRNA and 16S rRNA) or leaderless (direct ribosome binding to 5′ triphosphate ends, prevalent in stress conditions). Elongation factors EF-Tu and EF-G catalyze codon-dependent tRNA delivery and translocation; RF1/RF2/RF3 mediate release. Genome-scale analyses reveal codon usage biases that optimize translation for highly expressed genes and coordinate expression across operons [ESTABLISHED].

Ribosome heterogeneity — post-translational modifications of rRNA and ribosomal proteins, plus specialized ribosomes — adds regulatory nuance [EMERGING]. Regulatory pauses, including those induced by SecM during secretion (Section 9), exploit elongation kinetics as a control element.

Translation fidelity and speed are tuned by tRNA gene copy number, codon bias, and the concentration of charged tRNAs. High-expression genes are enriched for codons read by abundant tRNA isoacceptors, minimizing ribosome waiting. Ribosome profiling (Ribo-seq) has mapped these pause sites genome-wide and revealed that translation elongation rates encode information: slowly translated segments can affect folding, membrane insertion, and protein targeting. During amino-acid starvation, uncharged tRNAs trigger RelA-dependent (p)ppGpp synthesis, while GTP-dependent regulation of EF-Tu and IF2 further modulates translation initiation and elongation, integrating protein synthesis directly into the stringent response.

## 4. Regulatory RNAs, Small RNAs, and Riboswitches

Bacteria deploy a diverse RNA-based regulatory arsenal. Small regulatory RNAs (sRNAs) typically act post-transcriptionally by base-pairing with target mRNAs, often with the chaperone Hfq, to block translation or expose RNase E cleavage sites. *E. coli* sRNAs such as OxyS, MicA, and RyhB coordinate stress responses and iron homeostasis; genome-scale screens have catalogued hundreds of sRNAs across species [ESTABLISHED]. CRISPR-derived crRNAs and type III small RNAs extend RNA regulation into adaptive immunity.

Riboswitches are cis-acting structural elements in the 5′ untranslated region that fold into ligand-specific aptamers controlling downstream expression, typically via transcriptional attenuation or translation inhibition. Thiamine pyrophosphate (TPP), S-adenosylmethionine (SAM), and flavin mononucleotide (FMN) riboswitches are among the best characterized [ESTABLISHED]; the discovery of this class by Ronald Breaker and colleagues in the 2000s redefined gene regulation. Natural antisense RNAs and RNA thermometers (e.g., the fourU thermometer governing *Salmonella* virulence genes) provide additional layers of control.

RNA surveillance pathways complete the picture. RNase E, RNase III, and PNPase degrade and process transcripts; RNase J1/J2 handle 5′-to-3′ decay in many Gram-positive bacteria. Small RNAs are frequently co-regulated with their targets — transcription factor pairs such as OxyR–OxyS and Fur–RyhB allow a single signal to induce a repressor and its antagonistic sRNA simultaneously, producing feed-forward loops that sharpen or buffer responses. Genome-wide studies using CLIP-seq and compensatory-mutation screens continue to map the sRNA–mRNA interactome, revealing that many sRNAs have pleiotropic targets and that their pairing specificity is governed by seed regions of limited complementarity.

## 5. Two-Component Signal Transduction

Bacteria sense and respond to environmental stimuli primarily through two-component systems (TCSs): a membrane-embedded histidine kinase autophosphorylates upon ligand or physical cue, then transfers the phosphate group to a cognate response regulator that alters gene expression, often as a transcription factor. Each TCS is typically a sensor–response regulator pair, and genomes encode dozens to hundreds, reflecting niche adaptation. *E. coli* EnvZ–OmpR regulates porin expression in response to osmolarity; PhoR–PhoB governs phosphate starvation; CpxAR senses envelope stress.

Crosstalk between TCSs and with other phosphorelays (e.g., the sporulation phosphorelay involving KinA–KinB–Spo0F–Spo0A–Spo0B in *B. subtilis*) creates network-level information processing. Hybrid kinases and multi-step phosphorelays add further complexity [ESTABLISHED]. Single-cell studies show that TCS activation generates heterogeneous, sometimes bimodal, population responses.

The sensor domains of histidine kinases define the input repertoire: periplasmic loops bind ligands (e.g., EnvZ sensing osmolarity indirectly through porins), transmembrane segments detect mechanical forces (e.g., MscL-type mechanosensitive channels feeding into TCSs), and cytoplasmic PAS domains monitor redox or light. Response regulators span diverse output domains — DNA-binding helix–turn–helix domains, enzymatic domains (e.g., GGDEF diguanylate cyclases), and protein-protein interaction modules — so a single TCS can couple sensing directly to second-messenger production rather than transcription. Phosphatase activity of the kinase itself (for sensor kinases like EnvZ) sets a basal dephosphorylation rate that sharpens the response threshold, a feature captured quantitatively in models of TCS ultrasensitivity.

## 6. Quorum Sensing and Intercellular Signaling

Quorum sensing (QS) coordinates gene expression with population density via diffusible autoinducers. In Gram-negative bacteria, LuxI-type synthases produce acyl-homoserine lactones (AHLs) detected by LuxR-type receptors; *Vibrio fischeri* provided the founding system (Nealson and Hastings, 1970). Gram-positive bacteria use oligopeptide signals (e.g., competence-stimulating peptide CSP in *Bacillus subtilis*; SarA/SarB systems in *Staphylococcus aureus*) sensed by membrane histidine kinases. A third class uses the interspecies signal AI-2 synthesized by LuxS.

QS controls bioluminescence, biofilm formation, virulence, and competence. *Pseudomonas aeruginosa* integrates multiple AHL circuits (LasI/R, RhlI/R, PQS) into a hierarchical QS network, and QS inhibition is pursued as an anti-virulence strategy [ESTABLISHED]. More recent work frames QS within a broader "bacterial communication" field including electrochemical signaling via potassium channels, metabolic cross-feeding, and contact-dependent inhibition (Cdi systems).

QS circuits share a common motif: autoinducer synthase and receptor are often transcriptionally co-regulated, generating positive feedback that produces an ultrasensitive switch at a threshold cell density. LuxR-type receptors are ligand-dependent transcription factors that bind lux-box operators; Gram-positive two-component QS systems instead relay peptide signals through histidine kinases to response regulators (e.g., AgrC–AgrA in *S. aureus*), coupling density sensing to protease secretion and virulence factor expression. Interspecies signaling complicates this picture: AI-2 allows cross-species communication, while species-specific "private" signals and eavesdropping on competitors' signals create complex social dynamics. Quorum quenching enzymes (AHL lactonases, acylases) produced by other microbes or the host degrade signals and shape microbial community structure [ESTABLISHED].

## 7. Stress Response Pathways

Bacteria survive hostile conditions through layered stress responses. The heat-shock response (σ³²/RpoH regulon, DnaK/DnaJ/GrpE chaperones, GroEL/GroES) refolds denatured proteins. The stringent response — triggered by uncharged tRNAs binding ribosomal A sites — elevates (p)ppGpp via RelA/SpoT, globally repressing growth and inducing amino-acid biosynthesis. The SOS response (RecA coprotease activating LexA-regulated genes) orchestrates DNA repair and mutagenesis; in *B. subtilis* and related genera, prophage induction connects SOS to population-level death.

Oxidative stress responses involve OxyR and SoxRS regulons; envelope stress engages σᴱ, BaeRS, and CpxAR. General stress sigma factor σᴮ governs a large stationary-phase regulon. Nutrient limitation invokes catabolite repression (CRP–cAMP), iron limitation invokes Fur, and antibiotic exposure can induce persister formation — a dormancy program distinct from resistance that survives bactericidal drugs [ESTABLISHED]. Stress responses are coordinated by proteolytic switches (e.g., RseP cleavage of RseA, Lon protease) that convert continuous stress signals into discrete regulatory decisions.

DNA-damage-specific responses illustrate the logic of graded commitment. The SOS response activates RecA-mediated cleavage of LexA, derepressing ~40 repair genes including error-prone polymerases (UmuC/DinB) that introduce mutations — an evolutionary trade-off between survival and fidelity. Prophage induction under SOS can cause population-level altruistic death, releasing phage to lyse stressed cells and free resources for survivors. Cold shock and osmotic shock have dedicated regulons (CspA/CspB chaperones; OmpR/EnvZ porin regulation), and starvation triggers the stringent response plus entry into stationary phase, where (p)ppGpp and RpoS collaborate to reprogram metabolism toward maintenance rather than growth.

## 8. Protein Synthesis and Protein Folding

Protein synthesis in bacteria occurs at 70S ribosomes; membrane proteins are targeted co-translationally to the Sec translocon via the signal recognition particle (SRP). Folding is managed by molecular chaperones — DnaK (Hsp70), GroEL/GroES (Hsp60/Hsp10), and trigger factor — that bind hydrophobic regions, prevent aggregation, and provide iterative opportunities for native folding. Many proteins require disulfide bond formation (DsbA/DsbB/DsbC in the periplasm) or proline isomerization (Trigger Factor, PPIases).

Quality control is enforced by proteases: Lon, ClpXP, and ClpAP degrade misfolded or unneeded proteins, and proteolysis itself is regulatory — degradation of RpoS (general stress sigma), σᴮ anti-sigma (RsbW/RsbV partner switching), and quorum-sensing regulators couples protein turnover to information flow [ESTABLISHED]. Autotransporters and Omp85/ BAM complexes mediate outer-membrane protein folding in Gram-negative bacteria.

Folding pathways are compartmentalized. Cytosolic proteins fold with the help of trigger factor (a ribosome-associated chaperone), DnaK/DnaJ/GrpE, and the GroEL/GroES chaperonin, which encapsulates proteins in a central cavity for iterative folding attempts; the GroEL allosteric cycle — open, folding-active, and closed states — has been dissected structurally and mechanistically. Periplasmic and outer-membrane proteins of Gram-negative bacteria fold in the periplasm or at the membrane surface under oxidative conditions, using DsbA to form disulfide bonds and the β-barrel assembly machinery (BAM complex: BamA, BamB–E) for outer-membrane proteins. Misfolded periplasmic proteins are degraded by DegP/HtrA proteases or retrotranslocated to the cytoplasm via the Deg pathway for cytoplasmic degradation, linking envelope proteostasis to the σᴱ stress response.

## 9. Protein Secretion Systems

Bacteria export proteins through six conserved secretion systems (Sec, Tat, T1SS–T6SS). The Sec pathway (SecYEG translocon) translocates unfolded proteins across or into the inner membrane, with SecA driving ATP-dependent translocation in Gram-positive and SecB-mediated post-translational targeting in Gram-negative bacteria. The Tat system transports fully folded proteins, including cofactor-containing enzymes, using the proton motive force.

Type I secretion (T1SS) uses an ATP-binding cassette (ABC) transporter plus outer-membrane channel; Type II secretion (T2SS) is a pseudopilus-dependent "secretion machine" best studied in *Klebsiella* and *Pseudomonas*; Type III (T3SS) injects effector proteins directly into host cells via a needle complex (e.g., *Yersinia* Ysc system); Type IV (T4SS) transfers DNA or proteins (conjugation, *Agrobacterium* T-DNA); Type V uses autotransporter beta-barrels; and Type VI secretion (T6SS) acts as a contractile "molecular spear" for interbacterial competition and host interactions. The SecM regulatory peptide provides a canonical example of translation-coupled secretion control: ribosome stalling maintains a hairpin that inhibits downstream gene expression until the nascent SecA domain exits through the translocon [ESTABLISHED].

Each secretion system solves a distinct logistics problem. T3SS needle complexes assemble a channel spanning both bacterial membranes and inject effectors across host membranes in a single contact-dependent step; the Ysc, Mxi, and Spi systems of *Yersinia*, *Shigella*, and *Salmonella* share a conserved core despite divergent effectors. T4SS machines are evolutionarily related to conjugative plasmid transfer systems and can deliver DNA (as in *Agrobacterium* crown gall or bacterial conjugation) or protein effectors (as in *Legionella* Dot/Icm). T6SS assembles a contractile sheath-tube complex homologous to bacteriophage tails, firing effectors into neighboring cells; its regulation is tied to QS and stress, and it functions in bacterial warfare, anti-phage defense, and host colonization. Type V secretion (autotransporters and two-partner systems) requires no dedicated apparatus beyond the Sec translocon and an outer-membrane channel, while T2SS pseudopilus machinery spans the periplasm to push folded effectors across the outer membrane.

## 10. Signal Transduction and Cross-Talk

Bacterial signaling extends beyond TCSs to include small-molecule second messengers — cyclic-di-GMP (c-di-GMP) for biofilm/motility switching via diguanylate cyclases and phosphodiesterases; (p)ppGpp for stringent response; c-di-AMP and cGMP variants in Gram-positive bacteria; and cAMP for catabolite repression. Serine/threonine and tyrosine kinases, PP2C phosphatases, and two-component hybrid sensors broaden the phosphotransfer repertoire. Phosphorelays such as the sporulation cascade demonstrate multi-step signal integration.

Genome-scale studies reveal dense cross-talk: regulators respond to multiple stimuli, and network motifs (feed-forward loops, incoherent loops) generate pulse dynamics and noise filtering. Systems-biology models of the *B. subtilis* sporulation phosphorelay predict decision thresholds that match experimental bistability [ESTABLISHED/EMERGING].

## 11. Molecular Mechanisms of Cell Division

Division in rod-shaped bacteria is driven by the divisome — a protein complex centered on FtsZ, a tubulin homolog that polymerizes into a ring (Z-ring) at midcell. FtsZ is tethered to the membrane by FtsA and ZipA; upon GTP hydrolysis the Z-ring constricts, recruiting downstream proteins (FtsI/PBP3, FtsW, FtsQ, FtsB, FtsL, FtsN) that synthesize the septal peptidoglycan. MinC/MinD oscillate pole-to-pole to prevent polar division, and nucleoid occlusion via SlmA (or Noc) blocks Z-ring assembly over the chromosome.

Peptidoglycan remodeling enzymes (PBPs, amidases, lytic transglycosylases) drive septum formation and cell separation. The position of the Z-ring is also influenced by the Rod complex, which directs elongation peptidoglycan synthesis at the sidewall. Recent cryo-EM work on FtsZ and divisome reconstitutions has begun resolving the molecular mechanics of constriction [EMERGING].

The Z-ring is a dynamic treadmilling structure: FtsZ subunits polymerize and depolymerize in a GTP-dependent cycle that generates constrictive force. Early models proposed treadmilling-driven contraction; more recent work suggests that Z-ring constriction is coupled to septal peptidoglycan synthesis by the downstream divisome proteins, with FtsN acting as a checkpoint linking constriction rate to septum completion. FtsA and ZipA tether the ring to the membrane; in many bacteria ZipA is replaced or supplemented by other membrane anchors (e.g., FtsN's SPOR domain recognizing septal peptidoglycan). Divisome assembly follows a temporally ordered recruitment hierarchy — early proteins (FtsZ, FtsA, ZipA) localize the ring, then late proteins arrive as constriction proceeds — and mislocalization is suppressed by nucleoid occlusion and Min oscillations, which together ensure that division occurs only in DNA-free, midcell space.

## 12. DNA Topology, Supercoiling, and Nucleoid Organization

Bacterial chromosomes are circular (typically one to several megabases) and are maintained in a negatively supercoiled state by DNA gyrase (a type II topoisomerase introducing negative supercoils) and relaxed by topoisomerase I and IV. Supercoiling density is responsive to temperature, osmolarity, and growth phase; NAPs constrain supercoils into topologically associating domains observable by Hi-C [ESTABLISHED].

Origin-independent replication initiation in fast-growing cells produces multiforked chromosomes, and the replisome (DnaB helicase, DnaG primase, DnaC loader, Pol III holoenzyme) coordinates leading- and lagging-strand synthesis. DNA repair pathways — base excision, nucleotide excision, mismatch repair, homologous recombination (RecBCD, RecA/RadA/RuvABC) — maintain genomic integrity and feed into the SOS response. Plasmids and integrative elements exploit the same topology machinery for horizontal gene transfer.

Chromosome organization is hierarchical. Supercoiling organizes DNA into looped domains anchored at NAP-bound sites; nucleoids isolated from cells show a compaction of ~1000-fold relative to naked DNA, achieved without histones. NAPs differ in binding preference: Fis favors AT-rich bent DNA, IHF recognizes specific sequences and wraps DNA sharply, H-NS bridges AT-rich tracts to form extended filaments that silence genes, and HU is a general compaction factor abundant in stationary phase. MatP and Smc/ScpAB partition chromosome arms and organize the origin region during replication and segregation. ParA/ParB systems actively segregate plasmids and chromosomes by ATP-driven treadmilling, and the SMC complex (Smc/ScpA/ScpB) organizes sister chromatids post-replication. In slow-growing bacteria the chromosome occupies defined subcellular territories; in fast growers the boundaries blur but replication-transcription spatial coupling persists.

## 13. Molecular Mechanisms of Bacterial Differentiation

Bacteria execute developmentally regulated differentiation despite lacking a nucleus. *Bacillus subtilis* sporulation is the canonical program: nutrient limitation and DNA damage trigger the KinA–Spo0F–Spo0A phosphorelay; Spo0A~P activates σᴮ and downstream sigma factors (σᴱ, σᴷ, σᴳ, σᴷ) in mother and forespore compartments, driving asymmetric septation, engulfment, cortex and coat synthesis, and germination competence. The forespore-specific sigma cascade generates two distinct transcriptomes from one chromosome.

Other examples include *Caulobacter crescentus* asymmetric cell division producing stalked and swarmer cells; *Myxococcus xanthus* fruiting body formation under starvation, involving C-signal exchange and hundreds of developmentally regulated genes; and the formation of persister cells and viable-but-nonculturable states. Stationary-phase σᴮ regulons and toxin–antitoxin modules (e.g., MazEF, RelBE) mediate population-level heterogeneity. The molecular logic — sequential sigma-factor activation, compartmentalization, and proteolytic checkpoints — parallels eukaryotic differentiation while remaining fundamentally prokaryotic [ESTABLISHED].

Cell fate decisions are often stochastic rather than deterministic. Single-cell measurements of *B. subtilis* sporulation show that Spo0A phosphorylation levels distribute across a population, and only cells crossing a threshold commit — a bet-hedging strategy that preserves population fitness under uncertainty. Persistence follows similar logic: toxin–antitoxin modules and stochastic expression of stress genes generate a small fraction of dormant cells that survive antibiotics. These phenomena illustrate that bacterial differentiation operates at two scales — within-cell developmental programs (spore formation, asymmetric division) and population-level heterogeneity (persisters, competence) — unified by the same molecular toolkit of sigma factors, phosphorelays, and proteolytic switches.

## 14. Integrative Perspective

Bacterial molecular biology is unified by a small set of recurring motifs: ligand-gated conformational switches (repressors, riboswitches), two-component phosphorelays, proteolytic checkpoints, and sigma-factor hierarchies. The coupling of transcription, translation, and secretion into single machines allows bacteria to respond to environmental change within seconds. Future work continues to refine the quantitative maps of regulons, the structural basis of secretion and division machines, and the population-level consequences of cellular heterogeneity.

## Cross-References

- Bacterial Genetics and Genome Dynamics: `02_BACTERIAL_GENETICS/*.md` (see corpus index)
- Bacterial Cell Envelope and Peptidoglycan: see `03_BACTERIOLOGY` sibling chapters
- Prokaryotic Regulation and Two-Component Systems: `03_BACTERIOLOGY` sibling chapters
- Microbial Signaling and Quorum Sensing: `03_BACTERIOLOGY` sibling chapters
- Bacterial Sporulation and Development: `03_BACTERIOLOGY` sibling chapters

*Edition 1, version 0.1 — DRAFT. Evidence labels: [ESTABLISHED] well-supported consensus; [EMERGING] active investigation; [HYPOTHESIS] proposed but unverified; [CONTESTED] debated; [HISTORICAL] foundational but superseded frameworks.*
