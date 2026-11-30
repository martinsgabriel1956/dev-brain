---
type: source
title: "Arrays: slice e splice (JavaScript Ninja, semana 13, vídeo 02)"
aliases: ["JavaScript Ninja slice e splice", "JS Ninja slice", "JS Ninja splice", "02 - slice e splice"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, array, slice, splice, efeito-colateral, mutabilidade, intervalo-semiaberto]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-arrays-slice-e-splice.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# Arrays: slice e splice (JavaScript Ninja, semana 13, vídeo 02)

## TL;DR

Segundo vídeo da semana 13 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift|toString, concat, unshift e shift]]. Dois métodos de [[wiki/concepts/array|array]] de nome parecido e comportamento oposto: a diferença "não é somente o pezinho" ([[wiki/concepts/efeito-colateral]]).

- **`slice(início, fim)`** devolve "um pedaço do array" num array novo e "não modifica o array principal", como o `concat`. O fim não entra: "ele não mostra o último". Sem argumento, copia tudo; com negativo, conta do fim (`length - 2`); com início depois do fim, devolve array vazio ([[wiki/concepts/imutabilidade]]).
- **`splice(início, quantos, ...itens)`** "modifica o array principal" e "pode tanto adicionar como remover itens". Devolve um array com os removidos. Com um parâmetro, remove até o fim; com dois, remove `quantos`; os demais são inseridos a partir do início.
- **Aviso da aula:** "muito cuidado ao utilizar os dois [...] fazer bastante exercício". O `splice` é "complicado de se utilizar", mas "bastante poderoso".

## Key Claims

### slice

- "O método slice [...] vai [retornar] pra gente um pedaço do array que a gente seleciona." Dois parâmetros: "o primeiro parâmetro é o índice onde eu vou começar".
- Com só o primeiro parâmetro, vai "até o final do array". Com `[1, 2, 3, 4, 5]`, `slice(2)` mostra "o 3, o 4, 5".
- "Como o método concat, não modifica o array principal. [...] Ele retorna um novo array para a gente com os valores que a gente pediu."
- `array.slice()` e `array.slice(0)` devolvem "todos os itens".
- O segundo parâmetro não entra: para pegar os dois primeiros, "eu preciso passar um índice após aquele que eu quero que ele retorne". `slice(0, 2)` dá 1 e 2, "sem mostrar o segundo [índice]". `slice(1, 4)` dá "sempre 2, 3, 4"; "nunca vai mostrar o último".
- "Você consegue também utilizar valores negativos." `slice(-2)` pega "os dois últimos itens", porque "ele faz o array.length menos dois: cinco menos dois, três", e o índice 3 é o 4.
- Valor inválido: `slice(2, 1)` "vai começar no 2. Não tem como ele voltar para o índice 1", e devolve "array vazio".

### splice

- "A diferença do método slice pro splice não é somente o pezinho." "O splice, ele modifica o array principal, e ele pode tanto adicionar como remover itens."
- O primeiro parâmetro é "o índice onde deve ocorrer a inclusão ou a remoção".
- Um parâmetro: `splice(3)` em `[1, 2, 3, 4, 5]` devolve o 4 e o 5, "que, na verdade, foram removidos do array principal".
- Dois parâmetros: o segundo é "a quantidade de itens que ele vai remover". Em `[1, 2, 3, 4, 5, 6, 7]`, `splice(1, 3)` remove 2, 3 e 4, e o array fica com 1, 5, 6 e 7.
- Mais parâmetros: "ele vai adicionar itens a partir daquele [índice]". `splice(1, 0, 'a')` "não deu retorno nada, porque não removeu nada", e "ele joga os outros pra frente". `splice(2, 0, 'b', 'c', 'd')` deixa "um, a, b, c e d, cinco, seis, sete".
- Substituir: `splice(1, 4, 2, 3, 4)` remove a, b, c e d e põe 2, 3 e 4 no lugar; "retornou o array com os itens removidos".
- "Muito cuidado ao utilizar os dois. [...] Vai fazer bastante exercício com os dois para treinar bem."
- **Próximo:** "mais alguns métodos do array". O seguinte é [[wiki/sources/javascript-ninja-arrays-foreach-every-some]].

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de array. As precisões vêm da MDN e da especificação, marcadas `[external]`, sem fetch. Todas as demos da aula foram reproduzidas no Node 22.23.5 e batem.

