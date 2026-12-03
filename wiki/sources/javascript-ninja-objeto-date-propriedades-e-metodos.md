---
type: source
title: "O objeto Date: propriedades e métodos (JavaScript Ninja, semana 31, vídeo 05)"
aliases: ["JS Ninja Date", "05 - O objeto Date - Propriedades e métodos (semana 31)", "JS Ninja Date.now", "JS Ninja getFullYear"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, date, date-now, unix-epoch, timestamp, es5, built-in-objects]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-objeto-date-propriedades-e-metodos.md"
source_url: ""
author: "Fernando Daciuk"
date_published: "2015-11-08"
date_ingested: 2026-12-03
---

# O objeto Date: propriedades e métodos (JavaScript Ninja, semana 31, vídeo 05)

## TL;DR

Quinto vídeo da semana 31 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 10 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Continua o [[wiki/concepts/objeto-date-javascript|objeto Date]]; o vídeo 04, que o apresentava, não tem transcrição utilizável. Gravado no domingo, 8 de novembro de 2015 (a aula diz a data e o cálculo de 16.747 dias confirma).

- **Instanciar:** basicamente `new Date()` sem parâmetros; as outras formas ficam para o DevDocs.
- **`Date.now()`:** método estático; milissegundos desde a meia-noite UTC do dia 1º de janeiro (a aula diz 1980; o certo é 1970, e a própria conta da aula usa 1970).
- **Conversão:** ÷1000 segundos, ÷60 minutos, ÷60 horas, ÷24 dias (16.747), ÷365 anos (45,88).
- **Medir tempo:** `start = Date.now()` antes de um `for` de 10 mil voltas, `end - start` depois: 16 a 23 ms; com 100 mil, 168 a 220 ms.
- **Métodos de instância:** `getDate` (8), `getDay` (0 = domingo), `getFullYear` (2015), `getYear` (115), `getHours` (18), `getMilliseconds`, `getMinutes`, `getMonth` (10 = novembro, base zero), `getSeconds`, `getTime`. A instância congela o instante da criação.
- **Setters** existem (`setHours`, `setMinutes`...) e ficam para a documentação.

## Key Claims

### Instanciar e Date.now

- "Basicamente, quem tiver usava se essa padrão só com um new Date mesmo, [...] sem passar parâmetros."
- "`Date.now`. Esse é o método estático [...] você não precisa instanciar o objeto Date para ter esse método now."
- "Ele vai representar o número de milissegundos que se passaram desde primeiro de janeiro de 1980, à meia-noite [...] do horário UTC, até agora." Executar de novo dá um número maior: "O tempo não para."

### Convertendo milissegundos

- "O segundo equivale a 1.000 milissegundos [...] divido [o] valor de milissegundos por mil e eu vou ter o valor em segundos." Depois ÷60, ÷60, ÷24.
- "Tiveram 16 mil 747 dias daqui pra lá [...] 45 ponto 88 anos."

### Medindo um for

- "Eu quero saber quanto tempo passou depois que eu fiz um for [...] var start igual `Date.now`." Depois do laço, outro `Date.now`, "porque sabe que foi um método síncrono", e `console.log` de "[end] menos start".
- "Você vê que esse for que demorou 16 milissegundos, 20 milissegundos [...] faz uma média aí."

```javascript
var start = Date.now();
for (var i = 0; i < 10000; i++) {}
var end = Date.now();
console.log(end - start);   // ms; varia a cada execução
```

### Métodos de instância

