---
type: concept
title: "Array"
aliases: ["vetor", "lista indexada", "indexed array"]
date_created: 2026-06-01
date_updated: 2026-12-01
source_count: 39
tags: [cs-fundamentals, estruturas-de-dados, array, performance, big-o]
skill: cs-fundamentals
status: draft
---

# Array

Coleção **ordenada** de elementos onde cada item ocupa uma posição numérica chamada **índice**. A contagem começa em zero — o primeiro elemento está na posição 0, o segundo na posição 1, e assim por diante.

## Operações e Complexidade

| Operação | Complexidade | Por quê |
|---|---|---|
| Acesso por índice | **O(1)** | Posição conhecida — vai diretamente |
| Busca por valor | O(n) | Percorre um por um até encontrar |
| Inserção no final | O(1) amortizado | Sem deslocamento |
| Inserção no meio | **O(n)** | Todos os elementos seguintes se deslocam |
| Remoção no meio | **O(n)** | Idem — deslocamento obrigatório |

## Ponto Forte

Acesso por índice em tempo constante. Você sabe exatamente onde o elemento está — sem busca.

```python
usuarios[9]  # acessa o 10º usuário diretamente — O(1)
```

## Ponto Fraco

Inserir ou remover no meio é caro. Remover o elemento da posição 3 de um array com 1 milhão de elementos exige deslocar todos os ~999.997 elementos seguintes.

## Quando Usar

- A ordem importa e você acessa por posição
- Você vai iterar por todos os elementos em sequência
- O tamanho é previsível e relativamente fixo
- Leituras são muito mais frequentes que inserções no meio

## Quando Não Usar

- Você busca elementos por atributo (use [[hashmap]])
- Você insere ou remove no meio com frequência (considere linked list)
- Você precisa de estrutura FIFO/LIFO (use [[fila]] ou [[pilha]])

## Analogia

Uma fila de pessoas num show. Você sabe que a 10ª pessoa está na posição 9. Para acessar, vai direto — sem percorrer.

## Relação com outros conceitos

- [[hashmap]] — alternativa quando a busca é por atributo, não por posição
- [[algoritmos-e-estruturas-de-dados]] — array é a estrutura mais básica da sequência de aprendizado
- [[wiki/concepts/algoritmos-de-busca]] — array ordenado é pré-requisito obrigatório de binary search; array não ordenado permite só busca linear
- [[wiki/concepts/two-pointer]] — técnica que navega dois índices do mesmo array sem recriá-lo

## Uso: remontar pacotes

[[wiki/concepts/remontagem-de-pacotes-fora-de-ordem]]: array pré-alocado com o total de pedaços, indexado pela sequência ([[wiki/sources/icmp-browser-navegar-na-internet-via-ping-go-michel-leonardo]]).

## Na NLW #1, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] explica array (vetor) para iniciantes como "uma coleção de dados", uma caixa de bolinhas, que pode misturar strings, number e objeto; acesso por posição a partir de 0 ("a posição que vai de 0 até o número 3, apesar de ter 4 elementos"). A resposta de estados do IBGE é um array de 27 objetos.

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] guarda os itens de coleta selecionados em `let selectedItems = []`, com três métodos:
- **`findIndex`:** recebe uma função que devolve verdadeiro ou falso e retorna o índice ou `-1` ("não existe nenhum item na lista").
- **`filter`:** monta "um novo array" só com os itens para os quais a função devolve `true`.
- **`push`:** adiciona no fim.

O array vai para um `input hidden` e vira o texto `4,6,2`.

## Na NLW #1, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] passa um array de valores para os placeholders `?` do INSERT e recebe de volta `rows`, sempre um array, mesmo com um registro. `rows.length` dá o total de pontos. Lembra que o array JavaScript aceita vírgula no fim, "o que eu não posso ter é no SQL".

## Na NLW #2, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]], `querySelectorAll('input')` devolve uma NodeList, parecida com um array: posições a partir de 0 ("eu não sei porquê"), acesso por `fields[0]` e `forEach` para repetir em vez de escrever 20 linhas iguais.

## Na NLW #2, dia 4 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]], os professores são "um objeto dentro de uma lista de objetos"; `profs.push(data)` ("push significa empurrar") adiciona, `Object.keys(data).length` diz se o objeto tem chaves e `subjects[+n - 1]` corrige o índice que começa em 0.

