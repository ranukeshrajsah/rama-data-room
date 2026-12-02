---
title: "30_COMPUTATIONAL_ASTROPHYSICS — Department Index"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/README.md
document_type: index
last_reviewed: 2026-11-30
---
# 30_COMPUTATIONAL_ASTROPHYSICS — Department Index

Computational astrophysics and its methodological foundations: numerical
simulation, inference, machine learning, data infrastructure, and
reproducibility. This department contains 17 treatises covering domains
506–522 of the Astronomy & Astrophysics Master Corpus.

## Treatise Index

| File | Domain | Title | Status | Words |
|------|--------|-------|--------|-------|
| `computational_astrophysics.md` | AA-30-506 | Computational Astrophysics | DRAFT COMPLETE | 4802 |
| `numerical_hydrodynamics.md` | AA-30-507 | Numerical Hydrodynamics | DRAFT COMPLETE | 4806 |
| `magnetohydrodynamic_simulations.md` | AA-30-508 | Magnetohydrodynamic Simulations | DRAFT COMPLETE | 4814 |
| `n_body_simulations.md` | AA-30-509 | N-Body Simulations | DRAFT COMPLETE | 4803 |
| `cosmological_simulations.md` | AA-30-510 | Cosmological Simulations | DRAFT COMPLETE | 4807 |
| `stellar_evolution_codes.md` | AA-30-511 | Stellar Evolution Codes | DRAFT COMPLETE | 4812 |
| `radiation_transport.md` | AA-30-512 | Radiation Transport | DRAFT COMPLETE | 4912 |
| `computational_relativity.md` | AA-30-513 | Computational Relativity | DRAFT COMPLETE | 4840 |
| `monte_carlo_methods.md` | AA-30-514 | Monte Carlo Methods | DRAFT COMPLETE | 4955 |
| `bayesian_astronomy.md` | AA-30-515 | Bayesian Astronomy | DRAFT COMPLETE | 4810 |
| `machine_learning_astronomy.md` | AA-30-516 | Machine Learning in Astronomy | DRAFT COMPLETE | 5007 |
| `deep_learning_for_astronomical_images.md` | AA-30-517 | Deep Learning for Astronomical Images | DRAFT COMPLETE | 5394 |
| `automated_source_detection.md` | AA-30-518 | Automated Source Detection | DRAFT COMPLETE | 4988 |
| `astronomical_data_pipelines.md` | AA-30-519 | Astronomical Data Pipelines | DRAFT COMPLETE | 5044 |
| `high_performance_computing.md` | AA-30-520 | High-Performance Computing | DRAFT COMPLETE | 4989 |
| `scientific_visualization.md` | AA-30-521 | Scientific Visualization | DRAFT COMPLETE | 5174 |
| `reproducible_computational_research.md` | AA-30-522 | Reproducible Computational Research | DRAFT COMPLETE | 5036 |

## Quick Reference: Codes and Methods by Domain

### Simulation codes
- **N-body / cosmology**: GADGET-4, AREPO, PKDGRAV3, SWIFT, ChaNGa, REBOUND, NBODY6/7
- **Hydrodynamics**: ATHENA++, AthenaK, FLASH, ENZO, RAMSES, PLUTO, GIZMO
- **MHD**: ATHENA++, AthenaK, PLUTO, ENZO+MHD, RAMSES, AREPO-MHD
- **Stellar evolution**: MESA, KEPLER, GENEC, STAREVOL, BEC, POSYDON
- **Numerical relativity**: Einstein Toolkit, SpEC, BAM, LazEv, HAD, GRChombo
- **Radiative transfer**: SKIRT, POLARIS, Hyperion, RADMC-3D, C²-Ray, THESAN

### Inference and ML
- **MCMC**: emcee, PyMC, Stan, NumPyro, zeus
- **Nested sampling**: dynesty, MultiNest, ultranest, nestle
- **GW inference**: LALInference, bilby
- **Cosmology**: Cobaya, MontePython
- **ML**: scikit-learn, XGBoost, LightGBM, PyTorch, TensorFlow
- **Photo-z**: TPZ, SkyNet, ANNz, EAZY, LePhare, BPZ

### Data and analysis
- **Astropy/photutils**: core Python astronomy library
- **yt**: simulation analysis and visualization
- **SExtractor/SEP**: source detection
- **TOPCAT/Glue**: interactive catalog visualization
- **ParaView/VisIt**: 3D scientific visualization
- **CASA**: radio interferometry
- **PypeIt**: spectroscopy reduction
- **LSST Science Pipelines**: Rubin Observatory
- **JWST pipeline**: space-based IR

### HPC and infrastructure
- **MPI/OpenMP/CUDA/HIP/Kokkos**: parallel programming
- **Slurm/PBS/HTCondor**: workload management
- **Docker/Singularity/Apptainer**: containers
- **Snakemake/Nextflow/Pegasus**: workflow management
- **Jupyter/Binder**: literate programming
- **Zenodo/ASCL/Software Heritage**: archiving

## Notes

- All treatises follow the metadata block and evidence-labeling
  conventions defined in `01_CORPUS_ARCHITECTURE/STANDARDS.md`.
- Domain IDs follow the format `AA-<DEPT>-<NNN>` per standards.
- Word counts reported in the progress registry entry.
- Depth-expansion pass (2026-11-24): nine treatises under 4,000
  words were extended via append-only appendix sections containing
  algorithms, worked code examples, and HPC detail; all 17
  treatises now stand at ≥4,800 words (range 4,802–5,394).
