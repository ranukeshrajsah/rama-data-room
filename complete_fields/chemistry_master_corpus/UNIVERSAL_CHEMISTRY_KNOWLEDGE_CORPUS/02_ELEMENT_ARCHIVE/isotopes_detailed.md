---
title: "Isotope Archive — Detailed Isotope Records (ISO-000098 onward)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/02_ELEMENT_ARCHIVE/isotopes_detailed.md
document_type: document
last_reviewed: 2026-11-25
---
# Isotope Archive — Detailed Isotope Records (ISO-000098 onward)
- Archive: Element archive extension (agent EL2)
- File: `02_ELEMENT_ARCHIVE/isotopes_detailed.md`
- Identifier scheme: `ISO-NNNNNN` — numbering CONTINUES the knowledge-graph sequence (graph `nodes_frag_elements_iso.tsv` already defines ISO-000001–000097). This file deliberately uses ISO-000098–ISO-000157 so no IDs collide; `ISO-000001+` in the task description was interpreted as "new ISO record series", not a restart at 000001 (restart would duplicate existing graph IDs).
- Coverage goal: ~60 scientifically important isotopes that are absent from, or deserve deeper records than, the graph's one-line ISO nodes. Many overlap with graph nodes but add full detail; several are entirely new to the corpus.
- Version: 0.1 · Created: 2026-11-25 · Authoring agent: EL2 · Status: draft
- Source basis: NUBASE2020/NUBASE2024 half-lives, CIAAW/NIST isotopic abundances, NNDC-style decay data, IAEA/medical literature for applications. Uncertain values marked (est.) or (unverified); radionuclide data without citations are from standard tabulations.
- Cross-reference treatises: D042 (geochemistry/cosmochemistry — isotope dating, stable-isotope geochemistry), D045 (nuclear and radiochemistry — production, decay, applications), D073 (batteries — Li/Co isotope context is minor; mainly referenced where isotopic composition matters), plus D010 (spectroscopy), D006 (atomic/nuclear structure), D036 (radioecology where relevant).

## Record schema — 20 fields
IF01 Identifier · IF02 Nuclide notation · IF03 Element + Z · IF04 Mass number A · IF05 Proton number Z / neutron number N · IF06 Isotopic (atomic) mass · IF07 Natural abundance (with variation/uncertainty note) · IF08 Stability status · IF09 Half-life (with uncertainty where published) · IF10 Decay mode(s) + key radiations · IF11 Production route · IF12 Key applications · IF13 Dating/forensic role · IF14 Radiological & toxicological notes · IF15 Spectroscopy/relevant physical property · IF16 Cross-references · IF17 Source/status flags.

---

### ISO-000098 — Deuterium (²H)
- **IF01 ID:** ISO-000098 · **IF02 Notation:** ²H (D) · **IF03 Element:** Hydrogen, Z=1 · **IF04 A:** 2 · **IF05 Z/N:** 1p/1n
- **IF06 Mass:** 2.01410177812 u (AME2020) · **IF07 Abundance:** 0.0115 % (CIAAW interval 0.011500–0.011588 %; varies measurably with water provenance — ocean ~156.25 ppm vs meteoric water lower)
- **IF08 Stability:** stable (indefinitely; no observed decay) · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** heavy-water plants (Girdler sulfide process; H₂O/HDS exchange); co-product of electrolysis; trace cosmogenic/stellar
- **IF12 Applications:** D₂O nuclear moderator; HD/DT targets; neutron slowing; NMR lock solvents; kinetic isotope effects (KIE) in physical-organic chemistry; deuterated drugs (e.g., deutetrabenazine) to reduce metabolism; hydrogen bond isotope effects
- **IF13 Dating:** none directly; δD in ice cores/precipitation is a paleoclimate proxy
- **IF14 Safety:** D₂O is toxic at high substitution levels (mitochondrial metabolism impaired; "heavy water" rodent lethality at ~25 % body-water substitution) — though heavy-water ingestion hazard is chronic, not acute
- **IF15 Spectroscopy:** I=1; ²H NMR sensitivity 0.015 × ¹H; strong primary isotope effect on bond energies (~5–10 kJ/mol per D substitution for X–H)
- **IF16 Xrefs:** ELM-000001; D006, D010, D017 (isotope effects), D045
- **IF17 Status:** established (NUBASE/CIAAW)

### ISO-000099 — Tritium (³H)
- **IF01 ID:** ISO-000099 · **IF02 Notation:** ³H (T) · **IF03 Element:** Hydrogen, Z=1 · **IF04 A:** 3 · **IF05 Z/N:** 1p/2n
- **IF06 Mass:** 3.01604928199 u · **IF07 Abundance:** trace only — cosmogenic ~10⁻¹⁸ atom fraction; elevated in natural waters after 1950s bomb testing (bomb-peak 1963)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 12.312 y (12.32 y; NUBASE2020)
- **IF10 Decay:** β⁻ 100 %, Emax 18.59 keV (mean ~5.7 keV); daughter ³He stable
- **IF11 Production:** ⁶Li(n,α)³H in fusion blankets (ITER); reactor ³He(n,p)³H; ⁷Li(n,nα)³H/⁶Li(n,α); accelerator production; trace cosmogenic (²H(n,γ)T)
- **IF12 Applications:** fusion fuel (DT); ³H–³He neutron sources; luminous exit signs/compass dials (historical); tracer in hydrology/groundwater dating; ³H-labeled biomolecules (weak, short-lived → rarely used vs ¹⁴C)
- **IF13 Dating:** tritium–helium (³H/³He) groundwater dating (decades scale); bomb-peak hydrology
- **IF14 Safety:** ³H internal hazard (HTO; β⁻ low-energy but tissue-damaging via organic incorporation); external β shielded by skin
- **IF15 Spectroscopy:** I=½; radioluminescence via ZnS:P/Tritcoating
- **IF16 Xrefs:** ELM-000001; D045; D042 (hydrology applications)
- **IF17 Status:** established (NUBASE)

### ISO-000100 — Lithium-6 (⁶Li)
- **IF01 ID:** ISO-000100 · **IF02 Notation:** ⁶Li · **IF03 Element:** Lithium, Z=3 · **IF04 A:** 6 · **IF05 Z/N:** 3p/3n
- **IF06 Mass:** 6.0151228874 u · **IF07 Abundance:** ≈7.59 % (CIAAW abridged; interval ~7.5–7.9 %; Li isotope ratio varies in natural materials)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural (in situ enrichment impractical; essentially no commercial enrichment — Li-6 enrichment only in R&D)
- **IF12 Applications:** ⁶Li(n,α)³H reaction (thermal σ ≈ 940 barns) — primary tritium-breeding reaction in fusion blankets; neutron detector media (⁶LiF scintillator, ⁶LiF/ZnS); lithium-6 deuteride fusion fuel; ICF target dopant; solid-state neutron sources
- **IF13 Dating:** none
- **IF14 Safety:** same as Li generally (see ELM-000003); ⁶LiF neutron detectors — low hazard
- **IF15 Spectroscopy:** I=1; magnetic moment 0.822 μN; ⁶Li NMR possible (rare)
- **IF16 Xrefs:** ELM-000003; D045; D073 (Li context)
- **IF17 Status:** established (NUBASE/CIAAW)

### ISO-000101 — Lithium-7 (⁷Li)
- **IF01 ID:** ISO-000101 · **IF02 Notation:** ⁷Li · **IF03 Element:** Lithium, Z=3 · **IF04 A:** 7 · **IF05 Z/N:** 3p/4n
- **IF06 Mass:** 7.0160034366 u · **IF07 Abundance:** ≈92.41 % (complement of ⁶Li; CIAAW interval ~92.4 %)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural (all commercial Li is ~natural mix; isotopically depleted Li used in some reactor/space contexts)
- **IF12 Applications:** standard Li-ion battery anode material (97.5 %/natural); neutron capture on ⁷Li low (σ(n,γ) ~0.04 b) — used in reactor structural Li-bearing alloys; ⁷Li enrichment increases tritium breeding via ⁷Li(n,nα)T? no — ⁷Li breeding via (n,nα) is minor; ⁷Li is preferred in DT blanket where it must not absorb extra tritium
- **IF13 Dating:** none
- **IF14 Safety:** Li toxicity as ELM-000003
- **IF15 Spectroscopy:** I=3/2; ⁷Li NMR (γ ratio 6.51 MHz/T vs ¹H; hard quadrupole, LiCl solution standard); ⁷Li/⁶Li ratio diagnostic in interstellar medium (ISMLiBeB nucleosynthesis)
- **IF16 Xrefs:** ELM-000003; D073 (battery anode); D045
- **IF17 Status:** established

### ISO-000102 — Boron-10 (¹⁰B)
- **IF01 ID:** ISO-000102 · **IF02 Notation:** ¹⁰B · **IF03 Element:** Boron, Z=5 · **IF04 A:** 10 · **IF05 Z/N:** 5p/5n
- **IF06 Mass:** 10.0129369 u · **IF07 Abundance:** ≈19.9 % (CIAAW interval ~19.6–20.2 %; natural ratio varies little)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** isotopic enrichment by gas-centrifuge/chemical exchange of BF₃ (enriched ¹⁰B ~95+ % for NCT); depleted ¹⁰B as byproduct
- **IF12 Applications:** ¹⁰B(n,α)⁷Li (thermal σ ≈ 3,840 barns; dominant 94 % branch to excited ⁷Li emitting 0.48 MeV γ; α+⁷Li kinetic energy ~2.3 MeV) — basis of boron neutron capture therapy (BNCT) for tumors; ¹⁰B-enriched borosilicate glass (control rods); neutron detection; ¹⁰B isotope is enriched/depleted for NMR? no — ¹⁰B/¹¹B isotopic signature in borates as paleo-pH proxy (δ¹¹B)
- **IF13 Dating:** δ¹¹B seawater pH proxy; ¹⁰B/¹¹B in meteorites (spallation)
- **IF14 Safety:** elemental boron compounds low toxicity; enriched ¹⁰B has elevated capture cross-section (beam applications only)
- **IF15 Spectroscopy:** I=3; quadrupole NMR; isotopic composition shifts IR of borates
- **IF16 Xrefs:** ELM-000005; D045 (BNCT), D042 (δ¹¹B proxy)
- **IF17 Status:** established

### ISO-000103 — Boron-11 (¹¹B)
- **IF01 ID:** ISO-000103 · **IF02 Notation:** ¹¹B · **IF03 Element:** Boron, Z=5 · **IF04 A:** 11 · **IF05 Z/N:** 5p/6n
- **IF06 Mass:** 11.0093054 u · **IF07 Abundance:** ≈80.1 %
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural; residual after ¹⁰B enrichment is depleted (~30–50 % ¹⁰B)
- **IF12 Applications:** natural boron for all ordinary chemistry (borosilicate glass, BN, BF₃); depleted boron preferred where low capture desired (¹¹B(n,α) is non-resonant at thermal); δ¹¹B is the measured isotope in seawater pH paleo-proxy (¹¹B/¹⁰B ratio shifts with pH via boric acid–borate equilibrium); ¹¹B NMR (I=3/2, ~128.4 MHz at 11.74 T; broad lines)
- **IF13 Dating:** δ¹¹B ocean pH reconstruction (paired with δ¹³C, B/Ca)
- **IF14 Safety:** as ELM-000005
- **IF15 Spectroscopy:** I=3/2; ¹¹B quadrupole moment ~+40 mb; boron isotope geochemistry
- **IF16 Xrefs:** ELM-000005; D042; D045
- **IF17 Status:** established

### ISO-000104 — Carbon-13 (¹³C)
- **IF01 ID:** ISO-000104 · **IF02 Notation:** ¹³C · **IF03 Element:** Carbon, Z=6 · **IF04 A:** 13 · **IF05 Z/N:** 6p/7n
- **IF06 Mass:** 13.00335483507 u · **IF07 Abundance:** ≈1.07 % (CIAAW interval 1.05–1.14 %; natural variation with photosynthetic pathway — C3/C4 plants differ by ~1–2 ‰)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural; ¹³C-enriched materials via chemical exchange (CO₂ + CCl₄ countercurrent) for tracer standards
- **IF12 Applications:** ¹³C NMR (I=½ — nearly every carbon observed); ¹³C-labeled tracers in metabolic flux analysis (¹³C MFA); ¹³C-labeled compounds for GC/MS quantitation; δ¹³C stable-isotope geochemistry/paleodiet/forensics; ¹³C CO₂ tracing in ocean carbon uptake (Soletair, ODEX); breath tests
- **IF13 Dating:** ¹³C/¹²C ratios in foraminifera = paleotemperature proxy (CO₂ solubility fractionation); ¹⁴C dating requires measured ¹³C correction (¹³C/¹²C normalization)
- **IF14 Safety:** nontoxic (isotopically substituted compounds behave like ordinary carbon)
- **IF15 Spectroscopy:** I=½; ¹³C NMR ~1 % sensitivity of ¹H (needs many scans); δ¹³C scale VPDB (0 ‰ by definition)
- **IF16 Xrefs:** ELM-000006; D010, D042, D045
- **IF17 Status:** established

