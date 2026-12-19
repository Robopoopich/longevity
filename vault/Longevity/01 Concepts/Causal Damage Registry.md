---
type: framework
tags: [longevity, aging, causality, repair, radical-longevity]
status: active
---

# Causal Damage Registry

## Purpose

Эта заметка переводит базу из перечня «hallmarks» в инженерную карту: **какое повреждение накапливается → как оно вызывает потерю функции и смерть → каким классом технологий его можно исправить → что остаётся нерешённым**.

`Hallmark` — удобная группа явлений, но не автоматически первопричина. Для radical longevity важнее доказать, что вмешательство в узел меняет долговременную функцию или выживаемость, а не только красивый biomarker.

## Rules of evidence

- **Marker:** измерение предсказывает возраст/риск, но его изменение не доказывает repair.
- **Mechanism:** есть правдоподобная причинная цепочка и функциональный эффект в модели.
- **Causal repair target:** направленная манипуляция уменьшает повреждение и улучшает устойчивую функцию, ideally в старом организме.
- **Whole-body sufficiency:** закрытие узла уменьшает существенную долю остаточной смертности. Ни один известный single target этого пока не показал у людей.

## Registry

| Damage / failure mode | Causal status | Main consequences | Candidate repair classes | Critical measurement | Residual risk if repaired alone | Priority |
|---|---|---|---|---|---|---:|
| Somatic mutations, chromosomal alterations and clonal evolution | causal in cancer; broader aging role partly unresolved | cancer, dysfunctional clones, tissue mosaicism | mutation-aware cell selection, targeted editing, immune clearance, replacement | deep sequencing, CNV/SV, clonal dynamics, tumor surveillance | other aged but non-mutant cells; missed subclones | 5 |
| Epigenetic information loss / loss of cellular identity | causality-supported in mammalian models; human magnitude unknown | impaired tissue function and regeneration | partial reprogramming, epigenome editing, controlled cell replacement | identity/function recovery plus long follow-up | tumorigenesis, dedifferentiation, accumulated DNA damage | 5 |
| Stem-cell exhaustion and pathological clonal selection | strong mechanism; heterogeneous by tissue | poor repair, immune decline, marrow dysfunction | niche repair, cell replacement, selective clone removal | lineage output, engraftment, clonal diversity | cancer selection and damaged microenvironment | 5 |
| Senescent-cell burden and SASP | causal intervention signal in mice; human translation early | inflammation, fibrosis, impaired regeneration | selective senolytics, immune-mediated clearance, senomorphics | tissue-specific cell identity, function, toxicity | beneficial senescence loss; unrepaired damage source | 4 |
| Immune aging and surveillance failure | strong plausibility; intervention evidence mixed | infection, cancer escape, poor repair | thymic/hematopoietic regeneration, engineered immune cells, vaccines | repertoire diversity, response, autoimmunity, tumor control | non-immune tissue damage persists | 5 |
| Extracellular-matrix crosslinks, fibrosis, mechanical aging | causal locally; systemic lifespan contribution unresolved | stiff vessels/organs, failed regeneration | crosslink breaking, anti-fibrotic repair, matrix replacement | biomechanics and organ function | genomic and cellular defects | 4 |
| Mitochondrial damage and quality-control failure | causal for particular diseases; systemic hierarchy unresolved | energy failure, inflammation, tissue decline | mitophagy modulation, mitochondrial replacement/editing | heteroplasmy, respiration, long-term function | nuclear/genomic and tissue architecture damage | 4 |
| Proteostasis failure / aggregates | causal in specific proteopathies | neurodegeneration, cell stress | enhanced clearance, stabilizers, gene/RNA suppression, replacement | aggregate burden **and** clinical function | other damage classes, off-target clearance | 4 |
| Vascular and organ architecture loss | causal for major mortality routes | ischemia, organ failure, impaired delivery | regeneration, engineered organs, matrix/vascular repair | perfusion, reserve, durable organ function | systemic aging and malignancy | 5 |
| Brain circuit/cell loss | causal for cognition and independence | dementia, frailty, loss of self | neuroprotection, replacement, circuit repair | cognition, identity-relevant function, long follow-up | integration and tumor risk | 5 |

## Required fields for every future mechanism note

1. **Damage definition:** what physical/informational state is abnormal?
2. **Causal experiment:** what intervention supports causality?
3. **Tissue and age scope:** which cells, and does it work in old subjects?
4. **Repair hypothesis:** remove, repair, replace, reset, or compensate?
5. **Verification:** what demonstrates repair beyond a clock/marker?
6. **Cancer and evolutionary risk:** does repair expand a risky clone or relax a tumor-suppression barrier?
7. **Combination dependency:** what other repair is needed for durable whole-body benefit?
8. **Translation gate:** delivery, repeat dosing, manufacturability, monitoring, regulation.

## Core inference

A future radical intervention should be evaluated by **damage coverage × repair quality × safety × delivery × residual mortality**, not by a single lifespan percentage in one model.

## Related

- [[01 Concepts/Hallmarks and Drivers of Aging]]
- [[00 Dashboard/Radical Repair Matrix]]
- [[02 Mechanisms/Cancer, Somatic Mosaicism, and Rejuvenation]]
- [[03 Interventions/Rejuvenation Safety Architecture]]
