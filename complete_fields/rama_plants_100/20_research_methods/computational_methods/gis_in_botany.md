---
title: GIS in Botany
corpus_id: plants
domain: 20_research_methods
subdomain: computational_methods
topic: gis_in_botany
document_type: method
biological_scale: community
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/20_research_methods/computational_methods/gis_in_botany.md
---

Geographic Information Systems (GIS) in botany are computational tools for capturing, storing, analyzing, and displaying spatial data on plants — their distributions, habitats, diversity, and ecological relationships. GIS underpins plant geography, ecology, conservation, and agriculture by linking biological observations to spatial coordinates and environmental layers (see `species_distribution_modeling.md`, `remote_sensing_and_vegetation_monitoring.md`).

## Core GIS concepts

- **Spatial data**: point (occurrence records), line (ranges, rivers), polygon (habitats, protected areas), raster (satellite imagery, climate grids).
- **Attribute data**: non-spatial information linked to spatial features — species names, traits, collection dates.
- **Coordinate systems**: projections (WGS84, UTM) and datums — critical for accurate spatial analysis.
- **Spatial operations**: overlay, buffering, proximity, interpolation, zonal statistics.

## GIS data types for botany

- **Point data**: species occurrence records, herbarium specimens, survey plots.
- **Polygon data**: vegetation types, habitat patches, protected areas, land use.
- **Raster data**: satellite imagery, climate surfaces, soil maps, elevation (DEM).
- **Vector data**: range maps, rivers, roads, administrative boundaries.

## Key applications

### Plant distribution and biogeography

- Mapping species ranges from occurrence data — point maps, range polygons, density surfaces.
- Biogeographic analysis: centers of diversity, endemism, disjunctions, dispersal routes.
- Alpha and beta diversity mapping: species richness, turnover across landscapes.

### Ecology

- **Habitat modeling**: relating species occurrence to environmental variables — see `species_distribution_modeling.md`.
- **Landscape ecology**: fragmentation, connectivity, edge effects, habitat patches.
- **Vegetation mapping**: land cover classification from remote sensing.
- **Ecological niche analysis**: environmental space occupied by species.

### Conservation

- **Gap analysis**: identifying unprotected areas with high biodiversity.
- **Reserve design**: prioritizing areas for protection — Marxan, Zonation.
- **Threat assessment**: mapping threats (urbanization, agriculture, climate change) against species distributions.
- **Population viability**: spatially explicit population models.

### Agriculture and forestry

- **Precision agriculture**: variable-rate application, yield mapping, soil mapping.
- **Forest management**: inventory, harvest planning, fire risk mapping.
- **Crop distribution**: mapping cropping patterns, land use change.

## Common analyses

- **Overlay analysis**: combining multiple layers — e.g., species distribution + protected areas + threats.
- **Interpolation**: creating continuous surfaces from point data — climate, soil, species density.
- **Buffering**: defining zones around features — e.g., buffer around rare species habitat.
- **Zonal statistics**: summarizing raster values within polygons — e.g., mean NDVI within forest stands.
- **Distance analysis**: proximity to roads, rivers, urban areas — habitat connectivity.
- **Spatial statistics**: Moran's I, Getis-Ord — detecting spatial patterns and hotspots.

## Data sources

- **Occurrence data**: GBIF, herbarium databases, iNaturalist, field surveys.
- **Environmental layers**: WorldClim, CHELSA (climate), SoilGrids (soil), SRTM/ASTER (elevation), Copernicus land cover.
- **Protected areas**: WDPA (World Database on Protected Areas), national databases.
- **Administrative**: country, state/province boundaries.

## Software

- **Open-source**: QGIS (most popular), GRASS GIS, SAGA GIS, WhiteboxTools.
- **Commercial**: ArcGIS (ESRI) — industry standard.
- **R packages**: raster, terra, sf, sp — spatial analysis in R.
- **Python**: geopandas, rasterio, folium — scripting spatial analysis.
- **Web GIS**: ArcGIS Online, GeoServer, QGIS Server.

## Best practices

- **Data quality**: verify coordinates, check for errors, document sources.
- **Coordinate systems**: use appropriate projections; document transformations.
- **Scale**: choose appropriate resolution for the question — don't use 30 m data for species-level analysis.
- **Uncertainty**: acknowledge data limitations — sampling bias, temporal mismatch.
- **Reproducibility**: document workflows, save scripts/projects.

## Spatial data quality issues

Botanical GIS work is only as reliable as its occurrence data, which has known problems:

- **Coordinate uncertainty**: herbarium records often have vague locality descriptions ("near river", "5 miles north of town") georeferenced with errors of kilometers or more. The `uncertainty` field in Darwin Core standards should be recorded and propagated through analysis — a point with 10 km uncertainty should not be treated as precise.
- **Georeferencing errors**: systematic errors include swapped lat/long, datum mismatches (e.g., NAD27 vs. WGS84 producing ~100 m offsets), and country centroids assigned to imprecise records.
- **Temporal mismatch**: a specimen collected in 1900 may reflect a distribution that no longer exists — habitat loss, climate change, and land use change mean historical records describe past, not current, distributions.
- **Collector bias**: records cluster along roads, near research stations, and in accessible areas — creating spatially biased sampling that distorts distribution models if uncorrected.

## Choosing spatial resolution

Resolution choice fundamentally shapes what questions GIS can answer:

- **Occurrence-level analysis** (species distribution, endemism): point data at specimen resolution; resolution limited by georeferencing accuracy (~1 km typical for herbarium data).
- **Landscape ecology** (fragmentation, connectivity): requires raster data at 10–100 m; Landsat/Sentinel imagery appropriate.
- **Regional biodiversity assessment**: 1 km or coarser grids (e.g., WDPA, BIOPAMA) for national/global analyses.
- **Fine-scale habitat mapping**: drone or very-high-resolution satellite data (<1 m) for small reserves or rare species.

Mismatched resolution — e.g., modeling a micro-endemic species with 1 km climate grids — produces misleading results because the environmental variation that matters occurs at finer scales.

## Spatial statistics for botanical questions

Beyond simple mapping, spatial statistics test whether observed patterns could arise by chance:

- **Moran's I**: detects spatial autocorrelation in species richness or abundance — clustered distributions indicate environmental or dispersal processes.
- **Getis-Ord Gi***: identifies statistically significant hot spots and cold spots of diversity.
- **Ripley's K / pair correlation**: analyzes spatial point patterns — clustered, random, or regular distributions reveal ecological processes.
- **MaxEnt variable contribution**: permutation importance shows which environmental variables drive predictions — but correlated variables split importance arbitrarily.

## References

- Burrough, P.A., McDonnell, R.A., Lloyd, C.D. (2015). *Principles of Geographical Information Systems*, 3rd ed. Oxford University Press.
- DeLong, D.C. (1996). "A review of GPS-based archeology: from site survey to subsurface testing." *Journal of Archaeological Science* 23: 641–662 — conceptual.
- Franklin, J. (2010). *Mapping Species Distributions: Spatial Inference and Prediction*. Cambridge University Press.
- Hijmans, R.J. & van Etten, J. (2014). "Raster: geographic analysis and modeling with raster data." *R package* — software.
- Hijmans, R.J. et al. (2005). "Very high resolution interpolated climate surfaces for global land areas." *International Journal of Climatology* 25: 1965–1978 — climate layers.
