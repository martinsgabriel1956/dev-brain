---
type: concept
title: "setState (componentes de classe)"
aliases: ["this.setState", "setState", "mescla de state"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 5
tags: [react, state, componente-de-classe, imutabilidade, re-render]
skill: tech-mentor-frontend
status: draft
---

# setState (componentes de classe)

Método herdado de `React.Component` que atualiza o `this.state` de um [[wiki/concepts/componente-de-classe-react|componente de classe]] e agenda um re-render. É o único jeito de o React saber que o state mudou: atribuir direto (`this.state.x = ...`) muda o objeto, mas não re-renderiza.

## Comportamento

- **Mescla rasa:** `this.setState({ persons })` troca só `persons` e preserva as outras chaves do state. A mescla é de um nível: objetos aninhados são substituídos inteiros.
- **Assíncrono e agrupado:** várias chamadas no mesmo evento viram um render só; `this.state` lido logo depois ainda é o antigo.
- **Forma função** quando o novo valor depende do anterior: `this.setState(prev => ({ count: prev.count + 1 }))`.
- **Segundo argumento:** callback chamado depois da atualização.

## setState × setter do useState

| | `this.setState` | setter do [[wiki/concepts/useState]] |
|---|---|---|
| Onde | componente de classe | componente funcional |
| State | um objeto `this.state` | uma fatia por `useState` |
| Atualização | **mescla** (rasa) com o state | **substitui** o valor |
| Forma função | `prev => ({...})` | `prev => novo` |

A diferença de mescla × substituição é o ponto central da aula de Hooks do Max: um `otherState` some quando o setter recebe só `persons` ([[wiki/sources/react-the-complete-guide-modulo-03-16-hook-usestate]]). A solução idiomática é um `useState` por fatia, não um objeto grande.

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

- Aula 13: o cartão de state mostra `this.setState({submitted: true})`, que "muta o state" (impreciso) e "é mesclado com o state original" ([[wiki/sources/react-the-complete-guide-modulo-03-13-entendendo-e-usando-state]]).
- Aula 15: mutar `this.state.persons[0].name` não atualiza a tela; `setState` mescla e preserva `otherState` ([[wiki/sources/react-the-complete-guide-modulo-03-15-manipulando-o-state]]).
- Aula 16: o setter do `useState` substitui ([[wiki/sources/react-the-complete-guide-modulo-03-16-hook-usestate]]).
- Aulas 19 e 22: `setState` com `event.target.value` no handler de `onChange` ([[wiki/sources/react-the-complete-guide-modulo-03-19-adicionando-two-way-binding]], [[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]).

## Relacionado

[[wiki/concepts/imutabilidade]], [[wiki/concepts/reconciliacao]], [[wiki/concepts/shallow-compare]], [[wiki/concepts/estado]].

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-03-13-entendendo-e-usando-state]]
- [[wiki/sources/react-the-complete-guide-modulo-03-15-manipulando-o-state]]
- [[wiki/sources/react-the-complete-guide-modulo-03-16-hook-usestate]]
- [[wiki/sources/react-the-complete-guide-modulo-03-19-adicionando-two-way-binding]]
- [[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]
