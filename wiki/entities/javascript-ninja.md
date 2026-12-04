---
type: entity
title: "JavaScript Ninja (curso)"
aliases: ["Curso JavaScript Ninja", "JS Ninja", "Javascript Ninja"]
date_created: 2026-11-24
date_updated: 2026-12-04
source_count: 115
tags: [curso, javascript, educacao, fundamentos]
skill: lang-dynamic
status: stub
---

# JavaScript Ninja (curso)

Curso de [[wiki/entities/javascript|JavaScript]] de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], em português, dividido em aulas com várias partes. O que está na wiki é da era ES5: só `var`, sem `let`, `const` nem template literal ([[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]]).

A primeira aula tem ao menos duas partes; a segunda cobre variáveis e tipos de dados e anuncia operadores para a seguinte. Não confundir com o [[wiki/entities/lapa-ninja|Lapa Ninja]], galeria de landing pages.

## Aula 02

Em [[wiki/sources/javascript-ninja-operadores-aritmeticos]], expressões e operadores aritméticos; o vídeo seguinte é de igualdade e relacionais.

## Aula 03

Em [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]], igualdade (`==`, `===`) e relacionais; o vídeo seguinte é de funções.

## Aula 04

Em [[wiki/sources/javascript-ninja-funcoes]], funções. A primeira aula termina com um "desafio da semana", apresentado no vídeo seguinte; o curso parece ter cadência semanal (inferência, média).

## Semana 2

Em [[wiki/sources/javascript-ninja-operadores-logicos]], primeiro vídeo depois da correção do desafio da semana (esse vídeo de correção não está na wiki): operadores lógicos; o seguinte é de operadores unários. Dúvidas vão por email ou issue no GitHub. Como as páginas anteriores numeraram cada vídeo da primeira semana como "aula", esta leva é citada como "semana 2, vídeo NN" para não colidir.

Em [[wiki/sources/javascript-ninja-operadores-unarios]], o segundo vídeo: `+` e `-` unários, `+` como concatenação e `++`/`--` com efeito colateral; o seguinte é de estrutura léxica.

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], o terceiro vídeo: estrutura léxica; o seguinte é o desafio da semana. O instrutor diz "nossa segunda aula do curso", o que confirma que esta leva é a aula 2 e que os quatro vídeos anteriores, numerados "aula 01–04" na wiki, são as partes da aula 1.

Em [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]], o quarto vídeo: `if`, `else` e `else if`. O desafio da semana 2, prometido no vídeo 03, passa para o seguinte.

## Semana 3

Em [[wiki/sources/javascript-ninja-tipos-de-dados-e-objetos]], primeiro vídeo da "terceira aula": primitivos × objetos, objeto literal e função como objeto de primeira classe. A pasta de transcrições recomeçou em 01 e traz, depois dele, "Métodos de objeto" e a continuação. O desafio da semana 2, anunciado nos vídeos 03 e 04, não está entre as transcrições.

Em [[wiki/sources/javascript-ninja-metodos-de-objeto]], o segundo vídeo: métodos de objeto, reatribuir × acrescentar com ponto, `andar`, `aniversario` e `nomeCompleto`. O seguinte continua com objetos.

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]], o terceiro vídeo fecha a aula 3: revisão de métodos e o desafio da semana 3, no repositório `da2k/curso-javascript-ninja`. Cada aluno tem um fork, atualiza a master pelo `upstream`, faz cada desafio numa branch (`challenge-03`) e entrega por pull request ([[wiki/concepts/fork-e-upstream]]). Mostra que o curso é semanal, com email a cada semana, e que os desafios são "praticamente uma prova".

## Semana 4

Em [[wiki/sources/javascript-ninja-truthy-e-falsy]], primeiro vídeo da "quarta aula": truthy, falsy e `!!`. A pasta recomeçou em 01 e traz, depois dele, "Condicional Ternário" e "Escopo de variáveis e funções"; o vídeo anuncia o ternário como o próximo.

Em [[wiki/sources/javascript-ninja-condicional-ternario]], o segundo vídeo: o operador ternário ([[wiki/concepts/operador-ternario-javascript]]), com o desafio 3 como exemplo. O seguinte é de escopo de variáveis.

Em [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]], o terceiro vídeo: escopo global e local, variável sem `var` e garbage collection ([[wiki/concepts/poluicao-do-escopo-global]]). O seguinte é o desafio da semana 4, que não está entre as transcrições.

## Semana 6

Em [[wiki/sources/javascript-ninja-operador-virgula-e-switch]], primeiro vídeo depois da revisão do desafio (a legenda diz "cinquentinha", provavelmente o desafio 5): operador vírgula e `switch`. A pasta recomeçou em 01 e traz, depois dele, "Estrutura de repetição While", que o vídeo anuncia.

Em [[wiki/sources/javascript-ninja-estrutura-de-repeticao-while]], o segundo vídeo: o `while`, primeira estrutura de repetição. Fecha com "o desafio da semana de 6 está lançado", o que confirma a numeração da semana; o desafio não está entre as transcrições.

## Semana 7

Em [[wiki/sources/javascript-ninja-operador-modulo]], primeiro vídeo depois da "resolução do desafio da semana 6" (esse vídeo não está na wiki): o operador `%` e os pares de 0 a 20 com `while`, com um erro mantido ao vivo. A pasta recomeçou em 01; o vídeo anuncia arrays como o próximo.

Em [[wiki/sources/javascript-ninja-arrays-propriedade-length]], o segundo vídeo: arrays como objetos embutidos, a propriedade `length` e o percurso de trás para frente com `while`. O seguinte é de métodos de array.

Em [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]], o terceiro vídeo: o método `push` (adiciona no fim e devolve o `length`) e o loop `for`.

## Semana 8

- [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]]: vídeo 01, depois da revisão do desafio da semana 7 (que não está na wiki). Abre "partes um pouco mais avançadas" de funções: sempre nomear, propriedade `name`, anônima × nomeada × "literal". Anuncia programação funcional.
- [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]]: vídeo 02, introdução à programação funcional: funções como cidadãos de primeira classe, objeto literal × função literal, função que retorna objeto. Anuncia retorno de funções.
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]]: vídeo 03, programação funcional parte 2: função que retorna função (`adder`), `add2(3)`, `adder(5)(8)`. Anuncia função como parâmetro.
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]]: vídeo 04, programação funcional parte 3: objeto e função como parâmetro (`showFunction`). Diz que esta é a oitava aula de "umas 30". Anuncia o desafio da semana (não está na wiki).

