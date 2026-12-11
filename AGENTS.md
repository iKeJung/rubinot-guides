# Guias de RubinOT

- Escreva o conteúdo dos guias em português do Brasil e preserve os nomes exibidos no jogo para criaturas, itens, NPCs e locais.
- Consulte [as orientações de autoria](docs/authoring.md) antes de pesquisar ou editar um guia. Registre a data, o mundo e as condições relevantes à verificação.
- Mantenha cada guia em `guides/<categoria>/<slug>/`. Atualize o guia existente quando ele cobrir o mesmo assunto e escopo.
- Use os [modelos](docs/templates/) para novos guias. Alterações em metadados devem vir acompanhadas da regeneração de `guides/index.html` e `guides/catalog.json` com `python tools/build_library.py`.
- Antes de concluir, rode `python tools/build_library.py --check` e confira o guia no navegador. Os links e recursos locais precisam funcionar com a página aberta diretamente do disco.
