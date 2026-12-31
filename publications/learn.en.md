# Biology for analysts

In four sessions we will follow glucose from blood into a cell, examine a drug’s effect and build a metabolic model. All 14 illustrated lessons and exercises are on this page.

<!-- warmup -->

**Two mice show the same fall in blood glucose after a meal. Did the drug work in the same way?**

Suppose one mouse took up more glucose into muscle and the other lost more glucose in urine. Which additional measurement could distinguish the two paths?

<!-- explanation -->

Compare the amount of glucose excreted in urine over the same interval. Higher losses support the second explanation. If losses did not rise, the muscle hypothesis still needs a separate test. Lesson one covers entry into muscle cells and lesson eight shows how kidneys return glucose to blood.

<!-- section -->

An intervention is a change introduced in an experiment, such as a drug or diet.

**The long-term goal** is to predict how an intervention affects different organs, who might benefit and who might experience harm. Start by checking published results. Then reproduce a mathematical model of human physiology and test its predictions in virtual groups and against human studies.

**Year one · What can we trust?**

Expand each stage to see the question, its purpose and the test.

<details class="roadmap">
<summary><strong>1. Biochemistry and lab tests · What changed in the body?</strong></summary>
<p>Trace the journey from blood sample to data table. A substance may rise because production increased or elimination slowed. Check for changes in instrument response as well.</p>
<p><strong>Deliverable.</strong> For each selected measurement, record what was measured, in whom, when and what extra test would distinguish the explanations. Start with published data.</p>
</details>

<details class="roadmap">
<summary><strong>2. Reproducing a model · Can we predict an unseen intervention?</strong></summary>
<p>Reproduce the published mouse analysis. In an independent test, withhold one intervention entirely and check how accurately the model predicts the change in group median lifespan. Repeat for all five interventions.</p>
<p><strong>Deliverable.</strong> Compare five predictions against results from prior studies and a simple average prediction. If the more complex model makes larger errors, investigate before extending it.</p>
</details>

<details class="roadmap">
<summary><strong>3. Benefit and harm · When does a blood signal mislead?</strong></summary>
<p>Seek comparable interventions that changed blood measurements without producing the expected benefit. Check transfer across sexes and mechanisms. Practice testing whether early responses predict later outcomes across clinical trials.</p>
<p><strong>Deliverable.</strong> State when the model can prioritize candidates and when the evidence is insufficient. Without comparable negative examples, the frequency of false predictions of benefit remains unknown.</p>
</details>

**After the pilot · Separate research projects**

These directions extend beyond the one-year plan. Each requires its own data and validation. Reproducing an existing physiological model can proceed regardless of whether the blood-based forecast proves useful.

<details class="roadmap">
<summary><strong>4. Mathematical physiology · How do organs work together?</strong></summary>
<p>Start with an <a href="https://github.com/Open-Systems-Pharmacology/Glucose-Insulin-Model">open model of glucose regulation</a>. It describes how two hormones, insulin and glucagon, help regulate blood glucose. Reproduce published glucose and insulin curves after oral glucose intake. Compare peak height, time to peak and rate of return to baseline.</p>
<p><strong>Why.</strong> The same reading at two hours can hide very different responses in the first hour. Test whether the model predicts an entire curve in a different experiment without refitting.</p>
</details>

<details class="roadmap">
<summary><strong>5. From one system to the whole body · What else might a drug affect?</strong></summary>
<p>Trace a compound from absorption through elimination. Connect a model of drug distribution across organs to its effects in tissues. For the kidney example, test whether the same model can explain drug concentrations in blood, blood glucose and urinary glucose loss together.</p>
<p><strong>Limit.</strong> Each new system requires independent measurements. Accurate whole-body glucose regulation alone cannot predict aging of the heart or brain, or lifespan. Such forecasts require models of long-term change and validation against years of observation.</p>
</details>

