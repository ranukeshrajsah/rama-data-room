---
title: "PHYS-D05 — ERRATA 01 (post-audit corrections)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D05-foundations-philosophy/installments/PHYS-D05-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Authority:** `audit/PHYS-D05_AUDIT.md` §F (ERRATA F-1–F-10)"
protocol: "`standards/STANDARDS_ADDENDUM.md` S4 — corrections applied as dated"
scope_of_this_pass: "all ten errata items. Items F-1–F-3 (MODERATE) are"
---
# PHYS-D05 — ERRATA 01 (post-audit corrections)

**Date:** 2026-11-24 · **Authority:** `audit/PHYS-D05_AUDIT.md` §F (ERRATA F-1–F-10)
**Protocol:** `standards/STANDARDS_ADDENDUM.md` S4 — corrections applied as dated
correction notes; **no installment prose was silently rewritten**. This file is
authoritative for the corrections below. Status of the treatise remains
`audited_with_flags`, ready for re-audit.

**Scope of this pass:** all ten errata items. Items F-1–F-3 (MODERATE) are
resolved by canonical-instance designation, a dated supplement paragraph, and a
citation-mapping table respectively; F-4–F-10 (MINOR) are resolved by exact
corrections recorded here. No installment file was edited; where a correction
would touch prose, the corrected text is supplied below for a future
tag-level/patch pass.

---


![PHYS-D05 Foundations and Philosophy of Physics: Entropy of free expansion ΔS=k_B ln(V₂/V₁)](assets/plots/entropy_mixing.png) <!-- asset:PHYS-D05-entropy_mixing.png -->
## E-1 (audit F-1, MODERATE) — Duplicated Poisson worked example

**Problem.** The same worked example — Poisson counting experiment, n = 9
observed, λ₀ = 4.0 vs λ₁ = 9.0 (or λ₂ = 9.0), BF ≈ 10, posterior ≈ 0.91 —
appears twice: **Inst-04 §4.2.3 "Worked example 3"** (dark-matter-detector
framing) and **Inst-05 §6.4.3 "Worked example — Bayesian confirmation of a
Poisson rate"** (photon-arrival framing).

**Ruling.** **Inst-05 §6.4.3 is the canonical instance.** It is the fuller
treatment: it carries the Jeffreys-scale caveat ("moderate" evidence, not
decisive), the dimensional unit check (λ in s⁻¹ vs dimensionless n), and the
explicit link to the likelihood principle. Inst-04 §4.2.3's instance is
arithmetically identical and remains correct, but is hereby designated a
**condensed preview**, not an independent example.

**Cross-references (to be honored by readers and any future patch pass):**

- Inst-04 §4.2.3 Worked example 3 → *see also Inst-05 §6.4.3 (canonical)*.
- Inst-05 §6.4.3 → *condenses the same calculation introduced in Inst-04
  §4.2.3; this instance is authoritative*.
- Both examples' arithmetic was independently verified by the audit (BF =
  0.1318/0.0132 ≈ 10.0; P(H|9) = 10/11 ≈ 0.91) — **no numerical correction is
  required**; only the duplication note.

**Suggested minimal patch (optional, non-silent — apply only as a dated edit):**
append one line to Inst-04 §4.2.3 Worked example 3: "*(This case is developed
in full at Inst-05 §6.4.3, which is the canonical instance.)*" and one line to
Inst-05 §6.4.3: "*(Arithmetic previewed at Inst-04 §4.2.3; this instance is
canonical.)*"

---

## E-2 (audit F-2, MODERATE) — Goodman's new riddle of induction (grue) / projectibility

**Problem.** Confirmation-theory coverage (§4.2.4, Inst-04) treats tacking,
old evidence, and ravens, but omits Goodman's new riddle of induction — the
canonical projectibility problem — despite §6.4.4 (Inst-05) already invoking
"projectibility" as the standard ravens response (see note below) and Part 10
using projectibility of emergent patterns (§7.4.3, Inst-06).

