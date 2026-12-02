---
domain_id: MB-VIII-042
title: Microbial Structural and Imaging Biology
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-42
keywords: [electron microscopy, cryo-EM, atomic force microscopy, fluorescence microscopy, super-resolution microscopy, confocal microscopy, live-cell imaging, correlative microscopy, cryo-electron tomography, three-dimensional reconstruction, bacterial ultrastructure, microbial cell biology]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/09_MICROBIAL_CELL_BIOLOGY/042_microbial_structural_and_imaging_biology.md
document_type: document
last_reviewed: 2026-11-25
---

# Microbial Structural and Imaging Biology






## Abstract

Microbial structural and imaging biology is the experimental discipline that resolves the spatial organization of microorganisms—from nanometer-scale protein complexes to the architecture of entire cells, communities, and biofilms. Because most microbes are far below the diffraction-limited resolution of visible light, the field is built on a complementary arsenal of imaging modalities: electron microscopy (transmission and scanning) provides ultrastructural detail; cryo-electron microscopy and electron tomography reveal macromolecular machines and three-dimensional (3D) cellular architecture at near-atomic and cellular scales; atomic force microscopy images and mechanically probes surfaces in liquid without staining; fluorescence microscopy, confocal microscopy, and super-resolution techniques provide molecular specificity inside living cells; and correlative workflows combine these modalities to locate events across scales. Together they have established the modern picture of bacterial ultrastructure—membranes, peptidoglycan, flagellar motors, secretion systems, magnetosomes, and spatially organized intracellular compartments—and they are transforming microbiology by connecting static structure to dynamic, live-cell physiology, microbiome architecture, and host–microbe interactions. This chapter surveys each modality, its physical basis, its application to microbial systems, and the integrative strategies—live imaging, correlative microscopy, tomography, and 3D reconstruction—that define the current state of the field.

## Keywords

Electron microscopy; cryo-electron microscopy; cryo-electron tomography; atomic force microscopy; fluorescence microscopy; confocal microscopy; super-resolution microscopy; live-cell imaging; correlative microscopy; tomographic reconstruction; bacterial ultrastructure; biofilm imaging.

## 1. Imaging Microbes: The Resolution Imperative

Microorganisms occupy a physical regime that defines the central problem of their imaging. A typical bacterium is roughly 1–2 µm long and 0.5 µm wide [ESTABLISHED]; its internal components—ribosomes, enzymes, transporters, and cytoskeletal filaments—are tens of nanometers or smaller. The visible spectrum (roughly 400–700 nm) permits optical resolution on the order of a few hundred nanometers, which is sufficient to observe cell shape, motility, and large fluorescently tagged structures but not the molecular detail that dominates microbial cell biology. Imaging therefore proceeds along two complementary axes: (i) *resolution*—the smallest separable distance between two features, governed by the wavelength of the probe—and (ii) *molecular specificity*—the ability to attribute a signal to a defined molecule, organelle, or gene product.

The probe wavelength is decisive. Electron beams at 100–300 kV have de Broglie wavelengths near 0.003–0.002 nm (less than 10 pm), vastly shorter than light, enabling resolution in the sub-nanometer range after accounting for lens aberrations and the physics of specimen scattering [ESTABLISHED]. X-rays and neutrons occupy intermediate positions and are used primarily in crystallography and scattering rather than microscopy of whole cells. Magnetic resonance imaging cannot resolve individual microbial cells at all, though hyperpolarized methods have been applied to microbial metabolism [EMERGING]. Fluorescence probes visible light but sidesteps its diffraction limit through nonlinear optical processes, enabling so-called super-resolution microscopy with resolutions of tens of nanometers.

A second axis is *perturbation*: whether the specimen must be fixed and dried (conventional EM), vitrified (cryo-EM), or imaged in its native aqueous environment (AFM, fluorescence, phase-contrast light microscopy). Every method trades information against artifacts, and the modern field is defined by multi-modal integration rather than any single technique. The remainder of this chapter follows the modalities in order of increasing biological "nativeness" of observation.

## 2. Electron Microscopy: The Foundational Modality

### 2.1 Transmission electron microscopy (TEM)

