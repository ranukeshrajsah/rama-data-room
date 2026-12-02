---
title: "DOMAIN 23 — HEMATOPATHOLOGY AND BLOOD DISORDERS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_023/treatise_part004.md
document_type: treatise
last_reviewed: 2026-11-30
department: "V — Pathology and Disease Mechanisms"
domain: 23 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 004 (deepening pass)"
blueprint_reference: "`blueprint/department_05_pathology.md` (Department V overview)"
---
# DOMAIN 23 — HEMATOPATHOLOGY AND BLOOD DISORDERS

## Treatise on the Biology, Pathology and Clinical Medicine of Blood

**Department:** V — Pathology and Disease Mechanisms
**Domain:** 23 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 004 (deepening pass)
**Blueprint reference:** `blueprint/department_05_pathology.md` (Department V overview)

---

## TREATISE — PART 004: CLINICAL HEMATOLOGY IN DEPTH

Part 003 established the diagnostic methodology; this installment applies it to clinical decision-making. Where Part 002 surveyed the diseases and Part 003 detailed the laboratory pillars, Part 004 works through the clinical algorithms: the complete anemia workup, the hemolysis panel, iron studies, B12/folate deficiency, the full transfusion medicine protocol, and the detailed management of hemoglobinopathies and myeloproliferative neoplasms. The emphasis throughout is on the reasoning sequence — which test, in what order, and what each result rules in or out.

---

## 37. THE COMPLETE ANEMIA WORKUP ALGORITHM

### 37.1 The three questions every anemia workup must answer

Anemia is defined as hemoglobin below the reference range (WHO: <13 g/dL men, <12 g/dL women; many labs use <14/<12). The workup is not "find the cause" in one step but a structured elimination of three possibilities:

1. **Is the anemia real?** — exclude pseud anemia (hemodilution in pregnancy, heart failure, cirrhosis; spurious results from lipemia or cold agglutinins).
2. **What is the mechanism?** — decreased production, increased destruction, or blood loss.
3. **Which specific disease?** — the morphologic and laboratory signature.

### 37.2 Step 1: CBC indices and reticulocyte count

The CBC provides the first stratification. **Red cell indices** — MCV (size), MCH (hemoglobin content), MCHC (concentration), RDW (size variation) — narrow the differential before any further test:

| Index pattern | Differential |
|---------------|--------------|
| Microcytic (MCV <80) | Iron deficiency, thalassemia trait, anemia of chronic disease (late), sideroblastic, lead poisoning |
| Normocytic (MCV 80–100) | Acute blood loss, hemolysis, anemia of chronic disease, marrow failure, early iron/B12 deficiency |
| Macrocytic (MCV >100) | B12/folate deficiency, alcohol, liver disease, hypothyroidism, reticulocytosis (hemolysis/blood loss), drugs (hydroxyurea, methotrexate, AZT), MDS, aplastic anemia |

**RDW** (red cell distribution width) measures anisocytosis quantitatively: high RDW with microcytosis suggests iron deficiency (mixed microcytic/normocytic population); normal RDW with microcytosis suggests thalassemia trait (uniformly small cells). This single index often distinguishes iron deficiency from thalassemia trait before iron studies are even drawn.

**Reticulocyte count** divides the workup into two arms:

- **Reticulocytosis (corrected retic index >2, or absolute retic >100,000/µL):** the marrow is responding → hemolysis or acute blood loss. Proceed to hemolysis workup (Chapter 38).
- **Reticulocytopenia (corrected retic index <2):** the marrow is not responding → production problem. Proceed to indices-driven workup.

### 37.3 Step 2: production-defect workup (reticulocytopenic anemia)

For the reticulocytopenic arm, the indices guide the next test:

**Microcytic reticulocytopenic anemia:**
- Iron studies first: ferritin, serum iron, TIBC/transferrin saturation, sTfR (soluble transferrin receptor — elevated in iron deficiency and thalassemia, normal in ACD).
- If iron studies normal/high → thalassemia screen (Hb electrophoresis/HPLC, hemoglobin A2/F quantification, alpha-globin gene deletion PCR).
- If iron deficient → search for the source: menstrual blood loss, GI blood loss (colonoscopy, endoscopy), malabsorption (celiac serology), dietary deficiency, chronic inflammation.
- If sideroblastic → lead level, alcohol history, medications (isoniazid, linezolid), myelodysplasia workup.

**Macrocytic reticulocytopenic anemia:**
- B12 and folate levels (with MMA and homocytosis confirmation).
- If B12/folate normal → alcohol history, liver function tests, TSH, medication review (hydroxyurea, methotrexate, AZT, valproate, phenytoin), reticulocyte count again (is the "macrocytosis" actually reticulocytosis?), and if persistent unexplained → marrow biopsy for MDS/aplastic anemia.

**Normocytic reticulocytopenic anemia:**
- Anemia of chronic disease panel: ferritin (often normal/high despite functional iron deficiency), CRP/ESR, albumin, renal function (EPO deficiency in CKD), endocrine (TSH, testosterone), marrow biopsy if unexplained.

### 37.4 Step 3: hemolytic workup (reticulocytosis arm)

If the reticulocyte index is elevated, the anemia is hemolytic or hemorrhagic — see Chapter 38 for the complete hemolysis panel. Key distinction: hemolysis (intrinsic RBC defect or antibody-mediated) vs blood loss (which self-corrects with reticulocytosis but requires source identification).

### 37.5 Step 4: marrow evaluation

Marrow biopsy is indicated when:
- The anemia is unexplained after the noninvasive workup.
- Pancytopenia is present (marrow failure, infiltration, MDS).
- Suspected myelodysplasia, aplastic anemia, myeloma, lymphoma, or leukemia.
- Reticulocytopenia persists despite corrected B12/folate/iron.

### 37.6 The complete anemia algorithm as a flowchart