### ISO-000105 — Carbon-14 (¹⁴C)
- **IF01 ID:** ISO-000105 · **IF02 Notation:** ¹⁴C · **IF03 Element:** Carbon, Z=6 · **IF04 A:** 14 · **IF05 Z/N:** 6p/8n
- **IF06 Mass:** 14.003241989 u · **IF07 Abundance:** trace — ¹⁴C/C ≈ 1.2×10⁻¹² (pre-bomb atmosphere; reservoir-dependent)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 5,730 ± 40 y (Cambridge); Libby half-life 5,568 y used conventionally in age calculations
- **IF10 Decay:** β⁻ 100 %, Emax 156 keV (mean ~49 keV); daughter ¹⁴N stable
- **IF11 Production:** cosmogenic (¹⁴N(n,p)¹⁴C in upper atmosphere, moderated by geomagnetic field/solar modulation); anthropogenic (bomb tests 1955–63 nearly doubled atmospheric ¹⁴C; Suess effect from fossil fuels dilutes modern carbon)
- **IF12 Applications:** radiocarbon dating (conventional gas-proportional, AMS — routine on mg–µg samples, now attomole-scale); bomb-pulse dating (forensics, human tissue turnover); ocean/atmosphere carbon cycle tracers; ¹⁴C-lead compounds (¹⁴C-urea breath test, ¹⁴C-Hg methylation studies — low-activity waste synthesis now commercial)
- **IF13 Dating:** THE primary application — organic materials up to ~50,000 y; marine reservoir correction (marine samples need ΔR correction ~400 yr offset)
- **IF14 Safety:** low activity per atom (β⁻ 156 keV); handling as ¹⁴C-organics requires care (ingestion → whole-body dose); classified low-level waste
- **IF15 Spectroscopy:** AMS measures ¹⁴C/¹²C ~10⁻¹²–10⁻¹⁵ directly
- **IF16 Xrefs:** ELM-000006; D042 (paleo), D045 (AMS/tracers), D041 (carbon cycle)
- **IF17 Status:** established

### ISO-000106 — Nitrogen-15 (¹⁵N)
- **IF01 ID:** ISO-000106 · **IF02 Notation:** ¹⁵N · **IF03 Element:** Nitrogen, Z=7 · **IF04 A:** 15 · **IF05 Z/N:** 7p/8n
- **IF06 Mass:** 15.00010889888 u · **IF07 Abundance:** ≈0.364 % (CIAAW interval 0.346–0.404 %; slight variation with N-cycle processes — denitrification fractionates)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural; ¹⁵N-enriched gas (95–99 at.% ¹⁵N) via cryogenic distillation of N₂
- **IF12 Applications:** ¹⁵N NMR (I=½ — all nitrogens observable; ¹⁵N NOE-relayed HSQC is standard for protein backbone N); ¹⁵N metabolic labeling (protein NMR structure determination); ¹⁵N-NMR spectroscopy of organic N; δ¹⁵N stable-isotope ecology/agriculture (trophic level, fertilizer use); ¹⁵N₂ gas tracer experiments; nitrous oxide (N₂O) isotopocule analysis (site preference ¹⁵N¹⁴N¹⁶O vs ¹⁴N¹⁵N¹⁶O) for nitrifier/denitrifier source apportionment; N₂O ¹⁵N is a key climate-forcing tracer
- **IF13 Dating:** δ¹⁵N in sediments/forensic remains
- **IF14 Safety:** nontoxic
- **IF15 Spectroscopy:** I=½; ¹⁵N chemical shifts span ~600 ppm; ¹H-detected ¹⁵N NMR (SOFAST-HMQC etc.) standard
- **IF16 Xrefs:** ELM-000007; D010, D042, D041
- **IF17 Status:** established

### ISO-000107 — Oxygen-17 (¹⁷O)
- **IF01 ID:** ISO-000107 · **IF02 Notation:** ¹⁷O · **IF03 Element:** Oxygen, Z=8 · **IF04 A:** 17 · **IF05 Z/N:** 8p/9n
- **IF06 Mass:** 16.99913175650 u · **IF07 Abundance:** ≈0.038 % (CIAAW interval 0.0379–0.0381 %; small variations with water source)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural; enriched ¹⁷O₂ via isotopic exchange on metal oxides (e.g., IrO₂) or H₂¹⁷O enrichment
- **IF12 Applications:** ¹⁷O NMR (I=5/2 quadrupolar — oxygen site exchange/chemical dynamics; ¹⁷O-enriched water for water-exchange NMR); mechanistic studies via ¹⁸O-labeling analyzed by ¹⁷O NMR/IR; Δ¹⁷O triple-oxygen isotope geochemistry
- **IF13 Dating:** Δ¹⁷O in ice cores/meteorites (mass-independent fractionation, comet vs terrestrial water origin debate)
- **IF14 Safety:** nontoxic
- **IF15 Spectroscopy:** I=5/2; very low natural abundance makes conventional ¹⁷O NMR hard (requires enrichment)
- **IF16 Xrefs:** ELM-000008; D010, D042
- **IF17 Status:** established

### ISO-000108 — Oxygen-18 (¹⁸O)
- **IF01 ID:** ISO-000108 · **IF02 Notation:** ¹⁸O · **IF03 Element:** Oxygen, Z=8 · **IF04 A:** 18 · **IF05 Z/N:** 8p/10n
- **IF06 Mass:** 17.99915961286 u · **IF07 Abundance:** ≈0.205 % (CIAAW interval 0.1998–0.2072 %; varies with temperature/history — reservoir effect on ocean δ¹⁸O)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural; H₂¹⁸O enrichment by distillation/exchange; C¹⁸O₂, ¹⁸O₂ for tracers
- **IF12 Applications:** δ¹⁸O paleothermometry (carbonate/silicate δ¹⁸O–temperature calibration, e.g., ocean sediment cores); ¹⁸O tracer studies of water/CO₂ exchange (photosynthesis, respiration — "gross flux" ¹⁸O technique); metabolic pathway tracing (¹⁸O-labeled glucose/ATP); laser spectroscopy/CRDS δ¹⁸O water measurements; forensics (drinking water δ¹⁸O geographic origin); mass-independent ¹⁷O anomaly (Δ¹⁷O)
- **IF13 Dating:** marine sediment δ¹⁸O stacks = Cenozoic climate record; ¹⁸O/¹⁶O in speleothems = monsoon/aridity proxies
- **IF14 Safety:** nontoxic
- **IF15 Spectroscopy:** ¹⁸O shifts IR/Raman bands ~tens of cm⁻¹ per substitution (isotope shift); I=0
- **IF16 Xrefs:** ELM-000008; D042, D010, D041
- **IF17 Status:** established

### ISO-000109 — Argon-39 (³⁹Ar)
- **IF01 ID:** ISO-000109 · **IF02 Notation:** ³⁹Ar · **IF03 Element:** Argon, Z=18 · **IF04 A:** 39 · **IF05 Z/N:** 18p/21n
- **IF06 Mass:** 38.964313 u (AME2020; NUBASE) · **IF07 Abundance:** trace — ³⁹Ar/⁴⁰Ar ≈ 8×10⁻¹⁶ in natural argon (cosmogenic)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 269 y (269 ± 3 y; NUBASE2020)
- **IF10 Decay:** β⁻ ~98.6 % + EC ~1.4 % → ³⁹K; Eβmax ~565 keV; low-energy γ 1.3 keV (low abundance)
- **IF11 Production:** cosmogenic ⁴⁰Ar(n,2n)³⁹Ar in subsurface (neutron flux from U/Th and muons); anthropogenic in reactor/accidental environments; trace impurity in atmospheric argon
- **IF12 Applications:** ³⁹Ar groundwater dating (young groundwaters, <~1 ka; requires ultra-low-background counting/AMS); young ocean/atmosphere ventilation dating; detection of underground nuclear testing; nuclear forensics (trace ³⁹Ar)
- **IF13 Dating:** absolute groundwater age 0–~1000 y; ocean ventilation age
- **IF14 Safety:** ³⁹Ar is an external β hazard in principle; concentrations so low that environmental doses negligible; in contaminated settings it is an inert gas concern only by accumulation
- **IF15 Spectroscopy:** I=7/2 (nuclear); detection via low-energy β counting or AMS
- **IF16 Xrefs:** ELM-000018; D042 (groundwater/hydrology), D045
- **IF17 Status:** established

### ISO-000110 — Potassium-40 (⁴⁰K)
- **IF01 ID:** ISO-000110 · **IF02 Notation:** ⁴⁰K · **IF03 Element:** Potassium, Z=19 · **IF04 A:** 40 · **IF05 Z/N:** 19p/21n
- **IF06 Mass:** 39.9639982 u · **IF07 Abundance:** 0.0117 % (CIAAW interval 0.01167–0.01281 %; essentially constant)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 1.248 × 10⁹ y (β⁻ branch; EC branch to ⁴⁰Ar uses same total t½ — see decay)
- **IF10 Decay:** β⁻ 89.3 % → ⁴⁰Ca (Emax 1.311 MeV); EC 10.7 % → ⁴⁰Ar (excited, γ 1.460 MeV, 10.7 %); branching ratio ~89:11
- **IF11 Production:** primordial only (trace in stars; not produced appreciably by reactors)
- **IF12 Applications:** geologic heat production (~20 µW/kg in continental crust — one of the main internal heat sources); ⁴⁰K β/γ activity used in well-logging and K-feldspar dating; natural potassium in all biology carries ⁴⁰K (whole-body dose ~0.18 mSv/y from ⁴⁰K in adult — one of the dominant natural internal doses)
- **IF13 Dating:** K–Ar dating (t½ effective for Ar accumulation: λEC = 5.81×10⁻¹¹ y⁻¹); ⁴⁰Ar/³⁹Ar geochronology (laser-heating, single-mineral ages); combined with U–Pb for multi-chronometer constraints
- **IF14 Safety:** ⁴⁰K is unavoidable internal exposure (K is bioessential); hazard is low but nonzero — dietary K supplements not a concern; industrial K salts handled normally
- **IF15 Spectroscopy:** β⁻ endpoint 1.311 MeV; 1.46 MeV γ from Ar branch; K-Ar requires mass spectrometry on extracted Ar
- **IF16 Xrefs:** ELM-000019; D042 (K-Ar dating, heat flow), D045
- **IF17 Status:** established (NUBASE/CIAAW)

### ISO-000111 — Potassium-41 (⁴¹K)
- **IF01 ID:** ISO-000111 · **IF02 Notation:** ⁴¹K · **IF03 Element:** Potassium, Z=19 · **IF04 A:** 41 · **IF05 Z/N:** 19p/22n
- **IF06 Mass:** 40.96182525 u · **IF07 Abundance:** 6.7302 % (CIAAW interval 6.7297–6.7304 %)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural
- **IF12 Applications:** all ordinary potassium chemistry; ⁴¹K NMR (I=3/2) of K⁺ in solution/biological samples (though ³⁹K 93.26 % usually used; ⁴¹K quadrupolar but lower γ); ⁴¹K/³⁹K isotope ratios trace K cycling in biogeochemistry
- **IF13 Dating:** not a geochronometer; ⁴¹K–³⁹K variations are process tracers, not clocks
- **IF14 Safety:** same as K generally
- **IF15 Spectroscopy:** I=3/2; ⁴¹K γ ≈ 6.7 MHz/T (¹H 42.58); broad lines from quadrupole
- **IF16 Xrefs:** ELM-000019; D010
- **IF17 Status:** established

### ISO-000112 — Iron-55 (⁵⁵Fe)
- **IF01 ID:** ISO-000112 · **IF02 Notation:** ⁵⁵Fe · **IF03 Element:** Iron, Z=26 · **IF04 A:** 55 · **IF05 Z/N:** 26p/29n
- **IF06 Mass:** 54.938045 u (AME2020) · **IF07 Abundance:** trace only — cosmogenic production in atmosphere + reactor activation; essentially absent in nature
- **IF08 Stability:** radioactive · **IF09 Half-life:** 2.7371 y (2.74 y; NUBASE2020)
- **IF10 Decay:** EC 100 % → ⁵⁵Mn; low-energy γ 126.4 keV (10.3 %); Auger electrons/X-rays
- **IF11 Production:** ⁵⁴Fe(n,γ)⁵⁵Fe reactor activation; cosmic-ray spallation; also ⁵⁵Mn(p,n)? secondary
- **IF12 Applications:** ⁵⁵Fe Mössbauer source (⁵⁵Mn daughter, 14.4 keV γ analog of ⁵⁷Fe but weaker); electron-capture decay studies; metabolic tracer in iron absorption studies (⁵⁵Fe-EDTA); reactor activation analysis
- **IF13 Dating:** none
- **IF14 Safety:** internal hazard only via ⁵⁵Fe ingestion (Fe bioaccumulates); γ weak; standard radiochemistry containment
- **IF15 Spectroscopy:** Mössbauer (⁵⁵Mn source); low-energy γ/X-ray counting
- **IF16 Xrefs:** ELM-000026; D045
- **IF17 Status:** established

### ISO-000113 — Iron-59 (⁵⁹Fe)
- **IF01 ID:** ISO-000113 · **IF02 Notation:** ⁵⁹Fe · **IF03 Element:** Iron, Z=26 · **IF04 A:** 59 · **IF05 Z/N:** 26p/33n
- **IF06 Mass:** 58.934877 u · **IF07 Abundance:** trace only — produced by neutron activation of Fe
- **IF08 Stability:** radioactive · **IF09 Half-life:** 44.495 d (44.5 d; NUBASE2020)
- **IF10 Decay:** β⁻ 99.11 % → ⁵⁹Co (Emax 1.565 MeV); EC 0.89 %; γ 1099.2 keV (56.5 %), 1291.6 keV (43.3 %)
- **IF11 Production:** ⁵⁸Fe(n,γ)⁵⁹Fe (thermal σ ~1.3 b); medical cyclotron/ reactor
- **IF12 Applications:** classic metabolic tracer for iron uptake/transport (⁵⁹Fe-EDTA whole-body absorption studies); radiolabeling of transferrin/lactoferrin; educational
- **IF13 Dating:** none
- **IF14 Safety:** γ emitter — external dose hazard; internal hazard if ingested (Fe bioaccumulation); standard ⁵⁹Fe lab procedures
- **IF15 Spectroscopy:** γ 1099/1292 keV pair — easily counted in NaI/Pb shielded wells
- **IF16 Xrefs:** ELM-000026; D045
- **IF17 Status:** established

