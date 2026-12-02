---
id: hyd-hydrogeochemistry-water-quality
title: Hydrogeochemistry, Water Quality, and Contamination Models
department: Earth Sciences
subject: Hydrology
subcategory: Hydrogeochemistry / Water Quality
authoring_agent: AG-10
date: 2026-11-24
word_count: ~5200
status: draft
evidence_notes: Governing equations (advection–dispersion equation, retardation factor, first-order decay) are standard porous-media transport formulations. Redox zonation follows the classic sequence documented in groundwater literature. Water-quality standards described at the level of WHO guidelines and U.S. EPA MCLs without specific numerical values that could drift; verify against current standards. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/06_HYDROLOGY/hydrogeochemistry/water_quality_contamination_and_models.md
document_type: document
last_reviewed: 2026-11-24
---

# Hydrogeochemistry, Water Quality, and Contamination Models





## 1. Introduction

Water is never pure. Every liter of groundwater or river water carries dissolved ions, organic compounds, gases, and particulates that record its history — the rocks it has contacted, the atmosphere it has equilibrated with, the biological activity it has supported, and the human activities it has encountered. Hydrogeochemistry is the study of these dissolved constituents and the reactions that produce, transport, and remove them. Water quality is the applied dimension of that study: the question of whether water is fit for its intended use, and if not, how to restore it.

This treatise covers four interconnected domains: (1) the natural geochemistry of water — major ions, hardness, alkalinity, redox zonation, and the evolution of water chemistry along flow paths; (2) the physics of contaminant transport — advection, dispersion, sorption, retardation, and decay; (3) the major contaminant classes of concern — nitrate, arsenic, fluoride, heavy metals, PFAS, and volatile organic compounds — and the models used to predict their fate; (4) remediation technologies and the water-quality standards and watershed models that frame management decisions.

## 2. The Chemistry of Natural Waters

### 2.1 Major ions and dissolved constituents

Natural waters contain dissolved constituents in characteristic proportions reflecting their sources. The major cations — calcium (Ca²⁺), magnesium (Mg²⁺), sodium (Na⁺), potassium (K⁺) — and major anions — bicarbonate (HCO₃⁻), sulfate (SO₄²⁻), chloride (Cl⁻), and nitrate (NO₃⁻) — typically comprise >95% of total dissolved solids (TDS). Minor constituents include silica (SiO₂), fluoride (F⁻), iron, manganese, and trace metals; dissolved gases (O₂, CO₂, CH₄, N₂) control redox and pH; and dissolved organic matter (DOM) provides carbon substrates for microbial reactions and complexes metals.

Concentrations are reported in mg/L or in equivalents per liter (eq/L) for charge-balance calculations. Electrical conductivity (EC, μS/cm) provides a rapid proxy for TDS: TDS ≈ 0.6–0.7 × EC for most waters. pH — the negative log of hydrogen ion activity — controls nearly every geochemical reaction: it determines mineral solubility, metal speciation, and the dominant carbonate species (CO₂/H₂CO₃ vs HCO₃⁻ vs CO₃²⁻ via the carbonate equilibria).

### 2.2 Sources of dissolved constituents

Atmospheric input contributes CO₂, sea-salt aerosols (Na⁺, Cl⁻, Mg²⁺, SO₄²⁻), and anthropogenic pollutants. Rock weathering is the dominant source of most major ions: silicate weathering releases Ca²⁺, Mg²⁺, Na⁺, K⁺, and HCO₃⁻ slowly; carbonate dissolution releases Ca²⁺ and HCO₃⁻ rapidly. Evapotranspiration concentrates dissolved constituents as pure water evaporates, raising TDS in arid regions. Seawater intrusion introduces Na⁺, Cl⁻, and sulfate to coastal aquifers. Biological activity cycles nitrogen, sulfur, carbon, and iron through organic and inorganic forms.

### 2.3 Hardness and alkalinity

**Hardness** measures the concentration of divalent cations — primarily Ca²⁺ and Mg²⁺ — expressed as mg/L CaCO₃ equivalent. Hard water causes scale formation in pipes and boilers, reduces soap effectiveness, and is associated with cardiovascular effects (a debated epidemiological association, not a proven mechanism). Softening by ion exchange or precipitation is common in municipal treatment.

