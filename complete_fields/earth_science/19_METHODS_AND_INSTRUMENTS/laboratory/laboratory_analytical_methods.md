---
title: "Laboratory Analytical Methods in Earth Sciences"
authoring_agent: AG-W3M
date: 2026-11-24
status: first_pass
kind: treatise
department: 29 — Earth Science Methods, Instruments & Experimentation
path: laboratory/laboratory_analytical_methods.md
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/laboratory/laboratory_analytical_methods.md
document_type: document
last_reviewed: 2026-11-24
---

# Laboratory Analytical Methods in Earth Sciences

The laboratory is where geological samples are transformed into quantitative data. Every measurement — mineral composition, trace element concentration, isotope ratio, age, thermal history, microscopic texture — depends on how the sample was collected, prepared, and analyzed. The quality of laboratory data determines the quality of every downstream interpretation: mineral exploration targets, climate reconstructions, tectonic models, and hazard assessments all rest on analytical measurements made in laboratories around the world.

Laboratory analytical methods span a vast range of techniques, from simple wet chemistry performed with beakers and burettes to sophisticated mass spectrometers that measure isotope ratios with parts-per-million precision. Each method has its own principles, capabilities, limitations, and sources of error. A competent Earth scientist must understand not only how to operate an instrument but also why a particular method is appropriate for a given question, what it measures, what it cannot measure, and how uncertainty propagates into interpretation.

This treatise covers sample preparation, wet chemical methods, atomic spectroscopy, mass spectrometry, thermal analysis, microscopy, vibrational and optical spectroscopy, radiometric dating methods, quality assurance and quality control, chain of custody, laboratory safety, and data management.






## 1. Sample preparation

Sample preparation is often the most time-consuming and error-prone step in laboratory analysis. The goal is to transform a geological sample into a form suitable for the analytical technique while preserving the properties of interest and minimizing contamination and sample loss.

### 1.1 Comminution: crushing and grinding

Hard rock samples are reduced in size by crushing and grinding. **Jaw crushers** use two plates to break large samples into smaller fragments; **roll crushers** use rotating cylinders to produce more uniform particles; **ring mills** and **disk mills** use abrasion to produce fine powders. The choice depends on sample hardness, desired particle size, and contamination concerns — steel crushing introduces Fe contamination, so agate or tungsten carbide components are used for trace element analysis. **Ball mills** use rotating drums with grinding media to produce fine powders; the grinding media material must be compatible with the analysis (e.g., agate for most analyses, zirconia for high-purity work).

Particle size matters: finer particles dissolve more completely and give more homogeneous analyses, but excessive grinding can introduce contamination, alter mineral properties (e.g., amorphization of clays), or generate heat that drives off volatiles. The standard practice is to grind to a consistent particle size — typically <75 µm (200 mesh) for most geochemical analyses — and to homogenize thoroughly before subsampling.

### 1.2 Sieving and classification

Sieving separates particles by size using standard wire-mesh screens. **Wet sieving** uses water to separate fine particles and prevent clogging; **dry sieving** is used for coarse fractions. Particle size distribution analysis (sieving + sedimentation or laser diffraction) characterizes grain size, which is important for sedimentology, soil science, and powder technology. Sieving can also separate different mineral phases if they have different hardness or friability — e.g., separating sand from gravel, or separating heavy minerals from light fractions.

### 1.3 Homogenization and subsampling

After crushing and grinding, the sample must be homogenized to ensure that any subsample is representative. **Riffle splitters** divide samples into representative fractions by passing them through a series of chutes; **rotary dividers** (e.g., Retsch) provide more uniform subsampling. **Coning and quartering** is a manual method for homogenizing and subsampling. The goal is to minimize the "nugget effect" — the problem that a small subsample may not represent the bulk composition if the sample is heterogeneous (e.g., contains nuggets of native gold or sulfide minerals).

### 1.4 Fusion and dissolution

Many analytical techniques require the sample in solution. **Acid digestion** uses strong acids (HCl, HNO3, HF, HClO4, H2SO4) to dissolve silicate minerals and extract elements into solution. **Fusion** melts the sample with a flux (e.g., lithium metaborate, sodium carbonate) to produce a glass bead that is then dissolved in acid — this is the standard method for whole-rock major element analysis by XRF and ICP-OES. **Alkali fusion** uses NaOH or KOH for refractory minerals. **Microwave digestion** uses microwave heating in sealed vessels to accelerate acid digestion and reduce reagent consumption — it is widely used for environmental and trace element analysis.

