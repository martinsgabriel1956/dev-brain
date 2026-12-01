---
type: source
title: "Métodos de string onde podemos usar regex (JavaScript Ninja, semana 19, vídeo 02)"
aliases: ["JavaScript Ninja métodos de string com regex", "JS Ninja match, replace, split e search", "02 - Métodos de string onde podemos usar regex"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, metodos-de-string, match, replace, split, search, indexof, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-metodos-de-string-com-regex.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Métodos de string onde podemos usar regex (JavaScript Ninja, semana 19, vídeo 02)

## TL;DR

Segundo vídeo da semana 19 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 6,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Lista os quatro [[wiki/concepts/metodos-de-string-javascript|métodos de string]] que aceitam [[wiki/concepts/regex-expressao-regular|regex]]:

- **`match`**: devolve um array com os matches (com `g`, todos) ou `null` se não casar ([[wiki/concepts/null-e-undefined]]). Serve para checar se a entrada do usuário casa com uma regex.
- **`replace`**: regex no primeiro argumento; no segundo, texto fixo ou uma função que recebe as capturas ([[wiki/concepts/grupo-de-captura-regex]]).
- **`split`**: novidade com regex. `'...'.split(/\D/)` quebra o CPF onde não é dígito e devolve só os grupos de números ([[wiki/concepts/array]], [[wiki/concepts/classe-de-caracteres-regex]]).
- **`search`**: novo. Como `indexOf`, mas com regex: devolve o índice do primeiro match ou `-1`, e ignora a flag `g`.
- Próximo vídeo: o construtor `RegExp`, em [[wiki/sources/javascript-ninja-objeto-regexp]].

## Key Claims

### match

- "Você vai ter uma string, por exemplo Fernando"; casar com "nando" é "verificar se tem um n, seguido de um a, seguido de um n" e assim por diante.
- Com `n` e "o g no final, ele vai fazer um match com todos os n": "um array com dois itens".
- Sem match, "ele vai retornar null". "Ou ele retorn[a] o array com todos os matches que ele fez, ou [...] null."
- Uso: "verificar se a string que foi a entrada pelo usuário casou com uma determinada regex".

### replace

- "Nós também já conhecemos": a regex vai no primeiro argumento; o outro pode ser um valor fixo "ou uma função".
- A função "vai retornar o valor que vai ser substituído", e "os parâmetros dessa função são as capturas que vão ser feitas na tua regex".

### split

- "Já conhecemos, mas ainda não vimos utilizando" com regex. `split('.')` no CPF "vai converter esse cara num array", "quebrando exatamente no ponto e removendo o ponto".
- Para "que somente os números fiquem no array", quebra "onde não é número": "barra D maiúsculo". Some o ponto e "o traço".
- "Como ele é um método de string, você consegue utilizar regex também"; exemplos maiores ficam "depois".

### search

- "Ainda existe outro método que a gente ainda não viu: é o método search." Busca o ponto e "vai trazer pra mim exatamente o índice"; com o `f`, "ele vai trazer menos um".
- "É basicamente como funciona o indexOf", "só que com o search eu consigo utilizar uma expressão regular".
- "Ele independe se você utiliza a flag [...] g, global", porque "vai fazer a busca até ele encontrar o primeiro item".

### Fecho

- "Tem quatro métodos de string [...] com expressão regular: match, o replace, o split e o search", para "substituição de strings ou busca em strings".
- "No próximo vídeo vai conhecer o construtor", citado "na primeira aula" de regex ([[wiki/sources/javascript-ninja-regex-parte-1]]).

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (Sintaxe Essencial, Extração e Parsing). Comportamento em JS da MDN ([[wiki/entities/mdn-web-docs]]), marcado `[external]`. Demos no Node 22.23.5.

1. **`match` sem `g` não é "a quantidade de matches".** `[external]` Sem `g`, o array traz o **primeiro** match, suas capturas e `index`: `'Fernando'.match(/(n)(d)/)` dá `['nd', 'n', 'd']` com `index: 5`. Com `g`, só os matches inteiros (`['nd']`), sem capturas. Para os dois juntos, `matchAll` (verificado).
2. **`search` com string vira regex.** `[external]` `'Fernando'.search('.')` dá `0`, não `-1`: o argumento é convertido em `RegExp`, e `.` casa qualquer caractere. `indexOf('.')` dá `-1`. Para o ponto literal, `search(/\./)` (verificado). Mesmo cuidado com `match('.')`.
3. **`search(/f/)` dá `-1` por causa da caixa.** `[external]` "Fernando" começa com `F` maiúsculo; `/f/i` dá `0` (verificado). A aula não diz o texto de teste; se era "Fernando", o `-1` vem daí.
4. **`search` ignora `g` e `lastIndex`.** `[external]` Com `r = /n/g` e `r.lastIndex = 5`, `'Fernando'.search(r)` dá `3` e não mexe no `lastIndex` (verificado). O `test`/`exec` com `g` guardam estado; o `search` não ([[wiki/concepts/regex-expressao-regular]]).
5. **`split` com regex: separadores e capturas.** `[external]` `'123.456.789-00'.split(/\D/)` dá `['123', '456', '789', '00']`; `split('.')` deixa `'789-00'` junto. Se a regex tiver grupo, o separador capturado entra no array: `'a1b2'.split(/(\d)/)` dá `['a', '1', 'b', '2', '']`. `split(/\s*,\s*/)` limpa espaços em volta da vírgula; o segundo argumento limita o número de itens (verificado) ([[wiki/concepts/metodos-de-array-javascript]]).
6. **Validar CPF não é só quebrar.** [skill: cs-fundamentals] `split(/\D/)` normaliza a entrada, mas os dígitos verificadores exigem cálculo; regex só confere o formato ([[wiki/concepts/validacao-de-entrada]]).
7. **Faltou `test`, `matchAll` e `replaceAll`.** `[external]` `RegExp.prototype.test` dá `true`/`false`, a forma direta de "a entrada casou?"; `matchAll` (ES2020) itera matches com capturas e índice; `replaceAll` (ES2021) exige `g` se receber regex (`'aa'.replaceAll(/a/, 'b')` lança `TypeError`) (verificado).
8. **Legenda.** Trocas principais: "um curso JavaScript que Ninja"→o curso JavaScript Ninja; "da Silva que"→Daciuk, e; "swing"/"mais suingue"→string/uma string; "reflexo"/"rede Rex"/"rede"/"região"/"Resex"/"RGS"/"sexo"/"geeks"/"menina de sexo"→regex/determinada regex; "Met"/"MET"/"México"/"mete"/"Métis"→match/matches; "Metro"/"metros"→método/métodos; "rei"/"REI"/"não Rei"→array/num array; "nu"/"retornando"→null/retorna null; "Egito"→g; "replay"/"replays"→replace; "Torre de Hex"→tua regex; "seja"/"Cech"/"site"/"6"→search; "link"/"indício"/"inusitado"→índice; "em off"/"Index off"/"índico"→indexOf; "fala é"→flag g; "consultor"→construtor. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/grupo-de-captura-regex]]
- [[wiki/concepts/classe-de-caracteres-regex]]
- [[wiki/concepts/null-e-undefined]]
- [[wiki/concepts/array]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/validacao-de-entrada]]

