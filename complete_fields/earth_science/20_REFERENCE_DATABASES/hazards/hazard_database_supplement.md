---
title: "Hazard Database Supplement"

authoring_agent: AG-FIN12
date: 2026-11-25
status: first_pass
purpose: Supplementary structured hazard records for earthquakes.jsonl, volcanoes.jsonl, and related geologic-hazard events
corpus_id: earth_science
corpus_path: complete_fields/earth_science/20_REFERENCE_DATABASES/hazards/hazard_database_supplement.md
document_type: document
last_reviewed: 2026-11-25
---

# Hazard Database Supplement

This supplement expands the reference databases in `../earthquakes.jsonl` and `../volcanoes.jsonl` with additional real, well-documented events. It is written as structured Markdown rather than JSONL so that the entries can be reviewed, compared against source catalogs, and later converted mechanically into JSON Lines.





## Scope and conventions

- **Earthquakes:** the supplement adds 50 entries that are distinct from the 20 events already present in `earthquakes.jsonl`. The table intentionally mixes very large pre-instrumental and historical events with smaller but deadly modern earthquakes because hazard significance depends on both shaking magnitude and exposure.
- **Volcanoes:** the supplement adds 50 entries distinct from `volcanoes.jsonl`. Where a volcano has had both a large prehistoric/historical eruption and smaller recent eruptions, the VEI column reports the maximum documented VEI unless the cell explicitly says otherwise. This distinction is important: a volcano can have a VEI 5 maximum but be currently producing VEI 1–2 activity.
- **Other hazards:** the supplement adds 30 flood, landslide/debris-flow, tsunami, and drought events. Some entries are consequences of earthquakes or eruptions already listed elsewhere; they are included because the hazard mechanism is different and useful for a multi-hazard database.
- **Deaths:** casualty values are approximate. Pre-1900 values are especially uncertain and should be treated as order-of-magnitude or range estimates. `0 documented` means no deaths are commonly reported in standard catalogs, not proof that nobody died.
- **Tsunami:** `yes` means a documented or strongly inferred tsunami; `no major tsunami` means shaking or secondary effects dominated; `minor/local` means limited coastal inundation.
- **Status:** this is a first-pass extraction. Before conversion to JSONL, each row should be reconciled against USGS/NOAA significant-event catalogs, ISC-GEM, NOAA NCEI, PHIVOLCS/SGC/JMA/PVMBG where applicable, and Smithsonian Global Volcanism Program (GVP) records.

## Earthquake supplement: 50 additional events

