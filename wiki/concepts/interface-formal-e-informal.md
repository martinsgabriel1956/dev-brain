---
type: concept
title: "Interface Formal e Informal (Ousterhout)"
aliases: ["interface formal", "interface informal", "formal and informal interface", "interface vs implementação", "interface e implementação"]
date_created: 2026-11-25
date_updated: 2026-12-02
source_count: 5
tags: [design, ousterhout, interface, modulo-profundo, documentacao, contrato]
skill: tech-mentor-backend
status: stub
---

# Interface Formal e Informal (Ousterhout)

## TL;DR

Para [[wiki/entities/john-ousterhout]], a interface de um módulo é **tudo o que um desenvolvedor de outro módulo precisa saber para usá-lo** ([[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]], seções 4.1 e 4.2). Ela tem parte **formal**, escrita no código e parcialmente verificada pela linguagem, e parte **informal**, que só se descreve em comentários. Para a maioria das interfaces, a informal é maior e mais complexa.

## Interface e implementação

Todo módulo tem duas partes. A interface descreve **o que** o módulo faz, não **como**. A implementação é o código que cumpre as promessas da interface. Quem trabalha num módulo precisa entender a interface e a implementação dele, mais as interfaces dos módulos que ele chama. Não deveria precisar entender as implementações dos outros. Módulo, aqui, é qualquer unidade com interface e implementação: classe, método, função, subsistema ou serviço.

## As duas partes

| | Formal | Informal |
|---|---|---|
| Onde está | No código | Em comentários |
| Quem verifica | A linguagem, em parte | Ninguém |
| Método | Assinatura: nomes e tipos dos parâmetros, retorno, exceções | Comportamento de alto nível (ex.: a função apaga o arquivo passado) |
| Classe | Assinaturas dos métodos públicos, variáveis públicas | Restrições de uso (ex.: chamar um método antes de outro) |
| Tamanho típico | Menor | Maior e mais complexa |

A regra que decide o que entra: "se um desenvolvedor precisa saber de uma informação específica para conseguir usar um módulo, então essa informação faz parte da interface do módulo". Uma dependência de ordem entre métodos, que a linguagem não vê, faz parte da interface tanto quanto a assinatura.

## Por que importa

- **Elimina incógnitas desconhecidas.** Uma interface claramente especificada diz exatamente o que é preciso saber. Ver [[wiki/concepts/sintomas-de-complexidade-ousterhout]].
- **Mede o custo do módulo.** A complexidade de interface que conta para a [[wiki/concepts/modulo-profundo|profundidade]] inclui a parte informal. Um método com assinatura curta e restrições de uso escondidas tem interface larga.
- **Justifica o comentário de interface.** Se a parte maior da interface só existe em comentário, o comentário é parte do design, não enfeite. Ver [[wiki/concepts/comentarios-como-ferramenta-de-design]].
- **Especificação formal não substitui.** Em nota de rodapé, o autor diz que linguagens de especificação formal existem, quase todas em pesquisa, mas que uma interface em linguagem natural tende a ser mais compreensível. É opinião dele.

## Relação com outros conceitos

- [[wiki/concepts/abstracao]]: a interface é a abstração que o módulo oferece; detalhe importante fora da interface vira falsa abstração.
- [[wiki/concepts/causas-de-complexidade-ousterhout]]: a assinatura de um método é uma dependência; a parte informal mal documentada é obscuridade.
- [[wiki/concepts/contrato-de-api]]: o mesmo par formal/informal aparece em APIs (schema vs. semântica).
- [[wiki/concepts/classite]]: cada classe nova soma interface para aprender.

## Parâmetros de configuração como interface (cap. 8)

Cada [[wiki/concepts/parametro-de-configuracao]] é parte da interface: o usuário precisa saber que existe, o que controla e que valor escolher. [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] trata isso como complexidade empurrada para cima e pede padrões razoáveis para o caso comum.

## A parte informal só existe em comentário (cap. 12)

A 12.1 ([[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]) volta à divisão: só uma pequena parte da interface, como as assinaturas, pode ser especificada no código. A descrição de alto nível do método, o significado do resultado e as condições em que faz sentido chamá-lo só cabem em comentários. Exemplo: a declaração de um `substring(start, end)` não diz se `end` entra nem o que acontece se `start > end`. A conclusão é mais forte que a do cap. 4: sem comentários, a única abstração de um método é a declaração, e ela não basta.

## O que vai no comentário de interface (cap. 13)

A 13.5 de [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] transforma a parte informal em lista. Para uma classe: a abstração em alto nível, o que cada instância representa e as limitações (ex.: só uma *thread*). Para um método: comportamento visto por quem chama; cada argumento e o retorno com restrições e dependências entre eles; efeitos colaterais; exceções; pré-condições. Nada de implementação. O critério de inclusão é o mesmo do cap. 4, aplicado na 13.9: a função de comparação do `IndexLookup` entra (o usuário precisa saber), o formato das mensagens e o tratamento de falhas escondidas não.

## Escrever a parte informal antes do corpo (cap. 15)

A 15.2 de [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] põe a parte informal no começo do processo: comentários de interface e assinaturas dos métodos públicos com corpo vazio, iterados até a estrutura parecer certa. Escrever o comentário de interface antes do corpo ajuda a focar na abstração "sem se distrair com a sua implementação", o que evita a contaminação descrita na 13.5.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]]: definição de interface e implementação (4.1), parte formal e informal (4.2), nota de rodapé sobre especificação formal
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] — cap. 8: parâmetros de configuração aumentam a interface
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — 12.1: declaração sem comentário não é abstração suficiente; exemplo do `substring`
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.5: checklist do comentário de interface de classe e de método; 13.9: o que entra
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — 15.2: comentário de interface e assinatura antes do corpo
