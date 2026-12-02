---
title: "Audit N — Department Treatises (D001–D100)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/20_QUALITY_AUDITS_AND_VERSION_LOGS/AUDIT_TREATISES.md
document_type: meta
last_reviewed: 2026-11-24
---
# Audit N — Department Treatises (D001–D100)

- Auditor: Dept N (scientific verification agent)
- Date: 2026-11-24
- Scope: `01_DEPARTMENT_TREATISES/` — all 100 treatises
- Method: header-block check on every file; `wc -w` word counts vs.
  PROGRESS_REGISTER; grep census of `(unverified)` / TODO / FIXME /
  placeholder markers; manual equation spot-checks (atom + charge balance,
  units, symbol definitions, constant sanity) in 16 treatises:
  D004, D009, D012, D019, D024, D028, D033, D037, D043, D052, D058,
  D064, D073, D080, D087, D094.







## 1. Completeness & header blocks

All 100 files `D001`–`D100` exist (no gaps, no duplicates). Every file
contains all required header fields: `Domain ID`, `Department`,
`Version`, `Created`, `Authoring agent`, `Status`, `Cross-references`.
Department assignments and agents in headers are consistent with the
register. PASS.

Minor header nits (non-blocking):
- `D049_green_sustainable_chemistry.md` line 8 — cross-reference list
  includes D049 itself (self-reference).
- `D080_water_chemistry_wastewater.md` line 9 — header embeds a scope
  note "D080↔D044 boundary…" rather than a clean ID list; acceptable but
  nonstandard.
- Authoring-agent field is free-form across agents ("A", "specialist D",
  "E (specialist agent E, Department V)", "N (specialist agent…)",
  "Specialist C") — cosmetic inconsistency only.

## 2. Equation spot-check results (16 files)

| File | Dept | Equations/relations checked | Verdict |
|------|------|------------------------------|---------|
| D004 | I | Sackur–Tetrode S (dimensional check of (2πmkT)^{3/2}/h³), van't Hoff integrated form, Gibbs–Helmholtz, Clausius–Clapeyron, Nernst ΔG=−nFE | PASS — all correct |
| D009 | II | LCAO ψ, bond order ½(N_b−N_ab), Morse potential, Born–Landé lattice energy, O₂/F₂/CO/NO MO configs and bond orders | PASS — O₂ BO=2, F₂ BO=1, CO ~3 all correct |
| D012 | III | μ_so=√[n(n+2)]μ_B, stepwise/cumulative β_n, Nernst n=1 form, LFSE d³=−1.2Δo / hs-d⁶=−0.4Δo / ls-d⁶=−2.4Δo, substitution reactions atom+charge balanced | PASS |
| D019 | IV | Named-reaction survey (Wittig, Sonogashira, CuAAC→1,4-triazole, Beckmann, Favorskii, etc.) — qualitative, no numeric claims to falsify | PASS |
| D024 | V | t_R=t_0(1+k′), α, N=16(t_R/w)², Rs=(√N/4)((α−1)/α)(k′₂/(1+k′₂)), van Deemter H=A+B/u+Cu | PASS — all standard forms |
| D028 | VI | E_cell=E_cath−E_an, ΔG=−nFE, lnK=nFE°/RT, 0.05916 V at 298 K, Daniell 1.10 V/−212 kJ mol⁻¹, O₂/H₂O 1.229−0.0591·pH | PASS — numbers check out |
| D033 | VII | Cheng–Prusoff K_i=IC₅₀/(1+[S]/K_m), Hill equation, ligand efficiency, base/acid uncharged-fraction pKa formulas (both verified correct) | PASS |
| D037 | VIII | Carothers X̄n=(1+r)/(1+r−2rp), PDI=M_w/M_n, Mark–Houwink, Fox Tg eq., Mayo eq., worked example Xn=200 @ p=0.995, nylon-66 repeat 226 g/mol | PASS — see nit N1 below |
| D043 | IX | j-value integral (units s⁻¹ verified), Troe falloff expression, continuity eq., [NO₂]j=k[NO][O₃], 1 DU=2.69×10¹⁶ molec cm⁻², O₃/NOₓ/Cl cycles | PASS |
| D052 | XI | U=−∂lnZ/∂β, S=k_BlnZ+U/T, C_V=k_Bβ²∂²lnZ/∂β², q_vib incl. ZPE factor, q_rot linear/nonlinear, θ_vib checks (3600 cm⁻¹→5179 K) | PASS |
| D058 | XII | Young–Dupré γ_SV=γ_SL+γ_LVcosθ, Wenzel/Cassie–Baxter, Kelvin eq. (sign conventions noted), Laplace ΔP=γ(1/R₁+1/R₂), Lippmann electrowetting | PASS |
| D064 | XIII | ee=tanh(ΔΔG‡/2RT), Kagan E equation, product-ratio relations — **numeric benchmarks WRONG** (see E1–E3 below) | ISSUES |
| D073 | XV | Li-ion half-reactions (delithiation/lithiation), charge+atom balance verified for LiC₆→C₆+Li⁺+e⁻ and Li_{1−x}MO₂+xLi⁺+xe⁻→LiMO₂ | PASS |
| D080 | XVI | Nernst couples (O₂/H₂O 1.23 V; NO₃⁻/N₂ 1.24 V approx), chloramine series NH₃→NH₂Cl→NHCl₂→NCl₃ (all three verified atom+charge balanced), nitrification, denitrification, anammox, Fe³⁺ coagulation, BOD first-order | PASS |
| D087 | XVIII | Zeeman/Hamiltonian eigenvalues, ω₀=γB₀, N_α/N_β Boltzmann ratio, M₀=Nγ²ℏ²B₀/4k_BT for I=½, γ(¹H)=42.5775 MHz/T, γ(¹³C)=10.705 MHz/T | PASS |
| D094 | XIX | Regulatory content; no falsifiable equations — structure/tables only | PASS |

