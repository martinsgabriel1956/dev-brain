---
type: source
title: "O objeto RegExp() (JavaScript Ninja, semana 19, vídeo 03)"
aliases: ["JavaScript Ninja objeto RegExp", "JS Ninja new RegExp, test, exec e lastIndex", "03 - O objeto RegExp()"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, regex, regexp, construtor, test, exec, lastindex, escape, string, aspas, es5, lang-dynamic]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-objeto-regexp.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# O objeto RegExp() (JavaScript Ninja, semana 19, vídeo 03)

## TL;DR

Terceiro e último vídeo da semana 19 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 21,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Fecha o bloco de regex.

- **`new RegExp(string)`** cria a mesma [[wiki/concepts/regex-expressao-regular|regex]] que o literal `/.../`, como os outros construtores (`new String`, `new Object`; [[wiki/concepts/funcao-construtora-javascript]], [[wiki/concepts/wrapper-objects-javascript]]). O literal é "uma forma mais rápida".
- **Escape duplo** ([[wiki/concepts/sequencia-de-escape]]): o padrão vai numa string, e a string consome uma barra. `new RegExp('\d')` vira `/d/` e casa a letra; é preciso `'\\d'`. Para o ponto literal, `'\\.'`: "o escape de escape".
- **`test`** é método da regex, não da string: `/\d/.test(texto)` dá `true`/`false`; `'Fernando'.test` "não é uma função" ([[wiki/concepts/metodos-de-string-javascript]]).
- **`exec`**: com a flag `g`, cada chamada traz o próximo match, guardando a posição em **`lastIndex`** (4, 5, 6 no exemplo); no fim, `null`, e `lastIndex` volta a 0. `while ((result = regex.exec(texto)))` percorre todos. Sem `g`, o mesmo `while` travou o navegador.
- **Caracteres especiais em strings** ([[wiki/concepts/estrutura-lexica-javascript]]): `\n` quebra linha, `\t` tabula; `\s` não existe em string. Aspas iguais às do delimitador se escapam com `\'` ou `\"`; o ideal é aspas simples por fora e duplas por dentro ([[wiki/concepts/string]]).
- Desafio da semana 19; "em breve", testes e design patterns ([[wiki/concepts/design-patterns]]).

## Key Claims

### O construtor

- "O construtor regular expression [...] funciona mais ou menos exatamente como os outros construtores": `var regex = new RegExp(...)`, passando "como string [...] a expressão regular".
- Paralelo com `String`: o construtor "automaticamente cria um novo objeto"; o literal é "uma forma mais rápida", como criar objetos "no formato literal" em vez de `new Object`.
- Com a regex do construtor, `'Fernando'.match(regex)` "vai trazer o mesmo resultado" que o literal `/nando/`.

### Escape dentro da string

- "Com o objeto a gente tem algumas diferenças." Para pegar só os números de uma string como "123nando", não basta `new RegExp('\d')`: "ele vai casar simplesmente com o d", porque "vai achar que [...] estou apenas escapando".
- "Para eu fazer uma regex com números, eu tenho que colocar duas barras invertidas"; "dentro de string a gente também consegue escapar", e o escape faz "um caractere especial [...] se torn[ar] literal".
- No literal: `d` casa a letra; `\d`, "números"; `.` é "qualquer caractere"; `\.` é "o ponto literal" e, sem ponto no texto, "vai retornar null".
- No construtor, "sempre que você for utilizar a barra invertida literalmente, você precisa escapar ela": `'\\.'`, porque "isso aqui é uma string". "O escape de escape."

### test

- O construtor cria "um tipo de dado em JavaScript", "um objeto", com métodos. O primeiro é `test`: "a única diferença é que ele vai verificar se aquele cara existe".
- `\d` em "Fernando" "vai retornar true, porque eu tenho um números lá"; `z` "vai retornar false".
- "O test [...] é o método da regex. Não é um método de string": `'Fernando'.test(...)` falha porque "o test não é uma função".

### exec

- `exec` "faz o casamento a cada vez que é executado": "na primeira vez [...] pega a primeira referência. Na segunda vez [...] a segunda", até não ter mais e retornar `null`.
- Primeira tentativa: chamar três vezes "sempre [...] traz somente o primeiro resultado"; o `while` com `exec` causou "um loop infinito no meu navegador". "O problema foi porque eu esqueci de colocar o parâmetro global": "quando eu não coloco o g [...] ele pega sempre o primeiro resultado".
- Com `g`, "cada vez que você execut[a] [...] ele vai trazer o próximo resultado"; depois do `null`, recomeça "do início da string".
- `lastIndex`: 4, depois 5, depois 6, "vai incrementando o índice", "contando a partir de [zero]"; ao retornar `null`, "ele volta pra zero".
- `while` com atribuição: "enquanto essa atribuição [...] for diferente" de `null`, o corpo roda; "ele vai trazer 3 vezes" e "não vai travar, porque eu estou usando global".

### Caracteres especiais e aspas

