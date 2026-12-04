---
type: source
title: "Entendendo e usando state (React: The Complete Guide, módulo 03, aula 13 + cartão de state)"
aliases: ["Max React módulo 03 aula 13", "base-syntax-13-understanding-and-using-state", "state-learning-card.pdf", "this.state"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, state, componente-de-classe, campos-de-classe, this, re-render, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-13-entendendo-e-usando-state.md"
source_file_2: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-13-anexo-cartao-state.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo e usando state (React: The Complete Guide, módulo 03, aula 13 + cartão de state)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) introduz o state no `App`, que é um [[wiki/concepts/componente-de-classe-react|componente de classe]]:

1. **Motivação:** um botão `Switch Name` vai trocar um nome; para isso os nomes não podem ficar fixos no JSX.
2. **Propriedade de classe:** numa classe, `something = valor` (sem `var`) é um campo ([[wiki/concepts/classes-javascript]]).
3. **`state` é especial e reservado.** Props vêm de fora; state é gerenciado dentro. Na época só existia em classes; o React 16.8 trouxe Hooks (aula 16). Mesmo assim, use componentes funcionais sempre que possível, porque state espalhado deixa o app "imprevisível e difícil de gerenciar".
4. **Valor:** `state = { persons: [{ name: 'Max', age: 28 }, { name: 'Manu', age: 29 }, { name: 'Stephanie', age: 26 }] }` (idades como número).
5. **Leitura:** `{this.state.persons[0].name}`, `this` = a classe. O botão ainda não faz nada; a saída é a mesma.
6. **O especial:** quando o state muda, o React atualiza o DOM. Provado na aula 14–15.

**Cartão de state (PDF):** "mudanças vindas de DENTRO de um componente". `state` é nome reservado e "só pode ser definido em componentes baseados em classe"; em `<SignupForm>`, `state = {submitted: false}` e `this.setState({submitted: true})`, que "muta o state e dispara o re-render" e "é mesclado com o state original".

## Key Claims

- "Enquanto props são definidas e passadas de fora [...] state é gerenciado de dentro de um componente."
- "Ter state em todos os seus componentes e manipulá-lo de qualquer lugar no seu app torna seu app rapidamente imprevisível e difícil de gerenciar."
- "Se ele mudar, vai levar o React a re-renderizar nosso DOM, ou a atualizar o DOM, eu deveria dizer."
- Cartão: o `setState` "é mesclado com o state original".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/componente-de-classe-react]]
- [[wiki/concepts/setstate]] (criado neste ingest)
- [[wiki/concepts/useState]]
- [[wiki/concepts/estado]]
- [[wiki/concepts/classes-javascript]], [[wiki/concepts/this-javascript]]
- [[wiki/concepts/levantamento-de-estado]]: state concentrado em poucos componentes

## Precisões e tensões com a wiki

- **"Só em classes" é datado** desde o React 16.8 (fev/2019); a própria aula foi regravada para avisar, e o cartão de state, não ([[wiki/concepts/useState]]). Confiança alta.
- **O cartão diz "muta o state".** O `setState` não muta: agenda uma substituição mesclada (rasa) e um re-render. Mutar é o que a aula 15 proíbe ([[wiki/concepts/setstate]]). Confiança alta.
- **"Use state com cuidado"** sobrevive como colocation: manter o state no menor componente que precisa dele, e subi-lo só quando dois irmãos o compartilham `[skill: tech-mentor-frontend]` (`react-core.md`, Colocation e Lifting State) ([[wiki/concepts/levantamento-de-estado]]).
- **Campo de classe** (`state = {}` fora do constructor) só virou padrão no ES2022; em 2017 dependia de plugin do Babel, já habilitado pelo CRA ([[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-14-tratando-eventos]]
