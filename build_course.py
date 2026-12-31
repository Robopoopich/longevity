"""Build the course from parallel Markdown lessons. Optional material stays outside the exercises."""
import html
import re
import markdown
from course_figures import figure

def render_course(source, en, mechanisms):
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
    lessons.extend(part.strip() for part in mechanisms.split("<!-- section -->"))
    if len(lessons) != 28:
        raise ValueError("Expected 14 optional exercises and 14 illustrated lessons")
    course_title, lead = intro.split('\n\n', 1)
    phases = {
        15: tr('1 · Биохимия', '1 · Biochemistry'),
        19: tr('2 · Молекулярная биология', '2 · Molecular biology'),
        20: tr('3 · Сигналы клетки', '3 · Cell signalling'),
        22: tr('4 · Физиология', '4 · Physiology'),
        24: tr('5 · Фармакология', '5 · Pharmacology'),
        25: tr('6 · Биология старения', '6 · Biology of ageing'),
        26: tr('7 · Данные', '7 · Measurements'),
        27: tr('8 · Системная биология', '8 · Systems biology')
    }
    nav, lessons_html, review = [], [], []
    # Public anchors and storage keys stay stable while the core lessons start at 1.
    first_core = 15
    core_count = len(lessons) - first_core + 1
    keys = set()
    for i, lesson in enumerate(lessons, 1):
        optional = i < first_core
        number = i if optional else i - first_core + 1
        heading, meta, goal, rest = lesson.split('\n\n', 3)
        title = html.escape(heading.removeprefix(f'## {number}. '))
        key, short, aliases = re.fullmatch(r'<!-- step (\w+) \| (.+?) \| ([\w -]+) -->', meta).groups()
        keys.add(key)
        body, quiz = rest.split('\n\n### ', 1)
        question, choices, solution = quiz.split('\n\n', 2)
        further = ''
        practice = ''
        if optional:
            content = md(body)
        else:
            before, after = body.split("\n\n@", 1)
            caption, after = after.split("\n\n", 1)
            content = md(before) + figure(i, en, caption) + md(after)
            solution, reading = solution.split('<!-- further -->')
            if '<!-- lab -->' in reading:
                reading, lab_text = reading.split('<!-- lab -->')
                subhead, instruction, example = lab_text.strip().split('\n\n', 2)
                practice = (f'<div class="practice"><h3>{html.escape(subhead)}</h3>{md(instruction)}'
                            + extra(f'example-{i}', tr('Сверить с примером', 'Compare with an example'), example)
                            + '</div>')
            further = extra(f'optional-{i}', tr('Видео и источники · по желанию', 'Optional video and sources') if 'teach-in.ru' in reading else tr('Источники · по желанию', 'Optional sources'), reading)
        options = [re.fullmatch(r'- \[([ x])\] (.+)', line).groups() for line in choices.splitlines()]
        if len(options) != 3 or sum(correct == 'x' for correct, _ in options) != 1:
            raise ValueError(f'Check exercise {i}')
        if optional:
            phase = tr('Повторение', 'Review')
        if i in phases:
            phase = phases[i]
            nav.append(f'<div class="phase">{phase}</div>')
        if not optional:
            nav.append(f'<a href="#lesson-{i}" data-index="{number}"><span>{number:02}</span>{html.escape(short)}</a>')
        links = ''.join(f'<span class="anchor" id="{a}"></span>' for a in aliases.split())
        radios = []
        for j, (correct, text) in enumerate(options):
            right = '1' if correct == 'x' else '0'
            radios.append(f'<label><input type="radio" name="question-{i}" value="{j}" data-right="{right}">'
                          f'<span>{html.escape(text)}</span></label>')
        answer = next(text for flag, text in options if flag == 'x')
        target = f'lesson-{i+1}' if i < len(lessons) else 'finish'
        action = tr('Дальше', 'Next') if i < len(lessons) else tr('К итогу', 'Wrap up')
        if i == first_core - 1:
            action = tr('К биохимии','To biochemistry')
        tag = tr('Дополнительное задание','Optional exercise') if optional else tr('Урок','Lesson')
        anchor = 'review-1' if i == 1 else f'lesson-{i}'
        dest = review if optional else lessons_html
        dest.append(f'''<section class="lesson{' revision' if optional else ''}" data-step="{key}" id="{anchor}" tabindex="-1">
{links}<div class="lesson-tag">{tag} {number} / {core_count} <span>·</span> {phase}</div>
<h2>{title}</h2><p class="aim">{html.escape(goal.strip("*"))}</p>
{content}
<div class="task">
<div class="task-label">{tr('Задание','Exercise')} {number:02}</div>
<fieldset><legend>{html.escape(question)}</legend>{''.join(radios)}</fieldset>
<div class="feedback" aria-live="polite"></div>
<details class="solution"><summary>{tr('Показать разбор','Show explanation')}</summary>
<p><strong>{html.escape(answer)}</strong></p>{md(solution)}</details>
</div>{practice}{further}
<div class="actions"><label class="complete"><input type="checkbox">{tr('Готово','Completed') if optional else tr('Урок пройден','Completed')}</label>
<a class="forward" href="#{target}">{action} <span aria-hidden="true">→</span></a></div>
</section>''')
    if keys != set("123456789ABCD") | {"10"} | {f"bio{i}" for i in range(15,29)}:
        raise ValueError("Unknown lesson progress keys")
    old_title = tr('_1', 'biology-for-analysts-from-plasma-to-prediction')
    old_how = tr('_2', 'how-to-study')
    lead, warmup = lead.split('<!-- warmup -->')
    question, explanation = warmup.split('<!-- explanation -->')
    lead_html = md(lead)
    overview = extra("roadmap", tr("От анализа крови до виртуальных популяций · план проекта",
                                    "From blood tests to virtual populations · project plan"), roadmap)
    supplements = ''.join([
        extra('workbook', tr('Код и данные для самостоятельной практики', 'Code and data for independent practice'), lab),
        f'<details class="supplement" id="review-tasks"><summary>{tr("Повторение · 14 вводных заданий вне зачёта", "Review · 14 optional introductory exercises")}</summary>{"".join(review)}</details>',
        extra('dubynin', tr('Лекции Дубынина и конспекты МГУ', 'Dubynin lectures and notes in Russian'), lectures),
        extra('terms', tr('Словарь и коды групп', 'Glossary and group codes'), terms),
        extra('sources', tr('Источники и видео по темам', 'Sources and videos by topic'), sources)
    ])
    return f'''<div class="study">
<div class="directory">
<div class="progress-label"><strong>{tr('Программа','Course')}</strong><span id="score" role="status"></span></div>
<progress max="{core_count}" value="0" aria-label="{tr('Пройдено','Completed')}"></progress>
<details id="outline" open><summary>{tr('Все уроки','All lessons')}</summary>
<div class="outline-list" role="navigation" aria-label="{tr('Уроки','Lessons')}"><a href="#lesson-1">{tr('0 · Короткое введение','0 · Quick introduction')}</a>{''.join(nav)}
<div class="phase">{tr('Дополнительно','Optional')}</div>
<a href="#review-tasks">{tr('Повторение','Review')}</a><a href="#terms">{tr('Словарь','Glossary')}</a><a href="#dubynin">{tr('Видеолекции','Lectures')}</a>
<a href="#workbook">{tr('Практика с кодом','Coding lab')}</a><a href="#sources">{tr('Источники','Sources')}</a>
</div></details></div>
<div class="reading">
<div class="course-intro" id="map"><span id="{old_how}"></span>
<h1 id="{old_title}">{html.escape(course_title[2:])}</h1>{lead_html}
<a hidden id="resume"></a>
<a class="skip-intro" href="#lesson-15">{tr('Сразу к биохимии →','Go straight to biochemistry →')}</a>{overview}</div>
<section class="lesson warmup" id="lesson-1">
<div class="lesson-tag">{tr('Модуль 0 · один вопрос','Module 0 · one question')}</div>
{md(question)}
{extra('warmup-answer', tr('Показать разбор', 'Show explanation'), explanation)}
<a class="forward" href="#lesson-15">{tr('К уроку 1 · Вход в клетку →','Lesson 1 · Entering a cell →')}</a>
</section>
{''.join(lessons_html)}
<section id="finish" tabindex="-1">
<h2>{tr('От модели к реальным данным', 'From a model to real data')}</h2>
<p>{tr('Закройте разбор и попробуйте объяснить, почему одинаковая глюкоза в крови совместима с разными потерями через почки. Если можете нарисовать оба пути и выбрать измерение для проверки, переходите к практике.', 'Close the explanation and show how the same blood glucose can coexist with different urinary losses. If you can draw both paths and choose a measurement to test them, move on to practice.')}</p>
<p>{tr('Следующий шаг — проверьте по исходным данным сигнал аланина из урока 12. Затем воспроизведите расчёт для рапамицина. В тетради проверяем опубликованные числа. Самостоятельное обучение модели будет отдельным исследовательским этапом.', 'Next, check the alanine signal from lesson 12 using the original data. Then reproduce the rapamycin calculation. The notebook verifies published numbers. Training the model is a separate research step.')}</p>
<a class="forward" href="#workbook">{tr('К практике с данными →','Open the data exercise →')}</a>
</section>
<div class="references">{supplements}</div>
</div></div>'''
