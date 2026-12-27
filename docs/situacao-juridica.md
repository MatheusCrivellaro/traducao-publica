# Situação jurídica

Resumo do que sabemos e do que não sabemos. **Não é parecer jurídico.** Foi preparado por inteligência artificial, em boa parte a partir de resumos de busca, sem ler todas as fontes por inteiro. Um advogado de direitos autorais deve conferir tudo antes de uma publicação ampla.

## Em resumo

| Questão | Situação | Risco que vemos |
|---|---|---|
| Traduzir Romanos e 1 Coríntios | As cartas estão em domínio público. Qualquer pessoa pode traduzi-la | Baixo |
| Usar o texto grego do SBLGNT | Licença CC BY 4.0, com crédito | Baixo, se o crédito for mantido |
| Parecer com outra tradução | Medido e reduzido; ver abaixo | Baixo a médio; falta parecer |
| Ter direito autoral sobre este texto | Duvidoso, por ter sido feito por IA | Não impede o uso; por isso a CC0 |
| Nome "Tradução Livre" | Não pesquisado no INPI | Desconhecido |

## Outras traduções

A [Lei 9.610/98](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm), art. 14, protege quem traduz obra em domínio público, mas essa pessoa não pode impedir outra tradução, "salvo se for cópia da sua". Os métodos não são protegidos (art. 8º). O que se protege é a redação.

Como a lei não define plágio, a análise é feita caso a caso. Não encontramos decisão do STJ ou do TJSP sobre semelhança entre traduções da Bíblia.

As permissões das editoras não ajudam aqui. A da NVI e a impressa em uma edição da NAA liberam até 500 versículos, mas não um livro bíblico completo. Por isso o texto precisa ser independente, e não uma citação autorizada.

### O que medimos

`ferramentas/semelhanca.py` compara cada versículo com 16 versões e mostra só referências e números. O índice é a parte das nossas sequências de cinco palavras que a outra versão também tem no mesmo versículo.

| Versão | Romanos | 1 Coríntios |
|---|---|---|
| Nova Almeida Atualizada | 10,9% | 15,6% |
| Almeida Século 21 | 9,8% | 12,6% |
| Bíblia Livre (livre) | 9,3% | 9,2% |
| Almeida Atualizada (JFAA) | 8,4% | 11,4% |
| NVI (edição da coletânea) | 8,2% | 14,5% |
| Tradução Brasileira (livre) | 8,1% | 10,6% |
| Almeida Revista e Atualizada | 7,3% | 9,7% |
| Almeida Revista e Corrigida | 6,7% | 9,2% |
| Almeida Corrigida Fiel | 6,5% | 9,5% |
| King James Atualizada | 6,0% | 8,4% |
| Nova Versão Transformadora | 3,2% | 5,8% |
| Nova Bíblia Viva | 3,1% | 4,2% |
| Almeida 1911 (livre) | 3,0% | 4,9% |
| Versão Fácil de Ler | 2,8% | 6,8% |
| NTLH | 2,6% | 6,2% |
| O Livro | 1,7% | 1,4% |

O que os números significam:

- **O grego comum explica uma parte.** Duas traduções do mesmo texto coincidem em alguma medida. As versões livres ou em domínio público, cujo reuso é permitido, chegam a 9,3% em Romanos e 10,6% em 1 Coríntios.
- **1 Coríntios coincide mais que Romanos,** sobretudo com a NAA e a NVI. Vinte versículos com trecho longo em comum foram refeitos a partir do grego. O que sobrou é, na maior parte, grego literal ou texto conhecido, como 11:25 e 15:3. É o ponto que mais pede conferência humana antes de uma edição final.
- **Alguns versículos curtos são idênticos** aos de outras versões: Romanos 1:22, 3:10, 3:14, 10:13; 1 Coríntios 1:1, 1:15, 3:23, 7:20, 8:3, 12:19, 15:5, 15:33, 16:23. São frases quase literais, várias delas citações do Antigo Testamento.
- **O índice é um alarme, não uma prova.** Ele não garante que um juiz ou perito chegaria à mesma conclusão, e não mede ritmo, estrutura ou escolhas raras em comum.

### O que o índice não resolve

O modelo de IA que redigiu o texto provavelmente teve contato com outras traduções no treinamento. Trabalhamos a partir do grego, com método e esboços próprios, mas não há como provar que nenhuma frase foi lembrada. A medição existe por isso.

## Inteligência artificial e autoria

- A Lei 9.610/98, art. 11, define autor como pessoa física. A posição que encontramos com mais frequência na doutrina é que obra gerada por IA, sem contribuição humana relevante, não tem proteção ([Migalhas](https://www.migalhas.com.br/depeso/457467), [Jus](https://jus.com.br/artigos/120091)). Não há regra expressa.
- O PL 2338/2023, sobre inteligência artificial, foi aprovado pelo [Senado em dezembro de 2024](https://www12.senado.leg.br/radio/1/noticia/2024/12/10/senado-envia-a-camara-proposta-que-regulamenta-uso-da-ia-no-brasil) e seguiu para a Câmara. **Não confirmamos a situação atual**; confira na [página da Câmara](https://www.camara.leg.br/enquetes/2487262).

## Por que CC0

O objetivo é o uso livre por qualquer pessoa. Uma licença com condições, como a CC BY, só obriga onde existe direito autoral, e aqui isso é duvidoso. A [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.pt-br) diz com clareza: se houver direito, renunciamos a ele. A própria Creative Commons [sugere esse caminho](https://creativecommons.org/2023/08/18/understanding-cc-licenses-and-generative-ai/) para obras de IA com pouca criação humana.

Consequências:

- Qualquer um pode copiar, alterar e vender, sem dar crédito.
- A escolha não pode ser desfeita para quem já recebeu o texto.
- A CC0 só cobre os direitos **de quem fez** a obra. Não protege o usuário se um terceiro alegar cópia.
- No Brasil os direitos morais são irrenunciáveis (art. 27), e a CC0 vale até onde a lei permitir.

## Materiais de terceiros

| Material | Licença | Onde está |
|---|---|---|
| SBL Greek New Testament | CC BY 4.0 | `fontes/sblgnt/`, com crédito |
| MACULA Greek | CC BY 4.0 | Só consulta; não está no repositório |
| Dicionário das Sociedades Bíblicas Unidas | CC BY-SA 4.0 | Só consulta; citamos números de domínio |
| Notas para tradutores da SIL e da unfoldingWord | CC BY-SA 4.0 | Só consulta, como lista de dúvidas; nada foi copiado |

A CC0 **não** se aplica a esses materiais. Detalhes em [ATRIBUICOES.md](../ATRIBUICOES.md).

## O que levar ao advogado

1. O grau de semelhança com a NAA, a Almeida Século 21 e a NVI é aceitável? Vale um cotejo por perito?
2. A tradução do SBLGNT pode sair em CC0, mantendo o crédito do texto grego, como fizemos?
3. O uso de IA precisa constar da edição impressa? De que forma?
4. O nome "Tradução Livre" está livre no INPI para livros e aplicativos? Já existe uma "Bíblia Livre".
5. Quem responde pela publicação, e com que aviso de responsabilidade?
