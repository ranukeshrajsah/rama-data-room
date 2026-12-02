---
title: "20.10 — Archival and Citation of Research Artifacts"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/10_archival_citation.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.10 — Archival and Citation of Research Artifacts

## 1. The Problem of Research Artifact Preservation

Quantitative finance research produces artifacts that must be preserved for
years or decades: datasets, code, models, backtest results, research
notebooks, and publications. Unlike traditional publications, these
artifacts are often large, complex, and dependent on specific software
environments. Without proper archival, research becomes irreproducible,
knowledge is lost, and the field cannot build on prior work.

This chapter covers archival strategies for research artifacts: long-term
storage, metadata standards, citation practices, and the role of
repositories and archives in preserving quant research.

## 2. Types of Research Artifacts

### 2.1 Code

- **Source code** — strategy implementations, backtesting frameworks.
- **Scripts** — research pipelines, analysis scripts.
- **Notebooks** — exploratory analysis, tutorials.
- **Dependencies** — package versions, environment specifications.

### 2.2 Data

- **Raw data** — market prices, fundamentals, alternative data.
- **Processed data** — cleaned, normalized, feature-engineered.
- **Simulation outputs** — Monte Carlo results, backtest trades.
- **Metadata** — data dictionaries, schemas, provenance.

### 2.3 Models

- **Trained models** — ML models, calibrated parameters.
- **Model cards** — documentation of model purpose, limitations.
- **Training logs** — training curves, hyperparameters.

### 2.4 Results

- **Backtest results** — equity curves, trade logs, metrics.
- **Figures** — charts, plots, visualizations.
- **Reports** — research papers, technical reports.
- **Tables** — summary statistics, comparison tables.

### 2.5 Documentation

- **Papers** — published research.
- **Preprints** — arXiv, SSRN.
- **Documentation** — README, API docs, tutorials.
- **Presentations** — slides, conference talks.

## 3. Archival Strategies

### 3.1 Version control archives

**Git repositories** preserve code history:

```bash
# Create archive tag
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0

# Archive repository
git bundle create quant-research-v1.0.0.bundle --all
```

**Advantages:**
- Complete history preserved.
- Portable (single file).
- Can be pushed to multiple remotes.

**Limitations:**
- Doesn't include data or large files.
- Requires Git to access.

### 3.2 Data archives

**DVC remotes** for data versioning:

```bash
# Configure archive remote
dvc remote add archive s3://quant-archive/dvc-cache

# Push all data versions
dvc push --remote archive
```

**Zenodo** for research data:

```python
# Upload to Zenodo via API
import requests

# Create deposition
deposition = requests.post(
    "https://zenodo.org/api/deposit/depositions",
    json={"metadata": {"title": "Quant Research Dataset"}}
)
deposition_id = deposition.json()["id"]

# Upload files
for file in files:
    requests.put(
        f"https://zenodo.org/api/deposit/depositions/{deposition_id}/files/{file.name}",
        data=file.read()
    )

# Publish
requests.post(f"https://zenodo.org/api/deposit/depositions/{deposition_id}/actions/publish")
```

**Figshare** for research outputs:

- Free for academic use.
- DOI assignment.
- Integration with GitHub.

### 3.3 Container images

Archive Docker images for reproducibility:

```bash
# Tag and push to registry
docker tag quant-research:latest quant-research:v1.0.0
docker push quant-research:v1.0.0

# Export image for archival
docker save quant-research:v1.0.0 > quant-research-v1.0.0.tar
```

**Advantages:**
- Exact environment preserved.
- Portable across platforms.
- Can be run anywhere with Docker.

**Limitations:**
- Large file size.
- Requires Docker to run.

### 3.4 Institutional repositories

Many universities and research institutions provide repositories:

- **arXiv** — preprints for physics, math, CS, finance.
- **SSRN** — preprints for social sciences.
- **Institutional repositories** — university libraries.
- **National archives** — Library of Congress, British Library.

## 4. Metadata Standards

### 4.1 Dublin Core

Basic metadata standard for resource description:

```xml
<metadata>
  <title>Momentum Strategy Research</title>
  <creator>John Doe</creator>
  <subject>quantitative finance</subject>
  <description>Research on momentum strategies in equity markets</description>
  <date>2024-01-15</date>
  <type>Dataset</type>
  <format>Parquet</format>
  <identifier>doi:10.5281/zenodo.1234567</identifier>
</metadata>
```

### 4.2 DataCite

Metadata standard for research data:

```json
{
  "data": {
    "type": "dataset",
    "attributes": {
      "titles": [{"title": "Market Price Data 2020-2023"}],
      "creators": [{"name": "John Doe", "affiliation": "University X"}],
      "descriptions": [{"description": "Daily OHLCV data for S&P 500 stocks"}],
      "subjects": [{"subject": "finance", "schemeURI": "http://id.loc.gov/"}],
      "publisher": "Zenodo",
      "publicationYear": 2024,
      "version": "1.0.0"
    }
  }
}
```

### 4.3 CodeMeta

