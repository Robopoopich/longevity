# Biology for analysts in six sessions

[Research plan](research.html) · [First 90 minutes](#start) · [Mechanisms and aging](#next) · [Later topics](#later)

**The first three sessions prepare you to open a mouse metabolomics table and explain the measurement, comparison and source of the longevity prediction.** Then start [issue #1](https://github.com/Robopoopich/longevity/issues/1). Save the next three sessions for the biological interpretation.

Set aside 30 minutes per session. Spend 15 minutes on the material, 10 on a figure or dataset and 5 testing yourself from memory. These are study budgets, not video lengths. Move on when you can answer the question.

<h2 id="start">Day 1 · What does a number in the table mean?</h2>

### 1. From cells to metabolites

**Watch.** Review [What is a cell?](https://www.yourgenome.org/theme/what-is-a-cell/) and watch [From DNA to protein](https://www.yourgenome.org/theme/from-dna-to-protein/) on YourGenome. Follow the journey from the nucleus to a ribosome. Two optional animations in Russian cover [cells](https://postnauka.org/animate/88765) and [proteins](https://postnauka.org/animate/79372).

**Remember.** A cell transcribes a stretch of DNA into RNA. A ribosome reads messenger RNA to assemble a protein from amino acids. Many proteins act as enzymes that speed up chemical reactions. Small molecules involved in metabolism are called metabolites. Alanine is both an amino acid and a metabolite.

**Try it.** Draw “gene → RNA → enzyme → reaction → amount of a substance in plasma”. Mark what the `Alanine` column captures. What might have changed if its signal increased?

<details><summary>Check · Can alanine reveal the activity of one enzyme?</summary>
<p>A single measurement is insufficient. Production may have increased, use may have fallen or transport between tissues and blood may have changed. Plasma alone cannot locate the tissue responsible.</p>
</details>

### 2. How plasma becomes a CSV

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

<details><summary>Check · How do you read the difference in medians?</summary>
<p>For Zenodo record 17780311 the output is <code>25 13 0.029 1.021</code>. The difference on the log₂ scale corresponds to about 2.1% higher median signal in M_Rapa. This descriptive comparison gives no units of mmol/L, uncertainty estimate or evidence of benefit. Check the file version, filters and scale if your result differs.</p>
</details>

### 3. What the model predicts

**Read.** Compare [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/) with [lines 18–26 of the original code](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L18-L26). Find where the five interventions are assigned percentage changes in median lifespan. Distinguish `Lifespan_Increased2` from the numerical regression target.

**Try it.** Classify the columns by role. Set aside the row index, `Mouse`, `Sex`, `Grp`, `Grp_Sex` and `Lifespan_Increased2`. Write one sentence explaining what you test when you exclude all `M_Rapa` rows from training.

<details><summary>Check · Do the 13 M_Rapa rows give 13 independent lifespan measurements?</summary>
<p>The 13 samples have different measurements but share a historical intervention effect. Holding out all M_Rapa rows tests transfer to a different intervention. The label cannot recover individual survival times. Trace the source of control values separately.</p>
</details>

**Start the pilot.** Fill out four lines for the [FM protocol](https://github.com/Robopoopich/longevity/issues/1). Leave gaps where evidence is missing.

```text
Specimen and observation unit —
Feature, assay and scale —
Target source and evaluation unit —
Alternative explanations for the group difference —
```

<h2 id="next">Day 2 · From signal to mechanism</h2>

### 4. How one signal can trigger several responses

**Watch one.** Choose [Intro to Cell Signaling](https://www.youtube.com/watch?v=-dbRterutHY) by Amoeba Sisters or [intracellular signaling on PostNauka](https://postnauka.org/video/37117) in Russian. Stop when you can identify the signaling molecule, receptor, internal signal transmission and cellular response.

**Try it.** Draw two paths from a single intervention. Have one change production and the other consumption. Add a path to health that bypasses the marker. Compare your diagram with the [worked example](research.html#mechanisms).

<details><summary>Check · What would help distinguish the explanations?</summary>
<p>Propose a separate readout for each path and specify tissue and time. For example, estimate production and consumption separately. The same concentration can recur at different rates of both processes.</p>
</details>

### 5. One pathway in aging research

**Watch.** Use just **11:24–13:40** of Michael Hall’s [The Story of TOR](https://www.ibiology.org/cell-biology/target-rapamycin/). A transcript is available. Open [amino acid regulation of mTORC1](https://reactome.org/content/detail/R-HSA-9639288) in Reactome. For help, take only *What is Reactome?* and *Searching Reactome* from [Reactome Quick Tour](https://www.ebi.ac.uk/training/online/courses/reactome-quick-tour/).

**Try it.** Write down the input signal, what TOR regulates and the outcome shown in the lecture. Compare these with the abstract of a [mouse rapamycin study](https://pubmed.ncbi.nlm.nih.gov/19587680/). Which species appear in the three sources?

<details><summary>Check · What carries across sources?</summary>
<p>The lecture illustrates cell size in fruit flies. The Reactome pathway refers to humans. The mouse study measures survival. A shared mechanism suggests a hypothesis but provides no numerical estimate of the human effect.</p>
</details>

### 6. When detecting exposure fails to predict benefit

**Read.** Open just the abstract of [Hallmarks of Aging](https://pubmed.ncbi.nlm.nih.gov/36599349/). Locate deregulated nutrient sensing and disabled macroautophagy, a disruption of the cellular recycling process. Skip memorizing the entire list. An optional Russian introduction is [What is aging?](https://postnauka.org/video/155226) by Vadim Gladyshev.

**Try it.** Find the transfer from males to females in [Figure 3 and the accompanying text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/). Compare `Cana` and `Rapa`. For each, record the metabolite prediction and the prior female survival results.

<details><summary>Check · In which direction did the model err?</summary>
<p>The authors report that the male-trained metabolite model predicted benefit for Cana in females where earlier evidence did not show lifespan extension. For Rapa it missed a known benefit. This motivates testing dependence on sex and intervention. Two cases cannot establish error rates.</p>
</details>

<h2 id="later">Materials for later tasks</h2>

- **Before [#5](https://github.com/Robopoopich/longevity/issues/5) · 20 minutes.** Read the first paragraphs on [drug concentrations over time](https://www.msdmanuals.com/professional/clinical-pharmacology/pharmacokinetics/overview-of-pharmacokinetics) and [effects on the body](https://www.msdmanuals.com/professional/clinical-pharmacology/pharmacodynamics/overview-of-pharmacodynamics). Sketch concentration and response over time and explain a possible delay.
- **Before [#7](https://github.com/Robopoopich/longevity/issues/7) · 20 minutes.** Find the [FDA definition of surrogate endpoints](https://www.fda.gov/drugs/development-resources/surrogate-endpoint-resources-drug-and-biologic-development) and read the [abstract on validation across trials](https://pubmed.ncbi.nlm.nih.gov/19826362/). Explain why predicting an individual outcome and predicting treatment effects across trials require different data.
- **Before [#9](https://github.com/Robopoopich/longevity/issues/9) · 15 minutes.** Find `adverseEventsModule` in the [ClinicalTrials.gov data structure](https://clinicaltrials.gov/data-api/about-api/study-data-structure). List observation window, participants at risk and participants affected. Distinguish zero events from missing observation.

**What to skip.** Python and familiar regression methods suffice for the first experiment. Revisit deep learning when you have a specific model to benchmark and sufficient independent data. Revisit differential equations when you need time dynamics. Even with a ready-made solver, check units, initial conditions and agreement with measurements.

[Research plan](research.html) · [Data source and license](https://zenodo.org/records/17780311)
