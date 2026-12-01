---
type: concept
title: "Sintomas de Design Podre (Rigidez, Fragilidade, Imobilidade, Viscosidade)"
aliases: ["design rot", "rotting design", "sistema podre", "rigidez", "fragilidade", "imobilidade", "viscosidade", "rigidity fragility immobility viscosity", "viscosidade de projeto", "viscosidade de ambiente"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 2
tags: [design-de-software, design-rot, acoplamento, coesao, uncle-bob, arquitetura, deteccao]
skill: tech-mentor-backend
status: draft
---

# Sintomas de Design Podre

Quatro sinais de que o design de um sistema está apodrecendo, definidos por Robert Martin ([[wiki/entities/uncle-bob]]) no artigo *Design Principles and Design Patterns* (2000) `[external]` ([cópia, SDSU](https://eli.sdsu.edu/courses/fall19/cs635/Principles_and_Patterns.pdf)). O artigo diz que eles não são independentes: a causa comum é a dependência mal gerida entre módulos, ou seja, [[wiki/concepts/acoplamento]] alto e [[wiki/concepts/coesao]] baixa. Os princípios SOLID aparecem no mesmo artigo como o remédio.

| Sintoma | O que se vê | Exemplo |
|---|---|---|
| **Rigidez** | Uma mudança pequena dispara uma cascata de mudanças em módulos dependentes | Tarefa de dois dias que leva semanas |
| **Fragilidade** | Mudar um ponto quebra partes sem relação aparente | Consertar o motor e o vidro elétrico parar |
| **Imobilidade** | Não dá para extrair uma parte útil para reusar; acaba-se reescrevendo | Validação de e-mail presa ao módulo de origem |
| **Viscosidade** | Fazer a coisa certa é mais difícil que fazer a errada | Gambiarra mais rápida que a mudança que preserva o design |

## Viscosidade: projeto e ambiente

- **De projeto:** entre as formas possíveis de fazer uma mudança, as que preservam o design custam mais que o hack.
- **De ambiente:** o ambiente é lento (compilação longa, suíte de integração demorada), e o desenvolvedor passa a escolher mudanças que evitam o custo, como não recompilar tudo ou dar menos push. É o mesmo problema de [[wiki/concepts/loop-de-feedback-rapido]] e dos princípios de pipeline em [[wiki/concepts/ci-cd]].

## Efeito na gestão

Martin observa que a rigidez vira política: quando o gerente percebe que mudanças simples demoram e quebram coisas, ele passa a recusar mudanças, e a deficiência de design vira "política adversa de gestão". A aula 1 do curso de [[wiki/entities/otavio-lemos]] repete a observação e acrescenta que o desenvolvedor também passa a ter medo de mudar.

## Relação com outras taxonomias

- [[wiki/concepts/sintomas-de-complexidade-ousterhout]]: amplificação de mudanças ≈ rigidez; incógnitas desconhecidas ≈ fragilidade. Ousterhout mede o custo cognitivo, Martin o efeito da dependência.
- [[wiki/concepts/code-smells]]: os smells são sinais locais no código; os sintomas de Martin são sinais no comportamento do sistema diante da mudança.
- [[wiki/concepts/big-ball-of-mud]]: o estado final de um sistema com os quatro sintomas.
- [[wiki/concepts/single-responsibility-principle]] e os demais SOLID: o remédio proposto por Martin.
- [[wiki/concepts/dry]]: reusar exige poder extrair; a imobilidade impede o reuso mesmo quando a duplicação é óbvia.

`[external]` Em *Agile Software Development* (2002), Martin amplia a lista para sete, somando complexidade desnecessária, repetição desnecessária e opacidade (confiança média: lembrança, não conferida nesta sessão).

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]]: os quatro sintomas com exemplos (carro, validação de e-mail, três pipelines de CI), sem citar Martin
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-4-os-dois-valores-do-software]] — escopo × formato: a rigidez vista pelo stakeholder (pedidos do mesmo tamanho, encaixe cada vez mais caro)
