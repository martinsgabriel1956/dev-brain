---
type: source
title: "Regex, parte 1 (JavaScript Ninja, semana 17, vídeo 01)"
aliases: ["JavaScript Ninja Regex parte 1", "JS Ninja expressões regulares", "01 - Regex - Parte 1"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, expressoes-regulares, regexp, flags, match, caracteres-literais, regex101, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-regex-parte-1.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Regex, parte 1 (JavaScript Ninja, semana 17, vídeo 01)

## TL;DR

Primeiro vídeo da semana 17 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], gravado depois da revisão do desafio 16. Abre o bloco de [[wiki/concepts/regex-expressao-regular|expressões regulares]]: só "o básico", porque regex "vale um curso só pra isso".

- **Para que serve:** "manipular strings": substituir, extrair partes. O que as aulas anteriores fizeram com loops sai menor e "mais legível" com regex ([[wiki/concepts/metodos-de-string-javascript]]).
- **Sintaxe literal:** o padrão vai entre duas barras, `/M/`.
- **Testes no [[wiki/entities/regex101|regex101.com]]**, com sabor JavaScript, sobre um trecho tirado da [[wiki/entities/wikipedia|Wikipédia]].
- **Caracteres literais:** letras e números "representam a si próprios"; `/M/` casa a letra M. Os metacaracteres ficam para depois.
- **Sem flag, só o primeiro match;** `g` (global) traz todos; `i` ignora caixa. A regex é case sensitive.
- **No código:** `texto.match(/m/)` devolve o primeiro; `texto.match(/m/g)`, todos. Cita o objeto `RegExp`.
- Diz que regex "é um tipo primitivo em JavaScript". Não é: é objeto (precisão 1).

## Key Claims

### O que é e para que serve

- "Expressões regulares é algo que existe em várias outras linguagens, não é somente no JavaScript."
- "As expressões regulares servem basicamente para manipular strings": substituir, "pegar algumas partes daquele texto".
- O que foi feito "utilizando alguns loops" (modificar nomes, intercalar letras) "a gente pode fazer [...] utilizando expressões regulares. O código fica menor".
- "Expressões regulares é um tipo primitivo em JavaScript. [...] como número, como booleano, como string, ele também é um tipo primitivo." Contradiz o próprio vídeo, que depois cita "um objeto chamado RegExp" (precisão 1).

### Sintaxe e ferramenta

- "Para utilizar expressões regulares, a gente vai utilizar duas barras"; entre elas, o padrão.
- O regex101 tem "várias ferramentas on-line de teste de regex"; "regex significa regular expression". Escolhe JavaScript entre as linguagens.

### Match e caracteres literais

- Com `M` no campo, a regex "vai casar, ou vai fazer um match [...] com o meu texto".
- Mesmo com outro M maiúsculo no texto, "ele só pegou a primeira", porque, sem flag, a busca para no primeiro resultado.
- "Caracteres literais são basicamente caracteres alfanuméricos, ou seja, letras, números, que eles representam a si próprios." Os "metacaracteres" vêm depois.
- `D` "procura uma letra D no meu texto", testando caractere por caractere ("aqui é o D? Não"). Com palavras, `Manuel` e `contra` casam a sequência inteira.

### Flags g e i

- Flags no regex101: "o g, o m, o i". "O g significa [...] global": a busca "em todo o texto", "trazendo todos os resultados possíveis". "Se eu não uso global [...] ele traz o primeiro resultado que ele achar, acabou."
- "A expressão regular [é case] sensitive": `M` e `m` são diferentes. `m` com `g` dá "13 matches".
- `i` é "case insensitive, ou ignore case": "vai ignorar se é maiúsculo ou minúsculo". "Essas duas flags", `g` e `i`, são as de mais uso.

### RegExp e match

- "A gente tem um objeto chamado RegExp [...] objeto de expressões regulares", que se usa "da mesma forma" que o literal. `/m/` entre barras "é o formato literal".
- A string tem "um método no caso chamado match": tenta "fazer o match do nosso texto com uma expressão regular qualquer". `texto.match(/m/)` traz um m; com `g` no final, todos.
- O próximo vídeo continua do D.

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (sintaxe, flags, ReDoS). O comportamento em JS vem da MDN, marcado `[external]`. Demos reproduzidas no Node 22.23.

