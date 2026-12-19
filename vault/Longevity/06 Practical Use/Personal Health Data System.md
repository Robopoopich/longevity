---
type: practical-framework
tags: [personal-health-record, labs, wearables, privacy, longitudinal-data]
status: active
created: 2026-07-26
---

# Personal Health Data System

## Bottom line

A personal longitudinal health record is useful now—not because it can reliably predict lifespan or prescribe treatment, but because it turns scattered PDFs and app portals into a clinician-reviewable timeline. Its highest value is detecting **trends, missing preventive care, medication/exposure context and meaningful changes**, rather than generating a single “health score”.

## What the system should do

1. Preserve original records: PDFs, imaging reports, discharge summaries and prescriptions.
2. Normalize repeated measurements: date, value, unit, reference range, laboratory and specimen context.
3. Show trends, not isolated flags: e.g. blood pressure, lipids, glucose/HbA1c, body mass/waist, kidney/liver markers, training and sleep.
4. Record context that changes interpretation: fasting status, acute illness, recent hard training, alcohol, medication/supplement changes, menstrual/pregnancy context where relevant.
5. Generate a concise clinician-facing summary: diagnoses, medications/allergies, family history, key trends, questions and source links.
6. Never silently convert a consumer score, biological-age clock or correlation into diagnosis or treatment advice.

## Minimum data model

### A. Source-of-truth files

Keep the original PDF/image plus a stable filename:

`YYYY-MM-DD__provider__test-or-visit__version.pdf`

Store an index with source portal/provider and whether the document is complete.

### B. Structured results table

| Field | Example / rule |
|---|---|
| collection date | date specimen was collected, not merely result-release date |
| test/measurement | use a stable name; add LOINC if available |
| value + unit | never compare values across incompatible units |
| lab reference range | preserve the range from that laboratory and date |
| source | provider/lab and link to original PDF |
| context | fasting, illness, training, medication/supplement changes |
| interpretation status | raw / clinician-reviewed / follow-up planned |

### C. Separate time series

- home and clinical blood pressure;
- weight, waist and body composition method;
- exercise: sessions, volume/intensity, performance markers and injury/pain;
- sleep: duration, symptoms and device estimates kept distinct from diagnostic testing;
- nutrition only at a sustainable granularity (e.g. weekly patterns, protein/fibre/fruit-vegetable targets), not necessarily every calorie forever;
- medications, supplements and dose changes;
- symptoms, diagnoses, procedures and family-history updates.

## What to track first

Start with a small reliable dashboard, then expand only when each variable supports a decision:

- blood pressure with validated cuff and documented measurement method;
- weight and waist; optionally body-composition method, always labelled by method;
- exercise and resistance-training adherence;
- sleep duration/regularity and symptoms of sleep disorder;
- clinician-directed laboratory trends and medication list;
- vaccination, dental and preventive-care history;
- family history and major diagnoses.

## Product landscape (checked 2026-07-26)

Products exist, but data portability varies sharply by country, provider and language. They should be evaluated as **record aggregation/tracking tools**, not medical predictors.

| Option | Confirmed positioning | Practical caveat |
|---|---|---|
| Guava | Consumer personal health tracker; states that it centralizes records/lab results, connects provider portals and fitness devices, and supports Android/iOS | Check whether the relevant local providers actually connect; read privacy/export terms before uploading sensitive documents |
| Heads Up Health | Primarily clinic/professional platform unifying labs, wearables, devices and EHR data | Likely more appropriate through a clinician/health-coach workflow than as a simple personal PDF archive |
| Fasten Connect | US-focused API/data-infrastructure service claiming integration with 70,000+ healthcare organizations | It is infrastructure rather than a turnkey personal record; US provider coverage does not solve non-US portal fragmentation |
| Local-first archive + spreadsheet/database | User controls files, schema and export; works with arbitrary PDFs | Requires manual extraction and lacks automatic integration; use encryption/backups and avoid pretending manual fields are verified clinical data |

Apple Health/Health Records, Google/Android ecosystems and individual clinic portals can be useful data sources where available, but should not be treated as a complete cross-provider record without checking actual imports and exportability.

## Recommended implementation: two-layer, portable by design

```text
Layer 1 — durable archive
Encrypted folder / cloud of original PDFs, imaging and visit documents.

Layer 2 — structured ledger
CSV/SQLite/Notion/Airtable/Obsidian table or chosen PHR app with normalized longitudinal values and links to originals.
```

Do not rely exclusively on one proprietary health app. Maintain an exportable copy of the data and originals.

## Privacy and safety checklist

- Check storage jurisdiction, encryption, account recovery and deletion/export policy.
- Use MFA and a password manager.
- Do not upload genomic files, complete medical PDFs or identifiers to arbitrary AI-chat services.
- Share the minimum necessary with a coach, employer, insurer or research project.
- Keep a medication/allergy/emergency summary accessible even if the main application is unavailable.

## Limits of prediction

A trend dashboard can prompt questions such as “why did this change?” It cannot validly infer “this supplement added years” or “your cancer risk fell 23%” without validated models and clinical context. Prediction becomes more reliable only in narrow, well-validated domains; long-term longevity forecasting remains highly uncertain.

## Related

- [[99 Meta/Next Research Pass — Personal Health and Decision Infrastructure]]
- [[06 Practical Use/What Seems Actionable Now]]
- [[00 Dashboard/Decision Summary — Priorities, Expected Effects, and Readiness]]
