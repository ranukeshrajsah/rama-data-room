---
id: se-007
title: "Ecosystem Metrics, Health, and Governance"
domain: software_ecosystems
subdomain: ecosystem_metrics_governance
abstract: "Software ecosystems need measurement to be managed. This treatise covers the metrics used to assess ecosystem health (contributor counts, activity, diversity, bus factor, dependency risk), the frameworks for measuring ecosystem sustainability, the role of foundations and governance bodies, and the challenges of measuring what matters in open source communities."
keywords: [ecosystem metrics, open source health, contributor analysis, bus factor, CHAOSS, OpenSSF, ecosystem governance, sustainability metrics]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["CHAOSS project metrics", "OpenSSF Scorecard", "GitHub Octoverse", "Avelino et al., 'A novel approach for estimating Truck Factors' (2016)"]
evidence_class: empirically_measured
related: [se-001, se-003, se-002]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/43_SOFTWARE_ECOSYSTEMS/se-007_ecosystem_metrics_health.md
document_type: document
last_reviewed: 2026-11-25
---

# Ecosystem Metrics, Health, and Governance

Software ecosystems are complex adaptive systems that require measurement to be understood and managed. How many contributors? How active are they? How concentrated is the dependency risk? How diverse is the community? This treatise examines the metrics used to assess ecosystem health, the frameworks that organize them, and the governance structures that act on them.

## Why measure ecosystems?

Ecosystems fail silently. A project can appear healthy (active commits, releases) while being fragile (single maintainer, no tests, no security review). Conversely, a project can appear inactive (few recent commits) while being stable and well-maintained. Metrics help distinguish between healthy and unhealthy ecosystems and identify risks before they become crises.

## Key metrics

### Activity metrics

- **Commits per month**: raw activity level.
- **Releases per year**: development velocity.
- **Issue/PR activity**: community engagement.
- **Contributor count**: breadth of participation.
- **Code churn**: lines added/deleted—high churn may indicate instability.

Activity metrics are easy to collect but misleading in isolation: a project can have high activity and low quality, or low activity and high stability.

### Contributor metrics

- **Contributor count**: number of unique contributors.
- **Contributor growth**: rate of new contributor acquisition.
- **Contributor retention**: percentage who return after first contribution.
- **Bus factor / truck factor**: minimum number of contributors whose departure would cripple the project. A bus factor of 1 means a single person knows enough to maintain the project—extremely risky.
- **Contributor diversity**: geographic, organizational, demographic distribution.

The **truck factor** (Avelino et al., 2016) is a particularly valuable metric: it measures knowledge concentration by identifying the smallest set of developers whose absence would leave more than 50% of the code without a knowledgeable maintainer.

### Quality metrics

- **Test coverage**: percentage of code covered by tests.
- **CI/CD presence**: automated testing and deployment.
- **Documentation coverage**: README, API docs, contributing guides.
- **Code review practices**: percentage of PRs reviewed.
- **Issue response time**: how quickly maintainers respond.

### Security metrics

- **OpenSSF Scorecard**: automated security posture assessment covering branch protection, CI tests, code review, dependency management, vulnerability disclosure, etc.
- **Dependabot/Dependabot alerts**: dependency vulnerability tracking.
- **Security policy**: presence of SECURITY.md, vulnerability disclosure process.
- **Signed commits/releases**: cryptographic provenance.

### Adoption metrics

- **Download counts**: npm downloads, PyPI downloads, crates.io downloads.
- **Dependent projects**: how many other projects depend on this one (reverse dependencies).
- **GitHub stars**: popularity proxy (though gamed by marketing).
- **Stack Overflow mentions**: community awareness.

### Sustainability metrics

- **Funding**: GitHub Sponsors, Open Collective, foundation grants.
- **Corporate backing**: which companies employ maintainers.
- **Foundation membership**: is the project under a foundation?
- **Maintainer burnout indicators**: issue response times, PR merge latency.

## CHAOSS: Community Health Analytics

The CHAOSS (Community Health Analytics for Open Source Software) project, hosted by the Linux Foundation, defines a framework for measuring open source health. Its metrics are organized into categories:

- **Activity**: commits, issues, releases.
- **Community**: contributors, diversity, responsiveness.
- **Codebase**: code quality, documentation, testing.
- **Risk**: bus factor, security posture, license compliance.
- **Value**: adoption, business impact.

CHAOSS provides both metric definitions and open-source tools (Augur, GrimoireLab) to collect them.

## OpenSSF Scorecard

The Open Source Security Foundation's Scorecard is an automated tool that assesses repository security posture across 18 checks: branch protection, CI tests, code review, dangerous workflow, dependency update tool, maintained, packaged, pinned dependencies, security policy, signed releases, token permissions, vulnerabilities.