The choice of dissolution method depends on the elements of interest and the matrix. Some elements are volatile (Hg, As, Se) and require special handling; some minerals resist acid attack (zircon, chromite, cassiterite) and require fusion; some matrices interfere with specific techniques (high salt content interferes with ICP-MS).

### 1.5 Thin sections and polished mounts

For optical microscopy, electron microscopy, and microanalysis, samples are prepared as thin sections (30 µm thick, for transmitted light) or polished mounts (for reflected light and electron microprobe). Thin sections are prepared by sawing, grinding, and polishing a rock slice to standard thickness, then mounting on a glass slide with epoxy. Polished mounts are prepared by embedding fragments in resin, polishing to a mirror finish, and coating with carbon (for electron microprobe) or gold (for SEM).

### 1.6 Special sample types

Different sample types require specialized preparation. **Water samples** are filtered (0.45 µm) and acidified for trace metal analysis; anions are analyzed unacidified to avoid precipitation. **Sediment and soil samples** are air-dried, sieved (<2 mm), and homogenized; total digestion uses HF-HNO3-HClO4 fusion or microwave digestion. **Biological samples** (organic matter, microfossils) require gentle preparation to avoid degradation — freeze-drying, low-temperature ashing, or chemical oxidation for organic matter removal. **Mineral separates** require density separation (heavy liquids, centrifuging) or magnetic separation to isolate specific minerals from rock powders. **Fluid inclusions** require doubly polished thick sections prepared by specialized techniques that preserve the inclusions.

### 1.7 Contamination control

Contamination is a major concern in trace element and isotope analysis. Sources include grinding media, containers, reagents, water, air, and laboratory environment. Clean-room procedures (HEPA-filtered air, acid-washed containers, ultrapure reagents) are required for ultra-trace analysis. Procedural blanks — samples processed identically but without the geological sample — quantify contamination and are essential for quality control.

## 2. Wet chemistry

Wet chemical methods use liquid reagents and manual or automated procedures to determine chemical composition. They are less sensitive than instrumental methods but are simple, inexpensive, and well-established for major element analysis.

### 2.1 Titration

Titration determines the concentration of an analyte by reacting it with a standard solution of known concentration until the reaction is complete (the endpoint). **Acid-base titrations** determine alkalinity and carbonate content; **complexometric titrations** (e.g., EDTA) determine hardness and metal concentrations; **redox titrations** determine Fe2+/Fe3+ ratios and other redox-sensitive species. Titration is used for water analysis, carbonate analysis, and some mineral analyses.

### 2.2 Gravimetry

Gravimetry determines analyte concentration by precipitating the analyte as a solid, filtering, washing, drying, and weighing. **Precipitation gravimetry** is used for sulfate (as BaSO4), chloride (as AgCl), and phosphate (as MgNH4PO4). **Volatilization gravimetry** measures weight loss on heating (e.g., water content, carbonate content). Gravimetry is accurate and simple but slow and labor-intensive; it is largely superseded by instrumental methods for routine analysis but remains important for reference methods and certification of reference materials.

### 2.3 Colorimetry and spectrophotometry

Colorimetry measures the concentration of a colored compound by its absorbance at a specific wavelength. Reagents are added to form a colored complex with the analyte; the intensity of color is proportional to concentration. Colorimetry is used for phosphate, nitrate, silica, and other analytes in water and geological materials. UV-Vis spectrophotometers measure absorbance across the UV-visible spectrum and are used for a wide range of colorimetric assays.

### 2.4 Ion chromatography

Ion chromatography (IC) separates and quantifies ions in solution using ion-exchange columns and conductivity or spectrophotometric detection. IC is used for anion analysis (Cl-, SO4^2-, NO3-) and cation analysis (Na+, K+, Ca2+, Mg2+) in water, soil extracts, and some mineral digests. It is faster and more sensitive than traditional wet chemistry for multi-ion analysis.

## 3. Atomic spectroscopy

