# Na Casa do Meu Pai

Documentário animado de cerca de 10 minutos sobre Jesus aos 12 anos no Templo (Lucas 2:41-52),
com a mensagem de respeito aos pais, para o público de 10 a 14 anos.

**Filme pronto:** [`montagem/na-casa-do-meu-pai-leve.mp4`](montagem/na-casa-do-meu-pai-leve.mp4),
com legendas em [`montagem/na-casa-do-meu-pai.srt`](montagem/na-casa-do-meu-pai.srt).

## Pastas

| Pasta / arquivo | O que tem |
|---|---|
| `roteiro.md` | Pesquisa, cuidados teológicos, direção de arte e roteiro das 12 cenas |
| `storyboard.md` | 50 planos com enquadramento, câmera, duração e prompt de imagem |
| `imagens/` | Fichas de personagem e os 53 planos (16:9); `mapa-2-1/` com o mapa em camadas |
| `imagens/vertical/` | 10 versões 9:16 para Reels, Stories e TikTok |
| `imagens/clipes/` | Clipes animados: 8.7, 9.3 e 12.1 (Seedance) e mais 41 planos (MiniMax, em `minimax/`) |
| `narracao/` | 23 arquivos de narração e falas, com a prévia completa |
| `trilha/` | Tema principal e faixa de angústia |
| `montagem/` | Script de montagem, cartelas, linha do tempo, legendas e o filme |

## Antes de publicar

- **Voz de Jesus:** é jovem, mas não de menino (não há voz de menino em português no catálogo).
  Para trocar, grave um menino lendo as 3 falas e substitua os arquivos em `narracao/audio/`
  (`cena04-jesus-1`, `cena08-jesus-1`, `cena08-jesus-2`); depois rode `montagem/montar.py`.
- **Citações bíblicas:** os diálogos são adaptações em linguagem simples. Confira as citações
  que aparecem na tela com a tradução escolhida.
- **Imagens geradas por IA:** veja as observações em `imagens/LEIA-ME.md` (bordas a cortar no
  1.3, 3.1 e 6.3; meninos parecidos no 2.4).

## Custo no Kairogen

Imagens, edições, versões verticais, clipes, narração e trilha foram gerados com créditos do
Kairogen. O registro de cada geração (id, modelo, créditos, link) está nos arquivos `geracoes.tsv`
de cada pasta.
