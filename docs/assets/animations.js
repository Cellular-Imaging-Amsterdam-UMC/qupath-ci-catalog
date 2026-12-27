const gallery = document.querySelector('.replay-gallery');
const cards = [...gallery.querySelectorAll('.replay-card')];
const searchDemos = gallery.querySelector('#replay-search');
const topics = gallery.querySelectorAll('[data-choice]');
const viewer = gallery.querySelector('#replay-view');
const host = gallery.querySelector('#replay-host');
let topic = 'All';
function updateGallery() {
  const terms = searchDemos.value.toLowerCase().trim().split(/\s+/);
  let count = 0;
  for (const card of cards) {
    const words = (card.dataset.id + ' ' + card.textContent).toLowerCase();
    card.hidden = (topic !== 'All' && topic !== card.dataset.kind) || !terms.every(term => words.includes(term));
    if (!card.hidden) count++;
  }
  gallery.querySelector('#replay-count').textContent = count + (count === 1 ? ' workflow' : ' workflows');
  gallery.querySelector('.no-replays').hidden = count !== 0;
}
gallery.querySelector('.replay-tools').hidden = false;
for (const button of topics) {
  button.onclick = () => {
    topic = button.dataset.choice;
    topics.forEach(other => other.setAttribute('aria-pressed',String(other === button)));
    updateGallery();
  };
}
searchDemos.addEventListener('input',updateGallery);
updateGallery();
for (const link of gallery.querySelectorAll('.replay-link')) {
  link.addEventListener('click', event => {
    if (event.ctrlKey || event.shiftKey || event.metaKey || event.altKey || !viewer.showModal ||
        matchMedia('(max-width: 850px), (max-height: 730px)').matches) return;
    event.preventDefault();
    const frame = document.createElement('iframe');
    frame.title = link.querySelector('h2,h3').textContent;
    frame.allowFullscreen = true;
    frame.src = link.href;
    frame.onload = () => frame.focus();
    gallery.querySelector('#replay-current').textContent = frame.title;
    gallery.querySelector('#replay-tab').href = link.href;
    viewer.showModal();
    host.replaceChildren(frame);
  });
}
gallery.querySelector('#replay-close').onclick = () => viewer.close();
viewer.addEventListener('close', () => host.replaceChildren());
viewer.addEventListener('click', event => { if (event.target === viewer) viewer.close(); });
