# A year of research

**Can early changes in plasma predict the change in median lifespan for a group of mice given an intervention the model has never seen?** Start with one published study. If the evidence falls short, describe exactly which experiment would help answer the question.

[All issues](https://github.com/Robopoopich/longevity/issues) · [Four milestones](https://github.com/Robopoopich/longevity/milestones) · [Start with the protocol](https://github.com/Robopoopich/longevity/issues/1)

[Year plan](#plan) · [What to reuse](#tools) · [What to learn along the way](#study)

## Workload for one person

For an analyst familiar with Python and statistics, the tasks below add up to **180–280 hours**. A 25% allowance for domain reading and reproducing unfamiliar code brings this to **225–350 hours**, roughly 5–8 hours a week over 46 working weeks. Months run from the start of the project. Estimates cover study, analysis of open data and reporting. Access to restricted data and new experiments would need separate estimates.

- **First 8–12 hours.** Define the target, investigate repeated identifiers and trace the control values. Save a short protocol before fitting a model.
- **Next 16–24 hours.** Reproduce one published result. If data availability is the main risk, move issue #4 up immediately after the protocol. Keep one task active at a time.
- **After 44–68 hours on issues #1–3.** Produce five predictions with errors and a simple benchmark, or document why reproduction failed. At four hours per week this stage alone takes 11–17 weeks.

## Checks completed so far

[Badenoch and colleagues](https://link.springer.com/article/10.1007/s11357-025-02028-3) provide [data](https://zenodo.org/records/17780311) and [analysis code](https://github.com/BrettonB/AgingDrugOmics/tree/b4ee05490444501fdd2b157f81a0781f07fd52f0). The file structure and label assignment have been checked. Model fitting and independent evaluation remain open.

In [FM.csv](learn.html#files), FM names the filtered metabolite dataset and CSV (comma-separated values) is the plain-text table format. [Column names and group codes](learn.html#groups).

The full `FM.csv` contains 278 rows, 1,057 columns and 275 distinct `Mouse` values. Filtering by `Grp_Sex` gives 25 rows for controls in `M_Cont_12`. The intervention groups `M_Aca`, `M_Cana`, `M_17aE2`, `M_CR` and `M_Rapa` contribute 14, 15, 14, 13 and 13 rows respectively. **That gives 94 rows and 93 identifiers.** One identifier in `M_Cana` appears twice with different measurements. Keep those rows together in all splits pending clarification. Repeat the analysis with both excluded.

[The authors’ code](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L18-L26) assigns each mouse in a group the same change in median lifespan from prior studies. The individual survival times cannot be recovered from those labels. All five active interventions in this comparison had previously shown benefit. The authors report a lack of plasma from interventions known to offer no lifespan extension. Even five accurate predictions would leave open whether the model can recognize lack of benefit.

### How to test the prediction

1. Check the [Zenodo data](https://zenodo.org/records/17780311) against code revision `b4ee054`. The MD5 checksum of `FM.csv` is `938390a06201130ef38d9cccd9d383ca`. First reproduce Step2 and Step4, recording the source of the control values.
2. For the independent analysis, hold out an entire intervention at a time. Reserve separate controls for evaluation. Exclude indices, identifiers and group labels from predictors. Fit transformations and tune parameters within training splits only.
3. Compare the mean of the four known interventions, ridge regression and XGBoost. For each held-out group, report the prediction relative to controls, published value, absolute error and variation across control splits. Give interventions equal weight in the average error. Permute labels at the group level as a check.
4. Limit the search for negative examples to 24 hours. Match species, sex, age, collection time, specimen, assay platform, control and endpoint. Distinguish a small effect with a tight interval from an inconclusive estimate with a wide interval spanning zero.

**When to stop.** Stop tuning if the result depends on a single group or disappears with different controls. If only survival outcomes are available for ineffective interventions, report the false benefit rate as unknown. Practice the method on trial data. Resume external biological validation once compatible measurements become available.

<div id="mechanisms"></div>

## One marker, multiple mechanisms

Suppose processes A and B both increase marker M. One improves organ function and the other accompanies damage. An intervention may also cause harm through a third pathway that leaves M unchanged. This schematic is a thought experiment.

```text
Intervention → A → M       A → organ function → outcome
Intervention → B → M       B → damage         → outcome
Intervention → separate adverse pathway       → outcome
Baseline state → M and outcome
```

Let the change in M equal A + B and the change in a favorable outcome equal A − B. With A = 2 and B = 0, both rise by 2. With A = 0 and B = 2, the marker still rises by 2 while the outcome falls by 2. Collecting more measurements of M alone cannot resolve the contributions in this example.

**Separate questions.** What is the total effect of the intervention? How much can be attributed to the pathway through A? Does M itself influence the outcome or simply reflect both processes? In A → M ← B, selecting on equal post-treatment values of M can induce dependence between A and B. Automatically adjusting for M can bias an estimate. Selectively blocking A also changes the question because the original intervention could act on both paths.

To distinguish hypotheses, seek baseline and follow-up measurements, independent readouts for A and B, interventions that shift these paths in different proportions and follow-up of the actual endpoint. For each arrow record source, species, tissue, exposure, timing, assay, direction, uncertainty, competing explanation and an observation that would refute it. Record unmeasured harms separately.

A clinical example is [ILLUMINATE](https://pubmed.ncbi.nlm.nih.gov/17984165/). HDL cholesterol rose in the torcetrapib arm and all-cause mortality was higher than in controls. This result alone cannot attribute the harm to the HDL increase itself.

<h2 id="plan">Year plan</h2>

### [Months 1–3 · Pilot](https://github.com/Robopoopich/longevity/milestone/1) · 44–68 h

- [#1 Define the unit of analysis and lock the FM protocol](https://github.com/Robopoopich/longevity/issues/1) · 8–12 h
- [#2 Reproduce one published FM result](https://github.com/Robopoopich/longevity/issues/2) · 16–24 h
- [#3 Test transfer to unseen interventions](https://github.com/Robopoopich/longevity/issues/3) · 20–32 h

### [Months 4–6 · Mechanisms and feasibility](https://github.com/Robopoopich/longevity/milestone/2) · 52–80 h

- [#4 Find compatible null or harmful interventions](https://github.com/Robopoopich/longevity/issues/4) · 16–24 h
- [#5 Map two mechanisms and one bypass pathway](https://github.com/Robopoopich/longevity/issues/5) · 24–36 h
- [#6 Decide whether to proceed, redirect or stop](https://github.com/Robopoopich/longevity/issues/6) · 12–20 h

### [Months 7–9 · Transfer across studies](https://github.com/Robopoopich/longevity/milestone/3) · 44–72 h

- [#7 Practice on 26 randomized trials](https://github.com/Robopoopich/longevity/issues/7) · 20–32 h
- [#8 Run external validation or a synthetic stress test](https://github.com/Robopoopich/longevity/issues/8) · 24–40 h

### [Months 10–12 · Limits and report](https://github.com/Robopoopich/longevity/milestone/4) · 40–60 h

- [#9 Check missed harms and when to abstain](https://github.com/Robopoopich/longevity/issues/9) · 24–36 h
- [#10 Release a reproducible report and choose one next question](https://github.com/Robopoopich/longevity/issues/10) · 16–24 h

<h2 id="tools">What to reuse</h2>

**Pilot.** [AgingDrugOmics](https://github.com/BrettonB/AgingDrugOmics/tree/b4ee05490444501fdd2b157f81a0781f07fd52f0) (MIT code, [CC BY 4.0 data](https://zenodo.org/records/17780311)) supplies the reference implementation. Run [XGBoost](https://github.com/dmlc/xgboost) (Apache 2.0) with the published settings. Build the splits, label checks and group error report locally. Defer complex model tuning until transfer has been evaluated.

**Finding comparisons.** Use [DrugAge](https://www.genomics.senescence.info/drugs/) to find lifespan studies and [NIA ITP](https://www.jax.org/research-and-faculty/research-centers/aging-center/research/itp) for standardized mouse trials, including [eight negative results](https://pubmed.ncbi.nlm.nih.gov/41843349/). [ClockBase](https://www.clockbase.org/home) helps search interventions by molecular age estimates. For each candidate, check whether early measurements and later outcomes are available for comparable groups.

**Mechanisms.** Look up target–disease links in [Open Targets](https://platform-docs.opentargets.org/) and pathways in [Reactome](https://reactome.org/download-data). Use [DAGitty](https://dagitty.net/manual-3.x.pdf) to check graphs and [DoWhy](https://github.com/py-why/dowhy) (MIT) to state assumptions. [decoupler](https://github.com/scverse/decoupler) (BSD-3-Clause) is useful with suitable molecular features and target sets. A database link alone cannot establish causal direction in a given tissue.

**Later work.** [Biolearn](https://github.com/bio-learn/biolearn) (BSD) and [pyaging](https://github.com/lucascamillomd/pyaging) (MIT) implement aging clocks. Use them as benchmarks when inputs match. [lifelines](https://github.com/CamDavidsonPilon/lifelines) (MIT) and [scikit-survival](https://github.com/sebp/scikit-survival) (GPL-3.0) cover survival analysis. [OHDSI CohortMethod](https://github.com/ohdsi/cohortmethod) (Apache 2.0) is useful with access to observational cohorts in OMOP. Check code, model weights and data licenses separately before redistribution.

### What commercial platforms already do

- [Certara Simcyp](https://www.certara.com/app/uploads/2023/01/Certara_Brochure_Simcyp-PBPK-V22-2023-final-2.pdf) models drug concentrations and interactions. [PK-Sim and MoBi](https://github.com/Open-Systems-Pharmacology/Suite/blob/develop/LICENSE) (GPL-2.0 with project clarifications) are open tools for exposure modeling. Consider this for a specific drug with measured concentrations.
- [Unlearn PROCOVA](https://www.ema.europa.eu/en/documents/regulatory-procedural-guideline/qualification-opinion-prognostic-covariate-adjustment-procovatm_en.pdf) uses outcome predictions for statistical adjustment in randomized trials. Study its approach to prognostic model evaluation and prespecifying the analysis.
- [Insilico Medicine PandaOmics](https://pharma.ai/pandaomics/help) helps prioritize biological targets. For a single mechanism, begin with open resources and primary studies.

The pilot assumes no commercial subscriptions. The main gap is comparable measurements across interventions with different outcomes. A commercial platform alone cannot fill that gap.

<h2 id="study">What to learn along the way</h2>

[Biology for analysts](learn.html) · a short introduction and 14 [illustrated lessons](learn.html#lesson-15), each with a worked example, an exercise and an explanation. Optional [code and data](learn.html#workbook) are available for independent practice.

1. **Measurements and transfer.** Read [EMBL-EBI materials](https://www.ebi.ac.uk/training/materials/metabolomics-analysis-materials/other-metabolomics-materials/lc-gc-ms-data-acquisition-and-data-processing/) on mass spectrometry data processing and [scikit-learn on grouped splits](https://scikit-learn.org/stable/modules/cross_validation.html). List potential lab and computational sources of leakage in FM.
2. **Post-treatment causal diagrams.** Use the [DAGitty manual](https://dagitty.net/manual-3.x.pdf) and [Reactome browser](https://reactome.org/documentation/userguide/pathway-browser). Draw two diagrams for one marker and check which adjustments each question permits.
3. **Surrogate endpoints.** Study [validation across trials](https://pubmed.ncbi.nlm.nih.gov/19826362/) and [conditions under which a surrogate may mislead](https://pubmed.ncbi.nlm.nih.gov/21590703/). With `colorectal` from the [Surrogate R package](https://cran.r-project.org/web/packages/Surrogate/Surrogate.pdf#page=31), hold out each of 26 trials in turn. Compare the association of individual response with survival against the association of **treatment effects** on both endpoints across trials. Account for uncertainty in effect estimates with a [hierarchical model](https://www.pymc.io/projects/examples/en/stable/generalized_linear_models/multilevel_modeling.html). This oncology example tests the method.
4. **Censoring and harm.** Review [survival model evaluation](https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html) and the [ClinicalTrials.gov data structure](https://clinicaltrials.gov/data-api/about-api/study-data-structure). For one study, list observation windows, denominators, losses to follow-up and unmeasured outcomes. If offspring development was never followed, the risk remains unknown.

## Outside the first year

[NHANES linked mortality data](https://www.cdc.gov/nchs/linked-data/mortality-files/) and [Delphi-2M](https://pubmed.ncbi.nlm.nih.gov/40963019/) are starting points for a separate risk and disease trajectory project. Personal drug effect predictions, a whole-body model and a general molecular data platform would each require a separate project. This year’s deliverable is a reproducible test of one question, including negative results and criteria for declining to predict. This research plan cannot guide treatment selection.

[From biochemistry to whole-body models and population studies](learn.html#roadmap) · How the first year connects to the long-term goal.
