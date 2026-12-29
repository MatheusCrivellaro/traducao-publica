# Funções

Medidas em larguras de quadro: x de 0 a 1, y de 0 (alto) a `c.alt` (baixo). Ângulos em radianos, com y para baixo: 0 é deitado, positivo desce para a direita, `pi/2` é em pé. Mapas têm o tamanho do guia, `(c.h, c.w)`, o mesmo de `c.X` e `c.Y`.

## cena.py

`Cena(largura, alt, paleta, fundo="sombra", semente=1, registra=False)`: `alt` é altura dividida por largura. A mesma semente dá sempre o mesmo quadro. `registra=True` guarda as pinceladas, para animar.

### Montar o guia

| Função | Para quê |
|---|---|
| `c.c(nome)` | Cor da paleta, como vetor de 0 a 1. Onde se pede cor, vale o nome ou o vetor |
| `c.cheio(cor)` | Guia de uma cor só |
| `c.rampa(t, tons)` | Mapa de 0 a 1 vira cor, pela escala de tons |
| `c.ruido(tam, oit, sem, est)` | Manchas suaves. `est=(3, 1)` as deita, `(1, 3)` as põe em pé |
| `c.linha(tam, oit, sem)` | Ruído por coluna, para horizontes |
| `c.fios(ang, grao, comp, sem)` | Fios que escorrem pelas direções: céu, água, seara, veio de madeira |
| `c.desfoca(mapa, r)` | Amacia |
| `c.quebra(ref, [(cor, min, max, força)])` | Solta outra cor nas claridades de min a max |
| `c.forma(pontos)` | Máscara de um polígono |
| `c.foco((x, y, raio), ..., base=.12)` | Mapa de detalhe para `fino` |
| `lerp(a, b, t)` | Mistura cores por um mapa |
| `liso(a, b, x)` | Degrau macio: 0 em a, 1 em b. Com a maior que b, desce |

Para cobrir com uma forma: `ref = np.where(mascara[..., None], nova_cor, ref)` e o mesmo com `ang`.

### Pintar

- `c.pinta(ref, ang, fino, solto=1, demaos=DEMAOS, areas=None)`: cinco demãos, do pincel largo ao miúdo. Cada uma só toca onde a tela ainda difere do guia. `solto` maior dá quadro mais bruto. `areas`, mapa de inteiros (por exemplo o material da maquete), segura bordas entre objetos. Para mudar os pincéis, passe outra lista `demaos`; o formato está no alto do arquivo.
- `c.pinta_espaco(ref, ang, tam, foco, obj, areas, curta, sol, gotas)`: **o caminho principal.** A ordem de pincéis dos mestres, para guias com luz e profundidade. Mapas explicados em [procedimento.md](procedimento.md).
- `c.toque(pontos, largura, cor, cor2=None, forma=0, ...)`: uma pincelada. `forma`: 0 chata e falhada, 1 afina nas duas pontas, 2 afina no fim, 3 chata de ponta limpa. Use 0 no que é largo e solto; 3 em coisa pequena: porta, janela, roupa.
  - `molha`: quanto pega da tinta de baixo (.02 cobre, .5 funde).
  - `seca`: quanto falha no fim. `relevo`: espessura. `opac`: cobertura. `var`: variação da cor.
- `c.folhagem(mapa, n, tam, claros, luz, rumo)`: massa de folhas da sombra para a luz.
- `c.sorteia(mapa, n)`: pontos ao acaso com a densidade do mapa. Use isto, e não índices de pixel, para que o estudo e o final saiam iguais.
- `gente(c, x, y, altura, roupa, manto, chapeu, luz, olha, pose, saia, ...)`: pessoa ao longe. Poses: anda, corre, parado, patina, aponta, abertos, ergue, leva, maos.
- `c.fim(saida, forca=1.25, angulo=-2.25)`: acende o relevo e salva. `forca` perto de .8 dá tinta mais fina.
- `emenda(img, x0, periodo, sobra)`: recorta uma faixa que se repete. Veja `exemplos/faixa_ramos.py`.
- `pinta_imagem(img, saida, largura, ang, fino, solto)`: imagem pronta vira quadro; sem `ang`, a direção sai dos contornos. Funciona bem com formas grandes e luz clara. Texto, rosto e detalhe miúdo se perdem.

## natureza.py

`N = Natureza(c, olho=2.2, f=.95, horizonte=.34, centro=.5, sol=(x, y, z))`. Metros; z cresce para longe; sol com z positivo é contraluz.

- `N.tom(*cores)`: escala de um material, da sombra à luz. Devolve o número dele.
- `N.arvore(x, z, h, R, mat, casca, chao, copa, achata, gomos, claro)`: `copa` é onde a copa começa (0 a 1 da altura).
- `N.palmeira(x, z, h, L, mat, casca, chao, folhas)`; `L` é o comprimento da palma.
- `N.massa(x, y, z, R, mat, achata, cheio, folha, claro)`: um gomo de folhagem; moita, arbusto, capim. `folha` é o tamanho do toque.
- `N.galho(pontos, r0, r1, mat)`: tronco, cipó, remo, casco, corpo de figura pequena.
- `N.tufos(p, r, n, mat, chapa, ang)`: toques soltos, com normal.
- `N.na_tela(x, y, z)`: onde um ponto cai no quadro.
- `ref, Z, O, m = N.olha(ceu, agua, chao, fundo_agua, nevoa, densidade, raios, onda, alcance)`: guia pronto, distância, número de cada coisa e máscaras (`m["agua"]`). `agua(x, z)` devolve verdadeiro onde há água. O número de uma peça em `O` é `N.n` na hora em que foi feita, mais 10.

## maquete.py

Traça raios contra sólidos simples para dar perspectiva, volume e sombra certos a **objetos e prédios**. É guia, não resultado. Não faça gente de perto com ela.

1. `m = Maquete()`; `m.capsulas([(a, raio_a, b, raio_b, material)], onde, giro, escala, fusao)`; `m.malha(grade_de_pontos, material)`; `m.terreno(alturas, x0, z0, celula)`.
2. `D = camera(c.w, c.h, cx, cy, f)`; `R = m.tracar(CAM, D)` devolve distância, normal (3), material, grupo, u, v.
3. `m.sombra(P, N, direcao_da_luz, abertura, raios)`: 0 a 1. Mais abertura, sombra mais macia.
4. `rumo(D, tangente)`: direção da pincelada em volta da forma. `na_tela(p, ...)`: onde um ponto 3D cai no quadro. `facetas(N, P, tam, forca)`: quebra a superfície lisa em planos.

`exemplos/natureza_morta.py` usa tudo isso. Os raios usam todos os núcleos; limite com `NUMBA_NUM_THREADS`.

## oleo.py

O motor. `Quadro.camada`, `Quadro.gesto`, `Quadro.esfuma` (pincel quase seco, para perder bordas) e `Quadro.luz`, em pixels. Dentro de uma cena, o quadro é `c.T` depois de `pinta`.

## Tempo e memória

Medido em um núcleo de servidor comum; varia com a máquina e com a cena.

| Trabalho | Tempo | Memória |
|---|---|---|
| Estudo de 1200 px | 20 a 45 s | até 1 GB |
| Final de 4200 x 2400 px | uns 3 min | uns 2 GB |
| Ciclo de 540 x 960 px, 120 fotogramas | uns 2 a 3 min | uns 0,7 GB |

O guia tem no máximo 2400 px no lado maior; o quadro pode ser maior. Se faltar memória, diminua a largura final.
