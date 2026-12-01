---
type: concept
title: "Operador delete (JavaScript)"
aliases: ["delete", "operador delete", "delete operator", "delete obj.prop"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 1
tags: [javascript, delete, objetos, propriedades, operadores-unarios, modo-estrito]
skill: lang-dynamic
status: stub
---

# Operador delete (JavaScript)

Operador unário que remove uma **propriedade** de um objeto e devolve `true` se ela não existe mais depois da operação. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/delete

```js
var obj = { prop1: 1, prop2: 2 };
delete obj.prop1;   // true; obj é { prop2: 2 }
delete obj.naoTem;  // true (não existia)
```

## O que ele não faz

| Alvo | Modo normal | Modo estrito |
|---|---|---|
| Propriedade própria configurável | remove, `true` | remove, `true` |
| Variável `var`/`let`/`const`, função, parâmetro (`delete x`) | `false`, nada muda | `SyntaxError` (o script não roda) |
| Propriedade não configurável (`Object.prototype`, `[].length`) | `false` | `TypeError` |
| Global implícita (criada sem `var`) | remove, `true` | não existe: a criação já é erro |
| Propriedade herdada | `true`, mas o protótipo fica intacto | idem |

- **Não apaga objetos nem libera memória.** Remove a ligação nome→valor; o objeto só é coletado quando nada mais o referencia ([[wiki/concepts/gerenciamento-de-memoria]]).
- **Em array, deixa buraco:** `delete arr[1]` mantém o `length` e cria um índice vazio; para remover de fato, `splice` ([[wiki/concepts/metodos-de-array-javascript]]).
- **Desempenho:** apagar propriedades muda o formato interno do objeto no V8 e pode desotimizar; para "limpar" um valor, atribuir `undefined` ou criar um objeto novo sem a chave (`const { a, ...resto } = obj`) costuma ser melhor. `[external]`

Verificado no Node 22.23 (script clássico): todas as linhas da tabela, o buraco no array (`length` 3, `1 in a` falso) e a herdada (`delete c.x` dá `true` e `c.x` continua 1) ([[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]).

## No JavaScript Ninja, semana 12, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], `delete` aparece como prova de que objetos são mutáveis: apagar `prop1` e recriar ([[wiki/concepts/objetos-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]], "ele serve para deletar propriedades de objetos, e não deleta variáveis, e ele não deleta objetos, e não deleta valor". `delete myVar` e `delete obj` devolvem `false` no modo normal e dão erro no [[wiki/concepts/modo-estrito-javascript|estrito]]. `[external]` Os dois são o mesmo caso (nome de variável), e o erro é `SyntaxError`, em tempo de análise.

## Key sources

- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: JavaScript Ninja, semana 12, vídeo 01: delete e recriar como prova de mutabilidade
- [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]: JavaScript Ninja, semana 16, vídeo 03: delete só apaga propriedade; variável dá false ou SyntaxError
