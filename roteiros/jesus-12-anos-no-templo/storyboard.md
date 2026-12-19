# Storyboard e prompts de imagem: "Na Casa do Meu Pai"

Este documento acompanha o `roteiro.md`. São **12 cenas e 50 planos**. Cada plano traz o enquadramento, a duração, o movimento de câmera, o que acontece e um **prompt pronto para gerar a imagem** (em inglês, porque os geradores respondem melhor nessa língua).

---

## 1. Como usar os prompts

Monte cada prompt em três partes, nesta ordem:

```
[ESTILO] + [PERSONAGENS que aparecem no plano] + [PROMPT DO PLANO]
```

- Cole o bloco **ESTILO** em todos os planos, sem mudar nada. É ele que mantém o filme com cara de um filme só.
- Cole a ficha de cada personagem que aparece no plano (J, M, Jo, ME…). Os códigos aparecem na coluna "Personagens".
- **Formato:** 16:9 (1920×1080). Para os cortes de redes sociais, gere de novo em 9:16 os planos marcados com 📱.
- **Consistência:** gere primeiro as **fichas de personagem** (seção 3) e use-as como imagem de referência nos planos seguintes. A maioria dos geradores aceita isso (com nomes como "reference image", "character" ou "image prompt").
- **Negativo** (se o gerador tiver esse campo): use o bloco NEGATIVO da seção 2.

---

## 2. Blocos fixos

### ESTILO (cole em todos)

```
Hand-painted 2D illustration, storybook animation style for pre-teens, loose expressive ink lines, gouache and watercolor texture on warm paper grain, soft painterly lighting, rich but natural colors, historically accurate 1st-century Judea, cinematic composition, 16:9 film frame, no text
```

### ESTILO "DOCUMENTÁRIO" (só nos planos de mapa e explicação, marcados com 📜)

```
Hand-drawn illustrated map and infographic on aged parchment, sepia ink lines, watercolor washes, small hand-painted icons, ancient cartography style, clean composition, 16:9, no modern elements
```

### NEGATIVO

```
photorealistic, 3D render, CGI, anime, chibi, cartoonish baby proportions, European features, blue eyes, blond hair, halo, modern clothing, modern buildings, text, letters, watermark, logo, extra fingers, distorted faces
```

---

## 3. Fichas de personagem (gere estas primeiro)

Para cada personagem, gere uma **folha de referência** ("character sheet": frente, perfil, três expressões) com o prompt abaixo + ESTILO + "character reference sheet, front view, side view, three facial expressions, plain warm background".

| Código | Personagem | Prompt |
|---|---|---|
| **J** | Jesus, 12 anos | `a 12-year-old Middle Eastern Jewish boy, slim, olive-brown skin, dark curly short hair, large attentive dark brown eyes, curious gentle expression, simple undyed linen knee-length tunic with a thin rope belt, short light-brown wool mantle, leather sandals` |
| **M** | Maria | `a Middle Eastern Jewish woman around 28 years old, warm olive-brown skin, dark brown eyes, expressive face, deep blue-grey head veil over dark hair, long earth-red wool tunic, leather sandals` |
| **Jo** | José | `a Middle Eastern Jewish man around 40 years old, sun-tanned brown skin, short dark beard with a few grey hairs, calm kind eyes, strong craftsman hands, brown wool tunic with a striped tan mantle, leather sandals` |
| **ME1** | Mestre 1 | `an elderly Jewish teacher of the Law, long white beard, wise kind eyes, cream prayer shawl with dark blue stripes and tassels over a white robe, holding a scroll` |
| **ME2** | Mestre 2 | `a middle-aged Jewish scholar, black and grey beard, thoughtful raised eyebrow, dark green robe and striped prayer shawl` |
| **ME3** | Mestre 3 | `a younger Jewish scribe in his thirties, short beard, ink-stained fingers, beige robe, wax tablet in hand` |
| **T** | Tia | `a plump Middle Eastern Jewish woman in her fifties, round warm face, ochre headscarf, faded orange tunic` |

**Paleta por momento** (acrescente ao fim do prompt do plano):
- **[FESTA]** `warm golden and terracotta palette, bright festive light`
- **[ANGÚSTIA]** `cold desaturated blue-grey palette, dusk or night light, long shadows`
- **[TEMPLO]** `glowing golden light returning, warm highlights on stone`
- **[NAZARÉ]** `soft warm sunset amber palette, cozy domestic light`

