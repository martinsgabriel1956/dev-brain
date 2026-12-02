---
type: source
title: "Programação Orientada a Objetos (curso de Otávio Lemos, aula 9)"
aliases: ["Aula 9 - Programação Orientada a Objetos", "OO segundo Uncle Bob", "polimorfismo e inversão de dependência", "encapsulamento em C"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [clean-architecture, programacao-orientada-a-objetos, encapsulamento, heranca, polimorfismo, dependency-inversion, arquitetura-de-plugins, linguagem-c, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-02
---

# Programação Orientada a Objetos (curso de Otávio Lemos, aula 9)

## TL;DR

Décima aula do curso de [[wiki/entities/otavio-lemos]], seguindo o cap. 5 de *Clean Architecture* ([[wiki/entities/uncle-bob]], "Object-Oriented Programming"). Três definições de OO são testadas e descartadas: "dados mais funções" (já se passavam structs para funções antes de 1966), "modelar o mundo real" (resposta "meio vazia") e "encapsulamento, herança e polimorfismo". Em [[wiki/concepts/linguagem-c]], o encapsulamento já era perfeito (`point.h`) e o C++ o piorou; a herança já existia como hack de cast (`NamedPoint`); o polimorfismo já existia com ponteiros para função (`STDIN->read`). Placar: zero, meio e um ponto. O que a OO trouxe foi tornar o [[wiki/concepts/polimorfismo]] seguro, e com ele a [[wiki/concepts/dependency-inversion-principle|inversão de dependência]]: o arquiteto controla toda dependência de código-fonte, e UI e banco viram [[wiki/concepts/arquitetura-de-plugins|plugins]] das regras de negócio.

## Key Claims

**Claim:** "Dados mais funções" não define OO: `o.f()` e `f(o)` diferem só no mecanismo, e programadores passavam estruturas de dados para funções muito antes do Simula de Dahl e Nygaard (1966).
**Evidence:** Fala da aula, segue o cap. 5.
**Confidence:** alta como leitura de Martin.

**Claim:** Encapsulamento: o C tinha encapsulamento perfeito. `point.h` declara `struct Point`, `makePoint` e `distance`; o `.c` define a struct, e ninguém de fora acessa `x` e `y`. O C++ quebrou isso: o compilador precisa do tamanho das instâncias, então as variáveis-membro vão para o header, e `private`/`protected`/`public` entram como "uma espécie de hack". Java eliminou o header; JavaScript, Python e Lua quase não impõem encapsulamento. Logo, encapsulamento não é essencial à OO: zero ponto.
**Evidence:** Fala da aula com o exemplo do livro.
**Confidence:** alta para o exemplo; a conclusão é polêmica (ver tensões).

**Claim:** Herança: em C, `NamedPoint` (x, y, name) pode mascarar um `Point` por cast, porque é "um puro superconjunto" e mantém a ordem dos membros. É assim que o C++ implementa herança simples. A OO só deixou isso conveniente: meio ponto.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** Polimorfismo é "uma aplicação de ponteiros para funções". O programa `copy` (`getchar`/`putchar`) funciona com qualquer dispositivo porque o UNIX exige que todo driver de IO preencha uma struct `FILE` com ponteiros `open`, `close`, `read`, `write`, `seek`. Usado desde os anos 1940, era perigoso por depender de convenção manual; a OO o tornou seguro e trivial: um ponto.
**Evidence:** Fala da aula; ver [[wiki/concepts/unix]].
**Confidence:** alta.

**Claim:** O poder do polimorfismo é a inversão de dependência. Sem ele, a dependência de código-fonte segue o fluxo de controle (`main` → alto nível → médio → baixo, via `include`/`import`). Com uma interface entre HL1 e ML1, o controle ainda vai de HL1 a ML1, mas no código-fonte os dois dependem da interface. Regras de negócio deixam de depender de UI e banco; UI e banco é que dependem delas, e podem ser desenvolvidos e implantados à parte.
**Evidence:** "esse é o grande poder da programação OO: [você] pode inverter qualquer dependência por meio de uma interface".
**Confidence:** alta; é o mecanismo central da [[wiki/concepts/clean-architecture]].

## Precisões e tensões com a wiki

1. **Encapsulamento rebaixado.** [[wiki/concepts/encapsulamento]] e [[wiki/concepts/programacao-orientada-a-objetos]] tratam encapsulamento como pilar da OO. Martin dá zero ponto porque o C já fazia melhor; o argumento é sobre exclusividade, não sobre importância. Encapsular continua sendo bom design.
2. **OO como controle de dependências.** [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] diz que a OO perdeu o papel de organizar o sistema inteiro. Para Martin, o papel que sobra é justamente o arquitetural: as interfaces que invertem dependências entre camadas.
3. **Herança em C** é o lado histórico de [[wiki/concepts/heranca-vs-composicao]]: a herança nasceu como layout de memória compartilhado, não como modelagem.
4. **Dublês dependem disso.** Os dublês da aula 8 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-8-dubles-de-teste]]) só entram porque o código depende de interfaces.

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 5

## Concepts

- [[wiki/concepts/programacao-orientada-a-objetos]]: as três definições testadas
- [[wiki/concepts/encapsulamento]]: perfeito em C, piorado no C++
- [[wiki/concepts/heranca-vs-composicao]]: herança como hack de cast
- [[wiki/concepts/polimorfismo]]: ponteiros para função com disciplina
- [[wiki/concepts/dependency-inversion-principle]]: o poder do polimorfismo
- [[wiki/concepts/arquitetura-de-plugins]]: UI e banco como plugins (criado neste ingest)
- [[wiki/concepts/paradigmas-de-programacao]]: OO como disciplina sobre o desvio de controle indireto
- [[wiki/concepts/linguagem-c]], [[wiki/concepts/unix]]: os exemplos

## Open Questions

- Legenda muito garbled (169 correções). Trechos ambíguos listados no log.

## Raw quotes

- "esse negócio de private, protected foi uma espécie de hack"
- "NamedPoint pode mascarar um Point porque NamedPoint é um puro superconjunto de Point"
- "o polimorfismo é uma aplicação de ponteiros para funções"
- "esse é o grande poder da programação OO: [você] pode inverter qualquer dependência por meio de uma interface"
