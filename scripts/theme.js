/* Pages projets : mode clair/sombre, nuage, navigation, apparitions, chiffres animés, agrandissement */
(() => {
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const q = new URLSearchParams(location.search);

  /* mode clair / sombre (mémorisé) */
  function setP(p) {
    p = String(p); document.body.dataset.pal = p; const dk = p === '3', b = $('#mode');
    if (b) { b.setAttribute('aria-pressed', dk); b.setAttribute('aria-label', dk ? 'Revenir au mode clair' : 'Passer en mode sombre'); $('#modet').textContent = dk ? 'Clair' : 'Sombre'; }
    try { localStorage.setItem('pal', p); } catch (e) {}
  }
  if ($('#mode')) $('#mode').onclick = () => setP(document.body.dataset.pal === '3' ? '1' : '3');
  try { const s = localStorage.getItem('pal'); if (s) setP(s); } catch (e) {}
  if (q.get('p')) setP(q.get('p'));

  /* barre, en-tête, sommaire */
  const bar = $('#bar'), nav = $('nav.top');
  const onScroll = () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    bar.style.width = (scrollY / h * 100) + '%'; nav.classList.toggle('scrolled', scrollY > 30);
    let cur = ''; $$('.sec').forEach(s => { if (s.id && s.getBoundingClientRect().top < innerHeight * .4) cur = s.id; });
    $$('aside.toc a').forEach(a => a.classList.toggle('act', a.getAttribute('href') === '#' + cur));
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  const burger = $('#burger'), tabs = $('.tabs');
  if (burger) burger.onclick = () => { const o = tabs.classList.toggle('open'); burger.textContent = o ? '✕' : '☰'; };

  /* apparitions + chiffres animés */
  function countUp(el) {
    const end = parseFloat(el.dataset.count), dec = +(el.dataset.dec || 0), suf = el.dataset.suf || '';
    const fmt = v => v.toFixed(dec).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + suf;
    if (matchMedia('(prefers-reduced-motion:reduce)').matches || q.get('all')) { el.textContent = fmt(end); return; }
    const t0 = performance.now(); (function step(t) { const p = Math.min(1, (t - t0) / 1400), e = 1 - Math.pow(1 - p, 3); el.textContent = fmt(end * e); if (p < 1) requestAnimationFrame(step); })(t0);
  }
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; e.target.classList.add('in'); io.unobserve(e.target); $$('[data-count]', e.target).forEach(countUp);
  }), { threshold: .12 });
  $$('.rv').forEach(el => io.observe(el));
  if (q.get('all')) { const st = document.createElement('style'); st.textContent = '.rv{transition:none!important;opacity:1!important;transform:none!important}body{transition:none!important}'; document.head.appendChild(st); $$('.rv').forEach(e => e.classList.add('in')); $$('[data-count]').forEach(countUp); }

  /* agrandir les schémas */
  const lb = document.createElement('div'); lb.id = 'lb'; lb.innerHTML = '<img alt="">'; document.body.appendChild(lb);
  $$('.fig .im').forEach(f => f.addEventListener('click', () => { const i = $('img', f); $('img', lb).src = i.currentSrc || i.src; $('img', lb).alt = i.alt; lb.classList.add('on'); }));
  lb.onclick = () => lb.classList.remove('on'); addEventListener('keydown', e => { if (e.key === 'Escape') lb.classList.remove('on'); });

  /* petit nuage compagnon */
  const pet = $('#pet'), lab = $('#petl'); if (!pet) return;
  const rm = matchMedia('(prefers-reduced-motion:reduce)').matches; let tx = innerWidth * .82, ty = innerHeight * .72, x = tx, y = ty, moved = 0, last = '';
  addEventListener('pointermove', e => { if (e.pointerType === 'touch') return; tx = e.clientX + 28; ty = e.clientY + 24; moved = performance.now(); });
  const names = {}; $$('.sec[id]').forEach(s => { const t = $('h2', s); if (t) names[s.id] = $('.n', s) ? t.textContent : t.textContent; });
  function frame(t) {
    let ax = tx, ay = ty; if (!moved || t - moved > 3500) { ax = innerWidth * (.86 + .04 * Math.sin(t / 2700)); ay = innerHeight * (.74 + .07 * Math.sin(t / 2100 + 1)); }
    const k = rm ? 1 : .075; x += (ax - x) * k; y += (ay - y) * k;
    pet.style.transform = 'translate(' + (x - 24) + 'px,' + (y - 18 + (rm ? 0 : Math.sin(t / 650) * 4)) + 'px)';
    let cur = ''; Object.keys(names).forEach(id => { const e = document.getElementById(id); if (e.getBoundingClientRect().top < innerHeight * .45) cur = id; });
    if (cur !== last) { last = cur; if (cur) { lab.textContent = (names[cur] || '').split(' ').slice(0, 2).join(' '); lab.classList.add('on'); clearTimeout(frame.h); frame.h = setTimeout(() => lab.classList.remove('on'), 2200); } }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
