---
type: source
title: "Dependency Inversion Principle (curso de Otávio Lemos, aula 16)"
aliases: ["Aula 16 - Dependency Inversion Principle (DIP)", "DIP segundo Uncle Bob", "CreateNote", "DeWisePad"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 0
tags: [clean-architecture, solid, dip, repository, adapter, composition-root, typescript, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-10
---

# Dependency Inversion Principle (curso de Otávio Lemos, aula 16)

## TL;DR

Aula 16 do curso de [[wiki/entities/otavio-lemos]], a última sobre SOLID. Segue o cap. 11 de *Clean Architecture* ([[wiki/entities/uncle-bob]]) e detalha o [[wiki/concepts/dependency-inversion-principle|DIP]]: os sistemas mais flexíveis têm dependências de código-fonte que apontam para abstrações, nunca para coisas concretas. Levado ao pé da letra é impossível (`String` no Java, `Either` no TypeScript são concretas), então o que importa é evitar o concreto **volátil**; o concreto estável é tolerado. Exemplo no projeto do professor (DeWisePad, TypeScript): o caso de uso `CreateNote` depende das interfaces `NoteRepository` e `UserRepository` (em `Ports` de `UseCases`), e os adapters `MongoDB UserRepository` e `MongoDB NoteRepository` ficam na camada `external`. O mesmo vale para criptografia de senha. Tudo é conectado no módulo **main**, "um módulo sujo, que conhece tudo", que injeta as implementações concretas na criação do caso de uso (via factory). Trocar o banco ou a criptografia é escrever outro adapter.

## Key Claims

**Claim:** Os sistemas mais flexíveis têm dependências de código-fonte que apontam para abstrações. Em linguagem tipada como TypeScript, todo import deve se referir a módulos com interfaces e coisas abstratas. Vale também em Ruby e Python, onde é mais difícil dizer o que é concreto: é qualquer módulo cujas funções chamadas estão implementadas.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** Levar a regra às últimas consequências é impossível. `String` no Java e a classe `Either` que o professor usa no TypeScript para retorno de erros são concretas, mas estáveis, e por isso a dependência é tolerada. O que o DIP manda evitar é depender de coisas concretas **voláteis**. Arquiteturas estáveis evitam o concreto volátil e favorecem interfaces abstratas estáveis.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** Banco de dados é o exemplo típico de concreto volátil. `CreateNote` usa `NoteRepository` e `UserRepository` (por exemplo, `findByEmail`), não MongoDB ou Postgres. A interface `UserRepository` tem métodos para listar todos, buscar por e-mail e adicionar, "uma coisa bem estável". As implementações concretas (`MongoDB UserRepository`, `MongoDB NoteRepository`) são adapters na camada `external`.
**Evidence:** Fala da aula, com demonstração no código do projeto (não enviado como slide).
**Confidence:** alta.

**Claim:** O caso de uso implementa regra de negócio, é "alto nível", e não pode depender de detalhe de baixo nível. "Coisas de política não dependam de coisas de detalhes." A interface de que ele depende é igualmente de alto nível.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** As peças são juntadas no módulo main, "um módulo sujo, que conhece tudo". Na hora de criar o caso de uso, o main injeta as implementações concretas das interfaces. Trocar o banco ou a criptografia é implementar outro adapter e passá-lo na factory que gera o caso de uso.
**Evidence:** Fala da aula.
**Confidence:** alta.

## Precisões e tensões com a wiki

1. **Estável vs. volátil é a métrica de Martin.** O `String` tolerado é o caso "concreto e estável" que [[wiki/concepts/metricas-de-acoplamento]] chama de zona de dor; Martin abre exceção para o que é estável e não volátil, e a aula reproduz essa exceção sem usar as métricas.
2. **"Alto nível" de novo no sentido de política.** Como na aula 13, alto nível é distância do detalhe (regra de negócio vs. banco), não do hardware ([[wiki/concepts/alto-nivel-vs-baixo-nivel]]).
3. **Main = composition root.** O "módulo sujo que conhece tudo" é o [[wiki/concepts/composition-root]]; a injeção na criação do caso de uso é [[wiki/concepts/dependency-injection]] por construtor.
4. **Ports e adapters.** A pasta `Ports` em `UseCases` e os adapters em `external` seguem [[wiki/concepts/ports-adapters]] / [[wiki/concepts/hexagonal-architecture]].
5. **Criptografar e descriptografar.** `[external]` Para senhas, o normal é hash (bcrypt, argon2), não criptografia reversível; a aula descreve uma interface com encrypt e decrypt. Ver [[wiki/concepts/criptografia]].

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso; projeto DeWisePad
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 11

## Concepts

- [[wiki/concepts/dependency-inversion-principle]]: o princípio
- [[wiki/concepts/solid]]: o D
- [[wiki/concepts/repository-pattern]]: `NoteRepository`, `UserRepository`
- [[wiki/concepts/adapter-pattern]], [[wiki/concepts/ports-adapters]]: as implementações MongoDB
- [[wiki/concepts/composition-root]], [[wiki/concepts/dependency-injection]], [[wiki/concepts/factory-pattern]]: o main e a factory
- [[wiki/concepts/metricas-de-acoplamento]]: estável vs. volátil
- [[wiki/concepts/alto-nivel-vs-baixo-nivel]]: política vs. detalhe

## Open Questions

- "lá no Java você não tem a classe String" está literal no raw; o sentido é o contrário ("você tem a classe String", concreta). Ver log.
- O nome do projeto aparece como "DeWisePad" na legenda; não confirmado.

## Raw quotes

- "o que a gente tem que evitar ... são dependências de coisas concretas que são voláteis"
- "no módulo que a gente chama de main, que é um módulo sujo, que conhece tudo"
