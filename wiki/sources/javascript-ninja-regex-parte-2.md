---
type: source
title: "Regex, parte 2 (JavaScript Ninja, semana 17, vídeo 02)"
aliases: ["JavaScript Ninja Regex parte 2", "JS Ninja classes de caracteres", "02 - Regex - Parte 2"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, expressoes-regulares, classe-de-caracteres, alternancia, grupos, intervalos, match, null, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-regex-parte-2.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Regex, parte 2 (JavaScript Ninja, semana 17, vídeo 02)

## TL;DR

Segundo vídeo da semana 17 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 14 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-regex-parte-1]]. Saímos dos literais para os primeiros atalhos e para as [[wiki/concepts/classe-de-caracteres-regex|classes de caracteres]].

- **`\w` e `\d`:** `\w` é "caractere alfanumérico" e `\d` é dígito. `texto.match(/\w/g)` dá um array de 608 itens, um por caractere; `/\d\d/g` pega pares de dígitos.
- **`match` sem resultado devolve `null`;** com número no argumento (`texto.match(1935)`) também funciona.
- **Alternância com `|`:** `d|D`, "ou lógico"; traz o que achar primeiro no texto.
- **Classe (lista) com colchetes:** `[bcd]`, `[123]` é "um único caractere", qualquer um dos de dentro; equivale a `1|2|3` sem o `|` e sem vírgulas.
- **Agrupamento com parênteses:** para alternar sequências inteiras (`1875` ou `1817`).
- **Intervalo com traço:** `[0-9]` (igual a `\d`), `[a-z]`, `[A-Z]`, `[A-Za-z0-9]`; o intervalo vem da tabela Unicode, tema do próximo vídeo.

## Key Claims

### Recapitulação

- Repete que existe "o tipo primitivo de expressões regulares, que são representados por duas barras", e o objeto. Regex é objeto (precisão 1 de [[wiki/sources/javascript-ninja-regex-parte-1]]).
- Literais são alfanuméricos; as flags vistas são `g` e `i`, "global, ignore case".

### \w e \d

- "O barra w representa caracteres alfanuméricos [...] o barra d representa números, ou seja, dígitos."
- Sem `g`, `\w` traz "a primeira letra que ele encontrou"; com `g`, "um array aqui com 608 itens, que são o quê? Todas as letras separadas".
- "Expressões regulares vão casar com apenas um único caractere. Por isso ele me traz um array gigantesco." Casar palavras inteiras fica para depois.
- `texto.match(/\d/)` traz "o número 1 [...] de 13 de junho"; com `g`, todos os dígitos.
- `/\d\d/` é "um número seguido de outro número": sem `g`, "o 13"; com `g`, os pares seguintes.

### match e null

- `texto.match(1935)` e `texto.match(/1885/)` casam o número no texto.
- "Se eu tiver um texto que não casa, ele vai retornar null." A palavra "Fernando" não está no texto, logo `null`. "Sempre que o regex que você colocar aqui não consiga fazer um match [...] ele vai retornar null."

### Alternância

- "Isso aqui é ou lógico. Quando você utiliza um pipe [...] ele vai trazer ou o D, ou o d."
- "Não importa a ordem: ele vai trazer [...] o que ele achar primeiro", e com `g` "vai buscar em todo texto".

### Classes de caracteres (listas)

- "As classes de caracteres são representadas por colchetes." "Uma classe é uma busca que eu estou fazendo por um único caractere."
- `[bcd]`: "eu quero que ele busque ou por B, ou C, ou D". `[123]` "é a mesma coisa" que `1|2|3`, e "aqui dentro não precisa do ou".
- Os caracteres não precisam ser "uma sequência": "como se fosse um array. Só que eu não preciso separar por vírgula".
- "A lista representa um único caractere": `[123456789]` casa um dígito; sem os colchetes, `123456789` é "o número 1, seguido do 2, seguido do 3".

### Agrupamento

- "Quando eu preciso fazer um agrupamento, eu utilizo os parênteses": exemplo com `875` e `817`/`1817`. A explicação se embaralha ("vou falar besteira"), e no fim ele diz que, "nesse caso", nem precisaria dos parênteses.

### Intervalos com traço

- "Posso utilizar o traço [...] uma sequência de caracteres": `[0-9]` é "todos os caracteres de 0 a 9", o mesmo que `\d`.
- `[a-z]` minúsculas, `[A-Z]` maiúsculas, `[A-Za-z0-9]` letras e números: "não pegou o ponto, não pegou espaço [...] não pegou traço". Ali o traço não é "o próprio traço": representa o intervalo.
- A ordem vem da "tabela Unicode", assunto do próximo vídeo.

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (sintaxe essencial, Unicode). Comportamento em JS da MDN, marcado `[external]`. Demos reproduzidas no Node 22.23.

