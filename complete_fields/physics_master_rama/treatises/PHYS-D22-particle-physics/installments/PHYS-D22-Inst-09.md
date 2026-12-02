---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D22
department: "V — Quantum and Fundamental Physics"
domain_number: 22
domain_title: Particle Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "3,200 (installment per TOC allocation); 80,000 (treatise)"
actual_word_count: "3,993 (this installment; wc -w verified)"
completion_status: "IN PROGRESS — Installment 9 of 11 planned"
academic_level: "Graduate/research monograph; assumes Parts 1–10 in full"
prerequisite_knowledge: "All prior installments; neighboring-domain knowledge at the"
---
# PHYSICS DOMAIN 22 — PARTICLE PHYSICS

```
DOCUMENT ID:            PHYS-D22
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          22
DOMAIN TITLE:           Particle Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      3,200 (installment per TOC allocation); 80,000 (treatise)
ACTUAL WORD COUNT:      3,993 (this installment; wc -w verified)
COMPLETION STATUS:      IN PROGRESS — Installment 9 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; assumes Parts 1–10 in full
PREREQUISITE KNOWLEDGE: All prior installments; neighboring-domain knowledge at the
                        interface level (D21 QFT, D23 nuclear, D26 condensed matter,
                        D45 accelerators, D46–D48 frontiers)
PRIMARY SUBJECTS       Comparative analysis versus neighboring domains; catalog of
                        open problems — strong CP, hierarchy, flavor, neutrino mass,
                        dark matter, baryogenesis, BSM, precision anomalies, Higgs
                        self-coupling, quantum-gravity interface
RELATED DOMAINS:        PHYS-D21, PHYS-D23, PHYS-D26, PHYS-D41, PHYS-D45, PHYS-D46–D48
MATHEMATICAL REQUIREMENTS: Natural-units scale estimates, dimensional analysis,
                        RG-evolution intuition, EFT matching hierarchies
EXPERIMENTAL REQUIREMENTS: None new; Part 8 (Inst-07) supplies methodology;
                        Part 12 synthesizes open experimental questions
PRIMARY SOURCES:        PDG Review (B47); PDG electroweak review (B60); NuFIT-6.0
                        (B59); Donoghue/Golowich/Holstein (B37); Langacker (B40);
                        Mohapatra & Pal (B44); Buttazzo et al. (B64)
SECONDARY SOURCES:      Thomson (B34); Halzen & Martin (B32); Martin & Shaw (B31);
                        Quigg (B41); Peskin & Schroeder (B38); Giunti & Kim (B36)
KNOWN LIMITATIONS:      Installments 10–11 pending; all moving-status claims
                        (g−2, LHCb, W mass, axion reach, facility schedules) are
                        date-stamped to the 2026-11-24 cutoff and carry Level C/D
                        tags; comparative judgments are interpretive and flagged
NEXT INSTALLMENT:       PHYS-D22-Inst-10.md (Part 13 — Reference & Technical Archive)
```

**Installment:** 09 · **Parts covered:** Part 11 — Comparative Analysis and Scientific Relationships (§§11.1–11.8); Part 12 — Open Problems and Research Frontiers (§§12.1–12.13) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7 with source classes per STANDARDS_ADDENDUM S2; citations use the numbered keys [D22-Bnn] of `plan/BIBLIOGRAPHY.md`. This installment is a synthesis layer: it classifies rather than discovers, and every open-problem claim carries an explicit epistemic tag at the 2026-11-24 cutoff.

---

*Contents:* Part 11 — §11.1 vs D21; §11.2 vs D23; §11.3 vs D45; §11.4 vs D46–48; §11.5 vs D26; §11.6 EFT hierarchy; §11.7 cross-reference table; §11.8 synthesis. Part 12 — §12.1 strong CP/axions; §12.2 hierarchy/naturalness; §12.3 flavor; §12.4 neutrino mass/0νββ; §12.5 dark matter; §12.6 proton decay/baryogenesis; §12.7 BSM status; §12.8 g−2/W mass; §12.9 Higgs self-coupling/vacuum stability; §12.10 quantum gravity; §12.11 classification; §12.12 synthesis.

# PART 11 — COMPARATIVE ANALYSIS AND SCIENTIFIC RELATIONSHIPS

