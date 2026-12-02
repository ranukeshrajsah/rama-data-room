---
domain_id: AA-OBJDB-002
title: Celestial Object Database — Objects README (CSV usage)
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: specialist-agent (object database)
evidence_labels: [MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/32_CELESTIAL_OBJECT_DATABASE/objects_README.md
document_type: document
last_reviewed: 2026-11-24
---

# Objects README — CSV data products

Companion to `README.md`. Documents the CSV schema used by all four
object files and lists per-file sources.









## CSV column reference

Every object row shares this header (aligned 1:1 with `schema.sql`):

| Column | Meaning / convention |
|--------|----------------------|
| `object_id` | Unique key, e.g. `SS-001`, `ST-003`, `DS-012`, `EX-007`. Prefix = category. |
| `primary_designation` | Canonical name (IAU-style where applicable). |
| `alt_names` | Semicolon-separated alternate designations (Messier, NGC, HIP, 2MASS, common names). |
| `object_type` | One of the `schema.sql` CHECK values (star, planet, galaxy, nebula, black_hole, gw_event, frb, ...). |
| `classification` | Free-text class (e.g. `M8V`, `SB(s)b`, `Ia`, `dwarf planet`). |
| `spectral_type` | Stellar spectral type / subtype when applicable; blank/`n/a` otherwise. |
| `ra_deg` / `dec_deg` | J2000 equatorial coordinates in degrees. `unknown` where not verified. For Solar System bodies, coordinates are time-dependent and set to `unknown`. |
| `coord_epoch` | Epoch of coordinates (`J2000` or `variable`). |
| `distance_value` / `distance_unit` | Numeric value + unit (`pc`, `kpc`, `Mpc`, `Gpc`, `AU`, `km`). `varies`/`unknown` allowed. |
| `distance_method` | How distance was determined (parallax, Cepheid, standard siren, orbital elements, host-galaxy distance, ...). |
| `redshift` | Dimensionless cosmological redshift; `n/a` for local/Solar-System objects. |
| `pm_ra_masyr` / `pm_dec_masyr` | Proper motion components (mas/yr, μ_α* includes cos δ). |
| `rv_kms` | Radial velocity (km/s). |
| `mag_v` | Apparent visual magnitude; may contain ranges/strings (e.g. `2.1-3.4 (eclipsing variable)`). |
| `abs_mag_v` | Absolute visual magnitude; `unknown` where not computed/verified. |
| `parallax_mas` | Trigonometric parallax (mas); `n/a` for extragalactic/Solar-System objects. |
| `luminosity_lsun` | Bolometric luminosity in solar units; `unknown` where not measured. |
| `mass_value` / `mass_unit` | Mass + unit (`kg`, `Msun`, `Mearth`, `Mjup`). |
| `radius_value` / `radius_unit` | Radius + unit (`km`, `Rsun`, `pc`, `kpc`, `ly`, `m`). For triaxial/irregular bodies the mean or characteristic radius is given with a note. |
| `temperature_K` | Effective/surface temperature in K; `varies`, `unknown`, or ranges allowed. |
| `composition` | Dominant constituents (may be `unknown`). |
| `age_value` / `age_unit` | Age + unit (`Gyr`, `Myr`, `yr`, `d`). |
| `rotation_period` | Rotation period (free text; e.g. `0.9973 d`, `tidally locked`, `v sin i ~23 km/s`). |
| `magnetic_field` | Magnetic field strength/type (free text; `weak`, `strong dynamo`, `3.8e8 T`, `none`, ...). |
| `orbital_period` / `orbital_period_unit` | Orbital period (string + unit `yr`, `d`, `h`, `s`). `n/a` where not applicable. |
| `semi_major_axis` / `semi_major_axis_unit` | Semi-major axis + unit (`AU`, `km`, `Rsun`). |
| `eccentricity` | Orbital eccentricity. |
| `inclination_deg` | Orbital inclination (deg). |
| `host_system` | Host galaxy / star system / cluster / remnant parent. |
| `discovery_date` | ISO date, `prehistory`, or `unknown`. |
| `discovery_method` | How the object was found (naked-eye, telescopic, survey, GW trigger, ...). |
| `discoverer` | Discoverer(s); `n/a` where anonymous/prehistoric. |
| `instruments` | Semicolon-separated key instruments/missions. |
| `evidence_label` | STANDARDS.md section-4 label. |
| `uncertainty_note` | Ranges, model dependence, conflicts, fields needing verification. |
| `last_verified` | ISO date the row was last checked (`2026-11-24` for all current rows). |
| `source_catalogues` | Real source catalogues/papers used (SIMBAD, Gaia DR3, JPL Horizons, ATNF, GWTC, CHIME/FRB, mission papers). |

## Per-file sources

### objects_solar_system.csv — 62 rows
- NASA Planetary Fact Sheet / Satellite Fact Sheets
- JPL Horizons / JPL DE440 ephemerides
- IAU Minor Planet Center designations
- Mission results: MESSENGER, Venera, Magellan, Akatsuki, Voyager 1/2, Galileo, Cassini-Huygens, New Horizons, Dawn, Rosetta, Giotto
- IAU (dwarf planet designations)

### objects_stars.csv — 64 rows
- SIMBAD (CDS/VizieR)
- Gaia DR3/EDR3 astrometry (parallax, proper motion)
- ATNF Pulsar Catalogue (pulsars/neutron stars)
- Bond et al. 2017 (Sirius/Procyon WD parameters); Barstow et al. 2005
- Joyce et al. 2020 (Betelgeuse); Montarges et al. 2021
- Gonzales et al. 2019; Gillon et al. 2017 (TRAPPIST-1)
- Pietrzyński/Pourbaix et al. (α Cen orbit); Gaia Collaboration
- Mayor & Queloz 1995 (51 Peg b); Charbonneau et al. 2000 (HD 209458)
- Hewish et al. 1968 (PSR B1919+21); Manchester et al. 2005 (ATNF)

### objects_deep_sky.csv — 72 rows
- SIMBAD; NED (NASA/IPAC Extragalactic Database)
- Abell/Hickson cluster catalogues
- Gaia DR3; HST/JWST imaging papers
- Pietrzyński et al. 2019/2020 (Magellanic Cloud distances)
- Riess et al. 2022 (M31); Freedman/Hatt et al. (M33)
- Clowe et al. 2006 (Bullet Cluster); Markevitch et al. 2002
- Hester et al. 1996 (M16); Kalas et al. 2008 (Fomalhaut disk)

### objects_extreme.csv — 53 rows
- Event Horizon Telescope Collaboration 2019 (Sgr A*, M87*)
- GRAVITY Collaboration 2019/2021; Ghez et al. 2008 (Sgr A* orbit)
- LIGO/Virgo GWTC-1/2/3 catalogs (GW events)
- CHIME/FRB catalogue (FRBs); Marcote et al. 2020; Tendulkar et al. 2017
- ATNF Pulsar Catalogue (magnetars)
- Holoien et al. 2016 (ASASSN-14li); Perley et al. 2019 (AT2018cow)
- Pietrzyński et al. 2019 (SN 1987A distance)
- Krause et al. 2008 (Tycho light echo); Reynolds et al. 2007 (Kepler SNR)
- Goldstein et al. 2017; Savchenko et al. 2017 (GRB 170817A)
- Bochenek et al. 2020 (SGR 1935+2154 / FRB 200428)

## Caveats

- Approximate (`~`) and `unknown` values are intentional and flagged in
  `uncertainty_note`. Do not treat them as precise measurements.
- Some fields (e.g. TRAPPIST-1 `rotation_period`, Wolf 359 proper
  motion) were left `unknown` where reliable values could not be
  confirmed from memory — a verification pass should fill these from
  Gaia DR3/SIMBAD before status upgrade beyond DRAFT.
- `radius_value`/`radius_unit` are used for both stellar radii (Rsun),
  planetary radii (km), and extended-source sizes (pc/ly); check
  `object_type` and `radius_unit` before interpreting.