## Open Questions

- **"Ele vai receber por parâmetro Anthony Jacques"**: provavelmente "uma regex" ou "a expressão"; literal.
- **"casar com o nando"** (legenda: "a Commando"), **"seguido de um a"**, **"seguido de um o"** (legenda: "ar", "show") e o `[d]` inserido: reconstruídos pelo exemplo "Fernando"; confiança média.
- **"ele retorna com mais time"**: provavelmente "um array"; literal.
- **"parece que você viu o match"**, **"se ele fazer o match"**, **"o match vai pressionar"** (talvez "funcionar"): literais.
- **"ou ele vai retornar, vai retornar null, vai retornar null"** (legenda: "vai se tornar um vai tornando"): reconstruído; confiança média.
- **"fazer um match aqui com você"**: talvez a letra `u`, que "Fernando" não tem; literal.
- **"o método do match, você tem isso"** (legenda: "o Metro do Metro"): reconstruído.
- **"como o segundo parâmetro, mas, ou uma função"**: a regex é o primeiro argumento; a fala provavelmente quis dizer "e como segundo, uma string ou uma função"; literal.
- **"substituir o Baixinho"**: literal.
- **"pra trocar de regex"**: talvez "pra trabalhar com regex"; literal.
- **"o CPF 1 2 2 3 3 3 4 4"**, **"fazer um replace"** (é o `split`), **"o ponto [...] separando 1 do 2 2 3, e o traço separando o 3 o 4"**: o CPF de teste ditado; literais.
- **"onde os números"**, **"na minha rede"** (talvez "string"), **"esta miniatura explica"** (talvez "a expressão regular"), **"o escolhido"** (talvez "o split"): literais.
- **"Politicalha, que da hora"**, **"coisas legais que ele não consegue fazer"** (provavelmente "consegue"), **"esse cliente"** (provavelmente "esse split"): literais.
- **"Coloquei search Serafim. 6."**: o resultado do `search` era 6; o texto de teste não aparece; literal.
- **"Quem te viu lá"**, **"Se ele utilizar o indexOf ora aqui"**, **"utilizo mais"**, **"no Enem"**, **"Só ele encontrou"**, **"em que pode utilizar [...], que: match"**, **"que te ouviu falar"**: literais.

## Raw quotes

- "ou ele retorn[a] o array com todos os matches que ele fez, ou [...] null"
- "como ele é um método de string, você consegue utilizar regex também"
- "é basicamente como funciona o indexOf"