Parts 1–10 described particle physics as a discipline; Part 11 asks where its boundaries lie. The answer is asymmetric — the field is defined less by what it owns than by what it *interfaces* with — and each comparison is an interface map, not a territorial claim [Level A for boundary descriptions; Level C for interpretive judgments — src: B34, B41].

## 11.1 Versus PHYS-D21 (quantum field theory): formalism versus phenomenology

D21 develops QFT as a mathematical framework — canonical quantization, path integrals, renormalization theory — asking *what is consistent* [Level A; src: B38]. This treatise asks *what nature chose*: it takes the SM's gauge group, particle content, and parameters as empirical inputs and computes cross sections, decay widths, oscillation probabilities, and precision observables. The crossover is instructive: renormalization is a theorem in D21 but, here, the *running* of couplings producing asymptotic freedom and unification extrapolation (Part 4 §4.9) [Level A; src: B46]. EFT is a formalism in D21 but a working tool here — HQET (§10.3), SMEFT (§10.5), and χPT for low-energy QCD all live on the phenomenology side [Level B; src: B37, B46]. Rule: well-definedness belongs to D21; predictions and measurements belong here [Level A; src: B41].

## 11.2 Versus PHYS-D23 (nuclear physics): the nucleon boundary

Nuclear physics treats the nucleus — binding, beta/gamma decay, fission — using the nucleon as an effective degree of freedom [Level A; src: B34]. Particle physics treats the nucleon's *interior*: structure functions, form factors, parton distributions, and the lattice-QCD matrix elements connecting quark-level operators to nucleon observables [Level A; src: B46, B51]. The interface is two-way: nuclear beta decay supplies low-energy V_ud and tests CKM unitarity (§§10.1, 10.3); 0νββ matrix elements require particle amplitudes evaluated in nuclear states [Level B; src: B44]. The 0νββ searches (§12.4) sit on this seam — the particle question (are neutrinos Majorana?) is answered through nuclear methods that belong to D23 [Level B; src: B36, B44].

## 11.3 Versus PHYS-D45 (accelerator physics): machine versus measurement

Accelerator physics asks how to produce, focus, and collide beams; particle physics asks what the collisions mean. The knowledge objects differ: D45 owns synchrotron equations, beam dynamics, and luminosity optimization; this treatise owns the cross sections, detectors, and inference turning luminosity into physics [Level A; src: B33, B41]. §8.1 treated accelerators at the physics-interface level (√s, luminosity, flavor) precisely because machine design is D45's subject. Boundary cases: neutrino beams are accelerator products but their oscillation phenomenology (§8.9) is entirely particle physics; the muon collider (§9.6) is a machine proposal motivated by Higgs self-coupling and multi-TeV reach [Level C/D for status — src: B47 — flag: proposal-stage].

## 11.4 Versus PHYS-D46–D48 (frontiers): motivation versus mechanism

Quantum gravity (D46/D47) and dark-matter astrophysics (D48) supply particle physics's deepest motivations and missing pieces. D46/D47 ask how gravity and quantum mechanics reconcile; particle physics contributes only the *motivational* half: the SM is inconsistent with a fundamental scalar at Planckian scales (§12.2), its vacuum is metastable (§10.10), and its couplings nearly unify (§10.1) — hints it is not the bottom layer [Level B for observations; Level D for interpretations — src: B40, B64]. Dark matter is the mirror image: astrophysics establishes existence and abundance (Ω_DM h² ≈ 0.12, Level A; src: B48), while particle physics asks *what it is* — WIMPs, axions, sterile neutrinos — with no confirmed candidate [Level A for existence; Level C/D for identity — src: B47]. Quantum-gravity and astrophysical developments themselves belong to D46–D48.

## 11.5 Versus PHYS-D26 (condensed matter): analogy without equivalence

The two fields share mathematics — spontaneous symmetry breaking, effective field theory, topological phases — but the analogy must not be mistaken for identity. Nambu–Goldstone was discovered in superconductivity; condensed-matter systems realize emergent gauge fields and even axion electrodynamics as low-energy descriptions of lattice degrees of freedom [Level A for shared mathematics; Level B for analogies — src: B38, B40]. The critical distinction: in condensed matter every "particle" is a quasiparticle of a known microscopic system and dissolves at high energy; in particle physics the gauge fields are fundamental — the SM is tested to ~TeV with no substructure (compositeness limits reach multi-TeV) [Level A for SM tests; src: B47]. A productive recent interface is quantum information: entanglement measures from many-body physics (§10.12) now probe top-quark and Higgs-decay states at the LHC — an import, not an analogy [Level C/D; src: B47 — flag: interpretation debated].