- `\n` "é uma quebra de linha", mas "precisa estar na string"; três `\n` quebram três linhas. `\t` faz "um tab". "O barra s você não consegue utilizar dentro da string."
- Aspas: numa palavra inglesa com apóstrofo dentro de aspas simples, "você está simplesmente fechando [a] string" e dá erro. "Dentro de uma string com aspas simples, você consegue botar outra aspa simples utilizando a barra invertida"; o mesmo com aspas duplas.
- "O ideal mesmo é você utilizar simples, e dentro [...] as aspas duplas quando necessário."

### Fecho

- "O desafio da semana [...] 19 já está lançado", para "treinar [...] esses métodos de regex". "Em breve vamos começar a falar de teste, de design pattern em JavaScript."
- Dúvidas por e-mail ou no site; "vai depender do teu esforço".

## Precisões e tensões com a wiki

`⚠️` Skill cs-fundamentals, referência `regex-text-processing.md` (Sintaxe Essencial, Flags, Sanitização e Segurança). Comportamento em JS da MDN ([[wiki/entities/mdn-web-docs]]), marcado `[external]`. Demos no Node 22.23.5.

1. **O escape some antes de a regex existir.** `[external]` `new RegExp('\d')` dá `/d/` e `new RegExp('\\d')` dá `/\d/`. Com o ponto é pior, porque não dá erro: `new RegExp('\.')` vira `/./` e casa tudo (`'1.2'` dá `['1', '.', '2']` com `g`). `String.raw` evita dobrar: ``new RegExp(String.raw`\d`)`` dá `/\d/` (verificado) ([[wiki/concepts/sequencia-de-escape]], [[wiki/concepts/template-literals]]).
2. **Construtor só quando o padrão é dinâmico.** [skill: cs-fundamentals] O ganho do `new RegExp` é montar o padrão em tempo de execução (texto do usuário, lista de palavras). Aí, escape o texto antes: `new RegExp('(')` lança `SyntaxError`, e `.`/`*` do usuário viram metacaracteres. `RegExp.escape` (ES2025) faz isso, mas não existe no Node 22 (verificado: `undefined`); até lá, `s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')`.
3. **Regex é objeto, não primitivo.** `[external]` `typeof /a/` é `'object'` e `/a/ instanceof RegExp` é `true`; `RegExp('a', 'g')` sem `new` funciona; `new RegExp(/a/i, 'g')` troca as flags (verificado). Corrige o "tipo primitivo" da semana 17 ([[wiki/concepts/tipos-primitivos-javascript]]).
4. **`/\d/.test('Fernando')` é `false`.** `[external]` "Fernando" não tem dígito; o `true` da aula indica que a variável tinha números (verificado) ([[wiki/concepts/classe-de-caracteres-regex]]).
5. **`test` com `g` também guarda estado.** `[external]` A mesma regex `/\d/g` com `test('1')` três vezes dá `true`, `false`, `true`: o `lastIndex` avança e a segunda chamada começa depois do `1` (verificado). Regex com `g` compartilhada entre chamadas é bug clássico; use sem `g` para só testar.
6. **O `lastIndex` da aula bate com `'abc123'`.** `[external]` `/\d/g.exec` nessa string dá índices 3, 4, 5 e `lastIndex` 4, 5, 6; depois, `null` e `lastIndex` 0 (verificado). "lastIndex" é a posição **depois** do match, não o índice do match (esse é `result.index`).
7. **Outro jeito de travar: literal dentro do `while`.** `[external]` `while (/\d/g.exec(s))` recria a regex a cada volta, com `lastIndex` 0, e nunca termina (o teste parou em 5 voltas). A regex tem que estar numa variável fora do laço. Sem `g`, `exec` também nunca avança (verificado).
8. **Hoje: `matchAll`.** `[external]` `[...'abc123'.matchAll(/\d/g)]` dá os três matches com `index` e capturas, sem `lastIndex` à vista e sem risco de laço infinito; exige `g` ([[wiki/concepts/metodos-de-string-javascript]], [[wiki/concepts/grupo-de-captura-regex]]).
9. **`'\s'` em string é só `'s'`.** `[external]` `'\s' === 's'` é `true`: escape desconhecido em string descarta a barra sem erro (verificado). Por isso `\s` "não funciona" dentro da string ([[wiki/concepts/estrutura-lexica-javascript]]).
10. **Aspas: template literal resolve.** `[external]` Com crase, `` `it's "x"` `` não precisa de escape nenhum ([[wiki/concepts/template-literals]]); a regra "simples por fora, duplas por dentro" é convenção de estilo (Prettier e ESLint `quotes` permitem trocar para evitar escape).
11. **Legenda.** Trocas principais: "os jovens ninja"→JavaScript Ninja; "da Silva"→Daciuk; "consultor"/"consultores"→construtor/construtores; "de TI"/"experts"/"inclui SP"/"GET SP"/"Ajax"/"equipe"→RegExp; "Rio e SP"/"mini jogos"/"mini jegues"/"em Minas Gerais"/"unio web experts"/"meu Lego SP"→new RegExp; "Nil"→new Object; "regular expert expressam"→regular expression; "rede"/"Resex"/"Reflex"/"sexo"/"região"/"rede Hex"/"rei geeks"/"geeks"/"Alex"/"Jacques"→regex; "estilingue"/"swing"/"mais suingue"/"historinha"/"misso"/"missiva"/"Turing"/"escola"/"arranjei"→string; "teste"→test; "ESET"/"Zé"/"pontas e"→exec/ponto exec; "LS que indexa"/"latindo"/"Latino"/"destino"→lastIndex; "Ney"/"Neymar"/"nem"/"time"→name; "tudo"/"tu"→true; "Falso"→false; "nu"→null; "Estado"/"Rio"/"AI EU"→while; "conselho votou logo"/"Fotolog"→console.log; "bater"/"tele"/"termos"→barra t/tab/tabs; "Barra INI"/"mini"→barra n; "diáspora"/"raspa"/"pessoa"/"pontas"/"fases"→aspa(s). Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/regex-expressao-regular]]
- [[wiki/concepts/sequencia-de-escape]]
- [[wiki/concepts/funcao-construtora-javascript]]
- [[wiki/concepts/wrapper-objects-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/tipos-primitivos-javascript]]
- [[wiki/concepts/metodos-de-string-javascript]]
- [[wiki/concepts/classe-de-caracteres-regex]]
- [[wiki/concepts/grupo-de-captura-regex]]
- [[wiki/concepts/estrutura-lexica-javascript]]
- [[wiki/concepts/string]]
- [[wiki/concepts/template-literals]]
- [[wiki/concepts/design-patterns]]

