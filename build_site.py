#!/usr/bin/env python3
"""Build a static GitHub Pages site from the Longevity Obsidian vault."""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
from pathlib import Path
from urllib.parse import quote

import markdown

from build_course import render_course

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'vault' / 'Longevity'
REPOSITORY = 'https://github.com/Robopoopich/longevity'

CSS = r'''
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');
:root { --bg:#08090a; --panel:#0f1011; --surface:#191a1b; --surface-hover:#222328; --text:#f7f8f8; --body:#d0d6e0; --muted:#8a8f98; --subtle:#62666d; --line:rgba(255,255,255,.08); --line-subtle:rgba(255,255,255,.05); --accent:#7170ff; --accent-hover:#828fff; --green:#39c67a; --amber:#f2bf61; --radius:12px; }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; }
body { margin:0; background:radial-gradient(ellipse 70% 45% at 72% -10%,rgba(94,106,210,.15),transparent),var(--bg); color:var(--body); font:400 16px/1.6 Inter,system-ui,-apple-system,'Segoe UI',sans-serif; font-feature-settings:'cv01','ss03'; }
a { color:#aeadff; text-decoration:none; font-weight:500; }
a:hover { color:#d1d0ff; text-decoration:underline; }
.shell { min-height:100vh; display:grid; grid-template-columns:280px minmax(0,1fr); }
aside { background:rgba(15,16,17,.88); backdrop-filter:blur(16px); border-right:1px solid var(--line-subtle); padding:26px 16px; position:sticky; top:0; height:100vh; overflow:auto; }
.brand { display:block; color:var(--text); font-weight:600; font-size:17px; line-height:1.18; letter-spacing:-.3px; margin:2px 9px 5px; }
.brand:hover { color:var(--text); text-decoration:none; }
.tagline { color:var(--muted); font-size:12px; margin:0 9px 26px; }
nav h2 { color:var(--subtle); font:500 10px/1.3 'JetBrains Mono',monospace; letter-spacing:.08em; text-transform:uppercase; margin:24px 9px 7px; }
nav a { display:block; margin:1px 0; padding:7px 9px; color:#b7bbc4; border:1px solid transparent; border-radius:7px; font-size:13px; line-height:1.3; }
nav a:hover, nav a.active { background:rgba(113,112,255,.12); border-color:rgba(113,112,255,.22); color:#d8d7ff; text-decoration:none; }
main { width:100%; max-width:1420px; margin:0 auto; padding:48px clamp(22px,4vw,64px) 90px; }
.meta { color:var(--muted); font:500 11px/1.4 'JetBrains Mono',monospace; letter-spacing:.04em; text-transform:uppercase; margin:0 0 18px; }
h1 { color:var(--text); font-size:clamp(34px,4vw,52px); font-weight:500; line-height:1.04; letter-spacing:-1.05px; margin:0 0 18px; }
h2 { color:var(--text); font-size:25px; font-weight:500; line-height:1.25; letter-spacing:-.35px; margin:48px 0 16px; padding-top:0; border:0; }
h3 { color:var(--text); font-size:19px; font-weight:600; letter-spacing:-.2px; margin:30px 0 9px; }
p { max-width:900px; margin:0 0 16px; } p,li { color:var(--body); }
ul,ol { padding-left:24px; } li { margin:4px 0; }
strong { color:var(--text); font-weight:600; }
blockquote { margin:24px 0; padding:13px 17px; border-left:2px solid var(--accent); background:rgba(113,112,255,.08); border-radius:0 8px 8px 0; }
code { color:#d9d8ff; background:rgba(113,112,255,.12); padding:2px 5px; border-radius:4px; font:13px 'JetBrains Mono',monospace; }
pre { overflow:auto; padding:17px; border-radius:10px; background:#0b0c0e; border:1px solid var(--line); }
.table-scroll { margin:18px 0 34px; overflow:auto; border:1px solid var(--line); border-radius:var(--radius); background:var(--panel); box-shadow:0 20px 50px rgba(0,0,0,.15); }
table { width:100%; min-width:860px; border-collapse:separate; border-spacing:0; margin:0; }
th,td { padding:13px 14px; text-align:left; vertical-align:top; border-bottom:1px solid var(--line-subtle); font-size:13px; line-height:1.42; }
th { position:sticky; top:0; z-index:1; background:#202126; color:#f1f2f5; font-size:11px; font-weight:600; letter-spacing:.02em; }
td { color:#c6cad2; } tbody tr { transition:background .12s ease; } tbody tr:hover { background:rgba(255,255,255,.035); } tbody tr:last-child td { border-bottom:0; }
td:first-child { color:var(--text); font-weight:500; } td a { color:#b9b8ff; }
.table-scroll::-webkit-scrollbar { height:10px; width:10px; } .table-scroll::-webkit-scrollbar-thumb { background:#3b3d45; border:3px solid var(--panel); border-radius:99px; }
.card-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:14px; margin:22px 0 32px; }
.card { display:block; padding:19px; background:rgba(255,255,255,.025); border:1px solid var(--line); border-radius:10px; color:var(--text); transition:background .15s,border-color .15s,transform .15s; }
.card:hover { transform:translateY(-2px); background:rgba(113,112,255,.08); border-color:rgba(113,112,255,.45); text-decoration:none; color:var(--text); }
.card small { display:block; color:var(--muted); margin-top:6px; font-size:13px; }
.hero { margin:0 0 34px; padding:34px; background:linear-gradient(135deg,rgba(113,112,255,.18),rgba(255,255,255,.025) 55%,rgba(57,198,122,.08)); border:1px solid var(--line); border-radius:18px; box-shadow:inset 0 1px rgba(255,255,255,.04),0 30px 80px rgba(0,0,0,.2); }
.hero p { color:#bdc3cc; font-size:17px; }
.notice { background:rgba(113,112,255,.08); border:1px solid rgba(113,112,255,.24); border-radius:10px; padding:15px 18px; color:#d7d6ff; }
.dashboard main > h1 + p { font-size:17px; color:#b9c0ca; padding:18px 20px; border:1px solid var(--line); background:rgba(255,255,255,.018); border-radius:10px; }
.dashboard main h2 { display:flex; align-items:center; gap:10px; }.dashboard main h2::before { content:''; width:7px; height:7px; border-radius:50%; background:var(--accent); box-shadow:0 0 16px rgba(113,112,255,.9); }
footer { color:var(--subtle); font-size:12px; margin-top:60px; padding-top:20px; border-top:1px solid var(--line-subtle); }
@media(max-width:900px) { .shell { display:block; } aside { position:relative; height:auto; border-right:0; border-bottom:1px solid var(--line-subtle); padding:16px 18px; } nav { display:flex; gap:5px; overflow:auto; padding-top:6px; } nav h2 { display:none; } nav a { white-space:nowrap; } .tagline { margin-bottom:8px; } main { padding:32px 18px 64px; } .hero { padding:24px; } }
@media(max-width:560px) { body { font-size:15px; } h1 { font-size:34px; } h2 { font-size:22px; margin-top:38px; } .hero p { font-size:16px; } .table-scroll { border-radius:8px; margin-left:-2px; margin-right:-2px; } th,td { padding:11px 12px; } }
header,.links,.tools,.pages { display:flex; align-items:center; gap:22px; }
header { padding:18px clamp(18px,4vw,60px); border-bottom:1px solid var(--line); background:var(--panel); font-size:14px; }
header .brand { margin:0 auto 0 0; font-size:21px; }
.links a { color:var(--body); }
.switch,button { padding:7px 14px; border:1px solid #474570; border-radius:8px; background:#1b1933; color:#d5d4ff; font:inherit; cursor:pointer; }
button:disabled { opacity:.45; cursor:default; }
.switch:hover,button:enabled:hover { background:#312d52; }
main { min-width:0; overflow-wrap:anywhere; }
.shell { min-height:0; }
.single main { max-width:1200px; }
.review main { max-width:880px; }
.review main > p:first-of-type, .tools, details, .record small { color:#abb2bf; font-size:14px; }
nav h2,footer { color:#9aa3b0; }
h1 { hyphens:auto; }
nav a { overflow-wrap:anywhere; }
.dashboard main h2 { flex-wrap:wrap; }
.table-scroll { max-width:100%; }
.hero p { margin-bottom:0; }
form { display:grid; grid-template-columns: minmax(200px,2fr) 1.3fr 1.2fr .7fr auto; align-items:end; gap:12px; margin:30px 0 20px; }
label { font-size:13px; color:var(--muted); min-width:0; }
input,select { display:block; font:400 15px/1.5 Inter,system-ui,sans-serif; width:100%; margin-top:5px; background:#17181b; border:1px solid #393942; color:#f8f8ff; border-radius:8px; padding:10px; height:46px; }
form button { height:46px; font-size:14px; }
.tools { justify-content:space-between; flex-wrap:wrap; gap:10px; }
summary { cursor:pointer; padding:14px 0; }
.record { padding:19px 0; border-top:1px solid var(--line); }
.record h2 { font-size:18px; margin:4px 0 8px; letter-spacing:0; }
.record h2 a { color:var(--text); }
.record small { display:block; }
.record a + a { margin-left:12px; }
.pages { justify-content:center; margin-top:20px; }
@media(max-width:900px) { form { grid-template-columns:1fr 1fr; } form label:first-child { grid-column:1/-1; } header { gap:14px; flex-wrap:wrap; } .links { order:3; width:100%; gap:16px; flex-wrap:wrap; } nav { padding-top:0; } }
@media(max-width:560px) { header { font-size:13px; } .links { gap:10px; justify-content:space-between; } .links a { white-space:nowrap; } .card-grid { grid-template-columns:1fr; } .hero { padding:18px; } h1 { font-size:29px; } .pages { gap:10px; } .pages button { padding:7px 10px; } }
'''


