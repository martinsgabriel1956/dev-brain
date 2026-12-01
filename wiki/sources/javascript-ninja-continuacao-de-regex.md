---
type: source
title: "Continuação de regex (JavaScript Ninja, semana 18, vídeo 01)"
aliases: ["JavaScript Ninja continuação de regex", "JS Ninja \\s \\n \\t e ponto", "01 - Continuação de Regex"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, classe-de-caracteres, espaco-em-branco-regex, quebra-de-linha, tabulacao, ponto-regex, flag-g, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-continuacao-de-regex.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Continuação de regex (JavaScript Ninja, semana 18, vídeo 01)

## TL;DR

Primeiro vídeo da semana 18 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], gravado depois da revisão do desafio 17. Continua [[wiki/sources/javascript-ninja-regex-parte-3]] e prepara os repetidores (quantificadores), anunciados para "o próximo vídeo".

- **Revisão:** lista entre colchetes ("corresponde a um dos caracteres"), grupo/captura com parênteses, `\w` e `\d` ([[wiki/concepts/classe-de-caracteres-regex]], [[wiki/concepts/grupo-de-captura-regex]]).
- **Novos atalhos:** `\s` (espaço em branco, que também casa tabulação e quebra de linha), `\n` (quebra de linha, invisível), `\t` (tabulação) e `.` (qualquer caractere menos quebra de linha).
- **Um token, um caractere:** cada atalho casa **um** caractere; para dois, repete-se (`\d\d`, `\w\w...`). `g` só faz a busca continuar pelo texto, não muda o tamanho do match.
- **Sequência:** `\d\d` não pega "número, número, espaço"; para isso, `\d\d` seguido de `\s` ou de um espaço literal.
- Anuncia os repetidores para "o próximo vídeo".

## Key Claims

### Revisão

- A lista são "os colchetes, que corresponde a um dos caracteres que estiverem dentro da lista"; "os próprios caracteres alfanuméricos representam a si próprios dentro da [...] lista".
- Os parênteses "consegue[m] agrupar itens e também [...] fazer captura de trechos específicos" ([[wiki/concepts/grupo-de-captura-regex]]).
- `\w`: letras maiúsculas e minúsculas, "os caracteres de 0 a 9 e também o caractere underscore". `\d`: "os números de 0 a 9".

### Cada caractere, um match

- "Cada caractere que indicou aqui representa apenas uma letra, ou seja, ele faz um único match", "inclusive na lista".
- Com `g`, "não pego somente a primeira correspondência": "fiz 15 correspondências da letra" (o `a`).
- `abc` procura a sequência; para "ou A ou B ou C", o pipe entre as letras ou a lista `[abc]` ([[wiki/concepts/classe-de-caracteres-regex]]).

### \s, \n e \t

- "O barra s, ele representa espaços em branco"; no texto de teste, 47 matches.
- `\n` "é uma quebra de linha, ou a nova linha", caractere "que não [é] visível a olho humano": sem quebra no texto, nenhum match; a cada Enter, um match novo.
- `\s` "faz o match também com [...] os caracteres de quebra de linha" e com a tabulação: "pega todos os caracteres que são representação de espaço em branco, quebra de linha e tabulação".
- `\t` é "o caractere Tab, de tabulação", "que às vezes [...] pode ser que a gente precisa dele".

### O ponto

- "O caractere ponto [...] significa qualquer caractere exceto quebra de linha." Casa "todas as letras, todos os números, todos os caracteres que não sejam quebra de linha".
- Demo: com quebras de linha novas a contagem fica em 221; tirando caracteres, cai (226, 225). "Ele pega novamente espaço em branco [...]. Ele só não casa com caracteres de quebra de linha."

### Rumo aos repetidores

- "Se eu quiser dois caracteres [...] eu vou ter que colocar um ponto pra cada caractere, ou uma barra w pra cada caractere."
- `\w` repetido 13 vezes casa "abolicionista", que "tem 13 letras"; `\w` "não casa com espaço em branco".
- "Sem o g, a primeira correspondência, ele já para de procurar."
- `\d\d` com `g` pega todos os pares; `\d\d\d` não pega "um número, outro número e um espaço em branco"; "barra d, barra d" mais o espaço casa "número, número e espaço em branco". O espaço pode ir "diretamente" ou como `\s`.
- "Expressões regulares são isso: [...] se casam somente com um único caractere" por token. "Os repetidores, a gente vai ver no próximo vídeo."

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (Sintaxe Essencial, Flags). Comportamento em JS da MDN, marcado `[external]`. Demos no Node 22.23.

