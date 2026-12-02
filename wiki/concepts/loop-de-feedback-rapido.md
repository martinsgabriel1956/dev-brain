---
type: concept
title: "Loop de Feedback Rápido"
aliases: ["10.000 feedbacks", "fast feedback loop", "iteração rápida"]
date_created: 2026-09-14
date_updated: 2026-12-01
source_count: 3
tags: [carreira, feedback, aprendizado, mentalidade, iteracao]
skill: tech-mentor-leadership
status: draft
---

# Loop de Feedback Rápido

Ciclo de: fazer algo → observar o resultado real (usuário, colega, output, mercado) → ajustar → repetir, no menor intervalo de tempo possível. Apresentado em [[wiki/sources/6-conselhos-carreira-programador-10-anos-experiencia]] como "o nome do jogo" em qualquer área de software — o conselho de carreira mais universal e o único que "sempre vai ser verdade".

## Exemplos do mecanismo

- Lançar uma feature e observar a reação real do usuário, não a reação imaginada.
- Pedir revisão de código a um colega antes de considerar a tarefa pronta.
- Aplicar um artigo lido no mesmo dia, para testar se de fato foi entendido e é útil na prática.
- Comparar o output de um modelo de IA novo (ex.: Claude Code) contra o anterior, em vez de assumir que é melhor.
- Mandar currículos e tratar a resposta (ou ausência de resposta) das empresas como dado, não como veredito pessoal.

## O que trava o loop: medo do feedback negativo

Medo de rejeição e de o ego sofrer com feedback negativo é o principal bloqueio ao ciclo, especialmente no início de carreira. Quanto mais feedback negativo é coletado e processado — em vez de evitado — mais rápida é a melhoria. Evitar feedback é, na prática, evitar a própria melhoria.

**Analogia dos simulados:** estudar para uma prova com simulados oferece feedback imediato sobre exatamente o que está errado, permitindo corrigir antes da prova real. O mesmo princípio se aplica a treinar em academia com instrutor observando (corrige o erro de execução na hora) vs. sem observação (erro não corrigido, progresso trava).

## Reformulação da regra das 10.000 horas

A fonte propõe substituir "10.000 horas de prática" por **"10.000 feedbacks"** — 10.000 iterações, 10.000 melhorias de processo, 10.000 tópicos errados e corrigidos. O eixo relevante não é tempo investido, é número de ciclos completos de ajuste com base em resultado observado.

## Aplicação no dia a dia de programador

- Colher feedback (perguntar) **antes** de começar uma tarefa ambígua, não durante ou depois.
- Quebrar tarefas grandes em tarefas pequenas — feedback chega mais rápido em unidades pequenas.
- Comunicar bloqueios o mais rápido possível; compartilhamento de progresso frequente acelera a correção de direção.
- Usar testes automatizados como fonte estruturada de feedback sobre corretude.
- Aprender com o erro dos outros via revisão de código e leitura de terceiros — feedback "de segunda mão" que acelera sem exigir cometer o próprio erro.

## Relação com feedback contínuo e diário

[[wiki/concepts/feedback-continuo-diario]] já documentava, via [[wiki/entities/fabio-akita]], um framework mais estruturado de feedback no ambiente de trabalho (code review como mentoria, distinção feedback real vs. elogio vazio). Este conceito generaliza a mesma lógica para além do ambiente de trabalho — currículo, projetos pessoais, aprendizado individual — e adiciona a reformulação quantitativa "10.000 feedbacks" como heurística de mentalidade, sem o detalhamento de técnica (SBI, etc.) já presente na outra página.

## Ver também

- [[wiki/concepts/feedback-continuo-diario]] — versão aplicada ao ambiente de trabalho, com técnica de entrega de feedback
- [[wiki/concepts/extreme-ownership]] — ownership como complemento citado na mesma fonte: sem se importar com o resultado, o loop de feedback não é sustentado

## Versão Mínima em Processo de Software

[[wiki/concepts/ciclo-basico-da-agilidade]] ([[wiki/entities/dave-thomas]]) põe o ajuste a partir do aprendido no centro do desenvolvimento: ver onde está, passo pequeno, ajustar, repetir. É este loop aplicado ao código e à entrega, segundo [[wiki/sources/agile-is-dead-long-live-agility-dave-thomas]].

## Key Sources

- [[wiki/sources/6-conselhos-carreira-programador-10-anos-experiencia]]
- [[wiki/sources/agile-is-dead-long-live-agility-dave-thomas]] — o loop como núcleo da agilidade
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]] — viscosidade de ambiente (Martin): compilação e testes lentos empurram para atalhos
