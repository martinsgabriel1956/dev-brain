---
type: source
title: "Arrays: indexOf, lastIndexOf e isArray (JavaScript Ninja, semana 14, vídeo 02)"
aliases: ["JavaScript Ninja indexOf", "JS Ninja lastIndexOf", "JS Ninja isArray", "02 - indexOf(), lastIndexOf() e isArray()"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, array, indexof, lastindexof, isarray, typeof, busca-linear]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-arrays-indexof-lastindexof-e-isarray.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# Arrays: indexOf, lastIndexOf e isArray (JavaScript Ninja, semana 14, vídeo 02)

## TL;DR

Segundo vídeo da semana 14 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 10,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois de [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright|reduce e reduceRight]]. Os três métodos de [[wiki/concepts/array|array]] desta aula não recebem função: recebem um valor.

- **`indexOf(valor, início)`** devolve o índice da primeira ocorrência ou `-1`. Em `[1, 2, 3, 4, 5]`, `indexOf(3)` dá 2.
- **Com as letras do sobrenome**, `D a c i u k`: `F` dá -1, `c` dá 2, `u` dá 4 e `D` dá 0. O segundo parâmetro diz onde começar: `indexOf('a')` dá 1, e `indexOf('a', 2)` dá -1.
- **Para testar se existe**, compare com `> -1`, não com o próprio índice, "porque ele pode ser um índice zero".
- **`lastIndexOf(valor, início)`** procura "do final" para o começo, mas devolve o índice normal, contado da esquerda. `lastIndexOf('i')` dá 3, `lastIndexOf('i', 2)` dá -1 e `lastIndexOf('k')` dá 5.
- **`Array.isArray(x)`** fica no construtor `Array`, não na instância. Resolve o que o [[wiki/concepts/typeof-javascript|typeof]] não resolve, porque `typeof` de array, objeto e `null` é `'object'`.

## Key Claims

As falas estão reconstruídas pelas saídas reproduzidas no Node. A legenda troca as letras e cola um "2" nos índices ("no 22", "no 21"); ver Precisões, item 9.

### indexOf

- É "um pouco diferente dos [...] métodos que tiveram até agora, onde a gente passa uma função para eles por parâmetro" ([[wiki/concepts/metodos-de-array-javascript]]).
- O método "procura se um valor, ele existe [...] do array". "Só ele retorna o índice. Onde está esse cara [...] dentro do meu array."
- "E se não existir [...] ele vai retornar menos [um]. Está dizendo que não existe aquilo."
- Demo com o sobrenome: sem `F` dá -1, "ele está na posição 2" (o `c`) e "na posição 4" (o `u`).
- "Ele tem um segundo parâmetro [...] onde ele deve iniciar a busca." O `a` está no índice 1; "a partir do [2] [...] ele vai dizer que não existe", e "a partir do início [...] está exatamente no [1]".
- Para checar existência: "verificar se ele é maior que menos um [...] porque ele pode ser um índice zero". Com `D`, "o D [é] índice zero". "Sempre que ele for maior [ou] igual a zero [...] ele foi encontrado" ([[wiki/concepts/truthy-e-falsy]]).

### lastIndexOf

- "Exatamente o que faz o indexOf [...] a diferença é que [...] ele procura do final [para o] início."
- O índice devolvido é o normal: "ele não começa a contar no final". `lastIndexOf('i')` dá 3, e `array[3]` traz o `i` de volta.
- Com o segundo parâmetro, "a partir do 2" o `i` "não existe" e "a partir do 3 [...] ele acha". O `k` a partir do 3 não existe; sem o segundo parâmetro, ele começa "no final" e acha o `k` no 5.
- Resumo da aula: "se no indexOf eu não passa[r] o segundo parâmetro, ele procura do início, e no lastIndexOf [...] [começa] a procurar do final do array".

### Array.isArray

- É "o método [...] que tem no construtor" `Array`: `Array.isArray(array)` dá true, e um objeto dá false.
- "Lembra quando a gente utiliza typeof [...]? Ele retorna objeto." "Você acha que ele vai retornar [array] para você. [...] Não retorna. [...] É pior: [...] dizendo que o array é [...] objeto." Para número retorna número e para booleano, booleano, mas para objetos e arrays "vai dizer que é sempre um objeto".
- O `typeof` "consegue verificar o tipo de valores primitivos [...] sem problema nenhum. Mas quando você vai usar com objetos, tome muito cuidado" ([[wiki/concepts/tipos-primitivos-javascript]], [[wiki/concepts/objetos-javascript]]).
- "Resolve usando o método [...] isArray, que tem no construtor Array."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de array. As precisões vêm da MDN e da especificação, marcadas `[external]`, sem fetch. As demos foram reproduzidas no Node 22.23.5 e batem.