## Na NLW #2, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]], `map` x `forEach`: o `map` monta "um novo array" com os retornos, e o segundo argumento "é a posição do array". É usado para os `db.run` dos horários e para casar `weekday[index]` com `time_from[index]`. No fim, um `proffys.map` só muda os objetos, que é trabalho de `forEach`.

## Arrays no Sass (FrontPUSH)

Em [[wiki/sources/frontpush-for-while-each-sass]]: "o que é um array? Literalmente é um vetor com vários valores dentro". No Sass, listas (`40px, 50px, 80px`) e mapas, percorridos com `@each` ([[wiki/concepts/loops-sass]]).

## No FrontPUSH, módulo de JavaScript, aula 06 (Násser)

Em [[wiki/sources/frontpush-arrays-e-loops-for-while-javascript]], o array é "uma variável com vários compartimentos" e o índice é a gaveta de um armário que "sempre começa com 0". Aninhado: `frutas[4][1]`. Métodos: `pop` (remove e devolve o último), `push` (adiciona no fim; devolve o novo tamanho) e `length`. `frutas[4]` fora do intervalo dá `undefined`, sem erro. Percorrer com `i <= 5` em cinco itens lê um `undefined`; a aula chega a `i < frutas.length`. `typeof` dá `'object'`; `Array.isArray` distingue.

Em [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]], a continuação: `forEach` percorre "sem você ficar pensando em índice", e `map` devolve um array novo, usado para juntar `marcas` e `carros` pela posição ([[wiki/concepts/metodos-de-array-javascript]]).

Em [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]], `const [marca1, marca2, marca3, marca4] = carros` pega as marcas por posição: "array, colchetes". Também existem pulo (`[a, , c]`), resto (`[a, ...resto]`) e valor padrão ([[wiki/concepts/desestruturacao-javascript]]).

## No JavaScript Ninja, aula 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]], o array é "uma lista de valores" com índice a partir de 0 (`numeros[3]` dá `4`), e "no JavaScript não existem arrays [...] eles nada mais são do que objetos". `[external]` Arrays são objetos com índices como chaves (`numeros['3']` funciona), mas especiais: `length` automático e `Array.prototype`. Ver [[wiki/concepts/notacao-de-ponto-e-colchetes]].

## No JavaScript Ninja, semana 5, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-retorno-de-funcoes-com-arrays-e-objetos]], o array é o jeito de uma função devolver mais de um valor: `return [1, 2, 3]` e o índice direto na chamada (`f()[2]` traz 3; índice inexistente, `undefined`).

## No JavaScript Ninja, semana 7, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operador-modulo]], o vídeo anuncia arrays para o seguinte: "na verdade não existem arrays de verdade [...] são objetos disfarçados". `[external]` `typeof []` dá `'object'`; `Array.isArray` distingue ([[wiki/concepts/objetos-javascript]]).

## No JavaScript Ninja, semana 7, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-propriedade-length]], o array é "um tipo de objeto JavaScript" embutido, com propriedades e métodos próprios, e `length` dá "a quantidade de itens". O exemplo mistura string, `null`, `true`, objeto e função, e é percorrido de trás para frente com `qtd = array.length` e `array[--qtd]`. `[external]` `length` é o maior índice mais 1, não uma contagem: num array com buracos os dois diferem, e atribuir a `length` corta o array.

## No JavaScript Ninja, semana 7, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]], o array cresce com `push` em vez de ser reescrito, e guarda tipos misturados: objeto `{ carro: 'BMW' }`, outro array ("a chave 5"), `null` e uma função `soma`, chamada pelo índice (`array[7](1, 2)` dá 3). `[external]` `arr[arr.length] = x` também acrescenta no fim.

## No JavaScript Ninja, semana 10, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-typeof]], `typeof []` dá `'object'`; para saber "se é realmente um array, você precisa fazer outros tipos de teste". O teste é `Array.isArray(x)` `[external]`, verificado. Somar array com objeto (`{} + []`) dá a string `'[object Object]'`.

## No JavaScript Ninja, semana 11, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-lacos-loops]], o acesso `car[prop]` é chamado de "formato de array". O [[wiki/concepts/for-in-javascript|for...in]] aparece só com objeto; em array ele daria índices como string e chaves de `Array.prototype` (verificado).

