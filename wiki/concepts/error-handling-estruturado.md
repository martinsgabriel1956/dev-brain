---
type: concept
title: "Error Handling Estruturado"
aliases: ["tratamento de erros", "error handler global", "classes de erro"]
date_created: 2026-04-25
date_updated: 2026-12-02
source_count: 6
tags: [error-handling, backend, http, portfolio, clean-code]
skill: tech-mentor-leadership
status: stable
---

# Error Handling Estruturado

Tratar erros de forma estruturada significa: erros específicos com HTTP codes corretos + handler global para erros inesperados.

## O padrão

### 1. Classes de erro para casos de negócio

```typescript
export class EmailAlreadyExistsError extends Error {
  constructor() {
    super("E-mail já cadastrado");
    this.name = "EmailAlreadyExistsError";
  }
}

export class UserNotFoundError extends Error {
  constructor(userId: string) {
    super("Usuário não encontrado");
    this.name = "UserNotFoundError";
  }
}
```

### 2. Tratativa na rota com HTTP code correto

```typescript
try {
  await createUser(data);
} catch (error) {
  if (error instanceof EmailAlreadyExistsError) {
    return reply.status(409).send({ error: error.message });
  }
  if (error instanceof UserNotFoundError) {
    return reply.status(404).send({ error: error.message });
  }
  throw error; // repassa para o handler global
}
```

### 3. Error handler global no servidor

```typescript
app.setErrorHandler((error, request, reply) => {
  // erro de validação (Zod, etc.)
  if (error.validation) {
    return reply.status(400).send({ error: "Dados inválidos", details: error.validation });
  }

  // erro inesperado
  if (process.env.NODE_ENV !== "production") {
    console.log({ error, stack: error.stack });
  } else {
    // envia para sistema de observabilidade (Sentry, Jaeger, etc.)
    observability.captureException(error);
  }

  return reply.status(500).send({ error: "Erro interno do servidor" });
});
```

## Por que importa

Retornar 500 para tudo (ou não tratar erros) é um sinal de descuido. HTTP codes corretos + mensagens de erro semânticas demonstram domínio do protocolo HTTP e cuidado com a experiência de quem consome a API.

## Relações

- [[portfolio-backend-junior]]
- [[wiki/concepts/observabilidade]] — handler global alimenta o sistema de observabilidade
- [[efeito-colateral]] — erros não tratados são efeitos colaterais silenciosos

## Na NLW #2, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]], `try/catch` envolve os `await` ("toda vez que eu entrar num await da vida [...] try catch faz muito sentido"), mas o `catch` só faz `console.log(error)`. O usuário fica com a página carregando sem resposta; faltou um `res.status(500)`.

## Na NLW #2, dia 2 (Diego Fernandes)

`try/catch` com rollback e 400 genérico no `POST /classes`; o `index` e as rotas de conexões ficam sem `catch`, o que no Express 4 pendura a requisição quando a promise rejeita. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]].

## Agregação de exceções (Ousterhout, cap. 10)

O handler global é a técnica que o cap. 10 de *A Philosophy of Software Design* chama de agregação ([[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]], 10.7; [[wiki/concepts/agregacao-de-excecoes]]). O livro acrescenta dois detalhes: a mensagem legível é montada onde o erro é lançado e viaja dentro da exceção, para que o tratador de topo não saiba nada dos erros específicos; e todas herdam de uma superclasse, para que novos erros entrem sem mudar o tratador. A tratativa por `instanceof` na rota, no passo 2 acima, é o que o livro desaconselha quando todos os ramos fazem essencialmente a mesma coisa.

## Antecipar erros como maturidade

Para iniciantes, [[wiki/entities/matheus-leandro-ferreira]] resume tratamento de erros em try-catch (Java), bibliotecas nativas e o hábito de perguntar o que pode dar errado em cada método. Para ele, antecipar erros é "sinal de maturidade como desenvolvedor".

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]], o básico no navegador ES5: `throw new Error('...')` e `try/catch` em volta do `JSON.parse` para não deixar o erro "parar a execução do código do usuário". O `catch` troca qualquer exceção pelo texto cru, sem olhar o tipo ([[wiki/concepts/try-catch-javascript]]).

## Key sources

- [[wiki/sources/diferenciais-portfolio-backend-junior]]
- [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]]: NLW #2, dia 5: catch só loga, requisição sem resposta
- [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]]: NLW #2, Diego, dia 2: try/catch só no create
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — 10.7: handler global como agregação de exceções; mensagem dentro da exceção, superclasse comum
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: try-catch e pensamento inverso para iniciantes
- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]: JavaScript Ninja, semana 28, vídeo 04: SyntaxError do JSON.parse, throw e try/catch
