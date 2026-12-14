---
type: concept
title: "Repository Pattern"
aliases: ["padrão repositório", "repository"]
date_created: 2026-05-01
date_updated: 2026-12-14
source_count: 12
tags: [design-patterns, data-access, repository, infrastructure]
skill: tech-mentor-backend
status: stub
---

## Definição

Camada de abstração entre a lógica de negócio e o acesso a dados. O repositório encapsula queries, retornando entidades de domínio — o restante do código não sabe se os dados vêm de banco, API ou outro storage.

## Data Mapper vs Active Record

- **Data Mapper:** entidades separadas dos repositórios (ex: Prisma, Doctrine) — padrão usado no exemplo do [[proxy-pattern]]
- **Active Record:** entidade conhece como persistir a si mesma (ex: Laravel Eloquent, Rails ActiveRecord)

Na prática de um repositório Data Mapper, a conversão campo-a-campo entre entidade de domínio e formato do ORM é isolada num [[wiki/concepts/mapper-pattern]] dedicado (ex: `PrismaNotificationMapper.toPrisma()`) — evita repetir a lógica de conversão em cada método do repositório.

## No Fluxo da Clean Architecture: Data Access Interface + Data Mapper

[[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]] descreve esse mesmo padrão dentro do fluxo de [[wiki/concepts/clean-architecture]]: o Use Case acessa dados através de uma **Data Access interface** (inversão de dependência — o Use Case não conhece o banco concreto), e um **Data Mapper** transfere os dados brutos do banco (estrutura de dados pura) para dentro das Entities (objetos com comportamento). Ver [[wiki/concepts/objeto-vs-estrutura-de-dados]] para por que essa transferência nunca é um "mapeamento" simétrico — os dois lados representam coisas fundamentalmente diferentes.

## Concorrência: Unit of Work como alternativa mais robusta

[[wiki/sources/arquitetura-limpa-na-pratica]] reconhece uma limitação comum de repositórios simples (uma interface por agregado, sem transações): conflitos de concorrência (ex: editar a mesma nota em dois dispositivos) não são tratados. Alternativas citadas: deixar operações do repositório ou do caso de uso atômicas, ou usar o padrão **[[wiki/concepts/unit-of-work]]** (Fowler, *PoEAA*) em conjunto com o Repository — mantém uma lista de objetos afetados por uma transação, coordenando escritas e resolvendo conflitos ao final da requisição.

[[wiki/sources/unit-of-work-padrao-de-design]] mostra esse par concretamente: SQLAlchemy combina os dois padrões na mesma ferramenta — as classes ORM implementam o Repository (abstração de acesso a dados), e o objeto `Session` implementa o Unit of Work (acumula operações e só escreve no banco em `commit`, com `rollback` desfazendo tudo se algo falhar no meio). Ver [[wiki/concepts/unit-of-work]] para o mecanismo completo.

## Erro Comum: Nomes CRUD Genéricos em Vez de Vocabulário de Domínio

[[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] cita como erro recorrente aplicar sufixo "Repository" a uma classe com métodos genéricos de CRUD ("inserir", "deletar", "atualizar") e considerar isso suficiente para "estar fazendo DDD". O propósito do padrão é abstrair a implementação com vocabulário do domínio: um repositório de carros de uma locadora deveria ser conceitualmente uma "garagem", com "registrar" ou "estacionar" em vez de "inserir". Ver [[wiki/concepts/ddd]] para o mesmo ponto do lado do pilar Ubiquitous Language.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]], Diego cita "repository pattern, que a gente chama também de data mapper" e deixa para depois. Pelo catálogo de Fowler, o Repository fica sobre a camada de mapeamento, não é sinônimo dela.

## Uma interface de repositório por caso de uso? (aula 15 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]], o professor diz que, num repositório com três ou quatro operações, não cria uma interface por caso de uso, mesmo que cada caso use só parte delas. Segregar ([[wiki/concepts/interface-segregation-principle|ISP]]) vale quando o sistema cresce e o repositório incha.

## NoteRepository e UserRepository (aula 16 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]], o caso de uso `CreateNote` depende das interfaces `NoteRepository` e `UserRepository` (listar todos, `findByEmail`, adicionar), "uma coisa bem estável", em vez de MongoDB ou Postgres.

## Testar a query do repositório

André Casciotti sugere duas perguntas antes de testar repositório contra o banco: se a query muda toda hora, ela não está carregando regra de negócio? E, se só quer validar a geração, por que não extrair a montagem para uma classe que retorna a query como string e testar essa classe? Contraponto: [[wiki/concepts/testes-integracao-banco-real]]. [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]

## Key Sources

- [[wiki/sources/design-pattern-proxy]]
- [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] — erro comum de nomear métodos com vocabulário CRUD genérico em vez de vocabulário de domínio; exemplo da "garagem"
- [[wiki/sources/mappers-conversao-entre-camadas]]
- [[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]] — Data Access interface + Data Mapper no fluxo completo da Clean Architecture
- [[wiki/sources/arquitetura-limpa-na-pratica]] — exemplo de repositório MongoDB (schemaless), crítica a ORMs que anotam entidades de domínio, e Unit of Work como alternativa para concorrência
- [[wiki/sources/unit-of-work-padrao-de-design]] — SQLAlchemy como implementação real de Repository + Unit of Work combinados (ORM classes + Session)
- [[wiki/sources/unit-of-work-martin-fowler]] — fonte primária de Unit of Work: definição formal do padrão como alternativa a repositórios simples para coordenar escritas e concorrência
- [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]: citado como sinônimo de Data Mapper (impreciso)
- [[wiki/sources/frontpush-spa-metodos-tradicional-vs-spa-json-api-multiplos-clientes]]: FrontPUSH, React aula 04: ProdutoDAO em PHP (Data Access Object, "Database Access Object" na fala)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: quando segregar a interface do repositório
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: aula 16: repositórios como abstração estável sobre o banco volátil

## Key sources (adição 2026-12-14)

- [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]: repositório como infraestrutura de prioridade 3; extrair a geração da query
