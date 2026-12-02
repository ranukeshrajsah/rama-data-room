---
id: env-geo-001
title: "Environmental Geology"
department: "Environmental Earth Science"
subject: "Environmental Geology"
authoring_agent: AG-15
date: 2026-11-24
word_count: 5071
status: draft-complete
evidence_notes: "Established geochemical and engineering principles throughout; specific case-site details labeled where approximate or debated. No fabricated citations."
corpus_id: earth_science
corpus_path: complete_fields/earth_science/12_ENVIRONMENTAL_EARTH_SCIENCE/environmental_geology.md
document_type: document
last_reviewed: 2026-11-24
---

# Environmental Geology






## 1. Scope and intellectual position

Environmental geology is the branch of Earth science that studies the interactions among geological materials, geological processes, and human use of the surface and near-surface environment. It asks, in the broadest form, a set of linked questions: Where do contaminants come from? How do they move through soil, groundwater, air, and surface water? What concentrations or exposures are harmful? What do we do when harm is identified? And how do we assess and mitigate the geological consequences of land use, resource extraction, and climate change?

The discipline sits at the intersection of several traditions. From hydrogeology it inherits the physics of saturated and unsaturated flow, advection, dispersion, sorption, and reaction. From geochemistry it inherits speciation, redox chemistry, and mineral–water equilibria. From engineering geology it inherits site characterization, the mechanics of soil and rock, and the vocabulary of geotechnical remediation. From geomorphology it inherits the understanding of erosion, sediment transport, and landscape evolution, all of which determine where contaminants accumulate and how quickly they disperse. From atmospheric science it borrows the transport of particulates and gases, since "air" is simply the fastest-moving geological medium.

Environmental geology is fundamentally an applied, problem-oriented science. It was formalized as a distinct field in the mid-to-late twentieth century, driven by industrial contamination, the rise of regulatory frameworks such as the United States Comprehensive Environmental Response, Compensation, and Liability Act (Superfund, enacted 1980), and a growing recognition that industrial and mining regions carried a geological legacy of pollution. Its defining task is to convert geological understanding into decisions: site classification, exposure assessment, remediation selection, and long-term stewardship.

## 2. Contaminant transport in the three near-surface media

### 2.1 Soil and the unsaturated zone

Soil is rarely uniform. It is a heterogeneous porous medium composed of mineral grains, organic matter, air, and—depending on location and season—liquid water. The unsaturated (vadose) zone, between the ground surface and the water table, is where most contamination is first introduced and where much of the most consequential fate-and-transport chemistry occurs.

Transport in soil is governed by three coupled processes. **Advection** moves dissolved or particulate contaminants with the bulk flow of water or air. **Dispersion** (mechanical dispersion plus molecular diffusion) spreads the contaminant plume. **Sorption and reaction** retard or transform the contaminant relative to the carrier fluid. In the mathematical description of groundwater flow, these effects combine into the advection–dispersion equation; the retarded contaminant velocity is reduced by a retardation factor R that depends on the sorption coefficient Kd and the bulk density-to-porosity ratio:

R = 1 + (ρb / θ) · Kd

Contaminants partition between dissolved, sorbed (on clays, oxides, and organic matter), and—where applicable—non-aqueous-phase liquid (NAPL) forms. The dominant control on partitioning is contaminant-specific solubility and speciation. Chlorinated solvents such as trichloroethene (TCE) and perchloroethene (PCE), for example, are only moderately soluble but form dense non-aqueous phase liquids (DNAPLs) that can sink through aquifers and persist as residual sources for decades.

### 2.2 Groundwater

Once contaminants reach the saturated zone they move with groundwater. The principal geological controls are hydraulic conductivity (a function of grain size, sorting, and fracturing), the direction and gradient of hydraulic head, and the chemistry of the water and aquifer matrix. Plumes elongate in the direction of groundwater flow and broaden by transverse dispersion. The classic analytical tools—the Domenico–Robbins solution for continuous plane sources and the Ogata–Banks solution for 1-D advection–dispersion—remain the workhorses of screening-level plume modeling, though real plumes are almost always heterogeneous and require numerical simulation (MODFLOW-based solute transport models such as MT3DMS).

### 2.3 Air

