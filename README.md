# Tradução Livre

Uma tradução da Bíblia para o português brasileiro, feita a partir do grego, que qualquer pessoa pode ler, copiar, imprimir, adaptar e até vender, sem pedir licença.

> **Rascunho 0.4.** Texto produzido por inteligência artificial e **ainda sem revisão humana**. Não use como edição final.

## Ler Romanos

[1](texto/romanos/01.md) · [2](texto/romanos/02.md) · [3](texto/romanos/03.md) · [4](texto/romanos/04.md) · [5](texto/romanos/05.md) · [6](texto/romanos/06.md) · [7](texto/romanos/07.md) · [8](texto/romanos/08.md) · [9](texto/romanos/09.md) · [10](texto/romanos/10.md) · [11](texto/romanos/11.md) · [12](texto/romanos/12.md) · [13](texto/romanos/13.md) · [14](texto/romanos/14.md) · [15](texto/romanos/15.md) · [16](texto/romanos/16.md)

| Quero… | Use |
|---|---|
| ler | `texto/` (Markdown) |
| usar em aplicativo | `json/romanos.json` |
| importar no Paratext ou similar | `usfm/46-ROM.usfm` |

Licença [CC0 1.0](LICENSE): uso livre, sem condições. O texto grego em `fontes/sblgnt/` é de terceiros e segue sob CC BY 4.0; ver [créditos](ATRIBUICOES.md) e [situação jurídica](docs/situacao-juridica.md).

## Como foi feita

- [Formato](docs/formato.md): por que USFM
- [Texto grego](docs/texto-grego.md): por que o SBLGNT
- [Estudo dos métodos de tradução](docs/estudo-dos-metodos.md)
- [Nosso método](docs/metodo.md): *tão próximo da forma quanto o português permitir, tão livre quanto o sentido exigir*
- [Guia para traduzir o Novo Testamento](docs/guia-novo-testamento.md): como levar o método aos outros livros, com uma técnica própria para cada um
- [Refino do português](docs/refino-do-portugues.md): nossa técnica para a leitura fluir sem mudar o sentido
- [Teste com leitores](docs/teste-com-leitores.md): pronto para aplicar, ainda não feito
- [Glossário](docs/glossario.md)
- Romanos: [decisões textuais](docs/romanos/decisoes-textuais.md) e [decisões de tradução](docs/romanos/decisoes-de-traducao.md)

## Contribuir

Correções são bem-vindas, sobretudo de quem conhece grego koiné e de leitores atentos ao português. Abra uma *issue* com a referência, o problema e a sugestão.

Para alterar o texto, edite **somente** o arquivo em `usfm/` e depois rode:

```sh
python3 ferramentas/verificar.py --relatorio
python3 ferramentas/gerar.py
```

Para estudar o grego de um versículo:

```sh
python3 ferramentas/obter_fontes.py        # uma vez; baixa cerca de 37 MB
python3 ferramentas/analisar.py 3:25
```

Basta Python 3.9 ou mais novo. Opcionalmente, `pip install usfm-grammar` ativa a validação completa da sintaxe USFM.

**Não copie** trechos de traduções protegidas por direitos autorais. Ao contribuir, você aceita publicar sua contribuição sob CC0.

Para conferir a semelhança com outras versões (precisa de internet): `python3 ferramentas/semelhanca.py`
