---
id: cs-017
title: "Supply Chain Security"
domain: cybersecurity
subdomain: supply_chain_security
abstract: "Software and hardware supply chain security: dependency risks, build system integrity, SBOM and provenance (SLSA, in-toto), package registry security, CI/CD pipeline attacks, third-party vendor risk management, and the SolarWinds-style compromise class."
keywords: [supply chain security, SBOM, SLSA, in-toto, dependency confusion, CI/CD security, vendor risk, software provenance]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["SLSA framework (slsa.dev)", "in-toto specification", "NTIA SBOM minimum elements", "CISA software supply chain guidance", "SolarWinds SUNBURST analysis"]
evidence_class: widely_accepted_practice
related: [cs-005, cs-009, cs-012]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/17_supply_chain_security.md
document_type: document
last_reviewed: 2026-11-25
---

# Supply Chain Security

Modern software is assembled, not authored — applications depend on thousands of libraries, built by CI/CD pipelines, distributed through package registries, deployed across cloud infrastructure. Each link is attack surface. The SolarWinds SUNBURST compromise (2020) — malware signed and distributed through a legitimate software update — demonstrated how a single upstream breach propagates downstream at scale.



## 1. The Supply Chain Attack Surface

- **Dependencies**: open-source libraries (npm, PyPI, Maven, crates.io) — typosquatting, dependency confusion, malicious packages.
- **Build systems**: CI/CD pipelines — compromised build servers inject malware into signed artifacts.
- **Package registries**: npm/PyPI/etc. — account takeover, malicious uploads.
- **Vendors and MSPs**: third-party software, managed service providers with privileged access.
- **Update mechanisms**: auto-update channels — signed but compromised updates (SolarWinds model).
- **Hardware**: counterfeit components, compromised firmware, foundry-level insertion.

## 2. Dependency Risks

- **Known CVEs**: vulnerable library versions — SCA scanning (treatise 12).
- **Typosquatting**: `reqeusts` vs `requests` — attackers register lookalike package names.
- **Dependency confusion**: private package name also exists publicly — package manager resolves to attacker's version (Alex Birsan's 2021 research affected Apple, Microsoft, PayPal).
- **Malicious packages**: protestware, cryptocurrency miners, data stealers published to registries — increased dramatically since 2021.
- **Transitive dependencies**: you depend on A which depends on B which depends on malicious C — visibility requires full tree analysis.

**Mitigations**: lockfiles, private registries/proxies, package allowlisting, SCA + malicious package detection (Socket, Phylum), minimal dependencies, vendoring critical deps.

## 3. Build Integrity and Provenance

### 3.1 SLSA (Supply-chain Levels for Software Artifacts)

A framework defining increasing assurance levels:

- **Level 1**: build process documented, provenance exists.
- **Level 2**: hosted build platform, authenticated provenance.
- **Level 3**: hardened build platform, isolated builds, reproducible.
- **Level 4**: two-party review, hermetic builds.

### 3.2 in-toto

A framework for securing the software supply chain via cryptographic attestations — each step in the build process produces signed attestations verifying inputs/outputs; final artifact includes the full chain of custody.

### 3.3 Sigstore

Free signing infrastructure for OSS:

- **cosign**: sign container images and blobs with keyless signing (OIDC identity).
- **Fulcio**: certificate authority issuing short-lived certs bound to OIDC identity.
- **Rekor**: transparency log — append-only record of signatures (like certificate transparency for code).

## 4. SBOM (Software Bill of Materials)

An inventory of all components in a software artifact:

- **Formats**: SPDX (ISO/IEC 5962), CycloneDX (OWASP).
- **Contents**: component name, version, supplier, dependency relationships, licenses.
- **Use cases**: vulnerability impact analysis (which of my products contain vulnerable lib X?), license compliance, procurement due diligence.
- **Regulatory**: US Executive Order 14028 requires SBOM for federal software vendors; EU Cyber Resilience Act mandates it.
- **Generation**: Syft, CycloneDX CLI, cdxgen — integrate into CI/CD.

## 5. CI/CD Pipeline Security

The pipeline is a high-value target — it produces signed artifacts:

