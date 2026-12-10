---
type: concept
title: "Adapter Pattern"
aliases: ["padrão adapter", "design pattern adapter", "adaptador"]
date_created: 2026-05-01
date_updated: 2026-12-10
source_count: 15
tags: [design-patterns, structural, adapter, oop, integracao]
skill: tech-mentor-backend
status: stable
---

# Adapter Pattern

Padrão [[structural-patterns|estrutural]] que **converte a interface de uma classe em outra interface** esperada pelo cliente. Permite que classes com interfaces incompatíveis trabalhem juntas sem modificar nenhuma das duas.

## Como funciona

```typescript
// API de terceiro retorna Celsius/km — app espera Fahrenheit/mph
interface WeatherApp {
  getTempF(): number;
  getSpeedMph(): number;
}

class WeatherAdapter implements WeatherApp {
  constructor(private weatherApi: ThirdPartyWeatherApi) {}

  getTempF() {
    return (this.weatherApi.getTempC() * 9/5) + 32;
  }

  getSpeedMph() {
    return this.weatherApi.getSpeedKmh() * 0.621371;
  }
}

const weather = new WeatherAdapter(new ThirdPartyWeatherApi());
console.log(weather.getTempF()); // conversão isolada no adapter
```

## Quando usar

- Integração com APIs ou libs de terceiros com interface incompatível
- Quando não pode modificar a lib externa
- Clean Architecture: adaptar serviços externos à interface do domínio

## Trade-offs

| ✅ | ❌ |
|---|---|
| Lógica de conversão isolada em um lugar | Tedioso para APIs muito grandes |
| Não modifica nenhum dos dois lados | Mais uma camada de indireção |
| Testável isoladamente | |

## Diferença do Proxy

O Adapter **muda a interface**. O [[proxy-pattern]] **mantém a mesma interface** — apenas intercepta e adiciona comportamento (cache, log, auth).

## Diferença do Mapper

O Adapter adapta **comportamento** — expõe métodos de uma interface incompatível através da interface esperada. O [[wiki/concepts/mapper-pattern]] converte a **forma dos dados** — pega uma entidade de domínio e devolve um objeto plano no shape que outra camada espera (ex: `PrismaNotificationMapper.toPrisma()`), sem interceptar chamadas de método nem satisfazer um contrato de interface.

## Exemplo: troca de biblioteca sem tocar na regra de negócio

Caso didático (geração de relatório em PDF): uma classe de negócio (`SalesReportGenerator`) que dá `new` direto numa lib externa (DomPDF) e chama seus métodos específicos (`loadHtml`, `setPaper`, `render`) está violando [[single-responsibility]] — muda por dois motivos (regra de negócio *e* API da lib) — e fica impossível de testar unitariamente sem gerar o PDF de verdade. Extraindo uma interface própria do domínio (`PdfAdapter.generate(fileName, content)`) e um adaptador concreto (`DomPdfAdapter`) injetado via construtor, a troca por outra lib com API totalmente diferente (TCPDF: `writeHTML`, `setFont`) exige só um novo adaptador (`TcpdfAdapter implements PdfAdapter`) — zero alteração na classe de negócio. Regra prática: sempre que uma classe de alto nível instancia diretamente uma classe concreta de baixo nível/externa, é sinal para aplicar o Adapter.

## Definição Canônica do GOF (Fonte Primária)

O catálogo xUnitPatterns.com (Meszaros) também registra, isolada em [[wiki/sources/adapter-xunitpatterns|External Patterns]], a citação direta da definição original do GOF: "Convert the interface of a class into another interface clients expect. Adapters lets classes work together that couldn't otherwise because of incompatible interfaces." — o mesmo texto canônico que fundamenta a aplicação ao [[wiki/entities/fit|Fit]] descrita abaixo, agora com fonte primária própria em inglês, sem a mediação da aplicação específica ao framework.

## Adapter como Fixture: o Termo "Fixture" no Framework Fit

O catálogo xUnitPatterns.com (Meszaros) registra um uso nomeado do Adapter fora do contexto de troca de biblioteca: no framework **[[wiki/entities/fit|Fit]]**, "fixture" é o nome dado ao Adapter que interpreta uma tabela de dados do Fit e invoca métodos no [[wiki/sources/sut-xunitpatterns|SUT]] — implementando, com isso, um **[[wiki/concepts/data-driven-test|Data-Driven Test]]**. É a mesma estrutura de sempre (uma interface própria isolando o cliente de uma forma externa incompatível), mas aqui o "cliente" incompatível não é uma lib de terceiros, é uma **representação tabular de dados**, e o Adapter dobra como **Interpreter** [GOF] no sentido de "dados dirigindo o teste".

## Anti-Corruption Layer: Adapter como Mecanismo de Isolamento de Sistema Legado

