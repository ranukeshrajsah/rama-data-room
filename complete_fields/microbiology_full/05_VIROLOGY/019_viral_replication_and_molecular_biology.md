---
domain_id: "MB-IV-019"
title: "Viral Replication and Molecular Biology"
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-19
keywords: [viral attachment, receptor recognition, penetration, uncoating, genome replication, viral transcription, translation, protein processing, virion assembly, budding, cell lysis, viral release, RNA-dependent RNA polymerase, reverse transcription, integrase, viral protease, replication complex, host-cell manipulation, viral gene regulation]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/05_VIROLOGY/019_viral_replication_and_molecular_biology.md
document_type: document
last_reviewed: 2026-11-25
---

# Viral Replication and Molecular Biology





## Abstract

Viruses are obligate intracellular parasites whose entire existence is governed by a tightly choreographed replication cycle that hijacks host-cell machinery while evading host defenses. This chapter treats that cycle in unified form: attachment and receptor recognition, penetration, uncoating, genome replication, transcription and translation, proteolytic processing, virion assembly, and release by budding, exocytosis, or lysis — with emphasis on the viral enzymes (RNA-dependent RNA polymerases, reverse transcriptases, integrases, proteases), membrane-bound replication complexes, and host-cell manipulation strategies that determine tropism, latency, persistence, pathogenesis, and the targets of antiviral therapeutics.

## Keywords

viral replication cycle; receptor binding; RNA-dependent RNA polymerase; reverse transcription; integration; viral protease; replication complex; host-cell takeover; virion morphogenesis; viral release

## 1. Overview of the Viral Replication Cycle

A productive viral infection proceeds through a canonical sequence — attachment, penetration, uncoating, genome replication, gene expression, assembly, maturation, and release — first comprehensively mapped by the one-step growth experiment of Ellis and Delbrück (1939, bacteriophage) and Emori and Fenner (animal viruses). [HISTORICAL] That experiment divides replication into eclipse (no infectious particles recoverable), latent period, and rise period, phases corresponding directly to the biochemical stages below. Not all viruses follow the same order — some replicate genome and express genes simultaneously, some lack a DNA stage, and many integrate or form persistent infections — but the framework remains the reference map for every virus family. [ESTABLISHED]

Replication strategy is determined by genome type. The Baltimore classification (1971, modified by Koonin) divides viruses into seven classes by how messenger RNA is produced from the genomic nucleic acid. Class I (dsDNA) viruses — herpesviruses, adenoviruses, polyomaviruses, poxviruses — generally transcribe mRNA directly in the nucleus or, for poxviruses, in cytoplasmic factories. Class II (ssDNA) viruses must convert ssDNA to dsDNA first. Class III (dsRNA, e.g., rotavirus) transcribes from a negative strand packaged with a polymerase. Class IV (+ssRNA) genomes can serve directly as mRNA. Class V (−ssRNA) genomes must be copied into +mRNA by a virion-associated polymerase. Class VI (retroviruses) reverse-transcribe RNA to DNA, integrate it, and transcribe it. Class VII (dsDNA reverse-transcribing viruses such as hepadnaviruses) produce mRNA from an RNA intermediate. [ESTABLISHED]

Throughout the cycle, viruses distort host-cell biology. Host-cell manipulation — the reprogramming of transcription, translation, metabolism, membrane trafficking, and immune signaling — is integral to viral fitness, and viral gene regulation is equally tailored, with compact or polycistronic genomes requiring temporal expression programs (immediate-early, early, late) coordinated by promoter architecture, RNA processing, and proteolysis. [ESTABLISHED]

## 2. Attachment and Receptor Recognition

Attachment is the first specific molecular contact between virus and cell, and it largely determines tropism — which cells a virus can infect. Viral attachment proteins, concentrated on the capsid surface or embedded in the envelope, bind host-cell surface molecules. For many viruses the receptor is a protein or carbohydrate on virtually every cell of a tissue: CD4 plus chemokine coreceptors (CCR5 or CXCR4) for HIV-1, CD155 for poliovirus, sialic acid for influenza A, DAF/CD55 plus additional receptors for enteroviruses, integrin αvβ3 for many flaviviruses, TIM-1 for Ebola virus, and ACE2 for SARS-CoV-2. [ESTABLISHED]

