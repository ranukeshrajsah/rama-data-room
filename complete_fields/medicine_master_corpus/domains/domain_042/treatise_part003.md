---
title: "DOMAIN 42 — ENDOCRINOLOGY AND METABOLIC MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_042/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
domain: "42 of 100 — Endocrinology and Metabolic Medicine"
status: "IN PROGRESS — Part 003"
preceded_by: "treatise_part001.md (principles + pituitary/thyroid/parathyroid/adrenal survey),"
---
# DOMAIN 42 — ENDOCRINOLOGY AND METABOLIC MEDICINE

## Treatise Part 003: Mechanistic Deep-Dive — Hormone Receptors, Regulatory Axes, and the Adrenal Gland

**Domain:** 42 of 100 — Endocrinology and Metabolic Medicine
**Status:** IN PROGRESS — Part 003
**Preceded by:** treatise_part001.md (principles + pituitary/thyroid/parathyroid/adrenal survey),
treatise_part002.md (metabolic, reproductive, and emergency endocrinology survey)

---

This installment departs from the organ-system survey format of Parts 001–002 and
moves to **mechanistic depth**: the molecular machinery by which hormones act,
the architecture and dynamics of the five classical endocrine axes, and the
functional anatomy of the adrenal gland. Everything that follows here is the
mechanistic substrate on which the disease descriptions of Part 004 and the
pharmacology of Part 005 will rest.

### 10.1 Hormone receptors: molecular detail

Hormones are classified by receptor location into three families: **nuclear
(steroid/thyroid) receptors**, **membrane-bound receptors** (GPCRs, receptor
tyrosine kinases, cytokine receptors), and **membrane channels** (rarely
endocrinologically relevant). Each family generates a characteristic latency,
amplitude, and duration of response, which in turn determines the temporal
signature of endocrine disease.

#### 10.1.1 Nuclear receptors

Steroid and thyroid hormones are lipophilic, circulate bound to transport
proteins, diffuse across the plasma membrane, and bind intracellular receptors
that are themselves transcription factors. The canonical member is the
**nuclear receptor superfamily**, a single evolutionary lineage that includes
receptors for glucocorticoids, mineralocorticoids, androgens, estrogens,
progesterone, thyroid hormone, vitamin D, retinoic acid, and the liver X
receptors that sense cholesterol metabolites.

**Structural architecture.** Every nuclear receptor shares four functional
domains arranged N-terminus to C-terminus:

1. **A/B domain** — the N-terminal transactivation domain (AF-1). It is
   intrinsically disordered, phosphorylated by cell-cycle and signaling
   kinases, and recruits coactivators or corepressors. Its isoforms (generated
   by alternative promoters) explain tissue-selective responses to the same
   hormone.
2. **C domain — DNA-binding domain (DBD).** Contains two zinc-finger motifs
   that recognize specific **hormone response elements (HREs)** in promoter
   regions. Most steroid receptors bind palindromic sequences as **homodimers**;
   thyroid receptors bind inverted repeats (typically as TR/RXR heterodimers);
   estrogen receptors bind ERE half-sites.
3. **D domain — hinge.** Nuclear localization signal and phosphorylation sites.
4. **E domain — ligand-binding domain (LBD).** A helical sandwich whose ligand
   pocket induces a conformational change that repositions **helix 12** from an
   antagonist to an agonist conformation, exposing or masking the AF-2
   transactivation surface. Helix 12 position is the molecular switch that
   makes selective receptor modulators (SERMs, SARMs) possible: the same
   receptor can be agonist in one tissue and antagonist in another because
   cofactor availability differs.

**Mechanism of action.** Unliganded receptors are typically cytoplasmic,
complexed with chaperone proteins (HSP90, HSP70, p23, FKBP51). Ligand binding
releases the chaperone, exposes the nuclear localization signal, and the
receptor dimerizes and translocates to the nucleus. There it binds DNA and
recruits **coactivators** (SRC/p160 family, CBP/p300 histone acetyltransferases,
methyltransferases) that remodel chromatin and recruit RNA polymerase II — or
**corepressors** (NCoR, SMRT) with histone deacetylase activity that silence
target genes. Hormone-receptor complexes typically produce a biphasic
transcriptional response: rapid induction (minutes to an hour) of direct
target genes, followed by a slower secondary wave of genes regulated by the
first wave's protein products. This explains the latency of steroid hormone
effects — cortisol's metabolic effects take hours, while its vascular effects
are faster because some targets are pre-primed.

**The specific receptors.**

- **Thyroid hormone receptor (TRα1/α2, TRβ1/β2).** TRβ2 is enriched in the
  hypothalamus and pituitary, which is why it mediates the negative feedback
  that sets TSH. TRα predominates in heart and bone; TRβ predominates in liver
  and kidney. This distribution explains why **thyroid hormone resistance
  syndromes** caused by TRβ mutations spare the heart (patients are not
  thyrotoxic despite high T4) while **TRα-mutated** patients have severe cardiac
  and neurological disease. Thyroid receptors heterodimerize obligatorily with
  retinoid X receptors (RXR). Ligand-bound TR activates genes; unliganded TR
  actively **represses** them via corepressors, so hypothyroidism is not
  merely absence of stimulation but active transcriptional silencing.
  T3 is the active ligand; T4 binds weakly. A second, rapid, non-genomic
  signaling pathway operates through membrane integrin αvβ3 and the PI3K/MAPK
  cascade, accounting for the minutes-timescale cardiac and neuronal effects
  of T3 that cannot be explained by transcription.
- **Glucocorticoid receptor (GRα/GRβ).** GRα is the transcriptionally active
  isoform; GRβ is a dominant-negative splice variant whose relative abundance
  rises in glucocorticoid resistance. GR is expressed in nearly every cell,
  which is why cortisol has pleiotropic effects. Ligand binding produces two
  mechanistically distinct effects: **transactivation** of metabolic genes
  (gluconeogenic enzymes PEPCK/G6Pase, lipolytic enzymes) and **transrepression**
  of inflammatory genes (NF-κB, AP-1) — the latter is the basis of
  glucocorticoid anti-inflammatory therapy, and it explains why
  anti-inflammatory doses can be achieved at lower exposures than
  immunosuppressive doses. Some tissues express **11β-HSD1**, which converts
  inactive cortisone back to active cortisol intracellularly — hepatic,
  adipose, and brain 11β-HSD1 activity effectively amplifies local glucocorticoid
  exposure independent of plasma cortisol. This is central to the "cortisol
  metabolism" theory of metabolic syndrome.
- **Mineralocorticoid receptor (MR).** Despite its name, MR binds aldosterone
  and cortisol with equal affinity. Tissue specificity is enforced
  enzymatically: epithelial tissues of the distal nephron, colon, and salivary
  glands express **11β-hydroxysteroid dehydrogenase type 2 (11β-HSD2)**, which
  oxidizes cortisol to inactive cortisone, leaving aldosterone — which is not
  a substrate — as the only available ligand. When 11β-HSD2 fails (apparent
  mineralocorticoid excess from licorice or 11β-HSD2 deficiency), cortisol
  activates MR and produces hypertension with hypokalemia — a disease
  phenocopy of primary aldosteronism. MR also functions as a glucocorticoid
  receptor in the **hippocampus** (which lacks 11β-HSD2) and in vascular
  smooth muscle, mediating cortisol's effects on memory and vascular tone.