Quando o Adapter é usado especificamente para proteger o modelo de domínio de um sistema legado ou externo problemático — não só para trocar uma lib — o padrão ganha um nome próprio no DDD estratégico: [[wiki/concepts/anti-corruption-layer]]. A motivação é a mesma (dependência forte entre alto e baixo nível), mas o contexto muda de "troca de biblioteca" para "coexistência com um sistema legado durante uma migração incremental" (ver [[wiki/concepts/strangler-fig-pattern]]).

## Inversão de Dependência nas Fronteiras da Clean Architecture

As interfaces `Input Boundary`, `Output Boundary` e `Data Access` descritas em [[wiki/concepts/clean-architecture]] são o mesmo mecanismo estrutural do Adapter — uma interface própria do domínio que isola o código de alto nível de uma dependência concreta — aplicado nas fronteiras entre Controller/Use Case, Use Case/Presenter e Use Case/persistência. Ver [[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]], que chama essas interfaces de "protocolo".

## Adapters no lado dos microsserviços da ACL

[[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]]: Adapters absorvem versão intermediária vs. definitiva, parametrização, 1..N serviços e coreografia/orquestração, sem tocar o legado. Ver [[wiki/questions/acl-facade-vs-adapter-criterio-por-lado-ou-por-chamadas]].

## Exemplo de pagamento: `charge` sobre `PayPal.pay`

[[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] usa um app que espera `charge(amount)` diante de um PayPal que expõe `pay(amount, currency)`. O `PayPalAdapter` implementa `charge` e chama `pay` passando USD. Trocar de provedor passa a mexer só no adaptador. A moeda fixa é simplificação didática: um adaptador real precisa recebê-la, ou perde informação na tradução (inferência). Junto com a escolha de provedor, vira [[wiki/concepts/strategy-com-adapter]].

## Wrapper que traduz interfaces (Ousterhout, cap. 7)

[[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] (7.3) aceita o wrapper num caso: uma classe externa cuja interface não pode mudar precisa obedecer a outra interface na aplicação. É o Adapter, embora o livro não use o nome (leitura da wiki). O autor considera o caso raro e diz que "geralmente há uma alternativa melhor". Não é método de repasse porque a tradução é a função que o wrapper agrega ([[wiki/concepts/metodo-de-repasse]]).

## Adapter de repositório e de criptografia (aula 16 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]], cada implementação concreta (repositório MongoDB, criptografia) é um adapter que implementa uma interface do caso de uso; trocar a tecnologia é escrever outro adapter.

## Key Sources

- [[wiki/sources/design-pattern-proxy]]
- [[wiki/sources/sete-padroes-de-design-de-software]]
- [[wiki/sources/design-pattern-facade]] — distinção Facade vs Adapter formalizada
- [[wiki/sources/mappers-conversao-entre-camadas]] — distinção Adapter vs Mapper
- [[wiki/sources/design-pattern-adapter]] — caso DomPDF/TCPDF: extração de interface + adaptador concreto elimina acoplamento a lib externa e viabiliza testabilidade
- [[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]] — Input/Output Boundary e Data Access interface como aplicação do mesmo princípio nas fronteiras da Clean Architecture
- [[wiki/sources/seis-design-patterns-mais-usados-na-pratica]] — analogia do adaptador de tomada de viagem; exemplo de tradução de campos de API externa (`first_name`/`last_name` → `nome`/`sobrenome`) e de troca de biblioteca HTTP (Axios → `fetch`) sem alterar o resto do código; ORMs (Prisma, TypeORM) e drivers de banco como adapters
- [[wiki/sources/anti-corruption-layer-facade-adapter-sistema-legado]] — Adapter como mecanismo estrutural do Anti-Corruption Layer, isolando dependência forte entre sistema novo e legado
- [[wiki/sources/test-fixture-fit-xunitpatterns]] — verbete de glossário do xUnitPatterns.com: no framework Fit, "fixture" é o nome dado ao Adapter que interpreta uma tabela de dados e invoca o SUT, implementando um Data-Driven Test
- [[wiki/sources/adapter-xunitpatterns]] — verbete de External Patterns do xUnitPatterns.com: citação direta da definição canônica do Adapter do GOF, fonte primária isolada em inglês que fecha a lacuna deixada pela aplicação ao Fit
- [[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]] — Adapters no lado dos microsserviços da ACL

## Key sources (adição 2026-10-06)

- [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] — adapter do provedor de pagamento como "carinha do meio" que desacopla.
- [[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] — `charge` traduzido para `PayPal.pay`; SDK só no último momento possível; uso conjunto com Strategy
- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] — wrapper que traduz interface externa imutável como caso legítimo e raro (7.3)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: aula 16: adapters como implementações concretas do DIP
