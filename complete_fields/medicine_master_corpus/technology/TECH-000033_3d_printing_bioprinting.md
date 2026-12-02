---
title: "TECH-000033 — 3D Printing and Bioprinting"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000033_3d_printing_bioprinting.md
document_type: reference
last_reviewed: 2026-11-30
stereolithography_sla_dlp: "ultraviolet light cures liquid photopolymer resin layer by layer — highest resolution (~25–100 µm), smooth surface finish. Used for surgical guides, dental models, and detailed anatomical replicas. Biocompatible resins enable surgical guides and some implants."
fused_deposition_modeling_fdm: "thermoplastic filament extruded through a heated nozzle — lowest cost, largest build volume, but lower resolution (~200 µm) and visible layer lines. Used for anatomical models, prosthetics, and low-cost surgical planning."
selective_laser_sintering_sls: "laser fuses powdered polymer (nylon) particles — no support structures needed, durable parts. Used for functional prosthetics, surgical instruments, and porous implant scaffolds."
selective_laser_melting_slm_dmls: "laser melts metal powder (titanium, cobalt-chrome) layer by layer — produces solid metal implants with complex internal geometries impossible by casting/machining. Critical for patient-specific orthopedic and craniofacial implants."
polyjet_multi_material_printing: "inkjet deposition of photopolymer droplets — prints multiple materials and colors simultaneously, simulating tissue texture for anatomical models."
electron_beam_melting_ebm: "electron beam melts metal powder in vacuum — alternative to SLM for titanium implants."
---
# TECH-000033 — 3D Printing and Bioprinting

- **Archive:** technology
- **Category:** manufacturing technology — additive manufacturing and bioprinting
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000013 (3D printing overview), PROC- medical procedure records

## Overview

Additive manufacturing builds objects layer by layer from digital models — transforming medical device production, surgical planning, and patient-specific implants. Bioprinting extends the principle to living cells and biomaterials, aiming to fabricate functional tissues and organs. Clinical applications of 3D printing are mature and growing; bioprinting remains largely preclinical with early clinical milestones in skin, cartilage, and drug testing.



## 3D printing technologies

**Stereolithography (SLA/DLP):** ultraviolet light cures liquid photopolymer resin layer by layer — highest resolution (~25–100 µm), smooth surface finish. Used for surgical guides, dental models, and detailed anatomical replicas. Biocompatible resins enable surgical guides and some implants.

**Fused deposition modeling (FDM):** thermoplastic filament extruded through a heated nozzle — lowest cost, largest build volume, but lower resolution (~200 µm) and visible layer lines. Used for anatomical models, prosthetics, and low-cost surgical planning.

**Selective laser sintering (SLS):** laser fuses powdered polymer (nylon) particles — no support structures needed, durable parts. Used for functional prosthetics, surgical instruments, and porous implant scaffolds.

**Selective laser melting (SLM/DMLS):** laser melts metal powder (titanium, cobalt-chrome) layer by layer — produces solid metal implants with complex internal geometries impossible by casting/machining. Critical for patient-specific orthopedic and craniofacial implants.

**PolyJet/multi-material printing:** inkjet deposition of photopolymer droplets — prints multiple materials and colors simultaneously, simulating tissue texture for anatomical models.

**Electron beam melting (EBM):** electron beam melts metal powder in vacuum — alternative to SLM for titanium implants.

## Medical applications

**Surgical planning and simulation:** patient-specific anatomical models from CT/MRI data allow surgeons to plan complex procedures, practice approaches, and design custom implants before entering the operating room. Cardiac models with flexible materials simulate valve pathology; craniofacial models guide reconstructive surgery; orthopedic models plan fracture fixation.

**Patient-specific implants:** custom cranial plates, mandibular reconstruction plates, acetabular cups, spinal cages, and craniofacial implants are 3D-printed in titanium or PEEK — matching patient anatomy precisely and reducing operative time.

**Surgical guides and instruments:** patient-specific cutting guides for knee/hip replacement ensure precise bone cuts matching preoperative plans; surgical instruments (retractors, forceps) are printed in sterilizable materials.

**Prosthetics and orthotics:** custom socket designs, ankle-foot orthoses, and pediatric prosthetics are scanned and printed for perfect fit — dramatically reducing cost and production time.

**Dental:** crowns, bridges, surgical guides, and aligners (Invisalign) are 3D-printed or milled — the most commercially mature 3D printing application in medicine.

**Bioprinting applications:**
- **Tissue engineering:** printing cell-laden bioinks (alginate, gelatin methacrylate, decellularized ECM) to create tissue constructs — skin grafts, cartilage, bone, cardiac patches.
- **Organ-on-chip:** microfluidic devices with living cells mimicking organ function — drug testing, disease modeling (TECH-000034).
- **Drug delivery:** printed tablets with controlled release, implants, and microneedle patches.
- **In situ bioprinting:** direct printing of cells and biomaterials into wounds or defects — experimental.

## Regulatory and quality considerations

3D-printed medical devices are regulated as Class II/III devices (FDA) requiring design controls, biocompatibility testing, mechanical validation, and — for patient-specific devices — validated design-to-print workflows. Point-of-care printing raises questions about who is the manufacturer (hospital vs. device company). Material traceability, print parameter documentation, and post-processing validation are critical for implant-grade printing.

## Limitations

**Technical:** resolution vs. speed trade-offs, material limitations (biocompatibility, sterilization stability), multi-material integration, and vascularization of thick tissues (>200 µm requires nutrient diffusion unless vascular channels are printed).

**Biological:** printed cells have limited viability in thick constructs; no functional vascular/nerve integration; immune response to biomaterials; long-term durability unproven for most applications.

**Regulatory/economic:** validation burden for patient-specific devices; reimbursement uncertainty; high equipment costs limit adoption; quality management for distributed printing is complex.

## Future directions

4D printing (shape-changing materials responding to temperature/pH), multi-material bioprinting (simultaneous cells + support + vasculature), AI-optimized scaffold design, bioprinted organs (liver, kidney — still years away), and point-of-care bioprinting for burns and trauma are active research areas.

## Design-to-print workflow and validation

Clinical 3D printing follows a structured pipeline: image acquisition (CT/MRI with appropriate slice thickness and resolution), segmentation (isolating anatomy of interest — thresholding, region growing, manual refinement), CAD design (designing the implant, guide, or model in SolidWorks/Materialise Mimics), print preparation (orientation, supports, slicing), printing, post-processing (support removal, cleaning, curing, polishing), sterilization (for implants — validated cycles), and quality inspection (dimensional verification, surface finish assessment). Each step introduces potential errors — segmentation inaccuracies propagate to printed geometry; print parameters affect mechanical properties; sterilization can deform polymers. Regulatory validation requires documenting and controlling each step — design controls under FDA 21 CFR 820.30 apply to patient-specific devices manufactured at the point of care.

## Sources

FDA guidance on 3D printing of medical devices (2017, updated); ISO/ASTM 52900 additive manufacturing standards; Murphy SV, Atala A, "3D bioprinting of tissues and organs" (Nat Biotechnol 2014); Ventola CL, "Medical applications of 3D printing" (Pharm Ther 2014); ASTM F42 standards for medical devices.
