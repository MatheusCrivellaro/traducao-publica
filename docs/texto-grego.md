# Texto grego

**Base: SBL Greek New Testament (SBLGNT)**, editado por Michael W. Holmes e publicado em 2010 pela Society of Biblical Literature e pela Logos Bible Software, com atualizações até a versão 1.2 (2023). Licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Nenhum manuscrito original do Novo Testamento sobreviveu. O melhor que existe são edições críticas, que comparam os manuscritos para reconstruir o texto mais antigo possível.

## Por que o SBLGNT

| Texto | Instituição | Situação |
|---|---|---|
| **SBLGNT** | Society of Biblical Literature | Texto crítico completo, com aparato, sob CC BY 4.0. **Escolhido** |
| Nestle-Aland 28 / UBS5 (e UBS6) | Deutsche Bibelgesellschaft, INTF, Sociedades Bíblicas Unidas | Referência acadêmica mundial, mas obra comercial protegida |
| Tyndale House GNT | Tyndale House, Cambridge | Texto crítico sério. Não foi possível confirmar a licença |
| Statistical Restoration (2022) | Center for New Testament Restoration | CC BY 4.0, gerado por algoritmo; menos avaliado academicamente |
| Nestle 1904, Westcott-Hort | — | Domínio público, anteriores à descoberta de papiros importantes |
| Textus Receptus, Texto Majoritário | — | Baseados em manuscritos em geral mais tardios |

O próprio SBLGNT informa que difere do texto padrão (Nestle-Aland/UBS) em mais de 540 unidades de variação em todo o Novo Testamento. Seu aparato mostra, em cada uma, a leitura do NA28. Assim, sabemos onde estamos nos afastando dele.

## Política textual

1. Seguimos o SBLGNT.
2. Uma exceção exige motivo claro e registro em `docs/<livro>/decisoes-textuais.md`.
3. Variante que muda o sentido recebe nota de rodapé.
4. O arquivo grego em `fontes/` nunca é alterado.

Fonte dos dados: [LogosBible/SBLGNT](https://github.com/LogosBible/SBLGNT), na revisão fixada em `ferramentas/obter_fontes.py`.
