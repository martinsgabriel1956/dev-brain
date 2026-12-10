---
type: concept
title: "Deploy Strategies"
aliases: ["estratégias de deploy", "deployment strategies"]
date_created: 2026-04-22
date_updated: 2026-12-10
source_count: 6
tags: [devops, deploy, cicd, infra, system-design]
skill: tech-mentor-infra
status: stable
---

# Deploy Strategies

Comparativo das estratégias principais para liberar nova versão em produção.

## Comparativo

| Estratégia | Rollback | Custo | Tráfego misto | Quando usar |
|---|---|---|---|---|
| [[wiki/concepts/recreate-deployment]] | Refazer o shutdown/start ao contrário | Sem custo extra | Não (mas com downtime) | Sem SLA de disponibilidade |
| [[wiki/concepts/rolling-update]] | Lento (pod a pod) | Sem custo extra | Sim | Deploy rotineiro, mudança backward compatible |
| [[wiki/concepts/blue-green-deploy]] | Instantâneo (segundos) | 2x infra | Não | Alto risco, rollback imediato obrigatório |
| [[wiki/concepts/canary-release]] | Automático + rápido | +5-20% temp | Sim | Mudança de UX/comportamento, com observabilidade |
| [[wiki/concepts/ab-testing-deployment]] | Descarta a variante perdedora | +5-20% temp | Sim | Validar hipótese de negócio, não risco técnico |
| [[wiki/concepts/shadow-deployment]] | N/A (v2 nunca serve usuário) | 2x compute | Sim, mas invisível ao usuário | Validar sistema novo com tráfego real, risco zero |

Todas decidem **como** o código chega ao usuário — independente da estratégia, deploy e release continuam sendo eventos separáveis. → [[wiki/concepts/deploy-vs-release]]

## Decisão Rápida

```
Sem SLA de disponibilidade?              → Recreate
Deploy rotineiro, baixo risco?            → Rolling
Precisa de rollback em segundos?         → Blue/Green
Precisa de feedback gradual com métricas? → Canary
Quer validar hipótese de negócio?         → A/B
Quer validar sistema novo com zero risco? → Shadow
```

## Pré-requisitos por Estratégia

- **Recreate** — zero pré-requisito, só aceitar a janela de downtime
- **Blue/Green** — dois ambientes provisionados, Service com selector por versão
- **Canary** — Argo Rollouts + Prometheus com error rate configurado
- **Rolling** — zero pré-requisito além do Kubernetes nativo
- **Shadow** — infraestrutura de duplicação/replay de tráfego, isolamento de side effects na v2

## Tráfego Misto → Backward Compatibility

Canary e Rolling têm v1 e v2 simultaneamente. DB schema e API **devem** suportar as duas versões. → [[wiki/concepts/expand-contract]]

## Release Engineering — o Nome da Disciplina

Termo usado em SRE para nomear a disciplina de entrega de novas versões como um todo — a escolha entre as estratégias acima (gradual ou não) é a decisão central de Release Engineering, cujo objetivo é sempre minimizar o impacto do deploy no usuário. Ver [[wiki/concepts/sre]].

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], o mapa de onde hospedar por fase: Heroku (teste) → DigitalOcean (pequeno) → AWS/GCP/Azure com SRE; Netlify/Vercel → S3/GCS para o front.

## Redeploy forçado por dependência inchada (aula 15 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: numa linguagem compilada, mudar uma operação de uma classe obriga a recompilar e reimplantar todo cliente dela, mesmo quem não usa a operação. Segregar interfaces ([[wiki/concepts/interface-segregation-principle|ISP]]) reduz o raio de redeploy.

## Key Sources

- [[wiki/sources/blue-green-canary-rolling]]
- [[wiki/sources/tipos-de-deploy]]
- [[wiki/sources/deploy-blue-green-na-pratica-vps-nginx]] — implementação prática de [[wiki/concepts/blue-green-deploy]] num host único, via [[wiki/concepts/reverse-proxy]] e scripts manuais
- [[wiki/sources/sre-capacidade-observabilidade-confiabilidade-custo]] — nomeia e define Release Engineering como a disciplina que escolhe entre essas estratégias para minimizar impacto
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: onde hospedar por fase do produto
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: redeploys desnecessários por violação do ISP
