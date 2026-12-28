"""Build the course from parallel Markdown lessons. Optional material stays outside the exercises."""
import html
import re
import markdown

def render_course(source, en):
    def tr(ru, english):
        return english if en else ru

    def md(text):
        return markdown.markdown(text.strip(), extensions=["fenced_code", "sane_lists"])

    def extra(key, caption, content):
        return (f'<details class="supplement" id="{key}"><summary>{caption}</summary>'
                f'<div class="more">{md(content)}</div></details>')

    parts = [s.strip() for s in source.split("<!-- section -->")]
    intro, roadmap, *lessons, lab, lectures, terms, sources = parts
    if len(lessons) != 14:
        raise ValueError("Expected 14 lessons")
    course_title, lead = intro.split('\n\n', 1)
    phases = {
        1: tr('От пробы к данным', 'From sample to data'),
        5: tr('Проверка прогноза', 'Testing predictions'),
        8: tr('Механизмы и ошибки', 'Mechanisms and errors'),
        11: tr('Решение о пользе', 'Judging benefit')
    }
    nav, lessons_html = [], []
    keys = set()
    for i, lesson in enumerate(lessons, 1):
        heading, meta, goal, rest = lesson.split('\n\n', 3)
        title = html.escape(heading.removeprefix(f'## {i}. '))
        key, short, aliases = re.fullmatch(r'<!-- step (\w+) \| (.+?) \| ([\w -]+) -->', meta).groups()
        keys.add(key)
        body, quiz = rest.split('\n\n### ', 1)
        question, choices, solution = quiz.split('\n\n', 2)
        options = [re.fullmatch(r'- \[([ x])\] (.+)', line).groups() for line in choices.splitlines()]
        if len(options) != 3 or sum(correct == 'x' for correct, _ in options) != 1:
            raise ValueError(f'Check exercise {i}')
        if i in phases:
            phase = phases[i]
            nav.append(f'<div class="phase">{phase}</div>')
        nav.append(f'<a href="#lesson-{i}" data-index="{i}"><span>{i:02}</span>{html.escape(short)}</a>')
        links = ''.join(f'<span class="anchor" id="{a}"></span>' for a in aliases.split())
        radios = []
        for j, (correct, text) in enumerate(options):
            right = '1' if correct == 'x' else '0'
            radios.append(f'<label><input type="radio" name="question-{i}" value="{j}" data-right="{right}">'
                          f'<span>{html.escape(text)}</span></label>')
        answer = next(text for flag, text in options if flag == 'x')
        target = f'lesson-{i+1}' if i < len(lessons) else 'finish'
        action = tr('Дальше', 'Next') if i < len(lessons) else tr('К итогу', 'Wrap up')
        lessons_html.append(f'''<section class="lesson" data-step="{key}" id="lesson-{i}" tabindex="-1">
{links}<div class="lesson-tag">{tr('Урок','Lesson')} {i} / {len(lessons)} <span>·</span> {phase}</div>
<h2>{title}</h2><p class="aim">{html.escape(goal.strip("*"))}</p>
{md(body)}
<div class="task">
<div class="task-label">{tr('Задание','Exercise')} {i:02}</div>
<fieldset><legend>{html.escape(question)}</legend>{''.join(radios)}</fieldset>
<div class="feedback" aria-live="polite"></div>
<details class="solution"><summary>{tr('Показать разбор','Show explanation')}</summary>
<p><strong>{html.escape(answer)}</strong></p>{md(solution)}</details>
</div>
<div class="actions"><label class="complete"><input type="checkbox">{tr('Урок пройден','Completed')}</label>
<a class="forward" href="#{target}">{action} <span aria-hidden="true">→</span></a></div>
</section>''')
    if keys != set("123456789ABCD") | {"10"}:
        raise ValueError("Unknown lesson progress keys")
    old_title = tr('_1', 'biology-for-analysts-from-plasma-to-prediction')
    old_how = tr('_2', 'how-to-study')
    lead_html = md(lead)
    overview = extra("roadmap", tr("От анализа крови до виртуальных популяций · план проекта",
                                    "From blood tests to virtual populations · project plan"), roadmap)
    supplements = ''.join([
        extra('workbook', tr('Код и данные для самостоятельной практики', 'Code and data for independent practice'), lab),
        extra('dubynin', tr('Лекции Дубынина и конспекты МГУ', 'Dubynin lectures and notes in Russian'), lectures),
        extra('terms', tr('Словарь и коды групп', 'Glossary and group codes'), terms),
        extra('sources', tr('Источники и видео по темам', 'Sources and videos by topic'), sources)
    ])
    return f'''<div class="study">
<div class="directory">
<div class="progress-label"><strong>{tr('Программа','Course')}</strong><span id="score" role="status"></span></div>
<progress max="{len(lessons)}" value="0" aria-label="{tr('Пройдено','Completed')}"></progress>
<details id="outline" open><summary>{tr('Все уроки','All lessons')}</summary>
<div class="outline-list" role="navigation" aria-label="{tr('Уроки','Lessons')}">{''.join(nav)}
<div class="phase">{tr('Дополнительно','Optional')}</div>
<a href="#terms">{tr('Словарь','Glossary')}</a><a href="#dubynin">{tr('Видеолекции','Lectures')}</a>
<a href="#workbook">{tr('Практика с кодом','Coding lab')}</a><a href="#sources">{tr('Источники','Sources')}</a>
</div></details></div>
<div class="reading">
<div class="course-intro" id="map"><span id="{old_how}"></span>
<h1 id="{old_title}">{html.escape(course_title[2:])}</h1>{lead_html}
<a hidden id="resume"></a>{overview}</div>
{''.join(lessons_html)}
<section id="finish" tabindex="-1">
<h2>{tr('Что вы теперь можете проверить', 'What you can now evaluate')}</h2>
<p>{tr('Вы прошли путь от одного измерения до решения об отборе препарата. Теперь для любой похожей работы задайте три вопроса. Что измерили у каждого участника? Откуда взяли результат для сравнения? На ком прогноз дал ошибку?', 'You have gone from a single measurement to a selection decision. For any similar study, ask three questions. What was measured per participant? Where did the reference outcome come from? Where did the prediction fail?')}</p>
<p>{tr('На этом основной курс заканчивается. Если хотите повторить расчёты на реальных данных, откройте практику с кодом ниже.', 'This completes the core material. To repeat the calculations on real data, expand the coding lab below.')}</p>
</section>
<div class="references">{supplements}</div>
</div></div>'''
