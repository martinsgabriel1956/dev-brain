---
type: concept
title: "Comentários: O Quê, Não o Como"
aliases: ["comments explain what not how", "comentar propósito", "comentários clean code"]
date_created: 2026-04-29
date_updated: 2026-12-03
source_count: 8
tags: [comentarios, clean-code, refactoring, legibilidade, craftsmanship, coding-agents]
skill: tech-mentor-leadership
status: stub
---

## TL;DR

Comentários devem explicar o **propósito** (o quê) do código — nunca o mecanismo interno (o como). Se você precisa de um comentário para explicar como o código funciona, o código precisa ser refatorado para ser autoexplicativo.

## A Regra

- **Comentário bom:** explica *por que* uma decisão foi tomada, *o que* aquele bloco realiza no contexto do sistema
- **Comentário ruim:** explica passo a passo como o código executa internamente

Se o "como" não é óbvio pela leitura → refatore. Código legível dispensa explicação de mecanismo.

## Nuance na Era de Agentes: Comentário Como Contexto Recuperável

[[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]] não contradiz a regra acima, mas adiciona um motivo extra para manter comentários de propósito ("o quê"/"por quê") no próprio arquivo, específico de quando quem lê o código é um agente de IA: AI harnesses recuperam contexto via busca (grep) no arquivo que estão editando, não lendo documentação externa por completo. Um comentário de propósito bem colocado é, na prática, mais recuperável pelo agente do que a mesma informação num README ou spec separada — reforçando que "o quê"/"por quê" continua sendo o conteúdo certo do comentário, mas mudando o cálculo de custo-benefício de tê-lo no código versus só na documentação. Ver [[wiki/concepts/codebase-legibilidade-ia]] para o detalhamento completo desse caso.

## Relacionado

- [[comprimento-de-funcao]] — funções menores e menos complexas geralmente precisam de menos comentários
- [[indentacao-como-aviso]] — aninhamento excessivo gera código que "precisa" de comentários para ser entendido
- [[wiki/concepts/codebase-legibilidade-ia]] — por que comentários de propósito são mais recuperáveis por agentes do que documentação externa

## Comentar para desligar e para explicar (FrontPUSH)

Em [[wiki/sources/frontpush-css-classes-e-ids-seletores-link-style-css]], [[wiki/entities/nasser|Násser]] define comentário como "apagar alguma coisa da interpretação" sem perdê-la, ou explicar "esse trecho no código faz isso e isso", e recomenda "demais, principalmente na parte de lógica". As duas coisas batem com esta página: desligar código é papel do controle de versão, e explicar o que o trecho faz é o comentário de "como".

## Sintaxe dos comentários em JavaScript (JavaScript Ninja)

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], os dois formatos: `//` até o fim da linha e `/* */` para uma ou várias linhas, que o JavaScript "simplesmente ignora e não interpreta". Usos citados: "dizer o que está sendo feito naquele momento" (o "como" que esta página desaconselha) e "marcar alguns trechos de código". Bloco não aninha ([[wiki/concepts/estrutura-lexica-javascript]]).

## Tensão com Ousterhout (cap. 12)

[[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] concorda com esta página no "por quê": comentários capturam o que estava na cabeça do projetista e não cabe no código (12.5). Diverge na regra "se o como precisa de comentário, refatore". Ousterhout concede que bom design reduz comentários dentro do corpo dos métodos, mas critica a troca de um comentário por um método extraído com nome longo, a técnica de *Clean Code* (12.6), e dá como conteúdo legítimo de comentário uma peculiaridade de hardware que justifica um trecho complicado (12.5). Leitura da wiki: a regra desta página vale para o "como" que um nome melhor resolve; não vale para o "como" que depende de um fato externo ao código.

## Mais uma fonte do lado "o quê"

[[wiki/entities/matheus-leandro-ferreira]] pede ao iniciante que comente "o que aquele bloco de código faz". Na mesma aula, diz que bons nomes tornam o código autoexplicativo. Ele trata as duas coisas como complementares, não como substitutas.

## Ousterhout usa o mesmo título (cap. 13.6)

A 13.6 de [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] se chama "o que e por que, não como". Concorda com esta página no conteúdo do comentário de implementação: dizer o que o bloco faz e por que existe (um *workaround* de bug, citando o ID no rastreador). Diverge na consequência: em vez de "se o como precisa de comentário, refatore", diz que, sabendo o quê, o como fica fácil de entender, e pede um comentário antes de cada bloco principal de um método longo ("Fase 1: ...") sem mandar quebrá-lo. Leitura da wiki: a tensão registrada no cap. 12 diminui; sobra a divergência sobre dividir métodos longos ([[wiki/concepts/comprimento-de-funcao]]).

## Comentário como terceira opção (cap. 18)

[[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] dá aos comentários dois papéis. Na 18.1, compensam o código não óbvio que não dá para evitar, escritos a partir do que vai confundir o leitor. Na 18.2, dizem **quando** um handler de eventos é invocado e avisam, no fim do `main`, que a aplicação segue em outras threads. A 18.3 os põe em terceiro lugar, depois de reduzir a informação necessária e de seguir convenções. É o ponto em que Ousterhout chega mais perto desta página: código óbvio precisa de menos comentários ([[wiki/concepts/codigo-obvio]]).

## Key Sources

- [[wiki/sources/estilo-de-codigo-convencoes]]
- [[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]] — comentários como contexto recuperável via grep por agentes de IA
- [[wiki/sources/frontpush-css-classes-e-ids-seletores-link-style-css]]: comentário como "desligar" código e como explicação; tensão com esta página
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: // e /* */
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — cap. 12 de Ousterhout: concorda no "por quê", diverge da troca de comentário por método extraído
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: comentar o que o bloco faz + nomes autoexplicativos
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.6: "o que e por que, não como" para comentários de implementação; sem a regra de refatorar
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — 18.1–18.3: comentários compensam o não óbvio inevitável; terceira opção depois de simplificar e seguir convenções
