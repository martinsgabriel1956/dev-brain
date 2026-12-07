---
type: source
title: "Linguagem de programação, léxica, sintática (Curso Java COMPLETO, cap. 02, aula 03)"
aliases: ["Nelio Alves cap 02 aula 03", "léxica e sintática Nelio"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 0
tags: [linguagem-de-programacao, analise-lexica, analise-sintatica, compilador, curso, java, linguagem-c, lang-managed]
skill: cs-fundamentals
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica.md"
source_url: ""
author: "Nelio Alves"
date_published: ""
date_ingested: 2026-12-07
---

# Linguagem de programação, léxica, sintática (Curso Java COMPLETO, cap. 02, aula 03)

## TL;DR

[[wiki/concepts/linguagem-de-programacao]] é "um conjunto de regras lexicais e sintáticas para se escrever programas". Léxica é ortografia (palavras isoladas): "cachorro" × "caxorro", `main` × `maim`. Sintática é gramática (a sentença como um todo): "a cachorro está com fome" tem cada palavra certa e erro de concordância; `x = + 2 y;` tem cada token certo na ordem errada. Depois, o mesmo programa de média de dois números em [[wiki/concepts/linguagem-c|C]], C++, C# e [[wiki/entities/java]]: mesma lógica, regras de escrita diferentes.

## Key Claims

- Léxico diz respeito à ortografia; sintático, à gramática, "os mesmos que nós aprendemos lá na escola".
- Linguagens no mercado: C, Pascal, C++, Java, C#, Python, PHP, JavaScript (o slide acrescenta Ruby).
- Os quatro programas "são muito similares porque obedecem à mesma lógica"; muda só a regra léxica e sintática de cada linguagem.

## Entities

- [[wiki/entities/nelio-alves]], [[wiki/entities/curso-java-completo-nelio-alves]], [[wiki/entities/java]], [[wiki/entities/php]], [[wiki/entities/javascript]]

## Concepts

- [[wiki/concepts/linguagem-de-programacao]], [[wiki/concepts/compilador]], [[wiki/concepts/linguagem-c]], [[wiki/concepts/logica-de-programacao]]

## Precisões e tensões com a wiki

- **`maim` não é erro léxico:** o lexer só quebra caracteres em tokens `[skill: cs-fundamentals]`, e `maim` é um identificador válido. O compilador C aceita `int maim()`; o erro aparece no **linker** ("undefined reference to `main`"). Em Java compila, e a falha vem ao rodar (a JVM não acha o método `main`) `[external]`. Erro léxico de verdade é caractere inválido, string sem fechar ou número malformado como `1.2.3`. Ver [[wiki/concepts/compilador]].
- **Falta a análise semântica:** o pipeline tem uma terceira fase, depois do parser, que verifica tipos e resolve nomes `[skill: cs-fundamentals]`. `int x = "texto";` passa no lexer e no parser e cai ali. O "a cachorro" da aula, um erro de concordância, está mais perto de um erro de tipo (semântico) do que de um erro de ordem; o `x = + 2 y;` é que é o erro sintático puro.
- **Concorda com a wiki:** a "lógica igual, sintaxe diferente" é a mesma tese de [[wiki/concepts/logica-de-programacao]] e de [[wiki/sources/o-que-e-um-algoritmo-propriedades-pseudocodigo-sistemas-de-recomendacao]] (a linguagem como ferramenta de tradução da lógica). As regras léxicas de JavaScript estão em [[wiki/sources/javascript-ninja-estrutura-lexica]].
- **Detalhe dos códigos (slides):** o Java usa `Scanner` e `System.out.println("Media = " + media)`, que imprime `4.5`; o C usa `%.1f`. O C# usa `double.Parse`, que depende da cultura do sistema: num Windows em pt-BR, "4.5" digitado vira 45 `[external]`.

## Continuação

- [[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]
