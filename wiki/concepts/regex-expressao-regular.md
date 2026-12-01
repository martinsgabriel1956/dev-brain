---
type: concept
title: "Regex (Expressões Regulares)"
aliases: ['regex', 'regexp', 'expressão regular']
date_created: 2026-10-14
date_updated: 2026-12-01
source_count: 11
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

## No JavaScript Ninja, semana 18, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-continuacao-de-regex]], a revisão da semana 17 ganha `\s` (espaço em branco, que casa também tabulação e quebra de linha), `\n`, `\t` e o ponto (qualquer caractere menos quebra de linha). Cada token casa **um** caractere: dois dígitos são `\d\d`, e `g` só faz a busca continuar pelo texto. Os "repetidores" (quantificadores) ficam para o vídeo seguinte. `[external]` Com a flag `s` o ponto casa também `\n`; em `new RegExp('\s')` a string engole a barra e o padrão vira `/s/`, então escreva `'\\s'` (verificado no Node 22).

## No JavaScript Ninja, semana 18, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-negacao]], a negação: `[^abc]` (circunflexo "dentro da lista"), e a maiúscula que inverte o atalho (`\W`, `\D`, `\S`); `[\S\s]` pega "todos os caracteres". Depois, o primeiro "repetidor", o intervalo `{n,m}` ([[wiki/concepts/quantificador-regex]]). `[external]` O `^` fora da classe é âncora de início, não negação; `{n,m}` é guloso e `{0,m}` casa vazio (verificado no Node 22).

## No JavaScript Ninja, semana 18, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-repetidores]], os repetidores fecham a sintaxe básica ([[wiki/concepts/quantificador-regex]]) e entram três usos "mais reais": validar URL (`https?:\/\/\w+\.\w+...`), validar e-mail (`[\w+]+@\w+\.\w+(\.\w+)?`) e extrair chave e valor da query string (`[?&](\w+)=(\w+)` com `replace` e função). `[external]` Sem `^`/`$` a regex só testa se o texto **contém** o padrão; para URL e query string, `URL` e `URLSearchParams` fazem melhor (verificado no Node 22).

## No JavaScript Ninja, semana 19, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-outros-simbolos-regex]], "a última parte de expressões regulares": [[wiki/concepts/ancora-regex|âncoras]] `^` e `$`; flags `g`, `i` ("ignore case", o mesmo que `[tT]`) e `m` (multiline, `^`/`$` por linha); `?` como opcional e como não guloso ([[wiki/concepts/quantificador-regex]]); `(?:...)` e `\1`/`\2` ([[wiki/concepts/grupo-de-captura-regex]]). O texto de teste é HTML. `[external]` Regex não dá conta de tags aninhadas (`<div><div>x</div></div>`); para HTML de verdade, um parser.

## No JavaScript Ninja, semana 19, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]], a regex entra nos quatro [[wiki/concepts/metodos-de-string-javascript|métodos de string]]: `match`, `replace`, `split` e `search`. O construtor `RegExp` fica para o vídeo seguinte. `[external]` `search` não usa `g` nem `lastIndex`; para só testar, `regex.test(texto)`.

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], o objeto `RegExp`: `new RegExp(string)` cria a mesma regex que o literal, mas a string consome uma barra, então `\d` vira `'\\d'` ("o escape de escape", [[wiki/concepts/sequencia-de-escape]]). Métodos da própria regex: `test` (`true`/`false`; "não é um método de string") e `exec`, que com `g` traz um match por chamada e guarda a posição em `lastIndex` até devolver `null`. Sem `g`, o `while` com `exec` travou o navegador. `[external]` `test` com `g` também guarda estado (`true`, `false`, `true`); `while (/\d/g.exec(s))` com literal recriado nunca termina; `matchAll` substitui o laço (verificado no Node 22).

## Key sources

- [[wiki/sources/historia-do-front-end-akita-ep4]]
- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: replace só troca a primeira; /g e replaceAll
- [[wiki/sources/javascript-ninja-regex-parte-1]]: JavaScript Ninja, semana 17, vídeo 01: literais, match, flags g e i, RegExp
- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: \w, \d, |, classes, grupos, intervalos
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: [A-z], escape, replace com g, $1/$&, função
- [[wiki/sources/javascript-ninja-continuacao-de-regex]]: JavaScript Ninja, semana 18, vídeo 01: \s, \n, \t, ponto; um token, um caractere
- [[wiki/sources/javascript-ninja-regex-negacao]]: JavaScript Ninja, semana 18, vídeo 02: [^...], \W/\D/\S, [\s\S], {n,m}
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: repetidores; URL, e-mail e query string
- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: JavaScript Ninja, semana 19, vídeo 01: ^, $, flags g/i/m, ? não guloso, (?:), \1
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: JavaScript Ninja, semana 19, vídeo 02: os quatro métodos de string com regex
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: new RegExp, escape duplo, test, exec e lastIndex
