---
type: concept
title: "Regex (Expressões Regulares)"
aliases: ['regex', 'regexp', 'expressão regular']
date_created: 2026-10-14
date_updated: 2026-12-01
source_count: 5
tags: [regex, texto, cs-fundamentals, perl, javascript]
skill: tech-mentor-frontend
status: draft
---

# Regex (Expressões Regulares)

Notação para casar padrões em texto. [[wiki/entities/fabio-akita]] ([[wiki/sources/historia-do-front-end-akita-ep4]]) diz que o mundo conheceu regex via Perl no CGI e a coloca como item obrigatório de estudo para quem manipula strings. Ver [[wiki/concepts/cgi-common-gateway-interface]].

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], `replace` com string troca só a primeira ocorrência, e a aula usa `split`/`join` para trocar todas. `[external]` O caminho com regex é `replace(/n/g, 'z')`; desde o ES2021, `replaceAll('n', 'z')` (verificado no Node 22) ([[wiki/concepts/metodos-de-string-javascript]]).

## No JavaScript Ninja, semana 17, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-1]], a série abre o bloco de regex, só "o básico", porque o tema "vale um curso só pra isso". Regex serve para "manipular strings" e substitui loops por código "menor" e "mais legível". O padrão vai entre duas barras (`/M/`) e é testado no [[wiki/entities/regex101]]. **Caracteres literais** (letras e números) "representam a si próprios"; os metacaracteres ficam para depois. Sem flag, só o primeiro match; `g` traz todos; `i` ignora caixa (a regex é case sensitive). No código, `texto.match(/m/g)`; o construtor `RegExp` é citado.

Precisões `[external]` (MDN, verificadas no Node 22): regex **não é primitivo** (`typeof /m/` é `'object'`, [[wiki/concepts/tipos-primitivos-javascript]]); `match` sem resultado dá `null`, não `[]`; `match` é de `String.prototype`, e a `RegExp` tem `test`/`exec`; com `g`, `test`/`exec` guardam `lastIndex` (`/a/g.test('aa')` três vezes dá `true`, `true`, `false`); `//` é comentário, então a regex vazia é `/(?:)/`. [skill: cs-fundamentals] Outras flags: `m`, `s`, `u`, `d` (e `v`, `y`); `new RegExp(padrao, 'gi')` para padrão dinâmico, sempre escapando texto de usuário; ReDoS com quantificadores aninhados (`(a+)+`) em entrada não confiável.

## No JavaScript Ninja, semana 17, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-2]], `\w` ("alfanumérico") e `\d` (dígito), alternância com `|` ("ou lógico"), [[wiki/concepts/classe-de-caracteres-regex|classes de caracteres]] entre colchetes (`[123]`, "um único caractere"), agrupamento com parênteses e intervalos com traço (`[0-9]`, `[a-z]`, `[A-Za-z0-9]`). `match` sem resultado devolve `null`. `[external]` `\w` inclui `_` e exclui acentuadas; `|` tenta as alternativas na ordem escrita (`'ab'.match(/a|ab/)` dá `'a'`); parênteses capturam (`(?:...)` só agrupa); `[A-z]` casa `_` e `^` (verificado no Node 22).

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], a ordem dos intervalos vem da tabela Unicode (`[A-z]` pega `[ \ ] ^ _` e a crase, então use `[A-Za-z]`), o escape resolve "dúvida de algum caractere" e a regex entra no `replace`: sem `g` troca só o primeiro, com `g` todos; [[wiki/concepts/grupo-de-captura-regex|grupos de captura]] com `$1`, `$2`, `$&`; e função como segundo argumento para tratar cada match. `[external]` Com a flag `u`, escape desnecessário é `SyntaxError` (`/\a/u`, `/\-/u`); o traço "esquisito" do texto é o meia-risca U+2013 (verificado no Node 22).

## Key sources

- [[wiki/sources/historia-do-front-end-akita-ep4]]
- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: replace só troca a primeira; /g e replaceAll
- [[wiki/sources/javascript-ninja-regex-parte-1]]: JavaScript Ninja, semana 17, vídeo 01: literais, match, flags g e i, RegExp
- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: \w, \d, |, classes, grupos, intervalos
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: [A-z], escape, replace com g, $1/$&, função
