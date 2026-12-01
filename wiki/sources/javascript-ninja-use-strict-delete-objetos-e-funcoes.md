---
type: source
title: "use strict: o operador delete, objetos e funções (JavaScript Ninja, semana 16, vídeo 03)"
aliases: ["JavaScript Ninja delete", "JS Ninja use strict parte 3", "03 - use strict - o operador delete, objetos e funções"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, use-strict, modo-estrito, delete, objetos, funcoes, parametros, es5, es2015]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-use-strict-delete-objetos-e-funcoes.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# use strict: o operador delete, objetos e funções (JavaScript Ninja, semana 16, vídeo 03)

## TL;DR

Terceiro vídeo da semana 16 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 8 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois de [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]. Mais três coisas que o [[wiki/concepts/modo-estrito-javascript|modo estrito]] muda.

- **`delete`:** apaga propriedade de objeto (`delete obj.prop1` dá `true`). Numa variável (`var myVar = 2`), devolve `false` e não faz nada no modo normal; no estrito, dá erro ([[wiki/concepts/operador-delete-javascript]], [[wiki/concepts/var-let-const]]).
- **"Não deleta objetos":** `delete obj` também dá `false`; o `delete` "serve para deletar propriedades de objetos", não variáveis nem valores ([[wiki/concepts/objetos-javascript]]).
- **Propriedades duplicadas no literal:** fora do modo estrito, a última vence. A aula lê na MDN que no modo estrito é erro de sintaxe e atribui ao Chrome um "bug" por não dar o erro.
- **Parâmetros duplicados:** `myFunction(a, a, b)` com `(1, 2, 3)` usa o segundo `a` e devolve 5; no estrito, `SyntaxError` ([[wiki/concepts/funcoes-javascript]]).
- Promete mais assuntos no vídeo seguinte.

## Key Claims

### delete

- O operador `delete` "lança o erro se ele não puder deletar", no modo estrito.
- Objeto com `prop1`, `prop2` e `prop3`: `delete obj.prop1` funciona e o objeto fica com `prop2` e `prop3`, "porque ele, prop1, foi deletado com sucesso".
- "Só que o delete não consegue deletar, por exemplo, variáveis." `var myVar = 2`, `delete myVar` devolve `false` e "o valor dela continua sendo 2".
- "Sem o modo estrito, ele simplesmente retorna false e não faz nada. [...] Mas no modo estrito, ele lançou o erro se não puder deletar." A mensagem lida: "delete não é qualificado no modo estrito" (Chrome: *Delete of an unqualified identifier in strict mode*).
- `delete` da propriedade continua funcionando no modo estrito ("é avaliado como true essa expressão").
- Tentando "deletar o objeto inteiro": o estrito também não deixa; no normal, "ele simplesmente retorna false, e o objeto ainda está aqui".
- "Ele serve para deletar propriedades de objetos, e não deleta variáveis, e ele não deleta objetos, e não deleta valor."

### Propriedades duplicadas

- "Para objetos, as propriedades, elas devem ter nomes diferentes." Com dois `prop1` no literal, o `console.log` mostra só o segundo: "pega o que foi declarado depois".
- "No modo estrito eu não posso fazer isso", mas a demo não deu erro no Chrome: "deve ser um bug do Chrome".
- Lê a MDN: "as propriedades em objetos literais devem ser únicas. Código normal pode ter propriedades duplicadas, com o último determinando o valor da propriedade", e "propriedades duplicadas são um erro de sintaxe no modo estrito".
- "Você não deveria [...] utilizar o mesmo nome de propriedade aqui em um único objeto."

### Parâmetros duplicados

- "Argumentos de funções também [...] devem ter nome diferente." `myFunction(a, a, b) { return a + b }` com `(1, 2, 3)`: "ele pegou 2 e o 3. Ele ignorou o primeiro a."
- Com a diretiva, a função lança erro: "não pode ter duplicado".
- Corrigida para `(a, b, c)`, soma `a + b`: 3.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para `delete` nem para modo estrito. As precisões vêm da MDN e da especificação, marcadas `[external]`. Demos reproduzidas no Node 22.23 com `vm.runInNewContext` (script clássico).

