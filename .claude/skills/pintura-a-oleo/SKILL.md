---
name: pintura-a-oleo
description: Pinta imagens com aparência de tinta a óleo só com código (Python), sem gerador de imagens, em qualquer tema, paleta e proporção. Use sempre que pedirem um quadro, uma pintura, uma capa, uma ilustração, um fundo, um papel de parede, um banner, um ornamento ou uma borda pintada, uma arte com pinceladas ou "cara de pintura", mesmo que não digam "a óleo"; para transformar em pintura uma imagem de referência da pessoa; e para uma animação curta em ciclo em que água, céu, fogo ou capim de um quadro pintado se movem. Não use para foto realista, retrato de perto, logotipo vetorial, gráfico ou diagrama.
---

# Pintura a óleo por código

A qualidade não vem do pincel, vem do que se pinta. Os melhores quadros daqui nasceram todos do mesmo jeito: uma cena com **espaço de verdade**, iluminada por **um sol só**, julgada antes de receber tinta, e depois coberta de pinceladas que diminuem com a distância. Siga esse caminho sempre. Quando ele foi pulado e as folhas, flores e aves foram carimbadas uma a uma num fundo plano, o resultado foi recusado: "muito artificial".

## Preparar

```sh
python3 scripts/verifica.py      # diz o que falta e como instalar
pip install numpy numba Pillow   # o ffmpeg só faz falta para salvar .mp4
```

Copie `scripts/` para a pasta de trabalho se a da skill for só de leitura. Em máquina ocupada, use `NUMBA_NUM_THREADS=1`.

## O procedimento

Leia [references/procedimento.md](references/procedimento.md) antes do primeiro quadro: traz cada passo com os números usados.

1. **Uma frase.** O que acontece, de onde vem a luz, onde fica a calma. Uma cena pequena que conta algo (alguém pescando, um povo passando) dentro de um lugar grande.
2. **Olhe um mestre.** Rode o mais parecido da tabela abaixo em tamanho de estudo e abra a imagem. É a régua. Parta do código dele, não de uma folha em branco.
3. **Monte a cena no espaço,** em metros, com câmera, horizonte e sol. Mata, árvores, margem e água: `natureza.py`. Barco, casa, pedra, objeto, dunas: `maquete.py`. Onda, montanha ao longe, céu: função no guia.
4. **Olhe a maquete iluminada, sem tinta** (`guia` nos exemplos). Mais da metade das correções é feita aqui, e cada volta custa segundos. Só passe adiante se ela já emociona pequena.
5. **Pinte com `c.pinta_espaco`** em tamanho de estudo (1500 a 1900 px).
6. **Olhe, escreva os três piores defeitos, corrija, repita.** De quatro a oito voltas é o normal. Recorte também a 100%.
7. **Ponha ao lado do mestre.** Se o seu parece desenho e o outro parece quadro, volte ao passo 3; pincel não conserta isso.
8. **Tamanho final** (4200 px) e recortes a 100% do foco, de uma borda e de um canto. Só então entregue.

## Os mestres

| Arquivo | O que ensina |
|---|---|
| `exemplos/mestres/travessia.py` | O melhor de todos. Paredes de água, corredor de luz, multidão ao longe, pedra em contraluz |
| `exemplos/mestres/barco_de_pesca.py` | Objeto com volume e sombra, vela, rede, mar com caminho de sol |
| `exemplos/mestres/igarape.py` | Mata fechada com muitas cores, névoa, reflexo, canoa no brilho |
| `exemplos/lago_da_serra.py` | O caminho inteiro em poucas linhas, comentado. Bom ponto de partida |
| `exemplos/natureza_morta.py` | Objetos de perto, pela maquete |
| `exemplos/cachoeira.py` | Formato em pé (9:16) e, com saída `.mp4` ou `.webp`, o ciclo animado. Veja nele a animação; para a pintura em si, a régua são os mestres |
| `exemplos/faixa_ramos.py` | Ornamento que se repete sem emenda (aqui o desenho é plano de propósito) |

Uso: `python3 exemplos/nome.py saida.png [largura]`. Em `travessia` e `barco_de_pesca`, o segundo número é a escala: `.35` para estudo, `1` para 4200 px. Não entregue um exemplo no lugar do que pediram.

## O que os mestres têm em comum

- **Uma massa escura, grande e calma,** que ocupa de um terço a metade do quadro.
- **Um clarão só,** fora do centro, e o ponto de maior contraste junto dele.
- **O caminho da luz:** ela cai na água, no chão ou na parede e leva o olho até a cena.
- **Uma família de cores manda;** as outras aparecem onde a luz bate. "Muita cor" quer dizer cores variadas *na luz*, e não cor forte por toda parte.
- **Contraluz:** borda acesa, frente em sombra colorida, névoa clara ao longe.
- **Assimetria.** Nada espelhado dos dois lados.
- **Nitidez só no foco.** O resto é mancha com direção.
- **Gente pequena,** de costas ou de lado, ocupada com alguma coisa.

## Nunca

- **Carimbar formas:** folha por folha, flor por flor, pena por pena. É o que mais denuncia computador. Folha é toque no espaço, sombreado pelo sol, e some dentro da pincelada.
- **Gente grande e lisa.** Acima de uns 8% da largura vira boneco 3D. Afaste, ponha num barco, ou deixe só a silhueta. Retrato de perto não sai bem: avise e proponha a pessoa no cenário.
- **Moldura simétrica** de árvores e folhas nos dois lados, com o assunto no meio.
- **Contorno e brilho iguais em tudo.** Cor saturada na sombra.
- **Passar ao tamanho final para consertar composição.**

## Outros caminhos

- **Capa, azulejos, cores e logo da Tradução Pública:** [projeto/LEIA.md](projeto/LEIA.md).
- **Imagem de referência da pessoa:** `python3 scripts/pintar.py referencia.png quadro.png --largura 2400 --solto 1.2`. Use só imagem que ela possa usar.
- **Capa com título:** reserve a área calma já na maquete e meça com `python3 scripts/prova.py quadro.png prova.png --titulo "Título" --onde .06,.3 --cor "#ffffff"`.
- **Recortes a 100%:** `python3 scripts/prova.py quadro.png prova.png --recorte .6,.4 --recorte .2,.8`.
- **Funções:** [references/funcoes.md](references/funcoes.md). **Cor e luz:** [references/cor-e-luz.md](references/cor-e-luz.md). **Defeitos e correções:** [references/licoes.md](references/licoes.md).

## Animação

Um ciclo de 4 a 10 segundos em que **a tinta escorre no lugar**: água, céu, fogo, capim, bandeira. Leia [references/animacao.md](references/animacao.md) antes. Em resumo, o método precisa de um quadro pintado por código com `registra=True`, de um mapa do que se move e de um rumo com sentido. Não faz gente andar, câmera girar nem objeto mudar de lugar, e cada fotograma é pintado de novo: cerca de 1 segundo por fotograma a 540 px de largura, e bem mais em tamanho grande.

## Honestidade

- **Diga que é arte feita por código.** Nunca diga ou insinue que uma pessoa pintou o quadro, nem assine por alguém.
- **Não imite artista vivo pelo nome.** Se pedirem "no estilo de" alguém vivo, traduza para qualidades: luz, paleta, tamanho da pincelada, tema. Movimentos e épocas podem servir de referência.
- **Conte os limites** que ficaram visíveis no resultado.