| Year | Location | Magnitude | Deaths | Tsunami? | Notes |
|---|---|---:|---:|---|---|
| 1700 | Cascadia subduction zone, Pacific Northwest | ~9.0 | 0 documented | yes | Inferred megathrust earthquake; Japanese records support a trans-Pacific tsunami. |
| 1755 | Lisbon, Portugal | ~8.7 | ~70,000 | yes | Great Lisbon earthquake; tsunami and fires caused most casualties. |
| 1811-1812 | New Madrid, Missouri, USA | ~7.7 | 0 | no | Multi-event intraplate sequence; river seiches and sand blows were major effects. |
| 1857 | Basilicata/Calabria, Italy | ~6.9 | ~10,000-11,000 | no | Southern Apennines earthquake; one of Italy's deadliest pre-modern events. |
| 1868 | Hawaii, USA | ~7.9 | 77 | yes | Large Hawaiian earthquake with landslides and a destructive Pacific tsunami. |
| 1891 | Nobi, Japan | ~8.0 | 7,273 | yes | Mino-Owari earthquake; severe shaking plus tsunami in Ise Bay. |
| 1896 | Sanriku coast, Japan | ~8.5 | 27,000 | yes | Meiji Sanriku earthquake; tsunami caused the great majority of deaths. |
| 1897 | Assam, India / eastern Himalaya | ~8.3 | ~1,500 | no | Large Himalayan megathrust earthquake; casualties concentrated in Assam. |
| 1906 | Valparaíso, Chile | ~8.2 | 3,882 | yes | Valparaíso earthquake and Pacific tsunami; severe urban damage. |
| 1908 | Messina-Reggio, Italy | ~7.2 | ~70,000 | yes | Messina earthquake; tsunami and fires devastated Sicily and Calabria. |
| 1918 | San Fermín, Puerto Rico | ~7.5 | 116 | yes | Puerto Rico earthquake generated a destructive Caribbean tsunami. |
| 1927 | Gulang, Gansu, China | ~7.7 | 40,912 | no | Gulang earthquake; one of China's deadliest 20th-century events. |
| 1929 | Grand Banks, Newfoundland, Canada | ~7.2 | 28 | yes | Submarine earthquake broke transatlantic telegraph cables and produced a tsunami. |
| 1933 | Sanriku, Japan | ~8.4 | 2,990 | yes | Showa Sanriku earthquake; tsunami devastated Sanriku coast. |
| 1939 | Erzincan, Turkey | ~7.8 | 32,700 | no | Major North Anatolian Fault earthquake; among Turkey's deadliest. |
| 1944 | Tonankai, Japan | ~8.1 | 1,223 | yes | Tonankai earthquake; tsunami struck the Kii Peninsula and Pacific coast. |
| 1946 | Nankaido, Japan | ~8.1 | 1,330 | yes | Nankai earthquake; tsunami affected Shikoku, Kii, and Honshu. |
| 1952 | Kamchatka, Russia | ~9.0 | 0 documented | yes | Kamchatka megathrust earthquake; Pacific-wide tsunami with few reported deaths. |
| 1960 | Agadir, Morocco | ~5.7 | ~10,000 | no | Low magnitude but very shallow and destructive earthquake destroyed much of Agadir. |
| 1964 | Niigata, Japan | ~7.5 | 26 | no | Niigata earthquake; extensive liquefaction and fires in a port city. |
| 1965 | Rat Islands, Alaska, USA | ~8.7 | 0 documented | yes | Aleutian megathrust earthquake; produced a Pacific-wide tsunami. |
| 1970 | Ancash, Peru | ~7.9 | ~66,000-70,000 | no major tsunami | Ancash earthquake triggered massive landslides and debris flows; debris dam failure worsened flooding. |
| 1975 | Haicheng, China | ~7.3 | ~2,000 | no | Successful earthquake warning and evacuation reduced casualties. |
| 1976 | Guatemala | ~7.5 | ~23,000 | no | Motagua Fault earthquake; many deaths occurred at night in vulnerable adobe housing. |
| 1978 | Tabas, Iran | ~7.4 | ~15,000-25,000 | no | Tabas earthquake destroyed an oasis town and was Iran's deadliest modern shock at the time. |
| 1980 | Irpinia, Italy | ~6.9 | ~2,700-4,900 | no | Southern Apennines earthquake; estimates vary because rescue and aftershock deaths were counted differently. |
| 1986 | El Salvador | ~5.6 | ~1,500 | no | Moderate earthquake triggered deadly landslides in saturated volcanic terrain. |
| 1988 | Spitak, Armenia | ~6.8 | ~25,000 | no | Spitak earthquake devastated Soviet Armenia; many apartment blocks collapsed. |
| 1990 | Luzon, Philippines | ~7.8 | ~1,300-1,600 | no | Philippine Fault earthquake; severe shaking and landslides caused most deaths. |
| 1992 | Flores Sea, Indonesia | ~7.7 | ~2,500 | yes | Submarine landslide generated an anomalously large local tsunami. |
| 1993 | Okushiri/Hokkaido, Japan | ~7.8 | ~230 | yes | Southwest-off Hokkaido earthquake; fast local tsunami devastated Okushiri Island. |
| 1995 | Neftegorsk, Sakhalin, Russia | ~7.1 | ~1,989 | no | Strike-slip earthquake collapsed vulnerable multistory housing in Neftegorsk. |
| 1996 | Sulawesi, Indonesia | ~7.9 | 9 | yes | Localized tsunami inundated the northern Sulawesi coast. |
| 1998 | Aitape, Papua New Guinea | ~7.1 | ~2,183 | yes | Tsunami generated by an earthquake and submarine landslide; hundreds of deaths in Sandaun Province. |
| 1999 | Izmit, Turkey | ~7.6 | ~17,000 | no | North Anatolian Fault earthquake; extensive urban collapse around Izmit and Adapazarı. |
| 2001 | Gujarat, India | ~7.6 | ~20,000 | no | Bhuj earthquake; many deaths from collapsed masonry housing and industrial facilities. |
| 2003 | Bam, Iran | ~6.6 | ~26,000-31,000 | no | Historic mud-brick city destroyed by a moderate-depth earthquake. |
| 2005 | Kashmir, Pakistan / northern India | ~7.6 | ~80,000-86,000 | no | Kashmir earthquake; most deaths from building collapse in poor construction. |
| 2006 | Yogyakarta, Indonesia | ~6.3 | 5,749 | no | Moderate inland earthquake caused severe damage to schools and housing. |
| 2007 | Pisco, Peru | ~8.0 | ~500-600 | yes | Southern Peru megathrust earthquake generated a Pacific tsunami and severe coastal damage. |
| 2009 | Samoa Islands | ~8.1 | 192 | yes | Tonga trench earthquake generated a trans-Pacific tsunami. |
| 2010 | Mentawai Islands, Indonesia | ~7.8 | ~435 | yes | Shallow subduction earthquake produced a deadly tsunami that struck nearby villages. |
| 2010 | Maule, Chile | ~8.8 | ~500 | yes | Great Maule earthquake; tsunami affected Chile, Peru, Hawaii, and Japan. |
| 2011 | Van, Turkey | ~7.1 | ~600 | no | Eastern Turkey earthquake struck an area with limited modern seismic preparedness. |
| 2013 | Balochistan, Pakistan | ~7.7 | ~825 | no | Earthquake in a remote, sparsely monitored region of southwest Pakistan. |
| 2014 | Yunnan, China | ~6.1 | ~700-729 | no | Ludian earthquake; landslides and collapsing buildings caused most deaths. |
| 2016 | Manabí, Ecuador | ~7.8 | ~676 | yes | Coastal Ecuador earthquake generated a modest tsunami and severe building damage. |
| 2018 | Palu, Indonesia | ~7.5 | ~4,300 | yes | Strike-slip earthquake triggered a fast-moving tsunami complicated by coastal landslides. |
| 2021 | Nippes, Haiti | ~7.2 | ~2,248 | no | Shallow earthquake struck a region already vulnerable from the 2010 disaster. |
| 2024 | Noto Peninsula, Japan | ~7.6 | 462 | no | Shallow crustal earthquake; severe shaking, fires, and landslides caused most deaths. |

