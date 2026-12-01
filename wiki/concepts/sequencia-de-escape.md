---
type: concept
title: "Sequência de escape"
aliases: ["escape", "escape sequence", "barra invertida", "escape duplo", "\\n", "\\t", "aspas escapadas", "String.raw"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 1
tags: [javascript, string, regex, escape, estrutura-lexica, cs-fundamentals]
skill: cs-fundamentals
status: stub
---

# Sequência de escape

A barra invertida `\` muda o sentido do caractere seguinte: tira o poder de um caractere especial (`\.`, `\'`) ou dá poder a um comum (`\n`, `\d`). JavaScript tem **duas camadas** que usam a mesma barra: a [[wiki/concepts/string]] e a [[wiki/concepts/regex-expressao-regular|regex]]. [skill: cs-fundamentals] `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String#escape_sequences

| Na string | Vira | Na regex | Casa |
|---|---|---|---|
| `'\n'`, `'\t'` | quebra de linha, tab | `\n`, `\t` | quebra de linha, tab |
| `'\''`, `'\"'` | aspa literal | `\.`, `\*`, `\/` | o caractere literal |
| `'\\'` | uma barra | `\\` | uma barra |
| `'\d'`, `'\s'` | `'d'`, `'s'` (barra descartada) | `\d`, `\s` | dígito, espaço em branco |

## Escape duplo

No literal `/\d/`, a regex recebe `\d` direto. Em `new RegExp('\d')`, a **string** é lida primeiro, descarta a barra e entrega `d`: a regex casa a letra. Por isso o construtor precisa de `'\\d'`, e o ponto literal de `'\\.'`. O caso do ponto é o mais traiçoeiro: `new RegExp('\.')` não dá erro, vira `/./` e casa qualquer caractere.

- ``String.raw`\d` `` entrega a barra intacta: ``new RegExp(String.raw`\d`)`` é `/\d/`.
- Texto do usuário num padrão precisa de escape dos metacaracteres: `RegExp.escape` (ES2025, ausente no Node 22) ou `s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')`.
- Com a flag `u`, escape desnecessário na regex é `SyntaxError` (`/\a/u`).

Verificado no Node 22.23.

## Aspas

Aspas iguais às do delimitador fecham a string: `'it's'` é erro de sintaxe. Saídas: `'it\'s'`, aspas do outro tipo por fora (`"it's"`) ou [[wiki/concepts/template-literals|template literal]] (`` `it's "x"` ``), que dispensa os dois escapes.

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], o construtor `RegExp` recebe o padrão "como string", e "dentro de string a gente também consegue escapar": `new RegExp('\d')` "vai casar simplesmente com o d", então são "duas barras invertidas", "o escape de escape". Depois, os escapes da própria string: `\n` quebra linha, `\t` tabula, `\s` "você não consegue utilizar dentro da string", e `\'`/`\"` põem aspas dentro de aspas. `[external]` `'\s' === 's'` (verificado); template literal evita o escape de aspas.

## Key sources

- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: escape duplo no new RegExp; \n, \t e aspas na string
