---
type: source
title: "Conhecendo outros símbolos usados na regex (JavaScript Ninja, semana 19, vídeo 01)"
aliases: ["JavaScript Ninja outros símbolos regex", "JS Ninja ^, $, flags g/i/m, ?, (?:) e \\1", "01 - Conhecendo outros símbolos usados na Regex"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, ancora, flags, quantificador, guloso, grupo-de-captura, backreference, html, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-outros-simbolos-regex.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# Conhecendo outros símbolos usados na regex (JavaScript Ninja, semana 19, vídeo 01)

## TL;DR

Primeiro vídeo da semana 19 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 27 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois da revisão do desafio 18. Anunciado como "a última parte de expressões regulares": não "tudo", mas "aquilo que você vai precisar no teu dia a dia". O texto de teste é um trecho de HTML (tags `h1`, `p`, `footer`).

- **Âncoras** ([[wiki/concepts/ancora-regex]]): `^` é início de string **fora** da lista (dentro, nega); `$` é fim de string e vai "sempre depois" do caractere que deve terminar. `^<.*>$` testa começo e fim.
- **Flags** ([[wiki/concepts/regex-expressao-regular]]): `g` (todos os matches), `i` (ignora caixa: `/t/gi` = `[tT]`) e a nova `m` (multiline): com ela, `^` e `$` valem para cada linha.
- **`?` tem dois usos** ([[wiki/concepts/quantificador-regex]]): depois de um caractere, "zero ou um"; depois de um repetidor, repetição **não gulosa**. `<\w+>.*<\/\w+>` guloso vai do `<h1>` até o `</footer>`; com `.*?`, para no primeiro fechamento. A lista negada (`[^<]*`) é a outra saída.
- **`(?:...)`** ([[wiki/concepts/grupo-de-captura-regex]]): agrupa sem capturar. `ju(?:n|l)ho` casa junho e julho sem guardar o `n`/`l`.
- **`\1`, `\2`**: referência a uma captura **dentro** da própria regex, como `$1`/`$2` no `replace`. `<(\w+)>.*<\/\1>` garante que a tag fecha com o mesmo nome que abriu ([[wiki/concepts/html-hipertexto]]).
- Fecho: "extrapolou bastante o tempo"; o próximo vídeo continua com regex: [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]].

## Key Claims

### Abertura

- "Após a revisão do desafio da semana 18, nós vamos continuar o assunto sobre expressões regulares." Regex "é um assunto bem grande, bem vasto", dava "um curso inteiro".
- Com "essa base [...] você já vai conseguir fazer bastante coisa"; o resto, "por conta própria".

### `^` e `$`

- O circunflexo "fora de uma lista [...] vai funcionar como um caractere de início de string"; "na aula anterior" ele negava "dentro de uma lista" ([[wiki/concepts/classe-de-caracteres-regex]]).
- Sem âncora, a regex acha o `p` "no meio da string"; com `^`, "ele vai verificar se o p está no início". O texto começa com `<`, então `^<` casa.
- "Cifrão, dentro da regex, ele representa fim [de] string" e "vai ser a última coisa que você vai adicionar". Pôr algo depois do `$` "está perguntando se depois do final da string ainda tenho um sinal de maior": "você nunca vai utilizar dessa forma".
- `^<` + "qualquer coisa" + `>$` testa início e fim; com grupos no começo e no fim, "ele vai fazer o match total, mas [...] duas capturas".
- Recapitulando: "circunflexo, início de string, e cifrão, no final de string"; o circunflexo dentro da lista (`[^\d]`) continua sendo negação.

### Flags `g`, `i` e `m`

