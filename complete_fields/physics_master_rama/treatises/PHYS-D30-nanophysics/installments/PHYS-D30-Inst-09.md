---
title: "PHYSICS DOMAIN 30 — NANOPHYSICS AND MESOSCOPIC PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D30-nanophysics/installments/PHYS-D30-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D30
department: "VI — Condensed Matter and Materials Physics"
domain_number: 30
domain_title: Nanophysics and Mesoscopic Physics
version: 1.6
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "8,911 (this installment; cumulative 74,153 across Installments 01–09)"
completion_status: "INSTALLMENTS COMPLETE — AUDIT PENDING"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–12 of this treatise; foundational texts cited therein"
---
# PHYSICS DOMAIN 30 — NANOPHYSICS AND MESOSCOPIC PHYSICS

```
DOCUMENT ID:            PHYS-D30
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          30
DOMAIN TITLE:           Nanophysics and Mesoscopic Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.6
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      8,911 (this installment; cumulative 74,153 across Installments 01–09)
COMPLETION STATUS:      INSTALLMENTS COMPLETE — AUDIT PENDING
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–12 of this treatise; foundational texts cited therein
PRIMARY SUBJECTS:       Reference & Technical Archive (glossary, equation index, symbol/notation index, constants and reference tables, historical timeline, scientists/institutions, landmark experiments, cross-domain reference map, texts/data resources); Critical Scientific Synthesis (intellectual assessment, conceptual structure, historical and future arc); Research Bibliography & Source Archive (organization, consolidation, citation/evidence practice)
RELATED DOMAINS:        PHYS-D03, D04, D05, D06, D07, D11, D13, D14, D15, D20, D24, D25, D26, D27, D28, D29, D38, D40, D41, D42, D43, D44, D49, D50
MATHEMATICAL REQUIREMENTS: All equations catalogued in Parts 4–5; archive-level familiarity with the full symbol set
EXPERIMENTAL REQUIREMENTS: None beyond Parts 8–10 instrumentation context
PRIMARY SOURCES:        Treatise-internal archive of Parts 1–12; plan/BIBLIOGRAPHY.md B01–B84
SECONDARY SOURCES:      Imry 1997; Datta 1995/2005; Nazarov & Blanter 2009; Beenakker 1997; CODATA 2022
KNOWN LIMITATIONS:      Part 3 depth deficit unresolved (flagged eight times); Part 13 tables are transcriptions with Level B provenance; glossary consolidates ~280 projected terms to ~100 core terms (documented deviation); Inst-08 §11.5 labeled chaos "D29" — corrected to D49 here per RECONNAISSANCE §6; full bibliography detail resides in plan/BIBLIOGRAPHY.md (not reprinted)
NEXT INSTALLMENT:       None — treatise prose complete; independent audit per standards/AUDIT_PROMPT.md → audit/PHYS-D30_AUDIT.md is the next task (STANDARDS_ADDENDUM §S4)
```

**Installment:** 09 (FINAL) · **Parts covered:** Part 13 — Reference & Technical Archive (§13.1–13.10); Part 14 — Critical Scientific Synthesis (§14.1–14.3); Part 15 — Research Bibliography & Source Archive (§15.1–15.2) · **Evidence classification:** Archive material is predominantly Level B transcriptions of Parts 1–12 and `plan/BIBLIOGRAPHY.md`; CODATA constants are Level A [D30-B62]; synthesis judgments in Part 14 are Level B/C (interpretive); contested frontier items retain their Part-12 Level C/D flags.

**Inline table of contents:** Part 13 — §13.1 Archive conventions · §13.2 Glossary and terminology (13.2.1 mesoscopic transport; 13.2.2 quantum-dot and single-electron; 13.2.3 molecular-electronics, nanomechanics, and probe) · §13.3 Equation index · §13.4 Symbol, notation, and units index · §13.5 Constants and reference tables · §13.6 Historical timeline · §13.7 Key scientists and institutions · §13.8 Landmark experiments and datasets · §13.9 Cross-domain reference map · §13.10 Recommended texts and data resources · Part 14 — §14.1 Intellectual assessment · §14.2 Conceptual structure · §14.3 Historical and future arc · Part 15 — §15.1 Bibliography organization · §15.2 Citation and evidence practice · Consolidated bibliography index · Figure D30-15 · SESSION CONTINUITY RECORD.

---
# PART 13 — REFERENCE & TECHNICAL ARCHIVE

Part 13 consolidates the reference material of the treatise into a single archive. Its function is retrieval, not exposition: a reader who has worked through Parts 1–12 should be able to locate here (i) every term of art the treatise uses, (ii) every equation family with the section where it is derived, (iii) the symbol set and unit conventions, (iv) the constants and benchmark length scales anchoring the numerical content, (v) the historical and institutional provenance of the discipline, and (vi) the cross-domain map governing citations. Nothing in Part 13 introduces new physics; where a number or name appears without a derivation it is a transcription of a keyed source, and the evidence tag records whether it is Level A (established law/constant), Level B (textbook data or treatise-internal synthesis), or lower. The governing convention is the one fixed in Part 1: transport quantities are SI, conductances are quoted in units of `2e²/h` (spin-degenerate), energies are in eV or μeV unless stated otherwise, and every borrowed claim carries a `[D30-Bnn]` key resolvable in `plan/BIBLIOGRAPHY.md`.

## 13.1 Archive conventions and scope

**Units and constants.** All numerical work uses SI units internally. The constants used throughout are the CODATA 2022 recommended values (Level A; src: [D30-B62]): `e = 1.602 176 634 × 10⁻¹⁹ C` (exact), `h = 6.626 070 15 × 10⁻³⁴ J·s` (exact), `ħ = 1.054 571 817 × 10⁻³⁴ J·s`, `k_B = 1.380 649 × 10⁻²³ J K⁻¹` (exact), `c = 299 792 458 m s⁻¹` (exact), `N_A = 6.022 140 76 × 10²³ mol⁻¹` (exact), `m_e = 9.109 383 7139 × 10⁻³¹ kg`, `ε_0 = 8.854 187 8188 × 10⁻¹² F m⁻¹`, `μ_0 = 1.256 637 062 12 × 10⁻⁶ N A⁻²`. The exact SI constants carry no uncertainty; the others carry relative uncertainties at the 10⁻¹⁰ level or better (Level A; [D30-B62]). Derived metrological quanta — `G_0 = 2e²/h`, `R_K = h/e²`, flux quantum `h/2e`, thermal voltage `k_BT/e` — are tabulated in §13.5.2 with the same provenance.

**Evidence tagging in the archive.** Constants are Level A when CODATA or exactly derived; representative device parameters (typical 2DEG mobility, typical molecular decay constant) are Level B and quoted as ranges where the literature varies. Glossary definitions are retrieval aids; the derivation is in the section cited, and cross-domain terms are marked with their authoritative home per §13.9.

**Worked example — recovering the conductance quantum.** `G_0 = 2e²/h = 2 × (1.602 176 634 × 10⁻¹⁹)² / 6.626 070 15 × 10⁻³⁴ = 7.748 091 729 × 10⁻⁵ S`, i.e., `1/G_0 = 12 906.4037 Ω` per spin-degenerate channel; the quantum Hall standard uses the single-spin `h/e² = 25 812.80745 Ω` (Level A; [D30-B62]). Both anchor every conductance number in the treatise: when a device reports `G = N·G_0`, `N` is the number of open channels (Part 4 §4.2, Part 7 §7.1).

## 13.2 Glossary and terminology

The TOC projected ~280 glossary terms across three sub-glossaries. The archive consolidates to ~100 core terms grouped by the treatise's architecture; leaf variants (every named quasiparticle, every process variant) are covered by parent entries and the Part-7/Part-9 treatments they summarize. This consolidation is a documented deviation, logged in the continuity record — not a silent omission (Level B; convention).

### 13.2.1 Mesoscopic transport glossary