## 11.6 The effective-theory hierarchy: SM as one layer among many

The deepest comparative insight is internal to the field. The SM is the top of a *stack of effective theories*, each valid below a cutoff Λ:

1. **Full physics (unknown):** BSM completions — SUSY, compositeness, extra dimensions — operative above Λ_BSM ≳ TeV (constrained, not excluded).
2. **SM (renormalizable):** valid to ~Λ_I ~ 10¹⁰–10¹² GeV where vacuum stability fails (§10.10) [Level A; src: B63, B64].
3. **Below M_Z:** SMEFT organizes new-physics effects as higher-dimension operators suppressed by 1/Λ [Level B; src: B40].
4. **Below ~1 GeV:** χPT of QCD with pions as pseudo-Goldstone bosons [Level A; src: B46].
5. **Heavy quarks:** HQET/NRQCD exploit m_Q ≫ Λ_QCD (§10.3) [Level A; src: B37, B46].
6. **Low-energy weak sector:** Fermi theory remains valid below M_W — historically the SM's non-renormalizable ancestor [Level A; src: B32].

This hierarchy explains why particle physics simultaneously *confirms* the SM to per-mille precision and *requires* new physics: every precision test measures EFT coefficients encoding whatever lies above the SM [Level B; src: B40, B37].

## 11.7 Cross-reference table

| Interface | Domain | This treatise owns | Neighbor owns | Sections |
|---|---|---|---|---|
| QFT formalism | D21 | Predictions, parameters, phenomenology | Canonical/path-integral/axiomatic theory | §§4–5 |
| Nuclear boundary | D23 | Quark amplitudes, CKM elements, 0νββ question | Nuclear structure, matrix elements | §§10.2–10.3, §12.4 |
| Machines | D45 | Beams as sources: √s, L, flavor | Accelerator design, beam dynamics | §8.1, §9.6 |
| Quantum gravity | D46–47 | Motivation only (§12.10) | Gravity quantization, UV completion | §10.10, §12.10 |
| Dark matter | D48 | Particle candidates, detection signatures | Astrophysical evidence, structure | §§10.8–10.9, §12.5 |
| Condensed matter | D26 | Fundamental vs emergent distinction | Quasiparticles, lattice systems | §11.5, §10.12 |
| Statistics | D41 | HEP inference (CLs, profile likelihood) | General methodology | §8.6 |

## 11.8 Part 11 synthesis

Three conclusions emerge. First, particle physics is an *interface discipline*: its objects are defined by gauge-symmetry transformation properties, and its measurements are inseparable from machines (D45), detectors (D41), nuclear environments (D23), and astrophysical sources (D48) [Level A; src: B41]. Second, the SM is best understood not as the fundamental theory but as the renormalizable core of an effective-theory tower — which is why precision measurements and null searches are its frontier [Level B; src: B40]. Third, analogies from neighboring fields are mathematically productive but ontologically dangerous; every use is flagged [Level A; src: B41]. Part 12 turns to the problems this structure leaves open.

# PART 12 — OPEN PROBLEMS AND RESEARCH FRONTIERS

The SM is the most precisely tested theory in physics (Level A) and simultaneously incomplete (Level B). Part 12 catalogs the open problems with explicit classification: established problem with active solution program, established problem with competing solutions, or conjecture awaiting evidence [Level A for framework; Level B–E for items as tagged — src: B47, B48].

## 12.1 Strong CP problem and the axion program

