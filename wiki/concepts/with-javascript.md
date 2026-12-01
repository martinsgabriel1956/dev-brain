---
type: concept
title: "with (JavaScript)"
aliases: ["with", "instrução with", "with statement", "with JavaScript"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 2
tags: [javascript, with, escopo, modo-estrito, deprecated, pitfalls]
skill: lang-dynamic
status: stub
---

# with (JavaScript)

Instrução que coloca um objeto na frente da cadeia de escopo de um bloco: dentro dele, um nome solto é procurado primeiro como propriedade do objeto, depois nas variáveis de fora. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/with

```js
var obj = { prop1: { prop2: { prop3: { prop31: 31, prop32: 32 } } } };
with (obj.prop1.prop2.prop3) {
  console.log(prop31, prop32); // 31 32
}
```

## Por que é proibido no modo estrito

- **Ambiguidade:** `x` dentro do `with` pode ser `obj.x` ou a variável `x` de fora, dependendo de o objeto ter a propriedade *naquele momento*. Verificado no Node 22: `with ({}) { x }` lê a variável de fora; `with ({ x: "dentro" }) { x }` lê a propriedade.
- **Criação no lugar errado:** atribuir a um nome que o objeto não tem não cria propriedade. `var y = 1` dentro de `with ({})` cria `y` fora (verificado).
- **Desempenho:** como os nomes só se resolvem em execução, o motor não otimiza o bloco.
- **Compatibilidade:** novas propriedades em protótipos quebram código com `with` (o caso de `Array.prototype.values` levou ao `Symbol.unscopables` no ES2015).

No [[wiki/concepts/modo-estrito-javascript|modo estrito]] (e portanto em módulos ES e classes), `with` é `SyntaxError: Strict mode code may not include a with statement`.

## Substitutos

- Guardar o caminho numa variável: `var p = obj.prop1.prop2.prop3; p.prop31`.
- Desestruturação: `const { prop31, prop32 } = obj.prop1.prop2.prop3` ([[wiki/concepts/desestruturacao-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], o `with` "serve pra [...] diminuir o tamanho de um objeto": com `obj.prop1.prop2.prop3` no `with`, `prop31`, `prop32` e `prop33` são lidos sem repetir o caminho. O problema: "esses caras aqui dentro [...] podem se confundir com variáveis fora do escopo", e por isso o modo estrito o proíbe com `SyntaxError`. A aula não mostra a ambiguidade acontecendo nem dá substituto ([[wiki/concepts/escopo-javascript]]).

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], o `with` volta: serve "para diminuir a quantidade de vezes [que] a gente vai chamar um objeto", mas "tem alguns problemas, alguns efeitos colaterais" e "está sendo removido do JavaScript", funcionando só "por questão de retrocompatibilidade". `[external]` Não está sendo removido: continua na especificação, é `SyntaxError` no modo estrito (módulos e classes incluídos) e segue funcionando em script clássico, porque tirá-lo quebraria sites antigos. A conclusão (não usar) está certa; a previsão de que "em breve" nenhum navegador o aceita, não.

## Key sources

- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: with encurta caminho de objeto; confunde escopo; SyntaxError no modo estrito
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: with "está sendo removido" (não está; é proibido só no estrito)