| Term | Definition | § |
|------|-----------|---|
| 2DEG | Electron gas confined to a plane by a heterojunction | 3.2, 7.1 |
| QPC | Narrow constriction transmitting integer channels | 7.1 |
| Conductance plateau | Step of `G = N·2e²/h` vs gate voltage | 7.1.1 |
| Saddle-point potential | Smooth 1D constriction giving smooth `T_n(E)` steps | 4.2, 7.1 |
| Ballistic / diffusive | `L ≪ l_e` vs `l_e ≪ L ≪ L_φ` transport regimes | 3.1 |
| `l_e`, `L_φ`, `L_T`, `ξ` | Elastic mfp, phase-coherence, thermal, localization lengths | 3.1, 7.2 |
| Thouless energy `E_Th` | `ħD/L²`; discreteness scale of a diffusive sample | 3.1 |
| Weak localization | Conductance *reduction* from coherent backscattering | 7.2.1 |
| Cooperon / diffuson | Particle-particle / particle-hole disorder ladders | 4.4 |
| UCF | `δG ~ e²/h` sample-specific conductance fluctuations | 7.2.2 |
| Aharonov–Bohm effect | Phase `2πΦ/Φ_0` around a flux | 7.2.3 |
| Persistent current | Equilibrium ring current `I ~ eE_Th/ħ` | 7.2.4 |
| Landauer formula | `G = (2e²/h)Σ_n T_n` | 4.3.1 |
| Büttiker formula | Multi-terminal generalization with voltage probes | 4.3.1 |
| `S`-matrix | Scattering matrix; unitary | 4.1.2 |
| `T_n` | Transmission eigenvalue of channel `n` | 4.1.2 |
| Contact / Sharvin resistance | `h/2e²N` ideal lead–conductor interface resistance | 4.3.1 |
| Fano factor | `F = S_I/(2eI)`; 1 Poissonian, <1 sub-, >1 super-Poissonian | 5.2.4 |
| Shot / Nyquist noise | `S_I = 2eIF` / `4k_BTR` equilibrium voltage noise | 7.1.3, 8.2 |
| Full counting statistics | `P(Q,t)` distribution of transmitted charge | 7.1.3 |
| Coulomb blockade | Tunneling suppressed when `E_C = e²/2C_Σ ≫ k_BT, Γ` | 7.3 |
| Charging energy | `E_C`; cost of adding one electron | 5.3.1 |
| Orthodox theory | Rate-equation theory of single-electron tunneling | 5.3.2 |
| SET / single-electron box | Two-junction transistor / one-island device | 7.3 |
| Coulomb diamond / staircase | `I(V_g,V_sd)` stability diagram / `I–V` steps | 7.3 |
| Cotunneling | Second-order virtual tunneling through blockaded island | 7.3.2 |
| Kondo effect (dot) | Lead screening of localized spin → zero-bias resonance | 7.5.1 |
| Andreev reflection | Electron→hole reflection at N–S interface | 10.1 |
| Majorana bound state | Zero mode with proposed non-Abelian statistics | 10.1.2 |
| NEGF | Nonequilibrium Green's functions; Keldysh-contour formalism | 4.4.1 |
| `G^R`, `G^<`, `Σ`, `A` | Retarded/lesser propagators, self-energy, spectral function | 4.4.1 |
| WKB approximation | Semiclassical tunneling; exponent `∫κ dx` | 4.3.3 |
| Tight-binding | Discrete-lattice Hamiltonian `−tΣc†c + h.c.` | 4.5.1 |
| Effective-mass approximation | `ψ = F(r)u_c(r)` → `[−ħ²∇²/2m*+V]F = EF` | 4.2.2 |
| BenDaniel–Duke | Interface matching: `F` and `(1/m*)∂F/∂n` continuous | 4.2.2 |
| Screening | Thomas–Fermi / Debye screening of potentials | 4.2.3 |
| Quantum Hall standard | `R_K = h/e²` defines the ohm | 8.1 |
| Onsager/Büttiker reciprocity | `G_{ij}(B) = G_{ji}(−B)` | 5.2 |

### 13.2.2 Quantum-dot and single-electron glossary

| Term | Definition | § |
|------|-----------|---|
| Quantum dot (mesoscopic) | `0D` island with discrete spectrum | 7.4 |
| Quantum dot (materials) | Colloidal nanocrystal; confinement-tuned bandgap | 7.9 |
| Artificial atom | Dot whose addition spectrum mimics atomic shells | 7.4.2 |
| Addition energy / spectrum | `μ(N+1)−μ(N)`; sequence of chemical potentials vs `N` | 5.4 |
| Fock–Darwin spectrum | Exact few-electron spectrum in parabolic dot + `B` | 7.4.3 |
| Shell structure / Hund's rule | Closed shells at `N=2,6,12…` / max-spin filling | 7.4.2 |
| Exchange `J` | Singlet–triplet splitting; enables exchange-only qubits | 7.4.4 |
| Constant-interaction model | `E(N)=Σ ε_i + E_C(N−N_0)²` | 5.4.1 |
| Spin qubit | Electron-spin two-level system in a dot | 9.4, 10.6 |
| Valley splitting `Δ_v` | Si valley splitting `~10–100 μeV`, device-variable | 7.4.3 |
| Valley–orbit coupling | Intervalley coupling at rough interfaces | 7.4.3 |
| `g`-factor, Rashba/Dresselhaus | Zeeman splitting; structural/bulk inversion SO couplings | 7.4.3 |
| Kondo ridge | Zero-bias conductance peak vs gate | 7.5.1 |
| Coulomb peak / valley | Conductance maxima at degeneracy / minima between | 7.4 |
| Charge sensor / RF reflectometry | Nearby QPC/SET readout / dispersive MHz–GHz readout | 8.2–8.3 |
| Pauli spin blockade | Spin-selective tunneling suppression in double dots | 9.4.2 |
| Singlet–triplet / exchange-only qubit | `(1,1)` two-electron / three-spin logical states | 10.6 |
| Luttinger liquid / spin–charge separation | Interacting 1D liquid; independent spin/charge modes | 7.9.2 |

### 13.2.3 Molecular-electronics, nanomechanics, and probe glossary

| Term | Definition | § |
|------|-----------|---|
| Molecular junction | Single molecule or SAM bridging electrodes | 7.6, 9.2 |
| Break junction | Mechanically formed nanoscale gap (MCBJ, STM-BJ) | 7.6.2 |
| Conductance histogram | Log-binned counts identifying molecular plateaus | 7.6.3 |
| `β` decay constant | `G(L)=G_c e^{−βL}`; ~0.1 Å⁻¹ conjugated, ~1 Å⁻¹ saturated | 9.2.1 |
| HOMO / LUMO | Frontier molecular orbitals | 5.5 |
| Breit–Wigner transmission | `T(E)=Γ_LΓ_R/[(E−ε)²+Γ²]` | 5.5.2 |
| Newns–Anderson model | Chemisorption Hamiltonian for molecule–metal coupling | 5.5.2 |
| Level alignment | Molecular levels vs `E_F`; sets `G` and `S` | 9.2.1 |
| Contact resistance | `~1/G_0` interface resistance dominating short junctions | 7.6 |
| STM / STS | Scanning tunneling microscope / spectroscopy; `I∝e^{−2κz}` | 7.9.1 |
| AFM / nc-AFM / KPFM | Force microscope / noncontact / Kelvin-probe variants | 7.9.2 |
| Force spectroscopy | Force–extension measurement of single molecules | 10.8.1 |
| Optical / magnetic tweezers | `k=4πnP/(cλ)` trap / field-gradient trap | 9.1.1 |
| NEMS resonator | Nanoelectromechanical beam; `ω_0`, `Q`, `k` | 7.8 |
| `Q`, thermomechanical noise | `ω_0/γ`; `S_F^{1/2}=√(4k_B Tk/(ω_0 Q))` | 5.6 |
| Standard quantum limit | Imprecision–backaction noise balance | 9.3.3 |
| Optomechanics / cooperativity | Light–mechanics coupling; `C=4g_0²n_c/(κΓ_m)` | 9.3.3 |
| Nanopore / ionic-current blockade | `~nm` pore; `ΔI/I` few-% dips per analyte | 7.10.3 |
| Capture / translocation | Diffusion-limited entry vs voltage-driven passage | 7.10.3 |
| DNA origami / self-assembly | Scaffolded nanostructures / thermodynamic assembly | 7.10.4, 10.9 |
| EBL / FIB / ALD | Electron-beam / focused-ion lithography; atomic layer deposition | 10.9 |
| Lock-in / real-time electron counting | Phase-sensitive detection / `~MHz` single-event counting | 8.2–8.3 |
| LSPR / SERS / s-SNOM | Localized plasmon / enhanced Raman (`10⁶–10¹⁰`) / near-field microscopy | 9.5, 7.9.4 |
| Strong coupling / quantum plasmonics | `g>(κ,γ)/2` polaritons / quantum plasmon modes | 10.7.2–10.7.4 |

## 13.3 Equation index

The equation catalog of Parts 4–5 is indexed by family; full derivations are in the sections cited and symbols in §13.4.

### 13.3.1 Landauer/Büttiker conductance and noise

