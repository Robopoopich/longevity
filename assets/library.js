const form = document.querySelector('#filters');
const results = document.querySelector('#results');
const count = document.querySelector('#count');
const previous = document.querySelector('#prev');
const next = document.querySelector('#next');
const language = document.documentElement.lang;
const label = (ru, en) => language === 'ru' ? ru : en;
const params = new URLSearchParams(location.search);
const pageSize = 25;
const synonyms = {
  'старение': ['aging', 'ageing', 'senescence'],
  'долголетие': ['longevity', 'lifespan', 'life span'],
  'здоровое старение': ['healthy aging', 'healthy ageing'],
  'здоровье': ['health'],
  'геронтология': ['gerontology'],
  'омоложение': ['rejuvenation'],
  'перепрограммирование': ['reprogramming'],
  'сенолитики': ['senolytic'],
  'сон': ['sleep'],
  'физическая активность': ['exercise', 'physical activity'],
  'воспаление': ['inflammation', 'inflammaging'],
  'эпигенетика': ['epigenetic'],
  'мыши': ['mouse', 'mice'],
  'рак': ['cancer'],
  'питание': ['diet', 'nutrition'],
  'ограничение калорийности': ['calorie restriction', 'caloric restriction']
};
let records = [];
let matches = [];
let page = Math.max(1, parseInt(params.get('page'), 10) || 1);

function element(tag, text) {
  const node = document.createElement(tag);
  node.textContent = text;
  return node;
}

function link(title, url) {
  const node = element('a', title);
  node.href = url;
  return node;
}

function recordView(item) {
  const row = element('article', '');
  row.className = 'record';
  const type = form.elements.type.querySelector('[value="' + item.type + '"]').textContent;
  const meta = [type, item.year, item.source, item.author].filter(Boolean);
  if (item.status !== 'index') {
    meta.push(form.elements.status.querySelector('[value="' + item.status + '"]').textContent);
  }
  row.append(element('small', meta.join(' · ')));
  const title = element('h2', '');
  const pubmed = 'https://pubmed.ncbi.nlm.nih.gov/' + item.pmid + '/';
  const doi = 'https://doi.org/' + encodeURI(item.doi || '').replaceAll('#', '%23');
  title.append(link(item.title, item.url || (item.pmid ? pubmed : doi)));
  row.append(title);
  const links = element('small', '');
  if (item.doi) links.append(link('DOI ' + item.doi, doi));
  if (item.pmid) links.append(link('PMID ' + item.pmid, pubmed));
  if (item.isbn) links.append(link('ISBN ' + item.isbn, item.url || doi));
  if (item.status === 'review') links.append(link(label('Читать обзор', 'Read review'), 'review.html'));
  row.append(links);
  return row;
}

function render() {
  const pages = Math.ceil(matches.length / pageSize);
  page = Math.min(page, Math.max(1, pages));
  const start = (page - 1) * pageSize;
  count.textContent = label('Найдено ', 'Results ') + matches.length.toLocaleString(language);
  results.replaceChildren(...matches.slice(start, start + pageSize).map(recordView));
  if (!matches.length) {
    results.append(element('p', label('Попробуйте английский термин или снимите фильтры.',
                                      'Try another term or clear filters.')));
  }
  previous.disabled = page <= 1;
  next.disabled = page >= pages;
  document.querySelector('#page').textContent = pages ? page + ' / ' + pages : '0 / 0';
  const query = new URLSearchParams();
  for (const [key, value] of new FormData(form)) if (value) query.set(key, value);
  if (page > 1) query.set('page', page);
  const suffix = query.size ? '?' + query : '';
  history.replaceState(null, '', location.pathname + suffix);
  document.querySelector('.switch').search = suffix;
}

function filter() {
  const {q, type, status, year} = Object.fromEntries(new FormData(form));
  const term = q.trim().toLowerCase();
  const words = term.split(/\s+/);
  const alternatives = synonyms[term];
  matches = records.filter(({item, text}) => {
    if (type && item.type !== type) return false;
    if (status && item.status !== status) return false;
    if (year && String(item.year) !== year) return false;
    return alternatives ? alternatives.some(word => text.includes(word)) :
      words.every(word => text.includes(word));
  }).map(record => record.item);
  render();
}

async function start() {
  const response = await fetch(document.querySelector('#download').href);
  if (!response.ok) throw new Error(response.statusText);
  const items = await response.json();
  records = items.map(item => ({item, text: Object.values(item).join(' ').toLowerCase()}));
  const years = [...new Set(items.map(item => item.year))].sort((a, b) => b - a);
  for (const year of years) form.elements.year.add(new Option(year, year));
  for (const field of form.elements) {
    if (field.name && params.has(field.name)) field.value = params.get(field.name);
  }
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('input', () => { page = 1; filter(); });
  form.addEventListener('reset', () => {
    page = 1;
    requestAnimationFrame(filter);
  });
  function move(delta) {
    page += delta;
    render();
    count.scrollIntoView({block: 'start'});
  }
  previous.onclick = () => move(-1);
  next.onclick = () => move(1);
  filter();
}

start().catch(() => {
  count.textContent = label('Ошибка загрузки. Обновите страницу или скачайте JSON.',
                            'Loading failed. Refresh the page or download JSON.');
});
