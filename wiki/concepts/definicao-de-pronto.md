---
type: concept
title: "Definição de Pronto"
aliases: ["definition of done", "DoD", "o que é pronto", "pronto de verdade"]
date_created: 2026-04-22
date_updated: 2026-12-14
source_count: 5
tags: [hábitos, qualidade, craftsmanship, código, entrega, carreira]
skill: tech-mentor-leadership
status: stable
---

# Definição de Pronto

O conjunto de critérios que uma entrega precisa satisfazer para ser considerada **realmente pronta** — não só "funciona na minha máquina".

## O engano mais comum

Marcar a task como "done" logo que o código funciona na primeira execução. Escrever código é apenas uma das muitas tarefas de um programador.

```
❌ Funciona na minha máquina = pronto
✅ Pronto de verdade:
   - Outro dev consegue entender sem me perguntar?
   - Testei o caminho feliz E os casos de erro?
   - A documentação reflete essa mudança?
   - Revisei pensando em regra de negócio, não só em estilo?
```

## Checklist mínimo de "pronto"

| Critério | Pergunta |
|---|---|
| Legibilidade | Outro dev entende sem contexto adicional? |
| Testes | Happy path + casos de erro cobertos? |
| Documentação | Algum doc precisa ser atualizado? |
| Regra de negócio | A lógica está correta, não só a sintaxe? |
| Revisão crítica | Me perguntei onde isso pode quebrar? |

## O rascunho disfarçado de entrega

Código que só você entende não está pronto — é um rascunho. A "maior imagem" (maior sinal) para refatorar é exatamente essa: se outro dev precisar perguntar o que aquilo faz, o código não está pronto.

## Code review focado no lugar errado

Outro sintoma: revisar o próprio PR focando em estilização e formatação em vez de regra de negócio. Estilo é mais fácil de checar — mas regra de negócio é o que importa.

## Prioridade: regra de negócio antes de estilo

A ordem importa. Primeiro confirmar que a implementação cobre a regra de negócio pedida — código limpo que não resolve o pedido do PO não é "pronto", é só bonito. Formatação e convenções vêm depois. Ver [[wiki/concepts/code-review]].

## Ver também

- [[testar-proprio-codigo]] — um dos critérios de "pronto"
- [[atomic-commits]] — commits que representam unidades funcionais prontas
- [[wiki/concepts/pensamento-em-producao]] — "pronto" só se confirma depois de validar em produção
- [[wiki/concepts/quality-gate]] — versão formalizada e automatizável do mesmo princípio: em vez de um checklist pessoal, um conjunto de critérios de entrada/saída avaliado de forma binária (aprovado/reprovado) em um ponto do ciclo de vida do software

## Definição de pronto por tarefa de agente

No [[wiki/concepts/spec-driven-development]] do Balta, cada tarefa do `tasks.md` tem critério de conclusão explícito (ex.: "quando eu der um get no repositório, trago 10 itens"), origem e dependências; tarefa boa é pequena, ordenada e verificável. O desafio da série define pronto como: compila sem erro nem warning, todos os testes passam, roda sem erro. [[wiki/sources/spec-driven-development-o-que-e-balta]]

## Key Sources

- [[wiki/sources/habitos-ruins-de-programador]]
- [[wiki/sources/4-habitos-programador-ineficiente]]
- [[wiki/sources/como-nao-ser-humilhado-no-primeiro-code-review]] — regra de negócio como critério #1, antes de estilo

- [[wiki/sources/como-acabar-com-inseguranca-ao-entregar-codigo-andre-casciotti]] — "Pronto" para o usuário = resolve o problema ([[wiki/concepts/funcionar-e-resolver-problema]])

## Key sources (adição 2026-12-14)

- [[wiki/sources/spec-driven-development-o-que-e-balta]]: critério de conclusão por tarefa de agente
