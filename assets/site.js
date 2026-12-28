// Script compartilhado do site DJ SolG (todas as páginas)
(function () {
  var EN = (document.documentElement.lang || '').indexOf('en') === 0;
  var WHATS = '5549988075176';
  var EMAIL = 'djjsolg@gmail.com';

  // Ano no rodapé
  var ano = document.getElementById('ano');
  if (ano) ano.textContent = new Date().getFullYear();

  // Agenda: esconde datas que já passaram
  var hoje = new Date(); hoje.setHours(0, 0, 0, 0);
  var eventos = document.querySelectorAll('.event[data-date]');
  if (eventos.length) {
    var restantes = 0;
    eventos.forEach(function (ev) {
      var d = new Date(ev.getAttribute('data-date') + 'T23:59:59');
      if (d < hoje) { ev.style.display = 'none'; } else { restantes++; }
    });
    if (!restantes) {
      var vazio = document.querySelector('.empty'); if (vazio) vazio.style.display = 'block';
      var teaser = document.querySelector('[data-event-teaser]'); if (teaser) teaser.style.display = 'none';
    }
  }

  // Player do Tidal: carrega só quando a pessoa clica
  document.querySelectorAll('.pl').forEach(function (card) {
    var btn = card.querySelector('.pl-play');
    if (!btn) return;
    var abrir = btn.textContent;
    btn.addEventListener('click', function () {
      var box = card.querySelector('.pl-embed');
      if (card.classList.contains('open')) {
        box.innerHTML = ''; card.classList.remove('open'); btn.textContent = abrir; return;
      }
      var f = document.createElement('iframe');
      f.src = 'https://embed.tidal.com/playlists/' + card.getAttribute('data-playlist');
      f.title = 'TIDAL: ' + card.querySelector('.pl-name').textContent;
      f.allow = 'encrypted-media';
      f.setAttribute('sandbox', 'allow-same-origin allow-scripts allow-forms allow-popups');
      box.appendChild(f); card.classList.add('open'); btn.textContent = EN ? 'Close player' : 'Fechar player';
    });
  });

  // Botão flutuante "Ouvir o SolG": toca um set só depois do clique
  var fp = document.querySelector('.fp');
  if (fp) {
    var fpBtn = fp.querySelector('.fp-btn');
    var fpFrame = fp.querySelector('.fp-frame');
    var fpClose = fp.querySelector('.fp-close');
    var label = fpBtn.innerHTML;
    function fechar() {
      fpFrame.innerHTML = ''; fp.classList.remove('open'); fpBtn.innerHTML = label;
      fpBtn.setAttribute('aria-expanded', 'false');
    }
    fpBtn.addEventListener('click', function () {
      if (fp.classList.contains('open')) { fechar(); return; }
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + fp.getAttribute('data-video') + '?autoplay=1';
      f.title = 'DJ SolG';
      f.allow = 'autoplay; encrypted-media; picture-in-picture';
      f.allowFullscreen = true;
      fpFrame.appendChild(f); fp.classList.add('open');
      fpBtn.textContent = EN ? 'Stop' : 'Parar';
      fpBtn.setAttribute('aria-expanded', 'true');
    });
    if (fpClose) fpClose.addEventListener('click', fechar);
  }

  // Formulário de orçamento: monta a mensagem e abre o WhatsApp ou o e-mail
  var form = document.getElementById('quote-form');
  if (form) {
    var erro = form.querySelector('.form-error');
    function val(n) { var el = form.elements[n]; return el ? String(el.value || '').trim() : ''; }
    function dataBonita(v) {
      if (!v) return '';
      var p = v.split('-'); return p.length === 3 ? p[2] + '/' + p[1] + '/' + p[0] : v;
    }
    function montar() {
      if (!val('nome') || !val('data') || !val('cidade')) {
        erro.style.display = 'block';
        erro.textContent = EN ? 'Please fill in your name, the date and the city.' : 'Preencha seu nome, a data e a cidade.';
        return null;
      }
      erro.style.display = 'none';
      var L = EN
        ? ['Hi DJ SolG! I would like a quote.', 'Name', 'Date', 'City / venue', 'Type of event', 'Set length', 'Style', 'Sound system at the venue', 'Guests', 'Details']
        : ['Olá DJ SolG! Quero um orçamento.', 'Nome', 'Data', 'Cidade / local', 'Tipo de evento', 'Duração do set', 'Estilo', 'Som no local', 'Convidados', 'Detalhes'];
      var linhas = [L[0], ''];
      var campos = [['nome', 1], ['data', 2], ['cidade', 3], ['tipo', 4], ['duracao', 5], ['estilo', 6], ['som', 7], ['convidados', 8], ['detalhes', 9]];
      campos.forEach(function (c) {
        var v = c[0] === 'data' ? dataBonita(val('data')) : val(c[0]);
        if (v) linhas.push(L[c[1]] + ': ' + v);
      });
      return linhas.join('\n');
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = montar(); if (!msg) return;
      window.open('https://wa.me/' + WHATS + '?text=' + encodeURIComponent(msg), '_blank', 'noopener');
    });
    var mail = form.querySelector('[data-send-email]');
    if (mail) mail.addEventListener('click', function () {
      var msg = montar(); if (!msg) return;
      var assunto = EN ? 'Quote request — DJ SolG' : 'Pedido de orçamento — DJ SolG';
      window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(assunto) + '&body=' + encodeURIComponent(msg);
    });
  }

  // Tracklist: pula o vídeo para o início de cada fase
  var setVideo = document.querySelector('.set-video[data-video]');
  document.querySelectorAll('.tl-time[data-start]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!setVideo) return;
      var f = setVideo.querySelector('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + setVideo.getAttribute('data-video') +
        '?start=' + b.getAttribute('data-start') + '&autoplay=1';
      setVideo.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });

  // Easter egg: digite "semente" ou toque 5 vezes no logo grande
  var EGG_TRACK = '5089536'; // Bezerra da Silva — A Semente (TIDAL)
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
        '<p>Bezerra da Silva — A Semente</p>' +
        '<div class="egg-player"></div>' +
        '<button type="button" class="egg-close">' + (EN ? 'Close' : 'Fechar') + '</button>' +
        '</div>';
      document.body.appendChild(egg);
      egg.addEventListener('click', function (e) { if (e.target === egg) fecharEgg(); });
      egg.querySelector('.egg-close').addEventListener('click', fecharEgg);
    }
    var f = document.createElement('iframe');
    f.src = 'https://embed.tidal.com/tracks/' + EGG_TRACK;
    f.title = 'TIDAL: Bezerra da Silva — A Semente';
    f.allow = 'encrypted-media';
    f.setAttribute('sandbox', 'allow-same-origin allow-scripts allow-forms allow-popups');
    var box = egg.querySelector('.egg-player'); box.innerHTML = ''; box.appendChild(f);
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

  // Contador de visitas (GoatCounter): total do site no rodapé
  var vis = document.querySelector('[data-visits]');
  if (vis && window.fetch) {
    fetch('https://djsolg.goatcounter.com/counter/TOTAL.json')
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) {
        if (!d || !d.count) return;
        var n = String(d.count).replace(/[,\s\u202f]/g, '');
        var num = parseInt(n, 10);
        vis.querySelector('b').textContent = isNaN(num) ? d.count : num.toLocaleString(EN ? 'en-US' : 'pt-BR');
        vis.hidden = false;
      })
      .catch(function () { /* contador público desligado ou sem conexão: fica escondido */ });
  }

  // Vídeos em repetição: só tocam quando aparecem na tela (economiza bateria e dados)
  var reduz = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var loops = document.querySelectorAll('video.autoloop');
  if (loops.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting && !reduz) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
        else if (!en.isIntersecting) { v.pause(); }
      });
    }, { threshold: 0.35 });
    loops.forEach(function (v) { if (reduz) { v.removeAttribute('autoplay'); v.pause(); } io.observe(v); });
  }
  // Botão de som dos vídeos curtos: só um com som por vez
  document.querySelectorAll('.reel-sound').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.parentNode.querySelector('video');
      var ligar = v.muted;
      document.querySelectorAll('.reel').forEach(function (r) {
        var vv = r.querySelector('video'), bb = r.querySelector('.reel-sound');
        vv.muted = true; bb.setAttribute('aria-pressed', 'false'); bb.textContent = bb.getAttribute('data-on');
      });
      if (ligar) {
        v.muted = false; var p = v.play(); if (p && p.catch) p.catch(function () {});
        b.setAttribute('aria-pressed', 'true'); b.textContent = b.getAttribute('data-off');
      }
    });
  });

  // Press kit: botão de salvar em PDF
  document.querySelectorAll('[data-print]').forEach(function (b) {
    b.addEventListener('click', function () { window.print(); });
  });
})();
