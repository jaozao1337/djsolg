# DJ SolG

Site do DJ SolG (João Pedro Solagna). Tech house, afro house e funk em Santa Catarina.

Publicado com GitHub Pages: https://jaozao1337.github.io/djsolg/ (inglês em /en/).

## Páginas

- index.html: abertura, agenda, sets, fotos, playlists, sobre e contato
- epk.html: press kit, com botão para salvar em PDF
- sets/: uma página por set, com a tracklist
- en/: as mesmas páginas em inglês

## Como atualizar

As páginas saem do script tools/build.py. Edite os dados no começo do arquivo e rode:

```
python3 tools/build.py
```

- Nova data: lista EVENTS. Quando a data passa, ela some sozinha.
- Evento realizado: lista PAST_EVENTS.
- Novo set: lista SETS.
- Textos: dicionário T, em português e inglês. Não use travessão.
