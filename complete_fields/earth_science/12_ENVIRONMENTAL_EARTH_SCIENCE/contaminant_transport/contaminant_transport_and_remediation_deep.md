---
id: env-contaminant-transport-remediation
title: Contaminant Transport and Remediation — A Deep Treatise
subcategory: Environmental Earth Science
subcategory_detail: Contaminant Hydrogeology and Remediation
authoring_agent: AG-W3D
date: 2026-11-24
status: first_pass
word_count: ~5100
corpus_id: earth_science
corpus_path: complete_fields/earth_science/12_ENVIRONMENTAL_EARTH_SCIENCE/contaminant_transport/contaminant_transport_and_remediation_deep.md
document_type: document
last_reviewed: 2026-11-24
---

# Contaminant Transport and Remediation: A Deep Treatise






## 1. Introduction

The release of hazardous substances into the environment — through spills, leaks, industrial discharge, agricultural runoff, and atmospheric deposition — initiates a complex cascade of physical, chemical, and biological processes that determine the fate of the contaminant, its transport through soil, water, and air, and ultimately its exposure to humans and ecosystems. Understanding these processes is the foundation of environmental risk assessment, and manipulating them is the foundation of remediation engineering.

This treatise develops contaminant hydrogeology and remediation as a unified discipline: the fate-and-transport processes that move contaminants through porous media, the behavior of non-aqueous phase liquids (NAPLs) that dominate many of the most persistent contamination problems, the architecture of contaminant plumes, the processes of natural attenuation, the engineered remedies that accelerate cleanup, the logic of combined remedies, the long-term stewardship of sites that cannot be fully cleaned, the case studies that have shaped the field, and the emerging contaminants that challenge current frameworks.

## 2. Fate and Transport Processes

### 2.1 Advection

Advection is the transport of dissolved contaminant by the bulk flow of groundwater. The advective flux of a dissolved species is:

  J_adv = v · C

where v is the average linear groundwater velocity (Darcy flux divided by effective porosity) and C is the dissolved concentration. Advection is the dominant transport mechanism for dissolved contaminants in most aquifers; it moves the contaminant at the same average speed as the water, though individual molecules may move faster or slower depending on their position within the pore space. In fractured rock and karst, advection through preferential pathways can be orders of magnitude faster than the matrix average.

### 2.2 Hydrodynamic dispersion

Hydrodynamic dispersion is the spreading of a contaminant plume beyond what pure advection would predict. It has two components: **mechanical dispersion** (or hydrodynamic dispersion proper), caused by velocity variations within the pore space — different flow paths have different lengths and velocities — and **molecular diffusion**, the random thermal motion of dissolved molecules. The combined effect is represented by the dispersion tensor D:

  D = D_m · I + α_L · v (longitudinal) and D_T · v (transverse)

where α_L is longitudinal dispersivity, α_T is transverse dispersivity, and D_m is the molecular diffusion coefficient. Longitudinal dispersivity typically ranges from ~ 0.01 m at laboratory scale to ~ 10–100 m at field scale; transverse dispersivity is typically 5–10 times smaller. Dispersion is scale-dependent — the same aquifer shows different effective dispersivity at different scales — which makes it one of the most uncertain parameters in contaminant transport modeling.

### 2.3 Molecular diffusion

Molecular diffusion is the movement of dissolved molecules from regions of high concentration to low concentration, driven by random thermal motion. The diffusive flux is given by Fick's law:

  J_diff = −D_m · ∇C

Molecular diffusion operates even when groundwater is not flowing — it is the mechanism by which contaminants migrate into low-permeability zones (clay lenses, rock matrix) and back out again. This **matrix diffusion** is a critical process in fractured rock aquifers: contaminants diffuse into the rock matrix during high-flow periods and diffuse back out during low-flow periods, creating a long-term secondary source that can sustain a plume for decades after the primary source is removed. Matrix diffusion is a major reason that "pump-and-treat" systems often show slow decline in concentrations — the matrix acts as a reservoir that slowly releases contaminants back into the flowing groundwater.

### 2.4 Sorption and desorption

Sorption is the attachment of dissolved contaminants to solid surfaces — organic carbon in soil, clay minerals, metal oxides, and other sorbents. It retards contaminant transport relative to the groundwater velocity. The retardation factor R is:

  R = 1 + ρ_b · K_d / n

