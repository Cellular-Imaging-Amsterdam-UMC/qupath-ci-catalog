document.querySelectorAll('[data-copy]').forEach((button) => {
  button.hidden = false;
  const status = button.closest('.copyline').nextElementSibling;
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(button.dataset.copy);
      status.textContent = 'Catalog URL copied.';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(button.previousElementSibling);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'Catalog URL selected. Press Ctrl+C or Command+C to copy.';
    }
  });
});

const search = document.querySelector('.search');
if (search) {
  search.hidden = false;
  const stages = [...document.querySelectorAll('[data-filter-section]')];
  const input = search.querySelector('input');
  const empty = document.querySelector('.filter-empty');
  input.addEventListener('input', () => {
    const query = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    stages.forEach((stage) => {
      const cards = [...stage.querySelectorAll('[data-filter-item]')];
      cards.forEach((card) => {
        const text = card.textContent.toLowerCase();
        card.hidden = !query.every((word) => text.includes(word));
      });
      stage.hidden = cards.every((card) => card.hidden);
    });
    empty.hidden = stages.some((stage) => !stage.hidden);
  });
}

const play = document.querySelector('[data-play]');
if (play) {
  play.hidden = false;
  const nodes = [...document.querySelectorAll('.demo-flow li')];
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let timers = [];
  play.addEventListener('click', () => {
    timers.forEach(clearTimeout);
    nodes.forEach((node) => node.classList.toggle('lit', reduced.matches));
    timers = reduced.matches ? [] : nodes.map((node, index) =>
      setTimeout(() => node.classList.add('lit'), index * 235));
  });
}
