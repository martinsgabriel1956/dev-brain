---
type: concept
title: "Métodos de String (JavaScript)"
aliases: ["métodos de string", "String.prototype", "objeto String", "charAt", "indexOf de string", "replace", "replaceAll", "split", "slice de string", "concat de string"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 10
tags: [javascript, string, metodos-de-string, imutabilidade, string-prototype]
skill: lang-dynamic
status: stub
---

# Métodos de String (JavaScript)

Métodos de `String.prototype`, disponíveis em qualquer string literal porque o motor embrulha o primitivo num objeto `String` na hora da chamada ([[wiki/concepts/wrapper-objects-javascript]]). **Nenhum modifica a string**: strings são primitivos imutáveis, e todo método devolve um valor novo ([[wiki/concepts/imutabilidade]]). `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String

Exemplos com `s = 'Fernando'`, verificados no Node 22.23:

| Método | Exemplo | Resultado | Observação |
|---|---|---|---|
| `length` (propriedade) | `s.length` | `8` | conta unidades UTF-16: `'😀'.length` é 2 ([[wiki/concepts/unicode]]) |
| `charAt(i)` / `s[i]` | `s.charAt(0)`, `s[0]` | `'F'` | fora do limite: `''` × `undefined` |
| `concat(...)` | `s.concat(' Daciuk')` | `'Fernando Daciuk'` | converte para string; `+` e template literal fazem o mesmo |
| `indexOf(trecho, início?)` | `s.indexOf('n')`, `s.indexOf('n', 4)` | `3`, `5` | -1 se não acha; diferencia maiúsculas |
| `lastIndexOf(trecho)` | `s.lastIndexOf('n')` | `5` | busca do fim para o começo |
| `includes`, `startsWith`, `endsWith` (ES2015) | `s.includes('nan')` | `true` | preferíveis a `indexOf(...) !== -1` |
| `replace(padrão, novo)` | `s.replace('n', 'z')` | `'Ferzando'` | só a primeira com string; `$&` e `$1` são especiais |
| `replaceAll` (ES2021) | `s.replaceAll('n', 'z')` | `'Ferzazdo'` | ou `replace(/n/g, 'z')` ([[wiki/concepts/regex-expressao-regular]]) |
| `slice(início, fim?)` | `s.slice(3)`, `s.slice(3, 6)`, `s.slice(-3)` | `'nando'`, `'nan'`, `'ndo'` | fim exclusivo; negativo conta do fim |
| `substring(a, b)` | `s.substring(6, 3)` | `'nan'` | troca os argumentos se `a > b`; sem negativos |
| `split(sep?, limite?)` | `s.split('n')`, `s.split('')` | `['Fer','a','do']`, letras | sem argumento: `['Fernando']`; o separador some |
| `toUpperCase`, `toLowerCase`, `trim`, `padStart`, `repeat`, `at` | `s.at(-1)` | `'o'` | `at` (ES2022) aceita índice negativo |

## Relação com arrays

Vários nomes repetem os de array (`length`, `concat`, `indexOf`, `slice`, índice com colchetes), o que faz a string parecer "meio que um array". Ela é *array-like* só para leitura: não tem `map`/`push`, e escrever num índice não faz nada (`TypeError` no modo estrito). `split` vai de string para array e `join` volta ([[wiki/concepts/metodos-de-array-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], com `'Fernando'`: `length` "exatamente como o Array", `charAt`, `concat`, `indexOf`/`lastIndexOf`, `replace` (troca "só o primeiro"), `slice` e `split`. A técnica para substituir todas as ocorrências é `split('n').join('z')`. `[external]` Hoje `replaceAll` faz isso direto, e a imutabilidade vale para todos os métodos, não só para `concat`.

## No JavaScript Ninja, semana 16, vídeo 05 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string-parte-2]], `substring` ("se eu inverter os números [...] ele simplesmente faz essa inversão"), `toLowerCase`/`toUpperCase` e a primeira letra maiúscula com `fer[0].toUpperCase() + fer.slice(1)`, apresentada como exemplo de métodos encadeados ([[wiki/concepts/encadeamento-de-metodos]]). `[external]` A inversão não é a única diferença para o `slice`: `substring` trata negativos como 0 (`substring(-3)` dá a string inteira, verificado).

## No JavaScript Ninja, semana 17, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-1]], entra o `match`: "tenta fazer o match do nosso texto com uma expressão regular". `texto.match(/m/)` traz o primeiro, `texto.match(/m/g)`, todos ([[wiki/concepts/regex-expressao-regular]]). `[external]` Sem resultado devolve `null`, então `(texto.match(re) || []).length` para contar; sem `g`, o array traz `index`, `input` e `groups`; com string no argumento, ela vira regex (`'a.b'.match('.')` casa o `'a'`). Para todas as posições, `matchAll` (ES2020). Verificado no Node 22.

## No JavaScript Ninja, semana 17, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-2]], `match` com número (`texto.match(1935)`), com regex de dígitos (`/\d/`, `/\d\d/g`) e sem resultado: "ele vai retornar null". `[external]` O argumento que não é regex passa por `new RegExp`; com `g` os pares não se sobrepõem (`'1835'.match(/\d\d/g)` dá `['18', '35']`, verificado no Node 22).

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], `replace` com regex: `/d/` troca só o primeiro como a string, `/d/g` troca todos; o segundo argumento aceita `$1`, `$2`, `$&` ou uma função que recebe match e capturas ([[wiki/concepts/grupo-de-captura-regex]]). `[external]` `replaceAll` (ES2021) com regex exige `g`, senão `TypeError` (verificado no Node 22).

## `substring` e o cap. 10 de Ousterhout

[[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] (10.5) critica o `substring` do Java, que lança exceção para índices fora do limite, e propõe: "retorna os caracteres da *string* (se houver) com índice maior ou igual a `beginIndex` e menor que `endIndex`". O `substring` do JavaScript também não lança (ajusta negativos para 0 e o fim para o tamanho), mas troca os argumentos quando `a > b`, onde a proposta devolveria vazio. O `slice` devolve vazio nesse caso, mas conta negativos a partir do fim. Nenhum dos dois implementa exatamente a semântica proposta. Leitura da wiki. Ver [[wiki/concepts/definir-erros-para-fora-da-existencia]].

## No JavaScript Ninja, semana 18, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-repetidores]], `replace` com `g` e uma função é usado só para percorrer os matches (chave e valor da query string). `[external]` Como a função não retorna nada, o resultado do `replace` é `'undefinedundefinedundefined'`; para iterar, `matchAll` (ES2020) é o método certo: `[...q.matchAll(/[?&](\w+)=(\w+)/g)]` (verificado no Node 22).

## No JavaScript Ninja, semana 19, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-outros-simbolos-regex]], o `$1`/`$2` do `replace` ganha o par dentro da própria regex, `\1`/`\2` ("a gente viu lá no JavaScript que você consegue utilizar o cifrão no replace"). O `match` sem `g` mostra as capturas, e com `(?:)` elas somem do array.

## No JavaScript Ninja, semana 19, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]], os quatro métodos de string que aceitam regex: `match` (array ou `null`), `replace` (texto fixo ou função com as capturas), `split` (`split(/\D/)` quebra o CPF onde não é dígito) e o novo `search` ("como funciona o indexOf", mas com regex, devolvendo o índice ou `-1` e ignorando `g`). `[external]` `search('.')` converte a string em regex e dá `0`; `match` sem `g` traz o primeiro match com capturas; `split` com grupo inclui o separador; `replaceAll` com regex exige `g` (verificado no Node 22).

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], a fronteira: `match`, `replace`, `split` e `search` são da string; `test` e `exec` são da regex, e `'Fernando'.test(...)` dá `TypeError` ("o test não é uma função"). `[external]` `matchAll` é a versão de string do laço de `exec` com `g`.

## Key sources

- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: length, charAt, concat, indexOf, lastIndexOf, replace, slice, split; split + join para substituir todas
- [[wiki/sources/javascript-ninja-objeto-string-parte-2]]: JavaScript Ninja, semana 16, vídeo 05: substring, toLowerCase, toUpperCase, primeira maiúscula
- [[wiki/sources/javascript-ninja-regex-parte-1]]: JavaScript Ninja, semana 17, vídeo 01: match com e sem g; null sem resultado
- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: match com número; null sem match
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: replace com regex, g, $1 e função
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — 10.5: `substring` do Java criticado; o do JavaScript não lança mas troca os argumentos
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: replace com função como laço; matchAll
- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: JavaScript Ninja, semana 19, vídeo 01: $1 no replace × \1 na regex
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: JavaScript Ninja, semana 19, vídeo 02: match, replace, split e search com regex
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: test e exec são da regex, não da string