- **Secrets in pipelines**: leaked credentials — use OIDC federation to cloud (no long-lived keys), vault integration.
- **Pipeline as code**: GitHub Actions/GitLab CI security — script injection via PR titles, untrusted workflow triggers, `pull_request_target` risks.
- **Branch protection**: require reviews, status checks, signed commits.
- **Artifact signing**: sign build outputs — consumers verify before deployment.
- **Reproducible builds**: same source → same binary — verify build integrity independently.
- **Environment isolation**: ephemeral build environments, minimal permissions, no production access from CI.

## 6. Third-Party and Vendor Risk

- **Vendor assessment**: security questionnaires, SOC 2 reports, penetration test summaries.
- **Continuous monitoring**: vendor security ratings (SecurityScorecard, BitSight) — posture drift detection.
- **Contractual**: security requirements, breach notification SLAs, right-to-audit clauses.
- **Concentration risk**: single-vendor dependency — CrowdStrike outage (July 2024) showed systemic risk of monoculture.
- **MSP/SaaS access**: vendors with privileged access are supply chain — require MFA, session recording, JIT access.

## 7. Notable Supply Chain Incidents

- **SolarWinds SUNBURST (2020)**: build system compromise — malware distributed via legitimate updates to ~18,000 orgs.
- **Codecov (2021)**: bash uploader modified — exfiltrated CI/CD environment secrets.
- **event-stream (2018)**: npm package hijack — malicious dependency targeted Bitcoin wallets.
- **XZ Utils backdoor (2024)**: social-engineered maintainer inserted backdoor into compression library — caught by Andres Freund noticing SSH latency; near-miss for SSH server compromise.
- **3CX (2023)**: desktop app trojanized via compromised earlier supply chain (Trading Technologies X_TRADER).
- **CrowdStrike outage (2024)**: not malicious — but demonstrated monoculture systemic risk.

## 8. Mitigation Strategy

- **Visibility**: SBOM for everything, dependency inventory, vendor register.
- **Verification**: signed artifacts, provenance attestations, reproducible builds where feasible.
- **Isolation**: least privilege everywhere, ephemeral environments, network segmentation.
- **Monitoring**: detect anomalies in build/deploy, vendor behavior monitoring.
- **Response**: rapid revocation capability, artifact withdrawal processes, customer notification.

## 9. Dependency Confusion in Depth

Dependency confusion is worth studying in detail because it exploits a *configuration* bug rather than a code bug, and it defeated some of the largest technology companies simultaneously. In 2021, security researcher Alex Birsan published research showing that he could publish public packages whose names matched private internal packages used by major organizations, and have those organizations' package managers fetch *his* public version instead of the intended internal one.

The mechanics are simple once you see the resolution order. Most package managers (npm, pip, NuGet, RubyGems) resolve a dependency name by querying their configured registries. When an organization runs a private registry proxy (for example an internal Artifactory or Nexus instance) to mirror public packages and host private ones, the proxy typically falls through to the public registry for names it does not know. If a developer writes `install InternalBillingLib` in their build, the proxy checks its private namespace first — finds nothing — and queries the public registry, where Birsan has already published a package with that exact name. The build succeeds, and the malicious code runs inside the build environment.

The attacker's code executes with the privileges of the build: it can read environment variables, exfiltrate secrets, modify source before compilation, or tamper with the produced artifact. Birsan demonstrated proof-of-concept payloads that executed on build servers at affected organizations — he did not exfiltrate data at scale, but the demonstration was enough to force industry-wide remediation.

### 9.1 Countermeasures for Dependency Confusion

- **Scoped package names**: npm supports `@org/package` scopes that map to a specific registry; always configure `.npmrc` so private scopes only resolve against the private registry. This makes the namespace itself unforgeable by outsiders.
- **Internal-only registries with egress denial**: configure the proxy so that names matching the private namespace *never* fall through to public registries — return an error instead. Fail closed, not open.
- **Package name reservation**: proactively register plausible internal package names on public registries (and set them to a stub or squat them) so attackers cannot claim them first.
- **Lockfile pinning plus integrity hashes**: `package-lock.json`, `requirements.txt` with hashes, or `go.sum` pin exact versions and content hashes, so even a re-published package cannot silently change what gets installed.
- **Installation-time guards**: tools like `npm`'s `--ignore-scripts` (or a controlled allowlist of install scripts) prevent malicious `postinstall` hooks from executing during `npm install`.
- **Detection**: monitor for unexpected outbound connections from build environments; SAST/DAST scanners rarely catch this class because the malicious code is a *dependency*, not your source.