Atomic spectroscopy measures the interaction of atoms with electromagnetic radiation to determine elemental composition. Different techniques offer different sensitivities, element ranges, and capabilities.

### 3.1 Atomic absorption spectrometry (AAS)

AAS measures the absorption of light by ground-state atoms in a flame or graphite furnace. A hollow cathode lamp emits light at the characteristic wavelength of the analyte element; the sample is atomized in a flame (air-acetylene or nitrous oxide-acetylene) or graphite furnace; the absorbance is proportional to concentration. AAS is simple, inexpensive, and well-suited for single-element analysis of major and minor elements. It has detection limits in the ppm range for most elements. Graphite furnace AAS (GFAAS) achieves ppb detection for trace elements. AAS cannot measure multiple elements simultaneously and is largely superseded by ICP-OES and ICP-MS for multi-element analysis.

### 3.2 Atomic emission spectrometry (AES)

AES measures the emission of light by excited atoms. The sample is atomized in a flame, arc, or spark, and the emitted light is dispersed by a monochromator and detected. **Flame photometry** is a simple form of AES used for Na, K, and Ca. **Inductively coupled plasma atomic emission spectrometry (ICP-OES or ICP-AES)** uses an argon plasma (~6000–10000 K) to atomize and excite the sample, providing multi-element analysis with detection limits in the ppm to ppb range. ICP-OES is widely used for major and minor element analysis of geological materials after acid digestion.

### 3.3 Inductively coupled plasma mass spectrometry (ICP-MS)

ICP-MS combines ICP atomization with mass spectrometric detection, providing the lowest detection limits (ppt to ppb) and the widest elemental coverage of any routine technique. Ions are extracted from the plasma into a mass spectrometer and separated by mass-to-charge ratio. ICP-MS is the workhorse of trace element geochemistry, capable of measuring most elements from Li to U simultaneously. It also provides isotope ratio measurements (e.g., Nd, Sr, Hf, Pb) with high precision. Interferences — spectral (isobaric), matrix, and instrumental — must be corrected; collision/reaction cells and high-resolution mass spectrometers reduce spectral interferences.

### 3.4 X-ray fluorescence (XRF)

XRF measures the characteristic X-rays emitted by atoms excited by a primary X-ray beam. It is non-destructive, requires minimal sample preparation (pressed pellets or fused beads), and provides rapid multi-element analysis. **Wavelength-dispersive XRF (WD-XRF)** offers high resolution and precision for major elements; **energy-dispersive XRF (ED-XRF)** is faster and portable (handheld XRF for field screening). XRF detection limits are typically ppm to percent for major elements, with trace element detection possible for some elements. XRF is widely used for whole-rock analysis, mineral exploration, and environmental monitoring.

### 3.5 X-ray diffraction (XRD)

XRD identifies crystalline phases by measuring the diffraction pattern produced when X-rays scatter from the periodic atomic structure of crystals. Each mineral has a characteristic diffraction pattern (d-spacings and intensities) that can be matched to reference patterns. XRD is the standard method for mineral identification in rocks, soils, and sediments. **Rietveld refinement** quantifies mineral abundances from XRD patterns. XRD cannot detect amorphous materials or elements in solid solution directly, but it is complementary to chemical analysis.

## 4. Mass spectrometry

Mass spectrometry separates ions by mass-to-charge ratio and measures their abundance. It is the foundation of isotope geochemistry, geochronology, and trace element analysis.

### 4.1 Thermal ionization mass spectrometry (TIMS)

TIMS is the traditional method for high-precision isotope ratio measurements. The sample is loaded onto a filament (typically Re or Ta), heated to ionize the elements, and the ions are accelerated into a magnetic sector mass spectrometer. TIMS provides the highest precision for isotope ratios (e.g., Sr, Nd, Pb, Os) but requires extensive sample preparation (chemical separation, purification) and is labor-intensive. TIMS remains the gold standard for radiogenic isotope geochemistry and geochronology where ultimate precision is required.

### 4.2 Secondary ion mass spectrometry (SIMS)

SIMS uses a focused ion beam to sputter material from a sample surface and analyzes the secondary ions by mass spectrometry. SIMS provides spatially resolved isotope and trace element analysis at micrometer to sub-micrometer scale, making it ideal for analyzing individual mineral grains (e.g., zircons) for geochronology. **LA-ICP-MS** (laser ablation ICP-MS) is a related technique that uses a laser to ablate material into an ICP-MS, providing faster analysis with slightly lower spatial resolution (~10–50 µm). Both SIMS and LA-ICP-MS are used for in-situ geochronology and trace element mapping.

