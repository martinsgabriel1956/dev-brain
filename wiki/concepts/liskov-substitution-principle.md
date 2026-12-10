---
type: concept
title: "Liskov Substitution Principle (LSP)"
aliases: ["LSP", "liskov", "substituição de liskov"]
date_created: 2026-05-01
date_updated: 2026-12-10
source_count: 6
tags: [solid, oop, architecture]
skill: tech-mentor-backend
status: stub
---

## Definição

Objetos de uma subclasse (ou implementação de interface) devem poder substituir objetos da classe base sem quebrar o comportamento esperado.

## Relação com Proxy

O [[proxy-pattern]] depende do LSP: tanto o proxy quanto a classe real implementam a mesma interface. O código cliente (Controller) pode receber qualquer um dos dois sem saber a diferença — e o comportamento esperado é preservado.

## Exemplo — Ave, Pica-pau e Pinguim

Via [[wiki/sources/principios-solid-ilustrados]]: uma classe `Ave` implementa `bicar()` e `voar()`. A subclasse `PicaPau` herda ambos sem problema. Já `Pinguim` quebra o princípio — `voar()` lançaria exceção. Sinal prático: se toda subclasse nova exige lançar exceção ou "lutar" contra o que herdou, a abstração da classe base está no nível errado, e insistir nela tem efeito destrutivo na evolução do sistema. O princípio empurra a pensar no que a base deveria realmente fornecer em comum para todas as subclasses — o que por sua vez ajuda a respeitar [[wiki/concepts/open-closed-principle|OCP]] ao programar contra interfaces.

## Definição Formal (Fonte Primária) e Exemplo Coffee/Cappuccino/Water

Via [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]]: "se S é subtipo de T, objetos do tipo T podem ser substituídos por objetos do tipo S." A autora dá um exemplo textual mais preciso que a ilustração de café descrita de segunda mão em [[wiki/sources/principios-solid-ilustrados]]: se a classe pai retorna `Coffee`, uma subclasse pode retornar `Cappuccino` (subtipo compatível), mas não `Water` (tipo não relacionado) — o critério de substituição é sobre compatibilidade de tipo de retorno, não apenas "a subclasse consegue fazer algo parecido".

## Partes intercambiáveis por contrato (aula 11 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: o sistema é feito de partes intercambiáveis, projetadas por contrato ([[wiki/concepts/design-by-contract]]). Se dois objetos obedecem ao mesmo contrato, um tem que substituir o outro; se não, os módulos ferem o LSP. Base: a definição de subtipo de Barbara Liskov (MIT, 1988).

## Definição de Liskov, quadrado e táxis (aula 14 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]], a definição de [[wiki/entities/barbara-liskov]] (1988) é comportamental: S é subtipo de T se trocar objetos de T por S não muda o comportamento de nenhum programa escrito em termos de T. Isso é mais forte que a compatibilidade de tipo de retorno da seção anterior. `Billing` e `License` respeitam o princípio; `Square` herdando de `Rectangle` o viola (`setW(5)`, `setH(2)`, `assert(r.area() == 10)` falha). Fora da herança, o LSP vale para interfaces REST: no agregador de táxis, a Acme usa `dest` em vez de `destination`, e o sistema precisa de um `if` especial ou de um módulo de configuração. "Quando você viola o princípio da substituição de Liskov a nível de arquitetura, se cria todo tipo de problema."

## Key Sources

- [[wiki/sources/design-pattern-proxy]]
- [[wiki/sources/principios-solid-ilustrados]]
- [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]]
- [[wiki/sources/design-by-contract-video]] — LSP e DbC compartilham a mesma origem intelectual (Meyer); ver nota [external] em [[wiki/concepts/design-by-contract]]
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11: LSP como substituição entre quem cumpre o mesmo contrato
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]: aula 14: definição de Liskov, quadrado/retângulo, LSP em interface REST
