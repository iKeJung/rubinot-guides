# Como escrever um guia

Comece pela ação que o jogador precisa tomar e por quem pode segui-la. Identifique a vocação, a faixa de níveis, os acessos exigidos e o mundo quando esses dados afetarem o resultado.

## Pesquisa

- Comece pelas [notícias do RubinOT](https://rubinot.com.br/news) e confirme no servidor as exigências, mecânicas e rotas que sustentam a recomendação. As referências do Tibia oficial podem ajudar a localizar o conteúdo. Indique quais dados foram confirmados no RubinOT e quais ainda precisam de verificação.
- Cite a página específica usada para cada informação relevante. Registre a data da consulta, o mundo e o patch ou a versão quando disponíveis.
- Em hunts, registre o acesso, pontos de reposição, suprimentos, riscos e as condições das medições. Informe vocação, nível, bônus ativos, tempo da sessão e se os valores de XP/h são brutos ou efetivos. Para lucro/h, explicite os preços e os gastos deduzidos.
- Em quests e bosses, registre os acessos, requisitos de grupo, passos em ordem, pontos de retorno e recompensas confirmadas. Em progressão e equipamentos, indique a ordem recomendada e alternativas quando houver custos ou requisitos diferentes.

## Arquivos do guia

| Arquivo | Uso |
| --- | --- |
| `guide.html` | Página de leitura com o conteúdo, a data de revisão e as fontes. Use links relativos para a biblioteca e os recursos locais. |
| `metadata.json` | Título, resumo, data de revisão (`YYYY-MM-DD`) e status (`draft` ou `published`). A categoria e o slug vêm do caminho da pasta. |
| `calculations.json` | Opcional. Guarde unidades, entradas, premissas e resultados de estimativas que o leitor possa reproduzir. Inclua um link no guia quando o arquivo existir. |
| `media/` | Opcional. Guarde as imagens do guia diretamente nessa pasta, em PNG, JPEG, WebP, GIF ou AVIF, e use texto alternativo nas imagens informativas. |

Os modelos ficam em [docs/templates](templates/). Confira a página no navegador antes de marcar o guia como `published`. Guias `draft` podem ser abertos pelo arquivo local e ficam fora da biblioteca e do pacote do Pages.
