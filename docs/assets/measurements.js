(() => {
  const byId = id => document.getElementById(id);
  const grid = byId('pixel-grid');
  const controls = byId('lab-actions');
  const layout = ['..ccc..', '.ccccc.', 'ccnnncc', 'ccnnncc', 'ccnnncc', '.ccccc.', '..ccc..'].join('');
  const pixels = Array.from(layout, (item, index) => {
    const node = document.createElement('span');
    grid.appendChild(node);
    const kind = {'.': 'outside', n: 'nucleus', c: 'cytoplasm'}[item];
    const variation = (index * 17 + 3) % 38;
    return {node, kind, marker: (item === 'c' ? 142 : 38) + variation,
      dna: (item === 'n' ? 186 : 20) + variation};
  });
  const fmt = new Intl.NumberFormat('en-US', {maximumFractionDigits: 2});
  let mask = 'cell';
  let band = 'marker';
  function draw() {
    const selected = [];
    for (const pixel of pixels) {
      const active = pixel.kind !== 'outside' && (mask === 'cell' || mask === pixel.kind);
      const value = pixel[band];
      pixel.node.className = pixel.kind;
      pixel.node.textContent = pixel.kind === 'outside' ? '·' : value;
      if (active) {
        pixel.node.classList.add('lit', 'bright');
        pixel.node.style.setProperty('--strength', (64 + value * 0.15) + '%');
        selected.push(value);
      }
    }
    selected.sort((a, b) => a - b);
    const n = selected.length;
    const sum = selected.reduce((s, v) => s + v, 0);
    const mean = sum / n;
    const median = (selected[Math.floor((n - 1) / 2)] + selected[Math.floor(n / 2)]) / 2;
    const variance = selected.reduce((s, v) => s + (v - mean) ** 2, 0) / (n - 1);
    const label = mask[0].toUpperCase() + mask.slice(1) + ' · ' + (band === 'dna' ? 'DNA' : 'Marker');
    grid.setAttribute('aria-label', label + '. Selected pixel values ' + selected.join(', '));
    byId('lab-name').textContent = label;
    const numbers = byId('lab-values');
    numbers.replaceChildren();
    for (const [title, value] of [['Mean', mean], ['Median', median], ['Min', selected[0]], ['Max', selected[n - 1]],
      ['Std.Dev.', Math.sqrt(variance)], ['Variance', variance], ['Samples', n], ['Sum', sum]]) {
      const item = document.createElement('div');
      const name = document.createElement('dt');
      const number = document.createElement('dd');
      name.textContent = title;
      number.textContent = fmt.format(value);
      item.append(name, number);
      numbers.append(item);
    }
    byId('lab-math').textContent = 'Mean = ' + fmt.format(sum) + ' ÷ ' + n + ' ≈ ' + fmt.format(mean)
      + '. Sample variance divides the sum of squared deviations by ' + (n - 1) + '.';
  }
  for (const button of controls.querySelectorAll('button')) {
    button.addEventListener('click', () => {
      for (const other of button.parentElement.querySelectorAll('button')) {
        other.setAttribute('aria-pressed', String(other === button));
      }
      mask = button.dataset.mask || mask;
      band = button.dataset.band || band;
      draw();
    });
  }
  draw();
  controls.hidden = false;
  const query = byId('measure-query');
  const category = byId('measure-category');
  const groups = Array.from(document.querySelectorAll('[data-group]'));
  function normalize(value) {
    return value.toLowerCase().replace(/µ|μ/g, 'u').replace(/²/g,'2')
      .replace(/h&(?:amp;)?e/g,'he').replace(/std\.?\s*dev\.?/g, 'standard deviation')
      .replace(/[^a-z0-9]+/g,' ').trim();
  }
  const synonyms = {intensity:'fluorescence rgb he h-dab dab marker channel optical density standard deviation',
    extras:'mad percentiles coefficient variation', neighbors:'neighbour neighbours neighbour count spatial distance',
    colocalization:'colocalisation manders manders coefficient', shape:'perimeter diameter', mask:'bounding box angle'};
  const index = groups.map(section => {
    const key = section.dataset.group;
    const context = section.querySelector('header').textContent + ' ' + section.querySelector('p').textContent + ' ' + (synonyms[key] || '');
    return {section, key, rows:Array.from(section.querySelectorAll('[data-metric]'), row =>
      [row, normalize(context + ' ' + Array.from(row.querySelectorAll('dt, small, dd'), el => el.textContent).join(' '))])};
  });
  function filter() {
    const terms = normalize(query.value).split(/\s+/).filter(Boolean);
    let count = 0;
    for (const {section, key, rows} of index) {
      let visible = false;
      for (const [row, text] of rows) {
        row.hidden = (category.value !== '' && category.value !== key) || !terms.every(term => text.includes(term));
        if (!row.hidden) { visible = true; count++; }
      }
      section.hidden = !visible;
    }
    byId('measure-count').textContent = count + (count === 1 ? ' entry' : ' entries');
    byId('no-measures').hidden = count !== 0;
    byId('image-hint').hidden = !/\b(he|dab|stain|hematoxylin|eosin|fluorescence|rgb)\b/.test(normalize(query.value));
  }
  function clear() { query.value = ''; category.value = ''; filter(); }
  query.addEventListener('input', filter);
  category.addEventListener('change', filter);
  byId('clear-measures').addEventListener('click', () => {clear(); query.focus();});
  window.addEventListener('hashchange', () => {
    const target = byId(location.hash.slice(1));
    if (target && target.matches('[data-group]')) {clear(); target.scrollIntoView();}
  });
  byId('measure-filter').hidden = false;
  filter();
})();
