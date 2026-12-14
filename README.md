# DJ SolG

Site oficial do DJ SolG (João Pedro Solagna) — Tech House, Afro House e Funk.

Publicado com GitHub Pages: https://jaozao1337.github.io/djsolg/ (inglês em `/en/`).

## Páginas

- `index.html` — página principal (sets, playlists, agenda, sobre, depoimentos, galeria, orçamento, booking)
- `epk.html` — press kit com rider técnico (botão "Salvar como PDF")
- `sets/` — uma página para cada set do YouTube
- `en/` — as mesmas páginas em inglês

## Como atualizar

As páginas são geradas pelo script `tools/build.py`. Edite os dados no topo dele
(próximas datas, sets, playlists, depoimentos, equipamento) e rode:

```
python3 tools/build.py
```

- **Próximas datas:** lista `EVENTS`. Datas que já passaram somem sozinhas do site.
- **Novo set:** adicione um item em `SETS` (código do vídeo do YouTube, título, descrição, playlists).
- **Contador de visitas:** usa o GoatCounter (`djsolg.goatcounter.com`). O painel fica em https://djsolg.goatcounter.com depois que a conta for criada com esse código.
- Estilos em `assets/style.css`; comportamento (players, formulário) em `assets/site.js`.