**Resolution: dated supplement paragraph (authoritative).** The following
paragraph is hereby added to the corpus as the authoritative treatment,
attached logically to **Inst-04 §4.2.4** (immediately after the existing
paradoxes paragraph) and cross-referenced from **Inst-05 §6.4.4**:

> **The new riddle of induction (Goodman).** Goodman (*Fact, Fiction, and
> Forecast*, 1955) observed that for any finite set of observed emeralds, all
> of which are green, the predicate "grue" — "green before time t, blue
> thereafter" — is *also* confirmed by the same evidence: every observed
> emerald is grue (it is green and the present precedes t). "All emeralds are
> green" and "all emeralds are grue" are projectively equivalent on past
> evidence yet make contradictory predictions about emeralds after t. The
> problem is therefore not confirmation *per se* but **projectibility**: which
> predicates are lawlike candidates for induction? Standard responses: (a)
> *natural-kind restriction* — only predicates entrenched by past projection
> success are projectible (Goodman's own answer, later refined by Quine);
> (b) *Bayesian/likelihood weighting* — grue-style predicates assign low
> prior probability because they require conspiratorial coincidences across
> unrelated domains (cf. the "grue versus green" analysis in the Bayesian
> confirmation literature); (c) *theory-laden confirmation* — a predicate is
> projectible only relative to a background theory that makes it natural
> (connecting to theory choice, §3.3.6/§9). For physics the stakes are
> concrete: whether a newly measured regularity is a candidate *law* or a
> mere curve-fit pattern is a projectibility judgment, and the pessimistic
> induction (§10) is in part the claim that past projectibility success does
> not guarantee future projectibility of the same kind. [Level C — the
> problem and its standard responses are canonical; which resolution is
> correct is a live philosophical dispute.] *(Bibliographic note: Goodman
> 1955 and a SEP "Confirmation" entry are recommended additions to
> `plan/BIBLIOGRAPHY.md` as B130+ at the next gap pass; no key is asserted
> here to avoid fabricating an entry.)*

**Correction to Inst-05 §6.4.4 (minor, recorded here):** the phrase "the
ravens paradox is dissolved by *projectibility*" misattributes the response —
projectibility is Goodman's grue response; the standard ravens "dissolution" is
the Bayesian observation that "all ravens are black" and "all non-black things
are non-ravens" are the *same* hypothesis (contrapositive equivalence), not a
projectibility claim. **Corrected reading:** "the ravens paradox is dissolved
by recognizing contrapositive equivalence (the two formulations are the same
hypothesis); projectibility concerns Goodman's grue problem (§4.2.4 erratum
E-2), which is distinct." No installment edit made; this erratum is
authoritative.

---

## E-3 (audit F-3, MODERATE) — Citation-mapping table for 16 defined-but-uncited keys

**Problem.** Keys B104–B107, B109–B110, B112–B113, B115–B116, B118–B119,
B122–B123, B127–B128 are defined in `plan/BIBLIOGRAPHY.md` but never cited
in-text, although the corresponding works are named and discussed.

**Resolution.** Per the audit's recommendation ("no prose changes needed
beyond citation tags"), the authoritative fix is the tag-attachment map below.
A mechanical pass may apply these tags as dated citation-only edits; until
then, this table *is* the citation record. Suggested anchor = the sentence
where the work is already named.

