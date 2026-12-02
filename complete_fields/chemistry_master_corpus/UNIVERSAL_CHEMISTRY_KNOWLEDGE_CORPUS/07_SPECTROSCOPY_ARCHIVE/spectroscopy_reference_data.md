---
title: "Spectroscopy Archive — Characteristic Reference Data (IR / NMR / UV-Vis / MS / Raman)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/07_SPECTROSCOPY_ARCHIVE/spectroscopy_reference_data.md
document_type: document
last_reviewed: 2026-11-24
---
# Spectroscopy Archive — Characteristic Reference Data (IR / NMR / UV-Vis / MS / Raman)

- Archive: 07_SPECTROSCOPY_ARCHIVE
- File: `spectroscopy_reference_data.md`
- Technique ID prefix: `SPEC-` (reference-spectra records)
- Agent: SPEC2 (archive round 2)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: spectroscopy_ir.md, spectroscopy_nmr.md, spectroscopy_ms.md,
  spectroscopy_uvvis_fluorescence.md, spectroscopy_raman_epr_other.md, D010, D088

## Purpose

Cross-technique lookup table of characteristic band/peak positions for common
functional groups and compounds. Complementary to the technique dossiers, which
cover methodology; this file records only standard literature values used for
identification. All ranges are approximate (solvent-, concentration-, and
condition-dependent); use the technique dossier files for interpretation rules.

Status labels: **established** = standard literature value/range
(Silverstein, Skoog, NIST WebBook); **approx** = representative value, mark
(unverified) where a precise number is expected but is convention-dependent.

---

## 1. Mid-IR group-frequency records (SPEC-000600–000616)

Values: neat liquid or dilute solution in CDCl₃/CCl₄ unless stated; KBr pellet
for solids. Hydrogen bonding and conjugation shift bands — ranges given.

### SPEC-000600 — O–H, alcohols and phenols (free vs H-bonded)
- Technique: IR
- Class: alcohol / phenol / enol
- Position: free O–H ~3600–3550 cm⁻¹ (dilute, non-H-bonding solvent); H-bonded
  O–H ~3400–3200 cm⁻¹ (broad)
- Assignment: O–H stretch
- Intensity: medium–strong; very broad when H-bonded
- Conditions: neat liquid or dilute CHCl₃/CDCl₄; phenols similar range
- Status: established. Source: Silverstein et al.; Skoog/Holler/Crouch;
  NIST WebBook

### SPEC-000601 — O–H, carboxylic acid (H-bonded dimer)
- Technique: IR
- Class: carboxylic acid (R–COOH)
- Position: ~3300–2500 cm⁻¹, very broad, often obscures C–H region
- Assignment: O–H stretch of cyclic H-bonded dimer
- Intensity: very strong, extremely broad
- Conditions: neat liquid / most solvents; confirms COOH when paired with C=O
- Status: established. Source: standard IR texts; NIST WebBook

### SPEC-000602 — N–H, primary amines
- Technique: IR
- Class: 1° amine (–NH₂)
- Position: ~3500–3350 cm⁻¹ (two bands: antisymmetric and symmetric stretches)
- Assignment: N–H stretches
- Intensity: medium
- Conditions: dilute solution; H-bonding lowers/merges bands
- Status: established. Source: Silverstein et al.; NIST WebBook

### SPEC-000603 — N–H, secondary amines and amides
- Technique: IR
- Class: 2° amine (–NH–); 1°/2° amide (–CONH₂, –CONH–)
- Position: 2° amine ~3350–3310 cm⁻¹ (one band); amide N–H ~3350–3180 cm⁻¹
- Assignment: N–H stretch
- Intensity: medium
- Conditions: dilute solution; amide values distinct from amine
- Status: established. Source: Silverstein et al.; Skoog

### SPEC-000604 — C–H, sp³ (aliphatic)
- Technique: IR
- Class: alkane / alkyl group
- Position: ~2960–2850 cm⁻¹ (asymmetric CH₃ ~2960; symmetric CH₃ ~2870;
  asymmetric CH₂ ~2926; symmetric CH₂ ~2853; CH ~2890)
- Assignment: C–H stretches
- Intensity: strong
- Conditions: all states; ubiquitous — check lower regions for identity
- Status: established. Source: NIST WebBook; standard texts

### SPEC-000605 — C–H, sp² (alkene / aromatic)
- Technique: IR
- Class: alkene vinyl (=CH–), aromatic ring C–H, aldehyde C–H
- Position: ~3100–3000 cm⁻¹ (weak); aromatic ~3100–3000; vinyl ~3090–3010;
  aldehyde C–H stretch ~2900–2700 (two weak Fermi doublets ~2820/2720)
- Assignment: =C–H / Ar–C–H / O=CH stretches
- Intensity: weak–medium (often under aliphatic C–H envelope)
- Conditions: dilute solution
- Status: established. Source: Silverstein et al.; Skoog

