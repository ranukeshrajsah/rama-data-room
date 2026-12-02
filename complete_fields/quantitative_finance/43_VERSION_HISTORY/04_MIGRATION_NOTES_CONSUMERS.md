---
title: Migration Notes for Corpus Consumers
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/43_VERSION_HISTORY/04_MIGRATION_NOTES_CONSUMERS.md
document_type: document
last_reviewed: 2026-11-30
---
# Migration Notes for Corpus Consumers

**Document type:** Migration guide · **Applies to:** v0.1.0 → v0.2.0 and future versions · **Audience:** corpus users, integrators, downstream applications

This document provides migration guidance for consumers of the quantitative finance corpus. Version 0.2.0 is backward compatible — no breaking changes — but consumers may want to leverage new content and adopt new quality practices.

## 1. Version compatibility matrix

| Consumer type | v0.1.0 compatible | v0.2.0 compatible | Migration required? |
|---|---|---|---|
| **Direct file access** | ✅ | ✅ | No |
| **Search/index-based access** | ✅ | ✅ | No (index updated) |
| **API-based access** | ✅ | ✅ | No (API unchanged) |
| **Automated pipelines** | ✅ | ✅ | No (additive changes only) |
| **Custom integrations** | ✅ | ✅ | Review new content for relevance |

## 2. What changed in v0.2.0

### Added content

**39_IMPLEMENTATION_CODE:** 14 new files added:
- `02_OPTION_PRICING_ENGINE.md` through `15_STOCHASTIC_VOLATILITY_ROUGH.md`
- All files include runnable Python code with NumPy, pandas, scipy
- Some files require optional dependencies: `arch`, `cvxpy`, `xgboost`, `hmmlearn`, `lifelines`, `ripser`

**41_QUALITY_AUDITS:** 8 new files added:
- `02_CONTENT_QUALITY_RUBRIC.md` through `09_LINTING_REVIEW_WORKFLOW_SIGNOFF.md`
- Comprehensive quality framework for auditing and maintaining content

**43_VERSION_HISTORY:** 5 new files added:
- `02_VERSION_0_1_0_DETAILED.md` through `06_RELEASE_CADENCE.md`
- Detailed release documentation and process guides

### Modified content

**None.** All v0.1.0 files remain unchanged.

### Removed content

**None.** No files were deleted.

## 3. Migration steps for consumers

### Step 1: Update your index (if applicable)

If you maintain a local index or search database:

```bash
# Re-index the corpus to pick up new files
# Example with ripgrep + custom indexer
find quantitative_finance/ -name "*.md" -newer CHANGELOG.md > new_files.txt

# Or use a full re-index
find quantitative_finance/ -name "*.md" > all_files.txt
```

### Step 2: Review new content for relevance

Check if new implementation code files cover topics you need:

```bash
# List new implementation code files
ls -la quantitative_finance/39_IMPLEMENTATION_CODE/*.md

# Search for specific topics
grep -l "Heston" quantitative_finance/39_IMPLEMENTATION_CODE/*.md
grep -l "GARCH" quantitative_finance/39_IMPLEMENTATION_CODE/*.md
```

### Step 3: Update dependencies (if using code examples)

If you plan to run code examples from the new files:

```bash
# Install required packages
pip install numpy pandas scipy matplotlib

# Optional packages for specific files
pip install arch cvxpy xgboost hmmlearn lifelines ripser yfinance
```

### Step 4: Adopt quality framework (optional)

If you're contributing content to the corpus:

1. Read `41_QUALITY_AUDITS/02_CONTENT_QUALITY_RUBRIC.md` for scoring criteria
2. Use `41_QUALITY_AUDITS/03_PER_DIVISION_AUDIT_CHECKLIST.md` for your division
3. Follow `41_QUALITY_AUDITS/09_LINTING_REVIEW_WORKFLOW_SIGNOFF.md` for review process
4. Submit content through the review workflow

## 4. Breaking changes

**None.** Version 0.2.0 introduces no breaking changes:
- No files were renamed or moved
- No file formats changed
- No APIs modified
- No content deleted or deprecated

## 5. Deprecation notices

**None.** No content was deprecated in v0.2.0.

## 6. Known issues and limitations

### Code examples

Some code examples have limitations:

- **Performance:** Monte Carlo examples use moderate path counts for demonstration; production code should use more paths or variance reduction
- **Simplifications:** Some advanced models (rBergomi, LOB reconstruction) use simplified implementations; production code requires specialized libraries
- **Dependencies:** Some files require optional packages not included in standard Python installations

### Content coverage

- **Implementation code:** covers major topics but not all possible variations
- **Quality audits:** framework is comprehensive but requires adoption and enforcement
- **Version history:** detailed for v0.1.0 and v0.2.0; earlier versions not documented (corpus started at v0.1.0)

## 7. Consumer-specific guidance

### For researchers

- Use implementation code files as reference implementations
- Adapt code for your specific use cases
- Cite corpus documents in your publications
- Contribute improvements back to the corpus

### For practitioners

- Use implementation code files for quick prototyping
- Adapt code for production systems
- Follow quality audit framework for internal content review
- Report issues via the known-issues register

### For educators

- Use implementation code files as teaching examples
- Adapt code for classroom exercises
- Use quality audit framework for student work review
- Contribute educational improvements

### For tool developers

- Use corpus as training data for ML models
- Use quality audit framework for content validation
- Contribute new tools or integrations
- Report API or integration issues

## 8. Support and feedback

For migration questions or issues:

- **Documentation:** see `43_VERSION_HISTORY/` for detailed release notes
- **Quality issues:** use `41_QUALITY_AUDITS/08_KNOWN_ISSUES_QUALITY_DASHBOARD.md` format
- **Feature requests:** submit via corpus contribution process
- **Bug reports:** include file path, line number, and description

## 9. Future versions

### v0.3.0 (planned)

Expected content:
- Wave 3 content expansion (divisions 04–31)
- Interactive examples (Jupyter notebooks)
- Multilingual support (initial)
- Video/audio content (initial)

### v1.0.0 (planned)

Expected content:
- Comprehensive coverage of all divisions
- Production-ready code examples
- Full quality audit completion
- Stable API and integration points

## 10. References

- Internal: `43_VERSION_HISTORY/02_VERSION_0_1_0_DETAILED.md` (v0.1.0 details)
- Internal: `43_VERSION_HISTORY/03_VERSION_0_2_0_DETAILED.md` (v0.2.0 details)
- Internal: `43_VERSION_HISTORY/05_DEPRECATION_POLICY_COMPATIBILITY.md` (deprecation policy)
- Internal: `43_VERSION_HISTORY/06_RELEASE_CADENCE.md` (release process)
