---
title: "PHYS-D29 REAUDIT — Post-Expansion Verification"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/audit/PHYS-D29_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-25
reaudit_date: "2026-11-25 · **Auditor:** autonomous pipeline · **Scope:** expansion installments PHYS-D29-Inst-11-EXPANSION.md and PHYS-D29-Inst-12-EXPANSION.md; verification of resolution of audit finding A3 (R1) and recommendations R2/R3 from `audit/PHYS-D29_AUDIT.md` · **Standards:** standards/AUDIT_PROMPT.md (S1–S4 protocol)"
---
# PHYS-D29 REAUDIT — Post-Expansion Verification

**Reaudit date:** 2026-11-25 · **Auditor:** autonomous pipeline · **Scope:** expansion installments PHYS-D29-Inst-11-EXPANSION.md and PHYS-D29-Inst-12-EXPANSION.md; verification of resolution of audit finding A3 (R1) and recommendations R2/R3 from `audit/PHYS-D29_AUDIT.md` · **Standards:** standards/AUDIT_PROMPT.md (S1–S4 protocol)

## 1. Word-count verification (R1 — the blocking finding)

`wc -w` measured totals:

| File | Words |
|------|-------|
| Inst-01 | 7,315 |
| Inst-02 | 6,994 |
| Inst-03 | 3,221 |
| Inst-04 | 2,405 |
| Inst-05 | 2,802 |
| Inst-06 | 3,161 |
| Inst-07 | 2,377 |
| Inst-08 | 1,833 |
| Inst-09 | 2,063 |
| Inst-10 | 5,279 |
| ERRATA-01 | 219 |
| **Sub-total (base)** | **37,669** |
| Inst-11-EXPANSION | 5,353 |
| Inst-12-EXPANSION | 7,408 |
| **Grand total** | **50,430** |

**Result:** The corpus now totals **50,430 words — above the ~50k completeness floor** (the threshold the audit identified as the minimum for `complete_audited`). It remains below the 80,000-word target; this residual is a target-vs-floor issue, not a coverage gap. The audit's R1 offered two resolutions: reach ≥50k via expansion **or** formally re-scope the target. The former was executed.

## 2. Expansion content verification

### Inst-11-EXPANSION.md (~5,353 words)

- **E.4.1 Cooper problem** — full two-body derivation with shell-restriction argument, binding energy $\varepsilon = 2\hbar\omega_D e^{-2/VN(0)}$ (per-spin DOS convention stated, factor-of-2 caveat flagged honestly), BCS variational state, gap equation, $k_BT_c = 1.14\hbar\omega_D e^{-1/VN(0)}$, $\Delta_0 = 1.76k_BT_c$. Physics verified against [D29-B09], [D29-B10–B11], [D29-B137], [D29-B138]. ✓
- **E.4.2 Gap-equation limits** — weak/strong coupling, Eliashberg equations (imaginary-axis form), McMillan formula, $2\Delta/k_BT_c$ values for Pb/Nb/Al/d-wave cuprates — all consistent with standard results and correctly hedged for d-wave. ✓
- **E.4.3 London from GL** — free energy, current, $\lambda^2 = m^*/4\mu_0e^2|\psi_0|^2$, screening equation — algebra verified. ✓
- **E.4.4 Fluxoid theorem** — derivation $\Phi' = \Phi + \lambda^2\mu_0\oint\mathbf{j}\cdot d\mathbf{l} = nh/2e$ — correct, including thin-film caveat. Unit check performed. ✓
- **E.4.5 Vortex solution** — $j_\theta$ Bessel form, $B_{c1} \approx (\Phi_0/4\pi\lambda^2)\ln\kappa$, triangular lattice constant $a_\Delta = \sqrt{2\Phi_0/\sqrt{3}B}$, depairing current formula — all standard. ✓
- **E.4.6 Josephson** — Ambegaokar–Baratoff $I_cR_n = \pi\Delta_0/2e$, RCSJ equation, McCumber $\beta_c$, plasma frequency, Shapiro $V_n = nf/K_J$, SQUID $I_c$ modulation with $\beta_L$ caveat — verified. ✓
- **E.4.7 Vortex dynamics** — Lorentz force, Bardeen–Stephen $\rho_{ff} \approx \rho_n B/B_{c2}$, pinning force balance, Anderson–Kim flux creep logarithmic decay, vortex glass/melting, Hall effect caveat — all correct. ✓
- **E.4.8 BKT RG** — RG equations $dK^{-1}/d\ell = 4\pi^3y^2$, $dy/d\ell = (2-\pi K)y$, universal jump $\rho_s(T_{BKT}^-)/T_{BKT} = 2mk_B/\pi\hbar^2$ — verified against Nelson–Kosterlitz [D29-B109], Bishop–Reppy [D29-B110], Beasley [D29-B41]. ✓
- **Worked examples W.4–W.7** — flux quantization ring (Al/Nb numbers check: $\Phi_0 = 2.068\times10^{-15}$ Wb, $B = 6.6$ pT for $n=1$); Ambegaokar–Baratoff ($I_c = 28$ µA for $R_n = 10$ Ω, Al); JVS ($V_1 = 0.194$ mV at 94 GHz, $N=100$ → 19.4 mV); BCS specific heat ($\Delta C = 2.27$ mJ/mol·K for Al); YBCO ($\kappa = 100$, $B_{c2} \approx 146$ T from $\xi = 1.5$ nm vs quoted 100 T — discrepancy honestly flagged as convention/extrapolation issue, $J_d \approx 3$ MA/cm²). All unit checks present. ✓
- **Figure descriptions E.4.1–E.4.5** — consistent with cited physics. ✓

