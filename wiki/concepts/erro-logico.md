---
type: concept
title: "Erro lógico"
aliases: ["erros lógicos", "logical error", "bug lógico", "bug silencioso", "erro semântico"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 3
tags: [debugging, erro-logico, javascript, bug]
skill: tech-mentor-frontend
status: stub
---

# Erro lógico

Código que roda sem lançar nada e produz o resultado errado. Ao contrário da mensagem de erro, que diz o quê e onde, o erro lógico só aparece como comportamento estranho, e por isso é "ainda mais difícil de identificar". Em JavaScript, o caso típico é ler uma propriedade que não existe: o resultado é `undefined`, que pode ser comparado e passado adiante sem exceção ([[wiki/concepts/null-e-undefined]]).

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

- Aula 01: "pior que isso, erros lógicos" ([[wiki/sources/react-the-complete-guide-modulo-06-01-introducao]]).
- Aula 03: `p.userId === id` no `findIndex` nunca casa, o nome não atualiza e o [[wiki/concepts/two-way-binding]] quebra sem aviso. A saída é percorrer o código com [[wiki/concepts/breakpoint-de-depuracao|breakpoints]] e [[wiki/concepts/source-map|source maps]] no [[wiki/entities/chrome-devtools]] ([[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]).
- Aula 06: recapitulação ([[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]).

## Como reduzir `[skill: tech-mentor-frontend]`

- **Tipos:** TypeScript recusa `p.userId` se `Person` não tem o campo; boa parte dos erros lógicos de nome vira erro de compilação.
- **Testes:** um teste que digita no input e confere o nome pega a regressão antes do usuário.
- `[external]` Converter erro lógico em erro explícito (validar entradas, `findIndex` que devolve `-1` tratado) segue a linha de [[wiki/concepts/definir-erros-para-fora-da-existencia]] ao contrário: aqui o silêncio é o problema.

## Relacionados

- [[wiki/concepts/debugging]], [[wiki/concepts/reprodutibilidade-de-bugs]]

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-06-01-introducao]]
- [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]
- [[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]