## Volcano supplement: 50 additional volcanoes

| Name | Country | Type | Last eruption | VEI | Notes |
|---|---|---|---|---:|---|
| Mount Toba | Indonesia | Caldera | ~74,000 years ago | 8 | Largest known explosive eruption of the past several million years; Youngest Toba Tuff. |
| Taupo Volcano | New Zealand | Caldera | 232 CE | 7 | Oruanui and later Hatepe eruptions; one of the largest Holocene eruptions. |
| Mount Samalas | Indonesia | Stratovolcano/caldera | 1257 CE | 7 | Lombok eruption; one of the largest eruptions of the past millennium. |
| Baekdu/Paektu | China / North Korea | Stratovolcano/caldera | 946 CE | 7 | Millennium eruption; ash found across East Asia and Japan. |
| Cerro Blanco | Argentina | Caldera | ~2,300 BCE | 7 | Major Pleistocene-Holocene boundary caldera eruption in the Central Andes. |
| Mount Huaynaputina | Peru | Stratovolcano | 1600 | 6 | 1600 eruption caused global cooling and crop failures. |
| Billy Mitchell | Papua New Guinea | Caldera | 1580 CE | 6 | One of the largest Holocene eruptions in Papua New Guinea. |
| Long Island | Papua New Guinea | Caldera complex | 1993 CE | 6 max | 1660 ± 20-year Tibito eruption was VEI 6; minor eruptions continued into the 20th century. |
| Novarupta | United States (Alaska) | Pyroclastic cone | 1912 | 6 | Largest eruption of the 20th century; formed the Valley of Ten Thousand Smokes. |
| El Chichón | Mexico | Stratovolcano | 1982 | 5 | Sulfur-rich eruption caused global stratospheric aerosol effects. |
| Ksudach | Russia | Stratovolcano/caldera | 1907 | 5 | Kamchatka eruption produced widespread tephra. |
| Kharimkotan | Russia | Stratovolcano | 1933 | 5 | Kuril Islands eruption; island largely depopulated afterward. |
| Askja | Iceland | Caldera/fissure | 1961 | 5 max | 1875 VEI 5 eruption; part of the Icelandic fissure-caldera system. |
| Katla | Iceland | Subglacial stratovolcano | 1918 | 5 max | Recurrent jökulhlaups; 1721 eruption was VEI 5. |
| Hekla | Iceland | Stratovolcano | 2000 | 5 max | Frequently active Icelandic volcano; medieval eruptions reached VEI 5. |
| Öræfajökull | Iceland | Stratovolcano | 1727 | 6 max | 1362 eruption is Iceland's largest historical eruption. |
| Grímsvötn | Iceland | Caldera/lava field | 2011 | 6 max | 1783 Laki fissure eruption was VEI 6 and caused famine. |
| Mount Agung | Indonesia | Stratovolcano | 2019 | 5 max | 1963 VEI 5 eruption killed thousands and altered Bali's landscape. |
| Galunggung | Indonesia | Stratovolcano | 1982 | 5 max | 1822 VEI 5 eruption; modern 1982 eruption disrupted aviation. |
| Bezymianny | Russia | Stratovolcano | 2025 | 5 max | 1955-1956 eruption was VEI 5; frequent dome growth and collapses since. |
| Shiveluch | Russia | Stratovolcano | 2026 (ongoing) | 5 max | Long-running Kamchatka eruption with major dome collapses and ash plumes. |
| Quizapú | Chile | Stratovolcano | 1932 | 5 | Quizapú eruption produced extensive pyroclastic-flow deposits. |
| Furnas | Portugal | Caldera | 1630 | 5 | Azores caldera system; major historical explosive eruption. |
| Cosigüina | Nicaragua | Caldera | 1835 | 5 | Major Central American eruption; caldera partly filled by a new cone. |
| Mount Tarawera | New Zealand | Volcanic rift | 1886 | 5 | Eruption destroyed the Pink and White Terraces and killed about 120 people. |
| Mount Tarumae | Japan | Caldera | 1981 | 5 max | Major Ta-d/Tephra-producing eruptions; recent activity was minor ash emission. |
| Komagatake | Japan | Stratovolcano | 2000 | 5 max | 1640 eruption was major; modern eruptions have been much smaller. |
| Mount Pelée | France (Martinique) | Stratovolcano | 1932 | 4 | 1902 eruption destroyed Saint-Pierre and killed about 29,000 people. |
| Soufrière Hills | United Kingdom (Montserrat) | Stratovolcano/dome complex | 2013 | 3 | 1995-2013 eruption buried Plymouth and generated repeated pyroclastic flows. |
| La Soufrière | Saint Vincent and the Grenadines | Stratovolcano | 2021 | 4 | 2020-2021 eruption produced ash plumes, pyroclastic flows, and lahars. |
| Nevado del Ruiz | Colombia | Stratovolcano | 2026 (ongoing) | 4 max | 1985 VEI 3 lahar destroyed Armero; current unrest has included intermittent ash emissions. |
| Parícutin | Mexico | Cinder cone | 1952 | 3 | Classic 1943-1952 eruption that grew from a cornfield. |
| Popocatépetl | Mexico | Stratovolcano | 2026 (ongoing) | 4 max | Current episode began in 2005; mostly VEI 1-2 activity with occasional larger explosions. |
| Tungurahua | Ecuador | Stratovolcano | 2016 | 5 max | Frequent explosive episodes; recent activity included ash plumes and pyroclastic flows. |
| Sangay | Ecuador | Stratovolcano | 2025-2026 (ongoing) | 3 | Near-continuous Strombolian activity and ash emissions. |
| Chaitén | Chile | Caldera | 2017 | 4 | 2008 eruption created a new lava dome after centuries of dormancy. |
| Calbuco | Chile | Stratovolcano | 2015 | 4 | 2015 eruption produced high ash plumes and widespread ashfall. |
| Cumbre Vieja | Spain | Fissure complex | 2021 | 3 | La Palma eruption destroyed buildings and produced extensive lava flows. |
| Nyiragongo | Democratic Republic of the Congo | Stratovolcano | 2021-2023 | 3 max | Persistent lava lake; 2002 and 2021 lava flows threatened Goma. |
| Nyamulagira | Democratic Republic of the Congo | Shield volcano | 2025-2026 (ongoing) | 1 | Africa's most active volcano; frequent effusive eruptions. |
| Erta Ale | Ethiopia | Shield volcano | 2025-2026 (ongoing) | 1 | Persistent lava lake in the Afar Depression. |
| Mount Cameroon | Cameroon | Stratovolcano | 2000 | 2 | West Africa's most historically active volcano; produced lava flows and ash. |
| Piton de la Fournaise | France (Réunion) | Shield volcano | 2024 | 2 | One of the world's most active shield volcanoes; frequent effusive eruptions. |
| Hunga Tonga-Hunga Ha'apai | Tonga | Submarine/surtseyan caldera | 2022 | 5-6 | January 2022 eruption generated atmospheric shock waves, a Pacific-wide tsunami, and global aerosol effects. |
| Puyehue-Cordón Caulle | Chile | Volcanic complex | 2012 | 5 | 2011 eruption produced an ash plume that affected southern South America and aviation. |
| Mount Hudson | Chile | Stratovolcano | 2011 | 5 max | 1991 VEI 5 eruption generated large pyroclastic flows and ashfall. |
| Semeru | Indonesia | Stratovolcano | 2026 (ongoing) | 4 | Java's highest volcano; recurrent pyroclastic flows and lahars. |
| Sinabung | Indonesia | Stratovolcano | 2026 (ongoing) | 4 max | Reawakened in 2010 after centuries of dormancy; recurrent dome growth and pyroclastic flows. |
| Lewotobi | Indonesia | Stratovolcano | 2025-2026 | 4 | Laki-laki crater produced major 2024 eruptions with fatalities and evacuations. |
| Ruang | Indonesia | Stratovolcano | 2024 | 4 | April 2024 eruption triggered evacuations and ashfall across the Sangihe Islands. |