- `g`: "casa globalmente"; sem ele, "pega somente o primeiro resultado".
- `i`: "estou ignorando se ela é maiúscula, minúscula"; "seria a mesma coisa de eu fazer uma lista [...] com t minúsculo, T maiúsculo". É o "ignore case".
- `m`: "multiline". "A diferença maior [...] é quando eu utilizo o caractere de início de linha": com `m`, o `^` "faz, na verdade, um início de linha" e casa três vezes em vez de uma. "Cada linha vai ser uma string."
- `gm` com `^<.*>$` casa as três linhas; sem `m`, "ele não vai conseguir" casar nada, porque `.` não atravessa a quebra de linha.

### `?`: opcional e não guloso

- "Ele também representa um ou zero caracteres", "aquele que vem antes dele", "mais ou menos como repetidor". `y?` em modo global dá "75 matches", porque casa também o vazio entre os caracteres.
- "Quando você utiliza ele após os repetidores [...] ele faz uma repetição não gulosa."
- A captura gulosa "vai pegar o máximo de caracteres possível": a regex de tags casou do `h1` até "o último sinal de menor do footer".
- Duas saídas: a lista negada ("qualquer caractere menos esse", o de abertura `<`) ou o `?`, que faz o match "com o mínimo de caracteres necessários". Sem ele, a regex vai "até onde ele viu que não tem mais para capturar" e só então tenta o resto.
- Resumo: "o caractere de interrogação, ele tem dois usos" (zero ou um; não guloso depois de repetidor).

### Agrupamento sem captura

- `ju(n|l)ho` casa junho e julho; sem o grupo, `jun|lho` "vai procurar por jun ou" "lho", não pelo que se quer.
- Os parênteses "faz[em] agrupamento e captura ao mesmo tempo". Para só agrupar, "no início do meu grupo eu coloco o sinal de interrogação e dois pontos": o match continua "corretamente", sem captura.
- "Isso aqui só funciona dentro do grupo, ou seja, dentro de parênteses."

### Referência: `\1`, `\2`

- "Referência dentro de regex" é "como a gente faz quando utilizo o replace": lá `$1`, `$2`; aqui "utilizando o barra".
- Exemplo: capturar o nome da tag de abertura e fechar com `<\/\1>`, para "garantir que [...] o fechamento da tag [...] tem o mesmo nome da captura do início da tag". Sem isso, um padrão genérico abre em `h1` e fecha em `footer`.
- `\2` sem segunda captura "não vai casar, porque não tem essa referência".
- "Um exemplo bastante usual": HTML, XML, qualquer formato em que você precise casar "exatamente [...] uma captura específica".

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (Sintaxe Essencial, Quantificadores, Greedy vs Lazy, Grupos e Capturas, Flags). Comportamento em JS da MDN ([[wiki/entities/mdn-web-docs]]), marcado `[external]`. Demos no Node 22.23.5.