### SPEC-000606 — C–H and C≡C, terminal alkyne
- Technique: IR
- Class: terminal alkyne (R–C≡CH)
- Position: ≡C–H stretch ~3330–3260 cm⁻¹ (strong, sharp); C≡C stretch
  ~2260–2100 cm⁻¹ (weak if internal/disubstituted; 2100–2140 terminal)
- Assignment: ≡C–H and C≡C stretches
- Intensity: ≡C–H strong/sharp; C≡C weak–medium
- Conditions: neat or dilute solution; internal alkynes may lack C≡C band
- Status: established. Source: Silverstein et al.; NIST WebBook

### SPEC-000607 — C=O, aldehydes and ketones
- Technique: IR
- Class: saturated aldehyde (R–CHO), ketone (R–CO–R′)
- Position: aldehyde ~1740–1720 cm⁻¹ (saturated aliphatic); ketone
  ~1720–1705 cm⁻¹ (saturated); conjugation lowers ~10–40 cm⁻¹; cyclic
  ketones: cyclohexanone ~1715, cyclopentanone ~1745
- Assignment: C=O stretch
- Intensity: very strong, sharp
- Conditions: dilute solution (avoid H-bonding); aromatic ketones ~1685–1690
- Status: established. Source: Silverstein et al.; NIST WebBook

### SPEC-000608 — C=O, esters and lactones
- Technique: IR
- Class: ester (R–CO–OR′), γ/δ-lactone
- Position: saturated aliphatic ester ~1750–1735 cm⁻¹; aryl/α,β-unsaturated
  ester ~1730–1715; γ-lactone ~1770–1760; δ-lactone ~1735
- Assignment: C=O stretch; paired with C–O bands ~1300–1050 cm⁻¹
- Intensity: very strong
- Conditions: dilute solution
- Status: established. Source: Silverstein et al.; Skoog

### SPEC-000609 — C=O / N–H, amides
- Technique: IR
- Class: 1°/2° amide (R–CONH₂, R–CONHR′), N-substituted amide
- Position: amide I (C=O stretch) ~1690–1630 cm⁻¹; amide II (N–H bend +
  C–N stretch) ~1570–1510 cm⁻¹; amide III ~1300–1200 cm⁻¹ (weaker)
- Assignment: amide I / II / III bands
- Intensity: amide I strong; amide II medium–strong
- Conditions: solid (KBr) or dilute solution; H-bonding affects positions
- Status: established. Source: Silverstein et al.; standard protein-IR references

### SPEC-000610 — C=O, carboxylic acid
- Technique: IR
- Class: carboxylic acid R–COOH
- Position: dimer C=O ~1725–1700 cm⁻¹; monomer (dilute) ~1760 cm⁻¹;
  aromatic acid ~1700–1680
- Assignment: C=O stretch (H-bonded dimer in neat/solid)
- Intensity: very strong
- Conditions: neat or KBr pellet → dimer; dilute solution → monomer
- Status: established. Source: Silverstein et al.; NIST WebBook

### SPEC-000611 — C≡N, nitriles
- Technique: IR
- Class: nitrile R–C≡N, aryl/alkyl cyanide; also isocyanates, azides
- Position: saturated alkyl nitrile ~2250 cm⁻¹; conjugated/aryl nitrile
  ~2230–2210; isocyanate ~2270–2250; organic azide ~2100–2050 (asym N₃)
- Assignment: C≡N (or N=C=O / N₃) stretch
- Intensity: medium (weak–medium for some nitriles)
- Conditions: dilute solution; often a single sharp band
- Status: established. Source: Silverstein et al.; NIST WebBook

### SPEC-000612 — C≡C, internal alkynes
- Technique: IR
- Class: internal alkyne R–C≡C–R′, diynes
- Position: ~2260–2100 cm⁻¹ (symmetrical/internal alkynes weaker or absent)
- Assignment: C≡C stretch
- Intensity: weak–medium; may be absent for symmetric alkynes
- Conditions: dilute solution; Raman often better for this band
- Status: established. Source: Silverstein et al.

### SPEC-000613 — NO₂, nitro group
- Technique: IR
- Class: nitroalkane / nitroarene R–NO₂
- Position: asym NO₂ stretch ~1560–1500 cm⁻¹ (strong); sym NO₂ stretch
  ~1380–1350 cm⁻¹ (strong); aromatic nitro ~1520 & ~1350
- Assignment: asymmetric and symmetric N–O stretches
- Intensity: very strong (two characteristic bands)
- Conditions: neat/KBr/dilute solution
- Status: established. Source: Silverstein et al.; NIST WebBook

### SPEC-000614 — SO₂, sulfonyl group
- Technique: IR
- Class: sulfone R–SO₂–R′, sulfonamide R–SO₂–NR₂, sulfate/sulfonate ester
- Position: sulfone ~1330–1120 cm⁻¹ (asym ~1300, sym ~1150); sulfonamide
  ~1370–1330 & ~1170–1150; sulfonate ester ~1180–1160 & ~1050–1000;
  sulfate ~1410–1380 & ~1230–1195
