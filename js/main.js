/* Cyrus Steakhouse & Bar — vanilla JS, no dependencies */

// Contact form: paste your form service URL (Formspree, Getform, Netlify, your own API...).
// Leave empty to run the form in demo mode (validates, shows success, sends nothing).
/* Forms post to the serverless function in /api/submit (email + Google Sheet — see README / SETUP.md).
   On a plain static host (no /api) it falls back to demo mode so the thank-you flow can still be previewed. */
const FORM_ENDPOINT = '/api/submit';

(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* loader */
  const done = () => document.body.classList.add('loaded');
  addEventListener('load', () => setTimeout(done, 350));
  setTimeout(done, 2500);
  const yr = $('#year'); if (yr) yr.textContent = new Date().getFullYear();

  /* nav + progress + back to top + parallax (single rAF scroll handler) */
  const nav = $('#nav'), bar = $('.progress'), top = $('#toTop');
  const par = $$('[data-speed]');
  let ticking = false;
  const onScroll = () => {
    const y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
    nav.classList.toggle('stuck', y > 60);
    bar.style.width = (h > 0 ? y / h * 100 : 0) + '%';
    top.classList.toggle('show', y > 700);
    if (!reduce) par.forEach(el => {
      const r = el.parentElement.getBoundingClientRect();
      if (r.bottom < -200 || r.top > innerHeight + 200) return;
      const sp = parseFloat(el.dataset.speed);
      const o = (r.top + r.height / 2 - innerHeight / 2) * sp;
      el.style.transform = `translate3d(0,${(-o).toFixed(1)}px,0)`;
    });
    ticking = false;
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();
  top.addEventListener('click', e => { e.preventDefault(); scrollTo({ top: 0, behavior: 'smooth' }); });

  /* mobile menu */
  const burger = $('#burger'), menu = $('#menu');
  const setMenu = open => {
    menu.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
  $$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  /* reveal on scroll (staggered inside lists) */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target;
    const d = el.dataset.delay || (el.classList.contains('mi') ? (($$('.mi', el.parentElement).indexOf(el) % 8) * 60) : 0);
    setTimeout(() => el.classList.add('in'), d);
    io.unobserve(el);
  }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal,.reveal-img').forEach(el => io.observe(el));

  /* FAQ accordion (one open at a time) */
  $$('.faq-q').forEach(q => q.addEventListener('click', () => {
    const open = q.getAttribute('aria-expanded') === 'true';
    $$('.faq-q').forEach(x => x.setAttribute('aria-expanded', 'false'));
    q.setAttribute('aria-expanded', String(!open));
  }));
  const fq = $('.faq-q'); if (fq) fq.setAttribute('aria-expanded', 'true');

  /* open-now badge (Tulsa time) */
  const on = $('#openNow');
  if (on) {
    const h = +new Intl.DateTimeFormat('en-US', { hour: 'numeric', hour12: false, timeZone: 'America/Chicago' }).format(new Date()) % 24;
    const open = h >= 17 && h < 22, bar = h >= 17 && h < 23;
    on.hidden = false; on.classList.toggle('on', bar);
    on.textContent = open ? 'Open now · Kitchen until 10p' : bar ? 'Bar open until 11p' : 'Opens today at 5p';
  }

  /* 3D tilt on gallery tiles (desktop only) */
  if (!reduce && matchMedia('(hover:hover)').matches) $$('.tilt').forEach(el => {
    el.addEventListener('mousemove', e => {
      const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      el.style.transform = `perspective(900px) rotateY(${x * 7}deg) rotateX(${-y * 7}deg) scale(1.02)`;
    });
    el.addEventListener('mouseleave', () => el.style.transform = '');
  });

  /* home menu tabs */
  const tabs = $$('.tab');
  tabs.forEach(t => t.addEventListener('click', () => {
    const k = t.dataset.tab;
    tabs.forEach(x => { x.classList.toggle('is-active', x === t); x.setAttribute('aria-selected', x === t); });
    $$('.panel').forEach(p => p.classList.toggle('is-active', p.id === 'p-' + k));
    $$('.tab-img').forEach(i => i.classList.toggle('is-active', i.dataset.for === k));
    $$('.panel.is-active .mi').forEach(m => m.classList.add('in'));
  }));

  /* venum slider — centered, drag/swipe, autoplay */
  const vs = $('#vslider');
  if (vs) {
    const track = $('.vtrack', vs), slides = $$('.slide', vs);
    const cur = $('#vcur'), prog = $('#vprog'); let i = 0, timer, startX = 0, dx = 0, drag = false;
    const DUR = 5500;
    const place = () => {
      const s = slides[i], w = vs.clientWidth;
      const x = w / 2 - (s.offsetLeft + s.offsetWidth / 2);
      track.style.transform = `translate3d(${x + dx}px,0,0)`;
    };
    const go = n => {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => s.classList.toggle('on', k === i));
      cur.textContent = String(i + 1).padStart(2, '0');
      place(); restart();
    };
    const restart = () => {
      clearInterval(timer);
      prog.style.transition = 'none'; prog.style.width = '0';
      void prog.offsetWidth;
      if (reduce) return;
      prog.style.transition = `width ${DUR}ms linear`; prog.style.width = '100%';
      timer = setInterval(() => go(i + 1), DUR);
    };
    $('#vnext').onclick = () => go(i + 1);
    $('#vprev').onclick = () => go(i - 1);
    slides.forEach((s, k) => s.addEventListener('click', () => { if (Math.abs(dx) < 6) go(k); }));
    track.addEventListener('pointerdown', e => { drag = true; startX = e.clientX; dx = 0; track.classList.add('drag'); track.setPointerCapture(e.pointerId); });
    track.addEventListener('pointermove', e => { if (!drag) return; dx = e.clientX - startX; place(); });
    const end = () => {
      if (!drag) return; drag = false; track.classList.remove('drag');
      const d = dx; dx = 0;
      if (d < -60) go(i + 1); else if (d > 60) go(i - 1); else { place(); }
      setTimeout(() => dx = 0, 0);
    };
    track.addEventListener('pointerup', end); track.addEventListener('pointercancel', end);
    vs.addEventListener('mouseenter', () => { clearInterval(timer); prog.style.transition = 'none'; });
    vs.addEventListener('mouseleave', restart);
    addEventListener('resize', place);
    addEventListener('load', place);
    go(0);
  }

  /* menu page scrollspy */
  const spy = $$('[data-spy]');
  if (spy.length) {
    const map = new Map(spy.map(a => [a.dataset.spy, a]));
    const so = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      spy.forEach(a => a.classList.remove('on'));
      const a = map.get(e.target.id); a.classList.add('on');
      const sc = a.parentElement; sc.scrollTo({ left: a.offsetLeft - sc.clientWidth / 2 + a.clientWidth / 2, behavior: 'smooth' });
    }), { rootMargin: '-35% 0px -60% 0px' });
    $$('.mcat').forEach(s => so.observe(s));
  }

  /* gallery: filter + lightbox */
  const mas = $('#masonry');
  if (mas) {
    const items = $$('.g-item', mas);
    $$('.fbtn').forEach(b => b.addEventListener('click', () => {
      $$('.fbtn').forEach(x => x.classList.toggle('is-active', x === b));
      items.forEach(it => it.classList.toggle('hide', b.dataset.f !== 'all' && it.dataset.cat !== b.dataset.f));
    }));
    const lb = $('#lb'), img = $('#lbi'), cap = $('#lbc'); let idx = 0;
    const vis = () => items.filter(it => !it.classList.contains('hide'));
    const show = n => {
      const v = vis(); idx = (n + v.length) % v.length;
      img.src = v[idx].href; img.alt = cap.textContent = v[idx].dataset.alt;
      img.style.animation = 'none'; void img.offsetWidth; img.style.animation = '';
    };
    const open = it => { lb.hidden = false; show(vis().indexOf(it)); requestAnimationFrame(() => lb.classList.add('open')); document.body.style.overflow = 'hidden'; };
    const close = () => { lb.classList.remove('open'); setTimeout(() => lb.hidden = true, 300); document.body.style.overflow = ''; };
    items.forEach(it => it.addEventListener('click', e => { e.preventDefault(); open(it); }));
    $('#lbx').onclick = close; $('#lbn').onclick = () => show(idx + 1); $('#lbp').onclick = () => show(idx - 1);
    lb.addEventListener('click', e => { if (e.target === lb) close(); });
    addEventListener('keydown', e => {
      if (lb.hidden) return;
      if (e.key === 'Escape') close(); if (e.key === 'ArrowRight') show(idx + 1); if (e.key === 'ArrowLeft') show(idx - 1);
    });
    let tx = 0;
    lb.addEventListener('touchstart', e => tx = e.touches[0].clientX, { passive: true });
    lb.addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 50) show(idx + (d < 0 ? 1 : -1)); });
  }


  /* ═════════ shared form submit + individual thank-you pages ═════════ */
  const submitForm = async (type, data) => {
    data.type = type;
    const r = await fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
    const j = await r.json().catch(() => null);
    if (!j) { await new Promise(x => setTimeout(x, 700)); console.info('Demo mode (no /api/submit on this host):', data); return; }   // static preview
    if (!r.ok || !j.ok) throw new Error(j.error || r.status);
  };
  const goThanks = (type, info) => {
    try { sessionStorage.setItem('cyrusThanks', JSON.stringify(Object.assign({ type }, info))); } catch (e) {}
    location.href = `thank-you-${type}.html`;
  };

  /* contact form */
  const form = $('#cform');
  if (form) {
    const st = $('#fstatus'), btn = $('button[type=submit]', form);
    const msgs = { fn: 'Please enter your first name.', ln: 'Please enter your last name.', em: 'Please enter a valid email address.', sb: 'Please add a subject.', ms: 'Please write a message.' };
    const check = el => {
      const ok = el.type === 'email' ? /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()) : el.value.trim().length > 0;
      const f = el.closest('.field'); f.classList.toggle('err', !ok);
      $('em', f).textContent = ok ? '' : msgs[el.id];
      return ok;
    };
    $$('input:not([name=website]),textarea', form).forEach(el => { el.addEventListener('blur', () => check(el)); el.addEventListener('input', () => el.closest('.field').classList.contains('err') && check(el)); });
    form.addEventListener('submit', async e => {
      e.preventDefault(); st.className = 'form-status'; st.textContent = '';
      const bad = $$('input:not([name=website]),textarea', form).filter(el => !check(el));
      if (bad.length) { bad[0].focus(); return; }
      btn.classList.add('loading');
      try {
        const d = Object.fromEntries(new FormData(form));
        await submitForm('contact', d);
        return goThanks('contact', { name: d.first, email: d.email });
      } catch (err) {
        st.textContent = 'Sorry, something went wrong. Please call us at (918) 622-4000 Ext. 7143.'; st.classList.add('bad');
      }
      btn.classList.remove('loading');
    });
  }

  /* ═════════ date helpers (Central time — Tulsa / Irving) ═════════ */
  const pad = n => String(n).padStart(2, '0');
  const iso = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  const fromIso = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  const longDate = d => d.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });
  const shortDate = d => d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' });
  const tzToday = () => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Chicago' }).format(new Date());
  const to12 = (h, m) => `${h % 12 || 12}:${pad(m)} ${h < 12 ? 'AM' : 'PM'}`;

  /* ═════════ custom date + time pickers ═════════ */
  const pickers = $$('.picker');
  const closeAll = except => pickers.forEach(p => {
    if (p === except) return;
    $('.pk-pop', p).hidden = true; $('.pk-trigger', p).setAttribute('aria-expanded', 'false');
  });
  document.addEventListener('click', e => { if (!e.target.closest('.picker')) closeAll(); });
  addEventListener('keydown', e => { if (e.key === 'Escape') closeAll(); });

  pickers.forEach(p => {
    const kind = p.dataset.picker, trig = $('.pk-trigger', p), pop = $('.pk-pop', p), val = $('.pk-val', p), hid = $('input[type=hidden]', p);
    const setVal = (v, label) => {
      hid.value = v; val.textContent = label; val.classList.remove('ph');
      p.classList.remove('bad'); $('.err', p).textContent = '';
    };
    val.classList.add('ph');
    const toggle = open => {
      closeAll(open ? p : null);
      pop.hidden = !open; trig.setAttribute('aria-expanded', open);
    };

    if (kind === 'date') {
      if (p.dataset.locked) {            // event page: date fixed, not editable
        p.classList.add('locked'); trig.setAttribute('aria-disabled', 'true');
        trig.addEventListener('click', e => e.preventDefault());
        setVal(p.dataset.value, longDate(fromIso(p.dataset.value)));
        return;
      }
      const minD = fromIso(tzToday()), maxD = new Date(minD.getFullYear(), minD.getMonth() + 12, minD.getDate());
      let view = new Date(minD.getFullYear(), minD.getMonth(), 1);
      const render = () => {
        const y = view.getFullYear(), m = view.getMonth(), first = new Date(y, m, 1).getDay(), days = new Date(y, m + 1, 0).getDate();
        const title = view.toLocaleDateString('en-US', { month: 'long', year: 'numeric' });
        let g = ['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa'].map(d => `<span>${d}</span>`).join('') + '<i></i>'.repeat(first);
        for (let d = 1; d <= days; d++) {
          const dt = new Date(y, m, d), id = iso(dt), dis = dt < minD || dt > maxD;
          g += `<button type="button" data-d="${id}" class="${id === iso(minD) ? 'today ' : ''}${id === hid.value ? 'sel' : ''}"${dis ? ' disabled' : ''}>${d}</button>`;
        }
        const prevDis = new Date(y, m, 0) < minD, nextDis = new Date(y, m + 1, 1) > maxD;
        pop.innerHTML = `<div class="cal-head"><button type="button" class="cal-nav" data-n="-1" aria-label="Previous month"${prevDis ? ' disabled' : ''}>‹</button><b>${title}</b><button type="button" class="cal-nav" data-n="1" aria-label="Next month"${nextDis ? ' disabled' : ''}>›</button></div><div class="cal-grid">${g}</div><div class="cal-foot"><button type="button" data-today>Today</button></div>`;
      };
      pop.addEventListener('click', e => {
        e.stopPropagation();
        const n = e.target.closest('[data-n]'), d = e.target.closest('[data-d]'), t = e.target.closest('[data-today]');
        if (n) { view = new Date(view.getFullYear(), view.getMonth() + +n.dataset.n, 1); render(); }
        else if (d && !d.disabled) { setVal(d.dataset.d, shortDate(fromIso(d.dataset.d))); toggle(false); }
        else if (t) { setVal(iso(minD), shortDate(minD)); toggle(false); }
      });
      trig.addEventListener('click', () => { if (pop.hidden) { if (hid.value) { const s = fromIso(hid.value); view = new Date(s.getFullYear(), s.getMonth(), 1); } render(); } toggle(pop.hidden); });
    } else {                              // time picker
      const [a, b] = p.dataset.slots.split('-'), [ah, am] = a.split(':').map(Number), [bh, bm] = b.split(':').map(Number);
      const slots = []; for (let t = ah * 60 + am; t <= bh * 60 + bm; t += 30) slots.push(to12(Math.floor(t / 60), t % 60));
      const draw = () => {
        pop.innerHTML = `<p class="tg-title">Choose a time</p><div class="tg">${slots.map(s => `<button type="button" class="${s === hid.value ? 'sel' : ''}" data-t="${s}">${s}</button>`).join('')}</div>`;
      };
      pop.addEventListener('click', e => {
        e.stopPropagation();
        const t = e.target.closest('[data-t]'); if (t) { setVal(t.dataset.t, t.dataset.t); toggle(false); }
      });
      trig.addEventListener('click', () => { if (pop.hidden) { draw(); setTimeout(() => { const s = $('.sel', pop); if (s) s.scrollIntoView({ block: 'nearest' }); }, 0); } toggle(pop.hidden); });
      if (p.dataset.default) { const [h, m] = p.dataset.default.split(':').map(Number); setVal(to12(h, m), to12(h, m)); }
    }
  });

  /* ═════════ reservation / event form ═════════ */
  $$('.rform').forEach(form => {
    const st = $('.form-status', form), btn = $('.rsubmit', form);
    const stepIn = $('.stepper input', form);
    $$('.stepper button', form).forEach(b => b.addEventListener('click', () => {
      const sp = $('.stepper', form).dataset, mn = +sp.min || 1, mx = +sp.max || 20, sz = +sp.step || 1;
      stepIn.value = Math.min(mx, Math.max(mn, (+stepIn.value || mn) + sz * +b.dataset.d));
    }));
    const msg = { date: 'Please choose a date.', time: 'Please choose a time.', name: 'Please enter the guest name.', phone: 'Please enter a valid contact number.', email: 'Please enter a valid email address.' };
    const ok = {
      date: v => !!v, time: v => !!v, name: v => v.trim().length > 1,
      phone: v => v.replace(/\D/g, '').length >= 7, email: v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()),
    };
    const field = n => form.elements[n];
    const check = n => {
      const el = field(n), rf = el.closest('.rf'), good = ok[n](el.value);
      rf.classList.toggle('bad', !good); $('.err', rf).textContent = good ? '' : msg[n];
      return good;
    };
    ['name', 'phone', 'email'].forEach(n => {
      field(n).addEventListener('blur', () => check(n));
      field(n).addEventListener('input', () => field(n).closest('.rf').classList.contains('bad') && check(n));
    });
    form.addEventListener('submit', async e => {
      e.preventDefault(); st.className = 'form-status'; st.textContent = '';
      const bad = ['date', 'time', 'name', 'phone', 'email'].filter(n => !check(n));
      if (bad.length) { const f = field(bad[0]).closest('.rf'); (f.querySelector('button.pk-trigger') || field(bad[0])).focus(); return; }
      const data = Object.fromEntries(new FormData(form));
      if (form.dataset.event) data.event = form.dataset.event;
      btn.classList.add('loading');
      try {
        await submitForm(form.dataset.kind, data);
        const g = +data.guests;
        return goThanks(form.dataset.kind, { name: data.name, email: data.email, event: form.dataset.event || '', eventUrl: form.dataset.event ? location.pathname.split('/').pop() : '',
          date: longDate(fromIso(data.date)), time: data.time, guests: `${g} ${g === 1 ? 'guest' : 'guests'}` });
      } catch (err) {
        st.textContent = 'Sorry, something went wrong. Please call us at (918) 622-4000 Ext. 7143.'; st.classList.add('bad');
      }
      btn.classList.remove('loading');
    });
  });

  /* ═════════ events: Present / Upcoming / Past ═════════ */
  const today = tzToday();
  const statusOf = c => c.dataset.date === today ? 'present' : c.dataset.date > today ? 'upcoming' : 'past';
  $$('.ecard').forEach(c => c.dataset.status = statusOf(c));

  const home = $('#homeEvents');
  if (home) {                              // home page: only present + upcoming
    const live = $$('.ecard', home).filter(c => c.dataset.status !== 'past');
    $$('.ecard', home).forEach(c => c.classList.toggle('hide', c.dataset.status === 'past'));
    if (!live.length) $('#events-section').hidden = true;
  }
  const grid = $('#eventGrid');
  if (grid) {
    const cards = $$('.ecard', grid), tabs = $$('.etab'), empty = $('#evEmpty');
    ['present', 'upcoming', 'past'].forEach(s => $(`.etab[data-s=${s}] i`).textContent = cards.filter(c => c.dataset.status === s).length);
    const show = s => {
      tabs.forEach(t => t.classList.toggle('on', t.dataset.s === s));
      let n = 0;
      cards.forEach(c => {
        const on = c.dataset.status === s; c.classList.toggle('hide', !on); c.classList.remove('show');
        if (on) { void c.offsetWidth; c.style.animationDelay = (n++ * 100) + 'ms'; c.classList.add('show'); }
      });
      empty.hidden = n > 0;
    };
    tabs.forEach(t => t.addEventListener('click', () => show(t.dataset.s)));
    show(cards.some(c => c.dataset.status === 'present') ? 'present' : cards.some(c => c.dataset.status === 'upcoming') ? 'upcoming' : 'past');
  }
  const evp = $('.event-page');
  if (evp && evp.dataset.date < today) { evp.classList.add('is-past'); $('.ev-past-note', evp).hidden = false; }

  /* banquets: count-up + sq ft / sq m toggle */
  (function(){
    const counts=$$('.count'); let unit='ft';
    const fmt=(n)=>Math.round(n).toLocaleString('en-US');
    const target=(el)=>{const v=+el.dataset.to;return el.hasAttribute('data-sqft')&&unit==='m'?v*0.092903:v};
    const run=(el)=>{const t=target(el),t0=performance.now(),d=1400;el._done=1;
      (function f(n){const k=Math.min(1,(n-t0)/d);el.textContent=fmt(t*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)})(t0)};
    if(counts.length){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){run(e.target);io.unobserve(e.target)}}),{threshold:.4});counts.forEach(c=>io.observe(c))}
    const btns=$$('.unit-toggle button');
    btns.forEach(b=>b.addEventListener('click',()=>{unit=b.dataset.u;
      btns.forEach(x=>x.classList.toggle('on',x.dataset.u===unit));
      $$('.sq').forEach(el=>{const v=+el.dataset.sqft;el.textContent=fmt(unit==='m'?v*0.092903:v)});
      counts.forEach(c=>{if(c.hasAttribute('data-sqft')&&c._done)c.textContent=fmt(target(c))});
      $$('.u').forEach(u=>u.textContent=unit==='m'?'sq. m.':'sq. ft.')}));
  })();

  addEventListener('pageshow', e => e.persisted && $$('.loading').forEach(b => b.classList.remove('loading')));

  /* thank-you pages: show what was submitted (kept in this tab only, never in the URL) */
  const ty = $('.ty');
  if (ty) {
    let info = {}; try { info = JSON.parse(sessionStorage.getItem('cyrusThanks') || '{}'); } catch (e) {}
    if (info.type !== ty.dataset.type) info = {};
    const rows = [['event', 'Event'], ['date', 'Date'], ['time', 'Time'], ['guests', 'Party'], ['name', 'Name']].filter(([k]) => info[k] && !(info.type === 'contact' && k === 'name'));
    if (rows.length) { const box = $('.ty-sum', ty); box.innerHTML = rows.map(([k, l]) => `<div><small>${l}</small><b></b></div>`).join(''); $$('b', box).forEach((b, i) => b.textContent = info[rows[i][0]]); box.hidden = false; }
    if (info.name) $$('[data-ty=name]', ty).forEach(el => el.textContent = ', ' + info.name.split(' ')[0]);
    if (info.eventUrl) { const a = $('[data-ty=back]', ty); if (a) a.href = info.eventUrl; }
  }
})();
