---
type: entity
title: "Burp Suite"
aliases: ["burp", "burp suite professional", "burp suite community"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_count: 1
tags: [burp-suite, pentest, appsec, proxy, ferramenta]
skill: tech-mentor-security
status: stub
---

# Burp Suite

Ferramenta de teste de segurança web da [[wiki/entities/portswigger]], usada como proxy para interceptar e alterar requisições em [[wiki/concepts/pentest]].

## Na wiki

- **CSRF PoC generator** (edição Professional): a partir de uma requisição capturada, *Engagement tools / Generate CSRF PoC* gera o HTML do exploit de [[wiki/concepts/csrf]], sem os cookies, que o navegador da vítima anexa ([[wiki/sources/csrf-portswigger-web-security-academy]]). A fonte é do próprio fabricante.
- **Intruder** para brute force de login e enumeração, em [[wiki/sources/brute-force-painel-admin-vibe-coding-pizzaria-burp-ffuf-hydra]] (ver [[wiki/concepts/account-takeover]]).

## Key Sources

- [[wiki/sources/csrf-portswigger-web-security-academy]] — gerador de PoC de CSRF
- [[wiki/sources/brute-force-painel-admin-vibe-coding-pizzaria-burp-ffuf-hydra]] — Intruder contra painel admin
