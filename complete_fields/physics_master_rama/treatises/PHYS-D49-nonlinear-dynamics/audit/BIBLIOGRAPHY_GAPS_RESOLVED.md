---
title: "PHYS-D49 BIBLIOGRAPHY GAPS — RESOLUTION AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D49-nonlinear-dynamics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
---
# PHYS-D49 BIBLIOGRAPHY GAPS — RESOLUTION AUDIT

Date: 2026-11-24. Scope: primaries cited via secondary sources, flagged in
SESSION CONTINUITY RECORDs of `installments/PHYS-D49-Inst-03.md` (end) and
`installments/PHYS-D49-Inst-04.md` (end), plus `00_metadata.json`
`known_limitations`. All additions appended to `plan/BIBLIOGRAPHY.md` as
Tier 5, entries #116–#139 (next available keys; existing numbering ends at
#115). No installment files or `00_metadata.json` were modified.

## Gap list collected

From Inst-04 continuity record + metadata known_limitations:
Koopman & von Neumann 1931/32; Perron 1931; Ulam 1960; Brudno 1978;
Furstenberg–Kifer; Grassberger (algorithmic-entropy/KS-entropy estimation);
Tucker CAP; interval-arithmetic literature; Koopman-DMD
(Rowley/Kutz/Brunton/Mezić); Hairer symplectic integrators; Temam;
Mackey–Glass/Ikeda.

From Inst-03 known-limitations:
§3.12 SNA "original 1984 PRL" not in bibliography; Abrams–Strogatz chimera
and Heller scars cited via secondary sources (flagged).

## Added keys (verified)

| Key | Work | Resolution of |
|-----|------|---------------|
| #116 | Koopman 1931, PNAS 17(5), 315–318, DOI 10.1073/pnas.17.5.315 | Koopman & von Neumann 1931/32 |
| #117 | Koopman & von Neumann 1932, PNAS 18(3), 255–263, DOI 10.1073/pnas.18.3.255 | Koopman & von Neumann 1931/32 |
| #118 | von Neumann 1932, Ann. of Math. 33(3–4), 587–642/789–839 | Koopman & von Neumann 1931/32 |
| #119 | Perron 1930, Math. Z. 32, 703–728, DOI 10.1007/BF01194662 | Perron 1931 (see note) |
| #120 | Brudno 1978 announcement + 1982 Trudy Mosk. Mat. Obšč. 44, 124–149 | Brudno 1978 |
| #121 | Furstenberg & Kesten 1960, Ann. Math. Statist. 31, 457–469 | Furstenberg–Kifer cluster |
| #122 | Furstenberg & Kifer 1983, Israel J. Math. 10, 12–32 | Furstenberg–Kifer cluster |
| #123 | Ulam 1961, Proc. 4th Berkeley Sympos. III, 315–320 | Ulam 1960 (see note) |
| #124 | Grassberger & Procaccia 1983, Phys. Rev. A 28, 2591–2593 | Grassberger algorithmic-entropy |
| #125 | Tucker 2002, Found. Comput. Math. 2(1), 53–117 | Tucker CAP |
| #126 | Moore, *Interval Analysis*, Prentice-Hall 1966 | interval arithmetic |
| #127 | Neumaier, *Interval Methods for Systems of Equations*, CUP 1990 | interval arithmetic |
| #128 | Rowley, Mezić, Bagheri, Schlatter & Henningson 2009, J. Fluid Mech. 641, 115–127 | Koopman-DMD |
| #129 | Mezić 2005, Nonlinear Dyn. 41, 309–325 | Koopman-DMD |
| #130 | Mezić 2013, Annu. Rev. Fluid Mech. 45, 357–378 | Koopman-DMD |
| #131 | Kutz, Brunton, Brunton & Proctor, *Dynamic Mode Decomposition*, SIAM 2016 | Koopman-DMD |
| #132 | Brunton, Proctor & Kutz 2016, PNAS 113(15), 3932–3937 | Koopman-DMD (DMD/SINDy cluster) |
| #133 | Hairer, Lubich & Wanner, *Geometric Numerical Integration*, Springer SSCM 31, 2002/2006 | Hairer symplectic integrators |
| #134 | Temam, *Infinite-Dimensional Dynamical Systems*, Springer AMS 68, 1988/1997 | Temam inertial manifolds |
| #135 | Grebogi, Ott, Pelikan & Yorke 1984, Physica D 13, 261–268 | SNA original (Inst-03 §3.12) |
| #136 | Abrams & Strogatz 2004 PRL 93, 174102 + 2006 IJBC 16(1), 21–37 | Abrams–Strogatz chimera |
| #137 | Heller 1984, Phys. Rev. Lett. 53, 1515–1518 | Heller scars |
| #138 | Mackey & Glass 1977, Science 197(4300), 287–289 | Mackey–Glass |
| #139 | Ikeda 1979, Optics Commun. 30(2), 257–261 | Ikeda |

