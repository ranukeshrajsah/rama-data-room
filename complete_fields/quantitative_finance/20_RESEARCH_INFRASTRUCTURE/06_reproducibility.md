---
title: "20.06 — Reproducibility: Containers, Nix, Lockfiles, and Research Integrity"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/06_reproducibility.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.06 — Reproducibility: Containers, Nix, Lockfiles, and Research Integrity

## 1. The Reproducibility Crisis in Quantitative Research

Quantitative finance research faces a reproducibility crisis similar to
other computational sciences: results that can't be reproduced because
the exact environment, data, and code aren't preserved. A backtest that
produces a Sharpe ratio of 1.5 today may produce 1.3 tomorrow because:

- **Package versions changed** — NumPy 1.24 vs 1.26 have different
  numerical behavior.
- **Data was updated** — vendor corrected historical prices, added
  missing values, changed timestamp conventions.
- **Code was modified** — bug fixes, refactoring, "improvements" that
  changed behavior.
- **Environment differs** — different OS, Python version, CPU architecture.
- **Random seeds weren't fixed** — stochastic simulations give different
  results each run.

This chapter covers the tools and practices for achieving reproducibility:
containers (Docker, Singularity), declarative environment management (Nix,
conda-lock), lockfiles, and the broader principles of research integrity.

## 2. The Reproducibility Stack

Reproducibility requires capturing four layers:

1. **Code** — exact version (Git commit hash).
2. **Data** — exact version (checksum, snapshot ID, DVC reference).
3. **Environment** — exact package versions (lockfile, container image).
4. **Configuration** — parameters, seeds, runtime settings.

Missing any layer breaks reproducibility.

## 3. Containers for Reproducibility

### 3.1 Docker

Docker packages code + dependencies into an image that runs identically
anywhere:

```dockerfile
# Dockerfile.quant
FROM python:3.11-slim

# System dependencies
RUN apt-get update && apt-get install -y \
    build-essential gfortran libopenblas-dev \
    && rm -rf /var/lib/apt/lists/*

# Python environment
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Application code
COPY . .

# Pin environment
ENV PYTHONHASHSEED=0
ENV OMP_NUM_THREADS=1

CMD ["python", "research/pipeline.py"]
```

```bash
# Build and tag with git commit
docker build -t quant-research:$(git rev-parse HEAD) .

# Run with specific data version
docker run -v $(pwd)/data:/data quant-research:$(git rev-parse HEAD) \
    --data-version abc123
```

**Advantages:**
- Exact environment replication.
- Portable across machines and clouds.
- Isolation from host system.

**Limitations:**
- Docker not allowed on some HPC clusters (use Singularity).
- Image size can be large.
- GPU support requires NVIDIA Container Toolkit.

### 3.2 Singularity/Apptainer

Singularity is designed for HPC environments where Docker isn't allowed:

```bash
# Build container from definition file
singularity build quant.sif quant.def

# Run container
singularity exec quant.sif python research/pipeline.py
```

**Advantages:**
- No root privileges required.
- Works on HPC clusters.
- Can use host filesystem directly.

### 3.3 Conda environments

Conda provides environment management without containers:

```yaml
# environment.yml
name: quant-research
channels:
  - conda-forge
dependencies:
  - python=3.11.5
  - numpy=1.26.2
  - pandas=2.1.4
  - scipy=1.11.4
  - pip:
    - some-package==1.2.3
```

```bash
# Create environment
conda env create -f environment.yml

# Export exact environment
conda env export > environment.lock.yml

# Recreate from lock file
conda env create -f environment.lock.yml
```

**Advantages:**
- No container overhead.
- Easy to share and recreate.
- Handles binary dependencies well.

**Limitations:**
- Not as isolated as containers.
- Platform-specific (Linux vs macOS differences).

## 4. Nix for Reproducible Environments

### 4.1 Nix overview

Nix is a package manager that provides fully reproducible software
environments. Unlike conda or pip, Nix builds packages from source with
exact dependency specifications, ensuring bit-for-bit reproducibility.

### 4.2 Nix expressions

```nix
# shell.nix
{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  buildInputs = with pkgs; [
    python311
    python311Packages.numpy
    python311Packages.pandas
    python311Packages.scipy
  ];
  
  shellHook = ''
    export PYTHONPATH=$PWD/src:$PYTHONPATH
    export OMP_NUM_THREADS=1
  '';
}
```

```bash
# Enter Nix shell
nix-shell

# Environment is reproducible: same Nix expression → same environment
```

### 4.3 Nix flakes

Nix flakes provide a modern, standardized way to define environments:

```nix
# flake.nix
{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-23.11";
  
  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-darwin" ];
      forAllSystems = nixpkgs.lib.genAttrs systems;
    in {
      devShells = forAllSystems (system:
        let pkgs = import nixpkgs { inherit system; };
        in {
          default = pkgs.mkShell {
            buildInputs = with pkgs; [
              python311
              python311Packages.numpy
              python311Packages.pandas
            ];
          };
        });
    };
}
```