Recognition is multivalent and cooperative: a virion presents many attachment proteins while a cell exposes thousands of receptors, so avidity makes attachment robust even when individual affinities are modest. In influenza, hemagglutinin binds sialic acid, and linkage specificity (α-2,3 vs α-2,6 galactose) shapes host range — the classic avian-to-human barrier. Attachment often precedes a fusion-triggering second interaction: HIV's gp120 first binds CD4, then undergoes conformational changes exposing the V3 loop that engage coreceptors and trigger gp41 fusion — a two-step mechanism that makes HIV entry hard to block. [ESTABLISHED]

For many animal viruses the specific receptor is not the whole story: attachment proteins often bind heparan sulfate proteoglycans as low-affinity "capture" receptors concentrating virions at the surface to increase productive engagement — demonstrated for adenovirus (fiber binding heparan sulfate), HSV (gC/gD interactions), and many others. [ESTABLISHED]

Bacteriophages apply the same logic at bacterial scale: tail fibers recognize O-antigen polysaccharides, porins, flagella, or pili. Phage λ uses tail fiber protein J to bind LamB maltoporin; T4 uses long tail fibers for reversible binding and short tail fibers for irreversible adsorption to lipopolysaccharide. Bacterial receptor modifications — porin loss, capsule production, restriction-modification — are major phage defenses driving the coevolutionary arms race treated elsewhere in this corpus. [ESTABLISHED]

## 3. Penetration and Entry

Penetration delivers the viral genome across the cell membrane into a compartment from which replication machinery can be reached. Mechanisms vary enormously by family.

Enveloped viruses typically enter by membrane fusion, at the plasma membrane or after endocytosis, driven by fusion proteins undergoing large conformational rearrangements. Influenza HA is canonical: sialic-acid binding triggers endocytosis into a clathrin-coated vesicle, and endosomal acidification (pH ~5.0–5.5) causes HA to extend its fusion peptide and drive hemifusion and full fusion, releasing the ribonucleoprotein (vRNP) complex; the viral M2 ion channel acidifies the virion interior, dissociating M1 from vRNPs so they can exit. HIV usually fuses at the plasma membrane via gp41, which inserts its fusion peptide and forms a six-helix bundle pulling the membranes together. Paramyxoviruses such as measles and RSV fuse at the cell surface through the F protein, producing syncytia — multinucleated giant cells formed by membrane fusion. [ESTABLISHED]

Non-enveloped viruses cannot fuse membranes; they must breach them physically. Picornaviruses bind receptor, undergo receptor-triggered changes externalizing a hydrophobic VP1 pocket, form an "A-particle" or 135S particle, and either enter endosomes or create a membrane pore through which the genome is injected. Adenovirus enters by clathrin-mediated endocytosis; penton-base protein VI fragments the endosome, the partially uncoated virion escapes, and it traffics on dynein motors along microtubules to the nuclear pore. Reoviruses are taken up by macropinocytosis and partially uncoat in the cytosol; vaccinia fuses directly with the plasma membrane or uncoats after endocytosis. [ESTABLISHED]

A growing class of viruses exploits cellular uptake pathways — macropinocytosis, caveolin-mediated endocytosis, clathrin-independent carriers — and viruses hijack membrane-trafficking machinery (ESCRT, Rab GTPases, SNAREs) for both entry and egress. [ESTABLISHED]

## 4. Uncoating

Uncoating disassembles the protein shell to expose the genome to replication machinery — sometimes passively at penetration, sometimes as an active, multi-step process coupled to trafficking.

For many RNA viruses uncoating begins immediately upon entry. Influenza's M2-mediated acidification triggers vRNP release from matrix protein M1, liberating the eight segmented ribonucleoprotein complexes. Picornavirus uncoating proceeds through receptor-triggered externalization of the VP4 N-terminus, forming a channel for genome translocation; VP4 remains as a myristoylated membrane anchor that can help localize replication complexes. [ESTABLISHED]

DNA viruses often require nuclear transport before uncoating completes. Adenovirus sheds most capsid proteins at the membrane or endosome but retains the DNA–protein VII core, which docks at the nuclear pore where nucleoporins (e.g., Nup358) mediate DNA release. Herpesviruses uncoat sequentially: tegument proteins are deposited in the cytoplasm (HSV-1 VP16/VP22 immediately activate immediate-early transcription), the capsid travels on dynein motors to the nuclear pore, and DNA is injected into the nucleus, leaving an empty capsid. HIV's capsid undergoes remarkable staged uncoating: the conical capsid persists in the cytoplasm for hours (involving cyclophilin A and possibly Nup153/Nup358), and completion is required for nuclear import of the pre-integration complex — a model still being refined. [EMERGING]