---

## 4. Planos

Abreviações de enquadramento: **PG** plano geral · **PC** plano de conjunto · **PM** plano médio · **PP** primeiro plano (close) · **PD** plano detalhe.

---

### CENA 1 · Abertura (0:00 a 0:40)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 1.1 | PD | 5 s | fixa | Sandália pisa na estrada, poeira sobe | — |
| 1.2 📱 | PG | 12 s | grua subindo | Caravana enorme serpenteando entre colinas | — |
| 1.3 | PG | 15 s | travelling lateral lento | Colinas da Judeia, narração do gancho | — |
| 1.4 | — | 8 s | fixa | Título "NA CASA DO MEU PAI" (texto colocado na edição) | — |

- **1.1** `extreme close-up of a worn leather sandal stepping onto a dusty dirt road, small cloud of dust rising in morning light, ground level view` + [FESTA]
- **1.2** `high aerial wide view of a long ancient caravan of families, donkeys and pilgrims winding along a dirt road between rolling green-and-ochre hills of Galilee, tiny figures, early morning haze` + [FESTA]
- **1.3** `panoramic landscape of the Judean hills with olive trees and terraced fields, a dusty road disappearing toward the horizon, golden morning sky` + [FESTA]
- **1.4** `empty textured parchment background with soft golden light vignette, space in center for a title` (sem personagens; o título entra na edição)

---

### CENA 2 · A Páscoa e a viagem (0:40 a 1:50)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 2.1 | PG | 15 s | zoom lento + linha animada | Mapa de Nazaré a Jerusalém | — |
| 2.2 | PC | 15 s | fixa, ícones aparecem | Cordeiro, pão ázimo, ervas | — |
| 2.3 | PG | 15 s | travelling | Multidão chegando a Jerusalém | — |
| 2.4 📱 | PC | 25 s | travelling lateral | Caravana em corte: famílias, crianças correndo | J ao fundo |

- **2.1** 📜 `hand-drawn map of ancient Galilee, Samaria and Judea on parchment, Sea of Galilee and Jordan River in blue watercolor, small illustrated town of Nazareth in the north and walled city of Jerusalem in the south, dotted path between them`
- **2.2** 📜 `three hand-painted icons arranged on parchment: a small white lamb, a round flat unleavened bread, a bundle of bitter herbs, delicate ink outlines and watercolor`
- **2.3** `wide view of crowds of pilgrims in colorful ancient robes approaching the stone walls and gates of 1st-century Jerusalem, tents and donkeys outside the walls` + [FESTA]
- **2.4** `side view of a lively ancient caravan on a road: grandparents on donkeys, mothers carrying baskets, fathers talking, children and teenagers running between groups laughing, in the background a 12-year-old boy walking with cousins` + J + [FESTA]

---

### CENA 3 · Ter 12 anos naquela época (1:50 a 2:30)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 3.1 | PC | 20 s | push-in lento | Sinagoga de Nazaré, meninos sentados no chão | J, ME1 (como rabino local) |
| 3.2 | PP | 20 s | fixa | Rosto de Jesus ouvindo, concentrado | J |

- **3.1** `interior of a simple 1st-century stone synagogue in a small village, shafts of light from high windows, an old rabbi reading from an open scroll, five boys sitting cross-legged on the floor listening` + J + ME1 + [FESTA]
- **3.2** `close-up of a 12-year-old boy's face, listening intently, eyes bright with curiosity, soft window light on his cheek` + J

---

### CENA 4 · A festa em Jerusalém (2:30 a 3:20)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 4.1 📱 | PG | 10 s | grua descendo | Jerusalém e o Templo brilhando no monte | — |
| 4.2 | PC | 8 s | travelling | Ruas apertadas, pão, fumaça, cantos | — |
| 4.3 | PC | 10 s | contra-plongée | A família sobe as escadarias do Templo | J, M, Jo |
| 4.4 | PP | 7 s | fixa | Jesus olha para cima, maravilhado: "A casa de Deus…" | J |
| 4.5 | PM | 15 s | montagem de 3 imagens | Refeição em família / oração / Jesus olhando os mestres | J, M, Jo, ME1, ME2 |

