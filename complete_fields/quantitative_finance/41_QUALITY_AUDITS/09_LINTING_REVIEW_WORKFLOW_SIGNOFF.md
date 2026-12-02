---
title: "Automated Linting, Review Workflow, and Sign-Off Criteria"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/41_QUALITY_AUDITS/09_LINTING_REVIEW_WORKFLOW_SIGNOFF.md
document_type: document
last_reviewed: 2026-11-30
division: "41_QUALITY_AUDITS · **Purpose:** automated quality checks and human review process · **Applies to:** all divisions"
---
# Automated Linting, Review Workflow, and Sign-Off Criteria

**Division:** 41_QUALITY_AUDITS · **Purpose:** automated quality checks and human review process · **Applies to:** all divisions

This document defines automated linting rules for markdown corpus quality, the human review workflow for content approval, and the sign-off criteria for publication. Automated checks catch mechanical errors; human review ensures technical accuracy and pedagogical quality.

## 1. Automated linting rules

### 1.1 Markdown structure linting

Run `markdownlint` or equivalent on every .md file:

```bash
# Install
npm install -g markdownlint-cli

# Run on corpus
markdownlint --config .markdownlint.json quantitative_finance/
```

**Configuration (`.markdownlint.json`):**
```json
{
  "default": true,
  "MD001": true,   // Heading increment
  "MD003": { "style": "atx" },  // Heading style
  "MD004": { "style": "dash" }, // Unordered list style
  "MD007": { "indent": 2 },     // Unordered list indentation
  "MD009": true,   // Trailing spaces
  "MD010": true,   // Hard tabs
  "MD012": true,   // Multiple consecutive blank lines
  "MD013": { "line_length": 120, "heading_line_length": 120 }, // Line length
  "MD014": true,   // Dollar signs used instead of code
  "MD018": true,   // No space after hash on atx style heading
  "MD019": true,   // Multiple spaces after hash on atx style heading
  "MD020": true,   // No space inside hashes on closed atx style heading
  "MD021": true,   // Multiple spaces inside hashes on closed atx style heading
  "MD022": true,   // Headings should be surrounded by blank lines
  "MD023": true,   // Headings must start at beginning of line
  "MD024": { "siblings_only": true }, // Multiple headings with same content
  "MD025": true,   // Multiple top-level headings
  "MD026": true,   // Trailing punctuation in heading
  "MD027": true,   // Multiple spaces after blockquote symbol
  "MD028": false,  // Blank line inside blockquote (allow for quotes)
  "MD029": { "style": "ordered" }, // Ordered list item prefix
  "MD030": true,   // Spaces after list markers
  "MD031": true,   // Fenced code blocks should be surrounded by blank lines
  "MD032": true,   // Lists should be surrounded by blank lines
  "MD033": false,  // Inline HTML (allow for math)
  "MD034": true,   // Bare URL used
  "MD035": true,   // Horizontal rule style
  "MD036": true,   // Emphasis used instead of heading
  "MD037": true,   // Spaces inside emphasis markers
  "MD038": true,   // Spaces inside code span elements
  "MD039": true,   // Spaces inside link text
  "MD040": true,   // Fenced code blocks should have a language specified
  "MD041": true,   // First line in file should be a top-level heading
  "MD042": true,   // No empty links
  "MD043": true,   // Required heading structure
  "MD044": true,   // Proper names should have correct capitalization
  "MD045": true,   // Images should have alternate text
  "MD046": { "style": "fenced" }, // Code block style
  "MD047": true,   // Files should end with a single newline
  "MD048": true,   // Code block should have a language specified
  "MD049": true,   // Emphasis style
  "MD050": true,   // Strong style
  "MD051": true,   // Link fragments should be valid
  "MD052": true,   // Reference links and images should use a label that is defined
  "MD053": true,   // Link image reference definitions should be needed
  "MD054": { "style": "link" }, // Link image style
  "MD055": true,   // Table pipe style
  "MD056": true,   // Table column count
  "MD058": false,  // Tables should be surrounded by blank lines (allow tight)
  "MD059": true,   // Descriptive link text
  "MD060": true,   // Table column style
  "MD061": true,   // Table column count
  "MD062": true,   // Table column count
  "MD063": true,   // Table column count
  "MD064": true,   // Table column count
  "MD065": true,   // Table column count
  "MD066": true,   // Table column count
  "MD067": true,   // Table column count
  "MD068": true,   // Table column count
  "MD069": true,   // Table column count
  "MD070": true,   // Table column count
  "MD071": true,   // Table column count
  "MD072": true,   // Table column count
  "MD073": true,   // Table column count
  "MD074": true,   // Table column count
  "MD075": true,   // Table column count
  "MD076": true,   // Table column count
  "MD077": true,   // Table column count
  "MD078": true,   // Table column count
  "MD079": true,   // Table column count
  "MD080": true,   // Table column count
  "MD081": true,   // Table column count
  "MD082": true,   // Table column count
  "MD083": true,   // Table column count
  "MD084": true,   // Table column count
  "MD085": true,   // Table column count
  "MD086": true,   // Table column count
  "MD087": true,   // Table column count
  "MD088": true,   // Table column count
  "MD089": true,   // Table column count
  "MD090": true,   // Table column count
  "MD091": true,   // Table column count
  "MD092": true,   // Table column count
  "MD093": true,   // Table column count
  "MD094": true,   // Table column count
  "MD095": true,   // Table column count
  "MD096": true,   // Table column count
  "MD097": true,   // Table column count
  "MD098": true,   // Table column count
  "MD099": true,   // Table column count
  "MD100": true    // Table column count
}
```

