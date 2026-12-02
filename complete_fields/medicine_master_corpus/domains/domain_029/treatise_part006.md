---
title: "DOMAIN 029 — MEDICAL PARASITOLOGY, MYCOLOGY AND TROPICAL INFECTIONS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_029/treatise_part006.md
document_type: treatise
last_reviewed: 2026-11-30
department: "VI — Microbiology and Infectious Diseases"
domain: 029 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 006"
blueprint_reference: "`blueprint/department_06_microbiology.md`"
---
# DOMAIN 029 — MEDICAL PARASITOLOGY, MYCOLOGY AND TROPICAL INFECTIONS

## Treatise on the Biology, Diagnosis and Management of Parasitic, Fungal and Neglected Tropical Diseases

**Department:** VI — Microbiology and Infectious Diseases
**Domain:** 029 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 006
**Blueprint reference:** `blueprint/department_06_microbiology.md`

---

## TREATISE — PART 006: TRANSMISSION DYNAMICS, VECTOR BIOLOGY AND ELIMINATION SCIENCE

*Deepening installment for Chapters 2 (life cycles, vectors, geography), 20 (epidemiology/control) and 21 (emerging threats — elimination science arm). Covers vector competence and capacity, reproduction-number theory, vector-control methods in detail, the control–elimination–eradication framework with WHO certification, disease-by-disease elimination programs, and a full deep-dive on dracunculiasis (Guinea worm) near-eradication including zoonotic reservoirs. Companion diagnostics deep-dive is Part 005; organism biology lives in Parts 003–004.*

---

## 2.7 Vector Biology in Depth — Competence, Capacity and the Mathematics of Transmission

### 2.7.1 Vector competence — the biological gate

Vector competence is the **proportion of blood meals taken from an infectious host that result in the vector becoming capable of transmitting** — it combines susceptibility to infection, permissiveness for parasite development, and onward transmissibility.