- Assignment: asymmetric and symmetric S=O stretches
- Intensity: very strong
- Conditions: KBr pellet or neat
- Status: established. Source: Silverstein et al.; standard texts

### SPEC-000615 — P–O / B–O / Si–O, oxoanions and silicates
- Technique: IR
- Class: phosphate ester/salt, borate, silicate
- Position: phosphate: P=O ~1250–1200 cm⁻¹, P–O ~1100–900 cm⁻¹ (strong,
  broad); borate: B–O ~1400–1000 cm⁻¹ (very broad); silicate: Si–O
  ~1100–1000 cm⁻¹ (very strong, broad)
- Assignment: P–O / B–O / Si–O stretching
- Intensity: strong–very strong
- Conditions: KBr pellet or aqueous solution (ATR)
- Status: established as ranges; exact positions vary with protonation and
  coordination. Source: standard inorganic/IR texts; (unverified) for specific
  salts

### SPEC-000616 — Aromatic ring modes (mono- and polysubstituted)
- Technique: IR
- Class: benzene derivatives, substituted aromatics
- Position: C=C ring stretches ~1600, 1580, 1500, 1450 cm⁻¹ (variable);
  C–H out-of-plane bends ~900–650 cm⁻¹ (substitution-pattern diagnostic);
  combination bands 2000–1650 cm⁻¹
- Assignment: ring C=C stretches and C–H out-of-plane bends
- Intensity: variable; out-of-plane bends medium–strong
- Conditions: neat/KBr/dilute solution; substitution pattern read from
  900–650 cm⁻¹ region
- Status: established. Source: Silverstein et al.; NIST WebBook

---

## 2. ¹H NMR chemical-shift ranges (SPEC-000617–000626)

δ scale vs TMS, CDCl₃ unless noted. Ranges are standard literature guides;
exact values depend on solvent, concentration, H-bonding, and temperature.

### SPEC-000617 — Alkanes / alkyl C–H
- Technique: ¹H NMR
- Class: alkane, alkyl substituent
- Position: δ 0.9–1.5 ppm (CH₃ ~0.9; CH₂ ~1.2–1.4; CH ~1.4–1.7)
- Assignment: alkyl protons, no deshielding neighbors
- Intensity: singlet/multiplet per symmetry
- Conditions: CDCl₃; ppm vs TMS
- Status: established. Source: Silverstein et al.; Skoog; NMRShiftDB

### SPEC-000618 — Allylic protons
- Technique: ¹H NMR
- Class: C–C=C–C, allylic CH₂/CH₃
- Position: δ ~1.6–2.6 ppm
- Assignment: allylic C–H adjacent to C=C
- Intensity: typically doublet/multiplet with allylic coupling
- Conditions: CDCl₃
- Status: established. Source: standard NMR texts

### SPEC-000619 — Propargylic protons
- Technique: ¹H NMR
- Class: C–C≡C–C, propargylic CH₂/CH₃; terminal ≡C–H
- Position: propargylic δ ~1.7–2.3 ppm; terminal alkyne H δ ~1.8–2.8 ppm
- Assignment: propargylic C–H; ≡C–H
- Intensity: singlet or triplet typically
- Conditions: CDCl₃
- Status: established. Source: standard NMR texts

### SPEC-000620 — α-Carbonyl protons
- Technique: ¹H NMR
- Class: R–CO–CH₂–R′, methyl ketone, β-dicarbonyl enolizable CH
- Position: δ ~2.0–2.5 ppm (CH₂ α to C=O); methyl ketone CH₃ ~2.1–2.3;
  1,3-dicarbonyl methine ~3.0–3.5 (keto) or enol OH ~12–16
- Assignment: α-C–H deshielded by carbonyl
- Intensity: multiplet
- Conditions: CDCl₃; enolizable systems shift with solvent/H-bonding
- Status: established. Source: standard NMR texts

### SPEC-000621 — α-Oxygen protons
- Technique: ¹H NMR
- Class: R–O–CH₃, R–O–CH₂–R′, ether/ester/acetate methyl
- Position: δ ~3.3–4.0 ppm (OCH₃ ~3.3–3.8; OCH₂ ~3.4–3.8; acetate OCOCH₃
  ~2.0–2.1; OCH adjacent to ester ~4.0–4.4)
- Assignment: C–H on carbon bonded to oxygen
- Intensity: singlet (OCH₃) or multiplet
- Conditions: CDCl₃
- Status: established. Source: Silverstein et al.; NMRShiftDB

