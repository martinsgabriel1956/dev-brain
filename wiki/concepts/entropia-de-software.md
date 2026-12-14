---
type: concept
title: "Entropia de Software"
aliases: ["software entropy", "software decay", "degradação de código"]
date_created: 2026-07-27
date_updated: 2026-12-14
source_count: 9
tags: [refactoring, tech-debt, craftsmanship, design-de-software, code-rot, big-ball-of-mud]
skill: tech-mentor-backend
status: draft
---

# Entropia de Software

Tendência natural de um sistema de software degradar estruturalmente com o tempo, mesmo sem qualquer erro deliberado — cada nova funcionalidade, cada correção sob pressão de prazo, empurra o design um pouco para longe da organização original. Em inglês, o termo usado é *decay* ("o código vai degradando").

## Relação com refatoração

[[wiki/concepts/refatoracao]] é apresentada em [[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]] como o mecanismo prático para conter essa entropia: cada pequena refatoração — comparada a podar plantas daninhas e galhos em excesso num jardim — reduz a chance do sistema degradar further ao longo do tempo. A fonte usa a analogia de jardinagem do *Pragmatic Programmer*, em contraste deliberado com a analogia mais comum de construção civil: diferente de um prédio, o código é "vivo" e precisa de manutenção contínua, não apenas construção inicial correta.

Essa é a mesma dinâmica descrita, com outro vocabulário, em [[wiki/concepts/god-object]] (como uma classe limpa vira uma God Class sprint a sprint) e em [[wiki/concepts/tech-debt-como-ferramenta]] (débito técnico acumulado sem pagamento).

## Entropia como causa da Big Ball of Mud

[[wiki/sources/codigo-espaguete-wikipedia|Foote & Yoder]] listam a entropia de software — ao lado de pressão de negócio e rotatividade de desenvolvedores — como uma das três forças que tornam a [[wiki/concepts/big-ball-of-mud|Big Ball of Mud]] o estado *default* de sistemas de vida longa. A entropia não é o anti-padrão em si; é o vetor que empurra qualquer sistema em direção a ele na ausência de manutenção deliberada. É a mesma metáfora física da origem do [[wiki/concepts/code-espaguete|código espaguete]] ([[wiki/entities/richard-hamming|Hamming]]): a bagunça se acumula como subproduto de correções, não como decisão.

## Relacionado

[[wiki/concepts/refatoracao]] · [[wiki/concepts/tech-debt-como-ferramenta]] · [[wiki/concepts/god-object]]

## Entropia Histórica: o que as Métricas Não Capturam

[[wiki/sources/spec2cobolrot-envelhecer-cobol-com-ia-complexidade-vs-entropia-historica]] separa o rastro estrutural da entropia (GO TO, variáveis sobrando, complexidade ciclomática) da sua causa histórica: décadas de regras de negócio implementadas por equipes diferentes, cada uma "localmente justificável" e nunca reorganizada como um todo. O paper Spec2COBOLRot mostrou `[external]` que fabricar o rastro não reproduz a causa. Ver [[wiki/concepts/entropia-historica-vs-complexidade-estrutural]].

## Contraste: complexidade incremental (Ousterhout)

Ousterhout descreve o mesmo acúmulo sem a metáfora física: a complexidade vem de centenas ou milhares de pequenas dependências e obscuridades, cada uma aceita porque "não é nada demais" ([[wiki/concepts/complexidade-incremental]], [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]). A entropia sugere uma degradação natural; Ousterhout fala em soma de escolhas, e a resposta dele é "tolerância zero" na hora de cada mudança. As duas leituras levam à manutenção contínua.

## Duas jardinagens no Pragmatic Programmer

O prefácio do livro ([[wiki/sources/programador-pragmatico-prefacio-primeira-edicao]]) também usa um gramado, mas para o programador, não para o código: o jardineiro de Eton e o [[wiki/concepts/kaizen]] de pequenos cuidados diários. A analogia de jardinagem do código, citada acima via vídeo, é outra passagem do livro e segue sem conferência na fonte primária.

## Entropia como curva de produtividade (Fowler)

[[wiki/sources/design-stamina-hypothesis-martin-fowler]] desenha a entropia como gráfico: sem esforço de design, a base de código se deteriora, fica mais difícil de mudar e a produtividade (inclinação da curva de funcionalidade acumulada) cai. Ver [[wiki/concepts/design-stamina-hypothesis]].

## Cruft se acumula onde há mudança (Fowler, 2019)

[[wiki/sources/technical-debt-martin-fowler]] nomeia o resultado da entropia como [[wiki/concepts/cruft]] e diz onde ele cresce: onde se muda código sem atenção à qualidade interna. Mais mudanças, mais risco. Daí a recomendação de tolerância zero nas áreas de muita atividade.

## Fonte primária: Tópico 3 do Pragmatic Programmer

O Tópico 3 ([[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]) dá a versão do livro em primeira mão. Chama a desordem de apodrecimento de software (*software rot*), trata "dívida técnica" como o nome otimista ("provavelmente não vão" pagar) e diz que o principal fator é a psicologia ou cultura do projeto. O gatilho é a primeira falha ignorada: [[wiki/concepts/janelas-quebradas]]. A falha vizinha, não perceber a mudança lenta, é o [[wiki/concepts/sapo-fervido]] do Tópico 4. A jardinagem do código, que esta página atribui ao livro via vídeo, não aparece no Tópico 3.

## Key Sources

- [[wiki/sources/programador-pragmatico-prefacio-primeira-edicao]] — gramado de Eton como kaizen do programador, distinto da jardinagem do código
- [[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]]
- [[wiki/sources/por-que-code-bases-degradam-estrategias-code-rot]] — enumera as quatro forças da degradação (requisitos sobre arquitetura estática, perda de contexto entre equipes, hotfix sob pressão, casos não previstos) e propõe contramedidas majoritariamente organizacionais contra o code rot
- [[wiki/sources/codigo-espaguete-wikipedia]] — entropia como uma das três forças que geram a Big Ball of Mud
- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] — complexidade incremental como leitura alternativa da entropia

## Key sources (adição 2026-10-30)

- [[wiki/sources/spec2cobolrot-envelhecer-cobol-com-ia-complexidade-vs-entropia-historica]] — entropia como acúmulo de soluções localmente justificáveis; complexidade estrutural ≠ entropia histórica
- [[wiki/sources/design-stamina-hypothesis-martin-fowler]] — deterioração da base de código como queda da inclinação da curva de produtividade
- [[wiki/sources/technical-debt-martin-fowler]] — cruft cresce onde há mais mudanças sem cuidado com qualidade interna
- [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]] — Tópico 3 em primeira mão: software rot, cultura como fator principal, janelas quebradas
