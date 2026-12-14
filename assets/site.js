// Script compartilhado do site DJ SolG (todas as páginas)
(function () {
  var EN = (document.documentElement.lang || '').indexOf('en') === 0;
  var WHATS = '5549988075176';
  var EMAIL = 'djsolg@gmail.com';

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

  // Press kit: botão de salvar em PDF
  document.querySelectorAll('[data-print]').forEach(function (b) {
    b.addEventListener('click', function () { window.print(); });
  });
})();