- **4.1** `majestic wide view of 1st-century Jerusalem on a hill, the massive Herodian Temple of pale limestone with golden details shining in the sun, city walls and flat-roofed houses below, festive crowds` + [FESTA]
- **4.2** `narrow ancient Jerusalem street crowded with pilgrims, bread ovens with rising smoke, hanging cloth awnings, families singing, warm dust in the air` + [FESTA]
- **4.3** `low angle view of a family of three climbing wide monumental stone stairs toward the Temple gates, crowds around them, immense walls above` + J + M + Jo + [FESTA]
- **4.4** `close-up of a 12-year-old boy looking up in awe, mouth slightly open, golden light reflecting in his eyes, Temple columns blurred above` + J + [TEMPLO]
- **4.5a** `a family sharing a Passover meal at a low table, flatbread, wine cup, lamp light, smiling faces` + J + M + Jo + [FESTA]
- **4.5b** `a father and mother praying with raised hands in a vast stone Temple court among pilgrims` + M + Jo + [TEMPLO]
- **4.5c** `a boy standing behind a stone column, watching a circle of teachers with scrolls under a colonnade` + J + ME1 + ME2 + [TEMPLO]

---

### CENA 5 · A volta para casa (3:20 a 4:10)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 5.1 | PG | 8 s | fixa | Amanhecer, a caravana se organiza fora da cidade | — |
| 5.2 | PM | 12 s | campo e contracampo | Maria: "Cadê o Jesus?" / José aponta para a frente | M, Jo |
| 5.3 | PG | 10 s | travelling se afastando | A caravana parte pela estrada | — |
| 5.4 📱 | PG → PM | 20 s | câmera volta à cidade, push-in | Jesus sozinho nos pátios, ouvindo os mestres | J, ME1, ME2, ME3 |

- **5.1** `dawn outside the walls of ancient Jerusalem, a caravan getting ready: donkeys being loaded, people calling to each other, tents being folded, pink and gold morning sky` + [FESTA]
- **5.2a** `medium shot of a woman tying a sack onto a donkey, turning her head with a slightly questioning look` + M + [FESTA]
- **5.2b** `medium shot of a bearded man smiling reassuringly and pointing toward the front of a caravan in the distance` + Jo + [FESTA]
- **5.3** `wide view from behind of a long caravan leaving along the road, the city of Jerusalem left behind on the hill` + [FESTA]
- **5.4** `inside a vast Temple colonnade, a 12-year-old boy sitting alone near a group of teachers, listening attentively, calm and peaceful, not hiding, soft morning light between columns` + J + ME1 + ME2 + ME3 + [TEMPLO]

---

### CENA 6 · A noite da procura (4:10 a 5:00)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 6.1 | PG | 8 s | fixa | Acampamento ao entardecer, fogueiras | — |
| 6.2 | PM | 12 s | câmera na mão (leve) | Maria pergunta de fogueira em fogueira | M |
| 6.3 | PM | 8 s | fixa | Tia: "Achei que estava com vocês…" | T |
| 6.4 | PP | 10 s | campo e contracampo | Maria e José se olham, a paleta esfria | M, Jo |
| 6.5 📱 | PG | 12 s | fixa, silhueta | Os dois voltam pela estrada sob a lua | M, Jo |

- **6.1** `caravan camp at dusk on a hillside, scattered campfires, tents, families settling for the night, last orange light fading into blue` + [ANGÚSTIA]
- **6.2** `a worried woman walking between campfires, asking a group of relatives, her hand on her chest, firelight on her face` + M + [ANGÚSTIA]
- **6.3** `an older woman by a campfire shaking her head apologetically, concerned expression` + T + [ANGÚSTIA]
- **6.4** `close two-shot of a husband and wife looking at each other with growing alarm, the man firmly holding the woman's hand, cold blue light` + M + Jo + [ANGÚSTIA]
- **6.5** `silhouettes of a man and a woman walking hand in hand back along a lonely road at night under a large full moon, hills in blue darkness` + M + Jo + [ANGÚSTIA]

---

### CENA 7 · Três dias em Jerusalém (5:00 a 5:50)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 7.1 | PC | 10 s | travelling rápido | Mercado lotado, eles perguntam a estranhos | M, Jo |
| 7.2 | PM | 10 s | fixa | Batem à porta de conhecidos | M, Jo |
| 7.3 | PG | 10 s | plongée | Os dois pequenos no meio de uma praça enorme | M, Jo |
| 7.4 | PP | 20 s | push-in muito lento | Rosto cansado de Maria (narração sobre o amor dos pais) | M |

