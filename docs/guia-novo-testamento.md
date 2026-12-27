# Guia para traduzir o Novo Testamento

Este guia leva para os outros 26 livros o que aprendemos em Romanos. Quem o seguir, pessoa ou IA, deve conseguir começar um livro novo sem conhecer a história do projeto.

**Para começar um livro**, basta pedir:

> Traduza **[livro]** seguindo `docs/guia-novo-testamento.md`. Faça primeiro o perfil do livro e me mostre antes de traduzir.

## Índice

1. [O que vale para todos os livros](#1-o-que-vale-para-todos-os-livros)
2. [O que Romanos ensinou](#2-o-que-romanos-ensinou)
3. [Como cada autor escreve e o que isso exige](#3-como-cada-autor-escreve-e-o-que-isso-exige)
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

## 3. Como cada autor escreve e o que isso exige

**A tradução é uma só.** O português segue o mesmo método em todos os livros. O autor não muda o nosso estilo; muda as dificuldades que o tradutor encontra. Para cada dificuldade, usa-se a técnica que a resolve.

| No grego | Onde aparece mais | Técnica |
|---|---|---|
| Presente usado para contar o passado | Marcos, João, Mateus | Traduzir no passado |
| "E" (καί) no começo de quase toda frase | Marcos, Apocalipse | Traduzir conforme a função; não repetir todos |
| Οὖν que só dá sequência à narrativa | João | Não traduzir sempre por "portanto": pode ser "então" ou nada |
| Poucas palavras, muito repetidas | João, 1 João | Mesma palavra em português quando o sentido for o mesmo |
| Frases muito longas | Efésios, Colossenses, 2 Pedro | Dividir, repetindo o sujeito e mantendo a ligação |
| Muitos particípios | Judas, 1 e 2 Pedro, Atos | Definir a relação de cada um: tempo, causa, modo, condição ou ordem |
| Argumento encadeado | Romanos, Gálatas, Hebreus | Conferir cada conectivo |
| Expressões semíticas | Evangelhos, Apocalipse | Traduzir o sentido, não a forma: "respondendo, disse" vira "respondeu" |
| Palavras raras | Atos, Lucas, Hebreus | Consultar dicionário e contexto; nota se houver dúvida |
| Gramática fora do comum | Apocalipse | Português correto; nota só se afetar o sentido |

A técnica se decide **no versículo**, pelo que está no grego. A tabela só avisa o que esperar.

**Autoria.** Hebreus é anônimo, e a autoria de outras cartas é discutida **[G]**. A tradução não depende de resolver isso: trabalha-se com o grego que está no texto.

**Livros do mesmo autor ou com ligação entre si** usam o mesmo vocabulário:

- **Lucas e Atos:** termos de narrativa.
- **João e 1–3 João:** "permanecer", "verdade", "mundo", "testemunho".
- **Cartas de Paulo:** o glossário de Romanos é o ponto de partida.
- **Mateus, Marcos e Lucas:** passagens iguais em grego ficam iguais em português; as diferentes ficam diferentes (seção 5).

---

## 4. Regras por gênero

### Narrativa (Evangelhos e Atos)

- **Καί no começo da frase** é o normal da narrativa grega. Vira "e", outro conectivo leve ou nada. Decide-se pela função em cada frase.
- **Presente histórico** ("e diz a ele") vai em geral para o passado.
- **Imperfeito e aoristo:** aproveitar "fazia" e "fez". O português marca bem a diferença.
- **"Respondendo, disse"** vira "respondeu". É hábito semítico, sem peso próprio.
- **Ἰδού** tem função: chama a atenção. "Veja", "vejam", "de repente", "eis" só se nada mais couber. Decidir caso a caso, sem apagar por sistema.
- **Diálogo:** quem fala precisa ficar claro para quem só ouve. Trocar "ele" pelo nome quando houver dois "eles".
- **Aramaico no texto** (Mc 5:41) fica em aramaico, com a tradução que o próprio autor dá.

### Parábolas e ditos

- Não explicar a moral nem acrescentar conclusão.
- Paradoxo e exagero ficam: "camelo", "trave no olho", "odiar pai e mãe".
- Manter o paralelismo quando o português permitir.

### Cartas

- Valem as regras de Romanos: conectivos, argumento, vocativos, "não só… mas".
- Fórmulas de abertura e despedida iguais em grego ficam iguais em português.
- "Vocês" ou "você" conforme o grego. Nas cartas a uma pessoa (Timóteo, Tito, Filemom), cuidar das mudanças para o plural.
- Citações de frases dos leitores: usar aspas só quando for quase consenso, com nota (1Co 6:12; 7:1).

### Hinos, orações e poesia

- Diagramar como poesia só quando a estrutura for clara. Hinos sugeridos por estudiosos (Fp 2:6-11; Cl 1:15-20) ficam em prosa, com nota se for útil.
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

As técnicas são as da seção 3. O perfil de cada livro confirma e completa a ficha.

### Evangelhos e Atos

**Mateus**
- *Como o autor escreve:* Repete fórmulas: "para que se cumprisse", "vocês ouviram… eu, porém, digo". "Então" (τότε) aparece 90 vezes e "céu", 82.
- *Técnica de tradução:* Traduzir igual cada fórmula repetida. Presente histórico no passado. Conferir os paralelos com Marcos e Lucas.
- *Passagens difíceis:* 1:1 ("livro da origem"); 5:3; 5:22 (*raca*, geena); 6:13; 16:18 (Pedro e pedra); 27:16.

**Marcos**
- *Como o autor escreve:* Liga quase tudo com "e" (97 vezes por mil palavras), usa muito o presente histórico e "logo" (εὐθύς, 42 vezes).
- *Técnica de tradução:* Presente histórico no passado. "E" e "logo" conforme a função em cada frase. Aramaico mantido, com a tradução que o autor dá.
- *Passagens difíceis:* 1:1 e 1:41 (seção 6); 5:41; 16:8 e 16:9-20.

**Lucas**
- *Como o autor escreve:* Vocabulário amplo, com 289 palavras que só ele usa. 1:1-4 é um período longo; a partir de 1:5 há muitas expressões semíticas.
- *Técnica de tradução:* Dividir períodos longos. Expressões semíticas pelo sentido. Palavras raras no dicionário. Cânticos dos capítulos 1 e 2 como poesia.
- *Passagens difíceis:* 2:14; 16:1-9; 22:19-20; 22:43-44; 23:34.

**João**
- *Como o autor escreve:* Vocabulário pequeno e repetido: "crer" 98 vezes, "Pai" 136, "mundo" 78. Οὖν aparece 198 vezes, em geral só como sequência.
- *Técnica de tradução:* Mesma palavra para o mesmo sentido. Οὖν conforme a função. Presente histórico no passado. Duplo sentido em nota.
- *Passagens difíceis:* 1:14; 1:18; 1:34; 2:4; 3:3 (ἄνωθεν, "de novo" e "do alto"); 7:53–8:11; 21:15-17 (dois verbos para amar).

**Atos**
- *Como o autor escreve:* Frase média de 25 palavras, muitos particípios e 421 palavras que só aparecem ali, várias de navegação e administração.
- *Técnica de tradução:* Dividir frases. Definir a relação de cada particípio. Termos técnicos no dicionário.
- *Passagens difíceis:* 9, 22 e 26 (três relatos da conversão de Paulo, com as diferenças mantidas); 13:48; 16:10 (começo do "nós"); 19:32; 20:28; versículos ausentes (seção 6).

### Cartas de Paulo

**Romanos**
- *Como o autor escreve:* Argumento encadeado: γάρ aparece 143 vezes. Termos repetidos, como "lei", 74 vezes.
- *Técnica de tradução:* Conferir cada conectivo. Mesma palavra para os termos-chave.
- *Passagens difíceis:* Já traduzido. Ver [decisões de tradução](romanos/decisoes-de-traducao.md).

**1 Coríntios**
- *Como o autor escreve:* Responde a perguntas da igreja (7:1) e muda de assunto várias vezes. Pode citar frases dos leitores. "Corpo" aparece 46 vezes.
- *Técnica de tradução:* Marcar a mudança de assunto. Aspas só onde a citação for quase consenso, com nota. "Corpo" sempre "corpo", se o sentido permitir.
- *Passagens difíceis:* 6:12; 7:1; 11:3-10 (κεφαλή, "cabeça"); 13:3; 14:34-35.

**2 Coríntios**
- *Como o autor escreve:* Frases interrompidas e muito "nós", nem sempre com o mesmo alcance. "Gloriar-se" aparece 20 vezes; "consolo" e "consolar", 29.
- *Técnica de tradução:* Completar só o que a gramática portuguesa exige. Traduzir "nós" como "nós", com nota se houver dúvida. Mesma palavra para os termos repetidos.
- *Passagens difíceis:* 3:17-18; 5:3; 5:21; 8–9 (χάρις com vários sentidos); 11:1–12:13 (ironia, sem explicar no texto).

**Gálatas**
- *Como o autor escreve:* Argumento próximo do de Romanos: "lei" 32 vezes, "fé" 22, "carne" 18.
- *Técnica de tradução:* Mesmos termos de Romanos. Conferir cada conectivo. Não suavizar o que é duro no grego.
- *Passagens difíceis:* 2:16 e 3:22 (fé em Cristo ou fidelidade de Cristo, com nota como em Rm 3:22); 3:16 ("descendência" no singular); 3:24 (παιδαγωγός); 4:3 (στοιχεῖα); 5:12.

**Efésios**
- *Como o autor escreve:* As frases mais longas do NT, com média de 44 palavras; 1:3-14 é uma só.
- *Técnica de tradução:* Dividir, repetindo o sujeito e mantendo a ligação. Mesmos termos de Colossenses.
- *Passagens difíceis:* 1:1 ("em Éfeso"); 1:10; 5:21-22 (o v. 22 não tem verbo e depende do 21).

**Filipenses**
- *Como o autor escreve:* Repete "pensar" (φρονέω), 10 vezes, e "alegrar-se" e "alegria", 14.
- *Técnica de tradução:* Mesma palavra para os termos repetidos, quando o sentido for o mesmo. Dividir frases longas.
- *Passagens difíceis:* 2:6 (ἁρπαγμός); 2:7 ("esvaziou-se"); 3:2; 3:9 (fé de Cristo).

**Colossenses**
- *Como o autor escreve:* Frase média de 40 palavras. "Todo" (πᾶς) aparece 39 vezes em 95 versículos.
- *Técnica de tradução:* Dividir, mantendo o sujeito. Conferir se nenhum "todo" se perdeu.
- *Passagens difíceis:* 1:7; 1:15 ("primogênito"); 1:24; 2:8 e 2:20 (στοιχεῖα, como em Gálatas); 2:18 e 2:23 (obscuros).

**1 Tessalonicenses**
- *Como o autor escreve:* "Irmãos" aparece 19 vezes em 89 versículos. Repete "vocês sabem".
- *Técnica de tradução:* Manter vocativos e repetições. Dividir frases longas.
- *Passagens difíceis:* 2:7 (seção 6); 4:4 (σκεῦος: corpo ou esposa); 4:13-18.

**2 Tessalonicenses**
- *Como o autor escreve:* Frase média de 33 palavras. O capítulo 2 deixa informações sem explicar.
- *Técnica de tradução:* Dividir frases. Não completar no texto o que o grego deixa em aberto.
- *Passagens difíceis:* 2:6-7 ("o que detém" e "aquele que detém", sem identificar); 2:13.

**1 Timóteo**
- *Como o autor escreve:* Muitas instruções e listas. 67 palavras que só aparecem ali. Repete "ensino" e "piedade", 8 vezes cada.
- *Técnica de tradução:* Palavras raras no dicionário. Mesma tradução para as fórmulas comuns a 2 Timóteo e Tito, como "esta palavra é digna de confiança".
- *Passagens difíceis:* 2:12 (αὐθεντεῖν); 2:15; 3:2; 3:11 (mulheres ou esposas); 3:16.

**2 Timóteo**
- *Como o autor escreve:* Muitos imperativos e nomes de pessoas. 60 palavras que só aparecem ali.
- *Técnica de tradução:* Palavras raras no dicionário. Mesmas fórmulas de 1 Timóteo e Tito.
- *Passagens difíceis:* 1:12 ("o que me foi confiado" ou "o que confiei"); 2:11-13; 3:16.

**Tito**
- *Como o autor escreve:* Listas de qualidades. "Salvador" aparece 6 vezes, ora para Deus, ora para Cristo.
- *Técnica de tradução:* Mesma palavra para os termos repetidos. Conferir os conectivos entre instrução e motivo (2:11; 3:3).
- *Passagens difíceis:* 1:5-7 (presbítero e supervisor); 1:12; 2:13 (uma ou duas pessoas).

**Filemom**
- *Como o autor escreve:* Frases longas. Há um jogo entre *inútil* e *útil* no v. 11, ligado ao nome Onésimo.
- *Técnica de tradução:* Dividir frases, mantendo a ordem do pedido. Nota para o jogo de palavras.
- *Passagens difíceis:* v. 6 (obscuro); v. 10-11; v. 16 ("escravo").

### Hebreus e cartas gerais

**Hebreus**
- *Como o autor escreve:* Argumento longo, com muitas comparações e citações. 133 palavras que só aparecem ali. "Superior" (κρείττων) aparece 13 vezes e "aliança", 17.
- *Técnica de tradução:* Conferir cada conectivo. Dividir frases. Mesma palavra para os termos repetidos. Deixar claro quem fala em cada citação.
- *Passagens difíceis:* 1:1-4; 2:9 e 11:11 (seção 6); 6:4-6; 9:16-17 (aliança e testamento).

**Tiago**
- *Como o autor escreve:* A maior taxa de imperativos do NT: 35 por mil palavras. Liga frases repetindo uma palavra (1:2-5).
- *Técnica de tradução:* Manter a palavra que liga as frases, quando couber. "Fé", "obras" e "justificar" como em Romanos.
- *Passagens difíceis:* 2:14-26 (não resolver na tradução a tensão com Paulo); 4:5.

**1 Pedro**
- *Como o autor escreve:* Muitos particípios, alguns com valor de ordem. "Sofrer" aparece 12 vezes e "como" (ὡς), 27.
- *Técnica de tradução:* Definir a relação de cada particípio. Manter as comparações.
- *Passagens difíceis:* 2:9; 3:1-7; 3:18; 3:19 (espíritos em prisão); 3:21.

**2 Pedro**
- *Como o autor escreve:* Frase média de 39 palavras, muitos particípios e 52 palavras que só aparecem ali.
- *Técnica de tradução:* Dividir frases. Palavras raras no dicionário. Comparar o capítulo 2 com Judas.
- *Passagens difíceis:* 1:1 (uma ou duas pessoas, como Tt 2:13); 1:20; 3:10.

**1 João**
- *Como o autor escreve:* Só 193 palavras de conteúdo diferentes. "Amar" e "amor" somam 46 usos, "conhecer" 25, "permanecer" 24.
- *Técnica de tradução:* Mesma palavra para o mesmo sentido, sem trocar por sinônimo. Mesmos termos do Evangelho de João.
- *Passagens difíceis:* 2:2 e 4:10 (ἱλασμός, a comparar com Rm 3:25); 3:6 e 3:9 (tensão com 1:8); 5:7-8; 5:18.

**2 João**
- *Como o autor escreve:* Vocabulário de 1 João: "verdade" 5 vezes, "mandamento" 4.
- *Técnica de tradução:* Mesmos termos de 1 João.
- *Passagens difíceis:* v. 1 ("senhora eleita": pessoa ou igreja).

**3 João**
- *Como o autor escreve:* Carta pessoal curta, com três nomes: Gaio, Diótrefes e Demétrio.
- *Técnica de tradução:* Mesmos termos de 1 João. Deixar claro de quem se fala.
- *Passagens difíceis:* v. 2 (fórmula comum de saudação em cartas).

**Judas**
- *Como o autor escreve:* A maior proporção de particípios do NT. Muitos exemplos em série. "Estes" aparece 9 vezes.
- *Técnica de tradução:* Definir a relação de cada particípio. Traduzir "estes" igual ao longo da carta. Comparar com 2 Pedro 2.
- *Passagens difíceis:* v. 5; v. 9 e 14 (tradições fora da Bíblia hebraica); v. 22-23.

### Apocalipse

**Apocalipse**
- *Como o autor escreve:* "E" abre quase toda frase (114 vezes por mil palavras). Muitas expressões semíticas e gramática fora do comum (1:4). Fórmulas e números repetidos: "sete", 55 vezes.
- *Técnica de tradução:* "E" conforme a função; não repetir todos. Português correto, com nota só se a gramática afetar o sentido. Fórmulas repetidas iguais. Cânticos como poesia.
- *Passagens difíceis:* 1:4; 1:10; 5:10; 13:18; 15:3; 20:4-6.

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
| **2. Perfil** | Ver como o autor escreve; medir o grego; escolher as técnicas da seção 3; listar repetições, disputas e variantes | `docs/<livro>/perfil.md` | **a pessoa responsável aprovou** |
| **3. Glossário** | Reunir termos novos; conferir com o que já existe | Glossário atualizado | nenhum termo comum mudou sem registro |
| **4. Piloto** | Traduzir um trecho típico, de 20 a 30 versículos | Trecho para leitura | passou pela checagem do método |
| **5. Tradução** | Bloco por bloco: análise, esboço literal, redação | USFM completo | cada bloco passou pela checagem do método |
| **6. Auditoria** | `verificar.py --relatorio`; notas da SIL e da unfoldingWord como lista de dúvidas | Alertas decididos | nenhum erro; cada alerta foi olhado |
| **7. Revisões** | Grego contra português; leitura cega; retrotradução | Apontamentos com decisão | nada aceito sem conferir o grego |
| **8. Refino** | Cinco passadas, iguais em todos os livros; volta ao grego | Texto refinado | todo versículo mudado foi reconferido |
| **9. Independência** | `semelhanca.py` | Números no documento jurídico | trechos longos em comum explicados ou refeitos do grego |
| **10. Leitura final** | Livro inteiro, de uma vez, ao lado dos livros irmãos | Decisões registradas, versão nova | seção 12 cumprida |
| **11. Pessoas** | Especialista em grego; [teste com leitores](teste-com-leitores.md) com trechos do livro | Fichas | — |

**Tamanho do trabalho.** Livros longos vão por blocos de sentido, de até uns 40 versículos, com um commit por bloco pronto. O perfil e a lista de repetições são relidos no começo de cada bloco: é onde a coerência se perde.

---

## 10. Ferramentas: o que adaptar antes

Hoje os programas **só funcionam com Romanos**. Isto precisa ser feito uma vez, na etapa de ensaio:

| Arquivo | O que está preso a Romanos | O que fazer |
|---|---|---|
| `obter_fontes.py` | Baixa só `Rom.txt` e seu aparato | Receber o livro. MACULA e dicionário já cobrem o NT inteiro |
| `usfm.py` | `LIVROS` tem uma entrada; blocos aceitos: `p`, `m`, `q1`, `q2` | Acrescentar o livro e, se preciso, `b` (espaço entre estrofes) e `d` ou `r` |
| `gerar.py` | O nome vem da chave, com inicial maiúscula | Usar `\h`: "1coríntios" não pode virar título |
| `analisar.py` | Lê `Rom.txt`, filtra `ROM` e o código `045` | Receber o livro. No dicionário, Mateus é 040 e Apocalipse, 066 |
| `verificar.py` | Exceções textuais, termos e conectivos de Romanos | Separar por livro: `OMITIDOS`, `ACRESCENTADOS` e `TERMOS`. Conferir também as palavras repetidas de cada livro, por exemplo quantos "permanecer" há em João |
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

## Como o autor escreve
Medidas: tamanho das frases, conectivos, palavras repetidas, vocabulário raro.

## Dificuldades do grego e técnicas
| No grego | Exemplos | Técnica (seção 3 do guia) |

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

> **Grego contra português.** Leia cada versículo com o grego. Verifique: (1) o sentido é o mesmo, sem ideia a mais ou a menos; (2) conectivos e repetições continuam; (3) o que é duro ou ambíguo continua assim ou está em nota; (4) preposições, vozes, vocativos e negações. Liste só problemas: referência, motivo com a palavra grega, sugestão. Separe erro de opinião.

> **Leitura cega.** Você só tem o português. Leia como quem ouve uma vez. Marque pausa errada, sujeito distante, pronome ambíguo, combinação artificial, eco, conectivo repetido, quebra de tom. Imagens duras e repetições fortes são intencionais. Não sugira frases de Bíblias publicadas.

> **Retrotradução.** Sem consultar o grego, escreva em português simples o que cada versículo afirma, e o que ficou sem resposta ou com dois sentidos.

### Trechos para o teste com leitores

Escolher sete por livro: o ponto central, o mais difícil, um diálogo ou mudança de assunto, um trecho longo, um com palavras repetidas, um que divide leitores e o final.

---

## 12. Quando um livro está pronto

- [ ] Todos os versículos do texto-base estão lá, e as ausências têm nota
- [ ] `verificar.py` sem erros; cada alerta foi decidido no grego
- [ ] As dificuldades listadas no perfil foram resolvidas com a técnica indicada
- [ ] Termos comuns iguais aos dos livros anteriores, ou diferença registrada
- [ ] Passagens paralelas e citações repetidas comparadas
- [ ] Dúvidas reais em nota; nenhuma explicação dentro do texto
- [ ] Todo versículo refinado voltou ao grego
- [ ] Semelhança medida e registrada, com trechos longos explicados
- [ ] Leitura do livro inteiro, de uma vez
- [ ] Decisões, glossário e créditos atualizados
- [ ] Aviso de rascunho mantido enquanto não houver revisão humana

**O que este guia não resolve.** Ele foi escrito por IA, a partir de um livro só. Fora de Romanos, as fichas e as propostas de vocabulário ainda não foram testadas em tradução. A cada livro terminado, volte aqui: corrija o que não funcionou e acrescente à seção 2 o que se aprendeu.
