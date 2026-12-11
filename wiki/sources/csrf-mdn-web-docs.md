---
type: source
title: "Cross-site request forgery (CSRF) — MDN Web Docs"
aliases: ["csrf mdn", "mdn csrf", "mdn security attacks csrf"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/csrf-mdn-web-docs.md
source_url: "https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF"
author: "MDN Web Docs (contribuidores; página criada por wbamberg)"
date_published: 2025-03-21
date_ingested: 2026-12-11
source_count: 0
tags: [csrf, csrf-token, fetch-metadata, sec-fetch-site, requisicao-simples, cors, samesite, cookies, appsec, browser-security, mdn]
skill: tech-mentor-security
status: stable
---

# Cross-site request forgery (CSRF) — MDN Web Docs

## TL;DR

Guia de [[wiki/concepts/csrf|CSRF]] da seção Security da [[wiki/entities/mdn-web-docs|MDN]], criado em 2025-03-21 e alterado pela última vez em 2026-09-29 (histórico do repositório `mdn/content`). Mostra o ataque do banco com formulário autoenviado e a variante GET com `<img>`, e fixa três condições: requisição que altera estado, validação só por cookie, parâmetros previsíveis. Propõe **três defesas principais alternativas**: [[wiki/concepts/csrf-token|token CSRF]] (para formulários), [[wiki/concepts/fetch-metadata|Fetch Metadata]] (`Sec-Fetch-Site`) e [[wiki/concepts/requisicao-simples-cors|evitar requisições simples]] (para `fetch()`/XHR). [[wiki/concepts/samesite-cookie|`SameSite`]] fica como **defesa em profundidade**, nunca sozinho. Fecha com um checklist. Não menciona `Referer` nem `Origin`, ao contrário da [[wiki/sources/csrf-portswigger-web-security-academy|PortSwigger]].

## Key Claims

**Claim:** No CSRF, o atacante engana o usuário ou o navegador para fazer, a partir de um site malicioso, uma requisição HTTP ao alvo. A requisição leva as credenciais do usuário e o servidor executa a ação achando que ele quis.
**Evidence:** definição de abertura; exemplo do banco com formulário de campos ocultos e `form.submit()` no carregamento.
**Confidence:** alta. Mesmo mecanismo de [[wiki/sources/csrf-cross-site-request-forgery]] e da PortSwigger.

**Claim:** Um ataque CSRF é possível se o site (1) usa requisições HTTP para alterar estado, (2) usa só cookies para validar que o usuário está autenticado e (3) usa só parâmetros previsíveis.
**Evidence:** lista no fim da visão geral.
**Confidence:** alta. São as três condições da PortSwigger com outro vocabulário. A MDN fala em "cookies", não em credencial ambiente em geral; a PortSwigger inclui HTTP Basic e certificado ([[wiki/concepts/sessoes-http-cookies]]).

**Claim:** Se a ação usa GET, o ataque dispensa formulário: basta um link para uma página com `<img src=".../transfer?recipient=attacker&amount=1000">`.
**Evidence:** segundo exemplo.
**Confidence:** alta. Reforça [[wiki/concepts/metodos-http]]; o checklist manda evitar GET em requisição que altera estado.

**Claim:** O token CSRF é um valor imprevisível embutido pelo servidor na página e exigido de volta na requisição. Se mudar a cada uso, nem um token descoberto depois permite replay. Em formulário vai num campo oculto; em `fetch()`, pode vir de um cookie ou da página e seguir num header extra.
**Evidence:** seção *CSRF tokens*, com o exemplo da tag `csrf_token` do Django.
**Confidence:** alta. "Token num cookie, reenviado em header" é o padrão double-submit; a MDN não discute a versão ingênua, que a OWASP desaconselha ([[wiki/concepts/csrf-token]]).

**Claim:** Fetch Metadata são headers que o navegador adiciona sozinho. `Sec-Fetch-Site` diz se a requisição é `same-origin`, `same-site`, `cross-site` ou iniciada pelo usuário (`none`), e o servidor pode bloquear as entre sites.
**Evidence:** seção *Fetch metadata*, com middleware Express que só aceita `same-origin` e `same-site`.
**Confidence:** alta. `[skill: tech-mentor-security]` `security/browser-security.md` traz um middleware mais completo, que também usa `Sec-Fetch-Mode` e `Sec-Fetch-Dest`. Ver Open Questions sobre o header ausente e sobre `same-site`.

**Claim:** Formulários geram requisições simples, que passam entre origens sem bloqueio por compatibilidade histórica. `fetch()`/XHR com `Content-Type: application/json` ou com um header customizado deixam de ser simples e, por padrão, não são enviadas entre origens. O servidor confere a presença do header.
**Evidence:** seção *Avoiding simple requests*, com os dois `fetch()` de exemplo.
**Confidence:** alta para o mecanismo, que [[wiki/concepts/cors]] já registrava (POST `x-www-form-urlencoded` gravado mesmo bloqueado). Responde à questão aberta de [[wiki/sources/csrf-cross-site-request-forgery]] sobre APIs JSON. Inferência da wiki: a defesa por `Content-Type` só vale se o servidor **rejeitar** corpos com outro tipo; a página só diz isso explicitamente para o header customizado.

**Claim:** O [[wiki/concepts/cors|CORS]] desfaz essa defesa: o site fica vulnerável a CSRF a partir de uma origem se a resposta à requisição que altera estado trouxer `Access-Control-Allow-Origin` listando essa origem e `Access-Control-Allow-Credentials`.
**Evidence:** subseção *Non-simple requests and CORS*.
**Confidence:** alta. Liga [[wiki/concepts/cors-misconfiguration]] a CSRF, além do vazamento de leitura que a página da wiki já cobria. Precisão `[external]` da [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS#preflighted_requests): para requisição não simples, é a resposta do **preflight** que libera o envio.

**Claim:** `SameSite` não é defesa completa. `Strict` bloqueia o cookie em toda requisição entre sites, mas quem chega por link externo parece deslogado. `Lax` envia o cookie em navegação top-level com método seguro e é "significativamente mais fraco": o atacante dispara navegação top-level, e o *method override* faz um GET parecer POST.
**Evidence:** seção *Defense in depth: SameSite cookies*.
**Confidence:** alta. Diverge da skill, que chama `Lax` de mitigação "para maioria dos casos", e de [[wiki/sources/browser-security]], que diz que `Strict` "elimina" CSRF. Ver Open Questions.

**Claim:** Use `Lax` nos cookies que decidem se o usuário logado vê uma página e `Strict` nos usados em requisições que alteram estado.
**Evidence:** "orientação geral" da seção de `SameSite`.
**Confidence:** média. É recomendação, sem exemplo de implementação. Na prática pede dois cookies de sessão com papéis distintos (inferência da wiki).

**Claim:** `SameSite` protege contra outro **site**, não outra **origem**: `foo.example.org` e `bar.example.org` são o mesmo site. Quem depende dele confia em todos os subdomínios.
**Evidence:** último parágrafo da seção de `SameSite`, que remete à página de bypass da PortSwigger.
**Confidence:** alta. Mesmo ponto de [[wiki/concepts/same-origin-policy]] ("Origem não é site"), agora com fonte primária na wiki.

**Claim:** Checklist: mapear as requisições que alteram estado com cookie de sessão; usar ao menos uma defesa principal (token do framework para `<form>`, requisição não simples para `fetch()`/XHR, Fetch Metadata em qualquer caso); evitar GET; `SameSite=Strict` se der, `Lax` se precisar.
**Evidence:** seção *Defense summary checklist*.
**Confidence:** alta.

## Entities

[[wiki/entities/mdn-web-docs]], [[wiki/entities/express]], [[wiki/entities/portswigger]].

## Concepts

[[wiki/concepts/csrf]], [[wiki/concepts/csrf-token]], [[wiki/concepts/fetch-metadata]], [[wiki/concepts/requisicao-simples-cors]], [[wiki/concepts/samesite-cookie]], [[wiki/concepts/cors]], [[wiki/concepts/cors-misconfiguration]], [[wiki/concepts/same-origin-policy]], [[wiki/concepts/metodos-http]], [[wiki/concepts/http-headers]], [[wiki/concepts/fetch-api]], [[wiki/concepts/xmlhttprequest]], [[wiki/concepts/sessoes-http-cookies]], [[wiki/concepts/defense-in-depth]], [[wiki/concepts/validacao-por-referer]], [[wiki/concepts/owasp]].

## Open Questions

- **`SameSite` é defesa principal ou não?** A MDN e a OWASP o põem em defesa em profundidade. [[wiki/sources/browser-security]] diz que `Strict` "elimina CSRF", e a skill (`appsec-authn-authz.md`) usa `sameSite: 'lax'` como mitigação "para maioria dos casos". A MDN derruba as duas: `Lax` cai com navegação top-level e method override, e `Strict` cai com um subdomínio comprometido.
- **`Referer`/`Origin` ausentes:** a PortSwigger lista a [[wiki/concepts/validacao-por-referer|validação por `Referer`]] entre as três defesas comuns; a MDN nem a menciona e põe Fetch Metadata no lugar. Não é contradição de fato, é escolha do que recomendar.
- **Header ausente:** o exemplo da MDN nega a requisição sem `Sec-Fetch-Site` (navegador antigo ou cliente não-navegador). O middleware da skill deixa passar quando o header falta. A OWASP `[external]` aceita Fetch Metadata com fallback. A página não discute o caso.
- **`same-site` no exemplo:** o middleware aceita `same-site`, o que reintroduz a confiança em todos os subdomínios que a própria página critica no `SameSite` (inferência da wiki).
- **Por que `Content-Type` JSON basta?** Só se o servidor recusar `text/plain` com corpo JSON, que um formulário consegue enviar sem preflight. A página não diz; é inferência da wiki a partir da lista de tipos simples.
- **Subpáginas não ingeridas:** o guia [Fetch metadata](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Fetch_metadata) e [Local network access](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Local_network_access) ficam como candidatos.

## Quotes

> "Não é uma defesa completa, e é melhor considerá-lo um complemento a uma das outras defesas."

> "Na prática, se você depende da proteção same-site, precisa confiar em todos os subdomínios do seu site."

## Key sources (páginas que citam esta fonte)

- [[wiki/concepts/csrf]]
- [[wiki/concepts/csrf-token]]
- [[wiki/concepts/fetch-metadata]]
- [[wiki/concepts/requisicao-simples-cors]]
- [[wiki/concepts/samesite-cookie]]
- [[wiki/concepts/cors]]
- [[wiki/concepts/cors-misconfiguration]]
- [[wiki/concepts/same-origin-policy]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/http-headers]]
- [[wiki/concepts/fetch-api]]
- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/defense-in-depth]]
- [[wiki/concepts/validacao-por-referer]]
- [[wiki/concepts/owasp]]
- [[wiki/entities/mdn-web-docs]]
- [[wiki/entities/express]]
- [[wiki/sources/csrf-cross-site-request-forgery]]
- [[wiki/sources/csrf-portswigger-web-security-academy]]
- [[wiki/sources/browser-security]]
