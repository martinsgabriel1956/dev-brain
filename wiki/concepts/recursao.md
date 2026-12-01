---
type: concept
title: "Recursão"
aliases: ["recursion", "função recursiva", "chamada recursiva"]
date_created: 2026-06-26
date_updated: 2026-12-01
source_count: 9
tags: [cs-fundamentals, algoritmos, recursao, pilha-de-execucao, dividir-e-conquistar]
skill: cs-fundamentals
status: draft
---

# Recursão

Uma função que **chama ela mesma** para resolver um subproblema menor, até chegar num caso simples o suficiente para responder diretamente.

## Anatomia de toda função recursiva

```python
def fatorial(n):
    if n == 1:          # caso base — para a recursão
        return 1
    return n * fatorial(n - 1)  # caso recursivo — divide o problema
```

Toda recursão tem **obrigatoriamente** duas partes:

| Parte | Papel | Consequência se ausente |
|---|---|---|
| **Caso base** | Condição de parada | Stack overflow — chamadas infinitas |
| **Caso recursivo** | Reduz o problema | Nunca chega ao caso base |

## Como a pilha funciona

Cada chamada recursiva é empilhada na **call stack**. Quando atinge o caso base, as chamadas começam a retornar de baixo para cima:

```
fatorial(5)
  fatorial(4)
    fatorial(3)
      fatorial(2)
        fatorial(1) → retorna 1
      retorna 2×1 = 2
    retorna 3×2 = 6
  retorna 4×6 = 24
retorna 5×24 = 120
```

## Quando usar recursão

- A estrutura do problema é **naturalmente hierárquica** (árvores, grafos, sistema de arquivos)
- O algoritmo se divide em subproblemas **idênticos e menores** (mergesort, quicksort)
- A solução iterativa exigiria gerenciar uma pilha manual

## Riscos

- **Stack overflow**: profundidade muito grande sem tail call optimization → pilha estoura
- **Complexidade oculta**: recursão em árvore pode ser O(2ⁿ) sem memoização
- **Memoização**: salvar resultados já calculados transforma exponencial em linear ([[big-o]])
- **Custo de recriação de estrutura a cada chamada**: uma recursão "óbvia" para percorrer um array (ex: binary search) que fatia/recria um novo sub-array a cada nível é mais cara do que precisa ser — [[wiki/sources/binary-search-em-5-minutos]] usa isso como motivação explícita para preferir [[wiki/concepts/two-pointer|two pointer]] iterativo, que navega os mesmos índices sem nunca copiar o array original

## Trace passo a passo: fatorial e Fibonacci em JavaScript

Dois exemplos canônicos de recursão simples, úteis para visualizar o desenrolar da call stack:

```javascript
function fatorial(n) {
  if (n === 0 || n === 1) return 1;   // caso base
  return n * fatorial(n - 1);         // chamada recursiva
}

function fibonacci(p) {
  if (p === 1) return 0;              // caso base 1
  if (p === 2) return 1;              // caso base 2
  return fibonacci(p - 1) + fibonacci(p - 2); // chamada recursiva
}
```

A Fibonacci recursiva precisa de **dois** casos base (não um) porque cada chamada depende dos **dois** termos anteriores — com um caso base só, `fibonacci(p - 2)` estouraria para índices inválidos antes de a recursão conseguir parar.

**Cuidado com a categoria "recursão é mais lenta":** essa afirmação (comum em introduções ao tema) mistura duas coisas com custo bem diferente. O `fatorial` recursivo acima é O(n) — uma chamada por nível, sem repetição de trabalho. Já o `fibonacci` recursivo ingênuo é O(2ⁿ) — a árvore de chamadas recomputa os mesmos subproblemas repetidamente (`fibonacci(3)` é chamado de novo dentro de `fibonacci(5)` e de `fibonacci(4)`). A correção para esse segundo caso não é "trocar recursão por iteração", é [[wiki/concepts/programacao-dinamica|memoização]] — ver [[wiki/sources/recursao-fatorial-fibonacci-javascript]].

## Recursão e iteração são intercambiáveis (tese de Church-Turing)

A crença de que "recursão é sempre menos eficiente e mais complexa que iteração" mistura uma observação específica de algumas linguagens (Python, por exemplo, não faz [[wiki/concepts/tail-call-optimization|tail call optimization]]) com uma verdade universal que não existe. Pela [[wiki/concepts/church-turing-thesis|tese de Church-Turing]], toda linguagem de programação de uso geral é Turing-completa — o que implica que **todo algoritmo recursivo pode ser convertido em iterativo, e vice-versa**, sem perda de poder computacional. A diferença real está em **quem administra a estrutura de suporte**: numa recursão "crua", o compilador/runtime empilha e desempilha frames na [[wiki/concepts/pilha|call stack]] automaticamente via `call`/`return`; numa versão iterativa, o próprio programador aloca e administra essa estrutura (um array, uma lista usada como stack). Em assembly, isso fica visível: uma chamada recursiva vira uma instrução `call`, uma iteração de for loop vira um `jump` de volta ao topo do loop — ambos são controle de fluxo, mas só o `call` administra a stack — ver [[wiki/sources/recursao-vs-iteracao-call-stack-tail-call-optimization]].