```
Anemia (Hgb below reference)
│
├─ Pseud anemia? (hemodilution, spurious) → repeat CBC, clinical context
│
├─ CBC indices + reticulocyte index
│   │
│   ├─ RETICULOCYTOSIS (>2) → Hemolysis workup (Ch 38)
│   │   ├─ DAT positive → Immune hemolysis (warm/cold AIHA)
│   │   ├─ DAT negative + schistocytes → Microangiopathy (TTP/DIC)
│   │   ├─ DAT negative + normal morphology → Enzyme defect (G6PD, PK)
│   │   ├─ DAT negative + spherocytes → Hereditary spherocytosis
│   │   ├─ DAT negative + sickle cells → Sickle cell
│   │   └─ DAT negative + target cells → Thalassemia/Hb variant
│   │
│   └─ RETICULOCYTOPENIA (<2) → Production workup
│       │
│       ├─ Microcytic → Iron studies → Ferritin/TSAT/sTfR
│       │   ├─ Iron deficient → Source workup (GI, menstrual, malabsorption)
│       │   ├─ Iron normal + microcytic → Thalassemia screen (HbA2, genetic)
│       │   ├─ Iron high → Sideroblastic (lead, alcohol, drugs, MDS)
│       │   └─ Unexplained → Marrow biopsy
│       │
│       ├─ Macrocytic → B12/folate → MMA, homocysteine
│       │   ├─ B12 low → Source workup (pernicious, malabsorption, diet)
│       │   ├─ Folate low → Source workup (diet, malabsorption, drugs)
│       │   ├─ Both normal → Alcohol, liver, drugs, TSH, reticulocyte recheck
│       │   └─ Persistent unexplained → Marrow biopsy (MDS, aplastic)
│       │
│       └─ Normocytic → ACD workup (ferritin, CRP, renal, endocrine)
│           └─ Unexplained → Marrow biopsy
```

---

## 38. HEMOLYSIS WORKUP IN DETAIL

### 38.1 The hemolysis panel

Hemolysis is premature RBC destruction. The diagnostic panel:

- **Reticulocyte count** — elevated (marrow response).
- **LDH (lactate dehydrogenase)** — elevated in intravascular hemolysis and severe extravascular hemolysis.
- **Haptoglobin** — decreased or absent in hemolysis (it binds free hemoglobin; consumed during hemolysis).
- **Indirect (unconjugated) bilirubin** — elevated (heme → biliverdin → bilirubin).
- **Urine hemosiderin** — positive in chronic intravascular hemolysis (paroxysmal nocturnal hemoglobinuria).
- **Peripheral smear** — the morphology is the key: spherocytes, schistocytes, sickle cells, target cells, bite cells, acanthocytes, elliptocytes.
- **DAT (direct antiglobulin test, Coombs)** — detects antibody/complement on RBC surface; distinguishes immune from non-immune hemolysis.

### 38.2 DAT-positive hemolysis (immune hemolytic anemia)

**Warm AIHA (IgG-mediated):** DAT positive for IgG (± C3d); extravascular hemolysis (splenic macrophages remove IgG-coated RBCs); spherocytes on smear; associated with lymphoproliferative disorders (CLL, lymphoma), SLE, drugs (penicillin, methyldopa, fludarabine), and idiopathic. Treatment: corticosteroids first-line, rituximab second-line, splenectomy for refractory.

**Cold agglutinin disease (IgM-mediated):** DAT positive for C3d (IgM elutes at 37°C, leaves C3d); intravascular or extravascular hemolysis in cold; acrocyanosis (Raynaud-like); associated with Mycoplasma pneumoniae (post-infectious) and lymphoproliferative disorders. Treatment: rituximab, complement inhibitors (sutimlimab), avoid cold.

**Paroxysmal cold hemoglobinuria (PCH):** rare, IgG-mediated, biphasic hemolysin (Donath–Landsteiner antibody); post-infectious in children, associated with syphilis historically.

**Drug-induced immune hemolysis:** penicillin-type (hapten), methyldopa-type (autoantibody), cefotetan-type (immune complex); DAT positive; resolves with drug withdrawal.

**Alloimmune hemolysis:** transfusion reaction, hemolytic disease of newborn (anti-Rh in Rh-negative mother carrying Rh-positive fetus).

### 38.3 DAT-negative hemolysis (non-immune)

When DAT is negative, the hemolysis is intrinsic to the RBC or extrinsic non-immune:

- **Membrane defects:** hereditary spherocytosis (osmotic fragility test, EMA flow cytometry), hereditary elliptocytosis, hereditary stomatocytosis.
- **Enzyme defects:** G6PD deficiency (episodic oxidative hemolysis — Heinz bodies, bite cells; triggered by fava beans, sulfa drugs, infections), pyruvate kinase deficiency (chronic hemolysis, splenomegaly), other rare enzyme defects (hexokinase, G6PD Mediterranean variant).
- **Hemoglobinopathies:** sickle cell disease (sickle cells, Howell–Jolly bodies), thalassemia (target cells, basophilic stippling, microcytosis), unstable hemoglobins (Heinz bodies).
- **Microangiopathy:** TTP, DIC, HUS, malignant hypertension, HELLP — schistocytes + thrombocytopenia + hemolysis; ADAMTS13 activity for TTP.
- **PNH (paroxysmal nocturnal hemoglobinuria):** acquired GPI-anchor deficiency → complement-mediated intravascular hemolysis; flow cytometry for CD55/CD59 on RBCs and neutrophils; urine hemosiderin; associated with aplastic anemia/MDS; eculizumab (complement C5 inhibitor) is transformative.
- **March hemoglobinuria:** mechanical hemolysis in feet during prolonged running; self-limited.
- **Burns:** direct thermal RBC damage.
- **Infections:** malaria (RBC invasion), babesiosis, clostridial sepsis (massive hemolysis), leptospirosis (Weil disease).

### 38.4 The hemolysis workup algorithm

```
Suspected hemolysis (anemia + reticulocytosis + LDH↑ + haptoglobin↓)
│
├─ DAT (Coombs)
│   │
│   ├─ DAT POSITIVE
│   │   ├─ IgG warm → Warm AIHA (steroids, rituximab)
│   │   ├─ C3d cold → Cold agglutinin (rituximab, sutimlimab)
│   │   ├─ Drug-induced → Stop drug
│   │   └─ Alloimmune → Transfusion reaction, HDN
│   │
│   └─ DAT NEGATIVE → Peripheral smear morphology
│       │
│       ├─ Spherocytes → Hereditary spherocytosis (osmotic fragility, EMA)
│       ├─ Schistocytes → Microangiopathy (TTP, DIC, HUS) → ADAMTS13, coagulation
│       ├─ Sickle cells → Sickle cell disease
│       ├─ Target cells + microcytosis → Thalassemia/Hb variant (electrophoresis)
│       ├─ Heinz bodies + bite cells → G6PD deficiency (G6PD assay)
│       ├─ Acanthocytes → Abetalipoproteinemia, liver disease
│       ├─ Elliptocytes → Hereditary elliptocytosis
│       └─ Normal morphology → PNH (flow CD55/CD59), PK deficiency, march hemoglobinuria
│
└─ If still unexplained → Osmotic fragility, G6PD level, PK level, hemoglobin electrophoresis, PNH flow
```

