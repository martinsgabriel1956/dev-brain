---
type: source
title: "Object.create, herança e hasOwnProperty (JavaScript Ninja, semana 12, vídeo 02)"
aliases: ["JavaScript Ninja Object.create", "JS Ninja herança de objetos", "JS Ninja hasOwnProperty", "02 - Criação de objetos - Object.create"]
date_created: 2026-11-27
date_updated: 2026-11-27
source_count: 0
tags: [javascript, objetos, object-create, prototype, heranca, cadeia-de-prototipos, for-in, hasownproperty, shadowing]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-object-create.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-27
---

# Object.create, herança e hasOwnProperty (JavaScript Ninja, semana 12, vídeo 02)

## TL;DR

Segundo vídeo da semana 12 (inferida) do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 10,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-criacao-de-objetos|criação de objetos]]. Mostra na prática a herança que o vídeo anterior só nomeou ([[wiki/concepts/prototipos-javascript]]).

- **`Object.create(obj)`** devolve um objeto que aparece vazio, mas `obj2.x` dá 1: "o objeto 2 herdou valores do objeto", e "não é uma referência para o objeto".
- **Pai muda, filho vê; filho muda, pai não.** `obj.x = 2` aparece em `obj2.x`; `obj2.x = 3` não muda `obj.x` ([[wiki/concepts/valor-e-referencia-javascript]]).
- **Cadeia de três:** `obj3 = Object.create(obj2)` vê `x` e `y` do primeiro; muda `obj2.x` e `obj3.x` acompanha, `obj.x` "continua valendo 1". `obj3 === obj2` é falso ([[wiki/concepts/igualdade-javascript]]).
- **`Object.create({})` e o literal** também herdam de `Object.prototype`: é de lá que vem `toString`.
- **`for...in` lista as herdadas**; `hasOwnProperty` filtra as próprias: `obj2` mostra só `x`, `obj3` nada ([[wiki/concepts/for-in-javascript]]).
- O vídeo não anuncia o próximo ("até o próximo"); é [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]], com os mesmos objetos.

## Key Claims

### Object.create cria um objeto que herda

- "Cada objeto, ele tem um protótipo, e [...] ele vai herdar de outro objeto. Isso chama herança no JavaScript."
- `obj = { x: 1, y: 2 }`; `obj2 = Object.create(obj)`: "ele vai ser um objeto vazio", mas `obj2.x` retorna o valor "porque [...] ele herdou"; `obj2.y` dá 2.
- "O Object.create, ele cria um novo objeto. Não é uma [...] referência para o objeto, [...] o objeto 2 herdou valores do objeto."

### Quem muda o quê

- "Se eu mudar [...] o objeto um ponto x for igual a 2, então um objeto 2 pontos x também vai ser igual a 2, porque eu mudei no objeto principal."
- Mudando `obj2.x`, "o ponto x [do objeto normal] vai continuar sendo 2". "O objeto pai não muda [...] mas o objeto filho muda. E, se esse objeto filho for pai de algum outro objeto, [...] os filhos também vão receber o novo valor."

### toString vem de Object.prototype

- `Object.create({})`: "por mais que ele esteja vazio, ele vai olhar as propriedades do Object.prototype. Visualmente [...] não parece ter uma propriedade."
- "Um exemplo delas é toString [...] porque ele herdou do Object.prototype. [...] toString converte o valor do objeto em string."
- O literal "também herda propriedade do objeto principal de JavaScript".

### Três objetos encadeados

- `obj3 = Object.create(obj2)` "também vai ter [...] as propriedades x e [...] y, que herdou do primeiro objeto"; "2 não tem essas propriedades, o objeto principal tem".
- `obj2.x = 2`: "o meu objeto 3 pontos x também vai receber esse valor, 2 [...]; o meu objeto principal não mudou o valor dele. O x continua valendo 1."
- "São três objetos diferentes. [...] Esse objeto 3 é igual ao objeto 2, ele vai dizer que é falso."

### for...in e hasOwnProperty

- Com `for...in` no `obj2`, "ele mostra também o x, y. Mas [...] ele não tem as propriedades x, y, só tem um x, [...] porque os x e y foram herdados". No `obj3`, o mesmo.
- "Como faço para não acessar as propriedades herdadas? [...] um método de objeto chamado hasOwnProperty, que ele verifica se aquela propriedade específica daquele objeto está."
- `obj.hasOwnProperty('x')` verdadeiro; `obj2` tem o próprio `x`, mas `y` dá falso; `obj3`, "tanto o x como y [...] falso".
- `for (prop in obj2) if (obj2.hasOwnProperty(prop)) console.log(prop)` mostra só `x`; com `obj3`, nada; com `obj`, `x` e `y`.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para protótipos; precisões `[external]` pela MDN e pela especificação, sem fetch. Demos reproduzidas no Node 22.23.

