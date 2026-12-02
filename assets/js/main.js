/* Quwwat Group — site behaviour (no libraries).
   Header (solid on scroll, hides while scrolling down, mobile menu, Projects menu), the home page
   hero slider, headline word animation, reveal on scroll, count-up figures, the project gallery
   slider and the enquiry form. Everything works without motion when the visitor asks for less. */
(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const DESKTOP = matchMedia('(min-width: 1081px)');
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

  // ---------------------------------------------------------------- headline words
  // Wraps every word of an element in <span class="w"><span>…</span></span> so CSS can raise the words
  // one by one. Accent words keep their <em>; the text a screen reader hears does not change.
  function splitWords(el) {
    let i = 0;
    const out = [];
    const word = (content) => {
      const outer = document.createElement('span');
      const inner = document.createElement('span');
      outer.className = 'w';
      inner.style.setProperty('--i', i++);
      inner.append(content);
      outer.append(inner);
      return outer;
    };
    const walk = (node, wrapper) => {
      if (node.nodeType === Node.TEXT_NODE) {
        for (const part of node.textContent.split(/(\s+)/)) {
          if (!part) continue;
          if (/^\s+$/.test(part)) { out.push(document.createTextNode(' ')); continue; }
          let content = document.createTextNode(part);
          if (wrapper) { const copy = wrapper.cloneNode(false); copy.append(content); content = copy; }
          out.push(word(content));
        }
      } else if (node.nodeName === 'BR') {
        out.push(node.cloneNode());
      } else if (node.nodeType === Node.ELEMENT_NODE) {
        node.childNodes.forEach((child) => walk(child, node));
      }
    };
    [...el.childNodes].forEach((n) => walk(n, null));
    el.replaceChildren(...out);
  }
  $$('[data-split]').forEach(splitWords);

  // ---------------------------------------------------------------- header
  const header = $('[data-header]');
  const menuBtn = header && $('.menu-toggle', header);
  const nav = header && $('.nav', header);
  const subItems = header ? $$('.nav__item--menu', header) : [];
  $$('.nav__list > li', header || document).forEach((li, i) => li.style.setProperty('--i', i));

  function setSub(item, open) {
    item.classList.toggle('is-open', open);
    $('.nav__sub-toggle', item)?.setAttribute('aria-expanded', String(open));
  }
  const closeSubs = () => subItems.forEach((item) => setSub(item, false));

  function setMenu(open) {
    if (!header) return;
    header.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
    if (open) {
      subItems.forEach((item) => setSub(item, true)); // on a phone, show the project links straight away
      header.classList.remove('is-hidden');
      requestAnimationFrame(() => $('a[href]', nav)?.focus({ preventScroll: true }));
    }
  }

  if (header) {
    menuBtn.addEventListener('click', () => setMenu(!header.classList.contains('menu-open')));
    nav.addEventListener('click', (e) => { if (e.target.closest('a[href]') && header.classList.contains('menu-open')) setMenu(false); });
    DESKTOP.addEventListener('change', () => { setMenu(false); closeSubs(); });
    subItems.forEach((item) => {
      $('.nav__sub-toggle', item).addEventListener('click', (e) => {
        e.stopPropagation();
        const open = !item.classList.contains('is-open');
        if (DESKTOP.matches) closeSubs();
        setSub(item, open);
      });
      item.addEventListener('focusout', (e) => { if (DESKTOP.matches && !item.contains(e.relatedTarget)) setSub(item, false); });
    });
    document.addEventListener('click', (e) => { if (DESKTOP.matches && !e.target.closest('.nav__item--menu')) closeSubs(); });
    addEventListener('keydown', (e) => {
      if (e.key !== 'Escape') return;
      if (header.classList.contains('menu-open')) { setMenu(false); menuBtn.focus(); }
      const open = subItems.find((item) => item.classList.contains('is-open'));
      if (open && DESKTOP.matches) { setSub(open, false); $('.nav__sub-toggle', open).focus(); }
    });
    // keep keyboard focus inside the full-screen menu while it is open
    header.addEventListener('keydown', (e) => {
      if (e.key !== 'Tab' || !header.classList.contains('menu-open')) return;
      const items = $$('a[href], button', header).filter((el) => el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden');
      const first = items[0], last = items[items.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }

  // ---------------------------------------------------------------- scroll: header state, back-to-top, parallax
  const toTop = Object.assign(document.createElement('button'), {
    className: 'to-top', type: 'button',
    innerHTML: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>',
  });
  toTop.setAttribute('aria-label', 'Back to top');
  toTop.addEventListener('click', () => scrollTo({ top: 0, behavior: calm.matches ? 'auto' : 'smooth' }));
  document.body.append(toTop);

  const heroBox = $('.hero');
  const bannerLayer = $('.page-hero__media');
  let lastY = scrollY, ticking = false;
  function onFrame() {
    ticking = false;
    const y = Math.max(0, scrollY);
    const dy = y - lastY;
    lastY = y;
    if (header) {
      header.classList.toggle('is-solid', y > 40);
      const busy = header.classList.contains('menu-open') || subItems.some((i) => i.classList.contains('is-open')) || header.contains(document.activeElement);
      if (dy > 3 && y > 360 && !busy) header.classList.add('is-hidden');
      else if (dy < -3 || y <= 360) header.classList.remove('is-hidden');
    }
    toTop.classList.toggle('is-shown', y > innerHeight * 1.1);
    if (!calm.matches && y < innerHeight * 1.2) {
      const px = (y * 0.28).toFixed(1);
      // only the pictures drift; the slide text scrolls normally so it stays level with the slide tabs
      if (heroBox) heroBox.style.setProperty('--parallax', `${px}px`);
      if (bannerLayer) bannerLayer.style.transform = `translate3d(0, ${px}px, 0)`;
    }
  }
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onFrame); } }, { passive: true });
  onFrame();

  // ---------------------------------------------------------------- reveal on scroll, steps, count-up
  function countUp(el) {
    const target = Number(el.dataset.count);
    const pad = Number(el.dataset.pad || 0);
    const show = (v) => { el.textContent = String(v).padStart(pad, '0'); };
    if (calm.matches) return show(target);
    const start = performance.now(), dur = 1600;
    const tick = (now) => {
      const t = Math.min(1, (now - start) / dur);
      show(Math.round(target * (1 - Math.pow(1 - t, 3))));
      if (t < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }
  $$('.steps').forEach((list) => $$('.step__num', list).forEach((n, i) => n.style.setProperty('--i', i)));
  const revealables = $$('.reveal, .reveal-img, .steps, [data-count]');
  const reveal = (el) => { el.classList.add('is-in'); if (el.dataset.count) countUp(el); };
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      for (const entry of entries) if (entry.isIntersecting) { reveal(entry.target); io.unobserve(entry.target); }
    }, { rootMargin: '0px 0px -8% 0px' });
    revealables.forEach((el) => io.observe(el));
  } else {
    revealables.forEach(reveal);
  }

  // ---------------------------------------------------------------- home hero slider
  const hero = $('[data-slider]');
  if (hero) {
    const slides = $$('.slide', hero);
    const dots = $$('.hero__dot', hero);
    const stage = $('.hero__slides', hero);
    const playBtn = $('[data-play]', hero);
    const DURATION = 7000;
    let index = 0, lockUntil = 0, stopped = calm.matches;
    const pauses = new Set();

    hero.style.setProperty('--dur', `${DURATION}ms`);
    hero.style.setProperty('--n', String(slides.length));
    slides.forEach((s) => $$('.slide__title', s).forEach(splitWords));
    hero.classList.add('is-first'); // the opening slide fades up without the wipe

    const syncPause = () => {
      hero.classList.toggle('is-paused', stopped || pauses.size > 0);
      hero.classList.toggle('is-stopped', stopped);
      playBtn.setAttribute('aria-label', stopped ? 'Play the slideshow' : 'Pause the slideshow');
      stage.setAttribute('aria-live', stopped ? 'polite' : 'off');
    };
    const pause = (why, on) => { on ? pauses.add(why) : pauses.delete(why); syncPause(); };

    const warm = (slide) => {
      const img = slide && $('img', slide);
      if (img && img.loading === 'lazy') img.loading = 'eager';
      img?.decode?.().catch(() => {});
    };

    function go(n, dir) {
      const now = performance.now();
      if (now < lockUntil) return;
      n = (n + slides.length) % slides.length;
      if (n === index) return;
      lockUntil = now + (calm.matches ? 0 : 950);
      hero.classList.remove('is-first');
      hero.dataset.dir = dir || (n > index ? 'next' : 'prev');
      const from = slides[index], to = slides[n];
      slides.forEach((s) => { if (s !== from) s.classList.remove('is-leaving'); });
      from.classList.remove('is-active');
      from.classList.add('is-leaving');
      from.setAttribute('aria-hidden', 'true');
      from.inert = true;
      clearTimeout(from._leave);
      from._leave = setTimeout(() => from.classList.remove('is-leaving'), 1400);
      to.classList.remove('is-leaving');
      to.classList.add('is-active');
      to.removeAttribute('aria-hidden');
      to.inert = false;
      dots.forEach((d, i) => {
        d.setAttribute('aria-current', i === n ? 'true' : 'false');
        d.classList.toggle('is-done', i < n);
      });
      index = n;
      warm(slides[(n + 1) % slides.length]);
    }
    const next = () => go(index + 1, 'next');
    const prev = () => go(index - 1, 'prev');

    slides.forEach((s, i) => { if (i) { s.setAttribute('aria-hidden', 'true'); s.inert = true; } });
    dots.forEach((d, i) => {
      d.addEventListener('click', () => go(i));
      $('.hero__dot-bar i', d).addEventListener('animationend', (e) => {
        if (e.animationName === 'progress' && d.getAttribute('aria-current') === 'true' && !stopped) next();
      });
    });
    $('[data-next]', hero).addEventListener('click', next);
    $('[data-prev]', hero).addEventListener('click', prev);
    playBtn.addEventListener('click', () => { stopped = !stopped; syncPause(); });

    hero.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); next(); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); prev(); }
    });
    // stop the clock while someone is using the controls with the keyboard, or pointing at them
    hero.addEventListener('focusin', (e) => { if (e.target.matches(':focus-visible')) pause('focus', true); });
    hero.addEventListener('focusout', (e) => { if (!hero.contains(e.relatedTarget)) pause('focus', false); });
    const bar = $('.hero__bar', hero);
    bar.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') pause('hover', true); });
    bar.addEventListener('pointerleave', () => pause('hover', false));
    document.addEventListener('visibilitychange', () => pause('hidden', document.hidden));
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(([entry]) => pause('offscreen', entry.intersectionRatio < 0.35), { threshold: [0, 0.35, 1] }).observe(hero);
    }

    // swipe on touch screens
    let sx = 0, sy = 0, tracking = false;
    stage.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse') { sx = e.clientX; sy = e.clientY; tracking = true; } });
    stage.addEventListener('pointercancel', () => { tracking = false; });
    stage.addEventListener('pointerup', (e) => {
      if (!tracking) return;
      tracking = false;
      const dx = e.clientX - sx, dy = e.clientY - sy;
      if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.3) (dx < 0 ? next : prev)();
    });

    syncPause();
    // once the page has loaded, fetch and decode every slide picture so no wipe ever reveals an empty frame
    addEventListener('load', () => {
      warm(slides[1]);
      (window.requestIdleCallback || setTimeout)(() => slides.forEach(warm), { timeout: 2000 });
    }, { once: true });
  }

  // ---------------------------------------------------------------- gallery slider (project pages)
  $$('[data-gallery]').forEach((root) => {
    const track = $('.gallery__track', root);
    const items = $$('.gallery__item', track);
    const prevBtn = $('[data-gprev]', root), nextBtn = $('[data-gnext]', root);
    const bar = $('.gallery__progress i', root);
    const count = $('.gallery__count b', root);
    let current = -1;
    const padLeft = () => parseFloat(getComputedStyle(track).scrollPaddingLeft) || 0;
    const startOf = (item) => item.offsetLeft - padLeft();
    const goTo = (i) => {
      i = Math.max(0, Math.min(items.length - 1, i));
      track.scrollTo({ left: startOf(items[i]), behavior: calm.matches ? 'auto' : 'smooth' });
    };
    const update = () => {
      const x = track.scrollLeft;
      const max = track.scrollWidth - track.clientWidth;
      let best = 0;
      items.forEach((item, i) => { if (Math.abs(startOf(item) - x) < Math.abs(startOf(items[best]) - x)) best = i; });
      if (x >= max - 4) best = items.length - 1; // at the far end the last picture counts as the current one
      if (best !== current) {
        current = best;
        items.forEach((item, i) => item.classList.toggle('is-current', i === best));
        if (count) count.textContent = String(best + 1).padStart(2, '0');
      }
      bar?.style.setProperty('--p', String((best + 1) / items.length));
      prevBtn.disabled = x <= 4;
      nextBtn.disabled = x >= max - 4;
    };
    let raf = 0;
    track.addEventListener('scroll', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(update); }, { passive: true });
    addEventListener('resize', update, { passive: true });
    prevBtn.addEventListener('click', () => goTo(current - 1));
    nextBtn.addEventListener('click', () => goTo(current + 1));
    track.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); goTo(current + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); goTo(current - 1); }
    });
    // drag with the mouse (touch screens already swipe natively)
    let down = null;
    track.addEventListener('pointerdown', (e) => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      down = { x: e.clientX, left: track.scrollLeft, from: current, moved: false };
    });
    addEventListener('pointermove', (e) => {
      if (!down) return;
      const dx = e.clientX - down.x;
      if (!down.moved && Math.abs(dx) > 6) { down.moved = true; track.classList.add('is-dragging'); }
      if (down.moved) track.scrollLeft = down.left - dx;
    });
    addEventListener('pointerup', (e) => {
      if (!down) return;
      const { moved, from, x } = down;
      down = null;
      if (!moved) return;
      const dx = e.clientX - x;
      goTo(Math.abs(dx) > 60 ? from + (dx < 0 ? 1 : -1) : from); // a short drag springs back
      setTimeout(() => track.classList.remove('is-dragging'), 500); // snapping resumes once the glide has landed
    });
    update();
  });

  // ---------------------------------------------------------------- enquiry form
  // There is no server behind this site yet: the form opens the visitor's email app with the enquiry filled in.
  // PLACEHOLDER address (".example" never delivers) — replace it with the real inbox before launch.
  const ENQUIRY_EMAIL = 'info@quwwatgroup.example';
  const form = $('[data-enquiry]');
  if (form) {
    const status = $('.form__status', form);
    const interest = form.elements.interest;
    const wanted = new URLSearchParams(location.search).get('interest');
    if (wanted && [...interest.options].some((o) => o.value === wanted)) interest.value = wanted;

    const rules = {
      name: (v) => (v.trim().length >= 2 ? '' : 'Please enter your name.'),
      email: (v) => (/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) ? '' : 'Please enter a valid email address.'),
      phone: (v) => (!v.trim() || /^[+()\d\s-]{7,20}$/.test(v.trim()) ? '' : 'Please enter a phone number (digits, spaces, + or -).'),
      interest: (v) => (v ? '' : 'Please choose what your enquiry is about.'),
    };
    const fields = $$('input, select, textarea', form).filter((el) => rules[el.name]);
    const check = (el) => {
      const msg = rules[el.name](el.value);
      const field = el.closest('.field');
      field.classList.toggle('is-invalid', !!msg);
      $('.field__error', field).textContent = msg;
      el.setAttribute('aria-invalid', String(!!msg));
      return !msg;
    };
    fields.forEach((el) => {
      el.addEventListener('blur', () => { if (el.value) check(el); });
      el.addEventListener('input', () => { if (el.closest('.field').classList.contains('is-invalid')) check(el); });
      el.addEventListener('change', () => { if (el.tagName === 'SELECT') check(el); });
    });
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const bad = fields.filter((el) => !check(el));
      if (bad.length) { bad[0].focus(); status.hidden = true; return; }
      const d = Object.fromEntries(new FormData(form));
      const topic = interest.options[interest.selectedIndex].text;
      const body = [`Name: ${d.name}`, `Email: ${d.email}`, `Phone: ${d.phone || '—'}`, `Enquiry about: ${topic}`, '', d.message || ''].join('\n');
      location.href = `mailto:${ENQUIRY_EMAIL}?subject=${encodeURIComponent(`${topic} — enquiry from the website`)}&body=${encodeURIComponent(body)}`;
      status.textContent = 'Thank you. Your email app should open with your message ready to send. If nothing opens, please use the contact details on this page.';
      status.hidden = false;
    });
  }

  // ---------------------------------------------------------------- footer year
  $$('[data-year]').forEach((el) => { el.textContent = String(new Date().getFullYear()); });
})();