Isso não significa que a escolha seja indiferente na prática: [[wiki/concepts/tail-call-optimization|TCO]] só existe em algumas linguagens (Kotlin/Scala com `tailrec` explícito, C com otimização de compilador), não existe em Python, e só se aplica quando a chamada recursiva é a **última** operação da função (uma *tail call* de fato — não é o caso do `fatorial` recursivo "ingênuo", onde ainda falta multiplicar por `n` depois do retorno).

## Recursão vs. iteração com ponteiros

Nem todo problema "naturalmente recursivo" precisa de recursão de fato — binary search é recursivo na estrutura do raciocínio ("resolva no sub-array menor"), mas a implementação mais barata dispensa a chamada recursiva e a cópia de array, substituindo por dois índices que se movem sobre a mesma estrutura ([[wiki/concepts/two-pointer]]).

## Onde aparece

- Percorrer [[arvore]] (DFS, BFS recursivo) — ver [[wiki/concepts/algoritmos-de-grafo]] para o mecanismo completo de backtrack do DFS
- [[wiki/concepts/algoritmos-de-ordenacao|Algoritmos de ordenação]] (mergesort, quicksort)
- Fractais e geração procedural
- Sistema de arquivos (diretórios dentro de diretórios)
- Backtracking (sudoku, N-rainhas)
- Dynamic Programming com memoização

## Relação com outros conceitos

- [[big-o]] — análise de complexidade recursiva usa relação de recorrência (ex: T(n) = 2T(n/2) + O(n) → O(n log n) para mergesort)
- [[arvore]] — árvore é a estrutura recursiva por excelência; percorrer uma árvore sem recursão é mais difícil
- [[abstracao]] — recursão é uma abstração: o problema de tamanho n é expresso em termos do mesmo problema de tamanho n-1
- [[wiki/concepts/two-pointer]] — alternativa iterativa que dispensa recursão e cópia de estrutura em problemas de array
- [[wiki/concepts/church-turing-thesis]] — base formal de por que toda recursão é conversível em iteração
- [[wiki/concepts/tail-call-optimization]] — mecanismo de compilador que elimina o crescimento da call stack quando a chamada recursiva é a última operação da função

## No JavaScript Ninja, semana 21, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout]], recursão é "fazer com que um método ou uma função chame ela própria", com "duas premissas": invocar a si mesma e "ter alguma forma de parar" (um `if` quando o contador passa de 10). A aula usa um `setTimeout` recursivo; sem o timer, diz, a thread trava por falta de memória. Verificado no Node 22: a recursão direta lança `RangeError: Maximum call stack size exceeded` quase na hora, e o `setTimeout` recursivo não cresce a pilha (cada volta começa numa task nova), então é reagendamento, não recursão no sentido da pilha. Ver [[wiki/concepts/settimeout-e-setinterval]].

## No JavaScript Ninja, semana 21, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]], a vantagem do `setTimeout` recursivo sobre o `setInterval` é que a próxima volta só é agendada "depois que essa função também já executou"; o `return` do caso base impede o próximo agendamento, enquanto no `setInterval` "não adianta colocar o if" e só o `clearInterval` para.

## Key sources

- [[wiki/sources/10-conceitos-fundamentais-computacao]]
- [[wiki/sources/9-algoritmos-que-todo-programador-deveria-saber]]
- [[wiki/sources/binary-search-em-5-minutos]] — motivação explícita para trocar recursão com recriação de array por two pointer iterativo
- [[wiki/sources/recursao-fatorial-fibonacci-javascript]] — trace passo a passo de fatorial e Fibonacci recursivos em JavaScript, caso base vs. chamada recursiva
- [[wiki/sources/algoritmos-de-ordenacao-bubble-insertion-selection-merge-quicksort-heapsort]] — Merge Sort e Quicksort como exemplos canônicos de dividir-para-conquistar recursivo, com trace numérico completo de divisão e (no Merge Sort) remontagem
- [[wiki/sources/recursao-vs-iteracao-call-stack-tail-call-optimization]] — por que "recursão é mais lenta" é específico de linguagens sem TCO, não universal; conversão de fatorial recursivo em iterativo com stack manual; leitura de assembly (`call` vs. `jump`); tese de Church-Turing como base formal da equivalência recursão/iteração
- [[wiki/sources/ordenacao-selection-quicksort-bubble-sort-live-coding]] — Quicksort como recursão "inteligente": caso base `len(array) < 2`, cada chamada recebe um subarray menor; distinção Quicksort (recursivo) × Bubble Sort (dois loops iterativos); ver [[wiki/concepts/quicksort]] e [[wiki/concepts/dividir-para-conquistar]]
- [[wiki/sources/javascript-ninja-settimeout]]: JavaScript Ninja, semana 21, vídeo 02: duas premissas da recursão; setTimeout recursivo não usa a pilha
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: JavaScript Ninja, semana 21, vídeo 03: caso base do setTimeout recursivo × clearInterval
