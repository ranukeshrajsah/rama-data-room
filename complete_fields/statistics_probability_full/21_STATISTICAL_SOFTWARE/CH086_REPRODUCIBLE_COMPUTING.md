---
domain_id: STAT-21-086
title: Reproducible Computing — Workflows, Seeds, Environments, Version Control, Provenance, Literate Programming, and Notebooks
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p20-21
keywords: [reproducible computing, reproducibility crisis, seeds, random number generation, dependency management, version control, provenance, literate programming, Jupyter notebooks, R Markdown, Quarto, computational reproducibility]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/21_STATISTICAL_SOFTWARE/CH086_REPRODUCIBLE_COMPUTING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Reproducible Computing — Workflows, Seeds, Environments, Version Control, Provenance, Literate Programming, and Notebooks

## Abstract

Reproducibility is the foundation of scientific credibility: a result that cannot be reproduced is not a scientific result. This chapter develops the practice of reproducible statistical computing: defining reproducibility (bitwise, statistical, and inferential), managing random seeds and RNG, pinning software environments (conda, renv, Docker, Nix), version control (git, GitHub, Zenodo), provenance and data lineage, literate programming (Literate Haskell, Jupyter, R Markdown, Quarto), notebook best practices, testing and verification of statistical software, benchmarking, and archiving. We distinguish between *computational reproducibility* (same data + code + environment → same results), *statistical reproducibility* (same conclusions within noise), and *inferential reproducibility* (same scientific conclusions). The chapter argues that reproducibility is a workflow discipline, not a tool: it requires deliberate choices at every stage from data ingestion to publication, and it is increasingly mandated by journals, funders, and regulators.

## Keywords

reproducible computing, reproducibility crisis, seeds, random number generation, dependency management, version control, provenance, literate programming, Jupyter notebooks, R Markdown, Quarto, computational reproducibility

## 1. Levels of Reproducibility

### 1.1 The reproducibility spectrum

Following the ACM/National Academies taxonomy (National Academies 2019; Plesser 2018):

- **Bitwise reproducibility:** identical data + code + environment → byte-identical outputs. Achievable for deterministic algorithms with fixed seeds; rare for stochastic or parallel code.
- **Statistical reproducibility:** identical data + code + environment → statistically equivalent results (same estimates within Monte Carlo error). Achievable for stochastic algorithms with fixed seeds and sufficient replication.
- **Inferential reproducibility:** same scientific conclusions (same qualitative findings) despite differences in implementation, data versions, or analysis choices. The weakest but most meaningful level.

Most published research achieves inferential reproducibility at best; computational reproducibility is achievable with effort; bitwise reproducibility is rare.

### 1.2 The reproducibility crisis

The "replication crisis" in psychology, medicine, and economics has highlighted that many published results cannot be reproduced. Causes: selective reporting, p-hacking, small samples, publication bias, and—critically—insufficient documentation of methods and data. Reproducible computing addresses the technical side: ensuring that the analysis pipeline is documented, versioned, and executable.

## 2. Random Seeds and RNG

### 2.1 The role of seeds

Stochastic algorithms (MCMC, bootstrap, cross-validation shuffles, neural network initialization, simulation) require random numbers. Reproducibility requires fixing the **random seed** so that the same sequence of random numbers is generated.

### 2.2 Best practices