- **Androgen receptor (AR).** Ligands include testosterone and the more
  potent DHT (5α-reductase product). AR has a polymorphic **CAG repeat** in
  exon 1: expansion beyond ~40 repeats causes Kennedy disease/spinobulbar
  muscular atrophy; shorter repeats correlate with prostate cancer risk. AR
  signaling in androgen-sensitive tissues drives prostate, muscle, and
  erythropoietic effects; 5α-reductase type 2 deficiency produces ambiguous
  genitalia at birth with normal testosterone.
- **Estrogen receptors (ERα, ERβ).** ERα mediates the classic uterine,
  breast, and bone effects; ERβ is enriched in ovary, prostate, and
  vascular endothelium. ERs heterodimerize and also interact with growth
  factor receptors via membrane-associated ER pools — the basis of
  tamoxifen's mixed agonist/antagonist profile. Aromatase (CYP19A1) converts
  androgens to estrogens in adipose tissue, placenta, and brain; increased
  aromatization in obesity elevates estrogen and contributes to
  endometrial cancer risk.
- **Progesterone receptor (PR-A/PR-B).** PR-B is the full-length activator;
  PR-A can inhibit PR-B and mediate proliferative uterine effects. PR
  crosstalk with ER underlies hormonal contraception and menopausal HRT
  design.

**Clinical consequences of receptor biology.**

- **Hormone resistance syndromes** (e.g., androgen insensitivity, thyroid
  hormone resistance) occur when receptor function is impaired; serum hormone
  levels are high and target-organ effects absent — the diagnostic signature
  is elevated hormone with a tissue phenotype of deficiency.
- **Selective receptor modulators** (tamoxifen, raloxifene, bazedoxifene,
  bicalutamide, enzalutamide, mifepristone) exploit tissue-specific cofactor
  landscapes; understanding cofactor expression is prerequisite to predicting
  drug effects.
- **Receptor isoform ratios** (GRα/GRβ, ERα/ERβ) are emerging biomarkers of
  glucocorticoid sensitivity and breast cancer prognosis.
- **Post-translational modification** — phosphorylation, SUMOylation,
  acetylation — of receptors and cofactors means signaling output depends on
  the cell's metabolic and inflammatory state, not just ligand concentration.

#### 10.1.2 Membrane receptors: GPCRs, RTKs, and cytokine receptors

Peptide and catecholamine hormones cannot cross the membrane; they bind cell-
surface receptors that transduce the signal inward. Three structural classes
account for nearly all endocrine membrane signaling.

**G protein–coupled receptors (GPCRs).** The largest receptor family in the
body. Endocrine-relevant GPCRs include:

- **Thyrotropin receptor (TSHR)** — unique in being a GPCR whose natural
  ligand is a glycoprotein hormone. TSH binding activates Gs → adenylyl
  cyclase → cAMP → PKA → CREB, driving thyroid follicular growth and
  hormone synthesis. TSHR is also the target of **TSH-receptor antibodies**
  in Graves' disease (stimulating antibodies → hyperthyroidism) and in some
  cases of autoimmune hypothyroidism (blocking antibodies → atrophic
  hypothyroidism). Somatic TSHR mutations cause toxic adenomas and
  non-autoimmune congenital hyperthyroidism.
- **Luteinizing hormone/chorionic gonadotropin receptor (LHCGR)** —
  constitutively active mutations cause male-limited precocious puberty
  (familial male-limited precocious puberty / testotoxicosis); inactivating
  mutations cause Leydig cell hypoplasia and 46,XY DSD.
- **FSH receptor (FSHR)** — inactivating mutations cause hypergonadotropic
  hypogonadism/ovarian dysgenesis; activating mutations cause ovarian
  hyperstimulation independent of FSH (e.g., spontaneous ovarian
  hyperstimulation syndrome).
- **Growth hormone releasing hormone receptor (GHRHR)** — mutations cause
  isolated GH deficiency.
- **GnRH receptor (GnRH-R)** — the only GPCR known to signal primarily
  through Gq/11 rather than Gs/Gi; its pulsatile activation is required for
  gonadotrope function (continuous exposure desensitizes it — the basis of
  GnRH agonist therapy in prostate cancer, endometriosis, and precocious
  puberty). The receptor's unusual pharmacology — brief pulses maintain
  signaling, sustained exposure causes internalization and desensitization —
  is exploited therapeutically.
- **Receptors for parathyroid hormone (PTH1R)** — a GPCR coupled to both
  Gs (cAMP) and Gq (IP3/DAG/Ca²⁺), making it a dual-effector receptor.
  PTH1R loss-of-function causes Blomstrand chondrodysplasia (lethal);
  gain-of-function causes Jansen metaphyseal chondrodysplasia
  (PTH-independent hypercalcemia).
- **FSH/LH downstream effectors** — in the gonad, LH activates the steroidogenic
  acute regulatory protein (StAR) pathway via cAMP/PKA and ERK1/2;
  FSH enhances Sertoli/granulosa support of gametogenesis.
- **Vasoactive intestinal peptide (VIP), CRH receptors (CRHR1/CRHR2),
  somatostatin receptors (SSTR2/3/5), ghrelin receptor (GHSR), leptin's
  indirectly-GPCR-like actions** (leptin is class I cytokine receptor, see
  below), **oxytocin receptor**, **prolactin's effects via dopamine D2
  receptors** on lactotrophs, **calcitonin receptor** (in bone, via cAMP to
  inhibit resorption), and the **GIP/GLP-1 receptors** (class B GPCRs) that
  mediate incretin effects on β-cells and gastric emptying.

**G protein signaling mechanics.** Ligand-bound GPCR activates heterotrimeric
G proteins: Gαs stimulates adenylyl cyclase; Gαi inhibits it; Gαq/11 activates
phospholipase Cβ; Gα12/13 activates Rho pathways. Each Gα activates its
second-messenger cascade and the intrinsic GTPase (often accelerated by RGS
proteins) terminates the signal. **β-arrestins** bind phosphorylated receptors
to terminate G-protein signaling and simultaneously scaffold MAPK and other
pathways — so " arrestin-biased" ligands produce distinct cellular responses
from "G-protein-biased" ligands (a principle now exploited in drug design,
e.g., biased agonists at μ-opioid and GLP-1 receptors).

**Receptor tyrosine kinases (RTKs).** Single-pass transmembrane receptors with
intrinsic tyrosine kinase activity. Endocrine-relevant RTKs include:

- **Insulin receptor (IR)** and **IGF-1 receptor** — a heterotetramer
  (two α-subunits with disulfide bonds to two β-subunits); insulin binding
  triggers β-subunit autophosphorylation, then IRS-1/2 phosphorylation,
  PI3K–Akt (glucose uptake, glycogen synthesis, protein synthesis), and
  Ras–MAPK (mitogenic) arms. Insulin resistance in T2DM is often a defect in
  this post-receptor signaling cascade (IRS-1 serine phosphorylation →
  SOCS-mediated degradation) rather than receptor loss. IGF-1R signaling
  mediates GH's somatic effects and is amplified in acromegaly; IGF-1R
  inhibitors (linsitinib, xentuzumab) are investigated in acromegaly and
  cancer.
