---
type: concept
title: "Variável de Ambiente"
aliases: ["environment variable", "env var"]
date_created: 2026-10-09
date_updated: 2026-12-16
source_count: 3
tags: [configuracao, twelve-factor, security]
skill: tech-mentor-security
status: draft
---

# Variável de Ambiente

Valor de configuração externo ao código que muda entre [[wiki/concepts/ambiente-de-execucao|ambientes]] (host/porta do banco, URL de API, tokens, nome do ambiente, flags de debug, SMTP, cache). Origem: Fator III do [[wiki/sources/twelve-factor-app]]. Pode vir do SO (inclusive configurada no painel da hospedagem, ex.: [[wiki/entities/hostinger]]), de um [[wiki/concepts/dotenv]] ou injetada por [[wiki/concepts/secret-manager]]; ler da memória do processo é mais barato que reler arquivo. A app consulta primeiro o ambiente e só depois o `.env` (fallback).

## `DEBUG` como chave de log

Em [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]], definir `DEBUG=*` ao iniciar o processo liga os logs internos do [[wiki/entities/express]], sem mudar o código. `DEBUG=api:*` filtra pelos logs da aplicação. Quem lê a variável é o pacote [[wiki/entities/debug-npm|debug]], não o Node.

## Variável de shell × de ambiente

[[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]] chama `HISTTIMEFORMAT` de variável de ambiente e avisa que ela some no logout. A segunda parte vale para qualquer variável definida no terminal; para persistir, use o `~/.bashrc`. A primeira é imprecisa: quem lê `HISTTIMEFORMAT` é o próprio Bash, então basta uma variável **de shell**. O `export`, que a torna de ambiente, só é necessário quando um processo filho precisa lê-la. Ver [[wiki/concepts/historico-de-comandos-do-shell]].

## Key Sources

- [[wiki/sources/dotenv-arquivo-env-boas-praticas-secret-manager]]
- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: `DEBUG` liga e filtra logs sem alterar o código
- [[wiki/sources/dicas-do-comando-history-no-linux-linuxtips]] — `HISTTIMEFORMAT` some no logout se não for para um arquivo de configuração