The QCD Lagrangian admits L_θ = (θ g_s²/32π²) G·G̃ (Part 5 §5.6); neutron EDM limits force |θ̄| ≲ 10⁻¹⁰ — a dimensionless parameter inexplicably small [Level A for the bound; src: B47, B44]. The problem is *established*: no SM symmetry explains θ̄ = 0. The axion solution (Peccei–Quinn, §10.8) promotes θ̄ to a dynamical field; m_a ≈ 5.7 μeV·(10¹² GeV/f_a) makes it searchable across decades of parameter space [Level B for mechanism; Level C for the axion's existence — src: B44, B47]. Status at cutoff: ADMX haloscopes probe the μeV QCD-axion band; CAST/IAXO probe higher masses; the full axion window is uncovered [Level C/D — src: B47 — flag: reach evolves quickly]. Resolution: detection confirms PQ; exclusion forces alternatives (Nelson–Barr, etc.) [Level B; src: B44].

## 12.2 Hierarchy problem and naturalness

The electroweak scale v ≈ 246 GeV is unstable under quantum corrections: δm_H² ~ (g²/16π²)Λ² where Λ is the SM's cutoff [Level A for mechanism; src: B40, B38]. For Λ = M_P ≈ 1.22×10¹⁹ GeV, the bare mass must cancel the loop term to ~1 part in 10³² — the hierarchy problem [Level B as problem statement; whether it *requires* a solution is debated; src: B40, B64].

### 12.2.1 Worked example — the top-loop fine-tuning estimate

The dominant contribution is the top loop: δm_H² ≈ (y_t²/8π²)Λ² with y_t ≈ 1 (y_t = √2 m_t/v ≈ 0.99) [Level A for inputs; src: B47]. For Λ = M_P = 1.22×10¹⁹ GeV:

δm_H² ≈ (1/8π²)(1.22×10¹⁹)² GeV² ≈ 0.0127 × 1.49×10³⁸ ≈ 1.9×10³⁶ GeV²
[unit check: dimensionless y_t² × Λ² in GeV² = GeV², consistent with m_H² in natural units ℏ = c = 1].

Fine-tuning Δ ≈ δm_H²/m_H² ≈ 1.9×10³⁶/(125)² ≈ 1.9×10³⁶/1.56×10⁴ ≈ 1.2×10³² (10³²–10³⁴ by convention) [Level B for arithmetic; Level C/D for interpretation — src: B40]. 't Hooft's criterion demands symmetry protection the SM lacks. The LHC's null BSM results have weakened urgency — some argue only a *little* hierarchy problem remains, or that environmental selection dissolves it [Level D/E for such proposals; src: B40, B64 — flag: the field's most actively debated meta-question]. SUSY solves it via stop-loop cancellation (δm_H² ~ (y_t²/16π²)m_SUSY², needing m_SUSY ~ TeV) but is excluded in its natural region below ~TeV, pushing toward split spectra [Level C for bounds; Level D for SUSY — src: B47]. Resolution: TeV-scale partner discovery restores naturalness; continued nulls favor fine-tuning acceptance or new mechanisms (relaxion, composite Higgs) [Level D for proposals; src: B40].

## 12.3 The flavor puzzle

The SM has 19 free parameters; 13 are flavor-sector: 6 quark masses, 3 charged-lepton masses, 4 CKM, and 7+ neutrino parameters. The puzzle is their *structure*: quark masses span five orders (m_u ~ 2 MeV to m_t ~ 173 GeV), CKM is nearly diagonal (angles ≲ 0.23 rad), while PMNS has two large mixing angles — a striking quark-lepton asymmetry [Level A for parameters; Level B for puzzle; src: B47, B59]. Why three generations? Why these Yukawa hierarchies? Why is quark CPV small (J ~ 3×10⁻⁵) but leptonic δ_CP potentially large (~212°/274°, NuFIT-6.0) [Level B; src: B59]? Frameworks — Froggatt–Nielsen symmetries, extra dimensions, partial compositeness, GUTs — are all Level D: viable, unconstrained [src: B40, B44 — flag: no flavor model has a confirmed signature]. The flavor-anomaly program (§10.5, carried flag (q)) is the sharpest probe of SM flavor universality [Level C/D]. Resolution: LHCb-upgrade and Belle II will test SM flavor [Level B; src: B47, B49].

## 12.4 Neutrino mass mechanism and 0νββ

Oscillations prove neutrino masses (Level A) but the SM has no right-handed neutrinos and no mechanism for m_ν ≲ 0.1 eV [Level A for bound; src: B36, B47]. The seesaw (Part 10 §10.4) generates them via heavy Majorana singlets: m_ν ≈ −m_D M_R⁻¹ m_Dᵀ with M_R ~ 10¹⁴ GeV [Level B for mechanism; Level D for scale; src: B44]. The decisive test is **0νββ**: observation proves Majorana neutrinos; absence favors Dirac neutrinos [Level A for logic; Level C for limits — src: B36, B47]. Current half-life limits τ₁/₂ ~ 10²⁵–10²⁶ yr constrain m_ββ ≲ 0.05–0.2 eV, dominated by nuclear-matrix-element uncertainty (D23 interface) [Level C/D; src: B47 — flag: limits evolve]. Mass ordering is unresolved — NuFIT-6.0 allows both; DUNE and JUNO will resolve in the 2030s [Level B for program; src: B59, B47]. Resolution: 0νββ + ordering + cosmology triangulate the mechanism [Level B; src: B36].