- **7.1** `crowded ancient Jerusalem market, a man and woman pushing through the crowd asking strangers, vendors with baskets of fruit, blurred motion` + M + Jo + [ANGÚSTIA]
- **7.2** `a tired couple knocking at the wooden door of a stone house in a narrow alley, an old man opening it and shaking his head` + M + Jo + [ANGÚSTIA]
- **7.3** `high angle view of a vast stone plaza full of people, a small man and woman standing still in the middle looking around, feeling lost` + M + Jo + [ANGÚSTIA]
- **7.4** `close-up of an exhausted mother's face, eyes red from crying but determined, veil slightly fallen, dim blue light` + M + [ANGÚSTIA]

---

### CENA 8 · O encontro no Templo (5:50 a 7:10) ⭐ cena principal

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 8.1 | PG | 8 s | contra-plongée, a luz volta | O casal exausto sobe as escadarias | M, Jo |
| 8.2 📱 | PC | 12 s | push-in | Círculo de mestres no Pórtico de Salomão, Jesus sentado no chão | J, ME1, ME2, ME3 |
| 8.3 | PM | 8 s | fixa | ME1 pergunta / Jesus responde com respeito | J, ME1 |
| 8.4 | PM | 7 s | fixa | Os mestres se entreolham, admirados | ME1, ME2, ME3 |
| 8.5 | PM | 8 s | fixa | Maria entra no círculo, Jesus se levanta na hora | J, M, Jo |
| 8.6 | PP | 10 s | fixa | Maria: "Filho… por que você fez isso com a gente?" | M |
| 8.7 📱 | PP | 12 s | push-in lento | Jesus: "Não sabiam que eu precisava estar na casa do meu Pai?" | J |
| 8.8 | PM | 15 s | fixa | Silêncio. Os pais não entendem, José põe a mão no ombro de Maria | M, Jo |

- **8.1** `low angle of an exhausted couple climbing the wide stone stairs of the Temple, warm golden light beginning to break through the clouds above them` + M + Jo + [TEMPLO]
- **8.2** `under the grand stone colonnade of Solomon's Porch, a circle of Jewish teachers with prayer shawls sitting on benches, in the middle a 12-year-old boy sitting on the floor like a student with an open scroll on his lap, golden light between columns` + J + ME1 + ME2 + ME3 + [TEMPLO]
- **8.3** `medium shot, an elderly teacher leaning forward asking a question with curiosity, a boy answering respectfully with a thoughtful gesture, open scroll between them` + J + ME1 + [TEMPLO]
- **8.4** `three Jewish scholars exchanging amazed glances, one smiling with admiration, another stroking his beard` + ME1 + ME2 + ME3 + [TEMPLO]
- **8.5** `a mother stepping into a circle of teachers, a boy rising quickly to his feet to meet her, father just behind her, scholars turning their heads` + J + M + Jo + [TEMPLO]
- **8.6** `close-up of a mother speaking to her son, tears in her eyes, relief and hurt mixed, voice trembling but not angry` + M + [TEMPLO]
- **8.7** `close-up of a 12-year-old boy answering his mother with a serene, sincere and loving expression, no arrogance, soft golden backlight` + J + [TEMPLO]
- **8.8** `a mother and father standing silently side by side, puzzled expressions, the father gently placing his hand on the mother's shoulder` + M + Jo + [TEMPLO]

---

### CENA 9 · A virada: a mensagem (7:10 a 8:00) ⭐ clímax

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 9.1 | PC | 15 s | congelada, efeito de esboço | A cena vira desenho em pergaminho (narração: "Pare e pense") | J, M, Jo, ME1 |
| 9.2 | PM | 8 s | fixa | Jesus devolve o rolo ao mestre com uma pequena reverência | J, ME1 |
| 9.3 📱 | PM | 10 s | travelling acompanhando | Jesus pega a mão de Maria e caminha ao lado de José | J, M, Jo |
| 9.4 | PG | 17 s | grua subindo | A família desce as escadarias do Templo, juntos | J, M, Jo |

