---
type: concept
title: "Regex (Expressões Regulares)"
aliases: ['regex', 'regexp', 'expressão regular']
date_created: 2026-10-14
date_updated: 2026-12-01
source_count: 2
tags: [regex, texto, cs-fundamentals, perl]
skill: tech-mentor-frontend
status: stub
---

# Regex (Expressões Regulares)

Notação para casar padrões em texto. [[wiki/entities/fabio-akita]] ([[wiki/sources/historia-do-front-end-akita-ep4]]) diz que o mundo conheceu regex via Perl no CGI e a coloca como item obrigatório de estudo para quem manipula strings. Ver [[wiki/concepts/cgi-common-gateway-interface]].

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], `replace` com string troca só a primeira ocorrência, e a aula usa `split`/`join` para trocar todas. `[external]` O caminho com regex é `replace(/n/g, 'z')`; desde o ES2021, `replaceAll('n', 'z')` (verificado no Node 22) ([[wiki/concepts/metodos-de-string-javascript]]).

## Key sources

- [[wiki/sources/historia-do-front-end-akita-ep4]]
- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: replace só troca a primeira; /g e replaceAll