1. **`\w` não é "todas as letras".** `[external]` `\w` é `[A-Za-z0-9_]`: inclui dígitos e `_` e exclui acentuadas. Verificado: em `'Em 13 de junho de 1835, D. Pedro_II viajou à Bahia.'`, o `match(/\w/g)` inclui `'_'` e não inclui `'à'`; `/\w/.test('é')` dá `false`, mesmo com a flag `u`. Os 608 itens contam também os dígitos e deixam de fora as letras acentuadas do texto ([[wiki/concepts/classe-de-caracteres-regex]], [[wiki/concepts/unicode]]).
2. **"Não importa a ordem" vale para um caractere.** `[external]` O motor procura da esquerda para a direita no texto e, em cada posição, tenta as alternativas na ordem escrita. Verificado: `'ab'.match(/a|ab/)` dá `'a'`, `'ab'.match(/ab|a/)` dá `'ab'`. Com `d|D` a ordem não muda nada, porque cada alternativa casa uma letra diferente.
3. **Vírgula dentro da classe é caractere.** `[external]` `[a,b]` casa a vírgula também (`'a,b'.match(/[a,b]/g)` dá `['a', ',', 'b']`). Daí o "não precisa separar por vírgula": ela atrapalharia.
4. **Parênteses capturam.** `[external]` `(...)` também cria grupo de captura. Sem `g`, `'1817 1875'.match(/18(75|17)/)` dá `['1817', '17']` (o segundo item é o grupo). Com `g`, só os matches inteiros: `['1817', '1875']`. Para agrupar sem capturar, `(?:...)` [skill: cs-fundamentals]. O alcance do `|` é o motivo do agrupamento: `/1875|1817/` e `/18(?:75|17)/` casam o mesmo, mas `/1875|17/` não.
5. **`match` com número ou string vira regex.** `[external]` `texto.match(1835)` funciona porque o argumento passa por `new RegExp`. Metacaracteres na string passam a valer (`'a.b'.match('.')` casa `'a'`, [[wiki/concepts/metodos-de-string-javascript]]).
6. **Intervalo é por code point.** `[external]` `[a-z]` não pega `é`, porque o intervalo segue a numeração Unicode/[[wiki/concepts/ascii|ASCII]]. Verificado: `/[A-z]/` casa `_` e `^`, que ficam entre `Z` (90) e `a` (97). Use `[A-Za-z]`; para letras de qualquer idioma, `\p{L}` com `u` ([[wiki/concepts/unicode]]).
7. **Traço literal.** `[external]` Para o traço valer como ele mesmo, no começo ou no fim da classe, ou escapado: `'a-b'.match(/[a-z-]/g)` dá `['a', '-', 'b']`.
8. **`\d` e `[0-9]` são iguais em JS.** `[external]` Os dois são só ASCII, mesmo com `u`: `/^\d$/u.test('٣')` dá `false`. Em outros motores (Python 3 com `str`, .NET) `\d` pode casar dígitos de outros sistemas de escrita.
9. **Retorno `null`.** Confirma a precisão 2 de [[wiki/sources/javascript-ninja-regex-parte-1]]. `[external]` Para contar, `(texto.match(re) || []).length`; `?.length` dá `undefined` ([[wiki/concepts/null-e-undefined]]).
10. **Números falados.** A legenda varia entre 1835, 1935, 1885, 1875 e 1817 para o ano do texto; os números ficam literais no raw. Os pares "13", "18" vêm da demo de `\d\d` com `g`, que não sobrepõe: `'1835'` dá `'18'` e `'35'` (verificado).
11. **Legenda.** Trocas principais: "que Jailson [...] da Silva que"→Ninja. Eu sou o Fernando Daciuk, e; "flechas"→flags; "ignora isso"→ignore case; "disto"/"distros"/"direitos"→dígitos; "NET"/"MET"/"metros"/"mete"→match; "causar"/"causando"→casar/casando; "uma rede"/"uma Rei"→um array; "rei Jacques"/"látex"/"sexo"→regex; "no estado"/"retornando"→null/retornar null; "pai"→pipe; "conceitos"→colchetes; "parentes"→parênteses; "um ano"→1 a 9; "tabela única o"→tabela Unicode. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/regex101]]: as classes são mostradas "fora de JavaScript", na ferramenta de teste.

## Concepts

- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/classe-de-caracteres-regex]]
- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/null-e-undefined]]
- [[wiki/concepts/unicode]]
- [[wiki/concepts/ascii]]
- [[wiki/concepts/tipos-primitivos-javascript]]

## Open Questions

- **"E Wanderley, onde"**: talvez "e o barra W maiúsculo"; literal.
- **"Ele tem ASP.NET com uma expressão regular"**, **"os amigos maiúsculo global, seja o cara"**: provavelmente `texto.match(/M/g)`; literais.
- **"Tudo que foi feito não quero que ele traga"**, **"Usar aqui só uma vez, no barra"**: literais.
- **"Ele educado, como eu falei, de pessoas singulares"**: provavelmente "expressões regulares"; literal.
- **"Ele está colocando um número em torno daquele mesmo muro que está roubando"**, **"se ele tiver um penso que não caso"**, **"Eu não dei a palavra Fernando e fui seguido em seguida"**: literais.
- **"O primeiro número pessoalmente"**, **"vai trazer o trem"** (talvez "o três"), **"18 mil e 4 04"**, **"18 mil 8 5 7 5"**: literais.
- **"Todos usar você"**, **"todos nós seguindo gere"**, **"Temer vai casar"**, **"o D seguido de dar fim"**, **"Se eu trouxer você não utilizam o box"**, **"EI, EI, Estado"**: a demo da alternância; literais.
- **"Classificar uma classe"**, **"um, dois ou três mil, tem essa cara"**, **"contou utilizando uma"**, **"a própria mídia sabe"** (talvez "a própria regex"): literais.
- **Agrupamento:** "todos os cinco estados", "quero que entrada 1 8 1 7", "tirar 8 e 17 horas", "8 7 5, 8 17 ou 8 17", "não possui entre parênteses": a demo exata não dá para reconstruir.
- **"Geeks aqui [...] quem te viu"**, **"todos os caracteres de base"**, **"minúsculos please"**, **"de a maiúscula e maiúscula"**, **"do aos Z maiúsculo ao escutar"**: os intervalos `[a-z]`, `[A-Z]`; literais.

## Raw quotes

- "expressões regulares vão casar com apenas um único caractere"
- "a lista representa um único caractere"
- "sempre que o regex que você colocar aqui não consiga fazer um match [...] ele vai retornar null"