### 1.2 Custom linting rules

Create a Python script to check corpus-specific rules:

```python
#!/usr/bin/env python3
"""Custom linting for quantitative finance corpus."""
import re
import sys
from pathlib import Path

def check_file(filepath):
    """Check a single markdown file for corpus-specific issues."""
    issues = []
    content = filepath.read_text()
    lines = content.split('\n')

    # Check 1: Required metadata header
    if not content.startswith('# '):
        issues.append((1, "Missing top-level heading"))

    # Check 2: Division metadata
    if '**Division:**' not in content:
        issues.append((1, "Missing division metadata"))

    # Check 3: References section
    if '## References' not in content and '## 6. References' not in content:
        issues.append((len(lines), "Missing references section"))

    # Check 4: Code blocks have language
    in_code = False
    code_start = 0
    for i, line in enumerate(lines, 1):
        if line.startswith('```'):
            if not in_code:
                in_code = True
                code_start = i
                if len(line.strip()) == 3:  # Just ```
                    issues.append((i, "Code block missing language specification"))
            else:
                in_code = False

    # Check 5: Unclosed code blocks
    if in_code:
        issues.append((code_start, "Unclosed code block"))

    # Check 6: Math notation consistency
    # Check for $...$ vs $$...$$ usage
    dollar_count = content.count('$')
    if dollar_count % 2 != 0:
        issues.append((1, "Odd number of $ symbols (unmatched math)"))

    # Check 7: Broken internal links
    # Pattern: [text](path) where path is relative
    link_pattern = r'\[([^\]]+)\]\(([^)]+)\)'
    for match in re.finditer(link_pattern, content):
        link_text, link_path = match.groups()
        if link_path.startswith('http'):
            continue  # External link, skip
        # Check if file exists (relative to current file)
        target = filepath.parent / link_path
        if not target.exists():
            # Find line number
            line_num = content[:match.start()].count('\n') + 1
            issues.append((line_num, f"Broken internal link: {link_path}"))

    # Check 8: Duplicate headings
    headings = {}
    for i, line in enumerate(lines, 1):
        if line.startswith('#'):
            heading = line.lstrip('#').strip()
            if heading in headings:
                issues.append((i, f"Duplicate heading: {heading}"))
            headings[heading] = i

    # Check 9: Word count (flag if too short or too long)
    word_count = len(content.split())
    if word_count < 500:
        issues.append((1, f"Document too short: {word_count} words (min 500)"))
    elif word_count > 10000:
        issues.append((1, f"Document very long: {word_count} words (consider splitting)"))

    # Check 10: TODO/FIXME markers
    for i, line in enumerate(lines, 1):
        if 'TODO' in line or 'FIXME' in line or 'XXX' in line:
            issues.append((i, "Unresolved TODO/FIXME marker"))

    return issues