---

## 39. IRON STUDIES AND IRON DISORDERS IN DETAIL

### 39.1 The iron studies panel

Iron status is assessed by a panel, not a single test, because each test has limitations:

| Test | What it measures | Interpretation |
|------|-----------------|----------------|
| **Ferritin** | Storage iron (acute-phase reactant) | Low = iron deficiency; high = iron overload or inflammation |
| **Serum iron** | Circulating iron | Low in deficiency and ACD; high in overload and recent intake |
| **TIBC (total iron binding capacity)** | Transferrin's iron-carrying capacity | Elevated in iron deficiency (transferrin upregulates); low in ACD |
| **Transferrin saturation (TSAT)** | Serum iron / TIBC × 100 | <16% = iron deficiency; >45% = overload risk; 20–50% normal |
| **sTfR (soluble transferrin receptor)** | Tissue iron demand | Elevated in iron deficiency AND thalassemia; normal in ACD |
| **Hepcidin** | Master iron regulator | Low in iron deficiency and ACD-with-inflammation paradox; high in ACD and iron overload |
| **Reticulocyte hemoglobin (Ret-He, CHr)** | Iron available for new RBCs | Low = iron-deficient erythropoiesis; used for monitoring iron therapy |
| **ZPP (zinc protoporphyrin)** | Iron-starved heme synthesis | Elevated in iron deficiency; research/clinical utility |

### 39.2 Iron deficiency anemia: diagnosis and workup

**Diagnosis:** microcytic, hypochromic anemia + low ferritin (<30 ng/mL is diagnostic; 30–100 is gray zone) + low TSAT (<16%) + elevated sTfR. RDW typically elevated (anisocytosis from mixed populations).

**The critical principle: iron deficiency in an adult is a symptom, not a diagnosis.** The workup must identify the source:

- **Men and postmenopausal women:** GI blood loss is the leading cause — colonoscopy and upper endoscopy are mandatory; celiac serology; consider angiodysplasia, Meckel's diverticulum, gastric/colon cancer, NSAID use, H. pylori.
- **Menstruating women:** menstrual blood loss is the usual cause; quantify (pads/tampons, cycle length); consider fibroids, adenomyosis, IUD, bleeding disorders (vWD — check if heavy bleeding out of proportion).
- **Children:** dietary deficiency, malabsorption (celiac), milk protein allergy (occult blood loss), lead poisoning.
- **Malabsorption:** celiac disease (anti-tTG, anti-DGP antibodies), atrophic gastritis, bariatric surgery, Helicobacter pylori.

**Treatment:** oral iron (ferrous sulfate 325 mg daily or every other day — alternate-day dosing improves absorption and tolerability); IV iron (iron sucrose, ferric carboxymaltose) for malabsorption, intolerance, or need for rapid repletion; treat the underlying cause.

### 39.3 Anemia of chronic disease (anemia of inflammation)

**Mechanism:** chronic inflammation → IL-6 → hepatic hepcidin production → hepcidin binds ferroportin → blocks iron export from enterocytes and macrophages → iron trapped in storage (high ferritin) but unavailable for erythropoiesis → functional iron deficiency. Also: shortened RBC lifespan, blunted EPO response, direct marrow suppression.

**Laboratory pattern:** normocytic or mildly microcytic anemia + normal/high ferritin + low/normal TSAT + elevated CRP/ESR + elevated hepcidin. The key distinction from iron deficiency: ferritin is normal or high (not low), and sTfR is normal (not elevated).

**Treatment:** treat the underlying disease; EPO for renal failure; transfusion for severe symptoms; IV iron may help selected patients (functional iron deficiency with low TSAT despite high ferritin).

### 39.4 Iron overload disorders

**Hereditary hemochromatosis:** HFE gene mutations (C282Y homozygous is the classic; H63D compound heterozygotes less severe). Excess intestinal iron absorption → parenchymal iron deposition → cirrhosis, diabetes ("bronze diabetes"), cardiomyopathy, hypogonadism, arthropathy. Diagnosis: elevated ferritin + TSAT >45% + HFE genetic testing + liver biopsy or MRI for iron quantification. Treatment: therapeutic phlebotomy (remove blood until ferritin normalizes).

**Transfusion-related iron overload:** chronic transfusion (thalassemia major, sickle cell, MDS) → each unit of PRBC contains ~200–250 mg iron; the body has no iron excretion mechanism → iron accumulates → cardiac siderosis (restrictive cardiomyopathy, arrhythmias), endocrine failure (diabetes, hypothyroidism, hypogonadism), liver fibrosis. Chelation is essential (see Chapter 44 for agents).

**Secondary iron overload:** ineffective erythropoiesis (thalassemia intermedia, MDS) → increased iron absorption even without transfusion; chronic liver disease; porphyria cutanea tarda; African iron overload (dietary).

### 39.5 Sideroblastic anemia

Rings of iron granules around erythroid precursor nuclei — mitochondrial iron accumulation due to defective heme synthesis. Causes: lead poisoning (inhibits ferrochelatase and ALA dehydratase), alcohol, isoniazid, chloramphenicol, vitamin B6 deficiency, copper deficiency, myelodysplasia (MDS with ring sideroblasts — SF3B1 mutation), congenital sideroblastic anemias (X-linked ALAS2, autosomal forms). Treatment: remove the toxin (chelation for lead, stop the drug, B6 supplementation); transfusion support; transplant for severe congenital forms.

---

## 40. VITAMIN B12 AND FOLATE DEFICIENCY IN DETAIL

### 40.1 The megaloblastic mechanism

B12 (cobalamin) and folate are both required for **DNA synthesis** — specifically for thymidine and purine biosynthesis. Their deficiency impairs DNA replication in rapidly dividing cells (erythroid precursors most affected) → nuclear maturation arrest while cytoplasmic maturation continues → **megaloblastic** cells (large, immature nuclei with mature cytoplasm). The result is ineffective erythropoiesis (precursors die in marrow → low reticulocyte count despite macrocytosis) and intramedullary hemolysis.

### 40.2 B12 absorption and deficiency causes