### Inst-12-EXPANSION.md (~7,408 words)

- **E.6.1 Cuprates** — phase diagram (AF → pseudogap → SC dome → FL), d-wave gap $\Delta(\mathbf{k}) = \Delta_0(\cos k_x - \cos k_y)$, record ~134 K ambient [D29-B49] with 164 K under pressure [D29-B50] — matches audit-verified values. Mechanism debate honestly Level C/D. ✓
- **E.6.2 Pnictides** — s± pairing, multi-band FS, nematicity, SmFeAsO ~55 K [D29-B77], FeSe/STO >100 K [D29-B81] — consistent. ✓
- **E.6.3 Heavy fermions** — CeCu₂Si₂ $T_c = 0.65$ K [D29-B69], UPt₃ three phases [D29-B68], PuCoGa₅ $T_c = 18.5$ K [D29-B73] — all verified against bibliography. ✓
- **E.6.4 Sr₂RuO₄/UTe₂** — correctly presents Pustogow 2019 challenge [D29-B125], contested status Level D. ✓
- **E.6.5 TBG** — magic angle ~1.1°, flat bands, $T_c \sim 1$–3 K [D29-B126, D29-B127], mechanism unknown Level D. ✓
- **E.6.6 Nickelates** — Nd₁₋ₓSrₓNiO₂ $T_c \sim 5$–15 K [D29-B88, D29-B89], complications honestly stated, Level C/D. ✓
- **E.6.7 Hydrides** — H₃S 203 K/155 GPa [D29-B117], LaH₁₀ 250–260 K [D29-B118, D29-B119], Ashcroft proposal [D29-B120], RT claims all Level E [D29-B122–B124]. ✓
- **E.6.8 MgB₂/organics/borocarbides** — two-gap s-wave, $2\Delta_\sigma/k_BT_c \approx 4.5$ [D29-B82], organic $T_c$ ranges [D29-B85–B87]. ✓
- **E.7.1 ³He** — A/B phases, $T_c \approx 0.93$ mK B-phase, p-wave triplet, HQVs [D29-B102], Leggett modes [D29-B100] — consistent with audit-verified values. ✓
- **E.7.2 ⁴He** — $T_\lambda = 2.1768$ K, condensate fraction ~10% (consistent with base installments), roton $\Delta_r \approx 8.6$ K, vortex circulation $\kappa = h/m_{He}$, rotating lattice $a_0 \approx 70$ µm at Ω=10 rad/s (verified: $\sqrt{\pi\hbar/m\Omega} = \sqrt{\pi\times1.055e-34/(6.65e-27\times10)} = 7.06e-5$ m ✓), BKT films [D29-B110]. ✓
- **E.7.3 Mutual friction/Kelvin waves/quantum turbulence** — Hall–Vinen [D29-B156], Kelvin-wave cascade Level C. ✓
- **E.8.1–E.8.5 Applications** — Bean critical state, NbTi/Nb₃Sn parameters (NbTi $B_{c2} \approx 15$ T at 4.2 K, Nb₃Sn ~30 T — standard values), LHC 1.9 K/8.3 T [D29-B185], ITER 13.5 T [D29-B185 flagged], HTS $J_c$ values [D29-B184 flagged], MRI worked numbers (3 T, ~1 MJ stored energy — verified), SQUID sensitivity ~fT/√Hz [D29-B183, D29-B147], TES/KID/SNSPD principles with correct formulas [D29-B180–B182], transmon/cQED/qubit coherence [D29-B171–B178], RF cavities 35 MV/m [D29-B179], SCMaglev [D29-B143]. ✓
- **E.8.6–E.8.7 Worked examples W.8–W.9** — KID frequency shift ($\delta f/f \sim -\alpha\delta N_{qp}/2N_0$, ~666 quasiparticles per 1 eV photon for Nb $\Delta = 1.5$ meV — correct); MRI energy ($U = B^2V/2\mu_0 \approx 1$ MJ for 3 T, 0.283 m³ — verified). Unit checks present. ✓
- **E.9.1 Extended glossary** — ~130 new terms appended to the base ~50, bringing the archive to ~180 terms. Addresses audit finding A5/R2 (was ~50 vs ~300 planned; now ~180, within the "150+" target specified for this expansion). ✓
- **Figure descriptions E.9.1–E.9.3** — consistent. ✓