Transmission electron microscopy (TEM) was the first method to resolve microbial ultrastructure. Electrons accelerated through ~60–300 kV pass through a thin specimen; magnetic lenses act as lenses with far shorter effective wavelength than glass optics, and image contrast arises from differential scattering and absorption of electrons by dense or stained material [ESTABLISHED]. The technique matured in the 1940s–1960s: George Palade and Fritjof Sjöstrand described bacterial and eukaryotic ultrastructure in landmark studies, while chemical fixation (osmium tetroxide, aldehydes) and heavy-metal stains such as uranyl acetate and lead citrate became standard preparation methods [HISTORICAL].

TEM revealed the defining features of bacterial ultrastructure: the absence of membrane-bound organelles, the presence of a rigid cell wall external to the plasma membrane, the nucleoid as an irregularly shaped region of condensed DNA, ribosomes as dense 20–30 nm particles, and—later—internal membrane systems in photosynthetic and magnetotactic bacteria [ESTABLISHED]. TEM remains the reference standard for resolving membrane bilayers (~7–8 nm), peptidoglycan layers, flagellar basal bodies and motors, secretion nanomachines, and viral particles within infected cells.

TEM limitations are inherent to the sample preparation pipeline. Chemical fixation is slow (seconds to minutes) and can introduce artifacts—membrane blebbing, extraction of soluble proteins, aggregation—while dehydration and embedding in resin at high temperature further distort structure. Negative staining with heavy metals preserves particles in near-native conformation but provides only envelope information at ~1–2 nm resolution, not internal detail [ESTABLISHED]. Thin sectioning (ultramicrotomy) is limited to ~50–100 nm sections, which can slice structures ambiguously and destroy spatial context—an issue cryo-electron tomography was developed to solve.

### 2.2 Scanning electron microscopy (SEM)

Scanning electron microscopy (SEM) rasterizes a focused electron beam across the specimen surface and detects backscattered or secondary electrons to map topography [ESTABLISHED]. Conventional SEM requires drying and metal coating (sputtered gold or platinum), but environmental SEM and cryo-SEM preserve hydrated or frozen specimens, making them indispensable for imaging biofilms, cell surfaces, pili, flagella, and host–microbe interfaces such as bacterial adhesion to epithelial cells [ESTABLISHED]. SEM's strength is three-dimensional-looking surface morphology at nanometer resolution; its weakness is the absence of internal structural information.

### 2.3 Cryo-electron microscopy of microbial specimens

Cryo-electron microscopy (cryo-EM) vitrifies specimens by plunging them into liquid ethane or propane cooled to ~−180 °C, freezing water as amorphous ice without crystalline ice damage [ESTABLISHED]. The hydrated specimen is then imaged under low-dose conditions, minimizing radiation damage. Two submodes exist: cryo-TEM, used for single-particle analysis and tomography, and cryo-SEM (cryo-focused-ion-beam SEM), which images frozen-hydrated surfaces.

For microorganisms, cryo-EM has two major applications. First, single-particle cryo-EM reconstructs purified macromolecular complexes at near-atomic resolution (now routinely <3 Å); this has resolved bacterial ribosomes, RNA polymerase, secretion systems, and antibiotic targets [ESTABLISHED]. The 2017 Nobel Prize in Chemistry to Jacques Dubochet, Joachim Frank, and Richard Henderson recognized the development of cryo-EM for high-resolution structure determination [HISTORICAL]. Second, cryo-electron tomography (cryo-ET; see §3) images intact cells in a frozen-hydrated state, preserving native ultrastructure that chemical fixation destroys.

## 3. Tomographic Reconstruction and Cryo-Electron Tomography

### 3.1 The principle of tomography

Tomographic reconstruction recovers a three-dimensional object from many two-dimensional projections acquired at different angles. In electron tomography, a specimen is tilted through a series of angles (typically −60° to +60° or ±70°) and an image is recorded at each tilt; a reconstruction algorithm (weighted back-projection or iterative methods) then computes the 3D volume [ESTABLISHED]. The mathematical foundation dates to Johann Radon (1917) and was independently applied in medicine (CT scanning) and materials science. The central challenge is the "missing wedge"—tilt-angle limitations that leave an unmeasured cone of Fourier space, producing anisotropic resolution [ESTABLISHED].

