---
title: Fact-Checking Protocol for Technical Content
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/41_QUALITY_AUDITS/04_FACT_CHECKING_PROTOCOL.md
document_type: document
last_reviewed: 2026-11-30
division: "41_QUALITY_AUDITS · **Purpose:** systematic verification of factual claims, formulas, and numerical examples · **Applies to:** all divisions"
---
# Fact-Checking Protocol for Technical Content

**Division:** 41_QUALITY_AUDITS · **Purpose:** systematic verification of factual claims, formulas, and numerical examples · **Applies to:** all divisions

Fact-checking in a technical corpus differs from journalism: we verify mathematical correctness, citation accuracy, and technical claims against primary sources. This protocol defines the process, tools, and escalation paths.

## 1. Fact categories

| Category | Examples | Verification method | Priority |
|---|---|---|---|
| **Mathematical formulas** | Black-Scholes, VaR, GARCH equations | Check against canonical references (Hull, Shreve, original papers) | Critical |
| **Numerical examples** | Option prices, Sharpe ratios, backtest results | Recompute using code or calculator | High |
| **Historical claims** | "Black-Scholes published in 1973" | Verify against primary source or reputable secondary source | Medium |
| **Regulatory claims** | "Basel III requires X% capital" | Verify against official regulatory text (BCBS, SEC, FCA) | Critical |
| **Software/API claims** | "pandas.read_csv supports X" | Verify against current documentation | High |
| **Market statistics** | "S&P 500 returned X% in 2008" | Verify against authoritative data source (Bloomberg, Yahoo Finance, CRSP) | Medium |
| **Theoretical claims** | "EMH assumes X" | Verify against original paper or textbook | High |
| **Code correctness** | "This function returns Y" | Execute code and verify output | Critical |






## 2. Verification process

### Step 1: Identify checkable claims

For each document, extract all factual claims:
- Formulas (verify derivation and correctness)
- Numerical values (recompute)
- Historical dates and names (verify against sources)
- Regulatory requirements (verify against official text)
- Software features (verify against documentation)
- Code outputs (execute)

### Step 2: Prioritize

- **Critical:** formulas, code, regulatory claims, safety-critical information
- **High:** numerical examples, theoretical claims, software claims
- **Medium:** historical dates, market statistics
- **Low:** stylistic claims, opinions, general background

### Step 3: Verify

For each claim, use the appropriate verification method:

**Mathematical formulas:**
1. Identify the canonical source (e.g., Hull for option pricing)
2. Compare formula structure, notation, and assumptions
3. Check edge cases (e.g., $T \to 0$, $\sigma \to 0$)
4. Verify dimensional consistency

**Numerical examples:**
1. Extract input parameters
2. Recompute using independent implementation (not the same code)
3. Compare to stated result within tolerance (typically 0.1% for analytical, 1% for Monte Carlo)

**Code:**
1. Execute in clean environment with specified dependencies
2. Verify output matches claimed output
3. Check for errors, warnings, or unexpected behavior
4. Test edge cases (empty input, extreme values, invalid parameters)

**Regulatory claims:**
1. Find official regulatory text (BCBS, SEC, FCA, etc.)
2. Quote exact requirement
3. Verify interpretation is correct
4. Check effective date and any amendments

**Historical claims:**
1. Find primary source (original paper, official record)
2. Verify date, author, title, publication venue
3. Check for common errors (wrong year, misspelled name, incorrect attribution)

### Step 4: Document findings

For each verified claim, record:
- Claim location (document, line number)
- Claim text
- Verification method used
- Source consulted
- Result: Verified / Incorrect / Unverifiable
- If incorrect: correct information and source

### Step 5: Escalate

If a claim cannot be verified:
- **Unverifiable due to paywall:** note as "requires subscription access" and flag for subject matter expert review
- **Conflicting sources:** document both sources and flag for expert adjudication
- **No source found:** mark as "unverified — requires primary source" and do not use in high-stakes contexts

## 3. Tools and resources

### Mathematical verification
- **Wolfram Alpha:** for formula evaluation and symbolic checking
- **SymPy:** for symbolic verification of derivations
- **Original papers:** for cutting-edge formulas not in textbooks
- **Textbook errata:** check for known errors in canonical references

### Numerical verification
- **Independent implementation:** write verification code from scratch (don't reuse the code being checked)
- **Monte Carlo cross-check:** for analytical results, verify with simulation
- **Known test cases:** use published benchmarks (e.g., Heston option prices from literature)

### Code verification
- **Clean environment:** fresh virtual environment with specified dependencies
- **Automated testing:** unit tests for functions, integration tests for workflows
- **Linting:** `flake8`, `pylint` for code quality
- **Type checking:** `mypy` for type errors

### Regulatory verification
- **Official sources:** BCBS (bis.org), SEC (sec.gov), FCA (fca.org.uk), etc.
- **Regulatory databases:** BIS, Federal Register, EUR-Lex
- **Legal databases:** Westlaw, LexisNexis (if available)

### Historical verification
- **Primary sources:** original papers, official records, archives
- **Reputable secondary sources:** peer-reviewed histories, official biographies
- **Citation databases:** Google Scholar, Web of Science, JSTOR

## 4. Common pitfalls

- **Circular verification:** verifying a claim using the same source that made the claim
- **Outdated sources:** using pre-2008 sources for post-crisis regulations
- **Misinterpretation:** correct quote but wrong interpretation
- **Cherry-picking:** selecting only sources that support the claim
- **Assumption errors:** correct formula but wrong assumptions (e.g., ignoring dividends)

## 5. Escalation paths

| Issue | Escalation | Timeline |
|---|---|---|
| Formula error | Subject matter expert (quant) | 24 hours |
| Code error | Software engineer + quant | 48 hours |
| Regulatory error | Compliance officer | 72 hours |
| Historical error | Subject matter expert (historian) | 1 week |
| Unverifiable claim | Division owner | 1 week |

## 6. Quality metrics

Track fact-checking effectiveness:
- **Claims checked per document:** target ≥ 5 critical claims
- **Verification rate:** % of claims successfully verified
- **Error rate:** % of claims found incorrect
- **Time to verify:** average time per claim
- **Re-check rate:** % of documents requiring re-audit after fixes

## 7. References

- Internal: `41_QUALITY_AUDITS/02_CONTENT_QUALITY_RUBRIC.md` (scoring framework)
- IFLA Guidelines on Fact-Checking (adapted for technical content)
- ACM/IEEE peer review standards
- ISO 9001:2015 clause 7.5 (documented information)
