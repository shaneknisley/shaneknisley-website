'use strict';
document.documentElement.classList.add('js');
const nav = document.getElementById('nav');
const toggle = document.querySelector('.nav-toggle');
if (nav && toggle) {
  function closeMenu() { nav.classList.remove('is-open'); toggle.setAttribute('aria-expanded', 'false'); }
  toggle.addEventListener('click', () => { const isOpen = nav.classList.toggle('is-open'); toggle.setAttribute('aria-expanded', String(isOpen)); });
  window.addEventListener('keydown', event => { if (event.key === 'Escape') { closeMenu(); toggle.focus(); } });
  nav.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
}
document.querySelectorAll('[data-year]').forEach(el => el.textContent = String(new Date().getFullYear()));
const photo = window.SITE_CONFIG && window.SITE_CONFIG.profilePhoto;
if (typeof photo === 'string' && photo.startsWith('assets/') && !photo.includes('..')) {
  document.querySelectorAll('[data-profile]').forEach(el => {
    const img = new Image(); img.alt = 'Professional portrait of Shane Knisley';
    img.addEventListener('load', () => { el.prepend(img); const mark = el.querySelector('.portrait-monogram'); if (mark) mark.hidden = true; });
    img.src = photo;
  });
}
const filters = Array.from(document.querySelectorAll('[data-filter]'));
const projects = Array.from(document.querySelectorAll('[data-category]'));
function filterProjects(category) {
  let shown = 0;
  projects.forEach(project => { project.hidden = category !== 'all' && project.dataset.category !== category; if (!project.hidden) shown++; });
  filters.forEach(button => { const active = button.dataset.filter === category; button.classList.toggle('active', active); button.setAttribute('aria-pressed', String(active)); });
  const status = document.getElementById('filter-status'); if (status) status.textContent = `${shown} project${shown === 1 ? '' : 's'} displayed`;
}
filters.forEach(button => button.addEventListener('click', () => filterProjects(button.dataset.filter)));
window.addEventListener('hashchange', () => { if (projects.some(project => '#'+project.id === location.hash && project.hidden)) { filterProjects('all'); document.getElementById(location.hash.slice(1))?.scrollIntoView(); } });
const copy = document.querySelector('[data-copy-email]');
if (copy) copy.addEventListener('click', async () => {
  const status = document.querySelector('[data-copy-status]');
  try { await navigator.clipboard.writeText('shaneknisley@yahoo.com'); status.textContent = 'Email address copied.'; }
  catch { status.textContent = 'Copy is unavailable here. Select the email address above to copy it.'; }
});
const emailLink = document.querySelector('[data-email-link]');
if (emailLink) {
  const topics = {investigation:'AI Security Investigation Lab',compliance:'Compliance Evidence Accelerator',patterns:'Secure Cloud Pattern Library',ops:'Intelligent Operations Assistant',consulting:'Cloud and AI Solutions Studio',atlas:'Tide and Trail Atlas'};
  const topic = new URLSearchParams(location.search).get('project');
  if (topic && Object.prototype.hasOwnProperty.call(topics,topic)) emailLink.href = 'mailto:shaneknisley@yahoo.com?subject='+encodeURIComponent('Project inquiry: '+topics[topic]);
}
document.querySelectorAll('[data-print]').forEach(button => button.addEventListener('click', () => window.print()));

/* Layers of a secure workload. Without JavaScript every layer is shown. */
document.querySelectorAll('.layers').forEach(box => {
  const stops = Array.from(box.querySelectorAll('.stop'));
  const panels = Array.from(box.querySelectorAll('.layer'));
  function show(index, focus) {
    stops.forEach((stop, i) => {
      stop.setAttribute('aria-selected', String(i === index));
      stop.tabIndex = i === index ? 0 : -1;
      stop.classList.toggle('past', i < index);
      panels[i].hidden = i !== index;
    });
    box.querySelector('.stops').style.setProperty('--at', `${index * 100 / (stops.length - 1)}%`);
    if (focus) stops[index].focus();
  }
  stops.forEach((stop, i) => {
    stop.addEventListener('click', () => show(i));
    stop.addEventListener('keydown', event => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
      if (step) { event.preventDefault(); show((i + step + stops.length) % stops.length, true); }
    });
  });
  show(0);
});