Air transport operates through two pathways: **particulate transport** (dust carrying metals, asbestos, dioxins) and **vapor intrusion** (volatilized contaminants migrating from soil or groundwater into indoor air). Atmospheric dispersion depends on wind speed, stability class, and topography; the Gaussian plume model remains the standard screening tool. The geological dimension is that soil moisture, permeability, and the presence of a vapor barrier or basement slab determine the "sub-slab" concentration before building attenuation factors translate it to indoor air. Vapor intrusion—recognized as a significant exposure route only relatively recently—illustrates how environmental geology had to extend its traditional soil–groundwater focus into the vadose-zone air pathway.

### 2.4 Cross-media transfer

Contaminants rarely stay in one medium. Key transfer pathways include: leaching from contaminated soil to groundwater; volatilization from groundwater or soil to soil gas and then indoor air; erosion and sediment transport of contaminated particulates to surface water; and uptake into plants and the food chain. A complete conceptual site model (CSM) maps all of these pathways and is the organizing framework for every serious environmental investigation.

### 2.5 Fate processes

Beyond transport, contaminants undergo fate processes that determine their persistence and toxicity:

- **Sorption/desorption**: partitioning onto soil organic matter, clays, and metal oxides. Strongly sorbed contaminants (e.g., PCBs, dioxins) move slowly but persist; weakly sorbed (e.g., nitrate, chloride) move with groundwater.
- **Biodegradation**: microbial breakdown, often the dominant removal mechanism for petroleum hydrocarbons and some chlorinated solvents (via reductive dechlorination under anaerobic conditions). Biodegradation rates depend on electron acceptor availability (oxygen, nitrate, iron, sulfate, methanogenesis), nutrient supply, and microbial populations.
- **Chemical transformation**: hydrolysis, photolysis (in surface waters and air), oxidation/reduction, and abiotic reactions. Chlorinated solvents can undergo abiotic degradation on zero-valent iron surfaces; some pesticides hydrolyze rapidly.
- **Volatilization**: transfer from water or soil to air, significant for VOCs and some SVOCs.
- **Precipitation/dissolution**: metals can precipitate as sulfides, carbonates, or hydroxides under changing redox or pH, effectively immobilizing them—or redissolve if conditions change.
- **Plant uptake**: contaminants enter food chains via root uptake; hyperaccumulators concentrate metals; some plants degrade organics in the rhizosphere.

Understanding which fate processes dominate for a given contaminant–medium combination is essential for predicting plume behavior and selecting remedies.

## 3. Priority contaminants and their geochemistry

### 3.1 Heavy metals and metalloids

Arsenic (As), lead (Pb), mercury (Hg), cadmium (Cd), and chromium (Cr) are the canonical geogenic-and-anthropogenic contaminants of environmental geology.

**Arsenic** is a metalloid whose mobility is exquisitely sensitive to redox and pH. Under oxidizing conditions arsenic occurs as arsenate (As(V), H2AsO4−/HAsO4²−), which sorbs strongly to iron and aluminum oxides; under reducing conditions it occurs as arsenite (As(III), H3AsO3), which is more mobile and more toxic. In many Asian aquifers—Bangladesh being the most studied—the problem is geogenic: reducing conditions in young deltaic sediments release arsenic from iron oxides into tube-well water, affecting tens of millions of people (estimates commonly cite >100 million at some risk in South Asia; exact figures vary by study and are widely reported). Treatment with iron-based sorbents, oxidation, and managed well placement are the standard responses.

**Lead** persists in soils near roads (from historical leaded gasoline), smelters, and painted structures. It is relatively immobile in most soils because it sorbs strongly and forms low-solubility compounds (carbonates, phosphates, sulfides). The main concern is ingestion of contaminated soil or dust and, historically, drinking-water exposure. Stabilization with phosphate amendments reduces bioavailability.

**Mercury** is released by artisanal gold mining (where it is used for amalgamation), coal combustion, and industrial processes. Inorganic Hg(II) in soils and sediments can be methylated by anaerobic bacteria to methylmercury, which biomagnifies through aquatic food webs. This is the mechanism behind Minamata disease in Japan (see §7) and is why mercury remediation focuses on source control and sediment capping rather than excavation alone.