| Equation | Content | Derived |
|----------|---------|---------|
| `G = (2e²/h)Σ_n T_n` | Two-terminal Landauer conductance | 4.3.1, 5.2.1 |
| `I = (2e/h)∫T(E)[f_L−f_R]dE` | Landauer current with Fermi functions | 5.2.1 |
| `G_{ij} = (2e²/h)(δ_{ij}N_i − T_{ij})` | Büttiker multiprobe conductance | 4.3.1 |
| `G = N·2e²/h` | Quantized QPC conductance steps | 5.2.3, 7.1.1 |
| `F = ΣT_n(1−T_n)/ΣT_n`; `S_I = 2eIF` | Fano factor and shot noise | 5.2.4 |
| `G_{ij}(B) = G_{ji}(−B)` | Onsager/Büttiker reciprocity | 5.2.2 |
| `δG ~ e²/h`; `I_p ~ eE_Th/ħ` | UCF and persistent-current scales | 7.2.2, 7.2.4 |
| `φ = 2πΦ/Φ_0`, `Φ_0 = h/e` | Aharonov–Bohm phase, flux quantum | 7.2.3 |
| `G = (2e²/h)Tr[t†t]` | Fisher–Lee conductance–transmission relation | 4.3.2 |
| `ρ(E) = (1/2πi)Tr[G^R−G^A]` | DOS from Green's functions | 4.4.1 |

### 13.3.2 Coulomb-blockade and quantum-dot equations

| Equation | Content | Derived |
|----------|---------|---------|
| `E_C = e²/2C_Σ` | Single-island charging energy | 5.3.1 |
| `E(N) = Σ ε_i + E_C(N−N_0)²` | Constant-interaction dot energy | 5.4.1 |
| `μ(N) = E(N)−E(N−1)` | Chemical potential / addition energy | 5.4.1 |
| `k_BT_K ~ √(ΓU)·exp[−π|ε_d(ε_d+U)|/ΓU]` | Kondo temperature scale | 5.4.3 |
| `T(E) ∝ (q+ε)²/(1+ε²)` | Fano lineshape | 7.5.3 |
| `H = ε_a n_a + Σ_k ε_k n_k + Σ_k(V_k c†_k a + h.c.)` | Newns–Anderson Hamiltonian | 5.5.2 |
| `J = 4t²/U` (Hubbard limit) | Double-dot exchange | 7.4.4 |
| `E_{n,m} = ħω_0(2n+|m|+1) + mħω_c/2` | Fock–Darwin spectrum | 7.4.3 |
| `g = 2 + g_s + g_v` | Shell-filling degeneracy | 7.4.2 |
| `S = (k_B/e)(⟨E−E_F⟩/k_BT)`; `ZT = S²σT/κ` | Mott Seebeck; thermoelectric figure of merit | 5.5.3, 9.2.3 |

### 13.3.3 Nanomechanical, probe, and molecular-junction equations

| Equation | Content | Derived |
|----------|---------|---------|
| `ω_0 = (1/L²)√(EI/ρA)`; `Q = ω_0/γ` | Beam resonance; quality factor | 5.6.1–5.6.2 |
| `S_F^{1/2} = √(4k_B Tk/(ω_0 Q))` | Thermomechanical force-noise floor | 5.6.3 |
| `C = 4g_0²n_c/(κΓ_m)`; `H_int = ħg_0 a†a(b+b†)` | Optomechanical cooperativity and coupling | 9.3.3 |
| `I ∝ V_b ρ_s e^{−2κz}` | STM tunneling current (`κ=√(2mφ)/ħ`) | 5.6.4, 7.9.1 |
| `Δf = −(f_0/2k)(∂F/∂z)` | AFM frequency-shift force-gradient relation | 5.6.4 |
| `G(L) = G_c e^{−βL}` | Molecular conductance decay | 5.5.1 |
| `k_trap = 4πnP/(cλ)` | Optical-tweezer stiffness | 9.1.1 |
| `ω_sp = ω_p/√(1+2ε_m)` | Quasistatic LSPR resonance | 9.5.1 |
| `Q ≥ k_BT ln 2` | Landauer erasure bound | 7.10.1 |
| `⟨e^{−σ/k_B}⟩ = 1` | Integral fluctuation theorem | 7.10.2 |
| `⟨W⟩ ≥ ΔF − k_BT ln⟨e^{−W/k_BT}⟩` | Jarzynski equality | 7.10.2 |
| `Var(J)⟨σ⟩ ≥ 2k_B⟨J⟩²` | Thermodynamic uncertainty relation | 10.8.4 |

### 13.3.4 Confinement and spectral equations

| Equation | Content | Derived |
|----------|---------|---------|
| `E_n = ħ²π²n²/2m*L²` | Particle-in-a-box subband quantization | 4.2.1 |
| `E(k_∥) = ħ²k_∥²/2m* + E_n` | Subband dispersion; 1D DOS Van Hove | 4.2.1 |
| `[−ħ²∇²/2m* + V(r)]F = EF` | Envelope-function effective-mass equation | 4.2.2 |
| `∇²φ = −ρ/ε` (screened); `∇²E + k²E = 0` | Screened Poisson; Helmholtz for optical modes | 4.2.3–4.2.4 |
| `S(ω) = ∫⟨x(t)x(0)⟩e^{iωt}dt` | Wiener–Khinchin noise spectrum | 4.3.5 |
| `G^R = [E−H−Σ]^{−1}` | Retarded Green's function with self-energy | 4.4.1 |
| `T ∼ e^{−2∫κ(x)dx}` | WKB tunneling exponent | 4.3.3 |
| `N(E) ~ Σ_p e^{iS_p/ħ}/√|det(∂²S_p)|` | Gutzwiller trace formula | 4.3.4 |
| `P(s) = (πs/2)e^{−πs²/4}` | Wigner–Dyson GOE level-spacing distribution | 4.3.4 |
| `H = −tΣ⟨ij⟩(c†_i c_j + h.c.)` | Tight-binding lattice Hamiltonian | 4.5.1 |
| `I = (2e/h)∫Tr[Γ_L G^R Γ_R G^A][f_L−f_R]dE` | NEGF current formula | 4.4.1 |
| `∂ρ/∂t = −i[H,ρ] + dissipator` | Pauli master equation | 4.1.4 |
| `∂P/∂t = −∇·J`; `J = −D∇P + FP/γ` | Fokker–Planck / drift–diffusion | 4.1.5 |
| `mẍ = −γẋ + ξ(t)`; `⟨ξξ⟩ = 2γk_BTδ` | Langevin equation with FDT noise | 4.1.5 |
| `k = A e^{−E_b/k_BT}` | Kramers escape rate | 7.8.4 |
| `E_Th = ħD/L²`; `L_φ = √(Dτ_φ)` | Thouless energy; coherence length | 3.1 |
| `λ_F = 2π/k_F`; `n_s = k_F²/2π` (2DEG) | Fermi wavelength–density relation | 3.1 |

## 13.4 Symbol, notation, and units index

| Symbol | Meaning | Units / context |
|--------|---------|-----------------|
| `G`, `G_0` | Conductance; `2e²/h` quantum | S |
| `R_K`, `h/e²` | Resistance quantum | Ω |
| `S`, `r`, `t` | Scattering matrix and blocks | dimensionless |
| `T_n`, `N` | Transmission eigenvalue; open-channel count | 0–1; integer |
| `F` | Fano factor | dimensionless |
| `S_I`, `S_V` | Current/voltage noise spectral density | A²/Hz, V²/Hz |
| `f_L`, `f_R` | Lead Fermi functions | dimensionless |
| `Γ`, `Γ_L`, `Γ_R` | Tunnel-broadening rates | s⁻¹ or ħΓ |
| `τ`, `τ_φ`, `D` | Transport/dephasing times; diffusion coefficient | s, s, m²/s |
| `Φ`, `Φ_0`, `B` | Flux; flux quantum `h/e`; field | Wb, Wb, T |
| `E_Th`, `L_φ`, `L_T`, `l_e`, `λ_F`, `ξ` | Thouless energy and length scales | J/eV; m |
| `C_Σ`, `C_g`, `E_C`, `U` | Capacitances; charging energy | F; J/eV |
| `ε_d`, `ε_a` | Dot level / adsorbate energy | eV |
| `μ(N)`, `N`, `N_0` | Chemical potential; electron number; offset | eV; integer |
| `V_g`, `V_sd`, `V_b`, `V_t` | Gate, source–drain, bias, tip voltages | V |
| `g`, `g_s`, `g_v`, `Δ_v`, `Δ_SO` | g-factor, degeneracies, valley/SO splittings | dimensionless; eV |
| `J`, `k_BT_K`, `T_K` | Exchange; Kondo temperature | eV; K |
| `β`, `G_c` | Molecular decay constant; contact conductance | Å⁻¹; S |
| `HOMO`, `LUMO` | Frontier molecular orbitals | — |
| `q`, `ε` | Fano parameter; reduced energy | dimensionless |
| `S`, `σ`, `κ`, `ZT` | Seebeck; conductivity; thermal conductivity; figure of merit | V/K; S/m; W/m·K |
| `ω_0`, `f_0`, `Q`, `γ` | Resonance frequency; quality factor; damping | rad/s, Hz; s⁻¹ |
| `k`, `κ` | Spring constant; STM decay `√(2mφ)/ħ` | N/m; m⁻¹ |
| `x`, `z`, `F`, `∂F/∂z` | Displacement; force; force gradient | m; N; N/m |
| `S_F`, `S_x` | Force/position noise spectral density | N²/Hz, m²/Hz |
| `g_0`, `g`, `n_c`, `κ`, `Γ_m`, `C` | Optomechanical coupling/photon number/dampings/cooperativity | Hz, s⁻¹ |
| `I`, `ΔI`, `ρ_s`, `ρ(E)` | Current; blockade change; sample/local DOS | A; states/eV·vol |
| `ε_m`, `ω_p`, `λ`, `NA`, `P`, `n` | Plasmon environment; wavelength; NA; power; index | dim'less; m; W |
| `T` | Temperature (transmission eigenvalue `T_n` is distinct) | K |

