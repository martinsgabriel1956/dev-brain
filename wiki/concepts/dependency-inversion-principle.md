---
type: concept
title: "Dependency Inversion Principle (DIP)"
aliases: ["DIP", "dependency inversion", "inversão de dependência"]
date_created: 2026-08-06
date_updated: 2026-12-10
source_count: 11
tags: [solid, oop, architecture, dependency-injection, expression-problem, recompilacao]
skill: tech-mentor-backend
status: stub
---

## Definição

Um módulo não deve depender diretamente de detalhes de implementação de outro módulo — deve existir uma abstração (interface) entre eles. Módulos de alto nível e módulos de baixo nível dependem ambos da abstração, não um do outro diretamente.

## Exemplo

Um robô com o braço fundido a uma faca de cortar pizza ("mãos de tesoura") não pode trocar de ferramenta — viola DIP. A versão correta dá ao robô um "soquete" (interface): qualquer ferramenta injetada que respeite esse soquete pode ser usada para cortar a pizza, sem o robô conhecer os detalhes da ferramenta.

## Relação com Open/Closed e Liskov Substitution

Segundo [[wiki/sources/principios-solid-ilustrados]], Robert C. Martin descreveu que o uso rigoroso conjunto de [[wiki/concepts/open-closed-principle|OCP]] e [[wiki/concepts/liskov-substitution-principle|LSP]] pode ser generalizado neste princípio à parte — DIP é o "efeito dominó" final dos outros quatro. Essa atribuição específica ao paper de 1996 ainda não foi cross-checada com a fonte primária (ver perguntas abertas na source).

Aplicação prática comum: injeção de dependência — a classe de alto nível recebe a implementação concreta (já atrás de uma interface) via construtor ou setter, em vez de instanciá-la diretamente.

## Implicação Arquitetural [skill: tech-mentor-backend]

Em Clean Architecture, é o que torna o domínio testável e substituível: o domínio define as interfaces (`IEmailService`, `IOrderRepository`), e a camada de infraestrutura as implementa — nunca o contrário. É o mesmo princípio que permite `PostgresOrderRepository` e `InMemoryOrderRepository` serem intercambiáveis em teste (ver também [[wiki/concepts/liskov-substitution-principle|LSP]], do qual essa intercambialidade depende).

## Interface de Fronteira ("Boundary") Definida pelo Consumidor, não pela Implementação

[[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] nomeia explicitamente o mecanismo mental por trás do DIP: normalmente, um componente que precisa de um validador simplesmente importaria a classe concreta de validação — e isso faria o componente depender diretamente da camada que implementa a validação. A inversão consiste em criar a interface (`Validation`) **dentro da própria camada que consome** (Presentation), não na camada que implementa; a implementação concreta é quem passa a apontar para essa interface. Essa interface criada no lado do consumidor é chamada, na fonte, de fronteira ("boundary") da camada — o mesmo mecanismo usado para desacoplar a camada Data da Infraestrutura via `HttpPostClient` (a interface de HTTP é definida na Data, não na Infraestrutura, mesmo sendo a Infraestrutura quem efetivamente faz a chamada HTTP).

## Definição Formal e Vocabulário (Fonte Primária)

Via [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]]: "módulos de alto nível não deveriam depender de módulos de baixo nível — ambos deveriam depender da abstração." A autora define quatro termos com mais precisão que a ilustração do "soquete" usada em [[wiki/sources/principios-solid-ilustrados]]:

- **Módulo de alto nível**: a classe que executa uma ação usando uma ferramenta.
- **Módulo de baixo nível**: a própria ferramenta.
- **Abstração**: a interface que conecta as duas classes.
- **Detalhes**: como a ferramenta funciona por dentro.

## Ângulo de Recompilação/Redeploy (Uncle Bob, Post Original)

Via [[wiki/sources/classes-vs-estruturas-de-dados-uncle-bob]]: uma forma diferente de chegar ao mesmo princípio, partindo da direção das **dependências de código-fonte** em vez de injeção de dependência. Comparando dois estilos de implementar operações sobre um conjunto de tipos (ver [[wiki/concepts/expression-problem]] e [[wiki/concepts/objeto-vs-estrutura-de-dados]]):

- Com um `switch` sobre união discriminada, o arquivo do switch depende de (importa) cada implementação concreta, e quem chama depende do arquivo do switch. Mudar qualquer implementação obriga recompilar/redeployar o switch e, em cascata, todo mundo que o chama.
- Com [[wiki/concepts/polimorfismo|polimorfismo]] sobre uma interface, tanto quem chama quanto cada implementação dependem só da interface — nunca uma implementação depende de quem chama. Mudar uma implementação só exige recompilar/redeployar aquele arquivo.

