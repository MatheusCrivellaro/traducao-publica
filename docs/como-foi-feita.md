# Como a tradução foi feita

Este documento explica, do começo ao fim, como a Tradução Pública (TP) saiu do hebraico, do aramaico e do grego e chegou ao português. As regras completas estão nos documentos ligados em cada parte.

**Nesta página:** [resumo](#resumo) · [textos-base](#1-os-textos-base) · [apoio](#2-dicionários-e-dados-de-apoio) · [método](#3-o-método-equivalência-por-necessidade) · [hebraico](#4-o-que-muda-no-hebraico) · [grego](#5-o-que-muda-no-grego) · [exemplos](#6-exemplos) · [processo](#7-o-processo-passo-a-passo) · [teste do método](#8-como-o-método-foi-testado) · [verificação](#9-a-verificação-por-programa) · [independência](#10-independência-de-outras-traduções) · [arquivos](#11-do-texto-aos-arquivos) · [limites](#12-limites) · [como conferir](#13-confira-você-mesmo)

## Resumo

| | Antigo Testamento | Novo Testamento |
|---|---|---|
| Livros | 39 | 27 |
| Capítulos | 929 | 260 |
| Versículos | 23.145, mais 116 títulos de Salmos | 7.941 |
| Notas | 3.794 | 1.198 |
| Referências cruzadas | 1.018 | 671 |
| Língua original | Hebraico, com partes em aramaico | Grego |
| Texto-base | Códice de Leningrado (WLC) | SBL Greek New Testament |

- **Lema:** tão próximo da forma quanto o português permitir, tão livre quanto o sentido exigir.
- **Leitor:** adulto brasileiro, com ou sem formação religiosa.
- **Língua:** português brasileiro atual, sóbrio, sem gíria e sem arcaísmo.
- **Estilo:** um só para os 66 livros. A época, o autor e o gênero mudam a análise, não o português.
- **Ponto de partida:** sempre o texto original. Nenhuma tradução serviu de base ou de modelo.

## 1. Os textos-base

Nenhum manuscrito original da Bíblia sobreviveu. Toda tradução escolhe uma reconstrução ou uma cópia.

**Antigo Testamento.** O Códice de Leningrado, de 1008, é o manuscrito completo mais antigo da Bíblia hebraica e a base das edições acadêmicas mais usadas. Usamos a versão digital de domínio público, o *Westminster Leningrad Codex*. Nos trechos difíceis, a ordem é esta, e paramos no primeiro degrau que faz sentido:

1. o texto como está
2. a leitura da margem dos copistas (*qere*), traduzida por padrão no lugar da forma escrita (*ketiv*)
3. as mesmas consoantes com outras vogais ou outra divisão de palavras, com nota se o sentido mudar
4. a leitura de uma testemunha antiga (mar Morto, Samaritano, Septuaginta, Siríaca, Vulgata), sempre com nota
5. conjectura sem testemunha: nunca no texto

**Novo Testamento.** O SBLGNT é uma edição crítica completa, com aparato e licença aberta. Variante que muda o sentido recebe nota.

As saídas do texto-base ficam registradas nas decisões de cada livro. Mais em [texto hebraico](texto-hebraico.md) e [texto grego](texto-grego.md).

## 2. Dicionários e dados de apoio

| Recurso | Para que serviu |
|---|---|
| Dicionários semânticos das Sociedades Bíblicas Unidas (grego e hebraico) | Separar os sentidos de uma palavra |
| MACULA Greek e MACULA Hebrew | Gramática palavra por palavra |
| Open Scriptures Hebrew Bible | Lemas e morfologia do hebraico, contagens |
| Anotações de discurso de Levinsohn | Foco e ênfase no grego |
| Notas da SIL e da unfoldingWord | Lista de passagens com mais de uma interpretação |
| Relatório do Projeto do Texto Hebraico do Antigo Testamento | Achar os lugares de texto discutido |

Esses materiais foram consultados; as definições e as notas deles não são reproduzidas. Licenças em [créditos](../ATRIBUICOES.md).

Uma regra vale para todos os dicionários: **o contexto escolhe o sentido**. A origem de uma palavra não prova o que ela quer dizer na frase.

## 3. O método: equivalência por necessidade

Antes de traduzir, estudamos seis abordagens: formal, dinâmica, baseada no significado, teoria da relevância, funcionalismo e estrangeirização. De cada uma saiu uma parte do método ([estudo](estudo-dos-metodos.md)). O resultado tem nome próprio, **equivalência por necessidade**: manter a forma é o normal; mudar precisa de motivo.

### Os três níveis

Cada frase começa no nível 1 e só desce se for preciso.

```mermaid
flowchart TD
    A["Frase no original"] --> B{"O português aceita<br>a mesma forma?"}
    B -- sim --> N1["Nível 1: manter"]
    B -- não --> C{"Basta mudar<br>a gramática?"}
    C -- sim --> N2["Nível 2: ajustar a construção,<br>sem mudar a ideia"]
    C -- não --> N3["Nível 3: reformular.<br>Se a imagem importa,<br>a forma literal vai em nota"]
```

Para passar do nível 1 ao 2, há uma pergunta: o português **exige** a mudança ou ela é só preferência? Preferência não basta.

### Quando as regras brigam

Vence a que vier primeiro:

1. sentido da frase no contexto
2. coerência do argumento
3. clareza para quem ouve
4. forma do original
5. estilo em português

### O que não se faz

- **Explicar no texto.** Explicação é nota.
- **Resolver disputa em silêncio.** Se a escolha pesa, a outra leitura vai em nota.
- **Embelezar** ou elevar o tom.
- **Suavizar** o que é duro ou estranho no original.
- **Acrescentar ideia.** Só entra o que a gramática pede.

Regras completas no [método](metodo.md).

## 4. O que muda no hebraico

| Fenômeno | Como tratamos |
|---|---|
| **Nome de Deus** (YHWH) | SENHOR, em maiúsculas, em todos os lugares em que o Nome aparece. *Adonai* é "Senhor"; os dois juntos, "Soberano SENHOR" |
| **Verbos** | O hebraico não marca o tempo como o português. O contexto decide, sobretudo na poesia |
| **O "e" repetido** | Vale a função: sequência, contraste, circunstância ou finalidade. Não se cria causa que o hebraico deixa aberta |
| **Palavras-guia** | A raiz que conduz a cena ou o livro é listada antes de traduzir e continua soando em português |
| **Frases idênticas** | Hebraico igual, português igual, também entre livros: 2 Samuel 22 e Salmo 18, Isaías 36–39 e 2 Reis 18–20 |
| **Paralelismo** | Duas linhas continuam duas. A segunda não é fundida na primeira |
| **Corpo e emoções de Deus** | Mão, rosto, ira e arrependimento ficam como estão |
| **Lei e ritual** | Cada termo técnico tem tradução fixa |
| **Aramaico** | Gramática e dicionário próprios, com nota na troca de língua |
| **Citações no Novo Testamento** | O hebraico não é ajustado para combinar com a citação grega |

A língua também muda com o tempo: poesia arcaica, hebraico clássico, transição do exílio, hebraico tardio e aramaico. Isso ajuda a achar o sentido das palavras ([guia](guia-antigo-testamento.md)). Regras completas no [método para o hebraico](metodo-hebraico.md).

## 5. O que muda no grego

| Fenômeno | Como tratamos |
|---|---|
| **Conectivos** | O argumento anda por eles. Cada "pois", "portanto" e "mas" é considerado; se some, há motivo |
| **Frases longas** | Podem ser divididas, sem perder a ligação |
| **Particípios** | Relação clara vira conjunção; relação aberta fica no gerúndio |
| **Preposições** | O caso e o contexto decidem: "por meio de" não é "por causa de" |
| **Voz passiva** | Continua passiva. Não se acrescenta "por Deus" |
| **Termos-chave** | Uma palavra portuguesa por sentido ([glossário](glossario.md)) |
| **Citações do Antigo Testamento** | Traduz-se o grego do autor, mesmo quando difere do hebraico |

## 6. Exemplos

**Manter a repetição (Jonas).** O hebraico usa a mesma palavra, *ra'ah*, para a maldade de Nínive, o castigo que Deus anuncia e o desgosto de Jonas. A tradução mantém a família: "maldade" (1:2), "mal" (3:10; 4:1). Assim se percebe que o mal sai de Nínive e passa ao profeta.

**Manter a imagem (Eclesiastes).** *Hevel* é sopro, vapor. "Vaidade" hoje quer dizer outra coisa, e "sem sentido" perde a figura. Ficou "sopro" no livro inteiro: "Tudo é sopro!".

**Deixar a dúvida à vista (Ezequiel 37).** *Ruah* é espírito, vento e fôlego. O texto traz "espírito", e uma nota conta que as três ideias estão na mesma palavra.

**Reformular sem perder a figura (Romanos 16:4).** O grego diz "puseram o próprio pescoço debaixo", isto é, da lâmina. O português tem a expressão pronta: "arriscaram o pescoço".

**Refinar (Romanos 5:17).** O sentido não mudou, só o fôlego:

| Antes | Depois |
|---|---|
| Pois, se foi pela ofensa de um só, e por meio dele, que a morte reinou, com muito mais razão reinarão em vida, por meio de um só, Jesus Cristo, os que recebem com fartura a graça e o presente da justiça. | Pois, se pela ofensa de um só a morte reinou por meio desse um só, com muito mais razão os que recebem com fartura a graça e o presente da justiça reinarão em vida por meio de um só, Jesus Cristo. |

**Recusar uma melhora (Romanos 14:10).** Trocar "Pois" por "Porque" parecia inofensivo. Mas a frase anterior é uma pergunta com "por que", e o ouvinte entenderia que vinha a resposta. O texto anterior voltou.

## 7. O processo, passo a passo

1. **Preparação do livro.** Leitura no original, fase da língua, gênero, palavras-guia, trechos paralelos e lugares de texto discutido. As palavras comuns ficam decididas antes do primeiro versículo.
2. **Tradução por blocos**, a partir do original, com os três níveis.
3. **Conferência com o original.** Uma leitura separada compara versículo por versículo: nada a mais, nada a menos, nenhuma causa inventada.
4. **Leitura só do português**, como quem ouve: pronome com dois donos, frase que trava, combinação que ninguém diz.
5. **Decisão.** Cada correção vem com o motivo e só entra depois de conferida no original.
6. **Refino do português** em cinco passadas: fôlego, fio, palavra, som e relevo. Cada mudança passa por três travas: o sentido é o mesmo? O argumento continua? O que era áspero continua áspero? ([técnica](refino-do-portugues.md))
7. **Montagem do livro.** Frases repetidas são comparadas dentro do livro e com os livros já prontos.
8. **Verificação por programa** e registro das decisões em `docs/<livro>/`.

No Novo Testamento, as cartas de Paulo ajustaram as regras do grego. Romanos e 1 Coríntios têm os registros mais longos: [Romanos](romanos/decisoes-de-traducao.md), [1 Coríntios](1corintios/avaliacao-do-metodo.md).

## 8. Como o método foi testado

O método para o hebraico foi testado em oito livros de estilos e épocas diferentes, antes dos outros 31:

| Livro | O que testou |
|---|---|
| Jonas | Narrativa curta e um salmo |
| Isaías | Profecia, narrativa e cânticos |
| Eclesiastes | Sabedoria em hebraico tardio |
| Rute | Diálogo |
| Juízes | Narrativa longa e poesia arcaica |
| Levítico | Lei e vocabulário técnico |
| Lamentações | Luto e acrósticos |
| Daniel | Aramaico e visões |

**Jonas, Isaías e Eclesiastes foram traduzidos três vezes, do zero.** Depois de cada volta, as versões eram comparadas versículo a versículo, para separar o erro daquele versículo da falha do método. A falha virava regra nova, e o livro era traduzido de novo. Os outros cinco tiveram uma tradução completa. No fim, os oito foram relidos com o método final.

O que cada livro mudou no método está no fim do [estudo do hebraico](estudo-do-hebraico.md).

## 9. A verificação por programa

Um programa não julga se a frase é boa, mas acha o que o olho perde.

| Conferência | O que procura |
|---|---|
| Versículos | Falta, sobra ou número repetido em relação ao original |
| Nome de Deus | SENHOR onde não há o Nome, ou o Nome sem SENHOR |
| Glossário | Termo-chave com tradução inesperada |
| Negação e "todo" | "Não" ou "todo" que sumiu ou apareceu |
| Conectivos | Ligação do original sem marca em português |
| Repetições | A mesma frase original com duas traduções |
| Nomes próprios | Forma fora da [lista](../ferramentas/nomes-hebraicos.tsv), com 2.471 linhas |
| Tamanho | Versículo longo ou curto demais para o original |
| Formato | USFM válido, aspas, notas e arquivos gerados em dia |

Os alertas são lidos um a um. Muitos são falsos: a negação pode virar "sem", e um juramento hebraico com "se" é uma negação.

## 10. Independência de outras traduções

Traduzir a Bíblia é livre; copiar a redação de outra tradução, não. Como o original é o mesmo, algumas frases coincidem. Por isso medimos: `semelhanca.py` conta quantas das nossas sequências de cinco palavras aparecem no mesmo versículo de outras versões.

O índice é um alarme. Trecho longo igual, sem explicação, volta ao original e é refeito. Versículo fiel não muda só para baixar o número. Os resultados de cada livro estão na [situação jurídica](situacao-juridica.md).

## 11. Do texto aos arquivos

```mermaid
flowchart LR
    U["usfm/<br>único arquivo editado"] --> G["gerar.py"]
    G --> T["texto/<br>Markdown para ler"]
    G --> J["json/<br>para programar"]
    U --> V["verificar.py<br>contra fontes/"]
```

O USFM é o padrão usado por tradutores da Bíblia. Os outros formatos são gerados, então nunca divergem dele. Cada livro tem um número de versão, que muda quando o texto muda ([formato](formato.md)).

## 12. Limites

- **Todo texto-base é uma escolha.** Outra edição daria outro resultado em alguns versículos. As notas mostram os casos que importam.
- **Há hebraico que ninguém entende com certeza,** sobretudo em Jó, Oseias e Ezequiel. Nesses lugares, a nota diz que é incerto.
- **Jogos de palavras se perdem.** Quando não cabem no português, vão para a nota.
- **Traduzir é decidir.** As escolhas difíceis de cada livro estão escritas, com a razão, para quem quiser discordar.

## 13. Confira você mesmo

```sh
python3 ferramentas/obter_fontes.py                # baixa os dados de análise, uma vez
python3 ferramentas/analisar_hebraico.py jonas 2   # hebraico, palavra por palavra
python3 ferramentas/analisar.py romanos 8:28       # grego, palavra por palavra
python3 ferramentas/verificar.py jonas --relatorio # alertas do livro
python3 ferramentas/repeticoes.py romanos          # mesma palavra, traduções diferentes
python3 ferramentas/semelhanca.py jonas            # comparação com outras versões
```

As decisões de cada livro estão na [lista completa](../texto/README.md), na última coluna.
