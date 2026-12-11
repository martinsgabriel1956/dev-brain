---
type: concept
title: "CSRF (Cross-Site Request Forgery)"
aliases: ['csrf', 'xsrf', 'cross-site request forgery']
date_created: 2026-09-30
date_updated: 2026-12-11
source_count: 5
tags: [csrf, seguranca, cookies, owasp, tech-mentor-security]
skill: tech-mentor-security
status: draft
---

# CSRF (Cross-Site Request Forgery)

Um site malicioso aproveita os cookies de um usuário logado na aplicação para executar ações em nome dele, se a aplicação não estiver protegida ([[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]]).

## Mecanismo

O ataque junta dois comportamentos legítimos do navegador ([[wiki/sources/csrf-cross-site-request-forgery]]):

1. A [[wiki/concepts/same-origin-policy|same-origin policy]] bloqueia leitura entre origens, mas geralmente permite escrita, como o envio de um formulário.
2. O navegador anexa os cookies de sessão por conta própria ([[wiki/concepts/sessoes-http-cookies]]).

A política nunca é violada: a requisição autenticada basta, e o atacante não precisa ler a resposta.

## Exemplos

- **Banco:** a vítima abre um link recebido por e-mail. A página tem um iframe com formulário invisível, enviado por script no carregamento, que faz uma transferência para o atacante.
- **Laboratório da [[wiki/entities/portswigger|PortSwigger]]:** o POST de troca de e-mail leva só o novo valor, sem o e-mail antigo nem token. O HTML do ataque é hospedado no servidor de exploit e entregue à vítima.

A [[wiki/entities/portswigger|PortSwigger]] exige três condições: ação relevante, sessão baseada só em cookie e nenhum parâmetro imprevisível. Basta tirar uma: trocar a senha não é vulnerável se a função pede a senha atual ([[wiki/sources/csrf-portswigger-web-security-academy]]).

## Impacto e entrega

Segundo [[wiki/sources/csrf-portswigger-web-security-academy]]:

- **Impacto:** trocar e-mail ou senha, transferir fundos. Trocar o e-mail leva à redefinição de senha e ao [[wiki/concepts/account-takeover|account takeover]]. Se a vítima for administradora, o atacante pode controlar a aplicação inteira.
- **Credencial ambiente, não só cookie:** o ataque também vale para autenticação HTTP Basic e por certificado, que o navegador anexa sozinho.
- **Entrega:** a mesma do [[wiki/concepts/xss|XSS]] refletido. Link por e-mail ou rede social para um site do atacante, ou o HTML posto num site popular.
- **Variante GET:** se a ação aceita GET, um `<img src="...">` no próprio domínio vulnerável basta ([[wiki/concepts/metodos-http]]).
- **Ferramenta:** o *CSRF PoC generator* do [[wiki/entities/burp-suite|Burp Suite]] gera o HTML do exploit.

## Defesas

A [[wiki/entities/mdn-web-docs|MDN]] separa três defesas principais, alternativas entre si, de uma camada extra ([[wiki/sources/csrf-mdn-web-docs]]):

| Defesa | Quando usar | Página |
|---|---|---|
| Token CSRF | requisições vindas de `<form>`; o mais comum | [[wiki/concepts/csrf-token]] |
| Fetch Metadata (`Sec-Fetch-Site`) | qualquer mecanismo; barra requisição `cross-site` no servidor | [[wiki/concepts/fetch-metadata]] |
| Requisição não simples | `fetch()`/XHR com JSON ou header customizado; o CORS com credenciais anula | [[wiki/concepts/requisicao-simples-cors]] |
| `SameSite` | só defesa em profundidade, junto de uma das anteriores | [[wiki/concepts/samesite-cookie]] |

Checklist da MDN: mapear as requisições que alteram estado com cookie de sessão, aplicar ao menos uma defesa principal, evitar GET e usar `SameSite=Strict` se der, `Lax` se precisar. A MDN não cita `Referer` nem `Origin`.

Detalhes por defesa:

- [[wiki/concepts/csrf-token]] — valor imprevisível exigido nas ações sensíveis.
- [[wiki/concepts/validacao-por-referer]] — checar o `Referer`; menos eficaz que o token, segundo a PortSwigger.
- [[wiki/concepts/samesite-cookie]] — `SameSite=Strict` foi a mitigação demonstrada em [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]], junto de `HttpOnly` e `Secure`. `[skill: tech-mentor-security]` `Lax` mitiga a maioria dos casos. Tem bypasses conhecidos.

[external] O [cheat sheet da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) manda começar pela proteção do framework e usar tokens em todas as requisições que alteram estado. Aceita Fetch Metadata para software que só atende navegadores modernos, com fallback obrigatório. `SameSite` e a verificação de origem ficam em defesa em profundidade. [[wiki/concepts/xss]] derruba todas essas mitigações.

## Correlatos

[[wiki/concepts/cross-site-websocket-hijacking]], [[wiki/concepts/xss]], [[wiki/concepts/cors-misconfiguration]].

## Checagem de Origem Embutida no Framework

O [[wiki/entities/better-auth|Better Auth]] valida o `Origin` das requisições que mudam estado contra `trustedOrigins` e responde 403 `invalid origin` quando a origem não está na lista. Em [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]], esse 403 aparece logo depois do erro de CORS, e é fácil confundir os dois. É o caso de "começar pela proteção do framework" que o cheat sheet da OWASP recomenda.

## Key Sources

- [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]]
- [[wiki/sources/csrf-cross-site-request-forgery]] — mecanismo completo, cenário do banco, laboratório e duas defesas
- [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]]: 403 `invalid origin` do Better Auth como defesa anti-CSRF
- [[wiki/sources/csrf-portswigger-web-security-academy]]: fonte primária das três condições; impacto, entrega, variante GET e as três defesas comuns
- [[wiki/sources/csrf-mdn-web-docs]]: três defesas principais (token, Fetch Metadata, requisição não simples) e `SameSite` como defesa em profundidade; checklist
