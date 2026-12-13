(() => {
  'use strict';
  const data = window.PORTFOLIO;
  const byId = id => document.getElementById(id);
  const escapeHTML = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const safeURL = value => /^https:\/\//i.test(value || '') ? value : '';
  const projects = data.projects || [];
  const graduate = projects.filter(p => p.level === 'graduate' && p.featured !== false);
  const undergraduate = projects.filter(p => p.level === 'undergraduate' && p.featured !== false);

  function iconArrow() { return `<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M12 5l7 7-7 7"/></svg>`; }
  function card(p, assetPrefix = '') {
    const projectLink = `${assetPrefix}project.html?slug=${encodeURIComponent(p.slug)}`;
    const imagePath = String(p.image || '').trim();
    const image = imagePath ? `<div class="project-art"><img src="${assetPrefix}${escapeHTML(imagePath)}" alt="${escapeHTML(p.imageAlt || '')}" loading="lazy"></div>` : '';
    return `<article class="project-card">
      <a class="card-main-link" href="${projectLink}" aria-label="Read ${escapeHTML(p.title)} project details">
        ${image}
        <div class="project-card-body">
          <div class="project-meta"><span>${escapeHTML(p.category)}</span><span class="meta-divider"></span><span>${escapeHTML(p.year)}</span></div>
          <div class="card-title-row"><h3>${escapeHTML(p.title)}</h3><span class="round-arrow" aria-hidden="true">${iconArrow()}</span></div>
          <p>${escapeHTML(p.summary)}</p>
          <div class="tags">${(p.technologies || []).slice(0,4).map(t => `<span class="tag">${escapeHTML(t)}</span>`).join('')}</div>
        </div>
      </a>
    </article>`;
  }
  function setText(id, text) { const el = byId(id); if(el) el.textContent = text; }
  function linkMarkup(href, label, icon=false) { return `<a href="${escapeHTML(href)}" target="_blank" rel="noopener noreferrer" class="contact-link">${escapeHTML(label)} <span aria-hidden="true">↗</span></a>`; }

  function initShared() {
    document.querySelectorAll('[data-current-year]').forEach(el => el.textContent = new Date().getFullYear());
    const nav = document.querySelector('.site-nav');
    if (nav) window.addEventListener('scroll', () => nav.classList.toggle('is-scrolled', window.scrollY > 8), {passive:true});
    const active = document.body.dataset.page;
    document.querySelectorAll('.nav-link').forEach(a => {
      if (a.dataset.link === active || (active === 'project' && a.dataset.link === 'graduate')) a.setAttribute('aria-current','page');
    });
    document.querySelectorAll('[data-mobile-nav-toggle]').forEach(btn => btn.addEventListener('click', () => {
      const menu = byId('nav-menu');
      const opened = menu.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', String(opened));
      btn.setAttribute('aria-label', opened ? 'Close navigation' : 'Open navigation');
    }));
    const contactLinks = [
      safeURL(data.linkedin) && linkMarkup(data.linkedin, 'LinkedIn'),
      safeURL(data.github) && linkMarkup(data.github, 'GitHub'),
      /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(data.email || '') && `<a class="contact-link" href="mailto:${encodeURIComponent(data.email)}">Email <span aria-hidden="true">↗</span></a>`
    ].filter(Boolean);
    document.querySelectorAll('[data-contact-links]').forEach(el => {
      el.innerHTML = contactLinks.length ? contactLinks.join('') : `<span class="contact-unconfigured">Contact links can be enabled once profiles are confirmed.</span>`;
    });
  }

  function initHome() {
    setText('hero-bio', data.shortBio);
    const track = byId('graduate-track');
    if (!track) return;
    track.innerHTML = graduate.map(p => card(p)).join('') || `<div class="empty-state"><p>Graduate project summaries will appear here.</p></div>`;
    track.classList.toggle('small-collection', graduate.length <= 2);
    const prev = byId('project-prev');
    const next = byId('project-next');
    const current = byId('project-current');
    const total = byId('project-total');
    const format = n => String(n).padStart(2,'0');
    total.textContent = format(graduate.length);
    const update = () => {
      const cardEl = track.querySelector('.project-card');
      if (!cardEl) {prev.disabled = next.disabled = true; return;}
      const step = cardEl.getBoundingClientRect().width + parseFloat(getComputedStyle(track).gap || 0);
      const max = Math.max(0, track.scrollWidth - track.clientWidth);
      const position = Math.min(graduate.length, Math.round(track.scrollLeft / step) + 1);
      current.textContent = format(position);
      prev.disabled = track.scrollLeft <= 2;
      next.disabled = track.scrollLeft >= max - 2;
    };
    function move(dir) {
      const el = track.querySelector('.project-card'); if (!el) return;
      const step = el.getBoundingClientRect().width + parseFloat(getComputedStyle(track).gap || 0);
      const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      track.scrollBy({left: dir * step, behavior: reduce ? 'instant' : 'smooth'});
    }
    prev.addEventListener('click', () => move(-1));
    next.addEventListener('click', () => move(1));
    track.addEventListener('scroll', update, {passive:true});
    window.addEventListener('resize', update);
    update();
    // Optional horizontal wheel scrolling; conventional page scrolling remains available.
    track.addEventListener('wheel', e => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return; }, {passive:true});
  }

  function initListing(level) {
    const list = byId('project-grid'); if (!list) return;
    const entries = level === 'graduate' ? graduate : undergraduate;
    list.innerHTML = entries.map(p => card(p)).join('');
    setText('project-count', String(entries.length).padStart(2,'0') + (entries.length === 1 ? ' project' : ' projects'));
    const empty = byId('projects-empty'); if (empty) empty.hidden = !!entries.length;
  }

  function initProject() {
    const slug = new URLSearchParams(window.location.search).get('slug');
    const p = projects.find(x => x.slug === slug && x.featured !== false);
    const content = byId('detail-content');
    if (!p) {
      document.title = 'Project not found | Aleksander Kiudorf';
      content.innerHTML = `<div class="empty-detail"><p class="eyebrow">PROJECT NOT FOUND</p><h1>This project isn't available.</h1><p>It may have moved or it may not yet be published.</p><a class="text-link" href="graduate.html">Browse graduate projects ${iconArrow()}</a></div>`;
      return;
    }
    document.title = `${p.title} | ${data.name}`;
    const description = document.querySelector('meta[name="description"]');
    if(description) description.content = p.summary;
    const repositoryURL = safeURL(p.repository);
    const notebookURL = safeURL(p.notebook);
    const demoURL = safeURL(p.demo);
    const repo = repositoryURL ? `<a class="button button-primary" href="${escapeHTML(repositoryURL)}" target="_blank" rel="noopener noreferrer">View source on GitHub <span aria-hidden="true">↗</span></a>` : '';
    const notebook = notebookURL ? `<a class="button button-secondary" href="${escapeHTML(notebookURL)}" target="_blank" rel="noopener noreferrer">View code &amp; outputs <span aria-hidden="true">↗</span></a>` : '';
    const demo = demoURL ? `<a class="button button-secondary" href="${escapeHTML(demoURL)}" target="_blank" rel="noopener noreferrer">Open live demo <span aria-hidden="true">↗</span></a>` : '';
    const projectLinks = [repo, notebook, demo].filter(Boolean).join('');
    const projectLinkStatus = projectLinks ? 'Public code, results, and project links are available below.' : 'Project links not yet published';
    const imagePath = String(p.image || '').trim();
    const heroImage = imagePath ? `<div class="detail-hero-image"><img src="${escapeHTML(imagePath)}" alt="${escapeHTML(p.imageAlt || '')}"></div>` : '';
    const detailLayoutStyle = imagePath ? '' : ' style="margin-top:46px"';
    const back = p.level === 'undergraduate' ? 'undergraduate.html' : 'graduate.html';
    const backLabel = p.level === 'undergraduate' ? 'Undergraduate projects' : 'Graduate projects';
    content.innerHTML = `
      <div class="detail-heading"><a href="${back}" class="back-link">← Back to ${backLabel}</a><div class="eyebrow">${escapeHTML(p.category)} <span class="eyebrow-divider">/</span> ${escapeHTML(p.year)}</div>
      <h1>${escapeHTML(p.title)}<span class="heading-period">.</span></h1><p class="detail-lede">${escapeHTML(p.summary)}</p>
      <div class="tags detail-tags">${(p.technologies || []).map(t=>`<span class="tag">${escapeHTML(t)}</span>`).join('')}</div></div>
      ${heroImage}
      <div class="detail-layout"${detailLayoutStyle}><div class="detail-main">
        <section><div class="section-number">01 / The question</div><h2>${escapeHTML(p.question)}</h2><p>${escapeHTML(p.overview)}</p></section>
        <section><div class="section-number">02 / Methodology</div><h2>Approach and methods</h2><ul class="method-list">${(p.methods||[]).map(m=>`<li>${escapeHTML(m)}</li>`).join('')}</ul></section>
        <section><div class="section-number">03 / Reflection</div><h2>What I took away</h2><p>${escapeHTML(p.takeaway)}</p></section>
      </div><aside class="detail-aside"><div class="aside-panel"><span class="aside-label">Project context</span><p>${escapeHTML(p.course)}</p><div class="aside-separator"></div><span class="aside-label">Year</span><p>${escapeHTML(p.year)}</p><div class="aside-separator"></div><span class="aside-label">Project links</span><p>${projectLinkStatus}</p>${projectLinks}<div class="aside-note">${escapeHTML(p.note || '')}</div></div></aside></div>
      <div class="detail-end"><span>Next up</span><a class="text-link" href="${back}">Explore more work ${iconArrow()}</a></div>`;
  }

  initShared();
  const page = document.body.dataset.page;
  if(page==='home') initHome();
  if(page==='graduate') initListing('graduate');
  if(page==='undergraduate') initListing('undergraduate');
  if(page==='project') initProject();
})();
