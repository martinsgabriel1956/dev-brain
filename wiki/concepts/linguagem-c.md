---
type: concept
title: "Linguagem C"
aliases: ["C", "C language", "linguagem C como fundação"]
date_created: 2026-08-13
date_updated: 2026-12-07
source_count: 8
tags: [cs-fundamentals, lang-systems, linguagens, aprendizado, fundamentos, performance, baixo-nivel]
skill: cs-fundamentals
status: stub
---

# Linguagem C

Linguagem procedural de baixo nível, criada nos anos 1970, que ocupa um lugar único no ensino de computação: é **o mais perto do hardware que se chega mantendo sintaxe parecida com inglês**, antes de descer para assembly e, abaixo dele, para zeros e uns.

## Por que C é uma boa fundação pedagógica

Segundo [[wiki/entities/david-malan]] em [[wiki/sources/por-que-comecar-com-c-em-2026-cs50-david-malan]], C equilibra dois lados:

- **Abstrações legíveis** sobre primitivas de baixo nível — os construtos fundamentais que hoje são comuns a quase toda linguagem: loops, condicionais, funções, variáveis, valores de retorno.
- **Linguagem pequena, biblioteca padrão enxuta.** Sem baixar bibliotecas de terceiros, quase tudo o que você quiser precisa ser construído por você mesmo.

Essa ausência de estruturas prontas é a **feature pedagógica**, não um defeito: diferente de Java/C++ com STL, em C você não instancia uma hash table — você a constrói. Isso força o entendimento de baixo para cima (ver [[wiki/concepts/fundacao-tecnica]]) e o raciocínio por [[wiki/concepts/primeiros-principios]]. No [[wiki/concepts/cs50|CS50]], é em C que os alunos escrevem, na semana 5, suas próprias [[wiki/concepts/algoritmos-e-estruturas-de-dados|estruturas de dados]] (listas ligadas, hash tables, tries, árvores, pilhas, filas).

## Andaime para linguagens de alto nível

A hash table de dezenas de linhas escrita em C na semana 5 do CS50 vira um dicionário de **uma linha** em Python na semana 6. Quem passou pela implementação em C entende o que a abstração de alto nível esconde — ver [[wiki/concepts/abstracao]]. Quem aprende só pela linguagem de alto nível "nunca chega a entender o que está acontecendo por baixo do capô".

## Relevância prática

C ainda figura no topo dos rankings de onipresença de linguagens (número 1 ou 2 em alguns, ano após ano) por ser **altamente performática**, ainda que mais difícil de escrever que linguagens modernas. Mas seu valor no ensino não está no uso diário: Malan usa C só ~5 semanas por ano. O valor está nos princípios extraídos dela — a distinção "[[wiki/concepts/sintaxe-vs-conhecimento-perene|não precisar usar ≠ não precisar saber]]".

## C como pré-requisito obrigatório para baixo nível em geral

Em [[wiki/sources/guia-programacao-baixo-nivel-c-arquitetura-so-embarcados]], a defesa de C vai além do valor pedagógico: é apresentada como **exigência prática** para qualquer projeto real de baixo nível, não apenas como andaime de ensino. "Você não vai trabalhar num projeto de baixo nível sem saber C" — mesmo quem usa Rust, Zig ou C++ no dia a dia precisa dominar C (ponteiros, ponteiros de função, arrays, alocação de memória), porque é a base da maioria dos cursos, materiais e sistemas (kernels, drivers) da área. A fonte recomenda C como primeira linguagem de estudo antes de avançar para [[wiki/concepts/arquitetura-de-computadores]], [[wiki/concepts/sistemas-operacionais]] e [[wiki/concepts/sistemas-embarcados]].

## Relações

- [[wiki/concepts/ponteiros-cpp-stack-heap-raii]] — ponteiros e stack vs. heap, conceitos que C expõe crus
- [[wiki/concepts/rust-fundamentos]] — alternativa moderna que tenta ensinar os mesmos primeiros princípios com memória segura (ownership/borrowing)
- [[wiki/concepts/gerenciamento-de-memoria]] — manual (C), garbage collector ou ownership

## C na era da IA (tese de opinião)

Em [[wiki/sources/c-linguagem-do-futuro-na-era-da-ia-bora-tomar-cafe]], um artigo defende que C "volta a ser o rei" quando a IA escreve o código: zero overhead, binários mínimos, controle de hardware. Detalhes e contrapontos (segurança, janela de contexto, humanos que revisam) em [[wiki/concepts/c-como-linguagem-alvo-de-codigo-gerado-por-ia]]; dificuldades humanas em [[wiki/concepts/aritmetica-de-ponteiros]].

## Key sources

- [[wiki/sources/por-que-comecar-com-c-em-2026-cs50-david-malan]] — C como fundação pedagógica; construir as próprias estruturas de dados; andaime para Python
- [[wiki/sources/guia-programacao-baixo-nivel-c-arquitetura-so-embarcados]] — C como exigência prática (não só pedagógica) para qualquer projeto de baixo nível
- [[wiki/sources/c-linguagem-do-futuro-na-era-da-ia-bora-tomar-cafe]] — tese de opinião: C como linguagem-alvo de código gerado por IA
- [[wiki/sources/c-linguagem-do-futuro-ia-assembly-opcode-safe-source-ricardo-albuquerque]] — segunda leitura do mesmo tweet: C como ponto de equilíbrio entre desempenho e legibilidade (legível por muitos, ao contrário de assembly)

## Key sources (adição 2026-10-14)

- [[wiki/sources/por-que-c-e-alto-nivel-abstracao-portabilidade-hardware]] — por que C é "alto nível" para quem é de baixo nível: abstrai a arquitetura e ganha portabilidade ([[wiki/concepts/alto-nivel-vs-baixo-nivel]], [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]], [[wiki/concepts/comportamento-indefinido]])
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]: C como prova de que encapsulamento, herança e polimorfismo existiam antes da OO

## No Curso Java COMPLETO (Nelio Alves)

C abre a comparação do programa da média (`scanf("%lf", &x)`, `printf("Media = %.1f\n", media)`) e é o exemplo típico de compilação: fonte → objeto → executável específico do sistema operacional ([[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]], [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]). Em C, digitar `maim` no lugar de `main` compila e só falha na ligação.

## Key sources (adição 2026-12-07)

- [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]: programa da média em C
- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: C e C++ como linguagens compiladas