B12 absorption requires: dietary B12 (animal products only — meat, dairy, eggs) → gastric acid releases it → binds R-protein (haptocorrin) → pancreatic proteases in duodenum release it → binds intrinsic factor (IF, produced by parietal cells) → IF-B12 complex absorbed in terminal ileum via cubilin receptors.

**Deficiency causes:**
- **Pernicious anemia** — autoimmune destruction of parietal cells → no intrinsic factor → malabsorption; anti-IF and anti-parietal cell antibodies; associated with other autoimmune diseases (thyroiditis, vitiligo, type 1 diabetes); neurological complications are the distinguishing feature.
- **Gastric causes** — atrophic gastritis, gastrectomy, gastric bypass.
- **Intestinal causes** — celiac disease, Crohn's disease (terminal ileum), tropical sprue, bacterial overgrowth, fish tapeworm (Diphyllobothrium latum), pancreatic insufficiency.
- **Dietary** — strict veganism without supplementation (rare in developed countries, common in developing).
- **Drug-induced** — metformin (reduces IF-B12 binding), PPIs (reduce acid-dependent absorption), nitrous oxide (inactivates B12), colchicine.
- **Congenital** — Imerslund-Gräsbeck syndrome (IF receptor defect), transcobalamin deficiency.

### 40.3 Folate deficiency causes

Folate (folic acid) is absorbed in the jejunum; deficiency causes:
- **Dietary** — green leafy vegetables, legumes, fortified grains are the sources; deficiency common in poverty, alcoholism, elderly, institutionalized.
- **Malabsorption** — celiac, tropical sprue, Crohn's, post-resection.
- **Increased demand** — pregnancy (neural tube defects), hemolysis, malignancy, chronic inflammation.
- **Drug-induced** — methotrexate (dihydrofolate reductase inhibitor), phenytoin, trimethoprim, sulfasalazine, alcohol.
- **Congenital** — MTHFR polymorphisms (mild), severe MTHFR deficiency.

### 40.4 Laboratory diagnosis

- **Serum B12** — low (<200 pg/mL is deficient; 200–300 is borderline); elevated methylmalonic acid (MMA) confirms functional deficiency even with borderline B12.
- **Serum folate** — low (<3 ng/mL deficient; 3–5.9 borderline); elevated homocysteine confirms.
- **Homocysteine** — elevated in both B12 and folate deficiency.
- **Methylmalonic acid (MMA)** — elevated specifically in B12 deficiency (not folate).
- **Peripheral smear** — macrocytic ovalocytes, hypersegmented neutrophils (≥5 lobes), Howell–Jolly bodies (functional hyposplenism).
- **Bone marrow** — megaloblastic erythropoiesis (large erythroid precursors with open chromatin, nuclear-cytoplasmic asynchrony).

### 40.5 Neurological complications of B12 deficiency

B12 deficiency causes **subacute combined degeneration** — demyelination of the dorsal columns (vibration and proprioception loss), lateral corticospinal tracts (spasticity, weakness), and peripheral nerves. Symptoms: numbness, tingling, gait ataxia, cognitive changes, mood disturbances. Folate deficiency does NOT cause neurological disease — this is the key clinical distinction.

Neurological damage can occur without anemia — B12 deficiency must be considered in patients with neurological symptoms even with normal CBC.

### 40.6 Treatment

- **B12 deficiency:** parenteral B12 (cyanocobalamin 1000 µg IM weekly × 8 weeks, then monthly lifelong for pernicious anemia) or high-dose oral B12 (1000–2000 µg daily — effective even in pernicious anemia because ~1% absorbs passively); folate supplementation alone can mask B12 deficiency and worsen neurological damage — always treat B12 first or simultaneously.
- **Folate deficiency:** oral folic acid 1–5 mg daily; treat the underlying cause; in pregnancy, 400–800 µg/day prevents neural tube defects.
- **Monitoring:** reticulocyte count rises in 3–5 days (peak ~7 days), hemoglobin normalizes in 4–8 weeks; MMA/homocysteine normalize; neurological recovery is slow and may be incomplete if treatment is delayed.

---

## 41. TRANSFUSION MEDICINE IN DETAIL

### 41.1 Blood components and indications

| Component | Contents | Volume | Indication | Threshold/Notes |
|-----------|----------|--------|------------|-----------------|
| **PRBC (packed red blood cells)** | RBCs, minimal plasma, additive solution | ~300 mL | Symptomatic anemia, acute blood loss, hemoglobinopathies | Restrictive threshold Hgb 7 g/dL (stable patients); 8 g/dL (cardiac disease); higher for active bleeding |
| **Platelets** | Platelets + plasma | ~200–300 mL | Thrombocytopenia with bleeding or high-risk procedures | Prophylactic threshold <10,000/µL (stable); <20,000/µL (fever, sepsis); <50,000/µL (surgery, active bleeding) |
| **FFP (fresh frozen plasma)** | All clotting factors | ~200 mL | Factor deficiency (warfarin reversal, liver disease, DIC), massive transfusion | PT/aPTT >1.5× normal with bleeding; not for volume expansion |
| **Cryoprecipitate** | Fibrinogen, factor VIII, vWF, XIII | ~10–15 mL pooled | Hypofibrinogenemia (<100 mg/dL with bleeding), von Willebrand disease, hemophilia A | 1 unit raises fibrinogen ~50 mg/dL |
| **Albumin** | Purified albumin | 5%/25% | Volume expansion, cirrhosis, burns | Not a substitute for PRBC in anemia |
| **Granulocytes** | Neutrophils | ~200–300 mL | Severe neutropenia with life-threatening infection refractory to antibiotics | Rarely used; irradiated; CMV-negative for CMV-negative recipients |
| **Whole blood** | All components | ~450 mL | Rarely used; military/emergency | Replaced by component therapy in most settings |

### 41.2 Indications and thresholds — the restrictive strategy

The paradigm shift in transfusion medicine is **restrictive transfusion**: lower thresholds reduce exposure without increasing harm. Key thresholds:

- **Stable hospitalized patients:** Hgb 7 g/dL (TRICC trial, NEJM 1999 — restrictive was equal or better).
- **Cardiac disease/ACS:** Hgb 8 g/dL or higher (some guidelines use 7–8 g/dL with symptoms).
- **Active bleeding/trauma:** higher thresholds; goal-directed resuscitation.
- **Massive transfusion:** 1:1:1 ratio (PRBC:FFP:platelets) in hemorrhagic shock — PROPPR trial showed improved hemostasis and survival.
- **Platelets:** <10,000/µL prophylactic (stable); <20,000/µL (fever); <50,000/µL (surgery, active bleeding); <100,000/µL (neurosurgery, ocular surgery).
- **FFP:** PT/aPTT >1.5× normal with bleeding; not for volume expansion or mild prolongation without bleeding.
- **Cryoprecipitate:** fibrinogen <100 mg/dL with bleeding or <150 mg/dL in obstetric hemorrhage.

### 41.3 Transfusion reactions — detailed classification

**Febrile non-hemolytic transfusion reaction (FNHTR):** fever ≥1°C rise, chills, no hemolysis; caused by recipient antibodies to donor leukocytes or cytokines in stored blood. Management: antipyretics, slow transfusion; prevention: leukoreduced blood products.

**Allergic transfusion reaction:** urticaria, itching, flushing; IgE-mediated response to donor plasma proteins. Management: antihistamines; severe reactions (anaphylaxis, bronchospasm) → stop transfusion, epinephrine. Prevention: washed RBCs for recurrent severe reactions.

**Acute hemolytic transfusion reaction (AHTR):** ABO incompatibility → recipient antibodies (anti-A, anti-B) bind donor RBCs → complement-mediated intravascular hemolysis → hemoglobinemia, hemoglobinuria, hypotension, DIC, renal failure. Prevention: meticulous patient identification, two-person verification, electronic barcode systems. Management: stop transfusion immediately, send specimen for repeat crossmatch and DAT, aggressive IV fluids, treat hypotension/DIC, monitor renal function.

**Delayed hemolytic transfusion reaction (DHTR):** occurs 3–14 days post-transfusion; recipient develops antibodies to minor blood group antigens (Kell, Duffy, Kidd) not detected at initial crossmatch → extravascular hemolysis of transfused cells → falling hemoglobin, rising bilirubin, positive DAT. Management: supportive; future transfusions require antigen-negative blood.

**Transfusion-related acute lung injury (TRALI):** within 6 hours of transfusion → acute hypoxemia, bilateral pulmonary infiltrates, no left heart failure; caused by donor antibodies (anti-HLA, anti-neutrophil) or biologically active lipids in stored plasma. Management: stop transfusion, supportive care (oxygen, ventilation if needed); most cases resolve in 48–72 hours. Prevention: male-predominant plasma donors (females may have HLA antibodies from pregnancy), solvent-detergent treatment.

**Transfusion-associated circulatory overload (TACO):** circulatory overload from volume → hypertension, dyspnea, pulmonary edema, positive fluid balance; risk factors: elderly, cardiac/renal disease, rapid transfusion. Prevention: slower transfusion rate, diuretics, careful volume assessment.

**Transfusion-associated graft-versus-host disease (TA-GVHD):** donor lymphocytes engraft and attack recipient tissues → fever, rash, diarrhea, hepatitis, pancytopenia; almost always fatal; occurs in immunocompromised patients receiving non-irradiated blood. Prevention: irradiated blood products for at-risk patients (bone marrow transplant recipients, Hodgkin lymphoma, purine analogs, congenital immunodeficiency, intrauterine/neonatal transfusions).

**Infectious transfusion reactions:** HIV, hepatitis B/C, West Nile virus, Zika, Chagas, syphilis, babesiosis, bacterial contamination (platelets most common — stored at room temperature). Modern screening has reduced risk dramatically; bacterial contamination remains the most common infectious risk.

**Post-transfusion purpura (PTP):** severe thrombocytopenia 5–12 days post-transfusion; anti-HPA-1a antibodies in multiparous women; platelet transfusions are ineffective (antibodies destroy donor platelets); treatment: IVIG, plasma exchange.

**Iron overload:** chronic transfusion → iron accumulation (see Chapter 39); chelation required.

### 41.4 Massive transfusion protocol

For hemorrhagic shock requiring massive transfusion (e.g., trauma, obstetric hemorrhage, GI bleeding):

- **Activation criteria:** >10 units PRBC in 24 hours, >4 units in 1 hour, or ongoing bleeding with hemodynamic instability.
- **Ratio:** 1:1:1 (PRBC:FFP:platelets) — PROPPR trial showed this ratio improves hemostasis and 24-hour survival.
- **Targets:** Hgb >7 g/dL (higher if ongoing bleeding), platelets >50,000/µL, fibrinogen >150 mg/dL (cryoprecipitate or fibrinogen concentrate), PT/aPTT <1.5× normal.
- **Adjuncts:** tranexamic acid (antifibrinolytic) within 3 hours of trauma; calcium (citrate in blood products binds calcium → hypocalcemia); warming (hypothermia impairs coagulation).
- **Monitoring:** viscoelastic testing (TEG/ROTEM) guides component therapy; labs every 4–6 hours.

### 41.5 Patient blood management

The overarching principle: transfusion is not benign — it carries risks (reactions, infection, immunomodulation, iron overload) and should be used judiciously. Patient blood management strategies:

- **Restrictive thresholds** (as above).
- **Single-unit transfusion** with reassessment (not automatic 2-unit).
- **Erythropoietin** for anemia of chronic disease/renal failure/chemotherapy (with caution — may stimulate tumor growth).
- **Iron supplementation** for iron deficiency (oral or IV).
- **Minimize phlebotomy** — use small-volume tubes, pediatric tubes.
- **Treat underlying cause** — transfusion is a bridge, not a cure.

---

## 42. HEMOGLOBINOPATHY MANAGEMENT IN DETAIL

### 42.1 Sickle cell disease: comprehensive management

**Goals:** prevent vaso-occlusive crises, reduce organ damage, prolong survival, improve quality of life.

**Disease-modifying therapy:**
- **Hydroxyurea** — first-line for most patients with SCD; increases HbF production (HbF inhibits HbS polymerization); reduces vaso-occlusive crises by ~50%; dose-adjusted to maximal tolerated myelosuppression; requires monitoring (CBC, reticulocyte count).
- **L-glutamine** — reduces oxidative stress; modest benefit; approved for SCD.
- **Crizanlizumab** — anti-P-selectin antibody; reduces vaso-occlusive crises by ~45%; IV infusion monthly.
- **Voxelotor** — hemoglobin S polymerization inhibitor (allosteric); increases hemoglobin; oral daily.
- **Combination therapy** — hydroxyurea + voxelotor or hydroxyurea + crizanlizumab for refractory disease.