A subtlety worth noting: the fix must be applied at the *proxy/registry* layer, not just in developer `.npmrc` files. Developers can always write a config that bypasses policy; the enforcement point must be infrastructure the developer cannot circumvent.

## 10. SBOM Formats and a Worked Example

Two formats dominate SBOM interchange today: **SPDX** (a Linux Foundation / ISO standard, ISO/IEC 5962) and **CycloneDX** (an OWASP-originated spec popular in security tooling). Both express the same core idea — a machine-readable inventory of components — but differ in philosophy. SPDX is a general-purpose software bill of materials standard covering files, packages, snippets, and relationships, with RDF/XML, tag-value, JSON, and YAML serializations. CycloneDX is security-tool oriented, natively supports vulnerability and license assertions, and serializes as JSON or XML.

A minimal CycloneDX fragment for a Node.js service might look like:

```json
{
  "bomFormat": "CycloneDX",
  "specVersion": "1.5",
  "metadata": { "component": { "name": "billing-service", "version": "2.4.1" } },
  "components": [
    {
      "type": "library",
      "name": "lodash",
      "version": "4.17.21",
      "purl": "pkg:npm/lodash@4.17.21",
      "licenses": [{ "license": { "id": "MIT" } }],
      "hashes": [{ "alg": "SHA-512", "content": "..." }]
    },
    {
      "type": "library",
      "name": "internal-auth",
      "version": "1.9.0",
      "scope": "required",
      "purl": "pkg:npm/%40acme/internal-auth@1.9.0"
    }
  ]
}
```

Each component carries a **purl** (package URL), a standardized identifier that names the ecosystem, namespace, name, and version — e.g. `pkg:npm/...`, `pkg:pypi/...`, `pkg:deb/...`, `pkg:generic/...`. Purls are what make cross-tool correlation possible: a vulnerability database entry keyed by purl can be joined mechanically against every SBOM you generate.

### 10.1 The SBOM Workflow

1. **Generate at build time**, not release time — generate inside CI immediately after dependency resolution so the SBOM reflects exactly what was compiled, including transitive dependencies.
2. **Store it alongside the artifact** — attach the SBOM (or a hash plus reference) to the release, container image, or package, so consumers can request it.
3. **Consume continuously** — when a new CVE drops, query all stored SBOMs to answer "which of my products ship a vulnerable version?" in seconds rather than weeks of manual inventory.
4. **Verify authenticity** — an SBOM is itself a claim about contents; sign it or generate it inside a trusted build so downstream consumers can distinguish a genuine inventory from a fabricated one.

Regulatory pressure has made SBOMs near-mandatory for vendors selling to the US federal government (Executive Order 14028 and its implementation via NIST SSDF and NTIA minimum elements) and for products placed on the EU market under the Cyber Resilience Act. Even outside those regimes, the operational value — impact analysis during vulnerability disclosure — is the primary driver.

## 11. Provenance Attestations: in-toto and SLSA in Detail

### 11.1 in-toto Layouts

in-toto models a supply chain as a **layout**: a signed metadata document describing the expected steps of the build, the functionaries (people or automated steps) authorized to perform each step, and the artifacts that flow between steps. Each step's executor produces a signed **link metadata** file recording the materials consumed, products produced, and command run. The final `layout` is signed by the project owner and includes the threshold of required signatures per step.

The verification procedure is mechanical: given a final artifact, walk the link chain backwards — each link's products must hash-match the next link's materials, and each step must carry a valid signature from an authorized functionary. If any link is missing, unsigned, or hash-mismatched, verification fails. This turns "we trust our build" into "here is a cryptographic chain of custody for this binary."

A simplified layout excerpt:

