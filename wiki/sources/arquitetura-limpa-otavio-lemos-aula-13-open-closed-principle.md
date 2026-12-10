---
type: source
title: "Open-Closed Principle (curso de Otávio Lemos, aula 13)"
aliases: ["Aula 13 - Open-Closed Principle (OCP)", "OCP segundo Uncle Bob", "relatório financeiro web e impresso", "FinancialReportController", "hierarquia de proteção"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 1
tags: [clean-architecture, solid, open-closed, dependency-inversion, hierarquia-de-protecao, interactor, information-hiding, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-10
---

# Open-Closed Principle (curso de Otávio Lemos, aula 13)

## TL;DR

Aula 13 do curso de [[wiki/entities/otavio-lemos]]. Segue o cap. 8 de *Clean Architecture* ([[wiki/entities/uncle-bob]]) e leva o [[wiki/concepts/open-closed-principle|OCP]] de [[wiki/entities/bertrand-meyer]] (1988) ao nível de arquitetura. Se cada mudança de requisito pede uma mudança grande no código, o arquiteto falhou. O exemplo é um relatório financeiro que existe na web, com negativos em vermelho, e passa a existir também impresso: preto e branco, paginado, negativos entre parênteses. O ideal é que o código antigo mude zero. O caminho tem dois passos. O [[wiki/concepts/single-responsibility-principle|SRP]] separa o cálculo dos dados da apresentação, web ou impressa. O [[wiki/concepts/dependency-inversion-principle|DIP]] organiza as dependências entre as partes. As classes vão para componentes (Controller, Interactor, Database, Presenters e Views), e cada fronteira é cruzada num só sentido. As setas apontam para o que se quer proteger. Isso forma a [[wiki/concepts/hierarquia-de-protecao]]: o Interactor, com as regras de negócio, é o mais protegido, e as Views os menos protegidos. Cada interface do diagrama tem uma função: inverter dependência (`FinancialDataGateway`, `FinancialReportPresenter`) ou esconder informação (`FinancialReportRequester`).

Slides da aula, em `raw/attachments/`: `arquitetura-limpa-aula-13-ocp-fluxo-de-dados-relatorio.png` (Financial Data → Financial Analyzer → Financial Report Data → Web Reporter e Print Reporter), `arquitetura-limpa-aula-13-ocp-classes-em-componentes.png` (as classes em cinco componentes, com `<I>` e `<DS>`), `arquitetura-limpa-aula-13-ocp-diagrama-de-componentes.png` (os componentes como caixas fechadas e as setas entre eles).

## Key Claims

**Claim:** OCP: um artefato de software deve estar aberto para extensão e fechado para modificação. Mudar o sistema deve ser, em geral, escrever código novo, e não alterar o que existe. Se toda mudança de requisito causa uma mudança massiva, a arquitetura falhou. O princípio importa para módulos e mais ainda para arquitetura.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** O relatório financeiro web passa a ter versão impressa. Código novo é inevitável; a pergunta é quanto do antigo muda. Numa boa arquitetura, o mínimo, e idealmente nada.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** O caminho tem dois passos. Primeiro, o SRP separa o código por quem ele atende. O fluxo de dados que resulta é Financial Data → Financial Analyzer → Financial Report Data → Web Reporter e Print Reporter. Gerar o relatório envolve duas responsabilidades: calcular os dados e apresentá-los para a web ou para a impressora. Depois, as dependências de código-fonte são organizadas para que mudar uma responsabilidade não mude a outra.
**Evidence:** Fala da aula e primeiro slide.
**Confidence:** alta.

**Claim:** As classes ficam em componentes: Controller, Interactor (casos de uso), Database, e dois pares Presenter/View (tela e impressão, Web View e PDF View). `<I>` marca interfaces, `<DS>` estruturas de dados, e o triângulo aberto indica implementação ou herança. Uma seta de A para B quer dizer que o código de A menciona B, não o contrário. O `FinancialReportController` conhece o `FinancialReportRequester`, que não sabe da existência do controller. O `FinancialDataMapper` implementa o `FinancialDataGateway`, e a interface não conhece quem a implementa.
**Evidence:** Fala da aula e segundo slide.
**Confidence:** alta. Vários trechos com nomes de classe vieram muito estragados na legenda e foram corrigidos pelos slides (ver log).

**Claim:** Cada fronteira de componente é cruzada num só sentido. Nada no Interactor conhece o Controller, nada no Controller conhece os Presenters, nada nos Presenters conhece as Views. As setas apontam para os componentes que se quer proteger de mudança. Mudar o banco não pode mudar o caso de uso; mudar o presenter de impressão não pode mudar o controller. Regra geral: se A deve ser protegido de mudanças em B, B depende de A, e não o contrário.
**Evidence:** Fala da aula e terceiro slide.
**Confidence:** alta.

**Claim:** O Interactor tem a posição de privilégio porque contém as regras de negócio, as políticas de mais alto nível. Os outros componentes tratam de interesses periféricos. Mas periferia é relativa: o Controller é periférico ao Interactor e central para Presenters e Views, e os Presenters são centrais para as Views. Isso cria uma hierarquia de proteção por nível. Interactor fica no topo, Views na base, e Presenters entre as Views e o Controller.
**Evidence:** Fala da aula.
**Confidence:** alta. Ver [[wiki/concepts/hierarquia-de-protecao]].

**Claim:** É assim que o OCP funciona na arquitetura. Os arquitetos separam a funcionalidade por como, por que e quando ela muda, e organizam as partes numa hierarquia de componentes em que os de mais alto nível ficam protegidos das mudanças nos de mais baixo.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** A complexidade do diagrama existe para que as dependências apontem na direção certa. `FinancialDataGateway` fica entre o `FinancialReportGenerator` (caso de uso) e o `FinancialDataMapper`, invertendo a dependência para que a regra de negócio não dependa do banco. `FinancialReportPresenter` faz o mesmo entre Controller e apresentação. `FinancialReportRequester` serve a outra coisa: [[wiki/concepts/ocultamento-de-informacao|information hiding]]. Sem ele, o Controller dependeria do Interactor e, transitivamente, das entidades.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** A interface entre Controller e caso de uso nem sempre é necessária; em sistema simples, o controller pode chamar o caso de uso direto. Em geral vale pôr a interface. Ela permite simular um erro do caso de uso nos testes e protege o Controller de mudanças nas regras de negócio.
**Evidence:** Fala da aula. Essa ressalva pragmática é do professor, não do livro.
**Confidence:** média para a forma exata; um trecho sobre simular a interface ficou ilegível ("pode fazer um instante essa interface", talvez "um stub" ou "um mock").

**Claim:** O OCP é uma das forças que dirigem a arquitetura. O objetivo é poder mudar o sistema sem grandes mudanças no código existente: dividir em componentes e organizá-los numa hierarquia de dependência que protege o alto nível do baixo nível.
**Evidence:** Fala da aula; fecho do cap. 8.
**Confidence:** alta.

## Precisões e tensões com a wiki

1. **OCP como estrutura, não como padrão.** [[wiki/concepts/open-closed-principle]] apresenta o OCP pelo Strategy, Proxy e Factory, no nível de classe. Aqui o OCP é uma propriedade do grafo de dependências entre componentes: o caso de uso fica fechado para mudanças vindas da apresentação e do banco. As duas leituras se completam.
2. **SRP e DIP como meios do OCP.** A aula mostra os princípios trabalhando juntos: o SRP decide o que separar, o DIP decide para onde apontam as setas, e o OCP é o resultado. É o mesmo mecanismo da aula 9 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]), agora com nomes de componentes.
3. **"Nível" aqui não é o de linguagem.** [[wiki/concepts/alto-nivel-vs-baixo-nivel]] trata nível como distância do hardware. Para Martin, nível é distância da política: regra de negócio é alto nível, detalhe de apresentação ou de banco é baixo nível. `[external]` No livro (cap. 19), nível é a distância das entradas e saídas do sistema.
4. **"Achou feio o design?"** A aula reconhece que o diagrama parece complexo demais e justifica cada interface. A ressalva de não pôr a interface Controller→caso de uso em sistema simples conversa com a seção "Limitações" de [[wiki/concepts/open-closed-principle]]: aplicar o OCP só nas dimensões de variação real.

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 8
- [[wiki/entities/bertrand-meyer]]: autor do OCP (1988)

