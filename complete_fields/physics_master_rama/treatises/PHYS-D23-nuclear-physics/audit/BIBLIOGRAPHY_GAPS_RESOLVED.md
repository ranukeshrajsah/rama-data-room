---
title: "PHYS-D23 NUCLEAR PHYSICS — BIBLIOGRAPHY GAP RESOLUTION AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
---
# PHYS-D23 NUCLEAR PHYSICS — BIBLIOGRAPHY GAP RESOLUTION AUDIT

Date: 2026-11-24. Scope: `plan/BIBLIOGRAPHY.md` only (metadata and installments untouched). All entries verified via web search; nothing fabricated.

## Method

1. Extracted every in-text citation key `[D23-Bnn]` from all five installments (`installments/PHYS-D23-Inst-01.md` … `-05.md`) and the `SOURCES CONSULTED` lists in their SESSION CONTINUITY RECORDs. All cited keys (B01–B114 minus unused B81) already resolve to bibliography entries — **no missing-key gaps**.
2. Collected named-but-uncited works from installment headers, in-text mentions, and continuity records: Bothe–Becker radiation, Joliot–Curie paraffin-recoil papers, the MAUD Committee report, the Schmidt magnetic-moment model, the Hoyle-state prediction and discovery, Teller–Ulam report LAMS-1225, the early-1960s fission-isomer discovery, Ivanenko–Polivanov 1939, Ward 1941 breeder patent, the JINA REACLIB / STARLIB reaction-rate libraries, and the Hardy–Towner superallowed-ft survey (V_ud/CKM).
3. Verified each via web search; appended verified entries as keys **D23-B115–B126** in a new "Gap-resolution additions" section of `plan/BIBLIOGRAPHY.md`.

## Added entries (verified)

| Key | Work | Verification basis |
|-----|------|--------------------|
| D23-B115 | Bothe & Becker, "Künstliche Erregung von Kern-γ-Strahlen," Z. Phys. 66 (1930), 289–306, DOI 10.1007/BF01390908 | Springer link + Cambridge/JSTAGE records |
| D23-B116 | Joliot-Curie & Joliot, "Émission de protons de grande vitesse…," C.R. Acad. Sci. Paris 194 (1932), 273–275 | fr.wikipedia citation + Nesvizhevsky & Villain review (C.R. Physique 18 (2017), 592–600) |
| D23-B117 | Ivanenko & Tamm, "Interaction of Neutrons and Protons," Nature 133 (1934), 981–982 | Ivanenko biography publication list (MSU ISTINA record) |
| D23-B118 | MAUD Committee report "Report by MAUD Committee on the use of Uranium for a Bomb" + companion power report, July 1941, Ministry of Aircraft Production | UK National Archives discovery record; AIP Niels Bohr Library catalog; Trinity College Cambridge archives |
| D23-B119 | Schmidt, "Über die magnetischen Momente der Atomkerne," Z. Phys. 106 (1937), 358–361, DOI 10.1007/BF01338744 | Springer link; independent "Schmidt lines" literature citing T. Schmidt Z. Phys. 106 (1937) 358 |
| D23-B120 | Teller & Ulam, "On Heterocatalytic Detonations I. Hydrodynamic Lenses and Radiation Mirrors," LAMS-1225, 9 March 1951 (declassified) | National Security Archive scan of LAMS-1225; blog.nuclearsecrecy.com document list; OSTI index |
| D23-B121 | Hoyle, "On Nuclear Reactions Occurring in Very Hot Stars. I…," Astrophys. J. Suppl. Ser. 1 (1954), 121–146, DOI 10.1086/190005 | ADS/INSPIRE records |
| D23-B122 | Cook, Fowler, Lauritsen & Lauritsen, "B¹², C¹², and the Red Giants," Phys. Rev. 107 (1957), 508–515, DOI 10.1103/PhysRev.107.508 | DOI resolver + multiple citing reviews |
| D23-B123 | Polikanov et al., "Spontaneous Fission with Abnormally Short Period. Part I," Zh. Eksp. Teor. Fiz. 42 (1962), 1464 (Sov. Phys. JETP 15 (1962), 1019); JINR report Jan 1962, OSTI 4801952 | OSTI record; ZETF citation in Nilsson–Larsson Europhysics News 1976 and Polikanov Usp. Fiz. Nauk 94 (1968) review |
| D23-B124 | Hardy & Towner, "Superallowed 0⁺ → 0⁺ Nuclear β Decays: 2020 Critical Survey…," Phys. Rev. C 102 (2020), 045501, DOI 10.1103/PhysRevC.102.045501 | APS DOI resolver |
| D23-B125 | Cyburt et al., "The JINA REACLIB Database," Astrophys. J. Suppl. Ser. 189 (2010), 240–252 | nucastrodata.org datasets page + JINA VJ citations |
| D23-B126 | Sallaska et al., "STARLIB: A Next-Generation Reaction-Rate Library for Nuclear Astrophysics," ApJS 207 (2013), 18, DOI 10.1088/0067-0049/207/1/18 | IOP DOI resolver |