**Notation conventions.** `G`/`g` serve as conductance and coupling by context; `κ` is STM decay, optical wavevector, or cavity damping by subsection; `C` is capacitance, cooperativity, or specific heat; `F` is Fano factor, free energy, or force — section-scoped throughout. `e²/h` denotes the single-spin quantum; `2e²/h` is spin-degenerate. `T_K` is reserved for the Kondo temperature; spectroscopic cm⁻¹ units appear only in D19 boundary references.

## 13.5 Constants and reference tables

### 13.5.1 CODATA 2022 constants used

| Constant | Symbol | Value | Level |
|----------|--------|-------|-------|
| Elementary charge | `e` | 1.602 176 634 × 10⁻¹⁹ C (exact) | A [D30-B62] |
| Planck / reduced Planck | `h`, `ħ` | 6.626 070 15 × 10⁻³⁴ J·s (exact); 1.054 571 817 × 10⁻³⁴ J·s | A [D30-B62] |
| Boltzmann constant | `k_B` | 1.380 649 × 10⁻²³ J K⁻¹ (exact) | A [D30-B62] |
| Speed of light / Avogadro | `c`, `N_A` | 299 792 458 m s⁻¹ (exact); 6.022 140 76 × 10²³ mol⁻¹ (exact) | A [D30-B62] |
| Electron mass | `m_e` | 9.109 383 7139 × 10⁻³¹ kg | A [D30-B62] |
| `ε_0`, `μ_0` | Vacuum permittivity / permeability | 8.854 187 8188 × 10⁻¹² F m⁻¹; 1.256 637 062 12 × 10⁻⁶ N A⁻² | A [D30-B62] |

### 13.5.2 Derived quanta and characteristic energies

| Quantity | Value | Level |
|----------|-------|-------|
| `2e²/h` | 7.748 091 729 × 10⁻⁵ S (`1/G_0` = 12 906.4037 Ω) | A [D30-B62] |
| `h/e²` | 25 812.80745 Ω (von Klitzing constant) | A [D30-B62] |
| `h/2e` | 2.067 833 848 × 10⁻¹⁵ Wb | A [D30-B62] |
| `k_B/e` | 8.617 333 262 × 10⁻⁵ V K⁻¹ | A (derived) |
| `k_BT/e` at 300 K | 25.852 mV | A (derived) |
| `e²/2C_Σ`, `C_Σ=1 fF` | ≈ 80 μeV → blockade below ~1 K | B |
| `k_BT` at 4.2 K / 30 mK | 0.362 meV / 2.6 μeV | A (derived) |

### 13.5.3 Typical length scales and device parameters

| Quantity | Representative range | Level |
|----------|---------------------|-------|
| `λ_F` (2DEG, `n_s=2×10¹⁵ m⁻²`) | ≈ 56 nm | B; WE-1 Part 1 |
| `l_e`, `L_φ` (high-mobility 2DEG, ~30 mK) | ~1–10 μm; ~1–20 μm | B |
| `L_T` (`D≈0.7 m²/s`, 30 mK) | ≈ 13 μm | B; WE-1 |
| `E_Th` for `L=1 μm` | ≈ 0.46 μeV (~5 mK) | B; WE-1 |
| Quantum-dot lateral size / level spacing | ~30–200 nm; ~meV–100 μeV | B |
| Valley splitting Si/SiGe | ~10–100 μeV, ~10× variability | B; Part 12 §12.2.3 |
| STM decay `κ` (vacuum); molecular `β` | ~1 Å⁻¹; ~0.1 Å⁻¹ conjugated, ~1 Å⁻¹ saturated | B |
| Nanotube diameter; nanopore diameter | ~1–2 nm; ~1–10 nm | B |
| `T_2` spin qubit (`²⁸Si`); molecular coherence | ~μs–ms; ~fs–ps | B; C; Parts 10, 12 |
| Landauer-bound verification margin | within ~10–100× of `k_BT ln 2` | B; Part 12 §12.6.1 |
| Plasmon nonlocality onset | gaps ≲ 1 nm | C; Part 12 §12.7.2 |

## 13.6 Historical timeline

**1900–1959.** Gamow tunneling and Fowler–Nordheim emission (1928; B80/B81); Bloch band theory (→ Kittel B52); Onsager reciprocity (1931; B79); Kramers escape rate (1940; B73); transistor and semiconductor physics (1947; → Sze B53); Landauer transmission resistance and Kubo linear response (1957; B3/B82); Aharonov–Bohm effect and Feynman's vision (1959; B2/B1).

**1959–1988.** Landauer bound (1961; B74); Anderson impurity (B77) and Newns chemisorption (B76) models; Keldysh nonequilibrium formalism (1965; B68); Landauer's 1D lattice paper (1970; B4); Gutzwiller trace formula (1971; B75); Aviram–Ratner molecular rectifier (1974; B26); Fisher–Lee relation (1981; B59); STM invention (1982; B18); Dorokhov scaling (B70); Büttiker multiprobe formula (1983–1986; B5/B6); Stone UCF theory (1985; B8); Webb AB experiment (1985; B7); Averin–Likharev Coulomb theory (1986; B65); AFM invention (1986; B19); Nobel Physics to Binnig & Rohrer (1986; B60); Fulton–Dolan single-electron charging (1987; B10); van Wees and Wharam QPC quantization (1988; B11/B12); Lévy persistent currents (1988; B9 — published 1990); Reed zero-dimensional states (1988; B13).

**1988–present.** Eigler atomic manipulation (1990; B20); Iijima nanotubes (1991; B22); Averin–Likharev single-electronics review (1991; B66); Marcus chaotic transport (1992; B14); Jalabert RMT (1992; B15); Meir–Wingreen interacting Landauer (1992; B69); Crommie quantum corrals (1993; B21); Murray/Bawendi dot synthesis (1993; B32); Beenakker–Rejaei DMPK (1993; B72); Kouwenhoven few-electron dots (1997; B16); Tans nanotube wires/transistor (1997–1998; B23/B24); Reed molecular junction (1997; B27); Likharev review (1999; B67); Goldhaber-Gordon Kondo dot (1998; B17); Postma room-temperature nanotube SET (2001; B25); Nitzan–Ratner molecular-transport review (2003; B54); Grier tweezers (2003; B38); Rothemund DNA origami (2006; B29); Maier *Plasmonics* (2007; B44); Kippenberg–Vahala optomechanics (2008; B37); Nobel Chemistry 2023 to Ekimov, Brus, Bawendi (B61); George ALD review (2010; B43); Seifert stochastic thermodynamics (2012; B40); Scheer molecular-electronics review (2013; B56); Koski single-electron-box experiment (2013; B41); Crooks/Jarzynski fluctuation theorems (1999/1997; B83/B84); active frontiers per Part 12 (non-Abelian transport, many-body scars, quantum plasmonics, nanoscale thermodynamics — Level C/D).

## 13.7 Key scientists and institutions

### 13.7.1 Foundational theorists and experimentalists (selected)

