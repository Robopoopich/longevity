// Only core lessons count towards progress. Review tasks keep their original keys.
const ru = document.documentElement.lang === 'ru';
const tr = (r, e) => ru ? r : e;
const tasks = [...document.querySelectorAll('.lesson[data-step]')];
const lessons = tasks.filter(s => !s.classList.contains('revision'));
const links = [...document.querySelectorAll('.outline-list [data-index]')];
const outline = document.getElementById('outline');
const small = matchMedia('(max-width:880px)');
const resize = () => { outline.open = !small.matches; };
resize();
small.addEventListener('change', resize);
outline.addEventListener('click', e => {
  if (small.matches && e.target.closest('a')) outline.open = false;
});
const score = document.getElementById('score');
const bar = document.querySelector('.directory progress');
const resume = document.getElementById('resume');
const checks = lessons.map(s => s.querySelector('.complete input'));
function refresh() {
  const count = checks.filter(c => c.checked).length;
  bar.value = count;
  score.textContent = tr(count+' из '+checks.length, count+' of '+checks.length);
  const next = checks.findIndex(c => !c.checked);
  resume.hidden = count === 0 || next === 0;
  resume.href = next < 0 ? '#finish' : '#'+lessons[next].id;
  resume.textContent = next < 0 ? tr('К итогам курса','Course summary') : tr('Продолжить с урока ','Continue with lesson ')+(next+1)+' →';
  checks.forEach((c,i) => links[i].classList.toggle('done', c.checked));
}
tasks.forEach(section => {
  const key = section.dataset.step;
  const storeKey = 'longevity.biology.v1.' + (/^\d+$/.test(key) ? Number(key)-1 : key);
  const check = section.querySelector('.complete input');
  try { check.checked = localStorage.getItem(storeKey) === '1'; } catch {}
  check.addEventListener('change', () => {
    try { localStorage.setItem(storeKey, check.checked ? '1' : '0'); } catch {}
    refresh();
  });
  const task = section.querySelector('.task');
  const feedback = task.querySelector('.feedback');
  const solution = task.querySelector('.solution');
  const label = solution.querySelector('summary');
  const initial = label.textContent;
  solution.addEventListener('toggle', () => {
    label.textContent = solution.open ? tr('Скрыть разбор','Hide explanation') : initial;
  });
  task.addEventListener('change', event => {
    const input = event.target;
    if (input.type !== 'radio') return;
    const correct = input.dataset.right === '1';
    task.querySelectorAll('label').forEach(l => l.classList.remove('good','retry'));
    input.closest('label').classList.add(correct ? 'good' : 'retry');
    feedback.classList.toggle('good',correct);
    feedback.textContent = correct ? tr('Верно.','Correct.') : tr('Попробуйте ещё раз или откройте разбор ниже.','Try again or open the explanation below.');
    solution.open = correct;
    if (correct && !check.checked) {
      check.checked = true;
      check.dispatchEvent(new Event('change'));
    }
  });
});
refresh();

function reveal() {
  const target = document.getElementById(location.hash.slice(1));
  if (!target) return;
  for (let node=target; node; node=node.parentElement) {
    if (node.tagName === 'DETAILS' && node.id !== 'roadmap') node.open = true;
  }
  const anchor = target.id === 'roadmap' ? document.getElementById('map') : target;
  anchor.scrollIntoView({block:'start'});
}
window.addEventListener('hashchange', reveal);
if (location.hash) requestAnimationFrame(reveal);
let active = -2;
function highlight() {
  const y = Math.min(200,window.innerHeight/3);
  let current = -1;
  for (let i=0;i<lessons.length;i++) {
    if (lessons[i].getBoundingClientRect().top <= y) current = i;
  }
  if (current === active) return;
  active = current;
  links.forEach((link,i) => {
    if (i===active) link.setAttribute('aria-current','step');
    else link.removeAttribute('aria-current');
  });
  const intro = document.querySelector('.outline-list a[href="#lesson-1"]');
  if (active < 0) intro.setAttribute('aria-current', 'step');
  else intro.removeAttribute('aria-current');
  if (!small.matches && active >= 0) {
    const panel = document.querySelector('.directory');
    const line = links[active].getBoundingClientRect();
    const box = panel.getBoundingClientRect();
    if (line.bottom>box.bottom-18 || line.top<box.top+4)
      panel.scrollTop += line.top-box.top-box.height/2;
  }
}
window.addEventListener('scroll', highlight, {passive:true});
highlight();
const language = document.querySelector('a.switch');
if (language) language.addEventListener('click', () => {
  const visible = tasks.find(section => {
    const bounds = section.getBoundingClientRect();
    return bounds.height && bounds.top <= 200 && bounds.bottom > 200;
  });
  language.hash = visible ? visible.id : (active < 0 ? 'lesson-1' : 'finish');
});

// The static SVGs and worked numerical examples remain readable without JavaScript.
document.querySelectorAll('.bio .sliders').forEach(panel => {
  const fig = panel.closest('figure');
  const inputs = [...panel.querySelectorAll('input')];
  const output = panel.querySelector('output');
  const fmt = n => n.toLocaleString(ru ? 'ru-RU' : 'en-US', {maximumFractionDigits:2});
  function curve(index, end, max, fn) {
    const points = Array.from({length:121}, (_,i) =>
      (46+352*i/120).toFixed(2)+' '+(204-160*fn(end*i/120)/max).toFixed(2));
    fig.querySelector('[data-line="'+index+'"]').setAttribute('d','M'+points.join(' L'));
  }
  function draw() {
    const [a,b] = inputs.map(el => {
      el.nextElementSibling.textContent = fmt(el.valueAsNumber);
      return el.valueAsNumber;
    });
    switch (fig.dataset.plot) {
      case '16': {
        const rate = x => b*x/(2+x);
        curve(0,12,16,rate);
        const point = fig.querySelector('circle');
        point.setAttribute('cx',46+352*a/12);
        point.setAttribute('cy',204-10*rate(a));
        fig.querySelector('[data-limit]').setAttribute('d','M46 '+(204-10*b)+'H398');
        output.textContent = 'v = '+fmt(rate(a));
        break;
      }
      case '22': {
        const second = Math.min(100-a,b);
        const net = a+second;
        output.textContent = tr('Вернулось ','Returned ')+a+' + '+second+' = '+net+tr(' · В моче ',' · Urine ')+(100-net);
        break;
      }
      case '24':
        curve(0,12,100,t => 100*2**(-t/a));
        curve(1,12,100,t => 100/(1+2**(t/a)/4));
        output.textContent = tr('50% ответа через ','50% response after ')+fmt(2*a)+tr(' ч',' h');
        break;
      case '27': {
        const balance = t => b === 0 ? -a*t : a*Math.expm1(-b*t)/b;
        curve(0,6,48,t => 48-a*t);
        curve(1,6,48,t => 48+balance(t));
        output.textContent = tr('Через 6 ч · ','After 6 h · ')+fmt(balance(6));
        break;
      }
    }
  }
  panel.addEventListener('input',draw);
  draw();
  panel.hidden = false;
});