## Semana 9

- [[wiki/sources/javascript-ninja-escopo-de-funcoes]]: vídeo 01, depois da "correção" do desafio 8 (que não está na wiki). A semana 9 é inferida pela sequência. Escopo de funções: função dentro de função, a interna invisível fora e lendo as variáveis da externa, e `function` depois do `return`. Anuncia hoisting.
- [[wiki/sources/javascript-ninja-hoisting]]: vídeo 02, hoisting: a declaração sobe inteira, a `var` sobe como `undefined`; dica de declarar no topo e retornar na última linha. O vídeo seguinte é o da IIFE.
- [[wiki/sources/javascript-ninja-iife]]: vídeo 03, IIFE: declaração × expressão, parênteses, escopo local. A partir daqui os desafios vêm dentro de uma IIFE. Não anuncia o vídeo seguinte.

## Semana 10

- [[wiki/sources/javascript-ninja-wrapper-objects]]: vídeo 01, depois da revisão do desafio da semana 9 (a semana 10 é inferida). Wrapper objects: primitivo sem propriedades, o envoltório temporário que explica `length`, `new String`/`valueOf` e os construtores sem `new` como conversores. O tema cai no desafio. Não anuncia o vídeo seguinte.
- [[wiki/sources/javascript-ninja-typeof]]: vídeo 02, typeof: confiável para primitivos, `object` para objeto, array e `null`; guarda de tipo em `subtract`. Promete as conversões de objetos e outros testes de tipo para as próximas aulas.

## Semana 11

- [[wiki/sources/javascript-ninja-lacos-loops]]: vídeo 01, depois da revisão do desafio da semana 10 (a semana 11 é inferida). Laços: `while` testa antes, `do...while` executa uma vez antes; revisão do `for`; `for...in` e `in` em objeto. Anuncia os "saltos" para o vídeo seguinte.
- [[wiki/sources/javascript-ninja-saltos]]: vídeo 02, saltos: `return` no meio da função (e o early return sem `else`), `break` no `switch` e no `for`, `continue` para pular volta e filtrar ímpares. Não anuncia o vídeo seguinte.

## Semana 12

- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: vídeo 01, depois da revisão do desafio (a semana 12 se confirma no fecho do vídeo 04). Objetos mutáveis e por referência; literal, `new Object()` e `Object.create`; `Object.prototype` e encadeamento de protótipos. Anuncia mais `Object.create` no vídeo seguinte.
- [[wiki/sources/javascript-ninja-object-create]]: vídeo 02, `Object.create(obj)`: o novo objeto herda de `obj`; pai muda e o filho vê, filho muda e o pai não; cadeia de três; `for...in` lista as herdadas e `hasOwnProperty` filtra. Não anuncia o vídeo seguinte.
- [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]]: vídeo 03, `Object.keys` e `isPrototypeOf`; `JSON.stringify` e `JSON.parse`; depois arrays: índice com buracos, `push` e `pop`. Anuncia mais arrays para o vídeo seguinte.
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: vídeo 04, `join` (separador, não muta), `reverse` e `sort` (mutam o array). Fecha com o desafio da semana 12.

## Semana 13

- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: vídeo 01, depois da revisão do desafio da semana 12 (a semana 13 se confirma no fecho do vídeo 04). `toString` (o `join()` sem separador), `concat` (array novo, não muta, não achata o multidimensional), `unshift` e `shift` (mutam no começo). Anuncia mais métodos de array; o arquivo seguinte é `02 - slice e splice`.
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: vídeo 02, `slice` (pedaço num array novo, fim exclusivo, negativos, `slice(2, 1)` vazio) e `splice` (remove, insere e substitui no próprio array; devolve os removidos). Anuncia mais métodos de array; o arquivo seguinte é `03 - forEach, every, some`.
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: vídeo 03, `forEach` (item, índice, array; o `for` "mais funcional", mas mais lento), `every` (todos passam) e `some` (algum passa). Anuncia mais métodos; o arquivo seguinte é `04 - map, filter`.
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: vídeo 04, `map` (array novo com o retorno da função) e `filter` (só os que passam), encadeados em `map(...).filter(...)`. Fecha com o desafio da semana 13.

## Semana 14

- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: vídeo 01, depois da revisão do desafio da semana 13 (a semana 14 é inferida). `reduce` (acumulado, atual, índice, array; valor inicial opcional) e `reduceRight` (da direita para a esquerda). Anuncia mais métodos de array.
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: vídeo 02, `indexOf` e `lastIndexOf` (recebem valor, não função; índice ou -1; segundo parâmetro é o início) e `Array.isArray`, porque `typeof` de array dá `'object'`.

## Semana 15

- [[wiki/sources/javascript-ninja-js-no-browser]]: vídeo 01, depois da revisão do desafio da semana 14. Abre JavaScript no navegador: a tag `script` (com `src` ou inline), head × fim do body, script externo pelo cache, e dois arquivos que dividem o mesmo global. Regra: no browser, tudo dentro de uma IIFE. Promete "exportar como global" e continua o assunto no vídeo seguinte.
- [[wiki/sources/javascript-ninja-o-objeto-this]]: vídeo 02, o `this`: em método é o objeto, em função solta é o `window`, em construtor com `new` é o objeto instanciado. `new Object()` e construtores próprios; sem `new`, as propriedades vão para o `window`. Promete continuar o assunto e desafios sobre `this`.
- [[wiki/sources/javascript-ninja-objeto-arguments]]: vídeo 03, o `arguments`: objeto array-like implícito em toda função, acesso por índice, e o aviso de não nomear parâmetro como `arguments`. Fecha com o desafio da semana 15, o que confirma a numeração.

## Semana 16

- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: vídeo 01, depois da revisão do desafio da semana 15. `'use strict'`: diretiva do ES5, só uma string ignorada por motores antigos; variável sem `var` vira `ReferenceError`; no topo do arquivo vale para o global, dentro da função só para ela. Regra: IIFE com a diretiva dentro. Promete `eval`, `with` e outras restrições nos vídeos seguintes.
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: vídeo 02, `with` (encurta caminho de objeto; proibido no modo estrito por confundir escopo) e `this` de função solta `undefined` com `'use strict'`, retomando o `Person` sem `new` do desafio 15. Promete mais restrições no vídeo seguinte.
- [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]: vídeo 03, `delete` (apaga propriedade; variável e "objeto inteiro" dão `false` ou erro no modo estrito), propriedades duplicadas no literal (a última vence; a aula diz que o estrito proíbe, regra que caiu no ES2015) e parâmetros duplicados (`SyntaxError` no estrito). Promete outros assuntos no vídeo seguinte.
- [[wiki/sources/javascript-ninja-objeto-string]]: vídeo 04, objeto `String` com `'Fernando'`: `length` (como no array; funciona pelo wrapper), `charAt` e colchetes, `concat`, `indexOf`/`lastIndexOf`, `replace` (só a primeira), `slice` e `split`; `split` + `join` para substituir todas. Anuncia mais métodos de string.
- [[wiki/sources/javascript-ninja-objeto-string-parte-2]]: vídeo 05, `substring` (inverte início e fim), `toLowerCase`/`toUpperCase`, primeira letra maiúscula com `fer[0].toUpperCase() + fer.slice(1)` e "métodos encadeados". Fecha com o desafio da semana 16, o que confirma a numeração da semana.

## Semana 17

- [[wiki/sources/javascript-ninja-regex-parte-1]] (vídeo 01, depois da revisão do desafio 16): expressões regulares, só "o básico"; literais, regex101, `match`, flags `g` e `i`, objeto `RegExp`. Chama regex de "tipo primitivo" (é objeto).
- [[wiki/sources/javascript-ninja-regex-parte-2]] (vídeo 02): `\w`, `\d`, `match` devolvendo `null`, alternância com `|`, classes de caracteres entre colchetes, agrupamento e intervalos (`[0-9]`, `[a-z]`); próximo: tabela Unicode.
- [[wiki/sources/javascript-ninja-regex-parte-3]] (vídeo 03): tabela Unicode e por que `[A-z]` falha; escape; `replace` com regex e `g`; grupos de captura com `$1`, `$2`, `$&`; função no `replace` (intercala letras sem loop). Desafio da semana 17.

## Semana 18

- [[wiki/sources/javascript-ninja-continuacao-de-regex]] (vídeo 01, depois da revisão do desafio 17): revisão de lista, grupo, `\w`, `\d`; novos `\s`, `\n`, `\t` e o ponto; cada token casa um caractere (`\d\d`); repetidores anunciados. O ponto não exclui `\t` nem espaço; com a flag `s` casa quebra de linha.
- [[wiki/sources/javascript-ninja-regex-negacao]] (vídeo 02): lista negada `[^abc]` e `[^aeiou]`; `\W`, `\D`, `\S`; `[\S\s]` pega tudo; primeiro repetidor, o intervalo `{n,m}` (`\d{2,4}`). A lista negada casa `\n`; `\W` pega `é`; `{n,m}` é guloso e `{0,m}` casa vazio.
- [[wiki/sources/javascript-ninja-regex-repetidores]] (vídeo 03): `{n,}`, `{n}`, `?`, `+`, `*`; validar URL e e-mail; chave e valor da query string com `replace` e função; painel Match Information do regex101. Desafio da semana 18; depois, "JavaScript no browser". A regex de URL não ancora; `URL`, `URLSearchParams` e `matchAll` fazem melhor.

## Semana 19

- [[wiki/sources/javascript-ninja-outros-simbolos-regex]] (vídeo 01, depois da revisão do desafio 18): "a última parte de expressões regulares": `^` e `$`, flags `g`, `i` e `m`, `?` opcional e não guloso, `(?:)`, `\1`/`\2`, sobre um trecho de HTML. `$` não casa antes de `\n` final; `\2` sem grupo é escape octal; regex não lida com tags aninhadas.
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]] (vídeo 02): os quatro métodos de string com regex: `match` (array ou `null`), `replace` (fixo ou função), `split(/\D/)` no CPF e o novo `search` (índice ou `-1`, ignora `g`). `search('.')` vira regex e dá 0; `match` sem `g` traz capturas; faltaram `test`, `matchAll` e `replaceAll`.
- [[wiki/sources/javascript-ninja-objeto-regexp]] (vídeo 03): `new RegExp` e o escape duplo (`'\\d'`); `test` e `exec` como métodos da regex; `exec` com `g` e `lastIndex` num `while` (sem `g`, laço infinito); `\n`, `\t` e aspas escapadas em strings. Desafio da semana 19; "em breve", testes e design patterns. `test` com `g` guarda estado; literal no `while` também trava; `matchAll` e template literals simplificam.

## Semana 20

- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]] (vídeo 01, depois da revisão do desafio 19): o curso "vai começar de verdade" no browser. Parâmetros da IIFE para globais como `window` (trecho perdido num buraco de 5 min da legenda); `window` como objeto global; `alert` (bloqueia a página) e `prompt`; `with` ("está sendo removido"; na verdade só proibido no estrito); globais sem o prefixo `window`; `if`/`else` sem chaves. O arquivo se chama "Selecionar elementos do DOM", mas o DOM fica para as partes 2 a 4.
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]] (vídeo 02): `prompt` com nome e teste truthy; `confirm` devolve boolean; as três caixinhas. Entra o DOM: `window.document`, a árvore (imagem da W3Schools), nós; `getElementById` (um elemento, id único), `getElementsByClassName` e `getElementsByTagName` (HTMLCollection array-like, como o `arguments`). A HTMLCollection é viva e não tem `forEach`; `querySelector` ainda não aparece.
- [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]] (vídeo 03): `getElementsByName` num form; prefixo `$` em variável de elemento; os três `getElementsBy*` são "dinâmicos" (o `length` sobe sem reatribuir), o que a aula chama de efeito colateral; `querySelector` e `querySelectorAll` com seletor CSS são estáticos e viram a regra do curso; suporte desde o IE8. `getElementsByName` e `querySelectorAll` devolvem NodeList; seletor inválido lança `SyntaxError`.
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]] (vídeo 04): `value` dos inputs como getter e setter; `method="get"` e a query string; primeira aula de eventos: `addEventListener('click', callback, false)`, objeto de evento, `preventDefault()` no botão de envio, listener em input e no `document`. Desafio da semana 20; a semana 21 promete eventos e manipulação do DOM. O `submit` dispara antes do envio (a aula diz depois) e pega o Enter; senha não vai por GET.