| Scientist | Contribution | Key |
|-----------|--------------|-----|
| R. Landauer | Transmission resistance; Landauer bound | B3, B4, B74 |
| M. Büttiker | Multiprobe conductance; voltage probes | B5, B6 |
| Y. Imry | Canonical mesoscopic textbook | B45 |
| S. Datta; Y. V. Nazarov & Ya. M. Blanter | NEGF formalism; modern transport texts | B46, B47 |
| C. W. J. Beenakker | QPC theory; RMT of transport | B48, B49 |
| R. A. Webb; S. Washburn | AB experiments; UCF theory | B7, B8, B58 |
| T. A. Fulton; G. J. Dolan | Single-electron charging | B10 |
| D. V. Averin; K. K. Likharev | Orthodox theory; single electronics | B65–B67 |
| B. J. van Wees; D. A. Wharam | QPC conductance quantization | B11, B12 |
| L. P. Kouwenhoven | Few-electron dot spectroscopy | B16 |
| D. Goldhaber-Gordon; C. M. Marcus | Kondo dot; chaotic transport | B17, B14 |
| R. A. Jalabert; A. D. Stone; Y. Alhassid | RMT of dot spectra | B15 |
| S. J. Tans; C. Dekker | Nanotube quantum wires and devices | B23–B25 |
| M. A. Reed | Zero-dimensional states; molecular junctions | B13, B27 |
| A. Aviram; M. A. Ratner | Molecular-rectifier concept | B26 |
| J. J. Kasianowicz; H. Bayley | Protein-nanopore sensing | B28 |
| P. W. K. Rothemund; N. C. Seeman | DNA origami / structural DNA nanotech | B29, B30 |
| L. E. Brus; M. G. Bawendi; A. P. Alivisatos | Colloidal quantum dots | B31–B34 |
| A. N. Cleland; M. L. Roukes | NEMS resonators and electrometry | B35, B36 |
| T. J. Kippenberg; K. J. Vahala | Cavity optomechanics | B37 |
| D. G. Grier | Optical tweezers | B38 |
| C. Bustamante; U. Seifert; J. V. Koski & J. P. Pekola | Single-molecule thermodynamics; fluctuation theorems | B39–B41 |
| E. Scheer; A. Nitzan; M. A. Ratner | Molecular-electronics reviews/theory | B54–B56 |
| M. C. Gutzwiller; P. W. Anderson; L. V. Keldysh; Y. Meir & N. S. Wingreen | Trace formula; impurity model; nonequilibrium formalism; interacting Landauer | B75, B77, B68, B69 |
| D. J. BenDaniel; C. B. Duke | Interface matching | B78 |

### 13.7.2 Nobel-level instruments and techniques

| Year | Prize | Relevance | Key |
|------|-------|-----------|-----|
| 1986 Physics | Binnig & Rohrer — STM | Atomic-resolution imaging foundation | B60 |
| 2010 Physics | Novoselov & Geim — graphene | 2D-material platform (boundary) | — |
| 2022 Physics | Aspect, Clauser, Zeilinger — entanglement | Quantum-information boundary (D24) | — |
| 2023 Chemistry | Ekimov, Brus, Bawendi — quantum dots | Nanocrystal synthesis (materials complement) | B61 |

*(Rows marked "—" are boundary references outside the B-key list; named for context only, no D30 citation weight.)*

### 13.7.3 Landmark laboratories and facilities

| Institution | Role | Level |
|-------------|------|-------|
| IBM Zurich (Binnig, Rohrer, Eigler) | STM/AFM; atomic manipulation | A [D30-B18–B20] |
| Bell Labs (Washburn group) | UCF and mesoscopic-transport experiments | B [D30-B7, B8] |
| TU Delft (van Wees, Kouwenhoven, Dekker) | QPC quantization; few-electron dots; nanotubes | A [D30-B11, B16, B23–B25] |
| Harvard (Marcus; Golovchenko) | Chaotic-dot transport; nanopore physics | A [D30-B14] |
| Caltech (Roukes group) | NEMS fabrication and electrometry | A [D30-B35, B36] |
| Lucent/Bell Labs (Reed group) | Zero-dimensional states; molecular junctions | A [D30-B13, B27] |
| University of Groningen (Dekker) | Nanotube quantum wires and SETs | A [D30-B23–B25] |
| Aalto Low-Temperature Lab (Pekola) | Single-electron-box fluctuation thermodynamics | A [D30-B41] |
| MPI Stuttgart / Basel (Scheer) | Single-molecule junction spectroscopy | A [D30-B56] |
| UC Berkeley (Bustamante, Alivisatos) | Single-molecule thermodynamics; nanocrystal chemistry | A [D30-B39, B33] |
| University of Oxford (Imry) | Mesoscopic theory canon | A [D30-B45] |

## 13.8 Landmark experiments and datasets

| Experiment | Result | Key |
|-----------|--------|-----|
| Webb et al. 1985 rings | h/e Aharonov–Bohm oscillations | B7 |
| van Wees / Wharam 1988 QPCs | `G = N·2e²/h` plateaus | B11, B12 |
| Lévy et al. 1990 Cu rings | Persistent currents | B9 |
| Marcus et al. 1992 stadium dot | Chaotic-scattering magnetoconductance | B14 |
| Fulton & Dolan 1987 | Single-electron charging oscillations | B10 |
| Reed et al. 1988 | Zero-dimensional discrete states | B13 |
| Kouwenhoven et al. 1997 | Few-electron addition spectra | B16 |
| Goldhaber-Gordon et al. 1998 | Kondo resonance in SET | B17 |
| Postma et al. 2001 | Room-temperature nanotube Coulomb blockade | B25 |
| Binnig & Rohrer 1982 | Atomic-resolution STM | B18 |
| Binning, Quate & Gerber 1986 | AFM invention | B19 |
| Eigler & Schweizer 1990 | Single-atom positioning | B20 |
| Crommie, Lutz & Eigler 1993 | Quantum corrals | B21 |
| Iijima 1991 | Carbon nanotubes | B22 |
| Tans et al. 1997/1998 | Nanotube quantum wires; transistor | B23, B24 |
| Reed et al. 1997 | First molecular-junction conductance | B27 |
| Kasianowicz et al. 1996 | Protein-nanopore sensing | B28 |
| Rothemund 2006 | DNA origami | B29 |
| Cleland & Roukes 1996/1998 | NEMS fabrication; nanomechanical electrometer | B35, B36 |
| Kippenberg & Vahala 2008 | Cavity optomechanics | B37 |
| Koski et al. 2013 | Entropy production in single-electron box | B41 |

*(Dataset-scale repositories — KWANT examples, NIST CODATA tables, arXiv preprint trail — are catalogued in §13.10; no fabricated dataset identifiers are introduced.)*

## 13.9 Cross-domain reference map

This table operationalizes `plan/RECONNAISSANCE.md` §6 for citation routing. **Correction note:** Inst-08 §11.5 labeled the chaos/nonlinear-dynamics boundary "D29"; per the ratified blueprint, D29 is Superconductivity & Superfluidity and formal chaos theory is **D49** — this archive corrects the label (the §11.6 boundary-map intent is unchanged). An erratum note is carried in the continuity record.

| Topic | Authoritative home | D30's role |
|-------|-------------------|------------|
| Band structure, Fermi surface, bulk phonons | D27 | Input via effective-mass approximation |
| Many-body theory, bulk localization scaling | D26 | Mesoscopic manifestations only (finite-sample WL, UCF) |
| Quantum information, qubit algorithms, error correction | D24 | Physical qubit implementations, noise budgets |
| Foundations of quantum theory | D25 | Interpretive boundary only |
| Thermodynamics, statistical mechanics | D06/D07 | Fluctuation theorems *applied* to nanoscale systems |
| Electromagnetism / classical optics | D11/D14 | Input to plasmonics, near-field optics |
| Modern & quantum optics | D15 | Boundary: cavity QED, squeezing formalism |
| AMO experimental methods | D44 | Single-molecule optical methods' instrument side |
| Biophysics, protein/DNA function | D38 | Force spectroscopy and fluctuation theorems only |
| Nanofabrication process engineering | D43 | Physical limits of lithography/self-assembly |
| Numerical methods (DFT, MD, general solvers) | D42 | Transport-specific tools (KWANT-style) only |
| Formal chaos theory, KAM, attractors | D49 | Quantum-chaos *signatures* in nanostructures |
| Superconductivity fundamentals (BCS, phases) | D29 | Hybrid N/S mesoscopic transport |
| Measurement science, metrology | D04/D41 | Uncertainty practice at the boundary |
| Dimensional analysis | D04 | Length-scale hierarchy methods |
| Applied physics / engineering | D43 | Downstream applications of D30 devices |

## 13.10 Recommended texts and data resources

**Core textbooks** (all keyed): Imry *Introduction to Mesoscopic Physics* (B45); Datta *Electronic Transport in Mesoscopic Systems*, 2nd ed. (B46); Nazarov & Blanter *Quantum Transport* (B47); Beenakker & van Houten *Quantum Transport in Semiconductor Nanostructures* (B48); Heinzel *Mesoscopic Electronics* (B50); Tinkham *Introduction to Superconductivity* (B51, boundary); Kittel *Introduction to Solid State Physics* (B52, boundary); Sze & Ng *Physics of Semiconductor Devices* (B53, boundary); Maier *Plasmonics* (B44).

**Reviews and archival resources:** Beenakker RMT review (B49); Webb & Washburn UCF review (B58); Nitzan–Ratner (B54); Galperin–Ratner–Nitzan (B55); Scheer (B56); Seifert (B40); Bustamante–Liphardt–Ritort (B39); Grier (B38); Kippenberg–Vahala (B37); Efros–Rosen (B34); Alivisatos (B33); George–Yoon–Dameron ALD (B43); Xia–Whitesides (B42); Likharev (B67); Averin–Likharev (B66).