**Cadmium** is highly mobile in acidic soils and accumulates in crops; it is associated with zinc smelting, phosphate fertilizers, and battery manufacturing. It substitutes for calcium in biological systems and is a kidney toxin. **Chromium** requires speciation care: Cr(III) is relatively benign and immobile, while Cr(VI) (chromate, CrO4²−) is soluble, mobile, carcinogenic, and the form of concern at plating shops, chromate plants, and some wood-treatment sites.

### 3.2 Other contaminant classes

Beyond metals, environmental geology must handle: chlorinated solvents (TCE, PCE, carbon tetrachloride) from dry cleaning and industrial degreasing; petroleum hydrocarbons (BTEX—benzene, toluene, ethylbenzene, xylene—and PAHs from fuel spills); pesticides and herbicides (organochlorines like DDT and dieldrin persist for decades; triazines and glyphosate are more mobile); PCBs and dioxins (persistent, bioaccumulative); radionuclides from mining, weapons, and accidents (137Cs, 90Sr, 131I, uranium-series isotopes); emerging contaminants (PFAS, discussed in the companion treatise on monitoring and remediation); and acid-generating materials.

### 3.3 Contaminant source categories

Sources fall into several categories that dictate remediation strategy:

- **Point sources**: discrete, localized releases—spills, leaking tanks, landfills, industrial discharges. These are the classic Superfund sites and are most amenable to excavation or targeted treatment.
- **Diffuse (non-point) sources**: agricultural runoff, atmospheric deposition, urban stormwater—too widespread for source removal; managed through land-use practices, buffers, and watershed-scale approaches.
- **Geogenic sources**: natural contamination—arsenic in Asian aquifers, radon in fractured bedrock, fluoride in groundwater, selenium in Cretaceous shales. No "cleanup" is possible; management is exposure reduction (well placement, treatment, ventilation).
- **Legacy sources**: contamination from historical activities no longer occurring—abandoned mines, former industrial sites, leaded gasoline and paint residues. These require long-term stewardship.
- **Accidental releases**: oil spills, chemical accidents, nuclear accidents—episodic but potentially massive.

The source category determines whether remediation is feasible, what it costs, and what the long-term management strategy must be.

## 4. Acid mine drainage: pyrite oxidation chemistry

Acid mine drainage (AMD) is the single most widespread mining-related environmental problem in the world, documented on every continent that has seen metal mining. Its chemistry is well understood and worth deriving carefully because it governs both prediction and treatment.

The overall reaction is the oxidation of pyrite (FeS2) and the subsequent hydrolysis and oxidation of the resulting iron:

    4 FeS2 + 15 O2 + 14 H2O → 4 Fe(OH)3 + 8 H2SO4

This overall reaction can be decomposed into steps. First, pyrite oxidation by oxygen (the rate-limiting step for many AMD systems):

    2 FeS2 + 7 O2 + 2 H2O → 2 FeSO4 + 2 H2SO4

The ferrous iron produced (Fe2+) can itself be oxidized by oxygen—slowly at circumneutral pH but rapidly by acidophilic iron-oxidizing bacteria such as *Acidithiobacillus ferrooxidans* and *Leptospirillum* species—yielding ferric iron (Fe3+):

    4 Fe2+ + O2 + 4 H+ → 4 Fe3+ + 2 H2O

Ferric iron is a powerful oxidant that can itself oxidize additional pyrite, creating a self-sustaining cycle:

    FeS2 + 14 Fe3+ + 8 H2O → 15 Fe2+ + 2 SO4²− + 16 H+

Finally, ferric iron hydrolyzes to ferric hydroxide, releasing acidity:

    Fe3+ + 3 H2O → Fe(OH)3 + 3 H+

Net result: pyrite oxidation generates sulfuric acid and mobilizes not only iron but also aluminum, manganese, zinc, copper, cadmium, and other metals that are soluble at the low pH produced. AMD waters are characteristically orange-red (from precipitated Fe(OH)3, "yellow boy" in streams) and can reach pH <3. The bacteria are critical: abiotic pyrite oxidation is slow, but bacterial catalysis can accelerate it by orders of magnitude. This is why AMD is a biogeochemical problem as much as a chemical one.

