---
type: concept
title: "var, let e const (JavaScript)"
aliases: ["var", "let", "const", "declaração de variável", "variáveis em JavaScript"]
date_created: 2026-11-16
date_updated: 2026-12-04
source_count: 20
tags: [javascript, variaveis, escopo, lang-dynamic]
skill: tech-mentor-frontend
status: stub
---

# var, let e const (JavaScript)

Três formas de declarar variável. `var` tem escopo de função e é içada (*hoisting*) com valor `undefined`. `let` tem escopo de bloco e não pode ser lida antes da declaração. `const` também tem escopo de bloco e impede reatribuição, mas não torna o valor imutável: um objeto em `const` aceita novas propriedades. Prática comum: `const` por padrão, `let` quando o valor precisa mudar, `var` nunca em código novo.

## Na NLW #1

Em [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] define variável como "guardar em memória alguma coisa para usar mais tarde"; declarada sem valor, é `undefined`. Sobre as três: "com o JavaScript mais moderno, ao invés de a gente ficar usando var, a gente acaba usando aqui a palavra-chave let", "mas também poderia ser var, tanto faz"; ele usa muito `const` "porque eu quero fazer algumas coisas que não mudam o seu valor".

## Precisões

- Não é "tanto faz": a diferença de escopo muda o comportamento de laços e closures (o clássico `for (var i...)` com callbacks) `[external]` (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let).
- `const` impede reatribuição, não mutação `[external]` (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const).

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] explica por que `selectedItems` é `let`: "se eu deixasse ele como const, eu não ia conseguir sobrescrever esses valores. Porque const é uma constante. Let é uma variável." O dia 2 dizia "tanto faz". No dia 3 o `push` muda o array e o `filter` reatribui, e só a reatribuição exige `let`.

## Na NLW #2, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]], `const newFieldContainer` e `const fields`: "eu não gostaria que [...] fosse trocado"; "como uma variável pode ser constante?". `const` impede reatribuir o nome, não alterar o objeto, e é recriado a cada chamada da função.

## No FrontPUSH, módulo de JavaScript, aula 02 (Násser)

Em [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]], [[wiki/entities/nasser|Násser]] mostra a diferença com um bloco solto: `var nome = 'Yousef'` dentro de `{}` sobrescreve o `nome` de fora ("caráter mais global"), e com `let` cada bloco tem o seu (`Yousef` dentro, `Násser` fora). O `const` é "uma constante" e reatribuir dá erro, "esse é o escopo". `var` é de função, não global: o bloco "como se fosse uma função" engana, porque numa função o `var` não vazaria. Também aqui o `const` aparece como "não alterar o conteúdo", sem a diferença entre reatribuir e mutar.

Em [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]], `const areaRetangulo = function (a, b) {}` é dada como "exatamente igual" à declaração `function areaRetangulo`. A declaração é içada inteira; a `const` só existe depois da linha (chamar antes dá `ReferenceError`).

## No JavaScript Ninja, aula 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]], [[wiki/entities/fernando-daciuk|Daciuk]] só usa `var`: "sempre que você for declarar uma variável em JavaScript, você precisa utilizar a palavra-chave". No REPL do Node, `var x` imprime `undefined`, que é o valor de conclusão da declaração, não o de `x`. Sem `let` nem `const`, a aula é da era ES5.

## No JavaScript Ninja, aula 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-aritmeticos]], `var x = 0` é dado como exemplo de expressão. É uma instrução de declaração, que não produz valor (o REPL ecoa `undefined`); `x = 0` é a expressão ([[wiki/concepts/expressao-javascript]]).

## No JavaScript Ninja, aula 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-funcoes]], o escopo de função do `var` aparece: `var fernando` dentro de `function qualquer()` não existe fora. Uma função também altera o `var x` de fora (`x = x + 1`), pelo escopo léxico ([[wiki/concepts/escopo-javascript]]).

## No JavaScript Ninja, semana 2, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], literais são "valores que não mudam", o que mistura literal com constante: a variável que recebe o literal pode ser reatribuída, e `const` só impede a reatribuição. `let` e `const` também viraram palavras reservadas ([[wiki/concepts/identificadores-javascript]]).

## No JavaScript Ninja, semana 4, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]], "sempre utilize a palavra-chave var": sem ela, a atribuição dentro de função cria uma global. `[external]` No modo estrito (padrão em módulos ES) a mesma linha lança `ReferenceError`; `let` e `const` também resolvem, com escopo de bloco ([[wiki/concepts/poluicao-do-escopo-global]]).

## No JavaScript Ninja, semana 6, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operador-virgula-e-switch]], `var a, b = 2, c` declara três variáveis "utilizando uma vez só a palavra-chave", e as três ficam locais à função. O curso adota um `var` por variável: cada linha se move e se remove sozinha, enquanto a lista pede "uma olhada melhorada". É a regra `one-var` do ESLint e a recomendação do guia da Airbnb `[external]`; Crockford defendia o contrário, um `var` só no topo. A aula chama essa vírgula de operador vírgula, mas é o separador da declaração ([[wiki/concepts/operador-virgula-javascript]]).