### 3.2 Cryo-electron tomography of cells

Cryo-electron tomography (cryo-ET) combines vitrification with tilt-series acquisition to produce 3D maps of intact, frozen-hydrated cells and biofilms at nanometer resolution [ESTABLISHED]. Developed and popularized by labs including those of Wolfgang Baumeister, Mark McDowall, and Grant Jensen in the 2000s–2010s, cryo-ET has become the premier method for in situ ultrastructure. It has resolved the bacterial flagellar motor and its C-ring switch in situ, secretion nanomachines (type III, type IV, type VI secretion systems) embedded in native membranes, carboxysomes and other bacterial microcompartments, magnetosome chains, and spatial organization of the nucleoid and ribosomes [ESTABLISHED]. Sub-tomogram averaging—aligning and averaging repeated structures extracted from tomograms—pushes resolution toward the near-atomic regime for in situ complexes [EMERGING].

Cryo-ET limitations include low signal-to-noise (each image receives a fraction of the total allowable electron dose), the missing wedge, and the difficulty of imaging thick specimens (>~500 nm) without focused ion beam (FIB) milling to thin them—FIB-milled lamellae are now standard for eukaryotic cells and increasingly for bacterial communities and biofilms [ESTABLISHED]. Despite these constraints, cryo-ET has arguably produced the most complete 3D picture of bacterial cell architecture ever obtained, superseding decades of thin-section TEM inference.

### 3.3 Correlative light–electron microscopy

Because cryo-ET provides structure but limited molecular identity, and light microscopy provides molecular specificity but limited resolution, correlative light and electron microscopy (CLEM) links the two [ESTABLISHED]. Fluorescent tags locate a structure of interest in a living or fixed cell, coordinates are transferred, and the same specimen is then imaged by EM or cryo-ET. CLEM variants include room-temperature CLEM on resin-embedded samples and cryo-CLEM on vitrified specimens, the latter preserving native structure while retaining fluorescent fiducials for correlation [EMERGING]. For microbiology, CLEM has localized specific proteins within the native cellular context—e.g., visualizing a labeled secretion system within the tomographic volume—and enabled identification of rare events such as phage infection intermediates and division septa.

## 4. Atomic Force Microscopy: Imaging in Liquid, With Force

Atomic force microscopy (AFM) measures forces between a sharp probe tip (radius ~1–50 nm) and a sample surface using a microfabricated cantilever [ESTABLISHED]. In contact, tapping (AC), or non-contact modes, the tip raster-scans the surface and deflection is recorded to build a topographic map. Because AFM operates in physiological buffer at room temperature without labels or vacuum, it uniquely images hydrated biological specimens and can simultaneously measure mechanical properties—stiffness, adhesion, elasticity—via force spectroscopy [ESTABLISHED].

For microbes, AFM has been transformative. It produced the first direct images of peptidoglycan architecture in living cells, revealed that bacterial cell walls are heterogeneous networks rather than uniform meshes, and measured the nanomechanical properties of cell envelopes during growth, division, and antibiotic exposure [ESTABLISHED]. AFM has imaged live bacterial surface structures—S-layer lattices, pili, flagella, outer-membrane proteins—at sub-nanometer vertical resolution, mapped cell envelope mechanics of Gram-positive and Gram-negative organisms, quantified forces in bacterial adhesion and twitching motility, and tracked single-molecule dynamics such as membrane protein diffusion and cell wall synthesis in real time [ESTABLISHED]. Liquid-cell AFM also permits imaging of membrane vesicles, viral particles, and biofilm extracellular matrices under native conditions [ESTABLISHED].

Limitations include lateral resolution constrained by tip geometry (typically ~5–20 nm), relatively slow acquisition for large areas (though high-speed AFM now reaches video-rate imaging of single molecules [EMERGING]), and sensitivity to tip–sample interactions that can distort soft specimens. Nevertheless, AFM is the only technique that combines nanometer-scale topography, mechanical measurement, and fully hydrated, label-free imaging in a single instrument.

## 5. Fluorescence Microscopy: Molecular Specificity in Living Cells

