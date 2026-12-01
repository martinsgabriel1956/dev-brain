---
type: concept
title: "Retry com Backoff Exponencial e Jitter"
aliases: ["retry backoff", "exponential backoff", "jitter retry", "retry pattern"]
date_created: 2026-04-22
date_updated: 2026-12-01
source_count: 8
tags: [resiliencia, retry, backoff, jitter, thundering-herd, network, idempotencia]
skill: tech-mentor-system-design
status: stable
---

# Retry com Backoff Exponencial e Jitter

Padrão de resiliência para falhas transitórias de rede. Retry ingênuo (imediato ou intervalo fixo) amplifica o problema via [[wiki/concepts/thundering-herd]]. Backoff exponencial + jitter distribui a carga no tempo.

## O Problema

```
Sem backoff: 1000 clientes retentam ao mesmo tempo →
spike coordenado → serviço não consegue se recuperar

Sem jitter: backoff exponencial mas todos esperam exatamente 200ms →
ainda é spike, apenas deslocado
```

## Fórmula

```
delay = min(baseDelay × 2^(attempt-1) + random(baseDelay), maxDelay)
```

## Implementação

```typescript
type RetryOptions = {
  maxRetries?: number;
  baseDelayMs?: number;
  maxDelayMs?: number;
  shouldRetry?: (error: unknown) => boolean;
};

async function retryWithBackoff<T>(
  fn: () => Promise<T>,
  options: RetryOptions = {}
): Promise<T> {
  const {
    maxRetries = 3,
    baseDelayMs = 100,
    maxDelayMs = 5_000,
    shouldRetry = isTransientError
  } = options;

  let lastError: unknown;

  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await fn();
    } catch (err) {
      lastError = err;
      if (!shouldRetry(err)) throw err;
      if (attempt === maxRetries) break;

      const exponential = baseDelayMs * Math.pow(2, attempt - 1);
      const jitter = Math.random() * baseDelayMs;
      const delay = Math.min(exponential + jitter, maxDelayMs);

      await new Promise(resolve => setTimeout(resolve, delay));
    }
  }

  throw lastError;
}

function isTransientError(err: unknown): boolean {
  if (!(err instanceof Error)) return false;
  if ("status" in err) {
    const status = (err as { status: number }).status;
    if (status >= 400 && status < 500) return false;
  }
  return true;
}
```

## O que Retentar

```
✅ 500, 502, 503, 504, ECONNRESET, ETIMEDOUT  — transitório
❌ 400, 401, 403, 404, 422                    — permanente, retry inútil
```

## Em Mensageria

```typescript
// BullMQ
queue.add("charge", orderData, {
  attempts: 3,
  backoff: { type: "exponential", delay: 1_000 }
});

// SQS com DLQ
const queueConfig = {
  VisibilityTimeout: 30,
  RedrivePolicy: { maxReceiveCount: 3, deadLetterTargetArn: dlqArn }
};
```

## Parâmetros Práticos

| Contexto | maxRetries | baseDelay | maxDelay |
|---|---|---|---|
| APIs internas | 3 | 100ms | 2s |
| APIs externas | 2 | 500ms | 5s |
| Jobs em fila | 5 | exponencial | DLQ |

## Pré-requisito: Idempotência

Retry só é seguro se a operação for idempotente. Ver [[wiki/concepts/idempotencia]].

Um timeout no cliente não diz *por que* a resposta não chegou — a operação pode ter falhado antes do servidor, estar em andamento, ou já ter sido concluída com a resposta perdida no caminho de volta. O cliente não consegue diferenciar esses três casos olhando só para o relógio, e é exatamente essa ambiguidade que torna o retry necessário e a idempotência obrigatória: o objetivo não é evitar o retry, é garantir que retentar não produza um efeito de negócio duplicado.

## Quando NÃO usar

- Operação não idempotente sem idempotency key
- Serviço downstream sabidamente em falha → usar [[wiki/concepts/circuit-breaker]] primeiro (ordem entre os dois: [[wiki/questions/ordem-retry-circuit-breaker]])
- Erro permanente (4xx de negócio)