## Flood, landslide, tsunami, and drought supplement: 30 additional events

| Year | Event | Location | Hazard type | Deaths | Notes |
|---|---|---|---|---:|---|
| 1883 | Krakatoa eruption and tsunami | Indonesia | Tsunami | ~36,000 | Eruption collapsed part of the island and generated tsunamis across the Indian Ocean and South China Sea. |
| 1896 | Meiji Sanriku tsunami | Japan | Tsunami | ~27,000 | Earthquake-generated tsunami struck the Sanriku coast within minutes. |
| 1931 | China floods | Yangtze and Huai River basins, China | Flood | ~400,000 | One of history's deadliest floods; dikes failed during extreme monsoon rainfall. |
| 1958 | Lituya Bay megatsunami | Alaska, USA | Landslide-generated tsunami | 2 | Rockslide into a fjord produced a ~524 m wave runup; few casualties because the area was remote. |
| 1963 | Vajont Dam overtopping | Italy | Landslide/flood wave | ~2,000 | A massive landslide displaced the reservoir and overtopped the dam, killing residents downstream. |
| 1963 | Huascarán avalanche | Peru | Landslide/avalanche | ~4,000-7,000 | Earthquake-triggered ice-rock avalanche buried towns in the Ancash region. |
| 1970 | Bhola cyclone storm surge | East Pakistan (now Bangladesh) | Storm surge/flood | ~300,000-500,000 | Category 3 cyclone drove a storm surge into the Ganges-Brahmaputra delta; one of history's deadliest natural disasters. |
| 1972-1974 | Sahel drought | Sahel, Africa | Drought | Tens of thousands estimated | Multi-year rainfall failure caused famine and displaced millions; mortality estimates vary widely. |
| 1975 | Banqiao Dam failure | Henan, China | Flood/dam failure | ~171,000-230,000 | Typhoon rainfall plus cascading dam failures produced an extreme flood wave. |
| 1983-1985 | Ethiopian famine drought | Ethiopia | Drought/famine | ~400,000-1,000,000 | Drought combined with war and policy failures; estimates vary by source and accounting method. |
| 1985 | Nevado del Ruiz lahars | Colombia | Volcanic mudflow/lahar | ~23,000 | Eruption melted snow and ice; lahars buried Armero and other towns. |
| 1991 | Bangladesh cyclone storm surge | Chittagong and Cox's Bazar coast, Bangladesh | Storm surge/flood | ~139,000 | Severe cyclone drove a high storm surge into low-lying coastal districts. |
| 1998 | Papua New Guinea tsunami | Aitape, Papua New Guinea | Tsunami | ~2,200 | Submarine landslide near the earthquake epicenter generated a local tsunami. |
| 1999 | Vargas mudslides | Vargas state, Venezuela | Landslide/debris flow | ~10,000-30,000 | Intense rain triggered debris flows that buried coastal communities; estimates vary. |
| 2000 | Mozambique floods | Mozambique | Flood | ~800 | Cyclone Eline and tropical rainfall caused widespread flooding and disease. |
| 2004 | Indian Ocean tsunami | Indian Ocean rim | Tsunami | ~227,000 | Sumatra-Andaman megathrust earthquake generated the deadliest tsunami in modern records. |
| 2007 | Cyclone Sidr | Bangladesh | Storm surge/flood | ~3,500 | Category 4 cyclone drove a storm surge into low-lying coastal districts. |
| 2008 | Cyclone Nargis | Myanmar | Storm surge/flood | ~138,000 | Cyclone-driven surge inundated the Irrawaddy Delta; response was severely constrained. |
| 2010 | Pakistan floods | Indus River basin, Pakistan | Flood | ~1,700-2,000 | Monsoon floods inundated roughly one-fifth of Pakistan; disease and displacement caused many indirect deaths. |
| 2011 | Thailand floods | Central Thailand | Flood | ~800 | Record monsoon flooding inundated industrial zones and displaced hundreds of thousands. |
| 2011 | Tohoku tsunami | Japan | Tsunami | ~18,000 | Earthquake-generated tsunami caused most deaths and the Fukushima nuclear accident. |
| 2011-2012 | Horn of Africa drought | Somalia, Kenya, Ethiopia, Djibouti | Drought/famine | ~260,000 | Failed rainy seasons caused famine; UN estimates attributed about 260,000 deaths to the crisis. |
| 2013 | Uttarakhand floods and landslides | Uttarakhand, India | Flood/landslide | ~5,700-6,000 | Cloudburst and glacial-lake outburst triggered floods and debris flows in steep terrain. |
| 2017 | Sierra Leone mudslide | Freetown, Sierra Leone | Landslide/debris flow | ~1,141 | Heavy rain caused a mudslide through an informal settlement on a steep hillside. |
| 2018 | Kerala floods and mudslides | Kerala, India | Flood/landslide | ~400-483 | Extreme monsoon rainfall caused floods, landslides, and widespread infrastructure damage. |
| 2019 | Cyclone Idai | Mozambique, Zimbabwe, Malawi | Storm surge/flood | ~1,300-1,500 | Cyclone and subsequent flooding affected millions; Beira was severely damaged. |
| 2021 | European flash floods | Germany, Belgium, Luxembourg, and neighboring areas | Flood | ~200-250 | Extreme rainfall produced rapid flash floods in river valleys and urban drainage systems. |
| 2022 | Pakistan floods | Sindh and Balochistan, Pakistan | Flood | ~1,700 | Extreme monsoon rainfall submerged large areas; damage estimates exceeded earlier flood events. |
| 2023 | Derna dam failures | Derna, Libya | Flood/dam failure | ~11,000-13,000 | Storm Daniel caused two dams to fail; flood waves destroyed much of Derna. |
| 2024 | Valencia floods | Valencia region, Spain | Flood | ~200+ | Extreme rainfall caused flash floods in towns and transportation corridors. |