## Skipped / unverified — do not cite

- **Ivanenko–Polivanov 1939** (Inst-02 PRIMARY SOURCES header, "Ivanenko–Polivanov 1939"): no verifiable publication matching this author pair and date found in multiple targeted searches. Likely refers to a Soviet-journal paper that could not be confirmed; possibly a garbled reference. Substitute added instead: Ivanenko & Tamm, *Nature* 133 (1934), 981–982 (B117), the verified first meson-exchange nuclear-force model. **Do not cite "Ivanenko–Polivanov 1939" until located.**
- **Ward 1941 ("first breeder patent")** (Inst-02 PRIMARY SOURCES header): no patent or publication matching a 1941 Ward breeder-reactor claim could be verified; standard breeder history credits Szilard (1934 patent, B10), Fermi–Szilard reactor patent (US 2,708,656, 1944/1955), and EBR-I (1951 operation). **Unverified — do not cite.**
- **"Schmidt lines" as a work**: resolved to the actual Schmidt 1937 paper (B119); the model itself is standard textbook content (B86 Krane, B79 Caurier).

## Remaining gaps / not bibliographic items

- Facility references (FRIB first beams 2022, SPIRAL2, FAIR, RAON, RIBF, ISOLDE, ESR, CSR, GSI, JINR) are institutions, not publications — no bibliography entry appropriate; consider a Tier-3 institutional line only if desired.
- Bohr's 1944 memorandum to Roosevelt/Churchill (Inst-02 §2.9.3) is covered by B112 (Bohr Collected Works Vol. 9); a standalone declassified-document entry could be added if Part 2b wants one.
- Sloppy key B81 remains unused by design (numbering gap predates this audit); new keys continue at B115.
- JETP page number for B123's English translation (1019) follows the standard ZETF→JETP mapping but the Russian original (ZETF 42, 1464) is the primary citation; verify page if a formal citation is needed.
- NACRE-II (Xu et al. 2013) was not named in the installments; only NACRE (B34), REACLIB (B125), and STARLIB (B126) appear in text and are now all covered.

## Files changed (round 1)

- `plan/BIBLIOGRAPHY.md` — added section "Gap-resolution additions (bibliography audit, 2026-11-24)" with entries B115–B126 before the Usage note.
- `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` — this file (new `audit/` directory created).

No changes to `00_metadata.json`, installments, or other plan files.

---

# ROUND 2 — errata bibliography gaps (2026-11-24)

Scope: the six gaps flagged by `audit/PHYS-D23_AUDIT.md` §D and the Inst-10 Part 15 gap notes, plus the CREX final result. Verified via web search against publisher/APS/Nature/Science/INSPIRE records. Keys appended as **B127–B142** in `plan/BIBLIOGRAPHY.md` ("Gap-resolution additions, round 2"). Errata document: `installments/PHYS-D23-ERRATA-01.md` (E-7).

## Added entries (verified)