- `getDate` "vai trazer o dia do mês atual [...] de 0 até 31"; com `var date = new Date()`, "ele vai trazer 8, porque hoje é dia 8".
- `getDay`: "o dia da semana no formato 0 a 6 [...] começando no domingo"; "hoje é domingo".
- `getFullYear` "traz o ano com os quatro dígitos"; `getYear` traz "115, porque [...] o ano zero 1900".
- `getHours` dá 18 (18h32); `getMinutes`, os minutos; `getSeconds`, "de 0 a 59".
- "Ele vai trazer sempre os meses de 0 a 11, ao invés de 1 a 12": novembro é 10.
- "Eu criei um novo objeto [...] atribui uma variável date [...] ele vai ficar parado ali, foi aquele tempo que eu atribuo."
- `getTime` "faz a quantidade de milissegundos desde primeiro de janeiro de 1980 [...] É basicamente o que faz o `Date.now`."
- "Você consegue setar horas, se consegue setar minutos, até milissegundos [...] dê uma olhada na documentação."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic trata datas em `references/nodejs-core.md` (seção Date/Time: Temporal API e date-fns). Dela [skill: lang-dynamic]: Temporal é Stage 4 desde março de 2026 e global no Node 26; `date-fns` serve em qualquer LTS. Verificado no Node 22: `new Date(16747 * 864e5)` → `2015-11-08T00:00:00.000Z`; 16747 ÷ 365 = 45,88; 16747 × 24 = 401.928 horas; para `new Date(2015, 10, 8, 18, 32)`: `getDate()` 8, `getDay()` 0, `getFullYear()` 2015, `getYear()` 115, `getHours()` 18, `getMonth()` 10, `getTime() === +date`.

1. **A época é 1970, não 1980.** O Unix epoch é 1970-01-01T00:00:00Z. A aula diz "1980" seis vezes e "1970" uma; os números dela (16.747 dias até 8/11/2015) só fecham com 1970. Pode ser erro de fala ou de legenda (setenta/oitenta); o raw mantém o literal ([[wiki/concepts/objeto-date-javascript]]).
2. **`getDate` vai de 1 a 31**, não de 0. Só `getMonth` (0–11) e `getDay` (0–6) são base zero.
3. **`getYear` é legado.** Está no Anexo B do ECMAScript; o certo é `getFullYear` `[external]`.
4. **`getTime` devolve milissegundos**; a aula diz "segundos" uma vez e milissegundos logo depois.
5. **Os getters usam o fuso local.** `getHours` deu 18 no horário de quem gravou; `getUTCHours` dá o UTC. O instante guardado é um número de ms desde a época, sem fuso. A skill escreve que o Date "é sempre UTC internamente"; o número não tem fuso, mas os getters sem `UTC` convertem para o local.
6. **Medir com `Date.now()`** tem resolução de 1 ms e acompanha ajustes do relógio do sistema. Para benchmark, `performance.now()` é monotônico e tem fração de ms `[external]`. Um laço vazio de 10 mil voltas também pode ser otimizado pelo JIT; o número da aula mede pouco.
7. **Hoje: Temporal.** `Temporal.Now`, `PlainDate`, `ZonedDateTime` resolvem fuso, aritmética e meses base zero, problemas clássicos do `Date` [skill: lang-dynamic]. ([[wiki/sources/temporal]] é outra coisa: o orquestrador de workflows Temporal.)

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/objeto-date-javascript]]
- [[wiki/concepts/objetos-javascript]]

## Open Questions

- **O vídeo 04 ("O objeto Date")** veio com uma única legenda, que não é fala da aula; ficou de fora. A introdução ao `new Date()` está perdida.
- **"quem tiver usava se essa padrão"**, **"sem passado"**: literais.
- **"usar o áudio dele"**: talvez "usar o new Date"; literal.
- **"dividindo por miúdos"**, **"foram quase 400 de uma vida você de 48 horas"** (401.928 horas): literais.
- **"de neve de tempo"**, **"vai igual a, quando for menor que 10 mil, mas mais tarde eu não vou deixar de fazer nada"** (o `for`), **"vai de Wall Street Journal"** (o `var end = Date.now()`?), **"por meio dele da espontaneidade de novo"**: literais.
- **"Todo domingo tem base zero"**, **"quarta 3, e 4"** (quinta?), **"Um ponto que ele vai trazer 115"**, **"Se o ano zero 1990"** (corrigido na fala para 1900): literais.
- **"`getMilliseconds`, uma lanchonete"**, **"todos os minutos"**, **"ele só veio quando estava"**, **"no caso base 10"**, **"Anos... ele vai trazer de 0 a 59"** (o `getSeconds`?), **"O que é que ele vai trazer"** (o `getTime`?), **"`date.getTime` estava"**: literais.
- **"o sétimo lugar do grid"**: literal.

## Raw quotes

- "O tempo não para."
- "Ele vai trazer sempre os meses de 0 a 11, ao invés de 1 a 12."
