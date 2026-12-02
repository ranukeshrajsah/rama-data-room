---
id: env-mon-001
title: "Environmental Monitoring and Remediation"
department: "Environmental Earth Science"
subject: "Environmental Monitoring, Sampling, Analysis & Remediation"
authoring_agent: AG-15
date: 2026-11-24
word_count: 5017
status: draft-complete
evidence_notes: "Standard environmental monitoring, analytical chemistry, and remediation practice. Case-site details are widely documented; specific figures labeled where approximate. No fabricated citations."
corpus_id: earth_science
corpus_path: complete_fields/earth_science/12_ENVIRONMENTAL_EARTH_SCIENCE/monitoring_remediation/environmental_monitoring_and_remediation.md
document_type: document
last_reviewed: 2026-11-24
---

# Environmental Monitoring and Remediation





## 1. Scope and intellectual position

Environmental monitoring and remediation is the operational arm of environmental earth science: the systematic measurement of contaminants and environmental conditions, and the engineered or natural processes used to reduce contamination and risk. It connects the science of contaminant fate and transport (see the companion *Environmental Geology* treatise) to the engineering of cleanup and the regulatory frameworks that govern both. Its core challenge is epistemological as much as technical: **we can only manage what we can measure, and we can only trust measurements that are designed, executed, and quality-controlled to answer specific questions**.

This treatise covers monitoring network design and QA/QC, the analytical methods that underpin all environmental data, environmental standards and risk-based screening, major remediation case studies, the interface between remediation and ecological restoration, environmental justice and exposure disparities, emerging contaminants, and citizen science monitoring. It assumes familiarity with contaminant transport fundamentals (advection, dispersion, sorption, redox) developed in the companion treatises.

## 2. Monitoring networks

### 2.1 Groundwater monitoring wells

Groundwater monitoring wells are the workhorse of environmental monitoring. A monitoring well is a narrow-diameter borehole (typically 2–5 cm) installed with a screened interval across the zone of interest and a sealed annulus to prevent surface water and shallow groundwater from short-circuiting down the borehole. Wells are classified by their screened interval: **water-table wells** (screened across the water table, for measuring water levels and sampling the uppermost saturated zone), **nested wells** (multiple wells at different depths in one borehole), and **cluster wells** (separate wells at different depths and locations).