### SPEC-000622 — α-Nitrogen protons
- Technique: ¹H NMR
- Class: R₂N–CH₃, R–NH–CH₂–R′, amine N-methyl/N-methylene
- Position: δ ~2.2–3.0 ppm (NCH₃ ~2.2–2.8; NCH₂ ~2.5–2.9; N-CH adjacent to
  electron-poor N higher)
- Assignment: C–H on carbon bonded to nitrogen
- Intensity: singlet/multiplet; NH itself δ ~0.5–5 (exchangeable)
- Conditions: CDCl₃; D₂O exchange removes NH
- Status: established. Source: standard NMR texts

### SPEC-000623 — Aromatic / vinylic protons
- Technique: ¹H NMR
- Class: benzene ring H, alkene vinyl H
- Position: aromatic δ ~6.5–8.5 ppm (alkylbenzene ~7.0–7.3; electron-poor
  aromatics to ~8.5); vinyl H δ ~4.5–6.5 ppm (typical alkene ~5.0–5.6)
- Assignment: Ar–H and =C–H on C=C
- Intensity: multiplet, often AA′BB′ or complex
- Conditions: CDCl₃
- Status: established. Source: Silverstein et al.; NMRShiftDB

### SPEC-000624 — Heteroaromatic protons
- Technique: ¹H NMR
- Class: furan, thiophene, pyridine, pyrrole, imidazole
- Position: furan H-2 ~7.4, H-3 ~6.3; thiophene H-2 ~7.3, H-3 ~7.1;
  pyridine H-2 ~8.6, H-3 ~7.5, H-4 ~7.9; pyrrole NH ~8–10 (exchangeable),
  ring H ~6.2–6.8; imidazole H-2 ~7.7, H-4/5 ~7.0
- Assignment: heteroaromatic C–H; shifts strongly substitution/solvent dependent
- Intensity: multiplet
- Conditions: CDCl₃ or DMSO-d₆
- Status: established as ranges; individual positions (unverified) per
  substitution pattern. Source: standard heterocycle NMR data

### SPEC-000625 — Aldehyde proton
- Technique: ¹H NMR
- Class: aldehyde R–CHO, formate
- Position: δ ~9.0–10.0 ppm (typical saturated aldehyde ~9.5–9.8; aromatic
  aldehyde ~9.9–10.1; formate H ~8.1)
- Assignment: O=CH
- Intensity: singlet or doublet (J ~1–3 Hz coupling to α-H); D₂O-stable
- Conditions: CDCl₃; aldehyde H does NOT exchange with D₂O
- Status: established. Source: standard NMR texts

### SPEC-000626 — Carboxylic acid and enol OH
- Technique: ¹H NMR
- Class: carboxylic acid R–COOH; enol OH (1,3-dicarbonyl); phenol OH
- Position: COOH δ ~10–13 ppm (exchangeable, D₂O-labile); enol OH
  ~12–16 ppm (strongly H-bonded, e.g., acetylacetone ~15.5); phenol OH
  ~4–8 ppm; alcohol OH ~1–5 ppm (variable)
- Assignment: O–H proton
- Intensity: broad singlet; disappears on D₂O exchange
- Conditions: CDCl₃/DMSO-d₆; position strongly H-bond/solvent dependent
- Status: established as ranges; precise δ (unverified) per compound

---

## 3. ¹³C NMR chemical-shift ranges (SPEC-000627–000634)

δ vs TMS, CDCl₃ unless noted. ¹³C shifts span ~0–220 ppm; multiplicity
(decoupled singlets typically) does not encode neighbors directly.

### SPEC-000627 — Saturated alkyl carbons
- Technique: ¹³C NMR
- Class: alkane / alkyl C, CH₃/CH₂/CH
- Position: δ ~0–50 ppm (methyl ~10–30; methylene ~20–45; methine ~25–60;
  quaternary ~30–50)
- Assignment: sp³ C–C framework without heteroatom/carbonyl neighbors
- Intensity: singlet (broadband decoupled)
- Conditions: CDCl₃; ppm vs TMS
- Status: established. Source: Silverstein et al.; NMRShiftDB

### SPEC-000628 — α-Oxygen carbons
- Technique: ¹³C NMR
- Class: C bonded to O (alcohol, ether, ester, acetal carbon)
- Position: δ ~50–90 ppm (methoxy ~50–60; OCH₂ ~60–75; acetal C ~95–110)
- Assignment: C–O carbon
- Intensity: singlet
- Conditions: CDCl₃
- Status: established. Source: standard NMR texts

### SPEC-000629 — α-Nitrogen carbons
- Technique: ¹³C NMR
- Class: C bonded to N (amine, amide N-adjacent carbon)
- Position: δ ~30–60 ppm (NCH₃ ~30–45; NCH₂ ~45–60; α to amide N ~35–50)
- Assignment: C–N carbon
- Intensity: singlet
- Conditions: CDCl₃
- Status: established. Source: standard NMR texts