## Open Questions

- **"construtor de RegExp"** (legenda: "consultor de experts"), **"o construtor regular expression"** (legenda: "regular expert expressam"): reconstruídos; confiança média.
- **"regex igual barra nando barra"** (legenda: "barra quando o barco"): reconstruído pelo exemplo `/nando/`; confiança média.
- **"passando a lei"**, **"desse string"** (legenda: "desse vinho"), **"com um único objeto"**, **"então instrui"**: literais ou parcialmente corrigidos.
- **"um, dois, três, nando. Está. Colocar uma variável no chão com o valor fez o 2 3 ano"**: a variável com "123nando" (ou "abc123", pelo `lastIndex` 4/5/6); literal.
- **"Eu tenho nele"**, **"minha regex"** (legenda: "medo de Sex"), **"o primeiro dê"**, **"estrelinha que esconder"**, **"Enganei-me"**, **"não escolheu o formato global"**: literais ou reconstruídos.
- **"o name ponto match"** (legenda: "alguém me ponto mete"), **"new RegExp"** (legenda: "em Minas Gerais"): reconstruídos; confiança média.
- **"retornar null"** (legenda: "no início"), **"muito rápido, o cara tá aí"**, **"Me deu uma coisa errada"**, **"escapando esse até o ponto"**: parcialmente reconstruídos.
- **"Vai testar por que é mais ou menos como..."**: talvez "como o match"; **"Questionou se ele vai retornar"**, **"as letras ele"**, **"uma medida que"**, **"não vai adicionar"**: literais.
- **"o método da [regex]. Beleza"** (legenda: "o método da beleza") e **"método de string"** (legenda: "método de teste"): reconstruídos.
- **"quem gere as contas é que nem"**, **"os outros projetos pontuais e que nem"**, **"recebeu hoje nem"**: provavelmente `regex.exec(name)` ditado; literais.
- **"no while"** (legenda: "no Estado", "no Rio"), **"o while"** (legenda: "o AI EU"): reconstruídos; confiança média.
- **"Nem por isso vai casar"**, **"com 1/2"**, **"o g que ele estava"** (legenda: "do jeito que ele estava"), **"estava lá colocando a flag g"** (provavelmente "não estava"), **"Acrescentei algumas propriedades"**: literais ou reconstruídos.
- **"aqui na China: 4"**, **"o chinês é o 5"**: provavelmente o `lastIndex`; literais. **"está no 24"**, **"retornar por 26 0"**: literais.
- **"Name: C 1 2 3 Nando. Vai em: O último banco"**, **"de jeito nenhum dizer que nem"**, **"a ONU"**: literais.
- **"caracteres especiais de internet"**: provavelmente "de string"; literal.
- **"o barril, barra n"**, **"barra [n]"**, **"que eu não quero quebraria"**, **"se passar"**, **"esse carinho"**, **"o bebe"**, **"dentro deste"**, **"O cara dar três quebras"**: literais.
- **"dois tabs"** (legenda: "dois termos"): reconstruído.
- **"Julius Baer"**: a palavra inglesa com apóstrofo; literal. **"dizendo que essa não é uma variável"**: literal.
- **"esses métodos de regex"** (legenda: "métodos de Jacques"): reconstruído. **"de e-commerce em outro assunto"**, **"pode criar mais de um ano de intercâmbio"** (talvez "uma issue no repositório"): literais.
- O vídeo seguinte na wiki é [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]] (semana 20, vídeo 01), que abre o bloco de JavaScript no browser.

## Raw quotes

- "o test [...] é o método da regex. Não é um método de string"
- "o problema foi porque eu esqueci de colocar o parâmetro global"
- "o escape de escape"