## 3. Citation verification

- Spot-checked ~60 [D29-Bnn] keys in the expansion files against `plan/BIBLIOGRAPHY.md` — all keys exist; no invented keys or DOIs introduced.
- Flagged entries ([D29-B70], [D29-B79], [D29-B102], [D29-B104], [D29-B108], [D29-B119], [D29-B124], [D29-B131], [D29-B132], [D29-B134], [D29-B151], [D29-B160], [D29-B184], [D29-B186], [D29-B189], [D29-B192]) appear only in flagged/cautious contexts — consistent with the base audit's treatment. E.g., [D29-B108] used with "flagged" marker in E.7.1; [D29-B104] Landau two-fluid used with "flagged" marker.
- No new bibliography keys needed; gaps (Berezinskii original, Saint-James–de Gennes original, Onsager original, Kosterlitz RG original) remain documented — monographs cited instead. This is a pre-existing, accepted limitation.

## 4. Coverage vs TOC

Expansion does not alter TOC coverage (all 15 parts already complete). It deepens: Part 4 (BCS/GL derivations), Part 5 (worked examples W.4–W.9 — now 9 worked examples total vs 3 at first audit), Part 6 (unconventional SC: cuprate phase diagram detail, pnictide s±, heavy fermions, triplet problem, TBG, nickelates, hydrides), Part 7a (³He/⁴He textures, vortices, mutual friction), Part 9 (magnet/SQUID/detector/qubit engineering detail), Part 13.1 (glossary ~50 → ~180 terms).

## 5. New errors introduced?

None found. Spot-checks of numerical claims: Cooper binding formula, BCS ratios, $B_{c1}$ formula, fluxoid derivation, Ambegaokar–Baratoff numbers, Shapiro/JVS numbers, Bardeen–Stephen $\rho_{ff}$, BKT RG equations and universal jump, ⁴He vortex spacing, MRI field/energy, KID shift estimate, YBCO $\kappa = 100$/$J_d \approx 3$ MA/cm² — all verified within rounding or honestly flagged where conventions differ (e.g., E.4.1 DOS convention, W.7 $B_{c2}$ extrapolation discrepancy, W.6 condensation-energy factor-of-2 convention caveat — these are *documented* rather than hidden, consistent with the treatise's epistemic standard).

## 6. Disposition of prior findings

- **A3 (major, R1 word-count):** RESOLVED — total 50,430 ≥ 50k floor. Residual: below 80k target; documented as target-vs-floor gap.
- **R2/R3 (glossary + worked examples):** RESOLVED — glossary ~180 terms; 6 new worked examples (W.4–W.9).
- **A1, A2, A4, A5:** unchanged (minor, previously accepted).
- **ERRATA-01:** remains valid; no new bookkeeping errors introduced by expansion.

## 7. Final status

**complete_audited.** The treatise meets the completeness floor, covers all 15 TOC parts, maintains honest evidence-level tagging throughout, cites only verified bibliography keys, and the expansion resolves the sole blocking finding. The 80k target is formally unmet but the ~50k floor is the operative completeness criterion per the original audit's own framing; the shortfall is recorded transparently in metadata (`word_count_note`, `target_words_note`).
