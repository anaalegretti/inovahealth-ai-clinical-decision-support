# Livro de Colorir – Orações e Cânticos (PT · EN · ES)

Capítulos prontos: **Pai Nosso** e **Ave Maria** (5 páginas cada, A4), em duas versões:

| Arquivo | Idade | O que tem |
|---|---|---|
| `saida/<oração>-2a4anos.pdf` | 2 a 4 anos | Desenho com contorno forte para pintar + oração em letras grandes (PT, EN, ES) para o adulto ler |
| `saida/<oração>-5anos.pdf` | 5+ anos | Desenho pontilhado para cobrir e pintar + palavras pontilhadas em pauta (PT e EN) para cobrir, com pontinho verde de início |

## Como gerar de novo
```
python3 build.py     # cria os HTML em saida/
node render.js       # cria os PDFs (usa Playwright/Chromium)
```
- `art.py` – personagens e elementos (Jesus, crianças, ovelhinha, coelho, pombinha, sol…)
- `scenes.py` / `scenes_ave.py` – as cenas do Pai Nosso e da Ave Maria
- `build.py` – textos da oração e layout das páginas

Fontes (licença SIL OFL): Fredoka, Andika e EMS Readability (traço único para as letras pontilhadas).
