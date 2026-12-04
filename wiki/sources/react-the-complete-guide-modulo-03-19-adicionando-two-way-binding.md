---
type: source
title: "Adicionando two-way binding (React: The Complete Guide, módulo 03, aula 19)"
aliases: ["Max React módulo 03 aula 19", "base-syntax-18-adding-two-way-binding", "nameChangedHandler", "onChange e value"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, two-way-binding, onchange, componente-controlado, input, eventos, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-19-adicionando-two-way-binding.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Adicionando two-way binding (React: The Complete Guide, módulo 03, aula 19)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) põe um `<input type="text" />` em cada `Person`:

1. **`onChange`** dispara a cada mudança do valor.
2. **`nameChangedHandler = (event) => this.setState({ persons: [..., { name: event.target.value, age: 29 }, ...] })`**: sempre muda o Manu, qualquer que seja o input (a correção vem com listas). `event.target` é o input; `.value`, o texto digitado.
3. **Passado só ao Manu:** `changed={this.nameChangedHandler}`; no `Person`, `onChange={props.changed}`, sem parênteses. O React entrega o objeto de evento sozinho. O nome muda a cada tecla.
4. **O outro sentido:** `value={props.name}`, para o input começar com o nome atual. Com os dois, há [[wiki/concepts/two-way-binding|two-way binding]]: o state desce como prop para o `value`, a digitação sobe pelo `onChange` e atualiza o state.
5. **O aviso:** `value` sem `onChange` trava o input (o valor é reescrito a cada render); ele demonstra removendo o `onChange`. Com o `onChange` de volta, o aviso continua, e ele o chama de "alarme falso", provavelmente por causa dos outros inputs, que não recebem handler.

## Key Claims

- "onChange vai ser disparado sempre que o valor neste input mudar."
- "O target deveria ser o input em que digitamos, então ele de fato também deveria ter uma propriedade value, que é o valor que o usuário digitou."
- "Se você fornece uma prop value sem um handler onChange aqui, você na verdade encontra problemas [...] você travaria seu input."
- "Simplesmente um alarme falso."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/chrome-devtools]].

## Concepts

- [[wiki/concepts/two-way-binding]] (criado neste ingest)
- [[wiki/concepts/componente-controlado]]
- [[wiki/concepts/eventos-de-formulario-e-teclado]]
- [[wiki/concepts/setstate]]
- [[wiki/concepts/levantamento-de-estado]]

## Precisões e tensões com a wiki

- **Não é alarme falso.** O aviso é real e vem dos inputs de Max e Stephanie, que recebem `value` mas `props.changed` é `undefined`: são inputs travados, exatamente o caso descrito. O próprio Max chega perto disso no fim ("é provavelmente por isso que ele está reclamando"). A correção seria passar `onChange`, usar `defaultValue` ou `readOnly`. Confiança alta.
- **O `onChange` do React não é o `change` do DOM.** No DOM, `change` dispara ao perder o foco; o `onChange` do React dispara a cada tecla, como o evento `input` ([[wiki/concepts/eventos-de-formulario-e-teclado]]). É por isso que o nome atualiza a cada tecla. Confiança alta.
- **O nome certo é "componente controlado".** O React chama isso de *controlled component*; "two-way binding" é termo do Angular/Vue (`v-model`), onde a ligação é automática. No React o fluxo continua de mão única, com o handler fechando o ciclo explicitamente ([[wiki/concepts/two-way-binding]], [[wiki/concepts/componente-controlado]]). `[skill: tech-mentor-frontend]` Confiança alta.
- **Para formulários reais**, a skill recomenda React Hook Form (inputs não controlados com registro), porque o controlado re-renderiza a cada tecla `[skill: tech-mentor-frontend]` (`react-core.md`, Controlled vs Uncontrolled).

## Open Questions

- "Não consigo digitar porque sou incapaz de tratar minhas mudanças": a fala diz o contrário do que a tela mostra (ele consegue digitar no input do Manu). Provável "can"/"can't" trocado na legenda; traduzido literal.
- **Ordem:** VTT `18`, aula 19 nesta wiki.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-20-estilizando-com-folhas-de-estilo]]