## Semana 21

- [[wiki/sources/javascript-ninja-sync-vs-async]] (vídeo 01, depois da revisão do desafio 20): sync × async antes de seguir com eventos. JavaScript numa thread só; um `for` com 10 mil `console.log` trava a página; o event loop desenhado como um círculo "numa thread separada" que guarda o listener numa fila; `document.addEventListener('click', ...)` entre os logs de início e fim mostra o callback rodando depois; "callback significa retorno". O listener não fica em outra thread (é o navegador que espera o clique, e o loop roda na thread principal); a lentidão dos 10 mil é quase toda do console. O próximo vídeo traz outras formas de criar código assíncrono (`setTimeout`).
- [[wiki/sources/javascript-ninja-settimeout]] (vídeo 02): exemplos práticos de "jogar eventos na fila" com [[wiki/concepts/settimeout-e-setinterval]]. `setTimeout(callback, 1000)` entre os logs de início e fim sai por último; `setInterval` "não para" e, a 100 ms, "mais de 600 vezes" na fila deixariam a aplicação lenta; `setTimeout` recursivo com um `counter` fora da função e um `if` de uma linha para parar no dez; as duas premissas da recursão. O `setInterval` não acumula callbacks atrasados; recursão direta estoura a pilha com `RangeError`, e o `setTimeout` recursivo não cresce a pilha. O vídeo 03 promete explicar por que preferir o `setTimeout` recursivo.
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]] (vídeo 03): `setTimeout` recursivo × `setInterval`: o primeiro só agenda a próxima volta depois da anterior, e a recomendação é usá-lo sempre, com `setInterval` só para intervalos longos ("a diferença deles é performance"); `clearTimeout`/`clearInterval` com o id guardado em `temporizador`, num botão "Parar cronômetro"; nova boa prática do curso: `data-js` para o JavaScript e classe só para o CSS; o `id` "cria uma global". Desafio 21. A diferença é de ritmo (pausa após cada execução × ritmo fixo), não de performance; o id é um inteiro sequencial compartilhado, e `clearTimeout` também para um `setInterval`.

## Semana 22

- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]] (vídeo 01, depois da revisão do desafio 21): funções como objeto. `name`; `length` conta os parâmetros declarados; `toString` (array junta com vírgula, objeto dá `[object Object]`, função devolve o código); `call` invoca escolhendo o `this` ([[wiki/concepts/call-e-apply-javascript]]). `length` ignora parâmetros com padrão e o rest; o erro sem `call` vem do modo estrito (`this` é `undefined`), não do `window`.
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]] (vídeo 02): argumentos no `call` depois do `this`; `null` quando não há `this` (a aula diz que a própria função vira o `this`: é o global fora do estrito, `null` dentro); `apply` recebe os argumentos num array ou array-like. Hoje o spread cobre o `apply`.
- [[wiki/sources/javascript-ninja-prototype]] (vídeo 03): `prototype` dos objetos padrão; `MyFunction.prototype.fullName` estende o construtor; o protótipo é "vivo" para instâncias já criadas; propriedade própria vence a do protótipo. Ela não protege valor nenhum (dá para reatribuir na instância).
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]] (vídeo 04): [[wiki/concepts/array-like-javascript|array-like]] (`arguments`, `querySelectorAll`); `thisArg` do `forEach`; `Array.prototype.forEach.call(arguments)` e `reduce.call`; [[wiki/concepts/editorconfig]] no repositório a partir do desafio 22. `Array.from` e o `forEach` do `NodeList` ficam de fora.

## Semana 23

- [[wiki/sources/javascript-ninja-debug-parte-1]] (vídeo 01, depois da revisão do desafio 22): por que debugar; console aberto com `arquivo:linha`; aba Network (status, método, initiator); aba Sources e `Ctrl+P`; [[wiki/concepts/breakpoint-de-depuracao|breakpoint]], Call Stack e Scope no exemplo `sum` com `reduce.call(arguments)`.
- [[wiki/sources/javascript-ninja-debug-parte-2]] (vídeo 02): continuar (F8); a pausa segue a execução; o `reduce` volta a volta (1+21, 22+32, 54+4); o console na pausa enxerga as locais.
- [[wiki/sources/javascript-ninja-debug-parte-3]] (vídeo 03): desativar breakpoints; step into e step out; [[wiki/concepts/console-api|console]] é do browser; `debugger` no código. A aula diz que `debugger` não é JavaScript; é instrução do ECMAScript desde o ES5.
- [[wiki/sources/javascript-ninja-debug-parte-4]] (vídeo 04): `console.time`/`timeEnd` e `console.table`; desafio 23 sem conteúdo novo. Os quase 3 s medidos eram do `console.log`, não do loop.

## Semana 25

A semana 24 não foi ingerida; o vídeo 01 menciona a revisão do desafio 24.

- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]] (vídeo 01): `javascript:` no `href`, [[wiki/concepts/operador-void-javascript|void]] e [[wiki/concepts/eventos-inline-html|onclick inline]]: existem, mas "não é para você utilizar"; a página de eventos da MDN. `javascript:` que retorna string substitui a página, e a CSP bloqueia tudo isso.
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]] (vídeo 02): o `false` do `addEventListener` é o `useCapture`; bubbling e captura demonstrados com `div > a > span`; a função `on(element, event, callback)`, como o `.on` do jQuery.
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]] (vídeo 03): listeners cumulativos; `onclick` como propriedade sobrescreve; `removeEventListener` e a função `off` exigem a mesma função; [[wiki/concepts/eventos-de-formulario-e-teclado|input, keyup, keydown e change]]; desafio 25. Remover sem callback lança `TypeError`, não é ignorado.

## Semana 26

Numeração pelo desafio lançado no vídeo 06 ("desafio da semana 26"). A semana 24 (só exercícios) não foi ingerida.

- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]] (vídeo 01, depois de uma semana "apenas [com] o nosso desafio"): o que é o DOM, árvore genealógica de nós; [[wiki/concepts/travessia-do-dom|parentNode, childNodes, firstChild, lastChild e siblings]]; a quebra de linha entre tags é nó de texto (sete filhos para três elementos). `childNodes` é NodeList viva.
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]] (vídeo 02): [[wiki/concepts/tipos-de-no-dom|nodeType, nodeValue e nodeName]]; comentário HTML é nó; encadear `firstChild.nextSibling.nodeValue`; o [[wiki/entities/can-i-use|Can I Use]]. As "variáveis" para os números já existem (`Node.ELEMENT_NODE`).
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]] (vídeo 03): `children` (HTMLCollection, "não é padronizada"; hoje é), `firstElementChild` e irmãos só de elementos, `childElementCount`; `hasAttribute`/`hasAttributes` e o prefixo `has`.
- [[wiki/sources/javascript-ninja-dom-metodos-parte-1]] (vídeo 04): `appendChild` move um nó existente; `insertBefore`; `cloneNode(true/false)`; `hasChildNodes`. O clone não leva listeners.
- [[wiki/sources/javascript-ninja-dom-metodos-parte-2]] (vídeo 05): `removeChild`, `replaceChild(novo, antigo)`, `createTextNode` (método do `document`) e `createElement`.
- [[wiki/sources/javascript-ninja-dom-atributos]] (vídeo 06): [[wiki/concepts/atributos-vs-propriedades-dom|atributos como propriedades]], `className`, getters e setters, `getAttribute` (string), `parseFloat`/`parseInt`, `setAttribute`; desafio 26. `class` era reservada desde o ES1, e `value`/`href` divergem do atributo.

## Semana 27

Numeração inferida: vem depois do vídeo 06 da semana 26, que lançou o desafio 26; nenhum dos dois vídeos lança desafio. A correção do desafio 26 (o código do fragmento citado no vídeo 01) não foi transcrita.

- [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]] (vídeo 01): script no `head` quebra (`document.body` é `null`); [[wiki/concepts/domcontentloaded-e-load|DOMContentLoaded]] no `document` e `load` no `window`, demo com imagem grande; `doc` passado ao IIFE; script no fim do `body` como boa prática. O bloqueio é do parser de HTML, não do HTTP 1.1.
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]] (vídeo 02): `arr2 = arr` é referência; cópia com `map`, `slice()` e `Array.prototype.slice.call(nodeList)`; [[wiki/concepts/object-prototype-tostring-javascript|Object.prototype.toString.call]] para o tipo real e funções `isArray`/`isFunction`/`isObject`/`isNumber`. Desde o ES2015 o rótulo é forjável; `Array.isArray` e `Array.from` são os equivalentes atuais.

## Semana 28

Numeração pelo desafio lançado no vídeo 04 ("o desafio da semana 28 já está lançado"). Semana de [[wiki/concepts/ajax|Ajax]] com [[wiki/concepts/xmlhttprequest|XHR]].

- [[wiki/sources/javascript-ninja-introducao-ao-ajax]] (vídeo 01): Asynchronous JavaScript and XML; os três passos (`new`, `open`, `send`); a aba Network com `document`, `script` e `xhr`; status 200 e 404. GET/POST chamados de "protocolo".
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]] (vídeo 02): `onreadystatechange` (três chamadas: 2, 3, 4), `readyState` de 0 a 4, headers na aba Net, `ajax.status`. O 4 é chamado de "sucesso", mas um 404 também chega lá.
- [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]] (vídeo 03): `isRequestOk()`; `responseText` + `JSON.parse` com `data.json`; `responseXML` (só com XML; senão `null`).
- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]] (vídeo 04): `SyntaxError` do `JSON.parse`, `throw new Error`, [[wiki/concepts/try-catch-javascript|try/catch]] como fallback para o texto cru; anúncio das duas últimas aulas (modularização, design patterns, testes).

## Semana 29

Numeração pelo desafio lançado no vídeo 02 ("o desafio da semana 29 já está lançado"). Semana de [[wiki/concepts/module-pattern|module pattern]].

- [[wiki/sources/javascript-ninja-module-pattern]] (vídeo 01): a lib `DOM` em `DOM.js` com IIFE, carregada antes; `DOM is not defined`; `window.DOM = DOM` e `window.DOM` como parâmetro; a função `app` com `init`; variáveis do `init` sobem para o escopo de `app`.
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]] (vídeo 02): [[wiki/concepts/revealing-module-pattern|revealing module pattern]] com `getMessage` e `replaceCEP`; `window.app = app()`; [[wiki/concepts/closure-javascript|closure]] com nome. O curso vai passar das 30 aulas; testes anunciados.

## Semana 30

Numeração pelo desafio lançado no fim do vídeo 01 ("o desafio da semana de 30 já está lançado").

- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]] (vídeo 01): [[wiki/concepts/closure-javascript|closure]] como "escopo fechado"; `checkScope`; contador privado com IIFE; `element.style` em camelCase; `setAttribute('style')`; [[wiki/concepts/classlist-javascript|classList]] com `toggle` no clique. Design patterns e testes anunciados.

## Semana 31

Numeração pelo desafio lançado no vídeo 06 ("o desafio da semana 31, então, está lançado"); o vídeo 01 abre com "de número 31". Começa o projeto final (loja de carros) com correção individual. O vídeo 04 ("O objeto Date") veio com uma única legenda, sem a fala, e ficou de fora.

- [[wiki/sources/javascript-ninja-innerhtml]] (vídeo 01): projeto final; [[wiki/concepts/innerhtml|innerHTML]] como getter e setter; `textContent` literal; `+=` para manter o conteúdo (recria os nós).
- [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]] (vídeo 02): `textarea` → `innerHTML`; `<img onerror>` executa, `<script>` não; tratar no back-end; [[wiki/concepts/xss|XSS]].
- [[wiki/sources/javascript-ninja-insertadjacenthtml]] (vídeo 03): [[wiki/concepts/insertadjacenthtml|insertAdjacentHTML]] nas quatro posições; elemento vira `[object HTMLFormElement]`; `console.dir` e `outerHTML`.
- [[wiki/sources/javascript-ninja-objeto-date-propriedades-e-metodos]] (vídeo 05, gravado em 8/11/2015): [[wiki/concepts/objeto-date-javascript|Date]]: `Date.now`, conversões, `end - start` num `for`, getters (mês base zero). A aula diz 1980; a época é 1970.
- [[wiki/sources/javascript-ninja-objeto-math]] (vídeo 06): [[wiki/concepts/objeto-math-javascript|Math]]: `PI`, `abs`, `ceil`/`floor`/`round`, `sqrt`/`cbrt`, `max.apply`, `random`; desafio 31; "mais umas duas ou três aulas" (módulos e testes).

