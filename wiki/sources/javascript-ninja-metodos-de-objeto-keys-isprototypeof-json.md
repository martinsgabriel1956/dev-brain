---
type: source
title: "Object.keys, isPrototypeOf, JSON e push/pop (JavaScript Ninja, semana 12, vídeo 03)"
aliases: ["JavaScript Ninja Object.keys", "JS Ninja isPrototypeOf", "JS Ninja JSON.stringify e JSON.parse", "JS Ninja push e pop", "03 - Métodos de objeto"]
date_created: 2026-11-27
date_updated: 2026-11-30
source_count: 0
tags: [javascript, objetos, object-keys, isprototypeof, json, json-stringify, json-parse, array, push, pop, sparse-array]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-27
---

# Object.keys, isPrototypeOf, JSON e push/pop (JavaScript Ninja, semana 12, vídeo 03)

## TL;DR

Terceiro vídeo da semana 12 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois de [[wiki/sources/javascript-ninja-object-create|Object.create]]. Usa os mesmos `obj`, `obj2` e `obj3` e depois passa para arrays.

- **`Object.keys(obj)`** devolve um array com as propriedades; `Object.keys(obj).length` conta quantas são ([[wiki/concepts/objetos-javascript]]).
- **`isPrototypeOf`:** `obj.isPrototypeOf(obj2)` e `obj.isPrototypeOf(obj3)` dão verdadeiro, "essa herança de protótipos [...] continuou funcionando"; `obj3.isPrototypeOf(obj2)`, falso. Com `obj4 = Object.create(obj3)`, `obj3.isPrototypeOf(obj4)` é verdadeiro ([[wiki/concepts/prototipos-javascript]]).
- **JSON:** `JSON.stringify(obj)` vira "uma string" no "padrão JSON"; `JSON.parse` "transforma string em um objeto novamente". Aponta a especificação no site do JSON ([[wiki/concepts/json]]).
- **Arrays:** atribuir `arr[12] = 12` num array de três itens cria "espaços em branco"; `push` coloca no fim, `pop` remove do fim e devolve o item removido ([[wiki/concepts/array]], [[wiki/concepts/metodos-de-array-javascript]]).
- **Próximo:** "ainda mais algumas coisas" sobre arrays: [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]].

## Key Claims

### Object.keys

- "O Object.keys, ele vai retornar array com as propriedades do objeto."
- "Quando você quer fazer alguma coisa que só um array faz, por exemplo, vou contar a quantidade de propriedades [...] Object.keys obj ponto length [...] porque ele é um array agora."

### isPrototypeOf

- "Ele verifica se aquele objeto, ele é protótipo de algum outro."
- `obj.isPrototypeOf(obj2)`: o objeto 2 "foi herdado do objeto principal". Para `obj3`, também: "apesar do objeto 3 não foi herdado diretamente do objeto, [...] foi herdado do objeto 2, que foi herdado do objeto 1".
- "O objeto 2 é o protótipo do objeto 3? Sim, mas ele é o protótipo do [...] objeto principal [...]. O protótipo é sempre o objeto principal."
- `obj3` "protótipo de objeto ou [...] de objeto 2 vai retornar como falso, porque nenhum objeto foi criado baseado nele". Depois de `obj4 = Object.create(obj3)`, `obj3.isPrototypeOf(obj4)` dá `true`; `obj4.x` dá 2 ("a modificação do objeto 2") e `obj4.y` dá 2, "o y do objeto 1".

### JSON

- "Outro formato de objetos [...] com a palavra JSON [...] onde pode parsear objetos, transformando ele numa string."
- `JSON.stringify(obj)`: "vai transformar o meu objeto [...] no padrão JSON. Ele vai criar uma string." É "a notação de objeto JavaScript".
- "O objeto [...] vai continuar sendo o objeto normal"; o resultado vai para outra variável. `JSON.parse`: "ele se transforma novamente no objeto".
- "Mais para frente, a gente vai ver [...] quais são os tipos de objetos também que ele não parseia."
- A especificação está num endereço do site do JSON: "você consegue acessar a documentação do JSON".

### Arrays: índice, push e pop

- "Arrays, eles são objetos, e como objetos, eles têm propriedades e métodos."
- Array vazio; `arr[0] = 10`, `arr[1] = 5`, `arr[2] = 8`, `arr[12] = 12`: "quando você atribui direito pelo índice, [o] JavaScript [...] vai criar [...] itens em branco, ou itens undefined". `arr[11]` "não tem valor, não existe".
- "Se eu quiser adicionar itens no final do array, já não sei o número, eu posso usar simplesmente [...] array.push."
- "Push coloca no final, pop e remove do final." "Além de ele remover, ele vai retornar o item que ele está removendo": `var last = array.pop()`.
- Com três comidas (arroz, feijão e mais um), `pop` deixa `length` 2; `push('lasanha')`, 3.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para esses métodos; precisões `[external]` pela MDN e pela especificação, sem fetch. Demos reproduzidas no Node 22.23.

