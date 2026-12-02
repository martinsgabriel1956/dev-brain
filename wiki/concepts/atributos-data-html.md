---
type: concept
title: "Atributos data-* (HTML) e dataset"
aliases: ["data-*", "data attributes", "dataset", "data-id"]
date_created: 2026-11-16
date_updated: 2026-12-02
source_count: 6
tags: [html, javascript, dom, frontend]
skill: tech-mentor-frontend
status: stub
---

# Atributos data-* (HTML) e dataset

Qualquer atributo `data-<nome>` é válido em qualquer elemento e serve para guardar dados da aplicação no próprio HTML. No JavaScript eles aparecem em `elemento.dataset`: `data-id` vira `dataset.id`, e `data-user-name` vira `dataset.userName` (camelCase). O valor é sempre string. No CSS, dá para selecionar com `[data-id="3"]`. `[external]` (https://developer.mozilla.org/en-US/docs/Learn/HTML/Howto/Use_data_attributes)

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] marca cada item de coleta com `data-id="1"` a `"6"`:
- **Por que não `id`:** "não é muito legal a gente deixar números" num `id`. O HTML5 até aceita `id="1"`, mas o seletor CSS precisaria de escape.
- **Leitura:** o clique lê `event.target.dataset.id` ("o s é menorzinho").
- **Uso:** esse valor alimenta o array `selectedItems`. Ver [[wiki/concepts/classlist-javascript]] e [[wiki/concepts/array]].

## No JavaScript Ninja, semana 21, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]], `data-js` vira "boa prática que vai começar a usar a partir de agora": classe "só pro CSS", e o elemento que o JavaScript manipula ganha `data-js="nome"`, pego com `document.querySelector('[data-js="button"]')` ("usei o colchetes aqui porque é um atributo"), "como se fosse um id" mas sem criar global. Verificado no Chromium do app: `dataset.js` dá `'button'`. É convenção (classes `js-*` fazem o mesmo papel); o CSS também pode selecionar o atributo.

## No JavaScript Ninja, semana 25 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]] e [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]], toda a marcação usa `data-js` (`div`, `link`, `span`, `input`), e a função `on` recebe o seletor `'[data-js="link"]'`.

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]], a regra é repetida: "por padrão, não vamos manipular elementos utilizando classes", e sim `data-js`. Em [[wiki/sources/javascript-ninja-dom-atributos]], `data-js` é "padrão do HTML5, o data-attributes", lido com `getAttribute('data-js')` e criado com `setAttribute('data-js2', ...)`; os valores de `data-number` voltam como string. `[external]` `el.dataset.number2` lê o mesmo atributo, também como string (verificado) ([[wiki/concepts/atributos-vs-propriedades-dom]]).

## Key sources

- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: `data-id` nos itens de coleta, lido com `dataset.id`
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: JavaScript Ninja, semana 21, vídeo 03: data-js como gancho do JavaScript, classe só para o CSS
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: JavaScript Ninja, semana 25, vídeo 02: div, link e span com data-js
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: JavaScript Ninja, semana 25, vídeo 03: input e select com data-js
- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]: JavaScript Ninja, semana 26, vídeo 01: data-js no lugar de classe para selecionar
- [[wiki/sources/javascript-ninja-dom-atributos]]: JavaScript Ninja, semana 26, vídeo 06: getAttribute/setAttribute em data-js; valores como string
