'use strict';

const menuButton = document.querySelector('.menu-toggle');
const mainNav = document.getElementById('main-nav');
if (menuButton && mainNav) {
  const measureMenu = () => {
    if (!mainNav.classList.contains('is-open')) return;
    mainNav.style.setProperty('--menu-top', `${Math.max(0, document.querySelector('.site-header').getBoundingClientRect().bottom)}px`);
    mainNav.style.setProperty('--visual-height', `${window.visualViewport?.height || innerHeight}px`);
  };
  const closeMenu = () => {
    mainNav.classList.remove('is-open');
    menuButton.setAttribute('aria-expanded', 'false');
    menuButton.setAttribute('aria-label', 'Abrir menu');
  };
  menuButton.addEventListener('click', () => {
    const open = menuButton.getAttribute('aria-expanded') !== 'true';
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
    mainNav.classList.toggle('is-open', open);
    if (open) measureMenu();
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && mainNav.classList.contains('is-open')) { closeMenu(); menuButton.focus(); }
  });
  document.addEventListener('click', event => {
    if (!event.target.closest('.site-header')) closeMenu();
  });
  mainNav.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
  mainNav.addEventListener('focusout', event => {
    if (!mainNav.contains(event.relatedTarget) && event.relatedTarget !== menuButton) closeMenu();
  });
  window.matchMedia('(min-width: 1001px)').addEventListener('change', closeMenu);
  window.addEventListener('resize', measureMenu, {passive:true});
  window.addEventListener('scroll', measureMenu, {passive:true});
  window.visualViewport?.addEventListener('resize', measureMenu, {passive:true});
}

const directory = document.querySelector('[data-directory]');
if (directory) {
  const search = document.getElementById('specialty-search');
  const cards = [...directory.querySelectorAll('.filter-card')];
  const chips = [...directory.querySelectorAll('[data-filter]')];
  const count = document.getElementById('result-count');
  const empty = document.getElementById('no-results');
  const clear = directory.querySelector('.clear-search');
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
  const searchableCards = cards.map(card => ({ card, text: normalize(card.dataset.search), contact: card.querySelector('[data-consultant-contact]'), contactAreas: JSON.parse(card.dataset.contactAreas || '{}') }));
  let selected = 'todos';
  const filter = () => {
    const terms = normalize(search.value).split(/\s+/).filter(Boolean);
    let visible = 0;
    searchableCards.forEach(({card, text, contact, contactAreas}) => {
      card.hidden = !(terms.every(term => text.includes(term)) && (selected === 'todos' || card.dataset.group.split(' ').includes(selected)));
      if (contact) {
        const url = new URL(contact.href);
        url.searchParams.set('area', contactAreas[selected] || contact.dataset.defaultArea);
        contact.setAttribute('href', url.pathname + url.search);
      }
      if (!card.hidden) visible++;
    });
    chips.forEach(chip => chip.setAttribute('aria-pressed', String(chip.dataset.filter === selected)));
    count.textContent = `${visible} ${visible === 1 ? directory.dataset.labelOne || 'especialidade' : directory.dataset.labelMany || 'especialidades'}`;
    empty.hidden = visible > 0;
    clear.hidden = !search.value;
  };
  const readUrl = () => {
    const params = new URLSearchParams(location.search);
    selected = chips.some(chip => chip.dataset.filter === params.get('area')) ? params.get('area') : 'todos';
    search.value = (params.get('q') || '').slice(0, 120);
    filter();
  };
  const writeUrl = (push = false) => {
    const url = new URL(location.href);
    if (selected === 'todos') url.searchParams.delete('area');
    else url.searchParams.set('area', selected);
    if (search.value.trim()) url.searchParams.set('q', search.value.trim());
    else url.searchParams.delete('q');
    if (url.href !== location.href) history[push ? 'pushState' : 'replaceState'](null, '', url);
  };
  search.addEventListener('input', () => { filter(); writeUrl(); });
  chips.forEach(chip => chip.addEventListener('click', () => { selected = chip.dataset.filter; filter(); writeUrl(true); }));
  clear.addEventListener('click', () => { search.value = ''; filter(); writeUrl(); search.focus(); });
  document.getElementById('reset-filters').addEventListener('click', () => {
    search.value = ''; selected = 'todos'; filter(); writeUrl(true); search.focus();
  });
  window.addEventListener('popstate', readUrl);
  readUrl();
}

