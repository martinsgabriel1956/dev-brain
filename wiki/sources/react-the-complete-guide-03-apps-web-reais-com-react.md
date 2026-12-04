---
type: source
title: "Apps web React da vida real (React: The Complete Guide, módulo 01, aula 03)"
aliases: ["Max React aula 03", "getting-started-03-real-life-react-web-apps"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, componentes, reutilizacao, vue, udemy, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-03-apps-web-reais-com-react.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Apps web React da vida real (React: The Complete Guide, módulo 01, aula 03)

## TL;DR

Aula de cerca de 2,5 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Mostra componentes em dois sites reais.

- **reactjs.org** (feito em [[wiki/entities/react|React]]): Header com Single Navigation Item, Starting Image/Call-To-Action e Image Code Snippet com descrição ao lado. O mesmo elemento aparece repetido com conteúdo diferente.
- **Udemy**, numa busca por [[wiki/entities/vue|Vue.js]]: Header com Search Bar, Search Results Summary (filtros) e os resultados como List Item reutilizados: "cada um [...] tem uma imagem e um título diferente, mas, no fundo, são todos iguais".
- Dá para fazer tudo "na mão" com HTML, JS e CSS, mas repetindo código. Com componentes, "você constrói seus próprios elementos HTML" e os reutiliza ([[wiki/concepts/componentizacao]]).
- A Udemy usa "um framework JavaScript" para facilitar o desenvolvimento e, "isto é importante", manter e atualizar a página.

## Key Claims

- "Isso parece uma página web normal, e é; mas podemos dividi-la em componentes."
- "Temos um elemento aqui e então o mesmo elemento, com conteúdo diferente, sendo usado abaixo dele."
- "Você pode fazer tudo isso no código, na mão, só com HTML, JavaScript e CSS, mas aí vai ter que repetir seu código de novo e de novo."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]], [[wiki/entities/vue]].
- Udemy: plataforma do curso, citada como exemplo; sem página na wiki.

## Concepts

- [[wiki/concepts/componentizacao]]
- [[wiki/concepts/dry]]

## Precisões e tensões com a wiki

- **A "repetição" com HTML puro já tinha resposta no servidor.** Uma lista de resultados com a mesma estrutura sai de um laço num template (PHP, Rails), sem React. O ganho dos componentes no cliente aparece quando cada item tem estado e comportamento, como o próprio Max diz na aula 04. Mesma ressalva registrada para a KaBuM no FrontPUSH ([[wiki/sources/frontpush-conceitos-gerais-react-interface-dinamica-spa-virtual-dom-jsx]]). Confiança alta.
- **Qual framework a Udemy usava na época** não é dito nem verificável aqui. Na década de 2010 a Udemy era conhecida por usar AngularJS (inferência, não verificada nesta sessão).

## Open Questions

- Os trechos do site do React citados como "Image Code Snippet" eram os exemplos editáveis da home antiga (reactjs.org, 2017). Não há print nos arquivos.

## Raw quotes

- "Por trás dos panos, este elemento HTML já tem todo esse conteúdo dentro dele."

## Continuação

- [[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]