1. **`$` em JS não casa antes de um `\n` final.** `[external]` `/a$/.test('a\n')` é `false` (em Python e Perl, `$` aceita a quebra final); com `m` é `true`. O `m` reconhece como fim de linha `\n`, `\r`, U+2028 e U+2029: `/^b/m.test('a\rb')` é `true` (verificado) ([[wiki/concepts/ancora-regex]]).
2. **"Ele não vai conseguir" sem `m`.** `[external]` Confirmado: em `'<h1>Título</h1>\n<p>texto</p>\n<footer>fim</footer>'`, `/^<.*>$/g` dá `null`; com `gm`, as três linhas. O motivo é o ponto parar no `\n`; com a flag `s` (dotAll), `/^<.*>$/s` casa o texto todo, de ponta a ponta.
3. **"Ele fez um match com o sinal de maior"** para `^<`: pelo contexto, é o sinal de **menor**; a legenda e a fala trocam os dois algumas vezes.
4. **`?` também vira preguiçoso em `??`, `+?`, `{n,m}?`.** `[external]` `'aaa'.match(/a+?/)` dá `'a'` e `/a??/` casa o vazio. Na demo, guloso dá `'<h1>Título</h1><footer>fim</footer>'`; `.*?` e `[^<]*` dão as duas tags separadas (verificado). [skill: cs-fundamentals] A lista negada não depende de [[wiki/concepts/backtracking]] para achar o fim e costuma ser mais previsível; o preguiçoso ainda pode retroceder quando o resto falha ([[wiki/concepts/quantificador-regex]]).
5. **`jun|lho` sem grupo.** `[external]` `'jun julho lho'.match(/jun|lho/g)` dá `['jun', 'lho', 'lho']`: a alternância tem a menor precedência e divide a regex inteira. `match` sem `g` mostra a diferença do `(?:)`: `ju(n|l)ho` devolve `['junho', 'n']`, `ju(?:n|l)ho` só `['junho']` (verificado). Para um caractere só, `ju[nl]ho` faz o mesmo sem grupo nenhum.
6. **`\2` inexistente não é "só não casa".** `[external]` Sem a flag `u`, `\2` sem segundo grupo vira escape octal legado (o caractere U+0002): `/(a)\2/.test('a\x02')` é `true`. Com `u` é `SyntaxError` (verificado). E uma referência a um grupo que não participou casa vazio: `/(a)?b\1/.test('b')` é `true` ([[wiki/concepts/grupo-de-captura-regex]]).
7. **Nome em vez de número.** `[external]` Desde ES2018, `(?<tag>\w+)` e `\k<tag>` na regex, `$<tag>` no `replace`: `/<(?<tag>\w+)>.*<\/\k<tag>>/` casa `<p>x</p>` (verificado). Não quebra se você inserir outro grupo antes.
8. **Regex não faz parsing de HTML aninhado.** `[external]` `/<(\w+)>.*?<\/\1>/` em `'<div><div>x</div></div>'` casa `'<div><div>x</div>'` (verificado): tags aninhadas exigem contar níveis, o que uma linguagem regular não faz. Para extrair do HTML de verdade, `DOMParser` no navegador ou um parser no Node; regex serve para trechos simples e previsíveis ([[wiki/concepts/html-hipertexto]]).
9. **`\b` é a âncora que falta.** [skill: cs-fundamentals] Além de `^` e `$`, `\b` ancora em fronteira de palavra: `'abc 123'.match(/\b\d+\b/)` dá `'123'` e `'abc123'` dá `null` (verificado). É o que resolve o "`{n}` não isola o número" de [[wiki/sources/javascript-ninja-regex-repetidores]].
10. **Legenda.** Trocas principais: "um curso JavaScript que ninguém já viu só o Fernando da Silva que"→o curso JavaScript Ninja. Eu sou o Fernando Daciuk, e; "swing"/"suingue"/"xingue"/"estilingue"/"Missing"/"mistura"/"Ginga"/"extingue"/"historinha"/"estrovenga"/"amistoso"/"misso"/"etiqueta"/"desse fim"/"deste ano"/"deste vídeo"/"deste jogo"/"do jogo"/"destruindo"/"distingue"→string; "rede sexo"/"Resex"/"rede"/"rede fixa"/"rede Hex"/"região"/"sexo"→regex; "tela"/"tele"/"tese"/"Lego"/"xingou"/"ATM"/"fé"→tag; "falhas"→tags; "futuro"/"futebol"/"futuro Estado"→footer; "França"/"U$ U$"→o cifrão; "mutilar ele"/"mutilado"/"muito Laine"/"um monte Elaine"/"meu tio"/"Mute Wayne"→multiline; "esfregue me Emídio"→flags g, i, m. M de; "as colegas Lego hoje"→a flag g; "genio eme"→g e o m; "parentes"→parênteses; "Enio Welle"→n ou l; "Jorginho"/"Juninho"/"Júlio"→junho/julho; "bairro"→barra; "replay"→replace; "US$ 1 US$ 2"→$1, $2; "nebulosa"→não gulosa; "água"/"h um"→h1; "MET"/"Met"/"mete"/"mate"/"México"/"Mac"/"metros"/"mexer"/"metro"/"método"/"Mexe"/"se mete"→match. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/ancora-regex]]
- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/quantificador-regex]]
- [[wiki/concepts/grupo-de-captura-regex]]
- [[wiki/concepts/classe-de-caracteres-regex]]
- [[wiki/concepts/backtracking]]
- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/html-hipertexto]]