1. **`indexOf` compara com `===`.** `[1, '1'].indexOf('1')` dá 1, e `[{x: 1}].indexOf({x: 1})` dá -1, porque é outro objeto (verificado) ([[wiki/concepts/igualdade-javascript]], [[wiki/concepts/valor-e-referencia-javascript]]).
2. **NaN não é achado.** `[NaN].indexOf(NaN)` dá -1, e `[NaN].includes(NaN)` dá true (verificado). `[external]` `includes` (ES2016) usa SameValueZero e é a forma direta de perguntar se existe ([[wiki/concepts/pitfalls-de-linguagem]]).
3. **`> -1` é a checagem certa**, como a aula diz. `if (arr.indexOf(x))` falha quando o item está no índice 0, que é falsy (verificado). O "true ou false" vem da comparação, não do `indexOf`. `!!~arr.indexOf(x)` era o atalho antigo; hoje `includes` resolve ([[wiki/concepts/truthy-e-falsy]]).
4. **Início negativo conta do fim.** `[1..5].indexOf(4, -2)` dá 3, e `indexOf(1, -2)` dá -1. Um início maior que o array dá -1 (verificado).
5. **`lastIndexOf` com início:** a busca vai do índice dado para trás. `lastIndexOf('i', 2)` olha os índices 2, 1 e 0. Com valores repetidos, `['a', 'b', 'a']` dá 0 com `indexOf` e 2 com `lastIndexOf` (verificado). A aula só usa letras únicas, então essa diferença não aparece.
6. **Buracos.** `[1, , 3].indexOf(undefined)` dá -1, porque pula o buraco, e `[1, undefined, 3]` dá 1 (verificado) ([[wiki/concepts/array]]).
7. **Busca linear.** `[external]` `indexOf` percorre item a item: O(n) no pior caso, sem exigir ordenação. Para muitas consultas, um `Set` ou `Map` dá O(1) em média ([[wiki/concepts/algoritmos-de-busca]]).
8. **typeof e isArray.** `typeof null` também dá `'object'`, e `typeof function(){}` dá `'function'` (verificado). `[external]` `Array.isArray` (ES5) é mais confiável que `instanceof Array` porque funciona entre *realms* (iframes). `Object.prototype.toString.call([])` dá `'[object Array]'` e era o truque anterior ([[wiki/concepts/typeof-javascript]]).
9. **Legenda dos números e letras.** A legenda cola "2" antes do índice e troca as letras. A leitura bate com as saídas reproduzidas: "no 22" = no 2, "no 21" = no 1, "no 23" = no 3, "no 25" = no 5; "o Wii"/"o IP"/"Chauí" = o `i`; "o Caio" = o `k`; "o ar"/"pelo lá" = o `a`. As leituras ficam aqui e no raw continuam literais.
10. **Semana 14 inferida**, como no vídeo 01.
11. **Legenda.** Trocas principais:
    - **Abertura:** "Lá vão estar os concursos já escrito que já"→Olá, voltamos com o curso JavaScript Ninja; "da Silva"→Daciuk.
    - **indexOf:** "Index off"/"Index of"/"índices off"/"ainda sofre"/"que sofre"/"ainda que só"/"indexador" (2×)/"índice sobe"/"início do off".
    - **lastIndexOf:** "leste Index off"/"leste um mix off"/"leste indexado"/"leste sofre".
    - **isArray:** "Até que ponto exagerei"→Array.isArray; "método Harry que tem no consultor Harry"→método isArray, que tem no construtor Array.
    - **Outras:** "metro(s)"→método(s); "Rei"/"Harry"/"Larry"→array; "take off"→typeof; "Truffaut"→true ou false; "proibitivos"→primitivos; "conselho apontou logo"→console.log.
    - Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/array]]
- [[wiki/concepts/typeof-javascript]]
- [[wiki/concepts/igualdade-javascript]]
- [[wiki/concepts/truthy-e-falsy]]
- [[wiki/concepts/algoritmos-de-busca]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/tipos-primitivos-javascript]]
- [[wiki/concepts/pitfalls-de-linguagem]]
- [[wiki/concepts/valor-e-referencia-javascript]]

## Open Questions

- **"Que faz o método ainda que se olhe lá. Todo mundo sofre."**: provavelmente "que faz o método indexOf" (média). O resto é ilegível.
- **"Dos 12 métodos"**: provavelmente "dos outros métodos" (baixa).
- **"Existe no início do array"**: provavelmente "dentro do array" (média).
- **"O limite político do valor bruto procurando"**: provavelmente "o valor que estou procurando" (baixa).
- **"Existe um museu"** (2×): ilegível. Na segunda vez ("o método que ele usa um museu") talvez seja "é o isArray" (baixa).
- **"O valor é 13 meu array"** e **"22 1 0 e 1 1 2 2 3"**: contagem de índices ilegível.
- **"Eu tenho que ser"** = o `c`, e **"eu tenho o e"** = o `u`, pelas posições 2 e 4 (alta). **"O F, chefe"**: provavelmente "o F, efe" (média).
- **"Começo do ano"**, **"detonar o início do ano"**, **"no Minnesota"**, **"o valor da bola bate bem"**: ilegíveis. Talvez "começo do array" e "retornar o índice" (baixa).
- **"Vai inglês"**, **"8 na área 2"**, **"retorna ao normal da receita"**, **"estatística oficial"**: ilegíveis.
- **"Se isso aqui é uma reunião"** = um array; **"o falso aviso foi aqui que serviço"** = true (média). **"Se eu passar ok, ele vai estourar"**: o Node dá `false` para `Array.isArray('ok')` e não lança (verificado).
- **"Adorar"** (3×): provavelmente "retornar" (média). **"Passou a régua"**: provavelmente "passo o array" (média).
- **"De fato a lei"** = de fato um array (média). **"O objeto de relatório objeto pra ele história objeto Singleton"**: tentativa de listar `typeof` de objeto, array e string (baixa). **"Objetos horríveis"** = objetos e arrays (média). **"Está no chão também"**: talvez `function` (baixa).
- **"Pacote Office"** e **"O pior foi ele"**: provavelmente "typeof", ligando ao vídeo [[wiki/sources/javascript-ninja-typeof]] (média).

## Raw quotes

- "só ele retorna o índice"
- "ele pode ser um índice zero"
- "ele procura do final"
- "quando você vai usar com objetos, tome muito cuidado"
