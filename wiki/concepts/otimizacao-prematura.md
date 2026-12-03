---
type: concept
title: "Otimização Prematura"
aliases: ["premature optimization", "otimizar prematuramente", "premature optimization root of all evil"]
date_created: 2026-06-09
date_updated: 2026-12-03
source_count: 4
tags: [performance, qualidade, design, engenharia-de-software, anti-pattern]
skill: tech-mentor-leadership
status: stable
---

## Definição

Prática de otimizar o código para performance antes de ter um projeto bem estruturado. É um [[anti-pattern]] clássico — gera código difícil de manter que frequentemente nem performa melhor.

> **"Premature optimization is the root of all evil."** — Donald Knuth

---

## Por Que É Prejudicial

Otimizar antes de ter o design correto:

1. **Torna o código difícil de refatorar** — estruturas otimizadas para performance costumam ser rígidas; mudar o design depois é penoso
2. **Resolve o problema errado** — sem profiling, otimizações atacam partes que não são o gargalo real
3. **Aumenta complexidade desnecessariamente** — micro-otimizações prematuramente introduzem código confuso sem ganho mensurável
4. **Dificulta o debug** — código otimizado é mais difícil de entender e rastrear

---

## A Ordem Correta

```
1. Fazer funcionar corretamente
2. Refatorar para um design bom e legível
3. Medir onde está o gargalo real (profiling)
4. Otimizar apenas o gargalo identificado
```

> "É muito mais fácil otimizar um código bem refatorado do que refatorar um código já otimizado para performance."

Um código bem projetado é naturalmente mais fácil de otimizar — as abstrações corretas facilitam a substituição de implementações por versões mais eficientes.

---

## Relação com Over-Engineering

[[over-engineering]] e otimização prematura compartilham a mesma raiz: aplicar uma solução antes de entender o problema. No over-engineering, o exagero é de complexidade de design. Na otimização prematura, o exagero é de esforço em performance. Ambos produzem código mais difícil de manter sem benefício proporcional.

---

## Quando Otimização É Legítima

- Após profiling confirmar que há um gargalo real
- Em sistemas onde performance é requisito não-funcional crítico e conhecido desde o início (sistemas embarcados, engines de jogos, processamento de imagem em tempo real)
- Na escolha de algoritmo ou estrutura de dados — decisão de design, não micro-otimização

Reforçado por uma segunda fonte: usar microsserviços para uma base de 100 usuários, ou adicionar cache para algo que não precisa, são exemplos concretos do mesmo erro — otimizar (nesse caso, para escala) antes de haver evidência de que a otimização é necessária. O problema nunca é otimizar; é otimizar sem saber o quê e quando.

---

## Conexões

- [[over-engineering]] — análogo no nível de design em vez de performance
- [[quadrante-de-fowler]] — tech debt prudente+deliberado é diferente de otimização prematura
- [[fundacao-tecnica]] — sem fundação sólida, é impossível identificar onde otimizar

---

## Na NLW #2, dia 2 (Diego Fernandes)

O controller faz os inserts direto, e Diego diz que "não deveria", mas "não tem porque a gente ficar também otimizando de forma prematura [...] sendo que a aplicação nem tem vida ainda". Ver [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]].

## Ousterhout: nem otimizar tudo, nem ignorar (cap. 20)

A 20.1 de [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] recusa os dois extremos. Otimizar cada instrução atrasa e complica; ignorar desempenho leva à "morte por mil cortes": ineficiências espalhadas deixam o sistema 5–10× mais lento (estimativa do autor) e não há gargalo único para corrigir depois. O caminho do meio é escolher alternativas "naturalmente eficientes" e igualmente simples ([[wiki/concepts/operacoes-caras]]). Para código já escrito, vale a ordem desta página: medir antes, mudar, medir depois, e reverter o que não deu ganho mensurável, a menos que tenha simplificado (20.2). Quando não há correção fundamental, ver [[wiki/concepts/projetar-em-torno-do-caminho-critico]].

**Nuance:** a "ordem correta" acima vale para micro-otimização, não para a escolha de estrutura de dados, que esta página já lista entre os casos legítimos. `[external]` A citação completa de Knuth (1974) também pede para não perder as oportunidades nos "3% críticos" (de memória, sem fetch).

## Key Sources

- [[wiki/sources/aprender-antes-de-aplicar-fundamentos-e-otimizacao-prematura]]
- [[wiki/sources/5-principios-que-mudaram-como-programador]]
- [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]]: NLW #2, Diego, dia 2: controller gordo de propósito
- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] — cap. 20: "morte por mil cortes", alternativas naturalmente eficientes, medir antes e depois