Scorecard is valuable because it is automated, standardized, and actionable. It has been adopted by major organizations (Google, Microsoft, GitHub) to assess dependencies.

## Ecosystem governance

### Foundation governance

Foundations (Apache, CNCF, Linux Foundation, Eclipse) provide neutral governance for projects:

- **IP management**: ensuring contributors assign rights appropriately.
- **Trademark protection**: protecting project names and brands.
- **Community infrastructure**: mailing lists, websites, build systems.
- **Conflict resolution**: mediating disputes between contributors and companies.

Foundation governance works best when projects have multiple corporate sponsors—no single company controls the project, and the foundation provides neutral ground.

### Corporate governance

When a company owns an open source project (e.g., Meta's React, Google’s Kubernetes before CNCF), governance is simpler but risks capture. Companies must balance community needs with business interests. Successful examples include React (Meta) and Kubernetes (now CNCF) where corporate stewardship has been broadly accepted.

### Community governance

Some projects are community-governed with no single corporate owner: Linux kernel (Linus Torvalds), Debian, Arch Linux. Community governance is more democratic but can be slower and less commercially focused.

## Measuring what matters

The hardest challenge is measuring the right things:

- **Vanity metrics**: GitHub stars, download counts—easy to measure, easy to game, often meaningless.
- **Lagging indicators**: security incidents, maintainer burnout—measured after the fact.
- **Leading indicators**: contributor growth, code review practices, documentation quality—predict future health but harder to interpret.
- **Outcome metrics**: business value, user satisfaction, societal impact—what actually matters but hardest to measure.

The best ecosystem metrics combine quantitative signals (activity, security, quality) with qualitative assessment (community health, governance effectiveness, strategic importance).

## The sustainability gap

Metrics reveal the sustainability gap: critical infrastructure projects have high adoption but low funding. The OpenSSF has documented that many critical projects have bus factors of 1–2, minimal security review, and no sustainable funding model. Metrics make this visible but don't solve it—the solution requires economic and organizational change.

## Assessment

Ecosystem metrics are essential for understanding and managing software ecosystems, but they are not a substitute for judgment. The best metrics are those that predict problems before they occur (bus factor, contributor retention, security posture) and that measure outcomes rather than activity. The CHAOSS framework and OpenSSF Scorecard provide good starting points, but ecosystem health ultimately depends on the people and organizations that maintain and use the software.

## Metric definitions and formulas

Precise definitions matter — "contributor" and "commit" mean different things in different tools. Standard definitions:

### Activity metrics

- **Commits**: number of commits merged per period. Caveat: commit count is gameable and varies by workflow (a squash-merge project shows fewer commits than a rebase-merge project).
- **Pull requests**: number of PRs opened/merged per period. Better signal than raw commits because PRs represent reviewable units of work.
- **Issues**: opened/closed ratio. A rising backlog of open issues may indicate maintainer overload or project abandonment.
- **Release frequency**: days between releases. Indicates project velocity and maintenance responsiveness.

### Contributor metrics

define an **active contributor** as a person who has authored at least one merged commit or approved at least one PR in the period. Then:

- **Contributor count**: number of distinct active contributors per period.
- **Contributor retention**: percentage of contributors active in period t who are also active in period t+1. Declining retention predicts future collapse.
- **Bus factor**: the minimum number of contributors whose departure would halt development. Operationally: sort contributors by commit count descending; find the smallest k such that removing them would reduce project activity by >50%. A bus factor of 1–2 is a critical risk.
- **Gini coefficient of contributions**: measures contribution inequality. 0 = perfectly equal; 1 = one person does everything. High Gini (>0.8) indicates concentration risk even with many nominal contributors.

### Quality metrics

- **Test coverage**: percentage of code covered by tests. Caveat: coverage measures execution, not correctness — 100% coverage with no assertions is worthless.
- **Code review coverage**: percentage of merged PRs with at least one approving review. Indicates review culture.
- **Bug density**: bugs per KLOC (thousand lines of code) or per release. Requires consistent bug tracking.
- **Technical debt ratio**: estimated remediation cost / development cost. Tools like SonarQube estimate this; treat as directional, not precise.

### Security metrics

- **Time to patch**: median days from vulnerability disclosure to patch release. Critical for security posture.
- **Dependency freshness**: percentage of dependencies on versions released within the last 12 months. Stale dependencies accumulate vulnerabilities.
- **OpenSSF Scorecard grade**: aggregate of automated checks (branch protection, signed releases, dependency review, etc.).
- **CVE count**: vulnerabilities disclosed per period. Rising CVEs may indicate growing scrutiny rather than worsening security — context matters.

### Sustainability metrics

- **Funding per maintainer-hour**: total funding (sponsorships, grants, employment) divided by estimated maintainer hours. The key metric for sustainability.
- **Corporate dependency**: percentage of contributors employed by companies that depend on the project. High values indicate risk (companies can pull contributors) and opportunity (companies have incentive to fund).
- **Foundation backing**: binary or graduated (no backing / associate member / full member / hosted project).

## Worked example: assessing a project's health

Consider a hypothetical project "libfoo" — a widely used library with 10M weekly downloads. Assessment:

| Metric | Value | Interpretation |
|---|---|---|
| Active contributors (90 days) | 3 | Low — most work by 1–2 people |
| Bus factor | 1 | Critical risk — single maintainer controls everything |
| Contributor retention (YoY) | 60% | Moderate — losing contributors over time |
| Median time to merge PR | 14 days | Slow — maintainer bottleneck |
| Time to patch (median) | 30 days | Concerning — slow security response |
| OpenSSF Scorecard | 4.2/10 | Below average — missing protections |
| Corporate sponsors | 2 | Minimal funding |
| Funding per maintainer-hour | ~$15/hr | Below sustainable threshold |

**Diagnosis**: high adoption, low sustainability. The project is a classic "digital infrastructure" risk — widely depended upon but minimally maintained. Recommendations: (1) recruit co-maintainers immediately, (2) implement branch protection and required reviews, (3) establish a foundation or fiscal sponsorship, (4) publish a security policy and vulnerability disclosure process, (5) automate dependency updates.

## CHAOSS metrics in detail

CHAOSS (Community Health Analytics for Open Source Software) organizes metrics into focus areas:

- **Adoption**: how widely is the project used? (downloads, dependents, GitHub stars as proxy).
- **Community growth**: are new contributors joining? (first-time contributors, newcomer retention).
- **Diversity/inclusion**: is the community representative? (demographic surveys, code of conduct enforcement).
- **Ecosystem development**: is the project spawning other projects? (forks, derivatives, dependent projects).
- **Goal setting**: does the project have measurable goals? (roadmaps, OKRs, milestone tracking).
- **Licensing**: is the license appropriate and enforced?
- **Infrastructure**: do the project's tools (CI, documentation, communication) function well?
- **Project evolution**: is the project improving? (release cadence, feature velocity, community sentiment).
- **Releases**: are releases predictable and documented?
- **Response time**: how quickly does the project respond to issues and PRs?
- **Risk**: what are the project's risk factors? (bus factor, funding, governance, security).
- **Codebase**: code quality metrics (complexity, duplication, test coverage).
- **Contribution**: are contributions flowing? (PRs, reviews, discussions).
- **Organizational support**: is the project backed by organizations?
- **Maintainer**: are maintainers supported and sustainable?

## OpenSSF Scorecard checks

The OpenSSF Scorecard automates security checks on repositories:

| Check | What it verifies |
|---|---|
| Branch-Protection | Default branch requires PR reviews and status checks |
| Code-Review | All commits require review before merge |
| Contributors | Does not accept contributions from anonymous accounts |
| Dangerous-Workflow | CI workflows do not execute untrusted code |
| Dependency-Update-Tool | Uses automated dependency update tools (Dependabot, Renovate) |
| Fuzzing | Project uses fuzzing for security testing |
| Maintained | Project has had commits in the last 90 days |
| Packaging | Release process is automated and documented |
| SAST | Static analysis security testing is used |
| Security-Policy | SECURITY.md exists with vulnerability disclosure process |
| Signed-Releases | Releases are cryptographically signed |
| Token-Permissions | CI tokens have minimal permissions |
| Vulnerabilities | No known unfixed vulnerabilities (within threshold) |

Each check produces a score 0–10; the aggregate is the Scorecard grade. The Scorecard is a starting point, not a complete assessment — it measures security hygiene, not community health or sustainability.

## Goodhart's law and metric gaming

"When a measure becomes a target, it ceases to be a good measure." Ecosystem metrics are vulnerable to gaming:

- **Contributor count**: projects may recruit drive-by contributors to inflate numbers without improving sustainability.
- **Commit count**: trivial commits can inflate activity metrics.
- **Star count**: GitHub stars correlate poorly with actual usage or quality.
- **Test coverage**: teams may write trivial tests to hit coverage targets without improving correctness.

The defense is to use **multiple metrics** and **qualitative judgment**. A project with high activity but low retention is different from one with moderate activity but high retention — the metrics must be interpreted together, not in isolation.

## Exercises

1. Design a metric dashboard for a critical open source project. Which 10 metrics would you track? Which would you weight most heavily in a health assessment?
2. A project's bus factor is 1 and the sole maintainer announces they are stepping down. Design a 90-day succession plan.
3. Compare CHAOSS and OpenSSF Scorecard: what does each measure well, what does each miss, and how should they be used together?
4. A project has 100 contributors but a Gini coefficient of 0.95. Interpret this and recommend interventions.
5. Should ecosystem health metrics be public or private? Argue both sides with reference to the xz-utils backdoor incident.

## Further reading

- CHAOSS project documentation and metrics catalog (chaoss.community).
- OpenSSF Scorecard documentation and checks (securityscorecards.dev).
- Eghbal, N. (2020). "Roads and Bridges: The Unseen Labor Behind Our Digital Infrastructure." Ford Foundation.
- Robles, G., & Gonzalez-Barahona, J. M. (2006). "State of the Evolution and Instantiation of Libre Software: The Case of GNOME." *Upgrade*, 7(1).
- Avelino, G., et al. (2016). "A novel approach for estimating truck factors." *IEEE Software*, 33(1), 84–90.
- German, D. M., et al. (2014). "The Gini coefficient and scheduling in Free/Libre Open Source Software communities." *ESEM*.

## Ecosystem health frameworks

Metrics only matter if they inform action. Several frameworks translate metrics into governance decisions:

### The "tragedy of the commons" governance model

Elinor Ostrom's work on governing commons provides a framework for ecosystem governance. Her design principles for sustainable commons governance map directly to software ecosystems:

1. **Clearly defined boundaries**: who are the members of the ecosystem? (contributors, users, maintainers)
2. **Congruence between rules and local conditions**: governance rules should match the project's scale and culture.
3. **Collective-choice arrangements**: affected parties should participate in rule-making.
4. **Monitoring**: someone must watch for rule violations.
5. **Graduated sanctions**: penalties for violations should escalate.
6. **Conflict-resolution mechanisms**: processes for resolving disputes.
7. **Recognition of rights**: the community must have the right to self-organize.
8. **Nested enterprises**: governance at multiple scales (project, foundation, ecosystem).

Ostrom's framework explains why some ecosystems thrive (Linux, Apache) while others fail: the successful ones have evolved governance mechanisms that satisfy these principles; the failing ones have not.

### The "open source health index" concept

A composite health index could combine metrics into a single score:

```
HealthIndex = w₁·Activity + w₂·Retention + w₃·Security + w₄·Sustainability + w₅·Governance
```

Where each component is normalized to [0,1] and weights reflect strategic priorities. The index is useful for comparing projects or tracking trends over time, but dangerous if used as a target — projects will optimize for the index rather than for actual health.

### Governance maturity model

Ecosystem governance can be assessed on a maturity scale:

| Level | Description | Characteristics |
|---|---|---|
| 0 — Ad hoc | No formal governance | Single maintainer, informal decisions, no processes |
| 1 — Documented | Basic processes exist | CONTRIBUTING.md, code of conduct, issue templates |
| 2 — Structured | Defined roles and processes | Maintainer roles, release process, security policy |
| 3 — Foundation-backed | Neutral governance | Foundation or multi-stakeholder governance, IP management |
| 4 — Ecosystem-governed | Multi-project coordination | Governs multiple projects, sets standards, coordinates across ecosystem |

Most critical projects are at level 1–2; level 3–4 projects are the exception, not the norm.

## Practical adoption: measuring ecosystem health

For practitioners, the practical approach:

1. **Start with OpenSSF Scorecard**: run it on your critical dependencies; it is free, automated, and provides an immediate baseline.
2. **Identify your critical dependencies**: not all dependencies are equal. Focus on the 10–20 packages that, if they disappeared, would break your build or production.
3. **Track bus factor**: for each critical dependency, identify the top contributors and assess concentration risk.
4. **Monitor security metrics**: time-to-patch, dependency freshness, CVE exposure.
5. **Assess sustainability**: is the project funded? Are maintainers supported? Is there a succession plan?
6. **Act on findings**: if a critical dependency has a bus factor of 1 and no funding, either contribute to it, fork it, or plan for its replacement.

The metrics are not ends in themselves; they are tools for making better decisions about where to invest effort and risk.

## A closing observation

The deepest challenge in ecosystem metrics is not measurement but interpretation. A project can have excellent metrics (high activity, security, funding) and still be strategically vulnerable — e.g., a project controlled by a single hostile actor, or a project whose governance is captured by a competitor. Conversely, a project with mediocre metrics may be the right strategic choice if it fills a critical niche. Metrics inform judgment; they do not replace it. The best ecosystem stewards combine quantitative signals with qualitative understanding of community dynamics, strategic context, and organizational incentives — and they revisit their assessment regularly, because ecosystems evolve faster than any dashboard can track — and because the most important questions (Is this community healthy? Will this project survive? Should we depend on it?) are often the hardest to quantify.