| Key | Work (short) | Installment § (line) | Suggested citation anchor | Suggested tag |
|-----|--------------|----------------------|---------------------------|---------------|
| B104 | Kepler, *Astronomia Nova* (1609), *Harmonices Mundi* (1619) | Inst-01 §2.4.3 (~L245) | "…discovered, in 1609 (*Astronomia Nova*) and 1619 (*Harmonices Mundi*), the three laws" | [D05-B104] |
| B105 | Galileo, *Dialogo* (1632), *Discorsi*/*Two New Sciences* (1638) | Inst-01 §2.4.4 (~L268) | §2.4.4 body: Galileo's *Dialogo* and *Discorsi* are the named primary works for the section's claims | [D05-B105] |
| B106 | Descartes, *Discours de la méthode* (1637), *Principia Philosophiae* (1644) | Inst-01 §2.4.5 (~L281) | "His *Discourse on Method* (1637) and *Principles of Philosophy* (1644) established:" | [D05-B106] |
| B107 | Huygens, *De motu corporum ex percussione* (1703 posth.) | Inst-01 §2.4.6 (~L291–298) | Huygens bullet: "rigorous mechanics of collisions (*De motu corporum ex percussione*, published posthumously)" | [D05-B107] |
| B109 | Herschel, *Preliminary Discourse* (1830) | Inst-02 §2.6.7 (~L114) | "John Herschel's *Preliminary Discourse* (1830) defended a Baconian-inductive method…" | [D05-B109] |
| B110 | Ampère, *Essai sur la philosophie des sciences* (1834/1843) | Inst-02 §2.6.7 (~L114) | "André-Marie Ampère's *Essai sur la philosophie des sciences* (1834–43) attempted…" | [D05-B110] |
| B112 | Maxwell, 1865 paper + *Treatise* (1873) | Inst-02 §2.6.2 (~L80–88) | "James Clerk Maxwell's 1865 paper 'A Dynamical Theory…' and the *Treatise* (1873) unified…" | [D05-B112] |
| B113 | Helmholtz, *Über die Erhaltung der Kraft* (1847) | Inst-02 §2.6.3 (~L90) | "His *Über die Erhaltung der Kraft* (1847) — published independently of Joule, Mayer, and Colding —" | [D05-B113] |
| B115 | *Encyclopédie* (Diderot & d'Alembert, 1751–1780) | Inst-02 §2.5.2 (~L56) | "encyclopedic consolidation (the *Encyclopédie*, 1751–72)" | [D05-B115] |
| B116 | Hertz, *Die Prinzipien der Mechanik* (1894; Eng. tr. 1899) | Inst-02 §2.6.4 (~L94–96) | "Heinrich Hertz's *Principles of Mechanics* (1894) was a deliberately positivist mechanics" | [D05-B116] |
| B118 | Einstein, "Was ist die Relativitätstheorie?" (*The Times*, 28 Nov 1919) | Inst-02 §2.7.1 (~L156) | "…the distinction Einstein made explicit in his 1919 'Heuristics' essay" → resolves to B118 | [D05-B118] |
| B119 | Bohr, Como lecture / *Nature* 121 (1928) 580–590 | Inst-02 §2.7.4 (~L176) | "**Complementarity** (1927 Como lecture) held that…" | [D05-B119] |
| B122 | Einstein–Podolsky–Rosen, *Phys. Rev.* 47 (1935) 777–780 | Inst-02 §2.7.2 (~L166) | "His 1935 EPR paper — arguing quantum mechanics is incomplete —" | [D05-B122] |
| B123 | Dirac, "The Cosmological Constants," *Nature* 139 (1937) 323 | Inst-04 §4.7.3 (~L325); also Inst-02 §2.7.7 (~L188) | "Dirac's *large numbers hypothesis* (1937) speculated…" | [D05-B123] (anchor §4.7.3 per bibliography annotation; §2.7.7 optional second tag) |
| B127 | Shannon, "A Mathematical Theory of Communication," *BSTJ* 27 (1948) | Inst-04 §4.5.1 (~L289) | "Shannon's entropy H(X) = −Σ p(x) log p(x) measures…" | [D05-B127] |
| B128 | Gödel, completeness paper, *Monatsh. Math. Physik* 37 (1930) | Inst-04 §4.2 (~L220) | "Gödel's completeness theorem says the two coincide for first-order logic" | [D05-B128] |

**Note on composite citations:** B31 was a false positive (cited via
`[D05-B30, B31]` composites); B60/B70 remain uncited per the audit but are
outside this errata's 16-key scope — flag for the next bibliography pass.
BIBLIOGRAPHY.md annotations already point at the §-anchors listed above, so
the tags are verifiable against `plan/BIBLIOGRAPHY.md` entries 101–129.

---

## E-4 (audit F-4, MINOR) — Inst-04 header word-count placeholder

**Location:** `installments/PHYS-D05-Inst-04.md` line 14.
**Current (erroneous):** `ACTUAL WORD COUNT: FILLED AFTER MEASUREMENT (wc -w; see continuity record)`
**Correction:** true measured count is **9,402** (`wc -w`; agrees with
`00_metadata.json` and the session continuity record). Corrected header value:
`ACTUAL WORD COUNT: 9,402 (this installment; measured by wc -w; cumulative total in continuity record)`
Apply as a dated header patch at next edit pass; metadata already correct.

## E-5 (audit F-5, MINOR) — Inst-06 header word-count mismatch

**Location:** `installments/PHYS-D05-Inst-06.md` lines 13–14.
**Current (erroneous):** `ACTUAL WORD COUNT: 12,695` (and "actual 12,695" in
the target-count line).
**Correction:** true `wc -w` count is **12,815** — metadata and continuity
records already use 12,815; only the header is wrong. Corrected values:
line 13 "actual 12,815", line 14 "ACTUAL WORD COUNT: 12,815 (this installment;
measured by wc -w; cumulative total in continuity record) — ~28% over the
~10,000 TOC estimate for 6b+7; deviation flagged in continuity record".

## E-6 (audit F-6, MINOR) — Boltzmann "Moon" paraphrase

**Location:** `installments/PHYS-D05-Inst-02.md` §2.6.8, line 120.
**Current:** `His famous retort — "Do you believe in the Moon?" — is the realist intuition…`
**Correction:** the quoted wording is a popularized paraphrase. Boltzmann's
documented formulation (1895 lecture / *Populäre Schriften*) is closer to:
denying the reality of atoms while accepting the reality of the Moon's
existence is inconsistent — the atoms are no less real for being unobserved
directly. **Corrected text:**
> "His documented retort — that denying the reality of atoms while accepting
> the reality of the Moon is inconsistent, since the atoms are no less real
> for being unobserved — is the realist intuition that successful theories
> commit us to their entities. (The often-quoted 'Do you believe in the
> Moon?' is a later popularization of this point.)"

## E-7 (audit F-7, MODERATE→MINOR) — Newtonian–Lorentzian equivalence overstated

**Location:** `installments/PHYS-D05-Inst-06.md` §7.3.3 "Empirical equivalence",
line 229.
**Current:** `The two theories are empirically equivalent *for electrodynamics*; they diverge only when mechanics is included, where Einstein's theory predicts different results (the twin paradox, the Sagnac effect).`
**Correction:** soften to acknowledge that fully developed Lorentz ether
theory (LET) can be made predictively equivalent to SR at the cost of
dynamical conspiracies, and that residual analyses (e.g., rotating frames)
dispute strict equivalence:
> "The two theories are empirically equivalent *for electrodynamics* to within
> the precision of pre-1905 tests. Whether they remain equivalent once
> mechanics is included is itself contested: a fully developed Lorentz ether
> theory can be made predictively equivalent to special relativity at the
> cost of conspiratorial dynamical assumptions (length contraction as a
> dynamical effect requiring fine-tuned forces), and some analyses argue
> residual differences survive, e.g., in rotating frames — the standard
> textbook claim that they 'diverge only when mechanics is included' is a
> simplification. [Level C — kept; the equivalence question is live.]"

## E-8 (audit F-8, MINOR) — Typo and constant harmonization

1. **Stray space:** `installments/PHYS-D05-Inst-05.md` §5.4.2, line 118 —
   `a " Gestalt switch"` → `a "Gestalt switch"`. (Typo fix only; no prose
   change.)
2. **Entropy constant mismatch:** `installments/PHYS-D05-Inst-06.md` §7.8.2
   body (line 355) already reads **8.314 J/K × 0.693 = 5.76 J/K** (correct);
   the *session continuity record* (line 388) reads `8.32 × 0.693 = 5.76
   J/K` with "earlier '8.30' corrected to 8.32". **Harmonized value: 8.314**
   J/K (R = 8.314 J·mol⁻¹·K⁻¹, CODATA-consistent; the 8.32 in the continuity
   record is a transcription slip — the body and result 5.76 J/K are
   unaffected). Corrected continuity phrase: `= 8.314 × 0.693 = 5.76 J/K`.

## E-9 (audit F-9, MINOR) — "Explanation of laws" coverage note

**Location:** logical home is Inst-07 §10.7 (explanation frameworks) /
Inst-08 §14.2.5 (limitations). **Resolution (dated note, no new prose):**
explanation *of laws* (Salmon's/Kitcher's problem of what explains
lawlike regularities themselves, as distinct from explaining events by laws)
is subsumed under this treatise's **family-of-accounts verdict** on
explanation (§6.9): no single model (DN, unificationist, causal-mechanical,
pragmatic) is endorsed as exhaustive, and law-explanation inherits that
pluralism. Part 10.7 already treats the adjacent problems (symmetry as
explanation vs. description; laws as phenomena vs. necessities). **Status:
accepted as documented limitation** — no dedicated subsection added; flag
retained in `00_metadata.json` known_limitations if desired.

## E-10 (audit F-10, MINOR) — Stale gap-note in `BIBLIOGRAPHY_GAPS_RESOLVED.md`

**Location:** `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` lines 95–97 ("Remaining
gaps" item 5).
**Current (stale):** "`00_metadata.json` `references` field still says '100
entries planned' — now 129; not updated per task constraint."
**Correction:** the note is obsolete — `00_metadata.json` `references`
already reads "plan/BIBLIOGRAPHY.md (129 entries; gap-fill B101–B129 added
2026-11-24)" (verified at audit time). **Corrected status line:**
> "5. ~~`00_metadata.json` `references` field still says '100 entries
> planned'~~ — RESOLVED: metadata was updated to '129 entries' on
> 2026-11-24; this note retained for the record only."
Recommend applying this one-line status update to the gap doc at next edit
pass (it is an audit-side file, not installment prose).

---

## Status after this errata pass

| Erratum | Disposition |
|---|---|
| F-1 duplicated Poisson example | Canonical instance designated (Inst-05 §6.4.3); cross-refs specified (E-1) |
| F-2 Goodman/grue | Supplement paragraph supplied as authoritative text (E-2); projectibility misattribution in §6.4.4 corrected by note |
| F-3 uncited keys | Citation-mapping table for all 16 keys (E-3); tag-application deferred to a dated patch pass |
| F-4 Inst-04 header | True count 9,402 recorded (E-4) |
| F-5 Inst-06 header | True count 12,815 recorded (E-5) |
| F-6 Boltzmann paraphrase | Corrected wording supplied (E-6) |
| F-7 Lorentzian equivalence | Softened wording supplied (E-7) |
| F-8 typo + constant | Exact fixes specified (E-8) |
| F-9 explanation of laws | Documented as subsumed limitation (E-9) |
| F-10 stale gap note | Obsolete-note status specified (E-10) |

**Remaining for a future dated patch pass (optional, non-blocking):** apply
the citation tags in E-3, the header corrections in E-4/E-5, the prose patches
in E-1/E-2/E-6/E-7/E-8, and the gap-doc line in E-10 — all as dated edits
consistent with S4. None requires content re-audit beyond confirming the
patches match this file.
