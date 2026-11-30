---
type: source
title: "Arrays: toString, concat, unshift e shift (JavaScript Ninja, semana 13, vídeo 01)"
aliases: ["JavaScript Ninja toString concat unshift shift", "JS Ninja concat", "JS Ninja unshift e shift", "01 - Arrays - toString, concat, unshift e shift"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, array, tostring, concat, unshift, shift, efeito-colateral, mutabilidade, pilha, fila]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-arrays-tostring-concat-unshift-shift.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# Arrays: toString, concat, unshift e shift (JavaScript Ninja, semana 13, vídeo 01)

## TL;DR

Primeiro vídeo da semana 13 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], gravado "após fazer a revisão do desafio da semana 12". Continua os métodos de [[wiki/concepts/array|array]] de [[wiki/sources/javascript-ninja-arrays-join-reverse-sort|join, reverse e sort]] com o mesmo critério: muda ou não o array original ([[wiki/concepts/efeito-colateral]]).

- **`toString`** devolve os itens separados por vírgula, "sem os colchetes", e não muda o array. É "exatamente" o `join()` sem parâmetro; a diferença é que o `join` aceita o separador. Cada tipo de objeto tem a sua implementação: num objeto comum dá `[object Object]` ([[wiki/concepts/string]], [[wiki/concepts/prototipos-javascript]]).
- **`concat`** "gera um novo array" com os valores ou arrays passados, sem modificar o principal, ao contrário do `push`. Ele "não vai quebrar arrays multidimensionais": um array dentro do argumento entra inteiro ([[wiki/concepts/imutabilidade]]).
- **`unshift`** adiciona no começo e devolve o `length`; **`shift`** remove o primeiro e devolve o item removido. Os dois mudam o array.
- **Resumo da aula:** `push` adiciona no fim, `unshift` no começo, `pop` remove do fim e `shift` do começo ([[wiki/concepts/pilha]], [[wiki/concepts/fila]]).

## Key Claims

### Arrays são objetos

- "Array, na verdade, em JavaScript, são objetos [...] Eles são objetos disfarçados." Os índices 0, 1, 2 são propriedades "implícitas"; o array "tem propriedades e [...] métodos" (`length`, `push`, `toString`) ([[wiki/concepts/objetos-javascript]]).

### toString

- No objeto, `toString` "converte num formato lá que ele acha que é mais conveniente. Ele bota o conceito object Object lá."
- No array, "ele pega todos os itens lá do array [...] ele separa cada item com uma vírgula. Exatamente como acontece com o join."
- "Ele não modificou o array principal. [...] Ele me devolve [...] uma nova string com os valores do array."
- "A única diferença entre o join e o toString é que no join você consegue passar parâmetros": `join('')` sem separador, `join('-')`, `join(' - ')`.
- "Ele tem uma implementação diferente em cada tipo de objeto [...] mais pra frente a gente vai ver quais são essas outras implementações."
- O resultado sai "sem os colchetes".

### concat

- "Quem sabe, concat, ele vai significar concatenação." Concatenar o 5 num array de 1 a 4 faz "mais ou menos aquilo que o método push faz", mas "ele gera um novo array pra você [...] sem modificar o array principal".
- Comparação ao vivo: `array.push(5)` "vai modificar o meu array principal"; `concat(6)` "me retornou o novo array, mas o array principal ainda está intacto".
- Aceita vários arrays: `concat([6, 7, 8, 9], [10, 11, 12])` junta tudo num array só.
- "A única coisa que o concat não faz é pegar um array multidimensional e quebrar ele num array só." Um array como `[[12, 13], [13, 14]]` entra com os subarrays inteiros.
- "Eu posso passar tanto array como eu posso passar valores normais."

### unshift e shift

- Recapitula `push` (adiciona no fim e "retorna" o `length`) e `pop` (remove o último e "retorna esse último item [...] modificando o array principal").
- "O unshift, ele vai adicionar um item no início do array. [...] Ele vai retornar também o length do array."
- "O array.shift [...] vai remover o primeiro item do array" e devolve "aquele item removido".
- "Eu sei que os nomes [...] não são tão simples [de] guardar." O `push` "está empurrando para dentro do array um valor"; o `unshift` "faz o contrário do shift".
- **Próximo:** "mais algumas propriedades, mais alguns métodos de array". Na pasta, o arquivo seguinte é `02 - slice e splice.srt` (ainda não ingerido).

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de array. As precisões vêm da MDN e da especificação, marcadas `[external]`, sem fetch. As demos foram reproduzidas no Node 22.23.5.

