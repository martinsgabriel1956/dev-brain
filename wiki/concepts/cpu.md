---
type: concept
title: "CPU (Unidade Central de Processamento)"
aliases: ["CPU", "processador", "unidade central de processamento", "central processing unit"]
date_created: 2026-12-07
date_updated: 2026-12-07
source_count: 1
tags: [hardware, cpu, cs-fundamentals, processador]
skill: cs-fundamentals
status: stub
---

# CPU (Unidade Central de Processamento)

O "cérebro" do computador: o chip que executa as instruções (somar, subtrair, multiplicar, dividir, carregar da memória, salvar na memória). Encaixa num soquete da placa-mãe pelos pinos dourados e precisa de dissipador e ventoinha porque esquenta ([[wiki/sources/cs50-understanding-technology-hardware]]).

## Núcleos

Uma CPU tem um ou mais núcleos, e cada um é a unidade que executa de fato. Dois núcleos fazem literalmente duas coisas ao mesmo tempo. Ver [[wiki/concepts/multicore]] e, para os núcleos lógicos, [[wiki/concepts/hyper-threading]]. Na máquina Windows da aula: 1 soquete, 2 núcleos, 4 processadores lógicos.

## Clock: o que GHz mede

A aula diz que 1 GHz é "1 bilhão de coisas por segundo". Na verdade, GHz mede ciclos de clock por segundo. Quantas instruções terminam por ciclo (IPC) depende da [[wiki/concepts/microarquitetura]], e uma operação como "imprimir na tela" leva milhares de instruções e passa pelo [[wiki/concepts/sistema-operacional]]. Comparar CPUs só pelo GHz engana (inferência da wiki). O turbo/burst (1,94 GHz anunciada como 2 GHz, chegando a 2,81 GHz) gasta mais energia e gera mais calor por um tempo.

## A CPU espera pela memória

A CPU só calcula sobre valores nos [[wiki/concepts/arquitetura-de-computadores|registradores]]. Todo o resto chega pela [[wiki/concepts/hierarquia-de-memoria]], cujo objetivo é que ela nunca fique parada esperando dados.

## Sistema em um chip (SoC)

Em tablets, consoles e no Raspberry Pi, a CPU vem junto de outros componentes num único chip, em vez de ir sozinha numa placa-mãe.

## Relações

- [[wiki/concepts/transistor]]: a CPU é feita de bilhões deles.
- [[wiki/concepts/arquitetura-de-computadores]]: von Neumann, pipeline, registradores.
- [[wiki/concepts/cpu-profiling]]: medir onde o tempo de CPU vai.

## Key sources

- [[wiki/sources/cs50-understanding-technology-hardware]]: CPU, núcleos, hyper-threading, GHz e turbo lidos no Gerenciador de Tarefas e no System Profiler.
