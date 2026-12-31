# Formato dos arquivos

**Fonte: USFM.** Markdown, JSON e EPUB são gerados a partir dela.

| Formato | Vantagens | Problemas para este projeto |
|---|---|---|
| **USFM** | Texto puro; padrão dos tradutores (Paratext); prevê versículo, nota, poesia, título e referência; funciona bem com git | Menos agradável de ler cru |
| USX | XML equivalente ao USFM, usado na Digital Bible Library | Verboso para editar à mão |
| OSIS | XML rico, bom para intercâmbio | Adoção fragmentada |
| Markdown | Fácil de ler, aparece formatado no GitHub | Não tem padrão para versículo, nota bíblica ou referência; cada projeto inventaria o seu |
| JSON | Ideal para aplicativos | Ruim para editar texto corrido |

Cada um fica com o que faz melhor:

- `usfm/`: onde se traduz. **Único lugar a editar.**
- `texto/`: Markdown, para ler
- `json/`: para programar
- `baixar/`: a Bíblia inteira em um `.zip` por formato e em EPUB, para leitores de livro como o Kindle. Tudo é gerado por `ferramentas/gerar.py`

O guia de formatos do [eBible.org](https://ebible.org/usfx/Bible-encoding.htm) também recomenda USFM como a opção mais segura para projetos atuais. A conversão para USX, USJ e outros pode ser feita com ferramentas abertas, como o [usfm-grammar](https://pypi.org/project/usfm-grammar/).

## Marcadores usados

| Marcador | Uso |
|---|---|
| `\c`, `\v` | capítulo, versículo |
| `\s1` | título de seção (não faz parte do texto bíblico) |
| `\p`, `\m` | parágrafo; parágrafo sem recuo |
| `\q1`, `\q2` | linhas de poesia |
| `\b` | espaço entre estrofes |
| `\d` | título de salmo, antes do versículo 1 |
| `\qa` | letra de poema alfabético |
| `\qs … \qs*` | *Selá* |
| `\f … \f*` | nota: `\fr` referência, `\ft` texto, `\fqa` tradução alternativa |
| `\x … \x*` | referência cruzada: `\xo` origem, `\xt` destino |
| `\tl … \tl*` | palavra transliterada |

Cada marcador de bloco e cada versículo começa em linha própria. O número no nome do arquivo segue a convenção USFM, em que Gênesis é 01, Malaquias 39, Mateus 41 e Romanos 46.

A numeração dos versículos é a das Bíblias em português. A do hebraico está ao lado, em `fontes/wlc/`.

## JSON

`versiculos` é uma lista de objetos com `capitulo`, `versiculo`, `texto`, `notas` e `referencias`. Títulos, parágrafos e quebras de poesia existem só no USFM e no Markdown. O título original de um salmo entra como versículo 0.
