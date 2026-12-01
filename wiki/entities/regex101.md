---
type: entity
title: "regex101"
aliases: ["regex101.com", "Regex101"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 4
tags: [ferramenta, regex, site, javascript]
skill: cs-fundamentals
status: stub
---

# regex101

Site para testar expressões regulares (https://regex101.com). Você escolhe o sabor (JavaScript, PCRE, Python e outros), cola um texto e vê os matches enquanto edita o padrão e as flags.

Em [[wiki/sources/javascript-ninja-regex-parte-1]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] o usa para as primeiras regex do [[wiki/entities/javascript-ninja|JavaScript Ninja]], com sabor JavaScript e um trecho da [[wiki/entities/wikipedia|Wikipédia]]. Na tela aparecem caracteres literais, o primeiro match sem flag, todos com `g` e sem caixa com `i` ([[wiki/concepts/regex-expressao-regular]]). "Regex significa regular expression".

`[external]` O sabor importa: um padrão aceito em PCRE pode não valer em JavaScript, e o inverso também. Teste no sabor do motor que vai rodar o código.

## No JavaScript Ninja, semana 17, vídeo 02

Em [[wiki/sources/javascript-ninja-regex-parte-2]], as classes de caracteres, a alternância e os intervalos são mostrados "fora de JavaScript", no testador, "só para você visualizar como é que funciona" ([[wiki/concepts/classe-de-caracteres-regex]]).

## No JavaScript Ninja, semana 18, vídeo 02

Em [[wiki/sources/javascript-ninja-regex-negacao]], o que "não tem fundo" na tela "significa que não foi feito match"; o fundo alterna azul claro e azul escuro para separar matches vizinhos (inferido que a tela seja o regex101, como na semana 17).

## No JavaScript Ninja, semana 18, vídeo 03

Em [[wiki/sources/javascript-ninja-regex-repetidores]], o painel "Match Information" "vai dizer quantos matches você fez" e mostra cada grupo de captura; é por ele que a aula confere as três capturas de chave e valor da query string.

## Key sources

- [[wiki/sources/javascript-ninja-regex-parte-1]]: JavaScript Ninja, semana 17, vídeo 01: testes de literais e flags g e i
- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: demos de classes e intervalos
- [[wiki/sources/javascript-ninja-regex-negacao]]: JavaScript Ninja, semana 18, vídeo 02: fundo azul marca os matches
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: painel Match Information
