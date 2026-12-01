---
type: concept
title: "Classe de caracteres (regex)"
aliases: ["character class", "classe de caracteres", "lista (regex)", "conjunto de caracteres regex", "intervalo regex", "\\w", "\\d", "[a-z]"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 8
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

## No JavaScript Ninja, semana 18, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-continuacao-de-regex]], a aula soma à tabela `\s` (47 matches no texto, também tabulação e quebra de linha), `\n`, `\t` e o ponto, que "significa qualquer caractere exceto quebra de linha" e por isso "pega novamente espaço em branco". `[external]` O ponto exclui também `\r`, U+2028 e U+2029, e com `s` casa tudo; `\s` em JS inclui NBSP (U+00A0) e U+FEFF, mais do que o `[\t\n\r\f\v ]` da skill (verificado no Node 22).

## No JavaScript Ninja, semana 18, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-negacao]], a lista negada `[^abc]` casa "qualquer coisa que não seja nem a, nem b e nem c", com o circunflexo "dentro da lista"; a maiúscula nega os atalhos (`\W`, `\D`, `\S`); e `[\S\s]` pega tudo. `[external]` A lista negada casa `\n` (o ponto não); `[a^]` tem `^` literal; `[^aeiou]` pega `Á` e `é`; `\W` pega `é` e `\D` pega `٣`, porque `\w` e `\d` são ASCII; `[\s\S]`, `[\w\W]`, `[^]` e `.` com `s` são equivalentes (verificado no Node 22).

## No JavaScript Ninja, semana 18, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-repetidores]], o `+` vai dentro da lista do e-mail sem escape: "dentro [...] da lista, os caracteres especiais [...] são ignorados". `[external]` Vale para `+ . * ? ( ) /`; continuam especiais `\`, `]`, `^` no início e `-` no meio (verificado: `/[+]/` e `/[/]/`).

## No JavaScript Ninja, semana 19, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-outros-simbolos-regex]], o circunflexo "precisa estar dentro de uma lista para fazer a negação"; fora dela é [[wiki/concepts/ancora-regex|âncora]] de início de string. A lista negada `[^<]*` aparece como saída para a captura gulosa. A flag `i` equivale a uma lista com as duas caixas (`[tT]`).

## No JavaScript Ninja, semana 19, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]], `\D` vira separador: `'123.456.789-00'.split(/\D/)` quebra "onde não é número" e some com o ponto e o traço (verificado no Node 22).

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], `new RegExp('\d')` "vai casar simplesmente com o d": a string engole a barra e a classe vira letra. É preciso `'\\d'` ([[wiki/concepts/sequencia-de-escape]]). `[external]` `/\d/.test('Fernando')` é `false`; o `true` da aula vinha de uma variável com números.

## Key sources

- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: \w, \d, colchetes, intervalos com traço, alternância e grupos
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: [a-g], [A-z] e o traço na classe
- [[wiki/sources/javascript-ninja-continuacao-de-regex]]: JavaScript Ninja, semana 18, vídeo 01: \s, \n, \t e o ponto
- [[wiki/sources/javascript-ninja-regex-negacao]]: JavaScript Ninja, semana 18, vídeo 02: [^abc], \W, \D, \S e [\s\S]
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: metacaracteres literais dentro da lista
- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: JavaScript Ninja, semana 19, vídeo 01: ^ dentro × fora da lista; [^<]* contra o guloso
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: JavaScript Ninja, semana 19, vídeo 02: \D como separador no split
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: \d no construtor precisa de barra dupla
