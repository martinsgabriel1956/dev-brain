---
type: concept
title: "Expansão de Histórico (!)"
aliases: ["history expansion", "history substitution", "!!", "!$", "!^", "bang bash", "designadores de evento"]
date_created: 2026-12-16
date_updated: 2026-12-16
source_count: 1
tags: [bash, shell, history, linux, produtividade]
skill: tech-mentor-infra
status: draft
---

# Expansão de Histórico (!)

Sintaxe do Bash que troca `!...` por um comando do [[wiki/concepts/historico-de-comandos-do-shell|histórico]], ou por um pedaço dele, **antes** de executar a linha. Fonte: [[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]], com testes em Bash 5.3.9.

A forma completa tem três partes: **qual comando**, **qual palavra**, **qual modificador**.

```
!cp:2:p
│   │ └─ modificador: só mostrar
│   └─── palavra 2
└─────── último comando que começa com "cp"
```

## Qual comando

| Forma | Comando escolhido |
|---|---|
| `!!` | o último |
| `!408` | o de número 408 |
| `!-2` | o penúltimo |
| `!df` | o mais recente que **começa** com `df` |
| `!?arq2?` | o mais recente que **contém** `arq2` |

## Qual palavra

Depois de `cp arq1 arq2`:

| Forma | Resultado |
|---|---|
| `!^` ou `!!:1` | `arq1` |
| `!$` | `arq2` |
| `!*` | `arq1 arq2` |
| `!cp:2` | `arq2`, mesmo que o `cp` não seja o último comando |
| `!cp:*` | `arq1 arq2` |

A palavra 0 é o próprio comando. `^` e `$` lembram as [[wiki/concepts/ancora-regex|âncoras de regex]], mas contam palavras: `^` é a palavra 1, não o começo da linha.

`!-2`, `!?texto?` e `!!:gs/a/b` não estão no vídeo; vêm do manual do Bash (https://www.gnu.org/software/bash/manual/html_node/Event-Designators.html) `[external]` e foram testados.

## Corrigir e repetir

`^gep^grep` refaz o último comando com a correção. Troca só a **primeira** ocorrência: `echo um um` seguido de `^um^dois` vira `echo dois um`. Para trocar todas, `!!:gs/um/dois`.

## Cuidados

- **Executa sem confirmar.** `!400` pode ser um `reboot`. Use `!400:p` para conferir antes.
- **O número muda** entre sessões e quando entradas são apagadas. Não decore.
- **`shopt -s histverify`** carrega o comando expandido na linha, para revisar antes do Enter `[external: man bash]`.
- **Aspas duplas não protegem:** `echo "oi !cp"` expande; `echo 'oi !cp'` não (testado). Atinge senhas e mensagens de commit com `!`.
- **Só no shell interativo.** Em script, `!!` sai como texto (testado).

O uso mais comum na prática é `sudo !!`, para repetir com privilégio o comando que falhou.

## Em outros shells

| | Bash | fish |
|---|---|---|
| último comando | `!!` | seta para cima |
| `sudo !!` | funciona | Alt+S |
| último argumento | `!$` ou Alt+. | Alt+seta para cima |
| `!vi` | funciona | digitar `vi` e seta para cima |
| busca | Ctrl+R | Ctrl+R |

O fish deixou a expansão de fora de propósito: a considera uma interface anterior à edição interativa de linha. Dá para recriar o `!!` com uma abreviação (https://fishshell.com/docs/current/faq.html) `[external]`.

## Key Sources

- [[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]] — `!n`, `!texto`, `!!`, `:p`, argumentos e `^errado^certo`
