---
type: source
title: "Passando referências de métodos entre componentes (React: The Complete Guide, módulo 03, aula 18)"
aliases: ["Max React módulo 03 aula 18", "base-syntax-17-passing-method-references", "função como prop", "bind vs arrow no onClick"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, props, callback, bind, arrow-function, this, performance, levantamento-de-estado, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-18-passando-referencias-de-metodos.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Passando referências de métodos entre componentes (React: The Complete Guide, módulo 03, aula 18)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) faz o clique no parágrafo do Manu disparar o `switchNameHandler` do `App`:

1. **Método como prop:** `<Person ... click={this.switchNameHandler} />` e, no `Person`, `<p onClick={props.click}>`. "Não é nenhum hack sofisticado", é "um padrão muito comum": o filho muda dados do pai sem acesso direto ao state ([[wiki/concepts/levantamento-de-estado]]).
2. **Passar argumento, forma 1 (`bind`):** `this.switchNameHandler.bind(this, 'Max!')`. O primeiro argumento fixa o `this`; os seguintes são passados à função. O handler passa a receber `newName`. O botão usa `'Maximilian'`; o parágrafo, `'Max!'`.
3. **Forma 2 (arrow no JSX):** `onClick={() => this.switchNameHandler('Maximilian!!')}`. A arrow de uma linha retorna implicitamente; aqui os parênteses não executam no render, porque a chamada está dentro de uma função anônima que só roda no clique.
4. **Recomendação:** a arrow "pode ser ineficiente", o React pode re-renderizar coisas demais; prefira `bind` "se puder".

## Key Claims

- "Podemos passar uma referência a esse handler como uma propriedade para o nosso componente, e isso não é nenhum hack sofisticado, isso é na verdade um padrão muito comum."
- "Você pode passar métodos também como props, para que possa chamar um método que talvez mude o state em outro componente, que não tem acesso direto ao state e que não deveria ter."
- "O que passamos aqui é uma função anônima, que vai ser executada num clique."
- "Esta é uma sintaxe muito conveniente, mas pode ser ineficiente [...] use a sintaxe de bind em vez disso, se puder."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].

## Concepts

- [[wiki/concepts/levantamento-de-estado]]
- [[wiki/concepts/props-react]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/arrow-functions]]
- [[wiki/concepts/funcoes-de-primeira-classe]]
- [[wiki/concepts/react-memo]]

## Precisões e tensões com a wiki

- **`bind` no render tem o mesmo custo da arrow.** `.bind(this, 'Max!')` dentro do JSX também cria uma função nova a cada render; as duas formas quebram igualmente a comparação de props de um filho com `React.memo`/`PureComponent`. A recomendação "prefira bind" não se sustenta; o que evita a função nova é um método já ligado (campo-arrow) sem argumento, ou `useCallback` ([[wiki/concepts/react-memo]]). Confiança alta.
- **E o custo raramente importa.** A documentação do React trata arrow inline como normal; só pesa quando o filho é memoizado ou a lista é grande. Com o React Compiler, a memoização é automática ([[wiki/concepts/react-compiler]]). `[skill: tech-mentor-frontend]` Confiança alta.
- **`<p onClick>`** não é acessível por teclado; elemento clicável deveria ser `<button>` ([[wiki/concepts/acessibilidade]]). Inferência.
- **Nome da prop:** `click` funciona, mas a convenção atual é `onClick`/`onSwitch` para callbacks. O próprio Max admite que `switchNameHandler` "não foi escolhido perfeitamente", porque também muda a idade.
- **Ordem:** VTT `17`, aula 18 nesta wiki.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-19-adicionando-two-way-binding]]
