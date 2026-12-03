---
type: concept
title: "Projetar em Torno do Caminho Crítico"
aliases: ["design around the critical path", "caminho crítico", "critical path", "o ideal", "fast path", "caminho rápido", "um único if para os casos especiais"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 3
tags: [design, ousterhout, desempenho, performance, caminho-critico, casos-especiais, refatoracao]
skill: tech-mentor-backend
status: draft
---

# Projetar em Torno do Caminho Crítico

Técnica de [[wiki/entities/john-ousterhout]] (*A Philosophy of Software Design*, 20.3) para reprojetar um trecho de código lento quando não existe correção fundamental, como um [[wiki/concepts/cache]] ou outro algoritmo ([[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]). É o último recurso e deve ser raro; antes vem medir ([[wiki/concepts/decisao-tecnica-embasada-em-metricas]]).

## O método

1. **Defina o caso mais comum** da operação lenta.
2. **Escreva "o ideal" de cabeça:** o mínimo de código que precisa rodar nesse caso, ignorando a estrutura de classes atual, os casos especiais e as chamadas intermediárias. Tudo num método só, só com os dados necessários, na estrutura mais conveniente (vale juntar várias variáveis em um valor).
3. **Procure um design limpo que chegue perto do ideal**, com todas as ideias do livro e a restrição de manter o ideal quase intacto. Pode entrar um pouco de código a mais para ter abstrações limpas, como uma chamada a uma classe genérica de tabela hash.
4. **Tire os casos especiais do caminho:** um único `if` no início detecta todos com um teste; no caso normal, só ele roda. Se falhar, o código desvia para outro lugar, onde a simplicidade importa mais que a velocidade.

Na experiência do autor, "quase sempre é possível" achar um design limpo e simples que chegue muito perto do ideal.

## O exemplo: `Buffer::alloc` no RAMCloud

| | Original (Figura 20.2) | Novo (Figura 20.3) |
|---|---|---|
| Métodos no caminho | 3, de assinatura idêntica | 1 |
| Condições testadas | 6, algumas duas vezes | 1 (`availableAppendBytes >= numBytes`) |
| Estratégia | aloca espaço novo e só depois vê se é adjacente ao último *chunk* | estende o último *chunk* direto |
| Tempo (anexar 1 byte) | 8,8 ns | 4,75 ns |

A variável `availableAppendBytes` é zero quando não há espaço, quando o último *chunk* é externo ou quando não há *chunk*: três casos especiais num teste só. A classe inteira ficou 20% menor. Ver [[wiki/entities/ramcloud]].

O ideal é definido pelo conjunto dos caminhos críticos. O `alloc` novo ainda atualiza `totalLength`, um custo pequeno que mantém a leitura do tamanho total, outra operação comum, sem percorrer os *chunks*.

## Por que funciona

Código lento costuma ser estruturado para tratar muitas situações, e cada caso especial põe uma condicional ou uma chamada no caminho. É [[wiki/concepts/eliminar-casos-especiais]] aplicado a desempenho: o que o cap. 6 faz para clareza, o cap. 20 faz para velocidade, e as duas coisas andam juntas. Cortar camadas rasas ([[wiki/concepts/metodo-de-repasse]], [[wiki/concepts/camada-diferente-abstracao-diferente]]) completa o ganho, porque [[wiki/concepts/modulo-profundo|classes profundas]] fazem mais trabalho por chamada.

## Relação com outros conceitos

- [[wiki/concepts/projetar-duas-vezes]]: aqui um dos desenhos é fixo, o ideal, e serve de régua para os outros.
- [[wiki/concepts/otimizacao-prematura]]: a técnica só entra depois da medição; não é otimização prematura.
- [[wiki/concepts/operacoes-caras]] e [[wiki/concepts/microbenchmark]]: o lado preventivo e o instrumento de medida do mesmo capítulo.
- `[external]` O par *fast path*/*slow path* da programação de sistemas (kernels, alocadores, *locks*) e as cláusulas de guarda são o mesmo desenho. O livro não usa esses nomes (leitura da wiki).

## Limites

- Faz sentido em caminhos de nanossegundos a microssegundos. Num backend dominado por rede e banco, o gargalo costuma estar em outro lugar (queries, chamadas em série) `[skill: tech-mentor-backend]`.
- Estado redundante como `availableAppendBytes` precisa ser mantido em toda operação que mexe no último *chunk*; o livro não mostra esse custo.

## Desempenho como o que importa (cap. 21)

A introdução de [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] usa a 20.4 como exemplo de [[wiki/concepts/decidir-o-que-importa]]: se o desempenho importa, o módulo se estrutura em torno das metas de desempenho, com o mínimo de chamadas e verificações no caminho crítico, e ainda limpo. A 21.1 classifica esse caso como restrição externa.

## Complexidade deixa lento (cap. 22)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] põe a lentidão entre os efeitos da complexidade, já no primeiro parágrafo: ela torna os sistemas difíceis de construir e manter "além de, muitas vezes, torná-los lentos". É a tese do cap. 20 levada ao resumo do livro.

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]: 20.3, o método; 20.4, o `Buffer` do RAMCloud
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]: claim do cap. 20 com os mesmos números
- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — introdução e 21.1: o caminho crítico da 20.4 como exemplo de estruturar em torno do que importa
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: complexidade muitas vezes deixa o sistema lento
