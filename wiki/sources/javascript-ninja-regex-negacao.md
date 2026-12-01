---
type: source
title: "Regex: negação (JavaScript Ninja, semana 18, vídeo 02)"
aliases: ["JavaScript Ninja regex negação", "JS Ninja [^abc], \\W, \\D, \\S e {n,m}", "02 - Regex - Negação"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, classe-de-caracteres, negacao, quantificador, intervalo, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-regex-negacao.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Regex: negação (JavaScript Ninja, semana 18, vídeo 02)

## TL;DR

Segundo vídeo da semana 18 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 12 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-continuacao-de-regex]]. Os repetidores prometidos ficam "daqui a pouco": primeiro a negação.

- **Lista negada:** `[^abc]` casa "qualquer coisa que não seja nem a, nem b e nem c"; o circunflexo tem que estar "dentro da lista", na frente ([[wiki/concepts/classe-de-caracteres-regex]]).
- **Vogais:** `[^aeiou]` pega tudo menos vogais; repetir a lista (`[^aeiou]` ×5) casa cinco seguidos.
- **Maiúscula nega:** `\W` é o contrário de `\w`, `\D` de `\d`, `\S` de `\s`.
- **Truque:** `[\S\s]` (ou `[\s\S]`) pega "todos os caracteres do nosso texto", inclusive a quebra de linha.
- **Primeiro repetidor, o intervalo `{n,m}`:** o item anterior se repete "no mínimo n vezes e no máximo m vezes"; `\d{2,4}` pega números de 2 a 4 dígitos. Os outros repetidores ficam para o vídeo seguinte, [[wiki/sources/javascript-ninja-regex-repetidores]] ([[wiki/concepts/quantificador-regex]]).

## Key Claims

### Lista negada

- Na lista, "a gente faz match [com] um ou outro daqueles caracteres"; "não precisam estar em sequência".
- A negação usa, "dentro da lista, não pode ser fora", "o sinal de circunflexo, que vai dizer que o match deve ser feito com qualquer item menos com esse da lista".
- Com `[^abc]` e `g`, casa N maiúsculo, espaço em branco, o "traço esquisito", a vírgula, o ponto: "qualquer coisa mesmo, desde que não seja a, b ou c".
- Com `[^aeiou]`, "o que está em branco, ou o que não tem fundo [no regex101], significa que não foi feito match"; azul claro e azul escuro alternam para distinguir matches vizinhos ([[wiki/entities/regex101]], inferido pela descrição da tela).
- Sem `g`, "ele vai pegar só o primeiro caractere"; para mais, "duplicar a lista e fazer várias listas" (cinco listas, um match de cinco caracteres).
- Também dá para casar as vogais com o pipe (leitura provável de "usando ora que o pipe"), mas a negação só existe "dentro da lista".

### \W, \D e \S

- `\w` casa "de A a Z maiúsculo, de a a z minúsculo, e de 0 a 9 [...] e o underline"; `\W` "faz o contrário": espaço, vírgula, abre parênteses, o traço esquisito.
- "O que vai fazer a negação desses caracteres especiais é o sinal maiúsculo."
- `\D` "faz o match com qualquer caractere menos com os dígitos"; "o d minúsculo, ele só pega dígitos, e o D maiúsculo só pega não dígitos".
- `\S` "é qualquer caractere menos os representados por espaço em branco": 136 matches, e a quebra de linha nova não entra.

### O truque de pegar tudo

- "Se você [...] precisar pegar todos os caracteres, [...] você pode fazer barra S maiúsculo, barra s minúsculo" numa lista: "todos os caracteres que não sejam [espaço] em branco ou [...] que sejam um espaço em branco".

### Intervalo {n,m}

- Repetir `\w` quatro vezes deixa sobrar letras de palavras que não fecham um bloco de quatro ("acabou não entrando na brincadeira"); `\d\d` casa "dois números por vez".
- "A gente tem alguns repetidores em expressões regulares. Um deles é o intervalo, [...] representado [...] pelas chaves."
- "São bastante caracteres especiais", "você vai pegar isso aqui só com treino"; "você não precisa ficar gravando na cabeça": consulta quando precisar. Um dos desafios "vai focar bastante nessa parte".
- `{n,m}`: "o item que vem antes desse intervalo [...] vai se repetir no mínimo n vezes e no máximo m vezes".
- `\d{2,4}`: pega números de dois, três ou quatro dígitos; "só um número" não casa, nem "número seguido de quebra de linha", "seguido de espaço" ou "seguido de letra": "não são repetições desse caractere".
- O repetidor "sempre vai diferenciar o item que vem antes dele".
- Com seis dígitos, um match de quatro e outro de dois; separando por espaço, três e dois; um dígito sozinho não entra. `{1,4}` aceita um; `{0,4}` "vai fazer o match de zero caracteres ou quatro".
- "Vai continuar vendo os repetidores na próxima aula, ou no próximo vídeo."

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (Sintaxe Essencial, Quantificadores). Comportamento em JS da MDN, marcado `[external]`. Demos no Node 22.23.

