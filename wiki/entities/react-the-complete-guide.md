---
type: entity
title: "React: The Complete Guide (Maximilian Schwarzmüller, versão React 16)"
aliases: ["React - The Complete Guide", "React 16 - The Complete Guide", "curso de React do Max", "react-course-old", "Burger Builder", "Max React módulo 05"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 58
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

## Módulo 03: sintaxe básica (Base Syntax)

1. [[wiki/sources/react-the-complete-guide-modulo-03-01-introducao]]: projeto local em vez do CodePen
2. [[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]: npm, webpack, Babel, dev server
3. [[wiki/sources/react-the-complete-guide-modulo-03-03-usando-create-react-app]]: `create-react-app --scripts-version 1.1.5`, `npm start`
4. [[wiki/sources/react-the-complete-guide-modulo-03-04-entendendo-a-estrutura-de-pastas]]: `public`, `src`, `div#root`, PWA; PDF de editor (anexo)
5. [[wiki/sources/react-the-complete-guide-modulo-03-05-entendendo-o-basico-de-componentes]]: componente raiz, classe com `render`
6. [[wiki/sources/react-the-complete-guide-modulo-03-06-entendendo-jsx]]: JSX → `React.createElement`
7. [[wiki/sources/react-the-complete-guide-modulo-03-07-restricoes-do-jsx]]: `className`, raiz única
8. [[wiki/sources/react-the-complete-guide-modulo-03-08-criando-um-componente-funcional]]: `Person.js` como função; PDF de componentes (anexo)
9. [[wiki/sources/react-the-complete-guide-modulo-03-09-trabalhando-com-componentes]]: reutilizar e configurar
10. [[wiki/sources/react-the-complete-guide-modulo-03-10-exibindo-conteudo-dinamico]]: chaves simples
11. [[wiki/sources/react-the-complete-guide-modulo-03-11-trabalhando-com-props]]: `props`; cartão de props (anexo)
12. [[wiki/sources/react-the-complete-guide-modulo-03-12-entendendo-a-propriedade-children]]: `props.children`
13. [[wiki/sources/react-the-complete-guide-modulo-03-13-entendendo-e-usando-state]]: `state` em classe; cartão de state (anexo)
14. [[wiki/sources/react-the-complete-guide-modulo-03-14-tratando-eventos]]: `onClick`, handler sem parênteses
15. [[wiki/sources/react-the-complete-guide-modulo-03-15-manipulando-o-state]]: `setState` mescla; só state e props atualizam
16. [[wiki/sources/react-the-complete-guide-modulo-03-16-hook-usestate]]: `useState` substitui; cartão de useState (anexo)
17. [[wiki/sources/react-the-complete-guide-modulo-03-17-componentes-stateless-vs-stateful]]: containers × apresentação
18. [[wiki/sources/react-the-complete-guide-modulo-03-18-passando-referencias-de-metodos]]: função como prop, `bind` × arrow
19. [[wiki/sources/react-the-complete-guide-modulo-03-19-adicionando-two-way-binding]]: `onChange` + `value`
20. [[wiki/sources/react-the-complete-guide-modulo-03-20-estilizando-com-folhas-de-estilo]]: `Person.css` global importado
21. [[wiki/sources/react-the-complete-guide-modulo-03-21-entendendo-estilos-inline]]: `style={objeto}`
22. [[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]: `UserInput`/`UserOutput`

A pasta se chama `02 Base Syntax`, mas é o terceiro módulo; raws com prefixo `react-the-complete-guide-modulo-03-`. A aula de `useState` (VTT sem número, gravada para o React 16.8) entra depois da 15, como a própria aula 15 anuncia; os VTT `16` a `20` viram as aulas 17 a 21. O enunciado do exercício só existe no `App.js` do anexo. Erros registrados nas sources: `createElement` com "pelo menos três argumentos", "só state e props atualizam o DOM", `bind` "mais eficiente" que arrow, "alarme falso" no aviso de `value`, `props.children` "null", "obrigatório envolver" com React 16, e a aposta de que Hooks talvez não vingassem.

## Módulo 05: estilização (Styling)

1. [[wiki/sources/react-the-complete-guide-modulo-05-01-introducao]]: inline (escopo) × CSS importado (global)
2. [[wiki/sources/react-the-complete-guide-modulo-05-02-delineando-o-problema]]: botão sem hover; meta verde/vermelho
3. [[wiki/sources/react-the-complete-guide-modulo-05-03-definindo-estilos-dinamicamente]]: `style.backgroundColor = 'red'` no `if`
4. [[wiki/sources/react-the-complete-guide-modulo-05-04-definindo-nomes-de-classe-dinamicamente]]: array de classes + `join(' ')`
5. [[wiki/sources/react-the-complete-guide-modulo-05-05-adicionando-e-usando-radium]]: Radium como HOC, `':hover'`
6. [[wiki/sources/react-the-complete-guide-modulo-05-06-usando-radium-para-media-queries]]: `'@media ...'` e `StyleRoot`
7. [[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]: tagged template, `styled.div`
8. [[wiki/sources/react-the-complete-guide-modulo-05-08-mais-sobre-styled-components]]: classes no `<head>`, `&:hover`
9. [[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]: `${props => ...}`
10. [[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]: `npm run eject`, `localIdentName`, `classes.Button`
11. [[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]: `classes.Person`, `*.module.css`; o curso adota CSS Modules

A pasta `05 Styling` é de fato o quinto módulo; o quarto (Lists & Conditionals) não foi ingerido, e o roteiro da aula 08 do módulo 01 punha debugging antes de estilo. Código conferido nos anexos `styling--01-radium`, `--02-styled-components` e `--03-finished` (React 16.10, react-scripts 1.0.13, Radium 0.19, styled-components 4.4). Datado: Radium arquivado, styled-components em manutenção, eject do CRA; CSS Modules segue atual.

## Módulo 06: debugging

1. [[wiki/sources/react-the-complete-guide-modulo-06-01-introducao]]: erros são inevitáveis; erro lógico é pior que mensagem
2. [[wiki/sources/react-the-complete-guide-modulo-06-02-entendendo-mensagens-de-erro]]: `event.input.value`, *cannot read property value of undefined*, linha 27
3. [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]: `p.userId`, aba Sources, source maps, breakpoint e step into
4. [[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]: React DevTools, abas Components/Profiler, editar props e state
5. [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]: `ErrorBoundary` de classe, `componentDidCatch`, `key` no elemento externo
6. [[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]: recapitulação das quatro ferramentas

Pasta `06 Debugging`, sexto módulo de fato (o 04 segue não ingerido). Código conferido no anexo `debugging--01-finished` (React `^16.0.0-rc.3`, projeto ejetado com `react-dev-utils` 4). A aula 04 foi regravada (abas da DevTools v4). Precisões registradas nas sources: o `ErrorBoundary` do anexo renderiza o objeto `Error` (deveria ser `error.message`), "higher-order component" para um wrapper por children, `getDerivedStateFromError` ausente (veio no 16.6), e o texto da mensagem de `undefined` mudou no V8.

## Key sources

- As oito sources do módulo 01, as onze do módulo 02, as 22 do módulo 03, as onze do módulo 05 e as seis do módulo 06 acima.