### SPEC-000630 — Alkene carbons
- Technique: ¹³C NMR
- Class: C=C, vinyl group
- Position: δ ~110–150 ppm (terminal =CH₂ ~110–120; substituted vinyl C
  ~120–140)
- Assignment: sp² alkene carbon
- Intensity: singlet
- Conditions: CDCl₃
- Status: established. Source: standard NMR texts

### SPEC-000631 — Aromatic carbons
- Technique: ¹³C NMR
- Class: benzene ring C (ipso/substituted and CH)
- Position: δ ~110–145 ppm (aromatic CH ~125–135 typical; ipso carbon bearing
  substituent ~135–160; phenolic/quaternary ipso to ~160)
- Assignment: sp² aromatic C
- Intensity: singlet
- Conditions: CDCl₃
- Status: established. Source: Silverstein et al.; NMRShiftDB

### SPEC-000632 — Heteroaromatic carbons
- Technique: ¹³C NMR
- Class: furan/thiophene/pyridine/pyrrole ring carbons
- Position: δ ~110–160 ppm (C–N/C–O adjacent carbons shift downfield; e.g.,
  pyridine C-2 ~150, C-3 ~124; furan C-2 ~143, C-3 ~110)
- Assignment: heteroaromatic sp² C
- Intensity: singlet
- Conditions: CDCl₃
- Status: established as ranges; per-position values (unverified) depend on
  substitution. Source: standard heterocycle data

### SPEC-000633 — Carbonyl carbons
- Technique: ¹³C NMR
- Class: ketone, aldehyde, ester, amide, carboxylic acid, nitrile, urea
- Position: ketone/aldehyde δ ~190–220 (aldehyde often ~190–200; ketone
  ~205–220); ester ~165–175; amide ~165–180; carboxylic acid ~170–185;
  nitrile carbon ~115–120 (≡C≡N carbon is NOT in carbonyl range)
- Assignment: C=O / C≡N carbon
- Intensity: singlet; weak if long T₁ (quaternary)
- Conditions: CDCl₃
- Status: established. Source: standard NMR texts

### SPEC-000634 — Other functional-group carbons
- Technique: ¹³C NMR
- Class: nitrile C≡N carbon, alkyne C≡C carbon, thiocarbonyl, isocyanate
- Position: nitrile C ~115–120 ppm; internal alkyne C ~65–90 ppm;
  terminal alkyne CH ~70–85, C ~80–90; thiocarbonyl C=S ~190–220; isocyanate
  ~120–135
- Assignment: sp/sp² carbon of triple bonds and C=S
- Intensity: singlet
- Conditions: CDCl₃
- Status: established. Source: standard NMR texts

---

## 4. UV-Vis chromophore records (SPEC-000635–000642)

λ in nm, ε in L mol⁻¹ cm⁻¹ where standard. Solvent-dependent; values for
EtOH or hexane as conventionally tabulated.

### SPEC-000635 — Conjugated diene (1,3-butadiene system)
- Technique: UV-Vis
- Class: conjugated diene (e.g., 1,3-butadiene, cyclohexadiene)
- Position: λmax ~217 nm (gas-phase value 217.0; solution ~215–220);
  ε ~21,000 (π→π*)
- Assignment: π→π* of conjugated diene (HOMO→LUMO)
- Intensity: strong (allowed)
- Conditions: vapor or hexane; Woodward/Fieser rules apply for substituted
  dienes
- Status: established. Source: NIST WebBook; standard UV texts

### SPEC-000636 — Extended polyene / carotenoid
- Technique: UV-Vis
- Class: conjugated polyene (β-carotene, lycopene, retinal)
- Position: β-carotene λmax ~450 nm (three bands ~425, 450, 478);
  retinal ~380 nm; each added double bond shifts λmax ~+20–35 nm in the
  polyene limit
- Assignment: π→π* of long conjugated chain
- Intensity: very strong (ε ~10⁵)
- Conditions: hexane/CHCl₃; vibronic structure visible in rigid polyenes
- Status: established. Source: standard UV texts; NIST WebBook

### SPEC-000637 — Benzene / aromatic π→π*
- Technique: UV-Vis
- Class: benzene and alkylbenzenes
- Position: E₁ band ~184 nm (ε ~60,000); E₂ band ~204–207 nm (ε ~7,800);
  E₃ (forbidden) ~255 nm (ε ~200); alkyl substitution bathochromically shifts
  E bands ~+3–5 nm each
- Assignment: π→π* transitions of aromatic ring
- Intensity: E₂/E₃ medium–strong; E₁ very strong
- Conditions: ethanol/hexane; far-UV needs vacuum or thin path
- Status: established. Source: NIST WebBook; standard UV texts

### SPEC-000638 — Fused aromatic (naphthalene and higher)
- Technique: UV-Vis
- Class: naphthalene, anthracene, phenanthrene
- Position: naphthalene λmax ~275–286 nm (structured, ε ~10³); anthracene
  ~356–375 nm (ε ~10⁴); each fused ring shifts λmax to longer λ
