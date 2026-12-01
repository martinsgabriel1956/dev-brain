---
type: concept
title: "Formulário HTML (form, fieldset, label, input, select)"
aliases: ["form", "formulário", "fieldset", "legend", "label", "input", "select", "option", "input hidden", "button submit"]
date_created: 2026-11-16
date_updated: 2026-12-01
source_count: 11
tags: [html, formulario-html, acessibilidade, frontend]
skill: tech-mentor-frontend
status: stub
---

# Formulário HTML (form, fieldset, label, input, select)

O `form` agrupa campos e os envia (`action`, `method`) ao clicar num `button type="submit"`. Cada campo vai no envio pelo seu `name`. `fieldset` + `legend` agrupam campos relacionados com um título; `label` dá nome ao campo; `input` tem tipos (`text`, `number`, `hidden`...); `select` + `option` oferecem uma lista. Ver [[wiki/concepts/html-semantico]] e [[wiki/concepts/acessibilidade]].

## Na NLW #1

Em [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] monta o cadastro de ponto de coleta do Ecoleta:

- `form` > `h1` + dois `fieldset` com `legend` > `h2` (dados da entidade; itens de coleta) + `button type="submit"`. `fieldset` em vez de `div` "para uma ideia mais semântica".
- `div.field` (label + input) e `div.field-group` (dois campos lado a lado).
- `name` é o que leva o valor: "vai servir pra mim mais tarde, pra eu pegar o valor que tem nesse input". O envio sem `method` mostra os pares na URL.
- `type="number"` só aceita dígitos; descartado em "Número/Complemento" para aceitar "bloco, apartamento".
- `select` de cidade começa `disabled`; o JavaScript o habilita depois de carregar as opções.
- `input type="hidden" name="state"` guarda o nome do estado, porque o select envia o id.

## Precisões

- O `for` do `label` casa com o `id` do campo, não com o `name`. A aula usa `for="name"` com `name="name"` e sem `id`, e o label fica solto `[external]` (https://developer.mozilla.org/en-US/docs/Web/HTML/Element/label). Alternativa: pôr o input dentro do label.
- Sem `method`, o padrão é GET; dados sensíveis vão com POST.
- `hidden` não é segredo: o valor aparece no HTML e no envio.

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] completa o formulário do dia 2:
- **`required`** nos inputs e selects: o navegador bloqueia o envio com "por favor, preencha esse campo". "Não é uma tag desculpa é um atributo."
- **Itens de coleta:** um `input type="hidden" name="items"` recebe os itens.
- **Valor da cidade:** o select manda o nome em vez do id.

No modal, o form de busca ganha `action="/search-results"`. O `label for="search"` repete o problema do dia 2: aponta para um input sem `id`.

## Na NLW #1, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]], o formulário do Ecoleta ganha `method="post"` e `action="/savepoint"`, e cada `name` vira uma chave de `req.body`. Os `data-id` dos itens passam a ser os próprios nomes ("Lâmpadas"...) para gravar texto no banco. [[wiki/entities/mayk-brito|Mayk Brito]] mostra antes a versão GET, com os campos em query string.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]], o formulário do Ecoleta em React: `htmlFor`, `type="email"`, selects controlados, `onSubmit` no `form` ("pode ser submitado clicando no botão ou apertando o Enter") e `event.preventDefault()`.

## Na NLW #2, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]], o filtro do Proffy é `form#search-teachers` sem `action` (fica para o back-end), com `label`, `select` (`option` com `value`, a primeira `disabled`), `input type="time"` (antes testado como `number` com `min`/`max` e como `text`) e `button type="submit"`, que "vai pegar o form e enviar". O `name` é o que o back-end recebe. Tensão: a aula diz que o `for` do label procura o `name`; ele procura o `id`, e funciona porque os dois são iguais.

## Na NLW #2, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]], o cadastro do professor usa três `fieldset` com `legend`; `required`; `type="url"`, `number` e `time`; `textarea` (sem quebra de linha entre as tags); `small`; `name="weekday[]"` para valores repetidos; `button type="button"` para não enviar; e `form="create-class"` num botão fora do form. Tensões: os campos de horário perdem o `id` e os labels ficam soltos; colchetes no name são convenção do servidor; WhatsApp deveria ser `type="tel"`; `required` não substitui validação no back-end.

## Na NLW #2, dia 3 (Diego Fernandes)

`main` com três `fieldset`/`legend` ("usar as tags do HTML a nosso favor"), botão dentro do `legend`, `select` com placeholder `value="" disabled hidden`, `input type="time"` (valor sempre em 24 h), `textarea` com `resize: vertical`, `type="submit"` vs `type="button"`. Os ids repetem a cada linha de horário (`from`, `to`). Ver [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]].

## No JavaScript Ninja, semana 20, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]], um form com `method="get"`, input `username` (text), `pass` e botão submit serve de base para `getElementsByName('username')` e `querySelectorAll('[type="text"]')`. O `method GET` fica para depois. `[external]` `form.elements` é uma `HTMLFormControlsCollection` viva que dá os campos por `name` (verificado no navegador).

## No JavaScript Ninja, semana 20, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]], o form da semana ganha JavaScript: `value` lê e escreve os campos (getter e setter, [[wiki/concepts/getter-e-setter-javascript]]), o `method="get"` mostra a query string, e o click do botão com `preventDefault()` impede o envio. `[external]` Verificado no navegador: depois de `input.value = '...'`, `getAttribute('value')` e `defaultValue` continuam com o valor do HTML; o atributo é só o inicial.

## Key sources

- [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]]: cadastro do Ecoleta, fieldset, name, number, disabled, hidden
- [[wiki/sources/frontpush-o-que-e-html-linguagem-de-marcacao-tags-semantica]]: `form` e `input` de tipo texto ou botão, apresentados no tour de tags
- [[wiki/sources/frontpush-seletores-css-filho-irmao-atributo-nth-child-pseudo-elements]]: `input[type="text"]` muda só o input de texto; `input:button`/`input:text` do Emmet
- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: required, hidden de itens, action; label for sem id de novo
- [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]]: method post, action /savepoint, name → req.body
- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: formulário em React com onSubmit e preventDefault
- [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]]: NLW #2, dia 2: filtros do Proffy; for liga ao id
- [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]]: NLW #2, dia 3: fieldset, required, form=, name[]
- [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]]: NLW #2, Diego, dia 3: fieldsets do cadastro de aula; ids duplicados
- [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]]: JavaScript Ninja, semana 20, vídeo 03: form com username/pass para getElementsByName e querySelectorAll
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: value, method GET e preventDefault no envio