### 4.3 Multi-collector ICP-MS (MC-ICP-MS)

MC-ICP-MS combines ICP ionization with a magnetic sector mass spectrometer and multiple detectors (Faraday cups, ion counters) to measure multiple isotopes simultaneously. It provides high-precision isotope ratio measurements for a wide range of elements (Fe, Zn, Cd, Hg, Tl, U, Th, etc.) and is the standard for non-traditional stable isotope geochemistry and some radiogenic isotope systems. MC-ICP-MS is faster than TIMS and requires less sample preparation but achieves slightly lower precision for some ratios.

### 4.4 Isotope ratio mass spectrometry (IRMS)

IRMS measures stable isotope ratios (e.g., δ13C, δ18O, δ15N, δ34S, δD) with high precision. Samples are converted to gaseous form (CO2 for C, O2 for O, N2 for N, SO2 for S) and introduced into the mass spectrometer. IRMS is the standard for stable isotope geochemistry — paleoclimate reconstruction, food web ecology, groundwater tracing, and mineral exploration. **Gas chromatography-IRMS (GC-IRMS)** and **liquid chromatography-IRMS (LC-IRMS)** separate compounds before isotopic analysis, enabling compound-specific isotope analysis.

### 4.5 Gas chromatography-mass spectrometry (GC-MS)

GC-MS separates volatile organic compounds by gas chromatography and identifies them by mass spectrometry. It is used for organic geochemistry — biomarker analysis (hopanes, steranes), petroleum geochemistry, environmental organic analysis, and forensic applications. **LC-MS** (liquid chromatography-mass spectrometry) analyzes non-volatile and thermally labile compounds; it is used for polar organics, pharmaceuticals, and some biomolecules.

### 4.6 Other mass spectrometric techniques

**Accelerator mass spectrometry (AMS)** measures rare isotopes (e.g., C-14, Be-10) with extreme sensitivity by accelerating ions to MeV energies and using magnetic and electrostatic analyzers to separate isotopes. AMS is the standard for radiocarbon dating and cosmogenic nuclide analysis, requiring only milligram samples. **Time-of-flight mass spectrometry (TOF-MS)** measures ion flight times through a field-free drift tube; it is used for rapid screening and imaging mass spectrometry. **Desorption electrospray ionization (DESI)** and **secondary ion mass spectrometry imaging** provide spatially resolved molecular and elemental maps of sample surfaces.

### 4.7 Elemental vs. isotopic analysis

Mass spectrometry serves two distinct purposes: elemental analysis (measuring total elemental concentrations, as in ICP-MS) and isotopic analysis (measuring isotope ratios, as in TIMS, MC-ICP-MS, IRMS). Elemental analysis requires calibration against concentration standards; isotopic analysis requires correction for instrumental mass fractionation and comparison to international isotope ratio standards. The two approaches have different sample preparation requirements — isotopic analysis often requires chemical separation to eliminate isobaric interferences.

## 5. Thermal analysis

Thermal analysis measures changes in physical properties as a function of temperature. It is used for mineral characterization, phase transitions, thermal stability, and reaction kinetics.

### 5.1 Thermogravimetric analysis (TGA)

TGA measures weight change as a function of temperature. It is used to determine water content, carbonate content (CO2 loss), organic matter content, and thermal decomposition temperatures. TGA is widely used for clay mineral characterization (dehydroxylation temperatures distinguish kaolinite, illite, montmorillonite), carbonate mineral quantification, and thermal stability assessment.

### 5.2 Differential scanning calorimetry (DSC)

DSC measures heat flow into or out of a sample as a function of temperature. It detects phase transitions (melting, crystallization, glass transitions) and measures enthalpy of reactions. DSC is used for mineral phase identification, reaction kinetics, and thermal property characterization.

### 5.3 Differential thermal analysis (DTA)

DTA measures the temperature difference between a sample and a reference as a function of temperature. It detects endothermic and exothermic reactions and phase transitions. DTA is similar to DSC but less quantitative; it is widely used for mineral identification and reaction characterization.