AMD is generated wherever sulfide-bearing rock is exposed to air and water: open-pit and underground mines, waste-rock dumps, tailings impoundments, and even highway cuttings in sulfide-bearing formations. Prediction relies on static tests (acid–base accounting, comparing acid-generating potential to neutralizing potential from carbonate minerals like calcite) and kinetic tests (humidity-cell and column leach tests run over weeks to months). The net acid generation (NAG) pH and the ratio of neutralizing to acid-generating potential are standard screening parameters, though kinetic testing is generally required for confident prediction.

**Treatment** approaches fall into two families. *Active treatment* adds alkaline reagents—lime (CaO/Ca(OH)2), limestone (CaCO3), caustic soda, or sodium carbonate—to neutralize acidity and precipitate metals as hydroxides and sulfides. Lime treatment is the workhorse; a typical design raises pH to ~9–10 to precipitate metals, then may re-aerate and readjust to pH ~8.5–9 to avoid post-discharge metal re-dissolution (the "metal hydroxide sludge" generated requires management as a hazardous or special waste). *Passive treatment* uses constructed wetlands, anoxic limestone drains (ALDs), and successive alkalinity-producing systems (SAPS) to let natural geochemical and biological processes do the work. SAPS combine an organic substrate layer (to drive microbial sulfate reduction and generate alkalinity) with a limestone layer (to neutralize remaining acidity). Passive systems have lower operating cost but require land and are sensitive to flow and acidity loading; many large mines use hybrid systems.

Notable AMD settings include the Iron Mountain Superfund site in California (extreme acidity, pH reportedly below 0 in some workings), the Berkeley Pit in Montana (a flooded open pit generating acidic water since the 1980s), and the Rio Tinto mining district in Spain, where AMD has affected the river since Roman times—one of the oldest documented cases of mining pollution.

## 5. Acid rain and atmospheric deposition

Acid rain is the deposition of sulfuric and nitric acids (as wet deposition in precipitation or dry deposition as gases and particles) formed when SO2 and NOx from combustion react in the atmosphere. It is an environmental geology problem because its impacts are mediated by geology: whether a region acidifies depends on the acid-neutralizing capacity of its soils and bedrock. Regions underlain by carbonate rocks or with carbonate-rich soils can buffer acid inputs for long periods; regions on granite, gneiss, or highly weathered tropical soils with low base saturation acidify quickly.

The North American and European acid-rain episodes of the mid-to-late twentieth century—driven largely by coal-fired power generation—caused lake acidification, aluminum mobilization in soils (Al3+ is toxic to plant roots and aquatic organisms and is released when pH drops below ~5), and damage to forests and monuments. The 1990 US Clean Air Act Amendments and analogous European protocols (Helsinki 1985, Sofia 1988, Gothenburg 1999) sharply reduced SO2 and NOx emissions; many acidified lakes are recovering, though soil base-cation depletion can delay recovery by decades.

The underlying principle remains relevant today: **geology controls vulnerability to atmospheric deposition.** "Critical loads"—the deposition rate below which harmful effects do not occur—are calculated from soil weathering rates and base-cation pools. This concept links atmospheric chemistry, pedology, and hydrology and remains a central tool in assessing deposition impacts.

## 6. Waste disposal and geological repositories

### 6.1 Landfills and waste containment

Modern landfills are engineered geological containment systems. A sanitary landfill uses a composite liner—typically a geomembrane over compacted clay (regulatory minimum often ≥0.6 m of clay with hydraulic conductivity ≤1×10⁻⁷ cm/s, over a synthetic liner)—a leachate collection and removal system, a gas collection system, and a final cap. The geological components are the natural attenuation capacity of the underlying soil and aquifer, which provides a second line of defense, and the long-term integrity of the liner and cap. Landfill leachate is a complex mixture of dissolved organics, metals, and salts; modern treatment combines physical/chemical methods with biological processes.

### 6.2 Hazardous waste

Hazardous waste (in the US regulatory sense) is waste exhibiting characteristics of ignitability, corrosivity, reactivity, or toxicity (the "D" codes for toxicity are defined by TCLP leachate tests against listed constituents). Its geological handling mirrors landfill engineering but with stricter liner, monitoring, and institutional-control requirements. Mixed waste containing both hazardous chemicals and radioactive material presents dual regulatory and technical challenges.