1. **Intervalo semiaberto.** `slice(início, fim)` inclui o início e exclui o fim, como `range` em Python e `substring` em Java. A quantidade de itens é `fim - início`: `slice(1, 4)` dá três (verificado). A explicação da aula ("passar um índice após aquele") está certa.
2. **`slice` faz cópia rasa.** `x.slice() === x` é `false`, mas `[o].slice()[0] === o` é `true` (verificado). `slice()` é o idioma antigo para copiar um array; hoje há também `[...arr]` ([[wiki/concepts/valor-e-referencia-javascript]]).
3. **Fim maior que o array e negativos nos dois lados.** `slice(1, 99)` vai até o fim sem erro, e `slice(-3, -1)` dá `[3, 4]` (verificado). A aula diz que, passando o índice do último, "ele vai estourar"; não estoura, só não inclui esse item.
4. **`splice` sempre devolve um array**, mesmo com um item removido, e `[]` quando só insere (verificado). Quem quer o item removido precisa de `[0]`.
5. **`splice(1)` e `splice(1, undefined)` são diferentes.** Sem o segundo argumento, remove até o fim; com `undefined` explícito, ele vira 0 e não remove nada (verificado: o array continua com 5 itens). `splice()` sem nada não remove, e `splice(0)` esvazia (verificado) ([[wiki/concepts/pitfalls-de-linguagem]]).
6. **`splice` aceita início negativo.** `splice(-2)` remove os dois últimos (verificado).
7. **Versão sem mutação.** `[external]` O ES2023 trouxe `toSpliced`, que devolve a cópia já alterada e deixa o original: `t.toSpliced(1, 2)` dá `[1, 4, 5]` e `t` fica intacto (verificado no Node 22). Diferente do `splice`, ele devolve o array resultante, não os removidos ([[wiki/concepts/imutabilidade]]).
8. **Strings têm `slice`, mas não `splice`.** `'abcdef'.slice(1, -1)` dá `'bcde'`, e `typeof ''.splice` é `'undefined'` (verificado), coerente com string imutável ([[wiki/concepts/string]]).
9. **Custo.** `[external]` `splice` no meio move todos os índices depois do ponto, como `shift` e `unshift` ([[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]). `slice` copia `fim - início` itens.
10. **Semana 13 confirmada** pelo fecho do vídeo 04 ([[wiki/sources/javascript-ninja-arrays-map-e-filter]]).
11. **Legenda.** Trocas principais:
    - **Abertura:** "e já vi escrito que"→JavaScript Ninja; "da Silva"→Daciuk.
    - **array:** "Harry"/"Rei"/"rei"/"a raiz"/"da rede".
    - **slice:** "slides"/"de slides"/"Isaias"/"Islã"/"isolar esse"/"lá se"/"White"/"visuais"/"metro visuais"/"Harry Potter e os livros".
    - **splice:** "Suplicy"/"explica"/"isso explica"/"os pais"/"aos pais"/"pai dele"/"isso pois"/"pois"/"espaço se"/"esporte"/"mais".
    - **Índices:** "21"/"22"/"23"/"24"→índice 1 a 4; "25"/"20"/"SI"/"2 0"→índice; "inicio"/"incio"/"vídeo"→índice.
    - **Outras:** "com Kate"→concat; "metro"→método; "Lei"→length; "trecho"→três; "não errei"→no array; "doar"→do a.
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
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/pitfalls-de-linguagem]]
- [[wiki/concepts/string]]

## Open Questions

- **"Ele vai muito olhar pra gente um pedaço"**: provavelmente "retornar" (média), como "então olhar" no vídeo anterior. Literal no raw.
- **"Quero pegar o índice 1: 0, 1, 1, 2"**: a demo seguinte é `slice(2)`; talvez "o índice 2: 0, 1, 2" (baixa).
- **"7"** no meio da explicação do `slice(0, 2)`, **"15"** no `splice(3)` e **"Harry Potter e os livros"**: sem sentido claro (baixa).
- **"Nesse caso, ele vai estourar"**: provavelmente "ele não vai mostrar" (média); `slice` não estoura.
- **"Digamos que eu coloque a do dois"**: `slice(2, 1)` pelo resto da frase (alta). **"Ele vai entrar na reunião"**: ilegível.
- **"Um pedacinho do array onde subir array"**: talvez "um subarray" (média).
- **"Removido o filme"** e **"como se fosse o filme"**: talvez "o índice" (baixa). **"Venceu"** (2×): talvez "e o" ou "que é" (baixa).
- **"Já coloquei o anel com o Paul Calder, o c e o d"**: pela demo, "já coloquei o a; vou colocar o b, o c e o d" (média).
- **"Mais músicas do meu array"**: talvez "mais números" (média). **"O cara morreu"**: ilegível.
- **"Eu quero adicionar a letra [a]"**: o "a" foi inserido pelo resultado da demo (`1, a, b, c, d, 5, 6, 7`).

## Raw quotes

- "não é somente o pezinho"
- "ele não mostra o último"
- "ele pode tanto adicionar como remover itens"
- "muito cuidado ao utilizar os dois"
