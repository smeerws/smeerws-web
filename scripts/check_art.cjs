const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const { selectWorks } = require('../website/assets/gallery.js');
const { mailUrl } = require('../website/assets/inquiry.js');
const data = JSON.parse(fs.readFileSync(path.join(root, 'website/data/artworks.json'), 'utf8'));
const works = data.map(w => ({ ...w, categories: [...w.categories,
  ...(['verkauft', 'transformiert'].includes(w.status) ? ['archiv'] : [])] }));
for (const category of ['malerei', 'digital']) {
  assert(selectWorks(works, category, 'newest').some(w => w.slug === 'sehe-dich'));
}
assert.equal(new Set(selectWorks(works, 'all', 'newest').map(w => w.slug)).size, works.length);
assert.deepEqual(selectWorks(works, 'archiv', 'newest').map(w => w.slug).sort(),
  data.filter(w => ['verkauft', 'transformiert'].includes(w.status)).map(w => w.slug).sort());
assert(!selectWorks(works, 'archiv', 'newest').some(w => w.status === 'verfuegbar'));
assert.equal(selectWorks(works, 'all', 'oldest')[0].year, Math.min(...data.map(w => w.year)));
assert.equal(selectWorks(works, 'all', 'newest')[0].year, Math.max(...data.map(w => w.year)));
assert.equal(selectWorks(works, 'missing', 'newest').length, 0);
assert.equal(selectWorks([{ title: 'Transformation', year: 2020, categories: ['archiv'] }], 'archiv', 'oldest').length, 1);
const url = new URL(mailUrl('Werk anfragen: Sehe dich & mehr', ' Müller ', 'Hallo,\nFrage zu Größe & Preis?'));
assert.equal(url.protocol, 'mailto:');
assert.equal(url.pathname, 'hello@smeerws.at');
assert.equal(url.searchParams.get('subject'), 'Werk anfragen: Sehe dich & mehr');
assert.equal(url.searchParams.get('body'), 'Hallo,\nFrage zu Größe & Preis?\n\nName: Müller');
for (const w of data) {
  const html = fs.readFileSync(path.join(root, 'dist', w.slug + '.html'), 'utf8');
  assert(!html.includes('Diese Folgeseite'));
  assert(html.includes('id="work-inquiry"'));
  assert.equal(html.includes('1.050 €'), w.slug === 'sehe-dich');
  if (w.status === 'verkauft') assert(!html.includes('>Werk anfragen ↗'));
}
const html = fs.readFileSync(path.join(root, 'dist/kunst.html'), 'utf8');
assert.equal((html.match(/class="gallery-card"/g) || []).length, data.length);
assert(html.includes('Entstehungsjahr'));
for (const file of ['gallery.js', 'inquiry.js']) {
  const source = fs.readFileSync(path.join(root, 'website/assets', file), 'utf8');
  for (const token of ['fetch(', 'localStorage', 'sessionStorage', 'document.cookie', 'XMLHttpRequest']) assert(!source.includes(token));
}
console.log('PASS: hybrid categories, archive, both year orders, no duplicates, empty selection, encoded mail context, public prices and no browser storage.');