### 5.1 Principles

Fluorescence microscopy detects light emitted by fluorophores—organic dyes, fluorescent proteins, or quantum dots—excited by shorter-wavelength light [ESTABLISHED]. The first practical fluorescence microscope was built by August Köhler and Moritz von Rohr in 1904; the field was transformed by the green fluorescent protein (GFP), cloned from *Aequorea victoria* by Osamu Shimomura and expressed heterologously by Martin Chalfie and Roger Tsien, work recognized by the 2008 Nobel Prize in Chemistry [HISTORICAL]. GFP and its derivatives (mCherry, mTurquoise, photoactivatable and photoswitchable variants) enabled genetic tagging of virtually any microbial protein, making fluorescence the dominant method for visualizing dynamic processes in living microbes [ESTABLISHED].

For bacteria, which are small relative to the diffraction limit, fluorescence microscopy excels at tracking: chromosome segregation and replisome dynamics (using ParB/parS systems and HupB fusions), cell division proteins (FtsZ rings, septal peptidoglycan synthesis), chemotaxis signaling and flagellar motor switching, type III secretion needle complexes, DNA damage responses (RecA filaments), and cell-cycle progression [ESTABLISHED]. Single-molecule fluorescence—TIRF (total internal reflection fluorescence), HILO (highly inclined and laminated optical sheet), and stroboscopic illumination—resolves individual molecules in bacteria, where the thin cell geometry concentrates signal and makes single-molecule detection feasible [ESTABLISHED].

### 5.2 Confocal microscopy

Confocal laser scanning microscopy (CLSM) adds a pinhole (or spinning disk) at a conjugate focal plane to reject out-of-focus light, enabling optical sectioning and 3D reconstruction of thick specimens such as biofilms, fungal hyphae, and host tissues colonized by microbes [ESTABLISHED]. Laser scanning confocal microscopes raster a focused laser across the specimen; multi-photon excitation extends penetration depth in scattering tissue. In microbiology, confocal microscopy is the standard for imaging biofilm architecture—microcolonies, water channels, extracellular polymeric substance (EPS)—and for visualizing host–microbe interactions in situ (e.g., gut microbiota in tissue sections, infected macrophages) [ESTABLISHED]. Limitations include photobleaching and phototoxicity of fluorophores, which constrain live-cell imaging duration, and resolution still bounded by diffraction (~200 nm lateral).

### 5.3 Super-resolution microscopy

Super-resolution fluorescence microscopy breaks the diffraction limit through several distinct physical principles [ESTABLISHED].

- **STED (stimulated emission depletion)**: A donut-shaped depletion beam switches off fluorophores at the periphery of the excitation spot, confining emission to a sub-diffraction center (~30–80 nm resolution) [ESTABLISHED].
- **PALM/STORM (photoactivated localization microscopy / stochastic optical reconstruction microscopy)**: Sparse subsets of photoswitchable fluorophores are activated stochastically; each molecule's position is determined by centroid fitting to ~20–50 nm precision, and thousands of frames build a super-resolved image [ESTABLISHED].
- **SIM (structured illumination microscopy)**: Patterned illumination mixes spatial frequencies to recover information beyond the diffraction limit computationally, achieving ~100 nm lateral resolution with lower phototoxicity than STED/PALM [ESTABLISHED].

Applied to bacteria, super-resolution has resolved nanoscale organization invisible to conventional microscopy: the helical arrangement of MreB cytoskeletal filaments, the nanoscale clustering of chemotaxis receptors, the subdiffraction architecture of the divisome, and membrane microdomains in *E. coli* and *B. subtilis* [ESTABLISHED]. A landmark demonstration was the visualization of the bacterial cell division machinery and cell wall synthesis at ~50 nm resolution, revealing spatial ordering of peptidoglycan synthesis machineries [ESTABLISHED]. Challenges include phototoxicity in live bacteria, the need for many frames (limiting temporal resolution), and reconstruction artifacts [EMERGING for live-cell super-resolution in microbes].

## 6. Live-Cell Imaging: Dynamics as a Structural Observable