def strip_frontmatter(text: str) -> str:
    return re.sub(r'\A---\s*\n.*?\n---\s*\n', '', text, flags=re.S)


def title_for(rel: Path, text: str) -> str:
    m = re.search(r'^#\s+(.+?)\s*$', strip_frontmatter(text), flags=re.M)
    return m.group(1) if m else rel.stem


def slug(rel: Path) -> str:
    parts = [re.sub(r'[^a-z0-9]+', '-', p.lower()).strip('-') for p in rel.with_suffix('').parts]
    return '/'.join(parts) + '.html'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT,
                        help='Directory for generated Pages files (default: repository root)')
    out = parser.parse_args().output.resolve()
    if out == SOURCE or SOURCE in out.parents:
        parser.error('Output must be outside the source vault')
    out.mkdir(parents=True, exist_ok=True)

    sources = sorted(SOURCE.rglob('*.md'))
    texts = {p.relative_to(SOURCE): p.read_text(encoding='utf-8') for p in sources}
    urls = {rel: slug(rel) for rel in texts}
    title_map = {title_for(rel, text): rel for rel, text in texts.items()}

    def convert_wikilinks(text: str, current: Path) -> str:
        def repl(match: re.Match) -> str:
            raw = match.group(1)
            target, _, label = raw.partition('|')
            label = label or target.rsplit('/', 1)[-1]
            candidates = []
            clean = target.strip()
            if clean.endswith('.md'):
                clean = clean[:-3]
            candidates.append(Path(clean + '.md'))
            candidates.append(Path(clean))
            if clean in title_map:
                candidates.append(title_map[clean])
            for cand in candidates:
                if cand in urls:
                    href = Path(urls[cand])
                    base = Path(urls[current]).parent
                    relhref = Path(os.path.relpath(href, base)).as_posix()
                    return f'[{label}]({relhref})'
            return f'<span title="Unresolved Obsidian link">{html.escape(label)}</span>'
        return re.sub(r'\[\[([^\]]+)\]\]', repl, text)

    groups: dict[str, list[tuple[Path, str]]] = {}
    for rel, text in texts.items():
        group = rel.parts[0] if len(rel.parts) > 1 else 'Start here'
        groups.setdefault(group, []).append((rel, title_for(rel, text)))

    md = markdown.Markdown(extensions=['tables', 'fenced_code', 'sane_lists', 'toc'])
    pages = {}
    for rel, raw in texts.items():
        body = convert_wikilinks(strip_frontmatter(raw), rel)
        content = md.reset().convert(body)
        if 'Unresolved Obsidian link' in content:
            raise ValueError(f'Unresolved wikilink in {rel}')
        pages[rel] = re.sub(r'(<table>.*?</table>)', r'<div class="table-scroll">\1</div>', content, flags=re.S)

    for language in ('ru', 'en'):
        english = language == 'en'
        base = out / 'en' if english else out
        other = out if english else out / 'en'
        translations = json.loads((ROOT / 'translations' / f'{language}.json').read_text(encoding='utf-8'))

        def label(ru, en):
            return en if english else ru

        def translate(text):
            return html.escape(translations.get(text, text))

        def localize(content):
            # Keep element attributes, IDs, code and URLs intact across languages.
            def replace(match):
                source = html.unescape(match[0].strip())
                if source in translations:
                    return match[0].replace(match[0].strip(), translate(source))
                return match[0]
            parts = re.split(r'(<code>.*?</code>|<[^>]+>)', content, flags=re.S)
            for i in range(0, len(parts), 2):
                parts[i] = re.sub(r'[^\n]+', replace, parts[i])
            return ''.join(parts)

        def navigation(current):
            links = ['<nav>']
            for group, items in groups.items():
                heading = group.split(' ', 1)[-1] if group[:2].isdigit() else group
                links.append(f'<h2>{translate(heading)}</h2>')
                for file, title in items:
                    href = os.path.relpath(urls[file], Path(urls[current]).parent)
                    active = ' class="active" aria-current="page"' if file == current else ''
                    links.append(f'<a{active} href="{href}">{translate(title)}</a>')
            return ''.join(links) + '</nav>'

        review = label('Обзор исследований', 'Research review')
        library = label('Библиотека', 'Library')
        overview = label('Все темы', 'All topics')
        brand = label('База знаний о долголетии', 'Longevity Knowledge Base')

        def render(route, title, body, sidebar='', footer='', kind='note'):
            dest = base / route
            dest.parent.mkdir(parents=True, exist_ok=True)
            prefix = '../' * (len(Path(route).parts) - 1)
            assets = os.path.relpath(out / 'assets', dest.parent)
            alternate = os.path.relpath(other / route, dest.parent)
            lang = label('en', 'ru')
            links = ''.join(f'<a href="{prefix}{url}">{name}</a>' for url, name in [
                ('home.html', overview), ('review.html', review), ('library.html', library)])
            switch = f'<a class="switch" lang="{lang}" hreflang="{lang}" href="{alternate}">{label("English", "Русский")}</a>'
            if not footer:
                footer = f'<a href="{REPOSITORY}">{label("Исходники на GitHub", "Source on GitHub")}</a>'
            course_style = f'<link rel="stylesheet" href="{assets}/learn.css?v=4">' if kind == 'course' else ''
            page = f"""<!doctype html>
<html lang="{language}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Longevity</title>
<link rel="alternate" hreflang="{lang}" href="{alternate}">
<link rel="stylesheet" href="{assets}/site.css">{course_style}
</head><body class="{kind}">
<header><a class="brand" href="{prefix}index.html">Longevity</a><div class="links">{links}</div>{switch}</header>
<div class="{'shell' if sidebar else 'single'}">{sidebar}
<main>{body}<footer>{footer}</footer></main></div>
</body></html>"""
            dest.write_text(page, encoding='utf-8')

        for rel, content in pages.items():
            source_url = f'{REPOSITORY}/blob/main/{quote((SOURCE / rel).relative_to(ROOT).as_posix())}'
            footer = label('Машинный перевод с редактурой', 'Machine-assisted translation')
            footer += f' · <a href="{source_url}">{label("Исходная заметка", "Original note")}</a>'
            kind = 'dashboard' if rel.name == 'Aging Dashboard.md' else 'note'
            render(urls[rel], translate(title_for(rel, texts[rel])), localize(content),
                   f'<aside>{navigation(rel)}</aside>', footer, kind)

        def card(href, title, caption):
            return f'<a class="card" href="{href}"><strong>{title}</strong><small>{caption}</small></a>'

        intro = label('Биология старения, продолжительность здоровой жизни и методы, которые изучают сегодня.',
                      'Explore the biology of aging, healthy lifespan and interventions under study.')
        body = f'<section class="hero"><h1>{brand}</h1><p>{intro}</p></section>'
        body += '<div class="card-grid">'
        body += card('review.html', review, label('Что изменили новые данные о подвижности, биомаркерах и клеточной терапии',
                                                  'What new evidence says about mobility, biomarkers and cell therapy'))
        body += card('library.html', library, label('Поиск по статьям, книгам, руководствам и реестрам',
                                                   'Search articles, books, guidance and trial records'))
        body += card('home.html', overview, label('Механизмы старения, виды животных и исследования у людей',
                                                  'Mechanisms of aging, animal models and human studies'))
        body += card('research.html', label('План исследований', 'Research plan'),
                     label('Как проверить прогноз по биомаркерам за год. Задачи, инструменты и материалы',
                           'A year of testing biomarker predictions. Tasks, tools and reading'))
        body += '</div><div class="notice">' + label(
            'Изменение биомаркера само по себе не доказывает продления жизни. Учитывайте, кого изучали, что измеряли и как долго наблюдали.',
            'Biomarker changes alone cannot establish longer life. Check the population, outcome and follow-up period.') + '</div>'
        for heading, names in [
            (label('Обзорные материалы', 'Overview'), ['Aging Dashboard', 'Executive Summary', 'Human Clinical Evidence']),
            (label('Вмешательства', 'Interventions'), ['Exercise', 'Sleep', 'Caloric Restriction', 'Omega-3 and Vitamin D', 'Senolytics', 'Partial Reprogramming Therapies'])]:
            body += f'<h2>{heading}</h2><div class="card-grid">'
            for name in names:
                file = title_map[name]
                body += f'<a class="card" href="{urls[file]}">{translate(name)}</a>'
            body += '</div>'
        render('index.html', brand, body)

        for article_name, title in [('review', review), ('research', label('План исследований', 'Research plan'))]:
            article = (ROOT / 'publications' / f'{article_name}.{language}.md').read_text(encoding='utf-8')
            render(f'{article_name}.html', title, md.reset().convert(article), kind='review')
        lesson = (ROOT / 'publications' / f'learn.{language}.md').read_text(encoding='utf-8')
        tracker = '<script type="module" src="' + ('../' if english else '') + 'assets/learn.js?v=4"></script>'
        render('learn.html', label('Биология для аналитика', 'Biology for analysts'),
               render_course(lesson, english, (ROOT / 'publications' / f'mechanisms.{language}.md').read_text(encoding='utf-8')) + tracker, kind='course')
        render('library.html', library, library_page(label, '../' if english else ''), kind='library')

    (out / 'assets').mkdir(exist_ok=True)
    (out / 'assets/site.css').write_text(CSS, encoding='utf-8')
    (out / '.nojekyll').write_text('', encoding='utf-8')
    if out != ROOT:
        for name in ['assets/library.js', 'assets/learn.js', 'assets/learn.css', 'publications/catalog.json']:
            (out / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / name, out / name)
    print(f'Built {len(pages) + 5} pages per language at {out}')


