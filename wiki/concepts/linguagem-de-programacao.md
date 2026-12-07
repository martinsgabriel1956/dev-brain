---
type: concept
title: "Linguagem de programação"
aliases: ["programming language", "regras léxicas e sintáticas", "léxica", "sintática"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 3
tags: [linguagem-de-programacao, analise-lexica, analise-sintatica, fundamentos]
skill: cs-fundamentals
status: draft
---

# Linguagem de programação

Conjunto de regras **léxicas** (ortografia) e **sintáticas** (gramática) para se escrever programas ([[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]).

| | Língua portuguesa | Código |
|---|---|---|
| **Léxica:** palavras isoladas | "cachorro" × "caxorro" | `main` × `maim` (exemplo do curso; ver ressalva) |
| **Sintática:** a sentença inteira | "O cachorro está com fome" × "A cachorro está com fome" | `x = 2 + y;` × `x = + 2 y;` |

## Mesma lógica, regras diferentes

O programa que lê dois números e mostra a média fica parecido em C, C++, C# e Java: a lógica é a mesma, mudam as regras de escrita. É a mesma tese de [[wiki/concepts/logica-de-programacao]]: a linguagem traduz a lógica.

## O que a analogia escolar deixa de fora `[skill: cs-fundamentals]`

- O compilador tem uma **terceira** checagem, a análise semântica (tipos, nomes declarados). `int x = "texto";` passa no léxico e no sintático e cai nela. Ver [[wiki/concepts/compilador]].
- `maim` é um identificador válido para o lexer; o erro de digitar `maim` em vez de `main` só aparece no linker (C) ou ao executar (Java). Erro léxico é caractere inválido, string sem fechar, número malformado.

## Relações

- [[wiki/concepts/compilador]]: quem aplica as regras (lexer, parser, semântica).
- [[wiki/concepts/estrutura-lexica-javascript]]: as regras léxicas de uma linguagem real.
- [[wiki/concepts/paradigmas-de-programacao]]: outro eixo de classificação.
- [[wiki/concepts/modelos-de-execucao]]: compilada, interpretada ou híbrida descreve a implementação, não a linguagem.

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]: definição, exemplos léxico e sintático, programa da média em quatro linguagens
- [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]: primeira das quatro necessidades
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]: quadros e código completo