## 12.5 Dark matter particle identity

Astrophysical evidence is overwhelming [Level A; Ω_DM h² ≈ 0.12; src: B48]. The particle identity is unknown: the WIMP miracle motivated three decades of searches, but direct (XENONnT, LZ, PandaX), indirect (Fermi-LAT, IceCube), and collider (§10.9) searches are all null at increasing sensitivity [Level A for nulls; Level C/D for surviving space — src: B47, B48]. The landscape has broadened: compressed/feeble WIMPs, axions/ALPs (§12.1), sterile neutrinos, primordial black holes, asymmetric DM, SIMPs, ultra-heavy states [Level D for most; src: B44, B48]. Resolution: multi-ton direct detection, full axion-band coverage, FCC-hh/muon-collider reach — detection in any channel would transform the field [Level B for program; src: B47].

## 12.6 Proton decay and baryogenesis

The SM conserves B perturbatively; baryogenesis requires its violation (η ≈ 6×10⁻¹⁰, Level A), and GUTs predict proton decay [Level A for requirement; Level B for predictions; src: B44, B48]. Super-K limits τ(p→e⁺π⁰) ≳ 10³⁴ yr exclude minimal SU(5) and squeeze SUSY-GUTs [Level B; src: B47 — flag: limits evolve]. Mechanisms — GUT, leptogenesis (requiring Majorana neutrinos, connecting §12.4), electroweak (the SM cannot provide a strong-enough transition), Affleck–Dine — remain viable but unconstrained [Level D for most; src: B44, B40]. Leptogenesis's Majorana requirement means a 0νββ discovery would support the most economical baryogenesis scenario [Level B for logic; src: B44]. Resolution: Hyper-K/DUNE extend sensitivity ~10×; CMB/GW signatures of phase transitions could probe baryogenesis directly [Level B for program; Level D for signatures — src: B47, B48].

## 12.7 BSM search program status

The LHC's Runs 1–3 found no confirmed BSM signal; null results constrain all frameworks [Level A for nulls; Level C/D for interpretations — src: B47]. Status:

- **SUSY:** gluinos ≳ 2 TeV, squarks ≳ 1–1.5 TeV (simplified-model dependent); the natural region solving §12.2 is largely excluded → split/mini-split spectra [Level C; src: B47 — flag: limits model-dependent].
- **Extra dimensions:** ADD/RS constrained by resonance and missing-energy searches; fundamental scale pushed above ~TeV [Level C; src: B47].
- **Leptoquarks:** motivated by flavor anomalies; excluded ≲ 1.5–2 TeV at O(1) coupling [Level C/D; src: B47 — flag: anomaly unresolved].
- **Compositeness:** partial compositeness viable at ~10 TeV scale [Level D; src: B40].
- **String theory:** mathematically rich, experimentally silent at accessible energies; UV-completion motivation, not a testable framework [Level D/E; src: B40].

The meta-pattern is a *little hierarchy*: the SM works to per-mille precision yet permits no new particles below ~TeV, requiring fine-tuning, decoupling, or hiding mechanisms (relaxion, neutral naturalness) [Level B for pattern; Level D for solutions; src: B40]. Resolution: HL-LHC (3000 fb⁻¹) and future facilities extend reach; the intensity frontier probes feeble couplings [Level B; src: B47].

**Figure 12.7 — BSM parameter-space coverage schematic.** A log-scale exclusion plot in the (mediator mass M, coupling g) plane for a generic s-channel mediator: shaded regions mark exclusions from LEP (M ≲ 200 GeV), Tevatron, LHC Run 1–3 (M ≲ 1.5–3 TeV at g ~ 1, weakening as g decreases), and projected HL-LHC reach; surviving "islands" near threshold couplings and the high-mass/feeble-coupling corner (accessible only to intensity-frontier experiments) remain open. It illustrates the §12.7 meta-pattern — null results push all frameworks into fine-tuned or decoupled corners — and is schematic rather than data (Level B for the pattern; src: B47).

## 12.8 Muon g−2 and the W mass

