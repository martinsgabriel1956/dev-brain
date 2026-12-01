---
type: source
title: "Regex: repetidores (JavaScript Ninja, semana 18, vídeo 03)"
aliases: ["JavaScript Ninja regex repetidores", "JS Ninja {n,}, ?, +, * e validação de URL", "03 - Regex - Repetidores"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, quantificador, url, email, query-string, replace, grupo-de-captura, regex101, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-regex-repetidores.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Regex: repetidores (JavaScript Ninja, semana 18, vídeo 03)

## TL;DR

Terceiro e último vídeo da semana 18 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 25 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Fecha os repetidores começados em [[wiki/sources/javascript-ninja-regex-negacao]] e aplica tudo em três exemplos "mais reais".

- **Repetidores** ([[wiki/concepts/quantificador-regex]]): `{n,}` (intervalo aberto, "n ou mais"), `{n}` (exatamente, "sem a vírgula"), `?` (opcional, zero ou um), `+` (um ou mais), `*` (zero ou mais). "Sempre os caracteres repetidores vão estar relacionados ao item anterior."
- **`\w+`** casa palavras inteiras; `\w\w+` exige no mínimo duas letras.
- **URL:** `https?:\/\/` com a barra e o ponto escapados, `\w+` separados por `\.`, e um grupo opcional para o `.br` ([[wiki/concepts/url]], [[wiki/concepts/dominio]]).
- **E-mail:** `[\w+]+@\w+\.\w+` com um grupo opcional no fim; o `+` dentro da lista não precisa de escape ([[wiki/concepts/validacao-de-entrada]]).
- **Query string:** `[?&](\w+)=(\w+)` com `g` e uma função no `replace` pega chave e valor de cada par ([[wiki/concepts/query-string]], [[wiki/concepts/grupo-de-captura-regex]]).
- O painel "Match Information" do [[wiki/entities/regex101]] mostra cada match e seus grupos.
- Desafio 18; a semana 19 ainda tem regex, e depois o curso vai para "JavaScript no browser".

## Key Claims

### Repetidores

- O intervalo aberto "repete o item anterior n ou mais vezes": "no mínimo uma vez, mas no máximo quantas vezes for". `\d{4,}` pega "todos [...] que tem um 4 ou mais".
- Sem a vírgula, `{4}` é "exatamente 4 vezes": "ele vai casar somente com os anos". `{2}` divide o ano em dois: "o 18 e o [...] 75".
- `{2,6}` é "no mínimo 2 e no máximo 6"; `{2,}` é "no mínimo 2"; `{5}` não casa nada se não houver cinco dígitos seguidos.
- `{0,}` "vai casar com tudo", "você dificilmente vai [usar] o zero": "normalmente do 1 pra cima".
- `?` é "zero ou uma ocorrência do item anterior": `\d\d\d?` casa dois ou três dígitos; `\s\d?` casa um espaço seguido ou não de dígito.
- `+` é "uma ou mais ocorrências": `ss+` em "assustador"; `\w+` "já faz o match com as palavras" e não com espaço; `\w\w+` é "no mínimo duas letras", `\w\w\w+` três.
- `*` é "zero ou mais": `\w\w*` casa "praticamente [...] todas as palavras".

### Validar URL

- Lista de teste com `http://www.google.com.br`, um HTTPS e um domínio estranho; "você recebe uma lista [...] e tem que validar".
- "A barra é um caractere especial em expressões regulares. Você precisa escapar ela": "você bota a barra na frente", e aí é "a barra de verdade mesmo". O ponto "casou com qualquer [caractere]"; com barra invertida, "ele vai casar só um ponto".
- Padrão montado aos poucos: `http`, `:`, `\/\/`, `\w+` (o "www"), `\.`, `\w+`, `\.`, e "até três caracteres" para ".com", ".org"; o Google ".com.br" é o único que casa a versão com dois sufixos.
- "Eu posso colocar um s e dizer que isso é opcional": `https?` "vai casar com HTTP, HTTPS".
- O caractere depois da barra "não pode ser um ponto" (lista negada).
- "Um grupo de captura dizendo que ele pode ser o ponto [...] ou [...] um barra w seguido de quantos forem necessários": assim pega ".com.br", ".com" e "qualquer domínio". "É só exemplo para você ter uma ideia de como validar um domínio."

### Validar e-mail

- Começa com "qualquer caractere alfanumérico"; "o Google permitiu colocar também [...] o sinal de mais" (endereços com `+`).
- "Dentro [...] da lista, os caracteres especiais [...] são ignorados": "eu não preciso colocar a barra aqui para escapar [o] mais".
- Depois, `@`, `\w+`, `\.` e `\w+`; para o `.br` opcional, "a gente vai dizer que esse grupo inteiro aqui é opcional" (`(\.\w+)?`). Limitar o sufixo a dois caracteres evita "esses outros domínios aqui que são esquisitos".

### Query string e o regex101

- O painel "Match Information" "vai dizer quantos matches você fez" e mostra os grupos: com parênteses, "foi feito [...] um grupo com a letra c".
- Exemplo de página de busca com `?s=...&b=...&c=...`: começar com a interrogação escapada ("um caractere especial"); o separador "pode ser tanto uma interrogação como um [e] comercial", seguido da chave, do `=` e do valor.
- Dois grupos (chave e valor) dão, para cada match, "a chave e o valor".
- No código: `replace` com `g` e uma função que recebe a captura inteira, a chave e o valor; com `console.log`, "ele pegou três valores"; "se a chave for igual a s, aí eu sei que eu estou na busca" ([[wiki/concepts/metodos-de-string-javascript]]).
- "Esse é o uso mais útil, mais real das expressões regulares."

### Fecho

- "O desafio da semana 18 já está lançado." Na semana seguinte, mais regex com "exemplos um pouco mais reais"; depois, "falar sobre [...] JavaScript no browser mesmo". "Estamos em 18 semanas falando de JavaScript." A semana 19 abre com [[wiki/sources/javascript-ninja-outros-simbolos-regex]] (âncoras, flags, `?` não guloso, `(?:)`, `\1`).

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (Quantificadores, Validação, Parsing). Comportamento em JS da MDN e da especificação WHATWG URL, marcado `[external]`. Demos no Node 22.23.

1. **`{n}` não exige número isolado.** `[external]` `\d{4}` em `'123456'` casa `'1234'` e deixa `'56'`; para "só números de quatro dígitos" use `\b\d{4}\b` ou âncoras. Da mesma forma, `\d{5}` casa `'12345'` dentro de `'123456'` ([[wiki/concepts/quantificador-regex]]).
2. **`{0,}` = `*`, `{1,}` = `+`, `{0,1}` = `?`.** [skill: cs-fundamentals] A aula apresenta os quatro como coisas separadas; são o mesmo mecanismo. `{0,}` e `*` casam a string vazia: `'ab'.match(/\d*/g)` dá `['', '', '']`, o "vai casar com tudo" da aula.
3. **A regex de URL não ancora.** `[external]` Sem `^` e `$`, ela "valida" qualquer texto que **contenha** uma URL. Ancorada (`/^https?:\/\/\w+(\.\w+)+$/`), aceita `http://www.google.com.br` e `https://exemplo.museum`, recusa `http://babachinelo.` e `http://.com`, mas também recusa caminho (`/path`), porta, hífen no domínio (`\w` não tem `-`) e domínio com acento. Verificado.
4. **Para URL, use o parser.** `[external]` `new URL(texto)` ou `URL.canParse(texto)` (Node 19.9+, navegadores 2023+) seguem a especificação; mas aceitam `http://.com` e `http://babachinelo.` (o parser é permissivo com o host). Validar "domínio real" é outra pergunta: DNS ([[wiki/concepts/url]], [[wiki/concepts/dominio]]).
5. **Barra no literal × no construtor.** `[external]` `\/` só é necessário no literal `/.../`, porque a barra o encerra; em `new RegExp('https?://')` não precisa, e dentro de classe também não (`/[/]/` vale). A barra não é metacaractere da regex: é delimitador do literal.
6. **E-mail por regex é aproximação.** `[external]` `/^[\w+]+@\w+\.\w+(\.\w+)?$/` recusa `fernando.daciuk@x.com` (ponto e hífen no nome são comuns) e aceita domínios que não existem. O `<input type="email">` do HTML usa um padrão próprio e permissivo; a validação real é mandar um e-mail de confirmação ([[wiki/concepts/validacao-de-entrada]]).
7. **Dentro da classe, metacaracteres viram literais, com exceções.** `[external]` `[+]` casa `+` sem escape (verificado), assim como `.`, `*`, `?`, `(`. Continuam especiais `\`, `]`, `^` no início e `-` no meio ([[wiki/concepts/classe-de-caracteres-regex]]).
8. **Query string: `\w+` no valor é o que faz funcionar.** `[external]` Com `.+` no valor, o guloso come o resto: `[?&](\w+)=(.+)` em `'?s=lala&b=x&c=y'` dá um par só, `s` = `'lala&b=x&c=y'`. Use `\w+` ou `[^&]*` (verificado). Mesmo assim, `\w+` não decodifica `%20` nem `+`.
9. **Hoje: `URLSearchParams` e `matchAll`.** `[external]` `Object.fromEntries(new URLSearchParams('?s=lala&b=x&c=y'))` dá `{s: 'lala', b: 'x', c: 'y'}` e decodifica (`'?s=a%20b+c'` → `'a b c'`). Se a regex for necessária, `matchAll` itera sem o efeito colateral do `replace`: a função da aula não retorna nada, então o `replace` devolve `'undefinedundefinedundefined'` (verificado) ([[wiki/concepts/query-string]], [[wiki/concepts/metodos-de-string-javascript]]).
10. **Legenda.** Trocas principais: "um curso JavaScript. Já eu sou o Fernando Marcio que"→o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e; "ele ou mais vezes"→n ou mais vezes; "cara até mais"→caractere mais; "barra de abril"→barra w mais; "Wanderley"→underscore; "NL"/"RL"/"ordem"→URL; "lateral"→literal; "o seu voto"→você bota; "Pronto"→ponto; "poucos"/"pouco"→pontos/ponto; "Met Information"→Match Information; "terço"→texto; "replay"→replace; "conselho (Fotolog)"→console.log; "Brasil"→browser; "sexo"→regex; "mete"/"Met"/"metro"/"médio"/"média"/"monte"→match. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/regex101]]: painel "Match Information" com matches e grupos.

## Concepts

- [[wiki/concepts/quantificador-regex]]
- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/classe-de-caracteres-regex]]
- [[wiki/concepts/grupo-de-captura-regex]]
- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/url]]
- [[wiki/concepts/dominio]]
- [[wiki/concepts/query-string]]
- [[wiki/concepts/validacao-de-entrada]]

## Open Questions

- **"O próximo cliente vai ver"**, **"no mínimo cinco horas"**, **"vou pagar aqui"**, **"somente usando se quatro dígitos"**, **"Mas qual o intervalo aberto"**, **"4, 2, 4 seguidos"**, **"Encontrei, tem 2, tem"**, **"Posso contar com 1, 0 aqui"**: literais.
- **"Só que esse outro número, não quero que ele seja opcional"**: pela demo, é "quero que ele seja opcional"; literal.
- **"Aquele que vai casar mal"**, **"ele é casada com o 2"**, **"Só acredito como"**: literais.
- **"Repito predios estou aqui no antigo infinito tais beneficiários posso vou"**: provavelmente "repetidor, [...] de um até infinito"; literal.
- **"O meu e essa aqui"**: provavelmente "o meu s aqui"; **"letra da Intel"**, **"D."**, **"sigla"**: literais.
- **"É assim que funciona o barra da bola"**: talvez "o asterisco" ou "o barra w"; literal.
- **"Você tem lá tirar a expressão regular"**, **"uma rede na vida daquele ponto Google"**: provavelmente "uma URL, www.google"; literais.
- **"O Haddad PT ponto babá chinelo ponto"**, **"HTTPS nesse ponto barra barra"**, **"do RS"**, **"somente em cima de baixo"**, **"embarcado na qualidade TP"**: a lista de teste e "http"; literais.
- **"O ponto de venda e o ponto real"**, **"Então qual com uma barra ponto"**, **"como o bem"**, **"pode babar dado a um dado ponto"**, **"O Globo online dá um exemplo"**, **"Ele vai acabar com dois"**: literais.
- **"O h, seguido do tecido, do tecido, do PC"**: o "h, t, t, p" do `http`; literal.
- **"Seguimos qualquer caractere, em casa até aqui"**, **"o gol ponto pontuais"**, **"no blog do meio"**, **"todos os dias"**, **"um HTTP de barra BA"**, **"Olha, pontocom"**, **"essa jogada de expressões"**: literais.
- **"O email, tê la"**, **"Fernando roube meu ponto com"**, **"Casa da Mãe Joana ponto B ao ponto B"**, **"mandar o email bom, o N"**: a lista de e-mails de teste; literais.
- **"Capriles"**, **"Maria mas aposto"**: provavelmente "escapar ele" e "Maria+"; literais.
- **"O grupo político"**, **"Vou para casa até o ponto B"**, **"de maneira delicada contudo"**, **"ele personal aqui"** (provavelmente "é opcional"), **"dois estavam um exemplo"**, **"o ponto em que fora"**, **"um número ponto condomínio ponto ponto Bank"**: literais.
- **"Uma coisa esse que tem lá qual vai ser a tua página de busca"**, **"Conheci um s igual a lá lá, e você vai ter um bebê, e você vai ter de ser igual a você"**: a query `?s=lala&b=...&c=...` ditada; literais.
- **"Nenhuma de grupo"**, **"da caixinha"**, **"que vê seu valor"**, **"o match do F, do C, do B, do C"**, **"mandar um exemplar que você tem vai com esse time"**: literais.
- **"O jeito de pegar todos"**, **"pegar saldo [...] pegar leve para pegar o dólar"**, **"um show"**, **"me tornar"**, **"Jean-Jacques inteira"**: provavelmente o `g`, `$1`/`$2`, a função, "retornar" e "a captura inteira"; literais.
- **"O sensei"**, **"quem retornando fala de n falando"**, **"numa qualquer coisa"**, **"eu passar por"**, **"busca paralela"**, **"um barrete lá, não é ele"**, **"uma música"**: literais.
- **"Já está errado"**: provavelmente "liberado"; **"o jogo sobre JavaScript"**: literal.

## Raw quotes

- "sempre os caracteres repetidores vão estar relacionados ao item anterior"
- "como a barra é um caractere especial em expressões regulares, você precisa escapar ela"
- "esse é o uso mais útil, mais real das expressões regulares"
