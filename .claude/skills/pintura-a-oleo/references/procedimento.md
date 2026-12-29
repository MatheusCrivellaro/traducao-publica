# O procedimento, passo a passo

Reconstruído dos quadros que deram certo (`exemplos/mestres/`). A travessia e o barco levaram umas oito voltas cada; o igarapé, dez. O que melhorou o quadro em cada volta quase nunca foi o pincel.

## 1. A cena no espaço

Tudo em metros, com quem olha na origem. Decida três números antes de qualquer coisa:

- **Altura do olho.** 2 a 3 m põe quem olha dentro da cena. 6 m, como na travessia, mostra a multidão inteira.
- **Horizonte.** Entre .33 e .52 da altura. Alto mostra água e chão; baixo dá altura a mata, onda e parede.
- **Sol.** Quase sempre à frente de quem olha (contraluz), baixo, a um terço do quadro. Escreva a direção uma vez; céu, sombra, borda acesa, névoa e reflexo leem a mesma variável.

**`natureza.py`** (mata, árvore, palmeira, capim, troncos, água): `N.tom` cria a escala de cada material, da sombra à luz, com cinco ou seis cores. `N.arvore`, `N.palmeira`, `N.massa` e `N.galho` plantam. `N.olha` devolve a cena com sol, sombra, céu refletido, névoa e raios. Gente e canoa pequenas também se fazem com `N.galho`; assim ganham luz e reflexo certos sem esforço.

**`maquete.py`** (barco, casa, pedra, duna, pano): raios contra sólidos. `bonecos.py` tem pessoa, camelo, ovelha e burro, **só para ver de longe**. Pedra leva `facetas`; pano leva pregas na cor, com um seno torto.

**Função no guia** (parede de água, montanha, céu): cor calculada por ponto. Use `c.fios` para o que escorre.

## 2. A luz

- Sombra nunca é preta: é a cor fria da cena, escura. Luz é quente. O meio é a cor da coisa.
- Rampa por material: a cor muda junto com a claridade. Não multiplique uma cor por um número.
- Borda acesa: no contraluz, o lado virado para o sol ganha um fio claro.
- Longe clareia e puxa para a cor do ar. Perto do sol o ar é quente; longe dele, frio.
- Água: repete a cena de cabeça para baixo, quebrada, mais escura perto de quem olha. A luz refletida fica um pouco mais dourada que o céu.
- No fim, **escureça o lado calmo e a base** (uns 20 a 30%). Isso sozinho junta o quadro.

## 3. Julgar a maquete

Abra a imagem sem tinta e pergunte:

1. De longe, em miniatura, dá para dizer o que é?
2. O olho vai direto para a cena pequena?
3. Existe uma massa escura grande? Existe silêncio?
4. Há variação de tamanho, ou tudo tem o mesmo passo?
5. Alguma coisa parece colada por cima?

Defeitos que apareceram aqui e a correção:

| Defeito | Correção |
|---|---|
| Tudo cinza, lavado | Menos `densidade` e `raios`; escureça as sombras |
| Copas como sombrinhas | `copa` menor (.3 a .5), `achata` maior, mais `gomos` |
| Parede de moitas igual | Menos moitas perto, árvores de alturas diferentes, vãos |
| Folhas enormes na frente | Afaste a folhagem ou diminua `folha` |
| Sol estourado | Baixe os tons mais claros da rampa do céu; deixe o branco para o disco |
| Cena no meio | Mude `centro` e leve o rio, a estrada ou a luz para um terço |
| Gente grande | Afaste para 25 m ou mais |

## 4. A tinta

`c.pinta_espaco(ref, ang, tam, foco, obj, areas, curta, sol, gotas)` repete a ordem de pincéis dos mestres:

| Demão | Largura | Onde |
|---|---|---|
| Mancha rala do guia desfocado | tudo | tira a tela nua |
| 1 | .022 | tudo, menos figuras |
| 2 | .0125 | tudo |
| 3 | .0068 | tudo |
| 4 | .0038 | onde `foco` passa de .18 |
| 5 | .0020 | foco forte e figuras, com recorte |
| 6 | .0011 | só figuras, recorte total |

Cada demão só toca onde a tela ainda difere do guia. Os mapas:

- **`tam`**, tamanho do pincel: 1 perto, .3 a .35 ao longe. É o que dá profundidade à tinta.
- **`foco`**: a cena pequena vale 1, o clarão .8, o resto da matéria perto de .3, o canto calmo 0.
- **`obj`**: figuras, barco. Contorno nítido e pincel fino.
- **`areas`**: números diferentes para céu, água, faixas de distância e cada figura, para a tinta não vazar.
- **`curta`**: 1 em folhagem e multidão (pincelada batida); 0 em água, céu e pano (pincelada que corre). Folha com pincelada longa vira cabelo.
- **`ang`**: água deitada; céu girando em volta do sol, com ruído para não virar alvo; folhagem quase ao acaso; capim em pé; pano e onda no sentido da queda.

## 5. Os últimos toques

Poucos, e só depois das demãos: lampejos na água (`gotas`), disco do sol em tinta grossa (`sol`), cordas, rede, espuma, três a cinco aves pequenas. Ave ao longe são uns oito toques: corpo e cauda num traço, asa da frente larga, asa de trás curta, em alturas de batida diferentes. Misture a cor com a do fundo (`molha` perto de .25); cor pura salta como adesivo. Esconda o pé de tudo que nasce do chão.

## 6. Voltas

Em cada volta, três defeitos, do maior para o menor: composição, luz, forma, cor e, por último, pincel. Compare com o mestre na mesma largura. Pare quando os recortes a 100% parecerem tinta e a miniatura contar a história.
