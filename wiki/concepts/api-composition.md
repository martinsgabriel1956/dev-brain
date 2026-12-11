---
type: concept
title: "API Composition"
aliases: ["api composer", "composição de apis", "agregação de endpoints"]
date_created: 2026-07-23
date_updated: 2026-12-10
source_count: 5
tags: [api-composition, fan-out, aggregation-layer, api-gateway, bff, n-plus-one, dataloader, graphql]
skill: tech-mentor-backend
status: draft
---

# API Composition

Padrão em que um componente central — o **API Composer** — orquestra chamadas a múltiplos serviços/APIs e devolve um único resultado agregado ao cliente, descartando dados desnecessários no contexto ou adicionando dados úteis para aquela etapa de uso.

## Problema que Resolve

Um [[wiki/concepts/api-gateway]] sozinho resolve o problema de ponto único de entrada e roteamento, mas não resolve, por si só: (1) a necessidade do cliente fazer múltiplas requisições sequenciais para montar uma única tela, e (2) a falta de um objeto de retorno já lapidado para o contexto do cliente. API Composition ataca exatamente esses dois pontos.

## Fan-out — a Técnica Central

Chamar os serviços em paralelo em vez de sequencialmente:

```typescript
// ❌ Sequencial — latência = A + B + C
const user    = await userService.getById(userId);
const orders  = await orderService.getByUser(userId);
const balance = await walletService.getBalance(userId);

// ✅ Fan-out — latência = max(A, B, C)
const [user, orders, balance] = await Promise.all([
  userService.getById(userId),
  orderService.getByUser(userId),
  walletService.getBalance(userId),
]);
```

Para tolerar falhas parciais (um serviço fora do ar não deve derrubar a resposta inteira), usar `Promise.allSettled` em vez de `Promise.all`.

## Request Collapsing

Quando múltiplas chamadas por ID estão dispersas no código (padrão N+1), DataLoader agrupa chamadas feitas no mesmo tick em uma única chamada batched — técnica que não é exclusiva de GraphQL, aplicável a qualquer camada de composição.

## Onde Vive

O API Composer pode ser um componente dedicado ou, mais comumente na prática, a própria lógica de um [[wiki/concepts/bff-pattern]] — o BFF é, funcionalmente, um API Composer especializado para um único tipo de cliente.

## Como Opção de Consistência Forte no CQRS

[[wiki/sources/cqrs-volume-modelo-consistencia-forte-eventual]] situa API Composition como uma das três formas de manter **consistência forte** entre write e read model em [[wiki/concepts/cqrs]]: o query service abre mão de base de dados própria e passa a ter só cache — ao receber uma consulta, verifica o cache e, se ausente, faz fan-out para os serviços downstream que têm a informação, compõe a resposta e povoa o cache. A fonte reforça a equivalência já registrada acima com BFF ("é bem parecido com o que faria um BFF"), chamando-a de alternativa a manter uma base de leitura própria sincronizada via réplicas/eventos.

## Key Sources

- [[wiki/sources/api-gateway-padrao-essencial-arquiteturas-distribuidas]]
- [[wiki/sources/cqrs-volume-modelo-consistencia-forte-eventual]] — API Composition como opção de consistência forte no CQRS: query service sem base própria, só cache, populado via fan-out sob demanda
- [[wiki/sources/problema-n-mais-1-graphql-orm-solucoes]] — o endpoint "recebe lista de IDs já conhecida" é a mesma técnica de request collapsing, versão REST/manual do que DataLoader faz automaticamente
- [[wiki/sources/arquitetura-frontend-dash-fornecedores-vs-microfrontends-super-roupas]] — fan-out para 4 sistemas heterogêneos de fornecedor dentro de um BFF de leitura, como alternativa a unificar os produtos via microfrontends
- [[wiki/sources/o-que-faz-um-api-gateway-red-hat]] — o gateway quebra a requisição em várias, roteia, monta a resposta e registra tudo