**Software/data resources:** KWANT documentation and example notebooks (non-keyed resource; Part 4 §4.5); NIST CODATA 2022 database (B62); IOPscience/APS archives (B63); arXiv cond-mat (B64); NobelPrize.org records (B60/B61). Repository datasets are referenced at the experiment level of §13.8 rather than by fabricated accession numbers.

**Figure D30-15 — Reference and evidence architecture of PHYS-D30.** Schematic diagram of the treatise's knowledge pipeline. Left column: primary sources (experimental/theoretical papers, textbooks, archival records) feeding `plan/BIBLIOGRAPHY.md` keys B01–B84 in four tiers (Tier 1 primary B01–B44 + theoretical addendum; Tier 2 textbooks B45–B59; Tier 3 reviews/institutional B60–B64; gap-fill addendum B65–B84). Center: the 15-part treatise spine (Parts 1–12 prose; Parts 13–15 archive/synthesis/bibliography). Right column: outputs — equation index, glossary, symbol index, constants tables, boundary map, consolidated bibliography — each tagged with evidence levels A–E (Level A at the base for laws/constants; Level D at the frontier for speculative claims). Arrows indicate citation flow `[D30-Bnn]` and the audit gate (S4) positioned after Part 15 (Level B for the architecture; the diagram is a retrieval map, not a claim of completeness).

---
# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

Part 14 steps back from coverage to judgment. Parts 1–12 documented what nanophysics *is*; Part 13 archived *where everything lives*; Part 14 asks the harder question: *what has this discipline actually established, what is its deepest structure, and where is it going?* The judgments below are interpretive — Level B for well-supported characterizations, Level C where the assessment itself is contested — and they synthesize the evidence tags accumulated across nine installments rather than introducing new claims.

## 14.1 Intellectual assessment

### 14.1.1 What nanophysics and mesoscopic physics has established most firmly

Three bodies of knowledge stand as firmly established as anything in contemporary physics. First, **phase-coherent transport**: the Landauer–Büttiker framework — conductance as a sum over transmission eigenvalues, `G = (2e²/h)ΣT_n` — is an exact consequence of quantum mechanics for noninteracting coherent conductors, verified to parts-per-million precision in quantum Hall devices and confirmed phenomenologically across metallic, semiconducting, and molecular systems (Level A; [D30-B5, D30-B6, D30-B45–D30-B47]). Conductance quantization in units of `2e²/h` (1988, van Wees and Wharam, B11/B12) and Aharonov–Bohm oscillations (1985, Webb et al., B7) are experimental facts of the same rank as the quantum Hall effect. Second, **charge discreteness and Coulomb blockade**: single-electron charging (Fulton–Dolan 1987, B10), the orthodox theory of tunneling rates (B65/B66), and the addition spectra of artificial atoms (Kouwenhoven 1997, B16) are established physics with quantitative predictive power — the constant-interaction model predicts peak positions to within level-spacing corrections that are themselves calculable. Third, **the mesoscopic length-scale hierarchy**: classification by `λ_F`, `l_e`, `L_φ`, `L_T`, `E_Th` is a Level A organizing principle — every device in the treatise is diagnosed by exactly these comparisons (Part 1 WE-1), and the framework has never produced a qualitative surprise in forty years. The discipline's firmest achievement is therefore not any single phenomenon but a *method*: the reduction of complex nanoscale transport to the scattering matrix and its measurable consequences.

### 14.1.2 The power and limits of scattering and Landauer frameworks

The scattering framework's power is its economy: one unitary `S`-matrix encodes conductance, noise, thermopower, and (via Fisher–Lee) the full density of states, and its extensions — NEGF for interactions (B68/B69), master equations for Coulomb blockade (B65), random-matrix ensembles for chaos (B49) — have absorbed every major complication except one: **strong correlations in finite disordered systems**. The framework's limits are equally clear from Parts 4–7. It assumes noninteracting or mean-field electrons; it treats dephasing as a boundary condition rather than deriving it; it cannot, by construction, describe localization physics that requires the full interacting problem (Level B; [D30-B45, D30-B47]). The persistent-current anomaly — measured magnitudes exceeding noninteracting predictions by factors of ~10 (Level B; Part 7 §7.2.4) — is the canonical example of where the framework's clean answers meet experimental reality and require interaction physics from D26 (Level C for resolution). The honest assessment: Landauer theory is *exact where it applies* and *incomplete precisely where the most interesting physics lives* — in Kondo correlations, fractionalization, and many-body localization, all flagged Level C in Part 12.

### 14.1.3 What remains model-dependent or experimentally unresolved

Three classes of claims remain model-dependent. (i) **Microscopic decoherence**: every `T_2` in the treatise is measured, not predicted; the mapping from materials parameters (isotopic purity, dielectric loss, interface roughness) to dephasing rates is empirical (Level C; Part 12 §12.1.1). (ii) **Molecular-contact physics**: conductance histograms span decades because contact geometry is uncontrolled; the Newns–Anderson and related models fit individual junctions but do not predict ensemble properties (Level C; Part 12 §12.3.1). (iii) **Frontier claims**: non-Abelian statistics in hybrid nanowires, macroscopic quantum coherence in mechanical resonators, and room-temperature quantum plasmonics are all Level C/D — plausible, actively contested, and explicitly flagged as such throughout Parts 10 and 12. The discipline's epistemic hygiene — separating Level A transport from Level C frontier claims — is itself one of its achievements; the risk is that frontier claims calcify into textbook "facts" before the audit of experiment catches up (Level B; interpretive).

## 14.2 Conceptual structure

### 14.2.1 Coherence, discreteness, and geometry as organizing principles

Strip away the phenomena and nanophysics has exactly three organizing principles. **Coherence** (`L ≲ L_φ`) makes amplitudes — not probabilities — the fundamental objects; interference, weak localization, Aharonov–Bohm phases, and persistent currents are all facets of one fact: the electron's phase survives the device. **Discreteness** (`level spacing ≳ k_BT, Γ` or `E_C ≳ k_BT`) makes spectra and charge states countable; conductance steps, Coulomb peaks, addition spectra, and single-photon emission are all facets of countable quantum structure. **Geometry** (`shape, dimensionality, boundaries`) selects which of the ~10⁵ available quantum states participate; QPC plateaus, dot shell structure, chaotic-dot spectra, and plasmonic resonances are all geometry selecting from the same Hilbert space (Level A/B; synthesis of Parts 3–7). Every phenomenon in the treatise is a point in this three-dimensional space: coherence says *interfere*, discreteness says *count*, geometry says *which*. The mesoscopic regime is precisely where all three are simultaneously nontrivial — too big for atomic isolation, too small for statistical averaging.

### 14.2.2 The mesoscopic regime as a bridge between quantum and statistical physics

The deepest structural fact about the domain is that it occupies the *only* regime where quantum mechanics and statistical mechanics must be used simultaneously and honestly. A quantum dot with `N ~ 10–100` electrons is too large for exact diagonalization yet too small for the thermodynamic limit; it requires the full machinery of statistical physics — ensembles, master equations, fluctuation theorems — applied to a *quantum* system with a *discrete* spectrum (Level A; framework [D30-B45, D30-B47]). This is why mesoscopic physics generated so many cross-fertilizations: random-matrix theory entered from nuclear physics (B49), fluctuation theorems from stochastic thermodynamics (B83/B84), field-theory methods from condensed matter (B77), and quantum-information concepts from computing (boundary D24). The regime is a *bridge* in the precise sense that its phenomena cannot be cleanly assigned to either parent discipline — conductance quantization is quantum mechanics with a statistical average over channels; Coulomb blockade is statistical mechanics with a quantum charging energy; UCF is quantum interference with a statistical distribution (Level B; synthesis).

### 14.2.3 Interactions, disorder, and measurement as central complications

Three complications recur across every subfield and constitute the discipline's unsolved core. **Interactions**: the Landauer framework handles them via mean-field or perturbation theory; the Kondo effect (B17) is the canonical success — a genuinely many-body phenomenon reduced to a resonance — but non-equilibrium and multi-orbital correlated regimes remain Level C (Part 12 §12.2.2). **Disorder**: impurity scattering enables the entire diffusive regime yet resists first-principles prediction; localization, interaction-driven metal–insulator transitions, and the statistics of disordered spectra are Level C (Part 12 §12.1.2). **Measurement**: every mesoscopic observable is extracted through a noisy, bandwidth-limited, backaction-perturbed apparatus; the uncertainty is not a technicality but part of the physics — quantum nondemolition limits, measurement-induced dephasing, and the uncertainty principle itself bound what can be known (Level B; Part 8). These three complications are not independent: interactions modify disorder (screening, localization), disorder modifies interactions (Kondo in disordered leads), and measurement perturbs both (backaction dephasing). The treatise's most honest statement is that nanophysics is the study of quantum transport *as actually measured* — which means the measurement apparatus is part of the system (Level B; interpretive).

