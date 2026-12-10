---
type: concept
title: "Race Condition"
aliases: ["condição de corrida", "race condition fetch React", "request fora de ordem"]
date_created: 2026-04-22
date_updated: 2026-12-10
source_count: 7
tags: [react, bug, fetch, async, useEffect, race-condition]
skill: tech-mentor-frontend
status: stable
---

# Race Condition

Bug onde **múltiplos requests assíncronos completam fora de ordem**, fazendo o componente exibir dados incorretos — resposta de um request antigo sobrescreve a de um request mais recente.

## O cenário clássico em React

```typescript
// ❌ Race condition — sem AbortController
useEffect(() => {
  fetchUser(userId).then(data => setUser(data));
}, [userId]);
```

Fluxo do bug:
1. `userId = 1` → request A dispara
2. `userId = 2` → request B dispara
3. Request B responde primeiro → `setUser(userB)` ✅
4. Request A responde depois → `setUser(userA)` ❌ — dados errados na tela

## Os três bugs do fetch em useEffect

```typescript
// ❌ Três bugs: race condition, memory leak, estado inconsistente
useEffect(() => {
  fetchUser(userId).then(setUser); // bug 1: race condition
                                   // bug 2: memory leak se componente desmonta
                                   // bug 3: sem loading, exibe dados do userId anterior
}, [userId]);
```

## Solução com AbortController

```typescript
// ✅ Race condition e memory leak resolvidos
useEffect(() => {
  const controller = new AbortController();

  fetchUser(userId, { signal: controller.signal })
    .then(setUser)
    .catch(err => {
      if (err.name !== "AbortError") setError(err);
    });

  return () => controller.abort(); // cancela request ao trocar userId ou desmontar
}, [userId]);
```

O cleanup do effect cancela o request anterior antes de disparar o novo.

## Solução real — não fazer fetch em useEffect

```typescript
// ✅✅ TanStack Query — race condition, cache, retry, loading, erro: tudo resolvido
const { data: user, isLoading, error } = useQuery({
  queryKey: ["user", userId],
  queryFn: () => fetchUser(userId)
});
```

TanStack Query e SWR existem porque **fetch correto em `useEffect` exige ~30 linhas** e ainda assim é fácil esquecer um caso. Essas bibliotecas resolvem race condition, cache, retry, loading e erro por padrão.

## Quando AbortController ainda é necessário

Em fetch fora de TanStack Query — como em Server Actions ou `fetch` manual em event handlers:

```typescript
function handleSearch(query: string) {
  const controller = new AbortController();
  fetch(`/api/search?q=${query}`, { signal: controller.signal })
    .then(r => r.json())
    .then(setResults);
  return () => controller.abort();
}
```

## Race Condition no Backend: TOCTOU

A race condition acima é específica de frontend (ordem de respostas de rede sobrescrevendo estado). A mesma família de bug existe no backend, sobre recursos compartilhados (saldo, estoque) — ver [[wiki/concepts/toctou]] para o caso de saque duplicado e a correção via transactions atômicas.

[[wiki/sources/race-condition-locking-pessimista-otimista-reservations-tier-s]] reforça a variante de backend com dois exemplos didáticos (cadeira de cinema dupla-vendida, estoque de e-commerce sobrescrito) e percorre três estratégias de correção em ordem de sofisticação de UX: [[wiki/concepts/pessimistic-locking]] (`SELECT FOR UPDATE`), [[wiki/concepts/optimistic-concurrency-control]] (coluna `version`) e [[wiki/concepts/reservation-pattern]] (reserva com TTL, separando o momento do conflito do momento do pagamento).

## A causa na leitura de Martin: variáveis mutáveis

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]], race condition é o caso em que uma parte do sistema altera uma variável que outra está usando. Sem variáveis mutáveis o problema some, daí a [[wiki/concepts/segregacao-de-mutabilidade]]. A aula diz que com imutabilidade dá para ter concorrência "sem problema". Isso vale para o código; os casos de rede e de banco desta página continuam valendo, porque ali o estado compartilhado está fora da linguagem.

## Ver também

- [[useEffect]] — onde race condition aparece
- [[tanstack-query]] — solução recomendada para fetch
- [[stale-closure]] — outro bug comum em useEffect
- [[wiki/concepts/toctou]] — variante backend/concorrência da mesma classe de bug

Caso de front-end em [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: trocar SC → PR rapidamente dispara duas buscas de cidades, e a última a responder ganha, não a última pedida. Resolve-se com cleanup no `useEffect` (ignorar resposta velha ou abortar).

Em [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]], o app repete o padrão: cada clique em item dispara `GET /points` sem cancelar a anterior.

## Key Sources

- [[wiki/sources/useeffect-problemas-e-solucoes]]
- [[wiki/sources/vulnerabilidades-comuns-seguranca-apps]]
- [[wiki/sources/race-condition-locking-pessimista-otimista-reservations-tier-s]] — variante backend com locking pessimista, OCC e reservations

## Key sources (adição 2026-10-06)

- [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] — outra origem, no backend: dois requests em paralelo alterando o mesmo [[wiki/concepts/estado-global-em-servidor]] (o artigo acima trata de race no front, com fetch fora de ordem).
- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: respostas fora de ordem no useEffect UF→cidades
- [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]]: buscas de pontos sem cancelamento
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]: aula 10: race condition como consequência de variáveis mutáveis
