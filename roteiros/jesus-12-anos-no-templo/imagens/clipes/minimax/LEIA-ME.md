# Clipes animados — MiniMax H3 Lite

40 clipes, um por plano com cena e personagens, gerados a partir da imagem do próprio
plano (primeiro quadro). 1344×768, 24 quadros/s. 5 s (11 créditos) ou, nos planos longos
2.4, 3.1, 3.2, 5.4, 7.4 e 9.4, 10 s (22 créditos). Total do lote: 517 créditos.

- `jobs.json`: plano, imagem de origem, duração, créditos e o prompt de cada clipe.
- `geracoes.tsv`: generation_id e link do original de cada clipe.
- `baixar.sh`: baixa um clipe e registra em `geracoes.tsv`.
- `descartados/clipe-4-5b-com-aureolas.mp4`: o modelo pôs auréolas nas pessoas ao fundo.
  No filme, o plano 4.5b (5 s) usa a imagem parada, sem auréolas.

A montagem (`montagem/montar.py`) usa automaticamente todo `clipe-<plano>.mp4` desta pasta:
corta bordas pretas, desacelera o clipe até 1,4× quando o plano é mais longo, segura o
último quadro se ainda faltar tempo e aplica um zoom lento contínuo por cima.

Ficam parados de propósito: 1.4 (título), 2.1 (mapa), 2.2, 9.1 (esboço congelado),
10.4 (marcas na porta), 11.1, 11.2 e 12.2 (cartelas e créditos).
