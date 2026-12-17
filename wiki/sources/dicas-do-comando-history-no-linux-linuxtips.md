---
type: source
title: "Dicas do comando history no Linux (LINUXtips)"
aliases: ["dicas do history", "history do Bash LINUXtips", "Jefferson você tinha razão"]
date_created: 2026-12-16
date_updated: 2026-12-16
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/dicas-do-comando-history-no-linux-linuxtips.md
source_url: ""
author: "[[wiki/entities/jeferson-fernando]]"
date_published: ""
date_ingested: 2026-12-16
source_count: 0
tags: [linux, bash, shell, history, produtividade, terminal, linha-de-comando]
skill: tech-mentor-infra
status: draft
---

# Dicas do comando history no Linux (LINUXtips)

## TL;DR

[[wiki/entities/jeferson-fernando]], do [[wiki/entities/linuxtips]], mostra como parar de caçar comando antigo com a seta para cima. São três blocos: **achar e repetir** (`history | grep`, `!n`, `!texto`, `!!`, Ctrl+R), **reaproveitar pedaços** do comando anterior (`!^`, `!$`, `!*`, `!cp:2`, `^errado^certo`), e **administrar o histórico** (`history -d`, `history -c`, `~/.bash_history`, `HISTTIMEFORMAT`). Os dois primeiros viraram [[wiki/concepts/expansao-de-historico]]; o terceiro, [[wiki/concepts/historico-de-comandos-do-shell]].

Ressalva principal: `history -c` sozinho **não limpa o arquivo**. Os comandos antigos continuam em `~/.bash_history` e voltam na próxima sessão.

## Key Claims

| Recurso | O que faz | Testado |
|---|---|---|
| `history \| grep vim` | filtra o histórico; cada linha traz o número do comando | sim |
| `!408` | executa o comando de número 408 | sim |
| `!408:p` | mostra o comando sem executar | sim |
| Ctrl+R | busca reversa; repetir a tecla vai para os mais antigos | não (interativo) |
| `!df` | executa o último comando que **começa** com `df` | sim |
| `!!` | repete o último comando | sim |
| `!^` | primeiro argumento do último comando | sim |
| `!$` | último argumento do último comando | sim |
| `!*` | todos os argumentos do último comando | sim |
| `!cp:2` | segundo argumento do último `cp` | sim |
| `!cp:*` | todos os argumentos do último `cp` | sim |
| `^gep^grep` | corrige e reexecuta o último comando | sim |
| `history -d 430` | apaga uma entrada | sim |
| `history -c` | limpa a lista da sessão | sim |
| `HISTTIMEFORMAT="%F \| %T "` | mostra data e hora | sim |

Testes em Bash 5.3.9, com diretório home isolado.

- **Use `:p` quando não souber o que o número guarda.** No vídeo, o comando 400 era um `reboot`: sem o `:p`, a máquina teria reiniciado no meio da gravação. → [[wiki/concepts/expansao-de-historico]]
- **O histórico guarda o comando já expandido**, não o atalho: depois de `!402` aparece `df -h`. → [[wiki/concepts/expansao-de-historico]]
- **A forma que ele mais usa é `!cp:2`**, porque dispensa que o comando seja o último. O ganho aparece com caminhos longos: `cp arq1 /usr/local/bin/arq1` e depois `ls !cp:2`. → [[wiki/concepts/expansao-de-historico]]
- **`^errado^certo` só vale para o último comando.** → [[wiki/concepts/expansao-de-historico]]
- **A sessão atual fica em memória** e só vai para `~/.bash_history` no logout. → [[wiki/concepts/historico-de-comandos-do-shell]]
- **Com `HISTTIMEFORMAT`, comandos antigos aparecem com a hora de agora**; só os novos têm o horário certo. → [[wiki/concepts/historico-de-comandos-do-shell]]
- **A variável some no logout**, a menos que vá para um arquivo de configuração. → [[wiki/concepts/variavel-de-ambiente]]

## Entities

[[wiki/entities/jeferson-fernando]] · [[wiki/entities/linuxtips]]

## Concepts

**Novos:** [[wiki/concepts/historico-de-comandos-do-shell]] · [[wiki/concepts/expansao-de-historico]]

**Existentes:** [[wiki/concepts/comandos-basicos-linux]] · [[wiki/concepts/shell-terminal]] · [[wiki/concepts/pipe-operator]] · [[wiki/concepts/linux]] · [[wiki/concepts/ancora-regex]] · [[wiki/concepts/variavel-de-ambiente]] · [[wiki/concepts/secrets-management]]

## Divergências e confiança

- **Alta** para os atalhos: conferem com o teste local e com o manual do Bash (https://www.gnu.org/software/bash/manual/html_node/Event-Designators.html e https://www.gnu.org/software/bash/manual/html_node/Word-Designators.html) `[external]`.
- **`history -c` e `history -d` não apagam do arquivo.** O vídeo usa os dois para esconder comandos ("para ninguém ver que eu digitei errado"). No teste, o comando antigo continuou em `~/.bash_history` depois do `exit`, com e sem `histappend`. Só `history -c; history -w` (ou `history -d N; history -w`) reescreveu o arquivo. O vídeo cita editar o arquivo à mão, mas não faz a ligação.
- **`!^` e `!$` não são regex.** O vídeo explica como início e fim de linha. Como macete funciona, mas no histórico `^` é a **palavra 1**, e não o começo da linha, que é a palavra 0, o próprio comando. Ver [[wiki/concepts/ancora-regex]].
- **`!$` é a última palavra, não sempre o último argumento:** se o comando não teve argumento, devolve o próprio comando (testado).
- **`HISTTIMEFORMAT` não precisa ser variável de ambiente.** Basta ser variável do shell, sem `export`, no `~/.bashrc`. O lugar sugerido no vídeo ficou ilegível na legenda.
- **Vale para Bash.** O [[wiki/concepts/shell-terminal|shell]] fish não tem essa expansão por decisão de projeto (https://fishshell.com/docs/current/faq.html) `[external]`. Ver a tabela em [[wiki/concepts/expansao-de-historico]].

## Open Questions

- Autoria inferida: ele se chama de "Jefferson" e diz "mais um vídeo do Linux[tips]". O sobrenome vem de outra página da wiki.
- Data: gravado em 7 de março, segundo o `date` na tela; o ano não é dito.

## Raw quotes worth keeping

- "É uma das coisas que eu mais sinto vergonha alheia quando eu estou vendo alguém mexendo no Linux."
- "É mais simples do que voar, isso eu garanto."