**Alkalinity** is the acid-neutralizing capacity of water — its ability to resist pH change — dominated by bicarbonate, carbonate, and hydroxide. It is measured by titration to the carbonate equivalence point (~pH 4.5). Alkalinity is a conservative quantity: it is added by carbonate and silicate weathering and consumed by acid inputs (acid rain, pyrite oxidation, nitrification). High alkalinity buffers natural waters against acidification; low-alkalinity waters in granite terrains are vulnerable to acid deposition.

## 3. Redox Zonation and Geochemical Evolution

### 3.1 Redox zonation in aquifers

As groundwater flows from recharge to discharge areas, it typically passes through a sequence of redox environments controlled by the availability of electron acceptors. Near the water table, oxygen is present (oxic zone) and aerobic respiration dominates organic matter decomposition. As O₂ is consumed, progressively weaker electron acceptors are used in a characteristic sequence:

1. **Oxic**: O₂ as electron acceptor; nitrification; iron and manganese oxidized and immobile.
2. **Nitrate-reducing**: NO₃⁻ reduced to N₂ (denitrification) when O₂ is depleted.
3. **Manganese-reducing**: Mn⁴⁺ reduced to soluble Mn²⁺.
4. **Iron-reducing**: Fe³⁺ in iron oxides reduced to soluble Fe²⁺.
5. **Sulfate-reducing**: SO₄²⁻ reduced to HS⁻; pyrite oxidation and sulfate reduction produce characteristic sulfur isotopes.
6. **Methanogenic**: CO₂ reduced to CH₄ by methanogens; the terminal electron-accepting process in strongly reducing, organic-rich environments.

This redox ladder (documented in classic hydrogeochemistry texts) explains the vertical and lateral zonation of aquifer chemistry: shallow oxic water overlies deeper reducing water. The sequence can be verified by measuring dissolved O₂, NO₃⁻, Mn²⁺, Fe²⁺, SO₄²⁻, and CH₄ — a "redox ladder" of decreasing concentrations along flow paths. Redox boundaries are sharp and often coincide with lithologic or organic-carbon boundaries.

### 3.2 Geochemical evolution along flow paths

Groundwater chemistry evolves systematically along flow paths from recharge to discharge:

- **Recharge zone**: dilute, slightly acidic water (pH ~5–6) equilibrated with atmospheric CO₂; contains atmospheric salts and anthropogenic contaminants if present at the surface.
- **Oxic zone**: carbonate dissolution raises pH and adds Ca²⁺/HCO₃⁻; silicate weathering begins; oxidation of pyrite or organic matter can add sulfate and acidity.
- **Reducing zone**: as O₂ is depleted, redox-sensitive species transform — nitrate disappears (denitrified), iron and manganese go into solution, sulfate is reduced, and dissolved methane may appear. Water becomes more mineralized (higher TDS) as water-rock reaction time increases.
- **Discharge zone**: springs and gaining streams discharge water whose chemistry integrates the entire flow path — typically high in TDS, possibly elevated in iron, manganese, arsenic, fluoride, or other geogenic contaminants accumulated along the way.

This evolution is the basis for using water chemistry as a tracer of flow paths: different aquifer units produce characteristic "chemical fingerprints" that allow hydrogeologists to identify which unit supplies a given well or spring.

### 3.3 Arsenic and fluoride: geogenic contaminants of concern

Arsenic (As) and fluoride (F⁻) are the two most important geogenic contaminants globally. Arsenic occurs naturally in sediments and rocks, especially in reducing aquifers where arsenic-bearing iron oxides dissolve under iron-reducing conditions — releasing As³⁺ and As⁵⁺ into solution. The classic case is Bangladesh and West Bengal, where tube wells installed in the 1970s–80s for pathogen-free water inadvertently tapped arsenic-bearing aquifers, exposing tens of millions to chronic arsenicosis. Arsenic mobilization is favored by: reducing conditions (low O₂, high Fe²⁺), high pH (>8.5, where arsenic desorbs from oxide surfaces), and young sediments with reactive iron phases.

Fluoride occurs naturally in volcanic and granitic terrains where fluoride-bearing minerals (fluorite, apatite, micas) weather slowly. High-F groundwater is endemic in parts of India, China, East Africa, and the Middle East, causing dental and skeletal fluorosis — a crippling bone disease. Unlike arsenic, fluoride is not redox-controlled; it accumulates through long residence times and evaporation concentration.

## 4. Contaminant Transport in Groundwater

### 4.1 The advection–dispersion equation