```yaml
signed:
  expires: "2027-01-01T00:00:00Z"
  keys: { "alice-keyid": { public_key: "..." } }
  threshold: 1
  expected:
    - material: { "source.tar.gz": "sha256:abc..." }
      product: { "compiled.bin": "sha256:def..." }
      command: ["make", "release"]
      byproducts: {}
      signed:
        keys: ["alice-keyid"]
```

### 11.2 SLSA Requirements in More Detail

SLSA v1.x organizes requirements into tracks (source, build, common). The build track at each level adds requirements:

- **Build L1** — provenance exists: the build process emits metadata identifying who built it and how.
- **Build L2** — hosted platform + authenticated provenance: builds run on a hosted platform that produces signed provenance tied to the builder's identity, and the provenance cannot be forged by the build's own user.
- **Build L3** — hardened platform: builds are isolated from each other and from persistent state (ephemeral or sandboxed), parameters are non-forgeable, and the platform is hardened against compromise.
- **Build L4** — two-party review + hermetic/reproducible builds: every build requires review by a party other than the author, dependencies are pinned and verified, and the build is hermetic (no network access to undeclared sources) — enabling independent reproduction.

The gap between L3 and L4 matters: L4 is where you can *independently verify* that a binary came from stated source, which is the strongest practical guarantee short of formally verified compilers.

### 11.3 Sigstore and Keyless Signing

Traditional artifact signing fails in practice because key management is hard: keys get lost, leaked, or shared. Sigstore's keyless model binds identity to short-lived certificates issued by Fulcio based on an OIDC token (e.g., a GitHub Actions workflow identity). The signature is recorded in Rekor, a transparency log that makes signing events publicly auditable — anyone can later verify *when* and *under what identity* an artifact was signed, and tampering with the log is detectable. cosign is the CLI that signs/verifies container images and arbitrary blobs using this infrastructure, with no long-lived private keys to protect.

## 12. A Dependency-Vetting Pipeline (Pseudocode)

The following pseudocode sketches how a CI job might vet dependencies before allowing a build — illustrating how SBOM generation, malware heuristics, and policy checks compose:

```
function vet_dependencies(manifest, lockfile, policy):
    sbom = generate_sbom(lockfile)              # full transitive tree
    report = {allowed: true, findings: []}

    for component in sbom.components:
        # 1. Known vulnerability check
        cves = vuln_db.lookup(component.purl)
        if any(c.severity >= policy.max_severity for c in cves):
            report.findings.append("CVE_BLOCK", component)
            report.allowed = false

        # 2. Typosquat / confusion check
        if registry.is_private_namespace(component.name)
           and registry.public_exists(component.name):
            report.findings.append("CONFUSION_RISK", component)
            report.allowed = false

        if levenshtein(component.name, known_popular) <= 2:
            report.findings.append("TYPOSQUAT_SUSPECT", component)

        # 3. Install-script risk
        if component.has_install_scripts
           and not policy.allowlist.contains(component.name):
            report.findings.append("INSTALL_SCRIPT", component)
            # warn rather than block by default

        # 4. Provenance / reputation heuristics
        meta = registry.metadata(component.name)
        if meta.published_age_days < 7 and meta.downloads_weekly < policy.min_downloads:
            report.findings.append("LOW_REPUTATION", component)

        # 5. License policy
        if component.license in policy.forbidden_licenses:
            report.findings.append("LICENSE_VIOLATION", component)
            report.allowed = false

    sign(sbom)                                    # attest the vetted inventory
    if report.allowed:
        proceed_to_build()
    else:
        fail_with_report(report)
```

Two design notes: (a) heuristics like "young package + few downloads" are signals, not verdicts — legitimate new packages exist, so they should produce warnings or require human review, not automatic rejection; (b) the *same* SBOM used for vetting should be the one shipped with the artifact, so consumers and auditors see a consistent inventory.

## 13. Signing and Provenance Tools Compared

