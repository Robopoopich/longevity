# Longevity Knowledge Base

An evidence-aware knowledge base on the biology of aging, interventions, species comparisons, and research priorities. Notes distinguish human outcomes, preclinical evidence, and speculative research directions. The material is for research and education.

## Read and update the knowledge base

[Robopoopich/longevity](https://github.com/Robopoopich/longevity) is the primary repository for all updates. The current edition lives on `main`.

- [Published site](https://robopoopich.github.io/longevity/)
- [Aging Dashboard](https://robopoopich.github.io/longevity/00-dashboard/aging-dashboard.html)
- [Markdown source](vault/Longevity/Home.md)

Edit the Markdown in `vault/Longevity/`. Keep private notes and local Obsidian settings outside the public source. Rebuild the website, review the changes and commit the source and generated pages together. GitHub Pages serves the static files at the root of `main` after each push.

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
