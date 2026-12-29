# Lições de composição e de mão

Vieram de muitos quadros refeitos com este motor. Leia quando a cena não convencer.

A ordem completa do trabalho está em [procedimento.md](procedimento.md).

## O estudo pequeno

Um estudo ruim não melhora ao crescer. Refazer a composição custa segundos no pequeno e muitos minutos no grande.

## Composição

- **Um ponto de interesse.** O maior contraste e o único pincel miúdo ficam nele.
- **Tudo tem começo e fim.** O rio nasce longe e passa; o caminho vem de quem olha e chega a algum lugar.
- **Moldura escura, fundo claro** (ou o contrário) dá profundidade sem esforço.
- **Longe é mais claro, mais frio e mais mole.** O preto só aparece perto.
- **Faixas do terreno** se cobrem de trás para a frente, cada uma com contorno irregular e um fio de luz na borda.
- **Vida pequena:** umas pessoas, uns pássaros. Poucos e na escala certa.

## Figuras

- **Plano aberto.** Pessoas pequenas, de 1% a 8% da largura, de costas ou de lado, em gestos simples.
- **A silhueta conta tudo:** roupa, chapéu, inclinação do corpo, o que carrega. Sem rosto, sem dedos.
- **Todas na mesma perspectiva.** Escreva uma função da altura conforme o y do pé, com base na linha do horizonte. Se quem olha está em pé no mesmo chão, as cabeças ficam perto dela.
- **Grupos soltos,** de dois a cinco, com vazios entre eles. Fileira igual parece carimbo.
- **Uma roupa de cor forte,** e as outras discretas: o olho vai a ela.
- **Sombra e reflexo no chão** seguram a figura; sem isso ela flutua.
- **O que não serve:** figura grande feita de cápsulas ou superfícies lisas. Fica um boneco 3D de perto, e pincelada por cima não resolve. Se a cena depende de um rosto, este método é o errado.

## A mão

| Coisa | Direção da pincelada |
|---|---|
| Céu | O vento: curvas longas e suaves, mais deitadas perto do horizonte |
| Água parada | Deitada, com pouca variação |
| Onda, queda d'água | Ao longo da correnteza |
| Morro, estrada | A inclinação do terreno; a estrada, no rumo de quem anda |
| Tronco, muro | Em pé, ou ao longo da peça |
| Fruta, jarro | Em volta da forma (`rumo` com a tangente da maquete) |
| Pedra | Planos curtos, cada um virado para um lado |
| Folhagem | Curta e solta, da sombra para a luz |

- **Casa pequena vai no guia**, com `c.forma`: um plano no sol, um na sombra, telhado. Depois, só os acentos por cima. Parede feita de riscos paralelos parece cerca.
- **Árvore cresce.** Tronco torto que se divide; ramos que afinam até a ponta (`forma=2`). Entre as copas passa céu. Bola de folhas sobre um palito não serve.
- **Capim e trigo:** longe, mancha deitada; no meio, fios; perto, hastes em touceiras. Sem linha reta entre um e outro.

## Defeitos comuns

| Defeito | Correção |
|---|---|
| Porta, janela ou manga com barra em dentes | Toque pequeno com `forma=0`; use `forma=3`, de ponta limpa |
| Folhas em forma de leque | Use `forma=1`, que afina nas duas pontas |
| Forma dura, de computador | Entorte com `ruido`, solte cores vizinhas (`quebra`), `molha` perto de .3 |
| Parece costura ou pontilhado | Menos toques iguais; traços mais longos, com falhas |
| Copa de algodão | Massa escura por baixo, poucos claros só no lado da luz |
| Folhas soltas no céu ou na água | O mapa da folhagem não chega a zero; corte com `mapa *= mapa > .15` |
| Estrada ou tronco com cara de cano | Sombra lateral forte demais; use sulcos, falhas e mato na beira |
| Brilhos aos pares parecem olhos | Um brilho só, comprido, no lado da luz, com `molha` perto de .5 |
| Objeto torneado, liso | `facetas` na normal, para dar planos |
| Tudo estourado no claro | O tom do guia não deve passar de .93; deixe o branco para os toques finais |
| Pincelada longa que some no meio | A tinta acaba; divida em trechos ou use `molha` baixo e `seca=0` |
| Pontinhos brancos na curva | Pincel largo demais para ela |
| Riscos por cima da árvore | Ordem dos toques: o que está atrás vem antes |
| Folhagem com cara de cabelo ou lã | `curta=1` ali e direção quase ao acaso |
| Ave, palmeira ou flor parece adesivo | Menos toques, cor puxada para a do fundo, `molha` perto de .25, pé escondido |
| Reflexo como espelho | Quebre na horizontal e escureça perto de quem olha |

## Capa e fundo com texto

- **Reserve o lugar do texto no guia,** antes de pintar: área calma, uma cor só, longe do foco.
- **Meça** com `prova.py --titulo`. Alvo no pior trecho: 3 para título grande, 4,5 para letra miúda.
- **Se faltar contraste,** escureça ou clareie a área no guia e pinte de novo. Faixa translúcida por cima desfaz a pintura; é o último recurso.
- **Corte em mais de uma proporção?** Teste os recortes no estudo. Para celular, monte uma cena em pé própria; recortar a deitada quase sempre perde o foco.
- **Letra limpa.** A imagem já é artística; não pinte o texto.