- ***Plasmodium* in *Anopheles*** — competence is temperature-dependent: *P. falciparum* sporogony requires ~10–14 days at optimal temperature (~25–30 °C) and fails above ~40 °C and below ~16 °C; *P. vivax* develops faster (~8–10 days) → vivax transmission extends to cooler highland margins where falciparum cannot persist. Species differ: *An. gambiae* complex, *An. funestus*, *An. arabiensis* are highly competent; many *Anopheles* species feed on animals and contribute little human transmission — **anthropophily (human-biting preference) is as important as competence**.
- **Sandflies and *Leishmania*** — competence varies by *Phlebotomus*/*Lutzomyia* species; *L. donovani* development requires ~7–10 days; parasites must survive the blood-meal→midgut→proboscis migration (blocked by peritrophic matrix and immune responses — *Leishmania* lipophosphoglycan is a key virulence factor).
- **Triatomines and *T. cruzi*** — competence is high (~30–60% of bugs feeding on parasitemic hosts become infected); the bug's hindgut is the transmission site (metacyclic trypomastigotes in feces, rubbed into bite wound or mucosa); bugs also transmit via coprophagy.
- **Tsetse and *T. brucei*** — *Glossina* spp. are obligate biological vectors; parasite must complete ~2-week development in fly midgut/salivary glands; tsetse longevity (months) permits it; riverine species (*G. palpalis* group → gambiense) vs savanna species (*G. morsitans* group → rhodesiense) define the two disease forms.
- **Blackflies and *Onchocerca*** — *Simulium* larvae in fast-flowing rivers; microfilariae ingested during blood meal develop ~7–14 days; blackfly longevity ~2–4 weeks sets the extrinsic incubation; larviciding targets the aquatic larval stages in rivers.
- **Snails and schistosomes** — "competence" is **cercarial output**: a single infected *Biomphalaria*/*Bulinus*/*Oncomelania* snail releases hundreds–thousands of cercariae daily for months; snail infection prevalence in the environment (not biting rate) drives transmission. *S. mansoni* snails (*Biomphalaria*) vs *S. haematobium* (*Bulinus*) occupy different aquatic niches → different control strategies.
- **Copepods and *Dracunculus*** — *Cyclops* water fleas ingest *Dracunculus* larvae (L3); human drinks water containing infected copepod → larva penetrates gut → adult female develops over ~10–14 months → emerges through skin. No multiplication in copepod — mechanical transmission.
- **Ticks and tick-borne parasites** — *Babesia* (transstadial + transovarial in *Ixodes*), *Theileria* in cattle (cross-domain veterinary); tick competence is high but geographic range limited.

### 2.7.2 Vectorial capacity — the quantitative chain

Vectorial capacity (C) measures the **rate of infectious bites generated per infected host per day** in a fully susceptible population. The Ross-Macdonald formulation:

```
C = m · a² · pⁿ · (−ln p) / (−ln(1−p)) · g
```

where m = vector density relative to humans, a = daily biting rate, p = daily vector survival probability, n = extrinsic incubation period (days), g = vector competence (fraction of bites producing infection). Key implications:

- **Survival is exponentially penalized** — pⁿ means a vector must survive n days post-infection; doubling the daily death rate can reduce capacity by an order of magnitude. This is why **any intervention that kills adult vectors** (LLINs, IRS, attractive toxic sugar baits) or shortens their lifespan has outsized effect.
- **Biting rate is squared** — interventions reducing biting frequency (nets, repellents, housing) have double leverage.
- **Extrinsic incubation is the bottleneck** — long EIPs (malaria ~10–14 days, filariae ~7–14 days) mean vector longevity is the rate-limiting step; species with shorter EIPs (*P. vivax*, some filariae) transmit more efficiently.
- **Vector competence gates everything** — dead-end hosts (humans for *Dracunculus* are terminal but still transmit; *Toxoplasma* has no vector) vs obligate vectors (*T. brucei*, *Onchocerca*) determine whether vector control can interrupt transmission at all.

### 2.7.3 Basic reproduction number (R0) and effective reproduction (Re)

- **R0** — expected secondary cases from one case in a fully susceptible population; for vector-borne disease R0 ≈ 1 + (L/L₀) where L = vectorial capacity × host infectious period × susceptibility — equivalently the number of infectious bites an index case generates times probability each bite infects a susceptible.
- **Malaria R0** — varies by orders of magnitude: ~10–3,000+ in African holoendemic zones (transmission intensity-dependent — high R0 means control must be massive), <1 in pre-elimination settings. This is why "malaria elimination" in high-burden Africa is categorically different from elimination in low-transmission zones (e.g., Sri Lanka, El Salvador) where R0 is already near 1.
- **Effective reproduction number (Re or Rt)** — R0 modified by immunity (premunition — malaria immunity is non-sterilizing: reduces disease severity more than infection), vector control coverage, treatment (reduces human infectious period), and susceptible depletion. **Elimination requires Re < 1 sustained everywhere** — the mathematical content of certification.
- **Herd immunity threshold** — for vector-borne disease the threshold is lower than direct-contact diseases because vectors provide indirect transmission; but malaria "herd immunity" is partial (adults in holoendemic zones have clinical immunity but remain infectious reservoirs — they carry gametocytes). This asymmetry — **clinical immunity ≠ transmission-blocking immunity** — is why adults remain the reservoir even when children bear the mortality.

### 2.7.4 Epidemic thresholds, importation and the mathematics of resurgence

- **Epidemic threshold** — the critical susceptible fraction below which transmission cannot sustain itself: for vector-borne disease this combines host susceptibility with vectorial capacity; when Re < 1 everywhere, outbreaks die out stochastically. The threshold is not a fixed number — it depends on local R0 (which varies by season, altitude, land use).
- **Critical community size** — below a certain population size, infections fade out stochastically (no new imports); above it, endemic persistence is stable. Island populations and small villages can eliminate by chance; large urban populations cannot — this is why **elimination certification requires demonstrating zero cases over years, not just low incidence**.
- **Importation and the "last case" problem** — certified countries must maintain surveillance because a single imported case (traveler, migrant, infected vector) can reseed transmission if local vectors and susceptible hosts exist; **Greek malaria resurgence (2011), Paraguayan malaria (2002, 2012), and Zanzibar's repeated outbreaks** demonstrate this — certification is not permanent without surveillance.
- **Herd immunity for vector-borne disease** — unlike measles (where vaccination blocks transmission directly), malaria immunity reduces disease severity but not necessarily infection/transmission; adults in holoendemic zones carry gametocytes and infect mosquitoes — they are the reservoir. This is why **children under 5 (immunologically naive) bear ~80% of malaria mortality** while adults sustain transmission.
- **Seasonal Re fluctuation** — Re peaks in transmission season and falls below 1 in dry season in seasonal settings; interventions timed to the pre-season (SMC, IRS before rains) exploit this — pushing Re < 1 during the low season can interrupt annual transmission cycles entirely.

### 2.7.5 Seasonality and transmission windows

- **Malaria** — transmission peaks with rainy season (vector breeding) in most of Africa; dry-season transmission persists where perennial breeding sites exist (rice paddies, irrigated agriculture); temperature gates sporogony (see §2.7.1) → altitude/latitude limits; *P. vivax* extends into cooler margins.
- **Lymphatic filariasis** — mosquito-borne; transmission year-round in tropical zones, seasonal in subtropical; MDA timing targets pre-transmission season.
- **Onchocerciasis** — blackfly breeding in fast-flowing rivers peaks in dry season (low water = optimal larval habitat) → transmission concentrated in dry season; CDTI (community-directed treatment with ivermectin) timed annually pre-season.
- **Schistosomiasis** — snail breeding and cercarial shedding peak with warm water/rainy season; human water contact (bathing, washing, irrigation) drives exposure; occupational exposure in farmers/fisherfolk.
- **HAT gambiense** — tsetse in riverine/gallery forest habitats; transmission year-round but peaks in dry season (vector concentration near water); rhodesiense in savanna wildlife areas.
- **Chagas** — triatomine bugs in poor housing (adobe walls, thatched roofs); transmission year-round; vector control (housing improvement + insecticide spraying) interrupted domestic transmission in Brazil/Southern Cone.
- **Dracunculiasis** — copepod ingestion peaks in dry season when water sources are few and concentrated; transmission window tightly linked to water scarcity — hence water filtration and safe-water interventions are so effective.

### 2.7.6 Comparative vector biology — summary table

| Parasite/disease | Vector/intermediate host | Vector competence | Extrinsic incubation | Key vector-control lever |
|---|---|---|---|---|
| *P. falciparum* malaria | *Anopheles* spp. (anthropophilic) | Moderate (~1–10%) | ~10–14 days (temp-dependent) | LLINs, IRS, larviciding, ATSB |
| *P. vivax* malaria | *Anopheles* (broader range, exozoonotic) | Moderate-high | ~8–10 days | Same + hypnozoite treatment (primaquine) |
| Lymphatic filariasis | Mosquitoes (*Culex*, *Anopheles, *Aedes, *Mansonia*) | Moderate | ~7–14 days | LLINs, MDA, larviciding |
| Onchocerciasis | Blackflies (*Simulium* — fast rivers) | Moderate | ~7–14 days | River larviciding, CDTI |
| Loiasis | Deerflies (*Chrysops* — forest) | Moderate | ~10–12 days | Limited — habitat avoidance |
| Schistosomiasis | Snails (*Biomphalaria, *Bulinus, *Oncomelania, *Neotricula*) | Very high (cercarial output) | ~4–6 weeks in snail | Snail control, MDA, WASH |
| Foodborne trematodes | Snails → fish/crabs (second intermediate) | N/A (foodborne) | Weeks in snail/fish | Food safety, cooking |
| HAT gambiense | Tsetse (*Glossina palpalis* group — riverine) | Moderate | ~2–3 weeks in fly | Tsetse traps, targets, SIT (research) |
| HAT rhodesiense | Tsetse (*Glossina morsitans* group — savanna) | Moderate | ~2–3 weeks | Animal reservoir control (hard) |
| Chagas disease | Triatomine bugs (domestic + sylvatic) | High | ~weeks in bug | Housing improvement, IRS, dog treatment |
| Leishmaniasis (VL) | Sandflies (*Phlebotomus, *Lutzomyia*) | Moderate | ~7–10 days | IRS, ITNs (partial), reservoir control |
| Dracunculiasis | Copepods (*Cyclops* spp.) | Mechanical (no development) | ~2 weeks in copepod | Water filtration, temephos, safe water |
| *Toxocara*/*Toxoplasma* | None (soil/fecal-oral) | N/A | N/A | Hygiene, pet deworming |

