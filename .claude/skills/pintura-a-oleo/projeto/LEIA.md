# Imagens da Tradução Pública

Os códigos que pintaram a capa e os azulejos, com o motor da época, para refazer cada imagem igual. Para imagens novas, siga o [procedimento da skill](../SKILL.md).

```sh
python3 exemplos/mar.py capa.png             # a capa: o mar aberto (Êxodo 14)
python3 exemplos/mar_celular.py celular.png  # a mesma cena em pé, para celular
python3 exemplos/capa.py dia cidade.png      # a cidade no monte; ou: noite
python3 exemplos/azulejos.py pasta/          # faixa que se repete e vinheta de capítulo
```

Em `mar.py` e `mar_celular.py`, um último número muda o tamanho: `.3` serve de estudo.

## Identidade da Tradução Pública

- **Cores:** azul-cobalto `#17328a`, `#2f5cc4`, `#8fb0ec`; esmalte `#f3f7ff`; luz creme `#fff1d6`. O âmbar `#ffc774` aparece só nas janelas à noite e nos sinais de nota.
- **Ornamento:** azulejo pintado, em faixa ou como moldura do número do capítulo.
- **Forma da casa:** a pétala do azulejo, com dois cantos redondos (cima à esquerda, baixo à direita) e dois quase retos. Está na letra, nos botões e na logo.
- **Letra:** [TP Sans](../../../../identidade/letra/), moderna e sem serifa. A pintura é artística; a letra é limpa.
- **Logo:** livro aberto feito de duas pétalas e o sol em cima, em duas cores, em [`identidade/logo/`](../../../../identidade/logo/). Os arquivos com "clara" são para fundo escuro.

## Origem

O código foi escrito do zero para este projeto e segue a licença dele (CC0). As ideias gerais vêm da pintura por camadas de Hertzmann (1998) e da leitura de skills abertas de pintura por código: [claude-painting-skill](https://github.com/bosphorify/claude-painting-skill), [oil-paint-agents](https://github.com/halfprice06/oil-paint-agents), [claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill) e [code-painter](https://github.com/Kanji-Miyatani/code-painter).
