---
type: source
title: "O que é React? (React: The Complete Guide, módulo 01, aula 02, com o cartão de componentes)"
aliases: ["Max React aula 02", "getting-started-02-what-is-react", "components-learning-card", "Cartão de aprendizado: componentes"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, componentes, componentizacao, reutilizacao, interface-de-usuario, biblioteca, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-02-o-que-e-react.md"
source_file_2: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-02-anexo-cartao-componentes.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# O que é React? (React: The Complete Guide, módulo 01, aula 02)

## TL;DR

Aula de cerca de 3 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]), mais o PDF anexo do módulo, um cartão com o diagrama de uma página dividida em componentes. Parte da definição oficial: "React é uma biblioteca JavaScript para construir interfaces de usuário", e lê as duas metades.

- **"Biblioteca JavaScript":** apps React "rodam no navegador. Eles não rodam no servidor". Por isso "as coisas acontecem instantaneamente": não se espera o servidor para mostrar algo novo.
- **"Interfaces de usuário":** o React trata de construí-las com componentes. "Dá para dividir qualquer página web em componentes": Header, Sidebar, Article Content ([[wiki/concepts/componentizacao]]).
- **Por que componentes:** pedaços de código contidos; facilitam o trabalho em equipe e, sozinho, a manutenção (mudar o título é mexer só naquele componente); reutilização (escreve o item de lista uma vez e repete).
- **A analogia central:** "componentes React podem ser pensados como elementos HTML personalizados".
- **O cartão (PDF):** Header, Side-Drawer, List com três List-Item, Aside; setas mostram `<div>`, `<nav>`, `<ul>` e `<li>` virando componentes. Três notas: toda página se divide em pedaços granulares; componentes reutilizáveis facilitam criar páginas; o HTML "normal" não tem todos os elementos de que precisamos, ou os que existem não têm a funcionalidade procurada.

## Key Claims

- "React é uma biblioteca JavaScript para construir interfaces de usuário" (citada da página oficial).
- "Apps React rodam no navegador. Eles não rodam no servidor, eles rodam no navegador, e isso nos dá uma grande vantagem."
- "Se você pensar bem, dá para dividir qualquer página web em componentes."
- "Se mudarmos o título mais tarde, só precisamos ir naquele componente e atualizá-lo."
- "No fim, você está só escrevendo elementos HTML personalizados."
- Cartão: "O HTML 'normal' não tem todos os elementos/componentes de que precisamos. Ou os elementos existentes não têm a funcionalidade que estamos procurando."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/componentizacao]]
- [[wiki/concepts/separacao-de-responsabilidades]]
- [[wiki/concepts/renderizacao-ssr-vs-csr]]

## Precisões e tensões com a wiki

- **"Não rodam no servidor" não vale mais como definição.** React renderiza no servidor desde o início (`renderToString`), e hoje há Server Components, que só rodam no servidor. Em 2017, para um curso focado em SPA, a frase era uma simplificação razoável; em 2026 está desatualizada ([[wiki/concepts/renderizacao-ssr-vs-csr]]). `[skill: tech-mentor-frontend]` Confiança alta.
- **"Elemento HTML personalizado" é analogia, não mecanismo.** Um componente React não existe no DOM: o navegador só vê o que ele devolve (a `div`, o `h1`). O que de fato cria tags novas no navegador são os Web Components (`customElements.define`), outra tecnologia. A aula 04 mostra a consequência sem perceber ([[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]). `[skill: tech-mentor-frontend]` Confiança alta.
- **Concorda com a wiki** na definição de [[wiki/concepts/componentizacao]] (peças isoladas e reutilizáveis, mudar em um lugar só) e com a fala de [[wiki/entities/diego-fernandes]] na NLW.
- **reactjs.org virou react.dev** em março de 2023; a frase da página hoje é "The library for web and native user interfaces" `[external]` (https://react.dev). Confiança média quanto à redação exata.

## Open Questions

- O exemplo de página (cabeçalho, barra lateral, conteúdo) aparece num slide que não está nos arquivos; o PDF anexo é uma versão mais completa do mesmo diagrama.

## Raw quotes

- "Componentes React podem ser pensados como elementos HTML personalizados."
- "Não precisamos construir nossa página web inteira como uma única imagem maior."

## Continuação

- [[wiki/sources/react-the-complete-guide-03-apps-web-reais-com-react]]