## Interpretation and use notes

### Earthquake table

The earthquake supplement is intentionally not limited to the largest magnitudes. A magnitude 9 event in a remote trench can have few direct deaths, while a magnitude 6-7 event beneath a dense city, vulnerable housing stock, or saturated slopes can be far more destructive. For that reason, the table mixes megathrust events, intraplate earthquakes, volcanic/tectonic transitions, and moderate shocks with extreme casualty counts.

Magnitude values are reported approximately because catalogs use different magnitude types and, for pre-instrumental events, estimates are model-dependent. Moment magnitude is preferred for modern large events, but surface-wave and intensity-derived magnitudes remain common in older records. A later JSONL conversion should preserve magnitude type, depth, focal mechanism, and the source catalog when available; otherwise important distinctions will be lost.

The tsunami column is deliberately simple. `yes` means a tsunami was documented or strongly inferred, even if it caused few deaths. `no` generally means shaking, landslides, fires, or building collapse dominated the losses. Several entries, especially in Indonesia, Japan, and the eastern Mediterranean, illustrate why tsunami generation cannot be predicted from magnitude alone: shallow thrust events near trenches and steep coastal bathymetry are especially dangerous, while some large strike-slip earthquakes produce little tsunami.

### Volcano table

The volcano supplement emphasizes both explosive size and societal impact. The VEI column is best understood as the maximum documented VEI for the volcano or named system, not necessarily the VEI of the latest minor eruption. For example, Katla and Askja have VEI 5 maxima in the historical record but their most recent activity was much smaller. Conversely, Hunga Tonga-Hunga Ha'apai is included because the 2022 eruption was a modern benchmark for coupled volcanic, atmospheric, and tsunami hazards even though its VEI assignment remains debated.