Live-cell imaging treats structure as a time-dependent variable rather than a static snapshot. The development of fluorescent proteins, microfluidic flow cells, and sensitive cameras (EMCCD, sCMOS) enabled long-term, multi-color time-lapse imaging of single microbes with minimal perturbation [ESTABLISHED]. Microfluidic devices—mother machines, chemostats, and gradient chambers—control the chemical and mechanical environment while enabling high-magnification tracking of hundreds to thousands of individual cells [ESTABLISHED].

Key applications in microbiology include: (i) *cell-cycle and growth dynamics*—precise measurement of elongation, division timing, and growth-rate heterogeneity in *E. coli*, *B. subtilis*, and *C. crescentus*; (ii) *spatial organization dynamics*—tracking of chromosome segregation, nucleoid motion, and protein localization throughout the cell cycle; (iii) *motility and chemotaxis*—three-dimensional tracking of swimming bacteria, flagellar motor rotation, and chemotactic drift in controlled gradients; (iv) *host–microbe interactions*—real-time imaging of phagocytosis, infection, and immune evasion; and (v) *antibiotic response*—visualization of cell death, filamentation, and persister formation after drug exposure [ESTABLISHED].

The fundamental tension in live-cell imaging is the trade-off between temporal/spatial resolution and phototoxicity: longer exposure or higher laser power yields better signal but damages the specimen. Advanced strategies—light-sheet illumination for gentle optical sectioning, lattice light-sheet microscopy for high-speed volumetric imaging of swimming cells, and adaptive illumination—are extending live-cell imaging to longer durations and larger fields of view [EMERGING]. Single-molecule tracking in live bacteria has revealed that many "cytoplasmic" proteins are actually dynamically organized or transiently membrane-associated, challenging the textbook view of a homogeneous bacterial cytoplasm [ESTABLISHED].

## 7. Correlative Microscopy: Bridging Scales and Modalities

Correlative microscopy integrates complementary imaging modalities to obtain information no single technique can provide. Beyond CLEM (§3.3), correlative workflows now link: fluorescence light microscopy with SEM/TEM for ultrastructure of identified cells; AFM with fluorescence for simultaneous topography and molecular identity; and super-resolution fluorescence with cryo-ET for nanoscale localization within native 3D context [EMERGING]. In microbiology, correlative approaches have been used to: identify and section rare bacterial cells within complex communities for high-resolution EM; map the nanoscale position of specific proteins within tomographic volumes; and correlate live-cell dynamics with fixed ultrastructure at defined time points [ESTABLISHED].

The technical challenges of correlative microscopy are substantial: specimens must survive multiple preparation steps, coordinate systems must be transferred with high precision (fiducial markers, laser-etched grids, or fluorescent beads), and image registration must account for specimen deformation during fixation, embedding, and sectioning [ESTABLISHED]. Despite this, correlative microscopy is increasingly essential because microbial questions are inherently multi-scale—linking molecular mechanism (nm) to cellular phenotype (µm) to community behavior (mm–cm) requires information from modalities that operate at different scales.

## 8. Three-Dimensional Reconstruction and Modeling

Three-dimensional reconstruction converts 2D image series into volumetric models. In electron microscopy, this is achieved through tomography (§3). In light microscopy, optical sectioning (confocal, two-photon, light-sheet) plus computational deconvolution and volume rendering produces 3D models of cells and tissues [ESTABLISHED]. For microbes specifically, 3D reconstruction has produced detailed models of: bacterial cell envelope architecture (peptidoglycan layer thickness, membrane organization); flagellar motor and chemotaxis array geometry; chromosome and nucleoid organization; biofilm matrix architecture; and host–microbe interface structure [ESTABLISHED].

Computational reconstruction extends beyond direct imaging. Super-resolution data are reconstructed from thousands of localizations; tomography is reconstructed from tilt series; and "shape-from-shading" or structure-from-motion algorithms can infer 3D shape from 2D images. Cryo-ET combined with sub-tomogram averaging and template matching enables near-atomic modeling of in situ macromolecular complexes within their native cellular context [EMERGING]. Machine-learning approaches—cryo-ET particle picking, denoising, segmentation, and classification—are accelerating reconstruction and enabling analysis of large datasets that would be intractable manually [EMERGING].