## Notes on flagged items with caveats

- **Perron 1931 → Perron 1930.** Secondary chaos literature cites "Perron
  1931," but no Perron journal paper dated 1931 matching this flag could be
  verified (Math. Z. 33 TOC checked; zbMATH author page lists Perron's 1931
  papers elsewhere). The standard Perron-effect citation — Leonov &
  Kuznetsov, and chaos-history sources — is O. Perron, "Die
  Stabilitätsfrage bei Differentialgleichungen," Math. Z. 32 (1930),
  703–728, DOI 10.1007/BF01194662. Entered as #119 with an explicit year
  caveat; installments citing "Perron 1931" may want a footnote correction.
- **Ulam 1960 — UNVERIFIED as cited.** The suspected citation "Ulam, S. M.,
  'Studies in statistical mechanics V: The ergodic theorem,' Proc. Natl.
  Acad. Sci. USA 46 (1960), 417–421" could not be confirmed (PNAS page
  blocked; Ulam's complete bibliography at LANL/bibnet does not contain it).
  Resolved conservatively with Ulam's verified dynamical-systems paper
  "On some statistical properties of dynamical systems," Proc. 4th Berkeley
  Sympos. III (conference June 1960, pub. 1961, pp. 315–320) as #123.
  Parent agent may wish to re-verify the PNAS citation before relying on it.
- **SNA (Inst-03 §3.12).** The flag said "SNA original 1984 PRL"; verification
  shows the canonical SNA paper is Grebogi–Ott–Pelikan–Yorke, *Physica D* 13
  (1984), 261–268 — entered as #135. Treatise text still says "PRL"; flagged
  for future errata review (not modified per task constraints).
- **"Grassberger algorithmic-entropy"** was interpreted as the KS-entropy
  estimation paper (Grassberger & Procaccia, Phys. Rev. A 28, 1983) → #124.
  If a different Grassberger item was intended (e.g., his 1978/1986
  algorithmic-complexity papers), it remains open — see remaining gaps.
- **Furstenberg–Kifer** resolved as the two verified primary works
  (Furstenberg & Kesten 1960; Furstenberg & Kifer 1983) → #121/#122.
  Kifer's 1986 monograph (*Ergodic Theory of Random Transformations*,
  Birkhäuser, Progress in Probability 10) was not added (year detail not
  separately verified in this pass).

## Remaining gaps (not resolved this pass)

- Exact "Perron 1931" citation — pending parent review of year discrepancy.
- PNAS "Ulam 1960" — unverified; keep #123 as proxy.
- Specific Grassberger algorithmic-complexity/entropy paper identity
  (1978 "Information and self-organization" contribution vs. 1986 IJP
  "Toward a quantitative theory of self-generated complexity" — both real
  but neither confirmed as the flagged referent).