Volcano entries should not be interpreted as a hazard forecast. VEI describes explosivity, not inundation area, lava-flow reach, lahar risk, or population exposure. Stratovolcanoes with ice caps, such as Nevado del Ruiz, can produce deadly lahars even when the eruption itself is moderate. Shield volcanoes such as Nyamulagira and Erta Ale may have low VEI values but recurrent lava flows, gas hazards, and infrastructure disruption. Caldera systems such as Long Island, Rabaul, and Hunga Tonga require separate fields for edifice, vent, eruption style, and caldera-collapse history.

### Flood, landslide, tsunami, and drought table

The third supplement records secondary and compound hazards rather than duplicating the primary trigger event. This is useful because the same earthquake can appear in the earthquake table while its lahar, landslide, or tsunami appears here. It also captures non-seismic hazards such as dam failures, storm surges, drought-driven famine, and rainfall-triggered debris flows.

Death tolls for droughts and multi-country cyclone events are especially sensitive to definitions: whether deaths are direct, excess mortality, famine-attributed, or missing varies by source. Cells therefore use ranges or phrases such as `Tens of thousands estimated` rather than false precision. For flood and landslide events, `deaths` may include people killed by secondary disease, drowning, debris impact, and collapse; the notes indicate the dominant mechanism.

### Recommended source hierarchy for the next pass

