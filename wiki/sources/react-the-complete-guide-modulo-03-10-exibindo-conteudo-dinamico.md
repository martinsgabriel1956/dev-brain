---
type: source
title: "Exibindo conteúdo dinâmico (React: The Complete Guide, módulo 03, aula 10)"
aliases: ["Max React módulo 03 aula 10", "base-syntax-10-outputting-dynamic-content", "chaves no JSX"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, jsx, expressoes, chaves, conteudo-dinamico, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-10-exibindo-conteudo-dinamico.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Exibindo conteúdo dinâmico (React: The Complete Guide, módulo 03, aula 10)

## TL;DR

Aula de 3 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Em `I'm a Person and I am X years old`, ele troca X por `Math.floor(Math.random() * 30)`. Sem chaves, sai como texto ("como o React saberia?"); com **chaves simples** `{...}`, roda como JavaScript (0, 9, 20, e muda a cada reload). Dentro das chaves cabem só **expressões curtas de uma linha** (cálculos, chamadas de função); não dá para definir uma classe ali. A função chamada pode fazer coisas complexas. Próximo passo: configurar o componente de fora, por atributos.

## Key Claims

- "Se temos algum conteúdo dinâmico na nossa parte JSX que queremos rodar como código JavaScript e não interpretar como texto, temos que envolvê-lo em chaves simples."
- "Podemos executar expressões de uma linha, expressões curtas e simples, como cálculos simples ou chamadas de função."
- "Eu poderia chamar uma função aqui, e essa função poderia então fazer coisas mais complexas."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].

## Concepts

- [[wiki/concepts/jsx]]
- [[wiki/concepts/renderizacao-condicional]]: expressões nas chaves são a base do ternário e do `&&`

## Precisões e tensões com a wiki

- **O critério é expressão × statement, não "uma linha".** Cabe qualquer expressão, mesmo em várias linhas (um `map` longo, um ternário); não cabem statements (`if`, `for`, declarações). Uma *class expression* também é expressão, mas não renderiza ([[wiki/concepts/jsx]]). Confiança alta.
- **Aleatório no render** é impuro: o valor muda a cada re-render, não só a cada reload. No React atual, o Strict Mode chama o componente duas vezes em dev, o que expõe isso; `Math.random` no corpo do componente costuma ir para state ou `useMemo` `[skill: tech-mentor-frontend]`. Inferência a partir da referência `react-core.md` (Strict Mode).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-11-trabalhando-com-props]]
