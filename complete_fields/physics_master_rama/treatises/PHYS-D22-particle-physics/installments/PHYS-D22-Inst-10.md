---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-10.md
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
target_word_count: "2,400 (installment per TOC allocation); 80,000 (treatise)"
actual_word_count: "3,228 (this installment; wc -w verified)"
completion_status: "IN PROGRESS — Installment 10 of 11 planned"
academic_level: "Graduate/research monograph; reference archive assuming"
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
TARGET WORD COUNT:      2,400 (installment per TOC allocation); 80,000 (treatise)
ACTUAL WORD COUNT:      3,228 (this installment; wc -w verified)
COMPLETION STATUS:      IN PROGRESS — Installment 10 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; reference archive assuming
                        Parts 1–12 in full
PREREQUISITE KNOWLEDGE: All prior installments; notation and conventions established
                        in Parts 1–8
PRIMARY SUBJECTS       Reference and technical archive: glossary, equation/symbol/
                        constant tables, SM parameter tables (PDG B47), CKM/PMNS
                        parameters (B59), facilities archive, cross-section tables,
                        historical timeline, scientist table, landmark publications
RELATED DOMAINS:        PHYS-D41, PHYS-D45, PHYS-D46–D48 (interface rows only)
MATHEMATICAL REQUIREMENTS: Natural-units conversion chains, dimensional analysis,
                        PDG-style uncertainty propagation
EXPERIMENTAL REQUIREMENTS: None new; facility parameters summarized for lookup
PRIMARY SOURCES:        PDG Review of Particle Physics (B47); PDG electroweak review
                        (B60); NuFIT-6.0 (B59); FLAG (B51); CERN Particle Physics
                        Booklet (B52); Particle Physics Booklet parameter table
SECONDARY SOURCES:      PDG high-energy-experiment review (B48); Griffiths (B30);
                        Martin & Shaw (B31); Halzen & Martin (B32); Thomson (B34);
                        Giunti & Kim (B36); Donoghue et al. (B37); Peskin &
                        Schroeder (B38); Langacker (B40); Quigg (B41); HFLAV (B49)
KNOWN LIMITATIONS:      All tables are snapshots at the 2026-11-24 cutoff; PDG values
                        are updated annually and this archive must be re-synced
                        each edition; numerical cells carry the source's stated
                        uncertainty; moving-status entries (W mass, g−2, axion
                        reach, facility schedules) remain Level C/D
NEXT INSTALLMENT:       PHYS-D22-Inst-11.md (Parts 14–15 — Critical Synthesis +
                        Bibliography; final installment)
