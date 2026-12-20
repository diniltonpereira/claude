# Imagens geradas (Nano Banana Pro, 2K, 16:9)

Cópias em JPG. Os originais em PNG ficam na galeria do Kairogen (links abaixo, todos em `https://cdn.kairogen.ai/gallery/images/6ae0deb63c89fd991299270c/`).

## Fichas de personagem

| Arquivo | Conteúdo | Original |
|---|---|---|
| ficha-jesus.jpg | Jesus, 12 anos | 0b967467-36e3-4c98-82dc-25a57e1aa450.png |
| ficha-maria.jpg | Maria | a517918f-82bf-4151-b4c3-d244f7a001dc.png |
| ficha-jose.jpg | José | c941f21a-1957-4b91-b877-979404218083.png |
| ficha-mestres.jpg | Os 3 mestres: idoso de barba branca, de verde, escriba jovem | 33ccf511-3783-48f0-950d-d7d35c89139d.png |

## Cena 8: o encontro no Templo

| Arquivo | Plano | Fichas usadas como referência | Original |
|---|---|---|---|
| plano-8-1.jpg | O casal sobe as escadarias do Templo (Seedream V4.5, medalhões removidos com edição) | Maria, José | 6b26e6f353436bb9f2467f57-0.png |
| plano-8-2.jpg | Círculo dos mestres, Jesus sentado no chão | Jesus, mestres | 24e2d168-f133-4510-8b7e-5f7c6baa117d.png |
| plano-8-3.jpg | Mestre pergunta, Jesus responde | Jesus, mestres | b3f679a3-3b78-4f20-9c41-e96f13695592.png |
| plano-8-4.jpg | Mestres se entreolham, admirados | mestres | a417a955-5898-471e-9d4f-0e279918ec6f.png |
| plano-8-5.jpg | Maria e José chegam ao círculo | Jesus, Maria, José, mestres | addc5e1d-e86b-406a-9bb5-bb8cad2ef31b.png |
| plano-8-6.jpg | Close de Maria: "Filho, por que você fez isso?" | Maria | 38f4e804-1cad-45ee-afc4-7fb8a82df592.png |
| plano-8-7.jpg | Close de Jesus: "a casa do meu Pai" (refeito) | Jesus, Maria | 75ad0f71-39c4-4edd-913b-230d02972bd4.png |
| plano-8-8.jpg | Os pais sem entender, José com a mão no ombro de Maria | Maria, José | c74f0e77-e37a-45c4-8feb-81c2816a8a51.png |


## Observações

- Plano 8.7: a mulher de costas saiu com véu listrado, e não com o véu azul-acinzentado de Maria. Foi gerado antes de passarmos a ficha de Maria como referência. Pode ser refeito com a ficha dela, ou o enquadramento pode ser cortado na edição.
- Plano 8.5: Jesus aparece ainda sentado, apoiado para se levantar, e não já de pé. Na animação, dá para usar esse quadro como começo do movimento.
- Plano 8.1: refeito no Seedream V4.5 com as fichas de Maria e José (original e70b5a21-6f69-4207-b6df-097b983a95c2.jpg). Depois, uma edição em 2K trocou os dois medalhões com rostos humanos do portão por painéis lisos de pedra, já que o Templo não tinha imagens de pessoas. O casal continua de costas, subindo em direção ao portão.

## Filme completo (lote final)

Todas as cenas (1 a 12) têm imagem: 53 planos. Visão geral em `folha-de-contato.jpg`.
O registro de cada plano do lote final (generation_id, modelo, créditos e link do original)
está em `geracoes.tsv`. O lote custou 215 créditos (46 imagens).

### Pontos a corrigir antes da edição final

- **2.1 (mapa):** refeito por código, sem créditos, sobre o pergaminho do plano 1.4 e com os nomes em português. A pasta `mapa-2-1/` tem o script (`gerar_mapa.py`), o mapa sem a rota (`base.png`) e só a rota em fundo transparente (`rota.png`), para animar a linha pontilhada e o contador "≈ 130 km" na edição.
- **4.1 e 5.3:** refeitos. A primeira versão tinha o Templo com frontão grego (e uma cruz no topo, no 5.3). Agora o santuário é um bloco alto de pedra clara, de teto plano e porta dourada, sobre a grande plataforma.
- **2.3:** o portão lembra o Portão de Damasco, da época otomana (anacronismo leve).
- **1.3, 3.1 e 6.3:** têm moldura ou barras pretas nas bordas; cortar na edição.
- **2.4:** vários meninos parecidos com Jesus.
- **8.5:** Jesus ainda sentado (usar como início do movimento).
- **1.4, 11.2 e 12.2:** são fundos vazios de propósito (título, palavras-chave e créditos).
