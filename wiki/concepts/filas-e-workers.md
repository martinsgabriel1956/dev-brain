---
type: concept
title: "Filas e Workers"
aliases: ["job queue", "background processing", "async workers", "processamento assíncrono"]
date_created: 2026-07-09
date_updated: 2026-11-30
source_count: 14
tags: [filas, workers, background-jobs, mensageria, backend, retry, idempotencia]
skill: tech-mentor-backend
status: stub
---

# Filas e Workers

Nem todo trabalho precisa acontecer enquanto o usuário espera. No checkout, o sistema precisa responder rápido — mas enviar e-mail, gerar nota fiscal, etc. são jobs que não precisam travar a resposta principal.

Uma fila desacopla o pedido do processamento pesado: a API coloca uma mensagem na fila, um **worker** consome essa mensagem depois. Se o volume de jobs cresce, a fila acumula; se é preciso processar mais rápido, sobem-se mais workers.

> Nota: esta página trata do padrão arquitetural de processamento assíncrono. Para a estrutura de dados FIFO subjacente, ver [[wiki/concepts/fila]].

## Riscos que a fila introduz

| Risco | Pergunta a responder |
|---|---|
| Job falha | Existe retry? Com que backoff? |
| Job processa duas vezes | A operação é idempotente? |
| Fila cresce mais rápido que o consumo | Autoscaling de workers? Backpressure? |
| Ordem importa | A fila garante ordem de entrega ou apenas at-least-once? |

## Distinção de Pub/Sub: quem depende de quem

Fila e worker não são o mesmo modelo mental de [[wiki/concepts/pub-sub|Pub/Sub]]. Numa message queue, o serviço que enfileira o job **depende** de alguém executá-lo (ex.: comprimir uma imagem) — é uma inversão de dependência em relação ao Pub/Sub, onde o publicador não depende de ninguém estar ouvindo. Também por isso múltiplos workers numa mesma fila devem **competir** pelos jobs (cada job processado uma única vez), nunca duplicar o processamento — diferente do fan-out de Pub/Sub, onde cada assinante recebe sua própria cópia do evento.

## Exemplo mínimo com BullMQ

Producer e worker como dois processos independentes (ex.: Bun), comunicando-se apenas via Redis — nunca por chamada de função direta. Parar o producer não trava o worker (ele drena a fila); parar o worker não perde jobs (retoma de onde parou ao reconectar). Ver [[wiki/concepts/bullmq]] para a anatomia da lib.

## Fila Dedicada por Prioridade: Ambulance Pattern

Quando tráfego de alta prioridade compete com tráfego normal pelos mesmos workers, a tentação é priorizar via campo de prioridade na mensagem — mas isso causa starvation do fluxo normal (mensagens prioritárias sempre furam a fila). O padrão recomendado é separar fisicamente em duas filas e, opcionalmente, dedicar instâncias de worker específicas a cada fila — permitindo processamento paralelo real sem que um fluxo bloqueie o outro. Ver [[wiki/concepts/ambulance-pattern]].

## Filas como saída para SSR CPU-bound travando o event loop

Além do caso clássico de checkout (não travar a resposta principal com envio de e-mail/nota fiscal), filas também servem como saída quando o trabalho pesado é **renderização SSR** em Node.js: renderizar um componente gigante ou transformar um payload grande antes de renderizar é uma operação CPU-bound que trava o [[wiki/concepts/event-loop-performance-js|event loop]] inteiro enquanto roda — nenhuma outra requisição é atendida nesse período, nem mesmo I/O que já retornou. Tirar esse trabalho do caminho síncrono da requisição via fila (processar fora da resposta imediata) é uma das soluções, ao lado de [[wiki/concepts/thread|worker threads]] e cache de renderização. Ver [[wiki/concepts/renderizacao-ssr-vs-csr]].

## Relação com outros conceitos