## No JavaScript Ninja, semana 11, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-saltos]], `for (var i = 0; i < array.length; i++)` num array de dez itens, com `break` para sair cedo ("você não precisa testar todos") e `continue` para pular um índice. A demo imprime `i`, não `array[i]`. Num `forEach`, `break` é `SyntaxError` e `return` só pula a volta (verificado); para parar cedo, `some` ou `find`.

## No JavaScript Ninja, semana 12, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]], `arr[12] = 12` num array de três itens cria "espaços em branco": `length` 13 e nove buracos (`<9 empty items>`, `11 in arr` falso, verificado), um *array esparso* `[external]`. Para o fim, `push`; `pop` tira o último e devolve o item ([[wiki/concepts/metodos-de-array-javascript]]).

## No JavaScript Ninja, semana 12, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]], `join`, `reverse` e `sort` separados pelo efeito colateral: `join` devolve uma string e deixa o array intacto, `reverse` e `sort` mudam o original ("modificou o array principal"). `[external]` Os dois devolvem o próprio array (`arr.sort() === arr`, verificado); `toSorted` e `toReversed` (ES2023) devolvem cópia.

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], o curso volta a dizer que arrays são "objetos disfarçados" e mostra `toString` (igual ao `join()`, sem colchetes, não muta), `concat` (array novo, o original intacto), `unshift` (adiciona no começo, devolve o `length`) e `shift` (remove o primeiro, devolve o item). `[external]` O `concat` espalha os arrays passados como argumento, mas só um nível: `[6].concat([7],[[12,13]])` dá `[6,7,[12,13]]` (verificado); para achatar, `flat()`.

## No JavaScript Ninja, semana 13, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-slice-e-splice]], `slice(início, fim)` devolve um pedaço num array novo (o fim não entra, negativo conta do fim) e `splice(início, quantos, ...itens)` remove e insere no próprio array, devolvendo os removidos. Todas as demos da aula batem no Node 22.

## No JavaScript Ninja, semana 13, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-foreach-every-some]], `forEach` percorre o array com uma função (item, índice, array), e `every`/`some` testam se todos ou algum item passam num predicado. `[external]` `forEach` pula buracos e não visita itens adicionados durante a volta (verificado).

## No JavaScript Ninja, semana 13, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-map-e-filter]], `map` devolve um array novo do mesmo tamanho e `filter` um array só com os itens que passam; o original fica intacto. `[external]` `map` mantém buracos e `filter` os remove (verificado).

## No JavaScript Ninja, semana 14, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]], `reduce` e `reduceRight` reduzem o array a um valor sem alterá-lo. `[external]` `reduce` pula buracos: `[1, , 3]` soma 4 (verificado).

## No JavaScript Ninja, semana 14, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]], `indexOf`/`lastIndexOf` localizam um item pelo valor e `Array.isArray` testa se algo é array, já que `typeof []` dá `'object'`. `[external]` `indexOf` pula buracos: `[1, , 3].indexOf(undefined)` dá -1 (verificado).

## No JavaScript Ninja, semana 19, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]], `split` com regex "vai converter esse cara num array": `split(/\D/)` deixa no array só os grupos de dígitos do CPF; e `match` com `g` devolve o array de matches.

## No JavaScript Ninja, semana 20, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]], `getElementsByClassName` "vai me gerar um array, tecnicamente falando. Ele não é um array, ele é uma HTMLCollection". `[external]` `Array.isArray` dá `false` (verificado no navegador); `Array.from` converte ([[wiki/concepts/htmlcollection-e-nodelist]]).

## Key sources