document.querySelectorAll('.contact-form').forEach(form => {
  const area = form.elements.namedItem('area');
  const requested = new URLSearchParams(location.search).get('area');
  if ([...area.options].some(option => option.value === requested)) area.value = requested;
  const consultant = form.elements.namedItem('consultant');
  const requestedConsultant = new URLSearchParams(location.search).get('consultor');
  if (consultant) {
    if ([...consultant.options].some(option => option.value === requestedConsultant)) consultant.value = requestedConsultant;
    const suggestArea = (replace = false) => {
      if (consultant.value && (!area.value || replace)) {
        area.value = consultant.selectedOptions[0].dataset.area;
        area.dispatchEvent(new Event('change', {bubbles: true}));
      }
    };
    suggestArea();
    consultant.addEventListener('change', () => suggestArea(true));
  }
  const preview = form.querySelector('.message-preview');
  const body = preview.querySelector('.message-body');
  const emailLink = preview.querySelector('.message-email');
  const whatsappLink = preview.querySelector('.message-whatsapp');
  const copyButton = preview.querySelector('.copy-message');
  const copyStatus = preview.querySelector('.copy-status');
  const summary = form.querySelector('.form-error-summary');
  const messageField = form.elements.namedItem('message');
  const characterCount = form.querySelector('.character-count');
  const fields = [...form.querySelectorAll('input, select, textarea')];
  let attempted = false;

  const validate = field => {
    let error = '';
    const value = field.type === 'checkbox' ? field.checked : field.value.trim();
    if (field.required && !value) {
      error = field.type === 'checkbox' ? 'Leia o aviso e marque a opção para continuar.'
        : field.tagName === 'SELECT' ? 'Escolha uma área de interesse.' : 'Preencha este campo.';
    } else if (field.type === 'email' && field.validity.typeMismatch) {
      error = 'Informe um e-mail válido, como nome@empresa.com.br.';
    } else if (field.minLength > 0 && value.length < field.minLength) {
      error = `Use pelo menos ${field.minLength} caracteres, sem contar espaços nas extremidades.`;
    }
    const errorElement = document.getElementById(`${field.id}-error`);
    errorElement.textContent = error;
    errorElement.hidden = !error;
    if (error) field.setAttribute('aria-invalid', 'true');
    else field.removeAttribute('aria-invalid');
    return !error;
  };
  const updateSummary = () => {
    const invalid = fields.filter(field => field.getAttribute('aria-invalid') === 'true');
    summary.hidden = invalid.length === 0;
    summary.textContent = invalid.length ? `Revise ${invalid.length === 1 ? 'o campo indicado' : 'os campos indicados'} antes de continuar.` : '';
    return invalid;
  };
  const invalidatePreview = () => {
    preview.hidden = true; body.textContent = ''; copyStatus.textContent = '';
    emailLink.href = `mailto:${form.dataset.email}`;
    whatsappLink.href = `https://wa.me/${form.dataset.phone}`;
  };
  fields.forEach(field => {
    field.addEventListener('blur', () => {
      if (field.type !== 'checkbox' && field.tagName !== 'SELECT') field.value = field.value.trim();
      if (attempted) { validate(field); updateSummary(); }
      characterCount.textContent = `${messageField.value.length.toLocaleString('pt-BR')} / 2.000`;
    });
    const onChange = () => {
      invalidatePreview();
      characterCount.textContent = `${messageField.value.length.toLocaleString('pt-BR')} / 2.000`;
      if (attempted) { validate(field); updateSummary(); }
    };
    field.addEventListener('input', onChange);
    field.addEventListener('change', onChange);
  });
  form.addEventListener('submit', event => {
    event.preventDefault(); attempted = true;
    fields.forEach(field => {
      if (field.type !== 'checkbox' && field.tagName !== 'SELECT') field.value = field.value.trim();
      validate(field);
    });
    const invalid = updateSummary();
    if (invalid.length) { invalidatePreview(); invalid[0].focus(); return; }
    const values = new FormData(form);
    const hub = form.dataset.kind === 'hub';
    const specialty = area.selectedOptions[0].textContent;
    const subject = hub ? `Interesse no Expert Hub — ${specialty}` : `Demanda técnica — ${specialty}`;
    const message = [
      'Olá, equipe Green Rock!', '',
      hub ? 'Quero manifestar meu interesse em colaborar com o Expert Hub.' : 'Gostaria de conversar sobre uma demanda técnica.', '',
      `Nome: ${values.get('name')}`, `E-mail: ${values.get('email')}`,
      `${hub ? 'Formação / vínculo' : 'Empresa / instituição'}: ${values.get('organization') || 'Não informado'}`,
      `Cidade / UF: ${values.get('location')}`, `Especialidade: ${specialty}`,
      ...(consultant?.value ? [`Profissional de interesse: ${consultant.selectedOptions[0].textContent}`] : []), '',
      String(values.get('message')), '', 'Li o aviso de privacidade do site e escolhi encaminhar estas informações para contato.'
    ].join('\n');
    body.textContent = message;
    emailLink.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(message)}`;
    whatsappLink.href = `https://wa.me/${form.dataset.phone}?text=${encodeURIComponent(message)}`;
    preview.hidden = false;
    preview.focus({ preventScroll: true });
    preview.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'nearest' });
  });
  copyButton.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(body.textContent);
      copyStatus.textContent = 'Mensagem copiada. Cole no canal escolhido e confirme o envio.';
    } catch {
      const range = document.createRange(); range.selectNodeContents(body);
      const selection = window.getSelection(); selection.removeAllRanges(); selection.addRange(range);
      copyStatus.textContent = 'A cópia automática não está disponível. O texto foi selecionado: copie pelo menu do navegador ou com Ctrl+C (Command+C no Mac).';
    }
  });
  form.noValidate = true;
  form.hidden = false;
});

document.querySelectorAll('.consultant-portrait img').forEach(img => {
  const fallback = () => { img.hidden = true; };
  img.addEventListener('error', fallback, {once: true});
  if (img.complete && !img.naturalWidth) fallback();
});
document.documentElement.classList.add('js');