def main():
    corpus_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
    all_issues = {}

    for filepath in corpus_dir.rglob('*.md'):
        issues = check_file(filepath)
        if issues:
            all_issues[str(filepath)] = issues

    # Report
    total_issues = sum(len(issues) for issues in all_issues.values())
    print(f"Checked {len(list(corpus_dir.rglob('*.md')))} files")
    print(f"Found {total_issues} issues in {len(all_issues)} files\n")

    for filepath, issues in sorted(all_issues.items()):
        print(f"\n{filepath}:")
        for line_num, issue in issues:
            print(f"  Line {line_num}: {issue}")

    return 1 if total_issues > 0 else 0

if __name__ == '__main__':
    sys.exit(main())
```

### 1.3 Link checking

```bash
# Check all links in corpus
lychee --config lychee.toml quantitative_finance/
```

**Configuration (`lychee.toml`):**
```toml
exclude = [
  "^http://localhost",
  "^https://github.com/.*/blob/.*#L\d+",
]

[https]
accept = ["text/html", "text/markdown"]
```

### 1.4 Spell checking

```bash
# Install
pip install codespell

# Run
codespell quantitative_finance/
```

### 1.5 LaTeX linting

```bash
# Check for common LaTeX errors
# (requires texlive or tectonic)
for f in quantitative_finance/**/*.md; do
  # Extract math blocks and check
  python3 -c "
import re, sys
content = open('$f').read()
# Find $...$ and $$...$$ blocks
math_blocks = re.findall(r'\\\$\\\$(.*?)\\\$\\\$|\\\$(.*?)\\\$', content, re.DOTALL)
for i, block in enumerate(math_blocks):
    # Check for common errors
    if 'frac' in block and 'dfrac' not in block:
        print(f'$f: Math block {i} uses frac instead of dfrac')
"
done
```

## 2. Review workflow

### 2.1 Document lifecycle

```
Draft → Self-Review → Peer Review → Audit → Revision → Sign-Off → Published
  ↓           ↓            ↓          ↓         ↓          ↓          ↓