<details class="roadmap">
<summary><strong>6. Virtual populations · Who might differ from the average?</strong></summary>
<p>Build a <a href="https://docs.open-systems-pharmacology.org/v12/working-with-pk-sim/pk-sim-documentation/pk-sim-creating-populations">virtual population</a> by varying age, weight and other characteristics across instances of the model. Account for relationships between those characteristics in the real population. Simulate scenarios with and without intervention for each instance.</p>
<p><strong>Deliverable.</strong> Examine the distribution of responses and flag groups where predicted benefit disappears or risk rises. List effects outside the model. More virtual participants cannot reveal a mechanism of harm that the model omits.</p>
</details>

<details class="roadmap">
<summary><strong>7. Human evidence · Do predictions match observed outcomes?</strong></summary>
<p>Freeze predictions before comparison with independent data. In randomized trials, compare the predicted treatment–control difference with the observed one. Use long-term observational data to check transfer to other groups and seek signals of rare or delayed harm, accounting for differences between people receiving different treatments.</p>
<p><strong>Example.</strong> The <a href="https://pubmed.ncbi.nlm.nih.gov/28605608/">CANVAS program</a> studied canagliflozin in people with type 2 diabetes and high cardiovascular risk. Comparison requires predictions of specific events in a similar population over comparable follow-up. A glucose curve alone cannot provide these. Turn any remaining critical uncertainty into a question for a future clinical study.</p>
</details>

<!-- section -->

## 1. Why did a substance increase?

<!-- step 1 | Blood measurements | start 1-from-cells-to-metabolites -->

**Separate a measurement from possible causes.**

Imagine a mouse has more alanine in its blood after receiving a drug. What changed? First consider what determines how much alanine stays in the blood.

**Alanine** is an amino acid, a building block of proteins. Some proteins act as enzymes that speed up reactions producing or consuming alanine. It moves from tissues into the blood and from blood to other tissues. We measure it in **plasma**, the liquid part of blood.

Start with 100 arbitrary units of alanine in plasma. Over one hour 30 units enter and 20 leave. That gives **110**. If 15 enter and 5 leave, the result is the same. Plasma volume stays constant in this example.

### Two mice each went from 100 to 110 units in an hour. What do these measurements establish?

- [ ] Both mice produced more alanine.
- [x] In each mouse, inflow exceeded outflow by 10 units.
- [ ] Both mice eliminated alanine more slowly.

We know the difference between inflow and outflow. To distinguish these explanations, measure at least one process separately. Next we will apply this idea to two drugs.

<!-- section -->

## 2. Two pathways to one reading

<!-- step A | Organ function | a-what-changes-in-the-body -->

**Choose a measurement that can distinguish two mechanisms.**

Consider glucose, a sugar that cells use for energy. After a meal, glucose enters the blood through the intestine. The kidneys filter blood and return some glucose to it. This return is called **reabsorption**.

- **Acarbose (Aca)** slows digestion of some carbohydrates in the gut. Glucose enters the blood more slowly after a meal.
- **Canagliflozin (Cana)** reduces kidney glucose reabsorption. More glucose leaves in urine.

Imagine an identical fall in blood glucose in two groups two hours after eating. You want to know which group experienced a greater change in kidney handling of glucose.

### Which additional measurement would help most?

- [x] Glucose lost in urine over the same period.
- [ ] The same blood sample measured by the same method again.
- [ ] The number of animals in each group.

Urinary glucose loss relates directly to kidney function. Compare under similar conditions while accounting for baseline glucose. Different processes can produce the same blood reading.

<!-- section -->

## 3. How to read one data row

<!-- step 2 | Reading the table | 2-how-plasma-becomes-a-csv files -->

**Read column names and compare two signals.**

AgingDrugOmics measured many small molecules involved in metabolism. They are called **metabolites**. Studying many together is called metabolomics.

**FM.csv** holds selected metabolite measurements. FM stands for *filtered metabolite* and CSV means *comma-separated values*, a plain-text table. Here are two fictional rows using the real column names.

