---
type: concept
title: "Perfeccionismo em Devs"
aliases: ["perfeccionismo", "perfectionism", "never good enough"]
date_created: 2026-04-29
date_updated: 2026-12-14
source_count: 3
tags: [psicologia, produtividade, carreira, projetos, self-handicapping]
skill: tech-mentor-leadership
status: stable
---

# Perfeccionismo em Devs

Padrão comportamental onde o dev adia o ship porque o produto "ainda não está pronto" — quando na realidade nunca ficará. Funciona como mecanismo de autodefesa (self-handicapping): se o produto nunca sai, nunca pode ser julgado ou falhar.

## Manifestações Comuns

- Feature core pronta, mas preso em refactors intermináveis
- "Vou melhorar essa UI antes de mostrar para alguém"
- "Talvez reescrever em TypeScript resolva o problema"
- "Na verdade, devo começar do zero com uma arquitetura melhor"
- Preocupação excessiva com o que "especialistas da internet" vão achar

## Self-Handicapping

O perfeccionismo é frequentemente **proteção psicológica**, não busca de qualidade:
- Se o produto nunca sai → nunca recebe feedback negativo
- Se o produto é "imperfeito" → qualquer crítica pode ser atribuída à incompletude, não à ideia

## Distinção: Qualidade vs. Perfeccionismo

| Qualidade | Perfeccionismo |
|---|---|
| Código funciona e é mantível | Reescrever código que já funciona |
| Testes cobrem os casos críticos | 100% de cobertura antes de qualquer ship |
| UX clara para o usuário | Pixel-perfect antes do primeiro usuário |

## Mitigação

- Definir critérios de "done" antes de começar (não durante)
- **[[wiki/concepts/mvp]]**: "bom o suficiente para shippar" como meta explícita
- Separar "ship" de "perfeito" — iterar após feedback real é mais eficiente que polir no vácuo

## Ver Também

- [[wiki/concepts/paralisia-por-analise]] — perfeccionismo na escolha de tecnologia/arquitetura
- [[wiki/concepts/scope-creep]] — perfeccionismo gera adições infinitas

## Saiba a hora de parar (Pragmatic Programmer, Tópico 5)

Programar é como pintar: camada sobre camada e a pintura se perde na tinta. "Não estrague um programa perfeitamente bom com excessos de enfeites e refinamentos"; ele nunca seria perfeito. O livro também diz que é antiprofissional polir o código "só mais uma vez" ignorando prazos e caixa dos usuários [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]. Ver [[wiki/concepts/good-enough-engineering]].

## Key Sources

- [[wiki/sources/por-que-devs-nao-terminam-projetos]]
- [[wiki/sources/como-ser-dev-essencial-e-ganhar-mais-andre-casciotti]] — "abandone o perfeccionismo": entregar com consciência e melhoria contínua, jogo da carreira é para ganhar ([[wiki/concepts/entregar-apesar-dos-problemas]])
- [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]] — "saiba a hora de parar" e o polimento como falta profissional
