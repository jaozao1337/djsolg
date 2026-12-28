// Script do site DJ SolG (todas as páginas)
(function () {
  var EN = (document.documentElement.lang || '').indexOf('en') === 0;

  var ano = document.getElementById('ano');
  if (ano) ano.textContent = new Date().getFullYear();

  // Agenda: esconde datas futuras que já passaram e mostra o aviso se não sobrar nenhuma
  var hoje = new Date(); hoje.setHours(0, 0, 0, 0);
  var futuras = document.querySelectorAll('.row[data-date]');
  if (futuras.length) {
    var restam = 0;
    futuras.forEach(function (li) {
      var d = new Date(li.getAttribute('data-date') + 'T23:59:59');
      if (d < hoje) li.hidden = true; else restam++;
    });
    var aviso = document.querySelector('[data-no-dates]');
    if (aviso) aviso.hidden = restam > 0;
  }

  // Vídeos em repetição: tocam só quando estão na tela
  var reduz = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var loops = document.querySelectorAll('video.autoloop');
  if (loops.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting && !reduz) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
        else if (!en.isIntersecting) v.pause();
      });
    }, { threshold: 0.35 });
    loops.forEach(function (v) { if (reduz) { v.removeAttribute('autoplay'); v.pause(); } io.observe(v); });
  }

  // Som dos vídeos curtos: um por vez
  document.querySelectorAll('.reel__sound').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.parentNode.querySelector('video');
      var ligar = v.muted;
      document.querySelectorAll('.reel').forEach(function (r) {
        var vv = r.querySelector('video'), bb = r.querySelector('.reel__sound');
        vv.muted = true; bb.setAttribute('aria-pressed', 'false'); bb.textContent = bb.getAttribute('data-on');
      });
      if (ligar) {
        v.muted = false; var p = v.play(); if (p && p.catch) p.catch(function () {});
        b.setAttribute('aria-pressed', 'true'); b.textContent = b.getAttribute('data-off');
      }
    });
  });

  // Tracklist: pula o vídeo para o início de cada fase
  var box = document.querySelector('.set__video[data-video]');
  document.querySelectorAll('.tl__jump[data-start]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!box) return;
      box.querySelector('iframe').src = 'https://www.youtube-nocookie.com/embed/' + box.getAttribute('data-video') +
        '?start=' + b.getAttribute('data-start') + '&autoplay=1';
      box.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });

  // Easter egg: digite "semente" ou toque 5 vezes no logo grande
  var egg = null;
  function abrirEgg() {
    if (!egg) {
      egg = document.createElement('div');
      egg.className = 'egg';
      egg.setAttribute('role', 'dialog');
      egg.setAttribute('aria-modal', 'true');
      egg.setAttribute('aria-label', 'Easter egg');
      egg.innerHTML =
        '<div class="egg-box">' +
        '<svg class="seed" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21v-8"/><path d="M12 13c0-4 3-7 8-7 0 4-3 7-8 7z"/><path d="M12 15c0-3-2.5-5.5-7-5.5 0 3.5 2.5 5.5 7 5.5z"/></svg>' +
        '<h2>' + (EN ? 'You found the seed' : 'Você achou a semente') + '</h2>' +
        '<p>Bezerra da Silva, A Semente</p>' +
        '<div class="egg-player"></div>' +
        '<button type="button" class="egg-close">' + (EN ? 'Close' : 'Fechar') + '</button>' +
        '</div>';
      document.body.appendChild(egg);
      egg.addEventListener('click', function (e) { if (e.target === egg) fecharEgg(); });
      egg.querySelector('.egg-close').addEventListener('click', fecharEgg);
    }
    var f = document.createElement('iframe');
    f.src = 'https://embed.tidal.com/tracks/5089536';
    f.title = 'TIDAL: Bezerra da Silva, A Semente';
    f.allow = 'encrypted-media';
    f.setAttribute('sandbox', 'allow-same-origin allow-scripts allow-forms allow-popups');
    var p = egg.querySelector('.egg-player'); p.innerHTML = ''; p.appendChild(f);
    egg.classList.add('show');
    egg.querySelector('.egg-close').focus();
  }
  function fecharEgg() {
    if (!egg) return;
    egg.classList.remove('show'); egg.querySelector('.egg-player').innerHTML = '';
  }
  var digitado = '';
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { fecharEgg(); return; }
    var alvo = e.target && e.target.tagName;
    if (alvo === 'INPUT' || alvo === 'TEXTAREA' || alvo === 'SELECT') return;
    if (!e.key || e.key.length !== 1) return;
    digitado = (digitado + e.key.toLowerCase()).slice(-7);
    if (digitado === 'semente' || digitado.slice(-4) === 'seed') { digitado = ''; abrirEgg(); }
  });
  var logo = document.querySelector('.hero h1 img');
  if (logo) {
    var toques = 0, timer = null;
    logo.addEventListener('click', function () {
      toques++; clearTimeout(timer);
      timer = setTimeout(function () { toques = 0; }, 1500);
      if (toques >= 5) { toques = 0; abrirEgg(); }
    });
  }

  // Press kit: salvar em PDF
  document.querySelectorAll('[data-print]').forEach(function (b) {
    b.addEventListener('click', function () { window.print(); });
  });
})();