```text
Mouse,Grp_Sex,Alanine
demo1,M_Cont_12,23.20
demo2,M_Rapa,23.23
```

Read left to right for mouse ID, group and instrument signal for alanine. `M` means male and `F` female. `Cont_12` indicates 12-month-old controls, the comparison group. `Rapa` indicates rapamycin.

The authors used a base-two logarithmic scale. To compare signals, subtract the values and raise two to that difference.

### The second mouse has a reading of 23.23 and the first 23.20. What does the difference of 0.03 mean?

- [ ] The second mouse will live 3% longer.
- [ ] The concentration rose by 0.03 millimoles per liter.
- [x] The second mouse has about 2.1% higher signal.

Two raised to 0.03 is about 1.021. This is a ratio of signals in two different mice. Absolute concentration requires instrument calibration. A lifespan claim would require survival data.

<!-- section -->

## 4. Biology or instrument error?

<!-- step B | Measurement quality | b-what-the-instrument-detects-and-what-the-csv-omits -->

**Check whether to trust a group difference.**

The original file has 278 rows. We retain 94 male samples for the first comparison. Interventions began at age 4 months and plasma was collected at 12 months. We see groups after eight months of exposure. Individual changes would require paired baseline samples.

The instrument separates a mixture and records signals. Sensitivity can change during the day. This is called **instrument drift**. To detect it, laboratories repeatedly measure the same quality control sample.

Imagine all control mice were measured in the morning and all treated mice in the evening. Evening signals were higher.

### What should you check before attributing the difference to treatment?

- [ ] Only the average age of the mice.
- [x] Run order and repeated measurements of the quality control sample.
- [ ] The number of columns.

Group and run time coincide. Check whether the instrument signal changed for identical samples. Record a limitation if this information is missing. Control animals supply a biological comparison. A technical control checks the instrument.

<!-- section -->

## 5. Whose lifespan is predicted?

<!-- step 3 | Model target | 3-what-the-model-predicts -->

**Define what a model can learn from these data.**

Now trace the training answer. The authors assigned each mouse a **label** from earlier studies, the percentage change in median lifespan for its group. Median lifespan is the time by which half the group has died.

```text
Group                       Rows    Label
Control                       25       0%
Rapamycin (Rapa)              13      23%
Acarbose (Aca)                14      22%
Canagliflozin (Cana)          15      14%
Calorie restriction (CR)      13      32%
17α-estradiol (17aE2)         14      12%
```

The 13 Rapa mice have different blood measurements. All share the 23% label set in code. The original `Lifespan_Increased2` column contains a category rather than this percentage.

### How many independent rapamycin effect values do these 13 rows supply?

- [ ] 13 individual lifespans.
- [x] One group value.
- [ ] One value per metabolite.

The labels support testing an intervention forecast. Individual lifespans are missing. Five active interventions give just five reference effects despite the much larger row count.

<!-- section -->

## 6. Reconstruct the rapamycin result

<!-- step C | Prediction arithmetic | pilot c-where-the-rapamycin-number-comes-from -->

**Verify one published result by hand.**

Remove all 13 Rapa rows from 94. This leaves 81 training rows. A simple benchmark is the mean of the other four active labels, (22 + 14 + 32 + 12) / 4 = **20%**.

The authors used XGBoost, a model that combines many decision trees. The median Rapa prediction was **11.3405%**. The output table used **6.1097%** as the control reference. This number came from predictions even though the original control label was zero.

We express differences between percentages in **percentage points**. The study subtracts the control reference from the group median prediction. This difference is the contrast.

### Which number belongs in Tx_Control for Rapa?

- [x] About 5.23 percentage points.
- [ ] 23 percentage points.
- [ ] 11.34 percentage points.

11.3405 − 6.1097 ≈ 5.23. The sign matches the historical 23% label, but the magnitude differs considerably. The median of 500 control predictions in the available input sheet is 6.2035 for unknown reasons. The control affects fitting too, so both versions need checking in a full reproduction.

