---
type: source
title: "Arrays: forEach, every e some (JavaScript Ninja, semana 13, vídeo 03)"
aliases: ["JavaScript Ninja forEach every some", "JS Ninja forEach", "JS Ninja every e some", "03 - forEach, every, some"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, array, foreach, every, some, callback, predicado, programacao-funcional, curto-circuito]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-arrays-foreach-every-some.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# Arrays: forEach, every e some (JavaScript Ninja, semana 13, vídeo 03)

## TL;DR

Terceiro vídeo da semana 13 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 9 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-arrays-slice-e-splice|slice e splice]]. São os primeiros métodos de [[wiki/concepts/array|array]] do curso que recebem uma função ([[wiki/concepts/callback-javascript]], [[wiki/concepts/funcao-de-ordem-superior]]).

- **`forEach(fn)`** funciona "mais ou menos como a estrutura de repetição for, só que [...] de uma forma mais elegante", "mais funcional". A função recebe o item, o índice e o próprio array; os parâmetros que não forem usados podem ficar de fora. Demo: somar todos os itens dá 28 ([[wiki/concepts/estruturas-de-repeticao-javascript]]).
- **Performance:** "o for, ele é mais rápido que o forEach [...] nos navegadores"; a aula promete mostrar como medir mais à frente.
- **`every(fn)`** é "um predicado do array": devolve true só se a função for true para todos os itens. `every(i => i < 5)` em 1 a 7 dá false; `every(i => i < 8)` dá true.
- **`some(fn)`** faz o mesmo "para alguns elementos": basta um item passar. `some(i => i % 2 === 0)` dá true por causa do 2 ([[wiki/concepts/operadores-aritmeticos-javascript]]).

## Key Claims

### forEach

- "Para que serve o método forEach? [...] Ele funciona mais ou menos como a estrutura de repetição for, só que ele funciona de uma forma mais elegante. Ele funciona de uma forma mais funcional."
- "Ele recebe um parâmetro, que é uma função, e essa função [...] vai ter aplicado [a] cada item do array."
- A função "recebe três parâmetros": "o item do array", "o índice do item do array" e "o próprio array". Com `console.log(item, index, array)`, aparece "o número 1, e o índice dele, que é o 0".
- Comparado com `for (var i = 0; i < array.length; i++)`, é "muito mais elegante", e "você passe uma função aqui que você pode reutilizar [...] em algum outro lugar".
- "Eles fazem basicamente a mesma coisa." "O for, ele é mais rápido que o forEach, está, nos navegadores." "A gente vai ver mais para frente [...] como testar essa velocidade."
- "Por ele ser um método, você consegue utilizar uma estrutura funcional com ele [...] que nós não conseguimos fazer com o for." Uso: "basicamente para substituir o for" ([[wiki/concepts/programacao-funcional]]).
- "Você só passa os parâmetros que você realmente vai utilizar. [...] JavaScript [...] vai simplesmente ignorar os outros parâmetros."
- Demo de soma: uma variável começa em zero, o `forEach` soma cada item e o `console.log` mostra "soma: 28".

### every

- "Ele é, digamos assim, ele é um predicado do array. [...] Ele vai retornar true [ou] falso [...] baseado no retorno da função que você passar."
- Com o array de 1 a 7, `every(item => item < 5)` "retorna falso pra gente, porque nem todos os itens do array são menores do que 5". Com um `console.log` dentro, ele mostra a chamada para "um, dois, três, quatro, cinco".
- "Pelo menos um item for falso, ele já vai retornar falso." Com `< 8`, "ele vai retornar true, porque todos os itens do array são".
- Para quê: verificar se todos são divisíveis por 2 ou maiores que um número, "qualquer tipo de verificação que você precisa que todos os itens do array sejam válidos".

### some

- "[O some] faz basicamente o que o método [every] faz. Só que ele faz para alguns elementos. Ou seja, se pelo menos um elemento do array for true, ele vai retornar [true]; senão, ele vai retornar falso."
- Demo: o item "pode ser dividido por 2" (`item % 2 === 0`). O 1 não é, "mas o 2 é", então dá true.
- "Essa é a diferença entre o some e o every": no `every` "todos os itens tem que ser true", e no `some` "pelo menos um item tem que ser true".
- **Próximo:** "mais alguns métodos". O seguinte é [[wiki/sources/javascript-ninja-arrays-map-e-filter]].

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de array. As precisões vêm da MDN e da especificação, marcadas `[external]`, sem fetch. As demos foram reproduzidas no Node 22.23.5.