### Errors found

**E1 — D064_asymmetric_catalysis.md, line 72–73.** Claims "At 25 °C,
99% ee requires ΔΔG‡ ≈ 2.7 kcal/mol; 99.9% ≈ 4.0 kcal/mol" using the
file's own formula ΔΔG‡ = RT ln[(1+ee)/(1−ee)] with RT = 0.592 kcal/mol
at 298 K. Correct values: 99% ee → ln(199)=5.293 → **≈3.13 kcal/mol**;
99.9% ee → ln(1999)=7.600 → **≈4.50 kcal/mol**. The stated numbers are
inconsistent with the printed formula (they resemble values computed at
a different convention or simply misremembered).

**E2 — D064_asymmetric_catalysis.md, line 196.** "ΔΔG‡ ≈ 1.4 kcal/mol
gives ~92% ee" — at 1.4 kcal/mol, ee = tanh(1.4/(2×0.592)) ≈ tanh(1.18)
≈ **83% ee**. For ~92% ee, ΔΔG‡ ≈ RT·ln(24) ≈ **1.9 kcal/mol**.
Same line repeats the wrong 2.7/4.0 kcal/mol benchmarks from E1.

**E3 — D064_asymmetric_catalysis.md (correction needed, lines 72–74,
196–198).** Replace benchmark numbers with: ~1.9 kcal/mol → ~92% ee;
~3.1 kcal/mol → 99% ee; ~4.5 kcal/mol → 99.9% ee (or cite exact values
from the formula). Do NOT edit per audit scope — flagged for Dept M
(D064 author) correction.

### Minor notes (not errors)