**Key insight:** diseases with **biological vectors that amplify the parasite** (malaria, filariae, schistosomiasis, leishmaniasis, trypanosomiasis) require vector control for elimination; diseases with **mechanical vectors or no vectors** (dracunculiasis, STH, enterobiasis) can be eliminated by drug treatment + behavior change alone; diseases with **animal reservoirs** (Chagas, toxoplasmosis, echinococcosis, HAT rhodesiense) require veterinary/wildlife control in addition to human interventions.

---

## 2.8 Vector Control Methods — The Intervention Arsenal

### 2.8.1 Personal and household protection

- **Insecticide-treated nets (ITNs) / long-lasting insecticidal nets (LLINs)** — the cornerstone of malaria control: nets impregnated with pyrethroids (permethrin, deltamethrin, alpha-cypermethrin) kill/repel mosquitoes on contact; LLINs retain efficacy ~3 years / ~20 washes; coverage >80% of sleeping spaces produces community effect (mosquito mortality reduces vector density for everyone, including non-users). Challenges: pyrethroid resistance (documented across Africa — kdr mutations, metabolic resistance), net durability/torn nets, behavioral shifts (mosquitoes feeding outdoors/early evening — *An. arabiensis* outdoor biting), distribution logistics. **Next-generation nets** (PBO nets — piperonyl butoxide synergist restoring pyrethroid efficacy against resistant mosquitoes; dual-active ingredient nets with chlorfenapyr or pyriproxyfen) are now WHO-recommended in resistance areas.
- **Indoor residual spraying (IRS)** — insecticide applied to interior walls where mosquitoes rest after feeding (endophilic behavior); DDT historically (banned/restricted under Stockholm Convention but still used in some malaria programs under exemption); alternatives: pyrethroids, organophosphates (malathion), carbamates, neonicotinoids. Effective where houses are sprayable and vector is endophilic; labor-intensive; insecticide resistance emerging; used in elimination campaigns (Sri Lanka, South Africa, Swaziland) and emergency response.
- **Repellents and topical protection** — DEET, picaridin, IR3535, permethrin-treated clothing; used by travelers, outdoor workers; limited community-level impact.
- **Housing modification** — screened windows, closed eaves, improved construction (concrete walls vs adobe/thatch) — reduces triatomine entry (Chagas) and mosquito entry (malaria); durable but requires investment; "house-proofing" is a long-term Chagas control pillar alongside insecticide spraying.

### 2.8.2 Larval source management and environmental control

- **Larviciding** — applying larvicides (temephos organophosphate, *Bacillus thuringiensis israelensis* Bti biological larvicide, *Bacillus sphaericus* Bs, spinosad, pyriproxyfen insect growth regulator) to breeding sites; highly effective where breeding sites are few and identifiable (rice paddies, irrigation channels, water-storage containers for *Aedes*—cross-domain dengue; *Anopheles* rice irrigation); labor-intensive; resistance to temephos emerging.
- **Source reduction** — eliminating breeding sites: drainage of swamps, filling depressions, covering water containers, modifying irrigation (alternate wetting/drying of rice fields reduces *Anopheles* breeding ~50–90%), removing snail habitats (molluscicides — niclosamide for schistosomiasis snails — expensive, ecologically damaging, resistance emerging; habitat modification more sustainable), copepod removal for dracunculiasis (filter cloths, safe water).
- **Biological control** — larvivorous fish (*Gambusia*, *Poecilia*) in permanent water bodies; *Mesocyclops* copepods introduced to eliminate *Aedes aegypti* larvae (successful in Vietnam/Laos — cross-domain dengue); Bti/Bs bacterial larvicides; fungal pathogens (*Beauveria bassiana*, *Metarhizium*—cross-domain biocontrol); *Wolbachia*-infected mosquitoes (below).
- **Snail control for schistosomiasis** — the hardest vector problem: snails occupy vast aquatic habitats, recolonize rapidly, and molluscicides are expensive/resistance-prone; focal snail control at high-transmission points (watering points) is more feasible than blanket spraying; environmental management (removing vegetation, cementing channels) helps.

### 2.8.3 Adult vector population suppression — genetic and biological strategies