## Open Questions

- **"para ver de bom gosto"**, **"está para fazer um curso inteiro"** (provavelmente "dá para"), **"Mas provavelmente não..."**: literais.
- **"naquela regex que a gente viu no meio artístico"**: talvez o testador ([[wiki/entities/regex101]]) ou "no vídeo anterior"; literal.
- **"4 Galvão"**, **"Ele é só fez o match"**: literais.
- **"colocar a tag p"**, **"a tag de p"**, **"se p tá no início"**, **"abertura de tag p"** (legenda: "até Ipê", "até de pé", "pintar", "THP"): reconstruídos pelo contexto (a demo procura `<p`); confiança média.
- **"eu quero que o erre é o fim da string"**, **"do final de sua entrada"**: literais.
- **"Se eu quiser fugir aqui"**: literal.
- **"todas as tags d"**, **"essa tag team"**, **"users que so maiúscula"**, **"o email esse contato"**, **"daquela pessoa"**: a demo das letras `t`/`T`; literais.
- **"ignore case. Isso é o i. E o m?"** (legenda: "ignora que isso é o m que o M"): reconstruído; confiança média.
- **"não é uma letra S aqui"**, **"Essa que é isso aí"**, **"vou voltar a minha mensagem"**, **"Eu ver o y"**: literais.
- **"o y seguido de qualquer coisa"**: a demo é `y?`; a fala diz "seguido de qualquer coisa"; literal.
- **"Esse aqui do barra deve estar"**, **"Como eu faço pela casa?"**, **"capturar o mar"**, **"até ele deixar o primeiro caracteres"**, **"Estou no mercado somente até aqui"**: literais.
- **"todos os deixou ver que tem mais de um jogo"**, **"um ou seguido de outro estado"**, **"como liberdade"**, **"A escola fica mais claro"**: o exemplo abandonado antes de junho/julho; literais.
- **"eu posso casar já está ou"**, **"seguido do h"**, **"jun ou é legal"**, **"j, o, [...] seguindo o jogador"**: o "ju", o "lho" e o "ho" de junho/julho; literais.
- **"porque eu bem esse cara, estou dizendo ou ele"**, **"sem negar fazer a captura"**, **"é ou é o parente ou não"**, **"os dois gols"**, **"capturar a uma coisa"**: literais.
- **"Você acredita que se ele é bem, bem explicadinho"** (talvez "regex"), **"tratamento disto"** (talvez "de string"): literais.
- **"Vou te dar um beijo Valentina 2"**: provavelmente "barra 1, barra 2"; literal.
- **"já tinha... utilizar aqui. Essa gente estava usando o mesmo"**, **"é aquela segue"**, **"uma captura da política"**: literais.
- **"uma mulher que está no início da tag"**, **"o nome, que é o avião"**, **"se ele jogar"**, **"coloquei o palito no lugar errado"**, **"feche até alguém exata"**, **"termine com o ladrão"**, **"Então eu penso aqui"**: provavelmente "um nome", o nome da tag, "o parênteses"; literais.
- **"eu vou ficar aqui venceu dois"**, **"que ele case, fique com barra 2"**: literais.
- **"Vou tirar"**, **"Decidiu no próximo vídeo e vai continuar"**: literais.

## Raw quotes

- "fora de uma lista ele vai funcionar como um caractere de início de string"
- "o caractere de interrogação, ele tem dois usos"
- "esse agrupamento com os parênteses, ele faz agrupamento e captura ao mesmo tempo"