## Cliente que Recebe 429

Rate limit altera o comportamento do cliente: ao receber [[wiki/concepts/http-429-too-many-requests]] ele precisa de backoff/retry (respeitando `Retry-After`) ou desistir.

## Da versão ingênua ao jitter

[[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] monta a evolução em passos: `while true` (chama sem parar) → `for attempt in range(3)` (limita, sem espera) → espera fixa de 1 s (pode agir como um DDoS contra o próprio sistema) → backoff exponencial de 1, 2 e 4 s → jitter (1,x e 2,x s, para as chamadas não coincidirem) → [[wiki/concepts/circuit-breaker]].

**Lacuna perigosa:** a fonte aplica retry a provedores de pagamento sem citar o pré-requisito de idempotência desta página nem separar erro transitório de permanente. `[skill: tech-mentor-backend]` Em `references/resilience-tail-latency.md`, a skill usa *full jitter*, `rand(0, min(cap, base * 2^n))`, e acrescenta o *retry budget*.

## Intervalo calculado em vez de configurado (Ousterhout, cap. 8)

[[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] (8.2) usa o intervalo de retentativa como exemplo de [[wiki/concepts/parametro-de-configuracao]] evitável: o protocolo mede o tempo de resposta das requisições bem-sucedidas e usa um múltiplo disso, que ainda se ajusta quando a rede muda. É o RTO do TCP, calculado a partir do RTT suavizado e da variação [external: RFC 6298, https://www.rfc-editor.org/rfc/rfc6298]. **Tensão com a tabela "Parâmetros Práticos" acima:** os atrasos fixos (100 ms, 500 ms) são o tipo de valor que o capítulo sugere calcular. Servem como padrão inicial, não como valor definitivo. `[skill: tech-mentor-backend]` `references/resilience-tail-latency.md` faz o mesmo no atraso do *hedge* (percentil medido continuamente) e nos limites de concorrência adaptativos.

## Retry como mascaramento (Ousterhout, cap. 10)

[[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] trata o reenvio como forma de [[wiki/concepts/mascaramento-de-excecoes]]: o TCP reenvia pacotes perdidos e a aplicação não vê a perda; o NFS reenvia indefinidamente e trava a aplicação até o servidor voltar, em vez de lançar erro (10.6). A 10.1 aponta o custo: reenviar um pacote que só estava atrasado gera duplicata, uma exceção secundária para o destino, que é o motivo de [[wiki/concepts/idempotencia]] ser pré-requisito aqui. O argumento a favor de repetir num lugar só (a camada NFS) e não em toda chamada de toda aplicação vale para bibliotecas de cliente HTTP.

## Key Sources

- [[wiki/sources/retry-backoff]]
- [[wiki/sources/idempotencia-pagamentos-retry-sistemas-distribuidos]] — por que o timeout sozinho não distingue falha, processamento em andamento e sucesso com resposta perdida; teste que corta a resposta depois do efeito e antes da confirmação
- [[wiki/sources/back-pressure-producer-consumer-filas-bounded-admission-control]] — retry agressivo entre produtor e fila pode adicionar ainda mais pressão a um sistema já sobrecarregado, agravando [[wiki/concepts/back-pressure]] em vez de mitigá-lo
- [[wiki/sources/rate-limit-arquitetura-onde-aplicar-estado-compartilhado-bernardo-lobato]] — cliente que recebe 429 precisa de backoff
- [[wiki/sources/rate-limit-estrategias-fixed-sliding-token-leaky-bernardo-lobato]] — clientes que paralelizam sincronização e recebem 429 precisam ajustar o processo; também no [[wiki/concepts/client-rate-limit]]
- [[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] — progressão do `while true` ao backoff com jitter, aplicada a provedores de pagamento e de IA; não menciona idempotência
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] — 8.2: intervalo de retentativa medido em vez de configurado; tensão com os atrasos fixos da tabela
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — 10.1 e 10.6: retry como mascaramento (TCP, NFS) e a duplicata como exceção secundária
