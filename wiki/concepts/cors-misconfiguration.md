---
type: concept
title: "CORS Mal Configurado"
aliases: ["cors misconfiguration", "cors permissivo demais", "access-control-allow-origin wildcard"]
date_created: 2026-08-03
date_updated: 2026-12-11
source_count: 5
tags: [cors, seguranca, api-security, csrf]
skill: tech-mentor-security
status: stub
---

# CORS Mal Configurado

CORS (Cross-Origin Resource Sharing) é o mecanismo pelo qual um browser decide se uma página em um domínio pode fazer requisições a uma API em outro domínio. Mal configurado, vira uma falha de segurança em vez de proteção.

## O erro clássico

```
Access-Control-Allow-Origin: *
Access-Control-Allow-Credentials: true
```

Combinar um `Allow-Origin` que aceita **qualquer origem** com `Allow-Credentials: true` (que permite enviar cookies/credenciais na requisição cross-origin) significa que **qualquer site na internet** pode fazer requisições autenticadas contra a API — o navegador da vítima anexa os cookies de sessão automaticamente, e a API responde normalmente.

Na prática, a especificação CORS já proíbe `Allow-Origin: *` junto com `Allow-Credentials: true` na maioria dos browsers modernos — mas configurações que **refletem dinamicamente** a origem da requisição (`Access-Control-Allow-Origin: <origin do request>`) sem checar contra uma allowlist caem na mesma armadilha, já que se comportam como um wildcard efetivo.

## Mitigação

Definir explicitamente uma **allowlist** de origens permitidas, validada no servidor antes de ecoar o header — nunca aceitar a origem da requisição sem checagem, e nunca combinar aceitação irrestrita de origem com credenciais habilitadas.

## Relação com outros conceitos

- [[wiki/concepts/sessoes-http-cookies]] — CORS mal configurado neutraliza parte da proteção que `SameSite` oferece contra requisições cross-origin com credenciais. **Aviso (2026-11-03):** afirmação a revisar. [external] Segundo a [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie), `Lax` já não envia cookie em `fetch()` entre sites. Inferência da wiki: quem decide o envio é o atributo do cookie, não o CORS; o risco afeta cookies `None` e pedidos same-site entre origens. Ver [[wiki/concepts/samesite-cookie]].
- [[wiki/concepts/sql-injection]] / [[wiki/concepts/xss]] — mesma família de falha: confiar em input/origem externa sem validação explícita na fronteira do sistema

## Na NLW #2, dia 2 (Diego Fernandes)

`cors()` sem opções, que libera qualquer origem, é o padrão da aula; serve em desenvolvimento e precisa virar lista de origens em produção. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]].

## Também Abre CSRF

Além de vazar leitura, liberar a origem do atacante com `Access-Control-Allow-Credentials` permite que ele envie requisições **não simples** e autenticadas, o que anula a defesa por `Content-Type: application/json` ou header customizado ([[wiki/sources/csrf-mdn-web-docs]], [[wiki/concepts/requisicao-simples-cors]]).

## Key Sources

- [[wiki/sources/autenticacao-moderna-senha-sessao-jwt-oauth-mfa-passkeys]]
- [[wiki/sources/requisicao-http-anatomia-metodos-headers-body-status-code-middleware]] — CORS como política do navegador; correção certa é permitir origem específica no servidor (ver [[wiki/concepts/cors]])
- [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]]: NLW #2, Diego, dia 2: cors() aberto em desenvolvimento
- [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]]: `origin: '*'` deixado "por enquanto" num backend com sessão em cookie
- [[wiki/sources/csrf-mdn-web-docs]]: ACAO com a origem do remetente + ACAC tornam o site vulnerável a CSRF
