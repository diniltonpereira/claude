# Montagem do filme

`na-casa-do-meu-pai-leve.mp4` é o filme pronto: 1920×1080, 24 quadros/s, cerca de 10 minutos,
com narração, falas, trilha, cartelas de texto e créditos. É a versão comprimida (menos de 100 MB)
para assistir, compartilhar e guardar no repositório.

`na-casa-do-meu-pai.srt` tem as legendas em português, sincronizadas com as falas. Ative no player
ou envie junto ao publicar (YouTube aceita o arquivo direto).

## Como refazer

```bash
cd montagem
python3 montar.py            # reaproveita os planos já renderizados em segmentos/
python3 montar.py --refazer  # renderiza todos os planos de novo
python3 montar.py --so-timeline  # só recalcula a linha do tempo e as legendas
```

Precisa de Python 3 com Pillow e de ffmpeg. A versão de alta qualidade (`na-casa-do-meu-pai.mp4`,
cerca de 380 MB) é gerada na hora e não vai para o repositório, porque passa do limite do GitHub.

## O que o script faz

1. **Cartelas** (`cartelas/`): escreve os textos sobre as imagens: título (1.4), as três atitudes
   (11.1), o versículo (11.2) e os créditos (12.2).
2. **Linha do tempo** (`timeline.json`): cada plano dura o tempo do storyboard; cada fala começa no
   plano ligado a ela (lista `ANCORAS`); se uma fala não termina a tempo, o plano espera.
3. **Movimento de câmera** nas imagens paradas (aproximar, afastar, deslizar, subir), seguindo a
   coluna "Câmera" do storyboard. Todos os planos com cena usam clipes animados (`imagens/clipes/`); ficam parados só título, mapa, 2.2, 9.1, 10.4, 4.5b e as cartelas.
4. **Transições**: fusão de 0,6 s entre planos e passagem pelo preto entre cenas.
5. **Som**: tema principal nas cenas 1 a 5 e 8 a 12, faixa de angústia nas cenas 6 e 7; a música
   abaixa sozinha quando alguém fala; volume final normalizado em -16 LUFS (padrão de internet).

Para mudar o tempo de um plano ou o ponto em que uma fala entra, edite `PLANOS` ou `ANCORAS`
em `montar.py` e rode de novo.
