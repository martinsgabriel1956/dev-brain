---
type: concept
title: "Código Óbvio"
aliases: ["obviedade do código", "code should be obvious", "o código deve ser óbvio", "nonobvious code", "código não óbvio", "projetar para leitura, não para escrita"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [design, ousterhout, obscuridade, legibilidade, comentarios, code-review, red-flags]
skill: tech-mentor-backend
status: draft
---

# Código Óbvio

Código que se lê rápido, sem pensar muito, e sobre o qual as primeiras suposições do leitor estão corretas ([[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]], de [[wiki/entities/john-ousterhout]]). É a resposta à obscuridade, uma das duas causas de complexidade ([[wiki/concepts/causas-de-complexidade-ousterhout]]). Dois critérios: velocidade e acerto da primeira suposição. Código óbvio precisa de menos comentários.

## Quem decide

"Óbvio" está na cabeça do leitor, e o autor é o pior juiz do próprio código. A régua é o [[wiki/concepts/code-review]]: se o revisor diz que não é óbvio, não é. Mesmo argumento dos [[wiki/concepts/red-flags-de-design]] e da 13.8.

## O que ajuda (18.1)

| Técnica | Página |
|---|---|
| Nomes precisos | [[wiki/concepts/naming]] |
| Consistência | [[wiki/concepts/consistencia-no-design-de-software]] |
| Espaço em branco: `@param` em linha própria, linhas em branco entre blocos (com comentário no topo de cada bloco), espaços dentro da instrução | [[wiki/concepts/espaco-em-branco]] (o mesmo princípio em UI) |
| Comentários onde o não óbvio é inevitável | [[wiki/concepts/comentarios-o-que-nao-o-como]] |

## O que atrapalha (18.2)

| Fonte | Por quê | Compensação |
|---|---|---|
| Programação orientada a eventos | Handlers chamados indiretamente; qual roda depende do registro em tempo de execução | Comentário de interface dizendo **quando** o handler é invocado ([[wiki/concepts/observer-pattern]]) |
| Contêineres genéricos (`Pair`, `std::pair`) | `getKey()`/`getValue()` não dizem o que são | Classe ou estrutura específica, com nomes e documentação ([[wiki/concepts/data-clumps]]) |
| Tipo declarado ≠ tipo alocado (`List` × `ArrayList`) | O leitor da declaração não vê desempenho nem segurança de threads do tipo real | Alinhar declaração e alocação (controverso; ver [[wiki/concepts/dependency-inversion-principle]]) |
| Código que viola expectativas | `main` retorna e a aplicação segue, por causa das threads do `RaftClient` ([[wiki/concepts/thread]]) | Documentar no construtor e no fim do `main` |

Regra geral da 18.2: projetar para facilidade de **leitura**, não de escrita. O `Pair` economiza minutos de quem escreve e custa a todos que leem.

## Obviedade é informação (18.3)

Código não óbvio é aquele sobre o qual falta informação ao leitor. Três maneiras de dar a ele essa informação, em ordem de preferência:

1. **Reduzir a informação necessária**: [[wiki/concepts/abstracao]] e [[wiki/concepts/eliminar-casos-especiais]].
2. **Aproveitar o que ele já sabe**: convenções e expectativas ([[wiki/concepts/consistencia-no-design-de-software]]).
3. **Apresentar a informação no código**: nomes e comentários estratégicos.

O comentário é a terceira opção, não a primeira; ainda assim, o que o design não eliminou precisa ser escrito ([[wiki/concepts/comentarios-como-ferramenta-de-design]]).

## Tensões

- **Programar para a interface.** `[external]` *Effective Java*, Item 64, manda declarar pela interface; Ousterhout manda alinhar com o tipo concreto. Leitura da wiki: em campo privado vale Ousterhout (ninguém de fora troca a implementação); em API pública vale a interface.
- **Desacoplamento esconde fluxo.** A vantagem do [[wiki/concepts/observer-pattern]] (emissor não conhece ouvintes) é exatamente o que torna o fluxo não óbvio.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — cap. 18: definição, review como régua, espaço em branco, eventos, `Pair`, `List`×`ArrayList`, `RaftClient`, as três maneiras
