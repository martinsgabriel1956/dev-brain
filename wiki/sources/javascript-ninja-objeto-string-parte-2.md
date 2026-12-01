---
type: source
title: "Objeto String, parte 2 (JavaScript Ninja, semana 16, vídeo 05)"
aliases: ["JavaScript Ninja String parte 2", "JS Ninja substring toUpperCase", "05 - Objeto String - parte 2"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, string, metodos-de-string, substring, tolowercase, touppercase, encadeamento-de-metodos, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-objeto-string-parte-2.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Objeto String, parte 2 (JavaScript Ninja, semana 16, vídeo 05)

## TL;DR

Quinto e último vídeo da semana 16 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 5,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-objeto-string]]. Mais métodos de string ([[wiki/concepts/metodos-de-string-javascript]]).

- **`substring(início, fim)`:** como o `slice`, mas, se o início for maior que o fim, "ele simplesmente faz essa inversão": `substring(6, 2)` pega do 2 ao 6.
- **`toLowerCase` / `toUpperCase`:** tudo em caixa baixa ou alta; a original não muda ([[wiki/concepts/imutabilidade]]).
- **Primeira letra maiúscula:** `fer = fer[0].toUpperCase() + fer.slice(1)` transforma "fernando" em "Fernando".
- **Métodos encadeados:** dá para chamar um método no resultado de outro porque o primeiro "retorna também" uma string ([[wiki/concepts/encadeamento-de-metodos]]).
- Fecha a semana com o desafio 16.

## Key Claims

### substring

- `substring(2, 5)` dá o trecho entre os índices 2 e 5; só com o início (3), "o final" ("Nando").
- "A diferença maior, básica, do slice para o substring é que, se eu inverter os números, ou seja, o número inicial for maior que o número final, ele simplesmente faz essa inversão pra gente." Com 6 e 2, "ele pegou do 6 até o 2".
- "Os dois fazem exatamente a mesma coisa. A única diferença é que o substring, ele consegue pegar no final por início."

### toLowerCase e toUpperCase

- Com "Fernando" de F maiúsculo, `toLowerCase` faz "todas as palavras [...] fiquem em caixa baixa"; o outro (`toUpperCase`) põe "todas as letras maiúsculas".

### Primeira letra maiúscula

- "Digamos que você tenha todas as letras minúsculas e você queira deixar somente a primeira maiúscula."
- `fer[0]` pega "o primeiro caractere, que é o f"; `toUpperCase` o deixa maiúsculo; concatenado com o resto a partir do índice 1 ("nando"), e atribuído de volta à variável `fer`: "Fernando com o F maiúsculo".

### Encadeamento

- "Pode utilizar métodos encadeados. Por que a gente pode utilizar encadeado? Porque, como foi uma string, charAt é um método. Ele retorna também uma outra [...] string. Então eu posso continuar utilizando o método."
- Retoma "a última aula" (o `split(...).join(...)` do vídeo 04).

### Fecho

- "O desafio da semana 16 já está lançado." Dúvidas por email ou issue.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de String. As precisões vêm da MDN, marcadas `[external]`. Demos reproduzidas no Node 22.23.

1. **Não é a "única diferença".** `[external]` Além da inversão, `substring` trata negativos como 0, enquanto `slice` conta do fim. Verificado: `'Fernando'.substring(-3)` dá `'Fernando'` e `slice(-3)` dá `'ndo'`; `substring(2, -1)` vira `substring(0, 2)` e dá `'Fe'`. E com início maior, `slice(6, 2)` dá `''`.
2. **"Pegar do final para o início" não inverte as letras.** `[external]` `substring(6, 2)` dá `'rnan'`, igual a `substring(2, 6)`: os argumentos são trocados, a ordem dos caracteres não ([[wiki/concepts/metodos-de-string-javascript]]).
3. **`fer[0]` numa string vazia quebra.** `[external]` `''[0]` é `undefined`, e `undefined.toUpperCase()` lança `TypeError`. `fer.charAt(0).toUpperCase()` devolve `''` e não quebra; `fer.at(0)?.toUpperCase()` também serve. Para cada palavra: `split(' ').map(...).join(' ')` ([[wiki/concepts/metodos-de-array-javascript]]).
4. **Caixa depende do idioma.** `[external]` Verificado: `'ß'.toUpperCase()` dá `'SS'` (muda o `length`) e `'i'.toLocaleUpperCase('tr')` dá `'İ'`. Para texto de usuário em turco, alemão etc., `toLocaleUpperCase`/`toLocaleLowerCase` ([[wiki/concepts/unicode]]).
5. **Encadear depende do tipo de retorno.** `[external]` Funciona enquanto cada método devolve algo que tenha o próximo método: `split` devolve array, então o próximo tem que ser de array (`join`, `map`). O `fer` só muda porque a expressão é atribuída de volta: os métodos não alteram a string ([[wiki/concepts/encadeamento-de-metodos]], [[wiki/concepts/imutabilidade]]).
6. **Numeração.** Na ingestão do vídeo 04, a pasta tinha `06 - Objeto String - parte 2`; o arquivo foi renomeado para `05`. O fecho com o desafio 16 confirma a semana.
7. **Legenda.** Trocas principais: "os jovens que já"→JavaScript Ninja, "da Silva"→Daciuk, "juntar"→string, "sabe"/"subissem"/"Bisping"/"sobrinho"/"substituindo"→substring, "Islã"→slice, "título ok"/"ponto tu lá ok"→toLowerCase, "Index off"→indexOf, "esfinge"/"historinha"→string, "fé"/"Fed"→fer, "avariado"→a variável, "encalhados"/"cadeado"→encadeados/encadeado, "charrete"→charAt, "Metro"→método. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/encadeamento-de-metodos]]
- [[wiki/concepts/string]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/unicode]]
- [[wiki/concepts/metodos-de-array-javascript]]

## Open Questions

- **"Sobre o método substring: o que faz o método de?"** e **"basicamente o mesmo que vai estar lá"**: provavelmente "o mesmo que o slice"; literais.
- **"A minha variável fui"**, **"fui, fui ponto"**: a variável da demo (talvez `str`); literal.
- **"Ele vai tirar o fundo do meu peso 2 até o 5"**, **"do meu misto"**, **"pontos em três"**: literais.
- **"8, 7, 6, que é o n, 6, 5, 4, 3, 2, 2"**: contagem em voz alta dos índices; literal.
- **"O bichinho"**: provavelmente o `substring`; literal.
- **"É como se fosse o Tinder que sofre o indexOf"**: talvez a comparação `lastIndexOf` × `indexOf`; literal.
- **"O professor, o método que nós temos, é o show lá"**, **"o título é atribuído novamente"**, **"um método porque é isso"**: o próximo método (`toLowerCase`/`toUpperCase`) e a variável; literais.
- **"Mil fera [...] na fer zero"**, **"mais time"**, **"dar um tiro nele"**, **"o fer pouco usuais"**, **"vai ao volante"**: a montagem de `fer[0].toUpperCase() + fer.slice(1)`; literais.
- **"O método disse ela"**, **"me disse"**: provavelmente `toUpperCase`; literais.
- **"Já está no 29"**: provavelmente "no GitHub"; **"Crio uma xingando ou comentando seu poder quartinho"**: provavelmente "crie uma issue"; literais.

## Raw quotes

- "se eu inverter os números [...] ele simplesmente faz essa inversão pra gente"
- "pode utilizar métodos encadeados"
- "ele retorna também uma outra pra mim, que é a primeira letra aqui, é uma string"
