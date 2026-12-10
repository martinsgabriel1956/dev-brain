---
type: concept
title: "Hexagonal Architecture (Ports & Adapters)"
aliases: ["arquitetura hexagonal", "ports and adapters", "ports adapters", "hexagonal"]
date_created: 2026-05-04
date_updated: 2026-12-10
source_count: 12
tags: [arquitetura, hexagonal, ports-adapters, acoplamento, testabilidade]
skill: tech-mentor-backend
status: stable
---

# Hexagonal Architecture (Ports & Adapters)

Padrão arquitetural criado por Alistair Cockburn que isola o **domínio** de todas as dependências externas (banco, HTTP, e-mail, APIs) através de **Ports** (interfaces/contratos) e **Adapters** (implementações concretas).

A regra central: o domínio não conhece infraestrutura. Dependências sempre apontam para dentro.

## Componentes

### Port (Interface)
Define o contrato — o que um módulo pode fazer, sem dizer como.

```typescript
interface UserRepository {
  getAll(): Promise<User[]>;
  getUserById(id: string): Promise<User | null>;
  findByEmail(email: string): Promise<User | null>;
  create(data: CreateUserDTO): Promise<User>;
  delete(id: string): Promise<void>;
}
```

### Adapter (Implementação)
Implementa o contrato. Pode ser trocado sem quebrar o domínio.

Dentro de um adapter de persistência, a conversão campo-a-campo entre a entidade de domínio e o formato exigido pela tecnologia concreta (ex: Prisma) costuma ser isolada num [[wiki/concepts/mapper-pattern]] dedicado — mantém o adapter enxuto e concentra a lógica de conversão num único lugar, reaproveitável em todos os métodos do repositório.

```typescript
class InMemoryUserAdapter implements UserRepository {
  private users: Map<string, User> = new Map();
  // implementação em memória — para testes ou MVP
}

class PostgresUserAdapter implements UserRepository {
  // implementação com banco real — para produção
}

class ClerkUserAdapter implements UserRepository {
  // implementação com API externa — se migrar para Clerk
}
```

### Driving Ports (Primary)
O domínio é chamado de fora: HTTP, CLI, testes. Ex: controllers.

### Driven Ports (Secondary)
O domínio chama para fora: banco, e-mail, APIs externas. Ex: repositórios, gateways.

## Estrutura Típica

```
src/
├── domain/          — entidades, value objects, regras de domínio
├── repositories/    — ports (interfaces)
├── adapters/        — implementações concretas dos ports
├── services/        — casos de uso / regras de negócio
├── router/          — driving adapters (HTTP handlers)
└── index.ts         — composição root (instancia e injeta)
```

## Por Que Importa para IA

Arquitetura por camada (horizontal) obriga o agente a abrir 7–13 arquivos para uma única feature. Arquitetura hexagonal localiza cada feature em 2–3 arquivos com responsabilidade clara.

| Tarefa | Arquitetura horizontal | Hexagonal |
|---|---|---|
| "Altere criação de usuário" | domain + usecase + controller + validator + repository | `user.service.ts` + `user.adapter.ts` |
| "Troque o banco de users" | refatorar tudo | criar novo adapter + trocar uma linha |
| Contexto necessário | Alto | Baixo e localizado |

Ver [[wiki/concepts/codebase-legibilidade-ia]] para o princípio geral.

## Relação com Clean Architecture

São o mesmo princípio com terminologia diferente:

| Hexagonal | Clean Architecture |
|---|---|
| Port | Interface da camada Application |
| Adapter | Camada Frameworks/Infra |
| Driving Port | Controller |
| Driven Port | Repository, Gateway |
| Input Boundary | Driving Port (entrada) |
| Output Boundary | Driven Port (saída, ex: Presenter) |

O vocabulário de [[wiki/concepts/clean-architecture]] chama essas interfaces de "Input Boundary" e "Output Boundary" — mesmo mecanismo de inversão de dependência via polimorfismo, descrito em [[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]] como "protocolo" entre Controller/Use Case e entre Use Case/Presenter.

## "É Basicamente Clean Architecture com Outro Nome"

[[wiki/sources/arquitetura-limpa-por-que-e-tao-popular]] traz uma leitura simplificada e direta, coerente com a tabela de equivalência acima: na opinião do autor, Hexagonal e Clean Architecture são "muito parecidas", e a única diferença citada é de nomenclatura — Hexagonal fala em "domain" onde Clean Architecture fala em "entidades e use cases" — sem diferença prática relevante de implementação.

