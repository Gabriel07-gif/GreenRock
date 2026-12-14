const clamp = (n, a = 0, b = 1) => Math.max(a, Math.min(b, n));
const smooth = (a, b, n) => { const t = clamp((n - a) / (b - a)); return t * t * (3 - 2 * t); };

export function createEntrance(entry) {
  const stage = entry.querySelector('.entry-stage');
  const media = entry.querySelector('.entry-media');
  const header = document.querySelector('.site-header');
  const panels = [...entry.querySelectorAll('[data-entry-panel]')];
  const chapters = [...entry.querySelectorAll('[data-entry-to]')];
  const bar = entry.querySelector('.entry-progress span');
  const video = document.createElement('video');
  const lifetime = new AbortController();
  const options = {signal: lifetime.signal};
  let alive = true, ready = false, visible = true, raf = 0, last = 0;
  let target = 0, progress = 0, requestedTime = 0, active = -1;
  const boundaries = [0, .24, .51, .77, 1];
  const stops = [0, .36, .64, .93];
  media.style.backgroundImage = 'url("/assets/cinematic/island-poster.webp")';
  video.muted = true;
  video.playsInline = true;
  video.preload = 'auto';
  video.tabIndex = -1;
  video.setAttribute('aria-hidden', 'true');
  video.disablePictureInPicture = true;
  media.replaceChildren(video);

  function paintPanels(p) {
    const next = p < .24 ? 0 : p < .51 ? 1 : p < .77 ? 2 : 3;
    if (next !== active) {
      if (active >= 0 && panels[active].contains(document.activeElement)) entry.querySelector('.entry-skip').focus({preventScroll:true});
      panels.forEach((panel, i) => { panel.inert = i !== next; panel.setAttribute('aria-hidden', String(i !== next)); });
      chapters.forEach((button, i) => button.setAttribute('aria-pressed', String(i === next)));
      active = next;
      entry.dataset.chapter = String(next);
    }
    const fadeIn = next === 0 ? 1 : smooth(boundaries[next], boundaries[next] + .035, p);
    const fadeOut = next === 3 ? 1 : 1 - smooth(boundaries[next + 1] - .035, boundaries[next + 1], p);
    panels[next].style.opacity = String(fadeIn * fadeOut);
    const shade = smooth(.17, .29, p) * (1 - smooth(.75, .85, p) * .74);
    entry.style.setProperty('--scene-shade', String(shade));
    entry.dataset.theme = p > .235 && p < .805 ? 'dark' : 'light';
    bar.style.transform = `scaleX(${p})`;
  }

  function seekLatest() {
    if (!alive || !ready || !visible || document.hidden || video.seeking) return;
    if (Math.abs(video.currentTime - requestedTime) >= 1 / 48) video.currentTime = requestedTime;
  }

  function tick(now) {
    raf = 0;
    if (!alive || !ready || !visible || document.hidden) return;
    const delta = Math.min(64, last ? now - last : 16);
    last = now;
    progress += (target - progress) * (1 - Math.exp(-delta / 90));
    if (Math.abs(target - progress) < .0004) progress = target;
    paintPanels(progress);
    // Every frame is independently decodable; seeks are serialized, never queued.
    const duration = Math.max(0, video.duration - 1 / 24);
    requestedTime = Math.round(clamp((progress - .04) / .88) * duration * 24) / 24;
    requestedTime = Math.min(duration, requestedTime);
    seekLatest();
    if (progress !== target) raf = requestAnimationFrame(tick);
  }

  function schedule() {
    if (alive && ready && visible && !document.hidden && !raf) { last = 0; raf = requestAnimationFrame(tick); }
  }

  function measure() {
    if (!alive) return;
    const top = Math.max(header.offsetHeight, header.getBoundingClientRect().bottom);
    entry.style.setProperty('--entry-visible-top', `${top}px`);
    const box = entry.getBoundingClientRect();
    target = clamp((header.offsetHeight - box.top) / Math.max(1, entry.offsetHeight - stage.offsetHeight));
    schedule();
  }

  function fallback() {
    if (!alive) return;
    ready = false;
    cancelAnimationFrame(raf); raf = 0;
    entry.dataset.state = 'static';
    paintPanels(0);
    video.removeAttribute('src');
    video.load();
  }

  const timeout = setTimeout(fallback, 15000);
  video.addEventListener('loadeddata', () => {
    clearTimeout(timeout);
    if (!alive || !Number.isFinite(video.duration)) return;
    ready = true;
    entry.dataset.state = 'ready';
    measure();
  }, {...options, once:true});
  video.addEventListener('error', () => { clearTimeout(timeout); fallback(); }, options);
  video.addEventListener('seeked', seekLatest, options);
  window.addEventListener('scroll', measure, {...options, passive:true});
  window.addEventListener('resize', measure, options);
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { cancelAnimationFrame(raf); raf = 0; }
    else { measure(); seekLatest(); }
  }, options);
  const observer = new IntersectionObserver(([record]) => {
    visible = record.isIntersecting;
    if (visible) { measure(); seekLatest(); }
    else { cancelAnimationFrame(raf); raf = 0; }
  });
  observer.observe(entry);
  stage.addEventListener('pointermove', event => {
    if (!visible) return;
    const box = stage.getBoundingClientRect();
    media.style.setProperty('--pointer-x', `${((event.clientX - box.left) / box.width - .5) * -10}px`);
    media.style.setProperty('--pointer-y', `${((event.clientY - box.top) / box.height - .5) * -7}px`);
  }, {...options, passive:true});
  stage.addEventListener('pointerleave', () => { media.style.setProperty('--pointer-x','0px'); media.style.setProperty('--pointer-y','0px'); }, options);
  chapters.forEach((button, i) => button.addEventListener('click', () => {
    const start = entry.getBoundingClientRect().top + scrollY - header.offsetHeight;
    scrollTo({top: start + stops[i] * (entry.offsetHeight - stage.offsetHeight), behavior:'smooth'});
  }, options));
  paintPanels(0);
  measure();
  video.src = '/assets/cinematic/island-scrub.mp4';
  video.load();

  return () => {
    alive = false;
    clearTimeout(timeout);
    lifetime.abort();
    observer.disconnect();
    cancelAnimationFrame(raf);
    video.pause();
    video.removeAttribute('src');
    video.load();
    media.replaceChildren();
    media.removeAttribute('style');
    paintPanels(0);
  };
}
