---
type: concept
title: "Singleton Pattern"
aliases: ["singleton"]
date_created: 2026-05-05
date_updated: 2026-12-17
source_count: 12
tags: [design-patterns, creational, singleton, gof]
skill: tech-mentor-backend
status: stable
---

# Singleton Pattern

Padrão [[creational-patterns|criacional]] que garante que uma classe tenha **apenas uma instância** e fornece um ponto de acesso global a ela.

## Como funciona

```typescript
class Logger {
  private static instance: Logger;

  private constructor() {}

  static getInstance(): Logger {
    if (!Logger.instance) {
      Logger.instance = new Logger();
    }
    return Logger.instance;
  }

  log(message: string) { console.log({ message }); }
}

const logger1 = Logger.getInstance();
const logger2 = Logger.getInstance();
// logger1 === logger2 — mesma instância
```

## Quando usar

- Pool de conexões com banco de dados — em Node.js, o cache de módulo (`require`/`import`) já entrega esse comportamento "de graça": instanciar a pool fora do handler de rota, no nível do módulo, garante uma única instância reutilizada por todos os requests. Ver [[wiki/concepts/connection-pooling]] e [[wiki/sources/connection-pooling-pool-vs-polling-serverless]]
- Logger centralizado
- Cache compartilhado em processo único
- Conexão com [[wiki/concepts/redis]] em Pub/Sub — sem Singleton, cada requisição SSE/WebSocket que chega abriria sua própria conexão Redis, derrubando o Redis em escala. O Redis multiplexa uma única conexão entre muitos assinantes; ver [[wiki/concepts/server-sent-events]]
- Estado global no front end — uma store [[wiki/concepts/zustand|estilo Zustand]] é, na prática, um singleton de módulo: criada uma vez fora da árvore do React, importada e compartilhada por todos os componentes que a usam, sem precisar de `Provider`. Ver [[wiki/sources/recriando-zustand-javascript-puro-sem-provider]]

## Trade-offs

| ✅ | ❌ |
|---|---|
| Instância única garantida | Difícil de testar (mock complexo) |
| Acesso global | Multi-thread exige double-checked locking |
| | É uma variável global glorificada |

## Alerta

> "A Singleton is basically just a glorified global variable." — [[wiki/sources/sete-padroes-de-design-de-software]]

Use quando a unicidade é **genuinamente necessária**, não para ter estado global conveniente. Prefira injeção de dependência para passar instâncias compartilhadas.

## Cache de módulos no Node (JStack, aula 03)

[[wiki/sources/jstack-o-que-sao-modulos]] apresenta `require`/`module.exports`. Como o Node executa cada módulo uma vez e devolve o mesmo objeto nos `require` seguintes, `module.exports = new Database()` já é um singleton por processo, sem classe especial. Ver [[wiki/concepts/modulos-nodejs]].

## No JavaScript Ninja, semana 29 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern]] e [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]], `window.app = app()` executa a função uma vez e guarda o objeto num global. `[external]` Com a forma clássica do [[wiki/concepts/module-pattern|module pattern]] (IIFE), o módulo é por construção um singleton; a função `app` da aula, chamada de novo, criaria outro estado.

## Fora da lista de bons objetos (Yegor, 2014)

[[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] rejeita o singleton por outro motivo que não teste ou estado global: ele não representa nada que exista fora do programa, só serve para ligar outros objetos, e o nome descreve um papel. Ver [[wiki/concepts/objetos-elegantes|objetos elegantes]].

## Key Sources

- [[wiki/sources/sete-padroes-de-design-de-software]]
- [[wiki/sources/design-pattern-facade]] — Facade frequentemente convertida em Singleton
- [[wiki/sources/seis-design-patterns-mais-usados-na-pratica]] — analogia do elevador único do prédio; nota que frameworks atuais implementam Singleton via container de DI em vez de "na mão", evitando o acoplamento do `getInstance()` manual
- [[wiki/sources/server-sent-events-sse-tempo-real]] — conexão Redis compartilhada em arquitetura SSE/Pub-Sub
- [[wiki/sources/connection-pooling-pool-vs-polling-serverless]] — pool de conexões como singleton de módulo em Node.js
- [[wiki/sources/recriando-zustand-javascript-puro-sem-provider]] — store de estado global (estilo Zustand) como singleton de módulo no front end
- [[wiki/sources/jstack-o-que-sao-modulos]]: cache do require como singleton implícito
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — singleton como objeto que não representa nada real

## Key sources (adição 2026-10-05)

- [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]] — Estado estático vive com a aplicação toda e acopla quem o consome, dificultando teste ([[wiki/concepts/metodo-estatico-e-testabilidade]]).

## Key sources (adição 2026-10-06)

- [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] — em JS o módulo se comporta como singleton: variável de topo (`port = 3000`) vira global do sistema; mutável por requisição é problema ([[wiki/concepts/estado-global-em-servidor]]); constante é OK ([[wiki/concepts/estado-global-inofensivo]]).
- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: função app chamada uma vez (app().init())
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: window.app = app(): uma instância só
