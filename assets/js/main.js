/* emdecob · interacciones (JavaScript puro, sin dependencias) */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- scroll reveal con IntersectionObserver ---------- */
  function initReveal() {
    var els = $$('.reveal');
    if (!('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('active'); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('active'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- header: sombra y ocultar al bajar ---------- */
  function initHeader() {
    var h = $('.site-header'); if (!h) return;
    var last = 0;
    function on() {
      var y = window.scrollY;
      h.classList.toggle('scrolled', y > 20);
      h.classList.toggle('hide', y > last && y > 240 && !$('.nav-wrap.open'));
      last = y;
    }
    window.addEventListener('scroll', on, { passive: true }); on();
    var b = $('.burger'), w = $('.nav-wrap');
    if (b && w) {
      b.addEventListener('click', function () {
        var o = w.classList.toggle('open'); b.setAttribute('aria-expanded', o);
        document.body.style.overflow = o ? 'hidden' : '';
      });
    }
    $$('.dd > button').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var d = btn.parentElement, o = d.classList.toggle('open'); btn.setAttribute('aria-expanded', o);
      });
    });
  }

  /* ---------- hero inicio: 4 servicios animados ---------- */
  function initHero() {
    var stage = $('.hero-stage'); if (!stage) return;
    var slides = $$('.hs', stage), items = $$('.svc-list button'), cur = -1, timer, DUR = 5000;
    function go(i) {
      if (i === cur) return;
      slides.forEach(function (s, k) {
        s.classList.remove('out');
        if (k === cur) s.classList.add('out');
        s.classList.toggle('on', k === i);
      });
      items.forEach(function (b, k) {
        b.classList.remove('on'); void b.offsetWidth;
        b.classList.toggle('on', k === i);
        b.setAttribute('aria-current', k === i ? 'true' : 'false');
      });
      cur = i;
    }
    function loop() { clearTimeout(timer); if (reduce) return; timer = setTimeout(function () { go((cur + 1) % slides.length); loop(); }, DUR); }
    document.documentElement.style.setProperty('--dur', DUR / 1000 + 's');
    items.forEach(function (b, i) { b.addEventListener('click', function () { go(i); loop(); }); });
    go(0); loop();
    var hero = $('.hero-home');
    if (hero && !reduce) {
      hero.addEventListener('mousemove', function (e) {
        var x = (e.clientX / window.innerWidth - .5), y = (e.clientY / window.innerHeight - .5);
        stage.style.transform = 'translate3d(' + (x * -22) + 'px,' + (y * -16) + 'px,0) rotate(' + (x * 1.5) + 'deg)';
        $$('.hex-deco', hero).forEach(function (d, k) { d.style.transform = 'translate3d(' + (x * (k ? 30 : -30)) + 'px,' + (y * (k ? 24 : -24)) + 'px,0)'; });
      });
      document.addEventListener('visibilitychange', function () { document.hidden ? clearTimeout(timer) : loop(); });
    }
  }

  /* ---------- contadores y dashboard emdata ---------- */
  function countUp(el) {
    var end = parseFloat(el.getAttribute('data-count')), dec = (el.getAttribute('data-dec') | 0), pre = el.getAttribute('data-pre') || '', suf = el.getAttribute('data-suf') || '';
    if (reduce) { el.textContent = pre + end.toFixed(dec) + suf; return; }
    var t0 = null;
    function f(t) { if (!t0) t0 = t; var p = Math.min((t - t0) / 1600, 1), v = end * (1 - Math.pow(1 - p, 3)); el.textContent = pre + v.toFixed(dec) + suf; if (p < 1) requestAnimationFrame(f); }
    requestAnimationFrame(f);
  }
  function initCounters() {
    var els = $$('[data-count]'); if (!els.length || !('IntersectionObserver' in window)) { els.forEach(countUp); return; }
    var io = new IntersectionObserver(function (en) { en.forEach(function (e) { if (e.isIntersecting) { countUp(e.target); io.unobserve(e.target); } }); }, { threshold: .4 });
    els.forEach(function (e) { io.observe(e); });
  }
  function initDash() {
    var d = $('.dash'); if (!d) return;
    setTimeout(function () { d.classList.add('live'); }, 350);
    var bars = $$('.bars span', d);
    if (!reduce) setInterval(function () { bars.forEach(function (b) { b.style.setProperty('--h', (35 + Math.random() * 60).toFixed(0) + '%'); }); }, 3200);
  }

  /* ---------- tabs contacto (comercial / talento) ---------- */
  function initTabs() {
    var btns = $$('.choice button'); if (!btns.length) return;
    function show(id) {
      btns.forEach(function (b) { b.setAttribute('aria-selected', b.getAttribute('data-tab') === id); });
      $$('.form[id^="form-"]').forEach(function (f) { f.classList.toggle('show', f.id === 'form-' + id); });
      var f = $('#form-' + id); if (f && !reduce) f.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { show(b.getAttribute('data-tab')); try { history.replaceState(null, '', '?tab=' + b.getAttribute('data-tab')); } catch (e) {} }); });
    var q = new URLSearchParams(location.search).get('tab'); if (q) { btns.forEach(function (b) { b.setAttribute('aria-selected', b.getAttribute('data-tab') === q); }); $$('.form[id^="form-"]').forEach(function (f) { f.classList.toggle('show', f.id === 'form-' + q); }); }
  }

  function initRelSlider() {
    var sl = $('.rel-slider'); if (!sl) return;
    function step() { var c = sl.querySelector('.rel-card'); return c ? c.getBoundingClientRect().width + 20 : 300; }
    var pr = $('.rel-prev'), nx = $('.rel-next');
    if (pr) pr.addEventListener('click', function () { sl.scrollBy({ left: -step(), behavior: reduce ? 'auto' : 'smooth' }); });
    if (nx) nx.addEventListener('click', function () { sl.scrollBy({ left: step(), behavior: reduce ? 'auto' : 'smooth' }); });
  }

  function initForms() {
    $$('form[data-demo]').forEach(function (f) {
      f.addEventListener('submit', function (e) {
        e.preventDefault(); if (f.querySelector('.hp input, input.hp').value) return;
        f.innerHTML = '<h3>¡gracias! recibimos su mensaje.</h3><p class="lead" style="margin-top:12px">Nuestro equipo le responderá pronto. (Formulario de demostración: conecte aquí Resend/Formspree/WordPress.)</p>';
      });
    });
  }

  /* ---------- portafolio: texto → panel de imagen ancho completo ---------- */
  function initPortfolio() {
    var rows = $$('.pf-row'); if (!rows.length) return;
    function toggle(r) {
      var p = r.nextElementSibling, open = p.classList.contains('open');
      $$('.pf-panel.open').forEach(function (x) { x.classList.remove('open'); x.previousElementSibling.classList.remove('sel'); x.previousElementSibling.setAttribute('aria-expanded', 'false'); });
      if (!open) { p.classList.add('open'); r.classList.add('sel'); r.setAttribute('aria-expanded', 'true'); setTimeout(function () { r.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }, 120); }
    }
    rows.forEach(function (r) { r.addEventListener('click', function () { toggle(r); }); });
    $$('.pf-close').forEach(function (c) { c.addEventListener('click', function () { toggle(c.closest('.pf-panel').previousElementSibling); }); });
    if (location.hash) { var t = $(location.hash + '.pf-row'); if (t) toggle(t); }
  }

  /* ---------- video manifiesto ---------- */
  function initVideo() {
    $$('.video16').forEach(function (w) {
      var v = $('video', w), b = $('.pp', w); if (!v || !b) return;
      v.addEventListener('ended', function () { b.textContent = '▶'; b.setAttribute('aria-label', 'Reproducir video'); });
      b.addEventListener('click', function () { if (v.paused) { v.play(); b.textContent = '❚❚'; b.setAttribute('aria-label', 'Pausar video'); } else { v.pause(); b.textContent = '▶'; b.setAttribute('aria-label', 'Reproducir video'); } });
    });
  }

  /* ---------- logo del footer: línea → relleno blanco ---------- */
  function initFooterLogo() {
    var l = $('.foot-logo'); if (!l) return;
    if (!('IntersectionObserver' in window)) { l.classList.add('go'); return; }
    var io = new IntersectionObserver(function (en) { en.forEach(function (e) { if (e.isIntersecting) { l.classList.add('go'); } else { l.classList.remove('go'); } }); }, { threshold: .5 });
    io.observe(l);
  }

  /* ---------- Eddy: sigue el mouse y salta al tocarlo ---------- */
  function initEddy() {
    $$('.eddy-img').forEach(function (w) {
      var im = $('img', w); if (!im || reduce) return;
      w.addEventListener('mousemove', function (e) {
        var r = w.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        w.classList.remove('jump'); w.classList.add('look');
        w.style.setProperty('--ry', (x * 18).toFixed(1) + 'deg'); w.style.setProperty('--rx', (-y * 12).toFixed(1) + 'deg');
      });
      w.addEventListener('mouseleave', function () { w.classList.remove('look'); w.style.removeProperty('--ry'); w.style.removeProperty('--rx'); });
      w.addEventListener('click', function () {
        w.classList.remove('look', 'jump'); void w.offsetWidth; w.classList.add('jump');
        setTimeout(function () { w.classList.remove('jump'); }, 950);
      });
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initReveal(); initHeader(); initHero(); initCounters(); initDash(); initTabs(); initForms(); initRelSlider(); initPortfolio(); initVideo(); initFooterLogo(); initEddy();
  });
})();