where ρ_b is bulk density, K_d is the distribution coefficient (L³/M), and n is porosity. For many organic contaminants, K_d is related to the organic carbon partition coefficient K_oc:

  K_d = K_oc · f_oc

where f_oc is the fraction of organic carbon in the solid. Hydrophobic organic compounds — PCBs, dioxins, many pesticides — have high K_oc values and are strongly sorbed, migrating slowly through soil. Ionizable compounds — including many pharmaceuticals and PFAS — have K_d values that depend on pH because their speciation changes with pH.

Sorption is often modeled as **linear equilibrium sorption** (instantaneous, reversible) or **nonlinear sorption** (Freundlich or Langmuir isotherms, accounting for saturation and competitive sorption). **Desorption** — the release of sorbed contaminant back into solution — is often slower than sorption, creating hysteresis. **Sorption-desorption kinetics** matter for contaminants that are transported over timescales comparable to the kinetics.

### 2.5 Biodegradation and biotransformation

Biodegradation is the transformation of contaminants by microorganisms — bacteria, archaea, and fungi — under aerobic or anaerobic conditions. It is the principal natural attenuation mechanism for many organic contaminants. Biodegradation rates depend on the contaminant's chemical structure, the availability of electron acceptors (oxygen, nitrate, iron, sulfate, methanogenesis), nutrient availability (nitrogen, phosphorus), and microbial community structure.

**Reductive dechlorination** is the dominant biodegradation pathway for chlorinated solvents (TCE, PCE, carbon tetrachloride). It proceeds sequentially: PCE → TCE → cis-DCE → VC → ethene. Each step requires specific dechlorinating bacteria (e.g., *Dehalococcoides* spp.) and appropriate geochemical conditions. Incomplete dechlorination can accumulate toxic daughter products — cis-DCE and VC are more toxic than their parent compounds.

**Aerobic biodegradation** is faster than anaerobic but requires oxygen. **Cometabolic biodegradation** occurs when microbes transform a contaminant incidentally while metabolizing another substrate. **Abiotic transformation** — chemical reactions with mineral surfaces, dissolved minerals, or other chemicals — can also degrade contaminants: TCE can be degraded by Fe(II)-bearing minerals, and nitroaromatic explosives can be reduced by Fe(II) and sulfide minerals.

### 2.6 Volatilization and dissolution

**Volatilization** is the transfer of contaminants from water or soil to the gas phase. It applies to volatile organic compounds (VOCs) and to NAPL components. Henry's law describes the equilibrium partitioning:

  C_air = H · C_water

where H is the Henry's law constant. Volatilization is important for shallow groundwater (where the water table is close to the surface), for soil vapor intrusion into buildings, and for NAPL evaporation. **Dissolution** is the transfer of contaminants from the NAPL phase to the aqueous phase — the process that creates dissolved-phase plumes from NAPL sources.

### 2.7 The advection-dispersion-reaction equation

All these processes are integrated in the advection-dispersion-reaction equation:

  ∂C/∂t = ∇·(D·∇C) − ∇·(v·C) − λ·C + sources/sinks

where λ is the first-order decay rate for biodegradation, volatilization, or other transformations. This equation, solved numerically in models like MODFLOW-MT3DMS, RT3D, and PHT3D, is the standard framework for contaminant transport prediction. Its limitations — reliance on continuum assumptions, difficulty representing preferential flow, uncertainty in dispersion — are discussed below.

### 2.8 Sorption kinetics and NAPL–water partitioning

Equilibrium sorption assumes instantaneous, reversible attachment. In reality, sorption is often **kinetic** — it takes time for dissolved molecules to diffuse into intra-aggregate pores, organic matter, and mineral interlayers, and to desorb back out. Kinetic sorption models (first-order, two-site, diffusion-limited) are needed for contaminants with slow desorption — high-molecular-weight organics, aged PAHs, and some pesticides — because their release from soil can sustain low-level dissolved concentrations for decades after the source is gone. This **desorption-limited release** is one of the reasons plumes persist longer than simple equilibrium models predict.

