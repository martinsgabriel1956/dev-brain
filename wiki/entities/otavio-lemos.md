---
type: entity
title: "Otávio Lemos"
aliases: ["otavio lemos", "otávio allemos"]
date_created: 2026-08-03
date_updated: 2026-12-10
source_count: 18
tags: [autor, clean-architecture, typescript, professor, youtube]
skill: tech-mentor-backend
status: stub
---

# Otávio Lemos

Desenvolvedor, pesquisador e professor de computação. Leciona na Universidade Federal de São Paulo (UNIFESP), mestrado e doutorado pela USP, pós-doutorado na University of California, Irvine (UCI). Criador de canal no YouTube sobre desenvolvimento de software, reconhecido pela Microsoft como MVP em 2021.

Autor do livro *Arquitetura Limpa na Prática* (2022), um tutorial que ensina a [[wiki/concepts/clean-architecture]] de Robert C. Martin ([[wiki/entities/uncle-bob]]) por meio de um estudo de caso completo em TypeScript — uma API REST de bloco de notas ("theWisePad"). Diferencial declarado do livro: prover o exemplo de código completo que a obra original de Robert Martin não tem.

## Curso de Arquitetura Limpa (vídeos)

Além do livro, um curso em vídeo de Arquitetura Limpa. A aula 0 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-0-motivando-a-arquitetura-limpa]]) motiva o tema: fazer software funcionar é fácil, fazê-lo fácil de mudar é difícil, e o primeiro corte é separar regras de negócio do domínio das regras de negócio da aplicação, nos moldes de Robert Martin. A fala acompanha de perto a introdução da Parte I de *Clean Architecture*.

### Aulas 5 a 9: os paradigmas

A partir da aula 5 o curso desce aos "tijolos da arquitetura": a história da computação ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]), os [[wiki/concepts/paradigmas-de-programacao]] como restrições (aula 6), a [[wiki/concepts/programacao-estruturada]] (aula 7) e a OO como controle de dependências (aula 9). A aula 8 é um extra sobre [[wiki/concepts/test-doubles]], fora do livro de Martin. O curso segue os caps. 3 a 5 de *Clean Architecture* de perto.

### Aula 10: programação funcional

A aula 10 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]) fecha os três paradigmas com o cap. 6: o exemplo dos quadrados em Java e em Clojure, imutabilidade contra race conditions e deadlocks, e a [[wiki/concepts/segregacao-de-mutabilidade]] descrita sem o nome.

### Aula 11: SOLID

A aula 11 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]) abre a Parte III do livro com um panorama dos cinco princípios [[wiki/concepts/solid]]: tijolos bem feitos ainda fazem bagunça; "classe" como qualquer agrupamento de dados e funções; três objetivos; USENET e o e-mail de Feathers; um parágrafo por princípio, com o SRP ligado à [[wiki/concepts/lei-de-conway]]. As aulas seguintes detalham cada um.

### Aula 12: SRP

A aula 12 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]) detalha o SRP com o cap. 7: as três redações até "responsável por um, e somente um, ator"; a classe `Employee` com CFO, COO e CTO; o bug do `regularHours` ([[wiki/concepts/duplicacao-acidental]]); merges como segundo sintoma; classes separadas sobre `EmployeeData` e um [[wiki/concepts/facade-pattern|Facade]].

### Aula 13: OCP

A aula 13 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]) leva o OCP à arquitetura com o cap. 8: o relatório financeiro que ganha versão impressa, SRP para separar cálculo e apresentação, DIP para orientar as setas, e a [[wiki/concepts/hierarquia-de-protecao]] com o Interactor no topo. O professor acrescenta uma ressalva própria: em sistema simples, o controller pode chamar o caso de uso sem interface.

### Aula 14: LSP

A aula 14 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]) segue o cap. 9: a definição de [[wiki/entities/barbara-liskov]] (1988), `Billing`/`License` como herança que respeita o LSP, `Square` herdando de `Rectangle` como violação, e o agregador de táxis em que a Acme usa `dest` em vez de `destination` na URI REST.

### Aula 15: ISP

A aula 15 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]) segue o cap. 10: `User1`/`User2`/`User3` dependendo de `OPS` inteira, a segregação em `U1Ops`/`U2Ops`/`U3Ops`, e `System S → Framework F → Database D`. Opinião dele: em sistemas médios, não cria uma interface de repositório por caso de uso; só segrega quando as interfaces incham.

### Aula 16: DIP

A aula 16 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]) fecha o SOLID com o cap. 11: depender de abstrações, tolerar o concreto estável (`String`, `Either`) e evitar o concreto volátil. Mostra no próprio projeto (DeWisePad, TypeScript) o caso de uso `CreateNote` dependendo de `NoteRepository`/`UserRepository`, os adapters MongoDB na camada `external` e o módulo main que injeta tudo.

## Key Sources

- [[wiki/sources/arquitetura-limpa-na-pratica]] — livro completo, estudo de caso theWisePad
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-0-motivando-a-arquitetura-limpa]] — aula 0 do curso em vídeo: motivação, regras do domínio vs. da aplicação
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]] — aula 1: rigidez, fragilidade, imobilidade e viscosidade (os sintomas de Martin, sem citar a origem)
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-2-o-que-e-arquitetura-de-software]] — aula 2: arquitetura e design são a mesma coisa (cap. 1 de *Clean Architecture*); estilos arquiteturais à parte
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-3-objetivo-da-arquitetura-limpa]] — aula 3: objetivo da arquitetura (minimizar recursos humanos), estudo de caso com cinco gráficos, fábula da lebre e da tartaruga
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-4-os-dois-valores-do-software]] — aula 4: os dois valores do software (comportamento e estrutura), escopo × formato, exercício dos extremos
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: aula 5: breve história da computação, de Hilbert ao Smalltalk; paradigmas nasceram na ordem funcional → OO → estruturada
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: aula 6: paradigmas como restrições (goto, ponteiro para função, atribuição) e seu mapeamento para a arquitetura
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-7-programacao-estruturada]]: aula 7: programação estruturada, Dijkstra e o goto, testes como falsificação
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-8-dubles-de-teste]]: aula 8 (extra): dublês de teste a partir de "Mocks Aren't Stubs"; mock como único dublê de comportamento
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: aula 9: OO segundo Martin; encapsulamento, herança e polimorfismo em C; inversão de dependência e plugins
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]: aula 10: programação funcional, imutabilidade e concorrência, segregação de mutabilidade
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11: panorama dos princípios SOLID
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: SRP, o exemplo Employee e as soluções
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]: aula 13: OCP no nível de arquitetura, o relatório financeiro
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]: aula 14: LSP da herança à interface REST
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: ISP, interfaces segregadas e o pragmatismo com repositórios
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: aula 16: DIP no projeto DeWisePad