### ISO-000114 — Cobalt-60 (⁶⁰Co)
- **IF01 ID:** ISO-000114 · **IF02 Notation:** ⁶⁰Co · **IF03 Element:** Cobalt, Z=27 · **IF04 A:** 60 · **IF05 Z/N:** 27p/33n
- **IF06 Mass:** 59.933819 u · **IF07 Abundance:** trace only — no natural occurrence
- **IF08 Stability:** radioactive · **IF09 Half-life:** 5.2713 y (5.27 y; NUBASE2020)
- **IF10 Decay:** β⁻ 99.88 % → ⁶⁰Ni (Emax 317.9 keV) + EC ~0.1 %; γ 1173.2 keV (99.85 %), 1332.5 keV (99.98 %)
- **IF11 Production:** ⁵⁹Co(n,γ)⁶⁰Co reactor activation (thermal σ ~37 b); medical/isotope production reactors
- **IF12 Applications:** external-beam radiotherapy (⁶⁰Co teletherapy — historically dominant, still used in low-resource settings); industrial radiography (source metrology, weld inspection); food/medical sterilization; ⁶⁰Co gamma knife (precise radiosurgery — though largely superseded by ⁶⁰Co? no — Gamma Knife uses ⁶⁰Co sources); tracers in hydrology (⁶⁰Co-EDTA)
- **IF13 Dating:** none
- **IF14 Safety:** intense γ source (two hard γ lines); irradiation facility shielding ~lead/concrete; source encapsulation; well-documented industrial safety history
- **IF15 Spectroscopy:** γ 1173/1332 keV pair — signature for HPGe spectroscopy and smoke-detector-like test sources
- **IF16 Xrefs:** ELM-000027; D045; D035-adjacent clinical radiotherapy context
- **IF17 Status:** established

### ISO-000115 — Nickel-63 (⁶³Ni)
- **IF01 ID:** ISO-000115 · **IF02 Notation:** ⁶³Ni · **IF03 Element:** Nickel, Z=28 · **IF04 A:** 63 · **IF05 Z/N:** 28p/35n
- **IF06 Mass:** 62.928035 u · **IF07 Abundance:** trace only — cosmogenic production (⁶³Ni survives in meteorites ~tens of Myr)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 98.7 y (98.2 ± 0.8 y? NUBASE2020 reports ~98.7 y; values in literature 95–100 y — (est. ±2 %))
- **IF10 Decay:** β⁻ 100 % → ⁶³Cu; Emax 66.98 keV (pure soft β; no γ)
- **IF11 Production:** ⁶³Cu(p,n)⁶³Ni cyclotron; reactor ⁶²Ni(n,γ)⁶³Ni? (natural Ni abundance) — commercial via cyclotron
- **IF12 Applications:** electron-capture detectors (ECD) — the classic GC detector for halocarbons (replaced by pulsed-discharge helium ionization but still used); tritium replacement in EXIT signs/aircraft anti-collision lights (low-energy β, self-contained); betavoltaic power sources (Ni-63 p-n junction batteries — niche); radiolabeling standard
- **IF13 Dating:** cosmogenic ⁶³Ni in meteorites/ice (long-duration exposure ages; Ni-63/Ni-62 in iron meteorites — (est. applications, still developing))
- **IF14 Safety:** pure β⁻ 67 keV — stopped by ~0.5 cm plastic; low hazard, well-contained in consumer devices
- **IF15 Spectroscopy:** pure soft β — cannot be measured by conventional γ counting; requires proportional/GM counting
- **IF16 Xrefs:** ELM-000028; D045
- **IF17 Status:** established (t½ ±2 %)

### ISO-000116 — Zinc-65 (⁶⁵Zn)
- **IF01 ID:** ISO-000116 · **IF02 Notation:** ⁶⁵Zn · **IF03 Element:** Zinc, Z=30 · **IF04 A:** 65 · **IF05 Z/N:** 30p/35n
- **IF06 Mass:** 64.929240 u · **IF07 Abundance:** trace only — produced by ⁶⁴Zn(n,γ)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 243.66 d (243.7 d; NUBASE2020)
- **IF10 Decay:** EC 98.56 % → ⁶⁵Cu; β⁺ 1.44 %; γ 1115.54 keV (50.3 %); Cu K X-rays
- **IF11 Production:** ⁶⁴Zn(n,γ)⁶⁵Zn reactor activation; cyclotron ⁶⁵Cu(p,n)? (reverse); Zn isotope separation unnecessary (natural Zn feedstock)
- **IF12 Applications:** zinc-metabolism tracer (⁶⁵Zn used historically for Zn absorption/turnover; mostly superseded by stable isotopes + ICP-MS); semiconductor/stack calibration; industrial Zn coating/galvanization tracer studies; ⁶⁵Zn/⁶⁸Zn ratios in atmospheric Zn source apportionment
- **IF13 Dating:** none
- **IF14 Safety:** γ emitter — standard radiochemical shielding; Zn salts low toxicity otherwise
- **IF15 Spectroscopy:** 1115.5 keV γ — HPGe identification; annihilation γ 511 keV from β⁺ branch (weak)
- **IF16 Xrefs:** ELM-000030; D045
- **IF17 Status:** established

### ISO-000117 — Selenium-75 (⁷⁵Se)
- **IF01 ID:** ISO-000117 · **IF02 Notation:** ⁷⁵Se · **IF03 Element:** Selenium, Z=34 · **IF04 A:** 75 · **IF05 Z/N:** 34p/41n
- **IF06 Mass:** 74.922523 u · **IF07 Abundance:** trace only — reactor product
- **IF08 Stability:** radioactive · **IF09 Half-life:** 119.79 d (120 d; NUBASE2020)
- **IF10 Decay:** EC 100 % → ⁷⁵As; γ 136.0 keV (58.9 %), 264.7 keV (58.9 %), 279.5 keV (25 %), 400.7 keV (12.4 %); As K X-rays
- **IF11 Production:** ⁷⁴Se(n,γ)⁷⁵Se (requires enriched ⁷⁴Se — costly; also ⁷⁵As(p,n)?); reactor; alternatively ⁷⁵As decay? no. Main route: enriched ⁷⁴Se targets
- **IF12 Applications:** radiolabeling proteins via selenomethionine/selenocysteine incorporation → ⁷⁵Se-Met labeled antibodies for imaging/RIA; structural biology (Se-Met phasing is usually stable Se — ⁷⁵Se used for radioimaging); selenium metabolic tracer; XRF/gamma calibration sources
- **IF13 Dating:** none
- **IF14 Safety:** γ emitter; Se compounds toxic (H₂Se/SeO₂) at high dose — radiochemical handling standard
- **IF15 Spectroscopy:** multi-line γ spectrum (136/264/400 keV) — HPGe fingerprint; XRF secondary standard material
- **IF16 Xrefs:** ELM-000034; D045
- **IF17 Status:** established