## In-Memory Adapters — Superpoder de Testabilidade

```typescript
// Teste ultrarrápido — sem banco, sem Docker, sem cleanup
const userRepo = new InMemoryUserAdapter();
const userService = new UserService(userRepo);

it("should throw when email already exists", async () => {
  await userService.create({ email: "a@b.com", name: "A" });
  await expect(userService.create({ email: "a@b.com", name: "B" }))
    .rejects.toThrow(UserAlreadyExistsError);
});
// executa em < 1ms
```

1000 testes com In-Memory Adapters rodam em < 1s. Sem flakiness de rede.

## Quando Vale

- Sistemas com lógica de negócio que vai mudar
- Times que precisam de testabilidade sem infra
- Partes do sistema que podem precisar ser substituídas (ex: migrar banco, trocar serviço externo)

## Quando É Over-engineering

- CRUDs simples sem lógica de negócio
- MVPs com uma pessoa e < 300 linhas

## Adapters Nem Sempre São Genéricos: Infraestrutura Contextual vs. Infraestrutura Pura

[[wiki/sources/tres-tipos-de-modulos-arquitetura-modular-valdemar-neto]] adiciona uma distinção de granularidade dentro do que essa página chama de "Adapter": adapters como controllers, resolvers GraphQL e repositórios têm **conhecimento específico do contexto de domínio** (ex.: `UserController` só faz sentido dentro do módulo `identity`) — por isso não são totalmente reusáveis entre módulos, mesmo sendo tecnicamente "infraestrutura". Já um adapter puramente técnico (setup de ORM, logger, config) é **infraestrutura pura**: genérico, movível entre módulos sem alteração — é esse segundo tipo que vira um módulo de infraestrutura compartilhado numa arquitetura modular. Ver [[wiki/concepts/tipos-de-modulos]] para a taxonomia completa.

## Primeira da lista de Martin (2012)

No post que apresenta a Clean Architecture, Hexagonal (Cockburn, adotada por Freeman e Pryce em *Growing Object Oriented Software*) é a primeira das cinco arquiteturas integradas, e a interface de saída do use case é chamada *Use Case Output Port*: vocabulário de portas, o que reforça a equivalência da tabela acima ([[wiki/sources/the-clean-architecture-uncle-bob]]).

## Key Sources

- [[wiki/sources/micro-kernel]] — Micro-Kernel Architecture: core system mínimo + plugins que estendem funcionalidade. Core define o contrato (interface/API) que plugins implementam. Registry gerencia plugins dinamicamente. Usado em:...
- [[wiki/sources/tres-tipos-de-modulos-arquitetura-modular-valdemar-neto]] — distinção entre adapters contextuais (não reusáveis) e infraestrutura pura (reusável entre módulos)
- [[wiki/sources/hexagonal-architecture]] — referência técnica aprofundada (Alistair Cockburn, driving/driven ports)
- [[wiki/sources/ports-and-adapters-codebase-para-ia]] — antes/depois com exemplo de blog + ângulo de IA
- [[wiki/sources/mappers-conversao-entre-camadas]] — mapper como peça dentro do adapter de persistência
- [[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]] — equivalência Input/Output Boundary ↔ Driving/Driven Port
- [[wiki/sources/clean-architecture-arquitetura-centrada-no-dominio]] — mesmo mecanismo (camada interna define interface, camada externa implementa) explicado via contraste com a arquitetura em 3 camadas
- [[wiki/sources/arquitetura-limpa-na-pratica]] — motivação original de Cockburn (regras de negócio "vazando" para UI e banco); caso real da Netflix trocando fonte de dados via troca de adapter em uma linha
- [[wiki/sources/monolito-modular-transicao-mvp-empresa-madura]] — Ports & Adapters como a forma de comunicação entre módulos de um [[wiki/concepts/monolito-modular]]; e como "interface já exposta" reduz a extração de um módulo para microsserviço a trocar o transporte (função → gRPC)
- [[wiki/sources/arquitetura-limpa-por-que-e-tao-popular]] — leitura direta de que Hexagonal e Clean Architecture diferem só na nomenclatura (domain vs. entidades/use cases)

## Key sources (adição 2026-10-06)

- [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] — idem; exemplo de interface de pagamento com adapter por provedor.
- [[wiki/sources/the-clean-architecture-uncle-bob]] — Hexagonal como primeira precursora citada; Output Port no vocabulário original
