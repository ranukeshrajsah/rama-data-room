---
domain_id: AA-OBJDB-001
title: Celestial Object Database — Directory README
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: specialist-agent (object database)
evidence_labels: [MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/32_CELESTIAL_OBJECT_DATABASE/README.md
document_type: index
last_reviewed: 2026-11-24
---

# 32_CELESTIAL_OBJECT_DATABASE

Structured celestial object database for the Astronomy & Astrophysics
Master Corpus. All parameters are real measured/published values drawn
from standard catalogues; unknown or unmeasured quantities are written
as `unknown` and never fabricated.







## Files

| File | Description | Status |
|------|-------------|--------|
| `schema.sql` | Relational schema (SQLite-flavoured SQL) for the standard object schema: identity, designation, alt names, classification, coordinates, distance+method, redshift, proper motion, radial velocity, magnitudes, luminosity, mass, radius, temperature, composition, spectral type, age, rotation, magnetic field, orbital parameters, host system, discovery metadata, instruments, evidence label, uncertainty note, last-verified date. Includes `object_aliases`, `object_measurements` (per-parameter values with uncertainties/provenance), `object_references`, `object_links`. | DRAFT COMPLETE |
| `objects_solar_system.csv` | 62 Solar System objects: Sun, 8 planets, Moon, major moons (Io, Europa, Ganymede, Callisto, Titan, Enceladus, Triton, Rhea, Iapetus, Dione, Tethys, Hyperion, Oberon, Ariel, Umbriel, Phoebe, Amalthea, Phobos, Deimos, Charon), Pluto + Charon, Eris, Haumea, Makemake, Ceres, Vesta, Pallas, Psyche, Halley, 67P, 'Oumuamua, Borisov, Mimas, Miranda, Gonggong, Orcus, Quaoar, Sedna, Varuna, Chariklo, Hygiea, Juno, Eros, Itokawa, Bennu, Ryugu, Lutetia, Kleopatra, Hale-Bopp, NEOWISE, Hyakutake, Tempel 1. | DRAFT COMPLETE |
| `objects_stars.csv` | 64 stars: Sirius A/B, Vega, Rigel, Betelgeuse, Polaris, Arcturus, Aldebaran, Antares, Altair, Fomalhaut, Pollux, Capella, Algol, α Cen A/B, Proxima, τ Cet, Eps Eri, Barnard's, Kapteyn's, Wolf 359, TRAPPIST-1, Procyon A/B, 40 Eri B, Mira, 51 Peg, HD 209458, 55 Cnc A, Crab pulsar, Vela pulsar, PSR B1919+21, Geminga, plus 30 added 2026-11-24: Ross 128, Wolf 1061, Gliese 581, HD 10180, Kepler-186/452/90, HD 189733, HD 40307, 16 Cyg B, LHS 1140, Lalande 21185, ε Ind A, HD 140283, η Car, ρ Cas, Deneb, μ Cep, VY CMa, PSR J0437-4715, PSR B1937+21, PSR B1257+12, SS Cyg, U Gem, K2-18, Gliese 667C, HD 219134, 61 Cyg A, Gliese 876, HD 69830. | DRAFT COMPLETE |
| `objects_deep_sky.csv` | 72 nebulae/galaxies/clusters: Orion, Crab, Ring, M31, M33, LMC, SMC, Virgo/Coma/Bullet clusters, M104, M51, Cat's Eye, Horsehead, M16, Helix, M27, M8, M20, Rosette, Omega Cen, 47 Tuc, Pleiades, Hyades, Centaurus A, M87, Antennae, Cartwheel, Stephan's Quintet, Tarantula, Carina, NGC 3603, Double Cluster, M82, M83, NGC 1365, R136, Arches, Sgr dSph, M97, M76, NGC 7027, plus 30 added 2026-11-24: M3, M5, M6, M7, M13, M15, M22, M35, M44, M63, M64, M65, M66, M71, M74, M77, M80, M81, M84, M86, M88, M89, M90, M92, M93, NGC 253, NGC 4565, NGC 4631, NGC 7023, NGC 7000. | DRAFT COMPLETE |
| `objects_extreme.csv` | 53 extreme/transient objects: Sgr A*, M87*, Cygnus X-1, GW170817, AT2017gfo, GRB 170817A, FRB 121102, FRB 180916, FRB 20200120E, ASASSN-14li, SN 1987A, SN 1572, SN 1054, SN 1604, GRB 080319B, GRB 221009A, GW150914, GW190521, SGR 1935+2154, PSR J1745-2900, SN 2011fe, SN 2014J, AT2018cow, plus 30 added 2026-11-24: Vela X-1, Her X-1, SS 433, Cyg X-3, SN 1006, Cas A, PSR B1509-58, PSR J1713+0747, PSR B0540-69, GRS 1915+105, SGR 1806-20, 1E 2259+586, Swift J1644+57, M82 X-1, HLX-1, GRB 090423, GRB 130427A, GRB 970228, GW170814, GW190814, GW170608, GW170104, ASASSN-15lh, SN 2016aps, AT2019dsg, FRB 190520B, PSR J1903+0327, XTE J1810-197, M31*, iPTF14hls. | DRAFT COMPLETE |
| `objects_README.md` | Detailed usage guide for the CSV files and schema. | DRAFT COMPLETE |

## Data policy

- All values are drawn from real published catalogues (see
  `source_catalogues` column): Gaia DR3/EDR3, SIMBAD, NED, JPL Horizons,
  NASA Planetary/Satellite Fact Sheets, ATNF Pulsar Catalogue, GWTC,
  CHIME/FRB catalogue, IAU designations.
- `unknown` means genuinely unmeasured or not verified — never a zero.
- `uncertainty_note` flags ranges, model dependence, conflicting
  values, and fields needing verification against the cited catalogue.
- `evidence_label` follows the STANDARDS.md section-4 vocabulary.
- `last_verified` is the date the row was checked against sources.
- Rows are keyed by `object_id` (SS-###, ST-###, DS-###, EX-###).

## Cross-references

- Schema companion: `../33_ASTRONOMICAL_CATALOGUES/` for catalogue
  documentation.
- Standards: `../01_CORPUS_ARCHITECTURE/STANDARDS.md`.