**Transfusion:**
- **Simple transfusion** — for severe anemia (aplastic crisis, acute splenic sequestration, severe ACS).
- **Exchange transfusion** — removes sickled cells while maintaining hemoglobin; used for stroke prevention (primary prophylaxis in high-risk children), acute chest syndrome, priapism refractory to conservative measures, pre-operatively.
- **Chronic transfusion** — for stroke prevention (indefinite) or recurrent ACS; requires iron chelation.

**Curative therapy:**
- **Gene therapy** — Casgevy (exagamglogene autotemcel): autologous HSCs edited to reactivate γ-globin (HbF production); approved 2023 for SCD ≥12 years; single infusion; long-term follow-up ongoing.
- **Allogeneic HSCT** — curative in matched siblings; limited by donor availability; gene therapy is expanding access.

**Preventive care:**
- **Vaccination** — pneumococcal (PCV13/PCV20, PPSV23), meningococcal, Haemophilus influenzae, hepatitis B.
- **Penicillin prophylaxis** — from diagnosis to at least age 5 (prevents pneumococcal sepsis in asplenic patients).
- **Hydration** — maintain adequate fluid intake; avoid dehydration.
- **Avoid triggers** — cold, high altitude, stress, infections.
- **Transcranial Doppler (TCD)** — annual screening for children 2–16 for stroke risk; transfusion if abnormal.
- **Echocardiography** — screen for pulmonary hypertension.
- **Eye exams** — annual for retinopathy screening.

### 42.2 Thalassemia: comprehensive management

**β-thalassemia major (transfusion-dependent):**
- **Transfusion schedule** — every 2–5 weeks to maintain hemoglobin 9–10.5 g/dL; pre-transfusion hemoglobin >9.5 g/dL reduces ineffective erythropoiesis and marrow expansion.
- **Chelation** — mandatory once transfusion burden exceeds ~10 units or ferritin >1000 ng/mL: deferasirox (oral, once daily), deferoxamine (subcutaneous infusion, 8–12 hours nightly), deferiprone (oral, three times daily). Monitor liver iron concentration (LIC) by MRI (Ferriscan/R2*), cardiac T2* MRI, ferritin trends. Chelation target: LIC <3 mg Fe/g dry weight, cardiac T2* >20 ms.
- **Folate supplementation** — daily.
- **Endocrine monitoring** — annual: glucose/HbA1c, thyroid, parathyroid, growth hormone, gonadal function.
- **Cardiac monitoring** — annual echocardiography, cardiac T2* MRI.
- **Hepatitis screening** — HBsAg, anti-HCV at diagnosis and periodically.

**β-thalassemia intermedia (non-transfusion-dependent):**
- **Intermittent transfusion** — for symptomatic anemia, growth failure, bone deformities.
- **Hydroxyurea** — increases HbF production; reduces transfusion needs in some patients.
- **Chelation** — required if iron overload develops (ineffective erythropoiesis increases absorption even without transfusion).
- **Splenectomy** — for hypersplenism (increased transfusion requirements, cytopenias); risk of thrombosis and infection.

**α-thalassemia:**
- **HbH disease (3 α-gene deletions)** — moderate anemia, splenomegaly, gallstones; transfusion if severe; splenectomy for hypersplenism; chelation if iron overload.
- **Hb Bart's hydrops fetalis (4 deletions)** — fatal in utero without intrauterine transfusion; survivors require lifelong transfusion.

**Curative therapy:**
- **Gene therapy** — Casgevy (approved 2023 for β-thalassemia); lentiviral vector approaches; autologous HSCT approach.
- **Allogeneic HSCT** — curative; best outcomes in young patients with matched siblings.

### 42.3 Other hemoglobin variants: management

- **HbC trait/disease** — benign trait; HbCC mild hemolysis; no specific treatment.
- **HbE trait/disease** — common in SE Asia; HbE/β-thalassemia compound heterozygote behaves like β-thalassemia intermedia/major.
- **HbD, HbG, Hb Lepore** — trait states; generally benign.
- **Hereditary persistence of fetal hemoglobin (HPFH)** — benign or ameliorates SCD/β-thalassemia.
- **Unstable hemoglobins** — hemolysis; splenectomy may help.

---

## 43. SICKLE CELL COMPLICATIONS IN DETAIL

### 43.1 Vaso-occlusive crisis (VOC)

The hallmark of SCD. Sickled cells obstruct microvasculature → ischemic pain. Triggers: infection, dehydration, cold, hypoxia, acidosis, stress. Locations: bones (most common — vertebrae, long bones), chest, abdomen, joints. Management: hydration, analgesia (opioids for severe pain), treat triggers, consider transfusion/exchange for severe/refractory cases.

### 43.2 Acute chest syndrome (ACS)

Pulmonary vaso-occlusion + infection/infarction → fever, chest pain, hypoxemia, pulmonary infiltrates. Leading cause of death in SCD. Management: oxygen, antibiotics (cover atypical organisms), bronchodilators, transfusion/exchange transfusion; ICU admission for severe cases. Prevention: vaccination, avoid triggers.

### 43.3 Stroke

Cerebral vasculopathy → ischemic stroke in ~10% by age 20. Transcranial Doppler (TCD) screening + chronic transfusion prevent stroke. Management: exchange transfusion for acute stroke; chronic transfusion for secondary prevention.

### 43.4 Splenic sequestration

Functional asplenia develops in childhood from repeated infarction → encapsulated organism infections (pneumococcus, meningococcus, Haemophilus) — vaccination and prophylactic penicillin are essential. Acute splenic sequestration (sudden splenic enlargement trapping RBCs) → severe anemia; can be fatal; management: transfusion, splenectomy if recurrent.

### 43.5 Other complications

- **Avascular necrosis** — femoral head, humeral head; chronic pain, disability; joint replacement.
- **Leg ulcers** — chronic, painful, difficult to heal; risk of infection.
- **Priapism** — painful, prolonged erection; can cause erectile dysfunction; treat early with aspiration/shunt; exchange transfusion if refractory.
- **Renal disease** — papillary necrosis, hyposthenuria (inability to concentrate urine → dehydration), proteinuria, chronic kidney disease.
- **Retinopathy** — proliferative retinopathy → blindness; annual eye exams; laser photocoagulation.
- **Pulmonary hypertension** — from chronic hemolysis (free hemoglobin scavenges NO) → right heart failure.
- **Infection** — encapsulated organisms (asplenia), osteomyelitis (Salmonella), sepsis.
- **Pregnancy** — high-risk; increased VOC, ACS, preeclampsia, fetal loss; requires specialized care.
- **Gallstones** — pigment gallstones from chronic hemolysis; cholecystectomy if symptomatic.
- **Iron overload** — from chronic transfusion; chelation required.