1. **A soma 28 é de 1 a 7.** A aula cria o array com "1, 2, 3, 4, 5, 6, 7, 8", que somaria 36. Somando 1 a 7 dá 28 (verificado), e o `every` usa "1, 2, 3, 4, 5, 6, 7". Ou a legenda inventou o 8, ou o array já era outro na hora da soma.
2. **`every` para no primeiro false, não "acha o 6 e o 7".** Com `every(i => i < 5)`, a função roda para 1, 2, 3, 4 e 5 e para no 5, porque `5 < 5` já é false (verificado). A aula mostra os cinco logs certos, mas explica que "ele já achou o 6, o 7". `some` também para no primeiro true: `some(i => i % 2 === 0)` roda só para 1 e 2 (verificado). É curto-circuito, como `&&` e `||` ([[wiki/concepts/pitfalls-de-linguagem]]).
3. **Array vazio.** `[].every(() => false)` dá `true` e `[].some(() => true)` dá `false` (verificado). "Todos passam" é verdade quando não há ninguém (verdade vacuamente).
4. **O retorno é testado como truthy.** `[1, 2, 3].every(i => i)` dá `true`, `[1, 0, 3].every(i => i)` dá `false` e `[0, '', null].some(i => i)` dá `false` (verificado) ([[wiki/concepts/truthy-e-falsy]]).
5. **`forEach` devolve `undefined` e não para.** Não aceita `break` nem `return` para sair; só um `throw` interrompe (verificado). Para sair no meio, `for...of` com `break`, ou `some`/`every`, que param sozinhos ([[wiki/concepts/estruturas-de-repeticao-javascript]]). Também não espera `await` ([[wiki/concepts/metodos-de-array-javascript]]).
6. **Buracos e itens novos.** `forEach` pula buracos (`[1, , 3]` visita 1 e 3, verificado), e itens adicionados durante a volta não são visitados, porque o tamanho é lido no início (verificado com `push(9)`).
7. **"O for é mais rápido".** `[external]` Historicamente, o `for` clássico costumava ser mais rápido que `forEach` por evitar uma chamada de função por item. Nos motores atuais, o JIT costuma inlinear o callback, e a diferença depende do caso. Não foi medido aqui; vale medir antes de trocar por desempenho ([[wiki/concepts/event-loop-performance-js]]).
8. **Parâmetros extras são ignorados**, como a aula diz: uma função com menos parâmetros recebe só os primeiros. `[external]` O inverso pega gente: `['1', '2', '3'].map(parseInt)` passa o índice como segundo argumento ([[wiki/concepts/funcoes-javascript]]).
9. **Semana 13 confirmada** pelo fecho do vídeo 04 ([[wiki/sources/javascript-ninja-arrays-map-e-filter]]).
10. **Legenda.** Trocas principais:
    - **array:** "Harry"/"Rei"/"rei"/"uma rede"/"r"/"Sr."/"deixarei" (2×, "do array").
    - **forEach:** "fork it"/"foi" (o método)/"site" (2×)/"foco" (2×)/"fato"/"metro foi"; "Harry Potter e"→array.forEach.
    - **for:** "foi" (a estrutura)/"Ford" (3×)/"Ford Ka"/"fora"→for, i/"ou foi te"→o for, ele.
    - **every:** "é bom"/"metro erra"/"web" (2×)/"metro"/"ébola"/"Estado".
    - **some:** "são" (3×, nos trechos de comparação).
    - **true:** "tudo"/"TRU"/"pra tu"/"trouxe".
    - **Outras:** "conselho ponto logo"/"conselho Fotolog"/"contou logo"/"apontou logo"/"Contudo alguém que dentre"→console.log aqui dentro; "fonte"→função; "paramos"→parâmetros; "sangue"→sum; "detesta"→testa; "22"/"23"/"24"→índice 2 a 4; "da Silva"→Daciuk.
    - Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/array]]
- [[wiki/concepts/callback-javascript]]
- [[wiki/concepts/funcao-de-ordem-superior]]
- [[wiki/concepts/programacao-funcional]]
- [[wiki/concepts/estruturas-de-repeticao-javascript]]
- [[wiki/concepts/truthy-e-falsy]]
- [[wiki/concepts/pitfalls-de-linguagem]]
- [[wiki/concepts/operadores-aritmeticos-javascript]]

## Open Questions

- **"Bom, mas não foi"** na abertura e **"o método de ler"**: talvez "o método de [ler]/iterar" (baixa). Literais no raw.
- **"Um fã de array.forEach"** e **"Eu chamar que meu código"**: ilegíveis.
- **"Do que você utilizar o que"** (2×): provavelmente "o for" (média), como no resto do trecho.
- **"O item do array Warren"**: talvez `array[i]` (média). **"O terceiro, 13"**: talvez "o 3" (média).
- **"O te levar um pouco mais rápido"**: provavelmente "o for é levemente / um pouco mais rápido" (média). **"Também está previsto ficar com o carro mais rápido"**: ilegível.
- **"Vou criar uma variável chamada [sum]"**: o nome não está na legenda; `sum` vem de "o sangue receber". **"console.log noção"** e **"Deixarei soma: 28"**: talvez "console.log(sum)" e "deu a soma" (média).
- **"Pra sua mente [...] é um método muito bom"**: provavelmente "o próximo [...] é o método every" (média).
- **"Indivisíveis. 2"** e **"humanos do que algum número"**: provavelmente "divisíveis por 2" e "maiores do que" (média). **"Ou seja, outro"**: talvez "ou seja, true" (baixa).
- **"O método que ele faz"** e **"Ele vai retornar no estado"**: provavelmente "o método some" e "retornar true" (média). **"São uma variável chamada"** e **"São uma fantochada"**: talvez "some, uma variável" e "uma função" (baixa).
- **"O mundo visível não é divisível por 2"**: provavelmente "o 1 [...] não é divisível" (média).
- **"Todos os itens que tem no centro"**: talvez "no array" (baixa).

## Raw quotes

- "de uma forma mais funcional"
- "ele é um predicado do array"
- "o for, ele é mais rápido que o forEach"
- "pelo menos um item tem que ser true"
