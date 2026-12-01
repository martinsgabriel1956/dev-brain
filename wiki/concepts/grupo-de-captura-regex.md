---
type: concept
title: "Grupo de captura (regex)"
aliases: ["capture group", "grupo de captura", "$1", "backreference", "replace com função", "grupo nomeado"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 6
tags: [regex, grupo-de-captura, replace, javascript, cs-fundamentals]
skill: cs-fundamentals
status: stub
---

# Grupo de captura (regex)

Trecho de uma [[wiki/concepts/regex-expressao-regular|regex]] entre parênteses. Ele faz duas coisas: limita o alcance de `|` e quantificadores, e **guarda** o texto que casou para usar depois. [skill: cs-fundamentals] `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Groups_and_backreferences

| Sintaxe | O que faz |
|---|---|
| `(abc)` | grupo de captura, numerado da esquerda para a direita |
| `(?:abc)` | só agrupa, não captura |
| `(?<ano>\d{4})` | grupo nomeado (ES2018) |
| `\1` na própria regex | backreference: o mesmo texto de novo (`/\b(\w+)\s+\1\b/` acha palavra repetida) |

## Onde a captura aparece em JavaScript

- **`match` sem `g` / `exec`:** array com o match e as capturas, mais `index`, `input` e `groups`. Com `g`, o `match` devolve só os matches inteiros; `matchAll` devolve cada um com as capturas.
- **`replace` com string:** `$1`, `$2`, ... (capturas), `$&` (match inteiro), `` $` ``/`$'` (antes/depois), `$<nome>`, `$$` (cifrão).
- **`replace` com função:** a função recebe `(match, p1, p2, ..., posição, stringInteira, groups?)`, uma chamada por match, e o retorno vira a substituição.

```js
'15/03/2024'.replace(/(\d{2})\/(\d{2})\/(\d{4})/, '$3-$2-$1'); // '2024-03-15'
'fernando'.replace(/(\w)(\w)/g, (m, a, b) => a.toUpperCase() + b.toLowerCase()); // 'FeRnAnDo'
'Conde'.replace(/(d)/g, '$1'.toUpperCase()); // 'Conde': '$1' é padrão, não variável
```

Verificado no Node 22.23 (as duas últimas linhas).

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], o agrupamento da aula anterior vira "grupo de captura": `$1` é "a primeira captura", `$2` a segunda, e o "cifrão e comercial" é tudo. `'$1'.toUpperCase()` "não funciona" porque `$1` "não é uma variável"; a saída é passar uma função ao `replace`, cujos argumentos aparecem com `console.log(arguments)` ([[wiki/concepts/arguments-javascript]]). `[external]` A função recebe também a posição e a string inteira, e `$&` é o match inteiro, não "as capturas juntas".

## No JavaScript Ninja, semana 18, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-continuacao-de-regex]], a revisão lembra que os parênteses "consegue[m] agrupar itens e também [...] fazer captura de trechos específicos"; "mais para frente" o curso volta ao tema.

## No JavaScript Ninja, semana 18, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-repetidores]], o grupo serve para tornar um trecho inteiro opcional (`(\.\w+)?` para o `.br`) e para extrair chave e valor de cada par da query string: `[?&](\w+)=(\w+)` com `g` e função no `replace`. O painel "Match Information" do [[wiki/entities/regex101]] mostra os grupos de cada match. `[external]` `matchAll` dá o mesmo sem usar o `replace` como laço.

## No JavaScript Ninja, semana 19, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-outros-simbolos-regex]], o grupo "faz agrupamento e captura ao mesmo tempo"; para só agrupar, "o sinal de interrogação e dois pontos" no início: `ju(?:n|l)ho` casa junho e julho sem capturar. A referência "dentro de regex" é "utilizando o barra": `<(\w+)>.*<\/\1>` exige que a tag feche com o mesmo nome que abriu, como `$1` no `replace`. `[external]` `\2` sem segundo grupo não é "só não casa": sem `u` vira escape octal (U+0002), com `u` é `SyntaxError`; `\k<nome>` é a versão nomeada (verificado no Node 22).

## No JavaScript Ninja, semana 19, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]], a função do `replace` recebe "as capturas que vão ser feitas na tua regex". `[external]` No `match` sem `g` as capturas vêm no array (`'Fernando'.match(/(n)(d)/)` dá `['nd','n','d']`); com `g` somem. No `split`, um grupo faz o separador entrar no resultado (`'a1b2'.split(/(\d)/)`, verificado).

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], o `exec` devolve um array por chamada (match, capturas, `index`), e com `g` avança pelo texto. `[external]` `matchAll` dá os mesmos arrays de uma vez, sem expor `lastIndex`.

## Key sources

- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: $1, $2, $&, replace com função
- [[wiki/sources/javascript-ninja-continuacao-de-regex]]: JavaScript Ninja, semana 18, vídeo 01: revisão de grupo e captura
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: grupo opcional; chave e valor da query string
- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: JavaScript Ninja, semana 19, vídeo 01: (?:) e backreference \1/\2
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: JavaScript Ninja, semana 19, vídeo 02: capturas no replace, no match e no split
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: exec devolve match e capturas por chamada
