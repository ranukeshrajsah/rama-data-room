---
title: Citation Verification Process
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/41_QUALITY_AUDITS/05_CITATION_VERIFICATION.md
document_type: document
last_reviewed: 2026-11-30
division: "41_QUALITY_AUDITS · **Purpose:** verify bibliographic accuracy and source quality · **Applies to:** all divisions with references"
---
# Citation Verification Process

**Division:** 41_QUALITY_AUDITS · **Purpose:** verify bibliographic accuracy and source quality · **Applies to:** all divisions with references

Citations serve two purposes: (1) credit original authors, (2) allow readers to verify claims. A citation with wrong author, year, title, or venue is worse than no citation — it misleads readers and damages corpus credibility. This process ensures every citation is accurate and points to a real, accessible source.

## 1. Citation format standard

All citations must follow a consistent format:

**Journal article:**
```
Author, A. A. & Author, B. B. (Year). Title of article. *Journal Name*, Volume(Issue), Pages. DOI: xxx
```

**Book:**
```
Author, A. A. (Year). *Title of Book*, Edition. Publisher, Location.
```

**Working paper / preprint:**
```
Author, A. A. (Year). Title. *Working Paper Series*, Institution. URL or arXiv:xxx
```

**Online resource:**
```
Organization. (Year). *Title of Resource*. URL (accessed YYYY-MM-DD)
```

**Software documentation:**
```
Project Name. (Year). *Documentation*. URL (accessed YYYY-MM-DD)
```

## 2. Verification steps

### Step 1: Extract all citations

For each document, extract every citation:
- Author names
- Year
- Title
- Venue (journal, book publisher, conference)
- Volume, issue, pages (for articles)
- DOI or URL (if available)

### Step 2: Verify bibliographic details

For each citation, verify:

**Author names:**
- Correct spelling and order
- Correct initials (first name vs initials)
- Multiple authors: all listed, correct order
- Common errors: "Fama" vs "Fama-Miller", "López de Prado" vs "Lopez de Prado"

**Year:**
- Publication year (not working paper year, unless citing working paper)
- For books: copyright year or publication year
- For online resources: year of publication or last update

**Title:**
- Exact title (check for capitalization, punctuation)
- For articles: full title, not abbreviated
- For books: full title including subtitle

**Venue:**
- Journal name: full name, not abbreviation (or standard abbreviation)
- Book publisher: full name and location
- Conference: full name and year

**Volume/issue/pages:**
- Correct volume and issue numbers
- Correct page range
- DOI if available

### Step 3: Verify source existence

For each citation, confirm the source exists:

**Journal articles:**
- Search in Google Scholar, Web of Science, or JSTOR
- Verify DOI resolves to correct article
- Check that volume/issue/pages match

**Books:**
- Search in WorldCat, Google Books, or publisher website
- Verify ISBN if available
- Check that edition and year match

**Working papers:**
- Search in SSRN, arXiv, or institutional repository
- Verify authors and date
- Check that paper is accessible (not withdrawn)

**Online resources:**
- Visit URL and verify content
- Check that page is not dead (404 error)
- Verify organization name and date

### Step 4: Verify claim attribution

For each citation, verify that the cited source actually supports the claim:

1. Locate the specific claim in the document
2. Find the corresponding section in the cited source
3. Verify that the source says what the document claims
4. Check for misattribution (source says X, document claims Y)

**Common attribution errors:**
- "According to Hull (2022), [claim]" when Hull actually says [different claim]
- Citing a textbook for a claim that originated in a different paper
- Citing a review paper for a claim that requires the original paper

### Step 5: Check for predatory or low-quality sources

Flag citations to:
- Predatory journals (check against Beall's list or DOAJ)
- Self-published sources without peer review
- Wikipedia or other encyclopedias (acceptable for background, not for technical claims)
- Blog posts or forums (acceptable for informal context, not for technical claims)
- Sources older than 10 years for rapidly evolving topics (unless historical)

## 3. Common citation errors

| Error type | Example | Correct version |
|---|---|---|
| Wrong year | Black, F. & Scholes, M. (1972) | Black, F. & Scholes, M. (1973) |
| Wrong author | Merton, R. C. (1973) for BS model | Black, F. & Scholes, M. (1973) |
| Wrong title | "Option Pricing" | "The Pricing of Options and Corporate Liabilities" |
| Wrong journal | Journal of Finance | Journal of Political Economy |
| Wrong volume | 81(3) | 81(3) — verify against original |
| Missing DOI | No DOI provided | DOI: 10.1086/260062 |
| Incorrect page range | 637-654 | 637-654 — verify against journal |
| Duplicate citations | Same source cited twice | Consolidate to one citation |
| Incomplete citation | "Hull (2022)" | Hull, J. C. (2022). *Options, Futures...* |

## 4. Citation quality assessment

Rate each citation on a 3-point scale:

| Rating | Criteria |
|---|---|
| **A** | Primary source, peer-reviewed, canonical reference, DOI/ISBN provided |
| **B** | Secondary source, reputable, accessible, sufficient for claim |
| **C** | Tertiary source, questionable quality, or insufficient for claim |

**Citation quality target:** ≥ 80% A-rated, ≤ 10% C-rated.

## 5. Tools for verification

- **Google Scholar:** search by title, author, or DOI
- **CrossRef:** verify DOI and metadata
- **WorldCat:** verify books and ISBNs
- **PubMed:** for medical/biological sources (if applicable)
- **arXiv:** for preprints and working papers
- **ORCID:** verify author identities
- **Citation managers:** Zotero, Mendeley, EndNote (for managing references)

## 6. Escalation for problematic citations

| Issue | Action | Timeline |
|---|---|---|
| Citation not found | Mark as "unverified" and flag for review | 1 week |
| Source inaccessible | Note access issue and provide alternative | 1 week |
| Conflicting information | Document both versions and flag for expert | 2 weeks |
| Predatory source | Replace with reputable alternative | 1 week |
| Misattributed claim | Correct attribution or remove claim | 1 week |

## 7. Quality metrics

Track citation quality:
- **Citations per document:** target 5–20 for technical documents
- **Verification rate:** % of citations successfully verified
- **A-rating rate:** % of citations rated A
- **Error rate:** % of citations with errors
- **Time to verify:** average time per citation
- **Broken link rate:** % of URLs that are dead

## 8. References

- Internal: `41_QUALITY_AUDITS/04_FACT_CHECKING_PROTOCOL.md` (fact-checking)
- APA Style Guide (for citation format)
- Chicago Manual of Style (alternative format)
- COPE guidelines on citation practices
- Committee on Publication Ethics (COPE)
