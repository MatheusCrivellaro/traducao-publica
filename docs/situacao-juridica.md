# Situação jurídica

Resumo do que pesquisamos. Não é parecer jurídico.

| Questão | Situação |
|---|---|
| Traduzir a Bíblia | Livre. O texto bíblico está em domínio público |
| Usar o texto grego do SBLGNT | Permitido pela licença CC BY 4.0, com crédito |
| Parecer com outras traduções | Medido; não encontramos problema. Ver abaixo |
| Usar, adaptar e vender este texto | Livre, pela CC0 |
| Nome "Tradução Livre" | Não pesquisado no INPI |

## Outras traduções

Pela [Lei 9.610/98](https://legis.senado.leg.br/norma/551486/publicacao/15716667), art. 14, quem traduz uma obra em domínio público não pode impedir outra tradução, "salvo se for cópia da sua". Os métodos não são protegidos (art. 8º); a redação, sim.

A lei não fixa uma porcentagem proibida. O que decide é se uma tradução foi usada como base da outra, e isso se vê caso a caso. A nossa parte do grego, com esboço próprio, e as escolhas difíceis estão registradas. Não encontramos processo no Brasil sobre semelhança entre traduções da Bíblia.

### O que medimos

`ferramentas/semelhanca.py` compara cada versículo com 16 versões. O índice é a parte das nossas sequências de cinco palavras que a outra versão também tem no mesmo versículo.

| Versão | Romanos | 1 Coríntios |
|---|---|---|
| Nova Almeida Atualizada | 10,9% | 15,6% |
| Almeida Século 21 | 9,8% | 12,6% |
| Bíblia Livre (livre) | 9,3% | 9,2% |
| Almeida Atualizada (JFAA) | 8,4% | 11,4% |
| NVI (edição da coletânea) | 8,2% | 14,5% |
| Tradução Brasileira (livre) | 8,1% | 10,6% |
| Almeida Revista e Atualizada | 7,4% | 9,7% |
| Almeida Revista e Corrigida | 6,7% | 9,2% |
| Almeida Corrigida Fiel | 6,5% | 9,5% |
| King James Atualizada | 6,0% | 8,4% |
| Nova Versão Transformadora | 3,2% | 5,8% |
| Nova Bíblia Viva | 3,1% | 4,2% |
| Almeida 1911 (livre) | 3,0% | 4,9% |
| Versão Fácil de Ler | 2,8% | 6,8% |
| NTLH | 2,6% | 6,2% |
| O Livro | 1,7% | 1,4% |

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
