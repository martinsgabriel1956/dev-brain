---
type: entity
title: "React: The Complete Guide (Maximilian Schwarzmüller, versão React 16)"
aliases: ["React - The Complete Guide", "React 16 - The Complete Guide", "curso de React do Max", "react-course-old", "Burger Builder"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 19
tags: [curso, react, udemy, frontend, burger-builder, redux, react-router]
skill: tech-mentor-frontend
status: stub
---

# React: The Complete Guide (versão React 16)

Curso de [[wiki/entities/react|React]] de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] na Udemy, na versão antiga gravada para o React 16 (2017; o CodePen da aula 04 ainda trazia o 15.6.1). Os arquivos vieram numa pasta `react-course-old`, com legendas em inglês, traduzidas para o português nesta wiki. O título é inferido (instrutor, versão e projeto Burger Builder); não aparece nos arquivos.

**Projeto contínuo:** o Burger Builder, em que se monta um hambúrguer adicionando e removendo ingredientes; cada módulo teórico é aplicado a ele.

**Roteiro** ([[wiki/sources/react-the-complete-guide-08-visao-geral-do-curso]]): JS de próxima geração (opcional), básico do React, debugging, estilo, componentes a fundo (ciclo de vida), HTTP, roteamento, formulários, Redux, autenticação, testes, deploy e bônus (animação, Next.js, Webpack).

**Datado:** ensina `ReactDOM.render` (removido no React 19), componentes de classe e ciclo de vida, Redux como padrão de estado e Webpack na mão. Os conceitos (componentes, props, JSX, SPA × MPA) seguem valendo; as precisões estão em cada source.

## Módulo 01: Getting Started

1. [[wiki/sources/react-the-complete-guide-01-introducao]]: apresentação e Burger Builder
2. [[wiki/sources/react-the-complete-guide-02-o-que-e-react]]: biblioteca JS para UI; componentes; cartão de componentes (PDF)
3. [[wiki/sources/react-the-complete-guide-03-apps-web-reais-com-react]]: reactjs.org e Udemy divididos em componentes
4. [[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]: CodePen, React + ReactDOM + Babel, `Person`, props, um render só
5. [[wiki/sources/react-the-complete-guide-05-por-que-usar-react]]: estado da UI, comunidade, ecossistema
6. [[wiki/sources/react-the-complete-guide-06-alternativas-ao-react]]: Angular, Vue; jQuery não é alternativa
7. [[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]: SPA × MPA e chamadas ao `ReactDOM.render`
8. [[wiki/sources/react-the-complete-guide-08-visao-geral-do-curso]]: roteiro

Os arquivos de legenda das aulas 5 a 8 vieram com o nome da aula seguinte (`06` a `09`); a aula "como aproveitar ao máximo este curso" não veio.

## Módulo 02: JavaScript de próxima geração (opcional)

1. [[wiki/sources/react-the-complete-guide-modulo-02-01-introducao]]: módulo opcional para quem não usou ES6
2. [[wiki/sources/react-the-complete-guide-modulo-02-02-let-e-const]]: `let` para o que muda, `const` para o resto
3. [[wiki/sources/react-the-complete-guide-modulo-02-03-arrow-functions]]: formas de sintaxe e `this`
4. [[wiki/sources/react-the-complete-guide-modulo-02-04-exports-e-imports]]: default × nomeado, `as`, `import * as`
5. [[wiki/sources/react-the-complete-guide-modulo-02-05-classes]]: `class`, `extends`, `super`
6. [[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]: campos de classe e métodos-arrow
7. [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]: os três pontos
8. [[wiki/sources/react-the-complete-guide-modulo-02-08-desestruturacao]]: array por posição, objeto por nome
9. [[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]]: cópia de ponteiro e cópia com spread
10. [[wiki/sources/react-the-complete-guide-modulo-02-10-funcoes-de-array]]: `map` devolve array novo
11. [[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]: fecho + PDF de resumo (anexo)

Demos no [[wiki/entities/jsbin|JS Bin]]. Os raws têm prefixo `react-the-complete-guide-modulo-02-` (o módulo 01 ficou sem o número do módulo). Erros registrados nas sources: `age` "undefined" na desestruturação (é `ReferenceError`), "`let` é o mesmo que `var`", classes "substituem protótipos", spread como "cópia real" (é rasa), `sort` listado junto de `map` sem avisar que muta.

## Key sources

- As oito sources do módulo 01 e as onze do módulo 02 acima.
