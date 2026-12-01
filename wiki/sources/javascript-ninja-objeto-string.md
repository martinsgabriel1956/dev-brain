---
type: source
title: "Objeto String (JavaScript Ninja, semana 16, vídeo 04)"
aliases: ["JavaScript Ninja String", "JS Ninja objeto String", "04 - Objeto String"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, string, metodos-de-string, length, charat, concat, indexof, replace, slice, split, join, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-objeto-string.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Objeto String (JavaScript Ninja, semana 16, vídeo 04)

## TL;DR

Quarto vídeo da semana 16 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois da série sobre `'use strict'`. Depois de `Array` e `Object`, apresenta o objeto `String` e seus métodos com a string `'Fernando'` ([[wiki/concepts/metodos-de-string-javascript]]).

- **`length`:** conta os caracteres, "exatamente como o Array". Funciona no literal porque o JavaScript embrulha o primitivo num `new String` ([[wiki/concepts/wrapper-objects-javascript]]).
- **`charAt(i)`** e notação de colchete: `'Fernando'.charAt(0)` é `'F'`; índice inexistente dá string vazia.
- **`concat`:** junta strings e não modifica a original, como o `concat` de array ([[wiki/concepts/imutabilidade]]).
- **`indexOf` / `lastIndexOf`:** posição da primeira ocorrência (ou -1), com início opcional; o segundo busca de trás para frente.
- **`replace`:** troca só a **primeira** ocorrência (`'Fernando'.replace('n', 'z')` dá `'Ferzando'`).
- **`slice(início, fim)`:** como no array, fim exclusivo (`slice(3)` dá `'nando'`).
- **`split(separador, limite)`:** quebra num array (`'Fernando'.split('n')` dá `['Fer', 'a', 'do']`); com `join`, volta a ser string ([[wiki/concepts/metodos-de-array-javascript]]).
- **Truque:** `split('n').join('z')` substitui **todas** as ocorrências, o que o `replace` com string não faz.

## Key Claims

### length

- "Basicamente é a única propriedade do objeto." Faz "exatamente o que faz o length [do] Array": conta os caracteres.
- "Por que é que se eu passar uma string literal ele funciona? [...] É como se ele criasse uma variável lá com new String('Fernando')", e o objeto "Fernando tem a propriedade". Retoma os wrapper objects da semana 10.

### charAt e colchetes

- `charAt` "diz pra gente qual é o caractere no índice que eu passar para ele". Com 0, "a letra F".
- "Funciona também com a notação [de] array", porque a string é "meio que" um array: "tem algumas coisas do array, com o length".
- "Se eu colocar um índice que não [existe] aqui, ele vai retornar uma em branco."

### concat

- Funciona "exatamente como [no] Array": concatena quantas strings forem passadas (`'Fernando'.concat(' Daciuk')`).
- "A minha variável continua com o mesmo valor. Então ele cria uma nova string."

### indexOf e lastIndexOf

- `indexOf` dá a posição da primeira letra do trecho; o segundo parâmetro, opcional, é o índice de onde começar.
- `'Fernando'.indexOf('o')` é 7; `'t'` ou `'z'` dão -1, "porque não existe". Para um trecho, a posição é a da primeira letra dele.
- `lastIndexOf` "funciona exatamente como o indexOf, só que [...] buscando de trás para frente".

### replace

- "Ele substitui um trecho da string por uma nova string." Trocar `'o'` por `'a'` transforma "Fernando" em "Fernanda".
- "Não modifica [...] o principal. Ele cria uma nova string."
- Com `'n'` por `'z'`, "ele troca só o primeiro". "Depois vai ver como fazer" substituições múltiplas.

### slice

- Funciona "como [...] nos arrays": índice inicial e final. Só com o inicial 3, "Nando"; com 3 e 6, para antes do 6 ("o último índice não mostra").
- "O principal não é modificad[o]."

### split e join

- `split` "recebe dois parâmetros: o separador e o limite" e transforma a string num array. Sem separador, um array com a string inteira.
- `'Fernando'.split('n')` dá `"Fer", "a", "do"`: o separador some do resultado. Não modifica a variável.
- `join('n')` no array resultante reconstrói "Fernando".
- "Como faço para substituir todos?" `split('n')` e depois `join('z')`: "uma técnica que [a] gente pode utilizar para fazer a substituição em massa".

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para métodos de String (o `nodejs-core` cita só a API Temporal e afins). As precisões vêm da MDN e da especificação, marcadas `[external]`. Demos reproduzidas no Node 22.23.

1. **Nenhum método de string modifica a string.** `[external]` Strings são primitivos imutáveis: `concat`, `replace`, `slice`, `toUpperCase` e todos os outros devolvem uma nova. A aula diz que `concat` é "a única coisa que ele não modifica", mas a mesma ressalva aparece depois para `replace`, `slice` e `split` ([[wiki/concepts/imutabilidade]], [[wiki/concepts/string]]).
2. **`charAt` × colchete no índice inexistente.** `[external]` Verificado: `'Fernando'.charAt(20)` dá `''`; `'Fernando'[20]` dá `undefined`. A "em branco" da aula é a do `charAt`. Atribuir por índice (`s[0] = 'X'`) não muda nada, e no modo estrito dá `TypeError` ([[wiki/concepts/modo-estrito-javascript]]).
3. **`length` conta unidades UTF-16, não caracteres.** `[external]` Verificado: `'😀'.length` é 2 e `[...'😀'].length` é 1. Para acentos compostos e emojis, "quantidade de caracteres" engana ([[wiki/concepts/unicode]]).
4. **`concat` com número.** `[external]` Verificado: `'Fernando'.concat(2, 3)` dá `'Fernando23'`: converte os argumentos para string. Na prática, `+` e template literals substituem o `concat`.
5. **Hoje existe `replaceAll`.** `[external]` O ES2021 trouxe `'Fernando'.replaceAll('n', 'z')` (`'Ferzazdo'`, verificado); antes dele, além do `split`/`join`, havia o `replace` com regex global (`/n/g`), que dá o mesmo ([[wiki/concepts/regex-expressao-regular]]). O `split`/`join` da aula funciona, mas cria um array intermediário.
6. **`replace` com string tem padrões especiais.** `[external]` `$&`, `$1` etc. são interpretados mesmo com string: `'Fernando'.replace('n', '$&$&')` dá `'Fernnando'` (verificado). Com texto vindo do usuário, use uma função como segundo argumento.
7. **`slice` aceita negativos; `substring` troca a ordem.** `[external]` Verificado: `slice(-3)` dá `'ndo'`; `slice(6, 3)` dá `''`, mas `substring(6, 3)` inverte para `'nan'`. `substr` é legado.
8. **"A única propriedade."** `[external]` Além de `length`, cada instância tem as propriedades de índice (`'0'`, `'1'`...); os métodos ficam em `String.prototype` ([[wiki/concepts/prototipos-javascript]]).
9. **Legenda.** Trocas principais: "Rei"/"Harry"/"Larry"/"Arrelia"/"Rui"/"raiz"→Array/arrays, "lei"/"lixo"/"lay off"→length, "mistura"/"suingue"/"suíte"/"historinha"/"esfinge"/"estilingue"/"estrovenga"/"etapa"/"missiva"→string, "ET"/"chá"→charAt, "com Cat"/"com Kate"→concat, "audacioso"→o Daciuk, "Index of"/"indexador"→indexOf, "um lance que só"→o lastIndexOf, "replay (se)"→replace, "diz"/"slides"→slice, "Espírito"/"explica"/"ex-político"→split, "John"→join, "Enem"→n, "fé a dor"→Fer, a, do, "fico feliz dando"→Ferzando, "uniu isso sim"→new String. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/string]]
- [[wiki/concepts/wrapper-objects-javascript]]
- [[wiki/concepts/tipos-primitivos-javascript]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/unicode]]
- [[wiki/concepts/prototipos-javascript]]

