---
type: source
title: "Arrays: map e filter (JavaScript Ninja, semana 13, vídeo 04)"
aliases: ["JavaScript Ninja map e filter", "JS Ninja map", "JS Ninja filter", "04 - map, filter"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, array, map, filter, encadeamento, callback, programacao-funcional, imutabilidade]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-arrays-map-e-filter.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# Arrays: map e filter (JavaScript Ninja, semana 13, vídeo 04)

## TL;DR

Quarto e último vídeo da semana 13 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 10,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-arrays-foreach-every-some|forEach, every e some]]. Fecha a semana de métodos de [[wiki/concepts/array|array]] com os dois que devolvem um array novo a partir de um callback ([[wiki/concepts/funcao-de-ordem-superior]], [[wiki/concepts/programacao-funcional]]).

- **`map(fn)`** percorre o array "exatamente como o método forEach", "só que ele vai retornar [...] o novo array" com o que a função devolver para cada item. Mesmo callback (item, índice, array); o original não muda. Demos: `item + 1` dá 2 a 6, e `{ index, item }` monta um array de objetos ([[wiki/concepts/imutabilidade]]).
- **`map` × `forEach`:** com `forEach`, o mesmo resultado exige criar um array e dar `push` em cada volta. Use `forEach` para "fazer qualquer alteração" e `map` para "operar diretamente dentro do array, mas gerando [um array] para você".
- **`filter(fn)`** "filtra os itens": devolve um array novo só com os itens em que a função dá true. `filter(item => item > 2)` dá 3, 4 e 5.
- **Encadeamento:** como o retorno do `map` "já é array, e o array tem um método filter", dá para escrever `array.map(item => item + 10).filter(item => item > 13)`, que dá 14 e 15.
- **Fecho:** "o desafio da semana 13 já está lançado", o que confirma a semana dos vídeos 01 a 03.

## Key Claims

### map

- "Ele recebe uma função por parâmetro [...] Ele vai percorrer todo o array, como o método forEach faz, como os outros métodos [...] every, some."
- "Só que ele vai retornar para o novo array com os valores que eu tinha escolhido aqui." Os parâmetros são "basicamente os mesmos do forEach, que é o item, o índice e o array".
- Devolver o próprio item dá um array com os mesmos valores, mas "é um novo array", "e ele não modificou o valor do array original".
- `item + 1`: "ele pega cada item do array", "um item por vez dentro da função", até o último. O resultado é 2 a 6, e "o array principal está aqui, 1, 2, 3, 4, 5".
- Com o índice, devolve "um objeto que tem uma propriedade index, que vai receber a variável index, uma propriedade item, que vai receber o item".
- "Você não precisa utilizar um for. [...] A diferença [...] do map pro forEach [...] [é] que o map, ele já retornou o array para você." Com `forEach`, seria preciso "criar um novo array" e fazer `array.push` do objeto em cada volta ([[wiki/concepts/estruturas-de-repeticao-javascript]]).
- Quando usar: "forEach quando você quiser só [percorrer o array] e fazer qualquer alteração", e "o map quando você quiser operar diretamente dentro do array, mas gerando [um novo array]".

### filter

- "Ele faz o mesmo esquema: recebe uma função também, recebe os mesmos parâmetros [...] Só que ele filtra os itens no array."
- `filter(item => item > 2)` "ele vai gerar um novo array", e "ele só vai trazer, então, do [3] pra cima".

### Encadeando map e filter

- "O mais legal é o seguinte: você consegue utilizar [...] o map e o filter, basicamente juntos."
- `map(item => item + 10)` dá 11 a 15. Um `filter(item => item > 20)` separado sobre o array original "não vai retornar nada", porque o array original "se mantém o mesmo".
- "Você consegue encadear esses métodos": o `filter` sobre o array que o `map` criou, "maiores do que 13", "vai trazer 14, 15".
- "No retorno do map [...] já encadeia o filtro." "Ele fez o map, retornou esses valores; logo depois, com o retorno desse cara, ele fez o filter."
- "Como retorno já é array, e o array tem um método filter. Eu posso encaixar aqui, então, esses caras."

### Desafio da semana 13

- "O desafio da semana 13 já está lançado." "Teve bastante coisa nova [...] vai focar bastante nos exercícios da semana 13 ali, pra pegar bem essa parte dos métodos do array." Dúvidas por e-mail ou abrindo uma issue.
- **Próximo:** a semana 14 começa com [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]].

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de array. As precisões vêm da MDN e da especificação, marcadas `[external]`, sem fetch. As demos foram reproduzidas no Node 22.23.5 e batem.

