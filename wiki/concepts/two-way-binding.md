---
type: concept
title: "Two-way binding"
aliases: ["two way binding", "ligação bidirecional", "data binding bidirecional", "v-model"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 4
tags: [frontend, react, formularios, input, data-binding, angular, vue]
skill: tech-mentor-frontend
status: stub
---

# Two-way binding

Ligação em que um dado e um campo de formulário se espelham: mudar o dado atualiza o campo, digitar no campo atualiza o dado. No Angular (`[(ngModel)]`) e no Vue (`v-model`) isso é automático.

**No React não há binding automático.** O fluxo é de mão única (estado → UI), e o "outro sentido" é feito à mão: `value={estado}` mais `onChange={e => setEstado(e.target.value)}`. O React chama isso de **componente controlado** ([[wiki/concepts/componente-controlado]]). Um `value` sem `onChange` trava o input, e o React avisa no console.

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

- Aula 19: `onChange={props.changed}` + `value={props.name}` no input do `Person`; o aviso de `value` sem `onChange` vem dos inputs que não recebem handler ([[wiki/sources/react-the-complete-guide-modulo-03-19-adicionando-two-way-binding]]).
- Aula 22: `value={props.currentName}` + `onChange={props.changed}` no `UserInput`, sem aviso ([[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-03-19-adicionando-two-way-binding]]
- [[wiki/sources/react-the-complete-guide-modulo-03-22-solucao-do-exercicio]]

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Duas formas de quebrar o binding do `Person`: `event.input.value` lança erro ao digitar ([[wiki/sources/react-the-complete-guide-modulo-06-02-entendendo-mensagens-de-erro]]); `p.userId === id` no `findIndex` não lança nada e o nome simplesmente não atualiza, o que Max descreve como "quebrei o two-way binding" ([[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]], [[wiki/concepts/erro-logico]]).

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-02-entendendo-mensagens-de-erro]]
- [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]