---

## 44. THALASSEMIA MANAGEMENT IN DETAIL

### 44.1 Chelation therapy

Transfusion-dependent thalassemia major requires lifelong chelation once transfusion burden exceeds ~10 units or ferritin >1000 ng/mL. Three agents:

- **Deferoxamine (DFO)** — parenteral (subcutaneous or IV infusion, 8–12 hours nightly); effective but burdensome; side effects: ototoxicity, ocular toxicity, growth retardation, local reactions.
- **Deferasirox** — oral once daily; well-tolerated; side effects: GI upset, renal dysfunction, hepatic dysfunction; dose-adjusted to LIC.
- **Deferiprone** — oral three times daily; effective for cardiac iron; side effects: agranulocytosis (requires weekly CBC monitoring), arthropathy, GI upset.

**Monitoring:** liver iron concentration (LIC) by MRI (Ferriscan/R2*), cardiac T2* MRI (cardiac siderosis is the leading cause of death), ferritin trends, renal function, hearing/vision (DFO), CBC (deferiprone). Chelation target: LIC <3 mg Fe/g dry weight, cardiac T2* >20 ms.

### 44.2 Transfusion strategy

- **Pre-transfusion hemoglobin target:** 9–10.5 g/dL — maintains adequate oxygenation while suppressing ineffective erythropoiesis.
- **Transfusion interval:** every 2–5 weeks; more frequent in younger children for growth.
- **Leukoreduced, irradiated blood** — reduces alloimmunization and TA-GVHD risk.
- **Extended antigen matching** — match for Rh and Kell antigens to reduce alloimmunization.

### 44.3 Disease-specific considerations

- **β-thalassemia intermedia:** intermittent transfusion for symptomatic anemia, growth failure, bone deformities; hydroxyurea may reduce transfusion needs; chelation if iron overload develops.
- **HbH disease:** moderate anemia, splenomegaly, gallstones; transfusion if severe; splenectomy for hypersplenism; chelation if iron overload.
- **Hb Bart's hydrops fetalis:** fatal in utero without intrauterine transfusion; survivors require lifelong transfusion.

### 44.4 Special populations

- **Pregnancy:** high-risk; requires specialized care; transfusion support, chelation adjustment (deferasirox contraindicated in pregnancy — use DFO), fetal monitoring.
- **Pediatric:** growth and development monitoring; endocrine surveillance; transition to adult care.
- **Adult:** cardiac iron monitoring; endocrine complications (diabetes, hypothyroidism, hypogonadism); osteoporosis; hepatocellular carcinoma risk.

---

## 45. MPN TREATMENT IN DETAIL

### 45.1 Polycythemia vera (PV)

**Goals:** reduce thrombotic risk, control hematocrit, manage symptoms.

- **Phlebotomy** — first-line; maintain hematocrit <45% (CYTO-PV trial showed <45% reduces thrombosis); remove ~500 mL blood weekly until target, then maintenance phlebotomy.
- **Low-dose aspirin** — 81–100 mg daily; reduces thrombosis (unless contraindicated — active bleeding, severe thrombocytopenia, acquired von Willebrand disease).
- **Cytoreduction** — for high-risk patients (age >60, prior thrombosis, uncontrolled symptoms): hydroxyurea first-line; interferon-alpha for younger patients or pregnancy; ruxolitinib for hydroxyurea-resistant/intolerant.
- **Ruxolitinib** — JAK1/JAK2 inhibitor; controls hematocrit, reduces symptoms, may delay myelofibrosis transformation; side effects: anemia, thrombocytopenia, infections, non-melanoma skin cancer.

### 45.2 Essential thrombocythemia (ET)

**Goals:** reduce thrombotic risk, control platelet count, manage symptoms.

- **Risk stratification:** low-risk (age <60, no prior thrombosis, platelets <1500×10⁹/L) → low-dose aspirin alone; high-risk (age >60, prior thrombosis, platelets >1500×10⁹/L) → cytoreduction.
- **Cytoreduction:** hydroxyurea first-line; interferon-alpha for younger patients or pregnancy; anagrelide (platelet-lowering, less leukemogenic than hydroxyurea but more side effects — fluid retention, tachycardia); ruxolitinib for resistant/intolerant.
- **Low-dose aspirin** — for all patients unless contraindicated.

### 45.3 Primary myelofibrosis (PMF)

**Goals:** reduce symptoms, improve survival, prepare for transplant.

- **Risk stratification:** DIPSS (Dynamic International Prognostic Scoring System) — based on age, hemoglobin, WBC, blasts, symptoms; guides treatment intensity.
- **Allogeneic HSCT** — only curative therapy; indicated for intermediate-2/high-risk disease with suitable donor.
- **Ruxolitinib** — JAK1/JAK2 inhibitor; reduces spleen size, improves symptoms, improves survival in high-risk disease; first-line for symptomatic disease.
- **Hydroxyurea** — for lower-risk symptomatic disease; reduces WBC and platelet count.
- **Interferon-alpha** — for younger patients; slower response but less leukemogenic.
- **Supportive care:** transfusion for anemia, erythropoietin if EPO-responsive, splenectomy or radiation for symptomatic splenomegaly, management of constitutional symptoms (pruritus, night sweats, weight loss).

### 45.4 MPN transformation

- **To AML:** myelodysplastic transformation; poor prognosis; treat as AML.
- **To myelofibrosis:** post-PV/ET myelofibrosis; treated as PMF.

---

## 46. SYNTHESIS TABLES — CLINICAL HEMATOLOGY

### Table 46.1 — Anemia workup decision matrix

| CBC pattern | Reticulocyte index | First test | Key differentials | Next step |
|-------------|-------------------|------------|-------------------|-----------|
| Microcytic | Low (<2) | Ferritin, TSAT, sTfR | Iron deficiency, thalassemia | Hb electrophoresis if iron normal |
| Macrocytic | Low (<2) | B12, folate, MMA | B12/folate deficiency, alcohol, drugs | Marrow biopsy if persistent |
| Normocytic | Low (<2) | Ferritin, CRP, renal | ACD, CKD, marrow failure | Marrow biopsy if unexplained |
| Any | High (>2) | DAT, LDH, haptoglobin, smear | Hemolysis, blood loss | Hemolysis workup |
| Microcytic | High (>2) | Smear, hemoglobin electrophoresis | Thalassemia, Hb variant | Genetic testing |
| Normocytic | High (>2) | DAT, smear | Immune hemolysis, microangiopathy | DAT, ADAMTS13 |

