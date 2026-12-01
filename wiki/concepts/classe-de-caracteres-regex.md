---
type: concept
title: "Classe de caracteres (regex)"
aliases: ["character class", "classe de caracteres", "lista (regex)", "conjunto de caracteres regex", "intervalo regex", "\\w", "\\d", "[a-z]"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 2
tags: [regex, classe-de-caracteres, javascript, unicode, cs-fundamentals]
skill: cs-fundamentals
status: stub
---

# Classe de caracteres (regex)

Parte de uma [[wiki/concepts/regex-expressao-regular|regex]] que casa **um único caractere** dentre um conjunto. [skill: cs-fundamentals] `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Character_classes

| Forma | Casa | Observação |
|---|---|---|
| `[abc]` | `a`, `b` ou `c` | ordem e vírgulas não contam; vírgula dentro é caractere |
| `[^abc]` | qualquer um, menos esses | o `^` só nega no início |
| `[a-z]`, `[0-9]` | intervalo por code point | `[a-z]` não inclui `é`; `[A-z]` inclui `_` e `^` |
| `\d` / `\D` | dígito ASCII / não dígito | em JS igual a `[0-9]`, mesmo com `u` |
| `\w` / `\W` | `[A-Za-z0-9_]` / o resto | não pega acentuadas |
| `\s` / `\S` | espaço em branco / o resto | inclui `\t`, `\n` e espaços Unicode |
| `.` | qualquer um, menos quebra de linha | com a flag `s`, inclui quebra |
| `\p{L}` (com `u`) | qualquer letra Unicode | a saída para acentos ([[wiki/concepts/unicode]]) |

## Classe × alternância × grupo

- `[123]` equivale a `1|2|3` quando cada alternativa é um caractere. A classe é mais curta e não tem ordem.
- `|` alterna **sequências**. Em cada posição do texto, as alternativas são tentadas na ordem escrita: `'ab'.match(/a|ab/)` dá `'a'`.
- `( )` limita o alcance do `|` e captura: `/18(75|17)/`. Para só agrupar, `(?:75|17)`.
- O traço é literal no começo ou no fim da classe (`[a-z-]`) ou escapado (`\-`).

Verificado no Node 22.23.

## No JavaScript Ninja, semana 17, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-2]], a "classe de caracteres ou lista" entra entre colchetes: `[bcd]`, `[123]`, "a lista representa um único caractere"; o traço dá "uma sequência de caracteres" (`[0-9]`, `[a-z]`, `[A-Za-z0-9]`), que vem da tabela Unicode. `\w` é chamado de "alfanumérico" e `\d` de dígito. `[external]` `\w` inclui `_` e exclui acentuadas, então o "todas as letras" da aula conta também dígitos e perde `à`, `é`.

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], `[a-g]` dá os mesmos 211 matches que `[abcdefg]`; `[A-z]` "vai estar pegando caracteres que você não quer" (os seis entre Z e a), então `[A-Za-z]`; `[0-9]` e `\d` dão os mesmos 608. O traço dentro da classe forma intervalo, "então eu preciso escapá-lo". `[external]` `[a-z-]` também resolve; e o traço do texto era U+2013, que nenhum dos dois casa.

## Key sources

- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: \w, \d, colchetes, intervalos com traço, alternância e grupos
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: [a-g], [A-z] e o traço na classe
