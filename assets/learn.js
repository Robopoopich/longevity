// Lessons are always on the page. Extra reading and quiz feedback never gate progress.
const ru = document.documentElement.lang === 'ru';
const tr = (r, e) => ru ? r : e;
const lessons = [...document.querySelectorAll('.lesson[data-step]')];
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
  resume.href = next < 0 ? '#finish' : '#lesson-'+(next+1);
  resume.textContent = next < 0 ? tr('К итогам курса','Course summary') : tr('Продолжить с урока ','Continue with lesson ')+(next+1)+' →';
  checks.forEach((c,i) => links[i].classList.toggle('done', c.checked));
}
lessons.forEach((section,i) => {
  const key = section.dataset.step;
  const storeKey = 'longevity.biology.v1.' + (/^\d+$/.test(key) ? Number(key)-1 : key);
  const check = checks[i];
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
let active = -1;
function highlight() {
  const y = Math.min(200,window.innerHeight/3);
  let current = 0;
  for (let i=0;i<lessons.length;i++) {
    if (lessons[i].getBoundingClientRect().top <= y) current = i;
  }
  if (current === active) return;
  active = current;
  links.forEach((link,i) => {
    if (i===active) link.setAttribute('aria-current','step');
    else link.removeAttribute('aria-current');
  });
  if (!small.matches) {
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
  language.hash = window.scrollY < 120 ? '' : 'lesson-'+(active+1);
});