- Assignment: π→π* of extended aromatic system
- Intensity: strong for larger aromatics
- Conditions: ethanol
- Status: established. Source: NIST WebBook; standard texts

### SPEC-000639 — Carbonyl n→π* (lowest-energy, weak)
- Technique: UV-Vis
- Class: aldehyde, ketone, ester, amide
- Position: saturated aliphatic carbonyl ~280–300 nm (n→π*, ε ~10–100,
  weak); aldehyde ~290 nm; conjugated enone ~320–330 nm (n→π*), π→π* ~220–260
- Assignment: nonbonding O lone-pair → π*(C=O)
- Intensity: weak (forbidden); solvent-sensitive (blue shift in H-bonding
  solvents)
- Conditions: hexane/ethanol; sensitive to pH for enols
- Status: established. Source: NIST WebBook; standard UV texts

### SPEC-000640 — Carbonyl π→π*
- Technique: UV-Vis
- Class: aldehyde, ketone, ester, carboxylic acid, amide
- Position: saturated carbonyl π→π* ~180–190 nm (far-UV); acetate ~208 nm
  (ε ~50); conjugated enone π→π* ~220–260 nm (ε ~10⁴)
- Assignment: π(C=O/C–C) → π*(C=O)
- Intensity: moderate–strong
- Conditions: ethanol; often requires vacuum UV for saturated compounds
- Status: established as ranges; (unverified) exact λ for specific esters
- Source: NIST WebBook; standard UV texts

### SPEC-000641 — Azo / nitro chromophores
- Technique: UV-Vis
- Class: azo dye R–N=N–R′, nitroarene Ar–NO₂
- Position: trans-azobenzene λmax ~320–330 nm (π→π*, ε ~2×10⁴); azobenzene
  n→π* ~450 nm (weak); nitrobenzene ~252 nm (π→π*) and ~330 nm (n→π*);
  nitroalkanes weak ~270 nm tail
- Assignment: π→π* of –N=N– and –NO₂ conjugated with ring
- Intensity: azo π→π* strong; n→π* bands weak
- Conditions: ethanol; azo trans→cis isomerization shifts λmax ~20 nm blue
- Status: established. Source: NIST WebBook; standard texts

### SPEC-000642 — Porphyrin / chlorophyll-type (extended macrocycle)
- Technique: UV-Vis (also fluorescence)
- Class: porphyrin, chlorophyll, bacteriochlorophyll
- Position: porphyrin Soret (B) band ~400–450 nm (very strong, ε ~10⁵);
  Q bands ~500–650 nm (weaker, vibronic); chlorophyll a ~430 (Soret) and
  ~660–665 nm (Qy, red)
- Assignment: π→π* of conjugated macrocycle; Q = HOMO→LUMO
- Intensity: Soret very strong; Q bands medium–strong, solvent/polarization
  dependent
- Conditions: CHCl₃/diethyl ether; aggregated states shift bands
- Status: established. Source: standard photochemistry/biochemistry texts;
  NIST WebBook

---

## 5. Mass-spectrometry characteristic-fragment records (SPEC-000643–000650)

EI-MS nominal masses (integer m/z), 70 eV electron ionization unless noted.
Fragments are class-diagnostic, not compound-unique.

### SPEC-000643 — McLafferty rearrangement (carbonyls)
- Technique: MS (EI)
- Class: carbonyl with γ-hydrogen (ketones, aldehydes, esters, acids)
- Position: diagnostic fragment m/z = M − 58 for methyl ketones
  (CH₃CO–R → CH₃CO⁺ m/z 43 + neutral alkene); general rule: carbonyl loses
  neutral alkene via six-membered TS, giving enol radical cation
- Assignment: γ-H transfer to carbonyl O with β-bond cleavage
- Intensity: often base peak for straight-chain methyl ketones
- Conditions: EI 70 eV; requires γ-C–H
- Status: established. Source: Silverstein et al.; McLafferty 1959

### SPEC-000644 — α-Cleavage at heteroatoms
- Technique: MS (EI)
- Class: ethers, alcohols, amines, halides, sulfides
- Position: characteristic α-cleavage ions; e.g., ethers R–O–R′ cleave to
  oxocarbenium RO⁺/R′O⁺; amines cleave α to N giving iminium ions; methoxy
  gives m/z 31 (CH₂OH⁺), ethoxy m/z 45 (C₂H₅O⁺), methylamine-related
  CH₂=NH₂⁺ m/z 30
- Assignment: bond cleavage adjacent to heteroatom stabilized by lone pair
- Intensity: strong; often base peaks
- Conditions: EI 70 eV
- Status: established. Source: Silverstein et al.; standard MS texts

