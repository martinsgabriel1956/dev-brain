---
type: source
title: "Liskov Substitution Principle (curso de Otávio Lemos, aula 14)"
aliases: ["Aula 14 - Liskov Substitution Principle (LSP)", "LSP segundo Uncle Bob", "quadrado e retângulo", "agregador de táxis", "purplecab"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 0
tags: [clean-architecture, solid, liskov, heranca, subtipo, rest, interface, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-10
---

# Liskov Substitution Principle (curso de Otávio Lemos, aula 14)

## TL;DR

Aula 14 do curso de [[wiki/entities/otavio-lemos]]. Segue o cap. 9 de *Clean Architecture* ([[wiki/entities/uncle-bob]]) e detalha o [[wiki/concepts/liskov-substitution-principle|LSP]], a partir da definição de subtipo de [[wiki/entities/barbara-liskov]] (1988). S é subtipo de T se trocar objetos de T por objetos de S não muda o comportamento de nenhum programa escrito em termos de T. Os dois primeiros exemplos são de herança. `Billing` depende da interface `License` (`calcFee`), e `PersonalLicense` e `BusinessLicense` são substituíveis: o LSP é respeitado. `Square` herdando de `Rectangle` viola o LSP, porque altura e largura do retângulo variam de forma independente e as do quadrado não; o `assert(r.area() == 10)` falha. Depois o princípio sai da herança e vale para qualquer interface, inclusive REST. Num agregador de táxis, a empresa Acme usa `dest` em vez de `destination` na URI. Isso obriga o sistema a ter um `if` especial ou um módulo de configuração. Violar o LSP na arquitetura "cria todo tipo de problema".

Slides da aula, em `raw/attachments/`: `arquitetura-limpa-aula-14-lsp-definicao-liskov-1988.png` (a definição de Liskov, em inglês), `...-lsp-billing-license.png` (Billing → License ← PersonalLicense, BusinessLicense), `...-lsp-quadrado-retangulo.png` (User → Rectangle ← Square), `...-lsp-assert-area.png` (`setW(5)`, `setH(2)`, `assert(r.area() == 10)`), `...-lsp-uri-purplecab.png` (`purplecab.com/driver/Bob/pickupAddress/24 Maple St./pickupTime/153/destination/ORD`).

## Key Claims

**Claim:** Liskov, 1988: "o que se quer aqui é algo como a seguinte propriedade de substituição: se para cada objeto o1 do tipo S existe um objeto o2 do tipo T tal que, para todos os programas P definidos em termos de T, o comportamento de P não muda quando o1 é substituído por o2, então S é subtipo de T". Ou seja: qualquer objeto de T tem que poder ser trocado por um de S. Se não puder, S não é subtipo de T. É o mesmo ano em que Meyer definiu o OCP.
**Evidence:** Fala da aula e primeiro slide, que traz a citação do livro.
**Confidence:** alta. A legenda estragou os símbolos (o1, o2, T); o slide confirma.

**Claim:** Na literatura, o LSP costuma ser explicado com herança. `Billing` chama `calcFee()` da interface `License` e não liga se a licença é `PersonalLicense` ou `BusinessLicense`, com seu campo `users`. Os dois tipos são substituíveis pelo tipo pai, então o modelo segue o LSP. O exemplo vem do site de videoaulas de Martin (Clean Coders), com licença pessoal e de empresa a preços diferentes.
**Evidence:** Fala da aula e segundo slide.
**Confidence:** alta.

**Claim:** `Square` herdando de `Rectangle` é o exemplo mais usado de violação. Na matemática, um quadrado é um retângulo; em OO, não. A altura e a largura do retângulo podem mudar independentemente (`setH`, `setW`), as do quadrado não. Se `User` recebe um `Square`, `setH` também muda W, e `assert(r.area() == 10)` falha depois de `setW(5)` e `setH(2)`. O quadrado não é subtipo apropriado de retângulo.
**Evidence:** Fala da aula e terceiro e quarto slides.
**Confidence:** alta.

**Claim:** O princípio evoluiu. Começou como guia para hierarquias de herança e hoje vale para qualquer interface: uma interface Java com várias implementações, classes Ruby com as mesmas assinaturas, serviços que respondem à mesma interface REST. Vale porque há usuários que dependem de uma interface bem definida e da substituibilidade das implementações.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** No agregador de táxis, o cliente pede um táxi sem se importar com a empresa, e o sistema despacha por um serviço RESTful. A URI de cada motorista fica no banco (`purplecab.com/driver/Bob`), e o sistema concatena `pickupAddress`, `pickupTime` e `destination`. Todas as empresas têm de tratar esses campos de forma idêntica, como uma interface.
**Evidence:** Fala da aula e quinto slide.
**Confidence:** alta.

**Claim:** A Acme, a maior empresa da área, contratou programadores que não leram a especificação e abreviaram `destination` para `dest`. O jeito mais fácil seria um `if`: quando a URI começa com `acme.com`, usar `dest`. Nenhum arquiteto que se preze deixaria isso no código. Abre espaço para erros misteriosos e problemas de segurança, e se multiplica se a Acme se fundir com outra empresa. O melhor seria um módulo que cria o comando de despacho a partir de um banco de configuração. Mesmo assim, o arquiteto teve de pôr um mecanismo complexo porque as interfaces não eram substituíveis.
**Evidence:** Fala da aula. Os trechos sobre a fusão e a tabela de configuração vieram estragados (ver log).
**Confidence:** alta para a ideia; média para os detalhes da fusão.

## Precisões e tensões com a wiki

1. **Subtipo comportamental, não taxonômico.** A página [[wiki/concepts/liskov-substitution-principle]] cita uma definição centrada em compatibilidade de tipo de retorno (Coffee, Cappuccino, Water). A definição de Liskov é sobre o comportamento de todo programa escrito em termos de T, e o quadrado mostra a diferença: os tipos batem, o comportamento não. "É um" na matemática não basta ([[wiki/concepts/heranca-vs-composicao]]).
2. **O `if acme` é caso especial que vaza.** Ousterhout manda eliminar casos especiais ([[wiki/concepts/eliminar-casos-especiais]]). Aqui o caso especial nasce de uma implementação que quebrou o contrato, e a saída de Martin é isolá-lo num módulo dirigido por configuração, e não espalhar `if`s.
3. **Contrato REST é interface.** [[wiki/concepts/api-rest]] trata REST como estilo de API; a aula trata a forma da URI como contrato que todas as implementações devem cumprir, que é o LSP fora da OO. Liga com [[wiki/concepts/design-by-contract]].
4. **A defesa do quadrado ficou fora.** `[external]` No livro, a única defesa de `User` seria testar se o retângulo é um quadrado, o que torna o comportamento de `User` dependente dos subtipos. A aula para no `assert`.

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 9
- [[wiki/entities/barbara-liskov]]: autora da definição de subtipo (criado neste ingest)
- [[wiki/entities/bertrand-meyer]]: o OCP, do mesmo ano

## Concepts

- [[wiki/concepts/liskov-substitution-principle]]: o princípio
- [[wiki/concepts/heranca-vs-composicao]]: o quadrado que "é um" retângulo
- [[wiki/concepts/design-by-contract]]: substituibilidade por contrato
- [[wiki/concepts/api-rest]], [[wiki/concepts/uri]]: a interface REST como contrato
- [[wiki/concepts/eliminar-casos-especiais]]: o `if acme`
- [[wiki/concepts/polimorfismo]]: `Billing` e `calcFee`
- [[wiki/concepts/solid]]: o L

## Open Questions

- Trechos ilegíveis na legenda: "que curiosamente divertido definiu o open closed principle"; "em se política de alguns exemplos"; "esse é um modelo não falasse classe"; "Aí mano, que eu volto"; "Aviamentos"; "Mas se desse mês"; "um outro existente ... no caso corpo também, é umas". Ver log.

## Raw quotes

- "a gente pode dizer realmente que um quadrado é um retângulo, mas em termos de programação orientada a objetos isso aqui não vale"
- "nenhum arquiteto de software que se preze faria isso e deixaria esse tipo de código dentro do nosso sistema"
- "quando você viola o princípio da substituição de Liskov [a] nível [de] arquitetura, se cria todo tipo de problema"