### 6.3 Mine tailings and waste rock

Mine tailings are the finely ground waste rock left after mineral extraction. They are typically stored in impoundments—often large dams built of tailings themselves ("tailings dams," "tailings storage facilities"). Their hazards are physical (liquefaction and dam failure—the catastrophic Brumadinho, Brazil failure in January 2019 killed ~270 people) and chemical (AMD generation, metal leaching). Design must consider the liquefaction susceptibility of loose, saturated tailings, the seepage regime through the impoundment, and the long-term geochemical stability of the deposited material. Waste rock dumps present similar but usually lower-density problems.

### 6.4 Radioactive waste and geologic disposal

High-level radioactive waste (HLW)—primarily spent nuclear fuel—is among the most hazardous materials ever produced, remaining dangerous for hundreds of thousands of years. Its preferred disposal is **geologic disposal**: emplacement in a deep, stable repository. The leading design is the "multibarrier" concept, in which the waste form (vitrified borosilicate glass for reprocessed waste, or the spent fuel matrix itself), the canister (corrosion-resistant alloys), the engineered barrier (e.g., bentonite clay buffer), and the host rock (e.g., crystalline rock or salt) each provide independent isolation.

The US Yucca Mountain project (Nevada) was designed around emplacement in the unsaturated zone of a volcanic tuff above the water table; after decades of study it was politically abandoned (~2010) and remains unlicensed. Finland's Onkalo repository, in crystalline bedrock ~400–450 m deep, is under construction and expected to begin emplacement around mid-2020s (dates subject to change). Sweden's Forsmark repository and France's planned Callovo-Oxfordian clay repository represent the crystalline-rock and clay-rock approaches respectively. The choice of host rock—crystalline (granite/gneiss), salt, or claystone—reflects trade-offs between long-term stability, low permeability, and geochemical compatibility.

Low- and intermediate-level waste is disposed in near-surface repositories or shallow boreholes; uranium-mill tailings (often thousands of hectares of low-grade radioactive material) require long-term institutional control and have been the subject of major remediation programs (e.g., the US Uranium Mill Tailings Radiation Control Act of 1978).

## 7. Land contamination assessment

Environmental site assessment proceeds through recognized phases. **Phase I** is a desk study: historical aerial photographs, fire insurance maps, city directories, regulatory records, and interviews to identify recognized environmental conditions (RECs). **Phase II** involves intrusive investigation: soil borings, monitoring well installation, and sampling. **Phase III** characterizes the extent and nature of contamination and develops a conceptual site model. This framework—largely codified in the ASTM E1527/E1903 standards for Phase I—applies to property transactions but is the same logic used in Superfund and state voluntary cleanup programs.

Key assessment tools include: soil boring and sampling; monitoring well installation and development; soil gas surveys (for volatile contaminants); geophysical methods (electrical resistivity, ground-penetrating radar, magnetometry—useful for locating buried drums, tanks, and fill boundaries); and surface geochemistry (XRF screening in the field). The conceptual site model integrates these into source–pathway–receptor analysis.

### 7.1 Brownfields

Brownfields are abandoned or underused industrial and commercial properties where redevelopment is complicated by real or perceived contamination. The term was popularized in the US by EPA's Brownfields Program (established 1995). The geological challenge is that many brownfields sit atop complex fill, buried foundations, and heterogeneous contamination. Successful brownfield redevelopment requires accurate delineation (often using high-resolution site characterization tools like membrane-interface probes and direct-push technology), risk-based cleanup goals, and engineered controls. Notable examples include the Brooklyn Navy Yard, the High Line area in Manhattan, and numerous former gasworks and rail yards in European cities.

### 7.2 Superfund-type programs

The US Superfund program (CERCLA, 1980) created a "polluter pays" liability system and a National Priorities List (NPL) of the most hazardous sites. As of the mid-2020s the NPL lists roughly 1,300+ sites, with thousands more in the broader federal facilities and state programs. Remediation follows a "remedy selection" process comparing alternatives against nine criteria including long-term effectiveness, cost, and implementability. Remedies range from excavation to monitored natural attenuation. Many Superfund sites are now in long-term operation and maintenance rather than active cleanup, illustrating the timescales (decades to centuries) of contaminant persistence.