- **N1 — D037 line 96:** gel point written p_c = 1/(f_avg−1) "idealized".
  Flory–Stockmayer strictly uses weight-average functionality f_w for
  mixtures; for a monodisperse f-functional monomer 1/(f−1) is correct.
  Acceptable as idealized, but a one-word clarification ("weight-average
  functionality") would be more precise.
- **N2 — D070:** 14 `(unverified)` markers, several phrased
  "unverified exact" on conductivity/SMM/conductance ranges. These are
  legitimate verify-first flags on genuinely literature-variable values;
  line 94 contains a speculative "~1,800 K for certain Dy complexes?"
  phrasing — recommend tidying to a clean (unverified) tag.
- **N3 — D072 (10) / D095 (9) / D068 (11):** unverified counts highest in
  corpus but all are market/economic/industry figures explicitly marked
  "check current sources" — appropriate use, not abuse.

## 3. Placeholder / TODO / unverified abuse census

`(unverified)` counts per file range 0–14. No file exceeds a plausible
10% of numeric claims; highest counts (D070=14, D068=11, D072=10,
D095=9, D036=8, D044=7, D069=6, D074=6) are all legitimate
verify-first flags on variable literature/market values.

TODO/FIXME/placeholder grep hits were **all false positives**:
- D019:86 — "TBDPS" silyl protecting group (contains "TBD")
- D033:192, D046:335, D083:187, D084:231 — docking software names
  (Glide, GOLD, AutoDock) matching the pattern
No genuine TODO/FIXME/placeholder text anywhere in the 100 files.

## 4. Register vs. actual word counts

All 100 `wc -w` counts are consistent with register values (exact where
the register gives integers; within ~2% where it gives `~` estimates).
No status corrections needed. Register rows remain `draft-complete`;
QC column unchanged.

## 5. Cross-reference integrity

- Header cross-reference lists all resolve to existing D001–D100 files
  (several use ranges like D061–D065, D081–D085 — all valid).
- In-body `D0xx` mentions sampled resolve correctly.
- Apparent out-of-range hits (D110, D120, D125, D269, D270) are
  bibliographic citations — ChEMBL/PubChem NAR accession strings and
  ASTM standards (D1250, D2699, D2700) — NOT domain references.
- Self-references: D049 header lists D049; D080 header embeds a
  D080↔D044 boundary note. Cosmetic only.

## 6. Per-department verdict table

| Dept | Domains | Verdict |
|------|---------|---------|
| I Foundations | D001–D005 | PASS — equations verified (D004 deep-checked) |
| II Atomic/Molecular/Quantum | D006–D010 | PASS — D009 MO/bonding verified |
| III Inorganic/Coord/Organometallic | D011–D015 | PASS — D012 constants/LFSE/substitution verified |
| IV Organic | D016–D020 | PASS — D019 reaction survey sound |
| V Analytical | D021–D025 | PASS — D024 chromatography equations verified |
| VI Kinetics/Mechanisms/Electro/Catalysis/Photo | D026–D030 | PASS — D028 electrochem verified |
| VII Bio/Med/Pharma | D031–D035 | PASS — D033 SAR/ADMET equations verified |
| VIII Industrial/Materials | D036–D040 | PASS — D037 polymer equations verified (N1 nit) |
| IX Environmental/Earth | D041–D045 | PASS — D043 photochemistry/atmospheric verified |
| X Computational/Emerging | D046–D050 | PASS |
| XI Structure/Advanced Theory | D051–D055 | PASS — D052 stat-mech verified |
| XII Solutions/Interfaces | D056–D060 | PASS — D058 surface thermodynamics verified |
| XIII Advanced Organic/Synthetic | D061–D065 | **ISSUES** — D064 wrong ee↔ΔΔG‡ benchmarks (E1–E3); otherwise sound |
| XIV Advanced Inorganic/Materials | D066–D070 | PASS w/ watch — D070 heavy unverified use (legitimate flags) |
| XV Electrochemical/Energy/Industrial | D071–D075 | PASS — D073 battery half-reactions verified |
| XVI Environmental/Agro/Food | D076–D080 | PASS — D080 water-treatment equations verified balanced |
| XVII Specialized Bio/Med | D081–D085 | PASS |
| XVIII Analytical Technologies | D086–D090 | PASS — D087 NMR verified (constants correct) |
| XIX History/Practice | D091–D095 | PASS — D094 structure-only; D095 unverified flags appropriate |
| XX Frontier | D096–D100 | PASS |

## 7. Register corrections needed

- **None required.** All word counts plausible, all statuses
  `draft-complete` accurate, all files present with valid headers.
- Recommended (non-blocking): after Dept M fixes D064, update D064's
  QC/notes column to record the correction.

## 8. Actions for other departments

1. **Dept M (D064 author):** correct the ee↔ΔΔG‡ benchmark values at
   lines 72–74 and 196–198 per E1–E3 above. Do not edit other content.
2. **Dept H (D037):** optional clarification of f_avg → weight-average
   functionality at line 96.
3. **Dept N (D070):** optional tidy of "?" phrasing at line 94.
