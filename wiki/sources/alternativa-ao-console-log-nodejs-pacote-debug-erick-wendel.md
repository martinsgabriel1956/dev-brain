---
type: source
title: "Alternativa ao console.log no Node.js: o pacote debug"
aliases: ["pacote debug erick wendel", "console.log bloqueante node", "DEBUG=* express"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel.md
source_url: ""
author: "Erick Wendel"
date_published: ""
date_ingested: 2026-12-15
source_count: 0
tags: [nodejs, javascript, logging, debug, console, express, variavel-de-ambiente, performance, pino, winston]
skill: lang-dynamic
status: draft
---

# Alternativa ao console.log no Node.js: o pacote debug

**Formato:** transcrição de vídeo do YouTube (legenda automática, PT-BR), com muitos erros de reconhecimento. É codificação ao vivo, e a transcrição descreve o código sem mostrá-lo.

## TL;DR

[[wiki/entities/erick-wendel]] explica por que bibliotecas como o [[wiki/entities/express]] não enchem o terminal de `console.log`: elas usam o pacote [[wiki/entities/debug-npm|debug]], cujos logs ficam desligados até alguém definir a [[wiki/concepts/variavel-de-ambiente]] `DEBUG`. Na demo, ele liga os logs internos do Express, cria os namespaces `api:main` (num [[wiki/concepts/middleware]]) e `api:math` (num módulo) e filtra por `*`, `api:*` ou pelo nome exato. Ele desaconselha trocar o `console.log` global pelo `debug`. Para produção, recomenda [[wiki/entities/pino]] ou Winston. Fecha com um desafio: [[wiki/concepts/teste-de-carga]] com 300 usuários, com e sem `console.log`.

## Key Claims

1. **`console.log` é bloqueante: cada chamada é impressa de forma síncrona e pode atrasar a resposta ao cliente.** Evidência: afirmação do autor. Confiança: alta para terminal e arquivo, incompleta no geral (ver Divergências). → [[wiki/concepts/console-api]], [[wiki/concepts/event-loop-performance-js]]
2. **Formatar a saída com ferramenta de terceiro piora o custo.** Evidência: só afirmação. Confiança: média.
3. **Express e outras bibliotecas usam `debug`.** Evidência: demo com `DEBUG` e busca no `package-lock`. Confiança: alta; o Express 5.3.0 declara `debug ^4.4.0` ([external](https://registry.npmjs.org/express/latest)). → [[wiki/entities/debug-npm]]
4. **Uma variável de ambiente liga os logs, sem mudar o código.** Evidência: a mesma aplicação, rodada com `DEBUG`, passa a mostrar a rota e os dados internos. → [[wiki/concepts/variavel-de-ambiente]]
5. **Namespaces com padrão comum permitem filtrar.** `*` mostra tudo, `api:*` só a aplicação, `api:math` só um módulo. Cada namespace sai com uma cor. Evidência: demo.
6. **Não substitua o `console.log` global.** O time pode não saber da mudança, e um problema de performance na função trocada atinge todas as aplicações que dependem dela. Evidência: argumento. Confiança: alta. → [[wiki/concepts/poluicao-do-escopo-global]]
7. **`console.log` é para desenvolvimento; em produção, use ferramenta de log.** Pino é "o mais veloz da atualidade"; Winston tem muitos plugins, como Elasticsearch e serviços externos. Confiança: alta para a recomendação; a skill também indica Pino para projetos novos. → [[wiki/concepts/logs-em-producao]], [[wiki/concepts/logging-estruturado]]
8. **Tirar os `console.log` muda o tempo de resposta "de forma considerável".** Evidência: nenhuma no vídeo; é um desafio ao espectador, sem números. Confiança: média, depende do volume de log e do destino da saída. → [[wiki/concepts/teste-de-carga]]

## Entities

[[wiki/entities/erick-wendel]] · [[wiki/entities/debug-npm]] · [[wiki/entities/express]] · [[wiki/entities/pino]] · [[wiki/entities/nodejs]] · [[wiki/entities/npm]] · Winston, Elasticsearch, freeCodeCamp (sem página)

## Concepts

[[wiki/concepts/console-api]] · [[wiki/concepts/event-loop-performance-js]] · [[wiki/concepts/logs-em-producao]] · [[wiki/concepts/logging-estruturado]] · [[wiki/concepts/variavel-de-ambiente]] · [[wiki/concepts/middleware]] · [[wiki/concepts/debugging]] · [[wiki/concepts/teste-de-carga]] · [[wiki/concepts/poluicao-do-escopo-global]]

## Divergências e confiança

- **O `debug` ligado também escreve de forma síncrona no terminal.** A implementação para Node chama `process.stderr.write` ([external](https://github.com/debug-js/debug/blob/master/src/node.js)), sujeito às mesmas regras do `console.log`. O ganho está em outro lugar: desligado, a função retorna na primeira linha ([external](https://github.com/debug-js/debug/blob/master/src/common.js)). O vídeo deixa a impressão de que o pacote resolve o bloqueio em si.
- **"Bloqueante" depende do destino.** Segundo a documentação do Node, arquivo é síncrono em Windows e POSIX; terminal é síncrono em POSIX e assíncrono no Windows; pipe é assíncrono em POSIX e síncrono no Windows ([external](https://nodejs.org/api/process.html#a-note-on-process-io)). A mesma página alerta para o impacto de logar em produção por esses streams.
- **Consequência para o desafio:** medir com a saída num terminal não representa um processo de produção cuja saída vai para um pipe `[inferência]`.
- **Não dependa do `debug` que veio com o Express.** O vídeo diz que não precisou instalar, porque ele "já veio". Isso é dependência transitiva: pode mudar de versão ou sumir numa atualização. Quem faz `require('debug')` deve declará-lo no próprio `package.json` `[inferência]`.
- **"Usado em todos os pacotes npm"** é exagero; vale como "muito usado".
- **Segurança, fora do vídeo:** a versão 4.4.2 do `debug` foi publicada com malware em 8 de setembro de 2025 ([external](https://github.com/advisories/GHSA-4x49-vf9v-38px)). E o exemplo de logar body e query pode expor senha ou token; a skill mostra `redact` no Pino para isso `[skill: lang-dynamic]`.
- **Data:** "mil inscritos em apenas um mês de canal" indica vídeo do começo do canal; data exata não identificada. O "mais veloz da atualidade" é dessa época.

## Open Questions

- Qual é a diferença medida entre `console.log`, `debug` desligado, `debug` ligado e Pino, com saída em terminal e em pipe? Nem o vídeo nem este ingest mediram.
- O Node tem `util.debuglog`, nativo e parecido, ligado por `NODE_DEBUG`. Quando ele basta no lugar do pacote? O vídeo não cita.

## Raw quotes worth keeping

- "Eles não usam console.log, mas eles usam biblioteca chamada debug."
