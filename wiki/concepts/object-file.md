---
type: concept
title: "Object File"
aliases: ["arquivo objeto", ".o file", "object code"]
date_created: 2026-05-02
date_updated: 2026-12-15
source_count: 2
tags: [compilacao, linking, sistemas]
skill: lang-systems
status: stable
---

# Object File

Produto da fase de montagem no [[wiki/concepts/pipeline-de-compilacao]]. Contém código de máquina para as funções do arquivo-fonte, mas **ainda não é executável** — os endereços finais das funções ainda não foram resolvidos.

## O que contém

- Código de máquina das funções definidas no arquivo
- Tabela de símbolos (nomes de funções e variáveis exportadas/importadas)
- Referências não resolvidas para funções externas (ex: `printf` da stdlib)
- Metadados de debug (quando compilado com `-g`)

## Por que não é executável ainda

O linker precisa resolver dois problemas:

1. **Endereços:** onde cada função ficará no binário final (determinado só quando todos os object files são combinados)
2. **Referências externas:** funções como `printf` vivem em outra biblioteca — o linker localiza e conecta

## Extensões

- Unix/Linux: `.o`
- Windows: `.obj`
- Bibliotecas estáticas são coleções de object files: `.a` (Unix) / `.lib` (Windows)

## Ponto de Interoperabilidade

O object file é o **formato neutro** que permite múltiplas linguagens coexistirem. C, Rust, Fortran e assembly escrito à mão todos geram object files para a mesma arquitetura. O [[wiki/concepts/static-linking]] e [[wiki/concepts/dynamic-linking]] operam sobre esses arquivos.

## Do `.s` ao `.o` à mão

Em [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]], `as asm.s -o asm.o` gera um object file com conteúdo até quando o fonte está vazio: há cabeçalho e metadados. O símbolo `_start` precisa de `.global` para o linker enxergá-lo. Na hora de ligar, `_start` duplicado e endereço absoluto num executável PIE ([[wiki/concepts/aslr-e-pie]]) são erros do linker, não do montador.

## Key Sources

- [[wiki/sources/como-multiplas-linguagens-vivem-num-unico-binario]]
- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: `as` gera o `.o`; `.global _start`; erros que só aparecem no link