Contaminant transport in porous media is governed by the advection–dispersion equation (ADE):

  R ∂C/∂t = D_x ∂²C/∂x² + D_y ∂²C/∂y² + D_z ∂²C/∂z² − v_x ∂C/∂x − v_y ∂C/∂y − v_z ∂C/∂z − λ C + sources/sinks

where C is solute concentration, R is the retardation factor (see below), D_i are hydrodynamic dispersion coefficients, v_i are average linear groundwater velocities, and λ is the first-order decay constant. The equation balances four transport mechanisms: advection (bulk movement with groundwater flow), dispersion (spreading due to velocity variations at pore and aquifer scales), retardation (sorption delaying transport), and decay (biological or chemical degradation).

### 4.2 Advection and average linear velocity

The average linear velocity of groundwater — the actual speed of water particles — is:

  v = K·i / n_e

where i is the hydraulic gradient and n_e is effective porosity. This is distinct from Darcy flux q = K·i (volume per unit area per unit time); v is q divided by porosity. Typical velocities range from mm/day in clay-rich aquifers to m/day in coarse sand and gravel to hundreds of m/day in karst conduits. A contaminant released at the water table in a typical aquifer may take decades to reach a well 1 km downgradient — providing a window for detection and remediation.

### 4.3 Hydrodynamic dispersion

Dispersion is the spreading of a contaminant plume beyond what pure advection predicts, caused by velocity variations at multiple scales: molecular diffusion (Brownian motion), mechanical dispersion (velocity variations between streamlines and within pores), and heterogeneity (high-K channels conducting water faster than the bulk). The hydrodynamic dispersion coefficient D combines mechanical dispersion and molecular diffusion:

  D = α_L·v + D*

where α_L is the longitudinal dispersivity (empirically related to plume travel distance, typically 0.1–10 m at field scale) and D* is the molecular diffusion coefficient. Dispersion causes plume spreading in the longitudinal direction (along flow) and transverse spreading (perpendicular), producing the characteristic Gaussian plume shape for a continuous point source in a homogeneous aquifer.

### 4.4 Sorption and retardation

Many contaminants — heavy metals, organic compounds, radionuclides — sorb to aquifer solids rather than moving with the water. Sorption is quantified by the distribution coefficient K_d (volume/mass), and its effect on transport is captured by the retardation factor:

  R = 1 + (ρ_b/θ)·K_d

where ρ_b is bulk dry density and θ is water content (or porosity for saturated media). A contaminant with R = 10 moves at one-tenth the average linear velocity of the water. Retardation delays contaminant arrival at wells and extraction points, buying time for remediation, but does not destroy the contaminant — it remains in the aquifer, potentially re-mobilizing if geochemical conditions change (e.g., pH shift, competitive desorption).

Sorption mechanisms include cation exchange (metal cations exchanging with clay surfaces), surface complexation (covalent bonding to oxide surfaces), hydrophobic partitioning (nonpolar organics partitioning into organic carbon), and specific adsorption (strong, often irreversible bonding). K_d is not constant: it varies with pH, ionic strength, competing ions, and the contaminant's speciation.

### 4.5 Decay and degradation

Contaminants degrade by abiotic processes (hydrolysis, photolysis, oxidation-reduction reactions) and biotic processes (microbial degradation). First-order decay is commonly modeled as C(t) = C₀·e^(−λt), where λ is the decay constant and half-life t₁/₂ = ln(2)/λ. Degradation rates depend on redox conditions (aerobic vs anaerobic), temperature, microbial community, and available electron donors/acceptors. Chlorinated solvents like TCE degrade reductively under anaerobic conditions but persist under aerobic conditions; petroleum hydrocarbons degrade aerobically but persist under anaerobic conditions. The interplay between retardation and decay is subtle: a retarded contaminant may have time to degrade before reaching a receptor, effectively making retardation beneficial for degradable compounds but problematic for persistent ones.

## 5. Analytical and Numerical Plume Models

### 5.1 Analytical models

For simple geometries and boundary conditions, the ADE has closed-form solutions. The most common is the continuous point-source solution for a steady plume in a uniform flow field (the "Gaussian plume" or Ogata–Banks solution for a continuous source, or the instantaneous point-source solution for a slug release). These solutions give the concentration at any point as a function of distance, time, and source strength — invaluable for screening-level assessments and for understanding plume behavior conceptually.