## 14.3 Historical and future arc

### 14.3.1 From Feynman's vision to single-molecule and quantum-device physics

The arc is compressed into fifty years. Feynman's 1959 lecture (B1) posed the question — "what would the laws of physics be at the bottom?" — before the tools existed. Landauer's 1957/1970 transmission papers (B3/B4) supplied the conceptual answer decades before the experiments could test it. The 1980s brought the instruments: STM/AFM (B18/B19, Nobel 1986 B60), single-electron charging (B10), QPC quantization (B11/B12), persistent currents (B9). The 1990s brought the control: few-electron dots (B16), Kondo physics (B17), molecular junctions (B27), nanotubes (B23–B25), DNA origami (B29), NEMS (B35/B36). The 2000s–2010s brought the synthesis: quantum chaos in dots (B14/B15), cavity optomechanics (B37), single-molecule thermodynamics (B39/B40/B41), quantum plasmonics (B44). The 2020s bring the quantum frontier: topological transport, many-body scars, nanoscale information engines — all Level C/D (Part 12). The pattern is consistent: each decade's instruments opened a new decade's phenomena, and the discipline's progress has been *instrument-driven* rather than theory-driven — a fact with implications for §14.3.3.

### 14.3.2 Likely directions

Four directions are probable continuations of established trajectories. **Quantum sensing**: NV centers, quantum-dot charge sensors, and nanomechanical resonators are already at or near the standard quantum limit; practical quantum-limited sensing at room temperature is the stated frontier (Level B; Part 10 §10.5, Part 12 §12.4.2). **Molecular electronics**: the physics is established (B27, B54–B56); the unsolved problem is reproducibility — deterministic contacts would transform the field from proof-of-concept to technology (Level C; Part 12 §12.3.1). **Nanoscale thermodynamics**: the Landauer bound is verified within 10–100× (B74, B83/B84); approaching it requires minimal-dissipation protocols that are theoretically understood but experimentally hard (Level B/C; Part 12 §12.6.1). **Hybrid quantum systems**: coupling nanomechanical, spin, photonic, and superconducting degrees of freedom offers a route to transduction and networking, but the coupling strengths `g > κ,γ` remain out of reach for most devices (Level C; Part 12 §12.4.3). The common thread: each direction is an *engineering* problem built on *established* physics — the risk is not conceptual but practical (scalability, reproducibility, decoherence).

### 14.3.3 Risks: reproducibility, scalability, decoherence, and materials variability

Four risks temper the optimism. **Reproducibility**: molecular-junction conductance spans 1–2 decades sample-to-sample; quantum-dot valley splittings vary ~10×; these are materials problems masquerading as physics problems (Level B; Part 12 §12.2.3, §12.3.1). **Scalability**: quantum-dot qubits require nm-precision fabrication and isotopic purification; no known technique achieves atomic precision, room temperature, ambient conditions, high throughput, and positional control simultaneously (Level B; Part 12 §12.7.3). **Decoherence**: every solid-state qubit and sensor is limited by `1/f` noise, two-level fluctuators, and phonons; predictive theory for `T_2` from first principles does not exist (Level C; Part 12 §12.1.1). **Materials variability**: interfaces — the very thing that makes nanostructures work — are the least controllable element; a single atomic step at a heterojunction changes valley splitting by an order of magnitude (Level B). The discipline's deepest risk is that its frontier claims (Level C/D in Part 12) will be resolved by *engineering* rather than *physics* — the phenomena are real, but the devices that would exploit them may never be manufacturable at scale (Level B; interpretive).

---
# PART 15 — RESEARCH BIBLIOGRAPHY & SOURCE ARCHIVE

Part 15 consolidates the treatise's sources into a single auditable archive. The bibliography is not a reading list but a *claim-resolution layer*: every `[D30-Bnn]` key used in Parts 1–14 resolves to an entry in `plan/BIBLIOGRAPHY.md`, and every entry is a real, verifiable work. The four-tier structure mirrors the epistemic structure of the treatise itself — primary experiments and theory at the base, textbooks in the middle, reviews and archival resources above, and a gap-fill addendum at the frontier.

## 15.1 Bibliography organization

### 15.1.1 Primary experimental papers (Tier 1, B01–B44)

The original experimental and theoretical papers anchoring Level A claims: Feynman's vision (B1), Aharonov–Bohm (B2), Landauer's transmission papers (B3/B4), Büttiker's multiprobe formula (B5/B6), Webb's AB experiment (B7), Stone's UCF theory (B8), Lévy's persistent currents (B9), Fulton–Dolan charging (B10), van Wees/Wharam quantization (B11/B12), Reed's dot (B13), Marcus chaos (B14), Jalabert RMT (B15), Kouwenhoven spectroscopy (B16), Goldhaber-Gordon Kondo (B17), Binnig–Rohrer STM (B18), AFM (B19), Eigler manipulation (B20), Crommie corrals (B21), Iijima nanotubes (B22), Tans wires/transistors (B23/B24), Postma SET (B25), Aviram–Ratner rectifier (B26), Reed molecular junction (B27), Kasianowicz nanopore (B28), Rothemund origami (B29), Seeman lattices (B30), Brus/Murray/Bawendi dots (B31–B33), Efros–Rosen (B34), Cleland–Roukes NEMS (B35/B36), Kippenberg–Vahala optomechanics (B37), Grier tweezers (B38), Bustamante thermodynamics (B39), Seifert review (B40), Koski experiment (B41), Xia–Whitesides lithography (B42), George ALD (B43), Maier plasmonics (B44). These are cited for historical claims, original experimental results, and foundational theory.

### 15.1.2 Foundational theoretical papers (B59, B65–B84)

Theoretical primaries include Fisher–Lee (B59), Averin–Likharev orthodox theory and reviews (B65–B67), Keldysh formalism (B68), Meir–Wingreen interacting Landauer (B69), Dorokhov/Mello–Pereyra–Kumar DMPK (B70–B72), Kramers escape rate (B73), Landauer bound (B74), Gutzwiller trace formula (B75), Newns chemisorption model (B76), Anderson impurity model (B77), BenDaniel–Duke interface conditions (B78), Onsager reciprocity (B79), Gamow/Fowler–Nordheim tunneling (B80/B81), Kubo linear response (B82), Crooks and Jarzynski fluctuation theorems (B83/B84). These are cited for the theoretical machinery of Parts 4–5.

### 15.1.3 Authoritative textbooks and reviews (Tier 2, B45–B58)

Imry (B45), Datta (B46), Nazarov–Blanter (B47), Beenakker–van Houten (B48), Beenakker RMT review (B49), Heinzel (B50), Tinkham (B51, boundary), Kittel (B52, boundary), Sze (B53, boundary), Nitzan–Ratner (B54), Galperin–Ratner–Nitzan (B55), Scheer (B56), Ensslin–Schuster (B57), Webb–Washburn UCF review (B58). Cited for established theory, pedagogical derivations, and comprehensive reviews.

### 15.1.4 Historical sources and archival material (Tier 3, B60–B64)

Nobel Prize records (B60 Physics 1986 STM; B61 Chemistry 2023 quantum dots), CODATA 2022 (B62), journal archives (B63), arXiv cond-mat (B64). Cited for constants, verification, and the preprint trail.

### 15.1.5 Gap-fill addendum (B65–B84)

Entries B65–B84 were added during Stage-4 gap resolution to close specific holes identified in the reconnaissance: orthodox-theory primaries (B65–B67), nonequilibrium formalism (B68–B69), DMPK equation (B70–B72), escape-rate theory (B73), Landauer bound (B74), trace formula (B75), molecular-junction models (B76–B77), interface conditions (B78), reciprocity (B79), tunneling history (B80–B81), linear response (B82), fluctuation theorems (B83–B84). All are real, verifiable works; no fabricated citations were introduced at any stage. `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` records the resolution ledger.

## 15.2 Citation and evidence practice

### 15.2.1 Source-class and epistemic-level tagging conventions

Every important claim carries both an evidence level (A–E) and a source class per STANDARDS_ADDENDUM §S2. The conventions established across the series:

- **Level A** — established law, exact solution, or CODATA constant; cited to primary theory or metrology source.
- **Level B** — textbook result, well-supported model, representative device parameter, or treatise-internal synthesis; cited to textbook/review or flagged as synthesis.
- **Level C** — contested, early-stage, or model-dependent result; cited to recent primary literature with explicit uncertainty.
- **Level D** — speculative or long-term goal; cited to frontier literature with explicit "unconfirmed" status.
- **Level E** — conjecture without current experimental support; used only where the treatise explicitly frames the claim as open.

