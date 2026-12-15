---
type: entity
title: "Erick Wendel"
aliases: ["Erick Wendel"]
date_created: 2026-07-21
date_updated: 2026-12-15
source_count: 5
tags: [criador-de-conteudo, node-js, testes, brasil, carreira, junior]
skill: tech-mentor-testing
status: stub
---

# Erick Wendel

Criador de conteúdo brasileiro sobre Node.js e testes automatizados, com quase 10 anos de programação. Defende um método próprio de trabalho estruturado em três pilares: entender a tarefa antes de codificar (via [[wiki/concepts/loop-de-confirmacao-de-entendimento]]), manter live reload/debug/testes integrados desde o início do projeto ([[wiki/concepts/setup-live-reload-debug-testes]]), e decompor toda tarefa em casos de teste antes de implementar ([[wiki/concepts/mapear-entrada-processamento-saida]]). Vende um treinamento próprio de ~4 horas sobre o tema (citado como "Método TJS"/"Método TDD"). Também produz conteúdo sobre carreira e educação em tecnologia — em [[wiki/sources/o-que-sobrou-pro-dev-junior-eric-wendel]], relata trabalhar na área desde 2014, atuar remotamente em inglês para empresas dos EUA, e refletir sobre como a IA está mudando (não eliminando) a posição de Dev Júnior.

**Open question — possível duplicata:** uma transcrição de vídeo sobre Grafana Cloud/OpenTelemetry ingerida em 2026-08-06 tem o nome do canal distorcido pelo reconhecimento de fala como "Eric Wend"/"Eric Winda" — foneticamente muito mais próximo de "Erick Wendel" do que da entidade [[wiki/entities/eric-lenda]] (à qual essa fonte acabou sendo atribuída, por sobreposição de tema com uma fonte anterior já catalogada sob esse nome). Não descartada a hipótese de que [[wiki/entities/eric-lenda]] e esta página sejam a mesma pessoa. Reforço em 2026-08-17: o vídeo sobre Dev Júnior traz a mesma auto-apresentação oral, "eu sou Eric Wend", e tem tema (carreira/educação) mais próximo do perfil já descrito nesta página do que do perfil técnico de observabilidade de `eric-lenda.md` — atribuído aqui, mas a ambiguidade de identidade continua sem resolução. Não mesclado — precisa de confirmação humana antes de qualquer merge de identidade.

## Gatilho de Vídeo Alheio Sobre Requisitos de Pleno

[[wiki/sources/o-que-esperam-de-pleno-2026-revisao]] registra Erick Wendel não como autor, mas como gatilho: ele tuitou marcando o apresentador de outro canal ao encontrar um vídeo antigo desse apresentador (4 anos, ~51 mil visualizações) sobre requisitos de pleno — motivando a releitura ponto a ponto que constitui essa fonte. Sinal adicional (não conclusivo) de que Erick Wendel é referência recorrente e reconhecida no nicho de conteúdo de carreira/educação em programação no Brasil.

## Consultoria em performance

Em [[wiki/sources/cpu-profiling-nodejs-inspector-autocannon-erick-wendel]], apresenta-se como consultor de performance em aplicações JavaScript, com clientes cujas aplicações travavam sob muitos usuários. Mostra [[wiki/concepts/cpu-profiling]] com o módulo nativo `node:inspector/promises`, que diz ter ajudado a implementar no Node.js (não conferido), e [[wiki/concepts/teste-de-carga]] com autocannon. Vende o treinamento JavaScript Expert.

## Alternativa ao `console.log`

Em [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]], do começo do canal ("mil inscritos em apenas um mês"), mostra o pacote [[wiki/entities/debug-npm|debug]] no Express e recomenda [[wiki/entities/pino]] ou Winston em produção. Cita um artigo seu no freeCodeCamp. O argumento do `console.log` síncrono volta em [[wiki/sources/5-dicas-performance-javascript]].

## Key Sources

- [[wiki/sources/3-pilares-testes-automatizados-produtividade]]
- [[wiki/sources/o-que-sobrou-pro-dev-junior-eric-wendel]] — reflexão sobre o futuro do Dev Júnior na era da IA; comparação de sua trajetória com a dos irmãos que estão começando agora
- [[wiki/sources/o-que-esperam-de-pleno-2026-revisao]] — citado como gatilho (tweet) de um vídeo de outro apresentador sobre requisitos de pleno, não como autor
- [[wiki/sources/cpu-profiling-nodejs-inspector-autocannon-erick-wendel]]: CPU profiling com `node:inspector/promises` e autocannon num caso de consultoria; diz ter contribuído com o módulo (não conferido)
- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: pacote debug no lugar de console.log; Pino e Winston em produção