### SPEC-000645 — Retro-Diels–Alder (cyclohexene / cyclic systems)
- Technique: MS (EI)
- Class: cyclohexene, cyclohexadiene, bicyclic compounds, some terpenes
- Position: loss of ethylene (M − 28) or substituted alkene via RDA;
  cyclohexene radical cation → butadiene⁺• (m/z 54) + ethylene; norbornene
  → cyclopentadiene m/z 66 + ethylene
- Assignment: concerted pericyclic fragmentation of radical cation
- Intensity: characteristic abundant fragment for eligible ring systems
- Conditions: EI 70 eV; requires appropriate ring substitution pattern
- Status: established. Source: Silverstein et al.; standard MS texts

### SPEC-000646 — Benzylic cleavage / tropylium ion
- Technique: MS (EI)
- Class: alkylbenzenes, benzyl compounds
- Position: tropylium C₇H₇⁺ m/z 91 (base peak for toluene/alkylbenzenes);
  benzylic cleavage gives Ar–CH₂⁺ / Ar–CHR⁺ series; phenyl C₆H₅⁺ m/z 77;
  C₇H₇⁺ loses H₂/CO → m/z 65, 63
- Assignment: benzylic C–C cleavage stabilized by aromatic resonance
- Intensity: very strong; m/z 91 classic alkylbenzene marker
- Conditions: EI 70 eV
- Status: established. Source: NIST WebBook; Silverstein et al.

### SPEC-000647 — Nitrogen rule applications
- Technique: MS (EI)
- Class: nitrogen-containing molecules (amines, amides, nitriles, heterocycles)
- Position: nitrogen rule — even nominal molecular mass ⇒ even number of N
  atoms (0, 2, 4…); odd nominal mass ⇒ odd number of N atoms. Applies to
  molecular ion M⁺• for neutral molecules with C,H,N,O,S,halogens only
- Assignment: parity check for molecular-formula determination
- Intensity: n/a (rule, not a peak)
- Conditions: EI molecular ion region; verify with isotope cluster
- Status: established. Source: standard MS texts (Silverstein; de Hoffmann)

### SPEC-000648 — Isotope cluster / molecular-ion region
- Technique: MS (EI/CI)
- Class: Cl, Br, S, Si-containing compounds; M⁺• identification
- Position: ³⁵Cl/³⁷Cl ≈ 3:1 (M+2 ~32% of M); ⁷⁹Br/⁸¹Br ≈ 1:1 (M+2 ~98%);
  ³²S/³⁴S ≈ 95:4.2 (M+2 ~4.4%); ¹³C M+1 ~1.1% per C atom
- Assignment: isotope envelope identifies halogen/sulfur count and carbon number
- Intensity: relative intensities fixed by natural abundance
- Conditions: low-resolution nominal-mass spectrum sufficient
- Status: established. Source: NIST WebBook; standard MS texts

### SPEC-000649 — Common low-mass fragment series (hydrocarbon)
- Technique: MS (EI)
- Class: alkanes, alkenes, alkynes (fingerprint region)
- Position: hydrocarbon clusters at m/z 15, 29, 43, 57, 71… (CₙH₂ₙ₊₁⁺ series,
  spacing 14); alkenes show CₙH₂ₙ⁺ at m/z 27, 41, 55, 69…; aromatics show
  m/z 77/78, 91, 105 series
- Assignment: hydrocarbon fragment homologous series
- Intensity: series pattern characteristic of class
- Conditions: EI 70 eV
- Status: established. Source: Silverstein et al.; NIST WebBook

### SPEC-000650 — Alcohol/amine dehydration and characteristic losses
- Technique: MS (EI)
- Class: alcohols, amines
- Position: alcohols: M−18 (H₂O loss) common for M ≥ ~60; amines: M−17 (NH₃)
  for primary amines; ethers typically lack M−18; α-cleavage dominates for
  many amines (m/z 30 for CH₂=NH₂⁺)
- Assignment: neutral losses diagnostic of –OH / –NH₂
- Intensity: M−18 moderate; not always observed for small alcohols
- Conditions: EI 70 eV
- Status: established. Source: Silverstein et al.; standard MS texts

---

## 6. Raman characteristic-band records (SPEC-000651–000655)

Excitation typically 514/532/633/785 nm; positions in cm⁻¹ Raman shift.
Raman selection rule: bond polarizability change required — complementary to
IR (mutual exclusion for centrosymmetric modes).

### SPEC-000651 — Diamond (lattice / first-order phonon)
- Technique: Raman
- Class: diamond, diamond-like carbon (DLC), CVD diamond films
- Position: 1332 cm⁻¹ (sharp, intense; FWHM ~1.5–3 cm⁻¹ for high-quality
  single crystal); downshifts under compressive stress (~−3.5 cm⁻¹/GPa);
  nanocrystalline diamond adds D-band ~1350 and G-band ~1560 cm⁻¹
