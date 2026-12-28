---
name: pintura-a-oleo
description: Pinta imagens com aparência de tinta a óleo usando só código (numpy), sem gerador de imagens. Use para criar ou refazer a capa, ilustrações e azulejos da Tradução Pública, ou quando pedirem um quadro, uma paisagem ou um ornamento pintado.
---

# Pintura a óleo

O quadro é feito de milhares de pinceladas. Cada uma tem cerdas, carga de tinta e relevo; a luz entra só no fim.

```sh
pip install numpy pillow numba
python3 exemplos/mar.py capa.png             # a capa: o mar aberto (Êxodo 14)
python3 exemplos/mar_celular.py celular.png  # a mesma cena em pé, para celular
python3 exemplos/capa.py dia cidade.png      # a cidade no monte; ou: noite
python3 exemplos/azulejos.py pasta/          # faixa que se repete e vinheta de capítulo
```

Um terceiro número muda o tamanho: `mar.py teste.png .3` serve de estudo rápido. A mesma semente dá sempre o mesmo quadro.

## Como pintar

1. **Decida a cena em uma frase:** o que se olha primeiro, de onde vem a luz e onde fica o espaço calmo para o título.
2. **Monte o plano:** uma imagem de cores lisas (`plano`) e um mapa de direções (`ang`). Céu, montes e água entram aqui. O plano não é o quadro, é o guia.
3. **Pinte do pincel grande ao pequeno** com `Tela.camada`. Cada camada só toca onde a tela ainda está diferente do plano. Pincel fino, só no ponto de interesse.
4. **Acrescente à mão** o que tem forma própria (casas, árvores, ondas, capim), de trás para a frente.
5. **Ilumine** com `Tela.luz` e salve.
6. **Olhe e corrija:** o quadro inteiro primeiro, depois recortes. Escolha os três piores defeitos e refaça.

## Ferramentas de `tinta.py`

| Função | Para quê |
|---|---|
| `Tela.camada` | Cobrir áreas seguindo o plano e a direção |
| `Tela.pincelada` | Um gesto. `ponta`: 0 chato, 1 redondo, 2 que afina no fim |
| `Tela.placa` | Encher uma forma com espátula, sem passar da borda |
| `mistura` | Misturar pigmentos sem clarear como luz |
| `nuvem`, `curva`, `mascara`, `borra` | Ruído, curvas suaves, recortes, desfoque |

## O motor novo: `oleo.py` e `cena3d.py`

A capa usa o motor novo; a cidade e os azulejos usam só `tinta.py`.

- **`oleo.py`:** o pincel entra redondo e falha no fim, cada cerda tem a própria cor e arrasta a tinta molhada. As pinceladas são longas e curvas.
- **`cena3d.py`:** uma maquete simples que dá perspectiva, sombra e reflexo. Serve só de guia; o que se vê é tinta.
- **Plano aberto:** gente pequena, resolvida em poucas pinceladas, sem rosto nem dedos. Figura grande fica com cara de boneco 3D.

## O que deixa natural

- **Nada reto, nada igual.** Parede entorta, janela não alinha, telhado varia. Sorteie tamanho, espaço e inclinação.
- **Árvore cresce.** Tronco torto que se divide; uns galhos sobem, outros pendem. A folha nasce no ramo, e entre as copas passa céu. Bola de folhas sobre um palito não serve.
- **Agrupe e deixe falhas.** Capim em touceiras, moitas em grupos, sulcos interrompidos.
- **Tinta grossa na luz, fina na sombra.** Relevo igual em tudo parece plástico.
- **Longe é mais claro e mais azul.** Contraste forte, só perto ou no ponto de interesse.

## O que faz a cena ter sentido

- **Tudo tem começo e fim.** O rio nasce longe e corre pelo vale; o caminho vem de quem olha, cruza a ponte e chega à porta da cidade.
- **Uma luz só.** Toda sombra foge do sol, é macia e nasce no pé da coisa. O lado claro fica sempre virado para ele.
- **Cada coisa no seu lugar.** Oliveira no terraço, junco na margem, pedra na beira. Nada cresce em cima do caminho.
- **A mão segue a forma.** Muro e relva acompanham a curva do morro; no caminho, a pincelada vai no rumo de quem anda; na água, é deitada.
- **A água devolve o céu:** clara debaixo do sol, azul longe dele, escura junto da margem. Ao longe, quase da cor do monte.
- **Vida pequena.** Um pastor, umas ovelhas, pássaros. Poucos e na escala certa.

**Referências:** oliveiras de Van Gogh ([Edimburgo](https://www.nationalgalleries.org/art-and-artists/4971/olive-trees-1889), [MoMA](https://www.moma.org/collection/works/80013)); terraços da Judeia ([Antiquity](https://antiquity.ac.uk/projgall/gadot346)); reflexos na água ([Creative Bloq](https://creativebloq.com/features/10-tips-for-painting-vibrant-water)).

## Defeitos comuns

| Defeito | Correção |
|---|---|
| Azul acinzentado e sujo | Clarear com azul claro. Creme, só perto do sol |
| Parece costura ou pontilhado | Trocar pontos iguais por traços longos com falhas |
| Copa de algodão | Menos folhas claras; massa escura por baixo |
| Forma dura, de computador | `torto`, cores vizinhas soltas e `molha` por volta de .3 |
| Rio distante vira mancha escura | A cor da margem cobriu tudo; ao longe, só a cor clara |
| Relva parece trançada | Um só vento: direção do terreno, com pouca variação |
| Folhas parecem neve ou cacos | Folha estreita e redonda na ponta; creme só na borda do sol |
| Pontinhos brancos numa curva | Pincel largo demais para a curva |

## Identidade da Tradução Pública

- **Cores:** azul-cobalto `#17328a`, `#2f5cc4`, `#8fb0ec`; esmalte `#f3f7ff`; luz creme `#fff1d6`. O âmbar `#ffc774` aparece só nas janelas à noite e nos sinais de nota.
- **Ornamento:** azulejo pintado, em faixa ou como moldura do número do capítulo.
- **Forma da casa:** a pétala do azulejo, com dois cantos redondos (cima à esquerda, baixo à direita) e dois quase retos. Está na letra, nos botões e na logo.
- **Letra:** [TP Sans](../../../identidade/letra/), moderna e sem serifa. A pintura é artística; a letra é limpa.
- **Logo:** livro aberto feito de duas pétalas e o sol em cima, em duas cores, em [`identidade/logo/`](../../../identidade/logo/). Os arquivos com "clara" são para fundo escuro.

## Origem

O código foi escrito do zero para este projeto e segue a licença dele (CC0). As ideias gerais vêm da pintura por camadas de Hertzmann (1998) e da leitura de skills abertas de pintura por código: [claude-painting-skill](https://github.com/bosphorify/claude-painting-skill), [oil-paint-agents](https://github.com/halfprice06/oil-paint-agents), [claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill) e [code-painter](https://github.com/Kanji-Miyatani/code-painter).