## 6. Microscopy

Microscopy reveals the texture, structure, and composition of geological materials at scales from millimeters to nanometers.

### 6.1 Optical microscopy

Optical microscopy uses visible light to examine thin sections and polished mounts. **Transmitted light microscopy** (through thin sections) identifies minerals by their optical properties — birefringence, extinction angles, pleochroism, relief. **Reflected light microscopy** (on polished mounts) identifies opaque minerals by reflectivity and hardness. Optical microscopy is the foundation of petrography — the description and classification of rocks based on mineralogy and texture.

### 6.2 Scanning electron microscopy (SEM)

SEM uses a focused electron beam to scan the sample surface, producing high-resolution images of surface morphology and, with appropriate detectors, chemical composition. **SEM-EDS** (energy-dispersive spectroscopy) provides elemental analysis at the microscale — it identifies elements by their characteristic X-rays and quantifies composition. SEM-EDS is used for mineral identification, microchemical analysis, and texture characterization. **SEM-BSE** (backscattered electron) imaging shows compositional contrast — heavier elements appear brighter — useful for identifying mineral phases and zoning.

### 6.3 Transmission electron microscopy (TEM)

TEM uses a transmitted electron beam to image thin specimens at atomic resolution. TEM provides structural information at the nanoscale — crystal structure, defects, interfaces — and is used for studying clay minerals, nanoparticles, and fine-grained materials. TEM requires extremely thin specimens (<100 nm) prepared by focused ion beam (FIB) or ultramicrotomy.

### 6.4 Electron microprobe analysis (EPMA)

EPMA (electron probe microanalysis) uses a focused electron beam to excite characteristic X-rays from a polished sample, measuring elemental composition at micrometer scale with high precision. EPMA is the standard for quantitative mineral analysis — it measures major elements in individual mineral grains with precision of ~1% relative. EPMA is widely used for geothermobarometry, mineral classification, and petrogenetic studies.

### 6.5 Confocal microscopy

Confocal laser scanning microscopy uses a focused laser beam and pinhole aperture to image fluorescent or reflective samples at high resolution in three dimensions. It is used for studying fluid inclusions, pore networks, and biological materials in geological samples.

## 7. Spectroscopy

Spectroscopy measures the interaction of matter with electromagnetic radiation across the spectrum — from gamma rays to radio waves.

### 7.1 Fourier-transform infrared spectroscopy (FTIR)

FTIR measures infrared absorption by molecular vibrations, identifying functional groups and mineral phases. It is used for mineral identification (clays, carbonates, sulfates), organic matter characterization, and atmospheric analysis. FTIR is fast, non-destructive, and requires minimal sample preparation.

### 7.2 Raman spectroscopy

Raman spectroscopy measures the inelastic scattering of light by molecular vibrations, providing complementary information to FTIR. It is sensitive to mineral structure, polymorphs, and amorphous materials. Raman is used for mineral identification, phase detection, and high-pressure mineral physics. **Raman imaging** maps mineral distributions at micrometer scale.

### 7.3 Near-infrared and mid-infrared spectroscopy (NIR/MIR)

NIR (0.7–2.5 µm) and MIR (2.5–25 µm) spectroscopy measure overtone and combination vibrations, useful for quantitative analysis of water, organic matter, and mineral OH content. NIR is widely used for soil analysis, agricultural products, and pharmaceutical analysis; MIR is used for polymer and organic analysis. Both are used for rapid, non-destructive screening.

### 7.4 UV-Vis spectroscopy

UV-Vis spectroscopy measures electronic transitions in the 190–800 nm range. It is used for colorimetric assays, metal complex analysis, and organic compound identification. UV-Vis is simple and widely available but less sensitive than fluorescence or mass spectrometry for trace analysis.

### 7.5 Mössbauer spectroscopy

Mössbauer spectroscopy measures the resonant absorption of gamma rays by atomic nuclei, providing information about oxidation state, coordination, and magnetic properties of specific elements (most commonly Fe-57). It is used for iron mineralogy (distinguishing Fe2+ and Fe3+, identifying iron oxides and sulfides), clay mineral characterization, and environmental iron cycling.

### 7.6 Gamma-ray spectrometry

