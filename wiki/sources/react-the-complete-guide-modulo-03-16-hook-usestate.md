---
type: source
title: "Usando o hook useState (React: The Complete Guide, módulo 03, aula 16 + cartão de useState)"
aliases: ["Max React módulo 03 aula 16", "base-syntax-use-state-hook", "usestate-learning-card.pdf", "useState no curso do Max"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, hooks, useState, state, componente-funcional, desestruturacao, react-16-8, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-16-hook-usestate.md"
source_file_2: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-16-anexo-cartao-usestate.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Usando o hook useState (React: The Complete Guide, módulo 03, aula 16 + cartão de useState)

## TL;DR

Aula de 13 min, gravada depois do resto do módulo (React 16.8, 2019), de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Uma "excursão": o curso segue com classes.

1. **Por que classes no curso:** é "a sintaxe estabelecida", a dos projetos de empresas; Hooks são "totalmente opcionais" e "nem é certo" que serão a forma principal. Há dois módulos de Hooks no fim (um do zero, um convertendo o projeto).
2. **Conversão:** `const app = props => { ... return (JSX) }`, sem `render`, `export default app`. Exige React ≥ 16.8 no `package.json`.
3. **`useState(estadoInicial)`** devolve **sempre um array de dois elementos**: o state atual e uma função que o atualiza e re-renderiza. Com desestruturação: `const [personsState, setPersonsState] = useState({...})` ([[wiki/concepts/desestruturacao-javascript]]).
4. **Troca:** `this.state` → `personsState`; o handler vira uma função dentro da função (`const switchNameHandler = () => {...}`), chamada sem `this`; `this.setState` → `setPersonsState`.
5. **A diferença:** o setter **substitui**, não mescla. O `otherState` some depois do clique ([[wiki/concepts/setstate]]). Solução manual: copiar `otherState: personsState.otherState`.
6. **Solução elegante:** vários `useState`, um por fatia (`const [otherState, setOtherState] = useState('some other value')`). O valor pode ser string, número, array, booleano.
7. Os anexos trazem a versão com hook e o "rollback" para classes, com o qual o curso continua.

**Cartão de useState (PDF):** "State em componentes funcionais"; `const [someState, setSomeState] = useState('anything')`, `setSomeState('new state')`; "substitui o state antigo (SEM mescla automática)!"; "disponível em versões do React >16.8".

## Key Claims

- "useState retorna um array com exatamente dois elementos, e sempre dois elementos, isso é importante."
- "Sua função [...] não mescla o que quer que você passe para ela com o state antigo; em vez disso, ela substitui o state antigo por isso."
- "A forma mais elegante é, na verdade, não mesclar seus states manualmente, mas em vez disso usar useState várias vezes."
- "Você pode ter uma definição de função dentro de uma função. Parece estranho [...] mas, para React Hooks, você usa isso."
- "Esta nova forma, usando esses React Hooks, é totalmente opcional, e nem é certo se esta vai ser a forma principal de criar componentes no futuro."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/useState]]
- [[wiki/concepts/setstate]]
- [[wiki/concepts/custom-hooks]]
- [[wiki/concepts/desestruturacao-javascript]]
- [[wiki/concepts/componente-de-classe-react]]

## Precisões e tensões com a wiki

- **A aposta errou.** Hooks viraram a forma principal: a documentação atual (react.dev, 2023) ensina só funções e Hooks, e código novo com classes é raro ([[wiki/concepts/componente-de-classe-react]]). `[skill: tech-mentor-frontend]` Confiança alta.
- **Faltam as regras dos Hooks.** Chamar só no topo do componente (nunca em `if`/loop) e só em componentes ou outros hooks; o React identifica cada `useState` pela ordem de chamada `[external]` (https://react.dev/reference/rules/rules-of-hooks). Confiança alta.
- **`setPersonsState({ persons: [...] })` com valor fixo** funciona aqui, mas quando o novo depende do anterior a forma é `setX(prev => ...)` ([[wiki/concepts/useState]]). Confiança alta.
- **`const app` minúsculo** quebra o lint de Hooks atual (`eslint-plugin-react-hooks` só reconhece componente com nome maiúsculo) `[external]`. Confiança média-alta.
- **"Funções dentro de funções parecem estranhas"**: é o fechamento (closure) que dá ao handler acesso ao state; o custo de recriá-las a cada render é o que `useCallback` (e o [[wiki/concepts/react-compiler]]) trata.
- **Concorda com a wiki:** substituir em vez de mesclar e "espalhar o anterior" já estão em [[wiki/concepts/useState]].

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-17-componentes-stateless-vs-stateful]]