- [[wiki/concepts/fila]] — a estrutura de dados FIFO que fundamenta o padrão
- [[wiki/concepts/ambulance-pattern]] — variante com múltiplas filas e workers dedicados por canal de prioridade
- [[wiki/concepts/escalabilidade-horizontal]] — workers escalam horizontalmente de forma independente da API
- [[wiki/concepts/stateless]] — jobs em andamento não podem depender de estado local do worker, sob risco de perda se a instância cair
- [[wiki/concepts/pub-sub]] — modelo mental oposto: publica um trabalho a ser feito, não um fato
- [[wiki/concepts/bullmq]] — implementação concreta em Node.js/Bun sobre Redis
- Ver detalhamento de BullMQ, SKIP LOCKED, DLQ e fan-out em [[wiki/sources/background-jobs]] e `references/background-jobs.md` (tech-mentor-backend)

## Caso: Miniatura Assíncrona no Upload

Após o upload, publica-se mensagem na fila e um worker gera a miniatura; o usuário continua usando a plataforma com barra de progresso. Quando usar: resposta não precisa ser síncrona. Autor prefere RabbitMQ (mais simples) a Kafka ("muito grande") — depende do contexto.

## Key sources

- [[wiki/sources/10-conceitos-fundamentais-backend]]
- [[wiki/sources/pub-sub-message-queue-bullmq-na-pratica]]
- [[wiki/sources/system-design-por-nivel-junior-pleno-senior]] — workers aparecem como conhecimento esperado a partir de pleno; em nível sênior, o uso de background jobs/workers para aliviar carga do sistema é tratado como ferramenta central de escala
- [[wiki/sources/escalar-para-um-milhao-de-usuarios]] — computações pesadas (processar vídeo/imagem, gerar PDF) publicadas como jobs numa fila; worker (thread em outra máquina, lambda) puxa e processa, aliviando os servidores web para responderem rápido. A fonte chama isso de "publisher/subscriber" — na prática, uma job queue / competing consumers
- [[wiki/sources/cache-vs-buffer-diferenca-conceitual]] — a fila entre produtor e consumidor como [[wiki/concepts/buffer]] que absorve picos (ex.: Black Friday) e permite processamento em ritmo constante
- [[wiki/sources/back-pressure-producer-consumer-filas-bounded-admission-control]] — o que fazer quando o worker não acompanha o ritmo do produtor: identificar o gargalo, podar stale jobs, processar em batches, e controlar a admissão de novos jobs (ver [[wiki/concepts/admission-control]])
- [[wiki/sources/escalando-aplicacao-zero-a-um-milhao-usuarios-renato-augusto]] — mesmo padrão (job pesado → mensagem na fila → resposta imediata → worker processa em background), com nomes concretos de ferramentas (RabbitMQ, Kafka, AWS SQS) e a analogia de checkout de e-commerce: "pagar" não trava a tela até o gateway confirmar, exatamente como o padrão de resposta imediata + confirmação assíncrona
- [[wiki/sources/ambulance-pattern-priorizacao-mensagens-mark-richards]] — separar fila e instância de worker por canal de prioridade, para evitar que tráfego de alta prioridade trave o fluxo normal (starvation)
- [[wiki/sources/node-single-thread-ssr-bloqueio-event-loop]] — filas como uma das soluções reais (junto de worker threads e cache) para SSR CPU-bound travando o event loop de Node.js, tirando o trabalho pesado do caminho síncrono da requisição
- [[wiki/sources/como-estudar-system-design-building-blocks-instagram-simplificado]] — Instagram simplificado: upload → fila → worker gera miniatura (assíncrono); RabbitMQ vs Kafka por contexto
- [[wiki/sources/cqrs-desbalanco-leitura-escrita-banco-de-leitura-eventos]] — consumer assíncrono lê filas do RabbitMQ e grava no banco de leitura; escalável independentemente da aplicação de escrita

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]] — fila/processamento assíncrono como alternativa mais barata que microsserviços quando o gargalo é trabalho pesado síncrono na requisição; custo: fluxo mais difícil de acompanhar.


## Key sources (adição 2026-10-07)

- [[wiki/sources/desafio-sistema-notificacao-system-design-reprova-senior-ana]] — workers por canal (push/e-mail/SMS) atrás de filas por prioridade.
- [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]]: Vercel Workflows (`'use workflow'`) como alternativa a Trigger.dev/Inngest para jobs em background
