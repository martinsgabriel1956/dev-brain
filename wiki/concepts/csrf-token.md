---
type: concept
title: "Token CSRF"
aliases: ["csrf token", "anti-csrf token", "synchronizer token"]
date_created: 2026-11-03
date_updated: 2026-12-11
source_count: 3
tags: [csrf, csrf-token, seguranca, formularios, appsec]
skill: tech-mentor-security
status: draft
---

# Token CSRF

Valor único e imprevisível gerado pelo backend, compartilhado com o cliente e exigido em toda ação sensível. O site do atacante consegue disparar a requisição, mas não consegue preencher o token, porque teria de adivinhá-lo ([[wiki/sources/csrf-cross-site-request-forgery]]). É a defesa direta contra [[wiki/concepts/csrf]].

Tira do ataque uma das condições de que ele precisa. A [[wiki/entities/portswigger|PortSwigger]] lista três: ação relevante, sessão só por cookie e nenhum parâmetro imprevisível. Define o token como valor "único, secreto e imprevisível" gerado no servidor e o põe à frente da [[wiki/concepts/validacao-por-referer|validação por `Referer`]], menos eficaz ([[wiki/sources/csrf-portswigger-web-security-academy]]).

## Exemplo na fonte

No laboratório, o formulário de troca de e-mail envia apenas o novo e-mail. A correção proposta é o backend inserir o valor do token no próprio formulário.

## O que a fonte não diz

[external] Segundo o [cheat sheet da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html):

- Primeiro, use a proteção embutida do framework, se houver. Só na falta dela se implementa token à mão.
- O token deve ser único por sessão, secreto e imprevisível.
- Software com estado usa *synchronizer token*; sem estado, *double-submit cookie* assinado. A versão ingênua do double-submit é desaconselhada.
- [[wiki/concepts/xss]] derruba todas as mitigações de CSRF, porque o script injetado roda na origem da aplicação. Inferência da wiki: é ele que consegue ler o token do formulário.

## Relação com outros conceitos

- [[wiki/concepts/samesite-cookie]] — defesa complementar, no navegador
- [[wiki/concepts/oauth2]] — o parâmetro `state` cumpre papel análogo no fluxo de login (inferência da wiki; a fonte não trata de OAuth)
- [[wiki/concepts/sessoes-http-cookies]] — o envio automático de cookies é o que torna o token necessário

## Na MDN

[[wiki/sources/csrf-mdn-web-docs]] põe o token como primeira das três defesas principais, a mais comum quando a requisição sai de um `<form>`. Acrescenta: se o token **muda a cada uso**, nem um token vazado depois permite replay; em `fetch()`, o token pode vir de um cookie ou da página e seguir num header extra (o formato double-submit, sem a ressalva da OWASP sobre a versão ingênua); e frameworks já trazem a proteção, como a tag `csrf_token` do Django. O pré-requisito é mapear todas as requisições que alteram estado. Para `fetch()`/XHR, a MDN oferece alternativas sem token: [[wiki/concepts/requisicao-simples-cors]] e [[wiki/concepts/fetch-metadata]].

## Key sources

- [[wiki/sources/csrf-cross-site-request-forgery]] — o token como primeira defesa; ausência dele no laboratório
- [[wiki/sources/csrf-portswigger-web-security-academy]]: definição do token e as três condições do ataque
- [[wiki/sources/csrf-mdn-web-docs]]: token rotativo contra replay, token em header no `fetch()`, Django
