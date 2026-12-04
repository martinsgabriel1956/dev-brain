---
type: concept
title: "Garbage collection em JavaScript"
aliases: ["garbage collector", "coletor de lixo", "GC JavaScript", "memory leak JavaScript", "vazamento de memória", "mark-and-sweep", "alcançabilidade"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 2
tags: [javascript, memoria, garbage-collection, memory-leak, escopo-global, v8]
skill: lang-dynamic
status: stub
---

# Garbage collection em JavaScript

JavaScript não tem `free`: o motor libera sozinho a memória de objetos que o programa não consegue mais alcançar. O critério é **alcançabilidade**: a partir das raízes (objeto global, pilha de chamadas, closures ativas), o coletor marca o que é alcançável e libera o resto (mark-and-sweep) `[external]`. O V8 divide o heap em gerações, coletando o espaço novo com frequência e o antigo com menos (skill lang-dynamic, `references/nodejs-diagnostics.md`).

## Memory leak

Objeto que não é mais necessário mas continua referenciado nunca é coletado. As causas comuns, segundo a skill: listeners não removidos, closures segurando dados grandes, caches sem limite, timers não limpos. Detecta-se comparando dois heap snapshots no DevTools.

## No JavaScript Ninja

Em [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]] (semana 4), o global já aparecia como desperdício de memória. Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]] (aula bônus), [[wiki/entities/fernando-daciuk|Fernando Daciuk]] fecha o argumento: objeto local some quando o escopo termina; `window.b = b` fica enquanto a página existir, e acumular isso é *memory leak*, "a verdadeira ideia por trás de você nunca utilizar variáveis globais" ([[wiki/concepts/poluicao-do-escopo-global]]).

Precisões: local não garante coleta (se escapou por closure ou listener, continua vivo); global não é leak sozinho, leak é o que cresce sem querer; e o V8 reaproveita a memória no próprio heap em vez de devolvê-la sempre ao sistema operacional `[external]`.

## Related

- [[wiki/concepts/valor-e-referencia-javascript]]: o GC olha referências, e duas variáveis podem segurar o mesmo objeto.
- [[wiki/concepts/clr-e-garbage-collector]]: o equivalente no .NET.
- [[wiki/concepts/ponteiros-cpp-stack-heap-raii]]: linguagens com e sem GC.

## Key sources

- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: objeto no window nunca é coletado; memory leak
- [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]]: JavaScript Ninja, semana 4, vídeo 03: global e memória
