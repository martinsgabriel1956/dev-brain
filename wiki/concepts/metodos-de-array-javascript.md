---
type: concept
title: "Métodos de array em JavaScript (forEach, map, filter, reduce...)"
aliases: ["forEach", "map", "filter", "reduce", "find", "some", "every", "métodos de array", "array methods", "pop", "push"]
date_created: 2026-11-16
date_updated: 2026-12-04
source_count: 26
tags: [javascript, array, foreach, map, filter, reduce, callback, imutabilidade]
skill: lang-dynamic
status: stub
---

# Métodos de array em JavaScript

Métodos de `Array.prototype` que recebem um callback `(item, índice, array)` e percorrem o array sem índice manual ([[wiki/concepts/callback-javascript]]). `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array

> No FrontPUSH, a lista "Filter, map, Index" do slide de pré-requisitos do React ([[wiki/sources/frontpush-o-que-preciso-saber-de-javascript-antes-do-react]]) cita "Index", que não é método: os candidatos são `indexOf` e `findIndex`.

## Os principais

| Método | Devolve | Uso |
|---|---|---|
| `forEach(fn)` | `undefined` | efeito para cada item (log, DOM) |
| `map(fn)` | array novo, mesmo tamanho | transformar cada item (o retorno de `fn`) |
| `filter(fn)` | array novo, só os que passam | filtrar por condição (truthy) |
| `find(fn)` / `findIndex(fn)` | o primeiro item (ou índice) | buscar um |
| `some(fn)` / `every(fn)` | booleano | algum / todos passam |
| `reduce(fn, inicial)` | um valor | somar, agrupar, montar objeto |

`forEach`, `map`, `filter` e `reduce` não alteram o array original. Já `push`, `pop`, `shift`, `unshift`, `splice`, `sort` e `reverse` mudam o array no lugar; `toSorted`, `toReversed` e `toSpliced` (ES2023) são as versões que devolvem cópia ([[wiki/concepts/imutabilidade]]).

## Armadilhas

- `map` com chaves e sem `return` devolve um array de `undefined` ([[wiki/concepts/arrow-functions]]).
- `forEach` não para com `break` e não espera `await`; para isso, `for...of` ([[wiki/concepts/estruturas-de-repeticao-javascript]]).
- `const x = arr.forEach(...)` é sempre `undefined`.
- Encadear é comum: `pedidos.filter(p => p.pago).map(p => p.total)`.

## No React

Listas viram JSX com `map`, cada elemento com `key` estável; `forEach` não serve porque não devolve nada ([[wiki/entities/react]]). Atualizar estado com cópia (`[...lista, novo]`, `lista.filter(...)`) em vez de `push`.

Relacionado: [[wiki/concepts/array]], [[wiki/concepts/funcoes-javascript]].

## No FrontPUSH

Em [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]], [[wiki/entities/nasser|Násser]] mostra o `forEach` (item, índice, array, "o que importa é a ordem") e o `map`, que "devolve um array modificado, enquanto o forEach não devolve nada", juntando `marcas` e `carros` pela posição. Na [[wiki/sources/frontpush-arrays-e-loops-for-while-javascript|aula 06]], `pop`, `push` e `length`.

## No JStack, aula 06

Em [[wiki/sources/jstack-controller-de-usuarios-e-sistema-de-rotas]], `routes.find(routeObject => ...)` devolve o primeiro objeto de rota que casa método e caminho, ou `undefined`; o `if (route)` decide entre chamar o handler e responder 404.

## No JavaScript Ninja, semana 7, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-propriedade-length]], o fecho anuncia "o método do array" para o vídeo seguinte; até aqui o curso só usou a propriedade `length`.

## No JavaScript Ninja, semana 7, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]], o primeiro método do curso é o `push`: "push significa empurrar", adiciona no fim e "já retorna o length do array" (de 6 para 7). Entra qualquer valor: objeto, `null`, outro array, função. A aula não diz que ele muda o array no lugar nem que aceita vários argumentos; um array empurrado vira um item só (para espalhar, `push(...outro)` ou `concat`).

## No JavaScript Ninja, semana 8, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]], o curso mostra função como parâmetro com uma `showFunction` própria, antes dos métodos de array que usam isso. `[external]` `map`, `filter`, `forEach` e `reduce` são funções de ordem superior: `[1, 2, 3].map(function dobro(x) { return x * 2 })` dá `[2, 4, 6]` (verificado) ([[wiki/concepts/funcao-de-ordem-superior]]).

## No JavaScript Ninja, semana 12, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]], `push` "coloca no final" e `pop` "remove do final" e "vai retornar o item que ele está removendo" (`var last = array.pop()`). `[external]` `push` devolve o novo `length`, não o array (verificado), e `pop` num array vazio dá `undefined`; os dois mutam no lugar.

## No JavaScript Ninja, semana 12, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]], `join(separador)` (vírgula por padrão), `reverse` e `sort`. A aula avisa que os dois últimos "têm efeito colateral". `[external]` O `sort` sem comparador compara strings por unidade UTF-16: `[10, 9, 1, 100].sort()` dá `[1, 10, 100, 9]` (verificado). Números pedem `(a, b) => a - b`, e texto em português pede `localeCompare(b, 'pt-BR')`. As versões sem mutação são `toSorted` e `toReversed` (ES2023, verificado no Node 22).

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], `toString` (o `join()` sem separador), `concat`, `unshift` e `shift`. Resumo da aula: `push` no fim, `unshift` no começo, `pop` tira do fim, `shift` do começo. `[external]` `unshift` devolve o novo `length` e aceita vários itens (`[1].unshift(-2, -1)` deixa `[-2, -1, 1]`, verificado); `shift` devolve o removido. `concat` faz cópia rasa e espalha um nível dos arrays passados; o equivalente moderno é `[...a, ...b]`.

## No JavaScript Ninja, semana 13, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-slice-e-splice]], `slice` e `splice`: "a diferença [...] não é somente o pezinho". `slice(1, 4)` em `[1..5]` dá `[2, 3, 4]`; `splice(1, 3)` remove três a partir do índice 1; `splice(1, 0, 'a')` insere sem remover; `splice(1, 4, 2, 3, 4)` substitui. `[external]` `splice(1, undefined)` não remove nada, ao contrário de `splice(1)` (verificado); `toSpliced` (ES2023) é a versão sem mutação.

## No JavaScript Ninja, semana 13, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-foreach-every-some]], os primeiros métodos com callback do curso: `forEach` (item, índice, array; "para substituir o for"), `every` ("um predicado do array", true se todos passam) e `some` (true se pelo menos um passa). `[external]` `every` e `some` param no primeiro resultado que decide (verificado: `every(i => i < 5)` roda até o 5); com array vazio, `every` dá `true` e `some` dá `false`.

## No JavaScript Ninja, semana 13, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-map-e-filter]], `map` ("exatamente como o método forEach", mas devolve o array novo) e `filter` (só os itens em que a função dá true), e o encadeamento `map(item => item + 10).filter(item => item > 13)`, que dá `[14, 15]`. `[external]` `map` sem `return` dá `undefined` em cada posição; `['1', '2', '3'].map(parseInt)` dá `[1, NaN, NaN]` (verificado).

## No JavaScript Ninja, semana 14, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]], `reduce` (callback com acumulado, atual, índice e array; valor inicial opcional) soma `[1..5]` em 15 e concatena letras num nome; `reduceRight` faz o mesmo da direita para a esquerda. `[external]` `[].reduce(fn)` sem inicial lança `TypeError`, e com objetos o inicial evita `'[object Object]3'` (verificado).

## No JavaScript Ninja, semana 14, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]], os primeiros métodos de busca do curso, que recebem um valor em vez de função: `indexOf(valor, início)` (primeira ocorrência ou -1), `lastIndexOf` (procura do fim, devolve o índice normal) e `Array.isArray`, que é do construtor. `[external]` `indexOf` usa `===` e não acha `NaN`; `includes` acha (verificado).

## No JavaScript Ninja, semana 15, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-arguments]], o `arguments` "funciona como array, mas ele não é um array": índice e `length`, sem `map` nem `forEach`. `[external]` `Array.isArray(arguments)` é `false`; `Array.from(arguments)` ou `Array.prototype.slice.call(arguments)` convertem (verificado no Node 22) ([[wiki/concepts/arguments-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], os métodos de string com o mesmo nome dos de array: `length`, `concat`, `indexOf`/`lastIndexOf` e `slice` funcionam "como no Array". `split` transforma a string em array, e `join` (semana 12) volta: `'Fernando'.split('n').join('z')` substitui todas as ocorrências ([[wiki/concepts/metodos-de-string-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 05 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string-parte-2]], o encadeamento ganha nome: "métodos encadeados", porque cada método "retorna também" um valor com métodos. Vale para o `map(...).filter(...)` da semana 13 e o `split(...).join(...)` da semana 16 ([[wiki/concepts/encadeamento-de-metodos]]).

## No JavaScript Ninja, semana 19, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]], o `split` (método de string) é a porta de entrada para os métodos de array: quebra o CPF com `/\D/` e devolve um array de grupos de números. `[external]` O caminho inverso é `join`; o segundo argumento do `split` limita o número de itens.

## No JavaScript Ninja, semana 20, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]], a HTMLCollection não tem métodos de array; usá-los nela fica para "mais pra frente". `[external]` `Array.from(colecao).map(e => e.tagName)` funciona (verificado no navegador); a NodeList do `querySelectorAll` já traz `forEach` ([[wiki/concepts/htmlcollection-e-nodelist]]).

## No JavaScript Ninja, semana 22, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-array-like-e-editorconfig]], dois detalhes: o segundo argumento de `forEach`/`map`/`filter` é o `this` do callback, e os métodos são genéricos o bastante para rodar sobre [[wiki/concepts/array-like-javascript|array-likes]] com `Array.prototype.forEach.call(arguments, ...)` e `reduce.call`.

## No JavaScript Ninja, semana 23, vídeos 01 e 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-debug-parte-1]] e [[wiki/sources/javascript-ninja-debug-parte-2]], o `reduce` vira o exemplo de debug: `Array.prototype.reduce.call(arguments, fn)` sem valor inicial, com breakpoint dentro do callback. Com `(1, 21, 32, 4)` o callback recebe (1, 21), (22, 32) e (54, 4), e o resultado é 58 (verificado no Node 22). "Quando você não passa esse valor, [...] ele utiliza os dois primeiros itens do array."

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], `slice(início, fim)` "não me traz o último índice"; sem o segundo argumento vai até o final; `slice()` ou `slice(0)` copia o array. `map` retornando o próprio item também copia, mas pede uma função.

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]], a API checa se o usuário existe com `users.some(...)` (booleano) e depois o devolve com `users.filter(...)[0]`, que é o `find` do ES2015. Um teste errado (`users.username` em vez de `user.username`) dá `false` até o `console.log` no servidor mostrar o engano.

## Key sources

- [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]]: FrontPUSH, JavaScript aula 07: forEach, map e a diferença entre os dois
- [[wiki/sources/jstack-controller-de-usuarios-e-sistema-de-rotas]]: find na tabela de rotas
- [[wiki/sources/frontpush-o-que-preciso-saber-de-javascript-antes-do-react]]: FrontPUSH, React aula 02: filter, map, "index" e forEach para exibir JSON; "index" não existe (indexOf/findIndex ou 2º parâmetro do map)
- [[wiki/sources/javascript-ninja-arrays-propriedade-length]]: JavaScript Ninja, semana 7, vídeo 02: anuncia os métodos de array
- [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]]: JavaScript Ninja, semana 7, vídeo 03: push adiciona no fim e devolve o length
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]]: JavaScript Ninja, semana 8, vídeo 04: função como parâmetro antes de map/filter
- [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]]: JavaScript Ninja, semana 12, vídeo 03: push e pop; o que cada um devolve
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: JavaScript Ninja, semana 12, vídeo 04: join, reverse e sort; comparador e toSorted
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: toString, concat, unshift e shift; o que cada um devolve
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: JavaScript Ninja, semana 13, vídeo 02: slice e splice; splice(1) × splice(1, undefined); toSpliced
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: JavaScript Ninja, semana 13, vídeo 03: forEach, every e some; curto-circuito e array vazio
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: JavaScript Ninja, semana 13, vídeo 04: map, filter e encadeamento; map(parseInt)
- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: JavaScript Ninja, semana 14, vídeo 01: reduce e reduceRight; acumulador e valor inicial
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: JavaScript Ninja, semana 14, vídeo 02: indexOf, lastIndexOf e Array.isArray
- [[wiki/sources/javascript-ninja-objeto-arguments]]: JavaScript Ninja, semana 15, vídeo 03: arguments é array-like, sem métodos de array
- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: métodos homônimos em string; split e join
- [[wiki/sources/javascript-ninja-objeto-string-parte-2]]: JavaScript Ninja, semana 16, vídeo 05: métodos encadeados
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: JavaScript Ninja, semana 19, vídeo 02: split com regex gera o array
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: métodos de array em HTMLCollection exigem conversão
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: thisArg e métodos emprestados com call
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: sum com reduce emprestado como exemplo de debug
- [[wiki/sources/javascript-ninja-debug-parte-2]]: JavaScript Ninja, semana 23, vídeo 02: reduce sem valor inicial acompanhado no depurador
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: slice e map para copiar array
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser e some/filter

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-10-funcoes-de-array]]: os métodos "recebem uma função" e a executam em cada elemento; `map(num => num * 2)` devolve array novo e não toca o original. `[external]` A aula lista `sort` junto, sem avisar que ele **muta** o array (verificado: `a.sort() === a`); a versão sem mutação é `toSorted` (ES2023). Na aula 07 ([[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]), `filter` sobre o array criado pelo rest: `(...args) => args.filter(el => el === 1)`.

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-10-funcoes-de-array]]
- [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]
