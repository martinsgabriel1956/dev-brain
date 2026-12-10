---
type: concept
title: "Polimorfismo"
aliases: ["polymorphism", "polimorfismo dinâmico", "dynamic dispatch"]
date_created: 2026-08-23
date_updated: 2026-12-10
source_count: 7
tags: [oop, polimorfismo, dynamic-dispatch, expression-problem]
skill: tech-mentor-backend
status: stub
---

# Polimorfismo

Mecanismo pelo qual chamar a mesma operação nomeada (ex.: `area()`) sobre objetos de tipos diferentes (`Square`, `Circle`) executa uma implementação diferente para cada tipo, decidida em tempo de execução pelo próprio objeto — **polimorfismo dinâmico** (dynamic dispatch). Quem chama não precisa saber qual implementação concreta vai rodar; só depende da interface comum.

## Contraste com union discriminada + switch

[[wiki/sources/classes-vs-estruturas-de-dados-uncle-bob]] usa o polimorfismo como o lado "objeto" de uma comparação com o estilo "estrutura de dados": em vez de várias implementações de `area` pertencendo cada uma à sua classe (polimorfismo), uma união discriminada guarda um código de tipo e uma única função com `switch` decide qual caminho seguir. Essa diferença é a raiz do trade-off descrito em [[wiki/concepts/expression-problem]] e da inversão de dependência descrita em [[wiki/concepts/dependency-inversion-principle]].

## Precursor histórico: procedure variable, antes de existir sintaxe de método virtual

[[wiki/sources/procedure-variable-xunitpatterns]] (Gerard Meszaros, glossário xUnitPatterns.com) situa o despacho dinâmico numa camada abaixo da linguagem: uma **procedure variable** (também chamada *function pointer*, ou *delegate* em .Net) é uma variável que referencia um procedimento em vez de um dado, permitindo que o código chamado seja decidido em tempo de execução (dynamic binding) em vez de tempo de compilação. A fonte afirma que *procedure variables* foram precursoras das OOPLs verdadeiras: C++ inicial as usava em tabelas (arrays) de estruturas de dados para montar manualmente as *dispatch tables* de objetos/classes — o mesmo efeito que hoje `area()` obtém automaticamente via polimorfismo, mas antes de existir sintaxe de classe/método virtual na linguagem.

## Fora da conversa, não da prática?

[[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] descreve o polimorfismo como forma de desacoplar quem usa um componente da implementação concreta, e o inclui entre os temas que os times quase não discutem mais. Inferência da wiki: interface mais injeção de dependência continua sendo polimorfismo no dia a dia, então o que sumiu pode ser só o debate.

## Ponteiros para função com disciplina (Martin)

Antes da OO, o mesmo efeito vinha de ponteiros para função atribuídos à mão, como a struct `FILE` do UNIX, que todo driver preenche com `open`, `close`, `read`, `write` e `seek`. Funcionava, mas dependia de convenção e gerava bugs difíceis. A OO amarrou a escolha ao nome do método e ao tipo do objeto ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]], [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]). O ganho arquitetural é a [[wiki/concepts/dependency-inversion-principle|inversão de dependência]].

## Billing e License (aula 14 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]], `Billing` chama `calcFee()` da interface `License` sem saber se é `PersonalLicense` ou `BusinessLicense`. O polimorfismo só é seguro porque os subtipos respeitam o [[wiki/concepts/liskov-substitution-principle|LSP]].

## Polimorfismo dinâmico nas fronteiras da Clean Architecture

Martin usa polimorfismo dinâmico para criar dependências de código opostas ao fluxo de controle, obedecendo à [[wiki/concepts/dependency-rule]] em qualquer direção de chamada ([[wiki/sources/the-clean-architecture-uncle-bob]]).

## Key Sources

- [[wiki/sources/classes-vs-estruturas-de-dados-uncle-bob]] — exemplo Square/Circle/Triangle contrastando polimorfismo dinâmico com switch sobre união discriminada
- [[wiki/sources/procedure-variable-xunitpatterns]] — verbete de glossário do xUnitPatterns.com (Meszaros) isolando "procedure variable"/function pointer/delegate como precursor pré-OOP do despacho dinâmico, via tabelas manuais de dispatch em C++ inicial
- [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] — polimorfismo como mecanismo de desacoplamento na história da POO
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: exemplo Veículo.frear (avião, carro, cavalo): quem chama não sabe qual implementação roda
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: polimorfismo como ponteiros para função com disciplina; STDIN->read no UNIX; base da inversão de dependência
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]: aula 14: Billing/License como polimorfismo que respeita o LSP
- [[wiki/sources/the-clean-architecture-uncle-bob]] — polimorfismo dinâmico como meio de cruzar fronteiras
