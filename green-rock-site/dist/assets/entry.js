'use strict';

// Media is attached only after desktop and motion preferences have been checked.
const entry = document.getElementById('apresentacao');
const desktop = matchMedia('(min-width: 1100px) and (min-height: 620px) and (hover: hover) and (pointer: fine)');
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
const reduceData = matchMedia('(prefers-reduced-data: reduce)');
const connection = navigator.connection;
const limitedResources = () => reduceData.matches || connection?.saveData || /^(slow-2g|2g|3g)$/.test(connection?.effectiveType || '') || (navigator.deviceMemory && navigator.deviceMemory <= 2) || (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 2);
let disposeScene = null;
let loading = false;
let generation = 0;

function presentationFits() {
  entry.hidden = false;
  const header = document.querySelector('.site-header');
  entry.style.setProperty('--entry-header-height', `${header.offsetHeight}px`);
  entry.style.setProperty('--entry-visible-top', `${Math.max(header.offsetHeight, header.getBoundingClientRect().bottom)}px`);
  const stage = entry.querySelector('.entry-stage').getBoundingClientRect();
  const toolbar = entry.querySelector('.entry-toolbar').getBoundingClientRect();
  const bottom = entry.querySelector('.entry-bottom').getBoundingClientRect();
  return [...entry.querySelectorAll('[data-entry-panel]')].every(panel => {
    const box = panel.getBoundingClientRect();
    return box.top >= toolbar.bottom + 8 && box.bottom <= bottom.top - 8 && box.left >= stage.left && box.right <= stage.right;
  });
}

async function syncEntrance() {
  if (!entry) return;
  const eligible = desktop.matches && !reduceMotion.matches && !limitedResources() && presentationFits();
  if (!eligible) {
    generation++;
    if (entry.contains(document.activeElement)) document.getElementById('site-institucional')?.focus({preventScroll:true});
    entry.hidden = true;
    disposeScene?.();
    disposeScene = null;
    loading = false;
    return;
  }
  if (disposeScene || loading) return;
  loading = true;
  const current = ++generation;
  entry.hidden = false;
  entry.dataset.state = 'loading';
  try {
    const { createEntrance } = await import('./cinematic/entrance.js');
    if (current !== generation) return;
    const cleanup = await createEntrance(entry, () => current === generation);
    if (current !== generation) { cleanup(); return; }
    disposeScene = cleanup;
  } catch {
    // Useful static content and the skip link remain available on unsupported devices.
    if (current === generation) entry.dataset.state = 'static';
  } finally {
    if (current === generation) loading = false;
  }
}

desktop.addEventListener('change', syncEntrance);
reduceMotion.addEventListener('change', syncEntrance);
reduceData.addEventListener('change', syncEntrance);
connection?.addEventListener('change', syncEntrance);
window.addEventListener('pageshow', syncEntrance);
window.addEventListener('resize', syncEntrance, {passive:true});
// Text-only zoom can change the header without a window resize.
if (entry && 'ResizeObserver' in window) {
  new ResizeObserver(syncEntrance).observe(document.querySelector('.site-header'));
}
document.fonts.ready.then(syncEntrance);
syncEntrance();

entry?.querySelectorAll('a[href="#site-institucional"]').forEach(link => {
  link.addEventListener('click', event => {
    const content = document.getElementById('site-institucional');
    if (!content) return;
    event.preventDefault();
    content.scrollIntoView({behavior: reduceMotion.matches ? 'auto' : 'smooth', block:'start'});
    content.focus({preventScroll:true});
    history.replaceState(history.state, '', '#site-institucional');
  });
});