For NAPL-impacted sites, the dissolved-phase concentration at equilibrium is controlled by **Raoult's law** — each NAPL component partitions into water in proportion to its mole fraction in the NAPL and its aqueous solubility. For chlorinated solvents, the aqueous solubility of TCE (~ 1,100 mg/L) and PCE (~ 150 mg/L) sets the maximum dissolved concentration near the source. As the NAPL composition changes (more soluble components dissolve preferentially), the dissolved plume chemistry evolves over time — a process called **source weathering** or **fractionation**.

### 2.9 Transport in fractured rock and heterogeneous media

In fractured rock and heterogeneous sediments, transport is dominated by **preferential flow** — rapid movement through fractures, conduits, and coarse layers — superimposed on slow diffusion into the matrix. This produces **dual-porosity** or **multiple-porosity** behavior: the mobile phase (fractures) transports contaminants rapidly, while the immobile phase (matrix) stores contaminants that diffuse in and out over long timescales. The result is **tailing** — the prolonged low-concentration tail of the breakthrough curve — and **matrix back-diffusion** — the slow release of stored contaminants after the source is removed. These processes are critical for DNAPL sites in fractured rock and for understanding why pump-and-treat systems often show slow concentration decline.

### 2.10 Site characterization and investigation

Effective remediation begins with thorough site characterization. The investigation typically follows a phased approach: **Phase I** (preliminary assessment, historical records, site reconnaissance), **Phase II** (soil and groundwater sampling), and **Phase III** (detailed characterization for remedy design). Key elements include:

- **Historical research:** Identifying past uses, chemical storage, spills, and waste disposal practices.
- **Geological and hydrogeological characterization:** Mapping stratigraphy, aquifer properties, groundwater flow direction, and recharge/discharge zones.
- **Soil and groundwater sampling:** Defining the extent of contamination, NAPL presence, and contaminant distribution in three dimensions.
- **Geophysical methods:** Ground-penetrating radar (GPR), electrical resistivity, seismic refraction, and electromagnetic methods for mapping subsurface features and contaminant plumes.
- **LNAPL/DNAPL detection:** LIF (laser-induced fluorescence), UVOST, and dye testing for DNAPL; interface probe measurements for LNAPL thickness.
- **Microbial characterization:** 16S rRNA sequencing, functional gene analysis, and microcosm studies for assessing biodegradation potential.
- **Isotope analysis:** Stable isotope analysis of contaminants (e.g., carbon isotope fractionation for chlorinated solvents) to distinguish degradation from dilution.

Site characterization is often the most expensive and time-consuming phase of remediation — and the most critical. Inadequate characterization is the leading cause of remedy failure; the "checklist" approach of drilling a few monitoring wells often misses the complexity of DNAPL distribution, preferential flow paths, and source zone heterogeneity.

## 3. Non-Aqueous Phase Liquid Behavior

### 3.1 NAPL types and properties

Non-aqueous phase liquids (NAPLs) are organic liquids that are immiscible with water. They are classified by density:

- **Light NAPL (LNAPL):** Less dense than water — gasoline, diesel, fuel oil, many petroleum hydrocarbons. LNAPLs float on the water table.
- **Dense NAPL (DNAPL):** Denser than water — chlorinated solvents (PCE, TCE), creosote, coal tar, many industrial chemicals. DNAPLs sink through the aquifer.
- **Interfacial tension (IFT) reducers** and other complex NAPLs have intermediate densities or form stable emulsions.

Key NAPL properties include density, viscosity, interfacial tension with water, solubility, vapor pressure, and biodegradability. These properties determine how the NAPL moves through the subsurface.

### 3.2 NAPL migration and entrapment

When a NAPL is released into the subsurface, it moves through the vadose zone under gravity and capillary forces. In the vadose zone, LNAPL migrates downward until it reaches the water table, where it spreads laterally as a **smear zone** — a zone of residual saturation above the water table where capillary forces trap NAPL in pore spaces. DNAPL continues migrating downward through the saturated zone until it reaches a low-permeability layer or the bottom of the aquifer, where it pools.

As NAPL migrates, it leaves behind a **residual saturation** — the fraction of pore space occupied by trapped NAPL blobs and ganglia. Residual saturation is typically 5–20% of pore volume and represents the bulk of the NAPL mass at many sites. Residual NAPL dissolves slowly into groundwater, creating a persistent dissolved-phase plume even after the mobile NAPL source is removed.

