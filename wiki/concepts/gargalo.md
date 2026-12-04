---
type: concept
title: "Gargalo"
aliases: ["bottleneck", "gargalo de sistema", "ponto de contenção"]
date_created: 2026-06-26
date_updated: 2026-12-04
source_count: 7
tags: [system-design, performance, escalabilidade, debugging, monitoramento]
skill: tech-mentor-system-design
status: draft
---

# Gargalo

O componente de um sistema que **limita o throughput total** — o ponto mais lento da cadeia que determina a velocidade máxima do sistema inteiro. Identificar o gargalo correto é a primeira regra antes de qualquer ação de escalabilidade.

> "A corrente é tão forte quanto seu elo mais fraco."

## Por que identificar antes de escalar

Adicionar recursos na camada errada não resolve — e ainda desperdiça dinheiro:

- Adicionar servidores de aplicação se o banco está travando → banco continua travando
- Otimizar código se o problema é rede → rede continua lenta
- Escalar a API se o gargalo é uma fila de jobs → fila continua represada

## Gargalos comuns por camada

| Camada | Sintoma | Solução típica |
|---|---|---|
| **CPU** | CPU acima de 70% constantemente | Escalabilidade vertical ou horizontal |
| **Memória** | RAM no limite, swap ativo | Aumentar RAM ou reduzir footprint |
| **Banco de dados** | Queries lentas, connection pool esgotado | Cache, índices, read replicas, sharding |
| **Rede** | Latência alta, timeouts | CDN, compressão, HTTP/2, proximidade geográfica |
| **Fila** | Fila crescendo mais rápido do que é processada | Mais workers, particionamento |
| **Código** | CPU alta sem carga externa | Profiling, algoritmo ineficiente ([[big-o]]) |

## Banco de dados é o gargalo mais comum

Na maioria dos sistemas web, a camada de aplicação escala facilmente (é [[stateless]], horizontal). O banco de dados é stateful por natureza e concentra toda a contention. Por isso:

1. **Cache primeiro** — [[wiki/concepts/cache]] reduz hits ao banco sem complexidade de escala
2. **Índices** — a diferença entre 1s e 1ms em uma query
3. **Read replicas** — distribui carga de leitura ([[replicacao-de-banco]])
4. **Sharding** — último recurso quando writes também precisam escalar ([[sharding]])

## Métricas de alerta

| Métrica | Threshold de preocupação |
|---|---|
| Latência | Requisições de 100ms agora levam 500ms |
| CPU | Acima de 70% sem folga para picos |
| Memória | Constantemente no limite, swap em uso |
| Fila | Tamanho crescendo consistentemente |

## Regra de ouro

> "Não escale prematuramente. Identifique o gargalo. Escale a camada certa."

## Relação com outros conceitos

- [[big-o]] — complexidade algorítmica ruim é gargalo de código puro
- [[wiki/concepts/cache]] — a ferramenta mais eficiente para aliviar gargalo de banco
- [[sharding]] e [[replicacao-de-banco]] — soluções para gargalo no banco de dados
- [[escalabilidade-horizontal]] — solução para gargalo na camada de aplicação
- [[auto-scaling]] — automatiza a resposta ao gargalo detectado por métricas

## Enquadramento: Gargalo, Não Catálogo

Mensagem central da fonte: a pergunta não é "o que é um load balancer", e sim "qual é o gargalo atual e qual o custo da decisão" (latência, consistência, resiliência, custo). No caso, cada problema observado (back end lento, imagem lenta, picos, spam) é mapeado a um bloco ([[wiki/concepts/building-blocks-system-design]], [[wiki/concepts/design-em-camadas]]).

## Memória como gargalo no processador

[[wiki/sources/por-que-cpus-nao-evoluem-como-antes-power-wall-gpus]] lembra que boa parte dos programas é limitada pela leitura e escrita em memória ou disco, e não pela CPU. A [[wiki/concepts/gpu]] ataca o problema escondendo essa latência com outro trabalho em paralelo.

## Key sources

- [[wiki/sources/escalabilidade-vertical-horizontal-system-design]]
- [[wiki/sources/observabilidade-ponta-a-ponta-opentelemetry-ia-amsterdam]] — CPU profile/flame graph como técnica prática de "gargalo de código": tirar uma foto da CPU para achar a função que mais consome tempo de execução; caso real onde isso revelou um pacote compartilhado travando o event loop, corrigido com ~50% de ganho de velocidade
- [[wiki/sources/system-design-simulador-hotel-booking-replit]] — num simulador interativo, aumentar tráfego expõe o SQL database em vermelho (bottleneck flag, disponibilidade caindo a 55%); a sequência de correção segue exatamente a regra de ouro desta página — cache primeiro, réplicas depois — e mostra o gargalo se deslocando do banco para o app server assim que o banco deixa de ser o elo mais fraco
- [[wiki/sources/back-pressure-producer-consumer-filas-bounded-admission-control]] — exemplo de [[wiki/concepts/back-pressure]] em que o consumidor parece lento, mas o gargalo real está no banco de dados; escalar o consumidor sem identificar isso não resolve nada
- [[wiki/sources/como-estudar-system-design-building-blocks-instagram-simplificado]] — gargalo atual + custo da decisão como pergunta central; quatro problemas observados mapeados a blocos

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]] — mesmo sintoma (lentidão) com quatro causas possíveis (consulta, síncrono, acoplamento, componente sobrecarregado); diagnóstico com tracing/APM, métricas e `EXPLAIN` antes de reestruturar ([[wiki/concepts/diagnostico-antes-de-reestruturar]]).
- [[wiki/sources/por-que-cpus-nao-evoluem-como-antes-power-wall-gpus]] — memória e disco como limite dos programas; GPU esconde essa latência

## Achar o gargalo antes de otimizar (2026-12-04)

[[wiki/sources/metodo-star-galego]]: no exemplo STAR, a Ação começa por "analisei o código, os logs, o X-Ray da Amazon" e só então "identifiquei o gargalo como sendo em I/O". A ordem medir → identificar → corrigir é o que dá credibilidade ao resultado.

- [[wiki/sources/metodo-star-galego]]