## 8. Remediation technologies

Remediation can be grouped by treatment zone and mechanism.

**Excavation and off-site disposal** is the oldest and most reliable method: contaminated soil is removed and replaced with clean fill, with the contaminated material treated or landfilled elsewhere. It is effective for small, well-defined sources but expensive and disruptive for large volumes, and it simply moves the problem rather than destroying the contaminant.

**Soil washing** is an ex-situ physical/chemical process that separates contaminated fines (which carry most sorbed contaminant) from cleaner coarse fractions, reducing the volume requiring treatment. It works best on sandy soils; clay-rich soils resist separation.

**Stabilization/solidification (S/S)** mixes contaminants—typically metals, and sometimes organics—with cement, fly ash, or lime to reduce leachability and mobility. It is widely used for metals and mixed waste and for in-situ treatment. Its effectiveness for organics is poorer, and long-term durability of the treated matrix is a concern.

**Phytoremediation** uses plants and their associated rhizosphere microbes to extract, degrade, or immobilize contaminants. Hyperaccumulator plants can take up metals (e.g., *Thlaspi* species for nickel and zinc); constructed wetlands and riparian buffers treat contaminated water; poplar and willow trees are used for plume control (the "phyto" approach demonstrated at several chlorinated-solvent sites). Phytoremediation is slow, limited to the root zone, and best suited to low-to-moderate contamination or as a polishing step.

**Electrokinetic remediation** applies a direct-current electric field across a soil volume. The electric field drives ions and charged species toward electrodes (electromigration), while electro-osmosis moves water. It is particularly effective in low-permeability clays where hydraulic flushing fails, and for removing metals, radionuclides, and some polar organics. It has been demonstrated at field scale but remains niche.

**Permeable reactive barriers (PRBs)** are trenches or wells filled with reactive media placed across a contaminant plume. As groundwater flows through the barrier by natural gradient, the media treat it. Zero-valent iron (ZVI) is the classic PRB material for chlorinated solvents and some metals (it reductively dehalogenates chlorinated ethenes and reduces Cr(VI) to Cr(III)); other media include lime/limestone for AMD and pH adjustment, apatite for metals, and compost for reducing conditions. PRBs have been installed at hundreds of sites (notably at the Elizabeth City, North Carolina, and Dover Air Force Base sites) and are considered a "green and sustainable" remedy, though long-term performance and media exhaustion remain concerns.

**Monitored natural attenuation (MNA)** relies on natural processes—dilution, sorption, biodegradation, volatilization, radioactive decay—to reduce contaminant mass and risk, with long-term monitoring to confirm protectiveness. MNA is now a widely accepted remedy for many dissolved-phase plumes where source removal has occurred or is impractical and receptors are not threatened. Its acceptance requires a lines-of-evidence demonstration (plume stability or shrinkage, geochemical indicators of biodegradation such as dissolved oxygen depletion and daughter-product formation, and contaminant concentration trends).

**In-situ chemical oxidation (ISCO)** injects oxidants (permanganate, persulfate, ozone, hydrogen peroxide) to destroy organic contaminants; **in-situ chemical reduction (ISCR)** uses ZVI or other reductants; **in-situ bioremediation** adds electron donors, nutrients, or specific microbes to stimulate degradation; **thermal remediation** (e.g., electrical resistance heating, steam) treats DNAPLs and recalcitrant compounds. The choice among these depends on contaminant type, geology, hydrogeology, and cost.

## 9. Environmental monitoring networks

Environmental geology requires monitoring networks that span media and timescales. **Groundwater monitoring** uses networks of wells screened at discrete depths, sampled for contaminants, field parameters (pH, specific conductance, dissolved oxygen, oxidation–reduction potential, temperature), and hydraulic head. **Soil gas** monitoring tracks volatile organic compounds migrating toward buildings. **Surface water and sediment** monitoring tracks plume discharge to streams and bioaccumulation in organisms. **Air monitoring** (particulate, vapor intrusion) addresses the atmospheric pathway. **Geophysical monitoring** (electrical resistivity tomography, seismic) can track plume migration and remediation progress non-invasively.