1. **O ponto não exclui `\t` nem o espaço.** A frase "exceto quebra de linha, que é o barra n, e o barra t e o barra s" pode ser lida como se o ponto excluísse os três; a própria demo mostra o contrário (o ponto "pega novamente espaço em branco"). Verificado: `'a b\tc\nd'.match(/./g)` dá `['a', ' ', 'b', '\t', 'c', 'd']`.
2. **"Quebra de linha" do ponto é mais que `\n`.** `[external]` O ponto também não casa `\r`, U+2028 e U+2029 (os *line terminators* do JS); verificado com `/./.test('\r')` → `false`. Com a flag `s` (dotAll, ES2018), o ponto casa tudo: `/a.b/s.test('a\nb')` → `true`. Antes do ES2018, o truque é `[\s\S]` (ou `[^]`, só em JS) ([[wiki/concepts/classe-de-caracteres-regex]]).
3. **`\s` é maior do que a skill diz.** [skill: cs-fundamentals] A referência dá `\s` = `[\t\n\r\f\v ]`. `[external]` Em JS, `\s` inclui também os espaços Unicode: NBSP (U+00A0), U+2028/U+2029, U+FEFF e a categoria Zs. Verificado: `/\s/.test(' ')` → `true`. Não inclui o *zero width space* (U+200B). Texto copiado da web costuma trazer NBSP, que `/ /` não casa mas `\s` casa ([[wiki/concepts/unicode]]).
4. **Windows e `\r\n`.** `[external]` Arquivo com quebra CRLF tem `\r` antes de cada `\n`; `\n` casa só a segunda metade. Para dividir linhas dos dois jeitos: `split(/\r?\n/)`.
5. **`\n` dentro da regex × dentro da string.** `[external]` Em `/\n/` o escape é da regex; em `new RegExp('\\n')` a barra precisa ser dobrada na string (ou `'\n'` já com o caractere real, que também funciona). O mesmo vale para `\s`, `\d`, `\w`: `new RegExp('\s')` vira `/s/`, porque a string engole a barra ([[wiki/concepts/regex-expressao-regular]]).
6. **"Representa mil caracteres".** A legenda diz que tudo visto "representam mil caracteres"; pelo resto da aula, é "um caractere". Literal no raw.
7. **"Três letras" para abolicionista.** A legenda diz "qualquer caractere alfanumérico de três letras" logo depois de contar 13; provavelmente "13". `'abolicionista'.length` é 13 e `/\w{13}/` casa a palavra (verificado).
8. **Repetidores = quantificadores.** [skill: cs-fundamentals] O que a aula chama de "repetidores" são `*`, `+`, `?` e `{n,m}`; `\w{13}` substitui as 13 barras w. A aula os anuncia para "o próximo vídeo", mas o vídeo 02 ([[wiki/sources/javascript-ninja-regex-negacao]]) trata primeiro da negação e só então do intervalo `{n,m}`; o 03 é "Regex - Repetidores" ([[wiki/concepts/quantificador-regex]]).
9. **Legenda.** Trocas principais: "um curso os jovens tinha já eu sou o Fernando da Silva que"→o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e; "conceitos"→colchetes; "parentes"→parênteses; "Anders cortar"/"anelar"→underscore/underline; "disto"/"distros"→dígito(s); "Baradei"→barra d; "Barra Mini"/"Barra INI"/"Barra interno"→barra n; "barrete"→barra t; "o baixo"→o barra s; "barra da vida"→barra w; "Baden-Baden"→barra d, barra d; "barba"→barra d; "Bagé"→barra g; "mete"/"Met"/"filmete"/"médico"/"net"→match; "mortes"→matches; "risada"→revisada; "região"→regex; "quem te viu"→que [a] gente viu. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/wikipedia]]: "o mesmo texto [da] semana passada" (abolicionista, Rio, Brasileiro), o trecho da Wikipédia da semana 17 (inferido).

## Concepts

- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/classe-de-caracteres-regex]]
- [[wiki/concepts/grupo-de-captura-regex]]
- [[wiki/concepts/unicode]]
- [[wiki/concepts/estrutura-lexica-javascript]]

## Open Questions

- **"A gente era mais revisada rápida"**, **"quem foram: a lista"**: literais.
- **"De a maiúscula em maiúsculas e minúsculas em minúsculo"**: provavelmente "de A maiúsculo a Z maiúsculo e de a minúsculo a z minúsculo"; literal.
- **"Botei o mesmo texto semana passada, quem estava"**: literal.
- **"Eu falei global e G"**, **"sem o baile hoje sei o que no final eu falei"**: provavelmente "a flag global, o g" e "sem o barra g [...] no final, a flag"; literais.
- **"Aqui só lá"**, **"do leitor aqui"**, **"da letra aqui"**: provavelmente a letra `a`; literais.
- **"O B ou C"**, **"um app seguido de B"**: a demo de `abc`; literais.
- **"O que sei usar um ou"**, **"o sinal de que"**: provavelmente o pipe; literais.
- **"Isso aquilo mexe com todas"**, **"O Bahia [...] e o baile"**: provavelmente "fez match" e `\s`/`\n`; literais.
- **"Ele quebra também"**: provavelmente "pega"; literal.
- **"Uma tabela sobre o texto"**, **"Vou começar a aqui"**, **"Esse mesmo Estado"**: literais.
- **"Estádios"**, **"vocês 27"**, **"como atirando"**, **"mesa"**: a demo de tirar caracteres; literais.
- **"O Bat tem"**: provavelmente "a gente tem"; **"o dia"**: talvez o `g`; **"2, 3, 4, 3, 4"**: literais.
- **"Com contudo"**, **"com no caso"**, **"Pode se usar"**, **"a barragem"**, **"para três números"**, **"mais tarde"**: literais (a última talvez "barra s").
- **"O citei vez seguido do artigo V seguido do aço"**: literal.

## Raw quotes

- "cada caractere que indicou aqui representa apenas uma letra, ou seja, ele faz um único match"
- "o caractere ponto, que significa qualquer caractere exceto quebra de linha"
- "eu vou ter que colocar um ponto pra cada caractere, ou uma barra w pra cada caractere"