- **Set seeds explicitly:** `np.random.seed(42)`, `set.seed(42)`, `rng = np.random.default_rng(42)`, `torch.manual_seed(42)`, `random.seed(42)`.
- **Use modern RNGs:** NumPy's `default_rng` (PCG64) is better than legacy `RandomState`; R's `sample.kind = "Rejection"` for unbiased sampling.
- **Record seeds in metadata:** store the seed used for each stochastic step in a configuration file or log.
- **Test reproducibility:** run the pipeline twice with the same seed; verify identical outputs.
- **Parallel RNG:** when using multiple cores, ensure each worker gets a distinct, deterministic sub-seed (e.g., `joblib`'s `parallel_backend` with `seed` parameter).

### 2.3 RNG pitfalls

- **Global state:** `np.random.seed` affects global state; use `default_rng` for local, thread-safe RNGs.
- **Floating-point non-determinism:** parallel reductions, GPU operations, and some BLAS implementations are non-deterministic; results may vary in the last bits.
- **Library-specific RNGs:** PyTorch, TensorFlow, and JAX have their own RNGs; set all of them.

## 3. Dependency Management and Environments

### 3.1 The dependency problem

Statistical code depends on dozens of packages, each with its own dependencies. A package update can change results subtly (e.g., a bug fix changes a default, a numerical routine changes algorithm). Reproducibility requires pinning exact versions.

### 3.2 Tools by ecosystem

- **Python:** `pip` + `requirements.txt` (simple), `poetry`/`uv` + `pyproject.toml`/`uv.lock` (modern), `conda` + `environment.yml` (binary deps), `pip-tools` + `requirements.txt` (compiled).
- **R:** `renv` (project-local library), `packrat` (similar), `checkpoint` (CRAN snapshots), `rig`/`roxygen2` for documentation.
- **Julia:** `Project.toml` + `Manifest.toml` (exact versions), `Pkg.instantiate()` for reproducible environments.
- **Containers:** Docker/Apptainer/Singularity for full environment isolation; `rocker/r-ver` for R, `jupyter/datascience-notebook` for Python.
- **Nix:** declarative package management; `nix-shell` for reproducible environments.

### 3.3 Best practices

- **Pin versions:** use lockfiles (`requirements.txt`, `Manifest.toml`, `uv.lock`) not just version ranges.
- **Use containers:** Docker images capture the entire environment including system libraries.
- **Document the environment:** include OS, Python/R version, package versions, and hardware in metadata.
- **Test in clean environments:** verify the pipeline runs in a fresh container/VM.

## 4. Version Control

### 4.1 Git for statistical code

Git tracks changes to code, data, and documentation. Best practices:

- **One repository per project:** include code, data (or data pointers), documentation, and environment files.
- **Meaningful commits:** commit often with descriptive messages; use branches for experiments.
- **Tag releases:** tag the commit corresponding to each paper/preprint version.
- **Git LFS:** for large data files (>100 MB) that shouldn't be in the repo.
- **GitHub/GitLab/Bitbucket:** hosting, issues, pull requests, CI/CD.

### 4.2 Data versioning

Data are often the largest reproducibility challenge:

- **Raw data:** keep immutable; never modify raw files.
- **Processed data:** version with DVC (Data Version Control) or git-annex; store in cloud storage with checksums.
- **Data provenance:** document where data came from, when, and any transformations applied.
- **DOIs for datasets:** deposit datasets in Zenodo, Figshare, or institutional repositories for permanent citation.

## 5. Provenance and Data Lineage

### 5.1 What is provenance?

**Provenance** is the documented history of a dataset or analysis: where data came from, what transformations were applied, who did what, and when. **Data lineage** traces data from source to final output.

### 5.2 Why it matters

- **Auditability:** regulators and reviewers need to trace results back to raw data.
- **Debugging:** when results change, provenance helps identify the cause.
- **Reproducibility:** without provenance, it's impossible to know what was actually done.
- **Compliance:** HIPAA, GDPR, and other regulations require data lineage.

### 5.3 Tools

- **Manual documentation:** README files, data dictionaries, code comments.
- **Workflow tools:** `targets`/`drake` (R), `snakemake`/`nextflow`/`cwl` (workflow engines), `dvc` (data versioning).
- **Provenance standards:** W3C PROV, ISO 8000-63.
- **Automatic tracking:** `mlflow`, `weights & biases`, `sacred` for ML experiments; `renv`/`conda` for environments.

## 6. Literate Programming and Notebooks

### 6.1 The literate programming ideal

**Literate programming** (Knuth 1984) interleaves code and prose, making the analysis narrative-driven. The analyst writes a document that is simultaneously code and explanation; executing it produces the results and the report.

### 6.2 Jupyter notebooks

**Jupyter** (Kluyver et al. 2016) provides browser-based notebooks supporting Python, R, Julia, and 100+ kernels. A notebook is a JSON document with cells (code, markdown, raw). Strengths: interactive exploration, rich output (plots, tables, images), easy sharing. Weaknesses: hidden state, non-linear execution, poor version control (JSON diffs are unreadable), reproducibility challenges (kernels, dependencies).

### 6.3 R Markdown and Quarto

**R Markdown** (Allaire et al. 2024) and **Quarto** (Posit) provide literate programming for R, Python, and Julia. Documents are Markdown with executable code chunks; output is HTML, PDF, Word, or slides. Strengths: reproducible reports, version control (plain text), parameterized reports, cross-references. Quarto is the modern successor, supporting multiple languages and formats.

### 6.4 Best practices for notebooks

- **Run top-to-bottom:** notebooks should execute linearly; avoid jumping around.
- **Restart and run all:** before committing, restart the kernel and run all cells to verify reproducibility.
- **Version control:** use `nbstripout` or `nbdime` to clean notebooks before committing; avoid committing outputs.
- **Parameterize:** use `papermill`/`nbclient` for parameterized execution.
- **Convert to scripts:** for production, convert notebooks to scripts (`jupytext`) or use workflow tools.

## 7. Testing and Verification

### 7.1 Why test statistical software?

Statistical software must be correct: bugs can invalidate results silently. Testing includes:

- **Unit tests:** test individual functions against known values.
- **Integration tests:** test end-to-end workflows.
- **Regression tests:** ensure changes don't break existing functionality.
- **Statistical tests:** verify estimators have correct properties (unbiasedness, consistency, coverage).

### 7.2 Tools

- **Python:** `pytest`, `unittest`, `hypothesis` (property-based testing).
- **R:** `testthat`, `RUnit`, `tinytest`.
- **Julia:** `Test` (built-in), `Aqua.jl` for package quality.
- **Numerical verification:** compare against reference implementations, analytical solutions, or high-precision arithmetic.

### 7.3 Best practices

- **Test edge cases:** empty data, missing values, extreme parameters, boundary conditions.
- **Test statistical properties:** run simulations to verify estimators converge to truth.
- **Test against references:** compare with R's `stats`, SAS, or published results.
- **Continuous integration:** run tests on every commit (GitHub Actions, GitLab CI).

## 8. Benchmarking and Performance

### 8.1 Why benchmark?

Statistical software must be fast enough for the problem size. Benchmarking identifies bottlenecks and verifies performance claims.

### 8.2 Tools

- **Python:** `timeit`, `pytest-benchmark`, `asv` (airspeed velocity).
- **R:** `microbenchmark`, `bench`, `profvis`.
- **Julia:** `BenchmarkTools.jl`, `Profile`/`ProfileView`.
- **System-level:** `perf`, `valgrind`, `gprof`, `strace`.

### 8.3 Best practices

- **Benchmark realistic workloads:** not just toy examples.
- **Report hardware:** CPU, RAM, OS, library versions.
- **Compare fairly:** same data, same hardware, same conditions.
- **Profile before optimizing:** use profilers to find bottlenecks.

## 9. Archiving and Long-Term Preservation

### 9.1 The archival challenge

Software and data must remain accessible for decades. Challenges: link rot, format obsolescence, dependency loss, hardware changes.

### 9.2 Strategies

- **Containers:** Docker images preserve environments; store in registries (Docker Hub, GHCR).
- **Code repositories:** GitHub/GitLab with DOIs via Zenodo.
- **Data archives:** Zenodo, Figshare, Dryad, institutional repositories.
- **Software preservation:** Software Heritage archives source code; conda-forge/CRAN snapshots preserve packages.
- **Documentation:** README, INSTALL, CITATION files; `codemeta.json` for metadata.
- **Long-term formats:** CSV/Parquet for data, PDF/A for documents, open formats for software.

### 9.3 Journal and funder requirements

Many journals now require data and code availability statements; some mandate deposition. Funders (NIH, NSF, Wellcome) require data management plans. Reproducibility is increasingly a condition of publication and funding.

## 10. Reproducibility Checklist

A practical checklist for reproducible statistical analysis:

- [ ] **Data:** raw data archived with checksums; processed data versioned.
- [ ] **Code:** version-controlled; meaningful commits; tagged releases.
- [ ] **Environment:** exact versions pinned; container or lockfile provided.
- [ ] **Seeds:** all random seeds set and recorded.
- [ ] **Documentation:** README, data dictionary, code comments, CITATION.
- [ ] **Workflow:** literate programming or scripted pipeline; runs top-to-bottom.
- [ ] **Testing:** unit/integration tests; CI pipeline.
- [ ] **Verification:** results verified against references or independent implementation.
- [ ] **Archiving:** code + data deposited with DOI; container image stored.
- [ ] **Reporting:** methods, software versions, seeds, and data availability documented.

## 11. Reproducibility in Practice: A Worked Example

### 11.1 A minimal reproducible pipeline

Consider a typical analysis: load data, clean, fit a regression, produce a report. A reproducible version looks like:

```r
# renv/activate.R or environment.yml pins versions
library(tidyverse)
library(broom)

# Set seed for all stochastic operations
set.seed(42)

# Data provenance: record source and checksums
data <- read_csv("data/raw/survey_2024.csv") %>%
  mutate(across(where(is.character), ~na_if(., "")))

# Analysis: deterministic given seed and data
fit <- lm(y ~ x1 + x2 + (1 | group), data = data)
tidy(fit) %>% write_csv("results/coefficients.csv")

# Session info for audit trail
sessionInfo() %>% capture.output() %>% writeLines("results/session_info.txt")
```

The project structure:

```
project/
├── renv.lock or environment.yml   # exact dependency versions
├── data/
│   ├── raw/                        # immutable raw data
│   └── processed/                  # versioned processed data
├── R/ or src/                      # analysis code
├── results/                        # outputs (gitignored or LFS)
├── reports/                        # generated reports
└── README.md                       # how to reproduce
```

### 11.2 Common reproducibility failures

- **"It worked on my machine":** different OS, library versions, or BLAS implementations.
- **Hidden state:** notebook kernels retain state; restarting changes results.
- **Manual steps:** data downloaded interactively, files renamed by hand, parameters typed into scripts.
- **Floating-point non-determinism:** parallel reductions, GPU operations, or `-ffast-math` flags.
- **Dependency drift:** package updates change behavior subtly.

### 11.3 Verification

Before submission, verify:

1. Clone the repo fresh; run the full pipeline; confirm it completes.
2. Run twice with the same seed; confirm identical outputs (or statistically equivalent).
3. Check that all data files are present and checksummed.
4. Confirm that `sessionInfo()`/`pip freeze`/`conda list` match the lockfile.
5. Ask a colleague to reproduce; document any deviations.

## 12. Reproducibility Standards and Guidelines

Several organizations have developed reproducibility standards:

- **ACM Artifact Review:** conferences (e.g., SIGMOD, KDD, NeurIPS) increasingly require artifact evaluation: code, data, and environment must be deposited and tested by independent reviewers.
- **FAIR principles:** Findable, Accessible, Interoperable, Reusable—guidelines for data and software stewardship.
- **TOP guidelines:** Transparency and Openness Promotion guidelines for journals; levels 1–3 specify disclosure requirements.
- **FAIRsharing/RO-Crate:** Research Object Crate (RO-Crate) packages code, data, and metadata in a standardized, machine-readable format.
- **CodeMeta:** JSON-LD schema for software metadata; enables automated citation and discovery.
- **FORCE11 Software Citation Principles:** guidelines for citing software in publications.

These standards are converging on a common pattern: version-controlled code, containerized environments, versioned data, comprehensive documentation, and permanent archival with DOIs.

## 13. Deep Dives: Containerization, CI, and Reproducibility Infrastructure

**Containers and environment capture.** Docker and Singularity/Apptainer containers capture the entire computational environment — OS, libraries, dependencies — in a single image. For statistical computing, this solves the "works on my machine" problem: a containerized analysis runs identically on any host with the container runtime. Docker Hub, GitHub Container Registry, and institutional registries host pre-built images for common statistical environments (R, Python, Julia). The trade-off: containers are heavyweight (gigabytes), can have security implications, and may obscure the analysis code inside layers — best practice is to containerize the *environment* while keeping the *analysis code* in version control.

**Continuous integration for research.** Continuous integration (CI) — automatically building and testing code on every commit — is standard in software engineering but underused in research. For statistical computing, CI can: run unit tests on functions (e.g., verify that a custom MCMC sampler produces correct posterior means on simulated data), check that example analyses still run after package updates, generate reports automatically, and enforce coding standards. GitHub Actions, GitLab CI, and Travis CI provide free tiers for academic use. The cultural barrier: researchers may not think of their analysis code as "software" deserving of CI — but the reproducibility benefits are substantial.

**Reproducibility badges and certification.** Some journals now offer reproducibility badges — certifications that code and data are available and that results can be reproduced. The ACM Artifact Review and the *Journal of Open Source Software* review process are examples. For statistics, the American Statistical Association's "reproducibility project" and the *Journal of the Royal Statistical Society*'s reproducibility initiative push toward similar standards. The challenge: badges certify availability, not correctness — a reproducible analysis can still be wrong. The deeper goal is *reproducible correctness*: code that produces correct results, not just identical results.

**FAIR principles and data infrastructure.** The FAIR principles — Findable, Accessible, Interoperable, Reusable — provide a framework for data management that supports reproducibility. For statistical computing, FAIR data means: persistent identifiers (DOIs), rich metadata, standard formats, and clear licensing. The challenge is that statistical data are often sensitive (medical, financial, personal) and cannot be fully shared — the solution is *synthetic data* (generated to preserve statistical properties while protecting privacy) or *differential privacy* (adding calibrated noise). Both approaches have statistical implications that must be understood.

## 14. Limitations and Open Questions in Reproducibility

**The limits of reproducibility.** Perfect reproducibility is impossible: software evolves, hardware changes, data are updated, and random seeds may not capture all sources of variation. The practical goal is *statistical reproducibility* — results that are stable under reasonable perturbations (different seeds, software versions, computational environments). This is weaker than bit-for-bit reproducibility but more meaningful: a result that changes with a different random seed or a minor software update is not robust.

**Reproducibility versus replicability.** Reproducibility (same data, same code, same results) is necessary but not sufficient: replicability (new data, same methods, similar results) is the stronger test of scientific validity. Many reproducible analyses fail to replicate because the original result was a statistical fluke or the data were unrepresentative. The statistical community's emphasis on replication studies, registered reports, and multiverse analysis addresses this, but the cultural change is slow.

**Open problems.** Three areas remain active. First, *reproducibility at scale*: as analyses grow to millions of lines of code and petabytes of data, traditional reproducibility tools (version control, containers) become inadequate — new infrastructure is needed. Second, *reproducibility of ML*: deep learning models are notoriously hard to reproduce due to stochastic training, hardware dependence, and complex dependencies — the ML community is developing new tools (ML reproducibility checklists, deterministic training) but the problem is unsolved. Third, *reproducibility and privacy*: making analyses reproducible may require sharing sensitive data — the tension between reproducibility and privacy is unresolved.

## 15. Reproducibility in Practice: Infrastructure and Culture

**The reproducibility stack.** A complete reproducibility stack has four layers: (1) *code* — version-controlled, tested, documented; (2) *environment* — pinned dependencies, containerized or environment-managed; (3) *data* — versioned, documented, accessible (or synthetic); (4) *execution* — automated pipelines that regenerate results from code+data+environment. Each layer has tools: Git for code, `renv`/`conda`/`Docker` for environment, `DataLad`/`DVC` for data, `Snakemake`/`Nextflow`/`targets` for pipelines. The challenge is integrating these into a coherent workflow — and maintaining it over time as software and data evolve.

**Reproducibility and open science.** Open science initiatives — open data, open code, open access — are prerequisites for reproducibility but not sufficient: open materials must also be *usable* (documented, standardized, accessible). The FAIR principles provide a framework, but implementation is uneven. For statistics, the challenge is that statistical analyses often involve sensitive data (medical, financial, personal) that cannot be fully shared — the solution is *synthetic data* or *differential privacy*, but these approaches have statistical implications that must be understood.

**The cultural dimension.** Reproducibility is not just a technical problem — it's a cultural one. Researchers must be incentivized to share code and data; journals must require reproducibility artifacts; institutions must provide infrastructure and training. The statistical community's role is to provide the methodological tools — but the institutional change must come from funders, publishers, and universities. Recent initiatives (the Reproducibility Project, registered reports, open-source statistical software) suggest progress, but the cultural shift is incomplete.

## 16. Reproducibility Tools and Infrastructure

**Version control.** Git is the standard for code version control; GitHub, GitLab, and Bitbucket provide hosting and collaboration. For statistical computing, version control should include not just code but also data (via Git LFS or DVC), environment specifications (via `renv.lock`, `requirements.txt`, or `Project.toml`), and documentation. The challenge is that statistical analyses often involve large binary files (data, figures, models) that don't fit well in Git — solutions like DVC (Data Version Control) and Git LFS help but add complexity.

**Environment management.** `renv` (R), `conda`/`pip` with `requirements.txt` (Python), and `Project.toml`/`Manifest.toml` (Julia) provide environment capture. For reproducibility, environments should be pinned to specific versions — but this creates tension with software updates: pinning ensures reproducibility but may freeze out security patches and improvements. The practical compromise: pin versions for published analyses, use floating versions for development.

**Containerization.** Docker and Singularity/Apptainer containers capture the entire computational environment — OS, libraries, dependencies — in a single image. For statistical computing, this solves the "works on my machine" problem: a containerized analysis runs identically on any host with the container runtime. The trade-off: containers are heavyweight (gigabytes), can have security implications, and may obscure the analysis code inside layers — best practice is to containerize the *environment* while keeping the *analysis code* in version control.

**Continuous integration.** CI — automatically building and testing code on every commit — is standard in software engineering but underused in research. For statistical computing, CI can: run unit tests on functions, check that example analyses still run after package updates, generate reports automatically, and enforce coding standards. GitHub Actions, GitLab CI, and Travis CI provide free tiers for academic use.

## 17. Practical Implementation: A Reproducibility Checklist

**Before submission.** (1) All code is version-controlled and publicly available (or archived with DOI); (2) data are versioned and documented (or synthetic data provided); (3) environment is captured (renv.lock, requirements.txt, or container image); (4) random seeds are recorded; (5) the analysis runs from a clean checkout in a fresh environment; (6) figures and tables are generated programmatically from the code; (7) the manuscript describes the software versions and computational environment.

**During review.** Reviewers should be able to reproduce key results: provide a minimal working example, document any manual steps, and ensure that the code runs without undocumented dependencies. Journals increasingly require reproducibility artifacts — code, data, and environment specifications — as part of the review process.

**After publication.** Maintain the code: fix bugs, update dependencies, respond to issues. Archival repositories (Zenodo, Figshare) provide DOIs for long-term preservation; the code should be citable independently of the paper. For long-term reproducibility, consider containerization or virtual machines that capture the full environment.

## 18. Synthesis

Reproducible computing is a discipline, not a tool. It requires deliberate choices at every stage: fixing random seeds, pinning dependencies, version-controlling code and data, documenting provenance, using literate programming, testing and verifying software, and archiving for long-term preservation. The levels of reproducibility—bitwise, statistical, inferential—reflect increasing realism; most research achieves inferential reproducibility, and computational reproducibility is achievable with effort. The tools are mature: git, Docker, renv/conda/poetry, Jupyter/Quarto, pytest/testthat, and archival repositories. The challenge is cultural: reproducibility must be valued and practiced, not treated as an afterthought. As journals and funders mandate data and code availability, reproducible computing is becoming the standard for credible statistical research.

## Cross-References

- Chapter 083 (Statistical Programming Languages; STAT-21-083) — language-level reproducibility implications.
- Chapter 084 (Scientific Computing Ecosystems; STAT-21-084) — Python/R package management.
- Chapter 085 (Probabilistic Programming and Bayesian Software; STAT-21-085) — Bayesian workflow reproducibility.
- Chapter 087 (Testing, Verification, and Benchmarking; STAT-21-087) — software quality assurance.
- Chapter 088 (Parallel Computing, Auditing, and Archiving; STAT-21-088) — deployment and governance.
- Part XVI (Computational Statistics) — numerical reproducibility, RNG, simulation.
- Part XIX (Missing Data and Measurement Quality) — data quality and provenance.

## References / Further Reading

- Allaire, J., et al. (2024). *R Markdown: Dynamic Documents for R*. rmarkdown.rstudio.com.
- Barba, L. A. (2018). Terminologies for reproducible research. *arXiv:1802.03311*.
- Gentle, J. E. (2014). *Elements of Statistical Computing*. Chapman & Hall/CRC.
- Kluyver, T., et al. (2016). Jupyter Notebooks—a publishing format for reproducible computational workflows. *Positioning and Power in Academic Publishing*, 87–90.
- Knuth, D. E. (1984). Literate programming. *The Computer Journal*, 27(2), 97–111.
- National Academies of Sciences, Engineering, and Medicine. (2019). *Reproducibility and Replicability in Science*. National Academies Press.
- Peng, R. D. (2011). Reproducible research in computational science. *Science*, 334(6060), 1226–1227.
- Plesser, H. E. (2018). Reproducibility vs. replicability: a brief history of a confused terminology. *Frontiers in Neuroinformatics*, 11, 76.
- Sandve, G. K., et al. (2013). Ten simple rules for reproducible computational research. *PLoS Computational Biology*, 9(10), e1003285.
- Stodden, V., Leisch, F., & Peng, R. D. (2014). *Implementing Reproducible Research*. CRC Press.
- Wickham, H. (2017). *R for Data Science*. O'Reilly.
- Xie, Y., Allaire, J., & Grolemund, G. (2018). *R Markdown: The Definitive Guide*. CRC Press.