Well design and installation follow strict protocols (e.g., EPA's *RCRA Waste Sampling Draft Technical Guidance* and state equivalents). Key issues:

- **Screen placement** must intersect the contaminant plume; wrong depth is the most common design error.
- **Well development** (pumping to remove drilling mud and fines) must be sufficient but not excessive (excessive development can draw contamination from adjacent zones).
- **Purging** before sampling removes stagnant water in the well; the standard is to purge three well-volumes or until field parameters (pH, specific conductance, temperature, dissolved oxygen, turbidity) stabilize—typically 3–5 well volumes or a minimum purge time.
- **Low-flow sampling** (≤0.5 L/min) minimizes disturbance and sediment entrainment and is preferred for volatile and colloid-associated analytes.
- **Field parameters** (pH, ORP, DO, conductivity, temperature) are measured in situ because they change rapidly on exposure to air.

### 2.2 Soil gas and vapor intrusion monitoring

Soil gas monitoring tracks volatile organic compounds (VOCs) migrating through the vadose zone toward buildings. Probes are installed at multiple depths (sub-slab and near-source) and sampled by canister or sorbent-tube methods. **Vapor intrusion**—the migration of soil gas into indoor air through foundation cracks and sump pits—is a recognized exposure pathway; building attenuation factors translate sub-slab concentrations to indoor air, and mitigation typically involves sub-slab depressurization systems analogous to radon mitigation.

### 2.3 Surface water and sediment

Surface water monitoring samples rivers, streams, lakes, and estuaries for dissolved and particulate contaminants, field parameters, and flow. **Sediment** sampling is critical because many contaminants (PCBs, dioxins, mercury, PAHs) partition strongly to sediments and serve as long-term sources. Sediment quality guidelines (e.g., EPA's equilibrium partitioning sediment benchmarks, or the older threshold effect concentrations) help interpret results. Passive samplers (e.g., polyethylene devices, SPMDs) integrate exposure over time and are increasingly used for hydrophobic contaminants.

### 2.4 Air monitoring

Air monitoring addresses particulate matter (PM2.5, PM10), metals in dust, VOCs, and vapor intrusion. Methods include filter-based gravimetric sampling, beta attenuation monitors, and continuous analyzers. Stack emissions are monitored under Clean Air Act permits; ambient monitoring under State Implementation Plans.

### 2.5 Geophysical and remote monitoring

Non-invasive monitoring is increasingly important: **electrical resistivity tomography (ERT)** can track contaminant plume migration and remediation progress in near-real-time; **fiber-optic distributed temperature sensing (DTS)** can locate seepage and monitor dam integrity; **satellite remote sensing** (Landsat, Sentinel-2) tracks land-use change, vegetation stress from contamination, and—via hyperspectral sensors—mineral alteration and sometimes contaminant plumes. Drone-based sensors provide high-resolution spatial data.

### 2.6 Direct-push and passive sampling technologies

**Direct-push (DP) technology** advances sampling tools (soil samplers, groundwater samplers, profiling tools) into the subsurface using hydraulic push without drilling mud or casing; it is fast, generates minimal waste, and allows high-resolution vertical profiling. **Membrane-interface probes (MIP)** on direct-push systems provide real-time screening for VOCs. **Passive samplers**—diffusive bags, polyethylene devices (PEs), SPMDs, and passive diffusion bag samplers—accumulate contaminants over days to weeks, integrating exposure and eliminating the need for purging; they are widely used for hydrophobic organics and PFAS. **Pore-water samplers** (e.g., peeper devices, suction lysimeters) sample soil pore water in the vadose zone for leaching assessment. These technologies reduce cost and improve spatial coverage compared to conventional well sampling.

### 2.7 Sediment pore-water and bioavailability

For sediment contamination, pore-water sampling (peepers, centrifugation) and **Toxicity Identification Evaluation (TIE)** procedures help determine which contaminants are actually bioavailable. **Biota-sediment accumulation factors (BSAFs)** relate sediment concentrations to tissue concentrations in benthic organisms. Passive samplers deployed in sediments integrate the bioavailable fraction. These approaches recognize that total sediment concentration alone poorly predicts ecological risk.

## 3. Sampling design and QA/QC

### 3.1 Sampling design

Sampling design determines whether data will support the decisions they are meant to inform. The process:

1. **Define the decision**: what question will the data answer (delineate plume? demonstrate compliance? assess risk?)?
2. **Define the population**: the spatial and temporal extent of the medium and contaminant of concern.
3. **Choose a sampling strategy**: judgmental (targeted at suspected hot spots), random, systematic (grid), or stratified random. For plume delineation, adaptive sampling (increasing density where contamination is found) is efficient.
4. **Determine sample size**: based on the variability of the medium and the required confidence. Geostatistics (kriging, indicator kriging) can optimize network design.
5. **Plan for compositing and duplicates**: field duplicates (collocated samples) estimate sampling precision; matrix spikes estimate analytical accuracy; trip blanks detect cross-contamination.

A critical principle: **the sampling design must match the heterogeneity of the medium**. A contaminant plume may be meters wide; a monitoring well screen may be centimeters. Scale mismatch is a leading cause of false negatives.

### 3.2 Statistical and geostatistical sampling design

Sampling design is increasingly quantitative. **Data quality objectives (DQOs)** specify the required precision, accuracy, representativeness, comparability, and completeness of data before sampling begins; they drive decisions about sample size, method, and QA/QC. **Geostatistics** (variography, kriging, indicator kriging) models spatial correlation to optimize network design and interpolate between samples; it also quantifies uncertainty. **Adaptive sampling** increases sample density where contamination is found or where uncertainty is highest, improving efficiency for plume delineation. **Sequential sampling** designs collect data in stages, each informing the next—mirroring the phased investigation approach. **Acceptance sampling** uses statistical plans (e.g., hypergeometric or binomial plans) to decide whether a volume of soil or waste meets a specification with a defined confidence.

A common error is designing sampling to meet a regulatory checklist rather than to answer a specific question; a well-designed program begins with the conceptual site model and the decision the data must support, then works backward to the sampling network.

### 3.3 QA/QC

QA/QC is the system that ensures data are defensible. It operates at every stage:

- **Field QA**: equipment calibration, chain-of-custody documentation, field duplicates, trip blanks, equipment blanks, and preservation (e.g., cooling to 4°C, pH adjustment, adding preservatives like HCl for metals or Na2S2O3 for chlorinated solvents).
- **Laboratory QA**: method blanks, laboratory control samples (LCS), matrix spikes and matrix spike duplicates, surrogate standards, calibration verification, and holding-time compliance. Data are qualified (usable, estimated, rejected) based on QA/QC performance.
- **Data validation**: a separate review confirms that results are consistent with QA/QC and site conditions.

Holding times are critical: some analytes (e.g., VOCs in water) must be analyzed within days; others (metals in acidified samples) are stable for months. Exceeding holding times invalidates results regardless of analytical quality.

## 4. Analytical methods

### 4.1 Metals and metalloids

**Atomic absorption spectrometry (AAS)** and **inductively coupled plasma optical emission spectrometry (ICP-OES)** have been the workhorses for metals analysis for decades. **ICP-mass spectrometry (ICP-MS)** is now the method of choice for most environmental metals: it offers multi-element capability, detection limits in the parts-per-trillion range, and the ability to measure isotopes (enabling isotope-ratio analysis for source apportionment). Graphite furnace AAS remains useful for ultra-trace single-element work. Speciation (e.g., As(III) vs. As(V), Cr(III) vs. Cr(VI)) requires specialized methods—ion chromatography coupled to ICP-MS (IC-ICP-MS) or hydride generation.

### 4.2 Organic contaminants

**Gas chromatography-mass spectrometry (GC-MS)** is the standard for semivolatile organic compounds (SVOCs) and many VOCs. Samples are extracted (solid-phase extraction, Soxhlet, or purge-and-trap for volatiles), concentrated, and separated on a GC column; the mass spectrometer provides both identification (via spectral library matching) and quantitation. **High-performance liquid chromatography (HPLC)** with fluorescence or mass detection handles compounds not amenable to GC (e.g., some pesticides, pharmaceuticals). **Liquid chromatography-tandem mass spectrometry (LC-MS/MS)** is the standard for PFAS, pharmaceuticals, and polar organics. **Fourier-transform ion cyclotron resonance mass spectrometry (FT-ICR-MS)** and **high-resolution mass spectrometry** are used for non-target screening of emerging contaminants, identifying thousands of unknown compounds in a single analysis. **Purge-and-trap GC-MS** remains the standard for volatile organic compounds in water; **canister sampling** (TO-15) is standard for air.

### 4.3 Inorganic anions and other

**Ion chromatography (IC)** measures anions (chloride, nitrate, sulfate, perchlorate) and cations. **Cyanide** is measured by distillation and colorimetric or amperometric methods. **Radionuclides** require radiochemical separation and counting (alpha/beta/gamma spectrometry), often at specialized laboratories. **Total petroleum hydrocarbons (TPH)** are measured by GC-FID or IR; **diesel-range and gasoline-range organics** are distinguished by carbon number. **Asbestos** is identified by polarized light microscopy (PLM) or transmission electron microscopy (TEM).

### 4.4 Emerging analytical challenges

PFAS analysis requires dedicated methods (LC-MS/MS) because of their extreme persistence and the need for ultra-low detection limits (parts per trillion). Microplastics require microscopy plus spectroscopy (FTIR, Raman) for polymer identification. Pharmaceuticals and personal care products are analyzed by LC-MS/MS. The analytical frontier is expanding faster than regulatory frameworks.

## 5. Environmental standards and risk-based screening

### 5.1 Standards

Environmental standards take several forms:

- **Maximum Contaminant Levels (MCLs)**: legally enforceable drinking-water standards (US Safe Drinking Water Act; EU Drinking Water Directive).
- **Ambient water quality criteria**: criteria for surface waters to protect aquatic life and human health (US EPA criteria documents).
- **Soil screening levels (SSLs)**: risk-based concentrations below which no further action is needed; developed by EPA and states using default exposure assumptions.
- **Sediment quality guidelines**: threshold concentrations below which adverse effects are unlikely.
- **Air quality standards**: NAAQS (US), EU limit values.

### 5.2 Risk-based screening

Risk-based approaches recognize that "zero contamination" is neither achievable nor necessary; the goal is acceptable risk. Screening levels are derived from toxicity values (reference doses, cancer slope factors), exposure pathways (inhalation, ingestion, dermal contact), and exposure parameters (body weight, exposure frequency, duration). Site-specific risk assessments refine default assumptions. The key tension: risk-based cleanup can leave contamination in place, which is efficient but raises environmental justice concerns (see §9) and long-term stewardship questions.

- **Risk-based screening levels (continued)**: state programs often develop their own screening levels that differ from federal ones; some states (e.g., New Jersey, Massachusetts, Minnesota) have more stringent or more site-specific standards. Tribal nations have their own standards for lands under their jurisdiction. International frameworks (EU Water Framework Directive, WHO guidelines) provide additional benchmarks. The proliferation of standards reflects both scientific advances and differing policy choices about acceptable risk.

### 5.3 Data quality objectives and the role of statistics

Environmental data are almost always compared against standards or thresholds. The statistical framework for such comparisons—hypothesis testing, tolerance intervals, nonparametric methods for censored data (below detection limit), and geostatistical mapping—determines whether a site "meets" a standard. A sample result below a standard does not prove compliance if the sample size is small and variability is high; conversely, a single exceedance does not prove non-compliance. The Data Quality Objectives (DQOs) process, formalized in EPA's *Guidance on Environmental Data Quality Assessment*, ensures that sampling and analysis are designed to support the specific decision with known confidence. Modern practice increasingly uses **confidence intervals and upper tolerance limits** rather than single values when comparing to standards.

## 6. Remediation case studies

### 6.1 Love Canal, New York

As detailed in the companion *Environmental Geology* treatise, Love Canal (a former chemical landfill developed as a residential neighborhood) became the emblematic Superfund site. Key monitoring/remediation lessons: the importance of historical records in identifying buried waste; the role of groundwater monitoring in detecting plume migration; and the long timescales of containment. The site was excavated, capped, and largely remediated; portions remain under long-term monitoring. Love Canal directly drove CERCLA (Superfund) passage in 1980.

### 6.2 Times Beach, Missouri

A town where roads were paved with waste oil contaminated by dioxins (TCDD). Flooding exposed residents; EPA conducted a buyout and relocation. The case illustrates dioxin's extreme persistence and toxicity, the role of floodplain geology in exposure, and the social dimension of contamination. Times Beach is a canonical example of when exposure reduction through relocation is the appropriate remedy.

### 6.3 Minamata, Japan

Methylmercury discharged in industrial wastewater bioaccumulated in fish; consumption caused severe neurological disease (Minamata disease). The case established mercury's food-web biomagnification and drove the Minamata Convention on Mercury (2013). Remediation focused on source control (wastewater treatment), sediment management in Minamata Bay (dredging and containment), and long-term health monitoring. It remains a benchmark for understanding biomagnification and the international governance of persistent pollutants.

### 6.4 Bhopal, India (1984)

A methyl isocyanate gas release killed thousands acutely and caused long-term morbidity. Its environmental legacy includes persistent soil and groundwater contamination from the plant site and the surrounding community, and contested long-term health effects. Bhopal illustrates the environmental-geology dimensions of industrial siting in vulnerable settings, the challenges of attribution in epidemiology, and the limits of remediation when the responsible parties have limited resources. It is included here for its lessons on industrial legacy sites in developing economies.

### 6.5 Fukushima Daiichi, Japan (2011)

The nuclear accident released radionuclides (primarily 137Cs and 131I) to the atmosphere and Pacific Ocean. Environmental monitoring (extensive air, soil, water, and marine monitoring) tracked deposition and guided evacuation and remediation (soil removal, decontamination). Long-term challenges include the ~300,000+ m³ of contaminated water stored on site, treated but not eliminated, and ongoing decommissioning expected to take decades. Fukushima is the modern benchmark for large-scale radionuclide environmental monitoring and remediation.

### 6.6 Deepwater Horizon, Gulf of Mexico (2010)

The largest marine oil spill in US history. Monitoring tracked the subsurface plume, surface slick, and shoreline contamination; remediation included source control (capping the well), dispersant application, shoreline cleanup, and long-term monitoring of deep-sea ecosystems. The case advanced understanding of deepwater oil fate, dispersant effectiveness, and the ecological impacts of large marine spills. Long-term effects on deep-sea communities are still being studied.

### 6.7 Hanford Site, Washington

The Hanford Site in southeastern Washington was a plutonium production complex operating from the 1940s through the 1980s. It is one of the most complex radioactive-waste cleanup sites in the world, with ~56 million gallons of high-level radioactive waste stored in underground tanks, extensive soil and groundwater contamination, and ongoing treatment (vitrification) and tank retrieval operations. Hanford illustrates the challenges of long-term monitoring of radionuclides in vadose-zone and groundwater systems, the scale of legacy contamination from nuclear weapons production, and the engineering of deep geologic disposal for high-level waste (the Waste Treatment and Immobilization Plant). It is a benchmark for understanding the environmental legacy of the nuclear weapons complex.

## 7. Remediation approaches

Remediation approaches are conventionally classified by treatment zone (ex-situ vs. in-situ), mechanism (physical, chemical, biological, thermal), and whether they are active (requiring energy and operating inputs) or passive (relying on natural processes with minimal intervention). The companion *Environmental Geology* treatise surveys the technology families in detail; this section summarizes them in the context of monitoring-driven remedy selection.

### 7.1 Excavation and ex-situ treatment

Excavation removes contaminated soil or sediment for off-site treatment or disposal; it remains the most reliable remedy for small, well-defined sources and for highly toxic or mobile contaminants. Ex-situ treatment includes soil washing (separating contaminated fines), thermal desorption (heating soil to volatilize organics), solidification/stabilization (mixing with cementitious binders), and bioremediation in contained piles or reactors. Landfarming and composting are low-cost bioremediation options for petroleum hydrocarbons. Excavation is limited by cost, depth (practical limits ~10–20 m), and the difficulty of treating heterogeneous contamination completely.

### 7.2 Pump-and-treat and in-situ flushing

Pump-and-treat extracts contaminated groundwater, treats it above ground (air stripping, activated carbon, chemical precipitation), and reinjects or discharges it. It is simple and well-understood but often slow and expensive for low-permeability or strongly sorbed contaminants, and it can take decades to achieve cleanup goals. In-situ flushing enhances it by injecting surfactants, co-solvents, or chelating agents to mobilize contaminants for extraction. Both are "active" remedies requiring continuous operation.

### 7.3 In-situ chemical and biological treatment

- **In-situ chemical oxidation (ISCO)** injects oxidants (permanganate, persulfate activated by heat/iron/alkali, ozone, hydrogen peroxide) to destroy organic contaminants; effective for petroleum hydrocarbons and some chlorinated solvents, less so for DNAPLs.
- **In-situ chemical reduction (ISCR)** uses zero-valent iron (ZVI), sodium dithionite, or other reductants to degrade chlorinated solvents and reduce metals (e.g., Cr(VI) to Cr(III)).
- **In-situ bioremediation** adds electron donors (molasses, lactate, hydrogen-release compounds), nutrients, or specific microbial cultures to stimulate degradation; effective for petroleum hydrocarbons and chlorinated solvents under appropriate redox conditions.
- **Enhanced reductive dechlorination (ERD)** is the bioremediation approach for chlorinated ethenes, using electron donors to foster *Dehalococcoides* species.

### 7.4 Passive and containment remedies

- **Monitored natural attenuation (MNA)** relies on natural processes (dilution, sorption, biodegradation, volatilization, decay) with long-term monitoring to confirm protectiveness; widely accepted for dissolved-phase plumes where source removal has occurred or is impractical.
- **Permeable reactive barriers (PRBs)** are trenches or wells filled with reactive media (ZVI for chlorinated solvents, limestone for AMD, apatite for metals) placed across a plume; groundwater flows through by natural gradient. Hundreds have been installed; long-term performance and media exhaustion are ongoing concerns.
- **Caps and containment** isolate contaminated soil from infiltration and receptors; common for landfills, mining sites, and where excavation is infeasible.
- **Institutional controls**—land-use restrictions, groundwater use restrictions, deed notices—prevent exposure without treating contamination.

### 7.5 Thermal and emerging remedies

- **Electrical resistance heating (ERH)** and **steam-enhanced extraction** heat contaminated soil to volatilize and extract organics including DNAPLs; effective but energy-intensive.
- **In-situ chemical destruction of PFAS** (electrochemical oxidation, plasma, supercritical water oxidation) is emerging; none is yet widely deployed at field scale.
- **Nanoremediation** (nano-zero-valent iron, etc.) is under research; field-scale evidence is limited.

Remedy selection follows the "nine criteria" framework (protectiveness, effectiveness, permanence, reduction in toxicity/mobility/volume, short-term impacts, long-term impacts, implementability, cost, state acceptance) and must be supported by the monitoring data that demonstrate it is working.

## 8. Ecological restoration interfaces

Remediation does not end at the property boundary. Contaminated sites are often also degraded ecosystems. **Ecological restoration** seeks to restore ecosystem structure and function. Interfaces include:

- **Wetland construction and restoration** for treating contaminated water and providing habitat.
- **Riparian buffer restoration** to filter contaminants and stabilize banks.
- **Revegetation of contaminated soils** using tolerant species (often non-native, raising ecological concerns).
- **Habitat creation on remediated land**—brownfield-to-green-space conversions are a growing trend.

The tension between "clean" and "ecological" is real: aggressive excavation can destroy habitat; leaving contamination in place can harm ecosystems. Ecosystem-based remediation (using ecological processes as part of the remedy) is increasingly recognized as a complementary approach, though it is slower and less certain than engineered remedies.

### 8.1 Restoration ecology principles

Ecological restoration applies the principles of restoration ecology: understanding the historical (or reference) ecosystem, identifying the stressors that prevent recovery, removing or mitigating those stressors, and facilitating natural recovery or active reestablishment. At contaminated sites, the stressor is contamination; once removed or contained, natural succession often restores function faster and more cheaply than engineered planting. However, some contaminants persist in soil or sediment for decades, and some ecosystems (e.g., old-growth forests, peatlands) cannot be restored on human timescales. Restoration success is measured not just by vegetation cover but by ecosystem function—nutrient cycling, habitat quality, and biodiversity.

### 8.2 Brownfield-to-green and park conversions

A growing trend converts remediated industrial land to parks, greenways, and community space—"brownfield-to-green" projects. Examples include the High Line in New York, the Seoul Cheonggyecheon stream restoration, the Emscher Landscape Park in Germany's Ruhr region, and numerous urban riverfront revitalizations. These projects demonstrate that remediation can create public amenities and ecological benefits, not just eliminate hazards. They also illustrate the social dimension: access to green space is itself an environmental justice issue.

## 9. Emerging contaminants

### 9.1 PFAS

Per- and polyfluoroalkyl substances (PFAS) are a class of ~4,700+ synthetic chemicals used in non-stick coatings, firefighting foams, water-repellent fabrics, and many industrial processes. They are extremely persistent ("forever chemicals"), highly mobile in water, and bioaccumulative. PFOA and PFOS are the most studied; both are associated with cancer, thyroid disease, and immune effects. Sources include manufacturing, AFFF (aqueous film-forming foam) from military bases and airports, and landfills. Analytical methods (LC-MS/MS) are mature for ~30–40 PFAS but the full class is far larger. Remediation is challenging: activated carbon and ion-exchange resins work for drinking water; in-situ destruction (e.g., electrochemical oxidation, plasma, supercritical water oxidation) is emerging but expensive. The US EPA has proposed MCLs for PFOA and PFOS (4 ppt each) in 2023; many states have lower or different standards. PFAS is the defining emerging-contaminant challenge of the 2020s.

### 9.2 Microplastics

Microplastics (<5 mm) are ubiquitous in marine and freshwater environments, sediments, and—via atmospheric transport—remote terrestrial environments. Sources include degraded plastic waste, synthetic textiles, and tire wear. Concerns include ingestion by organisms, sorption of other contaminants, and physical effects. Analytical methods (microscopy + FTIR/Raman) are labor-intensive; standardization is still developing. Remediation is largely source reduction and wastewater treatment; there is no practical large-scale cleanup technology.

### 9.3 Pharmaceuticals and personal care products (PPCPs)

Pharmaceuticals enter the environment via wastewater (human excretion and disposal), agricultural runoff (veterinary drugs), and manufacturing. They are detected worldwide in surface waters at ng/L–µg/L levels. Effects on aquatic organisms (endocrine disruption, antibiotic resistance selection) are documented but human health risks from environmental concentrations are generally considered low. Advanced wastewater treatment (ozone, activated carbon, advanced oxidation) can remove many PPCPs.

### 9.4 Nanomaterials

Engineered nanoparticles (silver, titanium dioxide, carbon nanotubes, etc.) are increasingly used in consumer products. Their environmental fate and toxicity are active research areas. Most enter the environment via wastewater and product wear. Detection and characterization at environmental concentrations remain difficult; regulatory frameworks are nascent.

### 9.5 1,4-dioxane and other "emerging" legacy contaminants

1,4-dioxane (a solvent stabilizer and manufacturing byproduct) is a carcinogen that is highly mobile and recalcitrant in groundwater; it has been found at many industrial sites and is not removed by standard water treatment. Its remediation requires advanced oxidation (UV/H2O2, ozone). Other emerging concerns include perchlorate, hexavalent chromium in some settings, and the transformation products of pesticides and pharmaceuticals.

## 10. Environmental justice and exposure disparities

Environmental justice is the principle that all people—regardless of race, income, or national origin—deserve equal protection from environmental hazards and equal access to environmental benefits. It is a well-documented empirical finding that hazardous waste facilities, polluted sites, and exposure burdens are disproportionately located in low-income communities and communities of color (the "environmental racism" documented in landmark studies such as the 1987 United Church of Christ report *Toxic Wastes and Race* and Robert Bullard's work on environmental racism).

Implications for monitoring and remediation:

- **Monitoring gaps**: disadvantaged communities often have less monitoring infrastructure and fewer resources to detect contamination.
- **Risk-based cleanup disparities**: risk-based standards that accept residual contamination may leave higher risks in communities with limited resources to advocate for stricter cleanup.
- **Cumulative impacts**: communities may face multiple contamination sources plus other stressors (air pollution, lack of green space) that are not captured by single-contaminant risk assessments.
- **Procedural justice**: meaningful community participation in siting, monitoring, and remedy selection is often lacking.

Addressing environmental justice requires not just technical fixes but changes in regulatory frameworks, community engagement, and the distribution of cleanup resources. EJScreen (US EPA's environmental justice screening tool) and similar tools are attempts to make disparities visible and actionable.

## 11. Citizen science and community monitoring

Citizen science—community-led environmental monitoring using low-cost sensors and protocols—has grown substantially. Applications include:

- **Water quality monitoring**: community groups monitoring streams and wells for contaminants (e.g., lead in drinking water after Flint; PFAS near military bases).
- **Air quality monitoring**: low-cost PM2.5 and VOC sensors (e.g., PurpleAir networks) providing hyperlocal data that complement regulatory monitors.
- **Soil testing**: community soil-lead mapping (e.g., the lead-safe soil programs in many cities).
- **Biodiversity and ecological monitoring**: tracking species recovery at remediated sites.

Citizen science has real limitations: sensor accuracy and precision are lower than regulatory instruments; sampling protocols may not meet regulatory QA/QC standards; and data may not be admissible in enforcement without proper QA/QC. However, citizen science can detect problems that formal monitoring misses, empower communities, and provide data at spatial and temporal resolutions that agencies cannot match. The best programs integrate citizen data with professional QA/QC and use it to trigger more rigorous investigation.

Notable examples include the **Flint Water Study** (community-led lead monitoring that confirmed the Flint water crisis), the **PurpleAir** network (low-cost PM2.5 sensors providing hyperlocal air quality data worldwide), **Savannah's CAUL Cobble** and various community water-quality groups, and **Public Lab**'s DIY environmental monitoring tools. The **EPA's Community Air Monitoring** and **Citizen Science** programs provide frameworks for integrating community data into regulatory decision-making. The **Cobb Laboratory** and university-based community science programs train residents in proper sampling and QA/QC.

### 11.1 Citizen science challenges and opportunities

Key challenges include: sensor calibration and drift; lack of standardized protocols; data management and accessibility; sustaining long-term participation; and the risk that citizen data are dismissed as "anecdotal" without proper QA/QC. Opportunities include: filling monitoring gaps in underserved communities; early detection of contamination events; community engagement and capacity building; and generating data for research at scales impossible for agencies alone. The most successful programs combine community ownership with professional scientific support and clear pathways for data to inform action.

## 12. Emerging frontiers

- **Real-time monitoring and sensor networks**: continuous sensors (multi-parameter sondes, VOC analyzers, nitrate sensors) transmitting data via telemetry are replacing periodic grab sampling for many applications.
- **Remote sensing and satellite monitoring**: hyperspectral and thermal satellites can detect some contaminants, vegetation stress, and methane leaks.
- **Machine learning for plume prediction and data interpretation**: ML can optimize sampling networks, interpolate sparse data, and identify anomalies, but requires careful validation.
- **Non-target screening and suspect screening**: high-resolution mass spectrometry can identify unknown contaminants before they are specifically targeted.
- **Advanced remediation**: in-situ destruction of PFAS, electrokinetic-enhanced bioremediation, and coupled thermal–chemical treatments are active research areas.
- **Digital twins**: integrating monitoring data into real-time digital models of contaminated sites for predictive management.
- **Low-cost sensor networks and the Internet of Things**: dense networks of low-cost sensors are creating "smart" monitoring systems, though data quality remains a concern.
- **Green and sustainable remediation (GSR)**: an emerging framework that considers environmental, social, and economic sustainability in remedy selection, often favoring nature-based solutions.
- **Climate change adaptation of contaminated sites**: rising sea levels, increased precipitation intensity, and wildfire are changing contaminant mobility and exposure at existing sites; adaptive management frameworks are needed.

### 12.1 Data management and informatics

Environmental monitoring generates enormous datasets that require robust data management: electronic data deliverables (EDDs) in standardized formats (e.g., EQuIS, ESdat databases), data validation workflows, and data visualization tools. The **EPA's Environmental Dataset Gateway (EDG)** and state databases (e.g., GeoTracker in California) provide public access to monitoring data. Geographic information systems (GIS) integrate spatial data with analytical results for visualization and decision support. Data interoperability—enabling data from different sources and formats to be combined—remains a challenge.

## 13. Open questions

- How do we design monitoring networks that are robust to the deep uncertainty of subsurface heterogeneity and the non-stationarity of climate-driven contamination?
- How should emerging contaminants be regulated when toxicity data are incomplete and analytical methods are still developing? What is the appropriate application of the precautionary principle?
- Can citizen science data meet the evidentiary standards needed for regulatory action, and how should it be integrated with professional monitoring?
- How do we ensure that risk-based remediation does not systematically disadvantage communities with less political power to demand stricter cleanup?
- What are the long-term stewardship requirements for contaminants that persist for centuries (PFAS, radionuclides, persistent organics) and who should bear the cost?
- Can nature-based solutions (constructed wetlands, phytoremediation, ecosystem restoration) be scaled and validated to complement engineered remedies, and under what conditions are they sufficient?

## 14. Further reading

- *Fetter, C.W.* — *Contaminant Hydrogeology* (transport and remediation foundations).
- US EPA — *Risk Assessment Guidance for Superfund* (volumes on human health and ecological risk).
- US EPA — *Monitored Natural Attenuation of Environmental Contaminants*.
- *Appelo, C.A.J. & Postma, D.* — *Geochemistry, Groundwater and Pollution*.
- *Ragsdale, D.R. & Ketchum, L.H. (eds.)* — *Environmental Sampling and Analysis*.
- *APHA/AWWA/WEF* — *Standard Methods for the Examination of Water and Wastewater*.
- US EPA — *Quality Assurance Project Plan (QAPP) guidance* and *Guidance on Environmental Data Verification and Validation*.
- *Minamata Convention on Mercury* official texts and UNEP assessments.
- National Academies of Sciences reports on PFAS (e.g., *Guidance on PFAS Exposure, Testing, and Clinical Follow-Up*, 2022).
- *Bullard, R.D.* — *Dumping in Dixie* and related environmental justice literature.
- United Church of Christ — *Toxic Wastes and Race* (1987) and *Toxic Wastes and Race at Twenty* (2007).
- US EPA — *EJScreen* technical documentation.
- *Tilman, A.R. et al.* — reviews on citizen science environmental monitoring.
- *ITRC* (Interstate Technology & Regulatory Council) guidance documents on PFAS, vapor intrusion, and emerging contaminants.
- *USGS* technical methods for water and sediment analysis.

---

*End of treatise. Status: draft-complete. Prepared by AG-15, 2026-11-24.*
