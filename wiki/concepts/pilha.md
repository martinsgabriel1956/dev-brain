---
type: concept
title: "Pilha (Stack)"
aliases: ["stack", "LIFO", "call stack"]
date_created: 2026-06-01
date_updated: 2026-11-30
source_count: 6
tags: [cs-fundamentals, estruturas-de-dados, pilha, stack, lifo]
skill: cs-fundamentals
status: draft
---

# Pilha (Stack)

Estrutura de dados **LIFO** — *Last In, First Out*: o último elemento a entrar é o primeiro a sair. Inserção e remoção ocorrem sempre no topo (*push* e *pop*).

## Operações e Complexidade

| Operação | Complexidade |
|---|---|
| Push (inserir no topo) | O(1) |
| Pop (remover do topo) | O(1) |
| Peek (ver o topo sem remover) | O(1) |
| Busca por valor | O(n) |

## Analogia

Uma pilha de pratos. Você coloca o novo prato em cima e é o primeiro a ser retirado. Nunca vai buscar o prato do fundo.

## Onde Aparece na Prática

- **Ctrl+Z (undo)**: a última modificação é a primeira a ser desfeita
- **Call stack**: quando `funcaoA` chama `funcaoB`, o frame de `funcaoB` vai para o topo — e é o primeiro a ser resolvido. Exemplo concreto: em `fatorial(5)` recursivo, cada chamada empilha um frame pendente (`5 × fatorial(4)`, `4 × fatorial(3)`...) até `fatorial(1)` retornar — daí os frames se resolvem de cima para baixo, na ordem inversa em que foram empilhados (LIFO) — ver [[wiki/sources/recursao-fatorial-fibonacci-javascript]]
- **Avaliação de expressões matemáticas**: parsers usam pilha para respeitar precedência de operadores
- **Histórico de navegação**: botão "voltar" remove o item do topo da pilha de páginas visitadas
- **DFS** (Busca em Profundidade em grafos): usa pilha (ou recursão, que usa a call stack) internamente

## Quando Usar

- O elemento mais recente tem prioridade de processamento
- Você precisa de desfazer operações (undo/redo)
- Você precisa rastrear estado aninhado (chamadas de função, tags XML)

## A call stack não é mágica — é só uma estrutura de dados

A call stack usada por chamadas de função é administrada automaticamente pelo compilador/runtime, mas isso não a torna especial: é uma pilha comum, e nada impede um programador de alocar e administrar a sua própria stack manualmente (ex.: uma lista usada com `append`/`pop`) para substituir uma recursão por uma versão iterativa equivalente. Em assembly, a diferença fica visível: uma chamada recursiva compila para uma instrução `call` (que empilha um frame na stack), enquanto uma iteração de for loop compila para um `jump` de volta ao topo do loop (sem tocar a stack) — ver [[wiki/sources/recursao-vs-iteracao-call-stack-tail-call-optimization]]. Ver [[wiki/concepts/tail-call-optimization]] para o caso em que o compilador consegue eliminar esse empilhamento por completo.

## Relação com outros conceitos

- [[fila]] — estrutura inversa: FIFO em vez de LIFO
- [[excecao-vs-erro]] — stack trace é a representação da call stack no momento da exceção
- [[wiki/concepts/tail-call-optimization]] — otimização que evita o crescimento da call stack em certas recursões

## Stack na GPU

[[wiki/sources/por-que-cpus-nao-evoluem-como-antes-power-wall-gpus]] afirma que na [[wiki/concepts/gpu]] não existe stack, nem push e pop. Como afirmação absoluta, é exagero. [external] [Respostas de fórum da NVIDIA](https://forums.developer.nvidia.com/t/does-cuda-support-recursion/37139) indicam recursão em CUDA desde a versão 3.1, com stack por thread configurável e restrição nos kernels `__global__`. As fontes são antigas, e o guia atual não pôde ser conferido nesse ponto.

## Call stack no Node (JStack)

Em [[wiki/sources/jstack-como-funciona-o-nodejs]], `printDouble(2)` empilha `printDouble`, `double` e `multiply`, que saem na ordem inversa: "a primeira função que entra é a última a sair". O Node tem uma call stack por thread de JavaScript, por isso "apenas uma coisa por vez". Ver [[wiki/concepts/event-loop-performance-js]].

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], `push` e `pop` no fim de um array formam a pilha (LIFO) do JavaScript: O(1) amortizado. `unshift` e `shift` fazem o mesmo no começo, mas `[external]` pela especificação movem todos os índices (O(n)).

## Key sources

- [[wiki/sources/estruturas-de-dados-pratica-array-hashmap-fila-pilha-arvore]]
- [[wiki/sources/recursao-fatorial-fibonacci-javascript]] — trace passo a passo do desenrolar da call stack em fatorial e Fibonacci recursivos
- [[wiki/sources/recursao-vs-iteracao-call-stack-tail-call-optimization]] — call stack como estrutura de dados alocável manualmente; leitura de assembly (`call` vs. `jump`)
- [[wiki/sources/por-que-cpus-nao-evoluem-como-antes-power-wall-gpus]] — alegação de que GPU não tem stack, com ressalva
- [[wiki/sources/jstack-como-funciona-o-nodejs]]: call stack com printDouble/double/multiply; uma stack = single thread
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: push e pop como pilha em array JS