1. **"O protótipo é sempre o objeto principal" está errado.** O protótipo direto de `obj3` é `obj2` (`Object.getPrototypeOf(obj3) === obj2`, verificado), e `obj2.isPrototypeOf(obj3)` dá `true`. `isPrototypeOf` vale para qualquer elo da cadeia, não só o topo; `Object.prototype.isPrototypeOf(obj4)` também é `true` ([[wiki/concepts/prototipos-javascript]]).
2. **`Object.keys` só lista as próprias e enumeráveis.** `Object.keys(obj2)` dá `['x']` e `Object.keys(obj3)` dá `[]` (verificado), embora `obj3.x` funcione. A aula diz "todas as propriedades do nosso objeto" ([[wiki/concepts/for-in-javascript]]). `[external]` `Object.values` e `Object.entries` seguem a mesma regra.
3. **`JSON.stringify` também ignora as herdadas.** `JSON.stringify(obj2)` dá `{"x":2}`, sem o `y` herdado (verificado).
4. **O que o JSON não leva.** Verificado: `undefined` e funções somem do objeto; `NaN` e `Infinity` viram `null`; `Date` vira string ISO; referência circular e `BigInt` dão `TypeError`. `JSON.parse` exige aspas duplas nas chaves e não aceita vírgula no fim (`SyntaxError`), como já registrado em [[wiki/concepts/json]]. A volta com `JSON.parse` cria outro objeto (`JSON.parse(s) === obj` é falso): é uma forma de cópia profunda, com essas perdas ([[wiki/concepts/valor-e-referencia-javascript]]).
5. **"Itens undefined" são buracos.** `arr[12] = 12` deixa `length` 13 e nove posições vazias: o Node mostra `<9 empty items>`, `arr[11]` lê `undefined`, mas `11 in arr` é `false` (verificado). `[external]` É um *array esparso*; `forEach` e `map` pulam os buracos, o `for` com índice não ([[wiki/concepts/array]]).
6. **`push` devolve o novo `length`, não o array.** `[].push('arroz', 'feijão')` dá 2 (verificado); `pop` devolve o item, e `undefined` num array vazio. Os dois mudam o array no lugar ([[wiki/concepts/metodos-de-array-javascript]]).
7. **O endereço da especificação.** A legenda está ilegível ("de um ponto olho e sou um ponto fora do baralho"); provavelmente `json.org`, talvez a página em português (`json-pt`) (média). `[external]` O formato é padronizado na RFC 8259 e na ECMA-404.
8. **Legenda.** Trocas principais: "objeto de ponto (que)"→Object.keys, "a Rei"/"Rei"/"Rui"/"Ai"/"Harry"/"Harry Potter"/"Rei Potter"/"uma realidade"/"um anel"/"reclame"/"Oriente Médio"/"Errei"/"raiz"/"a resposta"→array(s), "lei"/"leite"/"ponto a leite"→length, "Harry Potter lei"→array.length, "Isso pode optar off"/"é isso Prototype ou"/"ponto isso para"→isPrototypeOf, "J2"/"VJ 2"→obj2, "BJ"/"VJ"/"robô BJ"→obj, "dado"→herdado, "Object ponto presente"→Object.create, "Dickson"/"gay"/"game só"/"digo só"/"dia"→JSON, "Isso fui"/"são pontos FAI"/"dia é só um ponto Wi-Fi"→JSON.stringify, "é só um ponto pacífico"/"dia é só um ponto baixo"→JSON.parse, "tirinha"/"estilingue"/"sim"→string, "passear"/"passeia"/"participar"→parsear, "pois"→push, "Depois é"→push e, "eu defendi"→undefined, "leque"/"leste"→last, "metros"→métodos. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/prototipos-javascript]]
- [[wiki/concepts/json]]
- [[wiki/concepts/array]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/for-in-javascript]]
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **O trecho de tipos do JSON.** "Ele pode apreciar ainda objetos do tipo, tipo nu [...] um objeto todo o país e passar com tudo. Ele vai participar para tudo normal. Eu, mas título [...] ele parecer Peru bruto para tentar justificar esse cara faz frio, ele vai transformar tudo numa noite": provavelmente `JSON.parse` de `null` e `true` e `JSON.stringify` de `false` ou de um número, que voltam como valores ou viram string (baixa). Verificado: `JSON.parse('null')` dá `null` e `JSON.parse('true')`, `true`. Literal no raw.
- **"Algumas propriedades não podem ser baixadas"**: talvez "serializadas" ou "parseadas" (média); bate com a precisão 4.
- **"Ele converte no Ti"**: provavelmente "em string" (média).
- **"O bicho e o melhor"**: talvez "o obj e o obj2" (baixa). **"Que os objetos que se faz mover a praticá-la"**: talvez "vamos ver na prática" (baixa).
- **"O protótipo do objeto do jogo"**, **"do objeto 2 7"**: ilegíveis.
- **A terceira comida.** "Eu vou querer que arroz [lacuna de 2 s] e o feijão. Agora tem dois itens", mas logo "mostrei os meus três itens", e o `length` depois do `pop` é 2: provavelmente três itens (média).
- **"Push, ele retorna array. Estamos na marra"**: talvez "o push retorna o length" (baixa); ver a precisão 6.
- **"Ele removeu o dono"**: talvez "o 13", adicionado antes com `push` (média).

## Raw quotes

- "ele vai retornar array com as propriedades do objeto"
- "essa herança de protótipos, ele continuou funcionando"
- "push coloca no final, pop e remove do final"
