---
type: concept
title: "Alavancagem no Design (Pontos de Alavancagem)"
aliases: ["ponto de alavancagem", "pontos de alavancagem", "leverage point", "leverage", "alavancagem cognitiva"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [design, ousterhout, decidir-o-que-importa, invariante, interface, abstracao]
skill: tech-mentor-backend
status: draft
---

# Alavancagem no Design (Pontos de Alavancagem)

## TL;DR

Ponto de alavancagem é onde resolver um problema resolve vários, ou onde entender uma informação explica muitas outras. É a heurística de [[wiki/entities/john-ousterhout]] para [[wiki/concepts/decidir-o-que-importa]] (*A Philosophy of Software Design*, 21.1): o que tem alavancagem importa, e o design deve se organizar em torno disso.

## Os dois tipos

- **Alavancagem de solução:** uma peça resolve muitos problemas. A interface genérica de texto da 6.2 (inserir e excluir intervalos) atende o `backspace`, o *delete*, a seleção e o que vier; o método `backspace` atende um caso. Para a classe de texto, não importa de onde veio a chamada, só que um trecho precisa sair. Ver [[wiki/concepts/modulo-de-proposito-geral]].
- **Alavancagem de compreensão:** um fato explica muitos comportamentos. Uma invariante, conhecida, deixa prever como a variável ou estrutura se comporta em qualquer situação sem checar caso a caso ([[wiki/concepts/precondicao-poscondicao-invariante]]).

## O mesmo fio no livro

O termo reaparece em vários capítulos de Ousterhout, sempre com o mesmo sentido:

- **Cap. 17:** consistência dá **alavancagem cognitiva**: aprendido um lugar, os outros que seguem a mesma convenção se entendem na hora ([[wiki/concepts/consistencia-no-design-de-software]]).
- **Cap. 19:** herança de interface é alavanca contra a complexidade: o que se aprende usando a interface num caso (E/S em arquivo) serve no outro (E/S em soquete).
- **Cap. 21.3:** a centralidade é alavancagem em escala: a interface de *drivers* de um sistema operacional determina a estrutura de centenas ou milhares de *drivers*.

## Como usar

1. Diante de uma decisão, pergunte que escolha resolve mais problemas ou explica mais coisas. Essa é a que importa.
2. Ponha o ponto de alavancagem em destaque: na interface, no nome, na documentação (21.3).
3. Desconfie de métodos que resolvem um caso só. Costumam ser o sinal de que o ponto de alavancagem não foi achado (cap. 6).

## Relação com outros conceitos

- [[wiki/concepts/decidir-o-que-importa]]: alavancagem é o critério para decidir.
- [[wiki/concepts/modulo-profundo]]: um módulo profundo é alavancagem de solução: muita funcionalidade por pouca interface.
- [[wiki/concepts/carga-cognitiva]]: alavancagem de compreensão reduz a carga cognitiva, porque menos fatos explicam mais.

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — 21.1: pontos de alavancagem; a interface de texto da 6.2 e a invariante como exemplos