1. **`toString` do array chama `join`.** `[external]` `Array.prototype.toString` devolve `this.join()`. Verificado: `[1,2,3].toString() === [1,2,3].join()` é `true`, e trocar o `join` de um array muda o seu `toString`. Por isso "exatamente como o join" é literal, não analogia.
2. **"Implementação diferente em cada tipo" é *shadowing* no protótipo.** `Array.prototype` tem `toString` próprio (`hasOwnProperty('toString')` dá `true`), que esconde o de `Object.prototype`. O `[object Object]` é o de `Object.prototype`; `Object.prototype.toString.call([])` dá `[object Array]` (verificado) ([[wiki/concepts/prototipos-javascript]]).
3. **`toString` é chamado implicitamente.** `` `${[1,2]}` `` e `[1,2] + ''` dão `'1,2'`, e `[] + []` dá `''` (verificado). Itens `null` e `undefined` viram vazio e subarrays são achatados no texto: `String([1,[2,[3]],null,undefined])` dá `'1,2,3,,'` (verificado) ([[wiki/concepts/pitfalls-de-linguagem]]).
4. **`concat` achata um nível, não zero.** A aula diz que ele "não quebra" o multidimensional, e isso vale para o segundo nível. Os arrays passados como argumento são espalhados: `[1,2,3,4,5].concat([6,7,8,9])` dá dez itens, não seis. `[6].concat([7,8,9],[[12,13],[13,14]])` dá `[6,7,8,9,[12,13],[13,14]]` (verificado). `[external]` Para achatar mais, `flat(profundidade)` (ES2019): `a.concat(b).flat()` dá `[1,2,3,4]` (verificado). Objetos parecidos com array não são espalhados, a menos que tenham `Symbol.isConcatSpreadable` (verificado).
5. **`concat` faz cópia rasa.** O array novo é outro (`c === b` é `false`), mas os objetos dentro dele são os mesmos (`[o].concat([])[0] === o` dá `true`, verificado). Mudar um desses objetos aparece nos dois arrays ([[wiki/concepts/valor-e-referencia-javascript]]). `[external]` O idioma moderno equivalente é o spread, `[...a, ...b]`.
6. **`unshift` aceita vários itens e mantém a ordem deles.** `[1].unshift(-2, -1)` devolve 3 e o array fica `[-2, -1, 1]` (verificado). Sem argumento, devolve o `length` atual e não muda nada. `shift` e `pop` num array vazio dão `undefined`.
7. **Custo de `shift` e `unshift`.** `[external]` Pela especificação, os dois movem todos os outros índices, então são O(n), contra O(1) amortizado de `push` e `pop`. Como [[wiki/concepts/fila]], `push` + `shift` funciona, mas para filas grandes um array circular ou dois índices evita o deslocamento. `push` + `pop` é a [[wiki/concepts/pilha]] (LIFO). Os motores otimizam parte desses casos, mas a especificação não garante.
8. **Semana 13 é inferida.** A abertura diz "após fazer a revisão do desafio da semana 12", e o vídeo 04 fechou a semana 12 ([[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]). O arquivo e a aula não dizem "semana 13".
9. **Legenda.** Trocas principais:
   - **array:** "Harry"/"Rei"/"rei"/"uma rede"/"a rede"/"a raiz"/"artigo"/"GNR"/"Harry Potter" (array ponto).
   - **toString:** "The West Wing"/"tio West Wing"/"estilingue"/"este fim"/"útil"/"útil fim"/"visto"/"de substituir"/"time feminino"; "esse fim"/"estilingue"→string.
   - **concat:** "como Catch"/"com Kate"/"com Cat"/"como cache"/"eu com Kate"/"Kate".
   - **unshift e shift:** "metro Shift"/"Shift q"/"Harry Shift"/"and shift"/"chip"→unshift; "chips"/"chip tile"→shift.
   - **Outras:** "pois"/"patch"→push; "Pope"→pop; "jogo"/"John"→join; "Lei n"/"lei"/"link"→length; "metro"→método; "da Silva"→Daciuk.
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
- [[wiki/concepts/string]]
- [[wiki/concepts/prototipos-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/pilha]]
- [[wiki/concepts/fila]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **"Objetos inumeráveis"**: provavelmente "enumeráveis" ou "indexados" (média). **"As que são criadas em 0, 1, 2"**: talvez "as chaves" (baixa). **"E você e os kits"**: talvez "e as keys" (baixa). Literais no raw.
- **"Historinha"** e **"converte tudo isso em uma beleza"**: provavelmente "string" (média), como no vídeo anterior.
- **"Um array 7, 1, 2, 3, 4"**: o 7 não aparece no resto da demo, que vai de 1 a 5 (talvez "assim", baixa).
- **"Com cara de bobo"**: provavelmente "com concat. Bom" (média). **"Concat del universo"**: ilegível. **"Possui 6, 7, 8, 9"**: talvez "aqui" (baixa). **"Vence um array"**: talvez "é um array" (média).
- **"Retorna o array do meu array"**: provavelmente "retorna o length do meu array", que é o que o `push` devolve (média). **"Que eu coloquei quitado"** e **"vai de samba"** (talvez "vai adicionar"): ilegíveis.
- **"Do array Talk"**: talvez "array.shift" (baixa). **"E então olhar aquele item removido"**: provavelmente "e retorna" (média). **"O antigo tio shift"**: talvez "o unshift e o shift" (baixa).
- **"Se eu utilizar um método sem parâmetros"**: pelo contexto, o `join` sem parâmetro (alta), mas a palavra não está na legenda.

## Raw quotes

- "eles são objetos disfarçados"
- "exatamente como acontece com o join"
- "ele gera um novo array pra você"
- "ele não vai quebrar arrays multidimensionais"