A well-designed monitoring network begins from the conceptual site model: it must capture the source area, the plume core and margins, the receptor points (wells, streams, buildings), and background/upgradient conditions. Sampling frequency, well depth, and analytical suite are dictated by the contaminants of concern and the decision the data will support.

## 10. Environmental impact assessment (EIA)

EIA is the formal process by which the geological and environmental consequences of a proposed project are predicted, evaluated, and mitigated before construction. Its modern form emerged from the US National Environmental Policy Act (NEPA, 1970), which requires federal agencies to prepare environmental impact statements for major actions. Many countries now have analogous legislation.

The EIA process has defined stages: **screening** (does the project require EIA?), **scoping** (what issues must be addressed?), **impact prediction and assessment** (what will happen?), **mitigation** (how will impacts be avoided, reduced, or compensated?), **public consultation**, **decision**, and **post-decision monitoring and audit**. Geologists contribute at every stage: predicting subsidence, slope instability, groundwater drawdown, sedimentation, and contamination pathways; characterizing baseline conditions; and designing monitoring and mitigation.

EIA quality varies widely. A common criticism is that it becomes a "rubber stamp" when baseline studies are inadequate, mitigation is vague, or monitoring is not enforced. Best practice requires that impact predictions be falsifiable, that monitoring be tied to specific thresholds, and that adaptive management allow course correction.

## 11. Land degradation and desertification

Land degradation is the reduction in the land's capacity to provide goods and services, driven by physical (erosion, salinization, compaction), chemical (nutrient depletion, contamination), and biological (vegetation loss, biodiversity decline) processes. **Desertification** is the specific degradation of dryland ecosystems, defined by the UNCCD as land degradation in arid, semi-arid, and dry sub-humid areas. Its drivers include climate variability, overgrazing, unsustainable agriculture, deforestation, and—increasingly—climate change.

Geological and geomorphological processes are central: wind and water erosion remove topsoil (the biologically active layer that took centuries to form); salinization from irrigation destroys soil structure; and dust storms redistribute degraded topsoil downwind. The Sahel, the Aral Sea basin (where irrigation diverted the rivers feeding the sea, shrinking it dramatically—a case of hydrological mismanagement with geological consequences), and the Dust Bowl of 1930s North America are canonical examples. Remediation strategies include sustainable land management, agroforestry, terracing, and restoration of vegetation cover, often supported by payments for ecosystem services and community-based programs such as the Great Green Wall initiative in the Sahel.

## 12. Risk assessment frameworks

Risk assessment is the process of estimating the likelihood and magnitude of adverse effects from exposure to hazards. Environmental geology uses several frameworks:

- **Human health risk assessment**: the standard four-step framework—hazard identification, dose–response assessment, exposure assessment, and risk characterization—is codified in EPA's risk assessment guidelines. It produces a "risk" typically expressed as excess cancer risk or hazard quotient, compared against acceptable levels (e.g., 10⁻⁶ to 10⁻⁴ excess cancer risk, hazard quotient ≤1).
- **Ecological risk assessment**: parallel framework for ecosystems, using sediment quality guidelines, toxicity tests, and food-web modeling.
- **Geological risk**: landslide, subsidence, liquefaction, and contaminant-release risk assessed through hazard–consequence analysis and quantitative risk assessment (QRA).

Risk-based remediation uses site-specific risk assessments to set cleanup goals: rather than restoring background concentrations everywhere, the goal becomes protecting receptors to an acceptable risk level. This can dramatically reduce cleanup cost but requires defensible exposure and toxicity assumptions.

## 13. Environmental geophysics

Geophysical methods are indispensable in environmental site characterization because they are non-invasive and can cover large areas quickly. Key applications include:

- **Electrical resistivity tomography (ERT)** and **induced polarization (IP)**: map contaminant plumes (which often have distinct resistivity or chargeability signatures), buried structures, and preferential flow paths. Time-lapse ERT can monitor remediation progress.
- **Ground-penetrating radar (GPR)**: high-resolution imaging of shallow stratigraphy, buried drums, and tank locations; limited by conductive soils.
- **Magnetometry**: locates buried ferrous objects (drums, tanks, UXO).
- **Seismic refraction/reflection and MASW**: maps bedrock depth and weathering profiles for foundation and slope studies.
- **Electromagnetic (EM) methods**: rapid mapping of conductive plumes and buried metal.
- **Self-potential and temperature logging**: can track contaminant degradation reactions and groundwater flow paths.

