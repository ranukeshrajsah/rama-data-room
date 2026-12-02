---
id: se-11-13
title: "Build Systems and Dependency Management: Compilation, Packaging, and the Supply Chain"
domain: "Software Engineering"
subdomain: "Build Systems and Dependency Management"
abstract: "A treatment of build systems as the machinery that transforms source to artifacts: build tool evolution (Make → Ant/Maven → Gradle → Bazel/Nx/pants), build graph concepts (targets, actions, caching, incremental builds, hermeticity), dependency management (versioning, semantic versioning, lockfiles, transitive dependencies, vendoring), artifact repositories and registries, the software supply chain (SBOM, provenance, reproducible builds), and security concerns (dependency confusion, typosquatting, compromised packages)."
keywords: [build systems, Make, Maven, Gradle, Bazel, dependency management, semantic versioning, lockfiles, SBOM, reproducible builds, software supply chain]
agent: "agent_se_testing"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Maven/Gradle documentation and design documents"
  - "Bazel documentation (bazel.build)"
  - "Semantic Versioning 2.0.0 specification (semver.org)"
  - "Google SRE Book, 'Reproducible Builds' chapter"
  - "Torres-Arias et al., 'in-toto: Providing farm-to-table guarantees for bits and bytes', USENIX 2019"
evidence_class: "widely_accepted_practice"
related: ["se-11-14", "se-11-12", "se-11-19"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/11_SOFTWARE_ENGINEERING/13_build_systems_and_dependencies.md
document_type: document
last_reviewed: 2026-11-25
---

# Build Systems and Dependency Management

## 1. The Build as Engineering Infrastructure

A build system transforms source code and resources into deployable artifacts — compiling, linking, packaging, testing, and sometimes deploying. It is the most-run piece of engineering infrastructure: every developer invokes it constantly, CI depends on it absolutely, and its correctness determines whether "it works on my machine" is a solvable problem or a permanent condition. Build systems encode the project's structure — what depends on what, what must be built before what, what can be cached — and their quality directly determines developer productivity.

## 2. Build Tool Evolution

- **Make (1976)**: the original Unix build tool — file-timestamp-based dependency checking, shell commands as recipes. Still ubiquitous, still fundamental, still limited: it knows nothing about languages, dependencies, or caching beyond timestamps.
- **Ant (2000)**: Java-based XML build files — cross-platform but verbose, no dependency management.
- **Maven (2004)**: convention-over-configuration for Java — standard directory layout, declarative POM describing dependencies and build lifecycle. Introduced **dependency management** as a first-class concern and **artifact repositories** (Maven Central). Its rigidity (fixed lifecycle phases) frustrates complex builds.
- **Gradle (2012)**: Groovy/Kotlin DSL, incremental builds, dependency caching, plugin ecosystem — became the JVM standard. Its flexibility enables complex builds but also enables build-script complexity that becomes its own maintenance burden.
- **Bazel (2015, Google-origin)**: hermetic, content-addressed builds — every action declares inputs/outputs; outputs cached by hash; builds are reproducible and cacheable across machines. Designed for massive monorepos. Steep learning curve; the correctness model (hermeticity, explicit dependencies) is the gold standard.
- **Nx, Pants, Buck2, Please**: polyglot monorepo build systems bringing Bazel-like caching and dependency graphs to multi-language projects.
- **Language-native tools**: npm/yarn/pnpm (JS), cargo (Rust), go build (Go), pip/poetry/uv (Python) — each ecosystem has its own conventions; the trend is toward unified task runners (Turborepo, nx) that orchestrate across language boundaries.

The evolutionary direction is clear: from imperative scripts ("run these commands") to declarative graphs ("these are the dependencies; derive the build order"), with correctness (hermeticity, reproducibility) increasingly valued over convenience.

## 3. Build Graph Concepts

Modern build systems model builds as **directed acyclic graphs**: nodes are **targets** (artifacts or actions), edges are dependencies. Key concepts:

- **Incremental builds**: rebuild only what changed — determined by input hashes or timestamps. Essential for developer productivity; requires correct dependency tracking.
- **Caching**: build outputs cached by input hash — Bazel's remote cache shares results across machines; CI caches dramatically reduce build times.
- **Hermeticity**: builds produce identical outputs regardless of environment — no reliance on ambient state (global packages, network access, unpinned tool versions). Hermetic builds are reproducible builds.
- **Parallelism**: independent targets build concurrently — build graph analysis determines the critical path.
- **Remote execution**: build actions executed on remote workers — scales CI builds horizontally.

## 4. Dependency Management

Modern software rarely builds from scratch — it composes libraries. Dependency management handles:

- **Versioning**: semantic versioning (MAJOR.MINOR.PATCH) communicates compatibility — MAJOR for breaking changes, MINOR for additive, PATCH for fixes. Effective but relies on maintainer discipline.
- **Version resolution**: when dependencies conflict (A needs X@1.x, B needs X@2.x), the package manager must resolve — Maven picks nearest-wins, npm historically picked newest (now dedupes), Pub/Poetry use constraint solving.
- **Lockfiles**: pin exact resolved versions (package-lock.json, Cargo.lock, poetry.lock, go.sum) — ensuring reproducible installs across machines and time. Lockfiles are committed to version control; they are the difference between "works on my machine" and "works everywhere."
- **Transitive dependencies**: dependencies of dependencies — modern projects have hundreds; each is a potential vulnerability or conflict source.
- **Vendoring**: committing dependency source into the repository — maximum reproducibility, maximum maintenance burden.
- **Private registries**: enterprise artifact repositories (Artifactory, Nexus, GitHub Packages) hosting internal packages alongside public ones.

## 5. The Software Supply Chain

Dependencies create a **supply chain**: your software's security and correctness depend on the integrity of everything it consumes. Threats:

- **Dependency confusion**: attacker publishes a malicious package with the same name as an internal package to a public registry; misconfigured resolution pulls the public one.
- **Typosquatting**: packages named to resemble popular ones (`reqeusts` for `requests`).
- **Compromised maintainers**: account takeover injecting malicious code into legitimate packages (the event-stream incident, ua-parser-js, colors.js).
- **Build tool compromise**: malicious build plugins or scripts executing arbitrary code at build time.

Defenses: **SBOMs** (Software Bill of Materials — machine-readable inventory of all components, SPDX/CycloneDX formats, increasingly required by regulation); **dependency pinning and lockfiles**; **private registry proxying** (all packages flow through a controlled proxy that can block known-bad); **provenance attestation** (Sigstore/cosign signing artifacts and build provenance); **reproducible builds** (verify artifacts can be rebuilt identically from source); **vulnerability scanning** (Dependabot, Snyk, OSV) — though scanning detects known CVEs, not malicious intent.

## 6. Reproducible Builds

A **reproducible build** produces bit-identical artifacts from identical source regardless of builder, time, or environment. Achieved through: pinned tool versions, hermetic environments, deterministic build ordering, no timestamps in artifacts, and content-addressed inputs. Reproducibility enables: verification that released artifacts match reviewed source (supply-chain security), debugging "works on my machine" (the build is the machine), and confidence in cached builds. Debian has pursued reproducible builds for years; the practice is spreading through Bazel hermeticity and Nix's purely functional package management.

## 7. Build vs. CI/CD Boundary

The build system defines *what* to build and *how*; CI/CD systems (covered elsewhere) define *when* and *where*. A well-designed build system exposes targets CI can invoke (`bazel test //...`, `mvn verify`, `npm run build`) — the build system's interface is the CI contract. Build failures should be fast and local; CI adds the orchestration, parallelism, caching, and reporting layer.

## 9. A Dependency Resolution Walkthrough

A concrete example of dependency hell and its resolution:

```
Project requires:
  app → auth-lib@^2.0
  app → payment-lib@^1.5

auth-lib@2.1 depends on: crypto-utils@^3.0
payment-lib@1.5 depends on: crypto-utils@^2.8
```

Conflict: `crypto-utils` can't satisfy both `^3.0` and `^2.8`. Resolution strategies vary by ecosystem:

- **npm (historical)**: hoists one version to top level, nests conflicting versions — works but produces deep `node_modules` trees and phantom dependencies.
- **Maven**: "nearest wins" — the dependency closest to the root in the tree wins; transitive conflicts resolved by explicit `<dependencyManagement>` overrides.
- **Poetry/pip-tools**: constraint solving — the resolver finds a version satisfying all constraints or reports impossibility.
- **pnpm**: strict node_modules with symlinks — no phantom dependencies, but requires explicit declaration of all used packages.

The modern solution is **lockfiles + explicit dependency declaration**: `package-lock.json` pins every resolved version; `pnpm`'s strictness prevents importing undeclared transitive dependencies. The lockfile is committed — CI and developers resolve identically.

## 10. Supply Chain Security: A Case Study

The **event-stream incident** (2018) demonstrated supply-chain risk: a popular npm package (`event-stream`, ~2M weekly downloads) was transferred to a new maintainer who added a dependency (`flatmap-stream`) containing obfuscated code targeting Copay bitcoin wallet users' credentials. The malicious code was caught by a security researcher, not by npm's automated scanning — highlighting that vulnerability scanners detect known CVEs, not novel malicious intent.

Defenses that emerged or strengthened post-incident:

- **Dependency review in CI**: every PR adding/changing dependencies triggers automated review (GitHub Dependabot, Socket.dev) checking for known malware, typosquatting patterns, and suspicious install scripts.
- **Install script auditing**: packages with `postinstall` scripts executing arbitrary code are flagged — the event-stream payload used this vector.
- **SBOM generation**: CycloneDX/SPDX formats inventory every component; required by US Executive Order 14028 for federal software suppliers.
- **Sigstore/cosign**: cryptographic signing of artifacts and build provenance — "this artifact was built from this source by this pipeline."
- **Reproducible builds**: verify the released binary matches what the source would produce — detects tampering between source and artifact.

## 11. Build Performance: Making Builds Fast

Build time is developer-time multiplied by team-size — a 10-minute build for 50 engineers wastes 8+ hours daily. Optimization techniques:

- **Incremental compilation**: only recompile changed files and their dependents (Bazel, Gradle, tsc --incremental).
- **Caching**: remote build caches (Bazel remote cache, Gradle build cache, Turborepo remote cache) share results across machines — a dependency built once is never rebuilt.
- **Parallelization**: independent targets compile concurrently — build graph analysis finds the critical path.
- **Hermeticity**: eliminates environment-dependent rebuilds — same inputs always produce cached outputs.
- **Avoiding unnecessary work**: don't run tests during local builds (separate `build` from `test` targets); don't rebuild unchanged dependencies.

The Bazel model is instructive: every action declares its inputs and outputs; outputs are cached by content hash; a developer changing one file triggers rebuild of only that file's dependents — typically seconds, not minutes.

## 12. Exercises

1. **Lockfile analysis.** Examine a real project's lockfile. Count total dependencies (direct + transitive). Identify the five oldest packages by last-update date. For each, assess: is it actively maintained, does it have known vulnerabilities, could it be replaced?

2. **Dependency audit.** Run `npm audit` / `pip audit` / `cargo audit` on a real project. For each vulnerability found: is it exploitable in your usage, what's the fix, and what's the risk of the fix breaking something?

3. **Build optimization.** Profile a real build: where does time go? Identify the three slowest stages. Propose optimizations (caching, parallelization, incremental compilation) and estimate the time savings.

4. **SBOM generation.** Generate an SBOM for a project (Syft, CycloneDX tools). Inspect the output: how many components, what formats, what metadata is included. Assess whether it would satisfy a supply-chain security audit.

## 14. Monorepo vs. Polyrepo: The Organizational Trade-off

The repository granularity decision — one monorepo vs. many polyrepos — is architectural and organizational:

**Monorepo advantages**: atomic cross-project changes (refactor an API and update all consumers in one commit); shared tooling and CI; consistent dependency versions; simplified onboarding (one clone); code search across everything.

**Monorepo challenges**: build performance at scale (requires Bazel/Nx/pants); access control granularity (everyone sees everything); repository size (Git handles it, but tooling must); blast radius of bad commits.

**Polyrepo advantages**: clear ownership boundaries; independent versioning; smaller clones; natural access control.

**Polyrepo challenges**: cross-repo coordination (API changes require synchronized releases); dependency version drift; duplicated tooling; "works on my machine" across repos.

Google, Meta, and Microsoft use monorepos successfully — but they have dedicated build infrastructure teams. Most organizations should start with polyrepo and consolidate only when cross-repo coordination pain exceeds monorepo tooling cost.

## 15. Dependency Governance: The Human Layer

Technical dependency management is necessary but insufficient — governance is the human layer:

- **Dependency review board**: for high-risk dependencies (security-critical, infrastructure), require review before adoption.
- **Deprecation policy**: dependencies approaching end-of-life get migration plans; abandoned packages trigger replacement evaluation.
- **License compliance**: automated license scanning (FOSSA, Black Duck) ensures dependency licenses are compatible with business model.
- **Vendor risk assessment**: critical dependencies' maintainers, funding, bus factor, and alternatives.
- **Upgrade cadence**: regular dependency updates (monthly/quarterly) prevent accumulation of technical debt and security vulnerabilities.

The failure mode: dependency decisions made once and never revisited — a package adopted in 2019 becomes unmaintained in 2023, accumulating vulnerabilities and compatibility issues silently.

## 16. Capstone Exercises

1. **Monorepo evaluation.** For an organization you know, evaluate monorepo vs. polyrepo: count cross-repo dependencies, estimate coordination overhead, assess build infrastructure needs, recommend an approach.

2. **Dependency governance design.** Design a dependency governance policy for a team: review criteria, upgrade cadence, deprecation process, license policy, security scanning requirements.

3. **Build optimization project.** Profile a real build system. Identify the three biggest time sinks. Implement optimizations (caching, parallelization, incremental compilation). Measure before/after.

4. **Supply chain audit.** For a real project, generate an SBOM, scan for vulnerabilities, identify typosquatting risks, assess maintainer health for top 10 dependencies. Produce a risk report.

## 18. Build System Anti-Patterns

Common build system failure modes:

- **Build script complexity**: Gradle/Maven build files growing to hundreds of lines — the build itself becomes unmaintainable. Fix: extract logic to plugins, use convention plugins, simplify with Kotlin DSL.
- **Non-hermetic builds**: builds depending on ambient state (global packages, network, unpinned tools) — "works on my machine" becomes permanent. Fix: Bazel hermeticity, Nix, containerized builds.
- **Dependency hell**: version conflicts, transitive dependency explosions, diamond dependencies. Fix: lockfiles, dependency constraints, regular upgrades.
- **Slow builds**: no caching, no parallelism, unnecessary rebuilds. Fix: incremental compilation, remote caching, build graph optimization.
- **Build as deployment**: conflating build and deployment — artifacts should be built once and promoted, not rebuilt per environment. Fix: artifact promotion, immutable artifacts.
- **Manual build steps**: undocumented build requirements, manual dependency installation, tribal knowledge. Fix: single-command builds, containerized environments, documentation.

## 19. The Build-Developer Experience Connection

Build systems directly affect developer productivity:

- **Fast feedback**: fast builds enable fast iteration — slow builds train developers to batch changes and ignore failures.
- **Reproducibility**: hermetic builds eliminate "works on my machine" — developers trust CI results.
- **Local development**: build tools should support local development workflows — watch mode, hot reload, debugging.
- **Debugging builds**: build failures should be diagnosable — clear error messages, reproducible locally, documented solutions.

The build system is developer infrastructure — its quality determines how effectively engineers can work.

## 20. Capstone Exercises

1. **Build system modernization.** For a real project, assess build system maturity: build time, reproducibility, caching, dependency management, CI integration. Propose modernization plan.

2. **Dependency upgrade project.** For a real project, plan a dependency upgrade: identify outdated packages, assess breaking changes, create upgrade branch, test thoroughly, deploy incrementally.

3. **Hermetic build implementation.** For a project with non-hermetic builds, implement hermeticity: pin tool versions, containerize build environment, eliminate network dependencies, verify reproducibility.

4. **Supply chain security audit.** For a real project, audit supply chain security: generate SBOM, scan for vulnerabilities, verify artifact signatures, assess dependency risks. Produce remediation plan.

## 22. Dependency Management Philosophy

Dependency management reflects engineering values:

- **Reuse vs. control**: dependencies accelerate development but reduce control — the trade-off is deliberate.
- **Trust but verify**: every dependency is a trust decision — vet maintainers, scan for vulnerabilities, pin versions.
- **Ownership**: you don't own your dependencies — plan for their abandonment, maintainability, and security.
- **Simplicity**: fewer dependencies = fewer failure modes — every dependency is a liability.

The discipline: dependencies are a portfolio — manage them actively, not passively.

## 23. Build System Selection Guide

Choosing a build system:

- **Small project, single language**: native tools (npm, cargo, go build) — simplest option.
- **JVM project**: Gradle (modern) or Maven (enterprise) — ecosystem standard.
- **Polyglot monorepo**: Bazel, Nx, Pants — hermetic builds, remote caching, dependency graphs.
- **Large organization**: Bazel — proven at Google scale, steep learning curve.
- **Startup**: simplest tool that works — don't over-engineer build infrastructure.

The selection depends on: project size, language mix, team expertise, scale requirements, and operational maturity.

## 24. Summary

Build systems are the invisible infrastructure that determines whether engineering scales. Their evolution — from imperative scripts to declarative dependency graphs with hermeticity and caching — mirrors software's growing complexity. Dependency management has become a security discipline: the supply chain is only as strong as its weakest transitive dependency. The durable practices: pin versions, commit lockfiles, prefer hermetic builds, maintain SBOMs, and treat every dependency as a trust decision requiring ongoing scrutiny.

## 25. Dependency Resolution: How Version Solvers Work

When a project declares `depends on libA ^2.0` and `libB depends on libA ^2.3`, the resolver must find a version of `libA` satisfying both constraints. Modern resolvers (npm, pip, Cargo, Maven) use constraint propagation plus backtracking:

1. **Parse the constraint graph.** Each dependency edge carries a version range (`^`, `~`, `>=`, exact pins).
2. **Select candidates.** For each package, enumerate versions satisfying all incoming constraints.
3. **Propagate.** Choosing a version may tighten constraints on transitive dependencies; incompatible choices trigger backtracking.
4. **Produce a resolution.** The output is either a single version per package (flat resolution, npm/Cargo style) or a conflict report when no solution exists.

Semantic versioning makes this tractable: `MAJOR.MINOR.PATCH` with the contract that MAJOR bumps break compatibility, MINOR adds compatible features, PATCH fixes bugs. A resolver can safely pick the highest `2.x` satisfying all ranges because semver guarantees `2.9` is backward-compatible with `2.0` consumers. When libraries violate semver — the common case in practice — resolution either produces subtly broken installs or forces manual overrides, which is why lockfiles matter: they pin the *resolved* graph, not just the declared ranges, so every machine and CI run installs identical bits.

## 26. Supply-Chain Defense in Practice

Dependency risk is managed through layered controls:

- **Pinning and lockfiles.** Commit `package-lock.json`/`Cargo.lock`/`requirements.txt` with hashes; CI verifies integrity before building.
- **Private registries and proxies.** Route all fetches through an internal proxy (e.g., a registry mirror) that can enforce policy, scan for malware, and cache — this also defeats **dependency confusion**, where a public package name shadows an internal one.
- **Typosquatting defense.** Enforce allowlists or similarity checks at the proxy; `reqeusts` vs. `requests` installs are a real attack vector.
- **SBOM generation.** Emit a Software Bill of Materials (CycloneDX or SPDX format) listing every component and version — required for vulnerability response when a CVE drops.
- **Reproducible builds.** Same source + same toolchain + same inputs → bit-identical artifacts, verifiable by anyone rebuilding from source.
- **Minimal dependency surface.** Every dependency is attack surface and maintenance burden; prefer the standard library and well-maintained packages over convenience.

The principle: you cannot eliminate supply-chain risk, but you can shrink the window in which a compromised or vulnerable dependency reaches production.