**Muon g−2:** a_μ^exp = 1165920.5×10⁻¹⁰ (E821 + E989, ~0.2 ppm). The HVP contribution is evaluated by dispersion relations or lattice QCD; the BMW lattice result is systematically higher than dispersion, reducing the tension from ~4σ to ~1–2σ or eliminating it depending on combination [Level C/D; src: B47, B51 — carried flag (o), STILL OPEN]. Resolution hinges on e⁺e⁻→hadrons cross-section measurements (CMD-3, SND, BESIII) and upcoming lattice work; E989 final and E34 will halve experimental uncertainty [Level B for program; src: B47 — flag: theory is the bottleneck].

**W mass:** CDF-II's 2022 M_W = 80.4335 ± 0.0099 GeV was ~7σ above the SM fit (~80.36 GeV); later ATLAS/CMS/LHCb measurements reduced but did not eliminate the tension [Level C/D; src: B60 — carried flag (n), STILL OPEN]. M_W is a global observable — BSM oblique corrections (§10.1) shift it — so a confirmed deviation is a portal to new physics [Level B for logic; src: B60]. Resolution: the full Tevatron/LHC combination will decide statistical vs systematic vs physical [Level B; src: B60].

## 12.9 Higgs self-coupling and vacuum stability

λ_HHH is the last unmeasured significant SM parameter: it fixes V(φ) = μ²φ†φ + λ(φ†φ)² (Part 4 §4.7) and, via RG evolution, the vacuum's stability [Level B; src: B64, B47]. SM predicts λ(M_Z) ≈ 0.129; a deviation would signal compositeness or BSM [Level B; src: B47]. HH production at the LHC is ~100× below discovery; HL-LHC reaches ~50% λ precision via HH→bb̄γγ/bb̄ττ; FCC-hh/muon collider could reach ~10–20% [Level B for projections; Level C for timelines — src: B47 — flag: schedules political]. The vacuum connection (§10.10): a ~10% λ deviation shifts Λ_I by orders of magnitude — a rare case where a *particle* measurement probes *cosmological* vacuum structure [Level B; src: B63, B64]. Resolution: HL-LHC and FCC-era HH [Level B; src: B47].

## 12.10 Quantum gravity interface

Treat this only as motivation (→ D46/D47). The SM's limitations motivating quantum gravity: (i) hierarchy problem (§12.2); (ii) vacuum metastability (§10.10); (iii) perturbative gravity failing at M_P; (iv) the cosmological-constant problem — SM vacuum energy is ~10¹²⁰ below naive QFT estimates [Level A for observations; Level D/E for solutions — src: B40, B64]. Their particle interfaces (SUSY, extra dimensions) are constrained, not confirmed [Level D/E; src: B40 — flag: motivational by design]. Resolution: none within particle physics; the interface is conceptual [Level A for boundary; src: B41].

## 12.11 Classification of open problems

| Problem | Status | Level | Resolving experiment |
|---|---|---|---|
| Strong CP | Established; axion solution well-motivated, unconfirmed | B (problem) / C (axion) | ADMX, IAXO, helioscopes |
| Hierarchy/naturalness | Established problem; "is it a problem?" debated | B / D (solutions) | LHC BSM, FCC-hh |
| Flavor puzzle | Established puzzle; no confirmed deviation | B / D (models) | LHCb-upgrade, Belle II, DUNE |
| Neutrino mass mechanism | Established problem; seesaw favored | B / D (scale) | 0νββ, DUNE/JUNO, cosmology |
| Dark matter identity | Established existence; identity open | A (existence) / C–D (identity) | Direct/indirect/collider searches |
| Proton decay/baryogenesis | Established requirement; mechanism unknown | B / D | Hyper-K, DUNE, CMB/GW |
| BSM viability | Active search; nulls constrain all | C / D (models) | HL-LHC, FCC, intensity |
| Muon g−2 | Active anomaly; theory-limited | C/D | E989 final, E34, lattice+dispersion |
| W mass | Active anomaly; may resolve | C/D | Full LHC combination |
| Higgs self-coupling | Established parameter; unmeasured | B | HL-LHC, FCC-hh, muon collider |
| Vacuum stability | Established consequence | B | Top/Higgs mass precision |
| Quantum gravity interface | Motivational only | D/E | None in particle physics |

## 12.12 Part 12 synthesis