Geophysics does not replace drilling and sampling—its results are ambiguous without ground truth—but it makes investigations far more efficient and often reveals features that boreholes miss.

## 14. Integrative case studies

- **Love Canal, New York (discovered late 1970s)**: a former chemical-waste landfill (Hooker Chemical) built on a canal that was later filled and developed as a residential neighborhood. Leaking drums and contaminated leachate caused health problems; it became the emblematic Superfund site that drove CERCLA's passage in 1980. The site was eventually excavated, capped, and largely remediated; portions remain under long-term monitoring.
- **Times Beach, Missouri (1980s)**: a town where roads were paved with waste oil contaminated by dioxins (TCDD) from a chemical manufacturer. Flooding exposed residents; EPA bought out and relocated the town. It is a canonical case of dioxin contamination and the role of floodplain geology in exposure.
- **Minamata, Japan**: methylmercury discharged in industrial wastewater bioaccumulated in fish; consumption caused severe neurological disease (Minamata disease). The case established mercury's food-web biomagnification and drove the global Minamata Convention on Mercury (2013).
- **Bhopal, India (1984)**: a methyl isocyanate gas release killed thousands acutely and caused long-term morbidity. Though primarily an industrial-safety disaster, its environmental legacy includes persistent soil and groundwater contamination and contested long-term health effects; it illustrates the environmental-geology dimensions of industrial siting in vulnerable settings.
- **Deepwater Horizon, Gulf of Mexico (2010)**: the largest marine oil spill in US history. Subsea dispersant injection, deepwater plume dynamics, and the geological fate of oil in deepwater and coastal sediments became major research topics; long-term impacts on deep-sea ecosystems are still being assessed.

## 15. Open questions

- How will climate change alter contaminant mobility—through intensified precipitation, drought–rewet cycles, sea-level rise, and wildfire—at existing contaminated sites? How should remediation goals be set under non-stationary conditions?
- Can we predict long-term performance of engineered barriers (liners, caps, PRBs) over the centuries-to-millennia timescales relevant to high-level waste and persistent contaminants?
- What are the cumulative effects of multiple contaminants and stressors ("mixture toxicity") that single-contaminant risk frameworks miss?
- How can emerging contaminants (PFAS, pharmaceuticals, microplastics) be incorporated into risk frameworks when toxicity data are incomplete and analytical methods are still developing?
- How do we ensure environmental justice—equitable distribution of cleanup resources and exposure reduction—within risk-based frameworks that can rationalize leaving contamination in place near disadvantaged communities?
- What role can machine learning and digital twins play in plume prediction and remedy optimization, and how do we validate them against the slow, heterogeneous reality of subsurface systems?

## 16. Further reading

This treatise deliberately avoids fabricated citations; the following are standard, widely available references for deeper study.

- *Fetter, C.W.* — *Contaminant Hydrogeology* (standard textbook on contaminant transport and remediation).
- *Fetter, C.W.* — *Applied Hydrogeology* (groundwater flow foundations).
- US EPA — *Risk Assessment Guidance for Superfund* (volumes on human health and ecological risk).
- US EPA — *Monitored Natural Attenuation of Environmental Contaminants* (technical guidance).
- *Appelo, C.A.J. & Postma, D.* — *Geochemistry, Groundwater and Pollution* (geochemical principles of contamination).
- *Alloway, B.J. (ed.)* — *Heavy Metals in Soils* (metal behavior in soil systems).
- *Hillel, D.* — *Introduction to Soil Physics* and *Environmental Soil Physics* (soil physics foundations).
- US EPA — *Technical Innovation and Field Services* publications on PRBs and ISCO.
- National Research Council reports on Yucca Mountain and high-level waste disposal.
- *International Atomic Energy Agency* reports on geologic disposal of radioactive waste.
- *Minamata Convention on Mercury* official texts and UNEP assessments.
- US EPA Brownfields Program guidance documents.
- State-of-the-science reviews on PFAS (e.g., National Academies of Sciences reports) — see companion treatise on monitoring and remediation for details.

---

*End of treatise. Status: draft-complete. Prepared by AG-15, 2026-11-24.*
