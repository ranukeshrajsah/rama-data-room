---
title: "PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D49-nonlinear-dynamics/installments/PHYS-D49-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D49
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 49
version: "1.1 (errata series, ERRATA-01)"
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
protocol: "standards/STANDARDS_ADDENDUM.md S4 — corrections are"
---
# PHYSICS DOMAIN 49 — NONLINEAR DYNAMICS AND CHAOS THEORY

```
DOCUMENT ID:            PHYS-D49
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          49
DOCUMENT TYPE:          Treatise — ERRATA INSTALLMENT (dated corrections)
VERSION:                1.1 (errata series, ERRATA-01)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
PROTOCOL:               standards/STANDARDS_ADDENDUM.md S4 — corrections are
                        dated notes, never silent edits to audited prose
SOURCE AUDIT:           audit/PHYS-D49_AUDIT.md (findings A-1–A-12,
                        C-1–C-5, D-1–D-2; errata list E-1–E-8; verdict
                        audited_with_flags)
BIBLIOGRAPHY RECORD:    audit/BIBLIOGRAPHY_GAPS_RESOLVED.md (second pass,
                        keys #140–#156; waivers documented)
COMPLETION STATUS:      ERRATA APPLIED — ready for re-audit
```

**Purpose.** This file applies the audit's recommended corrections (ERRATA
E-1–E-8) as dated, verifiable notes, plus dated supplements for the two
coverage gaps (FPU problem; Hénon–Heiles/Sitnikov exemplars). **No installment
prose has been rewritten**; each entry records the original claim, its
location, the correct value/formula with derivation/verification, the evidence
level, and the affected file. Readers should treat the corrected values below
as authoritative over the printed installment text.

