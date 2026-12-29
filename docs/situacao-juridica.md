# Situação jurídica

Resumo do que pesquisamos. Não é parecer jurídico.

| Questão | Situação |
|---|---|
| Traduzir a Bíblia | Livre. O texto bíblico está em domínio público |
| Usar o texto grego do SBLGNT | Permitido pela licença CC BY 4.0, com crédito |
| Usar o texto hebraico (WLC) | Livre. Domínio público |
| Parecer com outras traduções | Medido; não encontramos problema. Ver abaixo |
| Usar, adaptar e vender este texto | Permitido pela licença CC BY 4.0, com crédito |
| Nome "Tradução Pública" (TP) | Não achamos outra Bíblia com esse nome na internet nem no GitHub. Falta buscar no INPI |

## Outras traduções

Pela [Lei 9.610/98](https://legis.senado.leg.br/norma/551486/publicacao/15716667), art. 14, quem traduz uma obra em domínio público não pode impedir outra tradução, "salvo se for cópia da sua". Os métodos não são protegidos (art. 8º); a redação, sim.

A lei não fixa uma porcentagem proibida. O que decide é se uma tradução foi usada como base da outra, e isso se vê caso a caso. A nossa parte do grego, com esboço próprio, e as escolhas difíceis estão registradas. Não encontramos processo no Brasil sobre semelhança entre traduções da Bíblia.

### O que medimos

`ferramentas/semelhanca.py` compara cada versículo com 16 versões; a tabela mostra dez. O índice é a parte das nossas sequências de cinco palavras que a outra versão também tem no mesmo versículo.

| Livro | NAA | NVI | Almeida Séc. 21 | JFAA | ARA | KJA | NVT | NTLH | TB (livre) | Bíblia Livre (livre) |
|---|---|---|---|---|---|---|---|---|---|---|
| Gênesis | 17,9% | 13,2% | 13,6% | 9,6% | 9,0% | 7,5% | 7,4% | 6,8% | 8,6% | 6,4% |
| Êxodo | 16,6% | 14,3% | 14,8% | 9,9% | 9,1% | 7,6% | 8,5% | 6,4% | 7,2% | 6,1% |
| Levítico | 14,3% | 13,6% | 13,5% | 7,4% | 7,6% | 5,5% | 7,6% | 3,4% | 6,3% | 3,7% |
| Números | 15,6% | 14,2% | 17,4% | 9,6% | 9,2% | 6,6% | 8,9% | 5,6% | 8,1% | 5,9% |
| Deuteronômio | 13,7% | 12,7% | 10,4% | 7,8% | 7,1% | 4,8% | 5,3% | 2,7% | 6,3% | 4,0% |
| Josué | 17,2% | 14,3% | 13,8% | 10,2% | 9,6% | 7,4% | 9,1% | 5,7% | 9,2% | 6,3% |
| Juízes | 16,6% | 12,1% | 14,3% | 9,4% | 7,9% | 6,4% | 7,9% | 5,9% | 7,2% | 5,8% |
| Rute | 13,9% | 9,7% | 9,3% | 4,3% | 3,7% | 3,3% | 7,3% | 5,0% | 3,9% | 3,2% |
| 1 Samuel | 17,1% | 11,1% | 11,8% | 8,7% | 7,9% | 5,5% | 6,2% | 4,9% | 7,2% | 5,0% |
| 2 Samuel | 17,8% | 11,2% | 13,4% | 10,7% | 9,4% | 6,9% | 6,8% | 4,9% | 9,4% | 6,1% |
| 1 Reis | 18,7% | 14,0% | 15,4% | 12,8% | 10,9% | 8,0% | 8,5% | 4,6% | 10,3% | 7,0% |
| 2 Reis | 21,1% | 13,3% | 15,2% | 14,8% | 12,4% | 8,2% | 9,1% | 4,5% | 11,2% | 9,3% |
| 1 Crônicas | 20,3% | 15,2% | 18,2% | 15,4% | 15,1% | 10,6% | 10,4% | 4,4% | 15,0% | 12,1% |
| 2 Crônicas | 20,7% | 13,7% | 17,6% | 15,9% | 13,9% | 8,7% | 8,7% | 5,5% | 12,7% | 8,7% |
| Esdras | 21,5% | 15,5% | 21,9% | 16,2% | 16,4% | 12,6% | 7,6% | 7,6% | 16,8% | 15,4% |
| Neemias | 19,9% | 12,6% | 18,5% | 14,0% | 14,9% | 10,0% | 8,0% | 5,2% | 14,1% | 13,6% |
| Ester | 16,4% | 9,4% | 12,7% | 12,2% | 11,7% | 6,3% | 5,5% | 4,6% | 10,6% | 10,3% |
| Jó | 11,4% | 6,4% | 8,3% | 7,2% | 7,0% | 3,3% | 3,2% | 2,0% | 6,3% | 5,6% |
| Salmos | 15,5% | 12,7% | 12,2% | 12,8% | 11,2% | 6,6% | 5,4% | 3,5% | 9,3% | 8,7% |
| Provérbios | 14,1% | 8,5% | 10,4% | 8,1% | 6,3% | 3,2% | 3,7% | 1,8% | 6,7% | 7,7% |
| Eclesiastes | 12,6% | 9,0% | 10,1% | 8,0% | 8,2% | 4,4% | 3,6% | 3,4% | 8,7% | 6,5% |
| Cântico dos Cânticos | 17,3% | 12,9% | 11,0% | 9,3% | 10,3% | 5,6% | 5,1% | 4,7% | 9,7% | 7,7% |
| Isaías | 13,4% | 10,3% | 10,8% | 8,8% | 8,2% | 4,9% | 3,5% | 2,2% | 7,1% | 7,1% |
| Jeremias | 19,6% | 13,3% | 14,1% | 11,5% | 12,5% | 7,4% | 5,5% | 3,4% | 9,5% | 10,4% |
| Lamentações | 12,7% | 5,7% | 8,1% | 9,6% | 10,8% | 2,7% | 1,3% | 1,4% | 8,2% | 6,8% |
| Ezequiel | 16,2% | 9,7% | 10,6% | 8,0% | 8,4% | 3,7% | 3,8% | 1,8% | 6,8% | 7,4% |
| Daniel | 19,0% | 12,2% | 14,6% | 12,0% | 11,7% | 6,9% | 6,0% | 4,3% | 10,8% | 9,7% |
| Oseias | 15,6% | 10,2% | 13,1% | 10,2% | 9,6% | 4,4% | 2,9% | 1,6% | 8,2% | 8,9% |
| Joel | 14,5% | 16,7% | 13,6% | 12,5% | 10,2% | 5,5% | 4,0% | 2,9% | 8,7% | 8,5% |
| Amós | 15,0% | 10,7% | 10,2% | 9,9% | 10,0% | 5,1% | 3,6% | 1,7% | 9,0% | 8,5% |
| Obadias | 15,5% | 10,9% | 11,4% | 6,6% | 8,8% | 5,7% | 2,6% | 1,1% | 3,1% | 7,9% |
| Jonas | 13,6% | 14,6% | 8,6% | 5,7% | 6,7% | 4,4% | 4,8% | 5,3% | 4,9% | 6,1% |
| Miqueias | 15,1% | 8,3% | 11,4% | 9,8% | 9,9% | 3,9% | 2,5% | 0,8% | 7,5% | 7,4% |
| Naum | 13,9% | 11,2% | 5,6% | 4,4% | 6,5% | 3,5% | 1,7% | 1,3% | 3,5% | 3,7% |
| Habacuque | 10,6% | 5,2% | 10,7% | 9,5% | 7,8% | 5,1% | 1,7% | 1,7% | 8,9% | 5,2% |
| Sofonias | 15,2% | 10,5% | 12,8% | 11,7% | 12,2% | 6,4% | 2,1% | 1,5% | 8,7% | 9,1% |
| Ageu | 21,9% | 16,2% | 15,0% | 15,2% | 13,3% | 4,9% | 8,2% | 4,6% | 11,7% | 12,0% |
| Zacarias | 21,1% | 14,7% | 17,2% | 13,9% | 13,8% | 7,4% | 8,9% | 2,7% | 10,4% | 15,2% |
| Malaquias | 18,8% | 14,1% | 14,8% | 14,0% | 12,2% | 4,4% | 7,4% | 1,6% | 7,6% | 9,0% |
| Mateus | 25,3% | 22,9% | 17,0% | 12,7% | 12,2% | 12,2% | 12,1% | 10,7% | 12,1% | 14,6% |
| Marcos | 20,9% | 18,1% | 15,2% | 11,1% | 10,2% | 7,8% | 9,7% | 9,1% | 10,1% | 12,2% |
| Lucas | 21,0% | 19,5% | 15,3% | 11,3% | 10,0% | 8,6% | 9,3% | 10,5% | 11,5% | 11,4% |
| João | 26,0% | 18,0% | 18,6% | 15,9% | 13,8% | 12,9% | 10,5% | 12,9% | 15,0% | 9,6% |
| Atos | 16,2% | 15,9% | 14,3% | 9,9% | 9,1% | 8,3% | 8,2% | 8,5% | 10,0% | 7,8% |
| Romanos | 12,5% | 9,6% | 11,5% | 8,7% | 8,2% | 6,7% | 3,8% | 3,6% | 9,1% | 10,7% |
| 1 Coríntios | 15,1% | 14,6% | 12,4% | 11,0% | 9,4% | 8,3% | 6,0% | 6,1% | 10,4% | 8,7% |
| 2 Coríntios | 15,8% | 10,6% | 10,4% | 10,4% | 8,8% | 6,7% | 3,9% | 4,3% | 8,7% | 7,4% |
| Gálatas | 19,6% | 16,7% | 16,3% | 13,2% | 12,2% | 10,8% | 5,3% | 5,0% | 12,2% | 14,1% |
| Efésios | 20,0% | 18,6% | 15,9% | 13,0% | 12,4% | 11,8% | 5,6% | 4,3% | 11,8% | 16,4% |
| Filipenses | 15,5% | 13,9% | 11,9% | 10,4% | 9,1% | 7,5% | 5,3% | 3,2% | 11,2% | 11,0% |
| Colossenses | 17,0% | 15,6% | 10,6% | 10,2% | 7,3% | 8,0% | 5,1% | 4,3% | 8,9% | 12,0% |
| 1 Tessalonicenses | 15,1% | 15,6% | 10,7% | 8,0% | 8,4% | 7,5% | 6,0% | 6,9% | 8,0% | 12,1% |
| 2 Tessalonicenses | 21,8% | 16,7% | 12,9% | 14,3% | 12,9% | 10,8% | 6,3% | 5,8% | 10,2% | 12,5% |
| 1 Timóteo | 16,7% | 15,0% | 14,2% | 12,1% | 10,5% | 10,8% | 5,1% | 5,5% | 9,5% | 15,8% |
| 2 Timóteo | 15,9% | 17,5% | 16,4% | 14,2% | 9,0% | 10,1% | 6,5% | 5,8% | 12,1% | 14,7% |
| Tito | 14,2% | 9,4% | 8,0% | 7,9% | 8,4% | 5,9% | 4,0% | 4,9% | 6,3% | 8,2% |
| Filemom | 16,6% | 13,8% | 12,6% | 12,0% | 8,9% | 11,1% | 6,2% | 9,2% | 8,9% | 8,9% |
| Hebreus | 16,4% | 15,4% | 15,2% | 10,8% | 9,8% | 8,8% | 7,0% | 5,4% | 10,0% | 12,2% |
| Tiago | 19,5% | 16,4% | 14,4% | 11,4% | 9,2% | 10,1% | 8,2% | 7,7% | 11,6% | 11,4% |
| 1 Pedro | 12,5% | 15,8% | 12,5% | 10,1% | 5,9% | 6,7% | 7,0% | 7,8% | 8,4% | 9,8% |
| 2 Pedro | 15,5% | 12,6% | 12,1% | 7,4% | 9,1% | 8,3% | 8,1% | 7,9% | 8,7% | 9,4% |
| 1 João | 28,5% | 25,1% | 25,3% | 22,8% | 19,0% | 19,1% | 13,5% | 10,6% | 21,1% | 23,5% |
| 2 João | 24,5% | 21,3% | 17,1% | 11,6% | 18,1% | 13,0% | 7,9% | 7,4% | 6,0% | 6,9% |
| 3 João | 16,4% | 11,9% | 13,2% | 11,4% | 9,6% | 7,3% | 5,5% | 8,7% | 8,2% | 5,5% |
| Judas | 9,7% | 12,9% | 8,0% | 6,6% | 6,0% | 7,0% | 4,4% | 3,0% | 7,2% | 6,6% |
| Apocalipse | 26,3% | 22,4% | 21,3% | 20,8% | 18,6% | 14,7% | 13,4% | 12,5% | 19,1% | 16,3% |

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

## Licença do texto

O texto está sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br). Qualquer pessoa pode copiar, adaptar e vender, desde que dê o crédito, ponha o link da licença e indique se mudou algo.

- O texto foi feito com ajuda de inteligência artificial, e não é certo que exista direito autoral sobre ele. A licença vale onde esse direito existir.
- A licença cobre só os direitos de quem fez esta tradução, não os de terceiros.
- O que foi publicado até 29 de dezembro de 2026 saiu sob CC0 1.0 e continua disponível nesses termos.

## Nome

O nome **Tradução Pública** e a sigla **TP** identificam o texto publicado neste projeto. Se você mudar o texto, indique que mudou e use outro nome. A CC BY não dá direito de usar marcas. O nome ainda não está registrado no INPI.

## Materiais de terceiros

| Material | Licença | Onde está |
|---|---|---|
| SBL Greek New Testament | CC BY 4.0 | `fontes/sblgnt/`, com crédito |
| MACULA Greek | CC BY 4.0 | Só consulta; não está no repositório |
| Dicionário das Sociedades Bíblicas Unidas | CC BY-SA 4.0 | Só consulta; citamos números de domínio |
| Notas para tradutores da SIL e da unfoldingWord | CC BY-SA 4.0 | Só consulta, como lista de dúvidas; nada foi copiado |

A licença do nosso texto **não** se aplica a esses materiais. Detalhes em [ATRIBUICOES.md](../ATRIBUICOES.md).
