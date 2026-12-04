---
type: concept
title: "jQuery"
aliases: ["JQuery", "write less do more"]
date_created: 2026-08-04
date_updated: 2026-12-04
source_count: 5
tags: [jquery, javascript, frontend, dom, legado, biblioteca]
skill: tech-mentor-backend
status: stub
---

# jQuery

Biblioteca JavaScript criada em 2006 por [[wiki/entities/john-resig]] para resolver a fragmentação de implementações de DOM e JavaScript entre navegadores da época (Firefox vs. Internet Explorer vs. outros). Tarefas simples — selecionar elementos, manipular HTML, fazer uma requisição Ajax — exigiam código extenso e conhecimento específico das diferenças entre engines. jQuery ofereceu uma API única para manipulação de DOM, eventos, animações e chamadas assíncronas, sob o lema "write less, do more".

## Auge (2007–2013)

Adoção quase universal em projetos web, turbinada por um ecossistema de plugins (jQuery UI, jQuery Mobile, DataTables) e pelas primeiras versões do Bootstrap, que dependiam de jQuery.

## Por que perdeu espaço

Dois movimentos simultâneos, a partir de meados dos anos 2010: (1) navegadores passaram a seguir padrões web com muito mais consistência, reduzindo a necessidade de uma camada de compatibilidade; (2) o próprio JavaScript absorveu boa parte do que só jQuery oferecia, com o ECMAScript 2015 (ES6). Em paralelo, frameworks baseados em componentes e gerenciamento de estado ([[wiki/entities/react]], Vue, Angular) mudaram o paradigma de construção de interface, reduzindo ainda mais o espaço do jQuery em projetos novos.

## Por que ainda está em produção

Extremamente presente em aplicações corporativas, sistemas internos e portais construídos ao longo da última década. Raramente escolhida para projetos novos, mas segue com manutenção ativa — release estável em 17/01/2026, quase 20 anos após seu lançamento.

Em [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]], [[wiki/entities/nasser|Násser]] dá o jQuery como prova de que o JavaScript era "um pouco arcaico" antes do ES6: a biblioteca "implementava essas questões que o JavaScript ainda não tinha" e hoje perde procura porque o JS nativo "já faz o que ele fazia". A substituição veio mais das APIs do DOM (`querySelectorAll`, `classList`, `fetch`) do que da especificação [[wiki/concepts/ecmascript]].

## Key Sources

- [[wiki/sources/tecnologias-hype-passado-soap-xml-esb-jquery-cobol]]

## Key sources (adição 2026-10-14)
- [[wiki/sources/historia-do-front-end-akita-ep4]] — 1ª geração de bibliotecas de compatibilidade entre navegadores ([[wiki/concepts/biblioteca-javascript-de-compatibilidade]])
- [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]]: FrontPUSH, JavaScript aula 01: jQuery como sintoma do JS pré-ES6

## No React: The Complete Guide (Maximilian Schwarzmüller)

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]]: com jQuery "percorrer o DOM é mais fácil", mas o problema de estado continua ([[wiki/sources/react-the-complete-guide-05-por-que-usar-react]]); "não tanto uma alternativa" ao React, porque trata "só de percorrer o DOM e selecionar elementos" ([[wiki/sources/react-the-complete-guide-06-alternativas-ao-react]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-05-por-que-usar-react]]
- [[wiki/sources/react-the-complete-guide-06-alternativas-ao-react]]