### 3.3 DNAPL behavior and source zones

DNAPL migration is controlled by density-driven flow, capillary entry pressure, and heterogeneity. DNAPL preferentially enters the most permeable pathways — fractures, coarse sand layers, and conduits — and is retarded by capillary forces in finer-grained material. DNAPL can migrate to great depths, pooling on low-permeability layers and spreading laterally as a thin film. DNAPL source zones can persist for decades to centuries, slowly dissolving into groundwater.

**DNAPL architecture** includes: the **source zone** (where mobile DNAPL pools or migrates), the **smear zone** (where residual DNAPL is trapped), the **dissolved plume** (where dissolved contaminants migrate downgradient), and the **transition zone** where DNAPL is actively dissolving. The geometry of DNAPL distribution is highly heterogeneous and difficult to characterize.

### 3.4 LNAPL behavior and source zones

LNAPL migrates downward through the vadose zone and pools on the water table, forming a **floating lens** or **smear zone**. The thickness of the LNAPL lens is controlled by the product of LNAPL volume and the capillary properties of the soil. LNAPL dissolves into the underlying groundwater, creating a dissolved-phase plume. LNAPL can also volatilize into the vadose zone, creating a soil-gas plume that can lead to vapor intrusion into buildings.

## 4. Plume Architecture

### 4.1 Source zone vs. plume

A contaminant plume has two distinct components: the **source zone**, where the contaminant is present at high concentration (as NAPL, sorbed mass, or concentrated dissolved phase), and the **plume**, the downgradient region where dissolved contaminants have migrated at lower concentrations. The source zone is typically small but high-concentration; the plume is larger but lower-concentration. Distinguishing them is critical for remediation: the source zone controls the long-term mass flux to the plume, and treating the plume without treating the source is futile.

### 4.2 Plume geometry and heterogeneity

Plume geometry is controlled by the interplay of advection, dispersion, sorption, and heterogeneity. In homogeneous aquifers, plumes are elongated ellipses aligned with groundwater flow; longitudinal dispersion spreads the plume along the flow direction, while transverse dispersion spreads it perpendicular. In heterogeneous aquifers, plumes are irregular, branching around low-permeability zones and concentrating in high-permeability channels. **Preferential flow paths** — fractures, conduits, and coarse layers — can carry contaminants much faster than the average velocity, producing long, narrow plume "fingers."

### 4.3 Transient vs. steady-state plumes

Plumes are transient — they grow, shrink, and shift as source strength changes, groundwater flow changes, and remediation proceeds. A newly released contaminant forms a growing plume; a source that is removed produces a plume that shrinks as the dissolved mass is flushed or degraded. At steady state — rare in practice — the plume is stable because source mass flux equals removal by advection, dispersion, sorption, and degradation. Most plumes are in a state of slow decline even without active remediation, but the timescales are long — decades to centuries.

## 5. Natural Attenuation

### 5.1 Monitored natural attenuation (MNA)

Natural attenuation is the suite of physical, chemical, and biological processes that reduce contaminant mass without engineered intervention. It includes advection and dispersion (which dilute and spread the plume), sorption (which retards and stores contaminants), biodegradation (which transforms them), volatilization (for VOCs), and dissolution (for NAPL sources). **Monitored natural attenuation (MNA)** is the practice of documenting these processes through monitoring to demonstrate that natural processes are sufficient to protect receptors within an acceptable timeframe.

MNA is most applicable to dissolved-phase plumes of biodegradable contaminants (e.g., petroleum hydrocarbons, some chlorinated solvents) in aquifers where the plume is not migrating toward receptors. It is less applicable to DNAPL source zones (which persist for decades) and to contaminants that are not biodegradable (e.g., metals, PFAS, some pesticides).

### 5.2 Lines of evidence for MNA

MNA is evaluated using **lines of evidence**: (1) site-specific geochemical data showing electron acceptor depletion and daughter product formation consistent with biodegradation; (2) laboratory microcosm studies demonstrating biodegradation potential; (3) field evidence of contaminant mass loss exceeding what dilution alone can explain; (4) modeling predictions of plume behavior. The EPA's MNA guidance (1999) and subsequent updates provide a framework for evaluating these lines of evidence.

### 5.3 Biodegradation pathways in detail