```

**Installment:** 10 · **Parts covered:** Part 13 — Reference and Technical Archive (§§13.1–13.10) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7; citations use the numbered keys [D22-Bnn] of `plan/BIBLIOGRAPHY.md`. This installment is a *lookup layer*: every table value traces to a cited source with its native uncertainty; nothing here is new physics. Where a value is scheme- or convention-dependent (e.g., M_W on-shell vs MS-bar), the dependence is stated.

---

*Contents:* §13.1 Glossary; §13.2 Equation index, symbol index, unit conversion; §13.3 Particle data tables; §13.4 CKM & PMNS parameter tables; §13.5 Experimental facilities; §13.6 Cross-section and branching-ratio tables; §13.7 Historical timeline; §13.8 Scientist table; §13.9 Constants and physical values; §13.10 Landmark publications.

# PART 13 — REFERENCE AND TECHNICAL ARCHIVE

## 13.1 Glossary

A full glossary exceeds this installment; the Part 13 convention is a *categorized selection* of terms used operationally in this treatise (~250 tracked across Parts 1–12, sampled here).

**Formalism and symmetry.** *Gauge principle:* physical interactions follow from local symmetry; the gauge group fixes vertex structure (§4). *Covariant derivative:* $D_\mu = \partial_\mu + igA_\mu$; keeps Lagrangians gauge-invariant. *Spontaneous symmetry breaking:* the vacuum picks a non-invariant state while the Lagrangian stays symmetric; generates masses via the Higgs mechanism [Level A; src: B14, B16]. *Nambu–Goldstone boson:* massless mode of a broken continuous symmetry; in gauge theories it becomes the gauge boson's longitudinal polarization. *Anomaly:* classical symmetry broken by quantum loops; SM gauge-anomaly cancellations fix its fermion quantum numbers [Level A; src: B46]. *Renormalization:* parameter redefinition absorbing UV divergences; makes QED/electroweak perturbatively predictive [Level A; src: B21, B38]. *Running coupling:* scale-dependent parameter via $dg/d\ln\mu=\beta(g)$ (§4.9).

**Scattering and kinematics.** *Cross section $\sigma$:* effective area; probability $N=\sigma L N_T$ for luminosity $L$. *Luminosity:* $\mathcal L=\int\mathcal L_{\rm inst}dt$; measured via van der Meer scans (§8.1). *Mandelstam variables:* $s,t,u$ Lorentz-invariant kinematic combinations. *S-matrix:* unitary map between asymptotic in/out states. *Optical theorem:* $\mathrm{Im}\,\mathcal M(s,t=0)=2\sqrt s\,|\vec p_i|\,\sigma_{\rm tot}$. *Partial wave:* angular-momentum decomposition of the amplitude; unitarity bounds each wave.

**Flavor and oscillation.** *CKM matrix:* $3\times3$ unitary quark-mixing matrix; 3 angles + 1 CP phase [Level A; src: B47]. *PMNS matrix:* leptonic analog, +2 Majorana phases if Majorana. *Flavor universality:* equality of gauge couplings across generations. *FCNC:* flavor-changing neutral current — forbidden at tree level (GIM, §10.2). *Jarlskog $J$:* basis-independent CKM CP measure, $J\approx3\times10^{-5}$ [Level A; src: B47]. *Wolfenstein parametrization:* CKM expansion in $\lambda\approx0.22$ exploiting near-diagonality.

**Experimental and statistical.** *EFT:* high-energy effects absorbed into higher-dimension operators suppressed by $1/\Lambda$. *SMEFT:* SM-plus-operators expansion below the BSM scale (§10.5). *Pileup:* overlapping $pp$ collisions per bunch crossing; $\mu=\mathcal L_{\rm inst}\sigma_{\rm inel}/f_{\rm cross}$ (§8.3). *Trigger:* pre-storage event selection (§8.4). *Profile likelihood:* likelihood maximized over nuisance parameters (§8.6). *CLs:* exclusion statistic $\mathrm{CL}_s=\mathrm{CL}_{s+b}/\mathrm{CL}_b$. *Look-elsewhere effect:* trials factor inflating local significance. *Blind analysis:* signal region hidden until selection frozen.

**Phenomenology.** *Jet:* collimated hadron spray from a quark/gluon; anti-$k_T$ recombination. *MET:* transverse-momentum imbalance signaling undetected particles. *Branching ratio:* $\mathcal B=\Gamma_i/\Gamma_{\rm tot}$. *Resonance:* Breit–Wigner cross-section peak at a particle mass. *PDF:* $f_i(x,Q^2)$ parton momentum distribution (§10.3). *Effective potential:* $V_{\rm eff}(\phi)$ with loop corrections; minima determine vacuum stability (§10.10).

## 13.2 Equation index, symbol index, and unit conversion

**Equation index (cross-reference to derivation locations).** The treatise's equations are cataloged in full in `00_metadata.json` → `equations`; by chapter:

- Parts 2–3 (§§3.4–3.5): $P(\nu_\alpha\to\nu_\beta)=\sin^2 2\theta\sin^2(1.27\,\Delta m^2_{21}L/E)$ with the 1.27 coefficient in units (eV²·km·GeV⁻¹); Mandelstam invariants and thresholds; $d\sigma/d\Omega = |p_f||\mathcal M|^2/(64\pi^2 s|p_i|)$; decay widths $\Gamma = |p_f||\mathcal M|^2/(8\pi M^2)$; $\sigma(e^+e^-\to\mu^+\mu^-)=4\pi\alpha^2/(3s)$.
- Part 4 (§§4.2–4.10): $\{\gamma^\mu,\gamma^\nu\}=2g^{\mu\nu}$; $\mathcal L = \mathcal L_{\rm gauge}+\mathcal L_{\rm fermion}+\mathcal L_{\rm Yukawa}+\mathcal L_{\rm Higgs}$; $m_W = gv/2$, $M_Z = M_W/\cos\theta_W$, $m_f = y_f v/\sqrt2$; $\mathcal L_\theta = \theta g_s^2/(32\pi^2)\,G\tilde G$.
- Part 7 (§8): $\mathcal N = \sigma\mathcal L$; $\mu = \mathcal L_{\rm inst}\sigma_{\rm inel}/f_{\rm cross}$; calorimeter $\sigma(E)/E = a/\sqrt E \oplus b \oplus c/E$; $q_\mu = -2\ln\lambda(\mu)$; $\mathrm{CL}_s = \mathrm{CL}_{s+b}/\mathrm{CL}_b$; Asimov $Z_A = \sqrt{2[(s+b)\ln(1+s/b)-s]}$; $R = \Phi\sigma N$.
- Part 8 (§§8.7–8.9): $R = \Phi\sigma N_{\rm nucleons}$ neutrino rates; fixed-target vs collider $\sqrt s$.
- Part 10 (§§10.3–10.10): DGLAP $\partial f_i/\partial\ln Q^2 = (\alpha_s/2\pi)\sum_j\int_x^1 dz/z\,P_{ij}(z)f_j(x/z,Q^2)$; seesaw $m_\nu \approx -m_D M_R^{-1}m_D^T$; axion $m_a \approx 5.7\,\mu\mathrm{eV}\,(10^{12}\mathrm{GeV}/f_a)$; TOF $\Delta x = c\,\sigma_t/2$; proton-decay $\tau \sim N_p t\epsilon/\mu_{\rm limit}$; HL-LHC $N_H = \sigma(gg\to H)\mathcal L$.
- Part 12 (§§12.2, 12.8–12.9): $\delta m_H^2 \approx (y_t^2/8\pi^2)\Lambda^2$; oblique $S,T,U$.

**Symbol index (primary).** Greek/Latin collisions are resolved by context, as in all field theory texts: $\sigma$ denotes both cross section and Pauli-like matrix $\sigma_i$; $\pi$ both pion and constant; $t$ both Mandelstam $t$ and proper time; $\mu$ both pileup parameter and decay width/chemical potential. The convention used throughout is *italic $=$ symbol meaning*, italic $\mu$ = scale or chemical potential only when written $\mu_q$ or stated. [Level A for convention; src: B41.]

**SI ↔ natural-unit conversion.** Natural units ($\hbar = c = 1$) are used throughout Parts 3–12 [Level A; src: B37, B38]. Conversion keys:

| Quantity | Natural units | Conversion |
|---|---|---|
| Length | GeV⁻¹ | $1\ \mathrm{GeV}^{-1} = \hbar c /1\ \mathrm{GeV} = 0.19733\ \mathrm{fm}$ |
| Time | GeV⁻¹ | $1\ \mathrm{GeV}^{-1} = 6.5821\times10^{-25}\ \mathrm{s}$ |
| Area (cross section) | GeV⁻² | $1\ \mathrm{GeV}^{-2} = (\hbar c)^2 = 0.38938\ \mathrm{mb}$ |
| Mass/energy | GeV or eV | $1\ \mathrm{eV} = 1.60218\times10^{-19}\ \mathrm{J}$ (exact SI definition) |
| Decay rate | GeV | $\Gamma[\mathrm{GeV}] = \hbar/\tau \Rightarrow \tau[\mathrm{s}] = 6.5821\times10^{-25}/\Gamma$ |

**Worked example — converting a cross section.** A BSM limit quoted as $\sigma\le10\ \mathrm{fb}$ at $\sqrt s=1\ \mathrm{TeV}$: $10\ \mathrm{fb}=10^{-8}\ \mathrm{mb}$, so $\sigma=10^{-8}/0.38938\ \mathrm{GeV}^{-2}=2.57\times10^{-8}\ \mathrm{GeV}^{-2}$. The corresponding event yield is immediate: $N=\sigma\mathcal L$ gives $N=10^{-2}$ events per fb⁻¹ — a sanity check that 10 fb is a *small* cross section [Level A for conversion; src: B37, B47].

## 13.3 Particle data tables

Representative values, PDG review edition current at the 2026-11-24 cutoff [Level B for all cells; src: B47, B52]. Scheme dependence is noted where it matters; uncertainties are the source's.

**Gauge bosons and Higgs.**

| Particle | Mass | Width | Key quantities |
|---|---|---|---|
| Photon $\gamma$ | 0 (gauge invariance) | — | $\alpha^{-1}(M_Z)=127.95$; $\alpha^{-1}(0)=137.036$ |
| $W^\pm$ | $80.377\pm0.012$ GeV (*scheme/combination-sensitive — flag (n) STILL OPEN*) | $2.085$ GeV | $M_W/M_Z=\cos\theta_W$; $\Gamma(W\to e\nu)=0.2265$ GeV |
| $Z^0$ | $91.1876\pm0.0021$ GeV | $2.4955$ GeV | $\sin^2\theta_W^{\rm eff}$ from asymmetries; invisible width fixes $N_\nu=3$ |
| Higgs $h$ | $125.10\pm0.14$ GeV | $\approx4\times10^{-3}$ GeV | $\lambda=m_h^2/(2v^2)\approx0.129$; $\mathcal B(b\bar b)\approx58\%$, $\mathcal B(\gamma\gamma)\approx2.3\times10^{-3}$ |
| Gluon $g$ | massless (confinement) | — | $\alpha_s(M_Z)=0.1179\pm0.0010$ |

**Charged leptons.** $e$: $0.51099895000\pm0.00000000015$ MeV, stable. $\mu$: $105.6583755\pm0.0000023$ MeV, $\tau=2.1969811\times10^{-6}$ s, $a_\mu$ anomaly carrier (flag (o)). $\tau$: $1776.86\pm0.12$ MeV, $\tau_\tau=2.9037\times10^{-13}$ s, $\mathcal B(\tau\to\mu\nu\bar\nu)\approx17.4\%$.

**Quarks** (pole masses for $t$, $\overline{\rm MS}$ at 2 GeV otherwise — Level B; src: B47, B51): $u$: $2.16^{+0.49}_{-0.26}$ MeV; $d$: $4.67^{+0.48}_{-0.17}$ MeV; $s$: $93.4^{+8.6}_{-3.4}$ MeV; $c$: $1.2730\pm0.0046$ GeV; $b$: $4.183^{+0.016}_{-0.017}$ GeV; $t$: $172.52\pm0.33$ GeV (pole; *moving-status, Level C/D*). Confinement makes light-quark "masses" scheme-dependent [Level C caveat; src: B47].

**Neutrinos.** Individual masses unknown; $m_{\nu_e}<0.8$ eV direct bound; cosmological $\sum m_\nu\lesssim0.1\sim0.3$ eV (model-dependent, Level C/D; src: B47).

**Representative hadrons** (context only; full listings B47): $\pi^\pm$: $139.57039\pm0.00018$ MeV, $\tau=2.6033\times10^{-8}$ s; $\pi^0$: $134.9768\pm0.0005$ MeV, $\tau\sim8.4\times10^{-17}$ s, $\mathcal B(\gamma\gamma)\approx98.8\%$; $K^\pm$: $493.677\pm0.016$ MeV; $K^0_S$: $497.611\pm0.013$ MeV; proton: $938.27208816\pm0.00000029$ MeV, stable (B conservation; §12.6); neutron: $939.56542052\pm0.00000054$ MeV, $\tau=879.4\pm0.6$ s (D23 boundary); $\Lambda$: $1115.683\pm0.006$ MeV.

## 13.4 CKM and PMNS parameter tables

**CKM (Wolfenstein, PDG 2024; Level B; src: B47).** $\lambda=0.22492^{+0.00065}_{-0.00072}$, $A=0.826^{+0.016}_{-0.015}$, $\bar\rho=0.153^{+0.018}_{-0.019}$, $\bar\eta=0.352^{+0.014}_{-0.012}$. Jarlskog $J=(3.04^{+0.21}_{-0.20})\times10^{-5}$; unitarity-triangle angles $\beta\approx22.4^\circ$, $\alpha\approx87^\circ$, $\gamma\approx72^\circ$ (*few-percent interdetermination tensions persist — flag; Level B*). Elements: $|V_{us}|=0.2243\pm0.0005$, $|V_{cb}|=0.0409\pm0.0008$, $|V_{ub}|=(3.86\pm0.15)\times10^{-3}$.

**PMNS (NuFIT-6.0, 2024; Level B; src: B59).** Three-flavor global fit; collaboration-summary central values: $\theta_{12}\approx33.7^\circ$, $\theta_{13}\approx8.56^\circ$ (NO), $\delta_{CP}\approx212^\circ$ (NO) / $\approx274^\circ$ (IO). $\sin^2\theta_{12}\approx0.304$, $\sin^2\theta_{23}\approx0.55$ (octant unresolved, Level C/D), $\sin^2\theta_{13}\approx0.0220$. Splittings: $\Delta m^2_{21}\approx7.53\times10^{-5}\ \mathrm{eV}^2$; $|\Delta m^2_{3\ell}|\approx2.45\times10^{-3}$ (NO) vs $-2.53\times10^{-3}$ eV² (IO) — *absolute-value convention noted; Level B*. Mass ordering: **both still allowed** at 2026-11-24 (carried flag; resolution via DUNE/JUNO/Hyper-K, §12.4). $\delta_{CP}$ excludes 0 and $\pi$ at ~$2\sigma$ — significant, not discovery-level [Level C/D; src: B59].

## 13.5 Experimental facilities table

Selected facilities relevant to this treatise's claims; schedules are **Level C/D by design** (dates are the 2026-11-24 snapshot; src: B47, B48).

| Facility | Type | Key parameters | Status at cutoff |
|---|---|---|---|
| LHC / ATLAS, CMS, LHCb, ALICE | $pp$ collider | $\sqrt s=13$ TeV (R2), 13.6 TeV (R3); $\mathcal L_{\rm inst}\sim10^{34}\ \mathrm{cm}^{-2}\mathrm{s}^{-1}$ | Running; HL-LHC → 3000 fb⁻¹ by ~2040 |
| LEP (+SLC/SLD) | $e^+e^-$ collider | $\sqrt s=91$ (Z)–209 GeV; precision EW observables | Completed 2000 |
| Tevatron / CDF, D0 | $p\bar p$ collider | $\sqrt s=1.96$ TeV | Completed 2011 |
| Belle II / SuperKEKB | asymmetric $e^+e^-$ | $\sqrt s\approx10.58$ GeV ($\Upsilon(4S)$); target $50\ \mathrm{ab}^{-1}$ | Running since 2019 |
| HERA / H1, ZEUS | $ep$ collider | $\sqrt s\approx318$ GeV | Completed 2007 |
| J-PARC / T2K | $\nu$ beam → Super-K | $E_\nu\sim$ GeV; 295 km baseline | Running |
| Fermilab / DUNE | $\nu$ beam (LBNF) | $E_\nu\sim1\!\!\sim\!\!5$ GeV; 1300 km; 40-kt LAr | Under construction |
| Daya Bay/RENO/Double Chooz; JUNO | Reactor $\bar\nu_e$ | few-MeV $\bar\nu_e$; km baselines | Mostly complete; JUNO under construction |
| Super-K / Hyper-K | Water Cherenkov | 22.5 kt → 187 kt upgrade | SK running; HK under construction |
| KamLAND; SNO+ | Liquid scintillator / heavy water | 1-kt class | Running |
| GERDA/LEGEND/CUORE/nEXO | $0\nu\beta\beta$ | tonne-scale isotopes | Running/staged |
| ADMX, CAST, IAXO | Axion haloscopes/helioscopes | $\mu$eV–meV axion mass | ADMX/CAST running; IAXO proposal-stage |
| XENONnT, LZ, PandaX | DM direct detection | multi-ton Xe TPCs | Running |
| Fermi-LAT, IceCube | $\gamma$/neutrino astronomy | GeV–PeV | Running |
| Future colliders (FCC-ee/hh, ILC, CEPC, muon) | Various | Precision Higgs or multi-TeV | Proposal/design stage; dates political [Level C/D; src: B47] |

## 13.6 Cross-section and branching-ratio tables for key processes

Benchmark SM processes with order-of-magnitude values used as sanity checks in Parts 3–10 [Level B; src: B47]:

| Process | Quantity | Value |
|---|---|---|
| $e^+e^-\to\mu^+\mu^-$ | $\sigma=4\pi\alpha^2/(3s)$ | $\approx1.0$ nb at $\sqrt s=10$ GeV |
| $\nu_\mu N\to\mu^-X$ | $d\sigma/dE_\mu\approx0.674\times10^{-38}\,E_\mu\ \mathrm{cm}^2\mathrm{GeV}^{-1}$/nucleon | ~$10^{-38}$ cm² at GeV energies |
| $pp\to H$ | $\sigma(gg\to H)\approx55$ pb at 13 TeV | $N_H\approx1.6\times10^8$ at 3000 fb⁻¹ |
| $t\bar t$ | $\sigma\approx830$ pb at 13 TeV | top-pair production |
| $Z\to\nu\bar\nu$ | $\mathcal B\approx20\%$; $N_\nu=2.9840\pm0.0082$ | fixes light-neutrino count |
| $p\to e^+\pi^0$ | $\tau_{1/2}\gtrsim2.4\times10^{34}$ yr (Super-K) | BSM/GUT constraint; *moving limit, Level B* |

## 13.7 Historical timeline (1895–2026)

**Figure 13.1 — Discovery timeline schematic.** A horizontal axis of years (1895–2026) with markers grouped into five epochs: *pre-quantum* (1895–1911: X-rays, radioactivity, electron, nuclear atom), *quantum mechanics era* (1919–1936: neutron, positron, muon, Fermi theory, Yukawa), *particle zoo & classification* (1937–1964: pions, strangeness, $K^0$–$\bar K^0$, eightfold way, quarks, Ω⁻, parity violation, CP violation), *SM consolidation* (1968–2012: parton model, QCD/asymptotic freedom, neutral currents, W/Z, τ, b, top, Higgs, neutrino oscillations), and *precision era* (1998–2026: oscillation program, B-factories, anomalies, NuFIT-6.0, null BSM searches). It is schematic — dates are discovery/publication years, not precision timelines — and all entries trace to Tier-1 sources in `plan/BIBLIOGRAPHY.md` [Level A for dates; src: B1–B29].

Condensed chronology: 1895 Röntgen X-rays; 1896 Becquerel radioactivity; 1897 Thomson electron; 1911 Rutherford nuclear atom; 1919 proton as nucleus; 1932 Chadwick neutron + Anderson positron; 1934 Fermi β-theory; 1935 Yukawa meson; 1936 muon; 1947 pion; 1956 Reines–Cowan ν detection + Lee–Yang parity proposal; 1957 Wu parity violation; 1961–67 Glashow/Weinberg/Salam electroweak; 1964 quarks (Gell-Mann, Zweig), Ω⁻, Christenson et al. CPV; 1968 SLAC-MIT partons; 1971–73 renormalizability + asymptotic freedom → QCD; 1973 Gargamelle neutral currents; 1974 J/ψ November Revolution; 1975 τ; 1977 Υ/b; 1983 UA1/UA2 W,Z; 1989–2000 LEP precision era; 1995 CDF/D0 top; 1998 Super-K oscillations; 2002 SNO + KamLAND; 2011–12 T2K νe, Daya Bay θ13, ATLAS/CMS Higgs; 2019–present Belle II, HL-LHC preparation; 2022 CDF W-mass claim (flag (n)); 2024 NuFIT-6.0 (B59); 2026 cutoff — SM confirmed, BSM nulls, anomalies open [Level A for the spine; Level C/D for the open endpoints].

## 13.8 Scientist table

Major contributors organized by role (names as credited in Tier-1 sources; full list in `00_metadata.json` → `scientists`).

| Role | Figures |
|---|---|
| Discovery era | Roentgen, Becquerel, Curie (M./P.), Thomson (J.J.), Millikan, Rutherford, Geiger, Chadwick, Anderson (C.D.), Anderson–Neddermeyer, Powell, Lattes, Occhialini |
| Theory foundations | Dirac, Pauli, Fermi, Yukawa, Lorentz, Nambu, Gell-Mann, Zweig, Ne'eman, 't Hooft, Veltman, Gross, Wilczek, Politzer, Bjorken, Weinberg, Salam, Glashow |
| Experiments that defined eras | SLAC-MIT (Bloom, Friedman, Kendall, Taylor), Gargamelle, LEP EW group, SLC/SLD, Tevatron, LHC (ATLAS/CMS/LHCb/ALICE), Reines, Cowan, Davis, Kajita, McDonald, SNO, KamLAND, T2K, Daya Bay |
| Symmetry/CP | Lee, Yang, Wu (C.S.), Christenson, Cronin, Fitch, Turlay, Pais, Piccioni |
| QCD/hadrons | Gell-Mann, Zweig, Han, Nambu, Feynman, Dyson, Tomonaga, Schwinger, Charpak (detectors, B27) |

*Caution (Level A for historiography; src: B53–B56):* priority disputes (e.g., quark co-discovery, J/ψ) are well documented; Nobel prizes reflect committee selections, not complete credit.

## 13.9 Constants and physical values

Primary constants used in calculations [Level A; values from PDG/CODATA as carried in B47, B52; src: B47]:

| Constant | Value | Note |
|---|---|---|
| $\hbar c$ | $197.3269804\pm0.0000001$ MeV·fm | unit conversion anchor |
| $(\hbar c)^2$ | $0.389379338\pm0.000000026$ mb·GeV² | cross-section conversion |
| $\alpha^{-1}(0)$ | $137.035999084\pm0.000000021$ | fine-structure constant |
| $\alpha^{-1}(M_Z)$ | $127.950\pm0.017$ | running, on-shell-ish scheme |
| $G_F$ | $1.1663787\times10^{-5}\ \mathrm{GeV}^{-2}$ | muon-decay derived; radiative-corrected (B61, B62) |
| $\sin^2\theta_W$ | $0.23122\pm0.00004$ (MS-bar, $M_Z$) / $0.22336$ (on-shell) | *scheme dependence — carried flag (e), resolved via B60* |
| $\alpha_s(M_Z)$ | $0.1179\pm0.0010$ | FLAG/B47 average |
| $v$ | $(\sqrt2 G_F)^{-1/2} = 246.220\pm0.016$ GeV | electroweak vev |
| $M_W$ | $80.377\pm0.012$ GeV | *moving-status — flag (n)* |
| $M_Z$ | $91.1876\pm0.0021$ GeV | LEP/SLD average |
| $m_h$ | $125.10\pm0.14$ GeV | ATLAS+CMS combination |
| $m_t$ (pole) | $172.52\pm0.33$ GeV | direct+indirect |
| $m_e$ | $0.51099895000\pm0.00000000015$ MeV | exact-derived |
| $m_\mu$ | $105.6583755\pm0.0000023$ MeV | |
| $\tau_\mu$ | $(2.1969811\pm0.0000022)\times10^{-6}$ s | |
| $M_{\rm Pl}$ | $1.2209\times10^{19}$ GeV | reduced-vs-Planck convention varies; treatise uses this convention (§12.2) |
| $\Lambda_{\rm QCD}$ | $\sim200$ MeV | order-of-magnitude |
| $\Lambda_I$ (vacuum instability) | $\sim10^{10}\sim10^{12}$ GeV | NNLO+NNNLO, top-mass sensitive; B63, B64 |
| $\theta_{\bar{\rm QCD}}$ bound | $|\bar\theta| \lesssim 10^{-10}$ | neutron EDM, §12.1 |

*Convention note:* CODATA exact values ($c$, $e$, $h$, $k_B$, $N_A$) are SI-exact; particle masses carry measurement uncertainty [Level A for constants; Level B for particle masses; src: B47, B52]. $M_{\rm Pl}$ follows the convention used in §12.2 ($1.2209\times10^{19}$ GeV; reduced-Planck conventions differ by $\sqrt{8\pi}$ — flagged).

## 13.10 Landmark publications list

Key results papers indexed by topic (all entries verified in `plan/BIBLIOGRAPHY.md`):

- **Electroweak:** Glashow (B15), Weinberg (B16), Salam (B17), 't Hooft–Veltman (B21), LEP EW Working Group report.
- **QCD:** Bjorken (B18), SLAC-MIT deep-inelastic series (B19), Gross–Wilczek + Politzer (B20).
- **Flavor & CP:** Gell-Mann (B11), Zweig (B12), Lee–Yang + Wu (B13), Christenson et al. (B10), Ne'eman (B65), CKM review (B47).
- **Neutrinos:** Reines–Cowan (B9), oscillation program Super-K/SNO/KamLAND/T2K/Daya Bay (B26), NuFIT-6.0 (B59).
- **Detectors/accelerators:** Charpak MWPC (B27), UA1/UA2 (B23), CDF/D0 top (B24), ATLAS/CMS Higgs (B25), HFLAV (B49), PDG reviews (B47, B48, B52).
- **Vacuum/BSM anchors:** Degrassi et al. (B63), Buttazzo et al. (B64), Erler–Freitas electroweak review (B60), Kinoshita–Sirlin + Sirlin RCs (B61, B62).
- **Historical/sociological:** Weinberg (B53), Pais (B55), Krige CERN (B54), Pickering (B56 — interpretive caution), Brown (B57), CERN archive (B58).

## 13.11 Section-level continuity notes

Carried flags (a)–(hh) remain open; no new physics claims were made this installment, so no new flags beyond archival caveats: (ii) all PDG table values are edition-snapshots requiring re-verification each annual edition — Level B; (jj) facility schedules are political — Level C/D by design; (kk) PMNS octant and ordering unresolved — Level C/D; (ll) M_W combination remains scheme-sensitive — flag (n) reaffirmed.

---

## SESSION CONTINUITY RECORD

```
CURRENT INSTALLMENT:     PHYS-D22-Inst-10.md (Part 13)
CURRENT PART:            13 (complete, §§13.1–13.10)
CURRENT CHAPTER:         Ch. 13 (Part 13 complete)
COMPLETED SECTIONS:      Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.11);
                         Part 4 (§§4.1–4.12); Part 5 (§§5.1–5.7); Part 6 (§§6.1–6.9);
                         Part 7 (§§7.1–7.8); Part 8 (§§8.1–8.9); Part 9 (§§9.1–9.8);
                         Part 10 (§§10.1–10.13); Part 11 (§§11.1–11.8);
                         Part 12 (§§12.1–12.13); Part 13 (§§13.1–13.10)