<!-- section -->

## 7. Test a new intervention

<!-- step D | Unseen groups | d-how-to-test-a-novel-intervention ready -->

**Design a test without revealing the answer to the model.**

Imagine we do not yet know the result for Cana. A random split of rows could put some Cana mice in training and reveal the target.

There are 15 Cana rows with one mouse ID appearing twice. Across the 94 rows there are 93 distinct IDs. Keep repeated IDs together and separately repeat the analysis without ambiguous rows.

Exclude mouse identifiers, group names and target labels from model inputs. Even row numbers can reveal the group when rows are sorted by intervention.

### How can you simulate the arrival of an entirely new intervention?

- [ ] Hold out 15 random rows from the whole table.
- [ ] Keep Cana in training but hide its name.
- [x] Exclude all 15 Cana rows before training and recompute controls without them.

That leaves 79 rows before reserving separate evaluation controls. Fit adjustable transformations within training data. For an independent check reserve some controls too. Repeat the test for the other four interventions.

<!-- section -->

## 8. Same signal, opposite outcome

<!-- step 4 | Causes and markers | next 4-how-one-signal-can-trigger-several-responses -->

**Test whether a marker could conceal harm.**

A cell can receive a signal through a receptor, a protein that recognizes a particular molecule. The resulting chain of signals can branch so a single intervention can affect many processes.

A **biomarker** indicates a biological process. Blood glucose reflects part of metabolism. Why might one marker be insufficient?

Imagine two processes A and B that both raise the same marker. A improves organ function, B accompanies damage. In this example marker change equals A + B and change in beneficial function equals A − B.

- Case 1. A = 2 and B = 0. Marker and function both rise by 2.
- Case 2. A = 0 and B = 2. The marker again rises by 2.

These are illustrative numbers in arbitrary units.

### What happens to function in the second case?

- [x] It falls by 2.
- [ ] It improves by 2.
- [ ] It stays the same.

0 − 2 = −2. Measuring the sum again cannot distinguish the inputs. Seek an independent readout of at least one process. Harm could also occur through a pathway that leaves this marker unchanged.

<!-- section -->

## 9. Can cell growth explain longevity?

<!-- step 5 | Cell mechanisms | 5-one-pathway-in-aging-research -->

**Trace a pathway from a molecule to an animal outcome.**

Return to rapamycin. Cells need nutrients and energy. ATP is a molecule that helps transfer energy for cellular processes. Signaling systems regulate when a cell grows and builds new molecules.

One participant is TOR, short for *target of rapamycin*. In mammals, the mTOR protein is part of the mTORC1 complex, which responds to nutrient availability.

We have three different observations. In fruit flies, changing TOR activity affected cell size. A human pathway map connects amino acids to mTORC1. A mouse study measured survival after rapamycin exposure.

### Which conclusion is supported?

- [ ] Human effects will be identical to mouse effects.
- [ ] Cell size gives an exact estimate of years left.
- [x] There is a mechanism worth testing for each species and outcome.

A pathway map suggests a mechanism. Each step needs separate measurements. Cell size and organism survival are different outcomes.

<!-- section -->

## 10. Check results in females

<!-- step 6 | Transfer errors | 6-when-detecting-exposure-fails-to-predict-benefit -->

**Test prediction in a different population.**

Test a male-trained model in a different population. Compare metabolite predictions with prior survival results for female mice.

- **Cana.** The model predicted benefit. The earlier survival study did not show it in females, although glucose measures improved in both sexes.
- **Rapa.** The model missed a benefit in females that survival studies had observed.

Imagine you can select only one intervention for further testing.

### What happens if you take only the intervention with a positive prediction for females?

- [ ] The model selects Rapa.
- [ ] The model gives both the same prediction.
- [x] The model selects Cana and misses Rapa.

The model made errors in both directions. Check performance separately in each population. Two cases alone cannot reliably predict future error rates.

<!-- section -->

