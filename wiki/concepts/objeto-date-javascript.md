---
type: concept
title: "O objeto Date do JavaScript"
aliases: ["Date", "new Date", "Date.now", "getTime", "getFullYear", "getMonth", "getDay", "getDate", "Unix epoch", "epoch", "timestamp em milissegundos"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [javascript, date, date-now, unix-epoch, timestamp, temporal, built-in-objects]
skill: lang-dynamic
status: stub
---

# O objeto Date do JavaScript

## TL;DR

Um `Date` guarda um único número: milissegundos desde o Unix epoch, 1970-01-01T00:00:00Z. `new Date()` congela o instante da criação; `Date.now()` (estático) devolve esse número para o agora, sem criar objeto. Os getters convertem o número para o fuso local (`getHours`) ou para UTC (`getUTCHours`).

## Getters e suas bases

| Método | Faixa | Observação |
|---|---|---|
| `getFullYear()` | ano com 4 dígitos | `getYear()` é legado (ano − 1900; 2015 → 115) |
| `getMonth()` | 0–11 | base zero: novembro é 10 |
| `getDate()` | 1–31 | dia do mês, **não** base zero |
| `getDay()` | 0–6 | 0 = domingo |
| `getHours()` / `getMinutes()` / `getSeconds()` | 0–23 / 0–59 / 0–59 | fuso local |
| `getMilliseconds()` | 0–999 | |
| `getTime()` | ms desde o epoch | igual a `+date` e ao `Date.now()` do instante |

Cada getter tem um setter (`setHours`, `setMinutes`...) e uma versão UTC.

## Usos e limites

- **Duração:** `end - start` com `Date.now()`; ÷1000 segundos, ÷60 minutos, ÷60 horas, ÷24 dias. Para benchmark, `performance.now()` é monotônico e mais fino `[external]`.
- **Armadilhas:** mês base zero, fuso implícito nos getters, objeto mutável (setters alteram a instância), parse de string dependente de formato.
- **Substitutos:** Temporal (Stage 4 em 2026, global no Node 26) com `PlainDate`, `ZonedDateTime` e `Duration`; `date-fns` em qualquer LTS [skill: lang-dynamic]. Não confundir com [[wiki/sources/temporal]], o orquestrador de workflows.
- Gerar IDs ordenáveis por tempo também parte do epoch em ms ([[wiki/concepts/snowflake-id]]).

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-date-propriedades-e-metodos]], gravado em 8/11/2015: `Date.now` como método estático, conversão até 16.747 dias e 45,88 anos, medição de um `for` com `end - start`, e o tour dos getters numa instância "parada" no momento da criação. A aula diz que a contagem começa em 1980 (o certo é 1970, e a conta dela usa 1970) e que `getDate` vai de 0 a 31 (vai de 1). O vídeo de apresentação do `new Date()` não tem transcrição.

## Key sources

- [[wiki/sources/javascript-ninja-objeto-date-propriedades-e-metodos]]: JavaScript Ninja, semana 31, vídeo 05: Date.now, conversões, getters
