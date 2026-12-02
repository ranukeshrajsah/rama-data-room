---
title: Sulfur Metabolism in Plants
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cellular_metabolism
topic: sulfur_metabolism
document_type: foundations
biological_scale: cellular
geographic_scope: global — all land plants
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cellular_metabolism/sulfur_metabolism.md
---

**Sulfur metabolism** encompasses the uptake, assimilation, and utilization of sulfur in plants — an essential element required for protein synthesis (cysteine, methionine), cofactor production (iron-sulfur clusters, lipoic acid), and defense compounds (glucosinolates, thiols). Plants obtain sulfur primarily as sulfate (SO₄²⁻) from soil; it must be reduced and assimilated into organic forms before it can be used in biosynthesis.

## Sulfate uptake

Sulfate is taken up from soil by **sulfate transporters (SULTRs)** in the plasma membrane:

- **SULTR1 family** — high-affinity transporters, induced under sulfur deficiency.
- **SULTR2 family** — lower-affinity transporters, constitutively expressed.
- **SULTR3/SULTR4** — involved in internal sulfate distribution.

Sulfate uptake is regulated by sulfur status — sulfur deficiency induces SULTR1 expression and increases uptake capacity.

## Sulfate reduction

Sulfate must be reduced to sulfide before assimilation:

1. **ATP sulfurylase (APS)** — activates sulfate to **adenosine 5′-phosphosulfate (APS)** using ATP.
2. **APS reductase** — reduces APS to **sulfite** (SO₃²⁻), using glutathione as electron donor.
3. **Sulfite reductase** — reduces sulfite to **sulfide** (S²⁻), using ferredoxin as electron donor in chloroplasts.

Sulfate reduction occurs primarily in chloroplasts and requires light (for ferredoxin reduction).

## Sulfide assimilation

Sulfide is rapidly incorporated into **cysteine** via the **O-acetylserine (OAS) pathway**:

1. **Serine acetyltransferase (SAT)** — converts serine + acetyl-CoA to O-acetylserine.
2. **Cysteine synthase (OAS-TL)** — converts O-acetylserine + sulfide to cysteine + acetate.

Cysteine is the first organic sulfur compound and the precursor for most other sulfur-containing compounds.

## Methionine synthesis

Cysteine is converted to **methionine** through the **transsulfuration pathway**:

1. Cysteine + O-phosphohomoserine → Homocysteine + phosphate.
2. Homocysteine + methyltetrahydrofolate → Methionine + tetrahydrofolate.

Methionine is the precursor for **S-adenosylmethionine (SAM)** — the primary methyl donor for methylation reactions in the cell.

## Glutathione synthesis

**Glutathione (GSH)** — a tripeptide (γ-glutamyl-cysteinyl-glycine) — is synthesized from glutamate, cysteine, and glycine:

1. **γ-Glutamylcysteine synthetase** — glutamate + cysteine → γ-glutamylcysteine.
2. **Glutathione synthetase** — γ-glutamylcysteine + glycine → glutathione.

Glutathione is a major antioxidant and redox buffer — see `cell_signaling/ros_signaling.md`.

## Secondary sulfur metabolism

Sulfur is incorporated into secondary metabolites:

- **Glucosinolates** — sulfur-containing defense compounds found in Brassicaceae; synthesized from methionine and tryptophan; see `12_plant_biochemistry/specialized_metabolism/glucosinolates_and_sulfur_compounds.md`.
- **Volatile sulfur compounds** — responsible for the characteristic smell of onion, garlic, and cabbage; produced by enzymatic degradation of S-alk(en)yl-L-cysteine sulfoxides.
- **Iron-sulfur clusters** — essential cofactors for electron transport and enzyme function.
- **Lipoic acid** — a cofactor for oxidative decarboxylation reactions.
- **Phytochelatins** — sulfur-rich peptides that chelate heavy metals for detoxification.

## Regulation

Sulfur metabolism is regulated by:

- **Sulfur availability** — sulfate deficiency induces SULTR1 and sulfate assimilation genes.
- **Light** — light activates sulfate reduction and cysteine synthesis.
- **Carbon status** — cysteine synthesis is linked to serine metabolism.
- **Developmental stage** — sulfur metabolism changes during growth and reproduction.
- **Feedback inhibition** — cysteine and glutathione inhibit sulfate uptake and reduction.

## Detailed pathway enzymes

### Sulfate uptake and activation

- **SULTR transporters** — plasma membrane sulfate transporters; SULTR1 is high-affinity and induced by sulfur deficiency, SULTR2 is constitutive.
- **ATP sulfurylase (APS)** — catalyzes sulfate + ATP → adenosine 5′-phosphosulfate (APS) + PPi; the committed step of sulfate assimilation.
- **APS kinase** — phosphorylates APS to PAPS for sulfonation reactions (e.g., glucosinolate sulfation).

### Sulfate reduction

- **APS reductase (APR)** — reduces APS to sulfite using glutathione as electron donor; contains FAD and thioredoxin domains.
- **Sulfite reductase (SiR)** — reduces sulfite to sulfide using ferredoxin; a large siroheme-containing enzyme in plastids.

### Cysteine synthesis

- **Serine acetyltransferase (SAT)** — produces O-acetylserine; the rate-limiting enzyme of cysteine synthesis.
- **O-acetylserine(thiol)lyase (OAS-TL/Cys synthase)** — condenses O-acetylserine with sulfide to produce cysteine; feedback-inhibited by cysteine.

### Methionine synthesis

The transsulfuration pathway converts cysteine to methionine:

1. **Cystathionine γ-synthase** — cysteine + O-phosphohomoserine → cystathionine.
2. **Cystathionine β-lyase** — cystathionine → homocysteine + pyruvate + NH₃.
3. **Methionine synthase** — homocysteine + methyltetrahydrofolate → methionine + tetrahydrofolate.

### Glutathione synthesis

- **γ-Glutamylcysteine synthetase (GSH1)** — glutamate + cysteine → γ-glutamylcysteine; feedback-inhibited by glutathione.
- **Glutathione synthetase (GSH2)** — adds glycine to form glutathione.

## Sulfur and stress responses

Sulfur metabolism is closely linked to stress responses:

- **Oxidative stress** — glutathione and other sulfur-containing antioxidants scavenge ROS; see `cell_signaling/ros_signaling.md`.
- **Heavy metal tolerance** — phytochelatins (sulfur-rich peptides) chelate heavy metals for vacuolar sequestration.
- **Drought and salinity** — sulfur-containing osmolytes and antioxidants contribute to stress tolerance.
- **Pathogen defense** — glucosinolates and other sulfur-containing defense compounds are induced by attack.

## References

- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Takahashi, H., et al. (2011). Regulation of sulfur assimilation in higher plants: Bridging the gap between sulfate uptake and cysteine homeostasis. *Annual Review of Plant Biology*, 62, 157–184.
- Hell, R., et al. (2010). Plant sulfur metabolism and stress response. *Plant, Cell & Environment*, 33(5), 723–740.
- Giordano, M., et al. (2000). Sulfur assimilation in eukaryotes: pathways and mechanisms. *Annual Review of Plant Biology*, 51, 109–140.
- Kopriva, S. (2006). Regulation of sulfate assimilation in plants. *Journal of Experimental Botany*, 57(11), 2735–2744.
