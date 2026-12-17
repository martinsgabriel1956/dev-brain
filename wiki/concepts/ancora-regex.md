---
type: concept
title: "Âncora (regex)"
aliases: ["âncora", "anchor", "^ regex", "$ regex", "início de string", "fim de string", "flag m", "multiline", "\\b", "word boundary"]
date_created: 2026-12-01
date_updated: 2026-12-16
source_count: 2
tags: [regex, ancora, flags, multiline, javascript, cs-fundamentals]
skill: cs-fundamentals
status: stub
---

# Âncora (regex)

Parte de uma [[wiki/concepts/regex-expressao-regular|regex]] que casa uma **posição**, não um caractere: não consome texto, só exige que o ponto atual seja o começo, o fim ou uma fronteira. [skill: cs-fundamentals] `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Assertions

| Âncora | Casa em | Com a flag `m` |
|---|---|---|
| `^` | início da string | início de cada linha |
| `$` | fim da string | fim de cada linha |
| `\b` | fronteira entre `\w` e não `\w` | igual |
| `\B` | onde não há fronteira | igual |

- O `^` só é âncora **fora** de uma [[wiki/concepts/classe-de-caracteres-regex|classe]]: em `[^abc]` nega, e em `[a^]` é literal.
- Sem âncora, a regex procura o padrão **em qualquer lugar**: validar com `/\d{4}/` aceita `'abc1234xyz'`. Para validar o texto inteiro, `^...$`.
- Em JS, `$` sem `m` não casa antes de um `\n` final (`/a$/.test('a\n')` é `false`), ao contrário de Python e Perl. Com `m`, os fins de linha são `\n`, `\r`, U+2028 e U+2029.
- `m` muda só as âncoras; quem faz o ponto atravessar a quebra é a flag `s`.
- `\b` usa a definição ASCII de `\w`: em `'é1'`, há fronteira entre `é` e `1`.
- Lookahead e lookbehind (`(?=...)`, `(?<=...)`) também são asserções de largura zero, mas de padrão, não de posição fixa.

Verificado no Node 22.23.

## No JavaScript Ninja, semana 19, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-outros-simbolos-regex]], o circunflexo "fora de uma lista [...] vai funcionar como um caractere de início de string" e o cifrão "representa fim [de] string", sempre "a última coisa que você vai adicionar". `^<.*>$` testa se um trecho de HTML abre e fecha com tag. Com a flag `m` (multiline), o `^` "faz, na verdade, um início de linha": "cada linha vai ser uma string", e `^<.*>$` com `gm` casa as três linhas; sem `m`, nada. `[external]` O "nada" vem do ponto, que para no `\n`; com `s`, a mesma regex casa o texto todo (verificado).

## `!^` e `!$` no Bash não são âncoras

[[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]] explica `!^` e `!$` pela regex: início e fim da linha. Serve como macete, mas na [[wiki/concepts/expansao-de-historico]] os símbolos escolhem **palavras** do comando anterior: `^` é o primeiro argumento (palavra 1) e `$` é a última palavra. O começo de fato, o comando, é `!!:0`.

## Key sources

- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: JavaScript Ninja, semana 19, vídeo 01: ^, $ e a flag m
- [[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]] — `^` e `$` como macete para primeiro e último argumento
