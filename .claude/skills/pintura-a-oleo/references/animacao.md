# Animação em ciclo

**A ideia:** as pinceladas miúdas da área que se move são anotadas enquanto o quadro é pintado. Em cada fotograma, voltam a ser pintadas um pouco adiante no rumo da correnteza: surgem macias, andam, somem e recomeçam. A trama da tela fica parada; quem anda é a tinta. Como cada pincelada dá um número inteiro de voltas, o último fotograma encosta no primeiro sem corte.

## O que o método precisa

- **Um quadro pintado por este motor,** com `Cena(..., registra=True)`. Não anima foto, imagem pronta nem quadro já salvo.
- **Um mapa do que se move** (`agua`, 0 a 1).
- **Um rumo com sentido** (`rumo`): o ângulo para onde a tinta vai. `pi/2` desce, `-pi/2` sobe. No `ang` da pintura tanto faz a ponta; aqui, não.
- **Uma velocidade** (`vel`), em larguras de quadro por segundo. Água calma, .01 a .03; rio, .05; queda, .2 a .4.
- **Movimento contínuo e no lugar:** queda d'água, rio, mar, nuvem, fumaça, fogo, capim ao vento.

## O que ele não faz

- Gente que anda, boca que fala, câmera que gira, objeto que muda de lugar.
- Coisas que aparecem ou acabam no meio do ciclo.
- Pintura rápida ou ao vivo: cada fotograma é repintado.

Figura parada na frente da água funciona: os `toques` que encostam na área móvel são refeitos por cima.

## Uso

```python
from anima import Anima
a = Anima(c, agua, rumo, vel=.05, segundos=6, fps=24, brilha=reflexo)   # depois de pinta e dos toques
a.quadro(0).save("f0.png"); a.quadro(a.n // 2).save("f1.png")            # olhe antes de gravar tudo
a.grava("ciclo.mp4", cartaz="cartaz.png")
```

- `brilha` (opcional): o que só acende e apaga no lugar, como reflexo e chão molhado.
- `finas` (padrão 1): a partir de que demão as pinceladas andam. As mais largas ficam paradas e seguram a cor.
- `extra(self, C, A, t)` em `grava`: muda a tela antes da luz, por exemplo um clarão que respira. Use só `sin(2*pi*k*t)` com k inteiro, ou a emenda aparece.
- **Sem ffmpeg,** salve em `.webp` ou `.gif`. O webp fica melhor; o gif perde cor.

## Ordem de trabalho

1. O quadro parado precisa estar bom. Animar não salva composição.
2. Dois fotogramas distantes, em tamanho pequeno. Confira se a água não invade a margem.
3. Ciclo pequeno inteiro. O programa informa a diferença entre fotogramas vizinhos e a da emenda: devem ser parecidas.
4. Tamanho final, em segundo plano. Custa: fotogramas vezes o tempo de um.

Medido em um núcleo: 540 x 960 px, cerca de 1 segundo por fotograma, com 32 mil pinceladas em movimento. O tempo cresce mais ou menos com a área: dobrar a largura custa umas quatro vezes mais. Meça um fotograma antes de gravar o ciclo.

## Defeitos comuns

| Defeito | Correção |
|---|---|
| A tinta atravessa a água na diagonal | `rumo` errado em parte do mapa; olhe `np.cos(rumo)` e `np.sin(rumo)` como imagem |
| A água sobe ou anda para trás | Some `pi` ao `rumo` |
| Pisca ou ferve | `vel` menor, `finas=2`, ciclo mais longo |
| Quase não se move | `vel` maior; a tinta anda poucas larguras de pincel |
| Borda da água entra na pedra | Encolha o mapa `agua` |
| Salto na emenda | Algo em `extra` não é periódico |
| Arquivo grande demais | A trama da tela pesa; aumente `crf` para 21 a 24 ou diminua a largura |
