---
type: concept
title: "Modo estrito em JavaScript ('use strict')"
aliases: ["use strict", "'use strict'", "\"use strict\"", "modo estrito", "strict mode", "diretiva use strict", "sloppy mode", "modo não estrito"]
date_created: 2026-12-01
date_updated: 2026-12-04
source_count: 6
tags: [javascript, modo-estrito, use-strict, es5, escopo, boas-praticas]
skill: lang-dynamic
status: stub
---

# Modo estrito em JavaScript ('use strict')

Variante restrita da linguagem criada no ES5 (2009). Transforma erros silenciosos em exceções, proíbe construções que atrapalham o motor e prepara nomes reservados para versões futuras. O modo normal ganhou o apelido de *sloppy mode*. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode

## Como ativar

- A string `'use strict';` (ou com aspas duplas) como **primeira instrução** de um script ou de uma função. Antes dela só cabem comentários e outras diretivas; depois de qualquer código, vira uma string solta sem efeito.
- Vale para o script inteiro ou para a função onde está (e as funções dentro dela). Não dá para desligar depois.
- **Automático:** módulos ES e corpos de `class` são sempre estritos. Node em CommonJS e `<script>` clássico não.
- Motores antigos (ES3, IE até o 9) leem a diretiva como uma expressão qualquer e a ignoram, então o código roda nos dois, mas com semântica diferente. `[external]` https://caniuse.com/use-strict

## O que muda

| Modo normal | Modo estrito |
|---|---|
| Atribuir a nome não declarado cria global | `ReferenceError` ([[wiki/concepts/poluicao-do-escopo-global]]) |
| `this` de função solta é o global | `undefined` ([[wiki/concepts/this-javascript]]); construtor sem `new` dá `TypeError` em vez de vazar ([[wiki/concepts/funcao-construtora-javascript]]) |
| `with` permitido | `SyntaxError` |
| `var` criado dentro de `eval` vaza para o escopo de quem chamou | `eval` tem escopo próprio |
| `delete x` de variável retorna `false` | `SyntaxError` |
| Escrever em propriedade só-leitura falha calado | `TypeError` |
| `arguments` ligado aos parâmetros; `arguments`/`eval` podem ser nome | ligação desfeita; nome proibido ([[wiki/concepts/arguments-javascript]], [[wiki/concepts/identificadores-javascript]]) |
| Parâmetros duplicados e octal `010` aceitos | `SyntaxError` |

Verificado no Node 22.23 (script clássico): global implícita, `with`, `eval`, `this` e `delete` ([[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]).

## Por que na função e não no arquivo (era ES5)

Arquivos eram concatenados num só para produção. Um `'use strict'` no topo de um deles passava a valer para todo o código concatenado depois, inclusive bibliotecas de terceiros que dependiam do modo normal. A saída da época: a diretiva dentro de uma [[wiki/concepts/iife]] por arquivo. Com módulos ES o problema sumiu, porque cada módulo já é estrito e isolado ([[wiki/concepts/escopo-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], a diretiva aparece como correção dos "problemas" do ES3, começando pela variável sem `var`: com ela, a atribuição lança `ReferenceError` "dentro da função", não na leitura de fora. "É uma string normal, que ela não faz nada", tem que ser "a primeira coisa" da função, e no topo do arquivo pega "todo o escopo global". Regra do curso a partir daqui: IIFE com `'use strict'` dentro, para não quebrar código de terceiros. A aula diz que o IE 8 já roda ES5; o modo estrito só chegou no IE 10. `eval`, `with` e outras restrições ficam para os vídeos seguintes.

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], mais duas linhas da tabela: `with` vira `SyntaxError`, porque os nomes dentro dele "podem se confundir com variáveis fora do escopo" ([[wiki/concepts/with-javascript]]); e o `this` de função solta passa de `window` a `undefined`, o que faz o construtor `Person` chamado sem `new` lançar erro em vez de pendurar `name`, `lastName` e `age` no global. A aula atribui o `undefined` a funções "no escopo global"; `[external]` vale para qualquer chamada solta.

## No JavaScript Ninja, semana 16, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]], três restrições: `delete` de variável vira erro ([[wiki/concepts/operador-delete-javascript]]), propriedades duplicadas no literal "são um erro de sintaxe no modo estrito" e parâmetros duplicados também. `[external]` A segunda deixou de valer no ES2015: no Chrome da aula (e no Node 22) o literal com `prop1` duplicado não dá erro, e não é bug. Os outros dois continuam `SyntaxError` (verificado).

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], o `with` "está sendo removido do JavaScript". `[external]` O que existe é a proibição no modo estrito (e portanto em módulos e classes): `SyntaxError: Strict mode code may not include a with statement` no Node 22. Em script clássico, o `with` continua valendo ([[wiki/concepts/with-javascript]]).

## Na aula bônus do JavaScript Ninja (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]], o `use strict` volta como exemplo de como a linguagem corrige erros sem quebrar o legado: uma string que o browser do ES3 ignora e o do ES5 entende, ativando o modo estrito só na função onde aparece. No vídeo 02 o UglifyJS 3 mostra o outro lado: tratando a entrada como módulo ES, ele apaga o `'use strict'`, porque módulo já é estrito ([[wiki/sources/javascript-ninja-uglifyjs-parte-1]]).

## Key sources

- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: diretiva do ES5; variável sem var vira ReferenceError; topo do arquivo × dentro da IIFE
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: with proibido; this de função solta é undefined; construtor sem new lança TypeError
- [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]: JavaScript Ninja, semana 16, vídeo 03: delete de variável, propriedades e parâmetros duplicados
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: with não some do JS; só é proibido no estrito
- [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]]: JavaScript Ninja, aula bônus, vídeo 01: use strict como ponte ES3 → ES5
- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]: JavaScript Ninja, aula bônus, vídeo 02: o UglifyJS 3 remove o 'use strict' ao tratar a entrada como módulo