**Bibliography changes applied:** `plan/BIBLIOGRAPHY.md` gained Tier-5 keys
**#140–#156** (BGS 1984; Sparrow 1982; Moore et al. 1995; Chua 1984 +
Chua–Komuro–Matsumoto 1986; Ott–Antonsen 2008; Pecora–Carroll 1998;
Winfree 1967; Wisdom–Holman 1991; Sussman–Wisdom 1992; Laskar 1989/1994;
Fishman–Grempel–Prange 1982; Wigner 1958; Dyson 1962; Berry–Tabor 1977;
Nicholson–Bailey 1935; Hastings 1997; Fermi–Pasta–Ulam–Tsingou 1955) and a
formal-waiver paragraph covering the remainder of the §15.2 flagged list.
Details and caveats: `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (second pass).

---


![PHYS-D49 Nonlinear Dynamics and Chaos Theory: Lorenz attractor (σ=10, ρ=28, β=8/3) — x–z projection](assets/plots/lorenz.png) <!-- asset:PHYS-D49-lorenz.png -->
## ERRATA-01 — dated corrections (2026-11-24)

### E-1 (MAJOR) — Chua circuit nonlinearity f(x): sign/prefactor error

- **Original claim:** Inst-05 §5.1, equation **E5.3** (line ~84) and the
  equation-index row (line ~234):
  `f(x) = (m₁ − m₀)/2·(|x + 1| − |x − 1|) + m₁x`.
- **Location:** `installments/PHYS-D49-Inst-05.md` §5.1/E5.3 (propagates to
  §7.2.6, §9.4, and the §13.2.1 catalog row in Inst-12).
- **Correction — correct form:** the standard Chua piecewise-linear function
  (Kennedy normalization) is

  `f(x) = m₁x + (m₀ − m₁)/2·(|x + 1| − |x − 1|)`

  equivalently `f(x) = m₀x` for |x| ≤ 1 and `f(x) = m₁x ± (m₀ − m₁)` for
  |x| ≷ 1 (upper sign for x > 1).
- **Verification (derivation):** for |x| < 1, |x+1| − |x−1| = 2x, so the
  corrected form gives slope `m₁ + (m₀ − m₁) = m₀`. With the stated classic
  parameters m₀ = −1/7, m₁ = 2/7 the inner-region slope is **m₀ = −1/7** —
  the required *negative resistance*. The printed form gives inner slope
  `(m₁ − m₀) + m₁ = 2m₁ − m₀ = 4/7 + 1/7 = 5/7` (positive), so the circuit as
  written cannot produce the double-scroll attractor. Parameter set
  (α ≈ 9–15.6, β ≈ 100–14.7, m₀ = −1/7, m₁ = 2/7) is the standard
  Chua/Chua–Komuro–Matsumoto normalization and is retained unchanged; only
  the f(x) prefactor/sign was wrong.
- **Evidence level:** Level A (the corrected form is the canonical published
  equation; verifiable in Chua 1984 CAS-31 [#143], Chua–Komuro–Matsumoto 1986
  [#143], and every textbook treatment).
- **Affected file:** `installments/PHYS-D49-Inst-05.md` (read E5.3 with this
  correction); `installments/PHYS-D49-Inst-12.md` §13.2.1 (same fix).
  Original prose left unedited per S4.

### E-2 (MAJOR) — Lorenz Lyapunov-exponent unit convention harmonized

- **Original claims:**
  (a) Inst-02 §3.5: λ₁ ≈ 0.906 *per Lorenz time unit*, with "≈5 days per time
  unit" → t* ≈ 40.7 units ≈ 200–203 days for ε₀ = 10⁻¹⁶, and the claim that
  this is "the correct order of magnitude for the limit of deterministic
  weather prediction."
  (b) Inst-09 §7.9.4: λ ≈ 0.9056 *day⁻¹* → t* ≈ 12.7 days for δ₀ = 10⁻⁵,
  doubling time ≈ 0.765 days; also echoed at Inst-09 line ~522 ("λ≈0.906/day,
  t*≈12.7 d").
  (c) Inst-12 §13.4: "Lorenz λ₁ ≈ 0.9056 (nats/time)" — ambiguous label.
- **Correction — adopted convention (canonical):** λ₁ ≈ **0.906 per Lorenz
  time unit** (dimensionless Lorenz time); under the Inst-02 convention
  **1 Lorenz time unit ≈ 5 days**, giving λ₁ ≈ **0.181 day⁻¹**. Both prior
  worked examples are internally consistent *within* their stated units but
  mutually contradictory; the canonical value is the per-time-unit one
  (Sparrow 1982 [#141]; Lorenz 1963 #12).
- **Recomputed horizons (consistent):**
  - Inst-02 example (ε₀ = 10⁻¹⁶): t* = ln(10¹⁶)/0.906 ≈ 40.7 Lorenz time
    units ≈ **203 days** — unchanged; correct *for the toy model's
    double-precision idealization only*.
  - Inst-09 example (δ₀ = 10⁻⁵): in Lorenz time units t* = ln(10⁵)/0.906 ≈
    11.513/0.906 ≈ **12.7 Lorenz time units ≈ 63.6 days**; doubling time
    ln 2/0.906 ≈ 0.765 time units ≈ **3.8 days**. (The printed "12.7 days /
    0.765 days" figures correspond to treating λ as per-day; under the
    adopted convention they are per-time-unit values — the *numbers* 12.7
    and 0.765 survive as Lorenz-time-unit quantities, the *units* change.)
- **Corrected interpretive claim:** neither toy-model horizon equals the
  operational ~2-week weather-predictability limit. The real atmosphere has
  an effective largest Lyapunov exponent λ ~ 0.3–0.5 day⁻¹ *and* much larger
  effective initial uncertainty (δ₀ ~ 10⁻³–10⁻⁵ relative, plus model error
  acting as stochastic forcing); the Lorenz-63 model is a caricature. The
  printed phrase "the correct order of magnitude for the limit of
  deterministic weather prediction" (Inst-02 §3.5) should be read as
  **"the correct order-of-magnitude illustration of the *mechanism* —
  finite, computable predictability horizons — not of the operational
  ~2-week value."**
- **Evidence level:** Level B for λ₁ ≈ 0.906/time-unit and the ≈5-day
  conversion; Level A for the arithmetic.
- **Affected files:** `installments/PHYS-D49-Inst-02.md` §3.5;
  `installments/PHYS-D49-Inst-09.md` §7.9.4 and summary line ~522;
  `installments/PHYS-D49-Inst-12.md` §13.4 (row should read
  "λ₁ ≈ 0.906 per Lorenz time unit (≈0.18/day at 1 unit ≈ 5 days)").

### E-3 (MAJOR, coverage) — Fermi–Pasta–Ulam–Tsingou (FPU) problem: dated supplement

The 1955 FPU–Tsingou numerical experiment is the field's founding
near-miss: a chain of 64 anharmonically coupled oscillators (the α-model,
quadratic nonlinearity) initialized in the lowest mode was expected — per
statistical-mechanics intuition and Fermi's own reasoning — to share its
energy equipartition among all 64 modes. Instead, the energy sloshed back
and forth between a few modes and returned almost completely to the initial
state after a recurrence time (~50 periods for mode 1 in the original run),
with only slow leakage to higher modes. Fermi reportedly regarded this as
more important than the atomic bomb. The result was published only posthumously
(Fermi, Pasta, Ulam & Tsingou, LA-1940, 1955; reprinted in Fermi's
*Collected Papers* II, 1965 [#156]) because Los Alamos classified computing.
The "FPU paradox" — recurrence instead of rapid thermalization — became a
direct stimulus for KAM theory (which explains why, for sufficiently weak
nonlinearity, most tori survive and trajectories remain near-integrable for
exponentially long times, Nekhoroshev #23) and, conversely, for the modern
understanding that the strong-nonlinearity/thermodynamic limit restores
equipartition on long but finite timescales. Modern status: the FPU problem
is understood as a finite-size, finite-time crossover phenomenon — recurrence
dominates at short times and weak coupling; Arnold diffusion and chaos
(Pasta–Ulam–Tsingou → Chirikov overlap → KAM breakdown, Parts 6–7 of this
treatise) govern the eventual approach to equilibrium. The soliton
(Zabusky–Kruskal, 1965) and integrable-limit interpretations connect FPU to
D50 (emergent physics) and D03 (solitons) at the domain boundary. This
treatise's Inst-02 §2.17 contains only a passing mention ("Ulam's own
computations on … the Fermi–Pasta–Ulam problem (with Enrico Fermi and John
Pasta, 1955)"); no dedicated section, glossary entry, or §13.6 timeline row
exists.

**Timeline/glossary correction (dated):** the §13.6 timeline row reading
"1954 | Kolmogorov KAM address" should be preceded by a row
"**1955** | Fermi–Pasta–Ulam–Tsingou numerical experiment (LA-1940):
recurrence vs equipartition; the FPU paradox (#156)" and the glossary should
carry an "FPU problem / FPU paradox" entry pointing here. Boundary ruling
unchanged: FPU's equilibrium/statistical-mechanics side defers to D07; its
integrability/soliton side to D03.

- **Evidence level:** Level A (historical fact and published results); Level
  B for the modern-resolution narrative.
- **Affected files:** `installments/PHYS-D49-Inst-02.md` §2.17;
  `installments/PHYS-D49-Inst-12.md` §13.6 timeline + §13.1 glossary.
  Original prose left unedited per S4.

### E-4 (MODERATE) — Mercury ε estimate + Wisdom/Laskar attribution

- **Original claims:**
  (a) Inst-09 §7.10.2 worked example: perturbation parameter
  ε ~ (m_J/m_⊙)(a_M/a_J)³ "~10⁻³ (order of magnitude; Level C — estimate)."
  (b) Inst-09 §8.5.1: "He [Wisdom] also showed Mercury's eccentricity
  undergoes chaotic diffusion — later quantified by Laskar."
  (c) Inst-12 §14.3.4: "Wisdom's and Laskar's integrations showed Mercury's
  eccentricity undergoes chaotic diffusion…"
- **Corrections:**
  (a) **ε ≈ 3.9 × 10⁻⁷**, not ~10⁻³. Verification:
  m_J/m_⊙ = 9.55 × 10⁻⁴; (a_M/a_J)³ = (0.387/5.20)³ ≈ (0.0744)³ ≈ 4.1 × 10⁻⁴;
  product ≈ 9.55 × 10⁻⁴ × 4.1 × 10⁻⁴ ≈ **3.9 × 10⁻⁷**. Even the weaker
  secular scaling ε ~ (m_J/m_⊙)(a_M/a_J)² gives ~5 × 10⁻⁶. The printed
  "~10⁻³" is wrong by ~4 orders of magnitude as a statement about the
  written product; it may have intended a different perturbation parameter
  (e.g., the *resonance half-width* Δω ~ √ε, which would be ~6 × 10⁻⁴ —
  plausibly the source of the error). The worked example's *conclusion* —
  chaotic diffusion over ~4 × 10⁶ orbital periods, invisible on human
  timescales — is unaffected; only the stated ε is corrected. Level C
  estimate stands, now correctly computed.
  (b) **Attribution corrected:** Mercury's chaotic eccentricity diffusion is
  **Laskar's** result — Laskar 1989 (*Nature* 338, 237–238 [#149]) and
  Laskar 1994 (*A&A* 287, L9–L12 [#149]), via secular-resonance overlap.
  Wisdom's contribution is the *method* (symplectic integrators,
  Wisdom & Holman 1991 [#147]) and the *outer-planet* result. Inst-09 §8.5.1
  should read: Wisdom's integrations showed **Pluto's** orbit is chaotic;
  **Laskar** showed the inner planets (incl. Mercury) are chaotic.
  (c) **§14.3.4 corrected:** "Wisdom's and Laskar's integrations" should be
  split — Wisdom/Sussman–Wisdom for Pluto (~10⁷ yr Lyapunov time,
  Sussman & Wisdom 1992 [#148]), Laskar for Mercury and the inner planets
  (#149). Inst-09 §7.10.3's Pluto attribution to Wisdom is essentially
  correct but should cite Sussman & Wisdom 1992 / Wisdom & Holman 1991
  [#147/#148] rather than "Wisdom 1991" alone.
- **Evidence level:** Level A for the arithmetic and attribution (primary
  papers now keyed #147–#149); Level B for the Lyapunov-time values.
- **Affected files:** `installments/PHYS-D49-Inst-09.md` §7.10.2, §7.10.3,
  §8.5.1, §8.5.2; `installments/PHYS-D49-Inst-12.md` §14.3.4. Original prose
  left unedited per S4.

### E-5 (MODERATE) — OTOC growth convention + Gutzwiller form harmonization

- **Original claims:**
  (a) Inst-05 §5.10: OTOC "grows as e^{2λ_L t} at early times (λ_L the
  largest classical Lyapunov exponent)."
  (b) Inst-10 §10.1.5: "C(t) ~ e^{2λ_L t} with a quantum Lyapunov exponent
  λ_L bounded by 2πk_BT/ħ."
  (c) Inst-05 §5.10 E5.10 (Gutzwiller trace formula) omits the Maslov-index
  phase present in Inst-10 §10.1.1 Eq. 10.1.
- **Corrections:**
  (a)+(b) **Adopted convention (MSS standard):** write the OTOC growth as
  **C(t) ~ e^{λ_L t}** where λ_L is the *quantum* Lyapunov exponent bounded
  by **λ_L ≤ 2πk_BT/ħ** (Maldacena–Shenker–Stanford 2016; MSS primary remains
  formally waived as secondary-sourced, Level C/D). Semiclassically
  **λ_L = 2λ_cl** — the factor of 2 arises because the OTOC involves the
  *square* of the commutator |[W(t),V(0)]|². Thus:
  - Inst-05 §5.10 should read: "classically the OTOC grows as
    e^{2λ_cl t} (equivalently e^{λ_L t} with λ_L = 2λ_cl) until saturation."
  - Inst-10 §10.1.5 should read: "C(t) ~ e^{λ_L t} with λ_L ≤ 2πk_BT/ħ."
  - Inst-10 §10.13's SYK statement "C(t) grows as e^{λ_L t} with
    λ_L = 2πk_BT/ħ" is already consistent with the adopted convention —
    it is the *correct* form and should be the model for §5.10/§10.1.5.
- **Evidence level:** Level B for the semiclassical correspondence
  (λ_L = 2λ_cl); Level C/D for the MSS bound (still flagged primary).
- **Affected files:** `installments/PHYS-D49-Inst-05.md` §5.10;
  `installments/PHYS-D49-Inst-10.md` §10.1.5 (and §10.13 as the
  convention-consistent exemplar). Original prose left unedited per S4.
  (c) **Gutzwiller harmonization:** E5.10 should carry the Maslov phase —
  the canonical form is
  `ρ(E) = ρ̄(E) − (1/πℏ) Re Σ_p (T_p/|det(M_p − I)|^{1/2}) e^{i(S_p/ℏ − μ_pπ/2)}`
  — or be explicitly annotated "Maslov phase omitted for readability."
  The §10.1.1 form is canonical; E5.10's prefactor arrangement is a valid
  rearrangement but the missing phase is a real (if cosmetic) discrepancy.
  Level A for the canonical form (#33/#84/#85).
- **Affected files:** `installments/PHYS-D49-Inst-05.md` E5.10 + §13.2.3
  mirror; `installments/PHYS-D49-Inst-10.md` §10.1.1 (reference form,
  unchanged).

### E-6 (MODERATE, sources) — Bibliography keys added; §15.2 marked

- **Action taken:** 17 Tier-5 keys appended to `plan/BIBLIOGRAPHY.md`
  (**#140–#156**), resolving the audit's priority list: BGS 1984 [#140];
  Sparrow 1982 [#141]; Moore et al. 1995 [#142]; Chua 1984 +
  Chua–Komuro–Matsumoto 1986 [#143]; Ott–Antonsen 2008 [#144];
  Pecora–Carroll 1998 [#145]; Winfree 1967 [#146]; Wisdom–Holman 1991
  [#147]; Sussman–Wisdom 1992 [#148]; Laskar 1989/1994 [#149];
  Fishman–Grempel–Prange 1982 [#150]; Wigner 1958 [#151]; Dyson 1962
  [#152]; Berry–Tabor 1977 [#153]; Nicholson–Bailey 1935 [#154]; Hastings
  1997 [#155]; Fermi–Pasta–Ulam–Tsingou 1955 [#156].
- **Waivers:** all remaining §15.2 flagged-secondary primaries are formally
  **waived as secondary-sourced** — recorded in the waiver paragraph appended
  to `plan/BIBLIOGRAPHY.md` and in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`
  (second pass). The §15.2 list in Inst-12 is hereby annotated: items
  matching keys #140–#156 are **resolved**; the remainder are **waived**.
  The original §15.2 text is left unedited per S4.