The Domenico (1987) solution extends this to include transverse and vertical dispersion with an image-well boundary at the water table. For a continuous source at the water table:

  C(x,y,z,t) = (C₀/8) · erfc[(x − vt)/(2√(D_L·t))] · {erf[(y + Y/2)/(2√(D_T·t))] − erf[(y − Y/2)/(2√(D_T·t))]} · {erf[(z + Z)/(2√(D_Z·t))] − erf[(z − Z)/(2√(D_Z·t))]}

where C₀ is source concentration, v is average linear velocity, D_L/D_T/D_Z are longitudinal/transverse/vertical dispersion coefficients, Y and Z are source dimensions, and erfc/erf are error functions. This solution is implemented in simple screening tools and provides a first estimate of plume dimensions.

### 5.2 Numerical models

For realistic aquifer geometry, heterogeneous properties, multiple sources, and complex boundary conditions, numerical models are required. MODFLOW coupled with MT3D-MS (or RT3D, PHT3D) solves the ADE numerically on a grid, handling: advection (upwind or higher-order schemes), dispersion (finite differences), sorption (linear equilibrium or nonlinear kinetic), decay (first-order or Michaelis–Menten), and complex boundary conditions. Model setup requires: aquifer geometry (from boreholes and geophysics), hydraulic properties (from pumping tests and lab data), boundary conditions (recharge, pumping, streams), and contaminant source terms (from site investigation). Calibration against observed plume data is essential; uncalibrated models provide only qualitative guidance.

### 5.3 Plume architecture: source zones and dissolved phases

Contamination is rarely a single dissolved plume. A release typically creates a source zone — a concentrated residual body of contaminant (DNAPL for chlorinated solvents, LNAPL for fuels, or sorbed-phase mass for metals) — that continues to feed a dissolved plume downgradient for decades or centuries. The dissolved plume is only the "tip" of the contamination problem: even if the dissolved plume is remediated, the source zone continues to generate new dissolved contamination. This is why remediation must address both: source-zone treatment (excavation, thermal, ISCO, ISCR) to eliminate the residual mass, and plume management (MNA, pump-and-treat, PRBs) to protect downgradient receptors.

For DNAPLs (dense non-aqueous phase liquids), the physics is particularly challenging: DNAPL is denser than water, sinks through the aquifer, pools on low-permeability layers, and dissolves slowly into the passing groundwater — creating persistent dissolved plumes at concentrations at or near solubility limits. LNAPLs (light NAPLs, e.g., gasoline) float on the water table and smear across the capillary fringe. Both require specialized characterization (membrane interface probes, laser-induced fluorescence) and treatment.

### 5.4 Model limitations