**Aerobic respiration** is the fastest biodegradation pathway, consuming dissolved oxygen. It dominates in shallow, oxygenated aquifers and degrades petroleum hydrocarbons, BTEX compounds, and many pesticides. **Denitrification** uses nitrate as an electron acceptor and is important where nitrate is present. **Iron and manganese reduction** uses Fe(III) and Mn(IV) oxides, which are abundant in many aquifers. **Sulfate reduction** uses sulfate and produces sulfide, which can precipitate metals. **Methanogenesis** is the last resort, using CO₂ or acetate as an electron acceptor; it is common in anaerobic DNAPL source zones and is essential for complete dechlorination of PCE and TCE to ethene.

**Cometabolism** — transformation of a contaminant by enzymes produced for another substrate — is important for chlorinated solvents and some pesticides. **Abiotic degradation** by mineral surfaces and dissolved minerals provides an additional pathway, particularly for chlorinated solvents in the presence of Fe(II), sulfide, or zerovalent iron.

### 5.4 Enhanced attenuation vs. enhanced remediation

It is important to distinguish **enhanced attenuation** — accelerating natural attenuation processes through biostimulation or bioaugmentation — from **active remediation** — engineered processes that physically remove or destroy contaminants. Enhanced attenuation is a form of active intervention that works with natural processes; it requires monitoring to confirm effectiveness. **Enhanced remediation** — such as ISCO, ISCR, thermal desorption, or excavation — actively treats the contaminant mass. The choice between them depends on contaminant type, site conditions, cost, timeframe, and regulatory requirements.

### 5.5 Natural attenuation of metals and radionuclides

Natural attenuation is not limited to organic contaminants. **Metals** can be attenuated by sorption to soil and sediment, precipitation as insoluble minerals (e.g., sulfides, carbonates), and redox transformations (e.g., Cr(VI) reduction to Cr(III)). **Radionuclides** — including uranium, technetium-99, and strontium-90 — are attenuated by sorption, precipitation, and radioactive decay. The U.S. DOE has extensively studied natural attenuation of radionuclides at sites like the Savannah River Site and the Nevada Test Site, where geochemical processes (sorption to zeolites, precipitation of uranyl minerals, reduction of Tc(VII) to Tc(IV)) have immobilized contaminants for decades.

## 6. Enhanced Attenuation and Active Remediation

### 6.1 Enhanced bioremediation

**Biostimulation** adds nutrients (nitrogen, phosphorus) or electron acceptors (oxygen, nitrate, sulfate) to stimulate indigenous microorganisms. **Bioaugmentation** adds specific microbial cultures (e.g., *Dehalococcoides* for chlorinated solvent dechlorination) to sites where the native community lacks the required organisms. **Enhanced reductive dechlorination (ERD)** is a specific form of bioaugmentation for chlorinated solvents, typically using emulsified vegetable oil or lactate as a carbon source to drive reductive dechlorination.

### 6.2 Physical and chemical remediation

**Pump-and-treat (P&T)** extracts contaminated groundwater, treats it above ground (air stripping, activated carbon, chemical oxidation), and reinjects or discharges it. P&T was the dominant remediation technology in the 1980s–1990s but has fallen out of favor because of high costs, long timeframes (often decades), and poor performance at sites with DNAPL or low-permeability zones. **Air sparging** injects air into the saturated zone to volatilize VOCs and provide oxygen for aerobic biodegradation; it is effective for shallow, permeable aquifers with VOCs. **Soil vapor extraction (SVE)** extracts contaminated soil gas from the vadose zone; it is effective for VOCs in unsaturated soil. **In situ chemical oxidation (ISCO)** injects oxidants — hydrogen peroxide, permanganate, persulfate — to chemically destroy organic contaminants. **In situ chemical reduction (ISCR)** injects reductants — zero-valent iron, sulfide, or organic compounds — to reduce chlorinated solvents and metals. **Thermal desorption** (in situ thermal remediation, IST) heats the subsurface to vaporize and extract contaminants; it is effective for DNAPL and recalcitrant compounds but expensive. **Electrokinetic remediation** applies an electric field to move charged contaminants and water through low-permeability soils; it is effective for clays and fine-grained sediments. **Permeable reactive barriers (PRBs)** are trenches filled with reactive media — zero-valent iron, activated carbon, limestone — that intercept and treat contaminant plumes. **Permeable sorptive barriers (PSBs)** are similar but use sorbents rather than reactive media. **Phytoremediation** uses plants to extract, degrade, or stabilize contaminants; it is applicable to shallow contamination and metals. **Nanoremediation** uses engineered nanoparticles — zero-valent iron nanoparticles, carbon nanotubes — for in situ treatment; it is an emerging technology with promise but also with concerns about nanoparticle transport and long-term fate.

