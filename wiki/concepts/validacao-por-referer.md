---
type: concept
title: "Validação por Referer (defesa anti-CSRF)"
aliases: ["referer validation", "referer-based validation", "validação de referer", "checagem de referer"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_count: 2
tags: [csrf, referer, http-headers, appsec, defesa]
skill: tech-mentor-security
status: stub
---

# Validação por Referer (defesa anti-CSRF)

Defesa contra [[wiki/concepts/csrf]] em que a aplicação lê o header HTTP `Referer` e só aceita a requisição se ela veio do próprio domínio. Segundo a [[wiki/entities/portswigger]], costuma ser menos eficaz que a validação de [[wiki/concepts/csrf-token|token CSRF]] ([[wiki/sources/csrf-portswigger-web-security-academy]]).

## Por que é fraca

A fonte só afirma a fraqueza e remete à página de bypass, não ingerida. `[external — conhecimento geral, não conferido nesta ingestão]` Dois motivos usuais: o `Referer` pode faltar (política `Referrer-Policy`, privacidade), e aí a aplicação precisa decidir se aceita; e a comparação de domínio costuma ser feita com `contains` ou prefixo, que um domínio do atacante consegue imitar.

## Parentes

- O header `Origin`, que o [[wiki/entities/better-auth|Better Auth]] valida contra `trustedOrigins` (ver [[wiki/concepts/csrf]]). A OWASP trata a verificação de origem como defesa em profundidade.
- Fetch Metadata (`Sec-Fetch-Site`), citado na skill de segurança e ausente da fonte.
- [[wiki/concepts/http-headers]] — o `Referer` entre os demais cabeçalhos da requisição.

## Ausente na MDN

[[wiki/sources/csrf-mdn-web-docs]] não menciona `Referer` nem `Origin`. No lugar, usa [[wiki/concepts/fetch-metadata]] (`Sec-Fetch-Site`), que o navegador preenche sozinho e que a página atual não controla. A lacuna citada em "Parentes" (Fetch Metadata ausente da PortSwigger) agora tem página.

## Key Sources

- [[wiki/sources/csrf-portswigger-web-security-academy]] — terceira das defesas comuns, menos eficaz que o token
- [[wiki/sources/csrf-mdn-web-docs]]: não cita `Referer`; Fetch Metadata no lugar