Poxviruses, which replicate entirely in the cytoplasm, uncoat in two stages: outer membrane removal during entry, then core uncoating to release early transcription machinery and viral DNA into cytoplasmic factories. [ESTABLISHED]

## 5. Genome Replication

Viral genome replication is executed by a small repertoire of polymerases, nearly all virus-encoded because host cells lack enzymes for copying RNA or reverse-transcribing RNA. [ESTABLISHED]

RNA-dependent RNA polymerases (RdRPs) copy RNA templates. Positive-sense RNA viruses (picornaviruses, flaviviruses, coronaviruses, alphaviruses) replicate via a negative-sense antigenome intermediate: the polymerase first synthesizes a complementary minus strand, then uses it as template for progeny plus strands. Negative-sense RNA viruses (influenza, paramyxoviruses, rhabdoviruses, filoviruses) carry their RdRP in the virion because their genome cannot serve as mRNA; replication produces a full-length complementary antigenome that templates new negative genomes. Segmented genomes (influenza's eight vRNA segments, rotavirus's eleven dsRNA segments, bunyavirus's three) require coordinated replication and packaging of matching sets — a constraint on reassortment and a driver of influenza antigenic shift. [ESTABLISHED]

Double-stranded RNA viruses package the polymerase inside the core so mRNA is synthesized within the intact particle and extruded through channels — an elegant solution to the fact that dsRNA triggers innate immunity (TLR3, MDA5, PKR). Rotavirus and reovirus transcripts are capped and extruded through inner-capsid channels. [ESTABLISHED]

DNA virus replication exploits host DNA polymerases or viral polymerases with proofreading. Herpesviruses encode their own DNA polymerase and helicase-primase; adenoviruses recruit host polymerase δ/ε but redirect it to viral origins; papillomaviruses replicate their circular genomes in the nucleus using host machinery after upregulating S-phase entry; poxviruses encode a complete cytoplasmic DNA replication apparatus and replicate concatemeric genomes resolved by Holliday-junction resolvases. [ESTABLISHED]

Viral polymerases are error-prone: RdRPs lack proofreading, and even DNA polymerases often have low fidelity. Mutation rates of 10⁻⁴–10⁻⁶ per genome per replication produce quasispecies — genetically diverse populations that fuel rapid evolution and immune escape, a central concept in RNA-virus biology (see quasispecies theory and HIV/SARS-CoV-2 evolution topics). [ESTABLISHED]

## 6. Transcription and mRNA Synthesis

Transcription converts the viral genome into mRNAs that host ribosomes can translate; the architecture varies by genome type.

Positive-sense RNA viruses need no separate transcription step: the incoming genome is itself the mRNA for the first proteins (usually polymerase and accessory factors), often translated as a polyprotein that is subsequently cleaved. Many (+)RNA viruses modify mRNAs to resemble host mRNAs: the poliovirus 5′ UTR contains an internal ribosome entry site (IRES) recruiting ribosomes without a 5′ cap — a cap-independent mechanism also exploited under cellular stress. Coronaviruses express nested subgenomic mRNAs, each bearing the same 5′ leader fused to downstream ORFs via a discontinuous transcription mechanism unique to the Nidovirales. [ESTABLISHED]

Negative-sense RNA viruses transcribe mRNAs from the genomic template using the packaged RdRP, which also caps and polyadenylates transcripts co-transcriptionally, producing transcripts indistinguishable from cellular mRNAs. Paramyxoviruses express genes from a single promoter by a start-stop-restart mechanism generating a transcription gradient — leader-proximal genes are made more abundantly, matching needed stoichiometry (most N, least L). [ESTABLISHED]

DNA viruses transcribe with host or viral RNA polymerase II. Some viruses encode their own polymerases for complete independence — T7 RNA polymerase of T7-like phage drives transcription in molecular-biology applications. Herpesviruses express immediate-early genes first (HSV-1 VP16, delivered in the tegument, activates promoters), then early genes encoding replication machinery, then late structural genes. Adenovirus expresses early genes (E1A inactivates Rb; E1B inactivates p53) before DNA replication and late structural genes. [ESTABLISHED]

Retroviruses produce mRNAs only after integration, using host RNA polymerase II; splicing generates the Env mRNA and genomic RNA from the provirus. [ESTABLISHED]

## 7. Translation, Protein Processing, and Post-Translational Modification

Once viral mRNAs reach cytoplasmic ribosomes, translation proceeds on host machinery — one of the deepest forms of hijacking. Viral strategies for preferential translation include cap-independent mechanisms (IRES elements in picornaviruses, flaviviruses, caliciviruses; shunting in plant viruses), sequestration of initiation factors, and suppression of host translation. Many (+)RNA viruses actively shut down cap-dependent host translation: poliovirus protease 2A cleaves eIF4G, several viruses dephosphorylate 4E-BP1, and influenza NS1 sequesters host mRNA-processing factors and inhibits PKR. [ESTABLISHED]

Viral proteins are often produced as polyproteins requiring cleavage to mature: picornaviruses use proteases 2A, 3C, and 3CD; flaviviruses use NS2B–NS3 and NS3; coronaviruses use main protease (Mpro/3CLpro) and papain-like proteases (PLpro) that cleave the giant ORF1a/1b polyprotein into sixteen nonstructural proteins — PLpro also removes ISG15 conjugates, an immune-evasion function relevant to COVID-19 drug development. [ESTABLISHED]

Many viral proteins undergo extensive modification: N-linked glycosylation of envelope glycoproteins (critical for folding, receptor binding, and immune recognition), myristoylation of picornavirus VP4 (membrane anchoring), palmitoylation of influenza HA and HIV Env, phosphorylation by viral kinases (vaccinia B1), ADP-ribosylation, and lipidation of retroviral Gag proteins driving membrane targeting and assembly. Processing can be temporal: HIV's Gag is cleaved late in assembly by viral protease into matrix (MA), capsid (CA), nucleocapsid (NC), and p6 — a maturation step absolutely required for infectivity. [ESTABLISHED]

## 8. Virion Assembly and Morphogenesis

Assembly packages the genome with structural proteins into a particle competent for release and re-entry.

Packaging specificity — ensuring the correct genome(s) are packaged — is mediated by packaging signals in the genome recognized by capsid or nucleoprotein domains. Retroviruses use the ψ packaging signal bound by Gag's nucleocapsid domain via zinc fingers. Herpesvirus terminase complexes recognize pac1/pac2 signals and cleave concatemeric DNA into unit-length genomes during packaging. Influenza segments carry conserved packaging signals in their UTRs; packaging machinery assembles the eight vRNPs into a defined "genome bundle" at the budding site — details still being elucidated. [ESTABLISHED]/[EMERGING]

Capsid geometry follows crystallographic principles: many viruses build icosahedral shells from repeated subunits arranged with T-number quasi-equivalence (Caspar–Klug theory). Larger or more complex viruses use other architectures: helical nucleocapsids in paramyxoviruses, rhabdoviruses, and filoviruses; brick-shaped cores in poxviruses; and the conical HIV capsid assembled from ~1,500–2,000 CA copies in a fullerene-like hexamer/pentamer lattice — a structure resolved by cryo-EM whose assembly pathway (from immature Gag lattice through proteolytic maturation) is a major focus of HIV research. [ESTABLISHED]

Assembly sites differ by replication compartment: poxviruses in cytoplasmic factories; adenoviruses in the nucleus; influenza vRNPs exported to the cytoplasm and assembled at the plasma membrane; herpesviruses assemble capsids in the nucleus, acquire tegument in the cytoplasm, and envelopes at cellular membranes. Membrane envelopment typically occurs by budding through plasma membrane, ER/Golgi, or endosomal membranes, or by wrapping in inclusion bodies (e.g., African swine fever virus). [ESTABLISHED]

## 9. Budding and Viral Release

Release converts assembled virions into infectious particles. Three principal routes exist.

Budding is the most common mechanism for enveloped viruses and simultaneously acquires the membrane. Viral Gag or matrix/ne proteins accumulate at a membrane, oligomerize into a lattice, recruit the genome and components, and drive outward curvature; scission is mediated by host ESCRT machinery or viral late domains recruiting ESCRT adaptors — HIV's p6 contains PTAP and Alix-binding motifs recruiting TSG101 and ALIX, interactions so essential they are prime antiretroviral targets. Influenza, paramyxoviruses, and rhabdoviruses bud at the plasma membrane via matrix-protein-driven mechanisms. Budding from internal membranes produces enveloped particles trafficked to the surface via the secretory pathway — the route of herpesviruses, flaviviruses (assembled in ER-derived vesicles), and coronaviruses (assembled in ERGIC, released by exocytosis). [ESTABLISHED]

Non-enveloped viruses are typically released by cell lysis, often programmed late in infection: many viruses encode viroporins and proteases that dismantle cellular architecture. Poliovirus induces apoptosis-like and necrotic death, with virions escaping in cell debris or associated with autophagic membranes. Hepatitis A virus, a picornavirus, is released non-lytically wrapped in host membranes acquired from autophagy — an unusual hybrid. Adenovirus lyses cells late in infection after proteolytic cleavage of cytoskeletal and nuclear proteins. Poxviruses induce actin-tail-driven cell-to-cell spread (vaccinia A36R nucleates actin comets that propel virions to neighbors, bypassing extracellular exposure) and can also lyse cells. [ESTABLISHED]

Exocytosis-based release without full lysis is used by herpesviruses (budding into secretory vesicles at the trans-Golgi network) and many (+)RNA viruses (flaviviruses, coronaviruses) egressing through the secretory or lysosomal-exocytosis-like pathways. HIV buds continuously from living cells, filoviruses bud from plasma membrane while the cell survives for days, and many (+)RNA viruses produce chronic non-cytopathic infections — a strategy linked to persistence. [ESTABLISHED]

## 10. RNA-Dependent RNA Polymerases: Molecular Machinery

RdRPs are the workhorses of RNA virus replication and among the most studied viral enzymes: large (500–1,500 amino acid) multidomain proteins with a right-hand polymerase domain (palm, fingers, thumb) structurally homologous to DNA polymerases, plus domains for template binding, NTP selection, and accessory factors. [ESTABLISHED]

RdRPs use a two-metal-ion catalytic mechanism (Mg²⁺ or Mn²⁺) shared with all nucleic-acid polymerases, resolved crystallographically for poliovirus 3D polymerase and HCV NS5B. Initiation strategies differ: some RdRPs initiate de novo using terminal dinucleotide motifs; negative-strand and dsRNA viruses require a protein primer — the viral nucleoprotein or phosphoprotein serving as a covalent primer. Influenza's L complex (L, PB1, PB2, PA) primes synthesis with cap-snatched host mRNA fragments; PA's cap-snatching endonuclease is inhibited by baloxavir — a landmark structure-guided antiviral. [ESTABLISHED]

RdRPs are major drug targets: ribavirin is broad-spectrum; favipiravir (T-705) causes chain termination and lethal mutagenesis in influenza and other RNA viruses; remdesivir targets SARS-CoV-2 nsp12 (clinical benefit debated). Host innate sensors — RIG-I, MDA5, PKR, OAS/RNase L, TLRs — detect viral RNA intermediates (dsRNA, 5′-triphosphates, absent caps) and induce interferon; viruses counter with dedicated antagonists (influenza NS1, paramyxovirus V proteins, flavivirus NS5A/5B, coronavirus nsp1 and cap-2′-O-methylating nsp16). [ESTABLISHED]

## 11. Reverse Transcription

Reverse transcription — RNA → DNA synthesis — was discovered independently by Howard Temin and David Baltimore, who shared the 1975 Nobel Prize with Renato Dulbecco. [HISTORICAL] The enzyme was first isolated from avian myeloblastosis virus by Temin and Mizutani (1970) and from Rous sarcoma virus by Bishop and Varmus, who showed the viral oncogene src was a captured cellular gene — a landmark linking virology to cellular gene regulation. [HISTORICAL]

RT is a heterodimer (HIV-1 p66/p51) with RNA-dependent DNA polymerase, DNA-dependent DNA polymerase, and RNase H activities. HIV replication proceeds: minus-strand strong-stop DNA is synthesized from the tRNA^Lys primer at the PBS; RNase H degrades the RNA template; the minus strand jumps to the R region at the 3′ end (first template switch); plus-strand DNA is synthesized from the polypurine tract primer; a second jump completes proviral DNA with long terminal repeats (LTRs). RT's lack of proofreading drives HIV quasispecies evolution. [ESTABLISHED]

Hepadnaviruses run a parallel cycle: relaxed circular DNA enters the nucleus and becomes covalently closed circular DNA (cccDNA), a minichromosome transcribed by host Pol II into pregenomic RNA and subgenomic mRNAs; pgRNA is packaged into core particles where the viral polymerase reverse-transcribes it back into rcDNA. The stable cccDNA reservoir makes HBV cure extremely difficult. [ESTABLISHED]

Retroviral RT is targeted by nucleoside/nucleotide analog inhibitors (zidovudine, tenofovir, lamivudine) and non-nucleoside RT inhibitors (efavirenz, rilpivirine) forming the backbone of HIV therapy. [ESTABLISHED]

## 12. Integrases and Integration

Integration — covalent insertion of viral DNA into the host chromosome — is the defining step of retroviruses and a mechanism several DNA viruses use for latency and persistence. [ESTABLISHED]

Retroviral integrases are polynucleotidyl transferases (DDE transposase family). HIV-1 integrase is a homotetramer of catalytic (CORE), N-terminal zinc-binding, and C-terminal DNA-binding domains acting in three steps: (1) 3′ processing cleaves two nucleotides from each viral DNA end, exposing conserved CA-oligomer ends; (2) strand transfer — two IN subunits cleave opposite strands of chromosomal DNA, typically at TA sites, and join viral 3′-OH ends to the 5′-phosphates of host DNA, generating a 5-bp duplication flanking the provirus; (3) host DNA repair completes integration. HIV preferentially integrates into active transcription units — a property contributing to latency and reservoir formation. [ESTABLISHED]

Integrase inhibitors (raltegravir, elvitegravir, dolutegravir, bictegravir) block strand transfer and transformed HIV treatment. Because integration is effectively irreversible in vivo, provirus cannot be eliminated without removing the latent reservoir — the central barrier to cure. [ESTABLISHED]

Beyond retroviruses, other viruses integrate or achieve similar persistence: HBV does not integrate productively, though integrated fragments can drive hepatocellular carcinoma; AAV integrates site-specifically at AAVS1 on chromosome 19 (rarely in wild-type AAV, which mostly persists episomally); foamy viruses integrate but are non-pathogenic in natural hosts; and many DNA viruses persist as episomes or integrated sequences linked to cancer — HPV E6/E7 oncoproteins require integration-adjacent disruptions of E2 regulation to drive cervical cancer. [ESTABLISHED]/[EMERGING]

## 13. Viral Proteases

Viral proteases cleave viral polyproteins into functional units and are among the most successful drug targets in medicine.

HIV-1 protease is an aspartic protease (homodimer of two 99-amino-acid chains, each contributing catalytic Asp25). It cleaves Gag and Gag-Pol polyproteins at nine sites during virion maturation; its crystal structure (solved by Wlodawer, Kohl, and coworkers, 1989) enabled the first protease inhibitor, saquinavir (1995), followed by ritonavir, indinavir, and current boosted regimens. HIV protease inhibitors block a late, post-release step — they render newly produced virions non-infectious. [ESTABLISHED]/[HISTORICAL]

Hepatitis C virus NS3/4A serine protease cleaves the HCV polyprotein and is targeted by direct-acting antiviruses achieving >95% cure rates — a landmark in antiviral therapy. Dengue NS2B–NS3 and other flavivirus proteases are structurally related but less exploited. Picornavirus 3C protease (a chymotrypsin-fold cysteine protease) processes the picornavirus polyprotein and also cleaves host proteins — eIF4G, transcription factors, immune signaling proteins — contributing to host shutoff and immune evasion; it is explored as a broad-spectrum target. Coronaviruses encode two proteases: Mpro (3CLpro), essential for ORF1a/b processing and the target of nirmatrelvir (in Paxlovid), and PLpro, which also deconjugates ISG15 and ubiquitin-like modifiers to suppress innate immunity. [ESTABLISHED]

## 14. Viral Replication Complexes

Viral replication rarely occurs on naked nucleic acid; genomes are copied within membrane-bound or scaffolded replication complexes that concentrate enzymes and substrates, protect dsRNA intermediates from innate sensors, and spatially organize replication with translation and assembly.

Positive-sense RNA viruses build complexes on remodeled membranes. Flaviviruses (especially HCV) reorganize ER into "membranous webs" — convoluted vesicle clusters housing NS5B polymerase — induced by NS4B and NS5A, which also coordinates the complex and is a drug target. Picornaviruses create replication organelles from Golgi/ER-derived and autophagic membranes, with 3A/3AB anchoring the 3D polymerase via lipid modifications; enterovirus and poliovirus replication factories have been visualized by cryo-ET as large multi-protein assemblies. Coronaviruses build double-membrane vesicles (DMVs) and convoluted membranes from ER, induced by nsp3, nsp4, nsp6; DMVs may shield dsRNA intermediates from MDA5 — though evidence suggests they are porous or replication occurs at their surfaces, a point still debated. [ESTABLISHED]/[EMERGING]

Negative-sense RNA viruses use nucleocapsid-based complexes: the RdRP–nucleoprotein–phosphoprotein complex (influenza vRNP-associated polymerase, paramyxovirus L–P) travels along actin filaments and membranes to replication sites; filoviruses form inclusion bodies serving as sites of nucleocapsid assembly and genome replication. [ESTABLISHED]

Organization of replication complexes is a major frontier: cryo-electron tomography resolves their architecture in cells, and the discovery that viral polymerases function as processive holoenzymes with dedicated accessory proteins (HCV NS5A/NS5B, coronavirus nsp7/nsp8, paramyxovirus P/C/V proteins) has reframed how fidelity, processivity, and regulation are achieved. [ESTABLISHED]

## 15. Host-Cell Manipulation

Viruses are consummate cellular engineers; host-cell manipulation encompasses every strategy by which a virus diverts host resources, suppresses defenses, and creates conditions favorable to replication.

Cell-cycle manipulation is widespread: adenovirus E1A inactivates Rb to force S-phase; SV40 large T antigen inactivates Rb and p53; HPV E7 degrades Rb and E6 targets p53; polyomavirus middle T activates growth signaling — mechanisms tumor viruses exploit, which is why many tumor-suppressor pathways are viral targets. Metabolic reprogramming is pervasive: (+)RNA viruses redirect glucose and glutamine toward nucleotide and lipid biosynthesis; HCV and dengue alter lipid-droplet metabolism; herpesviruses induce Warburg-like glycolytic shifts. Membrane trafficking is hijacked for entry, replication-complex formation, and egress via Rab GTPases, SNAREs, COPII, and ESCRT. [ESTABLISHED]

Innate immune evasion is defining. Viruses encode interferon antagonists acting at nearly every step: blocking RIG-I/MDA5 sensing (paramyxovirus V, influenza NS1), inhibiting IRF3/7 activation, degrading or sequestering interferon mRNA (HSV ICP27, SARS-CoV-2 nsp1), blocking JAK–STAT signaling (paramyxovirus V, poxvirus proteins), and inhibiting specific effectors (PKR antagonists such as influenza NS1 and vaccinia E3; OAS/RNase L antagonists such as coronavirus nsp16 cap methylation; MxA antagonists). Adaptive evasion includes antigenic variation (influenza drift/shift, HIV hypermutation by APOBEC3 countered by Vif), latency (herpesviruses, HIV provirus), MHC downregulation (CMV US2/US3/US6/US11, HIV Nef), and complement evasion. [ESTABLISHED]

Host-cell manipulation also includes anti-apoptotic and pro-survival signaling (viral Bcl-2 homologs — adenovirus E1B-19K, EBV BHRF1, myxoma M11 — or PI3K/Akt/mTOR activation), autophagy manipulation (some viruses induce it for membranes, others block it), and stress-granule dynamics. The boundary between manipulation and replication strategy is porous: many "immune evasion" functions are also replication cofactors — influenza cap-snatching is simultaneously immune disguise. [ESTABLISHED]/[EMERGING]

## 16. Viral Gene Regulation

Viral genomes are among the most economically organized in biology — tiny genomes encoding dozens to hundreds of proteins under intense selection for compactness. Regulation operates at every level: DNA transcription, RNA processing, translation, and protein stability. [ESTABLISHED]

DNA viruses use layered transcriptional control. Herpesviruses are the paradigm: a cascade of immediate-early, early, and late genes with distinct promoter classes and factors; IE proteins (VP16, ICP0, ICP4) activate E genes encoding replication machinery, which enable L structural genes. The switch between lytic and latent infection is governed by the same network — latency-associated transcripts (LATs) maintain the latent episomal state until reactivation triggers the lytic cascade. Adenovirus uses alternative splicing and distinct promoters for temporal programs; poxviruses encode their own transcriptional apparatus with early-intermediate-late gene classes. [ESTABLISHED]

RNA viruses regulate at RNA synthesis and translation. Paramyxovirus start-stop-restart transcription produces a gene-expression gradient; influenza's cap-snatching and segment-specific packaging control mRNA dominance. (+)RNA viruses use polyprotein processing order to control stoichiometry — cleavage kinetics determine structural vs nonstructural ratios. Coronaviruses' nested transcription produces a gradient of subgenomic mRNA abundance matching protein needs. Many viruses globally regulate host translation to favor viral mRNAs: picornavirus 2A/3C cleavage of eIF4G selectively favors IRES-driven viral translation; flaviviruses and coronaviruses tune protein ratios via internal ribosome entry or leaky scanning. [ESTABLISHED]

Post-transcriptional regulation includes RNA editing (paramyxovirus P-gene editing generates V, W, and C proteins from one gene), splicing (retroviruses, herpesviruses), RNA export control (HIV Rev/RRE and HSV ICP27 export unspliced RNAs; influenza NS1 retains host mRNAs in the nucleus while exporting viral mRNAs — a key host-shutoff mechanism), and RNA modifications (coronavirus nsp16 2′-O-methylation evades MDA5; m6A modifications affect viral RNA stability and innate sensing — an active research area). [ESTABLISHED]/[EMERGING]

Temporal regulation ensures economy and stealth: early proteins (replication machinery, immune antagonists) precede structural proteins, which are made late and coincide with assembly; in persistent infections latency genes suppress lytic genes until reactivation flips the switch. Understanding viral gene regulation has yielded therapeutics — HIV Tat/TAR and Rev/RRE pathways, influenza PA endonuclease (baloxavir), coronavirus Mpro (nirmatrelvir), and HCV NS5A/NS5B are all regulatory or replication nodes now drugged. [ESTABLISHED]

## 17. Synthesis: Replication as an Integrated Program

The stages of viral replication are not independent events but a coupled program in which each step depends on and enables the next. Attachment determines tropism; penetration determines where uncoating and replication occur; replication complexes coordinate genome copying with translation and assembly; proteolytic processing links translation to morphogenesis; budding links assembly to release; release determines spread. Every step is mediated by viral proteins acting on host machinery and is a potential therapeutic target — entry inhibitors (maraviroc blocking CCR5, enfuvirtide blocking gp41 fusion, neutralizing antibodies), polymerase, protease, and integrase inhibitors, and assembly disruptors. [ESTABLISHED]

The field continues to advance through cryo-electron microscopy (resolving replication complexes, capsids, and fusion intermediates at near-atomic resolution), cryo-electron tomography (visualizing replication in situ), single-molecule assays, and systems virology (mapping host–virus interactomes). Emerging frontiers include the molecular basis of latency and persistence, viral RNA modifications and phase separation in replication, newly discovered virus classes and replication strategies, and the continuing arms race between viruses and innate immunity. [EMERGING]

## 18. Summary

Viral replication is a masterclass in molecular parasitism: a small genome encodes the minimum machinery needed to commandeer a cell while the host supplies everything else. Attachment and receptor recognition determine tropism; penetration and uncoating deliver the genome to its replication site; virus-encoded polymerases — RdRPs and reverse transcriptases — copy genomes with mutation rates that drive evolution; transcription and translation are hijacked and reprogrammed; proteases process polyproteins into functional parts; assembly packages genomes into particles; and budding, exocytosis, or lysis releases progeny. Throughout, viral gene regulation and host-cell manipulation orchestrate the program, evading immunity and exploiting cellular resources. The replication cycle is both the explanation of viral pathogenesis and the map of antiviral therapy: every stage enumerated here has yielded drugs, vaccines, or diagnostic targets, and the continuing study of viral molecular biology remains among the most productive enterprises in biomedical science.

