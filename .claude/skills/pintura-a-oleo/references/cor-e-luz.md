# Cor e luz

A paleta é escolhida para cada trabalho. Não há cor padrão: se duas cenas seguidas saíram parecidas, mude a família dominante.

## Montar a paleta

- **Três papéis obrigatórios:** `luz` (o claro da cena, nunca branco puro), `sombra` (com cor, nunca cinza ou preto) e `escuro`.
- **Uma família manda** (uns 70% da tela), outra a contraria (uns 25%), e o acento aparece em poucos toques.
- **Luz quente pede sombra fria,** e luz fria pede sombra quente.
- **Fundo da tela contrário à cena:** ele aparece nas falhas do pincel e dá vida. Terra sob mata verde, ferrugem sob trigo e céu.
- **Se há marca ou site,** tire dali a dominante ou o acento, e não a paleta inteira.

Pontos de partida, para adaptar:

| Clima | Luz | Dominante | Contraste | Acento |
|---|---|---|---|---|
| Fim de tarde | `#ffe9b8` | ouro, trigo | lilás, azul baixo | telha |
| Inverno | `#fdf1dc` | gelo, cinza azulado | palha | vermelho |
| Mata | `#f7f6d8` | verdes escuros | água turquesa | flor laranja |
| Interior, vela | `#ffd9a0` | terra, vinho | verde garrafa | limão |
| Deserto ao meio-dia | `#fff4dc` | areia, osso | violeta das sombras | turquesa |
| Noite na cidade | `#ffd48a` | azul petróleo | âmbar molhado | neon rosa |
| Névoa da manhã | `#f4efe6` | cinzas rosados | verde água | nenhum |

## Luz

- **Decida de onde vem** e escreva como ponto ou direção no código. Tudo a consulta: lado claro, sombra, borda acesa.
- **Rampa, não brilho.** Faça um mapa de tom de 0 a 1 e passe por `c.rampa(tom, (escuro, ..., claro))`. A cor muda junto com a claridade; multiplicar por um número deixa a sombra morta.
- **Três níveis bastam:** um claro, um médio e um escuro que se leem de longe.
- **Clarão:** a cor passa de quente a neutra em volta dele; o ponto mais claro é pequeno.
- **A água devolve o céu:** clara sob o clarão, escura junto da margem.
- **A luz bate de volta:** a mesa clareia a fruta por baixo, a neve clareia a parede.

## Misturar

- `lerp` mistura como luz. `mistura(a, b, t)` mistura como tinta: azul com amarelo puxa ao verde.
- `c.quebra` solta manchas de outra cor sem mudar a claridade. É o jeito mais rápido de tirar o ar de cor chapada: use duas ou três cores, com força de .25 a .5.
- **Cor suja** vem de clarear com cinza ou de misturar complementares por igual. Clareie com a cor da luz.