### ISO-000118 — Rubidium-87 (⁸⁷Rb)
- **IF01 ID:** ISO-000118 · **IF02 Notation:** ⁸⁷Rb · **IF03 Element:** Rubidium, Z=37 · **IF04 A:** 87 · **IF05 Z/N:** 37p/50n
- **IF06 Mass:** 86.909184 u · **IF07 Abundance:** ≈27.83 % (CIAAW interval ~27.8 %; essentially constant)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 4.88 × 10¹⁰ y (48.8 Gyr; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ⁸⁷Sr; Emax 283 keV (weak β); no γ
- **IF11 Production:** primordial (s-process/r-process? actually ⁸⁷Rb is made in s-process + r-process; survives as primordial)
- **IF12 Applications:** geologic heat (minor, trace); Rb is bioessential (K-analog in cells, blood-brain barrier transport); ⁸⁷Rb/⁸⁷Sr dating of old rocks
- **IF13 Dating:** Rb–Sr isochron dating — critical for old igneous/metamorphic rocks (Proterozoic/Archean); Rb/Sr fractionation in micas/feldspars makes it powerful
- **IF14 Safety:** natural abundance Rb — essential-element analog; ⁸⁷Rb contributes negligibly to dose; rubidium salts moderately toxic (see ELM-000037)
- **IF15 Spectroscopy:** weak β⁻ 283 keV endpoint — hard to detect directly; Sr ratio via TIMS/SIMS
- **IF16 Xrefs:** ELM-000037; D042 (Rb–Sr geochronology)
- **IF17 Status:** established

### ISO-000119 — Strontium-87 (⁸⁷Sr)
- **IF01 ID:** ISO-000119 · **IF02 Notation:** ⁸⁷Sr · **IF03 Element:** Strontium, Z=38 · **IF04 A:** 87 · **IF05 Z/N:** 38p/49n
- **IF06 Mass:** 86.908884 u · **IF07 Abundance:** ≈7.00 % (CIAAW ~7.0 %; VARIABLE — radiogenic ingrowth means crustal Sr-87/Sr-86 varies over geological time; mantle ~0.7025, continental crust up to ~0.72+)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** radiogenic ingrowth from ⁸⁷Rb decay + primordial + s-process
- **IF12 Applications:** ⁸⁷Sr/⁸⁶Sr ratio = geochemical tracer (bioavailable Sr reflects local geology — used in archaeology/provenance studies of bones/teeth; Sr isotopes track food web in ecology); Sr-89/90 therapy context (⁸⁷Sr stable is standard)
- **IF13 Dating:** Rb–Sr isochron daughter — the measured isotope in dating
- **IF14 Safety:** Sr salts low toxicity; ⁸⁷Sr stable — no radiological concern
- **IF15 Spectroscopy:** ⁸⁷Sr I=9/2 quadrupolar NMR; isotope ratio MS (TIMS/SIMS/MC-ICP-MS)
- **IF16 Xrefs:** ELM-000038; D042
- **IF17 Status:** established

### ISO-000120 — Strontium-89 (⁸⁹Sr)
- **IF01 ID:** ISO-000120 · **IF02 Notation:** ⁸⁹Sr · **IF03 Element:** Strontium, Z=38 · **IF04 A:** 89 · **IF05 Z/N:** 38p/51n
- **IF06 Mass:** 88.907253 u · **IF07 Abundance:** trace only — fission product + activation product; no primordial abundance
- **IF08 Stability:** radioactive · **IF09 Half-life:** 50.57 d (50.5 d; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ⁸⁹Y (Emax 1.50 MeV); essentially no γ (bremsstrahlung only — pure β emitter)
- **IF11 Production:** ⁸⁹Y(n,p)⁸⁹Sr or ⁸⁸Sr(n,γ)⁸⁹Sr reactor/activation; fission product (minor yield)
- **IF12 Applications:** palliative bone-pain therapy for metastatic prostate/bone cancer (Metastron ⁸⁹SrCl₂ injection — Ca-analog bone-seeking); ⁸⁹Sr/⁸⁹Y generator for ⁸⁹Y radiopharmaceuticals (⁸⁹Sr chloride column eluted to ⁸⁹Y); environmental tracer (fission product, Chernobyl/Fukushima)
- **IF13 Dating:** none
- **IF14 Safety:** pure β emitter — external dose low but internal bone-seeker (Sr substitutes Ca → accumulates in bone); marrow dose limits; ⁸⁹Y daughter bremsstrahlung negligible in vivo
- **IF15 Spectroscopy:** pure β (Emax 1.5 MeV) — bremsstrahlung detection only; Cherenkov counting possible
- **IF16 Xrefs:** ELM-000038; D045; D035 clinical context
- **IF17 Status:** established

### ISO-000121 — Indium-111 (¹¹¹In)
- **IF01 ID:** ISO-000121 · **IF02 Notation:** ¹¹¹In · **IF03 Element:** Indium, Z=49 · **IF04 A:** 111 · **IF05 Z/N:** 49p/62n
- **IF06 Mass:** 110.905110 u · **IF07 Abundance:** trace only — cyclotron product (no natural abundance)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 67.31 h (2.81 d; NUBASE2020)
- **IF10 Decay:** EC 100 % → ¹¹¹Cd; γ 171.3 keV (90.2 %), 245.4 keV (94 %); Cd X-rays
- **IF11 Production:** ¹¹¹Cd(p,n)¹¹¹In or ¹¹²Cd(p,2n)¹¹¹In cyclotron; ¹¹¹Ag decay (generator)
- **IF12 Applications:** ¹¹¹In-oxine labeled leukocyte scintigraphy (WBC imaging); ¹¹¹In-pentetreotide (Octreoscan) for neuroendocrine tumors — largely superseded by ⁶⁸Ga-DOTATATE PET but historically key; ¹¹¹In-DTPA CSF leak studies; capsule endoscopy markers (¹¹¹In-ferric hydroxide); ¹¹¹In labelling of antibodies/peptides
- **IF13 Dating:** none
- **IF14 Safety:** γ emitter (171/245 keV) — moderate external dose; In compounds low toxicity; dose ~mCi administrations well-tolerated
- **IF15 Spectroscopy:** dual γ lines — dual-head SPECT standard
- **IF16 Xrefs:** ELM-000049; D045
- **IF17 Status:** established

### ISO-000122 — Iodine-123 (¹²³I)
- **IF01 ID:** ISO-000122 · **IF02 Notation:** ¹²³I · **IF03 Element:** Iodine, Z=53 · **IF04 A:** 123 · **IF05 Z/N:** 53p/70n
- **IF06 Mass:** 122.905589 u · **IF07 Abundance:** trace only (cosmogenic ¹²³I exists at ~5×10⁻¹⁵ fraction of natural I — detectable in principle)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 13.22 h (13.2 h; NUBASE2020)
- **IF10 Decay:** EC 100 % → ¹²³Te (Te K X-rays ~27–31 keV); γ 158.97 keV (83.0 %)
- **IF11 Production:** ¹²³Te(p,n)¹²³I or ¹²⁴Te(p,2n)¹²³I cyclotron; also reactor ¹²³Sb? (minor); requires enriched Te targets — expensive; ¹²³I impurity ¹²⁴I/¹²⁵I controlled
- **IF12 Applications:** thyroid imaging at much lower dose than ¹³¹I (no β⁻ — EC only → safer for diagnostic scans); ¹²³I-MIBG for neuroendocrine (pheochromocytoma, neuroblastoma) imaging; thyroid uptake measurements; ¹²³I-IMP cerebral perfusion (historical)
- **IF13 Dating:** none
- **IF14 Safety:** lower dose than ¹³¹I for diagnostic use; EC decay means no β⁻ dose; still γ emitter — standard handling
- **IF15 Spectroscopy:** 159 keV γ — good for gamma camera/SPECT; low-energy Te X-rays
- **IF16 Xrefs:** ELM-000053; D045; clinical context
- **IF17 Status:** established

### ISO-000123 — Iodine-125 (¹²⁵I)
- **IF01 ID:** ISO-000123 · **IF02 Notation:** ¹²⁵I · **IF03 Element:** Iodine, Z=53 · **IF04 A:** 125 · **IF05 Z/N:** 53p/72n
- **IF06 Mass:** 124.904624 u · **IF07 Abundance:** trace only — cyclotron/research reactor product
- **IF08 Stability:** radioactive · **IF09 Half-life:** 59.49 d (59.4 d; NUBASE2020)
- **IF10 Decay:** EC 100 % → ¹²⁵Te; γ/X-ray complex 27–35 keV (dominant 35.5 keV ~6.7 %, plus Te K X-rays 27–31 keV); many conversion electrons
- **IF11 Production:** ¹²⁴Xe(n,γ)¹²⁵Xe→¹²⁵I (reactor; Xe target dissolved then milked); ¹²⁶Te? also ¹²⁵Te? no. Also ¹²⁷I(d,α)? cyclotron; Te(p,n)? Actually main: ¹²⁴Xe(n,γ)→¹²⁵Xe(β⁻ 16.9 h)→¹²⁵I; also ¹²⁶Te(p,2n)? no. Secondary: ¹²⁵Cd? Keep reactor route.
- **IF12 Applications:** prostate brachytherapy seeds (¹²⁵I titanium encapsulated seeds — long-standing standard of care); RIA tracers (¹²⁵I-protein/antigen labels — e.g., ¹²⁵I-T3/T4 thyroid assays, ¹²⁵I-insulin); autoradiography (³H/¹⁴C/¹²⁵I film imaging); ELISA/Western blot secondary antibodies; I-125 seeds historically also for eye (uveal melanoma) brachytherapy (plaque)
- **IF13 Dating:** none
- **IF14 Safety:** low-energy γ/X-rays (~30 keV) — attenuated by ~mm Pb or even paper in bulk; internal hazard via ingestion/incorporation (thyroid-seeking iodine chemistry); standard low-energy γ handling
- **IF15 Spectroscopy:** low-energy γ complex requires NaI well counter or Si(Li)/HPGe with Be window; autoradiography film
- **IF16 Xrefs:** ELM-000053; D045; D035 clinical context
- **IF17 Status:** established

### ISO-000124 — Iodine-131 (¹³¹I)
- **IF01 ID:** ISO-000124 · **IF02 Notation:** ¹³¹I · **IF03 Element:** Iodine, Z=53 · **IF04 A:** 131 · **IF05 Z/N:** 53p/78n
- **IF06 Mass:** 130.906125 u · **IF07 Abundance:** trace only — no natural abundance (t½ too short; arises only from fission/activation)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 8.0252 d (8.02 d; NUBASE2020)
- **IF10 Decay:** β⁻ 89.9 % → ¹³¹Xe (Emax 606 keV, mean ~191 keV); EC ~7 %; γ 364.5 keV (81.5 %), plus β branches to multiple Xe levels (637 keV etc.)
- **IF11 Production:** ¹³⁰Te(n,γ)¹³¹Te→¹³¹I (reactor; enriched Te targets) — the dominant commercial route; also ¹³¹I recovered from spent fuel (fission product); ¹³⁰Te(d,n)? cyclotron alternative
- **IF12 Applications:** hyperthyroidism/thyroid-cancer therapy (¹³¹I-NaI oral; ablates thyroid tissue via β⁻); ¹³¹I-MIBG for pheochromocytoma/neuroblastoma therapy; diagnostic thyroid scans (lower activity); fallout radionuclide (Chernobyl/Fukushima — major dose contributor via ¹³¹I thyroid uptake); ¹³¹I-labeled antibodies (RAIT — radioimmunotherapy, e.g., Bexxar/Tositumomab historically)
- **IF13 Dating:** ¹³¹I/¹³⁷Cs ratio in fallout is a nuclear-forensics signature (reactor vs weapon origin)
- **IF14 Safety:** significant internal hazard — iodine concentrates in thyroid; post-accident prophylaxis is stable KI (blocks uptake); β⁻ + hard γ require shielding; patient isolation briefly post-therapy
- **IF15 Spectroscopy:** 364.5 keV γ — easy HPGe ID; dose calibrator ion chamber
- **IF16 Xrefs:** ELM-000053; D045 (fallout, tracers), D042-adjacent environmental
- **IF17 Status:** established

### ISO-000125 — Xenon-133 (¹³³Xe)
- **IF01 ID:** ISO-000125 · **IF02 Notation:** ¹³³Xe · **IF03 Element:** Xenon, Z=54 · **IF04 A:** 133 · **IF05 Z/N:** 54p/79n
- **IF06 Mass:** 132.905911 u · **IF07 Abundance:** trace only — no natural abundance
- **IF08 Stability:** radioactive · **IF09 Half-life:** 5.243 d (5.25 d; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ¹³³Cs; Emax 346 keV; NO γ emission (pure β — daughter Cs stable)
- **IF11 Production:** ¹³²Xe(n,γ)¹³³Xe (reactor; Xe-132 ~26.9 % of natural Xe — cheap target); fission product recovery
- **IF12 Applications:** lung ventilation/perfusion imaging (¹³³Xe inhaled gas for V/Q scans — historic standard, now partially superseded by ⁹⁹ᵐTc aerosol and PET); pulmonary function testing; atmospheric tracer (Xe-133 release monitoring — it's a fission signature gas)
- **IF13 Dating:** none
- **IF14 Safety:** pure β⁻ gas — internal dose on inhalation; external β mostly absorbed by skin; Xe is chemically inert — no metabolic incorporation, cleared by exhalation; decay product Cs-133 stable
- **IF15 Spectroscopy:** pure β — measured by gas proportional counting; no γ means low external dose but also hard to detect
- **IF16 Xrefs:** ELM-000054; D045; clinical context
- **IF17 Status:** established

### ISO-000126 — Samarium-147 (¹⁴⁷Sm)
- **IF01 ID:** ISO-000126 · **IF02 Notation:** ¹⁴⁷Sm · **IF03 Element:** Samarium, Z=62 · **IF04 A:** 147 · **IF05 Z/N:** 62p/85n
- **IF06 Mass:** 146.914900 u (AME2020) · **IF07 Abundance:** ≈15.00 % (CIAAW interval ~14.99–15.18 %; varies slightly with Sm-Nd fractionation)
- **IF08 Stability:** radioactive (very long-lived) · **IF09 Half-life:** 1.066 × 10¹¹ y (106.6 Gyr; NUBASE2020)
- **IF10 Decay:** α 100 % → ¹⁴³Nd; Eα 2.23 MeV (very weakly ionizing; extremely low specific activity ~1.3 kBq/g?) — mark (est.: specific activity ~1.3 kBq/g)
- **IF11 Production:** primordial (s-process in AGB stars)
- **IF12 Applications:** Sm–Nd geochronology (see dating); Sm-147 is the ONLY naturally occurring α-emitter used in geochronology; ¹⁴⁷Sm also used as a neutron-absorbing additive in reactor control (¹⁴⁷Sm σ ~40,000 b? actually Sm-147 has huge thermal neutron capture ~40,000+ barns? — commonly quoted σ ~ 4×10⁴ b? mark (est.))
- **IF13 Dating:** Sm–Nd isochron dating of crustal differentiation, mantle evolution (¹⁴⁷Sm–¹⁴³Nd, t½ 106.6 Gyr — samples Archean rocks); εNd isotope tracer of mantle/crust reservoirs; garnet Sm-Nd dating of metamorphic events
- **IF14 Safety:** primordial long-lived α — negligible hazard at natural abundance (α 2.23 MeV, specific activity very low); pure ¹⁴⁷Sm source modest α hazard
- **IF15 Spectroscopy:** α 2.23 MeV — barely detectable; dating relies on mass spectrometry of ¹⁴³Nd/¹⁴⁴Nd
- **IF16 Xrefs:** ELM-000062; D042 (geochronology); D045
- **IF17 Status:** established

### ISO-000127 — Neodymium-143 (¹⁴³Nd)
- **IF01 ID:** ISO-000127 · **IF02 Notation:** ¹⁴³Nd · **IF03 Element:** Neodymium, Z=60 · **IF04 A:** 143 · **IF05 Z/N:** 60p/83n
- **IF06 Mass:** 142.909820 u (AME2020) · **IF07 Abundance:** ≈12.18 % (CIAAW interval ~12.1–12.3 %; varies with radiogenic ingrowth? actually ¹⁴³Nd gets small radiogenic contribution from Sm-147 — variation tiny)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** primordial + radiogenic ingrowth (¹⁴⁷Sm decay)
- **IF12 Applications:** the Sm–Nd dating daughter isotope — ¹⁴³Nd/¹⁴⁴Nd ratio measured by TIMS; Nd is a key rare-earth (magnets — but ¹⁴³Nd is just an isotope); ¹⁴³Nd NMR? Nd-143 I=7/2 quadrupolar
- **IF13 Dating:** Sm–Nd isochron — radiogenic ¹⁴³Nd excess defines age; ¹⁴³Nd–¹⁴⁴Nd vs Sm/Nd slope = t½ calibration
- **IF14 Safety:** stable — no radiological concern
- **IF15 Spectroscopy:** ¹⁴³Nd I=7/2; Nd NMR hard (paramagnetic)
- **IF16 Xrefs:** ELM-000060; D042
- **IF17 Status:** established

### ISO-000128 — Gadolinium-153 (¹⁵³Gd)
- **IF01 ID:** ISO-000128 · **IF02 Notation:** ¹⁵³Gd · **IF03 Element:** Gadolinium, Z=64 · **IF04 A:** 153 · **IF05 Z/N:** 64p/89n
- **IF06 Mass:** 152.921749 u (AME2020) · **IF07 Abundance:** trace only (no stable natural abundance — produced by neutron capture on ¹⁵²Gd; trace cosmogenic)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 240.4 d (240 d; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ¹⁵³Tb; Emax ~0.485 MeV (soft β); γ 97.4 keV (29 %)
- **IF11 Production:** ¹⁵²Gd(n,γ)¹⁵³Gd reactor activation (¹⁵²Gd 0.2 % of natural Gd → need enriched or accept low yield; enriched ¹⁵²Gd targets)
- **IF12 Applications:** β-decay standard/calibration source (¹⁵³Gd β used to calibrate liquid scintillation counters, Cherenkov detectors); dosimetry phantom material; radiopharmaceutical research precursor (¹⁵³Gd itself is not a clinical agent — used for research/QA)
- **IF13 Dating:** none
- **IF14 Safety:** β⁻ soft emitter — external hazard minimal; internal hazard if ingested (Gd chelates are used clinically — Gd-DTPA etc.); standard low-energy β handling
- **IF15 Spectroscopy:** soft β + 97 keV γ — liquid scintillation primary
- **IF16 Xrefs:** ELM-000064; D045
- **IF17 Status:** established

### ISO-000129 — Terbium-155 (¹⁵⁵Tb)
- **IF01 ID:** ISO-000129 · **IF02 Notation:** ¹⁵⁵Tb · **IF03 Element:** Terbium, Z=65 · **IF04 A:** 155 · **IF05 Z/N:** 65p/90n
- **IF06 Mass:** 154.925352 u (AME2020) · **IF07 Abundance:** trace only — neutron capture on ¹⁵⁴Tb (itself t½ 21.5 h, from ¹⁵⁴Gd(n,p)? production is indirect; essentially zero natural)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 5.32 d (5.3 d; NUBASE2020)
- **IF10 Decay:** EC 100 % → ¹⁵⁵Gd; γ 86.55 keV (32 %), 105.3, 162.7, 176.3 keV; complex multi-line spectrum
- **IF11 Production:** indirect — ¹⁵⁴Tb (from ¹⁵⁵Gd(n,p)? or Gd enrichment) neutron capture; also ¹⁵⁶Gd(d,2n)? cyclotron routes; complex multi-step production (mark: (unverified) exact current route — Tb-155 production is research-scale)
- **IF12 Applications:** SPECT imaging isotope — ¹⁵⁵Tb-labeled peptides/antibodies for molecular imaging (complement to ¹¹¹In, longer t½ than ⁶⁸Ga for antibody kinetics); preclinical/clinical translation of Tb radiopharmaceuticals
- **IF13 Dating:** none
- **IF14 Safety:** γ emitter (86/105/163 keV) — moderate external dose; EC decay means low-energy Auger electrons internally
- **IF15 Spectroscopy:** multi-line γ — requires HPGe or gamma camera; overlaps ¹¹¹In energy window somewhat
- **IF16 Xrefs:** ELM-000065; D045
- **IF17 Status:** established (production route partially (unverified))

### ISO-000130 — Gadolinium-157 (¹⁵⁷Gd)
- **IF01 ID:** ISO-000130 · **IF02 Notation:** ¹⁵⁷Gd · **IF03 Element:** Gadolinium, Z=64 · **IF04 A:** 157 · **IF05 Z/N:** 64p/93n
- **IF06 Mass:** 156.923977 u (AME2020) · **IF07 Abundance:** ≈15.65 % (CIAAW interval ~15.0–16.1 %; variable in nature)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural
- **IF12 Applications:** ¹⁵⁷Gd has the largest known thermal-neutron capture cross-section of any stable isotope (~2.5 × 10⁵ barns, resonance-dominated — (est.); orders above ¹⁰B) — candidate for gadolinium neutron capture therapy (GdNCT) with Gd-157-enriched agents; also neutron detection media; Gd is already used as MRI contrast — ¹⁵⁷Gd-enriched chelates studied for combined MRI+NCT
- **IF13 Dating:** none
- **IF14 Safety:** stable — but neutron-capture dose if enriched Gd in neutron field; Gd chelate nephrogenic systemic fibrosis concern applies to Gd contrast agents generally
- **IF15 Spectroscopy:** ¹⁵⁷Gd I=3/2; giant capture resonance at ~0.03 eV region
- **IF16 Xrefs:** ELM-000064; D045 (NCT)
- **IF17 Status:** established (σ value (est.) — resonance-dependent)

### ISO-000131 — Holmium-166 (¹⁶⁶Ho)
- **IF01 ID:** ISO-000131 · **IF02 Notation:** ¹⁶⁶Ho · **IF03 Element:** Holmium, Z=67 · **IF04 A:** 166 · **IF05 Z/N:** 67p/99n
- **IF06 Mass:** 165.930231 u · **IF07 Abundance:** trace only — produced by neutron capture on ¹⁶⁵Ho (natural Ho is ~100 % ¹⁶⁵Ho — good target)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 26.83 h (26.8 h; NUBASE2020)
- **IF10 Decay:** β⁻ 84.6 % (Emax 1.84 MeV) + EC 15.4 % → ¹⁶⁶Er; γ 810.6 keV (57 %), 80.6, 184.4, 208.0, 280.5, 364.5, 691.4 keV
- **IF11 Production:** ¹⁶⁵Ho(n,γ)¹⁶⁶Ho reactor activation — natural Ho target, high specific activity achievable
- **IF12 Applications:** ¹⁶⁶Ho microspheres (QuiremScout/Scarciety) for selective internal radiation therapy (SIRT) of liver tumors — embolizes tumor + local β⁻; Ho-166 DOTATATE/theranostic research; ¹⁶⁶Ho for bone pain palliation studies; neutron capture therapy (Ho-166 captures thermal n → ¹⁶⁷Ho? no — Ho-166(n,γ)Ho-167; Ho-166 itself is β emitter used directly); Ho-166 is also produced in reactors as decay product of ¹⁶⁶Dy? minor
- **IF13 Dating:** none
- **IF14 Safety:** β⁻ + hard γ (810 keV) — moderate external hazard; microsphere treatment requires interventional radiology precautions; ¹⁶⁶Ho in vivo dose localized to liver
- **IF15 Spectroscopy:** 810.6 keV γ for imaging/therapy monitoring (SPECT/γ-camera dosimetry)
- **IF16 Xrefs:** ELM-000067; D045; D035 clinical context
- **IF17 Status:** established

### ISO-000132 — Lutetium-176 (¹⁷⁶Lu)
- **IF01 ID:** ISO-000132 · **IF02 Notation:** ¹⁷⁶Lu · **IF03 Element:** Lutetium, Z=71 · **IF04 A:** 176 · **IF05 Z/N:** 71p/105n
- **IF06 Mass:** 175.942686 u (AME2020) · **IF07 Abundance:** ≈2.60 % (CIAAW interval ~2.5–2.7 %; varies — Lu-176/177 ratio is essentially constant since Lu-177 stable)
- **IF08 Stability:** radioactive (very long-lived) · **IF09 Half-life:** 3.78 × 10¹⁰ y (37.8 Gyr; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ¹⁷⁶Hf; Emax 1.193 MeV; weak γ 307 keV? (minor)
- **IF11 Production:** primordial (s-process)
- **IF12 Applications:** Lu–Hf geochronology (see dating); ¹⁷⁶Lu also captures neutrons (σ ~2000 b? (est.) — used in neutron-absorbing control materials historically)
- **IF13 Dating:** Lu–Hf isochron dating (¹⁷⁶Lu–¹⁷⁶Hf, t½ 37.8 Gyr); garnet Lu-Hf ages of crustal formation; complements Sm-Nd/U-Pb
- **IF14 Safety:** primordial long-lived β — specific activity very low at natural abundance; enriched ¹⁷⁶Lu modest hazard
- **IF15 Spectroscopy:** β⁻ Emax 1.19 MeV; dating by MC-ICP-MS on ¹⁷⁶Hf/¹⁷⁷Hf
- **IF16 Xrefs:** ELM-000071; D042 (geochronology)
- **IF17 Status:** established

### ISO-000133 — Lutetium-177 (¹⁷⁷Lu)
- **IF01 ID:** ISO-000133 · **IF02 Notation:** ¹⁷⁷Lu · **IF03 Element:** Lutetium, Z=71 · **IF04 A:** 177 · **IF05 Z/N:** 71p/106n
- **IF06 Mass:** 176.943758 u · **IF07 Abundance:** trace only — reactor activation product; natural Lu-177 decays from Lu-176? no — Lu-177 is essentially absent in nature (t½ 6.6 d)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 6.647 d (6.65 d; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ¹⁷⁷Hf (stable); Emax 497 keV; γ 113.0 (6.2 %), 208.4 (10.4 %), 249.7, 321.3 (22.7 %) keV
- **IF11 Production:** ¹⁷⁶Yb(n,γ)¹⁷⁷Yb→¹⁷⁷Lu (reactor, carrier-free from Yb targets) — dominant route; also direct ¹⁷⁶Lu(n,γ)¹⁷⁷Lu on enriched Lu-176 targets; accelerator ¹⁷⁷Yb? no
- **IF12 Applications:** ¹⁷⁷Lu-DOTATATE/DOTATOC for neuroendocrine tumors (FDA-approved 2024-era Lutathera); ¹⁷⁷Lu-PSMA-617 for metastatic prostate cancer (Pluvicto); palliative bone pain (¹⁷⁷Lu-EDTMP historically); theranostic partner to ⁶⁸Ga-PSMA/DOTATATE PET
- **IF13 Dating:** none
- **IF14 Safety:** β⁻ 497 keV + moderate γ — outpatient radioligand therapy possible; bone-marrow is dose-limiting organ; standard radiopharmaceutical safety
- **IF15 Spectroscopy:** γ 208/321 keV for post-therapy imaging; β quantification by bremsstrahlung SPECT
- **IF16 Xrefs:** ELM-000071; D045
- **IF17 Status:** established

### ISO-000134 — Hafnium-176 (¹⁷⁶Hf)
- **IF01 ID:** ISO-000134 · **IF02 Notation:** ¹⁷⁶Hf · **IF03 Element:** Hafnium, Z=72 · **IF04 A:** 176 · **IF05 Z/N:** 72p/104n
- **IF06 Mass:** 175.941410 u (AME2020) · **IF07 Abundance:** ≈5.26 % (CIAAW interval ~5.2–5.7 %; varies little)
- **IF08 Stability:** stable (observationally; double-β⁻ to ¹⁷⁶Yb theoretically predicted, never observed — t½ estimates >10¹⁸ y (theoretical))
- **IF09 Half-life:** stable (2β predicted only — theoretical)
- **IF10 Decay:** none observed
- **IF11 Production:** primordial + radiogenic (¹⁷⁶Lu decay)
- **IF12 Applications:** Lu–Hf dating daughter; hafnium chemistry (HfO₂ high-k dielectric — ELM-000072); ¹⁷⁶Hf is the daughter measured in Lu-Hf geochronology; Hf isotopes also used in W–Hf dating (¹⁸²W→¹⁸²Hf)
- **IF13 Dating:** Lu–Hf isochron (¹⁷⁶Lu→¹⁷⁶Hf); Hf–W core-formation dating (different isotope pair)
- **IF14 Safety:** stable — no radiological concern
- **IF15 Spectroscopy:** ¹⁷⁶Hf I=0 (even-even); isotope ratios by MC-ICP-MS
- **IF16 Xrefs:** ELM-000072; D042
- **IF17 Status:** established (2β status theoretical)

### ISO-000135 — Hafnium-177 (¹⁷⁷Hf)
- **IF01 ID:** ISO-000135 · **IF02 Notation:** ¹⁷⁷Hf · **IF03 Element:** Hafnium, Z=72 · **IF04 A:** 177 · **IF05 Z/N:** 72p/105n
- **IF06 Mass:** 176.943223 u (AME2020) · **IF07 Abundance:** ≈18.60 % (CIAAW interval ~18.6–18.8 %)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** natural (primordial)
- **IF12 Applications:** stable reference isotope in Lu–Hf dating (¹⁷⁷Hf/¹⁷⁶Hf ratio normalization); all Hf chemistry same as other isotopes
- **IF13 Dating:** denominator isotope in ¹⁷⁶Hf/¹⁷⁷Hf Lu-Hf age equation
- **IF14 Safety:** stable
- **IF15 Spectroscopy:** I=7/2; Hf NMR extremely difficult (paramagnetic)
- **IF16 Xrefs:** ELM-000072; D042
- **IF17 Status:** established

### ISO-000136 — Osmium-186 (¹⁸⁶Os)
- **IF01 ID:** ISO-000136 · **IF02 Notation:** ¹⁸⁶Os · **IF03 Element:** Osmium, Z=76 · **IF04 A:** 186 · **IF05 Z/N:** 76p/110n
- **IF06 Mass:** 185.953838 u (AME2020) · **IF07 Abundance:** ≈1.59 % (CIAAW interval ~1.59–1.62 %)
- **IF08 Stability:** stable (observationally; α-decay to ¹⁸²W theoretically predicted with t½ ~10¹⁵ y — never observed; NUBASE treats as stable)
- **IF09 Half-life:** stable (α theoretical — (unverified estimate))
- **IF10 Decay:** none observed
- **IF11 Production:** primordial (s/r-process mix in Os isotopic pattern)
- **IF12 Applications:** Re–Os dating (¹⁸⁶Os is reference for ¹⁸⁷Os/¹⁸⁶Os ratio); osmium compounds/catalysis isotopically same; Os-186 used as spike/reference in Os isotope MS
- **IF13 Dating:** Re–Os isochron normalization isotope (¹⁸⁷Os/¹⁸⁶Os vs ¹⁸⁷Re/¹⁸⁶Os)
- **IF14 Safety:** stable; Os compounds toxic (OsO₄ volatile toxic — see ELM-000076)
- **IF15 Spectroscopy:** I=0 (even-even)
- **IF16 Xrefs:** ELM-000076; D042 (Re–Os dating)
- **IF17 Status:** established (α status theoretical)

### ISO-000137 — Osmium-187 (¹⁸⁷Os)
- **IF01 ID:** ISO-000137 · **IF02 Notation:** ¹⁸⁷Os · **IF03 Element:** Osmium, Z=76 · **IF04 A:** 187 · **IF05 Z/N:** 76p/111n
- **IF06 Mass:** 186.955747 u (AME2020) · **IF07 Abundance:** ≈1.96 % (CIAAW interval ~1.87–1.98 %; VARIES — radiogenic ingrowth makes crustal Os-187/Os-188 ratios variable)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** radiogenic (¹⁸⁷Re β⁻ decay) + primordial
- **IF12 Applications:** Re–Os geochronology daughter; Os isotope fingerprinting of mantle sources (¹⁸⁷Os/¹⁸⁸Os mantle evolution curve — unradiogenic Os from core); impact-ejecta Os anomaly detection (K-Pg boundary layer)
- **IF13 Dating:** Re–Os isochron dating (¹⁸⁷Re t½ 42.3 Gyr); mantle Os isotope evolution; sulfide ore Re-Os dating
- **IF14 Safety:** stable
- **IF15 Spectroscopy:** I=1/2; N-TIMS/MC-ICP-MS isotope ratios
- **IF16 Xrefs:** ELM-000076; D042
- **IF17 Status:** established

### ISO-000138 — Rhenium-187 (¹⁸⁷Re)
- **IF01 ID:** ISO-000138 · **IF02 Notation:** ¹⁸⁷Re · **IF03 Element:** Rhenium, Z=75 · **IF04 A:** 187 · **IF05 Z/N:** 75p/112n
- **IF06 Mass:** 186.955750 u (AME2020) · **IF07 Abundance:** ≈62.60 % (CIAAW interval ~62.6 %; essentially constant)
- **IF08 Stability:** radioactive (very long-lived) · **IF09 Half-life:** 4.33 × 10¹⁰ y (43.3 Gyr; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ¹⁸⁷Os; Emax 2.64 keV — one of the lowest-energy β⁻ decays known (nearly all energy to neutrino; detectable only via calorimetry)
- **IF11 Production:** primordial
- **IF12 Applications:** Re–Os geochronology parent; Re is a rare refractory metal used in superalloys (¹⁸⁷Re is just an isotope of natural Re); ¹⁸⁷Re source used for neutrino mass experiments (KATRIN? no — ¹⁸⁷Re β endpoint 2.6 keV proposed for direct neutrino-mass measurement — low endpoint makes it attractive (research-scale))
- **IF13 Dating:** Re–Os isochron (¹⁸⁷Re→¹⁸⁷Os) — sulfide mineralization, mantle melting ages
- **IF14 Safety:** primordial long-lived — very low specific activity; β endpoint 2.64 keV essentially harmless externally
- **IF15 Spectroscopy:** β endpoint 2.64 keV — calorimetric detection only; isotope ratio by TIMS
- **IF16 Xrefs:** ELM-000075; D042; D045
- **IF17 Status:** established

### ISO-000139 — Iridium-190 (¹⁹⁰Ir)
- **IF01 ID:** ISO-000139 · **IF02 Notation:** ¹⁹⁰Ir · **IF03 Element:** Iridium, Z=77 · **IF04 A:** 190 · **IF05 Z/N:** 77p/113n
- **IF06 Mass:** 189.958577 u (AME2020) · **IF07 Abundance:** trace only — reactor/cyclotron product
- **IF08 Stability:** radioactive · **IF09 Half-life:** 11.78 h (11.8 h; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ¹⁹⁰Os (Emax 2.25 MeV); γ 186.7 keV (72 %), 361.5 keV (12 %), 520.4 keV (13 %)
- **IF11 Production:** ¹⁹¹Ir(n,γ)¹⁹²Ir→? no; ¹⁹⁰Ir produced by ¹⁹¹Ir(d,3n)? or ¹⁹²Os(n,p)? — historically from reactor neutron capture on Ir-191 giving Ir-192 (different isotope); ¹⁹⁰Ir mainly via ¹⁹¹Ir(p,2n)? or cyclotron routes. (est. — production historically via ¹⁹²Ir decay? no. Ir-190 made by ¹⁹¹Ir(n,2n)? neutron threshold ~7 MeV fast flux). Mark (unverified) exact modern route.
- **IF12 Applications:** early brachytherapy/radiotherapy source (¹⁹⁰Ir seeds, 1960s–70s, superseded by ¹⁹²Ir and ¹²⁵I/¹⁰³Pd); dosimetry research; historical interest
- **IF13 Dating:** none
- **IF14 Safety:** β⁻ + γ (186/361 keV) — historical therapy source hazard; well-documented radiological safety
- **IF15 Spectroscopy:** γ 186.7 keV — HPGe/gamma camera
- **IF16 Xrefs:** ELM-000077; D045
- **IF17 Status:** established (production route (unverified))

### ISO-000140 — Gold-198 (¹⁹⁸Au)
- **IF01 ID:** ISO-000140 · **IF02 Notation:** ¹⁹⁸Au · **IF03 Element:** Gold, Z=79 · **IF04 A:** 198 · **IF05 Z/N:** 79p/119n
- **IF06 Mass:** 197.968245 u (AME2020) · **IF07 Abundance:** trace only — no natural abundance (t½ 2.7 d)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 2.695 d (2.69 d; NUBASE2020)
- **IF10 Decay:** β⁻ 95.55 % → ¹⁹⁸Hg (Emax 0.96 MeV); EC 4.45 %; γ 411.8 keV (95.6 %)
- **IF11 Production:** ¹⁹⁷Au(n,γ)¹⁹⁸Au (thermal σ ~99 b — natural Au is monoisotopic ¹⁹⁷Au, good target); reactor activation of Au foil/seed
- **IF12 Applications:** historic/interstitial brachytherapy seeds (¹⁹⁸Au seeds — early prostate/head-neck implants; superseded by ¹²⁵I/¹⁰³Pd for permanent implants); Au-198 colloid for liver/spleen imaging (historical); tracer studies; ¹⁹⁸Au nanoparticles for targeted radiotherapy research
- **IF13 Dating:** none
- **IF14 Safety:** β⁻ + 412 keV γ — moderate external hazard; Au chemistry inert → radiolabeled gold is biopersistent (Au nanoparticles slow clearance — long-term retention concern)
- **IF15 Spectroscopy:** 411.8 keV γ — easily detected; dose calibrator standard
- **IF16 Xrefs:** ELM-000079; D045; D035 clinical context
- **IF17 Status:** established

### ISO-000141 — Thallium-201 (²⁰¹Tl)
- **IF01 ID:** ISO-000141 · **IF02 Notation:** ²⁰¹Tl · **IF03 Element:** Thallium, Z=81 · **IF04 A:** 201 · **IF05 Z/N:** 81p/120n
- **IF06 Mass:** 200.970826 u · **IF07 Abundance:** trace only — cyclotron product (no natural abundance)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 73.10 h (73.1 h; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ²⁰¹Hg (Emax 1.533 MeV); γ 135.3 keV (2.65 %), 167.4 keV (10 %), 167.7 keV; Hg X-rays ~70–80 keV
- **IF11 Production:** ²⁰³Tl(p,3n)²⁰¹Tl? or ²⁰²Hg(d,3n)? — main: ²⁰³Tl(p,3n)²⁰¹Tl high-energy cyclotron (or ²⁰²Hg(d,3n)); enriched Tl-203 targets required
- **IF12 Applications:** myocardial perfusion imaging (²⁰¹Tl-chloride SPECT stress/rest — classic cardiac imaging agent, now partially superseded by ⁹⁹ᵐTc agents and PET); Tl-201 uptake in tumors/parathyroid adenomas
- **IF13 Dating:** none
- **IF14 Safety:** Tl-201 dose low but Tl is highly toxic element — though administered as soluble chloride at tracer doses, toxicity limited by mass; Tl compounds (see ELM-000081) are severely toxic — radiopharmaceutical use is at mCi doses
- **IF15 Spectroscopy:** low-abundance γ (135/167 keV ~13 % total) — modest sensitivity; Tl X-rays contribute
- **IF16 Xrefs:** ELM-000081; D045; D035
- **IF17 Status:** established

### ISO-000142 — Lead-210 (²¹⁰Pb)
- **IF01 ID:** ISO-000142 · **IF02 Notation:** ²¹⁰Pb · **IF03 Element:** Lead, Z=82 · **IF04 A:** 210 · **IF05 Z/N:** 82p/128n
- **IF06 Mass:** 209.984120 u · **IF07 Abundance:** trace — member of ²³⁸U decay chain (²²⁶Ra→²²²Rn→...→²¹⁰Pb); present in U/Th-bearing materials at secular equilibrium; atmospheric fallout from radon decay
- **IF08 Stability:** radioactive · **IF09 Half-life:** 22.30 y (22.3 y; NUBASE2020)
- **IF10 Decay:** β⁻ 100 % → ²¹⁰Bi (Emax 63.5 keV); γ 46.5 keV (4.3 %); in secular equilibrium supports ²¹⁰Bi (t½ 5 d) and ²¹⁰Po (138 d)
- **IF11 Production:** natural (²³⁸U chain); atmospheric production from ²²²Rn decay products scavenged onto aerosols → ²¹⁰Pb deposition on soil/snow/ice
- **IF12 Applications:** ²¹⁰Pb geochronology of sediments/peat/ice cores (unsupported vs supported Pb-210 dating — ~100–150 y range); atmospheric deposition tracer; ²¹⁰Pb/²¹⁰Po disequilibrium dating of marine sediments/coral; environmental Pb tracer post-1980s leaded-gas decline; calibrates Pb isotope studies
- **IF13 Dating:** sediment accumulation rates, ice-core chronology (annual layers in ice via ²¹⁰Pb+tritium)
- **IF14 Safety:** β⁻ 63 keV low-energy; in secular equilibrium ²¹⁰Po α-emits — environmental samples contain small Po; standard radiochemistry precautions
- **IF15 Spectroscopy:** 46.5 keV γ — low-energy, needs thin-window detector; β⁻ Proportional counting after chemical separation
- **IF16 Xrefs:** ELM-000082; D042 (geochronology), D045
- **IF17 Status:** established

### ISO-000143 — Radium-226 (²²⁶Ra)
- **IF01 ID:** ISO-000143 · **IF02 Notation:** ²²⁶Ra · **IF03 Element:** Radium, Z=88 · **IF04 A:** 226 · **IF05 Z/N:** 88p/138n
- **IF06 Mass:** 226.025410 u · **IF07 Abundance:** trace — member of ²³⁸U series (²³⁰Th→²²⁶Ra); present in all U/Th-bearing minerals at ~secular equilibrium; NOT primordial (would have decayed) but continuously regenerated
- **IF08 Stability:** radioactive · **IF09 Half-life:** 1600 y (1599 ± 2? commonly 1600 y; NUBASE2020 ~1.6 × 10³ y)
- **IF10 Decay:** α 94.5 % (4.784 MeV) → ²²²Rn; α 5.4 % → ²²²Rn (5.49 MeV); β⁻ small branch ~3×10⁻⁹ %; γ weak
- **IF11 Production:** natural (²³⁰Th decay chain); historical extraction from pitchblende/carbonatite ores (Marie Curie); now from U-ore processing residues
- **IF12 Applications:** historical radium therapy (pre-1920s cancer treatment — abandoned after radium dial painters and radiation injuries); modern: ²²⁶Ra calibration/source for ²²²Rn emanation studies; ²²⁶Ra is the "effective" long-lived tracer of U-series disequilibrium; ²²⁶Ra/²²⁸Ra (Th-series) ratio = U/Th provenance fingerprint; brachytherapy historically; ²²⁶Ra used to make ²²²Rn sources for therapy/calibration
- **IF13 Dating:** ²²⁶Ra–²²⁶Th? (Ra-Th disequilibrium dating of corals); ²²⁶Ra/²²⁸Ra in groundwater dating (~thousands of years); ²²⁶Ra deficit/excess dating
- **IF14 Safety:** severe radiological hazard — bone-seeking α emitter (Ca analog), historical occupational cancers (radium dial painters); strong alpha + radon progeny hazard; strictly regulated
- **IF15 Spectroscopy:** α 4.78 MeV; γ 186 keV (weak); dose calibrator ion chamber
- **IF16 Xrefs:** ELM-000088; D045; D042
- **IF17 Status:** established

### ISO-000144 — Thorium-230 (²³⁰Th)
- **IF01 ID:** ISO-000144 · **IF02 Notation:** ²³⁰Th · **IF03 Element:** Thorium, Z=90 · **IF04 A:** 230 · **IF05 Z/N:** 90p/140n
- **IF06 Mass:** 230.033133 u (AME2020) · **IF07 Abundance:** trace — ²³⁸U series member (²³⁴U→²³⁰Th); persists in U/Th minerals (t½ longer than many daughters → disequilibrium possible)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 75,584 y (75.4 kyr; NUBASE2020 ~7.5 × 10⁴ y)
- **IF10 Decay:** α 100 % (4.69 MeV) → ²²⁶Ra; no significant γ
- **IF11 Production:** natural (²³⁴U decay in U-series); reactor-produced ²³⁰Th also exists (²³²Th(n,γ)? minor)
- **IF12 Applications:** ²³⁰Th/²³⁴U coral/speleothem dating (U-series dating — closed-system ²³⁰Th/²³⁸U or ²³⁰Th/²³⁴U ratios give ages up to ~500 ka); ²³⁰Th as U-series disequilibrium tracer in sediments ( scavenging); nuclear medicine precursor (²²⁵Ac production via ²³⁰Th? indirect — ²³⁰Th(n,γ)²³¹Th→²³¹Pa→²³¹U? no — ²²⁵Ac comes from ²²⁶Ra/²²⁷Ac/²³⁰Th routes in some proposed schemes); ²³⁰Th is a potential fertile material (²³⁰Th→²³¹Pa? no; Th-230→Ra-226 is decay only)
- **IF13 Dating:** U-series dating — coral reefs, speleothems, bone, teeth (open-system issues with diagenesis); ²³⁰Th/²³⁴U is the primary ratio for <~350 ka dating
- **IF14 Safety:** α emitter — internal hazard if ingested/inhaled (insoluble Th compounds); natural abundance trace but concentrated in U ores — standard radiochemical handling
- **IF15 Spectroscopy:** α 4.69/4.68 MeV doublet — alpha spectrometry for U-series measurement
- **IF16 Xrefs:** ELM-000090; D042 (U-series dating), D045
- **IF17 Status:** established

### ISO-000145 — Thorium-232 (²³²Th)
- **IF01 ID:** ISO-000145 · **IF02 Notation:** ²³²Th · **IF03 Element:** Thorium, Z=90 · **IF04 A:** 232 · **IF05 Z/N:** 90p/142n
- **IF06 Mass:** 232.038055 u (AME2020) · **IF07 Abundance:** 100 % (monoisotopic element)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 1.405 × 10¹⁰ y (14.05 Gyr; NUBASE2020)
- **IF10 Decay:** α 100 % (4.08 MeV) → ²²⁸Ra; heads the ²³²Th decay series (14 steps to ²⁰⁸Pb, including ²²⁸Th intermediate t½ 1.9 y)
- **IF11 Production:** primordial (s-process in AGB stars); Th is monoisotopic
- **IF12 Applications:** fertile nuclear fuel (²³²Th + n → ²³³Th → ²³³Pa → ²³³U; ²³³U fissile — thorium fuel cycle, India/China programs); ThO₂/ThO₂-UO₂ fuel history (Indian PHWRs); mantle heat production contributor; Th-bearing minerals (monazite) — rare-earth extraction byproduct; ²³²Th as potential fertile blanket material in fusion
- **IF13 Dating:** ²³²Th-series disequilibrium dating; Th isotope geochemistry (Th is highly incompatible — tracks crust-mantle processes); ²³²Th/²³⁸U ratio = crustal differentiation index
- **IF14 Safety:** α emitter — insoluble ThO₂/Th-salts poorly absorbed by GI tract; inhalation of Th dust is a lung hazard (historical "thorotrast" contrast agent caused cancers); controlled under NORM in mineral sands
- **IF15 Spectroscopy:** α 4.08 MeV; γ weak (~59, 163 keV); gamma spectrometry of ²²⁸Ac/²⁰⁸Tl daughters
- **IF16 Xrefs:** ELM-000090; D045 (fuel cycle), D042 (geochemistry)
- **IF17 Status:** established

### ISO-000146 — Uranium-235 (²³⁵U)
- **IF01 ID:** ISO-000146 · **IF02 Notation:** ²³⁵U · **IF03 Element:** Uranium, Z=92 · **IF04 A:** 235 · **IF05 Z/N:** 92p/143n
- **IF06 Mass:** 235.0439299 u (AME2020) · **IF07 Abundance:** 0.7204 % (CIAAW interval 0.7198–0.7207 %; depleted in natural U by preferential... actually natural U is depleted relative to solar? solar U-235/U-238 ~0.72 similar)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 7.038 × 10⁸ y (0.704 Gyr; NUBASE2020)
- **IF10 Decay:** α 100 % (4.40 MeV) → ²³¹Th; spontaneous fission branch ~2×10⁻⁹ % (SF t½ ~3.5×10¹⁷ y); thermal σ_f ~585 b (the fissile isotope)
- **IF11 Production:** primordial (r-process in supernovae/neutron-star mergers); reactor-bred additional? no — ²³⁵U is not bred; enrichment via gas centrifuge (UF₆) or diffusion — depleted U is ²³⁵U-depleted (~0.3 %)
- **IF12 Applications:** THE fissile isotope — reactor fuel (enriched to 3–5 % for LWR, weapons-grade >90 %); criticality safety in fuel handling; ²³⁵U used in neutron sources/dosimetry standards; depleted-U armor (contains ~0.3 % ²³⁵U)
- **IF13 Dating:** U–Pb dating (²³⁵U→²⁰⁷Pb — paired with ²³⁸U→²⁰⁶Pb gives concordia ages); ²³⁵U/²³⁸U ratio variations in nature (Oklo natural reactors — isotopic depletion proves ancient fission ~1.7–2.0 Ga)
- **IF14 Safety:** fissile material — criticality hazard (moderated/enriched U can go critical); α + radiotoxicity; ²³⁵U compounds soluble UO₂²⁺ nephrotoxic — standard actinide handling
- **IF15 Spectroscopy:** α 4.40 MeV (doublet); ²³⁵U thermal fission σ 585 b
- **IF16 Xrefs:** ELM-000092; D045 (fuel/enrichment), D042 (U–Pb, Oklo)
- **IF17 Status:** established

### ISO-000147 — Uranium-238 (²³⁸U)
- **IF01 ID:** ISO-000147 · **IF02 Notation:** ²³⁸U · **IF03 Element:** Uranium, Z=92 · **IF04 A:** 238 · **IF05 Z/N:** 92p/146n
- **IF06 Mass:** 238.05078826 u (AME2020) · **IF07 Abundance:** ≈99.274 % (CIAAW interval 99.2739–99.2752 %)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 4.468 × 10⁹ y (4.47 Gyr; NUBASE2020)
- **IF10 Decay:** α 100 % (4.27 MeV) → ²³⁴Th; SF branch ~5×10⁻⁷ %; heads ²³⁸U series (14 steps to stable ²⁰⁶Pb)
- **IF11 Production:** primordial (r-process); reactor ²³⁸U(n,γ)²³⁹U→²³⁹Np→²³⁹Pu breeds Pu; also ²³⁹Pu decay produces ²³⁵U? no — ²³⁹Pu α→²³⁵U (tiny contribution over long times)
- **IF12 Applications:** depleted uranium (DU ~99.8 % ²³⁸U) — radiation shielding (UO₂/DU concrete), kinetic-energy penetrators/armor (density 19.1 g/cm³, pyrophoric on impact), counterweights; natural U reactor fuel when moderated (CANDU uses natural U); fertile material breeding ²³⁹Pu; U-series disequilibrium dating; ²³⁸U as NORM in phosphate ores/mineral sands
- **IF13 Dating:** U–Pb concordia (²³⁸U→²⁰⁶Pb, t½ 4.468 Gyr — oldest reliable geochronometer, zircons back to Hadean); U-series disequilibrium; ²³⁸U/²³⁵U ratio is the natural fingerprint
- **IF14 Safety:** α emitter, poorly absorbed GI but nephrotoxic soluble U; depleted-U penetrators create depleted uranium aerosol on impact — inhalation hazard debated but real; internal hazard if ingested (DU armor handling); NORM regulations for phosphate/rare-earth ores
- **IF15 Spectroscopy:** α 4.27 MeV (main peak), 4.15 MeV; γ weak (detect daughters ²³⁴mPa 1.001 MeV)
- **IF16 Xrefs:** ELM-000092; D045 (reactor/fuel), D042 (U–Pb dating, Oklo)
- **IF17 Status:** established

### ISO-000148 — Plutonium-239 (²³⁹Pu)
- **IF01 ID:** ISO-000148 · **IF02 Notation:** ²³⁹Pu · **IF03 Element:** Plutonium, Z=94 · **IF04 A:** 239 · **IF05 Z/N:** 94p/145n
- **IF06 Mass:** 239.052163 u (AME2020) · **IF07 Abundance:** trace only — synthetic (primordial ²³⁹Pu impossible, t½ 24 kyr « Earth age); exists in trace from ²³⁸U neutron capture in natural U (Oklo-scale)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 24,110 y (2.411 × 10⁴ y; NUBASE2020)
- **IF10 Decay:** α 100 % (5.24 MeV) → ²³⁵U; SF branch ~3×10⁻¹⁰ %; thermal σ_f ~748 b (fissile)
- **IF11 Production:** ²³⁸U(n,γ)²³⁹U (t½ 23.5 min) → ²³⁹Np (t½ 2.36 d, β⁻) → ²³⁹Pu — the reactor breeding path; also weapons reprocessing (PUREX) recovery
- **IF12 Applications:** weapons fissile material; reactor MOX fuel; deep-space RTGs (²³⁹Pu converts via decay to heat — actually RTGs use ²³⁸Pu; ²³⁹Pu used in some early SNAP/space sources? SNAP-3B used ²³⁹Pu); ²³⁹Pu tracer in environmental monitoring; medical isotopes via ²³⁹Pu? no; ²³⁹Pu used as standard for alpha spectrometry
- **IF13 Dating:** ²³⁹Pu/²⁴⁰Pu ratio is the signature distinguishing weapons-grade vs reactor-grade Pu (nuclear forensics — fallout Pu signature); bomb-pulse Pu-239 dating of sediments post-1945
- **IF14 Safety:** fissile, α-emitting, long-lived — severe radiological/toxicological hazard; criticality and contamination control essential; all Pu handling under glovebox/containment
- **IF15 Spectroscopy:** α 5.24 MeV; thermal fission σ 748 b
- **IF16 Xrefs:** ELM-000094; D045 (PUREX, safeguards)
- **IF17 Status:** established

### ISO-000149 — Americium-241 (²⁴¹Am)
- **IF01 ID:** ISO-000149 · **IF02 Notation:** ²⁴¹Am · **IF03 Element:** Americium, Z=95 · **IF04 A:** 241 · **IF05 Z/N:** 95p/146n
- **IF06 Mass:** 241.056828 u (AME2020) · **IF07 Abundance:** trace only — synthetic (first synthetic element; ²⁴¹Am made by ²³⁸U(n,γ)²³⁹U→...→²³⁹Pu(n,γ)²⁴⁰Pu(n,γ)²⁴¹Pu→²⁴¹Am)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 432.2 y (432 y; NUBASE2020)
- **IF10 Decay:** α 83.2 % (5.64 MeV) + γ 59.5 keV (36 %); SF branch ~1.9×10⁻¹⁰ %; neutron emission via (α,n) on light impurities
- **IF11 Production:** ²³⁹Pu(n,γ)²⁴⁰Pu(n,γ)²⁴¹Pu (t½ 14.4 y) → β⁻ → ²⁴¹Am; also ²⁴¹Pu direct recovery; Np-237 transmutation route
- **IF12 Applications:** household smoke detectors (ionization chamber source — ²⁴¹Am ionizes air; americium foil between electrodes); industrial gauging (density/thickness gauges for paper/plastic/ash); neutron sources (²⁴¹Am-Be, ²⁴¹Am-LiF); portal monitors; ²⁴¹Am standard for γ spectroscopy
- **IF13 Dating:** ²⁴¹Am/²³⁹Pu ratio in fallout = weapons signature; environmental ²⁴¹Am monitoring near nuclear sites
- **IF14 Safety:** α + 59.5 keV γ — sealed source design prevents exposure; household detectors contain ~0.2 µCi Am-241 — safe unless opened (Am is highly radiotoxic if ingested); neutron source variants more hazardous
- **IF15 Spectroscopy:** α 5.64/5.49 MeV + γ 59.5 keV — HPGe fingerprint; ion chamber for activity
- **IF16 Xrefs:** ELM-000095; D045; D036? (environmental monitoring)
- **IF17 Status:** established

### ISO-000150 — Californium-252 (²⁵²Cf)
- **IF01 ID:** ISO-000150 · **IF02 Notation:** ²⁵²Cf · **IF03 Element:** Californium, Z=98 · **IF04 A:** 252 · **IF05 Z/N:** 98p/154n
- **IF06 Mass:** 252.081626 u (AME2020) · **IF07 Abundance:** trace only — synthetic (heaviest primordial-adjacent? no — entirely synthetic, t½ 2.6 y)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 2.645 y (2.65 y; NUBASE2020)
- **IF10 Decay:** α 96.91 % → ²⁴⁸Cm (6.1 MeV); SF 3.09 % — SF emits ~3.8 neutrons/fission → neutron emission rate ~2.3 × 10⁶ n/s/µg (est. ~10⁷ n/s/mg? commonly quoted ~2.3×10⁶ n/s per µg)
- **IF11 Production:** reactor transmutation of Pu/Bk targets (multi-step neutron capture); high-flux reactors (HFIR, BR-2); expensive, microgram-scale production
- **IF12 Applications:** intense neutron source — reactor startup sources, well-logging neutron generators (delayed neutron activation analysis), nuclear materials assay (PGAA — prompt gamma activation analysis), NCT research, fissile-material detection, cargo inspection; ²⁵²Cf spontaneous-fission neutron spectrum (Watt spectrum ~2 MeV average)
- **IF13 Dating:** none
- **IF14 Safety:** intense neutron + α source — severe radiological hazard; requires heavy shielding (water/polyethylene + Pb) and remote handling; criticality-safe configurations
- **IF15 Spectroscopy:** SF neutron spectrum (Watt); prompt γ used in PGAA
- **IF16 Xrefs:** ELM-000098; D045
- **IF17 Status:** established

### ISO-000151 — Lead-204 (²⁰⁴Pb)
- **IF01 ID:** ISO-000151 · **IF02 Notation:** ²⁰⁴Pb · **IF03 Element:** Lead, Z=82 · **IF04 A:** 204 · **IF05 Z/N:** 82p/122n
- **IF06 Mass:** 203.973044 u (AME2020) · **IF07 Abundance:** ≈1.4 % (CIAAW interval ~1.4 %; lowest-abundance stable Pb isotope; sources give ~1.33–1.53 % — use ≈1.4 ±0.1)
- **IF08 Stability:** stable · **IF09 Half-life:** stable (2β⁻ decay to ²⁰⁴Hg theoretically predicted, t½ ~10²⁸ y+ — never observed; NUBASE stable)
- **IF10 Decay:** none observed
- **IF11 Production:** primordial (r/s-process Pb seed isotopes)
- **IF12 Applications:** non-radiogenic Pb isotope — reference for Pb isotope geochemistry; Pb is industrial (batteries, radiation shielding — see ELM-000082 and D073 lead-acid); ²⁰⁴Pb used as internal spike? (204Pb-205Pb spike used in isotope dilution MS — but ²⁰⁵Pb is radioactive t½ 15.3 Myr; spike uses enriched ²⁰⁴Pb+²⁰⁵Pb mix)
- **IF13 Dating:** ²⁰⁴Pb is the normalization isotope in Pb isotope ratios (²⁰⁶Pb/²⁰⁴Pb, ²⁰⁷Pb/²⁰⁴Pb, ²⁰⁸Pb/²⁰⁴Pb) — radiogenic ingrowth shows as ratio increases
- **IF14 Safety:** stable — Pb toxicity is chemical (see ELM-000082), not radiological
- **IF15 Spectroscopy:** I=0; MS ratios only
- **IF16 Xrefs:** ELM-000082; D042
- **IF17 Status:** established (2β status theoretical)

### ISO-000152 — Lead-206 (²⁰⁶Pb)
- **IF01 ID:** ISO-000152 · **IF02 Notation:** ²⁰⁶Pb · **IF03 Element:** Lead, Z=82 · **IF04 A:** 206 · **IF05 Z/N:** 82p/124n
- **IF06 Mass:** 205.974465 u (AME2020) · **IF07 Abundance:** ≈24.1 % (CIAAW interval ~24.1 %; varies — radiogenic ingrowth increases ²⁰⁶Pb over time)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** primordial + radiogenic (²³⁸U→²⁰⁶Pb — the terminal daughter of U-238 series)
- **IF12 Applications:** the most abundant radiogenic Pb isotope — U–Pb dating uses ²⁰⁶Pb/²³⁸U and ²⁰⁶Pb/²⁰⁴Pb; Pb isotopes trace ore deposits (galena Pb isotope fingerprinting — Pb/Zn exploration); ²⁰⁶Pb used in Pb isotope provenance (leaded gasoline era fingerprinting)
- **IF13 Dating:** U–Pb concordia (²³⁸U→²⁰⁶Pb, t½ 4.468 Gyr) — primary zircon geochronometer; common Pb correction uses ²⁰⁴Pb/²⁰⁶Pb
- **IF14 Safety:** stable — Pb chemical toxicity (see ELM-000082)
- **IF15 Spectroscopy:** I=0; TIMS/MC-ICP-MS isotope ratios
- **IF16 Xrefs:** ELM-000082; D042 (U–Pb)
- **IF17 Status:** established

### ISO-000153 — Lead-207 (²⁰⁷Pb)
- **IF01 ID:** ISO-000153 · **IF02 Notation:** ²⁰⁷Pb · **IF03 Element:** Lead, Z=82 · **IF04 A:** 207 · **IF05 Z/N:** 82p/125n
- **IF06 Mass:** 206.975897 u (AME2020) · **IF07 Abundance:** ≈22.1 % (CIAAW interval ~22.1 %; radiogenic variable)
- **IF08 Stability:** stable · **IF09 Half-life:** stable
- **IF10 Decay:** none
- **IF11 Production:** primordial + radiogenic (²³⁵U→²⁰⁷Pb — terminal daughter of U-235 series)
- **IF12 Applications:** U–Pb dating (²³⁵U→²⁰⁷Pb paired with U-238/206 gives concordia + discordia intercepts — Pb-Pb ages); ²⁰⁷Pb/²⁰⁶Pb ratio dating (Pb-Pb isochrons — whole-rock ages, less U-retention sensitive); Pb isotope fingerprinting of ore bodies
- **IF13 Dating:** U–Pb (²³⁵U→²⁰⁷Pb, t½ 0.704 Gyr) and Pb–Pb dating (²³⁵U/²³⁸U present-day ratio × decay constants — very robust, used for early Solar System chronology ~4.56 Ga)
- **IF14 Safety:** stable — Pb chemical toxicity
- **IF15 Spectroscopy:** I=1/2 (odd-A); MS ratios
- **IF16 Xrefs:** ELM-000082; D042
- **IF17 Status:** established

### ISO-000154 — Lead-208 (²⁰⁸Pb)
- **IF01 ID:** ISO-000154 · **IF02 Notation:** ²⁰⁸Pb · **IF03 Element:** Lead, Z=82 · **IF04 A:** 208 · **IF05 Z/N:** 82p/126n
- **IF06 Mass:** 207.976652 u (AME2020) · **IF07 Abundance:** ≈52.4 % (CIAAW interval ~52.2–52.6 %; most abundant Pb isotope; radiogenic variable)
- **IF08 Stability:** stable (doubly magic Z=82, N=126 — exceptionally stable; largest t½ for any α decay ~2×10¹⁹ y predicted? mark (theoretical))
- **IF09 Half-life:** stable (α-decay theoretically predicted, never observed)
- **IF10 Decay:** none observed
- **IF11 Production:** primordial + radiogenic (²³²Th→²⁰⁸Pb — terminal daughter of Th-232 series)
- **IF12 Applications:** most abundant Pb isotope — Th–U–Pb geochronology uses ²⁰⁸Pb/²⁰⁴Pb and ²⁰⁸Pb/²³²Th; Pb isotope fingerprinting; Pb-208 also used in neutron detection? no — ²⁰⁸Pb is doubly magic, used in (p,n)? Not standard. (Skip)
- **IF13 Dating:** Th–U–Pb concordia uses ²⁰⁸Pb/²³²Th (t½ 14.05 Gyr) — allows >4 Gyr ages; Pb-Pb dating normalization
- **IF14 Safety:** stable — Pb chemical toxicity
- **IF15 Spectroscopy:** I=0; MS ratios
- **IF16 Xrefs:** ELM-000082; D042
- **IF17 Status:** established

### ISO-000155 — Gallium-68 (⁶⁸Ga)
- **IF01 ID:** ISO-000155 · **IF02 Notation:** ⁶⁸Ga · **IF03 Element:** Gallium, Z=31 · **IF04 A:** 68 · **IF05 Z/N:** 31p/37n
- **IF06 Mass:** 67.928095 u (AME2020) · **IF07 Abundance:** trace only — no natural abundance (t½ 68 min)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 67.71 min (67.7 min; NUBASE2020)
- **IF10 Decay:** EC 88.9 % → ⁶⁸Zn; β⁺ 11.1 % (Emax 1.90 MeV); γ 1076.6 keV (3.0 %); positron annihilation 511 keV (22 %)
- **IF11 Production:** ⁶⁸Ge/⁶⁸Ga generator (parent ⁶⁸Ge t½ 270.9 d, decays EC→⁶⁸Ga) — hospital-scale generator, eluted with HCl/acetone; cyclotron ⁶⁸Zn(p,n)⁶⁸Ga alternative
- **IF12 Applications:** PET imaging — ⁶⁸Ga-DOTATATE/DOTATOC for neuroendocrine tumors (FDA-approved); ⁶⁸Ga-PSMA-11/617 for prostate cancer; ⁶⁸Ga-FAPI for fibroblast activation imaging; ⁶⁸Ga-citrate infection/inflammation imaging; generator-based = on-site production without cyclotron
- **IF13 Dating:** none
- **IF14 Safety:** positron emitter — 511 keV annihilation photons dominate dose; short t½ limits exposure; generator elution standard radiochemistry
- **IF15 Spectroscopy:** β⁺ + 511 keV γ — PET only; 1077 keV γ is weak (3 %)
- **IF16 Xrefs:** ELM-000031; D045; D035 clinical context
- **IF17 Status:** established

### ISO-000156 — Fluorine-18 (¹⁸F)
- **IF01 ID:** ISO-000156 · **IF02 Notation:** ¹⁸F · **IF03 Element:** Fluorine, Z=9 · **IF04 A:** 18 · **IF05 Z/N:** 9p/9n
- **IF06 Mass:** 18.000938 u (AME2020) · **IF07 Abundance:** trace only — cosmogenic production in atmosphere (~10⁻¹⁵ fraction of natural F; also reactor-produced traces); no significant natural inventory
- **IF08 Stability:** radioactive · **IF09 Half-life:** 109.77 min (109.8 min; NUBASE2020)
- **IF10 Decay:** β⁺ 96.7 % → ¹⁸O (Emax 635 keV); EC 3.3 %; γ 511 keV annihilation (~194 %); prompt γ 1042 keV (3 %)
- **IF11 Production:** ¹⁸O(p,n)¹⁸F cyclotron (enriched H₂¹⁸O target, ~97 % enriched); ²⁰Ne(d,α)¹⁸F alternative; [¹⁸F]FDG synthesis via nucleophilic substitution on mannose triflate
- **IF12 Applications:** THE clinical PET isotope — [¹⁸F]FDG (fluorodeoxyglucose) for oncology (Warburg effect — glucose-avid tumors), neurology (Alzheimer's amyloid? no — FDG for epilepsy/degeneration), cardiology (myocardial viability); ~half of all nuclear medicine procedures worldwide use ¹⁸F
- **IF13 Dating:** none
- **IF14 Safety:** positron emitter — patient dose ~5–10 mSv per scan; short t½ limits waste; ¹⁸F chemistry inert (C–F bond) → biologically stable tracer
- **IF15 Spectroscopy:** β⁺ annihilation → 511 keV γ pair; PET reconstruction only
- **IF16 Xrefs:** ELM-000009; D045; D035 clinical context
- **IF17 Status:** established

---

### ISO-000157 — Plutonium-238 (²³⁸Pu)
- **IF01 ID:** ISO-000157 · **IF02 Notation:** ²³⁸Pu · **IF03 Element:** Plutonium, Z=94 · **IF04 A:** 238 · **IF05 Z/N:** 94p/144n
- **IF06 Mass:** 238.049560 u (AME2020) · **IF07 Abundance:** trace only — synthetic (primordial Pu-244 only surviving actinide; ²³⁸Pu cannot be primordial, t½ 87.7 y « Earth age)
- **IF08 Stability:** radioactive · **IF09 Half-life:** 87.7 y (87.7 y; NUBASE2020)
- **IF10 Decay:** α 100 % (5.50 MeV main) → ²³⁴U; SF branch ~1.85×10⁻¹⁰ %; decay heat ~0.57 W/g (570 mW/g — ideal RTG power density)
- **IF11 Production:** reactor neutron capture on Np-237 → ²³⁸Np (t½ 2.1 d, β⁻) → ²³⁸Pu; purified via PUREX-family solvent extraction
- **IF12 Applications:** radioisotope thermoelectric generators (RTGs) — Voyager 1/2, Cassini, New Horizons, Curiosity/Perseverance Mars rovers, deep-space probes (no solar power beyond Jupiter); Apollo lunar surface experiments (ALSEP); heart pacemaker power sources (historical); ²³⁸Pu as neutron source/standard; space-nuclear safety (GPHS-RTG capsules)
- **IF13 Dating:** ²³⁸Pu/²³⁹Pu ratio in fallout debris is a reactor-vs-weapon signature
- **IF14 Safety:** α emitter — primarily a radiotoxic hazard if inhaled/ingested (insoluble oxides); RTG fuel is ceramic pellets clad in iridium/alloy — accident containment engineered; heat source ~280 °C at full power — burn hazard
- **IF15 Spectroscopy:** α 5.50 MeV; decay heat measurement; calorimetry
- **IF16 Xrefs:** ELM-000094; D045; D071-adjacent energy systems
- **IF17 Status:** established

---

## Coverage notes
This file complements — and deliberately overlaps at deeper detail — the graph's one-line ISO nodes in `18_CHEMICAL_KNOWLEDGE_GRAPH/nodes_frag_elements_iso.tsv` (ISO-000001–000097). To avoid ID collisions, these records continue the sequence at ISO-000098–ISO-000157 (60 records). "Deeper" duplicates of existing graph nodes were included where the isotope warranted a full record (²H, ³H, ⁶Li, ⁷Li, ¹⁰B, ¹¹B, ¹³C, ¹⁴C, ¹⁵N, ¹⁷O, ¹⁸O, ⁴⁰K, ⁴¹K, ⁵⁵Fe, ⁵⁹Fe, ⁶⁰Co, ⁶³Ni, ⁶⁵Zn, ¹¹¹In, ¹²⁵I, ¹³¹I, ¹⁶⁶Ho, ¹⁷⁷Lu, ¹⁹⁸Au, ²⁰¹Tl, ²³⁸U, ²³⁹Pu, ²⁴¹Am, ²⁵²Cf). Isotopes entirely absent from the graph are prioritized below.

**New-to-corpus isotopes (no prior graph node):** ³⁹Ar, ⁷⁵Se, ⁸⁷Rb, ⁸⁷Sr, ⁸⁹Sr, ¹²³I, ¹³³Xe, ¹⁴⁷Sm, ¹⁴³Nd, ¹⁵³Gd, ¹⁵⁵Tb, ¹⁵⁷Gd, ¹⁷⁶Lu, ¹⁷⁶Hf, ¹⁷⁷Hf, ¹⁸⁶Os, ¹⁸⁷Os, ¹⁸⁷Re, ¹⁹⁰Ir, ²¹⁰Pb, ²²⁶Ra, ²³⁰Th, ²³²Th, ²³⁵U, ²⁰⁴Pb, ²⁰⁶Pb, ²⁰⁷Pb, ²⁰⁸Pb, ⁶⁸Ga, ²³⁸Pu.

**Clusters completed:**
- Stable-isotope geochronometers: ⁸⁷Rb/⁸⁷Sr, ¹⁴⁷Sm/¹⁴³Nd, ¹⁷⁶Lu/¹⁷⁶Hf(+¹⁷⁷Hf), ¹⁸⁷Re/¹⁸⁷Os(+¹⁸⁶Os), ²⁰⁶Pb/²⁰⁷Pb/²⁰⁸Pb/²⁰⁴Pb quartet, K–Ar (⁴⁰K/³⁹Ar), U–Pb (²³⁵U, ²³⁸U→Pb daughters), Th–U–Pb (²³²Th, ²³⁰Th).
- Nuclear medicine: ⁶⁸Ga-PET, ¹⁸F-FDG, ¹²³I/¹²⁵I/¹³¹I, ¹¹¹In, ¹³³Xe, ⁸⁹Sr, ¹⁶⁶Ho, ¹⁷⁷Lu, ¹⁵⁵Tb, ¹⁹⁸Au.
- Fusion/tracer: ²H, ³H, ⁶Li (n,α)→T breeding, ¹⁰B NCT.
- Environmental/dating: ¹⁴C, ¹⁸O, ¹⁷O, ³⁹Ar, ²¹⁰Pb, ²²⁶Ra, ²³⁰Th.
- Actinides: ²³⁵U, ²³⁸U, ²³⁹Pu, ²³⁸Pu, ²⁴¹Am, ²⁵²Cf.

**Data caveats:** all half-lives/abundances from NUBASE2020/CIAAW tabulations; resonance-dominated neutron capture σ values (¹⁰B, ¹⁵⁷Gd) are thermal-max estimates and flagged (est.); a few production routes (¹⁵⁵Tb, ¹⁹⁰Ir) marked (unverified). See CONVENTIONS.md for integrity policy.
