---
type: source
title: "Solução do exercício opcional: UserInput e UserOutput (React: The Complete Guide, módulo 03, aula 22)"
aliases: ["Max React módulo 03 aula 22", "optional-assignment-solution", "UserInput UserOutput", "exercício de sintaxe básica"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, exercicio, props, state, setstate, two-way-binding, estilo-inline, css, componente-funcional, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-22-solucao-do-exercicio.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Solução do exercício opcional: UserInput e UserOutput (React: The Complete Guide, módulo 03, aula 22)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) resolve, em 22 min, as dez tarefas listadas no `App.js` do exercício:

1. **Componentes** `UserInput` e `UserOutput`, pasta e arquivo cada, como **funções** (nenhum gerencia state).
2. `UserInput` retorna um `<input type="text">` (sem `div`); `UserOutput`, uma `div` com dois parágrafos. Ele esquece o `export default` do `UserOutput` e o build acusa.
3. Três `<UserOutput />` e um `<UserInput />` no `App`.
4. **Props:** `userName="Max"`; `<p>Username: {props.userName}</p>`. Props diferenciam maiúsculas, ao contrário de atributos HTML.
5. **State** no `App` (o container): `state = { username: 'supermax' }`; dois outputs recebem `this.state.username`, um fica com `"Max"` fixo.
6. **Handler:** `usernameChangedHandler = (event) => { this.setState({ username: event.target.value }) }`. Campo-arrow porque `this` se perde quando o método roda como listener; um método comum (como `render`) serviria se não fosse usado assim.
7–8. **Referência:** `changed={this.usernameChangedHandler}` no `UserInput`; `onChange={props.changed}` no input. Digitar troca o nome nos dois outputs ligados ao state.
9. **Two-way binding:** `value={props.currentName}`, com `currentName={this.state.username}`. Sem aviso no console, porque desta vez há `value` **e** `onChange` ([[wiki/sources/react-the-complete-guide-modulo-03-19-adicionando-two-way-binding]]).
10. **Estilo, as duas formas:** inline no input (`const inputStyle = { border: '2px solid red' }`); `UserOutput.css` com `.UserOutput` (`width: 60%`, `padding: 16px`, `margin: 16px`, `border: 2px solid black`, `background-color: #ccc`, `text-align: center`), importado e aplicado na `div` raiz. "Mostra por que envolver seu componente num elemento raiz faz muito sentido."

Próximo módulo: renderização condicional e listas.

## Key Claims

- "Você precisa estender Component principalmente se quiser manipular state."
- "Container é só como você o chama. Não é um objeto especial que você tem que criar ou do qual tem que herdar."
- "Em HTML normal, os atributos não diferenciam maiúsculas de minúsculas [...] então podemos usar nomes que diferenciam."
- "Se você planeja usar a palavra-chave this dentro do método [...] você deveria usar esta sintaxe, em que você tem uma propriedade e atribui uma função."
- "Embora o React 16 de fato vá suportar retornar arrays, ainda é uma boa prática, na verdade obrigatório, envolver vários elementos lado a lado."
- Envolver num elemento raiz "não é só uma exigência irritante. Torna fácil atribuir um estilo ao seu componente".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/webpack]], [[wiki/entities/chrome-devtools]].

## Concepts

- [[wiki/concepts/props-react]], [[wiki/concepts/setstate]], [[wiki/concepts/two-way-binding]], [[wiki/concepts/componente-controlado]]
- [[wiki/concepts/container-presenter]]
- [[wiki/concepts/this-javascript]], [[wiki/concepts/classes-javascript]]
- [[wiki/concepts/css]]
- [[wiki/concepts/renderizacao-condicional]]: anunciada para o próximo módulo

## Precisões e tensões com a wiki

- **"Obrigatório envolver" contradiz a própria frase.** Um array com `key` já era válido no React 16.0, e o Fragment (16.2) elimina a `div` extra ([[wiki/sources/react-the-complete-guide-modulo-03-07-restricoes-do-jsx]]). Confiança alta.
- **O código final confirma a narração:** o `App.js` da solução tem exatamente as dez tarefas, `usernameChangedHandler`, `currentName` e o terceiro output com `"Max"` fixo; o `UserOutput` ficou com o segundo parágrafo "I hope I'll be overwritten!". Verificado nos anexos `base-syntax--assignment-solution`.
- **Hoje** o mesmo exercício seria um `App` funcional com `const [username, setUsername] = useState('supermax')` ([[wiki/sources/react-the-complete-guide-modulo-03-16-hook-usestate]]).

## Open Questions

- A legenda é autogerada e muito ruidosa ("re-act", "GSX", "def", "Apter genius", "Task Force"); correções no [[wiki/log]]. "Deixa eu rapidamente criar um e duplicá-lo" traduz "create bouffe and duplicated", lido como "create one and duplicate it".
- O vídeo do enunciado (`base-syntax-assignment-problem.mp4`) não tem legenda; o enunciado está só no `App.js` do anexo.

## Continuação

- Próximo módulo do curso: listas e conteúdo condicional (ainda não ingerido).