- Kifer's random-transformations monograph (year/series unverified here).
- Koopman–von Neumann follow-up details for specific claims (Ann. of Math.
  1932 parts) are covered by #118 but page-level usage checks deferred.
- All other flagged items resolved; no fabricated entries added.

---

# SECOND PASS — audit-stage priority primaries (2026-11-24)

Scope: resolves audit finding D-1 / erratum E-6 (`audit/PHYS-D49_AUDIT.md`) —
the ~15–20 highest-load-bearing flagged primaries recommended for Tier-5 keys,
plus the FPU primary needed by erratum E-3. All additions appended to
`plan/BIBLIOGRAPHY.md` as keys **#140–#156**. Verified against publisher/DOI
records via web search on 2026-11-24.

## Keys added (#140–#156) and the flags they resolve

| Key | Work | Resolves |
|-----|------|----------|
| #140 | Bohigas–Giannoni–Schmit 1984, PRL 52, 1–4 + J. Physique Lett. 45, L-991–L-994 | BGS conjecture — most-cited quantum-chaos primary; flags in Inst-02 §2.15, Inst-03 §3.15, Inst-05 §5.10, Inst-06 §6.7, Inst-10 §10.1 |
| #141 | Sparrow, *The Lorenz Equations*, Springer AMS-41, 1982 | "Sparrow 1982, cited via Ott/Cvitanović" (Inst-02 §2.9/§2.17; Inst-09 §7.9) |
| #142 | Moore et al. 1995, PRL 75, 4598–4601 | kicked-rotor atom-optics experiment (Inst-08 §8.4; Inst-09 §8.4/§14.3.3) |
| #143 | Chua 1984, IEEE Trans. Circuits Syst. CAS-31(8), 1829–1833 (+ Chua–Komuro–Matsumoto 1986 double-scroll proof noted) | Chua original circuit papers (Inst-05 §5.1; Inst-09 §8.3; Inst-12 §14.3.2). Audit suggested "Chua 1983/1992"; the canonical first circuit-chaos paper is the 1984 CAS paper; 1992 = Chua's "A zoo of strange attractors" review — see caveats below |
| #144 | Ott–Antonsen 2008, Chaos 18, 037113 | Ott–Antonsen ansatz (Inst-05 §5.11; Inst-09 §9.5; Inst-10 §10.13) |
| #145 | Pecora–Carroll 1998, PRL 80, 2109–2112 | MSF paper beyond #31 (Inst-05 citation-convention note; Inst-09 §9.5) |
| #146 | Winfree 1967, J. Theor. Biol. 16, 15–42 | Winfree phase-response/entrainment (via Izhikevich #113 flags) |
| #147 | Wisdom & Holman 1991, Astron. J. 102, 1528–1538 | planetary symplectic integrations (Inst-08 §8.5.1; Inst-09 §8.5.1) |
| #148 | Sussman & Wisdom 1992, Science 257, 56–62 | Pluto chaotic orbit — canonical Pluto-chaos attribution (Inst-09 §7.10.3, §8.5.1; Inst-12 §14.3.4) |
| #149 | Laskar 1989, Nature 338, 237–238 + Laskar 1994, A&A 287, L9–L12 | Mercury/inner-planet chaos (Inst-09 §7.10.2/§8.5.2; Inst-12 §14.3.4) |
| #150 | Fishman–Grempel–Prange 1982, PRL 49, 509–512 | dynamical localization / kicked rotor (Inst-10 §10.1.3/§10.3) |
| #151 | Wigner 1958, Ann. Math. (2) 67, 325–327 | RMT origin (audit listed "Wigner 1951–59"; canonical symmetric-matrix-spacing paper is 1958 — see caveats) |
| #152 | Dyson 1962, J. Math. Phys. 3, 1199–1215 | "The threefold way" GOE/GUE/GSE (Inst-10 §10.1) |
| #153 | Berry–Tabor 1977, Proc. Roy. Soc. A 356, 375–394 | integrable-side level statistics (Inst-10 §10.1) |
| #154 | Nicholson–Bailey 1935, J. Anim. Ecol. 4, 132–178 | host–parasitoid model (Inst-09 §7.9/§9.9) |
| #155 | Hastings 1997, PNAS 94, 3993–3996 | population-dynamics chaos review (Inst-09 §7.9/§9.9; Inst-12 §14.3) |
| #156 | Fermi–Pasta–Ulam–Tsingou 1955, LA-1940 | FPU problem (erratum E-3; Inst-02 §2.17 passing mention) |