Martin nomeia o segundo padrão de Dependency Inversion: as dependências de arquivo-fonte da implementação apontam na direção **oposta** à direção da chamada. É o mesmo princípio da injeção de dependência (abstração entre módulo de alto e baixo nível), só que justificado aqui pelo custo de recompilação/redeploy em cascata, não pela testabilidade.

## O poder da OO (Martin, cap. 5)

Sem polimorfismo, a dependência de código-fonte segue o fluxo de controle: `main` → alto nível → médio → baixo, via `include`/`import`. Com uma interface entre dois módulos, o controle segue igual, mas no código-fonte os dois dependem da interface. Isso dá ao arquiteto controle total das dependências: regras de negócio não dependem de UI nem de banco, que viram [[wiki/concepts/arquitetura-de-plugins|plugins]] implantáveis à parte ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]).

## Tensão: declarar pelo tipo concreto (Ousterhout, cap. 18)

A 18.2 de [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] pede alinhar declaração e alocação: `private List<Message> x = new ArrayList<Message>()` engana quem vê só a declaração, porque `ArrayList` tem desempenho e segurança de threads próprios. Vai contra o hábito de declarar pela abstração que esta página e `[external]` *Effective Java* (Item 64) recomendam. Conciliação da wiki: o exemplo é um campo privado, onde ninguém de fora troca a implementação; nas fronteiras (parâmetros, retornos, interfaces públicas), a abstração continua valendo ([[wiki/concepts/codigo-obvio]]).

## No panorama do SOLID (aula 11 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: o módulo de política de alto nível não pode depender do módulo de detalhe; detalhes dependem de política, ou seja, de regras de negócio. É o mecanismo que a aula 9 mostrou como o poder da OO.

## Interfaces que viram as setas (aula 13 de Otávio Lemos)

No exemplo do relatório financeiro ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]), `FinancialDataGateway` fica no Interactor e é implementada pelo `FinancialDataMapper`, então a regra de negócio não depende do banco; `FinancialReportPresenter` faz o mesmo entre Controller e apresentação. O DIP é o meio, e o OCP no nível de arquitetura é o resultado ([[wiki/concepts/hierarquia-de-protecao]]).

## Estável vs. volátil e o módulo main (aula 16 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: levar o DIP ao pé da letra é impossível (`String` no Java, `Either` no TypeScript são concretos). O que se evita é o concreto **volátil**, como o banco de dados. No exemplo, o caso de uso `CreateNote` depende das interfaces `NoteRepository` e `UserRepository`, e os adapters MongoDB ficam na camada `external`; o mesmo para criptografia. As peças se juntam no módulo main, "um módulo sujo, que conhece tudo", que injeta as implementações na criação do caso de uso ([[wiki/concepts/composition-root]]).

## Cruzar fronteiras contra o fluxo de controle (post de 2012)

No post original da Clean Architecture ([[wiki/sources/the-clean-architecture-uncle-bob]]), o DIP é o que resolve a "aparente contradição" entre fluxo de controle (Controller → Use Case → Presenter) e dependências de código (todas apontando para o Use Case): o use case chama uma interface do círculo interno (*Use Case Output Port*) e o presenter a implementa. A mesma técnica cruza todas as fronteiras. Ver [[wiki/concepts/dependency-rule]].

## Key Sources

- [[wiki/sources/principios-solid-ilustrados]]
- [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]]
- [[wiki/sources/classes-vs-estruturas-de-dados-uncle-bob]] — mesmo princípio via ângulo de direção de dependência de código-fonte e recompilação em cascata
- [[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] — interface de fronteira (`Validation`, `HttpPostClient`) criada no lado do consumidor, não da implementação, num exemplo de tela Vue.js
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: polimorfismo inverte a dependência de código-fonte contra o fluxo de controle; UI e banco dependem das regras
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — 18.2: alinhar declaração e alocação em campo privado; tensão com declarar pela interface
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11: DIP no panorama do SOLID
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]: aula 13: DIP como meio do OCP no exemplo do relatório financeiro
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: ISP como interfaces pequenas do lado do cliente
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: aula 16: estável vs. volátil, CreateNote, main
- [[wiki/sources/the-clean-architecture-uncle-bob]] — DIP como mecanismo de cruzar fronteiras na Clean Architecture
