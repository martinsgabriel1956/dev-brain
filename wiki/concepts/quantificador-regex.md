---
type: concept
title: "Quantificador (regex)"
aliases: ["quantifier", "quantificador", "repetidor (regex)", "repetidores", "intervalo regex", "{n,m}", "guloso", "greedy", "lazy"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 3
tags: [regex, quantificador, javascript, cs-fundamentals]
skill: cs-fundamentals
status: draft
---

# Quantificador (regex)

Parte de uma [[wiki/concepts/regex-expressao-regular|regex]] que diz quantas vezes o **item anterior** se repete: um caractere, uma [[wiki/concepts/classe-de-caracteres-regex|classe]] ou um [[wiki/concepts/grupo-de-captura-regex|grupo]]. Sem ele, cada token casa um caractere só, e dois dígitos são `\d\d`. [skill: cs-fundamentals] `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Quantifiers

| Forma | Repete | Exemplo |
|---|---|---|
| `{n}` | exatamente n | `\d{4}` (ano) |
| `{n,}` | n ou mais | `\d{2,}` |
| `{n,m}` | de n a m | `\d{2,4}` |
| `*` | 0 ou mais (= `{0,}`) | `a*` |
| `+` | 1 ou mais (= `{1,}`) | `\d+` |
| `?` | 0 ou 1 (= `{0,1}`) | `colou?r` casa "colour" e "color" |

## Guloso × preguiçoso

- Por padrão o quantificador é **guloso**: pega o máximo e só devolve se o resto do padrão falhar. `'<b>x</b><b>y</b>'.match(/<b>.*<\/b>/)` pega a linha toda.
- Com `?` depois, vira **preguiçoso**: pega o mínimo. `/<b>.*?<\/b>/` pega só `<b>x</b>`; `'12345'.match(/\d{2,4}?/g)` dá `['12', '34']`.
- `{0,m}` e `*` aceitam zero repetições, então casam a string vazia: `'ab1'.match(/\d{0,4}/g)` dá `['', '', '1', '']`.
- Não existe `{,m}` em JS: sem `u` é texto literal, com `u` é `SyntaxError`.

Verificado no Node 22.23.

## Custo

[skill: cs-fundamentals] O motor do JS testa alternativas com [[wiki/concepts/backtracking|backtracking]]. Quantificador dentro de quantificador sobre o mesmo texto (`(a+)+`, `(a|aa)+`) pode explodir de forma exponencial numa entrada que quase casa: é o ReDoS. Em entrada não confiável, evite aninhar e limite o tamanho.

## No JavaScript Ninja, semana 18, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-negacao]], os quantificadores aparecem como "repetidores", e o primeiro é "o intervalo [...] representado [...] pelas chaves": "o item que vem antes desse intervalo [...] vai se repetir no mínimo n vezes e no máximo m vezes". `\d{2,4}` pega números de dois a quatro dígitos, e um dígito sozinho fica de fora. "Você não precisa ficar gravando na cabeça": consulte quando precisar. `[external]` `{n,m}` é guloso (seis dígitos dão `1234` e `56`), e `{0,4}` casa vazio.

## No JavaScript Ninja, semana 18, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-repetidores]], os outros repetidores: `{n,}` ("intervalo aberto", "n ou mais vezes"), `{n}` ("sem a vírgula", exatamente), `?` ("zero ou uma ocorrência"), `+` ("uma ou mais") e `*` ("zero ou mais"); "sempre os caracteres repetidores vão estar relacionados ao item anterior". `\w+` casa palavras; `https?` deixa o s opcional; `(\.\w+)?` deixa um grupo inteiro opcional. `[external]` `{n}` não isola o número (`\d{4}` casa `1234` em `123456`; use `\b`); `{0,}`/`*` casam vazio (verificado no Node 22).

## No JavaScript Ninja, semana 19, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-outros-simbolos-regex]], "o caractere de interrogação, ele tem dois usos": depois de um caractere, "um ou zero"; "após [...] um repetidor", repetição "não gulosa". A regex de tags gulosa vai do `<h1>` até "o último sinal de menor do footer"; com `.*?` faz o match "com o mínimo de caracteres necessários"; a lista negada (`[^<]*`) é a alternativa. `[external]` `+?`, `??` e `{n,m}?` também existem; na demo, `.*?` e `[^<]*` dão o mesmo resultado (verificado).

## Key sources

- [[wiki/sources/javascript-ninja-regex-negacao]]: JavaScript Ninja, semana 18, vídeo 02: repetidores; intervalo {n,m}
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: {n,}, {n}, ?, +, * e exemplos
- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: JavaScript Ninja, semana 19, vídeo 01: ? opcional e não guloso; guloso × lista negada