Source classes: `src: [D30-Bnn]` for bibliography keys; `src: CODATA 2022` for constants; `src: treatise-internal` for synthesis judgments; `src: RECONNAISSANCE.md §6` for boundary rulings.

### 15.2.2 Avoiding fabricated or unverifiable references

Three rules govern the bibliography. (i) **Every key resolves**: a `[D30-Bnn]` citation must map to a real entry in `plan/BIBLIOGRAPHY.md`; the audit stage will verify this mechanically. (ii) **No invented DOIs**: where a DOI is not confidently known, the entry uses journal/volume/pages as the identifier — the plan file's usage note states this explicitly. (iii) **Archival pointers are labeled**: Nobel records (B60/B61), CODATA (B62), journal archives (B63), and arXiv (B64) are archival pointers, not fabricated citations; they are cited as such. Where a needed source could not be verified within the research cutoff, the gap is recorded in the continuity record rather than filled with a plausible-sounding reference — this is the discipline's defense against hallucinated bibliography entries.

### 15.2.3 Updating the bibliography at each treatise revision

The bibliography is versioned with the treatise. Any revision that introduces a new claim must either resolve it to an existing key or add a new key to `plan/BIBLIOGRAPHY.md` with full bibliographic detail; the `references` field in `00_metadata.json` records the key count. The gap-fill addendum (B65–B84) demonstrates the protocol: gaps were identified in continuity records, resolved with verified sources, and logged in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`. Future revisions should follow the same pattern — flag in continuity record, resolve with verified source, update metadata, and never silently edit audited content without a dated correction note (STANDARDS_ADDENDUM §S4).

## Consolidated bibliography index B01–B84

The full formal bibliography with complete bibliographic detail resides in `plan/BIBLIOGRAPHY.md` (the authoritative source); the consolidated index below groups the 84 keys by topic for quick lookup. All entries are real, verifiable works; citations are `[D30-Bnn]`.

- **Vision/foundations:** B01 Feynman 1959; B02 Aharonov–Bohm 1959.
- **Transport theory:** B03–B06 Landauer/Büttiker (1957–1986); B59 Fisher–Lee 1981.
- **Interference experiments:** B07 Webb AB 1985; B08 Stone UCF 1985; B09 Lévy persistent currents 1990; B58 Webb–Washburn UCF review 1988.
- **Single-electron physics:** B10 Fulton–Dolan 1987; B65–B67 Averin–Likharev theory; B74 Landauer bound 1961; B83–B84 Crooks/Jarzynski fluctuation theorems.
- **Conductance quantization:** B11 van Wees 1988; B12 Wharam 1988.
- **Quantum dots:** B13 Reed 1988; B14 Marcus chaos 1992; B15 Jalabert RMT 1992; B16 Kouwenhoven 1997; B17 Kondo 1998; B31–B34 Brus/Murray/Alivisatos/Efros–Rosen nanocrystal theory; B61 Nobel 2023.
- **Scanning probes:** B18 STM 1982; B19 AFM 1986; B20 Eigler 1990; B21 corrals 1993; B60 Nobel 1986.
- **Low-dimensional nanostructures:** B22 Iijima nanotubes 1991; B23–B25 Tans/Postma nanotube wires and SETs.
- **Molecular electronics:** B26 Aviram–Ratner 1974; B27 Reed junction 1997; B54–B56 Nitzan–Ratner/Galperin/Scheer reviews; B76–B77 Newns/Anderson models.
- **Single-molecule science:** B28 Kasianowicz nanopore 1996; B29 Rothemund origami 2006; B30 Seeman lattices 1982; B38 Grier tweezers 2003; B39 Bustamante thermodynamics 2005.
- **Nanomechanics/optomechanics:** B35–B36 Cleland–Roukes NEMS; B37 Kippenberg–Vahala 2008.
- **Thermodynamics/fluctuation experiments:** B40 Seifert 2012; B41 Koski 2013.
- **Fabrication:** B42 Xia–Whitesides 1998; B43 George ALD 2010.
- **Plasmonics:** B44 Maier 2007.
- **Textbooks:** B45 Imry; B46 Datta; B47 Nazarov–Blanter; B48 Beenakker–van Houten; B49 Beenakker RMT; B50 Heinzel; B51 Tinkham; B52 Kittel; B53 Sze (B51–B53 boundary).
- **Nonequilibrium/disorder theory:** B68 Keldysh 1965; B69 Meir–Wingreen 1992; B70–B72 Dorokhov/DMPK/Beenakker–Rejaei; B73 Kramers 1940; B75 Gutzwiller 1971; B78 BenDaniel–Duke 1966; B79 Onsager 1931; B80–B81 Gamow/Fowler–Nordheim tunneling; B82 Kubo 1957.
- **Institutional/archival:** B57 Ensslin–Schuster 1995; B62 CODATA 2022; B63 journal archives; B64 arXiv cond-mat.

---
## SESSION CONTINUITY RECORD

```
INSTALLMENT:     PHYS-D30-Inst-09 (FINAL — Parts 13–15)
VERSION:         1.6
STATUS:          TREATISE PROSE COMPLETE — 15/15 parts covered across
                 Installments 01–09. Independent audit is the next task
                 per STANDARDS_ADDENDUM §S4 (standards/AUDIT_PROMPT.md →
                 audit/PHYS-D30_AUDIT.md).
COVERAGE:        Part 13 Reference & Technical Archive (§§13.1–13.10:
                 conventions + worked G_0 example; glossary ~100 terms in
                 3 sub-glossaries — consolidated from TOC's ~280
                 projected terms, deviation documented; equation index
                 ~60 equations in 4 families; symbol index ~50 symbols
                 in 1 grouped table; CODATA 2022 + derived quanta +
                 length-scale tables; historical timeline 1900–2026;
                 scientists/institutions/experiments tables;
                 cross-domain reference map with D49/D29 correction;
                 texts/data resources; Figure D30-15); Part 14 Critical
                 Scientific Synthesis (§§14.1–14.3: intellectual
                 assessment, conceptual structure, historical/future
                 arc); Part 15 Bibliography (§§15.1–15.2: 4-tier +
                 gap-fill organization, citation/evidence practice,
                 consolidated B01–B84 index).
WORKED EXAMPLES: §13.1 G_0 = 2e²/h = 7.748091729e-5 S from CODATA 2022
                 exact constants (Level A); §13.5.2 e²/2C_Σ ≈ 80 μeV
                 for C_Σ = 1 fF → blockade below ~1 K (Level B).
FIGURES:         D30-15 — Reference/evidence architecture diagram
                 (bibliography tiers → treatise spine → archive outputs
                 → audit gate). Part 13 otherwise tabular.
EVIDENCE LEVELS: A for CODATA constants and derived quanta (§13.5);
                 B for glossary/archive transcriptions and synthesis;
                 C/D preserved for all Part-12 frontier claims; Part 14
                 judgments Level B/C (interpretive).
CITATIONS USED:  B01–B84; no fabricated citations; all keys resolve to
                 plan/BIBLIOGRAPHY.md.
CARRIED FLAGS:   Part 3 depth deficit — flagged EIGHT times (Inst-03
                 through Inst-09); remains a scheduling decision —
                 RECOMMENDATION: the audit (S4) should decide whether
                 the deficit warrants an optional expansion installment
                 or acceptance at condensed depth; do not silently pad.
                 Inst-06/07/08 over-target documented (9,420/9,857/
                 ~7,000 vs ~7–8k/~3–4k briefs); this installment 8,911
                 vs ~5,250 TOC allocation — documented over-target. Kondo T_K
                 prefactor Level B; Luttinger-liquid/2CK Level C/D;
                 molecular-contact reproducibility Level C;
                 quantum-plasmonics <1nm Level C. NEW ERRATUM: Inst-08
                 §11.5 labeled chaos boundary "D29" — corrected to D49
                 here (D29 = Superconductivity per blueprint/RECON §6);
                 flagged for audit.
GLOSSARY NOTE:   TOC projected ~280 terms; archive delivers ~100 core
                 terms with parent entries covering variants —
                 documented deviation, not silent omission.
BIBLIOGRAPHY:    84 keys (B01–B84) indexed in Part 15; full detail in
                 plan/BIBLIOGRAPHY.md (not reprinted — avoids
                 duplication; D19 precedent); no fabricated DOIs;
                 archival pointers labeled.
ACTUAL WORDS:    This installment 8,911 (wc -w verified); cumulative
                 74,153 updated in 00_metadata.json.
EXACT NEXT TASK: Run standards/AUDIT_PROMPT.md as an independent review
                 pass on the complete treatise (all 9 installments);
                 produce audit/PHYS-D30_AUDIT.md with CRITICAL/MAJOR/
                 MODERATE/MINOR severity classifications per §S4;
                 apply corrections as new installments or errata files.
```
