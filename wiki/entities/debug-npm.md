---
type: entity
title: "debug (pacote npm)"
aliases: ["debug", "debug-js", "pacote debug", "variável DEBUG"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_count: 1
tags: [nodejs, npm, logging, debugging, biblioteca]
skill: lang-dynamic
status: draft
---

# debug (pacote npm)

Biblioteca de log de depuração para JavaScript. Cada log pertence a um **namespace** e fica desligado até a [[wiki/concepts/variavel-de-ambiente]] `DEBUG` ligá-lo. É o que o [[wiki/entities/express]] usa por dentro no lugar do `console.log` ([[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]).

## Uso

Reconstruído a partir da descrição falada; o código não aparece na transcrição.

```js
// index.js
const log = require('debug')('api:main')

app.use((req, res, next) => {
  log('request em %s', new Date().toISOString())
  next()
})
```

| Comando | O que mostra |
|---|---|
| `node index.js` | Nada do `debug` |
| `DEBUG=* node index.js` | Tudo, inclusive os logs internos do Express |
| `DEBUG=api:* node index.js` | Só os namespaces da aplicação |
| `DEBUG=api:math node index.js` | Só um módulo |

O padrão `app:módulo` é o que torna o filtro útil.

## O que ele resolve e o que não resolve

- **Resolve o ruído e o custo quando desligado:** a função retorna logo no início se o namespace não está ativo ([external](https://github.com/debug-js/debug/blob/master/src/common.js)). Os argumentos da chamada ainda são avaliados antes.
- **Não resolve o bloqueio quando ligado:** a saída vai por `process.stderr.write` ([external](https://github.com/debug-js/debug/blob/master/src/node.js)), com as mesmas regras de escrita do `console.log`. Ver [[wiki/concepts/event-loop-performance-js]].
- **Não é logger de produção:** para isso, [[wiki/entities/pino]] ou Winston, com [[wiki/concepts/logging-estruturado]].

## Cuidados

- **Declare no `package.json`.** O vídeo usa a cópia que veio com o Express, uma dependência transitiva.
- **Versão 4.4.2 comprometida:** publicada com malware no [[wiki/entities/npm]] em 8 de setembro de 2025 ([external](https://github.com/advisories/GHSA-4x49-vf9v-38px)).
- **Dados sensíveis:** logar body e query pode expor senha e token.

## Key Sources

- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: demo com Express, namespaces `api:main` e `api:math`, filtros por `DEBUG`
