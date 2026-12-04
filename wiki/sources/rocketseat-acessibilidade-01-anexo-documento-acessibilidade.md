---
type: source
title: "Acessibilidade: documento de apoio do módulo (Notion, Joseph Oliveira, Rocketseat)"
aliases: ["documento Notion de acessibilidade", "Acessibilidade (Notion)", "Rocketseat acessibilidade documento"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [acessibilidade, a11y, wcag, wcag-2-1, criterios-de-sucesso, contraste, alt-text, teclado, aria, radix-ui, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/rocketseat-acessibilidade-01-anexo-documento-acessibilidade.md"
source_url: "https://efficient-sloth-d85.notion.site/Acessibilidade-e51b21ba35e64e99b0075a8702338af2"
author: "Joseph Oliveira"
date_published: ""
date_ingested: 2026-12-04
---

# Acessibilidade: documento de apoio (Notion, Joseph Oliveira)

## TL;DR

Documento público no Notion, "escrito com 💜 por [[wiki/entities/joseph-oliveira|Joseph Oliveira]]", que as aulas 01 e 02 do módulo de acessibilidade da [[wiki/entities/rocketseat]] percorrem. Resume a [[wiki/concepts/wcag]] 2.1:

- **Definição ampliada:** [[wiki/concepts/acessibilidade]] é "tornar a experiência da Web melhor para todos", não só para pessoas com deficiência. A legenda serve a quem é surdo, a quem está num ambiente barulhento e a quem prefere ler.
- **Três motivos para usar ferramentas de acessibilidade:** preferência pessoal, deficiência ou impedimento temporário.
- **Origem:** a [[wiki/entities/web-accessibility-initiative|WAI]], criada em 1997, iniciou a WCAG.
- **POUR:** perceptível, operável, compreensível, robusto.
- **Contagem:** WCAG 2.0 tem 61 critérios; a 2.1 tem 78 (17 novos). Por nível: A = 30, AA = +20, AAA = +28.
- **Doze critérios comentados**, cada um com o nível e quem se beneficia: 1.1.1, 1.4.3, 1.4.4, 1.4.6, 2.1.1, 2.1.3, 3.1.1, 3.1.3, 3.2.3, 3.3.1, 4.1.3 e 1.4.7.
- **Bônus:** a [[wiki/entities/radix-ui]] para React, com navegação por teclado pronta.

## Key Claims

- "Critérios de sucesso são escritos como declarações testáveis que não são específicas de tecnologia."
- **Nível A:** "se você está iniciando, provavelmente o nível que você quer mirar é esse".
- **Nível AA:** "grandes times de desenvolvimento ao redor do mundo tentam atingir pelo menos o nível AA". Em alguns países, a lei obriga tipos específicos de site a oferecê-lo.
- **Nível AAA:** "não é obrigatório, pois alguns de seus critérios não são possíveis em alguns tipos de conteúdos".
- **1.1.1 Conteúdo não textual (A):** alternativa em texto para imagem, gráfico e áudio. Exceções: inputs, fundo e decoração, obras de arte sensoriais e testes cuja descrição entregaria a resposta. Meio: o atributo `alt` ([[wiki/concepts/texto-alternativo]]).
- **1.4.3 Contraste mínimo (AA):** varia com o tamanho do texto; logos são exceção. **1.4.6 Contraste melhorado (AAA):** "cores muito escuras em fundos muito claros, ou textos muito claros em fundos muito escuros" ([[wiki/concepts/razao-de-contraste]]).
- **1.4.4 Texto redimensionável (AA):** até 200% sem perder conteúdo ou função.
- **2.1.1 Teclado (A):** tudo operável pelo teclado "sem necessitar de um timing específico". **2.1.3 (AAA):** o mesmo sem a exceção dos movimentos do usuário ([[wiki/concepts/navegacao-por-teclado]]).
- **3.1.1 Idioma da página (A):** atributo `lang` no `<html>`, para leitores de tela e text-to-speech.
- **3.1.3 Abreviações (AAA):** mecanismo para mostrar a forma expandida.
- **3.2.3 Navegação consistente (AA):** a navegação repetida mantém a mesma ordem relativa entre páginas. Exemplos: o menu e o botão de pular para o conteúdo.
- **3.3.1 Identificação de erros (A):** erro de input detectado automaticamente é descrito em texto. Ajuda cegos e daltônicos, que não captam um erro só por cor ou ícone.
- **4.1.3 Mensagens de status (AA):** sucesso e erro são anunciados por voz assim que surgem ([[wiki/concepts/aria]]).
- **1.4.7 Som de fundo baixo ou nenhum (AAA):** sem som de fundo, ou desligável, ou 20 dB abaixo da voz ("em média 4 vezes mais baixo").
- "Um site que cumpre alguns dos critérios é melhor do que um site que não cumpre nenhum."

## Entities

- [[wiki/entities/joseph-oliveira]], [[wiki/entities/rocketseat]], [[wiki/entities/web-accessibility-initiative]], [[wiki/entities/w3c]], [[wiki/entities/radix-ui]].
- Tim Berners-Lee, citado na epígrafe ("o poder da Web está em sua universalidade"), sem página própria.

## Concepts

- [[wiki/concepts/acessibilidade]], [[wiki/concepts/wcag]], [[wiki/concepts/texto-alternativo]], [[wiki/concepts/razao-de-contraste]], [[wiki/concepts/navegacao-por-teclado]], [[wiki/concepts/tecnologia-assistiva]], [[wiki/concepts/aria]].

## Precisões e tensões com a wiki

- **Datado: a versão atual é a WCAG 2.2.** Ela virou Recomendação do W3C em out/2023 e é o que leis e contratos referenciam hoje `[skill: tech-mentor-frontend]` (`a11y/a11y-wcag3-motion-screenreaders.md`). `[external]` A 2.2 acrescenta 9 critérios e remove o 4.1.1 (Parsing), fechando em 86 (https://www.w3.org/TR/WCAG22/; confiança alta).
- **A WCAG 3.0 não saiu "até 2024".** Continua Working Draft, e a 2.x não será descontinuada até anos depois da 3 ficar pronta. `[skill: tech-mentor-frontend]`
- **"Nível A é o que quer mirar quem está iniciando" destoa da wiki.** A wiki registra AA como meta de mercado e de lei ([[wiki/concepts/wcag]]); o próprio documento diz isso no item seguinte. Só A é ponto de partida, não meta.
- **1.4.6 "cores muito escuras em fundos muito claros"** é a tradução informal de 7:1 em texto normal e 4,5:1 em texto grande. Os números ficam em [[wiki/concepts/razao-de-contraste]].
- **4.1.3 sem o "como":** o documento diz que a mensagem "será anunciada por voz", sem dizer o que faz isso acontecer. Na prática, é `role="status"` ou `aria-live="polite"` num contêiner que já existe no DOM antes da mensagem. `[skill: tech-mentor-frontend]` (`a11y/wcag-sdlc.md`). Ver [[wiki/concepts/aria]].
- **1.4.7 confere com a norma:** 20 dB equivalem a "cerca de quatro vezes mais baixo" na percepção. `[external]` https://www.w3.org/WAI/WCAG21/Understanding/low-or-no-background-audio.html
- **"Pessoas com deficiência física"** na conclusão: o documento quer dizer "com deficiência" em geral; os exemplos são sensoriais e cognitivos.

## Open Questions

- O documento não traz data. A pista é a 3.0 "prevista para até 2024", o que põe a escrita entre 2021 e 2023.

## Raw quotes

- "Um site que cumpre alguns dos critérios é melhor do que um site que não cumpre nenhum."

## Aulas que usam o documento

- [[wiki/sources/rocketseat-acessibilidade-01-introducao-a-acessibilidade-na-web]] (definição e motivação).
- [[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]] (WAI, POUR, níveis e critérios).
- [[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]] (critério do `lang`).
