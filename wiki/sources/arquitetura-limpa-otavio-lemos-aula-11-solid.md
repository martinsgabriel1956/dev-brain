---
type: source
title: "SOLID (curso de Otávio Lemos, aula 11)"
aliases: ["Aula 11 - SOLID", "princípios SOLID", "overview dos princípios SOLID", "SOLID segundo Uncle Bob"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 0
tags: [clean-architecture, solid, single-responsibility, open-closed, liskov, interface-segregation, dependency-inversion, lei-de-conway, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-11-solid.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-10
---

# SOLID (curso de Otávio Lemos, aula 11)

## TL;DR

Aula 11 do curso de [[wiki/entities/otavio-lemos]]. Abre a Parte III de *Clean Architecture* ([[wiki/entities/uncle-bob]], "Design Principles") com um panorama dos cinco princípios [[wiki/concepts/solid]]. As próximas aulas detalham cada um. A metáfora é a do livro: os [[wiki/concepts/paradigmas-de-programacao|paradigmas]] são os tijolos, e dá para fazer bagunça mesmo com tijolos bem feitos. O SOLID diz como agrupar dados e funções em "classes" e como ligar essas classes, em qualquer paradigma que agrupe dados e funções. São três objetivos: tolerar mudança, facilitar o entendimento e servir de base para componentes reaproveitáveis em vários sistemas. Isso tudo no nível médio, acima do código e abaixo dos componentes. Princípios de componente e de arquitetura vêm depois. Origem: discussões de Martin na USENET nos anos 80, estabilizadas nos anos 2000; por volta de 2004, Michael Feathers propôs o acrônimo. Os cinco, resumidos: [[wiki/concepts/single-responsibility-principle|SRP]] (ligado à [[wiki/concepts/lei-de-conway]]), [[wiki/concepts/open-closed-principle|OCP]] ([[wiki/entities/bertrand-meyer]]), [[wiki/concepts/liskov-substitution-principle|LSP]] (Barbara Liskov, 1988), [[wiki/concepts/interface-segregation-principle|ISP]] e [[wiki/concepts/dependency-inversion-principle|DIP]].

## Key Claims

**Claim:** Não dá para construir um bom prédio com tijolos malfeitos, mas também dá para fazer bagunça com tijolos bem feitos. Os tijolos são os paradigmas das aulas anteriores. O SOLID diz como organizar dados e funções em classes e como essas classes devem se comunicar.
**Evidence:** Fala da aula; segue a introdução da Parte III.
**Confidence:** alta.

**Claim:** "Classe" aqui é qualquer agrupamento de dados e funções, não só objeto. O SOLID vale para qualquer sistema que tenha esse agrupamento.
**Evidence:** Fala da aula.
**Confidence:** alta como leitura de Martin.

**Claim:** São três objetivos: tolerar alterações, facilitar o entendimento e permitir classes de nível médio, acima do código e abaixo dos componentes, que formem a base de componentes reaproveitáveis em vários sistemas. Classes bem projetadas ainda podem formar uma bagunça, por isso o curso vai ver depois princípios de componente e de arquitetura.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** Martin começou a discutir essas ideias nos anos 80, na USENET ("o Facebook lá da época"). Alguns princípios entraram, outros saíram, e o conjunto se estabilizou nos anos 2000. Por volta de 2004, Michael Feathers mandou um e-mail a Martin propondo o acrônimo SOLID.
**Evidence:** Fala da aula. O trecho do e-mail ficou ilegível na legenda; ver o log.
**Confidence:** alta para a história. `[external]` Segundo o livro, Feathers escreveu que, reordenados, os princípios formavam a palavra SOLID.

**Claim:** SRP: cada módulo tem uma única responsabilidade. Isso tem a ver com a lei de Conway: a estrutura do sistema tende a seguir a das equipes que o desenvolvem. Por isso cada módulo deve responder a uma equipe só, ou seja, ter uma e apenas uma razão para mudar.
**Evidence:** Fala da aula.
**Confidence:** média. Ver tensões 1 e 2.

**Claim:** OCP, de Bertrand Meyer, anos 80: o sistema deve ser projetado para que uma alteração seja código novo, e não mudança em código existente. Módulo aberto para extensão, fechado para modificação.
**Evidence:** Fala da aula.
**Confidence:** alta. `[external]` A formulação de Meyer é de *Object-Oriented Software Construction* (1988).

**Claim:** LSP, baseado na definição de subtipo de Barbara Liskov (MIT, 1988): o sistema é feito de partes intercambiáveis, projetadas por contrato. Se dois objetos obedecem ao mesmo contrato, um tem que poder substituir o outro. Se não pode, os módulos ferem o LSP.
**Evidence:** Fala da aula.
**Confidence:** alta. Liga com [[wiki/concepts/design-by-contract]].

**Claim:** ISP: não é bom um módulo depender do que não usa. Uma interface gorda, da qual cada módulo usa uma parte, deve virar várias interfaces com poucos métodos. Se um módulo novo precisa de outra coisa, cria-se outra interface.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** DIP: o módulo que implementa política de alto nível não pode depender do que implementa detalhe. É o contrário: detalhes dependem de política, ou seja, de regras de negócio.
**Evidence:** Fala da aula; retoma a aula 9 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]).
**Confidence:** alta.