Rejected ← Rejected ← Rejected ← Rejected ← Rejected ← Rejected ← —
```

### 2.2 Stage descriptions

**Draft:**
- Author creates initial version
- Follows template and style guide
- Includes all required sections
- Self-checks with linting tools

**Self-Review:**
- Author reviews own work for accuracy, clarity, completeness
- Checks formulas, code, references
- Runs linting tools and fixes issues
- Verifies word count and structure

**Peer Review:**
- Assigned reviewer (subject matter expert) reviews content
- Checks technical accuracy and pedagogical quality
- Provides feedback and suggested revisions
- Approves or requests revisions

**Audit:**
- Independent auditor applies quality rubric
- Verifies formulas, code, citations
- Scores document on all dimensions
- Files audit report with findings

**Revision:**
- Author addresses audit findings
- Revisions documented in change log
- Re-audit if major changes made

**Sign-Off:**
- Division owner reviews final version
- Confirms all issues resolved
- Approves for publication
- Adds signature and date

**Published:**
- Document added to corpus index
- Cross-references updated
- Announced in changelog
- Scheduled for next review

### 2.3 Review roles

| Role | Responsibilities | Required expertise |
|---|---|---|
| **Author** | Write content, self-review, revise | Subject matter expertise |
| **Peer Reviewer** | Technical review, feedback | Subject matter expertise + reviewing experience |
| **Auditor** | Quality audit, scoring, verification | Quality assurance + subject matter expertise |
| **Division Owner** | Final approval, sign-off | Division leadership + subject matter expertise |
| **Corpus Manager** | Overall coordination, metrics, escalation | Project management + quality assurance |

### 2.4 Review timelines

| Stage | Target time | Max time |
|---|---|---|
| Draft to self-review | 1 day | 3 days |
| Self-review to peer review | 1 day | 3 days |
| Peer review | 1 week | 2 weeks |
| Peer review to audit | 1 day | 3 days |
| Audit | 1 week | 2 weeks |
| Audit to revision | 1 week | 2 weeks |
| Revision to sign-off | 1 week | 2 weeks |
| Sign-off to published | 1 day | 3 days |
| **Total** | **~5 weeks** | **~10 weeks** |

## 3. Sign-off criteria

A document is approved for publication when ALL of the following are met:

### 3.1 Automated checks pass

- [ ] Markdownlint: no errors
- [ ] Custom linting: no issues
- [ ] Link checking: all links valid
- [ ] Spell checking: no errors (or acceptable exceptions documented)
- [ ] LaTeX linting: no math errors

### 3.2 Content quality meets threshold

- [ ] Composite rubric score ≥ 3.0 (grade B or higher)
- [ ] Accuracy score ≥ 3 (no material errors)
- [ ] Depth score ≥ 2 (adequate technical content)
- [ ] Clarity score ≥ 3 (well-organized and readable)
- [ ] Currency score ≥ 2 (mostly current)
- [ ] Completeness score ≥ 2 (covers stated scope)

### 3.3 Peer review complete

- [ ] Peer reviewer approved or concerns addressed
- [ ] All reviewer comments resolved or documented
- [ ] Technical accuracy verified by subject matter expert

### 3.4 Audit complete

- [ ] Audit report filed
- [ ] All critical/high issues resolved
- [ ] All medium issues resolved or deferred with justification
- [ ] Re-audit completed if major revisions made

### 3.5 Sign-off requirements

- [ ] Division owner reviewed final version
- [ ] All required sections present
- [ ] References complete and verified
- [ ] "Last reviewed" date updated
- [ ] Change log updated (if revisions made)
- [ ] Division owner signature and date added

### 3.6 Publication requirements

- [ ] Document added to corpus index
- [ ] Cross-references added to related documents
- [ ] Changelog entry created
- [ ] Next review date scheduled
- [ ] Metrics updated (word count, audit score, etc.)

## 4. Sign-off template

```
## Sign-Off

**Document:** [filename]
**Version:** [version number]
**Date:** [YYYY-MM-DD]

**Author:** [name]
**Peer Reviewer:** [name] — Approved [date]
**Auditor:** [name] — Score: [X.X/4.0] — [date]
**Division Owner:** [name] — Approved [date]

**Changes since last version:**
- [list of changes]

**Known limitations:**
- [list of limitations or deferred issues]

**Next review due:** [YYYY-MM-DD]
```

## 5. Exceptions and waivers

In rare cases, exceptions to sign-off criteria may be granted:

| Exception | Justification required | Approval |
|---|---|---|
| Publish with open medium issues | Documented risk assessment | Corpus manager + division owner |
| Publish without peer review | Urgent regulatory update | Corpus manager + subject matter expert |
| Publish with lower rubric score | Niche topic with limited expertise | Corpus manager + division owner |
| Publish outdated content | Historical record or archival purpose | Division owner |

All exceptions must be documented in the audit report and reviewed at next audit cycle.

## 6. Continuous improvement

- **Monthly:** review linting rule effectiveness, update rules as needed
- **Quarterly:** review workflow efficiency, identify bottlenecks
- **Annually:** comprehensive review of sign-off criteria, update based on experience
- **On-demand:** update workflow when new document types or requirements emerge

## 7. References

- Internal: `41_QUALITY_AUDITS/02_CONTENT_QUALITY_RUBRIC.md` (scoring)
- Internal: `41_QUALITY_AUDITS/03_PER_DIVISION_AUDIT_CHECKLIST.md` (checklist)
- Internal: `41_QUALITY_AUDITS/08_KNOWN_ISSUES_QUALITY_DASHBOARD.md` (metrics)
- ISO 9001:2015 clause 8.5.6 (control of changes)
- IEEE/ACM peer review standards