Gamma-ray spectrometry measures gamma rays emitted by radioactive decay of K-40, U-238 series, and Th-232 series. It is used for lithological mapping (distinguishing granite, shale, sandstone), mineral exploration (detecting uranium, thorium, potassium anomalies), environmental monitoring (radioactivity), and well logging (spectral gamma ray for formation evaluation). Field gamma-ray spectrometers (e.g., GR-320, RS-230) are portable and used for outcrop and borehole analysis; laboratory gamma-ray spectrometers provide quantitative analysis of U, Th, K content.

### 7.7 Neutron activation analysis (NAA)

Neutron activation analysis irradiates samples with neutrons in a nuclear reactor, converting stable isotopes to radioactive isotopes that decay with characteristic gamma rays. NAA provides highly sensitive multi-element analysis (detecting elements at ppb levels) and is used for reference materials, geochemical exploration, and forensics. It requires access to a nuclear reactor, limiting its availability.

## 8. Radiometric dating laboratories

Radiometric dating measures the radioactive decay of isotopes to determine the age of rocks, minerals, and materials. Different isotopic systems have different half-lives and applications.

### 8.1 U-Pb geochronology

U-Pb dating uses the decay of U-238 and U-235 to Pb-206 and Pb-207. Zircon is the most common mineral dated because it incorporates U but excludes Pb at crystallization, providing a closed system. U-Pb dating provides the highest precision ages (typically ±0.1–1 Ma for Mesozoic, ±1–10 Ma for Archean) and is the gold standard for igneous and metamorphic rocks. Modern U-Pb dating uses SIMS or LA-ICP-MS for in-situ analysis of individual zircon grains, and TIMS or MC-ICP-MS for bulk analysis with highest precision. **U-Pb discordance** — where U-Pb ages don't agree — indicates Pb loss or inheritance and requires careful interpretation.

### 8.2 Ar-Ar dating

Ar-Ar dating measures the decay of K-40 to Ar-40. It is widely used for volcanic rocks, metamorphic rocks, and Quaternary materials. Ar-Ar dating requires neutron irradiation to convert K-39 to Ar-39 (a proxy for K-40), then measurement of Ar isotopes by mass spectrometry. It provides ages from ~100 ka to ~4 Ga with precision of ~1%. Ar-Ar is particularly useful for dating volcanic ash layers and hydrothermal alteration.

### 8.3 Cosmogenic nuclide dating

Cosmogenic nuclides (e.g., Be-10, Al-26, C-14) are produced by cosmic ray interactions in minerals at Earth's surface. Measuring their concentration provides surface exposure ages — the time since a rock surface was exposed by erosion, faulting, or glaciation. Cosmogenic dating is used for landscape evolution, fault slip rates, and glacial chronology.

### 8.4 Luminescence dating

Luminescence dating measures the accumulation of radiation damage in minerals (quartz, feldspar) since they were last exposed to light or heat. It is used for dating sediments, ceramics, and burnt materials from ~1 ka to ~1 Ma. **Optically stimulated luminescence (OSL)** and **thermoluminescence (TL)** are the main techniques. Luminescence dating is widely used in Quaternary geology and archaeology.

### 8.5 Carbon-14 dating

C-14 dating measures the decay of C-14 in organic materials. It is used for materials <50 ka old, with precision of ~1–5% for Holocene samples. C-14 requires careful sample preparation (removal of contaminants, conversion to CO2 or graphite) and calibration against atmospheric C-14 curves. It is the standard for archaeological and late Quaternary dating.

### 8.6 Other geochronological methods

**Rb-Sr dating** measures the decay of Rb-87 to Sr-87 and is used for whole-rock and mineral isochron dating, particularly for metamorphic and sedimentary rocks. **Sm-Nd dating** uses Sm-147 to Nd-143 and is valuable for mafic and ultramafic rocks and crustal evolution studies. **Lu-Hf dating** uses Lu-176 to Hf-176 and is applied to zircon and garnet for crust-mantle differentiation studies. **Re-Os dating** uses Re-187 to Os-187 and is particularly useful for sulfide minerals and mantle studies. **K-Ar dating** (predecessor to Ar-Ar) is still used for rapid age screening. Each system has different closure temperatures, half-lives, and susceptibilities to disturbance — the choice depends on the rock type, age range, and geological question.

