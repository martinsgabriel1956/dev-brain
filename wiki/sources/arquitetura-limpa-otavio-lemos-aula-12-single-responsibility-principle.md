---
type: source
title: "Single Responsibility Principle (curso de Otávio Lemos, aula 12)"
aliases: ["Aula 12 - Single Responsibility Principle (SRP)", "SRP segundo Uncle Bob", "exemplo Employee CFO COO CTO", "regularHours"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 0
tags: [clean-architecture, solid, single-responsibility, ator, duplicacao-acidental, facade, merge, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-10
---

# Single Responsibility Principle (curso de Otávio Lemos, aula 12)

## TL;DR

Aula 12 do curso de [[wiki/entities/otavio-lemos]]. Segue o cap. 7 de *Clean Architecture* ([[wiki/entities/uncle-bob]]) e detalha o [[wiki/concepts/single-responsibility-principle|SRP]], "um dos princípios menos entendidos, apesar de ser um dos mais famosos". "Fazer uma coisa só" é regra de função, resolvida com refatoração. O SRP vale para módulos e passa por três redações até chegar à final: "um módulo deve ser responsável por um, e somente um, ator". O exemplo é a classe `Employee` da folha de pagamento. Ela tem três métodos: `calculatePay` (contabilidade, CFO), `reportHours` (RH, COO) e `save` (DBAs, CTO). Os três compartilham `regularHours`, e uma mudança pedida pelo CFO estraga os relatórios do COO. É a [[wiki/concepts/duplicacao-acidental|duplicação evitada no lugar errado]]. O segundo sintoma são merges entre equipes no mesmo arquivo. A solução é mover as funções para classes distintas que compartilham `EmployeeData`, com um [[wiki/concepts/facade-pattern|Facade]] para instanciar e delegar. A variante deixa `calculatePay` em `Employee`, perto dos dados. O SRP volta depois como princípio de componente e de arquitetura.

Slides da aula, em `raw/attachments/`: `arquitetura-limpa-aula-12-srp-employee-tres-atores.png` (Employee e os três atores), `arquitetura-limpa-aula-12-srp-regular-hours-compartilhado.png` (calculatePay e reportHours chamando regularHours), `arquitetura-limpa-aula-12-srp-classes-separadas-employee-data.png` (PayCalculator, HourReporter e EmployeeSaver sobre EmployeeData).

## Key Claims

**Claim:** "Fazer apenas uma coisa" é um princípio válido, mas para funções: uma função grande é refatorada em duas, cada uma fazendo uma coisa. O SRP é outra coisa. Ele vale para um módulo (um agrupamento de dados e funções), que pode ter mais de uma função.
**Evidence:** Fala da aula.
**Confidence:** alta; é a distinção do começo do cap. 7.

**Claim:** São três redações. (1) "Um módulo tem uma razão, e apenas uma razão, para mudar." (2) Como quem pede mudança são usuários e stakeholders: "um módulo deve ser responsável por um, e somente um, usuário ou stakeholder". "Responsável" quer dizer "responder a", e usuário é um grupo com o mesmo interesse, não uma pessoa. (3) Com o termo mais preciso: "um módulo deve ser responsável por um, e somente um, ator".
**Evidence:** Fala da aula, que segue o livro.
**Confidence:** alta.

**Claim:** `Employee` viola o SRP porque seus três métodos respondem a três atores. `calculatePay` é especificado pela contabilidade, que responde ao CFO. `reportHours` é especificado e usado pelo RH, que responde ao COO. `save` é especificado pelos administradores do banco, que respondem ao CTO. Num arquivo só, os atores ficam acoplados uns aos outros.
**Evidence:** Fala da aula e primeiro slide.
**Confidence:** alta.

**Claim:** É o primeiro sintoma. `calculatePay` e `reportHours` compartilham o cálculo de horas normais, sem horas extras, que os desenvolvedores puseram em `regularHours` para não duplicar código. O CFO pede para mudar o cálculo. O desenvolvedor vê `regularHours` chamada por `calculatePay` e não percebe que `reportHours` também a chama. Testa, o CFO valida, vai para produção, e os relatórios do RH saem errados. Quando se descobre, o prejuízo é de milhões. A regra: separar o código de que atores diferentes dependem.
**Evidence:** Fala da aula e segundo slide.
**Confidence:** alta. A aula não dá nome ao sintoma; o livro o chama de duplicação acidental ([[wiki/concepts/duplicacao-acidental]]) `[external]`.

**Claim:** O segundo sintoma são merges. A equipe do banco muda o esquema na classe `Employee` enquanto a do RH muda `reportHours`; as duas mexem no mesmo arquivo e geram conflito. O conflito existe porque ficou junto código que responde a atores diferentes.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** Todas as soluções movem as funções para classes diferentes. A mais óbvia separa dados de funções: três classes (`PayCalculator`, `HourReporter`, `EmployeeSaver`) compartilham `EmployeeData`, uma estrutura sem métodos, e nenhuma conhece as outras. Assim não há duplicação acidental. O custo são três classes para instanciar e gerenciar. O remédio é um Facade (`EmployeeFacade`) com pouco código, que só instancia e delega. Outra opção deixa a regra mais importante (`calculatePay`) na classe `Employee`, junto dos dados, e usa essa classe como fachada para as funções menos importantes.
**Evidence:** Fala da aula e terceiro slide.
**Confidence:** alta.

**Claim:** As classes resultantes não têm uma função só. Os métodos públicos são a interface, e por trás de cada um há muitos métodos privados. Cada família de métodos é um escopo; fora dele, ninguém sabe que os membros privados existem.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** O SRP importa para o domínio e para as outras camadas, e reaparece como princípio de componente e de arquitetura.
**Evidence:** Fala da aula.
**Confidence:** alta. `[external]` No livro, são o Common Closure Principle (componentes) e o eixo de mudança que define fronteiras arquiteturais.

## Precisões e tensões com a wiki

1. **Resolve a ambiguidade da aula 11.** Lá o SRP começava como "uma única responsabilidade" e passava pelas equipes que desenvolvem ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]). Aqui o critério é o ator: quem pede a mudança, não quem programa. O CFO, o COO e o CTO são atores, não times de desenvolvimento. Ver [[wiki/concepts/lei-de-conway]].
2. **Martin usa um Facade como solução de SRP.** [[wiki/questions/facade-fere-srp-video-comparison]] registra duas fontes que discordam sobre se um Facade fere o SRP. No livro, o `EmployeeFacade` só instancia e delega, e é a resposta ao SRP, não uma violação. Isso apoia a posição A daquela pergunta, desde que o Facade não acumule regra.
3. **DRY no lugar errado.** Os desenvolvedores criaram `regularHours` "com cuidado para não duplicar o código", e foi isso que acoplou CFO e COO. Duas regras com o mesmo código hoje e atores diferentes não são duplicação de verdade. Ver [[wiki/concepts/dry]] e [[wiki/concepts/duplicacao-acidental]].
4. **"Pelos clientes".** A aula diz que `save` é especificado "pelos administradores do banco de dados, pelos clientes". No livro são os DBAs; "clientes" pode ser erro de legenda (ver log).
5. **Duas páginas de SRP** seguem duplicadas ([[wiki/concepts/single-responsibility-principle]] e [[wiki/concepts/single-responsibility]]).

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 7

## Concepts

- [[wiki/concepts/single-responsibility-principle]], [[wiki/concepts/single-responsibility]]: o princípio
- [[wiki/concepts/solid]]: o S
- [[wiki/concepts/duplicacao-acidental]]: o sintoma do `regularHours` (criado neste ingest)
- [[wiki/concepts/facade-pattern]]: o `EmployeeFacade`
- [[wiki/concepts/dry]]: a boa intenção que causou o bug
- [[wiki/concepts/acoplamento]], [[wiki/concepts/coesao]]: atores acoplados num arquivo
- [[wiki/concepts/atores-do-sistema]]: o termo "ator"
- [[wiki/concepts/lei-de-conway]]: a leitura da aula 11, aqui precisada

## Open Questions

- Trechos ilegíveis na legenda (por exemplo, "parece que não sabe dele é instanciar e delegar", "Em cada caso, identifique"). Ver log.

## Raw quotes

- "um módulo deve ser responsável por um, e somente um, ator"
- "a gente coloca código que responde a diferentes times no mesmo local"
- "Esse conflito ocorre porque a gente deixou o código junto que deveria ser separado"
- "Fora desse escopo, ninguém sabe que esses membros privados dessa família existem"