1. **Não era bug do Chrome: a regra caiu no ES2015.** `[external]` O ES5 proibia propriedades duplicadas no modo estrito; o ES2015 liberou, porque nomes computados (`{ [k]: 1, [k]: 2 }`) tornavam a checagem impossível em tempo de compilação. A MDN que a aula lê ainda descrevia o ES5 (Firefox antes do 34). Verificado: `"use strict"; ({ prop1: 1, prop2: 2, prop1: 3 })` dá `{ prop1: 3, prop2: 2 }`, sem erro. Quem acertou foi o Chrome; o "bandido" do Firefox era o Firefox seguindo o ES5 ([[wiki/concepts/objetos-javascript]]).
2. **O erro do `delete` de variável é de sintaxe, não de execução.** `[external]` Verificado: `"use strict"; var myVar = 2; delete myVar` dá `SyntaxError: Delete of an unqualified identifier in strict mode`. O script inteiro deixa de rodar, não só a linha. A aula diz "lança o erro se não puder deletar", o que vale para outro caso: propriedade não configurável (`delete Object.prototype`, `delete [].length`) dá `TypeError` no estrito e `false` no normal (verificado) ([[wiki/concepts/operador-delete-javascript]]).
3. **"Deletar o objeto" é o mesmo caso.** `[external]` `delete obj` tenta apagar a *variável* `obj`, não o objeto; por isso dá o mesmo `false`/`SyntaxError` de `delete myVar`. `delete` nunca apaga objetos: remove uma ligação nome→valor numa propriedade, e o objeto só some quando nada mais aponta para ele ([[wiki/concepts/gerenciamento-de-memoria]]).
4. **Variável sem `var` é apagável.** `[external]` Verificado: `implicit = 1; delete implicit` dá `true` e `typeof implicit` vira `'undefined'`. A global implícita é propriedade configurável do objeto global; o `var` cria uma não configurável ([[wiki/concepts/poluicao-do-escopo-global]]).
5. **Parâmetros duplicados.** `[external]` Verificado: `myFunction(1, 2, 3)` com `(a, a, b)` dá 5 no normal, como a aula mostra (a legenda diz "25"); no estrito, `SyntaxError: Duplicate parameter name not allowed in this context`. Arrow functions, métodos e funções com parâmetro padrão, rest ou desestruturação proíbem duplicados mesmo fora do modo estrito ([[wiki/concepts/funcoes-javascript]]).
6. **Ecos da semana 12.** Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], o `delete` já apareceu como prova de que objetos são mutáveis. Este vídeo acrescenta o limite: só propriedades configuráveis.
7. **Legenda.** Trocas principais: "da Silva"→Daciuk, "e"/"iOS e suíte"/"switch"/"iOS eu sei que"/"iOS é citado"/"iOS e Switch"/"iOS e Swift"→use strict, "White"→with, "disse"→this, "diferente"→undefined, "de elite"/"demitiu"/"de lixo"/"delito"→delete, "próprio"/"propio"/"apelido"→prop, "um valor"/"uma vara"→myVar, "falso"/"Fauci"→false, "tu"→true, "meu iPhone"→myFunction, "apps"→a, "banco"→bug. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/operador-delete-javascript]]
- [[wiki/concepts/modo-estrito-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/funcoes-javascript]]
- [[wiki/concepts/var-let-const]]
- [[wiki/concepts/operadores-unarios-javascript]]
- [[wiki/concepts/gerenciamento-de-memoria]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **"Na verdade, olhando undefined"**: provavelmente "ele é undefined", recapitulando o vídeo 02; "olhando" literal.
- **"Quem te viu algum, algumas horas atrás"**: talvez "aulas atrás" (o `delete` apareceu na semana 12); literal.
- **"Ele, basicamente, outro"**: provavelmente "true"; literal.
- **"Não consegue deletar variável, mas var"**, **"Eu posso continuar aumentando a propriedade"**: literais.
- **"Ele só retorna e então delitos"**, **"ele inventou a propriedade do Estado"**: ilegíveis; literais.
- **"As propriedades do evento"**, **"Seus filhos dessa forma"**, **"qual o próprio cinema"**: literais.
- **"A duplicação é simplesmente para a Band"**: leitura de "*a vector for bugs*" da MDN (média); literal.
- **"É um bandido, um bandido no Firefox"**, **"algum blogueiro também do Chrome"**: provavelmente "bug"; literais.
- **"Ele vai retornar para 25"**: o resultado é 5 (verificado); literal.
- **"Só que sem usar o use strict"**: pelo contexto, "se usar"; literal.
- **"Lançou aqui no ano na função [...] mas Timóteo esse tipo no chão não pode ter duplicado"**: leitura em voz alta de `Duplicate parameter name not allowed in this context`; literal.
- **"Mais alguns outros assuntos sobre, digamos"**: o tema do próximo vídeo não é dito. O seguinte na pasta é [[wiki/sources/javascript-ninja-objeto-string]], que encerra a série de use strict.

## Raw quotes

- "ele serve para deletar propriedades de objetos, e não deleta variáveis"
- "código normal pode ter propriedades duplicadas, com o último determinando o valor da propriedade"
- "ele ignorou o primeiro a que eu coloquei"
