---
type: concept
title: "Event-Driven Architecture (EDA)"
aliases: ["arquitetura orientada a eventos", "eda", "event driven"]
date_created: 2026-07-30
date_updated: 2026-12-18
source_count: 13
tags: [event-driven, mensageria, saga-pattern, cqrs, microsservicos, arquitetura]
skill: tech-mentor-backend
status: stub
---

# Event-Driven Architecture (EDA)

Estilo arquitetural onde componentes se comunicam publicando e reagindo a eventos, em vez de chamadas síncronas diretas. Um evento representa algo que já aconteceu (`OrderCreated`, `PaymentApproved`); quem produz o evento não sabe nem se importa quem vai consumi-lo.

## Relação com Saga Pattern e Filas

EDA é a base que viabiliza o [[wiki/concepts/saga-pattern|Saga Pattern]] coreografado: em vez de um coordinator central bloqueando serviços (como no [[wiki/concepts/two-phase-commit|two-phase commit]]), cada serviço publica eventos numa fila/broker (ex.: [[wiki/entities/rabbitmq]]) e reage a eventos de outros serviços. Isso elimina o gargalo de coordenação síncrona, ao custo de exigir compensação manual quando uma etapa falha. Ver [[wiki/sources/microsservicos-do-zero-deadlock-2pc-saga-cqrs]].

## Relação com CQRS

Também aparece como mecanismo de propagação em [[wiki/concepts/cqrs]]: ao invés de replicação de banco tradicional, uma atualização no lado de escrita dispara um evento/trigger que atualiza o lado de leitura — introduzindo o mesmo trade-off de consistência eventual (delay entre escrita e leitura refletida).

## Trade-off Central: Consistência Eventual

Ganha-se desacoplamento e ausência de gargalo síncrono; perde-se consistência imediata — sempre existe uma janela de tempo (a fonte cita 1-3 segundos como exemplo) entre o evento acontecer e todos os consumidores refletirem esse estado. Por isso EDA nem sempre é a escolha certa: sistemas que exigem resposta imediata de baixíssima latência não toleram esse delay.

## Risco Explícito no CQRS: o Bug da Escrita Dupla

[[wiki/sources/cqrs-volume-modelo-consistencia-forte-eventual]] nomeia diretamente o risco de usar eventos como mecanismo de sincronização em [[wiki/concepts/cqrs]]: escrever na base e publicar o evento não são atômicos por padrão — se as duas escritas divergirem, gera-se uma inconsistência entre o que foi salvo e o que foi lido. Ver [[wiki/concepts/dual-write-problem]] e a solução via [[wiki/concepts/outbox-pattern]].

## Publicar Evento no Broker Não É Atômico com a Escrita no Banco

[[wiki/sources/transactional-outbox-pattern-entrevista-cadastro-usuario]] mostra, num exemplo passo a passo (cadastro de usuário disparando e-mail de boas-vindas), que essa não-atomicidade não é um detalhe raro de CQRS — é estrutural a qualquer arquitetura orientada a eventos: gravar no banco e publicar um evento são duas operações independentes, e nenhuma transação local cobre a segunda. Ver [[wiki/concepts/dual-write-problem]] e a solução via [[wiki/concepts/outbox-pattern]].

## Comunicação Assíncrona como Base

[[wiki/entities/bernardo-lobato]] apresenta a [[wiki/concepts/comunicacao-assincrona]] como conceito prévio a EDA, [[wiki/concepts/cqrs]], [[wiki/concepts/event-sourcing]] e [[wiki/concepts/microsservicos]]; o exemplo de pedidos (um evento, vários consumidores independentes) é a forma mais simples de EDA. Risco citado: adotar sem estudo ou emular síncrono sobre assíncrono.

## Exemplo mínimo: pedido criado → consumidores

Evento 'pedido criado' consumido por Pagamentos, que publica 'pagamento aprovado/reprovado' consumido por E-mail ([[wiki/concepts/modelo-mental-rabbitmq]]). [[wiki/sources/rabbitmq-como-funciona-producer-exchange-fila-consumer-simulador]]

## Serverless É Orientado a Eventos

[[wiki/sources/o-que-e-serverless-red-hat]] define a computação [[wiki/concepts/serverless]] como orientada a eventos: a função só roda quando um evento a dispara. A primeira desvantagem que a página aponta é a mesma desta página: com várias funções interagindo de forma assíncrona, o fluxo fica difícil de seguir.

## Key Sources

- [[wiki/sources/event-driven-architecture]] — EDA desacopla produtores de consumidores via eventos — comunicação assíncrona, temporal decoupling. Dois padrões de coordenação: Choreography (cada serviço reage a eventos, sem coordenador) e...
- [[wiki/sources/integration-patterns-eip]] — Enterprise Integration Patterns (Hohpe & Woolf) são padrões reutilizáveis para integração assíncrona. Os 3 mais práticos: Claim Check (armazena payload grande externamente, envia referência),...
- [[wiki/sources/microsservicos-do-zero-deadlock-2pc-saga-cqrs]] — EDA como nome da arquitetura de fila usada para Saga Pattern, e como mecanismo de propagação write→read em CQRS, com o trade-off de latência/consistência eventual
- [[wiki/sources/cqrs-volume-modelo-consistencia-forte-eventual]] — eventos como opção de consistência eventual no CQRS que permite transformação livre do read model; nomeia explicitamente o bug da escrita dupla como risco
- [[wiki/sources/transactional-outbox-pattern-entrevista-cadastro-usuario]] — exemplo didático completo (cadastro + e-mail) de por que publicar um evento nunca é atômico com a escrita no banco, com a solução via outbox e CDC/Debezium
- [[wiki/sources/comunicacao-assincrona-arquiteturas-distribuidas-bernardo-lobato]] — comunicação assíncrona como pré-requisito conceitual de EDA/CQRS/Event Sourcing; exemplo de pedidos
- [[wiki/sources/cqrs-desbalanco-leitura-escrita-banco-de-leitura-eventos]] — evento pós-escrita ('formulário cadastrado') processado por [[wiki/concepts/event-handler]] para popular o [[wiki/concepts/read-model]]
- [[wiki/sources/rabbitmq-como-funciona-producer-exchange-fila-consumer-simulador]] — encadeamento de eventos no RabbitMQ
- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]] — eventos de order/produto disparam indexação e recomendação em um [[wiki/concepts/microagente]]
- [[wiki/sources/arquitetura-orientada-a-eventos-luiz-gago-faria-otavio-santana-eduardo-macris]] — visão de decisão: desacoplamento, evento≠comando, trade-offs (complexidade, rastreabilidade, versionamento), hype e maturidade. Ver [[wiki/concepts/evento-vs-comando]], [[wiki/concepts/mensageria-vs-eda]], [[wiki/concepts/evento-enxuto-vs-evento-gordo]], [[wiki/concepts/eda-de-fachada]]

## Key sources (adição 2026-10-09)

- [[wiki/sources/cqrs-quando-faz-sentido-cqs-bernardo-lobato]] — EDA é opcional no CQRS: evento do write model consumido para atualizar o read model é uma combinação possível, não requisito

## Key sources (adição 2026-11-03)

- [[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] — emissor desacoplado dos ouvintes no exemplo de compra e analytics; o autor trata event driven como mais amplo que Observer
- [[wiki/sources/o-que-e-serverless-red-hat]] — serverless como execução por evento; complexidade de várias funções assíncronas
