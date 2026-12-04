---
type: source
title: "Escrevendo nosso primeiro código React (React: The Complete Guide, módulo 01, aula 04)"
aliases: ["Max React aula 04", "getting-started-04-writing-our-first-react-code", "Person component no CodePen"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, react-dom, jsx, babel, props, codepen, componente-funcao, classname, elemento-raiz, reactdom-render, spa, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Escrevendo nosso primeiro código React (React: The Complete Guide, módulo 01, aula 04)

## TL;DR

Aula prática de cerca de 15 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) no [[wiki/entities/codepen|CodePen]]. Parte de dois cartões de pessoa em HTML e CSS e chega a um app React com um componente reutilizado.

1. **HTML e CSS:** `div.person` com `h1` (Max) e `p` ("Your age: 28"); CSS de cartão (borda `1px solid #ccc`, `box-shadow: 0 2px 2px`, `#eee`, largura 200px, padding 20px, `inline-block`, margem 10px). Copia para Manu, 29. A estrutura se repete; só os dados mudam: isso é um componente.
2. **Setup no CodePen:** quick add de **React** (lá, 15.6.1; o curso usa 16) e **ReactDOM**, e **[[wiki/entities/babel|Babel]]** como pré-processador. React cria componentes; ReactDOM os renderiza no DOM real; Babel compila JS "de próxima geração" e o JSX para JS que o navegador roda ([[wiki/concepts/transpilador]]).
3. **Componente = função:** `function Person() { return (...) }`, com P maiúsculo ("necessário para usá-la corretamente com o React"). O retorno é [[wiki/concepts/jsx|JSX]]: "parece HTML mas não é", "só açúcar sintático", compilado para JS normal. Há "uma forma diferente" de componente, vista mais tarde no curso.
4. **Render:** `ReactDOM.render(<Person />, document.querySelector('#p1'))`. O estilo some porque `class` é palavra reservada do JS: em JSX é `className`.
5. **Props:** `function Person(props)` e `<Person name="Max" age="28" />`; no JSX, `{props.name}` e `{props.age}`, "só um par de chaves". Um segundo `ReactDOM.render` em `#p2` com Manu, 29: a mesma função, dados diferentes ([[wiki/concepts/props-react]]).
6. **Um render só:** uma `div#app`, uma variável `app` com JSX envolvendo os dois `<Person />` numa `div` ("JSX tem a exigência de ter só um elemento raiz") e um único `ReactDOM.render`. Os cartões ficam lado a lado. É "de longe a forma mais popular" e a que cria [[wiki/concepts/single-page-application|single page applications]].

## Key Claims

- "Na sua forma mais básica [...] um componente React é só uma função."
- "Garanta que ela comece com P maiúsculo, isso é necessário para usá-la corretamente com o React."
- "O React em si é meio que a lógica de que precisamos para criar esses componentes React [...] O React DOM, então, trata de renderizar esses componentes no DOM real."
- Babel "compila o código JavaScript de próxima geração que você está escrevendo aqui para um código que roda bem no navegador".
- JSX "parece HTML mas não é [...] é só açúcar sintático; por trás dos panos, isso é compilado para código JavaScript normal".
- "class, na verdade, é uma palavra-chave em JavaScript, então o React transforma isso em className, e essa é a melhor prova de que isto parece HTML mas não é."
- "Props simplesmente contém todos os atributos que eu adiciono ao meu próprio componente."
- "Exibimos conteúdo dinâmico no React com chaves [...] só um par de chaves."
- "O JSX tem a exigência de ter só um elemento raiz, então elementos adjacentes não são permitidos [...] existem formas de contornar essa limitação."
- "Em aplicações muito grandes, você pode compor a aplicação inteira de pedaços reutilizáveis."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].
- [[wiki/entities/react]], [[wiki/entities/codepen]], [[wiki/entities/babel]] (criada neste ingest).
- Manu: colega dele, só nome de exemplo.

## Concepts

- [[wiki/concepts/jsx]]
- [[wiki/concepts/props-react]]
- [[wiki/concepts/componentizacao]]
- [[wiki/concepts/transpilador]]
- [[wiki/concepts/single-page-application]]
- [[wiki/concepts/dom]]

## Precisões e tensões com a wiki

- **`ReactDOM.render` foi removido.** O React 18 (2022) o depreciou em favor de `createRoot(el).render(<App />)`, importado de `react-dom/client`, e o React 19 (dez/2024) o removeu `[external]` (https://react.dev/blog/2024/04/25/react-19-upgrade-guide). A skill usa `createRoot` nos exemplos `[skill: tech-mentor-frontend]`. O código da aula não roda num React atual. Confiança alta.
- **"A forma diferente" é o componente de classe, e virou legado.** Com Hooks (React 16.8, fev/2019), função passou a ser o padrão; a documentação atual ensina só funções ([[wiki/entities/react]]). Confiança alta.
- **Por que o P maiúsculo é obrigatório:** o compilador do JSX trata tag minúscula como string (`'person'`, um elemento do DOM) e maiúscula como referência a uma variável (`Person`). Não é convenção, é como o JSX distingue os dois ([[wiki/concepts/jsx]]). Confiança alta.
- **O "custom element tratado como bloco" não existe.** Max explica que o `inline-block` foi ignorado porque o React envolve o componente num elemento próprio. O React não cria elemento nenhum para o componente: no DOM fica só a `div.person`. O que empilha os cartões são as `div#p1` e `div#p2`, que são blocos comuns, uma por cartão. No passo 6 os dois cartões passam a dividir a mesma `div` e ficam lado a lado, o que confirma a leitura. Liga com a precisão da aula 02 sobre "elementos HTML personalizados" ([[wiki/sources/react-the-complete-guide-02-o-que-e-react]]). Confiança alta.
- **O estilo sumido com `class` depende da versão.** No React 15 (o do CodePen), atributos fora da lista conhecida eram descartados, e `class` sumia. Do React 16 em diante, `class` chega ao DOM com um aviso no console, e o estilo funcionaria. `className` continua sendo o certo ([[wiki/concepts/jsx]]). Confiança média-alta.
- **"Formas de contornar" a raiz única:** Fragment (`<React.Fragment>` e `<>...</>`, React 16.2) e arrays com `key` ([[wiki/concepts/jsx]]).
- **Babel no navegador é coisa de playground.** No CodePen o Babel compila no cliente; em projeto, a compilação é no build. O padrão de 2017 era o create-react-app (Webpack + Babel), descontinuado em fev/2025; hoje é Vite ([[wiki/entities/create-react-app]]). `[skill: tech-mentor-frontend]`
- **Props como string:** `age="28"` passa a string `'28'`; número seria `age={28}`. Para exibir não faz diferença ([[wiki/concepts/props-react]]).

## Open Questions

- "Seria mais problemático se fôssemos fazer algo com cada um destes trechos com JavaScript, até": frase truncada na fala, traduzida como está.
- O código final não aparece escrito nas legendas; a reconstrução acima segue a narração.

## Raw quotes

- "Isso certamente parece estranho agora, parece HTML em JavaScript."
- "Escrevemos o código HTML só uma vez e agora podemos reutilizá-lo de novo e de novo."

## Continuação

- [[wiki/sources/react-the-complete-guide-05-por-que-usar-react]]
- [[wiki/sources/react-the-complete-guide-07-spa-vs-mpa]]: a "alternativa com múltiplas chamadas ao ReactDOM.render" prometida no fim.
