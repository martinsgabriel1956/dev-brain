---
type: concept
title: "Consistência no Design de Software"
aliases: ["consistência de código", "consistency (Ousterhout)", "convenções de código", "alavancagem cognitiva", "when in rome", "em Roma, faça como os romanos", "não mude as convenções existentes"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 2
tags: [design, ousterhout, consistencia, convencoes, style-guide, carga-cognitiva, code-review, pre-commit]
skill: tech-mentor-backend
status: draft
---

# Consistência no Design de Software

Coisas semelhantes feitas de maneiras semelhantes, e coisas diferentes de maneiras diferentes ([[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]], de [[wiki/entities/john-ousterhout]]). Dá **alavancagem cognitiva**: entendido um lugar, os outros que seguem a mesma abordagem ficam entendidos também ([[wiki/concepts/carga-cognitiva]]). E reduz erros: num sistema consistente, a suposição tirada de algo familiar é segura; num inconsistente, duas coisas parecem iguais e não são, que é uma forma de obscuridade ([[wiki/concepts/causas-de-complexidade-ousterhout]]).

## Onde aparece (17.1)

| Nível | Exemplo | Página |
|---|---|---|
| Nomes | um nome por propósito, só para ele | [[wiki/concepts/naming]] |
| Estilo de código | guia de estilo: indentação, chaves, ordem das declarações, recursos proibidos | — |
| Interfaces | várias implementações da mesma interface | [[wiki/concepts/polimorfismo]] |
| Padrões de projeto | MVC para interface de usuário | [[wiki/concepts/design-patterns]] |
| Invariantes | toda linha termina com quebra de linha | [[wiki/concepts/precondicao-poscondicao-invariante]] |

## Como garantir (17.2)

1. **Documentar.** Convenções gerais num documento em lugar de destaque (wiki do projeto), lido por novatos e revisto por veteranos; convenções locais, como invariantes, no código. Sem registro escrito, ninguém segue.
2. **Impor.** Ferramenta que barra o commit com violação; funciona muito bem para convenções sintáticas de baixo nível. O caso do autor: um script pre-commit contra *carriage returns* acabou com a guerra de terminadores de linha Unix × Windows. Hoje, `.gitattributes`, [[wiki/concepts/editorconfig]], formatter e linter no hook ([[wiki/concepts/git]]). Code review faz o resto e ensina ([[wiki/concepts/code-review]]).
3. **Em Roma, faça como os romanos.** Antes de escrever num arquivo, observar a estrutura (ordem de públicos e privados, *camel case* ou *snake case*) e seguir. Antes de uma decisão de design, procurar decisão semelhante no projeto e repetir a abordagem ([[wiki/concepts/onboarding-de-codebase]]).
4. **Não mudar convenções existentes.** "Ideia melhor" não basta. Só com informação nova e significativa e com disposição para atualizar todos os usos antigos, sem deixar rastro da convenção velha.

Documentar é um guia e impor é um sensor, na divisão de [[wiki/concepts/sensores-vs-guias]].

## O limite (17.3)

Consistência inclui fazer coisas diferentes de modo diferente. Mesmo nome para coisas distintas (o bug do `block` no Sprite, em [[wiki/concepts/naming]]) ou padrão de projeto forçado numa tarefa que não se encaixa geram complexidade. A regra que vale: "se algo se parece com um x, então realmente é um x". O mesmo vale em UI: "consistência não é harmonia", tratamento igual só para blocos iguais ([[wiki/concepts/consistencia-visual]]).

## Investimento (17.4)

Definir convenções, escrever verificadores, procurar precedentes e educar nas revisões custa trabalho; o retorno é código mais óbvio. É a mentalidade estratégica de [[wiki/concepts/programacao-tatica-vs-estrategica]].

## Tensões

- **Com o cap. 16.** "Não mude convenções" (17.2) parece brigar com "se não melhora, piora" (16.1). Conciliação da wiki: melhorar o design não autoriza criar uma segunda convenção ao lado da primeira; trocar a convenção é um refactor estratégico de projeto inteiro, com as duas perguntas da 17.2 ([[wiki/concepts/refatoracao]]).
- **Com o linter.** A skill quer formatação fora do review ("zero PR comments sobre formatação") `[skill: tech-mentor-backend]`; Ousterhout quer revisores detalhistas. O que a ferramenta pega sai do review; o resto fica.
- **Não é padronização universal.** Consistência é dentro de um sistema; não é uma arquitetura para todos os sistemas ([[wiki/concepts/mito-da-padronizacao-de-arquitetura]]).

## Segunda técnica de código óbvio (cap. 18)

A 18.1 de [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] cita a consistência como a segunda das duas técnicas mais importantes: coisas semelhantes feitas do mesmo jeito deixam o leitor reconhecer padrões e tirar conclusões seguras sem análise. A 18.3 a põe como a segunda maneira de dar informação ao leitor: aproveitar o que ele já sabe, seguindo convenções e expectativas. O `RaftClient` (18.2) é o caso oposto: o código viola a convenção de que a aplicação termina quando `main` retorna ([[wiki/concepts/codigo-obvio]]).

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — cap. 17: níveis, documentar, impor (script pre-commit), "Em Roma", não mudar convenções, excesso de consistência
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — 18.1 e 18.3: consistência como técnica de código óbvio; violar expectativas exige documentação