Metadata standard for software:

```json
{
  "@context": "https://doi.org/10.5063/schema/codemeta-2.0",
  "@type": "SoftwareSourceCode",
  "name": "quant-research",
  "description": "Quantitative research tools",
  "author": [{"@type": "Person", "name": "John Doe"}],
  "license": "MIT",
  "version": "1.0.0",
  "codeRepository": "https://github.com/org/quant-research",
  "programmingLanguage": "Python"
}
```

## 5. Citation Practices

### 5.1 Citing datasets

Use DOI for datasets:

```bibtex
@dataset{market_data_2024,
  author = {Doe, John},
  title = {Market Price Data 2020-2023},
  year = {2024},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.1234567}
}
```

### 5.2 Citing software

Use `cff` (Citation File Format) or `codemeta.json`:

```bibtex
@software{quant_research,
  author = {Doe, John},
  title = {Quant Research Tools},
  year = {2024},
  url = {https://github.com/org/quant-research},
  version = {1.0.0}
}
```

### 5.3 Citing papers

Standard academic citation:

```bibtex
@article{momentum_1993,
  author = {Jegadeesh, Narasimhan and Titman, Sheridan},
  title = {Returns to Buying Winners and Selling Losers},
  journal = {Journal of Finance},
  volume = {48},
  number = {1},
  pages = {65--91},
  year = {1993}
}
```

## 6. Long-Term Preservation

### 6.1 Digital preservation challenges

- **Format obsolescence** — old file formats become unreadable.
- **Media degradation** — hard drives fail, CDs degrade.
- **Software dependencies** — old software may not run on new systems.
- **Link rot** — URLs break over time.

### 6.2 Preservation strategies

**Migration:**

- Convert data to open, standard formats (CSV, Parquet, JSON).
- Update software dependencies periodically.
- Migrate to new storage media before old media fails.

**Emulation:**

- Preserve old software environments (containers, VMs).
- Emulate old hardware/software if needed.

**Redundancy:**

- Multiple copies in different locations.
- Different storage media (disk, tape, cloud).
- Regular integrity checks.

### 6.3 Trusted digital repositories

Use established repositories:

- **Zenodo** — CERN-operated, DOI assignment.
- **Figshare** — academic repository.
- **Dryad** — research data repository.
- **Institutional repositories** — university libraries.

## 7. Reproducibility Packages

### 7.1 Reproducibility bundles

Package everything needed to reproduce:

```
reproducibility_bundle/
├── code/              # Source code (Git repo)
├── data/              # Data (DVC or archive)
├── environment/       # Environment spec (lockfile, Dockerfile)
├── configs/           # Configuration files
├── results/           # Expected outputs
├── README.md          # Instructions
└── manifest.json      # Checksums, versions
```

### 7.2 Manifest file

```json
{
  "name": "momentum-strategy-research",
  "version": "1.0.0",
  "created": "2024-01-15",
  "components": {
    "code": {
      "repository": "https://github.com/org/quant-research",
      "commit": "abc123def456"
    },
    "data": {
      "repository": "s3://quant-data",
      "version": "2024-01-15",
      "checksum": "sha256:a3f2b1c4..."
    },
    "environment": {
      "docker_image": "quant-research:v1.0.0",
      "lockfile": "requirements.txt"
    },
    "results": {
      "metrics": "results/metrics.json",
      "figures": "results/figures/"
    }
  }
}
```

## 8. Best Practices for Research Archival

### 8.1 Archive early and often

- **Tag releases** — create Git tags for milestones.
- **Snapshot data** — version data regularly.
- **Document provenance** — record where data came from.

### 8.2 Metadata completeness

- **Descriptive metadata** — title, authors, description.
- **Technical metadata** — file formats, sizes, checksums.
- **Provenance metadata** — data sources, transformations.
- **Rights metadata** — licenses, usage restrictions.

### 8.3 Accessibility

- **Open access** — make artifacts publicly available when possible.
- **Clear licensing** — specify usage terms.
- **Documentation** — explain how to use artifacts.
- **Examples** — provide usage examples.

### 8.4 Maintenance

- **Periodic checks** — verify archives are accessible.
- **Format migration** — update formats before obsolescence.
- **Link checking** — verify URLs still work.
- **Community engagement** — respond to questions, issues.

## 9. Anti-Patterns in Research Archival

1. **No archival** — "we'll figure it out later" → knowledge lost.
2. **Incomplete metadata** — can't find or understand artifacts.
3. **Proprietary formats** — data locked in vendor-specific formats.
4. **No redundancy** — single copy, single point of failure.
5. **No documentation** — "figure it out yourself."
6. **Ignoring preservation** — assuming technology will stay the same.

## 10. Key References

- DataCite metadata schema (`schema.datacite.org`).
- CodeMeta schema (`codemeta.github.io`).
- Dublin Core metadata standard.
- Zenodo documentation (`zenodo.org`).
- Figshare documentation (`figshare.com`).
- *Digital Preservation* — various guides and standards.
- PREMIS preservation metadata standard.
