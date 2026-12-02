---
type: entity
title: "Otávio Lemos"
aliases: ["otavio lemos", "otávio allemos"]
date_created: 2026-08-03
date_updated: 2026-12-02
source_count: 11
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

A partir da aula 5 o curso desce aos "tijolos da arquitetura": a história da computação ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]), os [[wiki/concepts/paradigmas-de-programacao]] como restrições (aula 6), a [[wiki/concepts/programacao-estruturada]] (aula 7) e a OO como controle de dependências (aula 9). A aula 8 é um extra sobre [[wiki/concepts/test-doubles]], fora do livro de Martin. O curso segue os caps. 3 a 5 de *Clean Architecture* de perto; a pasta de transcrições vai até a aula 9.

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