## Semana 32

Numeração pelo desafio lançado no vídeo 06 ("o desafio da semana 32"; a fala também diz "Semana de 22" duas vezes). A semana sai do navegador: o curso monta o back-end com [[wiki/entities/nodejs|Node]] e [[wiki/entities/express|Express]] para o Ajax ter com quem falar. Legendas muito ruins; passagens ambíguas ficaram literais.

- [[wiki/sources/javascript-ninja-ajax-revisao-e-introducao-a-api-rest]] (vídeo 01): revisão do [[wiki/concepts/xmlhttprequest|XHR]]; [[wiki/concepts/api-rest|API REST]] como URLs + verbos HTTP; Node, REPL e nodemon.
- [[wiki/sources/javascript-ninja-api-rest-com-express]] (vídeo 02): `npm install --save express`, `app.get`, `app.listen`; o primeiro erro, chamado de [[wiki/concepts/cors|CORS]], era falta de `http://` na URL.
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]] (vídeo 03): `app.use(cors())`, `/user/:username` com `req.params`, `res.json` e `res.status(404)`; aviso de que isso não vai para produção.
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]] (vídeo 04): XHR síncrono (terceiro parâmetro do `open`), `abort()` no `readyState` 2, POST com `setRequestHeader` e corpo em [[wiki/concepts/query-string|query string]]; o "limite de 256 caracteres" do GET não existe.
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]] (vídeo 05): `app.post`, `body-parser` e `req.body` ([[wiki/concepts/middleware]]); busca com `some` e `filter(...)[0]`.
- [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]] (vídeo 06): `users.push` em memória, POST repetido a cada recarga e checagem de duplicado; desafio 32 (salvar e consultar os carros do projeto final num back-end).

## Semana 33

Numeração pelo desafio lançado no vídeo 06 ("o desafio da semana 33"). A semana troca de assunto: testes. [[wiki/concepts/tdd|TDD]] com [[wiki/entities/mocha|Mocha]] e [[wiki/entities/chai|Chai]] sobre uma função `sum`, do primeiro vermelho à [[wiki/concepts/cobertura-de-codigo|cobertura]] com [[wiki/entities/istanbul|Istanbul]]. Legendas ruins nos nomes técnicos ("Mooca", "Shay", "Istambul", "DVD"/"BBB" para TDD/BDD); passagens ambíguas ficaram literais.

- [[wiki/sources/javascript-ninja-testes-introducao-ao-tdd]] (vídeo 01): introdução ao TDD; Mocha, describe e it.
- [[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]] (vídeo 02): Chai, --save-dev e o primeiro ciclo red-green-refactor.
- [[wiki/sources/javascript-ninja-red-green-blue]] (vídeo 03): baby steps e testes de erro.
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]] (vídeo 04): isNumber, refactor e testes como documentação.
- [[wiki/sources/javascript-ninja-tdd-style-assert]] (vídeo 05): assert do Node × asserções do Chai.
- [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]] (vídeo 06): hooks do Mocha, Istanbul e code coverage; desafio 33.

## Aula bônus

Depois da aula 33, "a última aula com um desafio do curso", uma aula bônus de seis vídeos encerra o curso, sem desafio. Juntos, os vídeos 01 a 04 são uma pequena unidade de performance: [[wiki/concepts/minificacao-de-codigo|minificação]] com o [[wiki/entities/uglifyjs|UglifyJS]] e [[wiki/concepts/source-map|source maps]]. Os vídeos 04 a 06 respondem dúvidas recorrentes dos alunos (ternário, `console.log` × `return`, objetos na memória) e fecham com ponto e vírgula, [[wiki/concepts/linter|linters]], livros, próximos passos e o certificado. Legendas ruins nos nomes técnicos ("free jazz" para UglifyJS, "Mengo" para mangle, "6 metros" para source maps); passagens ambíguas ficaram literais.

- [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]] (vídeo 01): métodos depreciados na MDN; ES6 não torna o ES5 obsoleto.
- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]] (vídeo 02): instalação do UglifyJS, output e compress.
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]] (vídeo 03): mangle, globais e código morto; o problema do debug.
- [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]] (vídeo 04): source maps e o uso correto do ternário.
- [[wiki/sources/javascript-ninja-diferencas-entre-console-log-e-return]] (vídeo 05): `console.log` não é retorno.
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]] (vídeo 06): objetos, garbage collector, ASI, linters, livros e encerramento.

## Key sources