## No JavaScript Ninja, semana 7, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]], o `for` usa `var num = 0` no cabeçalho, como todo o curso. `[external]` Com `var`, `num` continua existindo depois do loop; com `let`, fica preso ao loop e cada volta tem o seu.

## No JavaScript Ninja, semana 9, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-funcoes]], `var number1`/`number2` declaradas dentro de `myFunction` valem para a função inteira, inclusive dentro da `sum` aninhada. `[external]` Com as variáveis escritas depois do `return`, só o nome sobe e `sum()` dá `NaN`; com `let`/`const`, a leitura antes da linha lança `ReferenceError` (zona morta temporal). Verificado no Node 22 ([[wiki/concepts/hoisting-javascript]]).

## No JavaScript Ninja, semana 9, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-hoisting]], o `var` sobe para o início da função "como um undefined" e só recebe valor na linha da atribuição: `console.log` antes de `var x = 10` mostra `undefined` ([[wiki/concepts/hoisting-javascript]]). A dica da aula é declarar "sempre no início da função". `[external]` É o estilo Crockford/JSLint da era `var`; com `let`/`const`, a leitura antecipada lança `ReferenceError` (zona morta temporal), e a recomendação atual é declarar perto do uso.

## No JavaScript Ninja, semana 15, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser]], a mesma regra de [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]] aplicada a dois arquivos: sem `var`, a atribuição dentro da função "acabou modificando a variável global"; com `var`, são duas variáveis "apesar de ter o mesmo nome".

## No JavaScript Ninja, semana 15, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-o-objeto-this]], a variável criada "sem var dentro de uma função, ou de qualquer lugar do teu código" aparece como propriedade do `window`: "tudo que é nesse [es]copo global fica pendurado no window". `[external]` Vale para `var` e globais implícitas em script clássico; `let`/`const` no topo ficam no global léxico, fora do `window`.

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], esquecer o `var` deixa de passar calado: com `'use strict'`, `myName = ...` dentro da função lança `ReferenceError` ([[wiki/concepts/modo-estrito-javascript]]). Com `var`, volta a funcionar. `[external]` `let`/`const` já não criam globais implícitas, mas a atribuição sem declaração só vira erro no modo estrito (padrão em módulos ES).

## No JavaScript Ninja, semana 16, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]], `var myVar = 2; delete myVar` devolve `false` e a variável continua lá; no modo estrito é `SyntaxError` ([[wiki/concepts/operador-delete-javascript]]). `[external]` Uma global criada sem `var` é apagável (`delete` dá `true`), porque vira propriedade configurável do objeto global.

## Key sources

- [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]]: variável como memória; var, let e const "tanto faz" (impreciso)
- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: let porque reatribui; const não impede push
- [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]]: NLW #2, dia 3: const no cloneField
- [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]]: FrontPUSH, JavaScript aula 02: var vaza do bloco, let respeita, const sem reatribuição
- [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]]: FrontPUSH, JavaScript aula 04: função em const × declaração (hoisting)
- [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]]: JavaScript Ninja, aula 01: só `var`; variável como "nome simbólico" para um valor
- [[wiki/sources/javascript-ninja-operadores-aritmeticos]]: JavaScript Ninja, aula 02: var x = 0 chamado de expressão (é instrução)
- [[wiki/sources/javascript-ninja-funcoes]]: JavaScript Ninja, aula 04: var com escopo de função
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: literal ≠ constante; let/const reservadas
- [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]]: JavaScript Ninja, semana 4, vídeo 03: esquecer o var cria global
- [[wiki/sources/javascript-ninja-operador-virgula-e-switch]]: JavaScript Ninja, semana 6, vídeo 01: um var com lista de variáveis × um var por variável
- [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]]: JavaScript Ninja, semana 7, vídeo 03: var no cabeçalho do for
- [[wiki/sources/javascript-ninja-escopo-de-funcoes]]: JavaScript Ninja, semana 9, vídeo 01: var vale para a função inteira; hoisting só do nome
- [[wiki/sources/javascript-ninja-hoisting]]: JavaScript Ninja, semana 9, vídeo 02: var içado como undefined; declarar no topo da função
- [[wiki/sources/javascript-ninja-js-no-browser]]: JavaScript Ninja, semana 15, vídeo 01: sem var dentro da função muda a global; com var cria outra
- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: sem var vira propriedade do window
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: sem var vira ReferenceError com use strict
- [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]: JavaScript Ninja, semana 16, vídeo 03: delete não apaga variável declarada com var

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-02-let-e-const]], `let` é "o novo var" e `const` é para o que se atribui uma vez; no curso, "na maior parte das vezes é const". `[external]` A aula diz que `let` "é simplesmente o mesmo que var, só que mais moderno": falso, faltam escopo de bloco, zona morta temporal e a proibição de redeclarar. A demo de `const` só mostra a reatribuição; que `const` não congela o objeto aparece sem comentário na aula 09 ([[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]]). O PDF ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]) resume: "`let` e `const` basicamente substituem `var`".

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-02-let-e-const]]
- [[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]
