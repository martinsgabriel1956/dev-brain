---
type: concept
title: "Error Boundary"
aliases: ["error boundaries", "boundary de erro React"]
date_created: 2026-04-22
date_updated: 2026-12-04
source_count: 4
tags: [react, error-handling, resiliência, error-boundary]
skill: tech-mentor-frontend
status: stable
---

# Error Boundary

Componente que **captura erros JavaScript na árvore de componentes filhos** e exibe uma UI de fallback em vez de quebrar a tela inteira.

## Implementação (via react-error-boundary)

```typescript
import { ErrorBoundary } from "react-error-boundary";

<ErrorBoundary
  FallbackComponent={({ error, resetErrorBoundary }) => (
    <div role="alert">
      <p>Algo deu errado: {error.message}</p>
      <button onClick={resetErrorBoundary}>Tentar novamente</button>
    </div>
  )}
  onError={(error, info) => captureException(error, { extra: info })}
  onReset={() => queryClient.resetQueries({ queryKey: ["orders"] })}
>
  <OrdersList />
</ErrorBoundary>
```

## O que captura vs não captura

| Captura ✅ | Não captura ❌ |
|---|---|
| Erros em render | Erros em event handlers |
| Erros em lifecycle methods | Código async fora do render |
| Erros em toda a árvore filha | Erros no próprio boundary |
| | Erros em SSR |

## Integração com TanStack Query

```typescript
import { QueryErrorResetBoundary } from "@tanstack/react-query";

<QueryErrorResetBoundary>
  {({ reset }) => (
    <ErrorBoundary onReset={reset} FallbackComponent={ErrorFallback}>
      <Suspense fallback={<Spinner />}>
        <OrdersList />
      </Suspense>
    </ErrorBoundary>
  )}
</QueryErrorResetBoundary>
```

## Key Sources

- [[wiki/sources/react-tudo-que-voce-precisa-saber]]
- [[wiki/sources/tanstack-query-tudo-que-voce-precisa-saber]]

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Primeira aparição na wiki da versão **de classe**, como o React 16 a introduziu ([[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]): state `{ hasError, errorMessage }`, `componentDidCatch(error, info)` faz `setState`, e o `render` devolve o fallback ou `this.props.children`. Cada `Person` do `map` fica dentro de `<ErrorBoundary key={person.id}>`.

```jsx
class ErrorBoundary extends Component {
  state = { hasError: false, errorMessage: '' }
  componentDidCatch = (error, info) => {
    this.setState({ hasError: true, errorMessage: error })  // ⚠ deveria ser error.message
  }
  render() {
    return this.state.hasError ? <h1>{this.state.errorMessage}</h1> : this.props.children
  }
}
```

- **Desenvolvimento × produção:** o overlay do CRA ainda cobre a tela em dev; o fallback só aparece de fato no build de produção.
- **Quando usar (Max):** só em código que pode falhar fora do seu controle; erro em código normal é bug a corrigir. O curso remove o boundary no módulo seguinte ([[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]).
- **Precisões:** guardar o objeto `Error` e renderizá-lo faz o próprio boundary lançar ("Objects are not valid as a React child"), e erro no próprio boundary não é capturado por ele `[external]`; desde o React 16.6 o fallback vem de `static getDerivedStateFromError`, ficando `componentDidCatch` para logar `[skill: tech-mentor-frontend]`. Max chama o boundary de HOC; é composição por [[wiki/concepts/children-react]], não [[wiki/concepts/higher-order-component]]. O erro em `onChange` da aula 02 não seria capturado ([[wiki/sources/react-the-complete-guide-modulo-06-02-entendendo-mensagens-de-erro]]).

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]
- [[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]
