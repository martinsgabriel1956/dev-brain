---
type: concept
title: "Interface Segregation Principle (ISP)"
aliases: ["ISP", "interface segregation", "segregação de interface"]
date_created: 2026-08-06
date_updated: 2026-12-10
source_count: 6
tags: [solid, oop, architecture]
skill: tech-mentor-backend
status: stub
---

## Definição

Clientes não devem ser forçados a depender de métodos que não usam. Uma interface "gorda" com métodos que só fazem sentido para alguns implementadores deve ser quebrada em interfaces menores e mais específicas.

## Exemplo

Duas interfaces de robô, uma delas sem antena, forçadas a compartilhar um contrato único (`girar()`, `rotacionarBraços()`, `mexerAntena()`). O robô sem antena acaba com uma implementação vazia ou que lança exceção. A correção é segregar em interfaces menores — `Girável`, `RotacionávelDeBraços`, `ComAntena` — e cada robô implementa só o que faz sentido para ele.

## Relação com os outros princípios SOLID

Leitura comum: ISP é [[wiki/concepts/single-responsibility-principle|SRP]] + [[wiki/concepts/open-closed-principle|OCP]] + [[wiki/concepts/liskov-substitution-principle|LSP]] aplicados especificamente ao nível de interface, em vez de classe.

## Implicação Arquitetural [skill: tech-mentor-backend]

Em nível de sistema (não só de classe), ISP aparece como o motivo para APIs retornarem só o que o cliente precisa — BFF, GraphQL com resolução seletiva de campos — em vez de um contrato único de 40 campos quando um consumidor específico usa 5. Uma "god interface" em nível de API tem o mesmo efeito que em nível de classe: força todo consumidor a lidar com um contrato maior do que precisa.

## Definição Formal (Fonte Primária)

Via [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]]: "clientes não deveriam ser forçados a depender de métodos que não usam" — o princípio divide um conjunto grande de ações em subconjuntos menores, para que cada classe implemente só o que de fato usa.

## Cliente HTTP "Gordo": get/post/put/delete numa Interface Só

[[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] dá um exemplo de ISP aplicado a um cliente HTTP: é comum criar uma única interface `HttpClient` com `get`, `post`, `put`, `delete`, já que é tudo que um cliente HTTP pode fazer. Mas se `RemoteAuthentication` só precisa de `post`, essa interface gorda obriga (1) qualquer implementação concreta a implementar os quatro métodos mesmo quando só um é usado, e (2) qualquer implementação de teste (fake/stub) a fazer o mesmo, mesmo quando o teste só precisa validar o `post`. A correção é segregar por operação — `HttpPostClient` só com `post` — e cada caso de uso depende só do subconjunto que de fato usa. Citado na fonte como exemplo a ser aprofundado quando o cliente Axios for implementado em código, mais adiante no mesmo curso.

## Nuance: poucos métodos gerais (Ousterhout, cap. 6)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] recomenda o caminho que parece inverso: trocar vários métodos específicos (`backspace`, `delete`, `deleteSelection`) por poucos gerais (`insert`, `delete` de intervalo). Leitura da wiki: não é o mesmo eixo. O ISP trata de clientes forçados a depender de métodos que não usam; o cap. 6 trata de métodos amarrados a um único uso. A classe de texto especializada viola os dois, porque a UI depende de uma coleção de métodos rasos. Nenhuma fonte da wiki compara os dois princípios. Ver [[wiki/concepts/modulo-de-proposito-geral]].

## Interface gorda e módulos que usam partes (aula 11 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: vários módulos dependendo de uma interface gorda, cada um usando uma parte, é o caso a evitar. O ideal são interfaces com poucos métodos, uma por grupo de uso, e uma nova quando um módulo novo precisa de outra coisa.

## OPS, U1Ops e o pragmatismo (aula 15 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: `User1` usa só `op1` mas depende de `OPS` inteira; mudar `op2` força recompilar e reimplantar `User1`. A solução são interfaces `U1Ops`, `U2Ops`, `U3Ops`, e uma única classe `OPS` pode implementar as três. Opinião do professor: em repositórios de três ou quatro operações, não vale criar uma interface por caso de uso; segregar compensa quando o sistema cresce e as interfaces incham. Na arquitetura, o princípio vira "não dependa de coisas com bagagem que você não precisa": em `System S → Framework F → Database D`, features de D que S não usa ainda podem forçar redeploys e causar falhas em F e S.

## Key Sources

- [[wiki/sources/principios-solid-ilustrados]]
- [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]]
- [[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] — `HttpClient` (get/post/put/delete) segregado em `HttpPostClient`, evitando implementações/mocks de métodos não usados
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — poucos métodos gerais em vez de muitos específicos; eixo diferente do ISP
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11: ISP como interfaces enxutas por grupo de uso
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: OPS/U1Ops, pragmatismo com repositórios, S → F → D