## Concepts

- [[wiki/concepts/open-closed-principle]]: o princípio, no nível de arquitetura
- [[wiki/concepts/hierarquia-de-protecao]]: setas apontam para o que se protege (criado neste ingest)
- [[wiki/concepts/single-responsibility-principle]], [[wiki/concepts/dependency-inversion-principle]]: os meios
- [[wiki/concepts/ocultamento-de-informacao]]: o papel do `FinancialReportRequester`
- [[wiki/concepts/arquitetura-de-plugins]]: banco e apresentação como plugins do Interactor
- [[wiki/concepts/test-doubles]]: simular erro do caso de uso pela interface
- [[wiki/concepts/alto-nivel-vs-baixo-nivel]]: outro sentido de "nível"
- [[wiki/concepts/clean-architecture]], [[wiki/concepts/solid]]

## Open Questions

- Trechos ilegíveis na legenda: "Minas Gerais" depois da definição; "foi nem chuva com aquele que conhece"; "pai deixa eu deitar direito e não sabe da existência do Flamengo ou Sport apresenta aqui"; "pensar bem Maria da complexidade". Ver log.

## Raw quotes

- "se toda modificação dos requisitos [gera] uma [mudança] massiva no nosso código-fonte, quer dizer que a gente tá falhando como arquiteto de software"
- "as flechas apontam para os componentes que a gente quer proteger de mudança"
- "se o componente A deve ser protegido de mudanças no componente B, então o componente B deve depender do [A], e não [o] contrário"
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: o professor relativiza interfaces por caso de uso em sistemas médios
