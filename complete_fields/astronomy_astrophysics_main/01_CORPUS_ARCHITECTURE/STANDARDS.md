---
title: "ASTRONOMY AND ASTROPHYSICS MASTER CORPUS — SHARED STANDARDS"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/01_CORPUS_ARCHITECTURE/STANDARDS.md
document_type: document
last_reviewed: 2026-11-30
---
# ASTRONOMY AND ASTROPHYSICS MASTER CORPUS — SHARED STANDARDS

Version: 1.0
Date established: 2026-11-24
Scope: all content in astronomy_astrophysics_main/

This file defines the conventions every contributor (human or agent) must
follow. Read it before producing any artifact.

======================================================================
1. FILE AND FORMAT CONVENTIONS
======================================================================

- Treatises: Markdown (.md), one file per domain topic.
- Tabular reference data: CSV (.csv) with header rows.
- Structured records: JSON (.json).
- Database schemas: SQL (.sql).
- Knowledge graph: JSON-LD / CSV edge lists compatible with graph DBs.
- Reproducible computational work: Python scripts or Jupyter notebooks.
- Portable quick reference: plain text (.txt).

Every artifact MUST begin with a metadata block:

    ---
    domain_id: AA-<DEPT>-<NNN>
    title: <title>
    version: 0.1
    status: DRAFT | RESEARCH VERIFIED | INTEGRATED | AUDITED | COMPLETE
    created: YYYY-MM-DD
    last_updated: YYYY-MM-DD
    author_agent: <agent identifier or "human">
    evidence_labels: [see section 4]
    ---

======================================================================
2. TREATISE STRUCTURE
======================================================================

Every substantial treatise should contain, in order where applicable:

1. Title, abstract, keywords
2. Definition and scope
3. Historical origins
4. Development of scientific understanding
5. Fundamental physical principles
6. Mathematical foundations
7. Governing equations (with symbol definitions, units, assumptions,
   derivations, interpretation, validity limits, applications, worked
   numerical example, extensions, limitations, references)
8. Physical mechanisms
9. Classification systems
10. Observational evidence
11. Experimental methods
12. Instrumentation and measurement
13. Theoretical models
14. Important discoveries (how made, what evidence established them)
15. Major scientific contributors
16. Important objects and systems
17. Representative case studies
18. Current research
19. Competing theories
20. Uncertainties and observational limitations
21. Unsolved problems
22. Interdisciplinary relationships
23. Future research directions
24. Comprehensive synthesis
25. Bibliography (never invent citations; mark uncertain ones)
26. Glossary
27. Equation and symbol index
28. Suggested further study

For smaller domains a scaled-down version of this structure is acceptable,
but abstract, evidence status, and bibliography are mandatory.

======================================================================
3. MATHEMATICAL AND PHYSICAL CONTENT RULES
======================================================================

- Show derivations; do not just state results.
- Define every symbol with units.
- Perform dimensional analysis on every equation.
- Give at least one worked numerical example per major equation where
  meaningful.
- Distinguish: exact physical law / approximation / empirical relation /
  phenomenological model / speculation. Label each explicitly.
- Use standard astronomical constants from 31_ASTRONOMICAL_CONSTANTS/
  once that file exists; until then use CODATA/IUGG standard values and
  flag the reference.

======================================================================
4. EVIDENCE CLASSIFICATION (mandatory labels)
======================================================================

Tag important claims with one of:

- DIRECTLY OBSERVED
- OBSERVATIONALLY INFERRED
- EXPERIMENTALLY ESTABLISHED
- THEORETICALLY DERIVED
- MULTI-OBSERVATION SUPPORTED
- STRONGLY SUPPORTED INCOMPLETE
- PRELIMINARY
- CONTESTED
- SPECULATIVE
- UNKNOWN

Never convert uncertainty into certainty. Never claim detection of
extraterrestrial life, new physics, or resolved cosmological tensions
without noting the evidence status.

======================================================================
5. DATA INTEGRITY RULES
======================================================================

- NEVER invent object parameters, distances, redshifts, masses,
  compositions, mission specs, discovery histories, or publications.
- Unknown quantities are written as "unknown" or "not measured" — never 0.
- Distinguish measured values from inferred/model-dependent parameters.
- Preserve uncertainties and confidence intervals.
- Use established identifiers (Messier, NGC, HIP, Gaia DR3, 2MASS,
  SDSS, exoplanet archive names, GW event names, ATNF pulsar names, etc.).
- Do not mix values from incompatible catalogues or reference epochs
  without noting the difference.
- All catalogue/database entries must cite their real source catalogue.

======================================================================
6. CITATION AND BIBLIOGRAPHY RULES
======================================================================

- Prefer: peer-reviewed papers (ApJ, MNRAS, A&A, Nature Astronomy, PRD,
  PRL), Annual Review of Astronomy and Astrophysics, official mission
  archives (NASA, ESA, JAXA, ISRO, CNSA), IAU, ESO, NRAO, STScI,
  CDS/SIMBAD/VizieR, NASA ADS, NED, arXiv for preprints (marked as such).
- Cite original papers for discoveries; review articles for overviews.
- If a citation cannot be verified, mark it [UNVERIFIED] rather than
  fabricating details.
- Bibliographies must separate: books, review articles, original papers,
  catalogues/data releases, mission documents, web resources.

======================================================================
7. NAMING AND ORGANIZATION
======================================================================

- Directory names are fixed by the master taxonomy (see
  01_CORPUS_ARCHITECTURE/TAXONOMY_MAP.md).
- Treatise filenames: lowercase snake_case topic names, e.g.
  `black_hole_accretion_disks.md`.
- One topic per file; cross-reference related files by relative path.
- Maintain a README.md index inside each department directory listing
  every file with one-line description and status.

======================================================================
8. PROGRESS REGISTRY PROTOCOL
======================================================================

Every agent finishing work MUST append/update its row in
50_PROGRESS_REGISTRY/REGISTRY.md using the status vocabulary:

NOT STARTED / IN PROGRESS / DRAFT COMPLETE / RESEARCH VERIFIED /
INTEGRATED / AUDITED / COMPLETE

Do not mark COMPLETE without verification. DRAFT COMPLETE means a full
first draft exists but has not been audited.

======================================================================
9. SCOPE AND DEPTH GUIDANCE
======================================================================

- Target depth: treatises should be genuinely useful for advanced
  undergraduate through doctoral study. A full major-domain treatise
  is realistically 8,000-25,000 words of dense, correct content.
  The directive's 50k-100k aspiration applies where scope justifies it;
  breadth-first coverage of all 542 domains is prioritized over extreme
  depth on a few.
- Quality over padding: no filler, no repetition, no invented content.
- Where the literature is unsettled, present competing hypotheses fairly.

======================================================================
10. VERIFICATION STANDARDS
======================================================================

- Numerical values must be checkable against cited sources.
- Equations must be dimensionally consistent.
- Historical dates and attributions must be accurate.
- Claims labeled DIRECTLY OBSERVED must correspond to real observations.
- Each department should undergo a verification pass by a different
  agent before status AUDITED is granted.