## 11. Which comparisons are missing?

<!-- step 7 | Negative examples | later 7-negative-examples-and-tissues-4 -->

**Find an example that can expose false benefit predictions.**

All five male interventions had previously been linked to longer life. A rule that always predicts benefit would also have guessed the direction five times out of five.

Seek examples where blood measurements changed but later benefit was small or absent. Match species, sex, age, collection time, specimen, assay and controls.

Suppose three studies used comparable mice. A small effect with a narrow uncertainty interval is more informative here than a very imprecise estimate compatible with harm and substantial benefit.

### Which study should you check first?

- [x] Comparable plasma measurements and a precise estimate of a small survival effect.
- [ ] Liver measurements only.
- [ ] Mean lifespan without blood tests.

Both inputs and an independent outcome estimate are needed. Without them the frequency of false benefit predictions is unknown. A lack of statistical significance alone cannot establish no benefit.

<!-- section -->

## 12. Where might harm be missed?

<!-- step 8 | Drug effects | 8-from-biochemistry-to-a-causal-diagram-5-and-6 -->

**Add an independent check for harm.**

Trace the path for Cana. The compound reaches the kidneys and affects glucose transport. Urinary loss and blood levels change. Ultimately we care about well-being, disease and survival.

**Pharmacokinetics** describes drug concentrations over time. **Pharmacodynamics** describes the response to the drug. A target is a molecule the drug interacts with, such as a protein.

Draw two branches. On one show the glucose response. On the other leave room for a side effect that glucose measurements might miss. Identify the arrows supported by measurements and those that remain assumptions.

### How would you test for a separate pathway of harm?

- [ ] Measure glucose alone more often.
- [x] Choose a distinct harm outcome and compare it with controls over a suitable period.
- [ ] Assume zero risk if average blood glucose fell.

Each proposed pathway needs its own evidence. State which observation would change your mind. When it is unavailable the model should flag the gap.

<!-- section -->

## 13. When can an early signal shorten the wait?

<!-- step 9 | Early outcomes | 9-surrogates-and-transfer-7-and-8 -->

**Decide when to trust an early endpoint in a new trial.**

A **surrogate endpoint** is used to infer a clinical outcome before measuring that outcome directly. Its use must be validated for the intended interventions and populations.

Imagine three trials. The numbers are illustrative. Positive values indicate improvement relative to control, negative ones indicate worsening.

```text
Trial        Early response    Late outcome
  I               +2               +1
 II               +5               +3
III               +5               −1
```

The early treatment effect is the same in trials II and III. Their later outcomes have opposite signs.

### How should you test prediction of the treatment effect in a new trial?

- [x] Hold out each entire trial in turn and predict its late treatment effect.
- [ ] Pool participants and split them randomly.
- [ ] Select only participants with the best early response.

The trial is the evaluation unit. Association between two measures in individual patients cannot establish that treatment effects on one predict effects on the other. The three examples already show ambiguity.

<!-- section -->

## 14. Would you select a drug on this forecast?

<!-- step 10 | Final decision | 10-survival-harm-and-limits-9-and-10 synthesis -->

**Turn the lessons into a short research conclusion.**

Ten candidates compete for two places in a long follow-up study. Write a four-line assessment of Cana. All the necessary numbers are here.

1. **Mechanism.** Kidneys return less glucose to the blood. Which measurement checks this pathway?
2. **Prediction.** Males had a predicted contrast of 11.91 percentage points against a 14% historical label. Whose outcome is this?
3. **Transfer.** Earlier evidence did not confirm the predicted benefit in females. Where does the conclusion stop?
4. **Harm.** Suppose follow-up lasted six months but the risk might emerge after several years. What is unknown?

Loss to follow-up also limits conclusions. What we know about a participant stops at the last observation.

### Which decision can you defend?

- [ ] Take the two highest scores as proof of benefit.
- [ ] Apply the 11.91 estimate to human lifespan.
- [x] Use the model to generate hypotheses, then check comparable negative examples and harm before ranking candidates.

