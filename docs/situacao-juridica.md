# Situação jurídica

Resumo do que pesquisamos. Não é parecer jurídico.

| Questão | Situação |
|---|---|
| Traduzir a Bíblia | Livre. O texto bíblico está em domínio público |
| Usar o texto grego do SBLGNT | Permitido pela licença CC BY 4.0, com crédito |
| Usar o texto hebraico (WLC) | Livre. Domínio público |
| Parecer com outras traduções | Medido; não encontramos problema. Ver abaixo |
| Usar, adaptar e vender este texto | Livre, pela CC0 |
| Nome "Tradução Pública" (TP) | Não achamos outra Bíblia com esse nome na internet nem no GitHub. Falta buscar no INPI |

## Outras traduções

Pela [Lei 9.610/98](https://legis.senado.leg.br/norma/551486/publicacao/15716667), art. 14, quem traduz uma obra em domínio público não pode impedir outra tradução, "salvo se for cópia da sua". Os métodos não são protegidos (art. 8º); a redação, sim.

A lei não fixa uma porcentagem proibida. O que decide é se uma tradução foi usada como base da outra, e isso se vê caso a caso. A nossa parte do grego, com esboço próprio, e as escolhas difíceis estão registradas. Não encontramos processo no Brasil sobre semelhança entre traduções da Bíblia.

### O que medimos

`ferramentas/semelhanca.py` compara cada versículo com 16 versões; a tabela mostra dez. O índice é a parte das nossas sequências de cinco palavras que a outra versão também tem no mesmo versículo.

| Livro | NAA | NVI | Almeida Séc. 21 | JFAA | ARA | KJA | NVT | NTLH | TB (livre) | Bíblia Livre (livre) |
|---|---|---|---|---|---|---|---|---|---|---|
| Gênesis | 19,7% | 13,4% | 15,0% | 10,7% | 9,9% | 7,8% | 7,4% | 6,4% | 9,9% | 7,4% |
| Êxodo | 18,0% | 13,9% | 15,5% | 10,8% | 10,0% | 7,8% | 8,4% | 6,0% | 8,0% | 6,5% |
| Levítico | 14,9% | 14,1% | 14,2% | 8,3% | 8,3% | 5,6% | 7,2% | 3,1% | 7,2% | 4,1% |
| Números | 16,5% | 14,0% | 17,4% | 10,1% | 9,8% | 6,7% | 8,6% | 5,7% | 8,8% | 6,3% |
| Deuteronômio | 14,2% | 13,0% | 10,7% | 8,1% | 7,6% | 4,9% | 5,2% | 2,8% | 6,7% | 4,4% |
| Josué | 18,1% | 13,8% | 14,9% | 11,1% | 10,1% | 7,5% | 8,8% | 5,6% | 9,9% | 6,8% |
| Juízes | 17,6% | 12,2% | 14,9% | 10,3% | 8,4% | 6,5% | 7,8% | 6,0% | 7,8% | 6,6% |
| Rute | 14,1% | 9,1% | 9,0% | 4,2% | 3,2% | 3,0% | 6,0% | 4,6% | 4,4% | 3,3% |
| 1 Samuel | 18,6% | 11,0% | 12,7% | 9,4% | 8,4% | 5,4% | 6,1% | 4,9% | 7,7% | 5,6% |
| 2 Samuel | 19,9% | 11,1% | 14,5% | 12,1% | 10,4% | 7,1% | 6,7% | 4,6% | 10,4% | 6,9% |
| 1 Reis | 19,8% | 13,7% | 15,8% | 13,5% | 11,7% | 7,9% | 8,2% | 4,3% | 11,0% | 8,0% |
| 2 Reis | 21,4% | 12,8% | 15,7% | 15,3% | 13,0% | 8,1% | 9,0% | 4,3% | 11,7% | 9,9% |
| 1 Crônicas | 21,1% | 14,9% | 18,1% | 15,8% | 15,5% | 10,4% | 10,1% | 4,2% | 15,3% | 12,6% |
| 2 Crônicas | 21,4% | 13,6% | 18,1% | 16,6% | 14,4% | 8,7% | 8,5% | 5,5% | 13,2% | 9,1% |
| Esdras | 22,0% | 14,7% | 22,0% | 18,1% | 17,2% | 12,1% | 6,9% | 7,2% | 18,4% | 17,1% |
| Neemias | 20,9% | 13,0% | 18,8% | 14,8% | 14,9% | 9,7% | 7,7% | 5,4% | 14,3% | 14,4% |
| Ester | 18,9% | 9,7% | 14,0% | 13,9% | 13,6% | 6,5% | 5,7% | 4,5% | 11,8% | 13,2% |
| Jó | 11,9% | 6,5% | 8,4% | 7,4% | 6,9% | 3,4% | 3,2% | 2,0% | 6,4% | 5,5% |
| Salmos | 16,1% | 12,9% | 12,4% | 13,6% | 11,7% | 6,8% | 5,3% | 3,4% | 10,0% | 8,8% |
| Provérbios | 14,9% | 8,7% | 10,7% | 8,9% | 7,0% | 3,4% | 3,7% | 1,9% | 7,1% | 7,9% |
| Eclesiastes | 12,7% | 8,9% | 10,4% | 7,9% | 8,4% | 4,4% | 3,5% | 3,5% | 8,7% | 6,3% |
| Cântico dos Cânticos | 17,3% | 12,8% | 11,2% | 9,3% | 10,4% | 5,7% | 5,3% | 4,9% | 9,9% | 7,8% |
| Isaías | 13,6% | 10,4% | 10,7% | 9,1% | 8,4% | 5,0% | 3,5% | 2,1% | 7,2% | 7,2% |
| Jeremias | 20,1% | 13,1% | 14,1% | 12,0% | 13,0% | 7,2% | 5,4% | 3,3% | 10,0% | 11,0% |
| Lamentações | 12,6% | 5,9% | 8,0% | 9,9% | 10,9% | 2,6% | 1,2% | 1,4% | 8,1% | 7,1% |
| Ezequiel | 16,4% | 9,7% | 10,8% | 8,6% | 8,5% | 3,6% | 3,8% | 1,8% | 7,2% | 8,0% |
| Daniel | 20,2% | 12,1% | 14,7% | 12,6% | 12,4% | 7,1% | 5,5% | 4,1% | 11,5% | 10,5% |
| Oseias | 15,6% | 10,2% | 13,1% | 10,2% | 9,6% | 4,4% | 2,9% | 1,6% | 8,2% | 8,9% |
| Joel | 14,5% | 16,7% | 13,6% | 12,5% | 10,2% | 5,5% | 4,0% | 2,9% | 8,7% | 8,5% |
| Amós | 15,0% | 10,7% | 10,2% | 9,9% | 10,0% | 5,1% | 3,6% | 1,7% | 9,0% | 8,5% |
| Obadias | 15,5% | 10,9% | 11,4% | 6,6% | 8,8% | 5,7% | 2,6% | 1,1% | 3,1% | 7,9% |
| Jonas | 13,6% | 14,6% | 8,6% | 5,7% | 6,7% | 4,4% | 4,8% | 5,3% | 4,9% | 6,1% |
| Miqueias | 15,1% | 8,3% | 11,4% | 9,8% | 9,9% | 3,9% | 2,5% | 0,8% | 7,5% | 7,4% |
| Naum | 15,5% | 10,7% | 5,8% | 4,0% | 7,5% | 3,2% | 1,8% | 1,7% | 3,5% | 4,2% |
| Habacuque | 10,6% | 5,3% | 10,8% | 10,1% | 8,4% | 5,1% | 1,7% | 1,7% | 9,3% | 5,7% |
| Sofonias | 15,7% | 10,3% | 12,3% | 12,1% | 12,2% | 6,1% | 1,7% | 1,5% | 9,4% | 9,0% |
| Ageu | 24,1% | 15,7% | 13,9% | 17,4% | 14,4% | 5,0% | 7,4% | 4,5% | 12,6% | 13,7% |
| Zacarias | 22,2% | 14,7% | 17,4% | 15,0% | 14,9% | 7,2% | 8,2% | 2,7% | 10,8% | 15,5% |
| Malaquias | 19,4% | 14,0% | 15,1% | 14,2% | 13,2% | 4,5% | 7,6% | 1,6% | 8,0% | 9,8% |
| Mateus | 26,1% | 23,4% | 17,2% | 13,2% | 12,5% | 12,4% | 12,1% | 10,7% | 12,4% | 15,1% |
| Marcos | 21,8% | 18,2% | 15,1% | 11,1% | 10,6% | 7,9% | 9,3% | 9,2% | 10,1% | 12,4% |
| Lucas | 21,6% | 19,9% | 15,4% | 11,4% | 10,1% | 8,9% | 9,2% | 10,9% | 11,6% | 11,9% |
| João | 26,7% | 18,0% | 19,2% | 17,0% | 14,4% | 13,5% | 9,9% | 12,3% | 15,9% | 10,5% |
| Atos | 16,5% | 15,8% | 14,9% | 10,0% | 9,3% | 8,3% | 8,2% | 8,7% | 10,0% | 8,2% |
| Romanos | 12,5% | 9,6% | 11,5% | 8,7% | 8,2% | 6,7% | 3,8% | 3,6% | 9,1% | 10,7% |
| 1 Coríntios | 15,6% | 14,5% | 12,6% | 11,4% | 9,7% | 8,4% | 5,8% | 6,2% | 10,6% | 9,2% |
| 2 Coríntios | 16,0% | 10,6% | 10,5% | 10,5% | 8,9% | 6,9% | 3,9% | 4,2% | 8,6% | 7,6% |
| Gálatas | 20,3% | 17,5% | 17,1% | 14,1% | 12,8% | 10,9% | 5,6% | 5,2% | 12,6% | 15,5% |
| Efésios | 20,2% | 18,3% | 15,4% | 13,1% | 12,4% | 11,8% | 5,7% | 4,4% | 12,3% | 16,2% |
| Filipenses | 15,8% | 12,8% | 12,1% | 10,1% | 9,5% | 7,2% | 5,0% | 3,0% | 10,8% | 11,6% |
| Colossenses | 17,7% | 15,7% | 9,6% | 9,9% | 7,0% | 7,8% | 5,2% | 4,4% | 9,1% | 11,6% |
| 1 Tessalonicenses | 14,8% | 15,1% | 10,6% | 8,4% | 8,0% | 7,2% | 6,0% | 6,2% | 8,1% | 11,5% |
| 2 Tessalonicenses | 21,7% | 16,9% | 12,6% | 14,1% | 12,9% | 10,5% | 6,2% | 5,9% | 10,0% | 12,2% |
| 1 Timóteo | 16,8% | 14,1% | 13,9% | 12,0% | 10,4% | 10,3% | 4,8% | 5,4% | 8,9% | 15,7% |
| 2 Timóteo | 15,2% | 17,5% | 16,9% | 13,3% | 8,4% | 11,0% | 6,9% | 4,6% | 11,2% | 14,5% |
| Tito | 14,0% | 10,0% | 7,7% | 8,1% | 9,1% | 5,7% | 3,7% | 5,2% | 6,9% | 8,8% |
| Filemom | 17,5% | 13,6% | 12,4% | 12,1% | 6,5% | 11,2% | 6,8% | 10,9% | 8,3% | 9,2% |
| Hebreus | 17,1% | 16,0% | 16,1% | 11,6% | 10,3% | 8,9% | 6,9% | 5,4% | 10,9% | 14,0% |
| Tiago | 19,4% | 16,9% | 14,8% | 11,4% | 9,1% | 9,8% | 8,1% | 7,1% | 12,0% | 11,7% |
| 1 Pedro | 13,1% | 16,6% | 12,4% | 10,0% | 6,1% | 6,6% | 7,0% | 7,1% | 8,2% | 10,0% |
| 2 Pedro | 15,6% | 13,5% | 11,5% | 7,7% | 9,2% | 8,6% | 7,9% | 7,9% | 8,4% | 9,7% |
| 1 João | 28,5% | 25,1% | 25,3% | 22,8% | 19,0% | 19,1% | 13,5% | 10,6% | 21,1% | 23,5% |
| 2 João | 24,5% | 21,3% | 17,1% | 11,6% | 18,1% | 13,0% | 7,9% | 7,4% | 6,0% | 6,9% |
| 3 João | 16,4% | 11,9% | 13,2% | 11,4% | 9,6% | 7,3% | 5,5% | 8,7% | 8,2% | 5,5% |
| Judas | 9,7% | 12,9% | 8,0% | 6,6% | 6,0% | 7,0% | 4,4% | 3,0% | 7,2% | 6,6% |
| Apocalipse | 26,9% | 21,6% | 21,3% | 21,9% | 18,6% | 14,5% | 13,1% | 12,0% | 20,3% | 17,5% |

Duas traduções do mesmo grego sempre coincidem em alguma medida. Pela mesma conta, as Bíblias publicadas também se parecem entre si em 1 Coríntios:

| Comparação | 1 Coríntios |
|---|---|
| NAA com Almeida Revista e Atualizada, da qual ela é revisão | 43,8% |
| NVI com King James Atualizada | 28,5% |
| NVI com NAA | 17,0% |
| **Nossa com NAA** | **15,6%** |
| **Nossa com NVI** | **14,5%** |

- **Trechos longos em comum** foram refeitos a partir do grego: vinte versículos em 1 Coríntios. O que sobrou é, na maior parte, grego literal ou texto muito conhecido, como 1 Coríntios 11:25 e 15:3.
- **Alguns versículos curtos são idênticos** aos de outras versões, como Romanos 3:10 e 10:13 e 1 Coríntios 3:23 e 8:3. São frases quase literais.
- **João e 1 João têm números mais altos**, porque as frases são curtas, simples e muito repetidas. As Bíblias publicadas também se parecem mais entre si nesses livros: em João, a NVI tem 18% em comum com a NAA, e a ARA, 39% com a NAA.
- **No Apocalipse acontece o mesmo**, por causa das fórmulas e listas repetidas. Ali a NVI tem 22% em comum com a NAA, a Almeida Século 21, 25% com a NAA, e a ARA, 52% com a NAA.
- **O índice é um alarme, não uma prova.** Ele ajuda a achar o que rever.

## Por que CC0

O objetivo é o uso livre por qualquer pessoa. O texto foi feito com ajuda de inteligência artificial, e por isso não é certo que exista direito autoral sobre ele. Uma licença com condições, como a CC BY, só obriga onde esse direito existe. A [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.pt-br) resolve: se houver direito, renunciamos a ele.

- Qualquer um pode copiar, alterar e vender, sem dar crédito.
- A escolha não pode ser desfeita para quem já recebeu o texto.
- A CC0 cobre só os direitos de quem fez esta tradução, não os de terceiros.

## Materiais de terceiros

| Material | Licença | Onde está |
|---|---|---|
| SBL Greek New Testament | CC BY 4.0 | `fontes/sblgnt/`, com crédito |
| MACULA Greek | CC BY 4.0 | Só consulta; não está no repositório |
| Dicionário das Sociedades Bíblicas Unidas | CC BY-SA 4.0 | Só consulta; citamos números de domínio |
| Notas para tradutores da SIL e da unfoldingWord | CC BY-SA 4.0 | Só consulta, como lista de dúvidas; nada foi copiado |

A CC0 **não** se aplica a esses materiais. Detalhes em [ATRIBUICOES.md](../ATRIBUICOES.md).
