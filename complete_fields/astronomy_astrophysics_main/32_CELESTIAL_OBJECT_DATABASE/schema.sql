-- =====================================================================
-- CELESTIAL OBJECT DATABASE — RELATIONAL SCHEMA
-- Directory: 32_CELESTIAL_OBJECT_DATABASE
-- Standards: see 01_CORPUS_ARCHITECTURE/STANDARDS.md
-- ---------------------------------------------------------------------
-- Design goals:
--   * One canonical row per real astronomical object (celestial_objects).
--   * Alternate designations normalized into object_aliases.
--   * Per-parameter values with uncertainties, epochs, methods and
--     provenance in object_measurements (JSON-compatible with the CSV
--     data products in this directory, which store the headline value
--     inline plus an uncertainty_note).
--   * Bibliographic provenance in object_references; evidence labels
--     follow the STANDARDS.md section-4 vocabulary.
--   * Membership/hierarchy (binary systems, galaxy groups, cluster
--     membership) in object_links.
-- =====================================================================

PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------
-- 1. CORE OBJECT TABLE
--    Every numeric headline field may be NULL; NULL means "unknown /
--    not measured" and MUST NOT be back-filled with 0.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS celestial_objects (
    -- Identity ---------------------------------------------------------
    object_id              TEXT PRIMARY KEY,          -- e.g. SS-001, ST-012, DS-007, EX-003
    primary_designation    TEXT NOT NULL,             -- canonical name (IAU-style where applicable)
    object_type            TEXT NOT NULL CHECK (object_type IN (
        'star', 'white_dwarf', 'neutron_star', 'black_hole',
        'planet', 'moon', 'dwarf_planet', 'asteroid', 'comet', 'centaur', 'kbo', 'tno',
        'open_cluster', 'globular_cluster', 'stellar_association', 'galaxy',
        'galaxy_cluster', 'nebula', 'supernova_remnant', 'protostar', 'protoplanetary_disk',
        'supernova', 'kilonova', 'tde', 'frb', 'grb', 'gw_event', 'transient', 'other'
    )),
    classification         TEXT,                      -- free-text class (e.g. "M8V", "SB(s)b", "Ia")
    spectral_type          TEXT,                      -- stellar spectral type / subtype when applicable

    -- Coordinates (ICRS/J2000 preferred; epoch recorded) ----------------
    ra_deg                 REAL,
    dec_deg                REAL,
    coord_epoch            TEXT DEFAULT 'J2000',
    coord_source           TEXT,                      -- e.g. "Gaia DR3", "SIMBAD", "JPL Horizons"

    -- Distance ----------------------------------------------------------
    distance_value         REAL,
    distance_unit          TEXT,                      -- pc, kpc, Mpc, Gpc, AU, km, ly
    distance_method        TEXT,                      -- "parallax (Gaia DR3)", "Cepheid", "tip of RGB",
                                                       -- "standard siren", "orbital elements" ...

    -- Redshift (cosmological; dimensionless) ----------------------------
    redshift               REAL,

    -- Proper motion & radial velocity -----------------------------------
    pm_ra_masyr            REAL,                      -- mu_alpha* (includes cos(dec))
    pm_dec_masyr           REAL,                      -- mu_delta
    rv_kms                 REAL,                      -- heliocentric/barycentric radial velocity

    -- Photometry --------------------------------------------------------
    mag_v                  TEXT,                      -- apparent V mag; may be "varies a–b"
    abs_mag_v              TEXT,                      -- absolute V mag (may be "unknown")
    parallax_mas           REAL,

    -- Bulk physical parameters ------------------------------------------
    luminosity_lsun        REAL,                      -- bolometric or band as noted in uncertainty_note
    mass_value             REAL,
    mass_unit              TEXT,                      -- kg, Msun, Mearth, Mjup
    radius_value           REAL,
    radius_unit            TEXT,                      -- km, Rsun, Re, Rjup, pc, kpc, ly
    temperature_K          TEXT,                      -- effective/surface temp; "varies" allowed
    composition            TEXT,                      -- dominant constituents

    -- Evolution / activity ------------------------------------------------
    age_value              REAL,
    age_unit               TEXT,                      -- Gyr, Myr, yr
    rotation_period        TEXT,                      -- e.g. "0.9973 d", "tidally locked"
    magnetic_field         TEXT,

    -- Orbital elements (binaries, planets around hosts, Solar System) ----
    orbital_period         TEXT,                      -- may hold complex strings like "27.322 d"
    orbital_period_unit    TEXT,
    semi_major_axis        REAL,
    semi_major_axis_unit   TEXT,                      -- AU, km, R_sun, R_host
    eccentricity           REAL,
    inclination_deg        REAL,

    -- Environment ---------------------------------------------------------
    host_system            TEXT,                      -- host galaxy / star system / cluster

    -- Discovery -----------------------------------------------------------
    discovery_date         TEXT,                      -- ISO date or "prehistory"/approx
    discovery_method       TEXT,                      -- imaging, spectroscopy, GW trigger, serendipity ...
    discoverer             TEXT,

    -- Instrumentation / missions -------------------------------------------
    instruments            TEXT,                      -- semicolon-separated key instruments

    -- Provenance / quality -------------------------------------------------
    evidence_label         TEXT NOT NULL CHECK (evidence_label IN (
        'DIRECTLY OBSERVED','OBSERVATIONALLY INFERRED','EXPERIMENTALLY ESTABLISHED',
        'THEORETICALLY DERIVED','MULTI-OBSERVATION SUPPORTED',
        'STRONGLY SUPPORTED INCOMPLETE','PRELIMINARY','CONTESTED','SPECULATIVE','UNKNOWN'
    )),
    uncertainty_note       TEXT,                      -- ranges, model dependence, conflicting values
    last_verified          TEXT,                      -- YYYY-MM-DD
    source_catalogues      TEXT,                      -- SIMBAD; Gaia DR3; JPL Horizons; NED; GWTC; CHIME/FRB; etc.
    notes                  TEXT,

    created_at             TEXT DEFAULT (datetime('now')),
    version                REAL DEFAULT 0.1
);

