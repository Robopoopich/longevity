#!/usr/bin/env python3
"""Build a static GitHub Pages site from the Longevity Obsidian vault."""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path
from urllib.parse import quote

import markdown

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
.dashboard h2 { display:flex; align-items:center; gap:10px; }.dashboard h2::before { content:''; width:7px; height:7px; border-radius:50%; background:var(--accent); box-shadow:0 0 16px rgba(113,112,255,.9); }
footer { color:var(--subtle); font-size:12px; margin-top:60px; padding-top:20px; border-top:1px solid var(--line-subtle); }
@media(max-width:900px) { .shell { display:block; } aside { position:relative; height:auto; border-right:0; border-bottom:1px solid var(--line-subtle); padding:16px 18px; } nav { display:flex; gap:5px; overflow:auto; padding-top:6px; } nav h2 { display:none; } nav a { white-space:nowrap; } .tagline { margin-bottom:8px; } main { padding:32px 18px 64px; } .hero { padding:24px; } }
@media(max-width:560px) { body { font-size:15px; } h1 { font-size:34px; } h2 { font-size:22px; margin-top:38px; } .hero p { font-size:16px; } .table-scroll { border-radius:8px; margin-left:-2px; margin-right:-2px; } th,td { padding:11px 12px; } }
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
                    relhref = Path(__import__('os').path.relpath(href, base)).as_posix()
                    return f'[{label}]({relhref})'
            return f'<span title="Unresolved Obsidian link">{html.escape(label)}</span>'
        return re.sub(r'\[\[([^\]]+)\]\]', repl, text)

    groups: dict[str, list[tuple[Path, str]]] = {}
    for rel, text in texts.items():
        group = rel.parts[0] if len(rel.parts) > 1 else 'Start here'
        groups.setdefault(group, []).append((rel, title_for(rel, text)))

    def navigation(current: Path) -> str:
        out = ['<a class="brand" href="%s">Longevity<br>Knowledge Base</a>' % Path(__import__('os').path.relpath('index.html', Path(urls[current]).parent)).as_posix(), '<div class="tagline">Evidence-aware aging research</div>', '<nav>']
        for group, items in groups.items():
            out.append(f'<h2>{html.escape(group)}</h2>')
            for rel, title in items:
                href = Path(__import__('os').path.relpath(urls[rel], Path(urls[current]).parent)).as_posix()
                active = ' active' if rel == current else ''
                out.append(f'<a class="{active.strip()}" href="{href}">{html.escape(title)}</a>')
        out.append('</nav>')
        return ''.join(out)

    md = markdown.Markdown(extensions=['tables', 'fenced_code', 'sane_lists', 'toc'])
    for rel, raw in texts.items():
        body = convert_wikilinks(strip_frontmatter(raw), rel)
        content = md.reset().convert(body)
        content = re.sub(r'(<table>.*?</table>)', r'<div class="table-scroll">\1</div>', content, flags=re.S)
        destination = out / urls[rel]
        destination.parent.mkdir(parents=True, exist_ok=True)
        css_href = Path(__import__('os').path.relpath(out / 'assets/site.css', destination.parent)).as_posix()
        source_url = f'{REPOSITORY}/blob/main/{quote((SOURCE / rel).relative_to(ROOT).as_posix())}'
        page_kind = 'dashboard' if rel == Path('00 Dashboard/Aging Dashboard.md') else 'note'
        page = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title_for(rel, raw))} · Longevity Knowledge Base</title><link rel="stylesheet" href="{css_href}"></head><body class="{page_kind}"><div class="shell"><aside>{navigation(rel)}</aside><main><div class="meta">Longevity Knowledge Base · evidence-aware research notes</div>{content}<footer><a href="{source_url}">Исходник заметки на GitHub</a></footer></main></div></body></html>'''
        destination.write_text(page, encoding='utf-8')

    dashboard = Path('00 Dashboard/Aging Dashboard.md')
    dashboard_link = urls[dashboard]
    cards = []
    for rel in [Path('03 Interventions/Exercise.md'), Path('03 Interventions/Sleep.md'), Path('03 Interventions/Caloric Restriction.md'), Path('03 Interventions/Omega-3 and Vitamin D.md'), Path('03 Interventions/Senolytics.md'), Path('03 Interventions/Partial Reprogramming Therapies.md')]:
        cards.append(f'<a class="card" href="{urls[rel]}"><strong>{html.escape(title_for(rel, texts[rel]))}</strong><small>{"Practical now" if "Exercise" in rel.name or "Sleep" in rel.name else "Evidence note"}</small></a>')
    index = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Longevity Knowledge Base</title><link rel="stylesheet" href="assets/site.css"></head><body><main><section class="hero"><div class="meta">PUBLIC RESEARCH DASHBOARD</div><h1>Longevity Knowledge Base</h1><p>Структурированная база по биологии старения, интервенциям и уровню доказательности. Доказанные human effects, promising preclinical directions и speculative upside отмечены отдельно.</p></section><div class="notice"><strong>Как читать:</strong> смотрите отдельно на biomarkers, function, morbidity и mortality/lifespan. Ранние мышиные данные не равны доказанному эффекту у людей.</div><h2>Открыть дашборд</h2><div class="card-grid"><a class="card" href="{dashboard_link}"><strong>Aging Dashboard</strong><small>Главная таблица факторов, интервенций и доказательности</small></a><a class="card" href="{urls[Path('00 Dashboard/Executive Summary.md')]}"><strong>Executive Summary</strong><small>Ключевые выводы в коротком виде</small></a><a class="card" href="{urls[Path('05 Evidence/Human Clinical Evidence.md')]}"><strong>Human Clinical Evidence</strong><small>Проверенные данные у людей</small></a></div><h2>Key intervention notes</h2><div class="card-grid">{''.join(cards)}</div><footer><a href="{REPOSITORY}">База знаний на GitHub</a></footer></main></body></html>'''
    (out / 'index.html').write_text(index, encoding='utf-8')
    (out / 'assets').mkdir(exist_ok=True)
    (out / 'assets/site.css').write_text(CSS, encoding='utf-8')
    (out / '.nojekyll').write_text('', encoding='utf-8')
    print(f'Built {len(texts)} note pages + homepage at {out}')

if __name__ == '__main__':
    main()