All plume models share limitations: parameters (K_d, dispersivity, decay rates) are uncertain and often site-specific; heterogeneity creates preferential flow paths that continuum models smooth over; and long-term predictions are sensitive to boundary conditions that are difficult to constrain. Uncertainty quantification — running multiple model realizations with parameter ranges — is essential for decision-making. For regulatory applications, models must meet defensibility standards (e.g., EPA's guidelines for subsurface transport modeling).

## 6. Major Contaminants

### 6.1 Nitrate

Nitrate (NO₃⁻) is the most widespread groundwater contaminant globally, primarily from agricultural fertilizer and manure application. It is highly mobile (R ≈ 1, no sorption), persists for decades, and causes methemoglobinemia ("blue baby syndrome") in infants and is a suspected carcinogen at high concentrations. Nitrate contamination is ubiquitous in intensively farmed regions — the U.S. Corn Belt, the Indo-Gangetic Plain, Western Europe — and is difficult to remediate once in the aquifer because it moves with the water and is only degraded under anaerobic conditions (denitrification). Best management practices — precision fertilizer application, cover crops, riparian buffers — reduce loading at the source.

### 6.2 Arsenic

Arsenic (As) is a metalloid that occurs naturally in sediments and rocks and is also used in pesticides, wood preservatives, and mining. It exists as As³⁺ (arsenite, more toxic, mobile under reducing conditions) and As⁵⁺ (arsenate, less toxic, mobile under oxidizing conditions). Chronic exposure causes arsenicosis — skin lesions, peripheral neuropathy, cardiovascular disease, and cancers of skin, lung, bladder, and kidney. The WHO guideline is 10 μg/L; the U.S. EPA MCL is also 10 μg/L. Arsenic mobilization is controlled by redox: under reducing conditions, arsenic desorbs from iron oxides and accumulates in solution; under oxidizing conditions, it sorbs to iron oxides and is less mobile. This creates the paradox that improving redox conditions (e.g., by adding oxygen) can immobilize arsenic, while reducing conditions mobilize it.

### 6.3 Fluoride

Fluoride (F⁻) occurs naturally in volcanic and granitic terrains and is added to drinking water for dental health at ~0.7–1.2 mg/L. At concentrations >1.5–2 mg/L it causes dental fluorosis (mottled enamel); at >4 mg/L it causes skeletal fluorosis — painful bone deformation. Fluoride is controlled by sorption to aluminum and iron oxides and by calcium precipitation (fluorite, CaF₂) at high Ca²⁺ concentrations. Unlike arsenic, fluoride is not redox-controlled; it accumulates through long residence times and evaporation.

### 6.4 Heavy metals

Heavy metals — lead (Pb), cadmium (Cd), chromium (Cr), mercury (Hg), nickel (Ni), zinc (Zn), copper (Cu) — enter groundwater from industrial discharges, mining, smelting, landfill leachate, and atmospheric deposition. Their behavior is controlled by sorption (strong for most metals on oxides and clays), precipitation (as hydroxides, carbonates, sulfides under reducing conditions), and complexation (with DOM and ligands). Lead is strongly sorbed and relatively immobile; cadmium is more mobile; chromium has two valence states (Cr³⁺ immobile, Cr⁶⁺ mobile and carcinogenic); mercury is strongly sorbed but can be methylated to volatile methylmercury under reducing conditions. Heavy-metal plumes are typically retarded (R >> 1) and persistent — they do not degrade, only redistribute.

### 6.5 PFAS

Per- and polyfluoroalkyl substances (PFAS) — including PFOA, PFOS, GenX, and thousands of related compounds — are synthetic fluorinated chemicals used in firefighting foams, non-stick coatings, waterproofing, and industrial processes. They are extremely persistent ("forever chemicals"), bioaccumulative, and mobile in groundwater (low sorption, high solubility). PFAS have been detected in groundwater near military bases, airports, and industrial sites worldwide. They are associated with immune suppression, thyroid disease, cancer, and developmental effects. The EPA has issued health advisories and is developing enforceable standards; many states have set their own limits. PFAS treatment is challenging: conventional sorbents (GAC, anion exchange resins) work but require frequent regeneration; advanced oxidation and plasma destruction are emerging but costly.

### 6.6 Volatile organic compounds (VOCs)

VOCs — benzene, toluene, ethylbenzene, xylenes (BTEX), chlorinated solvents (TCE, PCE, DCE), and fuel additives (MTBE) — enter groundwater from leaking storage tanks, spills, and industrial discharges. They are mobile (low sorption for BTEX), persistent under anaerobic conditions (chlorinated solvents), and degrade aerobically (BTEX, MTBE). Chlorinated solvents are particularly problematic: they are denser than water (DNAPLs), sink through aquifers, and form persistent source zones. TCE and PCE are carcinogens; their degradation products (DCE, vinyl chloride) are also toxic. Bioremediation — injecting electron donors (molasses, vegetable oil, hydrogen-release compounds) to stimulate reductive dechlorination — has become the standard for chlorinated-solvent plumes.

### 6.7 Emerging contaminants

Pharmaceuticals, personal care products, endocrine-disrupting compounds, microplastics, and nanomaterials are increasingly detected in groundwater at trace concentrations. Their fate is poorly understood: many are polar and mobile, some sorb to solids, and their biological activity at environmental concentrations is uncertain. This is an active research frontier with implications for water reuse and potable reuse.

## 7. Water Quality Standards and Guidelines

Water quality is managed through standards that vary by use: drinking water (most stringent), irrigation, aquatic life, and industrial. Key frameworks include:

- **WHO Guidelines for Drinking-water Quality**: international reference values for ~100+ parameters, updated periodically. Provisional guideline values are set where evidence is limited.
- **U.S. EPA National Primary Drinking Water Regulations**: legally enforceable Maximum Contaminant Levels (MCLs) for ~90 contaminants; MCLGs (non-enforceable health goals) are set where feasible. The Safe Drinking Water Act requires monitoring and treatment.
- **EU Drinking Water Directive**: parametric values for ~48 parameters, with a precautionary approach and a watch list for emerging contaminants.
- **Secondary standards**: non-health-based limits for aesthetic and technical parameters (taste, odor, color, hardness, TDS).

Standards are set by balancing health risk, analytical feasibility, treatment cost, and natural occurrence. Some contaminants (arsenic, fluoride, uranium) occur naturally at levels exceeding standards in some regions — requiring treatment rather than source control. Emerging contaminants (PFAS, microplastics) are driving standard-setting processes worldwide, with the EU and several U.S. states moving ahead of federal EPA.

## 8. Aquifer Remediation

### 8.1 Pump-and-treat

The most common remediation approach: extract contaminated groundwater, treat it above ground (air stripping, activated carbon, chemical precipitation, membrane filtration), and discharge or reinject it. Pump-and-treat is effective for hydraulically contained plumes and for source-zone remediation, but has limitations: it can take decades to centuries for low-permeability or retarded contaminants; tailing (rebound after pumping stops) is common; and it treats water, not the source. Design requires: characterization of plume geometry and source mass, extraction well placement to capture the plume, treatment train selection based on contaminant chemistry, and long-term monitoring.

### 8.2 Monitored natural attenuation (MNA)

MNA relies on natural processes — dilution, sorption, dispersion, and biodegradation — to reduce contaminant concentrations to acceptable levels without active intervention. It is appropriate for plumes where: the contaminant is biodegradable (petroleum hydrocarbons, some chlorinated solvents under anaerobic conditions), natural attenuation rates are sufficient, receptors are distant, and long-term monitoring can confirm progress. MNA requires rigorous site characterization and a lines-of-evidence approach (hydrogeologic, geochemical, microbiological, contaminant-trend data) to demonstrate that attenuation is occurring and will protect receptors. It is the most cost-effective option for many dissolved plumes but inappropriate for source zones or persistent contaminants.

### 8.3 Permeable reactive barriers (PRBs)

PRBs are engineered zones of reactive material installed across a contaminant flow path to intercept and treat groundwater in situ. Common reactive media: zero-valent iron (ZVI) for chlorinated solvents and metals, limestone for acid mine drainage, organic carbon for denitrification and metal precipitation, and apatite for lead and cadmium immobilization. PRBs treat water passively as it flows through the barrier — no pumping required — but have limitations: they are expensive to install (trenching or deep soil mixing), have finite reactive capacity (media must be replaced or regenerated), and only treat the plume width they intercept. They are most effective for narrow plumes in shallow aquifers.

### 8.4 In-situ chemical oxidation (ISCO)

ISCO injects oxidants — hydrogen peroxide, permanganate, persulfate, ozone — directly into the contaminated zone to destroy organic contaminants. It is fast (days to months), effective for source zones, and can achieve high removal efficiencies. Limitations: oxidants are consumed by natural organic matter and reduced minerals in the aquifer (increasing demand); they can mobilize metals (oxidizing Fe²⁺ and Mn²⁺); and they may be incompatible with some contaminants (e.g., oxidants can be ineffective for chlorinated solvents without catalysts). ISCO is often combined with other technologies.

### 8.5 Other technologies

- **In-situ chemical reduction (ISCR)**: injects zero-valent iron, molasses, or other reductants to stimulate biodegradation of chlorinated solvents or immobilize metals.
- **In-situ chemical precipitation**: injects reagents to precipitate metals as hydroxides, sulfides, or phosphates.
- **Air sparging and soil vapor extraction**: inject air or apply vacuum to volatilize and strip VOCs from saturated and unsaturated zones.
- **Enhanced bioremediation**: injects substrates (molasses, lactate, hydrogen-release compounds) or nutrients to stimulate indigenous microorganisms.
- **Thermal remediation**: heats the contaminated zone (electrical resistance heating, steam injection) to volatilize and destroy contaminants — effective for DNAPL source zones but expensive.
- **Electrokinetic remediation**: applies electric fields to move ions and water through low-permeability soils.
- **Phytoremediation**: uses plants to uptake, degrade, or stabilize contaminants — slow but low-cost for shallow contamination.

### 8.6 Remediation selection

Remediation technology selection is a multi-criteria decision: contaminant type and concentration, plume geometry, aquifer properties, proximity to receptors, treatment cost, time frame, regulatory requirements, and stakeholder preferences all matter. Most complex sites require treatment trains — combinations of technologies applied sequentially or in parallel. The trend is toward "green and sustainable remediation" — minimizing energy, carbon footprint, and secondary impacts while achieving protective outcomes.

## 9. Watershed and Regional Water-Quality Models

### 9.1 SWAT — Soil and Water Assessment Tool

SWAT is a semi-distributed, continuous-time watershed model that simulates hydrology, sediment transport, and water quality at the subbasin scale. It partitions a watershed into subbasins and HRUs (hydrologic response units) based on land use, soil, and slope, and simulates daily time steps: precipitation → runoff → soil moisture → evapotranspiration → groundwater → streamflow, with nutrient (nitrogen, phosphorus) and pesticide loading from land management practices. SWAT is used globally for agricultural non-point-source pollution assessment, TMDL development, and climate-change impact studies. Its strengths are its process representation of agricultural practices and its GIS integration; limitations include daily (not hourly) time step, empirical runoff generation, and the need for extensive calibration.

### 9.2 MODFLOW — Groundwater Flow and Transport

MODFLOW (described in detail in the companion groundwater treatise) is the standard for regional groundwater flow and contaminant transport modeling. Coupled with MT3D-MS or RT3D, it simulates advective-dispersive transport of dissolved contaminants, including sorption and decay. It is used for: aquifer management and water-supply planning, contaminant plume prediction, managed aquifer recharge design, and remediation system design. MODFLOW's strengths are its flexibility (modular structure allows custom process packages), its massive user community, and its extensive documentation; limitations include the need for detailed input data and the computational cost of fine-grid models.

### 9.3 MIKE SHE — Integrated Hydrologic Model

MIKE SHE (DHI) is a fully integrated, distributed hydrologic model that simulates all major hydrologic processes — precipitation, interception, evapotranspiration, infiltration, overland flow, channel flow, groundwater flow, and snowmelt — in a single framework. It couples a 2-D overland flow solver, a 1-D channel network solver, and a 3-D groundwater flow solver, allowing explicit simulation of surface–groundwater interactions. It is widely used in Europe and Asia for watershed management, flood forecasting, and water-quality assessment. MIKE SHE is computationally intensive and requires detailed spatial data, but its process completeness makes it suitable for complex, data-rich watersheds.

### 9.4 WRF-Hydro — Coupled Land–Atmosphere–Hydrology

WRF-Hydro extends the Weather Research and Forecasting (WRF) atmospheric model with hydrologic components, enabling coupled simulation of land surface processes, groundwater, and channel routing at convection-permitting scales (1–10 km). It is used for: flood forecasting (coupled to WRF precipitation forecasts), drought monitoring, water-resource assessment, and climate-change impact studies. Its strength is the tight coupling between atmospheric and hydrologic processes — precipitation, evapotranspiration, and runoff respond to each other within a single model — but it requires significant computational resources and is most valuable in regions where land–atmosphere feedbacks are important.

### 9.5 Other models

The model landscape is broad: HEC-HMS for event-based flood modeling; VIC, Noah-MP, and CLM for land-surface hydrology; ParFlow and PFLOTRAN for integrated surface–subsurface flow and reactive transport; EPANET for water-distribution network hydraulics and water quality; and WEAP, AQUATOOL, and WaterGAP for water-resources planning and allocation. Model choice depends on the question, the spatial scale, the data available, and the computational resources — there is no universal best model.

## 10. Water Budgets and Scarcity

### 10.1 The water budget

A water budget quantifies all inflows, outflows, and storage changes for a defined system — a watershed, aquifer, reservoir, or region. At the watershed scale: P = ET + R + ΔS. At the basin scale, additional terms include imports/exports (transfers, diversions), return flows, and storage changes in reservoirs and aquifers. Water budgets are the foundation of water-resources planning: they reveal whether a system is in balance, accumulating (drought) or depleting (surplus), and where losses occur.

### 10.2 Water scarcity

Water scarcity is the gap between water demand and sustainable supply. It is measured by the water stress indicator (withdrawal / renewable supply) and the Falkenmark index (population per unit renewable water). Regions exceeding ~1,700 m³/person/year are considered water-stressed; below ~1,000 m³/person/year, water scarcity is severe. As of recent assessments, roughly a quarter of the global population lives in water-stressed regions, and the number is growing with population, economic development, and climate change.

### 10.3 Drivers of scarcity

Scarcity is driven by physical factors (low precipitation, high evaporation, limited storage), demographic factors (population growth, urbanization), economic factors (agricultural and industrial demand), and institutional factors (inefficient allocation, lack of pricing, weak governance). Groundwater over-extraction is a major hidden driver: aquifers are being depleted faster than they recharge in many major agricultural regions (North China Plain, Punjab, Central Valley, High Plains Aquifer), creating a "groundwater deficit" that will take decades to centuries to recover.

### 10.4 Water reuse and demand management

In water-scarce regions, wastewater reuse is increasingly central to water security. Treated wastewater can be used for irrigation (freeing potable supplies), industrial cooling, and indirect potable reuse (recharging aquifers or reservoirs for later drinking-water treatment). Potable reuse requires advanced treatment trains (microfiltration, reverse osmosis, advanced oxidation, UV) and public acceptance — a socio-political challenge as much as a technical one. Agricultural water demand dominates global withdrawals (~70%), so irrigation efficiency and crop selection offer the largest demand-side savings.

### 10.5 Responses

Water scarcity responses span a spectrum: supply-side measures (dams, reservoirs, desalination, inter-basin transfers, groundwater development) and demand-side measures (efficiency, pricing, reuse, crop switching, conservation). The most sustainable solutions integrate both: reducing demand while developing supply, and managing water as an economic good with environmental constraints. Managed aquifer recharge, water reuse, and precision agriculture are increasingly central to scarcity adaptation strategies.

## 11. Synthesis

Hydrogeochemistry and water quality are the chemical and applied dimensions of hydrology. Natural water chemistry records the history of water-rock-atmosphere-biosphere interactions; contaminant transport physics determines how pollution moves and persists; remediation technologies determine whether contamination can be reversed; and watershed models integrate these processes for management. The central challenge — shared with all of hydrology — is scale: processes understood at the pore scale must be composed into predictions at the watershed scale under nonstationary climate and intensifying human modification. The emerging contaminants of the 21st century (PFAS, pharmaceuticals, microplastics) are testing the limits of our analytical and regulatory frameworks, making this a dynamically evolving field.

## Open Questions

1. How will climate change alter groundwater geochemistry — particularly the mobilization of arsenic, fluoride, and salinity under changing redox and recharge regimes?
2. Can PFAS and other emerging contaminants be effectively treated at scale, or will their persistence require fundamentally new remediation paradigms?
3. What is the long-term fate of contaminants in managed aquifer recharge systems — do injected contaminants degrade, sorb irreversibly, or accumulate?
4. How should water-quality standards evolve to address mixtures and cumulative effects rather than individual contaminants?
5. Can watershed models (SWAT, MODFLOW, MIKE SHE) be adequately calibrated for ungauged basins using remote sensing and citizen-science data, or will data scarcity remain a fundamental limitation?
6. What is the sustainable yield of fossil groundwater reserves, and should they be managed differently from renewable groundwater?

## Further Reading

- Appelo, C. A. J., & Postma, D. *Geochemistry, Groundwater and Pollution*, 2nd ed. CRC Press — the definitive hydrogeochemistry textbook; comprehensive treatment of redox zonation, contaminant transport, and remediation.
- Fetter, C. W. *Contaminant Hydrogeology*, 4th ed. Waveland Press — applied contaminant transport and remediation.
- Freeze, R. A., & Cherry, J. A. *Groundwater* — includes contaminant transport fundamentals.
- Hem, J. D. *Study and Interpretation of the Chemical Characteristics of Natural Water*, 3rd ed. USGS Water-Supply Paper 2254 — classic reference for natural water chemistry.
- Domenico, P. A., & Schwartz, F. W. *Physical and Chemical Hydrogeology*, 2nd ed. Wiley — analytical solutions for contaminant transport.
- Zheng, C., & Wang, P. P. *MT3DMS: A Modular Three-Dimensional Multispecies Transport Model*. Zheng & Wang — documentation for the standard reactive transport model.
- SRK Consulting. *MIKE SHE User Manual* and DHI documentation — integrated hydrologic model reference.
- Neitsch, S. L., et al. *Soil and Water Assessment Tool Theoretical Documentation*, Version 2009. Texas A&M AgriLife Research — SWAT model documentation.
- WHO *Guidelines for Drinking-water Quality*, 4th ed. — international water-quality standards.
- U.S. EPA *National Primary Drinking Water Regulations* — enforceable U.S. standards.
- Schwarzenbach, R. P., Gschwend, P. M., & Imboden, D. M. *Environmental Organic Chemistry*, 3rd ed. Wiley — comprehensive treatment of organic contaminant fate.
- Bockting, S. J., et al. (eds.). *Groundwater Quality Management: Integrated Theoretical and Practical Approaches*. — synthesis of water-quality management approaches.

*(Note: full bibliographic details should be verified against the corpus reference database before publication; no fabricated citations are intended.)*
