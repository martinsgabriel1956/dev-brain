---
type: concept
title: "Objetos Elegantes (Elegant Objects)"
aliases: ["elegant objects", "EO", "sete virtudes do objeto", "OOP estrita", "objeto como representante"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 2
tags: [oop, elegant-objects, imutabilidade, interface, design]
skill: tech-mentor-backend
status: draft
---

# Objetos Elegantes (Elegant Objects)

Escola de OOP de [[wiki/entities/yegor-bugayenko]], com o nome da série de livros dele. Parte de uma ideia: o objeto é um **representante** autônomo de algo que existe fora do programa, não um saco de dados nem um agrupador de funções. Quase todas as proibições saem daí. É uma posição minoritária.

## As sete virtudes

De [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]]. A coluna da direita é avaliação da wiki.

| Virtude | Regra prática | Quanto se sustenta |
|---|---|---|
| 1. Existe na vida real | Pergunte que entidade está por trás do objeto | Boa pergunta, regra rígida demais: descarta controller, parser e factory |
| 2. Trabalha por contrato | Todo método público vem de uma interface | Facilita decorar; com uma só implementação, vira cerimônia ([[wiki/concepts/over-engineering]]) |
| 3. É único | Encapsule algo que distinga o objeto | Razoável; serviços sem estado ficam de fora |
| 4. É imutável | Sem setters; estado fixo, resposta pode variar | Forte ([[wiki/concepts/imutabilidade]]) |
| 5. Nada estático | Objeto no lugar de [[wiki/concepts/classe-utilitaria]] | Forte para estado e I/O, fraca para função pura ([[wiki/concepts/metodo-estatico-e-testabilidade]]) |
| 6. Nome não é cargo | `DataFile`, não `FileReader` | Útil como alerta ([[wiki/concepts/naming]]) |
| 7. Final ou abstrata | Estenda por decoração | Forte ([[wiki/concepts/classe-final-ou-abstrata]]) |

## Imutável não é constante

O ponto mais aproveitável da lista. Um objeto que guarda uma URL e a consulta a cada chamada é imutável: ele aponta sempre para o mesmo lugar, embora a resposta mude. A identidade está no que ele representa, não no valor devolvido. `[inferência]` Isso não o torna uma função pura: a chamada ainda faz I/O, e o teste ainda precisa trocá-la.

## O que a escola rejeita

Getters, setters, DTOs, anotações, [[wiki/concepts/classe-utilitaria|classes utilitárias]] e [[wiki/concepts/mixin-oop|mixins]] ([[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]]); reflexão, [[wiki/concepts/singleton-pattern|singleton]], [[wiki/concepts/factory-pattern|factory]], service locator e a maioria dos padrões do GoF ([[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]]). A ferramenta que sobra para quase tudo é o [[wiki/concepts/decorator-pattern]].

## Onde bate de frente com outras escolas

- **Ousterhout:** muitos objetos pequenos e decorados são módulos rasos, a [[wiki/concepts/classite]].
- **Uncle Bob:** estrutura de dados é legítima, só oposta ao objeto ([[wiki/concepts/objeto-vs-estrutura-de-dados]]); e "modelar o mundo real" é definição vaga de OO ([[wiki/concepts/programacao-orientada-a-objetos]]).
- **DDD:** a entidade muda de estado por métodos que protegem invariantes ([[wiki/concepts/encapsulamento]]); aqui ela não mudaria.

## Como usar sem aderir

`[inferência]` As virtudes funcionam melhor como perguntas de revisão do que como regras: este objeto precisa mudar depois de criado? Esta classe foi pensada para herança? Este helper estático esconde I/O? O nome diz o que a coisa é?

## Key Sources

- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — as sete virtudes e a ideia de objeto como representante
- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — mixins, DTOs e anotações como desmonte do objeto
