---
type: concept
title: "Inserção automática de ponto e vírgula (ASI)"
aliases: ["ASI", "automatic semicolon insertion", "ponto e vírgula opcional", "semicolon-less", "sem ponto e vírgula", "no-semicolon style"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 2
tags: [javascript, sintaxe, asi, ponto-e-virgula, estilo-de-codigo, pitfalls]
skill: lang-dynamic
status: stub
---

# Inserção automática de ponto e vírgula (ASI)

Regra da especificação ECMAScript: quando o parser encontra um token que não pode continuar a instrução e há uma quebra de linha antes dele, insere um `;` ali. Por isso o ponto e vírgula é opcional na maioria dos casos `[external]`.

## Onde quebra

- **Linha que começa com `(`, `[`, crase, `+`, `-` ou `/`:** a ASI não insere, porque a linha anterior pode continuar. `var b = a` seguido de `(function(){ ... })()` vira `a(function...)` e lança `TypeError` (conferido no Node 22 em 2026-12-04).
- **Produções restritas:** depois de `return`, `throw`, `break`, `continue` e antes de `++`/`--` pós-fixos, a quebra de linha conta como fim. `return` seguido de quebra de linha e o valor na linha de baixo devolve `undefined` (conferido).

Quem escreve sem `;` põe um `;` no começo das linhas perigosas: `;(function(){ ... })()`, o hábito do JavaScript Ninja.

## No JavaScript Ninja

Em [[wiki/sources/javascript-ninja-funcoes]] (aula 04), o `;` vai "sempre". Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]] (aula bônus), [[wiki/entities/fernando-daciuk|Fernando Daciuk]] explica que não é obrigatório: basta não começar linha com `(` ou `[`. Cobrou `;` "o curso inteiro" por didática, e para depois libera: o [[wiki/entities/standard-js|Standard JS]] dispensa, o semistandard exige. A aula não cita a armadilha do `return`.

## Related

- [[wiki/concepts/pitfalls-de-linguagem]]: os casos de ASI nas aulas anteriores.
- [[wiki/concepts/estrutura-lexica-javascript]]: quebra de linha conta para a ASI.
- [[wiki/concepts/linter]]: a regra `semi` do ESLint decide o estilo do projeto.

## Key sources

- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: ASI, linhas com `(`/`[` e `;` defensivo
- [[wiki/sources/javascript-ninja-funcoes]]: JavaScript Ninja, aula 04: ponto e vírgula "sempre"
