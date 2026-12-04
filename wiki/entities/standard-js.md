---
type: entity
title: "Standard JS (standard e semistandard)"
aliases: ["standard", "JavaScript Standard Style", "Standard JS", "standardjs", "semistandard"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 1
tags: [javascript, linter, estilo-de-codigo, ponto-e-virgula, ferramenta]
skill: lang-dynamic
status: stub
---

# Standard JS

Guia de estilo de JavaScript que já vem como ferramenta (pacote `standard`, 17.1.2 no npm em 2026-12-04), montado sobre o [[wiki/entities/eslint|ESLint]]: sem configuração e sem opção de mudar regra. Regras marcantes: sem ponto e vírgula, aspas simples, dois espaços, espaço depois de palavra-chave e antes do parêntese da função, nada de variável não usada. O **semistandard** (17.0.0) é o mesmo com ponto e vírgula `[external]`.

## No JavaScript Ninja

Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] diz que é o que usa "ultimamente": em vez de copiar a config do JSCS ou do JSHint de projeto em projeto, instala e "já está funcionando". A página do Standard explica por que dispensar `;` e o cuidado com linhas que começam com `(` ou `[` ([[wiki/concepts/insercao-automatica-de-ponto-e-virgula]], [[wiki/concepts/linter]]).

## Key sources

- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: Standard e semistandard