- [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]]: aula 01, parte 2: variáveis e tipos de dados
- [[wiki/sources/javascript-ninja-operadores-aritmeticos]]: aula 02: operadores aritméticos
- [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]]: aula 03: igualdade e relacionais
- [[wiki/sources/javascript-ninja-funcoes]]: aula 04: funções; desafio da semana
- [[wiki/sources/javascript-ninja-operadores-logicos]]: semana 2, vídeo 01: operadores lógicos
- [[wiki/sources/javascript-ninja-operadores-unarios]]: semana 2, vídeo 02: operadores unários
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: semana 2, vídeo 03: estrutura léxica; "segunda aula"
- [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]]: semana 2, vídeo 04: instruções condicionais
- [[wiki/sources/javascript-ninja-tipos-de-dados-e-objetos]]: semana 3, vídeo 01: tipos de dados e objetos; "terceira aula"
- [[wiki/sources/javascript-ninja-metodos-de-objeto]]: semana 3, vídeo 02: métodos de objeto
- [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]]: semana 3, vídeo 03: revisão de métodos; desafio 3; fluxo de fork
- [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]]: semana 3, vídeo 03: métodos de objeto (continuação) e desafio 3
- [[wiki/sources/javascript-ninja-truthy-e-falsy]]: semana 4, vídeo 01: truthy e falsy; "quarta aula"
- [[wiki/sources/javascript-ninja-condicional-ternario]]: semana 4, vídeo 02: condicional ternário
- [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]]: semana 4, vídeo 03: escopo de variáveis e funções
- [[wiki/sources/javascript-ninja-retorno-de-funcoes-com-arrays-e-objetos]]: semana 5, vídeo 01: retorno de funções com arrays e objetos; "quinta aula"
- [[wiki/sources/javascript-ninja-parametros-de-funcoes-como-arrays-e-objetos]]: semana 5, vídeo 02: parâmetros de funções como arrays e objetos
- [[wiki/sources/javascript-ninja-operador-virgula-e-switch]]: semana 6, vídeo 01: operador vírgula e estrutura condicional switch
- [[wiki/sources/javascript-ninja-estrutura-de-repeticao-while]]: semana 6, vídeo 02: estrutura de repetição while; desafio 6
- [[wiki/sources/javascript-ninja-operador-modulo]]: semana 7, vídeo 01: operador módulo; anuncia arrays
- [[wiki/sources/javascript-ninja-arrays-propriedade-length]]: semana 7, vídeo 02: arrays e a propriedade length; anuncia métodos
- [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]]: semana 7, vídeo 03: método push e loop for
- [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]]: semana 8, vídeo 01: a importância de nomear funções; anuncia programação funcional
- [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]]: semana 8, vídeo 02: introdução à programação funcional; anuncia retorno de funções
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]]: semana 8, vídeo 03: funções que retornam funções; anuncia função como parâmetro
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]]: semana 8, vídeo 04: objeto e função como parâmetro; curso com umas 30 aulas
- [[wiki/sources/javascript-ninja-escopo-de-funcoes]]: semana 9, vídeo 01: escopo de funções; anuncia hoisting
- [[wiki/sources/javascript-ninja-hoisting]]: semana 9, vídeo 02: hoisting
- [[wiki/sources/javascript-ninja-iife]]: semana 9, vídeo 03: IIFE; desafios passam a vir dentro de IIFE
- [[wiki/sources/javascript-ninja-wrapper-objects]]: semana 10, vídeo 01: wrapper objects; construtores como conversores
- [[wiki/sources/javascript-ninja-typeof]]: semana 10, vídeo 02: typeof; validação de argumentos
- [[wiki/sources/javascript-ninja-lacos-loops]]: semana 11, vídeo 01: do...while, for e for...in
- [[wiki/sources/javascript-ninja-saltos]]: semana 11, vídeo 02: return, break e continue
- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: semana 12, vídeo 01: objetos mutáveis, referência, Object.prototype
- [[wiki/sources/javascript-ninja-object-create]]: semana 12, vídeo 02: Object.create, herança, hasOwnProperty
- [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]]: semana 12, vídeo 03: Object.keys, isPrototypeOf, JSON, push e pop
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: semana 12, vídeo 04: join, reverse e sort
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: semana 13, vídeo 01: toString, concat, unshift e shift
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: semana 13, vídeo 02: slice e splice
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: semana 13, vídeo 03: forEach, every e some
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: semana 13, vídeo 04: map, filter e encadeamento
- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: semana 14, vídeo 01: reduce e reduceRight
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: semana 14, vídeo 02: indexOf, lastIndexOf e isArray
- [[wiki/sources/javascript-ninja-js-no-browser]]: semana 15, vídeo 01: JS no browser; script no head × fim do body; externo e cache; global entre arquivos; IIFE
- [[wiki/sources/javascript-ninja-o-objeto-this]]: semana 15, vídeo 02: o objeto this; construtor com new; construtor sem new vaza para o window
- [[wiki/sources/javascript-ninja-objeto-arguments]]: semana 15, vídeo 03: objeto arguments; desafio da semana 15
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: semana 16, vídeo 01: use strict; variável sem var; IIFE com a diretiva
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: semana 16, vídeo 02: with e this === undefined no modo estrito
- [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]: semana 16, vídeo 03: delete; propriedades e parâmetros duplicados no modo estrito
- [[wiki/sources/javascript-ninja-objeto-string]]: semana 16, vídeo 04: objeto String; length, charAt, concat, indexOf, replace, slice, split
- [[wiki/sources/javascript-ninja-objeto-string-parte-2]]: semana 16, vídeo 05: substring, caixa alta/baixa, métodos encadeados; desafio 16
- [[wiki/sources/javascript-ninja-regex-parte-1]]: semana 17, vídeo 01: regex parte 1; literais, match, flags g e i
- [[wiki/sources/javascript-ninja-regex-parte-2]]: semana 17, vídeo 02: regex parte 2; \w, \d, classes, intervalos
- [[wiki/sources/javascript-ninja-regex-parte-3]]: semana 17, vídeo 03: regex parte 3; replace, $1, função; desafio 17
- [[wiki/sources/javascript-ninja-continuacao-de-regex]]: semana 18, vídeo 01: continuação de regex
- [[wiki/sources/javascript-ninja-regex-negacao]]: semana 18, vídeo 02: regex, negação
- [[wiki/sources/javascript-ninja-regex-repetidores]]: semana 18, vídeo 03: regex, repetidores
- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: semana 19, vídeo 01: outros símbolos da regex
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: semana 19, vídeo 02: métodos de string com regex
- [[wiki/sources/javascript-ninja-objeto-regexp]]: semana 19, vídeo 03: o objeto RegExp; desafio 19
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: semana 20, vídeo 01: parâmetros da IIFE, window, alert, with, prompt e if de uma linha
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: semana 20, vídeo 02: confirm, document, árvore do DOM e getElement(s)By*
- [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]]: semana 20, vídeo 03: getElementsByName, coleções vivas, querySelector e querySelectorAll
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: semana 20, vídeo 04: formulários (value, GET) e eventos (addEventListener, preventDefault); desafio 20
- [[wiki/sources/javascript-ninja-sync-vs-async]]: semana 21, vídeo 01: sync vs async; thread única, bloqueio, event loop e callback de evento
- [[wiki/sources/javascript-ninja-settimeout]]: semana 21, vídeo 02: setTimeout, setInterval e setTimeout recursivo com condição de parada
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: semana 21, vídeo 03: setTimeout recursivo × setInterval, clearTimeout/clearInterval, data-js; desafio 21
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]]: semana 22, vídeo 01: length, name, toString e call
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]]: semana 22, vídeo 02: argumentos no call, null como this e apply
- [[wiki/sources/javascript-ninja-prototype]]: semana 22, vídeo 03: prototype em construtores, protótipo vivo e ordem de leitura
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: semana 22, vídeo 04: array-like, métodos emprestados com call e EditorConfig; desafio 22
- [[wiki/sources/javascript-ninja-debug-parte-1]]: semana 23, vídeo 01: debug, parte 1 (console, Network, breakpoints)
- [[wiki/sources/javascript-ninja-debug-parte-2]]: semana 23, vídeo 02: debug, parte 2 (reduce passo a passo, console na pausa)
- [[wiki/sources/javascript-ninja-debug-parte-3]]: semana 23, vídeo 03: debug, parte 3 (step into/out, API de console, debugger)
- [[wiki/sources/javascript-ninja-debug-parte-4]]: semana 23, vídeo 04: debug, parte 4 (console.time, console.table); desafio 23
- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: semana 25, vídeo 01: scripts e eventos inline, void, eventos da MDN
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: semana 25, vídeo 02: useCapture e a função on
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: semana 25, vídeo 03: listeners cumulativos, removeEventListener, eventos de formulário; desafio 25
- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]: JavaScript Ninja, semana 26, vídeo 01: o que é DOM; parentNode, childNodes, first/lastChild, siblings
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]: JavaScript Ninja, semana 26, vídeo 02: nodeType, nodeValue, nodeName; Can I Use
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]: JavaScript Ninja, semana 26, vídeo 03: children, propriedades só de elementos, childElementCount, hasAttribute(s)
- [[wiki/sources/javascript-ninja-dom-metodos-parte-1]]: JavaScript Ninja, semana 26, vídeo 04: appendChild, insertBefore, cloneNode, hasChildNodes
- [[wiki/sources/javascript-ninja-dom-metodos-parte-2]]: JavaScript Ninja, semana 26, vídeo 05: removeChild, replaceChild, createTextNode, createElement
- [[wiki/sources/javascript-ninja-dom-atributos]]: JavaScript Ninja, semana 26, vídeo 06: className, getAttribute, setAttribute, parseFloat/parseInt
- [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]]: JavaScript Ninja, semana 27, vídeo 01: DOMContentLoaded e load
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: copiar arrays; toString.call
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]: JavaScript Ninja, semana 28, vídeo 02: onreadystatechange, readyState 0 a 4 e status
- [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]]: JavaScript Ninja, semana 28, vídeo 03: isRequestOk, responseText com JSON.parse e responseXML
- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]: JavaScript Ninja, semana 28, vídeo 04: SyntaxError do JSON.parse, throw e try/catch
- [[wiki/sources/javascript-ninja-module-pattern]]: semana 29, vídeo 01: module pattern (lib DOM em arquivo, window.DOM, função app)
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: semana 29, vídeo 02: revealing module pattern e closure; desafio 29
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: semana 30, vídeo 01: closure e manipulação de CSS
- [[wiki/sources/javascript-ninja-innerhtml]]: JavaScript Ninja, semana 31, vídeo 01: innerHTML como getter e setter
- [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]]: JavaScript Ninja, semana 31, vídeo 02: innerHTML e XSS
- [[wiki/sources/javascript-ninja-insertadjacenthtml]]: JavaScript Ninja, semana 31, vídeo 03: insertAdjacentHTML e outerHTML
- [[wiki/sources/javascript-ninja-objeto-date-propriedades-e-metodos]]: JavaScript Ninja, semana 31, vídeo 05: objeto Date
- [[wiki/sources/javascript-ninja-objeto-math]]: JavaScript Ninja, semana 31, vídeo 06: objeto Math; desafio 31
- [[wiki/sources/javascript-ninja-ajax-revisao-e-introducao-a-api-rest]]: JavaScript Ninja, semana 32, vídeo 01: revisão do XHR e introdução a API REST
- [[wiki/sources/javascript-ninja-api-rest-com-express]]: JavaScript Ninja, semana 32, vídeo 02: API REST com Express e app.get
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]]: JavaScript Ninja, semana 32, vídeo 03: cors(), req.params e status 404
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]]: JavaScript Ninja, semana 32, vídeo 04: XHR síncrono, abort e POST
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser, some e filter
- [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]]: JavaScript Ninja, semana 32, vídeo 06: cadastro em memória; desafio 32
- [[wiki/sources/javascript-ninja-testes-introducao-ao-tdd]]: JavaScript Ninja, semana 33, vídeo 01: introdução ao TDD; Mocha, describe e it
- [[wiki/sources/javascript-ninja-escrevendo-os-primeiros-testes]]: JavaScript Ninja, semana 33, vídeo 02: Chai, --save-dev e o primeiro ciclo red-green-refactor
- [[wiki/sources/javascript-ninja-red-green-blue]]: JavaScript Ninja, semana 33, vídeo 03: baby steps e testes de erro
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: isNumber, refactor e testes como documentação
- [[wiki/sources/javascript-ninja-tdd-style-assert]]: JavaScript Ninja, semana 33, vídeo 05: assert do Node × asserções do Chai
- [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]: JavaScript Ninja, semana 33, vídeo 06: hooks do Mocha, Istanbul e code coverage; desafio 33
- [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]]: JavaScript Ninja, aula bônus, vídeo 01: métodos depreciados; ES6 não torna o ES5 obsoleto
- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]: JavaScript Ninja, aula bônus, vídeo 02: UglifyJS: instalação, output e compress
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: JavaScript Ninja, aula bônus, vídeo 03: mangle, globais e código morto
- [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]]: JavaScript Ninja, aula bônus, vídeo 04: source maps e o uso correto do ternário
- [[wiki/sources/javascript-ninja-diferencas-entre-console-log-e-return]]: JavaScript Ninja, aula bônus, vídeo 05: console.log × return
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: objetos, garbage collector, ASI, linters, livros; encerramento do curso
