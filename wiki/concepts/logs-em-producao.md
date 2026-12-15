---
type: concept
title: "Logs em Produção"
aliases: ["logging estruturado", "logs com contexto", "logs > código"]
date_created: 2026-04-29
date_updated: 2026-12-15
source_count: 3
tags: [logging, observabilidade, producao, debugging, craftsmanship]
skill: tech-mentor-leadership
status: stub
---

## TL;DR

Logs são mais importantes que o código. Quando algo quebra em produção às 3h, logs determinam se você resolve em minutos ou passa horas debugando às cegas.

## A Regra

Logue tudo que importa — inputs, outputs, erros — sempre com contexto suficiente para reconstruir o que aconteceu sem precisar do stack trace completo.

```python
# RUIM
print("erro")

# BOM
logger.error("Falha ao processar pagamento", extra={
    "user_id": user.id,
    "amount": amount,
    "error": str(e)
})
```

## Relacionado

- [[wiki/concepts/observabilidade]] — logs como um dos três pilares de observabilidade
- [[strings-de-log-integras]] — nunca quebrar mensagens de log (impossibilita grep)

## Log de depuração × log de produção (Node.js)

Em [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]], o `console.log` serve para achar problemas em desenvolvimento. O que precisa ficar em produção vai para uma ferramenta de log: [[wiki/entities/pino]], pela velocidade, ou Winston, pelos plugins (Elasticsearch, serviços externos). O [[wiki/entities/debug-npm|debug]] fica no meio: logs no código, desligados até alguém definir `DEBUG`.

## Key Sources

- [[wiki/sources/5-principios-programador]]
- [[wiki/sources/dotenv-arquivo-env-boas-praticas-secret-manager]] — nível de log é variável por ambiente (`.env`): muito em dev, pouco em produção (log excessivo deixa lento)
- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: console.log para desenvolvimento; Pino ou Winston em produção
