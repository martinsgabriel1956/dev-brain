---
type: concept
title: "Linux"
aliases: ["distro Linux", "GNU/Linux", "Linux kernel"]
date_created: 2026-07-20
date_updated: 2026-12-16
source_count: 7
tags: [sistema-operacional, linux, servidor, open-source, cs-fundamentals]
skill: cs-fundamentals
status: stub
---

# Linux

Não é um único sistema operacional, mas uma família de sistemas — as distribuições, ou "distros" — construídas em torno do kernel Linux, criado em 1991 por Linus Torvalds como alternativa gratuita e de código aberto ao [[wiki/concepts/unix]] e a sistemas comerciais.

## Vantagens

- Leve e seguro; não exige hardware potente — roda de máquinas antigas a servidores de alto desempenho.
- Amplamente usado em programação, segurança cibernética e administração de servidores (Google, Facebook e NASA citados como usuários de servidores Linux).
- Gratuito e open source.

## Desvantagens

- Barreira de entrada alta para iniciantes — interface distinta de [[wiki/concepts/windows]]/[[wiki/concepts/macos]], forte uso de linha de comando em vez de menus gráficos.
- Baixa compatibilidade nativa com softwares e jogos comerciais, feitos majoritariamente para Windows/Mac.

## Kernel

O Linux é um exemplo canônico de kernel monolítico que suporta módulos carregados dinamicamente (drivers) — ver [[wiki/concepts/kernel]].

## Relação com BSD e Unix

Linux é um clone de [[wiki/concepts/unix]] construído do zero (não deriva de código Unix original), diferente do [[wiki/concepts/bsd]], que é um descendente direto do código-fonte Unix de Berkeley.

## Comandos como Interface de Trabalho (e de Agentes)

Segundo [[wiki/sources/comandos-basicos-linux-todo-dev-precisa-conhecer-galego]], conhecer os comandos básicos de Linux importa por dois motivos práticos: ~90% dos servidores rodam Linux/Unix (operados por [[wiki/concepts/ssh|SSH]] e pipelines de [[wiki/concepts/ci-cd|CI/CD]]), e as [[wiki/concepts/harness|harnesses]] de IA manipulam a máquina rodando esses mesmos comandos nativos. Ver [[wiki/concepts/comandos-basicos-linux]] e [[wiki/concepts/shell-terminal]].

## Programa sem biblioteca, direto no kernel

Em [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]], um executável Linux fala com o [[wiki/concepts/kernel]] só por [[wiki/concepts/syscall|syscalls]], usando `as` e `gcc`, e o status de saída é lido com `echo $?`. O mesmo binário não serve para Windows ou macOS.

## Histórico do shell

[[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]] mostra como buscar, repetir e apagar comandos no Bash, o shell padrão de muitas distribuições: [[wiki/concepts/historico-de-comandos-do-shell]].

## Key Sources

- [[wiki/sources/8-sistemas-operacionais-explicados]] — panorama comparativo de propósito e mercado
- [[wiki/sources/comandos-basicos-linux-todo-dev-precisa-conhecer-galego]] — comandos básicos de shell e por que devs precisam reconhecê-los na era dos agentes
- [[wiki/sources/primeiros-passos-em-assembly-x86-64-linux-hello-world]]: hello world com syscalls do Linux; `echo $?`
- [[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]] — dicas do `history` no Bash

## FrontPUSH, hospedagem aula 05

Em [[wiki/sources/frontpush-hostgator-parte-2-cpanel-recursos-ftp-ssl-email]], "para quem conhece um pouco de Linux", o servidor cru pede `sudo apt-get install mysql-server` no terminal; a hospedagem compartilhada poupa esse passo.

## Key sources (adição 2026-10-14)
- [[wiki/sources/historia-do-front-end-akita-ep4]] — ep. 4 reforça: estudar distros e subir um Nginx
- [[wiki/sources/frontpush-hostgator-parte-2-cpanel-recursos-ftp-ssl-email]]: FrontPUSH, hospedagem aula 05: apt-get no servidor cru

## Suporte a Linux: Rodar Não É Funcionar

Em [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]], o DaVinci Resolve tem versão para Linux, mas "um pouco mais bugadinho": há quem não consiga editar por recursos que quebram. "Uma coisa é rodar, outra coisa é funcionar." É o mesmo problema que o [[wiki/entities/artcraft]] assume ao prometer Windows, macOS e Linux.

## Key sources (adição 2026-12-09)

- [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] — DaVinci Resolve no Linux: rodar não é funcionar