- **Carried caveats (unchanged, now documented):** "Perron 1931" → #119 is
  Perron 1930 (year discrepancy unresolved); "Ulam 1960 PNAS" unverifiable →
  #123 is the verified Ulam 1961 Berkeley paper; "Grassberger
  algorithmic-entropy" → #124 is the KS-entropy estimation paper (identity of
  intended referent unconfirmed); Kifer monograph unverified.
- **Affected files:** `plan/BIBLIOGRAPHY.md` (keys #140–#156 + waiver
  paragraph); `installments/PHYS-D49-Inst-12.md` §15.2 (read with this
  annotation); `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (second-pass record).

### E-7 (MINOR batch) — dated notes on the minor findings

1. **SNA flag → #135 and venue correction.** Inst-03 §3.12 says the SNA
   original is "1984 PRL" flagged as not-in-bibliography. Correct: the
   primary is Grebogi, Ott, Pelikan & Yorke, *Physica D* 13 (1984), 261–268
   — now key **#135**. The venue "PRL" was wrong; the flag is resolved.
2. **Standard-map convention drift.** Inst-05 §5.2 uses
   `p_{n+1} = p_n + K sin θ_n; θ_{n+1} = θ_n + p_{n+1}` (K in radians of
   momentum kick); Inst-07 §7.3.2 uses `x_{n+1} = x_n + y_{n+1};
   y_{n+1} = y_n + K sin(2πx_n)` — K differs by a factor 2π between
   conventions. **Rule:** quote K_c ≈ 0.9716/#9 with the convention stated;
   conversion is K_Inst05 = 2π K_Inst07 (or vice versa). Inst-07 §7.3.2's
   literal ellipsis "K_c ∼ 4π²/…" should be read as the Chirikov overlap
   estimate with the prefactor left schematic — replace with "K_c ≈ 0.97
   (Greene residue criterion; Chirikov's analytic estimate gives the same
   order)".
3. **"Strange attractor" coinage.** Inst-02 §2.10's hedged parenthetical
   ("coined in Ruelle & Takens' circle; the standard attribution is Ruelle &
   Yorke 1980") should be read as: the term appears in Ruelle–Takens 1971
   (*Comm. Math. Phys.* 20, 167–192) context and was popularized by
   Ruelle's 1980 *Mathematical Intelligencer* article "Strange attractors"
   (2(3), 126–137, DOI 10.1007/BF03023053). **No joint "Ruelle & Yorke
   1980" paper was verified** — treat that citation as an error for
   Ruelle 1980 (single author). Recorded in
   `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` second pass.
4. **Dating harmonization.** Inst-02 §2.17 "Tucker proved the Lorenz
   attractor … (1999)" should read **2002** (Tucker, *Found. Comput. Math.*
   2, 53–117 [#125]; the 1999 item was a preprint). Inst-02 §2.17 "Ulam 1960"
   resolves to #123 = Ulam 1961 Berkeley proceedings (conference June 1960;
   the suspected PNAS citation is unverified — see caveat in E-6).
5. **Bookkeeping (no prose impact):** Inst-02 header says 8,218 words
   (actual `wc -w` 8,221); Inst-05 header says 7,000 (actual 7,578);
   terminology table §3.16 has **86** numbered rows (incl. "18a"), not ~85;
   glossary rows "Kaplan–Yorke dimension" / "Lyapunov dimension" /
   "Lyapunov–Kaplan–Yorke dimension" in Inst-12 §13.1 overlap and should be
   treated as one entry.
6. **Logistic conjugacy precision.** Inst-01 §1.2.6 and Inst-04 §4.2 should
   be read as: the logistic map at r = 4 is **conjugate to the angle-doubling
   map and semi-conjugate to the tent map** (the tent-map statement is the
   semi-conjugacy direction). Inst-04 §4.2 states this correctly; harmonize
   Inst-01's "conjugate to the tent map" wording accordingly.
- **Affected files:** `installments/PHYS-D49-Inst-01.md` §1.2.6;
  `installments/PHYS-D49-Inst-02.md` §2.10/§2.17; `installments/PHYS-D49-Inst-03.md`
  §3.12; `installments/PHYS-D49-Inst-05.md` §5.2; `installments/PHYS-D49-Inst-07.md`
  §7.3.2; `installments/PHYS-D49-Inst-12.md` §13.1. All left unedited per S4.

### E-8 (MODERATE coverage) — Hénon–Heiles, Sitnikov, and Part-2 addendum

Neither exemplar was located in the installments (verified by search
2026-11-24). Dated supplements follow; they are additions, not rewrites.

- **Hénon–Heiles system (dated supplement).** The standard 2-DOF
  Hamiltonian-chaos exemplar: `H = ½(p_x² + p_y²) + V(x,y)` with
  `V(x,y) = ½(x² + y²) + x²y − y³/3` (Hénon & Heiles 1964). Below the escape
  energy (E ≈ 1/12 in the standard normalization) bounded orbits fill
  regular KAM islands; above it, a chaotic sea opens around the saddle
  points at (0, ±1) and (±1, 0)-type critical points, producing the classic
  mixed phase portrait that visualizes KAM tori + stochastic layers +
  cantori side by side. It is the simplest system exhibiting the full
  Part-6 taxonomy in two degrees of freedom and belongs beside §7.3's
  separatrix/stochastic-layer discussion. Level B (canonical example;
  original paper flagged secondary).
- **Sitnikov problem (dated supplement).** The restricted three-body
  problem in which a test particle oscillates along the axis perpendicular
  to the orbital plane of two equal primaries in circular motion
  (Sitnikov 1960). The effective 1-DOF Hamiltonian (in units where the
  primary separation and angular velocity are scaled out)
  `H = ½p_z² + ½ω²z² − (ω²/2)[(z² + μ²)^{-1/2} + z²μ²(z² + μ²)^{-3/2}]`
  (normalization-dependent — see McGehee 1973) has a single-well-to-double-well
  transition; above the critical energy the motion is chaotic with
  homoclinic/heteroclinic tangles in the (z, p_z) plane — a clean analytic
  setting for Melnikov analysis (§6.4/§10.6 machinery) and a standard
  celestial-chaos example. Level B.
- **Part-2 historical addendum (dated, condensed).** The 1976–1983
  electronic/optical/map era compressed into §7.2 deserves a Part-2 pointer:
  Hénon map (1976, #17 — first strange attractor in a 2-D map);
  Rössler 1976 (continuous-time minimal chaos, 3-ODE funnel); Chua's circuit
  (1983 experiments / 1984 CAS paper [#143]); Lozi 1978 (piecewise-linear Hénon
  analogue); Ikeda map (1979 [#139] — optical chaos from a ring cavity).
  These systems debut phenomenologically in Part 7 but their *historical*
  emergence belongs to Part 2's narrative arc; treat §7.2 as the canonical
  coverage and this note as the cross-reference. Alternatively this item is
  **formally waived** as covered-in-Part-7 if the auditor prefers.
- **Affected files:** `installments/PHYS-D49-Inst-07.md` §7.3 (read with
  Hénon–Heiles/Sitnikov supplements); `installments/PHYS-D49-Inst-02.md`
  §2.x (Part-2 addendum pointer). Original prose left unedited per S4.

### E-8a (MINOR, noted) — Quantum graphs

Quantum graphs / quantum networks (spectral statistics on metric graphs) are
a recognized quantum-chaos subfield not treated in the installments. Ruled
**boundary-defensible niche**: a one-paragraph boundary note in §10.1 or §11.11
suffices; no dedicated section required. Recorded for completeness; not an
erratum.

---

## Re-audit checklist for the next pass

1. Confirm E5.3 corrected form `f(x) = m₁x + (m₀−m₁)/2·(|x+1|−|x−1|)` resolves
   the double-scroll inconsistency (re-derive inner slope = m₀ = −1/7).
2. Confirm Lorenz λ convention is stated identically in Inst-02 §3.5,
   Inst-09 §7.9.4, and Inst-12 §13.4 (λ₁ ≈ 0.906 per Lorenz time unit,
   ≈0.18/day at 5 days/unit; horizons 203 days / ~64 days recomputed).
3. Confirm FPU supplement + timeline/glossary entries satisfy C-1.
4. Confirm Mercury ε ≈ 3.9×10⁻⁷ and Laskar/Wisdom–Sussman attribution.
5. Confirm OTOC convention (C ~ e^{λ_L t}, λ_L ≤ 2πk_BT/ħ, λ_L = 2λ_cl
   semiclassically) is stated consistently in §5.10/§10.1.5.
6. Confirm bibliography now runs to #156 with waivers documented.
7. Confirm no installment prose was silently edited (S4) — this file +
   `plan/BIBLIOGRAPHY.md` + `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` +
   `00_metadata.json` are the only modified files.

*End of PHYS-D49-ERRATA-01.*