### 6.3 Combined remedies

Modern remediation increasingly uses **combined remedies** — sequences or combinations of technologies that address different aspects of the problem. A typical approach: **source zone treatment** (ISCO, thermal, or excavation) to remove the primary mass, followed by **plume management** (MNA, biostimulation, or PRB) to address the residual dissolved plume. **LNAPL recovery** (multi-phase extraction, dual-phase extraction) addresses LNAPL sources. **DNAPL source zone treatment** is the most challenging — options include excavation, thermal desorption, ISCO, ISCR, and enhanced dissolution followed by P&T.

### 6.4 Remedy selection and the role of models

Remedy selection is a structured decision process that considers contaminant type and mass, hydrogeology, receptor exposure, cost, timeframe, regulatory requirements, and community acceptance. Numerical models (MODFLOW-MT3DMS, PHT3D, TOUGHREACT) are used to predict contaminant transport and evaluate remedy performance, but model uncertainty — particularly in dispersion, heterogeneity, and degradation rates — means that models inform rather than dictate decisions. **Adaptive site management** — adjusting the remedy based on monitoring results — is increasingly recognized as essential for complex sites.

### 6.5 Monitoring and performance assessment

Remediation effectiveness is assessed through long-term monitoring: groundwater sampling for contaminant concentrations, geochemical parameters (pH, ORP, dissolved oxygen, nitrate, iron, sulfate), and performance metrics (mass flux reduction, plume shrinkage, concentration trends). **Mass flux** — the rate of contaminant mass discharge across a control plane — is often a better performance metric than concentration alone because it accounts for plume geometry and velocity. **Statistical analysis** — including trend analysis, confidence intervals, and spatial statistics — is used to determine whether observed concentration declines are statistically significant and whether they are consistent with remediation processes.

**Adaptive management** — adjusting the remedy based on monitoring results — is increasingly recognized as essential. The remedy may be modified (e.g., injection points relocated, reagent concentrations adjusted, treatment duration extended) as new data reveal the subsurface architecture. **Long-term monitoring** after remedy completion confirms that concentrations remain below regulatory thresholds and that no rebound occurs.

### 6.6 Costs and cost-benefit analysis

Remediation costs vary enormously — from tens of thousands of dollars for small soil removals to billions of dollars for large DOE complex sites. Costs include investigation, remedy design, construction, operation and maintenance, monitoring, and long-term stewardship. **Life-cycle cost analysis** — evaluating the total cost over the remedy's lifetime — is essential for comparing alternatives. **Cost-benefit analysis** weighs remediation costs against the benefits of risk reduction and the costs of leaving contamination in place. The **Superfund** program uses a risk-based approach that considers cost in remedy selection, though cost cannot override protectiveness.

## 7. Long-Term Stewardship

Many contaminated sites cannot be fully cleaned within reasonable timeframes or budgets. **Long-term stewardship** — the ongoing management of residual contamination — is required to protect human health and the environment. It includes institutional controls (land use restrictions, deed restrictions), engineering controls (cap, barrier, treatment system), monitoring (groundwater, soil gas, surface water), and periodic review. The key challenge is ensuring that stewardship obligations are maintained over decades to centuries, often beyond the lifetime of the responsible party — a problem of **intergenerational equity** and institutional persistence.

Long-term stewardship is particularly important for: DNAPL source zones that will persist for decades; low-permeability zones that will slowly release contaminants; PFAS and other emerging contaminants that are not currently treatable; and radionuclide contamination that persists for millennia.

## 8. Case Studies

### 8.1 Chlorinated solvent sites

