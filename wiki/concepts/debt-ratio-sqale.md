---
type: concept
title: "Debt Ratio / SQALE"
aliases: ["technical debt ratio", "SQALE method", "razão de dívida técnica"]
date_created: 2026-07-28
date_updated: 2026-12-11
source_count: 2
tags: [tech-debt, sqale, metricas, sonarqube, medicao]
skill: tech-mentor-leadership
status: stub
---

# Debt Ratio / SQALE

## TL;DR

Fórmula para quantificar dívida técnica como percentual: `Technical Debt Ratio = Remediation Cost / Development Cost`. Base do método **SQALE** (Software Quality Assessment based on Lifecycle Expectations), usado por ferramentas como SonarQube para reportar dívida em tempo (dias/horas) e como percentual do custo total de desenvolvimento.

## A Fórmula

```
Debt Ratio = Custo de Remediação / Custo de Desenvolvimento
```

Exemplo: se corrigir a dívida custaria $100.000 num sistema que custou $500.000 para construir, o debt ratio é 20%.

## Faixas de Risco

| Debt Ratio | Interpretação |
|---|---|
| < 5% | Saudável — manter |
| 5–10% | Ainda ok, mas monitorar |
| 10–20% | Risco moderado — começa a prejudicar velocidade de entrega |
| > 20% | Crítico — dificuldade de entregar qualquer coisa sem atrito constante |

## Relação com Outros Frameworks

O debt ratio dá um número agregado (útil para reporting a stakeholders — ver [[wiki/concepts/tech-debt-como-ferramenta]]), mas não diz **onde** atacar primeiro. Para priorização dentro desse percentual, usar [[wiki/concepts/hotspot-analysis]] (complexidade ciclomática × frequência de mudança) ou o [[wiki/concepts/paid-framework]].

## Limite: o que Fowler diz não ser mensurável

[[wiki/sources/technical-debt-martin-fowler]] afirma que nenhum dos custos da decisão sobre dívida é objetivamente mensurável, porque não se mede produtividade. Não contradiz o SQALE de frente: o debt ratio estima custo de **remediação** (o principal), não os juros nem o ganho de velocidade depois da limpeza. Mas é justamente o par juros × principal que decide se limpar compensa, e esse o número não dá. Usar o ratio para comunicar, não para decidir sozinho (leitura da wiki).

## Key Sources

- [[wiki/sources/tech-debt-guia-completo-gestao-metricas]]
- [[wiki/sources/technical-debt-martin-fowler]] — tensão: custos da dívida não são objetivamente mensuráveis; o ratio estima só o principal
