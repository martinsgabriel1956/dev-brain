---
type: source
title: "Métodos de array: join, reverse e sort (JavaScript Ninja, semana 12, vídeo 04)"
aliases: ["JavaScript Ninja join reverse sort", "JS Ninja métodos de array", "JS Ninja Array.prototype.sort", "04 - Arrays - Métodos"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, array, join, reverse, sort, efeito-colateral, mutabilidade, ordenacao]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-arrays-join-reverse-sort.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# Métodos de array: join, reverse e sort (JavaScript Ninja, semana 12, vídeo 04)

## TL;DR

Quarto e último vídeo da semana 12 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json|push e pop]]. Três métodos de [[wiki/concepts/array|array]] com o mesmo `['arroz', 'feijão', 'lasanha']`, separados por um critério: mexem ou não no array original ([[wiki/concepts/efeito-colateral]]).

- **`join`** junta os itens numa string; o separador padrão é a vírgula, e o parâmetro troca o separador. "O array continua intacto" ([[wiki/concepts/string]]).
- **`reverse`** inverte a ordem e "tem efeito colateral": "modificou o array principal". Rodar de novo volta ao que era.
- **`sort`** ordena "em ordem alfabética" e também modifica o original: depois de `push('ervilha')`, o `sort` põe a ervilha antes do feijão ([[wiki/concepts/sort-nativo-das-linguagens]]).
- **Fecho da semana:** "o desafio da semana 12 já está lançado". Isso confirma a semana que [[wiki/sources/javascript-ninja-criacao-de-objetos|o vídeo 01]] só inferia.

## Key Claims

### join

- "O método join, que ele vai juntar itens do array." Com `array.join()`: "ele juntou [...], separado por vírgula, todas as propriedades do meu array"; "ele não modificou meu array".
- "Esse parâmetro é o separador do array. [...] O padrão é a vírgula. Mas, se eu colocar um espaço em branco, vai ser um espaço em branco."
- Exemplo com `console.log`: "meu almoço será arroz, feijão e lasanha". "O array continua intacto [...] qualquer caractere eu posso utilizar para juntar, porque eu passo ele."

### reverse

- "O próximo que nós temos é o array.reverse." Com arroz no índice 0 e lasanha no 2, a lasanha vai para o primeiro lugar e o arroz "fica em terceiro". "Basicamente, ele vai inverter o array."
- "Interessante você saber que o reverse, ele tem efeito colateral. [...] Se eu rodar de novo, ele vai voltar ao que era." "Ele modificou o array principal que você está aplicando esse método."

### sort

- "O método sort [...] faz aquilo que está ordenado por ordem alfabética."
- "O array.sort também tem efeito colateral: ele também modifica o array principal."
- Com `array.push` de ervilha, ela fica no fim: "ervilhas deveria vir antes do feijão". Depois do `sort`, "ele modificou".

### Desafio da semana 12

- "O desafio da semana 12 já está lançado. [...] Essa semana teve bastante coisa nova." Dúvidas por e-mail ou nos comentários.
- **Próximo:** a semana 13 abre com mais métodos de array: [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]].

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de array. As precisões vêm da MDN e da especificação, marcadas `[external]`, sem fetch. As demos foram reproduzidas no Node 22.23.5.

