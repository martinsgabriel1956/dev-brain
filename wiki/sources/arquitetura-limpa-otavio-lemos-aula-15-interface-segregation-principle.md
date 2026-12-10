---
type: source
title: "Interface Segregation Principle (curso de Otávio Lemos, aula 15)"
aliases: ["Aula 15 - Interface Segregation Principle (ISP)", "ISP segundo Uncle Bob", "User1 User2 User3 OPS", "System S Framework F Database D"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 0
tags: [clean-architecture, solid, isp, interface, recompilacao, deploy, framework, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-10
---

# Interface Segregation Principle (curso de Otávio Lemos, aula 15)

## TL;DR

Aula 15 do curso de [[wiki/entities/otavio-lemos]]. Segue o cap. 10 de *Clean Architecture* ([[wiki/entities/uncle-bob]]) e detalha o [[wiki/concepts/interface-segregation-principle|ISP]]. `User1`, `User2` e `User3` dependem da mesma classe `OPS`, mas cada um usa só uma operação (`op1`, `op2`, `op3`). Numa linguagem estaticamente tipada e compilada como Java, mudar `op2` obriga a recompilar e reimplantar `User1`, que nem usa `op2`. A solução é segregar: `U1Ops`, `U2Ops`, `U3Ops`, cada uma com só as operações de quem a usa; a classe `OPS` pode continuar implementando as três. O professor relaxa a regra na prática: com repositórios de três ou quatro operações, ele não cria uma interface por caso de uso; só segrega quando o sistema cresce e as interfaces incham. Por fim, o ISP não é só coisa de linguagem compilada: `System S → Framework F → Database D` mostra que depender de algo com "bagagem" que você não usa traz redeploys e falhas que você não esperava.

Slides da aula, em `raw/attachments/`: `arquitetura-limpa-aula-15-isp-ops-unica.png` (três usuários → OPS), `...-isp-interfaces-segregadas.png` (U1Ops, U2Ops, U3Ops ← OPS), `...-isp-sistema-framework-banco.png` (System S → Framework F → Database D).

## Key Claims

**Claim:** Quando `User1` usa só `op1` mas depende da classe `OPS` inteira, ele depende também de `op2` e `op3`. Em Java, uma mudança em `op2` força recompilar e reimplantar `User1`, mesmo sem nada que ele use ter mudado. É a violação do ISP: depender de coisas que não usa.
**Evidence:** Fala da aula e primeiro slide.
**Confidence:** alta. A legenda estragou os nomes ("Classic 12/13", "serum", "riverplay"); o slide confirma.

**Claim:** A solução é criar interfaces `U1Ops`, `U2Ops`, `U3Ops`, cada uma só com as operações de que o usuário correspondente precisa. Uma única classe `OPS` pode implementar as três: "não tem problema nenhum nisso". O que importa é que as interfaces não fiquem inchadas.
**Evidence:** Fala da aula e segundo slide.
**Confidence:** alta.

**Claim:** Opinião do professor, não do livro: o ISP não é regra para aplicar sempre. Num repositório com três ou quatro operações, ele não cria uma interface por caso de uso, mesmo que cada caso use só parte delas. Segregar por caso de uso vale quando o sistema cresce muito e as interfaces incham. Em sistema médio, não vê necessidade de aplicar o princípio de forma estrita.
**Evidence:** Fala da aula ("mas é uma opinião minha").
**Confidence:** alta quanto ao que ele diz.

**Claim:** O ISP não é só para linguagens estaticamente tipadas; vale também para linguagens dinâmicas como Python. A raiz do princípio é mais profunda: é ruim depender de módulo que contém mais do que você precisa. No código-fonte, isso força recompilações e redeploys desnecessários; na arquitetura, também.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** Se o sistema S inclui o framework F, e F depende do banco D, então S depende de D. Se D tem features que F não usa (e S não precisa), mudanças nelas podem forçar o redeploy de F e de S. Pior: uma falha numa dessas features pode causar falhas em F e, por conseguinte, em S.
**Evidence:** Fala da aula e terceiro slide.
**Confidence:** alta para a ideia; média para "falhas no F" (a legenda diz "falhas no s").

## Precisões e tensões com a wiki

1. **Tipagem estática vs. dinâmica.** `[external]` No livro, Martin observa que em linguagens dinâmicas não há declarações de dependência no código-fonte, só inferência em tempo de execução, então o problema de recompilação é próprio das estaticamente tipadas; mesmo assim ele generaliza o princípio para a arquitetura. A aula enfatiza só a generalização ("vale também para linguagens dinâmicas como Python").
2. **Interface por caso de uso vs. pragmatismo.** A aula 13 apresentou `FinancialReportRequester` e `FinancialDataGateway` como interfaces específicas ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]). Aqui o professor diz que, em sistemas médios, não segrega repositórios por caso de uso. Compatível com a ressalva da aula 13 de que a interface entre controller e caso de uso é opcional em sistemas simples, e com a nuance de Ousterhout na página do ISP (poucos métodos gerais).
3. **ISP como dependência transitiva.** O exemplo S → F → D é sobre dependência transitiva, não sobre interfaces no sentido de Java. Liga com [[wiki/concepts/acoplamento]] e com escolher frameworks com cuidado ([[wiki/concepts/framework-web]]).

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 10

## Concepts

- [[wiki/concepts/interface-segregation-principle]]: o princípio
- [[wiki/concepts/solid]]: o I
- [[wiki/concepts/repository-pattern]]: o repositório de três ou quatro operações
- [[wiki/concepts/acoplamento]]: depender de mais do que se usa
- [[wiki/concepts/framework-web]]: o framework F que arrasta o banco D
- [[wiki/concepts/deploy-strategies]]: redeploys forçados

## Open Questions

- Trechos ilegíveis na legenda: "é o Windows 7"; "mas é só Souza 37"; "se eu altero o op sem alterar o User2"; "existe interesse uma necessidade mais profunda". Ver log.

## Raw quotes

- "não tem problema nenhum nisso, estar na mesma classe, mas é importante o que a gente fazer a segregação das interfaces"
- "a ideia principal ... é que você não dependa de coisas que têm uma bagagem que você não precisa"