Chlorinated solvent contamination — primarily TCE and PCE — is the most common and persistent groundwater contamination problem in the industrialized world. Thousands of sites have been remediated using a combination of excavation, P&T, ISCO, ISCR, ERD, and MNA. Notable sites include the **Rockville, Maryland** TCE plume (one of the first major TCE sites, remediated using P&T and monitored natural attenuation), the **Camp Lejeune, North Carolina** TCE/PCE contamination (a large-scale, decades-long cleanup involving multiple aquifers), and the **McClellan Air Force Base, California** TCE plume (a large DNAPL source zone treated with ISCO and thermal desorption).

### 8.2 DOE sites: Hanford, Savannah River, Paducah, ORNL

The U.S. Department of Energy's nuclear weapons complex sites have extensive groundwater contamination from a combination of radionuclides and hazardous chemicals. **Hanford** (Washington State) has a massive groundwater contaminant plume of uranium, technetium-99, nitrate, and chromium from plutonium production; remediation includes pump-and-treat, in situ bioremediation, and monitored natural attenuation. **Savannah River Site** (South Carolina) has contamination from nuclear fuel reprocessing — tritium, strontium-90, cesium-137, and chlorinated solvents — and uses a combination of extraction, treatment, and institutional controls. **Paducah** (Kentucky) has contamination from uranium enrichment — uranium, technetium-99, and trichloroethylene — and uses pump-and-treat and in situ bioremediation. **Oak Ridge National Laboratory** (Tennessee) has contamination from nuclear research — mercury, uranium, and chlorinated solvents — and uses a combination of excavation, treatment, and monitored natural attenuation. These sites illustrate the challenges of mixed radionuclide-chemical contamination, the long timescales of radioactive decay, and the difficulty of achieving drinking-water standards in complex hydrogeologic settings.

### 8.3 Koppers/Coke sites

Former coke and gas manufacturing sites — such as the **Koppers Company** sites in the U.S. and Europe — have widespread contamination from coal tar, benzene, toluene, ethylbenzene, and xylenes (BTEX), polycyclic aromatic hydrocarbons (PAHs), and cyanides. These sites are typically contaminated with both LNAPL (coal tar) and DNAPL (creosote, coal tar distillates) and require extensive excavation, treatment, and long-term monitoring.

## 9. Emerging Contaminants

### 9.1 PFAS

Per- and polyfluoroalkyl substances (PFAS) are a class of > 4,000 synthetic chemicals used in firefighting foams, non-stick coatings, waterproofing, and industrial processes. They are extremely persistent (half-lives of decades to centuries), highly mobile in groundwater, and toxic at low concentrations. PFAS contamination has been found at thousands of sites worldwide, particularly near airports, military bases, and industrial facilities. Remediation is extremely challenging: PFAS are not biodegradable under ambient conditions, sorb weakly to soil (except for long-chain PFAS), and are difficult to destroy. Emerging technologies include granular activated carbon, ion exchange resins, high-pressure membranes, and destructive technologies (supercritical water oxidation, plasma arc). The regulatory framework is rapidly evolving, with the U.S. EPA establishing health advisories and maximum contaminant levels for PFOA and PFOS.

### 9.2 1,4-Dioxane

1,4-Dioxane is a cyclic ether used as a solvent and as a stabilizer in chlorinated solvents. It is highly soluble, mobile, and resistant to biodegradation — it co-migrates with chlorinated solvent plumes and is often found at the same sites. 1,4-Dioxane is difficult to treat: it does not sorb significantly, does not volatilize readily, and is only slowly degraded by advanced oxidation processes (UV/H₂O₂, ozone). Its persistence makes it a long-term stewardship challenge.

### 9.3 TCE daughter products

The reductive dechlorination of TCE and PCE produces daughter products — cis-DCE, VC, and ethene — that are themselves contaminants. **cis-DCE** and **VC** are more toxic than their parent compounds and can accumulate if dechlorination stalls. **Ethene** is the desired end product but is itself a contaminant at high concentrations. Managing the full dechlorination pathway — ensuring complete degradation to ethene — is a key challenge in enhanced bioremediation.

### 9.4 Microplastics

Microplastics — plastic particles < 5 mm — are an emerging contaminant of concern in soil, water, and air. They are ubiquitous in the environment, persist for centuries, and can sorb and transport other contaminants (heavy metals, organic pollutants). Their environmental fate and effects are poorly understood; research is ongoing on their transport through porous media, their interactions with biofilms and organisms, and their potential as vectors for other contaminants.