1. **Regex não é primitivo.** `[external]` Verificado: `typeof /m/` dá `'object'`, `/m/ instanceof RegExp` dá `true` e `/m/ === /m/` dá `false` (cada literal é um objeto novo). Os primitivos são `string`, `number`, `bigint`, `boolean`, `undefined`, `symbol` e `null` (https://developer.mozilla.org/en-US/docs/Glossary/Primitive). A semana 3 do próprio curso diz que tudo fora dos primitivos é objeto ([[wiki/concepts/tipos-primitivos-javascript]]). O literal tem **sintaxe** própria, como `[]` e `{}` ([[wiki/concepts/estrutura-lexica-javascript]]), mas não é um tipo à parte.
2. **`match` sem resultado dá `null`, não array vazio.** `[external]` Verificado: `'Manuel'.match(/x/g)` dá `null`. `.length` direto no resultado lança `TypeError`; use `(str.match(re) || []).length`. Sem `g`, o retorno traz também `index`, `input` e `groups`; com `g`, só os textos. Para todas as posições, `matchAll` (ES2020) (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/match).
3. **`match` é da string.** `[external]` A aula diz que ele é "propriedade do objeto": é `String.prototype.match`, que recebe uma regex. Do lado da `RegExp` ficam `test` e `exec`. Se receber uma string, ela vira regex: `'a.b'.match('.')` casa o `'a'`, porque o ponto é metacaractere ([[wiki/concepts/metodos-de-string-javascript]]).
4. **Por que `//` não serve.** `[external]` A aula toca na dúvida das "duas barras" de comentário. Um literal regex não pode ser vazio, porque `//` já é comentário de linha. `new RegExp('')` vira `/(?:)/`.
5. **`g` guarda estado em `test`/`exec`.** `[external]` Verificado: com `const r = /a/g`, `r.test('aa')` dá `true`, `true`, `false`, porque `lastIndex` avança. O `match` com `g` não tem esse problema. Armadilha clássica ao reaproveitar a regex num loop ([[wiki/concepts/regex-expressao-regular]]).
6. **Flags além de `g` e `i`.** [skill: cs-fundamentals] `m` (multilinha), `s` (dotAll), `u` (Unicode), `d` (índices); a MDN lista também `v` e `y`. Com `RegExp` também se passa flag: `new RegExp('m', 'gi')`. A forma construtora é a que aceita padrão montado em tempo de execução; texto de usuário tem que ser escapado antes ([[wiki/concepts/regex-expressao-regular]]).
7. **Caixa e Unicode.** [skill: cs-fundamentals] `i` compara sem caixa, mas `\w` não cobre letras acentuadas nem com `u`; para letras de qualquer idioma, `\p{L}` com `u` ([[wiki/concepts/unicode]]).
8. **ReDoS.** [skill: cs-fundamentals] Literais não correm risco, mas quantificadores aninhados como `(a+)+` com entrada de usuário levam a backtracking exponencial. Vale lembrar quando a série chegar aos metacaracteres.
9. **"Vale um curso só pra isso".** Confirma a nota de [[wiki/entities/fabio-akita|Akita]] em [[wiki/sources/historia-do-front-end-akita-ep4]]: regex é tema de estudo próprio para quem manipula strings.
10. **Semana.** O vídeo abre com "após fazer a revisão do desafio da semana 16", e o arquivo se chama `01 - Regex - Parte 1`: semana 17, vídeo 01.
11. **Legenda.** Trocas principais: "no Enem Jailson Fernandes da Silva que"→Ninja. Eu sou o Fernando Daciuk, e; "estilingue"/"estrovenga"→string; "golpes"→loops; "bases"→barras; "RG 101 pontocom"→regex101.com; "sexo"/"rei rex"→regex; "poético"/"e que expressem"→expression; "MET"/"mete"/"Métis"/"mortes"/"Mac"/"no México"→match(es); "meme"/"games"/"game"/"Leme"/"EME"→M; "dedos"/"dias"/"dê"→D; "músicos"→minúsculos; "malucos"→maiúsculos; "que sensitivo"→case insensitive; "FLA II"→flag i; "SP"→RegExp. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/regex101]]: ferramenta on-line dos testes.
- [[wiki/entities/wikipedia]]: origem do texto de exemplo.

## Concepts

- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/string]]
- [[wiki/concepts/tipos-primitivos-javascript]]
- [[wiki/concepts/typeof-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/estrutura-lexica-javascript]]
- [[wiki/concepts/unicode]]

## Open Questions

- **"Duas barras não servem para comentário de linha? Sincero, com comentário de linha."**: provavelmente "sim, servem como comentário de linha"; literal.
- **"Para que essa regex101.com tenha várias ferramentas"**: provavelmente "que é essa regex101.com"; literal.
- **"Eles vão aumentar um pouquinho o tamanho da fonte"**: provavelmente "deixa eu aumentar"; literal.
- **"Todas as letras, todas as letras me coloquei"**, **"eu quero te pegar nesse texto mesmo"**: o pedido de "todas as letras M"; literais.
- **"Alguns caracteres especiais em Muscat"**: talvez "em regex"; **"quem vai vir mais para frente"**: "que a gente vai ver"; literais.
- **"A gente tem algumas leis"**: talvez "regras"; literal.
- **"Dicas de entradas"**, **"uma entrada global"**: provavelmente "flags", "busca global"; literais.
- **"Se eu colocar assim hoje"**, **"se eu tirar o dinheiro"**, **"eu boto um engenheiro"**: tirar ou pôr o `g`; literais.
- **"Seguida do tecido"**: "seguido do T"; **"só aquele bate"**: talvez "match"; **"Não traição"**; **"pelo casal"**; **"um ano minúsculo"** (o m de `Mm`); **"tanto animal quanto"** (M maiúsculo e minúsculo); literais.
- **"Que é regular e que se fecha"**, **"com gente tem permitido tudo"**, **"tem sido violado"**: literais.
- **"Uma variável na Barra igual Barra me chamou Jacques"**, **"o Bayern e o Barra"**: provavelmente `var a = /m/`; literais.
- **"Todo o desenho desse texto"**, **"como quem escala isso"**, **"qualquer vantagem [...] fazê-lo de"**: literais.
- **Flags padrão do regex101.** A aula mostra "g, m, i" já marcadas; hoje o padrão do site pode ser outro. Não verificado.

## Raw quotes

- "expressões regulares vale um curso só pra isso"
- "as expressões regulares servem basicamente para manipular strings"
- "caracteres literais [...] representam a si próprios"