def library_page(label, prefix):
    return f"""
<h1>{label('Библиотека', 'Library')}</h1>
<p>{label('Библиографический указатель по старению и долголетию. Названия приведены на языке источника.',
          'A bibliography of aging and longevity. Titles appear in the source language.')}</p>
<form id="filters" role="search">
<label>{label('Поиск', 'Search')}<input type="search" name="q" placeholder="{label('Название, журнал, DOI, PMID, ISBN', 'Title, journal, DOI, PMID, ISBN')}"></label>
<label>{label('Тип', 'Type')}<select name="type">
<option value="">{label('Все материалы', 'All materials')}</option>
<option value="article">{label('Статьи', 'Articles')}</option>
<option value="book">{label('Книги и учебники', 'Books and textbooks')}</option>
<option value="guide">{label('Руководства и отчёты', 'Guidelines and reports')}</option>
<option value="registry">{label('Реестры', 'Registries')}</option></select></label>
<label>{label('В базе', 'Coverage')}<select name="status">
<option value="">{label('Все записи', 'All records')}</option>
<option value="review">{label('В обзоре', 'In the review')}</option>
<option value="notes">{label('В заметках', 'In the notes')}</option>
<option value="index">{label('Только в указателе', 'Index only')}</option></select></label>
<label>{label('Год', 'Year')}<select name="year"><option value="">{label('Все', 'All')}</option></select></label>
<button type="reset">{label('Сбросить', 'Reset')}</button></form>
<div class="tools"><output aria-live="polite" id="count">{label('Загрузка…','Loading…')}</output>
<a id="download" href="{prefix}publications/catalog.json" download>{label('Скачать каталог', 'Download catalogue')} · JSON</a></div>
<details><summary>{label('Охват и источники','Scope and sources')}</summary>
<p>{label('Срез на 20 декабря 2026 года. Включены ссылки из заметок, тематическая выборка OpenAlex, книги и публикации восьми журналов из Crossref, документы ВОЗ и запись ClinicalTrials.gov. Указатель неполный. Индексация не означает оценку качества. Для поиска по-русски поддержаны основные термины.',
          'Snapshot of 20 December 2026. Includes note citations, a selection from OpenAlex, books and eight journals via Crossref, WHO documents and a ClinicalTrials.gov record. Coverage is partial. Indexing does not imply quality appraisal.')}
<a href="{REPOSITORY}#library">{label('Методика','Method')}</a></p></details>
<div id="results"></div>
<div class="pages"><button id="prev" disabled>{label('Назад','Previous')}</button><span id="page"></span>
<button id="next" disabled>{label('Далее','Next')}</button></div>
<noscript>{label('Для поиска включите JavaScript или скачайте JSON.', 'Enable JavaScript to search or download the JSON file.')}</noscript>
<script src="{prefix}assets/library.js" defer></script>"""


if __name__ == '__main__':
    main()