## 10. Conclusion

Contaminant transport and remediation is the science and engineering of understanding and controlling the movement of hazardous substances through the environment. It integrates hydrogeology, geochemistry, microbiology, and engineering to predict contaminant fate, design effective remedies, and protect human health and the environment. The field has evolved from simple pump-and-treat systems to sophisticated combined remedies that address source zones, plumes, and long-term stewardship. The challenges ahead — PFAS, emerging contaminants, climate change impacts on contaminant mobility, and the need for sustainable and equitable remediation — will require continued innovation in both science and practice.

## 11. Open questions

- How can we develop reliable, cost-effective remediation technologies for PFAS and other emerging contaminants that resist current treatment methods?
- How should long-term stewardship be structured and funded for contaminants that persist for centuries, and who should bear the responsibility?
- Can we improve the prediction of contaminant transport in heterogeneous aquifers — particularly the role of preferential flow, matrix diffusion, and transient storage?
- How will climate change — altered precipitation, sea-level rise, and increased extreme events — affect contaminant mobilization and exposure at existing and future sites?
- What are the cumulative and synergistic effects of multiple contaminants — including mixtures of organic chemicals, metals, and radionuclides — on human health and ecosystems?
- How can remediation be made more sustainable — reducing energy use, chemical inputs, and environmental footprint — while maintaining effectiveness?
- How can we ensure that remediation decisions are equitable — that communities of color and low-income communities are not disproportionately burdened by contamination and are not denied access to effective cleanup?
- What are the long-term fates and effects of engineered nanoparticles used in nanoremediation, and how should they be regulated?
- Can nature-based solutions — constructed wetlands, phytoremediation, ecosystem restoration — be scaled and validated as complements to engineered remedies?
- How should the environmental justice implications of contaminant transport and remediation be incorporated into risk assessment and remedy selection?

## 12. Further reading

- *Fetter, C.W.* — *Contaminant Hydrogeology* (the standard textbook, multiple editions).
- *Appelo, C.A.J. & Postma, D.* — *Geochemistry, Groundwater and Pollution* (Elsevier).
- *Schwarzenbach, R.P., Gschwend, P.M., & Imboden, D.M.* — *Environmental Organic Chemistry* (Wiley).
- *Freeze, R.A. & Cherry, J.A.* — *Groundwater* (Prentice-Hall).
- *Parker, B.L. et al.* — papers on DNAPL transport and remediation.
- *National Research Council* — *Alternatives for Ground Water Cleanup* (1994).
- US EPA — *Monitored Natural Attenuation of Environmental Contaminants* (EPA/540/S-99/001).
- US EPA — *How to Evaluate Alternative Cleanup Technologies for Underground Storage Tank Sites* (EPA 510-B-95-007).
- Interstate Technology & Regulatory Council (ITRC) — guidance documents on DNAPL, chlorinated solvents, PFAS, and emerging contaminants.
- *Reidy, P.J. et al.* — papers on enhanced reductive dechlorination.
- *Löffler, F.E. et al.* — papers on *Dehalococcoides* and reductive dechlorination.
- *ITRC* — *PFAS Technical and Regulatory Guidance Documents*.
- *National Academies of Sciences* — *Guidance on PFAS Exposure, Testing, and Clinical Follow-Up* (2022).
- US EPA — *PFAS Strategic Roadmap* and related technical documents.
- *USGS* — *Contaminant Transport* technical reports and the *Toxics Substances Hydrology Program*.
- *National Institute of Environmental Health Sciences* — Superfund Research Program reports on emerging contaminants.
- *United Church of Christ* — *Toxic Wastes and Race* (1987) and *Toxic Wastes and Race at Twenty* (2007).
- *Bullard, R.D.* — *Dumping in Dixie* and related environmental justice literature.
- *ITRC* — *Green and Sustainable Remediation* guidance.
- *EPA Office of Inspector General* — reports on Superfund program performance.
- *National Ground Water Association* — *Ground Water* journal and NGWA guidance on remediation.
- *Journal of Contaminant Hydrology*, *Environmental Science & Technology*, *Ground Water* — peer-reviewed research journals.

---

*End of treatise. Status: first_pass. Prepared by AG-W3D, 2026-11-24.*
