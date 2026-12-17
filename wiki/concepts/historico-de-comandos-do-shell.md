---
type: concept
title: "Histórico de Comandos do Shell"
aliases: ["history", "comando history", "bash_history", "HISTTIMEFORMAT", "HISTCONTROL", "Ctrl+R", "reverse-i-search"]
date_created: 2026-12-16
date_updated: 2026-12-16
source_count: 1
tags: [bash, shell, history, linux, seguranca, produtividade]
skill: tech-mentor-infra
status: draft
---

# Histórico de Comandos do Shell

Registro dos comandos digitados. No Bash são **duas cópias**, e quase toda confusão vem de misturá-las:

| | Lista em memória | Arquivo `~/.bash_history` |
|---|---|---|
| Contém | o arquivo lido ao abrir + a sessão atual | sessões já encerradas |
| Quem mexe | `history`, `history -d`, `history -c` | o `exit`, `history -a`, `history -w` |

Os comandos da sessão só chegam ao arquivo no logout ([[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]]).

## Procurar

- `history | grep vim`: filtra pelo [[wiki/concepts/pipe-operator|pipe]]; o número da linha serve em `!n`.
- **Ctrl+R:** busca reversa enquanto digita. Repetir a tecla vai para os mais antigos; Enter executa.
- Repetir ou reaproveitar pedaços: [[wiki/concepts/expansao-de-historico]].

## Apagar de verdade

O vídeo usa `history -d 430` (uma entrada) e `history -c` (tudo). Os dois agem **só na memória**. Teste em Bash 5.3.9, com um comando antigo já gravado no arquivo:

| Antes do `exit` | O comando antigo ficou no arquivo? |
|---|---|
| `history -c` | sim |
| `history -d 1` | sim |
| `history -c; history -w` | não |
| `history -d 1; history -w` | não |

O resultado foi igual com e sem `histappend`. O `history -w` regrava o arquivo com o que está na memória.

## Segredos no histórico

Senha ou token digitado na linha de comando fica em texto puro no arquivo. Para evitar:

- com `HISTCONTROL=ignorespace` ou `ignoreboth`, comando iniciado por **espaço** não entra no histórico (testado). `ignoreboth` já vem no `.bashrc` padrão do Ubuntu;
- passe o segredo por arquivo, variável ou prompt, não por argumento;
- se vazou, **troque a credencial**. Apagar a linha não desfaz a exposição. Ver [[wiki/concepts/secrets-management]].

Apagar o histórico também não é auditoria nem proteção: o dono da conta controla o próprio arquivo, então ele não serve de prova do que foi executado `[inferência]`.

## Data e hora

```bash
HISTTIMEFORMAT="%F | %T "
```

Mostra `2026-12-16 | 11:24:39 ls`. O espaço no fim evita colar a hora no comando. Entradas gravadas antes de ligar a variável não têm horário e aparecem com a hora em que o shell abriu. Com a variável ligada, o Bash passa a gravar o horário no arquivo.

## Configuração sugerida

No `~/.bashrc`, sem precisar de `export`:

```bash
HISTTIMEFORMAT="%F %T "
HISTCONTROL=ignoreboth   # ignora repetidos seguidos e linhas com espaço na frente
HISTSIZE=10000           # comandos em memória (padrão 500)
HISTFILESIZE=20000       # linhas no arquivo
shopt -s histappend      # acrescenta ao arquivo em vez de sobrescrever
```

Só a primeira linha vem do vídeo; as demais são do `man bash` (https://man7.org/linux/man-pages/man1/bash.1.html) `[external]`.

## Key Sources

- [[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]] — `history`, grep, Ctrl+R, `-d`, `-c`, `.bash_history` e `HISTTIMEFORMAT`