1. **Lista negada casa quebra de linha.** `[external]` Diferente do ponto, `[^ab]` casa `\n`: `'ab\nc'.match(/[^ab]/g)` dá `['\n', 'c']`. "Qualquer coisa que não seja" inclui de fato qualquer coisa ([[wiki/sources/javascript-ninja-continuacao-de-regex]]).
2. **O `^` tem dois papéis.** `[external]` Só nega como primeiro caractere da classe; em `[a^]` é literal (`'a^b'.match(/[a^]/g)` dá `['a', '^']`). Fora da classe é âncora de início: `/^a/` casa `'a^b'` e não `'b^a'`. A aula só diz "dentro da lista"; a âncora não é citada.
3. **`[^aeiou]` não é "sem vogais" em português.** `[external]` A classe diferencia caixa e acento: `'Água é'.match(/[^aeiou]/g)` dá `['Á', 'g', ' ', 'é']`. Use `i` para maiúsculas e liste as acentuadas (ou normalize com `normalize('NFD')`) ([[wiki/concepts/unicode]]).
4. **`\W` pega letras acentuadas.** `[external]` Como `\w` é ASCII, `'é_a-1 '.match(/\W/g)` dá `['é', '-', ' ']`: "não alfanumérico" inclui `é`. `\D` também pega dígitos de outros sistemas (`٣`), porque `\d` é só `[0-9]` ([[wiki/concepts/classe-de-caracteres-regex]]).
5. **"Pegar tudo" tem quatro grafias.** `[external]` `[\s\S]`, `[\w\W]`, `[\d\D]` e `[^]` (só em JS) casam qualquer caractere; desde o ES2018, o ponto com a flag `s` faz o mesmo e lê melhor. Verificado: os quatro dão 3 matches em `'a\nb'`.
6. **`{n,m}` é guloso.** [skill: cs-fundamentals] `[external]` `'1 12 123 12345 123456'.match(/\d{2,4}/g)` dá `['12', '123', '1234', '1234', '56']`: o 5 de `12345` sobra sozinho e não casa. Com `?` vira preguiçoso: `'12345'.match(/\d{2,4}?/g)` dá `['12', '34']` ([[wiki/concepts/quantificador-regex]]).
7. **`{0,m}` casa a string vazia.** `[external]` `'ab1'.match(/\d{0,4}/g)` dá `['', '', '1', '']`: o "match de zero caracteres" da aula vira um match vazio em cada posição. Útil só dentro de um padrão maior.
8. **Formas do intervalo.** [skill: cs-fundamentals] `{n}` (exatamente), `{n,}` (n ou mais), `{n,m}`. `[external]` Não existe `{,m}` em JS: sem `u`, `/a{,4}/` é o texto literal `a{,4}`; com `u`, `SyntaxError` ("Incomplete quantifier"). Verificado.
9. **"No máximo n vezes".** A legenda diz "n" duas vezes; corrigido no raw para "m" (troca de ASR) e o "o m" que faltou entrou entre colchetes.
10. **Legenda.** Trocas principais: "da Silva que"→Daciuk, e; "mete"/"Met"/"Métis"/"MET"/"Mac"/"metro"/"México"/"médio"/"média"/"mexe"→match(es); "gol a bola"→global; "Bagé"→barra g; "pai"→pipe; "asa"→a a z; "ano Elaine"/"eu andei Elaine"→underline; "onde eu discordo"→underscore; "distros"→dígitos; "barrete"/"Barra e"/"baixo"→barra s/S; "Barrar esse molusco"→barra s minúsculo; "quebra de mim"→quebra de linha; "monte"→match; "Bader"→barra d; "RGS"→regex; "sou"→são; "falo mede"→faz match. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/regex101]]: a tela com fundo azul claro e escuro nos matches (inferido).

## Concepts

- [[wiki/concepts/classe-de-caracteres-regex]]
- [[wiki/concepts/quantificador-regex]]
- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/unicode]]

## Open Questions

- **"Qualquer coisa que não seja o alvo. Deu certo?"**: talvez "o a, o b, o c"; literal.
- **"Ele fez o que ele fez bem, ele fez o c"**: provavelmente "fez o a, fez o b, fez o c"; literal.
- **"Com a expressão regular facilmente"**: literal.
- **"Com aquilo não fez, ele fez com ele, como com ele [...] lá quem tinha ele feito"**: literal.
- **"O erro caiu fora, o ficar de fora, o ar ficar de fora"**: as vogais que ficaram de fora; literal.
- **"Tudo que está induzindo aquilo que foi feito na net"**: provavelmente "o que está com fundo foi o match"; literal.
- **"Foram métodos diferentes"**: provavelmente "matches diferentes"; literal.
- **"Como é que eu faço, vou pegar mais?"**, **"as letras A, E, o que ele casou com a viga ou o espaço dos números"**: literais.
- **"Usando ora que o pipe"**, **"com o ar, com o Icon e com o Estado"**: provavelmente "agora o pipe" e "com o a, com o i e com o e"; literais.
- **"Um doce alfanumérico"**, **"voltar a liderar"**, **"agora sei utilizar"**: literais.
- **"Então baixe o, o S maiúsculo"**: provavelmente "barra S"; literal.
- **"Um truque vizinho"**: talvez "bacaninha"; literal.
- **"Altera o quadro para quatro letras numéricas"**, **"Pelo que o humano"**, **"Ele pegou mandou aqui"**, **"o Emil, o ênio e o L"**: literais.
- **"Tirar lhe faz um"**: provavelmente "tirando o g, faz um"; literal.
- **"Um barraco de madeira viva"**: provavelmente o ditado de `\d{2,4}`; **"três andares"**: provavelmente "três também"; literais.
- **"Na barra dele"**, **"no mínimo dois ter quatro"**, **"Eu deu mais espaço"**, **"não entendo"**: literais.

## Raw quotes

- "dentro da lista, não pode ser fora, tem que ser dentro da lista, o sinal de circunflexo"
- "o que vai fazer a negação desses caracteres especiais, é o sinal maiúsculo"
- "você não precisa ficar gravando na cabeça a todo momento"