SECTIONS IN PROGRESS:    none
REMAINING SECTIONS:      Parts 14–15 (final installment, Inst-11)
APPROXIMATE WORD COUNT:  ACTUAL: 3,228 words this installment (wc -w verified);
                         cumulative 68,962 words (prior 65,734 + this installment)
SOURCES CONSULTED:       B1–B29 (Tier-1 timeline), B30–B46 (texts), B47–B52
                         (reviews/living), B53–B58 (historical), B59–B65 (gap-fill)
EQUATIONS DOCUMENTED:    Equation index cross-referencing Parts 1–12 catalog;
                         SI↔natural-unit conversion table; worked example converting
                         σ = 10 fb → 2.57e-8 GeV⁻² via (ℏc)² = 0.38938 mb·GeV²
WORKED EXAMPLES:         (a) Cross-section unit conversion: 10 fb = 1e-8 mb
                         → σ = 2.57e-8 GeV⁻² in natural units; sanity check N = 0.01
                         events per fb⁻¹ — unit check: barn → mb → GeV⁻² via
                         (ℏc)²
IMPORTANT CONCEPTS ESTABLISHED: categorized glossary (~250 tracked terms sampled);
                         symbol-collision conventions; PDG-era parameter archive
                         (gauge bosons, Higgs, leptons, quarks, hadrons); CKM
                         Wolfenstein + PMNS NuFIT-6.0 tables; facilities archive
                         table (LHC/LEP/Tevatron/B-factories/HERA/RHIC/neutrino/
                         0νββ/axion/DM/future colliders); benchmark cross-section
                         table; 1895–2026 discovery timeline; scientist table;
                         CODATA/PDG constants table; landmark publications index
CROSS-REFERENCES CREATED: none new (internal §-references to Parts 1–12)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Part 14–15 assigned to Inst-11
KNOWN ERRORS REQUIRING REVIEW: carried-over flags (a)–(hh) remain open; new
                         archival flags (ii)–(ll) introduced in §13.11. All moving-
                         status claims remain Level C/D as of the 2026-11-24 cutoff.
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-11.md — Part 14 Critical Scientific
                         Synthesis (~1,200 w: intellectual achievements, explanatory
                         principles, verified results vs tensions, conceptual/mathematical
                         limitations, historical transformations, likely future) +
                         Part 15 Bibliography (~1,200 w: annotated tiered bibliography,
                         key collaboration result papers indexed, living-review pointers).
                         Then finalize 00_metadata.json (status complete, actual_words
                         final, parts_completed Parts 14–15) and close the series.
```

---

*End of PHYS-D22-Inst-10.md — Installment 10 of 11 planned. Part 13 complete. Next: Inst-11 (Parts 14–15 — Critical Synthesis + Bibliography; final installment).*
