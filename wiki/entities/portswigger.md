---
type: entity
title: "PortSwigger"
aliases: ["portswigger", "web security academy"]
date_created: 2026-11-03
date_updated: 2026-12-11
source_count: 3
tags: [portswigger, appsec, laboratorio, pentest, csrf]
skill: tech-mentor-security
status: stub
---

# PortSwigger

Plataforma citada em [[wiki/sources/csrf-cross-site-request-forgery]] como origem do laboratório de [[wiki/concepts/csrf]], com um servidor de outra origem já disponível para hospedar e entregar o exploit. [external] O material aparece em [portswigger.net/web-security](https://portswigger.net/web-security/csrf), que documenta condições de ataque, defesas e [bypasses de `SameSite`](https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions). `[external — conhecimento geral, não conferido nesta ingestão]` É também a empresa do [[wiki/entities/burp-suite|Burp Suite]], ferramenta citada em [[wiki/concepts/pentest]].

## Web Security Academy

A página de abertura do tópico de CSRF agora está ingerida em [[wiki/sources/csrf-portswigger-web-security-academy]]: três condições, exploit por formulário e por GET, PoC gerado no Burp e três defesas, com links para labs de bypass. O texto promove o próprio Burp Suite Professional, o que a wiki marca como viés de fornecedor.

## Key sources

- [[wiki/sources/csrf-cross-site-request-forgery]] — laboratório com troca de e-mail vulnerável
- [[wiki/sources/csrf-portswigger-web-security-academy]]: página da Web Security Academy sobre CSRF
- [[wiki/sources/csrf-mdn-web-docs]]: a MDN remete à página de bypass de `SameSite` da Web Security Academy