- **Sterile insect technique (SIT)** — mass-rearing, sterilizing (irradiation), and releasing males that mate with wild females producing no offspring; used successfully against screwworm fly (veterinary), *Bactrocera* fruit flies; attempted for *Anopheles*, *Aedes*, tsetse (*Glossina* — promising: released sterile males in Burkina Faso trials); challenges: sex separation (need all-male releases), cost of mass rearing, immigration of wild males, radiation damage reducing competitiveness.
- **Wolbachia-infected mosquitoes** — *Wolbachia* bacterial endosymbiont introduced into *Aedes aegypti* reduces dengue transmission (blocks virus replication — cross-domain) and can reduce *Plasmodium*/*filariasis* transmission (blocks parasite development in mosquito); Wolbachia-infected mosquitoes spread through wild populations by cytoplasmic incompatibility (infected males sterilize uninfected females); deployed in Yogyakarta (dengue trial ~77% reduction), Rio, Medellín; for malaria, *Wolbachia* in *Anopheles* is under research (Anopheles naturally harbor Wolbachia in some species — superinfection strategies).
- **Gene drive mosquitoes** — CRISPR-based gene drives bias inheritance to spread anti-parasite genes (e.g., anti-*Plasmodium* effector genes, female-lethal systems) through wild populations; theoretical power to eliminate transmission; major unresolved issues: ecological risk, resistance evolution, containment, governance, community acceptance; laboratory proof-of-concept exists (*Anopheles gambiae* anti-malarial gene drive ~99% transmission bias in cages); **no field deployment approved anywhere** — research-stage.
- **Paratransgenesis** — genetically modifying mosquito symbiotic bacteria (e.g., *Pantoea agglomerans* in *Anopheles* gut) to secrete anti-*Plasmodium* molecules; mosquitoes pick up modified bacteria from environment; research-stage.
- **Transgenic mosquitoes** — RIDL (release of insects carrying a dominant lethal) — sterile-female + male-selection systems; successful field trials for *Aedes aegypti* dengue suppression (Malaysia, Brazil, Cayman); anti-malarial transgenic *Anopheles* still research-stage.
- **Attractive toxic sugar baits (ATSB)** — sugar-feeding stations laced with insecticide; mosquitoes and other sugar-feeding insects die; complements LLINs/IRS; field trials in Mali/Zambia show malaria transmission reduction; also targets outdoor-biting vectors.

### 2.8.4 Chemoprophylaxis and treatment-as-transmission-interruption

- **Mass drug administration (MDA)** — treated in §20.2; the key insight: for parasites with **no animal reservoir and no vector amplification** (STH), MDA alone can interrupt transmission; for vector-borne diseases (malaria, filariae, schistosomiasis), MDA reduces human reservoir but vectors persist → MDA must be combined with vector control for elimination.
- **Seasonal malaria chemoprevention (SMC)** — monthly sulfadoxine-pyrimethamine + amodiaquine to children <5 during transmission season (Sahel) — reduces mortality ~75% in target group; resistance to SP is widespread but SMC still effective at community level.
- **Intermittent preventive treatment in pregnancy (IPTp)** — SP doses during antenatal visits in moderate-high transmission Africa — reduces maternal anemia and low-birth-weight; resistance reduces but doesn't eliminate benefit.
- **Transmission-blocking drugs** — primaquine/tafenoquine gametocytocidal (kills *P. falciparum* gametocytes — reduces human infectiousness to mosquitoes); artemisinins also reduce gametocyte carriage; **mass primaquine/low-dose primaquine MDA** can reduce transmission (G6PD testing required at scale).
- **Vector-targeted drugs** — ivermectin kills mosquitoes feeding on treated humans (mosquitocidal effect at high doses — mass ivermectin MDA for onchocerciasis/LF incidentally suppresses *Anopheles* malaria vectors — documented in some settings); ivermectin-treated cattle reduces zoophilic *Anopheles*/tsetse feeding (zooprophylaxis vs zoopotentiation trade-off — zoopotentiation: animals attract vectors away from humans but if they don't kill them, vectors feed on animals then humans — "zoopotentiation" can increase human biting).

### 2.8.5 Xenodiagnosis and measuring transmission directly

- **Xenodiagnosis** — the classical method: uninfected laboratory-reared vectors are allowed to feed on a suspected host, then examined for parasite development; historically used for *T. cruzi* (bugs fed on patients), *T. brucei* (tsetse on patients), *Leishmania* (sandflies on patients/animals). Still used in research to measure **infectiousness** — the property that matters for transmission, not just parasitemia.
- **Direct skin feeding assays** — for *Leishmania* and *T. cruzi*: infectiousness correlates with parasite load but is modulated by host immune factors (antibodies can enhance or block transmission — "antibody-dependent transmission"); xenodiagnosis captures the net effect.
- **Modern equivalents** — mosquito feeding assays (membrane feeders) measure gametocyte infectiousness to *Anopheles* in vitro; used in malaria vaccine trials (transmission-blocking activity of antibodies) and drug trials (does treatment reduce gametocyte carriage?).
- **Why it matters for elimination** — parasitemia alone underestimates or overestimates transmission: a patient with high parasitemia but no gametocytes is not infectious; a patient with low parasitemia but gametocytemia is. Xenodiagnosis and molecular markers (gametocyte-specific transcripts like *pfs25*) measure the actual transmission reservoir — critical for targeting interventions in elimination phase.

---

## 20.6 The Control–Elimination–Eradication Framework

### 20.6.1 Definitions and thresholds

- **Control** — reducing incidence/prevalence/morbidity to locally acceptable levels; transmission continues.
- **Elimination (of transmission)** — interruption of **local transmission** (zero indigenous cases for a defined period); parasite may persist in animals/reservoirs or be reintroduced; requires surveillance to prevent resurgence.
- **Eradication** — **permanent worldwide reduction to zero** of a specific pathogen — no reservoirs, no vectors needed for reintroduction; the only human disease eradicated is **smallpox** (1980); rinderpest (veterinary) 2011. Guinea worm is on the verge — the only candidate for second human eradication.
- **Pre-elimination/elimination/maintenance/post-elimination phases** — WHO frameworks define surveillance, response, and certification stages for each disease.

### 20.6.2 WHO certification process

- **Malaria-free certification** — country must demonstrate **zero indigenous cases for ≥3 consecutive years** with robust surveillance (case detection, investigation, response); WHO certifies after review; currently ~40+ countries certified (e.g., Sri Lanka 2016, El Salvador 2021, China 2021, Argentina, Paraguay, Uzbekistan); certification can be lost (Greece, Paraguay re-established transmission after certification — surveillance lapse).
- **Lymphatic filariasis elimination** — WHO validates elimination after **5+ years of MDA with ≥65% coverage** plus post-MDA surveillance showing no transmission (antigen prevalence <1% or microfilaria prevalence thresholds); ~17 countries validated (e.g., Togo 2017, Cambodia, Vietnam, Thailand, several Pacific islands); Loa loa co-endemicity blocks central Africa.
- **Onchocerciasis elimination** — WHO verifies **elimination of transmission** after ≥3 years post-intervention with zero new infections in children; Americas eliminated 2013 (verified), Yemen verified; Africa ongoing — Loa loa is the barrier; "elimination of morbidity" is the interim goal.
- **Schistosomiasis elimination** — less formalized; countries (China, Brazil, Egypt) approaching interruption; requires snail control + MDA + WASH; certification frameworks being developed.
- **Trachoma elimination** — GET2020 (now GET2030) strategy: eliminate trachoma as public-health problem by 2030 in all endemic countries; ~15 countries validated (e.g., Ghana, Mexico, Morocco, Oman, Gambia); SAFE strategy + azithromycin MDA.
- **Yaws eradication** — targeted for eradication (like guinea worm) — azithromycin MDA in endemic pockets; near-eradication status, challenges in detecting/ treating all cases in remote areas.

- **Leprosy elimination** — defined as <1 case per 10,000 population at national level (elimination threshold achieved by most countries ~2000); multidrug therapy (MDT) since 1981; elimination ≠ eradication — transmission continues at low level; post-elimination surveillance ongoing.
- **Human African trypanosomiasis** — gambiense targeted for elimination by 2030; rhodesiense remains zoonotic (wildlife reservoir — cannot be eliminated without animal reservoir control); gambiense elimination feasible because humans are the only reservoir and tsetse control + treatment can interrupt.
- **Chagas disease** — vectorial transmission eliminated in several countries (Brazil, Chile, Uruguay, parts of Central America via housing + insecticide); congenital transmission remains — blood/organ screening and congenital screening needed for full interruption; sylvatic cycle (wild animals) prevents eradication.
- **Dracunculiasis** — near-eradication (see §21.x below); certification requires zero cases for 3+ years with surveillance; animal reservoirs complicate.
- **Soil-transmitted helminths** — not on formal elimination track; morbidity control via MDA; "elimination as public health problem" thresholds under discussion (<2% moderate-heavy intensity in SAC).

### 20.6.3 Elimination vs eradication — the conceptual distinction that matters

- **Elimination (of transmission)** is **local** — a country or region interrupts indigenous transmission; the parasite may persist in animal reservoirs, neighboring countries, or be reintroduced; requires indefinite surveillance. Most "eliminated" diseases are eliminated, not eradicated.
- **Eradication** is **global and permanent** — zero cases worldwide with no possibility of reintroduction; requires either no animal reservoir (smallpox — humans only), no vector (or vector eliminated), or universal vaccination/drug coverage. Only smallpox qualifies so far; guinea worm is the candidate for #2.
- **The "elimination trap"** — countries that achieve elimination but stop surveillance risk resurgence (Greece 2011, Paraguay 2002/2012); **post-elimination surveillance is as important as the intervention itself** — the malaria-free certification model requires 3 years zero cases + ongoing surveillance; the same applies to all certified diseases.
- **Eradication feasibility criteria** (Dowdle criteria, adapted): (1) effective intervention exists (drug/vaccine/vector control); (2) no animal reservoir OR reservoir controllable; (3) no environmental reservoir (spores, soil) OR controllable; (4) political will + funding; (5) diagnostic tools adequate for surveillance; (6) community engagement possible. Guinea worm meets most (no drug but behavior intervention works; animal reservoir is the remaining problem); malaria fails on drug resistance + animal reservoirs (zoonotic *P. knowlesi*); HAT gambiense meets most (humans only reservoir) but surveillance is hard.

### 20.6.4 Post-elimination surveillance — the permanent infrastructure

- **Why surveillance never stops** — certified countries remain vulnerable to importation; vectors persist (mosquitoes don't disappear when malaria is eliminated); a single imported case in a susceptible population with competent vectors can reseed transmission — this is not hypothetical: Greece (2011), Paraguay (2002, 2012), and several Pacific islands have documented post-elimination outbreaks.
- **Surveillance components** — passive case detection (every febrile illness tested for malaria in certified countries), active case detection (targeted screening in high-risk groups — migrants, travelers, forest workers), vector surveillance (mosquito species composition, insecticide resistance monitoring, xenomonitoring — testing mosquito pools for parasite DNA), serological surveillance (population antibody surveys — rising seropositivity signals re-establishment before clinical cases appear), genomic surveillance (tracking parasite strains — imported vs local).
- **Response capacity** — certified countries must maintain diagnostic capacity (microscopy + RDT + PCR), treatment stockpiles, vector-control teams on standby, and epidemiological investigation capacity — the "fire brigade" must exist even when there are no fires.
- **Regional coordination** — elimination is not national in isolation: cross-border transmission (e.g., Bangladesh–India malaria border, Chad–Sudan guinea worm) requires synchronized surveillance and response; WHO regional offices coordinate certification and cross-border initiatives.
- **Funding paradox** — donors reduce funding as cases fall, but surveillance and response capacity are most expensive per case prevented in the endgame; the Guinea worm program demonstrates this — the last 13 cases cost more per case than the first 1.3 million; sustained financing through certification is the critical governance challenge.

---

## 21.x DRACUNCULIASIS (GUINEA WORM) — THE NEAR-ERADICATION DEEP-DIVE

### 21.x.1 Biology and life cycle — the only NTD with no drug treatment

- ***Dracunculus medinensis*** — the largest nematode infecting humans (~60–100 cm females, ~3 cm males); **the only helminth for which there is no effective drug** — treatment is physical extraction.
- **Life cycle** — adult female worm lives in subcutaneous tissue ~10–14 months; after mating, the female migrates to the skin (usually lower limbs) and forms a blister; when the host contacts water, the blister ruptures and the worm's anterior end emerges; eggs/larvae released into water → copepod (*Cyclops*, *Mesocyclops, *Diaptomus*) ingests larvae (L1→L3 over ~2 weeks) → human drinks water containing infected copepod → L3 larvae released in stomach → penetrate intestinal wall → migrate to subcutaneous tissue → ~1 year to adult female → cycle repeats.
- **Clinical** — the emerging worm causes **excruciating pain** (often described as burning — it must emerge through skin); secondary bacterial infection of the wound is common and causes most morbidity (tetanus, sepsis historically); disability during emergence (weeks–months if not extracted); worms can emerge from multiple sites simultaneously; death is rare but disability is severe.
- **Treatment** — **manual extraction**: the worm is wound around a stick (historically a twig) daily over weeks–months as it emerges; extraction must be slow — breaking the worm causes severe inflammatory reaction and can kill the patient; no drug exists; wound care (clean water, antibiotics for secondary infection) essential; pain management critical.
- **Diagnosis** — clinical: visible worm or characteristic blister; no laboratory test needed; the worm is unmistakable once emerged.

### 21.x.2 The eradication program — Carter Center and partners

- **1986 baseline** — ~3.5 million cases/year in 20 countries (Africa, South Asia, Middle East); the disease was widely accepted as ineradicable (no vaccine, no drug, complex life cycle).
- **Strategy** — **case containment** (prevent transmission from each case: filter water, prevent case from entering water sources, extract worm safely, educate community) + **water filtration** (cloth filters remove copepods — ~99% effective) + **temephos larvicide** (applied to ponds where cases contaminated water — kills copepods) + **safe water** (boreholes, protected wells) + **health education** (don't drink stagnant water, filter all drinking water, report cases immediately, don't let patients enter water).
- **Partners** — Carter Center (lead), WHO, CDC, UNICEF, ministries of health, village volunteers, traditional leaders; ~50,000+ village volunteers surveilling and containing cases; one of the largest community-health volunteer networks ever.
- **Progress** — cases dropped from 3.5 million (1986) to ~126 (2018) to **14 human cases in 2023** and **13 in 2024** (approximate — WHO/Carter Center reports; flag as approximate); only 4 countries remain endemic: **Chad, Ethiopia, Mali, South Sudan** (plus sporadic animal cases); 2025 targets zero.
- **Certification** — countries can be certified guinea-worm-free after 3+ years zero cases with surveillance; several countries certified (e.g., Nigeria 2020, Angola, Cameroon, Ghana, India, Pakistan, Yemen, etc.); remaining 4 countries await.

**Eradication timeline (approximate, Carter Center/WHO reports — figures flagged as approximate):**

| Year | Milestone |
|---|---|
| 1986 | ~3.5 million cases in 20 countries; eradication campaign launched (Carter Center) |
| 1991 | WHO sets target: eradicate by 2000 (missed) |
| 2006 | WHO target extended to 2015 (missed); cases ~800,000 |
| 2013 | Dog infections discovered in Chad — zoonotic reservoir revealed |
| 2015 | ~35 cases; WHO targets 2020 eradication (missed) |
| 2018 | ~28 human cases; animal cases emerging |
| 2020 | Nigeria certified guinea-worm-free; ~27 human cases globally |
| 2021 | ~15 human cases; 4 countries remain (Chad, Ethiopia, Mali, South Sudan) |
| 2023 | ~14 human cases reported; dog infections continue in Chad (~1,000+/year) |
| 2024 | ~13 human cases; Chad reports zero human cases for stretches but dog infections persist |
| 2025–26 | Target: interrupt transmission everywhere including animal reservoirs |

### 21.x.3 The dog reservoir problem — the current barrier

- **Discovery (2013)** — *Dracunculus* infections found in **dogs in Chad**; investigation revealed dogs are infected with *D. medinensis* (or a closely related species — *D. insignis*-like — taxonomy debated) and can transmit to humans via shared water sources.
- **Magnitude** — dog infections (~500–1,500/year in Chad, some in Ethiopia/Mali) now **exceed human cases**; dogs are the dominant transmission reservoir in Chad; human cases in Chad have dropped to near zero but dog infections persist — meaning transmission could resurge if dogs continue contaminating water.
- **Mechanism** — dogs ingest infected copepods from same water sources; dogs develop patent infections (worms emerge from paws/legs); dog feces/exudate containing larvae contaminates water → copepods ingest → humans/dogs ingest → cycle continues. Dogs may also transmit *D. medinensis* directly or via paratenic hosts (fish/frogs — recent research suggests possible transport/paratenic hosts).
- **Challenges** — treating dogs is hard (no drug — extraction painful; dogs can't be tethered away from water); community resistance to tethering dogs; dog population management; identifying and containing dog cases requires same community-volunteer network extended to veterinary surveillance; **One Health integration** essential.
- **Other animal reservoirs** — infections found in **baboons/chimpanzees** (Sudan — *D. medinensis* in wildlife, possibly separate transmission cycles); **cats, ferrets, mink, rodents, fish, amphibians** — sporadic reports; the full host range is still being mapped; most animal infections appear to be dead-end or separate cycles, but dogs are the proven zoonotic bridge in Chad.
- **Genomic studies** — *Dracunculus* populations from humans and dogs in Chad show genetic similarity but some divergence — whether it's the same species or a dog-adapted variant is under investigation; whole-genome sequencing is tracking transmission chains.

### 21.x.4 Eradication barriers and strategies

- **Conflict and insecurity** — South Sudan, Chad, Mali, Ethiopia have active conflict zones where health workers can't reach; Guinea worm cases concentrate in insecure areas; community trust is fragile; humanitarian access negotiated through ceasefires.
- **Cross-border transmission** — Chad/Sudan border, Mali/Burkina Faso — cases move with nomadic populations; coordinated surveillance needed.
- **Animal reservoir management** — dog tethering during transmission season, dog case detection/extraction (veterinary teams), water source protection for animal drinking, community education on dog health; **this is the critical new frontier** — human interventions alone cannot eliminate while dogs maintain the cycle.
- **Water and WASH** — boreholes, protected wells, household water filters (cloth filters for copepod removal — simple and effective); pond larviciding (temephos) at contamination points; behavioral change (boil/filter water, avoid stagnant ponds).
- **Surveillance** — house-to-house searches for blisters/worms; reward systems for case reporting (small cash rewards — controversial but effective); village volunteers trained to recognize and contain cases; **zero-case surveillance** — every household visited periodically even when no cases reported.
- **Certification** — WHO certification requires 3 consecutive years of zero indigenous cases with active surveillance; animal infections don't block human certification but must be monitored; final eradication requires addressing animal reservoirs.

### 21.x.4a Guinea worm operations in detail — the "last mile" mechanics

- **Case containment protocol** — when a case is detected: (1) isolate patient from water sources immediately; (2) extract worm slowly (daily winding on stick — takes weeks); (3) apply temephos to any pond the patient entered in prior 2 weeks (kills copepods before they ingest larvae); (4) provide wound care + antibiotics + analgesia; (5) educate household + neighbors; (6) monitor household contacts for blisters for 14 months (the worm takes ~10–14 months to mature — contacts infected at the same time will emerge later).
- **Water filtration** — simple cloth filters (nylon mesh ~100 µm) remove copepods; household filters distributed; "filter every drop" education; boreholes eliminate copepod exposure entirely.
- **Temephos application** — organophosphate larvicide applied to contaminated ponds at ~1 ppm; kills copepods within hours; must be applied within ~2 weeks of patient water contact (before copepods ingest larvae); resistance not yet documented but monitored.
- **Community engagement** — village volunteers (often respected community members) conduct surveillance, educate, and contain cases; traditional leaders endorse; religious leaders involved; **behavior change is the intervention** — people must choose to filter water, report cases, and keep patients out of water.
- **The 2023–2024 situation** — human cases concentrated in **South Sudan (conflict-affected states), Chad (dog-reservoir area), Mali (insecure northern regions), Ethiopia ( Gambella region)**; dog infections in Chad (~1,000+/year) now exceed human cases — the program pivoted to **canine surveillance and intervention** (dog tethering, veterinary extraction teams, water protection for animals); genomic studies confirm dogs and humans share transmission cycles in Chad.
- **Remaining barriers** — active conflict (South Sudan, Mali, Ethiopia), nomadic populations crossing borders, dog reservoir management (community resistance to tethering), surveillance fatigue after decades of near-zero cases, funding decline as cases fall (the "success paradox" — donors move on before eradication is achieved).

### 21.x.5 Lessons and broader implications

- **Feasibility of eradication without vaccine/drug** — guinea worm proves eradication possible through behavior change + simple interventions + community engagement; the model (community volunteers + case containment + water filtration) is being adapted for other NTDs.
- **The last-mile problem** — the final 13 human cases are the hardest: conflict zones, animal reservoirs, remote populations, surveillance fatigue; eradication is asymptotically difficult — each halving of cases takes longer and costs more.
- **One Health necessity** — dog reservoir discovery (2013) transformed the program; eradication requires human + animal + environmental health integration; the same lesson applies to rabies, echinococcosis, leishmaniasis, Chagas.
- **Sustainability** — after certification, surveillance must continue indefinitely (smallpox model: ring vaccination + surveillance); guinea worm surveillance will need to continue for animal reservoirs and reintroduction risk.
- **Funding** — Carter Center + WHO + endemic governments + donors (US, UK, Germany, etc.); ~$30–50M/year historically, declining as cases fall; the final phase is the most expensive per case prevented.

---

## 20.7 Disease-by-Disease Elimination Status — Comprehensive Table

| Disease | Status (approx. early-2020s) | Key intervention | Main barrier |
|---|---|---|---|
| **Malaria** | ~40+ countries certified malaria-free; ~85 countries still endemic; ~247M cases/year (2022 estimate) | LLINs, IRS, ACTs, SMC, IPTp, vaccines (RTS,S/R21) | High transmission intensity in Africa; drug resistance (artemisinin partial); funding gaps |
| **Lymphatic filariasis** | ~17 countries validated; ~750M people still need MDA | DEC+albendazole/ivermectin+albendazole MDA ×5–7 years | Loa loa co-endemicity; coverage gaps; morbidity management |
| **Onchocerciasis** | Eliminated in Americas (2013) + Yemen; ~15M still infected in Africa | Community-directed ivermectin (CDTI) annually | Loa loa co-endemicity; conflict zones; river blindness morbidity |
| **Schistosomiasis** | ~240M infected; China/Brazil/Egypt approaching elimination | Praziquantel MDA + snail control + WASH | Snail habitats vast; praziquantel resistance emerging; WASH gaps |
| **Trachoma** | ~15 countries validated; ~1.9M people still affected | SAFE strategy + azithromycin MDA | Facial cleanliness/environmental improvement; conflict zones |
| **Yaws** | Near-eradication (~90% reduction since 2012) | Azithromycin MDA | Remote populations; detecting all cases; animal reservoir? (debated) |
| **Leprosy** | Elimination threshold (<1/10,000) achieved globally ~2000; ~200,000 new cases/year | Multidrug therapy (MDT) | Post-elimination transmission; stigma; leprosy reactions |
| **Human African trypanosomiasis** | Gambiense targeted for elimination by 2030; rhodesiense remains | Fexinidazole/NECT + tsetse control | Wildlife reservoir for rhodesiense; surveillance gaps |
| **Chagas disease** | Vectorial transmission eliminated in ~8 countries; ~6.5M still infected | Housing improvement + insecticide + congenital screening | Sylvatic cycle; congenital transmission; cardiac morbidity |
| **Dracunculiasis** | Near-eradication: ~13 human cases (2024); 4 countries remain | Case containment + water filtration + temephos | Dog reservoir in Chad; conflict zones; animal infections |
| **Soil-transmitted helminths** | ~1.5B infected; morbidity control, not formal elimination | Albendazole/mebendazole MDA | Coverage gaps; drug resistance emerging; WASH |
| **Taeniasis/cysticercosis** | ~2.8M NCC cases estimated; control via pig vaccination + sanitation | Porcine TSOL18 vaccine + human MDA + meat inspection | Free-ranging pigs; open defecation; meat inspection gaps |
| **Echinococcosis** | ~1–1.5M cases estimated; control via dog deworming + sheep vaccination | Praziquantel dog MDA + EG95 vaccine (sheep) | Dog populations; sheep husbandry practices; wildlife cycles |
| **Leishmaniasis** | VL: ~50–90% treatment success but ~50,000 deaths/year; CL: ~1M cases/year | Vector control + case detection + treatment | Vector diversity; drug resistance (miltefosine); HIV co-infection |
| **Visceral leishmaniasis (India)** | India targeted for VL elimination by 2020 (missed); ~few thousand cases remain | Active case detection + liposomal amphotericin B | Post-kala-azar dermal leishmaniasis (PKDL) reservoir; surveillance |

---

## 21.y Emerging Threats to Elimination — The Countervailing Forces

### 21.y.1 Drug resistance — the arms race

- ***Plasmodium* artemisinin partial resistance** — **kelch13** mutations (C580Y in Eritrea/Ethiopia/Sudan, R539T in Uganda/Rwanda, Y493H in DRC) delay parasite clearance; confirmed in East Africa 2020+; threatens ACT efficacy; **pfcrt**/**pfmdr1** partner-drug resistance (lumefantrine, piperaquine) emerging; triple-mutant *P. falciparum* (kelch13 + pfmdr1 + pfcrt) documented in some areas — potential for full ACT failure.
- **Praziquantel resistance in schistosomiasis** — reduced cure rates in Egypt/Senegal/Mali; mechanism unclear (reduced drug uptake, tegument changes); retreatment protocols and combination therapy under study.
- **Ivermectin resistance in *Strongyloides*** — emerging in Australia/Papua New Guinea; β-tubulin and glutamate-channel mutations.
- **Benzimidazole resistance in STH** — β-tubulin mutations in *Necator*/*Ancylostoma*/*Trichuris*; albendazole cure rates declining in some settings.
- **Miltefosine resistance in leishmaniasis** — documented in India (relapse after treatment); *Leishmania* genome amplification of MDR1 gene.
- **Vector insecticide resistance** — pyrethroid resistance in *Anopheles* (kdr mutations, metabolic) widespread; threatens LLIN/IRS efficacy; next-generation nets (PBO, dual-active) deployed; new insecticide classes needed.

### 21.y.2 Climate change and transmission expansion

- **Vector range expansion** — *Anopheles* moving to higher altitudes (malaria in Ethiopian highlands, previously too cool); *Aedes* expanding poleward (dengue/Zika — cross-domain); sandflies moving north in Mediterranean; *Ixodes* ticks expanding (babesiosis — cross-domain).
- **Transmission season lengthening** — longer warm seasons extend sporogony windows; more generations per year → higher R0.
- **Extreme weather** — floods create breeding sites (malaria outbreaks post-flooding); droughts concentrate vectors and humans at water sources (schistosomiasis, dracunculiasis).
- **Sea-level rise** — coastal malaria in Pacific islands; salinity changes affect snail habitats.

### 21.y.3 Novel pathogens and reservoirs

- ***Naegleria fowleri* PAM** — rare but fatal; expanding geographic range (US cases increasing); warm freshwater swimming; no effective treatment (miltefosine adjunct).
- **Microsporidia** — emerging in immunocompromised; *Enterocytozoon bieneusi, *Encephalitozoon* spp.; difficult to diagnose (modified trichrome stain); albendazole partial efficacy.
- ***Balamuthia mandrillaris* GAE** — rare free-living amoeba CNS infection; expanding recognition; miltefosine + surgery + steroids; high mortality.
- **Sparganosis** — *Spirometra* larvae in tissues; emerging in SE Asia; raw frog/snake consumption; albendazole/praziquantel.
- **Toxocariasis** — increasingly recognized in developed countries; pet ownership + soil contamination; ocular larva migrans.

### 21.y.4 Elimination science — the research frontier

- **Transmission modeling** — agent-based and mathematical models optimize MDA timing, vector control allocation, surveillance design; Re estimation from seroconversion data; importation risk modeling for certified countries.
- **Biomarkers for transmission** — serology (antibody seroconversion = recent exposure), molecular xenomonitoring (mosquito-pool PCR), environmental DNA (snail/water testing for schistosomiasis/dracunculiasis), host biomarkers of exposure.
- **Genomic surveillance** — tracking parasite populations, resistance mutations, transmission chains (WGS for *Plasmodium*, *Leishmania*, *T. cruzi* DTUs); informs targeted interventions.
- **Vaccine development** — RTS,S/R21 malaria vaccines (partial efficacy ~30–75%); leishmaniasis vaccines (Leish-F3, ChAd63-KH); Chagas vaccine (Tc24); schistosomiasis vaccine (Sm14/SmTSP-2); filariasis vaccine (Bm14/BmALT-2); helminth vaccines (Na-ASP-2 for hookworm — failed phase 3); **vaccines are not elimination tools alone but can reduce transmission**.
- **Drug development** — new antimalarials (DSM265, MMV048 — stalled); new anthelmintics; new trypanocidals; combination therapy for resistance management; **the pipeline is thin for NTDs** — market failure is the fundamental barrier.
- **Diagnostic innovation** — see Part 005 §4.11.3; elimination needs sensitive surveillance tools, not just clinical diagnostics.

### 21.y.5 One Health and integration

- **Zoonotic reservoirs** — Chagas (wild mammals), leishmaniasis (dogs/rodents), echinococcosis (sheep/dogs), toxoplasmosis (cats), dracunculiasis (dogs), rabies (bats — cross-domain), plague (rodents — cross-domain); elimination requires veterinary + wildlife management.
- **Environmental management** — WASH, vector habitat modification, land-use change, irrigation management, deforestation (increases human-vector contact); "blue marble" approaches integrating health + environment.
- **Health systems** — community health workers (guinea worm model), integrated NTD programs (co-administration of MDA for multiple diseases), surveillance systems, laboratory networks.
- **Social and behavioral** — community engagement, health education, stigma reduction (leprosy, lymphatic filariasis elephantiasis), poverty alleviation (the ultimate determinant of NTD burden).

---

## 22. EMERGING THREATS — SYNTHESIS FOR PARASITOLOGY AND MYCOLOGY

(Condensed from Part 004 §20.5; expanded here for elimination context.)

- **Antimicrobial resistance** — parasites and fungi evolve resistance faster than new drugs are developed; the pipeline is nearly empty for NTDs; combination therapy, resistance surveillance, and novel targets (Wolbachia for filariae, heme detoxification for malaria) are the strategies.
- **Climate change** — vector range expansion, season lengthening, extreme weather creating breeding sites; models predict significant transmission shifts by 2050.
- **Urbanization** — slums create ideal vector habitats (standing water, poor housing); urban malaria distinct from rural; urban leishmaniasis emerging.
- **Conflict and displacement** — conflict zones are NTD hotspots (South Sudan guinea worm, DRC sleeping sickness, Yemen onchocerciasis); displaced populations lose access to MDA; surveillance collapses.
- **Globalization** — imported cases in non-endemic countries (malaria in returned travelers, Chagas in migrants, strongyloidiasis in refugees); airports/borders as surveillance points.
- **Immunosuppression** — HIV/AIDS, transplant, chemotherapy, biologics create new susceptible populations; *Strongyloides* hyperinfection, toxoplasma reactivation, cryptococcosis (cross-domain).
- **Antimicrobial stewardship** — overuse of antifungals/antiparasitics in agriculture (ivermectin in livestock — veterinary use may select for resistance); mass drug administration pressures.

---

## Summary of Part 006 coverage

Part 006 deepens Chapters 2, 20 and 21: vector biology (competence, capacity, R0/Re, seasonality), vector control methods (LLINs/IRS/larviciding/biological/genetic — SIT/Wolbachia/gene drive/paratransgenesis/transgenics), the control–elimination–eradication framework with WHO certification processes, a comprehensive disease-by-disease elimination status table, the full dracunculiasis near-eradication deep-dive (biology, eradication program, dog reservoir, barriers, lessons), emerging threats to elimination (drug resistance, climate, novel pathogens, elimination science, One Health), and synthesized emerging-threats section. Remaining: mycology deepening (Parts 007+), antifungal pharmacology depth, synthesis and reference archive.
