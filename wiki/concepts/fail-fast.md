---
type: concept
title: "Fail Fast"
aliases: ["rejeição rápida", "fast failure"]
date_created: 2026-04-22
date_updated: 2026-12-01
source_count: 3
tags: [resiliencia, fail-fast, system-design, latencia]
skill: tech-mentor-system-design
status: stub
---

# Fail Fast

Rejeitar requisições imediatamente quando o sistema está sob pressão — ao invés de enfileirar e falhar após timeout longo.

## Por que Importa

Esperar 30s para falhar é pior que falhar em 1s: o cliente já desistiu, o recurso ficou preso, e o timeout cascateou.

## Com Bulkhead

```typescript
async function execute<T>(fn: () => Promise<T>, timeoutMs = 1_000): Promise<T> {
  const acquired = await Promise.race([
    this.acquire().then(() => true),
    new Promise<boolean>(resolve => setTimeout(() => resolve(false), timeoutMs))
  ]);

  if (!acquired) {
    throw new Error("Bulkhead queue full — request rejected");
  }

  try {
    return await fn();
  } finally {
    this.release();
  }
}
```

Pool cheio → rejeita em 1s com erro explícito, não em 30s com timeout.

## Relação

[[wiki/concepts/bulkhead]] usa fail fast para evitar fila infinita. [[wiki/concepts/circuit-breaker]] usa fail fast quando o disjuntor está aberto.

## Abortar cedo em vez de tratar (Ousterhout, cap. 10)

O cap. 10 de *A Philosophy of Software Design* ([[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]], 10.8) dá outro sentido próximo: falhar na hora em que o erro aparece, num lugar só. `malloc` devolve `NULL`, e quem esquece de verificar desreferencia o ponteiro mais adiante, num *crash* que esconde a causa. O `ckalloc` verifica e aborta com mensagem no ponto da falha. Ver [[wiki/concepts/let-it-crash]].

## Key Sources

- [[wiki/sources/bulkhead]]
- [[wiki/sources/design-by-contract-video]] — pré-condição violada como ponto de falha cedo na fronteira ([[wiki/concepts/design-by-contract]])
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — 10.8: `ckalloc` aborta no ponto da falha em vez de deixar o `NULL` estourar adiante
