---
type: source
title: "Trabalhando com props (React: The Complete Guide, módulo 03, aula 11 + cartão de props)"
aliases: ["Max React módulo 03 aula 11", "base-syntax-11-working-with-props", "props-learning-card.pdf"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, props, componente-funcional, reutilizacao, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-11-trabalhando-com-props.md"
source_file_2: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-11-anexo-cartao-props.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Trabalhando com props (React: The Complete Guide, módulo 03, aula 11 + cartão de props)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) torna o `Person` configurável:

1. **Atributos no componente**, como num elemento HTML (`className`, `value`): `<Person name="Max" age="28" />`, Manu 29, Stephanie 26. Manu ganha tag de abertura e fechamento com `My Hobbies: Racing` no meio (aula 12).
2. **Nada muda** até o componente usar os dados.
3. **`props`:** o React passa **um argumento** à função, um objeto com todos os atributos. O nome é livre, mas `props` é a convenção. `I'm {props.name} and I am {props.age} years old!`.
4. **O melhor dos dois mundos:** template fixo, conteúdo definido por quem usa. Exemplos: input com `type` vindo de fora, `Person` estilizado como cartão.

**Cartão de props (PDF, um slide):** "mudanças vindas de FORA de um componente". `<Post title="My Post Title" />` dentro de `<AllPosts>`; no `<Post>`, `<h1>{props.title}</h1>`. O nome da prop "tem que bater"; `props` é o argumento da função; em classe, `this.props`.

## Key Claims

- "Você vai receber um argumento na sua função, um argumento que é passado para ela por padrão pelo React, que é um objeto com todas as propriedades deste componente, e propriedades significa os atributos que você adiciona no seu componente."
- "Teoricamente, você é livre para nomeá-lo de outra forma."
- "Temos um componente reutilizável, que tem um template claramente definido, mas, dentro dele, usamos conteúdo dinâmico, que definimos de fora."
- Cartão: "Em componentes baseados em classe, é this.props..."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].
- Manu e Stephanie: nomes de exemplo ("essa não é minha namorada").

## Concepts

- [[wiki/concepts/props-react]]
- [[wiki/concepts/componentizacao]]
- [[wiki/concepts/desestruturacao-javascript]]: o padrão atual é `({ name, age })`

## Precisões e tensões com a wiki

- **Desestruturar é o padrão hoje.** `const Person = ({ name, age }) =>` substitui `props.name`; o próprio Max disse no módulo 02 que não usaria muito desestruturação ([[wiki/sources/react-the-complete-guide-modulo-02-08-desestruturacao]]). `[skill: tech-mentor-frontend]`
- **Props são somente leitura.** A aula não diz, mas o componente não deve alterar `props`; mudança vem de quem passa (aula 18) ([[wiki/concepts/props-react]]). Confiança alta.
- **`age="28"` é string**, como no módulo 01; número seria `age={28}`.
- **Concorda com a wiki** (NLW, FrontPUSH, módulo 01).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-12-entendendo-a-propriedade-children]]
