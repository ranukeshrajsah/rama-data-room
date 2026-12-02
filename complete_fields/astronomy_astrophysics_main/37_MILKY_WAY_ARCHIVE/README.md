---
title: "37_MILKY_WAY_ARCHIVE — Directory Index"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/37_MILKY_WAY_ARCHIVE/README.md
document_type: index
last_reviewed: 2026-11-30
---
# 37_MILKY_WAY_ARCHIVE — Directory Index

Research dossier archive on the Milky Way galaxy: morphology, structure,
kinematics, stellar populations, ISM, satellite system, and observational
methods. Planned scope: treatises on Galactic structure components,
spiral arms, bulge/bar, stellar halo, globular clusters, rotation curve,
Local Group context, Gaia data products, and survey archives.

## Files

| File | Description | Status |
|------|-------------|--------|
| `milky_way.md` | Comprehensive research dossier on the Milky Way — morphology (SBbc, ~100,000 ly), Sgr A*, bulge/bar, thin/thick disks, spiral arms, stellar & dark matter halos, clusters, ISM, star-forming regions, Local Bubble/LIC, solar motion, rotation curve, magnetic field, chemical evolution, satellites, Local Group, and observational methods/limitations. | DRAFT COMPLETE |
| `milky_way.csv` | Machine-readable catalog of 80 major Milky Way components: 8 structural entries (bulge, thin/thick disks, stellar + dark matter halos, nuclear star cluster, bar, Sgr A*), 8 spiral arm segments, 4 tidal/gas streams, 14 satellite galaxies (LMC, SMC, 12 dSph/ultra-faints incl. Sagittarius), 33 globular clusters (incl. ω Cen, 47 Tuc, Palomar 5, M54), and 13 major surveys. Columns: id,name,component_type,distance_kpc,coordinates,size_or_extent,metallicity,notes. Cluster distances/coordinates/[Fe/H]/half-light radii from Harris 1996 (2010 ed.) MW GC catalogue; distances for satellites/structure are approximate literature values and are flagged "≈"/"~" in notes. | DRAFT COMPLETE |






## Catalog conventions (milky_way.csv)

- `distance_kpc`: heliocentric distance for discrete objects; for
  extended components (disks, halos) it is 0 at the Sun or a range;
  for spiral arms it is the approximate heliocentric distance of the
  segment's representative location — arm distances are model-dependent.
- `coordinates`: Galactic longitude/latitude in degrees (l, b) where
  applicable; "n/a" for all-sky surveys.
- `metallicity`: [Fe/H] in solar units where meaningful; ranges use "~";
  "n/a" for surveys and non-stellar components.
- Unknown quantities are "n/a" rather than 0 per corpus standards.
- Component types used: bulge, thin_disk, thick_disk, stellar_halo,
  dark_matter_halo, nuclear_star_cluster, bar, nuclear_black_hole,
  spiral_arm, stellar_stream, gas_stream, dwarf_galaxy,
  dwarf_spheroidal, globular_cluster, survey.