1. **"O map vai receber o retorno do filter" está invertido.** É o `filter` que recebe o retorno do `map`: a cadeia roda da esquerda para a direita. A própria aula diz isso logo depois ("ele fez o map [...] logo depois, com o retorno desse cara, ele fez o filter").
2. **`map` devolve sempre o mesmo tamanho.** Um item de entrada vira um de saída. O `map` com o próprio item copia o array (`m === a` é `false`, conteúdo igual, verificado). Para mudar o tamanho, `filter`; para transformar e filtrar numa volta só, `flatMap` ou `reduce`. `[external]` Verificado: `flatMap(i => i + 10 > 13 ? [i + 10] : [])` e um `reduce` com `push` também dão `[14, 15]`.
3. **Sem `return`, `map` devolve `undefined`.** `a.map(i => { i + 1 })` dá cinco `undefined`. Devolver um objeto com arrow function exige parênteses: `i => ({ index: i })`; sem eles, `{ index: i }` vira um bloco com um rótulo e o resultado é `undefined` (verificado) ([[wiki/concepts/arrow-functions]]).
4. **Callback com parâmetros extras.** `['1', '2', '3'].map(parseInt)` dá `[1, NaN, NaN]`, porque `parseInt` recebe o índice como base; `map(Number)` dá `[1, 2, 3]` (verificado). É o outro lado do "JavaScript ignora os outros parâmetros" do vídeo 03 ([[wiki/concepts/pitfalls-de-linguagem]]).
5. **`filter` testa truthy.** `[0, 1, '', 2, null].filter(Boolean)` dá `[1, 2]` (verificado) ([[wiki/concepts/truthy-e-falsy]]).
6. **Buracos.** `[1, , 3].map(x => x * 2)` mantém o buraco (`[2, <1 empty item>, 6]`), e `filter` o remove (`[1, 3]`, verificado) ([[wiki/concepts/array]]).
7. **Cópia rasa.** `filter` e `map` devolvem arrays novos, mas os objetos dentro são os mesmos (verificado com `filter`) ([[wiki/concepts/valor-e-referencia-javascript]]).
8. **Duas voltas.** `[external]` `map(...).filter(...)` percorre o array duas vezes e cria um array intermediário. Para arrays pequenos isso não importa. Para muitos dados, um `reduce`/`flatMap` numa volta só ou iteradores (`Iterator.prototype.map`/`filter`, ES2025) evitam o intermediário: `a.values().map(i => i + 10).filter(i => i > 13).toArray()` dá `[14, 15]` (verificado no Node 22).
9. **Semana 13 confirmada.** O fecho "o desafio da semana 13 já está lançado" confirma a semana dos vídeos 01 a 03, que antes era inferida.
10. **Legenda.** Trocas principais:
    - **Abertura:** "Ora"→Olá; "os jovens ninja"→JavaScript Ninja; "da Silva"→Daciuk.
    - **array:** "Harry"/"Rei"/"rei"/"Ultra Rei"→outro array/"na rede"→no array/"Tio Rei".
    - **map:** "MAP"/"Mac" (várias)/"meta"/"MEP"/"BAD"/"Imp".
    - **forEach:** "foi te"/"foi"/"foguete"/"forte"/"fait"/"como foi"→com o forEach.
    - **Outras:** "web Same"→every, some; "fonte"/"foto"/"faixa"→função; "fantástico"/"fantochada"→function; "hit"→item; "indico"/"indique"→índice/index; "Warren"→array; "um cadeado"→encadear; "cadê"/"Cade"→encadeia/encadeei; "ID informar"→item for maior; "isso"→issue.
    - Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/encadeamento-de-metodos]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/array]]
- [[wiki/concepts/funcao-de-ordem-superior]]
- [[wiki/concepts/programacao-funcional]]
- [[wiki/concepts/callback-javascript]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/estruturas-de-repeticao-javascript]]
- [[wiki/concepts/arrow-functions]]
- [[wiki/concepts/truthy-e-falsy]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **"Vai estourar o item"**: provavelmente "vai retornar o item" (média). **"Fiz o item, mas vi que não existe"** e **"o array nosso aio modificado"**: ilegíveis. Literais no raw.
- **"O item, o array"**: a aula fala em "três argumentos", então o índice provavelmente caiu da legenda (média).
- **"Um novo array que ele queria"** (2×): provavelmente "criou" (média). **"Como o clássico"**: ilegível.
- **"Ele pegou só dois"**: provavelmente "pegou um, somou, dois" (média).
- **"O index recebeu o endereço dele"**, **"o item roubo"**, **"no mínimo vai receber o Winning"**: pelo código, `index: index` (média).
- **"Ele vai fazer um item 2, 22, tem 3 x 3, tem 4 x 0"**: tentativa de ler a saída `{ index, item }` (baixa).
- **"Então Rui, o item eu preciso retornar"** e **"esperar pela Rui"**: talvez "no map" e "percorrer o array" (baixa). **"Encerrei"**: talvez "no array" (baixa). **"Gerando uma barreira"**: provavelmente "gerando um array" (média).
- **"E disse que sou mais que 2"** e **"do 13 pra cima"**: o resultado verificado é `[3, 4, 5]`, então provavelmente "os que são maiores que 2" e "do 3 pra cima" (média).
- **"Detonar"**, **"tolhe"**, **"internet"**: provavelmente formas de "retornar" (média).
- **"Espero que mandou mal, não está cabeça agora"** e **"a Apple o map"**: ilegíveis.
- **"Já está no rabo"**: talvez "no repo" (baixa). **"No seu reconhecimento"**: talvez "no seu repositório" (baixa).
- **"Uma fantochada"**, que no vídeo 03 ficou literal, aqui foi lida como "uma function" pelo contexto (`array.map(function...)`). O raw do vídeo 03 continua literal.

## Raw quotes

- "só que ele vai retornar para o novo array"
- "ele não modificou o valor do array original"
- "no JavaScript eu consigo encadear esses métodos"
- "o desafio da semana 13 já está lançado"