CREATE INDEX IF NOT EXISTS idx_objects_type   ON celestial_objects(object_type);
CREATE INDEX IF NOT EXISTS idx_objects_design ON celestial_objects(primary_designation);
CREATE INDEX IF NOT EXISTS idx_objects_host   ON celestial_objects(host_system);

-- ---------------------------------------------------------------------
-- 2. ALTERNATE DESIGNATIONS
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS object_aliases (
    object_id        TEXT NOT NULL REFERENCES celestial_objects(object_id) ON DELETE CASCADE,
    alias            TEXT NOT NULL,
    alias_type       TEXT,          -- Messier, NGC, HIP, Gaia, 2MASS, SDSS, FRB name, GW name, common name ...
    source_catalogue TEXT,
    PRIMARY KEY (object_id, alias, alias_type)
);
CREATE INDEX IF NOT EXISTS idx_aliases_alias ON object_aliases(alias);

-- ---------------------------------------------------------------------
-- 3. PARAMETER-LEVEL MEASUREMENTS WITH PROVENANCE
--    Stores individual measured/inferred quantities so that headline
--    CSV values can be cross-checked and uncertainties preserved.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS object_measurements (
    measurement_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    object_id        TEXT NOT NULL REFERENCES celestial_objects(object_id) ON DELETE CASCADE,
    parameter        TEXT NOT NULL,        -- e.g. "mass", "distance", "period", "Teff"
    value            REAL,
    unit             TEXT,
    uncertainty      TEXT,                -- e.g. "+/- 0.02", "0.05-0.10", "stat+sys"
    epoch_or_date    TEXT,
    method           TEXT,                -- e.g. "trigonometric parallax", "asteroseismology", "GW standard siren"
    measured         INTEGER DEFAULT 1,   -- 1=measured, 0=inferred/model-dependent
    reference_id     TEXT,
    evidence_label   TEXT
);
CREATE INDEX IF NOT EXISTS idx_meas_obj ON object_measurements(object_id);

-- ---------------------------------------------------------------------
-- 4. BIBLIOGRAPHIC REFERENCES
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS object_references (
    reference_id  TEXT PRIMARY KEY,        -- e.g. REF-EHT2019, REF-GAIAEDR3
    citation      TEXT NOT NULL,
    ref_type      TEXT CHECK (ref_type IN (
        'book','review','original_paper','catalogue','mission_document',
        'discovery_paper','data_release','web_resource','preprint')
    ),
    url_or_doi    TEXT,
    verified      INTEGER DEFAULT 0,       -- 1 if citation was verified against a real source
    notes         TEXT
);

-- ---------------------------------------------------------------------
-- 5. OBJECT-TO-OBJECT LINKS (binaries, cluster membership, host galaxies)
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS object_links (
    link_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    object_id    TEXT NOT NULL REFERENCES celestial_objects(object_id) ON DELETE CASCADE,
    related_id   TEXT NOT NULL REFERENCES celestial_objects(object_id) ON DELETE CASCADE,
    relation     TEXT NOT NULL CHECK (relation IN (
        'binary','multiple','hierarchical_triple','host_galaxy','cluster_member',
        'group_member','subgroup','remnant_of','host_of','companion_to'
    )),
    parameters   TEXT,                     -- e.g. orbital period, separation
    notes        TEXT,
    UNIQUE (object_id, related_id, relation)
);

-- ---------------------------------------------------------------------
-- 6. EXAMPLE SEED ROWS (demonstrating schema; CSVs hold the full data)
-- ---------------------------------------------------------------------
INSERT OR IGNORE INTO celestial_objects (
    object_id, primary_designation, object_type, classification, spectral_type,
    ra_deg, dec_deg, distance_value, distance_unit, distance_method,
    pm_ra_masyr, pm_dec_masyr, rv_kms, mag_v, abs_mag_v, parallax_mas,
    luminosity_lsun, mass_value, mass_unit, radius_value, radius_unit,
    temperature_K, age_value, age_unit, discovery_date, discovery_method,
    discoverer, instruments, evidence_label, source_catalogues
) VALUES (
    'ST-001','Sirius','star','A1V main-sequence (binary with Sirius B)','A1V',
    101.2872,-16.7161,2.637,'pc','parallax (Gaia DR3)',
    -546.01,-1223.11,-5.50,'-1.46','1.42',379.21,
    25.4,2.063,'Msun',1.711,'Rsun',
    '9940',0.24,'Gyr','prehistory','naked-eye','n/a',
    'Hipparcos; Gaia DR3; HST; CHARA',
    'MULTI-OBSERVATION SUPPORTED',
    'SIMBAD; Gaia DR3; Bond et al. 2017'
);

INSERT OR IGNORE INTO object_aliases VALUES
    ('ST-001','Sirius A','common name','SIMBAD'),
    ('ST-001','Alpha Canis Majoris','Bayer designation','SIMBAD'),
    ('ST-001','HR 2491','Henry Draper','SIMBAD'),
    ('ST-001','HD 48915','Henry Draper','SIMBAD');
