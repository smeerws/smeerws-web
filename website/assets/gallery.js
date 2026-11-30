/* Progressive filtering: without JavaScript all selected works remain accessible. */
(() => {
  function selectWorks(works, filter, order) {
    return works.filter(w => filter === 'all' || w.categories.includes(filter))
      .slice().sort((a, b) => (order === 'oldest' ? a.year - b.year : b.year - a.year)
        || a.title.localeCompare(b.title, 'de'));
  }
  if (typeof module !== 'undefined') module.exports = { selectWorks };
  if (typeof document === 'undefined') return;
  const grid = document.querySelector('.gallery-grid');
  if (!grid) return;
  const controls = document.querySelector('.gallery-controls');
  const buttons = [...controls.querySelectorAll('[data-filter]')];
  const sort = document.querySelector('#year-sort');
  const works = [...grid.children].map(element => ({ element, title: element.dataset.title,
    year: Number(element.dataset.year), categories: element.dataset.categories.split(' ') }));
  let filter = 'all';
  function render() {
    const selected = selectWorks(works, filter, sort.value);
    works.forEach(w => { w.element.hidden = !selected.includes(w); });
    selected.forEach(w => grid.append(w.element));
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.filter === filter)));
    document.querySelector('#gallery-count').textContent = `${selected.length} ${selected.length === 1 ? 'Arbeit' : 'Arbeiten'}`;
    document.querySelector('#gallery-empty').hidden = selected.length !== 0;
  }
  buttons.forEach(button => button.addEventListener('click', () => { filter = button.dataset.filter; render(); }));
  sort.addEventListener('change', render);
  controls.hidden = false;
  render();
})();