- **Leptin receptor (Ob-Rb)** — technically a class I cytokine receptor using
  JAK2/STAT3 (see below) but functionally an RTK-family energy sensor.
  Leptin's hypothalamic effects (satiety via POMC neurons, hunger suppression
  of AgRP/NPY neurons) flow through JAK2-STAT3 and PI3K-Akt; leptin resistance
  in obesity is post-receptor.
- **EGFR (ERBB1)** and related ERBB receptors — mediate EGF/epidermal growth
  effects; relevant to thyroid, breast, and ovarian pathology; TSH and EGF
  signaling intersect in thyrocytes.
- **VEGFR** — angiogenesis signaling; hypervascular goiter and Graves'
  orbitopathy involve VEGF overexpression.
- **FGFR** family — fibroblast growth factors; FGF19/FGF21 are endocrine
  metabolic hormones (FGF19 suppresses bile acid synthesis post-prandially;
  FGF21 promotes ketogenesis and browning of adipose tissue; both are
  investigated for metabolic disease).
- **PDGFR** — platelet-derived growth factor; relevant to gonadal and
  pituitary tumors.

**Cytokine receptors and JAK-STAT signaling.** Class I cytokine receptors
(leptin, growth hormone, prolactin indirectly, IL-6 family) lack intrinsic
kinase activity but are pre-associated with **Janus kinases (JAK1/JAK2/
TYK2)**. Ligand binding brings receptor-associated JAKs into proximity,
triggering trans-autophosphorylation and recruitment of STAT transcription
factors (STAT3/STAT5 for GH and leptin; STAT1/2 for interferons; STAT6 for
IL-4/IL-13). STATs dimerize, translocate to the nucleus, and drive gene
transcription. Negative regulators — SOCS proteins and protein tyrosine
phosphatases — limit duration. **GH acts almost entirely through JAK2-STAT5b**
(GH receptor → JAK2 → STAT5 → IGF-1 transcription in liver, plus direct
STAT5 effects on muscle/bone growth plates). Leptin acts through JAK2-STAT3
in hypothalamic arcuate neurons. Prolactin's lactotroph autocrine/paracrine
regulation also uses JAK-STAT. The JAK-STAT pathway is druggable: JAK
inhibitors (tofacitinib, ruxolitinib, baricitinib) are used for inflammatory
disease and, increasingly, for cytokine-driven endocrine-adjacent conditions;
ruxolitinib is studied in myelofibrosis and graft-versus-host disease.

#### 10.1.3 Second-messenger systems: detail

- **cAMP–PKA–CREB.** The most common endocrine second-messenger system.
  Gs-coupled receptors activate adenylyl cyclase (AC1–AC9 isoforms) to make
  cAMP from ATP; cAMP activates **protein kinase A (PKA)** by releasing its
  regulatory subunits; PKA phosphorylates CREB and other substrates. cAMP is
  degraded by **phosphodiesterases (PDE3, PDE4, PDE8)** — tissue-specific PDE
  isoforms determine signal duration and compartmentalization. Downstream
  targets include glycogen phosphorylase (catecholamines, glucagon),
  hormone-sensitive lipase (lipolysis), and CREB-mediated transcription of
  PEPCK/G6Pase (glucagon, cortisol, thyroid hormone interactions). The
  cAMP pathway underlies TSHR, LHCGR, glucagon receptor, β-adrenergic, PTH1R
  (Gs arm), ACTH receptor, and GIP/GLP-1 receptors. Drugs targeting PDE4
  (roflumilast) and PDE5 (sildenafil — though primarily vascular) exploit
  this system.
- **Phospholipase C–IP3–DAG–PKC–Ca²⁺.** Gq-coupled receptors activate PLCβ,
  which cleaves membrane PIP₂ into **IP3** (releases Ca²⁺ from ER stores via
  IP3R) and **DAG** (activates PKC isoforms). Ca²⁺ binds calmodulin and
  activates CaMK; PKC phosphorylates diverse substrates. This pathway
  underlies α1-adrenergic vasoconstriction, TRH→TSH (partial), GnRH→LH/FSH,
  AVP→V2 (partial — V2 is primarily Gs), and thrombin signaling. The
  Ca²⁺-calcineurin-NFAT axis links calcium signals to T-cell and
  endocrine-cell gene transcription.
- **PI3K–Akt–mTOR.** RTK (insulin, IGF-1, leptin partially) and GPCR
  (via Gβγ) signaling activate PI3K, which generates PIP₃ and recruits
  **Akt (PKB)**; Akt phosphorylates and inactivates GSK3 (promoting
  glycogen synthesis and cell survival), activates mTOR (protein
  synthesis and growth), and promotes GLUT4 translocation to the membrane —
  the molecular core of insulin action. Akt also phosphorylates FoxO
  transcription factors, sequestering them in the cytoplasm and
  suppressing gluconeogenic gene expression. Insulin resistance is often
  a defect in IRS→PI3K→Akt coupling.
- **Ca²⁺ signaling.** Beyond IP3-mediated release, voltage-gated and
  ligand-gated Ca²⁺ channels, store-operated CRAC channels, and
  Ca²⁺-ATPases generate oscillatory Ca²⁺ signals that encode frequency and
  amplitude information. In β-cells, glucose metabolism (ATP/ADP ratio →
  KATP channel closure → membrane depolarization → VGCC opening → Ca²⁺
  influx → insulin granule exocytosis) is the canonical endocrine
  Ca²⁺ mechanism. In parathyroid cells, low Ca²⁺ sensed by the CaSR
  (a GPCR) triggers PTH release; CaSR is the primary calcium sensor
  and its loss-of-function causes familial hypocalciuric hypercalcemia
  (FHH) — a key differential for primary hyperparathyroidism.
- **JAK-STAT** (detailed above) for cytokine/class I receptors.
- **TGF-β superfamily pathways** — distinct from JAK-STAT: activin,
  inhibin, AMH, BMPs signal through **serine/threonine kinase receptors**
  (type I + type II), which phosphorylate SMAD proteins (R-SMADs 1/5/8
  or 2/3) that complex with SMAD4 and translocate to the nucleus.
  In the gonad, **activin A** (from granulosa/Sertoli cells) amplifies
  FSH receptor expression and supports spermatogenesis; **inhibin B**
  selectively binds activin receptors and neutralizes activin, providing
  the negative feedback that makes inhibin B a marker of Sertoli/granulosa
  cell mass; **AMH** from Sertoli (male) and granulosa (female) cells
  causes Müllerian duct regression and is the biochemical marker of
  ovarian reserve. SMAD-independent (non-canonical) TGF-β signaling via
  MAPK and PI3K adds complexity.

**Cross-talk and compartmentalization.** Second-messenger systems are not
isolated: cAMP activates EPAC (a Rap GEF) independently of PKA;
Ca²⁺/PKC can inhibit or potentiate cAMP responses; scaffold proteins
(AKAPs) tether PKA to specific substrates; β-arrestin scaffolds separate
MAPK from cAMP. The same hormone (e.g., PTH) produces different responses
in bone vs kidney because the receptor couples differently in different
cell types. Understanding this compartmentalization is essential for
predicting drug effects and interpreting hormone resistance.

### 10.2 The classical endocrine axes: architectural detail

#### 10.2.1 Hypothalamic–pituitary–adrenal (HPA) axis

