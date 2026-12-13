(() => {
  const input = document.getElementById('catalog-search');
  if (!input) return;
  const rows = [...document.querySelectorAll('#track-list > li')];
  const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  input.addEventListener('input', () => {
    const terms = norm(input.value).trim().split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const row of rows) {
      row.hidden = !terms.every(term => norm(row.textContent).includes(term));
      if (!row.hidden) shown++;
    }
    document.getElementById('catalog-count').textContent = `${shown} músicas encontradas`;
  });
})();
