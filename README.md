# Guias de RubinOT

Biblioteca independente, em português do Brasil, para quem joga Tibia no servidor RubinOT. Abra [guides/index.html](guides/index.html) no navegador para consultar a biblioteca offline.

## Adicionar um guia

1. Escolha uma categoria: `hunts`, `quests`, `bosses`, `progression` ou `equipment`.
2. Crie `guides/<categoria>/<slug>/` e copie os [modelos de guia e metadados](docs/templates/). Use um slug descritivo, com letras minúsculas, números e hífens.
3. Siga as [orientações de pesquisa e autoria](docs/authoring.md). Quando o guia estiver pronto para a biblioteca, mude o campo `status` de `draft` para `published`.
4. Gere os arquivos da biblioteca com Python 3.11 ou superior e inclua ambos no commit.

```sh
python tools/build_library.py
python tools/build_library.py --check
```

O script gera `guides/index.html` e `guides/catalog.json` a partir dos arquivos `metadata.json`. Ele usa apenas a biblioteca padrão do Python.

## GitHub Pages

Para verificar o pacote local, use uma pasta de saída nova ou vazia.

```sh
python tools/build_library.py --output dist
```

O pacote inclui a biblioteca, os recursos compartilhados e os guias marcados como `published`. Abra `dist/index.html` para pré-visualizar.

O [workflow](.github/workflows/pages.yml) valida o catálogo e monta o pacote em pull requests para a `main` e em pushes nessa branch. Para habilitar a publicação, selecione **GitHub Actions** em **Settings → Pages → Build and deployment → Source**. Depois, execute o workflow **Guias de RubinOT** na `main` ou faça um novo push nessa branch. [Documentação do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