## 9. Microbial Ultrastructure: What the Methods Have Revealed

The cumulative output of structural and imaging biology is a detailed, evidence-based picture of microbial ultrastructure [ESTABLISHED]:

- **Cell envelope**: The Gram-negative envelope comprises inner membrane, thin peptidoglycan layer, and outer membrane with LPS; the Gram-positive envelope has a thick peptidoglycan layer (20–80 nm) with teichoic acids. AFM and cryo-ET have revealed peptidoglycan as a heterogeneous, porous network rather than a uniform lattice [ESTABLISHED].
- **Flagellar motor**: A ~45 nm diameter rotary motor embedded in the envelope, powered by proton or sodium motive force, with a stator ring, rotor C-ring, and hook–filament. Cryo-ET has resolved its in situ structure including the switch and export apparatus [ESTABLISHED].
- **Secretion systems**: Type III (injectisome), type IV (conjugation pili), and type VI (contractile tail) secretion systems are nanomachines visible by cryo-ET and AFM; their in situ architecture and dynamics during host cell contact are actively studied [ESTABLISHED].
- **Internal organization**: Bacteria lack membrane-bound organelles but possess functional compartmentalization: carboxysomes (protein microcompartments for CO₂ fixation), magnetosomes (membrane-bound magnetite crystals for magnetotaxis), gas vesicles, and a spatially organized nucleoid. Cryo-ET and fluorescence microscopy have revealed that many "soluble" enzymes are transiently associated with membranes or form dynamic assemblies [ESTABLISHED].
- **Cytoskeleton**: MreB (actin homolog) forms helical filaments that direct peptidoglycan synthesis; FtsZ (tubulin homolog) forms the division ring; crescentin (intermediate filament homolog) determines cell shape in *C. crescentus*. Super-resolution and live-cell imaging have revealed their dynamic, cell-cycle-regulated organization [ESTABLISHED].
- **Virology**: Cryo-EM single-particle analysis has produced atomic structures of most major viral capsids and many viruses in situ within cells by cryo-ET [ESTABLISHED].

## 10. Frontiers and Emerging Directions

Several directions are expanding the frontier of microbial imaging [EMERGING]:

- **In situ structural biology at scale**: Cryo-ET is moving from purified cells to complex communities—biofilms, host-associated microbiota, and environmental samples—enabled by FIB milling, phase plates, and direct electron detectors. Visualizing microbes *in their native context* is a major goal.
- **AI-driven image analysis**: Deep learning for particle picking, segmentation, denoising, and classification is transforming cryo-EM and cryo-ET throughput, enabling analysis of datasets far larger than manual methods allow.
- **Multi-modal and multi-scale integration**: Combining light, electron, and scanning probe microscopy with computational registration is creating correlative pipelines that link molecular dynamics to ultrastructure to community architecture.
- **Live-cell super-resolution and high-speed AFM**: Extending super-resolution and AFM to live bacteria over longer timescales, capturing dynamic nanoscale processes in real time.
- **Expansion microscopy and other physical magnification**: Expansion microscopy physically expands specimens ~4–20× before imaging, enabling super-resolution with conventional microscopes; it has been applied to bacterial cell walls and host–microbe interfaces [EMERGING].

## 11. Conclusion

Microbial structural and imaging biology has progressed from the first electron micrographs of the 1940s to today's integrated multi-modal toolkit that resolves individual molecules, intact cells, and entire communities. No single technique suffices: electron microscopy provides ultrastructure, cryo-EM and tomography provide native-state 3D architecture at near-atomic resolution, AFM provides hydrated mechanical measurement, fluorescence and super-resolution provide molecular specificity, and live-cell imaging provides dynamics. The field's future lies in correlative and computational integration—linking scales from nanometers to millimeters, and time from milliseconds to days—within the native context of living microbial systems. As these methods mature, they will continue to transform our understanding of microbial cell biology, host–microbe interactions, and the ecology of microbial communities.

## See Also

- `039_comparative_microbial_cell_biology.md` — comparative cell biology context for structural findings.
- `041_microbial_protein_biology.md` — protein-level structural biology underlying imaging targets.
