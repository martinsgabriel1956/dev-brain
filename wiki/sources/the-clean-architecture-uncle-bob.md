---
type: source
title: "The Clean Architecture (Uncle Bob, post original de 2012)"
aliases: ["the clean architecture", "a arquitetura limpa post", "clean architecture blog post 2012", "dependency rule post"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 0
tags: [clean-architecture, uncle-bob, dependency-rule, dependency-inversion, hexagonal-architecture, onion-architecture, screaming-architecture, dci, bce, use-case, interface-adapters, dto, arquitetura]
skill: tech-mentor-backend
status: stable
source_file: /home/nemomartins/Documentos/new/dev-study/raw/the-clean-architecture-uncle-bob.md
source_url: "https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html"
author: "Robert C. Martin (Uncle Bob)"
date_published: "2012-08-13"
date_ingested: 2026-12-10
---

## TL;DR

Post de 13/08/2012 no blog Clean Coder em que [[wiki/entities/uncle-bob]] apresenta pela primeira vez o diagrama de círculos concêntricos da [[wiki/concepts/clean-architecture]], cinco anos antes do livro. É a fonte primária que o resto da wiki cita de segunda mão. Tese: cinco arquiteturas anteriores ([[wiki/concepts/hexagonal-architecture]], [[wiki/concepts/onion-architecture]], [[wiki/concepts/screaming-architecture]], DCI e BCE, ver [[wiki/concepts/dci-e-bce]]) têm o mesmo objetivo, [[wiki/concepts/separation-of-concerns]] por camadas, e produzem sistemas independentes de framework, UI, banco e agentes externos, além de testáveis. O diagrama junta todas numa regra só, a [[wiki/concepts/dependency-rule]]: dependências de código-fonte só apontam para dentro. Descreve as quatro camadas (Entities, Use Cases, Interface Adapters, Frameworks & Drivers), diz que quatro é só esquema, mostra como cruzar fronteiras contra o fluxo de controle com o [[wiki/concepts/dependency-inversion-principle]] (a *Use Case Output Port*) e exige que só estruturas de dados simples atravessem fronteiras, nunca Entities nem linhas de banco.

## Key Claims

- **Cinco arquiteturas, um objetivo.** Hexagonal (Cockburn; adotada por Freeman e Pryce em *Growing Object Oriented Software*), Onion (Palermo), Screaming Architecture (post do próprio Martin, 2011), DCI (Coplien e Reenskaug) e BCE (Jacobson) variam nos detalhes mas têm o mesmo objetivo, separação de responsabilidades, e o atingem com camadas: pelo menos uma para regras de negócio e outra para interfaces. [confiança: alta, fonte primária]
- **Cinco propriedades do sistema resultante:** independente de frameworks (framework vira ferramenta, não camisa de força), testável sem UI/banco/servidor web, independente da UI (web → console sem mudar regra), independente do banco (Oracle/SQL Server → Mongo/BigTable/CouchDB), independente de qualquer agente externo. [alta]
- **Fora = mecanismo, dentro = política.** Quanto mais para dentro, mais alto nível o software. Liga com [[wiki/concepts/alto-nivel-vs-baixo-nivel]]. [alta]
- **A Dependency Rule é a regra soberana.** Nada num círculo interno pode saber nada de um externo. Nenhum *nome* declarado fora (função, classe, variável) pode aparecer no código de dentro. Também vale para *formatos de dados*, especialmente os gerados por um framework externo. [alta]
- **Entity pode ser objeto ou estruturas de dados com funções.** O que importa é poder ser usada por várias aplicações da empresa. Numa aplicação só, são os objetos de negócio, os que menos mudam quando algo externo muda (navegação, segurança). Liga com [[wiki/concepts/objeto-vs-estrutura-de-dados]]. [alta]
- **Use Cases = regras específicas da aplicação.** Orquestram o fluxo de dados de e para as Entities. Não afetam Entities nem são afetados por banco/UI/framework, mas mudam quando a operação da aplicação muda. [alta]
- **Interface Adapters contêm todo o MVC.** Presenters, Views e Controllers moram ali. Os models são só estruturas de dados que vão do controller ao use case e voltam ao presenter/view. Todo SQL fica restrito a esta camada, na parte dela que trata do banco. Adaptadores de serviços externos também moram aqui. [alta]
- **Frameworks & Drivers: só código de cola.** "A web é um detalhe. O banco de dados é um detalhe." Ficam do lado de fora, onde causam pouco estrago. Liga com [[wiki/concepts/framework-web]] e [[wiki/concepts/arquitetura-de-plugins]]. [alta]
- **Quatro círculos é esquema, não regra.** Pode haver mais. O que sempre vale é a Dependency Rule e o aumento de abstração para dentro. [alta]
- **Cruzar fronteira contra o fluxo de controle.** O controle vai Controller → Use Case → Presenter, mas as dependências de código apontam todas para o Use Case. A contradição se resolve com o DIP: o use case chama uma interface do círculo interno (*Use Case Output Port*) e o presenter, de fora, a implementa. Mesma técnica para todas as fronteiras, via [[wiki/concepts/polimorfismo]] dinâmico. Equivale à porta de [[wiki/concepts/ports-adapters]]. [alta]
- **Só estruturas de dados simples atravessam fronteiras.** Structs, DTOs, argumentos de função, hashmap ou objeto construído, desde que isolados. Não passar Entities nem linhas do banco: uma *RowStructure* de framework de banco que entra viola a regra. O dado atravessa sempre na forma mais conveniente para o círculo de dentro. [alta]

## Entidades Mencionadas

- [[wiki/entities/uncle-bob]] — autor
- Alistair Cockburn (Hexagonal), Steve Freeman e Nat Pryce (*Growing Object Oriented Software*), Jeffrey Palermo (Onion), James Coplien e Trygve Reenskaug (DCI), Ivar Jacobson (BCE): citados, sem página própria na wiki

## Conceitos Relacionados

- [[wiki/concepts/clean-architecture]] — o conceito que o post define
- [[wiki/concepts/dependency-rule]] — página nova; a regra central do post
- [[wiki/concepts/onion-architecture]] — página nova (stub), precursora citada
- [[wiki/concepts/screaming-architecture]] — página nova (stub), precursora citada
- [[wiki/concepts/hexagonal-architecture]] — precursora citada
- [[wiki/concepts/ports-adapters]] — a *Use Case Output Port* é uma porta nesse vocabulário
- [[wiki/concepts/dci-e-bce]] — precursoras citadas
- [[wiki/concepts/dependency-inversion-principle]] — mecanismo para cruzar fronteiras
- [[wiki/concepts/polimorfismo]] — polimorfismo dinâmico como meio do DIP
- [[wiki/concepts/separation-of-concerns]] — objetivo comum das cinco arquiteturas
- [[wiki/concepts/alto-nivel-vs-baixo-nivel]] — política dentro, mecanismo fora
- [[wiki/concepts/objeto-vs-estrutura-de-dados]] — Entity pode ser qualquer um; fronteiras só deixam passar estruturas de dados
- [[wiki/concepts/framework-web]] — "a web é um detalhe"
- [[wiki/concepts/arquitetura-de-plugins]] — detalhes de fora como peças trocáveis

## Contradições e Tensões com a Wiki

1. **Três ou cinco precursoras?** [[wiki/concepts/clean-architecture]] (seção Genealogia, via [[wiki/sources/arquitetura-limpa-na-pratica]]) e [[wiki/concepts/dci-e-bce]] falam de uma síntese de *três* arquiteturas (Hexagonal, DCI, BCE). O post original lista *cinco*: inclui Onion e Screaming Architecture. O livro de 2017 pode ter reduzido a lista, mas isso não foi verificado aqui. Registrado nas duas páginas.
2. **Nome da interface de fronteira.** O post chama a interface de saída de *Use Case Output Port*. A wiki, a partir do livro, usa *Output Boundary* ([[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]]). Mesma peça, vocabulário de época diferente: o de 2012 está mais perto do Hexagonal.
3. **Quatro camadas fixas.** [[wiki/sources/clean-architecture]] fala em "4 camadas" como se fosse a estrutura. O próprio autor diz que os círculos são esquemáticos; a camada Main/Configuração que o livro de Lemos adiciona ([[wiki/sources/arquitetura-limpa-na-pratica]]) é compatível com isso.
4. **Nada sobre custo.** O post promete "um mínimo de complicação" e não discute quando não vale a pena. As críticas da wiki ([[wiki/sources/arquitetura-limpa-por-que-e-tao-popular]], [[wiki/sources/clean-architecture-ia-custo-real]]) não têm contraponto na fonte primária.

## Quotes Brutas Preservadas

> "The outer circles are mechanisms. The inner circles are policies."

> "This rule says that source code dependencies can only point inwards. Nothing in an inner circle can know anything at all about something in an outer circle."

> "The Web is a detail. The database is a detail. We keep these things on the outside where they can do little harm."

> "So when we pass data across a boundary, it is always in the form that is most convenient for the inner circle."

## Open Questions

- O livro *Clean Architecture* (2017) mantém Onion e Screaming na lista de precursoras? Resolveria a tensão 1.
- Quando o vocabulário mudou de *Output Port* para *Output Boundary*?

## Notas da tradução

Texto original buscado via `curl` (HTML bruto) e traduzido na íntegra para pt-BR em `raw/the-clean-architecture-uncle-bob.md`; o diagrama foi salvo em `raw/attachments/the-clean-architecture-uncle-bob-diagrama.jpg`. Erros de digitação do original ("in the an inner circle", "are generate by") foram corrigidos na tradução sem nota inline.