| Key | Work | Gap resolved | Verification basis |
|-----|------|--------------|--------------------|
| D23-B127 | Pohl et al., "The Size of the Proton," *Nature* 466 (2010), 213–216, DOI 10.1038/nature09250 | CREMA/muonic atoms (§8.2.2) | nature.com + INSPIRE 860749 |
| D23-B128 | Antognini et al., "Proton Structure from the Measurement of 2S–2P Transition Frequencies of Muonic Hydrogen," *Science* 339 (2013), 417–420, DOI 10.1126/science.1230016 | CREMA follow-up | science.org |
| D23-B129 | GERDA Collab. (Agostini et al.), "Final Results of GERDA on the Search for Neutrinoless Double-β Decay," *PRL* 125 (2020), 252502, DOI 10.1103/PhysRevLett.125.252502 | 0νββ experiments | APS + journal PDF |
| D23-B130 | KamLAND-Zen (Gando et al.), "Search for Majorana Neutrinos Near the Inverted Mass Hierarchy Region with KamLAND-Zen," *PRL* 117 (2016), 082503, DOI 10.1103/PhysRevLett.117.082503 | 0νββ experiments | APS + researchmap |
| D23-B131 | CUORE Collab. (Adams et al.), "Search for Majorana Neutrinos Exploiting Millikelvin Cryogenics with CUORE," *Nature* 604 (2022), 53–58, DOI 10.1038/s41586-022-04497-4 | 0νββ experiments | nature.com + RePEc |
| D23-B132 | EXO-200 (Albert et al.), "Search for Neutrinoless Double-β Decay with the Complete EXO-200 Dataset," *PRL* 123 (2019), 161802, DOI 10.1103/PhysRevLett.123.161802 | 0νββ experiments | APS PDF |
| D23-B133 | Jiang et al., "Unexpected Behavior of Heavy-Ion Fusion Cross Sections at Extreme Sub-Barrier Energies," *PRL* 89 (2002), **052701**, DOI 10.1103/PhysRevLett.89.052701 | deep-sub-barrier hindrance (§10.3.2) | APS/INSPIRE citation chains |
| D23-B134 | Jiang et al., "Influence of Nuclear Structure on Sub-Barrier Hindrance in Ni+Ni Fusion," *PRL* 93 (2004), 012701, DOI 10.1103/PhysRevLett.93.012701 | hindrance phenomenology | APS DOI resolver |
| D23-B135 | Stefanini et al., "Influence of Complex Surface Vibrations on the Fusion of ⁵⁸Ni+⁶⁰Ni," *PRL* 74 (1995), 864–867, DOI 10.1103/PhysRevLett.74.864 | sub-barrier fusion canonical | APS citation records |
| D23-B136 | Jiang et al., "Systematics of Heavy-Ion Fusion Hindrance at Extreme Sub-Barrier Energies," *PRC* 73 (2006), 014613, DOI 10.1103/PhysRevC.73.014613 | hindrance systematics | APS DOI resolver |
| D23-B137 | Kisamori et al., "Candidate Resonant Tetraneutron State Populated by the ⁴He(⁸He,⁸Be) Reaction," *PRL* 116 (2016), 052501, DOI 10.1103/PhysRevLett.116.052501 | tetraneutron (§10.1.1) | APS + PubMed + RIKEN |
| D23-B138 | Jung & Bosch et al., "First Observation of Bound-State β⁻ Decay," *PRL* 69 (1992), 2164–2167, DOI 10.1103/PhysRevLett.69.2164 | bound-state β (§10.5.2; ¹⁶³Dy example) | APS DOI + PubMed |
| D23-B139 | Bosch et al., "Observation of Bound-State β⁻ Decay of Fully Ionized ¹⁸⁷Re…," *PRL* 77 (1996), 5190–5193, DOI 10.1103/PhysRevLett.77.5190 | bound-state β (§10.5.2) | PubMed + APS DOI |
| D23-B140 | Hampel, Stancliffe, Lugaro & Meyer, "The Intermediate Neutron-Capture Process and Carbon-Enhanced Metal-Poor Stars," *ApJ* 831 (2016), 171, DOI 10.3847/0004-637X/831/2/171 | i-process (§10.4.1) | doi.org + Monash record |
| D23-B141 | Woosley, Hartmann, Hoffman & Haxton, "The ν-Process," *ApJ* 356 (1990), 272, DOI 10.1086/168839 | ν-process (§10.4.2) | ADS/NASA NTRS |
| D23-B142 | Adhikari et al. (CREX), "Precision Determination of the Neutral Weak Form Factor of ⁴⁸Ca," *PRL* 129 (2022), 042501, DOI 10.1103/PhysRevLett.129.042501 | CREX final result (§10.3.3) | APS accepted-manuscript PDF |