For earthquakes, the preferred verification order is USGS/NOAA significant-earthquake catalogs, ISC-GEM for instrumental magnitudes, national observatories for local magnitudes and casualty reports, and peer-reviewed post-event studies for older or contested events. For volcanoes, Smithsonian GVP should be primary, supplemented by national volcano observatories and journal literature for VEI reassessments. For floods, landslides, tsunamis, and droughts, ReliefWeb, EM-DAT, NOAA NCEI, national disaster agencies, and peer-reviewed disaster studies should be used together because no single catalog covers all hazard types consistently.

### Known limitations of this first pass

This file is a review-ready supplement, not a final verified database. Some recent volcanoes have continuing activity and their `last eruption` values may change with the next GVP update. Some VEI values for older eruptions remain approximate or disputed. Some casualty figures reflect official counts, while others include estimates of missing persons or indirect deaths. All such fields should carry provenance when converted to JSONL.

The selection is also intentionally curated rather than exhaustive. It favors events that are well documented, globally significant, or pedagogically useful for understanding hazard chains. A future pass could add more regional events, slow-onset hazards, volcanic gas events, subsidence, permafrost hazards, and compound-event sequences.

## Entry counts

| Supplement section | Entries |
|---|---:|
| Earthquakes | 50 |
| Volcanoes | 50 |
| Floods / landslides / tsunamis / droughts | 30 |
| **Total** | **130** |

## Conversion notes for a later JSONL pass

1. Preserve this table order initially, but assign stable IDs such as `eq_1700_cascadia`, `vol_toba`, and `haz_1931_china_floods`.
2. For earthquakes, store magnitude as text or a structured object because several entries have approximate or range-based magnitudes.
3. For volcanoes, preserve both `last_eruption` and `max_vei` semantics; do not collapse them into one misleading field.
4. For multi-hazard events, use a `hazard_type` controlled vocabulary such as `flood`, `landslide`, `debris_flow`, `tsunami`, `storm_surge`, `drought`, and `dam_failure`.
5. Mark casualty ranges explicitly, for example `~15,000-25,000`, rather than forcing false precision.
6. Re-check recent entries against the latest Smithsonian GVP update and national observatories before marking them `verified`.