Example conclusion. Measure urinary glucose loss. The 11.91 contrast was predicted for a group of male mice. Transfer to females failed. Late harm lay beyond the observation period. Selecting candidates requires comparable independent data. That gap defines the next research question.

<!-- section -->

The 14 core lessons require no code. For additional practice with full data, download the Jupyter notebook (.ipynb) and run its five code cells in order with Python 3.10 or later. It reads three public files online and checks the published numbers without fitting the model.

[Open the workbook](https://github.com/Robopoopich/longevity/blob/main/publications/fm_workbook.ipynb) · [Download .ipynb](https://raw.githubusercontent.com/Robopoopich/longevity/main/publications/fm_workbook.ipynb) · [Data source and license](https://zenodo.org/records/17780311)

**Reproduce the alanine result in the real file.** Save [FM.csv from Zenodo](https://zenodo.org/records/17780311/files/FM.csv?download=1) next to your script. The difference in median log₂ signals is about 0.029 and the ratio is 1.021. These are groups, while optional exercise 3 uses two illustrative rows.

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

<!-- section -->

These optional Russian resources are from Moscow State University’s Teach-in course *100 Hours of School Biology*. The first digit refers to [human anatomy and physiology](https://teach-in.ru/course/one-hundred-hours-of-school-biology) or [general biology](https://teach-in.ru/course/one-hundred-hours-of-school-biology-general-biology), the second to the lecture. Follow a link and seek to the time shown. Page numbers refer to the individual PDF files. Students prepared the notes. Check research claims against primary studies.

**Cana refresher.** For a 26-minute review, watch [blood composition](#plasma), [reabsorption](#renal) and [receptor proteins](#receptors). Use the other segments only when needed. These are outside the core time estimates.

<p id="enzymes"><strong>How does an enzyme change reaction rate?</strong><br><a href="https://teach-in.ru/lecture/2022-01-24-Dubynin-1">2.4 · From gene to metabolite</a> · 22:01–31:11 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-general-biology-MKv1-lecture4.pdf#page=7">Notes, p. 7</a></p>

<p id="plasma"><strong>What can enter plasma from different tissues?</strong><br><a href="https://teach-in.ru/lecture/2021-06-09-Dubynin-2">1.4 · Blood composition</a> · 08:38–18:30 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture4.pdf#page=2">Notes, p. 2</a></p>

<p id="gut"><strong>Where are products of digestion absorbed?</strong><br><a href="https://teach-in.ru/lecture/2021-06-18-Dubynin-1">1.9 · Small intestine and Aca</a> · 32:03–33:49 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture9.pdf#page=9">Notes, p. 9</a></p>

<p id="renal"><strong>How does glucose return from filtrate to blood?</strong><br><a href="https://teach-in.ru/lecture/2021-06-21-Dubynin-1">1.11 · Reabsorption and Cana</a> · 38:20–47:53 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture11.pdf#page=7">Notes, p. 7</a></p>

<p id="insulin"><strong>How does the body respond to incoming glucose?</strong><br><a href="https://teach-in.ru/lecture/2021-06-25-Dubynin-2">1.14 · Pancreas</a> · 31:08–58:31 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture14.pdf#page=5">Notes, p. 5</a></p>

<p id="receptors"><strong>How does a cell detect a signal?</strong><br><a href="https://teach-in.ru/lecture/2022-01-24-Dubynin-1">2.4 · Receptor proteins</a> · 51:31–57:46 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-general-biology-MKv1-lecture4.pdf#page=16">Notes, p. 16</a></p>

<p id="energy"><strong>Where does energy from nutrients go?</strong><br><a href="https://teach-in.ru/lecture/2022-05-26-Dubynin">2.10 · Energy metabolism and ATP</a> · 01:22:12–01:26:35 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-general-biology-MKv1-lecture10.pdf#page=19">Notes, p. 19</a></p>

<p id="lipids"><strong>Why store fat?</strong><br><a href="https://teach-in.ru/lecture/2022-01-17-Dubynin">2.3 · Lipids and energy storage</a> · 39:04–46:47 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-general-biology-MKv1-lecture3.pdf#page=10">Notes, p. 10</a></p>

<p id="hormones"><strong>How might sex hormones affect tissue responses?</strong><br><a href="https://teach-in.ru/lecture/2021-06-25-Dubynin-1">1.13 · Hormones as a hypothesis</a> · 48:03–57:47 · <a href="https://teach-in.ru/lectures-conspects/one-hundred-hours-of-school-biology-M-lecture13.pdf#page=9">Notes, p. 9</a></p>

<!-- section -->

**Files.** In `FM.csv`, FM names the filtered metabolite dataset and .csv identifies the table format. An `.xlsx` file is an Excel workbook that may contain several sheets. An `.ipynb` file is a Jupyter notebook made up of text and code cells.

<h3 id="groups">Group codes and columns</h3>

- `Mouse` identifies the mouse in the input file. `Mouse_ID` is a separate identifier that Step4 can create from row position. Check duplicates with the original `Mouse`.
- `Sex` is sex, `Grp` is group and `Grp_Sex` combines them. The prefix `M` means male, `F` female. `Cont_12` identifies controls at 12 months.
- `Aca` means acarbose, `Cana` canagliflozin, `Rapa` rapamycin, `17aE2` 17α-estradiol and `CR` calorie restriction.
- `Alanine` is an amino acid. `Xanthine` is another metabolite. Their columns contain processed signals.

<h3 id="assay">Biology and plasma measurements</h3>

- **Plasma** is the liquid portion of blood. A **metabolite** is a small molecule involved in metabolism. **Metabolomics** studies many such molecules together.
- An **enzyme** speeds up a reaction, a **receptor** detects a signal and a **transporter** helps move a substance, for example across a cell membrane.
- A **biomarker** indicates a biological process. An **outcome** is the result of interest, such as lifespan. A **surrogate endpoint** stands in for a directly measured clinical outcome.
- **TOR** helps regulate cell growth. **mTORC1** is one protein complex containing mTOR. **ATP** carries energy for cellular processes.
- **MSI** refers to the Metabolomics Standards Initiative. Here levels 1–3 indicate confidence in compound identification. **SERRF** (Systematic Error Removal Using Random Forest) reduces systematic measurement variation.
- A **technical control** helps assess measurement stability. The **control group** supplies a biological comparison. A **control prediction** is a number computed by the model.

<h3 id="outputs">Reading the model results</h3>

- A **feature** is an input such as the alanine signal. A **label** supplies the target for learning. `Lifespan_Increased2` is a categorical field in the source table. `median_lifespan_increase` is a numeric group label assigned in code.
- `Prediction` is a single prediction. `Median_Prediction` is the group median prediction. `Median_Control_Value` is the control reference.
- `Tx_Control` is the contrast, equal to `Median_Prediction − Median_Control_Value`. For 11% and 6% the difference is 5 percentage points.
- **Transfer** is the ability to predict for new groups. **Data leakage** gives the model clues that would be unavailable in real use.

<!-- section -->

**Optional exercises 1–4 · Measuring signals**

[What is a cell?](https://www.yourgenome.org/theme/what-is-a-cell/) · [From DNA to protein](https://www.yourgenome.org/theme/from-dna-to-protein/) · [proteins](https://postnauka.org/animate/79372) · [feedback regulation](https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance) · [CSV](https://www.rfc-editor.org/rfc/rfc4180) · [EMBL-EBI metabolomics course](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/) · [Metabolic reactions](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/the-metabolome-and-metabolic-reactions/) · [Design experiment](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/designing-a-metabolomics-study/design-experiment/) · [Mass spectrometry](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/designing-a-metabolomics-study/mass-spectrometry/) · [Data processing](https://www.ebi.ac.uk/training/online/courses/metabolomics-introduction/designing-a-metabolomics-study/data-processing/) · [UM-HET3 mice](https://www.informatics.jax.org/strain/MGI%3A6314390) · [Metabolomics Standards Initiative (MSI) levels](https://pmc.ncbi.nlm.nih.gov/articles/PMC4349186/) · [measurement quality](https://www.ebi.ac.uk/training/materials/metabolomics-analysis-materials/introduction-to-lc-ms-platforms-data-types-and-quality-assessment-of-data/) · [SERRF abstract](https://pubmed.ncbi.nlm.nih.gov/30758187/)

**Optional exercises 5–7 · Paper, code and results**

[AgingDrugOmics](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/) · [lines 18–26 of the original code](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L18-L26) · [Step2](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step2_GeneratePythonControlData/GenerateControlFuncs.py#L125-L153) · [Step4](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L74-L105) · [results](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/Combined_Results_LOO_analysis.xlsx) · [Step2 workbook](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step2_GeneratePythonControlData/XGBoost_Analysis_10k_20i_details_fig1_Control_Results.xlsx) · [saved Step4 notebook](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOO.ipynb) · [the function](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L74-L165) · [package versions](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Package_Info/pythonStep4_environment.txt) · [Leave One Group Out](https://scikit-learn.org/stable/modules/cross_validation.html#leave-one-group-out) · [feature selection](https://github.com/BrettonB/AgingDrugOmics/blob/b4ee05490444501fdd2b157f81a0781f07fd52f0/Step4_GenerateLOOResults/GenerateLOOFuncs.py#L68-L104)

**Optional exercises 8–10 · Mechanisms**

[mouse study](https://pubmed.ncbi.nlm.nih.gov/32990681/) · [Acarbose](https://pubmed.ncbi.nlm.nih.gov/30688027/) · [Canagliflozin](https://pubmed.ncbi.nlm.nih.gov/32990681/) · [Rapamycin](https://www.ibiology.org/cell-biology/target-rapamycin/) · [17α-estradiol](https://pubmed.ncbi.nlm.nih.gov/33788371/) · [intracellular signaling on PostNauka](https://postnauka.org/video/37117) · [Intro to Cell Signaling](https://www.youtube.com/watch?v=-dbRterutHY) · [The Story of TOR](https://www.ibiology.org/cell-biology/target-rapamycin/) · [amino acid regulation of mTORC1](https://reactome.org/content/detail/R-HSA-9639288) · [Reactome Quick Tour](https://www.ebi.ac.uk/training/online/courses/reactome-quick-tour/) · [mouse rapamycin study](https://pubmed.ncbi.nlm.nih.gov/19587680/) · [What is aging?](https://postnauka.org/video/155226) · [Hallmarks of Aging](https://pubmed.ncbi.nlm.nih.gov/36599349/) · [Figure 3 and the accompanying text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601439/)

**Optional exercises 11–14 · Trials and safety**

[NIA ITP](https://www.jax.org/research-and-faculty/research-centers/aging-center/research/itp) · [study with no detected extension](https://pubmed.ncbi.nlm.nih.gov/41843349/) · [pharmacokinetics](https://www.msdmanuals.com/professional/clinical-pharmacology/pharmacokinetics/overview-of-pharmacokinetics) · [pharmacodynamics](https://www.msdmanuals.com/professional/clinical-pharmacology/pharmacodynamics/overview-of-pharmacodynamics) · [FDA definition of surrogate endpoints](https://www.fda.gov/drugs/development-resources/surrogate-endpoint-resources-drug-and-biologic-development) · [abstract on validation across trials](https://pubmed.ncbi.nlm.nih.gov/19826362/) · [colorectal documentation](https://cran.r-project.org/web/packages/Surrogate/Surrogate.pdf#page=31) · [survival model evaluation](https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html) · [ClinicalTrials.gov data structure](https://clinicaltrials.gov/data-api/about-api/study-data-structure)