- [[wiki/sources/estruturas-de-dados-pratica-array-hashmap-fila-pilha-arvore]]
- [[wiki/sources/10-conceitos-fundamentais-computacao]]
- [[wiki/sources/estruturas-de-dados-algoritmos-big-o-como-escolher]] — array citado como estrutura de partida para sentir a diferença entre acesso direto, varredura e deslocamento
- [[wiki/sources/binary-search-em-5-minutos]] — array ordenado como pré-condição para trocar O(n) por O(log n)
- [[wiki/sources/resolvendo-3-problemas-classicos-entrevista-coding-dsa]] — Longest Consecutive Sequence: transformar array em hash set para checar membership em O(1) em vez de O(n)
- [[wiki/sources/busca-linear-e-binaria-giovana]] — indexação começa em 0 e vai até `length - 1`; array ordenado como pré-condição da busca binária
- [[wiki/sources/como-ficar-bom-em-leetcode]] — array como primeira estrutura da lista essencial; base de [[wiki/concepts/two-pointer|two pointer]] e [[wiki/concepts/sliding-window|sliding window]]
- [[wiki/sources/ordenacao-selection-quicksort-bubble-sort-live-coding]] — arrays e listas como pré-requisito declarado para os algoritmos de ordenação; Quicksort particiona o array em subarrays a cada chamada
- [[wiki/sources/icmp-browser-navegar-na-internet-via-ping-go-michel-leonardo]] — array para reordenar pacotes
- [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]]: coleção de dados, índice a partir de 0
- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: findIndex, filter e push na seleção de itens
- [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]]: values do INSERT, rows e length
- [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]]: NLW #2, dia 3: NodeList, índice 0 e forEach
- [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]]: NLW #2, dia 4: array de objetos, push, Object.keys
- [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]]: NLW #2, dia 5: map com index, map x forEach
- [[wiki/sources/frontpush-for-while-each-sass]]: listas e mapas do Sass com `@each`
- [[wiki/sources/frontpush-arrays-e-loops-for-while-javascript]]: FrontPUSH, JavaScript aula 06: índice como gaveta, aninhado, pop/push/length
- [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]]: FrontPUSH, JavaScript aula 07: forEach e map
- [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]]: FrontPUSH, JavaScript aula 18: desestruturação de array
- [[wiki/sources/frontpush-o-que-preciso-saber-de-javascript-antes-do-react]]: FrontPUSH, React aula 02: arrays porque o JSON das APIs é "objetos e arrays"
- [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]]: JavaScript Ninja, aula 01: lista indexada a partir de 0; "arrays são objetos"
- [[wiki/sources/javascript-ninja-retorno-de-funcoes-com-arrays-e-objetos]]: JavaScript Ninja, semana 5, vídeo 01: função retorna array para devolver vários valores; `f()[0]`
- [[wiki/sources/javascript-ninja-parametros-de-funcoes-como-arrays-e-objetos]]: JavaScript Ninja, semana 5, vídeo 02: array como argumento; `arg[1]` dentro da função; literal direto na chamada
- [[wiki/sources/javascript-ninja-operador-modulo]]: JavaScript Ninja, semana 7, vídeo 01: anuncia arrays como "objetos disfarçados"
- [[wiki/sources/javascript-ninja-arrays-propriedade-length]]: JavaScript Ninja, semana 7, vídeo 02: length, array heterogêneo, percurso com while
- [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]]: JavaScript Ninja, semana 7, vídeo 03: push; array com objeto, array e função
- [[wiki/sources/javascript-ninja-typeof]]: JavaScript Ninja, semana 10, vídeo 02: typeof de array é object; Array.isArray
- [[wiki/sources/javascript-ninja-lacos-loops]]: JavaScript Ninja, semana 11, vídeo 01: "formato de array" para car[prop]; for...in não serve para array
- [[wiki/sources/javascript-ninja-saltos]]: JavaScript Ninja, semana 11, vídeo 02: for com length e break; sem break no forEach
- [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]]: JavaScript Ninja, semana 12, vídeo 03: atribuição por índice cria buracos; push e pop
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: JavaScript Ninja, semana 12, vídeo 04: join não muta; reverse e sort mutam
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: toString, concat (não mutam); unshift e shift (mutam)
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: JavaScript Ninja, semana 13, vídeo 02: slice (não muta, fim exclusivo) × splice (muta, devolve removidos)
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: JavaScript Ninja, semana 13, vídeo 03: forEach, every e some
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: JavaScript Ninja, semana 13, vídeo 04: map e filter; buracos
- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: JavaScript Ninja, semana 14, vídeo 01: reduce e reduceRight
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: JavaScript Ninja, semana 14, vídeo 02: indexOf, lastIndexOf e isArray
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: JavaScript Ninja, semana 19, vídeo 02: split e match devolvendo arrays
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: HTMLCollection parece array, mas não é