- **9.1** 📜 `the Temple scene with boy, mother, father and teacher redrawn as an unfinished sepia pencil sketch on parchment, frozen moment, artistic transition`
- **9.2** `a boy respectfully handing back a scroll to an elderly teacher with a small bow, the teacher smiling warmly` + J + ME1 + [TEMPLO]
- **9.3** `a 12-year-old boy taking his mother's hand and walking beside his father, all three together, warm reconciled expressions, Temple colonnade behind` + J + M + Jo + [TEMPLO]
- **9.4** `wide shot from above of a family of three walking down the monumental Temple stairs together among pilgrims, late afternoon golden light` + J + M + Jo + [TEMPLO]

---

### CENA 10 · Nazaré: crescer (8:00 a 8:50)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 10.1 📱 | PM | 12 s | fixa | Oficina: José corrige as mãos de Jesus na plaina, os dois riem | J, Jo |
| 10.2 | PC | 10 s | fixa | Jesus ajuda Maria a carregar água do poço | J, M |
| 10.3 | PP | 10 s | push-in | Jesus lê um rolo à luz de lamparina | J |
| 10.4 | PD | 8 s | fixa | Marcas de altura no batente da porta | — |
| 10.5 | PG | 10 s | fixa | Nazaré ao pôr do sol | — |

- **10.1** `rustic carpenter's workshop in a small village, a father guiding his 12-year-old son's hands on a wooden hand plane, both laughing, wood shavings, tools on the wall, sunbeams` + J + Jo + [NAZARÉ]
- **10.2** `a boy helping his mother carry a large clay water jar from a stone village well, both smiling, other women at the well` + J + M + [NAZARÉ]
- **10.3** `close-up of a boy reading a scroll at night by the light of a small clay oil lamp, peaceful focused face` + J + [NAZARÉ]
- **10.4** `close-up of a wooden doorframe with several carved height marks at increasing heights, warm light` + [NAZARÉ]
- **10.5** `the small hillside village of Nazareth with flat-roofed stone houses at sunset, smoke from cooking fires, olive groves` + [NAZARÉ]

---

### CENA 11 · Fechamento (8:50 a 9:40)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 11.1 | PC | 15 s | fixa | Pergaminho com três ícones que aparecem um a um | — |
| 11.2 | PC | 20 s | fixa | Pergaminho limpo para o versículo (texto na edição) | — |
| 11.3 | PM | 15 s | fixa | Ilustração acolhedora: adolescente conversando com um adulto | — |

- **11.1** 📜 `three hand-painted icons in a row on parchment: an ear, a speech bubble, two clasped hands, simple warm sepia and gold watercolor`
- **11.2** 📜 `clean aged parchment with a subtle olive branch border, empty center for a verse`
- **11.3** `a modern-neutral but timeless painterly illustration of a teenager sitting on a bench talking with a kind adult who listens attentively, soft warm light, reassuring mood` + [NAZARÉ] *(sem roupas de época, para conectar com o presente)*

---

### CENA 12 · Encerramento (9:40 a 10:00)

| # | Plano | Duração | Câmera | Ação | Personagens |
|---|---|---|---|---|---|
| 12.1 📱 | PM → PG | 15 s | dolly se afastando | Pela janela, a família janta junta e ri; a câmera se afasta até o céu estrelado | J, M, Jo |
| 12.2 | — | 5 s | fixa | Créditos: "Lucas 2:41-52" | — |

- **12.1** `view through a small window of a stone house at night, a family of three eating together at a low table and laughing by lamplight, starry night sky above the village` + J + M + Jo + [NAZARÉ]
- **12.2** `deep blue night sky full of stars over dark hills, space for credits`

---

## 5. Resumo de produção

| Item | Quantidade |
|---|---|
| Fichas de personagem | 7 (J, M, Jo, ME1, ME2, ME3, T) |
| Planos 16:9 | 50 (53 imagens contando as variações a/b/c) |
| Planos para redes 9:16 (📱) | 10 |
| Planos com estilo documentário 📜 | 5 |
| Cenários recorrentes | Estrada/caravana · Jerusalém (ruas e mercado) · Templo (escadarias e Pórtico de Salomão) · Acampamento · Sinagoga · Casa e oficina em Nazaré |

**Ordem sugerida:** fichas de personagem → planos da cena 8 (a mais importante, para validar o visual) → cenas 9 e 10 → o resto.

**Para animar:** depois de aprovar as imagens, cada plano pode virar um clipe curto de imagem para vídeo (movimentos sutis: cabelo, tecido, poeira, fogo, câmera lenta) seguindo a coluna "Câmera".
