---
type: concept
title: "Hardware e software"
aliases: ["hardware", "software", "parte física e parte lógica"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 3
tags: [hardware, software, fundamentos, computador]
skill: cs-fundamentals
status: stub
---

# Hardware e software

Um computador tem duas partes ([[wiki/sources/curso-java-completo-cap-02-01-algoritmo-automacao-programa-de-computador]]):

- **Hardware:** a parte física, a máquina em si (carcaça, teclado, tela, componentes eletrônicos).
- **Software:** a parte lógica, os programas. Categorias: sistema operacional (Windows, Linux...), aplicativos (escritório, câmera, navegador), jogos, utilitários (antivírus, compactador).

## Programa como algoritmo

"Um programa de computador é um caso particular de [[wiki/concepts/algoritmo]] que é executado pelo computador." O computador é, então, uma máquina de [[wiki/concepts/automacao]] de algoritmos computacionais.

## Camadas de execução

O software não fala direto com o hardware: o executável roda sobre o sistema operacional, que roda sobre o hardware; interpretadores e máquinas virtuais entram como mais uma camada ([[wiki/concepts/modelos-de-execucao]], [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]).

## Relações

- [[wiki/concepts/alto-nivel-vs-baixo-nivel]]: quanto o código se afasta do hardware.
- [[wiki/concepts/interrupcao-de-hardware]]: um ponto de contato entre as duas partes.

## Key sources

- [[wiki/sources/curso-java-completo-cap-02-01-algoritmo-automacao-programa-de-computador]]
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]

## Na aula de hardware do CS50 Understanding Technology

Malan fecha a parte teórica dizendo que é a interseção de hardware e software que torna os computadores tão poderosos. O exemplo é o [[wiki/concepts/driver-de-dispositivo]]: o [[wiki/concepts/sistema-operacional]] aprende a falar com hardware novo trocando só um pedaço de software. ([[wiki/sources/cs50-understanding-technology-hardware]])

## Key sources (adição 2026-12-07)

- [[wiki/sources/cs50-understanding-technology-hardware]]: drivers como ponto de encontro
