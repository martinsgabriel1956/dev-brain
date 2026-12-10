---
type: concept
title: "Arquitetura de plugins"
aliases: ["plugin architecture", "arquitetura de plug-ins", "plugar e desplugar", "detalhes como plugins"]
date_created: 2026-12-02
date_updated: 2026-12-10
source_count: 4
tags: [arquitetura-de-software, clean-architecture, polimorfismo, dependency-inversion, acoplamento, uncle-bob]
skill: tech-mentor-backend
status: stub
---

# Arquitetura de plugins

Organização em que o núcleo (as políticas de alto nível) define interfaces e os detalhes (dispositivos, UI, banco) as implementam, podendo ser trocados sem mexer no núcleo.

Exemplo de [[wiki/entities/uncle-bob]] (cap. 5 de *Clean Architecture*): o programa `copy` do UNIX lê com `getchar` e escreve com `putchar`, sem saber qual dispositivo está por trás. Trocar a entrada por reconhecimento de escrita à mão e a saída por sintetizador de voz não muda uma linha do `copy`: os drivers são plugins ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]; [[wiki/concepts/unix]]).

O mecanismo é o [[wiki/concepts/polimorfismo]] usado para a [[wiki/concepts/dependency-inversion-principle|inversão de dependência]]: o fluxo de controle vai do núcleo ao detalhe, mas a dependência de código-fonte vai do detalhe ao núcleo. Levado ao sistema inteiro, UI e banco viram plugins das regras de negócio, com desenvolvimento e deploy independentes. É a forma da [[wiki/concepts/clean-architecture]] e de [[wiki/concepts/ports-adapters]].

## Extensões de lógica na Uber

A [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]] usa uma variação de provider/plugin para que um time ponha regra no domínio de outro sem tocar no núcleo. Exemplo: o endpoint de "motorista fica online" define uma interface; segurança, compliance etc. registram extensões que devolvem um booleano, e o endpoint só agrega. Núcleo e extensões ficam isolados entre si, e observabilidade e feature flags se somam em volta ([[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]]).

## Banco e apresentação como plugins do Interactor (cap. 8)

No relatório financeiro de [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]], Database, Presenters e Views dependem do Interactor por meio de interfaces (`FinancialDataGateway`, `FinancialReportPresenter`); trocar ou acrescentar uma saída (impressa) não muda o caso de uso ([[wiki/concepts/hierarquia-de-protecao]]).

## Detalhes trocáveis no círculo externo

O post original promete trocar UI web por console, ou Oracle por Mongo, sem mudar regra de negócio; quando banco ou framework ficam obsoletos, a troca sai "com um mínimo de complicação" ([[wiki/sources/the-clean-architecture-uncle-bob]]).

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: `copy`, STDIN/STDOUT e a inversão que torna UI e banco plugins
- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — extensões de lógica (provider/plugin) entre domínios de microsserviços
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]: aula 13: Database, Presenters e Views como plugins do Interactor
- [[wiki/sources/the-clean-architecture-uncle-bob]] — UI, banco e framework como peças trocáveis