| Tool / Standard | What it signs | Trust root | Key management | Best fit |
|---|---|---|---|---|
| GPG / S/MIME | Artifacts, tags, packages | Long-lived key pair | Manual keys, keyservers, web-of-trust | Traditional OSS release signing; hard to scale |
| Sigstore cosign + Fulcio + Rekor | Containers, blobs, SBOMs | OIDC identity → short-lived cert | No long-lived keys; transparency log | Modern CI/CD, container supply chains |
| in-toto | Build steps / link metadata | Project-defined keys | Layout-signed; layout + links must be verified | Multi-step build pipelines needing step-level attestation |
| SLSA | (framework, not a tool) | N/A — defines requirements | N/A | Policy target: "what assurance level does this artifact meet?" |
| TUF / The Update Framework | Update metadata | Offline root keys + threshold signatures | Root/targets/snapshot/timestamp roles | Package managers and auto-updaters (used by Docker Notary v1 lineage, Uptane for vehicles) |
| Binary Authorization / admission controllers | Deployment decisions | Policy + attestor signatures | Cloud IAM / OIDC | Kubernetes/GCP: refuse to deploy unsigned images |

These are complementary, not competing: Sigstore answers "who signed this blob and when," in-toto answers "did the build follow its declared steps," SLSA answers "how strong is the build platform's isolation," and TUF/Uptane answer "can I trust this update channel even if the publisher key is later compromised" (via key rotation and expiry metadata).

## 14. Exercises

1. **Dependency confusion walkthrough.** Sketch a concrete attack: an internal package `corp-utils` exists only in a private Artifactory; a public `corp-utils` is published on npm. Draw the resolution path for `npm install corp-utils` through (a) a misconfigured proxy that falls through to public, and (b) a scoped `@corp/utils` with a registry-pinned `.npmrc`. Explain which layer must enforce the fix and why developer config alone is insufficient.
2. **SBOM impact analysis.** Given an SBOM listing `openssl 1.1.1` in one service and `openssl 3.0.2` in three others, and a CVE affecting `openssl < 3.0.8`, write the steps a security engineer would take to identify affected products, and explain what information is missing from the SBOM that would still require investigation (e.g., vendored copies, statically linked binaries, language runtimes bundling their own libraries).
3. **in-toto verification.** Given a two-step build — `compile` produces `app.bin` from `src.tar`, then `package` produces `app.tar.gz` from `app.bin` — write the link metadata files for both steps and explain what a verifier checks when handed only `app.tar.gz`.
4. **SLSA gap analysis.** A project builds in GitHub Actions with OIDC-federated signing but allows any branch to trigger builds and does not isolate builds. Which SLSA build level does it plausibly meet, and which single change would most raise the level? Justify using the level requirements.
5. **Counterexample hunting.** Signing proves integrity and origin at signing time. Describe a scenario where a *legitimately signed* artifact is still malicious (e.g., XZ Utils-style maintainer compromise), and explain which complementary control — review, reproducible builds, runtime monitoring — would most likely have caught it.

## 15. Further Reading

- SLSA framework documentation and specification — slsa.dev (v1.x tracks and requirements).
- in-toto paper and specification — "in-toto: Providing farm-to-table guarantees for bits and bytes" (USENIX Security 2019) and the layout/step/link model documentation.
- Sigstore project documentation — cosign, Fulcio, Rekor; also the "sigstore bundle" format for offline verification.
- NTIA "The Minimum Elements For a Software Bill of Materials" (2021) and SPDX ISO/IEC 5962 / CycloneDX specification for format details.
- Alex Birsan, "Dependency Confusion: How I Hacked Into Apple, Microsoft and Dozens of Other Companies" (2021) — primary source for the dependency confusion technique.
- CISA guidance on software supply chain security and EO 14028 implementation documents (NIST SSDF SP 800-218).
- SolarWinds SUNBURST analyses — FireEye/Mandiant SUNSPOT writeup and CISA AA20-352A — for the canonical signed-update compromise case study.

## 16. Summary

Supply chain security addresses the reality that modern software is a composition of thousands of components built and distributed through complex pipelines. Defenses center on visibility (SBOM, inventories), integrity (signing, SLSA, in-toto, Sigstore), and vigilance (SCA, malicious package detection, vendor monitoring). Incidents like SolarWinds and XZ Utils demonstrate that trust must be verified, not assumed — provenance and transparency are the emerging standards.