## Open Questions

- **"Conta a quantidade de caracteres que tem no México"**: provavelmente "na minha string"; literal.
- **"Fernando Pinto tinha diesel"**, **"o Chico Fernando"**, **"Agora eu tenho mais sei"**, **"faz o ópera aqui nesse cara com o bisturi"**, **"o Ney fino"**, **"o livro que a gente vai utilizar"**: ilegíveis; literais.
- **"Feira porque la é igual a Fernando"**: provavelmente a declaração `var ... = 'Fernando'`; literal.
- **"India que sofrem desvio também dá Lusa Array"**: provavelmente "que a gente também viu no Array"; literal.
- **Números de índice:** "a partir do 22 ou 23", "ele começa no 24", "quero começar no 22", "do 23 até o 26": as demos são `indexOf` a partir de 2 ou 3, `'ando'` na posição 4 e `slice(3, 6)`. A legenda parece colar um "2" na frente (como na semana 14); literais.
- **"Colocar à venda"**: provavelmente o trecho `'anda'`, que não existe em "Fernando" (-1, verificado); literal.
- **"Trocar o ovo por ele"**, **"troca o pelo ato de trocar o n"**: a troca de `'o'` por `'a'` e de `'n'` por `'z'`; literais.
- **"Ele substituiu Wayne [...] Wayne Z"**, **"Fernanda filha de André"**, **"um símbolo aparente"**: a demo do `replace('n', 'z')`; literais.
- **"Um método idiota"**, **"uso de homem"**: provavelmente o `join`; literais.
- **"Métodos de beleza"**: o vídeo seguinte continua com mais métodos de string: [[wiki/sources/javascript-ninja-objeto-string-parte-2]] (o arquivo, antes numerado `06`, foi renomeado para `05`).

## Raw quotes

- "é como se ele criasse uma variável lá com new String('Fernando')"
- "ele troca só o primeiro"
- "uma técnica que a gente pode utilizar para fazer a substituição em massa"