### Table 46.2 — Hemolysis workup: DAT-positive vs DAT-negative

| DAT result | Morphology | Likely diagnosis | Key tests |
|------------|------------|------------------|-----------|
| Positive IgG | Spherocytes | Warm AIHA | Steroids, rituximab |
| Positive C3d | Acanthocytes/normal | Cold agglutinin | Rituximab, sutimlimab |
| Positive | Schistocytes | Alloimmune (transfusion) | Stop transfusion, DAT |
| Negative | Spherocytes | Hereditary spherocytosis | Osmotic fragility, EMA |
| Negative | Schistocytes | Microangiopathy (TTP/DIC) | ADAMTS13, coagulation |
| Negative | Sickle cells | Sickle cell disease | Hb electrophoresis |
| Negative | Target cells, microcytosis | Thalassemia | Hb electrophoresis, genetic |
| Negative | Heinz bodies, bite cells | G6PD deficiency | G6PD assay |
| Negative | Normal | PNH, PK deficiency | Flow CD55/CD59, PK level |

### Table 46.3 — Transfusion thresholds and components

| Component | Indication | Threshold | Notes |
|-----------|------------|-----------|-------|
| PRBC | Symptomatic anemia | Hgb 7 g/dL (stable); 8 g/dL (cardiac) | Restrictive strategy |
| Platelets | Thrombocytopenia | <10,000/µL (stable); <50,000/µL (surgery) | Prophylactic vs therapeutic |
| FFP | Coagulation factor deficiency | PT/aPTT >1.5× normal with bleeding | Not for volume |
| Cryoprecipitate | Hypofibrinogenemia | Fibrinogen <100 mg/dL with bleeding | 1 unit raises ~50 mg/dL |
| Massive transfusion | Hemorrhagic shock | 1:1:1 ratio (PRBC:FFP:platelets) | PROPPR trial |
| Irradiated products | TA-GVHD risk | Bone marrow transplant, Hodgkin, purine analogs | Always irradiate |
| Leukoreduced products | FNHTR prevention | All patients (universal leukoreduction) | Reduces reactions |

### Table 46.4 — Iron studies interpretation

| Ferritin | TSAT | sTfR | Likely diagnosis |
|----------|------|------|------------------|
| Low (<30) | Low (<16%) | High | Iron deficiency |
| Normal/High | Low/Normal | Normal | Anemia of chronic disease |
| Normal/High | High (>45%) | Normal | Iron overload |
| High | Low | High | Iron deficiency + inflammation (mixed) |
| High | High | High | Sideroblastic anemia |

### Table 46.5 — B12 vs folate deficiency

| Feature | B12 deficiency | Folate deficiency |
|---------|---------------|-------------------|
| Serum level | Low B12 | Low folate |
| MMA | Elevated | Normal |
| Homocysteine | Elevated | Elevated |
| Neurological | Subacute combined degeneration | None |
| Smear | Macrocytic ovalocytes, hypersegmented neutrophils | Same |
| Treatment | Parenteral or high-dose oral B12 | Oral folic acid |
| Masking | Folate can mask B12 → treat B12 first | — |

### Table 46.6 — MPN treatment summary

| Disease | First-line | Second-line | Curative |
|---------|-----------|-------------|----------|
| PV | Phlebotomy + aspirin | Hydroxyurea, interferon | Ruxolitinib (for resistant) |
| ET | Aspirin (low-risk) or hydroxyurea (high-risk) | Interferon, anagrelide | Ruxolitinib (for resistant) |
| PMF | Ruxolitinib | Hydroxyurea, interferon | Allogeneic HSCT |

---

## 47. CROSS-REFERENCES AND CONTINUITY

This installment completes the clinical deepening of the major blood disorders:

- **Part 001** established classification frameworks (Ch 7) and disease surveys (Ch 8–13)
- **Part 002** covered mechanisms (Ch 14–21) and initial diagnostic overview (Ch 22–28)
- **Part 003** expanded diagnostic methodology to expert depth (Ch 29–36)
- **Part 004** (this installment) covers clinical management in depth (Ch 37–46)

**Remaining for synthesis (Part 029):**
- Chapter 29 synthesis and reference apparatus — master glossary, cross-reference tables (DISEASE-, PATH-, TEST-, DRUG-, GENE- records), annotated bibliography, corpus gaps
- Pediatric hematology detail (childhood ALL, inherited marrow failure syndromes)
- Global health aspects (sickle cell in Africa, thalassemia in Mediterranean/Asia, iron deficiency in LMICs)
- Health systems (blood banking, donor systems, transfusion safety)
- Ethics (transfusion, transplant, gene therapy)
- Special populations (pregnancy, elderly, immunocompromised)
- Historical context (discovery of blood groups, marrow examination, flow cytometry, molecular diagnostics)
- Quality audit and bibliography verification

**Cross-domain references for synthesis:**
- Domain 21 (general pathology): marrow biopsy technique parallels other tissue biopsy interpretation
- Domain 25 (molecular pathology): NGS methodology and variant interpretation shared
- Pharmacology directory: JAK inhibitors (ruxolitinib), BTK inhibitors (ibrutinib), IDH inhibitors (ivosidenib), FLT3 inhibitors (midostaurin, gilteritinib), hypomethylating agents (azacitidine, decitabine), hydroxyurea, deferasirox, deferoxamine, deferiprone, chelation agents
- Genetics archive: HBB (sickle cell, thalassemia), HBA1/HBA2 (alpha-thalassemia), JAK2, CALR, MPL, BCR, ABL1, PML, RARA, NPM1, FLT3, IDH1, IDH2, TP53, SF3B1, MYD88, BRAF, HFE (hemochromatosis), G6PD, PKLR (pyruvate kinase)
- Clinical departments: oncology (leukemia/lymphoma treatment), cardiology (anemia in heart failure), nephrology (anemia of CKD), obstetrics (pregnancy complications), surgery (perioperative transfusion)

---
*End of Part 004. Domain 23 continues with synthesis and reference apparatus.*