```bash
# Use flake
nix develop
```

**Advantages:**
- Fully reproducible environments.
- Works across Linux and macOS.
- Handles complex dependency graphs.

**Limitations:**
- Steep learning curve.
- Smaller community than conda/pip.
- Not widely adopted in quant finance.

## 5. Lockfiles and Dependency Pinning

### 5.1 Python lockfiles

Modern Python tools generate lockfiles for reproducible installs:

**pip-tools:**

```bash
# requirements.in
numpy
pandas
scipy

# Generate lockfile
pip-compile requirements.in > requirements.txt

# Install exact versions
pip install -r requirements.txt
```

`requirements.txt` now contains exact versions:

```
numpy==1.26.2
pandas==2.1.4
scipy==1.11.4
```

**Poetry:**

```bash
# poetry.lock contains exact versions
poetry install
```

**uv:**

```bash
# uv.lock contains exact versions
uv sync
```

### 5.2 Lockfile best practices

- **Commit lockfiles** — lockfiles should be in version control.
- **Review dependency updates** — check changelogs before updating.
- **Use exact versions** — avoid `>=` or `~=` in production.
- **Separate dev/prod** — different lockfiles for development and production.

### 5.3 Dependency update strategy

```bash
# Automated dependency updates with Dependabot
# .github/dependabot.yml
dependabot:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 10
```

Dependabot creates PRs for dependency updates; review and merge manually.

## 6. Reproducibility in Practice

### 6.1 End-to-end reproducibility checklist

For each experiment, verify:

- [ ] **Code:** Git commit hash recorded.
- [ ] **Data:** Data version recorded (checksum, DVC reference).
- [ ] **Environment:** Lockfile or container image recorded.
- [ ] **Configuration:** Parameters, seeds, runtime settings recorded.
- [ ] **Dependencies:** All packages pinned to exact versions.
- [ ] **Random seeds:** Fixed for stochastic simulations.
- [ ] **Hardware:** CPU/GPU model recorded (if relevant).
- [ ] **Documentation:** README explains how to reproduce.

### 6.2 Reproducibility test

Periodically verify reproducibility:

```bash
# Clone repo at specific commit
git checkout abc123

# Create environment from lockfile
pip install -r requirements.txt

# Download data at specific version
dvc pull data/market_prices.parquet.dvc

# Run experiment
python research/backtest.py --config configs/momentum.yaml

# Compare results to recorded metrics
# Should match within numerical tolerance
```

### 6.3 Common reproducibility failures

1. **Floating-point differences** — different CPU architectures or BLAS
   libraries produce slightly different results.
   - **Solution:** Use deterministic algorithms, document tolerance.
2. **Data drift** — vendor updates historical data.
   - **Solution:** Version data, use snapshots.
3. **Package updates** — dependency updates change behavior.
   - **Solution:** Pin exact versions, test updates before merging.
4. **Missing seeds** — stochastic simulations give different results.
   - **Solution:** Always set random seeds.
5. **Environment differences** — different OS, Python version.
   - **Solution:** Use containers or environment managers.

## 7. Research Integrity and Transparency

### 7.1 Pre-registration

For hypothesis-driven research, pre-register hypotheses and analysis plans:

- **OSF (Open Science Framework)** — pre-registration platform.
- **ClinicalTrials.gov** — for finance, adapt the concept.
- **ArXiv** — post-analysis publication.

Pre-registration prevents HARKing (Hypothesizing After Results are Known)
and p-hacking.

### 7.2 Open science practices

- **Open data** — share datasets when possible.
- **Open code** — publish code on GitHub.
- **Open access** — publish in open-access journals.
- **Replication studies** — encourage independent replication.

### 7.3 Reproducibility badges

Some journals award badges for reproducibility:

- **ACM Artifact Review** — code and data review.
- **NeurIPS Reproducibility Challenge** — reproducibility competition.
- **Journal-specific badges** — check journal requirements.

## 8. Anti-Patterns in Reproducibility

1. **No version control** — "final_v3_REALLY_final.ipynb" on a shared drive.
2. **No environment capture** — "it worked on my machine."
3. **No data versioning** — using "latest" data without snapshot.
4. **No random seeds** — stochastic results can't be reproduced.
5. **No documentation** — "figure out how to run it yourself."
6. **Over-reliance on notebooks** — notebooks don't capture environment.

## 9. Key References

- *Reproducible Research with R and RStudio* (Peng).
- *The Practice of Reproducible Research* (Kitzes et al.).
- Docker documentation; Singularity documentation.
- Nix documentation; Nix flakes documentation.
- `pip-tools`, `poetry`, `uv` documentation.
- OSF (Open Science Framework) documentation.
- ACM Artifact Review and Badging.
