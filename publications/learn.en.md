# Biology for analysts · From plasma to prediction

[Research plan](research.html) · [Course map](#map) · [Dubynin review](#dubynin) · [FM lab](#pilot) · [Readiness check](#ready) · [Mechanisms](#next) · [Next modules](#later)

**Why take this course?** Suppose ten interventions are available but only two can enter a long follow-up study. Could early blood measurements help select the strongest candidates? Before trusting a model with that choice, test it where outcomes are known. In [AgingDrugOmics](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/) we work with mice and group outcomes from earlier studies.

<h2 id="map">The big picture · From a drug effect to a decision</h2>

**One case throughout.** Canagliflozin affects renal glucose reabsorption. In a [mouse study](https://pubmed.ncbi.nlm.nih.gov/32990681/), glucose measures improved in both sexes. Lifespan extension was observed in males. What would we have learned if we had measured only glucose?

<div class="card-grid">
<a class="card" href="#start">1 · What do we measure?<small>Cell → tissue → plasma → instrument signal. Interpret a single column.</small></a>
<a class="card" href="#pilot">2 · What do we predict?<small>Plasma profile → model → group prediction. Compare with a historical label.</small></a>
<a class="card" href="#next">3 · Where does prediction fail?<small>Different sex or mechanism → different outcome relationship. Find missing pathways.</small></a>
<a class="card" href="#later">4 · Which decision is justified?<small>New evidence → benefit and harm assessment → further testing or abstention.</small></a>
</div>

**How the levels connect.** After a meal, glucose enters the blood through the intestine. Rising glucose stimulates pancreatic insulin release. Muscles adjust uptake, the liver changes its release of glucose and the kidneys return part of the filtered glucose to blood. Such [feedback regulation](https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance) can keep a measurement within a narrow range while organ activity changes.

The path branches. On one branch we can measure plasma molecules. On another, organ function, diseases and adverse effects develop over time. These branches can intersect. The course asks when the first can predict the second.

> **Keep one running case note on Cana.** Fill in four lines as you go, covering the measurement, mechanism, prediction and a test that could refute it. Compare with the [worked example](#synthesis) at the end. Use [Dubynin’s lectures](#dubynin) for optional review in Russian.

### How to study

- **Protocol [#1](https://github.com/Robopoopich/longevity/issues/1) · 3 hours.** Sessions 1–3 at 30 minutes each, then A and B at 45 minutes each. Describe samples, measurements and labels.
- **Reproduction [#2](https://github.com/Robopoopich/longevity/issues/2) and independent evaluation [#3](https://github.com/Robopoopich/longevity/issues/3) · another 90 minutes.** Sessions C and D. Trace one published intervention result and design an independent test.
- **Interpretation · another 90 minutes.** Sessions 4–6 bring the core course to 6 hours. Sessions 7–10 add about four hours as issues #4–10 come up.

These estimates cover learning. The full pilot including analysis and reporting still takes an estimated 44–68 hours. Reserve half of each session for practice. Already finished the original six sessions? Go directly to the [lab](#pilot).

<h2 id="start">Introduction · What does a number in the table mean?</h2>

### 1. From cells to metabolites

**Purpose.** Distinguish alanine from the proteins involved in its metabolism. This will help you choose a second measurement to test a mechanism when one concentration leaves several explanations open. [Review enzymes](#enzymes).

**Watch.** Review [What is a cell?](https://www.yourgenome.org/theme/what-is-a-cell/) and watch [From DNA to protein](https://www.yourgenome.org/theme/from-dna-to-protein/) on YourGenome. Follow the journey from the nucleus to a ribosome. Two optional animations in Russian cover [cells](https://postnauka.org/animate/88765) and [proteins](https://postnauka.org/animate/79372).

**Remember.** A cell transcribes a stretch of DNA into RNA. A ribosome reads messenger RNA to assemble a protein from amino acids. Many proteins act as enzymes that speed up chemical reactions. Small molecules involved in metabolism are called metabolites. Alanine is both an amino acid and a metabolite.

**Try it.** Draw “gene → RNA → enzyme → reaction → amount of a substance in plasma”. Mark what the `Alanine` column captures. What might have changed if its signal increased?

<details data-step="1"><summary>Check · Can alanine reveal the activity of one enzyme?</summary>
<p>A single measurement is insufficient. Production may have increased, use may have fallen or transport between tissues and blood may have changed. Plasma alone cannot locate the tissue responsible.</p>
</details>

### 2. How plasma becomes a CSV

**Purpose.** Trace a sample to a number. The protocol needs to specify which columns can be compared and what units the difference carries. [Review blood composition](#plasma).

**Read selectively.** Open four short pages of the free, one-hour [EMBL-EBI metabolomics course](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/) in order.

1. [Metabolic reactions](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/the-metabolome-and-metabolic-reactions/) shows how one reaction supplies the next.
2. [Design experiment](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/designing-a-metabolomics-study/design-experiment/) covers sample differences that may distort comparisons.
3. [Mass spectrometry](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/designing-a-metabolomics-study/mass-spectrometry/) explains what the instrument detects. Stop after the first diagram and its explanation.
4. [Data processing](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/designing-a-metabolomics-study/data-processing/) explains the conversion to a feature table. Skip NMR and instrument engineering for now.

**Try it.** Search [Badenoch et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/) for *Datasets* and *SERRF*. Download just [FM.csv from Zenodo](https://zenodo.org/records/17780311/files/FM.csv?download=1) into the directory containing your Python script. FM stands for *filtered metabolite*. The authors selected features with annotations at different confidence levels, normalized the signal and applied log₂. Avoid a second log transformation.

```python
from csv import DictReader
from statistics import median

with open("FM.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(DictReader(f))

def values(group):
    return [float(r["Alanine"]) for r in rows if r["Grp_Sex"] == group]

ctrl, rapa = values("M_Cont_12"), values("M_Rapa")
delta = median(rapa) - median(ctrl)
print(len(ctrl), len(rapa), round(delta, 3), round(2**delta, 3))
```

<details data-step="2"><summary>Check · How do you read the difference in medians?</summary>
<p>For Zenodo record 17780311 the output is <code>25 13 0.029 1.021</code>. The difference on the log₂ scale corresponds to about 2.1% higher median signal in M_Rapa. This descriptive comparison gives no units of mmol/L, uncertainty estimate or evidence of benefit. Check the file version, filters and scale if your result differs.</p>
</details>

### 3. What the model predicts

**Purpose.** Identify whose outcome the label describes. This determines how many independent examples there are and whether an individual mouse outcome can be predicted.

**Read.** Compare [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/) with [lines 18–26 of the original code](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L18-L26). Find where the five interventions are assigned percentage changes in median lifespan. Distinguish `Lifespan_Increased2` from the numerical regression target.

**Try it.** Classify the columns by role. Set aside the row index, `Mouse`, `Sex`, `Grp`, `Grp_Sex` and `Lifespan_Increased2`. Write one sentence explaining what you test when you exclude all `M_Rapa` rows from training.

<details data-step="3"><summary>Check · Do the 13 M_Rapa rows give 13 independent lifespan measurements?</summary>
<p>The 13 samples have different measurements but share a historical intervention effect. Holding out all M_Rapa rows tests transfer to a different intervention. The label cannot recover individual survival times. Trace the source of control values separately.</p>
</details>

**Draft the protocol.** Fill out four lines for the [FM protocol](https://github.com/Robopoopich/longevity/issues/1). Leave gaps where evidence is missing.

```text
Specimen and observation unit —
Feature, assay and scale —
Target source and evaluation unit —
Alternative explanations for the group difference —
```

**Cana note · Measurement.** Record what was sampled per mouse and what came from previous group studies. Underline the number that cannot be assigned as an individual outcome.

<h2 id="pilot">AgingDrugOmics lab · Four 45-minute sessions</h2>

[Open the workbook](https://github.com/Robopoopich/longevity/blob/main/publications/fm_workbook.ipynb) · [Download .ipynb](https://raw.githubusercontent.com/Robopoopich/longevity/main/publications/fm_workbook.ipynb)

Open in Jupyter or VS Code with a Python 3.10+ kernel. If your browser shows text, save it with the .ipynb extension. No extra packages required. The cells read three public files online. Predict each result before running the cell. The checks below also give reference values.

### A. What changes in the body?

**Purpose.** Find two explanations for one blood reading. Use them to pick a measurement that can distinguish [intestinal](#gut), [renal](#renal) and [hormonal](#insulin) effects.

**Start with physiology.** Read just the insulin explanation at [NIDDK](https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance). After a meal, carbohydrates are broken down and glucose is absorbed in the intestine. The pancreas releases insulin. It helps muscle and fat take up glucose and reduces liver glucose production. The kidneys return filtered glucose to the bloodstream. One plasma measurement reflects several processes.

**Read five entries in the [code](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L18-L26).** The numbers are assigned historical percentage changes in male median lifespan. These cannot rank treatment efficacy in humans.

- **M_Aca · 22.** [Acarbose](https://pubmed.ncbi.nlm.nih.gov/30688027/) slows digestion of some carbohydrates in the gut. Sampling time relative to food matters.
- **M_Cana · 14.** [Canagliflozin](https://pubmed.ncbi.nlm.nih.gov/32990681/) reduces renal glucose reabsorption. Glucose measures improved in both sexes of mice, while lifespan benefit was seen in males.
- **M_Rapa · 23.** [Rapamycin](https://www.ibiology.org/cell-biology/target-rapamycin/) affects TOR signaling, which regulates growth and metabolism. Plasma does not measure activity in every organ directly.
- **M_17aE2 · 12.** [17α-estradiol](https://pubmed.ncbi.nlm.nih.gov/33788371/) is a hormonal intervention. Check sex and starting age across studies.
- **M_CR · 32.** The [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/) includes calorie restriction, a change in diet. Control M_Cont_12 starts with label 0.

**Exercise.** Suppose glucose falls by the same amount with Aca and Cana. Which additional measurement could distinguish the mechanisms? In cell 2 compare alanine across all five groups. Do five positive labels imply a shared direction?

<details data-step="A"><summary>Check · Same level, different mechanisms</summary>
<p>Consider post-meal glucose trajectories and urinary glucose loss. The median alanine signal ratio to control is about 1.021 for Rapa and 0.876 for Aca. There is no common sign. A given pool size can coexist with both high or both low rates of production and consumption.</p>
</details>

### B. What the instrument detects and what the CSV omits

**Purpose.** Separate animal differences from instrument batch differences. Decide which comparisons are usable and which metadata you would need to request.

**Reconstruct the experiment.** Search the [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/) for *4 months*, *12-month-old* and *Datasets*. In the main UM-HET3 mouse comparison, interventions began at 4 months and plasma was collected at 12. This is a comparison across groups after eight months of exposure. Individual changes from baseline would require paired pre-intervention samples.

**From sample to feature.** Plasma is the liquid portion of blood. Chromatography separates a mixture over time. A mass spectrometer detects ions by mass-to-charge ratio. Peak height or area depends on amount and instrument response. Absolute concentrations require calibration. An annotation may identify a compound or suggest only a class. FM includes MSI confidence levels 1–3. Review [measurement quality](https://www.ebi.ac.uk/training/materials/metabolomics-analysis-materials/introduction-to-lc-ms-platforms-data-types-and-quality-assessment-of-data/) and the [SERRF abstract](https://pubmed.ncbi.nlm.nih.gov/30758187/).

**Exercise.** Count samples and IDs in cell 1. Sort sex, group, repeated ID, time of last meal, run order and batch into “checkable in file” and “requires metadata”. How does a technical quality control differ from the mouse control group?

<details data-step="B"><summary>Check · Ready for protocol #1?</summary>
<p>94 rows, 93 IDs. Keep the repeated M_Cana ID together in each split and repeat without these rows. Meal timing and run order are unavailable in FM.csv. A pooled quality control helps track instrument drift. Control mice provide a biological comparison. If a batch contains all and only one group, treatment and batch effects may be inseparable.</p>
</details>

### C. Where the rapamycin number comes from

**Purpose.** Trace a prediction by hand. If your result differs from the publication, you will be able to check each step from assigning targets to subtracting the control.

**Trace one result.** Open [Step2](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step2_GeneratePythonControlData/GenerateControlFuncs.py#L125-L153), [Step4](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L74-L105) and the [results](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/Combined_Results_LOO_analysis.xlsx) at revision b4ee054. Use cells 3–5 to distinguish three quantities.

1. Holding out all 13 M_Rapa rows leaves 81 rows from four interventions and controls. The 23% label comes from earlier studies. The other four active labels average 20%.
2. Filter the [Step2 workbook](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step2_GeneratePythonControlData/XGBoost_Analysis_10k_20i_details_fig1_Control_Results.xlsx) to FM and M_Cont_12. There are 25 control IDs × 20 iterations. The median of 500 Prediction values is **6.20347075**. These are predictions, not observed survival benefits.
3. The [saved Step4 notebook](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOO.ipynb) and output workbook use **6.10968637** for controls. The M_Rapa median prediction is 11.34048138. Tx_Control is the difference of **5.230795 percentage points**.

**Exercise.** Compare direction and magnitude to the historical label. Locate the control value before and after fitting in [the function](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L74-L165).

<details data-step="C"><summary>Check · Why would changing only the subtraction fail?</summary>
<p>The direction matches. A contrast of 5.23 is much smaller than the label of 23. Step4 replaces training targets for controls with the control median and then subtracts it from predictions. The input file and saved output imply different medians for unknown reasons. Record both scenarios and compare after refitting. This discrepancy alone does not invalidate the paper.</p>
</details>

### D. How to test a novel intervention

**Purpose.** Recreate the point at which a new intervention has no known outcome. This tests whether the forecast could help prioritize candidates for a subsequent experiment.

**Separate two tasks.** For [#2](https://github.com/Robopoopich/longevity/issues/2) retain the original rules and [package versions](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Package_Info/pythonStep4_environment.txt) and store new outputs separately. For [#3](https://github.com/Robopoopich/longevity/issues/3) prespecify an independent evaluation. Read only [Leave One Group Out](https://scikit-learn.org/stable/modules/cross_validation.html#leave-one-group-out).

**Exercise.** Find the generated Mouse_ID in [feature selection](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L68-L104). Is it excluded from predictor_vars? What happens if rows are ordered by intervention? Plan a comparison changing one condition at a time.

<details data-step="D"><summary>Check · What needs to stay hidden?</summary>
<p>This version generates Mouse_ID from row position and omits it from the exclusion list. The magnitude of any leakage is unknown. Compare with and without the ID. Then reserve evaluation controls, recompute control values without the held-out intervention using training data alone and fit all available transformations within training. Upstream processing cannot be independently verified from FM alone. Compare all five groups against the mean of four known interventions and a linear model.</p>
</details>

<h2 id="ready">Readiness check · Without hints</h2>

Use **M_Cana** instead of M_Rapa. In ten minutes explain the site of action, why glucose and longevity can diverge, where the label comes from, which rows must stay together and which value to compare with control. Check cells 1 and 5.

**Reference.** Kidney, 15 rows with one repeated ID, a group label of 14% and a published contrast of about 11.91 percentage points. If you can explain each number and suggest an alternative explanation for the signal, start reproduction. Review A and B for biological questions or C and D for the numerical ones.

**Cana note · Mechanism and prediction.** Draw one arrow for the drug’s effect in the kidney. Write the label and control contrast alongside it. Which number was the model meant to predict?

<h2 id="next">Interpretation · From signal to mechanism</h2>

### 4. How one signal can trigger several responses

**Purpose.** Ask whether an intervention can affect a marker and health along separate paths. Use the answer to list other measurements that could reveal missed harms. [Review receptors](#receptors).

**Watch one.** Choose [Intro to Cell Signaling](https://www.youtube.com/watch?v=-dbRterutHY) by Amoeba Sisters or [intracellular signaling on PostNauka](https://postnauka.org/video/37117) in Russian. Stop when you can identify the signaling molecule, receptor, internal signal transmission and cellular response.

**Try it.** Draw two paths from a single intervention. Have one change production and the other consumption. Add a path to health that bypasses the marker. Compare your diagram with the [worked example](research.html#mechanisms).

<details data-step="4"><summary>Check · What would help distinguish the explanations?</summary>
<p>Propose a separate readout for each path and specify tissue and time. For example, estimate production and consumption separately. The same concentration can recur at different rates of both processes.</p>
</details>

### 5. One pathway in aging research

**Purpose.** Separate the energy available to a cell from the regulation of growth. Watch for the step from measuring cell size to hypothesizing longer survival. [Review ATP](#energy).

**Watch.** Use just **11:24–13:40** of Michael Hall’s [The Story of TOR](https://www.ibiology.org/cell-biology/target-rapamycin/). A transcript is available. Open [amino acid regulation of mTORC1](https://reactome.org/content/detail/R-HSA-9639288) in Reactome. For help, take only *What is Reactome?* and *Searching Reactome* from [Reactome Quick Tour](https://www.ebi.ac.uk/training/online/courses/reactome-quick-tour/).

**Try it.** Write down the input signal, what TOR regulates and the outcome shown in the lecture. Compare these with the abstract of a [mouse rapamycin study](https://pubmed.ncbi.nlm.nih.gov/19587680/). Which species appear in the three sources?

<details data-step="5"><summary>Check · What carries across sources?</summary>
<p>The lecture illustrates cell size in fruit flies. The Reactome pathway refers to humans. The mouse study measures survival. A shared mechanism suggests a hypothesis but provides no numerical estimate of the human effect.</p>
</details>

### 6. When detecting exposure fails to predict benefit

**Purpose.** Identify a population in which the signal changes meaning. Use it to set limits on model transfer. [Sex hormones](#hormones) offer one possible hypothesis that still needs testing.

**Read.** Open just the abstract of [Hallmarks of Aging](https://pubmed.ncbi.nlm.nih.gov/36599349/). Locate deregulated nutrient sensing and disabled macroautophagy, a disruption of the cellular recycling process. Skip memorizing the entire list. An optional Russian introduction is [What is aging?](https://postnauka.org/video/155226) by Vadim Gladyshev.

**Try it.** Find the transfer from males to females in [Figure 3 and the accompanying text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/). Compare `Cana` and `Rapa`. For each, record the metabolite prediction and the prior female survival results.

<details data-step="6"><summary>Check · In which direction did the model err?</summary>
<p>The authors report that the male-trained metabolite model predicted benefit for Cana in females where earlier evidence did not show lifespan extension. For Rapa it missed a known benefit. This motivates testing dependence on sex and intervention. Two cases cannot establish error rates.</p>
</details>

**Cana note · Test.** Identify a group where prediction disagreed with observations. State a result that would make you stop using the model to prioritize candidates.

<h2 id="later">Next modules · One hour each</h2>

Spend 20 minutes on links and 40 applying them to a paper or graph. This is foundational preparation for the remaining tasks. Go deeper where uncertainty changes the design or interpretation.

### 7. Negative examples and tissues · [#4](https://github.com/Robopoopich/longevity/issues/4)

**Purpose.** To estimate how often the model signals benefit where none was detected, first establish whether comparable examples exist.

Review [NIA ITP](https://www.jax.org/research-and-faculty/research-centers/aging-center/research/itp) and the abstract of a [study with no detected extension](https://pubmed.ncbi.nlm.nih.gov/41843349/). Compare species, strain, sex, starting age, specimen, timing, platform and outcome against FM. Record data availability for one candidate.

<details data-step="7"><summary>Check your understanding</summary>
<p>Explain why liver samples cannot simply be labeled as negatives for a plasma model. If only survival results exist, the inputs are missing. A wide interval around zero remains inconclusive.</p>
</details>

### 8. From biochemistry to a causal diagram · [#5](https://github.com/Robopoopich/longevity/issues/5) and [#6](https://github.com/Robopoopich/longevity/issues/6)

**Purpose.** Turn a high-ranking feature into a testable hypothesis. For a triglyceride, review [lipid functions](#lipids) and propose two ways its level could change.

Read the opening paragraphs on [pharmacokinetics](https://www.msdmanuals.com/professional/clinical-pharmacology/pharmacokinetics/overview-of-pharmacokinetics) and [pharmacodynamics](https://www.msdmanuals.com/professional/clinical-pharmacology/pharmacodynamics/overview-of-pharmacodynamics). Draw “intervention → tissue concentration → target → response → outcome”. Add one adverse path bypassing the marker. Compare to the [worked example](research.html#mechanisms).

<details data-step="8"><summary>Check your understanding</summary>
<p>Mark each arrow with an observation or hypothesis. Choose a measurement to distinguish competing diagrams. For additional features, review <a href="https://medlineplus.gov/triglycerides.html">triglycerides</a> and the first section of <a href="https://www.ebi.ac.uk/training/online/courses/proteomics-an-introduction/">proteomics</a>. A peptide fragment does not directly measure protein activity.</p>
</details>

### 9. Surrogates and transfer · [#7](https://github.com/Robopoopich/longevity/issues/7) and [#8](https://github.com/Robopoopich/longevity/issues/8)

**Purpose.** Decide when an early measurement can predict a later outcome in a new trial. This is the key question if we want to shorten the wait for evidence.

Read the [FDA definition of surrogate endpoints](https://www.fda.gov/drugs/development-resources/surrogate-endpoint-resources-drug-and-biologic-development) and [abstract on validation across trials](https://pubmed.ncbi.nlm.nih.gov/19826362/). Find the coding of trial, treatment, early response and survival in the [colorectal documentation](https://cran.r-project.org/web/packages/Surrogate/Surrogate.pdf#page=31).

<details data-step="9"><summary>Check your understanding</summary>
<p>Sketch a plot with one point per patient, then a plot with one point per trial showing treatment effects on two endpoints. Explain why the second requires holding out a whole trial. Specify when to abstain for a new mechanism of action.</p>
</details>

### 10. Survival, harm and limits · [#9](https://github.com/Robopoopich/longevity/issues/9) and [#10](https://github.com/Robopoopich/longevity/issues/10)

**Purpose.** Identify harms the study could have missed. Turn that into a rule for withholding predictions and specify the follow-up needed to proceed.

Read the introduction to [survival model evaluation](https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html) and locate `adverseEventsModule` in the [ClinicalTrials.gov data structure](https://clinicaltrials.gov/data-api/about-api/study-data-structure). Record follow-up, denominator, events and losses for one study. Explain how to represent someone lost before an event.

<details data-step="10"><summary>Check your understanding</summary>
<p>Distinguish no harm observed during follow-up, inadequate follow-up and unmeasured outcomes. Separate the observed signal, prediction for another group and claims the data cannot support in the final report.</p>
</details>

<h2 id="synthesis">Putting it together · Should we trust the Cana prediction?</h2>

Close the materials and spend five minutes explaining to a colleague why you would choose or reject a follow-up experiment. Compare the four lines in your notes with this example.

1. **Mechanism.** The kidneys return less glucose to the bloodstream. This accounts for one drug effect. Its contribution to lifespan extension remains hypothetical.
2. **Observation.** In the [survival study](https://pubmed.ncbi.nlm.nih.gov/32990681/), glucose measures improved in both sexes. The lab analyzes a separate set of plasma measurements. Glucose alone cannot reproduce a multifeature model.
3. **Prediction.** Holding out Cana in males gives a [contrast to control](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/Combined_Results_LOO_analysis.xlsx) of about 11.91 percentage points against a 14% historical label. Both refer to groups. On [transfer to females, Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/), the metabolite model predicted benefit where the earlier lifespan study had not shown it.
4. **Next test.** Hold out an entire intervention, prespecify sex-specific analyses and compare predictions in matched examples with and without benefit. A model giving similarly positive scores in both categories cannot yet prioritize candidates reliably.

**Return to the ten candidates.** Five positive examples in males cannot tell us how many ineffective interventions will enter the top two. The next decision is to [seek comparable negatives](https://github.com/Robopoopich/longevity/issues/4). Repeat the four lines for Rapa and identify the direction of error in females.

**What to skip.** Python and familiar regression methods suffice for the first experiment. Revisit deep learning when you have a specific model to benchmark and sufficient independent data. Revisit differential equations when you need time dynamics. Even with a ready-made solver, check units, initial conditions and agreement with measurements.

<h2 id="dubynin">Selective review with Vyacheslav Dubynin</h2>

These optional Russian resources are from Moscow State University’s Teach-in course *100 Hours of School Biology*. The first digit refers to [human anatomy and physiology](https://teach-in.ru/course/one-hundred-hours-of-school-biology) or [general biology](https://teach-in.ru/course/one-hundred-hours-of-school-biology-general-biology), the second to the lecture. Follow a link and seek to the time shown. Page numbers refer to the individual PDF files. Students prepared the notes. Check research claims against primary studies.

**Cana refresher.** For a 26-minute review, watch [blood composition](#plasma), [reabsorption](#renal) and [receptor proteins](#receptors). Use the other segments only when needed. These are outside the core time estimates.

<p id="enzymes"><strong>How does an enzyme change reaction rate?</strong><br><a href="https://teach-in.ru/lecture/2022-01-24-Dubynin-1">2.4 · From gene to metabolite · 1</a> · 22:01–31:11 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-general-biology-MKv1-lecture4.pdf#page=7">Notes, p. 7</a></p>

<p id="plasma"><strong>What can enter plasma from different tissues?</strong><br><a href="https://teach-in.ru/lecture/2021-06-09-Dubynin-2">1.4 · Blood composition · 2, B</a> · 08:38–18:30 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture4.pdf#page=2">Notes, p. 2</a></p>

<p id="gut"><strong>Where are products of digestion absorbed?</strong><br><a href="https://teach-in.ru/lecture/2021-06-18-Dubynin-1">1.9 · Small intestine and Aca · A</a> · 32:03–33:49 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture9.pdf#page=9">Notes, p. 9</a></p>

<p id="renal"><strong>How does glucose return from filtrate to blood?</strong><br><a href="https://teach-in.ru/lecture/2021-06-21-Dubynin-1">1.11 · Reabsorption and Cana · A, 6</a> · 38:20–47:53 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture11.pdf#page=7">Notes, p. 7</a></p>

<p id="insulin"><strong>How does the body respond to incoming glucose?</strong><br><a href="https://teach-in.ru/lecture/2021-06-25-Dubynin-2">1.14 · Pancreas · A, 4</a> · 31:08–58:31 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture14.pdf#page=5">Notes, p. 5</a></p>

<p id="receptors"><strong>How does a cell detect a signal?</strong><br><a href="https://teach-in.ru/lecture/2022-01-24-Dubynin-1">2.4 · Receptor proteins · 4</a> · 51:31–57:46 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-general-biology-MKv1-lecture4.pdf#page=16">Notes, p. 16</a></p>

<p id="energy"><strong>Where does energy from nutrients go?</strong><br><a href="https://teach-in.ru/lecture/2022-05-26-Dubynin">2.10 · Energy metabolism and ATP · 5</a> · 01:22:12–01:26:35 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-general-biology-MKv1-lecture10.pdf#page=19">Notes, p. 19</a></p>

<p id="lipids"><strong>Why store fat?</strong><br><a href="https://teach-in.ru/lecture/2022-01-17-Dubynin">2.3 · Lipids and energy storage · 8</a> · 39:04–46:47 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-general-biology-MKv1-lecture3.pdf#page=10">Notes, p. 10</a></p>

<p id="hormones"><strong>How might sex hormones affect tissue responses?</strong><br><a href="https://teach-in.ru/lecture/2021-06-25-Dubynin-1">1.13 · Hormones as a hypothesis · 6</a> · 48:03–57:47 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture13.pdf#page=9">Notes, p. 9</a></p>

[Course map](#map) · [FM lab](#pilot) · [Readiness check](#ready)

[Research plan](research.html) · [Data source and license](https://zenodo.org/records/17780311)