## Precisões e tensões com a wiki

1. **"Uma única responsabilidade" é a leitura que Martin rejeita.** No cap. 7, ele avisa que o SRP não é "cada módulo faz uma coisa só" e fecha com "um módulo deve ser responsável por um, e apenas um, ator" `[external]`. A aula começa pela frase ambígua e chega à versão certa com as equipes ("responda a apenas uma das equipes"). [[wiki/concepts/single-responsibility]] já registra a distinção.
2. **Lei de Conway: quem desenvolve ou quem usa.** A aula diz que a estrutura do sistema segue a das equipes que o desenvolvem. É a formulação de Conway (1968): o desenho copia a estrutura de comunicação de quem projeta ([melconway.com](https://www.melconway.com/Home/Committees_Paper.html)) `[external]`. No resumo da Parte III, Martin chama o SRP de corolário ativo da lei de Conway, mas fala da estrutura social da organização que usa o sistema (`[external]`, de memória, confiança média). Os atores do SRP são quem pede mudança, não necessariamente o time que programa.
3. **Duas páginas de SRP.** [[wiki/concepts/single-responsibility-principle]] e [[wiki/concepts/single-responsibility]] cobrem o mesmo princípio. Fica para um lint juntar as duas; este ingest atualiza ambas.
4. **Implicação sistêmica `[skill: tech-mentor-backend]`.** A referência `architecture-evolutionary.md` leva os cinco ao nível de serviço: bounded contexts como SRP de serviço, plugins e feature flags como OCP, repositório Postgres e InMemory intercambiáveis como LSP, BFF e GraphQL como ISP, e o domínio dono das interfaces como DIP. A aula fica no nível de classe.

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, Parte III
- [[wiki/entities/bertrand-meyer]]: autor do OCP
- [[wiki/entities/barbara-liskov]]: autora da definição de subtipo (página criada no ingest da aula 14); Michael Feathers, citado, sem página

## Concepts

- [[wiki/concepts/solid]]: os cinco juntos (criado neste ingest)
- [[wiki/concepts/single-responsibility-principle]], [[wiki/concepts/single-responsibility]]: SRP
- [[wiki/concepts/lei-de-conway]]: a base do SRP na aula (criado neste ingest)
- [[wiki/concepts/open-closed-principle]], [[wiki/concepts/liskov-substitution-principle]], [[wiki/concepts/interface-segregation-principle]], [[wiki/concepts/dependency-inversion-principle]]
- [[wiki/concepts/paradigmas-de-programacao]]: os tijolos
- [[wiki/concepts/clean-architecture]]: a Parte III do livro

## Open Questions

- A legenda estragou a lista do acrônimo na abertura ("slide1 slide1", "we will", "principal") e o trecho do e-mail de Feathers. Ver o log.

## Raw quotes

- "é possível também você fazer uma bagunça mesmo com tijolos bem feitos"
- "que ele tenha uma razão, e apenas uma razão, para mudar"
- "detalhes é que devem depender de política, ou regras de negócio"