## Corrections to citations hinted by the audit

- **Jiang hindrance:** the audit/Inst-10 Part-15 note's "PRL 89, 50209 (2002)" has a **wrong page**. Correct: *Phys. Rev. Lett.* **89, 052701 (2002)** (B133).
- **Stefanini PRL 74, 864 (1995)** is real but titled "Influence of Complex Surface Vibrations on the Fusion of ⁵⁸Ni+⁶⁰Ni" — a sub-barrier-fusion/barrier-distribution canonical that *predates* the hindrance phenomenology; not itself a hindrance paper. Hindrance canonicals are B133–B136.
- **Bound-state β:** the installment's ¹⁶³Dy/47 d/ESR example is specifically **Jung & Bosch PRL 69, 2164 (1992)** (B138) — the *first* observation; Bosch PRL 77, 5190 (1996) (B139) is the ¹⁸⁷Re cosmochronometry follow-up. Both are needed.

## Skipped / unverified — do not cite

- **Fission-recycling dedicated reference** (§10.4.2 flag): no single canonical paper verified within scope; the phenomenon remains covered by existing keys B39 (Kratz fission of exotic nuclei) and B36 (r-process review). Flag stands for a future dedicated source if required.
- **Choplin et al., A&A 2021 i-process AGB paper** ("The intermediate neutron capture process — I", A&A, DOI visible at aanda.org/articles/aa/full_html/2021/04/aa40170-20): article confirmed real, but the volume/page assignment could not be confirmed in this pass — **unverified page, do not cite until confirmed**; Hampel et al. 2016 (B140) already covers the i-process gap.
- **Dedicated tetraneutron theory reference**: real candidates exist (e.g., Deltuva chiral-EFT studies, Pieper S. C.) but none was fully verified in this pass; existing ab initio keys B66 (Carlson QMC) and B67 (Holt et al.) already cover the "no bound tetraneutron" theory statement in §10.1.1.
- **AME2020 "~200,000+ input relations" figure** (Inst-05 §4.6.1): unverified — flagged in ERRATA E-5 for reconciliation against the AME2020 paper rather than cited.

## Files changed (round 2)

- `plan/BIBLIOGRAPHY.md` — added "Gap-resolution additions, round 2 (errata audit, 2026-11-24)" with entries B127–B142 before the Usage note.
- `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` — this round-2 section appended.
- `installments/PHYS-D23-ERRATA-01.md` — new authoritative errata document (E-1–E-13).

No changes to audited installment prose (S4: corrections via errata only).

---

# ROUND 3 — re-audit resolution of E-5 (2026-11-24)

The open item in ERRATA E-5 — reconciling the AME2020 input-relation counts — is resolved by consulting the AME2020 Part-I evaluation paper (Huang, Wang, Kondev, Audi & Naimi, *Chinese Physics C* 45, 030002, 2021; added as **D23-B143**):

- **13,812** experimental input data were considered; 5,841 passed quality flags; pre-averaging compressed them to **4,050**; separation of primary/secondary data left **2,201 primary data** (1,135 primary reactions/decays + 1,066 mass-spectrometric measurements) in the weighted least-squares fit, yielding the **2,450** recommended masses.
- Therefore Inst-05 §4.6.1's "~200,000+ experimental input relations" is wrong by ~15× even against the raw input count, and Inst-09 §8.5.2's "~10,000+ input mass relations" is also high (correct order: ~14k raw → ~2.2k primary). Both printed figures are superseded by ERRATA E-5 + this note; audited prose is not rewritten (S4). The ~3,400/~8,700 mass counts in Inst-05 §4.6.1 are likewise superseded (~3,400 ≈ NuDat observed-nuclide count; 2,450 is the AME2020 evaluated-mass count).

Files changed (round 3): `plan/BIBLIOGRAPHY.md` (B143 added); this file. No installment edits.
