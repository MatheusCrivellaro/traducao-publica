# O texto hebraico

## O que traduzimos

O **Códice de Leningrado** (ano 1008), o manuscrito completo mais antigo da Bíblia hebraica e a base das edições acadêmicas atuais. Usamos a versão digital de domínio público, o *Westminster Leningrad Codex* (WLC), distribuída pelo [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb). O texto de cada livro está em [`fontes/wlc/`](../fontes/wlc/).

O códice é a melhor cópia completa da tradição **massorética**, a que os copistas judeus preservaram com mais cuidado. Ele não é o original, que se perdeu. Por isso comparamos os lugares difíceis com testemunhas mais antigas ou independentes:

| Testemunha | O que é | Valor |
|---|---|---|
| **Manuscritos do mar Morto** | Hebraico, séc. III a.C. a I d.C. | Mil anos mais antigos. Quase sempre confirmam o massorético; às vezes trazem outra leitura |
| **Pentateuco Samaritano** | Hebraico | Independente nos cinco livros da Lei; costuma harmonizar |
| **Septuaginta** | Tradução grega, séc. III a I a.C. | Reflete um hebraico antigo, às vezes diferente (Samuel, Jeremias), mas também a mão do tradutor |
| **Siríaca, Targuns, Vulgata** | Traduções antigas | Ajudam no sentido e, menos vezes, no texto |
| **Códice de Alepo** | Massorético, séc. X | Mais cuidadoso, mas incompleto |

## Quando saímos do Códice de Leningrado

Tentamos nesta ordem, e paramos no primeiro degrau que faz sentido:

1. o texto como está
2. a leitura da margem dos massoretas (*qere*), que traduzimos por padrão no lugar da forma escrita (*ketiv*)
3. as mesmas consoantes com outras vogais ou outra divisão de palavras. **Nota** se mudar o sentido
4. leitura de testemunha antiga: mar Morto, Samaritano, Septuaginta, Siríaca ou Vulgata. **Sempre com nota**
5. conjectura sem testemunha: **nunca no texto**

Dificuldade não é motivo para trocar. A leitura mais difícil costuma ser a mais antiga. Só trocamos quando o hebraico tem um erro de cópia provável: palavra pulada, linha repetida, letras parecidas.

Cada saída fica registrada em `docs/<livro>/decisoes.md`.

## Numeração

Seguimos a numeração das Bíblias em português. O hebraico conta diferente em alguns trechos: Jonas 1:17 é 2:1, e o título de muitos salmos é o versículo 1. O arquivo `fontes/wlc/<Livro>.txt` traz as duas referências lado a lado. No texto, o título do salmo aparece antes do versículo 1, sem número.
Neemias 7:68 não está no Códice de Leningrado, mas está em outros manuscritos hebraicos e em Esdras 2:66.

## Edições acadêmicas

A *Biblia Hebraica Stuttgartensia* e a *Quinta* (BHQ, ainda em publicação) trazem o mesmo códice com notas de crítica textual. O Projeto da Universidade Hebraica segue o Códice de Alepo. A *Hebrew Bible: A Critical Edition* procura reconstruir um texto mais antigo. São obras protegidas: servem de consulta, e nada delas está neste repositório.