## 9. Quality assurance and quality control

QA/QC is essential for all laboratory analysis. Without it, analytical results are meaningless — there is no way to know if the data are accurate, precise, or fit for purpose.

### 9.1 Blanks and duplicates

**Procedural blanks** (or method blanks) are samples processed identically to real samples but without the analyte; they detect contamination and establish the detection limit. **Field blanks** are collected in the field to detect contamination during sampling. **Duplicate samples** are analyzed independently to assess precision — the agreement between duplicates indicates analytical reproducibility. **Reference materials** (certified reference materials, CRMs) are well-characterized materials with known concentrations; analyzing them validates accuracy.

### 9.2 Calibration and standards

Analytical instruments must be calibrated with certified standards traceable to SI units. **Calibration standards** establish the relationship between instrument response and concentration; **matrix-matched standards** account for matrix effects. **Internal standards** (added to samples and standards) correct for instrumental drift and matrix effects in ICP-MS and ICP-OES.

### 9.3 Detection limits

**Limit of detection (LOD)** is the lowest concentration that can be detected with reasonable confidence (typically 3σ above blank). **Limit of quantification (LOQ)** is the lowest concentration that can be quantified with acceptable precision (typically 10σ above blank). Reporting values below LOD as "not detected" or "<LOD" is standard practice; values between LOD and LOQ are semi-quantitative.

### 9.4 Uncertainty budgets

Measurement uncertainty is the quantitative estimate of the doubt associated with a measurement result. It includes contributions from sampling, sample preparation, calibration, instrument precision, and matrix effects. Uncertainty budgets document all sources of uncertainty and their magnitudes, enabling assessment of whether results are fit for purpose. Reporting results without uncertainty is incomplete — the uncertainty is as important as the value.

### 9.5 Proficiency testing

Proficiency testing (PT) involves analyzing blind samples distributed by an external provider to assess laboratory performance. PT is essential for accreditation and for demonstrating that results are comparable across laboratories. Laboratories should participate in PT programs relevant to their analytical scope and investigate any failures.

### 9.6 Method validation

Method validation demonstrates that an analytical method is fit for its intended purpose. It includes: **specificity** (does the method measure only the analyte?), **linearity** (is response linear over the working range?), **accuracy** (does it measure the true value?), **precision** (is it reproducible?), **detection limit** (what is the lowest detectable concentration?), and **robustness** (is it affected by small changes in conditions?). Validation is required for new methods and for methods used in regulatory or legal contexts.

### 9.7 Interlaboratory comparison

Interlaboratory comparison (ILC) involves multiple laboratories analyzing the same samples to assess agreement. ILC is used for method development, quality assurance, and resolving discrepancies. Results are typically expressed as z-scores (how many standard deviations from the consensus value) — |z| < 2 is acceptable, |z| > 3 is a failure. ILC is essential for demonstrating that analytical results are comparable across laboratories and for identifying systematic biases.

## 10. Chain of custody and sample management

Chain of custody documents the complete history of a sample from collection to analysis to disposal. It includes: sample identification, collection date and location, collector name, storage conditions, transfers between custodians, analysis dates and methods, and disposal. Chain of custody is essential for legal defensibility (environmental litigation, forensic analysis) and for ensuring sample integrity (preventing contamination, mix-ups, or tampering).

Sample management includes: unique sample identification (barcodes or RFID), secure storage (temperature control, protection from contamination), inventory tracking (LIMS — laboratory information management systems), and retention policies (how long to keep samples and data). Proper sample management prevents the most common source of analytical error — sample mix-ups.

### 10.1 Sample storage

Sample storage conditions must preserve sample integrity. **Room temperature** storage is suitable for most dry rock samples; **refrigeration** (4 °C) is required for water samples and biological materials; **freezing** (−20 °C or −80 °C) is required for volatile organics and some biological samples; **desiccation** prevents microbial degradation and hydration changes; **inert atmosphere** (N2 or Ar) prevents oxidation of reduced samples. Storage containers must be chemically compatible with the sample — glass for most analyses, plastic for HF-containing samples (glass dissolves), and acid-washed containers for trace element work.

### 10.2 Sample retention and disposal