The open problems share a pattern: they are all *boundary* problems arising where the SM meets scales or sectors it cannot describe — strong CP (§12.1), hierarchy (§12.2), flavor (§12.3), neutrino mass (§12.4), dark matter (§12.5), baryogenesis (§12.6), the BSM scale (§12.7), precision anomalies (§12.8), the Higgs potential (§12.9), and quantum gravity (§12.10). None is Level E speculation — every one has an experimental path to resolution within ~two decades, even if the answer is "the SM is complete" [Level B for assessment; src: B47]. Installments 10–11 (Parts 13–15) consolidate the structure.

## 12.13 Section-level continuity notes

Carried-over audit flags (a)–(dd) from Installments 02–08 all remain open for audit; moving-status claims (n) W-mass, (o) g−2, (q) LHCb reaffirmed STILL OPEN at §§12.3/12.8. New flags this installment: (ee) hierarchy fine-tuning number is convention-dependent (10³²–10³⁴) — Level B for audit; (ff) BSM exclusion limits are simplified-model-dependent — Level C; (gg) 0νββ half-life limits are rapidly improving — Level C/D; (hh) dark-matter candidate landscape is broad and evolving — Level C/D by design.

---

## SESSION CONTINUITY RECORD

```
CURRENT INSTALLMENT:     PHYS-D22-Inst-09.md (Parts 11–12)
CURRENT PART:            11–12 (complete, §§11.1–11.8 and §§12.1–12.13)
CURRENT CHAPTER:         Ch. 11–12 (Parts 11–12 complete)
COMPLETED SECTIONS:      Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.11);
                         Part 4 (§§4.1–4.12); Part 5 (§§5.1–5.7); Part 6 (§§6.1–6.9);
                         Part 7 (§§7.1–7.8); Part 8 (§§8.1–8.9); Part 9 (§§9.1–9.8);
                         Part 10 (§§10.1–10.13); Part 11 (§§11.1–11.8);
                         Part 12 (§§12.1–12.13)
SECTIONS IN PROGRESS:    none
REMAINING SECTIONS:      Parts 13–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT:  ACTUAL: 3,993 words this installment (wc -w verified);
                         cumulative 65,734 words (prior 61,741 + this installment)
SOURCES CONSULTED:       B31–B38, B40–B41, B44, B46–B51, B59–B60, B63–B65
EQUATIONS DOCUMENTED:    Hierarchy fine-tuning δm_H² ≈ (y_t²/8π²)Λ²; worked example
                         δm_H²/m_H² ~ 10³² for Λ = M_P (unit checks GeV², natural
                         units); seesaw, axion mass, oblique parameters (referenced)
WORKED EXAMPLES:         (a) Hierarchy fine-tuning: y_t ≈ 1, Λ = M_P = 1.22e19 GeV →
                         δm_H² ≈ 1.9e36 GeV², Δ ~ 10³² — unit check: y_t² × GeV² =
                         GeV² = m_H² in natural units
IMPORTANT CONCEPTS ESTABLISHED: D21/D22 boundary; D23 nucleon boundary; D45 machine/
                         physics split; D46–48 motivational interfaces; D26 analogy-
                         without-equivalence; EFT hierarchy stack; cross-reference
                         table; open-problem classification; boundary-problem thesis
CROSS-REFERENCES CREATED: PHYS-D21, PHYS-D23, PHYS-D26, PHYS-D41, PHYS-D45,
                         PHYS-D46–D48
UNRESOLVED RESEARCH QUESTIONS: none blocking; Part 13 (Reference & Technical
                         Archive) assigned to Inst-10 (~2,400 w); Parts 14–15 to Inst-11
KNOWN ERRORS REQUIRING REVIEW: carried-over flags (a)–(dd) remain open; new flags
                         (ee)–(hh) introduced in §12.13. Moving-status claims remain
                         Level C/D as of the 2026-11-24 cutoff.
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-10.md — Part 13 Reference & Technical
                         Archive (~2,400 words): universal equation catalog with validity
                         domains; key parameter tables (SM masses/couplings, CKM/PMNS
                         NuFIT-6.0 values); detector/experiment and facility parameter
                         archive; notation and unit conventions; symbol glossary.
                         Then Inst-11: Parts 14–15 Critical Synthesis + Bibliography.
```

---

*End of PHYS-D22-Inst-09.md — Installment 9 of 11 planned. Parts 11–12 complete. Next: Inst-10 (Part 13 — Reference & Technical Archive).*
