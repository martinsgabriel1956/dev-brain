---
type: concept
title: "Pipeline de Compilação"
aliases: ["compilation pipeline", "fases do compilador", "GCC phases"]
date_created: 2026-05-02
date_updated: 2026-12-15
source_count: 7
tags: [compilacao, gcc, toolchain, sistemas, assembly]
skill: lang-systems
status: stable
---

# Pipeline de Compilação

O que chamamos de "compilar um programa" é na verdade um pipeline de 4 fases distintas. Compiladores como o GCC expõem cada fase individualmente — é possível entrar ou sair do pipeline em qualquer ponto.

## As 4 Fases (GCC como referência)

```
Código Fonte (.c)
      │
      ▼
┌─────────────────┐
│ 1. Pré-processamento │  → Remove comentários, expande macros,
│    (cpp)         │     resolve #include (copia o conteúdo do header)
└─────────────────┘
      │ (.i — ainda C, mas processado)
      ▼
┌─────────────────┐
│ 2. Compilação    │  → Traduz C pré-processado para assembly
│    (cc1)         │     (instruções legíveis, não código de máquina)
└─────────────────┘
      │ (.s — assembly)
      ▼
┌─────────────────┐
│ 3. Montagem      │  → Traduz assembly para código de máquina (0s e 1s)
│    (as)          │     Resultado: object file — ainda não executável
└─────────────────┘
      │ (.o — object file)
      ▼
┌─────────────────┐
│ 4. Linking       │  → Combina múltiplos object files num executável
│    (ld)          │     Resolve endereços de funções externas
└─────────────────┘
      │ (executável)
```

## Mito Derrubado

Um compilador não converte necessariamente código-fonte direto para código de máquina. Muitos compiladores geram representações intermediárias — assembly, bytecode, ou até outra linguagem. O GCC passa por assembly antes de chegar a código de máquina.

## Plugabilidade

Cada fase é um programa separado e plugável. Isso permite:

- Alimentar o pipeline com um arquivo `.s` (assembly escrito à mão) — o GCC monta e linka normalmente
- Parar o processo numa fase específica (`-S` para parar em assembly, `--save-temps` para ver todos os intermediários)
- Misturar languages: C e Fortran geram object files separados → linker une tudo

## Relevância para Multi-Linguagem

O ponto de encontro entre linguagens é o [[wiki/concepts/object-file]] — formato binário neutro que o linker entende. Linguagens diferentes geram object files compatíveis para a mesma arquitetura, permitindo que o [[wiki/concepts/toolchain]] as combine.

## Relação com o pipeline de front-end (lexer → codegen)

As 4 fases acima (pré-processamento, compilação, montagem, linking) são a visão de **toolchain/CLI** — como o GCC organiza binários separados no disco. Dentro da fase 2 ("Compilação", `cc1`), existe um segundo pipeline, mais granular, que é o que efetivamente traduz C pré-processado em assembly: análise léxica → análise sintática (AST) → análise semântica (tabela de símbolos, checagem de tipos) → representação intermediária (IR) → otimização → geração de código. Ver [[wiki/concepts/compilador]] para o detalhamento desse pipeline interno. Os dois níveis não são concorrentes: o pipeline de 4 fases do GCC é sobre *quais programas rodam e em que ordem*; o pipeline de 6 estágios é sobre *o que acontece dentro do estágio de compilação propriamente dito*.

## Backend plugável via LLVM

Em vez de implementar a fase de otimização/geração de código do zero, uma linguagem pode gerar sua própria representação intermediária (IR) e delegar a partir daí para o [[wiki/entities/llvm]], que cuida de otimização e geração de código nativo para várias arquiteturas. É o mesmo princípio de "cada fase plugável" descrito acima, só que com um backend de terceiros assumindo as fases finais. Rust e Swift usam esse modelo.

## Entrando na fase 3

[[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]] entra no pipeline já no assembly: `as` faz a montagem, e `gcc -nostdlib -o asm asm.o` só liga. O vídeo chama essa última etapa de compilar, mas nenhum código C passa por ali.

## Key Sources

- [[wiki/sources/como-multiplas-linguagens-vivem-num-unico-binario]]
- [[wiki/sources/como-criar-uma-linguagem-de-programacao]] — LLVM como backend plugável; visão do pipeline sob a ótica de quem projeta uma linguagem nova, não só de quem compila C
- [[wiki/sources/como-um-compilador-transforma-codigo-em-instrucoes-de-maquina]] — pipeline interno de 6 estágios (lexer → parser → semântica → IR → otimização → codegen) que roda dentro da fase de "Compilação" deste pipeline de 4 fases
- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: começa na montagem; `gcc` usado só como linker

## Key sources (adição 2026-10-14)
- [[wiki/sources/historia-do-front-end-akita-ep4]] — análogo no front end: [[wiki/concepts/pipeline-de-assets]] e [[wiki/concepts/transpilador]]

## O "gerador de código" do Curso Java COMPLETO

Nelio Alves descreve a compilação de C/C++ em dois passos: compilador (fonte → objeto) e "gerador de código" (objeto → executável, o build). O segundo passo é a fase de **ligação** deste pipeline; "geração de código" na teoria é a última etapa interna do compilador. Na demo do Code::Blocks, `main.cpp` vira `obj/.../main.o` e depois `bin/.../*.exe` ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]], [[wiki/concepts/codigo-fonte-e-codigo-objeto]]).

## Key sources (adição 2026-12-07)

- [[wiki/sources/curso-java-completo-cap-02-02-o-que-e-preciso-para-fazer-um-programa-de-computador]]: gerador de código como quarta necessidade
- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: compilar e "construir" em C++
