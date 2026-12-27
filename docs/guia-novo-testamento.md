# Guia para traduzir o Novo Testamento

> **O método é o mesmo; a voz é a de cada livro.**

Este guia leva para os outros 26 livros o que aprendemos em Romanos. Quem o seguir, pessoa ou IA, deve conseguir começar um livro novo sem conhecer a história do projeto.

**Para começar um livro**, basta pedir:

> Traduza **[livro]** seguindo `docs/guia-novo-testamento.md`. Faça primeiro o perfil do livro e me mostre antes de traduzir.

## Índice

1. [O que vale para todos os livros](#1-o-que-vale-para-todos-os-livros)
2. [O que Romanos ensinou](#2-o-que-romanos-ensinou)
3. [A voz do livro: uma técnica própria para cada um](#3-a-voz-do-livro-uma-técnica-própria-para-cada-um)
4. [Regras por gênero](#4-regras-por-gênero)
5. [Decisões que valem para o NT inteiro](#5-decisões-que-valem-para-o-nt-inteiro)
6. [Texto grego: passagens que exigem decisão](#6-texto-grego-passagens-que-exigem-decisão)
7. [Ficha de cada livro](#7-ficha-de-cada-livro)
8. [Ordem sugerida](#8-ordem-sugerida)
9. [Passo a passo de um livro](#9-passo-a-passo-de-um-livro)
10. [Ferramentas: o que adaptar antes](#10-ferramentas-o-que-adaptar-antes)
11. [Modelos prontos](#11-modelos-prontos)
12. [Quando um livro está pronto](#12-quando-um-livro-está-pronto)

**De onde vêm as afirmações.** As contagens foram feitas por programa sobre o SBLGNT e o MACULA **[D]**. O que se diz de autoria, contexto e debates é conhecimento geral da área **[G]**, sem consulta às obras nesta etapa: confira ao fazer o perfil de cada livro.

---

## 1. O que vale para todos os livros

O [método](metodo.md) traz as regras completas. O essencial:

| Princípio | Em uma frase |
|---|---|
| **Lema** | Tão próximo da forma quanto o português permitir, tão livre quanto o sentido exigir |
| **Três níveis** | 1 manter, 2 ajustar a gramática, 3 reformular. Só se desce com motivo |
| **Desempate** | Sentido, argumento, clareza ao ouvir, forma, estilo, nesta ordem |
| **Marcado por marcado** | O estranho em grego fica estranho; o comum fica comum |
| **Dúvida real** | Vai para nota. Não se resolve em silêncio nem se explica no texto |
| **Refino** | Só depois do sentido decidido, com as [cinco passadas e três travas](refino-do-portugues.md) |

**Não mudam de livro para livro:**

- **Base:** SBLGNT, com exceções registradas ([política](texto-grego.md)).
- **Independência:** nenhuma outra tradução em português serve de base, modelo ou consulta de redação. Elas só entram na medição de semelhança, que não mostra o texto.
- **Leitor:** adulto brasileiro, com ou sem formação religiosa, que pode estar só ouvindo.
- **Linguagem de gênero tradicional:** "irmãos", masculino genérico.
- **Licença:** CC0 para o nosso texto. O grego continua sob CC BY 4.0, com crédito.
- **Fonte única:** edita-se só o arquivo em `usfm/`.

## 2. O que Romanos ensinou

Cada linha é um problema que apareceu e a regra que ficou.

| O que aconteceu | Regra que ficou |
|---|---|
| É fácil repetir, sem perceber, a frase de uma tradução conhecida (9:22) | Partir do grego para um esboço próprio, sempre, e medir a semelhança no fim |
| Preposições trocadas mudaram a teologia: Cristo como causa, e não como meio (5:11, 17; 8:37) | Conferir toda preposição com caso e contexto |
| Passivos viraram ativos (5:10, 19) | Passivo fica passivo, com atenção às formas de sentido médio |
| Vocativos e palavras repetidas sumiram sem ninguém notar (2:1; 4:9-12) | Marcar no perfil o que o autor repete, **antes** de redigir |
| "Pois" chegou a abrir 64 frases | Ligar as ideias sem repetir a mesma palavra em português |
| Ao baixar a semelhança, pioramos o texto (5:17) | Fidelidade vence o índice |
| O refino criou seis erros novos; em 14:10, "Porque" parecia responder à pergunta anterior | Voltar ao grego em **todo** versículo refinado e ler com o versículo de antes |
| Revisores de IA sugeriram acréscimos agradáveis e errados (3:9; 6:16) | Nenhuma sugestão entra sem conferir o grego |
| Dúvidas reais tinham sido decididas sem nota | Percorrer as notas da SIL e da unfoldingWord como lista de dúvidas, sem copiar |
| Três revisões da mesma IA concordaram em pontos cegos | Não contar como opiniões independentes; faltam pessoas |

**Um limite importante.** Romanos é argumento. Pouco do que fizemos lá foi testado em narrativa, parábola ou visão. Os primeiros capítulos de cada gênero novo devem ser tratados como piloto.

---

## 3. A voz do livro: uma técnica própria para cada um

Marcos corre, João repete, Hebreus discursa. Um só estilo para todos apagaria essas diferenças. Por isso cada livro recebe **uma técnica própria**, ligada ao autor, ao contexto e ao modo como o texto foi escrito.

### Como se cria

Cinco perguntas, respondidas antes de traduzir:

1. **Quem fala, e com que voz?** Pastor aflito, narrador apressado, pregador, vidente.
2. **Para quem, e em que situação?** Perseguição, conflito na igreja, pedido pessoal.
3. **O que este livro faz em grego que os outros não fazem?** Aqui se mede: conectivos, tamanho das frases, palavras repetidas, vocabulário raro.
4. **O que o ouvinte perderia se isso sumisse?**
5. **Que recurso do português produz efeito parecido?**

Da resposta sai uma técnica com quatro partes: **nome**, **sinal no grego**, **o que fazemos**, **como conferir**.

### O que ela pode e não pode mudar

| Pode ajustar | Não pode mudar |
|---|---|
| Tamanho e ritmo das frases | O sentido |
| Quanto se repete ou se varia uma palavra | O glossário dos termos comuns, sem registro |
| Como se marcam os conectivos | A tradução tradicional de gênero |
| Grau de solenidade ou de conversa | O tom sóbrio: sem gíria e sem arcaísmo |
| Quais efeitos sonoros merecem compensação | O que é ambíguo no grego |
| Que passadas do refino pesam mais | As três travas |

A técnica própria trabalha **dentro dos níveis 1 e 2** e fica **abaixo** do desempate: se ela brigar com o sentido ou com o argumento, perde.

### Três cuidados

- **Evidência no texto, não na biografia.** "Lucas era médico" não autoriza vocabulário médico. A técnica precisa de um sinal que se possa apontar no grego.
- **Autoria discutida.** Hebreus é anônimo, e discute-se quem escreveu Efésios, Colossenses, 2 Tessalonicenses, as Pastorais e 2 Pedro, entre outros **[G]**. A técnica descreve a voz **do texto** e não depende de resolver a questão. O debate não entra na tradução.
- **Sem caricatura.** O efeito em português não deve ser mais forte que o do grego. Marcos é ágil, não ofegante.

### Autores com mais de um livro

A voz se define por livro, mas as obras irmãs dividem o glossário:

- **Lucas e Atos:** mesmo narrador; decidir juntos os termos de narrativa.
- **João e 1–3 João:** "permanecer", "verdade", "mundo", "testemunho" iguais nos quatro.
- **Cartas de Paulo:** o glossário de Romanos é o ponto de partida.
- **Mateus, Marcos e Lucas:** passagens iguais em grego ficam iguais em português; as diferentes ficam diferentes. Veja a seção 5.

---

## 4. Regras por gênero

### Narrativa (Evangelhos e Atos)

- **Καί no começo da frase** é o normal da narrativa grega. Vira "e", outro conectivo leve ou nada. Não se traduz cada um, nem se apagam todos: a técnica do livro diz quanto fica.
- **Presente histórico** ("e diz a ele") vai em geral para o passado. O efeito de cena viva pode ser compensado com frase curta e verbo forte.
- **Imperfeito e aoristo:** aproveitar "fazia" e "fez". O português marca bem a diferença.
- **"Respondendo, disse"** vira "respondeu". É hábito semítico, sem peso próprio.
- **Ἰδού** tem função: chama a atenção. "Veja", "vejam", "de repente", "eis" só se nada mais couber. Decidir caso a caso, sem apagar por sistema.
- **Diálogo:** quem fala precisa ficar claro para quem só ouve. Trocar "ele" pelo nome quando houver dois "eles".
- **Aramaico no texto** (Mc 5:41) fica em aramaico, com a tradução que o próprio autor dá.

### Parábolas e ditos

- Manter o final seco. Não explicar a moral.
- Paradoxo e exagero ficam: "camelo", "trave no olho", "odiar pai e mãe".
- Paralelismo e ritmo contam: os ditos foram feitos para a memória.

### Cartas

- Valem as regras de Romanos: conectivos, argumento, vocativos, "não só… mas".
- Fórmulas de abertura e despedida iguais em grego ficam iguais em português.
- "Vocês" ou "você" conforme o grego. Nas cartas a uma pessoa (Timóteo, Tito, Filemom), cuidar das mudanças para o plural.
- Citações de frases dos leitores: usar aspas só quando for quase consenso, com nota (1Co 6:12; 7:1).

### Hinos, orações e poesia

- Diagramar como poesia só quando a estrutura for clara. Hinos sugeridos por estudiosos (Fp 2:6-11; Cl 1:15-20) ficam em prosa ritmada ou recebem nota.
- Oração a Deus usa "tu".

### Apocalipse e trechos apocalípticos

- Não decodificar símbolos. "Cordeiro", "besta", "mulher" ficam; explicação, só em nota curta.
- Números ficam como estão. Nada de converter para medidas modernas no texto.
- "Como" e "semelhante a" ficam: o autor descreve o que viu por comparação.

---

## 5. Decisões que valem para o NT inteiro

O [glossário](glossario.md) já cobre os termos de Romanos. Faltam palavras frequentes nos outros livros. **As propostas abaixo ainda não foram testadas em tradução.** Devem ser confirmadas no primeiro livro em que aparecerem e então passar para o glossário.

### Termos

| Grego | Vezes no NT [D] | Proposta | Cuidado |
|---|---|---|---|
| βασιλεία τοῦ θεοῦ / τῶν οὐρανῶν | 162 (βασιλεία) | Reino de Deus / Reino dos céus | Já usado em Rm 14:17. Manter "dos céus" em Mateus |
| μαθητής | 262 | discípulo | |
| ἄγγελος | 175 | anjo | "mensageiro" quando for humano |
| ἀρχιερεύς, ἱερεύς | 122; 31 | sumo sacerdote, sacerdote | No plural dos Evangelhos, "chefes dos sacerdotes" |
| γραμματεύς | 62 | escriba | Nota na primeira vez: era especialista na Lei, não só copista. Em At 19:35 é um funcionário da cidade |
| ἐκκλησία | 114 | igreja | Em Atos 19:32, 39, 41 é uma assembleia civil |
| δαιμόνιον | 63 | demônio | |
| ψυχή | 102 | vida, alma, pessoa | O contexto decide; nota nos jogos de palavras |
| σημεῖον, δύναμις, τέρας | 77; 119; 16 | sinal, milagre ou poder, prodígio | Em João, sempre "sinal" |
| μετανοέω, μετάνοια | 34; 22 | arrepender-se, arrependimento | Já usado em Rm 2:4 |
| ἀφίημι | 143 | perdoar, deixar, permitir | Sentidos diferentes; não uniformizar |
| διαθήκη | 33 | aliança | Hb 9:16-17 joga com "testamento". Nota |
| πρεσβύτερος, ἐπίσκοπος, διάκονος | 65; 5; 29 | presbítero, supervisor, servidor | Evitar os cargos atuais das igrejas. Coerência com Rm 16:1 |
| μυστήριον | 26 | mistério | |
| συνείδησις | 31 | consciência | |
| κόσμος | 185 | mundo | Em João oscila entre criação, humanidade e oposição a Deus; manter a palavra |
| μένω | 118 | permanecer | Em João e 1 João, repetir sempre que o português aceitar |
| αἰώνιος | 69 | eterno | |
| ᾅδης, γέεννα | 10; 12 | Hades, geena | Lugares diferentes; não juntar em "inferno". Nota na primeira vez |

### Questões abertas, para decidir uma vez

Estas afetam muitos versículos. Devem ser apresentadas ao responsável pelo projeto **antes** do primeiro Evangelho.

| Questão | Opções | Recomendação |
|---|---|---|
| **Como as pessoas tratam Jesus** | "tu"; "você"; "o senhor" | "O senhor" para quem o respeita, "você" para adversários e parentes. "Tu" fica para oração. É o que um brasileiro faria |
| **Κύριε** | "Senhor"; "senhor" | Minúscula quando quem fala só está sendo cortês; maiúscula quando o texto mostra fé. Nota onde a dúvida pesa |
| **Ἀμὴν λέγω ὑμῖν** | "Em verdade…"; "Amém, eu digo a vocês"; "Eu garanto a vocês" | Testar com leitores. O uso é estranho também em grego, e isso conta a favor de "Amém". Seja qual for, igual sempre, e dobrado em João |
| **Χριστός** | "Cristo"; "Messias" | "Cristo" sempre, com nota no primeiro uso como título em cada Evangelho |
| **Υἱὸς τοῦ ἀνθρώπου** | "Filho do Homem" | Manter. É expressão semítica e título discutido. Nota |
| **Ἰουδαῖοι em João** | "os judeus"; "as autoridades judaicas" | "Os judeus", com nota: muitas vezes designa líderes, não o povo. Sem interpretar no texto |
| **Dinheiro, medidas e horas** | nome antigo; valor atual | Nome antigo no texto, equivalência em nota |
| **Nomes** | tradicionais; mais próximos do grego | Forma corrente no Brasil (Tiago, João, Judas). Se o grego varia (Simão, Pedro, Cefas), variamos |

### Passagens repetidas

- **Sinóticos.** Mateus e Lucas têm cerca de 590 sequências de seis palavras gregas em comum; Mateus e Marcos, 530; Marcos e Lucas, 300 **[D]**. Antes de fechar um versículo, comparar com o paralelo já traduzido. Igual em grego, igual em português. **Diferente em grego, diferente em português**: não se harmoniza.
- **Efésios e Colossenses, 1 e 2 Tessalonicenses, 2 Pedro e Judas:** mesmo cuidado.
- **O que já está traduzido em Romanos:**

| Texto | Romanos | Também em |
|---|---|---|
| "O justo viverá pela fé" | 1:17 | Gl 3:11; Hb 10:38, com diferença ("meu justo") |
| Abraão creu, e lhe foi contado como justiça | 4:3 | Gl 3:6; Tg 2:23 |
| "Ame o seu próximo como a si mesmo" | 13:9 | Mt 19:19; 22:39; Mc 12:31; Gl 5:14; Tg 2:8 |
| "Senhor, quem creu no que ouviu de nós?" | 10:16 | Jo 12:38 |
| A pedra e quem nela crê | 9:33 | 1Pe 2:6 |
| Ninguém justificado por obras da lei | 3:20 | Gl 2:16 |
| "Graça e paz a vocês, da parte de Deus, nosso Pai…" | 1:7 | Aberturas de 1 e 2 Coríntios, Gálatas, Efésios, Filipenses, Colossenses, 2 Tessalonicenses e Filemom |

### Citações do Antigo Testamento

Traduz-se o grego **do autor do NT**, mesmo que difira do hebraico ou da Septuaginta. Referência em `\x`. Alusão sem fórmula de citação não recebe aspas; se for importante, nota.

---

## 6. Texto grego: passagens que exigem decisão

### Versículos ausentes do SBLGNT [D]

A numeração tradicional os conta, mas o texto-base não os traz: Mt 17:21; 18:11; 23:14 · Mc 7:16; 9:44, 46; 11:26; 15:28 · Lc 17:36; 23:17 · Jo 5:4 · At 8:37; 15:34; 24:7; 28:29.

**Regra:** o número não aparece no texto, e uma nota no versículo anterior traz a tradução do trecho e diz que ele falta nos manuscritos mais antigos. É o que fizemos com Rm 16:24.

### Dois trechos longos [D]

| Trecho | No SBLGNT | Proposta |
|---|---|---|
| **Marcos 16:9-20** | No texto, entre colchetes duplos ⟦ ⟧. O "final curto" também aparece, junto do v. 8 | Traduzir entre colchetes, com título próprio e nota. Final curto em nota |
| **João 7:53–8:11** | **Não está no texto.** O grego aparece só no aparato, pela edição Robinson-Pierpont | Traduzir do aparato, entre colchetes, com nota. É exceção ao texto-base e deve ser registrada, como a doxologia de Romanos |

As duas propostas precisam da aprovação do responsável pelo projeto.

### Onde o SBLGNT surpreende

O aparato registra cerca de 550 pontos em que o SBLGNT se afasta do NA28 **[D]**. Quase todos são pequenos. Estes mudam o sentido e pedem nota:

| Ref. | SBLGNT | NA28 |
|---|---|---|
| Mc 1:1 | sem "Filho de Deus" | com |
| Mc 1:41 | Jesus **irado** (ὀργισθείς) | **compadecido** |
| Jo 1:34 | o **Escolhido** de Deus | o **Filho** de Deus |
| 1Co 13:3 | "para ser queimado" | "para me gloriar" |
| 2Co 5:3 | "vestidos" | "despidos" |
| 1Ts 2:7 | "gentis" | "criancinhas" |
| Hb 2:9 | "**sem** Deus" (χωρίς) | "pela **graça** de Deus" |
| Hb 11:11 | o sujeito provável é Abraão | Sara |
| 2Pe 3:10 | "será encontrada" | "não será encontrada" |
| 1Jo 5:18 | "o guarda" | "guarda a si mesmo" |
| Ap 5:10 | "reinam" | "reinarão" |
| Ap 15:3 | "Rei dos séculos" | "Rei das nações" |

Em Mc 1:41, Jo 1:34 e Hb 2:9 o SBLGNT segue leituras com pouco apoio de outras edições. São casos para decidir com calma: seguir com nota ou abrir exceção.

**Outras variantes conhecidas, também com nota:** Mt 6:13 (final do Pai-Nosso); Mt 27:16 (Jesus Barrabás); Lc 2:14; 22:43-44; 23:34; Jo 1:18; At 20:28; Ef 1:1; 2Ts 2:13 ("primeiros frutos" ou "desde o princípio"); 1Tm 3:16; 1Pe 3:18 ("sofreu" ou "morreu"); Jd 5. Em 1Jo 5:7-8, o acréscimo sobre o Pai, a Palavra e o Espírito não está no SBLGNT nem no aparato; vale nota, porque muitos leitores o conhecem.

---

## 7. Ficha de cada livro

**Como ler os números [D].** *V.*: versículos no SBLGNT. *Frase*: média de palavras gregas até ponto final ou interrogação. *Coberto*: parte das palavras de conteúdo cujo vocabulário já apareceu em Romanos. *Únicas*: palavras que só ocorrem ali em todo o NT.

| Livro | V. | Palavras | Frase | Coberto | Únicas |
|---|---|---|---|---|---|
| Mateus | 1068 | 18.329 | 20 | 62% | 100 |
| Marcos | 673 | 11.286 | 18 | 60% | 79 |
| Lucas | 1149 | 19.446 | 20 | 64% | 289 |
| João | 866 | 15.625 | 18 | 73% | 108 |
| Atos | 1002 | 18.412 | 25 | 61% | 421 |
| Romanos | 430 | 7.055 | 21 | 100% | 115 |
| 1 Coríntios | 437 | 6.812 | 18 | 78% | 84 |
| 2 Coríntios | 256 | 4.473 | 26 | 76% | 66 |
| Gálatas | 149 | 2.226 | 20 | 79% | 32 |
| Efésios | 155 | 2.416 | 44 | 79% | 35 |
| Filipenses | 104 | 1.626 | 30 | 77% | 40 |
| Colossenses | 95 | 1.580 | 40 | 74% | 37 |
| 1 Tessalonicenses | 89 | 1.473 | 30 | 80% | 17 |
| 2 Tessalonicenses | 47 | 820 | 33 | 80% | 8 |
| 1 Timóteo | 113 | 1.591 | 26 | 62% | 67 |
| 2 Timóteo | 83 | 1.235 | 27 | 67% | 60 |
| Tito | 46 | 659 | 24 | 62% | 31 |
| Filemom | 25 | 334 | 33 | 75% | 7 |
| Hebreus | 303 | 4.935 | 30 | 65% | 133 |
| Tiago | 108 | 1.739 | 19 | 66% | 55 |
| 1 Pedro | 105 | 1.678 | 29 | 68% | 56 |
| 2 Pedro | 61 | 1.098 | 39 | 61% | 52 |
| 1 João | 105 | 2.137 | 22 | 87% | 1 |
| 2 João | 13 | 245 | 24 | 88% | 1 |
| 3 João | 15 | 219 | 15 | 78% | 4 |
| Judas | 25 | 459 | 29 | 63% | 16 |
| Apocalipse | 405 | 9.833 | 30 | 60% | 90 |

As técnicas abaixo são o **ponto de partida**. O perfil de cada livro confirma, ajusta ou troca.

### Evangelhos e Atos

**Mateus: *o mestre que organiza***
- *Contexto [G]:* leitores que conhecem as Escrituras; Jesus ensina em grandes blocos.
- *Sinal no grego [D]:* "então" (τότε) 90 vezes; "Reino" 55; "céu" 82.
- *O que fazemos:* deixar visíveis as **fórmulas**: "para que se cumprisse", "vocês ouviram… eu, porém, digo", "ai de vocês". Repetição solene e paralelos exatos.
- *Conferir:* listar cada fórmula e verificar se saiu igual em todas as vezes.
- *Atenção:* 1:1 ("livro da origem"); 5:3-12 (ritmo das bem-aventuranças); 5:22 (*raca*, geena); 16:18 (Pedro e pedra); 23 (dureza sem suavizar).

**Marcos: *a câmera na mão***
- *Contexto [G]:* narrativa rápida, com cenas curtas e reações fortes.
- *Sinal [D]:* "logo" (εὐθύς) 42 vezes; καί quase 97 por mil palavras; muitos verbos de fala no presente.
- *O que fazemos:* frases curtas, verbos de ação, pouca subordinação. Parte dos "e" e dos "logo" fica, para manter a corrida. Repetições e arestas não são alisadas.
- *Conferir:* ler um capítulo em voz alta; a cena não pode parar para explicar.
- *Atenção:* 1:1 e 1:41 (seção 6); 5:41 (aramaico); 8:22-26; 16:8 (final abrupto).

**Lucas: *o narrador de muitas vozes***
- *Contexto [G]:* prefácio de historiador; interesse por pobres, mulheres e estrangeiros.
- *Sinal [D]:* 1:1-4 é um período culto e único. Em 1:5 o estilo muda e soa como a Bíblia grega. Tem 289 palavras únicas.
- *O que fazemos:* **mudar de registro onde o grego muda**: prefácio elaborado, infância com sabor de Antigo Testamento, parábolas em conversa viva. Vocabulário mais variado que o de Marcos.
- *Conferir:* comparar 1:1-4 com 1:5-25; a mudança precisa ser ouvida.
- *Atenção:* cânticos de 1–2 em poesia; 2:14; 16:1-9; 22:43-44; 23:34.

**João: *poucas palavras, muito fundo***
- *Contexto [G]:* escrito para que se creia (20:31); diálogos com duplo sentido.
- *Sinal [D]:* só 965 palavras de conteúdo diferentes em 15.625, menos que Marcos, que é bem menor. "Crer" 98 vezes, "Pai" 136, "mundo" 78; οὖν 198 vezes.
- *O que fazemos:* **não variar por elegância**. Palavra repetida fica repetida, frase simples fica simples. O duplo sentido se conserva ou vai para nota.
- *Conferir:* lista das palavras-guia por capítulo, com a tradução de cada ocorrência.
- *Atenção:* οὖν costuma só dar sequência, e não concluir; 1:14; 1:18; 3:3 (ἄνωθεν, "de novo" e "do alto"); 2:4 ("mulher" não era grosseria); 21:15-17 (dois verbos para amar; nota).

**Atos: *o cronista e seus oradores***
- *Contexto [G]:* continuação de Lucas; viagens, tribunais e discursos.
- *Sinal [D]:* 421 palavras únicas, a maior parte de todo o NT; frase média de 25 palavras; τέ 150 vezes; vocabulário de navegação e administração.
- *O que fazemos:* narração fluente e **uma voz para cada discurso**: Pedro em Jerusalém, Estêvão acusando, Paulo em Atenas. Termos militares e náuticos exatos.
- *Conferir:* ler só os discursos, em sequência; não podem soar todos iguais.
- *Atenção:* o "nós" que começa em 16:10 fica sem explicação; três relatos da conversão de Paulo (9, 22, 26) com as diferenças preservadas; 13:48; 19:32; 20:28; versículos ausentes.

### Cartas de Paulo

**Romanos: *a corrente do argumento*** (já traduzido; serve de modelo)
- *Sinal [D]:* γάρ 143 vezes, a maior frequência entre todos os livros; "lei" 74.
- *O que fizemos:* cada elo do raciocínio perceptível, com conectivos variados e termos-chave repetidos.

**1 Coríntios: *a carta que responde***
- *Contexto [G]:* Paulo responde a notícias e a perguntas da igreja.
- *Sinal [D]:* "corpo" 46 vezes, "língua" 21, "ou… ou" (εἴτε) 27; perguntas em série; "quanto ao que vocês escreveram" (7:1).
- *O que fazemos:* **deixar ouvir os dois lados**. Mudança de assunto clara, perguntas afiadas, ironia sem aviso. "Corpo" sempre "corpo", porque liga os capítulos 6, 10, 11, 12 e 15.
- *Conferir:* em cada bloco, o ouvinte sabe a que pergunta Paulo responde?
- *Atenção:* 6:12 e 7:1 (aspas); 11:3-10 (κεφαλή, "cabeça"; 11:10, "autoridade sobre a cabeça"); 13 (ritmo, sem enfeite); 14:34-35 (nota); 13:3.

**2 Coríntios: *o coração exposto***
- *Contexto [G]:* defesa do ministério, com mágoa, alívio e ironia.
- *Sinal [D]:* "gloriar-se" 20 vezes; "consolo" e "consolar" 29; frases quebradas; "eu" e "vocês" em toda parte.
- *O que fazemos:* **seguir a emoção**: frases que se interrompem continuam interrompidas; mudanças bruscas de tom (cap. 10–13) sem amortecer. Decidir onde "nós" é só Paulo e registrar.
- *Conferir:* a ironia de 11:1–12:13 é percebida por quem ouve?
- *Atenção:* 3:17-18; 5:3; 5:21; cap. 8–9: χάρις aparece como graça, privilégio, oferta e gratidão. Tentar manter um fio e anotar.

**Gálatas: *a urgência***
- *Contexto [G]:* Paulo teme perder a igreja; não há ação de graças na abertura.
- *Sinal [D]:* "lei" 32 vezes, "fé" 22, "carne" 18, em só 149 versículos.
- *O que fazemos:* **tom direto, sem polir a irritação**. Frases curtas nas acusações. Mesmos termos de Romanos.
- *Conferir:* comparar cada termo comum com Romanos; ouvir 1:6-10 e 3:1-5.
- *Atenção:* 2:16 e 3:22 (fé em Cristo ou fidelidade de Cristo, com nota igual à de Rm 3:22); 3:16 ("descendência" no singular; o argumento depende disso); 3:24 (παιδαγωγός); 4:3 (στοιχεῖα); 5:12 (não suavizar).

**Efésios: *a onda longa***
- *Contexto [G]:* carta de louvor e ensino, talvez circular; 1:1 pode não ter trazido "em Éfeso".
- *Sinal [D]:* a maior frase média do NT, 44 palavras; 1:3-14 é um só período; ἐν 121 vezes.
- *O que fazemos:* dividir, mas **manter a subida**: retomar uma palavra da frase anterior ("nele…", "em quem…") para o louvor não virar lista.
- *Conferir:* ler 1:3-14 de uma vez; cada frase deve empurrar a seguinte.
- *Atenção:* 5:21-22: no SBLGNT o v. 22 não tem verbo e depende do 21; não separar com título. Coerência com Colossenses.

**Filipenses: *a alegria na prisão***
- *Contexto [G]:* carta de amizade, escrita da cadeia.
- *Sinal [D]:* "pensar, ter a mente em" (φρονέω) 10 vezes em 104 versículos; "alegrar-se" e "alegria" 14.
- *O que fazemos:* tom caloroso e **os dois fios à vista**: alegria e modo de pensar, com as mesmas palavras.
- *Conferir:* marcar as 24 ocorrências no texto final.
- *Atenção:* 2:6 (ἁρπαγμός, com nota); 2:7 ("esvaziou-se"); 3:2 (dureza); 3:9 (fé de Cristo).

**Colossenses: *tudo em Cristo***
- *Contexto [G]:* resposta a um ensino que somava regras e poderes a Cristo.
- *Sinal [D]:* "todo, tudo" 39 vezes em 95 versículos; frase média de 40 palavras.
- *O que fazemos:* **não perder nenhum "todo"**, e dividir as frases mantendo o sujeito.
- *Conferir:* contar πᾶς em grego e "todo/tudo" em português.
- *Atenção:* 1:15 ("primogênito", com nota); 1:24; 2:8, 20 (στοιχεῖα, como em Gálatas); 2:18, 23 (obscuros: não fingir clareza).

**1 Tessalonicenses: *o pai longe de casa***
- *Contexto [G]:* igreja jovem, separada de Paulo cedo demais.
- *Sinal [D]:* "irmãos" 19 vezes em 89 versículos; "vocês" 84; "vocês sabem" repetido.
- *O que fazemos:* **proximidade**: manter todos os "irmãos" e os "como vocês sabem"; tom de carta de família.
- *Atenção:* 2:7 (seção 6); 4:4 (σκεῦος, corpo ou esposa, com nota); 4:13-18 (consolo, não cronograma).

**2 Tessalonicenses: *a firmeza que acalma***
- *Sinal [D]:* "Senhor" 22 vezes em 47 versículos; frase média de 33 palavras; "ordenar" 4.
- *O que fazemos:* tom mais formal que o da primeira, **sem preencher as lacunas** do cap. 2.
- *Atenção:* 2:6-7: "aquilo que detém" e "aquele que detém" ficam sem identificação, um neutro e um masculino.

**1 Timóteo: *a casa em ordem***
- *Contexto [G]:* instruções a um colaborador sobre a vida da igreja.
- *Sinal [D]:* "bom, belo" (καλός) 16 vezes; "piedade" 8; "ensino" 8; "viúva" 8.
- *O que fazemos:* **instrução prática e enxuta**: listas em paralelo, verbos claros. "Esta palavra é digna de confiança" igual em 1 e 2 Timóteo e Tito.
- *Atenção:* 2:12 (αὐθεντεῖν, sentido discutido); 2:15; 3:2; 3:11 (mulheres ou esposas). Notas curtas, sem tomar partido; 3:16 em poesia.

**2 Timóteo: *a última carta***
- *Contexto [G]:* tom de despedida.
- *Sinal [D]:* 27 imperativos por mil palavras; "envergonhar-se" 3 vezes no cap. 1; muitos nomes no fim.
- *O que fazemos:* **sobriedade íntima**: ordens breves de quem se despede; detalhes pessoais (4:9-21) sem solenidade.
- *Atenção:* 1:12 ("o que me foi confiado" ou "o que confiei"); 2:11-13 em poesia; 3:16.

**Tito: *a graça que educa***
- *Sinal [D]:* "Salvador" 6 vezes em 46 versículos, ora de Deus, ora de Cristo; "obra" 8.
- *O que fazemos:* **ligar conduta e motivo**: o "porque" de 2:11 e 3:3-7 bem audível depois das instruções.
- *Atenção:* 1:5-7 (presbítero e supervisor para as mesmas pessoas); 1:12 (citação dura); 2:13 (um ou dois referentes, com nota).

**Filemom: *o pedido delicado***
- *Contexto [G]:* Paulo pede por um escravo, Onésimo, ao dono dele.
- *Sinal [D]:* "entranhas, coração" (σπλάγχνον) 3 vezes em 25 versículos; jogo de *inútil* e *útil* no v. 11, ligado ao nome Onésimo.
- *O que fazemos:* **cortesia que pressiona**: guardar a ordem em que Paulo prepara o pedido e só diz o nome no v. 10. Os "eu" e "você" ficam nítidos.
- *Atenção:* v. 6 (obscuro); v. 16 ("escravo", com nota, e sem dizer que Paulo pede a alforria).

### Hebreus e cartas gerais

**Hebreus: *o sermão que sobe***
- *Contexto [G]:* autor anônimo; "palavra de exortação" (13:22) a leitores cansados.
- *Sinal [D]:* "melhor, superior" (κρείττων) 13 vezes; "uma vez por todas" (ἅπαξ) 8; "oferecer" 20; "aliança" 17. Abre com cinco palavras em *p-* (1:1).
- *O que fazemos:* **oratória clara**: "superior" sempre visível, comparações completas, exortação depois de cada prova. Compensar parte do som de 1:1-4 com ritmo.
- *Conferir:* a cada "portanto", o ouvinte sabe o que foi provado?
- *Atenção:* 2:9 e 11:11 (seção 6); 6:4-6 (dureza sem atenuar); 9:16-17 (aliança e testamento); citações atribuídas a Deus, a Cristo ou ao Espírito, com quem fala bem marcado.

**Tiago: *o provérbio que cutuca***
- *Contexto [G]:* sabedoria prática, próxima dos ditos de Jesus.
- *Sinal [D]:* 35 imperativos por mil palavras, a maior taxa do NT; "irmãos" 19 vezes; uma frase passa a palavra à outra (1:1-2, 1:4-5).
- *O que fazemos:* **frase curta e memorável**, e os elos de palavra mantidos ou compensados.
- *Conferir:* cada parágrafo rende uma frase que se guarda de cor?
- *Atenção:* 2:14-26: "fé", "obras" e "justificar" com as mesmas palavras de Romanos. A tensão com Paulo fica à vista e não se resolve na tradução.

**1 Pedro: *estrangeiros com esperança***
- *Contexto [G]:* cristãos dispersos e hostilizados.
- *Sinal [D]:* "sofrer" 12 vezes; "como" (ὡς) 27; particípios que funcionam como instrução.
- *O que fazemos:* **imagens de identidade em destaque** (estrangeiros, pedras vivas, povo), cada "como" preservado, consolo firme.
- *Atenção:* 2:9 (títulos do Antigo Testamento); 3:1-7; 3:19 (espíritos em prisão, sem explicar); 3:21.

**2 Pedro: *o aviso em tom alto***
- *Sinal [D]:* 52 palavras únicas em 61 versículos; frase média de 39 palavras; o grego mais carregado de particípios depois de Judas.
- *O que fazemos:* um degrau mais **solene** que 1 Pedro, sem arcaísmo; dividir frases, manter o peso das imagens.
- *Atenção:* 1:1 (um ou dois referentes, como Tt 2:13); 1:5-7 (corrente de virtudes); 1:20; cap. 2 ao lado de Judas; 3:10.

**1 João: *a espiral***
- *Contexto [G]:* comunidade ferida por uma divisão.
- *Sinal [D]:* 193 palavras de conteúdo diferentes em 2.137, e 87% delas já conhecidas; "amar" e "amor" 46 vezes, "permanecer" 24, "conhecer" 25.
- *O que fazemos:* **repetir sem medo**: as mesmas palavras voltam, com pequena mudança. Frases simples. Nada de sinônimo para aliviar.
- *Conferir:* contar as palavras-guia em grego e em português.
- *Atenção:* 2:2 e 4:10 (ἱλασμός, coerente com Rm 3:25); 3:6, 9 em tensão com 1:8 (sem suavizar para "vive pecando" sem nota); 5:7-8.

**2 João: *a porta e a verdade***
- *Sinal [D]:* "verdade" 5 vezes e "mandamento" 4, em 13 versículos.
- *O que fazemos:* bilhete breve, com o par **verdade e amor** sempre com as mesmas palavras de 1 João.
- *Atenção:* v. 1: "senhora eleita" pode ser pessoa ou igreja. Nota.

**3 João: *o bilhete pessoal***
- *Sinal [D]:* "amado" 4 vezes e "verdade" 6, em 15 versículos.
- *O que fazemos:* **tom de carta particular**; três pessoas bem distintas para quem ouve: Gaio, Diótrefes, Demétrio.
- *Atenção:* v. 2 é voto de saúde comum em cartas antigas, não promessa.

**Judas: *o alarme em três tempos***
- *Sinal [D]:* séries de três; "estes" (οὗτος) 9 vezes, apontando os acusados; a maior proporção de particípios do NT.
- *O que fazemos:* **manter os trios e o dedo que aponta**: "esses são…". Imagens rápidas e fortes (v. 12-13).
- *Atenção:* v. 5 ("Jesus" ou "o Senhor"); v. 9 e 14 (tradições fora da Bíblia hebraica, com nota); v. 22-23; doxologia final.

### Apocalipse

**Apocalipse: *vi, ouvi, e então***
- *Contexto [G]:* visões enviadas a sete igrejas sob pressão, para leitura em voz alta (1:3).
- *Sinal [D]:* καί 114 por mil palavras e δέ quase ausente; "sete" 55 vezes, "trono" 47, "besta" 39, "Cordeiro" 29; gramática que foge à regra de propósito ou por influência semítica (1:4).
- *O que fazemos:* **a cadência do "e"**: aqui, ao contrário dos outros livros, boa parte dos "e" fica, porque empilha as visões. Cenas curtas, cânticos em poesia, números e fórmulas iguais.
- *Conferir:* as listas de sete têm a mesma estrutura em português? O cântico se distingue da narração?
- *Atenção:* 1:4 (estranheza com nota, sem erro de português); 1:10; 5:10; 13:18; 15:3; 20:4-6 (sem escolher uma escola de interpretação).

---

## 8. Ordem sugerida

Começar pelo que está mais perto do que já sabemos e deixar para depois o que exige decisões novas.

| Etapa | Livros | Por quê |
|---|---|---|
| 1. Ensaio | Filemom, Gálatas | Filemom, com 25 versículos, testa o processo e as ferramentas. Gálatas testa a coerência com Romanos |
| 2. Paulo | 1–2 Tessalonicenses, Filipenses, 1–2 Coríntios, Colossenses, Efésios, 1–2 Timóteo, Tito | O vocabulário já está em boa parte decidido |
| 3. João | 1–3 João, depois o Evangelho | Grego simples; fixa as palavras-guia antes do livro maior |
| 4. Narrativa | Marcos, Mateus, Lucas, Atos | Marcos primeiro: boa parte dele reaparece nos outros dois |
| 5. Gerais | Tiago, 1 Pedro, Judas, 2 Pedro, Hebreus | Vocabulário mais raro |
| 6. Final | Apocalipse | Retoma imagens de quase todos os outros |

Se a prioridade for ter logo algo para leitores novos, Marcos pode vir depois do ensaio. Nesse caso, as questões abertas da seção 5 precisam ser decididas antes.

---

## 9. Passo a passo de um livro

| Fase | O que se faz | O que se entrega | Só avança se… |
|---|---|---|---|
| **1. Preparar** | Baixar grego e aparato; adaptar ferramentas (seção 10) | Livro reconhecido por `analisar.py` | o grego do livro aparece completo |
| **2. Perfil** | Responder às cinco perguntas da voz; medir o grego; listar repetições, disputas e variantes | `docs/<livro>/perfil.md` | **a pessoa responsável aprovou** |
| **3. Glossário** | Reunir termos novos; conferir com o que já existe | Glossário atualizado | nenhum termo comum mudou sem registro |
| **4. Piloto** | Traduzir um trecho típico, de 20 a 30 versículos, com a técnica própria | Trecho para leitura | a voz se ouve e as travas passam |
| **5. Tradução** | Bloco por bloco: análise, esboço literal, redação | USFM completo | cada bloco passou pela checagem do método |
| **6. Auditoria** | `verificar.py --relatorio`; notas da SIL e da unfoldingWord como lista de dúvidas | Alertas decididos | nenhum erro; cada alerta foi olhado |
| **7. Revisões** | Grego contra português; leitura cega; retrotradução | Apontamentos com decisão | nada aceito sem conferir o grego |
| **8. Refino** | Cinco passadas, com o peso que a técnica própria pedir; volta ao grego | Texto refinado | todo versículo mudado foi reconferido |
| **9. Independência** | `semelhanca.py` | Números no documento jurídico | trechos longos em comum explicados ou refeitos do grego |
| **10. Leitura final** | Livro inteiro, de uma vez, ao lado dos livros irmãos | Decisões registradas, versão nova | seção 12 cumprida |
| **11. Pessoas** | Especialista em grego; [teste com leitores](teste-com-leitores.md) com trechos do livro | Fichas | — |

**Tamanho do trabalho.** Livros longos vão por blocos de sentido, de até uns 40 versículos, com um commit por bloco pronto. O perfil e a lista de repetições são relidos no começo de cada bloco: é onde a coerência se perde.

**Onde a técnica própria entra:** na redação (fase 5), no peso das passadas (fase 8) e numa pergunta a mais para cada revisor: *"a voz descrita no perfil está no texto, sem exagero?"*

---

## 10. Ferramentas: o que adaptar antes

Hoje os programas **só funcionam com Romanos**. Isto precisa ser feito uma vez, na etapa de ensaio:

| Arquivo | O que está preso a Romanos | O que fazer |
|---|---|---|
| `obter_fontes.py` | Baixa só `Rom.txt` e seu aparato | Receber o livro. MACULA e dicionário já cobrem o NT inteiro |
| `usfm.py` | `LIVROS` tem uma entrada; blocos aceitos: `p`, `m`, `q1`, `q2` | Acrescentar o livro e, se preciso, `b` (espaço entre estrofes) e `d` ou `r` |
| `gerar.py` | O nome vem da chave, com inicial maiúscula | Usar `\h`: "1coríntios" não pode virar título |
| `analisar.py` | Lê `Rom.txt`, filtra `ROM` e o código `045` | Receber o livro. No dicionário, Mateus é 040 e Apocalipse, 066 |
| `verificar.py` | Exceções textuais, termos e conectivos de Romanos | Separar por livro: `OMITIDOS`, `ACRESCENTADOS` e `TERMOS`. Medir também a técnica própria, por exemplo quantos "permanecer" há em João |
| `semelhanca.py` | Posição 44, fixa | Mateus é 39 e Apocalipse, 65 |

Também ajudaria um programa que compare passagens paralelas e mostre **grego igual com português diferente**.

**Nomes de arquivo:** `usfm/NN-XXX.usfm`, com a numeração USFM: Mateus 41-MAT, Marcos 42-MRK, Lucas 43-LUK, João 44-JHN, Atos 45-ACT, Romanos 46-ROM, 1 Coríntios 47-1CO, e assim por diante até Apocalipse 67-REV.

Depois de adaptar, rodar tudo em Romanos: o resultado tem de ser o mesmo de antes.

---

## 11. Modelos prontos

### Perfil do livro (`docs/<livro>/perfil.md`)

```markdown
# <Livro>: perfil

## Em poucas linhas
Quem fala, para quem, em que situação. O que é certo e o que se discute.

## O que o grego mostra
Medidas: tamanho das frases, conectivos, palavras repetidas, vocabulário raro.

## Técnica própria: *<nome>*
- Sinal no grego:
- O que fazemos:
- O que não fazemos:
- Como conferir:
- Passadas do refino que pesam mais:

## Repetições que conduzem o texto
| Grego | Onde | Tradução única |

## Passagens com mais de uma leitura
| Ref. | Leituras | No texto | Nota |

## Variantes que afetam o sentido
| Ref. | SBLGNT | Outra leitura | Decisão |

## Ligações com livros já traduzidos

## Perguntas para a pessoa responsável
```

### Registro por livro

- `docs/<livro>/decisoes-textuais.md`: divergências com o NA28, como em [Romanos](romanos/decisoes-textuais.md)
- `docs/<livro>/decisoes-de-traducao.md`: escolha, nível e motivo, como em [Romanos](romanos/decisoes-de-traducao.md)

### Pedidos aos revisores

Cada revisor trabalha separado, sem ver as conclusões dos outros, e **não edita** o texto.

> **Grego contra português.** Leia cada versículo com o grego. Verifique: (1) o sentido é o mesmo, sem ideia a mais ou a menos; (2) conectivos e repetições continuam; (3) o que é duro ou ambíguo continua assim ou está em nota; (4) preposições, vozes, vocativos e negações; (5) a voz do perfil está presente, sem exagero. Liste só problemas: referência, motivo com a palavra grega, sugestão. Separe erro de opinião.

> **Leitura cega.** Você só tem o português. Leia como quem ouve uma vez. Marque pausa errada, sujeito distante, pronome ambíguo, combinação artificial, eco, conectivo repetido, quebra de tom. Imagens duras e repetições fortes são intencionais. Não sugira frases de Bíblias publicadas.

> **Retrotradução.** Sem consultar o grego, escreva em português simples o que cada versículo afirma, e o que ficou sem resposta ou com dois sentidos.

### Trechos para o teste com leitores

Escolher sete por livro: o ponto central, o mais difícil, um diálogo ou mudança de voz, um trecho longo, um com a técnica própria bem visível, um que divide leitores e o final.

---

## 12. Quando um livro está pronto

- [ ] Todos os versículos do texto-base estão lá, e as ausências têm nota
- [ ] `verificar.py` sem erros; cada alerta foi decidido no grego
- [ ] A técnica própria foi conferida pelo critério do perfil
- [ ] Termos comuns iguais aos dos livros anteriores, ou diferença registrada
- [ ] Passagens paralelas e citações repetidas comparadas
- [ ] Dúvidas reais em nota; nenhuma explicação dentro do texto
- [ ] Todo versículo refinado voltou ao grego
- [ ] Semelhança medida e registrada, com trechos longos explicados
- [ ] Leitura do livro inteiro, de uma vez
- [ ] Decisões, glossário e créditos atualizados
- [ ] Aviso de rascunho mantido enquanto não houver revisão humana

**O que este guia não resolve.** Ele foi escrito por IA, a partir de um livro só. As técnicas próprias são hipóteses apoiadas em contagens, ainda não testadas. A cada livro terminado, volte aqui: corrija o que não funcionou e acrescente à seção 2 o que se aprendeu.
