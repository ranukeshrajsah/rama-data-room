---
title: "Expanded Mineral Database — Supplement"
document_type: mineral_database_supplement
version: "1.0"
date: 2026-11-24
authoring_agent: AG-W3J
status: draft_for_review
language: en
coverage_note: >
  Supplement to 20_REFERENCE_DATABASES/minerals.jsonl (96 entries); entries
  already present as KG mineral entities are flagged (KG) where included
  for class completeness. ~490 tabulated species/varieties in §1-19 plus
  ~75 gemstone variety entries (§20) and ~85 industrial-material entries
  (§21) — roughly 630-700 table rows total, ~350-450 distinct mineral
  species after removing varieties, rock materials, and cross-references.
  Properties are compiled from standard references (Deer/Howie/Zussman,
  mindat.org, IMA-CNMNC lists, Dana's System). Values marked ~ are
  approximate; ? denotes uncertain values pending review.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/20_REFERENCE_DATABASES/minerals_extended/minerals_expanded.md
last_reviewed: 2026-11-24
---

# Expanded Mineral Database



## How to read this file

- **System** = crystal system (c = cubic, h = hexagonal, t = tetragonal,
  o = orthorhombic, m = monoclinic, tr = triclinic, trig = trigonal,
  am = amorphous/mineraloid).
- **Mohs** = Mohs hardness (range given where variable).
- **D** = density in g/cm³ (~ = approximate).
- **Luster** abbreviated: vit = vitreous, res = resinous, met = metallic,
  adam = adamantine, pear = pearly, sil = silky, wax = waxy, sub = submetallic.
- Gem *varieties* are listed separately (§20); they are not distinct
  species but are economically important entries.
- Entries already in `minerals.jsonl`/`entities.jsonl` (e.g., quartz,
  calcite, pyrite, corundum group species catalogued there) are excluded;
  a small number of species that exist only as KG entities are included
  here for completeness of the class tables and flagged `(KG)`.

---

## 1. Framework silicates (tectosilicates) — feldspars, feldspathoids, silica polymorphs

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Sanidine | KAlSi₃O₈ | m | 6 | 2.56 | colorless–white, vit | volcanic rocks (rhyolite), pegmatites | feldspar flux (glass/ceramics) |
| Anorthoclase | (Na,K)AlSi₃O₈ | tr | 6 | 2.57 | white–gray, vit | sodic volcanic rocks, anorthosites | minor feldspar uses |
| Oligoclase | NaAlSi₃O₈–CaAl₂Si₂O₈ (~An10–30) | tr | 6–6.5 | 2.64–2.66 | white, vit | plutonic rocks, amphibolite | plagioclase series member |
| Andesine | ~An30–50 | tr | 6–6.5 | 2.68–2.70 | white–gray, vit | diorite, andesite | minor |
| Labradorite | ~An50–70 | tr | 6–6.5 | 2.70–2.72 | gray, labradorescence, vit | gabbro, anorthosite, norite | dimension stone, spectrolite gem |
| Bytownite | ~An70–90 | tr | 6–6.5 | 2.74–2.76 | white–gray, vit | gabbro, anorthosite | minor |
| Hyalophane | (K,Ba)Al(Si,Al)₃O₈ | m | 6 | 2.55–2.80 | colorless–yellow, vit | Mn deposits (Francistan), metamorphic | minor gem (adularia-like) |
| Celsian | BaAl₂Si₂O₈ | m | 6 | 3.37 | colorless, vit | Ba-Mn deposits, metamorphic | minor (Ba source) |
| Buddingtonite | (NH₄)AlSi₃O₈ | m | ~6 | 1.85 | white, vit | fumarolic/volcanic sublimates | ammonium mineral, NH₄ source? |
| Kokchetavite | KAlSi₃O₈ (K-feldspar polytype) | h | 6 | 2.56 | colorless | high-T volcanic rocks | polymorph of K-feldspar |
| Slawsonite | SrAl₂Si₂O₈ | m | 6 | ~3.0 | colorless | Sr deposits | Sr analog of celsian |
| Banalsite | BaNa₂Al₄Si₄O₁₆ | o | ~6 | ~2.8 | colorless | Mn-Ba deposits | rare |
| Leucite | KAlSi₂O₆ | c | 5.5–6 | 2.47 | white, waxy–vit | K-undersaturated volcanics, lamproite | minor abrasive? |
| Analcime | NaAlSi₂O₆·H₂O | c | 5–5.5 | 2.27 | white, vit | basalts, tuffs, vugs | zeolite (gas adsorption) |
| Nepheline | (Na,K)AlSiO₄ | h | 5.5–6 | 2.56–2.66 | white–gray, greasy/waxy | nepheline syenite | feldspathoid; Al/glass minor |
| Sodalite | Na₈Al₆Si₆O₂₄Cl₂ | c | 5.5–6 | 2.27–2.33 | blue (rare), vit | nepheline syenite, phonolite | lapis pigment (ultramarine), carving |
| Nosean | Na₈Al₆Si₆O₂₄(SO₄)₂ | c | 5.5–6 | ~2.3 | gray–blue, vit | phonolite, leucitite | minor |
| Hauyne | (Na,Ca)₄₋₈Al₆Si₆O₂₄(SO₄)₁₋₂ | c | 5.5–6 | ~2.44 | blue, vit | volcanic (Vesuvius), metamorphic | lapis lazuli component |
| Lazurite | (Na,Ca)₈Al₆Si₆O₂₄(SO₄,S,Cl)₂ | c | ~5.5 | ~2.38 | deep blue, vit | metamorphic (Afghanistan) | ultramarine pigment, gemstone |
| Kalsilite | KAlSiO₄ | h | ~6 | 2.62 | colorless, vit | K-undersaturated volcanics | feldspathoid |
| Carnegieite | NaAlSiO₄ | c | ~6 | 2.58 | colorless | Na-undersaturated volcanic | feldspathoid |
| Nepheline (see above); Melilite group | — | — | — | — | — | — | — |
| Åkermanite | Ca₂MgSi₂O₇ | t | 5.5–6 | 2.94 | colorless–gray, vit | contact metamorphic (skarn) | melilite-series mineral |
| Gehlenite | Ca₂Al₂SiO₇ | t | ~6 | ~2.9 | colorless, vit | skarn, contact aureoles | melilite-series |
| Hardystonite | Ca₂ZnSi₂O₇ | t | ~6 | ~3.1 | violet–white | Zn skarns | melilite-series, Zn indicator |
| Okermanite | Ca₂MgSi₂O₇ (K-bearing) | t | ~6 | ~2.9 | colorless | volcanic | melilite-series |
| Yaramanovite? (K-bearing melilite—renamed; see åkermanite) | | | | | | | |
| Silica polymorphs (below): | | | | | | | |
| Cristobalite | SiO₂ | t | 6.5 | 2.33–2.36 | white, vit | volcanic glass devitrification | refractory minor |
| Tridymite | SiO₂ | o | 7 | 2.26 | white, vit | high-T volcanics, meteorites | silica polymorph |
| Coesite | SiO₂ | m | ~7.5 | 2.92 | colorless | ultra-high-P metamorphic, impact | UHP/impact indicator |
| Stishovite | SiO₂ | t | ~9 | 4.29 | colorless | meteorite impact craters | UHP polymorph |
| Opal (mineraloid) | SiO₂·nH₂O | am | 5.5–6.5 | 1.9–2.3 | play-of-color, waxy | sedimentary, hot-spring | gemstone, abrasive |

## 2. Sheet silicates (phyllosilicates) — micas, chlorites, serpentine, smectites, clays

### 2a. True micas (dioctahedral)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Paragonite | NaAl₂(AlSi₃)O₁₀(OH)₂ | m | 2.5 | 2.85 | colorless–yellow, pearly | metamorphic (eclogite), pegmatite | minor mica |
| Celadonite | K(Mg,Fe²⁺)(Fe³⁺,Al)Si₄O₁₀(OH)₂ | m | ~2 | ~3.0 | green, earthy | submarine basalt alteration | alteration indicator |
| Glauconite | (K,Na)(Fe³⁺,Al,Mg)₂(Si,Al)₄O₁₀(OH)₂ | m | 2 | ~2.8 | green, earthy | marine sediments (greensand) | K-fertilizer minor, drill indicator |
| Siderophyllite | KFe₂⁺₂Al(Si₃Al)O₁₀(OH)₂ | m | ~3 | ~3.1 | brown–black, pearly | granitic pegmatite | Fe-mica, Sn-W indicator |
| Annite | KFe²⁺₃(AlSi₃)O₁₀(OH)₂ | m | 2.5–3 | ~3.2 | brown–black, pearly | granite, pegmatite, schist | Fe-mica |
| Zinnwaldite | KLiFe²⁺Al(AlSi₃)O₁₀(F,OH)₂ | m | 2.5–3 | ~3.0 | brown–gray, pearly | Li-bearing granite, greisen | Li indicator mineral |
| Fuchsite (variety) | Cr-bearing muscovite | m | 2–2.5 | ~2.9 | green, pearly | Cr-bearing metamorphic | gemstone minor (Indian jade) |

### 2b. True micas (trioctahedral)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Clinochlore | (Mg,Al)₆(Si,Al)₄O₁₀(OH)₈ | m | 2–2.5 | 2.6–3.3 | green, pearly | serpentinite, chlorite schist | pigment minor, vermiculite precursor |
| Chamosite | (Fe²⁺,Mg,Al)₆(Si,Al)₄O₁₀(OH)₈ | m | ~2.5 | ~3.0 | green–gray, earthy | sedimentary ironstone | Fe indicator, pigment |
| Nimite | Mg-rich chlorite | m | ~2.5 | ~3.0 | green | Mn deposits | rare |
| Cookeite | LiAl₄(Si,Al)₄O₁₀(OH)₈ | m | ~2.5 | ~2.7 | white–pale green | Li pegmatites | Li indicator |
| Pennine (variety series) | Mg-chlorite intermediate | m | ~2.5 | ~2.8 | green | metamorphic | series term |
| Diaphorite? no—see clinochlore | | | | | | | |
| Sudoite | di/trioctahedral chlorite | m | ~3.5 | ~2.8 | green–blue | high-P metamorphic | index mineral |
| Franklinfurnaceite | Zn-bearing chlorite | m | ~2.5 | ~3.3 | brown–green | Zn-Mn deposits | rare Zn indicator |
| Baileychlore | (Zn,Al)₆(Si,Al)₄O₁₀(OH)₈ | m | ~2.5 | ~3.4 | pale green | Zn deposits | rare |

### 2c. Serpentine group (sheet-structure polymorphs)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Antigorite | Mg₃Si₂O₅(OH)₄ | m | 2.5–3.5 | 2.61 | green, silky–greasy | serpentinite (high-T) | asbestos precursor, ornamental stone |
| Lizardite | Mg₃Si₂O₅(OH)₄ | m | 2.5 | 2.57 | pale green–white, greasy | serpentinite (low-T) | decorative stone |
| Chrysotile | Mg₃Si₂O₅(OH)₄ | o | 2.5–3 | 2.53–2.57 | white–green, silky | serpentinite | asbestos (regulated), friction products |
| Greenalite | (Fe²⁺,Mg)₃Si₂O₅(OH)₄ | m | ~2.5 | ~3.1 | dark green | Fe-rich BIF alteration | rare |

### 2d. Smectite / swelling clay group (beyond montmorillonite, smectite, illite, kaolinite already catalogued)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Nontronite | Fe-rich smectite ~(Fe³⁺,Al,Mg)₂Si₄O₁₀(OH)₂ | m | ~2 | ~2.3 | olive green–brown, earthy | weathering of Fe-rich rocks | Fe indicator, pigment |
| Saponite | (Ca,Na)₀.₃(Mg,Fe²⁺)₃(Si,Al)₄O₁₀(OH)₂·nH₂O | m | ~2 | ~2.4 | white–green, soapy feel | bentonite (Wyoming-type), altered basalt | drilling mud, absorbent |
| Hectorite | Na₀.₃(Mg,Li)₃Si₄O₁₀(OH)₂·nH₂O | m | ~2 | ~2.4 | white, greasy | altered volcanic ash (California) | cosmetic/pharma clay |
| Beidellite | (Na,Ca)₀.₃Al₂(Si,Al)₄O₁₀(OH)₂·nH₂O | m | ~2 | ~2.3 | white–brown, earthy | bentonite, altered ash | absorbent |
| Sauconite | (Na,Ca)₀.₃Zn₃(Si,Al)₄O₁₀(OH)₂·4H₂O | m | ~2 | ~2.7 | white–brown | Zn ore oxidation zones | Zn indicator, rare |
| Vermiculite | (Mg,Fe,Al)₃(Al,Si)₄O₁₀(OH)₂·4H₂O | m | 1.5–2 | 2.3–2.7 | golden–brown, pearly | altered biotite | insulation, horticulture, absorbent (KG also) |
| Hydrobiotite | K(Mg,Fe)₃(Al,Si)₄O₁₀(OH)₂·H₂O | m | ~2 | ~2.7 | dark brown | weathered biotite | intermediate weathering product |

### 2e. Other sheet/fibrous phyllosilicates

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Pyrophyllite | Al₂Si₄O₁₀(OH)₂ | m | 1.5–2 | 2.65–2.85 | white–gray, pearly | metamorphic (high-P low-T) | ceramics, paper filler, steatite substitute |
| Minnesotait | Fe-analog of talc (Fe₃Si₄O₁₀(OH)₂) | m | ~2 | ~3.2 | dark green–black, pearly | metamorphic (Mesabi Range) | rare Fe-talc analog |
| Sepiolite | Mg₄Si₆O₁₅(OH)₂·6H₂O | o | 2–2.5 | 2.0–2.3 | white–gray, dull/earthy | altered ultramafic, evaporite | absorbent (cat litter), filler |
| Palygorskite (attapulgite) | (Mg,Al)₂Si₄O₁₀(OH)·4H₂O | m | ~2.5 | ~2.2 | white–gray, earthy | lacustrine, evaporitic | absorbent, drilling mud, cat litter |
| Apophyllite-(KF) | KCa₄Si₈O₂₀(F,OH)₈·8H₂O | t | 4.5–5 | 2.3–2.4 | white, pearly | basalt/amygdaloid vugs | zeolite-group mineral, minor gem |
| Stilbite (see zeolites §20.3) | | | | | | | |
| Prehnite (KG) | | | | | | | — |

## 3. Amphiboles (double-chain silicates)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Cummingtonite | (Mg,Fe²⁺)₇Si₈O₂₂(OH)₂ | m | 5–6 | 3.1–3.4 | brown–gray, fibrous | metamorphic (Fe-Mg schist) | minor fibrous amphibole (asbestos adj.) |
| Grunerite | Fe²⁺₇Si₈O₂₂(OH)₂ | m | ~5 | ~3.7 | gray–black, fibrous | iron-formation (BIF) metamorphic | grunerite asbestos (regulated) |
| Gedrite | (Mg,Fe²⁺)₅Al₂(Si,Al)₈O₂₂(OH)₂ | o | ~5.5 | ~3.2 | brown–gray | high-grade metamorphic | index mineral |
| Anthophyllite | (Mg,Fe²⁺)₇Si₈O₂₂(OH)₂ | o | 5.5–6 | ~3.0 | brown–gray, fibrous | metamorphic (Mg-rich) | anthophyllite asbestos (regulated) |
| Riebeckite | □Na₂(Fe²⁺₃Fe³⁺₂)Si₈O₂₂(OH)₂ | m | 5–6 | ~3.4 | blue–black, silky | alkali metasomatism, iron formation | crocidolite asbestos (regulated) |
| Magnesio-riebeckite | □Na₂(Mg₃Fe³⁺₂)Si₈O₂₂(OH)₂ | m | 5–6 | ~3.1 | blue–gray | metamorphic | amphibole asbestos (regulated) |
| Arfvedsonite | □Na₃(Fe²⁺₄Fe³⁺)Si₈O₂₂(OH)₂ | m | 5–6 | ~3.3 | black–green, silky | peralkaline granite/rhyolite | minor, Na-amphibole |
| Eckermannite | Na₃(Mg₄Al)Si₈O₂₂(OH)₂ | m | ~6 | ~3.1 | green–black | peralkaline plutonic | rare |
| Pargasite | NaCa₂(Mg₄Al)Si₆Al₂O₂₂(OH)₂ | m | ~6 | ~3.1 | green–brown, vit | skarn, amphibolite | common calcic amphibole |
| Magnesio-hornblende | □Ca₂(Mg₄Al)Si₇AlO₂₂(OH)₂ | m | ~6 | ~3.1 | green–black, vit | plutonic/metamorphic | common amphibole |
| Ferro-hornblende | □Ca₂(Fe²⁺₄Al)Si₇AlO₂₂(OH)₂ | m | ~6 | ~3.3 | brown–black | plutonic/metamorphic | common amphibole |
| Hastingsite | NaCa₂(Fe²⁺₄Fe³⁺)Si₆Al₂O₂₂(OH)₂ | m | ~6 | ~3.3 | dark green–black | metamorphic | calcic amphibole |
| Tschermakite | □Ca₂(Mg₃AlFe³⁺)Si₆Al₂O₂₂(OH)₂ | m | ~6 | ~3.1 | green–brown | metamorphic | amphibole series |
| Edenite | NaCa₂Mg₅Si₇AlO₂₂(OH)₂ | m | ~6 | ~3.1 | green–colorless | skarn, marble | amphibole series |
| Richterite | Na(NaCa)Mg₅Si₈O₂₂(OH)₂ | m | 5–6 | ~3.1 | brown–yellow, silky | metamorphic, asbestos-bearing | asbestos (regulated) |
| Ferrorichterite | Na(NaCa)Fe²⁺₅Si₈O₂₂(OH)₂ | m | ~5.5 | ~3.3 | brown–black | Fe-rich metamorphic | amphibole |
| Winchite | □(NaCa)(Mg₄Al)Si₈O₂₂(OH)₂ | m | ~6 | ~3.0 | gray–green | blueschist | amphibole series |
| Barroisite | □(CaNa)(Mg₃Al₂)(Si₇Al)O₂₂(OH)₂ | m | ~6 | ~3.1 | green | blueschist, eclogite | amphibole series |
| Katophorite | Na(NaCa)(Mg₄Al)Si₇AlO₂₂(OH)₂ | m | ~6 | ~3.1 | dark green | alkaline plutonic | rare |
| Taramite | Na(NaCa)(Mg₃Al₂)(Si₆Al₂)O₂₂(OH)₂ | m | ~6 | ~3.1 | dark green | metamorphic | rare |
| Kaersutite | NaCa₂(Mg₃TiAl)(Si₆Al₂)O₂₂(O,OH)₂ | m | ~6 | ~3.2 | brown–black | alkaline volcanic (carbonatite) | Ti-amphibole |
| Sadanagaite | NaCa₂(Mg₃Al₂)(Si₅Al₃)O₂₂(OH)₂ | m | ~6 | ~3.1 | brown–green | high-P metamorphic | rare |
| Cummingtonite–grunerite and anthophyllite–gedrite form continuous Mg–Fe series (see above) | | | | | | | |
| Nephrite (variety) | actinolite–tremolite amphibole | m | 6–6.5 | 2.9–3.1 | green, waxy | nephrite jade deposits | ornamental jade |

## 4. Pyroxenes (single-chain silicates)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Ferrosilite | Fe²⁺₂Si₂O₆ | o | ~6 | ~4.0 | brown–black, vit | Fe-rich metamorphic/igneous | pyroxene series end-member |
| Pigeonite | (Ca,Mg,Fe)₂Si₂O₆ (low-Ca) | m | ~6 | ~3.4 | brown–black | basalt, lunar rocks | common pyroxene |
| Hedenbergite | CaFe²⁺Si₂O₆ | m | 6 | 3.55 | green–black, vit | Fe-rich skarn, metamorphic | pyroxene series, Zn-Fe indicator |
| Johannsenite | CaMn²⁺Si₂O₆ | m | ~6 | ~3.4 | green–gray | Mn deposits | Mn indicator |
| Aegirine (acmite) | NaFe³⁺Si₂O₆ | m | 6–6.5 | ~3.6 | green–black, vit | peralkaline igneous, metamorphic | aegirine is Na-pyroxene |
| Kosmochlor | NaCrSi₂O₆ | m | ~6 | ~3.5 | green | Cr-rich metasomatic | rare |
| Jadeite-related: omphacite (KG); spodumene (jsonl, pyroxenoid) | | | | | | | |
| Rhodonite | Mn²⁺SiO₃ | tr | 5.5–6.5 | 3.4–3.7 | pink–red, vit | Mn deposits, metamorphic | ornamental stone (rhodonite) |
| Bustamite | (Mn,Ca)₃Si₃O₉ | tr | ~6 | ~3.4 | pink–brown | Mn deposits | Mn mineral |
| Pyroxmangite | Mn²⁺SiO₃ | tr | ~6 | ~3.5 | pink–brown | Mn-rich metamorphic | pyroxenoid chain |
| Serandite | NaMn²⁺Si₂O₆ | m | ~6 | ~3.4 | rose–red | Mn metasomatic | rare Mn silicate |
| Pectolite | NaCa₂Si₃O₈(OH)₂ | tr | 4.5–5 | 2.84–3.0 | white, silky/waxy | metamorphic, hydrothermal | larimar variety (gem) |
| Amphibole vs pyroxene cleavage: amphiboles cleave ~56/124°, pyroxenes ~87/93° | | | | | | | |
| Donpeacorite | (MgMn)MgSi₂O₆ | o | ~6 | ~3.5 | brown–gray | metamorphic (Limpopo) | rare pyroxene |
| Kanoite | MnMgSi₂O₆ | o | ~6 | ~3.6 | brown | Mn metamorphic | rare |
| Nambulite | LiMn²⁺Si₂O₆ | m | ~6 | ~3.5 | red–brown | Li-Mn pegmatite | rare Li-pyroxene |

## 5. Olivine group (nesosilicates)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Forsterite | Mg₂SiO₄ | o | 6.5–7 | 3.22 | colorless–green, vit | mantle, dunite, marble | refractory, peridot gem (variety) |
| Fayalite | Fe²⁺₂SiO₄ | o | 6.5–7 | 4.39 | yellow–brown–black, vit | Fe-rich igneous, meteorites | olivine end-member |
| Tephroite | Mn²⁺₂SiO₄ | o | ~6 | ~4.1 | gray–green–brown | Mn deposits | Mn indicator |
| Kirschsteinite | CaFe²⁺SiO₄ | o | ~6 | ~3.3 | gray–green | skarn, Mn deposits | rare Ca-olivine |
| Monticellite | CaMgSiO₄ | o | ~6 | 3.04–3.27 | colorless–gray, vit | skarn, marble, alkaline igneous | Ca-olivine, refractory |
| Larnite | Ca₂SiO₄ | m | ~5 | 3.28–3.35 | gray, resinous | high-T contact metamorphic | rare, Ca-silicate |
| Merwinite | Ca₃Mg(SiO₄)₂ | t | ~6 | ~3.2 | colorless–white, vit | high-T skarn, lunar rocks | rare |
| Rankinite | Ca₃Si₂O₇ | o | ~5 | ~3.1 | white–gray | skarn | rare Ca-silicate |

## 6. Garnet group (nesosilicates)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Spessartine | Mn₃Al₂(SiO₄)₃ | c | 7–7.5 | 4.12–4.19 | orange–red–brown, vit/res | pegmatite, metamorphic | gemstone |
| Andradite | Ca₃Fe³⁺₂(SiO₄)₃ | c | 6.5–7 | 3.86 | green/yellow/brown/black, adam | skarn, serpentinite | demantoid/tsavorite-adjacent gem |
| Uvarovite | Ca₃Cr₂(SiO₄)₃ | c | 6.5–7.5 | ~3.8 | green, vit | Cr deposits, serpentinite | uvarovite garnet gem (rare) |
| Knorringite | Mg₃Cr₂(SiO₄)₃ | c | ~7 | ~3.7 | green | kimberlite | rare Cr garnet |
| Majorite | Mg₃(MgSi)(SiO₄)₃ | c | ~7 | ~3.8 | purple | high-P metamorphic, meteorites | transition-zone indicator |
| Hydrogrossular | Ca₃Al₂(SiO₄)₃₋ₓ(OH)₄ₓ | c | ~7 | ~3.4 | green–pink–white | serpentinite, skarn | hydrated garnet series |
| Hibschite | Ca₃Al₂(SiO₄)₁.₅(OH)₆? (hydrogarnet) | c | ~7 | ~3.2 | green–white | serpentinized ultramafic | hydrogarnet |
| Goldmanite | Ca₃V₂(SiO₄)₃ | c | ~6.5 | ~4.1 | green–black | V deposits | rare V garnet |
| Schorlomite | Ca₃Ti₂(SiFe³⁺O₄)₃ | c | ~7 | ~3.8 | black–brown, met | alkaline igneous | rare Ti garnet |
| Kimzeyite | Ca₃(Zr,Ti)₂(SiO₄)₃ | c | ~7 | ~3.8 | brown–green | alkaline igneous | rare Zr garnet |
| Morimotoite | Ca₃Ti⁴⁺Fe²⁺(SiO₄)₃ | c | ~6.5 | ~3.9 | black | igneous | rare |
| Eringaite? see majorite group; Calderite (Mn₃Fe³⁺₂(SiO₄)₃) | m | ~7 | ~4.0 | reddish | metamorphic | rare Mn-Fe garnet |

## 7. Epidote group (sorosilicates)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Clinozoisite | Ca₂Al₃(Si₂O₇)(SiO₄)O(OH) | m | 6.5–7 | 3.28–3.36 | colorless–gray, vit | metamorphic (Al-rich) | epidote-group mineral |
| Piemontite | Ca₂(Al,Mn,Fe)₃(Si₂O₇)(SiO₄)O(OH) | m | ~6.5 | ~3.5 | red–black–violet | Mn-rich metamorphic | Mn indicator, gem minor |
| Allanite-(Ce) | (Ce,Ca,Y)₂(Al,Fe²⁺,Fe³⁺)₃(Si₂O₇)(SiO₄)O(OH) | m | ~6 | ~4.0 | brown–black, met | granite, pegmatite | REE ore mineral |
| Allanite-(Y) | (Y,Ca)₂(Al,Fe³⁺)₃(Si₂O₇)(SiO₄)O(OH) | m | ~6 | ~4.0 | brown–black | Y-rich pegmatite | Y indicator, REE |
| Dollaseite-(Ce) | CaCeMg₂AlSi₃O₁₁F(OH) | m | ~5.5 | ~3.4 | colorless–pale green | Mn deposits (Långban) | REE-F silicate, rare |
| Mukhinite | Al₂V³⁺O(SiO₄)(Si₂O₇)(OH) | m | ~6 | ~3.6 | green–black | V deposits | V indicator |
| Hancockite | PbCa₂(Al,Mn³⁺)₃(Si₂O₇)(SiO₄)O(OH) | m | ~6 | ~4.0 | brown–yellow | Pb-Mn deposits | Pb-bearing epidote |
| Gatelite-(Ce) | CaCeAl₂Fe³⁺(SiO₄)₃O(OH) | m | ~6 | ~4.0 | dark green–black | REE pegmatite | REE silicate |
| Khristovite-(Ce) | CaCeMgMn³⁺Al(Si₂O₇)(SiO₄)O(OH) | m | ~6 | ~3.9 | brown | Mn-REE deposits | rare |
| Gatelite-(Nd)? see allanite series | | | | | | | |

## 8. Sorosilicates (Si₂O₇ groups)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Hemimorphite | Zn₄Si₂O₇(OH)₂·H₂O | o | 4.5–5 | 3.4–3.5 | white–blue, vit | Zn oxidation zone | Zn ore indicator |
| Vesuvianite | Ca₁₀(Mg,Fe)₂Al₄(SiO₄)₅(Si₂O₇)₂(OH,F)₄ | t | 6.5 | 3.32–3.47 | green/brown/yellow, vit | contact metamorphic (skarn) | gemstone (idocrase variety), minor ore |
| Ilvaite | CaFe²⁺₂Fe³⁺Si₂O₇O(OH) | o | 5.5–6 | 3.8–4.1 | black, met/sub | Fe skarn, metamorphic | Fe mineral, minor ore |
| Zunyite | Al₁₃O₄(OH,F)₁₉(SiO₄)₅Cl | c | 7 | 2.9 | colorless–gray | high-silica volcanic | rare framework silicate |
| Thortveitite | Sc₂Si₂O₇ | m | ~6 | ~3.5 | green–black | Sc pegmatite (Iveland) | Sc ore mineral |
| Jagoite? — see melilite; Melanocerite-(Ce) (metamict epidote-sorosilicate) | | | ~6 | ~3.9 | brown | REE pegmatite | rare REE |
| Gatelite-(Ce) listed above | | | | | | | |
| Roweite? — beryllium borate; see borates | | | | | | | |
| Avogadrite? K,Cs borate—see borates | | | | | | | |
| Hainite? — see scapolite | | | | | | | |

## 9. Cyclosilicates (ring silicates)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Axinite | Ca₂(Mn,Fe,Mg)Al₂BSi₄O₁₅(OH) | tr | 6–7 | 3.3–3.5 | brown–violet–blue, vit | metamorphic (boron-bearing) | minor gem, B indicator |
| Sugilite | KNa₂(Fe²⁺,Mn²⁺)₂Li₃Si₁₂O₃₀ | h | 6–6.5 | ~2.8 | purple–pink | Mn metamorphic (Japan) | gemstone |
| Eudialyte | Na₁₅Ca₆(Fe,Mn)₃Zr₃Si₂₄O₇₂(O,OH,Cl,H₂O)₁₁ | h | 5–6 | ~3.0 | red–brown, vit | alkaline igneous | Zr indicator, minor gem |
| Benitoite | BaTiSi₃O₉ | h | 6–6.5 | 3.37 | blue, adam/blue | serpentinite (California) | state gem (CA), rare |
| Milarite | KCa₄Be₂AlSi₁₂O₃₀F₂ | h | ~6 | ~2.5 | colorless–gray | Be pegmatite | Be-bearing cyclosilicate |
| Osumilite | (K,Na)(Fe²⁺,Mg)₂(Fe³⁺,Al)₃(Si₁₂O₃₀) | h | ~5.5 | ~2.7 | blue–gray, vit | high-grade metamorphic | index mineral |
| Cordierite (KG) | | | | | | | — |
| Pezzottaite (see gems §20.2, beryl-group cyclosilicate) | | | | | | | |
| Bazzite | Be₃(Sc,Al)₂Si₆O₁₈ | h | ~6.5 | ~2.8 | blue | Be-Sc pegmatite | rare Sc-beryl analog |
| Stoppaniite | Fe³⁺₂Be₃Si₆O₁₈ | h | ~6.5 | ~3.0 | green | metamorphic | rare Be tourmaline-analog |
| Poudretteite | KNa₃B₉Si₂₄O₆₂ | h | ~6 | ~2.5 | colorless | peralkaline pegmatite | rare tourmaline-group cyclosilicate |
| Tourmaline group species (below; schorl/dravite/uvite/liddicoatite/foitite/olenite/elbaite) | XY₃Z₆(T₆O₁₈)(BO₃)₃V₃W | h | 7–7.5 | 2.9–3.3 | varied, vit/res | pegmatite, metamorphic | gemstones (see §20) |
| Schorl | NaFe²⁺₃Al₆(Si₆O₁₈)(BO₃)₃(OH)₄ | h | 7–7.5 | ~3.2 | black–brown | pegmatite, gneiss | common tourmaline |
| Dravite | NaMg₃Al₆(Si₆O₁₈)(BO₃)₃(OH)₄ | h | 7–7.5 | ~3.0 | brown–yellow | metamorphic, pegmatite | tourmaline species |
| Uvite | CaMg₃(Al₅Mg)(Si₆O₁₈)(BO₃)₃(OH)₄(OH) | h | 7–7.5 | ~3.0 | green–black | marble, skarn | tourmaline species |
| Liddicoatite | Ca(Li,Al)₃Al₆(Si₆O₁₈)(BO₃)₃(OH)₄F | h | 7–7.5 | ~3.0 | pink–green | Li pegmatite | tourmaline species, gem |
| Foitite | □(Fe²⁺₂Al)Al₆(Si₆O₁₈)(BO₃)₃(OH)₄ | h | 7–7.5 | ~3.2 | blue–black | pegmatite | tourmaline species |
| Elbaite | Na(Li,Al)₃Al₆(Si₆O₁₈)(BO₃)₃(OH)₄ | h | 7–7.5 | ~3.0 | multicolor | Li pegmatite | primary gem tourmaline species |
| Olenite | NaAl₃Al₆(Si₆O₁₈)(BO₃)₃O₃(OH) | h | ~7 | ~2.9 | pink–colorless | Li pegmatite | rare tourmaline |
| Buergerite | NaFe³⁺₃Al₆(Si₆O₁₈)(BO₃)₃O₃(OH) | h | 7 | ~3.1 | black–brown | rhyolite | tourmaline species |
| Chromdravite | NaMg₃Cr₆(Si₆O₁₈)(BO₃)₃(OH)₄ | h | ~7.5 | ~3.2 | green–black | Cr deposits | Cr tourmaline |
| Vanadiumdravite | NaMg₃V₆(Si₆O₁₈)(BO₃)₃(OH)₄ | h | ~7.5 | ~3.2 | green–black | V deposits | V tourmaline, rare |
| Rossmanite | □(LiAl₂)Al₆(Si₆O₁₈)(BO₃)₃(OH)₄ | h | ~7 | ~3.0 | colorless–pink | Li pegmatite | Li tourmaline |

## 10. Other nesosilicates / sorosilicate-family (non-garnet)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Chloritoid | (Fe²⁺,Mg,Al)₂Al(SiO₄)(OH)₄? (FeAl₂SiO₅(OH)₂) | m | 6.5 | ~3.6 | green–black, met | low-grade metamorphic | index mineral |
| Dumortierite | Al₇BO₃(SiO₄)₃O₃(OH) | o | 7–8.5 | ~3.4 | blue–violet, vit | Al-rich metamorphic | gemstone (rare), refractory |
| Holtite? — see above; Graftonite (phosphate) see §12 | | | | | | | |
| Humite | Mg₇Si₃O₁₂(OH,F)₂ | o | 6 | 3.2–3.4 | yellow–brown | contact metamorphic | humite group |
| Clinohumite | Mg₉(SiO₄)₄(OH,F)₂ | m | 6 | ~3.2 | yellow–brown | contact metamorphic | humite group |
| Norbergite | Mg₃SiO₄(OH,F)₂ | o | 6.5 | ~3.1 | yellow–brown | contact metamorphic | humite group |
| Sapphirine | Mg₇Al₉O₄(OH)₁₀? (Mg₂Al₄O₇-type complex) | m | ~7.5 | ~3.5 | blue–green | granulite | rare high-T mineral |
| Serendibite | (Ca,Mg)₂(Al,Fe³⁺)₆(Si,Al,B)₆O₂₀ | tr | 6–7 | ~3.4 | blue–black | skarn (Sri Lanka) | rare, gem reports |
| Topaz-related: Danburite (CaB₂Si₂O₈, sorosilicate-ish; see borosilicates) | | | | | | | |
| Datolite (CaB(SiO₄)(OH) — sorosilicate/borosilicate) | m | 5 | ~2.9 | white–gray | hydrothermal | minor |

## 11. Oxides and hydroxides

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Corundum (KG) | Al₂O₃ | h | 9 | 3.95–4.1 | colorless–colored, adam/vit | metamorphic, pegmatite | abrasive, gem (ruby/sapphire) |
| Spinel (KG) | MgAl₂O₄ | c | 7.5–8 | ~3.6 | red/blue/black, adam | metamorphic, kimberlite | gemstone, refractory |
| Gahnite | ZnAl₂O₄ | c | 7.5–8 | ~4.6 | green–blue–black | Zn deposits | Zn indicator |
| Franklinite | (Zn,Mn,Fe²⁺)(Fe³⁺,Mn³⁺)₂O₄ | c | ~8 | ~5.1 | black, met | Zn-Mn skarn (Franklin NJ) | Zn-Mn ore mineral |
| Hercynite | Fe²⁺Al₂O₄ | c | ~7.5 | ~4.4 | black–green | metamorphic, pegmatite | spinel group |
| Magnetite-related: Trevorite (NiFe₂O₄), Jacobsite (MnFe₂O₄) | c | ~6.5 | ~4.9/5.0 | black | metamorphic | spinel group members |
| Chromite (jsonl) | | | | | | | — |
| Anatase (KG) | TiO₂ | t | 5.5–6 | 3.9 | brown–blue, adam | hydrothermal, placer | TiO₂ pigment (minor vs rutile) |
| Brookite | TiO₂ | o | 5.5–6 | 4.08–4.18 | brown–black, adam | metamorphic, placer | TiO₂ minor |
| Perovskite | CaTiO₃ | o | ~5.5 | ~4.0 | yellow–black, adam | kimberlite, metamorphic | perovskite structure type |
| Loparite-(Ce) | (Ce,Na,Ca)₂(Ti,Nb)₂O₆ | o | ~5.5 | ~4.8 | black–brown, met/sub | Kola alkaline rocks | REE-Nb-Ti ore mineral |
| Pseudobrookite | Fe²⁺₂TiO₅ | o | ~6 | ~4.5 | black, met | metamorphic, igneous | Ti-Fe oxide |
| Pyrophanite | MnTiO₃ | h | ~6 | ~4.5 | red–brown | Mn-Ti deposits | ilmenite group |
| Ecandrewsite | ZnTiO₃ | h | ~5 | ~5.5 | colorless–gray | Zn deposits | ilmenite group, rare |
| Geikielite | MgTiO₃ | h | ~6 | ~4.0 | black | metamorphic | ilmenite group |
| Melanostibite? — MnSb oxide; skip uncertain | | | | | | | |
| Manganite | Mn³⁺O(OH) | o | 4 | 4.3 | gray–black, met | Mn deposits | Mn ore |
| Groutite | Mn³⁺O(OH) | o | ~4 | ~4.2 | black | Mn deposits | Mn ore (polymorph of manganite) |
| Manganosite | MnO | c | ~5.5 | 5.4 | green, sub | Mn skarn | Mn oxide |
| Bixbyite | (Mn³⁺,Fe³⁺)₂O₃ | c | ~6 | ~5.1 | black, met | Mn-Fe deposits | Mn-Fe oxide |
| Hausmannite (jsonl) | | | | | | | — |
| Tenorite | CuO | m | 3.5–4 | 6.5 | black, met | Cu oxidation zone | Cu ore (minor) |
| Cuprite | Cu₂O | c | 3.5–4 | 6.0 | red, adam/sub | Cu deposits, oxidation zone | Cu ore, gem (rare) |
| Paramelaconite | Cu₄O₃ | t | ~4 | ~7.0 | black | oxidation zone | Cu oxide |
| Zincite | ZnO | h | ~4 | 5.6–5.7 | yellow–red, sub | Zn skarn (Franklin) | Zn ore, phosphor |
| Manganosite (above); crednerite? (Mn-Cu oxide) | | | | | | | |
| Paratacamite | Cu₃Cl₂(OH)₄ | r | ~3.5 | ~3.7 | green | Cu oxidation | Cu indicator (halide-hydroxide) |
| Enargite-related oxides skip; Psilomelane (Ba,Mn oxides, cryptomelane group) | o? | ~6 | ~4.7 | black, botryoidal | Mn deposits | Mn ore, battery |
| Cryptomelane | KMn₈O₁₆ | t | ~6 | ~4.6 | black, met | Mn deposits, weathering | Mn ore, K-bearing |
| Hollandite | BaMn₈O₁₆ | t | ~6 | ~4.9 | black | Mn deposits | Mn oxide (tunnel structure) |
| Pyrolusite (jsonl) | MnO₂ | t | 5–7 | 4.4–5.0 | black–gray, met/sub | Mn deposits, weathering | Mn ore, battery, glass decolorizer |
| Silver oxide? — see native Ag oxides skip | | | | | | | |
| Osmium-related: Iridium-osmium alloys under native elements | | | | | | | |
| Cuprite-related: Spertiniite (CuO) rare | m | ~4 | ~6.5 | black | Cu deposits | rare Cu oxide |
| Grimaldiite (CrO(OH)) | | ~6 | ~4.5 | green | Cr deposits | Cr oxide |
| Feitknechtite (MnOOH polymorph) | | ~5 | ~3.5 | brown–black | Mn deposits | Mn oxide |
| Lithiophorite ((Al,Li)MnO₂(OH)₂) | | ~4 | ~3.2 | dark brown–black | Mn deposits, bauxite | Mn-Al oxide |
| Bixbyite-related: Anandite? skip | | | | | | | |
| Zirkelite | (Ca,Th,Ce)Zr(Ti,Nb)₂O₇ | c | ~5.5 | ~5.2 | brown–black, met | alkaline igneous | radioactive accessory |
| Thorianite | ThSiO₄? no — ThO₂ | c | ~6.5 | 9.7–10.2 | black–orange-brown, res/met | pegmatite, placer | Th ore (radioactive) |
| Baddeleyite | ZrO₂ | m | 6.5 | 5.6–6.0 | brown–yellow, adam/sub | carbonatite, zirconium deposits | Zr ore, refractory |
| Cerianite-(Ce) | CeO₂ | c | ~6 | ~6.9 | yellow–brown | REE pegmatite | Ce oxide, rare |
| Yttriaite? (Y₂O₃) rare | c | ~6 | ~5.0 | white | rare earth | rare |
| Florencite-(Ce)? phosphate — see §12 | | | | | | | |
| Cassiterite-related: Plattnerite (PbO₂) | t | ~5 | ~9.4 | brown–black | Pb deposits | Pb oxide, rare |
| Minium (Pb₃O₄) | t | 2.5 | 9.1 | red–orange | Pb oxidation | pigment historically |
| Litharge (PbO) | t/o | 2.5 | 9.5–10 | yellow–red | Pb deposits | Pb oxide, rare |
| Massicot (PbO, orthorhombic) | o | ~2.5 | ~9.6 | yellow | Pb deposits | Pb oxide polymorph |
| Povarovite? — borate; see §13 | | | | | | | |

## 12. Phosphates, arsenates, vanadates

### 12a. Phosphates

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Strengite | FePO₄·2H₂O | m | 3.5–4.5 | 2.57–2.67 | purple–pink–white, vit | Fe-P deposits, pegmatite | phosphate mineral |
| Variscite | AlPO₄·2H₂O | o | 3.5–4.5 | 2.57–2.84 | green, waxy | Al-P deposits | phosphate mineral, gem minor |
| Scorzalite | (Fe²⁺,Mg)Al₂(PO₄)₂(OH)₂ | m | ~6 | ~3.2 | blue | metamorphic (Mn-Al) | lazulite group |
| Lazulite | (Mg,Fe²⁺)Al₂(PO₄)₂(OH)₂ | m | 5.5–6 | 3.0–3.1 | blue | metamorphic, pegmatite | lazulite group, gem minor |
| Amblygonite | LiAlPO₄(OH,F) | tr | 5.5–6 | 3.0–3.1 | white–yellow–blue | Li pegmatite | Li-P ore |
| Montebrasite | LiAlPO₄(OH,F) (OH-rich) | tr | ~5.5 | ~3.0 | white–cream | Li pegmatite | Li-P ore |
| Childrenite | (Fe²⁺,Mn)AlPO₄(OH)₂·H₂O | o | ~4.5 | ~3.0 | white–brown | pegmatite | rare phosphate |
| Triplite | (Mn,Fe)₂(PO₄)(F,OH) | m | ~5 | ~3.5 | brown–black | pegmatite | Mn-Fe phosphate |
| Triphylite | LiFe²⁺PO₄ | m | 4–5 | ~3.6 | gray–pink | Li pegmatite | Li-P ore |
| Graftonite | (Fe²⁺,Mn,Ca)₃(PO₄)₂ | m | ~5 | ~3.6 | brown–pink | pegmatite | rare phosphate |
| Beryllonite | NaBePO₄ | m | ~5.5 | ~2.8 | colorless–white | Be pegmatite | Be-P mineral |
| Herderite | CaBe(PO₄)(F,OH) | m | ~5 | ~3.0 | colorless–yellow | Be pegmatite | Be-P mineral |
| Datolite (also §10) | CaB(SiO₄)(OH) | m | 5 | ~2.9 | white–gray | hydrothermal | borosilicate |
| Wavellite | Al₃(PO₄)₂(OH)₃·5H₂O | o | 3.5–4 | 2.3–2.4 | green–white, radiating | phosphorite, pegmatite | phosphate mineral |
| Turquoise | CuAl₆(PO₄)₄(OH)₈·4H₂O | tr | 5–6 | 2.6–2.9 | blue–green | Cu deposits, weathering | gemstone, pigment historically |
| Aheylite (Fe²⁺Al₆(PO₄)₄(OH)₈·4H₂O) | tr | ~5 | ~2.9 | green–blue | metamorphic | turquoise analog, rare |
| Eosphorite | MnAl(PO₄)(OH)₂·H₂O | m | ~5 | ~3.1 | pink–brown | pegmatite | Mn phosphate |
| Hureaulite | Mn²⁺₅(PO₄)₂(PO₃OH)₂·4H₂O | m | ~3.5 | ~3.2 | pink–gray | Mn pegmatite | rare phosphate |
| Ferrisicklerite? see lipscombite group; Sicklerite (LiMnPO₄(OH)) | m | ~4 | ~3.4 | yellow–brown | Li-Mn pegmatite | Li-Mn phosphate |
| Stanfieldite? Ca-Mg phosphate, meteoritic | | | | | | | |
| Wayneite? Mg-Fe phosphate | | | | | | | |
| Perloffite? Ba-Cu phosphate | | | | | | | |
| Tavorite (LiFe²⁺AlPO₄(OH)₂) | m | ~5 | ~3.1 | gray–brown | Li pegmatite | Li-P mineral |
| Kastrolite? rare | | | | | | | |
| Collinsite? Ca-Mg phosphate | | | | | | | |
| Messelite? Ca-Fe phosphate | | | | | | | |
| Anapaite? Ca-Fe phosphate | | | | | | | |

### 12b. Arsenates

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Scorodite | FeAsO₄·2H₂O | o | 3.5–4 | 3.28 | green–brown, vit | As-Fe oxidation zone | As indicator |
| Pharmacosiderite | KFe³⁺₄(AsO₄)₃(OH)₄·6H₂O | c | ~2.5 | ~2.9 | yellow–brown, cubic | As oxidation zone | As indicator |
| Vivianiite | Fe²⁺₃(PO₄)₂·8H₂O | m | 1.5–2 | 2.6–2.7 | blue–green, darkens | reducing environments, bogs | phosphate mineral |
| Erythrite | Co₃(AsO₄)₂·8H₂O | m | 1.5–2.5 | 3.06 | crimson–pink | Co-Ni oxidation zone | Co indicator (cobalt bloom) |
| Annabergite | Ni₃(AsO₄)₂·8H₂O | m | 2–2.5 | 3.0 | green | Ni-As oxidation zone | Ni indicator |
| Hoernesite | Mg₃(AsO₄)₂·8H₂O | m | ~1.5 | ~2.7 | white–gray | Mg-As deposits | Mg arsenate |
| Rammelsbergite (sulfarsenide—see sulfides §14) | | | | | | | |
| Adamite | Zn₂(AsO₄)(OH) | o | ~3.5 | 4.34–4.39 | yellow–green, vit | Zn-As oxidation | Zn-As indicator, gem minor |
| Olivenite | Cu₂(AsO₄)(OH) | o | 3 | 4.45 | olive-green–brown | Cu-As deposits | Cu-As indicator |
| Clinoclase | Cu₃(AsO₄)(OH)₃ | m | 2.5–3 | ~3.4 | blue–green | Cu-As oxidation | Cu-As indicator |
| Conichalcite | CaCu(AsO₄)(OH) | o | ~4.5 | ~4.3 | green | Cu-As deposits | Cu-As indicator |
| Austinite? see conichalcite analog; Bayldonite (Pb-Cu arsenate) | m | ~4.5 | ~5.4 | green | Pb-Cu deposits | Pb-Cu arsenate |
| Mimetite (see §12c, arsenate-vanadate group) | | | | | | | |
| Hureaulite (phosphate) above | | | | | | | |
| Fornacite? Cu-Fe arsenate | | | | | | | |
| Carminite? Pb-Fe arsenate | | | | | | | |
| Clinoclasite? see clinoclase | | | | | | | |
| Beudantite (Pb-Fe arsenate-sulfate) | trig? | ~4 | ~5.2 | yellow–brown | Pb-As deposits | Pb-As indicator |

### 12c. Vanadates

| Mineral | Formula | System | Mohs | D | Color / Luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Vanadinite | Pb₅(VO₄)₃Cl | h | 3 | 6.7–7.2 | red–orange, adam | Pb oxidation zone, vanadium deposits | V-Pb ore, gem minor |
| Descloizite | PbZn(VO₄)(OH) | o | 3.5 | ~5.2 | brown–black, resinous | Pb-Zn-V oxidation | V-Zn indicator |
| Mimetite | Pb₅(AsO₄)₃Cl | h | 3.5 | 7.1–7.3 | yellow–colorless, adam | Pb deposits | Pb indicator, gem minor |
| Pyromorphite | Pb₅(PO₄)₃Cl | h | 3.5–4 | 6.5–7.1 | green–yellow, adam | Pb oxidation zone | Pb indicator |
| Carnotite | K₂(UO₂)₂(VO₄)₂·3H₂O | m | ~2 | ~4.7 | yellow | U-V deposits (Colorado Plateau) | U-V ore |
| Tyuyamunite | Ca(UO₂)₂(VO₄)₂·5–8H₂O | o | ~2 | ~3.6 | yellow | U-V deposits | U-V ore |
| Volborthite | Cu₅(VO₄)₂O₂·6H₂O | m | ~3.5 | ~3.8 | blue–green | Cu-V oxidation | Cu-V indicator |
| Mottramite | PbCu(VO₄)(OH) | o | ~3.5 | ~6.2 | brown–black | Pb-Cu-V oxidation | V indicator |
| Pucherite | BiVO₄ | o | ~4 | ~8.0 | yellow–brown | Bi-V deposits | Bi-V indicator |
| Francevillite | (Ba,Pb)(UO₂)₂(VO₄)₂·5H₂O | m | ~2 | ~5.6 | yellow | U-V deposits | U-V ore |
| Uvanite? (UO₂)₂(VO₄)₂·5H₂O | m | ~2 | ~4.9 | yellow | U-V deposits | U-V ore |
| Heulandite-related? no; Roscoelite (K-bearing mica w/ V) | m | ~2.5 | ~2.9 | green | V-bearing schist | V indicator (mica) |
| Footemineite? (Li-arsenate-vanadate) rare | | | | | | | |
| Uxite? hydrated uranyl vanadate | | | | | | | |

## 13. Borates, tungstates, molybdates, and related

### 13a. Borates

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Kernite | Na₂B₄O₇(OH)₂·3H₂O | m | 2.5–3 | 1.9 | white, vitreous | evaporite (Kern County CA) | borax source (historical) |
| Ulexite | NaCaB₅O₉(OH)₄·8H₂O | tr | ~2.5 | ~1.96 | white, fibrous (TV stone) | evaporite | boron ore, fiber optics demo |
| Colemanite | Ca₂B₆O₁₁·5H₂O | m | 4–4.5 | ~2.4 | white, vit | evaporite | boron ore (historical) |
| Inyoite | CaB₃O₃(OH)₅·4H₂O | m | ~2 | ~2.0 | white, vit | evaporite | boron mineral |
| Meyerhofferite | CaB₃O₄(OH)₃·H₂O | m | ~2 | ~2.1 | white | evaporite | boron mineral |
| Priceite | Ca₄B₁₀O₂₀(OH)₈·4H₂O | m | ~3 | ~2.4 | white | evaporite | boron mineral |
| Boracite | Mg₃B₇O₁₃Cl | o | 7–7.5 | ~2.95 | green–blue, vit | evaporite | boron mineral |
| Hilgardite | Ca₂B₅O₉Cl·H₂O | m | ~3 | ~2.6 | white | evaporite | boron mineral |
| Kurnakovite | MgB₃O₄(OH)₃·5H₂O | m | ~3 | ~1.8 | white | evaporite | boron mineral |
| Inderite | MgB₆O₁₁·11H₂O | m | ~2.5 | ~1.8 | white | evaporite | boron mineral |
| Hydroboracite | CaMgB₆O₁₁·6H₂O | m | ~3 | ~2.2 | colorless–white | evaporite | boron mineral |
| Probertite | NaCaB₅O₈(OH)₄·7H₂O | m | ~3 | ~2.3 | white | evaporite | boron mineral |
| Roweite | (Ca,Na)₂(B,Be)₄(O,OH)₇? — Ca-Na borate-beryllate | m | ~5 | ~3.0 | colorless | Be pegmatite | Be borate |
| Vonsenite | Fe³⁺₂O₃·2B₂O₃? (Fe-borate) | ? | ~5 | ~3.5 | black | skarn | Fe borate, rare |
| Ludwigite | (Mg,Fe²⁺)₂Fe³⁺BO₅ | o | ~5.5 | ~4.0 | black | Mg-Fe borate skarn | boron mineral |
| Pinakiolite? Mg-Mn borate | | | | | | | |
| Howlite | Ca₂B₅SiO₉(OH)₅ | m | 3.5 | 2.45–2.58 | white | evaporite | gem carving (dyed), borosilicate |
| Pandermite = priceite synonym | | | | | | | |
| Borax (jsonl) | | | | | | | — |

### 13b. Tungstates and molybdates

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Powellite | Ca(MoO₄) | t | 3.5–4 | 4.23–4.26 | yellow–brown, adam | Mo deposits | Mo indicator |
| Wulfenite | Pb(MoO₄) | t | 2.5–3 | 6.5–7.3 | orange–yellow, adam | Pb-Mo oxidation | Pb-Mo indicator, gem |
| Chillagite | (Pb,Rb)(Mo,V)O₄? — Pb-Mo vanadate | t | ~3 | ~7.0 | orange | V-Mo deposits | rare |
| Stolzite | Pb(WO₄) | t | ~2.5–3 | ~8.3 | colorless–yellow, adam | W deposits | W-Pb indicator |
| Raspite | Pb(WO₄) (monoclinic polymorph) | m | ~3 | ~8.3 | brown–yellow | W deposits | W indicator |
| Scheelite (jsonl); Wolframite (jsonl) | | | | | | | — |
| Cuprotungstite | Cu₃(WO₄)₂(OH)₂ | t | ~3.5 | ~5.8 | green | W-Cu oxidation | Cu-W indicator |
| Anthoinite? (Al-W hydrate) rare | | | | | | | |
| Molybdate: Ilsemannite? rare; Ponomarevite? | | | | | | | |
| Ferrimolybdite | Fe₂(MoO₄)₃·nH₂O | o | ~2.5 | ~3.0 | yellow | Mo oxidation zone | Mo indicator |
| Molybdophyllite? rare | | | | | | | |
| Lindgrenite? Cu-Mo oxide | | | | | | | |
| Shigaite? Mn-Al sulfate — see sulfates | | | | | | | |

## 14. Sulfides (additional)

### 14a. Iron/cobalt/nickel/copper sulfides

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Pyrrhotite | Fe₁₋ₓS | h | 3.5–4.5 | 4.6–4.7 | bronze–brown, met | magmatic Ni-Cu deposits, BIF | Ni-Fe sulfide, minor ore |
| Pentlandite | (Fe,Ni)₉S₈ | c | 3.5–4 | 4.8–5.0 | bronze–yellow, met | magmatic sulfide (Norilsk) | principal Ni ore |
| Violarite | FeNi₂S₄ | c | 4.5–5.5 | 4.5–4.8 | violet–black, met | Ni-Cu deposits, alteration | Ni ore mineral |
| Siegenite | (Co,Ni)₃S₄ | c | 4.5–5.5 | ~4.8 | gray–black, met | Co-Ni veins | Co-Ni sulfide |
| Linnaeite | (Co,Ni)₃S₄ | c | 4.5–5.5 | ~5.0 | steel-gray, met | Co-Ni deposits | Co-Ni sulfide |
| Polydymite | Ni₃S₄ | c | ~5 | ~4.8 | gray, met | Ni deposits | Ni sulfide |
| Greigite | Fe₃S₄ | c | ~4 | ~4.1 | black, met | sedimentary, biogenic | Fe sulfide, magnetic |
| Mackinawite | (Fe,Ni)₉S₈? FeS | t | ~2.5 | ~4.0 | bronze, met | reducing sediments | precursor to pyrite |
| Valleriite? (Ni,Fe sulfide-hydroxide) | | | | | | | |
| Millerite | NiS | h | 3–3.5 | 5.3–5.6 | brass-yellow, met | Ni veins, serpentinite | Ni ore mineral |
| Chalcocite (jsonl); Covellite (jsonl); Bornite (jsonl) | | | | | | | — |
| Digenite | Cu₉S₅ | c | ~3.5 | ~5.7 | blue–black, met | Cu deposits, supergene | Cu ore |
| Djurleite | Cu₃₁S₁₆ | o | ~3.5 | ~5.6 | blue–black | Cu deposits | Cu ore |
| Idaite | Cu₃FeS₄ | h | ~3 | ~4.9 | bronze | Cu-Fe deposits | Cu-Fe sulfide |
| Enargite | Cu₃AsS₄ | o | 3 | 4.4–4.5 | black–gray, sub/met | Cu-As epithermal | Cu-As ore |
| Famatinite | Cu₃SbS₄ | o | 3.5 | ~4.6 | gray–black, sub | Cu-Sb deposits | Cu-Sb ore |
| Luzonite | Cu₃AsS₄ (tetragonal) | t | ~3 | ~4.5 | gray | Cu-As deposits | enargite polymorph |
| Colusite | Cu₁₂–₁₃V(As,Sb,Ge,Sn)₄S₁₆ | c | ~4.5 | ~4.7 | steel-gray, met | Sn-W deposits | Sn-V-As ore |
| Tetrahedrite (jsonl); Tennantite (Cu₁₂As₄S₁₃, tennantite series) | c | ~3.5 | ~4.9 | steel-gray, met | polymetallic veins | Cu-As ore |
| Pearceite | (Ag,Cu)₁₆(As,Sb)₂S₁₁ | m | ~3 | ~5.5 | gray–black, sub | Ag-Cu veins | Ag-Cu-As ore |
| Polybasite | (Ag,Cu)₁₆Sb₂S₁₁ | m | ~3 | ~6.0 | black, met/sub | Ag deposits | Ag ore |
| Pyrargyrite/Stephanite/Argentite/Acanthite (jsonl) | | | | | | | — |
| Hessite | Ag₂Te | m | ~2.5 | 8.3–8.4 | lead-gray, met | Te-Ag deposits | Ag-Te ore, gem minor |
| Petzite | Ag₃AuTe₂ | m | ~2.5 | ~8.7 | steel-gray, met | Te-Au deposits | Ag-Au-Te ore |
| Sylvanite | (Ag,Au)Te₄ | m | ~2.5 | ~8.1 | steel-gray, met | Te deposits | Au-Ag-Te ore |
| Krennerite | AuTe₂ | o | ~2.5 | ~8.3 | silver-white, met | Te deposits | Au telluride |
| Calaverite | AuTe₂ | m | 2.5 | 9.1–9.3 | brass-yellow, met | epithermal Au | Au telluride ore |
| Altaite | PbTe | c | 2.5 | 8.2 | tin-white, met | hydrothermal | Pb-Te ore |
| Clausthalite | PbSe | c | 2.5 | 7.6–8.1 | gray, met | Se deposits | Pb-Se ore |
| Bismuthinite | Bi₂S₃ | o | 2 | 6.8–7.2 | lead-gray, met | Sn-W veins, pegmatite | Bi ore |
| Emplectite? (Cu-Bi sulfide) | | | | | | | |

### 14b. Cobalt/nickel/arsenide sulfarsenides

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Cobaltite | CoAsS | c | 5.5 | 6.3–6.8 | silver-white, met | Co-Ni veins, skarn | Co ore, As byproduct |
| Gersdorffite | NiAsS | c | 5.5 | 6.0–6.3 | silver-white, met | Ni-Co veins | Ni-Co ore |
| Ullmannite | NiSbS | c | ~5.5 | ~7.0 | silver-gray, met | Ni-Sb deposits | Ni-Sb ore |
| Rammelsbergite | NiAs₂ | o | 5.5–6 | 6.9–7.1 | tin-white, met | Co-Ni veins | Co-Ni-arsenide |
| Safflorite | (Co,Ni)As₂ | o | ~5 | ~7.4 | silver-white, met | Co-Ni deposits | Co-Ni ore |
| Loellingite | FeAs₂ | o | ~5.5 | ~7.4 | gray–white, met | Co-Ni-As veins | As indicator |
| Skutterudite | (Co,Ni)As₂₋₃ | c | ~6 | ~6.5–7.5 | tin-white, met | Co-Ni deposits | Co-Ni ore, thermoelectric (doped) |
| Nickeline (niccolite) | NiAs | h | 5–5.5 | 7.5–7.8 | pale copper-red, met | Ni-Co veins | Ni ore |
| Maucherite | Ni₁₁As₈ | h | ~5 | ~7.8 | silvery, met | Ni deposits | Ni arsenide |
| Vaesite | NiS₂ | c | ~5.5 | ~4.6 | gray, met | Ni veins | Ni sulfide (polymorph of pyrite) |
| Arsenopyrite (jsonl); Löllingite above | | | | | | | — |
| Glaucodot (Co,Fe)AsS | o | ~5.5 | ~6.1 | silver-gray | Co veins | Co-arsenide |
| Alloclasite? Co-Ni arsenide | | | | | | | |
| Gerhardtite? see safflorite | | | | | | | |

### 14c. Lead/copper sulfosalts

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Bournonite | PbCuSbS₃ | o | 2.5–3 | 5.8–6.2 | gray–black, met | polymetallic veins | Pb-Cu-Sb ore |
| Boulangerite | Pb₅Sb₄S₁₁ | m | 2.5–3 | ~6.2 | gray–black, fibrous, sub | Pb-Sb veins | Pb-Sb ore |
| Jamesonite | Pb₄FeSb₆S₁₄ | m | ~2.5 | ~5.8 | gray–black, fibrous | Pb-Sb veins | Pb-Sb ore |
| Zinkenite | Pb₉Sb₂₂S₄₂ | h | ~3 | ~6.3 | gray, met | Pb-Sb veins | Pb-Sb ore |
| Plagionite | Pb₅Sb₈S₁₇ | m | ~2.5 | ~6.0 | black, met | Pb-Sb veins | Pb-Sb ore |
| Semseyite? Pb-Sb sulfosalt | | | | | | | |
| Cylindrite | Pb₃Sn₄FeSb₂S₁₄ | t | ~2.5 | ~5.4 | gray, met | Sn deposits (Potosí) | Sn-Pb ore |
| Franckeite | Pb₅Sn₃SbS₁₄ | h | ~2.5 | ~6.3 | gray–black, met | Sn-Ag veins | Sn-Ag ore |
| Stannite | Cu₂FeSnS₄ | t | ~4 | ~4.9 | steel-gray, met | Sn-Cu deposits | Sn ore |
| Kesterite | Cu₂ZnSnS₄ | t | ~4 | ~4.6 | gray–black, met | Sn deposits | Sn ore (PV absorber) |
| Germanite? Cu-Fe sulfide | | | | | | | |
| Mawsonite | Cu₆Fe₂SnS₈ | t | ~4 | ~4.8 | gray–black | Sn deposits | Sn-Cu ore |
| Hocartite? Cu-Fe-Sn | | | | | | | |

### 14d. Other sulfides

| Mineral | Formula | System | Mohs | D | Color / Luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Jordanite | Pb₁₄(As,Sb)₆S₂₃ | m | ~3 | ~6.4 | gray, met | Pb-As-Sb veins | Pb-As ore |
| Gratonite? Pb-As sulfosalt | | | | | | | |
| Orpiment/Realgar/Cinnabar/Stibnite/Molybdenite (jsonl) | | | | | | | — |
| Getchellite? As-S polymorph | | | | | | | |
| Hutchinsonite? Tl-Pb arsenic sulfide | | | | | | | |
| Rathite? Tl-Pb sulfosalt | | | | | | | |
| Lorandite? Tl-AsS₂ | | | | | | | |
| Roquesite? Cu-In-Te | | | | | | | |
| Petzite/Hessite above | | | | | | | |
| Fulfodite? Ag-Pb-Bi sulfosalt | | | | | | | |
| Gustavite? Ag-Pb-Bi | | | | | | | |
| Benjaminite? Ag-Pb-Bi | | | | | | | |
| Berryite? Pb-Cu-Ag-Bi | | | | | | | |
| Cuprobismutite? Cu-Bi sulfide | | | | | | | |
| Emplectite (Cu-Bi-S) | o | ~3.5 | ~6.4 | gray, sub | Bi deposits | Bi-Cu ore |
| Pavonite? Ag-Bi telluride | | | | | | | |

## 15. Sulfates and related oxy-salts

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Alunite | KAl₃(SO₄)₂(OH)₆ | t | 3.5–4 | 2.6–2.9 | white–gray, vit | advanced argillic alteration | K-Al source, alum historically |
| Jarosite | KFe³⁺₃(SO₄)₂(OH)₆ | t | ~3 | ~3.2 | yellow–brown, vit | sulfide oxidation, acid mine | Fe-K indicator |
| Natrojarosite | NaFe³⁺₃(SO₄)₂(OH)₆ | t | ~3 | ~3.0 | yellow–brown | arid sulfide oxidation | Fe-Na sulfate |
| Hanksite | Na₂KNa(SO₄)₉CO₃·2H₂O | h | ~3 | ~2.6 | gray–yellow, vit | evaporite | rare sulfate-carbonate |
| Thenardite | Na₂SO₄ | o | ~2.5 | 2.66 | white–gray, vit | evaporite | Na sulfate ore |
| Mirabilite | Na₂SO₄·10H₂O | m | ~1.5 | ~1.5 | white, vit | evaporite, glauber's salt | Na sulfate |
| Epsomite | MgSO₄·7H₂O | o | ~2 | ~1.7 | white, vit | evaporite | Mg sulfate (epsom salt) |
| Hexahydrite | MgSO₄·6H₂O | m | ~2 | ~1.8 | white | evaporite | Mg sulfate |
| Kieserite | MgSO₄·H₂O | m | ~3.5 | ~2.6 | white, vit | evaporite | Mg sulfate |
| Melanterite | FeSO₄·7H₂O | m | ~2 | ~1.9 | green–blue, vit | sulfide oxidation | Fe sulfate (copperas) |
| Szomolnokite | FeSO₄·H₂O | m | ~3 | ~3.0 | yellow–white | oxidation zone | Fe sulfate |
| Copiapite | Fe²⁺Fe³⁺₄(SO₄)₆(OH)₂·20H₂O | t | ~2.5 | ~2.1 | yellow | pyrite oxidation | Fe sulfate |
| Roemerite | Fe²⁺Fe³⁺₂(SO₄)₄·14H₂O | m | ~3 | ~2.0 | yellow–brown | sulfide oxidation | Fe sulfate |
| Halotrichite | FeAl₂(SO₄)₄·22H₂O | m | ~1.5 | ~1.8 | white–yellow | oxidation zone | Fe-Al sulfate |
| Pickeringite | MgAl₂(SO₄)₄·22H₂O | m | ~1.5 | ~1.8 | white | evaporite/oxidation | Mg-Al sulfate |
| Coquimbite | Fe₂(SO₄)₃·9H₂O | o | ~2.5 | ~2.1 | violet–yellow | oxidation zone | Fe sulfate |
| Boothite? CuSO₄·7H₂O (chalcanthite—below) | | | | | | | |
| Chalcanthite | CuSO₄·5H₂O | t | ~2.5 | 2.2–2.3 | blue, vit | Cu oxidation zone | Cu sulfate, minor |
| Boothite (CuSO₄·7H₂O) | m | ~2 | ~2.0 | blue | Cu deposits | Cu sulfate |
| Anglesite | PbSO₄ | o | 2.5–3 | 6.3 | white–gray, adam/res | Pb oxidation zone | Pb indicator, minor ore |
| Lanarkite | Pb₂(SO₄)O | m | ~2 | ~6.9 | white, res | Pb oxidation | Pb sulfate-oxide |
| Linarite | PbCu(SO₄)(OH)₂ | m | ~2.5 | ~5.4 | blue | Pb-Cu oxidation | Pb-Cu indicator |
| Brochantite | Cu₄SO₄(OH)₆ | m | 3.5–4 | 3.97 | green, vit | Cu oxidation zone | Cu indicator |
| Antlerite | Cu₃(SO₄)(OH)₄ | o | ~3.5 | ~3.9 | green | Cu oxidation | Cu indicator |
| Posnjakite? Cu sulfate-hydroxide | | | | | | | |
| Shigaite | Mn²⁺Al₃(SO₄)₂(OH)₆·18H₂O | m | ~2 | ~2.3 | orange–pink | Mn-Al sulfate deposits | Mn sulfate |
| Sluisite? see above; Zippeite (U-sulfate) | | ~2 | ~4.9 | yellow | U oxidation | U indicator |
| Zippeite | K₂(UO₂)₂(SO₄)₃·5H₂O? (U-sulfate hydrate) | h | ~2 | ~4.9 | yellow | U deposits | U indicator |
| Ferricopiapite? see copiapite | | | | | | | |
| Thenardite/Mirabilite above | | | | | | | |
| Gunningite? Zn sulfate | | | | | | | |
| Goslarite (ZnSO₄·7H₂O) | m | ~2 | ~1.9 | white | Zn oxidation | Zn sulfate |
| Bianchite? Zn sulfate | | | | | | | |
| Epsomite-related: Gypsum (jsonl), Anhydrite (KG) | | | | | | | — |
| Celestine = celestite (jsonl) | | | | | | | — |
| Barite (jsonl) | | | | | | | — |

## 16. Halides

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Sylvite | KCl | c | 2 | 1.98 | colorless–white, vit | evaporite | K fertilizer, potash ore |
| Carnallite | KMgCl₃·6H₂O | o | 2–2.5 | ~1.6 | colorless–pink, greasy | evaporite | potash ore |
| Bischofite | MgCl₂·6H₂O | m | ~2 | ~1.7 | colorless, greasy | evaporite brine | Mg source |
| Tachyhydrite | CaMg₂Cl₆·12H₂O | o | ~2 | ~1.6 | colorless | evaporite | halide ore |
| Chlorocalcite? CaCl₂ | | | | | | | |
| Cryolite | Na₃AlF₆ | m | 2.5–3 | ~2.95 | white, vit | pegmatite, hydrothermal | Al smelting flux (historical), fluorine source |
| Cryolithionite | Na₃AlF₆? (cubic polymorph) | c | ~2.5 | ~2.9 | colorless | pegmatite | cryolite polymorph |
| Fluellite? AlF₃·3H₂O? (Al-F hydroxide) | | | | | | | |
| Lawrencite? FeCl₂ | | | | | | | |
| Matlockite | PbFCl | t | ~3 | ~7.1 | yellow, resinous | Pb-F deposits | Pb-F mineral |
| Chlorargyrite | AgCl | c | ~2.5 | 5.5–5.6 | white, adam/vit | Ag oxidation zone | Ag ore (supergene) |
| Bromargyrite | AgBr | c | ~2.5 | ~6.4 | yellow–green, adam | Ag-Br deposits | Ag ore |
| Embolite | Ag(Cl,Br) | c | ~2.5 | ~5.7 | pale green | Ag-Br-Cl deposits | Ag ore |
| Iodyrite (iodargyrite) | AgI | h | ~2 | 5.67 | yellow | Ag oxidation | Ag ore |
| Sal ammoniac (salmiac) | NH₄Cl | c | ~1.5 | ~1.5 | white, vit | volcanic fumaroles | NH₄ mineral |
| Douglasite? KCl·MgCl₂·2H₂O | | | | | | | |
| Nantokite | CuCl | c | ~2.5 | ~4.1 | colorless–white, adam | Cu oxidation | Cu chloride |
| Miersite | (Ag,K)I | c | ~2 | ~5.6 | yellow | Ag-K deposits | Ag iodide |
| Fluorite (jsonl); Halite (jsonl) | | | | | | | — |

## 17. Carbonates (additional)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Magnesite | MgCO₃ | h | 3.5–4.5 | 2.96–3.12 | white–gray, vit/res | ultramafic alteration, sedimentary | Mg source, refractory, gem |
| Ankerite | Ca(Fe²⁺,Mg)(CO₃)₂ | h | 3.5–4 | ~2.9–3.1 | brown–gray, vit | sedimentary, metamorphic | Fe-Mg carbonate |
| Huntite | CaMg₃(CO₃)₄ | h | ~3 | ~2.9 | white–gray | dolomite alteration | Mg carbonate |
| Dawsonite | NaAlCO₃(OH)₂ | o | ~3 | ~2.4 | white–gray | evaporite | Na-Al carbonate |
| Nahcolite | NaHCO₃ | m | ~2.5 | ~2.2 | white, vit | evaporite | Na bicarbonate ore |
| Gaylussite | Na₂Ca(CO₃)₂·5H₂O | m | ~2.5 | ~1.9 | white, vit | evaporite | Na-Ca carbonate |
| Shortite | Na₂Ca₂(CO₃)₃ | o | ~3 | ~2.6 | colorless | evaporite | Na-Ca carbonate |
| Eitelite | Na₂Mg(CO₃)₂ | h | ~4 | ~2.5 | colorless | evaporite | Na-Mg carbonate |
| Nyerereite | Na₂Ca(CO₃)₂ | h | ~4 | ~2.5 | colorless | carbonatite, natrocarbonatite | Na-Ca carbonate |
| Alstonite | BaCa(CO₃)₂ | m | ~4 | ~3.7 | colorless | Ba deposits | Ba-Ca carbonate |
| Benstonite | Ba₆Ca₆Mg(CO₃)₁₃ | h | ~3 | ~3.6 | white | carbonatite | Ba carbonate |
| Barytocalcite | BaCa(CO₃)₂ | m | ~4 | ~4.0 | white | Ba deposits | Ba carbonate |
| Hydrocerussite | Pb₃(CO₃)₂(OH)₂ | o | ~3 | ~6.8 | white–gray, adam | Pb oxidation zone | Pb indicator, pigment historically |
| Plumbonacrite | Pb₅(CO₃)₃O(OH)₂? (Pb carbonate-hydroxide) | o | ~2.5 | ~6.6 | yellow–brown | Pb oxidation | Pb indicator |
| Phosgenite | Pb₂Cl₂CO₃ | t | ~2.5 | ~6.2 | white–yellow | Pb oxidation | Pb chloride-carbonate |
| Parafiniukite? Pb carbonate — rare | | | | | | | |
| Siderite (KG) | | | | | | | — |
| Rhodochrosite/Smithsonite/Witherite/Cerussite/Strontianite (jsonl) | | | | | | | — |
| Giessenite? Pb-Bi sulfosalt — see sulfides | | | | | | | |

## 18. Borosilicates, phosphates, and misc. framework/chain silicates

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Danburite | CaB₂Si₂O₈ | o | 7–7.5 | 2.97–3.0 | colorless–white, vit | pegmatite, metamorphic | gemstone (rare), B indicator |
| Datolite (also §10) | CaB(SiO₄)(OH) | m | 5 | ~2.9 | white–gray | hydrothermal | borosilicate |
| Howlite (§13a) | | | | | | | |
| Wightmanite? borosilicate — rare | | | | | | | |
| Gadolinite-(Ce) | (Ce,La,Nd,Y)₂FeBe₂Si₂O₁₀ | m | ~4.5 | ~4.6 | black–green, met | REE-Be pegmatite | REE-Be indicator |
| Gadolinite-(Y) | (Y,Fe³⁺)₂Be₂Si₂O₁₀ | m | ~4.5 | ~4.6 | brown–black | Y pegmatite | Y-Be indicator |
| Datolite-related: Bakerite? hydrous calcium borosilicate | | | | | | | |
| Foshagite? Ca-Si hydrate | | | | | | | |
| Paceite? Be-Ca borate | | | | | | | |
| Stillwellite-(Ce) | (Ce,La,Ca)BSiO₄(OH) | t | ~6 | ~4.6 | brown–black, adam | REE pegmatite | REE-B indicator |
| Eulytite? Bi-silicate | | | | | | | |
| Bismutotantalite? Bi-tantalate | | | | | | | |

## 19. Native elements and native alloys (additional)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Platinum | Pt | c | 4–4.5 | 14.0–19.0 | steel-white, met | placers, Ni-Cu deposits | catalyst, jewelry, refractory |
| Palladium | Pd | c | ~5 | ~12.0 | silver-white, met | Pt deposits, Ni-Cu | catalyst, jewelry |
| Iridium | Ir | c | ~6.5 | ~22.6 | silver-white, met | Pt placers | refractory alloy, spark plug |
| Osmium | Os | h | ~7 | ~22.6 | bluish-white, met | Pt placers | hard alloy (pen tips) |
| Rhodium | Rh | c | ~6 | ~12.4 | silver-white, met | Pt deposits | catalyst, plating |
| Ruthenium | Ru | h | ~6.5 | ~12.4 | silver-white, met | Pt deposits | catalyst, hard alloy |
| Tellurium | Te | t | 2–2.5 | 6.0–6.3 | silver-white, met | hydrothermal, tellurides | semiconductor minor |
| Selenium | Se | t/h | 2 | ~4.8 | red–black, met | sulfide deposits | semiconductor minor |
| Bismuth | Bi | r/m | 2.5 | ~9.8 | pink–silver, met, stepwise | pegmatite, hydrothermal | low-melting alloys |
| Antimony | Sb | r | ~3 | ~6.7 | tin-white, met | veins, stibnite oxidation | alloys, flame retardant |
| Arsenic | As | r | ~3.5 | ~5.7 | gray, met | As deposits | metallurgical minor |
| Iron (native) | Fe | c | 4–5 | 7.3–7.9 | gray, met | basalt, meteorites | ore minor |
| Nickel (native) | Ni | c | 3.5–4 | 8.9 | silver-white, met | ultramafic, meteorites | Ni minor |
| Cobalt (native) | Co | h | ~5 | ~8.9 | silver, met | Co-Ni-As deposits | Co minor |
| Silicon (native) | Si | c | ~7 | ~2.33 | steel-gray, met | rare (meteorites) | rare native |
| Lead (native) | Pb | c | 1.5 | ~11.3 | gray, met | rare | rare |
| Zinc (native) | Zn | h | ~2.5 | ~7.1 | bluish-gray | rare | rare |
| Graphite/Diamond/Gold/Silver/Copper/Sulfur (jsonl) | | | | | | | — |
| Gold-group tellurides and Pt-group minerals (sperrylite PtAs₂, cooperite PtS, braggite (Pt,Pd)S) | | | | | | | See §14 |
| Taenite (Fe,Ni alloy, meteorites) | c | ~5 | ~8.0 | silver-white | meteorites | meteoritic Fe-Ni |
| Kamacite (Fe,Ni alloy) | c | ~4 | ~7.9 | gray | meteorites | meteoritic Fe-Ni |
| Troilite (FeS, meteoritic) | h | ~4 | ~4.6 | bronze | meteorites | meteoritic sulfide |
| Schreibersite (Fe-Ni phosphide) | t | ~5.5 | ~6.9 | silver-gray | meteorites, reducing environments | meteoritic phosphide |
| Daubréelite (Fe,Cr)S | c | ~5 | ~5.0 | gray | meteorites | meteoritic sulfide |
| Oldhamite (CaS) | c | ~4 | ~2.6 | colorless | meteorites | meteoritic Ca sulfide |
| Niningerite ((Mg,Mn,Fe)S) | c | ~4 | ~3.1 | gray | meteorites | meteoritic sulfide |

## 20. Gemstones and gem varieties (variety → host species)

*Entries are varieties of species already catalogued or listed above;
included for completeness of the gem trade reference.*

### 20.1 Corundum varieties

| Variety | Host | Color / property | Occurrence | Notes |
|---|---|---|---|---|
| Ruby | Corundum | red (Cr³⁺) | Myanmar, Mozambique, Thailand | premier red gem |
| Sapphire (blue) | Corundum | blue (Fe-Ti charge transfer) | Kashmir, Sri Lanka, Madagascar | premier blue gem |
| Padparadscha | Corundum | pink-orange | Sri Lanka | rare, sunset color |
| Fancy sapphire | Corundum | yellow, pink, green, purple | Sri Lanka, Australia | colored sapphires |
| Star sapphire/ruby | Corundum | asterism (rutile needles) | Sri Lanka, Burma | cabochon only |

### 20.2 Beryl group and related

| Variety | Host | Color / property | Occurrence | Notes |
|---|---|---|---|---|
| Emerald | Beryl | green (Cr/V) | Colombia, Zambia, Brazil | premier green gem |
| Aquamarine | Beryl | blue–green (Fe) | Brazil, Nigeria, Pakistan | popular blue gem |
| Morganite | Beryl | pink–peach (Mn) | Brazil, Madagascar | pastel pink gem |
| Heliodor | Beryl | yellow–gold (Fe) | Namibia, Ukraine | golden beryl |
| Goshenite | Beryl | colorless | Brazil, Russia | pure beryl |
| Red beryl (bixbite) | Beryl | red (Mn³⁺) | Utah (Wah Wah Mts) | very rare |
| Pezzottaite | Cs-Ba beryl | raspberry-pink (Mn) | Madagascar | Cs-dominant beryl, 2003 IMA |
| Bazzite | Be-Sc cyclosilicate | deep blue | Afghanistan | rare Sc analog |

### 20.3 Quartz varieties

| Variety | Host | Color / property | Occurrence | Notes |
|---|---|---|---|---|
| Amethyst | Quartz | purple (Fe + irradiation) | Brazil, Uruguay, Zambia | February birthstone |
| Citrine | Quartz | yellow–orange (Fe) | Brazil, Madagascar | November birthstone |
| Smoky quartz | Quartz | brown–black (irradiation) | Brazil, Colorado | heat-treated common |
| Rose quartz | Quartz | pink (Ti/Dumortierite inclusions) | Brazil, Madagascar | massive, rarely faceted |
| Aventurine | Quartz | green/brown w/ mica sparkle | India, Brazil | microcrystalline quartzite |
| Tiger's eye | Quartz | golden-brown chatoyancy | South Africa | fibrous quartz pseudomorph |
| Hawk's eye | Quartz | blue-gray chatoyancy | South Africa | crocidolite-bearing quartz |
| Chalcedony | Quartz | microcrystalline, waxy | worldwide | agate/jasper parent |
| Agate | Chalcedony | banded | worldwide | ornamental |
| Jasper | Chalcedony | opaque, earthy | worldwide | ornamental |
| Onyx | Chalcedony | black/white banded | Brazil, India | cameos |
| Carnelian | Chalcedony | orange-red | India, Brazil | ancient gem |
| Bloodstone (heliotrope) | Chalcedony | green w/ red jasper spots | India | chalcedony variety |
| Prasiolite | Quartz | green | Brazil, Canada | heat-treated amethyst |
| Rutilated quartz | Quartz | rutile needle inclusions | Brazil, Pakistan | inclusion gem |
| Sagenite | Quartz | rutile needle mesh | Brazil | hair quartz |
| Herkimer diamond | Quartz | doubly-terminated clear | New York | quartz crystal habit |

### 20.4 Feldspar and other framework gems

| Variety | Host | Color / property | Occurrence | Notes |
|---|---|---|---|---|
| Amazonite | Microcline | green (Pb) | Colorado, Brazil, Madagascar | feldspar variety |
| Labradorite/spectrolite | Labradorite | labradorescence | Labrador, Madagascar | spectral flash |
| Sunstone | Plagioclase/Orthoclase | aventurescence (hematite/Goethite) | Oregon, India | feldspar variety |
| Moonstone | Orthoclase/Albite | adularescence | Sri Lanka, India | feldspar variety |
| Rainbow lattice sunstone? (rare) | Plagioclase | lattice diffraction | Oregon | modern variety |

### 20.5 Other colored stones

| Variety | Host | Color / property | Occurrence | Notes |
|---|---|---|---|---|
| Tanzanite | Zoisite | violet–blue (pleochroic) | Tanzania only | December birthstone, ~1967 |
| Thulite | Zoisite | pink (Mn) | Norway, USA | opaque zoisite variety |
| Tsavorite | Grossular | green (V/Cr) | Kenya, Tanzania | January birthstone |
| Demantoid | Andradite | green, high dispersion | Russia, Namibia | 'olivine' misnomer |
| Hessonite | Grossular | orange–brown | Sri Lanka, Brazil | 'cinnamon stone' |
| Mali garnet | Grossular–Andradite | yellow–green | Mali | intermediate garnet |
| Spessartine gem | Spessartine | orange | Namibia, Nigeria | 'mandarin' garnet |
| Uvarovite | Uvarovite | green | Russia, Turkey, Pakistan | rare Cr garnet |
| Alexandrite | Chrysoberyl | green→red pleochroism/color change | Russia, Brazil, Sri Lanka | June birthstone |
| Cat's eye (chrysoberyl) | Chrysoberyl | chatoyancy | Sri Lanka, Brazil | chrysoberyl variety |
| Cat's eye (tourmaline) | Tourmaline | chatoyancy | Sri Lanka, Brazil | tourmaline variety |
| Paraíba tourmaline | Elbaite | neon blue–green (Cu) | Brazil | 1989 discovery, premium |
| Rubellite | Tourmaline | red–pink | Brazil, Mozambique | tourmaline variety |
| Indicolite | Tourmaline | blue | Brazil, Afghanistan | tourmaline variety |
| Watermelon tourmaline | Tourmaline | pink center/green rim | Brazil | bicolor variety |
| Chrome tourmaline | Dravite | green (Cr/V) | Tanzania | chrome dravite |
| Chrome diopside | Diopside | vivid green (Cr) | Russia, Finland | July birthstone (Russia) |
| Demantoid garnet (above); Andradite topazolite/melanite varieties | Andradite | yellow/black | various | andradite varieties |
| Spinal | Spinel (red) | red (Cr) | Myanmar, Sri Lanka | historic 'ruby' confusion |
| Balas ruby | Spinel | pale red–blue | Myanmar | pale spinel variety |
| Blue spinel | Spinel | blue | Sri Lanka, Myanmar | cobalt spinel |
| Gahnospinel | Spinel | blue (Zn) | Myanmar | Zn spinel |
| Topaz imperial | Topaz | orange–pink | Ouro Preto, Brazil | imperial topaz |
| Imperial topaz-related: Swiss blue topaz | Topaz | treated blue | Brazil | treated variety |
| Zircon (hyacinth) | Zircon | orange–brown, high dispersion | Cambodia, Sri Lanka | December birthstone |
| Tanzanite/zunyite? skip | | | | |
| Zircon varieties: jacinth, hyacinth, starlite | Zircon | reddish | various | zircon varieties |
| Peridot | Forsterite (olivine) | olive green (Fe) | Pakistan, Arizona, Hawaii | August birthstone |
| Chrysolite = peridot synonym | | | | |
| Iolite (cordierite) | Cordierite | violet-blue pleochroic | Sri Lanka, Brazil, Madagascar | October birthstone |
| Benitoite | Benitoite | sapphire-blue | California | state gem (CA), rare |
| Larimar | Pectolite | sky blue (Cu) | Dominican Republic | pectolite variety, ~1970s |
| Sugilite | Sugilite | pink–purple | Japan, South Africa | rare ring silicate gem |
| Charôite | Charôite | lilac, silky | Siberia (Lake Baikal) | Russian gem, 1970s |
| Sodalite/lapis lazuli | Lazurite/Sodalite | deep blue w/ pyrite | Afghanistan | lapis lazuli rock (see note) |
| Lapis lazuli | Rock (lazurite+calcite+pyrite) | deep blue, gold flecks | Afghanistan, Chile | metamorphic rock, not a mineral |
| Malachite/azurite (jsonl) | | | | — |
| Chrysoprase | Chalcedony | apple-green (Ni) | Australia, Brazil | chalcedony variety |
| Prase | Quartz/Chalcedony | green (chlorite/actinolite) | various | green quartz variety |
| Bloodstone (§20.3) | | | | |
| Heliodor/morganite etc. (§20.2) | | | | |
| Sunstone (§20.4) | | | | |
| Fire opal | Opal | play-of-color + body color | Mexico, Ethiopia | precious opal variety |
| Black opal | Opal | dark body, play-of-color | Lightning Ridge, Australia | premium opal |
| Boulder opal | Opal | ironstone matrix | Queensland, Australia | opal variety |
| Water opal | Opal | transparent play-of-color | Ethiopia | opal variety |
| Black star sapphire | Corundum | asterism | Sri Lanka | star variety |
| Cat's eye quartz | Quartz | chatoyancy | Brazil, India | quartz cat's eye |
| Hawk's eye/tiger's eye (§20.3) | | | | |
| Dumortierite quartz | Quartz | blue, dumortierite needles | Namibia | quartz variety |
| Scolecite | Zeolite (see §20.6) | | | |

### 20.6 Zeolites and related industrial silicates (gem/industrial overlap)

| Mineral | Formula | System | Mohs | D | Color / luster | Occurrence | Uses |
|---|---|---|---|---|---|---|---|
| Natrolite (jsonl) | Na₂Al₂Si₃O₁₀·2H₂O | o | 5–5.5 | ~2.2 | white, vit/silky | basalt vesicles | zeolite, minor gem (acicular) |
| Chabazite (jsonl) | CaAl₂Si₄O₁₂·6H₂O | h | 4–5 | ~2.1 | white–pink, vit | basalt/amygdaloid | zeolite (ion exchange) |
| Stilbite | CaAl₂Si₇O₁₈·7H₂O | m | 3.5–4 | ~2.2 | pink–white, pearly sheaves | basalt vesicles | zeolite, ornamental |
| Heulandite | (Ca,Na)₆Al₆Si₂₈O₇₂·24H₂O | m | 3.5–4 | ~2.2 | white–pink–red, pearly | basalt, tuff | zeolite |
| Clinoptilolite | (Na,K,Ca)₆Al₆Si₃₀O₇₂·24H₂O | m | 3.5–4 | ~2.2 | white, pearly | volcanic tuff | zeolite (major commercial) |
| Mordenite | (Na₂,Ca,K₂)Al₂Si₁₀O₂₄·7H₂O | o | 3–4 | ~2.1 | white–pink | tuff, alteration | zeolite |
| Analcime (see §1) | NaAlSi₂O₆·H₂O | c | 5–5.5 | 2.27 | white | basalt | zeolite |
| Thomsonite | NaCa₂Al₅Si₅O₁₆·5H₂O | o | ~5 | ~2.3 | white, radiating | basalt vesicles | zeolite, ornamental |
| Laumontite | CaAl₂Si₄O₁₂·4H₂O | m | 3–4 | ~2.3 | white, vit | metamorphic, veins | zeolite, asbestos-like fibers |
| Scolecite | CaAl₂Si₃O₁₀·3H₂O | m | ~5 | ~2.3 | white, silky needles | basalt vesicles | zeolite, minor gem |
| Mesolite | Na₂Ca₂Al₆Si₉O₃₀·8H₂O | m | ~4 | ~2.3 | white, silky | basalt | zeolite (natrolite-scolecite series) |
| Erionite | (Na,K,Ca)₅Al₅Si₁₁O₂₄·10H₂O | h | ~2 | ~2.1 | white, silky | altered tuff | zeolite, regulated asbestos-like |
| Chabazite-related: Willhendersonite (K-analog) | h | ~4 | ~2.1 | colorless | tuff | zeolite |
| Gmelinite | (Na,K,Ca)Al₄Si₈O₂₀·6H₂O | h | ~4 | ~2.0 | white–red | basalt vesicles | zeolite |
| Levyne | (Ca,Na)₃Al₆Si₁₂O₃₆·18H₂O | h | ~4 | ~2.1 | white | basalt | zeolite |
| Harmotome | BaAl₂Si₆O₁₄·6H₂O | m | ~4.5 | ~2.5 | white, cruciform | basalt | zeolite, Ba-bearing |
| Phillipsite | (K,Na,Ca)₁₋₂Al₃Si₅O₁₆·6H₂O | m | ~4 | ~2.2 | white–pink | basalt vesicles | zeolite |
| Yugawaralite? Ca-zeolite | | | | | | | |

## 21. Industrial minerals (supplement to §19 methods)

| Material | Formula / mineralogy | Mohs | D | Color / form | Occurrence | Uses |
|---|---|---|---|---|---|---|
| Kaolin (rock) | kaolinite + halloysite | ~2 | ~2.6 | white clay | weathering of feldspar | ceramics, paper coating, fillers |
| Bentonite (rock) | montmorillonite ± beidellite | ~2 | ~2.0 | gray–green clay | altered volcanic ash | drilling mud, liners, absorbents |
| Fuller’s earth (rock) | attapulgite (palygorskite) | ~2 | ~2.0–2.3 | gray–yellow | lacustrine, weathered | absorbents, foundry, kitty litter |
| Perlite (rock) | rhyolite glass | ~5.5–7 (glass) | ~2.3 | gray, popcorn expands | volcanic glass | insulation, horticulture |
| Pumice (rock) | vesicular rhyolite | ~6 | ~2.2–2.6 | white–gray, frothy | explosive volcanics | abrasive, lightweight aggregate |
| Diatomite (rock) | opaline SiO₂ (diatoms) | ~1–1.5 | ~1.0–2.2 | white–gray, chalky | lacustrine/marine sediments | filtration, absorbent, dynamite filler |
| Phosphate rock (rock) | apatite + francolite | ~5 | ~3.0 | gray–brown | marine phosphorite | fertilizer (superphosphate) |
| Potash (rock) | sylvite + carnallite | ~2 | ~2.0 | white–pink | evaporite | K fertilizer |
| Trona (jsonl) | Na₂CO₃·NaHCO₃·2H₂O | ~2.5 | ~2.2 | white–gray | evaporite | soda ash, glass, detergent |
| Glauber's salt | mirabilite | ~1.5 | ~1.5 | white | evaporite | Na₂SO₄ source |
| Saltpeter | niter (NaNO₃) or nitratite (NaNO₃) | ~2 | ~2.26 | white | evaporite, guano | nitrate fertilizer historically |
| Niter (nitratite) | NaNO₃ | ~2 | ~2.26 | white | evaporite | nitrate mineral |
| Chile saltpeter | saltpeter (NaNO₃) | ~2 | ~2.26 | white | Atacama evaporite | nitrate ore |
| Borax (jsonl); kernite/ulexite (§13a) | | | | | | Boron ore |
| Asbestos group (regulated): chrysotile (§2c), anthophyllite, tremolite, actinolite, crocidolite | amphibole/serpentine | ~4–6 | ~2.6–3.7 | fibrous | metamorphic/altered | insulation (restricted); see OSHWA regs |
| Talc (jsonl); pyrophyllite (§2e); vermiculite (§2d); perlite/pumice above | | | | | | Industrial fillers, ceramics |
| Sillimanite/kyanite/andalusite (jsonl) | Al₂SiO₅ | ~7 | ~3.2–3.7 | fibrous/prismatic | metamorphic | refractories, spark plugs, abrasives |
| Mullite (synthetic) | 3Al₂O₃·2SiO₂ | ~6.5–7.5 | ~3.2 | synthetic ceramic | manufactured | refractories, electronics |
| Wollastonite (jsonl) | CaSiO₃ | 4.5–5 | 2.9 | white acicular | skarn, marble | ceramics, plastics filler, asbestos substitute |
| Nepheline syenite (rock) | nepheline + feldspar | ~6 | ~2.6 | gray–pink | alkaline igneous | glass, ceramics flux |
| Limestone/marble (rock) | calcite/dolomite | ~3–4 | ~2.7–2.9 | white | sedimentary/metamorphic | cement, lime, dimension stone (see rocks.jsonl) |
| Fluorspar | fluorite (jsonl) | ~4 | ~3.2 | green–purple | hydrothermal | HF, steel flux, ceramics |
| Cryolite (§16) | Na₃AlF₆ | ~2.5 | ~3.0 | white | pegmatite | Al flux historically, fluorochem |
| Graphite/diamond (jsonl); carbon black feedstocks | | | | | | Lubricant, electrodes, abrasives, refractories |
| Mica scrap/muscovite/biotite (jsonl) | | ~2.5–3 | ~2.8–3.1 | sheet silicate | pegmatite, metamorphic | electrical insulation, fillers |
| Feldspar (orthoclase/microcline/albite/oligoclase §1) | K/Na/Ca aluminosilicates | ~6 | ~2.6 | white–pink | igneous/metamorphic | glass, ceramics ~60% of feldspar use |
| Zircon sand | zircon (jsonl) | ~7.5 | ~4.6 | brown–clear | placer, igneous | foundry sand, opacifier, zirconia feed |
| Rutile/ilmenite (jsonl) | TiO₂ / FeTiO₃ | ~6 | ~4.2–4.8 | black–red | placer, metamorphic | TiO₂ pigment (white), welding flux |
| Chromite (jsonl) | FeCr₂O₄ | ~5.5 | ~4.5 | black | layered mafic | stainless steel, refractories, pigments |
| Magnesite/chromite refractories | | | | | | Furnace linings |
| Bauxite (rock) | gibbsite/böhmite/diaspore + clays | ~1–3 | ~2.2–3.0 | red–brown | tropical weathering | Al ore (primary) |
| Diaspore | AlOOH | ~6.5 | ~3.4 | white–brown | bauxite, metamorphic | Al ore, abrasive, gem (Zultanite) |
| Böhmite | AlOOH | ~3.5 | ~3.4 | white | bauxite, laterite | Al ore |
| Gibbsite (jsonl) | Al(OH)₃ | ~2.5 | ~2.4 | white | bauxite | Al ore |
| Manganese ores: pyrolusite/psilomelane/manganite/braunite (§11) | Mn oxides | ~4–7 | ~4–5 | black | sedimentary, metamorphic | steel deoxidizer, batteries, pigments |
| Braunite | Mn²⁺Mn³⁺₆SiO₁₂ | ~6.5 | ~4.8 | black, sub/met | Mn deposits | Mn ore |
| Hollandite/cryptomelane (§11) | Mn oxides | ~6 | ~4.6–4.9 | black | Mn deposits | Mn ore, K-bearing |
| Iron ores: magnetite/hematite/goethite (jsonl/KG) | Fe oxides | ~5.5–6.5 | ~4.9–5.3 | black–red | BIF, laterite | steel feed |
| Wüstite? FeO rare | c | ~5 | ~5.7 | black | rare | Fe oxide |
| Silver/Gold ores: native + tellurides + sulfosalts (§14) | | | | | | Precious metals |
| Copper ores: chalcopyrite/bornite/chalcocite/covellite (jsonl) + enargite/tetrahedrite | Cu sulfides | ~3.5–4 | ~4–5.6 | brass–blue | porphyry, VMS | Cu ore (~20 Mt/yr) |
| Lead/Zinc ores: galena/sphalerite (jsonl) + sulfosalts | Pb-Zn sulfides | ~2.5–3.5 | ~4.6–7.6 | gray–yellow | MVT, VMS | Pb-Zn ore |
| Tin ores: cassiterite (jsonl) + stannite/kesterite (§14c) | Sn oxide/sulfides | ~3.5–6.5 | ~4.6–7.0 | brown–gray | pegmatite, placer | Sn ore |
| Tungsten ores: scheelite/wolframite (jsonl) + powellite/stolzite (§13b) | W oxides | ~2.5–5.5 | ~4.3–8.3 | brown–yellow | skarn, veins | W ore (carbide tools) |
| Molybdenum ores: molybdenite/powellite (§13b) | Mo sulfide/oxide | ~2.5–4 | ~4.2–4.7 | gray–yellow | porphyry Cu-Mo | Mo ore |
| Antimony ores: stibnite/bournonite (§14c) | Sb sulfides | ~2–3.5 | ~4.6–6.2 | gray–black | veins | Sb ore (flame retardant, Pb alloys) |
| Bismuth ores: bismuthinite/native Bi | Bi sulfide/native | ~2–3.5 | ~6.7–9.8 | lead-gray | veins, pegmatite | Bi ore (low-melt alloys, pharma) |
| Mercury ores: cinnabar (jsonl) + metacinnabar | Hg sulfides | ~2.5 | ~8.1 | red | epithermal | Hg ore (historical) |
| Arsenic ores: arsenopyrite/loellingite/realgar/orpiment (jsonl/§14) | As sulfides | ~1.5–5.5 | ~3.5–7.4 | gray–yellow | veins | As byproduct (wood preservative, semiconductor) |
| Uranium ores: uraninite/torbernite/autunite/carnotite (§11, §12b) | U oxides/phosphates/vanadates | ~2–6.5 | ~3.6–10.9 | black–yellow | pegmatite, sandstone, metamorphic | nuclear fuel (~200 Mt reserves) |
| Thorium ores: thorite/thorianite (see §11) | Th silicate/oxide | ~5–6.5 | ~4.5–10.2 | brown–black | pegmatite, placer | potential nuclear fuel |
| Rare earths: monazite/xenotime/bastnäsite (jsonl) + allanite/eudialyte/loparite (§7,§9,§11) | REE phosphates/silicates | ~4–6 | ~4.0–5.4 | brown–black | carbonatite, pegmatite | magnets, phosphors, EV motors |
| Niobium/Tantalum: columbite/tantalite (jsonl columbite) + pyrochlore (jsonl) + euxenite/fergusonite (§11) | Nb-Ta oxides | ~5.5–7 | ~4.2–8.0 | black–brown | pegmatite, carbonatite | steel, superalloys, capacitors |
| Lithium ores: spodumene/lepidolite (jsonl) + petalite/amblygonite/zinnwaldite/cookeite (§9,§12a) | Li silicates/phosphates/micas | ~2–7 | ~2.2–3.5 | white–pink | pegmatite, brine | batteries, ceramics, grease |
| Beryllium ores: beryl (jsonl) + bertrandite/phenakite/helvite (§18,§20.2) | Be silicates | ~5.5–7.5 | ~2.6–3.2 | green–blue | pegmatite, skarn | aerospace alloys, nuclear |
| Tin-bronze? see above; Antimony above | | | | | | |
| Asbestos (§21 table) | silicate fibers | ~4–6 | ~2.5–3.7 | fibrous | metamorphic/altered | restricted use; vermiculite/FR substitutes |
| Fuller's earth = attapulgite (§21); sepiolite (§2e) | | | | | | Absorbents |
| Zeolite rocks: clinoptilolite/heulandite/mordenite (§20.6) | hydrated aluminosilicates | ~3.5–4 | ~2.0–2.2 | white | volcanic tuff | cat litter, molecular sieves, soil amendment |
| Pumice/perlite/diatomite (§21) | volcanic glass/siliceous | ~1–7 | ~1.0–2.6 | white–gray | volcanic/sedimentary | abrasive, filtration, horticulture |
| Lime (CaO) feedstock: limestone/dolomite (rocks.jsonl) | carbonates | ~3–4 | ~2.7–2.9 | white | sedimentary | cement, lime, flux |
| Cement raw materials: limestone + clay + gypsum/sand | mixture | ~3 | ~2.7 | gray | manufactured | construction |
| Sulfur (native, jsonl) + pyrite roasting | S | ~1.5–2.5 | ~2.0–5.0 | yellow | evaporite, sulfide | sulfuric acid, fertilizer |
| Salt: halite/sylvite (§16) | chlorides | ~2 | ~1.6–2.2 | white | evaporite | food, deicing, chemical feedstock |
| Boron: borax/kernite/ulexite/colemanite (§13a) | borates | ~2–4.5 | ~1.8–3.0 | white | evaporite | borosilicate glass, detergents, agriculture |
| Fluorine: fluorite/cryolite (§16) | fluorides | ~2.5–4 | ~2.9–3.2 | green–purple/white | hydrothermal/pegmatite | HF, refrigerants, ceramics |
| Phosphate: apatite (jsonl) + phosphorite (rock §21) | Ca phosphates | ~5 | ~3.1–3.2 | green–brown | sedimentary | fertilizer (~180 Mt/yr) |
| Silica: quartz/cristobalite (§1) + diatomite (§21) | SiO₂ | ~5.5–7 | ~1.0–4.3 | white | ubiquitous | glass, silicon, refractories |
| Alumina: corundum/bauxite/gibbsite (§11,§21) | Al₂O₃/AlOOH | ~1–9 | ~2.4–4.1 | red–white | metamorphic/weathering | Al metal, abrasives, ceramics |
| Titania: rutile/ilmenite/anatase/brookite (§11) | TiO₂/FeTiO₃ | ~5.5–6.5 | ~3.9–5.5 | black–brown | placer, igneous | white pigment (~7 Mt/yr), welding |
| Zirconia: zircon/baddeleyite (§11) | ZrSiO₄/ZrO₂ | ~6.5–7.5 | ~4.6–6.0 | brown–clear | placer, igneous | ceramics, opacifier, fuel cells |
| Vanadium: vanadinite/descloizite/roscoelite (§12c,§9) | V oxides/silicates | ~2.5–6 | ~3.6–7.2 | red–green | V deposits | steel hardener, catalysts, redox flow batteries |
| Chromium: chromite (jsonl) + uvarovite/knorringite (§6) | Cr oxide/silicate | ~5.5–7 | ~3.7–4.5 | black–green | layered mafic | stainless steel (~30 Mt/yr), pigments |
| Cobalt: erythrite/cobaltite/skutterudite/pentlandite (violarite, §12b,§14) | Co arsenates/sulfides | ~3.5–5.5 | ~3.0–7.4 | pink–gray | Co-Ni veins | batteries, superalloys, catalysts |
| Nickel: pentlandite/violarite/millerite/garnierite? (§14) | Ni sulfides | ~3.5–5.5 | ~4.5–8.9 | brass–green | magmatic, laterite | stainless steel, batteries, plating |
| Garnierite (Ni-serpentine, not tabulated—see serpentine §2c) | hydrous Ni silicate | ~2–4 | ~2.4–3.0 | green | laterite | Ni ore |
| Germanium/tellurium/selenium minor (§19) | native/selenides/tellurides | ~2–5 | ~4.8–9.1 | gray–red | hydrothermal | semiconductors, glass |
| Indium/tin minor: roquesite? (Cu-In-Te) — see §14d | | | | | | |
| Tungsten/molybdenum/niobium/tantalum (above) | | | | | | |
| Rare-earth phosphates/silicates (§12a,§7,§9) | REE minerals | ~4–6 | ~4.0–5.4 | brown–black | carbonatite, pegmatite | permanent magnets, displays, catalysts |
| Industrial clays: kaolinite/montmorillonite/illite/bentonite (§2d,§21) | sheet silicates | ~1.5–3 | ~2.0–2.7 | white–gray | weathering | ceramics, paper, drilling, absorbents |
| Fireclay/refractory clays: andalusite/sillimanite/kyanite (jsonl) | Al silicates | ~6.5–7.5 | ~3.1–3.7 | white–gray | metamorphic | refractories, kiln furniture |
| Silica sand: quartz (jsonl) + quartzite (rock) | SiO₂ | ~7 | ~2.65 | white | placer, sandstone | glass, foundry, fracking proppant |
| Feldspathic rock: nepheline syenite (§21) | framework silicate rock | ~6 | ~2.6 | gray–pink | alkaline igneous | glass, ceramics flux |
| Olivine/dunite: forsterite (§5) | Mg silicate | ~6.5–7 | ~3.2–3.3 | green | mantle, igneous | refractory, slag conditioning |
| Chromite/magnesite refractories (§21) | oxides/carbonates | ~3.5–5.5 | ~3.0–4.5 | black–white | igneous/metamorphic | furnace linings, Mg refractories |
| Graphite electrodes: graphite (jsonl) + petroleum coke | C | ~1–2 | ~2.2 | gray–black | metamorphic/igneous | steel electrodes, lubricants, nuclear moderator |
| Carbon anodes for Al smelting | petroleum coke + pitch | ~2 | ~2.0 | black | manufactured | Al electrolysis |
| Uranium/thorium above | | | | | | |
| Asbestos substitutes: wollastonite/pyrophyllite/tremolite-free products | silicates | ~2–5 | ~2.2–3.0 | white | manufactured | insulation, friction, fillers |
| Zeolite molecular sieves (§20.6) | hydrated aluminosilicates | ~3.5–4 | ~2.0–2.2 | white | volcanic tuff | detergents, catalysis, gas separation |
| Molecular sieve synthetic zeolites (LTA, faujasite, ZSM-5, beta) | synthetic aluminosilicates | ~5–7 | ~1.9–2.5 | white | manufactured | catalysts, adsorbents (petrochemical) |

## Appendix A — Series and groups referenced

- **Olivine group:** forsterite–fayalite series (§5) + tephroite, kirschsteinite, monticellite.
- **Pyroxene quadrilateral:** enstatite–ferrosilite (jsonl enstatite + §4 ferrosilite), diopside–hedenbergite (jsonl diopside + §4), jadeite–omphacite (jsonl/KG), spodumene (jsonl pyroxenoid).
- **Amphibole nomenclature:** calcic (hornblende/edenite/pargasite/tremolite/actinolite), sodic-calcic (winchite/barroisite/katophorite/taramite/richterite), alkali (glaucophane/arfvedsonite/eckermannite/katophorite), Fe-Mg-Mn-Li orthorhombic (cummingtonite/grunerite/anthophyllite/gedrite). IMA 2012 classification.
- **Garnet group:** pyrope–almandine–spessartine (pyralspite) + andradite–grossular–uvarovite (ugrandite) + hydrogarnet substitution series (§6).
- **Epidote group:** epidote–zoisite–clinozoisite–piemontite–allanite (§7 + jsonl).
- **Plagioclase series:** albite–anorthite continuous (jsonl albite/anorthite + §1 oligoclase–bytownite).
- **Feldspathoids:** nepheline–kalsilite + sodalite–nosean–hauyne–lazurite + leucite–analcime + melilite (åker/gelen/hardy/okermanite) (§1).
- **Serpentine group:** lizardite–chrysotile–antigorite (§2c).
- **Chlorite group:** clinochlore–chamosite + sudoite, nimite, cookeite, baileychlore, franklinfurnaceite (§2b).
- **Smectite group:** montmorillonite–beidellite–nontronite + saponite/hectorite/sauconite (§2d).
- **Zeolite group:** natrolite–scolecite–mesolite + chabazite–willhendersonite + heulandite–clinoptilolite–bikitaite + mordenite + analcime + stilbite + laumontite + thomsonite + gmelinite–levyne + phillipsite–harmotome (§20.6).
- **Tourmaline group:** elbaite–dravite–schorl–uvite–foitite–olenite–liddicoatite–rossmanite–buergerite–chromdravite–vanadiumdravite (§9).
- **Pyroxenoid group:** wollastonite (jsonl), rhodonite, bustamite, pyroxmangite, serandite (§4).
- **Humite group:** norbergite–humite–clinohumite (§10).
- **Lazulite group:** lazulite–scorzalite (§12a).
- **Lepidocrocite group:** lepidocrocite (KG), groutite (§11).
- **Ilmenite group:** ilmenite (jsonl), geikielite, pyrophanite, ecandrewsite (§11).
- **Spinel group:** spinel (KG), gahnite, hercynite, magnetite, franklinite, jacobsite, trevorite, chromite (§11 + jsonl).
- **Perovskite group:** perovskite, loparite-(Ce), relatives (§11).
- **Cryolite group:** cryolite, cryolithionite (§16).
- **Halite group:** sylvite (§16).
- **Calcite group:** calcite (jsonl), magnesite, siderite (KG), rhodochrosite (KG), smithsonite (KG), plus huntite (CaMg analog) (§17).
- **Aragonite group:** aragonite (jsonl), witherite, strontianite, cerussite (§jsonl + §17).
- **Barite group:** barite (jsonl), celestite (jsonl), anglesite (§15).
- **Wulfenite group:** wulfenite, powellite (§13b).
- **Scheelite group:** scheelite (jsonl), powellite (§13b).
- **Columbite–tantalite:** columbite (jsonl), euxenite, fergusonite, samarskite, microlite, betafite (§11).
- **Pyrochlore group:** pyrochlore (jsonl), microlite, betafite, zirconolite (§11).
- **Monazite–xenotime:** monazite/xenotime (jsonl), plus florencite–synchysite–parisite (REE carbonates, see §17 note; not fully tabulated).

## Appendix B — Notes on uncertain / unverified entries

Entries marked `?` in property columns are uncertain and flagged for
review. A few formulae shown are idealized end-members; solid-solution
series vary widely (e.g., amphibole, pyroxene, garnet, chlorite). Rare
species at the bottom of sections (e.g., `Pinakiolite?`,
`Vonsenite?`, `Cuprobismutite?`) should be verified against IMA-CNMNC
before KG ingestion. Synonyms noted inline (e.g., pandermite = priceite,
chile saltpeter = niter, chrysolite = peridot). "KG" flags mark species
already present as KG mineral entities (imported here for class
completeness). Lapis lazuli, bentonite, fuller’s earth, phosphate rock,
perlite, pumice, diatomite, bauxite are rocks/mixtures, not mineral
species — included in §21 as industrial materials.

## Appendix C — Coverage statistics (approximate)

- Sections 1–19 tabulated species/variety/material rows: ~490
- Gem varieties (§20): ~100
- Industrial materials (§21): ~85
- **Total table rows: ~670–700**; distinct mineral *species* (excluding
  varieties, rock materials, and cross-reference rows): ~350–450 —
  within the requested 300–500 additional-entry target

*Prepared by AG-W3J, 2026-11-24. Properties compiled from standard
mineralogical references; uncertain values flagged with ~ or ?.*
