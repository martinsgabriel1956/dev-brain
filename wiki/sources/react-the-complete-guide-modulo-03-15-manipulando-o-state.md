---
type: source
title: "Manipulando o state (React: The Complete Guide, módulo 03, aula 15)"
aliases: ["Max React módulo 03 aula 15", "base-syntax-15-manipulating-the-state", "this.setState"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, state, setstate, imutabilidade, re-render, props, reconciliacao, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-15-manipulando-o-state.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Manipulando o state (React: The Complete Guide, módulo 03, aula 15)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]):

1. **Mutar não funciona.** `this.state.persons[0].name = 'Maximilian'` gera um aviso e a tela continua com Max: o React "não vai captar essa mudança".
2. **`this.setState`**, herdado de `Component`, atualiza o state e avisa o React para atualizar o DOM ([[wiki/concepts/setstate]]).
3. **Mescla:** `setState` recebe um objeto e o **mescla** com o state existente. Com `otherState: 'some other value'` no state, `this.setState({ persons: [...] })` troca `persons` e preserva `otherState`. Ele muda Max para Maximilian e Stephanie para 27.
4. **Só duas coisas atualizam o DOM:** mudança de **state** e de **props**. O `App` muda state; o `Person`, que não tem state, recebe props novas. O React compara o que já renderizou com o que renderizaria agora e atualiza só onde precisa.

## Key Claims

- "Não deveríamos mutar, o que significa mudar, o state diretamente assim; o React não vai reconhecer isso e não vai captar essa mudança."
- "setState recebe um objeto como argumento e vai mesclar o que quer que definamos aqui com nosso state existente."
- "Ele não vai descartar o outro state, mas vai simplesmente mesclar o state antigo com o novo."
- "Não há muitas coisas que levam o React a atualizar o DOM; na verdade, só há duas: mudar o state e [...] props."
- "Ele basicamente analisa o código que já renderizou no DOM e o código que renderizaria agora [...] e então atualiza o DOM existente em todos os lugares onde precisa."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/setstate]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/reconciliacao]], [[wiki/concepts/virtual-dom]]
- [[wiki/concepts/props-react]]
- [[wiki/concepts/shallow-compare]]

## Precisões e tensões com a wiki

- **A mescla é rasa.** Só o primeiro nível do objeto é preservado; `persons` é substituído inteiro, por isso a aula reescreve o array todo. Mesclar `{ user: { name } }` apaga os outros campos de `user` ([[wiki/concepts/setstate]]). Confiança alta.
- **"Só state e props" é simplificação.** Um componente também re-renderiza quando o pai re-renderiza (mesmo com as mesmas props, salvo `React.memo`/`PureComponent`), quando um Context que ele consome muda e com `forceUpdate`. E re-renderizar não é tocar o DOM: o React só aplica as diferenças ([[wiki/concepts/reconciliacao]], [[wiki/concepts/react-memo]]). Confiança alta.
- **Por que mutar "não funciona":** a mutação muda o objeto, mas nada avisa o React; e mesmo num re-render posterior, comparações por referência (`PureComponent`, `memo`) não veriam diferença ([[wiki/concepts/imutabilidade]], [[wiki/concepts/shallow-compare]]). O aviso no editor vem da regra `react/no-direct-mutation-state` do ESLint do CRA, não do React `[external]`. Confiança média.
- **`setState` é assíncrono e agrupado.** Ler `this.state` logo depois traz o valor antigo; quando o novo depende do anterior, usa-se a forma função `this.setState(prev => ...)`. O exemplo não precisa porque fixa os valores ([[wiki/concepts/setstate]]). Confiança alta.
- **"Mutar o state" de novo:** a aula usa o verbo certo (não mutar); o cartão de state da aula 13 usa o errado.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-16-hook-usestate]]