**Hypothalamus.** The paraventricular nucleus (PVN) integrates circadian,
stress, and metabolic signals. **Corticotropin-releasing hormone (CRH)**
is a 41-amino-acid peptide that is the primary secretagogue for ACTH;
**arginine vasopressin (AVP)** co-secreted from PVN magnocellular neurons
acts synergistically at CRHR1/V1b receptors on corticotrophs — AVP
potentiates CRH effects and is disproportionately important during
chronic stress, when AVP output rises and CRH output falls (a pattern
seen in depression and Cushing's). PVN CRH neurons receive input from
brainstem noradrenergic (locus coeruleus), limbic (amygdala/hippocampus),
and circumventricular inputs.

**Pituitary.** Corticotrophs (basophils) synthesize **proopiomelanocortin
(POMC)**, a ~266-amino-acid precursor cleaved by prohormone convertase 1/3
into **ACTH (1–39)** plus β-lipotropin, and by PC2 into **α-MSH** and
**β-endorphin**. ACTH is the only POMC product essential for adrenal
steroidogenesis; α-MSH drives melanocortin (pigmentation) effects;
β-endorphin contributes to stress analgesia. Corticotrophs express
MC2R (ACTH receptor on adrenal), glucocorticoid receptors (for feedback),
and CRHR1. Pulsatile ACTH secretion follows an ultradian rhythm (~hourly
pulses) superimposed on the circadian pattern.

**Adrenal cortisol synthesis.** The fasciculata converts cholesterol to
cortisol through:

1. **StAR** (steroidogenic acute regulatory protein) transports cholesterol
   into mitochondria — rate-limiting for all steroidogenesis.
2. **CYP11A1 (P450scc)** converts cholesterol → pregnenolone.
3. Pregnenolone → progesterone → **17α-hydroxyprogesterone** (via
   CYP17A1's 17α-hydroxylase activity — but in the fasciculata, CYP17A1
   has only 17α-hydroxylase, NOT 17,20-lyase, so no androgen synthesis
   occurs here).
4. 17α-OHP → **11-deoxycortisol** via **CYP21A2 (21-hydroxylase)**.
5. 11-deoxycortisol → **cortisol** via **CYP11B1 (11β-hydroxylase)**.

**Critical enzyme distinction:** CYP11B1 (11β-hydroxylase) produces cortisol
in fasciculata; CYP11B2 (aldosterone synthase) produces aldosterone in
glomerulosa and also performs the 11β-hydroxylation, 18-hydroxylation, and
18-oxidation steps unique to aldosterone. Both enzymes are 95% identical
but have different regulatory control: CYP11B1 is ACTH-driven (fasciculata);
CYP11B2 is RAAS-driven (glomerulosa). CYP21A2 (21-hydroxylase) is
required for BOTH cortisol and aldosterone synthesis — deficiency causes
**congenital adrenal hyperplasia** with cortisol AND often aldosterone
failure.

**11β-HSD system.** Cortisol and cortisone are interconvertible:
**11β-HSD1** (unidirectional, reductase) converts cortisone → cortisol in
liver, adipose, brain, gonads — amplifying local glucocorticoid exposure;
**11β-HSD2** (unidirectional, dehydrogenase) converts cortisol → cortisone
in mineralocorticoid target tissues (kidney, colon, salivary) to protect MR
from cortisol. Licorice (glycyrrhetinic acid) inhibits 11β-HSD2 → apparent
mineralocorticoid excess.

**Diurnal rhythm.** Cortisol follows a robust circadian pattern driven by
the suprachiasmatic nucleus (SCN): **cortisol awakening response (CAR)**
—a sharp rise ~30–45 min after waking—peak around 08:00 (highest
~30–45 min after peak ACTH), decline through the day, nadir ~midnight.
This rhythm is generated by SCN→PVN glutamatergic signaling and is
synchronized to light-dark cycle. Disrupted rhythms (shift work, jet lag,
sleep deprivation) impair metabolic and immune function.

**Negative feedback.** Cortisol binds GR at three levels:

- **Fast feedback** (minutes): cortisol inhibits CRH release and ACTH
  secretion directly — the "fast" limb.
- **Intermediate feedback** (hours): cortisol suppresses POMC transcription
  in corticotrophs.
- **Slow feedback** (days): chronic hypercortisolism suppresses PVN CRH
  neurons and pituitary corticotrophs, causing adrenal atrophy.

Feedback is proportional, not threshold: cortisol levels set the "gain" of
the axis. In Cushing's disease, the feedback threshold is reset upward —
the adenoma is relatively resistant to cortisol suppression. In Addison's,
loss of cortisol removes feedback → ACTH rises → hyperpigmentation
(α-MSH from POMC) — the diagnostic signature.

**Stress response.** Acute stress (surgery, trauma, hypoglycemia, infection)
activates the HPA axis within minutes: hypothalamic CRH → pituitary ACTH →
adrenal cortisol → metabolic mobilization (gluconeogenesis, lipolysis,
proteolysis), immunosuppression, and cardiovascular support. Chronic stress
→ sustained cortisol → metabolic syndrome features, central adiposity,
immune dysregulation, hippocampal damage (memory impairment).

**Clinical correlations.** Cushing's syndrome = loss of feedback set-point
(pituitary adenoma, ectopic ACTH, adrenal tumor, exogenous steroids).
Addison's = primary adrenal failure with loss of both cortisol AND
aldosterone feedback (ACTH rises → hyperpigmentation). Secondary adrenal
insufficiency (pituitary) → cortisol loss but aldosterone preserved
(aldosterone is RAAS-driven, not ACTH-dependent in adults). Waterhouse-
Friderichsen syndrome = bilateral adrenal hemorrhage → acute adrenal
crisis. Critical illness-related corticosteroid insufficiency (CIRCI) =
relative adrenal insufficiency in sepsis/critical illness — controversial
entity, may reflect tissue-level cortisol resistance rather than absolute
deficiency.

#### 10.2.2 Hypothalamic–pituitary–thyroid (HPT) axis

**Hypothalamus.** TRH (thyrotropin-releasing hormone) is a tripeptide
(pGlu-His-Pro-NH₂) produced by PVN neurons; also acts as neuromodulator
in CNS. TRH → TRHR1 (GPCR, Gq-coupled) on thyrotrophs → IP3/DAG/Ca²⁺ +
cAMP → TSH release. TRH also stimulates prolactin release (explaining
hyperprolactinemia in primary hypothyroidism and TRH-secreting tumors).

**Pituitary.** Thyrotrophs (basophils, ~5% of pituitary cells) produce
TSH — a heterodimer of α-subunit (shared with LH/FSH/hCG) and β-subunit
(TSHβ, unique). TSH binds TSHR on thyroid follicular cells → Gs-cAMP →
thyroid hormone synthesis and secretion. TSH has a serum half-life of
~1 hour and a log-linear dose-response: small TSH changes produce large
T4 changes. TSH is exquisitely sensitive to negative feedback — T4/T3
suppress TSH at both hypothalamic (TRH suppression) and pituitary levels.

**Thyroid hormone synthesis.** Thyrocytes:

1. **NIS** (sodium-iodide symporter) concentrates iodide from blood.
2. **TPO** (thyroid peroxidase) oxidizes iodide, organifies it onto
   tyrosine residues of thyroglobulin (TG), couples iodotyrosines to form
   T4 (tetraiodothyronine) and T3 (triiodothyronine) — stored in colloid.
3. TSH stimulates endocytosis of TG colloid, proteolysis releases T4/T3.
4. **Deiodinases** convert T4 → T3 (active) or T4 → rT3 (inactive):
   - **DIO1** — liver, kidney; converts T4 → T3 (outer ring deiodination).
   - **DIO2** — brain, pituitary, brown fat, skeletal muscle; converts T4
     → T3 locally — critical for pituitary feedback (local T3 generation
     means pituitary "sees" T4 through DIO2).
   - **DIO3** — placenta, fetal tissue, brain; converts T4 → rT3 and T3 →
     T2 (inner ring deiodination) — inactivates thyroid hormone.
   - rT3 accumulates in illness ("low T3 syndrome" / "euthyroid sick
     syndrome") — DIO3 upregulation and DIO1 downregulation in critical
     illness.
5. T4:T3 ratio ~20:1 in serum; T3 is ~10× more potent but shorter half-life
   (~1 day vs ~7 days for T4).

**Negative feedback.** T4/T3 (converted to T3 intracellularly by DIO2)
bind TRβ2 in hypothalamic TRH neurons and pituitary thyrotrophs →
suppress TRH and TSH. Feedback operates at both levels: TRH suppression
reduces TSH pulsatility; direct pituitary suppression reduces TSH amplitude.
The log-linear relationship means TSH is the most sensitive marker of
thyroid status.

**Thyroid hormone action.** Nuclear TRs regulate genes for:

- Basal metabolic rate (Na⁺/K⁺-ATPase subunits, mitochondrial enzymes)
- Cardiac contractility and heart rate (β-adrenergic receptor upregulation)
- Thermogenesis (UCP1/2/3 uncoupling proteins in brown fat)
- Cholesterol metabolism (LDL receptor upregulation — explains
  hypercholesterolemia in hypothyroidism)
- Bone turnover (both formation and resorption)
- CNS development (critical in fetal/neonatal period — cretinism if
  untreated)

Membrane effects (integrin αvβ3, PI3K/MAPK) produce rapid cardiac and
neural effects. Tissue-specific deiodinase expression means different
organs see different effective T3 levels — explaining why hypothyroid
patients may have normal TSH but tissue-level hypothyroidism in specific
organs (e.g., cardiac DIO2 polymorphisms).

**Clinical correlations.** Primary hypothyroidism: thyroid failure → TSH
rises → goiter or atrophy; secondary: pituitary failure → TSH low/normal
with low T4; tertiary: hypothalamic → TSH low, T4 low, TRH high. Graves':
TSHR antibodies stimulate → TSH suppressed, T4/T3 high, goiter, orbitopathy.
Hashimoto's: autoimmune lymphocytic infiltration → progressive failure.
Subclinical hypothyroidism: TSH elevated (4.5–10) with normal T4 — often
no symptoms, treat if TSH >10 or symptomatic. Thyroid storm/myxedema
coma: extreme states of dysregulation.

#### 10.2.3 Hypothalamic–pituitary–gonadal (HPG) axis

**Hypothalamus.** GnRH is a decapeptide produced by ~2,000 neurons in the
preoptic area; these neurons migrate from olfactory placode during
embryogenesis (Kallmann syndrome = failed migration → anosmia +
hypogonadotropic hypogonadism). GnRH release is **pulsatile** (~every
60–120 min in adults); pulsatility is essential — continuous GnRH exposure
desensitizes pituitary gonadotrophs (basis of GnRH agonist therapy).
Kisspeptin neurons (KNDy neurons — kisspeptin/neurokinin B/dynorphin)
upstream of GnRH integrate metabolic (leptin, insulin), stress, and
reproductive signals; kisspeptin stimulates GnRH release. Leptin is
required for pubertal onset — leptin-deficient patients have delayed
puberty; kisspeptin agonists are experimental for hypogonadism.

**Pituitary.** Gonadotrophs produce **LH** and **FSH** — heterodimers
sharing α-subunit with TSH but distinct β-subunits. LH is pulsatile
(follows GnRH pulses with amplification); FSH is more tonic. LH:FSH
ratio varies by sex and cycle phase. Receptors: LHCGR (constitutively
active mutations → precocious puberty; inactivating → Leydig hypoplasia),
FSHR (inactivating → gonadal dysgenesis; activating → spontaneous OHSS).

**Gonads.**

- **Testis — Leydig cells:** LH → StAR → cholesterol → pregnenolone →
  progesterone → 17α-OHP → androstenedione → **testosterone** (via 17β-
  HSD). Testosterone → DHT (5α-reductase type 2) and estradiol
  (aromatase CYP19A1). Leydig cells also produce small amounts of
  progesterone, 17α-OHP, and estradiol.
- **Testis — Sertoli cells:** FSH → supports spermatogenesis via
  inhibin B, AMH (prepubertal), androgen-binding protein (ABP) which
  concentrates testosterone in seminiferous tubules. Sertoli cells are
  the site of spermatogenesis (sperm production takes ~74 days).
- **Ovary — theca cells:** LH → androgen synthesis (androstenedione,
  testosterone) — theca cells lack aromatase.
- **Ovary — granulosa cells:** FSH + aromatase → convert theca-derived
  androgens to **estradiol**; granulosa cells also produce progesterone
  (post-ovulation, luteinized) and inhibin B, activin A, AMH.

**Sex steroid feedback.**

- **Estradiol** is the dominant feedback signal in females: negative
  feedback at hypothalamus/pituitary during follicular phase; **positive
  feedback** at mid-cycle (estradiol >200 pg/mL sustained) triggers LH
  surge → ovulation. Progesterone provides negative feedback in luteal
  phase.
- **Testosterone** provides negative feedback in males (aromatized to
  estradiol for hypothalamic/pituitary feedback; DHT for some peripheral
  effects). Inhibin B provides selective negative feedback on FSH.
- **Activin A** stimulates FSH; **inhibin B** neutralizes activin;
  **AMH** inhibits follicular recruitment (ovarian reserve marker).
- **SHBG** (sex hormone–binding globulin) binds testosterone and
  estradiol; liver produces SHBG; insulin/androgens suppress SHBG
  (explaining low SHBG in insulin resistance/PCOS); thyroid hormone
  increases SHBG; estrogens increase SHBG. Only ~2% of testosterone is
  free (bioavailable); SHBG-bound is inactive.

**Pulsatility and cycle dynamics.** GnRH pulses → LH pulses. In females,
the cycle is ~28 days: follicular phase (FSH-driven follicle growth,
estrogen rise) → ovulation (LH surge) → luteal phase (progesterone
dominance) → menses. Anovulation = absent LH surge. PCOS = arrested
follicular development with persistent estrogen without progesterone
feedback → unopposed estrogen → endometrial hyperplasia risk.

**Clinical correlations.** Hypogonadotropic hypogonadism (Kallmann,
prader-willi, functional hypothalamic amenorrhea, pituitary disease) →
low gonadotropins + low sex steroids. Hypergonadotropic hypogonadism
(Klinefelter, Turner, testicular/ovarian failure) → high gonadotropins +
low steroids. PCOS = functional hypothalamic-pituitary-ovarian
 dysregulation + ovarian androgen excess + insulin resistance. Precocious
puberty = premature activation of HPG axis (central) or gonadal
steroidogenesis (peripheral). Delayed puberty = constitutional vs
pathologic. Male factor infertility = Sertoli/sperm production defects
(FSH/inhibin B axis) vs Leydig/testosterone defects (LH axis).

#### 10.2.4 Growth hormone axis

**Hypothalamus.** Two opposing hypothalamic regulators:

- **GHRH** (growth hormone–releasing hormone) — 44-amino-acid peptide from
  arcuate nucleus; stimulates somatotrophs via GHRHR (Gs-cAMP). GHRH
  neurons are suppressed by somatostatin and activated by ghrelin.
- **Somatostatin (SST)** — 14/28-amino-acid peptide from periventricular
  nucleus; inhibits somatotrophs via SSTR2/SSTR5 (Gi-cAMP inhibition).
  SST tone is dominant — somatotrophs are "released" from inhibition
  rather than actively stimulated. SST also inhibits GH, TSH, PRL, and
  insulin/glucagon secretion.

Net GH output = GHRH drive minus SST tone, modulated by ghrelin (a
GH-secretagogue that also stimulates appetite via hypothalamic GHSR) and
feedback. GH secretion is **pulsatile** — highest during deep slow-wave
sleep (first sleep cycle), exercise, stress, hypoglycemia; lowest during
daytime rest. Pulsatility matters: continuous GH exposure causes less
anabolic effect and more insulin resistance than pulsatile.

**Pituitary.** Somatotrophs (~50% of pituitary cells) produce GH — a
191-amino-acid protein with two disulfide bonds. GH binds GH receptor
(GHR) on liver, muscle, bone, adipose → JAK2-STAT5 → IGF-1 transcription.
GH also has direct effects (lipolysis, insulin resistance) independent of
IGF-1.

**IGF-1.** Liver is the major source (GH → GHR → STAT5 → IGF-1 gene);
muscle, bone, cartilage also produce IGF-1 locally. IGF-1 is a 70-amino-
acid peptide that circulates bound to **IGFBP-3** (binding protein) and
**ALS** (acid-labile subunit) — the ternary complex extends half-life to
~15 hours. IGF-1 mediates most GH growth effects: chondrocyte proliferation
(growth plate), osteoblast activity, muscle protein synthesis, and
negative feedback on hypothalamus/pituitary (long-loop feedback).
IGF-1 also has insulin-like metabolic effects (but 100× weaker than insulin
and no hypoglycemia at physiologic levels because IGFBPs buffer it).

**Feedback loops.**

- **Short loop:** GH → GHR on somatotroph → inhibits GH secretion.
- **Long loop:** IGF-1 → hypothalamic/pituitary → inhibits GHRH and GH.
- **Ultra-short loop:** somatostatin autoregulation.

In acromegaly, GH/IGF-1 feedback is reset upward — the tumor is
relatively resistant to IGF-1 suppression, like Cushing's corticotroph
adenoma's cortisol resistance.

**Clinical correlations.** GH deficiency: childhood → short stature,
delayed bone age, increased fat; adult → decreased muscle mass, increased
fat, reduced exercise capacity, impaired quality of life, increased CV
risk. Diagnosis: peak GH <1 ng/mL on two stimulation tests (arginine,
glucagon, GHRH+arginine) or IGF-1 below age-adjusted reference. Treatment:
recombinant GH (somatropin) — daily subcutaneous; monitor IGF-1 to
mid-normal range. Gigantism (childhood GH excess before epiphyseal
closure) → excessive height; acromegaly (adult) → acral enlargement,
prognathism, enlarged hands/feet, organomegaly, insulin resistance,
hypertension, sleep apnea, colon cancer risk. Diagnosis: elevated IGF-1
+ failure of GH suppression on OGTT (GH should suppress to <1 ng/mL;
in acromegaly GH paradoxically rises or stays >1). Treatment: surgery
(transsphenoidal), somatostatin analogs (octreotide/lanreotide),
GH receptor antagonist (pegvisomant), dopamine agonists (cabergoline —
weak), radiation (for residual tumor).

#### 10.2.5 Prolactin axis

**Hypothalamus.** Dopamine (from arcuate nucleus, tuberoinfundibular
pathway) is the primary prolactin-inhibiting factor (PIF) — acts on D2
receptors on lactotrophs to suppress PRL. TRH stimulates PRL release
(explains hyperprolactinemia in hypothyroidism). VIP, serotonin, oxytocin
(suckling reflex), and stress stimulate PRL.

**Pituitary.** Lactotrophs (~15–20% of pituitary cells) produce PRL —
a 199-amino-acid protein, the only anterior pituitary hormone not under
a releasing-hormone control (default is inhibition). PRL has short-loop
feedback: PRL → hypothalamus → increases dopamine → suppresses PRL.

**Physiologic prolactin.** Suckling → sensory nerve → hypothalamus →
dopamine decrease → PRL surge → milk production. Stress, exercise, sleep,
orgasm → PRL elevation (physiologic). Prolactin also has immunomodulatory,
metabolic, and behavioral effects.

**Clinical correlations.** Hyperprolactinemia causes: galactorrhea,
amenorrhea/oligomenorrhea (PRL suppresses GnRH → hypogonadism),
infertility, decreased libido, osteoporosis (hypoestrogenism),
headache/visual field defects (macroadenoma mass effect). Causes:
prolactinoma (most common pituitary adenoma, ~40%), drugs (antipsychotics
— dopamine antagonists; metoclopramide; SSRIs less commonly; verapamil;
estrogens), hypothyroidism (TRH stimulation), renal failure (decreased
clearance), stalk effect (disconnection → dopamine can't reach
lactotrophs → "pseudoprolactinoma"), stress, seizures.
Diagnosis: single morning PRL level (avoid stress/trauma); if >200 ng/mL
in presence of macroadenoma → almost certainly prolactinoma; if 25–100
with macroadenoma → likely stalk effect (PRL from stalk compression is
usually <100). Treatment: dopamine agonists (cabergoline preferred —
longer half-life, better tolerated; bromocriptine alternative) normalize
PRL in ~80–90% of microadenomas and ~60–70% of macroadenomas; surgery
for drug-resistant; radiation for aggressive. PRL >500 ng/mL with
macroadenoma = aggressive tumor needing multimodal therapy.

### 10.3 The adrenal gland: functional anatomy and steroidogenesis detail

The adrenal gland sits atop each kidney, ~4–5 g per gland, with two
functionally distinct parts: the **cortex** (outer 80%, steroidogenesis)
and **medulla** (inner 20%, catecholamines). The cortex is organized in
three concentric zones, each producing a different steroid class.

#### 10.3.1 Zona glomerulosa — aldosterone

The outermost zone produces **aldosterone** — the principal
mineralocorticoid. Regulation is **RAAS-driven**, not ACTH-driven:

1. **Renin** released by juxtaglomerular (granular) cells of the afferent
   arteriole in response to: decreased renal perfusion pressure,
   decreased NaCl at macula densa, β1-adrenergic stimulation.
2. Renin cleaves angiotensinogen → **angiotensin I**.
3. ACE (angiotensin-converting enzyme) converts angiotensin I →
   **angiotensin II**.
4. Angiotensin II binds **AT1R** on glomerulosa cells → activates
   aldosterone synthase (CYP11B2) and StAR → aldosterone secretion.
5. Angiotensin II also causes vasoconstriction and aldosterone-mediated
   Na⁺ retention → volume expansion → negative feedback on renin.

**Aldosterone effects** (via MR in principal cells of distal nephron/
collecting duct): increases ENaC (epithelial Na⁺ channel) and Na⁺/K⁺-ATPase
→ Na⁺ reabsorption, K⁺ secretion; increases ROMK (renal outer medullary
K⁺ channel) → K⁺ wasting; increases H⁺ secretion → metabolic alkalosis.
Aldosterone also has non-renal effects (cardiac fibrosis, vascular
remodeling, inflammation).

**Clinical correlations.** Primary aldosteronism (Conn's syndrome):
autonomous aldosterone → hypertension + hypokalemia + metabolic alkalosis;
causes: aldosterone-producing adenoma (APA), bilateral adrenal
hyperplasia (BAH), adrenal carcinoma, glucocorticoid-remediable
aldosteronism (GRA — chimeric CYP11B1/CYP11B2 gene). Diagnosis:
aldosterone-renin ratio (ARR) screening → confirmatory testing →
CT/MRI localization → adrenal vein sampling. Secondary aldosteronism:
RAAS activation (renovascular hypertension, heart failure, cirrhosis,
nephrotic syndrome) → aldosterone high but renin also high. Apparent
mineralocorticoid excess: 11β-HSD2 deficiency or inhibition (licorice)
→ cortisol activates MR → hypertension + hypokalemia. Addison's: cortisol
+ aldosterone loss → hyponatremia, hyperkalemia, hypotension. Cushing's:
cortisol excess → mild hypokalemia (cortisol's weak MR agonism when
11β-HSD2 saturated) + hypertension.

#### 10.3.2 Zona fasciculata — cortisol

The middle zone produces **cortisol** — the principal glucocorticoid.
Regulation is **ACTH-driven** (HPA axis above). Fasciculata cells are
large, lipid-rich, and arranged in columns; they express CYP17A1 with
ONLY 17α-hydroxylase activity (no 17,20-lyase) → no androgen synthesis.

**Cortisol synthesis:** cholesterol → pregnenolone → progesterone →
17α-OHP → 11-deoxycortisol → **cortisol** (via CYP21A2 then CYP11B1).

**Cortisol effects:**

- **Metabolic:** gluconeogenesis (PEPCK, G6Pase upregulation),
  glycogen synthesis, lipolysis (adipose), proteolysis (muscle) →
  hyperglycemia, central adiposity, muscle wasting.
- **Anti-inflammatory:** transrepression of NF-κB/AP-1 → inhibits
  cytokines, prostaglandins, histamine; stabilizes lysosomal membranes;
  reduces vascular permeability. Basis of glucocorticoid therapy for
  inflammation, allergy, autoimmune disease.
- **Immunosuppressive:** inhibits T-cell activation, NK cells, antibody
  production; redistributes lymphocytes.
- **Cardiovascular:** permissive effect on catecholamines (upregulates
  β-adrenergic receptors), maintains vascular tone.
- **Skeletal:** inhibits osteoblasts, stimulates osteoclasts → osteoporosis.
- **CNS:** affects mood, memory (hippocampal GR), sleep.
- **Fluid/electrolyte:** weak mineralocorticoid activity (11β-HSD2
  protects kidney; excess cortisol saturates → hypokalemia).

**Cortisol metabolism:** Cortisol is metabolized by 11β-HSD1 (recycling)
and hepatic A-ring reductases (5α/5β) to tetrahydrocortisol/tetrahydro-
cortisone, then conjugated and excreted in urine. **Urinary free cortisol
(24h)** measures unbound cortisol; **late-night salivary cortisol**
exploits the circadian nadir (normally low at midnight; elevated in
Cushing's). **Dexamethasone suppression test:** dexamethasone (potent
synthetic glucocorticoid) suppresses ACTH/cortisol in normal; failure to
suppress → Cushing's.

#### 10.3.3 Zona reticularis — adrenal androgens

The innermost cortical zone produces **DHEA** and **DHEA-S** — weak
androgens. Fasciculata and reticularis share CYP17A1 but reticularis
additionally expresses **17,20-lyase** activity → converts 17α-OHP →
androstenedione and 17α-OH-pregnenolone → DHEA. DHEA is sulfated by
**SULT2A1** → **DHEA-S** (the most abundant steroid in circulation,
~10× cortisol levels).

**DHEA/DHEA-S characteristics:** produced almost exclusively by adrenal
(90%+); declines with age ("adrenopause" — DHEA-S peaks in 20s, declines
~2%/year); weak androgenic activity (must convert to testosterone/
estrogen peripherally); proposed roles in immune function, bone health,
libido, stress resilience — evidence for supplementation is mixed.
ACTH stimulates DHEA-S (explains elevated DHEA-S in CAH and adrenal
tumors). DHEA-S is a marker of adrenal androgen production — elevated in
CAH, adrenal carcinoma, Cushing's; low in Addison's and adrenal
insufficiency.

**Androstenedione** (the immediate precursor) can convert to testosterone
(peripheral 17β-HSD) and estrone (aromatase) — contributes to hirsutism
in CAH and virilization in adrenal tumors.

#### 10.3.4 Medulla — catecholamines

The adrenal medulla contains **chromaffin cells** — modified post-
ganglionic sympathetic neurons that receive preganglionic cholinergic
input from splanchnic nerves. They synthesize and secrete
**catecholamines** — primarily **epinephrine** (~80%) and some
**norepinephrine** (~20%).

**Synthesis:** tyrosine → L-DOPA (tyrosine hydroxylase, rate-limiting) →
dopamine (DOPA decarboxylase) → norepinephrine (dopamine β-hydroxylase)
→ epinephrine (**phenylethanolamine N-methyltransferase, PNMT** —
methylates NE to EPI using SAM as methyl donor). PNMT is induced by
**cortisol** from the adjacent fasciculata (high local cortisol via portal
circulation) — explaining why medulla makes mostly epinephrine (not
norepinephrine) and why cortisol excess increases catecholamine output.

**Catecholamine receptors:**

- **α1** (Gq): vasoconstriction, smooth muscle contraction.
- **α2** (Gi): presynaptic inhibition, insulin suppression.
- **β1** (Gs): cardiac contractility/chronotropy, renin release.
- **β2** (Gs): bronchodilation, vasodilation (muscle), glycogenolysis,
  lipolysis, insulin secretion.
- **β3** (Gs): lipolysis, thermogenesis.

**Physiologic responses:** epinephrine = "fight or flight" — increased
heart rate/contractility, bronchodilation, glycogenolysis, lipolysis,
vasoconstriction (skin/splanchnic) + vasodilation (muscle/brain),
mydriasis, sweating. Norepinephrine = primarily vasoconstriction +
increased cardiac output (less metabolic effect).

**Clinical correlations.** Pheochromocytoma/paraganglioma: catecholamine-
secreting tumors of chromaffin cells → episodic hypertension, headache,
palpitations, sweating, pallor/anxiety. Diagnosis: plasma free
metanephrines (E and NE metabolites — more sensitive than catecholamines
because tumors continuously secrete metanephrines) or 24h urine
fractionated metanephrines. Treatment: alpha-blockade first (phenoxy-
benzamine/doxazosin — prevent unopposed alpha vasoconstriction when beta
blockade given first → hypertensive crisis), then beta-blockade, then
surgery. Neuroblastoma = pediatric sympathetic chain tumor (catecholamine
secreting). Carcinoid syndrome = serotonin (not catecholamine) excess
from enterochromaffin cells — different entity but similar episodic
flushing presentation.

### 10.4 Tables: receptor–second messenger map and axis summary

**Table 10.A — Hormone receptor classes and second messengers**

| Hormone | Receptor class | Second messenger | Primary target tissue |
|---------|---------------|------------------|----------------------|
| TSH | GPCR (TSHR) | cAMP/PKA | Thyroid follicular cells |
| T3/T4 | Nuclear (TRα/β) | Direct transcription + membrane αvβ3 | All tissues |
| Cortisol | Nuclear (GR) | Direct transcription | All tissues |
| Aldosterone | Nuclear (MR) | Direct transcription | Kidney, colon, salivary |
| Testosterone/DHT | Nuclear (AR) | Direct transcription | Prostate, muscle, bone |
| Estradiol | Nuclear (ERα/β) | Direct transcription + membrane | Uterus, breast, bone |
| Progesterone | Nuclear (PR) | Direct transcription | Uterus, breast, brain |
| Insulin | RTK (IR) | IRS→PI3K→Akt + MAPK | Muscle, adipose, liver |
| IGF-1 | RTK (IGF-1R) | IRS→PI3K→Akt + MAPK | Growth plate, muscle |
| GH | Cytokine receptor (GHR) | JAK2→STAT5 | Liver (IGF-1), bone |
| Prolactin | Cytokine receptor (PRLR) | JAK2→STAT5 | Breast, gonads |
| Leptin | Cytokine receptor (Ob-Rb) | JAK2→STAT3 + PI3K | Hypothalamus, pituitary |
| ACTH | GPCR (MC2R) | cAMP/PKA | Adrenal fasciculata |
| PTH | GPCR (PTH1R) | cAMP + IP3/DAG/Ca²⁺ | Bone, kidney |
| LH/FSH | GPCR (LHCGR/FSHR) | cAMP + IP3/DAG | Gonads |
| GnRH | GPCR (GnRH-R) | IP3/DAG/Ca²⁺ (Gq) | Gonadotrophs |
| GHRH | GPCR (GHRHR) | cAMP/PKA | Somatotrophs |
| Somatostatin | GPCR (SSTR2/5) | Gi→↓cAMP | Somatotrophs, thyrotrophs |
| TRH | GPCR (TRHR) | IP3/DAG/Ca²⁺ | Thyrotrophs, lactotrophs |
| CRH | GPCR (CRHR1) | cAMP/PKA | Corticotrophs |
| AVP | GPCR (V1b/V2) | cAMP (V2) + IP3 (V1b) | Pituitary, kidney |
| GLP-1 | GPCR (GLP-1R) | cAMP/PKA + Ca²⁺ | β-cells, GI tract |
| GIP | GPCR (GIPR) | cAMP/PKA | β-cells, adipose |
| Ghrelin | GPCR (GHSR) | Gq→IP3/DAG + GH secretion | Hypothalamus, stomach |
| Oxytocin | GPCR (OXTR) | IP3/DAG/Ca²⁺ | Myometrium, breast |
| Dopamine | GPCR (D2) | Gi→↓cAMP | Lactotrophs (PIF) |
| CaSR | GPCR (CaSR) | Gq→IP3 + Gi→↓cAMP | Parathyroid, kidney |
| Activin/Inhibin | Ser/Thr kinase (ACVR) | SMAD2/3→SMAD4 | Gonads |
| AMH | Ser/Thr kinase (AMHR2) | SMAD1/5/8 | Müllerian ducts |
| EPO | Cytokine receptor (EPOR) | JAK2→STAT5 | Bone marrow erythroid |
| TGF-β | Ser/Thr kinase (TGFBR) | SMAD2/3 | Many tissues |

**Table 10.B — Axis summary: stimulus → gland → hormone → target → feedback**

| Axis | Hypothalamic factor | Pituitary hormone | Peripheral hormone | Primary targets | Feedback |
|------|--------------------|--------------------|--------------------|-----------------|----------|
| HPA | CRH + AVP | ACTH | Cortisol | Liver, muscle, immune, bone | Cortisol→GR→hypothalamus/pituitary |
| HPT | TRH | TSH | T4/T3 | All tissues (metabolism) | T3→TRβ2→hypothalamus/pituitary |
| HPG | GnRH (pulsatile) | LH + FSH | Testosterone/Estradiol/Progesterone | Gonads, secondary sex organs | Sex steroids→hypothalamus/pituitary; inhibin→FSH |
| GH | GHRH − Somatostatin | GH | IGF-1 | Liver, bone, muscle | IGF-1→long loop; GH→short loop |
| PRL | Dopamine (inhibition) | PRL | (PRL itself) | Breast, gonads | PRL→dopamine short loop |
| RAAS | Renin (kidney) | — | Aldosterone | Kidney, colon | Ang II→AT1R; Na⁺/K⁺ feedback |

### 10.5 Synthesis: why mechanisms matter clinically

Every endocrine disease is a perturbation of these mechanisms:

- **Hormone excess** = increased production (tumor, hyperplasia),
  decreased clearance (renal failure, enzyme deficiency), increased
  sensitivity (thyrotoxicosis from TSHR antibodies), or exogenous
  administration (steroid-induced Cushing's).
- **Hormone deficiency** = decreased production (gland destruction,
  enzyme deficiency, pituitary/hypothalamic failure), increased
  clearance, or receptor resistance.
- **Axis dysregulation** = loss of feedback set-point (Cushing's,
  acromegaly, thyrotoxicosis) or loss of pulsatility (GnRH
  desensitization, hypothalamic amenorrhea).
- **Tissue-level effects** = altered receptor expression, cofactor
  availability, deiodinase activity, or binding proteins — explaining
  why serum hormone levels may not predict tissue response.

The mechanistic framework in this part provides the substrate for the
disease-specific deep-dives of Parts 004–005 (diabetes, lipid disorders,
obesity, thyroid/parathyroid/adrenal disorders, reproductive
endocrinology, pituitary/growth disorders, calcium/phosphate, and
endocrine emergencies), which detail the clinical presentation,
diagnosis, and management of each condition at greater length.

---

**Next installment (now written):** Parts 004 and 005 deepen the metabolic
and endocrine disease catalog — Part 004 covers diabetes deep-dive (T1DM
autoimmune destruction, T2DM progression, LADA/MODY/secondary,
complications grading, insulin types, monitoring, hypoglycemia), lipid
disorders (familial hypercholesterolemia, combined hyperlipidemia,
hypoalphalipoproteinemia, treatment), obesity endocrinology (leptin
resistance, hypothalamic circuits, GLP-1 physiology, anti-obesity drugs,
bariatric mechanisms), and thyroid disorders (Hashimoto's, Graves');
Part 005 covers parathyroid disorders, adrenal disorders (Addison's,
Cushing's, pheochromocytoma), reproductive endocrinology (PCOS, POI,
hypogonadism, menstrual disorders), pituitary disorders, growth
disorders, calcium/phosphate disorders, and endocrine emergencies (DKA,
HHS, thyroid storm, myxedema coma, adrenal crisis).

