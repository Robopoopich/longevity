# Longevity Knowledge Base

An evidence-aware knowledge base on the biology of aging, interventions, species comparisons, and research priorities. Notes distinguish human outcomes, preclinical evidence, and speculative research directions. The material is for research and education.

## Read and update the knowledge base

[Robopoopich/longevity](https://github.com/Robopoopich/longevity) is the primary repository for all updates. The current edition lives on `main`.

- [Published site](https://robopoopich.github.io/longevity/)
- Research plan in [Russian](https://robopoopich.github.io/longevity/research.html) and [English](https://robopoopich.github.io/longevity/en/research.html) · [Milestones](https://github.com/Robopoopich/longevity/milestones) · [First task](https://github.com/Robopoopich/longevity/issues/1)
- Biology for analysts in [Russian](https://robopoopich.github.io/longevity/learn.html) and [English](https://robopoopich.github.io/longevity/en/learn.html) · [Lesson sources](publications/) · [FM practice notebook](publications/fm_workbook.ipynb)
- [Aging Dashboard](https://robopoopich.github.io/longevity/00-dashboard/aging-dashboard.html)
- [Markdown source](vault/Longevity/Home.md)

Edit the Markdown in `vault/Longevity/`. Keep private notes and local Obsidian settings outside the public source. Rebuild the website, review the changes and commit the source and generated pages together. GitHub Pages serves the static files at the root of `main` after each push.

## Languages and review

The Russian site uses the original page paths. English pages live under [en/](https://robopoopich.github.io/longevity/en/). Each page links to its counterpart. The notes use an edited, machine-assisted translation dictionary in `translations/ru.json` and `translations/en.json`. Keys are the original text fragments, including punctuation. Preserve identifiers, units, uncertainty and negations. New fragments without a translation keep their source wording, so check both editions when a note changes.

The [evidence review](https://robopoopich.github.io/longevity/review.html) has two separately written Markdown files under `publications/`. Keep its citations and dates aligned across languages.

The research plan lives in [research.ru.md](publications/research.ru.md) and [research.en.md](publications/research.en.md). Update both versions together. Track progress in GitHub Issues and link completed tasks to reproducible results.

## Library

The [searchable library](https://robopoopich.github.io/longevity/library.html) uses [catalog.json](publications/catalog.json). The 20 December 2026 snapshot covers the DOI and PMID references in the notes, the registry entry for ER-100, the new review and a wider index. It is a selective bibliography. Journal coverage includes editorials and corrections. Inclusion alone is no assessment of study quality.

- Journal metadata come from [Crossref](https://api.crossref.org/). Journal-article records were retrieved by ISSN for Aging Cell, Aging and Disease, Ageing Research Reviews, Nature Aging, Biogerontology, GeroScience, Experimental Gerontology and Mechanisms of Ageing and Development. Records with missing or very short titles and common issue front matter were filtered out.
- The book selection starts from the first 1,000 Crossref book results for the title query `gerontology aging ageing longevity`. Title filters remove obvious unrelated subjects. Additional hand-selected records include WHO publications, a National Academy of Medicine report and textbooks. Editions may be indexed separately.
- [OpenAlex](https://openalex.org/) supplied citation metadata and a sample of 200 PubMed-indexed records from a title search covering geroscience, healthy aging, longevity, cellular senescence, healthspan, epigenetic age and related topics. Records with an issue year after 2026 are excluded. Year may reflect online or issue publication. Author is the first author where available.
- Add a record with title, year, type (article, book, guide or registry), source and a DOI, PMID or official URL. Optional fields include ISBN and first author. Deduplicate by lowercase DOI and check PMID. Set status to `review` for the editorial review, `notes` for other note citations or `index` for discovery. The catalogue contains metadata and links to the original material.

## Local build

The `vault/Longevity/` directory can be opened as an Obsidian vault. To regenerate the static website from the repository root:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python build_site.py
python -m http.server 8000
```

The renderer writes HTML, CSS and `.nojekyll` into the repository root, preserving the existing Pages layout. Use `python build_site.py --output /path/to/empty-directory` for an isolated build. When removing a source note, remove its corresponding obsolete HTML page from Git as well.

## History

The four original publication commits come from [BioResearchPages](https://github.com/artImonkey-dev2/bioresearch). The Markdown edition and renderer in this repository extend that publication.

Scientific literature and external sources are cited in the notes. Materials are presented as research summaries, with evidence limitations and applicable safety boundaries. No new license is asserted for third-party material.