Samples should be retained for a period sufficient to allow reanalysis if questions arise — typically 5–10 years for research samples, longer for reference materials and legal samples. Retention requires space, inventory management, and sometimes specialized storage (e.g., frozen, dark, inert). Disposal must follow regulations for hazardous materials (radioactive, chemical, biological) and should be documented.

## 11. Laboratory safety

Laboratory safety is a legal and ethical requirement. Earth science laboratories handle hazardous materials: strong acids (HCl, HF, HNO3, HClO4), bases (NaOH, KOH), organic solvents, heavy metals, radioactive materials, and compressed gases. Key safety practices include:

- **Personal protective equipment (PPE)**: safety glasses, gloves, lab coats, and respiratory protection as needed.
- **Chemical hygiene plan**: procedures for handling, storage, disposal, and emergency response.
- **Fume hoods**: use for volatile or hazardous operations.
- **HF safety**: hydrofluoric acid is particularly dangerous — it penetrates skin and causes deep tissue damage; it requires special handling, calcium gluconate gel, and immediate medical attention.
- **Radioactive materials**: geochronology labs handle U, Th, and other radioactive materials; they require licensing, monitoring, and specialized procedures.
- **Waste management**: proper disposal of hazardous waste according to regulations.
- **Training**: all personnel must be trained in safety procedures before working with hazardous materials.
- **Emergency equipment**: eyewash stations, safety showers, fire extinguishers, spill kits, and first aid kits must be accessible.
- **Housekeeping**: clean work areas prevent accidents and contamination; chemicals should be returned to storage immediately after use.
- **Documentation**: safety data sheets (SDS) must be available for all chemicals; incident reports should be filed for any accidents or near-misses.

## 12. Data management

Laboratory data are the foundation of scientific research. Proper data management includes: raw data preservation (instrument files, chromatograms, spectra), metadata documentation (sample IDs, analysis conditions, instrument parameters), data quality flags (LOD, uncertainty, QC results), and long-term archiving (repository deposition, DOI assignment). Data should be stored in open, non-proprietary formats where possible and made available according to funder and journal policies. **Laboratory information management systems (LIMS)** automate sample tracking, data entry, and reporting, reducing errors and improving efficiency.

## 13. Open questions

- How can machine learning and automation reduce sample preparation time and cost while maintaining analytical quality?
- What is the optimal balance between analytical precision and cost for different applications (exploration vs. research vs. regulatory)?
- Can portable and field-deployable analytical instruments (handheld XRF, portable Raman, field ICP-MS) replace laboratory analysis for some applications, and what are the trade-offs?
- How can interlaboratory comparison and proficiency testing be improved for emerging analytical techniques (e.g., novel isotope systems, nanoscale analysis)?
- What are the best practices for data management and sharing in an era of big data and open science?
- How can laboratory safety be improved for emerging hazards (nanomaterials, novel reagents, automated systems)?

## 14. Further reading

- Potts, P. J., et al. (2005). *Arsenic, Antimony and Bismuth: Their Speciation and Behaviour in the Environment*. Royal Society of Chemistry. (Trace element speciation.)
- Jarvis, K. E., et al. (1992). *Chemical Analysis of Environmental Materials*. Blackie Academic. (Comprehensive analytical methods reference.)
- Croudace, I. W., & Rothwell, R. G. (eds.) (2015). *Analytical Methods for Archaeologists*. Wiley. (Archaeological analytical methods.)
- Hoefs, J. (2018). *Stable Isotope Geochemistry*. Springer. (Stable isotope methods.)
- Faure, G., & Mensing, T. M. (2005). *Isotopes: Principles and Applications*. Wiley. (Isotope geochemistry fundamentals.)
- Dickin, A. P. (2018). *Radiogenic Isotope Geology*. Cambridge University Press. (Radiogenic isotope methods.)
- White, W. M. (2013). *Geochemistry*. Wiley-Blackwell. (Geochemical methods and applications.)
- Markowicz, A. A. (1993). *Quality Assurance Handbook for Environmental Laboratories*. Noyes Publications. (QA/QC fundamentals.)
- BIPM/IEC/IFAL. *International Vocabulary of Metrology (VIM)*. (Measurement uncertainty terminology.)
- ISO/IEC 17025. *General requirements for the competence of testing and calibration laboratories*. (Accreditation standard.)