1. **"Não é uma referência" é meia verdade.** `obj2` é outro objeto (`obj2 !== obj`), mas guarda uma referência a `obj` no protótipo (`Object.getPrototypeOf(obj2) === obj`, verificado). É por isso que a mudança no pai aparece no filho: nada foi copiado ([[wiki/concepts/valor-e-referencia-javascript]]). O "herdou valores" sugere cópia; é consulta na leitura.
2. **O filho não "modifica o valor que herdou": cria um próprio.** `obj2.x = 3` cria `x` em `obj2` e esconde o do pai (*shadowing*): o console mostra `{ x: 3 }` (verificado). Por isso, depois, `obj2` "só tem um x". `[external]` Apagar esse `x` com `delete` faz o herdado reaparecer.
3. **`Object.create({})` tem dois elos.** O objeto novo herda do `{}`, que herda de `Object.prototype` (verificado). Para "objeto vazio" comum, `{}` basta; `Object.create(null)` é o que cria um sem herança ([[wiki/concepts/prototipos-javascript]]).
4. **"Sem retorno" do `toString`.** Ele retorna, sim: `'[object Object]'` para objeto comum (verificado). A frase da legenda é confusa.
5. **`hasOwnProperty` hoje: `Object.hasOwn`.** `[external]` O ES2022 trouxe `Object.hasOwn(obj, prop)`, que funciona também em objeto sem protótipo: em `Object.create(null)`, `n.hasOwnProperty` não existe (`TypeError`, verificado) e `Object.hasOwn(n, 'x')` dá `true`. Um objeto pode ter uma chave própria `hasOwnProperty` que esconde o método; daí o antigo `Object.prototype.hasOwnProperty.call(obj, prop)`.
6. **`Object.keys` já filtra.** `Object.keys(obj3)` dá `[]` (verificado): só chaves próprias e enumeráveis, sem precisar de `for...in` + `hasOwnProperty` ([[wiki/concepts/for-in-javascript]]).
7. **O segundo argumento de `Object.create`** (descritores: `Object.create(obj, { z: { value: 9, enumerable: true } })`) não aparece `[external]`, verificado.
8. **"Pai" e "filho"** são metáfora da aula; a especificação fala em protótipo e objeto. Não há classe: herda-se de um objeto vivo ([[wiki/concepts/programacao-orientada-a-objetos]], [[wiki/concepts/heranca-vs-composicao]]).
9. **Legenda.** Trocas principais: "Lá"→Olá, "da Silva"→Daciuk, "objeto de ponto crítico"/"objeto responde o cliente"/"objeto do cliente"→Object.create, "ter idade ou"→herdar de, "livro escrito"→JavaScript, "era"→herda, "dado"/"dando"/"dada"/"dados"/"dadas"/"nada está"→herdado(s)/herdando/herdada(s), "The West Wing"/"de contrato"/"do ponto de vista do vinho"→toString, "inglês"→string, "objeto do produto"/"objeto desse ponto Prototype"→Object.prototype, "Foguinho"→for...in, "resto a parte"/"Resta ao próprio"→hasOwnProperty, "formula2"→for igual a 2, "pop"/"próprio"→prop. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/prototipos-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/for-in-javascript]]
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/igualdade-javascript]]
- [[wiki/concepts/programacao-orientada-a-objetos]]
- [[wiki/concepts/heranca-vs-composicao]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **"Que é na noite um vídeo"**: provavelmente "no último vídeo" (média); o mesmo padrão de "na última noite" em [[wiki/sources/javascript-ninja-saltos]]. Literal no raw.
- **"Estado queria que um objeto"**: talvez "está aqui o objeto" (baixa). **"Você acha maravilhoso dois pontos para outro tipo"**: talvez `objeto2.__proto__` ou "objeto 2 ponto prototype" no console (baixa).
- **"Eu consigo sobre isso que ele vê essas propriedades"**: provavelmente "sobrescrever essas propriedades" (média), o que bate com a precisão 2.
- **"O x vai ser igual [a 1]"**: o valor caiu da legenda; o primeiro exemplo usa `x: 1` (média).
- **"Prova objetiva disso"**: talvez `prop in objeto` dentro do `for` (média). **"Um check in por cada objeto"** e **"uma verificação pelo resto"**: provavelmente "um for...in" e "pelo for...in" (baixa).
- **"Esse método comprou para ele verificar"**: talvez "esse método hasOwnProperty" (baixa). **"Ele vai retornar lo"**: provavelmente `true` (média).
- **"Algum outro objeto da idade dele"**: talvez "que herda dele" (média).

## Raw quotes

- "isso chama herança no JavaScript"
- "o objeto pai não muda [...] mas o objeto filho muda"
- "como faço para não acessar as propriedades herdadas?"