## Caveats and corrections to the audit's suggested key list

- **Wigner:** audit suggested "Wigner 1955/1957". The canonical
  random-matrix-spacing primary is Wigner, *Annals of Mathematics* (2) 67(2)
  (1958), 325–327 ("On the statistical distribution of the roots of certain
  symmetric matrices"). Entered as #151 with the 1958 date; Wigner's 1951
  Annals paper covers a different ensemble context and was not needed.
- **Chua:** audit suggested "Chua 1983/1992". Verified canonical keys are
  Chua 1984 (CAS-31, complex oscillations — the circuit's chaos paper) and
  Chua–Komuro–Matsumoto 1986 (double-scroll proof). 1992 refers to Chua's
  "A zoo of strange attractors" IEEE TCS review, not added (secondary-sourced
  already). If a specific 1983 or 1992 paper was intended at a flagged site,
  it remains formally waived.
- **Wisdom/Laskar Pluto vs Mercury:** the canonical Pluto-chaos citation is
  Sussman & Wisdom 1992 (Science) built on Wisdom & Holman 1991 (AJ);
  "Wisdom 1987" could not be verified as a distinct chaos paper and was not
  added — Mercury chaos is Laskar's (1989 Nature; 1994 A&A), not Wisdom's.
- **Ruelle & Yorke 1980:** audit A-8 noted "Ruelle & Yorke 1980" is absent
  from the bibliography. Web verification found no such joint paper; the
  actual 1980 primary is Ruelle, D., "Strange attractors," *The Mathematical
  Intelligencer* 2(3) (1980), 126–137, DOI 10.1007/BF03023053. **Not added**
  as a numbered key (single-use MINOR item); recorded here so the errata
  installment can cite it descriptively. If a joint Ruelle–Yorke work was
  intended, it remains waived/unverified.

## Formal waivers (rest of §15.2 list)

All remaining §15.2 flagged-secondary primaries are **waived as
secondary-sourced** — see the waiver paragraph appended to
`plan/BIBLIOGRAPHY.md` (after #156). Items explicitly waived include: MSS
bound, SYK originals, holographic-chaos primaries, Deutsch/Srednicki ETH,
Swinney/Gollub + Arecchi/Weiss experiments, Field–Noyes/FKN + Showalter BZ
primaries, Guevara cardiac papers, Gottwald–Melbourne 0–1 test, Fraser–Swinney,
Kennel–Brown–Abarbanel, Eckmann 1987, Theiler surrogates, Kantz–Schreiber,
Cuomo–Oppenheim, Conley–Koon, Haus–Kao, Turner MBS, Jaeger/Hermans,
Rom-Kedar, Zaslavsky, Gómez-Gardeñes, econophysics primaries, SOC reviews,
ML/network-chaos-control literature, quantum-graph/arithmetic-QC niche items,
Conway's Game of Life, Bak–Tang–Wiesenfeld, Boldrighini–Keane–Lebowitz,
Aref, Berti–Bolle, Gleick 1987, Lozi/Misiurewicz, Rössler/Sprott,
Chenciner, higher-dimensional KAM/Brjuno work, Kifer monograph,
Grassberger algorithmic-complexity papers, exact "Perron 1931" and "Ulam 1960
PNAS" citations (documented unresolved in first pass above).