1. **`join` devolve uma string e não muda o array.** `typeof arr.join()` dá `'string'`, e `arr.join()` é igual a `String(arr)` (verificado). A aula diz "historinha" e depois "transformar em uma beleza"; provavelmente quer dizer "string" (ver as Open Questions). Ele junta os **itens** (os índices), não "as propriedades".
2. **O que `join` faz com cada item.** `null` e `undefined` viram texto vazio, um objeto vira `[object Object]`, e um array interno é achatado pelo próprio `toString` (verificado: `[1,[2,3],null,undefined,{}].join('-')` dá `'1-2,3---[object Object]'`). `[external]` O inverso de `join` é `String.prototype.split` (`'a,b,c'.split(',')`, verificado), não o `reverse`, que a aula apresenta como "que faz o inverso".
3. **`reverse` e `sort` mudam o array e devolvem o mesmo array.** `arr.reverse() === arr` e `arr.sort() === arr` dão `true` (verificado). Qualquer variável que aponta para esse array vê a mudança ([[wiki/concepts/valor-e-referencia-javascript]]). Rodar `reverse` duas vezes restaura a ordem; com `sort` não há volta.
4. **O padrão do `sort` não é "ordem alfabética".** `[external]` Sem comparador, cada item vira string e a comparação é por unidade de código UTF-16. Verificado: `[10, 9, 1, 100].sort()` dá `[1, 10, 100, 9]`, e `['banana', 'Zebra', 'água'].sort()` dá `['Zebra', 'banana', 'água']` (maiúscula antes, acento depois do `z`). Para números, use `(a, b) => a - b`. Para ordem alfabética em português, use `(a, b) => a.localeCompare(b, 'pt-BR')`, que dá `['água', 'banana', 'Zebra']` (verificado). O exemplo da aula funciona porque as palavras são minúsculas e se decidem antes de qualquer acento ([[wiki/concepts/sort-nativo-das-linguagens]]).
5. **`undefined` e buracos vão para o fim.** `[3, undefined, 1, , 2].sort()` dá `[1, 2, 3, undefined, <1 empty item>]` (verificado), e o comparador nunca recebe esses valores ([[wiki/concepts/array]]).
6. **Versões que não mudam o original.** `[external]` O ES2023 trouxe `toSorted`, `toReversed`, `toSpliced` e `with`, que devolvem uma cópia. Verificado no Node 22: `b.toSorted()` e `b.toReversed()` deixam `b` intacto. Antes disso, o idioma era `[...arr].sort()` ([[wiki/concepts/imutabilidade]]).
7. **`sort` é estável.** `[external]` O ES2019 passou a exigir isso: itens iguais pelo comparador mantêm a ordem entre si (verificado com três objetos). O V8 usa Timsort desde a versão 7.0, O(n log n) ([[wiki/concepts/sort-nativo-das-linguagens]], [[wiki/concepts/algoritmos-de-ordenacao]]).
8. **A semana 12 está confirmada.** O fecho "o desafio da semana 12 já está lançado" confirma a semana dos vídeos 01 a 03, que antes era inferida ([[wiki/sources/javascript-ninja-criacao-de-objetos]]).
9. **Legenda.** Trocas principais:
   - **array:** "Rei"/"REI"/"rei"/"Harry"/"Harry Potter"/"a raiz".
   - **join:** "em" (o método), "Yoani"→o join, "Harry Potter II"→array.join.
   - **reverse:** "Harry Potter Wives"/"Harry para ver se"/"Harry ponto livres"→array.reverse, "rei vê se"→reverse, "rei vai nu Rei"→reverse no array.
   - **sort:** "sorte"→sort, "Harry Potter sorte"/"Harry ponto sorte"/"Harry sorte"→array.sort.
   - **push:** "pois"→push.
   - **console.log:** "consola Fotolog"/"consolo logo".
   - **Outras:** "muito ficou"/"muito ficar"→modificou/modificar, "vender"→inverter, "Dilma Rousseff"→e o arroz, "Roncalli ilha"/"vida"→ervilha, "estourar meu bolso ou"→mostrar meu almoço.
   - Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/array]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/efeito-colateral]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/sort-nativo-das-linguagens]]
- [[wiki/concepts/algoritmos-de-ordenacao]]
- [[wiki/concepts/string]]
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **"Ele juntou em uma historinha"** e **"transformar em uma beleza"**: provavelmente "string" (média), já que `join` devolve uma string. Ficaram literais no raw.
- **"Ele está inclusive um metro no ponto de Oeiras sendo um parâmetro"**: talvez "ele aceita inclusive um parâmetro no `.join`" (baixa). **"Então tinha aceita"**: talvez "então o join aceita" (baixa). **"Se tinha"**: talvez "string" (baixa).
- **"Eu sei que vou mostrar meu almoço pois será"** e **"Pretende colocar um ponto final"**: o código seria algo como `console.log('Meu almoço será ' + array.join(', ') + '.')` (média).
- **"O array doce, o doce"** e **"a lasanha 7"**: provavelmente o índice 1 e um "está?" (baixa).
- **"Ele vai bem na padaria alfabética"**: provavelmente "ele vai ordenar em ordem alfabética" (média). **"Sort significa ordinário"**: talvez "ordenar" (média). **"Arretado"**: ilegível.
- **"Eu usei vc"** e **"Livro inverteu"**: provavelmente "o reverse" (média). **"Eu me arrependo de sort"**: talvez "array ponto sort" (baixa). **"Da história"**: talvez "era isso" (média).
- **"Deixa morre aqui"**, **"Eu vou comprar, você escolhe"**, **"seu público mesmo"**: literais no raw.

## Raw quotes

- "o padrão é a vírgula"
- "ele tem efeito colateral"
- "ele também modifica o array principal"