- Assignment: triply degenerate zone-center optical phonon (F₂g)
- Intensity: very strong; the canonical Raman wavenumber standard
- Conditions: ambient; 532 nm excitation typical; stress/size shift noted
- Status: established. Source: standard Raman texts; ASTM E2525-adjacent
  calibration practice

### SPEC-000652 — Silicon (first-order optical phonon)
- Technique: Raman
- Class: crystalline silicon (c-Si), Si thin films, MEMS
- Position: 520 cm⁻¹ (sharp triplet ~519–521 cm⁻¹; TO phonon at Γ point);
  amorphous Si broad band ~150 cm⁻¹; Si nanocrystals ~510–516 with asymmetry
- Assignment: first-order Raman-active optical phonon
- Intensity: strong, narrow for crystalline; broad for amorphous
- Conditions: ambient; 532/633 nm (below Si bandgap for 633 nm to avoid
  luminescence background)
- Status: established. Source: standard Raman/silicon texts

### SPEC-000653 — Graphene / graphitic carbon (G and D bands)
- Technique: Raman
- Class: graphene, graphite, CNTs, reduced graphene oxide
- Position: G band ~1580–1600 cm⁻¹ (in-plane sp² C–C stretch, E₂g);
  D band ~1350 cm⁻¹ (defects/disorder, breathing mode); 2D band ~2680–2700
  cm⁻¹ (layer-count diagnostic); D′ ~1620 cm⁻¹
- Assignment: sp² carbon lattice vibrations; I(D)/I(G) ratio quantifies
  disorder; 2D shape distinguishes graphene vs graphite
- Intensity: strong for all graphitic materials
- Conditions: 532 nm typical; D-band intensity depends on excitation energy
  (∝ E_laser⁴ dispersion ~50 cm⁻¹/eV)
- Status: established. Source: Ferrari & Robertson reviews; standard texts

### SPEC-000654 — Polystyrene (wavenumber calibration film)
- Technique: Raman (and IR companion)
- Class: polystyrene film/standard
- Position: 1001 cm⁻¹ (ring breathing, strong — primary calibration band);
  1031, 1155, 1450, 1583, 1602 cm⁻¹ (aromatic ring modes); C–H stretches
  ~2850, 2904, 3060 cm⁻¹
- Assignment: aromatic ring vibrations of phenyl side group
- Intensity: 1001 cm⁻¹ very strong and sharp — standard for instrument
  calibration (ASTM E1840/E2525 practice)
- Conditions: thin film; 532 nm; bands stable, minimal fluorescence
- Status: established. Source: ASTM E1840/E2525; NIST practice

### SPEC-000655 — Water (bending and stretching)
- Technique: Raman
- Class: liquid water, aqueous solutions
- Position: H–O–H bend ~1640 cm⁻¹ (broad, overlaps with H-bond network);
  O–H stretch ~3200–3600 cm⁻¹ (very broad); libration/bend combination
  ~400–600 cm⁻¹ region
- Assignment: intramolecular O–H bending; stretch is broadened by H-bonding
- Intensity: bending moderate; stretch strong but very broad
- Conditions: neat liquid or aqueous; Raman water background is a key issue
  in confocal/SERS experiments
- Status: established. Source: standard Raman texts; NIST WebBook

---

## Cross-references and usage notes

- For full band lists per compound, see `spectroscopy_ir.md` §13
  (SPEC-000001–000008 and technique dossier records), `spectroscopy_nmr.md`,
  `spectroscopy_ms.md`, `spectroscopy_uvvis_fluorescence.md`,
  `spectroscopy_raman_epr_other.md` (SPEC-000501–000513).
- This file's IDs continue the SPEC- scheme in a dedicated round-2 hundred
  block (000600–000699 reserved for reference-data expansions).
- All "established" values are standard literature ranges; verify critical
  assignments against instrument-specific libraries (NIST WebBook,
  Sadtler, ACD/Labs NMRShiftDB, MassBank) before reporting unknowns.

## Bibliography (core sources)

- Silverstein, R. M.; Webster, F. X.; Kimler, D. J. *Spectrometric
  Identification of Organic Compounds*, 7th ed., Wiley, 2014.
- Skoog, D. A.; Holler, F. J.; Crouch, S. R. *Principles of Instrumental
  Analysis*, 6th/7th ed.
- McLafferty, F. W. *Interpretation of Mass Spectra*, 4th ed., Wiley, 1993.
- de Hoffmann, E.; Stroobant, V. *Mass Spectrometry: Principles and
  Applications*, 3rd ed., Wiley, 2007.
- Silverstein & Webster (UV), Hollas *Modern Spectroscopy* (UV/Raman),
  Dresselhaus et al. *Raman* (carbon materials).
- NIST Chemistry WebBook: https://webbook.nist.gov (IR, UV-Vis, MS).
- NMRShiftDB / ACD/Labs; Sadtler IR libraries; ASTM E1840/E2525 (Raman
  wavenumber calibration).
